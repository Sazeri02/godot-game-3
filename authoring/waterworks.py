"""Water, swimming characters and vessels. The aquarium travels face out."""

from forms import *
from fieldwork import skid, beech, chestnut, walnut, cloth
from plant import flange, handwheel, petrol
from icing import web

clear = "T99dafa"
shallow = "G31c7e3"
brine = "W159fc4"
seafoam = "98effa"
marigold = "ff8612"


def veil(p, points, c0, c1, turn=None, depth=0.04):
    """Fan a fluted, two-sided fin out from its base. Rays follow the scallops."""
    # Each spoke is given as a root and a contoured endpoint.
    with at(p, turn):
        rows = []
        for j in range(6):
            t = j / 5
            row0 = []
            for k, (a, b) in enumerate(points):
                q = V(a).lerp(V(b), t)
                q.y += t * (0.085 * sin(k * 1.76) + 0.08 * sin(t * P))
                q.z += 0.047 * sin(t * P + 0.971 * k)
                row0.append(q)
            rows.append(row0)
        # Return along the opposite surface. Keep separate normals at the edge.
        first = len(source.model.active.c)
        skin([r + [q + V((0, depth, 0)) for q in r[::-1]] for r in rows], gloss(c0))
        n = len(points) * 2
        for j in range(6):
            for k in range(n):
                source.model.active.c[first + n * j + k] = pigment(mix(c0, c1, j / 5))[
                    1
                ]
        for k in range(1, len(points), 2):
            tube(
                [q[k] + V((0, -0.009, 0)) for q in rows],
                [0.024, 0.023, 0.022, 0.018, 0.011, 0.003],
                c1,
                n=5,
            )


def fancytail(pos, r, heading, number=None, pose=0):
    """A round-bellied telescope goldfish facing +X, with an articulated caudal fin."""
    with at(pos, rot=(0.086 * cos(pose), -0.192 + 0.057 * sin(pose), heading), scale=r):
        colors = [
            ("cb440f", "ff9213", "ffe499"),
            ("dc4f0e", "ff9421", "fff4d0"),
            ("eb5c17", "fb8817", "ffe59b"),
        ][pose % 3]
        shade, main, bib = colors
        profile = [
            (0.163, -0.776),
            (0.241, -0.63),
            (0.396, -0.497),
            (0.553, -0.237),
            (0.631, 0.093),
            (0.611, 0.327),
            (0.506, 0.544),
            (0.321, 0.726),
            (0.161, 0.812),
        ]

        def paint(t, w, z, k):
            belly = sin(t)
            if belly < -0.43:
                return mix(main, bib, (-belly - 0.429) * 1.74)
            return mix(
                main,
                shade,
                min(0.78, max(0.025, 0.17 + 0.403 * belly + 0.12 * cos(t * 4 + k))),
            )

        turned(
            O,
            profile,
            gloss(main),
            20,
            lambda a, r, z, k: (
                r * cos(a) * 0.748,
                r * sin(a) + 0.073 * (1 - k / 6),
                z,
            ),
            paint,
            SIDE,
        )
        # Dorsal quills and a low orange fin.
        veil(
            (-0.106, 0, 0.431),
            [
                ((0.24 - 0.075 * i, -0.05, 0), p)
                for i, p in enumerate(
                    [
                        (0.294, -0.031, 0.087),
                        (0.164, 0.038, 0.316),
                        (0.039, 0.073, 0.379),
                        (-0.103, 0.065, 0.406),
                        (-0.325, 0.084, 0.37),
                        (-0.476, 0.058, 0.316),
                        (-0.589, 0.099, 0.222),
                        (-0.498, 0.039, -0.053),
                    ]
                )
            ],
            "f46b12",
            "ffbc38",
        )
        for s in sides:
            with at(scale=(1, s, 1)):
                # Gills, scales and the paired pectoral fins.
                curl(
                    [
                        (0.243, 0.362, 0.326),
                        (-0.009, 0.527, 0.07),
                        (0.15, 0.455, -0.251),
                        (0.253, 0.318, -0.374),
                    ],
                    0.021,
                    "dd6013",
                    k=9,
                    n=5,
                )
                for i in range(3):
                    for j in range(2):
                        x = -0.143 - i * 0.151 + 0.047 * (j % 2)
                        y = 0.446 - i * 0.05
                        z = 0.093 + j * 0.125
                        if i + j == 3:
                            continue
                        ell((x, y, z), (0.058, 0.021, 0.048), gloss("ffc538"), n=7, m=4)
                veil(
                    (-0.086, 0.322, -0.087),
                    [
                        ((0.083 - i * 0.031, 0.019, -0.057), p)
                        for i, p in enumerate(
                            [
                                (0.057, 0.222, -0.028),
                                (-0.092, 0.353, -0.063),
                                (-0.281, 0.398, -0.167),
                                (-0.432, 0.417, -0.296),
                                (-0.435, 0.329, -0.373),
                                (-0.304, 0.262, -0.387),
                                (-0.163, 0.212, -0.337),
                                (0.026, 0.103, -0.177),
                            ]
                        )
                    ],
                    "ee5d15",
                    "ffbc33",
                )
                veil(
                    (0.026, 0.096, -0.472),
                    [
                        ((0.047 - i * 0.031, 0, 0.047), p)
                        for i, p in enumerate(
                            [
                                (-0.003, 0.032, -0.094),
                                (-0.118, 0.066, -0.197),
                                (-0.317, 0.043, -0.263),
                                (-0.429, 0.016, -0.251),
                                (-0.417, 0, -0.114),
                                (-0.286, 0, -0.022),
                            ]
                        )
                    ],
                    main,
                    "ffac2b",
                )
                # Coral orbit around a broad ivory eye. Pupil looks toward the mouth.
                with at((0.518, 0.281, 0.264), rot=(0, -0.14, -0.47)):
                    ell(O, (0.272, 0.227, 0.271), gloss("e45616"), n=15, m=10)
                    ell(
                        (0.044, 0.037, 0.021),
                        (0.245, 0.226, 0.249),
                        gloss("fffcf0"),
                        n=15,
                        m=9,
                    )
                    ell(
                        (0.131, 0.22, 0.012),
                        (0.107, 0.055, 0.13),
                        gloss("66331d"),
                        n=13,
                        m=8,
                    )
                    ell(
                        (0.133, 0.248, 0.021),
                        (0.084, 0.041, 0.108),
                        gloss(eye),
                        n=11,
                        m=8,
                    )
                    ell((0.156, 0.282, 0.066), 0.032, white, n=8)
                    ell((0.097, 0.281, -0.021), 0.015, white, n=7)
        # Hollow, slightly upturned mouth with a separate lower lip.
        with at(
            (0.81, 0, -0.097),
            rot=(0, 1.669, 0),
            scale=(1.106 if pose % 2 == 0 else 0.856, 1, 1),
        ):
            turned(
                O,
                [
                    (0.186, -0.09),
                    (0.194, 0.019),
                    (0.219, 0.092),
                    (0.209, 0.138),
                    (0.152, 0.154),
                    (0.139, 0.104),
                    (0.145, 0.039),
                    (0.103, 0.013),
                ],
                gloss("f07228"),
                18,
            )
            cyl((0, 0, 0.038), 0.152, 0.029, "551e27", Z, n=16)
            ell((0.087, 0, 0.052), (0.034, 0.103, 0.022), "cd4451", n=10)

        def tail():
            for s in sides:
                with at(scale=(1, 1, s)):
                    veil(
                        (-0.656, 0, 0),
                        [
                            ((0, -0.024, 0.02 * i), p)
                            for i, p in enumerate(
                                [
                                    (-0.184, 0.038, -0.074),
                                    (-0.549, 0.039, 0.001),
                                    (-0.717, -0.012, 0.139),
                                    (-0.809, 0.066, 0.344),
                                    (-0.739, 0.052, 0.43),
                                    (-0.558, 0.017, 0.401),
                                    (-0.399, 0.029, 0.37),
                                    (-0.206, 0.032, 0.232),
                                    (-0.017, 0.034, 0.156),
                                ]
                            )
                        ],
                        "ee5d17",
                        "ffbd37",
                    )

        if number:
            key = "Tail_" + str(number)
            with part(key, (-0.692, 0, 0.041)):
                tail()
            motion(key, "y", [-18, 18])
        else:
            tail()


