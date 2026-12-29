"""Pass Bluebell and the tiered wedding cake through the tag-marked openings.
Straight, level clearance is checked at sill height. Road slope and suspension
are deliberately outside this fit test.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def loaded(records):
    pickup = Assembly(records[1])
    sweet = Assembly(records[210]).geom()
    center = (sweet.max((0, 1)) + sweet.min((0, 1))) * 0.5
    center[1] = sweet[:, :, 1].min()
    cake = (sweet - center) * [-1, 1, -1] + pickup.anchors["Deck"] + [0, 0.00056, 0]
    return np.concatenate([pickup.geom(), cake])


def service_lift(a, truck, free):
    from freight_check import sample_translations

    link = a.entry["deploy"][0]
    key = link["driver"]
    pos = a.anchors["Raise"] + [0, 0.0021, 0]
    platform = a.geom("Platform")
    assert abs(platform[:, :, 1].max() - a.anchors["Raise"][1]) < 0.00001
    assert abs(a.anchors["Entry"][1] - a.anchors["Raise"][1] - link["travel"]) < 0.00001
    for yaw in [0, 180]:
        car = truck @ rot(yaw).T
        assert np.max(np.abs(car[:, :, 2])) < 4
        parked = car + pos
        sample_translations(
            free,
            (587, "arrival", yaw),
            parked,
            a.posed({key: link["start"]}),
            np.array([0, 0, 1]),
            np.linspace(8, 0, 41),
        )
        # The truck rolls on after the door clears the platform. The
        # platform then follows the last sixteen degrees of travel.
        body = tree(parked)
        for t in np.linspace(0, 1, 51):
            theta = link["start"] * (1 - t) + link["stop"] * t
            shape = a.posed({key: theta}) - [0, link["travel"] * t, 0]
            free.pair((587, "rising", yaw), round(theta, 4), body, tree(shape), shape)
    print(
        "Chamber platform",
        link["travel"],
        "metres, low arrival and lift in both directions",
    )


def check(records, paths):
    truck = loaded(records)
    free = Clearances()
    for ident, label, inside, both in paths:
        shop = Assembly(records[ident])
        spec = shop.entry["passages"][label]
        p = np.array(spec["point"])
        normal = np.array(spec["normal"])
        up = np.array([0, 1, 0])
        orient = np.stack([np.cross(up, normal), up, normal])
        height = spec["point"][1] - 0.038 + 0.0021
        pose = {spec["driver"]: spec["open"]} if "driver" in spec else {}
        for other in spec.get("also_open", []):
            p2 = shop.entry["passages"][other]
            pose[p2["driver"]] = p2["open"]
        shape = shop.posed(pose)
        if ident == 587:
            service_lift(shop, truck, free)
        if ident == 529 and label == "Entry":
            occupied = {}
            for key, anchor in shop.anchors.items():
                if not key.startswith("Stall_"):
                    continue
                angle = 180 if key.startswith("Stall_A") else 0
                occupied[key] = truck @ rot(angle).T + anchor + [0, 0.0021, 0]
            assert len(occupied) == 8
            free.check("electric stalls", occupied, tree(shape))
        lo, hi = shape.min(axis=1), shape.max(axis=1)
        for sign in ((-1, 1) if both else (-1,)):
            car = (truck @ rot(180 if sign < 0 else 0).T) @ orient
            car_tree = tree(car)
            start = car.min((0, 1))
            end = car.max((0, 1))
            for offset in np.linspace(4.67, -inside, 39):
                at = normal * offset + [p[0], height, p[2]]
                keep = np.all((hi >= at + start) & (lo <= at + end), axis=1)
                if not np.any(keep):
                    free.count += 1
                    continue
                sample = shape[keep] - at
                free.pair(
                    (ident, label),
                    round(offset, 3),
                    car_tree,
                    tree(sample),
                    sample + at,
                )
    free.finish("Pickup with cake, straight approach")


if __name__ == "__main__":
    data = models()
    paths = []
    for i, shop in data.items():
        for key, p in shop.get("passages", {}).items():
            if "drive_inside" in p:
                paths.append((i, key, p["drive_inside"], p.get("reverse", True)))
    if "--ids" in sys.argv:
        keys = set(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
        paths = [line for line in paths if line[0] in keys]
    assert paths
    check(data, paths)
