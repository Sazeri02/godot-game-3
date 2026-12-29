"""Coppiced, mature and riverside broadleaf trees."""

from growth import *


def knot(p, d, r, c="72412f", deep=False):
    with at(p, axes(d), r):
        turned(
            O,
            [
                (0.935, -0.427),
                (1, 0.196),
                (0.845, 0.574),
                (0.681, 0.53),
                (0.588, 0.19),
                (0.513, 0.012),
            ],
            "K" + c,
            12,
            lambda a, r, z, i: (r * cos(a), 1.419 * r * sin(a), z + 0.094 * cos(a * 3)),
            closed=True,
        )
        disk((0, 0, 0.133), 0.792, 0.133, "362326" if deep else "c3844d", Z, b=0, n=11)
        if not deep:
            ring((0, 0, 0.197), 0.439, 0.073, "975635", Z, n=10, k=4)


def old_oak():
    edit(
        "Forked the summer oak into leaning scaffolds with a deep hollow above the roots. Gave the longest branch a bent elbow, broke up the crown with leaf sprays and left a clear socket under the limb for hanging a swing."
    )
    core = [
        (0, 0, 0),
        (-0.088, -0.066, 0.677),
        (0.049, -0.016, 1.67),
        (0.471, 0.119, 2.691),
        (0.267, 0.174, 3.507),
        (0.413, 0.302, 4.599),
        (0.069, 0.241, 6.797),
    ]
    tree_core(
        core, [1.116, 0.896, 0.754, 0.667, 0.569, 0.439, 0.186], "85503d", 16, 9, 5
    )
    with at((0.436, -0.588, 1.835), rot=(0.0, 0.288, 0.22)):
        knot(O, (0.22, -1, 0.168), 0.324, "7e4331", True)
    for j, (a, z, l, h, offset) in enumerate(
        [
            (0.079, 2.485, 3.937, 5.177, 0.91),
            (0.998, 2.916, 3.116, 6.32, 0.239),
            (1.783, 3.784, 2.671, 7.1, -0.394),
            (2.695, 3.311, 3.349, 5.881, 0.419),
            (3.755, 2.196, 3.479, 5.474, -0.861),
            (4.631, 3.112, 2.636, 6.72, 0.33),
            (5.671, 3.473, 2.517, 7.371, 0.764),
        ]
    ):
        p = axis_at(core, z)
        q = rad(a, l, h)
        b = rad(a - 0.142 * offset, l * 0.506, z + 0.897)
        elbow = rad(a + 0.127 * offset, l * 0.736, z + 1.067)
        crutch = rad(a + 0.056 * offset, l * 0.819, h - 0.916)
        rough_bark(
            [p, b, elbow, crutch, q], [0.438, 0.346, 0.239, 0.146, 0.057], "85503b", 9
        )
        if j == 0:
            hanger, _ = probe()(b.lerp(elbow, 0.45) - V((0, 0, 0.911)), Z)
            socket("Swing", hanger)
        ext = rad(a + 0.598 * offset, l * 0.773, h + 0.893)
        rough_bark(
            [b, b.lerp(ext, 0.53) - V((0.276, 0.163, -0.14)), ext],
            [0.216, 0.138, 0.081],
            "8c5135",
            7,
        )
        leafy_pad(
            q,
            (1.868, 1.697, 1.551),
            vary("578233", 0.122),
            10,
            (0.051, 0.15, a),
            13,
            0.212,
            0.52,
        )
        leafy_pad(
            ext, (1.736, 1.761, 1.699), vary("619235"), 7, order=13, leafsize=0.427
        )
    leafy_pad(
        (0.198, 0.48, 7.867),
        (2.436, 2.668, 2.252),
        "77a43a",
        11,
        crag=0.209,
        leafsize=0.521,
    )
    flex(3.687, 10.167, 0.151)


def maple_leaf(p, a, length, c):
    with at(p, (spread(-0.328, 0.051), spread(-0.194, 0.187), a)):
        for j in range(5):
            d = rad((j - 2) * 0.751, (1 - 0.144 * abs(j - 2)) * length, 0.113 * length)
            petal(O, d, 0.267 * length, vary(c, 0.091), Z, 0.067)


