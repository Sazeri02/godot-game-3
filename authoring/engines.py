"""Removable power units. Local Y is the crank line except on the transaxle."""

from refit import *
from motors import *


def stand(w, d):
    for s in sides:
        x = s * (w * 0.5 - 0.052)
        box((x, 0, 0.042), (0.099, d, 0.084), iron, 0.016)
        for t in sides:
            y = t * (d * 0.5 - 0.062)
            box((x, y, 0.031), (0.161, 0.144, 0.062), gun, 0.014)
            cyl((x, y, 0.069), 0.031, 0.077, steel, n=8)
            bolt((x, y, 0.112), 0.021, Z, iron)
            socket(
                "Bolt_" + ("L" if s < 0 else "R") + ("F" if t < 0 else "B"), (x, y, 0)
            )
        box((0, s * d * 0.282, 0.074), (w - 0.04, 0.063, 0.076), gun, 0.016)
    socket("Cradle", O)


def output(length, z):
    # A keyed splined stub in a fixed bearing.
    a = length * 0.5
    p = (0, a, z)
    with at(p):
        lathe(
            O,
            [
                (0.067, -0.031),
                (0.162, -0.023),
                (0.147, 0.055),
                (0.104, 0.095),
                (0.07, 0.098),
            ],
            gun,
            18,
            Y,
            False,
            True,
        )
        for x, y in circle(6):
            bolt((x * 0.114, 0.071, y * 0.114), 0.014, Y)
        with part("OutputShaft"):
            cyl((0, 0.115, 0), 0.056, 0.194, steel, Y, n=14)
            for j in range(8):
                with at(rot=(0, j * T / 8, 0)):
                    box((0, 0.158, 0.056), (0.019, 0.093, 0.012), gun, 0.004)
            cyl((0, 0.212, 0), 0.031, 0.013, ink, Y, n=10)
        motion("OutputShaft", "z")
        socket("Output", (0, 0.206, 0))


def accessory_belt(length, fan=False):
    z = 0.252
    y = -length * 0.5 - 0.069
    # The darker middle band runs between the polished retaining cheeks.
    envelope = []
    for name, x, h, r in (
        ("Crank", 0, z, 0.111),
        ("Pump", -0.171, 0.391, 0.066),
        ("Dynamo", 0.162, 0.398, 0.074),
    ):
        envelope.extend(
            (x + u * (r + 0.0147), h + v * (r + 0.0147)) for u, v in circle(42)
        )
        cyl((x, y + 0.107, h), r * 1.13, 0.135, gun, Y, n=14)
        with part(name, (x, y, h)):
            disk((x, y, h), r, 0.052, iron, n=18)
            for u in (-0.029, 0.029):
                disk((x, y + u, h), r + 0.007, 0.013, steel, n=18)
            disk((x, y - 0.039, h), r * 0.776, 0.026, gun, n=16)
            bolt((x, y - 0.061, h), r * 0.324, F, brass)
            for a, b in circle(5):
                disk(
                    (x + r * 0.546 * a, y - 0.053, h + r * 0.534 * b),
                    r * 0.094,
                    0.012,
                    ink,
                    n=7,
                )
        motion(name, "z")

    # Tangents to the belt train.
    def outer_chain(points):
        chain = []
        for p in points:
            while len(chain) > 1:
                a, b = chain[-2:]
                if (b[0] - a[0]) * (p[1] - a[1]) > (p[0] - a[0]) * (b[1] - a[1]):
                    break
                chain.pop()
            chain.append(p)
        return chain[:-1]

    profile = outer_chain(sorted(envelope)) + outer_chain(
        sorted(envelope, reverse=True)
    )
    with at((0, y, 0)):
        tube([(x, 0, h) for x, h in profile], 0.012, rubber, n=6, loop=True)
    if fan:
        with reopen("Crank"):
            with at((0, y - 0.096, z)):
                disk(O, 0.051, 0.111, steel, n=12)
                for j in range(5):
                    with at(rot=(0, T * j / 5, 0)):
                        with at((0.011, -0.011, 0.128), (0, 0.172, 0.317)):
                            flat_panel(O, 0.083, 0.184, 0.024, 0.032, ivory)
                bolt((0, -0.062, 0), 0.031, F, gun)
            socket("Fan", (0, y - 0.148, z))


def heat_sink(p, length, diameter, c, axis=Y, n=8):
    with at(p, axes(axis)):
        cyl(O, diameter * 0.397, length, gun, n=14)
        for z in row(n, length / n):
            cyl((0, 0, z), diameter * 0.492, 0.38 * length / n, c, n=16, b=0.004)
        for s in sides:
            cyl((0, 0, length * 0.5 * s), diameter * 0.447, 0.021, steel, n=16)


