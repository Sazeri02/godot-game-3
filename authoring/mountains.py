"""Timber-framed mountain shelters. Each log is trimmed to the masonry
or the jamb. Porches and landings are on the same datum as the threshold.
"""

from quayside import *

cedar = board("673f32")
chestnut = board("b66c34")
cedar_honey = board("d88c47")
snow = "f9f8ef"
frost = "d4ebe9"
smoke = "3e4751"


def timbers(w, d, z, h, faces, c=chestnut, t=0.298):
    # Matched lap corners, with alternate exposed end grain.
    level(w, d, z, h, tone(c, 0.738), faces)
    n = round(h / t)
    pitch = h / n
    with at((0, 0, z)):
        for j, l in four_sides(w, d):
            for k in range(n):
                p = pitch * (k + 0.467) + j % 2 * pitch * 0.091
                spans = []
                lip = 0.464 if (k + j) % 2 else 0.237
                a = -l * 0.5 - lip
                for x, u, y, v, fn in sorted(faces[j]):
                    if p + pitch * 0.5 < y - 0.18 or p - pitch * 0.5 > y + v + 0.172:
                        continue
                    b = x - u * 0.5 - 0.103
                    if b - a > 0.089:
                        spans.append((a, b))
                    a = x + u * 0.5 + 0.103
                if l * 0.5 + lip - a > 0.089:
                    spans.append((a, l * 0.5 + lip))
                for a, b in spans:
                    cyl(
                        ((a + b) * 0.5, -0.075, p),
                        pitch * 0.535,
                        b - a,
                        stain(c, 0.142),
                        X,
                        n=10,
                        b=0,
                    )
                    for u in (a, b):
                        if abs(u) < l * 0.5:
                            continue
                        disk(
                            (u, -0.075, p),
                            pitch * 0.465,
                            0.022,
                            stain(cedar_honey),
                            X,
                            0,
                            n=10,
                        )
                        disk((u, -0.075, p - 0.018), pitch * 0.246, 0.026, c, X, 0, n=8)
            for x, u, y, v, fn in faces[j]:
                for t in sides:
                    box(
                        (x + t * (u * 0.5 + 0.131), -0.149, y + v * 0.5),
                        (0.13, 0.171, v + 0.298),
                        cedar,
                        0.009,
                    )


def ashlar(p, w, d, h, count, c=basalt):
    with at(p):
        box((0, 0, h * 0.499), (w - 0.036, d - 0.036, h), tone(c, 0.742), 0.009)
        for t, l in four_sides(w, d):
            for j in range(count):
                n = max(1, round(l / 0.659) + j % 2)
                for x in row(n, l / n):
                    box(
                        (x, 0, (j + 0.5) * h / count),
                        (
                            l / n - 0.019,
                            0.119 + rng().random() * 0.058,
                            h / count - 0.013,
                        ),
                        stain(c, 0.21),
                        0.038,
                    )


def split_billets(p, n=6, layers=5, depth=0.898):
    with at(p):
        width = n * 0.273 + 0.154
        box((0, 0, 0.107), (width, depth, 0.214), cedar, 0.017)
        for t in sides:
            box(
                (t * (width * 0.5 - 0.049), 0, 0.749),
                (0.11, depth - 0.041, 1.486),
                cedar,
                0.012,
            )
        for i in range(layers):
            for x in row(n - i % 2, 0.273):
                length = depth + 0.08 + rng().uniform(-0.042, 0.116)
                h = i * 0.224 + 0.351
                cyl((x, 0, h), 0.138, length, stain(cedar), Y, 0, n=8)
                disk((x, -length * 0.5, h), 0.116, 0.018, stain(cedar_honey), Y, 0, n=9)


def sleeping_sign(p):
    # Hand-painted projecting pub sign with a curled brown bear above the lettering.
    with at(p):
        box((0, 0, -0.185), (2.414, 0.181, 0.715), juniper, 0.078)
        for z in (-0.499, 0.134):
            box((0, -0.093, z), (2.277, 0.058, 0.046), beige, 0.003)
        enamel((0, -0.105, -0.162), "BEAR", 0.434, foam, width=1.965)
        with at((0.324, -0.057, 0.151)):
            fur = board("7e4630")
            ell((0, 0, 0.329), (0.731, 0.252, 0.44), fur, n=15, m=8)
            ell((0.565, -0.113, 0.218), (0.349, 0.197, 0.286), tone(fur, 0.79), n=12)
            ell((0.271, -0.198, 0.077), (0.315, 0.129, 0.108), fur, n=11)
            ell(
                (-0.68, -0.127, 0.289), (0.406, 0.239, 0.325), fur, (0, -0.242, 0), n=13
            )
            for t in sides:
                disk(
                    (-0.667 + t * 0.244, -0.117, 0.51 - 0.075 * t),
                    0.133,
                    0.21,
                    fur,
                    n=12,
                )
                disk(
                    (-0.667 + t * 0.244, -0.231, 0.51 - 0.075 * t),
                    0.083,
                    0.056,
                    cedar,
                    n=11,
                )
                arc(
                    (-0.76 + 0.154 * t, -0.352, 0.331),
                    0.081,
                    0.016,
                    coal,
                    1.19 * P,
                    1.808 * P,
                    F,
                    n=8,
                    k=5,
                )
            ell((-0.847, -0.295, 0.139), (0.214, 0.115, 0.162), cedar_honey, n=12)
            ell((-0.957, -0.401, 0.172), (0.086, 0.049, 0.059), coal, n=10)
            ell((-0.265, -0.233, 0.067), (0.232, 0.16, 0.096), fur, n=12)


