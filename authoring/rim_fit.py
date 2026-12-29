"""Conservative wheel swaps. A complete circular sweep fits inside a cylinder.
Match both sides of an axle without rescaling any wheel or moving body panels.
"""

from plan import ROOT
from clearance import triangles
from stations import catalog
import numpy as np
import json, sys, math
from itertools import combinations

BASE_WHEELS = [25, 26, 27, 28, 30, 32, 38, 40]


def clip_x(poly, plane, sign):
    result = []
    prev = poly[-1]
    pin = sign * (prev[0] - plane) >= 0
    for cur in poly:
        inside = sign * (cur[0] - plane) >= 0
        if inside != pin:
            t = (plane - prev[0]) / (cur[0] - prev[0])
            result.append(prev + (cur - prev) * t)
        if inside:
            result.append(cur)
        pin = inside
        prev = cur
    return result


def crosses(tri, lo, hi, r):
    # Project the slab-clipped triangle onto the wheel's YZ plane.
    poly = clip_x(tri, lo, 1)
    if not poly:
        return False
    poly = clip_x(poly, hi, -1)
    if not poly:
        return False
    prev = poly[-1][1:]
    signs = set()
    for p in poly:
        cur = p[1:]
        d = cur - prev
        norm = d @ d
        t = max(0, min(1, -(prev @ d) / norm)) if norm > 1e-18 else 0.0
        delta = prev + t * d
        if delta @ delta <= r * r:
            return True
        v = cur[0] * prev[1] - prev[0] * cur[1]
        if abs(v) > 1e-11:
            signs.add(v > 0)
        prev = cur
    # Origin strictly inside a convex projected face.
    return len(signs) == 1 and len(poly) > 2


def possible(scene, lo, hi, radius):
    candidate = scene[(scene[:, :, 0].max(1) > lo) & (scene[:, :, 0].min(1) < hi)]
    return not any(crosses(face, lo, hi, radius) for face in candidate)


def fit(car, parts):
    keys = [k for k in car["pivots"] if k.startswith("Wheel_")]
    if len(keys) < 4 or not all(k.startswith(("Wheel_L", "Wheel_R")) for k in keys):
        return {}
    path = ROOT / car["file"]
    rest = triangles(path, skip=set(keys))
    # A rack or ramp at rest should not acquire negative ground clearance.
    body_floor = rest[:, :, 1].min()
    sources = [np.array(car["pivots"][k]) for k in keys]
    if np.ptp([p[1] for p in sources]) > 0.002:
        return {}
    band = []
    for key, point in zip(keys, sources):
        sign = 1 if point[0] > 0 else -1
        original = (triangles(path, include={key}) - point) * [sign, 1, sign]
        low = original[:, :, 0].min()
        tri = (rest - point) * [sign, 1, sign]
        tri = tri[
            np.all(
                (tri.min(1) < [0.77, 0.86, 0.86])
                & (tri.max(1) > [-0.74, -0.86, -0.86]),
                axis=1,
            )
        ]
        band.append((tri, low))
    results = {}
    for tire in parts:
        r = tire["radius_m"]
        rise = r - sources[0][1]
        if body_floor + rise < -0.0002 or abs(rise) > 0.182 * sources[0][1]:
            continue
        if any(
            np.linalg.norm(a[1:] - b[1:]) < 2 * r + 0.004 and a[0] * b[0] > 0
            for a, b in combinations(sources, 2)
        ):
            continue
        low, high = tire["minimum"][0], tire["maximum"][0]
        # Offset only the distance needed for the new inboard tire shoulder.
        q = max(0.0, max(v for _, v in band) - low + 0.002)
        for spacing in [0, 0.003, 0.008, 0.014, 0.021, 0.031, 0.043, 0.055, 0.069]:
            move = round(q + spacing, 6)
            if move > 0.091:
                break
            if all(
                possible(tri, move + low - 0.001, move + high + 0.001, r + 0.0015)
                for tri, _ in band
            ):
                results[tire["id"]] = [move, round(float(rise), 6)]
                break
    return results


def main():
    db = catalog()
    draft = "--draft" in sys.argv
    bench = "--bench" in sys.argv
    if bench:
        db.update(
            {
                rec["id"]: rec
                for rec in json.loads(
                    (ROOT / ".scratch/bench/game/catalog/02_parts.json").read_text()
                )
            }
        )
    if draft:
        examples = json.loads((ROOT / ".scratch/chassislist.json").read_text())
        for rec in examples:
            db[rec["id"]] = rec
    tires = [db[i] for i in range(25, 44) if "radius_m" in db[i] and i not in (36, 37)]
    vehicle_map = {}
    for i in range(1, 25):
        slots = fit(db[i], tires)
        print(i, len(slots), list(slots), flush=True)
        if slots:
            vehicle_map[i] = slots
    print("Factory body combinations", sum(map(len, vehicle_map.values())))
    export = dict(frame=BASE_WHEELS, swaps=vehicle_map)
    path = ROOT / (
        ".scratch/wheels.json"
        if draft
        else (
            ".scratch/bench/game/inspection/data/wheels.json"
            if bench
            else "game/inspection/data/wheels.json"
        )
    )
    path.write_text(json.dumps(export, indent=2) + "\n")
    if draft or bench:
        return
    assert 1 in vehicle_map and 25 in vehicle_map[1]
    lines = [
        "# Wheel and fender clearance",
        "",
        "Choose a complete set of four or six wheels on a parked vehicle. All sizes are in metres. Interchangeable wheels on the [workshop frame](GARAGE.md) are listed separately. The original wheels remain available by calling the workshop restore method.",
        "",
        "Each test envelopes the wheel in a solid cylinder spanning its widest points. The [checker](../authoring/rim_fit.py) clips the remaining body triangles to that width and tests every projected face against the rolling radius. It allows at most 91 mm of outward adjustment per side and a radius change of 18.2 percent. The helper applies the recorded outward offset and compensates for the change in ride height. The table assumes straight wheels at rest. Steering, steering links, suspension travel and handling require separate work. A blank combination can also mean the conservative envelope would be too large.",
        "",
        "| Carrier | Full-sized wheels |",
        "| --- | --- |",
    ]
    for i, row in vehicle_map.items():
        text = ", ".join(
            f"[{k:04} {db[k]['name'].replace('_',' ')}](../{db[k]['file']})"
            for k in row
        )
        lines.append(
            f"| [{i:04} {db[i]['name'].replace('_',' ')}](../{db[i]['file']}) | {text} |"
        )
    (ROOT / "docs/WHEEL_FIT.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
