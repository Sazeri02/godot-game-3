"""Workshop light fittings with editable globes and measured photometric origins."""

from service import fasten, thread
from handtools import *

bottle = "39785c"
sea = "26685c"
chalk = "f4edd2"


def light_point(p, reach, power, angle=0, color="ffda93"):
    socket("Light", p)
    if angle:
        socket("Aim", V(p) - V((0, 0, 0.164)))
    note(
        luminaire=dict(
            range=reach, energy=power, cone=angle, color=color, source="Bulb"
        )
    )


def spun_shade(radius, col, profile, n=25):
    with at(scale=radius):
        lip = profile[0][0]
        lathe(O, profile, gloss(col), n, cap=False)
        inner = [(r - 0.017, z - 0.013) for r, z in profile][::-1]
        lathe(O, inner, chalk, n, cap=False)
        ring((0, 0, profile[0][1]), lip - 0.005, 0.031, brass, Z, n, 6)
        r, h = profile[-1]
        cyl((0, 0, h), r + 0.011, 0.063, col, n=16)
        cyl((0, 0, h + 0.071), r * 0.748, 0.118, oil, n=17)
        cyl((0, 0, h + 0.144), r * 0.614, 0.051, brass, n=16)


def porcelain_bulb(xyz, r, reach, energy, cone):
    with at(xyz):
        lathe(
            O,
            [
                (r * 0.362, r * 0.57),
                (r * 0.521, r * 0.913),
                (r * 0.405, r * 1.291),
                (r * 0.622, r * 1.591),
                (r * 0.654, r * 1.912),
            ],
            "eee3c4",
            16,
        )
        for h in (1.466, 1.683):
            cyl((0, 0, r * h), r * 0.607, r * 0.136, brass, n=15)
        with part("Bulb"):
            lathe(
                O,
                [
                    (0.217 * r, -0.918 * r),
                    (0.58 * r, -0.826 * r),
                    (0.886 * r, -0.51 * r),
                    (r, -0.046 * r),
                    (0.928 * r, 0.333 * r),
                    (0.694 * r, 0.657 * r),
                    (0.429 * r, 0.858 * r),
                    (0.383 * r, 0.987 * r),
                ],
                "Lfff1bd",
                18,
            )
            light_point((0, 0, -0.96 * r), reach, energy, cone)


def pendant():
    edit(
        "Spun the barn pendant from the concept with a short green crown, wide cream reflector, rolled brass bead and caged porcelain socket. Added chain links and a separate light point."
    )
    socket("Ceiling", (0, 0, 1.239))
    lathe(
        O,
        [
            (0.036, 1.101),
            (0.045, 1.14),
            (0.056, 1.18),
            (0.102, 1.199),
            (0.113, 1.221),
            (0.108, 1.239),
        ],
        iron,
        19,
    )
    cyl((0, 0, 0.812), 0.011, 0.61, rubber, n=10)
    for s in sides:
        disk((0.069 * s, 0, 1.195), 0.016, 0.02, brass, Z, n=8)
    with part("Bell", (0, 0, 0.557)):
        for j in range(2):
            with at((0, 0, 0.434 + 0.09 * j), rot=(0, 0, j * P / 2)):
                gasket(O, 0.08, 0.124, 0.039, 0.012, iron, n=4, k=6)
        with at((0, 0, 0.063)):
            spun_shade(
                0.361,
                bottle,
                [
                    (1, 0.045),
                    (0.992, 0.108),
                    (0.948, 0.188),
                    (0.83, 0.321),
                    (0.665, 0.43),
                    (0.472, 0.509),
                    (0.421, 0.576),
                    (0.416, 0.664),
                    (0.362, 0.71),
                    (0.264, 0.73),
                ],
                32,
            )
            ring((0, 0, 0.251), 0.143, 0.009, sea, n=24, k=5)
            for i in range(4):
                with at(rot=(0, 0, i * 0.5 * P)):
                    fasten((0.109, 0, 0.259), 0.012)
        cyl((0, 0, 0.236), 0.072, 0.154, oil, n=16)
        porcelain_bulb((0, 0, 0.093), 0.092, 6.6, 3.1, 58)
    motion("Bell", "x", [-28, 28])


