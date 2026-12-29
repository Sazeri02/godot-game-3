"""Twenty addresses, designed to be seen from the winding road on all sides."""

from masonry import *


def buttercup_house():
    edit(
        "Set a green fan awning over a real opening. Made a small skylit attic, hand-laid the clay roof, and fitted the shutters, sill planter and water butt on the kitchen side."
    )
    w, d, h = 6.8, 5.3, 3.4
    z = h + floor0
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        h,
        wheat,
        [
            [
                entry(-1.3124, c=juniper, number="24"),
                hatch(1.378, 1.458, 0.98, 1.541, "leaf", juniper, pot=True),
            ],
            [
                hatch(-1.136, 1.047, 0.942, 1.419, "leaf", juniper),
                hatch(1.045, 1.046, 1.128, 1.231, "drape"),
            ],
            [
                hatch(-1.54, 1.52, 1.219, 1.072, "drape", cols=3),
                hatch(1.412, 1.033, 0.995, 1.43, "shut", juniper),
            ],
            [hatch(-0.634, 1.717, 0.971, 1.474, "shut", juniper, cols=3)],
        ],
        sockle="afa194",
    )
    slab(w, d, z, 0.108, oldwhite)
    gable(w, d, z, 2.574, wheat, terracotta, True, oldwhite)
    pullout((-1.3124, -d * 0.5 - 0.112, 2.763), 2.335, 1.041, juniper)
    lantern_bracket((0.177, -d * 0.5 - 0.107, 2.238), 0.791)
    coalstack((1.623, 1.367, z + 1.017), 2.032, n=1)
    with at((w * 0.5 + 0.546, d * 0.5 - 0.528, 0)):
        downspout(-0.327, 0, z - 0.424, 0.358, 0)
        lathe(
            O,
            [
                (0.312, 0.009),
                (0.389, 0.172),
                (0.418, 0.657),
                (0.376, 1.037),
                (0.326, 1.032),
                (0.318, 0.784),
            ],
            juniper,
            15,
        )
        for j, r in [(0.202, 0.403), (0.847, 0.41)]:
            cyl((0, 0, j), r, 0.079, tin, b=0.006, n=16)
        cyl((0, 0, 0.989), 0.339, 0.027, "G449aa4", n=18, b=0)
        tube(
            [(0, -0.317, 0.226), (0, -0.505, 0.226), (0, -0.51, 0.148)],
            0.025,
            brass,
            n=9,
        )
        cyl((0, -0.451, 0.261), 0.019, 0.077, brass, n=9, b=0)
        box((0, -0.451, 0.296), (0.12, 0.04, 0.056), vermilion, 0.012)


def geranium():
    edit(
        "Replaced the boxed terrace with a carved plank gallery on cantilevered beams. Gave the attic a trestle truss, a tiled hood and its own loft door. Paired geranium boxes turn the corner."
    )
    w, d = 8.9, 6.84
    z = floor0 + step * 2
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        step,
        cottage_white,
        [
            [
                entry(0, c=firbeam, number="9"),
                *simple_row([-2.796, 2.796], "leaf", vermilion),
            ],
            simple_row([-1.687, 1.646], "shut", vermilion),
            [
                hatch(-2.426, 1.497, 0.912, 1.54, "shut", firbeam),
                hatch(0.098, 0.821, 1.418, 0.869),
                hatch(2.696, 1.241, 1.1, 1.187),
            ],
            simple_row([-1.441, 1.394], "plain", w=1.392, cols=3),
        ],
        firbeam,
        "b4a08c",
    )
    slab(w, d, floor0 + step)
    level(
        w,
        d,
        floor0 + step,
        step,
        "f0d7a5",
        [
            [
                hatch(0, 1.341, 0.126, 2.398, "drape", rows=4),
                *simple_row([-2.583, 2.583], "leaf", lagoon, w=1.203, h=1.577),
            ],
            [
                hatch(-1.587, 1.4, 1.029, 1.465, "shut", lagoon, pot=True),
                hatch(1.627, 1.189, 0.974, 1.443, "shut", lagoon),
            ],
            simple_row([-2.756, 0, 2.756], "shut", lagoon),
            simple_row([-1.685, 1.702], "drape", cols=2),
        ],
        firbeam,
    )
    balcony((0, -0.5 * d - 0.025, floor0 + step), w - 0.404, 1.061, firbeam, True, True)
    for s in sides:
        with at((s * 1.464, -d * 0.5 - 0.081, 0)):
            box((0, 0, 1.682), (0.21, 0.248, 3.345), firbeam, 0.018)
            for j in sides:
                beam((0, 0, 2.345), (0.857 * j, 0, 3.209), 0.12, firbeam, 0.008)
        box((s * 1.401, -d * 0.5 - 0.083, 4.92), (0.186, 0.244, 3.19), firbeam, 0.012)
    lantern_bracket((0.957, -d * 0.5 - 0.094, 2.373), 0.878)
    slab(w, d, z)

    def truss(s):
        for t in sides:
            beam((0, -0.139, 2.738), (3.79 * t, -0.139, 0.078), 0.163, firbeam, 0.012)
            beam(
                (1.684 * t, -0.12, 0.062),
                (1.684 * t, -0.12, 1.865),
                0.137,
                firbeam,
                0.012,
            )
        if s == 1:
            round_window(0, 0.974, 0.523)
        else:
            with at((0, -0.151, 1.037)):
                box(O, (1.497, 0.262, 1.621), firbeam, 0.021)
                for t in sides:
                    box((t * 0.329, -0.126, 0), (0.623, 0.07, 1.443), lagoon, 0.014)
                    for u in sides:
                        box(
                            (t * 0.349, -0.169, u * 0.51),
                            (0.677, 0.072, 0.105),
                            juniper,
                            0.011,
                        )

    gable(
        w,
        d,
        z,
        2.931,
        "cc8955",
        shale,
        rim=firbeam,
        ends=truss,
        profile="slate",
        over=0.719,
    )
    coalstack((-2.366, 1.298, z + 0.876), 2.307, "a88462")
    for s in sides:
        downspout(s * (w * 0.5 + 0.226), d * 0.5 - 0.346, z - 0.512, s * 0.579, 0)


def farmhouse_gables():
    edit(
        "Cut three openings into the thick front wall and added stepped window seats. Picked out a pair of dormers, offset chimney pots, timber porch brackets and the potting shelf at the kitchen end."
    )
    w, d = 9.6, 6.4
    h = 3.313
    z = floor0 + h
    plinth(w, d, c="958981")
    level(
        w,
        d,
        floor0,
        h,
        "fff3d7",
        [
            [
                entry(0, 1.351, c=lagoon, number="51"),
                *simple_row([-2.92, 2.92], "leaf", juniper, w=1.675, h=1.552, cols=3),
            ],
            simple_row([-1.447, 1.416], "leaf", lagoon, w=1.316),
            [
                hatch(-2.957, 1.816, 1.131, 1.167, "drape", cols=3),
                hatch(-0.293, 1.054, 1.202, 1.177, "shut", lagoon),
                hatch(2.478, 1.567, 0.958, 1.413, "shut", juniper),
            ],
            [
                hatch(-1.752, 1.011, 1.43, 0.995),
                hatch(1.104, 1.609, 0.826, 1.615, "shut", lagoon, cols=3),
            ],
        ],
        sockle="b2a69b",
    )
    slab(w, d, z)
    gable(w, d, z, 3.165, "fde8ca", roofred, False, oldwhite, ends="round", over=0.431)
    for j in sides:
        dormer_head(
            (2.827 * j, -2.919, z + 0.247),
            2.131,
            1.709,
            0.748,
            1.861,
            cottage_white,
            roofred,
            lagoon,
        )
    ridge_porch(
        (0, -d * 0.5 - 0.035, 0), 2.951, 1.763, 2.868, oldwhite, terracotta, 0.791
    )
    box((0, -d * 0.5 - 1, 0.091), (3.031, 1.847, 0.189), sillstone, 0.013)
    for s in sides:
        for k in range(6):
            box(
                (s * 1.256, -d * 0.5 - 0.231 - k * 0.229, 0.585),
                (0.063, 0.059, 0.833),
                oldwhite,
                0.007,
            )
        box((s * 1.256, -d * 0.5 - 0.868, 1.037), (0.148, 1.517, 0.126), lagoon, 0.012)
    lantern_bracket((1.003, -d * 0.5 - 0.103, 2.389), 0.768)
    coalstack((-3.996, 1.258, z + 1.133), 2.891, "be5e43")
    with at((1.997, d * 0.5 + 0.037, 0), rot=(0, 0, P)):
        box((0, -0.333, 0.924), (2.338, 0.612, 0.123), firbeam, 0.01)
        for x in sides:
            for y in [-0.126, -0.515]:
                box((x, -0.0 + y, 0.465), (0.117, 0.117, 0.919), firbeam, 0.013)
        for j, x in enumerate(row(4, 0.489)):
            h = 0.306 + 0.091 * (j % 3)
            r = 0.213 if j % 2 else 0.165
            lathe(
                (x, -0.32, 0.98),
                [
                    (r * 0.661, 0),
                    (r * 0.918, h * 0.847),
                    (r, h * 0.851),
                    (r, h),
                    (r * 0.844, h - 0.007),
                    (r * 0.69, h * 0.114),
                ],
                stain(terracotta, 0.142),
                n=12,
            )


