"""Buttercup Valley pines. Foliage runs down the grain of the living branch."""

from growth import *


def spray(p, q, w, h, c, knee=0.0, n=7, tip=0.82, style=0, snow=False, twist=0):
    a, b = V(p), V(q)
    run = b - a
    side = V(Z).cross(run)
    if side.length < 0.00001:
        side = V(X)
    side.normalize()
    up = run.cross(side).normalized()
    if twist:
        side = Quaternion(run.normalized(), twist) @ side
        up = run.cross(side).normalized()
    profiles = [
        [
            (0, 0.194),
            (0.28, 0.72),
            (0.57, 0.993),
            (0.79, 1),
            (0.936, 0.711),
            (1, 0.274),
        ],
        [(0, 0.284), (0.36, 1), (0.72, 0.794), (0.933, 0.392), (1, 0.126)],
        [(0, 0.262), (0.46, 1), (0.797, 0.899), (0.978, 0.415), (1, 0.101)],
        [
            (0, 0.081),
            (0.209, 0.828),
            (0.5, 1),
            (0.79, 0.793),
            (0.958, 0.517),
            (1, 0.142),
        ],
        [
            (0, 0.228),
            (0.248, 0.925),
            (0.437, 1),
            (0.692, 0.862),
            (0.926, 0.562),
            (1, 0.191),
        ],
    ]
    curve = profiles[style]
    rings = []
    tints = []
    grain = spread(0.0, T)
    for j, (t, shape) in enumerate(curve):
        ctr = a.lerp(b, t) + up * (knee * 4 * t * (1 - t))
        section = []
        for i, (x, y) in enumerate(circle(n)):
            z = (
                1
                + 0.068 * sin(grain + 3 * T * i / n + 1.98 * t)
                + 0.049 * cos(5 * T * i / n - grain + 2.39 * t)
            )
            width = shape * (1 + (tip - 0.82) * 1.3 * t)
            form = side * (x * w * width) + up * (
                copysign(abs(y) ** 0.84, y) * h * shape
            )
            section.append(ctr + z * form)
            darkness = (
                0.85 + 0.205 * y + 0.17 * t + 0.047 * sin(3.43 * i + 3.531 * j + grain)
            )
            tints.append(tone(c, darkness))
        rings.append(section)
    k = len(source.model.active.v)
    skin(rings, "U" + c[-6:])
    local_tint(tints + tints[:n] + tints[-n:], k)
    if snow:
        # Snow gathers on the upper surface, drooping toward the end.
        spray(
            a.lerp(b, 0.152) + up * h * 0.48,
            b + up * h * 0.294,
            w * 0.93,
            h * 0.704,
            "e7f4fb",
            knee + 0.115 * h,
            n,
            tip * 0.993,
            style,
        )


def spire(p, h, w, c, split=7, bend=0.037):
    plant = spread(0, T)
    n = split * 5

    def warp(a, r, z, i):
        j = split * a + plant
        lobe = (0.5 + 0.5 * cos(j + 0.21 * z / h)) ** 0.5
        q = 0.832 + 0.166 * lobe + 0.055 * sin(a * 3 + plant) + 0.05 * sin(a * 2)
        droop = h * (0.157 * lobe + 0.053 * sin(a * 3 - plant)) * (1 - z / h) ** 2
        return (r * cos(a) * q + bend * z, r * sin(a) * q, z - droop)

    def shade(a, r, z, i):
        return tone(
            c,
            (0.723, 0.87, 1.011, 1.092, 1.14, 1.19)[i]
            + 0.055 * cos(split * a + plant)
            + 0.036 * sin(a * 5 + plant),
        )

    turned(
        p,
        [
            (w * 0.337, h * 0.114),
            (w * 0.897, h * 0.141),
            (w, h * 0.253),
            (w * 0.78, h * 0.536),
            (w * 0.385, h * 0.817),
            (w * 0.108, h * 0.988),
        ],
        "U" + c[-6:],
        n,
        warp,
        shade,
    )


