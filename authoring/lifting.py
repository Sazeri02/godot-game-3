"""Garage cranes and quick attach fittings. Moving markers stay with each tool."""

from refit import *
from decks import pad
from haulage import safety_patch, suspended_hook


def ram_between(name, foot, tip, driver, r=0.047, color=red):
    a = V(foot)
    b = V(tip)
    with reopen(driver):
        socket(name + "Pin", tip)
    with part(name + "Tube", foot):
        stick(a, a.lerp(b, 0.615), r, color, n=12, bev=0.007)
        stick(a.lerp(b, 0.506), a.lerp(b, 0.643), r * 1.071, gun, n=12, bev=0.005)
        cyl(a, r * 1.184, r * 2.772, iron, X, n=14)
        for s in sides:
            bolt((a.x + s * r * 1.45, a.y, a.z), r * 0.551, X, steel)
    with part(name + "Plunger", tip):
        stick(b, b.lerp(a, 0.675), r * 0.606, chrome, n=12)
        cyl(b, r * 1.04, r * 2.462, gun, X, n=12)
        for s in sides:
            bolt((b.x + s * r * 1.273, b.y, b.z), r * 0.499, X, brass)
    source.model.info.setdefault("rams", []).append(
        dict(
            body=name + "Tube",
            rod=name + "Plunger",
            end=name + "Pin",
            max_length=round((b - a).length * 1.31, 6),
            min_length=round((b - a).length * 0.69, 6),
        )
    )


def hoist_base(r):
    socket("Base")
    lathe(
        O,
        [
            (r - 0.031, 0),
            (r, 0.022),
            (r, 0.082),
            (r - 0.018, 0.113),
            (r - 0.09, 0.124),
            (r - 0.093, 0.168),
        ],
        gun,
        n=24,
    )
    for u, v in circle(8):
        bolt(((r - 0.037) * u, (r - 0.037) * v, 0.117), 0.021, Z, iron)
    ring((0, 0, 0.147), r - 0.099, 0.021, brass, n=22, k=6)


def cheek(p, r, c=gold, w=0.31):
    with at(p):
        cyl(O, r, w, iron, X, n=16)
        for s in sides:
            x = s * (w / 2 + 0.024)
            cyl((x, 0, 0), r * 1.079, 0.053, c, X, n=16)
            cyl((x + 0.033 * s, 0, 0), r * 0.613, 0.041, gun, X, n=12)
            bolt((x + 0.063 * s, 0, 0), r * 0.376, X, steel)