def bear_house():
    edit(
        "Cut the entrance and casements into rows of lapped cedar logs. Rested the carved bear sign above a covered timber stoop, laid up a fieldstone stove and stacked a winter supply of split wood under the side eaves."
    )
    w, d, z, h = 8.362, 7.423, 0.513, 3.812
    ashlar(O, w, d, z, 2)
    face = [entry(0, 1.419, c=juniper, stepstone=False, number="21")] + simple_row(
        [-2.651, 2.651], "drape", juniper, 1.438, 0.935, 1.699, fg=foam
    )
    back = bays([-2.544, 0, 2.544], foam, 1.362, 1.108, 1.679)
    side = simple_row([-1.993, 1.96], "plain", w=1.784, b=1.057, h=1.671)
    timbers(
        w, d, z, h, [face, [hatch(-1.817, 1.646, 1.104, 1.519, fg=foam)], back, side]
    )
    gable(
        w, d, z + h, 3.977, cedar, "60352e", True, cedar_honey, "round", 0.817, "slate"
    )
    ashlar((-2.168, -0.15, 4.318), 1.017, 0.953, 3.629, 11, "95765b")
    box((-2.168, -0.15, 7.971), (1.383, 1.259, 0.161), smoke, 0.037)
    chimney_can((-2.166, -0.147, 8.047), gun)
    with at((0, -d * 0.5, z)):
        box((0, -1.161, -0.2565), (6.669, 2.329, 0.513), cedar, 0.037)
        yard_steps((0, -2.328, -z), 2.493, z, 3, 0.967, cedar)
        ridge_porch(
            (0, 0.164, 0), 3.41, 2.351, 3.103, cedar_honey, copper_c, 1.269, True
        )
        sleeping_sign((0, -2.214, 3.232))
        for t in sides:
            lantern_bracket((t * 1.219, -0.211, 2.41), 1.189)
            with at((t * 2.449, -2.198, 0)):
                garden_rail(1.646, 0.916, cedar_honey, "cross")
            little_flowers(
                (t * 2.646, -0.359, 0.787),
                1.731,
                juniper,
                ("eda938", "f6d04e", "c44322"),
            )
    with at((w * 0.5, 1.333, 0), rot=(0, 0, P * 0.5)):
        with at((0, 0.041, 2.622), (0.247, 0, 0), scale=(1, -1, 1)):
            roof_pane(4.206, 1.758, copper_c, "seam", cedar)
        split_billets((0, -0.878, 0), 13, 7, 1.126)
        for t in sides:
            box((t * 1.887, -1.264, 1.121), (0.124, 0.127, 2.25), cedar, 0.009)


def snow_cap(w, d, z, h, over, front=True, depth=0.243, drip=True):
    if front:
        w, d = d, w
    distance = d * 0.5 + over
    slope = h / (d * 0.5)
    angle = atan(slope)
    run = hypot(distance, slope * distance)
    with at((0, 0, z + h), rot=(0, 0, P * 0.5 if front else 0)):
        for t in sides:
            with at(rot=(-angle * t, 0, 0), scale=(1, t, 1)):
                # Continuous cornice. The wind scours two shallow hollows
                # from the slope and curls the cap over the eave.
                sections = []
                n = round(w * 2.45)
                for j in range(n + 1):
                    x = (j / n - 0.5) * (w + 2 * over + 0.139)
                    edge = 1.0 if 0 < j < n else 0.37
                    lip = (
                        run
                        + 0.107
                        + 0.077 * sin(x * 2.013)
                        + 0.042 * sin(x * 5.61 + t * 0.421)
                    )

                    def top(y):
                        return 0.139 + depth * edge * (
                            1.051
                            + 0.211 * sin(x * 0.995 + y * 1.188 + t)
                            + 0.083 * sin(x * 2.779 - y * 0.878)
                            + 0.213 * cos(y * 2.75 + x * 0.341)
                        )

                    section = [
                        (x, -0.128, 0.114),
                        (x, lip - 0.116, 0.108),
                        (x, lip - 0.029, 0.107),
                        (x, lip, 0.119),
                        (x, lip + 0.037, 0.14 + 0.431 * (top(lip) - 0.14)),
                        (x, lip - 0.023, top(lip) - 0.041),
                    ]
                    for k in range(12):
                        y = (lip - 0.141) * (11 - k) / 11
                        section.append((x, y, top(y)))
                    section.append((x, -0.113, top(0) - 0.046))
                    sections.append(section)
                skin(sections, snow)
                if drip:
                    for u in range(21):
                        x = rng().uniform(-1, 1) * (w * 0.5 + over - 0.101)
                        l = rng().uniform(0.177, 0.627)
                        if not front and (
                            (t < 0 and abs(x + 1.518) < 1.145)
                            or (t > 0 and abs(x - 2.826) < 1.151)
                        ):
                            continue
                        with at((x, run, 0.158), rot=(angle, 0, 0)):
                            stick(O, (0, 0.005, -l), 0.047, frost, 0.008, n=7)
                            ell(O, (0.152, 0.12, 0.121), snow, n=9, m=5)
        with at((0, 0, 0.178)):
            cyl(O, depth + 0.165, w + 2 * over + 0.081, snow, X, n=14, b=0.084)


