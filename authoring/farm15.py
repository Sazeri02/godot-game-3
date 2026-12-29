"""Farm deliveries. The animal cargo stays safe, the produce makes a mess."""

from fracture15 import *


def hay_unbound():
    hay = Original(
        261,
        "Cut hay string",
        "Slackened both twine loops and let the round bale unroll in long layers across the front chock. Staggered stalk tips and curled strands break up the edge of the mat",
    )
    with at((-0.083, 0.503, 0)):
        hay.take(pick=range(369, 373))
        with part("Roll", (0, 0, 0.743)):
            hay.take(pick=range(365))
        role("Roll", "roll")
        for j, x in enumerate((-0.365, 0.363)):
            pts = []
            for i in range(27):
                a = -1.31 + i * (3.731 / 26)
                pts.append(
                    (x + 0.09 * cos(a + j), 0.697 * sin(a), 0.747 + 0.701 * cos(a))
                )
            pts.extend([(x + 0.104, 0.281, 0.077), (x + 0.146, 0.154, 0.024)])
            tube(pts, 0.014, "f3d68f", n=7)
        for sign, x in zip(sides, (-0.484, 0.419)):
            curl(
                [
                    (x, -0.599, 0.622),
                    (x + 0.154 * sign, -0.652, 0.275),
                    (x + 0.303 * sign, -0.627, 0.027),
                    (x + 0.353 * sign, -0.787, 0.019),
                    (x + 0.53 * sign, -1.123, 0.015),
                ],
                0.015,
                "c07732",
                n=7,
            )
    rd = Random(734)
    with loose("Sheaf", (-0.018, -0.007), (0, 0, -0.125), kind="settle"):
        for j in range(59):
            x = -0.628 + 0.0214 * j
            end = rd.uniform(-1.19, -0.783)
            z = rd.uniform(0.029, 0.118)
            color = rd.choice(["cb8731", "facd69", "e7ae41", "f6bb50", "bc7b2e"])
            tube(
                [
                    (x, 0.279, 0.391),
                    (x, -0.042, 0.285),
                    (x - 0.027, -0.253, 0.159),
                    (x + 0.047, -0.491, z),
                    (x + 0.116, end + 0.198, 0.044),
                    (x + 0.151, end, 0.021),
                ],
                [0.027, 0.032, 0.029, 0.027, 0.023, 0.009],
                color,
                n=6,
            )
            for k in range(2):
                stick(
                    (x + 0.036, -0.335, 0.136),
                    (
                        x + rd.uniform(-0.057, 0.316),
                        end - rd.uniform(-0.089, 0.19),
                        0.027,
                    ),
                    0.013,
                    "facd69" if k else "ebad45",
                    0.002,
                    n=5,
                )
    for j in range(27):
        y = rd.uniform(-1.204, -0.197)
        x = (0.839 if j % 2 else -0.764) + rd.uniform(-0.141, 0.209)
        a = rd.uniform(-1.3, 1.3)
        stick(
            (x, y, 0.005),
            (x + 0.16 * sin(a), y - 0.16 * cos(a), 0.006),
            0.0066,
            "c9872a" if j % 3 else "fccf67",
            0.003,
            n=5,
        )


