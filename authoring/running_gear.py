"""Wheel shop. Axles along X, the finished side faces +X.
Use the measured rolling envelope, not the rim diameter, when checking a swap.
"""

from refit import *
from motors import *

# Contact radius and section width in metres. Includes the working tread.
SIZES = [
    (0.38, 0.247),
    (0.38, 0.209),
    (0.419, 0.264),
    (0.38, 0.242),
    (0.715, 0.415),
    (0.351, 0.226),
    (0.581, 0.559),
    (0.38, 0.329),
    (0.516, 0.314),
    (0.672, 0.425),
    (0.534, 0.112),
    (0.181, 0.126),
    (0.347, 0.14),
    (0.412, 0.287),
    (0.618, 0.391),
    (0.38, 0.242),
    (0.542, 0.376),
    (0.592, 0.454),
    (0.577, 0.455),
    (0.404, 0.51),
]


def orbit(n, phase=0):
    for i in range(n):
        with at(rot=(T * (i + phase) / n, 0, 0)):
            yield i


def carcass(seat, edge=0.954, wide=False, whitewall=False):
    # Recess the tire bead behind a separate rim flange.
    shoulder = 0.442 if wide else 0.369
    profile = [
        (seat - 0.017, -0.361),
        (seat + 0.024, -0.437),
        (seat + 0.132, -0.493),
        (edge * 0.862, -0.503),
        (edge * 0.951, -0.46),
        (edge, -shoulder),
        (edge + 0.006, -0.108),
        (edge + 0.006, 0.12),
        (edge, shoulder),
        (edge * 0.95, 0.461),
        (edge * 0.854, 0.506),
        (seat + 0.092, 0.487),
        (seat - 0.006, 0.414),
    ]
    lathe(O, profile, rubber, 32, X, False, True)
    for t in sides:
        ring((0.488 * t, 0, 0), edge * 0.815, 0.013, "R464451", X, 32, 5)
        if not whitewall:
            ring((0.451 * t, 0, 0), seat + 0.034, 0.013, tire, X, 28, 5)
    if whitewall:
        lathe(
            O,
            [
                (seat + 0.008, 0.421),
                (seat + 0.076, 0.512),
                (0.761, 0.523),
                (0.835, 0.514),
                (0.848, 0.484),
                (0.77, 0.462),
            ],
            ivory,
            32,
            X,
            False,
            True,
        )
        ring((0.516, 0, 0), 0.789, 0.013, white, X, 32, 5)


def stamp_tread(mode):
    if mode in ("radial", "liner", "winter", "mud", "fan", "power", "armour", "lock"):
        n = {
            "radial": 24,
            "liner": 28,
            "winter": 19,
            "mud": 21,
            "fan": 27,
            "power": 21,
            "armour": 16,
            "lock": 14,
        }[mode]
        heavy = mode in ("winter", "mud", "armour", "lock")
        for j in orbit(n):
            for s in sides:
                if heavy:
                    # The offset shoulders and bent bars sweep soil out of the tread.
                    poly(
                        [
                            (0.047 * s, -0.082),
                            (0.382 * s, -0.212),
                            (0.493 * s, -0.187),
                            (0.508 * s, -0.094),
                            (0.162 * s, 0.041),
                            (0.047 * s, 0.026),
                        ],
                        0.947,
                        0.099,
                        tire,
                    )
                elif mode in ("radial", "fan", "power"):
                    bias = 0.054 if j % 2 else -0.029
                    with at((s * 0.282, bias * 0.31 * s, 0.957)):
                        box(
                            O, (0.316, 0.142, 0.065), tire, 0, (0, s * 0.041, s * 0.164)
                        )
                else:
                    box(
                        (s * 0.294, 0, 0.96),
                        (0.243, 0.063, 0.049),
                        tire,
                        0,
                        (0, 0, s * 0.412),
                    )
            if mode in ("fan", "radial", "power"):
                box(
                    (0, 0.029, 0.961),
                    (0.204, 0.177, 0.06),
                    "R30303a",
                    0,
                    (0, 0, -0.162),
                )
    if mode in ("race", "alloy"):
        for t in sides:
            ring((t * 0.219, 0, 0), 0.983, 0.009, "R171921", X, 32, 5)


def outer_rim(seat, c, lugs, spoke=False, flange=steel):
    rad = seat
    lathe(
        O,
        [
            (rad - 0.059, -0.365),
            (rad + 0.022, -0.437),
            (rad + 0.031, -0.409),
            (rad - 0.007, -0.261),
            (rad + 0.011, 0.292),
            (rad + 0.052, 0.416),
            (rad + 0.049, 0.491),
            (rad + 0.026, 0.512),
            (rad - 0.026, 0.469),
            (rad - 0.066, 0.291),
        ],
        c,
        28,
        X,
        False,
        True,
    )
    ring((0.49, 0, 0), rad + 0.016, 0.021, flange, X, 28, 6)
    if spoke:
        # Open rim, shallow brake disc behind the spokes.
        cyl((-0.081, 0, 0), rad * 0.733, 0.071, gun, X, 0.012, 20)
        cyl((-0.009, 0, 0), rad * 0.641, 0.062, steel, X, 0, 18)
        for i in orbit(lugs * 2):
            cyl((0.03, 0, rad * 0.528), 0.026, 0.013, iron, X, 0, 6)
        cyl((0.11, 0, 0), rad * 0.312, 0.63, c, X, 0.028, 16)
        for j in orbit(lugs):
            with at((0, 0, rad * 0.167)):
                beam(
                    (0.402, 0, 0), (0.354, -0.048, rad * 0.748), (0.093, 0.126), c, 0.02
                )
                if lugs < 7:
                    beam(
                        (0.384, -0.004, rad * 0.262),
                        (0.382, 0.123, rad * 0.772),
                        (0.067, 0.083),
                        c,
                        0.013,
                    )
        cyl((0.439, 0, 0), rad * 0.336, 0.151, c, X, 0.023, 14)
    else:
        lathe(
            O,
            [
                (rad - 0.012, -0.262),
                (rad - 0.016, 0.214),
                (rad - 0.068, 0.305),
                (rad - 0.129, 0.284),
                (rad - 0.17, 0.407),
                (0.158, 0.448),
                (0.108, 0.469),
            ],
            c,
            26,
            X,
        )
        for j in orbit(lugs, 0.5):
            ell((0.336, 0, rad - 0.125), (0.031, 0.063, 0.042), ink, n=8, m=4)
    cyl((0.471, 0, 0), 0.182, 0.159, c, X, 0.023, 16)
    for j in orbit(lugs):
        cyl((0.509, 0, 0.141), 0.037, 0.13, iron, X, 0, 6)
        cyl((0.58, 0, 0.141), 0.025, 0.056, flange, X, 0, 6)
    cyl((0.54, 0, 0), 0.096, 0.131, flange, X, 0.019, n=12)
    cyl((-0.291, 0, 0), 0.141, 0.292, gun, X, 0.009, n=14)
    cyl((-0.397, 0, 0), 0.169, 0.088, gun, X, 0.011, n=14)
    edit("Extended the axle sleeve from the retaining collar into the wheel center")
    cyl((-0.445, 0, 0), 0.079, 0.018, ink, X, 0, n=12)


