"""Freight catalogue, from wedding cakes to oversize rocket stages."""

from props import *
from motors import wheel, winch

GROUPS = []
group = group_into(GROUPS)


def icing_rose(p, r, rot, c):
    with at(p, rot, r):
        for j in range(5):
            with at(rot=(0, 0, T * j / 5)):
                ell((0.381, 0, 0.234), (0.422, 0.525, 0.213), c, (0, -0.652, 0), n=9)
        tube(
            [
                (
                    0.38 * (1 - j / 24) * cos(j * 0.52),
                    0.38 * (1 - j / 24) * sin(j * 0.52),
                    0.442 + j * 0.009,
                )
                for j in range(22)
            ],
            0.119,
            tone(c, 0.93),
            6,
        )
        for s in sides:
            leafbud((s * 0.193, 0, 0.022), 0.986, mint, (0.084, 0, -s * 1.216))


def sugar_person(p, dress=False):
    skin = "f6ba83"
    with at(p):
        c = white if dress else navy
        for s in sides:
            ell((s * 0.03, 0, 0.018), (0.023, 0.047, 0.022), c)
            stick((s * 0.029, 0, 0.026), (s * 0.028, 0, 0.094), 0.018, c)
            capsule((s * 0.04, 0, 0.147), (s * 0.059, -0.025, 0.082), 0.015, c, n=9)
            ell((s * 0.058, -0.028, 0.082), 0.016, skin, n=8)
        cyl(
            (0, 0, 0.102),
            0.091 if dress else 0.056,
            0.135 if dress else 0.108,
            c,
            r2=0.041,
        )
        ell((0, 0, 0.233), (0.092, 0.081, 0.089), skin, n=16)
        ell((0, 0.013, 0.264), (0.098, 0.077, 0.069), wood if dress else choc, n=16)
        for s in sides:
            peeper((s * 0.031, -0.075, 0.229), 0.009)
            ell((s * 0.055, -0.061, 0.204), (0.016, 0.006, 0.009), pink, n=8)
        smile((0, -0.082, 0.211), 0.013)
        if dress:
            ell((0, 0.067, 0.312), 0.051, wood)
            flower((-0.058, -0.045, 0.302), 0.034, white, coral, rot=(1.21, 0, 0))
            ell((0, 0.066, 0.195), (0.107, 0.042, 0.128), white)
        else:
            for s in sides:
                ell((s * 0.026, -0.044, 0.153), (0.03, 0.012, 0.021), red)
                ell((s * 0.066, -0.036, 0.28), (0.03, 0.035, 0.031), choc)
            for z in (0.086, 0.119):
                ell((0, -0.05, z), 0.007, ivory, n=8)


def cake():
    box((0, 0, 0.046), (1.451, 1.474, 0.092), oak, 0.044, k=3)
    cyl((0, 0, 0.111), 0.723, 0.052, cream, n=40)

    def tier(j, r, h, z):
        with part("Tier_" + str(j + 1), (0, 0, z)):
            cyl((0, 0, z + h * 0.5), r, h, white, b=0.036, n=40)
            ring((0, 0, z + 0.066), r * 0.988, 0.038, pink, Z, 40)
            count = 9 - j * 2
            for k in range(count):
                with at((0, 0, z), rot=(0, 0, T * k / count)):
                    tube(
                        [
                            (
                                r * cos(T * t / count / 10),
                                r * sin(T * t / count / 10),
                                h - 0.081 - 0.092 * sin(P * t / 10),
                            )
                            for t in range(11)
                        ],
                        0.016,
                        pink,
                        6,
                    )
                    ell((r, 0, h - 0.08), 0.029, blush, n=8)
            if detail(
                "Scalloped rose piping, pearl strings, molded sugar couple and an offset flower cascade"
            ):
                for x, y in circle(28 - j * 6):
                    ell((x * r, y * r, z + 0.027), 0.025, blush, n=8, m=4)
                for a in (-0.85 + j * 0.48, 2.029 + j * 0.55, -2.381 + j * 0.22):
                    with at(rot=(0, 0, a)):
                        icing_rose(
                            (r - 0.039, 0, z + h + 0.014),
                            0.127,
                            (0, 0.59, 0),
                            pink if j > 0 else rose,
                        )
            if j < 2:
                tier(j + 1, r - 0.152, h - 0.054, z + h)
            elif detail(
                "Scalloped rose piping, pearl strings, molded sugar couple and an offset flower cascade"
            ):
                sugar_person((-0.104, -0.021, z + h))
                sugar_person((0.099, -0.011, z + h), True)

    tier(0, 0.699, 0.522, 0.137)
    socket("Board", O)
    socket("Strap_L", (-0.492, 0, 0.667))
    socket("Strap_R", (0.492, 0, 0.667))
    note(load="upright", fits="0001")


def fruit(p, r, c, stem=True):
    with at(p, scale=r):
        ell(O, (1, 1, 0.918), c, n=12, q=0.908)
        if stem:
            stick((0, 0, 0.779), (0.112, 0, 1.196), 0.062, bark, 0.043, n=6)
            leafbud((0.076, 0, 1.041), 0.806, leaf, (0.19, 0, 1.27))


def berries(p, r):
    with at(p, scale=r):
        ell(O, (0.866, 0.829, 1.039), red, n=12)
        for j in range(5):
            with at(rot=(0, 0, j * T / 5)):
                leafbud((0, 0, 1), 0.651, leaf, (-0.551, 0, 0))
        for x, y in circle(6):
            ell((x * 0.852, y * 0.817, 0.015), (0.039, 0.039, 0.069), cream, n=7, m=4)


@group(
    "edible",
    "wedding_cake emmental_wheel watermelon_crate ice_cream_sundae wobble_jelly popcorn_cart pie_stack giant_pear market_carrots birthday_cupcake bread_basket giant_burger syrup_pancakes noodle_pot chocolate_fountain preserves_case pizza_tower picnic_hamper strawberry_tart cotton_candy",
)
def food(i, name):
    if i == 0:
        return cake()
    if i == 1:
        cyl((0, 0, 0.262), 0.681, 0.501, gold, b=0.049, n=32)
        cyl((0, 0, 0.514), 0.622, 0.015, lemon, n=32)
        if detail("Cheese eyes, trimmed rind and serving wedge"):
            for x, y in circle(8):
                cyl(
                    (0.422 * x, 0.422 * y, 0.524),
                    rng().uniform(0.046, 0.092),
                    0.004,
                    orange,
                    n=12,
                )
            poly(
                [(-0.24, -0.238), (0.391, -0.196), (-0.145, 0.293)], 0.721, 0.383, lemon
            )
            for x in (-0.121, 0.063, 0.218):
                disk(
                    (x, -0.231, 0.723 + rng().uniform(-0.087, 0.087)),
                    0.056,
                    0.046,
                    gold,
                )
            for x, y in circle(10):
                ell((0.68 * x, 0.68 * y, 0.263), 0.044, orange)
    if i == 2:
        case((0, 0, 0.306), (1.39, 1.392, 0.596), oak, False)
        for z, count in ((0.319, 3), (0.658, 2), (0.988, 1)):
            for x in row(count, 0.396):
                for y in row(count, 0.396):
                    with at(
                        (x, y, z),
                        (rng().uniform(-0.705, 0.783), 0, rng().uniform(0, T)),
                    ):
                        ell(O, (0.199, 0.229, 0.194), green)
                        if detail("Longitudinal watermelon ribs and fruit stalks"):
                            for j in range(6):
                                with at(rot=(0, T * j / 6, 0)):
                                    tube(
                                        [
                                            (
                                                0,
                                                0.229 * sin(a * P / 10),
                                                0.193 * cos(a * P / 10),
                                            )
                                            for a in range(-4, 5)
                                        ],
                                        0.011,
                                        leaf,
                                        5,
                                    )
                            stick((0, 0.19, 0), (0, 0.267, 0.011), 0.011, bark, n=5)
    if i == 3:
        lathe(
            O,
            [
                (0.36, 0),
                (0.372, 0.076),
                (0.117, 0.161),
                (0.111, 0.392),
                (0.366, 0.582),
                (0.511, 0.938),
                (0.506, 0.969),
            ],
            aqua,
            24,
        )
        for j, c in enumerate((blush, mint, cream)):
            ell((0.249 * cos(T * j / 3), 0.249 * sin(T * j / 3), 0.984), 0.304, c, n=16)
        ell((0, 0, 1.294), 0.268, white, n=16)
        if detail("Cherry, wafer sticks, cream spiral and fluted dish rim"):
            fruit((0, 0, 1.586), 0.127, red)
            ring((0, 0, 0.93), 0.512, 0.053, ice)
            for s in sides:
                stick((s * 0.174, 0.169, 1.089), (s * 0.39, 0.281, 1.788), 0.047, honey)
            tube(
                [
                    (
                        0.229 * (1 - j / 34) * cos(j * 0.524),
                        0.229 * (1 - j / 34) * sin(j * 0.524),
                        1.36 + j * 0.007,
                    )
                    for j in range(33)
                ],
                0.057,
                ivory,
            )
    if i == 4:
        cyl((0, 0, 0.053), 0.738, 0.098, ice, n=28)
        with part("Pudding", (0, 0, 0.105)):
            cyl((0, 0, 0.423), 0.631, 0.662, rose, b=0.101, r2=0.457, n=28)
            for x, y in circle(12):
                ell((x * 0.454, y * 0.454, 0.394), (0.161, 0.161, 0.342), pink, n=12)
            if detail("Dripping glaze, piped cream and raspberry crown"):
                cyl((0, 0, 0.729), 0.463, 0.106, red, b=0.052, n=24)
                for x, y in circle(10):
                    ell((x * 0.401, y * 0.401, 0.69), (0.113, 0.114, 0.145), red)
                for x, y in circle(7):
                    ell((0.161 * x, 0.161 * y, 0.806), 0.113, white)
                berries((0, 0, 0.958), 0.118)
    if i == 5:
        box((0, 0, 0.511), (0.938, 0.754, 0.628), red, 0.061, k=2)
        box((0, 0, 1.189), (0.865, 0.662, 0.747), glass)
        for s in sides:
            with at((s * 0.53, 0, 0.253), scale=(s, 1, 1)):
                wheel(0.252, 0.108, cream, detail=0)
            for t in sides:
                cyl((s * 0.421, t * 0.331, 1.199), 0.038, 0.825, red)
        box((0, 0, 1.636), (1.148, 0.936, 0.207), ivory)
        if detail("Striped canopy, popcorn kernels, crank and ticket medallion"):
            for x in row(6, 0.189):
                box((x, 0, 1.639), (0.096, 0.954, 0.218), red)
            for j in range(60):
                x, y = rng().uniform(-0.359, 0.359), rng().uniform(-0.261, 0.261)
                ell(
                    (x, y, 0.852 + rng().random() * 0.264),
                    rng().uniform(0.049, 0.097),
                    rng().choice([cream, white, lemon]),
                    n=8,
                    m=4,
                )
            disk((0, -0.383, 0.526), 0.193, 0.059, cream)
            star((0, -0.424, 0.526), 0.152, gold)
            tube(
                [
                    (0.435, 0, 0.692),
                    (0.657, 0, 0.694),
                    (0.655, 0, 0.857),
                    (0.792, 0, 0.857),
                ],
                0.027,
                iron,
            )
    if i == 6:
        for j in range(4):
            with at((0.066 * sin(j * 2), 0.042 * cos(j * 2), j * 0.224)):
                cyl((0, 0, 0.091), 0.421, 0.179, clay, r2=0.487)
                cyl((0, 0, 0.179), 0.467, 0.061, cherry)
                if detail("Interlaced pastry strips and baked crust borders"):
                    ring((0, 0, 0.193), 0.462, 0.042, honey)
                    for k in sides:
                        for x in row(5, 0.144):
                            box(
                                (
                                    x if k == 1 else 0,
                                    0 if k == 1 else x,
                                    0.215 + k * 0.008,
                                ),
                                (
                                    0.069 if k == 1 else sqrt(0.84 - 4 * x * x),
                                    0.069 if k < 0 else sqrt(0.84 - 4 * x * x),
                                    0.032,
                                ),
                                oak if k < 0 else honey,
                            )
    if i == 7:
        lathe(
            O,
            [
                (0.283, 0),
                (0.521, 0.114),
                (0.627, 0.421),
                (0.611, 0.695),
                (0.392, 1.077),
                (0.266, 1.474),
                (0.166, 1.556),
            ],
            lime,
            28,
        )
        if detail("Bent stem, broad leaf and blush speckles"):
            curl([(0, 0, 1.518), (0.031, 0, 1.729), (0.249, 0, 1.922)], 0.059, wood)
            leafbud((0.114, 0, 1.812), 0.631, leaf, (-0.345, 0, 1.262))
            for j in range(16):
                a = rng().uniform(0, T)
                ell(
                    (
                        0.625 * sin(a),
                        0.625 * cos(a),
                        0.436 + rng().uniform(-0.018, 0.071),
                    ),
                    rng().uniform(0.009, 0.023),
                    gold,
                    n=7,
                )
    if i == 8:
        for j in range(6):
            with at(
                (0.25 * sin(j * T / 6), 0.25 * cos(j * T / 6), 0.052),
                (0, (-1) ** j * 0.121, j * T / 6),
            ):
                cyl((0, 0, 0.487), 0.032, 0.982, orange, r2=0.153, n=12)
                if detail("Carved carrot notches and leafy fronds"):
                    for z in (0.332, 0.565, 0.782):
                        ring((0, 0, z), 0.033 + 0.123 * z, 0.009, clay, n=12, k=5)
                    for a in (0, 2, 4):
                        leafbud((0, 0, 0.901), 0.617, leaf, (1.027, 0, a))
        ring((0, 0, 0.717), 0.402, 0.048, sand)
    if i == 9:
        cyl((0, 0, 0.279), 0.385, 0.561, coral, r2=0.562, n=24)
        ell((0, 0, 0.604), (0.566, 0.566, 0.282), honey, n=20)
        for j in range(4):
            ell(
                (0, 0, 0.737 + 0.125 * j),
                (0.467 - 0.081 * j, 0.467 - 0.081 * j, 0.183),
                blush,
                n=16,
            )
        if detail("Pleated cupcake wrapper, candle and sugar sprinkles"):
            for x, y in circle(20):
                stick(
                    (0.38 * x, 0.38 * y, 0.037),
                    (0.554 * x, 0.554 * y, 0.564),
                    0.022,
                    pink,
                )
            cyl((0, 0, 1.391), 0.056, 0.442, teal)
            ell((0, 0, 1.683), (0.061, 0.061, 0.137), gold)
            for j, (x, y) in enumerate(circle(12)):
                ell(
                    (x * 0.423, y * 0.423, 0.826),
                    (0.013, 0.024, 0.032),
                    [red, blue, gold][j % 3],
                    n=8,
                )
    if i == 10:
        basket(O, 0.574, 0.523)
        for j, x in enumerate(row(4, 0.254)):
            with at((x, -0.072, 0.686), (0.381 - 0.161 * j, x * 0.713, 0.09 * j)):
                ell(O, (0.153, 0.159, 0.639), oak, n=16)
                if detail("Diagonal flour scores and woven edging"):
                    for z in row(4, 0.198):
                        ell(
                            (0, -0.139, z + 0.134),
                            (0.105, 0.016, 0.042),
                            cream,
                            (0, -0.336, 0),
                        )
        if detail("Diagonal flour scores and woven edging"):
            ring((0, 0, 0.533), 0.579, 0.029, red)
    if i == 11:
        for z, r, h, c in (
            (0.126, 0.662, 0.216, honey),
            (0.278, 0.718, 0.079, leaf),
            (0.382, 0.695, 0.181, bark),
            (0.524, 0.694, 0.087, red),
            (0.64, 0.652, 0.111, bark),
        ):
            cyl((0, 0, z), r, h, c, b=h * 0.394, n=32)
        box((0, 0, 0.476), (1.179, 1.167, 0.047), gold, 0.02, (0, 0, 0.257))
        ell((0, 0, 0.76), (0.689, 0.689, 0.341), honey, n=24)
        if detail("Ruffled lettuce fringe, sesame seed scatter and sandwich flag"):
            for x, y in circle(15):
                ell((x * 0.617, y * 0.617, 0.273), (0.128, 0.124, 0.063), lime)
            for j in range(33):
                a = rng().uniform(0, T)
                v = rng().uniform(0.159, 1.073)
                ell(
                    (
                        0.684 * sin(v) * cos(a),
                        0.684 * sin(v) * sin(a),
                        0.76 + 0.344 * cos(v),
                    ),
                    (0.019, 0.04, 0.016),
                    ivory,
                    (0, v, a),
                    n=8,
                    m=4,
                )
            cyl((0, 0, 1.237), 0.014, 0.52, oak)
            poly([(0, 1.286), (0.359, 1.379), (0, 1.496)], 0, 0.023, red, F)
    if i == 12:
        cyl((0, 0, 0.044), 0.651, 0.079, white, n=24)
        for j in range(8):
            cyl(
                (0.049 * sin(j * 1.48), 0.047 * cos(j), 0.12 + 0.088 * j),
                0.488,
                0.093,
                honey if j % 2 else oak,
                b=0.042,
                n=24,
            )
        if detail("Melting butter pads and amber syrup trails"):
            for s in sides:
                box(
                    (s * 0.114, 0, 0.844),
                    (0.197, 0.227, 0.079),
                    lemon,
                    0.033,
                    (0, 0, 0.264),
                )
            cyl((0, 0, 0.788), 0.442, 0.04, wood, n=24)
            for x, y in circle(7):
                ell((0.436 * x, 0.436 * y, 0.703), (0.079, 0.079, 0.193), wood)
    if i == 13:
        cyl((0, 0, 0.417), 0.473, 0.821, red, r2=0.623, n=24)
        cyl((0, 0, 0.825), 0.583, 0.041, orange)
        ring((0, 0, 0.832), 0.613, 0.043, ivory)
        if detail("Chopsticks, noodle curls, broth garnish and bowl crest"):
            for s in sides:
                stick(
                    (s * 0.113, 0.084, 0.726),
                    (s * 0.104 + 0.403, 0.194, 1.727),
                    0.023,
                    oak,
                    0.031,
                )
            for j in range(10):
                ring(
                    (0.211 * cos(j), 0.177 * sin(j), 0.857 + j * 0.012),
                    0.261,
                    0.022,
                    lemon,
                )
            ell((-0.271, -0.141, 0.997), (0.162, 0.211, 0.053), white)
            ell((-0.269, -0.126, 1.039), (0.088, 0.093, 0.044), gold)
            star((0, -0.564, 0.409), 0.212, ivory)
    if i == 14:
        cyl((0, 0, 0.162), 0.491, 0.318, red)
        cyl((0, 0, 0.889), 0.117, 1.464, choc)
        for j in range(4):
            cyl((0, 0, 0.377 + j * 0.377), 0.596 - j * 0.119, 0.109, choc, b=0.05, n=24)
        if detail("Cascading chocolate curtains, bright basin lip and control dial"):
            for j in range(3):
                for x, y in circle(8 - j):
                    r = 0.467 - j * 0.119
                    ell((x * r, y * r, 0.548 + j * 0.377), (0.063, 0.063, 0.222), choc)
            ring((0, 0, 0.371), 0.587, 0.038, brass)
            gauge((0, -0.481, 0.174), 0.108)
    if i == 15:
        case((0, 0, 0.176), (1.342, 0.973, 0.348), wood, False)
        for j, x in enumerate(row(3, 0.399)):
            for y in row(2, 0.409):
                jar(
                    (x, y, 0.046),
                    0.178,
                    0.582,
                    [cherry, orange, purple][j],
                    ivory,
                    False,
                )
                if detail("Gingham lids, jam seals and fruit tags"):
                    for k in row(3, 0.083):
                        box((x + k, y, 0.639), (0.039, 0.229, 0.022), red)
                    disk((x, y - 0.179, 0.395), 0.076, 0.018, cream)
    if i == 16:
        for j in range(11):
            with at(
                (0.056 * sin(j), 0.057 * cos(2 * j), j * 0.113),
                (0, 0, 0.109 * sin(j * 3)),
            ):
                box((0, 0, 0.052), (0.952, 0.952, 0.102), cream)
                if detail("Folded pizza box tabs, stacked stripes and top pizza"):
                    box((0, 0, 0.087), (0.971, 0.969, 0.032), red if j % 2 else green)
                    box((0, -0.48, 0.069), (0.113, 0.023, 0.054), ivory)
                    if j == 10:
                        cyl((0, 0, 0.123), 0.429, 0.047, honey, n=24)
                        cyl((0, 0, 0.151), 0.381, 0.025, gold, n=24)
                        for x, y in circle(7):
                            cyl((x * 0.256, y * 0.256, 0.172), 0.072, 0.019, red)
    if i == 17:
        with at(scale=(1.208, 0.85, 1)):
            basket(O, 0.567, 0.544, wood)
        box((0, 0, 0.527), (1.136, 0.699, 0.076), honey, 0.031)
        if detail("Checked picnic napkin, bottle and hand buckle"):
            for j, x in enumerate(row(5, 0.092)):
                for k, y in enumerate(row(4, 0.083)):
                    box(
                        (x - 0.203, y - 0.116, 0.574),
                        (0.093, 0.084, 0.019),
                        red if (k + j) % 2 else ivory,
                        0,
                    )
            bottle((0.252, 0, 0.553), 0.099, 0.464, green)
            box((0, -0.507, 0.385), (0.167, 0.059, 0.224), brass)
    if i == 18:
        cyl((0, 0, 0.143), 0.616, 0.266, oak, r2=0.679, n=28)
        cyl((0, 0, 0.279), 0.649, 0.045, ivory, n=32)
        for x, y in circle(11):
            berries((0.471 * x, 0.471 * y, 0.387), 0.134)
        if detail("Piped tart edge and soft cream center"):
            for x, y in circle(24):
                ell(
                    (0.645 * x, 0.645 * y, 0.25), (0.071, 0.067, 0.065), cream, n=8, m=4
                )
            for x, y in circle(6):
                ell((0.169 * x, 0.169 * y, 0.378), 0.143, white)
            berries((0, 0, 0.527), 0.152)
    if i == 19:
        cyl((0, 0, 0.169), 0.362, 0.327, sky, r2=0.409)
        for j in range(3):
            with at((0.138 * (j - 1), 0, 0.216), (0, (j - 1) * 0.403, 0)):
                cyl((0, 0, 0.577), 0.029, 1.117, ivory)
                ell((0, 0, 1.126), (0.336, 0.318, 0.521), [pink, ice, lilac][j])
                if detail("Spun sugar tufts and cone stripes"):
                    for x, y in circle(6):
                        ell(
                            (x * 0.213, y * 0.213, 1.173),
                            (0.169, 0.184, 0.336),
                            [pink, ice, lilac][j],
                        )
                    for z in row(4, 0.084):
                        ring((0, 0, 0.416 + z), 0.031, 0.009, rose, n=10, k=5)