def ski_pair(p, c, slant=0.163, lean=-0.204):
    with at(p, rot=(lean, slant, 0)):
        for t in sides:
            with at((t * 0.094, 0, 0)):
                path = [
                    (-0.071, 0.032),
                    (-0.064, 0.316),
                    (-0.055, 0.861),
                    (-0.078, 1.966),
                    (-0.084, 2.154),
                    (-0.064, 2.226),
                    (0, 2.269),
                    (0.064, 2.226),
                    (0.084, 2.154),
                    (0.078, 1.966),
                    (0.055, 0.861),
                    (0.064, 0.316),
                    (0.071, 0.032),
                ]
                poly(path, 0, 0.04, c, F)
                box((0, -0.021, 1.561), (0.033, 0.021, 0.961), foam, 0.006)
                for z in (0.699, 0.999):
                    box((0, -0.072, z), (0.157, 0.159, 0.121), gun, 0.018)
                    box((0, -0.131, z + 0.017), (0.102, 0.071, 0.097), signal, 0.012)
                for z in (1.757, 1.892, 1.949):
                    box(
                        (0, -0.031, z),
                        (0.141, 0.024, 0.045),
                        creamery,
                        0.004,
                        (0, 0.266, 0),
                    )
                stick((t * 0.101, 0, 0), (t * 0.127, 0, 1.574), 0.013, tin, n=6)
                cyl((t * 0.104, 0, 0.131), 0.07, 0.02, iron, n=10)
                cyl((t * 0.127, 0, 1.471), 0.037, 0.214, gun, n=9)


def ski_refuge():
    edit(
        "Broke up the low eaves with wind-packed snow and icicles. Raised an entrance deck, set out paired skis and poles, and fitted a rescue pennant, a snow gauge and a rear escape door."
    )
    w, d = 9.839, 6.534
    z = 0.816
    h = 3.163
    plinth(w, d, z, "796555")
    for s in sides:
        with at((s * w * 0.5, 0, 0), (0, 0, s * P * 0.5)):
            brickwork(d, 0.381, "827567", 1, run=0.844)
    face = [
        entry(-1.52, 1.36, c=vermilion, number="6", stepstone=False),
        hatch(-3.449, 1.327, 1.052, 1.46, "plain"),
        hatch(1.413, 2.352, 1.052, 1.453, fg=vermilion, cols=4),
    ]
    side = [
        hatch(-1.546, 1.647, 0.99, 1.516, fg=vermilion),
        hatch(1.507, 1.386, 0.99, 1.513, fg=vermilion),
    ]
    back = [
        entry(-2.826, 1.311, c=vermilion, key="Rear", name="Escape", stepstone=False),
        hatch(0.972, 3.648, 1.276, 1.041, cols=5),
    ]
    timbers(w, d, z, h, [face, side, back, side], board("9e683f"), 0.264)
    gable(w, d, z + h, 2.889, cedar, "425264", False, vermilion, "slats", 0.697, "seam")
    snow_cap(w, d, z + h, 2.889, 0.697, False)
    chimney_can((2.611, -0.514, z + h + 3.111))
    cyl((2.611, -0.514, z + h + 2.788), 0.236, 1.247, gun, n=14)
    with at((0, -d * 0.5, 0)):
        box((0, -1.202, z - 0.122), (w + 0.283, 2.488, 0.244), cedar, 0.019)
        for x in row(5, 2.305):
            box((x, -2.177, 0.389), (0.211, 0.211, 0.785), cedar, 0.017)
            if abs(x + 2.305) < 0.126:
                continue
            box((x, -2.181, 1.957), (0.149, 0.188, 2.458), vermilion, 0.009)
        yard_steps((-1.517, -2.437, 0), 2.197, z, 5, 1.754, vermilion)
        for a, b in [(-4.61, -2.817), (-0.114, 4.61)]:
            with at(((a + b) * 0.5, -2.181, z)):
                garden_rail(b - a, 0.946, vermilion, "cross")
        with at((0, 0.081, 3.872), (0.243, 0, 0), scale=(1, -1, 1)):
            roof_pane(w + 0.616, 2.807, naval, "seam", vermilion)
            box((0, 1.446, 0.187), (w + 0.737, 2.867, 0.268), snow, 0.128, k=2)
        for i, col in enumerate(["dc4324", "2c8f9e", "ebe151"]):
            ski_pair((2.693 + i * 0.537, -0.668, z), col, 0.056 + i * 0.022)
        box((3.291, -0.181, 1.596), (2.019, 0.181, 0.194), vermilion, 0.014)
        for j in range(16):
            box(
                (-4.421, -0.246, z + 0.074 + j * 0.14),
                (0.129, 0.143, 0.142),
                signal if j % 2 else coal,
                0,
            )
        lantern_bracket((-0.451, -0.179, z + 2.289), 1.317)
    with at((2.826, d * 0.5, 0), rot=(0, 0, P)):
        yard_steps((0, -0.079, 0), 2.256, z, 5, 1.746, vermilion)
    with at((-4.61, -2.099, 0)):
        cyl((0, 0, 6.214), 0.046, 3.664, tin, n=10)
        pennant((0, 0, 7.89), 2.601, 1.153, "Fbe3a22", -0.521)
        ell((0, 0, 8.069), 0.127, brass, n=10)