def leader(h, r, bend=0.16, offset=0.052):
    axis = [
        (0, 0, 0),
        (0, 0, 0.094 * h),
        (offset, -0.047, 0.25 * h),
        (-0.127 * bend, 0.062, 0.477 * h),
        (bend * 0.52, 0.067, 0.685 * h),
        (bend, 0.032, 0.885 * h),
        (bend * 1.337, 0, 0.96 * h),
    ]
    tree_core(
        axis,
        [1.299 * r, r, 0.898 * r, 0.631 * r, 0.399 * r, 0.17 * r, 0.051 * r],
        "9e5e41",
        13,
        7,
        4,
    )
    return axis


def cone(p, h=0.317, axis=Z, c="8c4934"):
    with at(p, axes(axis), scale=h):

        def shape(a, r, z, i):
            return (cos(a) * r, sin(a) * r, z + 0.036 * cos(5 * a + P * i))

        def rgb(a, r, z, i):
            return tone(
                c, 0.83 + 0.152 * (i % 2) + 0.38 * z + 0.126 * cos(5 * a + P * i)
            )

        turned(
            O,
            [
                (0.132, 0),
                (0.219, 0.239),
                (0.215, 0.353),
                (0.27, 0.477),
                (0.233, 0.59),
                (0.255, 0.733),
                (0.161, 0.91),
                (0.083, 0.976),
            ],
            c,
            10,
            shape,
            rgb,
        )


def butter_fir():
    edit(
        "Replaced the floating decorative cones with spreading skirts of rounded fir tips. Opened the space under the first whorl, gave the trunk flared roots and a healed branch scar, and seated two cones on woody spurs."
    )
    axis = leader(8.63, 0.431, -0.287, 0.093)
    for k, (high, extent, fall, n, c) in enumerate(
        [
            (4.348, 2.513, 2.121, 10, "537532"),
            (5.476, 2.236, 1.998, 9, "628333"),
            (6.637, 1.723, 1.765, 9, "6e9235"),
            (7.52, 1.153, 1.46, 7, "7d9b39"),
        ]
    ):
        for j in range(n):
            a = T * (j + spread(-0.131, 0.131)) / n + 0.639 * k
            p = axis_at(axis, high + spread(-0.082, 0.082))
            q = p + rad(a, extent * spread(0.842, 1.046), -fall * spread(0.87, 1.136))
            w = extent * P / n * spread(1.02, 1.206)
            spray(
                p + rad(a, -0.118),
                q,
                w * 1.092,
                w * 0.753,
                vary(c),
                0.021 * extent,
                9,
                spread(0.68, 0.849),
                4,
                twist=spread(-0.257, 0.217),
            )
            if k == 0:
                b = axis_at(axis, high - 1.251)
                elbow = b + rad(a, extent * 0.419, -0.301)
                tip = p.lerp(q, 0.841)
                tube([b, elbow, tip], [0.141, 0.091, 0.041], "K754637", 7)
                if j in (7, 9):
                    spur = elbow.lerp(tip, 0.847) + V((0.013, 0.011, -0.626))
                    stick(
                        elbow.lerp(tip, 0.76),
                        spur + V((0, 0, -0.079)),
                        0.029,
                        "K914d2c",
                        n=5,
                    )
                    cone(spur, 0.374 if j == 9 else 0.322, (0.068, 0.086, -1), "ac6434")
        spire(
            axis_at(axis, high - fall * 0.672), fall * 0.959, 0.676 * extent, c, n - 2
        )
    spire(axis_at(axis, 6.806), 1.856, 1.048, "859f3b", 6, -0.063)
    with at((0.229, -0.34, 1.481), axes((0.36, -0.814, 0.396))):
        turned(
            O,
            [(0.131, -0.07), (0.116, 0.074), (0.088, 0.149), (0.077, 0.162)],
            "K864730",
            9,
        )
        cyl((0, 0, 0.165), 0.066, 0.014, "cc8750", n=9)
        cyl((0.012, 0, 0.173), 0.035, 0.006, "a96239", n=8)
    flex(1.3, 8.65, 0.136)