def keyboard(p, w, count=26):
    with at(p):
        box(O, (w, 0.341, 0.076), choc)
        for j, x in enumerate(row(count, w * 0.952 / count)):
            box((x, -0.141, 0.063), (w * 0.919 / count, 0.216, 0.043), white, 0.005)
            if j % 7 in (0, 1, 3, 4, 5) and j != count - 1:
                box(
                    (x + w * 0.467 / count, -0.079, 0.093),
                    (w * 0.514 / count, 0.117, 0.048),
                    ink,
                    0.006,
                )


@group(
    "furniture",
    "grand_piano oak_wardrobe velvet_sofa rocking_chair drawers_longcase grandfather_clock bunk_bed reading_chair billiards_table oak_bookcase cafe_table mattress_stack vanity_mirror coat_tree upright_piano rolltop_desk",
)
def furniture(i, name):
    c = [
        choc,
        bark,
        teal,
        oak,
        sky,
        wood,
        red,
        coral,
        green,
        oak,
        teal,
        ice,
        blush,
        bark,
        umber,
        wood,
    ][i]
    if i in (0, 14):
        if i == 0:
            pts = [
                (-0.803, -0.874),
                (0.801, -0.874),
                (0.801, -0.181),
                (0.733, 0.117),
                (0.61, 0.321),
                (0.081, 0.536),
                (-0.054, 0.994),
                (-0.203, 1.162),
                (-0.461, 1.194),
                (-0.638, 1.145),
                (-0.811, 0.937),
            ]
            poly(pts, 0.816, 0.313, c)
            for x, y in ((-0.69, -0.633), (0.691, -0.633), (-0.397, 0.991)):
                stick((x, y, 0.034), (x, y, 0.808), 0.059, c, 0.106)
            with part("Lid", (-0.802, 0, 0.979)), at(
                (-0.797, 0, 0.974), (0, -0.451, 0)
            ):
                with at((0.796, 0, 0)):
                    poly(pts, 0.051, 0.083, ink)
            stick((0.683, -0.482, 0.913), (0.538, -0.482, 1.668), 0.021, brass)
            keyboard((0, -0.908, 0.759), 1.567)
        else:
            box((0, 0.138, 0.633), (1.472, 0.428, 1.221), c, 0.047)
            box((0, 0.137, 1.258), (1.548, 0.503, 0.089), bark)
            keyboard((0, -0.222, 0.724), 1.422)
            for s in sides:
                box((s * 0.669, -0.196, 0.394), (0.139, 0.343, 0.732), wood)
        if detail("Playable-width raised keys, gold pedals, castors and music stand"):
            for x in row(3, 0.094):
                box(
                    (x, -0.432 if i == 0 else -0.17, 0.099),
                    (0.048, 0.269, 0.047),
                    brass,
                )
            if i == 0:
                for x, y in ((-0.69, -0.633), (0.691, -0.633), (-0.397, 0.991)):
                    ell((x, y, 0.036), 0.061, brass)
                box((0, -0.38, 0.378), (0.134, 0.104, 0.629), ink)
                for x in row(17, 0.071):
                    stick(
                        (x, -0.607, 0.985),
                        (x, 0.413 - x * 0.441, 0.985),
                        0.009,
                        brass,
                        n=6,
                    )
            box(
                (0, -0.571 if i == 0 else -0.141, 1.116),
                (0.729, 0.05, 0.321),
                wood,
                0.014,
                (-0.219, 0, 0),
            )
            box(
                (0, -0.631 if i == 0 else -0.179, 1.116),
                (0.541, 0.021, 0.271),
                ivory,
                0.007,
                (-0.219, 0, 0),
            )
    if i in (1, 4, 9, 15):
        w, d, h = [
            (1.39, 0.742, 1.997),
            (1.672, 0.751, 0.837),
            (1.397, 0.523, 1.776),
            (1.483, 0.777, 1.199),
        ][[1, 4, 9, 15].index(i)]
        m = w / 2
        n = d / 2
        for s in sides:
            box((s * (m - 0.054), 0, h / 2), (0.101, d, h), c)
        for z in (0.096, h):
            box((0, 0, z), (w + 0.066, d + 0.042, 0.107), c, 0.027)
        box((0, n - 0.034, h / 2), (w, 0.069, h * 0.936), tone(c, 0.767))
        if i == 1:
            for s in sides:
                with part(
                    "Door_" + ("L" if s < 0 else "R"), (s * (m - 0.064), -n, 0.975)
                ):
                    box((s * 0.309, -n, 1.046), (0.609, 0.103, 1.772), wood, 0.024)
                    if detail("Raised door panels, knob pair and keyhole escutcheon"):
                        box((s * 0.313, -n - 0.058, 1.085), (0.476, 0.057, 1.491), bark)
                        ell((s * 0.089, -n - 0.113, 1.044), 0.046, brass)
                        if s > 0:
                            keyhole((s * 0.089, -n - 0.111, 0.949), 0.071)
        if i == 4:
            for s in sides:
                for j in range(3):
                    z = 0.26 + j * 0.213
                    with part(
                        "Drawer_" + str(j) + ("A" if s < 0 else "B"), (s * 0.39, 0, z)
                    ):
                        box((s * 0.39, 0, z), (0.767, d + 0.06, 0.196), sky)
                        if detail("Drawer fronts, turned feet and shell pulls"):
                            box((s * 0.39, -n - 0.046, z), (0.701, 0.046, 0.137), ice)
                            ell((s * 0.39, -n - 0.089, z), (0.076, 0.046, 0.041), brass)
                            if j < 2:
                                cyl(
                                    (s * 0.69, (-1) ** j * 0.282, 0.044),
                                    0.073,
                                    0.096,
                                    bark,
                                )
        if i == 9:
            for j in range(4):
                z = 0.147 + j * 0.403
                box((0, 0, z), (w, d, 0.064), wood)
                if detail("Individually bound volumes with gilded spines"):
                    for x in row(9 if j != 2 else 6, 0.137):
                        ht = rng().uniform(0.235, 0.358)
                        box(
                            (x, 0, z + 0.024 + ht / 2),
                            (0.123, 0.426, ht),
                            rng().choice([rose, teal, navy, bark, green, red]),
                        )
                        box((x, -0.214, z + 0.119), (0.124, 0.012, 0.024), gold)
        if i == 15:
            box((0, -0.252, 0.727), (1.452, 0.823, 0.091), oak)
            for j in range(11):
                a = j * P / 20
                box(
                    (0, -0.355 * sin(a), 0.842 + 0.368 * cos(a)),
                    (1.34, 0.079, 0.053),
                    oak,
                    0.016,
                    (a, 0, 0),
                )
            if detail("Tambour handle, filing drawers and inset leather writing pad"):
                box((0, -0.506, 0.772), (0.624, 0.298, 0.02), pine)
                box((0, -0.405, 0.873), (0.271, 0.062, 0.046), brass)
                for s in sides:
                    for z in row(3, 0.168):
                        box((s * 0.499, -0.071, 0.399 + z), (0.349, 0.679, 0.156), wood)
                        ell(
                            (s * 0.499, -0.429, 0.399 + z), (0.084, 0.036, 0.028), brass
                        )
    if i in (2, 7):
        w = 2.117 if i == 2 else 1.114
        tapered_legs(w - 0.279, 0.683, 0.322, 0.077, bark, 0.048)
        box((0, 0, 0.309), (w, 0.946, 0.236), tone(c, 0.817), 0.103, k=2)
        count = 3 if i == 2 else 1
        for x in row(count, (w - 0.331) / count):
            box(
                (x, 0.327, 0.723),
                ((w - 0.339) / count, 0.347, 0.911),
                c,
                0.151,
                (-0.132, 0, 0),
                k=3,
            )
            box(
                (x, -0.107, 0.484),
                ((w - 0.339) / count, 0.777, 0.217),
                tone(c, 1.078),
                0.098,
                k=2,
            )
        for s in sides:
            box(
                (s * (w * 0.5 - 0.108), -0.051, 0.566),
                (0.277, 0.948, 0.637),
                c,
                0.128,
                k=3,
            )
            if detail("Upholstered arm rolls, scatter cushions and tuft buttons"):
                cyl(
                    (s * (w * 0.5 - 0.104), -0.083, 0.827),
                    0.156,
                    0.939,
                    tone(c, 0.941),
                    Y,
                    b=0.09,
                )
                if i == 2:
                    box(
                        (s * 0.62, 0.018, 0.808),
                        (0.403, 0.206, 0.432),
                        gold if s > 0 else blush,
                        0.093,
                        (-0.426, 0.194 * s, 0.223 * s),
                        k=3,
                    )
        if detail("Upholstered arm rolls, scatter cushions and tuft buttons"):
            for x in row(count, (w - 0.331) / count):
                for s in sides:
                    disk((x + s * 0.129, 0.169, 0.931), 0.027, 0.023, tone(c, 0.736))
    if i == 3:
        planks((0, 0, 0.49), (0.683, 0.653, 0.086), oak)
        for s in sides:
            curl(
                [
                    (s * 0.287, -0.531, 0.187),
                    (s * 0.287, 0, -0.129),
                    (s * 0.287, 0.626, 0.192),
                ],
                0.047,
                wood,
            )
            for t in sides:
                stick(
                    (s * 0.287, t * 0.226, 0.051),
                    (s * 0.29, t * 0.232, 0.753),
                    0.033,
                    bark,
                )
            box((s * 0.293, 0, 0.774), (0.083, 0.617, 0.071), wood)
        box((0, 0.401, 1.186), (0.746, 0.092, 0.184), wood)
        if detail("Bent wood spindles, head rail and checked cushion"):
            for x in row(7, 0.097):
                stick((x, 0.279, 0.526), (x, 0.404, 1.193), 0.021, oak)
            box((0, -0.029, 0.571), (0.541, 0.581, 0.135), red, 0.064, k=2)
            for x in row(4, 0.129):
                box((x, -0.029, 0.636), (0.058, 0.509, 0.021), blush)
    if i == 5:
        box((0, 0, 0.991), (0.574, 0.404, 1.936), wood, 0.037)
        for z in (0.144, 1.336, 1.972):
            box((0, 0, z), (0.698, 0.522, 0.164), bark)
        box((0, -0.204, 0.779), (0.429, 0.035, 1.041), choc)
        clockface((0, -0.241, 1.658), 0.231)
        with part("Pendulum", (0, -0.247, 1.292)):
            cyl((0, -0.239, 0.932), 0.022, 0.73, brass)
            disk((0, -0.25, 0.53), 0.156, 0.069, brass)
        if detail("Crown arch, brass finials and pendulum rails"):
            arc((0, 0, 2.013), 0.241, 0.067, wood)
            for s in sides:
                ell((s * 0.269, 0, 2.108), 0.076, brass)
                cyl((s * 0.236, -0.233, 0.763), 0.033, 1.145, bark)
    if i == 6:
        for x in sides:
            for y in sides:
                cyl((x * 0.976, y * 0.443, 1.011), 0.061, 2.021, wood)
        for z in (0.327, 1.457):
            box((0, 0, z), (2.13, 0.918, 0.133), red)
            box((0, 0, z + 0.146), (1.948, 0.854, 0.176), ice, 0.083, k=2)
        if detail("Ladder rungs, upper guard, duvets and pillows"):
            for z in (0.619, 1.753):
                box((-0.697, 0, z), (0.398, 0.723, 0.164), white, 0.077, k=2)
                box((0.241, 0, z - 0.021), (1.258, 0.864, 0.144), sky, 0.065, k=2)
            for s in sides:
                stick(
                    (0.571 + s * 0.201, -0.524, 0.086),
                    (0.571 + s * 0.201, -0.524, 1.895),
                    0.041,
                    oak,
                )
            for z in row(6, 0.271):
                stick(
                    (0.357, -0.519, 0.936 + z), (0.779, -0.519, 0.936 + z), 0.041, wood
                )
            box((-0.291, -0.447, 1.918), (1.353, 0.065, 0.133), red)
    if i == 8:
        tapered_legs(2.051, 0.907, 0.775, 0.101, bark, 0.063)
        box((0, 0, 0.755), (2.517, 1.358, 0.254), wood, 0.064)
        box((0, 0, 0.888), (2.311, 1.189, 0.041), green)
        for s in sides:
            box((s * 1.19, 0, 0.929), (0.152, 1.319, 0.117), bark)
            box((0, s * 0.622, 0.929), (2.473, 0.127, 0.117), bark)
        if detail("Inset pockets, triangular rack and colored billiard balls"):
            for s in sides:
                for j in row(3, 1.141):
                    cyl((j, s * 0.579, 0.981), 0.087, 0.034, ink)
            for j in range(5):
                for y in row(j + 1, 0.085):
                    ell(
                        (0.269 + 0.076 * j, y, 0.951),
                        0.042,
                        rng().choice([red, sky, gold, white, lilac, ink]),
                    )
            ell((-0.681, 0.138, 0.951), 0.042, white)
            tube(
                [(0.169, 0, 0.961), (0.661, 0.32, 0.961), (0.661, -0.32, 0.961)],
                0.016,
                oak,
                loop=True,
            )
    if i == 10:
        cyl((0, 0, 0.058), 0.393, 0.105, gun)
        cyl((0, 0, 0.472), 0.063, 0.804, teal)
        cyl((0, 0, 0.909), 0.581, 0.091, ivory, n=28)
        if detail("Inlaid concentric tiles, rim and espresso cups"):
            for x, y in circle(14):
                cyl((x * 0.453, y * 0.453, 0.963), 0.085, 0.021, teal, n=6)
            ring((0, 0, 0.931), 0.574, 0.021, brass)
            for s in sides:
                pitcher((s * 0.183, 0, 0.964), 0.069, 0.108, red)
    if i == 11:
        for j in range(5):
            with at(
                (0.066 * cos(j), 0.032 * sin(j), 0.136 + j * 0.269),
                (0, 0, 0.174 * sin(2 * j)),
            ):
                box(
                    O,
                    (1.447, 1.891, 0.264),
                    [sky, ivory, white, pink, ice][j],
                    0.113,
                    k=2,
                )
                if detail("Piped edge seams and recessed tuft stitching"):
                    for s in sides:
                        box((s * 0.723, 0, 0), (0.024, 1.727, 0.04), ivory)
                        box((0, s * 0.941, 0), (1.281, 0.032, 0.04), ivory)
                    for x in row(3, 0.507):
                        for y in row(4, 0.46):
                            cyl((x, y, 0.13), 0.038, 0.016, cream)
    if i == 12:
        legs_table(O, 1.207, 0.579, 0.766, white, blush)
        ell((0, 0.121, 1.274), (0.504, 0.067, 0.554), rose, n=24)
        ell((0, 0.078, 1.282), (0.438, 0.046, 0.477), steel, n=24)
        if detail("Pearl lamps, mirror pivot, perfume and jewelry tray"):
            for x, y in circle(12):
                ell((x * 0.454, 0.043, 1.282 + y * 0.505), 0.045, lamp)
            for s in sides:
                box((s * 0.48, 0.122, 1.014), (0.064, 0.087, 0.557), white)
            bottle((0.316, -0.101, 0.776), 0.063, 0.224, rose)
            cyl((-0.257, -0.135, 0.781), 0.117, 0.024, brass)
    if i == 13:
        cyl((0, 0, 0.963), 0.043, 1.864, bark)
        for x, y in circle(4):
            stick((0, 0, 0.344), (x * 0.439, y * 0.439, 0.036), 0.032, wood)
        for x, y in circle(6):
            curl(
                [
                    (0, 0, 1.393),
                    (x * 0.278, y * 0.278, 1.644),
                    (x * 0.25, y * 0.25, 1.836),
                ],
                0.028,
                oak,
            )
        if detail("Rounded coat hooks, fedora and two hanging scarves"):
            for x, y in circle(6):
                ell((x * 0.251, y * 0.251, 1.836), 0.043, honey)
            with at((0, 0, 1.909), (0.161, 0.156, 0)):
                cyl(O, 0.221, 0.037, navy)
                cyl((0, 0, 0.091), 0.146, 0.164, navy, b=0.043)
            for s in sides:
                box(
                    (s * 0.227, -0.061, 1.302),
                    (0.104, 0.09, 1.017),
                    red if s < 0 else teal,
                    0.041,
                    (0.133, s * 0.076, 0),
                )


def vase(p, h, c, style=0):
    with at(p, scale=h):
        shape = [
            [
                (0.17, 0),
                (0.19, 0.035),
                (0.18, 0.12),
                (0.304, 0.318),
                (0.316, 0.534),
                (0.284, 0.66),
                (0.136, 0.772),
                (0.123, 0.893),
                (0.162, 0.961),
                (0.169, 1),
            ],
            [
                (0.211, 0),
                (0.219, 0.082),
                (0.181, 0.114),
                (0.202, 0.223),
                (0.389, 0.436),
                (0.416, 0.614),
                (0.277, 0.816),
                (0.274, 0.894),
                (0.361, 0.975),
                (0.344, 1),
            ],
            [
                (0.181, 0),
                (0.213, 0.066),
                (0.171, 0.239),
                (0.208, 0.51),
                (0.104, 0.772),
                (0.094, 0.967),
                (0.116, 1),
            ],
        ][style]
        lathe(
            O,
            shape + [(shape[-1][0] - 0.022, 1), (0.098, 0.914), (0.087, 0.762)],
            c,
            24,
        )
        ring((0, 0, 0.998), shape[-1][0], 0.016, gilt)
        if style == 1:
            for s in sides:
                arc(
                    (s * 0.326, 0, 0.742),
                    0.148,
                    0.034,
                    c,
                    0 if s == 1 else P / 2,
                    P * 1.13 if s == 1 else 1.66 * P,
                )


def carton(p, d, c=oak):
    w, l, h = d
    with at(p):
        box((0, 0, h * 0.5), d, c, 0.022)
        box((0, 0, h * 0.5), (0.167, l + 0.016, h + 0.017), sand, 0.006)
        box((w * 0.266, -l * 0.5, h * 0.604), (0.256 * w, 0.022, 0.272 * h), ivory)
        for z in row(3, h * 0.051):
            box(
                (w * 0.262, -l * 0.5 - 0.014, h * 0.614 + z),
                (0.16 * w, 0.007, 0.016 * h),
                bark,
                0,
            )