def villa_torre():
    edit(
        "Set the stair tower on the garden corner and fitted the lancets into its ten-sided drum. A projecting stone balcony, pairs of louvres and a copper finial balance the garden side."
    )
    w, d = 8.6, 7.6
    h = 3.343
    z = floor0 + 2 * h
    plaster_c = "f4bfac"
    plinth(w, d, c="b0917d")
    for k in range(2):
        f = floor0 + k * h
        front = [
            hatch(-2.981, 1.043, 0.947, 1.621, "screen", dusty),
            hatch(1.358, 1.061, 0.92, 1.611, "slat", dusty),
        ]
        if not k:
            front.append(
                entry(-0.722, w=1.331, h=2.531, c=board("892e40"), number="18")
            )
        else:
            front.append(hatch(-0.732, 1.35, 0.155, 2.421, "drape", rows=4))
        level(
            w,
            d,
            f,
            h,
            plaster_c,
            [
                front,
                [
                    hatch(0.221, 1.121, 1.019, 1.606, "screen", dusty),
                    hatch(2.505, 1.129, 1.014, 1.634, "slat", dusty),
                ],
                simple_row(
                    [-2.888, 0, 2.888],
                    "slat" if k else "stone",
                    dusty,
                    w=1.371,
                    h=1.622,
                ),
                simple_row([-2.215, 0, 2.215], "hood", dusty, w=1.117, h=1.688),
            ],
            sockle="b6978b" if not k else False,
            cornice=oldwhite,
        )
        slab(w, d, f + h, 0.127, sillstone)
    hip_roof(w, d, z, 2.791, shale, flat=0.134, style="metal")
    turret(
        (3.878, -3.255, 0),
        1.558,
        7.924,
        plaster_c,
        shale,
        2.932,
        oldwhite,
        10,
        2,
        (6, 7, 8),
    )
    balcony((-0.756, -d * 0.5 - 0.032, floor0 + h), 3.161, 1.038, iron, False)
    with at((-0.756, -d * 0.5 - 0.032, floor0 + h)):
        box((0, -0.496, -0.05), (3.364, 1.182, 0.222), sillstone, 0.024)
        box((0, -0.507, -0.176), (3.236, 1.069, 0.109), trim, 0.017)
        for s in sides:
            poly(
                [(s * 1.396, -0.172), (s * 1.172, -0.172), (s * 1.311, -0.683)],
                0.215,
                0.439,
                sillstone,
                F,
            )
            lantern_bracket((s * 0.998, -0.06, -0.906), 0.902)
    garden_pot(-2.324, -d * 0.5 - 0.589, 0, verdigris, 0.391)
    garden_pot(-3.442, -d * 0.5 - 0.604, 0, verdigris, 0.289)


def apple_bin(p, size=0.848):
    with at(p, scale=size):
        box((0, 0, 0.203), (1, 0.7, 0.406), firbeam, 0)
        for j in range(3):
            for s in sides:
                box(
                    (0, s * 0.357, 0.094 + 0.131 * j),
                    (1.037, 0.055, 0.107),
                    stain(pitchpine, 0.106),
                    0.004,
                )
                box(
                    (s * 0.511, 0, 0.094 + 0.131 * j),
                    (0.055, 0.74, 0.107),
                    stain(pitchpine, 0.129),
                    0.004,
                )
        for j in range(12):
            x = (j % 4 - 1.5) * 0.231
            y = (j // 4 - 1) * 0.224
            ell(
                (x, y, 0.446 + rng().uniform(-0.04, 0.04)),
                0.117,
                rng().choice(["bf2723", "df3925", "cf611e", "b0b92f"]),
                n=7,
                m=4,
            )


def orchard_keepers():
    edit(
        "Turned the side wing into a covered packing bench. Crates, an apple scale, a stack of field trays and a half-glazed loft sit under two green standing-seam roofs."
    )
    w, d = 6.5, 7.7
    z = floor0 + step * 2
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        step,
        "f8bb78",
        [
            [
                entry(-1.3715, c=juniper, number="39"),
                hatch(1.396, 1.419, 0.866, 1.657, "leaf", juniper, pot=True),
            ],
            simple_row([-1.16, 1.82], "drape", w=1.54),
            [
                hatch(-1.161, 1.642, 0.831, 1.679, "plain", cols=3),
                hatch(1.331, 1.083, 0.911, 1.419, "shut", juniper),
            ],
            simple_row([-2.429, 0, 2.429], "slat", juniper, w=1.123),
        ],
        firbeam,
        sockle="ba9975",
    )
    slab(w, d, floor0 + step)
    level(
        w,
        d,
        floor0 + step,
        step,
        "fed593",
        [
            simple_row([-1.974, 0, 1.974], "drape", w=1.046, h=1.701, pot=dict(n=4)),
            simple_row([-2.37, 0, 2.37], w=1.154, b=1.326, h=1.029),
            simple_row([-1.424, 1.424], "shut", juniper),
            simple_row([-1.925, 1.925], "shut", juniper, w=1.431),
        ],
        firbeam,
    )
    slab(w, d, z)
    gable(
        w, d, z, 2.321, "efa362", verdigris, profile="seam", rim=firbeam, ends="struts"
    )
    coalstack((-2.132, 2.217, z + 0.5), 2.461, "bf5432", n=1)
    with at((5.271, -1.26, 0)):
        a, b = 3.855, 5.68
        plinth(a, b, 0.139, sillstone)
        level(
            a,
            b,
            0.139,
            2.779,
            "ffe0a2",
            [
                [opening(0, 3.062, 0, 2.492)],
                [
                    hatch(-1.289, 1.608, 1.163, 1.231, "plain", juniper, cols=3),
                    hatch(0.993, 1.261, 1.163, 1.231, cols=2),
                ],
                [hatch(0, 1.733, 1.289, 1.165, "shut", juniper)],
                None,
            ],
            firbeam,
        )
        gable(
            a,
            b,
            2.918,
            1.237,
            "fbc675",
            verdigris,
            profile="seam",
            rim=firbeam,
            ends="slats",
            over=0.35,
            name="Wing",
        )
        # Open serving counter with an aisle at the left.
        box((0.463, -2.495, 0.521), (2.131, 0.671, 0.781), firbeam, 0.013)
        for y in range(5):
            box(
                (0.466, -2.873, 0.279 + 0.139 * y),
                (2.158, 0.077, 0.123),
                stain(pitchpine),
                0.008,
            )
        box((0.466, -2.616, 0.977), (2.227, 0.942, 0.135), pitchpine, 0.011)
        for j in range(2):
            apple_bin((0.408 + j * 0.71, -2.671, 1.046), 0.637)
        apple_bin((1.357, -3.374, 0), 0.782)
        apple_bin((0.518, -3.402, 0), 0.712)
        # Dial scale.
        cyl((-0.301, -2.644, 1.212), 0.224, 0.333, lagoon, n=12, b=0.012, r2=0.137)
        disk((-0.3, -2.815, 1.223), 0.147, 0.083, brass, n=12)
        disk((-0.3, -2.857, 1.223), 0.121, 0.016, ivory, n=12)
        beam((-0.3, -2.871, 1.226), (-0.229, -2.871, 1.291), 0.016, red, 0.003)
        cyl((-0.3, -2.655, 1.402), 0.237, 0.106, tin, n=14, r2=0.336)
        socket("Produce", (-0.845, -3.291, 0))


