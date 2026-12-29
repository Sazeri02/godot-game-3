"""Service parts share their visual sizes and bores with the garage tools."""

from service import *
from benches import maple, sawn, coolgray, standgreen

copper_wire = "Mbe6437"
bronze = "M9f7343"


def casing(i):
    # Tires lie on the widest part of the sidewall. Leave the bore open.
    lathe(
        O,
        [
            (0.218, -0.092),
            (0.246, -0.114),
            (0.305, -0.12),
            (0.345, -0.104),
            (0.372, -0.071),
            (0.376, 0),
            (0.372, 0.071),
            (0.341, 0.106),
            (0.304, 0.12),
            (0.25, 0.114),
            (0.228, 0.106),
            (0.216, 0.087),
        ],
        rubber,
        28,
        cap=False,
        closed=True,
    )
    for s in sides:
        lathe(
            O,
            [
                (0.224, 0.087 * s),
                (0.238, 0.084 * s),
                (0.252, 0.111 * s),
                (0.239, 0.113 * s),
            ][::s],
            "R444454",
            22,
            cap=False,
            closed=True,
        )
    for j in range(21):
        with at(rot=(0, 0, T * j / 21)):
            if i == 0:
                box((0.371, 0, 0), (0.038, 0.07, 0.191), tire, 0.0, (0.198, 0, 0))
            else:
                for s in sides:
                    with at((0.368, 0, s * 0.051)):
                        if i == 1:
                            box(
                                O,
                                (0.034, 0.087, 0.086),
                                "R32323d",
                                0,
                                (0.421 * s, 0, 0),
                            )
                        else:
                            poly(
                                [
                                    (-0.044, -0.044),
                                    (0.019, -0.044),
                                    (0.049, 0.015),
                                    (0.034, 0.059),
                                    (-0.022, 0.045),
                                    (-0.039, 0.012),
                                ],
                                0,
                                0.034,
                                tire,
                                X,
                            )
    if i == 2:
        for j in range(3):
            with at(rot=(0, 0, 0.59 + j * 0.045)):
                box(
                    (0.284, 0, 0.119),
                    (0.041, 0.007, 0.002),
                    gray,
                    0.0002,
                    (0, -0.108, 0.279),
                )
    socket("Center_" + str(i))


def service_tires():
    edit(
        "Cut all three tires through to the bead and varied the worn tread blocks. The upper casings have separate pivots, offset sidewalls and a chalk sorting mark."
    )
    for i, (x, y, a) in enumerate(
        [(0, 0, 0.117), (0.013, 0.024, -0.233), (-0.024, 0.031, 0.079)]
    ):
        z = 0.12 + 0.2401 * i
        with at((x, y, z), (0, 0, a)):
            if not i:
                casing(i)
            else:
                with part("Tire_" + str(i)):
                    casing(i)
    socket("Base")
    socket("Top", (-0.024, 0.031, 0.7202))
    note(ground=0)


