"""Littoral planting. Floating leaves sit at Z = 0. Kelp and coral use the bed."""

from outcrop import *
from blooms import cup


def pad_leaf(p, size, tilt, base, rimcolor, split=0.227, dish=0.0, n=36):
    # The upper surface folds into the veins and a burgundy return below the water.
    with at(p, tilt, (size, size * 0.917, size)):
        vs = []
        colors = []
        faces = []
        count = n + 1 if split else n
        for j in range(count):
            a = split + (T - 2 * split) * j / n
            swell = 1 + 0.066 * cos(a * 3 - 0.188) + 0.033 * sin(5 * a)
            wave = 0.021 * (1 - cos(8 * a)) + 0.061 * sin(3 * a) + 0.038 * cos(a)
            for i, r in enumerate([0.014, 0.271, 0.843, 0.982, 1, 0.984, 0.536, 0.021]):
                z = (
                    dish * r * r
                    + [0.027, 0.039, 0.049, 0.071, 0.056, 0.011, -0.033, -0.056][i]
                    + r * r * wave
                )
                d = r * swell
                if j % 4 == 0:
                    z -= 0.028 * r
                    if i > 1:
                        d *= 0.989
                pt = rad(a, d, z)
                vs.append(pt)
                t = [0.81, 0.34, 0.12, 0.36, 0.503, 0.236, 0.05, 0.04][i]
                tint = mix(base, rimcolor, t) if i < 5 else mix("78443b", base, 0.312)
                colors.append(
                    tone(tint, 1 + 0.118 * (j % 4 == 0) + 0.056 * sin(6.31 * a))
                )
        for j in range(n):
            k = j * 8
            m = ((j + 1) % count) * 8
            for i in range(7):
                faces.append((k + i, k + i + 1, m + i + 1, m + i))
            faces.append((k + 7, k, m, m + 7))
        if split:
            faces += [tuple(reversed(range(8))), tuple(range(n * 8, n * 8 + 8))]
        start = len(source.model.active.v)
        mesh(vs, faces, base)
        local_tint(colors, start)
        # The stem plugs the centre of the pad.
        cyl((0, 0, -0.089), 0.066, 0.267, "9b7c42", Z, n=8)
        project = probe()
        for k in range(5):
            a = 1.54 + spread(-0.199, 0.326)
            q, _ = project(rad(a, spread(0.357, 0.713), 0.746), (0, 0, -1))
            if q is None:
                continue
            r = spread(0.017, 0.037)
            ell(q, (r, r, 0.813 * r), "Jb1e0be", n=7, m=4)


def water_lily():
    edit(
        "Cut a notch in the floating leaf and curled back its edge to expose a dark underside. Creased veins meet at a short stem under three ranks of ivory and lemon petals. Placed droplets on the actual surface."
    )
    socket("Waterline", O)
    pad_leaf(O, 0.423, (0.019, 0.003, -1.003), "29764a", "b5cf55")
    p = V((-0.072, 0.076, 0.074))
    tube(
        [(0, 0, -0.064), (-0.062, 0.043, 0.014), p], [0.021, 0.032, 0.024], "79822d", 7
    )
    with at(p, (0.041, -0.074, 0.648)):
        ell(O, (0.067, 0.067, 0.038), "877b31", n=11, m=5)
        for j, (count, r, h, w, base, edge) in enumerate(
            [
                (10, 0.237, 0.069, 0.064, "e5dfb9", "feffff"),
                (9, 0.183, 0.133, 0.067, "ffe477", "fffceb"),
                (7, 0.107, 0.149, 0.059, "ffb534", "fff5ce"),
            ]
        ):
            for i in range(count):
                a = T * i / count + j * 2.173
                cup(
                    a,
                    r,
                    h * spread(0.86, 1.156),
                    w,
                    base,
                    edge,
                    0.117,
                    1,
                    0.776,
                    6,
                    0.046,
                )
        for i in range(16):
            a = i * 2.399
            end = rad(a, 0.034 + 0.024 * i / 16, spread(0.081, 0.118))
            petal(O, end, 0.014, "ef9a1d", rad(a), 0.11, 0.287)
            ell(end, (0.011, 0.012, 0.021), "ffc331", n=6, m=3)
        ell((0, 0, 0.073), (0.042, 0.042, 0.053), "e99317", n=9, m=4)
    socket("Bloom", p)