def milk_trail():
    churns = Original(
        263,
        "Milk spilled from churn",
        "Snapped the two retaining boards in front of churns 02 and 03. A thick stream follows the lip of the second can and its lid sits in a milky trail. The third still has its cap",
    )
    cut = plane((1, -0.339, 0.614), 0.113, board("e7ad69"))
    with at((-0.196, 0.334, 0)):
        churns.take(skip=[90, 92, 154, 156, *range(114, 152)])
        churns.take(pick=[90, 92], cut=invert(cut))
        churns.take(["Lid_01", "Lid_04", "Lid_05", "Lid_06"])
    churns.drop(
        "Rail",
        (0.666, -0.396),
        (-1.536, 0.014, -0.291),
        pick=[90],
        cut=cut,
        center=(0.253, -0.54, 0.253),
    )
    with loose(
        "Can",
        (-0.264, -0.565),
        (-1.378, 0.32, -2.513),
        origin=(0, -0.253, 0.464),
        kind="roll",
    ):
        churns.take(pick=range(114, 133))
        cyl((0, -0.253, 0.77), 0.137, 0.019, "Jfff7dd", n=24)
    p = V([(l + h) / 2 for l, h in bounds(hull("Can").v[-48:])])
    lip = min(hull("Can").v[-48:], key=lambda u: u.z)
    curl(
        [
            p,
            lip,
            (lip.x + 0.02, lip.y - 0.017, 0.069),
            (lip.x + 0.096, lip.y - 0.026, 0.021),
        ],
        0.037,
        "Jfff9ea",
        n=9,
    )
    churns.drop(
        "CanLid", (-0.576, -0.939), (0.135, 0.031, 0.504), "Lid_02", kind="bounce"
    )
    with loose(
        "LostCan",
        (0.994, 0.104),
        (-1.575, 0.053, -2.722),
        origin=(0.475, -0.253, 0.474),
        kind="roll",
    ):
        churns.take(pick=range(133, 152))
        churns.take("Lid_03")
    churns.drop(
        "RailTie",
        (0.639, -0.621),
        (-1.517, 0.061, -0.341),
        pick=[92],
        cut=cut,
        center=(0.253, -0.54, 0.263),
    )
    pool("Milk", (0.028, -0.911), 0.848, 0.338, "Jfff9ea", 0.017, 0.061, 66, 13)
    fragments(
        (0.387, -0.397, 0),
        0.673,
        0.419,
        12,
        [board("bd8850"), board(honey)],
        0.067,
        0.03,
        41,
    )


def omelette_cartons():
    eggs = Original(
        264,
        "Carton crushed",
        "Sprung the top rail from the numbered egg case and buckled one corner of its moulded tray. The lost row has become three running yolks, cracked shells and two rolling eggs",
    )
    with at((-0.392, 0.415, 0)):
        eggs.take(skip=[37, 38, 39])
        eggs.take(["Tray_1", "Tray_2"])
    eggs.drop("Rail", (-0.497, -0.199), (0.338, 0.089, -0.014), pick=[37, 38, 39])

    def fold(v):
        q = soften((v.x - 0.169) / 0.379) * soften((0.177 - v.y) / 0.406)
        return v.x - 0.082 * q, v.y + 0.083 * q, v.z + 0.094 * q

    out = [15, 23, 31, 39, 47]
    eggs.drop(
        "Tray",
        (0.456, -0.522),
        (0.011, 0.019, -0.183),
        "Tray_3",
        skip=out,
        bend=fold,
        kind="settle",
    )
    for j, (x, y, r) in enumerate([(-0.923, -0.426, 0.284), (-0.217, -1.014, 1.264)]):
        eggs.drop(
            "Egg" + str(j), (x, y), (-1.475, 0.133, r), "Tray_3", [out[j]], kind="roll"
        )
    for j, (x, y) in enumerate([(-0.364, -0.487), (-0.669, -0.774), (-0.139, -0.773)]):
        pool(
            "White" + str(j),
            (x, y),
            0.215,
            0.144,
            "Jf4e4be",
            0.012,
            0.319 * j,
            23 + j,
            3,
        )
        ell((x + 0.017, y - 0.011, 0.025), (0.066, 0.061, 0.031), "Jfcad25", n=14, m=8)
        ell((x + 0.039, y - 0.044, 0.052), (0.015, 0.012, 0.012), "Jffef94", n=8)
        k = out[j + 2]
        c = eggs.center("Tray_3", [k])
        for side in sides:
            sign = side * (1 if j % 2 else -1)
            eggs.drop(
                "Shell%d%s" % (j, "A" if side == 1 else "B"),
                (x + 0.121 * sign, y + 0.074 * side),
                (0.857, -1.016 * side, 0.473 * j),
                "Tray_3",
                [k],
                cut=plane((0.17 * side, 0, side), side * (c.z + 0.17 * c.x), None),
                kind="bounce",
            )
    fragments(
        (-0.437, -0.6, 0),
        0.623,
        0.504,
        21,
        ["ffe8c8", "fbe8cc", ivory],
        0.025,
        0.012,
        87,
    )


