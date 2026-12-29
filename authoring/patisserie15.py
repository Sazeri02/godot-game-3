"""Buttercup Valley pastry counter. Measured against deliveries 210–219."""

from fracture15 import *
from icing import piped_rose, sugar, fondant, web
from pantry import berry, cheddar, wax, ginger, toast, jam, vanilla


def cake_landslide():
    cake = Original(
        210,
        "Tier collapse",
        "Compressed the rose piping against the wooden board and tore both straps. The middle tier slides out of line, the crown rolls into a puddle of buttercream and the sugar couple lands together on its own little plinth",
    )
    cake.take()

    def slump(v):
        x, y, z = v
        t = max(-0.01, (z - 0.137) / 0.567)
        q = 0.57 - 0.229 * x + 0.091 * sin(3 * y + 2 * x)
        return (
            x * (1 + 0.16 * t * (1 - t)) - 0.064 * t,
            y + 0.037 * t,
            0.137 + q * (z - 0.137),
        )

    cake.take("Tier_1", bend=slump)
    for s in sides:
        # The loose ends still pass through the keeper plates.
        strip(
            [
                (0.61 * s, -0.479, 0.106),
                (0.637 * s, -0.534, 0.236),
                (0.685 * s, -0.612, 0.191),
                (0.726 * s, -0.702, 0.086),
                (0.78 * s, -0.793, 0.019),
                (0.853 * s, -0.962, 0.018),
            ],
            0.082,
            0.018,
            web,
        )
        box(
            (s * 0.641, -0.554, 0.224),
            (0.113, 0.083, 0.051),
            brass,
            0.008,
            (0.31, 0, 0.14 * s),
        )
        box(
            (s * 0.641, -0.55, 0.248),
            (0.084, 0.064, 0.021),
            iron,
            0.005,
            (0.31, 0, 0.14 * s),
        )
        strip(
            [
                (0.61 * s, 0.479, 0.106),
                (0.667 * s, 0.56, 0.196),
                (0.693 * s, 0.703, 0.112),
                (0.704 * s, 0.783, 0.016),
                (0.752 * s, 0.993, 0.016),
            ],
            0.08,
            0.019,
            web,
        )
    # Sized to touch one another across the cracked fondant.
    cake.drop(
        "SlidingTier",
        (0.071, 0.092),
        (-0.056, 0.204, 0.25),
        "Tier_2",
        scale=(1.034, 1.012, 0.862),
        height=0.316,
        kind="settle",
    )
    cake.drop(
        "TippedCrown", (0.963, -0.198), (0.479, 1.08, 0.272), "Tier_3", height=0.027
    )
    cake.drop(
        "Topper",
        (1.364, -0.621),
        (0.135, -0.223, -0.116),
        "Topper",
        height=0.023,
        kind="bounce",
    )
    pool("Icing", (0.971, -0.499), 0.932, 0.668, "Jffded0", 0.059, -0.156, 4, 9, white)
    # A run of jam between torn sheets of sponge.
    for j, (a, h) in enumerate(
        [(-1.79, 0.24), (-1.614, 0.207), (-1.463, 0.218), (-1.283, 0.197)]
    ):
        with at(rot=(0, 0, a)):
            ell((0.667, 0, h), (0.121, 0.132, 0.086), "edb971", n=12, m=6, q=0.68)
            ell((0.679, 0, h + 0.013), (0.117, 0.139, 0.024), "Jd83658", n=10, m=5)
            ell((0.687, 0, h + 0.069), (0.119, 0.158, 0.048), sugar, n=12, m=6)
    curl(
        [
            (-0.458, -0.567, 0.28),
            (-0.45, -0.736, 0.161),
            (-0.432, -0.804, 0.033),
            (-0.193, -0.912, 0.049),
            (-0.181, -1.006, 0.033),
        ],
        0.037,
        fondant,
        n=7,
    )
    with loose("Rose", (-0.141, -1.019), (0.371, 0, 0.648), kind="bounce"):
        piped_rose(O, 0.092, O)
    crumbs((0.222, -0.872), 0.423, 0.29, ["edb971", sugar, fondant], 21, 0.026, 6)


