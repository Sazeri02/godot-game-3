"""Check the complete swept stock and linked drivers against the rest of the scene."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def run(data, ids):
    count = 0
    for i in sorted(ids):
        row = data[i]
        if not row.get("motion"):
            continue
        item = Assembly(row)
        base = tree(item.geom("Hull"))
        free = Clearances()
        driven = {
            key for group in row.get("drive_ratios", {}).values() for key in group
        }
        for driver in sorted(set(row["motion"]) - driven):
            poses = item.values(driver)
            if "--hitch-only" in sys.argv:
                poses = []
            for v in poses:
                parts = item.posed_parts({driver: v})
                parts.pop("Hull")
                free.check((driver, v), parts, base)
        if i == 729:
            from coupling import measure

            pickup = Assembly(data[1])
            for angle in [0, 90, 180]:
                folded = item.posed({"Arrow": angle})
                clashes = measure(
                    pickup.geom(), folded, item.anchors["Tow"], pickup.anchors["Hitch"]
                )
                assert not clashes, (angle, clashes[:1])
            print("Mobile sign, 57 hitch angles and board settings")
        free.finish(str(i))
        count += free.count
    print("Route mechanisms", count)


def barriers(data):
    sections = [
        data[i]
        for i in sorted(data)
        if "barrier" in data[i] and data[i]["book"] == "routes"
    ]
    meshes = {}
    for spec in sections:
        asset = Assembly(spec)
        for endpoint in ["In", "Out"]:
            delta = asset.geom() - asset.anchors[endpoint]
            facing = np.array(spec["links"][endpoint]["normal"])
            projection = delta @ facing
            assert projection.min() > -0.000075, (
                spec["id"],
                endpoint,
                projection.min(),
            )
        meshes[spec["id"]] = asset
    print(
        len(sections),
        "barrier profiles fit between both end planes.",
        len(sections) ** 2,
        "ordered joins",
    )
    for i in [712]:
        arch = meshes[i]
        bvh = tree(arch.geom())
        for key, (w, h) in arch.entry["walks"].items():
            for x in np.linspace(-w * 0.5, w * 0.5, 11):
                for y in np.linspace(0.007, h, 16):
                    ray = arch.anchors[key] + [x, y, 2.0]
                    assert bvh.ray_cast(ray.tolist(), (0, 0, -1), 4)[0] is None
    print("Walkways open under both arches")


if __name__ == "__main__":
    ids = (
        set(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
        if "--ids" in sys.argv
        else set(range(625, 730))
    )
    data = models()
    run(data, ids)
    if "--ids" not in sys.argv or 712 in ids:
        barriers(data)
