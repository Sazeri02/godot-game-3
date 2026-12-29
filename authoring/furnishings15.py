"""Broken joinery from the moving van. Keep the fabric, panels and brasswork."""

from fracture15 import *
from kits.wreckage import wind_clock_gear
from joinery import cloth, walnut, beech


def concert_crash():
    piano = Original(
        230,
        "Front leg sheared",
        "Sheared the right leg below its brass collar and bent the pedal lyre under the rim. The lid and stay still rest on the curved lacquered grand. Seven ivory and black keys have come loose",
    )
    pick = range(216, 223)
    with loose("Body", (-0.162, 0.058), (0.126, 0.378, 0.156), kind="settle"):
        piano.take(skip=[*range(112, 119), *pick, *range(126, 143)])
        piano.take(("Lid", "StayTube", "StayRod"))

        def buckle(v):
            t = soften((0.685 - v.z) / 0.642)
            return v.x - 0.263 * t, v.y + 0.188 * t, v.z + 0.167 * t

        piano.take(pick=range(126, 143), bend=buckle)
        cyl((0.667, -0.639, 0.661), 0.094, 0.048, beech, n=14)
        for s in sides:
            stick(
                (0.667 + s * 0.041, -0.644, 0.666),
                (0.687 + s * 0.052, -0.612, 0.581 + 0.016 * s),
                0.018,
                board(honey),
                0.005,
            )
    piano.drop(
        "BrokenFoot",
        (0.903, -0.761),
        (-1.448, 0.147, -0.616),
        pick=range(112, 119),
        kind="roll",
    )
    for j, k in enumerate(pick):
        piano.drop(
            "Key" + str(j),
            (-0.056 + 0.094 * j, -1.291 + 0.081 * cos(5 * j)),
            (0.098, 0.082, 0.693 * j),
            pick=[k],
            kind="bounce",
        )
    fragments(
        (0.573, -0.731, 0),
        0.59,
        0.674,
        12,
        [board("804923"), honey, choc],
        0.081,
        0.027,
        29,
    )


def loose_wardrobe_doors():
    oak = Original(
        231,
        "Right door pulled from hinge",
        "Swung the left leaf past center to reveal the hangers, pulled the right leaf and its matching inset panels free, and scattered the two brass hinge pins and screws",
    )
    with at((-0.347, 0.286, 0)):
        oak.take(skip=[*range(37, 41), *range(49, 53)])
        center = (-0.662, -0.424, 1.117)
        with part("Ajar", center), at(center, (0, 0, -0.541)), at(-V(center)):
            oak.take("Door_L")
        role("Ajar", "swing")
        for x, z in [(0.669, 0.36), (0.669, 1.66)]:
            for s in sides:
                bolt((x - 0.012 + s * 0.013, -0.396, z + 0.029), 0.009, F, "4f2819")
            box((x, -0.364, z + 0.014), (0.061, 0.066, 0.092), board("bc7d48"), 0.006)
    oak.drop("Door", (0.719, -0.42), (-1.429, 0.071, -0.528), "Door_R", kind="fall")
    oak.drop("Hanger", (-0.044, -0.897), (0.411, -1.39, -0.94), pick=range(37, 41))
    for j, (x, y) in enumerate([(0.188, -0.546), (0.211, -0.713)]):
        with loose("Pin" + str(j), (x, y), (0.041, 1.527, 0.451 + j)):
            cyl(O, 0.014, 0.159, brass, n=10)
            cyl((0, 0, 0.071), 0.023, 0.037, gilt, n=10)
    screws((0.408, -0.501), 0.28)
    fragments(
        (0.166, -0.499, 0), 0.745, 0.694, 13, [board("935329"), beech], 0.092, 0.023, 19
    )


def tear(p, scale):
    with at(p, scale=scale):
        poly(
            [
                (-0.46, 0.06),
                (-0.33, 0.208),
                (-0.1, 0.126),
                (0.128, 0.172),
                (0.513, -0.124),
                (0.213, -0.172),
                (-0.11, -0.056),
                (-0.218, -0.251),
            ],
            0,
            0.086,
            ink,
            F,
        )
        for j in range(5):
            x = 0.171 * j - 0.36
            ell(
                (x, -0.037, 0.049 * sin(2 * j)),
                (0.134, 0.092, 0.163 - 0.016 * j),
                ivory,
                n=9,
            )
        for j in range(3):
            x = 0.21 * j - 0.31
            curl(
                [
                    (x, -0.028, 0.022),
                    (x + 0.03, -0.082, 0.128),
                    (x + 0.08, -0.053, 0.197),
                ],
                0.014,
                cream,
                n=5,
            )


