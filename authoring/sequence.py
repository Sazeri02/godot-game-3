"""Sweep groups of independent joints against their moving neighbours.
Exported GLB triangles, Godot local axes. Each completed move stays at its limit.
Run in Blender with -P authoring/sequence.py -- [--draft .scratch/pods].
"""

from pathlib import Path
import sys, math, json, argparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import *
from mathutils import Matrix


def transform(record, key, p, q):
    spec = record["motion"][key]
    axis = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[spec["axis"]]
    axis = spec.get("axis_vector", axis)
    if spec["action"] == "slide":
        return p + np.array(axis) * q
    pivot = np.array(record["pivots"][key])
    return (p - pivot) @ np.array(Matrix.Rotation(math.radians(q), 3, axis)).T + pivot


def run(record, steps=20):
    labels = record["fold_order"]
    meshes = {k: triangles(ROOT / record["file"], include={k}) for k in labels}
    fresh = {k: tree(v) for k, v in meshes.items()}
    tests = 0
    for key in labels:
        start = meshes[key]
        end = max(record["motion"][key]["range"], key=abs)
        for j in range(steps + 1):
            q = end * j / steps
            p = transform(record, key, start, q)
            fresh[key] = tree(p)
            for other in labels:
                if other == key:
                    continue
                hits = fresh[key].overlap(fresh[other])
                tests += 1
                if hits:
                    a, b = hits[0]
                    raise ValueError(
                        (
                            record["name"],
                            key,
                            q,
                            other,
                            len(hits),
                            p[a].mean(0).round(4),
                            meshes[other][b].mean(0).round(4),
                        )
                    )
            meshes[key] = p
    print(
        "Coordinated motion",
        record["name"],
        tests,
        "tests, folded height",
        round(max(m[:, :, 1].max() for m in meshes.values()), 3),
    )


if __name__ == "__main__":
    db = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for path in (folder / "game/catalog").glob("*.json"):
            for r in json.loads(path.read_text()):
                r["file"] = str(folder / r["file"])
                db[r["id"]] = r
    for r in db.values():
        if r.get("fold_order"):
            run(r)
