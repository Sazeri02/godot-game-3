"""Oddities from the evening route. Woodcarving, cast metal and small lights."""

from forms import *
from wildlife import taper_curve
from joinery import plinth, walnut, rosewood, timber_back, inset_panel
from vault import jewel
from volatile import midnight

ebony = board("39273d")
plum = board("663d58")
lilacwood = board("9e6778")
ivy = "346663"
whisper = "A77ffbb"
gloom = "281d39"
flare = "Vcc8cf6"
lantern = "Lffc465"
oldgold = "Mcb8f45"


def apparition(p, r, tint=whisper, spin=0):
    # The hem sweeps into a curled tail like the train of a bedsheet.
    with at(p, rot=(0, 0, spin), scale=r):
        profile = [
            (0.072, -0.982),
            (0.254, -0.871),
            (0.483, -0.751),
            (0.682, -0.608),
            (0.764, -0.439),
            (0.839, -0.116),
            (0.821, 0.32),
            (0.716, 0.588),
            (0.55, 0.777),
            (0.29, 0.874),
            (0.079, 0.905),
        ]

        def pos(a, w, z, j):
            u = max(0, -z)
            return (
                w * cos(a) + 0.747 * u**3,
                w * 0.688 * sin(a) + 0.241 * u**2,
                z + 0.136 * u * sin(5 * a),
            )

        turned(
            O,
            profile,
            tint,
            n=27,
            warp=pos,
            shade=lambda a, w, z, j: mix(
                tint, white, min(0.94, 0.35 + 0.24 * z + 0.151 * sin(a * 3))
            ),
        )
        for s in sides:
            ell((s * 0.292, -0.529, 0.212), (0.097, 0.066, 0.183), gloom, n=13)
            ell((s * 0.271, -0.584, 0.264), 0.035, white, n=9)
            taper_curve(
                [
                    (s * 0.65, 0, 0.064),
                    (s * 0.914, -0.117, 0.045),
                    (s * 1.078, -0.191, 0.284),
                ],
                [0.198, 0.151, 0.057],
                tint,
                n=10,
                steps=5,
            )
        ell((0, -0.582, -0.063), (0.104, 0.057, 0.113), gloom, n=12)


def haunted():
    # A curved pediment, feet and turned corner posts replace the straight case.
    for s in sides:
        for t in sides:
            p = (s * 0.576, t * 0.281, 0)
            with at(p):
                taper_curve(
                    [
                        (s * 0.094, t * 0.053, 0.043),
                        (s * 0.122, t * 0.04, 0.093),
                        (s * 0.059, t * 0.02, 0.132),
                        (0, 0, 0.266),
                    ],
                    [0.045, 0.06, 0.049, 0.104],
                    plum,
                )
                ell((s * 0.094, t * 0.054, 0.041), (0.089, 0.072, 0.041), oldgold, n=13)
        box((s * 0.654, 0.013, 1.107), (0.081, 0.676, 1.676), ebony, 0.014)
        with at((s * 0.695, 0, 1.086), rot=(0, 0, s * P / 2)):
            inset_panel(O, 0.59, 1.497, plum, ebony, 0.112, 0.034)
        x = s * 0.726
        turned(
            (x, -0.312, 0.233),
            [
                (0.079, 0),
                (0.079, 0.213),
                (0.056, 0.246),
                (0.049, 0.397),
                (0.044, 1.328),
                (0.06, 1.37),
                (0.078, 1.452),
                (0.077, 1.641),
            ],
            plum,
            n=17,
        )
        for z in [0.425, 0.55, 1.659, 1.732]:
            ring((x, -0.312, z), 0.065, 0.014, oldgold, n=14, k=5)
        for v in [0.416, 1.548]:
            box((s * 0.719, -0.381, v), (0.085, 0.157, 0.033), brass, 0.006)
            box((s * 0.684, -0.455, v), (0.109, 0.026, 0.033), oldgold, 0.005)
            cyl((s * 0.63, -0.441, v), 0.012, 0.038, brass)
    plinth((0, 0, 0.257), 1.616, 0.897, 0.161, plum)
    plinth((0, 0, 1.935), 1.663, 0.918, 0.149, plum, True)
    timber_back((0, 0.322, 1.104), 1.294, 1.612, ebony)
    wave = [
        (-0.805 + j * 0.067, 2.067 + 0.109 * cos(j * P / 6) + 0.021 * cos(j * P / 3))
        for j in range(25)
    ]
    poly([(-0.805, 1.946), (0.803, 1.946)] + wave[::-1], 0.043, 0.717, ebony, F)
    tube([(x, -0.4, h) for x, h in wave], 0.024, oldgold)
    for s in sides:
        with at((s * 0.306, -0.206, 1.976), rot=(0, 0, s * 0.58)):
            taper_curve(
                [
                    (0.016, 0, 0),
                    (0.053 * s, 0, 0.177),
                    (0.174 * s, -0.05, 0.303),
                    (0.118 * s, -0.073, 0.412),
                ],
                [0.11, 0.094, 0.052, 0.008],
                ebony,
            )
            ring((s * 0.045, 0, 0.16), 0.091, 0.013, oldgold, n=16)
        ell(
            (s * 0.122, -0.422, 2.033),
            (0.061, 0.035, 0.034),
            lantern,
            rot=(0, -s * 0.401, 0),
            n=12,
        )
    # The apparent darkness behind the opening is a carved pocket of three spirits.
    for x, y, z, r, a in [
        (0, -0.074, 1.276, 0.298, 0.14),
        (-0.281, 0.033, 0.762, 0.171, -0.494),
        (0.397, 0.045, 1.454, 0.122, 0.28),
    ]:
        with part("Spirit" + str(int(10 * z)), (x, y, z)):
            apparition((x, y, z), r, whisper if r > 0.2 else flare, a)
    for s, key in [(-1, "Portal_A"), (1, "Portal_B")]:
        pin = (s * 0.63, -0.441, 1.096)
        with part(key, pin), at(pin, rot=(0, 0, s * 0.625)), at((-s * 0.316, 0.029, 0)):
            box(O, (0.574, 0.055, 1.474), plum, 0.009)
            for z, h in [(-0.523, 0.308), (0.167, 0.972)]:
                inset_panel((0, -0.031, z), 0.496, h, ebony, plum, 0.054, 0.023)
            for z in [0.545, -0.587]:
                poly(
                    [
                        (-0.288 * s, z - 0.048),
                        (0.31 * s, z - 0.049),
                        (0.355 * s, z),
                        (0.31 * s, z + 0.048),
                        (-0.288 * s, z + 0.05),
                        (-0.225 * s, z),
                    ],
                    0.069,
                    0.029,
                    oldgold,
                    F,
                )
                for t in [-0.136, 0.204]:
                    bolt((s * t, -0.085, z), 0.021, F, iron)
                cyl((s * 0.315, -0.028, z), 0.028, 0.144, oldgold)
            x = -s * 0.186
            flat_panel((x, -0.071, -0.04), 0.094, 0.171, 0.039, 0.032, oldgold)
            disk((x, -0.102, -0.03), 0.03, 0.056, brass)
            ring((x, -0.136, -0.096), 0.063, 0.012, brass, F, n=16, k=6)
            # Curls ride with their door and cannot pass through its panel.
            taper_curve(
                [
                    (s * 0.071, -0.043, 0.33),
                    (s * 0.132, -0.155, 0.237),
                    (s * 0.034, -0.18, 0.109),
                    (s * 0.095, -0.156, -0.191),
                    (s * 0.136, -0.181, -0.397),
                    (s * 0.057, -0.204, -0.491),
                    (-s * 0.018, -0.223, -0.41),
                ],
                [0.058, 0.061, 0.054, 0.047, 0.037, 0.026, 0.005],
                "573671",
                n=11,
            )
            for z in [0.022, 0.368]:
                star((-0.092 * s, -0.066, z), 0.066, oldgold, 0.033, points=4)
        motion(key, "y", [-63, 29] if s < 0 else [-29, 63])
    note(clearance=["Portal_A", "Portal_B"], presentation_yaw=180)
    edit(
        "Carved a horned pediment over two independently opening purple doors and hung brass ring pulls on them. Bound each tendril to its door. Three separate wisps hide in the cabinet at different heights"
    )


