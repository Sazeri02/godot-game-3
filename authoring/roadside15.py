"""What survives when a delivery clips the kerb. Original sign artwork stays legible."""

from fracture15 import *
from crystal15 import glass_chips


def stop_sign_kink():
    sign = Original(
        860,
        "Post bent",
        "Bent the red and white pole just above its cast foot and laid the octagon over toward the road. Both rear brackets and the reflective STOP face remain attached",
    )
    p = V((-0.974, 0.162, 0.368))
    q = V((-0.866, 0.162, 0.632))
    turn = mat((-0.171, 1.555, -0.071))
    signpost = q - turn @ V((0, 0, 0.477))
    with at((p.x, p.y, 0)):
        sign.take(pick=range(2, 6))
        cyl((0, 0, 0.207), 0.054, 0.403, gun, n=12)
    tube(
        [p, q + V((-0.087, 0, -0.066)), q, q + turn @ V((0, 0, 0.029))],
        0.054,
        "M475562",
        n=12,
    )
    with part("Post", q), at(signpost, turn):
        sign.take(pick=[0, 1, 25, 26, 27], cut=plane((0, 0, 1), 0.475, steel))
        pivot = V((0, 0, 2.38))
        with at(pivot, (0, -1.416, 0)), at(-pivot):
            sign.take(pick=range(6, 25))
            box((0, -0.008, 2.38), (0.126, 0.119, 0.743), steel, 0.012)
    role("Post", "settle")
    fragments((p.x, p.y, 0), 0.369, 0.269, 13, ["a59d91", "bfb8ac"], 0.064, 0.034, 3)


def lantern_snap():
    lamp = Original(
        880,
        "Lantern snapped at collar",
        "Separated the hexagonal lantern above its brass collar. Folded the fluted base off its anchors and spilled the lamp glass, leaving a dark socket in the open cage",
    )
    foot = plane((-0.149, 0.061, 1), 0.358, steel)
    upper = plane((-0.213, 0.17, 1), 2.945, steel)
    with at((-1.742, 0.063, 0)):
        lamp.take(cut=invert(foot))
        for j in range(3):
            a = 0.117 + T * j / 3
            curl(
                [
                    (0, 0, 0.234),
                    (0.092 * cos(a), 0.068 * sin(a), 0.374),
                    (0.195 * cos(a), 0.214 * sin(a), 0.469),
                ],
                0.017,
                ink if j else "Mba6d43",
                n=7,
            )
    with loose(
        "Pole",
        (-0.326, 0.286),
        (-1.401, 0.618, -1.493),
        origin=(0, 0, 1.655),
        kind="settle",
    ):
        lamp.take(pick=[0, 12, *range(42, 47)], cut=plane((0, 0, 1), 0.355, steel))
    with loose("Lamp", (1.433, -0.176), (-1.528, 0.043, -2.051), origin=(0, 0, 3.551)):
        lamp.take(pick=range(17, 42), cut=upper)
        cyl((0, 0, 3.206), 0.091, 0.173, gun, n=16)
        for z in (3.229, 3.26, 3.289):
            ring((0, 0, z), 0.089, 0.009, chrome, n=12, k=5)
        ell((0, 0, 3.389), (0.114, 0.109, 0.152), "Hdbefed", n=14, m=8)
    glass_chips((1.324, -0.183), 1.021, 0.715, 31, 0.091, 14)
    screws((-1.641, -0.149), 0.389, 4)


def telephone_pole_down():
    wires = Original(
        890,
        "Pole broken at foot",
        "Sheared the timber pole above its steel boot. Every climbing peg and porcelain insulator remains on the long section. Short snipped wire ends curl back beside the crossarm",
    )
    cut = plane((0.314, -0.493, 1), 0.849, board(honey))
    with at((-3.961, 0.229, 0)):
        wires.take(cut=invert(cut))
        for j in range(7):
            a = T * j / 7
            x = 0.138 * cos(a)
            y = 0.139 * sin(a)
            stick(
                (x, y, 0.615),
                (x + 0.032, y, 0.857 + 0.193 * cos(a * 3)),
                0.045,
                board("dfae79"),
                0.007,
                n=5,
            )
    with loose(
        "Crossarm",
        (0.171, 0.238),
        (-1.461, 0.185, -1.427),
        origin=(0, 0, 4.362),
        kind="settle",
    ):
        wires.take(cut=cut)
        for x in (-1.46, -0.693, 0.693, 1.46):
            t = 0.253 * cos(x * 2.324)
            curl(
                [
                    (x, -0.195, 7.907),
                    (x + 0.074, -0.125, 8.022),
                    (x + t, -0.087, 8.454),
                    (x + 2 * t, -0.172, 8.709),
                    (x + t, -0.214, 8.919),
                ],
                0.021,
                iron,
                n=7,
            )
    fragments(
        (-3.384, 0.039, 0),
        1.197,
        0.691,
        24,
        [board("935e44"), board(honey)],
        0.162,
        0.063,
        35,
    )


