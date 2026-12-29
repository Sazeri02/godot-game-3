"""Small equids. Different withers, gait, mane and tack on a common leg chain."""

from pelt import *


def pad_blanket(c, edge):
    def contour(u, v):
        t = u * 1.518
        return V(
            (
                0.389 * sin(t),
                0.087 + 0.36 * v,
                1.141 + 0.418 * cos(t) + 0.026 * v * v - 0.042 * abs(v * u) ** 8,
            )
        )

    rows = [[contour(i / 9, j / 4) for i in range(-9, 10)] for j in range(-4, 5)]
    surface(rows, c, back=tone(c, 0.807), thickness=0.032)
    border = (
        rows[0]
        + [r[-1] for r in rows[1:-1]]
        + rows[-1][::-1]
        + [r[0] for r in rows[-2:0:-1]]
    )
    tube(border, 0.018, edge, n=6, loop=True)
    for s in sides:
        tube(
            [
                contour(i / 9, 0.791 * s) + V((0.004 * i / 9, 0, 0.006))
                for i in range(-9, 10)
            ],
            0.009,
            edge,
            n=6,
        )
    for y in (-0.108, 0.259):
        strip(
            [
                (0.38 * cos(t), y, 1.149 + 0.401 * sin(t))
                for t in [P - 0.145 + 1.094 * P * i / 20 for i in range(21)]
            ],
            0.061,
            0.024,
            "73432d",
            right=Y,
        )


def saddle():
    pad_blanket("Fcf453e", "Ff1b761")
    leather = "80412b"
    for s in sides:
        with at(scale=(s, 1, 1)):
            path = [
                (0.093, -0.059, 1.579),
                (0.237, -0.026, 1.515),
                (0.346, 0.015, 1.386),
                (0.415, 0.017, 1.177),
                (0.413, 0.039, 1.104),
            ]
            flute(
                path,
                [0.146, 0.219, 0.205, 0.169, 0.094],
                leather,
                [0.061, 0.056, 0.039, 0.036, 0.021],
                right=Y,
                n=12,
                q=0.841,
            )
            strip(
                [
                    (0.207, -0.106, 1.548),
                    (0.372, -0.142, 1.433),
                    (0.416, -0.154, 1.283),
                    (0.439, -0.123, 1.043),
                ],
                0.053,
                0.026,
                "4d2b24",
                right=Y,
            )
            gasket(
                (0.422, -0.141, 1.261),
                0.112,
                0.099,
                0.019,
                0.0083,
                gilt,
                axis=X,
                k=5,
                n=2,
            )
            with limb("Stirrup" + sign(s), (0.439, -0.123, 1.066), "x", [-21, 28]):
                with at((0.446, -0.108, 0.933), SIDE):
                    tube(
                        [
                            (-0.069, -0.052, 0),
                            (-0.076, 0.007, 0),
                            (-0.033, 0.099, 0),
                            (0, 0.136, 0),
                            (0.041, 0.117, 0),
                            (0.089, 0.021, 0),
                            (0.091, -0.061, 0),
                        ],
                        0.017,
                        steel,
                        8,
                    )
                    box((0.009, -0.059, 0), (0.184, 0.041, 0.117), steel, 0.009)
                    box((0.009, -0.039, 0), (0.15, 0.017, 0.106), rubber, 0.006)
                    socket("Stirrup" + sign(s), (0.006, -0.03, 0))
            bolt((0.427, 0.047, 1.274), 0.026, X, gilt)
    barrel(
        [
            (-0.261, 0.061, 0.041, 1.629),
            (-0.172, 0.169, 0.076, 1.596),
            (-0.067, 0.203, 0.071, 1.558),
            (0.063, 0.239, 0.069, 1.541),
            (0.185, 0.279, 0.075, 1.555),
            (0.253, 0.274, 0.088, 1.569),
            (0.329, 0.212, 0.099, 1.611),
            (0.365, 0.11, 0.053, 1.659),
        ],
        "512b24",
        n=16,
        q=0.914,
    )
    stick((0, -0.229, 1.614), (0, -0.247, 1.726), 0.033, leather, 0.044)
    cyl((0, -0.247, 1.73), 0.069, 0.04, "643829", b=0.015, n=14)
    socket("Saddle", (0, 0.063, 1.61))