def flame_maple():
    edit(
        "Spread five fine dark stems under stepped tiers of scarlet and apricot leaves. Cut five pointed lobes into the outer sprays and opened gaps between the red lower forks and gold crown."
    )
    axis = [
        (0, 0, 0),
        (-0.079, -0.011, 0.698),
        (-0.124, 0.152, 1.88),
        (-0.263, -0.051, 3.381),
        (0.098, 0, 4.864),
        (0.071, 0.135, 7.267),
    ]
    tree_core(axis, [0.542, 0.415, 0.313, 0.232, 0.146, 0.087], "704c3f", 13, 6, 4)
    for j in range(5):
        a = T * j / 5 + 0.327
        p = axis_at(axis, 1.407 + 0.291 * j)
        q = rad(a, 2.311 + spread(-0.31, 0.346), 4.308 + spread(-0.361, 0.688))
        b = p.lerp(q, 0.484) + V((-0.031, 0.255, 0.134))
        fork = q + rad(a + 2.906, 0.931, 1.884)
        rough_bark([p, b, q], [0.22, 0.16, 0.058], "6e4739", 7)
        rough_bark(
            [b, b.lerp(fork, 0.57) + rad(a - 0.657, 0.187), fork],
            [0.14, 0.101, 0.049],
            "764539",
            6,
        )
        for k, point in enumerate([q, fork]):
            c = vary("ba3727" if k == 0 else "ef5d24", 0.117)
            shape = (1.414, 1.218, 1.433 if k == 0 else 1.642)
            cloud(point, shape, c, (0.216, 0.154, a), 13, crag=0.221, hem=0.964)
            for u in range(5):
                angle = u * 2.399 + a
                arm = rad(angle, 1, spread(-0.895, 1.387))
                arm.normalize()
                end = point + V(tuple(x * y for x, y in zip(arm, shape))) * 0.846
                cloud(end, (0.633, 0.619, 0.736), vary(c, 0.151), order=8, facets=3)
                if (j + u) % 2:
                    maple_leaf(
                        end + arm * 0.377, angle, 0.536, "f79034" if k else "ed5723"
                    )
    leafy_pad(axis[-1], (1.708, 1.776, 1.671), "ee9329", 10, order=15, leafsize=0.449)
    flex(1.776, 9.023, 0.166)


def bronze_beech():
    edit(
        "Gave the copper beech an elephant-grey fluted bole and twin high forks. Layered russet and purple fans over a dark lower skirt and opened one side to show the old branch callus."
    )
    p = [
        (0, 0, 0.014),
        (-0.076, -0.086, 0.71),
        (-0.189, -0.122, 1.827),
        (0.121, 0, 3.346),
        (0.071, 0.255, 5.076),
        (0.121, 0.136, 7.319),
        (0.617, 0.091, 9.647),
    ]
    tree_core(p, [0.784, 0.638, 0.531, 0.421, 0.319, 0.211, 0.066], "989389", 15, 8, 4)
    knot((-0.329, -0.54, 2.063), (-0.367, -0.972, 0.611), 0.214, "948577")
    for j in range(9):
        theta = 2.4 * j + 0.514
        z = 2.017 + j * 0.543
        l = 3.137 - 0.214 * j
        end = rad(theta, l, z + 2.096)
        high = rad(theta - 0.161, l * 0.669, z + 3.575)
        start = axis_at(p, z)
        q = start.lerp(end, 0.631) - V((0.116, 0, 0.471))
        rough_bark([start, q, end], [0.258, 0.166, 0.063], "8e857b", 8)
        stick(q, high, 0.152, "K877c73", 0.031, n=7)
        hue = mix("722638", "cd6028", j * 0.113)
        leafy_pad(
            end,
            (1.114, 1.553, 1.236),
            vary(hue, 0.121),
            7,
            (0.122, 0.268, theta),
            11,
            0.126,
            0.376,
        )
        cloud(
            high,
            (1.652, 1.443, 1.869),
            vary(tone(hue, 1.093)),
            (0.127, 0.024, theta),
            order=12,
            hem=0.841,
        )
        for a in [-0.712, 0.704]:
            pos = end + rad(theta + a, 0.953, -0.269)
            cloud(pos, (0.641, 0.647, 0.624), vary(hue), order=9)
            for s in sides:
                start = pos + rad(theta + a + s * 0.761, 0.458, -0.133)
                leaves(
                    start,
                    rad(theta + a + s * 0.761, 1, -0.167),
                    0.471,
                    0.162,
                    tone(hue, 1.143),
                    5,
                    1.243,
                    0.142,
                )
    flex(2.611, 11.25, 0.146)