def hatchling():
    # A single zigzag fracture sampled on identical meridians of both shell halves.
    c = "66428a"
    n = 48
    turned(
        O,
        [
            (0.531, 0),
            (0.586, 0.043),
            (0.608, 0.152),
            (0.564, 0.214),
            (0.416, 0.272),
            (0.236, 0.291),
        ],
        gun,
        n=20,
    )
    for h, r in [(0.092, 0.602), (0.181, 0.579)]:
        ring((0, 0, h), r, 0.014, whisper, n=20, k=5)
    for j in range(6):
        with at(rot=(0, 0, j * T / 6)):
            taper_curve(
                [
                    (0.429, 0, 0.136),
                    (0.56, 0, 0.251),
                    (0.58, 0, 0.443),
                    (0.538, 0, 0.557),
                ],
                [0.089, 0.072, 0.055, 0.047],
                iron,
                n=10,
                steps=4,
            )
            ell((0.539, 0, 0.561), (0.065, 0.066, 0.081), oldgold)
            bolt((0.595, 0, 0.489), 0.038, X, brass)
    z0 = 1.046

    def pos(i, z, offset=0):
        a = T * i / n
        w = (
            0.553
            * (1 - 0.124 * (z - 0.921))
            * sqrt(max(0.002, 1 - ((z - 0.924) / 0.751) ** 2))
            + offset
        )
        return w * cos(a), w * sin(a), z

    def gap(i):
        k = i % 4
        base = (
            z0
            + 0.058 * sin(2.231 * (i - k))
            + 0.018 * k
            + 0.021 * sin(4 * i)
            - 0.098 * (k == 0)
        )
        return 0.946 + 0.032 * k if 33 <= i <= 39 else base

    def shell(top):
        def edge(s=0, h=0):
            return [pos(i, gap(i) + (0.081 if top else 0) + h, s) for i in range(n)]

        lip = edge()
        rings = [lip]
        for z in (
            [1.275, 1.399, 1.512, 1.596, 1.651, 1.674]
            if top
            else [0.803, 0.647, 0.513, 0.397, 0.329, 0.266, 0.212]
        ):
            rings.append([pos(i, z) for i in range(n)])
        if not top:
            rings.reverse()
        skin(rings, c, cap=False)
        if top:
            mesh(rings[-1], [tuple(range(n))], c)
        inner = edge(-0.02, 0.036 if top else -0.037)
        skin([inner, lip] if top else [lip, inner], whisper, cap=False)
        tube(lip, 0.012, whisper, n=6, loop=True)
        skin(
            (
                [edge(-0.052, 0.087 if top else -0.096), inner]
                if top
                else [inner, edge(-0.027, -0.096)]
            ),
            gloom,
            cap=False,
        )
        for j in range(15):
            z = 1.413 + 0.087 * sin(j * 16.7) if top else 0.68 + 0.094 * sin(j * 2.4)
            a = j * T / 15
            with at(pos(j * n / 15, z, -0.005), rot=(0, -0.66 if top else 0.211, a)):
                ell(
                    O,
                    (0.024, 0.043 + 0.018 * (j % 2), 0.057 + 0.032 * (j % 3)),
                    mix(c, "f68cef", 0.391 + 0.089 * (j % 4)),
                    n=11,
                )

    shell(False)
    # A pair of sleepy eyes in the crack. The lifted cap travels vertically.
    with part("Cap", (0, 0, 1.21)):
        ell((0, -0.061, 0.995), (0.427, 0.417, 0.312), "81c5a1", n=28, m=14)
        for s in sides:
            ell((s * 0.149, -0.447, 1.108), (0.081, 0.058, 0.112), gloom, n=14)
            ell((s * 0.134, -0.504, 1.15), 0.026, white, n=10)
            ell((s * 0.231, -0.419, 1.019), (0.054, 0.043, 0.026), pink, n=10)
            taper_curve(
                [
                    (s * 0.157, 0.019, 1.185),
                    (s * 0.233, 0.016, 1.291),
                    (s * 0.282, -0.012, 1.294),
                ],
                [0.044, 0.029, 0.018],
                "61ae9a",
            )
            ell((s * 0.282, -0.012, 1.294), 0.052, gold, n=12)
        ell((0, -0.469, 1.034), (0.069, 0.074, 0.038), gold, n=12)
        for s in sides:
            # A pair of bracing forelegs lifts the shell with the head.
            taper_curve(
                [
                    (s * 0.271, -0.069, 1.009),
                    (s * 0.349, -0.173, 1.049),
                    (s * 0.391, -0.168, 1.223),
                    (s * 0.433, -0.166, 1.327),
                ],
                [0.072, 0.079, 0.064, 0.068],
                "69b090",
                n=12,
                steps=5,
            )
            for k in [-1, 0, 1]:
                ell(
                    (s * 0.452, -0.16 + k * 0.046, 1.339 + 0.021 * k),
                    (0.055, 0.037, 0.067),
                    "81c5a1",
                    n=10,
                )
        with at((0, 0, 0.226)):
            shell(True)
    motion("Cap", "y", [0, 0.22], "slide")
    note(clearance=["Cap"])
    edit(
        "Matched an irregular glowing fracture across both halves of a tapered spotted egg. Added a shy hatchling and shaped a six-fingered incubator beneath the shell. Its little forelegs lift the cap as the head peeks out"
    )


