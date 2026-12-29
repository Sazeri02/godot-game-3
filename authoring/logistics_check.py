"""Sweep real V4 loads against working station parts, parked trucks and pickup beds.
Run with Blender -P authoring/logistics_check.py. Optional -- --draft .scratch/z16
or -- --only 1480,1492. Checks are sampled, not continuous collision detection.
"""

import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rigcheck import Assembly, models, rot, tree, ROOT, np
from stations import hits

items = models()
fit = json.loads((ROOT / "game/inspection/data/fit.json").read_text())
tops = json.loads((ROOT / "game/inspection/data/deck_tops.json").read_text())
bad = Counter()
counts = Counter()
up = np.array([0, 0.0016, 0])


@lru_cache(None)
def load(n):
    return Assembly(items[n])


def err(n, k, msg):
    if not bad[n, k]:
        print("FAILED", n, k, msg, flush=True)
    bad[n, k] += 1


def transform(t, mat):
    return t @ np.array(mat.to_3x3()).T + np.array(mat.translation)


def profile(row, t):
    return {
        part: float(np.interp(t, *zip(*curve)))
        for part, curve in row["dock"]["moves"].items()
    }


def clear(n, label, level, surface, guest):
    # Cull disjoint faces before constructing the two BVHs.
    lo, hi = guest.min((0, 1)), guest.max((0, 1))
    outer = surface[((surface.max(1) >= lo) & (surface.min(1) <= hi)).all(1)]
    counts[label] += 1
    if not len(outer):
        return
    lo, hi = outer.min((0, 1)), outer.max((0, 1))
    inner = guest[((guest.max(1) >= lo) & (guest.min(1) <= hi)).all(1)]
    if not len(inner):
        return
    hits = tree(outer).overlap(tree(inner))
    if hits:
        a, b = hits[0]
        err(
            n,
            label,
            (level, len(hits), outer[a].mean(0).round(4), inner[b].mean(0).round(4)),
        )


def transport(vehicle, item):
    r = items[item]
    v = str(vehicle)
    spec = r.get("transport", {}).get(v)
    if spec:
        assert not spec["stow"], spec
        turn = rot(spec.get("turn", 0))
        truck = load(vehicle).anchors[spec["carrier"]]
        return turn, truck - turn @ load(item).anchors[spec["cargo"]]
    angle, z = fit[v][str(item)]
    turn = rot(angle)
    rise = tops.get(v, {}).get(str(item), 0)
    lo, hi = np.array(r["minimum"]), np.array(r["maximum"])
    c = (lo + hi) * 0.5
    c[1] = lo[1]
    return turn, load(vehicle).anchors["Deck"] + [0, rise, z] - turn @ c


def ease(a, b, t):
    p = min(1, max(0, (t - a) / (b - a)))
    return p * p * (3 - 2 * p)


def special(n):
    # Optional campaign carriers approach from the front. Match the actual
    # sequence in DeliveryLogistics including the sliding pallet and the
    # variable-height load carried by the hydraulic crane.
    station = load(n)
    cargo = load(items[n]["example_load"])
    park = 4.29
    fork = n == 1488
    carrier = load(20 if fork else 11)
    threshold = 0.441 if fork else 0.712
    if fork:
        levels = {
            0,
            0.161,
            0.163,
            0.17,
            0.431,
            0.441,
            0.455,
            0.55,
            0.554,
            0.827,
            0.828,
            1,
        }
    else:
        levels = {0, 0.13, 0.393, 0.709, 0.711, 0.712, 0.739, 0.989, 1}
    levels.update(np.linspace(0, 1, 41))
    for t in sorted(levels):
        if fork:
            docking = 0.8639 - 0.025448 - 0.0006
            z = park - (park - 2.635) * (ease(0.17, 0.431, t) - ease(0.554, 0.827, t))
            lift = (
                0.31
                + (docking - 0.31) * ease(0, 0.161, t)
                + 0.15 * ease(0.455, 0.55, t)
                - (docking + 0.15 - 0.31) * ease(0.828, 1, t)
            )
            truck = carrier.posed({"Lift": lift}) @ rot(180).T + [0, 0, z]
            offset = station.anchors["Cargo"] + [
                0,
                0.0009,
                (2.635 - 2.286) * ease(0, 0.163, t),
            ]
            if t >= threshold:
                offset = [0, 0.025448 + 0.0006 + lift, z - 2.286]
            item = cargo.geom() @ rot(180 * ease(0, 0.163, t)).T + offset
        else:
            drop = ease(0.393, 0.709, t) - ease(0.739, 0.989, t)
            pose = {
                "Crane_Extension": -1.12,
                "Crane_Boom": 24.0,
                "Crane_Hook": -0.49 - drop * 0.154,
            }
            truck = carrier.posed(pose) + [-0.087, 0, 6.45]
            mount = carrier.transforms(pose)["Mount_Crane_Lift"]
            point = transform(carrier.anchors["Crane_Lift"], mount) + [-0.087, 0, 6.45]
            target = point - [0, 0.41 + items[288]["size"][1], 0]
            start = station.anchors["Cargo"] + [0, 0.0009, 0]
            offset = start + (target - start) * ease(0.13, 0.711, t)
            offset[1] = start[1] + (target[1] - start[1]) * ease(0, 0.127, t)
            item = cargo.geom() + offset
        clear(n, "special carrier", t, station.geom(), truck)
        clear(n, "special platform", t, station.geom(), item)
        clear(n, "special handoff", t, truck, item)
    counts["paths"] += 1


