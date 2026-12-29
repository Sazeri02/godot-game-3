"""The berth on the quay matches both the pickup and fishing boat trailer."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from freight_check import *


def marina(data):
    a = Assembly(data[570])
    p = data[570]["passages"]["Entry"]
    shed = a.posed({p["driver"]: p["open"]})
    truck, trailer, boat = [Assembly(data[i]) for i in [1, 87, 325]]
    delta = truck.anchors["Hitch"] - trailer.anchors["Tow"]
    offset = trailer.anchors["Load"] - boat.anchors["Keel"]
    rig = np.concatenate(
        [
            truck.geom(),
            trailer.geom() + delta,
            boat.geom(skip=("Cradle",)) + delta + offset,
        ]
    )
    lo = rig.min((0, 1))
    hi = rig.max((0, 1))
    free = Clearances()
    print("Trailer offset", delta, "full train dimensions", hi - lo)
    stop = a.anchors["TowPosition"] + [0, 0.0021, 0]
    outside = p["point"][2] - stop[2] - lo[2] + 1.2
    assert hi[2] + stop[2] < p["point"][2] - 0.2
    sample_translations(
        free,
        "Shed",
        rig + stop,
        shed,
        np.array([0, 0, 1]),
        np.linspace(outside, 0.0, 81),
    )
    for pos in np.linspace(0, p["open"], 23):
        shape = a.posed({p["driver"]: pos})
        free.pair("parked", round(pos, 4), tree(rig + stop), tree(shape), shape)
    free.finish(
        "Backing fishing boat #325 from quay through lifted door, closing with boat inside"
    )


if __name__ == "__main__":
    marina(models())