def sand_scoops(i):
    if i == 4:
        for j in orbit(14):
            for t in sides:
                pts = [
                    (t * 0.018, 0.088),
                    (t * 0.104, 0.134),
                    (t * 0.492, -0.128),
                    (t * 0.526, -0.263),
                    (t * 0.421, -0.241),
                    (t * 0.052, 0.004),
                ]
                poly(pts, 0.938, 0.114, tire)
        cyl((0.617, 0, 0), 0.094, 0.259, brass, X, 0.018, n=10)
        stick((0.683, 0, -0.149), (0.683, 0, 0.15), 0.013, steel, n=7)
        ring((0.681, 0, 0.174), 0.028, 0.011, gun, X, 9, 5)
    if i == 6:
        # Alternating curved shovel blades on a balloon section.
        for j in orbit(12):
            strips = []
            for t in range(-5, 6):
                x = t * 0.091
                z = 0.986 - 0.066 * (t / 5) ** 4
                y = 0.168 * (t / 5) ** 2
                strips.append(
                    [
                        (x, y - 0.087, z - 0.123),
                        (x, y - 0.047, z),
                        (x, y + 0.024, z + 0.003),
                        (x, y + 0.071, z - 0.127),
                    ]
                )
            skin(strips, tire)
        for j in orbit(6):
            ell((0.461, 0, 0.277), (0.059, 0.059, 0.04), gun, n=8, m=4)


def wheel_face(i):
    # Every local tire lives in (section width, radius, radius) coordinates.
    if i == 0:
        carcass(0.531)
        stamp_tread("radial")
        outer_rim(0.531, "e4c695", 6, False, chrome)
        lathe(
            O,
            [
                (0.199, 0.37),
                (0.216, 0.452),
                (0.176, 0.591),
                (0.091, 0.64),
                (0.043, 0.647),
            ],
            steel,
            18,
            X,
        )
        cyl((0.656, 0, 0), 0.069, 0.041, navy, X, 0, 10)
        edit(
            "Dished stamped steel center, separate beauty ring, paired drainage channels and staggered shoulder tread for the starter truck"
        )
    elif i == 1:
        carcass(0.519, 0.967, whitewall=True)
        stamp_tread("liner")
        outer_rim(0.519, cherry, 5, False, chrome)
        lathe(
            O,
            [
                (0.351, 0.347),
                (0.377, 0.491),
                (0.348, 0.578),
                (0.262, 0.653),
                (0.151, 0.706),
                (0.083, 0.716),
            ],
            chrome,
            24,
            X,
        )
        ring((0.649, 0, 0), 0.266, 0.011, steel, X, 24, 5)
        cyl((0.722, 0, 0), 0.101, 0.042, red, X, 0.021, 16)
        for j in orbit(3):
            ell((0.753, 0, 0.047), (0.017, 0.013, 0.039), gold, (0.29, 0, 0), n=8, m=4)
        edit(
            "Two-step white sidewall, spun moon cap, lipstick rim and three wheat grains on the bakery button"
        )
    elif i == 2:
        carcass(0.492, 0.884)
        outer_rim(0.492, gun, 6)
        # Steel D-links cross the rolling surface. Five elastic arms tension the side chain.
        ring((0.571, 0, 0), 0.672, 0.026, gun, X, 24, 6)
        ring((-0.539, 0, 0), 0.684, 0.024, gun, X, 24, 6)
        for j in orbit(12):
            tube(
                [
                    (-0.545, 0, 0.682),
                    (-0.534, 0.011, 0.836),
                    (-0.371, 0, 0.934),
                    (-0.128, -0.062, 0.934),
                    (0.152, 0.054, 0.934),
                    (0.364, 0.009, 0.934),
                    (0.548, 0.005, 0.84),
                    (0.564, 0, 0.662),
                ],
                0.031,
                steel,
                n=6,
            )
            for k in range(5):
                with at(
                    (0.194 * (k - 2), 0.042 * (-1) ** k, 0.945),
                    (0, 0, 0.189 * (-1) ** k),
                    (0.991, 0.532, 1),
                ):
                    ring(O, 0.076, 0.019, chrome, Z, 8, 4)
            ring((0.586, 0, 0.659), 0.047, 0.021, iron, X, 10, 5)
        for j in orbit(6):
            stick((0.681, -0.019, 0.152), (0.58, 0.017, 0.679), 0.033, cherry, n=7)
            ell((0.633, 0, 0.367), (0.036, 0.049, 0.109), orange, n=8, m=4)
        ring((0.681, 0, 0), 0.164, 0.036, orange, X, 16, 6)
        edit(
            "Linked the snow chains over the crown to inner and outer hoops. Six red tension straps now meet a separate retaining ring"
        )
    elif i == 3:
        carcass(0.619, 0.976, True)
        stamp_tread("alloy")
        outer_rim(0.619, "dfaa49", 5, True, chrome)
        for j in orbit(21):
            for s in sides:
                box(
                    (s * 0.271, 0, 0.971),
                    (0.339, 0.071, 0.036),
                    tire,
                    0,
                    (0, 0, s * 0.209),
                )
        edit(
            "Open five-way split spokes, drilled rotor and separate fixed caliper so the brake stays still as the rim turns"
        )
    elif i in (4, 6):
        carcass(0.452 if i == 4 else 0.369, 0.893 if i == 4 else 0.874, i == 6)
        outer_rim(
            0.452 if i == 4 else 0.369,
            ivory if i == 4 else orange,
            8 if i == 4 else 6,
            False,
            brass,
        )
        sand_scoops(i)
        edit(
            "Deep V-shaped field lugs, lock pin and agricultural hub"
            if i == 4
            else "Low-pressure balloon casing and curved transverse paddles that roll over the outer shoulder"
        )
    elif i == 5:
        carcass(0.623, 0.955)
        stamp_tread("power")
        outer_rim(0.623, "366276", 8, False, aqua)
        lathe(
            O,
            [
                (0.51, 0.281),
                (0.521, 0.511),
                (0.468, 0.634),
                (0.433, 0.641),
                (0.343, 0.656),
                (0.342, 0.589),
            ],
            teal,
            24,
            X,
        )
        for j in orbit(12):
            with at((0.668, 0, 0.292), (0.395, 0, 0)):
                box(O, (0.112, 0.038, 0.245), mint, 0.013)
        cyl((0.698, 0, 0), 0.18, 0.151, iron, X, 0.017)
        cyl((0.778, 0, 0), 0.134, 0.046, ivory, X, n=14)
        with at((0.804, 0, 0), SIDE):
            poly(
                [
                    (-0.072, -0.107),
                    (0.079, 0.02),
                    (0.022, 0.02),
                    (0.081, 0.104),
                    (-0.078, -0.021),
                    (-0.024, -0.021),
                ],
                0,
                0.015,
                teal,
            )
        edit(
            "Recessed the angled cooling fins into a sealed hub motor with an insulating band and a lightning mark"
        )
    elif i == 7:
        carcass(0.631, 0.984, True)
        stamp_tread("race")
        outer_rim(0.631, "403d62", 7, True, chrome)
        for j in orbit(3):
            beam((0.649, 0, 0), (0.682, 0.079, 0.333), (0.072, 0.119), brass, 0.025)
        cyl((0.646, 0, 0), 0.15, 0.177, brass, X, 0.025, 6)
        ring((0.506, 0, 0), 0.778, 0.022, gold, X, 28, 5)
        for j in range(4):
            with at((0.514, -0.157 + j * 0.091, 0.844), (0.297, 0, 0)):
                box(O, (0.014, 0.051, 0.091), ivory, 0.004)
        edit(
            "Squared slick shoulders, twin wear grooves, gold tire chalk, three-ear center lock and open seven-spoke wheel"
        )
    elif i == 8:
        for t in sides:
            with at((0.543 * t, 0, 0), scale=(t, 1, 1)):
                carcass(0.542)
                stamp_tread("liner")
                outer_rim(0.542, steel, 10, False, gun)
        cyl(O, 0.251, 1.662, iron, X, n=18)
        for j in orbit(6):
            box((0, 0, 0.321), (0.772, 0.087, 0.172), gun, 0.022)
        edit(
            "Centered the shared axle between the twins and turned both hub faces out. Spaced the casings with a ribbed hub sleeve"
        )
    elif i == 9:
        carcass(0.472, 0.823)
        outer_rim(0.472, "623e33", 6, False, copper)
        for j in orbit(16):
            box(
                (0, 0, 0.849), (0.919, 0.114, 0.105), tire, 0, (0, 0, (-1) ** j * 0.086)
            )
            for s in sides:
                x = s * (0.177 + j % 2 * 0.119)
                cyl((x, 0, 0.9), 0.087, 0.071, iron, Z, 0.009, 8)
                cyl((x, 0, 0.959), 0.053, 0.077, chrome, Z, 0.006, 8, 0.017)
        lathe(
            O,
            [
                (0.416, 0.414),
                (0.422, 0.573),
                (0.334, 0.655),
                (0.224, 0.693),
                (0.146, 0.664),
            ],
            gun,
            18,
            X,
        )
        for j in orbit(6):
            bolt((0.648, 0, 0.329), 0.037, X, copper)
        edit(
            "Staggered two rows of carbide points in steel sockets and tapered the timber guard around a copper-bolted cap"
        )
    else:
        specialist_face(i)


