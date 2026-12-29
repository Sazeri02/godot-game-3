"""Fit engine linkages in motion using the same constraints as LibraryMotion.
Uses the exported positions and triangles. Shafts run in their bearings.
"""

import sys, math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import catalog, ROOT, triangles, transform, tree, np, Matrix
from itertools import combinations


def check(item, steps=48):
    path = ROOT / item["file"]
    fixed = tree(triangles(path, include={"Hull"}))
    pivot = {k: np.array(v) for k, v in item["pivots"].items()}
    drive = item.get("drive_ratios", {}).get("Crank", {})
    ties = item.get("linkage", {}).get("links", [])
    driven = ["Crank", *drive]
    parts = driven + [link[k] for link in ties for k in ("ram", "rod")]
    points = {k: triangles(path, include={k}) for k in parts}
    checks = 0
    for q in np.linspace(0, 360, steps, endpoint=False):
        meshes = {
            k: transform(item, k, points[k], q * drive.get(k, 1.0)) for k in driven
        }
        for link in ties:
            rod, ram = link["rod"], link["ram"]
            p = np.array(item["anchors"][link["pin"]])
            toe = transform(item, "Crank", p, q)
            top = pivot[ram].copy()
            dx = toe[0] - top[0]
            assert abs(toe[2] - top[2]) < 1e-6
            top[1] = toe[1] + math.sqrt(link["length"] ** 2 - dx**2)
            mat = np.array(Matrix.Rotation(math.asin(dx / link["length"]), 3, "Z"))
            meshes[rod] = (points[rod] - pivot[rod]) @ mat.T + toe
            meshes[ram] = points[ram] + top - pivot[ram]
            assert (
                np.linalg.norm(mat @ np.array([0, link["length"], 0]) + toe - top)
                < 1e-6
            )
        moving = {k: tree(v) for k, v in meshes.items()}
        for k, ob in moving.items():
            clashes = ob.overlap(fixed)
            if clashes:
                raise ValueError(
                    (item["id"], k, q, meshes[k][clashes[0][0]].mean(0), len(clashes))
                )
            checks += 1
        # Check between independent driven pulleys, not intentional pin connections.
        for a, b in combinations(driven, 2):
            clashes = moving[a].overlap(moving[b])
            assert not clashes, (item["id"], a, b, q, len(clashes))
            checks += 1
    print(item["name"], checks, "pair checks", steps, "steps", flush=True)


if __name__ == "__main__":
    items = catalog()
    for i in (57, 58, 59, 60, 61, 65):
        check(items[i])