def jib(i):
    elbow = i == 1
    color = "dd6b25" if not elbow else "b93f32"
    r = 0.388 if elbow else 0.337
    top = (0, 0.424, 1.831) if elbow else (0, 0.019, 0.942)
    end = (0, 2.116, 1.21) if elbow else (0, 1.528, 1.645)
    hoist_base(r)
    with part("Turn", (0, 0, 0.192)):
        cyl((0, 0, 0.239), r - 0.036, 0.131, color, n=20)
        beam((0, 0, 0.266), top, (0.273, 0.222), color, 0.034)
        for s in sides:
            x = s * 0.155
            beam((x, 0, 0.305), (x, top[1], top[2]), (0.051, 0.19), color, 0.018)
            box((s * 0.219, 0, 0.473), (0.113, 0.271, 0.236), iron)
            for j in (-0.073, 0.073):
                cyl((s * 0.252, j, 0.643), 0.017, 0.146, steel, n=9)
                ell((s * 0.252, j, 0.724), 0.039, red if j < 0 else ink, n=10)
            tube(
                [
                    (s * 0.126, -0.044, 0.319),
                    (s * 0.226, -0.158, 0.369),
                    (s * 0.238, -0.162, 0.452),
                    (s * 0.217, -0.112, 0.477),
                ],
                0.018,
                rubber,
            )
        if elbow:
            beam((0, -0.076, 0.297), (0, 0.261, 1.079), (0.122, 0.125), gun)
            for s in sides:
                tube(
                    [
                        (s * 0.171, 0.043, 0.645),
                        (s * 0.209, 0.223, 1.479),
                        (s * 0.204, 0.227, 1.832),
                        (s * 0.166, 0.394, 1.888),
                    ],
                    0.02,
                    ink,
                )
        cheek(top, 0.143, color)
        with part("Crane_Boom", top):
            mid = V(top).lerp(V(end), 0.627)
            beam(top, mid, (0.22, 0.208), color, 0.021)
            beam(mid, end, (0.157, 0.161), steel, 0.015)
            beam(
                V(top).lerp(V(end), 0.611),
                V(top).lerp(V(end), 0.671),
                (0.243, 0.253),
                iron,
                0.016,
            )
            for s in sides:
                p = V(top).lerp(V(end), 0.314)
                with at(
                    (s * 0.117, p.y, p.z),
                    SIDE @ mat((0, 0, atan2(end[2] - top[2], end[1] - top[1]))),
                ):
                    box(O, (0.53, 0.104, 0.022), cream)
                    for x in row(4, 0.111):
                        box(
                            (x, 0, s * 0.012),
                            (0.046, 0.104, 0.013),
                            iron,
                            0.003,
                            (0, 0, -0.278),
                        )
            cheek(end, 0.105, gold, 0.179)
            # A moving winch sits on the outer link so the cable keeps its line.
            drum = V(top).lerp(V(end), 0.179) + V((0, -0.019, 0.193))
            cylinder_c = "bf432b"
            cyl(drum, 0.094, 0.327, gun, X, n=16)
            for s in sides:
                cyl(drum + V((s * 0.144, 0, 0)), 0.119, 0.034, cylinder_c, X)
                beam(
                    drum + V((s * 0.153, 0, 0)),
                    V(top).lerp(V(end), 0.189) + V((s * 0.079, 0, 0)),
                    (0.075, 0.072),
                    gun,
                )
            for x in row(12, 0.021):
                ring(drum + V((x, 0, 0)), 0.097, 0.011, sand, X, 12, 5)
            line = drum + V((0, 0, 0.103))
            tube(
                [
                    line,
                    (0, end[1] - 0.051, end[2] + 0.113),
                    (0, end[1] + 0.082, end[2] + 0.087),
                    (0, end[1] + 0.127, end[2]),
                ],
                0.016,
                iron,
            )
            # Upright pendant on an independent return node.
            suspended_hook(
                (0, end[1] + 0.127, end[2]),
                0.551 if elbow else 0.743,
                0.24 if elbow else 0.281,
            )
        tip = V(top).lerp(V(end), 0.471)
        for s in sides:
            x = s * 0.142
            base = (x, 0.296, 1.124) if elbow else (x, 0.13, 0.49)
            ram_between(
                "Cylinder" + ("L" if s < 0 else "R"),
                base,
                (x, tip.y, tip.z),
                "Crane_Boom",
                0.046,
                gun,
            )
        socket("Slew", (0, 0.092, 0.368))
    motion("Turn", "y")
    motion("Crane_Boom", "x", [-2, 22] if elbow else [-7, 21])
    note(ground=0, clearance=["Turn"])
    edit(
        "Set a high articulated knuckle on a slewing foot, split the two elbow rams, reeved the return sheave and mounted a self-levelling pulley block"
        if elbow
        else "Replaced the fixed winch mast with a twin-ram jib that slews, lifts and pays out line to a plumb hook with a positive safety catch"
    )


def quick_attach(w, z):
    for s in sides:
        x = s * (w * 0.5 - 0.158)
        box((x, 0.087, z), (0.077, 0.164, 0.623), iron)
        with at((x, 0.163, z)):
            for u in (-0.223, 0.223):
                cyl((0, 0, u), 0.061, 0.133, steel, X, n=12)
                for v in sides:
                    bolt((v * 0.077, 0, u), 0.027, X, gun)
                socket("Clip_" + str(s + 1) + str(int(u > 0)), (0, 0, u))
    socket("Base", (0, 0.163, z))


