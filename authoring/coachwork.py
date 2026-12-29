"""Bluebell's pressed body, glasshouse and fitments. Bodywork in metres in Blender."""

from refit import *
from motors import *
from paintshop import COATS

PAINT = "Pffffff"
seal = "R292836"
leather = "955339"
saddle = "bc7147"
oat = "f6deb5"
petrol = "275372"
iceblue = "a4d0d9"
tint = "G79aeba"


def window(p, w, h, r, slope=0, rot=None, frame=PAINT, thick=0.062):
    """Single shaped inset panel with body flange, rubber channel and glass.
    XY is the window plane. A positive slope pulls the forward pillar back.
    """
    with at(p, rot):

        def contour(width, z):
            return [
                (x + slope * (y / h + 0.5) * (0.5 - x / w), y, z)
                for x, y in rim(w + width * 2, h + width * 2, r + width, 5)
            ]

        skin(
            [
                contour(0.017, -0.062),
                contour(thick, -0.057),
                contour(thick + 0.012, -0.034),
                contour(thick, 0.012),
                contour(0.023, 0.027),
                contour(0.0, 0.014),
                contour(0.0, -0.043),
            ],
            frame,
            closed=True,
        )
        skin(
            [
                contour(0.002, -0.031),
                contour(0.008, 0.008),
                contour(-0.006, 0.015),
                contour(-0.021, 0.009),
                contour(-0.021, -0.023),
            ],
            seal,
            closed=True,
        )
        skin([contour(-0.008, -0.015), contour(-0.008, -0.003)], tint)


def fold_mirror(p, s):
    with at(p, scale=(s, 1, 1)):
        cyl(O, 0.067, 0.047, gun, X, n=12)
        tube(
            [
                (0, 0, 0),
                (0.07, -0.02, 0.035),
                (0.119, -0.046, 0.108),
                (0.169, -0.052, 0.188),
            ],
            0.024,
            gun,
            n=8,
        )
        with at((0.183, -0.059, 0.221), (0, -0.11, -0.171)):
            press(
                O,
                [
                    (-0.054, 0.117, 0.224, 0.052),
                    (-0.028, 0.187, 0.299, 0.081),
                    (0.011, 0.204, 0.306, 0.088),
                    (0.03, 0.193, 0.296, 0.086),
                ],
                iron,
                (-P / 2, 0, 0),
            )
            flat_panel((0, 0.031, 0), 0.165, 0.261, 0.015, 0.067, steel, Y)
            flat_panel((0, 0.041, 0.014), 0.153, 0.217, 0.004, 0.061, iceblue, Y)


def interior(w, back, sill, bench=True):
    # Continuous pleated cushion and two stitched back pads, with a proper column.
    box((0, back - 0.368, sill - 0.248), (w * 0.779, 0.562, 0.161), leather, 0.078, k=2)
    for t in sides:
        x = w * 0.198 * t
        box(
            (x, back - 0.192, sill + 0.09),
            (w * 0.386, 0.178, 0.716),
            leather,
            0.084,
            (-0.132, 0, 0),
            k=3,
        )
        for u in row(5, 0.106):
            box(
                (x + u, back - 0.276, sill + 0.104),
                (0.106, 0.068, 0.56),
                saddle,
                0.032,
                (-0.132, 0, 0),
            )
        box(
            (x, back - 0.157, sill + 0.451),
            (0.384, 0.171, 0.194),
            saddle,
            0.078,
            (-0.132, 0, 0),
            k=2,
        )
    box((0, -0.99, sill - 0.074), (1.453, 0.367, 0.179), petrol, 0.078, k=2)
    box((0, -0.986, sill + 0.01), (1.513, 0.299, 0.036), seal, 0.015)
    stick(
        (-0.392, -1.024, sill - 0.321), (-0.395, -0.732, sill + 0.117), 0.041, gun, n=8
    )
    with at((-0.395, -0.727, sill + 0.128), (0.845, 0, 0)):
        ring(O, 0.188, 0.021, seal, n=20, k=7)
        for a in (-P / 2, 0.128, P - 0.128):
            stick(O, (0.189 * cos(a), 0.189 * sin(a), 0), 0.017, chrome, n=6)
        cyl(O, 0.059, 0.067, iron)
    for x, z in ((-0.401, sill - 0.029), (0.104, sill - 0.027)):
        disk((x, -0.794, z), 0.079, 0.018, chrome)
        disk((x, -0.781, z), 0.067, 0.015, ink)
        stick((x, -0.769, z), (x + 0.028, -0.769, z + 0.039), 0.006, ivory, n=6)
    box((0, -0.812, sill + 0.61), (0.252, 0.058, 0.099), gun, 0.021)
    stick((0, -0.814, sill + 0.643), (0, -0.799, sill + 0.713), 0.014, gun, n=7)
    socket("Seat", (-0.387, -0.414, sill - 0.161))
    socket("Passenger", (0.387, -0.414, sill - 0.161))


def bluebell_cab(c=PAINT, roof=None, lining=None):
    """Cabin floor is open inside the waist rails. Door outlines follow the sill."""
    top = roof or c
    press(
        (0, -0.526, 0),
        [
            (0.446, 1.478, 0.857, 0.088, 0.124),
            (0.516, 1.658, 0.919, 0.13, 0.099),
            (0.848, 1.699, 1.201, 0.134),
            (0.957, 1.689, 1.19, 0.128),
        ],
        c,
        n=5,
    )
    box((0, 0.033, 1.054), (1.562, 0.157, 0.518), c, 0.068, k=2)
    box((0, -1.067, 1.119), (1.527, 0.197, 0.314), c, 0.083, k=2)
    for s in sides:
        with at(scale=(s, 1, 1)):
            # Front edge of the sill is cut away to clear the wheel.
            with at(rot=SIDE):
                poly(
                    [
                        (-1.055, 0.86),
                        (-0.894, 0.679),
                        (-0.841, 0.461),
                        (-0.719, 0.419),
                        (-0.016, 0.431),
                        (0.094, 0.522),
                        (0.094, 1.289),
                        (-1.088, 1.281),
                    ],
                    0.806,
                    0.107,
                    c,
                )
            # Outer pressed door, with a pencil-thin reveal and two short hinges.
            with at((0.847, -0.457, 0.865), SIDE):
                flat_panel(O, 0.987, 0.773, 0.032, 0.114, petrol, Z)
                flat_panel((0, 0, 0.018), 0.957, 0.747, 0.024, 0.103, c, Z)
                capsule(
                    (0.071, 0.223, 0.049), (0.284, 0.223, 0.049), 0.027, chrome, n=8
                )
                for y in (0.077, 0.273):
                    box((y, 0.223, 0.032), (0.041, 0.051, 0.069), gun)
                for z in (-0.136, 0.268):
                    cyl((-0.501, z, 0.021), 0.026, 0.106, c, Y, n=9)
            window((0.815, -0.529, 1.588), 1.111, 0.624, 0.097, 0.191, SIDE, c, 0.06)
            box((0.801, -0.49, 1.242), (0.115, 1.145, 0.123), c, 0.047, k=2)
            stick((0.851, -1.059, 1.234), (0.857, 0.015, 1.233), 0.018, chrome, n=7)
            stick((0.816, -0.772, 1.276), (0.816, -0.686, 1.886), 0.02, iron, n=7)
            with at((0.824, -0.481, 0.436), SIDE):
                flat_panel(O, 0.751, 0.066, 0.156, 0.031, gun, Z)
            # Running board and outer anti-slip rib.
            box((0.891, -0.419, 0.436), (0.167, 0.869, 0.068), gun, 0.031)
            for x in (0.866, 0.935):
                box((x, -0.419, 0.473), (0.019, 0.806, 0.021), seal, 0.007)
            fold_mirror((0.863, -0.873, 1.209), 1)
            # Continuous rounded transition into the windshield and rear corner.
            capsule(
                (0.751, -1.083, 1.196), (0.76, -0.879, 1.929), 0.096, c, 0.085, n=12
            )
            capsule((0.751, 0.021, 1.186), (0.746, 0.013, 1.951), 0.097, c, n=12)
    window((0, -1.017, 1.596), 1.403, 0.656, 0.105, 0, (1.299, 0, 0), c, 0.086)
    window((0, 0.077, 1.596), 1.377, 0.622, 0.099, 0, (-P / 2, 0, 0), c, 0.082)
    # Hand-set parked wipers. Upper edges follow the angle of the glass.
    for s in sides:
        x = 0.335 * s
        disk((x - 0.142, -1.154, 1.272), 0.033, 0.052, gun)
        stick((x - 0.151, -1.171, 1.271), (x + 0.072, -1.139, 1.387), 0.014, gun, n=7)
        stick((x - 0.175, -1.124, 1.356), (x + 0.293, -1.107, 1.419), 0.015, seal, n=7)
        stick((x - 0.175, -1.137, 1.36), (x + 0.293, -1.121, 1.423), 0.007, chrome, n=6)
    press(
        (0, -0.458, 0),
        [
            (1.871, 1.591, 1.061, 0.133),
            (1.903, 1.753, 1.246, 0.206),
            (1.985, 1.747, 1.244, 0.248),
            (2.065, 1.649, 1.173, 0.274),
            (2.113, 1.399, 1.021, 0.248),
            (2.134, 0.967, 0.832, 0.246),
            (2.14, 0.538, 0.453, 0.192),
        ],
        top,
        n=7,
    )
    gasket(
        (0, -0.459, 1.926),
        1.746,
        1.249,
        0.207,
        0.018,
        lining or tone(top, 0.883),
        Z,
        n=6,
    )
    interior(1.708, 0.067, 1.259)
    socket("Roof", (0, -0.458, 2.142))
    for s in sides:
        socket("Step_" + ("L" if s == -1 else "R"), (0.913 * s, -0.409, 0.498))