def willow():
    edit(
        "Split the riverside willow close to ground level. Drooped overlapping ribbons of yellow-green leaves along the branch grain and pulled back one curtain to reveal the twisting trunks."
    )
    tree_core(
        [(0, 0, 0.041), (0.087, 0, 0.478), (-0.206, 0, 1.489)],
        [0.946, 0.72, 0.419],
        "6c5237",
        14,
        8,
        2,
    )
    for j in range(7):
        a = T * (j + 0.031) / 7
        w = 0.828 if j == 5 else 1
        p = V((0, 0, 0.982))
        b = rad(a - 0.286, 1.16, 2.06 + 0.127 * j)
        f = rad(a + 0.217, 1.829 * w, 4.312 + spread(-0.44, 0.153))
        q = rad(a, 3.014 * w, 4.528 + spread(-0.31, 0.512))
        rough_bark([p, b, f, q], [0.294, 0.245, 0.156, 0.087], "806345", 9)
        leafy_pad(
            f, (1.861, 1.52, 1.348), vary("788f3c"), 5, (0, 0.045, a), 11, 0.155, 0.451
        )
        cloud(
            q, (0.946, 1.591, 0.871), vary("8ca539"), (0, 0.118, a), order=12, hem=0.886
        )
        for k in range(6):
            theta = a + (k - 2.5) * 0.171
            span = spread(3.254, 3.959) * w
            h = spread(0.684, 1.578) if j not in [4, 5] else spread(2.166, 3.741)
            end = rad(theta, span, h)
            n = 6
            start = q.lerp(rad(theta, span + 0.216, q.z + 0.184), 0.25)
            offset = spread(-0.268, 0.263)
            rings = []
            inks = []
            c = vary(mix("739537", "c0c943", 0.63 * rng().random()), 0.111)
            for u, r in [
                (0, 0.841),
                (0.192, 1.047),
                (0.357, 1),
                (0.632, 0.779),
                (0.878, 0.452),
                (1, 0.073),
            ]:
                pt = start.lerp(end, u) + rad(
                    theta, (1 - u) ** 4 * (-0.773) + 0.802 * (1 - u), 0.346 * sin(u * P)
                )
                cross = rad(theta + P * 0.5, offset * sin(u * P))
                sec = []
                for k2, (x, y) in enumerate(circle(n)):
                    sec.append(
                        pt
                        + cross
                        + rad(theta, 0.224 * r * x)
                        + rad(theta + P * 0.5, -0.416 * r * y)
                    )
                    inks.append(tone(c, 1 + 0.157 * x + 0.109 * y - 0.176 * u))
                rings.append(sec)
                if 0.34 < u < 0.889:
                    d = rad(theta + 0.089 * k, 0.296, -0.691)
                    for s in sides:
                        petal(
                            pt + cross,
                            pt + cross + d + rad(theta + s * 0.947, 0.258),
                            0.132,
                            vary(c, 0.11),
                            rad(theta),
                            0.097,
                        )
            k0 = len(source.model.active.v)
            skin(rings, "U" + c)
            local_tint(inks + inks[:n] + inks[-n:], k0)
    leafy_pad(
        (-0.21, 0.193, 5.552), (2.592, 2.343, 1.228), "95aa3f", 11, leafsize=0.471
    )
    flex(2.87, 6.778, 0.186)


