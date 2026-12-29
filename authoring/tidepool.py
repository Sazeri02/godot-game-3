"""Estuary and reef wildlife. Swimming rigs use +Z as forward in Godot."""

from pelt import *
from thicket import flews


def sail(leading, trailing, light, shade, thickness=0.006, rays=0, vein="ffd474", n=11):
    """Lenticular blade between two independently drawn curves. Raised rays
    start at the root and share the taper, including along a forked tail."""
    a = bez(leading, n)
    b = bez(trailing, n)
    spine = [(x + y) * 0.5 for x, y in zip(a, b)]
    rows = []
    cols = []
    for j, (p, q) in enumerate(zip(a, b)):
        t = j / n
        v = (spine[min(n, j + 1)] - spine[max(0, j - 1)]).normalized()
        r = (q - p).normalized()
        d = v.cross(r).normalized()
        w = thickness * (0.21 + 0.723 * (1 - t) ** 0.611)
        center = (p + q) * 0.5
        tor = []
        for i in range(12):
            u = i * T / 12
            x = cos(u)
            tor.append(center + (q - p) * 0.5 * x + d * w * signedpow(sin(u), 0.82))
            cols.append(pigment(tint(shade, light, t * 0.839 + 0.244 * x * x))[1])
        rows.append(tor)
    obj = source.model.active
    start = len(obj.v)
    skin(rows, shade)
    obj.c[start:] = cols + cols[:12] + cols[-12:]
    for j in range(rays):
        f = (j + 0.41) / (rays - 0.16)
        path = [p.lerp(q, f) for p, q in zip(a, b)]
        rr = [thickness * (0.251 + 0.821 * (1 - i / n) ** 0.611) for i in range(n + 1)]
        flute(
            path,
            rr,
            vein,
            n=6,
            colors=[tint(shade, vein, 0.321 + 0.629 * i / n) for i in range(n + 1)],
        )


def fish_eyes(*args, **kwargs):
    eyeset(*args, **kwargs)
    # Fish do not have eyelids. Retain the separate, aimable sight line.
    del source.model.info["blinks"]


def comet():
    orange = "f5701d"
    gold = "ffb839"
    scarlet = "da3b1d"
    bone0 = "fff6cd"
    art = Print("fff0c8", 384, 256, aa=3)
    art.fill(
        orange,
        round_loop(
            [
                (0, 32),
                (11, 37),
                (29, 26),
                (47, 31),
                (57, 44),
                (76, 39),
                (91, 48),
                (100, 36),
                (101, 104),
                (-1, 104),
            ],
            6.31,
        ),
    )
    art.fill(
        scarlet,
        round_loop(
            [
                (-2, 95),
                (17, 62),
                (31, 65),
                (44, 41),
                (51, 58),
                (39, 84),
                (68, 79),
                (74, 112),
                (-1, 112),
            ],
            5.347,
        ),
    )
    art.fill(
        "e75116",
        round_loop([(62, 95), (84, 83), (98, 53), (78, 48), (69, 66), (59, 71)], 6.641),
    )
    art.fill(
        bone0,
        round_loop(
            [
                (39, 105),
                (41, 97),
                (53, 81),
                (45, 65),
                (54, 53),
                (66, 48),
                (59, 79),
                (64, 89),
                (70, 101),
            ],
            4.71,
        ),
    )
    for j in range(6):
        for k in range(7):
            x = 37 + 6.71 * k + 3.5 * (j % 2)
            z = 39 + j * 7.8
            art.line(
                "ffbd50",
                0.881,
                (x - 2.83, z - 4.36),
                (x, z - 2.42),
                (x + 0.66, z),
                (x, z + 2.572),
                (x - 2.56, z + 4.356),
            )
    barrel(
        [
            (-0.156, 0.019, 0.016, -0.006),
            (-0.143, 0.041, 0.039, -0.005),
            (-0.117, 0.057, 0.06, 0.002),
            (-0.087, 0.069, 0.074, 0.007),
            (-0.036, 0.071, 0.087, 0.006),
            (0.027, 0.063, 0.078, 0.004),
            (0.062, 0.042, 0.061, 0.005),
            (0.099, 0.024, 0.032, 0.006),
            (0.137, 0.017, 0.019, 0.009),
            (0.157, 0.014, 0.014, 0.012),
        ],
        orange,
        24,
        paint=lambda p, i, a: (0.051 + 2.938 * (p.y + 0.156), 0.484 - 0.43 * sin(a)),
    )
    face = probe()
    fish_eyes(
        face,
        0.053,
        0.017,
        0.023,
        "cd5c0c",
        h=1.051,
        yaw=1.17,
        sclera=0.172,
        pupil=0.775,
    )
    with limb("Mouth", (0, -0.141, -0.009), "x", [-6, 14]):
        disk((0, -0.158, -0.008), 0.019, 0.013, "792631", n=16)
        with at((0, -0.161, -0.008), (0.151, 0, 0), (1, 0.834, 0.867)):
            ring(O, 0.019, 0.006, "ff9a4e", axis=Y, n=16, k=7)
    for s in sides:
        brush(
            [
                (0.055 * s, -0.094, 0.055),
                (0.072 * s, -0.075, 0.042),
                (0.082 * s, -0.057, 0.022),
                (0.072 * s, -0.069, -0.04),
                (0.046 * s, -0.113, -0.036),
            ],
            0.0027,
            "ec7225",
            k=9,
        )
        with limb(
            "Fin" + sign(s),
            (0.057 * s, -0.061, -0.019),
            "y",
            [-24, 11] if s == 1 else [-11, 24],
        ):
            sail(
                [
                    (0.048 * s, -0.061, -0.021),
                    (0.116 * s, -0.068, -0.041),
                    (0.138 * s, 0.044, -0.049),
                ],
                [
                    (0.059 * s, -0.056, -0.012),
                    (0.102 * s, 0.012, -0.035),
                    (0.128 * s, 0.053, -0.035),
                ],
                bone0,
                orange,
                0.004,
                3,
            )
        sail(
            [
                (0.033 * s, 0.006, -0.054),
                (0.059 * s, 0.031, -0.106),
                (0.054 * s, 0.105, -0.124),
            ],
            [
                (0.025 * s, 0.043, -0.045),
                (0.053 * s, 0.077, -0.059),
                (0.047 * s, 0.109, -0.112),
            ],
            bone0,
            orange,
            0.003,
            2,
        )
    sail(
        [(0, -0.072, 0.059), (0.014, -0.067, 0.164), (0.023, 0.096, 0.166)],
        [(0, 0.071, 0.032), (0.019, 0.109, 0.077), (0.017, 0.106, 0.124)],
        gold,
        scarlet,
        0.006,
        5,
    )
    with limb("Tail", (0, 0.112, 0.009), "y", [-33, 33]):
        for s in sides:
            sail(
                [
                    (0.0, 0.106, 0.008),
                    (-0.014 * s, 0.178, 0.062 * s + 0.006),
                    (-0.016 * s, 0.266, 0.166 * s + 0.018),
                    (0.017 * s, 0.359, 0.156 * s + 0.017),
                ],
                [
                    (0.012 * s, 0.123, 0.018),
                    (0.047 * s, 0.178, -0.047 * s + 0.009),
                    (0.079 * s, 0.318, 0.012 * s + 0.013),
                    (0.036 * s, 0.349, 0.122 * s + 0.014),
                ],
                bone0,
                orange,
                0.0063,
                5,
                vein="ffbe52",
                n=13,
            )
    bounds_body((0, -0.018, 0.006), (0.127, 0.262, 0.131))
    note(
        ground=0,
        swimmer=True,
        tank=dict(id=303, scales=[0.561, 0.702, 0.588], angles=[41, 49, 42]),
    )
    rhythm(
        Mouth=(8, 2, 0.111, 4),
        Tail=(27, 1, 0.084),
        Fin_L=(14, 1, 0.555, 5),
        Fin_R=(-14, 1, 0.316, -5),
    )
    edit(
        "Glaze a long red and ivory body with broken rows of gold scales. Thread the streaming twin tail with tapered rays, cup both side fins and open the round lip above an inset dark mouth."
    )