def angle_lamp():
    edit(
        "Hinged a twin-arm bench lamp on its own swivel. Separate elbow, pivoting shade and exposed tension springs let it reach over the bench."
    )
    socket("Seat")
    lathe(
        O,
        [
            (0.126, 0),
            (0.147, 0.007),
            (0.155, 0.019),
            (0.15, 0.039),
            (0.131, 0.053),
            (0.049, 0.068),
            (0.032, 0.085),
        ],
        gloss(shop_red),
        20,
    )
    ring((0, 0, 0.011), 0.149, 0.006, tire, n=20, k=5)
    disk((-0.081, 0, 0.058), 0.024, 0.027, iron, Z, n=11)
    disk((-0.081, 0, 0.074), 0.018, 0.012, ivory, Z, n=11)
    root = (0, 0, 0.087)
    elbow = (-0.164, 0, 0.384)
    crown = (0.117, 0, 0.588)
    with part("Swivel", root):
        disk((0, 0, 0.096), 0.033, 0.02, gun, Z, n=13)
        with part("Boom", (0.0, 0, 0.122)):
            a = (0, 0, 0.122)
            for s in sides:
                for p in (a, elbow):
                    disk((p[0], 0.041 * s, p[2]), 0.037, 0.016, shop_red, n=15)
                    fasten((p[0], 0.052 * s, p[2]), 0.017, (0, s, 0))
                beam(
                    (0, 0.028 * s, 0.129),
                    (-0.166, 0.028 * s, 0.382),
                    0.022,
                    iron,
                    0.003,
                )
                beam(
                    (0.029, 0.024 * s, 0.139),
                    (-0.137, 0.024 * s, 0.394),
                    0.015,
                    gun,
                    0.002,
                )
            disk(a, 0.028, 0.093, gun, n=14)
            disk(elbow, 0.026, 0.093, gun, n=14)
            offset = V((0.071, 0, 0.144))
            v = V((-0.11, 0, 0.315)) - offset
            stick((0, 0, 0.123), offset, 0.009, gun)
            stick((-0.157, 0, 0.338), offset + v, 0.007, steel)
            stick(offset, offset + v, 0.004, gun, n=6)
            with at(offset, axes(v)):
                thread((0, 0, 0.025), 0.011, 16, 0.011, steel, depth=0.0026)
                for z in (0.026, 0.198):
                    disk((0, 0, z), 0.012, 0.01, steel, Z, n=10)
            with part("Elbow", elbow):
                for t in (-1, 1):
                    shift = V((-0.014, 0, 0.019)) * t
                    beam(V(elbow) + shift, V(crown) + shift, 0.019, gun, 0.003)
                disk(elbow, 0.033, 0.037, iron, n=15)
                disk(crown, 0.047, 0.067, oil, n=14)
                with part("Shade", crown), at(crown, rot=(0, -0.833, 0)):
                    disk((0, 0, -0.049), 0.028, 0.091, gun, Z, n=11)
                    with at((0, 0, -0.217)):
                        spun_shade(
                            0.136,
                            shop_red,
                            [
                                (1, 0.06),
                                (0.961, 0.208),
                                (0.719, 0.675),
                                (0.537, 0.887),
                                (0.411, 0.95),
                                (0.338, 0.972),
                            ],
                            22,
                        )
                    cyl((0, 0, -0.109), 0.041, 0.069, iron, n=15)
                    porcelain_bulb((0, 0, -0.199), 0.051, 1.9, 1.72, 56)
    motion("Swivel", "y", [-150, 150])
    motion("Boom", "z", [-19, 23])
    motion("Elbow", "z", [-42, 19])
    motion("Shade", "z", [-27, 35])


def daylight():
    edit(
        "Opened the folded reflector to reveal two fluorescent tubes with porcelain ends, shielded starters and clipped suspension wires. The long rack has two spacing marks."
    )
    for s in sides:
        x = 0.487 * s
        box((x, 0, 0.518), (0.108, 0.172, 0.027), gun, 0.005)
        cyl((x, 0, 0.31), 0.006, 0.409, steel, n=8)
        cyl((x, 0, 0.144), 0.016, 0.047, gun, n=9)
        for y in sides:
            box((0.624 * s, 0.061 * y, 0.065), (0.047, 0.065, 0.074), chalk, 0.008)
            disk((0.597 * s, 0.061 * y, 0.048), 0.026, 0.027, steel, X, n=10)
            cyl((0.423 * s, y * 0.062, 0.096), 0.021, 0.054, teal, X, n=12)
    box((0, 0, 0.124), (1.337, 0.179, 0.052), engine_blue, 0.008)
    with at(rot=SIDE):
        strip_plane = [
            (-0.136, 0.037),
            (-0.129, 0.077),
            (-0.095, 0.117),
            (0.095, 0.117),
            (0.129, 0.077),
            (0.136, 0.037),
        ]
        strip([(y, z, 0) for y, z in strip_plane], 1.319, 0.008, "dbdace", Z)
    with part("Bulb", (0, 0, 0.047)):
        for t in sides:
            cyl((0, t * 0.061, 0.048), 0.022, 1.19, "Lfffcec", X, b=0.002, n=12)
        light_point((0, 0, 0.018), 4.3, 2.0, 76, "fff1d5")
    socket("Ceiling", (0, 0, 0.5315))