def ripped_sofa():
    sofa = Original(
        232,
        "Sagging frame and torn fabric",
        "Bent the upholstered rail, opened the buttoned back to show loose stuffing and separated the piped pink cushion. A torn seat slipped forward and exposed the support springs",
    )

    def sag(v):
        x, y, z = v
        q = 1 - min(1, abs(x) ** 1.6)
        return x, y - 0.091 * q * z, z - 0.169 * q * soften((z - 0.049) / 0.518)

    with at((0, 0.237, 0)):
        sofa.take(skip=[11, 12, 13, *range(40, 44), *range(73, 78)], bend=sag)
        with at((0, 0.04, 0.008)):
            sofa.take(pick=range(11, 14), bend=sag)
        for j in range(4):
            x = 0.387 + 0.136 * j
            pts = []
            for i in range(45):
                t = i / 44
                u = x + 0.044 * cos(9 * T * t)
                v = -0.495 + 0.564 * t
                z = 0.412 + 0.019 * sin(9 * T * t)
                pts.append(sag(V((u, v, z))))
            tube(pts, 0.008, iron, n=6)
        p = sag(V((-0.091, 0.166, 0.811)))
        with at(p, (0.061, 0, 0.071)):
            tear(O, 0.396)
            for j in range(7):
                a = 0.071 * j - 0.22
                ell(
                    (a, -0.051, 0.007 + 0.052 * sin(3 * j)),
                    (0.073, 0.063, 0.056),
                    white,
                    n=9,
                    m=5,
                )
    with loose(
        "Seat",
        (0.713, -0.574),
        (0.659, 0.069, 0.354),
        origin=(0.586, -0.094, 0.5),
        kind="settle",
    ):
        sofa.take(pick=range(40, 44))
        with at((0.548, -0.196, 0.587), (-P / 2, 0, -0.149)):
            tear(O, 0.328)
        for j in range(4):
            x = 0.42 + j * 0.061
            curl(
                [
                    (x, -0.209, 0.597),
                    (x + 0.059, -0.238, 0.696),
                    (x + 0.063, -0.282, 0.674),
                ],
                0.006,
                cloth("f7e5b0"),
                n=5,
            )
    sofa.drop(
        "Pillow",
        (-0.159, -0.64),
        (-1.391, 0.14, -0.544),
        pick=range(73, 78),
        kind="bounce",
    )
    crumbs((0.204, -0.643), 0.974, 0.478, [white, ivory], 18, 0.057, 6)


def rocker_collapse():
    chair = Original(
        233,
        "Snapped rocker rail",
        "Snapped the right rocker at a scarf joint, twisted the spindles toward the seat and released the carved top rail. The runner, finials and brass pins can bounce away",
    )
    cut = plane((-0.12, 1, 0.84), 0.196, board("e5a663"))
    with loose("Rocker", (-0.199, 0.153), (0.177, 0.411, -0.169), kind="settle"):

        def lean(v):
            d = max(0, v.z - 0.544)
            return v.x - 0.48 * d * d, v.y - 0.34 * d, v.z - 0.32 * d

        chair.take(skip=[7, 10, 11, 17, *range(38, 42)], bend=lean)
        chair.take(pick=[10], cut=cut)
        for k in (31, 35):
            a = chair.center("Hull", [k])
            p = lean(V((a.x, 0.38, 1.168)))
            stick(p, V(p) + V((0.014, -0.02, 0.046)), 0.019, board(honey), 0.004)
    chair.drop(
        "Runner",
        (0.572, -0.121),
        (0.137, 0.217, -0.436),
        pick=[10, 11],
        cut=invert(cut),
        kind="roll",
    )
    chair.drop("TopRail", (0.073, -0.637), (-1.266, -0.128, -0.246), pick=range(38, 42))
    for j in range(2):
        chair.drop(
            "Finial" + str(j),
            (0.288 - 0.092 * j, -0.788 - 0.151 * j),
            pick=[7 + 10 * j],
            kind="roll",
        )
    fragments(
        (0.064, -0.225, 0), 0.799, 0.587, 13, [board("9d5431"), honey], 0.077, 0.024, 26
    )


