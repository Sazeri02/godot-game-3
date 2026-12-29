"""Test hard fittings against actual GLB geometry in the fitting room.

Lengths are in metres, in Godot space. Headwear shares a common oval block
over the brow line. The swap checks below also use the individual faces.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *
from mathutils import Vector


def round_tool(stations, n=48):
    """Surface of an elliptical stepped gauge. Axis up."""
    angle = np.arange(n) * math.tau / n
    loop = np.array(
        [
            np.column_stack((r * np.cos(angle), np.full(n, h), d * np.sin(angle)))
            for h, r, d in stations
        ]
    )
    a, b = loop[:-1], loop[1:]
    c, d = np.roll(b, 1, axis=1), np.roll(a, 1, axis=1)
    return np.stack([a, b, c, a, c, d], 2).reshape((-1, 3, 3))


def blocks(items):
    profile = [
        (-0.004, 0.191, 0.176),
        (0.019, 0.189, 0.17),
        (0.055, 0.168, 0.156),
        (0.086, 0.144, 0.128),
        (0.119, 0.084, 0.079),
        (0.129, 0.038, 0.037),
        (0.131, 0.003, 0.003),
    ]
    form = tree(round_tool(profile))
    checks = Clearances()
    for k in range(1115, 1130):
        r = items[k]
        if r.get("revision") != 4:
            continue
        a = Assembly(r)
        geo = a.geom()
        checks.pair(k, "crown", form, tree(geo), geo)
        if k == 1122:
            fixed = tree(a.geom("Hull"))
            for u in a.values("Goggles", 89):
                lens = a.transformed("Goggles", u)
                checks.pair("flight cap", u, fixed, tree(lens), lens)
                checks.pair("head block", u, form, tree(lens), lens)
    checks.finish("Hat block and hinge")


def grips(items):
    checks = Clearances()
    # All hands receive the same cylindrical grasp. At least a full collar
    # of fingers must fit vertically. Test the wall of the bore as well as
    # both end caps, outside edge and actual radii of the grips.
    ring = round_tool(
        [
            (-0.082, 0.021, 0.021),
            (-0.082, 0.089, 0.089),
            (0.082, 0.089, 0.089),
            (0.082, 0.021, 0.021),
            (-0.082, 0.021, 0.021),
        ]
    )
    keep = tree(ring)
    rays = 0
    for k in range(1130, 1142):
        r = items[k]
        if r.get("revision") != 4:
            continue
        a = Assembly(r)
        geo = a.geom()
        solid = tree(geo)
        checks.pair(k, "knuckles", keep, solid, geo)
        for z in np.linspace(-0.066, 0.066, 9):
            for angle in np.arange(12) * math.tau / 12:
                outward = Vector((math.cos(angle), 0, math.sin(angle)))
                start = Vector((0, float(z), 0)) + 0.043 * outward
                hit, n, idx, d = solid.ray_cast(start, -outward, 0.043)
                if hit is None or not 0.016 <= 0.043 - d <= 0.0203:
                    raise ValueError(("Bad grip", k, z, angle, d))
                rays += 1
    checks.finish("Grips")
    print("Grip radii", rays, "ray tests", flush=True)


def cases(items):
    check = Clearances()
    for k in range(1142, 1150):
        r = items[k]
        if r.get("revision") != 4:
            continue
        a = Assembly(r)
        if (
            np.linalg.norm(a.anchors["BackPin"]) > 0.0001
            or a.geom()[..., 2].max() > 0.00003
        ):
            raise ValueError(("Equipment enters torso", k, a.geom()[..., 2].max()))
        if k != 1149:
            continue
        # Hinges sweep on an incline, then the guitar can be lifted.
        base = tree(a.geom("Hull"))
        instrument = tree(a.geom("Guitar"))
        for q in a.values("CaseLid", 72):
            lid = a.transformed("CaseLid", q)
            check.pair("open case", q, base, tree(lid), lid)
            check.pair("strings", q, instrument, tree(lid), lid)
        open_lid = tree(a.transformed("CaseLid", r["unpack"]["angle"]))
        for d in a.values("Guitar", 45):
            g = a.transformed("Guitar", d)
            check.pair("remove guitar", d, base, tree(g), g)
            check.pair("clear lid", d, open_lid, tree(g), g)
    check.finish("Guitar case")


def head_frame(record):
    from mathutils import Euler

    y_up = rot(-90, "x")
    return y_up @ np.array(Euler(record["head_euler_xyz"], "XYZ").to_matrix()) @ y_up.T


def crowns(items, actors):
    checks = Clearances()
    fittings = {i: Assembly(items[i]) for i in range(1115, 1130)}
    parts = {k: tree(b.geom("Hull")) for k, b in fittings.items()}
    sample = fittings[1122]
    goggles = [
        (g, tree(sample.transformed("Goggles", g)))
        for g in sample.values("Goggles", 12)
    ]
    for i in actors:
        a = Assembly(items[i])
        unit = float(a.entry["avatar_scale"])
        face = (a.geom("Head", "Eyes") - a.anchors["Hat"]) @ head_frame(a.entry) / unit
        skull = tree(face)
        for k, t in parts.items():
            checks.pair(("hat", i, k), 0, t, skull, face)
        for g, mask in goggles:
            checks.pair(("lenses", i), round(float(g), 2), mask, skull, face)
    if actors:
        checks.finish("Hat swaps and eyewear")


def pose_grasp(a, slot):
    from mathutils import Quaternion, Vector

    proxy = a.entry["grasp"][slot]
    transforms = {}
    a.transforms({})

    def solve(j, parent):
        node = a.hierarchy[j]
        key = node["name"]
        if key in proxy["turns"]:
            x, y, z, w = proxy["turns"][key]
            m = Quaternion((w, x, y, z)).normalized().to_matrix().to_4x4()
            v = Vector(a.points[key])
            parent = parent @ Matrix.Translation(v) @ m @ Matrix.Translation(-v)
        transforms[key] = parent
        for child in node.get("children", ()):
            solve(child, parent)

    solve(0, Matrix.Identity(4))
    actual = transforms["Mount_" + slot] @ Vector(a.anchors[slot])
    if (actual - Vector(proxy["goal"])).length > 0.0001:
        raise ValueError(("grip drift", slot, a.entry["id"], actual, proxy["goal"]))
    return transforms, np.array(actual)


def try_on(items, actors):
    if not actors:
        return
    gear = {k: Assembly(items[k]) for k in range(1115, 1150)}
    meshes = {k: a.geom() for k, a in gear.items()}
    trees = {k: tree(geo) for k, geo in meshes.items()}
    fits = Clearances()
    hold = Clearances()
    clearances = []
    for i in actors:
        a = Assembly(items[i])
        size = a.entry["avatar_scale"]
        if not "grasp" in a.entry:
            continue
        # Work relative to the attachment so a set of trees can be reused.
        for slot in ["Grip_L", "Grip_R"]:
            s = slot[-2:]
            turns, p = pose_grasp(a, slot)
            parts = []
            for key, mat in turns.items():
                if not key.endswith(s) or key.startswith("Tool"):
                    continue
                t = a.geom(key)
                if len(t):
                    parts.append(
                        t @ np.array(mat.to_3x3()).T + np.array(mat.translation)
                    )
            # Find the actual radial gap from the cylinder wall. The
            # finger silhouettes have to follow the nominal shaft.
            fingers = (np.concatenate(parts) - p) / size
            knuckles = tree(fingers)
            radii = []
            for level in [-0.045, -0.015, 0.015, 0.045]:
                openings = []
                for angle in np.arange(24) * math.tau / 24:
                    hit, _, _, dist = knuckles.ray_cast(
                        Vector((0, level, 0)),
                        Vector((math.cos(angle), 0, math.sin(angle))),
                        0.066,
                    )
                    if hit is not None:
                        openings.append(dist)
                if len(openings) < 12:
                    raise ValueError(("open hand", i, slot, level, len(openings)))
                radii.append(min(openings))
            clearances.extend(radii)
            if "--dist" in sys.argv:
                print("bore", i, slot, np.round(radii, 4), flush=True)
            torso = a.geom(skip=("Shoulder" + s, "Tray", "Cascade"))
            source0 = np.concatenate([*parts, torso])
            body0 = (source0 - p) / size
            body = tree(body0)
            for k in range(1130, 1142):
                cloth = trees[k]
                if slot == "Grip_L" and "turn_left" in items[k]:
                    cloth = tree(meshes[k] @ rot(items[k]["turn_left"]).T)
                fits.pair((i, slot, k), "grip", cloth, body, body0)
        raw = a.geom(skip=("Backpack", "Veil", "Sash", "Mantle"))
        geo = (raw - a.anchors["Back"]) / size
        backing = tree(geo)
        for k in range(1142, 1150):
            fits.pair((i, k), "rear", trees[k], backing, geo)
        costumes = {}
        for k in range(1115, 1130):
            skip = ["Coiffure", "Headwear"]
            if k in [1122, 1128]:
                skip += ["Ears", "SideLocks"]
            if k == 1122:
                skip.append("Spectacles")
            if tuple(skip) not in costumes:
                geo = (
                    (a.geom(skip=tuple(skip)) - a.anchors["Hat"])
                    @ head_frame(a.entry)
                    / size
                )
                costumes[tuple(skip)] = (tree(geo), geo)
            body, body0 = costumes[tuple(skip)]
            fits.pair((i, k), "hat", trees[k], body, body0)
        # The baked hand props may sit in a different pose to the swaps.
        for s in ("_L", "_R"):
            root = "Tool" + s
            if root not in a.points:
                continue
            world = a.transforms({}, [root])
            base = np.concatenate(
                [a.geom(k) for k in world if not k.startswith("Mount_")]
            )
            tool = np.concatenate(
                [a.geom(k) for k in turns if k not in world and len(a.geom(k))]
            )
            hold.pair((i, root), "bind", tree(base), tree(tool), tool)
    if clearances:
        print(
            "Finger bore limits",
            len(clearances),
            round(min(clearances), 6),
            round(max(clearances), 6),
            flush=True,
        )
    fits.finish("Full wardrobe")
    hold.finish("Carried tools")


if __name__ == "__main__":
    items = models()
    if "--crowns-only" not in sys.argv:
        blocks(items)
        grips(items)
        cases(items)
    actors = [i for i in range(1065, 1115) if items[i].get("revision") == 4]
    if "--ids" in sys.argv:
        actors = list(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
    crowns(items, actors)
    if "--crowns-only" not in sys.argv or "--fit" in sys.argv:
        try_on(items, actors)
