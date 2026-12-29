"""Buttercup Ranch harvest. Outside rows leave a clear picking direction.
The working face is toward -Y. Heights in the crop plan include the soil."""

from fairfields import *
from fieldwork import orchard_apple
from contextlib import nullcontext


def seedbed(w, d, raised=False):
    if raised:
        for s in sides:
            box(
                (0, s * (d / 2 - 0.024), 0.092), (w - 0.079, 0.058, 0.174), plank, 0.009
            )
            box(
                (s * (w / 2 - 0.027), 0, 0.095),
                (0.061, d, 0.184),
                board("975135"),
                0.009,
            )
            for t in sides:
                box(
                    (s * (w / 2 - 0.031), t * (d / 2 - 0.044), 0.124),
                    (0.094, 0.103, 0.248),
                    board("754126"),
                    0.008,
                )
                for z in [0.066, 0.142]:
                    disk(
                        (s * (w / 2 - 0.031), t * (d / 2 + 0.011), z),
                        0.014,
                        0.019,
                        gun,
                        n=7,
                    )
    press(
        O,
        [
            (0, w - 0.071, d - 0.071, 0.077),
            (0.088, w - 0.079, d - 0.079, 0.101),
            (0.148, w - 0.174, d - 0.161, 0.145),
        ],
        "S8a5335",
        n=3,
    )
    if raised:
        blocker((0, 0, 0.081), (w, d, 0.164))
    for j in range(int(w * d * 5.36)):
        x = spread(-0.411, 0.411) * w
        y = spread(-0.38, 0.38) * d
        ell(
            (x, y, 0.144),
            (0.074, 0.043, 0.023),
            vary("986644", 0.171),
            (0, 0, j * 1.876),
            n=6,
            m=3,
        )


def produce(pos, kind, axis=Z, release=0.21):
    """The selected piece has an ID independent of its type."""
    socket("Harvest", pos)
    note(
        crop=dict(
            node="Produce",
            kind=kind,
            exit=godot((source.model.linear @ V(axis)).normalized()),
            release=release,
        )
    )
    return part("Produce", pos)


def windrow():
    edit(
        "Replaced the concentric grooves with a continuous spiral under torn straw ends. The laid sheet unrolls in the same direction as the outer wrap. The roll loses radius as its centre travels along the swath."
    )
    r = 0.705
    length = 1.986
    t = 0.046
    y = -1.327
    for k, x in enumerate(row(27, 0.053)):
        path = [
            (x, y + 0.043, 0.024),
            (x + 0.016, y - 0.197, 0.023),
            (x + 0.07 * cos(k * 2), y - spread(0.228, 0.539), 0.012),
        ]
        strip(path, 0.066, 0.017, vary("Oebb43e", 0.13))
    with part("Swath", (0, y, 0)):
        box(
            (0, y + length * 0.5, (t - 0.00031) / 2),
            (1.437, length, t - 0.00031),
            "Oefb946",
            0.017,
        )
        for j in range(40):
            x = spread(-0.653, 0.653)
            b = spread(0.021, 1.384)  # the last quarter metre lies flat under the roll
            stick(
                (x, y + b, 0.04),
                (x + spread(-0.093, 0.087), y + b + 0.291, 0.057),
                0.009,
                vary("f3b942", 0.211),
                0.003,
                n=4,
            )
        blocker((0, y + length / 2, t / 2), (1.43, length, t))
    origin = (0, y + length, t + r)
    with part("Roll", origin), at(origin, SIDE):
        turned(
            O,
            [
                (0.516, -0.697),
                (0.624, -0.704),
                (0.691, -0.637),
                (r, -0.445),
                (0.698, 0.022),
                (r, 0.416),
                (0.686, 0.624),
                (0.612, 0.701),
                (0.469, 0.699),
            ],
            "Oedb24a",
            n=36,
            warp=lambda a, r, z, k: rad(
                a,
                r + (0.013 * sin(7 * a + z) if r < 0.691 else 0),
                z + 0.016 * cos(a * 5),
            ),
            shade=lambda a, r, z, k: tone(
                "Oe9b240", 0.985 + 0.113 * cos(17 * a - z * 7)
            ),
        )
        for s in sides:
            spiral = []
            for j in range(185):
                z = 0.719 if j < 163 else 0.716 - 0.00326 * (j - 163)
                spiral.append(rad(0.2365 * j, 0.033 + 0.003376 * j, z * s))
            tube(spiral, 0.019, "b57524", n=5)
            for j in range(57):
                u = T * j / 57 + 0.128
                start = rad(u, spread(0.127, 0.613), s * 0.638)
                stick(
                    start,
                    start + rad(u + 0.827, 0.081, s * spread(0.104, 0.153)),
                    0.013,
                    vary("f0b655", 0.178),
                    0.004,
                    n=4,
                )
        round_post(O, r, 1.382)
    motion("Roll", "x", [-259, 0])
    note(unwind=dict(radius=r, thickness=t, span=length, travel=2.94))