def fender(p, r, width, c, underside, side):
    """Pressed rolled-lip flare and black arch lining with open inside."""
    with at(p, scale=(side, 1, 1)):
        ns = 24
        profiles = []
        for i in range(ns + 1):
            a = -0.038 + (P + 0.076) * i / ns
            y, z = cos(a), sin(a)
            profiles.append(
                [
                    (
                        (0.126 * w if p[1] > 0 and w < 0 else w) * width * 0.5,
                        (r + dr) * y,
                        (r + dr) * z,
                    )
                    for w, dr in (
                        (-0.963, 0.07),
                        (-0.831, 0.156),
                        (0.27, 0.164),
                        (0.648, 0.144),
                        (0.89, 0.111),
                        (1, 0.071),
                        (0.999, 0.044),
                        (0.84, 0.037),
                        (-0.927, 0.055),
                    )
                ]
            )
        skin([list(reversed(k)) for k in profiles], c)
        tube(
            [
                (0.406 * width, (r + 0.048) * cos(a), (r + 0.048) * sin(a))
                for a in [P * j / ns for j in range(ns + 1)]
            ],
            0.016,
            underside,
            n=6,
        )
        box(
            (0, 0.438, -0.031),
            (width * 0.834, 0.041, 0.294),
            rubber,
            0.018,
            (-0.102, 0, 0),
        )
        box((0, 0.432, 0.092), (width * 0.884, 0.041, 0.036), iron)
        for x in row(2, 0.196):
            bolt((x, 0.458, 0.083), 0.016, Y, steel)


def tin_wheel(r=0.381, w=0.268, rimcol=oat, heavy=False):
    """Sculpted road tyre, two tread shoulders and a dished pressed rim."""
    base = r * 0.982
    with at(scale=(w, base, base)):
        lathe(
            O,
            [
                (0.547, -0.353),
                (0.65, -0.478),
                (0.787, -0.508),
                (0.897, -0.456),
                (0.978, -0.351),
                (1, -0.189),
                (1, 0.201),
                (0.97, 0.368),
                (0.883, 0.457),
                (0.784, 0.508),
                (0.61, 0.483),
                (0.557, 0.413),
            ],
            rubber,
            28,
            X,
            False,
            True,
        )
        ring((0.501, 0, 0), 0.732, 0.02, "R45424a", X, 28, 5)
        # Two independent rows of tread blocks, staggered across a rain channel.
        for s in sides:
            for j in range(17 if heavy else 23):
                a = T * (j + 0.17 * s) / (17 if heavy else 23)
                with at(rot=(a, 0, 0)):
                    box(
                        (s * 0.229, 0, 0.975),
                        (0.432, 0.173 if heavy else 0.133, 0.082 if heavy else 0.066),
                        tire,
                        0,
                        (0, 0, 0.378 * s),
                    )
        lathe(
            O,
            [
                (0.54, -0.384),
                (0.549, 0.31),
                (0.591, 0.389),
                (0.591, 0.461),
                (0.54, 0.492),
                (0.484, 0.425),
                (0.426, 0.374),
                (0.266, 0.37),
                (0.169, 0.441),
            ],
            rimcol,
            24,
            X,
        )
        cyl((0.386, 0, 0), 0.251, 0.171, rimcol, X, 0.026, 16)
        cyl((0.506, 0, 0), 0.131, 0.109, gun, X, 0.017, 14)
        for i in range(6):
            a = T * i / 6
            with at(rot=(a, 0, 0)):
                ell((0.406, 0, 0.411), (0.043, 0.093, 0.059), ink, n=8, m=4)
                cyl((0.498, 0, 0.203), 0.034, 0.066, iron, X, 0, n=6)
        cyl((0.552, 0, 0), 0.087, 0.031, brass, X, 0, n=10)


def brake_drum(p, s):
    # All studs stop inside the old axle end at 717 mm from centre.
    with at(p, scale=(s, 1, 1)):
        lathe(
            O,
            [
                (0.133, 0.616),
                (0.159, 0.626),
                (0.164, 0.642),
                (0.164, 0.677),
                (0.156, 0.685),
                (0.151, 0.689),
                (0.087, 0.69),
                (0.066, 0.7),
            ],
            "M70544a",
            20,
            X,
        )
        cyl((0.682, 0, 0), 0.1645, 0.007, iron, X, b=0.002, n=20)
        lathe(
            O,
            [
                (0.134, 0.686),
                (0.148, 0.689),
                (0.145, 0.693),
                (0.102, 0.693),
                (0.099, 0.69),
            ],
            gun,
            20,
            X,
            False,
            True,
        )
        cyl((0.702, 0, 0), 0.053, 0.019, gun, X, b=0.003, n=14)
        cyl((0.711, 0, 0), 0.032, 0.012, iron, X, b=0.003, n=11)
        for i in range(6):
            with at(rot=(i * T / 6, 0, 0)):
                cyl((0.695, 0, 0.079), 0.017, 0.009, iron, X, b=0, n=9)
                cyl((0.706, 0, 0.079), 0.011, 0.019, steel, X, b=0.002, n=7)


def bluebell_axles(rear=1.256, hitch=2.253, tail=True, exposed=False):
    # Wheels can lift clear of a hub without taking the axle end or disc with them.
    reach = rear - 1.256
    box(
        (0, 0.086 + reach * 0.5, 0.524), (1.087, 3.818 + reach, 0.198), iron, 0.051, k=2
    )
    cyl((0, reach * 0.5, 0.407), 0.068, 2.519 + reach, gun, Y, 0)
    for s in sides:
        box(
            (s * 0.604, 0.021 + reach * 0.5, 0.522),
            (0.114, 4.086 + reach, 0.183),
            ink,
            0.019,
        )
    for j, y in enumerate((-1.304, rear)):
        cyl((0, y, 0.38), 0.076, 1.341, gun, X, n=10)
        ell((0, y, 0.381), (0.176, 0.183, 0.142), iron)
        for s in sides:
            key = ("L" if s < 0 else "R") + str(1 + j)
            p = (s * 0.821, y, 0.38)
            socket("Axle_" + key, p)
            with part("Wheel_" + key, p), at(p, scale=(s, 1, 1)):
                tin_wheel()
            motion("Wheel_" + key, "x")
            if exposed:
                brake_drum((0, y, 0.38), s)
            else:
                cyl((s * 0.662, y, 0.38), 0.155, 0.093, steel, X, 0.017, n=14)
                cyl((s * 0.681, y, 0.38), 0.077, 0.072, gun, X, 0.011, n=12)
            # Stacked leaf springs carry the weight on the frame.
            for k in range(3):
                d = 0.441 - 0.074 * k
                curve = [
                    [
                        s * 0.563,
                        y + (i - 3) * d / 3,
                        0.301 + 0.022 * k + 0.076 * ((i - 3) / 3) ** 2,
                    ]
                    for i in range(7)
                ]
                for a, b in zip(curve, curve[1:]):
                    beam(a, b, (0.076, 0.021), iron if k == 1 else gun, 0)
            for t in sides:
                box((s * 0.563, y + t * 0.437, 0.41), (0.097, 0.101, 0.147), iron)
                bolt((s * 0.621, y + t * 0.432, 0.39), 0.036, X, steel)
    note(
        drive="rear",
        wheel_radius=0.38,
        clearance=["Wheel_L1", "Wheel_R1", "Wheel_L2", "Wheel_R2"]
        + (["Tailgate"] if tail else []),
    )
    socket("Hitch", (0, hitch, 0.392))


def sunburst(p, r, axis=F, c=brass):
    # Brass sunrise stamp on delivery company hardware.
    with at(p, axes(axis), r):
        cyl(O, 0.529, 0.114, c, Z, n=16)
        for j in range(7):
            a = P * j / 6
            stick(
                (0.63 * cos(a), 0.63 * sin(a), 0),
                (0.947 * cos(a), 0.947 * sin(a), 0),
                0.072,
                c,
                n=6,
            )
        for j in range(2):
            a = -0.592 - 0.237 * j
            stick((-0.785 + 0.139 * j, a, 0), (0.785 - 0.139 * j, a, 0), 0.064, c, n=6)


def face_lamp(p, r, backing=chrome):
    with at(p, scale=r):
        lathe(
            O,
            [
                (0.773, -0.504),
                (1.099, -0.391),
                (1.235, -0.151),
                (1.196, 0.243),
                (0.986, 0.324),
            ],
            backing,
            20,
            F,
        )
        ring((0, -0.301, 0), 0.946, 0.103, "Mffe9c1", Y, 20, 6)
        ell((0, -0.29, 0), (0.879, 0.32, 0.884), lamp, n=18)
        for x in row(5, 0.248):
            curve = [
                (x, -0.313 - 0.286 * sqrt(max(0, 0.818 - x * x - y * y)), y)
                for y in row(7, 0.213)
            ]
            tube(curve, 0.024, cream, n=5)