def hydrant_jet():
    water = Original(
        894,
        "Cap knocked off",
        "Rolled the chained red hydrant off its flange. A fountain springs through the exposed gasket and splits into five jets, with drops falling into a shallow pool",
    )
    cut = plane((0.037, -0.069, 1), 0.171, gun)
    with at((-0.429, 0.098, 0)):
        water.take(cut=invert(cut))
        ring((0, 0, 0.155), 0.169, 0.03, gun, n=16, k=6)
    with loose(
        "Hydrant",
        (0.492, 0.163),
        (-1.451, 0.089, -1.97),
        origin=(0, 0, 0.573),
        kind="roll",
    ):
        water.take(skip=[51, 52], cut=cut)
        water.take("Valve")
        cyl((0, 0, 0.976), 0.043, 0.026, brass, n=12)
    water.drop(
        "Cap", (0.342, -0.427), (-1.59, 0.198, 0.368), pick=[51, 52], kind="bounce"
    )
    with part("Spray", (-0.429, 0.098, 0.159)), at((-0.429, 0.098, 0.139)):
        tube(
            [
                (0, 0, 0),
                (0.022, -0.023, 0.269),
                (0.013, -0.063, 0.654),
                (-0.033, -0.081, 0.956),
                (-0.102, -0.079, 1.196),
            ],
            [0.147, 0.132, 0.113, 0.107, 0.083],
            "W48bdd7",
            n=14,
        )
        curl(
            [
                (-0.061, -0.094, 0.017),
                (-0.053, -0.165, 0.518),
                (-0.117, -0.162, 0.933),
                (-0.148, -0.128, 1.189),
            ],
            0.026,
            "Wafe3f5",
            n=8,
        )
        for j in range(5):
            a = j * T / 5
            span = 0.384 + 0.127 * sin(j * 3.41)

            def path(t):
                return (
                    -0.102 + t * span * cos(a),
                    -0.075 + t * span * sin(a),
                    1.193 + 0.721 * t - (1.074 + 0.176 * sin(j)) * t * t,
                )

            tube(
                [path(t / 9) for t in range(10)],
                [0.067 - 0.0046 * t for t in range(10)],
                "W66dbec" if j % 2 else "W9eeaf3",
                n=8,
            )
            for k in range(3):
                ell(path(1.058 + 0.094 * k), (0.023, 0.027, 0.056), "W4accdf", n=9, m=6)
    role("Spray", "jet")
    pool(
        "Water",
        (-0.194, -0.038),
        1.267,
        0.699,
        "W39b5d2",
        0.031,
        0.151,
        95,
        13,
        "Wb9f2fa",
    )


def bench_splinters():
    park = Original(
        900,
        "Slats snapped",
        "Broke the seat and back across the grain, leaving the cast green end frames, armrests and brass fasteners in place. Four loose slats lie on the ground in front of the bench",
    )
    with at((0, 0.266, 0)):
        park.take(pick=[*range(26), 30, 44])
        for j, k in enumerate([26, 27, 28, 29, 31, 32, 35, 38, 41]):
            p = park.center("Hull", [k])
            a = 0.067 * cos(j * 2.43)
            for s in sides:
                gap = 0.132 + 0.087 * sin(j + s)
                angle = s * (0.176 + 0.071 * cos(2 * j + s))
                pivot = V((0.818 * s, p.y, p.z))
                rot = (0, -angle, 0)
                with at(pivot, rot), at(-pivot):
                    if k not in (26, 27, 29, 31):
                        park.take(
                            pick=[k] if k < 32 else [k, k + 1, k + 2],
                            cut=plane((s, 0, 0), gap + s * a, board(honey)),
                        )
                        for m in range(4):
                            z = p.z + ((m - 1.5) * 0.023 if k >= 32 else 0.007 * cos(m))
                            y = p.y + ((m - 1.5) * 0.021 if k < 32 else 0.012 * sin(m))
                            stick(
                                (a + s * (gap + 0.075), y, z),
                                (
                                    a + s * (gap - 0.092 - 0.039 * sin(m + j)),
                                    y + 0.011,
                                    z + 0.014 * sin(j + m),
                                ),
                                0.017,
                                board(honey),
                                0.003,
                                n=5,
                            )
    for j, (k, x, y, r) in enumerate(
        [
            (26, -0.615, -0.631, -0.318),
            (27, 0.801, -0.678, 0.196),
            (29, 0.177, -0.95, 0.076),
            (31, -0.151, -0.319, -0.133),
        ]
    ):
        park.drop(
            "Slat" + str(j),
            (x, y),
            (0.063, 0.057, r),
            pick=[k],
            cut=plane(((-1) ** j, 0.156, 0.076), -0.091, board(honey)),
            center=(-0.417 * (-1) ** (j + 1), park.center("Hull", [k]).y, 0.454),
        )
    fragments(
        (0.023, -0.39, 0),
        1.23,
        0.729,
        25,
        [board("b0673c"), board(honey)],
        0.113,
        0.029,
        66,
    )