def cast_lantern():
    # Octagonal copper coach light with a wind cowl and spring wire guards.
    c = "M3b4652"
    turned(
        O,
        [
            (0.344, 0),
            (0.416, 0.025),
            (0.432, 0.086),
            (0.371, 0.156),
            (0.361, 0.215),
            (0.338, 0.236),
        ],
        c,
        n=8,
    )
    for z, r in [(0.131, 0.401), (0.206, 0.361), (1.041, 0.391), (1.129, 0.428)]:
        ring((0, 0, z), r, 0.014, oldgold, n=8, k=6)
    with at(rot=(0, 0, P / 8)):
        turned(
            O,
            [(0.32, 0.214), (0.379, 0.961), (0.366, 1.056)],
            "T96ceb4",
            n=8,
            cap=False,
        )
        for i in range(8):
            with at(rot=(0, 0, i * P / 4)):
                taper_curve(
                    [
                        (0.313, 0, 0.194),
                        (0.354, 0, 0.294),
                        (0.414, 0, 0.892),
                        (0.384, 0, 1.067),
                    ],
                    [0.031, 0.017, 0.016, 0.03],
                    c,
                    n=7,
                )
                cyl((0.39, 0, 1.019), 0.032, 0.087, oldgold, n=8)
                ell((0.344, 0, 0.263), 0.034, oldgold, n=8)
                for s in sides:
                    tube(
                        [
                            (0.392, 0, 0.901),
                            (0.389, s * 0.058, 0.97),
                            (0.357, s * 0.131, 1.02),
                        ],
                        0.011,
                        oldgold,
                        n=5,
                    )
                with at(rot=(0, 0, P / 8)):
                    star((0.415, 0, 0.903), 0.048, brass, 0.017, points=4, axis=X)
    ring((0, 0, 0.906), 0.412, 0.01, oldgold, n=32, k=5)
    turned(
        O,
        [
            (0.371, 1.027),
            (0.451, 1.083),
            (0.454, 1.113),
            (0.304, 1.184),
            (0.225, 1.241),
            (0.216, 1.305),
        ],
        c,
        n=8,
    )
    for j in range(8):
        with at(rot=(0, 0, j * P / 4)):
            tube(
                [(0.452, 0, 1.113), (0.302, 0, 1.189), (0.221, 0, 1.268)],
                0.012,
                oldgold,
                n=5,
            )
    turned(
        O,
        [
            (0.198, 1.289),
            (0.18, 1.314),
            (0.163, 1.407),
            (0.219, 1.444),
            (0.217, 1.467),
            (0.071, 1.497),
            (0.046, 1.544),
        ],
        oldgold,
        n=16,
    )
    for i in range(12):
        with at(rot=(0, 0, i * T / 12)):
            box((0.174, 0, 1.361), (0.011, 0.036, 0.072), iron, 0.005)
    ell((0, 0, 1.551), 0.055, brass, n=12)
    for s in sides:
        box((s * 0.432, 0, 1.102), (0.1, 0.071, 0.093), c, 0.018)
        cyl((s * 0.487, 0, 1.114), 0.034, 0.048, oldgold, X)
    with part("Bail", (0, 0, 1.114)):
        tube(
            [
                (-0.543, 0, 1.114),
                (-0.58, 0, 1.263),
                (-0.552, 0, 1.481),
                (-0.429, 0, 1.697),
                (-0.233, 0, 1.804),
                (0.233, 0, 1.804),
                (0.429, 0, 1.697),
                (0.552, 0, 1.481),
                (0.58, 0, 1.263),
                (0.543, 0, 1.114),
            ],
            0.023,
            c,
        )
        for s in sides:
            disk((s * 0.539, 0, 1.114), 0.054, 0.052, brass, X)
            bolt((s * 0.568, 0, 1.114), 0.031, X, iron)
        cyl((0, 0, 1.804), 0.037, 0.397, rosewood, X)
        socket("Handle", (0, 0, 1.804))
    motion("Bail", "x", [-95, 95])
    with part("Wisp", (0, 0, 0.633)):
        apparition((0, 0, 0.633), 0.258, whisper, 0.128)
    motion("Wisp", "y", [-0.109, 0.123], "slide")
    note(clearance=["Wisp", "Bail"])
    edit(
        "Set a billowing spirit in a vented coach lantern. Flared each glass pane outward to the eaves, worked brass tracery into the guards and fitted a swinging wire handle with its own carry marker"
    )