def forks():
    # Same contact band and slots as forklift 0020.
    quick_attach(1.537, 0.534)
    for z in (0.339, 0.807):
        box((0, 0.009, z), (1.521, 0.134, 0.144), gun)
        safety_patch((0, -0.074, z), 1.43, 0.111, gold, iron, 8)
    for x in row(9, 0.17):
        box((x, 0.053, 0.764), (0.046, 0.069, 0.732), iron)
    box((0, 0.061, 1.128), (1.528, 0.088, 0.071), gun)
    for s in sides:
        x = 0.271 * s
        side = "L" if s < 0 else "R"
        key = "Fork_" + side
        with part(key, (x, -0.13, 0.731)):
            with at((x, 0, 0), SIDE):
                poly(
                    [
                        (-0.119, 0.042),
                        (-0.013, 0.136),
                        (-0.023, 0.917),
                        (-0.129, 0.917),
                        (-0.129, 0.124),
                        (-1.411, 0.124),
                        (-1.644, 0.08),
                        (-1.644, 0.051),
                    ],
                    0,
                    0.141,
                    steel,
                )
            box((x, -0.083, 0.565), (0.149, 0.124, 0.691), gold)
            box((x, -0.076, 0.881), (0.169, 0.142, 0.077), gun)
            cyl((x, -0.081, 0.963), 0.021, 0.138, iron)
            cyl((x, -0.081, 1.021), 0.031, 0.124, red, X)
            bolt((x, -0.154, 0.871), 0.023, F, steel)
            socket("Palm_" + side, (x, -1.042, 0.124))
        relocate(key, (0, -0.106, 0))
        motion(key, "x", [-0.207, 0.102] if s < 0 else [-0.102, 0.207], "slide")
    socket("Pallet", (0, -1.148, 0.124))
    socket("PalletRoot", (0, -1.148, 0.023))
    note(ground=0, slot_pitch=0.542, clearance=["Fork_L", "Fork_R"])
    focus(
        "PalletRoot",
        "Rest spacing matches the pallet entry test. Both fork jaws can slide out for wider pockets.",
    )
    edit(
        "Narrowed the default tine pitch to match the pallet holes, tapered both tips, and separated the sliding jaws and their latch pins from the load guard"
    )


def tail_lift():
    for s in sides:
        x = s * 0.782
        box((x, 0, 0.687), (0.113, 0.167, 1.372), iron)
        box((x, -0.089, 0.679), (0.064, 0.042, 1.213), steel)
        for z in (0.049, 1.303):
            box((x, 0, z), (0.147, 0.184, 0.089), gun)
            bolt((x, -0.103, z), 0.023, F, iron)
        if s > 0:
            box((x + 0.081, -0.017, 1.15), (0.11, 0.131, 0.241), teal)
            for j, c in enumerate((red, leaf)):
                bolt((x + 0.099, -0.093, 1.109 + j * 0.079), 0.032, F, c)
    box((0, 0, 1.308), (1.579, 0.112, 0.126), gun)
    socket("Base", (0, 0, 1.253))
    p = (0, -0.259, 0.101)
    with part("Lift", p):
        box((0, -0.153, 0.115), (1.641, 0.069, 0.157), gun)
        for s in sides:
            x = s * 0.782
            box((x, -0.161, 0.18), (0.153, 0.084, 0.287), orange)
            cyl((x, -0.263, 0.101), 0.068, 0.137, steel, X, n=12)
            box((x, -0.229, 0.112), (0.082, 0.139, 0.079), gun)
        with part("Platform", p):
            box((0, -0.952, 0.108), (1.71, 1.353, 0.088), gun)
            for x in row(13, 0.121):
                box((x, -0.952, 0.157), (0.097, 1.257, 0.015), steel, 0.006)
            for s in sides:
                box((s * 0.836, -0.931, 0.111), (0.063, 1.379, 0.096), gold)
                cyl((s * 0.635, -0.264, 0.097), 0.061, 0.126, gun, X, n=12)
            with at((0, -1.618, 0.079), SIDE):
                poly(
                    [
                        (-0.172, -0.037),
                        (0.039, -0.027),
                        (0.039, 0.082),
                        (-0.174, 0.013),
                    ],
                    0,
                    1.693,
                    orange,
                )
            pad(1.557, 1.216, 0.165, -0.947)
            socket("Toe", (0, -1.781, 0.043))
    motion("Lift", "y", [0, 1.023], "slide")
    motion("Platform", "x", [-89, 0])
    note(ground=0, clearance=["Lift", "Platform"])
    edit(
        "Built two column slides with a separate folding platform, beveled entry toe and raised grip strips. The deck follows both hinges and vertical travel"
    )