def lotus():
    edit(
        "Set a pink lotus on a tall curved stalk with a furled bud and a seed pod standing behind it. The peltate leaves rise above a second set of floating leaves. Added a waterline and flower centre."
    )
    socket("Waterline", O)
    for i, (x, y, z, r, a) in enumerate(
        [
            (-0.657, -0.194, 0.023, 0.461, 0.057),
            (0.116, -0.418, 0.017, 0.412, -0.041),
            (0.762, -0.039, 0.013, 0.467, 0.041),
            (-0.387, 0.44, 0.138, 0.534, 0.112),
            (0.381, 0.576, 0.074, 0.367, -0.122),
            (0.831, 0.319, 0.339, 0.318, -0.321),
        ]
    ):
        t = i * 2.399
        p = V((x, y, z))
        if z > 0.06:
            tube(
                [p + rad(t, 0.224, -z - 0.127), p + rad(t, 0.098, -z * 0.659), p],
                [0.018, 0.015, 0.022],
                "5e792f",
                7,
            )
        pad_leaf(
            p,
            r,
            (a, 0.643 * a, t),
            vary("559442"),
            "bdce5c",
            0,
            0.226 if z > 0.093 else 0.013,
            20,
        )
    for j, (x, y, h) in enumerate(
        [(-0.173, -0.042, 0.374), (-0.816, 0.252, 0.522), (0.311, 0.219, 0.469)]
    ):
        a = j * 2.399 + 0.624
        p = V((x, y, h))
        b = p + rad(a, 0.24, -h - 0.293)
        tube(
            [b, p + rad(a, 0.106, -h * 0.729), p + rad(a, 0.019, -0.131), p],
            [0.022, 0.017, 0.015, 0.021],
            "658b42",
            7,
        )
        with at(p, axes(rad(a, -0.214, 1))):
            if j == 1:
                for i in range(7):
                    cup(
                        T * i / 7,
                        0.142,
                        0.269,
                        0.073,
                        "a69048",
                        "e65170",
                        0.589,
                        0.146,
                        0.587,
                        6,
                    )
                ell((0, 0, 0.148), (0.067, 0.061, 0.133), "ed5671", n=8, m=5)
                continue
            if j == 0:
                socket("Bloom", O)
                for k in range(3):
                    for i in range(9 - k):
                        a = T * i / (9 - k) + k * 2.461
                        cup(
                            a,
                            0.393 - 0.074 * k,
                            0.144 + k * 0.094 + spread(-0.016, 0.039),
                            0.161 - 0.02 * k,
                            "fff0d8",
                            "c72b5b",
                            0.176,
                            0.866,
                            0.592,
                            8,
                            0.311,
                            "ffacaf",
                        )
                for i in range(14):
                    t = T * i / 14
                    petal(O, rad(t, 0.125, 0.163), 0.028, "ffbb28", rad(t), 0.11, 0.453)
            turned(
                (0, 0, 0.04 if not j else 0),
                [
                    (0.027, -0.056),
                    (0.044, 0.014),
                    (0.098, 0.096),
                    (0.109, 0.127),
                    (0.097, 0.141),
                ],
                "ecad36" if not j else "b89529",
                12,
            )
            for i in range(8):
                q = rad(T * i / 7, 0.071 if i else 0, 0.14 + (0.04 if not j else 0))
                ell(q, (0.016, 0.016, 0.011), "854923", n=6, m=3)
    flex(0.219, 0.836, 0.052)


