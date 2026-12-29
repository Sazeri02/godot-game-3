"""Approach, park and depart using actual station dimensions and fleet meshes.
Run again after replacing the traffic set. Confirm the appliances still fit.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from freight_check import *


def check(records, selected):
    free = Clearances()
    n = 0
    for i in selected:
        record = records[i]
        if not record.get("stalls"):
            continue
        a = Assembly(record)
        closed = a.geom()
        parked = {}
        for spot, spec in record["stalls"].items():
            p = record["passages"][spec["lane"]]
            normal = np.array(p["normal"])
            open_pose = {p["driver"]: p["open"]} if "driver" in p else {}
            shape = a.posed(open_pose)
            for vehicle in spec["fits"]:
                body = Assembly(records[vehicle]).geom()
                assert abs(body[:, :, 1].min()) < 0.012, (vehicle, "Wheel datum")
                at = a.anchors[spot] + [0, 0.0021 - min(0, body[:, :, 1].min()), 0]
                for sign in (1, -1):
                    yaw = spec.get("yaw", 0) + (180 if sign < 0 else 0)
                    mesh = body @ rot(yaw).T + at
                    if sign > 0 and vehicle == spec["default"]:
                        parked[spot] = mesh
                    if p.get("driver"):
                        free.pair(
                            (i, spot, vehicle, "closed"),
                            yaw,
                            tree(mesh),
                            tree(closed),
                            closed,
                        )
                    length = spec["approach"]
                    d = np.linspace(-length if not p.get("driver") else 0, length, 55)
                    sample_translations(
                        free, (i, spot, vehicle, yaw), mesh, shape, normal, d
                    )
                    n += 1
        assert len(parked) == len(record["stalls"])
        free.check("combined parking " + str(i), parked, tree(closed))
        print(record["name"], "bays filled simultaneously", list(parked), flush=True)
    assert n > 0
    free.finish(str(n) + " vehicle runs, forward and reverse")


if __name__ == "__main__":
    records = models()
    keys = (
        map(int, sys.argv[sys.argv.index("--ids") + 1].split(","))
        if "--ids" in sys.argv
        else sorted(records)
    )
    check(records, keys)