def watch_tower():
    edit(
        "Set a wraparound fire lookout above a braced timber trestle. Four flights reach the open notch in the guard walk. Added a working sighting scope, a warning flag and a stove vent."
    )
    w = d = 5.332
    u = 8.594
    z = 0.166 + step * 2
    h = 3.168
    box((0, 0, z - 0.122), (u, u, 0.244), cedar, 0.023)
    for dx in sides:
        for dy in sides:
            with at((dx * 3.44, dy * 3.44, 0)):
                box((0, 0, 0.253), (0.749, 0.749, 0.506), basalt, 0.048)
                box((0, 0, z * 0.5), (0.364, 0.362, z), cedar, 0.023)
                for v in (0.554, 3.201, 6.039):
                    box((0, 0, v), (0.403, 0.401, 0.222), gun, 0.021)
                for a, b in ((1, 0), (0, 1)):
                    beam(
                        (0, 0, z - 1.471),
                        (-dx * 1.29 * a, -dy * 1.29 * b, z - 0.194),
                        0.216,
                        chestnut,
                        0.019,
                    )
    for i, l in four_sides(6.881, 6.881):
        box((0, 0, 3.386), (7.139, 0.224, 0.208), cedar, 0.018)
        for j in range(2):
            for s in sides:
                beam(
                    (s * 3.436, s * 0.109, 0.446 + j * 2.91),
                    (-s * 3.436, s * 0.109, 3.272 + j * 2.91),
                    0.181,
                    chestnut,
                    0.009,
                )
    with at((0, 0, z)):
        for j, l in four_sides(u, u):
            if j:
                garden_rail(l, 1.118, cedar_honey, "cross")
            else:
                for a, b in ((-l * 0.5, 1.557), (3.243, l * 0.5)):
                    with at(((a + b) * 0.5, 0, 0)):
                        garden_rail(b - a, 1.114, cedar_honey, "cross")
        face = [
            entry(1.257, 1.347, c=vermilion, number="4", stepstone=False),
            strip_window(-1.123, 2.762, 1.051, 1.76, foam, 3),
        ]
        other = [strip_window(0, 4.61, 1.051, 1.761, foam, 5)]
        level(w, d, 0, h, chestnut, [face, other, other, other], cedar, cedar)
        hip_roof(w, d, h + 0.266, 1.779, copper_c, 0.116, 0.814, foam, "metal")
        chimney_can((-1.817, 0.867, h + 0.727))
        with at((3.862, 0.569, 0)):
            cyl((0, 0, 0.753), 0.063, 1.535, gun, n=11)
            cyl((0, 0, 0.137), 0.188, 0.273, gun, n=12)
            cyl((0, 0, 1.432), 0.167, 0.204, brass, n=12)
            with part("Scope", (0, 0, 1.537)):
                cyl((0, 0, 1.674), 0.124, 0.271, tin, n=11)
                with at((0, 0, 1.866), rot=(0, -0.167, 0)):
                    cyl(O, 0.119, 1.311, brass, X, n=15, r2=0.206)
                    cyl((0.692, 0, 0), 0.247, 0.171, gun, X, n=15)
                    cyl((0.782, 0, 0), 0.193, 0.022, wallglass, X, n=15)
                    cyl((-0.634, 0, 0), 0.134, 0.159, gun, X, n=13)
                    socket("Eye", (-0.74, 0, 0))
            motion("Scope", "y")
        with at((-3.983, 3.919, 0)):
            cyl((0, 0, 2.4), 0.079, 4.89, tin, n=11)
            pennant((0, 0, 4.74), 2.653, 1.362, "Fe69431", 2.483)
            ell((0, 0, 4.876), 0.14, gilt, n=10)
    iron_flights((0, -u * 0.5 - 0.009, 0.166), 2, col=cedar)


def a_frame():
    edit(
        "Cut the triangular gables around an offset front door and the rear loft glass. Diagonal braces follow the rake, a chimney exits through one pitch, and the timber deck cantilevers past the picture window."
    )
    w, d, h = 8.261, 8.944, 8.613
    z = 0.439
    slope = w / (2 * h)
    plinth(w, d + 2.9, z, cedar)
    for j in range(2):
        for y in row(7, 0.196):
            box(
                (0, (-1 if j else 1) * (d * 0.5 + 0.711) + y, z - 0.014),
                (w + 0.039, 0.189, 0.049),
                pitchpine,
                0.005,
            )
    with at((0, 0, z)):
        with at((0, 0, 0), rot=(0, 0, P * 0.5)):
            gable_roof(d + 1.618, w, h, "27697a", "seam", cedar_honey)
        b = 3.064
        lo = w * 0.5
        half = lo - b * slope
        for j in (0, 1):
            with at((0, (-0.5 + j) * d, 0), rot=(0, 0, P * j)):
                # Trapezoid skirts meet a vertical central bay with an actual doorway.
                for t in sides:
                    with at(scale=(t, 1, 1)):
                        poly(
                            [
                                (half - 0.106, 0.001),
                                (lo, 0.001),
                                (half, b),
                                (half - 0.106, b),
                            ],
                            0,
                            0.179,
                            cedar,
                            F,
                        )
                        beam((lo, -0.104, 0), (0, -0.104, h), 0.191, cedar_honey, 0.013)
                if j:
                    bond(
                        2 * half - 0.156,
                        b,
                        [
                            hatch(
                                0, 4.267, 0.284, 2.413, "drape", fg=cedar_honey, cols=4
                            )
                        ],
                        cedar,
                    )
                else:
                    bond(
                        2 * half - 0.156,
                        b,
                        [
                            entry(
                                -1.404, 1.344, c="c25132", stepstone=False, number="8"
                            ),
                            hatch(
                                0.815,
                                2.501,
                                0.331,
                                2.162,
                                "drape",
                                fg=cedar_honey,
                                cols=3,
                            ),
                        ],
                        cedar,
                    )
                poly(
                    [(-half, b - 0.013), (half, b - 0.013), (0, h - 0.014)],
                    0,
                    0.072,
                    "G5188a1",
                    F,
                )
                box(
                    (0, -0.044, b), (half * 2 + 0.087, 0.258, 0.203), cedar_honey, 0.019
                )
                for x in row(5, half / 3):
                    height = h - b - abs(x) / slope
                    box(
                        (x, -0.067, b + height * 0.5),
                        (0.086, 0.145, height),
                        cedar_honey,
                        0.006,
                    )
                for t in sides:
                    beam(
                        (0, -0.091, b),
                        (t * half * 0.521, -0.091, b + (h - b) * 0.479),
                        0.109,
                        cedar_honey,
                        0.011,
                    )
                with at((0, -1.364, 0.011)):
                    if j:
                        garden_rail(w + 0.111, 0.956, cedar, "cross")
                    else:
                        for a, b0 in ((-4.121, -2.71), (-0.113, 4.121)):
                            with at(((a + b0) * 0.5, 0, 0)):
                                garden_rail(b0 - a, 0.961, cedar, "cross")
                for s in sides:
                    with at((s * 4.081, -0.688, 0), rot=(0, 0, P * 0.5)):
                        garden_rail(1.401, 0.964, cedar, "tube")
        yard_steps((-1.412, -d * 0.5 - 1.519, -z), 2.284, z, 3, 1.044, cedar_honey)
        with at((2.493, 2.309, 0)):
            cyl((0, 0, 5.226), 0.196, 5.931, "M344251", n=16)
            cyl((0, 0, 8.131), 0.322, 0.185, tin, n=14, r2=0.115)
            with at((0, 0, h - 2.493 / slope), rot=(0, atan(1 / slope), 0)):
                box(O, (1.426, 0.868, 0.306), tin, 0.048)
            stick((0, 0, 6.04), (-1.003, 0, 5.716), 0.046, steel)
        lantern_bracket((-0.494, -d * 0.5 - 0.168, 2.498), 1.31)