def block(i):
    # The small straight-three and the four have different intake and cooling systems.
    c = [red, "386ca6", pine, "da6531", gold][i]
    num = [3, 4, 6, 4, 1][i]
    step = 0.148
    length = 0.155 + num * step
    stand(0.463, length + 0.019)
    press(
        O,
        [
            (0.083, 0.287, length * 0.779, 0.063),
            (0.108, 0.339, length * 0.798, 0.053),
            (0.207, 0.374, length, 0.072),
            (0.372, 0.366, length, 0.054),
        ],
        iron,
    )
    box((0, 0, 0.341), (0.379, length, 0.127), gun, 0.033)
    box((0, 0, 0.171), (0.391, length * 0.921, 0.048), gun, 0.017)
    for s in sides:
        for y in row(num, step):
            box((s * 0.181, y, 0.284), (0.041, 0.108, 0.164), iron, 0.018)
            bolt((s * 0.201, y, 0.268), 0.021, X, steel)
        for y in (-0.316 * length, 0.316 * length):
            beam((s * 0.21, y, 0.069), (s * 0.132, y, 0.211), (0.074, 0.055), gun)
    output(length, 0.252)
    accessory_belt(length, i in (0, 2))
    for t in ([0] if i < 3 else [-1, 1]):
        angle = 0.673 if i == 3 else 1.412 if i == 4 else 0
        with at((0, 0, 0.314), (0, t * angle, 0)):
            for j, y in enumerate(row(num, step)):
                cyl((0, y, 0.101), 0.092, 0.219, steel, n=12)
                if i == 4:
                    for z in row(6, 0.029):
                        cyl((0, y, 0.154 + z), 0.131, 0.016, gun, n=12)
                else:
                    for z in (0.139, 0.171):
                        cyl((0, y, z), 0.096, 0.022, iron, n=10)
            box((0, 0, 0.221), (0.278, length - 0.049, 0.103), steel, 0.021)
            box((0, 0, 0.261), (0.293, length - 0.056, 0.021), rubber, 0.008)
            press(
                O,
                [
                    (0.261, 0.284, length - 0.055, 0.033),
                    (0.284, 0.291, length - 0.042, 0.046),
                    (0.341, 0.242, length - 0.071, 0.039),
                    (0.366, 0.17, length - 0.114, 0.063),
                ],
                c,
            )
            for x in (-0.072, 0, 0.072):
                box((x, 0, 0.366), (0.014, length - 0.163, 0.017), chrome, 0.006)
            for s in sides:
                for y in row(num, step):
                    bolt((s * 0.115, y, 0.342), 0.011, Z, steel)
            if t <= 0 and i != 4:
                cyl((0.029, -length * 0.5 + 0.133, 0.376), 0.046, 0.045, ink, n=10)
                cyl((0.029, -length * 0.5 + 0.133, 0.404), 0.037, 0.022, gold, n=8)
            for j, y in enumerate(row(num, step)):
                side = t if t else -1
                # Spark leads or copper injector feeds.
                if i == 2:
                    cyl((0.121, y, 0.317), 0.019, 0.099, brass, n=8)
                    tube(
                        [
                            (0.121, y, 0.368),
                            (0.153, y, 0.412),
                            (0.203, y, 0.399),
                            (0.225, y, 0.282),
                        ],
                        0.009,
                        copper,
                        n=6,
                    )
                else:
                    disk((side * 0.132, y, 0.303), 0.023, 0.084, ivory, X, n=10)
                    tube(
                        [
                            (side * 0.15, y, 0.303),
                            (side * 0.187, y, 0.317),
                            (side * (0.183 + 0.012 * j), y, 0.253),
                            (side * (0.181 + 0.012 * j), length * 0.311, 0.184),
                            (side * 0.102, length * 0.35, 0.137),
                        ],
                        0.01,
                        ink,
                        n=6,
                    )
            if i == 4:
                cyl((0, -0.093, 0.286), 0.024, 0.171, ivory, Y, n=8)
                tube(
                    [
                        (0, -0.172, 0.286),
                        (0.027, -0.179, 0.321),
                        (0.076, -0.156, 0.312),
                        (0.116, -0.112, 0.106),
                    ],
                    0.013,
                    ink,
                )
        side = t or -1
        offset = 0.459 if t else 0.321
        for y in row(num, step):
            start = 0.251 if t else 0.136
            top = 0.438 if t else 0.52
            outer = offset + 0.035
            curve = [
                (side * start, y, top),
                (side * (start + 0.051), y, top + 0.018),
                (side * (outer - 0.012), y, top - 0.011),
                (side * outer, y, top - 0.114),
                (side * (outer - 0.055), y + 0.019, 0.229),
                (side * offset, y + 0.032, 0.178),
            ]
            if i == 4:
                curve = [
                    (side * 0.196, 0, 0.314),
                    (side * 0.36, 0.067, 0.224),
                    (side * 0.387, 0.101, 0.14),
                    (side * 0.291, 0.137, 0.157),
                ]
            tube(curve, 0.028 if i != 4 else 0.032, steel if i == 2 else chrome, n=9)
        outlet = 0.307 if i == 4 else offset
        cyl((side * outlet, 0.071, 0.179), 0.045, length + 0.109, chrome, Y, 0.009, 12)
        disk((side * outlet, length * 0.5 + 0.13, 0.179), 0.034, 0.016, ink, n=12)
        socket(
            "Exhaust_" + ("L" if side < 0 else "R"),
            (side * outlet, length * 0.5 + 0.139, 0.179),
        )
    # Each power family has its own load-bearing shape above the common cradle.
    if i == 0:
        tube(
            [
                (0.091, 0.121, 0.508),
                (0.193, 0.125, 0.512),
                (0.297, 0.099, 0.523),
                (0.297, -0.059, 0.591),
            ],
            0.042,
            gun,
        )
        with at((0.312, -0.071, 0.622)):
            cyl(O, 0.116, 0.146, ivory, n=18)
            cyl((0, 0, 0.072), 0.139, 0.034, red, n=18)
            cyl((0, 0, -0.071), 0.139, 0.033, gun, n=18)
            bolt((0, 0, 0.097), 0.023, Z, brass)
            for a, b in circle(13):
                cyl((0.115 * a, 0.115 * b, 0), 0.011, 0.13, oak, n=6)
        cyl((0.243, 0.169, 0.32), 0.069, 0.202, orange, n=12)
    if i == 1:
        for j, y in enumerate(row(4, step)):
            tube(
                [
                    (0.115, y, 0.512),
                    (0.175, y, 0.539),
                    (0.243, y, 0.588),
                    (0.286, y, 0.643),
                ],
                0.041,
                steel,
            )
            lathe(
                (0.286, y, 0.625),
                [
                    (0.042, 0),
                    (0.052, 0.053),
                    (0.073, 0.067),
                    (0.071, 0.083),
                    (0.048, 0.078),
                    (0.037, 0.012),
                ],
                brass,
                14,
                Z,
                False,
                True,
            )
            cyl((0.286, y, 0.677), 0.045, 0.006, ink, n=12)
        heat_sink((0.234, 0.093, 0.329), 0.371, 0.157, steel)
    if i == 2:
        for x in (0, 0.102):
            cyl((0.227 + x, 0, 0.483), 0.019, length - 0.054, copper, Y, n=8)
        tube(
            [
                (0.079, 0.412, 0.603),
                (0.264, 0.433, 0.629),
                (0.398, 0.409, 0.623),
                (0.411, 0.256, 0.537),
                (0.411, -0.154, 0.527),
            ],
            0.047,
            iron,
            n=9,
        )
        with at((0.346, -0.229, 0.56)):
            path = []
            for k in range(24):
                t = k / 23
                a = t * 1.878 * P - 0.67
                rad = 0.151 - 0.091 * t
                path.append((rad * cos(a), 0, rad * sin(a)))
            tube(path, 0.052, steel, n=9)
            cyl(O, 0.109, 0.227, gun, Y, n=16)
            disk((0, -0.11, 0), 0.084, 0.024, ink, n=16)
            ring((0, -0.124, 0), 0.091, 0.018, chrome, Y, n=16, k=6)
            for j in range(9):
                with at(rot=(0, j * T / 9, 0)):
                    box(
                        (0, -0.127, 0.047),
                        (0.02, 0.032, 0.063),
                        steel,
                        0.009,
                        (0, 0.292, 0),
                    )
        heat_sink((0.34, 0.171, 0.341), 0.381, 0.211, gun)
        for y in row(6, 0.143):
            beam((0.146, y, 0.397), (0.278, y, 0.443), 0.046, iron)
    if i == 3:
        box((0, 0, 0.531), (0.326, 0.539, 0.084), iron, 0.018)
        for x in (-0.061, 0.061):
            cyl((x, 0, 0.628), 0.109, 0.506, chrome, Y, n=16)
        for y in row(5, 0.081):
            box((0, y, 0.654), (0.342, 0.042, 0.159), steel, 0.014)
        press(
            O,
            [
                (0.697, 0.212, 0.311, 0.033),
                (0.761, 0.382, 0.395, 0.079),
                (0.872, 0.393, 0.423, 0.058),
                (0.891, 0.304, 0.343, 0.073),
            ],
            chrome,
        )
        for x in row(3, 0.114):
            disk((x, -0.223, 0.819), 0.056, 0.099, iron, n=14)
            disk((x, -0.275, 0.819), 0.044, 0.014, cherry, n=14)
            stick(
                (x - 0.042, -0.29, 0.819), (x + 0.042, -0.29, 0.819), 0.006, brass, n=6
            )
        disk((0, -0.307, 0.634), 0.074, 0.132, iron, n=14)
        y = -length * 0.5 - 0.173
        disk(
            (0, (y + 0.029 - 0.356) * 0.5, 0.634),
            0.037,
            -0.356 - y - 0.029,
            steel,
            n=14,
        )
        with reopen("Crank"):
            disk((0, y + 0.053, 0.252), 0.037, 0.077, gun, n=12)
            disk((0, y, 0.252), 0.071, 0.047, steel, n=16)
            bolt((0, y - 0.032, 0.252), 0.026, F, brass)
        with part("Blower", (0, y, 0.634)):
            disk((0, y, 0.634), 0.071, 0.046, steel, n=16)
            disk((0, y - 0.025, 0.634), 0.047, 0.012, gun, n=14)
            bolt((0, y - 0.036, 0.634), 0.019, F, brass)
        motion("Blower", "z")
        belt = []
        for z0, rot in ((0.634, 0), (0.252, T / 2)):
            for j in range(13):
                a = rot + T / 2 * j / 12
                belt.append((0.086 * cos(a), y, z0 + 0.086 * sin(a)))
        tube(belt, 0.011, rubber, n=6, loop=True)
    if i == 4:
        cyl((0, 0.037, 0.48), 0.072, 0.186, gun)
        lathe(
            (0, 0.037, 0.557),
            [(0.131, 0), (0.156, 0.032), (0.148, 0.067), (0.049, 0.098)],
            gold,
            n=16,
        )
        ring((0, 0.037, 0.582), 0.15, 0.014, steel, Z, 18, 6)
        for s in sides:
            tube(
                [
                    (s * 0.14, 0.09, 0.326),
                    (s * 0.162, 0.131, 0.477),
                    (s * 0.071, 0.112, 0.505),
                    (0, 0.058, 0.511),
                ],
                0.029,
                steel,
            )
    note(
        cylinders=num * (1 if i < 3 else 2),
        drive_ratios={
            "Crank": {
                "Pump": 0.111 / 0.066,
                "Dynamo": 0.111 / 0.074,
                "OutputShaft": 1.0,
                **({"Blower": 1.0} if i == 3 else {}),
            }
        },
        clearance=["OutputShaft", "Crank", "Pump", "Dynamo"]
        + (["Blower"] if i == 3 else []),
    )
    edit(
        [
            "Three-branch manifold, pleated red air cleaner and coupled engine fan around a short stamped pan",
            "Open brass velocity stacks and a finned oil cooler along the four-cylinder head. Belt wheels and splined output use separate pivots",
            "Six individual copper injector returns, a spiral turbo inlet with an impeller and a braced intercooler",
            "Twin blower rotors under a flared three-butterfly scoop, V-shaped plug banks and swept headers ending at individual exhaust sockets",
            "Opposed cooling rings, high mushroom filter, twin plug leads, split induction tubes and short polished exhaust primaries",
        ][i]
    )