def shelter_shock():
    stop = Original(
        902,
        "Right pillars pushed inward",
        "Pushed the right posts and the roof over the bench. A wedge of side glass has fallen to the pavement while the bus route, destination strip and timetable keep their original lettering",
    )

    @sectioned(
        2, [0.081, 0.313, 0.502, 0.861, 1.146, 1.481, 1.748, 1.914, 2.206, 2.482]
    )
    def bend(v):
        x, y, z = v
        q = soften((x - 0.941) / 1.117)
        return (
            x - q * (0.506 * soften(z / 1.213) - 0.237 * soften((z - 1.381) / 1.283)),
            y + 0.142 * q * soften(z / 1.384),
            z - 0.193 * q * soften((z - 0.295) / 1.792),
        )

    cut = plane((0, -0.774, 1), 1.377, "Hacd9d6")
    stop.take(skip=[13, 15, 17], bend=bend)
    stop.take(pick=[13], cut=plane(cut[0], cut[1], None), bend=bend)
    stop.take("Strip")
    stop.drop(
        "Pane", (2.126, -1.422), (0.093, -1.564, 0.316), pick=[13], cut=invert(cut)
    )
    stop.drop(
        "Rail", (2.714, -0.181), (0.137, -1.516, 0.434), pick=[15, 17], kind="settle"
    )
    glass_chips((1.968, -0.718), 1.198, 1.704, 38, 0.153, 41)


def mailbox_scatter():
    post = Original(
        912,
        "Post broken and letters dropped",
        "Split the cedar post above its steel straps. The red flag is still up, the numbered flap is on the ground and five stamped envelopes have fallen out",
    )
    cut = plane((0.412, -0.641, 1), 0.571, board("e8b37b"))
    with at((-0.594, 0.326, 0)):
        post.take(cut=invert(cut))
    with loose(
        "Mailbox",
        (0.092, 0.268),
        (-1.144, -0.418, -1.208),
        origin=(0, 0.021, 1.213),
        kind="settle",
    ):
        post.take(cut=cut)
        post.take("Flag")
    post.drop("Flap", (0.507, -0.366), (-1.532, 0.037, -0.191), "Flap")
    for j, (x, y, a) in enumerate(
        [
            (-0.534, -0.383, 0.357),
            (-0.112, -0.294, -0.315),
            (-0.281, -0.566, 0.142),
            (0.136, -0.669, 0.49),
            (0.517, -0.846, -0.643),
        ]
    ):
        with loose("Letter" + str(j), (x, y), (0.015, -0.044, a), kind="settle"):
            box(O, (0.273, 0.161, 0.012), ivory, 0.006)
            poly([(-0.134, 0.078), (0.134, 0.078), (0, -0.016)], 0.006, 0.003, "fff9df")
            hairline(
                [(-0.131, 0.077, 0.009), (0, -0.016, 0.009), (0.131, 0.077, 0.009)],
                "c4a981",
                0.0028,
            )
            cyl(
                (0, -0.012, 0.011),
                0.022,
                0.006,
                "Jcb4634" if j % 3 else "J376db0",
                n=11,
            )
    fragments(
        (-0.465, 0.074, 0),
        0.612,
        0.411,
        17,
        [board("a6633b"), board(honey)],
        0.068,
        0.026,
        74,
    )