def head_gasket():
    edit(
        "Punched an asymmetric cylinder-head gasket with four lined bores, coolant passages and ten matching bolt holes. Added a loose thermostat gasket and two copper rings."
    )
    outline = [
        (-0.231, -0.072),
        (-0.221, -0.082),
        (0.231, -0.082),
        (0.244, -0.066),
        (0.244, 0.017),
        (0.228, 0.035),
        (0.229, 0.064),
        (0.213, 0.082),
        (-0.206, 0.082),
        (-0.222, 0.068),
        (-0.222, 0.024),
        (-0.231, 0.013),
    ]
    holes = []
    for x in row(4, 0.108):
        holes.append(oval(x, 0, 0.044, n=20))
        for s in sides:
            holes.append(
                [(x + u, s * 0.063 + v) for u, v in rim(0.046, 0.014, 0.006, 2)]
            )
        lathe(
            (x, 0, 0.003),
            [(0.042, -0.003), (0.048, -0.003), (0.048, 0.004), (0.042, 0.004)],
            copper,
            22,
            cap=False,
            closed=True,
        )
    for x in row(5, 0.103):
        for s in sides:
            holes.append(oval(x, 0.056 * s, 0.0078, n=10))
    with at((0, 0, 0.0025)):
        cutout(outline, holes, 0.005, cast)
    for x in row(3, 0.108):
        for s in sides:
            disk((x, 0.0 + s * 0.032, 0.0051), 0.0045, 0.001, oil, Z, b=0, n=8)
    p = (0.26, 0.113, 0)
    with part("WaterNeck", p), at(p, (0, 0, -0.547)):
        with at((0, 0, 0.002)):
            cutout(
                [
                    (-0.068, -0.013),
                    (-0.041, -0.037),
                    (-0.021, -0.044),
                    (0.032, -0.04),
                    (0.073, -0.011),
                    (0.073, 0.014),
                    (0.041, 0.04),
                    (0.006, 0.048),
                    (-0.026, 0.044),
                    (-0.068, 0.015),
                ],
                [
                    oval(0, 0, 0.031, n=16),
                    oval(-0.053, 0, 0.007, n=10),
                    oval(0.054, 0, 0.007, n=10),
                ],
                0.004,
                bronze,
            )
    for j, x in enumerate([0.033, 0.099]):
        with part("Washer_" + str(j), (x, 0.133, 0)):
            lathe(
                (x, 0.133, 0),
                [(0.011, 0), (0.023, 0), (0.023, 0.005), (0.011, 0.005)],
                brass if j else copper,
                14,
                cap=False,
                closed=True,
            )
    socket("Seat")
    note(ground=0)


def piston_cast(i):
    c = [drop, steel, drop][i]
    with at(rot=(-P / 2, 0, 0)):
        lathe(
            O,
            [
                (0.041, -0.042),
                (0.053, -0.042),
                (0.056, -0.037),
                (0.056, 0.044),
                (0.053, 0.048),
                (0.043, 0.048),
                (0.041, 0.039),
            ],
            c,
            20,
            cap=False,
            closed=True,
        )
        cyl((0, 0, 0.043), 0.046, 0.013, gun, n=16)
        cyl((0, 0, -0.014), 0.013, 0.115, gun, X, n=11)
        for z in row(3, 0.011):
            cyl((0, 0, 0.017 + z), 0.0576, 0.004, iron, b=0.0007, n=20)
        for s in sides:
            disk((s * 0.052, 0, -0.014), 0.017, 0.012, gun, X, n=11)
            disk((s * 0.058, 0, -0.014), 0.011, 0.006, oil, X, n=11)
    with at((0, -0.014, 0), rot=(0.151, 0, 0)), at((0, 0.014, 0)):
        eye = (0, -0.204, 0)
        box((0, -0.097, 0), (0.035, 0.174, 0.025), gun, 0.004)
        for s in sides:
            box((0.017 * s, -0.097, 0), (0.009, 0.169, 0.036), drop, 0.002)
        lathe(
            eye,
            [
                (0.021, -0.023),
                (0.037, -0.023),
                (0.042, -0.018),
                (0.042, 0.02),
                (0.037, 0.024),
                (0.021, 0.024),
            ],
            gun,
            17,
            cap=False,
            closed=True,
        )
        lathe(
            eye,
            [(0.02, -0.0235), (0.024, -0.0235), (0.024, 0.0246), (0.02, 0.0246)],
            bronze,
            16,
            cap=False,
            closed=True,
        )
        for s in sides:
            box((0.036 * s, -0.204, 0.001), (0.023, 0.027, 0.031), cast, 0.003)
            disk((0.036 * s, -0.223, 0.001), 0.009, 0.013, brass, n=6)
        socket("Rod_" + str(i), eye)


def service_pistons():
    edit(
        "Laid the piston skirts on their sides. Each has a crown, ring pack, wrist-pin recesses and an I-section conrod with split bronze-lined end bearing."
    )
    for i, (x, y, a) in enumerate(
        [(-0.168, 0.063, -0.054), (0, 0.081, 0.086), (0.135, 0.091, 0.218)]
    ):
        with at((x, y, 0.0576), (0, 0, a)):
            if i == 0:
                piston_cast(i)
            else:
                with part("Piston_" + str(i)):
                    piston_cast(i)
    socket("Seat")
    note(ground=0)