def forester():
    edit(
        "Notched the round log courses around the actual window reveals. Laid a fieldstone base, trimmed the woodpile to fit the lean-to and hung a blue door beneath cedar braces."
    )
    w = d = 6.6
    h = 3.369
    z = floor0 + h
    plinth(w, d)
    a = [
        entry(0, c=cornblue, number="7"),
        *simple_row([-1.983, 1.983], "plain", w=1.106),
    ]
    b = [hatch(-1.698, 1.158, 1.109, 1.34), hatch(1.498, 1.411, 1.118, 1.327)]
    c = [hatch(0, 1.884, 1.057, 1.369, "drape", cols=3)]
    faces = [a, b, c, b]
    level(w, d, floor0, h, board("9b5e3c"), faces, sockle="a19389")
    with at((0, 0, floor0)):
        for j, width in four_sides(w, d):
            for k in range(11):
                z0 = 0.654 + k * 0.24 + 0.094 * (j % 2)
                last = -width * 0.5 - (0.253 if (j + k) % 2 else 0.414)
                for x, u, y, v, fn in sorted(faces[j]):
                    if z0 + 0.122 < y - 0.099 or z0 - 0.122 > y + v + 0.157:
                        continue
                    stop = x - u * 0.5 - 0.108
                    if stop - last > 0.151:
                        log_x(last, stop, z0)
                    last = x + u * 0.5 + 0.108
                log_x(last, width * 0.5 + (0.253 if (j + k) % 2 else 0.414), z0)
            for x, u, y, v, fn in faces[j]:
                for t in sides:
                    box(
                        (x + t * (u * 0.5 + 0.091), -0.167, y + v * 0.5),
                        (0.138, 0.145, v + 0.219),
                        oldwhite,
                        0.012,
                    )
    slab(w, d, z)
    gable(
        w,
        d,
        z,
        3.166,
        board("bc6840"),
        shale,
        rim=board("663b2a"),
        ends="struts",
        profile="slate",
        over=0.58,
        lap=0.018,
    )
    coalstack((-1.182, -1.723, z + 1.402), 2.355, "ad9483", n=1)
    with at((4.417, 0.341, 0), (0, 0, P * 0.5)):
        for x in [-2.388, 2.388]:
            for y in [-0.551, 0.631]:
                top = 2.321 + y * tan(0.227)
                box((x, y, top * 0.5), (0.161, 0.161, top), firbeam, 0.009)
        box((0, 0, 0.123), (4.976, 1.41, 0.242), firbeam, 0.011)
        with at((0, -0.947, 2.107), (0.227, 0, 0)):
            roof_pane(5.216, 1.979, shale, "seam", firbeam)
        for j in range(5):
            for x in row(14 - j % 2, 0.303):
                y = -0.009 + rng().uniform(-0.095, 0.096)
                z1 = 0.381 + j * 0.242
                cyl((x, y, z1), 0.148, 1.226, stain(larch, 0.18), Y, 0, n=9)
                disk(
                    (x, y - 0.609, z1), 0.128, 0.047, stain("f0b678", 0.103), Y, 0, n=9
                )


def log_x(a, b, z):
    y = -0.076
    cyl(((a + b) * 0.5, y, z), 0.151, b - a, stain(board("ae6841"), 0.122), X, 0, n=10)
    for end in [a, b]:
        disk((end, y, z), 0.133, 0.019, stain("e4ad73"), X, 0, n=10)


def north_light():
    edit(
        "Carried the glass facade through the triangular attic. Timber diagonals support the clear panels, the central rail interrupts the reflection, and a side flue vents the stone stove."
    )
    w, d = 6.3, 8.0
    z = floor0 + step * 2
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        step,
        "f3d596",
        [
            [
                entry(-1.5498, c=lagoon, number="40"),
                hatch(1.034, 3.554, 0.221, 2.565, "drape", fg=firbeam, cols=4, rows=3),
            ],
            simple_row([-2.561, 0.086, 2.615], "hood", w=1.24),
            [
                hatch(-1.558, 1.517, 1.529, 0.966, fg=firbeam, cols=3),
                hatch(1.466, 1.278, 0.852, 1.72, "slat", lagoon),
            ],
            [hatch(1.852, 2.101, 0.903, 1.486, "drape", fg=firbeam, cols=3)],
        ],
        firbeam,
    )
    slab(w, d, floor0 + step)
    level(
        w,
        d,
        floor0 + step,
        step,
        "efd096",
        [
            [hatch(0, w - 0.519, 0.18, 2.811, fg=firbeam, cols=6, rows=3)],
            simple_row(
                [-2.183, 2.211], "drape", w=1.755, h=1.855, fg=board("804432"), cols=3
            ),
            [hatch(0, 4.977, 0.571, 2.171, fg=firbeam, cols=5, rows=3)],
            [hatch(1.813, 1.331, 1.132, 1.292, "shut", lagoon)],
        ],
        firbeam,
    )
    with at((0, -d * 0.5 - 0.087, floor0 + step)):
        for x in [-1.942, 0, 1.943]:
            box((x, 0, 1.62), (0.16, 0.24, 3.161), firbeam, 0.012)
        balcony((0.635, 0, 0.179), 4.423, 1.046, iron, False)
        box((-2.108, -0.634, 0.056), (1.645, 1.419, 0.179), firbeam, 0.012)
        # The porch terminates at the handrail.
        box((-0.919, -0.611, -0.017), (1.01, 1.174, 0.109), firbeam, 0.009)
        lantern_bracket((-2.554, -0.017, -1.021), 0.93)

    def lights(end):
        for t in [-2, -1, 0, 1, 2]:
            x = t * w / 6
            u = 3.607 * (1 - 2 * abs(x) / w)
            box((x, 0, u * 0.5), (0.113, 0.238, u), firbeam, 0.014)
        for t in sides:
            beam((0, -0.111, 0.014), (t * 1.52, -0.111, 1.82), 0.139, firbeam, 0.01)
        box((0, 0, 1.196), (4.249, 0.124, 0.124), firbeam, 0.006)

    gable(
        w,
        d,
        z,
        3.607,
        wallglass,
        "426385",
        rim=firbeam,
        ends=lights,
        profile="seam",
        over=0.533,
    )
    with at((-w * 0.5 - 0.321, 0.791, 0)):
        box((0, 0, z * 0.512), (0.818, 1.61, z * 1.024), "908179", 0.051)
        for j in range(3):
            box((0, 0, 1.051 + 2.593 * j), (0.86, 1.658, 0.147), sillstone, 0.008)
        box((0, 0, z + 0.12), (0.914, 1.835, 0.184), sillstone, 0.011)
        cyl((0, 0, z + 1.142), 0.206, 1.882, iron, n=12)
        chimney_can((0, 0, z + 2.042))


def twin_house():
    edit(
        "Divided the former box into two attached addresses. Both doors work independently, with a downpipe at the valley, distinct striped canvas shades and paired brick stacks."
    )
    w, d, h = 11.1, 6.9, 3.074
    z = floor0 + h * 2
    plinth(w, d)
    ground = []
    upper = []
    for s, c in [(-1, vermilion), (1, cornblue)]:
        x = s * 2.9415
        door = "Door" if s < 0 else "DoorEast"
        ground.extend(
            [
                entry(
                    x,
                    c=c,
                    number="5" if s < 0 else "6",
                    name=door,
                    key="Entry" if s < 0 else "EntryEast",
                ),
                hatch(s * 1.244, 1.154, 0.863, 1.523, "drape", c, pot=True),
                hatch(s * 4.56, 1.086, 1.083, 1.294, "plain", c),
            ]
        )
        upper += simple_row([s * 1.646, s * 3.997], "shut", c, w=1.122, h=1.429)
        pullout((x, -d * 0.5 - 0.091, 2.76), 1.932, 0.84, c, oldwhite, 7, 0.339)
    level(
        w,
        d,
        floor0,
        h,
        "fae1b9",
        [
            ground,
            simple_row([-1.621, 1.598]),
            simple_row([-4.205, -1.738, 1.738, 4.205], "shut", lagoon),
            simple_row([-1.721, 1.681]),
        ],
        sockle=True,
    )
    slab(w, d, floor0 + h, 0.19, sillstone)
    level(
        w,
        d,
        floor0 + h,
        h,
        cottage_white,
        [
            upper,
            simple_row([-1.684, 1.697], "stone"),
            simple_row([-4.205, -1.738, 1.738, 4.205], "drape"),
            simple_row([-1.657, 1.691], "stone"),
        ],
    )
    box((0, 0, z * 0.5), (0.23, d + 0.23, z), sillstone, 0.009)
    slab(w, d, z, 0.134, sillstone)
    # Two adjacent ridges, without overlapping roof edges over the valley.
    for s in sides:
        with at((w * 0.25 * s, 0, 0)):
            gable(
                w * 0.5 - 0.164,
                d,
                z,
                2.318,
                "fce2c4",
                roofred if s < 0 else terracotta,
                rim=oldwhite,
                over=0.092 if s < 0 else 0.079,
                name="RoofWest" if s < 0 else "RoofEast",
                inset=0.005,
            )
            coalstack((s * 1.476, 1.739, z + 0.691), 2.037, stain("c56241"))
    for s in sides:
        with at((0, s * (d * 0.5 + 0.194), 0)):
            downspout(0, 0, z - 0.077, dy=s * 0.082)
            cyl((0, 0, z - 0.1), 0.099, 0.207, tin, n=10, r2=0.181)
    for s in sides:
        for t in sides:
            box(
                (s * w * 0.5, t * d * 0.5, z * 0.5), (0.211, 0.198, z), sillstone, 0.008
            )