def wheel_shop(i):
    r, w = SIZES[i]
    socket("Axle")
    if i == 19:
        conversion()
        return
    if i == 11:
        swivel(r, w)
        return
    with part("Spin"), at(scale=(w, r, r)):
        wheel_face(i)
    motion("Spin", "x")
    if i == 3:
        with at(scale=(w, r, r)):
            box((-0.246, 0.293, 0), (0.149, 0.206, 0.427), cherry, 0.049, k=2)
            box((-0.076, 0.481, 0), (0.401, 0.039, 0.226), red, 0.016)
            box((0.119, 0.431, 0), (0.117, 0.086, 0.287), red, 0.025)
            box((-0.238, 0.422, 0), (0.083, 0.135, 0.261), red, 0.031)
        note(clearance=["Spin"])
        socket("Brake", (-0.241 * w, 0.376 * r, 0))
    spin = hull("Spin")
    roll = max(hypot(p.y, p.z) for p in spin.v)
    width = max(p.x for p in spin.v) - min(p.x for p in spin.v)
    note(
        radius_m=round(roll, 6),
        section_m=w,
        width_m=round(width, 6),
        ground=-roll,
        axis="x",
        facing="+X",
    )
    focus(
        "Axle",
        "Mount at the vehicle axle. Outer face is +X. Rotate 180 degrees about Y for the opposite side.",
    )


def swivel(r, w):
    # Yoke and pedal yaw as one unit. The rubber donut rolls between the cheeks.
    p = (0, 0.086, 0.324)
    socket("Swivel", p)
    box((0, 0.086, 0.327), (0.248, 0.246, 0.025), gun, 0.011)
    for x in row(2, 0.191):
        for y in row(2, 0.187):
            bolt((x, 0.086 + y, 0.344), 0.016, Z, chrome)
    cyl((0, 0.086, 0.308), 0.101, 0.02, steel)
    with part("Caster", p):
        cyl((0, 0.086, 0.26), 0.094, 0.071, gun)
        ring((0, 0.086, 0.284), 0.093, 0.009, steel, Z, 16, 6)
        box((0, 0.076, 0.217), (0.21, 0.158, 0.051), steel, 0.023)
        for t in sides:
            with at((0.101 * t, 0, 0), SIDE):
                poly(
                    [
                        (-0.062, -0.012),
                        (-0.053, 0.051),
                        (0.023, 0.229),
                        (0.141, 0.233),
                        (0.112, 0.131),
                        (0.053, -0.026),
                        (0.009, -0.057),
                    ],
                    0,
                    0.023,
                    steel,
                )
            cyl((0.107 * t, 0, 0), 0.047, 0.039, iron, X, n=10)
            bolt((0.126 * t, 0, 0), 0.027, X)
            stick(
                (0.097 * t, 0.093, 0.154), (0.083 * t, 0.204, 0.126), 0.012, brass, n=8
            )
        box((0, 0.215, 0.122), (0.179, 0.09, 0.023), orange, 0.011, (0.126, 0, 0))
        for y in row(3, 0.022):
            box((0, 0.215 + y, 0.134), (0.141, 0.009, 0.008), ink, 0.003)
        with part("Spin"):
            lathe(
                O,
                [
                    (0.094, -0.05),
                    (0.147, -0.062),
                    (0.176, -0.051),
                    (0.181, -0.028),
                    (0.181, 0.03),
                    (0.173, 0.053),
                    (0.158, 0.062),
                    (0.108, 0.056),
                    (0.09, 0.044),
                ],
                rubber,
                24,
                X,
                False,
                True,
            )
            cyl(O, 0.107, 0.139, cherry, X, 0.015, 20)
            cyl(O, 0.058, 0.155, chrome, X, n=12)
            for j in orbit(6):
                box((0, 0, 0.084), (0.145, 0.019, 0.042), red, 0.008)
    motion("Spin", "x")
    motion("Caster", "y")
    note(radius_m=r, section_m=w, ground=-r, axis="x", clearance=["Caster"])
    edit(
        "Offset the swivel behind the axle. Bolted mounting plate, parking pedal, fork-shaped yoke and rolling core now turn on separate axes"
    )