def rest_shelter():
    edit(
        "Opened the shelter to the trail. Set a raised bunk and slatted bench inside the windbreak, added log braces, a route map, a folding food locker, a drinking-water barrel and the yellow waymark under a long shed roof."
    )
    w, d = 6.56, 4.326
    z = 0.251
    plinth(w, d + 0.913, z, basalt)
    back_h = 2.663
    grade = 0.298
    roof_h = back_h + d * grade

    def locker():
        # Lift door to the first-aid box, on an exposed top hinge.
        with at((1.326, 0, 1.627)):
            box((0, -0.167, 0), (1.257, 0.423, 0.912), cedar, 0.029)
            box((0, -0.397, 0), (1.096, 0.065, 0.786), cedar_honey, 0.013)
            for j, x in enumerate(row(4, 0.218)):
                cyl((x, -0.501, -0.198), 0.096, 0.314, quartz, n=10)
                cyl((x, -0.501, -0.026), 0.079, 0.092, petrol, n=10)
            for t in sides:
                box((t * 0.558, -0.491, 0), (0.111, 0.263, 0.903), cedar, 0.007)
                box((0, -0.488, 0.401 * t), (1.201, 0.287, 0.108), cedar, 0.008)
            with part("FirstAid", (0, -0.712, 0.446)):
                box((0, -0.682, 0), (1.211, 0.072, 0.861), sea_green, 0.019)
                for r in [0, P * 0.5]:
                    box((0, -0.731, 0), (0.173, 0.027, 0.559), quartz, 0, (0, r, 0))
                disk((0, -0.753, -0.361), 0.051, 0.091, brass, n=9)
            motion("FirstAid", "x", [-102, 0])
            socket("Supplies", (0, -0.588, -0.216))

    sea_green = board("27815c")
    with at((0, 0, z)):
        box((0, d * 0.5, back_h * 0.5), (w, 0.212, back_h + 0.076), chestnut, 0.009)
        for j in range(10):
            box(
                (0, d * 0.5 - 0.041, 0.138 + 0.257 * j),
                (w + 0.47, 0.242, 0.196),
                stain(chestnut),
                0.014,
            )
        for t in sides:
            with at((t * w * 0.5, 0, 0), rot=(0, 0, t * P * 0.5)):
                poly(
                    [
                        (-d * 0.5, 0),
                        (d * 0.5, 0),
                        (d * 0.5, back_h if t > 0 else roof_h),
                        (-d * 0.5, roof_h if t > 0 else back_h),
                    ],
                    0,
                    0.182,
                    cedar,
                    F,
                )
                for x in row(17, d / 17):
                    height = back_h + (d * 0.5 - x * t) * grade
                    box(
                        (x, -0.083, height * 0.497),
                        (d / 17 - 0.016, 0.103, height),
                        stain(chestnut, 0.126),
                        0.006,
                    )
        for s in sides:
            x = (w * 0.5 - 0.136) * s
            cyl((x, -d * 0.5, roof_h * 0.5), 0.197, roof_h + 0.122, cedar, n=11)
            beam(
                (x, -d * 0.5, roof_h - 1.419),
                (x - s * 1.134, -d * 0.5, roof_h - 0.161),
                0.181,
                cedar_honey,
                0.017,
            )
            beam(
                (x, -d * 0.5, roof_h - 1.001),
                (x, -d * 0.5 - 1.016, roof_h + 0.303),
                0.165,
                cedar_honey,
                0.012,
            )
        box((0, -d * 0.5, roof_h - 0.098), (w + 0.399, 0.297, 0.243), cedar, 0.021)
        with at(
            (0, -d * 0.5 - 1.249, roof_h + grade * 1.249), (-atan(grade), 0, 0)
        ), part("Roof"):
            roof_pane(
                w + 1.253, (d + 1.767) * hypot(1, grade), coast_red, "seam", cedar_honey
            )
        with at((0, d * 0.5 - 0.173, 0.0)):
            locker()
            for x in (-2.654, -1.174, 0.148):
                box((x, -0.689, 0.224), (0.178, 0.861, 0.457), cedar, 0.021)
            for y in row(7, 0.162):
                box(
                    (-1.239, -0.722 + y, 0.478),
                    (3.411, 0.153, 0.081),
                    stain(cedar_honey),
                    0.007,
                )
            box((-1.341, -0.167, 1.682), (2.072, 0.353, 1.556), cedar, 0.038)
            box((-1.341, -0.323, 1.682), (1.887, 0.088, 1.361), oldwhite, 0.009)
            for k in range(3):
                x = -1.951 + k * 0.592
                for j in range(3):
                    v = x + j * 0.058
                    poly(
                        [
                            (v - 0.252, 1.274 + j * 0.183),
                            (v + 0.231, 1.274 + j * 0.183),
                            (v, 1.708 + j * 0.172),
                        ],
                        0.374,
                        0.028,
                        sea_green if k % 2 else juniper,
                        F,
                    )
            tube(
                [
                    (-2.182, -0.388, 1.161),
                    (-1.756, -0.388, 1.317),
                    (-1.501, -0.388, 1.258),
                    (-1.326, -0.388, 1.725),
                    (-0.684, -0.388, 2.149),
                ],
                0.036,
                coast_red,
                n=6,
            )
        with at((-w * 0.5 + 0.584, -0.626, 0), rot=(0, 0, P * 0.5)):
            for t in sides:
                box((t * 0.793, 0, 0.214), (0.125, 0.416, 0.433), cedar, 0.014)
            for y in row(4, 0.127):
                box((0, y, 0.469), (2.453, 0.119, 0.092), cedar_honey, 0.009)
        oak_cask((2.441, -1.169, 0.042), 0.479, 1.229, True)
        with at((-3.111, -d * 0.5 - 0.224, 2.241)):
            poly(
                [
                    (-0.826, 0),
                    (-0.447, -0.217),
                    (0.481, -0.217),
                    (0.481, 0.212),
                    (-0.447, 0.212),
                ],
                0,
                0.108,
                saffron,
                F,
            )
            enamel((0.024, -0.072, 0.009), "HUT", 0.216, cedar, width=0.703)
        from luminaires import porcelain_bulb

        with at((0, -0.466, 2.702)):
            cyl((0, 0, 0.427), 0.031, 0.583, gun, n=10)
            cyl((0, 0, 0.19), 0.343, 0.187, vermilion, n=16, r2=0.115)
            porcelain_bulb(O, 0.137, 5.3, 1.421, 0)
        for j in row(13, 0.363):
            box((0, j, 0.017), (w - 0.214, 0.349, 0.051), stain(cedar_honey), 0.003)
        for s in sides:
            box(
                (s * 2.935, d * 0.5 + 0.109, back_h * 0.5),
                (0.217, 0.217, back_h),
                cedar,
                0.016,
            )
        socket("Entry", (0, -d * 0.5, 0.044))
        route_mark("Entry", 3.612, 2.371, "walk", (0, -d * 0.5, 0.089), length=2.67)
    box((0, -d * 0.5 - 0.716, 0.061), (3.61, 0.552, 0.122), sillstone, 0.017)


