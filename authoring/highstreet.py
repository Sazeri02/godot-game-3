"""Shopkeepers of Orchard Hill, measured in metres. Displays continue behind
the glazing. Counter, entrance and loading markers are usable at street scale.
"""

from masonry import *
from signwriting import enamel

raspberry = board("b6384d")
parfait = board("dc7574")
cacao = board("633441")
creamery = board("fff0ca")
jade = board("30837f")


def show_window(x, w, c, b=0.638, h=2.018, cols=3, stock=None, bay=0):
    def draw():
        if bay:
            box(
                (0, -0.5 * bay, -0.063),
                (w + 0.222, bay + 0.193, 0.146),
                tone(c, 1.04),
                0.019,
            )
            box((0, -0.5 * bay, h - 0.046), (w + 0.153, bay + 0.164, 0.131), c, 0.018)
            for s in sides:
                box(
                    (s * w * 0.5, -0.5 * bay, h * 0.5),
                    (0.037, bay, h),
                    wallglass,
                    0.001,
                )
                box((s * w * 0.5, -0.084, h * 0.5), (0.126, 0.112, h), c, 0.014)
                box(
                    (s * w * 0.357, -0.5 * bay, -0.219),
                    (0.074, bay + 0.149, 0.192),
                    c,
                    0.01,
                )
            box((0, 0.516, 0.818), (w - 0.13, 0.093, 1.702), "f0bd85", 0.022)
            box((0, -0.127, h - 0.137), (w * 0.849, 0.083, 0.043), lamp, 0.009)
        with at((0, -bay, 0)):
            frame()

    def frame():
        with at((0, 0, h * 0.5)):
            frame_lite(w, h, c, cols, 1, deep=0.247, glass_col="Ga9d2d7")
            box((0, -0.054, h * 0.258), (w - 0.043, 0.122, 0.063), c, 0)
            for j in row(cols, w / cols):
                box((j, -0.019, h * 0.379), (0.044, 0.091, h * 0.247), c, 0)
        box((0, -0.066, -0.063), (w + 0.238, 0.424, 0.146), tone(c, 1.06), 0.018)
        for s in sides:
            box(
                (s * (w * 0.5 + 0.064), -0.134, h * 0.5),
                (0.109, 0.104, h + 0.207),
                tone(c, 0.916),
                0.011,
            )
        if stock:
            box((0, 0.445, -0.108), (w + 0.048, 0.772, 0.257), c, 0.015)
            for q in sides:
                box(
                    (q * (w * 0.5 - 0.126), 0.494 + bay * 0.46, -b * 0.5),
                    (0.128, 0.531, b),
                    tone(c, 0.86),
                    0.009,
                )
            with at((0, 0.417, 0.019)):
                stock(w)

    return opening(x, w, b, h, draw)


def house_sign(
    w,
    c,
    z,
    title,
    h=0.441,
    ink=ivory,
    slant=0,
    tracking=2.2,
    length=None,
    name="Lettering",
):
    with at((0, -0.137, z)):
        box(O, (w + 0.361, 0.206, h + 0.336), c, 0.021)
        for s in sides:
            box(
                (0, -0.078, s * (h * 0.5 + 0.173)),
                (w + 0.48, 0.234, 0.076),
                tone(c, 1.198),
                0.008,
            )
        enamel(
            (0, -0.126, 0),
            title,
            h,
            ink,
            0.062,
            tracking,
            slant,
            width=length,
            name=name,
        )
        for s in sides:
            for q in sides:
                bolt(
                    (s * (w * 0.5 - 0.037), -0.094, q * (h * 0.5 + 0.029)),
                    0.041,
                    F,
                    brass,
                )


def spire(p, r, h):
    with at(p):
        cyl((0, 0, h * 0.5), r, h, gilt, n=14, b=0.027, r2=0.054)
        ell((0, 0, h), r * 1.454, brass, n=10)
        stick((0, 0, h), (0, 0, h * 1.5), r * 0.34, gilt, n=10)


def confection(p, color, levels=2, size=1, swag=False):
    with at(p, scale=size):
        cyl((0, 0, 0.044), 0.663, 0.078, brass if swag else trim, n=18)
        for j in range(levels):
            z = 0.083 + 0.35 * j
            r = 0.593 - j * 0.143
            with at((0, 0, z)):
                cyl(
                    (0, 0, 0.179), r, 0.371, gloss(color), n=20 if swag else 13, b=0.051
                )
                cyl(
                    (0, 0, 0.076),
                    r + 0.016,
                    0.069,
                    gloss(rose if swag else blush),
                    n=20 if swag else 13,
                )
                if swag:
                    for k in range(6):
                        path = []
                        for t in range(7):
                            a = T / 6 * (k + t / 6)
                            path.append(
                                (r * cos(a), r * sin(a), 0.314 - 0.119 * sin(t * P / 6))
                            )
                        tube(path, 0.023, gloss("f87e8a"), n=6)
                        ell(path[-1], 0.045, white, n=7, m=4)
                else:
                    for a, b in circle(6):
                        ell(
                            (0.772 * r * a, 0.772 * r * b, 0.397),
                            0.068,
                            cherry if color != choc else cream,
                            n=7,
                            m=4,
                        )
        if swag:
            x = 0.083 + 0.35 * levels
            curl(
                [
                    (0, 0, x),
                    (-0.326, 0, x + 0.313),
                    (-0.147, 0, x + 0.519),
                    (0, 0, x + 0.336),
                ],
                0.044,
                gloss(cherry),
                n=7,
            )
            curl(
                [
                    (0, 0, x),
                    (0.326, 0, x + 0.313),
                    (0.147, 0, x + 0.519),
                    (0, 0, x + 0.336),
                ],
                0.044,
                gloss(cherry),
                n=7,
            )


def patisserie():
    edit(
        "Shaped a mansard cake shop with raspberry and cream sun blinds. The tiered heart cake sits in a round sign above Miette's door. Piped display cakes, a service entrance and a twin-flue oven chimney carry the bakery around the block."
    )
    w, d, h = 8.727, 6.648, 4.201
    z = floor0
    plinth(w, d)

    def display(width):
        for j, x in enumerate(row(3, width * 0.306)):
            with at((x, 0.013, 0)):
                if j == 1:
                    cyl((0, 0, 0.172), 0.186, 0.364, trim, n=10, r2=0.076)
                confection(
                    (0, 0, 0.352 if j == 1 else 0),
                    [blush, ivory, choc][j],
                    j % 2 + 1,
                    0.568,
                )

    front = [entry(0, 1.426, 0, 2.623, raspberry, "18")] + [
        show_window(s * 2.498, 2.814, raspberry, cols=2, stock=display, bay=0.431)
        for s in sides
    ]
    level(
        w,
        d,
        z,
        h,
        "db8c80",
        [
            front,
            simple_row([-1.432, 1.432], "stone", w=1.527, h=1.789),
            [entry(-2.761, 1.544, c=juniper, name="Bakery", key="Goods")]
            + simple_row([-0.363, 2.318], b=1.34, h=1.22, w=1.67),
            simple_row([0, 2.181], w=1.209, b=1.449, h=1.173),
        ],
        creamery,
        "9d4750",
    )
    with at((0, -d * 0.5, z)):
        house_sign(w, cacao, 3.604, "MIETTE", 0.479, tracking=2.62, length=3.218)
        for s in sides:
            pullout(
                (2.531 * s, -0.151, 2.754), 3.219, 1.43, raspberry, creamery, 9, 0.405
            )
            lantern_bracket((0.981 * s, -0.169, 2.163), 0.832)
        with at((0, -0.552, 5.228)):
            disk((0, 0.287, 0), 1.157, 0.284, cacao, n=30)
            disk((0, 0.129, 0), 1.063, 0.113, "ffba83", n=30)
            ring((0, 0.087, 0), 1.081, 0.039, gilt, Y, n=32, k=7)
            confection((0, -0.026, -0.816), ivory, 3, 1.016, True)
        socket("Collection", (-2.509, -1.045, 0.917))
    z += h
    slab(w, d, z)
    side = simple_row([-1.678, 1.678], "screen", lagoon, 1.247, 0.822, 1.592)
    level(
        w,
        d,
        z,
        3.24,
        "f9beaa",
        [
            simple_row(
                [-2.818, 2.818], "drape", raspberry, 1.553, 0.644, 1.811, pot=True
            ),
            side,
            simple_row([-2.732, 0, 2.732], "drape", raspberry, 1.379, 0.874, 1.458),
            side,
        ],
        cornice=creamery,
    )
    for x in sides:
        with at((x * w * 0.488, 0, z)):
            for t in sides:
                box((0, t * d * 0.494, 1.602), (0.419, 0.324, 3.21), creamery, 0.018)
    hip_roof(w, d, z + 3.24, 2.61, "a4424d", 0.412, 0.278, trim, "metal")
    dormer_head(
        (0, -3.094, z + 3.373), 2.231, 1.289, 0.737, 1.413, "fed4b3", "c95759", trim, 3
    )
    coalstack((-2.993, 1.688, z + 4.083), 2.128, "b45241", 2)
    with at((-2.609, d * 0.5, z - 1.428), rot=(0, 0, P)):
        pullout((0, -0.129, 0.012), 2.237, 1.068, lagoon, n=7)
    downspout(w * 0.5 + 0.152, d * 0.5 - 0.274, z + 3.194, dy=0.226)