@group(
    "fragile",
    "crystal_chandelier cut_glass_vase porcelain_stack gilded_mirror stained_glass lamp_shade tea_service gallery_bust crystal_ball ceramic_amphora lightbulb_box glass_sheets snow_globe stoneware_set neon_arrow",
)
def delicate(i, name):
    if i == 0:
        lathe(
            O,
            [
                (0.047, 0.099),
                (0.19, 0.144),
                (0.226, 0.256),
                (0.086, 0.349),
                (0.051, 0.74),
                (0.142, 0.862),
                (0.026, 0.961),
            ],
            brass,
        )
        for x, y in circle(8):
            curl(
                [
                    (0, 0, 0.259),
                    (x * 0.321, y * 0.321, 0.104),
                    (x * 0.713, y * 0.713, 0.132),
                    (x * 0.713, y * 0.713, 0.576),
                ],
                0.032,
                brass,
            )
            cyl((x * 0.713, y * 0.713, 0.676), 0.052, 0.271, ivory)
            if detail("Candle cups, glass drops, flame tips and looped finial"):
                cyl((x * 0.713, y * 0.713, 0.557), 0.11, 0.062, gilt)
                ell((x * 0.713, y * 0.713, 0.886), (0.041, 0.041, 0.09), lamp)
                cyl((x * 0.618, y * 0.618, 0.179), 0.008, 0.207, ice, n=6, r2=0.061)
        ring((0, 0, 1.031), 0.097, 0.022, brass, Y)
        socket("Hang", (0, 0, 1.1))
    if i in (1, 9):
        vase(O, 1.179, ice if i == 1 else clay, 0 if i == 1 else 1)
        if detail(
            "Raised diamond facets and blue neck binding"
            if i == 1
            else "Potter rings, loop handles and painted frieze"
        ):
            if i == 1:
                for j in range(12):
                    with at(rot=(0, 0, T * j / 12)):
                        poly(
                            [(-0.078, 0.492), (0, 0.304), (0.078, 0.492), (0, 0.707)],
                            0.367,
                            0.038,
                            aqua,
                            F,
                        )
                ring((0, 0, 1.053), 0.152, 0.028, teal)
            else:
                for z in (0.581, 0.766):
                    ring((0, 0, z), 0.477, 0.024, umber)
                for j in range(16):
                    with at(rot=(0, 0, T * j / 16)):
                        poly(
                            [(-0.082, 0.736), (0, 0.606), (0.082, 0.736)],
                            0.488,
                            0.022,
                            ivory,
                            F,
                        )
    if i == 2:
        for j in range(13):
            with at((0.035 * sin(j * 1.44), 0.061 * cos(j), 0.062 * j)):
                lathe(
                    O,
                    [
                        (0.226, 0),
                        (0.261, 0.018),
                        (0.377, 0.083),
                        (0.393, 0.106),
                        (0.374, 0.117),
                        (0.24, 0.049),
                    ],
                    white,
                )
                if detail("Individual blue rims, reverse foot rings and top flower"):
                    ring((0, 0, 0.103), 0.386, 0.009, blue)
                    ring((0, 0, 0.017), 0.238, 0.013, ivory)
                    if j == 12:
                        flower((0, 0, 0.051), 0.13, sky, orange)
    if i == 3:
        ell((0, 0, 1.107), (0.599, 0.101, 1.018), gilt, n=26)
        ell((0, -0.04, 1.107), (0.524, 0.079, 0.937), chrome, n=26)
        for s in sides:
            box((s * 0.558, 0, 0.822), (0.085, 0.139, 1.57), wood)
        if detail("Carved crest, feet, scrollwork and side pivots"):
            for s in sides:
                box((s * 0.554, 0, 0.054), (0.223, 0.689, 0.104), brass)
                disk((s * 0.544, 0, 1.174), 0.094, 0.231, brass, X)
                arc((s * 0.171, 0, 2.094), 0.131, 0.032, brass)
            star((0, 0, 2.103), 0.163, brass, 0.069)
    if i == 4:
        for s in sides:
            box((s * 0.612, 0, 0.791), (0.11, 0.196, 1.601), slate)
        box((0, 0, 0.08), (1.29, 0.189, 0.143), slate)
        box((0, 0, 0.837), (1.151, 0.091, 1.462), aqua)
        disk((0, 0, 1.527), 0.614, 0.143, indigo)
        arc((0, 0, 1.521), 0.613, 0.066, slate)
        if detail("Lead lattice, jewel rosette and sunrise panes"):
            for x in row(5, 0.214):
                box((x, -0.062, 0.691), (0.025, 0.032, 1.193), ink)
            for z in row(4, 0.231):
                box((0, -0.069, z + 0.577), (1.164, 0.031, 0.024), ink)
            for j in range(9):
                with at((0, -0.091, 1.492), (0, T * j / 9, 0)):
                    ell((0, 0, 0.323), (0.091, 0.042, 0.212), [pink, gold, ice][j % 3])
            disk((0, -0.101, 1.486), 0.136, 0.061, gold)
    if i == 5:
        cyl((0, 0, 0.073), 0.389, 0.143, brass)
        cyl((0, 0, 0.731), 0.042, 1.327, bark)
        cyl((0, 0, 1.371), 0.482, 0.587, blush, r2=0.226)
        if detail("Pleated lampshade, suspended pull and turned collar"):
            for x, y in circle(16):
                stick(
                    (x * 0.482, y * 0.482, 1.079),
                    (x * 0.223, y * 0.223, 1.657),
                    0.019,
                    rose,
                )
            stick((0.249, 0, 1.269), (0.249, 0, 0.755), 0.008, brass)
            ell((0.249, 0, 0.717), 0.044, brass)
            ell((0, 0, 0.348), (0.147, 0.147, 0.204), wood)
    if i == 6:
        box((0, 0, 0.043), (1.19, 0.902, 0.086), oak, 0.039, k=2)
        ell((0, 0.139, 0.293), (0.258, 0.257, 0.222), white)
        curl(
            [(-0.153, 0.137, 0.336), (-0.389, 0.138, 0.19), (-0.401, 0.138, 0.581)],
            0.056,
            white,
        )
        ring((0.258, 0.139, 0.317), 0.127, 0.034, blue, Y)
        if detail("Lidded teapot, three cups and matching gilt saucers"):
            lid((0, 0.139, 0.456), 0.166, blue)
            for x in row(3, 0.371):
                cyl((x, -0.243, 0.115), 0.156, 0.042, ivory)
                ring((x, -0.243, 0.133), 0.148, 0.009, brass)
                pitcher((x, -0.243, 0.134), 0.094, 0.168, white)
    if i == 7:
        box((0, 0, 0.16), (0.752, 0.736, 0.317), stone, 0.034)
        ell((0, 0, 0.434), (0.519, 0.309, 0.219), cream)
        cyl((0, 0, 0.648), 0.156, 0.416, ivory)
        ell((0, 0, 0.974), (0.301, 0.291, 0.413), ivory, n=20)
        ell((0, -0.272, 0.921), (0.069, 0.089, 0.091), cream)
        if detail("Carved curls, eyelids, plaque and toga fold"):
            for j, (x, y) in enumerate(circle(13)):
                ell((0.269 * x, 0.237 * y, 1.245 + 0.079 * y), 0.119, cream)
            ell((0, 0, 1.317), (0.253, 0.234, 0.121), cream)
            for s in sides:
                ell((s * 0.117, -0.257, 1.006), (0.063, 0.025, 0.023), stone)
            box((0, -0.375, 0.157), (0.449, 0.029, 0.136), brass)
            curl(
                [(-0.411, 0, 0.486), (-0.149, -0.499, 0.201), (0.261, -0.213, 0.611)],
                0.062,
                white,
            )
    if i in (8, 12):
        cyl((0, 0, 0.129), 0.48, 0.248, purple if i == 8 else red, b=0.057, n=24)
        ring((0, 0, 0.25), 0.411, 0.034, brass)
        ell((0, 0, 0.652), 0.571, glass, n=28)
        if i == 8:
            ell((0, 0, 0.674), 0.476, lilac, n=20)
            if detail("Orbiting gold stars, concentric inlay and claw feet"):
                for j in range(7):
                    with at((0, 0, 0.681), (0, 0, j * T / 7)):
                        star((0, -0.479, 0), 0.073, gold)
                for x, y in circle(3):
                    ell((x * 0.391, y * 0.391, 0.088), 0.106, brass)
                ring((0, 0, 0.144), 0.479, 0.023, gilt)
        elif detail("Tiny fir grove, cottage and suspended snow"):
            ell((0, 0, 0.279), (0.415, 0.402, 0.097), white)
            for x, y, h in ((-0.196, 0.093, 0.511), (0.21, 0.105, 0.382)):
                for j in range(3):
                    cyl(
                        (x, y, 0.39 + h * 0.261 * j),
                        0.147 - 0.024 * j,
                        h * 0.499,
                        pine,
                        r2=0.019,
                    )
            box((0, -0.108, 0.419), (0.233, 0.23, 0.173), clay)
            for s in sides:
                box(
                    (s * 0.071, -0.108, 0.553),
                    (0.191, 0.293, 0.052),
                    white,
                    0.013,
                    (0, s * 0.57, 0),
                )
            for j in range(41):
                p = V(
                    (rng().uniform(-1, 1), rng().uniform(-1, 1), rng().uniform(-1, 1))
                ).normalized() * rng().uniform(0.249, 0.526)
                ell((p.x, p.y, 0.699 + p.z), 0.015, white, n=6, m=4)
    if i == 10:
        case((0, 0, 0.211), (1.204, 0.839, 0.417), wood, False, False)
        for x in row(4, 0.253):
            for y in row(3, 0.234):
                cyl((x, y, 0.369), 0.054, 0.177, steel)
                ell((x, y, 0.539), (0.112, 0.112, 0.144), lamp)
                if detail("Bulb sockets and divider lattice"):
                    ring((x, y, 0.416), 0.067, 0.016, brass)
        if detail("Bulb sockets and divider lattice"):
            for x in row(3, 0.254):
                box((x, 0, 0.291), (0.029, 0.774, 0.311), sand)
            for y in row(2, 0.236):
                box((0, y, 0.291), (1.161, 0.022, 0.312), sand)
    if i == 11:
        for j in range(6):
            with at(((j - 2.5) * 0.062, 0, 0.169), (0, 0.199, 0)):
                box((0, 0, 0.94), (0.044, 1.286, 1.977), glass)
                box((0, -0.637, 0.943), (0.047, 0.029, 1.977), aqua)
                if detail("Foam edge protectors, skid blocks and straps"):
                    for z in (0, 1.891):
                        box((0, 0, z), (0.062, 1.303, 0.099), ice)
        for s in sides:
            box((0, s * 0.443, 0.117), (0.839, 0.152, 0.221), wood)
            if detail("Foam edge protectors, skid blocks and straps"):
                with at((0.194, s * 0.411, 1.078), (0, 0.197, 0)):
                    strap(O, (0.464, 0.079, 2.013), orange, 1)
    if i == 13:
        for j, x in enumerate(row(3, 0.397)):
            vase((x, 0, 0), [0.755, 0.888, 0.712][j], [aqua, ivory, teal][j], 2)
            if detail("Pottery bands, matching belt emblems and corks"):
                h = [0.755, 0.888, 0.712][j]
                for z in (0.419, 0.529):
                    ring((x, 0, h * z), h * 0.201, 0.023, brass)
                cyl((x, 0, h), 0.075, 0.157, oak)
    if i == 14:
        points = [
            (-0.856, -0.11),
            (0.197, -0.11),
            (0.197, -0.328),
            (0.801, 0),
            (0.197, 0.322),
            (0.197, 0.122),
            (-0.856, 0.122),
        ]
        poly(points, 0, 0.117, navy, F)
        for x in (-0.692, 0.531):
            disk((x, 0.058, 0), 0.069, 0.081, gun)
        if detail("Luminous tubing, wall plugs and transformer lead"):
            tube(
                [(x * 0.922, -0.078, z * 0.837) for x, z in points],
                0.026,
                "Lff7668",
                8,
                True,
            )
            for x in (-0.541, 0.361):
                disk((x, 0.079, 0), 0.082, 0.151, gun)
            curl(
                [
                    (-0.641, 0.014, -0.094),
                    (-0.549, 0, -0.411),
                    (-0.257, 0.009, -0.184),
                    (-0.143, 0, -0.417),
                ],
                0.018,
                rubber,
            )


def churn(p=O, c=steel):
    with at(p):
        lathe(
            O,
            [
                (0.206, 0),
                (0.229, 0.052),
                (0.229, 0.452),
                (0.154, 0.557),
                (0.151, 0.633),
                (0.177, 0.661),
            ],
            c,
        )
        for s in sides:
            ring((s * 0.197, 0, 0.50), 0.063, 0.015, gun, X, 14, 6)
        cyl((0, 0, 0.679), 0.181, 0.051, gun)
        ring((0, 0, 0.704), 0.047, 0.013, steel, Y, 12, 5)


def barrel(p=O, c=wood, r=0.352, h=0.922):
    with at(p, scale=(r, r, h)):
        lathe(
            O, [(0.818, 0), (0.976, 0.277), (1, 0.502), (0.966, 0.749), (0.814, 1)], c
        )
        for z, f in ((0.092, 0.874), (0.301, 0.982), (0.716, 0.982), (0.914, 0.884)):
            cyl((0, 0, z), f + 0.029, 0.046, gun, Z, 0.009, 20)
        cyl((0, 0, 1.019), 0.839, 0.055, tone(c, 1.108), Z, 0.022, 20)
        cyl((0.37, 0, 1.062), 0.154, 0.076, bark)


def gourd(p, r, c=orange):
    with at(p, scale=r):
        for x, y in circle(9):
            ell((0.599 * x, 0.599 * y, 0.663), (0.404, 0.406, 0.665), c)
        stick((0, 0, 1.029), (0.063, 0, 1.553), 0.139, leaf, 0.103)
        if detail("Curled stem tendril, vine leaves and filled crown"):
            ell((0, 0, 0.745), (0.637, 0.637, 0.417), c)
            leafbud((0.013, 0, 1.423), 0.863, green, (-0.424, 0, 0.618))
            curl(
                [
                    (0, 0, 1.43),
                    (0.412, 0.112, 1.914),
                    (0.645, 0, 1.271),
                    (0.292, 0, 1.368),
                ],
                0.035,
                leaf,
            )


@group(
    "farm",
    "hay_round straw_bales milk_churns egg_trays honey_hive prize_pumpkin apple_bushels seed_sacks cheese_press fence_posts chicken_coop wool_bundles",
)
def farm(i, name):
    if i == 0:
        cyl((0, 0, 0.7), 0.694, 1.262, honey, X, 0.056, 28)
        for s in sides:
            ring((s * 0.394, 0, 0.706), 0.693, 0.026, cream, X, 28)
        if detail("Spiral straw winding and outer fiber ridges"):
            for s in sides:
                tube(
                    [
                        (
                            s * 0.631,
                            (0.039 + j * 0.005) * sin(j * 0.44),
                            0.702 + (0.039 + j * 0.005) * cos(j * 0.44),
                        )
                        for j in range(119)
                    ],
                    0.024,
                    cream,
                    5,
                )
            for x, y in circle(23):
                stick(
                    (-0.561, 0.686 * x, 0.7 + 0.686 * y),
                    (0.534, 0.691 * x, 0.7 + 0.691 * y),
                    0.013,
                    sand,
                    n=5,
                )
    if i == 1:
        for j in range(3):
            with at((0, 0, 0.196 + 0.388 * j), (0, 0, (-1) ** j * 0.156)):
                box(O, (1.211, 0.743, 0.388), gold, 0.069, k=2)
                if detail("Twine ties and short straw ends"):
                    for s in sides:
                        strap((s * 0.326, 0, 0), (0.034, 0.741, 0.399), wood)
                    for k in range(12):
                        stick(
                            (-0.598, -0.372, rng().uniform(-0.173, 0.165)),
                            (0.604, -0.372, rng().uniform(-0.173, 0.165)),
                            0.009,
                            honey,
                            n=5,
                        )
    if i == 2:
        for x in row(3, 0.513):
            for y in row(2, 0.577):
                churn((x, y, 0.144))
        if detail("Dairy shipping skid, numbered seals and hold-down frame"):
            pallet(w=1.51, l=1.154)
            for x in row(3, 0.513):
                disk((x, -0.521, 0.421), 0.078, 0.023, blue)
            for y in sides:
                box((0, y * 0.553, 0.283), (1.477, 0.068, 0.16), oak)
    if i == 3:
        for j in range(3):
            box((0, 0, 0.058 + j * 0.236), (1.114, 0.923, 0.116), sand)
            for x in row(6, 0.176):
                for y in row(5, 0.176):
                    ell(
                        (x, y, 0.165 + j * 0.236),
                        (0.074, 0.074, 0.113),
                        ivory if j != 1 else peach,
                        n=10,
                    )
                    if detail("Molded egg cups and corner posts"):
                        ring((x, y, 0.113 + j * 0.236), 0.069, 0.014, honey, n=8, k=4)
        if detail("Molded egg cups and corner posts"):
            for s in sides:
                for t in sides:
                    box((s * 0.54, t * 0.437, 0.366), (0.051, 0.051, 0.743), oak)
    if i == 4:
        for j in range(4):
            box(
                (0, 0, 0.143 + j * 0.278),
                (0.828, 0.819, 0.274),
                [gold, cream, gold, white][j],
            )
            box((0, -0.418, 0.142 + j * 0.278), (0.334, 0.039, 0.055), bark)
        for s in sides:
            box(
                (s * 0.248, 0, 1.241),
                (0.579, 0.949, 0.089),
                red,
                0.028,
                (0, s * 0.398, 0),
            )
        if detail("Hive landing boards, roof beam and worker bees"):
            box((0, 0, 1.341), (0.103, 0.96, 0.097), wine)
            for j in range(4):
                box((0, -0.476, 0.086 + j * 0.278), (0.73, 0.185, 0.053), wood)
                with at(((-1) ** j * 0.126, -0.515, 0.151 + j * 0.278)):
                    ell(O, (0.067, 0.046, 0.042), gold)
                    cyl(O, 0.046, 0.031, ink, X)
                    for s in sides:
                        ell((0, s * 0.032, 0.043), (0.025, 0.052, 0.017), ice)
    if i == 5:
        gourd(O, 0.731)
        if detail("Blue ribbon with gold medallion"):
            disk((0, -0.699, 0.699), 0.126, 0.073, navy)
            star((0, -0.747, 0.699), 0.089, lemon)
            for s in sides:
                box(
                    (s * 0.063, -0.739, 0.527),
                    (0.09, 0.032, 0.254),
                    blue,
                    0.014,
                    (0, -s * 0.236, 0),
                )
    if i == 6:
        for j, (x, y) in enumerate([(-0.411, -0.236), (0.411, -0.236), (0, 0.425)]):
            basket((x, y, 0), 0.392, 0.51, handle=False)
            for u, v in circle(6):
                fruit(
                    (x + u * 0.215, y + v * 0.215, 0.511), 0.113, [red, lime, coral][j]
                )
            if detail("Crowning apples and orchard tags"):
                fruit((x, y, 0.623), 0.153, red)
                box((x, y - 0.376, 0.321), (0.181, 0.029, 0.157), cream)
    if i == 7:
        for j in range(5):
            x, y, z = [
                (-0.31, -0.199, 0.298),
                (0.291, -0.203, 0.291),
                (-0.294, 0.277, 0.297),
                (0.297, 0.244, 0.297),
                (0, 0, 0.952),
            ][j]
            with at((x, y, z)):
                ell(O, (0.303, 0.242, 0.438), sand, q=0.758)
                cyl((0, 0, 0.43), 0.067, 0.134, wood, r2=0.143)
                if detail("Gathered sack necks and wheat emblems"):
                    ring((0, 0, 0.392), 0.117, 0.014, red)
                    stick((0, -0.243, -0.116), (0, -0.249, 0.124), 0.008, green)
                    for s in sides:
                        for k in range(3):
                            ell(
                                (0.041 * s, -0.241, -0.027 + 0.059 * k),
                                (0.056, 0.018, 0.021),
                                green,
                                (0, -0.544 * s, 0),
                            )
    if i == 8:
        box((0, 0, 0.066), (0.997, 0.779, 0.126), wood)
        for s in sides:
            cyl((s * 0.404, 0, 0.596), 0.063, 1.198, oak)
        box((0, 0, 1.112), (1.069, 0.193, 0.143), wood)
        cyl((0, 0, 0.283), 0.356, 0.31, lemon)
        cyl((0, 0, 0.486), 0.38, 0.081, oak)
        cyl((0, 0, 0.942), 0.063, 0.907, gun)
        if detail("Compression screw thread and oak handbar"):
            cyl((0, 0, 1.372), 0.041, 0.784, oak, X)
            for z in row(13, 0.036):
                ring((0, 0, z + 0.786), 0.069, 0.015, chrome, n=12, k=5)
    if i == 9:
        for j in range(4):
            for x in row(5 - j, 0.203):
                cyl((x, 0, 0.122 + j * 0.179), 0.105, 2.423, wood, Y, n=10)
                cyl(
                    (x, -1.389, 0.122 + j * 0.179), 0.011, 0.363, honey, Y, 0, 10, 0.106
                )
        if detail("Steel bundle bands with central buckles"):
            for s in sides:
                tube(
                    [
                        (-0.542, 0.71 * s, 0.018),
                        (0.542, 0.71 * s, 0.018),
                        (0.169, 0.71 * s, 0.799),
                        (-0.169, 0.71 * s, 0.799),
                    ],
                    0.033,
                    steel,
                    8,
                    True,
                )
    if i == 10:
        box((0, 0, 0.864), (1.326, 1.538, 1.149), red, 0.035)
        for s in sides:
            box(
                (s * 0.394, 0, 1.614),
                (0.917, 1.711, 0.094),
                gun,
                0.029,
                (0, s * 0.533, 0),
            )
            for t in sides:
                box((s * 0.581, t * 0.691, 0.168), (0.129, 0.128, 0.332), wood)
        box((0, -0.776, 0.607), (0.506, 0.033, 0.639), umber)
        if detail("Tiny hen door, eaves, shutters and ramp cleats"):
            box((0, -1.16, 0.163), (0.486, 0.879, 0.082), oak, 0.019, (0.369, 0, 0))
            for y in row(5, 0.148):
                box((0, -1.166 + y, 0.22 + 0.387 * y), (0.474, 0.043, 0.048), bark)
            for s in sides:
                box((s * 0.461, -0.779, 1.096), (0.309, 0.048, 0.331), cream)
                box((s * 0.461, -0.811, 1.096), (0.236, 0.049, 0.233), pane)
                box((s * 0.46, -0.842, 1.096), (0.029, 0.046, 0.223), ivory)
    if i == 11:
        for j in range(3):
            with at((0, 0, 0.241 + j * 0.456), (0, 0, 0.147 * sin(3 * j))):
                box(O, (1.381, 0.96, 0.475), ivory, 0.199, k=3)
                if detail("Overlapping wool curls and blue strapping"):
                    for k in sides:
                        for x in row(8, 0.151):
                            ell((x, 0.427 * k, 0.04), (0.14, 0.121, 0.164), white, n=9)
                        strap((k * 0.361, 0, 0), (0.068, 1.014, 0.484), blue)


def pipe(p, r, l, c, axis=Y, n=18):
    lathe(
        p,
        [(r, -l / 2), (r, l / 2), (0.772 * r, l / 2), (0.772 * r, -l / 2)],
        c,
        n,
        axis,
        False,
        True,
    )


def cable_reel(p, r=0.724, w=0.974, c=orange):
    with at(p):
        for s in sides:
            cyl((s * w / 2, 0, 0), r, 0.092, wood, X, n=20)
            cyl((s * (w / 2 + 0.046), 0, 0), r * 0.23, 0.067, steel, X)
        cyl(O, r * 0.47, w, gun, X)
        for x in row(10, w * 0.09):
            ring((x, 0, 0), r * 0.649, w * 0.049, c, X, 20, 6)