def birches():
    edit(
        "Broke up the birch grove into three stems at different ages, each bending toward open light. Raised torn bark scars from the white trunks and used small drooping sprays to feather the edges of the crown."
    )
    for j, (x, y, h, a, l) in enumerate(
        [
            (-0.65, 0.26, 8.778, 2.917, 1.113),
            (0.147, -0.503, 5.965, -1.475, 0.848),
            (0.68, 0.253, 7.759, 0.163, 0.862),
        ]
    ):
        with at((x, y, 0.004), rot=(0, 0, a)):
            w = 0.0189 * h
            axis = [
                (0, 0, 0),
                (0.081, 0, 0.054 * h),
                (0.241, 0.016, 0.314 * h),
                (0.634, 0.042, 0.571 * h),
                (0.831, -0.132, 0.785 * h),
                (l, 0.069, 0.936 * h),
            ]
            r = [w * 1.54, w, w * 0.937, w * 0.714, w * 0.443, w * 0.181]
            tree_core(axis, r, "ffefd6", 10, 4, 3)
            for i in range(17):
                z = (i + 1) * h * 0.0274 + spread(0.014, 0.068)
                d = next(k for k in range(1, len(axis)) if z < axis[k][2])
                t = (z - axis[d - 1][2]) / (axis[d][2] - axis[d - 1][2])
                radius = r[d - 1] * (1 - t) + r[d] * t
                ctr = axis_at(axis, z)
                with at(ctr, rot=(spread(-0.06, 0.093), -0.12, i * 2.397)):
                    a0 = spread(0.541, 1.746)
                    pts = [
                        rad(a0 * (i0 / 5 - 1), radius * 0.99, 0.018 * sin(i0 * 1.64))
                        for i0 in range(11)
                    ]
                    tube(
                        pts,
                        [
                            0.008 + 0.02 * (1 - abs(1 - index / 5)) ** 0.848
                            for index in range(11)
                        ],
                        "644c47",
                        5,
                    )
            for i in range(7):
                theta = i * 2.427
                z = h * (0.433 + 0.074 * i)
                p = axis_at(axis, z)
                q = p + rad(theta, (1.233 - 0.096 * i) * h / 8.636, 0.828)
                fork = p.lerp(q, 0.7) - V((0.067, 0, 0.25))
                rough_bark([p, fork, q], [0.081, 0.062, 0.037], "dbcead", 6)
                c = vary(mix(["8fb743", "b1bc3e", "82a83c"][j], "c7db5f", i * 0.073))
                cloud(q, (0.789, 0.733, 1.069), c, (0, 0.171, theta), 9, 4)
                for s in sides:
                    start = q + rad(theta + s * 0.721, 0.498, -0.032)
                    end = start + rad(theta + 0.751 * s, 0.25, -spread(0.791, 1.415))
                    cloud(
                        start.lerp(end, 0.31),
                        (0.316, 0.441, 0.667),
                        c,
                        (0, -0.347, theta),
                        7,
                        3,
                    )
                    stick(start, end, 0.017, "72583e", 0.008, 5)
                    leaves(end, rad(theta, 1, -2), 0.268, 0.093, tone(c, 1.073), 4)
    flex(1.936, 9.037, 0.242)


def lombardy():
    edit(
        "Raised the side branches at an acute angle to make a narrow avenue poplar. Staggered olive leaf fans along three irregular seams, tapered the shoulders and picked out sunlit tips in yellow."
    )
    axis = [
        (0, 0, 0.008),
        (0.064, 0, 0.366),
        (0.123, 0.063, 1.538),
        (0.055, 0.129, 3.254),
        (-0.115, 0.059, 6.169),
        (-0.033, -0.183, 8.791),
        (0.239, 0.023, 11.347),
    ]
    tree_core(
        axis, [0.394, 0.301, 0.267, 0.241, 0.199, 0.131, 0.051], "8b7262", 11, 6, 4
    )
    for j in range(23):
        z = 1.691 + 0.348 * j
        a = j * 2.408
        p = axis_at(axis, z)
        extent = 0.51 + 0.471 * sin(P * (j + 0.5) / 25)
        b = p + rad(a, extent * 0.632, 0.678)
        tip = axis_at(axis, z + 1.863) + rad(a, extent)
        rough_bark([p, b, tip], [0.084, 0.051, 0.019], "765b49", 6)
        c = vary(mix("507733", "9cba39", j / 24), 0.113)
        leafy_pad(tip, (0.514, 0.757, 1.831), c, 4, (0, 0.168, a), 10, 0.177, 0.296)
    for i in range(4):
        cloud(
            axis_at(axis, 3.766 + 2.087 * i),
            (0.842, 0.93, 1.847),
            vary("779e42"),
            order=12,
        )
    flex(1.323, 11.934, 0.219)