def split_emmental():
    cheese = Original(
        211,
        "Rind split",
        "Opened a second fracture through the red wax and the recessed eyes. The larger section rests on the slate, a broken strip of rind peels away and the cut sample lands on its edge",
    )
    cut = plane((1, 0.472, 0.052), -0.041, "ffdc80")
    with at((-0.14, 0.241, 0)):
        cheese.take(pick=[0, 1])

    # The faces with eyes, a bottom plate and the rim form a single
    # enclosing volume. The thin band of wax sits proud of its surface.
    def slice_wheel(cut):
        cheese.take(pick=range(2, 43), cut=cut, joined=True)
        cheese.take(pick=range(43, 46), cut=plane(cut[0], cut[1], None))

    with loose("Wheel0", (-0.083, 0.249), (0, 0, -0.097), height=0.071, kind="settle"):
        slice_wheel(cut)
    with loose(
        "Wheel1", (-0.577, -0.176), (0.027, -0.161, 0.202), support=["Hull", "Wheel0"]
    ):
        slice_wheel(invert(cut))
    cheese.drop(
        "Wheel2",
        (0.598, -0.749),
        (0.074, -0.032, -0.178),
        "Sample",
        kind="bounce",
        support="Hull",
    )
    with loose("Wax", (-0.547, -0.672), (0.169, -0.057, -0.273), kind="bounce"):
        surface(
            [
                [
                    (x, 0.048 * sin(21 * x), z + 0.039 * sin(x * 13))
                    for x in row(15, 0.039)
                ]
                for z in (0, 0.053, 0.117)
            ],
            wax,
            back="edb755",
            thickness=0.008,
        )
    crumbs(
        (0, -0.312), 1.056, 0.624, [cheddar, "f8c55c", wax], 14, 0.053, 3, (-P, -0.074)
    )


def burst_melon_crate():
    boxset = Original(
        212,
        "Broken crate",
        "Pulled two nailed rails from the numbered fruit crate. Three striped melons roll free and the top one bursts into two halves with pale pith, red flesh, seeds and a streak of juice",
    )
    lost = [8, 10, 12, 14, 16, 18, 20, 25, 27, *range(41, 53)]
    # Keep the two back rows and one front melon.
    with at((-0.161, 0.25, 0)):
        boxset.take(
            skip=lost + list(range(100, 106)) + list(range(127, 133)) + [139, 140, 141]
        )
    boxset.drop(
        "Rail",
        (-0.388, -0.717),
        (-1.26, 0.092, 0.133),
        pick=[14, 16, 18, *range(41, 53)],
        kind="bounce",
    )
    for k, (x, y, ang) in enumerate(
        [(-0.862, -0.438, -0.203), (-0.31, -0.981, -0.079)]
    ):
        with loose("Splinter" + str(k), (x, y), (0, 0, ang)):
            split_board(O, 0.685, 0.147, 0.042, board("bd733d"))
            bolt((-0.207, 0, 0.021), 0.017, Z, gun)
    for k, (p, index) in enumerate(
        [
            ((-0.996, -0.969), 100),
            ((0.781, 0.29), 103),
            ((0.36, -1.074), 127),
            ((0.902, -0.116), 130),
        ]
    ):
        boxset.drop(
            "Melon" + str(k),
            p,
            (k * 0.71, 0.341, -k * 0.86),
            pick=range(index, index + 3),
            kind="roll",
        )
    cut = plane((0.173, -0.03, 1), 0.881, "94ba58")
    for k, (p, rot) in enumerate(
        [
            ((0.481, -0.54), (0.761, 0.341, 0.148)),
            ((0.992, -0.706), (-2.06, 0.21, -0.052)),
        ]
    ):
        edge = invert(cut) if k == 0 else cut
        with loose(
            "Rind" + str(k + 1),
            p,
            rot,
            origin=(0.03, 0, 0.88),
            height=0.011,
            kind="bounce",
        ):
            boxset.take(pick=[139, 140, 141], cut=edge)
            with at((0.028, 0.002, 0.876), axes(-edge[0])):
                cyl(O, 0.195, 0.009, "f4efbe", Z, n=28)
                cyl((0, 0, 0.005), 0.173, 0.009, "Jf8484e", Z, n=24)
                for j, (x, y) in enumerate(circle(9)):
                    ell(
                        (0.121 * x, 0.129 * y, 0.01),
                        (0.008, 0.016, 0.004),
                        choc,
                        (0, 0, j * 0.657),
                        n=7,
                        m=4,
                    )
    pool(
        "Juice",
        (0.622, -0.729),
        0.689,
        0.409,
        "Jfb7580",
        0.019,
        -0.213,
        2,
        11,
        "ffa4a6",
    )
    crumbs((0.568, -0.761), 0.583, 0.335, choc, 13, 0.012, 18)