def equipment(i):
    if i < 2:
        return jib(i)
    if i == 2:
        return forks()
    if i == 3:
        return tail_lift()
    if i == 4:
        return davit()
    if i == 5:
        return spear()
    if i == 6:
        return scissor()
    if i == 7:
        return frame_hoist()
    if i == 8:
        return scoop()
    if i == 9:
        return grapple()
    raise ValueError(i)


def forged_hook(p, sc=1, c=gun):
    with at(p, scale=sc):
        cyl((0, 0, -0.047), 0.031, 0.116, steel, n=12)
        cyl((0, 0, -0.091), 0.044, 0.045, iron, n=12)
        path = [
            (0, 0, -0.101),
            (-0.014, 0, -0.129),
            (-0.073, 0, -0.171),
            (-0.094, 0, -0.213),
            (-0.087, 0, -0.251),
            (-0.059, 0, -0.282),
            (-0.024, 0, -0.292),
            (0.018, 0, -0.286),
            (0.052, 0, -0.256),
            (0.062, 0, -0.223),
            (0.058, 0, -0.192),
        ]
        # Taper the last 40 mm and provide a separate contrasting keeper.
        tube(path[:-1], 0.026, c, n=9)
        stick(path[-2], path[-1], 0.026, c, 0.012, n=9)
        stick((-0.015, 0, -0.129), (0.055, 0, -0.234), 0.009, brass, n=7)
        bolt((-0.016, -0.028, -0.136), 0.012, F, gun)


def pendant(point, drop=0.663, up=0.365, down=0.14, width=0.091, sc=0.751):
    x, y, z = point
    ls = []
    for s in sides:
        u = x + s * width
        label = "Line_" + ("L" if s < 0 else "R")
        with part(label, (u, y, z)):
            cyl((u, y, z - drop * 0.5), 0.011, drop, iron, n=8)
        ls.append(dict(part=label, end="End_" + str(s + 1), length=drop))
    center = (x, y, z - drop)
    with part("Hook", center):
        with at(center):
            for s in sides:
                socket("End_" + str(s + 1), (s * width, 0, 0))
                flat_panel(
                    (0, s * 0.046, -0.018),
                    width * 2 + 0.061,
                    0.128,
                    0.042,
                    0.041,
                    gold,
                    F,
                )
                bolt((0, s * 0.074, -0.019), 0.037, Y, iron)
            disk(O, width, 0.087, gun)
            forged_hook((0, 0, -0.088), sc, iron)
            socket("Hook", (0, 0, -0.088 - 0.261 * sc))
    motion("Hook", "y", [-down, up], "slide")
    note(tethers=ls)


def davit():
    hoist_base(0.272)
    with part("Swing", (0, 0, 0.19)):
        cyl((0, 0, 0.617), 0.089, 0.867, teal, n=12)
        cyl((0, 0, 0.261), 0.139, 0.161, teal, n=12)
        cyl((0, 0, 0.615), 0.106, 0.071, brass, n=12)
        tube(
            [
                (0, 0, 0.795),
                (0, 0, 1.059),
                (0, -0.091, 1.179),
                (0, -0.211, 1.222),
                (0, -1.334, 1.403),
            ],
            0.084,
            steel,
            n=10,
        )
        beam((0, 0, 0.462), (0, -0.911, 1.331), 0.067, teal)
        for j, y in enumerate((-0.391, -0.766, -1.158)):
            beam(
                (0, y, 1.251 - (y + 0.391) * 0.158),
                (0, y - 0.058, 1.256 - (y + 0.391) * 0.158),
                (0.191, 0.187),
                gun,
                0.017,
            )
        with at((0, 0.118, 0.791)):
            cyl(O, 0.079, 0.234, gun, X, n=14)
            for x in row(8, 0.024):
                ring((x, 0, 0), 0.084, 0.013, sand, X, 14, 6)
            for s in sides:
                cyl((s * 0.129, 0, 0), 0.108, 0.041, teal, X, n=14)
            stick((0.151, 0, 0), (0.164, 0.123, -0.036), 0.016, gun)
            cyl((0.202, 0.123, -0.036), 0.026, 0.133, brass, X)
        tube(
            [
                (0, 0.201, 0.797),
                (0, 0.162, 1.093),
                (0, 0.03, 1.263),
                (0, -0.388, 1.372),
                (0, -1.339, 1.527),
            ],
            0.014,
            iron,
            n=7,
        )
        cheek((0, -1.342, 1.402), 0.114, teal, 0.122)
        pendant((0, -1.466, 1.402), 0.69, 0.47, 0.391, 0.049, 0.816)
    motion("Swing", "y", [-126, 126])
    note(ground=0, clearance=["Swing"])
    edit(
        "Rolled the roof davit over a braced tubular arm. Wound the cable around the sheave, dropped a keeper hook on two lines and set a separate swivel base"
    )