def sweep(n):
    print("STATION", n, flush=True)
    rec = items[n]
    station = load(n)
    veh = rec["dock"]["vehicle"]
    park = station.anchors.get("Rig", station.anchors["Approach"])
    truck = load(veh).geom() + park + up
    cargo = rec.get("example_load")
    if cargo:
        yaw, offset = transport(veh, cargo)
        source = load(cargo).geom()
        payload = source @ yaw.T
        stored = source if cargo == 1021 else payload
        start = station.anchors["Cargo"]
        finish = park + offset
        # Test both the labelled orientation and the one used when boarding the truck.
        lo, hi = start + np.array([items[cargo]["minimum"], items[cargo]["maximum"]])
        block = hits(station.geom(), lo + up * 4, hi)
        if len(block):
            err(n, "datum", block[0].mean(0))
    # Detect rig-only interpenetration with the approach or service platform.
    tests = set(np.linspace(0, 1, 11))
    for curve in rec["dock"]["moves"].values():
        tests.update(pair[0] for pair in curve)
    for t in sorted(tests):
        pose = profile(rec, t)
        transforms = station.transforms(pose)
        # LibraryMotion re-aims the vertical links. The controller bounds
        # their lengths, covered separately by the Godot harness.
        moving = station.posed(pose, hide=[a["part"] for a in rec.get("tethers", [])])
        ride = (
            transform(truck, transforms["Mount_VehicleSeat"])
            if n in (1493, 1495)
            else truck
        )
        clear(n, "truck travel", t, moving, ride)
        if cargo:
            occupied = transform(stored + start + up, transforms["Mount_Cargo"])
            clear(n, "load travel", t, moving, occupied)
            clear(n, "approach", t, ride, occupied)
    if cargo:
        # Raise over the tailgate, cross to the bed, then settle vertically.
        # Compare both endpoints with the native sockets, including custom Pad.
        pose = profile(rec, 1 if n in (1482, 1485) else 0)
        moving = station.posed(pose)
        crest = max(start[1], finish[1]) + rec["dock"]["lift"]
        a = start.copy()
        a[1] = crest
        b = finish.copy()
        b[1] = crest
        for i, (x, y) in enumerate(((start, a), (a, b), (b, finish))):
            for j, q in enumerate(np.linspace(x, y, 19 if i == 1 else 5)):
                # The sleeping bear turns to face the tailgate while crossing.
                body = payload
                if cargo == 1021:
                    angle = [0, -180 * (j / 18), -180][i]
                    body = source @ rot(angle).T
                guest = body + q + up * 2
                clear(n, "handoff", (i, j), moving, guest)
                clear(n, "bed", (i, j), truck, guest)
        counts["paths"] += 1
    if n in (1488, 1490):
        special(n)
    counts["stations"] += 1


if __name__ == "__main__":
    numbers = range(1480, 1501)
    if "--only" in sys.argv:
        numbers = list(map(int, sys.argv[sys.argv.index("--only") + 1].split(",")))
    for i in numbers:
        sweep(i)
    print("DOCK CHECKS", dict(counts))
    if bad:
        raise AssertionError(dict(bad))