def conversion():
    # Continuous track retrofit, with the bracket carried by the original hub.
    c = "466880"
    r = 0.374
    for key, s in (("Front", -1), ("Rear", 1)):
        y = 0.537 * s
        with part(key + "_Sprocket", (0, y, 0)), at((0, y, 0)):
            cyl(O, 0.318, 0.365, tire, X, n=20)
            cyl(O, 0.251, 0.422, c, X, n=20)
            for i in orbit(12):
                box((0, 0, 0.306), (0.347, 0.072, 0.059), gun, 0.012)
                for t in sides:
                    cyl((t * 0.214, 0, 0.192), 0.035, 0.019, ink, X, 0, n=8)
        motion(key + "_Sprocket", "x")
    for s in sides:
        with at(scale=(s, 1, 1)):
            with at(rot=SIDE):
                poly(
                    [
                        (-0.615, 0.086),
                        (-0.162, 0.201),
                        (0.162, 0.19),
                        (0.633, 0.076),
                        (0.602, -0.073),
                        (0.118, -0.153),
                        (-0.117, -0.122),
                        (-0.61, -0.077),
                    ],
                    0.246,
                    0.051,
                    "294860",
                )
            for u in sides:
                cyl((0.294, 0.533 * u, 0), 0.094, 0.091, steel, X, n=10)
                bolt((0.343, 0.533 * u, 0), 0.047, X, gun)
                stick(
                    (0.289, 0.143 * u, 0.072),
                    (0.306, 0.477 * u, 0.041),
                    0.025,
                    chrome,
                    n=8,
                )
            cyl((0.282, 0, 0), 0.151, 0.083, gun, X, n=16)
            cyl((0.349, 0, 0), 0.079, 0.112, gold, X, n=6)
        for z in (-0.176, 0.187):
            cyl((0, z, -0.164), 0.162, 0.391, rubber, X, n=16)
            cyl((0, z, -0.164), 0.106, 0.445, steel, X, n=12)
            bolt((0.233 * s, z, -0.164), 0.043, X, iron)
    # Capped rubber belt and bolt-on serrated shoes.
    belt = []
    for j in range(10):
        a = T * j / 20
        belt.append((0.537 + 0.369 * sin(a), 0.369 * cos(a), -a))
    for j in range(9):
        belt.append((0.537 - 0.1193 * j, -0.369, -P))
    for j in range(10):
        a = P + T * j / 20
        belt.append((-0.537 + 0.369 * sin(a), 0.369 * cos(a), -a))
    for j in range(9):
        belt.append((-0.537 + 0.1193 * j, 0.369, 0))
    for y, z, a in belt:
        with at((0, y, z), (a, 0, 0)):
            box(O, (0.469, 0.118, 0.067), tire, 0.012)
            box((0, 0, 0.043), (0.506, 0.067, 0.039), iron, 0.007)
            for t in sides:
                box(
                    (t * 0.141, 0, 0.064),
                    (0.206, 0.031, 0.019),
                    gun,
                    0,
                    (0, 0, 0.154 * t),
                )
    note(radius_m=0.442, section_m=0.506, axis="x", drive="track", ground=-0.4425)
    edit(
        "Redesigned the rail as a rocking bogie with separate front and rear sprockets, a central drive adapter, lower rollers and chevron grouser shoes"
    )