def blossom(p, r, c):
    with at(p, axes(V((spread(-1, 1), spread(-1, 1), spread(-0.541, 0.691)))), r):
        for i in range(5):
            a = i * T / 5
            petal(
                O,
                rad(a, 0.993, 0.416),
                0.404,
                tone(c, spread(0.93, 1.12)),
                Z,
                -0.12,
                0.466,
                0.655,
            )
        ell((0, 0, 0.121), (0.272, 0.272, 0.127), "fac365", n=5, m=3)


def sakura():
    edit(
        "Bent the flowering cherry over a low side branch. Raised a narrower second crown behind it, shaded the blossom clouds from rose to shell pink and broke up the edges with folded five-petal flowers and unopened buds."
    )
    axis = [
        (0, 0, 0),
        (-0.199, -0.14, 0.426),
        (-0.261, -0.095, 1.377),
        (0.369, 0.109, 2.363),
        (0.166, 0.426, 3.714),
        (0.371, 0.921, 5.379),
    ]
    tree_core(axis, [0.593, 0.419, 0.337, 0.267, 0.202, 0.083], "703d42", 13, 6, 4)
    for j, (a, l, z) in enumerate(
        [
            (0.243, 2.637, 3.011),
            (1.116, 2.063, 4.347),
            (1.93, 2.471, 4.648),
            (2.452, 1.559, 5.535),
            (3.144, 2.774, 4.352),
            (3.874, 2.077, 4.931),
            (4.753, 2.131, 3.833),
            (5.701, 2.841, 3.244),
        ]
    ):
        p = axis_at(axis, z * 0.45)
        q = rad(a, l, z)
        elbow = p.lerp(q, 0.513) + rad(a - 0.764, 0.252, -0.183)
        inner = rad(a + 0.267, l * 0.473, z + 0.53)
        rough_bark(
            [p, elbow, elbow.lerp(q, 0.666) + V((0, 0, 0.263)), q],
            [0.206, 0.164, 0.096, 0.036],
            "693d42",
            8,
        )
        stick(elbow, inner, 0.122, "K824545", 0.033, 7)
        c = vary(mix("ea8397", "ffd2d1", (z - 2.559) * 0.275), 0.046)
        cloud(inner, (1.519, 1.461, 1.376), c, order=11)
        cloud(q, (1.194, 1.321, 0.918), c, rot=(0, -0.103, a), order=13, crag=0.214)
        for i in range(7):
            angle = a + i * 2.398
            f = rad(angle, 1.018, spread(-0.48, 0.49))
            start = q + f * 0.96
            cloud(start, (0.533, 0.479, 0.529), vary(c), order=7, facets=3)
            if i % 2:
                b = q + f * 1.455
                stick(start, b, 0.038, "7d4138", 0.023, 5)
                blossom(b, 0.258, "ffdde0")
                bud = b + V((0.163, 0.048, 0.117))
                stick(b.lerp(start, 0.261), bud, 0.031, "8e4b3e", 0.021, 5)
                ell(bud, (0.092, 0.099, 0.122), "f593aa", n=7, m=4)
    leafy_pad(axis[-1], (1.786, 1.559, 1.433), "ffbdc3", 9, leafsize=0.279)
    flex(1.781, 7.122, 0.141)


