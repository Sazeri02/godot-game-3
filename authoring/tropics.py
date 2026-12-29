"""Palms, cordylines and dryland trees."""

from growth import *


def frond_leaf(start, knee, end, width, c, cut=0):
    """Stiff, folding midrib with a series of folded leaflets either side."""
    start, knee, end = map(V, (start, knee, end))
    side = V(Z).cross(end - start).normalized()

    def at_t(t):
        return start * (1 - t) ** 2 + 2 * t * (1 - t) * knee + end * t * t

    ridge = [at_t(i / 9) for i in range(10)]
    tube(ridge, [0.014 + 0.051 * (1 - j / 10) for j in range(10)], tone(c, 1.26), 5)
    if cut:
        # Each tear has its own triangular return and a small dark edge.
        for s in sides:
            d = side * s
            t = 0.087
            n = cut + rng().randint(0, 3)
            for j in range(n):
                f = min(0.942, t + (1 - 0.117) / n * spread(0.791, 1.167))
                if f - t < 0.036:
                    break
                a, b = at_t(t), at_t(f)
                m = a.lerp(b, 0.5)
                u = sin(P * (t + 0.017)) ** 0.631
                v = sin(P * f) ** 0.631
                x = d - V((0, 0, spread(0.173, 0.664)))
                left = at_t(t + 0.014) + width * u * x
                right = at_t(f) + width * v * x
                if j != n - 1 and rng().random() < 0.471:
                    right = right.lerp(b, 0.358)
                out = left.lerp(right, 0.5) + x * 0.028
                normal = (b - a).cross(out - m).normalized() * s
                neck = m.lerp(out, 0.451)
                low = neck - normal * (0.049 * width)
                high = neck + normal * (0.108 * width)
                v = [a, b, right, out, left, high, low]
                fcs = [(i, (i + 1) % 5, 5) for i in range(5)] + [
                    ((i + 1) % 5, i, 6) for i in range(5)
                ]
                if s < 0:
                    fcs = [q[::-1] for q in fcs]
                k = len(source.model.active.v)
                color = vary(c, 0.077)
                mesh(v, fcs, color)
                local_tint(
                    [
                        tone(color, mul)
                        for mul in [1.14, 1.116, 0.849, 0.904, 0.937, 1.057, 0.76]
                    ],
                    k,
                )
                t = f + 0.001
        petal(at_t(t - 0.063), end, width * 0.351, c)
    else:
        for s in sides:
            for j in range(11):
                t = (0.068 + j * 0.078) + spread(-0.016, 0.016)
                p = at_t(t)
                r = width * sin((t + 0.121) * P) ** 0.786
                tip = (
                    at_t(t + 0.167) + s * side * r - V((0, 0, r * spread(0.327, 0.847)))
                )
                petal(p, tip, width * 0.378, vary(c, 0.093), Z, 0.156, 0.24)
        petal(at_t(0.688), end, width * 0.331, tone(c, 1.22))


def coconut():
    edit(
        "Rebuilt the curved palm with tapered collars and folded leaflets on arched ribs. Added ochre drying fronds beneath the crown and fixed the coconuts together on a branching fruit stalk."
    )
    path = [
        (0.0, 0, 0.007),
        (0.148, 0.053, 0.808),
        (0.564, 0.136, 2.391),
        (1.204, -0.057, 4.211),
        (1.757, -0.169, 6.132),
        (1.96, -0.139, 7.598),
        (1.996, 0.084, 8.671),
    ]
    r = [0.547, 0.391, 0.351, 0.279, 0.217, 0.238, 0.334]
    tree_core(path, r, "b8784a", 12, 7, 5)
    for i in range(24):
        h = 0.744 + 0.317 * i
        p = axis_at(path, h)
        d = axis_at(path, h + 0.1) - axis_at(path, h - 0.1)
        radius = 0.38 - 0.153 * min(1, h / 6.816)
        with at(p, axes(d), radius):
            turned(
                O, [(0.964, -0.064), (1.09, 0.048), (1.15, 0.277)], vary("a46d47"), 9
            )
    p = V(path[-1])
    for j in range(15):
        a = j * 2.399
        l = spread(2.686, 3.394) * (1.0 if j < 11 else 0.691)
        h = -1.431 + j * 0.202
        c = vary(mix("196452", "77a638", j / 16))
        if j < 2:
            c = vary("b88744")
        start = p + V((0, 0, spread(-0.082, 0.071)))
        frond_leaf(
            start,
            start + rad(a, 1.369, 1.494 + h * 0.43),
            start + rad(a, l, h),
            spread(0.396, 0.699),
            c,
        )
    for i in range(7):
        a = T * i / 7
        at_nut = p + rad(a, 0.492, -0.257 - 0.096 * (i % 3))
        stick(p, at_nut, 0.046, "a28833", n=6)
        ell(
            at_nut,
            (0.236, 0.239, 0.341),
            vary("9b8136"),
            rot=(0.155, -0.316, a),
            n=8,
            m=5,
        )
    flex(2.316, 10.421, 0.228)