def runaway_drawers():
    cabinet = Original(
        234,
        "Jammed and ejected drawers",
        "Jammed three drawers at staggered depths and spilled another three with their brass cup pulls, dovetails and folded knits. A single knitted sock came loose",
    )
    with at((-0.126, 0.457, 0)):
        cabinet.take()
        for i, (key, y) in enumerate(
            [("Drawer_0A", -0.271), ("Drawer_1A", -0.032), ("Drawer_2B", -0.094)]
        ):
            with at((0, y, 0), (0.003 * i, 0.009, 0)):
                cabinet.take(key)
    for i, (key, x, y, ang) in enumerate(
        [
            ("Drawer_2A", -0.608, -0.604, -0.236),
            ("Drawer_1B", 0.403, -0.644, 0.137),
            ("Drawer_0B", 1.027, 0.101, 0.599),
        ]
    ):
        p = cabinet.center(key)
        with loose("Loose" + str(i), (x, y), (0.019, 0.068 * i, ang), origin=p):
            cabinet.take(key)
            if i == 2:
                continue
            for j, c in enumerate([("85bac2", "478990"), ("f6c998", "ce6345")][i]):
                with at(
                    (p.x - 0.14 + 0.295 * j, -0.079, p.z - 0.027),
                    (0.126 * j, 0.067, -0.199 + 0.309 * j),
                ):
                    box(O, (0.275, 0.428, 0.083), cloth(c), 0.046, k=3)
                    box(
                        (0, 0.041, 0.044),
                        (0.266, 0.347, 0.056),
                        cloth(tone(c, 1.09)),
                        0.031,
                        k=2,
                    )
                    for d in (-0.095, -0.063):
                        box((0, d, 0.071), (0.259, 0.018, 0.009), cloth("fff4dc"))
    with loose("Sock", (-0.104, -0.932), (0, 0, 0.421), kind="settle"):
        poly(
            [
                (-0.073, 0.141),
                (0.073, 0.141),
                (0.073, -0.029),
                (0.153, -0.064),
                (0.171, -0.142),
                (0.118, -0.166),
                (-0.067, -0.126),
            ],
            0,
            0.019,
            cloth("d65847"),
        )
        for y in (0.054, 0.092):
            box((0, y, 0.009), (0.146, 0.017, 0.007), cloth("fff0cc"))
    screws((0.74, -0.246), 0.291)


def clockwork_spill():
    clock = Original(
        235,
        "Pendulum housing lost",
        "Kept the carved case and brass hands together. Took off the arched glazing bead and let the pendulum, two weights and three winding gears fall out of the open case",
    )
    with loose(
        "Cabinet",
        (-0.063, 0.242),
        (-1.531, 0.032, -1.479),
        origin=(0, 0, 1.12),
        kind="settle",
    ):
        clock.take(skip=range(23, 29))
        clock.take(["Hour", "Minute"])
        for x in (-0.119, 0.119):
            curl(
                [
                    (x, 0.069, 1.552),
                    (x - 0.037, 0.076, 1.431),
                    (x + 0.022, 0.105, 1.126),
                    (x - 0.079, 0.099, 1.047),
                ],
                0.005,
                brass,
                n=6,
            )
    clock.drop(
        "Pendulum", (-0.455, -0.321), (-1.589, -0.012, -1.135), "Pendulum", kind="roll"
    )
    clock.drop("GlazingBead", (0.17, -0.781), (-1.571, 0, -1.879), pick=[24])
    for j, k in enumerate([26, 28]):
        clock.drop(
            "Weight" + str(j),
            (0.531 + 0.261 * j, -0.248 - 0.054 * j),
            (1.574, 0.13, -0.48 + 0.221 * j),
            pick=[k],
            kind="roll",
        )
    for j, (x, y, r) in enumerate(
        [(-0.188, -0.42, 0.123), (0.104, -0.237, 0.091), (0.019, -0.437, 0.06)]
    ):
        with loose("Gear" + str(j), (x, y), (0.03, 0.018, 0.182 * j), kind="bounce"):
            wind_clock_gear(O, r, brass, 21 - j * 5)
    fragments(
        (0.204, -0.509, 0),
        1.14,
        0.553,
        29,
        ["H91cbdc", "T94d5d8", "Hb6e6e9"],
        0.093,
        0.013,
        68,
        spec=white,
    )