def cider_cabin():
    from pods import apple_mark
    from valley_houses import apple_bin

    edit(
        "Opened a serving hatch to the orchard with a broad top-hinged shutter, cask table, cider taps and apple trays. Stepped a loft wing behind the bar and built a covered entry at the end of the porch."
    )
    w, d = 10.952, 7.746
    z = 0.214
    h = 3.972

    def counter():
        for t in sides:
            box((t * 2.046, -0.132, 0.796), (0.106, 0.369, 1.674), cedar_honey, 0.009)
        box((0, -0.206, -0.024), (4.526, 0.812, 0.117), cedar_honey, 0.018)
        box((0, -0.136, 1.632), (4.327, 0.316, 0.103), cedar_honey, 0.014)
        for x in row(4, 1.021):
            with at((x, 0.543, 0.557)):
                cyl(O, 0.457, 1.068, pitchpine, Y, n=14)
                disk((0, -0.577, 0), 0.397, 0.112, drift, Y, n=14)
                ring((0, -0.591, 0), 0.377, 0.027, tin, Y, n=16, k=5)
                tube(
                    [
                        (0, -0.596, -0.123),
                        (0, -0.721, -0.123),
                        (0, -0.765, -0.171),
                        (0, -0.765, -0.261),
                    ],
                    0.041,
                    brass,
                    n=7,
                )
                stick(
                    (-0.127, -0.725, -0.076), (0.127, -0.725, -0.076), 0.038, gun, n=7
                )
        box((0, 0.541, 0.047), (4.296, 1.086, 0.117), cedar, 0.011)
        with part("Hatch", (0, -0.486, 1.674)):
            box((0, -0.403, 0.846), (4.145, 0.116, 1.529), juniper, 0.018)
            for x in row(12, 0.338):
                box((x, -0.463, 0.843), (0.312, 0.041, 1.459), stain(juniper), 0.006)
            for t in sides:
                box((0, -0.478, 0.843 + t * 0.644), (4.227, 0.043, 0.116), foam, 0.006)
            enamel((0, -0.506, 0.864), "CIDER", 0.521, foam, width=3.146)
            box((0, -0.533, 0.314), (0.713, 0.107, 0.084), brass, 0.009)
        motion("Hatch", "x", [-91, 0])
        socket("Counter", (0, -0.471, 0.041))

    plinth(w, d, z, "8c7964")
    face = [
        entry(-3.427, 1.383, c=vermilion, stepstone=False),
        opening(0.328, 4.119, 1.142, 1.616, counter),
        hatch(3.961, 1.315, 1.142, 1.691, fg=foam),
    ]
    side = [
        hatch(-1.954, 1.739, 1.198, 1.616, fg=foam),
        hatch(1.898, 2.105, 1.201, 1.644, fg=foam),
    ]
    back = [
        swing_pair(
            1.537,
            3.357,
            0,
            3.11,
            juniper,
            foam,
            "Cellar",
            "Rear",
            depth=2.301,
            kind="cart",
        ),
        hatch(-2.611, 2.114, 1.107, 1.557, fg=foam),
    ]
    timbers(w, d, z, h, [face, side, back, side], board("bd7744"), 0.316)
    gable(w, d, z + h, 3.442, cedar, coast_red, False, foam, "round", 0.609, "seam")
    with at((0, -d * 0.5, z)):
        box((0, -1.317, -0.107), (w + 0.627, 2.852, 0.214), cedar, 0.021)
        with at((0, -0.027, 3.723), (0.197, 0, 0), scale=(1, -1, 1)):
            roof_pane(w + 0.927, 3.141, coast_red, "seam", cedar_honey)
        for x in (-5.218, -1.906, 2.884, 5.204):
            box((x, -2.376, 1.63), (0.159, 0.174, 3.294), cedar_honey, 0.009)
            for t in sides:
                beam(
                    (x, -2.376, 2.369),
                    (x + 0.579 * t, -2.376, 3.219),
                    0.115,
                    chestnut,
                    0.012,
                )
        box((0.013, -2.375, 3.16), (w + 0.671, 0.208, 0.177), cedar_honey, 0.011)
        box((0.451, -2.81, 2.976), (0.212, 0.982, 0.143), cedar, 0.014)
        with at((0.451, -3.296, 2.942)):
            disk(O, 0.688, 0.161, foam, n=24)
            apple_mark((0, -0.106, 0), 3.691)
        apple_bin((-1.389, -1.539, 0), 0.793)
        apple_bin((-1.149, -2.141, 0), 0.711)
        oak_cask((4.196, -1.764, 0), 0.502, 1.161)
        cyl((4.196, -1.764, 1.174), 0.712, 0.096, cedar_honey, n=14)
        apple_bin((4.19, -1.745, 1.201), 0.711)
        lantern_bracket((-4.591, -0.159, 2.686), 1.423)
        dormer_head(
            (-2.842, 1.146, 4.664),
            2.966,
            1.545,
            0.979,
            2.529,
            cedar,
            coast_red,
            foam,
            3,
        )
    coalstack((3.747, 1.182, 5.264), 2.693, "9c6147", n=1)