def stacked_bales():
    edit(
        "Compressed six bound sheaves into an interlocked 3-2-1 stack. Kept the overhangs inside the wagon bed and centred an independent top bale between the shoulders of the two below."
    )
    for tier in range(3):
        for i, x in enumerate(row(3 - tier, 1.067)):
            p = (x, 0.019 * cos(i * 1.301 + tier), 0.006 + tier * 0.451)
            with produce(p, "bale", Z, 0.063) if tier == 2 else nullcontext():
                bale(
                    p,
                    1.037,
                    0.817,
                    0.438,
                    ["e7a437", "f1b84a", "e3a43c", "f6b944"][(i + tier * 2) % 4],
                    26,
                )
            if tier < 2:
                blocker((x, 0, p[2] + 0.216), (1.038, 0.801, 0.449))
    socket("Base", O)


def maize():
    edit(
        "Staggered seven maize stalks in a double row. Curled blades clasp the segmented stems and tassels rise from the central leaves. One full ear with silk and peeled husks pulls free at the outside of the row."
    )
    seedbed(3.92, 1.579)
    for i, (x, y) in enumerate(
        [(x, -0.36) for x in row(4, 0.939)] + [(x, 0.338) for x in row(3, 0.913)]
    ):
        with at((x, y, 0.133), (spread(-0.045, 0.045), 0.061 * cos(i * 2), 0)):
            h = spread(1.632, 2.153)
            stick(O, (0, 0, h), 0.047, "628a29", 0.014, n=7)
            for j in range(7):
                a = j * 2.738 + i * 1.85
                if i == 1:
                    a = (j % 2) * P + 0.155
                z = h * (0.161 + 0.109 * j)
                cyl((0, 0, z), 0.047 - 0.0029 * j, 0.054, vary("92ac3d"), n=7)
                leaf_blade(
                    (0, 0, z),
                    rad(a, 0.569 - 0.035 * j, -0.176 + j * 0.071) + V((0, 0, z)),
                    0.096,
                    vary("608c28", 0.166),
                    camber=0.445,
                    fold=0.134,
                    n=6,
                    tip=0.005,
                    twist=spread(-0.19, 0.253),
                )
            for j in range(7):
                start = V((0, 0, h - 0.076))
                end = rad(
                    T * j / 7, 0.144 * abs(sin(j)), h + 0.291 - 0.119 * abs(sin(j))
                )
                stick(start, start.lerp(end, 0.69), 0.013, "e1a548", 0.009, n=5)
                stick(start.lerp(end, 0.55), end, 0.024, vary("f0c160"), 0.005, n=5)
            with at((0, -0.041, 0.46 * h), (0.478, 0, -0.21 if i != 1 else 0)):
                with (
                    produce((0, 0, 0), "corn", (0, -1, 0.045), 0.321)
                    if i == 1
                    else nullcontext()
                ):
                    turned(
                        O,
                        [
                            (0.033, 0),
                            (0.068, 0.069),
                            (0.079, 0.224),
                            (0.066, 0.332),
                            (0.041, 0.384),
                        ],
                        "f1ab21",
                        n=9,
                    )
                    for j in range(6):
                        ring(
                            (0, 0, 0.126 + 0.037 * j), 0.071, 0.012, "ffcf32", n=11, k=4
                        )
                    for j in range(5):
                        a = T * j / 5
                        height = 0.312 + 0.112 * sin(a)
                        petal(
                            O,
                            rad(a, 0.126, height),
                            0.089,
                            "8db23f",
                            rad(a, -1, 0.346),
                            0.117,
                            0.168,
                        )
                    straw_fan(
                        (0, 0, 0.356), (0.28, 0.148, 1), 0.095, 0.063, 4, "d69e45"
                    )