def grimoire():
    leather = "784362"
    ink0 = "573241"
    paper = "f8dfb1"

    # Two sewn signatures curve inward. An illustrated recipe for raising a cake.
    def z0(x, y):
        return (
            0.283
            + 0.134 * sin(P * (abs(x) / 0.962) ** 0.734)
            + 0.027 * (y + 0.08) * sin(5 * x)
        )

    def drawline(points, c=ink0, t=0.005):
        tube([(x, y, z0(x, y) + 0.007) for x, y in points], t, c, n=6)

    def rosette(x, y, r, c):
        for i in range(7):
            a = i * T / 7
            ell(
                (x + 0.72 * r * cos(a), y + 0.72 * r * sin(a), z0(x, y) + 0.017),
                (r * 0.43, r * 0.22, 0.012),
                c,
                rot=(0, 0, a),
                n=8,
            )
        ell((x, y, z0(x, y) + 0.019), 0.016, gold, n=8)

    with at((0, 0, 0.18)):
        cyl(O, 0.162, 1.208, leather, Y, n=28)
        for d in [-0.581, -0.257, 0.276, 0.581]:
            ring((0, d, 0), 0.164, 0.013, oldgold, Y, n=24, k=5)
    for s in sides:
        box((s * 0.493, 0, 0.068), (0.996, 1.321, 0.106), leather, 0.042, k=2)
        for t in sides:
            with at((s * 0.886, t * 0.55, 0.065), scale=(s, t, 1)):
                poly(
                    [
                        (-0.137, 0.111),
                        (0.109, 0.111),
                        (0.109, -0.127),
                        (0.037, -0.124),
                        (-0.021, -0.014),
                        (-0.132, 0.036),
                    ],
                    0,
                    0.13,
                    oldgold,
                )
        for j in range(6):
            with at(
                (s * 0.485, 0.009 * cos(j), 0.129 + j * 0.0261),
                rot=(0, 0, 0.009 * sin(j)),
            ):
                box(
                    O,
                    (0.921 + 0.019 * cos(j), 1.217 + 0.021 * sin(j * 2), 0.028),
                    tone(paper, 0.945 - 0.06 * (j % 2)),
                    0.009,
                )
        gx = [s * (0.045 + 0.89 * i / 22) for i in range(23)]
        rows = [[(x, y, z0(x, y)) for x in gx] for y in row(5, 0.304)]
        surface(rows, paper, reverse=(s < 0), back="ecd1a2", thickness=0.012)
        for col in [-1, 0]:
            x = gx[col]
            surface(
                [
                    [(x, y, 0.267) for y in row(5, 0.304)],
                    [(x, y, z0(x, y)) for y in row(5, 0.304)],
                ],
                "e4c797",
                reverse=(s > 0) == (col == 0),
            )
        for t in sides:
            surface(
                [
                    [(x, t * 0.606, 0.269) for x in gx],
                    [(x, t * 0.606, z0(x, t * 0.606)) for x in gx],
                ],
                "ddbb88",
                reverse=s * t > 0,
            )
            for h in [0.24, 0.47, 0.753]:
                tube(
                    [
                        (x, t * 0.609, 0.269 + h * (z0(x, t * 0.606) - 0.269))
                        for x in gx
                    ],
                    0.004,
                    paper,
                    n=5,
                )
            drawline([(x, t * 0.523) for x in gx[1:-1]], wine)
        for x in (gx[1], gx[-2]):
            drawline([(x, -0.523), (x, 0.523)], wine)
        for t in sides:
            for x in [0.144, 0.839]:
                rosette(x * s, 0.459 * t, 0.036, "bf5a53")

    # Wax moon and comet, with hand-plotted star paths across the left page.
    def orbit(x0, y0, r, c, span=1, phi=0):
        drawline(
            [
                (
                    x0 + r * cos(i * T * span / 36 + phi),
                    y0 + r * sin(i * T * span / 36 + phi),
                )
                for i in range(37)
            ],
            c,
            0.006,
        )

    orbit(-0.49, 0.095, 0.284, midnight)
    orbit(-0.49, 0.095, 0.259, brass)
    orbit(-0.506, 0.103, 0.167, midnight, 0.714, 0.935)
    path = bez([(-0.41, -0.034), (-0.698, -0.021), (-0.596, 0.264), (-0.41, 0.235)], 18)
    drawline(path, midnight, 0.008)
    for j, (x, y) in enumerate(
        [
            (-0.455, 0.076),
            (-0.301, 0.233),
            (-0.345, -0.04),
            (-0.604, 0.293),
            (-0.711, 0.029),
        ]
    ):
        star(
            (x, y, z0(x, y) + 0.012), 0.052 if not j else 0.033, brass, 0.029, 4, axis=Z
        )
    # Cake cross-section in confectioner's red.
    for i, (l, y) in enumerate([(0.234, -0.053), (0.154, 0.047), (0.084, 0.147)]):
        drawline(
            [(0.49 - l + 2 * l * u / 16, y) for u in range(17)]
            + [(0.49 + l, y + 0.1)]
            + [(0.49 + l - 2 * l * u / 16, y + 0.1) for u in range(1, 17)]
            + [(0.49 - l, y)],
            wine,
            0.008,
        )
        for side in sides:
            rosette(0.49 + side * l, y + 0.08, 0.033, "cd5b6d")
    for j in range(5):
        t = j * P / 4
        drawline(
            [
                (0.49 + q * cos(t), 0.266 + 0.674 * q * sin(t))
                for q in [0.048, 0.08, 0.119]
            ],
            oldgold,
            0.007,
        )
    for s in sides:
        for j in range(3):
            for k in range(4 - j % 2):
                x = s * (0.194 + k * 0.155)
                y = -0.276 - j * 0.056
                drawline(
                    [
                        (
                            x + s * i * 0.018,
                            y + 0.009 * sin(i * 4 + k + j) + 0.011 * (i % 3),
                        )
                        for i in range(7)
                    ],
                    ink0,
                    0.0037,
                )
    strip(
        [
            (0, 0.612, 0.302),
            (0, 0.459, 0.33),
            (0, -0.422, 0.341),
            (0.008, -0.608, 0.327),
            (0.013, -0.682, 0.276),
            (0.064, -0.692, 0.146),
            (0.085, -0.739, 0.071),
        ],
        0.102,
        0.02,
        "Fbb2e47",
    )
    ell((0.084, -0.744, 0.07), (0.066, 0.018, 0.063), oldgold, n=13)
    edit(
        "Bound a curling double spread in plum leather with built-up signatures and a red marker. Drew a crescent chart opposite a three-tier cake recipe, placing every line along the page curvature"
    )


def shard():
    # Large faces have a deliberate two-colour split and alternating facet tilt.
    turned(
        O,
        [
            (0.448, 0),
            (0.578, 0.058),
            (0.584, 0.14),
            (0.496, 0.184),
            (0.425, 0.212),
            (0.422, 0.256),
            (0.306, 0.321),
        ],
        gloom,
        n=10,
    )
    for r, h, c in [
        (0.577, 0.096, oldgold),
        (0.452, 0.206, flare),
        (0.311, 0.314, brass),
    ]:
        ring((0, 0, h), r, 0.014, c, n=10, k=5)
    for i in range(5):
        with at(rot=(0, 0, i * T / 5 + P * 0.5)):
            taper_curve(
                [
                    (0.439, 0, 0.146),
                    (0.536, 0, 0.265),
                    (0.48, 0, 0.459),
                    (0.361, 0, 0.521),
                ],
                [0.095, 0.062, 0.036, 0.016],
                oldgold,
                n=9,
                steps=4,
            )
            ell((0.347, 0, 0.528), 0.043, flare, n=10)

    def crystal(p, r, col, rot):
        with at(p, rot=rot, scale=r):
            bands = [
                (-1, 0.058, 0.11, -0.111),
                (-0.428, 0.809, 0, 0.012),
                (0.39, 0.64, 0.108, 0.038),
                (1, 0.038, 0.138, 0.19),
            ]
            rows = []
            for z, w, phase, dx in bands:
                rows.append(
                    [
                        (
                            w * cos(a + phase) + dx,
                            w * sin(a + phase),
                            z + 0.086 * w * sin(4 * a),
                        )
                        for a in [k * T / 7 for k in range(7)]
                    ]
                )
            for j in range(3):
                for k in range(7):
                    p = rows[j]
                    q = rows[j + 1]
                    u = (k + 1) % 7
                    tint = mix(col, "b9fff1", 0.121 * j + 0.16 * (k % 3))
                    facet([p[k], p[u], q[u], q[k]], [(0, 1, 2)], tint)
                    facet(
                        [p[k], p[u], q[u], q[k]],
                        [(2, 3, 0)],
                        tone(tint, 0.73 + 0.079 * (k % 4)),
                    )
            for k in [0, 3]:
                mesh(rows[k], [tuple(range(6, -1, -1) if k == 0 else range(7))], col)

    with part("Shard", (0, 0, 1.164)):
        crystal((0, 0, 1.164), (0.468, 0.438, 0.642), "J167690", (0, 0, 0.211))
        ring((0, 0, 1.164), 0.671, 0.013, brass, (1, 0, 1.4), n=35, k=6)
        for i in range(5):
            a = i * T / 5 + 0.128
            crystal(
                (0.649 * cos(a), 0.649 * sin(a), 1.179 + 0.191 * sin(a * 2)),
                (0.104, 0.118, 0.169),
                "J994eb6",
                (0.24, 0.261, a),
            )
        for i in range(6):
            x, y = cos(i * T / 6), sin(i * T / 6)
            star(
                (0.544 * x, 0.544 * y, 1.557 + 0.115 * y),
                0.053,
                lantern,
                0.023,
                4,
                axis=(x, y, 0),
            )
    motion("Shard", "y")
    note(clearance=["Shard"])
    edit(
        "Cut a leaning seven-sided turquoise prism, changing the colour and rake of every face. Revolved its five violet companions and an inclined orbit above a five-claw bronze setting"
    )