def hurricane():
    edit(
        "Pulled a glass chimney and nested a mantle with a wick dial inside a red hurricane lantern. The wire bail swings on the two brass pivots."
    )
    redcoat = gloss("a43726")
    lathe(
        O,
        [
            (0.123, 0),
            (0.144, 0.008),
            (0.145, 0.025),
            (0.137, 0.036),
            (0.111, 0.067),
            (0.078, 0.093),
            (0.075, 0.114),
        ],
        redcoat,
        20,
    )
    cyl((0, 0, 0.104), 0.096, 0.026, gun, n=17)
    ring((0, 0, 0.032), 0.14, 0.006, ox_red, n=19, k=5)
    cyl((0, 0, 0.126), 0.044, 0.022, brass, n=18)
    disk((0, -0.122, 0.069), 0.011, 0.0686, gun, n=9)
    with part("Wick", (0, -0.158, 0.069)):
        disk((0, -0.167, 0.069), 0.03, 0.021, brass, n=14)
        box((0, -0.178, 0.084), (0.005, 0.003, 0.017), umber, 0.001)
    motion("Wick", "z", [-70, 194])
    lathe(
        O,
        [
            (0.054, 0.101),
            (0.084, 0.122),
            (0.096, 0.151),
            (0.095, 0.182),
            (0.077, 0.282),
            (0.078, 0.322),
            (0.075, 0.344),
        ],
        "Gffd986",
        18,
    )
    with part("Bulb", (0, 0, 0.204)):
        lathe(
            O,
            [
                (0.018, 0.126),
                (0.04, 0.14),
                (0.057, 0.171),
                (0.049, 0.216),
                (0.031, 0.248),
                (0.007, 0.284),
            ],
            "Lffb341",
            14,
        )
        ell((0, 0, 0.169), (0.041, 0.045, 0.061), "Lffe775", n=12)
        light_point((0, 0, 0.211), 2.3, 1.11, 0, "ffb650")
    for s in sides:
        tube(
            [
                (0.082 * s, 0, 0.052),
                (0.132 * s, 0, 0.105),
                (0.141 * s, 0, 0.284),
                (0.121 * s, 0, 0.334),
                (0.082 * s, 0, 0.356),
            ],
            0.017,
            redcoat,
            n=9,
        )
        for v in sides:
            tube(
                [
                    (0.082 * s, 0, 0.107),
                    (0.073 * s, 0.07 * v, 0.147),
                    (-0.054 * s, 0.083 * v, 0.255),
                    (-0.067 * s, 0.048 * v, 0.321),
                ],
                0.0041,
                gun,
                n=6,
            )
        disk((s * 0.138, 0, 0.304), 0.027, 0.031, brass, X, n=13)
    lathe(
        O,
        [
            (0.108, 0.297),
            (0.119, 0.302),
            (0.115, 0.315),
            (0.081, 0.349),
            (0.061, 0.358),
            (0.062, 0.384),
            (0.079, 0.389),
            (0.079, 0.406),
            (0.049, 0.414),
        ],
        redcoat,
        20,
    )
    for a in range(10):
        with at(rot=(0, 0, T * a / 10)):
            box((0, 0.061, 0.372), (0.016, 0.003, 0.021), ink, 0.001)
    ring((0, 0, 0.435), 0.034, 0.008, oil, F, 15, 6)
    with part("Bail", (0, 0, 0.304)):
        path = [
            (0.166 * cos(a * P / 18), 0, 0.304 + 0.242 * sin(a * P / 18))
            for a in range(19)
        ]
        tube(path, 0.0085, gun, n=7)
        for s in sides:
            disk((s * 0.164, 0, 0.304), 0.013, 0.020, oil, X, n=10)
        socket("Hang", (0, 0, 0.537))
    motion("Bail", "x", [-78, 78])
    note(ground=0, clearance=["Bail", "Wick"])
    socket("Seat")


