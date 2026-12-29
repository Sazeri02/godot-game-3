"""Small roof, timber and glazing fittings shared by the garden properties."""

from forms import *
from joinery import chestnut, beech, walnut
from volatile import midnight, vermilion

thyme = "4b9183"
almond = "fae1ae"
cedar = "bb7741"


def fishscale(p, w, d, drop, c="446675", n=6, m=11):
    # Origin at ridge, two pitched faces. Half tiles close alternate rows.
    slope = atan2(drop, w * 0.5)
    span = hypot(drop, w * 0.5)
    with at(p):
        for s in sides:
            with at(rot=(0, slope * s, 0), scale=(s, 1, 1)):
                box((span / 2, 0, 0), (span, d, 0.075), board("684237"), 0.011)
                for side in sides:
                    box(
                        (span / 2, side * d * 0.499, -0.033),
                        (span + 0.014, 0.087, 0.167),
                        board(almond),
                        0.009,
                    )
                box((span - 0.011, 0, -0.051), (0.094, d, 0.116), board(almond), 0.013)
                for i in range(n):
                    tile = d / m
                    ht = span / n
                    total = m + i % 2
                    start = -d * 0.5
                    for j in range(total):
                        width = tile * 0.5 if total > m and j in [0, m] else tile
                        x0 = ht * (0.388 if i else 0.491) + ht * i
                        y0 = start + width * 0.5
                        length = ht * 1.25 if i else ht * 1.034
                        with at((x0, y0, 0.071), rot=(0, -0.108, 0)):
                            roll = min(ht * 0.334, width * 0.389)
                            closed = [
                                (-length * 0.5, -width * 0.491),
                                (length * 0.5 - roll, -width * 0.491),
                            ]
                            closed.extend(
                                [
                                    (
                                        length * 0.5 - roll + roll * sin(t * P / 8),
                                        -width * 0.489 * cos(t * P / 8),
                                    )
                                    for t in range(1, 9)
                                ]
                            )
                            closed.append((-length * 0.5, width * 0.491))
                            poly(closed, 0, 0.046, tone(c, rng().uniform(0.898, 1.119)))
                        start += width
        for s in sides:
            poly(
                [(-0.208, -0.183), (0, -0.313), (0.208, -0.183), (0, 0.022)],
                s * d * 0.5,
                0.092,
                board("edca8f"),
                F,
            )
            bolt((0, -s * (d * 0.5 + 0.052), -0.162), 0.042, Y, brass)
        for y in row(m, d / m):
            with at((0, y, 0.091)):
                arc(O, 0.114, 0.032, tone(c, 1.17), 0, P, Y, 9, 6)
                poly(
                    [
                        (-0.114, 0),
                        (-0.061, 0.092),
                        (0, 0.121),
                        (0.063, 0.094),
                        (0.114, 0),
                    ],
                    0,
                    d / m - 0.006,
                    tone(c, 1.1),
                    F,
                )


def sprout(p, r, c, petals=7):
    with at(p, scale=r):
        pot(O, 0.761, 1.336, clay)
        for j in range(6):
            with at((0, 0, 1.258), rot=(0.58 + 0.436 * sin(j * 3.34), 0, j * T / 6)):
                lobe(
                    O,
                    (0.622, 1.226, 1.309),
                    [green, leaf, lime][j % 3],
                    curve=0.26,
                    n=4,
                )
        tube([(0, 0, 1.257), (-0.114, 0, 1.921), (0.06, 0, 2.528)], 0.06, pine, n=6)
        flower((0.06, 0, 2.516), 0.764, c, gold, petals, (0.995, 0, 0))