def bluebell_nose(c=PAINT):
    # Narrow front, broad shoulders and a curved cowl rising into the windshield.
    press(
        (0, -1.547, 0),
        [
            (0.481, 1.112, 1.078, 0.22),
            (0.543, 1.329, 1.182, 0.263),
            (0.782, 1.398, 1.206, 0.236),
            (0.991, 1.397, 1.19, 0.253),
            (1.101, 1.367, 1.126, 0.248, 0.016),
            (1.203, 1.297, 1.023, 0.219, 0.065),
            (1.249, 1.129, 0.972, 0.18, 0.089),
            (1.268, 0.814, 0.844, 0.177, 0.127),
        ],
        c,
        n=6,
    )
    press(
        (0, -1.551, 1.249),
        [
            (-0.072, 1.21, 0.902, 0.181, 0.038),
            (-0.036, 1.204, 0.911, 0.183, 0.041),
            (0.033, 1.091, 0.826, 0.176, 0.074),
            (0.062, 0.643, 0.677, 0.15, 0.101),
        ],
        c,
        n=5,
    )
    tube(
        [(0, -1.159, 1.31), (0, -1.598, 1.323), (0, -1.859, 1.297), (0, -1.932, 1.246)],
        0.013,
        chrome,
        n=7,
    )
    for s in sides:
        # Two domed wings cradle the lights without touching the tire sweep.
        press(
            (s * 0.675, -1.872, 0),
            [
                (0.504, 0.297, 0.395, 0.112),
                (0.575, 0.441, 0.484, 0.192),
                (0.729, 0.485, 0.524, 0.191),
                (0.823, 0.52, 0.657, 0.222, 0.074),
                (0.934, 0.53, 1.022, 0.23, 0.258),
                (1.061, 0.49, 1.139, 0.231, 0.351),
                (1.157, 0.383, 1.107, 0.179, 0.412),
                (1.207, 0.211, 0.82, 0.084, 0.454),
            ],
            c,
            n=4,
        )
        face_lamp((s * 0.692, -2.126, 0.927), 0.139)
        disk((s * 0.689, -2.119, 0.696), 0.069, 0.067, chrome)
        disk((s * 0.689, -2.161, 0.696), 0.058, 0.067, orange)
        with at((s * 0.931, -1.475, 1.037), SIDE):
            flat_panel(O, 0.163, 0.074, 0.032, 0.036, orange, Z)
        # Break the bonnet seam as it passes over the wheel.
        tube(
            [
                (s * 0.584, -1.162, 1.203),
                (s * 0.587, -1.69, 1.201),
                (s * 0.571, -1.881, 1.189),
                (s * 0.494, -1.982, 1.167),
            ],
            0.008,
            petrol,
            n=6,
        )
        for y in row(3, 0.087):
            box(
                (s * 0.686, -1.214 + y, 1.017),
                (0.058, 0.031, 0.154),
                petrol,
                0.014,
                (-0.209, 0, 0),
            )
    flat_panel((0, -2.139, 0.863), 0.951, 0.529, 0.1, 0.169, chrome)
    flat_panel((0, -2.182, 0.861), 0.851, 0.461, 0.061, 0.136, seal)
    for j, z in enumerate(row(4, 0.101)):
        l = 0.369 if j in (0, 3) else 0.421
        tube(
            [
                (-l, -2.192, 0.865 + z),
                (-l * 0.827, -2.219, 0.865 + z),
                (0, -2.235, 0.865 + z),
                (l * 0.821, -2.219, 0.865 + z),
                (l, -2.192, 0.865 + z),
            ],
            0.019,
            steel,
            n=7,
        )
    disk((0, -2.246, 0.911), 0.112, 0.041, petrol)
    sunburst((0, -2.272, 0.915), 0.086)
    press(
        (0, -2.081, 0),
        [
            (0.397, 1.652, 0.216, 0.101),
            (0.424, 1.871, 0.296, 0.143),
            (0.472, 1.902, 0.318, 0.141),
            (0.539, 1.891, 0.317, 0.151),
            (0.597, 1.819, 0.267, 0.132),
        ],
        "Mede1cd",
        n=4,
    )
    for s in sides:
        box((s * 0.511, -2.219, 0.494), (0.104, 0.101, 0.228), gun, 0.042, k=2)
        bolt((s * 0.734, -2.235, 0.497), 0.029, F, steel)
    socket("Front", (0, -2.241, 0.477))
    for t in sides:
        p = (0.692 * t, -2.235, 0.927)
        socket("Headlight_" + ("L" if t < 0 else "R"), p)


def bluebell_bed(c=PAINT):
    for j, x in enumerate(row(9, 0.183)):
        box(
            (x, 1.105, 0.839),
            (0.179, 1.788, 0.048),
            board([oak, honey, "c88449", "d09961"][j % 4]),
            0.006,
        )
        for y in (0.298, 1.901):
            cyl((x, y, 0.863), 0.014, 0.003, gun, n=7, b=0)
    box((0, 1.108, 0.789), (1.619, 1.785, 0.046), wood)
    box((0, 0.193, 0.942), (1.701, 0.093, 0.53), c, 0.044, k=2)
    for s in sides:
        with at(scale=(s, 1, 1)):
            # Side stamping meets the rear wheel arch along the actual cut line.
            profile = [(0.162, 0.507), (0.732, 0.507)]
            profile.extend(
                [
                    (1.256 + 0.482 * cos(a), 0.38 + 0.48 * sin(a))
                    for a in [P - 0.271 - i * (P - 0.542) / 20 for i in range(21)]
                ]
            )
            profile.extend(
                [(1.817, 0.507), (2.078, 0.507), (2.078, 1.173), (0.162, 1.173)]
            )
            with at(rot=SIDE):
                poly(profile, 0.847, 0.091, c)
            box((0.849, 1.119, 1.186), (0.126, 1.988, 0.088), c, 0.042, k=2)
            box((0.84, 0.185, 0.848), (0.103, 0.122, 0.709), c, 0.049, k=2)
            box((0.848, 2.036, 0.844), (0.128, 0.122, 0.673), c, 0.049, k=2)
            box((0.794, 1.111, 0.993), (0.023, 1.713, 0.187), board(oak))
            for y in (0.317, 1.923):
                box((0.789, y, 0.972), (0.038, 0.118, 0.269), gun, 0.017)
                for z in (0.905, 1.087):
                    bolt((0.766, y, z), 0.018, X, steel)
                box((0.905, y, 1.051), (0.061, 0.18, 0.131), tone(c, 0.881), 0.024)
                ring((0.941, y, 1.033), 0.057, 0.012, gun, X, 14, 6)
            # Tall rear corner lamps with their colored halves and dark gasket.
            box((0.786, 2.052, 0.641), (0.252, 0.155, 0.263), c, 0.057, k=2)
            with at((0.784, 2.131, 0.648), (0, 0, P), 0.894):
                flat_panel(O, 0.216, 0.269, 0.061, 0.088, seal)
                flat_panel((0, -0.037, 0), 0.187, 0.247, 0.044, 0.076, cherry)
                flat_panel((0, -0.061, 0.057), 0.175, 0.104, 0.021, 0.047, orange)
                flat_panel((0, -0.06, -0.046), 0.179, 0.127, 0.028, 0.047, "ed3727")
                for j in range(3):
                    box(
                        (0, -0.078, -0.042 + 0.027 * (j - 1)),
                        (0.162, 0.012, 0.008),
                        "ff6653",
                        0.003,
                    )
            box((0.586, 2.058, 0.474), (0.182, 0.171, 0.157), gun, 0.034)
            ring((0.587, 2.116, 0.397), 0.061, 0.014, steel, Y, n=14, k=6)
    box((0, 2.046, 0.621), (1.753, 0.154, 0.207), c, 0.071, k=2)
    box((0, 1.966, 0.746), (1.647, 0.072, 0.134), tone(c, 0.871), 0.018)
    for x in row(2, 0.932):
        box((x, 2.126, 0.617), (0.076, 0.044, 0.171), tone(c, 0.94), 0.021)
    with part("Tailgate", (0, 2.098, 0.778)):
        box((0, 2.06, 1.004), (1.517, 0.095, 0.355), c, 0.048, k=2)
        box((0, 2.068, 1.175), (1.524, 0.11, 0.087), c, 0.04, k=2)
        with at((0, 2.107, 0.985), (0, 0, P)):
            flat_panel(O, 1.146, 0.25, 0.028, 0.061, tone(c, 0.791))
            flat_panel((0, -0.016, 0), 1.105, 0.221, 0.021, 0.047, tone(c, 0.961))
            flat_panel((0, -0.033, 0.027), 0.24, 0.086, 0.021, 0.034, petrol)
            box((0, -0.057, 0.058), (0.223, 0.046, 0.041), chrome, 0.02)
            for s in sides:
                box(
                    (0.672 * s, -0.002, 0.014),
                    (0.066, 0.032, 0.277),
                    tone(c, 1.002),
                    0.021,
                )
                box((s * 0.678, -0.037, 0.106), (0.063, 0.068, 0.094), gun, 0.023)
                box((s * 0.673, -0.076, 0.093), (0.071, 0.023, 0.065), chrome, 0.012)
                box((0.451 * s, 0.011, -0.148), (0.149, 0.059, 0.125), c, 0.017)
                cyl((0.451 * s, 0.009, -0.207), 0.034, 0.224, gun, X, n=10)
                for t in sides:
                    cyl(
                        (0.454 * s + 0.062 * t, 0.009, -0.207),
                        0.038,
                        0.043,
                        chrome,
                        X,
                        n=10,
                    )
        socket("Tail", (0, 2.049, 1.211))
    motion("Tailgate", "x", [-90, 0])
    for s, key in zip(sides, ("L", "R")):
        for j, y in enumerate((0.317, 1.923)):
            socket("Tie_" + key + str(j + 1), (s * 0.941, y, 1.073))
        socket("Brake_" + key, (s * 0.784, 2.211, 0.654))
        # Closing edges trailing the lamps and fixed inboard rear uprights.
        box((s * 0.812, 2.051, 0.946), (0.061, 0.136, 0.448), c, 0.019)
        for x in (0.301, 0.601):
            box((s * x, 2.078, 0.718), (0.054, 0.124, 0.116), gun, 0.018)
            cyl((s * x, 2.099, 0.778), 0.029, 0.067, gun, X, b=0, n=10)
    box((0, 2.103, 0.484), (0.562, 0.109, 0.219), gun, 0.042, k=2)
    with at((0, 2.166, 0.475), (0, 0, P)):
        flat_panel(O, 0.471, 0.161, 0.025, 0.031, oat)
        digits((0.049, -0.018, 0), "017", 0.101, ink, r=0.058)
        sunburst((-0.131, -0.018, 0), 0.064, axis=F, c=petrol)
        for t in sides:
            bolt((0.211 * t, -0.019, 0), 0.012, F, gun)
    # Hollow end to the pipe and a short tow ball rather than floating markers.
    cyl((0.437, 1.76, 0.366), 0.072, 0.923, iron, Y)
    cyl((0.437, 2.191, 0.366), 0.083, 0.139, steel, Y)
    disk((0.437, 2.264, 0.366), 0.064, 0.01, ink, b=0)
    box((0, 2.122, 0.325), (0.107, 0.369, 0.091), gun, 0.022)
    cyl((0, 2.253, 0.37), 0.033, 0.091, steel)
    ell((0, 2.253, 0.399), 0.054, chrome, n=10)
    socket("Deck", (0, 1.1105, 0.863))
    note(deck_m=[1.545, 1.725])
    focus("Deck", "Inside the top rails. Use the four Tie points for cargo straps.")