def spear():
    quick_attach(1.53, 0.442)
    box((0, 0.013, 0.459), (1.53, 0.137, 0.49), iron)
    for z in (0.228, 0.674):
        box((0, -0.044, z), (1.61, 0.103, 0.102), red)
    for j, x in enumerate((-0.537, 0, 0.537)):
        z = 0.398 if x else 0.534
        r = 0.056 if x else 0.071
        length = 0.917 if x else 1.532
        with at((x, -0.131, z)):
            flat_panel((0, 0.026, 0), 0.29, 0.293, 0.114, 0.065, gun)
            for s in sides:
                for t in sides:
                    bolt((s * 0.101, -0.04, t * 0.101), 0.017, F, steel)
            cyl((0, -0.084, 0), 0.116, 0.198, steel, Y, n=12)
            cyl((0, -0.18, 0), 0.094, 0.044, gold, Y, n=12)
            lathe(
                O,
                [
                    (r, 0.183),
                    (r * 0.923, length * 0.528),
                    (r * 0.408, length * 0.887),
                    (0.011, length),
                ],
                red if x == 0 else gun,
                10,
                F,
            )
            socket("Tip_" + str(j + 1), (0, -length, 0))
    for s in sides:
        beam((0.111 * s, -0.046, 0.704), (0.493 * s, -0.06, 0.314), (0.074, 0.081), red)
    socket("Load", (0, -0.89, 0.534))
    edit(
        "Forged a long central tine and shorter stabilising pair, each tapering from a bolted replaceable socket. Added the standard four-pin carriage"
    )


def scissor():
    length = 1.757
    height = 0.984
    z = 0.174
    width = sqrt(length * length - height * height)
    mid = z + height * 0.5
    socket("Base")
    box((0, 0, 0.071), (1.387, 1.951, 0.142), iron)
    bars = []
    for s in sides:
        x = s * 0.656
        box((x, 0, 0.154), (0.051, 1.88, 0.092), gun)
        box((s * 0.313, 0, 0.133), (0.136, 1.833, 0.047), gun)
        for t in sides:
            sign = t
            u = s * (0.516 + 0.053 * t)
            key = "Strut_" + ("L" if s < 0 else "R") + ("Outer" if t > 0 else "Inner")
            with part(key, (u, 0, mid)):
                a = (u, -t * width * 0.5, z)
                b = (u, t * width * 0.5, z + height)
                beam(a, b, (0.081, 0.101), gold if t > 0 else orange, 0.017)
                for p in (a, b):
                    disk(p, 0.062, 0.081, gun, X, n=12)
                    bolt((p[0] + s * 0.052, p[1], p[2]), 0.027, X, steel)
                socket("Cap_" + key, b)
                socket("Foot_" + key, a)
            bars.append(dict(key=key, sign=sign))
    with part("Pivot", (0, 0, mid)):
        cyl((0, 0, mid), 0.052, 1.239, steel, X, n=10)
        for s in sides:
            cyl((s * 0.617, 0, mid), 0.089, 0.039, gun, X, n=12)
            bolt((s * 0.641, 0, mid), 0.039, X, brass)
    top = z + height
    with part("Table", (0, 0, top)):
        box((0, 0, top + 0.102), (1.383, 1.944, 0.107), gun)
        box((0, 0, top + 0.164), (1.303, 1.863, 0.031), tire)
        for s in sides:
            x = s * 0.657
            box((x, 0, top + 0.046), (0.058, 1.897, 0.117), iron)
            with at((s * 0.686, 0, top + 0.101), (0, 0, s * pi * 0.5)):
                safety_patch(O, 1.913, 0.094, gold, ink, 13)
        box((0.717, -0.316, top + 0.051), (0.193, 0.36, 0.194), teal)
        for j, v in enumerate((leaf, red)):
            disk((0.822, -0.418 + 0.201 * j, top + 0.063), 0.046, 0.043, iron, X, n=12)
            disk((0.849, -0.418 + 0.201 * j, top + 0.063), 0.031, 0.031, v, X, n=10)
        pad(1.286, 1.841, top + 0.1795)
    motion("Table", "y", [-0.672, 0.422], "slide")
    note(
        scissor=dict(
            driver="Table", bars=bars, length=length, gap=height, axle="Pivot"
        ),
        ground=0,
        clearance=["Table"],
    )
    edit(
        "Cut complementary scissor arms at two offsets with a shared mid-pin. A fixed-length linkage tracks the moving work surface and foot rails"
    )