@group(
    "construction",
    "brick_pallet sewer_pipe scaffold_set sandbag_stack timber_bundle girder_pack ready_mix wheelbarrows road_roll tile_pallet insulation_rolls steel_rebar concrete_barriers lumber_sheet cable_reel",
)
def construction(i, name):
    if i in (0, 3, 9, 12, 13):
        pallet(w=1.418, l=1.679)
        if i == 0:
            for j in range(5):
                for x in row(3, 0.416):
                    for y in row(6, 0.245):
                        box(
                            (x, y, 0.214 + j * 0.158),
                            (0.407, 0.236, 0.151),
                            [red, clay, wood][(j + int(y * 7)) % 3],
                            0.012,
                        )
            if detail("Pierced top courses and nylon bands"):
                for x in row(3, 0.416):
                    for y in row(6, 0.245):
                        for u in sides:
                            cyl((x + u * 0.082, y, 0.925), 0.047, 0.014, umber, n=8)
                for s in sides:
                    strap((s * 0.413, 0, 0.477), (0.056, 1.67, 0.932), teal)
        if i == 3:
            for j in range(5):
                for y in row(4, 0.394):
                    ell(
                        ((-1) ** j * 0.06, y, 0.261 + j * 0.222),
                        (0.629, 0.209, 0.147),
                        tone(sand, 1 - 0.051 * (j % 3)),
                        (0, 0, rng().uniform(-0.037, 0.04)),
                        q=0.527,
                    )
            if detail("Folded sack ends with red maker bands"):
                for j in range(5):
                    for y in row(4, 0.394):
                        box(
                            (0.598 + (-1) ** j * 0.06, y, 0.261 + 0.222 * j),
                            (0.091, 0.339, 0.073),
                            wood,
                        )
                        box((0.209, y, 0.394 + 0.222 * j), (0.138, 0.313, 0.021), red)
        if i == 9:
            for j in range(4):
                for x in row(5, 0.267):
                    box(
                        (x, 0.034 * (-1) ** j, 0.232 + j * 0.151),
                        (0.255, 1.39, 0.149),
                        clay,
                        0.031,
                    )
            if detail("Rolled roof tile lips, raised overlap and twin bands"):
                for x in row(5, 0.267):
                    cyl((x + 0.046, 0, 0.782), 0.091, 1.407, coral, Y)
                for s in sides:
                    strap((0, s * 0.478, 0.466), (1.405, 0.069, 0.844), iron, 1)
        if i == 12:
            for x in row(2, 0.652):
                for z, w, h in (
                    (0.239, 0.586, 0.19),
                    (0.505, 0.344, 0.434),
                    (0.869, 0.202, 0.479),
                ):
                    box((x, 0, z), (w, 1.599, h), stone, 0.037)
                if detail("Striped barrier bands and lifting loops"):
                    for s in sides:
                        box((x + s * 0.107, 0, 0.846), (0.019, 0.898, 0.188), orange)
                        ring((x, 0.492 * s, 1.148), 0.076, 0.016, iron, Y)
        if i == 13:
            for j in range(11):
                box(
                    (0, 0, 0.172 + j * 0.077),
                    (1.361, 1.667, 0.071),
                    [wood, honey, sand][j % 3],
                    0.01,
                )
            if detail("Corner shoes and band buckle pairs"):
                for s in sides:
                    strap((s * 0.447, 0, 0.507), (0.073, 1.696, 0.986), navy)
                    for t in sides:
                        box((s * 0.657, t * 0.771, 0.982), (0.133, 0.157, 0.062), gun)
    if i in (1, 4, 8, 10, 11):
        r = [0.638, 0.188, 0.427, 0.263, 0.044][[1, 4, 8, 10, 11].index(i)]
        length = {1: 2.167, 4: 3.109, 8: 1.773, 10: 1.393, 11: 3.139}[i]
        k = {1: 1, 4: 4, 8: 2, 10: 3, 11: 8}[i]
        for j in range(k if i != 8 else 1):
            for x in row(k - j, r * 2.055):
                with at((x, 0, r + 1.767 * j * r)):
                    if i == 1:
                        pipe(O, r, length, stone, n=28)
                    else:
                        cyl(
                            O,
                            r,
                            length,
                            {4: bark, 8: rubber, 10: lemon, 11: gun}[i],
                            Y,
                            b=0.01,
                            n=12 if i == 11 else 20,
                        )
                    if detail(
                        {
                            1: "Flared concrete couplers and drip seals",
                            4: "End grain growth rings and trimmed knots",
                            8: "Bitumen coiling and axle cores",
                            10: "Insulation wrap and paper spirals",
                            11: "Deformed bars with tie wire",
                        }[i]
                    ):
                        if i == 1:
                            for s in sides:
                                pipe((0, s * 0.957, 0), 0.734, 0.244, gray, n=28)
                                ring((0, s * 0.913, 0), 0.737, 0.034, slate, Y)
                        if i in (4, 8, 10):
                            disk(
                                (0, -length * 0.5, 0),
                                r * 0.92,
                                0.01,
                                honey if i == 4 else cream if i == 10 else slate,
                            )
                            for t in range(3):
                                ring(
                                    (0, -length * 0.5 - 0.013, 0),
                                    r * (0.22 + t * 0.246),
                                    r * 0.034,
                                    wood if i == 4 else gold if i == 10 else ink,
                                    Y,
                                    16,
                                    5,
                                )
                            if i == 8:
                                disk((0, -length * 0.5 - 0.018, 0), 0.113, 0.017, ink)
                        if i == 11:
                            for y in row(3, 1.334):
                                ring((0, y, 0), 0.045, 0.008, iron, Y, 7, 4)
        if i == 11:
            for y in row(3, 0.917):
                tube(
                    [(-0.382, y, 0.007), (0.382, y, 0.007), (0, y, 0.661)],
                    0.017,
                    chrome,
                    7,
                    True,
                )
    if i == 2:
        for x in row(3, 0.201):
            for y in sides:
                cyl((x, y * 0.616, 1.022), 0.051, 2.036, steel)
            for z in row(5, 0.417):
                stick((x, -0.616, z + 1.011), (x, 0.616, z + 1.011), 0.036, gun)
        if detail("Diagonal scaffold braces and orange quick clamps"):
            for s in sides:
                stick(
                    (s * 0.213, -0.636, 0.166), (s * 0.213, 0.639, 1.91), 0.042, steel
                )
                for t in sides:
                    for z in (0.169, 1.907):
                        cyl((s * 0.202, t * 0.613, z), 0.072, 0.122, orange)
    if i == 5:
        for x in row(3, 0.427):
            for z in row(2, 0.417):
                box((x, 0, z + 0.434), (0.079, 3.141, 0.396), gun)
                for s in sides:
                    box((x, 0, z + 0.435 + s * 0.173), (0.392, 3.141, 0.063), red)
        if detail("Web ribs, shipping braces and cross skids"):
            for y in row(3, 1.216):
                box((0, y, 0.108), (1.494, 0.16, 0.21), wood)
                for x in row(3, 0.427):
                    box((x, y, 0.629), (0.302, 0.064, 0.366), cherry)
    if i == 6:
        box((0, 0, 0.093), (1.42, 1.517, 0.174), slate)
        for s in sides:
            box((s * 0.664, 0, 0.504), (0.091, 1.517, 0.899), gold)
            box((0, s * 0.703, 0.504), (1.396, 0.082, 0.899), gold)
        box((0, 0, 0.47), (1.243, 1.341, 0.653), gray, 0.092)
        if detail("Wet cement ripples, lifting eyes and floating trowel"):
            for x in row(5, 0.221):
                ell((x, 0, 0.792), (0.17, 0.591, 0.067), gray, (0, 0, 0.104))
            for s in sides:
                ring((s * 0.661, 0, 0.971), 0.123, 0.026, gun, X)
            box((0, 0, 0.861), (0.188, 0.387, 0.039), steel)
            box((0, 0, 0.94), (0.077, 0.261, 0.139), wood)
    if i == 7:
        for j in range(3):
            with at((0, 0.159 * j, 0.234 * j)):
                cyl((0, -0.579, 0.218), 0.216, 0.171, rubber, X)
                for s in sides:
                    beam((0, -0.697, 0.285), (s * 0.339, 1.053, 0.764), 0.057, steel)
                box(
                    (0, 0.08, 0.598),
                    (0.872, 0.951, 0.347),
                    [teal, gold, red][j],
                    0.123,
                    k=2,
                )
                if detail("Wheeled axle, open tray liner and rubber handles"):
                    cyl((0, -0.579, 0.218), 0.069, 0.263, gun, X)
                    box((0, 0.08, 0.768), (0.757, 0.859, 0.047), iron, 0.021)
                    for s in sides:
                        stick(
                            (s * 0.289, 0.839, 0.711),
                            (s * 0.353, 1.117, 0.782),
                            0.047,
                            ink,
                        )
    if i == 14:
        cable_reel((0, 0, 0.721))
        if detail("Reel flange bolts, axle sockets and free cable end"):
            for a, b in circle(8):
                bolt((0.536, 0.591 * a, 0.721 + 0.591 * b), 0.034, X)
            cyl((0, 0, 0.728), 0.097, 1.153, gun, X)
            curl(
                [
                    (0.384, -0.388, 0.402),
                    (0.489, -0.467, 0.031),
                    (0.333, -1.033, 0.028),
                    (0.764, -1.114, 0.03),
                ],
                0.049,
                orange,
            )


@group(
    "industrial",
    "field_generator compressor lathe_machine upright_drill cement_mixer valve_block furnace boiler_chest transformer turbine_rotor pump_skid forklift_motor rotary_saw press_station industrial_fan",
)
def machine(i, name):
    c = [
        gold,
        coral,
        mint,
        teal,
        orange,
        sky,
        red,
        steel,
        leaf,
        ice,
        blue,
        red,
        orange,
        aqua,
        teal,
    ][i]
    w, l = [
        (1.431, 0.877),
        (1.618, 0.773),
        (2.328, 0.891),
        (0.814, 0.792),
        (1.237, 1.516),
        (1.29, 0.956),
        (1.337, 1.124),
        (1.674, 1.388),
        (1.561, 1.197),
        (1.426, 1.579),
        (1.916, 0.957),
        (1.189, 1.221),
        (1.42, 1.091),
        (1.38, 1.129),
        (1.637, 0.794),
    ][i]
    box((0, 0, 0.103), (w, l, 0.197), gun, 0.036)
    for s in sides:
        box((s * w * 0.338, 0, 0.056), (0.118, l + 0.031, 0.115), iron)
    if i == 0:
        box((0, 0, 0.478), (1.133, 0.684, 0.521), iron)
        box((0, 0, 0.832), (1.217, 0.733, 0.226), gold, 0.066)
        for s in sides:
            tube(
                [
                    (s * 0.673, -0.367, 0.18),
                    (s * 0.673, -0.367, 1.023),
                    (s * 0.673, 0.362, 1.023),
                    (s * 0.673, 0.362, 0.123),
                ],
                0.043,
                gun,
            )
    if i == 1:
        cyl((0, 0, 0.511), 0.319, 1.518, coral, X, 0.163, 24)
        box((0, 0, 0.883), (0.982, 0.363, 0.132), gun)
        for x in row(2, 0.299):
            cyl((x, 0, 1.126), 0.136, 0.396, steel)
    if i == 2:
        box((0, 0, 0.507), (2.223, 0.776, 0.618), mint)
        for s in sides:
            box((s * 0.839, 0, 1.062), (0.414, 0.731, 0.537), green)
            cyl((0, s * 0.31, 0.867), 0.042, 1.613, chrome, X)
        cyl((0, 0, 1.092), 0.061, 1.674, brass, X)
    if i in (3, 13):
        for x in ([0] if i == 3 else [-0.521, 0.521]):
            cyl((x, 0.193, 0.958), 0.101, 1.646, steel)
        box((0, 0, 1.691), (w, 0.726, 0.327), c, 0.073)
        cyl((0, -0.136, 1.32), 0.081 if i == 3 else 0.243, 0.461, gun)
        box((0, 0, 0.747), (w, 0.634, 0.103), iron)
    if i == 4:
        for s in sides:
            box((s * 0.532, 0, 0.687), (0.133, 0.183, 1.092), c)
        with at((0, 0, 1.053), (-0.579, 0, 0)):
            lathe(
                O,
                [
                    (0.227, -0.636),
                    (0.482, -0.353),
                    (0.509, 0.056),
                    (0.337, 0.618),
                    (0.288, 0.618),
                    (0.41, 0),
                    (0.319, -0.151),
                ],
                orange,
                24,
                Y,
            )
            ring(O, 0.49, 0.041, gun, Y)
    if i == 5:
        box((0, 0, 0.472), (1.113, 0.726, 0.579), sky)
        for x in row(3, 0.347):
            cyl((x, 0, 0.902), 0.119, 0.413, steel)
    if i == 6:
        box((0, 0, 0.861), (1.214, 0.974, 1.344), red, 0.076)
        disk((0, -0.534, 0.829), 0.429, 0.18, iron)
        cyl((0.354, 0.218, 1.793), 0.142, 0.523, gun)
    if i == 7:
        cyl((0, 0, 0.871), 0.638, 1.679, steel, X, 0.226, 24)
        for s in sides:
            ring((s * 0.501, 0, 0.88), 0.638, 0.051, iron, X)
        cyl((0, 0, 1.566), 0.21, 0.369, brass)
    if i == 8:
        box((0, 0, 0.873), (1.21, 0.919, 1.299), leaf, 0.041)
        for x in row(3, 0.377):
            cyl((x, 0, 1.697), 0.059, 0.49, ivory)
        for s in sides:
            for y in row(7, 0.129):
                box((s * 0.613, y, 0.811), (0.271, 0.072, 1.092), pine)
    if i == 9:
        disk((0, 0, 0.924), 0.142, 1.726, steel)
        for y in row(4, 0.278):
            with at((0, y, 0.924)):
                propeller(O, 0.641, 11, chrome)
        for y in row(2, 1.298):
            box((0, y, 0.579), (0.236, 0.161, 0.813), gun)
    if i in (10, 11):
        cyl((0, 0, 0.61), 0.393, w * 0.726, c, X)
        cyl((-0.426 * w, 0, 0.61), 0.274, 0.326, gun, X)
        box((0, 0, 1.098), (0.488, 0.407, 0.242), iron)
        if i == 10:
            tube(
                [
                    (-0.861, 0, 0.605),
                    (-0.989, 0, 0.605),
                    (-0.966, 0, 1.283),
                    (-0.524, 0, 1.293),
                ],
                0.099,
                orange,
            )
        else:
            for s in sides:
                box((s * 0.425, 0.201, 1.093), (0.118, 0.147, 0.326), red)
    if i == 12:
        box((0, 0, 0.646), (0.99, 0.737, 0.923), orange)
        box((0, 0, 1.141), (1.475, 1.153, 0.122), steel)
        cyl((0, 0, 1.107), 0.354, 0.036, gun, X, n=32)
    if i == 14:
        for s in sides:
            cyl((s * 0.671, 0, 0.548), 0.058, 0.821, gun)
        ring((0, 0, 0.901), 0.723, 0.102, teal, Y, 36)
        with part("Rotor", (0, 0, 0.899)):
            propeller((0, 0, 0.899), 0.694, 6, c)
    if detail(
        [
            "Fuel cap, meter, outlets and cooling slots",
            "Compressor fins, pressure dial and hose",
            "Handwheel apron, headstock and cutter",
            "Feed lever, bit and table vise",
            "Drum crank and gearbox",
            "Triple red valve wheels with manifold",
            "Furnace spokes, chimney flange and heat window",
            "Twin gauges, return pipe and handwheel",
            "Porcelain shed insulators and terminals",
            "Ring shrouds and motor support",
            "Flanged output, pump ribs and flow dial",
            "Power lugs, copper windings and rotor shaft",
            "Guard, serrated blade and rip fence",
            "Hydraulic bed, die and two-handed controls",
            "Concentric protective grille with spokes",
        ][i]
    ):
        if i == 0:
            cyl((0.216, 0, 0.962), 0.123, 0.054, iron)
            gauge((-0.351, -0.344, 0.508), 0.125)
            for x in row(5, 0.078):
                box((x + 0.276, -0.361, 0.483), (0.038, 0.041, 0.348), slate)
            for z in row(2, 0.15):
                disk((-0.066, -0.361, 0.476 + z), 0.056, 0.069, red)
        if i == 1:
            for x in row(2, 0.299):
                for z in row(6, 0.047):
                    ring((x, 0, 1.159 + z), 0.146, 0.013, gun)
            gauge((-0.482, -0.054, 0.994), 0.142)
            curl(
                [
                    (0.157, 0, 1.253),
                    (0.629, -0.105, 1.436),
                    (0.557, -0.369, 0.288),
                    (0.208, -0.283, 0.466),
                ],
                0.041,
                ink,
            )
        if i == 2:
            box((0.211, -0.183, 0.933), (0.394, 0.613, 0.214), teal)
            ring((0.192, -0.528, 0.855), 0.169, 0.023, gun, Y)
            cyl((-0.557, 0, 1.106), 0.144, 0.192, chrome, X)
            box((0.193, -0.176, 1.094), (0.287, 0.092, 0.161), iron)
        if i == 3:
            cyl((0, -0.136, 0.996), 0.014, 0.267, chrome, r2=0.051)
            for j in range(3):
                with at((0.401, 0, 1.676), (j * T / 3, 0, 0)):
                    cyl((0, 0, 0.144), 0.022, 0.297, gun)
                    ell((0, 0, 0.303), 0.055, red)
            box((0, -0.144, 0.856), (0.482, 0.277, 0.129), slate)
        if i == 4:
            cyl(O, 0.121, 1.122, gun, X)
            ring((0.772, 0, 1.018), 0.29, 0.027, iron, X)
            cyl((0.699, 0, 1.018), 0.082, 0.331, gun, X)
            for x, y in circle(4):
                stick(
                    (0.771, 0, 1.018), (0.772, x * 0.278, 1.018 + y * 0.278), 0.019, gun
                )
        if i == 5:
            for x in row(3, 0.347):
                ring((x, 0, 1.167), 0.154, 0.021, red)
                cyl((x, 0, 1.125), 0.031, 0.153, iron)
                cyl((x, 0, 1.165), 0.018, 0.31, red, X)
            cyl((0, -0.321, 0.497), 0.145, 1.361, gun, X)
        if i == 6:
            disk((0, -0.636, 0.832), 0.251, 0.037, "Lfd7732")
            for a, b in circle(8):
                stick(
                    (0.39 * a, -0.671, 0.832 + 0.39 * b),
                    (0, -0.677, 0.832),
                    0.021,
                    iron,
                )
            ring((0.354, 0.218, 2.023), 0.151, 0.037, steel)
        if i == 7:
            for s in sides:
                gauge((s * 0.332, -0.643, 0.982), 0.156)
            tube([(-0.72, 0, 1.167), (-0.763, 0, 1.763), (0, 0, 1.748)], 0.053, copper)
            ring((0, 0, 1.834), 0.189, 0.029, red)
        if i == 8:
            for x in row(3, 0.377):
                for z in row(4, 0.091):
                    cyl((x, 0, 1.749 + z), 0.123, 0.046, ivory)
                cyl((x, 0, 1.99), 0.036, 0.123, brass)
        if i == 9:
            for y in row(4, 0.278):
                ring((0, y, 0.924), 0.645, 0.019, gun, Y)
            for s in sides:
                beam((s * 0.509, 0.653, 0.201), (0, 0.653, 0.932), 0.082, gun)
        if i in (10, 11):
            for x in row(8, 0.099):
                ring((x, 0, 0.605), 0.389, 0.024, gun if i == 10 else copper, X)
            if i == 10:
                cyl((-0.527, 0, 1.296), 0.196, 0.063, steel, X)
                gauge((0, -0.216, 1.08), 0.114)
            if i == 11:
                cyl((0.618, 0, 0.611), 0.096, 0.413, chrome, X)
                for s in sides:
                    cyl((s * 0.433, 0.205, 1.29), 0.042, 0.097, brass)
        if i == 12:
            for j in range(17):
                with at((0, 0, 1.117), (j * T / 17, 0, 0)):
                    box(
                        (0, 0, 0.357),
                        (0.044, 0.074, 0.053),
                        chrome,
                        0.007,
                        (0.39, 0, 0),
                    )
            box((-0.443, 0, 1.26), (0.082, 1.224, 0.133), gold)
            arc((0, 0, 1.16), 0.397, 0.041, orange, -P / 2, P / 2, X)
        if i == 13:
            box((0, -0.104, 0.859), (0.491, 0.424, 0.178), steel)
            for s in sides:
                cyl((s * 0.521, -0.326, 0.826), 0.062, 0.104, red)
        if i == 14:
            for r in (0.312, 0.517, 0.665):
                ring((0, -0.144, 0.908), r, 0.013, gun, Y, 24, 5)
            for x, y in circle(8):
                stick(
                    (0, -0.157, 0.903),
                    (0.714 * x, -0.114, 0.903 + 0.714 * y),
                    0.011,
                    gun,
                )


def goldfish(p, r, angle=0):
    with at(p, (0, 0, angle), r):
        ell(O, (0.932, 0.46, 0.635), orange, n=16)
        for s in sides:
            ell(
                (-0.959, 0, s * 0.243),
                (0.491, 0.109, 0.294),
                coral,
                (0, -s * -0.461, 0),
            )
            ell((0.316, s * 0.342, 0.163), (0.228, 0.202, 0.242), white)
            peeper((0.354, s * 0.536, 0.193), 0.107)
            ell(
                (-0.191, s * 0.386, -0.186), (0.342, 0.089, 0.193), gold, (0, -0.265, 0)
            )
        ell((-0.257, 0, 0.526), (0.324, 0.088, 0.222), coral, (0, 0.177, 0))
        ring((0.871, 0, -0.108), 0.133, 0.059, coral, X, n=14, k=6)
        cyl((0.881, 0, -0.108), 0.12, 0.027, choc, X, n=14)