def mimic():
    jaws = board("87412f")
    gum = "J873448"
    yellow = "Jffad31"
    tar = "M373343"

    def teeth(z, upper):
        for j in range(10 if upper else 9):
            x = (j - (4.5 if upper else 4)) * 0.119
            if not upper and abs(x) < 0.142:
                continue
            fang = abs(x) > 0.455 if upper else abs(x) > 0.399
            h = 0.207 if fang else 0.091 + 0.053 * (0.5 + 0.5 * sin(11 * j))
            with at((x, -0.398, z), scale=(1, 1, -1 if upper else 1)):
                taper_curve(
                    [
                        (0, 0, 0),
                        (0.006, -0.021, 0.33 * h),
                        (0.008, -0.017, 0.65 * h),
                        (0.017 * sin(j), 0.024, h),
                    ],
                    [0.063 if fang else 0.052, 0.05, 0.034, 0.004],
                    ivory,
                    n=10,
                    steps=3,
                )

    for s in sides:
        for t in sides:
            with at((s * 0.486, t * 0.294, 0)):
                ell((0, 0, 0.092), (0.153, 0.143, 0.092), tar, n=14, q=0.731)
                if t < 0:
                    for j in [-1, 0, 1]:
                        ell(
                            (j * 0.071, -0.122, 0.049),
                            (0.039, 0.089, 0.039),
                            oldgold,
                            n=11,
                        )
    plinth((0, 0, 0.178), 1.311, 0.916, 0.132, ebony)
    for i in range(3):
        box((0, 0, 0.271 + i * 0.093), (1.26, 0.882, 0.094), jaws, 0.011)
    for s in sides:
        box((s * 0.489, 0, 0.328), (0.106, 0.919, 0.346), tar, 0.014)
        for t in sides:
            bolt((s * 0.489, 0.465 * t, 0.269), 0.032, Y, brass)
            box((s * 0.625, t * 0.376, 0.339), (0.049, 0.145, 0.337), tar, 0.011)
        ring((s * 0.652, 0.012, 0.297), 0.117, 0.019, oldgold, X, n=16, k=6)
        bolt((s * 0.662, 0.012, 0.407), 0.042, X, brass)
        cyl((s * 0.473, 0.48, 0.511), 0.04, 0.135, oldgold, X)
        box((s * 0.473, 0.439, 0.445), (0.071, 0.121, 0.134), tar, 0.017)
    press(
        O,
        [
            (0.469, 1.258, 0.883, 0.109),
            (0.525, 1.302, 0.921, 0.092),
            (0.58, 1.171, 0.798, 0.102),
        ],
        gum,
        n=5,
    )
    ell((0, 0, 0.533), (0.544, 0.371, 0.079), gloom, n=24, q=0.715)
    teeth(0.543, False)
    # A curled tongue, parted at its tip, fitted to the lower jaw.
    path = [
        (0, -0.103, 0.584),
        (-0.039, -0.304, 0.659),
        (0.027, -0.478, 0.634),
        (0.072, -0.564, 0.517),
        (0.072, -0.607, 0.351),
        (0.214, -0.653, 0.245),
        (0.319, -0.726, 0.305),
    ]
    path = bez(path, 22)
    with at(scale=(1, 0.6, 1)):
        taper_curve(
            [(p.x, p.y / 0.6, p.z) for p in path],
            [0.116 - 0.057 * i / 22 for i in range(23)],
            "Jd85276",
            n=12,
            steps=2,
        )
    tube([(p.x, p.y - 0.053, p.z) for p in path[9:-3]], 0.008, wine, n=6)
    for s in sides:
        taper_curve(
            [
                (0.289, -0.712, 0.29),
                (0.331 + s * 0.017, -0.744, 0.333),
                (0.352 + s * 0.057, -0.781, 0.391),
            ],
            [0.057, 0.042, 0.008],
            "Je6617b",
            n=9,
        )
    hinge = (0, 0.483, 0.601)
    with part("Jaws", hinge), at(hinge, rot=(-0.553, 0, 0)), at((0, -0.483, 0)):
        press(
            O,
            [
                (0.002, 1.26, 0.927, 0.128),
                (0.067, 1.329, 0.947, 0.094),
                (0.118, 1.259, 0.906, 0.082),
            ],
            gum,
        )
        ell((0, 0, 0.026), (0.603, 0.392, 0.091), gloom, n=18, q=0.771)
        teeth(0.041, True)
        press(
            O,
            [
                (0.074, 1.283, 0.916, 0.072),
                (0.278, 1.304, 0.899, 0.114),
                (0.387, 1.245, 0.738, 0.155),
                (0.443, 1.158, 0.571, 0.159),
                (0.479, 0.933, 0.367, 0.156),
            ],
            jaws,
        )
        for s in sides:
            x = s * 0.506
            strip(
                [
                    (x, -0.468, 0.064),
                    (x, -0.457, 0.284),
                    (x, -0.377, 0.393),
                    (x, -0.258, 0.456),
                    (x, 0, 0.488),
                    (x, 0.23, 0.464),
                    (x, 0.378, 0.403),
                    (x, 0.466, 0.273),
                    (x, 0.459, 0.054),
                ],
                0.092,
                0.041,
                tar,
            )
            for y in [-0.459, 0.459]:
                bolt((x, y, 0.211), 0.028, Y, oldgold)
            cyl((x, 0.483, 0), 0.048, 0.116, tar, X)
            # Heavy overhanging brows and vertical pupils.
            with at((s * 0.238, -0.441, 0.261), rot=(0, -s * 0.204, 0)):
                ell(O, (0.165, 0.051, 0.134), tar, n=16)
                ell((0, -0.047, 0), (0.132, 0.04, 0.094), yellow, n=16)
                ell((0, -0.083, 0), (0.029, 0.014, 0.081), eye, n=12)
                ell((-0.037, -0.085, 0.041), (0.026, 0.009, 0.018), white, n=9)
                beam(
                    (-s * 0.134, -0.045, 0.026),
                    (s * 0.127, -0.05, 0.134),
                    (0.072, 0.062),
                    ebony,
                    0.013,
                )
        flat_panel((0, -0.477, 0.19), 0.117, 0.177, 0.04, 0.031, oldgold)
        disk((0, -0.5, 0.205), 0.028, 0.009, ink)
        box((0, -0.501, 0.179), (0.022, 0.007, 0.059), ink)
    motion("Jaws", "x", [-42, 9])
    note(clearance=["Jaws"], presentation_yaw=180)
    edit(
        "Rebuilt the mimic around a curved split tongue, uneven teeth, brass claws and a pair of slit eyes that travel with the upper jaw. Routed its dark straps over the curved lid"
    )