def frame_hoist():
    socket("Base")
    for s in sides:
        x = s * 1.113
        box((x, 0, 0.071), (0.271, 1.092, 0.141), iron)
        for t in sides:
            y = 0.433 * t
            beam((x, y, 0.137), (x, 0, 0.876), (0.066, 0.079), red, 0.009)
            bolt((x + s * 0.079, y, 0.127), 0.031, X, steel)
            box((x, y, 0.024), (0.306, 0.192, 0.046), gun)
            beam((x, 0.056 * t, 1.731), (s * 0.817, 0.056 * t, 2.171), 0.071, red)
        box((x, 0, 1.162), (0.131, 0.146, 2.222), cherry)
        box((x, 0, 2.096), (0.216, 0.21, 0.477), red)
        for z in (1.931, 2.269):
            bolt((x, -0.116, z), 0.029, F, steel)
    box((0, 0, 2.186), (2.533, 0.113, 0.191), red)
    for z in (2.113, 2.282):
        box((0, 0, z), (2.543, 0.281, 0.041), gun)
    safety_patch((0, -0.063, 2.191), 1.634, 0.096, gold, iron, 9)
    with part("Trolley", (0, 0, 2.083)):
        box((0, 0, 1.948), (0.423, 0.271, 0.188), teal)
        for s in sides:
            for t in sides:
                p = (s * 0.141, t * 0.151, 2.013)
                cyl(p, 0.077, 0.059, gun, Y, n=14)
                bolt((p[0], t * 0.188, p[2]), 0.031, Y, chrome)
        disk((0, 0, 1.806), 0.148, 0.213, iron)
        for s in sides:
            disk((0, s * 0.118, 1.81), 0.126, 0.056, gold, n=16)
            bolt((0, s * 0.158, 1.81), 0.051, Y, gun)
        pendant((0, 0, 1.793), 0.937, 0.656, 0.451, 0.126, 1.034)
    motion("Trolley", "x", [-0.591, 0.591], "slide")
    note(clearance=["Trolley"])
    edit(
        "Replaced the unsupported rail with a gusseted gantry. The wheeled trolley carries twin moving lines and a vertically adjustable, latched hook"
    )


def scoop():
    quick_attach(1.47, 0.729)
    for s in sides:
        x = s * 0.617
        box((x, 0.079, 0.713), (0.152, 0.161, 0.42), gun)
        beam((x, 0.078, 0.852), (x, -0.102, 0.911), (0.114, 0.099), gun)
        cyl((x, -0.071, 0.917), 0.045, 0.143, gun, X, n=12)
    pivot = (0, -0.239, 0.901)
    with part("Bucket", pivot):
        cyl(pivot, 0.096, 1.823, gun, X, n=16)
        for s in sides:
            bolt((s * 0.919, -0.239, 0.901), 0.059, X, steel)
        with at(rot=SIDE):
            cheek_poly = [
                (-0.331, 0.962),
                (-0.181, 0.887),
                (-0.196, 0.381),
                (-0.311, 0.168),
                (-0.515, 0.059),
                (-1.245, 0.062),
                (-1.231, 0.151),
                (-0.514, 0.152),
                (-0.375, 0.252),
                (-0.302, 0.442),
            ]
            poly(cheek_poly, 0, 1.692, gold)
            for t in sides:
                poly(
                    [
                        (-0.309, 0.948),
                        (-0.193, 0.854),
                        (-0.219, 0.34),
                        (-0.352, 0.128),
                        (-1.218, 0.081),
                        (-1.21, 0.214),
                        (-0.566, 0.793),
                    ],
                    t * 0.859,
                    0.078,
                    orange,
                )
                beam((-0.359, 0.92, t * 0.89), (-1.21, 0.203, t * 0.89), 0.061, gun)
                for y, z in ((-0.324, 0.792), (-0.576, 0.602), (-0.912, 0.253)):
                    bolt((y, z, 0.912 * t), 0.029, Z, gun)
        box((0, -1.206, 0.113), (1.771, 0.163, 0.089), gun)
        for x in row(7, 0.257):
            with at((x, -1.146, 0.101), SIDE):
                poly(
                    [
                        (-0.36, -0.047),
                        (-0.353, -0.083),
                        (0.013, -0.012),
                        (0.027, 0.071),
                        (-0.241, 0.024),
                    ],
                    0,
                    0.124,
                    steel,
                )
                bolt((0, 0.081, 0), 0.026, Y, iron)
        for x in row(5, 0.238):
            box(
                (x, -0.178, 0.618), (0.084, 0.082, 0.564), orange, 0.014, (-0.041, 0, 0)
            )
        socket("Lip", (0, -1.506, 0.025))
        socket("Load", (0, -0.81, 0.155))
    motion("Bucket", "x", [-33, 14])
    note(ground=0, clearance=["Bucket"])
    edit(
        "Reshaped the bucket into a bent sheet with worn side cheeks, seven bolt-on teeth, outer ribs and a live curl pivot at the mounting tube"
    )