def sundae_slide():
    sundae = Original(
        213,
        "Smashed sundae dish",
        "Fractured the turquoise coupe through the gold line and laid out three flattened, melting scoops with preserved fruit, two striped wafers and the long-stemmed cherry",
    )
    cut = plane((0.27, -0.51, 1), 1.021, "b3efdf")
    with at((-0.489, 0.189, 0)):
        sundae.take(pick=range(6), cut=invert(cut))
    sundae.drop(
        "Rim",
        (0.482, 0.37),
        (-0.246, 0.208, 0.52),
        pick=range(6),
        cut=cut,
        kind="bounce",
    )
    for j, (p, c) in enumerate(
        [
            ((-0.716, -0.484), "ffa0ae"),
            ((0.018, -0.394), "aff1ae"),
            ((0.577, -0.211), "d78758"),
        ]
    ):
        sundae.drop(
            "Scoop" + str(j),
            p,
            (0.03, 0.116, 0.253 * j),
            pick=range(6 + 25 * j, 31 + 25 * j),
            height=0.018,
            scale=(1.088, 1.06, [0.665, 0.839, 0.54][j]),
            kind="settle",
        )
        pool(
            "Melt" + str(j),
            p,
            0.539,
            0.397,
            "J" + c,
            0.029 + 0.003 * j,
            0.341 * j,
            2 * j + 1,
            5,
            white,
        )
    sundae.drop(
        "Cherry", (-1.113, -0.75), (0.414, 0.2, -0.115), pick=range(91, 95), kind="roll"
    )
    sundae.drop(
        "Cream",
        (-0.429, 0.183),
        (0.137, 0.233, -0.275),
        pick=[89, 90],
        height=0.607,
        scale=0.896,
        kind="settle",
    )
    for j, (x, y) in enumerate([(0.146, -0.987), (0.866, -0.641)]):
        sundae.drop(
            "Wafer" + str(j),
            (x, y),
            (0.096, 1.932 if j == 0 else 1.401, 0.131 + j * 0.653),
            pick=range(81 + j * 4, 85 + j * 4),
            kind="roll",
        )
    fragments(
        (-0.168, -0.134, 0), 1.18, 0.915, 17, ["J4daeb5", gilt, ice], 0.087, 0.023, 7
    )


def splashed_jelly():
    jelly = Original(
        214,
        "Jelly slumped off the plate",
        "Broke the two-tone dessert plate along a chord and bent the fluted jelly into a soft folded wave. A cherry and one seeded strawberry rolled into the glaze",
    )
    cut = plane((1, -0.051, 0.411), 0.412, "fff2d7")
    jelly.drop(
        "Dish",
        (-0.627, 0.12),
        (0.0, 0, -0.116),
        cut=invert(cut),
        center=O,
        kind="settle",
    )
    jelly.drop(
        "Shard",
        (-0.246, -0.89),
        (0.039, -0.041, -1.09),
        cut=cut,
        center=(0.516, 0, 0),
        kind="bounce",
    )

    def flop(v):
        x, y, z = v
        f = z - 0.096
        return (
            x * (1.096 + 0.104 * sin(f * 4)) + 0.187 * f,
            y * (1.157 + 0.04 * sin(f * 7)) + 0.109 * f,
            0.098
            + f * (0.396 + 0.206 * y + 0.046 * sin(x * 8))
            + 0.316 * max(0, f - 0.568),
        )

    jelly.drop(
        "Slumped",
        (0.477, 0.093),
        (-0.015, 0.017, -0.326),
        "Pudding",
        skip=[*range(44, 62), *range(67, 71)],
        bend=flop,
        height=0.026,
        kind="settle",
    )
    jelly.drop(
        "Cherry",
        (0.133, -0.624),
        (-0.36, 0.186, -0.3),
        "Pudding",
        range(67, 71),
        kind="roll",
        height=0.007,
    )
    jelly.drop(
        "Berry",
        (0.908, -0.672),
        (0.631, 1.286, 0.177),
        "Pudding",
        range(44, 62),
        kind="roll",
    )
    pool(
        "Glaze",
        (0.558, -0.127),
        0.863,
        0.817,
        "Jcf3152",
        0.036,
        -0.292,
        12,
        11,
        "ffc3cb",
    )
    fragments((-0.463, -0.346, 0), 0.98, 0.601, 10, ["Jdcf3ef", teal], 0.067, 0.019, 13)


