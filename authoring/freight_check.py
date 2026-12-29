"""Check approach, deck datum, open-door travel and simultaneous staging.
Pallet travel starts on the platform. Transfer over a closed tailgate
or the gap from the parked truck to the platform is a separate lift.
"""

import sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def sample_translations(free, key, mesh, stationary, normal, distances):
    # Move the fixed mesh into vehicle space after discarding triangles
    # outside its swept axis-aligned bounds. Build the large vehicle BVH once.
    moving = tree(mesh)
    a, b = mesh.min((0, 1)), mesh.max((0, 1))
    low, high = stationary.min(axis=1), stationary.max(axis=1)
    for distance in distances:
        offset = distance * normal
        overlap = ((low <= b + offset) & (high >= a + offset)).all(1)
        if not np.any(overlap):
            free.count += 1
            continue
        candidates = stationary[overlap]
        free.pair(
            key, round(distance, 4), moving, tree(candidates - offset), candidates
        )


def rail_siding(data, work, free):
    line = work.anchors["Track_1"]
    road = Assembly(data[690])
    shape = work.geom()
    R = rot(-90)
    assert np.allclose(
        work.anchors["RailIn"], road.anchors["In"] @ R.T + line, atol=0.0001
    )
    assert np.allclose(
        work.anchors["RailOut"],
        road.anchors["Out"] @ R.T + work.anchors["Track_2"],
        atol=0.0001,
    )
    for k in ("Track_1", "Track_2"):
        free.pair(
            ("rail", k),
            0,
            tree(road.geom() @ R.T + work.anchors[k]),
            tree(shape),
            shape,
        )
    start = work.anchors["RailIn"]
    stop = work.anchors["RailOut"]
    for i in range(1205, 1215):
        unit = Assembly(data[i]).geom() @ R.T + start
        sample_translations(
            free,
            (550, i, "rail siding"),
            unit,
            shape,
            np.array([1, 0, 0]),
            np.linspace(-6, stop[0] - start[0] + 6, 61),
        )
    print("Two 12 m tracks, 10 rail units, 610 passes at the rear platform")


def freight_checks(data, ids):
    tops = json.loads((ROOT / "game/inspection/data/deck_tops.json").read_text())
    fit = json.loads((ROOT / "game/inspection/data/fit.json").read_text())
    free = Clearances()
    total = 0

    def truck_load(vehicle, cargo):
        bed = vehicle.anchors["Deck"].copy()
        bed[1] += (
            tops.get(str(vehicle.entry["id"]), {}).get(str(cargo.entry["id"]), 0)
            + 0.0005
        )
        angle, offset = fit[str(vehicle.entry["id"])][str(cargo.entry["id"])]
        bed[2] += offset
        obj = cargo.geom()
        center = (obj.min((0, 1)) + obj.max((0, 1))) * 0.5
        center[1] = obj[:, :, 1].min()
        return np.concatenate([vehicle.geom(), (obj - center) @ rot(angle).T + bed])

    for i in ids:
        record = data[i]
        bays = record.get("berths", {})
        if not bays:
            continue
        work = Assembly(record)
        pose = {}
        for port in bays:
            p = record["passages"][port]
            if p.get("driver"):
                pose[p["driver"]] = p["open"]
        shape = work.posed(pose)
        house = tree(shape)
        shut = work.geom()
        if i == 550:
            rail_siding(data, work, free)
        staged = {}
        for bay, spec in bays.items():
            carrier = Assembly(data[spec["carrier"]])
            try:
                cargo = Assembly(data[spec["cargo"]])
            except KeyError:
                raise ValueError(spec)
            p = record["passages"][bay]
            normal = np.array(p["normal"])
            assert np.linalg.norm(normal - [0, 0, 1]) < 0.0001
            car = truck_load(carrier, cargo)
            spot = work.anchors[spec["truck"]]
            stage = work.anchors[spec["stage"]]
            clear = stage[1] - spot[1] - carrier.anchors["Deck"][1]
            assert abs(clear) < 0.0001, (i, bay, clear)
            assert abs(spot[0] - stage[0]) < 0.0001
            car = car + spot + [0, 0.0021, 0]
            staged["Truck " + bay] = car
            for label, wall in [("parked", shape), ("closed", shut)]:
                sample_translations(
                    free, (i, bay, label), car, wall, normal, np.linspace(4.2, 0, 17)
                )
            load = cargo.geom()
            center = (load.min((0, 1)) + load.max((0, 1))) * 0.5
            center[1] = load[:, :, 1].min()
            load = load - center + stage + [0, 0.002, 0]
            staged["Cargo " + bay] = load

            def supported(pt):
                pos, _, _, dist = house.ray_cast(pt + [0, 0.067, 0], (0, -1, 0), 0.118)
                return pos is not None and abs(dist - 0.067) < 0.003

            sample_translations(
                free,
                (i, bay, "platform"),
                load,
                shape,
                -normal,
                np.linspace(0, spec["travel"], 27),
            )
            for travel in [0, spec["travel"]]:
                for x in [-0.392, 0, 0.392]:
                    for t in [-0.319, 0.319]:
                        pt = stage - normal * travel + [x, 0, t]
                        assert supported(pt), (i, bay, "missing deck", pt)
            total += 1
        free.check(i, staged, house)
    assert total
    print(total, "loading berths with matching truck deck, supports both ends")
    free.finish("Backing loaded trucks and moving pallets through raised doorways")


if __name__ == "__main__":
    data = models()
    freight_checks(
        data,
        (
            [int(x) for x in sys.argv[sys.argv.index("--ids") + 1].split(",")]
            if "--ids" in sys.argv
            else sorted(data)
        ),
    )