def honeycomb_slide():
    hive = Original(
        265,
        "Hive roof fell off",
        "Skewed the two upper hive boxes at their finger joints. The roof skidded onto one eave and a full honey frame slipped out of the open slot, spilling honey under the landing board",
    )
    with at((-0.313, 0.287, 0)):
        hive.take(pick=[*range(52), *range(114, 127)])
        with at((0.061, 0.003, 0), (0, 0, -0.153)):
            hive.take(pick=[*range(52, 77), *range(110, 114)])
        with at((0.011, -0.047, 0), (0, 0, 0.191)):
            hive.take(pick=range(77, 110), skip=[108])
    hive.drop("Roof", (0.709, 0.27), (0.013, 0.517, -0.194), "Roof")
    with loose("Comb", (0.253, -0.612), (0.163, 0.053, -0.378), kind="settle"):
        for s in sides:
            box((s * 0.241, 0, 0), (0.031, 0.643, 0.066), board("c77d39"), 0.008)
            box((0, s * 0.306, 0), (0.453, 0.03, 0.066), board(honey), 0.008)
        box((0, 0, 0), (0.455, 0.592, 0.024), "d07121", 0.008)
        for row in range(7):
            for col in range(8 - row % 2):
                x = 0.0567 * (row - 3)
                y = 0.0671 * (col - 3.5 + 0.5 * (row % 2))
                z = 0.017 + 0.008 * cos(row * 1.72 + col)
                tint = (
                    "Jbb5421"
                    if (row, col) in [(0, 3), (0, 2), (1, 3), (4, 7), (5, 6)]
                    else "Jec9223"
                )
                cyl((x, y, z), 0.036, 0.032, tint, n=6)
                ring((x, y, z + 0.021), 0.035, 0.0057, "ffd062", n=6, k=5)
    pool(
        "Honey",
        (0.091, -0.691),
        0.587,
        0.209,
        "Jf2a526",
        0.023,
        -0.265,
        58,
        10,
        "Jffe266",
    )
    crumbs((0.184, -0.571), 0.418, 0.436, ["ffd062", "f6bb25"], 13, 0.019, 75)


def burst_prize_gourd():
    squash = Original(
        266,
        "Blue ribbon pumpkin split",
        "Split the ribbed skin along a diagonal cut. Added pale flesh, a stringy seed pocket and a trail of pulp. The curling stem and first prize rosette are separate pieces",
    )
    cut = plane((1, -0.277, 0.246), 0.113, "ffbc51")
    for s in sides:
        name = "Rind" + ("L" if s < 0 else "R")
        with loose(
            name,
            (0.156 * s, 0.232 * s),
            (0.041, 0.314 * s, 0.083 * s),
            origin=(0, 0, 0.531),
            kind="settle",
        ):
            squash.take(pick=[0], cut=cut if s > 0 else invert(cut))
            p = V((-0.018, 0, 0.532))
            with at(p, axes(-cut[0] * s)):
                ell((0, 0, 0.003), (0.371, 0.288, 0.034), "de6b21", n=22, m=9)
                for j in range(14):
                    a = j * 2.404
                    r = 0.083 + 0.216 * j / 14
                    x = r * cos(a)
                    y = 0.717 * r * sin(a)
                    curl(
                        [
                            (x * 0.35, y * 0.36, 0.032),
                            (x * 0.632 - 0.029, y * 0.551, 0.055),
                            (x, y, 0.036),
                        ],
                        0.009,
                        "f99929",
                        n=6,
                    )
                    ell(
                        (x, y, 0.038),
                        (0.037, 0.021, 0.012),
                        "fbe4ac",
                        (0, 0, a + 0.41),
                        n=8,
                        m=5,
                    )
    squash.drop(
        "Stem", (0.295, -0.733), (-1.083, 0.242, -1.187), pick=range(1, 13), kind="roll"
    )
    squash.drop(
        "Rosette",
        (-0.109, -1.047),
        (-1.514, 0.024, -0.712),
        pick=range(13, 37),
        kind="bounce",
    )
    pool("Pulp", (0.046, -0.671), 0.847, 0.464, "Jef8d21", 0.026, 0.164, 74, 8)
    crumbs((0.112, -0.705), 0.923, 0.451, ["fbe4ac", "f4ce86"], 31, 0.038, 25)