def olive_eyes():
    edit(
        "Hollowed an eye through the split old trunk, braided ridges along the grain and set its canopy in two uneven silver-green fans. Folded pale narrow leaves around purple and green olives."
    )
    trunk = [(0, 0, 0), (-0.213, 0.107, 0.449), (-0.133, 0.041, 0.857)]
    tree_core(trunk, [1.013, 0.719, 0.632], "836347", 13, 7, 2)
    for s in sides:
        limb = [
            (-0.13, 0.062, 0.473),
            (s * 0.511, 0.077, 0.874),
            (s * 0.604, 0.15, 1.473),
            (0.146 + s * 0.244, 0, 2.173),
            (0.116 + s * 1.248, -0.156, 2.748),
            (s * 2.06, 0, 3.264),
        ]
        rough_bark(
            limb, [0.444, 0.409, 0.327, 0.324, 0.239, 0.167], "8a7358", 10, 0.226
        )
        stem_collider(limb[1:4], [0.348, 0.311, 0.234])
        for j in range(3):
            path = [
                V(p) + rad(j * 0.779 - 2.527 + s * k * 0.227, r)
                for k, (p, r) in enumerate(
                    zip(limb, [0.375, 0.362, 0.304, 0.311, 0.243, 0.149])
                )
            ]
            tube(
                path,
                [0.143, 0.125, 0.107, 0.086, 0.065, 0.026],
                vary("K956c47", 0.133),
                6,
            )
        for j in range(5):
            a = j * 1.314
            p = V(limb[-1])
            ctr = p + rad(a, 1.063, spread(-0.291, 0.415))
            rough_bark([p, ctr], [0.101, 0.045], "78553d", 6)
            leafy_pad(
                ctr,
                (1.074, 1.064, 0.843),
                vary("82955e" if s < 0 else "739363"),
                8,
                (0.149, -0.214, a),
                10,
                0.141,
                0.311,
            )
            for i in range(2):
                start = ctr + rad(a + i * 0.73, 0.677, -0.223)
                q = start + rad(a + i * 0.73, 0.316, -0.362)
                stick(start, q, 0.019, "85814e", 0.011, 5)
                leaves(q, rad(a, 1, -0.14), 0.266, 0.058, "b8c586", 4, 1.526)
                for b in sides:
                    end = q + rad(a + b * 1.43, 0.071, -0.141)
                    stick(q, end, 0.014, "557434", n=5)
                    ell(
                        end,
                        (0.062, 0.073, 0.108),
                        "4b3447" if i else "a0ad44",
                        (0, 0.331, b),
                        n=6,
                        m=4,
                    )
    q = V((0.487, 1.146, 4.194))
    rough_bark(
        [(0.261, 0, 2.084), (0.426, 0.594, 3.354), q],
        [0.289, 0.148, 0.065],
        "926644",
        8,
    )
    leafy_pad(q, (1.914, 1.387, 1.081), "93a776", 8, order=13, leafsize=0.384)
    flex(2.311, 5.341, 0.087)


def coppiced_plane():
    edit(
        "Pruned a mottled plane tree to thick knuckles bearing cut scars. Built narrow replacement shoots out of each old pruning head with irregular crowns instead of identical balls."
    )
    path = [
        (0, 0, 0),
        (0.02, 0.027, 0.381),
        (-0.149, 0.016, 1.124),
        (-0.204, 0.078, 2.332),
        (0.103, 0.122, 3.273),
    ]
    tree_core(path, [0.679, 0.533, 0.436, 0.403, 0.37], "b49662", 12, 6, 4)
    project = probe()
    for i in range(24):
        h = spread(0.354, 2.763)
        pos = axis_at(path, h)
        theta = 2.399 * i
        v = rad(theta)
        # Project the patch onto the fluted trunk, including where the trunk leans.
        hit, normal = project(pos + v * 1.141, -v)
        assert hit
        with at(hit - normal * 0.028, axes(normal)):
            ell(
                O,
                (spread(0.093, 0.178), spread(0.218, 0.371), 0.056),
                rng().choice(["a88960", "e2c396", "88754f"]),
                n=7,
                m=3,
            )
    for i in range(5):
        a = i * T / 5 + 0.216
        z = spread(3.384, 3.951)
        q = rad(a, spread(1.291, 1.756), z)
        b = q * 0.726 + V((0, 0, 0.213))
        p = axis_at(path, 2.114 + 0.147 * i)
        rough_bark([p, b, q], [0.262, 0.235, 0.219], "b79969", 9)
        ell(q, (0.447, 0.373, 0.473), vary("K9b7a51"), n=9, m=5)
        knot(q + rad(a, 0.309), rad(a, 1, 0.336), 0.171, "9b754f")
        for j in range(4):
            d = a + j * 1.627
            tip = q + rad(d, 0.749, spread(1.083, 1.981))
            rough_bark(
                [q, q.lerp(tip, 0.7) + rad(d, 0.143), tip],
                [0.096, 0.041, 0.019],
                "97633c",
                6,
            )
            cloud(
                tip,
                (0.783, 0.715, 1.017),
                vary(mix("6e8f32", "98aa37", j * 0.241)),
                (0, 0.329, d),
                10,
            )
            leaves(
                tip + rad(d, 0.559, 0.531),
                rad(d, 0.85, 0.432),
                0.34,
                0.143,
                "a9bd4a",
                5,
            )
    flex(3.144, 6.875, 0.216)