def squash(r, col, stalk=True):
    with at(scale=r):

        def form(a, s, z, k):
            t = s * (0.958 + 0.082 * cos(a * 9.0) + 0.024 * sin(4 * a + 1.281))
            return rad(a, t, z * (1 + 0.014 * cos(a * 3)))

        turned(
            O,
            [
                (0.201, 0.04),
                (0.551, 0),
                (0.869, 0.196),
                (0.996, 0.578),
                (0.972, 0.974),
                (0.911, 1.259),
                (0.664, 1.477),
                (0.367, 1.496),
                (0.114, 1.286),
            ],
            col,
            n=27,
            warp=form,
            shade=lambda a, s, z, j: tone(col, 0.887 + 0.134 * cos(9 * a) + 0.113 * z),
        )
        if stalk:
            tube(
                [
                    (0, 0, 1.299),
                    (-0.06, 0.02, 1.59),
                    (0.061, 0.059, 1.74),
                    (0.189, 0.006, 1.853),
                ],
                [0.137, 0.076, 0.07, 0.106],
                "55623b",
                n=7,
            )
            for j in range(4):
                stick(
                    (0, 0.031, 1.438),
                    rad(j * P / 2, 0.366, 1.479),
                    0.054,
                    "5e7537",
                    0.019,
                    n=5,
                )


def pumpkins():
    edit(
        "Shaped six pumpkins with compressed shoulders, nine broad ribs, woody curl stems and vine leaves. Added a pale squash among the orange fruit. The outside pumpkin can be lifted out without disturbing its neighbours."
    )
    seedbed(3.499, 1.785)
    for j, (x, y, r) in enumerate(
        [
            (-1.161, -0.334, 0.424),
            (-0.027, -0.456, 0.331),
            (0.96, -0.272, 0.43),
            (-1.044, 0.452, 0.319),
            (-0.333, 0.372, 0.307),
            (0.474, 0.416, 0.38),
        ]
    ):
        p = V((x, y, 0.147))
        with produce(p, "pumpkin", Z, 0.073) if j == 1 else nullcontext(), at(
            p, rot=(0, 0, j * 0.78)
        ):
            squash(r, ["d8561d", "efa015", "f36317", "ed8a28", "eede81", "bd3919"][j])
    for j in [-1, 1]:
        for s in [-1, 1]:
            x = j * 0.521
            curl(
                [
                    (x, 0.537, 0.121),
                    (x, 0.076, 0.229),
                    (x, -0.753, 0.249),
                    (x + s * 0.531, -0.714, 0.141),
                ],
                0.022,
                "4b721f",
                k=12,
                n=5,
            )
            for i in range(5):
                start = V((x, 0.128 - 0.206 * i, 0.151))
                q = start + V((j * 0.024, 0.037, 0.194 + 0.107 * sin(j + i)))
                stick(start, q, 0.013, "5a7e2e", n=5)
                for a in [-0.521, 0, 0.521]:
                    petal(
                        q,
                        q + rad(s * P * 0.68 + a, 0.221, 0.041),
                        0.091,
                        vary("658930"),
                        camber=0.164,
                    )
    for x in [-1.388, 0.794]:
        curl(
            [
                (x, 0, 0.15),
                (x - 0.129, -0.121, 0.637),
                (x - 0.187, 0.366, 0.383),
                (x + 0.268, 0.176, 0.138),
            ],
            0.021,
            "66872f",
            k=11,
            n=6,
        )