def bananas():
    edit(
        "Split the broad blades at irregular intervals around raised midribs. Unfurled one central leaf above two shorter shoots and hung a double hand of ripening bananas above a purple flower heart."
    )
    for level, (x, y, h, l) in enumerate(
        [
            (0, 0.168, 4.704, 2.926),
            (0.971, 1.208, 3.184, 1.674),
            (-0.937, -0.751, 1.631, 1.178),
        ]
    ):
        p = V((x, y, 0.001))
        b = p + rad(level * 2.4, 0.284, h * 0.492)
        q = p + rad(level * 2.4, 0.519, h)
        r = [0.073 * h, 0.048 * h, 0.037 * h]
        rough_bark([p, b, q], r, "8e8d3c", 10)
        stem_collider([p, b, q], r)
        for j in range(5):
            a = j * T / 5
            d = q + rad(a, l * 0.236, spread(-0.44, 0.457))
            petal(
                p.lerp(b, 0.421) + rad(a, r[0] * 0.699),
                d,
                0.152,
                "92a247",
                rad(a),
                0.035,
            )
        for j in range(9):
            a = j * 2.399 + level
            d = l * spread(0.661, 0.968)
            high = (j - 3.96) * l * 0.116
            start = q + V((0, 0, spread(-0.246, -0.026)))
            frond_leaf(
                start,
                q + rad(a, d * 0.492, l * 0.893 + high * 0.321),
                q + rad(a, d, high),
                l * 0.212,
                vary(mix("528332", "91b738", j / 9)),
                6 if not level else 4,
            )
        petal(
            q - V((0, 0, 0.417)),
            q + rad(level, 0.307 * l, 0.823 * l),
            0.109 * l,
            "aac843",
            X,
            0.093,
            0.564,
        )
    path = [
        (0.519, 0.168, 4.62),
        (0.671, -0.459, 4.46),
        (0.824, -0.77, 4.651),
        (0.868, -1.045, 4.416),
        (0.89, -1.253, 3.447),
        (0.892, -1.274, 2.997),
    ]
    tube(path, [0.087, 0.087, 0.071, 0.076, 0.071, 0.042], "739135", 8)
    for j in range(3):
        for i in range(7):
            a = T * i / 7 + 0.418 * j
            p = V((0.881, -1.071 - j * 0.048, 4.173 - 0.239 * j))
            q = p + rad(a, 0.412 - 0.072 * j, 0.18)
            tube(
                [p, p + rad(a, 0.13, 0.0), q - V((0, 0, 0.193)), q],
                [0.048, 0.098, 0.093, 0.047],
                vary("f4c337" if j < 2 else "b1b735"),
                6,
            )
            ell(q, 0.044, "683c31", n=5, m=3)
    p = V(path[-1])
    turned(
        p,
        [(0.046, -0.621), (0.243, -0.217), (0.237, -0.043), (0.139, 0.061)],
        "9d3853",
        9,
    )
    for s in sides:
        petal(p, p + rad(s * 1.714, 0.344, -0.359), 0.206, "c84969", Y)
    flex(2.749, 6.99, 0.148)