def bluebell():
    note(ground=0)
    bluebell_axles(exposed=True)
    bluebell_cab()
    bluebell_nose()
    bluebell_bed()
    for s in sides:
        for y in (-1.304, 1.256):
            fender((s * 0.821, y, 0.38), 0.38, 0.391, PAINT, seal, s)
    edit(
        "Stamped cab with swept A-pillars, vent glass, gaskets, cowl, stitched seating, a recessed window surround and six-stud brake drums visible on the service lift"
    )
    edit("Cut wheel wells, spring packs and detachable dished wheels on hub markers")
    edit(
        "Road spray painted around both arches, grain along nine boards and a recessed, numbered tail with functional latches"
    )


def running_set(track, axles, r, w=0.233, style="road", rimcol=ivory):
    """Common wheel, hub and fitting names for vehicles mounted on the small frame."""
    for j, y in enumerate(axles):
        cyl((0, y, r), 0.057, track - w * 0.963, iron, X, b=0, n=12)
        ell((0, y, r), (0.156, 0.116, 0.131), iron, n=10)
        for s, key in zip(sides, ("L", "R")):
            code = key + str(j + 1)
            p = (s * track * 0.5, y, r)
            socket("Axle_" + code, p)
            with part("Wheel_" + code, p), at(p, scale=(s, 1, 1)):
                if style == "dished":
                    tin_wheel(r, w, rimcol)
                else:
                    wheel(r, w, rimcol, style)
            motion("Wheel_" + code, "x")
            cyl(
                (s * (track * 0.5 - w * 0.587), y, r),
                r * 0.406,
                w * 0.253,
                gun,
                X,
                n=12,
            )
            box(
                (s * (track * 0.5 - w * 0.724), y, r * 1.178),
                (min(0.089, w * 0.409), r * 1.512, r * 0.291),
                iron,
            )
    note(drive="rear", wheel_radius=r)
    if len(axles) > 1:
        cyl(
            (0, (axles[0] + axles[-1]) * 0.5, r * 1.109),
            r * 0.198,
            axles[-1] - axles[0],
            gun,
            Y,
            b=0,
            n=10,
        )


def rear_serial(p, value, accent=petrol):
    with at(p, (0, 0, P)):
        flat_panel(O, 0.387, 0.131, 0.037, 0.021, iron)
        flat_panel((0, -0.022, 0), 0.367, 0.119, 0.009, 0.019, oat)
        digits((0.037, -0.029, 0), value, 0.081, ink)
        disk((-0.104, -0.032, 0), 0.039, 0.017, accent, n=10)
        for s in sides:
            bolt((s * 0.159, -0.033, 0), 0.011, F, gun)


def tail_bay(w, a, b, z, col, height, ties=True, insert=oak):
    """Open frame with an outboard lipped tail board and a recessed payload deck."""
    depth = b - a
    mid = (b + a) * 0.5
    box((0, mid, z - 0.09), (w * 0.803, depth - 0.195, 0.097), iron, 0.042)
    for x in row(2, w * 0.529):
        box((x, mid, z - 0.20), (0.106, depth - 0.227, 0.141), gun, 0.019)
    for j, x in enumerate(row(7, (w - 0.15) / 7)):
        box(
            (x, mid, z - 0.024),
            ((w - 0.15) / 7 - 0.008, depth - 0.147, 0.048),
            board(tone(insert, 0.966 + 0.087 * sin(j * 2.16))),
            0.007,
        )
        for y in (a + 0.172, b - 0.177):
            cyl((x, y, z - 0.001), 0.011, 0.004, gun, b=0, n=8)
    box(
        (0, a + 0.018, z + height * 0.233),
        (w - 0.106, 0.087, height * 1.372),
        col,
        0.034,
    )
    box((0, b - 0.129, z - 0.196), (w - 0.119, 0.096, 0.236), col, 0.042)
    box((0, b - 0.111, z - 0.077), (w - 0.181, 0.062, 0.107), board(insert), 0.021)
    for s, key in zip(sides, ("L", "R")):
        x = s * (w * 0.5 - 0.051)
        box(
            (x, mid, z + 0.405 * height - 0.026),
            (0.102, depth, height + 0.114),
            col,
            0.048,
        )
        box(
            (x, mid, z + height * 0.949), (0.133, depth + 0.031, 0.077), col, 0.037, k=2
        )
        box(
            (s * (w * 0.5 - 0.103), mid, z + 0.434 * height),
            (0.019, depth - 0.178, height * 0.664),
            board(insert),
        )
        for j, y in enumerate((a + 0.132, b - 0.13)):
            box(
                (x, y, z + height * 0.252),
                (0.139, 0.094, height + 0.072),
                tone(col, 0.876),
                0.029,
            )
            if ties:
                q = (s * (w * 0.5 + 0.04), y, z + height * 0.473)
                socket("Tie_" + key + str(j + 1), q)
                ring(q, 0.052, 0.012, gun, X, 12, 6)
                cyl((q[0], y, q[2] + 0.04), 0.029, 0.097, chrome, X, n=8)
    # Open the top toward +Y by turning about the outboard lower pin.
    p = (0, b + 0.026, z - 0.088)
    with part("Tailgate", p):
        box(
            (0, b - 0.009, z + height * 0.389),
            (w - 0.264, 0.107, height + 0.064),
            col,
            0.046,
            k=2,
        )
        box((0, b - 0.002, z + height * 0.946), (w - 0.253, 0.108, 0.068), col, 0.028)
        with at((0, b + 0.052, z + height * 0.383), (0, 0, P)):
            flat_panel(O, w - 0.461, 0.579 * height, 0.024, 0.031, tone(col, 0.775))
            flat_panel((0, -0.013, 0), w - 0.523, 0.492 * height, 0.016, 0.023, col)
            box((0, -0.029, height * 0.083), (0.198, 0.052, 0.053), chrome, 0.021)
            for s in sides:
                box(
                    (s * (w / 2 - 0.172), -0.007, 0.016),
                    (0.059, 0.044, 0.753 * height),
                    gun,
                    0.017,
                )
                cyl(
                    (s * (w / 2 - 0.314), 0.026, -height * 0.383 - 0.088),
                    0.043,
                    0.221,
                    iron,
                    X,
                    b=0.011,
                    n=10,
                )
                box(
                    (s * (w / 2 - 0.314), 0.021, -height * 0.383 - 0.037),
                    (0.106, 0.038, 0.158),
                    gun,
                )
        socket("Tail", (0, b, z + 0.952 * height))
    motion("Tailgate", "x", [-90, 0])
    socket("Deck", (0, mid, z))
    note(deck_m=[round(w - 0.271, 3), round(depth - 0.155, 3)])