def shed():
    # 1.04 m clear opening. The hinge is at the left edge of the front rail.
    planks((0, 0, 0.098), (2.49, 2.917, 0.153), board(cedar), 12, True, 0.006)
    for x in [-0.852, 0.852]:
        box((x, 0, 0.053), (0.186, 2.901, 0.106), walnut, 0.009)
    for t in sides:
        for s in sides:
            box(
                (s * 1.125, t * 1.36, 1.247),
                (0.131, 0.141, 2.254),
                board(almond),
                0.017,
            )
        for j, z in enumerate(row(13, 0.17)):
            z += 1.262
            spans = (
                [(0, 2.661)]
                if abs(z - 1.432) > 0.37
                else [(-0.914, 0.825), (0.914, 0.825)]
            )
            for y, w in spans:
                box(
                    (t * 1.152, y, z),
                    (0.064, w, 0.174),
                    board(tone(thyme, 0.951 + 0.075 * sin(j * 8))),
                    0.007,
                    (0, 0.067 * t, 0),
                )
            box(
                (0, 1.397, z),
                (2.152, 0.062, 0.174),
                board(tone(thyme, 1.023 + 0.04 * sin(j))),
                0.01,
            )
            for s in sides:
                box(
                    (s * 0.808, -1.397, z),
                    (0.55, 0.061, 0.174),
                    board(tone(thyme, 0.962 + 0.106 * cos(j))),
                    0.007,
                )
        poly(
            [(-1.184, 2.333), (1.184, 2.333), (0, 3.016)],
            1.394 * t,
            0.081,
            board("347165"),
            F,
        )
        box((0, t * 1.407, 2.332), (2.362, 0.086, 0.09), board(almond), 0.009)
        disk((0, t * 1.433, 2.594), 0.184, 0.062, walnut)
        ring((0, t * 1.468, 2.594), 0.17, 0.022, ivory, Y, n=20, k=6)
        for j in [-2, -1, 0, 1, 2]:
            box(
                (0, t * 1.474, 2.594 + j * 0.056),
                (0.313 - 0.034 * j * j, 0.033, 0.019),
                board(almond),
                0.004,
            )
        with at((1.159 * t, 0, 1.431), rot=SIDE):
            box(O, (1.022, 0.867, 0.046), "G78b9cd", 0.009)
            for j in [-1, 0, 1]:
                box(
                    (0.495 * j, 0, 0.026 * t),
                    (0.06, 0.934, 0.092),
                    board(almond),
                    0.009,
                )
                box(
                    (0, 0.42 * j, 0.029 * t),
                    (1.039, 0.046, 0.079),
                    board(almond),
                    0.007,
                )
            box((0, -0.452, 0.057 * t), (1.215, 0.086, 0.283), chestnut, 0.009)
        with at((t * 1.289, 0, 1.014), rot=(0, 0, P * 0.5 * t)):
            for k in [-1, 0, 1]:
                sprout((0.34 * k, 0, 0), 0.121, [ivory, rose, coral][k + 1])
    # A potting bench with a slatted undershelf.
    for x in [-0.846, 0.846]:
        for y in [0.804, 1.223]:
            box((x, y, 0.651), (0.096, 0.091, 0.962), chestnut, 0.008)
    for x in [-0.846, 0.846]:
        for z in [0.431, 1.059]:
            box((x, 1.013, z - 0.069), (0.124, 0.571, 0.096), chestnut, 0.008)
    for z in [0.431, 1.059]:
        planks((0, 1.023, z), (2.016, 0.59, 0.067), beech, 5, False)
    for i in range(4):
        sprout((-0.704 + i * 0.423, 0.998, 1.094), 0.161, [white, gold, lilac, red][i])
    for t in sides:
        box((0.51 * t, -1.413, 1.25), (0.089, 0.131, 2.224), board(almond), 0.008)
    box((0, -1.421, 2.236), (1.081, 0.126, 0.124), board(almond), 0.01)
    pivot = (-0.509, -1.581, 1.207)
    with part("Door", pivot):
        for x in row(6, 0.154):
            box((x, -1.511, 1.18), (0.151, 0.049, 1.943), board("db9745"), 0.009)
        for z in [0.417, 1.984]:
            box((0, -1.475, z), (0.904, 0.069, 0.104), chestnut, 0.009)
            poly(
                [
                    (-0.46, z - 0.048),
                    (-0.183, z - 0.03),
                    (-0.109, z),
                    (-0.183, z + 0.032),
                    (-0.46, z + 0.046),
                ],
                1.543,
                0.021,
                iron,
                F,
            )
            for x in [-0.401, -0.226]:
                bolt((x, -1.561, z), 0.016, Y, brass)
            cyl((pivot[0], pivot[1], z), 0.033, 0.153, gun, n=10)
            beam((pivot[0], pivot[1], z), (-0.431, -1.545, z), 0.039, iron, 0.003)
        beam((-0.387, -1.474, 0.465), (0.392, -1.474, 1.937), 0.074, chestnut, 0.007)
        box((0.371, -1.551, 1.12), (0.094, 0.035, 0.248), iron, 0.009)
        tube(
            [
                (0.373, -1.549, 1.051),
                (0.373, -1.612, 1.063),
                (0.373, -1.629, 1.179),
                (0.373, -1.543, 1.196),
            ],
            0.022,
            brass,
            n=10,
        )
    for z in [0.417, 1.984]:
        box((-0.573, -1.501, z), (0.114, 0.054, 0.079), iron, 0.009)
        bolt((-0.587, -1.533, z), 0.014, Y, steel)
        for s in sides:
            beam(
                (-0.598, -1.512, z), (-0.593, -1.515, z + 0.105 * s), 0.043, iron, 0.004
            )
            beam(
                (-0.593, -1.515, z + 0.105 * s),
                (pivot[0], pivot[1], z + s * 0.105),
                0.039,
                iron,
                0.004,
            )
            cyl((pivot[0], pivot[1], z + s * 0.102), 0.034, 0.046, gun, n=10)
    motion("Door", "y", [-115, 0])
    fishscale((0, 0, 3.049), 2.78, 3.342, 0.808, "745449")
    ring((-0.873, 0.941, 2.655), 0.127, 0.041, iron, n=15, k=7)
    # A short stovepipe with a rain hood.
    cyl((-0.873, 0.941, 2.841), 0.096, 1.148, gun, n=16)
    for y in [-0.078, 0.078]:
        stick((-0.873, 0.941 + y, 3.383), (-0.873, 0.941 + y, 3.506), 0.011, iron, n=7)
    lathe(
        (-0.873, 0.941, 3.502),
        [(0.163, 0), (0.165, 0.027), (0.03, 0.084)],
        vermilion,
        18,
    )
    note(clearance=["Door"])
    edit(
        "Opened the potting shed behind a braced swinging door with a bench inside. Trimmed double casements over planted sills, staggered scalloped shingles on both pitches and vented the gables"
    )