def collapsed_bunk():
    bunk = Original(
        236,
        "Upper berth collapsed",
        "Cut the foot posts above the lower blanket. The checked top quilt, rails and mattress now slide to the foot. The ladder, pillow and stuffed rabbit have landed separately",
    )

    def upper(v):
        x, y, z = v
        t = (x + 1.01) / 2.02
        return x + 0.133 * t, y - 0.052 * t, z - 0.531 * t

    with at((-0.081, 0.333, 0)):
        bunk.take(pick=[*range(10), 12, 17, *range(20, 297)])
        for k in (10, 15):
            cut = plane((0.316, 0.223, 1), 0.983 + 0.209 * (k == 15), board("da9863"))
            bunk.take(pick=[k], cut=invert(cut))
            cut2 = plane((0.316, 0.223, 1), 1.478 + 0.209 * (k == 15), board("de9a61"))
            with at((0.133, -0.052, -0.531)):
                bunk.take(pick=[k], cut=cut2)
                bunk.take(pick=[k + 1, k + 3, k + 4])
        bunk.take(pick=range(297, 579), skip=range(315, 319), bend=upper)
        for s in sides:
            for j in range(3):
                x = 0.981 + j * 0.026
                y = 0.472 * s
                stick(
                    (x, y, 0.717),
                    (x - 0.006, y + 0.017, 0.808 - 0.023 * j),
                    0.014,
                    board(honey),
                    0.005,
                )
    bunk.drop("Ladder", (-0.13, -0.729), (-1.449, 0.078, -1.695), pick=range(579, 592))
    bunk.drop(
        "Pillow",
        (-1.366, -0.459),
        (0.201, 0.095, 0.422),
        pick=range(315, 319),
        kind="bounce",
    )
    bunk.drop(
        "Rabbit",
        (0.945, -0.389),
        (-1.375, 0.27, -1.243),
        pick=range(592, 606),
        kind="bounce",
    )
    fragments(
        (1.021, -0.13, 0), 0.536, 0.881, 13, [board("a55631"), honey], 0.095, 0.042, 77
    )


def broken_break():
    table = Original(
        238,
        "Corner rail split",
        "Stripped the near cushion and pulled its gilded corner down onto the floor. Split the numbered rack across the felt and let nine balls roll through the gap",
    )
    cut = plane((1, -0.422, 0.66), 1.051, board(honey))
    with at((-0.146, 0.195, 0)):
        table.take(skip=[*range(51, 56), 80, 81, *range(84, 88)])
        table.take(pick=range(51, 56), cut=invert(cut))
    table.drop(
        "Rail", (0.706, -0.829), (0.153, 0.139, -0.367), pick=range(51, 56), cut=cut
    )
    table.drop(
        "Corner", (1.261, -0.524), (0.127, 0.509, -0.612), pick=[80, 81], kind="bounce"
    )
    table.drop(
        "Cue", (-0.67, -0.755), (0.016, 0.004, 0.061), pick=range(84, 88), kind="roll"
    )
    felt = [
        (-0.414, -0.074),
        (0.042, -0.392),
        (-0.285, -0.429),
        (0.305, 0.095),
        (0.642, -0.023),
        (0.87, 0.311),
        (0.763, -0.408),
    ]
    floor = [
        (0.169, -0.683),
        (0.327, -0.876),
        (0.978, -0.679),
        (1.297, -0.883),
        (1.569, -0.302),
        (0.781, -1.148),
        (0.569, -1.016),
        (0.502, -0.538),
        (1.293, -0.196),
    ]
    for j, (x, y) in enumerate(felt + floor):
        key = "Ball_%02d" % j
        table.drop(
            key,
            (x - 0.146, y + 0.195) if j < 7 else (x, y),
            (0, 0, 0.397 * j),
            key,
            height=0.809 if j < 7 else 0,
            kind="roll",
        )
    fragments(
        (0.635, -0.733, 0), 0.736, 0.463, 11, [board("804923"), honey], 0.053, 0.025, 92
    )