def storm_snag():
    edit(
        "Tore the head off an oak at an oblique angle, cut separate pale splinters out of the charcoal seam and ran an exposed strip of sapwood from the break to the roots. Left a broken perch and two woodpecker holes."
    )
    path = [
        (0, 0, 0),
        (0.073, 0, 0.616),
        (0.182, 0.077, 1.911),
        (-0.274, 0.021, 3.562),
        (-0.193, 0.151, 4.769),
        (0.05, -0.062, 5.473),
    ]
    tree_core(path, [0.899, 0.704, 0.604, 0.481, 0.373, 0.326], "584640", 14, 8, 5)
    for j in range(9):
        a = T * j / 9
        p = V(path[-1]) + rad(a, 0.217, -0.275)
        q = p + rad(a, 0.183, spread(0.582, 1.978))
        mid = p.lerp(q, 0.591) + rad(a + 1.22, 0.086)
        rough_bark(
            [p, mid, q],
            [0.184, 0.117, 0.018],
            "b07c4b" if j % 3 else "483536",
            6,
            0.224,
        )
        petal(
            p - rad(a, 0.111),
            q + rad(a, 0.018, 0.087),
            0.159,
            "e0a863",
            -rad(a),
            0.037,
            0.387,
        )
    for j, (a, z, l, ht) in enumerate(
        [
            (-0.26, 1.86, 2.675, 2.397),
            (2.87, 2.097, 2.256, 3.813),
            (1.57, 2.711, 1.534, 3.778),
            (3.871, 3.422, 1.683, 3.779),
            (5.861, 4.477, 1.314, 1.713),
        ]
    ):
        p = axis_at(path, z)
        elbow = p + rad(a, l * 0.593, ht * 0.312)
        end = p + rad(a, l, ht)
        rough_bark([p, elbow, end], [0.269, 0.18, 0.063], "5e4435", 8)
        if not j:
            rest, _ = probe()(elbow + V((0, 0, 0.683)), (0, 0, -1))
            socket("Perch", rest)
        stick(end, end + rad(a, 0.061, 0.094), 0.059, "d79959", 0.041, 6)
        for d in sides:
            v = elbow.lerp(end, spread(0.017, 0.53))
            q = v + rad(a + 0.781 * d, spread(0.411, 0.947), spread(0.421, 1.172))
            rough_bark(
                [v, v.lerp(q, 0.5) - V((0, 0, 0.103)), q],
                [0.104, 0.067, 0.014],
                "523a33",
                6,
            )
    for i in range(2):
        knot(
            axis_at(path, 3.066 + i * 0.726) + V((0, -0.49 + i * 0.061, 0)),
            (0.267, -1, 0.02),
            0.138,
            "664635",
            True,
        )
    line = []
    for j in range(14):
        z = 0.047 + 0.409 * j
        center = axis_at(path, z)
        line.append(center + rad(-0.824 + 0.241 * sin(3.433 * j), 0.667 - z * 0.064))
    tube(line, [0.065 + spread(0.008, 0.051) for p in line], "30242a", 6)
    tube([p + rad(-0.816, 0.066) for p in line], 0.049, "cf9156", 6)