def cornet(p, scale=1):
    with at(p, rot=(0, -0.21, 0), scale=scale):
        cyl((0, 0, 0.814), 0.137, 1.628, "d48a49", n=21, r2=0.814, b=0.019)
        for s in sides:
            for j in range(11):
                path = []
                for k in range(12):
                    t = k / 11
                    a = (j + 0.5 * s) * T / 11 + s * log(1 + 3.6 * t)
                    r = 0.134 + 0.676 * t
                    path.append((r * cos(a), r * sin(a), 0.01 + 1.591 * t))
                tube(path, 0.026, "f8b969", n=5)
        ring((0, 0, 1.561), 0.787, 0.076, honey, n=23, k=7)
        for i, (u, v, r, c) in enumerate(
            [
                (-0.44, -0.178, 0.601, "72d4b2"),
                (0.44, -0.16, 0.631, "f992a0"),
                (0, 0.46, 0.609, "884e38"),
                (0.01, 0, 0.688, "fff1cd"),
            ]
        ):
            z = 2.591 if i == 3 else 1.931
            with at((u, v, z)):
                ell(O, (r * 1.022, r * 0.991, r * 0.976), c, n=16, m=8)
                for x, y in circle(9):
                    ell(
                        (r * 0.692 * x, r * 0.706 * y, -0.448 * r),
                        (r * 0.333, r * 0.303, r * 0.243),
                        stain(c, 0.045),
                        n=8,
                        m=4,
                    )
                if i == 3:
                    sauce((0, 0, 0.558), 0.458, 0.234, "753121", 6, 48)
                    ell(
                        (0, 0, 0.551), (0.431, 0.421, 0.143), gloss("753121"), n=16, m=6
                    )
                    ell((0.064, 0, 0.72), 0.231, gloss("c63142"), n=14, m=8)
                    curl(
                        [(0.047, 0, 0.87), (0.013, 0, 1.103), (0.195, 0.018, 1.231)],
                        0.033,
                        pine,
                        n=7,
                    )
                if i == 1:
                    for a, b in [
                        (-0.32, 0.083),
                        (0.152, 0.176),
                        (0.228, -0.165),
                        (0, -0.026),
                    ]:
                        box(
                            (a, -sqrt(r * r - a * a - b * b), b),
                            (0.127, 0.049, 0.04),
                            rng().choice([jade, ivory, lemon]),
                            0.01,
                            (0, 6 * rng().random(), 0),
                        )


def sundae():
    edit(
        "Built a leaning waffle cone with four melting scoops, chocolate sauce and cherry stem. A folding striped sun blind doubles as a shutter over the six gelato tubs. The serving ledge has a separate handover point."
    )
    w, d, h = 4.77, 4.217, 3.694
    z = 0.102
    plinth(w, d, z, c="b5a59d")
    b = 0.936
    level(
        w,
        d,
        z,
        h,
        "86c6bd",
        [
            [opening(0, 3.868, b, 1.673)],
            [hatch(0.161, 2.44, 0.944, 1.721, "drape", jade, creamery, 3, 2)],
            [
                entry(1.132, 1.246, c=raspberry, number="12", stepstone=False),
                hatch(-0.961, 1.318, 1.131, 1.323, "plain"),
            ],
            [hatch(0, 2.54, 0.944, 1.721, "plain", cols=4)],
        ],
        creamery,
        "328489",
    )
    with at((0, -d * 0.5, z)):
        for s in sides:
            box((s * 1.946, 0, 1.744), (0.148, 0.264, 1.699), jade, 0.013)
            cyl((s * 2.028, -0.289, 2.604), 0.066, 0.188, tin, X, n=10, b=0.009)
            box((s * 2.107, -0.169, 2.604), (0.134, 0.267, 0.171), tin, 0.012)
        box((0, 0.146, b), (4.298, 1.049, 0.128), chrome, 0.017)
        box((0, -0.37, b - 0.068), (4.301, 0.065, 0.111), raspberry, 0.015)
        for x, c in zip(row(6, 0.602), [white, mint, pink, choc, sky, peach]):
            with at((x, 0.318, b + 0.067)):
                flat_panel(O, 0.584, 0.58, 0.048, 0.083, tin, Z, 2)
                flat_panel((0, 0, 0.031), 0.551, 0.549, 0.052, 0.073, chrome, Z, 2)
                ell((0, 0, 0.039), (0.251, 0.242, 0.12), c, n=10, m=4, q=0.75)
        for x in row(3, 1.417):
            box((x, -0.203, 0.587), (0.117, 0.494, 0.108), jade, 0.006)
            beam((x, -0.129, 0.31), (x, -0.341, b - 0.079), 0.104, jade, 0.009)
        pin = (0, -0.289, 2.604)
        with part("Sunblind", pin):
            for x, c in zip(row(13, 0.296), [parfait, creamery] * 7):
                box((x, -0.314, 1.82), (0.295, 0.079, 1.51), c, 0.003)
            for v in sides:
                box((0, -0.307, 1.831 + v * 0.699), (3.771, 0.121, 0.088), jade, 0.009)
                cyl((v * 1.728, -0.289, 2.604), 0.073, 0.344, tin, X, b=0.005, n=10)
            tube(
                [
                    (-0.206, -0.329, 1.283),
                    (-0.206, -0.414, 1.283),
                    (0.206, -0.414, 1.283),
                    (0.206, -0.329, 1.283),
                ],
                0.026,
                brass,
                n=7,
            )
        motion("Sunblind", "x", [-82, 0])
        socket("Counter", (0, -0.303, b + 0.066))
        route_mark(
            "Counter",
            3.447,
            1.039,
            "counter",
            (0, 0, b + 0.307),
            "Sunblind",
            -82,
            length=0.831,
        )
        house_sign(
            w, raspberry, 3.203, "GELATO", 0.451, cream, slant=0.056, tracking=1.313
        )
    with at((0, 0, h + z)):
        press(
            O,
            [
                (-0.112, w + 0.369, d + 0.382, 0.308),
                (-0.059, w + 0.656, d + 0.655, 0.379),
                (0.093, w + 0.721, d + 0.691, 0.385),
                (0.17, w + 0.559, d + 0.551, 0.362),
            ],
            jade,
        )
        press(
            O,
            [
                (0.155, w + 0.615, d + 0.615, 0.391),
                (0.23, w + 0.615, d + 0.615, 0.391),
                (0.28, w + 0.448, d + 0.448, 0.317),
            ],
            creamery,
        )
        cyl((0, 0, 0.445), 0.89, 0.344, raspberry, n=22, r2=0.731, b=0.034)
        cyl((0, 0, 0.631), 0.671, 0.351, creamery, n=22, r2=0.358, b=0.035)
        cyl((0, 0, 0.788), 0.232, 0.219, tin, n=14)
        with part("Sundae", (0, 0, 0.892)):
            cyl((0, 0, 0.972), 0.412, 0.144, jade, n=16)
            cornet((0.24, 0, 0.982), 0.957)
        # The rooftop figure spins on a bearing just clear of its static base.
        socket("SignAxis", (0, 0, 0.892))
        motion("Sundae", "y")


def pie_relief(p, r=0.722):
    with at(p, scale=r):
        disk(O, 0.972, 0.187, "efb355", n=25)
        disk((0, -0.098, 0), 0.89, 0.088, "ef994e", n=24)
        disk((0, -0.151, 0), 0.847, 0.056, gloss("fad372"), n=24)
        ring((0, -0.081, 0), 0.952, 0.104, "d58847", Y, n=25, k=7)
        for x, z in circle(7):
            disk(
                (0.633 * x, -0.19, 0.633 * z),
                0.161,
                0.07,
                gloss("bc3829"),
                n=11,
                b=0.021,
            )
            ell(
                (0.39 * x, -0.192, 0.379 * z),
                (0.052, 0.041, 0.123),
                leaf,
                (0, x * 2 + z, 0),
                n=8,
            )
        disk((0, -0.187, 0), 0.199, 0.074, gloss("b53623"), n=14)


def pizza_oven(p):
    with at(p):
        box((0, 0.085, 0.603), (2.726, 2.383, 1.206), firbeam, 0.052)
        box((0, 0.079, 1.139), (3.127, 2.551, 0.254), sillstone, 0.038)
        for j in range(3):
            with at((0, -1.079, 0.224 + j * 0.277)):
                for x in row(7, 0.332):
                    disk((x, 0.174, 0), 0.149, 0.41, stain("99502e"), n=8)
                    disk((x, -0.027, 0), 0.113, 0.019, stain(honey), n=8)
        turned(
            (0, 0.032, 1.259),
            [
                (1.314, 0),
                (1.291, 0.309),
                (1.169, 0.669),
                (0.894, 1.023),
                (0.551, 1.269),
                (0.132, 1.391),
            ],
            "b54a28",
            22,
        )
        with at((0, -1.204, 1.319)):
            poly(
                [(-0.713, -0.058), (0.713, -0.058)]
                + [
                    (0.713 * cos(P * t / 14), 0.699 * sin(P * t / 14))
                    for t in range(15)
                ],
                0.032,
                0.263,
                coal,
                F,
            )
            for i in range(13):
                a, b = i * P / 13 + 0.004, (i + 1) * P / 13 - 0.004
                poly(
                    [
                        (r * cos(t), r * sin(t))
                        for r, t in [(0.653, a), (0.856, a), (0.856, b), (0.653, b)]
                    ],
                    0.102,
                    0.278,
                    stain(terracotta, 0.167),
                    F,
                )
            for x in row(5, 0.196):
                ell(
                    (x, -0.184, 0.102),
                    (0.097, 0.048, 0.178 + abs(x) * 0.13),
                    "Eff852f",
                    rot=(0, x, 0),
                    n=7,
                    m=4,
                )
            box((0, -0.103, -0.072), (1.698, 0.607, 0.149), stone, 0.019)
            socket("Oven", (0, -0.257, 0.006))