def panniers():
    pad_blanket("F1e7e8a", "Feeb348")
    for s in sides:
        for y in (-0.156, 0.32):
            strip(
                [
                    (0, y, 1.558),
                    (0.213 * s, y, 1.514),
                    (0.381 * s, y, 1.403),
                    (0.546 * s, y, 1.311),
                ],
                0.059,
                0.036,
                "6e4131",
                right=Y,
            )
        with at((s * 0.547, 0.083, 0.954)):
            press(
                O,
                [
                    (0.0, 0.284, 0.482, 0.043),
                    (0.038, 0.306, 0.497, 0.066),
                    (0.4, 0.345, 0.555, 0.083),
                    (0.411, 0.289, 0.498, 0.076),
                    (0.057, 0.249, 0.439, 0.04),
                    (0.054, 0.041, 0.061, 0.015),
                ],
                "a26333",
                closed=False,
            )
            for j in range(8):
                z = 0.037 + j * 0.049
                w = 0.287 + 0.042 * j / 7
                d = 0.481 + 0.054 * j / 7
                rim0 = list(rim(w, d, 0.061, 5))
                path = []
                for i, (x, y) in enumerate(rim0):
                    path.append(
                        (
                            x * (1.029 + 0.034 * ((i + j) % 2)),
                            y * (1.03 + 0.014 * ((i + j) % 2)),
                            z,
                        )
                    )
                strip(
                    path + path[:1],
                    0.043,
                    0.017,
                    "e9a85a" if j % 2 == 0 else "ce863e",
                    right=Z,
                )
            for y in (-0.161, 0, 0.161):
                beam(
                    (s * 0.153, y, 0.029),
                    (s * 0.177, y, 0.391),
                    0.03,
                    "af6933",
                    bv=0.007,
                )
            gasket((0, 0, 0.405), 0.334, 0.542, 0.071, 0.021, "edb66a", Z, k=6, n=4)
            for y in (-0.198, 0.198):
                box((s * 0.184, y, 0.303), (0.028, 0.043, 0.198), "643628", 0.009)
                bolt((s * 0.201, y, 0.362), 0.014, X, gilt)
            box((0, 0, 0.051), (0.261, 0.434, 0.018), "b77942", 0.005)
            socket("Pannier" + sign(s), (0, 0, 0.06))
            label = "Freight" + sign(s)
            with limb(label, (0, 0, 0.061), "y", [0, 0.42], "slide"), at(
                (0.006 * s, 0, -0.0006 if s > 0 else 0.0044), scale=(0.932, 0.884, 1)
            ):
                if s > 0:
                    box((0, 0, 0.304), (0.214, 0.372, 0.486), board("c07d42"), 0.023)
                    box((0, 0, 0.565), (0.226, 0.383, 0.048), board("d99350"), 0.011)
                    for y in (-0.116, 0.116):
                        box((0, y, 0.579), (0.232, 0.036, 0.042), "Fbf4541", 0.006)
                        for ix in sides:
                            box(
                                (0.107 * ix, y, 0.331),
                                (0.016, 0.033, 0.504),
                                "Fbf4541",
                                0.004,
                            )
                    gasket(
                        (0, 0, 0.601),
                        0.106,
                        0.079,
                        0.021,
                        0.013,
                        brass,
                        axis=F,
                        n=3,
                        k=6,
                    )
                else:
                    for z in (0.117, 0.209, 0.301, 0.393, 0.485):
                        box((0, 0, z), (0.21, 0.366, 0.087), vary("fff4cc"), 0.013)
                    box((0, 0, 0.533), (0.035, 0.377, 0.013), "e96441", 0.003)
                    for t in sides:
                        box((0, t * 0.186, 0.293), (0.035, 0.014, 0.474), "d0533c")
                    with at((0, 0.033, 0.54), (0.0, 0, 0.163)):
                        box(O, (0.217, 0.299, 0.023), "fff3cf", 0.008)
                        tube(
                            [
                                (-0.106, -0.131, 0.013),
                                (0, 0.012, 0.013),
                                (0.103, -0.131, 0.013),
                            ],
                            0.0055,
                            "c59862",
                            n=5,
                        )
                        cyl((0, -0.017, 0.014), 0.026, 0.012, red, n=10)
    note(removable=["Freight_L", "Freight_R"])