def winter_oak():
    edit(
        "Swept a long, bare limb out to the left and bent the secondary branches into crooked forks. Set fresh snow only on the upper ledges and hung unequal drips of blue ice from the low bough."
    )
    path = [
        (0, 0, 0),
        (-0.077, 0.021, 0.611),
        (-0.208, 0.128, 1.876),
        (0.273, -0.017, 3.189),
        (0.183, 0.123, 4.221),
        (0.391, 0.146, 5.073),
        (-0.147, 0.154, 6.893),
        (0.39, 0.509, 7.612),
    ]
    tree_core(
        path,
        [0.853, 0.666, 0.564, 0.467, 0.376, 0.34, 0.205, 0.117],
        "634443",
        13,
        7,
        4,
    )
    knot((-0.023, -0.358, 2.184), (0.326, -0.952, 0.116), 0.168, "5f443b", True)
    for j, (a, z, r, h, lean) in enumerate(
        [
            (3.27, 2.39, 4.762, 5.068, 0.079),
            (-0.018, 2.769, 2.872, 5.04, -0.138),
            (4.692, 3.842, 2.766, 6.112, -0.248),
            (1.826, 4.193, 3.297, 6.899, 0.316),
            (0.472, 4.566, 3.488, 6.935, 0.206),
            (3.584, 5.631, 2.832, 7.759, 0.139),
            (5.811, 6.61, 1.257, 8.763, -0.087),
            (2.215, 7.011, 1.134, 9.113, 0.219),
        ]
    ):
        size = 1 - j * 0.085
        start = axis_at(path, z)
        fork = rad(a - lean, r * 0.421, z + 0.948 * size)
        tip = rad(a + lean * 0.36, r * 0.817, z + 1.033 * size)
        bend = rad(a + lean * 0.137, r * 0.873, h - 0.738 * size)
        end = rad(a + lean, r, h)
        rough_bark(
            [start, fork, tip, bend, end],
            [x * size for x in (0.351, 0.298, 0.211, 0.139, 0.057)],
            "664844",
            8,
        )
        snow = [
            start.lerp(fork, 0.525) + rad(a, 0.023, 0.241 * size),
            fork + V(Z) * 0.262 * size,
            tip + V(Z) * 0.216 * size,
        ]
        tube(snow, [0.137 * size, 0.309 * size, 0.241 * size], "dde8f5", 9)
        for k in range(5):
            d = k * 0.223 + 0.027
            p = snow[1].lerp(snow[-1], d)
            length = 0.339 * size * spread(0.734, 1.291)
            ell(
                p,
                (length * 1.214, length, length * 0.745),
                vary("eff7fe", 0.028),
                n=8,
                m=4,
            )
            if j < 5 and k % 3 != 1:
                u = p + rad(a + 1.569, length * 0.792)
                stick(
                    u,
                    u - V(Z) * size * spread(0.499, 1.031),
                    size * 0.087,
                    "a0cde7",
                    size * 0.018,
                    7,
                )
        for k, p in enumerate([fork, tip, bend, end]):
            angle = a + (1 if k % 2 else -1) * spread(0.829, 1.367)
            u = p + rad(angle, spread(0.36, 0.957), spread(0.569, 1.31))
            f = u + rad(a + 0.567, spread(0.23, 0.684), spread(0.397, 1.136))
            rough_bark([p, u, f], [size * 0.137, size * 0.074, 0.014], "6c4739", 6)
            if k != 3:
                stick(
                    u,
                    u + rad(angle + 0.412, spread(0.303, 0.734), spread(0.566, 1.131)),
                    0.053 * size,
                    "744d41",
                    0.014,
                    6,
                )
    for i in range(8):
        p = rad(i * 2.43, spread(0.416, 0.881), 0.058)
        ell(p, (0.546, 0.521, 0.259), vary("deefff", 0.038), n=10, m=5)
    flex(4.91, 9.984, 0.083, 0.028)