def aquarium():
    glass = "Ta5e8fd"
    box((0, 0, 0.053), (1.482, 0.922, 0.106), navy, 0.034, k=2)
    box((0, 0, 0.14), (1.397, 0.849, 0.104), sand, 0.049)
    for x in sides:
        box((x * 0.706, 0, 0.695), (0.021, 0.879, 1.21), glass)
        for y in sides:
            box((x * 0.681, y * 0.416, 0.718), (0.081, 0.079, 1.263), steel, 0.034, k=2)
            box((x * 0.686, y * 0.419, 1.274), (0.112, 0.115, 0.121), chrome, 0.027)
            bolt((x * 0.683, y * 0.483, 1.277), 0.019, Y)
        box((0, x * 0.437, 0.693), (1.389, 0.021, 1.184), glass)
        box((0, x * 0.429, 1.308), (1.418, 0.041, 0.046), chrome)
        box((x * 0.699, 0, 1.31), (0.041, 0.89, 0.045), chrome)
    with part("Slosh", (0, 0, 1.046)):
        box((0, 0, 1.038), (1.359, 0.816, 0.024), "G41dcea", 0.018)
        for x in sides:
            box((0, x * 0.404, 1.041), (1.354, 0.016, 0.018), ice, 0.006)
            box((x * 0.674, 0, 1.041), (0.017, 0.79, 0.018), ice, 0.006)
    for j, (x, y, z, a) in enumerate(
        [
            (-0.36, -0.18, 0.79, -0.11),
            (0.361, -0.149, 0.735, -2.732),
            (0.179, -0.274, 0.463, -0.323),
        ]
    ):
        p = (x, y, z)
        with part("Goldfish_" + str(j + 1), p):
            goldfish(p, 0.155, a)
    if detail(
        "Pebble bed, sculpted water grass, castle with conical turrets, bubbles and riveted rim"
    ):
        for j in range(80):
            x, y = rng().uniform(-0.624, 0.624), rng().uniform(-0.36, 0.36)
            ell(
                (x, y, 0.186),
                (rng().uniform(0.035, 0.063), 0.037, rng().uniform(0.023, 0.054)),
                rng().choice([honey, white, stone, cream, wood]),
                n=8,
                m=4,
            )
        for s in sides:
            for j in range(6):
                x, y = s * rng().uniform(0.398, 0.61), rng().uniform(0.044, 0.314)
                h = rng().uniform(0.277, 0.71)
                curl(
                    [
                        (x, y, 0.165),
                        (x + s * 0.119, y, 0.211),
                        (x - s * 0.153, y, h - 0.101),
                        (x, y, h + 0.131),
                    ],
                    [0.011 + 0.018 * sin(k * P / 9) for k in range(9)] + [0.002],
                    rng().choice([green, lime, leaf]),
                    9,
                    6,
                )
            for j in range(7):
                ell(
                    (s * (0.493 + 0.038 * sin(j)), 0.08, 0.387 + 0.083 * j),
                    0.012 + 0.003 * j,
                    ice,
                    n=8,
                    m=4,
                )
        box((0, 0.149, 0.296), (0.398, 0.223, 0.246), honey)
        for x in row(3, 0.154):
            h = 0.603 if x == 0 else 0.459
            cyl((x, 0.154, h / 2 + 0.076), 0.084, h - 0.141, cream)
            cyl((x, 0.154, h + 0.054), 0.096, 0.147, red, n=10, r2=0.009)
        box((0, 0.026, 0.267), (0.129, 0.021, 0.134), bark)
        disk((0, 0.024, 0.343), 0.066, 0.025, bark)
    socket("Strap_L", (-0.538, 0, 1.33))
    socket("Strap_R", (0.538, 0, 1.33))
    note(load="sloshing", fits="0001")


@group(
    "liquids",
    "goldfish_aquarium open_cistern lemonade_jug water_tote wine_cask hot_soup_cauldron paint_buckets fishbowl lava_lamp bath_tub",
)
def liquids(i, name):
    if i == 0:
        aquarium()
        return
    if i == 1:
        lathe(
            O,
            [(0.539, 0), (0.622, 0.054), (0.684, 0.948), (0.61, 0.962), (0.547, 0.153)],
            steel,
            24,
        )
        with part("Water", (0, 0, 0.79)):
            cyl((0, 0, 0.793), 0.607, 0.028, water)
        if detail("Cistern hoops, spigot and floating bucket"):
            for z in (0.196, 0.831):
                ring((0, 0, z), 0.618 + 0.069 * z, 0.043, iron)
            disk((0, -0.731, 0.263), 0.075, 0.294, brass)
            cyl((0, -0.859, 0.153), 0.052, 0.191, brass)
            with at((0.177, 0.054, 0.821), (0, 0.449, 0)):
                cyl(O, 0.137, 0.323, teal, r2=0.182)
                arc((0, 0, 0.174), 0.179, 0.014, iron)
    if i == 2:
        lathe(
            O,
            [
                (0.341, 0),
                (0.462, 0.132),
                (0.451, 0.729),
                (0.241, 0.896),
                (0.286, 1.137),
            ],
            glass,
            28,
        )
        cyl((0, 0, 0.361), 0.374, 0.69, lemon, r2=0.429)
        arc((0.411, 0, 0.524), 0.336, 0.066, teal, -P / 2, P / 2)
        if detail("Lemon slices, ice cubes and drinking straws"):
            for x, y in circle(6):
                ell((x * 0.286, 0.289 * y, 0.718), (0.083, 0.07, 0.079), ice, q=0.55)
            for s in sides:
                disk((s * 0.157, -0.407, 0.431), 0.132, 0.037, orange)
                disk((s * 0.157, -0.431, 0.431), 0.106, 0.023, cream)
                stick((s * 0.133, 0, 0.684), (s * 0.273, 0, 1.426), 0.023, red)
    if i == 3:
        pallet()
        box((0, 0, 0.649), (1.097, 0.884, 1.024), ice, 0.106, k=2)
        cyl((0, 0, 1.194), 0.149, 0.09, red)
        if detail("IBC metal cage, inspection marks and drain valve"):
            for s in sides:
                for z in row(4, 0.294):
                    box((0, s * 0.451, z + 0.636), (1.119, 0.033, 0.039), steel)
                    box((s * 0.553, 0, z + 0.636), (0.036, 0.947, 0.036), steel)
                for x in row(6, 0.22):
                    cyl((x, s * 0.451, 0.659), 0.017, 1.096, gun, n=8)
                for y in row(4, 0.297):
                    cyl((s * 0.554, y, 0.659), 0.017, 1.096, gun, n=8)
            disk((0, -0.49, 0.311), 0.083, 0.18, red)
            for z in row(5, 0.092):
                box((0.297, -0.447, 0.623 + z), (0.049, 0.041, 0.017), navy)
    if i == 4:
        with at((0, 0, 0.659), (P / 2, 0, 0)):
            barrel((0, 0, -0.793), bark, 0.612, 1.518)
        if detail("Cask cradle, brass tap and vineyard seal"):
            for x in sides:
                box(
                    (x * 0.417, 0, 0.136),
                    (0.266, 1.513, 0.233),
                    oak,
                    0.019,
                    (0, x * 0.521, 0),
                )
            disk((0, -0.849, 0.476), 0.053, 0.276, brass)
            cyl((0, -0.948, 0.414), 0.046, 0.169, brass)
            for x, y in ((0, 0), (-0.069, 0.103), (0.069, 0.106)):
                disk((x, -0.8, 0.702 + y), 0.067, 0.047, purple)
    if i == 5:
        lathe(
            O,
            [
                (0.331, 0),
                (0.63, 0.276),
                (0.671, 0.628),
                (0.54, 0.931),
                (0.611, 0.981),
                (0.498, 0.964),
                (0.491, 0.84),
            ],
            iron,
            28,
        )
        cyl((0, 0, 0.872), 0.513, 0.051, coral, n=24)
        for s in sides:
            ring((s * 0.622, 0, 0.707), 0.13, 0.037, gun, Y)
        if detail("Soup vegetables, wood ladle and three brass feet"):
            for x, y in circle(3):
                ell((x * 0.399, y * 0.399, 0.081), (0.089, 0.09, 0.144), brass)
            for j in range(19):
                ell(
                    (rng().uniform(-0.311, 0.311), rng().uniform(-0.3, 0.3), 0.91),
                    (0.067, 0.043, 0.03),
                    [green, lemon, orange][j % 3],
                    n=8,
                )
            stick((0.06, 0, 0.849), (0.623, 0, 1.467), 0.033, oak)
            ell((0.082, 0, 0.903), (0.134, 0.126, 0.064), wood)
    if i == 6:
        for j, (x, y, z) in enumerate(
            [
                (-0.251, -0.267, 0),
                (0.251, -0.267, 0),
                (-0.251, 0.267, 0),
                (0.251, 0.267, 0),
                (0, 0, 0.539),
            ]
        ):
            with at((x, y, z)):
                cyl((0, 0, 0.265), 0.226, 0.532, chrome)
                cyl((0, 0, 0.528), 0.218, 0.041, [red, gold, green, pink, aqua][j])
                if detail("Spilled paint, can labels and wire bails"):
                    arc((0, 0, 0.366), 0.241, 0.011, gun, P, T)
                    box((0, -0.221, 0.278), (0.286, 0.029, 0.21), ivory)
                    for x1 in row(3, 0.073):
                        ell(
                            (x1, -0.226, 0.467),
                            (0.039, 0.037, rng().uniform(0.071, 0.141)),
                            [red, gold, green, pink, aqua][j],
                        )
    if i == 7:
        lathe(
            O,
            [
                (0.329, 0),
                (0.559, 0.174),
                (0.677, 0.477),
                (0.634, 0.873),
                (0.384, 1.121),
                (0.421, 1.19),
                (0.381, 1.194),
                (0.351, 1.151),
            ],
            glass,
            28,
        )
        ell((0, 0, 0.449), (0.571, 0.571, 0.397), "T1dd0ef", n=24)
        ring((0, 0, 1.194), 0.409, 0.034, ice)
        if detail("Prize goldfish, aquarium gravel and green fern"):
            goldfish((0, -0.127, 0.578), 0.291, -0.122)
            for x, y in circle(12):
                ell((0.328 * x, 0.328 * y, 0.098), 0.086, cream, n=8)
            for j in range(4):
                leafbud((-0.289, 0.183, 0.138), 0.584, green, (1.16, 0, j * 1.59))
    if i == 8:
        lathe(O, [(0.397, 0), (0.276, 0.267), (0.374, 0.502)], indigo)
        lathe(O, [(0.373, 0.492), (0.179, 1.547), (0.169, 1.613)], glass)
        cyl((0, 0, 1.731), 0.178, 0.292, indigo, r2=0.131)
        if detail("Separated luminous wax blobs, trim rings and switch"):
            for j in range(6):
                p = (0.091 * cos(j * 2), 0.093 * sin(j * 2), 0.622 + j * 0.164)
                with part("Bubble_" + str(j), p):
                    ell(p, (0.118, 0.133, 0.161), ["Lff659b", "Lffa732"][j % 2])
            ring((0, 0, 0.495), 0.365, 0.031, brass)
            disk((0, -0.331, 0.132), 0.039, 0.076, red)
    if i == 9:
        with at(scale=(1.294, 0.791, 1)):
            lathe(
                O,
                [
                    (0.522, 0.156),
                    (0.686, 0.221),
                    (0.843, 0.654),
                    (0.813, 0.698),
                    (0.756, 0.72),
                    (0.656, 0.297),
                ],
                white,
                28,
            )
            cyl((0, 0, 0.577), 0.759, 0.041, water)
        if detail("Claw feet, curved faucet, foam and yellow bath duck"):
            for s in sides:
                for t in sides:
                    ell((s * 0.683, t * 0.368, 0.163), (0.103, 0.094, 0.173), brass)
            curl(
                [
                    (0.946, 0, 0.499),
                    (1.186, 0, 1.269),
                    (0.623, 0, 1.123),
                    (0.711, 0, 0.882),
                ],
                0.052,
                chrome,
            )
            for x, y in circle(12):
                ell((0.776 * x, 0.427 * y, 0.624), 0.097, white)
            ell((-0.23, 0, 0.699), (0.251, 0.189, 0.144), gold)
            ell((-0.113, -0.034, 0.864), 0.154, lemon)
            peeper((-0.052, -0.174, 0.896), 0.027)
            ell((0.005, -0.117, 0.831), (0.144, 0.112, 0.05), orange)


def rocket(p, h, c, s=0):
    with at(p, scale=h):
        cyl((0, 0, 0.361), 0.141, 0.712, c)
        cyl((0, 0, 0.852), 0.167, 0.297, red, r2=0.011)
        for j in range(4):
            with at(rot=(0, 0, T * j / 4)):
                poly(
                    [(0.079, 0.044), (0.227, -0.019), (0.192, 0.178), (0.129, 0.304)],
                    0,
                    0.027,
                    navy,
                    F,
                )
        for z in (0.332, 0.389):
            ring((0, 0, z), 0.138, 0.011, white)


def magnet(p, r):
    with at(p, scale=r):
        arc((0, 0, 0.84), 0.614, 0.231, red, P, T, F, 24, 16)
        for s in sides:
            cyl((s * 0.614, 0, 1.251), 0.231, 0.837, red, Z, 0.027, 20)
            cyl((s * 0.614, 0, 1.681), 0.235, 0.078, ivory)
            cyl((s * 0.614, 0, 1.903), 0.234, 0.386, chrome, Z, 0.051, 20)
        if detail(
            "Machined magnet shoe grooves, pine saddle, orange straps and warning arcs"
        ):
            box((0, 0, 0.029), (1.886, 0.959, 0.14), oak, 0.049)
            for s in sides:
                for j in range(3):
                    ring((s * 0.614, 0, 1.878 + 0.054 * j), 0.233, 0.006, steel, n=24)
                box(
                    (s * 0.641, 0, 0.277),
                    (0.36, 0.651, 0.427),
                    wood,
                    0.041,
                    (0, -s * 0.19, 0),
                )
                strap((s * 0.61, 0, 0.216), (0.113, 0.939, 0.502), orange)
                socket("Strap_" + ("L" if s < 0 else "R"), (s * 0.61, 0, 0.4))


@group(
    "hazardous",
    "festival_rockets giant_magnet pressure_bottles glowing_drum battery_rack buzz_saw_case hot_coals fireworks_wheel laboratory_flasks unstable_core steam_geyser cactus_cluster",
)
def hazardous(i, name):
    if i == 0:
        case((0, 0, 0.282), (1.399, 0.936, 0.528), red, False)
        for j, x in enumerate(row(4, 0.298)):
            for s in sides:
                rocket(
                    (x, s * 0.21, 0.373),
                    0.811 + 0.181 * (j % 2),
                    [red, sky, mint, gold][j],
                )
        if detail("Festival star seals, corner braces and transport straps"):
            star((0, -0.498, 0.288), 0.104, red)
            for s in sides:
                strap((s * 0.568, 0, 0.315), (0.072, 0.942, 0.579), gold)
    if i == 1:
        magnet(O, 0.795)
    if i == 2:
        for j, x in enumerate(row(4, 0.304)):
            cyl((x, 0, 0.571), 0.146, 1.142, [sky, orange, teal, red][j], b=0.099)
            cyl((x, 0, 1.184), 0.042, 0.16, brass)
        if detail("Bottle guards, valve wheels and pallet cage"):
            for x in row(4, 0.304):
                arc((x, 0, 1.19), 0.103, 0.023, iron)
                ring((x, 0, 1.251), 0.059, 0.011, gold)
            for z in (0.133, 0.77):
                box((0, 0, z), (1.253, 0.33, 0.065), gun)
            for s in sides:
                box((s * 0.607, 0, 0.476), (0.049, 0.112, 0.94), gun)
    if i == 3:
        cyl((0, 0, 0.504), 0.411, 1.016, gold)
        for z in row(4, 0.318):
            ring((0, 0, 0.514 + z), 0.419, 0.037, iron, n=24)
        if detail("Glossy luminous spill, bolt cap and warning diamond"):
            cyl((0, 0, 1.021), 0.402, 0.034, "L95ff37")
            for a in row(4, 0.248):
                ell(
                    (0.403 * sin(a), -0.403 * cos(a), 0.939),
                    (0.056, 0.064, 0.167 + abs(a) * 0.361),
                    "L9af444",
                )
            cyl((-0.181, 0.127, 1.051), 0.091, 0.104, gun)
            box((0, -0.427, 0.514), (0.234, 0.056, 0.234), ink, 0.015, (0, P / 4, 0))
            star((0, -0.474, 0.511), 0.074, lemon)
    if i == 4:
        box((0, 0, 0.074), (1.194, 0.814, 0.15), gun)
        for x in row(5, 0.216):
            box((x, 0, 0.446), (0.207, 0.768, 0.631), navy)
        if detail("Terminal posts, copper bars and lightning badge"):
            for x in row(5, 0.216):
                for s in sides:
                    cyl((x, s * 0.241, 0.784), 0.06, 0.108, red if s == 1 else ink)
            for s in sides:
                box((0, s * 0.241, 0.831), (1.029, 0.082, 0.045), copper)
            box((0, -0.398, 0.463), (0.471, 0.067, 0.276), lemon)
            with at((0, -0.444, 0.463)):
                poly(
                    [
                        (-0.066, -0.121),
                        (0.1, 0.043),
                        (0.024, 0.043),
                        (0.063, 0.121),
                        (-0.081, -0.028),
                        (-0.017, -0.028),
                    ],
                    0,
                    0.018,
                    ink,
                    F,
                )
    if i == 5:
        case((0, 0, 0.196), (1.344, 0.953, 0.382), wood, False)
        for j in range(5):
            y = (j - 2) * 0.158
            disk((0, y, 0.589), 0.538, 0.056, steel, n=24)
            disk((0, y, 0.589), 0.11, 0.072, iron)
            if detail("Individual saw teeth and center axle"):
                for k in range(24):
                    with at((0, y, 0.589), (0, k * T / 24, 0)):
                        box(
                            (0, 0, 0.543),
                            (0.098, 0.059, 0.083),
                            gun,
                            0.012,
                            (0, 0.472, 0),
                        )
        if detail("Individual saw teeth and center axle"):
            disk((0, 0, 0.589), 0.043, 0.964, brass)
    if i == 6:
        cyl((0, 0, 0.391), 0.411, 0.776, iron, r2=0.61)
        ring((0, 0, 0.761), 0.612, 0.061, gun)
        for j in range(19):
            a = j * 2.399
            r = sqrt(j) * 0.103
            ell(
                (r * cos(a), r * sin(a), 0.942 - 0.46 * r),
                (0.153, 0.159, 0.106),
                [coal, ink, "Lfa6521"][j % 3],
                n=8,
            )
        if detail("Furnace vents, carry rings and ember seams"):
            for x, y in circle(12):
                box((x * 0.522, y * 0.522, 0.446), (0.057, 0.057, 0.146), "Lff7520")
            for s in sides:
                ring((s * 0.628, 0, 0.579), 0.123, 0.026, brass, Y)
    if i == 7:
        box((0, 0, 0.074), (1.231, 0.719, 0.147), wood)
        box((0, 0.104, 0.839), (0.118, 0.14, 1.605), bark)
        with part("Wheel", (0, 0, 0.918)):
            ring((0, 0, 0.918), 0.65, 0.066, red, Y, 28)
            for x, z in circle(8):
                stick((0, 0, 0.918), (0.646 * x, 0, 0.918 + 0.646 * z), 0.027, wood)
                if detail("Radial fountain tubes, star hub and twin winding"):
                    stick(
                        (0.602 * x - 0.162 * z, 0, 0.918 + 0.602 * z + 0.162 * x),
                        (0.602 * x + 0.162 * z, 0, 0.918 + 0.602 * z - 0.162 * x),
                        0.056,
                        gold,
                    )
            if detail("Radial fountain tubes, star hub and twin winding"):
                star((0, -0.063, 0.918), 0.208, lemon)
                ring((0, 0, 0.918), 0.356, 0.017, teal, Y)
    if i == 8:
        box((0, 0, 0.064), (1.349, 0.675, 0.129), gun)
        for j, x in enumerate(row(3, 0.438)):
            cyl((x, 0, 0.387), 0.21, 0.563, [teal, purple, lime][j], r2=0.064)
            cyl((x, 0, 0.737), 0.066, 0.259, glass)
            if detail("Graduation marks, protective frame and flask stoppers"):
                cyl((x, 0, 0.898), 0.068, 0.125, oak)
                for k in range(4):
                    box(
                        (x, -0.181 + k * 0.021, 0.239 + k * 0.086),
                        (0.104, 0.017, 0.024),
                        white,
                    )
        if detail("Graduation marks, protective frame and flask stoppers"):
            for s in sides:
                tube(
                    [
                        (s * 0.618, -0.26, 0.102),
                        (s * 0.618, -0.26, 0.749),
                        (s * 0.618, 0.26, 0.749),
                        (s * 0.618, 0.26, 0.104),
                    ],
                    0.036,
                    gun,
                )
    if i == 9:
        cyl((0, 0, 0.099), 0.576, 0.201, navy)
        ell((0, 0, 0.791), 0.433, "L87f1fa", n=18)
        for a in (0, 0.9, 1.8):
            ring((0, 0, 0.791), 0.632, 0.051, gun, (sin(a), cos(a), 0.324), 28)
        if detail("Orbiting insulator pods and luminous core grooves"):
            for x, y in circle(8):
                ell((x * 0.614, y * 0.614, 0.798), 0.091, orange)
                ring((0, 0, 0.791), 0.441, 0.014, teal, (x, y, 1))
    if i == 10:
        lathe(
            O,
            [
                (0.516, 0),
                (0.597, 0.213),
                (0.287, 0.472),
                (0.19, 0.698),
                (0.178, 0.831),
                (0.25, 0.917),
            ],
            copper,
            24,
        )
        for s in sides:
            tube(
                [
                    (s * 0.448, 0, 0.233),
                    (s * 0.627, 0, 0.493),
                    (s * 0.511, 0, 0.777),
                    (s * 0.183, 0, 0.681),
                ],
                0.063,
                brass,
            )
        if detail("Vent head, gauge, relief handle and collar"):
            cyl((0, 0, 0.982), 0.263, 0.101, gun)
            gauge((0, -0.471, 0.373), 0.164)
            ring((0, 0, 0.186), 0.566, 0.046, iron)
            cyl((0, 0, 1.119), 0.043, 0.199, steel)
            cyl((0, 0, 1.197), 0.049, 0.427, red, X)
    if i == 11:
        pot(O, 0.411, 0.592)
        for x, z, r in [
            (0, 1.698, 0.187),
            (-0.264, 1.15, 0.121),
            (0.242, 1.306, 0.116),
        ]:
            capsule((x, 0, 0.579), (x, 0, z), r, green, n=16)
            if detail("Tapered spines and prickly pear blossoms"):
                for a, b in circle(7):
                    for h in row(4, (z - 0.67) / 4):
                        stick(
                            (x + a * r * 0.94, b * r * 0.94, (0.679 + z) / 2 + h),
                            (
                                x + a * (r + 0.069),
                                b * (r + 0.059),
                                (0.69 + z) / 2 + h + 0.044,
                            ),
                            0.014,
                            cream,
                            0.002,
                            6,
                        )
                flower((x, 0, z + r), 0.136, pink)