def fluke(s, whale=False):
    # The shark's upper lobe extends past the lower one. The paired flukes
    # of the dolphin work across the spine instead.
    if whale:
        return sail(
            [
                (s * 0.032, 1.418, 0.029),
                (s * 0.19, 1.396, 0.064),
                (s * 0.438, 1.577, 0.022),
                (s * 0.614, 1.702, 0.082),
            ],
            [
                (s * 0.004, 1.691, 0.047),
                (s * 0.262, 1.517, 0.019),
                (s * 0.402, 1.697, 0.002),
                (s * 0.595, 1.714, 0.079),
            ],
            "76bcca",
            "408fae",
            0.064,
        )
    dark = "374763"
    if s == 1:
        sail(
            [
                (0, 1.243, 0.05),
                (0, 1.411, 0.228),
                (0.022, 1.481, 0.623),
                (0.027, 1.909, 0.761),
            ],
            [
                (0, 1.538, 0.018),
                (0.016, 1.676, 0.147),
                (0.014, 1.658, 0.482),
                (0.027, 1.914, 0.728),
            ],
            "495e77",
            dark,
            0.069,
            n=15,
        )
        sail(
            [(0.014, 1.709, 0.594), (0.014, 1.798, 0.573), (0.034, 1.816, 0.541)],
            [(0.011, 1.689, 0.554), (0.014, 1.703, 0.481), (0.019, 1.827, 0.541)],
            "48617d",
            dark,
            0.021,
        )
    else:
        sail(
            [
                (0, 1.269, 0.04),
                (-0.026, 1.319, -0.148),
                (-0.066, 1.426, -0.452),
                (-0.067, 1.624, -0.526),
            ],
            [
                (0, 1.551, 0.049),
                (-0.02, 1.553, -0.162),
                (-0.025, 1.488, -0.226),
                (-0.062, 1.631, -0.506),
            ],
            "758699",
            dark,
            0.066,
            n=13,
        )


def reef_shark():
    slate = "45637c"
    milk = "f5ebd3"
    dusk = "263a50"
    barrel(
        [
            (-1.184, 0.047, 0.042, -0.009),
            (-1.147, 0.163, 0.096, -0.027),
            (-1.049, 0.248, 0.161, -0.037),
            (-0.886, 0.323, 0.218, -0.043),
            (-0.733, 0.349, 0.274, -0.034),
            (-0.529, 0.362, 0.317, -0.021),
            (-0.29, 0.376, 0.349, -0.011),
            (-0.105, 0.377, 0.36, -0.011),
            (0.176, 0.334, 0.316, -0.019),
            (0.414, 0.268, 0.245, -0.024),
            (0.662, 0.177, 0.179, -0.014),
            (0.856, 0.121, 0.127, -0.021),
            (0.941, 0.071, 0.091, -0.038),
        ],
        slate,
        n=28,
        q=0.967,
        shade=lambda p, i, a: tint(
            tint(slate, dusk, -0.746 * sin(a)),
            milk,
            (sin(a) - 0.275 - 0.154 * sin(6 * p.y)) * 7.412,
        ),
    )
    face = probe()
    for s in sides:
        stroke(
            face,
            [(0.159 * s, 0.021), (0.254 * s, 0.089), (0.302 * s, 0.035)],
            0.012,
            dusk,
        )
        # Five gill slits follow the shoulder contour in measured sections.
        for j in range(5):
            y = -0.637 + 0.047 * j
            x = 0.362 + (j - 2) * 0.0031
            pts = []
            for k in range(7):
                z = 0.036 - 0.029 * k
                hit, n = face((1.6 * s, y + 0.026 * sin(k * P / 6), z), (-s, 0, 0))
                pts.append(hit)
            flute(pts, [0.004, 0.009, 0.011, 0.01, 0.009, 0.007, 0.003], dusk, n=6)
        oval_form(
            decal(face, s * 0.126, -0.034),
            (0.027, 0.012, 0.013),
            dusk,
            (0.073, 0.068 * s, 0.341 * s),
            n=9,
        )
    fish_eyes(
        face,
        0.278,
        0.006,
        0.057,
        "a87e39",
        h=1.05,
        pupil=0.722,
        sclera=0.086,
        yaw=0.925,
        sink=0.231,
    )
    # Lay a crescent of gum and a staggered row of enamel directly onto the snout.
    pts = []
    for k in range(20):
        u = 2 * k / 19 - 1
        pts.append(decal(face, 0.269 * u, -0.146 + 0.043 * u * u, 0.002))
    flute(
        pts,
        [0.005 + 0.031 * sin(j * P / 19) ** 0.676 for j in range(20)],
        "3e2630",
        right=Z,
        n=9,
    )
    for j in range(11):
        u = (j - 5) / 5.53
        z = -0.146 + 0.043 * u * u
        p = decal(face, 0.258 * u, z, 0.029)
        stick(
            p + V((0, 0.002, 0.029 - 0.009 * u * u)),
            p + V((0, -0.015, -0.017)),
            0.019,
            "fff4de",
            0.002,
            n=7,
        )
    sail(
        [
            (0, -0.233, 0.254),
            (-0.032, -0.032, 0.471),
            (-0.073, -0.018, 0.753),
            (-0.035, 0.36, 0.864),
        ],
        [
            (0, 0.214, 0.213),
            (-0.039, 0.334, 0.288),
            (-0.081, 0.146, 0.657),
            (-0.035, 0.35, 0.841),
        ],
        "1f2938",
        slate,
        0.094,
        n=16,
    )
    sail(
        [(0, 0.46, 0.145), (0, 0.631, 0.298), (0, 0.771, 0.317)],
        [(0, 0.689, 0.067), (0, 0.693, 0.142), (0, 0.762, 0.306)],
        "3e4759",
        slate,
        0.056,
    )
    for s in sides:
        with limb("Flipper" + sign(s), (0.286 * s, -0.366, -0.131), "z", [-16, 16]):
            sail(
                [
                    (0.179 * s, -0.54, -0.136),
                    (0.472 * s, -0.337, -0.146),
                    (0.702 * s, -0.23, -0.382),
                    (0.966 * s, 0.038, -0.48),
                ],
                [
                    (0.217 * s, -0.092, -0.119),
                    (0.476 * s, -0.076, -0.166),
                    (0.617 * s, -0.044, -0.291),
                    (0.948 * s, 0.049, -0.465),
                ],
                "212f45",
                slate,
                0.081,
                n=12,
            )
        sail(
            [
                (0.145 * s, 0.389, -0.158),
                (0.298 * s, 0.51, -0.21),
                (0.311 * s, 0.726, -0.264),
            ],
            [
                (0.111 * s, 0.574, -0.122),
                (0.261 * s, 0.64, -0.188),
                (0.296 * s, 0.731, -0.261),
            ],
            "b7d2d5",
            slate,
            0.041,
        )
    with limb("Peduncle", (0, 0.657, -0.023), "y", [-14, 14]):
        barrel(
            [
                (0.558, 0.149, 0.144, -0.004),
                (0.696, 0.164, 0.161, -0.016),
                (0.873, 0.126, 0.126, -0.014),
                (1.039, 0.089, 0.109, -0.038),
                (1.149, 0.071, 0.094, -0.031),
                (1.318, 0.071, 0.093, 0.008),
                (1.426, 0.043, 0.061, 0.027),
            ],
            slate,
            18,
            shade=lambda p, i, a: tint(slate, milk, (sin(a) - 0.4) * 2.4),
        )
        with limb("Flukes", (0, 1.197, 0.014), "y", [-29, 29]):
            for s in sides:
                fluke(s)
    bounds_body((0, -0.211, -0.002), (0.641, 1.491, 0.521))
    bounds_body((0, 0.843, -0.022), (0.241, 0.544, 0.239), key="Peduncle")
    rhythm(
        Peduncle=(12, 1),
        Flukes=(23, 1, -0.183),
        Flipper_L=(7, 1, -0.12),
        Flipper_R=(-7, 1, 0.24),
    )
    note(ground=0, swimmer=True, waterline=0.324)
    edit(
        "Bend a blacktip profile through two lateral joints. Cut five slits behind each eye, separate the teeth and let the swept pectoral fins bank independently of the tall dorsal blade."
    )