def specialist_face(i):
    if i == 10:
        # Bronze bands hold six steam-bent felloes under a thin iron tire.
        lathe(
            O,
            [
                (0.937, -0.291),
                (0.992, -0.331),
                (1, -0.268),
                (1, 0.25),
                (0.985, 0.347),
                (0.932, 0.327),
            ],
            iron,
            36,
            X,
            False,
            True,
        )
        for j in orbit(6):
            arc(
                O,
                0.884,
                0.09,
                board(oak if j % 2 else wood),
                0.009,
                P / 3 - 0.009,
                X,
                8,
                8,
            )
            with at(rot=(P * 0.5, 0, 0)):
                box((0, 0, 0.905), (0.288, 0.058, 0.139), brass, 0.012)
        for j in orbit(12):
            stick((0, 0, 0.114), (0, 0, 0.875), 0.057, board(honey), 0.029, n=8)
            cyl((0, 0, 0.224), 0.062, 0.084, brass, n=8)
        cyl(O, 0.176, 1.541, board(bark), X, 0.032, 14)
        for t in sides:
            cyl((t * 0.557, 0, 0), 0.186, 0.126, brass, X, n=16)
            cyl((t * 0.735, 0, 0), 0.109, 0.224, gun, X, n=10)
            bolt((t * 0.856, 0, 0), 0.071, X, copper)
        edit(
            "Six curved felloes, alternating timber grain and ferrules at the spoke roots. Bound the nave with bronze bands beneath the iron tire"
        )
    if i == 12:
        # Single-sided flange for a mine tub.
        lathe(
            O,
            [
                (0.21, -0.369),
                (0.848, -0.447),
                (1.103, -0.487),
                (1.13, -0.38),
                (1.107, -0.303),
                (1.014, -0.227),
                (0.988, 0.368),
                (0.943, 0.448),
                (0.832, 0.416),
                (0.764, 0.151),
                (0.691, 0.043),
                (0.392, 0.052),
                (0.29, 0.181),
                (0.22, 0.189),
            ],
            steel,
            28,
            X,
        )
        cyl((-0.017, 0, 0), 0.732, 0.109, iron, X, 0.04, n=20)
        for j in orbit(7):
            beam((0.321, 0, 0.197), (0.135, 0, 0.753), (0.117, 0.064), gun, 0.019)
            ell((0.051, 0.224, 0.487), (0.044, 0.091, 0.113), ink, n=9, m=4)
        cyl((0.29, 0, 0), 0.221, 0.483, gun, X, 0.03, 16)
        cyl((0.542, 0, 0), 0.118, 0.083, brass, X, 0.014, 8)
        ring((0.396, 0, 0), 0.917, 0.017, chrome, X, 24, 5)
        # The outboard cap hides the axle end. On the truck side the raised
        # boss needs a true socket to meet the end of the running axle.
        lathe(
            O,
            [
                (0.105, -0.37),
                (0.105, -0.714),
                (0.136, -0.745),
                (0.201, -0.745),
                (0.232, -0.677),
                (0.244, -0.448),
                (0.357, -0.349),
            ],
            gun,
            18,
            X,
            False,
            True,
        )
        ring((-0.735, 0, 0), 0.154, 0.014, chrome, X, 18, 6)
        cyl((-0.409, 0, 0), 0.112, 0.049, ink, X, n=16)
        for j in orbit(7):
            beam((-0.419, 0, 0.786), (-0.441, 0, 0.219), (0.056, 0.052), gun, 0.011)
        note(contact_m=0.343)
        edit(
            "Tapered rail-running surface and deep inboard flange. Recessed the web and added seven cast ribs, a stepped bearing retainer and an inboard axle socket"
        )
    if i == 13:
        carcass(0.554, 0.903)
        stamp_tread("armour")
        outer_rim(0.554, "2b4159", 6, True, steel)
        ring((0.493, 0, 0), 0.603, 0.048, gun, X, 24, 6)
        for j in orbit(12):
            with at((0.535, 0, 0.669)):
                poly(
                    [
                        (-0.047, -0.132),
                        (0.118, -0.102),
                        (0.14, 0.049),
                        (0.113, 0.14),
                        (-0.044, 0.137),
                    ],
                    0,
                    0.215,
                    "4e6573",
                )
                bolt((0.142, 0, 0.056), 0.031, X, chrome)
        edit(
            "Recessed the open wheel behind a ring of twelve stepped, removable run-flat shoes with visible retaining screws"
        )
    if i == 14:
        carcass(0.481, 0.811)
        outer_rim(0.481, orange, 8, True, brass)
        for j in orbit(8):
            with at(rot=(0.237, 0, 0)):
                sheety = [
                    (-0.112, 0.758),
                    (-0.077, 0.878),
                    (0.047, 0.99),
                    (0.096, 0.979),
                    (-0.018, 0.856),
                    (-0.047, 0.756),
                ]
                with at(rot=SIDE):
                    poly(sheety, 0, 0.972, teal)
                for s in sides:
                    with at(rot=SIDE):
                        poly(
                            [
                                (-0.121, 0.717),
                                (-0.161, 0.928),
                                (0.019, 0.983),
                                (-0.029, 0.856),
                            ],
                            s * 0.444,
                            0.073,
                            sky,
                        )
                    bolt((s * 0.499, -0.121, 0.807), 0.032, X, steel)
        edit(
            "Changed flat bars to eight cupped water scoops with return cheeks, a bronze center and open drainage around the axle"
        )
    if i == 15:
        carcass(0.641, 0.954)
        stamp_tread("fan")
        outer_rim(0.641, coral, 10, True, chrome)
        lathe(
            O,
            [
                (0.433, 0.385),
                (0.547, 0.443),
                (0.552, 0.677),
                (0.481, 0.716),
                (0.461, 0.563),
            ],
            iron,
            26,
            X,
            False,
            True,
        )
        for j in orbit(13):
            with at((0.726, 0, 0.284), (0.367, 0, 0)):
                ell(O, (0.067, 0.039, 0.218), steel, (0, 0.121, 0), n=8, m=5)
        cyl((0.737, 0, 0), 0.186, 0.168, coral, X, 0.043, n=16)
        cyl((0.829, 0, 0), 0.118, 0.062, gun, X, n=6)
        edit(
            "Added a shrouded centrifugal impeller, swept cross-drilled alloy center and offset outer rain grooves"
        )
    if i == 16:
        carcass(0.484, 0.899)
        stamp_tread("lock")
        outer_rim(0.484, "c2ad96", 5, True, gun)
        lathe(
            O,
            [
                (0.461, 0.41),
                (0.597, 0.483),
                (0.61, 0.568),
                (0.579, 0.617),
                (0.416, 0.617),
                (0.413, 0.504),
            ],
            "be3d32",
            26,
            X,
            False,
            True,
        )
        for j in orbit(16):
            cyl((0.632, 0, 0.518), 0.027, 0.094, steel, X, 0, n=6)
        for j in orbit(8, 0.5):
            box(
                (0.472, 0, 0.746),
                (0.129, 0.114, 0.214),
                tire,
                0.024,
                (0, -0.052, 0.224),
            )
        edit(
            "Exposed the split five-spoke casting inside an offset red beadlock ring and tucked alternating mud bars over the shoulder"
        )
    if i == 17:
        lathe(
            O,
            [
                (0.353, -0.39),
                (0.466, -0.489),
                (0.817, -0.463),
                (0.926, -0.322),
                (0.924, 0.327),
                (0.814, 0.46),
                (0.451, 0.491),
                (0.361, 0.403),
            ],
            "R3e4855",
            26,
            X,
            False,
            True,
        )
        outer_rim(0.403, ice, 8, False, gun)
        for j in orbit(16):
            for s in sides:
                with at((0.221 * s, 0, 0.949), rot=(0, 0, (-1) ** j * 0.275)):
                    box(O, (0.438, 0.093, 0.087), steel, 0.014)
                    box((0, 0, 0.04), (0.367, 0.061, 0.033), gun, 0.011)
            if j % 2 == 0:
                with at((0.432, 0, 0.631), (0.54, 0, 0)):
                    box(O, (0.077, 0.083, 0.283), sky, 0.024)
        edit(
            "Wide snow drum with staggered split ice knives, narrow wear tips and a reinforcing web between the two shoulders"
        )
    if i == 18:
        # Spring-wire wheel with two diagonal weaves instead of a solid tire.
        for x in row(7, 0.137):
            ring((x, 0, 0), 0.977 - 0.417 * x * x, 0.019, steel, X, 26, 5)
        for j in orbit(16):
            for s in sides:
                coords = []
                for k in range(-5, 6):
                    x = 0.085 * k
                    ang = 0.635 * x * s
                    r = 0.977 - 0.417 * x * x
                    coords.append((x, r * sin(ang), r * cos(ang)))
                tube(coords, 0.016, chrome, n=5)
            for s in sides:
                stick(
                    (0.231 * s, -0.156, 0.308), (0.415 * s, 0, 0.917), 0.021, gun, n=6
                )
        for s in sides:
            ring((s * 0.419, 0, 0), 0.901, 0.033, brass, X, 24, 6)
            cyl((s * 0.262, 0, 0), 0.359, 0.134, ivory, X, n=20)
            cyl((s * 0.349, 0, 0), 0.291, 0.066, gun, X, n=20)
            cyl((s * 0.404, 0, 0), 0.154, 0.123, orange, X, n=8)
        cyl(O, 0.117, 0.836, iron, X, n=14)
        edit(
            "Wove opposite helical wire paths over seven spring hoops. Radial spokes now connect to two braced end plates, with no solid tire core"
        )


def eye_bush(p, r, ax=Y, c=steel):
    """Pressed eye with bonded elastomer insert and a clear through bore."""
    with at(p, axes(ax), r):
        lathe(
            O,
            [
                (0.59, -0.593),
                (0.867, -0.591),
                (0.995, -0.433),
                (1, 0.443),
                (0.91, 0.583),
                (0.6, 0.591),
            ],
            c,
            14,
            Z,
            False,
            True,
        )
        lathe(
            O,
            [(0.356, -0.617), (0.668, -0.642), (0.69, 0.634), (0.343, 0.616)],
            rubber,
            14,
            Z,
            False,
            True,
        )
        lathe(
            O,
            [(0.281, -0.777), (0.426, -0.777), (0.43, 0.777), (0.281, 0.777)],
            chrome,
            14,
            Z,
            False,
            True,
        )