def pizzeria():
    edit(
        "Replaced the blank box with a long trattoria, exposed dome oven, wood store and projecting brick flue. The green awning breaks at a suspended pizza medallion and street tables occupy a sheltered end."
    )
    w, d, h = 8.496, 8.034, 4.483
    z = floor0
    plinth(w, d)
    side = simple_row([-2.423, 0], "stone", w=1.629, b=0.811, h=1.731)
    level(
        w,
        d,
        z,
        h,
        "edaf63",
        [
            [
                show_window(-2.662, 2.271, lagoon),
                entry(2.464, 1.373, c=vermilion),
                show_window(0.063, 2.497, lagoon),
            ],
            side + [opening(2.317, 2.124, 1.027, 2.172)],
            simple_row([-2.267, 0, 2.267], "slat", vermilion, w=1, b=1.131, h=1.341),
            simple_row([-2.453, 0, 2.453], "drape", w=1.671, b=0.914, h=1.647),
        ],
        sockle="c57b55",
        cornice=oldwhite,
    )
    hip_roof(w, d, z + h, 2.353, "d45430", 0.163, 0.34, oldwhite, "tile")
    with at((0, -d * 0.5, z)):
        house_sign(w, lagoon, 3.561, "PIZZA", 0.479, length=2.937)
        pullout((-1.35, -0.174, 2.677), 5.329, 1.511, lagoon, creamery, 15, 0.359)
        pullout((2.554, -0.114, 2.66), 2.193, 1.272, lagoon, creamery, 7, 0.33)
        with at((-3.758, -0.526, 3.707)):
            box((0, 0.13, 0.452), (0.129, 0.829, 0.102), iron, 0.011)
            with at((0, -0.427, -0.064), rot=(0, 0, -P * 0.456)):
                pie_relief(O, 0.657)
                with at((0, 0.065, 0), rot=(0, 0, P)):
                    pie_relief(O, 0.653)
    with at((w * 0.5 - 0.171, 2.317, z), rot=(0, 0, P * 0.5)):
        pizza_oven((0, -0.374, -z))
        with at((0, -0.34, 2.213)):
            box((0, 0, 2.241), (1.159, 1.145, 4.689), "b4522f", 0.029)
            for h in (1.421, 3.811, 4.463):
                flue_course(1.158, 1.143, h, "c86d49")
            box((0, 0, 4.601), (1.442, 1.431, 0.171), terracotta, 0.017)
            chimney_can((0, 0, 4.562), tin)
    for x in [-2.64, -0.334]:
        with at((x, -d * 0.5 - 1.452, 0)):
            cyl((0, 0, 0.423), 0.068, 0.843, tin, n=11)
            cyl((0, 0, 0.049), 0.411, 0.096, iron, n=12, r2=0.124)
            cyl((0, 0, 0.842), 0.573, 0.079, trim, n=17, b=0.018)
            garden_pot(0, 0, 0.881, vermilion, 0.133, True)
            for s in sides:
                with at((s * 0.781, 0.167, 0)):
                    cyl((0, 0, 0.499), 0.26, 0.112, vermilion, n=13)
                    for a, b in circle(3):
                        stick(
                            (a * 0.228, b * 0.228, 0.002),
                            (a * 0.154, b * 0.154, 0.486),
                            0.041,
                            gun,
                            n=7,
                        )


def flowers_pail(x, y, z, r, c, garnish=cherry, hang=False):
    with at((x, y, z), scale=r):
        turned(
            O,
            [
                (0.718, 0),
                (0.773, 0.072),
                (0.914, 1.218),
                (1, 1.238),
                (1, 1.343),
                (0.821, 1.349),
                (0.78, 1.104),
            ],
            c,
            n=13,
        )
        cyl((0, 0, 1.213), 0.815, 0.102, choc, b=0, n=11)
        if hang:
            for a, b in circle(3):
                tube(
                    [
                        (0.955 * a, 0.955 * b, 1.176),
                        (0.86 * a, 0.86 * b, 2.211),
                        (0, 0, 5.603),
                    ],
                    0.028,
                    brass,
                    n=6,
                )
        for j, (u, v) in enumerate(circle(5)):
            p = (
                u * rng().uniform(0.55, 0.991),
                v * 0.748,
                1.53 + rng().uniform(0.102, 0.483),
            )
            stick((0.27 * u, 0.27 * v, 1.171), p, 0.061, "325c2c", n=5)
            ell(
                (0.771 * u, 0.771 * v, 1.514),
                (0.651, 0.296, 0.399),
                stain("468148", 0.16),
                (0.122, -0.44, T * j / 5),
                n=7,
                m=4,
            )
            with at(p, (1.23 + 0.417 * v, 0, T * j / 5 + P * 0.5)):
                rr = 0.467
                for a, b in circle(6):
                    ell(
                        (rr * a * 0.552, rr * b * 0.552, 0.089),
                        (0.251, 0.218, 0.15),
                        stain(garnish, 0.135),
                        n=5,
                        m=3,
                    )
                ell((0, 0, 0.181), 0.174, "ffbb39", n=7, m=4)
        ell((0, 0, 1.638), (0.59, 0.579, 0.431), stain("48733d", 0.091), n=9, m=4)


def florist_corner():
    edit(
        "Cut a second entrance through the florist into a glazed propagating house. Separated hanging planters from the blind, arranged pails of cut flowers at three heights and put a watering tap on the service wall."
    )
    w, d, h = 5.733, 6.395, 3.787
    z = floor0
    iris = board("294d42")
    with at((-1.421, 0, 0)):
        plinth(w, d, z)
        level(
            w,
            d,
            z,
            h,
            "ffd283",
            [
                [
                    entry(1.527, 1.327, c=iris, number="21"),
                    show_window(-1.028, 2.778, iris),
                ],
                [opening(0.769, 1.652, 0, 2.651)],
                [
                    hatch(-1.432, 1.51, 0.819, 1.524, "slat", iris),
                    entry(1.352, 1.314, c=iris, name="Yard", key="Service"),
                ],
                simple_row([-1.62, 1.62], "drape", iris, 1.673, 0.876, 1.648),
            ],
            iris,
            "866e56",
        )
        with at((w * 0.5, 0.769, z), (0, 0, P * 0.5)):
            route_mark("Greenhouse", 1.489, 2.23, at_door=(0, 0, 0.04))
            for x in sides:
                box((0.828 * x, 0, 1.353), (0.102, 0.251, 2.713), iris, 0.007)
        with at((0, -d * 0.5, z)):
            house_sign(w, iris, 3.137, "IRIS", 0.427, tracking=2.166, length=1.968)
            for x in [-1.544, 1.544]:
                flower(
                    (x, -0.252, 3.151),
                    0.263,
                    "ffe2bc",
                    "f1ad28",
                    5,
                    rot=(P * 0.5, 0, 0),
                )
            pullout(
                (-1.047, -0.13, 2.47),
                3.321,
                1.669,
                "eda558",
                oldwhite,
                n=9,
                depth=0.287,
            )
            box((-1.027, -0.562, 0.548), (2.715, 0.597, 0.144), iris, 0.026)
            for t in sides:
                box(
                    (-1.041 + 1.034 * t, -0.512, 0.269),
                    (0.156, 0.569, 0.55),
                    iris,
                    0.017,
                )
            for j, x in enumerate([-2.068, -1.417, -0.679, 0.04]):
                flowers_pail(
                    x,
                    -0.627,
                    0.621,
                    0.275 + 0.025 * (j % 2),
                    creamery,
                    ["ce3657", "e09c31", "e75f35", "b68ad1"][j],
                )
            for j, x in enumerate([-2.179, -1.382, -0.52]):
                flowers_pail(
                    x, -1.265, -z, 0.357, "55746e", ["e2a22d", "fff4e4", "ec5072"][j]
                )
            socket("Bouquets", (-1.718, -0.956, 0.774))
        z += h
        slab(w, d, z)
        pair = simple_row([-1.534, 1.534], "leaf", iris, 1.32, 0.684, 1.651, pot=True)
        level(
            w,
            d,
            z,
            3.128,
            "ffdfaa",
            [
                pair,
                simple_row([-1.681, 1.681], w=1.054, b=1.25, h=1.099),
                simple_row([0], "leaf", iris, 1.651, pot=True),
                pair,
            ],
            cornice=trim,
        )
        gable(
            w,
            d,
            z + 3.128,
            2.654,
            "ffdfaa",
            "40836c",
            rim=iris,
            profile="seam",
            ends="round",
        )
        for s in sides:
            tube(
                [
                    (s * 2.583, -d * 0.5, 3.618),
                    (s * 2.583, -d * 0.5 - 1.028, 3.618),
                    (s * 2.583, -d * 0.5 - 1.028, 3.494),
                ],
                0.039,
                iron,
                n=7,
            )
            flowers_pail(
                s * 2.583,
                -d * 0.5 - 1.028,
                2.148,
                0.25,
                brass,
                rose if s < 0 else ivory,
                True,
            )
        with at((0.007, d * 0.5, 0)):
            tube(
                [
                    (0, 0.238, 0.02),
                    (0, 0.238, 0.922),
                    (0, 0.391, 0.922),
                    (0, 0.391, 0.83),
                ],
                0.049,
                brass,
                n=9,
            )
            box((0, 0.143, 0.547), (0.182, 0.224, 0.157), tin, 0.019)
            ring((0.114, 0.24, 0.813), 0.122, 0.019, vermilion, X, n=11, k=6)
            stick((0, 0.24, 0.813), (0.126, 0.24, 0.813), 0.028, brass, n=8)
            for u, v in circle(3):
                stick(
                    (0.114, 0.24, 0.813),
                    (0.114, 0.24 + 0.124 * u, 0.813 + 0.124 * v),
                    0.014,
                    vermilion,
                    n=6,
                )
    with at((1.443 + 1.339, -0.372, 0)):
        a, b = 2.678, 4.985
        plinth(a, b)
        level(
            a,
            b,
            floor0,
            2.988,
            jade,
            [
                [hatch(0, 2.157, 0.459, 2.318, cols=3, rows=3, fg=iris)],
                [hatch(0, 4.47, 0.459, 2.318, cols=6, rows=3, fg=iris)],
                [hatch(0, 2.157, 0.459, 2.318, cols=3, rows=3, fg=iris)],
                None,
            ],
            iris,
        )
        with at((0, 0, 3.124)):
            glass_roof(a, b, 1.138, iris)
        for j, y in enumerate(row(5, 0.943)):
            garden_pot(0.748, y, floor0, "b14731", 0.392)
            if j < 2:
                garden_pot(-0.587, y, floor0, jade, 0.312)
        garden_pot(0.694, -b * 0.5 - 0.747, 0, terracotta, 0.614)


