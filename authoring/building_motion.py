"""Test the exported building assemblies, including paired gates, glazing,
awnings, lift-off roofs, adjacent leaves, ornaments and the railway.
Coordinates are Godot metres. Run with Blender after the buildings build.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def rail_treads(train, roof):
    # Trace the lower edge of the twelve wheel treads to the actual rails.
    verts = train.reshape(-1, 3)
    low = verts[verts[:, 1] < verts[:, 1].min() + 0.00005]
    radii = np.linalg.norm(low[:, [0, 2]], axis=1)
    gaps = []
    for r in (2.396 - 0.374, 2.396 + 0.374):
        row = low[np.abs(radii - r) < 0.127]
        assert len(row) >= 12 and len(row) % 6 == 0, len(row)
        # Locate each wheel by polar angle, even when its edge crosses the seam.
        z = np.exp(1j * np.arctan2(row[:, 2], row[:, 0]))
        groups = []
        for q in z:
            if not any(abs(q - u) < 0.06 for u in groups):
                groups.append(q)
        assert len(groups) == 6, (z, groups)
        for g in groups:
            point = row[np.abs(z - g) < 0.06].mean(0)
            contact = roof.ray_cast(point + [0, 0.0001, 0], (0, -1, 0), 0.18)
            assert contact[0] is not None, (point, r)
            gaps.append(contact[3] - 0.0001)
    return gaps


def clock_hands(a):
    """Read actual tips in the plane of each dial over a complete 12-hour shift."""
    tips = {}
    for suffix, horizontal in [("", 0), ("West", 2)]:
        if "Minutes" + suffix not in a.points:
            continue
        for k in ("Minutes", "Hours"):
            key = k + suffix
            xyz = a.geom(key).reshape((-1, 3)) - a.points[key]
            radial = np.linalg.norm(xyz[:, [horizontal, 1]], axis=1)
            tips[key] = (horizontal, xyz[np.argmax(radial)])
    errors = []
    for travel in range(0, 4321, 30):
        tf = a.transforms({"Minutes": travel})
        for k, (horizontal, tip) in tips.items():
            v = np.asarray(tf[k].to_3x3()) @ tip
            angle = math.degrees(math.atan2(v[horizontal], v[1]))
            expected = (
                25 + travel if k.startswith("Minutes") else -90 + (25 + travel) / 12
            )
            errors.append(abs((angle - expected + 180) % 360 - 180))
    print(
        len(errors),
        "dial readings, maximum angular error",
        round(max(errors), 5),
        "degrees",
    )
    assert max(errors) < 0.004


def check(records, numbers, count):
    checks = Clearances()
    samples = 0
    frames = 0
    clearances = []
    for i in numbers:
        record = records[i]
        settings = record.get("motion", {})
        if not settings:
            continue
        a = Assembly(record)
        if "Minutes" in settings:
            clock_hands(a)
        fixed = {}
        rest = a.posed_parts({})
        groups = {spec["driver"]: spec["panels"] for spec in record.get("shutters", [])}
        for fall in record.get("falls", []):
            key = fall["driver"]
            groups.setdefault(key, [key]).append(fall["cable"])
        # Non-driven descendants, such as the beacon lens, are rigidly
        # attached to their nearest driven parent. Test the combined mesh.
        coupled = {}

        def collect(index, parent=None):
            node = a.hierarchy[index]
            name = node["name"]
            if name in settings:
                if parent:
                    coupled[name] = parent
                parent = name
            elif parent and name in rest:
                members = groups.setdefault(parent, [parent])
                if name not in members:
                    members.append(name)
            for child in node.get("children", []):
                collect(child, parent)

        children = {j for node in a.hierarchy for j in node.get("children", [])}
        for root in set(range(len(a.hierarchy))) - children:
            collect(root)
        panels = {v for seq in groups.values() for v in seq}

        def geo_at(driver, pose):
            return np.concatenate(
                [
                    rest[k] @ np.asarray(pose[k].to_3x3()).T
                    + np.asarray(pose[k].translation)
                    for k in groups.get(driver, [driver])
                ]
            )

        # Keep fixed BVHs separate for useful messages on a failed fit.
        for name, tri in rest.items():
            if name not in settings and name not in panels:
                fixed[name] = tree(tri)
        slaves = {
            child for link in record.get("drive_ratios", {}).values() for child in link
        }
        followers = {k: list(seq) for k, seq in record.get("drive_ratios", {}).items()}
        for link in record.get("deploy", []):
            followers.setdefault(link["driver"], []).append(link["part"])
            slaves.add(link["part"])
        drivers = set(settings) - slaves
        ranges = {
            k: a.values(
                k,
                (
                    max(count, 97)
                    if k in ("Railway", "Press") or record.get("deploy")
                    else count
                ),
            )
            for k in drivers
        }
        for driver, values in sorted(ranges.items()):
            driven = [driver, *followers.get(driver, [])]
            for q in values:
                transforms = a.transforms({driver: q})
                movers = {}
                for k in driven:
                    geo = geo_at(k, transforms)
                    item = tree(geo)
                    for name, other in fixed.items():
                        checks.pair((i, k, name), round(q, 4), other, item, geo)
                    if k == "Railway":
                        clearances.extend(rail_treads(geo, fixed["Hull"]))
                    movers[k] = item
                    samples += 1
                for k, j in itertools.combinations(movers, 2):
                    checks.pair((i, k, j), round(q, 4), movers[k], movers[j])
                frames += 1
        # Test the child against its yoke and building in the actual
        # co-rotating frame. The child bearing is never fixed in world space.
        for child, parent in coupled.items():
            if child in slaves:
                # The press spindle follows its parent at the lead of the
                # screw. The loop above checked the coupled pair at each
                # stroke position. Independent rotation would lose the lead.
                assert child in followers.get(parent, ()), (i, parent, child)
                continue
            for outer in ranges[parent][:: max(1, len(ranges[parent]) // 12)]:
                for inner in ranges[child][:: max(1, len(ranges[child]) // 12)]:
                    transforms = a.transforms({parent: outer, child: inner})
                    geo = geo_at(child, transforms)
                    item = tree(geo)
                    label = (round(outer, 3), round(inner, 3))
                    checks.pair(
                        (i, parent, child),
                        label,
                        tree(geo_at(parent, transforms)),
                        item,
                        geo,
                    )
                    for name, other in fixed.items():
                        checks.pair((i, child, name), label, other, item, geo)
                    samples += 1
                    frames += 1
        # Phase every pair of independent mechanisms against each other in a
        # grid. Most pairs have disjoint envelopes and need no BVH queries.
        states = {}
        for k in sorted(drivers):
            for j in (k, *followers.get(k, [])):
                shapes = []
                for q in ranges[k][:: max(1, (count - 1) // 6)]:
                    parent = coupled.get(k)
                    for outer in (ranges[parent][::4] if parent else [None]):
                        pose = {k: q}
                        if parent:
                            pose[parent] = outer
                        tri = geo_at(j, a.transforms(pose))
                        shapes.append(
                            (tree(tri), tri.min((0, 1)), tri.max((0, 1)), round(q, 4))
                        )
                states[j] = (coupled.get(k, k), shapes)
        for j, h in itertools.combinations(states, 2):
            if states[j][0] == states[h][0]:
                continue
            for first, u, v, s in states[j][1]:
                for second, y, z, t in states[h][1]:
                    if np.any(v < y) or np.any(z < u):
                        continue
                    checks.pair((i, j, h), (s, t), first, second)
    assert frames > 0
    print("Posed", frames, "frames", samples, "mechanism samples")
    if clearances:
        print(
            len(clearances),
            "wheel rays, tread to rail gap (mm)",
            np.round([min(clearances) * 1000, max(clearances) * 1000], 3),
        )
        assert 0 <= min(clearances) and max(clearances) < 0.012
    checks.finish("Building joints, fixed trim and adjacent moving parts")


if __name__ == "__main__":
    records = models()
    selected = (
        [int(x) for x in sys.argv[sys.argv.index("--ids") + 1].split(",")]
        if "--ids" in sys.argv
        else [
            i
            for i in range(485, 625)
            if "clearance" in records[i] or records[i].get("shutters")
        ]
    )
    check(records, selected, 25)
