"""Check the assembled Buttercup barn and door alternatives using GLBs."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def doors(items):
    c = Clearances()
    b = Assembly(items[394])
    base = tree(b.geom("Hull"))
    for q in b.values("Leaf_0", 87):
        movers = {}
        for a, i, angle in (("Leaf_0", "Leaf_1", q), ("Leaf_3", "Leaf_2", -q)):
            movers[a] = b.transformed(a, angle)
            movers[i] = b.transformed(a, angle, b.transformed(i, -angle * 2))
        c.check(q, movers, base)
    barn = Assembly(items[390])
    base = tree(barn.geom(skip=("Slide_A", "Slide_B")))
    for q in barn.values("Slide_A", 51):
        c.check(
            q,
            dict(
                Slide_A=barn.transformed("Slide_A", q),
                Slide_B=barn.transformed("Slide_B", -q),
            ),
            base,
        )
    c.finish("Bifold and barn door travel")


def sockets(items):
    from clearance import overlap

    c = Clearances()
    barn = Assembly(items[390])
    roof = Assembly(items[391])
    stair = Assembly(items[398])
    landing = Assembly(items[397])
    pos = landing.anchors["Stair"] - stair.anchors["Top"]
    c.check("landing", dict(Stair=stair.geom() + pos), tree(landing.geom()))
    a = stair.geom() + pos
    assert -0.0001 <= a[:, :, 1].min() <= 0.0001
    assert abs(a[a[:, :, 1] < 2.64, :][:, 1].max() - 2.56) < 0.08
    assert abs(np.min(a[:, :, 2]) - 1.5) < 0.021
    rail = Assembly(items[400])
    for num in (390, 402):
        base = Assembly(items[num])
        cut = base.geom(skip=("PitCover",))
        c.check("well", dict(Pit=rail.geom()), tree(cut))
    vehicle = Assembly(items[1])
    car = vehicle.geom() @ rot(180).T + [0, 0.00075, 0]
    c.check("truck", dict(Car=car), tree(rail.geom()))
    assert abs(np.max(rail.geom()[:, :, 0]) - 0.575) < 0.01
    roofmesh = tree(roof.geom())
    for q in barn.values("Slide_A", 21):
        for l, s in [("Slide_A", 1), ("Slide_B", -1)]:
            v = barn.transformed(l, s * q)
            c.pair((l, "Roof"), q, roofmesh, tree(v), v)
    well = tree(barn.geom())
    for pos in np.linspace(-8, 1, 28):
        mesh = car + [0, 0, pos]
        c.pair("Doorway", pos, well, tree(mesh), mesh)
    fits = []
    shell = barn.geom()
    for n in range(1, 25):
        truck = items[n]
        width = 2 * max(abs(truck["minimum"][0]), truck["maximum"][0])
        h = truck["maximum"][1]
        if not len(overlap(shell, width + 0.12, 0.009, h + 0.05)):
            fits.append(n)
    print("Straight passage with 60 mm each side, 50 mm overhead", fits)
    height = items[1]["anchors"]["Deck"][1] + items[210]["size"][1]
    print("Loaded clearance", height)
    assert not len(overlap(shell, items[1]["size"][0] + 0.2, 0.009, height + 0.12))
    c.finish("Bay inserts, roof and pickup")


def high_bay(items):
    from interiors import high
    from clearance import overlap

    parts = []
    for obj in high(items, 0).values():
        parts.append(
            Assembly(items[obj["id"]]).geom(skip=obj.get("hide", ()))
            @ rot(obj["yaw"]).T
            + obj["at"]
        )
    full = np.concatenate(parts)
    base = tree(full)
    c = Clearances()
    for i in (22, 23):
        truck = items[i]
        assert (
            len(
                overlap(
                    full, truck["size"][0] + 0.12, 0.007, truck["maximum"][1] + 0.12
                )
            )
            == 0
        )
        source = Assembly(truck).geom()
        for pos in np.linspace(-8, 8, 31):
            tr = source + [0, 0.0035, pos]
            c.pair(("High bay", i), pos, base, tree(tr), tr)
    c.finish("Heavy vehicles")


def workbench(items):
    from interiors import tool_wall

    s = tool_wall(items)
    c = Clearances()

    def mesh(key, v):
        spec = s[key]
        a = Assembly(items[spec["id"]])
        return a.geom() @ rot(spec["yaw"]).T + spec["at"] + np.asarray(v)

    bench = Assembly(items[405])
    vice = Assembly(items[420])
    peg = mesh("Pegboard", [0, 0, 0])
    static = bench.geom()
    chest = mesh("Chest", [0, 0, 0])
    unit = tree(np.concatenate([peg, static, chest]))
    c.check("Tool sets", dict(Pegboard=peg, Chest=chest), tree(static))
    foot = vice.geom("Hull") @ rot(-90).T + s["Vise"]["at"]
    c.pair("Vise seat", 0, unit, tree(foot), foot)
    for q in vice.values("Jaw", 83):
        bar = vice.transformed("Lead", -360 * q / 0.008)
        face = vice.geom("Jaw")
        tr = (
            vice.transformed("Jaw", q, np.concatenate([bar, face])) @ rot(-90).T
            + s["Vise"]["at"]
        )
        c.pair("Vise travel", q, unit, tree(tr), tr)
    c.finish("Fitted bench")
    for k in ("Bench", "Chest"):
        obj = s[k]
        a = Assembly(items[obj["id"]])
        pos = obj["at"]
        obs = (
            tree(bench.geom()) if k == "Chest" else tree(np.concatenate([foot, chest]))
        )
        for part in a.entry["motion"]:
            for q in a.values(part, 17):
                tr = a.transformed(part, q) @ rot(obj["yaw"]).T + pos
                c.pair(("drawer", k, part), q, obs, tree(tr), tr)
    c.finish("Bench and chest drawers")


def storage(items):
    from interiors import stores, tool_wall

    c = Clearances()
    for fn in (stores, tool_wall):
        buffers = {}
        for name, d in fn(items).items():
            a = Assembly(items[d["id"]])
            mesh = (
                a.posed(d.get("pose", {}), d.get("hide", [])) @ rot(d["yaw"]).T
                + d["at"]
            )
            assert mesh[:, :, 1].min() > -0.001, name
            buffers[name] = mesh
        c.check(fn.__name__, buffers)
    for i in (411, 414):
        m = Assembly(items[i])
        for t in np.linspace(0, 1, 38):
            c.check(
                t,
                {
                    k: m.transformed(k, max(info["range"], key=abs) * t)
                    for k, info in m.entry["motion"].items()
                },
            )
    case = Assembly(items[415])
    hull = tree(case.geom("Hull"))
    for j in range(2):
        for u in np.linspace(0, 1, 47):
            lid = case.transformed("Lid", -106 * (1 if j else u))
            tray = case.transformed("Tray", 0.342 * (u if j else 0))
            c.check((j, u), dict(Tray=tray, Lid=lid), hull)
    tire = Assembly(items[408])
    support = tree(tire.geom("Hull"))
    group = {k: tire.geom(k) for k in tire.entry["motion"]}
    c.check("Tire shelf", group, support)
    for k, t in group.items():
        if not support.overlap(tree(t - [0, 0.0004, 0])):
            raise ValueError(("Wheel above rack", k))
    c.finish("Assembly, tire rack, tray and neighbouring doors")


def handtools(items):
    c = Clearances()
    for num, driver, second in [
        (421, "Jaw", "Adjuster"),
        (423, "Arm_0", "Arm_1"),
        (424, "Hook", "Knurl"),
    ]:
        tool = Assembly(items[num])
        ratio = tool.entry["drive_ratios"][driver][second]
        for q in tool.values(driver, 87):
            c.check(
                q,
                {
                    driver: tool.transformed(driver, q),
                    second: tool.transformed(second, q * ratio),
                },
            )
    wrench = Assembly(items[422])
    drive = tree(wrench.geom("Drive"))
    for q in wrench.values("Selector", 25):
        for a in range(0, 360, 15):
            c.check(
                (q, a),
                dict(
                    Drive=wrench.transformed("Drive", a),
                    Lever=wrench.transformed("Selector", q),
                ),
            )
    for num, driver, screw in [(420, "Jaw", "Lead"), (436, "Feed", "Screw")]:
        tool = Assembly(items[num])
        base = tree(tool.geom("Hull"))
        for q in tool.values(driver, 103):
            value = tool.entry["drive_ratios"][driver][screw] * q
            body = tool.posed({driver: q}, hide=["Hull"])
            c.check(q, {screw: body}, base)
    c.finish("Coupled jaws and ratchet selector")


if __name__ == "__main__":
    data = models()
    if "--handtools" in sys.argv:
        handtools(data)
        sys.exit()
    if "--benches" not in sys.argv:
        handtools(data)
        doors(data)
        sockets(data)
        high_bay(data)
    workbench(data)
    storage(data)