def disc_sucker(center, normal, w):
    n = V(normal).normalized()
    ray = n.orthogonal().normalized()
    path = [center + n * z * w for z in (-0.42, 0.134, 0.341, 0.391, 0.352, 0.21)]
    flute(
        path,
        [w * k for k in (0.58, 0.915, 1, 0.797, 0.623, 0.428)],
        "ec8e81",
        right=ray,
        n=8,
        colors=["d37877", "eaa28c", "ffd4ac", "ffdfb3", "ed9d8c", "b6525c"],
    )


def octopus():
    red = "c84650"
    pink = "ed8175"
    dark = "923656"
    freckles = "ffae80"
    sections(
        [
            (0.063, 0.126, 0.131),
            (0.127, 0.216, 0.186),
            (0.193, 0.237, 0.208),
            (0.269, 0.194, 0.166),
            (0.382, 0.244, 0.221, -0.033),
            (0.471, 0.275, 0.232, -0.043),
            (0.56, 0.29, 0.252, -0.004),
            (0.689, 0.296, 0.271, 0.042),
            (0.798, 0.245, 0.213, 0.078),
            (0.879, 0.155, 0.151, 0.109),
            (0.905, 0.06, 0.079, 0.109),
        ],
        red,
        n=26,
        q=0.941,
        shade=lambda p, i, a: tint(
            tint(red, pink, 0.617 - p.z * 0.571),
            dark,
            0.717 * (p.z - 0.449) + 0.099 * sin(a),
        ),
    )
    f = probe()
    for s in sides:
        oval_form((0.188 * s, -0.161, 0.447), (0.106, 0.11, 0.113), red, n=15)
        for j, (x, z, r) in enumerate(
            [
                (0.072, 0.731, 0.023),
                (0.161, 0.697, 0.033),
                (0.213, 0.652, 0.017),
                (0.212, 0.758, 0.021),
                (0.194, 0.619, 0.013),
            ]
        ):
            p = decal(f, x * s, z)
            ell(p, (r, 0.01, r * 1.037), freckles, (-0.319, 0, 0.593 * s), n=10)
    f = probe()
    eyeset(
        f,
        0.173,
        0.459,
        0.071,
        "6d3932",
        sclera=0.19,
        h=1.09,
        yaw=0.448,
        gaze=(-0.052, 0),
    )
    for s in sides:
        stroke(
            f, [(s * 0.104, 0.543), (0.17 * s, 0.61), (0.236 * s, 0.53)], 0.011, dark
        )
        stroke(
            f,
            [(s * 0.18, 0.373), (0.211 * s, 0.377), (0.222 * s, 0.399)],
            0.016,
            "f7937f",
        )
    with limb("Siphon", (0, -0.172, 0.334), "x", [-16, 14]):
        barrel(
            [
                (-0.323, 0.054, 0.051, 0.321),
                (-0.298, 0.057, 0.054, 0.327),
                (-0.266, 0.073, 0.061, 0.337),
                (-0.191, 0.095, 0.079, 0.35),
            ],
            pink,
            16,
        )
        ring((0, -0.323, 0.321), 0.053, 0.015, "ef8076", Y, n=18, k=7)
        disk((0, -0.327, 0.321), 0.047, 0.012, "682138", n=16)
    tracks = {"Siphon": (11, 2, 0.312)}
    for k in range(8):
        name = "Arm_" + str(k + 1)
        with at(rot=(0, 0, k * P / 4 + P / 8)):
            # The curl is open on the front arms. Two at the side are raised.
            high = [0.178, 0.443, 0.303, 0.191, 0.231, 0.316, 0.462, 0.145][k]
            s = 1 if k % 2 == 0 else -1
            first = bez(
                [
                    (0, -0.094, 0.196),
                    (-s * 0.063, -0.237, 0.113),
                    (-s * 0.066, -0.34, 0.096),
                    (0.021 * s, -0.547, 0.099),
                ],
                8,
            )
            end = bez(
                [
                    first[-1],
                    (0.104 * s, -0.742, 0.104),
                    (0.23 * s, -0.814, high),
                    (0.132 * s, -0.712, high + 0.099),
                    (0.067 * s, -0.668, high + 0.043),
                ],
                9,
            )
            path = first + end[1:]
            r = [
                0.114,
                0.12,
                0.118,
                0.11,
                0.099,
                0.092,
                0.089,
                0.086,
                0.08,
                0.074,
                0.07,
                0.061,
                0.054,
                0.047,
                0.038,
                0.028,
                0.02,
                0.009,
            ]
            with limb(name, path[1], "y", [-9, 9]):
                flute(
                    path,
                    r,
                    red,
                    n=11,
                    colors=lambda j, a: tint(
                        tint(dark, red, 0.324 + j * 0.052),
                        pink,
                        (-sin(a) - 0.116) * 1.85,
                    ),
                )
                for j in range(4, 16, 2):
                    tangent = (path[j + 1] - path[j - 1]).normalized()
                    across = tangent.cross(X).normalized()
                    towards = V((0.293 * s, -0.27, -1.0))
                    if j > 8:
                        towards = V((0.33 * s, -0.59, 0.031))
                    normal = (towards - tangent * towards.dot(tangent)).normalized()
                    if normal.length < 0.9:
                        normal = across
                    disc_sucker(path[j] + normal * r[j] * 0.953, normal, r[j] * 0.453)
                socket("Curl" + str(k + 1), path[-1])
            tracks[name] = (6.2, 1, 0.117 * k)
    bounds_body((0, 0.012, 0.493), (0.456, 0.46, 0.697))
    rhythm(**tracks)
    edit(
        "Curl eight arms at staggered heights around the mantle with a travelling wave and forty-eight inset suckers. Sweep coral freckles across the brow and let the siphon pulse independently."
    )