def cypress_column():
    edit(
        "Narrowed the cypress into a dark blue-green column. Set short vertical scales around irregular seams, warmed the growing tips and pinched the crown to a slightly crooked point."
    )
    path = [
        (0, 0, 0.011),
        (-0.04, 0, 0.422),
        (0, 0.091, 1.471),
        (0.139, 0.016, 3.276),
        (0.072, 0.06, 5.946),
        (0.163, 0.142, 8.502),
    ]
    tree_core(path, [0.308, 0.218, 0.196, 0.147, 0.106, 0.036], "854637", 9, 5, 3)

    def girth(t):
        return 0.018 + 1.138 * (1 - 0.456 * t) * sin(P * t) ** 0.523

    def waviness(a, r, z, k):
        f = (
            1
            + 0.104 * cos(a * 7 + z * 0.521)
            + 0.066 * sin(a * 3 - z * 0.373)
            + 0.054 * sin(a * 11 + z * 0.971)
        )
        return (
            0.073 * sin(z) + r * f * cos(a),
            0.054 * cos(z) + r * f * sin(a),
            z + 0.081 * sin(3 * a + z),
        )

    def shade(a, r, z, k):
        return mix(
            "173c3d",
            "4b8460",
            min(
                1,
                0.2
                + 0.496 * z / 8
                + 0.12 * cos(a * 7 + z * 0.521)
                + spread(-0.041, 0.12),
            ),
        )

    turned(
        (0.052, 0.034, 0.654),
        [(girth(0.016 + i * 0.063), i * 0.521) for i in range(16)],
        "U195840",
        21,
        waviness,
        shade,
    )
    for i in range(30):
        a = i * 2.399
        z = 1.313 + 0.234 * i
        p = rad(a, 0.809 * girth(z / 9.22), z)
        c = mix("20494a", "548655", i * 0.029)
        cloud(
            p,
            (0.347, 0.461, spread(0.827, 1.438)),
            vary(c),
            (0.132, 0.135, a),
            8,
            3,
            0.169,
        )
    cloud((0.105, 0.093, 8.127), (0.393, 0.378, 1.209), "3d8660", (0.07, -0.092, 0), 10)
    flex(1.162, 9.211, 0.156)


def stone_pine():
    edit(
        "Grew a tall open stone pine with a forked, orange-brown trunk. Spread the crown horizontally over branching spars and placed grey-green cushions around the edge, with a few pine cones beneath."
    )
    from conifers import cone

    path = [
        (0, 0, 0),
        (0.116, 0.028, 0.617),
        (-0.049, 0.163, 1.633),
        (-0.243, 0.079, 3.473),
        (0.211, 0.119, 5.614),
        (0.052, 0.437, 7.768),
    ]
    tree_core(path, [0.609, 0.483, 0.426, 0.336, 0.254, 0.121], "a85e39", 13, 7, 4)
    for j in range(8):
        theta = j * T / 8 + 0.116
        w = spread(2.869, 3.541)
        p = axis_at(path, spread(4.261, 5.392))
        q = rad(theta, w, spread(6.848, 7.366))
        knuckle = p.lerp(q, 0.566) + rad(theta + 0.914, 0.244, 0.053)
        fork = knuckle.lerp(q, 0.503) + rad(theta - 1.666, 0.411, -0.21)
        rough_bark([p, knuckle, fork, q], [0.236, 0.161, 0.119, 0.041], "a7663f", 8)
        c = vary("457957", 0.156)
        leafy_pad(
            q, (1.533, 1.723, 0.987), c, 5, (0.052, 0.156, theta), 12, leafsize=0.357
        )
        z = rad(theta + 0.273, w * 0.67, 7.89)
        stick(knuckle, z, 0.136, "K835141", 0.027, 6)
        cloud(z, (1.631, 1.521, 0.961), tone(c, 1.191), order=12)
        if j % 3 == 1:
            h = q + V((0.161, 0.209, -0.769))
            stick(fork, h, 0.043, "K946344", n=6)
            cone(h, 0.354, (0.13, 0.107, -1), "93562e")
    cloud((-0.412, 0.247, 8.304), (2.63, 2.723, 1.107), "799946", order=15)
    flex(4.027, 9.465, 0.116)