def popcorn_collapse():
    cart = Original(
        215,
        "Lost axle and canopy",
        "Wrenched out the right spoked wheel and knocked the striped awning free of its brass collars. The bent cart retains its kettle and crank. The front pane cracked and popcorn tumbled out",
    )

    def rack(p):
        t = max(0, p.z - 0.82)
        p.x += 0.38 * t
        p.z -= 0.49 * t
        return p

    with loose(
        "Cart",
        (-0.547, 0.241),
        (-0.106, 0.217, -0.102),
        origin=(0, 0, 0.56),
        kind="settle",
    ):
        cart.take(pick=range(47), skip=[31], bend=rack)
        cart.take(("Wheel_L", "Kettle", "Crank"), bend=rack)
        # Keep a shallow layer in the hopper.
        for y in row(4, 0.137):
            for x in row(6, 0.121):
                for k in range(3):
                    a = T * k / 3 + x * 31
                    ell(
                        (
                            x + 0.022 * cos(a),
                            y + 0.023 * sin(a),
                            0.872 + 0.014 * cos(k + y * 8),
                        ),
                        (0.051, 0.049, 0.048),
                        [white, vanilla, "ffe2a6"][k],
                        n=7,
                        m=4,
                    )
        for s in sides:
            with at((0.137, -0.316, 0.818)):
                poly(
                    [
                        (s * 0.011, 0),
                        (s * 0.371, 0),
                        (s * 0.419, 0.277),
                        (s * 0.286, 0.094),
                        (s * 0.188, 0.164),
                    ],
                    0,
                    0.012,
                    "G9ae2ff",
                    F,
                )
    cart.drop(
        "Canopy",
        (0.796, 0.196),
        (0.113, 0.208, -0.356),
        pick=range(246, 282),
        kind="fall",
    )
    cart.drop("Wheel", (0.557, -0.667), (0.092, -1.273, -0.147), "Wheel_R", kind="roll")
    for j in range(35):
        a = j * 2.413
        d = (j / 35) ** 0.638
        x = -0.206 + 0.724 * d * cos(a)
        y = -0.669 + 0.477 * d * sin(a)
        for k in range(3):
            ell(
                (
                    x + 0.029 * cos(k * 2.02 + a),
                    y + 0.023 * sin(k * 2.02 + a),
                    0.047 + 0.023 * (k == 2),
                ),
                (0.054, 0.048, 0.049),
                [white, vanilla, "ffe2a6"][k],
                n=7,
                m=4,
            )
    fragments((-0.461, -0.491, 0), 0.786, 0.492, 14, [ice, glass], 0.069, 0.021, 3)
    screws((0.219, -0.322), 0.273, 3)