def tack_head(body, mane, donkey, zebra):
    milk = nap("f7dcaa")
    with resthead(
        (0, -0.905, 1.764),
        (0, -0.745, 1.679),
        (0.113, -0.074 if not donkey else 0.073, 0.146 if not zebra else -0.151),
        arc=26,
    ):

        def shade(p, i, a):
            blaze = 0.074 + (0.031 if p.z > 0.086 else 0) - 0.073 * abs(p.z)
            if donkey:
                return tint(body, "fff0c9", max(0, -0.17 - 1.57 * p.y - 0.31 * p.z))
            if zebra:
                return (
                    "362f32"
                    if cos(37 * p.z + 13 * p.x - 7 * p.y) > 0.043 and abs(p.x) > 0.026
                    else body
                )
            return tint(
                body, "fff0ce", (0.98 if abs(p.x) < blaze and p.y < -0.109 else 0)
            )

        sections(
            [
                (-0.32, 0.092, 0.112, -0.262),
                (-0.262, 0.147, 0.147, -0.245),
                (-0.182, 0.163, 0.187, -0.204),
                (-0.091, 0.199, 0.218, -0.109),
                (0.01, 0.229, 0.247, -0.027),
                (0.102, 0.241, 0.211, 0.012),
                (0.164, 0.227, 0.208, 0.024),
                (0.221, 0.175, 0.16, 0.033),
                (0.253, 0.101, 0.091, 0.033),
                (0.261, 0.051, 0.022, 0.027),
            ],
            body,
            n=28,
            q=0.896,
            shade=None if zebra else shade,
            paint=(
                (
                    lambda p, i, a: (
                        0.736 + 0.253 * acos(-sin(a)) / P,
                        0.877 + 0.344 * p.z,
                    )
                )
                if zebra
                else None
            ),
        )
        f = probe()
        for s in sides:
            with limb("Ear" + sign(s), (0.116 * s, 0.044, 0.168), "z", [-26, 26]):
                length = 0.433 if donkey else 0.236
                ear(
                    (0.117 * s, 0.044, 0.164),
                    (-0.107, 0.44 * s if s < 0 else 0.374, 0.062 * s),
                    (0.098 if donkey else 0.069, 0.069, length),
                    body,
                    "d9987a",
                    -0.821,
                    0.23 * s,
                    mane,
                    n=14,
                )
            stroke(
                f,
                [(0.133 * s, 0.141), (0.165 * s, 0.173), (0.201 * s, 0.131)],
                0.014 if donkey else 0.011,
                mane,
            )
        eyeset(
            f,
            0.154,
            0.054,
            0.0412,
            iris="754021",
            yaw=0.737,
            sclera=0.045,
            gaze=(-0.048, -0.021),
            lash=0.146,
            h=1.177,
            sink=0.136,
        )
        lip = milk if donkey else nap("544045" if zebra else "d5a178")
        oval_form(
            (0, -0.341, -0.234),
            (0.21, 0.176, 0.154),
            lip,
            (-0.021, 0, 0),
            q=0.859,
            n=24,
        )
        cheek = probe()
        for s in sides:
            stroke(
                cheek,
                [
                    (0.138 * s, -0.234),
                    (0.152 * s, -0.166),
                    (0.092 * s, -0.176),
                    (0.078 * s, -0.225),
                ],
                0.024,
                tone(lip, 0.814),
            )
            oval_form(
                decal(cheek, 0.113 * s, -0.198, -0.004),
                (0.037, 0.018, 0.046),
                "442c2c",
                (-0.371, -0.352 * s, 0.461 * s),
                n=12,
            )
        stroke(
            cheek,
            [(-0.029, -0.31), (0.009, -0.333), (0.086, -0.341), (0.118, -0.287)],
            0.0067,
            "35232b",
            tips=(0.176, 0.436),
        )
        if not zebra:
            strap = "b04930" if donkey else "70412e"
            for s in sides:
                path = [
                    (0.171 * s, 0.141, 0.177),
                    (0.245 * s, 0.026, 0.117),
                    (0.232 * s, -0.124, -0.026),
                    (0.211 * s, -0.297, -0.174),
                    (0.201 * s, -0.341, -0.227),
                ]
                strip(path, 0.046, 0.021, strap, right=Y)
                ring((s * 0.209, -0.342, -0.229), 0.043, 0.011, gilt, axis=X, n=16, k=7)
                bolt((s * 0.249, -0.063, 0.033), 0.019, X, brass)
            path = [
                decal(cheek, 0.19 * j / 9, -0.125 - 0.096 * abs(j / 9) ** 4, 0.005)
                for j in range(-9, 10)
            ]
            strip(path, 0.041, 0.019, strap, right=Z)
        for j in range(5):
            x = (j - 2) * 0.047
            lock(
                [
                    (x * 0.64, 0.118, 0.206),
                    (x - 0.018, -0.102, 0.367),
                    (x - 0.081, -0.15, 0.213),
                    (x + 0.047, -0.256, 0.116 + 0.056 * abs(j - 2)),
                ],
                0.061,
                vary(mane),
                thick=0.789,
                right=X,
                steps=8,
            )