def cathedral():
    edit(
        "Set a narrow blue spruce on a deep red bole. Staggered descending primary and second-order tips, interleaved their shadows and left the lower limbs bare where the forest blocks the light."
    )
    axis = leader(12.75, 0.341, 0.087, -0.074)
    for j in range(9):
        a = j * 2.399
        z = 1.14 + 0.151 * j
        p = axis_at(axis, z)
        q = p + rad(a, spread(0.44, 0.973), spread(-0.207, 0.063))
        tube(
            [p, p.lerp(q, 0.58) + V((0, 0, -0.076)), q],
            [0.079, 0.052, 0.016],
            "K6e4337",
            6,
        )
        if j % 2:
            stick(
                p.lerp(q, 0.67) + V((0, 0, -0.051)),
                q + rad(a + 1.17, 0.282, -0.171),
                0.038,
                "K764435",
                0.014,
                5,
            )
    for k in range(9):
        extent = (2.041 - 0.136 * k) * (0.875 if not k else 1)
        high = 3.325 + 1.039 * k
        n = 7 if k < 5 else 6
        c = mix("1b5345", "548468", k / 8)
        for j in range(n):
            a = 0.431 * k + T * (j + spread(-0.12, 0.12)) / n
            start = axis_at(axis, high + spread(-0.185, 0.127))
            tip = start + rad(
                a,
                extent * spread(0.829, 1.162),
                -(0.651 + 0.343 * extent) * spread(0.86, 1.23),
            )
            w = extent * P / n
            spray(
                start,
                tip,
                w * 1.142,
                w * 0.666,
                vary(c),
                -0.183,
                7,
                0.895,
                1,
                twist=spread(-0.291, 0.164),
            )
            if j % 2 == k % 2 or k < 2:
                for sign in sides:
                    stem = start.lerp(tip, 0.467)
                    end = stem + rad(
                        a + sign * spread(0.315, 0.894),
                        0.476 * extent,
                        -0.425 - 0.354 * extent,
                    )
                    spray(stem, end, w * 0.385, w * 0.415, vary(c), -0.124, 5, 0.685, 2)
            if k == 0:
                limb = axis_at(axis, high - 0.706)
                stick(limb, start.lerp(tip, 0.778), 0.083, "K714734", 0.019, 6)
        spire(axis_at(axis, high - 0.797), 1.816, 0.62 * extent, c, 5, -0.004)
    spire(axis_at(axis, 10.76), 2.051, 0.701, "56886a", 6, -0.035)
    flex(2.2, 12.8, 0.095)