def head(r):
    with at(scale=r):
        ell((0, 0, 0.512), (0.709, 0.728, 0.734), "a3c85b", n=9, m=6)
        for i in range(12):
            a = i * 2.399
            outer = i < 6
            p = rad(a - 0.314, 0.196, -0.186)
            color = vary("508541" if outer else "98bc53", 0.143)
            u = rad(a, 1, 0.0)
            v = rad(a + P * 0.5)
            grid = []
            for j, (z, d, w, cupping) in enumerate(
                [
                    (-0.09, 0.27, 0.121, 0.019),
                    (0.204, 0.761, 0.522, 0.144),
                    (0.645, 0.842, 0.506, 0.148),
                    (0.864, 0.902 if outer else 0.641, 0.458, 0.15),
                    (
                        0.887 if outer else 1.246,
                        0.962 if outer else 0.271,
                        0.104,
                        0.047,
                    ),
                ]
            ):
                grid.append(
                    [
                        u * (d - cupping * t * t)
                        + v * w * t
                        + V((0, 0, z + 0.067 * cos(i + j) + 0.062 * t * t))
                        for t in [-1, 0, 1]
                    ]
                )
            surface(grid, color, back=tone(color, 0.873), thickness=0.024)
            if outer:
                tube(
                    [p] + [V(row[1]) + u * 0.007 for row in grid],
                    [0.062, 0.044, 0.037, 0.029, 0.02, 0.008],
                    "b6cd78",
                    n=4,
                )