def wall_light():
    edit(
        "Turned a ceramic wall rose and goose-neck conduit. Matched the barn pendant's rolled rim with a shallow teal reflector, projecting mount and brass acorn pull."
    )
    socket("Wall", (0, 0, 0.246))
    disk((0, -0.027, 0.246), 0.119, 0.054, iron, n=17)
    disk((0, -0.069, 0.246), 0.083, 0.055, gun, n=16)
    for s in sides:
        fasten((s * 0.089, -0.056, 0.246), 0.016, F)
    path = bez(
        [(0, -0.066, 0.246), (0, -0.161, 0.48), (0, -0.398, 0.5), (0, -0.398, 0.288)],
        15,
    )
    tube(path, 0.022, brass, n=10)
    disk((0, -0.108, 0.306), 0.037, 0.074, iron, (0, -0.51, 0.85), n=14)
    with at((0, -0.398, 0.084)):
        spun_shade(
            0.21,
            "267773",
            [
                (1, 0.029),
                (0.986, 0.109),
                (0.79, 0.274),
                (0.651, 0.389),
                (0.33, 0.681),
                (0.259, 0.71),
            ],
            24,
        )
    cyl((0, -0.398, 0.252), 0.048, 0.101, iron, n=12)
    porcelain_bulb((0, -0.398, 0.091), 0.086, 3.5, 2.2, 66)
    stick((0.117, -0.404, 0.152), (0.117, -0.404, 0.021), 0.0037, brass, n=6)
    ell((0.117, -0.404, 0.02), (0.012, 0.012, 0.019), wood, n=9)
    socket("Pull", (0.117, -0.404, 0.011))


def caged_light():
    edit(
        "Bent a hanging hook around the crown. A replaceable bulb sits between wire ribs and a polished rear shield, with a ribbed handle and coiled strain relief."
    )
    yellow = "e99a24"
    socket("Grip", (0, 0, 0.148))
    lathe(
        O,
        [
            (0.012, 0),
            (0.017, 0.016),
            (0.021, 0.072),
            (0.039, 0.078),
            (0.042, 0.099),
            (0.036, 0.112),
            (0.036, 0.226),
            (0.054, 0.239),
            (0.053, 0.26),
        ],
        rubber,
        14,
    )
    for i in range(5):
        ring((0, 0, 0.014 + i * 0.011), 0.016 + i * 0.001, 0.0035, tire, n=11, k=5)
    for i in range(6):
        disk((0, 0, 0.121 + 0.011 * i), 0.038, 0.0045, tire, Z, b=0, n=12)
    flat_panel((0, -0.036, 0.202), 0.034, 0.047, 0.011, 0.008, shop_red)
    for z in [0.264, 0.514]:
        cyl((0, 0, z), 0.073, 0.039, yellow, n=16)
        ring((0, 0, z), 0.071, 0.004, ox_red, n=17, k=5)
    for a in range(5):
        with at(rot=(0, 0, -P * a / 4)):
            cyl((0.067, 0, 0.391), 0.0043, 0.236, gun, n=7)
    surface(
        [
            [(0.068 * cos(i * P / 11), 0.068 * sin(i * P / 11), z) for i in range(12)]
            for z in [0.273, 0.499]
        ],
        engine_blue,
        back=steel,
        thickness=0.0031,
    )
    ring((0, 0, 0.391), 0.066, 0.004, gun, n=15, k=6)
    with part("Bulb", (0, 0, 0.389)):
        cyl((0, 0, 0.389), 0.036, 0.216, "Lffedb0", n=15)
        light_point((0, -0.079, 0.391), 2.29, 1.4)
    cyl((0, 0, 0.545), 0.019, 0.028, oil, n=11)
    with part("Hook", (0, 0, 0.56)):
        path = [
            (0, 0, 0.55936),
            (0, 0, 0.612),
            (-0.013, 0, 0.633),
            (-0.042, 0, 0.649),
            (-0.072, 0, 0.649),
            (-0.098, 0, 0.631),
            (-0.109, 0, 0.61),
            (-0.11, 0, 0.599),
        ]
        tube(path, 0.008, gun, n=8)
        socket("Hang", (-0.052, 0, 0.64))
    motion("Hook", "y")
    note(clearance=["Hook"])