def alternator():
    edit(
        "Vented the case to show copper windings, cut two pierced fixing lugs and insulated the rear terminal. The fan and grooved belt pulley spin on a shared axle."
    )
    z = 0.135
    with at((0, 0, z)):
        lathe(
            O,
            [
                (0.036, -0.075),
                (0.122, -0.075),
                (0.134, -0.066),
                (0.134, 0.061),
                (0.123, 0.076),
                (0.036, 0.076),
            ],
            gun,
            23,
            Y,
            False,
            True,
        )
        for s in sides:
            with at(rot=(P / 2 * s, 0, 0)):
                for j in range(13):
                    with at(rot=(0, 0, T * j / 13)):
                        ell(
                            (0.091, 0, 0.077),
                            (0.026, 0.024, 0.02),
                            copper_wire,
                            n=7,
                            m=4,
                        )
                        box(
                            (0.102, 0.017, 0.083),
                            (0.054, 0.012, 0.034),
                            cast,
                            0.003,
                            (0.16, 0, 0.1),
                        )
                lathe(
                    O,
                    [
                        (0.113, 0.067),
                        (0.132, 0.067),
                        (0.131, 0.079),
                        (0.119, 0.097),
                        (0.114, 0.098),
                    ],
                    steel,
                    21,
                    cap=False,
                    closed=True,
                )
                lathe(
                    O,
                    [
                        (0.034, 0.071),
                        (0.075, 0.071),
                        (0.076, 0.087),
                        (0.068, 0.102),
                        (0.034, 0.106),
                    ],
                    steel,
                    18,
                    cap=False,
                    closed=True,
                )
        with at(rot=(P / 2, 0, 0)):
            for s in sides:
                with at(
                    (s * 0.128, -0.064 if s > 0 else 0.068, 0),
                    rot=(0, 0, -0.449),
                    scale=(s, s, 1),
                ):
                    cutout(
                        [
                            (-0.061, -0.029),
                            (0.025, -0.029),
                            (0.043, -0.014),
                            (0.043, 0.014),
                            (0.025, 0.029),
                            (-0.061, 0.029),
                        ],
                        [oval(0.016, 0, 0.013, n=12)],
                        0.076,
                        cast,
                    )
        with part("Pulley"):
            cyl((0, -0.036, 0), 0.025, 0.23, oil, Y, n=14)
            lathe(
                O,
                [
                    (0.016, -0.177),
                    (0.067, -0.173),
                    (0.068, -0.162),
                    (0.048, -0.157),
                    (0.048, -0.141),
                    (0.068, -0.133),
                    (0.068, -0.126),
                    (0.058, -0.122),
                ],
                iron,
                18,
                Y,
            )
            disk((0, -0.176, 0), 0.028, 0.026, steel, n=6)
            for j in range(10):
                with at(rot=(0, j * T / 10, 0)):
                    box(
                        (0.072, -0.116, 0),
                        (0.071, 0.016, 0.011),
                        gun,
                        0.002,
                        (0.1, 0.339, 0),
                    )
        motion("Pulley", "z")
        disk((0, 0.105, 0), 0.069, 0.046, oil, n=15)
        disk((0, 0.124, 0), 0.058, 0.021, steel, n=13)
        disk((0.051, 0.117, 0.048), 0.018, 0.044, shop_red, n=11)
        disk((0.051, 0.145, 0.048), 0.009, 0.026, brass, n=8)
        socket("Belt", (0, -0.15, 0))
        socket("Terminal", (0.051, 0.159, 0.048))
    note(clearance=["Pulley"])


