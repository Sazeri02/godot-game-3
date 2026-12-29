"""Fit modular running gear at full scale. Requires Blender's mathutils for the fixtures.
Use --draft for the component test build in .scratch/fitting. See docs/GARAGE.md.
"""

import sys, argparse, math, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from crossfit import ROOT, tree, triangles, catalog
from functools import lru_cache


def load(draft=False, bench=False):
    global items
    items = catalog()
    if bench:
        for rec in json.loads(
            (ROOT / ".scratch/bench/game/catalog/02_parts.json").read_text()
        ):
            rec["file"] = ".scratch/bench/" + rec["file"]
            items[rec["id"]] = rec
    if draft:
        for rec in json.loads((ROOT / ".scratch/chassislist.json").read_text()):
            rec["file"] = ".scratch/fitting/" + rec["file"]
            items[rec["id"]] = rec


def place(a, name, b, seat, flip=1):
    origin = np.array(items[a]["anchors"][name])
    offset = np.array(items[b]["anchors"][seat])
    return origin - offset * [flip, 1, flip]


@lru_cache(None)
def faces(i):
    return triangles(ROOT / items[i]["file"])


class Object:
    def __init__(self, label, points):
        self.name = label
        self.mesh = points
        self.lo = points.min((0, 1))
        self.hi = points.max((0, 1))
        self.bvh = None

    def tree(self):
        if self.bvh is None:
            self.bvh = tree(self.mesh)
        return self.bvh

    def hits(self, other):
        if np.any(self.lo > other.hi) or np.any(other.lo > self.hi):
            return 0
        pairs = self.tree().overlap(other.tree())
        if pairs:
            print(
                "Overlap",
                self.name,
                other.name,
                len(pairs),
                self.mesh[pairs[0][0]].mean(0).round(4),
                other.mesh[pairs[0][1]].mean(0).round(4),
                flush=True,
            )
        return int(bool(pairs))


def placed(a, k, b, key, flip=1, shift=(0, 0.0005, 0)):
    return Object(
        str(b) + "@" + k, faces(b) * [flip, 1, flip] + place(a, k, b, key, flip) + shift
    )


def assembly(wheels, station=140):
    # Test independent subassemblies and all their cross-family interfaces.
    fails = 0
    pairs = 0

    def check(row, col):
        nonlocal pairs, fails
        for ob in row:
            for other in col:
                pairs += 1
                fails += ob.hits(other)

    cab = placed(station, "Cab", 141, "Base")
    rack = Object(
        "basket",
        faces(142)
        + place(141, "Roof", 142, "Base")
        + place(station, "Cab", 141, "Base")
        + [0, 0.001, 0],
    )
    check([cab], [rack])
    top = [cab, rack]
    engines = [placed(station, "Power", i, "Cradle") for i in range(57, 67)]
    check(engines, top)
    datum = items[station]

    def suspend(j, vz):
        springs = []
        rims = []
        for s, label in ((1, "R"), (-1, "L")):
            suffix = label + str(j)
            springs.append(placed(station, "Link_" + suffix, 45, "Link", s, (0, 0, vz)))
            for i in wheels:
                # Place the actual inboard envelope against the outboard hub face.
                shift = [s * (-items[i]["minimum"][0] + 0.002), 0, vz]
                rims.append(placed(station, "Hub_" + suffix, i, "Axle", s, shift))
        return springs, rims

    front, rims = suspend(1, 0)
    check(front, rims)
    check(front + rims, top + engines)
    fixed = Object("ladder", triangles(ROOT / datum["file"], skip={"Rear"}))
    check(front + rims + top + engines, [fixed])
    for i in range(67, 82):
        bed = items[i]
        travel = -(bed["base_length"] - datum["frame_body_length"]) * 0.5
        rear = Object(
            "rear carriage",
            triangles(
                ROOT / datum["file"], skip={"Hull"}, offsets={"Rear": [0, 0, travel]}
            ),
        )
        check([rear], [fixed] + front + rims + top + engines)
        unit = placed(station, "Body", i, "Chassis", 1, (0, 0.0005, travel))
        springs, back = suspend(2, travel)
        check(springs, back)
        check([unit], engines + [fixed, rear] + top + front + springs + rims + back)
        check(springs + back, [fixed, rear] + front + top)
    print("Workshop pair checks", pairs, "failures", fails, flush=True)
    return fails


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--draft", action="store_true")
    from rim_fit import BASE_WHEELS

    p.add_argument("--bench", action="store_true")
    p.add_argument("--wheels", default=",".join(str(x) for x in BASE_WHEELS))
    args = p.parse_args(
        sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    )
    load(args.draft, args.bench)
    assert not assembly([int(x) for x in args.wheels.split(",")])