def botanical():
    edit(
        "Joined a planted winter garden to the drawing room. The lean iron glazing bars carry individual lights and a stepped finial. Pots and a slatted plant bench can be removed together."
    )
    w, d, h = 7.3, 6.8, 3.491
    z = floor0 + h
    plinth(w, d, c="95867d")
    level(
        w,
        d,
        floor0,
        h,
        "f9dfb1",
        [
            [entry(-1.591, c=juniper, number="6"), opening(1.689, 2.643, 0.007, 2.546)],
            simple_row([-1.658, 1.659], "shut", juniper),
            simple_row([-2.156, 0, 2.156], "drape", w=1.432, h=1.829),
            [hatch(-0.324, 2.591, 0.766, 1.862, "leaf", juniper, cols=4)],
        ],
        sockle=True,
        cornice=oldwhite,
    )
    hip_roof(w, d, z, 2.164, verdigris, style="metal")
    coalstack((-1.761, 0.811, z + 0.701), 2.264, "9c4630", 1)
    with at((1.699, -d * 0.5 - 1.115, 0)):
        a, b = 3.345, 2.354
        plinth(a, b, 0.158, sillstone)
        for j, l in four_sides(a, b):
            if j == 2:
                continue
            box((0, 0, 0.352), (l, 0.177, 0.407), sillstone, 0.019)
            box((0, 0, 0.539), (l + 0.13, 0.239, 0.096), juniper, 0.007)
            with at((0, 0, 1.529)):
                frame_lite(l - 0.073, 1.962, juniper, 5 if j == 0 else 4, 2, 0.128)
            for s in sides:
                box((s * l * 0.5, 0, 1.335), (0.127, 0.116, 2.384), juniper, 0.007)
        with at((0, 0, 2.542)):
            glass_roof(a, b, 0.807, juniper)
            for y in row(7, b / 6):
                cyl((0, y, 0.934), 0.079, 0.24, brass, n=7, r2=0.014)
        with part("Plants"):
            planks(
                (0, -0.754, 0.64), (2.874, 0.577, 0.085), pitchpine, n=4, along=False
            )
            for x in row(3, 1.248):
                for y in [-0.888, -0.591]:
                    box((x, y, 0.401), (0.073, 0.077, 0.486), firbeam, 0.006)
            for j, x in enumerate(row(5, 0.531)):
                garden_pot(
                    x,
                    -0.759,
                    0.68,
                    terracotta if j % 2 else verdigris,
                    0.248 - 0.046 * (j % 2),
                )
            garden_pot(-1.047, 0.24, 0.156, terracotta, 0.391)
        little_flowers((0, -1.393, 0.391), a - 0.251, oldwhite, n=9)
    lantern_bracket((-0.584, -d * 0.5 - 0.094, 2.383), 0.91)


def terra_roof():
    edit(
        "Gave the terrace house an accessible rooftop doorway, a vine pergola and a striped chaise. The cast bands round the stair lantern and balcony piers echo the blue steel rails."
    )
    w, d = 8.6, 7.21
    h = 3.294
    z = floor0 + 2 * h
    plinth(w, d)
    for k in range(2):
        z0 = floor0 + k * h
        a = (
            hatch(2.0296, 1.546, 0.109, 2.566, "drape", fg=dusty, rows=4)
            if k
            else entry(2.0296, c=vermilion, number="63")
        )
        level(
            w,
            d,
            z0,
            h,
            "ffecd0",
            [
                [a, hatch(-1.491, 3.962, 0.783, 1.771, "plain", fg=dusty, cols=5)],
                [
                    hatch(-1.893, 1.732, 1.03, 1.406, fg=dusty),
                    hatch(1.417, 1.892, 1.439, 0.736, cols=3, rows=1, fg=dusty),
                ],
                simple_row([-2.417, 0.067, 2.699], "drape", w=1.614, fg=dusty),
                simple_row([-1.707, 1.808], "plain", w=2.251, fg=dusty, cols=3),
            ],
            sockle="b89c84" if not k else False,
            cornice="e2b689",
        )
        if k == 0:
            slab(w, d, z0 + h, 0.164, trim)
        with at((0, 0, z0 + h - 0.272)):
            flue_course(w, d, 0, "e7cd9f")
    balcony((-0.124, -d * 0.5, floor0 + h + 0.071), 8.538, 1.116, dusty)
    # Keep the roof walkable and clear in front of the roof access door.
    flat_coping(w, d, z, oldwhite)
    with at((1.493, 1.701, z + 0.175)):
        a, b = 3.812, 2.941
        level(
            a,
            b,
            0,
            2.697,
            apricot,
            [
                [
                    entry(
                        -0.436,
                        w=1.142,
                        c=dusty,
                        number="63",
                        name="RoofDoor",
                        key="Terrace",
                        stepstone=False,
                    ),
                    hatch(0.986, 0.831, 1.191, 1.093, cols=1, fg=dusty),
                ],
                [hatch(0, 1.693, 1.237, 0.853, fg=dusty, cols=3)],
                [hatch(0.156, 2.196, 1.341, 0.673, fg=dusty, rows=1, cols=4)],
                [],
            ],
        )
        flat_coping(a, b, 2.704, oldwhite, 0.211, name="TowerLid")
    with at((-2.081, 0.836, z + 0.174)):
        for s in sides:
            for t in sides:
                box(
                    (s * 1.468, t * 1.638, 1.096),
                    (0.117, 0.131, 2.196),
                    oldwhite,
                    0.008,
                )
            box((s * 1.468, 0, 2.181), (0.143, 3.747, 0.197), dusty, 0.012)
        for y in row(11, 0.355):
            box((0, y, 2.339), (3.441, 0.129, 0.188), oldwhite, 0.009)
        for j in range(3):
            for k in range(6):
                ell(
                    (-1.483 + j * 0.173, -1.483 + k * 0.421, 2.415 + j * 0.042),
                    (0.331, 0.391, 0.127),
                    stain("739542", 0.193),
                    n=7,
                    m=4,
                )
        with at((-0.168, -0.221, 0.342), (0, 0, -0.421)):
            for s in sides:
                box((s * 0.352, 0, 0), (0.063, 1.811, 0.087), firbeam, 0.007)
                beam(
                    (s * 0.352, 0.246, 0),
                    (s * 0.352, 0.811, 0.556),
                    0.067,
                    firbeam,
                    0.004,
                )
                for t in sides:
                    box(
                        (s * 0.352, t * 0.611, -0.171),
                        (0.064, 0.066, 0.349),
                        firbeam,
                        0.006,
                    )
            for j, x in enumerate(row(7, 0.094)):
                strip(
                    [(x, -0.912, 0.056), (x, 0.22, 0.056), (x, 0.801, 0.603)],
                    0.093,
                    0.046,
                    "Faa3929" if j % 2 else "Ff4dcab",
                )
    for x in (-2.396, 2.483):
        garden_pot(x, -3.062, z + 0.176, verdigris, 0.337)
    with at((0, -3.621, z + 0.352)):
        garden_rail(8.349, 0.724, dusty, "plain")
    lantern_bracket((3.029, -d * 0.5 - 0.077, 2.162), 0.768)