def grapple():
    ctr = (0, 0, 1.303)
    box((0, 0, 1.481), (0.623, 0.361, 0.209), gun)
    cyl((0, 0, 1.611), 0.207, 0.177, iron, n=16)
    socket("Base", (0, 0, 1.699))
    for t in sides:
        box((0, t * 0.179, 1.357), (1.757, 0.107, 0.096), iron)
        for x in (-0.634, 0.634):
            beam((x, t * 0.183, 1.364), (0, 0, 1.484), 0.071, gun)
    for t in sides:
        for x in (-0.264, 0.264):
            lathe(
                (x, t * 0.161, 1.23),
                [(0.068, -0.057), (0.113, -0.057), (0.117, 0.055), (0.068, 0.055)],
                gun,
                14,
                X,
                False,
                True,
            )
        key = "Claw_" + ("A" if t < 0 else "B")
        p = (0, t * 0.161, 1.23)
        with part(key, p):
            cyl(p, 0.063, 1.741, steel, X, n=12)
            for x in ((-0.719, 0, 0.719) if t < 0 else (-0.457, 0.457)):
                # Offset ranks interleave when closed, like fingers.
                with at((x, t * 0.161, 1.23), SIDE):
                    profile = [
                        (0.0, 0.041),
                        (0.318, -0.138),
                        (0.536, -0.433),
                        (0.497, -0.778),
                        (0.244, -1.002),
                        (-0.185, -1.141),
                        (0.142, -0.927),
                        (0.337, -0.69),
                        (0.364, -0.479),
                        (0.199, -0.252),
                        (-0.042, -0.061),
                    ]
                    poly([(u * t, v) for u, v in profile], 0, 0.126, orange)
                    poly(
                        [
                            (u * t, v)
                            for u, v in [
                                (0.312, -0.949),
                                (0.241, -1.005),
                                (-0.185, -1.141),
                                (0.141, -0.928),
                            ]
                        ],
                        0,
                        0.137,
                        gun,
                    )
                    for j in range(2):
                        bolt((0.313 * t, -0.317, 0.076 * (-1) ** j), 0.037, Z, steel)
                    for y, z in ((0.413, -0.496), (0.387, -0.675), (0.281, -0.831)):
                        poly(
                            [
                                (y * t, z + 0.061),
                                ((y - 0.117) * t, z - 0.059),
                                (y * t, z - 0.093),
                            ],
                            0,
                            0.112,
                            "b4501f",
                        )
            for x in (-0.872, 0.872):
                disk((x, p[1], p[2]), 0.074, 0.056, gun, X, n=12)
            socket("Jaw_" + key, (0, -0.024 * t, 0.089))
        motion(key, "x", [-49, 0] if t < 0 else [0, 49])
    socket("Load", (0, 0, 0.648))
    note(clearance=["Claw_A", "Claw_B"])
    edit(
        "Exchanged intersecting round hoops for an interleaved three-plus-two set of hooked tines around separate pins with hardened tooth tips"
    )