def rotary():
    # Two oval housings, a pair of exhaust ports, and an inspection rotor.
    stand(0.513, 0.561)
    for s in sides:
        box((s * 0.136, 0, 0.139), (0.064, 0.522, 0.147), gun, 0.016)
        for t in sides:
            y = s * 0.119
            beam((t * 0.238, y, 0.067), (t * 0.169, y, 0.281), (0.066, 0.089), iron)
    for j, y in enumerate([-0.239, -0.116, 0, 0.116, 0.239]):
        plate = j % 2 == 0
        with at((0, y, 0.346), axes(F), 1.035 if plate else 1):
            press(
                O,
                (
                    [
                        (-0.03, 0.56, 0.402, 0.193),
                        (-0.019, 0.592, 0.434, 0.211),
                        (0.018, 0.592, 0.434, 0.211),
                        (0.026, 0.561, 0.401, 0.187),
                    ]
                    if plate
                    else [(-0.102, 0.56, 0.407, 0.188), (0.102, 0.56, 0.407, 0.188)]
                ),
                steel if plate else "417ead",
            )
        if plate:
            continue
        for t in sides:
            a = t * 0.044
            cyl((-0.276, y + a, 0.347), 0.021, 0.154, ivory, X, n=8)
            tube(
                [
                    (-0.337, y + a, 0.347),
                    (-0.364, y + a, 0.356),
                    (-0.369, y + a, 0.472),
                    (-0.291, y + a, 0.561),
                    (-0.139, 0.179, 0.587),
                ],
                0.01,
                ink,
                n=7,
            )
        tube(
            [
                (0.191, y, 0.222),
                (0.306, y, 0.207),
                (0.372, y, 0.146),
                (0.38, y + 0.074, 0.119),
                (0.38, y + 0.176, 0.119),
            ],
            0.034,
            steel,
            n=9,
        )
        tube(
            [
                (0.123, y, 0.453),
                (0.254, y, 0.514),
                (0.236, y, 0.636),
                (0.183, y, 0.654),
                (0.043, y, 0.653),
            ],
            0.047,
            gun,
            n=9,
        )
    cyl((0.38, 0.201, 0.119), 0.054, 0.468, chrome, Y)
    disk((0.38, 0.437, 0.119), 0.038, 0.016, ink, n=12)
    socket("Exhaust", (0.38, 0.445, 0.119))
    flat_panel((-0.031, -0.003, 0.658), 0.238, 0.356, 0.107, 0.068, sky, Z)
    for x in row(4, 0.041):
        box((x - 0.035, 0, 0.712), (0.012, 0.233, 0.014), chrome, 0.005)
    for s in sides:
        for y in (-0.17, 0.167):
            beam((s * 0.041, y, 0.526), (s * 0.089, y, 0.658), (0.064, 0.046), gun)
    output(0.529, 0.346)
    with at((0, -0.275, 0.346)):
        disk(O, 0.195, 0.023, iron, n=24)
        ring((0, -0.024, 0), 0.181, 0.012, chrome, Y, 24, 6)
        for u, v in circle(10):
            bolt((u * 0.27, -0.004, v * 0.172), 0.014, F, brass)
        with part("Rotor"):
            line = []
            for j in range(3):
                a = j * T / 3
                p = lambda t: (0.159 * sin(t), 0.159 * cos(t))
                x, z = p(a + 2 * T / 3)
                X0, Z0 = p(a)
                for k in range(10):
                    t = k * 0.1
                    b = 0.159 * T / 3 * (1 - t) * t
                    line.append(
                        (
                            x * t + X0 * (1 - t) + b * sin(a - T / 6) * 0.63,
                            z * t + Z0 * (1 - t) + b * cos(a - T / 6) * 0.63,
                        )
                    )
            poly(line, 0.046, 0.048, brass, F)
            disk((0, -0.081, 0), 0.067, 0.036, steel)
            bolt((0, -0.105, 0), 0.033, F, iron)
            for j in range(3):
                disk(
                    (0.108 * sin(j * T / 3), -0.073, 0.108 * cos(j * T / 3)),
                    0.016,
                    0.011,
                    iron,
                    n=8,
                )
    motion("Rotor", "z")
    note(clearance=["Rotor", "OutputShaft"])
    edit(
        "Twin cast oval rotor chambers, four ceramic plugs, swept intake runners and a rounded triangular rotor visible through the open front cover"
    )