def envelope(p, w, main=cream, trim=cherry):
    with at(p, scale=w):
        flat_panel(O, 1, 0.603, 0.06, 0.045, main)
        for t in sides:
            beam((t * 0.461, -0.044, 0.262), (0, -0.044, -0.106), 0.039, trim, 0)
        for t in sides:
            beam(
                (t * 0.471, -0.041, -0.256), (t * 0.193, -0.041, 0.025), 0.027, trim, 0
            )
        disk((0, -0.072, -0.053), 0.077, 0.024, brass, n=10)


def trike():
    c = PAINT
    note(ground=0)
    running_set(1.273, [0.918], 0.319, 0.213, "road", oat)
    box((0, 0.302, 0.47), (0.959, 2.179, 0.201), iron, 0.051)
    # Front suspension, curved leg shield and the rain screen.
    with part("Steerer", (0, -1.108, 0.786)):
        socket("Axle_Fork", (0, -1.203, 0.318))
        with part("Wheel_Fork", (0, -1.203, 0.318)), at((0, -1.203, 0.318)):
            tin_wheel(0.318, 0.212, ivory)
        motion("Wheel_Fork", "x")
        for s in sides:
            stick((s * 0.134, -1.202, 0.319), (s * 0.134, -1.064, 0.912), 0.033, gun)
            stick((s * 0.134, -1.202, 0.319), (s * 0.134, -1.154, 0.535), 0.046, chrome)
            bolt((s * 0.177, -1.203, 0.321), 0.032, X, gun)
        with at((0, -1.203, 0.318), (0.0, 0, 0)):
            arch(O, 0.306, 0.307, c, 0.426, 2.937)
        cyl((0, -1.203, 0.318), 0.034, 0.341, chrome, X)
    motion("Steerer", "y", [-28, 28])
    press(
        (0, -0.641, 0),
        [
            (0.594, 1.049, 0.791, 0.189, 0.112),
            (0.786, 1.189, 1.206, 0.231),
            (0.951, 1.237, 1.391, 0.238),
            (1.169, 1.184, 1.311, 0.187),
            (1.224, 1.093, 1.226, 0.132),
        ],
        c,
    )
    box((0, -0.064, 1.177), (1.077, 0.149, 0.384), c, 0.066)
    window((0, -1.204, 1.525), 0.964, 0.589, 0.121, rot=(1.319, 0, 0), thick=0.061)
    window((0, -0.052, 1.551), 0.85, 0.544, 0.096, rot=(-P * 0.5, 0, 0))
    for s in sides:
        with at(scale=(s, 1, 1)):
            window((0.547, -0.614, 1.535), 1.034, 0.559, 0.088, 0.128, SIDE, c, 0.069)
            capsule(
                (0.497, -1.233, 1.174), (0.487, -1.091, 1.876), 0.072, c, 0.064, n=9
            )
            box((0.526, -0.064, 1.55), (0.128, 0.146, 0.776), c, 0.053)
            box((0.522, -0.598, 1.209), (0.119, 1.094, 0.149), c, 0.052)
            box((0.597, -0.621, 0.945), (0.064, 0.829, 0.464), tone(c, 0.826), 0.031)
            box((0.621, -0.62, 0.945), (0.041, 0.791, 0.426), c, 0.019)
            with at((0.65, -0.612, 0.944), (0, 0, P / 2)):
                envelope(O, 0.377)
            handles(0.679, -0.359, 1.105, 1)
            fold_mirror((0.589, -1.004, 1.191), 1)
            box((0.588, -0.508, 0.566), (0.207, 0.821, 0.078), gun, 0.031)
            cyl((0.617, -0.508, 0.605), 0.019, 0.802, chrome, Y)
        face_lamp((s * 0.364, -1.308, 0.956), 0.096)
        disk((s * 0.506, -1.212, 0.951), 0.059, 0.113, orange)
    box((0, -1.104, 1.211), (1.037, 0.189, 0.102), gun, 0.034)
    stick((-0.193, -1.302, 1.266), (0.062, -1.249, 1.352), 0.027, gun)
    stick((-0.114, -1.262, 1.331), (0.251, -1.243, 1.406), 0.019, seal)
    box((0, -0.281, 1.41), (0.792, 0.174, 0.632), leather, 0.083, k=2)
    for j in row(6, 0.111):
        box((j, -0.368, 1.437), (0.104, 0.056, 0.45), saddle, 0.023)
    stick((0, -1.083, 1.159), (0, -0.838, 1.361), 0.041, gun)
    for s in sides:
        stick((0, -0.838, 1.361), (0.379 * s, -0.744, 1.399), 0.023, chrome)
        stick((0.268 * s, -0.773, 1.39), (0.381 * s, -0.744, 1.401), 0.036, seal)
    press(
        (0, -0.561, 0),
        [
            (1.785, 1.183, 1.171, 0.142),
            (1.87, 1.319, 1.418, 0.237, -0.053),
            (1.976, 1.228, 1.197, 0.289),
            (2.009, 0.953, 0.938, 0.363),
        ],
        ivory,
    )
    gasket((0, -0.601, 1.866), 1.289, 1.394, 0.231, 0.016, cherry, Z)
    for j in range(3):
        box((0, -1.336, 0.916 + 0.064 * j), (0.319, 0.061, 0.032), gun)
    tail_bay(1.485, 0.048, 1.696, 0.823, c, 0.359)
    for s in sides:
        x = s * 0.644
        with at((x, 0.916, 0.319), scale=(s, 1, 1)):
            arch(O, 0.318, 0.301, c)
        tail_light((s * 0.565, 1.695, 0.486))
    box((0, 1.616, 0.494), (1.398, 0.199, 0.187), c, 0.051)
    rear_serial((0, 1.723, 0.491), "062", cherry)
    p = (0.684, 1.537, 1.023)
    with part("Pennant", p):
        stick(p, (0.691, 1.516, 2.139), 0.019, gun, n=8)
        ell((0.691, 1.516, 2.141), 0.039, brass, n=8)
        with at((0.688, 1.518, 1.979), SIDE):
            poly([(0, -0.133), (0.418, 0.031), (0.007, 0.141)], 0, 0.019, gold)
            for s in sides:
                poly(
                    [(0.063, -0.067), (0.187, 0.024), (0.07, 0.082)],
                    s * 0.012,
                    0.017,
                    cherry,
                )
    motion("Pennant", "x", [-13, 7])
    socket("Hitch", (0, 1.791, 0.465))
    socket("Seat", (0, -0.436, 1.198))
    socket("Roof", (0, -0.561, 2.01))
    edit(
        "Changed the post trike to a tapered leg shield, handlebars, split suspension and a steering yoke that carries the front wheel"
    )
    edit(
        "Fitted enamel envelope plates, a pierced grille, curved rain cap and spring pennant with a brass tip"
    )