def spring_pine():
    edit(
        "Trained a sapling around a crooked central shoot. Left light between the young whorls, bent the buds upward and paired pale new growth with sections of last season’s dark needles."
    )
    axis = leader(3.97, 0.136, -0.32, 0.048)
    for k, (high, extent, n) in enumerate(
        [
            (0.932, 1.234, 6),
            (1.591, 1.073, 6),
            (2.247, 0.938, 5),
            (2.873, 0.703, 5),
            (3.35, 0.445, 4),
        ]
    ):
        for j in range(n):
            a = j * T / n + 0.918 * k + spread(-0.11, 0.11)
            p = axis_at(axis, high + spread(-0.081, 0.123))
            l = extent * spread(0.836, 1.036)
            lower = 0.24 - 0.093 * k
            b = p + rad(a, l * 0.531, -lower * 0.581 - 0.052)
            q = p + rad(a, l, -lower)
            rough_bark([p, b, q], [0.062, 0.052, 0.018], "ae6948", 6)
            c = vary(mix("508245", "86a743", k / 4))
            spray(
                p.lerp(b, 0.437),
                q + V((0, 0, 0.068)),
                l * 0.314,
                l * 0.244,
                c,
                -0.057,
                7,
                1.059,
                3,
            )
            for s in sides:
                tip = q + rad(a + s * 1.93, spread(0.18, 0.34) * l, 0.124 * l)
                spray(b, tip, 0.171 * l, 0.127 * l, c, -0.027, 6, 0.936, 2)
            spray(
                b.lerp(q, 0.797),
                q + rad(a, 0.141 * l, 0.252 * l),
                0.146 * l,
                0.114 * l,
                mix(c, "d1df48", 0.598),
                -0.033 * l,
                6,
                0.848,
                1,
            )
    spire(axis_at(axis, 2.371), 1.441, 0.413, "7b9d39", 5, -0.08)
    for a in [0, 2.1, 4.11]:
        p = axis_at(axis, 3.513)
        spray(p, p + rad(a, 0.117, 0.402), 0.112, 0.107, "b6c344", -0.024, 7, 0.716, 1)
    flex(0.41, 3.936, 0.147)


def snow_cap(p, w, h, c):
    spire(p, h, w, c, 6)
    spire(V(p) + V((0, 0, 0.227 * h)), h * 0.903, w * 0.898, "eaf5ff", 7, 0.063)


def snow_peak():
    edit(
        "Bent the alpine fir away from a fractured grey outcrop. A thin crust catches on exposed ridges and the upper faces of the leeward boughs. Lower wood and split branch ends stay visible."
    )
    axis = [
        (0, 0, 0),
        (0.093, 0, 0.677),
        (0.349, 0.083, 1.323),
        (0.711, -0.013, 2.243),
        (0.861, 0.012, 3.945),
        (0.923, 0.189, 5.761),
        (1.091, 0.276, 7.37),
    ]
    tree_core(
        axis, [0.419, 0.331, 0.286, 0.252, 0.187, 0.127, 0.046], "754038", 11, 5, 4
    )
    for j in range(5):
        p = axis_at(axis, 1.2 + 0.204 * j)
        a = 2.046 + j * 1.47
        tip = p + rad(a, spread(0.471, 1.151), spread(-0.321, 0.124))
        rough_bark(
            [p, p.lerp(tip, 0.57) + V((0, 0, -0.123)), tip],
            [0.106, 0.067, 0.035],
            "81483a",
            6,
        )
        stick(tip, tip + rad(a, 0.055), 0.032, "d89866", n=6)
    for k, (h, extent, n) in enumerate(
        [(3.68, 1.851, 6), (4.645, 1.44, 7), (5.67, 1.17, 6), (6.592, 0.815, 5)]
    ):
        p = axis_at(axis, h)
        for j in range(n):
            a = 1.455 * k + T * j / n
            l = extent * (0.85 + 0.247 * cos(a)) * spread(0.899, 1.177)
            q = p + rad(a, l, -(1.38 - k * 0.179) * spread(0.84, 1.245))
            w = extent * P * 0.946 / n
            tip = p.lerp(q, 0.883)
            tube([axis_at(axis, h - 0.689), tip], [0.082, 0.021], "K773f32", 6)
            spray(
                p,
                q,
                w,
                w * 0.588,
                vary("2d6250"),
                -0.062,
                8,
                0.83,
                4,
                cos(a) > 0.12 or k >= 2,
                spread(-0.133, 0.077),
            )
        spire(axis_at(axis, h - 0.894), 1.611, extent * 0.584, "326453", 6)
    snow_cap(axis_at(axis, 6.131), 0.685, 1.251, "326253")
    for j, (x, y, w, h, a) in enumerate(
        [
            (-0.892, 0.366, 0.917, 1.72, -0.198),
            (-1.224, -0.387, 0.681, 0.721, 0.295),
            (0.345, -0.554, 0.462, 0.608, 0.147),
            (0.86, 0.074, 0.377, 0.327, -0.217),
        ]
    ):
        with at((x, y, 0.009), (0, a, j * 0.357), scale=(w, w * 0.84, h)):
            turned(
                O,
                [(0.886, -0.261), (1, 0.157), (0.874, 0.622), (0.493, 0.897)],
                "Q7e828f",
                7,
                lambda a, r, z, k: (r * cos(a), r * sin(a), z + 0.086 * sin(a * 3)),
            )
            turned(
                (0.032, 0, 0.748),
                [(0.8, -0.067), (0.833, 0.044), (0.649, 0.162), (0.463, 0.226)],
                "Ue8f4ff",
                9,
            )
    ell((-0.431, 0.138, 0.063), (2.026, 1.116, 0.311), "Ue2f3ff", n=12)
    flex(2.168, 7.55, 0.071)