def e_axle():
    stand(0.778, 0.482)
    for s in sides:
        box((s * 0.296, 0, 0.146), (0.099, 0.342, 0.143), iron)
        x = s * 0.394
        suffix = "L" if s < 0 else "R"
        with at((x, 0, 0.329), axes((s, 0, 0))):
            lathe(
                O,
                [
                    (0.169, -0.092),
                    (0.202, -0.053),
                    (0.203, -0.008),
                    (0.19, 0.025),
                    (0.142, 0.042),
                    (0.071, 0.114),
                    (0.062, 0.114),
                    (0.06, 0.005),
                ],
                teal,
                24,
                Z,
                False,
                True,
            )
            for a, b in circle(8):
                bolt((a * 0.165, b * 0.165, 0.041), 0.015, Z, chrome)
            ring((0, 0, 0.032), 0.177, 0.009, steel, Z, 24, 5)
            with part("OutputShaft_" + suffix):
                cyl((0, 0, 0.145), 0.044, 0.152, chrome, n=12)
                cyl((0, 0, 0.186), 0.076, 0.085, gun, n=16)
                for j in range(5):
                    ring(
                        (0, 0, 0.133 + 0.016 * j),
                        0.063 + j * 0.004,
                        0.011,
                        rubber,
                        Z,
                        14,
                        5,
                    )
                cyl((0, 0, 0.247), 0.077, 0.039, steel, n=14)
                for a, b in circle(6):
                    bolt((a * 0.055, b * 0.055, 0.276), 0.011, Z, gun)
                socket("Joint_" + suffix, (0, 0, 0.267))
        motion("OutputShaft_" + suffix, "x")
    cyl((0, 0, 0.329), 0.197, 0.688, iron, X, n=22)
    for j, x in enumerate(row(17, 0.038)):
        cyl(
            (x, 0, 0.329),
            0.226 if abs(x) < 0.296 else 0.237,
            0.014 if 0 < j < 16 else 0.028,
            steel if j % 4 == 0 else gun,
            X,
            0.003,
            20,
        )
    press(
        (0.078, 0.045, 0),
        [
            (0.506, 0.39, 0.349, 0.036),
            (0.612, 0.401, 0.362, 0.039),
            (0.649, 0.368, 0.341, 0.042),
        ],
        "397e7b",
    )
    gasket((0.078, 0.045, 0.616), 0.396, 0.355, 0.041, 0.01, iron, Z)
    for y in row(4, 0.045):
        box((0.071, y + 0.113, 0.649), (0.26, 0.012, 0.012), chrome, 0.005)
    # Three phase orange service loops.
    for j, x in enumerate(row(3, 0.093)):
        x += 0.078
        for y, z in ((-0.149, 0.583), (-0.218, 0.321)):
            cyl((x, y, z), 0.029, 0.069, ink, Y, n=10)
            cyl((x, y - 0.034, z), 0.024, 0.03, steel, Y, n=10)
        tube(
            [
                (x, -0.183, 0.583),
                (x, -0.247, 0.582),
                (x, -0.311, 0.522),
                (x, -0.313, 0.382),
                (x, -0.28, 0.324),
                (x, -0.237, 0.321),
            ],
            0.018,
            orange,
            n=7,
        )
    with at((0.078, -0.053, 0.646)):
        poly([(-0.061, -0.036), (0.061, -0.036), (0, 0.069)], 0.006, 0.008, gold)
        stamp(
            O,
            [
                (-0.002, 0.037, 0.012),
                (-0.015, 0.008, 0.012),
                (0.015, 0.003, 0.012),
                (0.001, -0.022, 0.012),
            ],
            ink,
            0.007,
            Z,
        )
    socket("Output", (0.658, 0, 0.329))
    socket("Supply", (0.076, 0.236, 0.569))
    note(clearance=["OutputShaft_L", "OutputShaft_R"])
    edit(
        "Transverse fin pack, two independent driveshafts with rubber joint boots and three orange phase leads from the sealed inverter"
    )