def cabover(w, c, roof, style):
    """Stamped front panel and quarter lights shared by the kei and parcel routes."""
    kei = style == "kei"
    sills = 1.302 if kei else 1.389
    z = sills + 0.286
    bottom = 0.691 if kei else 0.804
    press(
        (0, -0.919, 0),
        [
            (bottom, w * 0.833, 1.379, 0.146),
            (bottom + 0.068, w, 1.518, 0.124),
            (sills - 0.114, w, 1.549, 0.131),
            (sills - 0.023, w * 0.977, 1.504, 0.121),
        ],
        c,
        n=4,
    )
    # One-piece panoramic glasshouse and a two-tone projecting brow.
    window(
        (0, -1.612, z),
        w - 0.296,
        0.624,
        0.079,
        rot=(1.384, 0, 0),
        frame=roof,
        thick=0.072,
    )
    if kei:
        window(
            (0, -0.202, z),
            w - 0.342,
            0.554,
            0.079,
            rot=(-P * 0.5, 0, 0),
            frame=roof,
            thick=0.096,
        )
    else:
        box((0, -0.221, z), (w - 0.164, 0.136, 0.767), roof, 0.064)
    press(
        (0, -0.871, 0),
        [
            (z + 0.297, w - 0.132, 1.381, 0.126),
            (z + 0.341, w + 0.017, 1.501, 0.101),
            (z + 0.434, w + 0.004, 1.506, 0.124),
            (z + 0.488, w - 0.123, 1.401, 0.152),
        ],
        roof,
    )
    for t in sides:
        x = w * 0.5 - 0.063
        with at(scale=(t, 1, 1)):
            capsule(
                (x - 0.029, -1.591, z - 0.33),
                (x - 0.039, -1.496, z + 0.339),
                0.079,
                roof,
                0.068,
                n=10,
            )
            window((x, -0.912, z), 1.269, 0.591, 0.064, 0.08, SIDE, roof, 0.062)
            stick((x, -1.278, z - 0.29), (x, -1.266, z + 0.293), 0.023, gun, n=7)
            box((x, -0.201, z), (0.128, 0.151, 0.738), roof, 0.057)
            box((x, -0.918, sills - 0.031), (0.134, 1.389, 0.137), roof, 0.045)
            with at((w * 0.497, -0.936, sills - 0.312), SIDE):
                flat_panel(O, 1.193, sills - bottom - 0.119, 0.036, 0.061, petrol, Z)
                flat_panel(
                    (0, 0, 0.023), 1.176, sills - bottom - 0.145, 0.017, 0.061, c, Z
                )
            handles(w * 0.5 + 0.04, -0.417, sills - 0.196, 1)
            box((w * 0.5 + 0.012, -0.929, sills - 0.158), (0.048, 1.121, 0.049), chrome)
            fold_mirror((x + 0.052, -1.437, sills + 0.016), 1)
            box(
                (w * 0.5 - 0.035, -0.42, bottom - 0.078),
                (0.227, 0.494, 0.091),
                steel,
                0.031,
            )
            box(
                (w * 0.5 - 0.018, -0.422, bottom - 0.027),
                (0.196, 0.428, 0.023),
                seal,
                0.01,
            )
            for u in sides:
                stick(
                    (w * 0.5 - 0.061, -0.427 + u * 0.174, bottom - 0.111),
                    (w * 0.5 - 0.089, -0.439 + u * 0.167, bottom + 0.087),
                    0.026,
                    gun,
                )
            p = (x - 0.103, -1.639, sills + 0.687)
            box(p, (0.119, 0.105, 0.084), orange, 0.039, k=2)
        box(
            (w * 0.217 * t, -0.445, z - 0.251),
            (w * 0.349, 0.186, 0.646),
            leather if kei else navy,
            0.069,
            (-0.094, 0, 0),
            k=2,
        )
        box(
            (w * 0.217 * t, -0.431, z + 0.016),
            (w * 0.281, 0.172, 0.199),
            saddle if kei else petrol,
            0.071,
            k=2,
        )
        xf = t * w * 0.192
        stick(
            (xf - 0.211, -1.723, sills - 0.031),
            (xf + 0.079, -1.689, sills + 0.066),
            0.017,
            iron,
            n=7,
        )
        stick(
            (xf - 0.239, -1.689, sills + 0.041),
            (xf + 0.226, -1.676, sills + 0.11),
            0.016,
            seal,
            n=7,
        )
        socket("Seat" if t < 0 else "Passenger", (w * 0.217 * t, -0.709, sills - 0.132))
    box((0, -1.442, sills - 0.054), (w * 0.896, 0.448, 0.191), slate, 0.076)
    ring(
        (-0.341, -1.196, sills + 0.077),
        0.176,
        0.022,
        seal,
        (0, 0.641, 0.741),
        n=20,
        k=6,
    )
    stick((-0.341, -1.359, sills - 0.109), (-0.341, -1.176, sills + 0.076), 0.047, gun)
    for s in sides:
        stick(
            (-0.341, -1.196, sills + 0.077),
            (-0.341 + 0.176 * s, -1.196, sills + 0.077),
            0.019,
            gun,
        )
    box((0, -1.638, sills - 0.047), (w - 0.147, 0.183, 0.124), c, 0.057)
    box((0, -1.581, z + 0.427), (w + 0.072, 0.342, 0.094), roof, 0.042, k=2)


def short_engine(kei):
    c = PAINT
    w = 1.557 if kei else 1.88
    r = 0.305 if kei else 0.364
    note(ground=0)
    end = 1.954 if kei else 2.563
    running_set(w - 0.197, [-1.065, end - 0.769], r, 0.227, "road" if kei else "dished")
    box((0, (end - 1.871) * 0.5, 0.486), (w - 0.563, end + 1.484, 0.231), iron, 0.049)
    cabover(w, c, ivory if kei else c, "kei" if kei else "post")
    for s in sides:
        x = s * (w * 0.5 - 0.094)
        for y in (-1.065, end - 0.769):
            with at((x, y, r), scale=(s, 1, 1)):
                arch(O, r, 0.347, c)
        box(
            (s * (w * 0.5 - 0.144), end - 1.192, 0.348),
            (0.227, 0.044, 0.331),
            tire,
            rot=(-0.191, 0, 0),
        )
        box(
            (s * (w * 0.5 - 0.133), end - 0.309, 0.327),
            (0.261, 0.044, 0.32),
            tire,
            rot=(-0.079, 0, 0),
        )
    # The forward crash beam is carried on two legs, leaving a real step.
    for s in sides:
        box((s * 0.831 * w * 0.5, -1.536, 0.711), (0.187, 0.219, 0.328), c, 0.049)
    box(
        (0, -1.631, 0.502 if kei else 0.58),
        (w + 0.015, 0.226, 0.202),
        gun if kei else teal,
        0.061,
        k=2,
    )
    socket("Front", (0, -1.75, 0.506 if kei else 0.587))
    if kei:
        box((0, -1.628, 0.827), (1.473, 0.19, 0.461), c, 0.083, k=2)
        flat_panel((0, -1.728, 0.915), 1.436, 0.266, 0.068, 0.044, petrol)
        for j in range(3):
            box((0, -1.764, 0.852 + 0.058 * j), (0.581, 0.041, 0.023), steel)
        for t in sides:
            x = t * 0.528
            flat_panel((x, -1.778, 0.923), 0.327, 0.208, 0.052, 0.036, chrome)
            flat_panel((x, -1.812, 0.918), 0.269, 0.163, 0.036, 0.029, lamp)
            box((x + t * 0.117, -1.837, 0.918), (0.064, 0.027, 0.155), orange)
            for z in row(4, 0.053):
                box((x + z * 0.718, -1.841, 0.91), (0.006, 0.007, 0.122), cream)
        box((0, -1.694, 1.156), (1.342, 0.026, 0.023), ivory)
        box((0, -1.757, 0.516), (0.814, 0.091, 0.119), ink)
        tail_bay(1.614, -0.098, end, 0.774, c, 0.291, insert=honey)
        # Curved cab guard carries long pipes clear of the roof.
        a = -0.132
        path = [
            (-0.715, a, 0.694),
            (-0.715, a, 1.956),
            (-0.69, a, 2.144),
            (-0.573, a, 2.214),
            (0.573, a, 2.214),
            (0.69, a, 2.144),
            (0.715, a, 1.956),
            (0.715, a, 0.694),
        ]
        tube(path, 0.046, pine, n=8)
        for x in row(4, 0.278):
            stick((x, a, 1.825), (x, a, 2.19), 0.024, pine)
        cyl((0, a, 1.826), 0.033, 1.432, pine, X)
        for s in sides:
            cyl((s * 0.602, a, 2.237), 0.056, 0.207, rubber, X)
            socket("Rack_" + ("L" if s == -1 else "R"), (s * 0.602, a, 2.297))
            box((s * 0.839, 0.288, 0.483), (0.163, 0.473, 0.198), pine, 0.039)
            box((s * 0.93, 0.284, 0.489), (0.026, 0.377, 0.087), mint)
            for j in range(2):
                box((s * 0.807, 0.151 + 0.302 * j, 0.633), (0.083, 0.051, 0.183), gun)
        edit(
            "Kei cab-over pressing, separate quarter light, inset headlamp beam and a high pipe rack with padded loading points"
        )
        edit(
            "Tie eyes, small underfloor lockers and an independently hinged hardwood bed"
        )
        socket("Roof", (0, -0.871, 2.076))
    else:
        # Mail van uses a split grille, a scalloped public service livery and a walk-in rear bay.
        box((0, -1.619, 0.856), (w - 0.098, 0.236, 0.464), c, 0.076, k=2)
        flat_panel((0, -1.729, 0.843), 1.062, 0.362, 0.069, 0.12, teal)
        for j in range(5):
            box((0, -1.769, 0.737 + 0.055 * j), (0.811, 0.037, 0.019), ivory)
        for s in sides:
            face_lamp((s * 0.667, -1.73, 0.937), 0.14)
            disk((s * 0.779, -1.687, 0.723), 0.063, 0.094, orange)
        envelope((0, -1.788, 0.841), 0.278, ivory, teal)
        van_box()
    box((0, end - 0.027, 0.486), (w * 0.967, 0.202, 0.124), gun, 0.041)
    for s in sides:
        x = s * (w * 0.5 - 0.126)
        with at((x, end + 0.041, 0.535), scale=0.764 if kei else 1):
            tail_light(O)
    rear_serial((0, end + 0.087, 0.479), "108" if kei else "424", leaf if kei else teal)
    socket("Hitch", (0, end + 0.143, 0.433))