def collars(z, r, c, n=8):
    cyl((0, 0, z), r, 0.234 * r, c, b=0.054 * r)
    for k in range(n):
        with at(rot=(0, 0, k * T / n)):
            box((r * 0.969, 0, z), (0.119 * r, 0.157 * r, 0.194 * r), gun, 0.031 * r)


def damper_unit(i):
    h, w, turns, c, can, drop, stretch = {
        0: (0.56, 0.067, 5, cherry, iron, 0.067, 0.045),
        1: (0.782, 0.113, 6, gold, gun, 0.136, 0.051),
        2: (0.68, 0.081, 6, "3685ac", gun, 0.129, 0.071),
        3: (0.71, 0.078, 6, orange, "492f28", 0.14, 0.061),
        7: (0.846, 0.093, 0, blue, "2c6a9e", 0.172, 0.137),
        10: (1.087, 0.091, 9, red, "26354a", 0.218, 0.084),
        11: (0.902, 0.103, 0, lilac, "61547c", 0.178, 0.07),
    }[i]
    rods = (-0.117, 0.117) if i == 3 else (0,)
    lower = h * 0.218
    high = h * 0.791
    socket("Link")
    tethers = []
    for j, x in enumerate(rods):
        with at((x, 0, 0)):
            if i != 3:
                eye_bush(O, w * 0.791)
            # Bored barrel, with the rod travelling inside its annulus.
            radius = w * (0.652 if turns else 1.104)
            bore = 0.358 * w if turns else 0.586 * w
            lathe(
                O,
                [
                    (bore, 0.141 * h),
                    (0.708 * radius, 0.076 * h),
                    (0.979 * radius, 0.116 * h),
                    (radius, 0.504 * h),
                    (0.883 * radius, 0.549 * h),
                    (bore, 0.549 * h),
                ],
                can,
                18,
                Z,
                False,
                True,
            )
            cyl((0, 0, 0.117 * h), 0.736 * radius, 0.107 * h, can)
            for z in (0.157 * h, 0.494 * h):
                lathe(
                    (0, 0, z),
                    [
                        (bore, -0.014),
                        (radius * 1.068, -0.012),
                        (radius * 1.106, 0.013),
                        (bore, 0.014),
                    ],
                    steel,
                    16,
                    Z,
                    False,
                    True,
                )
            if turns:
                # Slotted preload and lock rings, visible near the lower seat.
                collars(0.173 * h, w * 1.098, brass if i != 2 else sky)
                cyl((0, 0, lower - 0.007), w * 1.235, 0.028, gun)
                cyl((0, 0, lower + 0.003), w * 1.184, 0.013, tire)
                with part("Spring" + str(j), (0, 0, lower)):
                    # Close the end turns so both sit squarely on their pads.
                    k = turns * 16
                    wire = 0.164 * w if i != 1 else 0.18 * w
                    path = []
                    for u in range(k + 1):
                        t = u / k
                        a = t * turns * T + 0.671
                        f = t - 0.045 * sin(2 * P * t)
                        height = lower + 0.006 + (high - lower - 0.013) * f
                        path.append((w * cos(a), w * sin(a), height))
                    tube(path, wire, c, n=7)
                tethers.append(
                    dict(
                        part="Spring" + str(j), end="Seat" + str(j), length=high - lower
                    )
                )
            if i == 1:
                collars(0.128 * h, w * 0.991, steel, 12)
            if not turns:
                for z in (0.157 * h, 0.448 * h):
                    stick((0, -0.094, z), (0, -0.165, z), 0.025, brass, n=6)
                    eye_bush((0, -0.167, z), 0.042, X, brass)
                    socket("Port_" + ("Low" if z < h * 0.3 else "High"), (0, -0.165, z))
                if i == 7:
                    box((0.086, -0.036, 0.288), (0.057, 0.128, 0.189), blue)
                    for z in row(4, 0.037):
                        box(
                            (0.119, -0.041, z + 0.291),
                            (0.023, 0.099, 0.013),
                            steel,
                            0.003,
                        )
                    tube(
                        [
                            (-0.054, -0.118, 0.134),
                            (-0.146, -0.107, 0.154),
                            (-0.161, -0.046, 0.247),
                            (-0.157, -0.077, 0.371),
                            (-0.052, -0.126, 0.38),
                        ],
                        0.017,
                        copper,
                        n=7,
                    )
                else:
                    box((-0.132, -0.028, 0.263), (0.118, 0.217, 0.253), gun, 0.036)
                    box((-0.133, -0.147, 0.274), (0.098, 0.048, 0.167), ink, 0.021)
                    for j in range(3):
                        disk(
                            (-0.134, -0.177, 0.228 + 0.041 * j),
                            0.014,
                            0.015,
                            "L89d38c" if j != 2 else gold,
                            n=8,
                        )
    # Top cap carries the stroke and the hook for each deforming spring.
    with part("Stroke", (0, 0, h)):
        socket("Chassis", (0, 0, h))
        for j, x in enumerate(rods):
            with at((x, 0, 0)):
                if i != 3:
                    eye_bush((0, 0, h), 0.79 * w, Y, steel if i != 1 else "566674")
                start = (0.24 if turns else 0.192) * h + drop
                end = h * 0.917
                cyl(
                    (0, 0, (start + end) * 0.5),
                    0.317 * w if turns else 0.533 * w,
                    end - start,
                    chrome,
                    n=14,
                )
                cyl((0, 0, h * 0.871), 0.635 * w, h * 0.122, can, n=14)
                if turns:
                    socket("Seat" + str(j), (0, 0, high))
                    cyl((0, 0, high + 0.013), 1.226 * w, 0.037, gun, n=16)
                    ring(
                        (0, 0, high + 0.029),
                        w * 1.02,
                        w * 0.103,
                        ivory if i == 2 else steel,
                        Z,
                        16,
                        6,
                    )
                    if i == 0:
                        for z in row(4, 0.021):
                            cyl((0, 0, h * 0.756 + z), 0.608 * w, 0.018, tire, n=14)
                    if i == 1:
                        collars(h * 0.851, w * 1.113, brass)
                else:
                    cyl((0, 0, h * 0.839), w * 0.876, 0.046, brass, n=8)
        if i == 3:
            fork_bridge(h)
    motion("Stroke", "y", [-drop, stretch], "slide")
    if i == 3:
        fork_bridge(0)
    if i in (2, 11):
        # Reservoir clamps stay on the fixed body throughout travel.
        x = 0.204 if i == 2 else 0.212
        z = 0.309 if i == 2 else 0.394
        with at((x, 0, z)):
            cyl(O, 0.065, 0.384, "264364" if i == 2 else brass, b=0.016, n=16)
            for s in sides:
                cyl((0, 0, s * 0.129), 0.07, 0.043, steel, b=0.009)
                box((-0.061, 0, s * 0.129), (0.069, 0.057, 0.035), gun)
            cyl((0, 0, 0.191), 0.061, 0.041, sky if i == 2 else iron, b=0.012)
            cyl((0, 0, 0.224), 0.032, 0.054, brass, n=6)
            disk((0, -0.064, 0.012), 0.043, 0.02, cream, n=12)
            stick((0, -0.081, 0.012), (0.019, -0.081, 0.031), 0.005, red, n=6)
        if i == 2:
            # Outside the compression and rotation envelope.
            beam((0.002, 0, 0.105), (x, 0, 0.157), 0.039, gun)
            tube(
                [
                    (x, 0, z + 0.198),
                    (x, -0.077, 0.652),
                    (0.178, -0.138, 0.692),
                    (0.087, -0.157, 0.653),
                    (0.078, -0.148, 0.432),
                    (0.104, -0.126, 0.111),
                    (0.025, -0.039, 0.092),
                ],
                0.016,
                rubber,
                n=8,
            )
        else:
            box((0.151, 0, 0.283), (0.146, 0.119, 0.073), steel, 0.021)
            curl(
                [
                    (x, 0, 0.599),
                    (x, -0.179, 0.681),
                    (-0.095, -0.202, 0.571),
                    (-0.143, -0.055, 0.361),
                ],
                0.017,
                rubber,
            )
    if i == 10:
        # A narrow check strap remains coupled to the moving head.
        x = 0.158
        box((0.087, 0, 0.138), (0.179, 0.077, 0.068), iron)
        with reopen("Stroke"):
            box((0.087, 0, 0.932), (0.179, 0.077, 0.068), iron)
            socket("Limiter", (x, 0, 0.932))
        with part("Webbing", (x, 0, 0.138)):
            path = [
                (x + 0.059 * sin(i * P / 10), 0, 0.138 + 0.794 * i / 10)
                for i in range(11)
            ]
            for a, b in zip(path, path[1:]):
                beam(a, b, (0.021, 0.061), rubber, 0.004)
        tethers.append(dict(part="Webbing", end="Limiter", length=0.794))
    note(stroke_m=[-drop, stretch], eye_spacing_m=h, clearance=["Stroke"])
    if tethers:
        note(tethers=tethers)
    edit(
        {
            0: "Bored bronze-adjusted shock with dust gaiter, rubber eye inserts and a red coil that compresses with the cap",
            1: "Broad wire, double preload collars, slotted cap ring and reinforced eyelets sized for the loaded truck",
            2: "Plumbed a separate rally reservoir to a moving blue coilover with an external gauge and hose loop",
            3: "Two eye-bearing bridge plates carry a synchronized pair of copper-colored springs on sliding rods",
            7: "Blue hard-line cylinder with paired banjo ports, a hollow barrel and an independently sliding chromed rod",
            10: "Long-travel unit with a moving rebound strap, tall red spring and open metal eye bushings",
            11: "Articulated leveling actuator with service fittings, separate accumulator, flexible feed, and three status lamps",
        }[i]
    )