def fuel_cell():
    stand(0.607, 0.797)
    for y in row(18, 0.035):
        flat_panel((0, y, 0.339), 0.516, 0.432, 0.03, 0.047, iron)
        if y > 0.21 or y < -0.21:
            flat_panel((0, y, 0.338), 0.528, 0.443, 0.009, 0.047, gun)
    for s in sides:
        y = 0.365 * s
        flat_panel((0, y, 0.342), 0.572, 0.491, 0.087, 0.063, "65b896")
        gasket((0, y - s * 0.042, 0.342), 0.544, 0.466, 0.072, 0.011, gun)
        for t in sides:
            for z in (0.167, 0.518):
                cyl((t * 0.208, 0, z), 0.016, 0.87, steel, Y, n=9)
                bolt((t * 0.208, s * 0.437, z), 0.028, Y, gun)
            x = t * 0.286
            cyl((x, y, 0.366), 0.026, 0.278, iron, n=10)
            tube([(t * 0.212, y, 0.52), (x, y, 0.535), (x, y, 0.484)], 0.027, steel)
            cyl((x, 0, 0.244), 0.026, 0.743, tire, Y, n=10)
            for u in (-0.282, 0.282):
                cyl((x, u, 0.244), 0.033, 0.045, brass, Y, n=10)
        x = s * 0.119
        tube(
            [
                (x, -0.273, 0.506),
                (x, -0.259, 0.616),
                (x, -0.198, 0.674),
                (x, 0.197, 0.674),
                (x, 0.259, 0.616),
                (x, 0.273, 0.516),
            ],
            0.024,
            gun if s == 1 else orange,
            n=8,
        )
        cyl((x, -0.435, 0.377), 0.051, 0.134, brass, Y, n=10)
        disk((x, -0.496, 0.377), 0.033, 0.078, chrome, Y, n=12)
        key = "Valve_" + ("L" if s < 0 else "R")
        with part(key, (x, -0.561, 0.377)):
            disk((x, -0.561, 0.377), 0.032, 0.044, brass, n=10)
            ring((x, -0.561, 0.377), 0.077, 0.013, blue if s == 1 else cherry, Y, 16, 6)
            for a, b in circle(3):
                stick(
                    (x, -0.561, 0.377),
                    (x + a * 0.076, -0.561, 0.377 + b * 0.076),
                    0.009,
                    brass,
                    n=6,
                )
        motion(key, "z", [-135, 135])
    box((0, 0.439, 0.363), (0.292, 0.118, 0.201), pine, 0.037)
    for s in sides:
        cyl((s * 0.085, 0.512, 0.358), 0.046, 0.073, iron, Y, n=10)
        disk((s * 0.085, 0.553, 0.358), 0.029, 0.016, brass, Y, n=10)
        socket(
            "Bus_" + ("Positive" if s > 0 else "Negative"), (s * 0.085, 0.562, 0.358)
        )
    socket("Output", (0, 0.527, 0.358))
    gauge((0, -0.437, 0.543), 0.076)
    note(clearance=["Valve_L", "Valve_R"])
    edit(
        "Thinner separator stack on clamped aluminium tie rods, a pair of isolated outlet terminals and two operable stop valves flanking the pressure gauge"
    )