def van_box():
    c = PAINT
    box((0, 1.19, 0.782), (1.817, 2.636, 0.081), iron, 0.039)
    for x in row(2, 1.044):
        box((x, 1.157, 0.664), (0.153, 2.494, 0.187), gun, 0.032)
    planks((0, 1.193, 0.832), (1.72, 2.627, 0.038), board(oak), 8)
    box((0, -0.097, 1.55), (1.81, 0.088, 1.53), c, 0.044)
    press(
        (0, 1.217, 0),
        [
            (2.304, 1.82, 2.622, 0.132),
            (2.359, 1.943, 2.71, 0.178),
            (2.447, 1.862, 2.676, 0.221),
            (2.502, 1.716, 2.584, 0.227),
        ],
        c,
    )
    box((0, 2.479, 0.681), (1.784, 0.143, 0.214), teal, 0.038)
    box((0, 2.515, 2.297), (1.812, 0.087, 0.052), navy, 0.011)
    for s, key in zip(sides, ("L", "R")):
        with at(scale=(s, 1, 1)):
            box((0.885, 1.204, 1.556), (0.114, 2.66, 1.578), c, 0.052, k=2)
            box((0.885, 1.208, 0.857), (0.115, 2.667, 0.19), teal, 0.029)
            box((0.926, 1.192, 1.552), (0.047, 2.636, 0.289), teal, 0.022)
            box((0.926, 1.19, 1.342), (0.049, 2.633, 0.048), red, 0.018)
            with at((0.964, 1.224, 1.578), (0, 0, P / 2)):
                disk(O, 0.434, 0.063, teal, n=26)
                ring((0, -0.039, 0), 0.399, 0.013, ivory, Y, n=24, k=5)
                envelope((0, -0.068, 0.006), 0.528, white, teal)
                for j in range(3):
                    box(
                        (-0.824 + j * 0.068, -0.018, 0.124 - 0.112 * j),
                        (0.689 - 0.151 * j, 0.043, 0.036),
                        ivory,
                    )
            for y in row(4, 0.532):
                box((0.813, 1.214 + y, 1.61), (0.055, 0.079, 1.446), white)
            for z in row(2, 0.482):
                box((0.795, 1.208, 1.551 + z), (0.076, 2.641, 0.078), board(oak))
            box((0.708, 1.186, 2.548), (0.068, 2.593, 0.074), teal)
            for y in (0.163, 2.251):
                box((0.708, y, 2.515), (0.119, 0.136, 0.141), gun)
            box((0.795, 1.51, 2.279), (0.107, 1.55, 0.057), lamp)
            box((0.822, 2.467, 1.53), (0.068, 0.102, 1.481), seal)
        # Pivots are aft of the rear corners so the cargo bay actually opens.
        x = s * 0.832
        with part("Door_" + key, (x, 2.611, 1.578)):
            box((s * 0.407, 2.584, 1.245), (0.799, 0.086, 0.757), c, 0.037, k=2)
            box((s * 0.407, 2.584, 2.186), (0.799, 0.086, 0.202), c, 0.039)
            for t in sides:
                box(
                    (s * 0.407 + 0.344 * t, 2.586, 1.848),
                    (0.116, 0.082, 0.564),
                    c,
                    0.031,
                )
            window(
                (s * 0.407, 2.616, 1.849),
                0.568,
                0.449,
                0.078,
                rot=(-P * 0.5, 0, 0),
                frame=c,
                thick=0.071,
            )
            with at((s * 0.407, 2.631, 1.864), (0, 0, P)):
                box((0, -0.036, -0.502), (0.737, 0.018, 0.126), teal)
                box((s * 0.271, -0.057, -0.693), (0.047, 0.046, 0.244), gun)
                for t in sides:
                    disk((s * 0.271, -0.031, -0.696 + 0.099 * t), 0.036, 0.074, chrome)
                for z in (1.014, 1.311):
                    box(
                        (0, 0.002, -0.651 + 0.469 * (z - 1.014)),
                        (0.421, 0.023, 0.022),
                        steel,
                    )
            for z in (1.156, 2.078):
                cyl((x, 2.611, z), 0.046, 0.223, gun)
                box((s * 0.729, 2.651, z), (0.211, 0.047, 0.073), chrome)
        motion("Door_" + key, "y", [0, 111] if s < 0 else [-111, 0])
        for y in row(2, 1.841):
            socket("Tie_" + key + str(1 if y < 0 else 2), (0.744 * s, 1.19 + y, 0.947))
    for y in row(4, 0.626):
        box((0, 1.201 + y, 2.617), (1.664, 0.071, 0.053), gun)
    socket("Roof", (0, 1.203, 2.644))
    socket("Deck", (0, 1.235, 0.851))
    note(deck_m=[1.46, 2.526], deck_clearance=1.413)
    edit(
        "Removed the solid cargo block. Rebuilt an accessible van interior with a plank floor, cleats, support ribs and opposing rear doors"
    )
    edit(
        "Postal livery with folded-letter mark, separate roof rack, bay lighting and four lashing points"
    )


def painted_apple(p, r=0.145):
    with at(p, scale=r):
        poly(
            [
                (-0.034, 0.53),
                (-0.35, 0.663),
                (-0.669, 0.583),
                (-0.842, 0.308),
                (-0.776, -0.121),
                (-0.511, -0.632),
                (-0.193, -0.788),
                (0.034, -0.703),
                (0.252, -0.78),
                (0.557, -0.631),
                (0.813, -0.096),
                (0.831, 0.255),
                (0.676, 0.555),
                (0.342, 0.651),
            ],
            0,
            0.049,
            red,
            F,
        )
        stick((-0.025, -0.007, 0.403), (0.108, -0.01, 0.887), 0.062, bark, n=6)
        ell((0.383, 0, 0.758), (0.382, 0.061, 0.147), green, (0, -0.432, 0), n=9)
        ell((-0.506, -0.021, 0.237), (0.112, 0.023, 0.167), blush, (0, 0.381, 0), n=8)


def orchard():
    c = PAINT
    bluebell_axles()
    bluebell_cab(c, ivory, brass)
    bluebell_nose()
    note(ground=0)
    # Worn hardwood side racks. The working end swings clear of the planks.
    z = 0.852
    for x in row(2, 1.157):
        box((x, 1.107, 0.69), (0.132, 1.851, 0.186), board(bark))
    planks((0, 1.077, 0.819), (1.708, 1.815, 0.066), board(oak), 8)
    for t, key in zip(sides, ("L", "R")):
        for y in (-1.304, 1.256):
            fender((t * 0.821, y, 0.38), 0.38, 0.391, c, gun, t)
        with at((t * 0.882, -0.431, 0.843), (0, 0, P / 2 * t)):
            disk(O, 0.185, 0.017, ivory, n=24)
            painted_apple((0, -0.018, 0), 0.151)
        x = 0.863 * t
        for j, y in enumerate((0.219, 0.787, 1.906)):
            box((x, y, 1.172), (0.106, 0.109, 0.874 - 0.024 * j), board(wood), 0.018)
            box((x, y, 0.829), (0.147, 0.15, 0.239), gun, 0.017)
            box((x, y, 1.604 - 0.012 * j), (0.116, 0.118, 0.058), brass, 0.009)
            for h in (0.798, 1.212, 1.493):
                bolt((x + 0.062 * t, y, h), 0.019, X, steel)
            if j != 1:
                eyelet = (x + 0.086 * t, y, 0.872)
                ring(eyelet, 0.057, 0.012, iron, X, 12, 5)
                socket("Tie_" + key + ("1" if not j else "2"), eyelet)
        for j, h in enumerate((0.983, 1.222, 1.458)):
            box(
                (t * 0.79, 1.069, h),
                (0.064, 1.861, 0.181),
                board([honey, oak, "d3965a"][j]),
                0.017,
            )
            if t == 1:
                box((0, 0.173, h + 0.005), (1.571, 0.054, 0.162), board(wood))
        beam(
            (x + t * 0.066, 0.226, 0.975),
            (x + t * 0.066, 1.905, 1.431),
            (0.063, 0.042),
            board(oak),
            0.011,
        )
        box((t * 0.786, 2.043, 0.676), (0.202, 0.166, 0.278), c, 0.062)
        with at((t * 0.787, 2.137, 0.704), scale=0.838):
            tail_light(O)
    with part("Tailgate", (0, 2.064, 0.858)):
        for j, h in enumerate((0.987, 1.223, 1.456)):
            box(
                (0, 2.039, h),
                (1.443, 0.061, 0.178),
                board([honey, oak, "d49753"][j]),
                0.012,
            )
        for x in row(2, 1.264):
            box((x, 2.094, 1.212), (0.103, 0.069, 0.691), board(wood), 0.012)
            studs((x, 2.137, 0.977), (x, 2.137, 1.452), 3, 0.022, Y, brass)
            box((x, 2.11, 0.917), (0.112, 0.049, 0.124), gun, 0.012)
            cyl((x, 2.074, 0.863), 0.037, 0.128, iron, X, b=0)
        with at((0, 2.143, 1.231), (0, 0, P)):
            disk(O, 0.253, 0.045, pine, n=24)
            disk((0, -0.026, 0), 0.223, 0.029, cream, n=24)
            painted_apple((0, -0.053, 0), 0.198)
    motion("Tailgate", "x", [-90, 0])
    socket("Deck", (0, 1.116, z))
    note(deck_m=[1.501, 1.796])
    rear_serial((0, 2.12, 0.526), "043", green)
    box((0, 2.027, 0.564), (1.599, 0.149, 0.166), gun)
    for x in row(2, 1.126):
        box((x, 2.027, 0.678), (0.171, 0.137, 0.148), board(bark))
    edit(
        "Sized the orchard rails off the actual opening, added diagonal hardwood bracing, hinge straps and capped stake pockets"
    )
    edit(
        "Farm apple seal on the door and swinging slat tail, cream roof, pressed cab and a rubbed red finish"
    )


