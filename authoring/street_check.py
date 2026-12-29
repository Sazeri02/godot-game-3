"""Test the delivered street meshes in Godot axes. Includes travel through
openings, insertion of mail, seat contact and full linked movement."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *
from freight_check import sample_translations
from clearance import overlap
from driveways import loaded
from mathutils import Vector


def samples(a):
    r = a.entry
    if r.get("pumpjack"):
        for angle in np.linspace(0, 360, 121):
            yield {"Crank": angle}
        return
    followers = {k for sub in r.get("drive_ratios", {}).values() for k in sub}
    names = [k for k in r["motion"] if k not in followers]
    for values in zip(*(a.values(k, 43) for k in names)):
        yield dict(zip(names, values))
    if r.get("display_pose"):
        yield r["display_pose"]
    if len(names) > 1:
        # Independently pose a single door, crank, seat or valve at a time
        # against the others in their rest positions.
        for k in names:
            for x in a.values(k, 13):
                yield {k: x}


def hay_travel(a, free):
    """Match Street.unroll, including the scale of the loose hay at both ends."""
    plan = a.entry["unwind"]
    start = a.points["Swath"]
    axle = a.points["Roll"]
    for distance in np.linspace(0, plan["travel"], 109):
        r = math.sqrt(plan["radius"] ** 2 - distance * plan["thickness"] / math.pi)
        q = math.degrees(-2 * distance / (r + plan["radius"]))
        assert a.entry["motion"]["Roll"]["range"][0] <= q <= 0
        roll = (
            (a.transformed("Roll", q) - axle)
            * [1, r / plan["radius"], r / plan["radius"]]
            + axle
            + [0, r - plan["radius"], -distance]
        )
        sheet = (a.geom("Swath") - start) * [1, 1, 1 + distance / plan["span"]] + start
        # The skirt of the roll is faceted. At worst the sag between
        # successive vertices is r * (1 - cos(pi/36)).
        low = roll[:, :, 1].min()
        assert plan["thickness"] - 0.0001 <= low < plan["thickness"] + 0.0028
        free.pair(
            "Unroll",
            distance,
            tree(roll),
            tree(np.concatenate([sheet, a.geom("Hull")])),
            sheet,
        )
    return 109


def sweep(data, free):
    total = 0
    for i, r in data.items():
        if not r.get("motion"):
            continue
        a = Assembly(r)
        if r.get("unwind"):
            total += hay_travel(a, free)
            continue
        reference = a.posed_parts({})
        controls = (
            set(r["motion"])
            | set(r.get("counterturn", {}))
            | {fall["cable"] for fall in r.get("falls", [])}
        )
        controls |= {
            pair[label] for pair in r.get("rams", []) for label in ("body", "rod")
        }
        if r.get("pumpjack"):
            controls.add("Pitman")
        if web := r.get("web_seat"):
            controls.add(web["node"])
        fixed = [p for k, p in reference.items() if k not in controls]
        base = tree(np.concatenate(fixed)) if fixed else None
        for pose in samples(a):
            bodies = {
                str(i) + "/" + k: obj
                for k, obj in a.posed_parts(pose).items()
                if k in controls
            }
            free.check(pose, bodies, base)
            total += 1
    print("Street joint configurations", total)


def cuboid(floor, size):
    verts = (
        np.array(list(itertools.product([-0.5, 0.5], [0, 1], [-0.5, 0.5]))) * size
        + floor
    )
    indices = []
    for axis in [0, 1, 2]:
        for edge in [0, 1]:
            a, b, c, d = [i for i in range(8) if (i >> axis) & 1 == edge]
            indices.extend([[a, b, c], [b, c, d]])
    return verts[indices]


def insert(free, label, asset, pose, floor, size, travel=1.89):
    geo = asset.posed(pose)
    item = cuboid(floor + np.array([0, 0.002, 0]), size)
    sample_translations(
        free, label, item, geo, np.array([0, 0, 1]), np.linspace(0, travel, 45)
    )


def correspondence(data, free):
    n = free.count
    if 914 in data:
        asset = Assembly(data[914])
        boxes = asset.entry["lockers"]
        assert len(boxes) == 16
        opened = {slot["control"]: -90 for slot in boxes}
        for slot in boxes:
            k = slot["control"]
            for pose in [{k: -90}, opened]:
                insert(
                    free, k, asset, pose, asset.anchors[slot["anchor"]], slot["clear"]
                )
    if 912 in data:
        box = Assembly(data[912])
        insert(
            free,
            "Rural mail",
            box,
            {"Flap": 96},
            box.anchors["Mail"],
            box.entry["mail_size"],
        )
    if 906 in data:
        phone = Assembly(data[906])
        for angle in (-92, -101):
            insert(
                free,
                "Phone",
                phone,
                {"Door": angle},
                phone.anchors["Stand"],
                [0.56, 1.79, 0.384],
            )
    print("Mail and kiosk passage samples", free.count - n)


def sit(data):
    count = 0
    for i, r in data.items():
        seats = r.get("seats", [])
        if not seats:
            continue
        frame = Assembly(r)
        bodies = tree(frame.geom())
        for seat in seats:
            label = seat["anchor"]
            point = frame.anchors[label]
            hit = bodies.ray_cast(
                Vector(point + [0, 0.067, 0]), Vector((0, -1, 0)), 0.14
            )
            error = hit[3] - 0.067 if hit[0] != None else 100
            assert abs(error) < 0.004, (i, label, error)
            assert abs(np.linalg.norm(seat["forward"]) - 1) < 0.00001
            count += 1
    print("Seats at contact", count)


def passage(records, street, free):
    n = free.count
    truck = loaded(records)
    truck[:, :, 1] += 0.00025 - truck[:, :, 1].min()  # rest on the lowest tire lug
    for i, r in street.items():
        if not "opening" in r:
            continue
        frame = Assembly(r)
        base = frame.anchors["Passage"]
        geo = frame.posed(r.get("display_pose", {})) - base
        width, height = r["opening"]
        hits = overlap(geo, width, 0.013, height)
        if len(hits):
            print("Obstructed", i, len(hits), hits[0])
            free.issues[(i, "passage")] += 1
        for angle in (0, 180):
            sample_translations(
                free,
                (i, angle),
                truck @ rot(angle).T,
                geo,
                np.array([0, 0, 1]),
                np.linspace(-8, 8, 129),
            )
    print("Loaded pickup checks", free.count - n)


def promenade(data, free):
    # Check the park kit against its actual neighbors, including movables
    # carried by the bicycle. The rack holds the front tyre off the ground.
    if 930 in data:
        rack = Assembly(data[908])
        bike = Assembly(data[930])
        radius = bike.entry["wheel_radius"]
        wheelbase = bike.entry["wheelbase"]
        assert (
            abs(
                wheelbase - np.linalg.norm(bike.anchors["Front"] - bike.anchors["Rear"])
            )
            < 0.00001
        )
        fixed = tree(rack.geom())
        n = free.count
        for direction in [0, 180]:
            for phase in range(0, 360, 15):
                bikes = {}
                for j in range(4):
                    slot = rack.anchors["Bike" + str(j + 1)]
                    basis = rot(direction) @ rot(
                        -math.degrees(math.asin(slot[1] / wheelbase)), "x"
                    )
                    offset = slot + [0, radius, 0] - basis @ bike.points["FrontWheel"]
                    assert (
                        abs((basis @ bike.points["RearWheel"] + offset)[1] - radius)
                        < 0.00001
                    )
                    frame = (
                        bike.posed(
                            {
                                "FrontWheel": phase,
                                "RearWheel": phase + j * 7,
                                "PedalL": phase + 68 * j,
                            }
                        )
                        @ basis.T
                        + offset
                    )
                    low = frame[:, :, 1].min()
                    assert -0.001 < low < 0.004, low
                    bikes["Dock " + str(j + 1)] = frame
                free.check((direction, phase), bikes, fixed)
        print("Parked bicycle pairs and rack", free.count - n)
    if 924 in data:
        ride = Assembly(data[924])
        low = []
        for angle in ride.values("Balance", 89):
            y = ride.transformed("Balance", angle)[:, :, 1].min()
            assert y >= 0, ("Seesaw ground", y, angle)
            low.append(y)
        assert max(low[0], low[-1]) < 0.012
    if 928 in data:
        well = Assembly(data[928])
        for lift in well.values("Bucket"):
            parts = well.posed_parts({"Bucket": lift})
            tail = parts["Rope"][:, :, 1].min()
            top = parts["Bucket"][:, :, 1].max()
            assert -0.00005 < tail - top < 0.002, (tail - top, lift)
    if 929 in data:
        hall = Assembly(data[929])
        insert(
            free,
            "Pavilion",
            hall,
            {},
            hall.anchors["Stage"],
            [1.23, 2.021, 1.065],
            4.18,
        )


def cartage(records, street, free):
    from coupling import measure

    if 944 not in street:
        return
    r = street[944]
    wagon = Assembly(r)
    pickup = Assembly(records[1])
    hits = measure(
        pickup.geom(), wagon.geom(), wagon.anchors["Tow"], pickup.anchors["Hitch"]
    )
    assert not hits, hits
    assert abs(pickup.anchors["Hitch"][1] - wagon.anchors["Tow"][1]) < 0.0001
    print("Hay wagon articulation 19 positions")
    n = free.count
    empty = wagon.geom(skip=("Bales",))
    spec = r["wagon"]
    payloads = []
    for i in spec["loads"]:
        load = Assembly(records[i]).geom()
        middle = (load.min((0, 1)) + load.max((0, 1))) * 0.5
        middle[1] = load[:, :, 1].min()
        payloads.append(load - middle + np.array([0, 0.0007, 0]))
    bays = ["FrontLoad", "RearLoad"]
    for p, load in enumerate(payloads):
        for anchor in bays:
            q = load + wagon.anchors[anchor]
            sample_translations(
                free,
                (spec["loads"][p], anchor),
                q,
                empty,
                np.array([0, 1, 0]),
                np.linspace(2.1, 0, 23),
            )
        first = tree(load + wagon.anchors["FrontLoad"])
        for j, other in enumerate(payloads):
            free.pair(
                ("two loads", p, j), 0, first, tree(other + wagon.anchors["RearLoad"])
            )
    stack = wagon.geom("Bales")
    sample_translations(
        free, "Lift straw", stack, empty, np.array([0, 1, 0]), np.linspace(1.2, 0, 25)
    )
    if 951 in street:
        cargo = Assembly(street[951]).geom() @ rot(90).T
        center = (cargo.max((0, 1)) + cargo.min((0, 1))) * 0.5
        center[1] = cargo[:, :, 1].min()
        sample_translations(
            free,
            "Straw pyramid",
            cargo - center + wagon.anchors["Platform"] + [0, 0.002, 0],
            empty,
            np.array([0, 1, 0]),
            np.linspace(1.21, 0, 26),
        )
    print("Farm deliveries", free.count - n)


def campsite(street, free):
    if 989 in street:
        a = Assembly(street[989])
        canoe = a.geom("Canoe")
        dock = a.geom(skip=("Canoe",))
        sample_translations(
            free, "Canoe", canoe, dock, np.array([0, 1, 0]), np.linspace(0, 1.197, 57)
        )
        sample_translations(
            free,
            "Launch",
            canoe + [0, 1.048, 0],
            dock,
            np.array([1, 0, 0]),
            np.linspace(0, 2.851, 71),
        )
        for s in [-1, 1]:
            foot = np.array([0.663, 1.425, 0.834 * s])
            top = tree(canoe).ray_cast(Vector(foot), Vector((0, -1, 0)), 0.1)
            seat = tree(dock).ray_cast(Vector(foot), Vector((0, -1, 0)), 0.1)
            assert top[0] != None and seat[0] != None and 0 < seat[3] - top[3] < 0.0021
    if all(i in street for i in (980, 984, 986)):
        tent, lamp, roll = [Assembly(street[i]) for i in (980, 984, 986)]
        mattress = roll.geom() + tent.anchors["Bed"]
        light = lamp.geom() + tent.anchors["Lamp"]
        sample_translations(
            free,
            "Bedroll",
            mattress,
            np.concatenate([tent.geom(), light]),
            np.array([0, 0, 1]),
            np.linspace(0, 3.12, 49),
        )
        sample_translations(
            free,
            "Lantern",
            light,
            np.concatenate([tent.geom(), mattress]),
            np.array([0, 0, 1]),
            np.linspace(0, 2.693, 49),
        )
        for angle in np.linspace(-93, 93, 31):
            obj = lamp.posed({"Handle": angle})
            free.pair(
                "Lamp hook", angle, tree(obj + tent.anchors["Lamp"]), tree(tent.geom())
            )
        sample_translations(
            free,
            "Pillow",
            roll.geom("Pillow"),
            roll.geom(skip=("Pillow",)),
            np.array([0, 1, 0]),
            np.linspace(0.012, 1.117, 27),
        )
    if 983 in street:
        g = Assembly(street[983])
        sample_translations(
            free,
            "Supper",
            g.geom("Supper"),
            g.posed({"Lid": -104}, hide=("Supper",)),
            np.array([0, 1, 0]),
            np.linspace(0, 1.64, 57),
        )
    if 982 in street:
        seat = Assembly(street[982])
        for q in np.linspace(0, 38, 40):
            shift = 0.307 * math.sin(math.radians(q)) + 0.258 * (
                math.cos(math.radians(q)) - 1
            )
            parts = seat.posed_parts({"Fold": q})
            for part in ["Fold", "Inner"]:
                assert abs(parts[part][:, :, 1].min() + shift) < 0.0027
            assert abs(parts["Sling"][:, :, 1].max() - shift - 0.612) < 0.0001


def alpine(street, free):
    for k, key in ((974, "Letter"), (979, "Tube")):
        if k not in street:
            continue
        model = Assembly(street[k])
        direction = np.array([0.36, 0, 1] if k == 974 else [0, 1, 0])
        sample_translations(
            free,
            (k, key),
            model.geom(key),
            model.geom(skip=(key,)),
            direction,
            np.linspace(0.013 if k == 974 else 0, 1.872, 67),
        )
    if 977 in street:
        box = Assembly(street[977])
        sample_translations(
            free,
            "Ski first aid",
            box.geom("Pack"),
            box.posed({"Door": -98}, hide=("Pack",)),
            np.array([0, 0, 1]),
            np.linspace(0, 1.413, 57),
        )
    if 976 in street:
        chair = Assembly(street[976])
        # A rolling grip tilts while the seat stays vertical. Test a cylinder
        # throughout and probe both wheels for a one-millimetre running gap.
        fixed = chair.anchors["Cable"]
        a = np.linspace(0, math.tau, 33)
        loops = [
            np.array([np.cos(a) * 0.048, np.sin(a) * 0.048, np.ones_like(a) * z]).T
            for z in [-1.25, 1.25]
        ]
        cable = np.array(
            [
                tri
                for k in range(32)
                for tri in (
                    (loops[0][k], loops[0][k + 1], loops[1][k]),
                    (loops[1][k], loops[0][k + 1], loops[1][k + 1]),
                )
            ]
        )
        for q in np.linspace(-23, 23, 47):
            ax = rot(q, "x")
            obj = tree(chair.posed({"SafetyBar": -65, "Carriage": q}))
            free.pair("Cable", q, obj, tree(cable @ ax.T + fixed))
            for z in [-0.255, 0.255]:
                hit = obj.ray_cast(
                    Vector(fixed + ax @ [0, 0, z]), Vector(ax @ [0, 1, 0]), 0.11
                )
                assert hit[3] is not None and 0.048 < hit[3] < 0.0501, (q, z, hit)
    if 970 in street:
        frame = Assembly(street[970])
        sample_translations(
            free,
            "Rental",
            frame.geom("Skis"),
            frame.geom("Hull"),
            np.array([0, 0.328, 0.897]),
            np.linspace(0, 1.341, 57),
        )


def harbour(street, free):
    if 969 in street and all(i in street for i in [960, 962, 967, 968]):
        pier = Assembly(street[969])
        platform = pier.posed({"Needle": -47})
        gear = {}
        for key, number in [
            ("Bitts", 960),
            ("Rescue", 967),
            ("Fishing", 968),
            ("Rail", 962),
            ("RailR", 962),
        ]:
            prop = Assembly(street[number])
            attachment = prop.anchors.get("Quay", np.zeros(3))
            pose = {"Float1": -0.064, "Float2": -0.064} if number == 968 else {}
            scale = street[969]["rail_scale"] if number == 962 else 1.0
            v = (
                (prop.posed(pose) - attachment) * scale
                + pier.anchors[key]
                + np.array([0, 0.00047, 0] if number != 962 else [0, 0, 0.00044])
            )
            gear[key] = v
        free.check("Fuel dock", gear, tree(platform))
    if 962 in street:
        fender = Assembly(street[962])
        assert abs(fender.geom()[:, :, 2].min() - fender.anchors["Quay"][2]) < 0.0001
    if 964 in street:
        a = Assembly(street[964])
        catch = cuboid(a.anchors["Catch"] + [0, 0.002, 0], [0.323, 0.187, 0.346])
        sample_translations(
            free,
            "Lobster pot",
            catch,
            a.posed({"Hatch": 105}),
            np.array([0, 1, 0]),
            np.linspace(0, 1.419, 61),
        )
    if 967 in street:
        a = Assembly(street[967])
        sample_translations(
            free,
            "Throw ring",
            a.geom("Ring"),
            a.geom(skip=("Ring",)),
            np.array([0, 0, 1]),
            np.linspace(0, 0.819, 43),
        )
    if 965 in street:
        a = Assembly(street[965])
        boat = a.geom("Dinghy")
        stand = a.geom("Hull")
        hulltree = tree(stand)
        lift = np.array([0, street[965]["launch"]["lift"], 0])
        p = a.points["Dinghy"]
        for q in np.linspace(0, 1, 42):
            free.pair("Lower dinghy", q, hulltree, tree(boat + q * lift))
        for q in np.linspace(0, 180, 73):
            upright = moved(boat, p, rot(q, "z"), lift)
            free.pair("Right dinghy", q, hulltree, tree(upright))
        frame = tree(upright)
        for anchor in ["Row", "Waterline"]:
            peg = moved(a.anchors[anchor], p, rot(180, "z"), lift)
            if anchor == "Row":
                hit = frame.ray_cast(
                    Vector(peg + [0, 0.143, 0]), Vector((0, -1, 0)), 0.23
                )
                assert hit[3] != None and abs(hit[3] - 0.143) < 0.001
            else:
                assert (
                    upright[:, :, 1].min() + 0.216
                    < peg[1]
                    < upright[:, :, 1].max() - 0.215
                )
        contact = tree(boat)
        for s in [-1, 1]:
            for x, z in [(0.708, 0.572), (0.694, -0.848)]:
                hit = contact.ray_cast(
                    Vector([s * x, 0.713, z]), Vector((0, 1, 0)), 0.03
                )
                assert hit[0] != None and 0.0039 < hit[3] < 0.0088, hit
        print("Dinghy, 4 supports, 42 lifts and 73 rotations")


def gather(street, free):
    for i, r in street.items():
        if spec := r.get("crop"):
            a = Assembly(r)
            fruit = a.geom(spec["node"])
            hull = a.geom(skip=(spec["node"],))
            assert abs(np.linalg.norm(np.array(spec["exit"])) - 1) < 0.00001
            sample_translations(
                free,
                ("Pick", i, spec["kind"]),
                fruit,
                hull,
                np.array(spec["exit"]),
                np.linspace(spec["release"], 1.45, 57),
            )


def main():
    d = models()
    street = {i: r for i, r in d.items() if 860 <= i <= 1019 and r.get("revision") == 4}
    if "--draft" not in sys.argv:
        assert len(street) == 160
    if "--ids" in sys.argv:
        ids = list(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
        street = {i: street[i] for i in ids}
    free = Clearances()
    if 1013 in street:
        booth = Assembly(street[1013])
        sample_translations(
            free,
            "Photo",
            booth.geom("PrintOut"),
            booth.geom(skip=("PrintOut",)),
            np.array([0.0, 0.0, 1.0]),
            np.linspace(0, 0.453, 29),
        )
    if 1009 in street:
        frame = Assembly(street[1009])
        sample_translations(
            free,
            "Flowers",
            frame.geom("Bouquet"),
            frame.geom(skip=("Bouquet",)),
            np.array([0.0, 1.0, 0.0]),
            np.linspace(0, 1.36, 51),
        )
    if 1005 in street:
        field = Assembly(street[1005])
        sample_translations(
            free,
            "Vials",
            field.geom("Carrier"),
            field.geom(skip=("Carrier",)),
            np.array([0.0, 0.0, 1.0]),
            np.linspace(0, 1.14, 31),
        )
    if 1003 in street:
        site = Assembly(street[1003])
        sample_translations(
            free,
            "Dome",
            site.geom("Dome"),
            site.geom(skip=("Dome",)),
            np.array([0.0, 1.0, 0.0]),
            np.linspace(0, 2.34, 49),
        )
    if 999 in street:
        rig = Assembly(street[999])
        sample_translations(
            free,
            "Pan",
            rig.geom("Catch"),
            rig.geom(skip=("Catch", "Jets")),
            np.array([0.0, 0.0, 1.0]),
            np.linspace(0, 2.34, 46),
        )
    if 993 in street:
        rack = Assembly(street[993])
        sample_translations(
            free,
            "Sample",
            rack.geom("Sample"),
            rack.geom(skip=("Sample",)),
            np.array([0.0, 1.0, 0.0]),
            np.linspace(0, 1.22, 43),
        )
    if 991 in street:
        from rail_check import run

        run(d, 991)
        cart = Assembly(street[991])
        sample_translations(
            free,
            "Ore",
            cart.geom("Ore"),
            cart.geom(skip=("Ore",)),
            np.array([0.0, 1.0, 0.0]),
            np.linspace(0, 1.59, 49),
        )
    campsite(street, free)
    alpine(street, free)
    harbour(street, free)
    gather(street, free)
    cartage(d, street, free)
    promenade(street, free)
    correspondence(street, free)
    passage(d, street, free)
    sweep(street, free)
    sit(street)
    free.finish("Street props")


if __name__ == "__main__":
    main()