def steam():
    stand(0.46, 0.714)
    z = 0.262
    radius = 0.066
    stroke = 0.224
    for s in sides:
        y = s * 0.231
        beam((-0.195, y, 0.091), (-0.112, y, 0.592), (0.061, 0.055), pine)
        beam((0.195, y, 0.091), (0.112, y, 0.592), (0.061, 0.055), pine)
        box((0, y, 0.563), (0.36, 0.05, 0.042), brass)
        box((0, y, 0.163), (0.197, 0.068, 0.128), pine)
        lathe(
            (0, y, z),
            [
                (0.035, -0.043),
                (0.067, -0.043),
                (0.078, -0.019),
                (0.078, 0.019),
                (0.065, 0.046),
                (0.035, 0.046),
            ],
            brass,
            18,
            Y,
            False,
            True,
        )
        for x in (-0.057, 0.057):
            bolt((x, y, 0.257), 0.01, Y, iron)
        y = s * 0.112
        lathe(
            (0, y, 0.586),
            [
                (0.049, -0.037),
                (0.087, -0.037),
                (0.096, -0.013),
                (0.096, 0.196),
                (0.082, 0.213),
                (0.049, 0.213),
            ],
            copper,
            18,
            Z,
            False,
            True,
        )
        for high in (0, 0.172):
            if high:
                cyl((0, y, 0.589 + high), 0.106, 0.029, brass, n=16)
            else:
                lathe(
                    (0, y, 0.589),
                    [
                        (0.05, -0.0145),
                        (0.106, -0.0145),
                        (0.106, 0.0145),
                        (0.05, 0.0145),
                    ],
                    brass,
                    16,
                    Z,
                    False,
                    True,
                )
            for a, b in circle(6):
                bolt((0.084 * a, y + 0.084 * b, 0.78 if high else 0.566), 0.012, Z, gun)
        cyl((0, y, 0.799), 0.056, 0.034, gun, n=12)
        tube(
            [
                (0, y, 0.761),
                (-0.103, y, 0.753),
                (-0.145, y, 0.713),
                (-0.147, y, 0.622),
                (-0.164, y, 0.586),
            ],
            0.02,
            brass,
            n=8,
        )
    tube(
        [
            (0, -0.112, 0.811),
            (0, -0.112, 0.87),
            (0, -0.068, 0.911),
            (0, 0.068, 0.911),
            (0, 0.112, 0.871),
            (0, 0.112, 0.818),
        ],
        0.021,
        brass,
        n=9,
    )
    gauge((0, -0.229, 0.721), 0.069)
    cyl((0.138, 0.106, 0.745), 0.026, 0.359, brass, n=9)
    cyl((0.138, 0.106, 0.912), 0.041, 0.057, copper, n=12)
    tube(
        [(0.044, 0.112, 0.684), (0.106, 0.112, 0.685), (0.143, 0.111, 0.708)],
        0.023,
        brass,
    )
    socket("Whistle", (0.138, 0.106, 0.951))
    # The flywheel rim is part of the crank assembly.
    with part("Crank", (0, 0, z)):
        lathe(
            (0, -0.431, z),
            [
                (0.188, -0.033),
                (0.203, -0.041),
                (0.237, -0.041),
                (0.248, -0.03),
                (0.248, 0.028),
                (0.237, 0.039),
                (0.206, 0.038),
                (0.188, 0.028),
            ],
            cherry,
            32,
            Y,
            False,
            True,
        )
        ring((0, -0.471, z), 0.223, 0.006, brass, Y, 32, 6)
        for j in range(6):
            with at((0, -0.431, z), (0, T * j / 6, 0)):
                beam((0, 0, 0.023), (0.016, 0, 0.204), (0.025, 0.043), red, 0.009)
        disk((0, -0.436, z), 0.049, 0.137, red, n=16)
        bolt((0, -0.514, z), 0.031, F, brass)
        for y in (-0.303, 0, 0.277):
            cyl(
                (0, y, z),
                0.026,
                0.271 if y < 0 else 0.185 if y else 0.112,
                steel,
                Y,
                n=12,
            )
        for s in sides:
            y = s * 0.112
            for t in sides:
                yy = y + t * 0.058
                beam(
                    (0, yy, z - s * 0.047),
                    (0, yy, z + s * radius),
                    (0.067, 0.028),
                    gun,
                    0.013,
                )
                disk((0, yy, z - s * 0.048), 0.04, 0.028, gun, n=10)
            cyl((0, y, z + s * radius), 0.017, 0.143, chrome, Y, n=12)
            socket("Pin_" + ("A" if s > 0 else "B"), (0, y, z + s * radius))
        cyl((0, 0.366, z), 0.051, 0.067, chrome, Y, n=12)
        socket("Output", (0, 0.397, z))
    motion("Crank", "z")
    links = []
    for s in sides:
        y = 0.112 * s
        pin = z + s * radius
        top = pin + stroke
        suffix = "A" if s > 0 else "B"
        rod = "Rod_" + suffix
        ram = "Ram_" + suffix
        with part(rod, (0, y, pin)):
            beam((0, y, pin), (0, y, top), (0.038, 0.029), steel, 0.009)
            for u in (pin, top):
                disk((0, y, u), 0.031, 0.05, brass, n=12)
                bolt((0, y - 0.025, u), 0.014, F, iron)
        with part(ram, (0, y, top)):
            disk((0, y, top), 0.024, 0.063, gun, n=12)
            cyl((0, y, top + 0.091), 0.018, 0.186, chrome, n=10)
        links.append(dict(pin="Pin_" + suffix, rod=rod, ram=ram, length=stroke))
    note(clearance=["Crank"], linkage=dict(driver="Crank", links=links))
    edit(
        "Steam twin on an open A-frame with offset throws, sliding piston rods, whistle, crossover and red flywheel. The two rods follow the crank pins in Godot"
    )