def longdeck():
    c = PAINT
    bluebell_axles(1.835, 2.826, False)
    bluebell_cab(c, ivory)
    bluebell_nose()
    note(ground=0)
    for t in sides:
        for y in (-1.304, 1.835):
            if y < 0:
                fender((t * 0.821, y, 0.38), 0.38, 0.391, c, gun, t)
            else:
                with at((t * 0.84, y, 0.38), scale=(t, 1, 1)):
                    arch(O, 0.371, 0.341, c)
                    box((0, 0.468, 0.019), (0.294, 0.058, 0.419), tire, 0.017)
    # Low open bearer with exposed endgrain between two tracks. No fixed rail
    # intrudes above the loading area, so slightly wider loads can overhang.
    for x in row(2, 1.13):
        box((x, 1.364, 0.702), (0.164, 2.501, 0.229), iron)
    planks((0, 1.406, 0.831), (1.497, 2.493, 0.064), board(honey), 7)
    for t, key in zip(sides, ("L", "R")):
        x = 0.834 * t
        box((x, 1.399, 0.811), (0.189, 2.539, 0.077), gun)
        for j, y in enumerate(row(8, 0.301)):
            cyl((x, 1.419 + y, 0.82), 0.042, 0.159, steel, X, n=12)
        for j, y in enumerate(row(5, 0.543)):
            eye = (0.957 * t, 1.417 + y, 0.756)
            ring(eye, 0.059, 0.012, iron, X, 12, 5)
            box((0.927 * t, eye[1], 0.806), (0.096, 0.094, 0.112), c, 0.021)
            socket("Tie_" + key + str(j + 1), eye)
        for y in row(3, 0.318):
            box((0.94 * t, 0.691 + y, 0.789), (0.03, 0.162, 0.044), orange)
        # Side winch and tool bins, below the flat loading plane.
        box((0.741 * t, 0.631, 0.541), (0.313, 0.966, 0.354), c, 0.047)
        box((0.898 * t, 0.621, 0.538), (0.039, 0.841, 0.269), steel, 0.017)
        for z in row(3, 0.063):
            box((0.92 * t, 0.64, z + 0.518), (0.027, 0.693, 0.018), gun)
        box((0.783 * t, 0.151, 1.568), (0.106, 0.124, 1.569), gun, 0.021)
        cyl((0.783 * t, 0.151, 2.398), 0.103, 0.172, orange)
        box((0.759 * t, 2.637, 0.619), (0.315, 0.133, 0.265), gun)
        with at((0.759 * t, 2.726, 0.622), scale=0.886):
            tail_light(O)
    box((0, 0.153, 2.214), (1.645, 0.143, 0.191), gun)
    for j, x in enumerate(row(5, 0.282)):
        box((x, 0.174, 2.223), (0.194, 0.151, 0.112), lamp, 0.037)
    for x in row(5, 0.298):
        box((x, 0.173, 1.477), (0.049, 0.063, 1.283), steel)
    for z in (1.101, 1.907):
        box((0, 0.164, z), (1.552, 0.058, 0.074), gun)
    box((0, 2.551, 0.539), (1.828, 0.222, 0.177), c)
    for s in sides:
        for x in (0.084, 0.465):
            box((x * s, 2.027, 0.729), (0.027, 1.246, 0.168), gun, 0.007)
    # Nested tow channels can slide back from beneath the bed.
    for s, key in zip(sides, ("L", "R")):
        x = s * 0.272
        p = (x, 2.465, 0.707)
        with part("Skid_" + key, p):
            box((x, 1.996, 0.687), (0.343, 1.393, 0.092), steel, 0.032)
            for z in row(6, 0.208):
                box((x, 2.035 + z, 0.743), (0.321, 0.049, 0.037), gun)
            box((x, 2.721, 0.709), (0.351, 0.058, 0.139), gold, 0.019)
        motion("Skid_" + key, "z", [-1.291, 0], "slide")
    rear_serial((0, 2.688, 0.542), "711")
    source.model.info["clearance"] += ["Skid_L", "Skid_R"]
    socket("Deck", (0, 1.424, 0.863))
    note(deck_m=[1.824, 2.424])
    edit(
        "Separated both underfloor tow skids and fitted roller banks. Rebuilt the flatbed on longer frame rails with a cab guard and beacon bar"
    )
    edit(
        "New timber load floor, recessed storage, recessed tie eyes and uninterrupted support for long loads"
    )


def bogger():
    c = PAINT
    note(ground=0)
    running_set(2.102, [-1.304, 1.265], 0.61, 0.497, "mud", orange)
    # Portal axles. Keep the truss, coilovers and ladder frame in view.
    for s in sides:
        x = 0.615 * s
        box((x, 0, 1.172), (0.161, 3.773, 0.156), gun)
        for y in (-1.304, 1.265):
            shock((s * 0.651, y, 0.631), (s * 0.506, y, 1.229), 0.092, gold)
            for t in sides:
                rod = (x, y + t * 0.483, 1.156)
                stick((s * 0.731, y, 0.568), rod, 0.062, gun)
                bolt(rod, 0.113, X, brass)
        box((s * 0.892, -0.057, 0.974), (0.138, 1.326, 0.127), gun)
        for y in row(3, 0.341):
            stick((s * 0.671, y, 1.153), (s * 0.895, y, 0.978), 0.037, gun)
    with at((0, 0, 0.731)):
        bluebell_nose()
        bluebell_cab()
        box((0, 0, 0.566), (1.446, 3.855, 0.196), iron)
        tail_bay(1.945, 0.149, 2.096, 0.87, c, 0.39, insert=wood)
        # Wraparound brush guard, front recovery drum and orange D-rings.
        tube(
            [
                (-0.977, -2.101, 0.646),
                (-0.997, -2.197, 0.656),
                (-0.945, -2.331, 0.971),
                (-0.847, -2.396, 1.168),
                (-0.59, -2.41, 1.193),
                (-0.521, -2.419, 1.381),
                (-0.482, -2.421, 1.457),
                (0.458, -2.421, 1.457),
                (0.526, -2.419, 1.417),
                (0.614, -2.41, 1.193),
                (0.874, -2.396, 1.162),
                (0.95, -2.326, 0.997),
                (0.997, -2.19, 0.67),
                (0.978, -2.087, 0.647),
            ],
            0.044,
            gun,
            n=8,
        )
        box((0, -2.197, 0.49), (1.963, 0.381, 0.187), iron, 0.058)
        for s in sides:
            x = s * 0.716
            stick((x, -2.227, 0.501), (x, -2.406, 1.179), 0.047, gun)
            ring((x, -2.413, 0.482), 0.112, 0.02, orange, Y, n=16)
            for j, y in enumerate((-1.31, 1.246)):
                beam(
                    (s * 0.767, y - 0.483, 0.758),
                    (s * 1.042, y - 0.458, 0.799),
                    0.114,
                    gun,
                )
                beam(
                    (s * 0.767, y + 0.476, 0.758),
                    (s * 1.041, y + 0.474, 0.799),
                    0.114,
                    gun,
                )
                box((s * 1.083, y, 0.82), (0.576, 1.319, 0.103), c, 0.051, k=2)
                for t in sides:
                    box(
                        (s * 1.084, y + t * 0.729, 0.716),
                        (0.56, 0.33, 0.108),
                        c,
                        0.051,
                        (-0.731 * t, 0, 0),
                    )
                box((s * 1.092, y + 0.827, 0.442), (0.417, 0.048, 0.353), rubber)
            face_lamp((0.344 * s, -0.713, 2.281), 0.148, iron)
            box((0.341 * s, -0.597, 2.23), (0.094, 0.356, 0.188), gun)
            for y in (-0.723, -0.111):
                box((s * 0.553, y, 2.091), (0.124, 0.079, 0.244), gun)
        box((0, -0.449, 2.206), (1.427, 0.887, 0.078), iron, 0.039)
        for t in sides:
            tail_light((t * 0.786, 2.104, 0.5))
        box((0, 2.04, 0.461), (1.88, 0.225, 0.191), gun)
        winch((0, -2.344, 0.78), 0.817, 0.141)
        socket("Winch", (0, -2.503, 0.762))
        socket("Hitch", (0, 2.192, 0.449))
        rear_serial((0, 2.176, 0.467), "404", orange)
        tube(
            [
                (0.757, -1.501, 1.124),
                (0.94, -1.452, 1.256),
                (0.967, -1.13, 1.722),
                (0.971, -1.011, 2.082),
                (0.974, -0.933, 2.246),
            ],
            0.074,
            seal,
            n=9,
        )
        cyl((0.971, -0.903, 2.275), 0.116, 0.152, gun)
        cyl((0.971, -0.903, 2.357), 0.139, 0.052, seal)
    note(
        drive="4x4",
        clearance=["Wheel_L1", "Wheel_R1", "Wheel_L2", "Wheel_R2", "Tailgate"],
    )
    source.model.info.pop("ground", None)
    edit(
        "Reworked lifted off-road chassis, portal axles and coilovers, high-cut fenders, intake snorkel and twin rally lamps"
    )
    edit(
        "Welded bull bar with covered return bends, recovery drum, separate tow rings and a deep field-service bed"
    )