def library_tumble():
    case = Original(
        239,
        "Shelf failure",
        "Broke the third shelf across the grain and tipped both halves inwards onto the row below. Twelve individual leatherbound books with gilded spines spill out to the front",
    )
    with at((-0.07, 0.338, 0)):
        case.take(skip=range(239, 332))
        cut = plane((1, 0.307, -0.131), -0.057, board(honey))
        for s in sides:
            p = V((s * 0.604, 0, 0.948))
            with at(p, (0.028, -0.17 * s, 0)), at(-p):
                case.take(pick=[239, 240], cut=cut if s > 0 else invert(cut))
    starts = [241, 248, 255, 263, 271, 279, 287, 294, 302, 309, 317, 325, 332]
    books = [
        (-0.472, -0.108, 0.141),
        (-0.068, -0.142, -0.127),
        (0.321, -0.09, 0.421),
        (0.754, 0.027, 0.329),
        (-0.751, -0.434, -0.515),
        (-0.199, -0.548, -0.306),
        (0.487, -0.507, 0.235),
        (-0.529, -0.256, -0.136),
        (-0.084, -0.22, -0.654),
        (0.133, -0.375, 0.624),
        (0.171, -0.385, 0.218),
        (0.681, -0.352, 0.936),
    ]
    for j, (x, y, a) in enumerate(books):
        case.drop(
            "Volume" + str(j),
            (x, y),
            (0.012 * cos(j), -1.544 if j % 3 else 1.56, a),
            pick=range(starts[j], starts[j + 1]),
            support=["Volume" + str(n) for n in range(j)],
        )
    fragments(
        (0.069, -0.318, 0), 0.996, 0.642, 17, [beech, board("a55631")], 0.053, 0.015, 16
    )


def table_top_crack():
    cafe = Original(
        240,
        "Cracked bistro top",
        "Split the inlaid star and edge band on one plane. One setting still balances on the pedestal while the other lost its saucer, espresso and pastry",
    )
    cut = plane((1, -0.137, -0.085), 0.045, board("d19252"))
    with at((-0.258, 0.205, 0)):
        cafe.take(pick=range(17))
        with part("Top0", (-0.086, 0, 0.923)):
            cafe.take(pick=range(17, 45), cut=invert(cut))
            cafe.take(pick=range(54, 70))
        role("Top0", "settle")
    cafe.drop(
        "Top1", (0.338, -0.037), (0.029, 0.152, -0.736), pick=range(17, 45), cut=cut
    )
    cafe.drop("Saucer", (0.763, -0.723), (0.094, 0.05, 0.348), pick=[45, 46])
    cafe.drop(
        "Cup", (0.067, -0.786), (-1.562, 0.034, -0.671), pick=range(47, 52), kind="roll"
    )
    cafe.drop(
        "Croissant",
        (-0.252, -0.414),
        (0.364, -0.157, 0.421),
        pick=range(70, 77),
        kind="bounce",
    )
    pool("Coffee", (0.272, -0.677), 0.257, 0.182, "J6f331d", 0.015, 0.292, 5, 8)
    fragments(
        (0.472, -0.397, 0),
        0.587,
        0.482,
        15,
        ["J1c606b", "J2e8d91", ivory],
        0.042,
        0.015,
        90,
    )
    crumbs((-0.226, -0.421), 0.241, 0.165, honey, 11, 0.014, 11)


def mirror_crack(y, r):
    center = (0.18 * r, y, -0.264 * r)
    for j in range(8):
        a = (j + 0.366) * T / 8 + 0.113 * cos(3 * j)
        x, z = r * cos(a), r * sin(a)
        rad = V((-sin(a), 0, cos(a))) * r
        pts = [
            V(center).lerp(V((x, y, z)), t) + rad * 0.089 * sin(t * 9 + j) * sin(t * P)
            for t in (0, 0.267, 0.335, 0.611, 0.772, 1)
        ]
        hairline(pts, ink, r * (0.011 if j % 2 else 0.008))
        if j % 3:
            hairline(
                [
                    pts[3],
                    pts[4] + rad * 0.127,
                    pts[4] + rad * 0.206 + (pts[5] - pts[4]) * 0.22,
                ],
                ink,
                r * 0.006,
            )
    poly(
        [
            (r * x, r * z)
            for x, z in [
                (0.07, -0.274),
                (0.19, -0.189),
                (0.294, -0.301),
                (0.215, -0.379),
            ]
        ],
        -y,
        0.009,
        ink,
        F,
    )