def kelp(p, h, lean, c):
    with at(p, rot=(0, lean, 0)):
        rows = []
        for i in range(11):
            t = i / 10
            x = 0.033 * sin(2.71 * P * t)
            y = 0.024 * cos(1.513 * P * t)
            w = 0.039 * max(0.037, sin(0.96 * P * t + 0.123)) ** 0.463
            rows.append(
                [
                    (x + w * dx, y + w * dy, t * h)
                    for dx, dy in [(1, 0), (0, 0.323), (-1, 0), (0, -0.383)]
                ]
            )
        skin(rows, c)
        tube(
            [p[3] for p in rows],
            [0.004 - 0.0027 * k / 10 for k in range(11)],
            tone(c, 0.81),
            4,
        )


def pebbles(w, d, z, n, r=0.035, roundbase=False):
    for i in range(n):
        if roundbase:
            t = 2.4 * i
            x, y = cos(t) * w * sqrt(i / n) * 0.5, sin(t) * d * sqrt(i / n) * 0.5
        else:
            x, y = rng().uniform(-0.5, 0.5) * w, rng().uniform(-0.5, 0.5) * d
        color = rng().choice(
            [
                "704739",
                "d59c5d",
                "efc995",
                "f4e1a8",
                "fff4d4",
                "a88469",
                "706153",
                "e6a855",
                "bdb9a6",
            ]
        )
        ell(
            (x, y, z),
            (r * rng().uniform(0.804, 1.46), r, r * rng().uniform(0.51, 0.982)),
            gloss(color),
            (0.132 * rng().random(), 0.129 * sin(i), i * 2.41),
            n=7,
            m=4,
        )


def tower(p, r, h, c=cream, flag=False):
    x, y, z = p
    with at(p):
        turned(
            O,
            [
                (r, 0),
                (r * 0.938, 0.034),
                (r * 0.946, h - 0.045),
                (r * 1.067, h - 0.024),
                (r * 1.064, h),
            ],
            c,
            15,
        )
        for t in [0.024, 0.052]:
            cyl((0, 0, h - t), r * 1.012, 0.008, board("b98e63"), n=14)
        for t in range(4):
            with at(rot=(0, 0, t * pi / 2)):
                flat_panel(
                    (0, -r * 0.946, h - 0.089),
                    r * 0.503,
                    0.061,
                    0.007,
                    0.018,
                    umber,
                    n=3,
                )
        for j in range(4):
            r0 = r * (1.268 - 0.283 * j)
            z0 = h + j * r * 0.456
            turned(
                (0, 0, z0),
                [
                    (r0 * 0.911, 0),
                    (r0, 0.006),
                    (r0, 0.018),
                    (max(0.004, r0 - r * 0.39), r * 0.613),
                ],
                gloss(tone("d84d36", 0.969 + j * 0.034)),
                12,
            )
        cyl((0, 0, h + 1.971 * r), 0.006, (0.119 if flag else 0.048), brass, n=8)
        if flag:
            with at((0, 0, h + 1.971 * r + 0.036)):
                poly(
                    [
                        (0, -0.021),
                        (0.068, -0.009),
                        (0.094, 0.019),
                        (0.053, 0.013),
                        (0, 0.026),
                    ],
                    0,
                    0.008,
                    gold,
                    F,
                )


def keep():
    # Use a real arch opening. The gravel continues underneath it.
    with at((0.208, 0.114, 0.176)):
        w = 0.317
        arch = (
            [(-0.054, -0.005), (-0.054, 0.069)]
            + [
                (0.054 * cos(pi - i * pi / 9), 0.069 + 0.054 * sin(pi - i * pi / 9))
                for i in range(1, 10)
            ]
            + [(0.054, -0.005)]
        )
        poly(
            [
                (-w / 2, 0),
                (-0.054, 0),
                *arch[1:-1],
                (0.054, 0),
                (w / 2, 0),
                (w / 2, 0.191),
                (-w / 2, 0.191),
            ],
            0,
            0.147,
            "dea968",
            F,
        )
        for j in range(9):
            a = pi * j / 9
            b = a + pi / 9 - 0.014
            poly(
                [
                    (0.057 * cos(a), 0.069 + 0.057 * sin(a)),
                    (0.082 * cos(a), 0.069 + 0.082 * sin(a)),
                    (0.082 * cos(b), 0.069 + 0.082 * sin(b)),
                    (0.057 * cos(b), 0.069 + 0.057 * sin(b)),
                ],
                0.079,
                0.023,
                cream,
                F,
            )
        for s in sides:
            for z in [0.02, 0.047]:
                box((s * 0.068, -0.079, z), (0.024, 0.026, 0.028), cream, 0.003)
            tower((s * 0.149, -0.008, 0), 0.062, 0.248, flag=False)
        for x in row(4, 0.052):
            box((x, 0, 0.202), (0.033, 0.146, 0.042), sand, 0.004)
        tower((0, 0.068, 0.144), 0.081, 0.228, flag=True)


def air_bead(p, r):
    ell(p, r, "Ga4edfd", n=8, m=5)
    ell(
        (p[0] - 0.296 * r, p[1] - 0.656 * r, p[2] + r * 0.468),
        0.237 * r,
        "d1f7ff",
        n=6,
        m=4,
    )