def heavy_snow():
    edit(
        "Built broad, weight-bearing winter boughs with dark tips curling below the snow line. Shaped uneven cushions over each one and let the lowest layer dip nearly to the drift at the trunk."
    )
    axis = leader(11.31, 0.482, -0.143, -0.046)
    for k, (h, extent, n) in enumerate(
        [
            (3.915, 3.17, 10),
            (5.583, 2.78, 9),
            (7.091, 2.279, 8),
            (8.491, 1.816, 8),
            (9.785, 1.337, 7),
        ]
    ):
        for j in range(n):
            a = T * (j + spread(-0.172, 0.172)) / n + 1.43 * k
            l = extent * spread(0.88, 1.08)
            p = axis_at(axis, h + spread(-0.126, 0.142))
            q = p + rad(a, l, -(2.244 - k * 0.193) * spread(0.938, 1.092))
            w = extent * P / n * 1.144
            spray(p, q, w, w * 0.728, vary("27564a"), -0.207, 8, 0.862, 4, True)
            if k < 2:
                tube(
                    [
                        axis_at(axis, h - 1.083),
                        p.lerp(q, 0.55) - V((0, 0, 0.511)),
                        p.lerp(q, 0.883),
                    ],
                    [0.178, 0.081, 0.049],
                    "K754229",
                    7,
                )
        snow_cap(axis_at(axis, h - 1.22), extent * 0.714, 2.25, "305b4b")
    snow_cap(axis_at(axis, 9.638), 1, 1.64, "206049")
    for j in range(6):
        at_base = rad(T * j / 6, 0.464, 0.192)
        ell(at_base, (1.284, 0.785, 0.428), "Udeebf1", n=9, m=4)
    flex(1.053, 11.48, 0.079)


