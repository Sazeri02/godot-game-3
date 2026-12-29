"""Validate the 65 prize assemblies, every animated display and all four matching cabs.

blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/keepsake_check.py
Pass -- --draft <path> for a complete preview book, or -- --shells to include source contacts.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rigcheck import *
from contacts import disjoint, source_model

CABS = (1, 4, 6, 7)
CAB = {
    "Pad": (0.352, 1.287, 0.938),
    "Cord": (0, 1.8195, 0.812),
    "Clip": (0.37, 1.185, 0.8065),
}
GAP = 0.00027


def mounts(rows):
    poses = 0
    for ident in range(1325, 1390):
        item = rows[ident]
        assert item["revision"] == 4, ident
        a = Assembly(item)
        key = item["display_socket"]
        at = a.anchors[key]
        # Godot's import rounds catalog coordinates to microns.
        index, side = {
            "Hook": (2, 1),
            "Pad": (1, 1),
            "Base": (1, 1),
            "Cord": (1, -1),
            "Clip": (2, 1),
        }[key]
        assert set(a.points) == set(item.get("motion", {})), ident
        rest = a.geom()
        assert abs(((rest[:, :, index] - at[index]) * side).min()) < 0.00002, (
            ident,
            key,
            at,
            rest.min((0, 1)),
            rest.max((0, 1)),
        )
        for part in a.points:
            for value in a.values(part, 17):
                xyz = a.posed({part: value})
                min_dist = ((xyz[:, :, index] - at[index]) * side).min()
                assert min_dist > -0.000025, (ident, part, value, min_dist)
                poses += 1
        if "--shells" in sys.argv:
            asset = source_model(item)
            groups = disjoint(asset, ground=-100)
            # These are the particles suspended in the wax and aquarium.
            for _, label in groups:
                k = label.split()[0]
                assert (ident == 1363 and k.startswith("Wax")) or (
                    ident == 1389 and k in {"Comet", "Tango"}
                ), (ident, groups)
    print(
        "65 displays and",
        poses,
        "individual motion samples meet the attachment planes",
        flush=True,
    )


def cab_test(rows):
    poses = checks = 0
    for cab in CABS:
        vehicle = Assembly(rows[cab])
        bvh = tree(vehicle.geom())
        rise = float(vehicle.anchors["Passenger"][1]) - 1.098
        for ident in range(1370, 1380):
            item = rows[ident]
            a = Assembly(item)
            key = item["display_socket"]
            base = np.array(CAB[key]) + (0, rise, 0)
            # Probe inwards from just under the mirror, in front of the flat
            # glovebox trim or above the pad. Find a physical seat on the GLB.
            normal = {"Pad": (0, 1, 0), "Cord": (0, -1, 0), "Clip": (0, 0, -1)}[key]
            axis = np.array(normal)
            start = base + axis * 0.012
            point, _, _, distance = bvh.ray_cast(start.tolist(), (-axis).tolist(), 0.05)
            assert distance and abs(distance - 0.012) < 0.0001, (
                cab,
                ident,
                start,
                point,
                distance,
            )
            checks += 1
            anchor = a.anchors[key]

            def test(xyz, R, pose):
                nonlocal poses
                geo = (xyz - anchor) @ R.T + base + GAP * axis
                hits = bvh.overlap(tree(geo))
                assert not hits, (cab, ident, pose, len(hits), geo[hits[0][1]])
                poses += 1

            R = rot(180)
            test(a.geom(), R, 0)
            for part in a.points:
                for value in a.values(part, 9):
                    test(a.posed({part: value}), R, (part, value))
            if key == "Cord":
                for angle in np.linspace(-10, 10, 11):
                    test(a.geom(), R @ rot(angle, "z"), angle)
    print(
        checks,
        "cab seats and",
        poses,
        "moving clearances on Bluebell, Orchard, Longdeck and Bogger",
        flush=True,
    )


def swim(rows):
    # Neither the fish nor the tips of their fins may clip through the coral,
    # filter, waterline or gravel, even at the extremes of independent travel.
    a = Assembly(rows[1389])
    hull = tree(a.geom("Hull"))
    for name in ("Comet", "Tango"):
        for v in a.values(name, 17):
            geo = a.posed_parts({name: v})[name]
            hits = tree(geo).overlap(hull)
            assert not hits, (name, v, len(hits), geo[hits[0][0]])
    left = a.posed_parts({"Tango": 0.048})["Tango"]
    right = a.posed_parts({"Comet": -0.048})["Comet"]
    assert left[:, :, 0].max() < right[:, :, 0].min()
    print("34 aquarium clearance samples", flush=True)


if __name__ == "__main__":
    rows = models()
    cab_test(rows)
    mounts(rows)
    swim(rows)