def turbine():
    stand(0.509, 0.718)
    z = 0.348
    # Thin intake rolled back over the aluminium liner. All blades are recessed.
    with at((0, 0, z)):
        lathe(
            O,
            [
                (0.249, -0.404),
                (0.264, -0.385),
                (0.263, -0.327),
                (0.248, -0.225),
                (0.221, -0.092),
                (0.213, 0.094),
                (0.16, 0.223),
                (0.145, 0.38),
                (0.119, 0.423),
                (0.1, 0.41),
                (0.126, 0.192),
                (0.165, -0.129),
                (0.209, -0.355),
                (0.214, -0.404),
            ],
            iron,
            28,
            Y,
            False,
            True,
        )
        lathe(
            O,
            [
                (0.213, -0.405),
                (0.218, -0.424),
                (0.232, -0.435),
                (0.254, -0.422),
                (0.272, -0.396),
                (0.281, -0.333),
                (0.277, -0.315),
                (0.252, -0.289),
            ],
            coral,
            32,
            Y,
            False,
            True,
        )
        for y, r in [
            (-0.319, 0.276),
            (-0.131, 0.239),
            (0.085, 0.22),
            (0.257, 0.166),
            (0.39, 0.147),
        ]:
            ring((0, y, 0), r, 0.012, steel, Y, 24, 7)
        lathe(
            O,
            [(0.27, -0.31), (0.243, -0.133), (0.235, -0.133), (0.25, -0.308)],
            "c85238",
            28,
            Y,
            False,
            True,
        )
        for j in range(10):
            with at(rot=(0, j * T / 10, 0)):
                cyl((0, 0.102, 0.203), 0.045, 0.327, gun, Y, 0.017, 12, 0.036)
                for u in (-0.041, 0.219):
                    ring(
                        (0, u, 0.203), 0.044 if u < 0 else 0.038, 0.007, brass, Y, 12, 5
                    )
                tube(
                    [
                        (0, -0.183, 0.243),
                        (0.007, -0.122, 0.269),
                        (0.007, -0.061, 0.267),
                        (0, 0.076, 0.245),
                    ],
                    0.009,
                    copper,
                    n=6,
                )
                beam((0, 0.208, 0.192), (0, 0.318, 0.14), (0.023, 0.035), steel, 0.006)
        disk((0, 0.099, 0), 0.188, 0.041, ink, n=20)
        for u, v in circle(7):
            bolt((u * 0.122, 0.121, v * 0.122), 0.011, Y, steel)
        with part("Fan_Rotor"):
            lathe(
                O,
                [
                    (0.019, -0.431),
                    (0.048, -0.393),
                    (0.068, -0.348),
                    (0.076, -0.251),
                    (0.034, -0.177),
                ],
                steel,
                18,
                Y,
            )
            for j in range(13):
                with at(rot=(0, T * j / 13, 0)):
                    profiles = []
                    for zz, w, ang, xx in [
                        (0.053, 0.039, 0.8, 0),
                        (0.116, 0.066, 0.52, 0.011),
                        (0.163, 0.069, 0.28, 0.035),
                        (0.178, 0.056, 0.21, 0.041),
                    ]:
                        profiles.append(
                            [
                                (
                                    xx + cos(ang) * x + sin(ang) * y,
                                    -0.338 + cos(ang) * y - sin(ang) * x,
                                    zz,
                                )
                                for x, y in rim(w, 0.014, 0.006, 2)
                            ]
                        )
                    skin(profiles, chrome if j % 2 else steel)
            disk((0, -0.432, 0), 0.021, 0.017, brass, n=10)
        socket("Output", (0, 0.415, 0))
        socket("Exhaust", (0, 0.423, 0))
    motion("Fan_Rotor", "z")
    for x in (-0.186, 0.186):
        for y in (-0.218, 0.191):
            beam((x, y, 0.081), (x * 0.84, y, 0.263), (0.069, 0.062), gun, 0.017)
    note(clearance=["Fan_Rotor"])
    edit(
        "Rolled inlet shroud around a recessed twisted impeller, ten combustion cans with copper feeds and a deep annular exhaust nozzle"
    )


def alternate(index):
    [rotary, e_axle, fuel_cell, steam, turbine][index - 5]()