def orchard_runaways():
    apples = Original(
        267,
        "Apple bushels toppled",
        "Left the green apples on the pallet. Tipped the russets and the red bushel in different directions and rolled a dozen stemmed apples out of each onto the road",
    )
    with at((-0.149, 0.614, 0)):
        apples.take(pick=range(181))
    for j, (p, r, mid, base, center, top) in enumerate(
        [
            (
                (0.958, 0.209),
                (-1.496, 0.131, -2.815),
                (0.374, 0.309, 0.378),
                181,
                (0.374, 0.309, 0.14),
                0.52,
            ),
            (
                (-0.714, -0.568),
                (-1.478, -0.015, -1.974),
                (0, -0.327, 0.354),
                288,
                (0, -0.327, 0.14),
                0.489,
            ),
        ]
    ):
        with loose("Bushel" + str(j), p, r, origin=mid):
            apples.take(pick=range(base, base + 79), skip=[base + 1])
            turned(
                center,
                [
                    (0.248, 0.009),
                    (0.297, top - 0.025),
                    (0.283, top - 0.025),
                    (0.228, 0.009),
                ],
                board("a56937"),
                n=18,
                closed=True,
            )
    starts = [260, 262, 264, 266, 268, 270, 272, 275, 277, 280, 282, 285, 288]
    positions = [
        (0.009, -0.228),
        (0.521, -0.081),
        (0.816, -0.374),
        (0.987, -0.234),
        (0.783, -0.614),
        (0.544, -0.468),
        (0.306, -0.325),
        (0.284, -0.105),
        (1.227, -0.149),
        (1.042, -0.591),
        (0.379, -0.798),
        (0.669, -0.947),
        (-0.249, -0.486),
        (-0.093, -0.655),
        (0.17, -0.597),
        (-0.43, -0.923),
        (-0.612, -1.051),
        (-0.262, -1.048),
        (0.014, -0.925),
        (-0.956, -0.915),
        (0.024, -0.431),
        (-0.274, -0.211),
        (0.209, -1.125),
        (-0.749, -1.242),
    ]
    for j, (x, y) in enumerate(positions):
        m = j % 12
        off = 107 * (j // 12)
        apples.drop(
            "Apple%02d" % j,
            (x, y),
            (0.69 * cos(j * 5), 1.09 * sin(j * 3), 0.415 * j),
            pick=range(starts[m] + off, starts[m + 1] + off),
            kind="roll",
        )


def torn_seed_sacks():
    lot = Original(
        268,
        "Split seam and grain spill",
        "Opened one rolled hem under the red wheat print. Two labeled sacks have tipped off their skid and kernels have run out of the split seam into a low mound",
    )
    with at((-0.064, 0.439, 0)):
        lot.take(pick=[*range(69), *range(131, 193)])
    lot.drop(
        "Sack0",
        (-0.785, -0.284),
        (-1.412, 0.072, -0.491),
        pick=range(69, 100),
        kind="settle",
    )
    cut = plane((-0.166, 0.057, 1), 0.25, "b4763e")
    with loose(
        "Sack1",
        (0.271, -0.513),
        (-1.371, 0.293, -0.94),
        origin=(0.298, -0.254, 0.548),
        kind="settle",
    ):
        lot.take(pick=range(100, 131), cut=cut)
        with at((0.298, -0.254, 0.31), axes(-cut[0])):
            ell((0, 0, 0.004), (0.241, 0.196, 0.048), "bd7e30", n=14, m=8)
            for j in range(23):
                t = 2.416 * j
                q = sqrt(j / 23)
                ell(
                    (0.221 * q * cos(t), 0.161 * q * sin(t), 0.049 - 0.018 * q),
                    (0.048, 0.026, 0.02),
                    "f6d186",
                    (0, 0, t),
                    n=7,
                    m=4,
                )
    lot.drop(
        "Hem",
        (-0.319, -0.946),
        (-1.715, -0.061, 0.019),
        pick=range(100, 131),
        cut=invert(cut),
    )
    with loose("Mound", (-0.122, -0.817), (0.0, 0, 0.502), kind="flow"):
        ell(O, (0.471, 0.254, 0.063), "cf9347", n=17, m=5)
        rd = Random(72)
        for j in range(133):
            t = j * 2.399
            q = sqrt(j / 133)
            ell(
                (0.445 * q * cos(t), 0.238 * q * sin(t), 0.056 * sqrt(1 - q * q)),
                (0.031, 0.016, 0.013),
                rd.choice(["edc370", "f7db94", "d59744"]),
                (0, 0.079, t + 0.221 * j),
                n=6,
                m=4,
            )
    crumbs((-0.143, -0.816), 0.761, 0.419, ["f8d585", "edc370"], 56, 0.027, 47)