def snow_chalet():
    edit(
        "Built a white stone base below a fitted timber storey with a projecting carved gallery, snow-capped flower rails and a usable balcony door. Laid a wind-scoured snow cornice, icicles, a chimney pair and a sheltered side rack."
    )
    w, d = 11.721, 8.786
    z = 0.331
    bottom = 3.283
    h = 3.691
    plinth(w, d, z)
    side = simple_row([-2.059, 2.059], "leaf", vermilion, 1.326, 0.916, 1.631)
    front = [entry(-0.118, 1.513, c=vermilion, stepstone=False)] + simple_row(
        [-3.769, 3.621], "leaf", juniper, 1.738, 0.966, 1.462
    )
    back = [
        entry(-3.664, 1.412, c=juniper, name="Back", key="Rear", stepstone=False)
    ] + simple_row([-0.746, 2.663], "shut", vermilion, 1.436, 0.944, 1.463)
    level(w, d, z, bottom, "f4e6d5", [front, side, back, side], sockle="a99d91")
    for t in sides:
        box(
            (-0.118 if t < 0 else 3.664, t * (d * 0.5 + 0.464), 0.081),
            (2.373, 1.086, 0.162),
            basalt,
            0.033,
        )
        lantern_bracket((t * 1.426, -d * 0.5 - 0.079, 2.692), 1.47)
    z += bottom
    slab(w + 0.521, d + 0.499, z, 0.217, cedar)
    face = [slide_glass(0, 2.896, 2.348, juniper, "Slider", "Room")]
    face += simple_row([-3.581, 3.581], "leaf", vermilion, 1.716, 0.841, 1.623, fg=foam)
    rear = [hatch(x, 1.574, 1.114, 1.621, "drape", fg=foam) for x in row(4, 2.948)]
    flank = simple_row(
        [-2.528, 0, 2.528], "drape", juniper, 1.638, 1.017, 1.606, fg=foam
    )
    timbers(w + 0.363, d + 0.363, z, h, [face, flank, rear, flank], cedar, 0.275)
    with at((0, -d * 0.5 - 0.105, z)):
        balcony((0, 0, -0.096), w + 0.686, 1.623, cedar_honey, True)
        for x in row(6, 2.284):
            beam((x, 0.071, -0.902), (x, -1.311, -0.147), 0.163, cedar, 0.016)
            box((x, -1.501, 0.387), (0.161, 0.177, 1.234), cedar, 0.016)
        box((0, -1.567, 0.992), (w + 0.717, 0.181, 0.121), snow, 0.048)
        for x in (-3.596, 3.596):
            box((x, -1.795, 0.656), (2.276, 0.378, 0.333), vermilion, 0.052)
            box((x, -1.833, 0.839), (2.312, 0.408, 0.102), snow, 0.046)
            for t in sides:
                box((x + 0.803 * t, -1.718, 0.671), (0.113, 0.521, 0.349), gun, 0.022)
    z += h
    gable(
        w + 0.363,
        d + 0.363,
        z,
        3.979,
        chestnut,
        "333b47",
        True,
        cedar_honey,
        "struts",
        0.953,
        "seam",
    )
    snow_cap(w + 0.363, d + 0.363, z, 3.979, 0.953, True, 0.388)
    for t in sides:
        with at((t * 3.701, t * 1.684, z + 0.443)):
            ashlar(O, 0.791, 1.021, 3.132, 8, "918274")
            box((0, 0, 3.136), (1.066, 1.266, 0.164), gun, 0.024)
            chimney_can((0, 0, 3.2))
            box((0, 0.264, 3.244), (0.942, 0.608, 0.17), snow, 0.078)
    with at((w * 0.5 + 0.596, 0, 0), rot=(0, 0, P * 0.5)):
        split_billets(O, 7, 5, 0.885)
        with at((0, 0.512, 1.896), (0.156, 0, 0), scale=(1, -1, 1)):
            roof_pane(2.734, 1.313, gun, "seam", cedar)
            box((0, 0.672, 0.184), (2.815, 1.417, 0.169), snow, 0.064)