def manor_east():
    edit(
        "Set a lower dining room and projecting bay off the apricot main house. Carved a porch with a recessed arch, return windows and a raised stone sill below the bedroom loggia."
    )
    w, d = 9.6, 7.3
    z = floor0 + 2 * step
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        step,
        "f2ae78",
        [
            [
                entry(0, w=1.449, c=vermilion, number="2"),
                opening(-3.168, 2.173, 0.697, 1.97),
                hatch(3.135, 1.481, 0.971, 1.647, "screen", juniper),
            ],
            [hatch(1.896, 1.579, 1.056, 1.493, "stone")],
            simple_row([-3.204, 0, 3.204], "leaf", juniper, w=1.413, h=1.643),
            simple_row([-1.837, 1.854], "stone", w=1.593, h=1.728),
        ],
        sockle="b6a797",
        cornice=oldwhite,
    )
    slab(w, d, floor0 + step, 0.178, oldwhite)
    level(
        w,
        d,
        floor0 + step,
        step,
        "f8c48d",
        [
            [
                hatch(0, 1.81, 0.21, 2.487, "drape", cols=3, rows=4),
                *simple_row([-3.161, 3.161], "screen", juniper, w=1.322, h=1.617),
            ],
            simple_row([-1.621, 1.616], "slat", juniper),
            simple_row([-3.215, 0, 3.215], "stone", w=1.408, h=1.685),
            simple_row([-1.845, 1.843], "slat", juniper, w=1.464, h=1.763),
        ],
        cornice=oldwhite,
    )
    hip_roof(w, d, z, 2.69, terracotta, e=0.537)
    with at((0, -d * 0.5, 0)):
        with at((-3.17, 0, 0)):
            porch_bay(2.804, 1.399, 2.838, 0.012, apricot, terracotta, oldwhite)
        box((0, -0.977, 0.082), (3.078, 2.161, 0.161), sillstone, 0.019)
        with at((0, -1.839, 0.16)):
            stone_arch(2.485, 2.262, 0.681, oldwhite)
        for s in sides:
            beam(
                (s * 1.377, -1.956, 3.297),
                (s * 1.377, 0.011, 3.297),
                0.269,
                oldwhite,
                0.011,
            )
            lantern_bracket((s * 1.066, -0.088, 2.362), 0.811)
        box((0, -0.974, 3.437), (3.257, 2.23, 0.248), oldwhite, 0.019)
        with at((0, -1.985, 3.563)):
            garden_rail(2.995, 0.899, iron)
        for s in sides:
            with at((s * 1.496, -0.993, 3.563), (0, 0, P / 2)):
                garden_rail(1.985, 0.899, iron)
    with at((7.004, -0.723, 0)):
        a, b = 4.407, 4.609
        plinth(a, b)
        level(
            a,
            b,
            0.166,
            3.512,
            "f3b97e",
            [
                [hatch(0, 2.561, 0.91, 1.827, "stone", cols=4)],
                simple_row([-1.096, 1.104], "stone", w=1.434, h=1.817),
                [hatch(0, 2.331, 0.889, 1.877, "drape", cols=3)],
                None,
            ],
            sockle=True,
        )
        hip_roof(a, b, 3.678, 1.142, terracotta, e=0.26, name="Wing")
    coalstack((-3.629, 0.935, z + 0.518), 2.306, "ae6137")


def apiary_roof():
    edit(
        "Changed the plan to a true six-sided cottage and stepped the thatch courses over the eaves. The warm yellow door, honeycomb grille and painted hive stand are visible from the approach."
    )
    r = 2.818
    a = r * tan(P / 6) * 2
    h = 3.035
    with at(rot=(0, 0, -P / 2 - P / 6)):
        cyl((0, 0, 0.076), r / cos(P / 6) + 0.143, 0.153, sillstone, n=6, b=0.021)
    for j in range(6):
        with at(rot=(0, 0, j * P / 3)), at((0, -r, 0.153)):
            if j == 0:
                front = [
                    entry(0, w=1.258, c=board("e69320"), number="8", stepstone=False)
                ]
            elif j == 3:
                front = [hatch(0, 1.371, 1.312, 1.027, "slat", juniper)]
            else:
                front = [
                    hatch(
                        0,
                        1.341,
                        0.886,
                        1.551,
                        "drape",
                        fg=board("7a4e27"),
                        cols=2,
                        rows=2,
                    )
                ]
            bond(a, h, front, "f7d889")
            box((a * 0.5, 0, h * 0.5), (0.209, 0.237, h), firbeam, 0.012)
            box((0, -0.047, h - 0.179), (a + 0.099, 0.135, 0.235), firbeam, 0.008)
            if j == 0:
                for s in sides:
                    lantern_bracket((s * 1.127, -0.084, 2.451), 0.837)
                box((0, -0.344, -0.081), (1.871, 0.873, 0.147), sillstone, 0.023)
            else:
                dado(a, 0.571, "cc9660", -a * 0.5, a * 0.5)
                if j in (1, 5):
                    little_flowers(
                        (0, -0.213, 0.669),
                        1.467,
                        pitchpine,
                        buds=("ffc419", "ef821a", "fdb832"),
                    )
    with part("Roof", (0, 0, h + 0.147)), at(
        (0, 0, h + 0.143), rot=(0, 0, -P / 2 - P / 6)
    ):
        r0 = r / cos(P / 6) + 0.571
        for j in range(9):
            q = j / 9
            r1 = r0 * (1 - q) ** 0.826
            r2 = r0 * (1 - q - 1 / 9) ** 0.826 if j < 8 else 0.089
            cyl(
                (0, 0, 0.343 * j + 0.157),
                r1 + 0.174,
                0.395,
                stain("b97432", 0.077),
                n=6,
                b=0.036,
                r2=r2,
            )
            cyl(
                (0, 0, 0.343 * j - 0.015),
                r1 + 0.165,
                0.081,
                stain("e2a853", 0.079),
                n=6,
                b=0.009,
                r2=r1 + 0.176,
            )
        ell((0, 0, 3.138), (0.277, 0.277, 0.293), brass, n=14)
        for x, y in circle(6):
            tube(
                [
                    (
                        (r0 * (1 - k / 8) ** 0.826 + 0.121) * x,
                        (r0 * (1 - k / 8) ** 0.826 + 0.121) * y,
                        3.115 * k / 8 + 0.031,
                    )
                    for k in range(9)
                ],
                0.072,
                board("845027"),
                n=7,
            )
    # Low hive, just off the paved entry.
    with at((2.453, -2.027, 0), (0, 0, 0.512)):
        for x in sides:
            for y in sides:
                box(
                    (x * 0.337, y * 0.309, 0.212), (0.077, 0.086, 0.415), firbeam, 0.007
                )
        box((0, -0.111, 0.417), (0.879, 1.014, 0.093), pitchpine, 0.011)
        for j, c in enumerate([juniper, oldwhite, board("eda438")]):
            box((0, 0, 0.576 + j * 0.237), (0.816, 0.78, 0.231), c, 0.012)
            box((0, -0.397, 0.57 + j * 0.237), (0.25, 0.037, 0.042), choc, 0.005)
        box((0, 0, 1.216), (0.973, 0.961, 0.109), tin, 0.016)
        for j in range(6):
            x = 0.267 * cos(j * T / 6)
            z = 0.267 * sin(j * T / 6)
            with at((x, -0.417, 0.806 + z)):
                tube(
                    [(u * 0.154, 0, v * 0.154) for u, v in circle(6)],
                    0.022,
                    brass,
                    loop=True,
                    n=5,
                )


def poultry_vane(p, key="Vane"):
    with at(p):
        cyl((0, 0, 0.444), 0.056, 0.933, tin, n=9)
        for j in (0, 1):
            box((0, 0, 0.559), (1.24, 0.044, 0.039), brass, 0, (0, 0, j * P / 2))
        ell((0, 0, 0.829), 0.125, brass, n=12)
        with part(key, (0, 0, 1.034)):
            cyl((0, 0, 1.084), 0.058, 0.257, brass, n=8, b=0.006)
            with at((0, 0, 1.043)):
                box(O, (1.849, 0.066, 0.081), brass, 0.011)
                poly(
                    [(0.754, 0.225), (1.207, 0), (0.754, -0.225), (0.816, 0)],
                    0,
                    0.064,
                    brass,
                    F,
                )
                poly(
                    [
                        (-0.718, 0),
                        (-0.893, 0.237),
                        (-1.234, 0.182),
                        (-1.081, 0.008),
                        (-1.213, -0.184),
                        (-0.899, -0.204),
                    ],
                    0,
                    0.052,
                    brass,
                    F,
                )
                # Cock and curved tail in pierced copper sheet.
                poly(
                    [
                        (-0.28, 0.157),
                        (-0.407, 0.318),
                        (-0.468, 0.55),
                        (-0.71, 0.498),
                        (-0.673, 0.663),
                        (-0.491, 0.769),
                        (-0.382, 0.73),
                        (-0.498, 0.91),
                        (-0.269, 0.876),
                        (-0.135, 0.558),
                        (0.053, 0.544),
                        (0.154, 0.793),
                        (0.301, 0.871),
                        (0.294, 0.984),
                        (0.403, 0.93),
                        (0.502, 1.009),
                        (0.518, 0.899),
                        (0.607, 0.797),
                        (0.785, 0.704),
                        (0.564, 0.678),
                        (0.539, 0.568),
                        (0.387, 0.568),
                        (0.337, 0.294),
                        (0.19, 0.169),
                    ],
                    0,
                    0.06,
                    "Mbc693e",
                    F,
                )
                disk((0.457, 0, 0.786), 0.046, 0.068, ink, Y, 0, 8)
                for t in sides:
                    beam(
                        (0.079 * t, 0, 0.205),
                        (0.114 * t, 0, 0.027),
                        0.049,
                        brass,
                        0.004,
                    )
                    with at((0, t * 0.041, 0.371), rot=(0, 0.285, 0)):
                        ell(O, (0.28, 0.044, 0.116), brass, n=9, m=4)
        motion(key, "y")