def sea_blade(p, d, h, w, c, phase, n=7):
    rings = []
    inks = []
    # Tangential wave and transverse ruffles sampled independently.
    for i in range(n + 1):
        t = i / n
        swell = sin(P * t)
        v = (
            p
            + V(d) * t
            + V(
                (
                    0.169 * h * t * sin(t * 6.021 + phase),
                    0.183 * h * t * cos(t * 4.1 + phase),
                    h * t,
                )
            )
        )
        a = phase * 0.923 + 1.673 * t + 0.391 * cos(phase + t * 5.131)
        half = w * (0.088 + 0.863 * (swell**0.675))
        side = rad(a, half)
        normal = rad(a + P / 2, half)
        rings.append(
            [
                v + side + V(Z) * (0.019 * cos(23 * t + phase)),
                v + normal * 0.327,
                v - side + V(Z) * (0.029 * sin(23 * t + phase)),
                v - normal * 0.197,
            ]
        )
        inks.extend(
            [tone(c, q * (0.816 + 0.361 * t)) for q in (0.932, 1.169, 0.98, 0.674)]
        )
    k = len(source.model.active.v)
    skin(rings, c)
    local_tint(inks + inks[:4] + inks[-4:], k)


def kelp():
    edit(
        "Wound a holdfast around a piece of dark basalt. Bent the amber and bottle-green stipes along one current, and twisted the fronds above small gas bladders. The foot stays planted under the optional bend."
    )
    crag(
        (0, 0, 0.127),
        (0.673, 0.532, 0.229),
        "465363",
        n=8,
        veins=[((0.03, -0.273, 1), 0.164, 0.151, "71877f")],
    )
    for i in range(9):
        a = i * 2.399
        tube(
            [
                rad(a, 0.029, 0.43),
                rad(a, 0.228, 0.374),
                rad(a + 0.339, 0.497, 0.233),
                rad(a, 0.61, 0.042),
            ],
            [0.037, 0.033, 0.027, 0.006],
            "604825",
            5,
        )
    for i in range(6):
        a = 2.399 * i
        p = rad(a, 0.071, 0.311)
        h = spread(1.216, 2.043)
        q = p + rad(a, 0.683, h) + V((0.279, 0, 0))
        mid = p.lerp(q, 0.423) + rad(a + 0.311, 0.239) + V((-0.19, -0.064, 0.094))
        c = vary(["368066", "3d926c", "77953f", "abb138"][i % 4])
        tube([p, mid, q], [0.048, 0.029, 0.017], tone(c, 0.724), 6)
        for j in range(5):
            f = p.lerp(mid, 0.569) if not j else mid.lerp(q, (j - 1) / 3)
            theta = a + (-1 if j % 2 else 1) * 1.04 + j * 0.226
            e = f + rad(theta, 0.067, 0.072)
            ell(e, (0.046, 0.041, 0.117), "b7982a", axes(e - f), n=6, m=4)
            sea_blade(
                e,
                rad(theta, spread(0.361, 0.511)) + V((0.246, 0, 0)),
                spread(0.521, 0.932),
                spread(0.084, 0.131),
                vary(c, 0.15),
                theta,
            )
    flex(0.348, 3.143, 0.257, 0.116)
    socket("Bed", O)