def desert_acacia():
    edit(
        "Flattened the crown into overlapping, thorny fans. A long, angled trunk divides into offset elbows supporting separate ledges of olive foliage. Paired thorns and tawny seed pods break up the underside."
    )
    main = [
        (0, 0, 0),
        (-0.047, 0.082, 0.693),
        (0.351, -0.111, 1.913),
        (0.178, 0.279, 2.861),
        (-0.104, 0.267, 3.653),
        (0.733, 0.525, 4.593),
    ]
    tree_core(main, [0.539, 0.39, 0.316, 0.247, 0.211, 0.126], "895038", 11, 5, 4)
    for j in range(7):
        a = T * j / 7 + 0.318
        p = axis_at(main, 2.123 + j * 0.337)
        width = spread(3.561, 5.742) * (1 - 0.084 * j)
        flat = 5.219 + 0.256 * j
        elbow = rad(a + 0.182, width * 0.516, flat - 0.908)
        outer = rad(a, width, flat)
        rough_bark(
            [p, p.lerp(elbow, 0.56) - V((0.133, 0, 0.331)), elbow, outer],
            [0.238, 0.166, 0.124, 0.052],
            "874631",
            9,
        )
        for k in range(3):
            d = a + (k - 1) * 0.673
            e = elbow + rad(d, spread(1.336, 2.373), spread(0.722, 1.076))
            rough_bark(
                [elbow, elbow.lerp(e, 0.54) + rad(d, 0.039, 0.141), e],
                [0.106, 0.081, 0.027],
                "8c5133",
                7,
            )
            col = mix("779032", "afac3e", j * 0.138)
            leafy_pad(
                e,
                (1.672, 1.267, spread(0.449, 0.703)),
                vary(col),
                4,
                (0.018, -0.023, d),
                11,
                0.218,
                0.297,
                0.91,
            )
            if k == 1:
                continue
            f = elbow.lerp(e, 0.54) + rad(d, 0.039, 0.141)
            petal(f, f + rad(d + 0.466, 0.211, -0.246), 0.052, "e3c193", Y, 0.025)
            petal(f, f + rad(d + 2.94, 0.227, -0.214), 0.048, "ddbf88", Y, 0.021)
            for side in sides:
                h = e + rad(d + side * 1.343, 0.257, -0.183)
                p2 = h + rad(d + 0.749, side * 0.159, -0.494)
                tube(
                    [h, h.lerp(p2, 0.474) + rad(d, 0.094), p2],
                    [0.021, 0.068, 0.037],
                    "a15b28",
                    6,
                )
    flex(3.711, 7.499, 0.117, 0.095)


def baobab():
    from deciduous import knot

    edit(
        "Swelled the baobab at its water line. Twisted long ribs down the bottle trunk, sank a dark shelter between two roots and forked the narrow crown into sparse antler-like boughs carrying pendulous fruit."
    )
    path = [
        (0, 0, 0),
        (-0.091, 0.037, 0.637),
        (-0.179, 0.174, 2.152),
        (0.017, 0.124, 3.481),
        (0.133, 0.214, 5.762),
        (0.179, 0.116, 6.857),
        (0.014, 0.016, 7.767),
    ]
    rs = [2.219, 1.921, 1.674, 1.73, 1.339, 1.186, 1.379]
    tree_core(path, rs, "b77653", 18, 9, 6)
    for j in range(9):
        a = T * j / 9 + 0.031
        track = [
            V(el) + rad(a + 0.331 * sin(i * 0.74 - j * 0.211), rs[i] * 0.862)
            for i, el in enumerate(path)
        ]
        rough_bark(
            track,
            [0.581, 0.496, 0.428, 0.424, 0.344, 0.272, 0.319],
            vary("b67a56", 0.083),
            8,
        )
    knot((0.472, -1.511, 1.365), (0.184, -1, 0.126), 0.732, "8d5036", True)
    for j in range(8):
        a = T * j / 8 + 0.092
        p = V((0.023, 0.163, 6.318 + spread(0.0, 0.916))) + rad(a, 0.88)
        q = rad(a, spread(2.291, 3.558), spread(8.164, 9.832))
        fork = q + rad(a + 0.29, 0.392, spread(0.976, 1.748))
        rough_bark(
            [p, p.lerp(q, 0.422) + rad(a, 0.315, -0.166), q, fork],
            [0.574, 0.486, 0.352, 0.166],
            "ac6948",
            10,
        )
        for k in range(3):
            d = a + (k - 1) * 1.467
            u = fork if k == 1 else q
            f = u + rad(d, spread(0.857, 1.776), spread(0.916, 2.342))
            bend = u.lerp(f, 0.5) + rad(d, 0.27, -0.341)
            rough_bark([u, bend, f], [0.219, 0.142, 0.056], "905237", 7)
            v = bend + rad(d - 0.842, 0.671, 1.299)
            stick(bend, v, 0.118, "8d5539", 0.028, 6)
            if j != 4 or k != 2:
                leafy_pad(
                    f,
                    (1.136, 0.996, 0.669),
                    vary("769531", 0.145),
                    5,
                    (0, 0.091, d),
                    10,
                    0.199,
                    0.29,
                )
                if k == 1:
                    cloud(v, (0.914, 0.699, 0.511), vary("9faa34"), order=9, crag=0.188)
            if k == 1:
                continue
            w = bend + rad(d, 0.088, -0.674)
            stick(bend, w, 0.026, "926438", 0.017, 6)
            ell(w, (0.147, 0.147, 0.268), "bb793c", (0, -0.109, d), n=7, m=5)
    flex(7.84, 13.453, 0.127)