def weathervane():
    edit(
        "Cut the cockerel and arrow out of hammered copper and balanced them on a free spindle. The blue double-height facade now has recessed shutters and an airy porch with a cross brace."
    )
    w, d = 6.21, 6.31
    z = floor0 + step * 2
    plaster_c = "9bc1b8"
    plinth(w, d)
    for j in range(2):
        z0 = floor0 + j * step
        level(
            w,
            d,
            z0,
            step,
            plaster_c,
            [
                [
                    (
                        hatch(0, 1.054, 1.346, 1.183, "drape")
                        if j
                        else entry(0, c=cornblue, number="29")
                    ),
                    *simple_row(
                        [-2.04, 2.04],
                        "leaf",
                        oldwhite,
                        w=1.002,
                        h=1.492,
                        fg=cornblue,
                        pot=j == 0,
                    ),
                ],
                simple_row([-1.542, 1.58], "drape" if j == 1 else "stone", w=1.457),
                [
                    hatch(-1.609, 1.264, 1.197, 1.308, "shut", oldwhite),
                    hatch(1.448, 1.072, 0.892, 1.566, "leaf", oldwhite),
                ],
                simple_row([-1.88, 0.914], "plain", w=1.498, cols=3),
            ],
            sockle=(j == 0),
            cornice="efe1ca",
        )
        slab(w, d, z0 + step, 0.114, trim)
    gable(w, d, z, 2.975, plaster_c, "b24b34", rim=oldwhite, ends="round")
    ridge_porch(
        (0, -d * 0.5 - 0.028, 0), 2.384, 1.077, 2.719, oldwhite, terracotta, 0.701
    )
    poultry_vane((0, -1.189, z + 3.176))
    downspout(w * 0.5 + 0.182, 2.317, z - 0.514, 0.397, 0)
    with at((1.146, d * 0.5 + 0.1, 0), rot=(0, 0, P)):
        garden_pot(-0.579, -0.389, 0.003, saffron, 0.362)
        garden_pot(0.143, -0.316, 0, verdigris, 0.284)


def potsdam():
    edit(
        "Set a wide attic light into a dark steep roof, with a line of return cornices, narrow brick infill, a glazed oriel and a bottle-green balcony above the garden door."
    )
    w, d = 8.48, 7.63
    z = floor0 + step * 2
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        step,
        "fbe7c1",
        [
            [entry(2.0352, c=juniper, number="27"), opening(-1.516, 2.467, 0.769, 1.7)],
            simple_row([-2.412, 0, 2.412], "hood", w=1.161),
            simple_row([-2.654, 0, 2.654], "slat", juniper, w=1.244),
            simple_row([-1.723, 1.73], "shut", juniper, w=1.337),
        ],
        firbeam,
        sockle="ae8b78",
    )
    slab(w, d, floor0 + step, 0.194, stain(firbeam))
    level(
        w,
        d,
        floor0 + step,
        step,
        cottage_white,
        [
            [
                hatch(2.032, 1.374, 0.232, 2.378, "drape", rows=3),
                hatch(-2.868, 1.231, 0.931, 1.528, "hood"),
                hatch(-0.607, 1.321, 0.937, 1.529, "hood"),
            ],
            simple_row([-2.414, 0, 2.414], "stone", w=1.208),
            simple_row([-2.619, 0, 2.615], "slat", juniper, w=1.255),
            simple_row([-2.006, 2.056], "hood", w=1.39),
        ],
        firbeam,
    )
    with at((0, -d * 0.5, 0)):
        with at((-1.536, 0, 0)):
            porch_bay(3.452, 1.397, 2.921, 0, "f9e5ca", shale, firbeam, False)
        balcony((2.023, -0.009, 3.444), 3.307, 1.146, juniper, True)
        lantern_bracket((3.11, -0.077, 2.438), 0.929)
    for s in sides:
        for t in sides:
            x, y = 4.24 * s, 3.815 * t
            box((x, y, 1.781), (0.359, 0.362, 3.2), firbeam, 0.01)
            for k in range(11):
                box(
                    (x, y, 0.698 + k * 0.214),
                    (0.384, 0.402, 0.191),
                    stain("ac4e38"),
                    0.006,
                )
    slab(w, d, z, 0.13, firbeam)
    gable(
        w,
        d,
        z,
        3.804,
        "f8d7a8",
        shale,
        False,
        firbeam,
        "struts",
        profile="slate",
        over=0.328,
    )
    dormer_head(
        (-0.341, -3.574, z + 0.263),
        3.954,
        1.967,
        0.872,
        2.169,
        cottage_white,
        verdigris,
        oldwhite,
        4,
    )
    coalstack((2.876, 1.186, z + 1.861), 2.76, "935845")


def climbing_rose():
    edit(
        "Trained climbing roses along the projecting arbor and made the front threshold deep enough to stand under the canopy. Biscuit brickwork, a small rose window and a tiled back porch finish the garden wall."
    )
    w, d = 7.7, 6.07
    h = 3.573
    z = floor0 + h
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        h,
        "ffe0b6",
        [
            [
                entry(0, w=1.359, c=board("913757"), number="11", stepstone=False),
                *simple_row(
                    [-2.608, 2.608],
                    "drape",
                    w=1.453,
                    h=1.561,
                    pot=dict(buds=("f89094", "fff3c2", "da3556")),
                ),
            ],
            simple_row([-1.525, 1.525], "leaf", juniper, w=1.211),
            [
                hatch(-2.343, 1.131, 1.273, 1.265, "slat", juniper),
                entry(0.059, c=juniper, number="11", name="Kitchen", key="Back"),
                hatch(2.263, 1.294, 0.926, 1.496, "slat", juniper),
            ],
            simple_row([-0.998, 1.155], "stone", w=1.427, h=1.427),
        ],
        sockle="c19e87",
        cornice=oldwhite,
    )
    gable(w, d, z, 2.449, "f9d4a4", "c25d58", rim=board("964139"))
    arbor((0, -d * 0.5 - 0.706, 0), 3.03, 2.975, juniper)
    box((0, -d * 0.5 - 0.747, 0.081), (3.141, 1.581, 0.167), sillstone, 0.011)
    with at((0, d * 0.5 + 0.046, 0), rot=(0, 0, P)):
        ridge_porch((0.059, 0, 0), 2.222, 0.926, 2.689, juniper, "ba594e", 0.653, False)
        garden_pot(-1.339, -0.446, 0, terracotta, 0.329)
    coalstack((2.172, 0.967, z + 0.627), 2.461, "bf663e", 1)


