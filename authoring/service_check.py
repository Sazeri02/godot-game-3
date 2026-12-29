"""Cycle the moving stands with the shipping truck, power unit and tire meshes."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def hoists(items):
    car = Assembly(items[1]).geom()
    c = Clearances()
    for i in [437, 438]:
        m = Assembly(items[i])
        spec = m.entry["service_lift"]
        driver = spec["driver"]
        base = tree(m.geom("Hull"))
        ground = np.array(m.anchors["VehicleSeat"])
        assert (
            np.allclose(ground, m.anchors["Vehicle"])
            and abs(ground[1] - spec["lift"]) < 1e-5
        )
        full = m.geom()
        for k, at in m.anchors.items():
            if k.startswith("Pad_"):
                dist = tree(car + ground).ray_cast(at, (0, 1, 0), 0.001)[3]
                print(
                    i,
                    k,
                    round(1000 * dist, 3) if dist is not None else "unsupported",
                    "mm",
                )
                assert dist is not None and 0.0 <= dist < 0.0004
        c.check((i, "rest"), {driver: car + ground}, tree(full))
        for q in np.linspace(
            max(m.entry["motion"][driver]["range"][0], 0.0007 - spec["lift"]),
            m.entry["motion"][driver]["range"][1],
            35,
        ):
            parts = m.posed_parts({driver: q}, hide=["Hull"])
            # The support and load translate together. Test the load against
            # the non-translating components and the moving links below.
            pack = {name: t for name, t in parts.items() if i == 438 or name == driver}
            pack["Pickup"] = car + ground + [0, q, 0]
            c.check(q, pack, base)
    m = Assembly(items[437])
    ground = m.anchors["VehicleSeat"]
    spec = m.entry["service_lift"]
    park = spec["park"]
    pos = car + [0, 0.0007, 0]
    obs = tree(np.concatenate([pos, m.geom("Hull")]))
    for step in range(91):
        parked = max(min((step - 30) / 30, 1), 0)
        open_angle = max((step - 60) / 30, 0)
        pose = {
            "Carriage": max(
                (park + ground[1] - 0.0007) * step / 30, park + ground[1] - 0.0007
            )
            - ground[1]
            + 0.0007
        }
        for k, v in m.entry["motion"].items():
            if k.startswith("Arm_"):
                pose[k] = open_angle * max(v["range"], key=abs)
            if k.startswith("Reach_"):
                pose[k] = parked * min(v["range"])
        p = m.posed_parts(pose, hide=["Hull"])
        c.check(step, p, obs)
    folded = tree(np.concatenate([m.geom("Hull")] + list(p.values())))
    for offset in np.linspace(-6, 6, 31):
        car_at = pos + [0, 0, offset]
        c.pair("Drive through folded arms", offset, folded, tree(car_at), car_at)
    c.finish("Pickup lifts, scissor links, nested arm slides and drive-through")


def lift_motor(items):
    m = Assembly(items[439])
    c = Clearances()
    engine = Assembly(items[57])
    base = tree(m.geom("Hull"))
    block = engine.geom() + m.anchors["Engine"]
    basket = tree(m.geom("Sling"))
    c.pair("Motor in sling", 0, basket, tree(block), block)
    # The four feet must bear on the cross-pieces.
    for key, at in engine.anchors.items():
        if key.startswith("Bolt_"):
            d = basket.ray_cast(
                at + m.anchors["Engine"] + [0, 0.001, 0], (0, -1, 0), 0.002
            )[3]
            assert d is not None and 0.00099 < d < 0.00151
    for a in m.values("Boom", 41):
        pose = {"Boom": a}
        parts = m.posed_parts(pose, hide=["Hull"])
        tf = m.transforms(pose)["Mount_Engine"]
        assert np.allclose(np.array(tf.to_3x3()), np.eye(3), atol=1e-5)
        motors = block + np.asarray(tf.translation)
        assert min(motors[:, :, 1].ravel()) > 0.15
        all_parts = np.concatenate([parts["Chain"], parts["Sling"], motors])
        c.check(a, {"Raised load": all_parts}, base)
        c.check(
            a,
            {
                "Hydraulics": np.concatenate([parts["JackTube"], parts["JackPlunger"]]),
                "Load": np.concatenate([parts["Sling"], motors]),
                "Boom": parts["Boom"],
            },
            skip=[("Boom", "Hydraulics")],
        )
    c.finish("Loaded engine crane")


def changers(items):
    c = Clearances()
    tool = Assembly(items[441])
    wheel = Assembly(items[25])
    seat = tool.anchors["WheelSeat"]
    tire = (wheel.geom() - wheel.anchors["Axle"]) @ rot(90, "z").T + seat
    table = tree(tool.geom("Turntable"))
    c.pair("Rim and table", 0, table, tree(tire), tire)
    assert table.overlap(tree(tire - [0, 0.0007, 0]))
    unit = tree(tool.geom("Hull"))
    for a in tool.values("Turntable", 36):
        tread = tool.transformed("Turntable", a, tire)
        c.check(a, {"Tire": tread, "Duck head": tool.transformed("Head", -0.038)}, unit)
    jack = Assembly(items[440])
    unit = tree(jack.geom("Hull"))
    for q in jack.values("Arm", 55):
        rig = jack.posed_parts({"Arm": q, "Handle": q - 6}, hide=["Hull"])
        c.check(q, rig, unit, skip=[("Arm", "Saddle")])
        at = jack.transforms({"Arm": q})["Mount_Pad"]
        assert np.allclose(np.asarray(at.to_3x3()), np.eye(3), atol=1e-6)
    c.finish("Wheel changer and saddle level")


def cards(items):
    c = Clearances()
    m = Assembly(items[459])
    slots = m.entry["illustrations"]
    frame = tree(m.geom(skip=slots))
    faces = {}
    for slot, spec in slots.items():
        piece = Assembly(items[spec["id"]])
        pos = m.anchors[slot]
        card = (piece.geom() - piece.anchors["Back"]) @ rot(spec["roll"], "z").T + pos
        faces[slot] = card
        # Test both paper seating and unobstructed access in front of the board.
        for offset in np.linspace(0, 0.128, 6):
            approach = card + [0, 0, offset]
            c.pair(slot, offset, frame, tree(approach), approach)
    c.check("Replacement cards", faces, frame)
    c.finish("Corkboard")


def layouts(items):
    from interiors import machines, wheel_change, dispatch

    c = Clearances()
    for key, layout in [
        ("Desk", dispatch(items)),
        ("Motor", machines(items)),
        ("Bluebell", wheel_change(items)),
        ("Post", wheel_change(items, 437, rise=0.728)),
    ]:
        blocks = {}
        for label, spec in layout.items():
            a = Assembly(items[spec["id"]])
            tri = a.posed(spec.get("pose", {}), spec.get("hide", []))
            geo = (
                tri @ rot(spec.get("roll", 0), "z").T @ rot(spec["yaw"]).T + spec["at"]
            )
            assert geo[:, :, 1].min() > -0.001, label
            blocks[label] = geo
        c.check(key, blocks)
    c.finish("Complete shop assemblies")


if __name__ == "__main__":
    data = models()
    cards(data)
    layouts(data)
    if "--layouts" in sys.argv:
        sys.exit()
    if "--machinery" not in sys.argv:
        hoists(data)
    if "--hoists" not in sys.argv:
        if "--tools" not in sys.argv:
            lift_motor(data)
        changers(data)