def tortoise_shell():
    art = Print("563c2c", 512, 512, aa=2)

    def scutum(points, palette):
        mid = sum((V(p) for p in points), V((0, 0))) / len(points)
        for j, (size, col) in enumerate(
            zip([0.96, 0.869, 0.751, 0.607, 0.481, 0.311], palette)
        ):
            poly0 = [mid.lerp(V(p), size) for p in points]
            art.fill(col, round_loop(poly0, 0.98 * size))

    for j in range(5):
        y = 19 + j * 15.82
        w = [9.24, 14.4, 15.611, 14.03, 8.923][j]
        scutum(
            [
                (50 - w, y - 5.24),
                (50, y - 10.56),
                (50 + w, y - 5.24),
                (50 + w, y + 5.23),
                (50, y + 10.46),
                (50 - w, y + 5.23),
            ],
            ["b99754", "7f5c30", "836136", "a77938", "b4924c", "c6984d"],
        )
    for s in sides:
        for j in range(4):
            y = 27.1 + j * 15.821
            w = 35.214 - 1.971 * (j - 1.5) ** 2
            u = [8.048, 13.214, 14.632, 11.884][j]
            a = [
                (u, y - 13.31),
                (w - 5, y - 11.49),
                (w + 1.231, y - 3.64),
                (w - 0.222, y + 7.171),
                (u + 0.249, y + 9.866),
                (u + 3.871, y - 2.71),
            ]
            scutum(
                [(50 + s * x, z) for x, z in a],
                ["c5a15c", "675436", "6d6939", "717739", "749251", "817539"],
            )
    for i in range(24):
        a = i * T / 24

        def pos(t, r):
            return 50 + r * cos(t), 50 + 1.087 * r * sin(t)

        path = [
            pos(a - 0.126, 44),
            pos(a - 0.113, 36),
            pos(a, 35.11),
            pos(a + 0.113, 36),
            pos(a + 0.126, 44),
            pos(a, 46.52),
        ]
        scutum(path, ["e6b958", "817230", "8a722f", "a17d3a", "bd9843", "cc9b45"])
    # Colour follows the ventral and dorsal curves, with a softly scalloped lip.
    sections(
        [
            (0.071, 0.231, 0.294),
            (0.084, 0.336, 0.41),
            (0.121, 0.388, 0.461),
            (0.146, 0.387, 0.46),
            (0.179, 0.343, 0.412),
        ],
        "e9bf6c",
        n=31,
        q=0.961,
        shade=lambda p, i, a: tint(
            "f8d886", "a0753a", 0.311 * sin(9 * a) + 0.747 * (i == 4)
        ),
    )
    sections(
        [
            (0.129, 0.361, 0.454),
            (0.151, 0.414, 0.493),
            (0.169, 0.415, 0.5),
            (0.196, 0.383, 0.471),
            (0.238, 0.359, 0.448),
            (0.304, 0.323, 0.397),
            (0.371, 0.244, 0.307),
            (0.409, 0.172, 0.211),
            (0.435, 0.101, 0.119),
            (0.442, 0.033, 0.043),
        ],
        "998d39",
        n=36,
        q=0.951,
        warp=lambda p, i, a: (
            p.x * (1 - 0.088 * p.y),
            p.y,
            p.z + 0.013 * cos(12 * a) * max(0, (5 - i) * 0.2),
        ),
        paint=lambda p, i, a: (0.5 + 1.046 * p.x, 0.485 + 0.926 * p.y),
    )


def sea_turtle():
    sea = "408775"
    light = "aed58e"
    cream0 = "f1dfa9"
    tortoise_shell()
    lock(
        [(0, 0.316, 0.121), (0, 0.491, 0.069), (-0.054, 0.578, 0.109)],
        0.062,
        sea,
        0.713,
    )
    for s in sides:
        with limb("Front" + sign(s), (0.281 * s, -0.254, 0.142), "z", [-36, 29]):
            path = bez(
                [
                    (0.176 * s, -0.205, 0.136),
                    (0.469 * s, -0.33, 0.166),
                    (0.638 * s, -0.451, 0.097),
                    (0.798 * s, -0.192, 0.054),
                    (0.766 * s, 0.016, 0.06),
                ],
                12,
            )
            w = [
                0.04,
                0.071,
                0.103,
                0.114,
                0.134,
                0.131,
                0.136,
                0.127,
                0.114,
                0.102,
                0.081,
                0.051,
                0.012,
            ]
            flute(
                path,
                w,
                sea,
                [z * 0.419 for z in w],
                right=Y,
                n=12,
                q=0.818,
                colors=lambda j, a: tint(sea, light, (-s * sin(a) + 0.09) * 2.46),
            )
            skin0 = probe()
            for j in range(4, 11):
                pos = path[j]
                for d in ([-1, 1] if j < 9 else [0]):
                    x, y = pos.x + s * d * 0.023, pos.y + 0.035 * d
                    hit, normal = skin0((x, y, 0.55), (0, 0, -1))
                    if hit:
                        r = spread(0.008, 0.022)
                        oval_form(
                            hit - normal * 0.003,
                            (r, r * 1.23, 0.0047),
                            tint(sea, light, spread(0.28, 0.74)),
                            normal.to_track_quat("Z", "Y").to_matrix(),
                            n=8,
                            m=4,
                        )
        with limb("Back" + sign(s), (0.159 * s, 0.251, 0.127), "x", [-23, 23]):
            sail(
                [
                    (0.129 * s, 0.221, 0.126),
                    (0.151 * s, 0.544, 0.056),
                    (0.318 * s, 0.602, 0.069),
                ],
                [
                    (0.233 * s, 0.17, 0.151),
                    (0.471 * s, 0.421, 0.053),
                    (0.39 * s, 0.565, 0.061),
                ],
                light,
                sea,
                0.076,
            )
    with resthead((0, -0.531, 0.27), (0, -0.381, 0.166), (0.164, -0.063, 0.19), arc=26):
        flute(
            [
                (0, 0.266, -0.121),
                (0, 0.16, -0.118),
                (0, 0.049, -0.076),
                (0, -0.033, -0.027),
            ],
            [0.117, 0.121, 0.102, 0.082],
            sea,
            n=15,
            colors=lambda j, a: tint(sea, cream0, max(0, -sin(a)) * 1.217),
        )
        sections(
            [
                (-0.133, 0.066, 0.096, -0.03),
                (-0.111, 0.113, 0.146, -0.039),
                (-0.072, 0.141, 0.171, -0.023),
                (-0.033, 0.15, 0.183, -0.021),
                (0.022, 0.156, 0.174),
                (0.077, 0.136, 0.132, 0.027),
                (0.141, 0.08, 0.078, 0.044),
                (0.159, 0.042, 0.042, 0.051),
            ],
            sea,
            n=26,
            q=0.913,
            shade=lambda p, i, a: tint(sea, cream0, (-p.z - 0.032) * 24),
        )
        f = probe()
        for s in sides:
            for x, z, r in [
                (0.034, 0.077, 0.021),
                (0.079, 0.083, 0.017),
                (0.101, 0.052, 0.012),
                (0.061, 0.043, 0.015),
                (0.031, 0.018, 0.019),
                (0.018, 0.113, 0.015),
            ]:
                oval_form(
                    decal(f, x * s, z, -0.004),
                    (r, 0.012, r * 0.827),
                    "79af77",
                    (0.34, 0, 0.428 * s),
                    n=8,
                    m=5,
                )
            oval_form(
                decal(f, 0.039 * s, -0.03),
                (0.009, 0.006, 0.012),
                "3b4f37",
                (0.47, 0.274 * s, 0.106 * s),
                n=8,
            )
        eyeset(f, 0.121, 0.009, 0.036, "c49437", sclera=0.122, yaw=0.932, sink=0.168)
        stroke(
            f,
            [
                (-0.113, -0.053),
                (-0.067, -0.083),
                (0.029, -0.099),
                (0.078, -0.082),
                (0.128, -0.05),
            ],
            0.0052,
            "4e432d",
            k=11,
        )
    bounds_body((0, 0.016, 0.238), (0.683, 0.844, 0.271))
    bounds_body((0, -0.519, 0.251), (0.258, 0.298, 0.232), key="Head")
    rhythm(
        Front_L=(-27, 1, -0.021),
        Front_R=(27, 1, 0.017),
        Back_L=(11, 1, 0.221),
        Back_R=(-11, 1, 0.261),
        Head=(9, 1, -0.21),
    )
    note(swimmer=True, waterline=0.152)
    edit(
        "Dome a painted hawksbill carapace over a pale lower shell, with nested growth rings on shield and rim scales. Speckle the beak and paddle with separate spotted foreflippers and steering fins."
    )