def ionian():
    # Ionic volutes at full depth. The vertical grooves run out just shy of each drum.
    marble = "f1e4d0"
    vein = "dbcab6"
    base = "bbac9f"
    press(
        O,
        [
            (0, 1.327, 1.327, 0.053),
            (0.022, 1.361, 1.361, 0.053),
            (0.161, 1.361, 1.361, 0.061),
            (0.198, 1.339, 1.339, 0.056),
        ],
        vein,
    )
    box((0, 0, 0.255), (1.266, 1.266, 0.15), marble, 0.031)
    lathe(
        O,
        [
            (0.596, 0.303),
            (0.624, 0.344),
            (0.608, 0.413),
            (0.554, 0.436),
            (0.501, 0.459),
            (0.477, 0.522),
            (0.509, 0.558),
            (0.504, 0.594),
            (0.474, 0.617),
        ],
        marble,
        44,
    )
    for z, r, t in [
        (0.414, 0.582, 0.013),
        (0.515, 0.484, 0.016),
        (0.57, 0.502, 0.011),
        (3.109, 0.401, 0.018),
        (3.247, 0.475, 0.017),
    ]:
        ring((0, 0, z), r, t, vein, n=42, k=6)
    stages = [
        (0.437, 0.598),
        (0.436, 0.622),
        (0.432, 0.651),
        (0.441, 0.837),
        (0.439, 1.28),
        (0.429, 1.914),
        (0.406, 2.541),
        (0.387, 3.051),
        (0.387, 3.091),
        (0.387, 3.15),
    ]

    def contour(a, r, z, k):
        value = (0.5 - 0.5 * cos(20 * a)) ** 0.689
        d = r - 0.032 * value * min(1, k * 0.5, (len(stages) - 1 - k) * 0.5)
        return (d * cos(a), d * sin(a), z)

    def pigment_stone(a, r, z, k):
        return mix(
            marble,
            "afa398",
            (0.5 - 0.5 * cos(20 * a)) ** 0.897 * 0.416
            + 0.021 * sin(14 * a) * sin(z * 5),
        )

    turned(O, stages, marble, 140, contour, pigment_stone)
    lathe(
        O,
        [
            (0.383, 3.084),
            (0.421, 3.121),
            (0.418, 3.163),
            (0.456, 3.219),
            (0.482, 3.245),
            (0.481, 3.293),
            (0.452, 3.331),
        ],
        marble,
        40,
    )
    for i in range(24):
        with at(rot=(0, 0, i * T / 24)):
            ell((0.428, 0, 3.186), (0.037, 0.04, 0.051), vein, (0, 0.372, 0), n=7, m=5)
    box((0, 0, 3.344), (1.119, 1.037, 0.144), vein, 0.035)
    for s in sides:
        with at(scale=(s, 1, 1)):
            lathe(
                (0.51, 0, 3.261),
                [
                    (0.152, -0.61),
                    (0.203, -0.574),
                    (0.177, -0.412),
                    (0.166, 0),
                    (0.177, 0.412),
                    (0.203, 0.574),
                    (0.152, 0.61),
                ],
                marble,
                24,
                Y,
            )
            for t in sides:
                ring((0.51, t * 0.561, 3.261), 0.185, 0.026, vein, Y, n=24, k=6)
                trace = []
                for j in range(39):
                    a = P / 2 - j * 0.2618
                    r = 0.184 - 0.0041 * j
                    trace.append((0.51 + r * cos(a), t * 0.608, 3.261 + r * sin(a)))
                tube(trace, 0.023, marble, n=7)
                disk((0.51, t * 0.615, 3.261), 0.037, 0.03, vein, n=12)
    for y in [-0.615, 0.615]:
        cyl((0, y, 3.443), 0.022, 1.036, marble, X, n=8)
    box((0, 0, 3.477), (1.352, 1.24, 0.106), marble, 0.016)
    box((0, 0, 3.587), (1.432, 1.353, 0.17), vein, 0.023)
    for z in [0.153, 3.604]:
        gasket(
            (0, 0, z),
            1.361 if z < 1 else 1.433,
            1.36 if z < 1 else 1.355,
            0.051,
            0.007,
            base,
            Z,
        )
    edit(
        "Carved twenty tapering channels directly into the shaft with a gentle swell below centre. Turned the torus and scotia above a stepped plinth and wound stone scrolls onto both faces of the capital"
    )