def thunder():
    glass0 = "T88b6d5"
    turned(
        O,
        [(0.393, 0), (0.483, 0.026), (0.498, 0.129), (0.483, 0.171), (0.442, 0.182)],
        oldgold,
        n=28,
    )
    turned(
        O,
        [
            (0.426, 0.164),
            (0.507, 0.238),
            (0.521, 0.398),
            (0.522, 0.931),
            (0.495, 1.129),
            (0.416, 1.25),
            (0.231, 1.341),
            (0.21, 1.453),
            (0.241, 1.465),
            (0.245, 1.523),
            (0.168, 1.526),
        ],
        glass0,
        n=33,
        cap=False,
    )
    cyl((0, 0, 1.548), 0.189, 0.149, board("b0784b"), n=20, r2=0.212)
    cyl((0, 0, 1.63), 0.223, 0.063, rosewood, n=22)
    for z, r, c in [
        (0.088, 0.504, midnight),
        (0.164, 0.466, brass),
        (1.413, 0.219, walnut),
        (1.438, 0.223, walnut),
        (1.491, 0.243, brass),
        (1.633, 0.227, oldgold),
    ]:
        ring((0, 0, z), r, 0.017, c, n=26, k=6)
    ring((0, 0, 1.722), 0.088, 0.018, oldgold, F, n=17)
    for i in range(8):
        with at(rot=(0, 0, T * i / 8)):
            star((0.504, 0, 0.09), 0.046, brass, 0.043, points=4, axis=X)
    # One bank of cumulonimbus, cloud-to-sea fork and a rolling wave at the bottom.
    for i, (x, y, z, w) in enumerate(
        [
            (-0.244, 0, 0.928, 0.184),
            (-0.107, 0.141, 0.977, 0.213),
            (0.047, 0, 1.048, 0.226),
            (0.239, 0.021, 0.945, 0.185),
            (0.181, -0.176, 0.899, 0.174),
            (-0.109, -0.168, 0.943, 0.178),
            (-0.019, 0.002, 0.839, 0.193),
        ]
    ):

        def storm(a, r, h, j):
            return mix(
                "313650",
                "a7b5c9",
                max(0, min(0.92, 0.335 + h * 0.411 + 0.06 * sin(a * 3))),
            )

        turned(
            (x, y, z),
            [
                (w * cos(a), w * sin(a))
                for a in [-1.47, -1.082, -0.627, 0, 0.47, 0.941, 1.47]
            ],
            slate,
            14,
            shade=lambda a, r, h, j: storm(a, r, h / w, j),
        )
    poly(
        [
            (-0.003, 0.883),
            (0.159, 0.871),
            (0.016, 0.609),
            (0.132, 0.621),
            (-0.127, 0.227),
            (-0.059, 0.52),
            (-0.19, 0.493),
        ],
        0.143,
        0.077,
        lantern,
        F,
    )
    poly(
        [
            (0.048, 0.679),
            (0.229, 0.668),
            (0.206, 0.611),
            (0.307, 0.597),
            (0.101, 0.508),
            (0.149, 0.606),
            (0.018, 0.59),
        ],
        0.137,
        0.044,
        lantern,
        F,
    )
    for i in range(18):
        a = i * 2.399
        with at((0.339 * cos(a), 0.339 * sin(a), 0.356 + 0.408 * ((i * 7) % 18) / 18)):
            turned(
                O,
                [(0.011, -0.03), (0.027, -0.01), (0.021, 0.016), (0.002, 0.059)],
                "D6ab6e7",
                n=8,
                rot=(0, 0.26, 0),
            )
    cyl((0, 0, 0.208), 0.435, 0.08, teal, n=24)
    for j in range(3):
        path = []
        for k in range(41):
            a = T * k / 41
            w = 0.171 + j * 0.118
            path.append((w * cos(a), w * sin(a), 0.24 + 0.027 * sin(6 * a + j)))
        tube(path, 0.029, ["Jb4e8df", "J4cabc0", "J386d9e"][j], n=6, loop=True)
    edit(
        "Captured a graded storm cloud, eighteen suspended raindrops and a forked bolt in a stoppered glass bottle over three wave crests. Added a hanging eye and an inset star band around the foot"
    )