def skiff(p, length, c=sky, deck=True):
    """Six-sided boat stations with tapered keel and deck."""
    with at(p, scale=length):
        vs = []
        fs = []
        sections = [
            (-0.526, 0.012, 0.036, 0.261),
            (-0.398, 0.116, 0.016, 0.218),
            (-0.19, 0.169, 0, 0.176),
            (0.17, 0.178, 0, 0.157),
            (0.439, 0.155, 0.024, 0.176),
            (0.49, 0.142, 0.059, 0.179),
        ]
        for j, (y, x, z, t) in enumerate(sections):
            vs.extend(
                [
                    (0, y, z),
                    (x * 0.676, y, z + 0.026),
                    (x, y, t),
                    (-x, y, t),
                    (-x * 0.676, y, z + 0.026),
                ]
            )
            if j:
                for k in range(5):
                    a = j * 5 + k
                    b = j * 5 + (k + 1) % 5
                    if deck or k != 2:
                        fs.append((a - 5, a, b, b - 5))
        fs.extend([(0, 1, 2, 3, 4), (29, 28, 27, 26, 25)])
        facet(vs, fs, c)
        for s in sides:
            tube([(x * s, y, t) for y, x, z, t in sections], 0.012, ivory, 6)


def bigbell(p, r, c=brass):
    with at(p, scale=r):
        lathe(
            O,
            [
                (1, 0.053),
                (0.986, 0.166),
                (0.866, 0.221),
                (0.647, 0.536),
                (0.533, 1.136),
                (0.464, 1.298),
                (0.264, 1.443),
                (0.189, 1.444),
                (0.313, 1.291),
                (0.446, 1.153),
                (0.587, 0.472),
                (0.921, 0.049),
            ],
            c,
            32,
            cap=False,
            closed=True,
        )
        ring((0, 0, 1.553), 0.149, 0.061, gun, Y)
        cyl((0, 0, 0.646), 0.048, 1.282, gun)
        ell((0, 0, 0.043), 0.135, iron)


def tent_roof(p, w, d, h, c):
    with at(p):
        poly([(-w / 2, 0), (w / 2, 0), (0, h)], 0, d, c, F)


def duck(p, r):
    with at(p, scale=r):
        ell((0, 0, 0.67), (0.945, 1.269, 0.731), gold, n=20)
        ell((0, -0.697, 1.562), 0.731, lemon, n=20)
        for s in sides:
            peeper((s * 0.437, -1.253, 1.69), 0.113)
            ell(
                (s * 0.857, 0.031, 0.736),
                (0.251, 0.827, 0.418),
                lemon,
                (0.165, 0, 0),
                n=16,
            )
        ell((0, -1.435, 1.383), (0.57, 0.589, 0.179), orange, n=16)


@group(
    "oversized",
    "fishing_boat garden_shed marble_column park_fountain windmill_sails lighthouse_cap whale_sculpture water_tower observatory_dome dinosaur_skull fairground_horse rail_car ice_statue radio_dish stone_lion",
)
def oversize(i, name):
    if i == 0:
        skiff(O, 5.208, red)
        box((0, 0, 1.29), (1.282, 1.766, 0.942), ivory)
        box((0, 0, 1.813), (1.526, 1.915, 0.126), teal)
        if detail("Wheelhouse windows, trawling mast, life rings and handrails"):
            for s in sides:
                box((s * 0.312, -0.89, 1.483), (0.532, 0.051, 0.362), pane)
                for y in row(3, 0.524):
                    box((s * 0.649, y, 1.496), (0.048, 0.449, 0.327), pane)
                ring((s * 0.734, 0.365, 1.174), 0.254, 0.065, orange, X)
                for y in row(4, 0.863):
                    cyl((s * 0.824, 0.493 + y, 1.046), 0.029, 0.486, chrome)
                cyl((s * 0.824, 0.491, 1.26), 0.021, 2.736, chrome, Y)
            cyl((0, 0.409, 2.346), 0.052, 1.233, wood)
            beam((-0.969, 0.409, 2.6), (0.969, 0.409, 2.6), 0.061, wood)
    if i == 1:
        box((0, 0, 1.071), (2.219, 2.963, 2.127), green)
        tent_roof((0, 0, 2.093), 2.616, 3.276, 0.713, bark)
        box((0, -1.489, 0.891), (0.859, 0.107, 1.758), wood)
        if detail("Garden door battens, side shutters and chimney pot"):
            for s in sides:
                box((s * 1.12, 0, 1.146), (0.063, 0.873, 0.781), cream)
                box((s * 1.145, 0, 1.146), (0.074, 0.681, 0.664), pane)
                box((s * 1.198, 0, 1.146), (0.063, 0.066, 0.641), ivory)
                box((0, -1.552, 0.882 + s * 0.654), (0.849, 0.061, 0.142), oak)
                box(
                    (s * 0.642, 0, 2.472),
                    (1.554, 3.309, 0.118),
                    clay,
                    0.034,
                    (0, s * 0.498, 0),
                )
            beam((-0.362, -1.562, 0.192), (0.396, -1.562, 1.527), 0.119, oak)
            cyl((0.749, 0.761, 2.733), 0.147, 0.771, gun)
    if i == 2:
        cyl((0, 0, 1.838), 0.529, 3.251, cream, r2=0.411, n=24)
        for z in (0.136, 3.551):
            box((0, 0, z), (1.424, 1.424, 0.255), ivory)
        if detail("Doric fluting, molding rings and upper scrolls"):
            for x, y in circle(16):
                stick(
                    (0.516 * x, 0.516 * y, 0.311),
                    (0.413 * x, 0.413 * y, 3.302),
                    0.064,
                    ivory,
                    0.047,
                )
            for z in (0.317, 0.442, 3.311, 3.416):
                cyl((0, 0, z), 0.641, 0.096, sand)
            for s in sides:
                cyl((s * 0.519, 0, 3.378), 0.172, 1.313, ivory, Y)
    if i == 3:
        lathe(
            O,
            [
                (0.842, 0),
                (0.878, 0.214),
                (0.412, 0.316),
                (0.633, 0.466),
                (1.411, 0.617),
                (1.557, 0.938),
                (1.451, 0.998),
                (1.193, 0.809),
                (0.271, 0.761),
                (0.22, 1.493),
                (0.733, 1.638),
                (0.855, 1.846),
                (0.749, 1.822),
                (0.279, 1.679),
                (0.137, 2.089),
            ],
            stone,
            28,
        )
        if detail("Scalloped rim, carved rosettes and pineapple finial"):
            for j in range(12):
                with at(rot=(0, 0, j * T / 12)):
                    flower((0, -1.513, 0.859), 0.164, cream, honey, 6, (1.176, 0, 0))
            for u, v in circle(14):
                ell((u * 0.788, v * 0.788, 1.82), 0.088, cream)
            ell((0, 0, 2.182), (0.216, 0.216, 0.343), honey)
            for j in range(6):
                leafbud((0, 0, 2.39), 0.329, green, (0.761, 0, j * 1.047))
    if i == 4:
        disk(O, 0.343, 0.616, iron)
        for j in range(4):
            with at(rot=(0, P * 0.135 + j * P / 2, 0)):
                box((0, 0, 1.71), (0.178, 0.226, 3.315), wood)
                box((0.362, 0.028, 2.165), (0.731, 0.094, 2.363), cream)
                if detail("Wood sail ribs, red tips and bronze boss"):
                    for z in row(7, 0.371):
                        box((0.338, -0.072, 2.184 + z), (0.809, 0.075, 0.075), oak)
                    box((0.329, -0.092, 3.297), (0.827, 0.099, 0.18), red)
        if detail("Wood sail ribs, red tips and bronze boss"):
            disk((0, -0.317, 0), 0.221, 0.199, brass)
    if i == 5:
        cyl((0, 0, 0.103), 1.169, 0.227, red)
        cyl((0, 0, 0.983), 0.891, 1.669, glass, n=12)
        cyl((0, 0, 1.849), 1.054, 0.619, red, r2=0.196)
        cyl((0, 0, 0.873), 0.431, 1.036, lamp)
        if detail("Lantern mullions, Fresnel rings and gallery rail"):
            for x, y in circle(12):
                cyl((x * 0.868, y * 0.868, 0.938), 0.044, 1.479, iron)
                cyl((x * 1.114, y * 1.114, 0.471), 0.031, 0.541, iron)
            for z in row(7, 0.127):
                ring((0, 0, z + 0.873), 0.433, 0.044, lemon)
            ring((0, 0, 0.738), 1.116, 0.037, iron)
    if i == 6:
        ell(O, (1.028, 1.968, 0.861), teal, n=20)
        ell((0, -0.258, -0.337), (0.937, 1.621, 0.573), ice, n=20)
        for s in sides:
            ell(
                (s * 0.61, 1.859, 0.406),
                (0.974, 0.52, 0.156),
                teal,
                (0.463, -s * 0.31, 0.147 * s),
            )
            ell(
                (s * 0.974, -0.33, -0.266),
                (0.522, 0.388, 0.141),
                blue,
                (0, s * 0.452, -s * 0.351),
            )
        if detail("Flipper grooves, eyes, smile and blowhole spray"):
            for s in sides:
                peeper((s * 0.601, -1.484, 0.079), 0.104)
                curl(
                    [
                        (0, -1.921, -0.146),
                        (s * 0.497, -1.828, -0.209),
                        (s * 0.646, -1.496, -0.093),
                    ],
                    0.026,
                    navy,
                )
                curl(
                    [
                        (0, -0.417, 0.738),
                        (0, -0.409, 1.619),
                        (s * 0.457, -0.529, 1.658),
                        (s * 0.697, -0.539, 1.192),
                    ],
                    0.065,
                    sky,
                )
    if i == 7:
        cyl((0, 0, 2.549), 1.133, 1.746, oak, n=20)
        cyl((0, 0, 3.66), 1.323, 0.536, red, r2=0.067)
        for x, y in circle(6):
            cyl((x * 0.887, y * 0.887, 0.922), 0.109, 1.844, bark)
        if detail("Barrel hoops, crossed trestles and service ladder"):
            for z in row(4, 0.473):
                ring((0, 0, 2.526 + z), 1.141, 0.052, gun)
            for j in range(6):
                a = j * T / 6
                b = (j + 1) * T / 6
                beam(
                    (0.887 * cos(a), 0.887 * sin(a), 0.164),
                    (0.887 * cos(b), 0.887 * sin(b), 1.682),
                    0.082,
                    wood,
                )
            for s in sides:
                cyl((s * 0.216, -1.161, 1.678), 0.042, 3.336, iron)
            for z in row(12, 0.261):
                cyl((0, -1.161, 1.692 + z), 0.03, 0.471, steel, X)
    if i == 8:
        cyl((0, 0, 0.341), 1.431, 0.692, ivory, n=32)
        lathe(
            O,
            [
                (1.437, 0.624),
                (1.395, 0.974),
                (1.182, 1.43),
                (0.868, 1.775),
                (0.432, 2.01),
                (0.147, 2.086),
            ],
            ice,
            32,
        )
        if detail("Observation slit, sliding seams and telescope barrel"):
            for x in row(2, 0.625):
                arc((x, 0, 0.63), 1.393, 0.066, gun, P * 0.5, P * 1.5, X)
            cyl((0, -1.215, 1.597), 0.267, 1.262, navy, (0, 0.81, -0.591))
            disk((0, -1.761, 1.996), 0.229, 0.071, aqua, (0, 0.81, -0.591))
            ring((0, 0, 0.647), 1.429, 0.064, steel, n=32)
    if i == 9:
        ell((0, 0.539, 1.173), (0.847, 0.968, 1.071), sand, n=16, q=0.851)
        ell((0, -0.739, 1.083), (0.684, 1.237, 0.416), ivory, n=20, q=0.732)
        ell((0, -0.496, 0.194), (0.586, 1.415, 0.154), cream, n=16, q=0.76)
        for s in sides:
            ell((s * 0.616, 0.212, 1.468), (0.327, 0.455, 0.438), choc)
        if detail("Interlocking carved teeth, nostrils and eye sockets"):
            for s in sides:
                ell((s * 0.486, -1.583, 1.136), (0.166, 0.19, 0.11), umber)
                ring((s * 0.859, 0.237, 1.469), 0.404, 0.083, cream, X)
                for j in range(9):
                    x = (0.412 + 0.143 * j / 9) * s
                    cyl(
                        (x, -1.628 + j * 0.192, 0.631),
                        0.011,
                        0.366,
                        white,
                        n=8,
                        r2=0.111,
                    )
                    cyl(
                        (x, -1.529 + j * 0.176, 0.343),
                        0.084,
                        0.271,
                        ivory,
                        n=8,
                        r2=0.006,
                    )
    if i == 10:
        ell((0, 0, 1.042), (0.43, 0.918, 0.471), ivory)
        capsule((0, -0.561, 1.31), (0, -0.89, 1.967), 0.321, ivory, 0.246)
        ell((0, -1.069, 1.937), (0.329, 0.539, 0.302), ivory, (-0.347, 0, 0))
        for s in sides:
            for t in sides:
                capsule(
                    (s * 0.249, t * 0.506, 0.923),
                    (s * 0.249, t * 0.879, 0.296),
                    0.123,
                    cream,
                    0.077,
                )
        cyl((0, 0, 1.351), 0.059, 2.701, brass)
        if detail("Saddle blanket, mane, tail, eyes, ears and carved hooves"):
            box((0, 0.052, 1.427), (0.937, 0.669, 0.127), red, 0.061)
            for s in sides:
                peeper((s * 0.281, -1.186, 2.001), 0.069)
                ell((s * 0.141, -0.916, 2.234), (0.071, 0.128, 0.187), white)
                for t in sides:
                    cyl((s * 0.253, t * 0.916, 0.239), 0.115, 0.152, gun)
            for j in range(6):
                ell(
                    (0, -0.611 + j * 0.081, 2.113 - 0.097 * j),
                    (0.167, 0.157, 0.164),
                    pink,
                )
            curl(
                [
                    (0, 0.791, 1.064),
                    (0, 1.157, 1.633),
                    (0.05, 1.278, 0.441),
                    (0.031, 1.511, 0.704),
                ],
                0.119,
                rose,
            )
    if i == 11:
        box((0, 0, 1.219), (1.915, 4.526, 1.462), red, 0.076)
        box((0, 0, 2.028), (2.112, 4.811, 0.263), ivory, 0.123, k=2)
        for y in row(2, 2.801):
            cyl((0, y, 0.413), 0.416, 1.819, gun, X)
        if detail("Carriage windows, stripe livery, couplers and wheel bosses"):
            for s in sides:
                for y in row(6, 0.686):
                    box((s * 0.962, y, 1.517), (0.086, 0.551, 0.632), pane, 0.039)
                box((s * 0.964, 0, 1.011), (0.082, 4.488, 0.114), gold)
                box((0, s * 2.262, 1.35), (1.491, 0.063, 0.617), pane)
                disk((0, s * 2.398, 0.637), 0.103, 0.383, iron)
                for y in row(2, 2.801):
                    cyl((s * 0.942, y, 0.41), 0.21, 0.13, steel, X)
    if i == 12:
        cyl((0, 0, 0.136), 0.915, 0.246, ice, n=8)
        ell((0, 0.146, 0.579), (0.473, 0.816, 0.421), aqua, n=12)
        curl(
            [
                (0, -0.37, 0.691),
                (0, -1.383, 1.634),
                (0, 0.041, 1.486),
                (0, -0.687, 2.062),
            ],
            0.166,
            ice,
        )
        ell((0, -0.776, 2.009), (0.193, 0.292, 0.177), ice)
        if detail("Carved swan wing feathers, beak and crystalline plinth facets"):
            for s in sides:
                for j in range(6):
                    ell(
                        (s * (0.369 + 0.049 * j), 0.434, 0.659 + 0.137 * j),
                        (0.094, 0.626 - 0.046 * j, 0.131),
                        ice,
                        (0.549 + j * 0.046, 0, 0),
                    )
                peeper((s * 0.161, -0.859, 2.056), 0.031)
            stick((0, -0.991, 1.99), (0, -1.319, 1.933), 0.123, teal, 0.022)
            for x, y in circle(8):
                cyl((0.76 * x, 0.76 * y, 0.411), 0.114, 0.366, ice, r2=0.016, n=5)
    if i == 13:
        cyl((0, 0, 0.124), 0.892, 0.242, iron)
        cyl((0, 0, 0.841), 0.196, 1.443, steel)
        with part("Elevation", (0, 0, 1.661)), at((0, 0, 1.664), (0.889, 0, 0)):
            lathe(
                O,
                [
                    (0.123, -0.151),
                    (0.89, 0.034),
                    (1.26, 0.334),
                    (1.524, 0.673),
                    (1.478, 0.726),
                    (1.236, 0.426),
                    (0.837, 0.126),
                    (0.113, -0.04),
                ],
                ivory,
                32,
            )
            if detail("Signal receiver, feedhorn truss and panel rim"):
                for x, y in circle(3):
                    stick((x * 1.42, y * 1.42, 0.641), (0, 0, 1.703), 0.039, steel)
                cyl((0, 0, 1.726), 0.151, 0.249, red)
                ring((0, 0, 0.701), 1.503, 0.057, gun, n=32)
    if i == 14:
        box((0, 0, 0.174), (1.623, 2.044, 0.344), stone)
        ell((0, 0.228, 1.049), (0.656, 0.753, 0.891), sand)
        ell((0, -0.373, 1.893), (0.643, 0.712, 0.719), cream)
        for s in sides:
            ell((s * 0.43, -0.408, 0.854), (0.221, 0.239, 0.723), cream)
            ell((s * 0.439, -0.675, 0.459), (0.32, 0.469, 0.207), sand)
        if detail("Scalloped stone mane, brow, paws, muzzle and ring"):
            for x, y in circle(13):
                ell((0.653 * x, -0.376, 1.946 + 0.71 * y), (0.227, 0.293, 0.281), stone)
            for s in sides:
                ell((s * 0.199, -0.994, 1.771), (0.245, 0.191, 0.206), ivory)
                ell((s * 0.246, -1.012, 2.088), (0.103, 0.046, 0.059), umber)
                for x in row(3, 0.154):
                    ell((x + s * 0.437, -0.989, 0.432), (0.108, 0.18, 0.177), cream)
            ell((0, -1.149, 1.864), (0.151, 0.101, 0.11), bark)
            ring((0, -1.149, 1.519), 0.253, 0.041, brass, Y)


def gem(p, r, c):
    with at(p, scale=r):
        lathe(
            O,
            [(0.011, -0.661), (0.991, 0.138), (1, 0.229), (0.591, 0.632)],
            c,
            9,
            flat=True,
        )


def harp(p, h, c):
    with at(p, scale=h):
        box((0, 0, 0.061), (0.707, 0.196, 0.122), c)
        beam((0.276, 0, 0.088), (-0.208, 0, 0.829), 0.074, wood)
        cyl((0.299, 0, 0.53), 0.044, 0.863, c)
        curl(
            [
                (-0.226, 0, 0.84),
                (0.014, 0, 0.676),
                (0.091, 0, 1.106),
                (0.309, 0, 0.944),
            ],
            0.052,
            c,
        )
        for j in range(12):
            stick(
                (-0.147 + 0.039 * j, 0, 0.736 - 0.061 * j),
                (-0.147 + 0.039 * j, 0, 0.788 + j * 0.015),
                0.005,
                gilt,
                n=5,
            )


def chest(p, w, c=wood):
    with at(p, scale=w):
        box((0, 0, 0.242), (1, 0.679, 0.479), c, 0.054)
        cyl((0, 0, 0.466), 0.347, 0.998, c, X, 0.038, 20)
        for s in sides:
            box((s * 0.378, 0, 0.243), (0.084, 0.719, 0.446), bark)
            arc((s * 0.377, 0, 0.466), 0.347, 0.044, brass, -P / 2, P / 2, X)
        box((0, -0.346, 0.448), (0.174, 0.052, 0.218), gilt)
        keyhole((0, -0.378, 0.449), 0.094)


