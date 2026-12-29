"""Working jacks, kickstands, outriggers and inertial supports."""

from refit import *
from frame_shop import tube_stock
from tackle import helical, guide_plate
from haulage import safety_patch


def foot(p=O, r=0.17, square=False):
    with at(p):
        if square:
            flat_panel((0, 0, 0.017), r * 2.24, r * 1.97, 0.034, 0.048, rubber, Z)
            flat_panel((0, 0, 0.051), r * 2.14, r * 1.89, 0.044, 0.041, gun, Z)
            for x in row(3, 0.072):
                box((x, 0, 0.075), (0.028, r * 1.686, 0.018), steel, 0.005)
        else:
            lathe(
                O,
                [
                    (r * 0.875, 0),
                    (r, 0.014),
                    (r, 0.035),
                    (0.94 * r, 0.048),
                    (0.86 * r, 0.049),
                ],
                rubber,
                18,
            )
            lathe(
                O,
                [
                    (r * 0.862, 0.045),
                    (r * 0.882, 0.062),
                    (r * 0.851, 0.074),
                    (0.573 * r, 0.078),
                    (0.298 * r, 0.113),
                ],
                gun,
                n=18,
            )
            for a, b in circle(6):
                bolt((a * r * 0.63, b * r * 0.63, 0.078), 0.014, Z, steel)
        cyl((0, 0, 0.122), 0.084, 0.073, iron, Y, n=12)
        for s in sides:
            bolt((0, 0.051 * s, 0.122), 0.042, Y, steel)
        socket("Ground")


def cylinder_wall(z0, z1, r0, r1, c, n=16):
    lathe(
        O,
        [
            (r0, z0),
            (r1 - 0.007, z0),
            (r1, z0 + 0.007),
            (r1, z1 - 0.007),
            (r1 - 0.007, z1),
            (r0, z1),
        ],
        c,
        n,
        Z,
        False,
        True,
    )


def jack(i):
    if i == 0:
        # The screw projects through the nut, the crank follows the thread
        # and turns independently of the swivel foot.
        cylinder_wall(0.523, 0.879, 0.075, 0.124, "be4337", 18)
        for z in (0.529, 0.867):
            cylinder_wall(z - 0.021, z + 0.019, 0.071, 0.142, iron)
        for z in (0.608, 0.789):
            cylinder_wall(z - 0.021, z + 0.019, 0.113, 0.13, "dc6446")
        box((0, 0.156, 0.716), (0.332, 0.095, 0.27), gun, 0.019)
        for x in (-0.134, 0.134):
            for z in (0.625, 0.792):
                bolt((x, 0.092, z), 0.018, Y, steel)
        socket("Chassis", (0, 0.2035, 0.716))
        for x in (-0.134, 0.134):
            studs((x, 0.21, 0.625), (x, 0.21, 0.792), 2, 0.023, Y, iron)
        with part("Foot", (0, 0, 0.123)):
            foot()
            cyl((0, 0, 0.196), 0.076, 0.057, steel, n=10)
            with part("Screw", (0, 0, 0.228)):
                cyl((0, 0, 0.613), 0.047, 0.778, steel, n=14)
                helical((0, 0, 0.58), 0.051, 0.010, 0.704, 32, gun, Z, 12)
                cyl((0, 0, 0.99), 0.086, 0.112, red, n=10)
                cyl((0, 0, 0.996), 0.024, 0.517, steel, X, n=10)
                cyl((0.244, 0, 0.996), 0.049, 0.175, board(honey), X, 0.015, n=14)
                for s in sides:
                    cyl((0.244 + s * 0.078, 0, 0.996), 0.049, 0.017, brass, X, n=14)
                cyl((-0.264, 0, 0.996), 0.04, 0.044, iron, X, n=12)
                socket("Grip", (0.237, 0, 0.996))
        motion("Foot", "y", [0, 0.251], "slide")
        motion("Screw", "y")
        note(drive_ratios={"Foot": {"Screw": 360 / 0.022}}, clearance=["Foot"])
        edit(
            "Cut an open threaded barrel with a true spiral spindle, sliding swivel foot and a crank geared to 22 mm per turn"
        )
    elif i == 1:
        cylinder_wall(0.552, 1.17, 0.066, 0.139, "ed9b26")
        for z in (0.572, 1.16):
            cylinder_wall(z - 0.029, z + 0.028, 0.068, 0.158, iron)
        cylinder_wall(0.538, 0.578, 0.061, 0.119, steel)
        cyl((0, 0, 1.205), 0.137, 0.041, gun)
        for a, b in circle(6):
            bolt((a * 0.104, 0.104 * b, 1.23), 0.018, Z, steel)
        box((0, 0.157, 0.937), (0.354, 0.091, 0.355), gun, 0.023)
        for s in sides:
            box((s * 0.149, 0.072, 0.91), (0.037, 0.156, 0.27), iron, 0.016)
            for z in (0.841, 1.026):
                bolt((s * 0.142, 0.109, z), 0.023, Y, brass)
        for x in (-0.134, 0.134):
            studs((x, 0.213, 0.841), (x, 0.213, 1.026), 2, 0.027, Y, gun)
        socket("Chassis", (0, 0.203, 0.937))
        for z in (0.639, 1.097):
            disk((0, -0.159, z), 0.044, 0.086, brass, n=6)
        tube(
            [
                (0, -0.18, 1.098),
                (0, -0.219, 1.102),
                (-0.049, -0.232, 1.038),
                (-0.132, -0.171, 0.978),
                (-0.167, -0.146, 0.738),
                (-0.108, -0.183, 0.656),
                (-0.055, -0.213, 0.637),
                (0, -0.218, 0.637),
                (0, -0.178, 0.641),
            ],
            0.019,
            rubber,
            n=8,
        )
        gauge((0, -0.15, 0.884), 0.082)
        with part("Foot", (0, 0, 0.122)):
            foot(r=0.218, square=True)
            cyl((0, 0, 0.48), 0.054, 0.721, chrome)
            cyl((0, 0, 0.219), 0.086, 0.093, gun)
            ring((0, 0, 0.271), 0.067, 0.011, red, n=12, k=5)
        motion("Foot", "y", [0, 0.241], "slide")
        note(clearance=["Foot"])
        edit(
            "Opened the bore for a sliding chromed piston, added a pressure dial, hose couplings and an articulated shoe with a rubber sole"
        )