def coolant_core():
    edit(
        "Opened a double-sided radiator matrix with gaps between copper fins, crimped end tanks and a drain cock. Set a fan mount on the rear face, with bent mounting tabs and a keyed filler cap."
    )
    socket("Base")
    z = 0.343
    for s in sides:
        x = 0.414 * s
        press(
            (x, 0, 0.026),
            [
                (0, 0.081, 0.094, 0.02),
                (0.027, 0.116, 0.154, 0.028),
                (0.589, 0.116, 0.154, 0.028),
                (0.626, 0.091, 0.12, 0.026),
            ],
            engine_blue,
            n=3,
        )
        for i in range(3):
            box((s * 0.365, 0, 0.128 + 0.217 * i), (0.022, 0.171, 0.065), steel, 0.003)
        box((0.281 * s, 0, 0.021), (0.113, 0.198, 0.042), oil, 0.006)
        box((0, 0, z + 0.291 * s), (0.73, 0.14, 0.044), brake, 0.006)
        for zz in row(9, 0.056):
            box((0, s * 0.054, z + zz), (0.745, 0.012, 0.016), gun, 0.002)
    for i, x in enumerate(row(44, 0.0163)):
        for d in sides:
            box(
                (x + 0.002 * d, 0.023 * d, z),
                (0.006, 0.057, 0.541),
                bronze if i % 5 else copper_wire,
                0,
                (0, 0, -0.129 * d),
            )
    for y in sides:
        box((0, y * 0.063, 0.328), (0.343, 0.025, 0.042), brake, 0.006)
        disk((0, y * 0.081, z), 0.079, 0.022, iron, n=14)
        disk((0, y * 0.095, z), 0.043, 0.014, steel, n=10)
    tube(
        [
            (-0.426, 0.036, 0.572),
            (-0.426, 0.116, 0.572),
            (-0.449, 0.174, 0.572),
            (-0.539, 0.234, 0.572),
        ],
        0.041,
        oil,
        n=12,
    )
    stick((-0.526, 0.225, 0.572), (-0.497, 0.204, 0.572), 0.042, steel, n=12)
    lathe(
        (-0.54, 0.235, 0.572),
        [
            (0.041, -0.013),
            (0.043, 0.032),
            (0.037, 0.041),
            (0.025, 0.041),
            (0.025, -0.013),
        ],
        tire,
        14,
        (-0.83, 0.553, 0),
        False,
        True,
    )
    cyl((0.407, 0, 0.646), 0.048, 0.063, gun, n=12)
    with part("Cap", (0.407, 0, 0.679)):
        disk((0.407, 0, 0.693), 0.061, 0.03, brass, Z, n=16)
        box((0.407, 0, 0.7), (0.153, 0.043, 0.028), steel, 0.009, (0, 0, 0.377))
        disk((0.407, 0, 0.714), 0.034, 0.012, ox_red, Z, n=13)
    motion("Cap", "y", [-87, 0])
    disk((-0.411, -0.079, 0.134), 0.031, 0.061, brass, n=8)
    box((-0.411, -0.118, 0.134), (0.034, 0.022, 0.084), shop_red, 0.006)
    socket("Fan", (0, 0.106, z))
    socket("Inlet", (-0.574, 0.255, 0.572))
    note(clearance=["Cap"], ground=0)


def rotor_spare():
    edit(
        "Matched Bluebell's six-stud pattern and cut through both braking surfaces. Separated the drilled ring and vented hat from the fixed caliper and its opposed pads."
    )
    z = 0.036
    with part("Disc", (0, 0, z)):
        with at((0, 0, 0.029)):
            cutout(
                oval(0, 0, 0.153, n=32),
                [oval(0, 0, 0.097, n=26)]
                + [oval(0.13 * x, 0.13 * y, 0.006, n=7) for x, y in circle(18)],
                0.026,
                steel,
            )
        ring((0, 0, 0.0416), 0.148, 0.00094, "M85939f", n=30, k=4)
        with at((0, 0, 0.051)):
            cutout(
                oval(0, 0, 0.103, n=24),
                [oval(0, 0, 0.054, n=20)]
                + [oval(0.079 * x, 0.079 * y, 0.014, n=10) for x, y in circle(6)],
                0.056,
                cast,
            )
        for j, (x, y) in enumerate(circle(6)):
            ring((x * 0.079, y * 0.079, 0.079), 0.017, 0.002, brass, n=10, k=5)
        socket("Axle", (0, 0, 0.021))
    for q in (0.008, 0.054):
        poly(
            [
                (-0.074, 0.093),
                (-0.029, 0.113),
                (0.033, 0.114),
                (0.077, 0.087),
                (0.091, 0.141),
                (0.056, 0.186),
                (-0.046, 0.182),
                (-0.081, 0.161),
            ],
            q,
            0.012,
            oil,
        )
        box((0, 0.162, q), (0.184, 0.093, 0.014), ox_red, 0.005)
    box((0, 0.185, 0.031), (0.178, 0.046, 0.048), shop_red, 0.012)
    box((0, 0.162, 0.067), (0.184, 0.103, 0.033), gloss(shop_red), 0.014, k=2)
    for x in [-0.061, 0.061]:
        disk((x, 0.14, 0.079), 0.03, 0.028, shop_red, Z, n=12)
        disk((x, 0.14, 0.094), 0.014, 0.009, iron, Z, n=6)
    motion("Disc", "y")
    note(clearance=["Disc"], ground=0)