def streamline(p, w, d, r, h, base_c=chrome):
    with at(p):
        press(
            O,
            [
                (0, w - 0.111, d - 0.107, r - 0.058),
                (0.067, w, d, r),
                (h - 0.06, w, d, r),
                (h, w - 0.103, d - 0.099, r - 0.049),
            ],
            base_c,
            n=7,
        )


def booths(p, count, pitch=2.32, rotation=0):
    for j, x in enumerate(row(count, pitch)):
        with at(p, (0, 0, rotation)), at((x, 0, 0)):
            for t in sides:
                with at((t * pitch * 0.381, 0, 0)):
                    box((0, 0, 0.296), (0.501, 1.361, 0.597), tone(tin, 0.676), 0.041)
                    box((0, 0, 0.644), (0.531, 1.394, 0.181), gloss("c33d33"), 0.082)
                    box(
                        (t * 0.231, 0, 0.946),
                        (0.153, 1.426, 0.871),
                        gloss("c33d33"),
                        0.073,
                        (0, t * 0.092, 0),
                    )
                    box(
                        (t * 0.254, 0, 1.307),
                        (0.159, 1.428, 0.048),
                        cream,
                        0.016,
                        (0, t * 0.092, 0),
                    )
            press(
                (0, 0, 0.892),
                [(0, 0.776, 1.321, 0.211), (0.107, 0.779, 1.324, 0.213)],
                creamery,
            )
            cyl((0, 0, 0.451), 0.081, 0.941, gun, n=9)
            bottle((0.116, -0.381, 0.999), 0.066, 0.236, red, white, False)
            box((-0.131, -0.421, 1.094), (0.189, 0.154, 0.193), steel, 0.027)
            box((-0.131, -0.424, 1.196), (0.083, 0.082, 0.044), white, 0.012)
            stick((0, -0.24, 2.35), (0, -0.24, 3.411), 0.027, iron, n=7)
            cyl((0, -0.24, 2.373), 0.304, 0.224, gloss(red), n=11, r2=0.099)
            ell((0, -0.24, 2.241), (0.221, 0.221, 0.121), lamp, n=10, m=4)


def hillside_diner():
    edit(
        "Bent the ends of the diner around its booths with curved stainless skirts and segmented glass. Lit the italic letters and steam. A ribbed cup and scarlet speed lines break up the low roof."
    )
    w, d, h = 11.62, 6.647, 3.64
    z = 0.139
    r = 1.077
    cherry_c = gloss("cc4432")
    sea = gloss("3db6ad")
    streamline(O, w + 0.272, d + 0.266, r + 0.158, z, steel)
    with at((0, 0, z)):
        for i, l in four_sides(w, d):
            width = l - 2 * r
            if i == 0:
                bays = [
                    opening(
                        -1.279,
                        6.794,
                        0.811,
                        2.059,
                        lambda: frame_strip(6.794, 2.059, 6),
                    ),
                    entry(3.414, 1.451, c=raspberry, number="4", stepstone=False),
                ]
            elif i == 2:
                bays = [
                    entry(
                        -2.722,
                        1.281,
                        c=jade,
                        number="4",
                        key="Kitchen",
                        name="BackDoor",
                        stepstone=False,
                    )
                ] + simple_row(
                    [0.37, 2.832],
                    "plain",
                    cornblue,
                    1.715,
                    1.406,
                    1.143,
                    fg=steel,
                    cols=3,
                )
            else:
                bays = [
                    opening(
                        0,
                        width - 0.254,
                        0.811,
                        2.059,
                        lambda: frame_strip(width - 0.254, 2.059, 4),
                    )
                ]
            bond(width + 0.024, h, bays, sea)
            for j in range(5):
                zz = 0.156 + j * 0.126
                x = 2.564 if i == 0 else -3.495 if i == 2 else width * 0.5
                box(
                    ((x - width * 0.5) * 0.5, -0.106, zz),
                    (x + width * 0.5, 0.094, 0.073),
                    steel,
                    0.011,
                )
                if i in (0, 2):
                    a = 4.298 if i == 0 else -1.968
                    box(
                        ((a + width * 0.5) * 0.5, -0.106, zz),
                        (width * 0.5 - a, 0.094, 0.073),
                        steel,
                        0.011,
                    )
            for v in sides:
                box((v * width * 0.5, 0, h * 0.5), (0.169, 0.233, h), chrome, 0.014)
        for x in sides:
            for y in sides:
                with at((x * (w * 0.5 - r), y * (d * 0.5 - r), 0), scale=(x, y, 1)):
                    for j in range(5):
                        ang = (j + 0.5) * P / 10
                        with at(
                            (r * cos(ang), r * sin(ang), 0), rot=(0, 0, ang + P * 0.5)
                        ):
                            span = 2 * r * tan(P / 20)
                            box((0, 0, 0.406), (span + 0.011, 0.163, 0.812), sea, 0)
                            box(
                                (0, -0.042, 1.835),
                                (span + 0.017, 0.026, 2.067),
                                wallglass,
                                0,
                            )
                            box((0, 0, 3.214), (span + 0.012, 0.167, 0.829), sea, 0)
                            box(
                                (span * 0.5, -0.025, 1.839),
                                (0.061, 0.091, 2.086),
                                steel,
                                0,
                            )
                    for j in range(5):
                        tube(
                            [
                                (
                                    (r + 0.119) * cos(P * i / 20),
                                    (r + 0.119) * sin(P * i / 20),
                                    0.156 + j * 0.126,
                                )
                                for i in range(11)
                            ],
                            0.043,
                            steel,
                            n=6,
                        )
        booths((-1.311, -2.472, 0), 3, 2.223)
        booths((4.881, 0.463, 0), 1, 2.836, P * 0.5)
        booths((-4.981, 0.416, 0), 1, 2.886, -P * 0.5)
        with at((0, 0, 2.947)):
            streamline(O, w + 0.366, d + 0.35, r + 0.202, 0.269, chrome)
            streamline((0, 0, 0.229), w + 0.531, d + 0.531, r + 0.278, 0.327, cherry_c)
            streamline((0, 0, 0.482), w + 0.762, d + 0.762, r + 0.396, 0.263, chrome)
            for i in range(2):
                with at((0, 0, 0.302 + 0.129 * i)):
                    tube(
                        [(a, b, 0) for a, b in rim(w + 0.562, d + 0.566, r + 0.277, 8)],
                        0.034,
                        "Lffde90",
                        n=7,
                        loop=True,
                    )
        streamline((0, 0, 3.527), w, d, r, 0.24, sea)
        with at((-0.207, -d * 0.5 + 0.464, 3.723)):
            for x in [-3.106, 0, 3.722]:
                box((x, 0, 0.365), (0.121, 0.121, 0.762), gun, 0.014)
            flat_panel((0, 0, 1.266), 8.661, 1.471, 0.347, 0.729, "1b5c68")
            gasket((0, -0.187, 1.266), 8.56, 1.34, 0.631, 0.048, chrome)
            enamel(
                (0.528, -0.199, 1.248),
                "DINER",
                0.843,
                "Lffe6ae",
                0.146,
                2.141,
                0.236,
                width=4.971,
            )
            for s in sides:
                for j in range(3):
                    x = (3.443 + 0.479 * s) * s
                    flat_panel(
                        (x, -0.191, 1.269 + 0.243 * (j - 1)),
                        0.836 - abs(j - 1) * 0.154,
                        0.108,
                        0.092,
                        0.051,
                        "Efa462a",
                    )
            with at((0, 0.196, 1.249), rot=(0, 0, P)):
                enamel(
                    O,
                    "DINER",
                    0.824,
                    cream,
                    0.096,
                    slant=0.236,
                    width=4.971,
                    name="Reverse",
                )
            box((-3.106, -0.711, 0.538), (0.334, 1.619, 0.108), steel, 0.014)
            beam((-3.106, -1.386, 0.503), (-3.106, 0.031, 0.059), 0.092, tin, 0.009)
            with at((-3.116, -1.46, 0.392)):
                cyl((0, 0, 0.273), 1.152, 0.186, trim, n=23, r2=1.263)
                turned(
                    (0, 0, 0.325),
                    [
                        (0.566, 0),
                        (0.753, 0.137),
                        (0.899, 0.562),
                        (0.934, 1.131),
                        (0.901, 1.177),
                        (0.808, 1.159),
                        (0.774, 0.867),
                    ],
                    gloss(white),
                    n=27,
                )
                cyl((0, 0, 1.431), 0.836, 0.041, gloss(choc), b=0, n=24)
                ring((0, 0, 1.321), 0.919, 0.044, sea, n=25, k=6)
                ring((-1.004, 0, 0.956), 0.386, 0.111, gloss(white), Y, n=17)
                for t in [-0.326, 0.179]:
                    curl(
                        [
                            (t, 0, 1.438),
                            (t - 0.641, 0, 2.062),
                            (t + 0.612, 0, 2.26),
                            (t + 0.131, 0, 2.82),
                        ],
                        0.062,
                        "Lfff1cc",
                        n=7,
                    )
        for x in [2.661, 3.944]:
            cyl((x, 1.772, 4.13), 0.439, 0.838, gun, n=14)
            cyl((x, 1.772, 4.546), 0.618, 0.223, steel, n=13, r2=0.168)
    socket("ToGo", (3.41, -d * 0.5 - 1.611, 0.91))


