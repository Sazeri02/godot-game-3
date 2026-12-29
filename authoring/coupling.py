"""Check the tow joint over a sampled steering arc using exported triangle shells.
Run in Blender from the repository. Optional -- --draft .scratch/fitting
substitutes individual trailer files for the IDs selected by --ids.
"""

import sys, json, argparse, math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import tree, triangles, ROOT, catalog
import numpy as np


def measure(a, b, nose, point):
    # Discard only faces provably out of reach of the other mesh.
    vehicle = a - np.array(point)
    trailer = b - np.array(nose)
    bound = np.linalg.norm(vehicle[:, :, [0, 2]], axis=2).max()
    trailer = trailer[trailer[:, :, 2].max(1) >= -bound]
    body = tree(vehicle)
    failures = []
    for angle in range(-45, 46, 5):
        t = math.radians(angle)
        rot = np.array(
            [[math.cos(t), 0, math.sin(t)], [0, 1, 0], [-math.sin(t), 0, math.cos(t)]]
        )
        faces = trailer @ rot.T
        pairs = body.overlap(tree(faces))
        if pairs:
            first = pairs[0]
            failures.append(
                (
                    angle,
                    len(pairs),
                    vehicle[first[0]].mean(0).round(3).tolist(),
                    faces[first[1]].mean(0).round(3).tolist(),
                )
            )
    return failures


def main(args):
    data = catalog()
    failures = 0
    tests = 0
    if args.draft:
        src = ROOT / args.draft / "game/catalog/02_parts.json"
        if src.is_file():
            data.update({row["id"]: row for row in json.loads(src.read_text())})
    for ident in [int(x) for x in args.ids.split(",")] if args.ids else range(82, 96):
        trailer = data[ident]
        root = ROOT / args.draft if args.draft else ROOT
        b = triangles(root / trailer["file"])
        key = trailer["tow_class"]
        for code in trailer["tow_with"]:
            tractor = data[code]
            a = triangles(ROOT / tractor["file"])
            nose = trailer["anchors"]["Tow"]
            point = tractor["anchors"][key]
            assert abs(nose[1] - point[1]) < 0.0001, (code, ident, nose, point)
            problems = measure(a, b, nose, point)
            print(
                code,
                ident,
                "contact in",
                len(problems),
                "of 19 poses",
                problems[:1],
                flush=True,
            )
            tests += 19
            failures += len(problems)
    print("Articulation checks", tests, "poses", failures, "contacts")
    assert failures == 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--draft")
    p.add_argument("--ids")
    main(p.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []))