def starter_battery():
    edit(
        "Fluted the case, recessed six refill caps and marked the two terminals with raised polarity signs. Built a folding carry bail and a worn cream twelve-volt label."
    )
    press(
        O,
        [
            (0, 0.376, 0.214, 0.019),
            (0.012, 0.397, 0.233, 0.019),
            (0.037, 0.396, 0.23, 0.019),
            (0.048, 0.376, 0.209, 0.014),
            (0.209, 0.379, 0.217, 0.015),
        ],
        "333b42",
        n=3,
    )
    box((0, 0, 0.213), (0.409, 0.239, 0.042), oil, 0.01)
    for x in row(6, 0.058):
        disk((x, 0.053, 0.237), 0.025, 0.013, "d2ba93", Z, n=11)
        box(
            (x, 0.053, 0.244),
            (0.031, 0.006, 0.002),
            umber,
            0.0005,
            (0, 0, 0.232 + x * 3),
        )
        box((x, 0.108, 0.127), (0.009, 0.008, 0.152), rubber, 0.002)
    for s in sides:
        x = 0.151 * s
        col = shop_red if s > 0 else tire
        cyl((x, -0.06, 0.243), 0.033, 0.025, col, n=13)
        cyl((x, -0.06, 0.262), 0.022, 0.027, gun, n=13, r2=0.02)
        disk((x, -0.061, 0.273), 0.017, 0.011, steel, Z, n=13)
        box((x * 0.646, -0.054, 0.236), (0.027, 0.006, 0.004), ivory, 0.001)
        if s > 0:
            box((x * 0.646, -0.054, 0.236), (0.006, 0.027, 0.004), ivory, 0.001)
        disk((0.209 * s, 0, 0.202), 0.026, 0.0206, steel, X, n=14)
        for q in sides:
            box((x + 0.012 * q, -0.106, 0.117), (0.009, 0.018, 0.153), iron, 0.002)
    flat_panel((0, -0.11, 0.12), 0.24, 0.104, 0.012, 0.009, "edd4a2")
    digits((-0.047, -0.117, 0.119), "12", 0.069, ox_red)
    for s in sides:
        beam(
            (0.062, -0.119, 0.087),
            (0.062 + 0.022 * s, -0.119, 0.151),
            0.009,
            engine_blue,
            0.002,
        )
    p = (0, 0, 0.202)
    with part("Bail", p):
        path = [
            (-0.227, 0, 0.196),
            (-0.227, 0, 0.317),
            (-0.217, 0, 0.339),
            (-0.199, 0, 0.346),
            (0.199, 0, 0.346),
            (0.217, 0, 0.339),
            (0.227, 0, 0.317),
            (0.227, 0, 0.196),
        ]
        strip(path, 0.032, 0.015, coolgray, Y)
        cyl((0, 0, 0.346), 0.027, 0.21, rubber, X, n=12)
        for s in sides:
            disk((0.231 * s, 0, 0.202), 0.018, 0.023, iron, X, n=13)
        socket("Grip", (0, 0, 0.346))
    motion("Bail", "x", [-54, 72])
    note(clearance=["Bail"], ground=0)
    socket("Base")
    socket("Plus", (0.151, -0.06, 0.279))
    socket("Minus", (-0.151, -0.06, 0.279))