def crab_legs(lobster, c, dark):
    stride = dict(travel=0.049 if lobster else 0.091, chains=[], sideways=not lobster)
    for s in sides:
        for j in range(4):
            suffix = str(j + 1) + sign(s)
            key = "Leg" + suffix
            knee = "Knee" + suffix
            pad = "Toe" + suffix
            sole = "Sole" + suffix
            t = j - 1.5
            if lobster:
                pivot = V((s * (0.113 - 0.018 * t), -0.009 + t * 0.087, 0.164))
                bend = V((s * (0.311 - 0.011 * t * t), t * 0.128 + 0.082, 0.106))
                ankle = V((s * (0.394 - 0.027 * t), 0.026 + t * 0.163, 0.031))
            else:
                pivot = V((s * (0.201 - 0.011 * t * t), 0.021 + t * 0.093, 0.183))
                bend = V((s * (0.437 - 0.041 * t * t), 0.04 + t * 0.141, 0.182))
                ankle = V((s * (0.509 - 0.036 * t * t), 0.029 + t * 0.194, 0.036))
            axis = "x" if lobster else "z"
            with limb(key, pivot, axis, [-54, 54]):
                path = [
                    pivot.lerp(bend, k) for k in (-0.13, 0.09, 0.351, 0.65, 0.96, 1.086)
                ]
                path[3].z += 0.026
                flute(
                    path,
                    [0.02, 0.035, 0.037, 0.032, 0.028, 0.015],
                    c,
                    n=9,
                    right=Y,
                    colors=[dark, c, c, c, dark, dark],
                )
                with limb(knee, bend, axis, [-81, 81]):
                    line = [
                        bend.lerp(ankle, k)
                        for k in (-0.061, 0.031, 0.287, 0.723, 1.066)
                    ]
                    line[2].x += s * 0.021
                    flute(
                        line,
                        [0.018, 0.027, 0.027, 0.017, 0.012],
                        c,
                        right=Y,
                        n=9,
                        colors=[dark, c, c, c, dark],
                    )
                    with limb(pad, ankle, axis, [-67, 67]):
                        sections(
                            [
                                (0, 0.008, 0.007, ankle.y - 0.006, ankle.x + 0.023 * s),
                                (0.013, 0.013, 0.011, ankle.y, ankle.x + 0.012 * s),
                                (ankle.z, 0.014, 0.019, ankle.y, ankle.x),
                                (ankle.z + 0.017, 0.006, 0.008, ankle.y, ankle.x),
                            ],
                            dark,
                            n=8,
                            shade=lambda p, i, a: tint(
                                dark, "ffe8b7", 0.829 - i * 0.42
                            ),
                        )
                        socket(sole, (ankle.x + 0.023 * s, ankle.y - 0.006, 0))
            stride["chains"].append(
                dict(
                    hip=key,
                    knee=knee,
                    ankle=pad,
                    sole=sole,
                    phase=((0.5 if j % 2 else 0) + (0.5 if s > 0 else 0) + 0.061 * j)
                    % 1,
                )
            )
    note(stride=stride)


def pincher(s, p, scale, c, light, tip, wide):
    suffix = sign(s)
    with at(p, (0, 0, s * 0.219), (s * scale, scale, scale)):
        # The moveable finger is measured back to the hinge, with its own
        # concave bite surface and three progressively smaller nodules.
        oval_form(
            (0, 0.043, 0.008),
            (0.084, 0.129, 0.098),
            c,
            n=16,
            q=0.915,
            warp=lambda v: (v.x * (1 - 0.08 * v.y), v.y, v.z - 0.26 * v.y),
            shade=lambda v: tint(c, light, max(0, -v.z)),
        )
        with part("Thumb" + suffix, (0, -0.035, -0.018)):
            barrel(
                [
                    (-0.269, 0.011, 0.015, 0.002),
                    (-0.241, 0.023, 0.026, -0.034),
                    (-0.181, 0.036, 0.033, -0.062),
                    (-0.103, 0.053, 0.039, -0.058),
                    (-0.042, 0.062, 0.039, -0.061),
                    (0.019, 0.043, 0.026, -0.061),
                ],
                c,
                12,
                shade=lambda p, i, a: tint(
                    tint(c, light, sin(a) * 0.946), tip, 1.254 - i * 0.492
                ),
            )
            for j in range(3):
                z = -0.024 + 0.004 * j
                oval_form(
                    (0, -0.193 + j * 0.042, z), (0.021, 0.021, 0.013), light, n=8, m=4
                )
        with limb("Pincer" + suffix, (0, -0.026, 0.047), "x", [-32, 0]):
            barrel(
                [
                    (-0.258, 0.009, 0.011, 0.041),
                    (-0.221, 0.024, 0.033, 0.071),
                    (-0.16, 0.038, 0.049, 0.084),
                    (-0.099, 0.046, 0.057 * wide, 0.088),
                    (-0.05, 0.059, 0.05 * wide, 0.091),
                    (-0.002, 0.049, 0.031, 0.079),
                ],
                c,
                12,
                q=0.909,
                shade=lambda p, i, a: tint(
                    tint(c, tip, 1 - i * 0.531), light, sin(a) * 0.311
                ),
            )
            for j in range(3):
                p0 = (0, -0.204 + j * 0.046, 0.04 - j * 0.005)
                oval_form(p0, (0.016, 0.021, 0.016), light, n=8, m=4)
            socket("Clasp" + suffix, (0, -0.236, 0.023))
        oval_form((0.064, -0.018, 0.051), (0.021, 0.03, 0.028), light, q=0.84, n=10)


def pincers(lobster, c, light, dark):
    for s in sides:
        key = "Claw" + sign(s)
        size = 0.931 if s < 0 else 1.123
        if lobster:
            points = [
                (0.101 * s, -0.094, 0.211),
                (0.172 * s, -0.159, 0.191),
                (0.216 * s, -0.241, 0.151),
                (0.209 * s, -0.347, 0.161),
                (0.227 * s, -0.439, 0.205),
                (0.232 * s, -0.509, 0.216),
            ]
        else:
            points = [
                (0.143 * s, -0.057, 0.227),
                (0.221 * s, -0.077, 0.192),
                (0.311 * s, -0.12, 0.198),
                (0.378 * s, -0.155, 0.29),
                (0.382 * s, -0.163, 0.36),
                (0.392 * s, -0.232, 0.408),
            ]
        with limb(key, points[0], "x", [-21, 9] if lobster else [-32, 24]):
            flute(
                points,
                [0.038, 0.054, 0.049, 0.061, 0.059, 0.043],
                c,
                n=11,
                colors=[dark, c, dark, c, light, c],
            )
            pincher(
                s,
                points[-1],
                size,
                c,
                light,
                "4b2533" if lobster else "fff1c4",
                1.131 if s > 0 else 0.882,
            )
        amp, bias = (11, -7) if lobster else (21, -6)
        phase = 0.162 if s > 0 else 0.583
        rhythm(
            **{
                key: (amp, 1, phase, bias),
                "Pincer" + sign(s): (-14, 2, 0.214 + phase, -16),
            }
        )