def brassicas():
    edit(
        "Curled the outer cabbage leaves back from the heart. Midribs rise through the outer layer, while younger pale leaves fold in. Rows are offset around a clear, liftable head."
    )
    seedbed(3.019, 1.529, True)
    for j in range(8):
        p = V(
            (
                -0.997 + 0.719 * (j % 4) - 0.088 * (j // 4),
                -0.323 + 0.663 * (j // 4),
                0.193,
            )
        )
        with produce(p, "cabbage", Z, 0.114) if j == 2 else nullcontext(), at(
            p, rot=(0, 0, j * 2.41)
        ):
            head(spread(0.269, 0.336))


def vine_tomato(p, r, c):
    with at(p, scale=r):
        ell(O, (1, 0.982, 0.893), gloss(c), n=9, m=5)
        for j in range(5):
            petal(
                (0, 0, 0.929),
                rad(T * j / 5, 0.683, 0.64),
                0.204,
                "467431",
                camber=0.106,
            )
        stick((0, 0, 0.816), (0.033, 0.064, 1.185), 0.081, "3e6823", n=6)


def tomatoes():
    edit(
        "Tied climbing tomato stems to a bamboo trellis with crossed twine. Each branch has a mix of green and red fruit with individual sepals. The reddest front cluster hangs beyond the bed for picking."
    )
    seedbed(3.237, 1.031, True)
    for x in [-1.329, 0, 1.329]:
        stick((x, 0.121, 0.142), (x, 0.124, 2.036), 0.034, board("bc8142"), 0.022, n=8)
        round_post((x, 0.119, 1.04), 0.041, 1.804)
        for z in [0.64, 1.196, 1.773]:
            for s in sides:
                stick(
                    (x - 0.064, 0.038, z + s * 0.059),
                    (x + 0.065, 0.046, z - s * 0.062),
                    0.012,
                    plank,
                    n=5,
                )
    for z in [0.64, 1.196, 1.773]:
        cyl((0, 0.071, z), 0.027, 2.998, board("e6af6a"), X, n=9)
        blocker((0, 0.071, z), (2.997, 0.054, 0.054))
    for i, x in enumerate(row(4, 0.737)):
        path = [
            V(
                (
                    x + 0.132 * sin(1.131 * i + k * 1.398),
                    0.021 + 0.029 * cos(i + k),
                    0.138 + 0.303 * k,
                )
            )
            for k in range(7)
        ]
        tube(path, [0.031, 0.03, 0.026, 0.022, 0.021, 0.017, 0.013], "4a7237", n=6)
        for j, p in enumerate(path[1:6]):
            sign = (-1) ** (i + j)
            d = V((0.202 * sign, -0.169, 0.133))
            tip = p + d
            stick(p, tip, 0.019, "507b2c", 0.011, n=5)
            leaves(tip, d, 0.224, 0.08, "428542", 6, 1.993)
            leaves(p, (-0.174 * sign, 0.13, 0.042), 0.209, 0.064, "69932f", 4)
            if j in (0, 2, 4):
                target = tip + V((0, -0.098, 0.001))
                if (i, j) == (1, 2):
                    target.y = -0.343
                stick(tip, target, 0.011, "527823", n=6)
                for m in range(2):
                    b = target + V(
                        (0.106 * m * sign, -0.137 + 0.118 * m, -0.185 + 0.089 * m)
                    )
                    r = 0.094 if not m else 0.073
                    stick(target, b + V((0, 0, 1.07 * r)), 0.011, "4d6f2e", n=6)
                    color = (
                        ["cc3020", "f1421b", "fc890f", "95b745"][int((i + j + m) % 4)]
                        if j > 2 or m
                        else "e83618"
                    )
                    with (
                        produce(b, "tomato", (0, -1, -0.481), 0.146)
                        if (i, j, m) == (1, 2, 0)
                        else nullcontext()
                    ):
                        vine_tomato(b, r, color)


def orchard_trestle():
    from props import basket

    edit(
        "Splayed the feet of the orchard tripod and narrowed the top for reaching between trees. Added a braced stay, rubber shoes, a locking strop and flat steps with metal wear strips. A hooked basket carries six apples and a loose top fruit."
    )
    paint = "1b676d"
    top = V((0, 0.172, 3.061))
    prop = V((0, 1.099, 0.067))
    stick(prop, top, 0.063, board("bf713c"), 0.048, n=11)
    bar_bound(prop, top, 0.058)
    cyl((0, 1.099, 0.057), 0.085, 0.114, gun, n=11)
    cyl(top, 0.051, 0.707, steel, X)
    for s in sides:
        a = V((0.578 * s, -0.858, 0.06))
        b = V((0.253 * s, 0.188, 3.173))
        beam(a, b, (0.079, 0.133), board("bf7239"), 0.011)
        box_span(a, b, 0.083, 0.126)
        box((a.x, a.y, 0.056), (0.128, 0.18, 0.112), gun, 0.016)
        beam(a.lerp(b, 0.939), b, (0.092, 0.147), paint, 0.009)
        cyl((0.319 * s, 0.172, 3.061), 0.063, 0.048, gun, X, n=11)
        cyl((0.361 * s, 0.172, 3.061), 0.034, 0.052, brass, X, n=6)
        beam(a.lerp(b, 0.76), V((0, 0.067, 2.867)), (0.034, 0.037), paint, 0.004)
        for j in range(9):
            p = a.lerp(b, 0.087 + 0.101 * j)
            w = 2 * abs(p.x) - 0.061
            if s < 0:
                color = board("df9c56") if j < 8 else paint
                box((0, p.y, p.z), (w, 0.175, 0.052), color, 0.009)
                blocker((0, p.y, p.z), (w, 0.173, 0.05))
                box(
                    (0, p.y - 0.081, p.z + 0.013),
                    (w - 0.073, 0.019, 0.032),
                    brass if j == 8 else plank,
                    0.004,
                )
            cyl((p.x + s * 0.031, p.y, p.z), 0.022, 0.036, steel, X, n=8)
        p = a.lerp(b, 0.39)
        q = prop.lerp(top, 0.399)
        beam(p, q, (0.037, 0.014), "F4b5541", 0.003)
    x = 0.667
    y = 0.025
    z = 1.882
    cyl((0.49, y, 2.497), 0.024, 0.408, steel, X)
    tube(
        [
            (0.625, y, 2.497),
            (0.625, y, 2.434),
            (0.667, y, 2.407),
            (0.709, y, 2.435),
            (0.712, y, 2.486),
        ],
        0.014,
        gun,
        n=7,
    )
    basket((x, y, z), 0.279, 0.273, "c78d42")
    cyl((x, y, z + 0.172), 0.233, 0.093, "b75724", n=14)
    for j in range(6):
        p = rad(j * T / 6, 0.168, z + 0.273 + 0.019 * cos(4 * j)) + V((x, y, 0))
        orchard_apple(
            p,
            0.088,
            (0.11, 0.243 * cos(j), j),
            ["bb2118", "d33411", "e85c21"][j % 3],
            j % 2 == 0,
        )
    p = V((x, y - 0.084, z + 0.386))
    with produce(p, "apple", (0, -1, 0.572), 0.168):
        orchard_apple(p, 0.102, (0.21, -0.184, -0.338), "ea3721")
    round_post((x, y, z + 0.15), 0.257, 0.298)


def berry_angle(seed):
    return (0.13, -0.21, 0.561 * seed)


def berry(p, r, seed):
    with at(p, berry_angle(seed), r):
        stick((0, 0, 0.621), (0, 0, 1.219), 0.139, "4b7531", 0.082, n=7)
        c = ["c72224", "db1c1c", "ec3327", "e77133", "f7ca64"][seed % 5]

        def dots(a, x, z, k):
            a += 0.392 * (k % 2)
            return rad(a, x, z)

        turned(
            O,
            [
                (0.125, -0.82),
                (0.538, -0.417),
                (0.846, 0.069),
                (0.91, 0.574),
                (0.68, 0.812),
                (0.268, 0.877),
            ],
            gloss(c),
            n=9,
            warp=dots,
            shade=lambda a, r, z, k: tone(
                gloss(c), 0.896 + 0.226 * z + 0.09 * sin(3 * a)
            ),
        )
        for k in range(5):
            petal(
                (0, 0, 0.95), rad(k * T / 5, 1.022, 0.503), 0.349, "49742b", camber=0.23
            )
        for j in range(3):
            for k in range(3):
                a = 4.69 + 0.72 * (k - 1) + 0.123 * (j % 2)
                ell(
                    rad(a, [0.452, 0.711, 0.846][j], -0.485 + 0.438 * j),
                    (0.068, 0.045, 0.101),
                    "ffdd75",
                    (0.409, 0, a + 1.57),
                    n=4,
                    m=2,
                )


def strawberries():
    edit(
        "Raised two staggered rows of strawberries above the bed. Built dimpled tapered red and yellow fruit, serrated three-part leaves and five-petalled blossoms with yellow centres. The lowest ripe berry is separate from its stem."
    )
    seedbed(2.663, 1.464, True)
    for j in range(8):
        x = (j % 4 - 1.5) * 0.617 + 0.088 * (j // 4 - 0.5)
        y = 0.644 * (j // 4 - 0.5)
        center = V((x, y, 0.137))
        for m in range(3):
            a = m * 2.316 + 0.6 * j
            q = center + rad(a, 0.167, 0.247 + 0.084 * cos(m + j * 2))
            stick(center, q, 0.016, "688227", 0.009, n=6)
            for k in range(3):
                b = a + 0.948 * (k - 1)
                leaf_blade(
                    q,
                    q + rad(b, 0.214 + 0.041 * (k == 1), -0.104),
                    0.098,
                    vary("3d8a41", 0.21),
                    camber=0.464,
                    fold=0.179,
                    teeth=0.231,
                    n=6,
                )
        for t in range(2):
            p = V((x - 0.121 + 0.27 * t, y - 0.229 + 0.069 * t, 0.256 + 0.083 * t))
            if (j, t) == (2, 0):
                p.y = -0.728
            r = 0.108 if not t else 0.086
            stem = p + mat(berry_angle(j + 2 * t)) @ V((0, 0, r * 1.108))
            tube(
                [center, (x, y, 0.395), stem + V((0, 0.047, 0.053)), stem],
                0.012,
                "608231",
                n=5,
            )
            with (
                produce(p, "strawberry", (0, -1, 0.21), 0.158)
                if (j, t) == (2, 0)
                else nullcontext()
            ):
                berry(p, r, j + 2 * t)
        if j in [1, 2, 3, 4, 6]:
            p = V((x - 0.156, y - 0.146, 0.513))
            stick(center, p, 0.012, "669335", n=5)
            with at(p, (0.832, 0.361 * cos(j), 0)):
                for t in range(5):
                    ell(
                        rad(t * T / 5, 0.055),
                        (0.058, 0.036, 0.014),
                        "fff0cc",
                        (0, -0.207, t * T / 5),
                        n=7,
                        m=3,
                    )
                ell((0, 0, 0.02), (0.034, 0.035, 0.026), "eba02a", n=7, m=3)


def beanpole():
    edit(
        "Twisted vines around a real four-pole support. Pods swell around the beans and narrow to fine points. Set paired scarlet flowers near the young shoots and left a ripe pod hanging out of the front row."
    )
    seedbed(1.973, 1.912, True)
    for j in range(4):
        a = T * j / 4 - P * 0.25
        low = rad(a, 0.952, 0.117)
        high = rad(a, -0.051, 2.831)
        stick(low, high, 0.035, board("cca058"), 0.019, n=8)
        bar_bound(low, high, 0.025)
        path = [low.lerp(high, k / 43) + rad(a + k * 0.629, 0.047) for k in range(41)]
        tube(path, [0.022 - 0.000261 * k for k in range(len(path))], "458733", n=6)
        for k in range(4, 39, 3):
            d = a + 1.014 * (-1) ** k + 0.237 * cos(j + k)
            p = path[k]
            q = p + rad(d, 0.137, 0.043)
            stick(p, q, 0.013, "4c8428", 0.009, n=6)
            leaves(
                q,
                rad(d, 0.21, -0.076),
                0.244,
                0.096,
                vary("438535", 0.192),
                n=3,
                spread_angle=2.245,
                cupping=0.214,
            )
            if k % 2 == 1:
                bloom = q + rad(d - 0.765, 0.138, 0.123)
                stick(q, bloom, 0.011, "658830", n=6)
                for t in range(2):
                    b = bloom + rad(d, 0.043, t * 0.044)
                    petal(
                        bloom,
                        b + rad(d + 0.853 * t, 0.099, 0.044),
                        0.054,
                        "df3719",
                        rad(d + 1.57),
                        0.284,
                    )
                    ell(b, (0.039, 0.027, 0.034), "f75a19", n=6, m=3)
            else:
                pod = p + rad(a, 0.226, -0.011)
                if (j, k) == (0, 16):
                    pod += V((0, -0.228, 0.011))
                stick(p, pod, 0.015, "50722d", 0.011, n=6)
                length = spread(0.311, 0.399)
                with (
                    produce(pod, "runner bean", (0, -1, -0.32), 0.208)
                    if (j, k) == (0, 16)
                    else nullcontext()
                ), at(pod, (0.06, 0.181 * cos(k + j), d - 0.7)):
                    spine = [
                        (0.079 * sin(t * 0.369), 0, -length * t / 10) for t in range(11)
                    ]
                    tube(
                        spine,
                        [
                            0.011,
                            0.026,
                            0.035,
                            0.032,
                            0.037,
                            0.034,
                            0.038,
                            0.031,
                            0.028,
                            0.014,
                            0.004,
                        ],
                        vary("98bb30", 0.106),
                        n=7,
                    )
                    tube(
                        [(x - 0.01, y - 0.023, z) for x, y, z in spine[1:-2]],
                        0.006,
                        "cede5d",
                        n=4,
                    )
    for j in range(4):
        ring((0, 0, 2.563 + j * 0.033), 0.091 - 0.007 * j, 0.019, "d38530", n=13, k=5)
    tube(
        [
            (0.023, -0.041, 2.57),
            (0.046, -0.137, 2.505),
            (0.124, -0.205, 2.457),
            (0.115, -0.234, 2.299),
        ],
        0.014,
        "cf7824",
        n=6,
    )


def grainhead(p, size, c, tilt):
    with at(p, (0, 0.161, tilt), size):

        def floret(a, r, z, i):
            return (
                r * cos(a) + 0.011 * (-1) ** i,
                0.75 * r * sin(a),
                z + 0.017 * cos(a) * (-1) ** i,
            )

        turned(
            O,
            [
                (0.015, 0.002),
                (0.04, 0.053),
                (0.046, 0.081),
                (0.044, 0.116),
                (0.043, 0.141),
                (0.038, 0.177),
                (0.035, 0.211),
                (0.011, 0.241),
            ],
            c,
            n=4,
            warp=floret,
            shade=lambda a, r, z, i: tone(
                c, 0.812 + 0.057 * i + 0.132 * cos(a) * (-1) ** i
            ),
        )
        for t in sides:
            stick(
                (t * 0.019, 0, 0.184),
                (t * 0.082, 0.006, 0.287 + t * 0.017),
                0.008,
                "ffe19a",
                0.002,
                n=4,
            )


def threshing():
    edit(
        "Shifted the sheaves around an upright centre bundle with a peaked crown. The cut ends flare beneath two bands of red twine. Each ear has alternating grain scales and whiskers. The centre bundle can be lifted by its binding."
    )
    for k in [0, 1, 2, 3, 4, 5, 6]:
        p = rad((k - 1) * T / 6, 0.658 if k else 0, 0.013)
        h = spread(0.884, 1.124) if k else 1.381
        with produce(p, "sheaf", Z, 0.102) if not k else nullcontext(), at(
            p, rot=(0, 0, k * 1.780)
        ):
            turned(
                O,
                [
                    (0.199, 0),
                    (0.231, 0.053),
                    (0.148, 0.333 * h),
                    (0.142, 0.457 * h),
                    (0.21, 0.824 * h),
                    (0.184, 0.933 * h),
                ],
                vary("Oe9b445"),
                n=15,
                warp=lambda a, r, z, i: rad(a, r * (1 + 0.055 * sin(5 * a)), z),
            )
            for j in range(18):
                angle = j * T / 18
                tip = rad(angle, 0.198, 0.902 * h + spread(-0.106, 0.123))
                tube(
                    [
                        rad(angle, spread(0.229, 0.291), 0),
                        rad(angle, 0.137, 0.397 * h),
                        tip,
                    ],
                    [0.028, 0.019, 0.017],
                    vary("de9d34", 0.176),
                    n=5,
                )
                if not j % 2:
                    grainhead(tip, spread(0.876, 1.109), vary("ecb440", 0.112), angle)
            for j in range(4):
                end = rad(j * 2.447, 0.106, h + 0.113 * (1 - j / 4))
                stick(rad(j * 2.447, 0.097, 0.522 * h), end, 0.028, "e8be62", n=6)
                grainhead(end, 1.189, "ffdb73", j * 2.447)
            for j in range(2):
                ring(
                    (0, 0, 0.383 * h + j * 0.039),
                    0.168,
                    0.024,
                    "a93518" if j == 0 else "cb421c",
                    n=16,
                    k=6,
                )
            for x in [-1, 1]:
                tube(
                    [
                        (0, -0.152, 0.411 * h),
                        (0, -0.203, 0.378 * h),
                        (0.071 * x, -0.249, 0.244 * h),
                    ],
                    0.018,
                    "c94a2a",
                    n=5,
                )
            round_post((0, 0, 0.464 * h), 0.207, h * 0.925)