def leg():
    # Negative rotation raises the foot to the front, away from the mounting face.
    point = V((0, 0.19, 0.766))
    box((0, 0.391, 0.778), (0.46, 0.057, 0.371), iron, 0.022)
    socket("Chassis", (0, 0.4195, 0.778))
    for s in sides:
        with at((0.166 * s, 0, 0), SIDE):
            poly(
                [
                    (0.179, 0.648),
                    (0.393, 0.581),
                    (0.388, 0.954),
                    (0.199, 0.877),
                    (0.124, 0.838),
                    (0.109, 0.716),
                ],
                0,
                0.056,
                "217976",
            )
            cyl((0.19, 0.766, 0.049 * s), 0.091, 0.056, iron, n=12)
            bolt((0.19, 0.766, 0.086 * s), 0.046, Z, brass)
            for z in (0.633, 0.921):
                bolt((0.354, z, s * 0.046), 0.021, Z, steel)
    with part("Hinge", point):
        basepoint = V((0, -0.132, 0.121))
        tube_stock(
            (basepoint + point) * 0.5,
            (point - basepoint).length,
            0.154,
            0.143,
            0.018,
            "429590",
            point - basepoint,
        )
        cyl(point, 0.101, 0.263, gun, X, n=14)
        cyl(basepoint, 0.084, 0.199, iron, X, n=12)
        for s in sides:
            x = s * 0.099
            bolt((x, -0.132, 0.121), 0.043, X, steel)
            with at((x, -0.062, 0.264), (0, 0.462, 0)):
                box(O, (0.029, 0.113, 0.106), gun)
        foot((0, -0.132, 0), 0.204, True)
        disk((0, 0.005, 0.492), 0.029, 0.269, steel, X)
        tube(
            [
                (-0.117, 0.006, 0.49),
                (-0.183, -0.012, 0.46),
                (-0.188, -0.076, 0.418),
                (-0.14, -0.09, 0.365),
                (0.137, -0.09, 0.365),
                (0.185, -0.068, 0.418),
                (0.183, -0.011, 0.461),
                (0.117, 0.006, 0.49),
            ],
            0.017,
            red,
        )
    motion("Hinge", "x", [-79, 0])
    note(clearance=["Hinge"])
    edit(
        "Moved the shoe onto the kickstand, doubled the hinge cheeks and fitted a wire release bail that folds with the leg"
    )


