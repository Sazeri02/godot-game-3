"""Clearance between moving parts in delivery props, in exported Godot space.
Use in headless Blender with --python-exit-code 1. No dynamics are inferred.
"""

from pathlib import Path
import sys, json, math

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from crossfit import tree
from clearance import triangles
from stations import catalog
from plan import ROOT
from mathutils import Matrix
import numpy as np


def check_moving(data, required=None, steps=37):
    failures = []
    total = 0

    def pair(ident, left, right, driver, linked, shared=None):
        nonlocal total
        if required and ident not in required:
            return
        r = data[ident]
        roots = ROOT / r["file"]
        groups = {k: triangles(roots, include={k}) for k in sorted(set(left + right))}
        errors = []
        for j in range(steps):
            q = j / (steps - 1)
            values = {}
            for key in driver:
                entry = r["motion"][key]
                a, b = entry["range"] or (0, 360 * 1.73)
                value = a + q * (b - a)
                values[key] = value
                for dest, ratio in r.get("drive_ratios", {}).get(key, {}).items():
                    values[dest] = value * ratio

            def pose(key):
                p = groups[key]
                for k in (key, *linked.get(key, ())):
                    if k in values and k != shared:
                        p = transform(r, k, p, values[k])
                return p

            def both(keys):
                return np.concatenate([pose(k) for k in keys])

            a, b = both(left), both(right)
            clashes = tree(a).overlap(tree(b))
            total += 1
            if clashes:
                u, v = clashes[0]
                errors.append(
                    (
                        j,
                        len(clashes),
                        a[u].mean(0).round(4).tolist(),
                        b[v].mean(0).round(4).tolist(),
                    )
                )
        print(ident, left, right, len(errors), "colliding poses", errors[:1])
        if errors:
            failures.append((ident, left, right))

    pair(
        269,
        ["Follower"],
        ["Spindle"],
        ["Follower"],
        {"Spindle": ["Follower"]},
        "Follower",
    )
    pair(280, ["Upper"], ["Lower"], ["Upper"], {})
    pair(285, ["LeftBlock"], ["RightBlock"], ["LeftBlock"], {})
    pair(
        290,
        ["Saddle", "Traverse"],
        ["Chuck"],
        ["Saddle", "Chuck"],
        {"Traverse": ["Saddle"]},
    )
    pair(291, ["Quill"], ["Chuck"], ["Quill", "Chuck"], {"Chuck": ["Quill"]}, "Quill")
    pair(292, ["Bowl"], ["Tip"], ["Bowl", "Tip"], {"Bowl": ["Tip"]}, "Tip")
    pair(292, ["Bowl", "Tip"], ["TipWheel"], ["Bowl", "Tip"], {"Bowl": ["Tip"]})
    pair(292, ["Bowl", "Tip"], ["Hull"], ["Bowl", "Tip"], {"Bowl": ["Tip"]})
    pair(322, ["Heart"], ["Rotor"], ["Heart"], {})
    pair(322, ["Heart", "Rotor"], ["Gimbal"], ["Heart", "Rotor"], {"Heart": ["Rotor"]})
    pair(
        322,
        ["Heart", "Rotor", "Gimbal"],
        ["Hull"],
        ["Heart", "Rotor", "Gimbal"],
        {"Heart": ["Rotor", "Gimbal"], "Rotor": ["Gimbal"]},
    )
    pair(333, ["Elevation"], ["Azimuth"], ["Elevation"], {})
    pair(338, ["Elevation"], ["Traverse"], ["Elevation"], {})
    for key in ["Arm_L", "Arm_R"]:
        pair(352, [key], ["Head"], [key, "Head"], {})
    pair(353, ["Rotor"], ["Guard"], ["Rotor", "Guard"], {})
    pair(353, ["Rotor"], ["Guard"], ["Rotor"], {})
    pair(354, ["Objectives"], ["Stage"], ["Stage", "Objectives"], {})
    for i in (1, 2, 3):
        key = "Mass_" + str(i)
        pair(358, [key], ["Chart"], [key, "Chart"], {})
    for key in ["Portal_A", "Portal_B"]:
        pair(360, [key], ["Spirit12", "Spirit7", "Spirit14"], [key], {})
    pair(360, ["Portal_A"], ["Portal_B"], ["Portal_A", "Portal_B"], {})
    pair(369, ["Minutes"], ["Hours"], ["Minutes"], {})
    pair(373, ["Toast_A"], ["Toast_B"], ["Lever"], {})
    pair(376, ["Bull"], ["Turntable"], ["Bull"], {})
    pair(376, ["Bull"], ["Hull"], ["Bull", "Turntable"], {"Bull": ["Turntable"]})
    pair(379, ["Wheel_L", "Wheel_R"], ["Tube"], ["Wheel_L", "Wheel_R", "Tube"], {})
    pair(381, ["Clapper"], ["Bell"], ["Clapper"], {})
    for i in (374, 378):
        if required and i not in required:
            continue
        record = data[i]
        names = record.get("unstack", list(record["pivots"]))
        names = [k for k in names if k.startswith(("Chair_", "Ball_"))]
        assert len(names) == (9 if i == 378 else 14)
        packed = {k: triangles(ROOT / record["file"], include={k}) for k in names}
        trees = {k: tree(m) for k, m in packed.items()}
        for j, k in enumerate(names):
            for t in (
                [0, 0.009, 0.025, 0.056, 0.115, 0.2, 0.3, 0.42, 0.561, 0.74]
                if i == 378
                else [0]
            ):
                lifted = tree(packed[k] + (0, t, 0))
                for q in names[j + 1 :]:
                    # Vertical movement can't reach the chair underneath once above it.
                    if packed[q][:, :, 1].max() < packed[k][:, :, 1].min() + t:
                        continue
                    overlap = lifted.overlap(trees[q])
                    total += 1
                    if overlap:
                        if len(failures) < 8:
                            print(
                                "clash",
                                k,
                                q,
                                t,
                                packed[k][overlap[0][0]].mean(axis=0).round(4),
                                packed[q][overlap[0][1]].mean(axis=0).round(4),
                            )
                        failures.append((i, k, q, t))
        print(i, len(packed), "release pivots checked")
    print("Paired machine sweeps", total, "poses")
    assert not failures, failures


if __name__ == "__main__":
    data = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for row in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    check_moving(data)