def bin_upset():
    bin0 = Original(
        917,
        "Bin toppled",
        "Rolled the green bin over its axle and pulled the ribbed lid off the hinge. Five dented food tins, crumpled paper and a strip of orange peel have spilled out",
    )
    bin0.drop(
        "Bin",
        (-0.271, 0.349),
        (-1.528, 0.261, -2.414),
        ["Hull", "WheelLB", "WheelRB"],
        center=(0, 0, 0.578),
        kind="settle",
    )
    bin0.drop("Lid", (0.695, 0.139), (0.023, 0.093, -0.379), "Lid")
    for j, (x, y, r, c) in enumerate(
        [
            (-0.715, -0.357, 0.106, red),
            (-0.263, -0.459, -0.379, blue),
            (-0.064, -0.694, 1.146, "cbb652"),
            (0.298, -0.49, 2.915, red),
            (0.575, -0.652, 0.813, "478e6a"),
        ]
    ):
        with loose("Tin" + str(j), (x, y), (-1.561, 0.151, r), kind="roll"):

            def dent(a, s, z, k):
                w = 1 - 0.216 * soften((0.061 - abs(z)) / 0.05) * max(0, cos(a + 0.61))
                return s * w * cos(a), s * w * sin(a), z

            turned(
                O,
                [
                    (0.078, -0.109),
                    (0.078, -0.084),
                    (0.075, -0.061),
                    (0.078, -0.021),
                    (0.078, 0.023),
                    (0.076, 0.061),
                    (0.079, 0.093),
                    (0.079, 0.116),
                ],
                chrome,
                n=13,
                warp=dent,
            )
            turned(
                O,
                [
                    (0.081, -0.078),
                    (0.081, -0.061),
                    (0.081, -0.021),
                    (0.081, 0.023),
                    (0.081, 0.061),
                    (0.081, 0.079),
                ],
                c,
                n=13,
                warp=dent,
            )
            for z in (-0.106, 0.113):
                ring((0, 0, z), 0.077, 0.007, steel, n=14, k=5)
            cyl((0, 0, 0.117), 0.061, 0.004, gun, n=14)
            ell((0.022, -0.007, 0.121), (0.026, 0.014, 0.005), steel, n=8, m=4)
    crumbs((0.122, -0.573), 0.857, 0.398, [cream, ivory, white], 16, 0.084, 34)
    curl(
        [
            (-0.581, -0.532, 0.025),
            (-0.526, -0.624, 0.028),
            (-0.491, -0.688, 0.067),
            (-0.41, -0.637, 0.144),
            (-0.344, -0.621, 0.114),
        ],
        0.024,
        orange,
        n=7,
    )


def stall_collapse():
    stall = Original(
        932,
        "Front counter crushed",
        "Twisted the awning supports and sagged the counter under the striped canopy. The sign and all three price tickets remain legible and six loose lettuces rolled out of their crate",
    )

    @sectioned(0, [-1.52, -1.14, -0.718, -0.262, 0.025, 0.444, 0.811, 1.275, 1.62])
    def bend(v):
        x, y, z = v
        right = soften((x + 0.62) / 2.271)
        t = soften((z - 0.054) / 0.678)
        high = soften((z - 0.925) / 1.496)
        return (
            x + 0.231 * right * high,
            y - 0.397 * t * right - 0.102 * high,
            z - 0.458 * right * t - 0.041 * high,
        )

    with at((-0.309, 0.577, 0)):
        stall.take(skip=range(252, 318), bend=bend)
    stall.drop(
        "Basket",
        (1.457, -0.774),
        (0.532, 0.256, -0.438),
        pick=range(252, 270),
        kind="settle",
    )
    for j, (x, y, a) in enumerate(
        [
            (-0.761, -0.611, 0.127),
            (-0.302, -0.932, 1.204),
            (0.252, -0.466, 0.458),
            (0.472, -1.121, 1.265),
            (0.871, -1.364, 2.532),
            (0.138, -1.514, 2.411),
        ]
    ):
        k = 270 + j * 8
        stall.drop(
            "Lettuce" + str(j),
            (x, y),
            (a, 0.49 * j, 1.325 * j),
            pick=range(k, k + 8),
            kind="roll",
        )
    fragments(
        (0.733, -0.539, 0),
        1.406,
        0.78,
        21,
        [board("bb6d38"), board(honey)],
        0.106,
        0.034,
        54,
    )