def omen():
    bronze = "M8c5b44"
    for s in sides:
        box((s * 0.526, 0, 0.065), (0.179, 0.574, 0.13), ebony, 0.032)
        taper_curve(
            [
                (s * 0.504, 0, 0.089),
                (s * 0.522, 0, 0.481),
                (s * 0.594, 0, 0.794),
                (s * 0.632, 0, 1.099),
            ],
            [0.082, 0.052, 0.044, 0.052],
            bronze,
        )
        cyl((s * 0.572, 0, 1.099), 0.041, 0.128, oldgold, X)
        bolt((s * 0.672, 0, 1.099), 0.054, X, brass)
        beam((s * 0.536, 0, 0.261), (s * 0.236, 0, 0.121), (0.052, 0.041), ebony, 0.009)
    box((0, 0, 0.111), (1.15, 0.166, 0.105), ebony, 0.021)
    with part("Mirror", (0, 0, 1.099)), at((0, 0, 1.099)):

        def ovalring(w, h, t, y, c):
            tube([(w * x, y, h * z) for x, z in circle(42)], t, c, loop=True)

        ovalring(0.453, 0.741, 0.053, 0, bronze)
        ovalring(0.424, 0.726, 0.021, -0.058, oldgold)
        ovalring(0.398, 0.695, 0.012, -0.066, flare)
        poly(oval(0, 0, 0.443, 0.731, n=44), -0.022, 0.079, ebony, F)
        # Inlaid ripples close around one veined, lidless eye.
        ell((0, -0.024, 0), (0.422, 0.046, 0.711), "J382852", n=29, m=22)
        for j in range(3):
            r = 0.256 + j * 0.043
            path = []
            for k in range(48):
                a = T * k / 48
                path.append(
                    (
                        r * cos(a),
                        -0.068 - 0.004 * sin(4 * a),
                        r * (1.716 + 0.048 * sin(a * 7 + j)) * sin(a),
                    )
                )
            tube(path, 0.008, ["J794b82", "J9b72a9", "J714680"][j], n=6, loop=True)
        eyeoutline = [
            (-0.302, 0),
            (-0.181, 0.114),
            (-0.059, 0.171),
            (0.053, 0.171),
            (0.204, 0.109),
            (0.302, 0),
            (0.193, -0.097),
            (0.086, -0.141),
            (-0.082, -0.143),
            (-0.186, -0.09),
        ]
        poly(eyeoutline, 0.083, 0.036, ivory, F)
        tube([(x, -0.102, z) for x, z in eyeoutline], 0.013, gilt, n=7, loop=True)
        disk((0, -0.107, 0.009), 0.153, 0.043, "Jdb7249", n=22)
        ring((0, -0.119, 0.009), 0.12, 0.011, lantern, F)
        ell((0, -0.139, 0.009), (0.038, 0.016, 0.133), eye, n=13)
        ell((-0.043, -0.138, 0.072), (0.029, 0.016, 0.026), white, n=9)
        for s in sides:
            taper_curve(
                [
                    (s * 0.234, 0, 0.614),
                    (s * 0.429, 0.027, 0.701),
                    (s * 0.513, 0.021, 0.858),
                    (s * 0.404, -0.018, 0.969),
                    (s * 0.343, -0.03, 0.872),
                ],
                [0.078, 0.066, 0.041, 0.021, 0.002],
                oldgold,
            )
            taper_curve(
                [
                    (s * 0.221, 0, -0.647),
                    (s * 0.303, -0.043, -0.473),
                    (s * 0.282, -0.081, -0.362),
                    (s * 0.201, -0.136, -0.306),
                ],
                [0.046, 0.032, 0.024, 0.003],
                bronze,
            )
            for k in [0.268, 0.493]:
                star((0, -0.079, s * k), 0.056, gilt, 0.034, points=4)
        disk((0, 0.066, 0), 0.167, 0.049, oldgold)
        star((0, 0.091, 0), 0.134, ebony, 0.013, 8, 0.47, Y)
    motion("Mirror", "x", [-24, 24])
    note(clearance=["Mirror"])
    edit(
        "Hung a double-beaded oval on two curved bronze standards. Cut a single amber eye into a field of plum ripples, curled the crests towards it and set the mirror on side trunnions"
    )


def brew():
    hot = "Aabe95c"
    pot = "M353244"
    turned(
        O,
        [(0.524, 0), (0.613, 0.029), (0.62, 0.083), (0.564, 0.137), (0.318, 0.164)],
        ebony,
        n=12,
    )
    ring((0, 0, 0.127), 0.581, 0.012, brass, n=12, k=6)
    for j in range(12):
        with at(rot=(0, 0, T * j / 12)):
            star((0, 0.469, 0.139), 0.047, flare, 0.015, 4, axis=Z)
    for j in range(3):
        path = []
        for k in range(31):
            a = j * T / 3 + k * 0.267
            r = 0.411 - 0.0084 * k
            path.append((r * cos(a), r * sin(a), 0.151 + 0.0081 * k))
        tube(path, [0.024 - 0.0006 * i for i in range(31)], flare, n=7)
    with part("Cauldron", (0, 0, 1.03)):
        # Three cloven feet over a whirlpool, and a mixing spoon inside the rim.
        turned(
            O,
            [
                (0.124, 0.529),
                (0.301, 0.543),
                (0.439, 0.611),
                (0.564, 0.761),
                (0.624, 0.928),
                (0.628, 1.06),
                (0.561, 1.243),
                (0.491, 1.312),
                (0.483, 1.409),
                (0.423, 1.407),
                (0.414, 1.289),
            ],
            pot,
            n=32,
        )
        for z, r, t, c in [
            (1.403, 0.471, 0.044, gun),
            (1.31, 0.491, 0.014, brass),
            (1.281, 0.532, 0.013, brass),
            (0.597, 0.417, 0.017, oldgold),
        ]:
            ring((0, 0, z), r, t, c, n=32)
        for j in range(3):
            with at(rot=(0, 0, T * j / 3 + P / 2)):
                taper_curve(
                    [
                        (0.379, 0, 0.646),
                        (0.424, 0, 0.584),
                        (0.451, 0, 0.497),
                        (0.487, 0, 0.478),
                    ],
                    [0.093, 0.079, 0.062, 0.044],
                    copper,
                    n=9,
                    steps=3,
                )
                for s in sides:
                    ell((0.469, s * 0.037, 0.467), (0.069, 0.034, 0.047), oldgold, n=11)
        for s in sides:
            with at((s * 0.607, 0, 1.137)):
                ring((s * 0.081, 0, 0.038), 0.118, 0.024, copper, F, n=16, k=6)
                disk(O, 0.071, 0.109, oldgold, X)
                for k in sides:
                    stick(
                        (-0.056 * s, -0.078 * k, 0.027),
                        (0.079 * s, -0.064 * k, 0.143),
                        0.019,
                        brass,
                        n=7,
                    )
        # Enamel moon crest on the casting.
        disk((0, -0.616, 1.029), 0.142, 0.043, oldgold, n=22)
        disk((0, -0.641, 1.029), 0.117, 0.012, pot, n=22)
        disk((-0.009, -0.652, 1.029), 0.083, 0.013, lantern, n=22)
        disk((0.022, -0.66, 1.056), 0.073, 0.012, pot, n=22)
        turned(
            O,
            [
                (0.419, 1.31),
                (0.441, 1.348),
                (0.432, 1.366),
                (0.28, 1.377),
                (0.106, 1.369),
            ],
            hot,
            n=28,
        )
        for j in range(26):
            a = j * 2.401
            w = 0.362 * sqrt(j / 26)
            ell(
                (w * cos(a), w * sin(a), 1.373),
                0.032 + 0.023 * sin(j) ** 2,
                "Jd8f373",
                n=9,
            )
        p = V((0.277, 0.047, 1.385))
        stick(
            p - V((0.003, 0.003, 0.05)),
            (0.495, 0.135, 2.066),
            0.028,
            walnut,
            0.042,
            n=12,
        )
        ell((0.498, 0.135, 2.066), (0.062, 0.056, 0.094), rosewood, rot=(0, 0.243, 0))
        for j in range(9):
            a = j * 2.399
            p = (0.21 * cos(a) - 0.068, 0.213 * sin(a), 1.494 + 0.059 * j)
            r = 0.027 + 0.048 * cos(j * 0.778) ** 2
            ell(p, r, hot, n=10)
            ell(V(p) + V((-0.29, -0.832, 0.336)) * r, 0.217 * r, white, n=7)
    motion("Cauldron", "y", [-0.086, 0.174], "slide")
    note(clearance=["Cauldron"])
    edit(
        "Cast a hollow-bellied pot with crescent badge, stirrer, loop handles and three copper feet. Kept its foam and loose bubbles with the floating body while a three-strand vortex stays on the pedestal"
    )


