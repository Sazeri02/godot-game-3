"""Plants and terrain for meadow, coast, forest, alpine, canyon and wetland routes."""

from grove import *

GROUPS = []
group = group_into(GROUPS)


def deciduous(
    h, r, c, k, b=wood, lean=0.083, blossom=None, slim=0.793, rootscale=0.121
):
    path = trunk(0.718 * h, r * rootscale, b, lean, lean * 0.739)
    for j in range(k):
        a = 2.3999632 * j + 0.831
        u = 0.69 + 0.108 * sin(2.143 * j)
        w = r * u * (1 - 0.419 * j / k)
        p = (
            w * cos(a) + h * 0.632 * lean,
            w * sin(a),
            h * (0.556 + 0.289 * j / k + 0.062 * cos(j * 2.253)),
        )
        q = (p[0] * 0.627, p[1] * 0.664, p[2] - 0.137 * h)
        tube(
            [path[1 + j % 2], q, p],
            [r * rootscale * 0.687, r * rootscale * 0.502, r * rootscale * 0.198],
            b,
            n=8,
        )
        if detail("Forking twigs, branch collars and a high crown"):
            stick(
                q,
                (q[0] * 1.142 + 0.224, q[1] * 1.239, p[2] + 0.193),
                0.187 * rootscale * r,
                b,
                0.081 * rootscale * r,
                n=7,
            )
        crown(
            p,
            (r * 0.608, r * 0.581, r * 0.671 * slim),
            tone(c, 0.873 + 0.212 * (j / k)),
            3,
            seed=a,
            blossom=blossom if j % 2 == 0 else None,
        )
    crown(
        (h * lean * 0.726, -0.08, h * 0.852),
        (r * 0.726, r * 0.764, r * 0.722 * slim),
        tone(c, 1.083),
        5,
        k * 0.211,
        blossom,
    )


def orchard(h, r, c, fruit, fruit_count=14, ripe=red):
    path = trunk(h * 0.652, r * 0.097, bark, 0.036, 0.047)
    for j in range(4):
        a = j * 0.5 * P
        p = (cos(a) * r * 0.668, sin(a) * r * 0.684, h * (0.612 + 0.044 * (j % 2)))
        stick(path[1], p, r * 0.07, wood, r * 0.032)
        crown(p, (r * 0.523, r * 0.499, r * 0.483), c, 3, j * 0.348)
    crown(
        (0.123, 0.076, h * 0.817),
        (r * 0.884, r * 0.831, r * 0.514),
        tone(c, 1.09),
        5,
        1.23,
    )
    if detail("Individual orchard fruits, leaf pairs, wood knots and harvest socket"):
        for j in range(fruit_count):
            a = T * j / fruit_count
            d = r * (0.788 + 0.295 * abs(cos(2 * a)))
            with at(
                (
                    cos(a) * d,
                    sin(a) * d,
                    h * (0.577 + 0.113 * sin(5 * a) + 0.055 * (j % 2)),
                ),
                (0, 0, a),
            ):
                col = ripe if j % 4 else tone(ripe, 1.121)
                if fruit == "apple":
                    for s in sides:
                        ell((0.021, s * 0.048, -0.032), (0.155, 0.122, 0.149), col, n=9)
                elif fruit == "pear":
                    ell(O, (0.132, 0.133, 0.234), col)
                    ell((0, 0, -0.069), (0.171, 0.163, 0.149), col)
                elif fruit == "lemon":
                    ell(O, (0.184, 0.121, 0.124), lemon, (0, 0.729, 0), n=10)
                else:
                    ell(O, 0.155, col, n=10)
                stick((0, 0, 0.099), (-0.11, 0, 0.303), 0.021, bark, n=6)
                leafbud((-0.043, 0, 0.154), 0.213, green, (0.437, 0, 0.319))
        socket("Harvest", (r, 0, h * 0.611))


def palm(h, reach, c=fern, bend=0.151, n=13, coconut=True):
    path = [
        (h * bend * (k / 10) ** 1.82, 0.069 * h * sin(k * 0.324), h * k / 10)
        for k in range(11)
    ]
    tube(path, [h * (0.031 + 0.009 * cos(k * 0.411)) for k in range(11)], wood, n=10)
    top = path[-1]
    for j in range(n):
        a = T * j / n + 0.113 * sin(j * 6.071)
        d = reach * (0.836 + 0.189 * cos(3 * a))
        z = reach * (0.179 + 0.486 * cos(a * 5) - 0.612 * j / n)
        blade(
            top,
            (d * cos(a), d * sin(a), z),
            0.161 * reach,
            tone(c, 1 + 0.129 * cos(7 * a)),
            0.56,
            0.406,
        )
        if detail("Curved palm ribs, notched blade clusters and trunk scars"):
            with at(top, (0, 0, a)):
                v = V((d * 0.716, 0, z * 0.725 + 0.318 * hypot(d, z)))
                for t in sides:
                    blade(
                        v,
                        (0.29 * d, t * 0.154 * d, z * 0.231 - 0.306 * reach),
                        0.043 * reach,
                        tone(c, 1.178),
                        0.138,
                        0.122,
                    )
    if detail("Segmented trunk collars and coconut bunches"):
        for j, p in enumerate(path[1:-1]):
            cyl(
                p,
                h * (0.0374 + 0.008 * cos((j + 1) * 0.411)),
                h * 0.017,
                bark,
                (bend * 0.123 * j, 0, 1),
                n=10,
            )
        if coconut:
            for x, y in circle(5):
                ell(
                    V(top) + V((0.323 * x, 0.323 * y, -0.188)),
                    (0.229, 0.224, 0.286),
                    bark,
                    n=9,
                )