def stream_house():
    edit(
        "Lifted the house onto braced piers with split timber decking. Ten treads and paired rails connect the street socket to the landing above flood level. Added a life ring and a tied-up fishing rod on the return."
    )
    w, d, z, h = 7.4, 8.9, 1.868, 3.296
    end = z + h
    for x in row(3, 3.588):
        for y in row(5, 2.439):
            cyl((x, y, 0.139), 0.33, 0.278, basalt, n=8, b=0.018)
            box((x, y, z * 0.5), (0.222, 0.24, z), firbeam, 0.019)
            box((x, y, 0.351), (0.267, 0.286, 0.178), iron, 0.009)
            for t in sides:
                if abs(y + t * 1.1) < 4.998:
                    beam(
                        (x, y, 0.698),
                        (x, y + t * 1.082, 1.672),
                        0.124,
                        pitchpine,
                        0.009,
                    )
        box((x, 0, z - 0.184), (0.177, 10.819, 0.226), firbeam, 0.013)
    for y in row(8, 1.43):
        box((0, y, z - 0.179), (8.548, 0.158, 0.199), firbeam, 0.011)
    planks((0, -0.268, z - 0.06), (8.48, 11.203, 0.12), pitchpine, 44, False)
    yard_steps((-1.369, -5.918, 0), 1.753, z, 10, 3.328, oldwhite, pitchpine)
    socket("Street", (-1.369, -9.386, 0.005))
    for x, u in [(-3.222, 1.887), (1.861, 4.451)]:
        with at((x, -5.788, z)):
            garden_rail(u, 0.969, oldwhite, "cross")
    for s in sides:
        with at((s * 4.146, -0.266, z), rot=(0, 0, P / 2)):
            garden_rail(11.047, 0.969, oldwhite, "bar")
    with at((0, 5.211, z)):
        garden_rail(8.239, 0.969, oldwhite, "cross")
    level(
        w,
        d,
        z,
        h,
        "78afc1",
        [
            [
                entry(-1.369, c=cornblue, number="73", stepstone=False),
                hatch(1.647, 1.591, 0.903, 1.477, "leaf", oldwhite, fg=dusty),
            ],
            simple_row([-2.749, 0, 2.781], "drape", w=1.336),
            [
                hatch(-1.663, 1.538, 1.049, 1.424, "shut", oldwhite),
                hatch(1.477, 1.502, 0.907, 1.494, "plain"),
            ],
            [
                hatch(-2.624, 1.108, 0.89, 1.54),
                hatch(1.878, 2.079, 1.216, 1.078, "stone", cols=3),
            ],
        ],
        oldwhite,
    )
    slab(w, d, end, 0.156, dusty)
    gable(
        w, d, end, 2.216, "74a1b4", "3d6583", False, oldwhite, "slats", profile="seam"
    )
    with at((2.985, -5.894, z + 0.665), rot=(P / 2, 0, 0)):
        for j in range(12):
            arc(
                O,
                0.376,
                0.094,
                "e5512e" if j % 3 else ivory,
                j * P / 6,
                (j + 1) * P / 6,
                Z,
                n=6,
                k=7,
            )
        tube(
            [(0, 0.39, 0.017), (0.059, 0.436, -0.177), (0, 0.091, -0.13)],
            0.024,
            "d5b477",
        )
    with at((4.091, -3.08, z)):
        stick(O, (0.157, 1.171, 2.584), 0.037, board("ca954c"), 0.018, n=8)
        disk((0.032, 0.318, 0.582), 0.084, 0.14, brass, X, n=12)
        for j in [0, 3]:
            tube(
                [
                    (0, 0.148 + j * 0.133, 0.322 + j * 0.317),
                    (-0.117, 0.131 + j * 0.133, 0.279 + j * 0.317),
                    (0.084, 0.13 + j * 0.133, 0.263 + j * 0.317),
                ],
                0.019,
                sand,
                n=6,
            )


def finca():
    edit(
        "Worked three open sandstone arches into the veranda, with return columns and cool recessed blue shutters beneath a low terracotta hip. Glazed a kitchen door opposite the tiled entry."
    )
    w, d, h = 10.5, 6.2, 3.609
    z = floor0 + h
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        h,
        cottage_white,
        [
            [
                entry(0, w=1.558, c=board("31778e"), number="16", stepstone=False),
                *simple_row([-3.264, 3.264], "screen", dusty, w=1.41, h=1.768),
            ],
            simple_row([-1.446, 1.412], "slat", dusty, w=1.228, h=1.624),
            [
                entry(-1.782, c=dusty, key="Back", name="Kitchen", number="16"),
                hatch(1.628, 2.362, 1.224, 1.291, "drape", cols=4),
                hatch(-3.94, 0.913, 1.348, 0.882),
            ],
            [hatch(0.316, 2.029, 0.923, 1.797, "slat", dusty, cols=3)],
        ],
        sockle="ebcd9e",
        cornice="d59667",
    )
    hip_roof(w, d, z, 2.043, "c85734", flat=0.106, e=0.472)
    with at((0, -d * 0.5, 0)):
        box((0, -1.183, 0.078), (10.327, 2.383, 0.16), stone, 0.024)
        box((0, -1.163, 0.151), (10.419, 2.366, 0.029), "deb48a", 0.006)
        for x in row(3, 3.334):
            with at((x, -2.056, 0.163)):
                stone_arch(3.066, 1.926, 0.735, "ffe3ae", sides if x < -0.1 else (1,))
        # Clay-tiled lean-to roof drains out toward the courtyard.
        with at((0, -0.01, 3.597), (0.221, 0, 0), scale=(1, -1, 1)):
            roof_pane(10.841, 2.657, "ba492b", "pantile", oldwhite)
        for x in row(4, 3.334):
            beam((x, -0.037, 3.476), (x, -2.091, 3.029), 0.154, firbeam, 0.012)
        for s in sides:
            garden_pot(s * 2.639, -2.889, 0, dusty, 0.391)
            garden_pot(s * 2.073, -2.627, 0, "c46c38", 0.281)
    coalstack((3.871, 1.717, z + 0.416), 1.687, "f8e7cd", 1)


def grange():
    edit(
        "Opened the old stone extension into a full vehicle bay. Two glazed red doors pivot out onto the forecourt. The cottage and workshop share a ridge line and separate entry markers."
    )
    w, d = 8.83, 7.14
    first = step + 0.206
    z = floor0 + first + step
    plinth(w, d)
    # Opening through the main wall with a separated workshop inside.
    level(
        w,
        d,
        floor0,
        first,
        "b0a08d",
        [
            [
                opening(-2.133, 3.891, 0.0, first),
                entry(2.3046, c=vermilion, number="30"),
                hatch(0.708, 0.893, 1.201, 1.265, "plain"),
            ],
            simple_row([-1.539, 1.608], "stone", w=1.649),
            simple_row([-2.891, 0.167, 2.933], "hood", w=1.287),
            simple_row([-1.967, 1.946], "stone", w=1.597, h=1.453, cols=3),
        ],
        firbeam,
    )
    slab(w, d, floor0 + first)
    box((-0.069, 0, floor0 + first * 0.5), (0.188, d, first), sillstone, 0.008)
    level(
        w,
        d,
        floor0 + first,
        step,
        "c4b29d",
        [
            [hatch(2.091, 1.744, 0.897, 1.718, "screen", vermilion, cols=3)],
            simple_row([-1.646, 1.647], "shut", vermilion, w=1.162),
            simple_row([-2.896, 0, 2.896], "stone", w=1.283),
            simple_row([-1.683, 1.686], "stone"),
        ],
        firbeam,
    )
    gable(
        w,
        d,
        z,
        2.724,
        "bdab92",
        shale,
        profile="slate",
        over=0.461,
        rim=firbeam,
        ends="round",
    )
    with at((-2.133, -d * 0.5 - 0.871, 0)):
        a, b = 4.196, 1.842
        plinth(a, b, floor0 + 0.0008, c="a69787")
        with at((0, -b * 0.5 - 0.101, 0), rot=SIDE):
            poly(
                [(-1.448, 0), (0.046, 0), (0.046, 0.165), (-1.448, 0.009)],
                0,
                3.524,
                "ada79e",
            )
        level(
            a,
            b,
            floor0,
            3.746,
            "c4b29d",
            [
                [
                    swing_pair(
                        0,
                        3.637,
                        0,
                        3.114,
                        vermilion,
                        oldwhite,
                        "Gate",
                        "Garage",
                        True,
                        3,
                        2.992,
                        3.869,
                    )
                ],
                [],
                None,
                [],
            ],
            firbeam,
        )
        gable(
            a,
            b,
            3.907,
            1.619,
            "cab9a6",
            shale,
            rim=firbeam,
            profile="seam",
            name="BayRoof",
            over=0.252,
            seam_stop=0.019,
            ends="round",
        )
        socket("Park", (0, 2.52, 0.168))
        for s in sides:
            x = 2.043 * s
            for j in range(5):
                box(
                    (x, -b * 0.5 - 0.133, 0.285 + 0.284 * j),
                    (0.194, 0.084, 0.251),
                    stain(sillstone),
                    0.011,
                )
    coalstack((2.512, 1.45, z + 0.607), 2.497, "958475", 2)
    lantern_bracket((3.323, -d * 0.5 - 0.106, 2.436), 0.86)