def frame_strip(w, h, n, c=chrome):
    with at((0, 0, h * 0.5)):
        frame_lite(w, h, c, n, 1, glass_col="G89c8cd")
        box((0, -0.049, h * 0.248), (w, 0.092, 0.047), c, 0)


def paperbacks(length, depth=0.263, base=0.383):
    """Mix sets and single volumes, with bookends taking up the remainder."""
    shades = [
        juniper,
        raspberry,
        larch,
        "26466b",
        "98532d",
        "edbd5b",
        "e3ad7f",
        "495530",
        "914d38",
    ]
    x = -length * 0.5 + 0.063
    end = length * 0.5 - 0.064
    while x + 0.101 < end:
        w = min(end - x, rng().uniform(0.069, 0.159))
        h = base * rng().uniform(0.741, 1.034)
        c = rng().choice(shades)
        with at((x + w * 0.5, rng().uniform(-0.027, 0.027), 0)):
            box((0, 0, h * 0.5), (w - 0.006, depth, h), c, 0.004)
            box((0, -depth * 0.5, h * 0.734), (w - 0.014, 0.007, 0.016), gilt, 0)
            if rng().random() > 0.502:
                box((0, -depth * 0.5, h * 0.19), (w - 0.011, 0.012, 0.026), gilt, 0)
        x += w
    for s in sides:
        box(
            (s * (length * 0.5 - 0.027), 0, base * 0.449),
            (0.041, depth, 0.978 * base),
            brass,
            0.003,
        )


def open_spread(p, scale=1, theta=0):
    with at(p, (theta, 0, 0), scale):
        for s in sides:
            with at(rot=(0, 0, 0.321 * s)):
                box((0.557 * s, 0.032, 0), (1.142, 0.116, 1.557), raspberry, 0.026)
                with at((0, -0.096, 0)):
                    path = [
                        (0.034, -0.062),
                        (0.161, -0.152),
                        (0.375, -0.168),
                        (0.643, -0.094),
                        (0.948, -0.111),
                        (1.026, -0.129),
                    ]
                    poly(
                        [(k * s, v + 0.098) for k, v in path]
                        + [(k * s, 0.129) for k in [1.026, 0.034]],
                        0,
                        1.413,
                        ivory,
                    )
                    for j in range(6):
                        d = 0.521 if j in (0, 4) else 0.883

                        def offset(x):
                            for (a, u), (b, v) in zip(path, path[1:]):
                                if a <= x <= b:
                                    return u + (v - u) * (x - a) / (b - a) + 0.095

                        points = [0.21] + [x for x, y in path if 0.21 < x < d] + [d]
                        points += [d, 0.21]
                        poly(
                            [(s * x, offset(x)) for x in points[:-2]]
                            + [(s * d, 0.027), (s * 0.21, 0.027)],
                            0.471 - 0.178 * j,
                            0.038,
                            brass if j == 0 else tone(copper, 0.74),
                        )
        cyl((0, 0, 0), 0.095, 1.565, raspberry, n=12)
        tube(
            [(0.02, -0.037, 0.721), (-0.072, -0.132, 0.614), (-0.097, -0.152, -0.992)],
            0.036,
            gloss("298075"),
            n=7,
        )


def bookshop():
    edit(
        "Gave the three-storey bookshop two stocked window cases and a returns slot, an open book with a trailing ribbon on the gable and a projecting sign. The hidden yard has a landing over the service door."
    )
    w, d = 6.211, 6.824
    z = floor0
    plinth(w, d, z, "847467")
    cover = board("28485c")

    def shop_case(length):
        for j in range(3):
            with at((0, -0.028, 0.449 * j)):
                box((0, 0, 0.019), (length, 0.454, 0.043), chestnut, 0.009)
                with at((0, -0.044, 0.038)):
                    if j == 2:
                        open_spread((0, -0.015, 0.216), 0.271, -0.128)
                    else:
                        paperbacks(length - 0.118)
        for t in sides:
            box((t * length * 0.463, 0, 0.527), (0.068, 0.419, 1.12), chestnut, 0.006)

    h = 3.764
    level(
        w,
        d,
        z,
        h,
        "bb754e",
        [
            [entry(0, 1.284, c=cover, number="41")]
            + [
                show_window(t * 1.872, 1.805, cover, cols=2, stock=shop_case)
                for t in sides
            ],
            simple_row([-1.731, 1.731], "stone", cover, 1.414, 0.988, 1.681, fg=cover),
            [
                entry(1.647, c=vermilion, name="Return", key="Yard"),
                hatch(-1.111, 2.07, 1.376, 1.127, fg=cover, cols=3),
            ],
            [hatch(0.174, 1.671, 1.416, 1.227, fg=cover)],
        ],
        cover,
        "75412f",
    )
    with at((0, -d * 0.5, z)):
        house_sign(w, cover, 3.154, "BOOKS", 0.559, gilt, length=3.043)
        for s in sides:
            lantern_bracket((s * 0.874, -0.123, 2.589), 1.07)
        with at((2.026, -0.119, 0.268)):
            flat_panel(O, 1.086, 0.332, 0.132, 0.069, brass)
            box((0, -0.073, 0), (0.911, 0.022, 0.119), choc, 0.009)
            box((0, -0.143, 0.065), (0.987, 0.146, 0.059), brass, 0.012, (0.291, 0, 0))
            socket("BookReturn", (0, -0.216, 0))
        with at((-2.101, -0.82, -z)):
            box((0, 0, 0.274), (1.511, 0.698, 0.549), cover, 0.034)
            for x in sides:
                box((0.724 * x, 0, 0.656), (0.071, 0.699, 0.422), cover, 0.008)
            for t in sides:
                box((0, 0.323 * t, 0.641), (1.456, 0.069, 0.219), lagoon, 0.009)
                with at((0, 0.137 * t, 0.546)):
                    paperbacks(1.355, 0.235, 0.386)
    z += h
    for i in range(2):
        slab(w, d, z)
        level(
            w,
            d,
            z,
            3.276,
            "b1684a",
            [
                simple_row(
                    [-1.494, 1.494], "stone", cover, 1.679, 0.724, 1.892, fg=oldwhite
                ),
                simple_row([-2.161, 0, 2.161], "drape", cover, 1.168, 0.914, 1.706),
                (
                    simple_row([-1.609, 1.609], "leaf", cover, 1.241, 0.764, 1.894)
                    if i
                    else [
                        hatch(-1.609, 1.241, 0.764, 1.894, "stone"),
                        entry(
                            1.65,
                            c=cover,
                            number="42",
                            name="Apartment",
                            key="Balcony",
                            stepstone=False,
                        ),
                    ]
                ),
                simple_row([-0.213, 2.102], "plain", cover, 1.118, 1.211, 1.391),
            ],
            cornice=trim,
        )
        for x in sides:
            for y in sides:
                for j in range(6):
                    box(
                        (x * w * 0.498, y * d * 0.498, z + 0.241 + j * 0.536),
                        (0.372 if j % 2 else 0.591, 0.515 if j % 2 else 0.32, 0.527),
                        stain("cda079"),
                        0.014,
                    )
        z += 3.276

    def book(t):
        if t < 0:
            disk((0, -0.072, 1.161), 1.171, 0.211, cover, n=26)
            ring((0, -0.177, 1.161), 1.147, 0.048, brass, Y, n=26, k=6)
            open_spread((0, -0.385, 1.222), 0.813)
            box((0, -0.204, 1.242), (0.109, 0.453, 1.163), cover, 0.018)
        else:
            round_window(0, 0.986, 0.648, oldwhite)

    gable(
        w,
        d,
        z,
        3.189,
        "c67d54",
        shale,
        True,
        oldwhite,
        ends=book,
        profile="slate",
        over=0.406,
    )
    coalstack((-2.115, 2.563, z + 0.628), 3.176, "8d4534", 2)
    with at((-2.619, -d * 0.5 - 0.692, 5.669)):
        for t in sides:
            box((0, 0.032, t * 1.133), (0.109, 1.986, 0.094), iron, 0.011)
            beam(
                (0, 0.627, t * 1.133 - 0.511),
                (0, -0.382, t * 1.133),
                0.047,
                iron,
                0.008,
            )
        with at((0, -0.616, 0), (0, 0, P * 0.5)):
            flat_panel(O, 1.29, 2.261, 0.198, 0.502, cover)
            for s in sides:
                with at((0, 0.107 * s, 0), (0, 0, P if s > 0 else 0)):
                    gasket(O, 1.155, 2.131, 0.452, 0.032, gilt)
                    open_spread((0, -0.126, 0.05), 0.488)
    with at((-1.65, d * 0.5, 3.839), (0, 0, P)):
        balcony(O, 2.646, 1.766, firbeam, True)
        for s in sides:
            beam(
                (0.994 * s, -0.066, -0.623),
                (0.994 * s, -0.951, -0.031),
                0.126,
                chestnut,
                0.013,
            )