def zebra_map():
    """Branching flanks run up and back toward the spine. UVs on each flank
    follow the rib cage. The inset at upper right holds the neck stripes."""
    a = Print("fff5db", 512, 448, aa=2)
    c = "312c34"
    for i in range(-2, 16):
        x = 5.53 * i + 2.73
        w = 1.58 + 0.53 * cos(i * 5)
        k = (x - 35) / 37
        path = []
        for j in range(17):
            y = j * 6.24
            xx = (
                x
                + 12 * k * sin(y * 0.042 - 0.65)
                + 1.71 * cos(0.077 * y + i * 0.31)
                + 0.783 * sin(0.209 * y + i * 0.98)
            )
            ww = (
                w
                * (0.943 + 0.337 * cos(0.09 * y + i))
                * min(1, max(0.073, y * 0.047 + (i % 2) * 0.641))
            )
            path.append((xx, y, ww))
        a.fill(
            c, [(u - v, y) for u, y, v in path] + [(u + v, y) for u, y, v in path[::-1]]
        )
        if i in (1, 3, 8, 11):
            u, y, d = path[8]
            a.fill(
                c,
                [
                    (u - d, y),
                    (u, y + 0.8),
                    (u + 2.6, y - 11),
                    (u + 3.716, y - 28),
                    (u + 2.68, y - 12.371),
                ],
            )
    a.rect("fff8e5", 86, 50, 28, 100)
    for i in range(11):
        a.line(
            c,
            2.817,
            *[
                (72 + j * 3, 2.807 + i * 6.64 + sin(i * 0.711 + j) * 1.447 - j * 0.37)
                for j in range(11)
            ]
        )
    # Taper the bars around a pale brow instead of running one over the eye.
    a.fill(c, [(73.08, 79), (75.18, 87), (74.31, 96), (73.12, 100)])
    for i in range(6):
        h = 70.7 + 4.32 * i
        x = 74.1 if i != 4 else 80.1
        a.fill(
            c,
            [
                (x, h),
                (84, h + 4.05),
                (93, h + 1.6),
                (101, h + 2.5),
                (101, h + 4.9),
                (93, h + 3.8),
                (85, h + 6.16),
            ],
        )
    a.disk("fff4d9", 79.1, 89.07, 2.36, 2.241)
    a.disk(c, 79.1, 89.07, 1.62, 1.55)
    return lambda p, i, a: (
        0.346 + 0.344 * p.y - 0.048 * max(0, p.y) * sin(a),
        0.438 - 0.394 * sin(a),
    )