def broken_fence_rail():
    rails = Original(
        946,
        "Both rails split",
        "Snapped the upper and middle rails around the end bolts. A splintered lower rail pulled loose with its pins and the detached diagonal brace has landed in the grass",
    )
    with at((0, 0.271, 0)):
        rails.take(["PostL", "PostR"])
        for j, k in enumerate([5, 10]):
            z = 0.778 + 0.389 * j
            for s in sides:
                p = V((1.586 * s, 0, z))
                with at(p, (0, s * (-0.192 + 0.048 * j), 0.012 * s)), at(-p):
                    edge = 0.492 - 0.067 * j
                    rails.take(
                        pick=range(k, k + 5),
                        cut=plane((s, -0.417, 0.264), edge + 0.264 * z, board(honey)),
                    )
                    for t in range(5):
                        w = (t - 2) * 0.031
                        stick(
                            (s * (edge + 0.061), 0.011, z + w),
                            (
                                s * (edge - 0.179 + 0.048 * sin(5 * t)),
                                0.017 * cos(t),
                                z + w - 0.027,
                            ),
                            0.022,
                            board("d89154"),
                            0.005,
                            n=6,
                        )
    rails.drop("Rail", (0.047, -0.367), (0.045, 0.029, -0.118), pick=range(5))
    rails.drop("Brace", (-0.116, -0.694), (1.513, 0.038, 0.197), pick=range(15, 18))
    fragments(
        (-0.053, -0.104, 0),
        1.586,
        0.731,
        32,
        [board("b87544"), board(honey)],
        0.124,
        0.051,
        73,
    )


def snowman_spill():
    snow = Original(
        974,
        "Head and hat displaced",
        "Tipped the smiling head off the scarf and rolled the snow-dusted top hat away. The postman has dropped his sealed envelope and shed a trail of soft snow clumps",
    )
    with loose("Postman", (-0.454, 0.472), (0.028, -0.136, 0.118), kind="settle"):
        snow.take(skip=[2, *range(11, 34)])
    snow.drop(
        "Snowball",
        (0.661, -0.412),
        (-0.235, 0.738, 0.238),
        pick=[2, *range(11, 27)],
        kind="roll",
    )
    snow.drop(
        "Hat",
        (-0.39, -0.787),
        (-0.892, -0.204, -0.417),
        pick=range(27, 34),
        kind="bounce",
    )
    snow.drop("Letter", (1.162, 0.319), (-1.53, 0.009, -0.468), "Letter", kind="settle")
    crumbs((0.058, -0.365), 1.523, 0.919, ["e5f5fe", "edf9fc", "f7fbff"], 38, 0.099, 17)


def arch_afterparty():
    arch = Original(
        1008,
        "Wedding arch collapsed",
        "Broke both ivory rails above the climbing leaves. The festoon of cake scallops, roses and pearls now lies between the two plinths. The brass bell has slipped from its cradle beside a loose ribbon heart",
    )
    cut = plane((0.014, -0.061, 1), 1.361, board("dbad7a"))
    # Keep the heavy lower fittings upright. The hanging ribbons belong to
    # the fallen posies above the split, even where they reach below it.
    original_posts = [
        *range(4),
        *range(6, 21),
        *range(275, 279),
        *range(281, 296),
        550,
        1161,
    ]
    with at((0, 1.811, 0)):
        arch.take(pick=original_posts, cut=invert(cut))
    with loose(
        "Arch1",
        (-0.147, -0.574),
        (-1.435, -0.017, 0.019),
        origin=(0, 0, 3.342),
        kind="settle",
    ):
        arch.take(skip=original_posts)
        arch.take(pick=original_posts, skip=[15], cut=cut)
        with at((0.041, -0.014, 0)):
            arch.take(pick=[15], cut=cut)
    arch.drop("Arch2", (0.427, -0.141), (-1.472, 0.057, -1.442), "Bell", kind="swing")
    with loose("Heart", (-0.577, -0.167), (0.071, 0.101, -0.425), kind="bounce"):
        loop = []
        for j in range(51):
            a = T * j / 51
            x = 0.407 * sin(a) ** 3
            y = 0.028 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a))
            loop.append((x, y))
        poly(loop, 0, 0.077, "Fe65478")
        tube([(x, y, 0.041) for x, y in loop], 0.017, "Ff59eae", n=6, loop=True)
        for s in sides:
            curl(
                [
                    (0, 0.093, 0.035),
                    (0.216 * s, 0.106, 0.018),
                    (0.549 * s, 0.174, 0.028),
                    (0.833 * s, 0.067, 0.025),
                ],
                0.031,
                "Ff7889a",
                n=7,
            )
    crumbs(
        (-0.172, -0.288), 1.828, 1.229, ["Fe65478", "Ff7889a", "fff6e7"], 53, 0.083, 34
    )
    fragments(
        (0, 0.652, 0),
        2.938,
        1.893,
        26,
        [board("fff2d9"), board(honey)],
        0.167,
        0.056,
        27,
    )