def sand_crab():
    coral = "dd4935"
    dark = "99342d"
    cream0 = "ffb059"
    sections(
        [
            (0.111, 0.164, 0.134, 0.023),
            (0.128, 0.219, 0.178, 0.011),
            (0.181, 0.268, 0.212, 0.011),
            (0.234, 0.293, 0.232, 0.016),
            (0.273, 0.262, 0.213, 0.019),
            (0.317, 0.199, 0.169, 0.029),
            (0.347, 0.106, 0.088, 0.04),
        ],
        coral,
        n=26,
        q=0.842,
        shade=lambda p, i, a: tint(
            tint(coral, cream0, (0.204 - p.z) * 15), "f87635", (0.371 + p.z) * 0.659
        ),
    )
    face = probe()
    for s in sides:
        for k in range(4):
            x = (0.162 + 0.067 * sin(k * 0.847)) * s
            y = -0.122 + 0.083 * k
            lock(
                [
                    (x, y, 0.231),
                    ((abs(x) + 0.046) * s, y + 0.031, 0.267),
                    ((abs(x) + 0.096) * s, y + 0.057, 0.263),
                ],
                0.037,
                coral,
                0.898,
                right=Y,
                n=7,
                steps=4,
            )
            p, n = face((x * 0.615, y, 0.941), (0, 0, -1))
            if p:
                oval_form(p, (0.026, 0.037, 0.009), "f69452", (-y, x, 0), n=9, m=4)
        with limb("Stalk" + sign(s), (0.107 * s, -0.127, 0.291), "z", [-12, 12]):
            flute(
                [
                    (0.095 * s, -0.119, 0.239),
                    (0.113 * s, -0.146, 0.318),
                    (0.142 * s, -0.173, 0.409),
                    (0.148 * s, -0.176, 0.435),
                ],
                [0.046, 0.036, 0.036, 0.039],
                coral,
                n=11,
            )
            with at((0.146 * s, -0.184, 0.433), (0.073, 0.071 * s, -0.198 * s)):
                oval_form((0, 0.004, 0.004), (0.052, 0.054, 0.067), "fff2d6", n=16)
                oval_form((0, -0.031, 0.013), (0.041, 0.034, 0.049), "J2b1821", n=13)
                ell((-0.012, -0.063, 0.031), (0.009, 0.005, 0.011), "fff6e7", n=8)
                ell((0.011, -0.064, 0.017), 0.004, "fff6ed", n=6)
    stroke(
        face,
        [
            (-0.087, 0.241),
            (-0.043, 0.186),
            (0.014, 0.178),
            (0.073, 0.201),
            (0.11, 0.246),
        ],
        0.0081,
        "69212a",
        k=12,
    )
    crab_legs(False, coral, dark)
    pincers(False, coral, cream0, dark)
    rhythm(Stalk_L=(9, 1, 0.075), Stalk_R=(9, 1, 0.16))
    bounds_body((0, 0.027, 0.223), (0.511, 0.361, 0.181))
    edit(
        "Stagger the lateral gait across eight knees and toe pivots. Raise unequal coral claws above a scalloped carapace with independent eyestalks, toothed thumbs and cream pincer tips."
    )


def lobster():
    # Coral-red cape, yellow hinges and dark-clipped crushing fingers.
    back = "bb3230"
    bright = "eb5733"
    warm = "f39c48"
    dark = "782739"
    barrel(
        [
            (-0.391, 0.042, 0.04, 0.241),
            (-0.336, 0.098, 0.066, 0.231),
            (-0.265, 0.132, 0.104, 0.214),
            (-0.163, 0.154, 0.141, 0.212),
            (0.002, 0.178, 0.152, 0.205),
            (0.117, 0.153, 0.126, 0.191),
            (0.183, 0.149, 0.112, 0.184),
            (0.21, 0.113, 0.076, 0.192),
        ],
        back,
        20,
        shade=lambda p, i, a: tint(
            tint(dark, bright, 0.717 + 0.324 * cos(2 * a)), warm, (sin(a) - 0.43) * 1.54
        ),
    )
    for j in range(5):
        y = -0.343 + 0.073 * j
        z = 0.291 + 0.059 * sin(j * 0.619)
        lock(
            [
                (0, y + 0.077, z - 0.044),
                (0, y, z + 0.041),
                (0, y - 0.098 + 0.013 * j, z + 0.056 - 0.007 * j),
            ],
            0.031,
            bright,
            thick=0.866,
            n=7,
            steps=5,
        )
    for s in sides:
        for j in range(4):
            y = -0.164 + 0.082 * j
            oval_form(
                (s * (0.139 + 0.011 * sin(j)), y, 0.257),
                (0.039, 0.048, 0.037),
                bright,
                n=9,
                m=4,
            )
            lock(
                [
                    (0.116 * s, y + 0.048, 0.241),
                    (0.171 * s, y, 0.256),
                    (0.187 * s, y - 0.057, 0.291),
                ],
                0.027,
                back,
                0.936,
                right=Y,
                n=7,
                steps=5,
            )
        p = (s * 0.092, -0.257, 0.281)
        flute(
            [(0.055 * s, -0.179, 0.263), p, (s * 0.131, -0.316, 0.34)],
            [0.039, 0.024, 0.022],
            bright,
            n=11,
        )
        oval_form((0.131 * s, -0.316, 0.341), (0.043, 0.044, 0.048), "J31192a", n=12)
        ell((0.125 * s, -0.356, 0.358), 0.009, "fffada", n=8)
        with limb("Feeler" + sign(s), (0.061 * s, -0.319, 0.252), "y", [-12, 12]):
            for j in range(2):
                scale = 1 if j == 0 else 0.734
                line = bez(
                    [
                        (0.038 * s, -0.274, 0.24),
                        (0.056 * s, -0.334, 0.421),
                        ((0.201 - 0.129 * j) * s, -0.541, 0.539),
                        (0.561 * s * scale, -0.679, 0.69 - 0.117 * j),
                        (0.663 * s * scale, -0.727 + 0.196 * j, 0.52 - 0.037 * j),
                    ],
                    15,
                )
                flute(
                    line,
                    [0.0034 + 0.0129 * (1 - j0 / 15) ** 1.731 for j0 in range(16)],
                    back,
                    n=7,
                    colors=[tint(bright, dark, j0 / 15) for j0 in range(16)],
                )
            brush(
                [
                    (0.041 * s, -0.311, 0.226),
                    (0.011 * s, -0.456, 0.231),
                    (0.096 * s, -0.536, 0.146),
                ],
                0.008,
                warm,
            )
    crab_legs(True, bright, dark)
    pincers(True, bright, warm, dark)
    with limb("Tail", (0, 0.156, 0.192), "x", [-3, 22]):
        for j in range(6):
            y = 0.186 + 0.067 * j
            z = 0.188 - 0.009 * j
            r = 0.164 - 0.0147 * j
            barrel(
                [
                    (y - 0.069, r * 0.811, 0.088, z),
                    (y - 0.006, r * 0.962, 0.118 - 0.009 * j, z),
                    (y + 0.026, r, 0.116 - 0.009 * j, z),
                    (y + 0.039, r * 0.921, 0.107 - 0.009 * j, z),
                    (y + 0.066, r * 0.844, 0.078 - 0.008 * j, z),
                ],
                bright,
                n=16,
                q=0.859,
                shade=lambda p, i, a: tint(
                    tint("d83a2c", dark, (1 - i) * 0.513),
                    warm,
                    (sin(a) - 0.39) * 1.78 + (i == 2) * 0.31,
                ),
            )
        with limb("Fan", (0, 0.517, 0.132), "x", [-5, 12]):
            for j in range(-2, 3):
                with at((0.022 * j, 0.497, 0.133), (0.002, 0.121 * j, -0.31 * j)):
                    path = bez(
                        [
                            (0, 0, 0),
                            (0, 0.094, -0.062),
                            (0, 0.245, -0.043),
                            (0, 0.313 - 0.024 * abs(j), -0.026),
                        ],
                        9,
                    )
                    w = [
                        0.026,
                        0.044,
                        0.051,
                        0.063,
                        0.068,
                        0.067,
                        0.064,
                        0.058,
                        0.043,
                        0.023,
                    ]
                    flute(
                        path,
                        w,
                        back,
                        [r * 0.372 for r in w],
                        n=10,
                        colors=[back] * 6 + [bright, bright, warm, warm],
                    )
                    brush(
                        [(0, 0, 0), (0, 0.118, -0.032), (0, 0.231, -0.012)],
                        0.006,
                        warm,
                        n=5,
                    )
    bounds_body((0, -0.074, 0.197), (0.289, 0.464, 0.224))
    bounds_body((0, 0.329, 0.154), (0.225, 0.327, 0.146), key="Tail")
    rhythm(
        Feeler_L=(9, 2, 0.19),
        Feeler_R=(10, 2, -0.095),
        Tail=(8, 1, -0.172, 7),
        Fan=(6, 2, 0.618, 3),
    )
    edit(
        "Overlap six curved abdominal bands and hinge a five-leaf fan behind them. Sweep paired antennae past the stalks and let a heavier crushing claw close beside a finer cutting claw."
    )