def char_fish(p, r=1, back="246575", belly="f4dfb6", sign=False):
    # Nose toward -X. Cross sections thin toward the forked tail.
    with at(p, scale=r):
        K = 13 if sign else 7
        body = [
            (-1.014, 0.042, 0.089),
            (-0.813, 0.168, 0.278),
            (-0.479, 0.241, 0.359),
            (-0.129, 0.226, 0.347),
            (0.364, 0.19, 0.268),
            (0.717, 0.063, 0.089),
            (0.872, 0.076, 0.091),
        ]
        first = len(source.model.active.v)
        skin([[(x, u * w, v * h) for u, v in circle(K)] for x, w, h in body], back)
        now = source.model.active
        shades = [
            pigment(mix(belly, back, min(1, max(0, v + 0.562))))[1]
            for u, v in circle(K)
        ]
        now.c[first:] = shades * (len(body) + 2)
        poly(
            [
                (0.699, 0.021),
                (1.11, 0.298),
                (1.051, 0.001),
                (1.108, -0.282),
                (0.697, -0.011),
            ],
            0,
            0.061,
            back,
            F,
        )
        poly(
            [(-0.402, 0.272), (0.159, 0.513), (0.152, 0.42), (0.317, 0.21)],
            0,
            0.034,
            back,
            F,
        )
        for t in sides:
            ell((-0.763, 0.153 * t, 0.091), 0.068, choc, n=8, m=4)
            if sign:
                ell((-0.766, 0.206 * t, 0.122), 0.027, ivory, n=6, m=4)
                ell(
                    (-0.171, 0.209 * t, -0.092),
                    (0.211, 0.048, 0.074),
                    back,
                    (0, 0.392, 0),
                    n=12,
                    m=4,
                )
                for i in range(4):
                    x = 0.058 + i * 0.123
                    ell(
                        (x, (0.212 - 0.009 * i) * t, 0.051),
                        (0.033, 0.021, 0.054),
                        cream,
                        n=7,
                        m=4,
                    )
                curl(
                    [
                        (-0.542, t * 0.218, 0.183),
                        (-0.411, t * 0.274, 0),
                        (-0.483, t * 0.211, -0.161),
                    ],
                    0.015,
                    back,
                    n=5,
                )


def fishmonger():
    edit(
        "Gave the shingled fish house a split trading counter and a back entrance for staff. A fork-tailed char on an oak bracket, iced fish trays, a scale and three cork floats flag the catch."
    )
    w, d, h = 7.413, 6.368, 3.678
    z = floor0
    deep = board("1b4662")
    plinth(w, d, z)
    level(
        w,
        d,
        z,
        h,
        "b4ced3",
        [
            [opening(-1.223, 4.411, 0.821, 1.847), entry(2.223, c=deep, number="2")],
            simple_row(
                [-1.597, 1.596], "plain", deep, 1.641, 0.91, 1.599, cols=3, fg=deep
            ),
            [
                entry(-2.248, 1.403, c=cornblue, name="Staff", key="Quay"),
                hatch(0.202, 1.305, 1.031, 1.497, fg=deep),
                hatch(2.256, 1.361, 1.03, 1.497, fg=deep),
            ],
            simple_row([-0.199], "slat", deep, 2.056, 1.26, 1.269),
        ],
        deep,
        "738798",
    )
    with at((0, -d * 0.5, z)):
        house_sign(w, deep, 3.138, "FISH", 0.476, length=2.239)
        pullout(
            (-1.235, -0.171, 2.528), 4.777, 1.704, "418bc1", oldwhite, n=11, depth=0.212
        )
        with at((-1.218, 0, 0)):
            box((0, -0.083, 0.827), (4.693, 1.122, 0.137), steel, 0.014)
            for t in sides:
                box((t * 2.207, 0, 1.744), (0.175, 0.224, 1.823), deep, 0.009)
            for x in (-1.442, -0.245):
                with at((x, -0.164, 1.033), (0.246, 0, 0)):
                    box((0, 0, 0.024), (1.157, 0.782, 0.223), pitchpine, 0.017)
                    box((0, 0, 0.143), (1.062, 0.693, 0.084), ice, 0.014)
                    for t in sides:
                        box((0.54 * t, 0, 0.137), (0.088, 0.763, 0.178), larch, 0.011)
                    for i in range(12):
                        box(
                            (
                                rng().uniform(-0.416, 0.416),
                                rng().uniform(-0.252, 0.258),
                                0.201,
                            ),
                            (0.123, 0.118, 0.076),
                            stain("d4ebf4"),
                            0.018,
                            (0, 0.203, T * rng().random()),
                        )
                    for j, y in enumerate(row(3, 0.208)):
                        with at((0, y, 0.278), (-1.147, 0, 0)):
                            char_fish(O, 0.379, "4a8b93" if j % 2 else "b45c45")
            with at((1.359, -0.079, 0.891)):
                cyl((0, 0, 0.203), 0.263, 0.425, gloss(red), n=11, r2=0.174)
                gauge((0, -0.182, 0.266), 0.198)
                cyl((0, 0, 0.502), 0.149, 0.116, steel, n=13, r2=0.436)
                socket("Scale", (0, 0, 0.561))
            tube([(-2.101, 0.028, 2.416), (2.122, 0.028, 2.416)], 0.049, tin)
            for j, x in enumerate([-0.192, 0.374, 0.91]):
                with at((x, 0, 2.413), rot=(0, 0.154 * (j - 1), 0)):
                    stick((0, 0, 0), (0, 0, -0.327), 0.021, sand, n=6)
                    turned(
                        (0, 0, -0.721),
                        [(0.046, 0), (0.138, 0.122), (0.134, 0.327), (0.06, 0.47)],
                        oldwhite,
                        n=11,
                    )
                    cyl(
                        (0, 0, -0.563),
                        0.139,
                        0.158,
                        gloss(red if j != 1 else orange),
                        n=11,
                        b=0.009,
                    )
        with at((2.684, 0, 3.781)):
            tube([(0, 0.012, 0), (0, -1.266, 0), (0, -1.403, -0.113)], 0.049, iron, n=7)
            with at((0, -1.209, -0.473), (0, 0, P * 0.5)):
                char_fish(O, 0.729, "286586", sign=True)
            stick((0, -1.204, 0), (0, -1.204, -0.432), 0.026, iron, n=8)
        lantern_bracket((1.351, -0.124, 2.13))

    def crest(t):
        round_window(0, 1.07, 0.544, creamery)
        if t < 0:
            for k in range(10):
                a = T * k / 10
                with at(
                    (0.717 * cos(a), -0.188, 1.07 + 0.717 * sin(a)), rot=(0, -a, 0)
                ):
                    box(O, (0.339, 0.17, 0.089), larch, 0.009)
                    ell((0.194, 0, 0), (0.136, 0.081, 0.069), brass, n=8, m=4)

    gable(
        w,
        d,
        h + z,
        2.691,
        "93b8be",
        "37648e",
        True,
        deep,
        ends=crest,
        profile="slate",
        over=0.411,
    )
    with at((2.241, d * 0.5, h + z - 0.796), rot=(0, 0, P)):
        pullout((0, -0.113, -0.264), 2.396, 1.437, cornblue, n=7)
    for s in sides:
        downspout(s * w * 0.5, d * 0.5 + 0.195, z + h - 0.303, dx=s * 0.482, dy=0.032)


def barber_seat(p, ang):
    with at(p, (0, 0, ang)):
        cyl((0, 0, 0.088), 0.368, 0.171, steel, b=0.033, n=14, r2=0.163)
        cyl((0, 0, 0.367), 0.104, 0.501, iron, n=12)
        cyl((0, 0, 0.536), 0.156, 0.118, chrome, n=13)
        box((0, 0, 0.711), (0.843, 0.821, 0.203), gloss("bb4937"), 0.086)
        box(
            (0, 0.378, 1.103),
            (0.833, 0.173, 0.932),
            gloss("bb4937"),
            0.076,
            (-0.129, 0, 0),
        )
        for s in sides:
            tube(
                [
                    (s * 0.419, -0.252, 0.751),
                    (s * 0.419, -0.289, 1.034),
                    (s * 0.419, 0.327, 1.034),
                    (s * 0.419, 0.248, 0.639),
                ],
                0.036,
                chrome,
                n=7,
            )
            box((s * 0.414, -0.016, 1.06), (0.124, 0.682, 0.086), rubber, 0.039)
            stick(
                (s * 0.194, 0.404, 1.453), (s * 0.194, 0.442, 1.73), 0.029, chrome, n=7
            )
            stick(
                (s * 0.286, -0.242, 0.678), (s * 0.286, -0.778, 0.301), 0.037, tin, n=7
            )
        box((0, 0.431, 1.751), (0.661, 0.178, 0.256), gloss("9f392c"), 0.065)
        box((0, -0.827, 0.289), (0.667, 0.362, 0.094), rubber, 0.027, (0.174, 0, 0))