def bare_tree(h, r, c, seed=0):
    p = trunk(h * 0.764, r, c, 0.051, 0.049)
    for j in range(7):
        a = j * 2.399 + seed
        d = h * (0.283 + 0.044 * cos(j * 1.681))
        u, v = d * cos(a), d * sin(a)
        z = h * (0.462 + 0.379 * j / 7)
        path = [
            p[1 + j // 4],
            (u * 0.611, v * 0.626, z - 0.106 * h),
            (u * 0.873, v * 0.971, z),
            (u, v, z + 0.182 * h),
        ]
        tube(path, [r * 0.593, r * 0.381, r * 0.217, r * 0.059], c, n=8)
        if detail("Forked bare branches, split tops and exposed knots"):
            for s in sides:
                b = a + s * 0.816
                q = (
                    u * 0.763 + cos(b) * 0.119 * h,
                    v * 0.744 + sin(b) * 0.127 * h,
                    z + 0.103 * h,
                )
                tube(
                    [
                        path[1],
                        q,
                        (q[0] + 0.146 * u, q[1] + 0.083 * v, q[2] + 0.111 * h),
                    ],
                    [r * 0.233, r * 0.119, r * 0.027],
                    tone(c, 1.144),
                    n=7,
                )
    stick(p[-1], (0.111 * h, 0.031 * h, h), 0.51 * r, c, r * 0.147)


@group(
    "trees",
    "buttercup_fir cathedral_spruce young_pine summit_fir snow_laden_spruce flag_pine cedar_grove orchard_apple orchard_pear lemon_tree orange_tree summer_oak red_maple copper_beech river_willow birch_clump tall_poplar blossom_cherry coastal_palm banana_palm mediterranean_cypress umbrella_pine old_olive pollarded_plane lightning_snag winter_oak desert_acacia ancient_baobab dragon_tree fallen_spruce",
)
def trees(i, name):
    if i == 0:
        evergreen(8.433, 2.196, 4, "638e38", 0.266, 0.024, 0, 0.176)
        if detail(
            "Pendulous paired fir cones, lichen patch and needles along the roots"
        ):
            for j in range(7):
                a = j * 2.399
                b = 1.32 + 0.22 * sin(3 * a)
                with at((b * cos(a), b * sin(a), 1.767 + 0.168 * cos(j))):
                    stick((0, 0, -0.042), (0, 0, 0.578), 0.024, bark, n=6)
                    for k in range(4):
                        ell(
                            (0, 0, -0.196 + 0.061 * k),
                            (0.091 + 0.014 * k, 0.092 + 0.014 * k, 0.111),
                            tone(wood, 1 - 0.094 * k),
                            n=7,
                            m=4,
                        )
            tuft((0.372, 0.116, 0.081), 0.391, 6, fern)
            ell((0, -0.284, 0.613), (0.126, 0.052, 0.172), bark)
    if i == 1:
        evergreen(12.481, 1.917, 6, cedar, 0.131, -0.024, 0, 0.135)
    if i == 2:
        evergreen(3.762, 1.285, 3, meadow, 0.274, 0.059, 0, 0.194)
        tuft((0.497, -0.033, 0), 0.411, 9, turf)
    if i == 3:
        evergreen(6.217, 1.621, 3, spruce, 0.307, -0.059, 0.646, 0.129)
        for k in range(3):
            stone_piece(
                (k * 0.499 - 0.349, 0.632, 0.061),
                (0.542, 0.712, 0.339 + 0.28 * k),
                basalt,
                k + 0.255,
            )
    if i == 4:
        evergreen(10.784, 3.157, 5, cedar, 0.139, 0.015, 1, 0.234)
    if i == 5:
        p = trunk(9.281, 0.346, bark, 0.226, 0.13)
        for j in range(5):
            a = (0.639 + 0.312 * j, -0.031, 3.194 + 1.206 * j)
            b = (a[0] - 2.689 + j * 0.228, 0.177, a[2] + 0.544)
            tube(
                [a, (-0.791, 0.011, a[2] + 0.161), b], [0.174, 0.096, 0.035], wood, n=9
            )
            pill(
                b,
                (2.036 - j * 0.169, 1.377, 0.741),
                tone(cedar, 0.921 + 0.061 * j),
                (-0.379, 0.126),
                seed=j,
            )
            if detail("Stunted lee side needles and wind-polished trunk tips"):
                pill(
                    (a[0] - 0.63, 0.166, a[2] + 0.619),
                    (1.637 - j * 0.112, 0.97, 0.58),
                    spruce,
                    (-0.33, 0),
                    seed=j,
                )
        crown(p[-1], (1.361, 1.359, 0.786), spruce, 4, 1.433)
    if i == 6:
        for j, (x, y) in enumerate([(-1.273, 0.335), (0.843, 1.014), (1.294, -0.982)]):
            with at((x, y, 0)):
                evergreen(
                    5.937 + j * 1.221,
                    1.526 + j * 0.121,
                    3 + j % 2,
                    [fern, spruce, pine][j],
                    0.236 + 0.037 * j,
                    0.055 * (j - 1),
                )
        for x in row(3, 0.819):
            tuft((x, -0.941, 0.022), 0.467, 6)
    if i == 7:
        orchard(4.519, 2.166, fern, "apple", 18, cherry)
    if i == 8:
        orchard(5.886, 1.839, meadow, "pear", 13, citron)
    if i == 9:
        orchard(3.933, 1.994, green, "lemon", 21)
        for s in sides:
            stick((0.607 * s, 0, 0.011), (0.902 * s, 0, 1.946), 0.069, oak)
    if i == 10:
        orchard(4.182, 2.282, cedar, "orange", 27, orange)
        ring((0, 0, 0.138), 0.883, 0.171, clay)
    if i == 11:
        deciduous(8.682, 3.797, fern, 7, bark, -0.057, None, 0.937, 0.136)
    if i == 12:
        deciduous(7.313, 2.883, "de673b", 5, bark, 0.122, None, 1.266)
    if i == 13:
        deciduous(8.994, 3.241, "aa522d", 6, "81604c", -0.016, None, 1.392)
    if i == 14:
        p = trunk(5.194, 0.641, bark, 0.158, 0.126)
        crown(p[-1], (3.621, 2.973, 1.347), fern, 6, 2.316)
        for j in range(23):
            a = j * 2.399
            x, y = 3.108 * cos(a) + 0.576, 2.762 * sin(a)
            z = 5.418 + 0.291 * sin(j * 2.173)
            v = 1.747 + 0.583 * sin(j * 1.246)
            pill(
                (x, y, z - v + 0.216),
                (0.627, 0.621, v),
                tone(meadow, 0.808 + 0.157 * cos(j * 1.784)),
                (0.181 * cos(a), 0.179 * sin(a)),
                0.106,
                j,
                0.875,
                n=9,
            )
            if detail("Hanging willow whips and flared boughs"):
                tube(
                    [p[2], (x * 0.894, y * 0.81, z), (x, y, z - 0.841)],
                    [0.251, 0.149, 0.039],
                    wood,
                )
                ell(
                    (x + 0.473 * cos(a), y + 0.482 * sin(a), z - v - 0.327),
                    (0.226, 0.252, v * 0.766),
                    moss,
                    n=8,
                )
    if i == 15:
        for j, (x, y) in enumerate([(-0.427, 0.133), (0.229, 0.551), (0.579, -0.223)]):
            h = 5.077 + j * 0.981
            lean = (j - 1) * 0.136
            with at((x, y, 0)):
                p = trunk(h, 0.149, ivory, lean, 0.072, marks=False)
                for k in range(9):
                    v = (k + 0.619) / 11
                    q = V(p[min(2, int(v * 3))]).lerp(
                        V(p[min(3, int(v * 3) + 1)]), v * 3 % 1
                    )
                    ell(
                        q,
                        (0.167, 0.154, 0.03 + 0.024 * (k % 3)),
                        umber,
                        (0, 0.26 * sin(j + k), 0),
                        n=8,
                    )
                crown(p[-1], (1.201, 1.131, 1.81), [lime, meadow, fern][j], 4, j)
    if i == 16:
        p = trunk(8.547, 0.233, bark, 0.028, -0.031)
        for j in range(3):
            k = 1.626 - 0.362 * j
            pill(
                (j * 0.174, 0, 4.527 + 2.034 * j),
                (k, k, 2.886),
                tone(leaf, 0.917 + 0.074 * j),
                (0.111, 0.041),
                0.113,
                j,
                0.878,
                n=13,
            )
        if detail("Pencil crown and high swept branchlets"):
            for a, b in circle(8):
                pill(
                    (1.003 * a, 0.947 * b, 4.446 + 0.831 * a),
                    (0.548, 0.591, 2.127),
                    meadow,
                    (0.281 * a, 0.26 * b),
                    seed=a,
                    n=9,
                )
    if i == 17:
        deciduous(6.372, 2.985, pink, 5, umber, -0.156, blush, 0.722)
    if i == 18:
        palm(7.437, 3.019, green, 0.211, 15)
    if i == 19:
        palm(4.313, 2.711, meadow, -0.08, 11, False)
        with at((0.864, 0.732, 0)):
            palm(2.836, 1.936, fern, 0.219, 7, False)
        stick((-0.363, 0.043, 4.031), (-0.437, -0.283, 2.617), 0.084, fern)
        for j in range(3):
            for x, y in circle(5):
                a = (-0.437, -0.282, 3.479 - 0.214 * j)
                b = (-0.448 + 0.382 * x, -0.282 + 0.369 * y, 3.491 - 0.203 * j)
                curl(
                    [a, (-0.437 + 0.311 * x, -0.282 + 0.317 * y, 3.093 - 0.214 * j), b],
                    0.081,
                    gold,
                    k=8,
                )
    if i == 20:
        trunk(4.426, 0.256, wood)
        lathe(
            O,
            [
                (0.422, 1.023),
                (0.921, 1.691),
                (1.089, 3.269),
                (0.912, 5.633),
                (0.391, 7.763),
                (0.079, 8.962),
            ],
            cedar,
            n=15,
        )
        if detail("Spiraling cypress greenery with clipped tips"):
            for j in range(18):
                a = j * 2.399
                r = 0.747 * (0.937 + 0.234 * sin(j * 0.369) - 0.267 * j / 18)
                pill(
                    (r * cos(a), r * sin(a), 1.987 + j * 0.309),
                    (0.419, 0.387, 0.917),
                    spruce,
                    (0.178, 0.121),
                    seed=j,
                    n=8,
                )
    if i == 21:
        p = trunk(6.812, 0.389, bark, -0.044, 0.091)
        for j, (a, b) in enumerate(circle(6)):
            q = (a * 2.314, b * 2.391, 7.283 + 0.481 * cos(j * 1.72))
            stick(p[2], q, 0.213, wood, 0.112)
            crown(q, (1.911, 1.796, 0.916), spruce if j % 2 else fern, 3, j * 0.102)
        crown((0, 0, 8.266), (2.198, 1.986, 1.03), leaf, 4)
    if i == 22:
        roots(0.466, wood)
        for s in sides:
            tube(
                [
                    (s * 0.188, 0, 0.032),
                    (s * 0.439, -0.061, 0.638),
                    (0.148 * s, -0.189, 1.572),
                    (0.882 * s, 0, 2.723),
                    (1.769 * s, 0.269, 3.004),
                ],
                [0.431, 0.481, 0.324, 0.267, 0.149],
                bark,
            )
            crown((1.682 * s, 0.231, 3.249), (1.536, 1.376, 1.161), "80975e", 5, s)
        crown((0, -0.118, 3.961), (1.841, 1.719, 1.013), "909e62", 4, 1.381)
    if i == 23:
        trunk(3.711, 0.572, "9a7860", 0.026, 0.059)
        for j in range(9):
            a = j * 2.399
            q = (2.118 * cos(a), 2.136 * sin(a), 4.225 + 1.083 * (j % 2))
            stick((0, 0, 2.756), q, 0.273, bark, 0.116)
            pill(q, (1.166, 1.171, 1.231), tone(meadow, 1 - 0.028 * j), seed=a, q=0.616)
    if i == 24:
        bare_tree(6.83, 0.431, "745341", 3.138)
        poly(
            [
                (-0.057, 2.163),
                (-0.12, 3.058),
                (0.105, 3.519),
                (0.073, 4.523),
                (0.194, 3.706),
                (0.103, 3.176),
                (-0.049, 2.892),
            ],
            0.343,
            0.069,
            umber,
            F,
        )
    if i == 25:
        bare_tree(9.671, 0.656, "6e4d44", 1.434)
        for a, b in circle(5):
            pill((0.498 * a, 0.483 * b, 0.114), (0.791, 0.622, 0.397), winter, seed=a)
        if detail("Lying snow on branch elbows and long hanging ice tips"):
            for j in range(7):
                a = j * 2.399 + 1.434
                d = 9.671 * (0.283 + 0.044 * cos(j * 1.681))
                u, v = d * cos(a), d * sin(a)
                z = 9.671 * (0.462 + 0.379 * j / 7)
                p = V((u * 0.611, v * 0.626, z - 1.025))
                pill(p + V((0, 0, 0.213)), (0.681, 0.521, 0.374), white, seed=a, n=9)
                capsule(
                    p + V((0, 0, 0.241)),
                    (u * 0.854, v * 0.921, z + 0.215),
                    0.262,
                    winter,
                    0.17,
                    n=8,
                )
                for k in (-1, 1):
                    stick(
                        (p[0] + k * 0.241, p[1] - 0.243, p[2] + 0.076),
                        (p[0] + k * 0.239, p[1] - 0.246, p[2] - 0.913 + k * 0.238),
                        0.116,
                        ice,
                        0.014,
                        n=7,
                    )
    if i == 26:
        p = trunk(5.243, 0.357, bark, 0.286, 0.156)
        for j in range(7):
            a = j * 2.399
            q = (cos(a) * 3.846 + 0.763, sin(a) * 3.095, 5.611 + 0.353 * sin(j * 4.09))
            tube(
                [p[1 + j % 2], (q[0] * 0.71, q[1] * 0.617, 4.358), q],
                [0.224, 0.112, 0.073],
                wood,
                n=8,
            )
            crown(q, (2.568, 2.163, 0.649), moss if j % 2 else lichen, 3, j)
        crown(p[-1], (3.278, 3.493, 0.882), fern, 3, 1.334)
    if i == 27:
        lathe(
            O,
            [
                (1.781, 0),
                (1.355, 0.917),
                (1.119, 4.912),
                (1.534, 6.712),
                (0.947, 7.183),
            ],
            "a6694e",
            n=15,
        )
        roots(1.251, bark, 8)
        for j in range(7):
            a = j * 2.399
            q = (3.368 * cos(a), 3.289 * sin(a), 8.742 + j % 3)
            tube(
                [
                    (0.583 * cos(a), 0.591 * sin(a), 5.614),
                    (0.831 * q[0], 0.816 * q[1], 7.516),
                    q,
                ],
                [0.543, 0.329, 0.19],
                wood,
            )
            crown(q, (1.726, 1.428, 1.183), leaf, 4, j * 0.194)
    if i == 28:
        p = trunk(3.117, 0.447, wood, 0.028, 0.041)
        for j in range(7):
            a = j * 2.399
            q = (2.342 * cos(a), 2.211 * sin(a), 4.191 + 0.979 * (j % 2))
            tube(
                [p[2], (0.737 * q[0], 0.721 * q[1], 2.826), q],
                [0.271, 0.196, 0.161],
                bark,
            )
            for k, (u, v) in enumerate(circle(13)):
                blade(
                    q,
                    (u * 0.807, v * 0.794, 0.543 + 0.493 * sin(5.713 * k)),
                    0.119,
                    teal if k % 2 else green,
                    bias=0.193,
                )
    if i == 29:
        with at((-3.537, 0, 1.078), (0, 1.414, 0)):
            evergreen(9.611, 2.247, 4, spruce, 0.344, 0.035)
        for k in range(7):
            a = k * T / 7
            stick(
                (-3.485, 0, 1.098),
                (-3.784 + 0.451 * cos(k), 1.363 * sin(a), 1.077 + 1.047 * cos(a)),
                0.167,
                bark,
                0.047,
            )


def berries(p, r, c, k=6):
    with at(p):
        for j in range(k):
            a = j * 2.391
            ell(
                (cos(a) * r, sin(a) * r, r * 0.893 * j / 3),
                r * 0.771,
                tone(c, 0.951 + 0.079 * cos(j * 1.41)),
                n=8,
                m=5,
            )


def hedge(p, w, d, h, c, count, wild=0, fruit=None):
    with at(p):
        for j, x in enumerate(row(count, w / count)):
            z = h * (1 + sin(j * 2.341) * wild * 0.137)
            pill(
                (x, 0, z * 0.433),
                (w / count * 0.687, d * 0.539, z * 0.503),
                tone(c, 1 + 0.051 * sin(j * 7.311)),
                (0.028, 0.119),
                0.06 + 0.051 * wild,
                j * 0.831,
                0.491 + wild * 0.419,
            )
            if detail(
                "Distinct outer leaf bunches, staggered sunlit tips and lower twigs"
            ):
                for k in range(4):
                    a = k * 1.571 + j * 0.493
                    x1 = x + 0.366 * w / count * cos(a)
                    v = 0.412 * d * sin(a)
                    h1 = z * (0.642 + 0.204 * sin(k * 0.823 + j))
                    pill(
                        (x1, v, h1),
                        (w / count * 0.253, d * 0.231, h * 0.212),
                        tone(c, 1.132 + 0.063 * sin(j + k)),
                        seed=a,
                        n=8,
                        m=5,
                    )
                    if fruit:
                        berries((x1, v * 1.244, h1 + 0.048), h * 0.066, fruit, 5)


def fan_leaf(p, reach, n=11, c=leaf):
    with at(p):
        for j in range(n):
            a = (j / (n - 1) - 0.5) * 2.264
            with at(rot=(0, a, 0)):
                ell(
                    (0, 0, 0.508 * reach),
                    (0.154 * reach, 0.063 * reach, 0.512 * reach),
                    tone(c, 1 + 0.052 * cos(j * 1.72)),
                    n=8,
                )
                if detail("Etched radial ribs ending below the tip"):
                    stick(
                        O,
                        (0, -0.064 * reach, 0.831 * reach),
                        0.023 * reach,
                        moss,
                        0.006 * reach,
                        n=6,
                    )


@group(
    "shrubs",
    "box_hedge hawthorn_bank blueberry_brush raspberry_thicket alpine_juniper lavender_row rhododendron flowering_broom fern_clump fan_palm spiral_topiary rose_arch wild_ivy frost_bush sagebrush",
)
def shrub(i, name):
    if i == 0:
        hedge(O, 3.746, 1.151, 1.538, green, 5)
        for x in row(4, 0.883):
            cyl((x, 0, 0.283), 0.093, 0.62, bark)
    if i == 1:
        hedge(O, 4.713, 1.79, 1.814, fern, 6, 0.931, cherry)
        for j, x in enumerate(row(5, 0.88)):
            stick(
                (x, 0, 0.081), (x + 0.166, 0, 1.966 + 0.09 * sin(j)), 0.091, wood, 0.019
            )
            crown((x, 0, 1.594 + 0.116 * cos(j)), (0.533, 0.619, 0.48), meadow, 2, j)
    if i == 2:
        for j, (x, y) in enumerate(circle(6)):
            p = (x * 0.573, y * 0.51, 0.499 + 0.227 * (j % 2))
            pill(p, (0.569, 0.512, 0.532), spruce, seed=j)
            if detail("Prussian berries with silver-blue highlights and outer leaves"):
                for k in (1, 2):
                    q = (x * 0.948 + 0.123 * cos(j), y * 0.852, 0.531 + 0.263 * k)
                    berries(q, 0.109, indigo, 5)
                    leafbud(q, 0.372, leaf, (0.511, 0, k * 2.391))
    if i == 3:
        for j, x in enumerate(row(7, 0.33)):
            path = [
                (x, 0.034, 0.013),
                (x + 0.176, -0.114, 0.669),
                (x - 0.113, 0.157, 1.419 + 0.297 * cos(j * 1.461)),
            ]
            tube(path, [0.034, 0.024, 0.016], wood)
            tuft((x, 0.017, 0.021), 0.524, 6, fern)
            for k in range(6):
                q = V(path[1]).lerp(V(path[2]), 0.19 * k)
                leafbud(
                    q,
                    0.518,
                    meadow if j % 2 else fern,
                    (0.378, 0.131, j * 0.831 + k * 2.731),
                )
                if (
                    detail("Drupes and thorns emerging at each arch of a cane")
                    and k % 2
                ):
                    berries(V(q) + V((0.092, -0.163, -0.08)), 0.083, red, 5)
    if i == 4:
        for j in range(9):
            a = j * 2.399
            with at(
                (0.283 * cos(a), 0.283 * sin(a), 0.216),
                (0, 0.782 + 0.339 * sin(j * 1.67), a),
            ):
                tube(
                    [(0, 0, 0), (0, 0, 0.483), (0.329, 0, 1.242)],
                    [0.071, 0.041, 0.014],
                    bark,
                )
                for k, p in enumerate([(0.027, 0, 0.445), (0.212, 0, 0.891)]):
                    pine_tier(
                        p, 0.487 - k * 0.157, 0.763, green if k else cedar, j, 5, 0.138
                    )
                    if detail("Staggered ground-hugging boughs and juniper fruit"):
                        berries(
                            (0.031, 0.266, -0.016 + k * 0.529 + 0.338), 0.061, navy, 4
                        )
    if i == 5:
        for x in row(5, 0.591):
            with at((x, 0, 0.016)):
                tuft(O, 0.662, 13, "619066")
                for j in range(11):
                    a = j * 2.399
                    v = V(
                        (
                            0.373 * cos(a),
                            0.426 * sin(a),
                            0.824 + 0.247 * sin(j * 4.437) + 0.072 * cos(x * 13),
                        )
                    )
                    stick(O, v, 0.012, green, 0.007, n=5)
                    if detail("Individual violet florets fading toward the stem tips"):
                        for k in range(4):
                            ell(
                                v * (0.867 + 0.056 * k),
                                (0.049, 0.048, 0.067),
                                [purple, "8265ac", lilac, lilac][k],
                                n=6,
                                m=4,
                            )
    if i == 6:
        crown((0, 0, 0.781), (1.134, 1.057, 0.904), green, 7, 1.257)
        if detail("Rhododendron trusses with five-petalled cups"):
            for j in range(12):
                a = j * 2.399
                q = (cos(a) * 0.984, sin(a) * 0.932, 1.134 + 0.432 * sin(j * 0.912))
                with at(q, (0, 1.117, a)):
                    for x, y in circle(3):
                        flower(
                            (x * 0.149, y * 0.162, 0),
                            0.198,
                            pink if j % 3 else rose,
                            ivory,
                            5,
                        )
    if i == 7:
        for j in range(15):
            a = j * 2.399
            v = V((0.921 * cos(a), 0.781 * sin(a), 1.13 + 0.416 * cos(4 * a)))
            tube([O, v * 0.391 + V((0, 0, 0.119)), v], [0.039, 0.031, 0.012], fern, n=6)
            if detail("A scatter of gold blossoms over thin green shoots"):
                for k in range(5):
                    p = v * (0.426 + 0.127 * k)
                    ell(p, (0.097, 0.118, 0.073), gold if k % 2 else lemon, n=7, m=5)
                    leafbud(p, 0.241, leaf, (0.379, 0, a - k * 2.817))
    if i == 8:
        for j in range(9):
            with at(rot=(0, 0, j * 2.399), scale=0.792 + 0.247 * cos(j * 3.473)):
                pts = bez(
                    [(0, 0, 0), (0.134, 0, 0.822), (0.761, 0, 1), (0.991, 0, 0.466)], 11
                )
                tube(pts, 0.018, green, n=6)
                if detail(
                    "Pinnae arranged in opposing tapered pairs on curved fern stems"
                ):
                    for k, p in enumerate(pts[3:]):
                        for s in sides:
                            leafbud(
                                p,
                                0.389 - 0.031 * k,
                                leaf if k < 4 else meadow,
                                (0.297 - k * 0.086, 0, s * 1.041 - P / 2),
                            )
    if i == 9:
        trunk(1.516, 0.289, wood)
        for j in range(7):
            a = j * 2.399
            q = V((1.103 * cos(a), 1.106 * sin(a), 1.296 + 0.886 * (j % 2)))
            stick((0, 0, 1.014), q, 0.048, leaf, 0.031)
            with at(q, (0.715 + j % 2 * 0.342, 0, a + P / 2)):
                fan_leaf(O, 1.278, 8, tone(green, 1 + 0.039 * j))
    if i == 10:
        pot(O, 0.514, 0.678, clay)
        trunk(2.711, 0.098, bark, 0.006, 0.011)
        for j in range(33):
            a = j * 0.551
            r = 0.641 - j * 0.014
            pill(
                (r * cos(a), r * sin(a), 0.921 + 0.078 * j),
                (0.357 - 0.0037 * j, 0.333 - 0.0028 * j, 0.387 - 0.003 * j),
                tone(fern, 1 + 0.007 * j),
                seed=a,
                n=8,
                m=5,
            )
        if detail("Round terminal bud and broad stone planter trim"):
            crown((0, 0, 3.694), (0.296, 0.289, 0.318), meadow, 4)
            ring((0, 0, 0.538), 0.495, 0.035, honey)
    if i == 11:
        for s in sides:
            for y in row(2, 0.522):
                cyl((s * 1.212, y, 1.291), 0.041, 2.589, pine)
            for z in row(6, 0.378):
                cyl((s * 1.206, 0, 1.367 + z), 0.026, 0.563, pine, Y)
        for y in row(2, 0.522):
            arc((0, y, 2.596), 1.213, 0.055, pine)
        for j in range(28):
            if j < 12:
                x, z = 1.176 * (-1 if j % 2 else 1), 0.322 + 0.396 * (j // 2)
            else:
                a = (j - 12) * P / 15
                x, z = 1.211 * cos(a), 2.594 + 1.217 * sin(a)
            ell((x, 0, z), (0.286, 0.428, 0.338), green if j % 2 else fern, n=9)
            if detail(
                "Layered rose blossoms, alternating buds and intertwining leaves"
            ):
                flower(
                    (x, -0.333, z),
                    0.193,
                    rose if j % 4 else pink,
                    red,
                    6,
                    (1.158, 0, 0.168),
                )
                ell((x + 0.159, -0.321, z + 0.212), 0.093, red)
    if i == 12:
        for j, x in enumerate(row(6, 0.331)):
            h = 1.131 + 0.892 * (1 + cos(j * 2.81))
            curve = [
                (x, 0.106, 0),
                (x + 0.317, 0.032, h * 0.311),
                (x - 0.137, -0.081, h * 0.672),
                (x + 0.021, 0, h),
            ]
            tube(curve, 0.022, bark, n=6)
            if detail("Ivy hearts in two ranks and corkscrew tips"):
                for k, p in enumerate(bez(curve, 11)):
                    with at(p, (0.162, 0, (-1) ** k * 0.316)):
                        poly(
                            [
                                (-0.169, 0.033),
                                (-0.204, -0.058),
                                (0, -0.261),
                                (0.201, -0.066),
                                (0.179, 0.069),
                                (0, 0.017),
                            ],
                            0.018,
                            0.031,
                            fern if k % 2 else leaf,
                            F,
                        )
                        stick(
                            (0, -0.041, 0.017), (0, -0.03, -0.193), 0.009, meadow, n=5
                        )
    if i == 13:
        for j, (x, y) in enumerate(circle(7)):
            p = (0.71 * x, 0.731 * y, 0.433 + 0.367 * (j % 2))
            pill(p, (0.758, 0.729, 0.556), spruce, seed=j)
            if detail("Snow-capped azalea mounds and red berries"):
                pill((p[0], p[1], p[2] + 0.317), (0.719, 0.705, 0.392), winter, seed=j)
                berries((x * 1.361, y * 1.384, p[2]), 0.081, red, 4)
    if i == 14:
        for j in range(13):
            a = j * 2.399
            with at(rot=(0, 0.636 + 0.561 * sin(3 * a), a)):
                cyl((0, 0, 0.507), 0.04, 1.032, wood, r2=0.014, n=7)
                if detail("Dusty sage spikes, seed pods and small secondary leaves"):
                    for x in sides:
                        for k in range(3):
                            ell(
                                (0.072 * x, 0, 0.403 + 0.248 * k),
                                (0.083, 0.139, 0.294),
                                "899663",
                                (0, 0.414 * x, 0),
                                n=7,
                            )
                    berries((0, 0, 1.067), 0.051, sand)


def petal_ring(n, r, c, angle=0.159, h=0.019, phase=0, width=0.214, thick=0.121):
    for j in range(n):
        a = j * T / n + phase
        with at(rot=(0, 0, a), scale=r):
            ell(
                (0.548 * cos(angle), 0, h / r + 0.528 * sin(angle)),
                (0.527, width, thick),
                tone(c, 1 + 0.043 * cos(j * 1.617)),
                (0, -angle, 0.07 * sin(a * 4.612)),
                n=9,
                m=6,
            )


def stem(h, r, c=fern, leaves=3, offset=0.153):
    path = bez(
        [
            (0, 0, 0.01),
            (-offset * 0.472, 0, h * 0.408),
            (offset * 0.217, 0, h * 0.712),
            (offset, 0, h),
        ],
        9,
    )
    tube(path, [r * (1.022 - j * 0.037) for j in range(len(path))], c, n=7)
    for j in range(leaves):
        q = path[2 + j % 5]
        a = j * 2.399 + 1.429
        blade(
            q,
            (h * 0.317 * cos(a), h * 0.333 * sin(a), h * 0.073),
            h * 0.094,
            tone(c, 1.11 + 0.061 * sin(j)),
            0.264,
            0.431,
        )
    if detail("Calyx leaves and pale stem collar"):
        for j in range(3):
            leafbud(path[-2], r * 5.97, tone(c, 1.183), (0.566, 0, T * j / 3))
        ell(path[-1], (r * 2.979, r * 2.977, r * 1.889), green, n=8)
    return path[-1]


def bloom(kind, r, c):
    if kind == "daisy":
        flower(O, r, white, lemon, 11)
        if detail("Daisy pollen dots and a lower petal ring"):
            petal_ring(9, r * 0.933, "ffeedf", -0.094, 0.001, 0.162)
            for a, b in circle(7):
                ell(
                    (r * 0.196 * a, r * 0.198 * b, r * 0.404), 0.062 * r, gold, n=6, m=4
                )
    if kind == "sun":
        disk((0, 0, r * 0.206), r * 0.522, r * 0.287, bark, Z)
        petal_ring(15, r, gold, 0.087, 0, 0.016, 0.157)
        if detail("Alternating sunflower rays and spiral face seeds"):
            petal_ring(15, r * 0.981, lemon, 0.167, 0.013, 0.192, 0.165)
            for j in range(34):
                d = r * 0.428 * sqrt(j / 34)
                ell(
                    (cos(j * 2.4) * d, sin(j * 2.4) * d, 0.364 * r),
                    r * 0.064,
                    wood if j % 2 else choc,
                    n=6,
                    m=4,
                )
    if kind == "poppy":
        petal_ring(5, r, red, 0.245, 0.032, 0, 0.491, 0.122)
        petal_ring(4, r * 0.749, cherry, 0.487, 0.056, 0.432, 0.539, 0.142)
        ell((0, 0, 0.218 * r), (0.296 * r, 0.296 * r, 0.266 * r), ink)
        if detail("Poppy anthers and striped seedpod lines"):
            for a, b in circle(11):
                ell((a * 0.286 * r, b * 0.286 * r, 0.437 * r), 0.071 * r, lemon, n=7)
    if kind in ("tulip", "rose", "crocus"):
        a = {"tulip": 1.041, "rose": 0.517, "crocus": 0.917}[kind]
        petal_ring(6, r, c, a, 0, 0.113, 0.419, 0.174)
        petal_ring(5, r * 0.854, tone(c, 1.146), a + 0.273, 0.041, 0.59, 0.371, 0.179)
        if detail("Overlapping inner petals and golden floral eye"):
            if kind == "rose":
                petal_ring(5, r * 0.693, pink, 1.057, r * 0.216, 0.233, 0.37, 0.231)
                petal_ring(4, r * 0.422, rose, 1.2, r * 0.412, 0.584, 0.42, 0.292)
            else:
                for x, y in circle(4):
                    capsule(
                        (0, 0, 0.189 * r),
                        (r * x * 0.168, r * y * 0.18, r * 0.843),
                        r * 0.04,
                        gold,
                    )
            ell((0, 0, r * 0.664), r * 0.177, lemon)
    if kind == "daffodil":
        petal_ring(6, r, lemon, 0.116, 0, 0, 0.324)
        lathe(
            O,
            [
                (0.314 * r, 0),
                (0.286 * r, 0.581 * r),
                (0.437 * r, 0.834 * r),
                (0.36 * r, 0.813 * r),
                (0.219 * r, 0.57 * r),
            ],
            gold,
            n=12,
        )
        if detail("Trumpet rim and daffodil filaments"):
            ring((0, 0, 0.817 * r), 0.387 * r, 0.073 * r, lemon)
            ell((0, 0, 0.585 * r), 0.14 * r, orange)


@group(
    "wildflowers",
    "valley_daisies sunflower scarlet_poppies rose_stem tulip_cluster daffodils spring_crocus mountain_lupine bluebells foxglove dandelion_seedhead edelweiss irises clover_flowers snowdrops",
)
def wildflowers(i, name):
    if i < 7:
        n = [7, 1, 4, 1, 5, 4, 6][i]
        for j in range(n):
            a = 2.399 * j
            p = [0.459, 0, 0.383, 0, 0.391, 0.411, 0.291][i] * (
                j / max(1, n - 1)
            ) ** 0.5
            h = [0.47, 1.976, 0.692, 0.941, 0.573, 0.549, 0.349][i] * (
                0.953 + 0.149 * sin(a * 1.834)
            )
            r = [0.143, 0.381, 0.163, 0.233, 0.157, 0.178, 0.119][i]
            with at((p * cos(a), p * sin(a), 0), (0, 0, 0.39 * j)):
                q = stem(h, h * 0.0185 if i != 3 else 0.018, green, 3 + i % 2, 0.14 * h)
                with at(
                    q,
                    (
                        [0.621, 1.16, 0.337, 0.592, 0.168, 0.925, 0.162][i]
                        + 0.223 * sin(j * 3.17),
                        0.469 * cos(3 * a) + 0.127,
                        0,
                    ),
                ):
                    bloom(
                        [
                            "daisy",
                            "sun",
                            "poppy",
                            "rose",
                            "tulip",
                            "daffodil",
                            "crocus",
                        ][i],
                        r,
                        [
                            white,
                            lemon,
                            red,
                            rose,
                            [red, gold, blush][j % 3],
                            gold,
                            lilac,
                        ][i],
                    )
                if i == 3:
                    for k in range(4):
                        t = -1 if k % 2 else 1
                        off = 0.14 * h
                        root = V(
                            bez(
                                [
                                    (0, 0, 0.01),
                                    (-off * 0.472, 0, h * 0.408),
                                    (off * 0.217, 0, h * 0.712),
                                    (off, 0, h),
                                ],
                                9,
                            )[k + 2]
                        )
                        stick(
                            root,
                            root + V((0.072 * t, 0, 0.047)),
                            0.017,
                            bark,
                            0.003,
                            n=6,
                        )
    if i in (7, 9):
        for j, x in enumerate(row(3, 0.274)):
            with at((x, 0.133 * cos(j * 4.27), 0), (0, 0.129 * (j - 1), 0)):
                h = 0.961 + 0.264 * (j % 2)
                p = stem(h, 0.019, green, 5, 0.072)
                for k in range(18 if i == 7 else 13):
                    a = k * 2.399
                    z = 0.523 * h + 0.032 * h * k
                    r = 0.131 * (1 - 0.024 * k)
                    with at(
                        (0.064 + cos(a) * r * 0.351, sin(a) * r * 0.471, z), (0, 0, a)
                    ):
                        if i == 7:
                            ell(
                                (0.053, 0, 0),
                                (r * 0.674, r * 0.613, r * 0.473),
                                purple if k < 9 else lilac,
                                n=8,
                            )
                            if detail("Two-tone lupine flags, wings and pinched keel"):
                                ell(
                                    (0.059, 0, 0.047),
                                    (r * 0.621, r * 0.414, r * 0.398),
                                    lilac if k < 12 else pink,
                                    n=8,
                                )
                        else:
                            stick((0, 0, 0), (r, 0, -0.061), r * 0.337, rose, r * 0.513)
                            disk((r + 0.011, 0, -0.064), r * 0.407, 0.033, blush, X)
                            if detail("Pale foxglove throats and speckled inner lip"):
                                for u in sides:
                                    ell(
                                        (r + 0.034, 0.021 * u, -0.078),
                                        0.011,
                                        purple,
                                        n=6,
                                        m=4,
                                    )
    if i == 8:
        for j, x in enumerate(row(4, 0.216)):
            with at((x, j % 2 * 0.181, 0), (0, 0.293 * sin(j), 0)):
                q = stem(0.675, 0.012, leaf, 3, 0.079)
                for k in range(5):
                    a = k * 2.399
                    p = V(q) + V((0.101 * cos(a), 0.11 * sin(a), -0.059 * k))
                    stick((q[0], 0, p.z + 0.061), p, 0.006, green, n=6)
                    with at(p, scale=0.101):
                        lathe(
                            O,
                            [
                                (0.598, -1.141),
                                (0.386, -0.821),
                                (0.361, -0.324),
                                (0.207, 0),
                            ],
                            blue,
                            n=9,
                            cap=False,
                        )
                        if detail("Fluted bluebell petals and drooping pollen tips"):
                            for u, v in circle(5):
                                ell(
                                    (u * 0.436, v * 0.436, -1.077),
                                    (0.199, 0.217, 0.221),
                                    sky,
                                    n=6,
                                    m=4,
                                )
                            ell((0, 0, -1.113), 0.179, gold)
    if i == 10:
        q = stem(0.698, 0.012, fern, 5, 0.107)
        ell(q, 0.063, wood)
        if detail("Seed sphere with individual pale parachutes on thin stalks"):
            for j in range(64):
                z = (j + 0.5) / 32 - 1
                a = 2.399 * j
                v = V((sqrt(1 - z * z) * cos(a), sqrt(1 - z * z) * sin(a), z))
                p = V(q) + v * 0.209
                stick(q, p, 0.003, cream, n=5)
                ell(p, (0.047, 0.045, 0.029), white, aim(v), n=7, m=4)
    if i == 11:
        tuft(O, 0.268, 11, "829b6a")
        for j, (x, y) in enumerate(circle(4)):
            p = (0.158 * x, 0.168 * y, 0.341 + 0.061 * (j % 2))
            stick(O, p, 0.011, fern)
            with at(p, (0.449, 0, j * 1.631)):
                petal_ring(7, 0.166, white, 0.116, 0.013, 0, 0.261)
                if detail(
                    "Woolly secondary bracts and clusters of golden center florets"
                ):
                    petal_ring(5, 0.101, ice, 0.197, 0.029, 0.36, 0.226)
                    for u, v in circle(5):
                        ell((0.037 * u, 0.039 * v, 0.062), 0.024, gold, n=7, m=4)
    if i == 12:
        for j, x in enumerate(row(3, 0.314)):
            with at((x, 0.177 * (j % 2), 0)):
                q = stem(0.821 + 0.187 * (j % 2), 0.019, leaf, 2, 0.054)
                for k in (-1, 0, 1):
                    blade(O, (0.291 * k, 0.093, 0.73), 0.074, fern, 0.317, 0.031)
                with at(q):
                    petal_ring(3, 0.213, lilac, 0.967, 0.049, 0, 0.462, 0.239)
                    petal_ring(3, 0.254, indigo, -0.718, 0.037, 1.071, 0.389, 0.126)
                    if detail("Iris standards, falls and amber beards"):
                        petal_ring(3, 0.128, gold, -0.314, 0.071, 1.071, 0.119, 0.177)
    if i == 13:
        for j in range(13):
            a = j * 2.399
            with at((j * 0.037 * cos(a), j * 0.038 * sin(a), 0), (0, 0, a)):
                p = (0.107, 0, 0.291 + 0.094 * cos(a))
                stick(O, p, 0.008, green)
                for u in range(3):
                    leafbud((0.041, 0.018, 0.133), 0.21, leaf, (0.261, 0, T * u / 3))
                if detail("Round clover heads, creamy tips and trefoil stems"):
                    for x, y in circle(6):
                        ell(
                            (p[0] + x * 0.044, y * 0.045, p[2]),
                            (0.031, 0.033, 0.059),
                            pink if j % 3 else white,
                            n=7,
                            m=4,
                        )
                    ell(p, 0.056, blush, n=8)
    if i == 14:
        for j in range(5):
            a = j * 2.399
            with at((0.174 * cos(a), 0.143 * sin(a), 0), (0, 0, a)):
                v = 0.444 + 0.114 * (j % 2)
                curl(
                    [O, (-0.102, 0, v * 1.669), (0.145, 0, v * 1.183), (0.141, 0, v)],
                    0.009,
                    leaf,
                )
                ell((0.141, 0, v), (0.034, 0.038, 0.063), fern)
                if detail("Drooping white petals and upright snowdrop leaves"):
                    for x, y in circle(3):
                        ell(
                            (0.141 + x * 0.031, y * 0.031, v - 0.087),
                            (0.046, 0.042, 0.085),
                            white,
                            n=8,
                        )
                    blade(O, (0.103, 0.127, 0.281), 0.051, green, bias=0.049)


@group(
    "grass",
    "pasture_tuft verge_strip bent_grass wheat_patch marsh_reeds cattails pampas_grass alpine_sedge hay_swath trampled_tracks",
)
def grasses(i, name):
    if i == 0:
        tuft(O, 0.581, 13, meadow)
        if detail("New shoots and seed tips"):
            for t in sides:
                tuft((0.319 * t, -0.146, 0), 0.287, 6, fern)
    if i == 1:
        for j, x in enumerate(row(10, 0.311)):
            tuft(
                (x, 0.118 * cos(j * 2.019), 0),
                0.364 + 0.162 * cos(3.071 * j),
                8,
                fern if j % 3 else turf,
            )
            if detail("Alternating fine meadow tufts and white flecks"):
                tuft((x, -0.184, 0.016), 0.213, 5, meadow)
                if j % 3 == 0:
                    flower((x, 0.131, 0.225), 0.076, white, k=5)
    if i == 2:
        for j, (u, v) in enumerate(circle(7)):
            tuft((0.471 * u, 0.426 * v, 0), 0.719 + 0.18 * v, 9, leaf, wind=0.979)
        if detail("Wind-blown ears with curved stems"):
            for j, x in enumerate(row(6, 0.214)):
                p = (x + 0.599, 0.112 * cos(j), 0.751 + 0.161 * sin(j))
                curl([(x, 0, 0), (x + 0.109, 0.061, 0.639), p], 0.009, leaf)
                ell(p, (0.029, 0.034, 0.153), sand, (0, 0.771, 0), n=8)
    if i in (3, 4, 5, 6):
        for j in range([22, 19, 8, 13][i - 3]):
            a = 2.399 * j
            r = 0.116 * sqrt(j)
            h = [1.039, 1.584, 1.904, 1.597][i - 3] * (0.889 + 0.197 * sin(j * 2.719))
            with at(
                (r * cos(a), r * sin(a), 0),
                (0, 0.121 * sin(3 * a) + (0.246 if i == 6 else 0.023), a),
            ):
                col = [gold, fern, green, sand][i - 3]
                cyl((0, 0, h * 0.463), 0.017, h * 0.927, col, r2=0.012, n=6)
                blade((0, 0, 0.138), (0.238, 0.021, h * 0.569), 0.056, col, bias=0.197)
                if detail("Specialized seedheads, blade pairs and dry sheaths"):
                    blade(
                        (0, 0, 0.041),
                        (-0.273, 0.044, h * 0.717),
                        0.051,
                        tone(col, 1.186),
                        bias=0.211,
                    )
                    if i == 3:
                        for k in range(7):
                            ell(
                                ((-1) ** k * 0.027, 0, h * 0.869 + k * 0.039),
                                (0.028, 0.022, 0.061),
                                sand if k % 2 else honey,
                                (0, (-1) ** k * 0.459, 0),
                                n=6,
                                m=4,
                            )
                    if i == 4:
                        blade(
                            (0, 0, h * 0.751), (0.211, 0.123, h * 0.283), 0.061, meadow
                        )
                    if i == 5:
                        cyl((0, 0, h * 0.971), 0.073, h * 0.209, bark, b=0.031)
                        cyl((0, 0, h * 1.086), 0.014, 0.256, wood)
                    if i == 6:
                        for k in range(7):
                            ell(
                                (
                                    0.067 * cos(k * 2.399),
                                    0.061 * sin(k * 2.399),
                                    h * 0.913 + 0.071 * k,
                                ),
                                (0.069, 0.073, 0.211),
                                cream if k % 2 else ivory,
                                (0.144, 0.219, 0),
                                n=7,
                            )
    if i == 7:
        note(ground=0)
        stone_piece(O, (0.482, 0.293, 0.234), stone)
        for j, a in enumerate([0.391, 2.17, 3.447, 5.567]):
            tuft((0.481 * cos(a), 0.278 * sin(a), 0.076), 0.312, 8, fern)
        if detail("Starry alpine petals between the grass blades"):
            for x, y in circle(3):
                flower((0.299 * x, 0.209 * y, 0.22), 0.083, white, k=5)
    if i == 8:
        for j, y in enumerate(row(8, 0.446)):
            pill(
                (0.063 * cos(j * 1.71), y, 0.123),
                (0.391, 0.396, 0.184),
                honey if j % 2 else sand,
                seed=j,
            )
            if detail("Cut stalks and tangled grass laid across the swath"):
                for x in row(6, 0.14):
                    stick(
                        (x - 0.176, y - 0.196, 0.219),
                        (x + 0.061, y + 0.293, 0.308),
                        0.023,
                        gold,
                        n=6,
                    )
    if i == 9:
        for j in range(8):
            for t in range(3):
                x = (t - 1) * 1.106
                tuft((x, 0.338 * (j - 3.5), 0.013), 0.44 if t else 0.339, 7, leaf)
                if detail("Downward pressed blades along two tire paths") and t < 2:
                    with at((x + 0.554, 0.347 * (j - 3.5), 0.019), scale=(1, 1, 0.19)):
                        tuft(O, 0.41, 9, lichen, wind=0.171)


def flakes(p, scale, c=gray, n=8):
    with at(p, scale=scale):
        for j in range(n):
            a = j * 2.399
            r = 0.131 + 0.057 * sin(3.51 * j)
            q = 0.717 + 0.313 * cos(j * 1.341)
            stone_piece(
                (q * cos(a), q * sin(a), r * 0.296),
                (r * 1.522, r, r * 0.731),
                tone(c, 1 + 0.061 * sin(a * 3.328)),
                j * 0.667,
                0.611,
                (0, 0.211, a),
                True,
            )


def rock_moss(p, r, c=moss, n=4):
    with at(p, scale=r):
        for j in range(n):
            a = j * 2.399
            pill(
                (0.561 * cos(a), 0.551 * sin(a), -0.034 + 0.06 * cos(j)),
                (0.654, 0.528, 0.176),
                tone(c, 1 + 0.131 * sin(j * 1.234)),
                seed=j * 1.09,
                q=0.721,
                n=9,
                m=5,
            )


def basalt_pillar(p, r, h, c=basalt, l=0, s=0, n=6):
    with at(p, (0, l, s)):
        cyl((0, 0, h * 0.5), r, h, c, b=0.043, n=n, r2=0.941 * r)
        if detail("Split basalt seams and weathered summit"):
            cyl(
                (0, 0, h - 0.088),
                r * 0.978,
                0.219,
                tone(c, 1.129),
                n=n,
                r2=0.89 * r,
                b=0.031,
            )
            for z in (0.33, 0.73):
                cyl((0, 0, z * h), r * (1.009 - 0.061 * z), 0.081, tone(c, 0.831), n=n)


def stratum(p, r, h, c, s, n=5, q=0.58):
    with at(p):
        for j in range(n):
            d = h / n
            f = 1 - 0.279 * (j / n) + 0.157 * cos(j * 2.361 + s)
            pill(
                (r[0] * 0.089 * sin(j * 2.4), r[1] * 0.072 * cos(j), d * (j + 0.472)),
                (r[0] * f, r[1] * f, d * 0.681),
                tone(c, 1 + 0.133 * sin(4.959 * j + s)),
                (0.171, 0.122),
                0.102,
                j * 0.863 + s,
                q,
                n=10,
                m=6,
                faceted=True,
            )
        if detail("Sedimentary ledge, light mineral stripe and undercut cap"):
            pill(
                (0, 0, h * 0.612),
                (r[0] * 0.927, r[1] * 0.934, h * 0.04),
                tone(c, 1.267),
                seed=s + 0.771,
                q=0.463,
                n=10,
                m=5,
            )
            stone_piece(
                (0, 0, h),
                (r[0] * 0.896, r[1] * 0.786, h * 0.122),
                tone(c, 0.923),
                s,
                0.578,
                hard=True,
            )


def crystal(p, r, h, c=sky, rot=None):
    with at(p, rot):
        cyl((0, 0, h * 0.419), r, h * 0.846, c, n=6, b=0.008, r2=r * 0.881)
        cyl(
            (0, 0, h * 0.92),
            r * 0.893,
            0.171 * h,
            tone(c, 1.136),
            n=6,
            r2=0.019,
            b=0.006,
        )
        if detail("Bright cleavage facets and short secondary prisms"):
            cyl((0, 0, h * 0.721), r * 0.914, 0.051 * h, tone(c, 1.131), n=6)
            cyl(
                (r * 0.639, r * 0.376, h * 0.273),
                r * 0.474,
                h * 0.517,
                tone(c, 0.919),
                r2=0.046,
                n=5,
            )


@group(
    "rocks",
    "road_gravel skipping_stones glacial_erratic lichen_boulder split_granite balancing_stack river_stepping_stones shale_fan quartz_cluster geode basalt_outcrop slate_obelisk sandstone_mushroom gold_ore iron_vein trail_cairn moss_slab scree_bank volcanic_bomb fossil_rock",
)
def rocks(i, name):
    if i == 0:
        for j in range(17):
            r = 0.043 + 0.057 * (1 + sin(7.161 * j))
            x = 0.39 * (1 + j * 0.927) ** 0.5
            stone_piece(
                (x * cos(j * 2.391), x * 0.31 * sin(j * 2.391), r * 0.511),
                (r, r * 0.784, r * 0.657),
                [stone, gray, sand][j % 3],
                j,
                0.723,
                hard=True,
            )
        if detail("Three amber pebbles and tiny dark gravel at the wheel edge"):
            flakes((0.218, 0.122, -0.009), 0.382, wood)
    if i == 1:
        for j, (x, y) in enumerate(circle(5)):
            stone_piece(
                (x * 0.337, y * 0.337, 0.088 + 0.036 * (j % 2)),
                (0.226, 0.211, 0.091 + 0.031 * (j % 2)),
                [gray, stone, basalt][j % 3],
                j,
                q=0.961,
            )
        if detail("Wet sheen rings, off-center resting pebble and a quartz scar"):
            pill(
                (0.028, 0.035, 0.241),
                (0.489, 0.308, 0.159),
                slate,
                (0.145, 0.068),
                0.075,
                2.115,
                0.936,
                rot=(0.071, 0.613, 0.443),
            )
            tube(
                [
                    (-0.281, -0.087, 0.486),
                    (-0.166, -0.123, 0.475),
                    (-0.056, -0.164, 0.447),
                ],
                0.013,
                cream,
                n=6,
            )
    if i in (2, 3):
        c = gray if i == 2 else stone
        stone_piece(
            (0, 0, 1.314 if i == 2 else 0.826),
            (2.082, 1.732, 1.809 if i == 2 else 1.096),
            c,
            i * 0.622,
            0.746 if i == 2 else 0.621,
            (0.119, 0.233, i * 0.486),
        )
        if detail("Partly buried foot stones with tufted seam and weathering"):
            for s in sides:
                stone_piece(
                    (1.626 * s, -0.621, 0.271),
                    (0.781, 0.569, 0.583),
                    tone(c, 0.911),
                    s * 1.231,
                )
            if i == 3:
                rock_moss((-0.138, -0.103, 1.754), (1.783, 1.481, 0.996), moss, 6)
                tuft((1.299, -1.014, 0.199), 0.718, 9, fern)
                for j in range(8):
                    pill(
                        (1.476 - 0.117 * j, -0.707 - 0.108 * j, 1.329 + 0.127 * sin(j)),
                        (0.242, 0.261, 0.163),
                        lichen,
                        n=8,
                        m=5,
                    )
            else:
                flakes((0, 0.14, 0), 1.926, stone)
                tube(
                    [
                        (-0.369, -1.688, 1.497),
                        (0.337, -1.673, 1.616),
                        (1.179, -1.379, 1.742),
                        (1.921, -0.421, 1.897),
                    ],
                    0.038,
                    ivory,
                )
    if i == 4:
        for s in sides:
            with at((s * 1.022, 0, 0.836), (0, 0.141 * s, 0)):
                stone_piece(
                    O, (0.932, 1.33, 1.434 + s * 0.116), gray, s, 0.391, hard=True
                )
                if detail("Shattered splinters, yellow lichen and a dark fracture gap"):
                    for j in range(3):
                        stone_piece(
                            (s * 0.673, -1.063 + j * 0.393, 0.013),
                            (0.441, 0.447, 0.511 + j * 0.161),
                            stone,
                            j,
                            0.426,
                            hard=True,
                        )
        flakes((0, -1.096, -0.141), 0.817, basalt, 7)
    if i == 5:
        for j, (z, x, r, h) in enumerate(
            [
                (0.731, 0, 1.527, 1.031),
                (2.271, 0.316, 0.944, 0.831),
                (3.511, -0.183, 1.533, 0.781),
                (4.666, 0.346, 0.579, 0.466),
            ]
        ):
            stone_piece(
                (x, 0, z),
                (r, r * 0.856, h),
                [stone, gray, "948582", slate][j],
                j,
                0.661,
                (0.152, 0.193 * (-1) ** j, 0.711),
            )
        if detail("Lichen caps and balancing chips on the overhang"):
            rock_moss((-0.621, -0.068, 4.162), (0.897, 0.726, 0.387))
            for x in (-1.716, 1.329):
                tuft((x, -0.391, 0.148), 0.538)
    if i == 6:
        for j in range(6):
            x = 0.615 * sin(j * 2.481)
            y = (j - 2.5) * 1.151
            stone_piece(
                (x, y, 0.083),
                (0.991, 0.627, 0.248 + 0.087 * (j % 2)),
                [stone, basalt, "9a8382"][j % 3],
                j,
                0.642,
            )
            if detail("Reed companions, wet stone rims and individual moss pads"):
                if j % 2:
                    tuft((x + 0.784, y - 0.141, 0.114), 0.484, 6)
                else:
                    rock_moss((x - 0.316, y, 0.293), (0.426, 0.386, 0.141))
        note(ground=0)
    if i == 7:
        for j in range(6):
            stone_piece(
                (-0.829 + 0.367 * j, 0.227 * sin(j * 4.177), 0.611),
                (0.189, 1.116, 1.437),
                tone(slate, 1 + 0.074 * cos(j)),
                j,
                0.438,
                (0.061, 0.272 + j * 0.067, 0.183),
                True,
            )
        if detail("Shale chips and fine sediment in the crevices"):
            flakes(O, 1.188, gray, 13)
            tuft((-1.162, -0.713, 0.132), 0.399, 7, lichen)
    if i == 8:
        stone_piece((0, 0, 0.148), (1.588, 1.164, 0.477), basalt, 2, hard=True)
        for j in range(11):
            a = 2.399 * j
            crystal(
                (0.813 * cos(a), 0.671 * sin(a), 0.274),
                0.279 + 0.11 * cos(j),
                1.273 + 0.536 * cos(j * 2.17),
                [ice, sky, teal][j % 3],
                (0.21 * cos(a), 0.381 * sin(a), a),
            )
    if i == 9:
        stone_piece((0, 0.123, 1.062), (1.481, 0.851, 1.333), slate, 5, 0.812)
        ell((0, -0.469, 1.143), (1.299, 0.436, 1.189), lilac)
        ell((0, -0.591, 1.153), (1.118, 0.387, 1.004), indigo)
        for j, (x, y) in enumerate(circle(13)):
            crystal(
                (x * 0.856, -0.813, 1.172 + y * 0.718),
                0.193,
                0.571 + 0.117 * sin(j * 4.134),
                purple if j % 3 else lilac,
                (P * 0.41, -x * 0.761, j * 0.767),
            )
    if i == 10:
        for j in range(13):
            a = j * 2.399
            r = sqrt(j) * 0.849
            basalt_pillar(
                (r * cos(a), r * sin(a), 0),
                0.619,
                5.128 - r * 0.984 + 0.578 * sin(j * 1.647),
                tone(slate, 1 + 0.1 * sin(j)),
            )
    if i == 11:
        basalt_pillar(O, 1.071, 5.713, basalt, 0.145, 0.163, 5)
        for j in range(5):
            stone_piece(
                (1.053 * cos(2.4 * j), 1.017 * sin(2.4 * j), 0.211),
                (0.517, 0.534, 1.024 + 0.582 * sin(j * 3.349)),
                gray,
                j,
                0.511,
                hard=True,
            )
        if detail("Oblique quartz seams and a split wedge at the tip"):
            for j in (0, 1):
                stick(
                    (-0.412, -0.866, 2.781 + j * 0.19),
                    (1.39, -0.774, 3.41 + j * 0.19),
                    0.037,
                    stone,
                )
            crystal((0.747, 0, 5.537), 0.781, 1.769, slate, (0.077, 0.141, 0.411))
    if i == 12:
        stratum(O, (1.174, 0.969), 3.976, clay, 0.629)
        stone_piece((0, 0, 4.321), (2.241, 1.798, 0.791), wood, 0.178, 0.551)
        rock_moss((-0.411, -0.116, 4.96), (1.528, 1.469, 0.48), sand, 5)
    if i in (13, 14):
        stone_piece(
            O,
            (1.332, 0.971, 0.991),
            basalt,
            9.921 + i,
            0.558,
            (0.043, 0.062, 0.637),
            True,
        )
        if i == 13:
            for j in range(7):
                a = j * 2.399
                stone_piece(
                    (0.787 * cos(a), 0.619 * sin(a), 0.729 - 0.203 * sin(a * 2.113)),
                    (0.391, 0.333, 0.317),
                    gilt if j % 3 else brass,
                    j,
                    0.491,
                    hard=True,
                )
        else:
            for j in range(4):
                stone_piece(
                    (-0.718 + j * 0.417, -0.192, 0.636),
                    (0.229, 1.026, 0.563),
                    copper,
                    j,
                    0.51,
                    (0.189, 0.417, 0.052),
                    True,
                )
        if detail("Exposed ore shards, gravel base and chipped metallic vein"):
            flakes((0.141, -0.089, -0.478), 1.271, gray)
            for x in row(4, 0.404):
                ell(
                    (x, -0.911, 0.36),
                    (0.13, 0.109, 0.129),
                    gilt if i == 13 else copper,
                    n=7,
                    m=4,
                )
    if i == 15:
        z = 0
        for j in range(7):
            r = 0.661 * 0.771**j
            h = r * (0.361 + 0.134 * (j % 2))
            stone_piece(
                (0.109 * cos(4.559 * j), 0.061 * sin(j), z + h),
                (r, r * 0.728, h),
                [stone, gray, "b9a698"][j % 3],
                j,
                q=0.819,
            )
            z += h * 1.887
        if detail("Painted wayfinding cross and small pine sprig"):
            disk((0.109, -0.445, 0.244), 0.161, 0.233, ivory)
            for a in (0, P / 2):
                box(
                    (0.109, -0.566, 0.247), (0.244, 0.024, 0.067), red, 0.011, (0, a, 0)
                )
            tuft((-0.363, 0.219, 0.039), 0.387, 6, fern)
    if i == 16:
        stone_piece((0, 0, 0.26), (2.632, 1.72, 0.54), stone, 2.833, 0.518)
        rock_moss((0, 0, 0.723), (2.28, 1.54, 0.491), turf, 6)
        if detail("Ledge grass, pale mushrooms and the first shoots of a fern"):
            for j in range(3):
                x = 1.63 - j * 0.236
                cyl((x, -0.947, 0.899), 0.053, 0.353, cream)
                ell((x, -0.946, 1.08), (0.194, 0.188, 0.129), clay)
            tuft((-1.396, -0.669, 0.809), 0.546, 13, meadow)
    if i == 17:
        for j in range(29):
            a = 2.399 * j
            d = sqrt(j) * 0.193
            r = 0.634 - d * 0.341
            stone_piece(
                (cos(a) * d * 2.03, sin(a) * d * 1.139, 0.928 - 0.877 * d),
                (r, r * 0.832, r * 0.784),
                [stone, gray, basalt][j % 3],
                a,
                0.69,
                (0.274, 0.319, a),
                True,
            )
        if detail("Skirt of small scree and broken slabs"):
            for j in range(3):
                flakes((j * 1.213 - 1.033, -0.071, -0.082), 0.947, stone)
    if i == 18:
        ell((0, 0, 0.91), (1.042, 1.023, 0.994), orange, n=10)
        for j in range(8):
            a = j * P / 4
            with at((0.877 * cos(a), 0.877 * sin(a), 0.932), (0, 0.222, a)):
                stone_piece(
                    O,
                    (0.386, 0.419, 0.629 + 0.109 * cos(3 * a)),
                    basalt,
                    j,
                    0.665,
                    hard=True,
                )
                if detail("Vesicular lava crust, black cooled edges and molten core"):
                    for z in (0.211, -0.196):
                        ell((0.366, 0.019, z), (0.059, 0.098, 0.118), coal, n=7)
                    stone_piece(
                        (-0.261, 0, 0.671),
                        (0.371, 0.281, 0.293),
                        slate,
                        j + 0.314,
                        0.689,
                        hard=True,
                    )
        stone_piece((0, 0, 0.301), (1.063, 1.051, 0.382), coal, 4.61, 0.731, hard=True)
        stone_piece(
            (0, 0, 1.731), (0.649, 0.667, 0.313), basalt, 2.719, 0.696, hard=True
        )
    if i == 19:
        stone_piece((0, 0, 0.823), (1.748, 0.751, 1.231), stone, 3.459, 0.511)
        a = [j * 0.214 for j in range(52)]
        tube(
            [
                (
                    (0.071 + t * 0.062) * cos(t),
                    -0.749,
                    0.971 + (0.071 + t * 0.062) * sin(t),
                )
                for t in a
            ],
            [0.052 + t * 0.007 for t in a],
            sand,
            n=9,
        )
        if detail("Ammonite chamber ribs, exterior ridge and two shell chips"):
            for t in a[22::2]:
                x, y = cos(t), sin(t)
                r = 0.071 + 0.062 * t
                stick(
                    (x * (r - 0.104), -0.837, 0.971 + y * (r - 0.104)),
                    (x * (r + 0.112), -0.839, 0.971 + y * (r + 0.112)),
                    0.026,
                    ivory,
                )
            flakes((0.821, 0, -0.033), 0.836, stone, 5)


def granite_face(p, r, h, s, top=False, icy=False):
    with at(p):
        c = ["918583", "aba09a", "a1968c", "b5a598"][s % 4]
        for j in range(3):
            x = 0.211 * cos(s + j * 2.113) * r
            z = 0.207 + j * 0.302
            stone_piece(
                (x, 0.157 * j * r, h * z),
                (
                    r * (1 + 0.119 * cos(j * 2.411 + s)),
                    r * 1.019,
                    h * (0.266 - 0.022 * j),
                ),
                tone(c, 0.947 + 0.056 * j),
                0.73 * j + s,
                0.474,
                (0.036, 0.138 * sin(s * j), 0.033 * s),
                False,
                0.139,
            )
        if top:
            pill(
                (0.01, 0.24 * r, h * 0.983),
                (1.016 * r, r, 0.548),
                winter if icy else meadow,
                (0.055, 0.079),
                0.108,
                s,
                q=0.591,
                n=11,
                m=6,
            )
        if detail(
            "Inset seams, overhang fragments, clustered scree and cliff-edge shoots"
        ):
            stone_piece(
                (r * 0.316, -r * 0.567, h * 0.317),
                (r * 0.672, r * 0.616, 0.268 * h),
                tone(c, 0.953),
                s + 0.486,
                0.573,
                hard=True,
            )
            for j in range(3):
                stone_piece(
                    (r * 0.611 * (j - 1), -r * 0.839, h * 0.031),
                    (0.386 * r, 0.417 * r, 0.116 * h),
                    tone(c, 1.063),
                    j + s,
                    0.733,
                )
            if top:
                if icy:
                    for j in range(4):
                        x = (j - 1.5) * r * 0.392
                        stick(
                            (x, -r * 0.773, h + 0.126),
                            (x, -r * 0.775, h - 0.88 - 0.31 * ((j + s) % 3)),
                            0.139,
                            ice,
                            0.016,
                            n=7,
                        )
                else:
                    tuft((r * 0.281, -r * 0.408, h + 0.292), 0.685, 9, fern)
                    rock_moss(
                        (-0.44 * r, -r * 0.537, h - 0.109),
                        (0.693 * r, 0.422 * r, 0.618),
                        moss,
                    )


def rock_overpass(w, h, d, c, edge, blocks=11):
    """Natural opening with wagon clearance. The sockets indicate the route through it."""
    for s in sides:
        for j in range(3):
            stone_piece(
                (s * (w * 0.5 + 1.474), 0.141 * sin(j), h * (j + 0.59) / 3),
                (1.942 - 0.118 * j, d * 0.591, h * 0.29),
                tone(c, 0.894 + 0.093 * j),
                j * s,
                q=0.616,
                hard=edge,
            )
    for j in range(blocks):
        a = (j + 0.51) * P / blocks
        q = (w * 0.5 + 1.217) * cos(a)
        z = h * 0.86 + w * 0.447 * sin(a)
        stone_piece(
            (q, 0, z),
            (1.182, d * 0.557, 1.151),
            tone(c, 1 + 0.061 * sin(j * 1.666)),
            j * 0.732,
            0.539,
            (0, P / 2 - a, 0),
            edge,
        )
        if detail("Weathered natural arch with rubble, vein fragments and moss line"):
            stone_piece(
                (q, -d * 0.437, z + 0.331),
                (0.814, 0.648, 0.538),
                tone(c, 1.127),
                j,
                0.688,
                hard=edge,
            )
            if not edge:
                rock_moss((q, -0.224, z + 0.967), (0.931, d * 0.419, 0.873))
    socket("Passage", (0, 0, 0.013))
    socket("PassageIn", (0, -d * 0.587, 0.013))
    socket("PassageOut", (0, d * 0.587, 0.013))
    note(ground=0)


@group(
    "cliffs",
    "meadow_edge alpine_corner mountain_shelf granite_arch basalt_stairs canyon_gate striped_mesa hoodoo_spires sea_stack cliff_cave ice_wall rocky_summit",
)
def cliffs(i, name):
    if i == 0:
        for j, x in enumerate(row(5, 2.791)):
            granite_face(
                (x, 0.237 * cos(j * 1.378), 0),
                1.891,
                4.561 + 0.291 * sin(j * 2.711),
                j,
                True,
            )
        note(ground=0)
    if i == 1:
        for j in range(6):
            a = j * P / 10
            with at((6.221 * cos(a), 6.249 * sin(a), 0), (0, 0, a + P / 2)):
                granite_face(O, 1.569, 5.436 + 0.793 * sin(j * 0.937), j + 3, True)
        note(ground=0)
    if i == 2:
        for j, x in enumerate(row(4, 3.242)):
            granite_face((x, 1.883, 0.153), 2.334, 9.13 + 0.771 * cos(j * 3.13), j)
            granite_face((x, -1.494, 0), 2.261, 3.011 + 0.066 * sin(j), j + 1, True)
        note(ground=0)
        socket("Shelf", (0, -1.719, 3.627))
    if i == 3:
        rock_overpass(8.297, 4.7, 5.133, stone, False, 15)
    if i == 4:
        for j in range(8):
            for k in range(3):
                h = 1.407 + 0.636 * j + 0.274 * k
                basalt_pillar(
                    ((j - 3.5) * 1.284 + 0.536 * (k % 2), (k - 1) * 1.142, 0),
                    0.819,
                    h,
                    tone(basalt, 0.877 + 0.127 * cos(j + 3 * k)),
                    0,
                    P / 6,
                )
        for x in row(5, 2.172):
            flakes((x, -1.652, 0.056), 0.869, gray, 5)
    if i == 5:
        rock_overpass(9.071, 6.11, 6.772, clay, True, 15)
        for s in sides:
            stratum((s * 7.772, 0.565, 0), (2.127, 3.873), 8.032, wood, s, 6)
            rock_moss((s * 7.342, 0.073, 8.674), (1.772, 2.442, 0.816), sand)
    if i == 6:
        stratum((0, 0, 0.177), (7.271, 5.734), 9.522, "ba6242", 0.973, 7, 0.436)
        stratum((-4.417, 0.529, 0), (2.836, 4.041), 7.392, clay, 0.557, 5)
        for j, x in enumerate(row(4, 2.834)):
            stone_piece(
                (x, -3.711, 0.392),
                (1.987, 1.431, 1.269 + 0.493 * cos(2 * j)),
                wood,
                j,
                0.571,
                hard=True,
            )
    if i == 7:
        for j, (x, y, h) in enumerate(
            [
                (-3.316, 0.152, 5.974),
                (0.211, 1.219, 9.173),
                (3.021, -0.317, 6.613),
                (0.133, -1.739, 3.481),
            ]
        ):
            stratum((x, y, 0.047), (1.553, 1.432), h, clay, j * 0.776, 6, 0.773)
            stone_piece(
                (x, y, h + 0.56),
                (1.766, 1.598, 0.814),
                honey,
                j * 0.133,
                0.841,
                hard=True,
            )
    if i == 8:
        for j, (x, y, h) in enumerate(
            [(-1.863, 0.763, 4.118), (0.33, 0.111, 7.331), (2.519, -0.674, 2.529)]
        ):
            stone_piece(
                (x, y, h * 0.415),
                (2.116, 1.918, h * 0.681),
                tone(slate, 1 + 0.093 * j),
                j,
                0.618,
                (0, 0.193, 0),
                True,
            )
            if detail("Pale seabird ledges, spray scars and mussel colonies"):
                pill(
                    (x + 0.167 * h, y, h * 0.913),
                    (1.746, 1.713, 0.073 * h),
                    ivory,
                    seed=j,
                )
                for k in range(8):
                    ell(
                        (x + 1.417 * cos(k * 0.797), y + 1.569 * sin(k * 0.797), 0.21),
                        (0.328, 0.191, 0.533 + 0.118 * sin(k * 0.631)),
                        pine,
                        n=8,
                    )
        note(ground=0)
    if i == 9:
        stone_piece((0, 2.174, 2.477), (5.149, 4.671, 4.209), gray, 0.911, 0.67)
        ell((0, -1.361, 1.411), (3.163, 1.344, 3.664), coal, n=14)
        for j in range(10):
            a = j * P / 9
            stone_piece(
                (3.751 * cos(a), -1.699, 4.983 * sin(a)),
                (1.126, 2.127, 1.626),
                tone(stone, 0.943 + 0.087 * cos(j)),
                j,
                0.613,
                (0, 0.829 * cos(a), 0),
            )
        if detail("Mineral teeth and gravel apron at the cave mouth"):
            for x in row(7, 0.641):
                stick(
                    (x, -2.691, 4.493 - 0.089 * x * x),
                    (x, -2.737, 3.531 - 0.362 * cos(x * 7.332)),
                    0.339,
                    cream,
                    0.046,
                    n=7,
                )
            flakes((0, -3.281, 0.167), 2.353, stone)
        note(ground=0)
        socket("Mouth", (0, -3.581, 0))
    if i == 10:
        for j, x in enumerate(row(5, 2.812)):
            granite_face(
                (x, 0.28 * cos(j), 0),
                1.988,
                6.706 + 0.725 * cos(1.911 * j),
                j + 6,
                True,
                True,
            )
            for k in range(3):
                crystal(
                    (x + 0.743 * k - 0.721, -1.621, 0.117),
                    0.594,
                    2.783 + 0.421 * cos(j * 2.616 + k),
                    ice,
                    (0.223, 0.191 * (k - 1), 0.138),
                )
        note(ground=0)
    if i == 11:
        with at(scale=2.33):
            for j, (x, y, h, r) in enumerate(
                [
                    (0, 0.369, 11.847, 4.729),
                    (4.953, 1.538, 8.118, 4.138),
                    (-3.933, -0.211, 6.84, 3.347),
                ]
            ):
                with at((x, y, 0), (0, 0, 0.281 * j)):
                    cyl((0, 0, h * 0.5), r, h, gray, n=8, r2=0.271)
                    cyl((0, 0, h * 0.858), r * 0.351, h * 0.341, winter, n=8, r2=0.156)
                    for k, (u, v) in enumerate(circle(6)):
                        with at(
                            (u * r * 0.581, v * r * 0.531, h * 0.094),
                            (0, -0.319, k * T / 6),
                        ):
                            cyl(
                                (0, 0, h * 0.323),
                                r * 0.436,
                                h * 0.681,
                                stone if k % 2 else basalt,
                                n=5,
                                r2=0.214,
                            )
                            if detail(
                                "Snow-filled gullies, subsidiary needles and asymmetric rocky apron"
                            ):
                                cyl(
                                    (0, 0, h * 0.633),
                                    r * 0.148,
                                    h * 0.218,
                                    ice if k % 2 else winter,
                                    n=5,
                                    r2=0.073,
                                )
                    flakes(O, r, stone, 10)


def log(p, h, r, c=bark, rot=None, hollow=False, markings=3):
    with at(p, rot):
        lathe(
            O,
            [
                (r * 1.155, 0),
                (r * 0.973, h * 0.093),
                (r * 0.868, h * 0.857),
                (r * 0.923, h),
                (r * 0.768, h),
                (r * 0.713, h * 0.891),
            ],
            c,
            n=13,
        )
        if hollow:
            cyl((0, 0, h * 0.923), r * 0.729, h * 0.09, umber)
        else:
            cyl((0, 0, h * 0.948), r * 0.804, h * 0.103, honey)
        cyl((0, 0, 0.003), 0.966 * r, 0.047 * r, honey)
        if detail("Growth rings, bark ribs, sapwood, splitting and small branch stubs"):
            for j in range(1, 4):
                if not hollow:
                    ring(
                        (r * 0.016 * j, 0, h + 0.006),
                        r * (0.17 * j),
                        0.019 * r,
                        oak,
                        n=15,
                        k=5,
                    )
                ring(
                    (r * 0.039, 0, -0.017 * r),
                    0.228 * r * j,
                    0.021 * r,
                    wood,
                    n=13,
                    k=5,
                )
            for j in range(7):
                a = j * 2.399
                tube(
                    [
                        (r * 1.074 * cos(a), r * 1.074 * sin(a), 0.039 * h),
                        (
                            r * 0.946 * cos(a + 0.077),
                            r * 0.946 * sin(a + 0.077),
                            0.321 * h,
                        ),
                        (r * 0.883 * cos(a), r * 0.883 * sin(a), 0.681 * h),
                    ],
                    [r * 0.061, r * 0.079, r * 0.028],
                    tone(c, 1.137),
                    n=6,
                )
            for j in range(markings):
                a = 1.446 + j * 2.399
                z = (0.26 + 0.241 * j) * h
                stick(
                    (r * 0.697 * cos(a), r * 0.691 * sin(a), z),
                    (r * 1.373 * cos(a), r * 1.371 * sin(a), z + 0.71 * r),
                    r * 0.212,
                    c,
                    r * 0.147,
                    n=8,
                )
            if not hollow:
                stick(
                    (0, 0, h + 0.009),
                    (0.419 * r, -0.667 * r, h + 0.009),
                    0.014 * r,
                    bark,
                    0.041 * r,
                    n=5,
                )


@group(
    "woodland",
    "fresh_stump rotten_stump coppice log_with_conks windfall_branch split_firewood hollow_trunk uprooted_snag",
)
def woodland(i, name):
    if i == 0:
        log(O, 0.783, 0.562, wood, markings=1)
        roots(0.549, bark, 7)
    if i == 1:
        log(O, 1.382, 0.727, hollow=True, markings=2)
        roots(0.646, bark, 5)
        for j in range(9):
            a = j * T / 9
            stick(
                (0.606 * cos(a), 0.608 * sin(a), 1.277),
                (0.608 * cos(a), 0.614 * sin(a), 1.644 + 0.164 * cos(4.211 * j)),
                0.129,
                bark,
                0.024,
            )
        rock_moss((-0.346, 0.231, 1.457), (0.472, 0.313, 0.371), moss)
        tuft((0.184, -0.024, 1.357), 0.863, 9, fern)
    if i == 2:
        log(O, 0.535, 0.439, wood, markings=0)
        for j, (x, y) in enumerate(circle(5)):
            p = (0.513 * x, 0.541 * y, 1.211 + 0.421 * cos(2.451 * j))
            tube(
                [(0.311 * x, 0.313 * y, 0.12), (0.657 * x, 0.644 * y, 0.646), p],
                [0.098, 0.065, 0.029],
                bark,
            )
            crown(p, (0.341, 0.333, 0.487), meadow, 2, j)
    if i == 3:
        log((-1.663, 0, 0.514), 3.24, 0.479, rot=(0, P / 2, 0))
        for j in range(6):
            p = (-1.014 + 0.321 * j, -0.368, 0.712 + 0.129 * cos(0.713 * j))
            with at(p, (0, 0.119, 0)):
                ell(O, (0.287, 0.247, 0.072), honey, n=9)
                ell((0, 0, 0.046), (0.234, 0.221, 0.064), clay, n=9)
        rock_moss((-0.231, 0, 0.969), (0.773, 0.36, 0.311), fern)
    if i == 4:
        path = [
            (-1.838, 0.243, 0.233),
            (-0.673, 0, 0.136),
            (0.544, 0.042, 0.212),
            (1.62, -0.283, 0.191),
        ]
        tube(path, [0.168, 0.166, 0.119, 0.066], wood)
        for j in range(5):
            p = V(path[1 + j // 3]) + V((j % 3 * 0.356, 0, 0))
            b = V((0.427, (-1) ** j * (0.553 + 0.147 * j), 0.224))
            tube([p, p + b * 0.622, p + b], [0.086, 0.061, 0.027], bark, n=8)
            if detail("Forked tips, side shoots and surviving leaves"):
                stick(
                    p + b * 0.631, p + b + V((-0.251, 0.117, 0.148)), 0.034, wood, 0.014
                )
                if j % 2:
                    leafbud(p + b, 0.292, meadow, (0.339, 0, j))
    if i == 5:
        for j in range(3):
            for x in row(4 - j, 0.349):
                log(
                    (x, -0.493 - 0.04 * (j % 2), 0.201 + 0.316 * j),
                    1.015,
                    0.181,
                    wood if j % 2 else bark,
                    (-P / 2, 0, 0.016 * x),
                    markings=0,
                )
        for s in sides:
            arc((0, 0.291 * s, 0.173), 0.757, 0.039, honey)
    if i == 6:
        with at((-2.417, 0, 0.886), (0, P / 2, 0)):
            lathe(
                O,
                [
                    (0.872, 0),
                    (0.746, 1.976),
                    (0.821, 4.831),
                    (0.597, 4.831),
                    (0.509, 1.847),
                    (0.582, 0),
                ],
                wood,
                n=17,
                cap=False,
                closed=True,
            )
            if detail("Cut rims, hollowed passage, mushrooms and moss seams"):
                for z in (0.018, 4.819):
                    ring((0, 0, z), 0.697, 0.078, honey, n=17)
                for j in range(9):
                    cyl(
                        (0.786 * cos(j * T / 9), 0.786 * sin(j * T / 9), 2.434),
                        0.073,
                        4.712,
                        bark,
                    )
        for j in range(3):
            rock_moss((-0.911 + 1.139 * j, 0.08, 1.704), (0.632, 0.478, 0.486), moss)
        socket("Tunnel", (0, 0, 0.853))
    if i == 7:
        log((-0.934, 0, 1.268), 3.998, 0.533, rot=(0, 1.783, 0.065))
        for j, (a, b) in enumerate(circle(12)):
            path = [
                (-1.021, 0, 1.229),
                (-1.14, a * 0.814, 1.271 + b * 0.791),
                (-1.394 + cos(j) * 0.242, a * 1.62, 1.364 + b * 1.132),
            ]
            tube(path, [0.306, 0.17, 0.039], bark, n=8)
        stone_piece((-1.241, 0.146, 1.083), (0.442, 1.116, 1.126), umber, q=0.782)


def cactus(p, r, h, c=green, ribs=9, flowers=0):
    with at(p):
        cyl((0, 0, h * 0.5), r, h, c, n=12, b=0.318 * r)
        ell((0, 0, h - 0.217 * r), (r, r, r * 0.815), c)
        if detail("Vertical flutes, tiny spine rosettes and cactus blossom"):
            for j, (x, y) in enumerate(circle(ribs)):
                cyl(
                    (r * 0.917 * x, r * 0.917 * y, h * 0.519),
                    r * 0.133,
                    h * 0.931,
                    tone(c, 1.091),
                    n=7,
                )
                for k in range(4):
                    v = (k + 0.621 + 0.267 * (j % 2)) / 4.5
                    stick(
                        (r * x, r * y, h * v),
                        (1.133 * r * x, 1.133 * r * y, h * v + 0.077 * r),
                        0.056 * r,
                        cream,
                        0.014 * r,
                        n=5,
                    )
            if flowers:
                for j, (x, y) in enumerate(circle(flowers)):
                    flower(
                        (x * 0.491 * r, y * 0.469 * r, h + 0.516 * r),
                        0.547 * r,
                        rose if j % 2 else pink,
                        gold,
                        6,
                    )


@group(
    "desert",
    "saguaro prickly_pear barrel_cactus yucca agave tumbleweed desert_scrub dune_ridge",
)
def desert(i, name):
    if i == 0:
        cactus(O, 0.428, 4.793, green, 12, 3)
        for s in sides:
            z = 1.638 + s * 0.649
            tube(
                [
                    (0, 0, z),
                    (0.963 * s, 0, z),
                    (1.093 * s, 0, z + 0.104),
                    (1.148 * s, 0, z + 0.442),
                ],
                0.302,
                green,
                n=13,
            )
            cactus(
                (s * 1.142, 0, z + 0.297),
                0.31,
                1.757 + s * 0.329,
                green,
                9,
                2 if s > 0 else 0,
            )
        flakes((0, 0.067, 0), 0.662, honey)
    if i == 1:
        for j, (x, z, a) in enumerate(
            [
                (0, 0.456, 0.021),
                (-0.381, 0.861, -0.619),
                (0.442, 1.163, 0.573),
                (-0.833, 1.423, -0.871),
                (-0.294, 1.661, 0.316),
                (0.216, 1.754, -0.457),
                (0.849, 1.797, 0.452),
            ]
        ):
            with at((x, 0.131 * sin(j), z), (0, a, j * 0.141)):
                ell(O, (0.349, 0.174, 0.514), turf if j % 2 else green, q=0.861)
                if detail(
                    "Prickly pear pads with short tufted spines and dragonfruit tips"
                ):
                    for t in sides:
                        for k, (u, v) in enumerate(circle(6)):
                            ell(
                                (u * 0.223, t * 0.141, v * 0.311),
                                0.027,
                                cream,
                                n=6,
                                m=4,
                            )
                    if j >= 3:
                        for k in range(2):
                            ell(
                                (-0.121 + k * 0.186, 0, 0.511),
                                (0.073, 0.08, 0.143),
                                rose,
                                (0, 0.326 * k, 0),
                                n=9,
                            )
    if i == 2:
        for j, (x, y, r) in enumerate(
            [(0, 0, 0.664), (0.681, -0.361, 0.329), (-0.682, 0.262, 0.413)]
        ):
            with at((x, y, 0), scale=r):
                ell((0, 0, 0.739), (1, 1, 1.098), green)
                for a, b in circle(13):
                    ell((a * 0.736, b * 0.736, 0.781), (0.341, 0.337, 1.074), fern, n=9)
                    if detail(
                        "Barrel cactus ribs, spine tufts and a ring of yellow petals"
                    ):
                        for k in range(3):
                            stick(
                                (0.973 * a, 0.978 * b, 0.49 + k * 0.412),
                                (1.203 * a, 1.196 * b, 0.554 + k * 0.413),
                                0.04,
                                sand,
                                0.009,
                                n=6,
                            )
                for a, b in circle(5):
                    flower((0.381 * a, 0.391 * b, 1.786), 0.347, lemon, orange, 5)
    if i in (3, 4):
        n = 28 if i == 3 else 19
        for j in range(n):
            a = 2.399 * j
            r = (1 - j * 0.76 / n) * (1.164 if i == 3 else 1.498)
            v = (r * cos(a), r * sin(a), 0.203 + j / n * (1.153 if i == 3 else 1.684))
            blade(
                O,
                v,
                0.074 if i == 3 else 0.222,
                tone(lichen if i == 3 else teal, 0.831 + 0.44 * j / n),
                0.584,
                0.148,
            )
        if detail("Older outer leaves, central bud and yucca flower spike"):
            if i == 3:
                cyl((0, 0, 1.535), 0.041, 2.886, green)
                for j in range(17):
                    a = 2.4 * j
                    ell(
                        (0.136 * cos(a), 0.131 * sin(a), 1.614 + 0.079 * j),
                        (0.094, 0.093, 0.185),
                        cream,
                        (0, 0.587, a),
                        n=8,
                    )
            else:
                for a, b in circle(6):
                    blade(
                        (0, 0, 0.137),
                        (0.236 * a, 0.237 * b, 1.748),
                        0.148,
                        aqua,
                        0.617,
                        0.132,
                    )
                for a, b in circle(9):
                    blade(
                        O, (1.252 * a, 1.252 * b, 0.117), 0.167, "678977", 0.579, 0.153
                    )
    if i == 5:
        for j in range(17):
            with at(rot=(0.63 * j, 0.28 * j, j * 2.399)):
                path = [
                    (0.671 * a, 0.658 * b, 0.14 * sin(k * 3.261))
                    for k, (a, b) in enumerate(circle(13))
                ]
                tube(path, 0.021, honey if j % 2 else wood, n=5, loop=True)
                if detail("Thin tangled twig tips and small forks"):
                    for k in (1, 5, 8):
                        p = V(path[k])
                        q = p * 1.122 + V((-0.081, 0.077, 0.27))
                        stick(p, q, 0.022, oak, 0.006, n=5)
                        stick(
                            p.lerp(q, 0.46),
                            q + V((0.17, -0.08, -0.03)),
                            0.012,
                            sand,
                            0.006,
                            n=5,
                        )
    if i == 6:
        for j in range(9):
            a = j * 2.399
            q = V((0.844 * cos(a), 0.944 * sin(a), 0.546 + 0.416 * cos(j * 2.153)))
            tube([O, q * 0.41 + V((0, 0.02, 0.221)), q], [0.044, 0.027, 0.011], bark)
            if detail("Split branch ends, dried seed clusters and sparse olive leaves"):
                for k in range(3):
                    r = q * 0.804 + V(
                        (0.212 * cos(k * 2.41), 0.211 * sin(k * 2.42), 0.179)
                    )
                    stick(q * 0.531, r, 0.014, oak, 0.009, n=6)
                    berries(r, 0.054, lichen, 4)
        flakes(O, 0.79, honey)
    if i == 7:
        nx, ny = (38, 31) if refined() else (14, 11)
        rippled = detail(
            "Windworked ripples following the dune crest and scattered sandstone"
        )

        def point(x, y):
            e = (1 - x * x) * (1 - y * y)
            h = (
                1.64
                + 0.539 * sin(5.63 * y + 2.712 * x + 0.821 * sin(x * 2.781))
                + 0.29 * x
            ) * e
            if rippled:
                h += 0.053 * sin(y * 44.361 + 5.134 * x + 2.845 * cos(x * 4.78)) * e
            return (5.826 * x, 4.611 * y, h)

        verts = [
            point(2 * j / nx - 1, 2 * k / ny - 1)
            for k in range(ny + 1)
            for j in range(nx + 1)
        ]
        faces = []
        for k in range(ny):
            for j in range(nx):
                v = k * (nx + 1) + j
                faces.append((v, v + 1, v + nx + 2, v + nx + 1))
        mesh(verts, faces, sand)
        if rippled:
            for j in range(5):
                p = point(-0.536 + 0.054 * j, -0.584 + 0.03 * sin(j))
                stone_piece(p, (0.329, 0.248, 0.149), honey, j, 0.729)
                if j % 2:
                    tuft(p, 0.536, 7, lichen)
        note(ground=0)


@group(
    "winter",
    "snowdrift snowbank ice_floe icicle_cluster glacier_cracks snowball_heap frozen_fall",
)
def winter_forms(i, name):
    if i == 0:
        pill(O, (3.446, 1.276, 0.652), winter, (0.216, -0.431), 0.106, 1.213, 0.862)
        if detail("Wind-sculpted snow lips and small opposing drifts"):
            for j in range(3):
                pill(
                    (-1.126 + j * 1.52, -0.613, 0.058),
                    (0.991, 0.898, 0.351),
                    white,
                    seed=j,
                    n=11,
                )
        note(ground=0)
    if i == 1:
        for j, x in enumerate(row(6, 1.163)):
            pill(
                (x, 0, 0.729),
                (0.937, 1.231, 1.158 + 0.236 * cos(j * 2.91)),
                winter,
                seed=j,
                q=0.63,
            )
            if detail("Bluish lower slush, ice lumps and crusty snow ridge"):
                stone_piece((x, -0.859, 0.457), (0.951, 0.719, 0.761), ice, j, 0.733)
                pill((x, -0.873, 0.887), (0.842, 0.724, 0.521), white, seed=j, n=9, m=5)
        note(ground=0)
    if i == 2:
        floe = [
            (-2.631, -0.436),
            (-1.042, -2.362),
            (1.417, -2.274),
            (2.448, -1.214),
            (2.694, 0.683),
            (0.348, 2.334),
            (-1.837, 2.011),
        ]
        poly(floe, -0.271, 1.002, ice)
        if refined():
            poly([(x * 0.981, y * 0.958) for x, y in floe], 0.221, 0.182, winter)
        if detail("Ice fissures and separate satellite fragments"):
            for x, y in floe[::2]:
                stone_piece(
                    (x * 1.351, y * 1.387, 0.013),
                    (0.361, 0.485, 0.264),
                    ice,
                    x,
                    0.547,
                    hard=True,
                )
            tube(
                [
                    (-1.572, -1.654, 0.303),
                    (-1.476, -0.893, 0.304),
                    (-0.841, -0.924, 0.304),
                    (-0.464, -0.416, 0.303),
                ],
                0.042,
                ice,
            )
        note(ground=0)
    if i == 3:
        pill(O, (1.773, 0.441, 0.233), white, q=0.622)
        for j, x in enumerate(row(12, 0.261)):
            h = 1.412 + 0.812 * cos(j * 2.316)
            stick((x, 0, 0), (x + 0.092, 0.113 * sin(j), -h), 0.159, ice, 0.016, n=7)
            if detail("Icicle bands, glazed tips and splinter prisms"):
                stick(
                    (x, -0.062, -0.182 * h),
                    (x + 0.016, -0.031, -0.83 * h),
                    0.047,
                    winter,
                    0.003,
                    n=6,
                )
                ell((x, -0.101, -0.073), (0.178, 0.193, 0.237), winter, n=7)
        note(ground=0)
    if i == 4:
        left = [
            (-4, -3),
            (-1.016, -3),
            (0.006, -1.542),
            (-1.19, -0.411),
            (-0.561, 0.527),
            (-1.173, 3),
            (-4, 3),
        ]
        right = [
            (4, -3),
            (0.42, -3),
            (0.816, -1.779),
            (-0.367, -0.454),
            (0.319, 0.476),
            (-0.077, 3),
            (4, 3),
        ]
        for polyline in (left, right):
            poly(polyline, -1.46, 2.946, ice)
            if refined():
                poly(polyline, 0.06, 0.121, winter)
        if detail("Crevasse ledges, inner blue channel and frost flakes"):
            box((0, 0, -2.814), (4, 5.984, 0.356), aqua)
            for j in range(6):
                stone_piece(
                    (0.829 * sin(j * 2.641), j - 2.426, -0.641),
                    (0.379, 0.733, 0.567),
                    ice,
                    j,
                    0.531,
                    hard=True,
                )
        note(ground=0)
    if i == 5:
        for j in range(4):
            for k in range(4 - j):
                for x in row(4 - j - k, 0.463):
                    ell(
                        (x, k * 0.409 + 0.176 * j - 0.546, 0.241 + 0.382 * j),
                        0.253,
                        winter,
                        n=10,
                    )
        if detail("Compacted snow base and broken loose snowballs"):
            pill(O, (1.259, 1.119, 0.203), ice)
            for j in range(4):
                ell(
                    (1.087 * cos(2.118 * j), 1.031 * sin(j * 2.118), 0.181),
                    0.203,
                    white,
                    n=9,
                )
    if i == 6:
        for s in sides:
            granite_face((2.837 * s, 0, 0), 1.627, 6.081, 1 + s, True, True)
        for j, x in enumerate(row(14, 0.317)):
            z = 5.721 + 0.31 * sin(j)
            tube(
                [
                    (x, -1.742, 0.081),
                    (x, -0.874, 1.116),
                    (x, -0.421, 3.372),
                    (x, -0.237, z - 0.327),
                    (x, 0.872, z),
                ],
                [0.307, 0.248, 0.231, 0.352, 0.466],
                ice if j % 3 else winter,
                n=7,
            )
            if detail("Frozen striations and rounded ice boulders at the foot"):
                if j % 2:
                    stick(
                        (x, -0.418, z),
                        (x, -0.586, z - 1.147 - 0.887 * sin(2.18 * j)),
                        0.173,
                        white,
                        0.043,
                        n=8,
                    )
                pill((x, -1.091, 0.433), (0.772, 0.912, 0.489), winter, seed=j)
        note(ground=0)


@group("wetland", "water_lily lotus_bed kelp_fan duckweed_raft coral_branch")
def aquatic(i, name):
    if i in (0, 1):
        for j in range(1 if i == 0 else 6):
            a = j * 2.399
            r = sqrt(j) * 0.396
            with at((r * cos(a), r * sin(a), 0.014 * j), (0, 0, a)):
                poly(
                    [(0.101, -0.017)]
                    + [
                        (x * 0.418, y * 0.419)
                        for x, y in circle(19 if refined() else 11)[:-1]
                    ],
                    0,
                    0.034,
                    leaf if j % 2 else green,
                )
                if detail(
                    "Notched floating pads, radiating veins and concentric lily petals"
                ):
                    for x, y in circle(7):
                        stick(
                            (0, 0, 0.016),
                            (0.302 * x, 0.301 * y, 0.017),
                            0.007,
                            meadow,
                            n=5,
                        )
                    if j % 2 == 0:
                        with at((-0.046, 0.049, 0.044 + 0.03 * j)):
                            petal_ring(9, 0.306, pink if i else ivory, 0.319, 0)
                            petal_ring(
                                7,
                                0.238,
                                blush if i else white,
                                0.724,
                                0.025,
                                0.246,
                                0.294,
                            )
                            petal_ring(5, 0.197, rose if i else ivory, 1.167, 0.053)
                            ell((0, 0, 0.217), 0.063, lemon)
        note(ground=0)
    if i == 2:
        for j in range(7):
            a = j * 2.399
            h = 1.921 + 0.557 * cos(a)
            path = [
                (0.522 * cos(a) + 0.218 * sin(k * 1.184 + j), 0.494 * sin(a), k * h / 8)
                for k in range(9)
            ]
            tube(path, 0.026, green)
            if detail("Wavy kelp leaves, stalk bladders and holdfasts"):
                for k, p in enumerate(path[2:]):
                    leafbud(
                        p,
                        0.427 - 0.031 * k,
                        green if k % 2 else teal,
                        (0.716, 0, a + P * (k % 2)),
                    )
                    if k % 3 == 1:
                        ell(p, 0.084, lichen, n=7)
        stone_piece((0, 0, 0.072), (0.899, 0.878, 0.271), slate)
    if i == 3:
        for j in range(49):
            a = j * 2.399
            r = sqrt(j) * 0.13
            ell(
                (r * cos(a), r * 0.726 * sin(a), 0.016 * cos(j * 3.557)),
                (0.141, 0.127, 0.032),
                [lime, fern, leaf][j % 3],
                n=7,
                m=4,
            )
            if (
                detail("Small duckweed rosettes, root tendrils and air bubbles")
                and j % 3 == 0
            ):
                ell(
                    (r * cos(a) + 0.051, r * 0.726 * sin(a), 0.031),
                    (0.091, 0.074, 0.032),
                    meadow,
                    n=7,
                )
                curl(
                    [
                        (r * cos(a), r * 0.726 * sin(a), 0),
                        (r * cos(a) + 0.058, r * 0.726 * sin(a), -0.149),
                        (r * cos(a), r * 0.726 * sin(a), -0.33),
                    ],
                    0.008,
                    fern,
                    k=5,
                    n=5,
                )
        note(ground=0)
    if i == 4:
        stone_piece((0, 0, 0), (1.11, 0.873, 0.439), stone)
        for j in range(9):
            a = j * 2.399
            q = V((0.879 * cos(a), 0.851 * sin(a), 1.131 + 0.491 * cos(4 * a)))
            tube(
                [O, q * 0.57, q, q + V((0.017, 0.181, 0.329))],
                [0.178, 0.137, 0.098, 0.068],
                coral,
            )
            if detail("Coral fingers with forked stems and pale tips"):
                for s in sides:
                    v = q + V((0.229 * s, -0.163, 0.171))
                    capsule(q * 0.629, v, 0.101, rose, 0.049)
                    ell(v, 0.096, peach)