def jammed_pies():
    tin = Original(
        216,
        "Top two pies dropped",
        "Kept the two lower tins on their oak feet. Tipped the upper lattice pie across the loose tin, peeled a crust into the jam and knocked off its cherry",
    )
    for j in range(2):
        tin.drop(
            "Crust" + str(j),
            (-0.559, 0.282),
            None,
            "Pie_" + str(j + 1),
            center=O,
            height=0.2 * j,
            kind="stay",
        )
    tin.drop(
        "Crust2",
        (0.611, 0.286),
        (0.04, 0.119, -0.316),
        "Pie_3",
        skip=range(8),
        support=["Crust0", "Crust1"],
    )
    key = "Pie_4"
    cap = [
        i
        for i, (a, b, *q) in enumerate(tin.parts[key].shells)
        if min(p.z for p in tin.parts[key].v[a:b]) > 1.192
    ]
    tin.drop(
        "Crust3",
        (0.133, -0.719),
        (0.223, -0.184, 0.345),
        key,
        skip=cap + list(range(8)),
        support=["Crust0", "Crust1", "Crust2"],
        height=0.016,
    )
    pool("Jam", (0.223, -0.627), 0.909, 0.55, "Jc31d41", 0.034, 0.314, 7, 11, "ff8597")
    if cap:
        tin.drop(
            "Cherry",
            (0.692, -0.748),
            (-1.113, -0.326, 0.286),
            key,
            cap,
            kind="roll",
            height=0.014,
        )
    for k in range(5):
        a = 0.923 * k
        ell(
            (0.692 - 0.2 * cos(a), -0.522 - 0.111 * k, 0.076),
            (0.081, 0.076, 0.078),
            ["Jd92846", "J9e1941"][k % 2],
        )
    with loose("Crimp", (-0.605, -0.74), (0.36, 0.34, -0.285), kind="bounce"):
        tube(
            [(x, 0.074 * sin(x * 6), 0.014 * sin(x * 38)) for x in row(24, 0.022)],
            0.049,
            ginger,
            n=7,
        )
    crumbs(
        (0.023, -0.456),
        1.161,
        0.628,
        [ginger, "e18e35", "b96c35"],
        25,
        0.039,
        2,
        (-P, 0.216),
    )


def orchard_pear_halves():
    fruit = Original(
        217,
        "Pear cleaved down core",
        "Cut both halves directly through the blush and lenticels. Opened the fresh white flesh along two fibrous seed beds, kept the numbered tag with the stem and added a trickle of juice",
    )
    cut = plane(Y, -0.0016, "fff2ca")
    for s in sides:
        rot = (-s * 1.09, 0.06, 0.287 if s == 1 else 2.824)
        with loose(
            "Half" + str(1 if s == 1 else 2),
            (-s * 0.769, 0.061 * s),
            rot,
            origin=(0, 0, 0.71),
            kind="settle",
        ):
            fruit.take(pick=[0], cut=cut if s > 0 else invert(cut))
            fruit.take(
                pick=[
                    i for i in range(1, 89) if fruit.center("Hull", [i]).y * s > 0.014
                ]
            )
            if s > 0:
                fruit.take(pick=range(89, 100))
            ell((0.007, -s * 0.013, 0.551), (0.207, 0.019, 0.266), "efd9aa", n=26)
            ell((0.007, -s * 0.023, 0.551), (0.178, 0.013, 0.239), "e7ba89", n=24)
            curl(
                [
                    (0, -s * 0.009, 0.119),
                    (0.036, -s * 0.023, 0.256),
                    (0.016, -s * 0.021, 0.684),
                    (-0.013, -s * 0.009, 0.99),
                    (-0.235, -s * 0.003, 1.5),
                ],
                0.016,
                "ebd8ae",
                n=7,
            )
            for j in sides:
                ell(
                    (0.083 * j, -s * 0.041, 0.513),
                    (0.037, 0.024, 0.098),
                    choc,
                    (0, -0.375 * j, 0.06),
                    n=14,
                )
                ell(
                    (0.083 * j - 0.009, -s * 0.063, 0.496),
                    (0.006, 0.004, 0.029),
                    honey,
                    (0, -0.375 * j, 0.06),
                    n=9,
                )
    pool(
        "Nectar", (-0.46, -0.261), 0.899, 0.49, "Je6be68", 0.015, -0.541, 3, 8, "fff2c9"
    )
    for j in range(4):
        ell(
            (0.087 - 0.147 * j, -0.761 + 0.076 * cos(j), 0.019),
            (0.036, 0.081, 0.018),
            choc,
            (0, 0, j * 0.967),
        )