def barber_pole(p, name="StripedPole"):
    with at(p):
        for s in sides:
            cyl((0, 0.417, s * 0.922), 0.084, 0.73, tin, Y, b=0.018, n=10)
            cyl((0, 0.66, s * 0.922), 0.164, 0.179, gun, Y, b=0.023, n=10)
            with at((0, 0, 0.861 * s), scale=(1, 1, s)):
                turned(
                    O,
                    [
                        (0.237, 0),
                        (0.359, 0.065),
                        (0.354, 0.143),
                        (0.291, 0.171),
                        (0.239, 0.291),
                        (0.092, 0.34),
                    ],
                    chrome,
                    n=18,
                )
                cyl((0, 0, 0.078), 0.38, 0.041, gloss(red), n=18)
            cyl((0, 0, s * 0.824), 0.288, 0.084, steel, n=16, b=0.007)
        ell((0, 0, 1.431), 0.312, lamp, n=16)
        cyl(O, 0.286, 1.564, glass, n=24, b=0.004)
        with part(name):
            # A single drum made out of eight twisted continuous gores. The
            # pattern walks up the cylinder as the drum revolves.
            for j, c in enumerate([red, white, blue, white, red, white, blue, white]):
                rows = []
                for t in range(23):
                    pts = []
                    for k in range(4):
                        a = (j + k / 3) * P * 0.25 + 0.251 * t
                        pts.append(
                            (0.25 * cos(a), 0.25 * sin(a), 1.553 * (t / 22 - 0.5))
                        )
                    rows.append(pts)
                surface(rows, gloss(c))
            cyl(O, 0.244, 1.552, ivory, b=0, n=18)
        motion(name, "y")


def barber():
    edit(
        "Recessed a pair of red hydraulic chairs in front of bevelled mirrors. Gave the striped drum a clean free rotation inside its glass sleeve. Brass shear handles and a rear staircase identify the rooms above."
    )
    w, d, h = 5.124, 6.318, 3.81
    c = board("254456")
    plinth(w, d)
    level(
        w,
        d,
        floor0,
        h,
        "f1bc85",
        [
            [
                entry(0.921, 1.291, c=raspberry, number="6"),
                show_window(-1.032, 2.129, c, 0.622, 1.927, 2),
            ],
            [show_window(-0.881, 3.596, c, cols=3)],
            simple_row([-1.138, 1.138], w=1.136, h=1.224, b=1.263),
            simple_row([-0.911], w=1.696, b=1.171, h=1.344),
        ],
        c,
        "497489",
    )
    with at((0, -d * 0.5, floor0)):
        house_sign(w, c, 3.176, "BARBER", 0.431, white, length=3.056)
        barber_pole((2.054, -0.771, 1.642))
        for j in sides:
            barber_seat(
                (-1.112, 1.364, 0) if j < 0 else (1.661, 2.81, 0),
                0.511 if j < 0 else 0.762,
            )
            flat_panel((j * 1.291, 3.911, 1.677), 1.224, 2.087, 0.146, 0.514, chrome)
            gasket((j * 1.291, 3.817, 1.677), 1.227, 2.077, 0.511, 0.048, brass)
        box((0, 4.084, 1.411), (4.316, 0.212, 2.824), c, 0.023)
        box((0, 3.724, 0.831), (4.25, 0.658, 0.198), chestnut, 0.019)
        for t in [-1.612, -0.217, 0.062, 1.38]:
            bottle((t, 3.584, 0.928), 0.083, 0.281, lagoon, brass)
        with at((-1.963, -0.218, 3.201)):
            disk(O, 0.423, 0.138, raspberry, n=20)
            for j in sides:
                with at((0, -0.083, 0), rot=(0, -j * 0.439, 0)):
                    ring((0, 0, -0.211), 0.094, 0.027, gilt, Y, n=13, k=6)
                    poly(
                        [
                            (-0.041, -0.153),
                            (-0.037, 0.122),
                            (0.021, 0.346),
                            (0.039, -0.154),
                        ],
                        0,
                        0.035,
                        white,
                        F,
                    )
            bolt((0, -0.106, 0), 0.037, F, gilt)
    z = floor0 + h
    slab(w, d, z)
    level(
        w,
        d,
        z,
        3.168,
        "fad6a5",
        [
            simple_row([-1.274, 1.274], "shut", cornblue, w=1.063, b=0.774, h=1.671),
            simple_row([-1.63, 1.646], "drape", w=1.571),
            [
                entry(-1.259, c=juniper, name="Flat", key="Upper", stepstone=False),
                hatch(1.16, 1.34, 0.873, 1.437, "drape"),
            ],
            simple_row([-1.328, 1.391], "plain", w=1.151),
        ],
        cornice=creamery,
    )
    flat_coping(w, d, z + 3.168, c, 0.416)
    with at((-0.941, 0.517, z + 3.314)):
        box(O, (1.712, 2.421, 0.381), creamery, 0.026)
        for s in sides:
            with at((0.373 * s, 0, 0.251)):
                box(O, (0.686, 2.173, 0.104), wallglass, 0)
                for x in sides:
                    box((0.352 * x, 0, 0), (0.073, 2.29, 0.194), tin, 0.008)
                for y in row(6, 0.424):
                    box((0, y, 0), (0.717, 0.052, 0.132), tin, 0.006)
    with at((1.26, d * 0.5, 0), rot=(0, 0, P)):
        box((0, -0.936, z - 0.11), (2.238, 2.037, 0.204), firbeam, 0.017)
        for s in sides:
            box((s * 0.976, -1.756, z * 0.5), (0.138, 0.143, z), firbeam, 0.013)
        with at((-0.994, -0.992, z), rot=(0, 0, P * 0.5)):
            garden_rail(1.861, c=c)
        with at((0, -1.886, z)):
            garden_rail(2.058, c=c)
        # Stair runs across the back. Keep the door swing clear of the top tread.
        with at((1.116, -1.031, 0), rot=(0, 0, P * 0.5)):
            yard_steps(O, 1.442, z, 21, 5.502, c, oldwhite)