def escapement(p, r, n, c):
    with at(p, (P / 2, 0, 0)):
        pts = []
        for i in range(n):
            for a, h in [
                (-0.5, 0.911),
                (-0.306, 0.911),
                (-0.193, 1),
                (0.197, 1),
                (0.311, 0.911),
            ]:
                t = (i + a) * T / n
                pts.append((h * r * cos(t), h * r * sin(t)))
        cutout(
            pts,
            [oval(x * r * 0.536, y * r * 0.536, r * 0.202, n=12) for x, y in circle(6)],
            0.043,
            c,
        )
        ring(O, r * 0.791, 0.019, brass, n=24, k=5)
        cyl(O, r * 0.23, 0.082, iron, n=14)


def timepiece():
    night = "214452"
    linen = "fff0cf"
    for s in sides:
        for t in sides:
            box((s * 0.617, t * 0.344, 0.061), (0.201, 0.182, 0.122), ebony, 0.031)
    plinth((0, 0, 0.182), 1.571, 0.989, 0.202, rosewood)
    for s in sides:
        taper_curve(
            [
                (s * 0.639, 0, 0.272),
                (s * 0.631, 0, 0.507),
                (s * 0.543, 0, 0.914),
                (s * 0.555, 0, 1.177),
            ],
            [0.109, 0.102, 0.061, 0.088],
            oldgold,
        )
        with at((s * 0.511, -0.343, 0.284)):
            box(O, (0.229, 0.194, 0.132), night, 0.031)
            stick((0, 0, 0.043), (s * 0.08, -0.094, 0.392), 0.027, chrome)
            ell((s * 0.08, -0.094, 0.392), 0.059, cherry, n=12)
    flat_panel((0, -0.492, 0.176), 0.416, 0.154, 0.038, 0.027, gilt)
    flat_panel((0, -0.514, 0.176), 0.386, 0.117, 0.014, 0.023, ink)
    digits((0, -0.524, 0.18), "1887", 0.079, lantern)
    center = (0, 0, 1.171)
    with at(center):
        # Railway clock face on the near side, induction windings around its rim.
        disk(O, 0.618, 0.243, night, n=48)
        disk((0, -0.124, 0), 0.551, 0.044, linen, n=48)
        ring((0, -0.145, 0), 0.572, 0.035, brass, F, n=48, k=8)
        ring((0, -0.149, 0), 0.341, 0.009, oldgold, F, n=44, k=5)
        for j in range(60):
            a = j * T / 60
            with at(rot=(0, a, 0)):
                box(
                    (0, -0.145, 0.503),
                    (0.021 if j % 5 else 0.034, 0.018, 0.034 if j % 5 else 0.061),
                    night,
                    0.003,
                )
            if j % 5 == 0:
                digits(
                    (0.415 * sin(a), -0.15, 0.415 * cos(a)),
                    str(j // 5 or 12),
                    0.089,
                    midnight,
                )
                with at(rot=(0, a, 0)):
                    cyl((0, 0, 0.738), 0.046, 0.291, oldgold, n=14)
                    ell((0, 0, 0.862), 0.073, night, n=14)
                    ell((0, -0.049, 0.869), (0.041, 0.034, 0.044), whisper, n=12)
        for y in [-0.081, 0.083]:
            ring((0, y, 0), 0.746, 0.033, oldgold, F, n=48, k=6)
            ring((0, y, 0), 0.814, 0.013, whisper, F, n=48, k=5)
        coil = []
        for k in range(361):
            a = T * k / 361
            r = 0.752 + 0.046 * cos(a * 36)
            coil.append((r * cos(a), 0.101 * sin(a * 36), r * sin(a)))
        tube(coil, 0.011, copper, n=6, loop=True)
        for key, r, a, y, c in [
            ("Minutes", 0.455, 48, -0.214, cherry),
            ("Hours", 0.317, -56, -0.186, night),
        ]:
            with part(key, O), at(rot=(0, radians(a), 0)):
                poly(
                    [
                        (-0.019, -0.096),
                        (0.022, -0.096),
                        (0.029, r * 0.68),
                        (0.05, r * 0.681),
                        (0, r),
                        (-0.05, r * 0.681),
                        (-0.031, r * 0.68),
                    ],
                    -y,
                    0.017,
                    c,
                    F,
                )
                disk((0, y, 0), 0.047, 0.03 if key == "Minutes" else 0.023, c)
            motion(key, "z")
        disk((0, -0.242, 0), 0.051, 0.023, gilt)
        disk((0, -0.161, 0), 0.046, 0.026, oldgold)
        for x, r, j in [(-0.182, 0.27, 24), (0.238, 0.159, 14)]:
            escapement((x, 0.133, 0), r, j, brass if x < 0 else copper)
            bolt((x, 0.191, 0), 0.044, Y, brass)
        ring((0, 0.123, 0), 0.493, 0.015, brass, Y, n=38, k=6)
    note(clearance=["Minutes", "Hours"], drive_ratios={"Minutes": {"Hours": 1 / 12}})
    edit(
        "Set a railway clock with raised numerals into a thirty-six-turn time coil. Linked the minute and hour hands at twelve to one. Pierced two gears in the back and added a destination year between the brass levers"
    )