def vanity_fracture():
    dresser = Original(
        242,
        "Mirror shattered",
        "Released the oval mirror from both uprights. Two bulbs have left their sockets and the others went dark. A displaced bottle trails a pool of turquoise perfume",
    )
    with at((-0.125, 0.481, 0)):
        dresser.take(skip=[35, 36, 37])
    with loose(
        "Frame", (0.043, -0.414), (-1.513, 0.021, -1.216), origin=(0, 0.111, 1.326)
    ):
        dresser.take("LookingGlass", skip=[10, 22], paint={"Lfff1c7": "Jfff5d8"})
        with at((0, 0.111, 1.326), (-0.057, 0, 0), (0.816, 1, 1)):
            mirror_crack(-0.061, 0.422)
    for j, k in enumerate((10, 22)):
        dresser.drop(
            "Bulb" + str(j),
            (0.61 - 0.029 * j, -0.367 - 0.221 * j),
            (-1.51, 0.122, 0.23 + j),
            "LookingGlass",
            [k],
            kind="roll",
            paint={"Lfff1c7": "Jfff5d8"},
        )
    dresser.drop(
        "Bottle",
        (-0.648, -0.143),
        (-1.422, -0.164, -0.862),
        pick=range(35, 38),
        kind="roll",
    )
    pool("Perfume", (-0.564, -0.024), 0.163, 0.098, "J45afa9", 0.012, 0.628, 8, 5)
    fragments(
        (0.041, -0.279, 0),
        0.883,
        0.691,
        22,
        ["H91cbdc", "Hb6e6e9"],
        0.056,
        0.015,
        19,
        spec=white,
    )


def piano_key_spill():
    upright = Original(
        244,
        "Keys and soundboard ejected",
        "Pried off the right panel, exposing the copper strings and felt hammers. A diagonal split in the keybed leaves the treble keys, gilt lyre panel and a handful of loose sharps on the floor",
    )
    cut = plane((1, 0.086, -0.263), -0.158, board("bd8551"))
    bed = [57, 58, 59, 152]
    with at((-0.113, 0.233, 0)):
        upright.take(skip=[*range(39, 50), *bed, 62, 63, *range(110, 152)])
        upright.take(pick=bed, cut=invert(cut))
        for i in range(13):
            x = 0.328 + 0.021 * i
            stick((x, -0.108, 0.787), (x + 0.038, -0.108, 1.213), 0.005, brass, n=6)
            if i % 2:
                stick(
                    (x, -0.126, 0.801),
                    (x, -0.134, 0.969 + 0.049 * cos(i)),
                    0.009,
                    board("b8733a"),
                    0.002,
                )
                ell(
                    (x, -0.144, 0.969 + 0.049 * cos(i)),
                    (0.021, 0.028, 0.035),
                    cloth("faf1d7"),
                    n=8,
                    m=6,
                )
    with loose(
        "Treble", (0.503, -0.542), (0.062, 0.126, -0.26), origin=(0.369, -0.328, 0.736)
    ):
        upright.take(pick=bed, cut=cut)
        upright.take(pick=[62, 63, *range(117, 152)])
    upright.drop("Lyre", (0.995, -0.109), (-1.526, 0.019, -0.747), pick=range(39, 50))
    for j, k in enumerate(range(110, 117)):
        upright.drop(
            "Key" + str(j),
            (-0.444 + 0.087 * j, -0.458 + 0.098 * sin(j * 3)),
            (0.016, 0.031, 0.154 + 0.427 * sin(4 * j)),
            pick=[k],
            kind="bounce",
        )
    fragments(
        (0.119, -0.339, 0),
        0.893,
        0.531,
        18,
        [board("83412e"), board(honey)],
        0.066,
        0.023,
        22,
    )