def dolphin():
    blue = "408fae"
    ice = "cee6dd"
    back = "255679"
    streak = "67b8cc"

    def tone0(p, i, a):
        y = p.y
        edge = 0.144 + 0.323 * cos(y * 4.811 + 0.581) + 0.064 * cos(11 * y)
        c = tint(blue, back, (-0.239 - sin(a)) * 0.804)
        c = tint(c, streak, max(0, 1 - 3.619 * abs(sin(a) - edge + 0.281)))
        return tint(c, ice, (sin(a) - edge + 0.06) * 4.382)

    barrel(
        [
            (-1.118, 0.087, 0.091, 0.016),
            (-1.086, 0.159, 0.176, 0.039),
            (-0.981, 0.219, 0.236, 0.064),
            (-0.838, 0.261, 0.258, 0.067),
            (-0.711, 0.279, 0.278, 0.066),
            (-0.531, 0.29, 0.274, 0.09),
            (-0.289, 0.312, 0.302, 0.112),
            (-0.087, 0.324, 0.326, 0.114),
            (0.149, 0.299, 0.301, 0.112),
            (0.361, 0.244, 0.263, 0.084),
            (0.548, 0.201, 0.209, 0.043),
            (0.761, 0.136, 0.154, -0.013),
            (0.814, 0.094, 0.118, -0.041),
        ],
        blue,
        25,
        q=0.966,
        shade=tone0,
    )
    f = probe()
    eyeset(
        f, 0.226, 0.058, 0.041, "714239", yaw=1.079, sclera=0.099, h=1.047, lash=0.161
    )
    for s in sides:
        stroke(
            f, [(s * 0.177, 0.114), (0.222 * s, 0.144), (0.248 * s, 0.106)], 0.01, back
        )
    barrel(
        [
            (-1.423, 0.033, 0.023, 0.041),
            (-1.388, 0.081, 0.045, 0.04),
            (-1.267, 0.106, 0.046, 0.014),
            (-1.101, 0.147, 0.076, 0.008),
            (-1.024, 0.197, 0.101, 0.034),
            (-0.946, 0.23, 0.158, 0.074),
        ],
        blue,
        18,
        q=0.906,
        shade=lambda p, i, a: tint(tint(blue, streak, 0.38), ice, sin(a) * 1.144),
    )
    barrel(
        [
            (-1.408, 0.041, 0.011, 0.003),
            (-1.362, 0.077, 0.032, -0.022),
            (-1.223, 0.109, 0.041, -0.067),
            (-1.114, 0.135, 0.051, -0.079),
            (-0.984, 0.191, 0.067, -0.072),
            (-0.897, 0.212, 0.071, -0.051),
        ],
        ice,
        n=16,
        q=0.831,
    )
    face = probe()
    for s in sides:
        path = []
        for x, y, z in [
            (0.013, -1.407, 0.012),
            (0.046, -1.4, 0.012),
            (0.073, -1.365, -0.005),
            (0.095, -1.263, -0.03),
            (0.121, -1.162, -0.043),
            (0.14, -1.079, -0.047),
            (0.166, -1.011, -0.031),
            (0.196, -0.947, -0.014),
            (0.211, -0.907, -0.009),
        ]:
            p, n = face((s * 0.814, y, z), (-s, 0, 0))
            if p:
                path.append(p)
        flute(
            path,
            [0.008 * sin(j * P / (len(path) - 1)) + 0.004 for j in range(len(path))],
            "204159",
            n=7,
        )
    with at((0, -0.594, 0.361), (0.129, 0, 0)):
        oval_form(O, (0.085, 0.059, 0.017), back, n=16, m=6)
        brush(
            [
                (-0.071, -0.027, 0.005),
                (-0.042, 0.028, 0.023),
                (0.053, 0.018, 0.023),
                (0.065, -0.022, 0.005),
            ],
            0.011,
            "1b334e",
            k=9,
        )
        socket("Blowhole", (0, 0, 0.024))
    sail(
        [
            (0, -0.218, 0.364),
            (0.021, 0.014, 0.571),
            (-0.064, 0.0, 0.779),
            (0.009, 0.426, 0.814),
        ],
        [
            (0, 0.339, 0.271),
            (0, 0.406, 0.356),
            (-0.069, 0.052, 0.638),
            (0.016, 0.447, 0.801),
        ],
        back,
        blue,
        0.086,
        n=15,
    )
    for s in sides:
        with limb("Flipper" + sign(s), (0.231 * s, -0.481, -0.053), "z", [-23, 22]):
            sail(
                [
                    (0.16 * s, -0.598, -0.043),
                    (0.371 * s, -0.576, -0.103),
                    (0.784 * s, -0.393, -0.219),
                    (0.799 * s, -0.127, -0.34),
                ],
                [
                    (0.124 * s, -0.288, -0.036),
                    (0.371 * s, -0.312, -0.144),
                    (0.652 * s, -0.098, -0.211),
                    (0.754 * s, -0.112, -0.32),
                ],
                back,
                blue,
                0.081,
                n=14,
            )
    with limb("Peduncle", (0, 0.591, 0.01), "x", [-17, 16]):
        barrel(
            [
                (0.531, 0.107, 0.132, 0.035),
                (0.644, 0.156, 0.158, 0.022),
                (0.789, 0.135, 0.147, -0.01),
                (0.978, 0.102, 0.113, -0.053),
                (1.218, 0.061, 0.083, -0.042),
                (1.374, 0.065, 0.071, -0.023),
                (1.465, 0.06, 0.051, 0.014),
            ],
            blue,
            n=24,
            shade=tone0,
        )
        with limb("Flukes", (0, 1.319, -0.019), "x", [-28, 22]):
            oval_form(
                (0, 1.492, 0.028),
                (0.148, 0.192, 0.061),
                blue,
                n=18,
                shade=lambda p: tint(blue, "91c3c8", 0.33 + 0.256 * p.z),
            )
            for s in sides:
                fluke(s, True)
    bounds_body((0, -0.279, 0.08), (0.557, 1.499, 0.511))
    bounds_body((0, 0.91, -0.012), (0.186, 0.498, 0.191), key="Peduncle")
    note(ground=0, swimmer=True, waterline=0.193)
    rhythm(
        Peduncle=(13, 1),
        Flukes=(19, 1, -0.17),
        Flipper_L=(9, 1, 0.037),
        Flipper_R=(-8, 1, 0.15),
    )
    edit(
        "Turn the blue cape into a rolling pale flank stripe and extend a smiling beak beneath the melon. Angle the dorsal fin, move the flukes vertically behind a second joint and mark the blowhole."
    )


