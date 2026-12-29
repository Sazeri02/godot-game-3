"""Narrow-phase fit verification for every published rectangular deck placement.
Run inside Blender. Geometry is in Godot axes. The 0.05 mm lift excludes intended
coincident seat faces. Record any protruding fittings separately from other hits.
"""

from pathlib import Path
import sys, math, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import tree, triangles, catalog, ROOT
import numpy as np


def check(assets, spec, pick=None):
    tops = json.loads((ROOT / "game/inspection/data/deck_tops.json").read_text())
    decks = {}
    count = 0
    errors = []
    for key, pairs in spec.items():
        carrier = int(key)
        if pick and carrier not in pick:
            continue
        slot = assets[carrier]
        base = np.array(slot["anchors"]["Deck"])
        source = triangles(ROOT / slot["file"]) - base
        # Lower-running gear and underside faces cannot overlap a grounded load.
        exposed = source[source[:, :, 1].max(1) > 0.00004]
        for offset, lift in sorted(
            {(q[1], tops.get(key, {}).get(i, 0)) for i, q in pairs.items()}
        ):
            decks[carrier, offset, lift] = tree(exposed - [0, lift, offset])
    for i in range(210, 390):
        rec = assets[i]
        xyz = (np.array(rec["minimum"]) + rec["maximum"]) * 0.5
        xyz[1] = rec["minimum"][1] - 0.00005
        load = triangles(ROOT / rec["file"]) - xyz
        poses = {}
        for k, placements in spec.items():
            if str(i) not in placements or (pick and int(k) not in pick):
                continue
            yaw, offset = placements[str(i)]
            if yaw not in poses:
                matrix = np.linalg.matrix_power(
                    np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]), int(yaw) // 90
                )
                tls = load @ matrix.T
                poses[yaw] = (tree(tls), tls)
            payload, verts = poses[yaw]
            lift = tops.get(k, {}).get(str(i), 0)
            overlaps = payload.overlap(decks[int(k), offset, lift])
            count += 1
            if overlaps:
                samples = verts[[a for a, b in overlaps]]
                errors.append(
                    [
                        int(k),
                        i,
                        len(overlaps),
                        np.round(samples.mean(axis=(0, 1)), 4).tolist(),
                    ]
                )
        if i % 30 == 29:
            print(
                "Through", i, "placements", count, "overlaps", len(errors), flush=True
            )
    print("DECK CHECK", count, "full mesh pairs,", len(errors), "overlaps")
    if errors:
        from collections import Counter

        print(Counter(v[0] for v in errors))
        print(errors[:18])
        (ROOT / ".scratch/deck_overlap.json").write_text(json.dumps(errors))
    assert not errors


if __name__ == "__main__":
    data = catalog()
    table = json.loads((ROOT / "game/inspection/data/fit.json").read_text())
    selected = None
    if "--ids" in sys.argv:
        selected = set(int(k) for k in sys.argv[sys.argv.index("--ids") + 1].split(","))
    check(data, table, selected)