def skate():
    # Rubber stops and tie braces meet a single rotating anti-wheelie axle.
    for s in sides:
        with at((0.333 * s, -0.742, 0.704)):
            flat_panel(O, 0.162, 0.309, 0.073, 0.032, gun)
            for z in (-0.091, 0.091):
                bolt((0, 0.047, z), 0.023, Y, steel)
            socket("Rail_" + ("L" if s < 0 else "R"), (0, -0.037, 0))
        for z in (0.613, 0.777):
            stick(
                (0.333 * s, -0.726, z),
                (0.07 * s, 0.571, 0.155),
                0.034,
                steel,
                0.025,
                n=10,
            )
            stick(
                (0.333 * s, -0.685, z),
                (0.303 * s, -0.542, 0.521 + (z - 0.613) * 0.915),
                0.047,
                cherry,
                n=10,
            )
        stick((0.333 * s, -0.652, 0.643), (-0.124 * s, 0.28, 0.28), 0.019, gun, n=8)
        with at((0.091 * s, 0.56, 0.146), SIDE):
            poly(
                [
                    (-0.24, 0.122),
                    (-0.076, 0.005),
                    (-0.052, -0.071),
                    (0.062, -0.06),
                    (0.088, 0.039),
                    (-0.201, 0.182),
                ],
                0,
                0.034,
                cherry,
            )
        cyl((0.113 * s, 0.56, 0.146), 0.052, 0.026, iron, X)
    cyl((0, -0.71, 0.704), 0.039, 0.651, gun, X)
    box((0, -0.235, 0.492), (0.509, 0.08, 0.046), gun, 0.014)
    cyl((0, 0.56, 0.146), 0.023, 0.254, steel, X, n=12)
    socket("Chassis", (0, -0.779, 0.704))
    with part("Rollers", (0, 0.56, 0.146)):
        for s in sides:
            x = 0.214 * s
            lathe(
                (x, 0.56, 0.146),
                [
                    (0.069, -0.051),
                    (0.116, -0.048),
                    (0.143, -0.036),
                    (0.146, 0),
                    (0.143, 0.039),
                    (0.115, 0.053),
                    (0.069, 0.051),
                ],
                rubber,
                20,
                X,
                False,
                True,
            )
            cyl((x, 0.56, 0.146), 0.082, 0.116, red, X, n=14)
            for u, v in circle(5):
                cyl(
                    (x + 0.055 * s, 0.56 + 0.056 * u, 0.146 + 0.056 * v),
                    0.014,
                    0.012,
                    iron,
                    X,
                    0,
                    7,
                )
            bolt((x + 0.07 * s, 0.56, 0.146), 0.034, X, steel)
            cyl((x - 0.069 * s, 0.56, 0.146), 0.031, 0.032, gun, X, n=10)
    motion("Rollers", "x")
    note(clearance=["Rollers"])
    edit(
        "Replaced disconnected bars with triangulated stays, a cross brace and two crowned rollers around one moving axle"
    )


def outrigger():
    tube_stock((1.236, 0, 0.726), 0.991, 0.311, 0.312, 0.033, iron)
    for x in (0.784, 1.597):
        tube_stock((x, 0, 0.726), 0.089, 0.349, 0.342, 0.025, gun)
        for t in sides:
            bolt((x, 0.175 * t, 0.725), 0.047, Y, steel)
    flat_panel((1.759, 0, 0.726), 0.474, 0.457, 0.06, 0.038, gun, X)
    with at((1.786, 0, 0.726), SIDE):
        for s in sides:
            for t in sides:
                bolt((0.172 * s, 0.169 * t, 0), 0.033, Z, iron)
    socket("Chassis", (1.789, 0, 0.726))
    with part("Outboard", (0.742, 0, 0.726)):
        box((0.648, 0, 0.726), (1.086, 0.215, 0.214), gold, 0.021)
        for s in sides:
            with at((0, 0, 0), (0, 0, 0 if s < 0 else P)):
                stripes((0.453 * (-s), -0.109, 0.726), 0.573, 0.137, iron, 5)
        cylinder_wall(0.445, 0.938, 0.069, 0.122, red)
        cylinder_wall(0.431, 0.49, 0.064, 0.145, iron)
        cylinder_wall(0.899, 0.944, 0.074, 0.139, gun)
        cyl((0, 0, 0.962), 0.141, 0.033, iron)
        for a, b in circle(6):
            bolt((a * 0.091, b * 0.091, 0.98), 0.019, Z, steel)
        with part("Foot", (0, 0, 0.123)):
            cyl((0, 0, 0.394), 0.058, 0.559, chrome)
            foot(r=0.237, square=True)
        socket("RamHead", (0, 0, 0.978))
    motion("Outboard", "x", [0, 0.413], "slide")
    motion("Foot", "y", [0, 0.233], "slide")
    note(clearance=["Outboard"])
    edit(
        "Nested a retracting vertical foot under the sliding extension and cut the matching square receiver through the truck-side sleeve"
    )