def sea_wind():
    edit(
        "Swept the crown to leeward with long flattened needle fans along a bent trunk. Cut back the windward twigs to bleached tips, exposed a twist in the grain and spread buttress roots against the prevailing wind."
    )
    axis = [
        (0, 0, 0.013),
        (-0.184, -0.024, 0.771),
        (-0.487, -0.042, 1.977),
        (-0.392, 0.046, 3.665),
        (0.033, 0.057, 5.281),
        (0.76, 0.238, 6.847),
        (1.451, 0.049, 7.423),
        (2.369, 0.116, 8.374),
        (3.717, 0.211, 8.913),
        (4.669, 0.267, 9.19),
    ]
    tree_core(
        axis,
        [0.517, 0.422, 0.369, 0.327, 0.283, 0.229, 0.189, 0.146, 0.094, 0.021],
        "925336",
        13,
        8,
        5,
    )
    for i, (h, reach) in enumerate(
        [(2.807, 0.438), (3.924, 1.112), (4.65, 1.522), (6.312, 0.983), (7.199, 1.232)]
    ):
        p = axis_at(axis, h)
        q = p + V((-reach, (-1) ** i * 0.396, 0.493))
        elbow = p.lerp(q, 0.588) - V((0.049, 0, 0.211))
        rough_bark([p, elbow, q], [0.132, 0.092, 0.024], "af775b", 7)
        a = elbow.lerp(q, 0.337)
        stick(a, a + V((-0.148, 0.034, 0.31)), 0.057, "c19976", 0.018, 6)
    for k, (h, l, ht, y, wr) in enumerate(
        [
            (3.76, 3.648, 1.014, -0.124, 0.88),
            (4.743, 4.709, 1.033, 0.114, 1),
            (5.527, 3.056, 0.987, -0.726, 0.97),
            (6.391, 4.487, 0.695, 0.813, 0.855),
            (7.086, 3.729, 0.976, -0.319, 0.74),
            (7.798, 2.421, 0.955, 0.179, 0.72),
            (8.532, 2.046, 0.844, 0.136, 0.631),
        ]
    ):
        p = axis_at(axis, h)
        end = p + V((l, y, ht))
        knuckle = p + V((0.258 * l, 0.514 * y, ht * 0.818))
        arm = p + V((l * 0.537, y * 0.769, ht * 0.832))
        rough_bark(
            [p, knuckle, arm, end],
            [0.156 * wr, 0.126 * wr, 0.096 * wr, 0.036],
            "854c36",
            7,
        )
        for j in range(7):
            s = (-1) ** j
            t = 0.1 + 0.115 * j
            o = knuckle.lerp(end, t)
            tip = o + V(
                (
                    spread(0.861, 1.714) * wr,
                    s * wr * spread(0.412, 1.217) * (1 - 0.6 * t),
                    spread(-0.168, 0.339),
                )
            )
            spray(
                o - V((0.412 * wr, 0, 0)),
                tip,
                0.552 * wr,
                0.478 * wr,
                vary(mix("276054", "71953f", 0.083 * k)),
                0.237,
                8,
                0.887,
                4,
                twist=0.196 * s,
            )
            if j % 2 == 0:
                spray(
                    o,
                    tip + V((0.194 * wr, 0, -0.117 * wr)),
                    0.244 * wr,
                    0.299 * wr,
                    "327063",
                    0.009,
                    6,
                    0.927,
                    2,
                )
    flex(2.75, 9.61, 0.234)


def cedar_stand():
    edit(
        "Grouped three cedars into one planting with separate trunk hit shapes. Offset their leaders, broke the lower branches toward the clearing and braided blue and yellow-green fans where the crowns meet."
    )
    for t, (x, y, h, r, accent) in enumerate(
        [
            (-1.56, 0.421, 7.174, 1.696, "507768"),
            (1.184, 0.979, 8.654, 1.965, "355e55"),
            (0.68, -1.415, 4.833, 1.461, "759348"),
        ]
    ):
        with at((x, y, 0), (0, 0, 0.771 * t)):
            p = [
                (0, 0, 0),
                (-0.061, 0, 0.116 * h),
                (-0.063, 0.047, 0.334 * h),
                (0.126, 0.129, 0.661 * h),
                (0.321, 0, 0.84 * h),
                (0.509, -0.127, 0.984 * h),
            ]
            trunk = 0.145 * r
            tree_core(
                p,
                [
                    trunk * 1.24,
                    trunk,
                    trunk * 0.784,
                    trunk * 0.481,
                    trunk * 0.324,
                    0.029,
                ],
                "8c5341",
                9,
                5,
                3,
            )
            for i in range(6):
                z = (0.351 + 0.105 * i) * h
                size = r * (1 - 0.112 * i)
                ctr = axis_at(p, z)
                c = tone(accent, 0.836 + 0.082 * i)
                for j in range(6):
                    a = j * T / 6 + i * 0.558
                    q = ctr + rad(
                        a, size * spread(0.826, 1.11), size * spread(-0.469, -0.182)
                    )
                    spray(
                        ctr - rad(a, 0.15 * size),
                        q,
                        size * 0.439,
                        size * 0.28,
                        vary(c),
                        0.142 * size,
                        6,
                        0.82,
                        2,
                    )
                spire(ctr - V((0, 0, size * 0.353)), size * 0.915, 0.61 * size, c, 4)
            spire(
                axis_at(p, 0.815 * h),
                0.206 * h,
                r * 0.411,
                tone(accent, 1.293),
                5,
                0.06,
            )
    flex(0.98, 8.674, 0.117)