def duckweed():
    edit(
        "Broke the raft into four interacting groups of small paired fronds. Each pair meets at a single hanging root, with a darker reverse and a light fold down the middle. Thinned the edges to leave irregular windows onto the water."
    )
    socket("Waterline", O)
    centers = [
        (-0.374, -0.191, 0.459, 27),
        (0.274, 0.001, 0.497, 34),
        (-0.531, 0.293, 0.339, 13),
        (0.695, -0.364, 0.281, 10),
    ]
    old = []
    for x, y, r, num in centers:
        for i in range(num):
            a = 2.399 * i + 0.79 * x
            pos = V((x, y, spread(-0.004, 0.007))) + rad(a, r * sqrt(i / num))
            if any((pos - v).length < 0.108 for v in old):
                continue
            old.append(pos)
            factor = spread(0.929, 1.444)
            with at(pos, (0, 0, spread(0, T)), factor):
                hue = vary(
                    rng().choice(["5c983b", "80af38", "a1bd4a", "599325"]), 0.076
                )
                length = spread(0.094, 0.287)
                tube(
                    [
                        (0, 0, 0.017),
                        (0.016, 0.014, -length * 0.493),
                        (0.063, 0.019, -length),
                    ],
                    [0.012, 0.006, 0.0017],
                    "72832c",
                    4,
                )
                for j in range(2 + (i % 3 != 1)):
                    t = j * 2.271
                    s = spread(0.883, 1.141) if j < 2 else 0.611
                    with at(O, (0.0, -0.117, t), s):
                        ring = [
                            (
                                0.043 - 0.051 * cos(b),
                                -0.044 * sin(b) * (1 - 0.217 * cos(b)),
                                0.002 + 0.009 * cos(3 * b),
                            )
                            for b in [T * k / 7 for k in range(7)]
                        ]
                        v = ring + [(0.036, 0, 0.014), (0.043, 0, -0.011)]
                        faces = [
                            f
                            for k in range(7)
                            for f in ((k, (k + 1) % 7, 7), (k, 8, (k + 1) % 7))
                        ]
                        start = len(source.model.active.v)
                        mesh(v, faces, hue)
                        local_tint(
                            [tone(hue, 0.996 + 0.147 * sin(k)) for k in range(7)]
                            + [tone(hue, 1.29), tone(hue, 0.638)],
                            start,
                        )


def reef_arm(path, rs, c, end=True):
    k = len(source.model.active.v)
    tube(path, rs, c, 7)
    obj = source.model.active
    inks = []
    for v in obj.v[k:]:
        r = (v - source.model.world(path[-1])).length / rs[-1]
        tint = 0.834 + 0.143 * v.z + 0.057 * sin(v.x * 21 + v.y * 31 + v.z * 14)
        inks.append(
            mix(
                tone(c, tint),
                "ffddb4",
                max(0, 1 - r * 0.397) ** 0.817 if end and r < 2.511 else 0,
            )
        )
    local_tint(inks, k)
    if end:
        a, b = map(V, path[-2:])
        with at(b, axes(b - a), rs[-1]):
            turned(
                O,
                [
                    (1.057, -0.421),
                    (1.074, 0.037),
                    (0.856, 0.529),
                    (0.576, 0.689),
                    (0.441, 0.461),
                ],
                "ffe4bd",
                7,
                shade=lambda a, r, z, i: [
                    "f87855",
                    "ffc18d",
                    "ffdbab",
                    "fff3cb",
                    "c45739",
                ][i],
            )