def support(i):
    if i < 2:
        jack(i)
    elif i == 2:
        leg()
    elif i == 3:
        skate()
    elif i == 4:
        outrigger()
    elif i == 5:
        flywheel()
    elif i == 6:
        weights()
    elif i == 7:
        level()


def flywheel():
    socket("Chassis", (0, 0.212, 0))
    for j in range(3):
        a = j * T / 3
        with at(rot=(0, a, 0)):
            box((0, 0.168, 0.099), (0.072, 0.069, 0.231), gun)
            disk((0, 0.166, 0.218), 0.057, 0.084, gun, n=12)
            bolt((0, 0.215, 0.218), 0.032, Y, steel)
    disk((0, 0.163, 0), 0.159, 0.091, iron, n=18)
    with part("RotatingMass"):
        lathe(
            O,
            [
                (0.396, -0.065),
                (0.418, -0.088),
                (0.492, -0.088),
                (0.512, -0.066),
                (0.512, 0.066),
                (0.492, 0.088),
                (0.418, 0.088),
                (0.396, 0.065),
            ],
            iron,
            36,
            Y,
            False,
            True,
        )
        for s in sides:
            ring((0, s * 0.088, 0), 0.482, 0.013, chrome, Y, 36, 5)
            ring((0, s * 0.086, 0), 0.426, 0.009, brass, Y, 36, 6)
        for j in range(6):
            with at(rot=(0, j * T / 6, 0)):
                poly(
                    [
                        (-0.053, 0.041),
                        (0.044, 0.073),
                        (0.058, 0.217),
                        (0.145, 0.322),
                        (0.198, 0.374),
                        (0.136, 0.406),
                        (0.065, 0.378),
                        (0.004, 0.299),
                        (-0.058, 0.156),
                    ],
                    0,
                    0.079,
                    "ae4333",
                    F,
                )
                disk((0.087, 0, 0.354), 0.068, 0.134, brass, n=12)
                bolt((0.087, -0.076, 0.354), 0.033, Y, steel)
                for u in (0.017, 0.213):
                    disk(
                        (0.452 * sin(u), -0.089, 0.452 * cos(u)), 0.012, 0.009, gun, n=7
                    )
        disk(O, 0.117, 0.219, red)
        lathe(
            (0, -0.079, 0),
            [
                (0.043, -0.066),
                (0.081, -0.066),
                (0.092, -0.048),
                (0.092, -0.013),
                (0.045, -0.007),
            ],
            steel,
            18,
            Y,
            False,
            True,
        )
        disk((0, -0.117, 0), 0.043, 0.039, iron, n=10)
        box((0, -0.139, 0.041), (0.027, 0.025, 0.038), brass)
        for x, z in circle(6):
            bolt((0.107 * x, -0.119, 0.107 * z), 0.014, Y, steel)
        socket("Spindle", (0, -0.146, 0))
    motion("RotatingMass", "z")
    note(ground=0, clearance=["RotatingMass"])
    edit(
        "Swept cast spokes into a thick stepped flywheel with keyed spindle, machined band and independent backplate bearing"
    )