def equid(kind):
    donkey = kind == "donkey"
    zebra = kind == "zebra"
    body = nap("b4a493" if donkey else "f9ecd2" if zebra else "aa512c")
    mane = nap("453637" if donkey else "332b32" if zebra else "67301c")
    socks = nap("624437" if donkey else "f9e7c8")
    scale = 0.793 if donkey else 0.921 if zebra else 0.871
    with at(scale=scale):
        barrel(
            [
                (-0.818, 0.097, 0.142, 1.154),
                (-0.759, 0.231, 0.259, 1.164),
                (-0.601, 0.316, 0.341, 1.174),
                (-0.412, 0.365, 0.4, 1.166),
                (-0.219, 0.36, 0.383, 1.145),
                (0.011, 0.363, 0.385, 1.148),
                (0.219, 0.35, 0.38, 1.142),
                (0.386, 0.342, 0.373, 1.161),
                (0.559, 0.356, 0.37, 1.184),
                (0.737, 0.308, 0.325, 1.167),
                (0.81, 0.226, 0.252, 1.159),
                (0.849, 0.111, 0.128, 1.139),
            ],
            body,
            n=24,
            q=0.929,
            paint=zebra_map() if zebra else None,
            shade=(
                None
                if zebra
                else lambda p, i, a: tint(
                    body, "d5a068", 0.146 - 0.234 * sin(a) - 0.123 * p.y
                )
            ),
        )
        stance(
            [
                (0.214, -0.519, 1.119, 0.131, 0.064, 0.089, -0.022, 0.145, 1.35),
                (0.223, 0.577, 1.149, 0.135, 0.072, 0.094, 0.069, 0.167, 1.481),
            ],
            0.506 * scale,
            socks,
            "39303a",
            "shoe",
            body,
            shape=1.153,
            paint=(
                (
                    lambda p, i, a: (
                        0.831 + 0.137 * p.y + 0.033 * cos(a) + 0.017,
                        0.042 + 0.489 * p.z + 0.021 * sin(a),
                    )
                )
                if zebra
                else None
            ),
        )
        if not zebra:
            for n, node in source.model.parts.items():
                if not n.startswith(("Front_", "Back_", "Knee_")):
                    continue
                for i, v in enumerate(node.v):
                    x, y, z = v / scale
                    node.c[i] = pigment(
                        tint(
                            socks,
                            body,
                            (
                                z
                                - 0.327
                                + (0.055 if x < 0 else -0.031)
                                + 0.029 * sin(13 * y)
                            )
                            * 4.844,
                        )
                    )[1]
                if n.startswith("Knee_"):
                    with reopen(n):
                        ankle = hull(n.replace("Knee_", "Ankle_")).pos / scale
                        oval_form(
                            ankle + V((0, 0.013, 0.036)),
                            (0.079, 0.091, 0.078),
                            socks,
                            q=0.934,
                            n=10,
                        )
        throat = [
            (0.982, 0.196, 0.229, -0.455),
            (1.189, 0.291, 0.312, -0.476),
            (1.318, 0.306, 0.341, -0.538),
            (1.494, 0.244, 0.267, -0.629),
            (1.66, 0.197, 0.216, -0.726),
            (1.786, 0.176, 0.177, -0.767),
            (1.879, 0.128, 0.129, -0.826),
        ]
        sections(
            throat,
            body,
            24,
            q=0.913,
            paint=(
                (
                    lambda p, i, a: (
                        0.758 + 0.191 * (p.y + 1.08),
                        0.062 + 0.674 * (p.z - 1.018),
                    )
                )
                if zebra
                else None
            ),
        )
        if zebra or donkey:
            for j in range(11):
                u = j / 10
                lock(
                    [
                        (0.0, -0.327 - 0.42 * u, 1.392 + 0.41 * u),
                        (0.0, -0.275 - 0.438 * u, 1.533 + 0.469 * u),
                        (0.0, -0.211 - 0.479 * u, 1.669 + 0.463 * u),
                    ],
                    0.072,
                    tint(mane, "faf2cc", 0.341 if zebra and j % 3 == 0 else 0.051),
                    thick=0.976,
                    right=Y,
                    steps=4,
                    tip=0.249,
                )
        else:
            for j in range(9):
                u = j / 8
                x = -1 if j in (1, 4, 5, 6) else 1
                lock(
                    [
                        (0, -0.702 + 0.386 * u, 1.728 - 0.327 * u),
                        (0.0, -0.612 + 0.392 * u, 2.036 - 0.431 * u),
                        (0.246 * x, -0.511 + 0.292 * u, 1.822 - 0.294 * u),
                        (0.187 * x, -0.444 + 0.276 * u, 1.583 - 0.259 * u),
                    ],
                    0.096,
                    vary(mane, 0.145),
                    thick=0.781,
                    right=Y,
                )
        with limb("Tail", (0, 0.738, 1.236), "z", [-23, 27]):
            path = [
                (0, 0.718, 1.262),
                (0.044, 1.003, 1.366),
                (0.102, 1.018, 0.789),
                (0.134, 1.185, 0.383),
            ]
            if not zebra and not donkey:
                for i in range(8):
                    x = (i - 3.5) * 0.039
                    path[1] = (x * 0.76, 0.948 + 0.053 * sin(i * 2), 1.313)
                    path[2] = (0.104 + 1.386 * x, 1.049 + 0.037 * sin(i * 3), 0.688)
                    path[3] = (
                        0.024 + x,
                        1.253 + 0.133 * sin(i),
                        0.402 + 0.071 * sin(i * 2),
                    )
                    lock(
                        path,
                        0.097,
                        vary(mane, 0.138),
                        thick=0.936,
                        tip=0.323,
                        n=10,
                        steps=10,
                        root=0.52,
                    )
                with at((0.038, 0.951, 1.098), (0.369, 0, 0), (1.35, 0.978, 1)):
                    ring(O, 0.168, 0.021, "ce3b2e", n=18, k=6)
            else:
                flute(
                    bez(path, 10), [0.052 - 0.00251 * j for j in range(11)], body, n=10
                )
                for j in range(3):
                    x = 0.113 + 0.034 * j
                    lock(
                        [
                            (0.133, 1.152, 0.461),
                            (x, 1.21, 0.333),
                            (x - 0.132, 1.186, 0.176),
                        ],
                        0.056,
                        mane,
                        thick=1,
                    )
        tack_head(body, mane, donkey, zebra)
        if donkey:
            panniers()
        elif not zebra:
            saddle()
    bounds_body(
        (0, 0.016 * scale, 1.154 * scale), (0.697 * scale, 1.485 * scale, 0.683 * scale)
    )
    bounds_body(
        (0, -0.974 * scale, 1.693 * scale),
        (0.423 * scale, 0.628 * scale, 0.481 * scale),
        key="Head",
    )


def pony():
    equid("pony")
    edit(
        "Lower the withers for a small chestnut pony, cut a diamond blaze into the coat and draw the tail into a red tie. Seat a leather saddle on a curved pad with moving stirrups."
    )


def donkey():
    equid("donkey")
    edit(
        "Stand two independent long ears above a cream muzzle and short crest. Hang woven panniers on a turquoise cloth with a removable tied crate and sealed letter bundle."
    )


def zebra():
    equid("zebra")
    edit(
        "Carry branching stripes around the barrel and incline them along the neck. Separate black pastern bars, muzzle, erect mane, rotating ears and a short-brush tail."
    )