def coral_fan():
    edit(
        "Spread a forked staghorn coral from a purple limestone foot. Side branches turn towards the light and taper to cream growth cups. Kept clear water between the arms and clamped the main stalks to the reef."
    )
    socket("Bed", O)
    crag(
        (0, 0.069, 0.139),
        (0.973, 0.719, 0.316),
        "83536b",
        n=9,
        rough=0.174,
        apex=(0.119, -0.084),
        polish=0.331,
        veins=[((0.144, -0.061, 1), 0.334, 0.215, "915a77")],
    )
    foot = probe()
    base = V((0, 0, 0.298))

    knee = V((-0.089, 0.032, 0.698))
    reef_arm(
        [
            base,
            knee,
            (-0.16, 0.112, 1.061),
            (0.034, 0.123, 1.257),
            (0.128, 0.229, 1.701),
            (0.321, 0.268, 1.917),
            (0.237, 0.312, 2.283),
        ],
        [0.192, 0.191, 0.147, 0.138, 0.115, 0.079, 0.036],
        "ee443a",
    )

    def tuft0(p, d, w, phase, col):
        end = p + d
        mid = p.lerp(end, 0.512) + rad(phase, d.length * 0.163, -0.033)
        reef_arm([p, mid, end], [w, w * 0.73, w * 0.377], col)
        if w > 0.069:
            start = mid.lerp(end, 0.083)
            twig = start + rad(phase, 0.169, 0.157)
            reef_arm(
                [start, twig, twig + V(Z) * 0.197], [0.054, 0.041, 0.027], vary(col)
            )

    for i, (x, y, z, tip) in enumerate(
        [
            (-1.329, 0.043, 1.187, 1.778),
            (-0.774, 0.483, 1.679, 2.118),
            (-0.332, -0.574, 1.173, 1.339),
            (0.261, -0.516, 0.713, 1.288),
            (1.27, -0.439, 1.013, 1.498),
            (0.929, 0.174, 1.711, 2.142),
            (1.011, 0.641, 0.829, 1.132),
        ]
    ):
        s = -1 if x < 0 else 1
        root = base.lerp(knee, 0.891 if i % 2 else 0.47)
        saddle = V((x * 0.446, y * 0.883, 0.759 + (z - 0.82) * 0.476))
        shelf = V((x * 0.707, y * 1.132, z - 0.151))
        outer = V((x, y, z))
        path = [
            root,
            root.lerp(saddle, 0.567) - V(Z) * 0.089,
            saddle,
            shelf,
            outer,
            outer + V((s * 0.071, -0.048, (tip - z) * 0.538)),
            (x + s * 0.014, y + 0.037, tip),
        ]
        col = vary(rng().choice(["f14939", "c52834", "f05e42", "db3846"]))
        reef_arm(path, [0.127, 0.154, 0.107, 0.099, 0.087, 0.056, 0.029], col)
        for j in (2, 3, 4):
            p = V(path[j])
            a = (0 if s > 0 else P) + (1 if j % 2 else -1) * spread(0.641, 1.738)
            d = rad(a, spread(0.18, 0.39), spread(0.184, 0.541))
            tuft0(p, d, spread(0.059, 0.092), a + 1.873, col)
        if i % 2 == 0:
            tuft0(V(path[5]), V((s * 0.263, -0.034, 0.236)), 0.058, i * 0.368, col)
    for i in range(4):
        a = i * 2.399
        tuft0(
            V((-0.038, 0.151, 1.203 + 0.173 * i)),
            rad(a, 0.367, 0.457),
            0.088,
            a + 0.744,
            "d83434",
        )
    # Knobbly new tips follow the outer forks. Project them before the table corals grow.
    pick = probe()
    for i in range(148):
        a = 2.399 * i
        p, n = pick(rad(a, 2.516, spread(0.653, 2.024)), -rad(a))
        if p is None or n.z > 0.923:
            continue
        with at(p, axes(n + V(Z) * 0.618)):
            w = spread(0.018, 0.042)
            ell((0, 0, w * 0.226), (w, w, w * 1.183), vary("ff9c66"), n=5, m=3)
    for i in range(12):
        a = i * 2.399
        b, _ = foot((0.687 * cos(a), 0.472 * sin(a) + 0.069, 1), (0, 0, -1))
        if b is None:
            continue
        b.z += 0.031 + 0.022 * sin(2 * i)
        with at(b, axes(rad(a, 0.309, 1)), spread(0.159, 0.344)):
            turned(
                O,
                [
                    (0.146, -0.512),
                    (0.412, -0.312),
                    (0.829, 0.011),
                    (1, 0.156),
                    (0.867, 0.217),
                    (0.423, 0.021),
                    (0.19, -0.056),
                ],
                "e88a58",
                10,
                lambda a, w, h, j: (
                    cos(a) * w,
                    sin(a) * w * 0.795,
                    h + 0.119 * cos(a * 3) * w,
                ),
                lambda a, w, h, j: [
                    "713956",
                    "933d4c",
                    "c76542",
                    "ffc85f",
                    "eb9552",
                    "e67842",
                    "a84537",
                ][j],
            )

    for a in (-2.63, -1.149, -0.74, 0.39, 0.54, 1.83, 2.05):
        p = rad(a, 0.73, 0.109)
        width = spread(0.133, 0.348)
        cobble(
            p,
            (width, width * 0.877, width * 0.781),
            vary("733f57"),
            (0.27, 0.171, a),
            False,
            7,
        )