def garden_crate(p, index, r=1):
    c = [
        "de4235",
        "ed9135",
        "a3bf48",
        "f4c24f",
        "744683",
        "c43129",
        "8ca834",
        "e88930",
    ][index]
    with at(p, scale=r):
        box((0, 0, 0.064), (1.145, 0.858, 0.128), pitchpine, 0.011)
        for s in sides:
            box((s * 0.56, 0, 0.224), (0.07, 0.865, 0.443), larch, 0.007)
            for z in (0.107, 0.291):
                box((0, s * 0.429, z), (1.191, 0.058, 0.147), stain(pitchpine), 0.004)
        for j in range(12):
            x = (j % 4 - 1.5) * 0.261 + rng().uniform(-0.019, 0.019)
            y = (j // 4 - 1) * 0.261
            z = 0.261 + rng().uniform(-0.013, 0.008)
            if index == 3:
                ell(
                    (x, y, z),
                    (0.125, 0.131, 0.164),
                    stain(c, 0.079),
                    (0.171, 0.072, 0.276 * j),
                    n=7,
                    m=4,
                )
                ell(
                    (x + 0.013, y, z + 0.126),
                    (0.066, 0.071, 0.076),
                    stain(c, 0.052),
                    n=6,
                    m=3,
                )
            elif index == 4:
                ell(
                    (x, y, z),
                    (0.131, 0.136, 0.196),
                    stain(c, 0.143),
                    (0, 0.27, 0),
                    n=7,
                    m=4,
                )
                ell((x + 0.031, y, z + 0.166), (0.08, 0.086, 0.048), green, n=7, m=3)
            else:
                ell((x, y, z), (0.134, 0.131, 0.146), stain(c, 0.128), n=7, m=4)
                if index % 2 == 0 or index == 5:
                    stick((x, y, z + 0.11), (x + 0.01, y, z + 0.187), 0.019, bark, n=5)
                    if j % 3:
                        ell(
                            (x + 0.041, y, z + 0.159),
                            (0.052, 0.031, 0.024),
                            leaf,
                            (0.04, -0.113, 0.34 * j),
                            n=6,
                            m=3,
                        )
        box((-0.244, -0.466, 0.203), (0.335, 0.039, 0.26), creamery, 0.015)
        digits(
            (-0.244, -0.491, 0.203), str([6, 4, 5, 9, 4, 6, 7, 8][index]), 0.177, ink
        )


def greengrocer():
    from fieldwork import orchard_apple

    edit(
        "Fitted two angled market benches, eight hand-priced crates and a low-pitched canvas shade on cantilever arms. A pressed apple sign marks the entrance. The open pair at the back takes a produce cart."
    )
    w, d, h = 9.376, 7.146, 4.361
    plinth(w, d, 0.067, "877969")
    bays = [show_window(t * 2.761, 3.218, juniper, 1.126, 1.536, 3) for t in sides] + [
        entry(0, 1.471, c=vermilion, number="33", stepstone=False)
    ]
    side = simple_row([-1.768, 1.768], "shut", juniper, 1.39, 1.127, 1.557)
    level(
        w,
        d,
        0.067,
        h,
        "efb26c",
        [
            bays,
            side,
            [
                swing_pair(
                    1.369,
                    3.571,
                    0,
                    3.116,
                    juniper,
                    port="Produce",
                    glass_band=True,
                    kind="cart",
                ),
                hatch(-2.46, 1.837, 1.27, 1.443, fg=juniper, cols=3),
            ],
            side,
        ],
        juniper,
        "a75a38",
    )
    hip_roof(w, d, h + 0.067, 2.302, "467749", 0.167, 0.316, juniper, "tile")
    with at((0, -d * 0.5, 0)):
        house_sign(w, juniper, 3.541, "MARKET", 0.443, cream, length=3.231)
        pullout((0, -0.104, 2.646), w + 0.211, 2.241, "2b7d4f", creamery, 19, 0.444)
        for t in sides:
            x = (w * 0.5 - 0.094) * t
            tube(
                [
                    (x, -0.119, 1.86),
                    (x, -0.164, 2.021),
                    (x, -1.996, 2.647),
                    (x, -2.009, 2.733),
                ],
                0.056,
                juniper,
                n=8,
            )
            with at((2.792 * t, -1.185, 0.741), (0.267, 0, 0)):
                box(O, (3.221, 1.86, 0.144), larch, 0.013)
                for j in range(4):
                    x = 0.761 if j % 2 else -0.761
                    y = 0.45 if j > 1 else -0.45
                    garden_crate((x, y, 0.072), j + (t > 0) * 4, 0.999)
            for j in sides:
                for q in sides:
                    h = 0.724 + 0.191 * q
                    box(
                        (2.792 * t + j * 1.358, -1.185 + q * 0.704, h * 0.5),
                        (0.16, 0.181, h),
                        firbeam,
                        0.011,
                    )
            box((t * 2.791, -1.176, 0.25), (2.855, 0.168, 0.153), firbeam, 0.009)
            for j in sides:
                box(
                    (2.793 * t + 1.354 * j, -1.18, 0.26),
                    (0.132, 1.423, 0.141),
                    stain(firbeam),
                    0.008,
                )
        with at((0, -0.37, 4.297)):
            stick((0, 0, -0.424), (0, 0.376, -0.411), 0.081, iron, n=9)
            orchard_apple(O, 0.641, (0.103, -0.148, -1.289), red)
        socket("Till", (1.931, -0.713, 1.379))
    downspout(-w * 0.5 - 0.224, d * 0.5 - 0.187, 4.099, dx=-0.169, dy=0.256)


def blocks_train(p, r):
    with at(p):
        for j, c in enumerate([red, "dfa931", "39815c"]):
            with at(rot=(0, 0, -j * 0.849 + 0.726)), at((0, -r, 0.019)):
                base_c = gloss(c)
                box((0, 0, 0.439), (1.626, 0.813, 0.236), base_c, 0.047)
                for s in sides:
                    for t in sides:
                        # Match the track radius at each axle on the bend.
                        y = r - sqrt((r - 0.374 * s) ** 2 - 0.531**2)
                        with at((t * 0.531, y, 0.227)):
                            disk(O, 0.225, 0.139, gloss("243754"), b=0.021, n=16)
                            disk(
                                (0, s * 0.069, 0),
                                0.139,
                                0.054,
                                gloss(honey),
                                b=0.013,
                                n=12,
                            )
                            disk((0, s * 0.099, 0), 0.051, 0.039, gilt, b=0, n=10)
                if not j:
                    press(
                        (-0.412, 0, 0),
                        [(0.478, 0.688, 0.831, 0.068), (1.267, 0.688, 0.831, 0.068)],
                        base_c,
                        n=2,
                    )
                    box(
                        (-0.413, 0, 1.346),
                        (0.896, 1.106, 0.159),
                        gloss("306793"),
                        0.048,
                    )
                    for s in sides:
                        flat_panel(
                            (-0.401, s * 0.418, 0.979),
                            0.448,
                            0.396,
                            0.053,
                            0.058,
                            "253948",
                        )
                    cyl(
                        (0.308, 0, 0.793), 0.318, 0.811, gloss("3e86b7"), X, 0.039, n=13
                    )
                    cyl((0.749, 0, 0.794), 0.332, 0.123, brass, X, b=0.012, n=13)
                    cyl((0.817, 0, 0.783), 0.186, 0.112, lamp, X, b=0.016, n=14)
                    cyl((0.436, 0, 1.271), 0.139, 0.439, gloss(ink), n=10, r2=0.228)
                    cyl((0.436, 0, 1.516), 0.27, 0.107, gloss(red), n=12)
                else:
                    box((0, 0, 0.724), (1.349, 0.742, 0.558), base_c, 0.051)
                    box((0, 0, 1.089), (1.437, 0.844, 0.185), creamery, 0.049)
                    for s in sides:
                        for x in row(3, 0.398):
                            flat_panel(
                                (x, s * 0.373, 0.811),
                                0.29,
                                0.295,
                                0.031,
                                0.074,
                                gloss("274664"),
                            )
        for j in range(2):
            tube(
                [
                    (r * cos(a), r * sin(a), 0.457)
                    for a in [
                        -P * 0.5 + 0.726 - 0.849 * (j + 0.228 + k * 0.068)
                        for k in range(9)
                    ]
                ],
                0.068,
                brass,
                n=7,
            )


def toyshop():
    edit(
        "Turned the fixed sign into a clockwork locomotive and two coaches on a circular roof railway. Measured the wheels on both rails. Crenellations, two tapering towers, a star clock and blocks in the windows finish the toy fort."
    )
    w, d, h = 8.956, 7.458, 3.714
    z = floor0
    midnight = board("295387")
    saff = board("f1b332")

    def toys(width):
        for j, x in enumerate([-0.47, 0, 0.47]):
            with at((x, 0, 0), rot=(0, 0, (j - 1) * -0.142)):
                for i in range([1, 3, 2][j]):
                    c = [raspberry, saff, midnight, jade][(j + i) % 4]
                    box((0, 0, 0.186 + i * 0.372), (0.374, 0.374, 0.373), c, 0.029)
                    if j == 1:
                        star((0, -0.194, 0.191 + i * 0.372), 0.131, gilt, 0.029)
                    elif i == 0:
                        disk(
                            (0, -0.194, 0.191 + i * 0.372),
                            0.106,
                            0.034,
                            trim,
                            n=10,
                            b=0.007,
                        )
                if j != 1:
                    ell(
                        (0, 0, 0.553 + 0.372 * (j == 2)),
                        0.191,
                        gloss("ed9023"),
                        n=10,
                        m=6,
                    )

    plinth(w, d)
    level(
        w,
        d,
        z,
        h,
        "5a8cc3",
        [
            [entry(0, 1.545, 0, 2.597, raspberry, "7")]
            + [
                show_window(s * 2.033, 1.68, creamery, cols=1, stock=toys)
                for s in sides
            ],
            simple_row([-1.072, 1.781], "stone", w=1.63, b=0.941, h=1.753),
            [
                swing_pair(
                    -1.731,
                    3.231,
                    0,
                    2.827,
                    midnight,
                    port="Service",
                    glass_band=True,
                    kind="cart",
                ),
                show_window(1.961, 2.483, trim, cols=3, stock=toys),
            ],
            simple_row([-1.057, 1.753], "plain", w=1.571, b=0.944, h=1.747, fg=saff),
        ],
        midnight,
        "325174",
    )
    with at((0, -d * 0.5, z)):
        house_sign(6.506, raspberry, 3.173, "TOYS", 0.576, ivory, length=2.667)
        for t in sides:
            star((t * 2.13, -0.257, 3.189), 0.284, gilt, 0.074)
            lantern_bracket((0.984 * t, -0.143, 2.321))
    z += h
    slab(w, d, z)
    level(
        w,
        d,
        z,
        2.757,
        "447eb3",
        [
            simple_row([-2.072, 2.072], w=1.088, b=0.624, h=1.421),
            simple_row([-1.098, 1.612], w=1.413, b=0.692, h=1.336),
            simple_row([-2.763, 0, 2.763], "shut", raspberry, 1.18, 0.666, 1.457),
            simple_row([-1.019, 1.698], w=1.379, b=0.682, h=1.37),
        ],
        cornice=midnight,
    )
    with at((0, -d * 0.5 - 0.096, z + 1.38)):
        clockface(O, 0.869)
        ring((0, -0.128, 0), 0.853, 0.074, brass, Y, n=18, k=7)
    z += 2.757
    flat_coping(w, d, z, creamery, 0.283)
    for s in sides:
        turret(
            (s * 3.978, -d * 0.5 + 0.193, 0),
            1.034,
            z + 0.616,
            "4b78a8",
            "b73842",
            2.525,
            creamery,
            8,
            2,
            skip=[3, 4, 5],
        )
        for j in range(5):
            star(
                (
                    s * 3.975 + 0.304 * cos(j * T / 5),
                    -d * 0.5 - 0.935,
                    3.327 + 0.33 * sin(j * T / 5),
                ),
                0.129,
                gilt,
                0.056,
            )
        with at((s * 3.978, -d * 0.5 + 0.193, z + 3.484)):
            cyl((0, 0, 0.422), 0.049, 0.949, brass, n=8, b=0.003)
            poly([(0, 0.336), (1.127, 0.659), (0, 0.929)], 0, 0.052, gloss("edb335"), F)
    with at((0, 0, z + 0.172)):
        radius = 2.396
        for j in range(26):
            with at(rot=(0, 0, j * T / 26)):
                box((0, -radius, 0.067), (0.154, 1.155, 0.124), larch, 0.011)
        for s in sides:
            r = radius + s * 0.374
            # Rail head has a level running surface across the wheel tread.
            turned(
                O,
                [
                    (r - 0.074, 0.111),
                    (r + 0.074, 0.111),
                    (r + 0.074, 0.136),
                    (r + 0.034, 0.15),
                    (r + 0.034, 0.169),
                    (r + 0.061, 0.185),
                    (r + 0.051, 0.204),
                    (r - 0.051, 0.204),
                    (r - 0.061, 0.185),
                    (r - 0.034, 0.169),
                    (r - 0.034, 0.15),
                    (r - 0.074, 0.136),
                ],
                steel,
                n=50,
                closed=True,
                cap=False,
            )
        with part("Railway", (0, 0, 0.215)):
            blocks_train((0, 0, 0.1847), radius)
        motion("Railway", "y")
        for i, l in four_sides(w, d):
            n = round(l / 0.913)
            for j in row(n, l / n):
                if (
                    i == 0
                    and abs(j) > 2.736
                    or i % 2
                    and j * (-1 if i == 3 else 1) < -2.398
                ):
                    continue
                box((j, 0, 0.434), (0.493, 0.294, 0.451), trim, 0.017)
                box((j, 0, 0.657), (0.566, 0.361, 0.081), saff, 0.011)