def viscous_fan():
    edit(
        "Swept seven pitched blades around a finned clutch with separate bolt heads. Left the guard open on both sides and centered the shaft on the radiator's fan mount."
    )
    socket("Seat", (0, -0.104, 0.312))
    z = 0.312
    with at((0, 0, z)):
        lathe(
            O,
            [
                (0.286, -0.052),
                (0.303, -0.052),
                (0.306, -0.043),
                (0.306, 0.041),
                (0.302, 0.053),
                (0.287, 0.053),
            ],
            oil,
            35,
            Y,
            False,
            True,
        )
        for j in range(4):
            with at(rot=(0, 0.785 + 0.5 * P * j, 0)):
                beam((0.047, -0.091, 0), (0.299, -0.074, 0), (0.022, 0.016), gun, 0.003)
                box((0.292, -0.055, 0), (0.025, 0.069, 0.061), oil, 0.005)
        disk((0, -0.083, 0), 0.071, 0.027, iron, n=16)
        with part("Blades"):
            lathe(
                O,
                [(0.055, -0.068), (0.069, -0.053), (0.078, 0.036), (0.062, 0.067)],
                brake,
                18,
                Y,
            )
            for j in range(7):
                with at(rot=(0, T * j / 7, 0)):
                    profile = [
                        (0.059, 0.021, 0),
                        (0.098, 0.038, 0.004),
                        (0.186, 0.065, 0.024),
                        (0.249, 0.073, 0.055),
                        (0.258, 0.05, 0.066),
                    ]
                    surface(
                        [
                            [
                                (r - u * 0.009, 0.024 * u - 0.008 * u * u, d + u * w)
                                for u in [-1, -0.5, 0, 0.5, 1]
                            ]
                            for r, w, d in profile
                        ],
                        ivory,
                        back="e4c695",
                        thickness=0.006,
                    )
            for j in range(5):
                disk((0, 0.022 + j * 0.009, 0), 0.084, 0.005, steel, n=16)
            disk((0, 0.072, 0), 0.053, 0.032, gun, n=14)
            fasten((0, 0.087, 0), 0.033, Y, brass)
    motion("Blades", "z")
    note(clearance=["Blades"])


def suspension_stock():
    edit(
        "Replaced the ring piles with six continuous spring coils wound around the dampers. Each eye is bored through and the three matched pairs lift separately from a divided slat crate."
    )
    box((0, 0, 0.016), (0.688, 0.438, 0.032), maple, 0.003)
    for x in row(4, 0.223):
        box((x, 0, 0.14), (0.014, 0.429, 0.225), sawn(maple), 0.003)
    box((0, 0, 0.146), (0.682, 0.009, 0.237), maple, 0.002)
    for s in sides:
        for t in sides:
            box((0.334 * s, 0.209 * t, 0.155), (0.024, 0.026, 0.288), bronze, 0.005)
        for z in [0.064, 0.156, 0.248]:
            box((0, 0.224 * s, z), (0.714, 0.024, 0.077), sawn(maple), 0.003)
            box((0.349 * s, 0, z), (0.023, 0.416, 0.077), sawn(maple, 0.046), 0.003)
            for t in sides:
                disk((0.331 * t, 0.237 * s, z), 0.008, 0.005, gun, n=7, b=0)
        box((s * 0.345, 0, 0.283), (0.031, 0.452, 0.041), gun, 0.003)
    for j, x in enumerate(row(3, 0.222)):
        c = [shop_red, toolyellow, blue][j]
        flat_panel((x, -0.237, 0.158), 0.144, 0.081, 0.003, 0.008, c, n=2)
        for t in sides:
            disk((x + 0.058 * t, -0.24, 0.158), 0.004, 0.003, iron, n=7)
        digits(
            (x, -0.24, 0.157), str([65, 90, 115][j]), 0.042, ink if j == 1 else cream
        )
        for k, y in enumerate([-0.104, 0.104]):
            p = (x, y, 0.0323)
            key = "Shock_%s%s" % (j, k)
            with part(key, p), at(p, (0, 0, 0.074 * (j + k) - 0.083)):
                disk((0, 0, 0.021), 0.073, 0.042, oil, Z, n=13)
                cyl((0, 0, 0.176), 0.043, 0.318, brake, n=12)
                cyl((0, 0, 0.299), 0.027, 0.253, steel, n=12)
                tube(
                    [
                        (
                            0.069 * cos(i * T / 11),
                            0.069 * sin(i * T / 11),
                            0.049 + i * 0.307 / 66,
                        )
                        for i in range(67)
                    ],
                    0.0116,
                    gloss(c),
                    n=5,
                )
                disk((0, 0, 0.373), 0.081, 0.034, iron, Z, n=14)
                disk((0, 0, 0.387), 0.076, 0.023, c, Z, n=13)
                lathe(
                    (0, 0, 0.455),
                    [
                        (0.032, -0.04),
                        (0.054, -0.04),
                        (0.066, -0.031),
                        (0.066, 0.031),
                        (0.054, 0.04),
                        (0.032, 0.04),
                    ],
                    gun,
                    14,
                    Y,
                    False,
                    True,
                )
                lathe(
                    (0, 0, 0.455),
                    [(0.018, -0.043), (0.036, -0.043), (0.036, 0.043), (0.018, 0.043)],
                    iron,
                    12,
                    Y,
                    False,
                    True,
                )
                socket(key, (0, 0, 0.455))
            motion(key, "y", [0, 0.501], "slide")
    note(ground=0, clearance=[k for k in source.model.parts if k.startswith("Shock_")])