@group(
    "valuables",
    "bullion_stack royal_harp gallery_canvas treasure_chest pearl_necklace sapphire_ring vintage_cello ceremonial_gong glass_slipper silk_bolts",
)
def valuable(i, name):
    if i == 0:
        box((0, 0, 0.041), (1.247, 0.969, 0.081), bark)
        for j in range(4):
            for x in row(4 - j, 0.292):
                for y in row(2, 0.431):
                    box(
                        (x, y, 0.155 + 0.142 * j),
                        (0.286, 0.419, 0.137),
                        gilt,
                        0.034,
                        k=2,
                    )
                    if detail("Embossed mint marks, serial bars and felt base"):
                        star((x, y, 0.227), 0.06, brass, axis=Z)
                        for t in sides:
                            box((x, y + t * 0.132, 0.224), (0.112, 0.037, 0.011), brass)
        if detail("Embossed mint marks, serial bars and felt base"):
            box((0, 0, 0), (1.183, 0.889, 0.044), wine)
    if i == 1:
        harp(O, 1.713, brass)
        if detail("Ionic top scroll, foot block and pearl soundboard pins"):
            ring((0.513, 0, 1.677), 0.087, 0.033, gilt, Y)
            box((0.517, 0, 0.253), (0.148, 0.175, 0.271), gold)
            for j in range(12):
                ell((-0.252 + 0.067 * j, -0.063, 1.261 - j * 0.104), 0.014, ivory, n=8)
    if i == 2:
        box((0, 0, 0.794), (2.188, 0.187, 1.588), brass)
        box((0, -0.101, 0.794), (1.912, 0.049, 1.314), sky)
        if detail("Layered mountain landscape, sun and corner rosettes"):
            disk((0.526, -0.133, 1.137), 0.192, 0.024, lemon)
            poly(
                [
                    (-0.946, 0.15),
                    (0.952, 0.15),
                    (0.952, 0.607),
                    (0.303, 1.018),
                    (-0.164, 0.613),
                    (-0.615, 1.196),
                    (-0.947, 0.654),
                ],
                0.146,
                0.017,
                indigo,
                F,
            )
            poly(
                [
                    (-0.949, 0.15),
                    (0.948, 0.15),
                    (0.948, 0.353),
                    (0.281, 0.648),
                    (-0.268, 0.351),
                    (-0.949, 0.56),
                ],
                0.172,
                0.023,
                leaf,
                F,
            )
            for s in sides:
                for t in sides:
                    flower(
                        (s * 0.979, -0.096, 0.795 + t * 0.676),
                        0.103,
                        gilt,
                        brass,
                        6,
                        (P / 2, 0, 0),
                    )
    if i == 3:
        chest(O, 1.037)
        if detail("Lid slats, ornamental hardware and inset ruby studs"):
            for j in range(6):
                a = j * P / 5
                cyl((0, 0.358 * cos(a), 0.488 + 0.357 * sin(a)), 0.016, 1.035, honey, X)
            for s in sides:
                ring((s * 0.546, 0, 0.429), 0.109, 0.027, gilt, X)
                for t in sides:
                    ell((s * 0.396, -0.369, 0.261 + t * 0.139), 0.042, red)
    if i == 4:
        box((0, 0, 0.102), (1.187, 0.872, 0.198), wine, 0.076, k=2)
        ell((0, 0, 0.726), (0.491, 0.329, 0.712), indigo, q=0.788)
        cyl((0, 0, 1.243), 0.238, 0.461, navy)
        if detail("Draped pearl string with central faceted pendant"):
            for j in range(23):
                t = (j - 11) / 11
                ell(
                    (0.361 * t, -0.318 + 0.079 * abs(t), 0.694 + 0.507 * t * t),
                    0.041,
                    ivory,
                    n=10,
                )
            with at((0, -0.361, 0.565), (P * 0.5, 0, 0)):
                gem(O, 0.148, aqua)
    if i == 5:
        box((0, 0, 0.135), (0.98, 0.861, 0.266), navy, 0.094, k=2)
        ring((0, 0, 0.492), 0.309, 0.068, gilt, Y, 32)
        gem((0, 0, 0.91), 0.297, blue)
        if detail("Prong basket, shoulder diamonds and velvet ring slot"):
            for x, y in circle(6):
                stick(
                    (x * 0.109, y * 0.109, 0.742),
                    (x * 0.271, y * 0.271, 0.957),
                    0.019,
                    gilt,
                )
            for s in sides:
                gem((s * 0.244, 0, 0.732), 0.079, ice)
            box((0, 0, 0.266), (0.661, 0.133, 0.031), ink)
    if i == 6:
        for z, w in ((0.414, 0.342), (0.826, 0.266)):
            ell((0, 0, z), (w, 0.173, w * 0.886), wood, n=18)
        box((0, 0, 0.611), (0.328, 0.298, 0.398), wood, 0.089, k=2)
        box((0, -0.117, 1.218), (0.113, 0.136, 0.831), bark)
        cyl((0, 0, 0.166), 0.013, 0.353, iron)
        if detail("Four strings, tuning pegs, curled f holes, bridge and scroll"):
            for x in row(4, 0.025):
                stick((x, -0.198, 0.281), (x, -0.198, 1.581), 0.005, cream, n=5)
            box((0, -0.173, 0.521), (0.194, 0.057, 0.038), honey)
            for s in sides:
                curl(
                    [
                        (s * 0.181, -0.157, 0.418),
                        (s * 0.092, -0.156, 0.467),
                        (s * 0.184, -0.143, 0.632),
                        (s * 0.092, -0.139, 0.643),
                    ],
                    0.014,
                    choc,
                )
                for z in (1.409, 1.538):
                    ell((s * 0.086, -0.123, z), (0.065, 0.041, 0.03), ink)
            ring((0, -0.097, 1.701), 0.072, 0.025, wood, Y)
    if i == 7:
        for s in sides:
            box((s * 0.77, 0, 0.894), (0.124, 0.132, 1.782), wine)
        box((0, 0, 1.744), (1.925, 0.188, 0.158), red)
        disk((0, 0, 0.924), 0.681, 0.17, brass, n=36)
        disk((0, -0.102, 0.924), 0.179, 0.07, ink)
        if detail("Hanging cords, concentric bronze rings and padded gong beater"):
            for r in (0.313, 0.521, 0.653):
                ring((0, -0.089, 0.924), r, 0.016, gilt, Y, 32)
            for s in sides:
                stick((s * 0.361, 0, 1.483), (s * 0.414, 0, 1.711), 0.024, sand)
            stick((-0.761, -0.211, 0), (-0.476, -0.218, 0.829), 0.039, wood)
            ell((-0.476, -0.218, 0.829), 0.115, ivory)
    if i == 8:
        box((0, 0, 0.116), (0.639, 1.163, 0.232), rose, 0.104, k=2)
        ell((0, -0.289, 0.344), (0.235, 0.323, 0.141), ice)
        box((0, 0.109, 0.444), (0.344, 0.808, 0.077), aqua, 0.035, (0.444, 0, 0))
        cyl((0, 0.469, 0.446), 0.034, 0.426, chrome, r2=0.083)
        if detail("Crystal bow, ankle strap and gilt heel piping"):
            ring((0, 0.41, 0.747), 0.182, 0.032, ice)
            for s in sides:
                ell((s * 0.111, -0.286, 0.509), (0.14, 0.054, 0.079), blue)
            gem((0, -0.286, 0.558), 0.066, white)
    if i == 9:
        for j in range(3):
            for y in row(3 - j, 0.348):
                z = 0.186 + 0.301 * j
                cyl((0, y, z), 0.184, 1.463, [pink, teal, gold][j], X)
                if detail("Brocade rings and hollow wooden cores"):
                    cyl((0, y, z), 0.06, 1.547, honey, X)
                    for s in sides:
                        ring((s * 0.626, y, z), 0.181, 0.019, gilt, X)
                        ring((s * 0.575, y, z), 0.181, 0.012, cream, X)


@group(
    "science",
    "telescope research_rover robot_helper lab_centrifuge microscope cryo_pod weather_balloon gravity_coil seismic_array vacuum_chamber",
)
def science(i, name):
    if i == 0:
        for x, y in circle(3):
            stick((x * 0.636, y * 0.636, 0), (0, 0, 1.392), 0.041, wood, 0.072)
        with part("Tube", (0, 0, 1.466)), at((0, 0, 1.466), (-0.471, 0, 0)):
            disk(O, 0.176, 1.883, ivory)
            if detail("Finder scope, sliding focus sleeve and brass objective lens"):
                disk((0, -0.827, 0), 0.193, 0.391, brass)
                disk((0, -1.029, 0), 0.155, 0.045, teal)
                disk((0, 1.069, 0), 0.089, 0.299, gun)
                disk((0, 0.377, 0.198), 0.046, 0.584, red)
        cyl((0, 0, 1.313), 0.154, 0.343, gun)
    if i == 1:
        box((0, 0, 0.511), (1.158, 1.494, 0.526), ivory, 0.077)
        for s in sides:
            for y in row(3, 0.649):
                cyl((s * 0.639, y, 0.276), 0.269, 0.231, rubber, X)
                cyl((s * 0.75, y, 0.276), 0.168, 0.099, orange, X)
        cyl((0, -0.403, 0.994), 0.052, 0.541, iron)
        box((0, -0.407, 1.264), (0.533, 0.186, 0.184), white)
        if detail("Stereo cameras, solar wings and telemetry mast"):
            for s in sides:
                disk((s * 0.135, -0.509, 1.26), 0.077, 0.097, eye)
                box(
                    (s * 0.75, 0.187, 0.782),
                    (0.634, 0.955, 0.076),
                    indigo,
                    0.027,
                    (0, -s * 0.27, 0),
                )
                for z in row(5, 0.176):
                    box(
                        (s * 0.75, 0.187 + z, 0.819),
                        (0.621, 0.026, 0.012),
                        ice,
                        0.005,
                        (0, -s * 0.27, 0),
                    )
            cyl((0, 0.491, 1.139), 0.017, 0.856, steel)
            ell((0, 0.491, 1.566), 0.071, red)
    if i == 2:
        box((0, 0, 0.598), (0.609, 0.446, 0.537), aqua, 0.141, k=3)
        with part("Head", (0, 0, 0.852)):
            box((0, 0, 1.126), (0.816, 0.613, 0.553), white, 0.184, k=3)
            box((0, -0.266, 1.154), (0.629, 0.14, 0.364), ink, 0.061, k=2)
            for s in sides:
                disk((s * 0.139, -0.332, 1.16), 0.071, 0.039, "L72ffec")
        for s in sides:
            capsule((s * 0.341, 0, 0.761), (s * 0.459, -0.105, 0.448), 0.104, gun)
            box((s * 0.164, -0.035, 0.201), (0.258, 0.426, 0.311), ivory, 0.108, k=2)
        if detail("Antenna, articulated claw fingers and charge indicator bar"):
            cyl((0, 0, 1.49), 0.023, 0.216, chrome)
            ell((0, 0, 1.625), 0.063, red)
            for s in sides:
                arc((s * 0.453, -0.096, 0.334), 0.113, 0.044, steel, -0.538, P + 0.529)
            for x in row(4, 0.081):
                box((x, -0.227, 0.633), (0.056, 0.031, 0.104), lemon)
    if i == 3:
        box((0, 0, 0.254), (0.951, 0.907, 0.508), white, 0.108, k=2)
        cyl((0, 0, 0.528), 0.39, 0.138, navy)
        with part("Rotor", (0, 0, 0.591)):
            for x, y in circle(8):
                cyl((x * 0.244, y * 0.244, 0.614), 0.061, 0.206, ice)
        if detail("Transparent molded lid, tube caps and twin dials"):
            cyl((0, 0, 0.717), 0.417, 0.303, glass, b=0.065, n=24)
            for j, (x, y) in enumerate(circle(8)):
                cyl(
                    (x * 0.244, y * 0.244, 0.722),
                    0.061,
                    0.058,
                    [red, sky, mint, gold][j % 4],
                )
            for s in sides:
                gauge((s * 0.219, -0.457, 0.26), 0.107)
    if i == 4:
        box((0, 0, 0.068), (0.633, 0.676, 0.136), navy, 0.064)
        arc((0, 0, 0.584), 0.436, 0.117, white, -P / 2, P / 2, X)
        box((0, -0.046, 0.486), (0.441, 0.518, 0.044), ink)
        cyl((0, -0.084, 1.072), 0.114, 0.458, gun)
        if detail("Lens turret, coarse focus wheels, angled ocular and slide"):
            for x in row(3, 0.103):
                cyl((x, -0.096, 0.776), 0.041, 0.235, steel)
            cyl((0, 0.278, 0.669), 0.096, 0.499, brass, X)
            stick((0, -0.092, 1.214), (0, -0.319, 1.48), 0.071, rubber)
            box((0, -0.089, 0.522), (0.254, 0.098, 0.025), ice)
    if i in (5, 9):
        r = 0.593 if i == 5 else 0.706
        h = 2.089 if i == 5 else 1.131
        cyl((0, 0, h / 2), r, h, glass, n=24)
        for z in (0.125, h - 0.125):
            cyl((0, 0, z), r + 0.032, 0.251, teal if i == 5 else gun)
        for x, y in circle(4):
            cyl((x * r, y * r, h * 0.5), 0.051, h, steel)
        if i == 5:
            capsule((0, 0, 0.677), (0, 0, 1.42), 0.333, ice)
            ring((0, 0, 1.062), 0.353, 0.044, sky)
        else:
            ell((0, 0, 0.517), 0.261, lilac)
            ring((0, 0, 0.52), 0.384, 0.041, brass, (1, 0, 1))
        if detail(
            "Hoses, temperature readout and rim lights"
            if i == 5
            else "Bell jar pump, flange bolts and vacuum gauge"
        ):
            gauge((0, -r, 0.139), 0.104)
            if i == 5:
                for s in sides:
                    tube(
                        [
                            (s * 0.569, 0, 1.931),
                            (s * 0.763, 0, 1.707),
                            (s * 0.739, 0, 0.224),
                            (s * 0.549, 0, 0.121),
                        ],
                        0.046,
                        gun,
                    )
                    ring((0, 0, h * 0.5 + s * 0.91), r + 0.034, 0.021, "L77cfff")
            if i == 9:
                for x, y in circle(12):
                    bolt((x * 0.617, y * 0.617, h + 0.026), 0.049, Z)
                cyl((0, 0, h + 0.152), 0.212, 0.317, steel)
    if i == 6:
        ell((0, 0, 1.943), (1.085, 1.085, 1.226), white, n=24)
        cyl((0, 0, 0.716), 0.133, 0.23, red)
        box((0, 0, 0.184), (0.494, 0.376, 0.368), orange)
        if detail("Radiosonde frame, tethers and equatorial bands"):
            for s in sides:
                for t in sides:
                    stick(
                        (s * 0.216, t * 0.15, 0.313),
                        (s * 0.681, t * 0.554, 1.219),
                        0.013,
                        bark,
                    )
            ring((0, 0, 1.96), 1.084, 0.039, red)
            ring((0, 0, 1.842), 1.079, 0.028, blue)
    if i == 7:
        cyl((0, 0, 0.103), 0.743, 0.216, gun)
        ell((0, 0, 0.811), 0.324, "L68edff")
        tube(
            [
                (0.649 * cos(T * j / 20), 0.649 * sin(T * j / 20), 0.197 + j * 0.014)
                for j in range(91)
            ],
            0.056,
            copper,
        )
        if detail("Support stanchions and top cap with glowing vent rings"):
            for x, y in circle(3):
                cyl((x * 0.687, y * 0.687, 0.836), 0.059, 1.277, iron)
            cyl((0, 0, 1.524), 0.727, 0.169, gun)
            ring((0, 0, 1.611), 0.488, 0.031, "L77eeff")
    if i == 8:
        box((0, 0, 0.098), (1.331, 0.756, 0.193), orange)
        for s in sides:
            box((s * 0.548, 0, 0.686), (0.106, 0.151, 1.162), gun)
        cyl((0, 0, 1.207), 0.065, 1.322, steel, X)
        for x in row(6, 0.168):
            cyl((x, 0, 0.86), 0.016, 0.677, gun)
            ell((x, 0, 0.486), 0.081, chrome)
        if detail("Signal recorder, paper spindle and three tuning knobs"):
            box((0, 0.236, 0.498), (0.869, 0.223, 0.628), ivory)
            cyl((0, 0.209, 0.871), 0.087, 0.867, white, X)
            for x in row(3, 0.228):
                disk((x, -0.393, 0.096), 0.057, 0.051, iron)


@group(
    "strange",
    "haunted_wardrobe alien_egg ghost_lantern spellbook floating_crystal mimic_chest bottled_storm cursed_mirror levitating_cauldron time_machine",
)
def strange(i, name):
    if i == 0:
        box((0, 0, 1.014), (1.279, 0.629, 1.927), choc, 0.076)
        for z in (0.109, 2.033):
            box((0, 0, z), (1.422, 0.821, 0.174), purple)
        for s in sides:
            with part(
                "Portal_" + ("A" if s < 0 else "B"), (s * 0.626, -0.34, 1.026)
            ), at((s * 0.371, -0.469, 1.05), (0, 0, s * 0.398)):
                box(O, (0.521, 0.121, 1.69), umber)
                box((0, -0.066, 0), (0.42, 0.061, 1.511), bark)
                ring((-s * 0.166, -0.137, 0.039), 0.061, 0.013, gilt, Y)
            if detail("Glowing eyes, brass corners and ghostly tendrils"):
                ell((s * 0.068, -0.332, 1.391), (0.042, 0.028, 0.076), "Lffca59")
                curl(
                    [
                        (s * 0.041, -0.364, 0.599),
                        (s * 0.14, -1.146, 0.781),
                        (s * 1.219, -0.467, 0.06),
                        (s * 0.849, -0.361, 0.966),
                    ],
                    [0.056 * (15 - k) / 15 for k in range(15)],
                    purple,
                    14,
                )
                box((s * 0.644, -0.391, 2.032), (0.091, 0.093, 0.184), brass)
    if i == 1:
        cyl((0, 0, 0.136), 0.607, 0.248, gun, n=12)
        ell((0, 0, 0.909), (0.547, 0.561, 0.784), purple, n=20)
        if detail("Cracked glowing seams, incubation fingers and glowing spots"):
            for j in range(7):
                with at(rot=(0, 0, j * T / 7)):
                    tube(
                        [
                            (0, -0.367, 1.466),
                            (0.136, -0.444, 1.312),
                            (0.021, -0.537, 1.076),
                            (0.104, -0.571, 0.935),
                        ],
                        0.018,
                        "L69ff77",
                    )
                    capsule((0, -0.535, 0.153), (0, -0.571, 0.602), 0.067, iron, 0.046)
                    ell((-0.133, -0.519, 0.752), (0.084, 0.027, 0.098), lime)
    if i == 2:
        cyl((0, 0, 0.105), 0.389, 0.183, iron, n=8)
        cyl((0, 0, 0.646), 0.301, 1.048, glass, n=8)
        cyl((0, 0, 1.224), 0.408, 0.286, gun, r2=0.114, n=8)
        ell((0, 0, 0.618), (0.21, 0.21, 0.319), "L9efed6")
        if detail("Spirit face, cage bars and hanging bail"):
            for s in sides:
                ell((s * 0.084, -0.184, 0.686), (0.026, 0.035, 0.061), teal)
            for x, y in circle(6):
                cyl((x * 0.303, y * 0.303, 0.63), 0.023, 0.947, iron)
            ring((0, 0, 1.513), 0.187, 0.031, brass, Y)
    if i == 3:
        for s in sides:
            with at((s * 0.414, 0, 0.184), (0, -s * 0.19, 0)):
                box(O, (0.837, 1.081, 0.211), ivory)
                box((0, 0, -0.114), (0.906, 1.149, 0.051), purple)
                if detail("Gilt border, embossed orbital sigils and ribbon"):
                    for u in sides:
                        box((0, u * 0.457, 0.113), (0.696, 0.027, 0.024), brass)
                    ring((0, 0, 0.116), 0.267, 0.017, rose)
                    star((0, 0, 0.122), 0.216, lilac, axis=Z, points=6)
        if detail("Gilt border, embossed orbital sigils and ribbon"):
            tube(
                [(0, 0, 0.219), (0, -0.539, 0.199), (0.034, -0.793, 0.026)], 0.037, red
            )
    if i == 4:
        cyl((0, 0, 0.144), 0.546, 0.279, indigo, n=8, r2=0.446)
        with part("Shard", (0, 0, 1.093)):
            lathe(
                (0, 0, 1.093),
                [(0.008, -0.622), (0.42, -0.078), (0.281, 0.392), (0.007, 0.809)],
                aqua,
                6,
                flat=True,
            )
        if detail("Orbit band, floating satellites and pedestal points"):
            ring((0, 0, 1.059), 0.644, 0.025, gilt, (1, 0, 1))
            for x, y in circle(5):
                gem((x * 0.583, y * 0.583, 0.904 + 0.181 * y), 0.112, lilac)
                cyl((x * 0.39, y * 0.39, 0.403), 0.071, 0.379, brass, r2=0.017)
    if i == 5:
        box((0, 0, 0.289), (1.286, 0.852, 0.532), bark)
        box((0, -0.062, 0.566), (1.236, 0.791, 0.083), wine)
        with part("Jaws", (0, 0.37, 0.498)), at((0, 0.389, 0.541), (-0.542, 0, 0)):
            box((0, -0.411, 0.126), (1.281, 0.883, 0.288), wood, 0.091)
            if detail("Fangs along both jaws, tongue, slit eyes and iron straps"):
                for x in row(8, 0.151):
                    cyl((x, -0.799, -0.099), 0.002, 0.204, ivory, r2=0.069)
                for s in sides:
                    strap((s * 0.496, -0.411, 0.126), (0.097, 0.872, 0.29), gun)
        if detail("Fangs along both jaws, tongue, slit eyes and iron straps"):
            for x in row(9, 0.134):
                cyl((x, -0.397, 0.641), 0.068, 0.179, cream, r2=0.002)
            for s in sides:
                peeper((s * 0.392, -0.421, 0.41), 0.068, gold)
            curl(
                [(0, 0, 0.703), (0, -0.791, 0.916), (0.396, -0.641, 0.211)], 0.095, pink
            )
    if i == 6:
        bottle(O, 0.551, 1.586, glass, wood, False)
        if detail("Captured storm cloud, lightning bolt and seal"):
            for x in row(3, 0.233):
                ell((x, 0, 0.756 + 0.109 * cos(x * 11)), (0.251, 0.271, 0.194), slate)
            poly(
                [
                    (-0.079, 0.727),
                    (0.183, 0.726),
                    (0.011, 0.463),
                    (0.146, 0.463),
                    (-0.164, 0.137),
                    (-0.023, 0.396),
                    (-0.19, 0.396),
                ],
                0.238,
                0.066,
                "Lfff042",
                F,
            )
            ring((0, 0, 1.439), 0.214, 0.044, red)
    if i == 7:
        box((0, 0, 0.062), (0.913, 0.616, 0.127), iron)
        ell((0, 0, 0.842), (0.585, 0.102, 0.918), indigo, n=18)
        ell((0, -0.064, 0.842), (0.519, 0.076, 0.859), lilac, n=18)
        if detail("Spiraling portal, floating pupil and crescent finials"):
            tube(
                [
                    (
                        0.018 * j * cos(j * 0.516),
                        -0.154,
                        0.841 + 0.028 * j * sin(j * 0.516),
                    )
                    for j in range(26)
                ],
                0.024,
                "L6ff2ef",
            )
            ell((0, -0.153, 0.87), (0.195, 0.065, 0.116), lemon)
            ell((0, -0.218, 0.874), (0.042, 0.019, 0.106), ink)
            for s in sides:
                arc((s * 0.44, 0, 1.593), 0.17, 0.043, brass, 0, P * 1.56)
    if i == 8:
        ring((0, 0, 0.08), 0.529, 0.074, purple)
        ell((0, 0, 1.027), (0.614, 0.595, 0.517), ink, n=16)
        cyl((0, 0, 1.389), 0.488, 0.089, "Ladfa24")
        ring((0, 0, 1.437), 0.494, 0.057, gun)
        if detail("Levitation vortex, bubbles, ears and three copper toes"):
            tube(
                [
                    (
                        0.481 * (1 - k / 74) * sin(k * 0.661),
                        0.481 * (1 - k / 74) * cos(k * 0.661),
                        0.107 + k * 0.012,
                    )
                    for k in range(41)
                ],
                0.027,
                "Lbf83fa",
            )
            for x, y in circle(3):
                ell((x * 0.38, y * 0.38, 0.678), 0.109, copper)
            for s in sides:
                ring((s * 0.599, 0, 1.213), 0.151, 0.031, copper, Y)
            for j in range(7):
                ell(
                    (0.242 * cos(j), 0.273 * sin(j), 1.461 + 0.033 * j),
                    0.031 + 0.016 * (j % 4),
                    lime,
                )
    if i == 9:
        box((0, 0, 0.101), (1.377, 0.96, 0.179), wood)
        ring((0, 0, 0.986), 0.807, 0.106, copper, Y, 32)
        clockface((0, 0, 0.988), 0.57)
        if detail("Time coils, quartz orbit markers and winding levers"):
            for x, y in circle(12):
                disk((x * 0.688, 0, 0.988 + y * 0.688), 0.039, 0.233, brass)
                ell((x * 0.809, -0.087, 0.986 + y * 0.809), 0.069, aqua)
            for s in sides:
                stick((s * 0.42, -0.302, 0.129), (s * 0.598, -0.416, 0.559), 0.031, gun)
                ell((s * 0.598, -0.416, 0.559), 0.067, red)
            ring((0, 0, 0.994), 0.66, 0.026, teal, Y)