def windthrow():
    edit(
        "Laid the spruce on its compressed lower branches, driving the broken root plate into the ground. Kept the dirt trapped between the splayed roots, exposed splintered stubs and swept the needles back along the downed leader."
    )
    shaft = [
        (-4.427, 0.023, 0.769),
        (-3.963, 0.006, 0.768),
        (-2.25, -0.051, 0.713),
        (0.312, -0.151, 0.621),
        (1.716, -0.23, 0.592),
        (3.326, -0.338, 0.32),
        (5.28, -0.089, 0.225),
    ]
    radii = [0.482, 0.344, 0.288, 0.216, 0.179, 0.124, 0.041]
    tree_core(shaft, radii, "89523b", 11, 0, 6)
    origin = V(shaft[0])
    for j in range(11):
        a = j * T / 11 + 0.424
        d = V((-0.128, cos(a), sin(a)))
        start = origin + d * 0.302
        q = origin + d * spread(1.218, 1.811)
        q.z = max(-0.159, q.z)
        p = origin.lerp(q, 0.583) + V((-0.29, 0.023, 0))
        rough_bark([start, p, q], [0.281, 0.177, 0.049], "7d492c", 7)
        if q.z > 0.431:
            f = p + V((-0.778, 0.19, 0.346))
            rough_bark(
                [p, p.lerp(f, 0.442) - V((0.0, 0.133, 0.113)), f],
                [0.121, 0.091, 0.041],
                "714029",
                6,
            )
            stick(f, f + V((-0.104, 0.0, 0.021)), 0.039, "c5804c", 0.026, 6)
        ell(p, (0.292, 0.467, 0.457), vary("S65432f", 0.137), n=7, m=4, q=0.76)
    for i in range(5):
        a = 1.437 + i * 2.346
        p = V(shaft[1]).lerp(V(shaft[2]), 0.17 + 0.179 * i)
        d = V((0.116, cos(a), sin(a)))
        end = p + d * spread(0.527, 0.863)
        rough_bark([p, end], [0.126, 0.073], "794533", 7)
        stick(end, end + d * 0.123, 0.071, "d49455", 0.034, 7)
    for i in range(6):
        p = V(shaft[2 + i // 2]).lerp(V(shaft[3 + i // 2]), 0.313 + 0.445 * (i % 2))
        r = spread(1.992, 2.413) - i * 0.239
        for j in range(7):
            a = T * j / 7 + 2.386 * i
            d = V((0, cos(a), sin(a)))
            e = p + V((spread(0.973, 1.67), 0, 0)) + d * r
            e.z = max(0.177, e.z)
            tip = e - V((0.421, 0, 0))
            stick(p, tip, 0.073, "885039", 0.02, 6)
            spray(
                p,
                e,
                0.639 - 0.043 * i,
                0.342 - 0.028 * i,
                vary(mix("1f5545", "6d983d", i * 0.154)),
                knee=0.098,
                style=i % 3,
                twist=spread(-0.383, 0.467),
            )
            sp = e.lerp(p, 0.372)
            spray(
                sp,
                sp + V((0.923, cos(a) * 0.429, 0.267)),
                0.352,
                0.233,
                vary("47753d", 0.127),
                n=6,
                style=2,
            )
    spray(shaft[-2], (5.453, -0.159, 0.324), 0.384, 0.326, "80a44d", knee=0.109, n=9)