def old_mails():
    edit(
        "Built a former post office with a glazed sorting porch, a bank of delivery slots and a brass envelope on a hanging sign. The small red wall box and lamp mark the original street entrance."
    )
    w, d = 6.59, 7.1
    z = floor0 + step * 2
    plinth(w, d)
    terrarossa = "ca7151"
    for k in range(2):
        z0 = floor0 + step * k
        face = [
            (
                hatch(0, 1.114, 0.936, 1.461, "shut", juniper)
                if k
                else entry(0, c=juniper, number="31")
            )
        ]
        face += simple_row(
            [-2.018, 2.018], "drape" if k else "plain", w=1.401, h=1.516, cols=2
        )
        level(
            w,
            d,
            z0,
            step,
            terrarossa,
            [
                face,
                simple_row([-1.613, 1.677], "hood", w=1.281, h=1.613),
                simple_row([-1.771, 1.743], "slat", juniper, w=1.281),
                simple_row([-2.211, 0, 2.211], "drape", w=1.216, fg=juniper),
            ],
            cornice=oldwhite,
            sockle=not k,
        )
        slab(w, d, z0 + step, 0.133, firbeam)
        for s in sides:
            for t in sides:
                for j in range(7):
                    box(
                        (w * 0.5 * s, d * 0.5 * t, z0 + 0.666 + j * 0.361),
                        (0.397 if j % 2 else 0.231, 0.252 if j % 2 else 0.409, 0.321),
                        stain("b35f43", 0.126),
                        0.008,
                    )
    gable(
        w,
        d,
        z,
        3.091,
        terrarossa,
        "8b4533",
        False,
        oldwhite,
        "slats",
        profile="slate",
        over=0.409,
    )
    dormer_head(
        (0, -3.262, z + 0.196),
        2.426,
        1.6,
        0.719,
        2.113,
        terrarossa,
        "8f4d3c",
        oldwhite,
        3,
    )
    coalstack((2.301, 1.387, z + 1.062), 2.807, "b4583b")
    with at((0, -0.5 * d - 0.044, 0)):
        box((0, -1.017, 0.081), (5.891, 1.951, 0.166), sillstone, 0.019)
        with at((0, 0, 3.159), (0.178, 0, 0), scale=(1, -1, 1)):
            roof_pane(6.069, 2.318, verdigris, "seam", juniper)
        for s in sides:
            x = s * 2.701
            box((x, -1.872, 1.502), (0.161, 0.157, 2.707), juniper, 0.016)
            beam(
                (x, -1.872, 1.977), (x - s * 0.791, -1.872, 2.705), 0.118, juniper, 0.01
            )
            beam((x, -1.872, 2.142), (x, -1.055, 2.873), 0.119, juniper, 0.01)
            box((x, -1.872, 0.309), (0.264, 0.263, 0.295), oldwhite, 0.01)
        box((0, -1.876, 2.713), (5.657, 0.187, 0.163), juniper, 0.01)
        with at((-2.01, -0.334, 0.188)):
            box((0, 0, 0.467), (1.587, 0.52, 0.943), firbeam, 0.012)
            box((0, -0.041, 0.931), (1.668, 0.674, 0.081), pitchpine, 0.013)
            for x in row(4, 0.37):
                for h in row(3, 0.263):
                    box(
                        (x, -0.261, h + 0.464),
                        (0.336, 0.068, 0.23),
                        stain(pitchpine),
                        0.007,
                    )
                    box((x, -0.296, h + 0.479), (0.194, 0.021, 0.053), iron, 0.005)
                    disk((x, -0.323, h + 0.401), 0.024, 0.057, brass, n=8)
        with at((2.711, -2.176, 1.828), rot=(0, 0, P / 2)):
            box((0, 0.314, 0.551), (0.069, 0.664, 0.074), iron, 0.006)
            flat_panel((0, 0, 0), 1.045, 0.836, 0.094, 0.092, juniper)
            for s in sides:
                box((0, s * 0.049, 0), (0.789, 0.038, 0.494), sillstone, 0.011)
                for v in sides:
                    beam(
                        (0.391 * v, s * 0.083, 0.226),
                        (0, s * 0.083, -0.056),
                        0.042,
                        brass,
                        0.006,
                    )
            for x in sides:
                tube(
                    [(x * 0.342, 0, 0.376), (x * 0.342, 0, 0.589), (0, 0, 0.552)],
                    0.027,
                    iron,
                )
        box((1.019, -0.149, 1.592), (0.416, 0.267, 0.486), vermilion, 0.035)
        box((1.019, -0.166, 1.867), (0.479, 0.306, 0.119), vermilion, 0.027)
        box((1.019, -0.288, 1.698), (0.301, 0.026, 0.059), iron, 0.011)
        lantern_bracket((-0.974, -0.046, 2.466), 0.896)


def gingerbread():
    edit(
        "Gave the corner house a projecting tea-room turret and a broad veranda with scalloped spandrels. Overlapping fish-scale boards soften the gable above the rose-coloured door."
    )
    w, d = 7.89, 8.2
    h = 3.494
    z = floor0 + h * 2
    plinth(w, d)
    mintwash = "acd0ae"
    cherrywood = board("994051")
    for k in range(2):
        z0 = floor0 + h * k
        if k:
            front = [
                hatch(-1.839, 1.772, 0.913, 1.801, "hood", cols=3, rows=3),
                hatch(0.047, 1.011, 1.051, 1.662, "drape", cols=1, rows=3),
            ]
        else:
            front = [
                entry(-1.98, c=cherrywood, number="45", stepstone=False),
                hatch(-0.02, 1.337, 0.871, 1.834, "drape", rows=3),
            ]
        level(
            w,
            d,
            z0,
            h,
            mintwash,
            [
                front,
                simple_row([-0.476, 2.184], "hood", w=1.374, h=1.761, rows=3),
                simple_row([-2.441, 0, 2.443], "hood", w=1.342, h=1.731, rows=3),
                simple_row([-2.633, 0, 2.638], "hood", w=1.429, h=1.664, rows=3),
            ],
            cornice=oldwhite,
            sockle=not k,
        )
        slab(w, d, z0 + h, 0.129, oldwhite)
        flue_course(w, d, z0 + h - 0.157, cherrywood)

    def gable_lace(t):
        r = 3.86
        for j in range(9):
            z1 = 0.133 + j * 0.401
            extent = w * 0.5 * (1 - (z1 + 0.074) / r) - 0.101
            n = max(1, ceil(extent * 2 / 0.338))
            pitch = extent * 2 / n
            for x in row(n, pitch):
                with at((x, -0.112 - 0.009 * j, z1)):
                    poly(
                        [
                            (-pitch * 0.494, 0.354),
                            (-pitch * 0.494, 0.003),
                            (-pitch * 0.34, -0.099),
                            (0, -0.147),
                            (pitch * 0.34, -0.099),
                            (pitch * 0.494, 0.003),
                            (pitch * 0.494, 0.354),
                        ],
                        0.006,
                        0.059,
                        stain("5f9990", 0.09),
                        F,
                    )
        disk((0, -0.147, 1.372), 0.82, 0.157, juniper, Y, 0, 24)
        with at((0, -0.128, 0)):
            round_window(0, 1.372, 0.782, oldwhite)

    gable(
        w,
        d,
        z,
        3.862,
        mintwash,
        "386a73",
        True,
        oldwhite,
        ends=gable_lace,
        profile="slate",
    )
    turret(
        (2.683, -3.832, 0),
        1.604,
        8.171,
        "ebb6a9",
        "386a73",
        3.206,
        oldwhite,
        8,
        2,
        (4, 5, 6),
    )
    with at((-1.579, -d * 0.5, 0)):
        box((0, -1.019, 0.084), (4.991, 2.146, 0.174), sillstone, 0.021)
        for s in sides:
            x = s * 2.283
            box((x, -1.909, 1.579), (0.153, 0.166, 2.822), oldwhite, 0.013)
            for k in (0, 0.197, 2.152, 2.302):
                box((x, -1.909, 0.423 + k), (0.212, 0.232, 0.142), cherrywood, 0.011)
            beam(
                (x, -1.909, 2.112),
                (x - s * 0.819, -1.909, 2.917),
                0.147,
                oldwhite,
                0.011,
            )
            with at((x, -1.024, 0.171), rot=(0, 0, P * 0.5)):
                garden_rail(1.779, 0.895, oldwhite)
        box((0, -1.916, 2.874), (4.764, 0.214, 0.18), oldwhite, 0.017)
        with at((0, 0, 3.418), (0.191, 0, 0), scale=(1, -1, 1)):
            roof_pane(4.937, 2.316, verdigris, "seam", oldwhite)
        for x in row(15, 0.311):
            with at((x, -2.027, 2.813)):
                poly(
                    [
                        (-0.152, 0.182),
                        (0.152, 0.182),
                        (0.152, -0.021),
                        (0.124, -0.118),
                        (0, -0.172),
                        (-0.127, -0.122),
                        (-0.152, -0.02),
                    ],
                    0,
                    0.071,
                    oldwhite,
                    F,
                )
                disk((0, -0.037, -0.014), 0.043, 0.011, cherrywood, b=0, n=9)
        lantern_bracket((0.611, -0.106, 2.441), 0.821)
    coalstack((-2.639, 1.006, z + 0.663), 3.197, "a4573f")
