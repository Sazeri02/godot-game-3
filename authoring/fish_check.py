"""Sweep each swimmer, tail, stream of bubbles and tank wall in exported coordinates."""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from crossfit import ROOT, catalog, triangles, tree, np


def swimmers(items, ident):
    record = items[ident]
    path = ROOT / record["file"]
    fixed = tree(triangles(path, include={"Hull", "Harness"}))
    physics = record["liquid"]
    heights = triangles(path, include={physics["node"]})
    surface = heights[np.all(heights[:, :, 1] > physics["surface_y"] - 0.16, 1)]
    slope = physics["max_rise"] * 2 / np.array(physics["dimensions"])
    waves = []
    for sx, sz in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
        sides = surface.copy()
        sides[:, :, 1] += sides[:, :, [0, 2]] @ (slope * [sx, sz])
        waves.append(tree(sides))
    failures = []
    poses = 0
    for fish in [k for k in record["motion"] if k.startswith("Goldfish_")]:
        tail = fish.replace("Goldfish_", "Tail_")
        a = triangles(path, include={fish})
        b = triangles(path, include={tail})
        others = (
            tree(
                triangles(
                    path, include={k for k in record["motion"] if k not in (fish, tail)}
                )
            )
            if ident == 303
            else None
        )

        def check(part, points):
            mesh = tree(points)
            for k, ob in enumerate([fixed, others, *waves]):
                if ob is None:
                    continue
                hits = ob.overlap(mesh)
                if hits:
                    failures.append(
                        (
                            part,
                            round(head, 2),
                            round(fin, 2),
                            k,
                            points[hits[0][1]].mean(0).round(4).tolist(),
                        )
                    )

        limits = record["motion"]
        for head in np.linspace(*limits[fish]["range"], 11):
            fin = 0
            check(fish, transform(record, fish, a, head))
            for fin in np.linspace(*limits[tail]["range"], 9):
                tail_v = transform(record, tail, b, fin)
                check(tail, transform(record, fish, tail_v, head))
                poses += 1
    print(
        ident,
        poses,
        "fish and tail settings across",
        len(waves),
        "waterlines",
        len(failures),
        "contacts",
        failures[:8],
        flush=True,
    )
    assert not failures


if __name__ == "__main__":
    items = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for row in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            row["file"] = str(folder / row["file"])
            items[row["id"]] = row
    for n in [303, 310]:
        if items[n].get("liquid"):
            swimmers(items, n)