def dracaena():
    edit(
        "Split thick silver stems into short candelabras with whorls of sharply folded blue-green blades. Skirted each rosette with dead, curling leaves and put a streak of red resin on the swollen trunk."
    )
    c = "998477"
    path = [
        (0, 0, 0),
        (0.063, 0.018, 0.561),
        (0.071, -0.061, 1.084),
        (-0.136, 0.031, 1.876),
        (-0.078, 0.114, 2.344),
    ]
    tree_core(path, [0.803, 0.653, 0.453, 0.469, 0.554], c, 13, 8, 4)
    for j in range(7):
        a = j * T / 7 + 0.516
        length = 1.921 - 0.196 * j
        p = V(path[-1]) + rad(a, 0.132, -0.436)
        elbow = rad(a, length * 0.833, 2.474 + 0.163 * j)
        crotch = rad(a, length, 3.265 + 0.267 * j)
        rough_bark([p, elbow, crotch], [0.304, 0.252, 0.188], "aa9381", 9)
        for side in sides:
            u = a + 1.093 * side
            tip = crotch + rad(u, 0.716, 0.831 + spread(-0.211, 0.571))
            bend = crotch + rad(u, 0.639, 0.348)
            rough_bark([crotch, bend, tip], [0.16, 0.127, 0.089], "ad8969", 8)
            for k in range(4):
                q = tip.lerp(bend, 0.049 + 0.176 * k)
                cyl(
                    q,
                    0.151 - 0.009 * k,
                    0.121,
                    "815b42",
                    axis=tip - bend,
                    n=7,
                    b=0.012,
                    r2=0.136,
                )
            for i in range(23):
                d = 2.398 * i + u
                h = i / 23
                r = spread(0.72, 1.136)
                z = sin(-0.41 + 1.994 * h) * r
                x = cos(-0.41 + 1.994 * h) * r
                col = vary(mix("246354", "80b455", h * 0.837), 0.146)
                if i < 4:
                    col = vary("c28748", 0.183)
                start = tip + rad(d, 0.069, -0.094 + h * 0.164)
                petal(
                    start,
                    start + rad(d, x, z),
                    0.117,
                    col,
                    rad(d, -z, x),
                    0.205,
                    0.428,
                    0.389,
                )
    p = V((0.253, -0.472, 1.462))
    tube(
        [(0.26, -0.351, 1.823), p, (0.214, -0.438, 1.149)],
        [0.068, 0.05, 0.019],
        "81332c",
        7,
    )
    ell((0.246, -0.449, 1.314), (0.054, 0.049, 0.083), gloss("af3528"), n=7, m=4)
    flex(3.872, 7.121, 0.158)