def carrot_scatter():
    carrots = Original(
        218,
        "Sheaf untied",
        "Unwound the hemp bow and turned the lined half bushel on its side. All seven carrots separate at their own pivots, with creased shoulders and leafy tops",
    )
    carrots.drop(
        "Basket", (-0.886, 0.646), (0.942, 0.374, -0.542), "HedgeBasket", kind="roll"
    )
    layout = [
        (-0.697, 0.147, -0.478),
        (-0.331, -0.073, -0.303),
        (-0.026, 0.068, -0.066),
        (0.352, 0.037, 0.142),
        (0.689, -0.067, 0.331),
        (0.991, -0.176, 0.541),
        (-0.067, 0.049, -0.696),
    ]
    for j, (x, y, a) in enumerate(layout):
        carrots.drop(
            "Carrot" + str(j),
            (x, y),
            (-1.489 + (j % 3) * 0.024, 0.083 * sin(j), a),
            pick=range(23 * j, 23 * (j + 1)),
            support=["Carrot1", "Carrot2", "Carrot3"] if j == 6 else [],
            kind="roll",
        )
    with loose("Hemp", (-0.341, -0.978), (0, 0, 0.16), kind="fall"):
        curl(
            [
                (-0.61, 0, 0),
                (-0.71, -0.221, 0.031),
                (-0.18, -0.056, 0),
                (-0.02, 0.041, 0.009),
            ],
            0.021,
            "d9a165",
        )
        curl(
            [
                (-0.026, 0.042, 0.013),
                (0.231, 0.219, 0.045),
                (0.716, -0.233, 0.013),
                (0.517, -0.15, 0),
            ],
            0.019,
            "e9b47d",
        )
        for s in sides:
            curl(
                [
                    (0, 0, 0.007),
                    (-0.227 * s, 0.068, 0.093),
                    (-0.113 * s, 0.149, 0.071),
                    (0, 0.019, 0.016),
                ],
                0.016,
                "e4b573",
                n=6,
            )
        ell((0, 0.026, 0.018), (0.051, 0.053, 0.046), honey)
    crumbs((-0.725, 0.242), 0.659, 0.419, [honey, sand], 15, 0.029, 5)


def candle_out():
    bun = Original(
        219,
        "Icing and candle knocked loose",
        "Buckled the paper flutes around the sponge, uncoiled the pink icing and tipped the striped candle on its side. The flame is out. A bent black wick and a wax drip remain",
    )

    def buckle(v):
        v.y *= 1 + 0.081 * cos(v.x * 14) * soften((v.z - 0.06) / 0.381)
        v.x += 0.097 * v.z
        v.z *= 0.908 - 0.159 * v.x
        return v

    bun.drop(
        "Wrapper",
        (-0.519, 0.139),
        (0.103, 0.421, -0.184),
        pick=[0, 1],
        bend=buckle,
        kind="settle",
    )

    def melt(v):
        v.x += 0.46 * (v.z - 0.658)
        v.y += 0.126 * cos(v.z * 5)
        v.z *= 0.522 + 0.193 * v.y
        return v

    bun.drop(
        "Icing",
        (0.412, -0.078),
        (0.008, -0.016, -0.092),
        pick=range(2, 38),
        bend=melt,
        kind="settle",
        height=0.016,
    )
    pool("Glaze", (0.422, -0.251), 0.737, 0.586, "Jf69eb8", 0.042, -0.184, 7, 8, sugar)
    bun.drop(
        "Candle", (0.073, -0.797), (0.036, 1.625, 0.168), pick=[38, 39, 40], kind="roll"
    )
    crumbs((0, -0.284), 1.121, 0.646, [toast, ginger, vanilla], 17, 0.026, 8)
    for j in range(16):
        a = j * 2.476
        ell(
            (0.486 + 0.727 * cos(a), -0.107 + 0.637 * sin(a), 0.014),
            (0.017, 0.033, 0.017),
            [lemon, white, lilac, teal, red][j % 5],
            (0, 0, j * 0.54),
            n=8,
            m=4,
        )