def fork_bridge(z):
    for x in (-0.132, 0.132):
        box((x, 0, z), (0.116, 0.12, 0.093), gun, 0.025)
        bolt((x, -0.066, z), 0.037, Y, brass)
    for s in sides:
        box((s * 0.101, 0, z), (0.119, 0.087, 0.065), iron)
    eye_bush((0, 0, z), 0.069)


def suspension_shop(i):
    if i in (0, 1, 2, 3, 7, 10, 11):
        return damper_unit(i)
    if i == 4:
        # Progressively shorter leaves share a single parabolic neutral surface.
        for j, d in enumerate((0.67, 0.59, 0.53, 0.441, 0.334, 0.226)):
            profile = []
            for u in range(23):
                x = d * (u / 11 - 1)
                profile.append((x, 0.433 * x * x - 0.029 * j))
            poly(
                profile + [(x, z - 0.024) for x, z in reversed(profile)],
                0,
                0.158,
                gun if j % 2 else "M425066",
                F,
            )
        for t, key in zip(sides, ("L", "R")):
            p = (0.694 * t, 0, 0.216)
            eye_bush(p, 0.074, Y, iron)
            socket("End_" + key, p)
            x = t * 0.422
            tube(
                [
                    (x, -0.102, -0.069),
                    (x, -0.102, 0.059),
                    (x, -0.085, 0.084),
                    (x, 0.085, 0.084),
                    (x, 0.102, 0.069),
                    (x, 0.102, -0.071),
                ],
                0.014,
                gun,
                n=8,
            )
            cyl((x, 0, -0.064), 0.014, 0.229, brass, Y, n=8)
            x = 0.112 * t
            tube(
                [
                    (x, -0.104, -0.26),
                    (x, -0.106, 0.018),
                    (x, -0.08, 0.058),
                    (x, 0.08, 0.058),
                    (x, 0.106, 0.018),
                    (x, 0.104, -0.26),
                ],
                0.016,
                brass,
            )
            for s in sides:
                cyl((x, 0.104 * s, -0.243), 0.027, 0.04, steel, n=6)
        box((0, 0, -0.196), (0.307, 0.264, 0.066), iron, 0.014)
        box((0, 0, 0.019), (0.304, 0.184, 0.04), iron, 0.009)
        bolt((0, 0, 0.042), 0.032, Z, steel)
        socket("Chassis", (-0.694, 0, 0.216))
        socket("Link", (0, 0, -0.229))
        edit(
            "Re-cut six continuous parabolic leaves. The outer eyes have open pin bores, rebound clamps bridge the leaf stack, and twin U bolts land on the saddle"
        )
    if i == 5:
        # Double-shear bell crank, with clevis sockets for the tie rod and damper.
        a = (-0.384, 0, 0.064)
        b = (0.136, 0, 0.667)
        d = (0.414, 0, 0.377)
        for t in sides:
            poly(
                [
                    (-0.424, 0.084),
                    (0.055, 0.696),
                    (0.133, 0.744),
                    (0.208, 0.67),
                    (0.452, 0.393),
                    (0.392, 0.328),
                    (0.103, 0.551),
                    (-0.312, 0.012),
                ],
                0.082 * t,
                0.049,
                green,
                F,
            )
            beam((-0.289, t * 0.111, 0.147), (0.085, t * 0.111, 0.599), 0.037, mint)
            poly(
                [(0.022, 0.618), (0.111, 0.733), (0.242, 0.624), (0.202, 0.539)],
                t * 0.125,
                0.025,
                gun,
                F,
            )
        for p, r in ((a, 0.069), (b, 0.087), (d, 0.057)):
            eye_bush(p, r, Y, brass)
            with at(p):
                cyl(O, 0.036, 0.317, iron, Y, n=8)
                for t in sides:
                    cyl((0, 0.129 * t, 0), r * 0.813, 0.031, brass, Y, n=14)
                    bolt((0, 0.157 * t, 0), r * 0.576, Y, steel)

        direction = V(d) - V(a)
        with at(a, aim(direction)):
            cyl((0, 0, 0.241), 0.061, 0.343, gun, n=12)
            cyl((0, 0, 0.61), 0.027, 0.432, chrome, n=12)
            tube(
                [
                    (
                        0.091 * cos(i * T / 14),
                        0.091 * sin(i * T / 14),
                        0.149 + 0.531 * i / 98,
                    )
                    for i in range(99)
                ],
                0.017,
                orange,
            )
            for z in (0.129, 0.684):
                collars(z, 0.116, iron)
        socket("Chassis", b)
        socket("Link", a)
        socket("Rocker", d)
        edit(
            "Replaced the solid triangle with paired rocker plates, brass-lined pivots and a captive inboard damper on its actual link axis"
        )
    if i == 6:
        # Telescoping bead plates linked by a single convoluted rubber wall.
        cyl((0, 0, 0.036), 0.193, 0.063, iron)
        socket("Link", (0, 0, 0.0045))
        with part("Bellows", (0, 0, 0.052)):
            lathe(
                O,
                [
                    (0.123, 0.052),
                    (0.153, 0.056),
                    (0.162, 0.074),
                    (0.198, 0.086),
                    (0.222, 0.116),
                    (0.22, 0.154),
                    (0.203, 0.181),
                    (0.169, 0.191),
                    (0.153, 0.204),
                    (0.165, 0.215),
                    (0.212, 0.24),
                    (0.224, 0.27),
                    (0.209, 0.301),
                    (0.167, 0.316),
                    (0.157, 0.331),
                    (0.171, 0.348),
                    (0.212, 0.381),
                    (0.214, 0.407),
                    (0.162, 0.446),
                    (0.136, 0.459),
                ],
                rubber,
                24,
            )
            for z in (0.201, 0.329):
                ring((0, 0, z), 0.164, 0.014, gun, Z, 20, 5)
        with part("Stroke", (0, 0, 0.493)):
            socket("Seat", (0, 0, 0.459))
            cyl((0, 0, 0.479), 0.194, 0.068, gun)
            cyl((0, 0, 0.514), 0.118, 0.017, steel)
            for x, y in circle(6):
                bolt((x * 0.156, y * 0.156, 0.516), 0.02, Z)
            socket("Chassis", (0, 0, 0.523))
            tube(
                [
                    (0.076, 0.017, 0.511),
                    (0.077, 0.017, 0.588),
                    (0.096, 0.018, 0.609),
                    (0.168, 0.018, 0.618),
                ],
                0.022,
                brass,
            )
            cyl((0.158, 0.018, 0.617), 0.036, 0.063, brass, X, n=6)
            disk((0.193, 0.018, 0.617), 0.022, 0.019, ink, X)
            socket("Air", (0.208, 0.018, 0.617))
        motion("Stroke", "y", [-0.096, 0.064], "slide")
        note(
            tethers=[dict(part="Bellows", end="Seat", length=0.407)],
            clearance=["Stroke"],
        )
        edit(
            "Turned a three-convolution rubber wall with two bead hoops between separate plates. Added a crimped elbow, air port and coupled compression"
        )
    if i == 8:
        a = (0, 0.177, 0.061)
        with part("Arm", a):
            for t, key in zip(sides, ("L", "R")):
                p = (0.373 * t, 0.177, 0.061)
                eye_bush(p, 0.081, X, gun)
                socket("Inner_" + key, p)
                with at((0, 0, 0.042), (0.226, 0, 0), scale=(t, 1, 1)):
                    poly(
                        [
                            (0.411, 0.177),
                            (0.327, 0.198),
                            (0.244, 0.108),
                            (0.119, -0.089),
                            (0.018, -0.213),
                            (0, -0.301),
                            (0.068, -0.331),
                            (0.226, -0.172),
                            (0.334, -0.023),
                        ],
                        0.018,
                        0.079,
                        teal,
                    )
                    beam((0.348, 0.118, 0.066), (0.068, -0.244, 0.066), 0.023, sky)
            beam((-0.326, 0.097, 0.069), (0.326, 0.097, 0.069), (0.054, 0.073), teal)
            p = (0, -0.287, 0.015)
            cyl(p, 0.103, 0.138, gun)
            for z in (0.098, 0.127, 0.156):
                cyl((0, -0.287, z), 0.107 - 0.283 * z, 0.026, rubber, n=14)
            cyl((0, -0.287, 0.171), 0.037, 0.109, chrome)
            cyl((0, -0.287, 0.224), 0.057, 0.042, brass, n=6)
            socket("Link", (0, -0.287, 0.191))
        socket("Chassis", a)
        motion("Arm", "x", [-23, 17])
        edit(
            "Tapered two pressings into a booted ball joint. Located the swing axis between the inner bushings and put the pickup socket on the moving stud"
        )
    if i == 9:
        for s, key in zip(sides, ("L", "R")):
            x = s * 0.491
            eye_bush((x, 0.208, 0.107), 0.098, X, iron)
            box((x, 0.208, 0.01), (0.163, 0.326, 0.047), teal, 0.017)
            for y in (0.067, 0.348):
                bolt((x, y, 0.032), 0.025, Z)
            socket("Bush_" + key, (x, 0.208, 0.107))
        a = (0, 0.208, 0.107)
        with part("Sway", a):
            tube(
                [
                    (-0.738, -0.341, 0.115),
                    (-0.738, 0.084, 0.114),
                    (-0.711, 0.158, 0.107),
                    (-0.611, 0.208, 0.107),
                    (0.617, 0.208, 0.107),
                    (0.713, 0.151, 0.109),
                    (0.738, 0.089, 0.116),
                    (0.738, -0.341, 0.115),
                ],
                0.024,
                "M467389",
            )
            for t, key in zip(sides, ("L", "R")):
                eye_bush((0.738 * t, -0.352, 0.117), 0.064, X, gun)
                cyl((0.738 * t, -0.239, 0.118), 0.046, 0.061, brass, Y, n=10)
                socket("End_" + key, (0.738 * t, -0.352, 0.117))
            socket("Link", (-0.738, -0.352, 0.117))
        socket("Chassis", a)
        motion("Sway", "x", [-17, 17])
        note(clearance=["Sway"])
        edit(
            "Shaped a continuous sway bar through hollow saddles with clamp plates and offset bushes. Exposed both end-link centers and the real rotation axis"
        )