def weights():
    # Suitcase-style cast weights slotted into a removable rack.
    guide_plate((0, 0, 0.031), (1.377, 0.48, 0.062), gun, 0.019)
    for s in sides:
        box((s * 0.647, 0.018, 0.231), (0.048, 0.42, 0.376), red, 0.019)
        for z in (0.131, 0.327):
            bolt((s * 0.672, 0, z), 0.026, X, steel)
    for s in sides:
        box((0, 0.211 * s, 0.102), (1.342, 0.042, 0.122), gun, 0.01)
        for x in (-0.583, 0.583):
            bolt((x, 0.238 * s, 0.109), 0.022, Y, steel)
    for j, x in enumerate(row(6, 0.203)):
        label = "Block_" + str(j + 1)
        with part(label, (x, 0, 0.072)):
            with at((x, 0, 0.071), SIDE):
                c = ["404657", "474c57", "515762", "474c57", "394256", "474c57"][j]
                poly(
                    [
                        (-0.176, 0),
                        (0.176, 0),
                        (0.176, 0.067),
                        (0.222, 0.157),
                        (0.222, 0.328),
                        (0.169, 0.391),
                        (-0.149, 0.391),
                        (-0.221, 0.296),
                        (-0.221, 0.151),
                        (-0.176, 0.061),
                    ],
                    0,
                    0.185,
                    c,
                )
                for s in sides:
                    flat_panel(
                        (0, 0.216, 0.089 * s), 0.316, 0.235, 0.019, 0.042, iron, Z
                    )
                    box((s * 0.221, 0.22, 0), (0.021, 0.126, 0.118), iron, 0.012)
                tube(
                    [
                        (-0.118, 0.376, 0),
                        (-0.118, 0.476, 0),
                        (-0.082, 0.496, 0),
                        (0.082, 0.496, 0),
                        (0.118, 0.476, 0),
                        (0.118, 0.363, 0),
                    ],
                    0.027,
                    c,
                    n=8,
                )
                cyl((0, 0.493, 0), 0.034, 0.179, steel if j != 2 else gold, X, n=12)
            digits((x, -0.235, 0.282), "25", 0.07, fog)
            socket("Lift_" + str(j + 1), (x, 0, 0.57))
        motion(label, "y", [0, 0.612], "slide")
    socket("Chassis")
    note(clearance=["Block_" + str(i + 1) for i in range(6)])
    edit(
        "Cast six individual handled suitcase weights into a removable side-locking rack with lifting eyes and raised mass marks"
    )


def level():
    # The pitch axis belongs to the roll ring. Trunnions terminate before
    # the deck, leaving clear room underneath throughout a combination pose.
    c = "d35832"
    lathe(
        O,
        [
            (0.691, -0.037),
            (0.716, -0.059),
            (0.771, -0.059),
            (0.802, -0.031),
            (0.802, 0.037),
            (0.778, 0.053),
            (0.689, 0.053),
        ],
        gun,
        36,
        Z,
        False,
        True,
    )
    for a, b in circle(8):
        bolt((a * 0.738, b * 0.738, 0.064), 0.029, Z, steel)
    for s in sides:
        y = 0.739 * s
        box((0, y, 0), (0.236, 0.142, 0.191), iron, 0.029)
        disk((0, 0.827 * s, 0), 0.076, 0.059, brass)
        bolt((0, 0.866 * s, 0), 0.043, Y, gun)
        ring((0, 0.752 * s, 0), 0.104, 0.02, steel, Y, n=16, k=6)
    socket("Chassis", (0, 0, -0.059))
    with part("Roll", O):
        lathe(
            O,
            [
                (0.522, -0.043),
                (0.547, -0.056),
                (0.611, -0.056),
                (0.624, -0.037),
                (0.624, 0.039),
                (0.611, 0.056),
                (0.532, 0.056),
            ],
            c,
            36,
            Z,
            False,
            True,
        )
        for s in sides:
            disk((0, s * 0.622, 0), 0.036, 0.081, steel, n=12)
            cyl((s * 0.558, 0, 0), 0.081, 0.097, gun, X, n=12)
            bolt((s * 0.617, 0, 0), 0.041, X, steel)
            for j in range(7):
                a = j * 0.107 - 0.334
                with at(rot=(0, 0, a + (P if s > 0 else 0))):
                    box(
                        (0, -0.571, 0.057),
                        (0.013, 0.071 if j == 3 else 0.034, 0.009),
                        ivory,
                        0.002,
                    )
        with part("Pitch", O):
            cyl(O, 0.472, 0.121, teal, n=32)
            ring((0, 0, 0.032), 0.461, 0.017, steel, Z, 32, 6)
            cyl((0, 0, 0.067), 0.418, 0.024, tire, n=32)
            for x in row(9, 0.081):
                l = 2 * sqrt(0.395**2 - x * x)
                box((x, 0, 0.079), (0.042, l, 0.012), "R49515b", 0.004)
            for s in sides:
                cyl((s * 0.482, 0, 0), 0.031, 0.052, steel, X, n=10)
            socket("Payload", (0, 0, 0.085))
            socket("Deck", (0, 0, 0.085))
    motion("Roll", "z", [-33, 33])
    motion("Pitch", "x", [-33, 33])
    note(ground=0, clearance=["Roll", "Pitch"], deck_m=[0.532, 0.532])
    edit(
        "Recentered a nested two-axis leveling platform with axle stubs in the ring, readable pitch scale and a nonslip surface"
    )