def bronze_fish():
    # Weathered spout shaped as a leaping carp. A crescent of gill lines catches side light.
    bronze = "M477f76"
    gilt0 = "M9fa869"
    turned(
        O,
        [
            (0.13, 0),
            (0.182, 0.099),
            (0.231, 0.331),
            (0.274, 0.468),
            (0.263, 0.618),
            (0.211, 0.727),
            (0.105, 0.811),
        ],
        bronze,
        20,
        lambda a, r, z, k: (
            r * 0.81 * cos(a),
            r * sin(a) + 0.441 * z - 0.851 * z * z,
            z,
        ),
        lambda a, r, z, k: mix(
            "35766e", "8eb082", 0.56 + 0.317 * sin(a) + 0.095 * sin(k * 3)
        ),
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            ell((0.143, -0.106, 0.694), (0.073, 0.091, 0.076), bronze, n=12)
            ell((0.184, -0.144, 0.697), (0.041, 0.046, 0.043), gilt0, n=12)
            ell((0.199, -0.174, 0.701), 0.02, pitch_stone, n=8)
            for i in range(3):
                curl(
                    [
                        (0.101, -0.139, 0.724 - i * 0.042),
                        (0.266, -0.064, 0.712 - i * 0.05),
                        (0.228, 0.146, 0.55 - i * 0.044),
                        (0.149, -0.163, 0.463 - i * 0.047),
                    ],
                    0.016,
                    gilt0,
                    10,
                    6,
                )
            ell(
                (0.223, 0.117, 0.297),
                (0.049, 0.211, 0.082),
                bronze,
                (-0.192, -0.42, 0.346),
                n=13,
            )
            for j in range(3):
                stick(
                    (0.203, 0.013, 0.344 - j * 0.024),
                    (0.312, 0.234, 0.348 - j * 0.042),
                    0.019,
                    bronze,
                    0.008,
                    n=6,
                )
        ell(
            (0.194 * s, 0.081, 0.077),
            (0.118, 0.059, 0.261),
            bronze,
            (0.11, s * 0.974, 0),
            n=13,
        )
    with at((0, -0.245, 0.799), rot=(0.773, 0, 0)):
        lathe(
            O,
            [
                (0.109, -0.083),
                (0.126, 0),
                (0.099, 0.058),
                (0.066, 0.056),
                (0.054, -0.026),
            ],
            gilt0,
            18,
        )
        disk(O, 0.066, 0.037, midnight, Z, n=12)


pitch_stone = "M305755"


def fountain_basin(r, z, n, count=12):
    with at((0, 0, z), scale=r):

        def folds(a, w, h, j):
            wr = w * (1 + 0.028 * cos(n * a))
            return (wr * cos(a), wr * sin(a), h + 0.019 * cos(n * a) * w)

        profile = [
            (0.25, -0.326),
            (0.41, -0.267),
            (0.671, -0.227),
            (0.799, -0.161),
            (0.874, -0.019),
            (0.924, 0.059),
            (0.975, 0.099),
            (0.992, 0.148),
            (0.981, 0.179),
            (0.955, 0.191),
            (0.891, 0.172),
            (0.838, 0.019),
            (0.753, -0.079),
            (0.511, -0.125),
        ]
        turned(
            O,
            profile,
            "d8c2a1",
            n * 6,
            folds,
            lambda a, w, h, j: mix(
                "baa687", "f7e5c9", min(1, 0.41 + 0.336 * cos(n * a) + 0.032 * j)
            ),
        )
        tube(
            [folds(i * T / (n * 6), 0.966, 0.085, 0) for i in range(n * 6)],
            0.016,
            "b39676",
            6,
            True,
        )
        for i in range(n):
            with at(rot=(0, 0, i * T / n)):
                path = [
                    (0.637, 0, -0.239),
                    (0.714, 0, -0.232),
                    (0.794, 0, -0.179),
                    (0.838, 0, -0.124),
                    (0.875, 0, -0.066),
                    (0.887, 0, -0.023),
                ]
                tube(path, [0.013, 0.028, 0.044, 0.044, 0.033, 0.012], "e8ccaa", n=8)
        with part("Pool_" + str(count)):
            lathe(
                O,
                [
                    (0.48, -0.113),
                    (0.751, -0.053),
                    (0.851, 0.061),
                    (0.839, 0.084),
                    (0.59, 0.085),
                ],
                "W4bc9ce",
                n * 6,
            )
            for rr in [0.413, 0.714]:
                ring((0, 0, 0.083), rr, 0.005, "G9ae2df", n=36, k=5)


def carp_fountain():
    lathe(
        O,
        [
            (0.893, 0),
            (0.941, 0.042),
            (0.964, 0.119),
            (0.919, 0.154),
            (0.791, 0.178),
            (0.707, 0.25),
            (0.638, 0.415),
        ],
        "b39372",
        32,
    )
    fountain_basin(1.541, 0.843, 12, 1)
    lathe(
        O,
        [
            (0.35, 0.665),
            (0.393, 0.786),
            (0.352, 1.019),
            (0.249, 1.111),
            (0.201, 1.278),
            (0.244, 1.523),
            (0.308, 1.581),
            (0.332, 1.724),
        ],
        "d1b99a",
        28,
    )
    ring((0, 0, 1.156), 0.237, 0.048, "eece9f", n=28)
    ring((0, 0, 1.508), 0.253, 0.044, "9e7954", n=28)
    fountain_basin(0.811, 1.812, 10, 2)
    disk((0, 0, 1.828), 0.321, 0.38, pitch_stone, Z, n=23)
    with at((0, 0.142, 1.987)):
        bronze_fish()
    with part("Jets"):
        # Upper spout and six streams crossing the lip. The bottom end lands in the pool.
        curve = bez(
            [
                (0, -0.149, 2.835),
                (0, -0.337, 3.12),
                (0, -0.677, 3.178),
                (0, -0.673, 1.866),
            ],
            24,
        )
        tube(curve, [0.05 - 0.025 * i / 24 for i in range(25)], "W94e9ee", 10)
        for i in [0, 2, 4, 5, 7, 9]:
            with at(rot=(0, 0, i * T / 10)):
                path = bez(
                    [
                        (0.712, 0, 1.869),
                        (0.863, 0, 2.089),
                        (1.003, 0, 2.007),
                        (1.117, 0, 0.948),
                    ],
                    19,
                )
                tube(
                    path,
                    [0.052, 0.049, 0.042] + [0.031 - 0.009 * q / 16 for q in range(17)],
                    "W63deef",
                    9,
                )
                for j in range(3):
                    ring(
                        (1.117, 0, 0.971),
                        0.046 + 0.047 * j,
                        0.008,
                        "Gccffff",
                        n=16,
                        k=5,
                    )
    for k in ["Jets", "Pool_1", "Pool_2"]:
        focus(k, "Disable with the other water pieces for dry transport.")
    note(wet_parts=["Jets", "Pool_1", "Pool_2"])
    edit(
        "Scalloped the rims of two limestone pools around an oxidised carp spout. Dropped recirculating streams into six sets of ripples and kept both water levels separate for an empty delivery"
    )


def sails():
    # The sails travel bolted into their own display stand.
    for s in sides:
        box((s * 0.811, 0.336, 0.101), (0.313, 1.463, 0.202), chestnut, 0.021)
        beam(
            (s * 0.862, 0.448, 0.122),
            (s * 0.074, 0.464, 3.193),
            (0.157, 0.16),
            board("ba7640"),
            0.011,
        )
        beam((s * 0.811, 1.006, 0.154), (s * 0.254, 0.463, 2.479), 0.135, beech, 0.01)
        if s < 0:
            box((0, 0.464, 0.281), (2.24, 0.193, 0.209), board("bb7541"), 0.019)
        for z in [0.303, 1.426]:
            x = s * (0.887 - 0.245 * z)
            bolt((x, 0.356, z), 0.047, Y, gun)
    box((0, 0.465, 1.791), (0.301, 0.24, 2.946), walnut, 0.027)
    box((0, 0.479, 1.404), (1.357, 0.218, 0.177), board("b26b3d"), 0.008)
    height = 3.367
    with at((0, 0.384, height), axes(F)):
        lathe(
            O,
            [
                (0.089, -0.28),
                (0.201, -0.28),
                (0.259, -0.247),
                (0.259, 0.162),
                (0.231, 0.209),
                (0.089, 0.209),
            ],
            iron,
            20,
            closed=True,
        )
        for z in [-0.223, 0.174]:
            ring((0, 0, z), 0.242, 0.026, copper, n=20)
    with part("Sails", (0, 0, height)), at((0, 0, height), rot=axes(F)):
        cyl((0, 0, -0.314), 0.077, 0.851, steel, n=14)
        lathe(
            O,
            [
                (0.183, -0.131),
                (0.284, -0.117),
                (0.324, -0.063),
                (0.324, 0.138),
                (0.274, 0.194),
                (0.135, 0.24),
            ],
            gun,
            20,
        )
        for z in [-0.091, 0.151]:
            ring((0, 0, z), 0.296, 0.022, brass, n=22)
        cyl((0, 0, 0.238), 0.133, 0.131, vermilion, Z, n=12)
        bolt((0, 0, 0.309), 0.056, Z, brass)
        for i in range(4):
            with at(rot=(0, 0, P * 0.5 * i + 0.776)):
                box((1.58, 0, 0.018), (2.777, 0.137, 0.127), board("a75b30"), 0.017)
                box((1.989, 0.697, -0.029), (2.092, 0.081, 0.063), beech, 0.009)
                for j in range(11):
                    x = 0.956 + j * 0.202
                    beam(
                        (x, -0.061, 0.072),
                        (x, 0.744, -0.035),
                        (0.05, 0.057),
                        beech,
                        0.007,
                    )
                    if j % 2 == 0:
                        bolt((x, -0.001, 0.096), 0.021, Z, gun)
                for k in range(5):
                    a = 0.951 + 0.404 * k
                    # Strips of stitched sailcloth laced along the windward edge.
                    grid = [
                        [
                            (
                                a + 0.404 * q / 6,
                                0.075 + 0.59 * j / 5,
                                0.053
                                - 0.061 * j / 5
                                + 0.099 * sin(j * P / 5) * sin(q * P / 6),
                            )
                            for q in range(7)
                        ]
                        for j in range(6)
                    ]
                    surface(
                        grid,
                        "Ff3deb4" if k < 4 else "Fb74f3b",
                        back="Fdfd1aa" if k < 4 else "F9b4639",
                    )
                    tube(grid[0], 0.01, "Fc59856", 5)
                box((2.944, 0, 0.021), (0.134, 0.153, 0.147), vermilion, 0.011)
                box((0.378, 0, 0), (0.122, 0.173, 0.143), iron, 0.013)
                bolt((0.382, 0, 0.074), 0.034, Z, steel)
    motion("Sails", "z")
    note(clearance=["Sails"])
    edit(
        "Supported the mill shaft on a braced transport trestle. Piloted all four spars into one rotating iron nave and bowed the stitched linen between lattice bars, finishing the tips in madder red"
    )