@group(
    "oddities",
    "rubber_duck toilet_throne chicken_balloon giant_toaster runaway_bowling giant_shoe mechanical_bull trampoline chair_tower party_cannon",
)
def comedy(i, name):
    if i == 0:
        duck(O, 1.027)
        if detail("Sailor cap, matching ribbon, tuft and tail"):
            cyl((0, -0.666, 2.277), 0.393, 0.084, navy)
            cyl((0, -0.666, 2.376), 0.347, 0.198, white, r2=0.423)
            box((0, -1.035, 2.317), (0.132, 0.049, 0.076), red)
            ell((0, 1.089, 0.96), (0.334, 0.423, 0.146), lemon, (0.588, 0, 0))
    if i == 1:
        cyl((0, 0, 0.286), 0.394, 0.578, white, r2=0.349)
        ell((0, 0, 0.724), (0.654, 0.924, 0.424), white)
        box((0, 0.693, 1.163), (1.201, 0.534, 1.154), white, 0.156, k=2)
        with at((0, -0.181, 1.076), scale=(1, 1.312, 1)):
            cyl(O, 0.512, 0.067, pane)
            ring(O, 0.539, 0.099, sky)
        if detail("Regal gold handles, jeweled crown and porcelain lid"):
            box((0, 0.671, 1.741), (1.298, 0.579, 0.104), ice)
            for s in sides:
                box((s * 0.669, 0.019, 1.203), (0.114, 0.711, 0.137), gilt)
                cyl((s * 0.657, -0.237, 0.976), 0.057, 0.451, brass)
            for x in row(5, 0.233):
                cyl((x, 0.669, 1.928), 0.136, 0.277, brass, n=7, r2=0.011)
            ell((0, 0.649, 2.085), 0.076, red)
    if i == 2:
        ell((0, 0, 1.887), (1.046, 1.019, 1.277), white, n=20)
        for s in sides:
            ell((s * 0.941, 0, 1.864), (0.249, 0.639, 0.557), cream)
        stick((0, -0.84, 1.923), (0, -1.464, 1.847), 0.24, orange, 0.009)
        if detail("Inflated comb, wattles, eyes and lift strings"):
            for y in row(3, 0.328):
                ell((0, y, 3.126), (0.151, 0.249, 0.293), red)
            for s in sides:
                peeper((s * 0.331, -0.954, 2.093), 0.109)
            ell((0, -0.973, 1.526), (0.12, 0.144, 0.244), red)
            for x, y in circle(5):
                stick((x * 0.713, y * 0.713, 1.018), O, 0.014, sand)
            box(O, (0.443, 0.394, 0.193), blue)
    if i == 3:
        box((0, 0, 0.591), (1.522, 1.194, 1.147), coral, 0.217, k=3)
        for s in sides:
            box((0, s * 0.199, 1.168), (1.244, 0.214, 0.084), iron)
            with part("Toast_" + ("A" if s < 0 else "B"), (0, s * 0.199, 1.103)):
                box(
                    (0, s * 0.199, 1.278),
                    (0.962, 0.134, 0.617 if s > 0 else 0.411),
                    wood,
                    0.065,
                    k=2,
                )
                ell(
                    (0, s * 0.199, 1.569 if s > 0 else 1.445),
                    (0.536, 0.084, 0.147),
                    honey,
                )
        if detail("Browning dial, push handle, chrome edge and crumb tray"):
            gauge((0, -0.608, 0.524), 0.218)
            box((0.849, 0, 0.766), (0.269, 0.328, 0.116), gun)
            box((0, -0.592, 0.152), (1.29, 0.064, 0.087), chrome)
            for y in row(3, 0.415):
                box((0, y, 1.175), (1.23, 0.064, 0.033), steel)
    if i == 4:
        case((0, 0, 0.209), (1.311, 1.297, 0.388), blue, False)
        for j in range(3):
            for x in row(3 - j, 0.406):
                for y in row(3 - j, 0.406):
                    p = (x, y, 0.31 + 0.304 * j)
                    with part(
                        "Ball_"
                        + str(j)
                        + "_"
                        + str(int(100 * (x + 0.5)))
                        + "_"
                        + str(int(100 * (y + 0.5))),
                        p,
                    ), at(p):
                        ell(
                            O,
                            0.199,
                            [red, aqua, purple, orange][
                                int(abs(x * 10 + y * 12) + j) % 4
                            ],
                            n=16,
                        )
                        if detail("Separate bowling balls with triad finger sockets"):
                            for u, v in circle(3):
                                ell(
                                    (u * 0.047, -0.153, 0.112 + v * 0.039),
                                    0.021,
                                    ink,
                                    n=8,
                                )
    if i == 5:
        box((0, 0, 0.126), (1.294, 2.315, 0.246), ivory, 0.117, k=3)
        ell((0, -0.419, 0.356), (0.637, 0.736, 0.355), white, q=0.651)
        box((0, 0.413, 0.692), (1.215, 1.302, 0.982), red, 0.207, k=3)
        ell((0, 0.566, 1.184), (0.449, 0.376, 0.054), ink)
        if detail("Crossed white lacing, ankle patch and rubber tread"):
            for j in range(4):
                for s in sides:
                    stick(
                        (s * 0.346, -0.264, 0.649 + j * 0.121),
                        (-s * 0.346, -0.279, 0.755 + j * 0.121),
                        0.039,
                        cream,
                    )
            for s in sides:
                disk((s * 0.607, 0.553, 0.883), 0.209, 0.059, white, X)
                star((s * 0.645, 0.553, 0.883), 0.151, blue, axis=X)
            for y in row(10, 0.208):
                box((0, y, 0.027), (1.231, 0.096, 0.059), slate)
    if i == 6:
        cyl((0, 0, 0.173), 0.892, 0.274, red)
        cyl((0, 0, 0.594), 0.24, 0.553, gun)
        with part("Bull", (0, 0, 0.812)):
            ell((0, 0, 1.119), (0.451, 0.826, 0.429), wood)
            ell((0, -0.761, 1.283), (0.479, 0.437, 0.437), bark)
            ell((0, -1.092, 1.171), (0.334, 0.174, 0.222), peach)
            for s in sides:
                curl(
                    [
                        (s * 0.341, -0.784, 1.443),
                        (s * 0.814, -0.666, 1.369),
                        (s * 0.781, -0.741, 1.896),
                    ],
                    [0.131 - 0.011 * j for j in range(12)] + [0.006],
                    ivory,
                )
            if detail("Saddle, expressive eyes, snout ring and handle"):
                for s in sides:
                    peeper((s * 0.179, -1.141, 1.417), 0.071)
                ring((0, -1.264, 1.093), 0.088, 0.016, gilt, Y)
                box((0, 0.041, 1.503), (0.951, 0.683, 0.118), wine, 0.059)
                arc((0, -0.212, 1.551), 0.159, 0.03, chrome)
    if i == 7:
        cyl((0, 0, 0.437), 0.933, 0.056, navy, n=32)
        ring((0, 0, 0.434), 1.112, 0.097, sky, Z, 32)
        for x, y in circle(6):
            cyl((1.104 * x, 1.104 * y, 0.213), 0.046, 0.426, steel)
        if detail("Individual radial springs, center target and non-slip pads"):
            for x, y in circle(26):
                stick(
                    (0.906 * x, 0.906 * y, 0.441),
                    (1.116 * x, 1.116 * y, 0.432),
                    0.023,
                    chrome,
                )
            for x, y in circle(6):
                cyl((x * 1.104, y * 1.104, 0.037), 0.081, 0.077, rubber)
            star((0, 0, 0.469), 0.378, lemon, 0.011, axis=Z)
    if i == 8:
        for j in range(9):
            with at((0.069 * sin(j), -0.061 * j, 0.271 * j), (0, 0, 0.069 * cos(j))):
                box((0, 0, 0.451), (0.609, 0.609, 0.084), [red, mint, sky, gold][j % 4])
                for s in sides:
                    for t in sides:
                        stick(
                            (s * 0.289, t * 0.288, 0),
                            (s * 0.232, t * 0.229, 0.44),
                            0.029,
                            oak,
                        )
                    stick(
                        (s * 0.23, 0.228, 0.448), (s * 0.222, 0.29, 0.985), 0.031, wood
                    )
                if detail("Offset backrests, curved rails and chair feet"):
                    box(
                        (0, 0.282, 0.898),
                        (0.516, 0.069, 0.168),
                        [red, mint, sky, gold][j % 4],
                        0.032,
                    )
                    for s in sides:
                        stick(
                            (s * 0.251, -0.253, 0.199),
                            (s * 0.251, 0.253, 0.199),
                            0.017,
                            steel,
                        )
    if i == 9:
        for s in sides:
            disk((s * 0.518, 0, 0.373), 0.374, 0.131, gun, X)
            disk((s * 0.589, 0, 0.373), 0.264, 0.084, gold, X)
        disk((0, 0, 0.371), 0.076, 1.203, iron, X)
        with at((0, 0, 0.728), (-0.613, 0, 0)):
            cyl(O, 0.424, 1.559, red, Y, r2=0.249)
            disk((0, -0.798, 0), 0.386, 0.073, ink)
            if detail("Striped muzzle, gold stars and confetti tips"):
                ring((0, -0.768, 0), 0.439, 0.073, gilt, Y)
                for j in range(7):
                    with at(rot=(0, T * j / 7, 0)):
                        star((0, 0, 0.348), 0.106, white, axis=Z)
                for j in range(8):
                    a = T * j / 8
                    box(
                        (0.229 * sin(a), -0.836, 0.236 * cos(a)),
                        (0.101, 0.067, 0.059),
                        [lime, pink, orange, teal][j % 4],
                    )


@group(
    "milestones",
    "farmhouse_move cathedral_bell stranded_trawler fossil_skeleton crashed_saucer frozen_mammoth rocket_stage turbine_blade coaster_loop concert_organ",
)
def milestone(i, name):
    if i == 0:
        box((0, 0, 1.723), (5.87, 4.96, 3.183), ivory)
        for s in sides:
            box(
                (0, s * 1.314, 3.953),
                (6.29, 3.129, 0.212),
                clay,
                0.063,
                (-s * 0.458, 0, 0),
            )
            box((s * 1.836, -2.534, 1.844), (1.203, 0.162, 1.28), pane)
            box((s * 2.647, 0, 0.136), (0.253, 5.56, 0.259), wood)
        box((0, -2.534, 1.216), (1.031, 0.136, 2.207), teal)
        if detail(
            "Shuttered farmhouse porch, chimney, moving beams and picket railing"
        ):
            with at(rot=(0, 0, P / 2)):
                tent_roof((0, 0, 3.124), 5.456, 5.861, 1.457, cream)
            box((1.98, 0.834, 4.241), (0.712, 0.76, 2.061), red)
            box((0, -3.03, 0.281), (5.609, 1.203, 0.221), wood)
            box((0, -3.105, 2.759), (5.831, 1.484, 0.116), red, 0.028, (0.158, 0, 0))
            for s in sides:
                for x in (s * 0.827, s * 2.556):
                    box((x, -3.476, 1.491), (0.139, 0.139, 2.498), white)
                for t in sides:
                    box(
                        (s * 1.836 + t * 0.751, -2.556, 1.843),
                        (0.25, 0.173, 1.356),
                        teal,
                    )
                for x in row(7, 0.23):
                    box((s * 1.711 + x, -3.483, 0.823), (0.091, 0.111, 0.943), white)
                box((s * 1.698, -3.483, 1.237), (1.838, 0.153, 0.131), ivory)
    if i == 1:
        bigbell((0, 0, 0.417), 1.287)
        for s in sides:
            box((s * 1.364, 0, 1.306), (0.222, 1.132, 2.633), bark)
        box((0, 0, 2.541), (3.151, 0.386, 0.407), oak)
        if detail("Bell foundry molding, rosettes, timber skids and yoke bolts"):
            for z, r in ((0.598, 1.263), (1.069, 0.83), (1.715, 0.746)):
                ring((0, 0, z), r, 0.047, gilt, n=32)
            for j in range(8):
                with at(rot=(0, 0, T * j / 8)):
                    star((0, -0.792, 1.254), 0.161, gilt, 0.067)
            for s in sides:
                box((s * 1.343, 0, 0.143), (0.438, 2.826, 0.294), wood)
                bolt((s * 1.367, -0.225, 2.559), 0.136, Y)
    if i == 2:
        skiff(O, 8.913, navy)
        box((0, -1.077, 2.143), (2.209, 2.637, 1.427), white)
        box((0, -1.082, 2.897), (2.348, 2.942, 0.186), red)
        cyl((0, 1.192, 3.32), 0.113, 4.376, gun)
        for s in sides:
            beam((0, 1.189, 4.17), (s * 1.603, 2.794, 4.249), 0.134, orange)
            box((s * 0.532, -2.391, 2.416), (0.966, 0.136, 0.651), pane)
        if detail(
            "Netting drums, rigging, life rings, navigation lamps and mast ladder"
        ):
            cable_reel((0, 2.693, 2.151), 0.731, 1.301, green)
            for s in sides:
                ring((s * 1.189, -0.849, 2.147), 0.49, 0.113, red, X)
                stick((0, 1.216, 5.461), (s * 1.607, 2.8, 4.248), 0.029, gun)
                cyl((s * 1.041, -1.071, 3.102), 0.137, 0.281, red if s < 0 else green)
                for y in row(3, 0.713):
                    box((s * 1.104, -1.182 + y, 2.453), (0.114, 0.597, 0.557), teal)
            for z in row(10, 0.316):
                cyl((0, 1.119, 3.276 + z), 0.043, 0.656, gun, X)
    if i == 3:
        box((0, 0, 0.109), (1.855, 6.52, 0.229), wood)
        path = bez(
            [
                (0, -3.135, 2.784),
                (0, -2.416, 2.397),
                (0, 0.145, 2.023),
                (0, 1.643, 1.697),
                (0, 3.174, 0.346),
            ],
            22,
        )
        tube(path, 0.126, cream)
        for j, p in enumerate(path):
            ell(p, (0.193, 0.143, 0.229), ivory, n=10)
        with at((0, -3.404, 2.68), scale=0.61):
            oversize(9, "skull")
        for s in sides:
            capsule((s * 0.353, 0.308, 1.966), (s * 0.623, -0.176, 1.223), 0.162, cream)
            capsule((s * 0.623, -0.176, 1.223), (s * 0.576, 0.181, 0.341), 0.129, ivory)
            ell((s * 0.563, -0.041, 0.297), (0.232, 0.482, 0.136), sand)
        if detail("Curved fossil ribs, claw phalanges and specimen stand"):
            for p in path[5:12]:
                for s in sides:
                    curl(
                        [
                            p,
                            p + V((s * 0.964, 0, 0)),
                            p + V((s * 0.733, 0, -0.728)),
                            p + V((s * 0.239, 0, -1.004)),
                        ],
                        0.049,
                        sand,
                    )
            for s in sides:
                cyl((0, s * 2, 1.043), 0.041, 1.871, iron)
                for x in row(3, 0.125):
                    ell((s * 0.554 + x, -0.477, 0.278), (0.061, 0.197, 0.065), ivory)
    if i == 4:
        ell((0, 0, 1.031), (1.104, 1.104, 0.857), aqua, n=24)
        lathe(
            O,
            [
                (0.693, 0.398),
                (1.44, 0.647),
                (2.411, 0.91),
                (2.401, 1.106),
                (0.771, 1.372),
            ],
            chrome,
            32,
        )
        for x, y in circle(3):
            stick(
                (x * 1.077, y * 1.077, 0.849), (x * 1.476, y * 1.476, 0.081), 0.077, gun
            )
        if detail("Alternating port lights, one bent antenna and landing pads"):
            for j, (x, y) in enumerate(circle(14)):
                ell(
                    (x * 2.379, y * 2.379, 1.023),
                    0.122,
                    "L6bfcfa" if j % 2 else "Lfb6094",
                )
            tube([(0, 0, 1.808), (0.117, 0, 2.202), (-0.449, 0, 2.423)], 0.049, iron)
            ell((-0.431, 0, 2.439), 0.117, red)
            for x, y in circle(3):
                cyl((x * 1.476, y * 1.476, 0.074), 0.289, 0.148, iron)
    if i == 5:
        ell((0, 0, 1.648), (1.119, 1.576, 1.119), wood, n=20)
        ell((0, -1.253, 2.063), (1.064, 0.944, 1.015), bark, n=20)
        for s in sides:
            for t in sides:
                cyl((s * 0.703, t * 0.886, 0.636), 0.316, 1.257, bark)
            curl(
                [
                    (s * 0.431, -1.87, 1.79),
                    (s * 0.967, -2.842, 0.64),
                    (s * 1.429, -3.214, 2.486),
                ],
                [0.159 * (1 - j / 13) for j in range(13)],
                ivory,
            )
            ell((s * 0.927, -1.364, 2.067), (0.486, 0.361, 0.786), wood)
        curl(
            [
                (0, -1.86, 2.309),
                (0, -2.659, 0.613),
                (0, -1.834, 0.562),
                (0, -2.766, 0.646),
            ],
            [0.346 - 0.014 * j for j in range(13)],
            bark,
        )
        if detail("Shaggy forelock, sleepy eyes, blue frozen plinth and icicles"):
            box((0, -0.406, 0.147), (2.733, 4.841, 0.33), ice, 0.146, k=2)
            for x in row(7, 0.217):
                ell((x, -1.871, 2.664), (0.196, 0.229, 0.433), wood, (0, 0.42, 0))
            for s in sides:
                peeper((s * 0.501, -2.049, 2.176), 0.116)
                for j in range(4):
                    cyl(
                        (s * 1.074, -1.719 + j * 0.179, 1.609),
                        0.012,
                        0.377 + j * 0.045,
                        ice,
                        r2=0.102,
                        n=6,
                    )
    if i == 6:
        with at((0, 0, 1.084), (P / 2, 0, 0)):
            rocket((0, 0, -3.295), 7.271, white)
            if detail(
                "Cryogenic feed lines, rocket inspection ports and transport clamps"
            ):
                for x, y in circle(5):
                    cyl((0.981 * x, 0.981 * y, -3.33), 0.103, 0.631, gun)
                    cyl((0.946 * x, 0.946 * y, -1.031), 0.117, 3.943, chrome)
                for z in row(3, 0.55):
                    disk((0, -1.023, z + 0.534), 0.203, 0.106, teal)
        for s in sides:
            box((0, s * 1.891, 0.079), (2.298, 0.281, 0.128), wood)
    if i == 7:
        cyl((0, -3.574, 0.721), 0.677, 1.486, white, Y, r2=0.467)
        vs = []
        fs = []
        for j, (y, w, h, dx) in enumerate(
            [
                (-2.91, 0.361, 0.395, 0),
                (-1.778, 0.647, 0.341, 0.225),
                (1.214, 0.498, 0.229, 0.317),
                (3.208, 0.263, 0.108, 0.43),
                (5.013, 0.079, 0.071, 0.481),
            ]
        ):
            vs.extend([(dx + w * a, y, 0.718 + h * b) for a, b in circle(14)])
            if j:
                fs.extend([q[::-1] for q in band_faces(14 * j - 14, 14 * j, 14)])
        fs += [tuple(range(14)), tuple(range(69, 55, -1))]
        mesh(vs, fs, ivory)
        if detail("Hub flange, mounting studs, orange tip and timber cradles"):
            ring((0, -4.289, 0.722), 0.691, 0.058, gun, Y, 28)
            for x, y in circle(12):
                bolt((x * 0.566, -4.343, 0.721 + y * 0.566), 0.042, Y)
            ell((0.471, 4.761, 0.712), (0.138, 0.476, 0.091), red)
            for y in (-3.409, 2.726):
                box((0, y, 0.16), (1.828, 0.451, 0.324), oak)
    if i == 8:
        for y in row(2, 1.206):
            ring((0, y, 2.336), 2.209, 0.112, red, Y, 48)
            box((0, y, 0.121), (4.263, 0.315, 0.239), gun)
        if detail("Cross ties, wheel guide strips and braced track feet"):
            for x, z in circle(32):
                box(
                    (x * 2.209, 0, 2.336 + z * 2.209),
                    (0.189, 1.382, 0.128),
                    orange,
                    0.044,
                    (0, -atan2(z, x), 0),
                )
            for s in sides:
                ring((0, s * 0.617, 2.337), 2.082, 0.048, chrome, Y, 48)
                for t in sides:
                    beam(
                        (s * 1.867, t * 0.601, 0.164),
                        (s * 1.478, t * 0.601, 0.726),
                        0.151,
                        teal,
                    )
    if i == 9:
        box((0, 0, 0.768), (3.481, 1.311, 1.544), bark)
        for j, x in enumerate(row(13, 0.243)):
            h = 1.381 + 0.852 * cos(x * 3.849)
            cyl((x, 0, 1.462 + h * 0.5), 0.109, h, brass)
            if detail("Pipe mouths, multiple manuals, organ stops and pedals"):
                box((x, -0.108, 1.653), (0.103, 0.024, 0.163), ink)
                ring((x, 0, 1.434 + h), 0.115, 0.016, gilt)
                box((x, -0.711, 0.097), (0.119, 0.548, 0.052), oak)
        if detail("Pipe mouths, multiple manuals, organ stops and pedals"):
            for j in range(2):
                keyboard((0, -0.747 + 0.152 * j, 0.838 + 0.201 * j), 2.113, 35)
            for s in sides:
                for z in row(5, 0.192):
                    disk((s * 1.277, -0.703, 0.907 + z), 0.068, 0.166, ivory)