def river_sauna():
    from waterworks import liquid_round

    edit(
        "Bent alternating timber staves over the round sweat room, set a real door in the end grain and fitted the riverside deck with a stove, bucket and handrail. The plunge pool has a separate surface for water deformation."
    )
    width, d = 9.082, 9.267
    jetty(width, d, (4, 4), -1.774)
    r = 2.267
    y = 0.313
    h = 2.314
    span = 5.843
    x = -1.774
    with at((x, y, 0)):
        for t in sides:
            box((0, t * 2.297, 0.256), (3.363, 0.262, 0.512), cedar, 0.051)
        for i in range(37):
            a = T * i / 37
            with at((0, 0, h), rot=(0, a, 0)):
                box(
                    (0, 0, r),
                    (2 * r * tan(P / 37) - 0.006, span, 0.172),
                    stain(cedar_honey, 0.184),
                    0.015,
                )
        for dy in (-2.513, -0.884, 0.884, 2.513):
            ring((0, dy, h), r + 0.117, 0.071, gun, Y, n=37, k=7)

        def cap(t):
            with at((0, t * (span * 0.5 - 0.117), 0), rot=(0, 0, P if t > 0 else 0)):
                # Route the rectangle up from below the barrel spring line.
                lo = 0.511
                top = 3.043
                u = 1.384
                ring0 = oval(0, h, r, r, 37)
                rect = [(-u * 0.5, lo), (u * 0.5, lo), (u * 0.5, top), (-u * 0.5, top)]
                if t < 0:
                    with at(rot=axes(F)):
                        cutout(ring0, [rect], 0.153, cedar)
                    _, _, _, _, fn = entry(
                        0, u, lo, top - lo, c=juniper, number="11", stepstone=False
                    )
                    with at((0, 0, lo)):
                        fn()
                    for s in sides:
                        round_window(1.368 * s, 2.085, 0.41, foam, False)
                    yard_steps((0, -0.057, 0), 2.377, lo, 3, 0.971, cedar_honey)
                else:
                    disk((0, 0, h), r, 0.173, cedar, n=37)
                    round_window(0, h, 1.497, cedar_honey, True)
                ring((0, -0.116, h), r - 0.071, 0.115, cedar_honey, Y, n=37, k=6)

        cap(-1)
        cap(1)
        cyl((0.935, 1.379, 4.961), 0.168, 2.614, iron, n=14)
        cyl((0.935, 1.379, 6.231), 0.338, 0.173, tin, n=15, r2=0.063)
        box((0, 0, 0.419), (2.481, span - 0.179, 0.184), cedar, 0.02)
    with at((2.361, -0.972, 0)):
        for j in range(25):
            with at(rot=(0, 0, T * j / 25)):
                box((0, 1.197, 0.653), (0.292, 0.127, 1.306), stain(chestnut), 0.017)
                box((0, 1.193, 1.299), (0.307, 0.183, 0.079), cedar_honey, 0.011)
        cyl((0, 0, 0.085), 1.181, 0.168, chestnut, n=25)
        for b in (0.142, 0.868, 1.191):
            ring((0, 0, b), 1.263, 0.052, gun, Z, n=25, k=6)
        liquid_round("Plunge", 1.121, 1.133, "W257e91", 0.963, 0.097, 0.019)
        for i in range(3):
            box(
                (0, -1.378 - i * 0.302, 0.146 + (2 - i) * 0.133),
                (1.388, 0.366, 0.291 + (2 - i) * 0.266),
                cedar_honey,
                0.026,
            )
        for s in sides:
            tube(
                [
                    (0.616 * s, -2.04, 0.048),
                    (0.616 * s, -2.04, 1.206),
                    (0.616 * s, -1.291, 1.637),
                    (0.616 * s, -1.214, 1.573),
                    (0.616 * s, -1.214, 1.139),
                ],
                0.044,
                gun,
                n=8,
            )
        socket("Bath", (0, 0, 1.137))
    with at((2.114, 2.332, 0)):
        for s in sides:
            box((s * 0.941, 0, 0.256), (0.137, 0.592, 0.512), drift, 0.017)
        for u in row(5, 0.126):
            box((0, u, 0.536), (2.611, 0.118, 0.079), cedar_honey, 0.009)
        with at((0.824, -0.046, 0.568)):
            turned(
                O,
                [(0.207, 0), (0.251, 0.411), (0.209, 0.424), (0.169, 0.089)],
                chestnut,
                12,
            )
            arc((0, 0, 0.366), 0.248, 0.022, tin, 0, P, F, n=15, k=5)
            stick((0, 0, 0.085), (0.276, 0, 0.688), 0.037, pitchpine)
    quay_ropes(
        [
            (4.292, -1.571),
            (4.292, 1.211),
            (4.292, 3.966),
            (2.157, 3.966),
            (0.141, 3.966),
        ]
    )