def fastener_tray():
    edit(
        "Pressed a shallow partitioned parts tray with scooped ends and a painted lip. Sorted bolts, shims and flanged nuts into four individual removable sets."
    )
    c = "3a8588"
    press(
        O,
        [
            (0, 0.423, 0.225, 0.021),
            (0.015, 0.445, 0.244, 0.022),
            (0.061, 0.461, 0.264, 0.019),
            (0.065, 0.456, 0.259, 0.017),
            (0.065, 0.438, 0.244, 0.014),
            (0.014, 0.412, 0.219, 0.018),
        ],
        c,
        n=3,
    )
    for x in row(3, 0.104):
        box((x, 0, 0.036), (0.009, 0.231, 0.054), pine, 0.003)
    for j, x in enumerate(row(4, 0.104)):
        with part("Bin_" + str(j), (x, 0, 0.016)), at((x, 0, 0.0144)):
            if j in (0, 3):
                for t in range(3):
                    with at(
                        ((t - 1) * 0.029, (t % 2 - 0.5) * 0.014, 0.01396),
                        rot=(-P / 2, 0, P * ((t + j) % 2)),
                    ):
                        cyl(O, 0.008, 0.128, brass if j else steel, n=9)
                        lathe(
                            O,
                            [
                                (0.012, -0.078),
                                (0.016, -0.074),
                                (0.016, -0.062),
                                (0.013, -0.059),
                            ],
                            drop,
                            6,
                            flat=True,
                        )
                        for k in range(5):
                            disk(
                                (0, 0, 0.02 + k * 0.009), 0.009, 0.004, gun, Z, n=8, b=0
                            )
            else:
                for t in range(3):
                    with at((0.007 * (-1) ** t, (t - 1) * 0.062, 0)):
                        for v in range(2 if j == 1 else 3):
                            with at(
                                (0, 0, v * (0.0223 if j == 1 else 0.0074)),
                                rot=(0, 0, t * 0.36 + v * 0.23),
                            ):
                                if j == 1:
                                    lathe(
                                        O,
                                        [
                                            (0.011, 0),
                                            (0.023, 0),
                                            (0.026, 0.004),
                                            (0.026, 0.018),
                                            (0.024, 0.022),
                                            (0.011, 0.022),
                                        ],
                                        brake,
                                        6,
                                        cap=False,
                                        closed=True,
                                        flat=True,
                                    )
                                else:
                                    lathe(
                                        O,
                                        [
                                            (0.012, 0),
                                            (0.027, 0),
                                            (0.027, 0.007),
                                            (0.012, 0.007),
                                        ],
                                        brass,
                                        11,
                                        cap=False,
                                        closed=True,
                                    )
    for s in sides:
        flat_panel((0, s * 0.129, 0.036), 0.127, 0.042, 0.008, 0.006, ivory, n=2)
        with at((0, 0.134 * s, 0.036), (0, 0, P if s > 0 else 0)):
            digits(O, "16", 0.027, iron)
    socket("Seat")
    note(ground=0)