def seal():
    coat = nap("887b73")
    ash = nap("5b5657")
    milk = nap("f5e4ca")
    art = Print("a09386", 512, 256)
    art.fill(
        "e2cdb0",
        [(-1, -1), (101, -1), (101, 31), (52, 29), (36, 34), (18, 29), (-1, 34)],
    )
    for j in range(77):
        w = spread(0.548, 1.674)
        art.disk(
            vary("655654", 0.249),
            spread(9, 92),
            spread(36, 93),
            w,
            w * spread(1.35, 1.884),
            n=9,
        )
    barrel(
        [
            (-0.613, 0.091, 0.151, 0.399),
            (-0.547, 0.186, 0.263, 0.341),
            (-0.421, 0.267, 0.334, 0.332),
            (-0.207, 0.311, 0.313, 0.304),
            (-0.012, 0.319, 0.264, 0.254),
            (0.228, 0.28, 0.207, 0.205),
            (0.409, 0.241, 0.163, 0.163),
            (0.614, 0.147, 0.107, 0.124),
            (0.712, 0.094, 0.077, 0.122),
            (0.754, 0.051, 0.057, 0.122),
        ],
        coat,
        24,
        paint=lambda p, i, a: (0.418 + 0.642 * p.y, 0.5 - 0.449 * sin(a)),
        warp=lambda p, i, a: (p.x, p.y, max(0, p.z)),
    )
    for s in sides:
        with limb(
            "Fin" + sign(s),
            (0.218 * s, -0.246, 0.288),
            "z",
            [-18, 3] if s < 0 else [-3, 18],
        ):
            path = bez(
                [
                    (0.171 * s, -0.283, 0.342),
                    (0.347 * s, -0.313, 0.238),
                    (0.409 * s, -0.192, 0.049),
                    (0.447 * s, 0.011, 0.048),
                ],
                8,
            )
            w = [0.096, 0.127, 0.132, 0.129, 0.117, 0.096, 0.084, 0.068, 0.044]
            flute(
                path,
                w,
                coat,
                [r * 0.559 for r in w],
                right=Y,
                n=14,
                colors=[coat] * 3 + [ash] * 6,
            )
            for j in range(4):
                x = s * (0.403 + 0.031 * j)
                plume0 = [
                    (0.387 * s, -0.176, 0.119),
                    (x, -0.012, 0.048),
                    (x * 0.915, 0.083 - 0.016 * j, 0.033),
                ]
                lock(plume0, 0.026, ash, 0.782, n=8, root=0.862, tip=0.448)
        with limb("Fan" + sign(s), (0.038 * s, 0.654, 0.123), "x", [-4, 29]):

            def web(p, i, a):
                u = cos(a)
                k = i / 6
                crease = cos(4 * P * u) * k * k
                return (
                    p.x,
                    p.y + k * k * (0.02 * u * u + 0.0045 * crease),
                    p.z + k * k * (0.018 * u * u + 0.004 * crease),
                )

            barrel(
                [
                    (0.602, 0.034, 0.036, 0.128, 0.051 * s),
                    (0.676, 0.079, 0.056, 0.126, 0.079 * s),
                    (0.745, 0.099, 0.065, 0.147, 0.11 * s),
                    (0.84, 0.134, 0.049, 0.172, 0.134 * s),
                    (0.932, 0.136, 0.039, 0.221, 0.145 * s),
                    (0.977, 0.128, 0.028, 0.25, 0.149 * s),
                    (0.991, 0.092, 0.012, 0.26, 0.156 * s),
                ],
                ash,
                n=28,
                warp=web,
                shade=lambda p, i, a: tint(
                    ash, "433e42", i * 0.079 * cos(4 * P * cos(a))
                ),
            )
            for j in range(4):
                u = j - 1.5
                brush(
                    [
                        (0.084 * s, 0.678, 0.161),
                        ((0.123 + 0.042 * u) * s, 0.854, 0.226),
                        ((0.152 + 0.061 * u) * s, 0.951, 0.229 + 0.017 * u * u),
                    ],
                    0.009,
                    tint(coat, ash, 0.46),
                    k=6,
                    n=6,
                )
    with resthead(
        (0, -0.492, 0.663), (0, -0.389, 0.524), (-0.018, -0.141, 0.213), arc=34
    ):
        sections(
            [
                (-0.209, 0.083, 0.091, -0.107),
                (-0.178, 0.139, 0.151, -0.093),
                (-0.111, 0.201, 0.204, -0.047),
                (-0.036, 0.242, 0.231, -0.023),
                (0.057, 0.246, 0.226),
                (0.144, 0.212, 0.201, 0.019),
                (0.204, 0.142, 0.139, 0.037),
                (0.227, 0.08, 0.084, 0.042),
            ],
            coat,
            n=24,
            shade=lambda p, i, a: tint(coat, milk, (-p.z - 0.043) * 7.036),
        )
        face = probe()
        for s in sides:
            stroke(
                face,
                [(s * 0.078, 0.086), (0.122 * s, 0.126), (0.184 * s, 0.089)],
                0.013,
                ash,
            )
            for k in range(3):
                oval_form(
                    decal(face, s * (0.147 + 0.022 * k), -0.06 + 0.014 * k, -0.001),
                    (0.014, 0.008, 0.011),
                    ash,
                    n=8,
                )
        eyeset(face, 0.143, 0.013, 0.048, "805035", yaw=0.601, h=1.152)
        flews(
            (0, -0.224, -0.073),
            (0.168, 0.109, 0.122),
            milk,
            "4f342e",
            "2d212a",
            "956954",
            4,
        )
    bounds_body((0, -0.039, 0.229), (0.532, 0.966, 0.419))
    bounds_body((0, -0.556, 0.666), (0.42, 0.456, 0.361), key="Head")
    note(waterline=0.211)
    rhythm(
        Fin_L=(-7, 1, 0.062, -7),
        Fin_R=(7, 1, 0.4, 7),
        Fan_L=(11, 1, 0.031, 11),
        Fan_R=(11, 1, 0.556, 11),
        Head=(19, 1, -0.122),
    )
    edit(
        "Rest a speckled harbour seal on a flattened belly with two splayed foreflippers and separate five-digit hind fans. Tilt the head uphill and extend fine whiskers from cream cheeks."
    )
