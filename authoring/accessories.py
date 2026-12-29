"""Check accessories against actual mounted bodywork, including specified movement.
Run blender -b --factory-startup -P authoring/accessories.py -- [--draft .scratch/fitguard].
"""

from pathlib import Path
from functools import lru_cache
import math, sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import ROOT, tree, triangles, catalog, np, transform


@lru_cache(None)
def body(path):
    return tree(triangles(path))


def test(db, item):
    spec = item["install"]
    car = db[spec["carrier"]]
    main = body(ROOT / car["file"])
    delta = np.array(car["anchors"][spec["host"]]) - np.array(
        item["anchors"][spec["plug"]]
    )
    errors = 0
    samples = 0

    def check(pts, key):
        nonlocal errors, samples
        samples += 1
        points = pts + delta
        hits = main.overlap(tree(points))
        if hits:
            if errors < 2:
                cloud = np.array([points[j].mean(0) for i, j in hits])
                print(
                    item["id"],
                    key,
                    len(hits),
                    cloud.min(0).round(4),
                    cloud.max(0).round(4),
                )
            errors += 1
        if points[:, :, 1].min() < -0.004:
            print("Ground", item["id"], key, points[:, :, 1].min())
            errors += 1

    p = ROOT / item["file"]
    check(triangles(p), "rest")
    for key in spec.get("sweep", []):
        span = item["motion"][key]["range"] or [0, 360]
        points = triangles(p, include={key})
        for q in np.linspace(*span, 19):
            if q:
                check(transform(item, key, points, q), key + " " + str(round(q, 3)))
    print(
        item["id"],
        item["name"],
        car["name"],
        spec["host"],
        samples,
        "poses",
        errors,
        "failed",
    )
    return errors


if __name__ == "__main__":
    db = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for path in (folder / "game/catalog").glob("*.json"):
            for r in json.loads(path.read_text()):
                r["file"] = str(folder / r["file"])
                db[r["id"]] = r
    fails = sum(test(db, item) for item in db.values() if item.get("install"))
    if fails:
        raise ValueError(fails)


def group(db, ids):
    from itertools import combinations

    sets = {}
    for i in ids:
        item = db[i]
        spec = item["install"]
        car = db[spec["carrier"]]
        delta = np.array(car["anchors"][spec["host"]]) - np.array(
            item["anchors"][spec["plug"]]
        )
        sets[i] = tree(triangles(ROOT / item["file"]) + delta)
    for i, j in combinations(ids, 2):
        hits = sets[i].overlap(sets[j])
        assert not hits, (i, j, len(hits))
    print("Fitted together", ids)


if __name__ == "__main__":
    for group_ids in [[165, 167, 170, 174], [163, 168, 169, 178], [162, 173, 171, 179]]:
        if all("install" in db[i] for i in group_ids):
            group(db, group_ids)