def aquarium_water():
    # Uneven surface and outside faces share the same X samples. Near the
    # gravel the walls stay fixed when the optional Godot tip shader is used.
    def swell(x, y):
        u = x * 0.914 + y * 0.314
        return (
            1.048
            + 0.092 * sin(4.801 * u + 0.061)
            - 0.027 * sin(8.339 * x + 5.913 * y)
            + 0.026 * cos(13.8 * y + x)
            + 0.011 * cos(17.43 * x + 14 * y)
        )

    a, b = 0.672, 0.371
    with part("Slosh", (0, 0, 1.047)):
        xx = row(39, 2 * a / 38)
        yy = row(16, 2 * b / 15)
        surface([[(x, y, swell(x, y)) for x in xx] for y in yy], brine)
        for s in sides:
            for outside in [False, True]:
                side = (
                    [(x, s * b) for x in xx]
                    if not outside
                    else [(s * a, y) for y in yy]
                )
                if (s > 0) != outside:
                    side.reverse()
                first = len(source.model.active.c)
                surface(
                    [
                        [(x, y, h if h else swell(x, y)) for x, y in side]
                        for h in [0.158, 0.398, 0.786, 0]
                    ],
                    "G178dcc",
                )
                colors = ["12527d", "147ba5", "36afd7", "49cbe1"]
                for j in range(len(side) * 4):
                    source.model.active.c[first + j] = pigment(colors[j // len(side)])[
                        1
                    ]
                tube([(x, y, swell(x, y)) for x, y in side], 0.0061, "W84e9fa", n=6)
        # Fine broken reflections, less than a spoonful at each crest.
        for x, y, w in [
            (-0.406, -0.207, 0.13),
            (0.116, -0.131, 0.126),
            (0.403, 0.114, 0.143),
            (-0.203, 0.194, 0.222),
            (0.127, 0.254, 0.103),
            (-0.451, 0.241, 0.11),
        ]:
            a = [(x + w * (k / 7 - 0.5), y + 0.018 * sin(0.844 * k)) for k in range(8)]
            tube(
                [(x, y, swell(x, y) + 0.006) for x, y in a],
                [0.002, 0.004, 0.006, 0.007, 0.007, 0.006, 0.005, 0.002],
                "cffafa",
                5,
            )
        with part("Splash", (0.173, 0, 1.154)):
            # Curl the lip back through a second, lower contour, then pinch
            # both edges together into a broad, translucent crescent.
            sections = [
                (-0.059, 0.999),
                (0.049, 1.114),
                (0.133, 1.249),
                (0.195, 1.312),
                (0.25, 1.339),
                (0.324, 1.337),
                (0.413, 1.293),
                (0.295, 1.305),
                (0.258, 1.271),
                (0.275, 1.185),
                (0.356, 1.118),
                (0.431, 1.038),
            ]
            rings = []
            for j in range(15):
                t = j / 14
                amp = 0.178 + 0.822 * sin(t * pi) ** 0.806
                y = -0.27 + 0.506 * t
                offset = 0.077 * cos(4.217 * t)
                rings.append(
                    [
                        (
                            x + offset + (1 - amp) * (0.171 - x) * 0.69,
                            y,
                            1.086 + (z - 1.078) * amp + 0.012 * sin(10 * t + 6 * x),
                        )
                        for x, z in sections
                    ]
                )
            first = len(source.model.active.c)
            skin(rings, "W48cfea")
            colors = [
                "1594bd",
                "35b9d2",
                "48cbe6",
                "67d9e9",
                "a5ecf4",
                "86e3f1",
                "b3f2fb",
                "7bdbec",
                "39bada",
                "37b3d4",
                "298ebd",
                "1b85a7",
            ]
            for j in range(first, len(source.model.active.c)):
                source.model.active.c[j] = pigment(colors[(j - first) % len(colors)])[1]
            for i in [4, 11]:
                tube(
                    [rings[i][j] for j in range(2, 7)],
                    [0.003, 0.006, 0.008, 0.006, 0.002],
                    "d0f8ff",
                    n=6,
                )
            for i in range(19):
                z0 = rng().uniform(1.226, 1.421)
                t = rng().uniform(-0.231, 0.212)
                x0 = rng().uniform(0.127, 0.501)
                if i % 6 == 0:
                    x0 = -rng().uniform(0.127, 0.38)
                r = rng().uniform(0.008, 0.027)
                ell(
                    (x0, t, z0),
                    (r, r, r * 1.407),
                    "W75dcf5",
                    rot=(0.2, 1.2 - x0 * 1.5, 0),
                    n=9,
                    m=6,
                )
                ell(
                    (x0 - 0.004, t - 0.561 * r, z0 + 0.576 * r),
                    0.233 * r,
                    white,
                    n=6,
                    m=4,
                )
            socket("Foam", (0.266, 0, 1.346))
    note(
        liquid=dict(
            node="Slosh",
            surface_y=1.047,
            bottom=0.158,
            dimensions=[1.344, 0.742],
            max_rise=0.081,
            crest="Splash",
        )
    )


def travel_gear(h, d):
    for s in sides:
        x = 0.575 * s
        socket("Strap_" + ("L" if s < 0 else "R"), (x, 0, h))
    with part("Harness"):
        for s in sides:
            x = 0.575 * s
            run = [
                (-d * 0.5 - 0.049, 0.094),
                (-d * 0.5 - 0.049, 0.327),
                (-d * 0.5 - 0.026, h - 0.078),
                (-d * 0.5 - 0.02, h - 0.019),
                (-d * 0.5, h + 0.007),
                (-d * 0.5 + 0.032, h + 0.016),
                (d * 0.5 - 0.032, h + 0.016),
                (d * 0.5, h + 0.007),
                (d * 0.5 + 0.019, h - 0.016),
                (d * 0.5 + 0.025, h - 0.079),
                (d * 0.5 + 0.048, 0.328),
                (d * 0.5 + 0.048, 0.093),
            ]
            strap = [(x, y, z) for y, z in run]
            strip(strap, 0.079, 0.014, web)
            for edge in [-0.032, 0.032]:
                tube([(x + edge, y, z) for x, y, z in strap], 0.005, "ff993b", n=5)
            for t in sides:
                y = t * (d * 0.5 + 0.043)
                box((x, y, 0.113), (0.104, 0.055, 0.092), iron, 0.009)
                for xx in [-0.024, 0.024]:
                    bolt((x + xx, y + 0.031 * t, 0.112), 0.011, Y, chrome)
            with at((x, -d * 0.5 - 0.047, 0.452), rot=(-0.029, 0, 0)):
                box(O, (0.111, 0.024, 0.143), coal, 0.006)
                for t in sides:
                    box((0.051 * t, -0.01, 0), (0.018, 0.049, 0.144), brass, 0.005)
                    cyl((0, -0.013, t * 0.059), 0.015, 0.143, steel, X, n=10)
                    disk((0.069 * t, -0.013, -0.059), 0.016, 0.011, gun, X, n=7)
                cyl((0, -0.019, -0.004), 0.019, 0.091, gilt, X, n=12)
                strip(
                    [(0, -0.031, -0.021), (0, -0.039, -0.066), (0, -0.043, -0.103)],
                    0.067,
                    0.009,
                    web,
                )
    focus(
        "Harness",
        "Undo the front buckles and hide this node to display the tank at home.",
    )


def glass_tank():
    w, d, h = 1.479, 0.854, 1.298
    for x in [-0.539, 0.539]:
        for y in [-0.318, 0.318]:
            box((x, y, 0.036), (0.251, 0.204, 0.072), rubber, 0.017)
    box((0, 0, 0.091), (w, 0.927, 0.104), petrol, 0.034, k=2)
    gasket((0, 0, 0.112), 1.452, 0.911, 0.049, 0.014, gun, Z, n=4)
    box((0, 0, 0.15), (1.363, 0.756, 0.057), board("cf9c5e"), 0.021)
    for s in sides:
        for t in sides:
            x, y = s * 0.697, t * 0.403
            box((x, y, 0.691), (0.051, 0.048, 1.178), steel, 0.017, k=2)
            for z in [0.174, 1.256]:
                box((x, y, z), (0.099, 0.098, 0.087), gun, 0.021, k=2)
                bolt((x, t * 0.458, z), 0.015, Y, chrome)
                bolt((s * 0.75, y, z), 0.015, X, chrome)
                if z > 1:
                    cyl((x, y, 1.296), 0.017, 0.018, chrome, n=9)
        box((0, s * 0.396, 0.704), (1.366, 0.016, 1.132), clear, 0.006)
        box((s * 0.687, 0, 0.698), (0.016, 0.801, 1.193), clear, 0.006)
        box((s * 0.694, 0, h - 0.026), (0.042, d - 0.007, 0.047), steel, 0.009)
        box((0, s * 0.403, h - 0.026), (1.384, 0.041, 0.047), chrome, 0.009)
        with at((0, s * 0.399, 0.5)):
            # Short etched marks on the right rear seam.
            for k in range(8):
                box(
                    (0.644 * s, 0, 0.248 + 0.054 * k),
                    (0.035 if k % 2 == 0 else 0.019, 0.021, 0.007),
                    "87c6cd",
                    0.002,
                )
        for j in range(7):
            x0 = s * 0.481 + rng().uniform(-0.058, 0.067)
            y0 = rng().uniform(0.036, 0.292)
            kelp(
                (x0, y0, 0.164),
                rng().uniform(0.264, 0.537),
                rng().uniform(-0.222, 0.232),
                rng().choice(["6c962b", "429460", "71a43b", "a3c82d"]),
            )
        for j in range(12):
            air_bead(
                (
                    s * (0.493 + 0.022 * sin(j * 2.67)),
                    -0.269 + 0.02 * cos(j),
                    0.252 + 0.056 * j,
                ),
                rng().uniform(0.009, 0.025),
            )
    keep()
    pebbles(1.224, 0.619, 0.174, 144, 0.043)
    for j, (p, r, a) in enumerate(
        [
            ((-0.253, -0.036, 0.755), 0.153, -0.823),
            ((-0.166, -0.165, 0.423), 0.202, -0.704),
            ((0.311, -0.145, 0.827), 0.168, -0.843),
        ]
    ):
        name = "Goldfish_" + str(j + 1)
        with part(name, p):
            fancytail(p, r, a, j + 1, j)
        motion(name, "y", [-13, 16])
    aquarium_water()
    travel_gear(h, d)
    note(
        presentation_yaw=180,
        load="sloshing",
        fits="0001",
        travel_part="Harness",
        clearance=[
            "Goldfish_1",
            "Goldfish_2",
            "Goldfish_3",
            "Tail_1",
            "Tail_2",
            "Tail_3",
        ],
    )
    edit(
        "Sculpted telescope goldfish with jointed fan tails and open mouths above a new arched castle. Rolled a translucent crest across a gridded water surface and tied an aluminium-cornered tank to its padded board with removable orange webbing"
    )


def liquid_round(key, z, r, c, depth, rise, wave=0.023, profile=None):
    # Last loop is a small disk at the centre. Additional rings support tilt.
    with part(key, (0, 0, z)):

        def warp(a, w, h, k):
            x = w * cos(a)
            y = w * sin(a)
            return (
                x,
                y,
                h
                + (
                    wave
                    * (
                        0.625 * cos(a * 3 + 0.71)
                        + 0.655 * sin(2 * a)
                        + 0.381 * sin(a + 0.18)
                    )
                    * w
                    / r
                    if h >= z - 0.001
                    else 0
                ),
            )

        rings = (profile or [(r, z - depth), (r, z - 0.146)]) + [
            (r * j / 9, z) for j in reversed(range(1, 10))
        ]
        turned(O, rings, c, 36, warp)
        for x, y in [(-0.312, 0.373), (-0.54, -0.491), (0.173, -0.669)]:

            def here(t):
                a = atan2(y, x) + t * 0.03
                return warp(a, r * hypot(x, y), z, 1)

            tube(
                [V(here(i)) + V((0, 0, 0.004)) for i in range(11)],
                [0.001 + 0.004 * sin(pi * i / 10) for i in range(11)],
                seafoam,
                5,
            )
    note(
        liquid=dict(
            node=key,
            surface_y=z,
            bottom=z - depth,
            dimensions=[2 * r, 2 * r],
            max_rise=rise,
            layer=[-0.136, -0.06],
        )
    )


def cistern():
    c = "M91a9ad"
    turned(
        O,
        [
            (0.577, 0),
            (0.642, 0.008),
            (0.663, 0.044),
            (0.671, 0.158),
            (0.671, 0.904),
            (0.691, 1.012),
            (0.719, 1.028),
            (0.721, 1.062),
            (0.707, 1.08),
            (0.68, 1.079),
            (0.652, 1.042),
            (0.638, 1.009),
            (0.638, 0.528),
            (0.627, 0.153),
            (0.584, 0.052),
        ],
        c,
        36,
    )
    for z in [0.143, 0.663, 0.974]:
        lathe(
            O,
            [
                (0.663, z - 0.024),
                (0.69, z - 0.021),
                (0.694, z - 0.009),
                (0.692, z + 0.019),
                (0.669, z + 0.028),
            ],
            gun,
            32,
            closed=True,
        )
        for t in range(18):
            with at(rot=(0, 0, T * t / 18 + 0.047)):
                disk((0.691, 0, z), 0.014, 0.015, steel, X, n=8)
    ring((0, 0, 1.061), 0.705, 0.019, chrome, Z, n=32, k=7)
    liquid_round("Water", 0.855, 0.637, brine, 0.801, 0.148, 0.026)
    # A bucket hangs outside from the rolled lip by its wire handle.
    with at((0.821, 0.185, 0.541)):
        lathe(
            O,
            [
                (0.109, 0),
                (0.134, 0.019),
                (0.156, 0.317),
                (0.148, 0.332),
                (0.138, 0.307),
                (0.123, 0.051),
            ],
            "298b89",
            18,
        )
        ring((0, 0, 0.315), 0.151, 0.011, steel, Z, n=18, k=6)
        ring((0, 0, 0.017), 0.127, 0.008, petrol, Z, n=18, k=6)
        for s in sides:
            disk((0, s * 0.153, 0.256), 0.033, 0.038, gun, Y, n=9)
            tube(
                [
                    (0, s * 0.17, 0.249),
                    (-0.037, s * 0.174, 0.397),
                    (-0.126, s * 0.089, 0.557),
                    (-0.168, 0, 0.569),
                ],
                0.009,
                gun,
                n=7,
            )
        tube(
            [
                (-0.144, 0, 0.508),
                (-0.149, 0, 0.589),
                (-0.164, 0, 0.598),
                (-0.187, 0, 0.592),
                (-0.196, 0, 0.508),
            ],
            0.012,
            brass,
            7,
        )
    with at((0, -0.671, 0.373)):
        flange(O, 0.149, gun, F)
        tube(
            [(0, 0.027, 0), (0, -0.226, 0), (0, -0.266, -0.04), (0, -0.266, -0.127)],
            0.052,
            brass,
            14,
        )
        lathe(
            (0, -0.266, -0.122),
            [(0.044, -0.049), (0.063, -0.049), (0.061, 0.001), (0.042, 0.009)],
            copper,
            16,
            closed=True,
        )
        disk((0, -0.266, -0.144), 0.043, 0.007, ink, Z)
        cyl((0, -0.155, 0.077), 0.038, 0.146, brass, n=10)
        with part("Tap", (0, -0.155, 0.188)):
            handwheel((0, -0.155, 0.188), 0.121, "be4631", Z, 4)
    motion("Tap", "y", [-117, 102])
    note(clearance=["Tap"])
    socket("Spout", (0, -0.937, 0.201))
    edit(
        "Rolled the top of a galvanised tank over a real inner wall, wrapped it with riveted hoops and hung a pail by its bail outside the water. Recessed a brass tap with a turning handle and a marker at its mouth"
    )


def lemon_wheel(p, r, rot):
    with at(p, rot, r):
        cyl(O, 1, 0.246, "f1ad19", n=24, b=0.051)
        cyl(O, 0.914, 0.263, "fff7d8", n=24)
        for q in range(9):
            with at(rot=(0, 0, T * q / 9)):
                poly(
                    [
                        (0.073, 0),
                        (0.793, -0.248),
                        (0.837, -0.163),
                        (0.849, 0),
                        (0.829, 0.163),
                        (0.793, 0.248),
                    ],
                    0,
                    0.274,
                    gloss("ffcf38" if q % 2 else "ffdc62"),
                )
                if q % 4 == 1:
                    ell((0.403, 0, 0.139), (0.131, 0.054, 0.026), ivory, n=8, m=4)


def lemonade():
    turned(
        O,
        [
            (0.297, 0),
            (0.404, 0.016),
            (0.427, 0.067),
            (0.431, 0.213),
            (0.411, 0.691),
            (0.359, 0.832),
            (0.314, 0.904),
            (0.314, 1.079),
            (0.352, 1.165),
            (0.336, 1.18),
            (0.296, 1.121),
            (0.286, 0.91),
            (0.389, 0.643),
            (0.387, 0.059),
        ],
        clear,
        30,
        lambda a, r, h, j: (
            (r - (0.12 * min(cos(a), 0) ** 26 if j in (8, 9) else 0)) * cos(a),
            r * sin(a),
            h + (0.019 * cos(5 * a) if j in (7, 8, 9, 10) else 0),
        ),
    )
    # A touch of blue at the glass edges.
    ring((0, 0, 0.051), 0.411, 0.021, "Ga4dee3", Z, n=29, k=6)
    tube(
        [
            (
                (0.341 - 0.118 * min(cos(a), 0) ** 26) * cos(a),
                (0.341 - 0.118 * min(cos(a), 0) ** 26) * sin(a),
                1.174 + 0.019 * cos(5 * a),
            )
            for a in [i * T / 32 for i in range(32)]
        ],
        0.015,
        "Gbce6ee",
        7,
        loop=True,
    )
    turned(
        O,
        [
            (0.376, 0.054),
            (0.402, 0.079),
            (0.401, 0.332),
            (0.397, 0.585),
            (0.381, 0.698),
            (0.345, 0.766),
            (0.301, 0.777),
        ],
        gloss("ffc741"),
        30,
        shade=lambda t, r, z, k: mix("f4a628", "ffe78a", z),
    )
    for i in range(11):
        t = i * 2.4
        r = 0.078 if i in [3, 4, 6] else 0.242
        with at(
            (r * cos(t), r * sin(t), 0.764 + 0.038 * sin(4.72 * i)),
            rot=(0.37, 0.29 * t, 3.271 * i),
        ):
            box(O, (0.113, 0.146, 0.148), "Gc2f4ff", 0.017, k=2)
    for j, a in enumerate([0.653, 2.811]):
        with at(
            (0.087 * cos(a), 0.086 * sin(a), 0.74),
            rot=(0.098, 0.231 if not j else 0.19, a),
        ):
            c = cherry if j == 0 else teal
            lathe(
                O,
                [(0.017, -0.048), (0.026, -0.048), (0.026, 0.731), (0.018, 0.731)],
                ivory,
                14,
                closed=True,
            )
            path = []
            for t in range(99):
                path.append(
                    (0.026 * cos(t * 0.536), 0.026 * sin(t * 0.536), 0.0073 * t)
                )
            strip(
                path,
                0.02,
                0.003,
                c,
                [
                    (cos(t * 0.536) * 0.201, sin(t * 0.536) * 0.201, 1)
                    for t in range(len(path))
                ],
            )
    tube(
        [
            (0.352, 0.019, 0.791),
            (0.441, 0.019, 0.882),
            (0.559, 0.019, 0.879),
            (0.643, 0.019, 0.813),
            (0.693, 0.019, 0.661),
            (0.691, 0.019, 0.49),
            (0.648, 0.019, 0.331),
            (0.554, 0.019, 0.247),
            (0.405, 0.019, 0.268),
        ],
        0.051,
        "G82ded7",
        n=12,
    )
    for i, (x, y, z, w) in enumerate(
        [
            (-0.163, -0.351, 0.43, 0.164),
            (0.197, -0.342, 0.314, 0.141),
            (0.067, 0.382, 0.535, 0.127),
        ]
    ):
        lemon_wheel(
            (x, y, z), w, (pi / 2, 0, (-0.399 if i == 0 else 0.372) + pi * (i == 2))
        )
    lemon_wheel((-0.218, -0.232, 1.16), 0.157, (pi / 2 + 0.21, -0.21, -0.46))
    for s in sides:
        lobe(
            (-0.217, -0.198, 1.08),
            (0.104, 0.219, 0.154),
            green,
            (1.051, 0.779, s * 0.795),
            curve=0.34,
        )
    for i in range(28):
        a = 3.19 * i
        z = rng().uniform(0.164, 0.663)
        r = 0.425 - (z - 0.13) * 0.018
        ell((r * cos(a), r * sin(a), z), (0.013, 0.014, 0.022), "Gdceded", n=8, m=5)
    edit(
        "Pulled a pouring beak and a hollow neck out of the pitcher. Added segmented fruit slices, ice and mint, rolled two-tone paper straws into spirals and beaded the outside with condensation"
    )


def water_cube():
    skid(1.324, 1.193, 8, label=37)
    press(
        O,
        [
            (0.141, 1.098, 0.953, 0.153),
            (0.208, 1.196, 1.042, 0.144),
            (0.992, 1.203, 1.046, 0.135),
            (1.067, 1.149, 0.976, 0.146),
            (1.113, 0.791, 0.643, 0.167),
        ],
        "dae7dc",
        n=5,
    )
    # Crossed cage wires sit outside the bottle and terminate in a rolled top.
    for x, y in rim(1.223, 1.082, 0.139, n=1):
        cyl((x, y, 0.627), 0.016, 0.982, gun, n=10)
    for s in sides:
        for y in row(5, 0.179):
            cyl((s * 0.613, y, 0.627), 0.012, 0.974, steel, n=8)
        for x in row(6, 0.184):
            zz = 0.71 if (abs(x) < 0.134 and s < 0) else 0.621
            cyl((x, s * 0.541, zz), 0.013, 2 * (1.103 - zz), steel, n=8)
    for z in [0.204, 0.452, 0.727, 0.964, 1.114]:
        gasket(
            (0, 0, z),
            1.254,
            1.111,
            0.152,
            0.018 if z < 0.255 or z > 1.08 else 0.015,
            gun,
            Z,
            n=5,
            k=7,
        )
    with at((0, -0.553, 0.291)):
        disk(O, 0.087, 0.161, navy, Y, n=12)
        disk((0, -0.094, 0), 0.068, 0.076, red, Y, n=16)
        for j in range(10):
            with at(rot=(0, T * j / 10, 0)):
                box((0, -0.1, 0.069), (0.013, 0.031, 0.011), cherry, 0.003)
        box((0, -0.035, 0.083), (0.132, 0.031, 0.028), gold, 0.006)
    turned(
        (0, 0, 1.097),
        [(0.108, 0), (0.131, 0.034), (0.147, 0.04), (0.147, 0.111), (0.134, 0.121)],
        red,
        20,
    )
    for i in range(12):
        with at(rot=(0, 0, T * i / 12)):
            box((0.144, 0, 1.176), (0.021, 0.025, 0.067), cherry, 0.004)
    flat_panel((0, -0.573, 0.713), 0.434, 0.257, 0.019, 0.023, ivory)
    with at((-0.131, -0.586, 0.728)):
        poly(
            [
                (0, 0.084),
                (0.05, -0.011),
                (0.041, -0.045),
                (0, -0.065),
                (-0.041, -0.045),
                (-0.05, -0.011),
            ],
            0,
            0.01,
            teal,
            F,
        )
    digits((0.061, -0.586, 0.707), "1000", 0.103, petrol)
    for k in range(6):
        box(
            (0.365, -0.528, 0.347 + 0.086 * k),
            (0.068 if k % 2 else 0.102, 0.01, 0.009),
            navy,
            0.002,
        )
    edit(
        "Radiused the shoulders of the thousand-litre tote and welded a rounded cage around them. Added a fill gauge, guarded outlet with shutoff, moulded screw top and a drop stencil above the lifting pallet"
    )


def wine_barrel():
    # Bearing faces at the actual stave radius.
    r = 0.614
    center = 0.731
    for s in sides:
        y = 0.396 * s
        cut = [(0.686, 0), (0.686, 0.376), (0.443, 0.376)]
        for j in range(19):
            x = 0.441 - 0.049 * j
            cut.append((x, center - sqrt(0.584**2 - x * x) + 0.002))
        poly([(-0.686, 0), *cut, (-0.686, 0.376)], -y, 0.159, chestnut, F)
        for t in sides:
            if s > 0:
                box((t * 0.533, 0, 0.092), (0.109, 1.416, 0.116), beech, 0.013)
            disk((0.553 * t, y + s * 0.081, 0.254), 0.024, 0.016, gun, Y, n=10)
    with at((0, 0, center), rot=(pi / 2, 0, 0)):
        a = pi / 24

        def roll(z):
            return r - 0.104 * (z / 0.801) ** 2

        profile = [-0.807, -0.77, -0.59, -0.31, 0, 0.31, 0.59, 0.77, 0.807]
        lathe(O, [(roll(z) - 0.013, z) for z in profile], walnut, 24)
        for j in range(24):
            with at(rot=(0, 0, T * j / 24)):
                rings = []
                for z in profile:
                    r0 = roll(z)
                    rings.append(
                        [
                            (r0 - dr, u * (r0 - dr) * tan(a) * 0.988, z)
                            for dr, u in [
                                (0.071, -1),
                                (0.008, -1),
                                (0, -0.934),
                                (0, 0.91),
                                (0.009, 1),
                                (0.071, 1),
                            ]
                        ]
                    )
                skin(
                    rings,
                    board(
                        rng().choice(["894526", "a35734", "9c5128", "b46939", "aa5e3b"])
                    ),
                )
        for s in sides:
            for z in [0.289, 0.69]:
                p = z * s
                lathe(
                    O,
                    [
                        (roll(p + dz) + dr, p + dz)
                        for dz, dr in [
                            (-0.04, -0.009),
                            (-0.04, 0.011),
                            (-0.034, 0.022),
                            (0.036, 0.023),
                            (0.043, 0.015),
                            (0.042, -0.014),
                        ]
                    ],
                    gun,
                    26,
                    closed=True,
                )
                for j in range(11):
                    with at(rot=(0, 0, j * T / 11)):
                        disk((roll(p) + 0.021, 0, p), 0.016, 0.013, steel, X, n=7)
            with at(scale=(1, 1, s)):
                cyl((0, 0, 0.81), 0.48, 0.03, chestnut, n=26)
                for x in row(7, 0.121):
                    box(
                        (x, 0, 0.823),
                        (0.006, 2 * sqrt(0.469**2 - x * x), 0.006),
                        walnut,
                        0.001,
                    )
                ring((0, 0, 0.827), 0.468, 0.018, board("c17d45"), n=26, k=7)
                for idx in range(3):
                    for x in row(3 - idx, 0.066):
                        disk(
                            (x, 0.18 - 0.058 * idx, 0.828),
                            0.033,
                            0.012,
                            board("5b2f2d"),
                            Z,
                            n=10,
                        )
                lobe(
                    (0, 0.207, 0.823),
                    (0.063, 0.119, 0.043),
                    board("683522"),
                    (0, 0.019, -0.98),
                    n=5,
                )
                arc((0, 0.091, 0.828), 0.181, 0.007, walnut, 0.091, pi - 0.091, Z)
                digits((0, -0.069, 0.829), "1984", 0.101, walnut, Z)
    disk((0, 0, 1.341), 0.072, 0.044, board("ca8f52"), Z, n=14)
    with at((0, -0.836, 0.453)):
        disk(O, 0.061, 0.065, brass, Y, n=14)
        flange(O, 0.114, brass, F, 5)
        tube(
            [(0, 0.026, 0), (0, -0.173, 0), (0, -0.216, -0.039), (0, -0.216, -0.126)],
            0.046,
            brass,
            12,
        )
        turned(
            (0, -0.216, -0.12),
            [(0.045, -0.034), (0.064, -0.023), (0.063, 0.021), (0.045, 0.027)],
            brass,
            16,
        )
        disk((0, -0.216, -0.151), 0.035, 0.012, walnut, Z)
        cyl((0, -0.134, 0.063), 0.031, 0.121, gun, n=10)
        with part("Tap", (0, -0.134, 0.123)):
            cyl((0, -0.134, 0.157), 0.031, 0.171, brass, X, n=10)
            cyl((0, -0.134, 0.147), 0.026, 0.041, brass)
    motion("Tap", "y", [-63, 63])
    note(clearance=["Tap"])
    edit(
        "Bulged twenty-four oak staves through four changing hoop radii and cut saddle faces beneath them. Inlaid a vintage grape stamp in each end board and fitted a turning tap over the spout"
    )


def soup_pot():
    z = 0.611
    kettle = "344258"
    for a in [0, T / 3, 2 * T / 3]:
        with at(rot=(0, 0, a + 0.4)):
            turned(
                (0, -0.368, 0),
                [
                    (0.069, 0),
                    (0.097, 0.014),
                    (0.098, 0.066),
                    (0.061, 0.138),
                    (0.094, 0.228),
                    (0.128, 0.251),
                ],
                gun,
                15,
                lambda a, r, z, k: (r * cos(a), r * sin(a) + z * 0.291, z),
            )
            ring((0, -0.366, 0.051), 0.094, 0.014, brass, Z, n=16, k=5)
    turned(
        O,
        [
            (0.268, 0.169),
            (0.371, 0.187),
            (0.531, 0.282),
            (0.641, 0.471),
            (0.67, 0.643),
            (0.652, 0.82),
            (0.568, 0.982),
            (0.535, 1.043),
            (0.559, 1.088),
            (0.609, 1.101),
            (0.597, 1.137),
            (0.529, 1.138),
            (0.482, 1.077),
            (0.486, 1.021),
            (0.542, 0.884),
        ],
        kettle,
        36,
    )
    ring((0, 0, 1.107), 0.58, 0.021, gun, n=32)
    ring((0, 0, 0.352), 0.591, 0.016, gun, n=28, k=6)
    for s in sides:
        with at((s * 0.589, 0, 0.876), SIDE):
            box(O, (0.353, 0.151, 0.097), gun, 0.023)
            for x in [-0.116, 0.116]:
                disk((x, 0, s * 0.079), 0.056, 0.105, brass, Z, n=12)
                bolt((x, 0, s * 0.14), 0.026, Z, iron)
            with at(rot=(0, -s * 0.1, 0)):
                tube(
                    [
                        (-0.126, 0, 0),
                        (-0.196, 0.086, s * 0.089),
                        (-0.192, 0.137, s * 0.153),
                        (-0.14, 0.161, s * 0.173),
                        (0.142, 0.161, s * 0.173),
                        (0.196, 0.137, s * 0.153),
                        (0.197, 0.086, s * 0.089),
                        (0.126, 0, 0),
                    ],
                    0.029,
                    gun,
                    n=9,
                )

    def gravy(x, y):
        return 1.041 + 0.016 * cos(x * 18 + y * 6) + 0.009 * sin(29 * y - 3 * x)

    turned(
        O,
        [(0.534, 0.896), (0.493, 0.992)]
        + [(0.487 * k / 15, 1.042) for k in range(15, 0, -1)],
        gloss("cd4c23"),
        38,
        lambda a, r, z, j: (
            r * cos(a),
            r * sin(a),
            gravy(r * cos(a), r * sin(a)) if j > 1 else z,
        ),
        lambda a, r, z, j: mix(
            "a6391d",
            "ff8f34",
            0.54 + 0.227 * sin(j * 1.27 + a * 7) + 0.147 * cos(4 * a),
        ),
    )
    for k in range(36):
        a = k * 2.407
        r = 0.411 * sqrt((k + 0.076) / 36)
        x, y = r * cos(a), r * sin(a)
        with at((x, y, gravy(x, y)), rot=(0.218 * sin(a), 0.26 * cos(k), a)):
            if k % 5 == 0:
                # Leek rings with a pale inner stripe.
                lathe(
                    O,
                    [(0.026, -0.016), (0.051, -0.016), (0.047, 0.035), (0.023, 0.035)],
                    leaf,
                    12,
                    closed=True,
                )
                ring((0, 0, 0.036), 0.031, 0.007, lime, n=12, k=5)
            elif k % 5 == 1:
                box(O, (0.102, 0.078, 0.076), cream, 0.013)
            elif k % 5 == 2:
                cyl(O, 0.057, 0.061, orange, n=12, b=0.009)
                disk((0, 0, 0.032), 0.028, 0.008, "ffa334", Z, n=10)
            elif k % 5 == 3:
                ell(O, 0.036, gloss(leaf), n=9)
            else:
                ell(O, (0.071, 0.064, 0.031), gloss("ec782f"), n=9)
    for j in range(21):
        t = j * 2.399
        a = 0.423 * cos(t)
        b = 0.417 * sin(t)
        ell((a, b, gravy(a, b)), rng().uniform(0.013, 0.038), gloss("f08241"), n=7, m=4)
    # A ladle rests across a shaped rim.
    with at((0.216, 0.061, 1.027), rot=(0, 0.633, -0.171)):
        ell((0, 0, -0.048), (0.151, 0.109, 0.059), chestnut, n=16)
        turned(
            O,
            [
                (0.039, -0.071),
                (0.027, 0.522),
                (0.043, 0.593),
                (0.054, 0.633),
                (0.044, 0.662),
                (0.034, 0.681),
            ],
            beech,
            14,
        )
        disk((0, -0.001, 0.631), 0.017, 0.104, walnut, n=9)
    edit(
        "Seated the kettle on cast claw feet and carried turned side handles off brass rivets. Built folds and oil highlights into the broth around individual leek rings, peas, carrots and diced potato. Rested a carved ladle at the rim"
    )


def paint_pail(p, r, h, color, index, a):
    with at(p, rot=(0, 0, a)):
        lathe(
            O,
            [
                (r * 0.879, 0),
                (r, 0.021),
                (r, h - 0.021),
                (r * 0.974, h),
                (r * 0.91, h - 0.003),
                (r * 0.893, h - 0.056),
            ],
            steel,
            24,
        )
        for j in [0.029, h - 0.03]:
            ring((0, 0, j), r, 0.012, gun, n=24, k=6)
        lathe(
            O,
            [
                (r - 0.004, 0.096),
                (r + 0.002, 0.106),
                (r + 0.002, h - 0.112),
                (r - 0.004, h - 0.106),
            ],
            ivory,
            24,
            closed=True,
        )
        for z in [0.121, h - 0.135]:
            lathe(
                O,
                [
                    (r - 0.002, z - 0.009),
                    (r + 0.007, z - 0.009),
                    (r + 0.007, z + 0.011),
                    (r - 0.002, z + 0.011),
                ],
                color,
                24,
                closed=True,
            )
        with at((0, -r, 0.521 * h)):
            disk(O, 0.071, 0.018, color, Y, n=16)
            digits((0, -0.013, 0), str(index), 0.086, white)
            for x in [-0.118, 0.118]:
                for k in range(3):
                    tube(
                        [
                            (
                                (r + 0.003) * sin(x * 4.5 + t),
                                (r - (r + 0.003) * cos(x * 4.5 + t)),
                                0.029 - 0.018 * k,
                            )
                            for t in [-0.111, 0, 0.111]
                        ],
                        0.004,
                        navy,
                        5,
                    )
        cyl((0, 0, h - 0.013), r * 0.902, 0.027, gloss(color), n=24)
        ring((0, 0, h - 0.01), r * 0.908, 0.01, chrome, n=24, k=6)
        for s in sides:
            disk((s * r, 0, h - 0.096), 0.038, 0.027, steel, X, n=10)
            disk((s * (r + 0.021), 0, h - 0.096), 0.015, 0.027, gun, X, n=9)
        with at((0, 0, h - 0.096), rot=(0.331, 0, 0)):
            arc(O, r + 0.031, 0.008, gun, 0, pi, Z, 15, 6)
            cyl((0, r + 0.029, 0), 0.019, 0.109, rubber, X, n=10)
        for j in range(3):
            with at(rot=(0, 0, 0.47 + 0.163 * j)):
                z = 0.091 + 0.023 * cos(j * 6.991 + index)
                tube(
                    [
                        (0, -r + 0.071, h - 0.022),
                        (0, -r + 0.043, h + 0.015),
                        (0, -r - 0.013, h + 0.006),
                        (0, -r - 0.012, h - 0.061),
                        (0, -r - 0.005, h - z),
                    ],
                    [0.023, 0.021, 0.02, 0.013, 0.012],
                    gloss(color),
                    n=7,
                )
                ell((0, -r - 0.008, h - z), (0.017, 0.013, 0.025), gloss(color), n=8)


def sample_pots():
    skid(1.233, 1.117, 7, label=16)
    for j, (x, y, h, c, a) in enumerate(
        [
            (-0.285, -0.258, 0.532, "be3835", -0.341),
            (0.279, -0.247, 0.442, "ee9a19", 0.16),
            (-0.271, 0.259, 0.577, "2c977f", -0.562),
            (0.276, 0.266, 0.572, "476cad", 0.722),
        ]
    ):
        paint_pail((x, y, 0.14), 0.237, h, c, [12, 8, 27, 32][j], a)
    edit(
        "Repacked the paint as four upright tint samples on a return pallet. Rolled open metal rims above two-colour bands, tucked wire bails behind numbered swatches and carried each gloss drip over the rolled lip"
    )


def prize_bowl():
    # An open flared rolled lip above the spherical shoulders.
    lathe(
        O,
        [(0.341, 0), (0.393, 0.013), (0.397, 0.073), (0.358, 0.095), (0.303, 0.042)],
        "G75d4df",
        32,
    )
    turned(
        O,
        [
            (0.329, 0.037),
            (0.407, 0.066),
            (0.528, 0.171),
            (0.616, 0.302),
            (0.685, 0.506),
            (0.682, 0.657),
            (0.642, 0.826),
            (0.573, 0.984),
            (0.439, 1.11),
            (0.413, 1.154),
            (0.438, 1.207),
            (0.429, 1.22),
            (0.397, 1.197),
            (0.388, 1.143),
            (0.415, 1.098),
            (0.55, 0.962),
            (0.621, 0.81),
            (0.659, 0.642),
            (0.662, 0.523),
            (0.59, 0.324),
            (0.421, 0.137),
            (0.278, 0.113),
        ],
        clear,
        36,
    )
    ring((0, 0, 1.202), 0.421, 0.022, "G86d5e1", Z, n=32, k=6)
    turned(
        O,
        [(0.297, 0.061), (0.434, 0.152), (0.49, 0.231), (0.393, 0.266)],
        board("deb571"),
        26,
    )
    pebbles(0.86, 0.86, 0.259, 85, 0.042, True)
    for j in range(7):
        theta = 0.91 * j
        kelp(
            (0.202 + 0.108 * cos(theta), 0.304 + 0.065 * sin(theta), 0.242),
            0.29 + 0.21 * (cos(theta) + 1) * 0.5,
            0.263 * cos(theta),
            [leaf, lime, green][j % 3],
        )
    for j in range(12):
        air_bead(
            (0.372 + 0.024 * sin(j * 3.8), -0.193, 0.355 + j * 0.044),
            0.023 - 0.01 * cos(j),
        )
    p = (-0.018, -0.106, 0.576)
    with part("Goldfish_1", p):
        fancytail(p, 0.294, -0.576, 1, 1)
    motion("Goldfish_1", "y", [-26, 23])
    liquid_round(
        "Water",
        0.962,
        0.543,
        "G34bcdb",
        0.71,
        0.044,
        profile=[
            (0.466, 0.21),
            (0.587, 0.347),
            (0.656, 0.531),
            (0.65, 0.642),
            (0.61, 0.814),
        ],
    )
    note(clearance=["Goldfish_1", "Tail_1"])
    edit(
        "Revolved a thin returning lip and a separate glass foot around a prize fantail. Added pebbles, folded grass, bubbles and a rippling waterline. The fish can turn within the bowl and swish its tail"
    )


def wax_lamp():
    # Copper pedestal with a perforated shade above a turned wood band.
    turned(
        O,
        [
            (0.249, 0),
            (0.342, 0.011),
            (0.353, 0.036),
            (0.349, 0.067),
            (0.314, 0.097),
            (0.225, 0.276),
            (0.221, 0.343),
            (0.337, 0.53),
            (0.362, 0.566),
            (0.342, 0.592),
        ],
        "M37445f",
        30,
    )
    for r, z, c in [
        (0.331, 0.083, brass),
        (0.227, 0.302, copper),
        (0.353, 0.531, brass),
        (0.35, 0.562, gun),
    ]:
        ring((0, 0, z), r, 0.014, c, Z, n=26, k=6)
    turned(
        O, [(0.243, 0.244), (0.229, 0.278), (0.225, 0.33), (0.246, 0.37)], walnut, 28
    )
    for j in range(28):
        with at(rot=(0, 0, T * j / 28)):
            with at((0.286, 0, 0.437), rot=(0, -0.498, 0)):
                box(O, (0.023, 0.033, 0.046), lamp, 0.009)
    disk((0, -0.24, 0.314), 0.049, 0.041, brass)
    disk((0, -0.271, 0.314), 0.032, 0.047, cherry)
    turned(
        O,
        [
            (0.341, 0.568),
            (0.36, 0.646),
            (0.369, 0.704),
            (0.351, 0.842),
            (0.207, 1.528),
            (0.175, 1.617),
            (0.175, 1.691),
        ],
        "Gac88ed",
        32,
    )
    lathe(
        O,
        [(0.175, 1.591), (0.184, 1.62), (0.157, 1.821), (0.14, 1.855), (0.098, 1.873)],
        "M38425c",
        24,
    )
    ring((0, 0, 1.644), 0.181, 0.011, copper, n=24)
    turned(
        O,
        [
            (0.13, 0.56),
            (0.302, 0.604),
            (0.317, 0.645),
            (0.244, 0.679),
            (0.192, 0.724),
            (0.102, 0.748),
        ],
        "Lff6631",
        18,
        lambda a, r, h, k: (r * cos(a), r * sin(a), h + 0.024 * sin(k * 0.7 + a * 3)),
    )
    for j, (x, y, z, r) in enumerate(
        [
            (0.074, -0.036, 0.786, 0.13),
            (-0.135, 0.017, 0.89, 0.092),
            (0.05, 0.103, 1.057, 0.132),
            (0.069, -0.101, 1.246, 0.093),
            (-0.072, 0.011, 1.376, 0.097),
            (0.025, 0.057, 1.552, 0.074),
        ]
    ):
        key = "Bubble_" + str(j)
        with part(key, (x, y, z)):
            with at((x, y, z), rot=(0.111 * j, 0.153 * sin(5 * j), j * 0.881), scale=r):
                turned(
                    O,
                    [
                        (0.17, -1.222),
                        (0.679, -1.062),
                        (0.886, -0.833),
                        (1, -0.194),
                        (0.961, 0.384),
                        (0.741, 0.847),
                        (0.614, 1.037),
                        (0.181, 1.236),
                    ],
                    "Lfd774b",
                    15,
                    lambda a, w, h, k: (
                        cos(a) * w + 0.177 * h * h,
                        w * sin(a) + 0.11 * cos(4 * a) * w,
                        h,
                    ),
                    lambda a, w, h, k: mix(
                        ["c3104e", "fc4621", "e41643"][j % 3], "ffcf44", 0.45 + 0.34 * h
                    ),
                )
        motion(key, "y", [-0.046, 0.031], "slide")
    tube(
        [
            (0, 0.276, 0.051),
            (0.052, 0.399, 0.054),
            (0.289, 0.468, 0.026),
            (0.463, 0.353, 0.018),
            (0.495, 0.154, 0.018),
        ],
        0.017,
        rubber,
        8,
    )
    box((0.495, 0.104, 0.0345), (0.098, 0.147, 0.069), iron, 0.013)
    for x in [-0.026, 0.026]:
        box((0.495 + x, 0, 0.031), (0.012, 0.074, 0.021), steel, 0.002)
    edit(
        "Graded six luminous, off-axis wax lobes between plum and citrus. Separated each drop for posing and vented the two-tone pedestal above an inset switch and trailing plug"
    )


def bath_duck(large=False):
    # Forward is -Y. A pushed-out keel leaves room for the tail tuft.
    gold0 = gloss("ffcb25")
    turned(
        O,
        [
            (0.097, -0.056),
            (0.158, -0.031),
            (0.189, 0.012),
            (0.18, 0.061),
            (0.141, 0.093),
            (0.091, 0.119),
        ],
        gold0,
        36 if large else 18,
        lambda a, r, z, j: (
            r * cos(a) * 0.882,
            r * sin(a) * 1.23 + 0.026,
            z + 0.083 * max(0, sin(a)) ** 8 * (j / 6),
        ),
    )
    for s in sides:
        ell(
            (0.128 * s, 0.068, 0.055),
            (0.048, 0.119, 0.064),
            gloss("f4ab16"),
            (0.19, 0, 0),
            n=21 if large else 12,
        )
        for j in range(3):
            ell(
                (s * 0.158, 0.109 - j * 0.036, 0.07 - j * 0.016),
                (0.017, 0.043, 0.012),
                gloss("ffe35c"),
                (0.18, 0, 0),
                n=13 if large else 7,
                m=8 if large else 4,
            )
    ell(
        (0, -0.098, 0.161),
        (0.136, 0.142, 0.133),
        gold0,
        n=35 if large else 17,
        m=21 if large else 12,
    )
    for s in sides:
        ell(
            (s * 0.079, -0.206, 0.201), (0.023, 0.019, 0.029), eye, n=18 if large else 9
        )
        ell((s * 0.084, -0.221, 0.21), 0.006, white, n=7)
    ell(
        (0, -0.237, 0.153),
        (0.092, 0.082, 0.032),
        gloss("f89a24"),
        (0.037, 0, 0),
        n=25 if large else 15,
    )
    ell(
        (0, -0.225, 0.132),
        (0.082, 0.081, 0.022),
        gloss("e65a1c"),
        (-0.083, 0, 0),
        n=24 if large else 14,
    )
    for s in sides:
        ell((s * 0.039, -0.276, 0.179), 0.006, umber, n=7)


def roll_top():
    for x in [-0.642, 0.642]:
        for s in sides:
            with at((x, 0.351 * s, 0), scale=(1, s, 1)):
                ell((0, 0.067, 0.061), (0.07, 0.071, 0.061), brass, n=11)
                turned(
                    O,
                    [
                        (0.061, 0.041),
                        (0.041, 0.117),
                        (0.053, 0.162),
                        (0.088, 0.224),
                        (0.141, 0.267),
                    ],
                    brass,
                    12,
                    lambda a, w, h, k: (w * cos(a), w * sin(a) + 0.093 - 0.518 * h, h),
                )
                for q in [-0.044, 0, 0.044]:
                    ell(
                        (q, 0.095, 0.052), (0.028, 0.054, 0.05), gilt, (0.29, 0, 0), n=8
                    )
    profile = [
        (0.185, 1.403, 0.762),
        (0.226, 1.599, 0.839),
        (0.384, 1.803, 0.968),
        (0.714, 2.016, 1.162),
        (0.793, 2.083, 1.229),
        (0.824, 2.078, 1.225),
        (0.851, 2.041, 1.16),
        (0.827, 1.96, 1.074),
        (0.716, 1.884, 1.004),
        (0.42, 1.604, 0.881),
        (0.302, 1.403, 0.691),
    ]

    def tub(z, w, d):
        return [
            (w * 0.5 * x, d * 0.5 * y, z + 0.223 * max(0, -x) ** 3 * (z / 0.84) ** 1.7)
            for x, y in circle(36)
        ]

    skin([tub(*profile[j]) for j in range(len(profile))], gloss("fffaed"))
    tube(tub(0.818, 2.069, 1.203), 0.019, "a9ded7", n=6, loop=True)
    with at((0.754, 0, 0.581)):
        for s in sides:
            cyl((0, s * 0.148, 0.217), 0.031, 0.491, chrome, n=14)
            cyl((0, s * 0.149, 0.484), 0.049, 0.069, steel, n=12)
            cyl((0, s * 0.147, 0.53), 0.021, 0.048, brass, n=10)
            for t in [0, pi / 2]:
                with at((0, s * 0.147, 0.558), rot=(0, 0, t)):
                    cyl(O, 0.015, 0.149, chrome, X, n=10)
            disk((0, s * 0.148, 0.579), 0.024, 0.014, blue if s > 0 else red, Z, n=9)
        cyl((0, 0, 0.462), 0.029, 0.324, chrome, Y, n=14)
        tube(
            [
                (0, 0, 0.46),
                (0, 0, 0.614),
                (-0.021, 0, 0.646),
                (-0.061, 0, 0.655),
                (-0.114, 0, 0.652),
                (-0.154, 0, 0.622),
                (-0.17, 0, 0.564),
            ],
            0.028,
            chrome,
            12,
        )
        cyl((-0.17, 0, 0.545), 0.041, 0.053, gun, n=12)
    with at(scale=(1, 0.526, 1)):
        turned(
            O,
            [
                (0.79, 0.463),
                (0.877, 0.639),
                (0.888, 0.707),
                (0.796, 0.725),
                (0.528, 0.712),
                (0.25, 0.718),
            ],
            "W42cad7",
            36,
        )
    with part("Duck", (-0.147, -0.034, 0.72)), at(
        (-0.147, -0.034, 0.72), rot=(0, 0, 0.556)
    ):
        bath_duck()
    motion("Duck", "y", [-42, 57])
    for j in range(77):
        t = j * 2.4
        r = 0.698 + 0.153 * sin(j * 3.17)
        x = r * cos(t)
        y = 0.511 * r * sin(t)
        if x > 0.637:
            continue
        z = 0.717 + 0.014 * sin(4 * t)
        rad = rng().uniform(0.021, 0.082)
        ell((x, y, z), rad, gloss("e9f8fa" if j % 4 else "c8efee"), n=8, m=5)
        if j % 5 == 0:
            air_bead((x, y, z + rad), 0.042)
    edit(
        "Rolled a porcelain lip up a curved slipper bath with four brass claw feet. Installed a bridge tap with cross handles and hot and cold spots, foamed the waterline and posed a separate floating bath duck"
    )
