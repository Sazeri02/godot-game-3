"""Damaged counterparts, after the tumble. 1390–1479."""

from impact import *

GROUPS = []
group = group_into(GROUPS)


def cake_landslide():
    damage(210, "Tier collapse")
    copy_mesh(210, only=["Hull"])

    def slump(p, key):
        z = (p.z - 0.137) / 0.522
        amount = 0.512 + 0.214 * p.x + 0.064 * sin(4.92 * p.x + 0.316 * p.y)
        return (
            1.029 * p.x - 0.119 * z,
            1.019 * p.y + 0.063 * z,
            0.137 + 0.522 * z * amount,
        )

    copy_mesh(210, only=["Tier_1"], mapper=slump)
    with fallen(
        "SlidingTier",
        (0.232, 0.216),
        (0.138, -0.286, 0.342),
        (1.086, 1, 0.783),
        0.257,
        (0, 0, 0.659),
    ):
        copy_mesh(210, only=["Tier_2"])
    with fallen(
        "TippedCrown",
        (1.131, -0.441),
        (0.282, 1.223, -0.089),
        height=0.008,
        origin=(0, 0, 1.127),
    ):
        copy_mesh(210, only=["Tier_3"])
    spill((0.915, -0.466, 0), 0.783, 0.663, ivory, 0.076)
    if detail("Crushed bottom layer, exposed sponge and icing smeared off the board"):
        for j in range(8):
            a = -0.722 - 0.204 * j
            x = 0.708 * cos(a) - 0.109
            y = 0.745 * sin(a)
            ell((x, y, 0.185), (0.152, 0.151, 0.066 + 0.022 * (j % 3)), blush, n=10)
        for j in range(6):
            a = -0.622 - j * 0.372
            x = 0.629 * cos(a) - 0.064
            y = 0.713 * sin(a)
            ell((x, y, 0.252), (0.158, 0.143, 0.162), white, n=10)
        curl(
            [
                (-0.495, -0.487, 0.314),
                (-0.507, -0.739, 0.051),
                (-0.306, -0.938, 0.141),
                (-0.227, -1.12, 0.055),
            ],
            0.044,
            pink,
        )
        icing_rose((-0.247, -1.101, 0.033), 0.172, (-0.032, 0.361, 0.174), rose)
        fragments(
            (0.464, -0.381, 0.014),
            1.106,
            0.821,
            16,
            [honey, sand, cream],
            0.047,
            0.061,
            3,
            (-P, -0.123),
        )
        for j in range(7):
            ell(
                (-0.584 - 0.216 * sin(j * 5.69), -0.714 - 0.043 * j, 0.029),
                0.03,
                pink,
                n=8,
            )


def split_melon(p, rot):
    with fallen("Rind" + str(len(sculpt.model.parts)), p, rot):
        lathe(
            O,
            [
                (0.029, -0.193),
                (0.117, -0.162),
                (0.171, -0.103),
                (0.193, -0.062),
                (0.202, 0),
            ],
            green,
            n=16,
        )
        cyl((0, 0, -0.003), 0.193, 0.012, cream, n=18)
        cyl((0, 0, 0.004), 0.17, 0.012, red, n=16)
        for j, (a, b) in enumerate(circle(8)):
            ell(
                (a * 0.116, b * 0.104, 0.011),
                (0.009, 0.019, 0.006),
                choc,
                (0, 0, j * P / 4 + 0.471),
                n=7,
            )
        for j in range(6):
            with at(rot=(0, 0, j * T / 6)):
                arc((0, 0, 0.001), 0.197, 0.009, leaf, -1.471, 0, F, n=8, k=5)


def crushed_crate(p, w, d, h, c=wood):
    with at(p):
        planks((0, 0, h * 0.067), (w, d, h * 0.127), c, 6)
        for t in sides:
            for u in sides:
                box(
                    (t * w * 0.466, u * d * 0.466, h * (0.476 if u > 0 else 0.318)),
                    (0.098, 0.098, h * (0.952 if u > 0 else 0.636)),
                    bark,
                )
            for z in row(3, h * 0.297):
                box(
                    (t * w * 0.482, 0.031, h * 0.532 + z),
                    (0.054, d - 0.016, h * 0.26),
                    tone(c, 0.967),
                )
            if t > 0:
                for z in row(3, h * 0.302):
                    box((0, d * 0.483, h * 0.517 + z), (w, 0.057, h * 0.279), c)
            with at((w * 0.347 * t, -d * 0.514, h * 0.243), (0, 0, 0.201 * t)):
                with at(scale=(-t, 1, 1)):
                    split_board(O, w * 0.337, h * 0.251, 0.046, c, (P / 2, 0, 0))
        box(
            (-0.109, -d * 0.709, 0.047),
            (w * 0.827, 0.137, 0.059),
            c,
            rot=(0, 0.019, -0.23),
        )


def soft_serve(p, r, c):
    with at(p, scale=r):
        plush((0, 0, 0.539), (0.963, 0.972, 0.586), c, q=0.861)
        for x, y in circle(7):
            ell((0.777 * x, 0.832 * y, 0.255), (0.341, 0.337, 0.226), c, n=10)


@group(
    "sweets",
    "cake_landslide split_emmental burst_melon_crate sundae_slide splashed_jelly popcorn_collapse jammed_pies orchard_pear_halves carrot_scatter candle_out",
)
def sweets(i, name):
    if i == 0:
        return cake_landslide()
    damage(
        210 + i,
        [
            "",
            "Rind split",
            "Broken crate",
            "Smashed sundae dish",
            "Jelly slumped off the plate",
            "Lost axle and canopy",
            "Top two pies dropped",
            "Pear cleaved down core",
            "Sheaf untied",
            "Icing and candle knocked loose",
        ][i],
    )
    if i == 1:
        for j, (a, b, x, y) in enumerate(
            [
                (-0.34, 2.673, 0.044, 0.083),
                (2.719, 4.322, -0.228, -0.042),
                (4.37, 5.46, 0.187, -0.297),
            ]
        ):
            with fallen(
                "Wheel" + str(j), (x, y), (0, 0.035 if j == 1 else 0, j * 0.083)
            ):
                wedge(O, 0.686, 0.49, gold, a, b)
                wedge((0, 0, 0.479), 0.638, 0.036, lemon, a, b)
                if detail("Exposed cheese faces, warm rind and scattered crumbles"):
                    wedge((0, 0, 0.461), 0.692, 0.033, orange, a, b, 0.667)
                    for k in range(5):
                        t = a + (b - a) * (0.097 + 0.161 * k)
                        r = 0.313 + 0.171 * (k % 2)
                        cyl(
                            (r * cos(t), r * sin(t), 0.517),
                            0.069 - 0.014 * (k % 2),
                            0.006,
                            gold,
                            n=12,
                        )
                    for t in (a, b):
                        with at(rot=(0, 0, t)):
                            for k in range(3):
                                disk(
                                    (0.173 + 0.163 * k, 0, 0.22 + 0.088 * (-1) ** k),
                                    0.057,
                                    0.018,
                                    orange,
                                    n=10,
                                )
        fragments(
            (0.083, -0.211, 0), 1.149, 0.87, 15, [lemon, gold, honey], 0.115, 0.082, 5
        )
    elif i == 2:
        crushed_crate(O, 1.389, 1.391, 0.594, oak)
        for x in row(3, 0.416):
            for y in row(2, 0.413):
                ell((x, 0.158 + y, 0.278), (0.196, 0.21, 0.201), green)
        for j in range(4):
            x, y, z = [
                (0.201, 0.226, 0.595),
                (-0.228, 0.279, 0.603),
                (-0.866, -0.051, 0.199),
                (-0.508, -0.859, 0.193),
            ][j]
            with at((x, y, z), (0.321 * j, 0.401, j * 0.789)):
                ell(O, (0.194, 0.23, 0.193), green)
                if detail("Split melon halves, seeds, peel stripes and red juice"):
                    for k in range(6):
                        with at(rot=(0, T * k / 6, 0)):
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
                                n=5,
                            )
        spill((0.59, -0.935, 0), 0.644, 0.358, rose, 0.031)
        split_melon((0.285, -0.862), (0.232, -0.463, 0.12))
        split_melon((0.941, -0.663), (0.926, 0.346, 0))
        if detail("Broken crate staves and green splinters"):
            fragments(
                (0.389, -0.713, 0),
                0.951,
                0.391,
                11,
                [green, red, sand],
                0.061,
                0.036,
                4,
            )
    elif i == 3:
        cyl((-0.218, 0.173, 0.041), 0.359, 0.077, aqua, n=20)
        cyl((-0.218, 0.173, 0.221), 0.129, 0.339, aqua, r2=0.083)
        shard_shell(
            (-0.218, 0.173, 0.312),
            [0.103, 0.341, 0.482, 0.511],
            0.634,
            aqua,
            0,
            [0.63, 1, 1, 0.721, 0.793, 0.233, 0.421, 0.212, 0.63],
            k=24,
            th=0.044,
        )
        spill((0.261, -0.374, 0), 0.951, 0.58, blush, 0.046, 3, white)
        for (x, y, r), c in zip(
            [(-0.277, -0.317, 0.312), (0.247, -0.513, 0.301), (0.539, 0.149, 0.269)],
            (blush, mint, cream),
        ):
            soft_serve((x, y, 0.021), r, c)
        with fallen("Rim", (0.549, 0.086), (1.361, 0.333, -0.527)):
            arc(O, 0.496, 0.05, aqua, -1.177, 1.341, n=13)
        if detail("Ice-cream drips, broken wafer and a cherry rolling away"):
            fruit((-0.898, -0.592, 0.124), 0.124, red)
            for j in range(2):
                with fallen(
                    "Wafer" + str(j),
                    (0.236, -0.44 - j * 0.131),
                    (0, 1.512, 0.187 + j * 0.317),
                    height=0.168 - j * 0.076,
                ):
                    cyl(O, 0.047, 0.747, honey)
                    for u in row(6, 0.101):
                        ring((0, 0, u), 0.047, 0.008, cream, n=10, k=5)
            fragments(
                (-0.137, -0.21, 0),
                1.071,
                0.834,
                11,
                [aqua, ice, white],
                0.093,
                0.051,
                6,
            )
    elif i == 4:
        with fallen("Dish", (-0.145, 0.067), (0.071, -0.136, 0)):
            wedge(O, 0.743, 0.087, ice, -0.37, 3.843)
        with fallen("Shard", (-0.374, -0.224), (0.006, 0.046, -0.172)):
            wedge(O, 0.741, 0.083, ice, 3.899, 4.61)

        def squash(p, key):
            x, y, z = p
            return (
                x * 1.117 + 0.876 * z,
                y - 0.697 * z,
                0.474 * z + 0.061 * cos(2.46 * x - 1.42 * y),
            )

        with fallen("Slumped", (0.037, 0.011), (0, -0.109, 0.203)):
            copy_mesh(214, only=["Pudding"], mapper=squash)
        spill((0.491, -0.488, 0), 0.917, 0.574, rose, 0.086, 5, pink)
        if detail("Streaked red syrup, displaced raspberry and glass slivers"):
            for j in range(5):
                ell(
                    (0.964 + 0.142 * cos(j), -0.667 + 0.347 * sin(j), 0.117),
                    (0.109, 0.11, 0.103),
                    white,
                )
            berries((1.197, -0.878, 0.113), 0.118)
            fragments(
                (0, -0.23, 0), 1.144, 0.958, 12, [ice, cream], 0.085, 0.047, 4, (-P, 0)
            )
    elif i == 5:
        with fallen("Cart", (-0.254, 0.169), (0.018, -0.324, -0.074)):
            box((0, 0, 0.496), (0.938, 0.75, 0.617), red, 0.058, k=2)
            disk((0, -0.394, 0.491), 0.194, 0.056, cream)
            star((0, -0.429, 0.492), 0.148, gold)
            with at((0.533, 0, 0.253)):
                wheel(0.252, 0.108, cream, detail=0)
            cyl((-0.247, 0, 0.254), 0.043, 0.926, iron, X)
            for t in sides:
                for u in sides:
                    stick(
                        (t * 0.421, u * 0.333, 0.782),
                        (0.374 * t - 0.438, 0.289 * u, 1.142 + 0.208 * t),
                        0.034,
                        red,
                    )
        with fallen("Canopy", (-0.687, 0.327), (-0.059, -0.279, 0.199), height=0.794):
            box(O, (1.141, 0.937, 0.161), ivory)
            for x in row(6, 0.189):
                box((x, 0, 0.009), (0.095, 0.952, 0.176), red)
        with fallen("Wheel", (0.864, 0.441), (0, 1.384, 0.057)):
            wheel(0.252, 0.108, cream, detail=0)
        if detail("Spilled kernels, bent crank and broken window panes"):
            for j in range(38):
                a = 2.399 * j
                x = 0.381 + 0.581 * cos(a) * (0.32 + j * 0.023)
                y = -0.473 + 0.549 * sin(a)
                r = rng().uniform(0.048, 0.086)
                ell(
                    (x, y, r * 0.823),
                    (r, r, r * 0.973),
                    [white, cream, lemon][j % 3],
                    n=8,
                )
                if j % 2:
                    ell((x - 0.036, y + 0.016, r * 1.54), r * 0.637, ivory, n=7)
            tube(
                [
                    (0.206, -0.009, 0.443),
                    (0.644, -0.081, 0.339),
                    (0.711, -0.136, 0.206),
                    (0.849, -0.157, 0.24),
                ],
                0.03,
                gun,
            )
            fragments(
                (0.044, -0.137, 0.001), 1.181, 0.912, 11, [ice, glass], 0.116, 0.021, 9
            )
    elif i == 6:
        for j, (x, y, z, rot) in enumerate(
            [
                (-0.252, 0.203, 0, 0),
                (-0.207, 0.161, 0.177, 0.113),
                (0.447, 0.19, 0.014, 0.124),
                (0.09, -0.49, 0.004, -0.037),
            ]
        ):
            with fallen("Crust" + str(j), (x, y), (rot, 0.123 * j, 0.77 * j), height=z):
                cyl((0, 0, 0.091), 0.411, 0.172, clay, r2=0.476, n=24)
                cyl((0, 0, 0.167), 0.466, 0.049, cherry)
                arc(
                    (0, 0, 0.197),
                    0.46,
                    0.041,
                    honey,
                    -0.32,
                    4.401 if j > 1 else T - 0.344,
                    Z,
                    n=22,
                )
                if detail(
                    "Snapped pastry strips, toasted rim and glossy berry filling"
                ):
                    for k in sides:
                        for t in row(5, 0.144):
                            length = sqrt(0.826 - 4 * t * t)
                            if j > 1:
                                length *= 0.569 + 0.223 * abs(sin(17 * t))
                            box(
                                (
                                    t if k == 1 else 0,
                                    0 if k == 1 else t,
                                    0.202 + k * 0.012,
                                ),
                                (
                                    0.071 if k == 1 else length,
                                    0.069 if k < 0 else length,
                                    0.029,
                                ),
                                oak if k < 0 else honey,
                                rot=(0, 0, rot * k),
                            )
        spill((0.619, -0.519, 0), 0.746, 0.484, cherry, 0.057, 9, coral)
        if detail("Apricot crust crumbs and displaced berries"):
            for j in range(6):
                ell(
                    (0.714 + 0.214 * cos(j), -0.669 + 0.158 * sin(j), 0.091),
                    0.068,
                    wine,
                )
            fragments(
                (-0.04, -0.096, 0),
                1.261,
                1.017,
                19,
                [oak, honey, clay],
                0.076,
                0.044,
                9,
            )
    elif i == 7:
        profile = [
            (0.281, 0),
            (0.521, 0.114),
            (0.627, 0.421),
            (0.611, 0.695),
            (0.392, 1.077),
            (0.266, 1.474),
            (0.166, 1.556),
        ]
        for t in sides:
            with fallen(
                "Half" + str(1 if t < 0 else 2),
                (0.653 * t, -0.487),
                (1.859, 0.093 * t, 0.159 * t),
            ):
                n = 13 if refined() else 8
                vs = [
                    (r * cos(j * P / n), -r * sin(j * P / n), z)
                    for r, z in profile
                    for j in range(n + 1)
                ]
                fs = [
                    (k, k + n + 1, k + n + 2, k + 1)
                    for i0 in range(len(profile) - 1)
                    for k in range(i0 * (n + 1), i0 * (n + 1) + n)
                ]
                fs.extend(
                    [
                        tuple(range(n + 1)),
                        tuple(reversed(range(len(vs) - n - 1, len(vs)))),
                    ]
                )
                mesh(vs, fs, lime)
                outline = [(-r, z) for r, z in profile] + [
                    (r, z) for r, z in reversed(profile)
                ]
                poly(outline, 0, 0.008, lime, F)
                with at((0, 0.005, 0.027), scale=(0.935, 1, 0.971)):
                    poly(outline, 0, 0.006, ivory, F)
                if t == 1:
                    stick((0, 0, 1.491), (0.173, 0, 1.893), 0.057, bark)
                    leafbud((0.069, 0, 1.751), 0.561, green, (-0.133, 0, -1.167))
                if detail("Cut faces, pair of seeds, green skin and woody stem"):
                    ell((0, 0.012, 0.512), (0.267, 0.015, 0.318), cream)
                    for u in sides:
                        ell(
                            (0.116 * u, 0.022, 0.527),
                            (0.049, 0.026, 0.109),
                            choc,
                            (0, -u * 0.408, 0),
                        )
        spill((0, 0, 0), 0.951, 0.547, lemon, 0.034)
    elif i == 8:
        for j in range(6):
            x, y, a = [
                (-0.747, 0.139, -0.791),
                (-0.431, 0.346, -0.146),
                (-0.119, 0.446, 0.187),
                (0.273, 0.212, 0.342),
                (0.674, -0.141, 0.393),
                (-0.207, -0.46, -1.061),
            ][j]
            with fallen("Carrot" + str(j), (x, y), (-1.422, 0, a)):
                cyl(O, 0.036, 0.984, orange, r2=0.151, n=12)
                for u in (-1, 0, 1):
                    leafbud((0, 0, 0.427), 0.571, leaf, (1.283, 0, u * 1.689))
                if detail("Exposed ends, growth rings and a severed tie"):
                    for z in row(4, 0.181):
                        ring((0, 0, z), 0.094 + 0.117 * z, 0.01, clay, n=12, k=5)
        with at((0.151, -0.773, 0.046), scale=(1, 0.338, 1)):
            arc(O, 0.443, 0.041, sand, -0.742, 4.172, Z, n=19)
    else:
        with fallen("Wrapper", (-0.259, 0.109), (0.235, 0.279, -0.102)):
            cyl((0, 0, 0.231), 0.386, 0.477, coral, r2=0.562, n=22)
            ell((0, 0, 0.481), (0.569, 0.526, 0.233), honey, n=20)
            for x, y in circle(18):
                stick(
                    (0.382 * x, 0.382 * y, 0.029),
                    (0.552 * x, 0.552 * y, 0.471),
                    0.022,
                    pink,
                )
        spill((0.507, -0.231, 0), 0.79, 0.634, blush, 0.098, 0, white)
        for j in range(4):
            r = 0.413 - 0.079 * j
            ell(
                (0.506 + 0.148 * j, -0.176 - 0.064 * j, 0.118 + 0.122 * j),
                (r, r, 0.158),
                blush,
            )
        with fallen("Candle", (0.174, -0.816), (0, 1.58, -0.246)):
            cyl(O, 0.057, 0.442, teal)
            stick((0, 0, 0.214), (0.021, 0, 0.314), 0.012, choc)
        if detail("Snuffed wick, spilled sugar stars and rainbow sprinkles"):
            for j in range(18):
                a = j * 2.401
                ell(
                    (
                        0.475 + 0.494 * cos(a),
                        -0.298 + 0.331 * sin(a),
                        0.091 + 0.018 * (j % 3),
                    ),
                    (0.049, 0.022, 0.018),
                    [red, gold, sky][j % 3],
                    (0, 0, a * 3),
                    n=7,
                )
            for x in row(3, 0.138):
                star((x + 0.471, -0.637, 0.131), 0.067, ivory, axis=Z)


def sandwich_bun(upper=True):
    if upper:
        ell((0, 0, 0.093), (0.689, 0.689, 0.314), honey, n=24)
        if detail("Sesame scatter follows the displaced crown"):
            for j in range(27):
                a = j * 2.399
                v = 0.154 + 0.909 * j / 27
                ell(
                    (
                        0.684 * sin(v) * cos(a),
                        0.684 * sin(v) * sin(a),
                        0.094 + 0.316 * cos(v),
                    ),
                    (0.02, 0.041, 0.017),
                    ivory,
                    (0, v, a),
                    n=8,
                )
    else:
        cyl((0, 0, 0.126), 0.662, 0.216, honey, b=0.086, n=24)
        cyl((0, 0, 0.253), 0.684, 0.079, leaf, n=24)
        for a, b in circle(14):
            ell((0.627 * a, 0.627 * b, 0.249), (0.136, 0.144, 0.067), lime, n=9)


@group(
    "picnic",
    "basket_roll deconstructed_burger maple_slide noodles_to_go wonky_fondue pavement_preserves pizza_avalanche tart_wedges",
)
def lunch(i, name):
    damage(
        [220, 221, 222, 223, 224, 225, 226, 228][i],
        [
            "Bread tumbled out",
            "Stack fell apart",
            "Syrup spill",
            "Cup overturned",
            "Bent fountain",
            "Broken jam crate",
            "Pile scattered",
            "Tart cracked into wedges",
        ][i],
    )
    if i == 0:
        with fallen("Basket", (-0.549, 0.363), (1.433, 0.427, -0.159)):
            basket(O, 0.563, 0.532, handle=False)
            ring((0, 0, 0.537), 0.568, 0.029, red)
            arc((0, 0, 0.523), 0.548, 0.031, bark, -0.025, 1.826)
        for j, (x, y, a) in enumerate(
            [
                (-0.551, -0.597, -0.717),
                (-0.101, -0.602, -0.29),
                (0.324, -0.168, 0.207),
                (0.723, 0.033, 0.376),
            ]
        ):
            with fallen("Baton" + str(j), (x, y), (1.517, 0.12 * j, a)):
                ell(O, (0.153, 0.159, 0.627), oak, n=16)
                if detail("Toasted scores, split wicker handle and flour mess"):
                    for z in row(4, 0.212):
                        ell(
                            (0.004, 0.146, z),
                            (0.117, 0.029, 0.037),
                            cream,
                            (0, 0.346, 0),
                        )
        fragments(
            (-0.138, -0.261, 0), 1.209, 0.861, 17, [oak, cream, sand], 0.041, 0.036, 9
        )
        with fallen("Handle", (-0.943, -0.652), (P / 2, 0, -0.097)):
            arc(O, 0.552, 0.031, bark, 1.938, P)
    elif i == 1:
        with at((-0.377, 0.254, -0.018)):
            sandwich_bun(False)
        with fallen("Patty", (-0.043, -0.169), (0.183, 0.264, -0.161), height=0.027):
            cyl(O, 0.696, 0.182, bark, n=24, b=0.058)
            box((0.091, 0.02, 0.095), (1.187, 1.133, 0.041), gold, 0.019, (0, 0, 0.348))
            cyl((0.221, 0.037, 0.169), 0.612, 0.093, red, n=24)
        with fallen("Top", (0.792, 0.286), (0.297, 0.346, -0.28), height=0.013):
            sandwich_bun()
        if detail("Ketchup streak, skewered flag and irregular grill marks"):
            spill((-0.333, -0.674, 0), 0.712, 0.321, cherry, 0.036, 6, coral)
            for j in range(6):
                ell(
                    (0.111 + 0.391 * cos(j), -0.642, 0.167),
                    (0.041, 0.03, 0.022),
                    nut,
                    n=7,
                )
            with fallen("Flag", (0.691, -0.688), (1.421, 0.307, -0.918)):
                cyl(O, 0.016, 0.623, oak)
                poly([(0, 0.116), (0.347, 0.233), (0, 0.319)], 0, 0.018, red, F)
    elif i == 2:
        cyl((-0.292, 0.112, 0.043), 0.651, 0.082, white, n=28)
        for j in range(8):
            if j < 4:
                x, y, z = -0.357 + j * 0.067, 0.104 - j * 0.049, 0.128 + 0.084 * j
                cyl((x, y, z), 0.487, 0.098, [oak, honey][j % 2], n=20, b=0.043)
            else:
                a = (j - 4) * 0.588
                with fallen(
                    "Flapjack" + str(j),
                    (0.328 + 0.21 * (j - 4), -0.277 - 0.246 * sin(a)),
                    (0.074, 0.363 - 0.041 * (j - 4), a),
                    height=0.036,
                ):
                    cyl(O, 0.49, 0.094, honey if j % 2 else oak, b=0.042, n=24)
        spill((0.676, -0.414, 0), 1.168, 0.683, wood, 0.05, 2, honey)
        if detail("Trailing maple syrup, slipped pat of butter and sticky drops"):
            for x, y, z in [(0.831, -0.551, 0.201), (-0.324, 0.119, 0.46)]:
                box((x, y, z), (0.229, 0.221, 0.083), lemon, 0.036, (0, 0.083, 0.338))
            curl(
                [
                    (-0.342, -0.13, 0.427),
                    (-0.011, -0.628, 0.497),
                    (-0.422, -0.514, 0.113),
                    (0.139, -0.744, 0.036),
                ],
                0.046,
                wood,
            )
            for j in range(5):
                ell(
                    (-0.422 + 0.121 * j, -0.456, 0.348 - 0.031 * j),
                    (0.053, 0.087, 0.109),
                    wood,
                )
    elif i == 3:
        with fallen("Cup", (-0.371, 0.279), (1.534, 0.127, 0.926)):
            lathe(
                O,
                [(0.473, 0), (0.623, 0.82), (0.572, 0.821), (0.427, 0.059)],
                red,
                n=24,
            )
            ring((0, 0, 0.829), 0.619, 0.044, cream)
            star((0, 0.562, 0.416), 0.201, ivory, axis=Y)
            with at((0, 0, 0.369)):
                poly(
                    [
                        (-0.497 * cos(a), -0.497 * sin(a))
                        for a in [j * 0.131 for j in range(4, 21)]
                    ],
                    0,
                    0.661,
                    orange,
                )
        spill((0.472, -0.296, 0), 0.929, 0.727, orange, 0.049, 7, gold)
        for j in range(11):
            with at(
                (0.53 + 0.184 * cos(j), -0.273 + 0.274 * sin(j), 0.057 + j * 0.012),
                (0, 0.032, j * 0.419),
                scale=(1.02, 0.711, 1),
            ):
                arc(
                    O, 0.296 + 0.133 * sin(j), 0.021, lemon, -0.537, 5.463, Z, n=20, k=6
                )
        if detail("Soft egg, split chopsticks and scallion curls in the broth"):
            for j in range(2):
                with fallen(
                    "Stick" + str(j),
                    (0.153 + j * 0.359, -0.94),
                    (0, 1.57, 0.266 - 0.413 * j),
                ):
                    cyl(O, 0.026, 0.992, oak, r2=0.019, n=10)
            ell((0.993, -0.373, 0.086), (0.193, 0.228, 0.053), white)
            ell((1.016, -0.366, 0.149), (0.096, 0.113, 0.057), gold)
            for j in range(11):
                a = j * 2.392
                ring(
                    (0.611 + 0.487 * cos(a), -0.317 + 0.312 * sin(a), 0.078),
                    0.037,
                    0.012,
                    leaf,
                    n=8,
                    k=4,
                )
    elif i == 4:
        cyl((-0.363, 0, 0.161), 0.491, 0.317, red, n=22)
        gauge((-0.363, -0.482, 0.183), 0.107)
        cyl((-0.363, 0, 0.362), 0.601, 0.102, choc, n=24)
        ring((-0.363, 0, 0.369), 0.592, 0.036, brass)
        tube(
            [
                (-0.363, 0, 0.391),
                (-0.301, 0, 0.681),
                (-0.03, 0.022, 0.804),
                (0.422, 0.009, 0.697),
            ],
            0.116,
            choc,
        )
        with fallen("Folds", (0.442, -0.036), (0.316, 1.806, -0.259), height=0.061):
            cyl((0, 0, 0.229), 0.119, 1.103, choc)
            for j in range(3):
                cyl(
                    (0, 0, -0.226 + 0.381 * j),
                    0.477 - 0.121 * j,
                    0.108,
                    choc,
                    b=0.043,
                    n=26,
                )
        spill((0.363, -0.127, 0), 1.211, 0.922, choc, 0.069, 4, clay)
        if detail("Viscous curtains of chocolate and broken brass foot controls"):
            for j in range(6):
                x = -0.853 + 0.178 * j
                y = -0.286 - 0.184 * sin(0.624 * j)
                r = 0.064 + 0.03 * sin(j) ** 2
                curl(
                    [
                        (x, y, 0.399),
                        (x, y - 0.246, 0.419),
                        (x, y - 0.193, 0.067),
                        (x + 0.077, y - 0.434, 0.049),
                    ],
                    r,
                    choc,
                )
            disk((-0.123, -0.486, 0.153), 0.084, 0.109, red)
    elif i == 5:
        with at((-0.17, 0.141, 0)):
            crushed_crate(O, 1.342, 0.973, 0.348)
        for j, x in enumerate(row(3, 0.399)):
            jar(
                (x - 0.168, 0.346, 0.049),
                0.176,
                0.582,
                [cherry, orange, purple][j],
                ivory,
                False,
            )
            for k in row(3, 0.083):
                box((x + k - 0.168, 0.344, 0.636), (0.039, 0.223, 0.017), red)
        with fallen("Marmalade", (0.28, -0.584), (1.413, 0.134, 1.226)):
            jar(O, 0.177, 0.583, orange, ivory, False)
        spill((-0.497, -0.558, 0), 0.756, 0.537, cherry, 0.043, 3, coral)
        spill((0.742, -0.169, 0), 0.489, 0.633, purple, 0.046, 4, lilac)
        if detail("Jar necks, fallen gingham lids and split preserves"):
            for x, y, h in [(-0.707, -0.552, 0.294), (0.807, -0.176, 0.153)]:
                shard_shell(
                    (x, y, 0.022),
                    0.17,
                    h,
                    glass,
                    0,
                    [0.34, 0.73, 0.48, 1, 0.51, 0.38, 0.34],
                    k=12,
                    th=0.019,
                )
                cyl((x + 0.179, y - 0.279, 0.047), 0.138, 0.053, ivory, n=16)
                for k in row(3, 0.072):
                    box((x + 0.179 + k, y - 0.279, 0.076), (0.036, 0.196, 0.019), red)
            fragments(
                (0.121, -0.177, 0), 1.099, 0.946, 16, [ice, glass], 0.061, 0.029, 4
            )
    elif i == 6:
        for j in range(11):
            if j < 5:
                x, y, z = -0.534 + 0.051 * j, 0.173 + 0.04 * cos(j), 0.057 + j * 0.103
                with at((x, y, z), (0, 0, 0.057 * j)):
                    box(O, (0.956, 0.956, 0.102), cream)
                    box((0, 0, 0.037), (0.972, 0.972, 0.036), red if j % 2 else green)
            else:
                k = j - 5
                x, y = 0.105 + 0.226 * k, -0.185 + 0.19 * cos(k * 0.899)
                with fallen(
                    "Box" + str(j),
                    (x, y),
                    (0.011, 0.298 - 0.048 * k, -0.237 + 0.084 * k),
                    height=max(0.004, 0.197 - 0.051 * k),
                ):
                    box(O, (0.956, 0.956, 0.102), cream)
                    box((0, 0, 0.039), (0.972, 0.972, 0.036), red if j % 2 else green)
        with fallen("Pizza", (0.047, -0.829), (0.126, -0.084, 0.283), height=0.013):
            wedge(O, 0.43, 0.046, honey, -0.187, 4.794)
            wedge((0, 0, 0.046), 0.391, 0.027, gold, -0.171, 4.767)
            if detail("Missing pepperoni slice, detached lid and leaked sauce"):
                for j in range(6):
                    cyl(
                        (0.24 * cos(j * 0.811), 0.245 * sin(j * 0.811), 0.071),
                        0.068,
                        0.019,
                        red,
                        n=10,
                    )
                arc((0, 0, 0.039), 0.406, 0.039, honey, -0.174, 4.741, Z, n=17)
        wedge((0.257, -0.88, 0.004), 0.424, 0.068, gold, 4.873, 5.96)
        cyl((0.389, -1.098, 0.077), 0.073, 0.021, red)
        with fallen("Lid", (-0.89, -0.627), (0.153, -0.333, 0.258)):
            box(O, (0.918, 0.918, 0.025), cream)
            disk((0, 0, 0.016), 0.291, 0.022, red, Z)
            star((0, 0, 0.034), 0.217, cream, 0.031, axis=Z)
    elif i == 7:
        for j, (a, b, x, y) in enumerate(
            [
                (-0.229, 1.598, 0.067, 0.032),
                (1.729, 3.946, -0.218, 0.107),
                (4.027, 5.466, -0.148, -0.187),
                (5.547, 6.046, 0.343, -0.26),
            ]
        ):
            with fallen(
                "Slice" + str(j),
                (x, y),
                (0.073 * j, 0.059 * j, -0.276 if j == 3 else 0),
            ):
                wedge(O, 0.671, 0.258, oak, a, b)
                wedge((0, 0, 0.249), 0.649, 0.066, ivory, a, b)
                for z in range(10):
                    ang = 0.141 + z * 0.644
                    if a + 0.139 < ang < b - 0.123:
                        berries((0.481 * cos(ang), 0.481 * sin(ang), 0.386), 0.131)
                if detail("Piped shell edges, berry juice and loose fruit"):
                    k = max(1, round((b - a) * 3.814))
                    for u in range(k):
                        t = a + (u + 0.5) * (b - a) / k
                        ell((0.647 * cos(t), 0.649 * sin(t), 0.251), 0.071, cream, n=8)
        spill((0.443, -0.213, 0), 0.921, 0.779, rose, 0.031, 6, blush)
        for j, p in enumerate(
            [(-0.28, -0.872, 0.121), (0.483, -0.675, 0.163), (0.869, 0.379, 0.128)]
        ):
            berries(p, 0.119)


def loose_keys(p, n=10):
    rd = rng()
    for j in range(n):
        x = p[0] + rd.uniform(-0.456, 0.456)
        y = p[1] + rd.uniform(-0.254, 0.254)
        box(
            (x, y, 0.023),
            (0.063 if j % 3 else 0.041, 0.197 if j % 3 else 0.124, 0.046),
            ivory if j % 3 else ink,
            0.007,
            (0, 0, rd.uniform(-1.4, 1.5)),
        )


def book_spill(p, k, c, rot=(P / 2, 0, 0), height=0):
    with fallen("Volume" + str(k), p, rot, height=height):
        box(O, (0.103, 0.413, 0.329), ivory)
        for t in sides:
            box((t * 0.062, 0, 0), (0.019, 0.44, 0.351), c)
        box((0, -0.21, 0), (0.14, 0.037, 0.349), c)
        for u in (-0.104, 0.127):
            box((0, -0.231, u), (0.139, 0.021, 0.031), gilt)


def wind_clock_gear(p, r, c, k):
    with at(p):
        ring(O, 0.848 * r, 0.105 * r, c, n=k)
        for j in range(k):
            with at(rot=(0, 0, j * T / k)):
                box((r * 0.963, 0, 0), (0.181 * r, 2.408 * r / k, 0.149 * r), c)
        ring(O, 0.166 * r, 0.067 * r, c, n=10, k=5)
        for x, y in circle(5):
            stick(
                (x * r * 0.179, y * r * 0.179, 0),
                (x * 0.796 * r, y * 0.796 * r, 0),
                r * 0.074,
                c,
                n=6,
            )


def tear(p, r):
    with at(p, scale=r):
        poly(
            [
                (-0.511, 0.067),
                (-0.369, 0.237),
                (-0.129, 0.094),
                (0.087, 0.186),
                (0.517, -0.116),
                (0.237, -0.186),
                (0.043, -0.097),
                (-0.231, -0.247),
            ],
            0,
            0.086,
            ink,
            F,
        )
        for j in range(5):
            x = -0.36 + 0.179 * j
            ell(
                (x, -0.071, 0.057 * sin(j * 2)),
                (0.143, 0.095, 0.163 - 0.014 * j),
                ivory,
                n=8,
            )
        for j in range(3):
            stick(
                (0.254 * j - 0.311, -0.124, 0.184),
                (0.214 * j - 0.249, -0.118, 0.274),
                0.013,
                cream,
                n=6,
            )


@group(
    "furniture",
    "concert_crash loose_wardrobe_doors ripped_sofa rocker_collapse runaway_drawers clockwork_spill collapsed_bunk broken_break library_tumble table_top_crack vanity_fracture piano_key_spill",
)
def moving_damage(i, name):
    ident = [230, 231, 232, 233, 234, 235, 236, 238, 239, 240, 242, 244][i]
    damage(
        ident,
        [
            "Front leg sheared",
            "Right door pulled from hinge",
            "Sagging frame and torn fabric",
            "Snapped rocker rail",
            "Jammed and ejected drawers",
            "Pendulum housing lost",
            "Upper berth collapsed",
            "Corner rail split",
            "Shelf failure",
            "Cracked bistro top",
            "Mirror shattered",
            "Keys and soundboard ejected",
        ][i],
    )
    if i == 0:
        # The left caster and the broken right front stub share the floor plane.
        profile = [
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
        with fallen("Body", (-0.17, 0.041), (-0.252, 0.342, -0.233), height=0.061):
            poly(profile, 0, 0.313, choc)
            keyboard((-0.233, -0.896, -0.058), 1.074, 18)
            with at((0.539, -0.897, -0.186), (0.064, 0.403, -0.091)):
                keyboard(O, 0.478, 6)
            if detail("Strained brass strings, split piano rail and detached keys"):
                for j, x in enumerate(row(19, 0.072)):
                    curl(
                        [
                            (x, -0.601, 0.166),
                            (x + 0.093 * sin(j), -0.417, 0.243 + 0.16 * (j % 5 == 0)),
                            (x - 0.067, 0.277 - x * 0.571, 0.17),
                        ],
                        0.009,
                        brass,
                        n=5,
                    )
                split_board((-0.211, -0.731, 0.168), 1.071, 0.164, 0.044, bark)
                with at((-0.921, 0.091, 0.17), (0.222, -0.662, 0.063)):
                    poly(
                        [(x + 0.8, y) for x, y in profile[:7]]
                        + [(0.289, 0.996), (0.018, 0.639)],
                        0,
                        0.064,
                        ink,
                    )
        for p, q in [
            ((-0.827, -0.553, 0.068), (-0.871, -0.436, 0.518)),
            ((-0.581, 0.99, 0.062), (-0.297, 0.978, 0.203)),
        ]:
            stick(p, q, 0.065, choc, 0.11)
            ell(p, 0.067, gilt)
        with fallen("BrokenFoot", (0.941, -0.391), (0.071, 1.511, -0.894)):
            cyl(O, 0.076, 0.61, choc, r2=0.114)
            ell((0, 0, -0.268), 0.095, brass)
        loose_keys((0.317, -1.069), 12)
    elif i == 1:

        def rack(v, key):
            x, y, z = v
            return (x + 0.178 * z, y + 0.053 * z, z)

        with at((-0.396, 0.242, 0)):
            copy_mesh(231, exclude=["Door_R"], mapper=rack)
            stick((-0.443, 0, 1.689), (0.896, 0, 1.689), 0.036, wood)
            for j in range(3):
                with at((0.477 + 0.169 * j, 0, 1.543), (0, 0.157, j * 0.333 + 0.694)):
                    arc((0, 0, 0.083), 0.068, 0.016, gun, -0.847, 3.509)
                    tube(
                        [(0, 0, 0), (-0.262, 0, -0.184), (0.26, 0, -0.192), (0, 0, 0)],
                        0.023,
                        honey,
                        n=6,
                    )
        with fallen(
            "Door",
            (0.858, -0.191),
            (1.479, -0.057, 0.209),
            origin=(0.309, -0.371, 1.046),
        ):
            copy_mesh(231, only=["Door_R"])
        if detail("Bent clothes rail, loose hangers and missing hinge scars"):
            for z in (0.409, 1.512):
                box(
                    (0.269 + 0.179 * z, -0.169 + 0.052 * z, z),
                    (0.131, 0.061, 0.174),
                    brass,
                )
                for t in sides:
                    disk(
                        (0.264 + 0.181 * z, -0.199 + 0.049 * z, z + 0.047 * t),
                        0.014,
                        0.023,
                        ink,
                    )
            fragments(
                (0.211, -0.386, 0),
                1.017,
                0.739,
                12,
                [bark, wood, sand],
                0.112,
                0.041,
                11,
            )
    elif i == 2:
        box((0, 0, 0.246), (2.071, 0.947, 0.239), pine, 0.091, (0.066, 0.081, 0.004), 2)
        for t in sides:
            for u in sides:
                cyl(
                    (0.871 * t, 0.357 * u, 0.137 - 0.066 * t),
                    0.073,
                    0.281 - 0.101 * t,
                    bark,
                )
            box(
                (0.946 * t, 0.017, 0.481),
                (0.266, 0.948, 0.621),
                teal,
                0.129,
                (0, t * 0.22, 0),
                3,
            )
            cyl((t * 1.006, -0.073, 0.735), 0.159, 0.927, teal, Y, b=0.067)
        for j, x in enumerate(row(3, 0.596)):
            box(
                (x, 0.336, 0.703 - 0.102 * j),
                (0.591, 0.347, 0.914),
                teal,
                0.154,
                (-0.151 - 0.19 * (j == 2), 0.071 * j, 0.018),
                3,
            )
            if j != 2:
                box(
                    (x, -0.109, 0.451 - 0.079 * j),
                    (0.596, 0.781, 0.224),
                    tone(teal, 1.085),
                    0.096,
                    (0, 0.119, 0.06),
                    2,
                )
        with fallen("Seat", (0.769, -0.743), (0.367, 0.251, 0.359)):
            box(O, (0.59, 0.777, 0.224), teal, 0.1, k=2)
            for j in range(3):
                ell(
                    (0.119, -0.271 + 0.117 * j, 0.114),
                    (0.067, 0.12, 0.084),
                    cream,
                    n=10,
                )
        if detail(
            "Loose stuffing, springs pushing through and discarded scatter pillow"
        ):
            tear((-0.591, 0.151, 0.839), 0.489)
            for t in sides:
                tube(
                    [
                        (
                            0.612 + 0.112 * cos(j * 0.618),
                            -0.16 + 0.145 * t + 0.111 * sin(j * 0.618),
                            0.286 + 0.011 * j,
                        )
                        for j in range(31)
                    ],
                    0.015,
                    gun,
                    n=6,
                )
            with fallen("Pillow", (-0.489, -0.698), (1.122, 0.081, -0.457)):
                box(O, (0.41, 0.207, 0.439), gold, 0.101, k=3)
            for j in range(9):
                a = j * 2.399
                ell(
                    (-0.171 + 0.514 * cos(a), -0.816 + 0.237 * sin(a), 0.036),
                    (0.097, 0.063, 0.047),
                    ivory,
                    n=9,
                )
    elif i == 3:
        with fallen("Rocker", (-0.163, 0), (-0.141, 0.388, -0.202)):
            planks(O, (0.681, 0.652, 0.081), oak)
            for t in sides:
                h = -0.423 if t < 0 else -0.184
                for u in sides:
                    stick(
                        (t * 0.284, u * 0.227, h),
                        (t * 0.297, u * 0.224, 0.261),
                        0.034,
                        bark,
                    )
                box((0.291 * t, 0, 0.273), (0.081, 0.619, 0.067), wood)
                if t < 0:
                    curl(
                        [
                            (-0.281, -0.532, -0.296),
                            (-0.281, 0, -0.591),
                            (-0.281, 0.622, -0.294),
                        ],
                        0.047,
                        wood,
                    )
            for j, x in enumerate(row(7, 0.095)):
                stick(
                    (x, 0.269, 0.017),
                    (x - 0.047 * j, 0.33, 0.122 + 0.179 * (j % 3)),
                    0.021,
                    oak,
                )
            box((0, -0.029, 0.112), (0.548, 0.578, 0.136), red, 0.066, k=2)
            for x in row(4, 0.129):
                box((x, -0.027, 0.18), (0.056, 0.509, 0.013), blush)
        with fallen("Runner", (0.511, -0.117), (0.117, 0.971, -0.213)):
            curl([(0, -0.531, 0.187), (0, 0, -0.129), (0, 0.626, 0.192)], 0.051, wood)
        with fallen("TopRail", (-0.221, 0.548), (0.302, 0.175, 0.532)):
            split_board(O, 0.717, 0.184, 0.091, wood)
            if detail("Jagged head rail, split spindles and stray dowels"):
                for x in row(3, 0.111):
                    cyl((x, -0.262, 0), 0.021, 0.417, oak, Y, n=8)
        fragments(
            (0.093, 0.091, 0), 0.77, 0.722, 11, [oak, bark, sand], 0.068, 0.033, 3
        )
    elif i == 4:
        copy_mesh(
            234,
            exclude=["Drawer_1B", "Drawer_2A", "Drawer_2B"],
            mapper=lambda v, k: (v.x, v.y - 0.229 if k == "Drawer_0B" else v.y, v.z),
        )
        for idx, tag in enumerate(["Drawer_1B", "Drawer_2A", "Drawer_2B"]):
            with fallen(
                "Loose" + str(idx),
                [(0.698, -0.976), (-0.573, -0.866), (-0.196, -1.367)][idx],
                [
                    (0.082, 0.061, 0.282),
                    (-0.046, 0.121, -0.217),
                    (0.113, -0.169, 0.317),
                ][idx],
                height=0.103 if idx == 2 else 0,
            ):
                box(O, (0.771, 0.818, 0.187), sky)
                box((0, 0, 0.089), (0.677, 0.694, 0.034), navy)
                box((0, -0.427, 0), (0.711, 0.053, 0.151), ice)
                ell((0, -0.477, 0), (0.079, 0.046, 0.041), brass)
                if detail("Detached drawers with loose linen and split runners"):
                    for j in range(2):
                        box(
                            (0.163 * (-1) ** j, 0.043 * j, 0.151),
                            (0.281, 0.499, 0.116),
                            [ivory, red, green][(idx + j) % 3],
                            0.056,
                            rot=(0, 0, 0.196 * j),
                            k=2,
                        )
        split_board((0.307, -0.784, 0.019), 1.174, 0.046, 0.041, oak, (0, 0, 0.719))
    elif i == 5:
        with fallen(
            "Cabinet", (-0.438, 0.108), (-1.56, 0.074, -1.264), origin=(0, 0, 1.116)
        ):
            copy_mesh(235, exclude=["Pendulum"])
        with fallen(
            "Pendulum",
            (0.398, -0.667),
            (-1.478, 0.149, 0.671),
            origin=(0, -0.241, 0.832),
        ):
            copy_mesh(235, only=["Pendulum"])
        if detail("Exposed clockwork, dropped weights and splintered glass"):
            for j, (x, y, r) in enumerate(
                [
                    (-0.377, -0.644, 0.198),
                    (-0.034, -0.414, 0.129),
                    (0.768, -0.369, 0.187),
                ]
            ):
                wind_clock_gear((x, y, 0.023), r, brass, 11 + j * 2)
            for t in sides:
                with at((0.837, -0.161 + 0.194 * t, 0.081), (0, 0, 0.157)):
                    cyl(O, 0.083, 0.451, copper, X)
                    for side in sides:
                        cyl((side * 0.187, 0, 0), 0.092, 0.049, brass, X)
            fragments(
                (0.227, 0.018, 0), 1.21, 0.971, 13, [ice, glass, brass], 0.117, 0.019, 4
            )
    elif i == 6:
        for t in sides:
            for u in sides:
                h = 1.473 if t < 0 else 0.672 + 0.129 * u
                cyl((0.973 * t, 0.447 * u, h * 0.5), 0.062, h, wood)
        for j in range(2):
            with at(
                (0, 0.137 * j, 0.313 + 0.763 * j), (0.121 * j, 0.366 * j, 0.115 * j)
            ):
                box(O, (2.128, 0.913, 0.131), red)
                box((0, 0, 0.151), (1.942, 0.848, 0.172), ice, 0.081, k=2)
                box((0.212, 0, 0.273), (1.234, 0.861, 0.142), sky, 0.066, k=2)
                if j == 0:
                    box((-0.691, 0, 0.276), (0.391, 0.71, 0.161), white, 0.071, k=2)
        with fallen("Ladder", (-0.031, -0.841), (1.54, 0.12, 1.111)):
            for t in sides:
                cyl((t * 0.212, 0, 0), 0.041, 1.762, wood)
            if detail("Ladder rungs, slipped pillow and snapped upper bunk guard"):
                for z in row(6, 0.269):
                    cyl((0, 0, z), 0.042, 0.427, oak, X)
        split_board(
            (-0.369, -0.376, 1.587), 1.292, 0.139, 0.077, red, (1.59, 0.347, 0.157)
        )
        for x in (-0.957, -0.173):
            stick(
                (x, -0.337, 1.053 - 0.37 * x),
                (x, -0.376 + 0.151 * (x + 0.369), 1.575 - 0.36 * (x + 0.369)),
                0.043,
                red,
            )
        stick((0.814, -0.442, 0.587), (0.884, -0.279, 0.797), 0.064, wood)
        with fallen("Pillow", (-1.251, 0.192), (0.557, 0.203, 0.177)):
            box(O, (0.397, 0.712, 0.16), ivory, 0.077, k=2)
    elif i == 7:
        with at((-0.063, 0, 0.561), (0, 0.334, 0)):
            box(O, (2.517, 1.358, 0.251), wood, 0.063)
            box((0, 0, 0.137), (2.311, 1.189, 0.044), green)
            for t in sides:
                box((1.192 * t, 0, 0.172), (0.151, 1.341, 0.113), bark)
                if t > 0:
                    box((0, t * 0.619, 0.172), (2.476, 0.127, 0.112), bark)
                else:
                    split_board((-0.367, t * 0.619, 0.172), 1.748, 0.127, 0.112, bark)
                for u in row(3, 1.132):
                    cyl((u, t * 0.584, 0.226), 0.087, 0.032, ink)
        for t in sides:
            stick(
                (-1.136, 0.517 * t, 0.057), (-1.03, 0.477 * t, 0.93), 0.067, bark, 0.107
            )
            ell((-1.136, 0.517 * t, 0.057), 0.073, bark)
            stick(
                (0.936, 0.428 * t, 0.225), (1.358, t * 0.667, 0.081), 0.094, bark, 0.081
            )
        if detail("Balls rolling off the split cushion, broken rack and cue"):
            for j in range(16):
                x = 1.417 + 0.527 * cos(j * 2.381) * (0.521 + 0.033 * j)
                y = -0.377 + 0.53 * sin(j * 2.381)
                ell(
                    (x, y, 0.048),
                    0.048,
                    [red, sky, white, ink, gold, rose][j % 6],
                    n=11,
                )
            stick(
                (-0.88, -0.884, 0.021), (0.411, -1.031, 0.022), 0.019, sand, 0.009, n=8
            )
            stick((1.198, 0.073, 0.261), (1.011, 0.398, 0.291), 0.022, oak)
            stick((1.099, -0.271, 0.235), (1.211, 0.086, 0.264), 0.022, oak)
    elif i == 8:
        with at((-0.107, 0.291, 0), (0, 0, -0.139)):
            for t in sides:
                box(
                    (t * 0.649 + 0.123, 0, 0.916),
                    (0.107, 0.523, 1.857),
                    oak,
                    0.022,
                    (0, 0.149, 0),
                )
                box(
                    (0.123 * (t + 1), 0, 0.952 + 0.835 * t), (1.453, 0.541, 0.099), wood
                )
            box((0.117, 0.236, 0.926), (1.262, 0.041, 1.662), bark, rot=(0, 0.117, 0))
            for j in range(3):
                box(
                    (0.127, 0, 0.528 + 0.418 * j),
                    (1.191, 0.526, 0.061),
                    wood,
                    rot=(0, [0.132, -0.397, 0.223][j], 0),
                )
            if detail("Books jammed in the case, leafed pages and fallen bindings"):
                for u, x in enumerate(row(7, 0.136)):
                    with at((0.156 + x, 0, 0.183)):
                        box(
                            O,
                            (0.122, 0.419, 0.249),
                            [teal, cherry, green, oak][u % 4],
                            rot=(0, 0.183, 0),
                        )
                        box((0.018, -0.214, 0.079), (0.126, 0.022, 0.023), gilt)
        for j in range(10):
            a = j * 2.399
            book_spill(
                (0.814 * cos(a), -0.629 + 0.396 * sin(a)),
                j,
                [red, pine, sky, navy, honey][j % 5],
                (0.043, 1.529, a),
            )
        with at((0.231, -1.09, 0.069), rot=(0, 0, 0.347)):
            for t in sides:
                box(
                    (0.139 * t, 0, 0),
                    (0.303, 0.442, 0.074),
                    ivory,
                    rot=(0, t * -0.222, 0),
                )
    elif i == 9:
        cyl((-0.433, 0.121, 0.063), 0.393, 0.111, gun)
        stick((-0.422, 0.117, 0.11), (-0.399, 0.098, 0.388), 0.069, teal)
        stick((-0.399, 0.098, 0.388), (-0.073, 0.029, 0.692), 0.069, teal)
        for j, (a, b, x, y, tilt, z) in enumerate(
            [
                (0.094, 3.921, -0.193, 0.09, 0.294, 0.414),
                (4.037, 6.204, 0.061, -0.213, 0.166, 0),
            ]
        ):
            with fallen(
                "Top" + str(j), (x, y), (tilt, 0.291 - 0.131 * j, 0.236 * j), height=z
            ):
                wedge(O, 0.581, 0.091, ivory, a, b)
                arc((0, 0, 0.074), 0.578, 0.024, brass, a, b, Z, 18)
                if detail("Tile rosettes, smashed cup and espresso spill"):
                    for k in range(14):
                        u = k * T / 14
                        if a + 0.071 < u < b - 0.087:
                            cyl(
                                (0.457 * cos(u), 0.457 * sin(u), 0.098),
                                0.083,
                                0.022,
                                teal,
                                n=6,
                            )
        spill((0.442, -0.376, 0), 0.419, 0.227, choc)
        with fallen("Cup", (0.551, -0.228), (0.156, 1.481, 0.217)):
            pitcher(O, 0.077, 0.134, cherry)
        fragments(
            (0.279, -0.561, 0), 0.487, 0.311, 11, [coral, red, ivory], 0.061, 0.026, 4
        )
    elif i == 10:
        legs_table(O, 1.207, 0.581, 0.765, white, blush)
        for t in sides:
            box((t * 0.478, 0.121, 0.974), (0.064, 0.087, 0.506), white)
            with at((t * 0.476, 0.119, 1.161)):
                bolt(O, 0.049, F, brass)
        with fallen("Frame", (0.153, -0.611), (-1.351, 0.162, 0.426)):
            with at(scale=(0.918, 1, 1)):
                disk(O, 0.538, 0.083, rose, n=24)
                disk((0, -0.033, 0), 0.463, 0.039, gun, n=24)
                for j in range(7):
                    with at((0, -0.063, 0), (0, j * T / 9, 0)):
                        wedge_pts = [
                            (0.04, 0.048),
                            (0.408, 0.023),
                            (0.361, 0.242),
                            (0.306, 0.264),
                            (0.187, 0.258),
                        ]
                        poly(wedge_pts, 0, 0.022, chrome if j % 3 else steel, F)
                for x, y in circle(12):
                    ell((x * 0.495, -0.041, 0.49 * y), 0.047, lamp)
        if detail("Fractured radial mirror, loose bulbs and spilled perfume"):
            fragments(
                (0.101, -0.567, 0),
                0.986,
                0.648,
                15,
                [chrome, glass, ice],
                0.123,
                0.024,
                8,
                spec=white,
            )
            for j in range(3):
                ell((-0.481 + j * 0.173, -0.438 - 0.071 * j, 0.049), 0.052, lamp)
            with fallen("Bottle", (-0.304, -0.008), (0, 1.442, 0.176), height=0.763):
                bottle(O, 0.073, 0.234, rose)
    elif i == 11:
        box((0, 0.157, 0.618), (1.474, 0.424, 1.218), umber)
        box((0, -0.046, 0.942), (1.287, 0.091, 0.47), choc)
        for t in sides:
            box((t * 0.686, -0.198, 0.388), (0.147, 0.341, 0.734), wood)
        with at((-0.336, -0.203, 0.631), (0.234, 0.17, 0)):
            keyboard(O, 0.836, 15)
        with fallen("Treble", (0.518, -0.541), (0.337, 0.311, -0.204)):
            keyboard(O, 0.618, 8)
        with at((-0.146, 0.174, 1.226), (0, 0.101, 0.147)):
            split_board(O, 1.504, 0.486, 0.089, bark)
        if detail("Splayed hammers, slack brass wires and scattered ivory keys"):
            for j, x in enumerate(row(18, 0.069)):
                stick(
                    (x, -0.108, 0.774),
                    (x + 0.084 * sin(j * 0.86), -0.091, 1.161),
                    0.01,
                    brass,
                    n=5,
                )
                ell(
                    (x, -0.144, 0.789 + 0.029 * cos(j)),
                    (0.026, 0.064, 0.064),
                    sand,
                    n=8,
                )
            loose_keys((-0.128, -0.694), 11)
            fragments(
                (0.423, -0.301, 0),
                0.653,
                0.527,
                11,
                [wood, bark, honey],
                0.073,
                0.033,
                9,
            )


def chipped_plate(pos, r, rot, a, b, c):
    with fallen("Dish" + str(len(sculpt.model.parts)), pos, rot):
        with at(scale=r):
            wedge(O, 0.947, 0.071, white, a, b)
            wedge((0, 0, 0.05), 1, 0.09, ivory, a, b, 0.813)
            arc((0, 0, 0.141), 0.919, 0.034, c, a, b, Z, max(3, round(4 * (b - a))), 6)
            if detail("Ragged cut, cobalt lip and hand-painted leaf pattern"):
                for j in range(5):
                    u = a + (b - a) * (0.181 + 0.164 * j)
                    ell(
                        (0.612 * cos(u), 0.612 * sin(u), 0.066),
                        (0.113, 0.054, 0.029),
                        c,
                        (0, 0, u + 0.658),
                        n=7,
                    )


def broken_pane(points, y, c, th=0.034, edge=ice):
    poly(points, -y, th, c, F)
    if edge:
        for (x, z), (x1, z1) in zip(points, points[1:] + points[:1]):
            stick((x, y, z), (x1, y, z1), 0.22 * th, edge, n=6)


def broken_globe(p, r, c):
    with at(p, scale=r):
        shard_shell(
            O,
            [0.728, 0.848, 0.939, 0.98, 1, 0.96, 0.87, 0.769, 0.593, 0.341],
            1.318,
            c,
            0.012,
            [
                0.184,
                0.563,
                0.379,
                0.986,
                0.731,
                0.878,
                0.413,
                0.582,
                0.223,
                0.316,
                0.147,
                0.218,
                0.184,
            ],
            k=24,
            th=0.047,
            trim=ice,
        )


@group(
    "glassware",
    "tangled_crystal decanter_neck porcelain_fan cracked_looking_glass petal_panes crushed_pleats afternoon_tea marble_chips fallen_amphora filament_box snowglobe_thaw aquarium_leak",
)
def fragile_damage(i, name):
    id_ = [246, 247, 248, 249, 250, 251, 252, 253, 255, 256, 258, 303][i]
    damage(
        id_,
        [
            "Bent chandelier arms",
            "Snapped diamond-cut neck",
            "Shattered stack",
            "Frame and silvering failed",
            "Broken leaded panels",
            "Shade crushed",
            "Tray upset",
            "Display sculpture split",
            "Broken redware handles",
            "Crunched load of bulbs",
            "Leaking dome",
            "Tank front chipped; water retained below break",
        ][i],
    )
    if i == 0:
        lathe(
            O,
            [
                (0.19, 0),
                (0.219, 0.131),
                (0.093, 0.199),
                (0.059, 0.472),
                (0.182, 0.566),
                (0.049, 0.737),
            ],
            brass,
        )
        for j, (x, y) in enumerate(circle(8)):
            h = [0.281, 0.101, 0.266, 0.477, 0.269, 0.211, 0.083, 0.157][j]
            a = j * T / 8
            b = a + 0.097 * sin(11 * j)
            end = (0.766 * cos(b), 0.766 * sin(b), h)
            curl(
                [
                    (0, 0, 0.154),
                    (0.236 * x, 0.274 * y, 0.054),
                    (0.711 * x, 0.579 * y, 0.039),
                    end,
                ],
                0.033,
                brass,
            )
            with at(end, (-0.42 * (j % 3), j % 2 * 0.706, a - 0.131)):
                cyl(O, 0.109, 0.063, gilt)
                if j in (1, 4, 7):
                    cyl((0, 0, 0.119), 0.051, 0.231, ivory)
        if detail("Bent chain links, broken candlesticks and crystal pendants"):
            for j in range(6):
                ring(
                    (0.091 * j, 0, 0.746 - 0.086 * j),
                    0.089,
                    0.014,
                    gun,
                    Y if j % 2 else X,
                    n=10,
                    k=5,
                )
            stick((0.378, 0, 0.379), (0.699, 0.026, 0.279), 0.022, gun)
            for j in range(5):
                a = j * 2.377
                with fallen(
                    "Candle" + str(j),
                    (0.899 * cos(a), 0.916 * sin(a)),
                    (0, 1.473, a + 0.673),
                ):
                    cyl(O, 0.051, 0.261, ivory)
                    stick((0, 0, 0.12), (0.017, 0, 0.198), 0.009, choc)
            fragments(O, 1.114, 1.041, 21, [ice, glass, brass], 0.067, 0.051, 9)
    elif i == 1:
        with at((-0.217, 0.058, 0)):
            lathe(
                O,
                [
                    (0.198, 0.001),
                    (0.242, 0.081),
                    (0.221, 0.136),
                    (0.342, 0.383),
                    (0.373, 0.547),
                    (0.341, 0.624),
                    (0.331, 0.48),
                    (0.173, 0.149),
                ],
                ice,
                n=24,
            )
            shard_shell(
                (0, 0, 0.544),
                [0.373, 0.356, 0.331, 0.204, 0.154],
                0.403,
                ice,
                0,
                [0.239, 0.814, 0.639, 1, 0.679, 0.391, 0.611, 0.186, 0.239],
                th=0.039,
                k=23,
            )
            for j in range(9):
                with at(rot=(0, 0, j * T / 12)):
                    poly(
                        [(-0.069, 0.486), (0, 0.339), (0.067, 0.489), (0, 0.659)],
                        0.346,
                        0.046,
                        aqua,
                        F,
                    )
        with fallen("Neck", (0.503, -0.186), (1.241, 0.099, 0.502)):
            shard_shell(
                O,
                [0.246, 0.146, 0.152, 0.199],
                0.314,
                ice,
                [0.23, 0.439, 0.01, 0.316, 0.07, 0.384, 0.23],
                1,
                th=0.034,
                k=15,
            )
            ring((0, 0, 0.314), 0.197, 0.021, gilt)
            ring((0, 0, 0.196), 0.157, 0.033, teal)
        if detail(
            "Detached blue neck ring, diamond faces and a trail of cut-glass slivers"
        ):
            spill((0.126, -0.316, 0), 0.827, 0.411, water, 0.019, 0, ice)
            fragments(
                (0.081, -0.227, 0),
                0.951,
                0.751,
                18,
                [ice, aqua, glass],
                0.101,
                0.046,
                13,
                spec=white,
            )
    elif i == 2:
        for j in range(6):
            with at(
                (-0.291 + 0.024 * j, 0.16 - 0.043 * j, j * 0.063), (0, 0.051 * j, 0.081)
            ):
                lathe(
                    O,
                    [
                        (0.226, 0),
                        (0.261, 0.018),
                        (0.384, 0.083),
                        (0.393, 0.102),
                        (0.375, 0.117),
                        (0.24, 0.049),
                    ],
                    white,
                    20,
                )
                ring((0, 0, 0.109), 0.386, 0.009, blue)
        for j in range(7):
            a = j * 2.399
            chipped_plate(
                (0.151 + 0.701 * cos(a), -0.113 + 0.598 * sin(a)),
                0.381,
                (0.111 * (j % 3), -0.221 * j / 7, a + 0.174),
                -0.91,
                1.026 + 0.35 * (j % 2),
                blue,
            )
        if detail("Scattered ceramic fragments and surviving floral saucer motif"):
            fragments(
                (0.19, -0.241, 0),
                1.171,
                0.786,
                18,
                [ivory, white, ice],
                0.084,
                0.024,
                13,
                spec=blue,
            )
            flower((-0.199, -0.033, 0.381), 0.144, sky, orange, 6, (0, 0.197, 0))
    elif i == 3:
        for t in sides:
            box((0.561 * t, 0, 0.067), (0.223, 0.687, 0.123), brass)
            box(
                (0.561 * t, 0, 0.281 - 0.127 * t),
                (0.079, 0.14, 0.416 - 0.253 * t),
                wood,
            )
        with fallen("Glass", (0.164, -0.368), (-1.094, -0.162, 1.13)):
            with at(scale=(0.619, 1, 1)):
                disk(O, 1.009, 0.113, gilt, n=30)
                disk((0, -0.046, 0), 0.942, 0.047, ink, n=26)
                for j in range(9):
                    a = 0.163 + j * T / 9
                    pts = [
                        (0.091, 0.049),
                        (0.89 * sin(a), 0.89 * cos(a)),
                        (0.907 * sin(a + 0.315), 0.907 * cos(a + 0.315)),
                        (0.917 * sin(a + 0.644), 0.917 * cos(a + 0.644)),
                    ]
                    if j != 4:
                        poly(pts, 0.082, 0.023, chrome if j % 3 else steel, F)
                ring((0, -0.051, 0), 0.969, 0.056, brass, F, n=30)
            for t in sides:
                arc((t * 0.171, 0, 1.013), 0.131, 0.032, brass)
            star((0, -0.014, 1.031), 0.154, brass, 0.071)
        if detail("Radial silver shards, wrenched pins and gilding chips"):
            fragments(
                (0.144, -0.147, 0),
                1.381,
                0.827,
                19,
                [chrome, steel, gilt],
                0.112,
                0.023,
                4,
                spec=white,
            )
            for t in sides:
                disk((0.561 * t, 0, 0.469 - 0.252 * t), 0.089, 0.139, brass, X)
    elif i == 4:
        box((0, 0, 0.091), (1.293, 0.184, 0.164), slate)
        for t in sides:
            box(
                (0.608 * t, 0, 0.739 + 0.102 * t),
                (0.114, 0.196, 1.539 + 0.21 * t),
                slate,
                rot=(0, 0.053 * t, 0),
            )
        for j, x in enumerate(row(5, 0.219)):
            h = [1.181, 0.61, 0.43, 0.759, 1.299][j]
            pts = [
                (x - 0.103, 0.147),
                (x + 0.102, 0.147),
                (x + 0.102, h - 0.081),
                (x + 0.027, h),
                (x - 0.056, h - 0.134),
                (x - 0.103, h - 0.074),
            ]
            broken_pane(pts, 0, [aqua, sky, aqua, teal, aqua][j], 0.07, ink)
            box(
                (x - 0.106, -0.046, 0.141 + (h - 0.184) / 2),
                (0.024, 0.037, h - 0.15),
                ink,
            )
        with fallen("RoseWindow", (-0.341, -0.689), (-1.321, -0.261, -0.38)):
            disk(O, 0.591, 0.123, indigo)
            arc(O, 0.617, 0.064, slate, 0, P + 0.417, n=17)
            disk((0, -0.074, 0), 0.139, 0.061, gold)
            if detail("Dropped rosette, splintered leading and jewel panes"):
                for j in range(9):
                    with at((0, -0.076, 0), (0, j * T / 9, 0)):
                        ell(
                            (0, 0, 0.343),
                            (0.096, 0.043, 0.207),
                            [pink, gold, ice][j % 3],
                        )
        fragments(
            (0.187, -0.624, 0),
            0.911,
            0.769,
            16,
            [aqua, sky, indigo, ice, gold],
            0.136,
            0.038,
            4,
            spec=white,
        )
    elif i == 5:
        cyl((-0.406, 0.083, 0.074), 0.391, 0.143, brass)
        stick((-0.406, 0.083, 0.133), (-0.371, 0.081, 0.496), 0.041, bark)
        ell((-0.384, 0.089, 0.334), (0.141, 0.141, 0.186), wood)
        stick((-0.371, 0.081, 0.492), (0.231, 0.094, 0.591), 0.039, bark)
        with fallen(
            "Pleats", (0.401, -0.051), (0.183, 1.228, 0.139), scale=(1, 0.603, 1)
        ):
            shard_shell(
                O,
                [0.486, 0.417, 0.351, 0.283, 0.226],
                0.574,
                blush,
                [0.076, 0.141, 0.081, 0.05, 0.276, 0.133, 0.076],
                1,
                0.226,
                5.667,
                k=16,
                th=0.028,
            )
            for j in range(13):
                a = 0.231 + 0.447 * j
                stick(
                    (0.417 * cos(a), 0.417 * sin(a), 0.117),
                    (0.22 * cos(a), 0.22 * sin(a), 0.571),
                    0.019,
                    rose,
                )
            ring((0, 0, 0.576), 0.216, 0.02, brass)
            ell((0, 0, 0.349), (0.127, 0.124, 0.161), white)
        if detail("Orphaned pull switch and loose flex"):
            curl(
                [
                    (-0.271, 0.117, 0.104),
                    (0.347, 0.059, 0.047),
                    (-0.651, -0.645, 0.021),
                    (0.043, -0.553, 0.021),
                ],
                0.017,
                coal,
            )
            box((0.06, -0.557, 0.023), (0.134, 0.079, 0.046), iron)
            for t in sides:
                cyl((0.146, -0.556 + 0.021 * t, 0.023), 0.011, 0.093, brass, X)
            ell((-0.361, 0.079, 0.487), 0.071, brass)
    elif i == 6:
        box((0, 0.117, 0.039), (1.19, 0.901, 0.081), oak, 0.034, k=2)
        with fallen("Pot", (-0.131, 0.16), (-1.429, -0.144, -0.281), height=0.078):
            ell(O, (0.258, 0.257, 0.222), white)
            ring((0.258, 0, 0.037), 0.127, 0.034, blue, F)
            curl(
                [(-0.15, 0, 0.022), (-0.427, 0, -0.047), (-0.412, 0, 0.269)],
                0.056,
                white,
            )
            cyl((0, 0, 0.191), 0.154, 0.062, blue)
            cyl((0, 0, 0.226), 0.124, 0.011, choc)
        for j, p in enumerate([(-0.428, -0.399), (0.351, -0.506)]):
            with fallen("Cup" + str(j), p, (1.346, 0.041, 0.238 + 0.81 * j)):
                lathe(
                    O,
                    [(0.064, 0.013), (0.107, 0.181), (0.084, 0.18), (0.049, 0.034)],
                    ivory,
                    14,
                )
                arc((0.081, 0, 0.091), 0.069, 0.014, blue, -1.693, 1.837)
        if detail("Broken gilt saucers, loose teapot lid and puddles of tea"):
            spill((0.27, -0.102, 0.078), 0.296, 0.233, wood, 0.023, 5, cream)
            spill((0.358, -0.464, 0), 0.417, 0.226, wood, 0.033, 3, honey)
            lid((0.514, -0.441, 0.018), 0.136, blue)
            for j in range(3):
                chipped_plate(
                    (-0.079 + 0.194 * j, -0.411 - 0.071 * j),
                    0.157,
                    (0.094, 0.107, j * 2.117),
                    0.216,
                    2.427,
                    gilt,
                )
            fragments(
                (-0.016, -0.061, 0),
                0.777,
                0.707,
                14,
                [white, blue, cream],
                0.046,
                0.024,
                6,
            )
    elif i == 7:
        with at((-0.297, 0.183, 0)):
            box((0, 0, 0.163), (0.751, 0.737, 0.316), stone, 0.036)
            ell((0, 0, 0.429), (0.517, 0.312, 0.22), cream)
            shard_shell(
                (0, 0, 0.461),
                0.161,
                0.28,
                ivory,
                0,
                [0.436, 0.941, 0.627, 0.886, 0.741, 0.506, 0.436],
                k=12,
                th=0.071,
            )
            box((0, -0.377, 0.154), (0.446, 0.026, 0.137), brass)
            curl(
                [(-0.414, 0, 0.486), (-0.149, -0.503, 0.204), (0.268, -0.217, 0.611)],
                0.064,
                white,
            )
        with fallen("Marble", (0.512, -0.173), (-0.749, 0.517, 0.739)):
            ell(O, (0.301, 0.291, 0.414), ivory, n=20)
            ell((0, -0.276, -0.053), (0.074, 0.091, 0.091), cream)
            for j, (x, y) in enumerate(circle(13)):
                ell((0.269 * x, 0.237 * y, 0.271 + 0.071 * y), 0.119, cream)
            ell((0, 0, 0.341), (0.251, 0.233, 0.127), cream)
            if detail(
                "Detached marble curls, closed carved eyes and chips on the plinth"
            ):
                for t in sides:
                    ell((t * 0.119, -0.261, 0.036), (0.069, 0.028, 0.021), stone)
                hairline(
                    [
                        (-0.221, -0.214, 0.11),
                        (-0.117, -0.273, 0.14),
                        (-0.084, -0.279, 0.102),
                        (0.043, -0.262, 0.153),
                    ],
                    stone,
                    0.007,
                )
        fragments(
            (0, -0.037, 0), 1.071, 0.818, 22, [stone, ivory, cream], 0.096, 0.077, 7
        )
    elif i == 8:
        with at((-0.24, 0.116, 0)):
            cyl((0, 0, 0.073), 0.246, 0.142, clay)
            shard_shell(
                (0, 0, 0.131),
                [0.211, 0.237, 0.388, 0.451, 0.486, 0.459, 0.381, 0.36],
                0.792,
                clay,
                0,
                [
                    0.227,
                    0.547,
                    0.741,
                    0.621,
                    0.983,
                    0.846,
                    0.566,
                    0.701,
                    0.398,
                    0.319,
                    0.227,
                ],
                k=23,
                th=0.043,
                trim=sand,
            )
            arc((0, 0, 0.561), 0.459, 0.029, umber, 0.7, 3.608, Z, n=13)
            arc((-0.359, 0, 0.777), 0.215, 0.041, clay, 1.162, 4.093)
            if detail("Exposed clay lip and the remnants of a geometric frieze"):
                for j in range(7):
                    with at(rot=(0, 0, 2.494 + 0.343 * j)):
                        poly(
                            [(-0.079, 0.671), (0, 0.592), (0.08, 0.671)],
                            0.472,
                            0.027,
                            ivory,
                            F,
                        )
        with fallen("Neck", (0.617, 0.069), (1.194, 0.361, -0.432)):
            lathe(
                O,
                [
                    (0.361, 0.027),
                    (0.319, 0.109),
                    (0.387, 0.271),
                    (0.337, 0.289),
                    (0.296, 0.139),
                    (0.333, 0.032),
                ],
                clay,
                n=24,
                cap=False,
                closed=True,
            )
            ring((0, 0, 0.277), 0.361, 0.037, gilt)
            arc((0.309, 0, 0.071), 0.17, 0.043, clay, -2.109, 1.517)
        fragments(
            (0.043, -0.153, 0),
            0.987,
            0.727,
            16,
            [clay, wood, sand],
            0.151,
            0.056,
            8,
            spec=cream,
        )
    elif i == 9:
        with at((-0.067, 0.168, 0)):
            crushed_crate(O, 1.206, 0.838, 0.416)
        for j, x in enumerate(row(4, 0.257)):
            for y in (0.159, 0.39):
                cyl((x - 0.067, y, 0.367), 0.054, 0.176, steel)
                ell(
                    (x - 0.067, y, 0.527),
                    (0.11, 0.111, 0.141),
                    lamp if j % 3 else white,
                )
                box((x - 0.067, y, 0.19), (0.211, 0.173, 0.367), sand)
        for j, x in enumerate(row(4, 0.327)):
            with fallen(
                "Bulb" + str(j), (x, -0.541 + 0.122 * cos(j)), (1.378, 0.079, j * 1.323)
            ):
                cyl(O, 0.055, 0.173, steel)
                if j % 2:
                    ell((0, 0, 0.164), (0.109, 0.111, 0.146), white)
                else:
                    tube(
                        [
                            (0.017, 0, 0.071),
                            (0.038, 0, 0.197),
                            (-0.034, 0, 0.193),
                            (-0.021, 0, 0.074),
                        ],
                        0.008,
                        gun,
                        n=6,
                    )
                if detail("Exposed filaments, screw threads and tiny glass splinters"):
                    for z in row(3, 0.046):
                        ring((0, 0, z), 0.053, 0.011, gun, n=11, k=5)
        fragments(
            (0.048, -0.388, 0),
            0.914,
            0.464,
            22,
            [ice, white, glass],
            0.056,
            0.026,
            9,
            spec=white,
        )
    elif i == 10:
        cyl((0, 0, 0.13), 0.481, 0.25, red, b=0.059, n=24)
        ring((0, 0, 0.25), 0.412, 0.034, brass)
        broken_globe((0, 0, 0.23), 0.558, glass)
        ell((0, 0, 0.274), (0.418, 0.398, 0.099), white)
        box((0, -0.089, 0.429), (0.239, 0.232, 0.18), clay)
        for t in sides:
            box(
                (t * 0.068, -0.091, 0.553),
                (0.19, 0.296, 0.051),
                white,
                0.014,
                (0, t * 0.559, 0),
            )
        for j in range(3):
            cyl(
                (-0.191, 0.13, 0.383 + 0.126 * j),
                0.139 - 0.023 * j,
                0.254,
                pine,
                r2=0.013,
            )
        spill((0.334, -0.279, 0), 0.851, 0.61, water, 0.029, 7, ice)
        if detail("Spilled snow, uprooted miniature tree and broken glass lip"):
            with fallen("Spruce", (0.431, -0.438), (0, 1.299, 0.236)):
                for j in range(3):
                    cyl(
                        (0, 0, 0.151 + 0.096 * j),
                        0.146 - 0.027 * j,
                        0.198,
                        pine,
                        r2=0.017,
                    )
            for j in range(21):
                x, y = rng().uniform(-0.637, 0.901), rng().uniform(-0.788, -0.313)
                ell((x, y, 0.033), 0.024, white, n=6)
            fragments(
                (0.111, -0.141, 0),
                0.896,
                0.711,
                19,
                [ice, glass, white],
                0.093,
                0.026,
                8,
                spec=white,
            )
    elif i == 11:
        box((0, 0, 0.053), (1.482, 0.922, 0.106), navy, 0.034, k=2)
        box((0, 0, 0.137), (1.397, 0.849, 0.101), sand, 0.044)
        for t in sides:
            for u in sides:
                box((0.68 * t, 0.413 * u, 0.711), (0.073, 0.079, 1.261), steel)
            box((0.701 * t, 0, 0.698), (0.021, 0.873, 1.188), "T94d8e9")
            box((0.693 * t, 0, 1.312), (0.065, 0.886, 0.058), chrome)
            box((0, t * 0.43, 1.31), (1.406, 0.043, 0.046), chrome)
        box((0, 0.414, 0.687), (1.399, 0.023, 1.194), glass)
        broken_pane(
            [
                (-0.653, 0.096),
                (0.648, 0.096),
                (0.648, 0.963),
                (0.491, 0.814),
                (0.302, 0.748),
                (0.231, 0.578),
                (0.053, 0.634),
                (-0.147, 0.688),
                (-0.469, 1.037),
                (-0.652, 0.884),
            ],
            -0.438,
            "T94e4fb",
            0.033,
        )
        broken_pane(
            [
                (-0.67, 1.284),
                (0.602, 1.284),
                (0.386, 1.189),
                (0.13, 1.111),
                (-0.161, 1.203),
                (-0.237, 1.063),
                (-0.342, 1.172),
                (-0.593, 0.981),
            ],
            -0.438,
            "T94e4fb",
            0.031,
        )
        box((0, 0, 0.576), (1.346, 0.821, 0.028), "T60c6ee")
        box((0, 0.146, 0.277), (0.379, 0.226, 0.236), honey)
        for x in row(3, 0.141):
            h = 0.532 if x == 0 else 0.417
            cyl((x, 0.147, h - 0.134), 0.071, 0.261, cream)
            cyl((x, 0.147, h + 0.061), 0.092, 0.153, red, r2=0.013)
        for j, (x, y) in enumerate(
            [(-0.419, -0.129), (0.331, -0.107), (-0.126, -0.247)]
        ):
            p = (x, y, 0.41 - 0.064 * (j % 2))
            with part("Goldfish_" + str(j + 1), p):
                goldfish(p, 0.155, P if j == 1 else 0)
        if detail(
            "Waterline at the chip, loose glazing, pebbles and a leak under the brass rim"
        ):
            spill((0.317, -0.583, 0), 1.183, 0.617, water, 0.053, 7, ice)
            for j in range(3):
                curl(
                    [
                        (0.166 + 0.05 * j, -0.409, 0.584),
                        (0.214 + 0.035 * j, -0.493, 0.636),
                        (0.166 + 0.084 * j, -0.422, 0.111),
                        (0.303 + 0.103 * j, -0.621, 0.017),
                    ],
                    0.031 if j else 0.047,
                    "G52cbf2",
                )
            for j in range(34):
                ell(
                    (rng().uniform(-0.584, 0.599), rng().uniform(-0.359, 0.302), 0.202),
                    (0.066, 0.063, 0.046),
                    [honey, cream, stone][j % 3],
                    n=8,
                )
            fragments(
                (0.223, -0.768, 0),
                1.122,
                0.562,
                13,
                [ice, glass],
                0.129,
                0.017,
                9,
                spec=white,
            )


@group(
    "farm",
    "hay_unbound milk_trail omelette_cartons honeycomb_slide burst_prize_gourd orchard_runaways torn_seed_sacks",
)
def farm_damage(i, name):
    ident = [261, 263, 264, 265, 266, 267, 268][i]
    damage(
        ident,
        [
            "Cut hay string",
            "Milk spilled from churn",
            "Carton crushed",
            "Hive roof fell off",
            "Blue ribbon pumpkin split",
            "Apple bushels toppled",
            "Split seam and grain spill",
        ][i],
    )
    if i == 0:
        cyl((0, 0.352, 0.536), 0.533, 1.261, honey, X, 0.039, 24)
        with at((0, -0.589, 0.049), (0.053, 0, 0)):
            box(O, (1.271, 1.576, 0.128), honey, 0.052, k=2)
            for j, x in enumerate(row(33, 0.038)):
                stick(
                    (x, -0.749 - 0.133 * cos(j * 4), 0.069),
                    (x + 0.026 * sin(j), 0.533, 0.095),
                    0.025,
                    [sand, cream, oak][j % 3],
                    n=6,
                )
        for t in sides:
            tube(
                [
                    (
                        t * 0.629,
                        0.354 + (0.034 + 0.0051 * j) * sin(j * 0.432),
                        0.536 + (0.034 + 0.0051 * j) * cos(j * 0.432),
                    )
                    for j in range(96)
                ],
                0.026,
                cream,
                n=5,
            )
        if detail("Severed sisal, splayed straw winding and outer straw clumps"):
            arc((-0.32, 0.352, 0.536), 0.538, 0.024, ivory, -1.719, 3.738, X, n=22)
            for a, b in circle(18):
                stick(
                    (-0.576, 0.352 + 0.529 * a, 0.536 + 0.531 * b),
                    (0.608, 0.343 + 0.531 * a, 0.535 + 0.531 * b),
                    0.015,
                    sand,
                    n=6,
                )
            curl(
                [
                    (-0.322, -0.108, 0.284),
                    (-0.581, -0.562, 0.331),
                    (-0.128, -0.96, 0.143),
                    (-0.443, -1.347, 0.141),
                ],
                0.025,
                cream,
            )
            for j in range(19):
                x, y = rng().uniform(-0.942, 0.791), rng().uniform(-1.647, -1.398)
                stick(
                    (x, y, 0.024),
                    (x + 0.217 * cos(j), y + 0.188 * sin(j), 0.019),
                    0.014,
                    [honey, cream][j % 2],
                    n=5,
                )
    elif i == 1:
        pallet(w=1.51, l=1.154)
        for x in row(3, 0.513):
            churn((x, 0.281, 0.133))
        churn((-0.516, -0.271, 0.134))
        box((0, 0.557, 0.267), (1.486, 0.059, 0.142), oak)
        with fallen("Can", (0.116, -0.441), (1.366, 0.112, 0.493), height=0.077):
            lathe(
                O,
                [
                    (0.207, 0),
                    (0.229, 0.052),
                    (0.229, 0.452),
                    (0.156, 0.557),
                    (0.151, 0.639),
                    (0.177, 0.661),
                    (0.132, 0.662),
                    (0.136, 0.521),
                ],
                steel,
                22,
            )
            for t in sides:
                ring((t * 0.193, 0, 0.508), 0.058, 0.017, gun, X)
            cyl((0, 0, 0.576), 0.139, 0.041, white)
            disk((0, 0.218, 0.299), 0.081, 0.026, blue)
        with fallen("CanLid", (0.644, -0.979), (0.087, 0.274, 0.093)):
            cyl(O, 0.182, 0.051, gun)
            ring((0, 0, 0.035), 0.046, 0.012, chrome, Y)
        spill((0.259, -0.936, 0), 1.034, 0.463, white, 0.045, 6)
        if detail("Creamy milk trail, bent skid rail, churn handle and lid"):
            curl(
                [
                    (0.401, -0.969, 0.252),
                    (0.422, -1.037, 0.122),
                    (0.354, -1.117, 0.076),
                    (0.574, -1.288, 0.034),
                ],
                0.064,
                white,
            )
            split_board(
                (-0.513, -0.596, 0.197), 0.473, 0.149, 0.069, oak, (P / 2, 0.157, 0.112)
            )
            with fallen("LostCan", (1.039, -0.104), (1.533, 0.06, 0.707)):
                churn()
            for x in (-0.514, 0.501):
                disk((x, 0.055, 0.511), 0.079, 0.031, blue)
    elif i == 2:
        for k in range(2):
            with at(
                (-0.137 + 0.031 * k, 0.104, 0.021 + 0.207 * k),
                (0.012, -0.074 * k, 0.068 * k),
            ):
                box((0, 0, 0.051), (1.113, 0.923, 0.107), sand)
                for x in row(6, 0.174):
                    for y in row(4, 0.164):
                        if k and 2 * x - y > 0:
                            continue
                        ell(
                            (x, y + 0.061, 0.159),
                            (0.073, 0.073, 0.109),
                            [ivory, peach][k],
                            n=8,
                        )
                        if detail("Vacant egg cups, jagged shells and bright yolks"):
                            ring((x, y + 0.061, 0.104), 0.073, 0.011, honey, n=8, k=4)
        with fallen("Tray", (0.729, -0.172), (0.141, 0.243, 0.061)):
            box(O, (0.766, 0.927, 0.109), sand, 0.046)
            for x in row(4, 0.176):
                for y in row(5, 0.164):
                    cyl((x, y, 0.059), 0.067, 0.027, honey, n=9)
        for j, (x, y) in enumerate(
            [(-0.466, -0.586), (0.016, -0.687), (0.983, -0.721)]
        ):
            spill((x, y, 0.001), 0.264, 0.173, white, 0.025, j)
            ell((x - 0.041, y, 0.039), (0.084, 0.081, 0.049), gold)
            with at((x + 0.106, y - 0.022, 0.019), (0, 0.132, 0)):
                shard_shell(
                    O,
                    [0.026, 0.068, 0.079],
                    0.124,
                    ivory,
                    0,
                    [0.792, 1, 0.672, 0.981, 0.874, 0.579, 0.793],
                    k=10,
                    th=0.01,
                )
        for j in range(3):
            ell(
                (0.29 + 0.174 * j, -0.799 + 0.114 * (j % 2), 0.081),
                (0.109, 0.077, 0.076),
                peach,
                (0, 0, 0.592 * j),
            )
    elif i == 3:
        for j in range(3):
            with at(
                (-0.228 + 0.094 * j, 0.094 * j, 0.139 + 0.277 * j),
                rot=(0, 0.041 * j, -0.148 * j),
            ):
                box(O, (0.829, 0.81, 0.272), [gold, cream, gold][j])
                box((0, -0.411, 0.013), (0.337, 0.042, 0.067), bark)
                box((0, -0.479, -0.036), (0.729, 0.196, 0.048), wood)
        with fallen("Comb", (0.657, -0.247), (0.339, -0.159, 0.182)):
            box(O, (0.831, 0.813, 0.269), white)
            box((0, 0, 0.14), (0.729, 0.699, 0.044), wood)
            if detail("Broken roof seam, exposed honeycomb, syrup and three workers"):
                for j, x in enumerate(row(5, 0.118)):
                    for y in row(4, 0.144):
                        cyl((x, y + 0.057 * (j % 2), 0.166), 0.074, 0.061, gold, n=6)
                        cyl((x, y + 0.057 * (j % 2), 0.197), 0.052, 0.021, orange, n=6)
        spill((0.49, -0.586, 0), 0.831, 0.399, gold, 0.053, 7, lemon)
        with fallen("Roof", (-0.834, 0.121), (0.131, 0.77, -0.189)):
            for t in sides:
                box(
                    (0.247 * t, 0, 0),
                    (0.573, 0.949, 0.087),
                    red,
                    0.027,
                    (0, t * 0.391, 0),
                )
            box((0, 0, 0.098), (0.102, 0.96, 0.101), wine)
        for j in range(3):
            with at(
                (-0.317 + 0.156 * j, -0.557 + 0.093 * j, 0.672 + 0.073 * j),
                (0, 0.479 * j, 0.682 * j),
            ):
                ell(O, (0.069, 0.047, 0.044), gold)
                cyl(O, 0.049, 0.037, ink, X)
                for t in sides:
                    ell((0, t * 0.051, 0.037), (0.039, 0.046, 0.024), ice)
    elif i == 4:
        for j in range(8):
            a = 0.237 + j * 0.553
            with at(
                (0.477 * cos(a) - 0.194, 0.466 * sin(a) + 0.146, 0.458), (0, 0.277, a)
            ):
                plush(O, (0.294, 0.279, 0.466), orange)
        ell((-0.194, 0.146, 0.368), (0.553, 0.52, 0.344), gold)
        with fallen("Stem", (0.226, -0.478), (0.721, 0.663, -0.317)):
            ell(O, (0.269, 0.259, 0.172), orange)
            stick(O, (0.077, 0, 0.461), 0.116, leaf, 0.079)
            leafbud((0, 0, 0.341), 0.483, green, (0.138, 0.192, -0.584))
        spill((0.22, -0.367, 0), 0.893, 0.656, gold, 0.107, 3, lemon)
        if detail(
            "Fibrous broken crown, soft flesh, seeds and fallen best-in-show ribbon"
        ):
            for j in range(16):
                a = 2.39 * j
                ell(
                    (0.434 + 0.348 * cos(a), -0.502 + 0.228 * sin(a), 0.088),
                    (0.069, 0.037, 0.026),
                    cream,
                    (0, 0, j),
                )
            with fallen("Rosette", (-0.527, -0.826), (-1.462, 0.072, 0.561)):
                disk(O, 0.132, 0.071, navy)
                star((0, -0.049, 0), 0.096, lemon)
                for t in sides:
                    box(
                        (t * 0.068, 0, -0.169),
                        (0.101, 0.039, 0.223),
                        blue,
                        rot=(0, -t * 0.236, 0),
                    )
    elif i == 5:
        with at((-0.386, 0.297, 0)):
            basket(O, 0.392, 0.514, handle=False)
            for u, v in circle(6):
                fruit((u * 0.224, v * 0.211, 0.511), 0.111, red)
            fruit((0, 0, 0.634), 0.139, lime)
        for j, pos in enumerate([(0.394, 0.422), (-0.728, -0.366)]):
            with fallen("Bushel" + str(j), pos, (1.456, 0.008, -0.271 + j * 1.624)):
                basket(O, 0.397, 0.519, handle=False)
                if detail(
                    "Tumbling wicker tags, loose orchard leaves and bruised fruit"
                ):
                    box((0, 0.38, 0.318), (0.182, 0.037, 0.142), ivory)
                    disk((0, 0.411, 0.31), 0.039, 0.047, green)
        for j in range(14):
            x, y = 0.247 + 0.781 * cos(2.399 * j) * (
                0.219 + 0.058 * j
            ), -0.489 + 0.481 * sin(2.399 * j)
            fruit((x, y, 0.104), 0.111, [red, lime, coral, red][j % 4])
            if not j % 3:
                leafbud((x + 0.116, y, 0.011), 0.194, leaf, (0.071, 0, j))
    else:
        for j, (x, y) in enumerate([(-0.333, 0.214), (0.317, 0.349), (-0.384, -0.326)]):
            with at((x, y, 0.461), (0.039, 0.161 * (-1) ** j, j * 0.148)):
                ell(O, (0.307, 0.243, 0.443), sand, q=0.746)
                cyl((0, 0, 0.461), 0.068, 0.131, wood, r2=0.149)
                ring((0, 0, 0.419), 0.116, 0.016, red)
                if detail("Wheat emblems, severed binding and seeds outside the seam"):
                    stick((0, -0.243, -0.116), (0, -0.247, 0.124), 0.01, pine)
                    for t in sides:
                        for k in range(3):
                            ell(
                                (0.041 * t, -0.241, -0.027 + 0.059 * k),
                                (0.056, 0.018, 0.023),
                                green,
                                (0, -0.544 * t, 0),
                            )
        for j, x in enumerate((0.307, 0.783)):
            with fallen(
                "Sack" + str(j), (x, -0.132 + 0.37 * j), (1.371, 0.214, 0.41 + 0.13 * j)
            ):
                plush(O, (0.326, 0.277, 0.483), sand, q=0.671)
                ell((0, 0, 0.401), (0.234, 0.163, 0.103), bark)
                ell((0, 0, 0.469), (0.204, 0.137, 0.098), honey)
                for k in range(14):
                    a = k * 2.399
                    ell(
                        (0.141 * cos(a), 0.084 * sin(a), 0.553),
                        (0.046, 0.027, 0.037),
                        sand,
                        (0, 0, k),
                        n=7,
                    )
        spill((0.599, -0.538, 0), 0.681, 0.548, honey, 0.24, 2)
        for j in range(39):
            a = j * 2.391
            r = 0.678 + rng().random() * 0.57
            ell(
                (
                    0.631 + 0.562 * r * cos(a),
                    -0.632 + 0.384 * r * sin(a),
                    0.017 if r > 0.898 else 0.122 + 0.07 * cos(a * 2.51),
                ),
                (0.034, 0.019, 0.016),
                lemon,
                (0, 0.33, j * 3),
                n=6,
            )


def brick(p, rot, j, holes=False):
    with at(p, rot):
        box(O, (0.407, 0.236, 0.151), [clay, red, wood][j % 3], 0.012)
        if holes:
            for t in sides:
                cyl((0.082 * t, 0, 0.078), 0.044, 0.015, umber, n=8)


def cut_log(length):
    cyl(O, 0.188, length, bark, Y, n=16, b=0.017)
    for t in sides:
        cyl((0, t * length * 0.5, 0), 0.158, 0.026, honey, Y, n=16)
        if detail("End grain, bark fissures and banding peeled away"):
            for r in (0.069, 0.124):
                ring((0, t * (length * 0.5 + 0.014), 0), r, 0.009, wood, Y, n=12, k=5)
            stick(
                (0.013, t * (length * 0.5 + 0.017), -0.11),
                (0.087, t * (length * 0.5 + 0.017), 0.021),
                0.007,
                wood,
                n=6,
            )


@group("freight", "brick_fall coupler_split logs_loose cable_snarl paint_accident")
def freight_damage(i, name):
    ident = [273, 274, 277, 287, 309][i]
    damage(
        ident,
        [
            "Band gave way",
            "Coupler broken through",
            "Log bale unstrapped",
            "Reel flange broken",
            "Paint tins fell open",
        ][i],
    )
    if i == 0:
        pallet(w=1.418, l=1.679)
        for j in range(4):
            for k, x in enumerate(row(3, 0.416)):
                for u, y in enumerate(row(6, 0.245)):
                    if k + j > 2 + u or j == 3 and k == 2:
                        continue
                    brick(
                        (x, y, 0.212 + 0.154 * j),
                        None,
                        j + k,
                        detail("Pierced brick ends, torn webbing and brick dust"),
                    )
        for j in range(16):
            a = 0.783 * j + 1.19
            with fallen(
                "Tumbled" + str(j),
                (0.288 + 1.188 * cos(a) * (0.77 + 0.027 * j), -0.394 + 0.979 * sin(a)),
                (0.04 * j, 0.13 * sin(j), j * 2.399),
            ):
                brick(O, None, j, True)
        fragments(
            (0.449, -0.613, 0), 1.138, 0.916, 19, [clay, red, wood], 0.118, 0.067, 3
        )
        strap((-0.407, 0.134, 0.374), (0.051, 1.451, 0.734), teal)
    elif i == 1:
        with fallen("Culvert", (-0.427, 0.282), (-P / 2, 0, 0.081)):
            shard_shell(
                O,
                0.642,
                1.639,
                stone,
                [
                    0.293,
                    0.171,
                    0.314,
                    0.066,
                    0.126,
                    0.394,
                    0.27,
                    0.16,
                    0.413,
                    0.217,
                    0.082,
                    0.293,
                ],
                1,
                k=30,
                th=0.147,
                trim=cream,
            )
            pipe((0, 0, 1.516), 0.769, 0.241, stone, Z, 26)
            ring((0, 0, 1.651), 0.631, 0.051, gun, n=22)
        with fallen("Lip", (0.55, -0.778), (-1.363, -0.719, 0.726)):
            shard_shell(
                O,
                0.773,
                0.544,
                stone,
                0,
                [0.591, 0.791, 0.433, 0.886, 0.714, 0.373, 0.684],
                0.46,
                4.611,
                k=17,
                th=0.175,
            )
            arc((0, 0, 0.288), 0.772, 0.031, cream, 0.43, 4.441, Z, n=18)
        if detail("Broken bell mouth with aggregate and reinforcing strands"):
            fragments(
                (-0.073, -0.633, 0),
                1.216,
                0.811,
                24,
                [stone, gray, cream],
                0.172,
                0.111,
                18,
            )
            for t in sides:
                curl(
                    [
                        (-0.449 + 0.538 * t, -0.187, 0.419),
                        (-0.447 + 0.516 * t, -0.747, 0.321),
                        (-0.331 + 0.477 * t, -0.709, 0.097),
                        (-0.144 + 0.481 * t, -0.981, 0.042),
                    ],
                    0.021,
                    iron,
                )
    elif i == 2:
        for j, x in enumerate(row(4, 0.399)):
            with at((x - 0.339, 0.084 * sin(j), 0.192), rot=(0, 0.001, 0.011)):
                cut_log(3.109)
        with at((-0.765, -0.121, 0.516), rot=(0.029, 0, 0.033)):
            cut_log(3.109)
        for j, (x, y, a) in enumerate(
            [(0.757, 0.351, -0.113), (1.227, 0.113, -0.255), (-1.297, -0.525, 0.134)]
        ):
            with fallen("Timber" + str(j), (x, y), (0.013, 0, a)):
                cut_log(3.109)
        with fallen("Sheared", (-0.193, -0.819), (0.252, 0.291, 0.339), height=0.264):
            cut_log(1.587)
            for j in range(9):
                a = j * T / 9
                stick(
                    (0.154 * cos(a), 0.746, 0.154 * sin(a)),
                    (0.142 * cos(a), 0.906 + 0.316 * cos(3 * a), 0.172 * sin(a)),
                    0.053,
                    honey,
                    0.011,
                    n=6,
                )
        with at((-0.339, 0.828, 0)):
            tube(
                [
                    (-0.826, 0, 0.291),
                    (-0.794, 0, 0.083),
                    (-0.591, 0, 0.011),
                    (0.661, 0, 0.013),
                    (0.768, 0, 0.119),
                    (0.794, 0, 0.42),
                    (0.963, 0, 0.128),
                    (1.242, 0, 0.062),
                ],
                0.032,
                gun,
                n=6,
            )
    elif i == 3:
        with fallen("Core", (-0.299, 0.241), (0, 0.329, 0.181)):
            cyl((-0.488, 0, 0), 0.727, 0.094, wood, X, n=22)
            disk((-0.526, 0, 0), 0.162, 0.078, gun, X)
            cyl(O, 0.34, 1.096, gun, X)
            for x in row(7, 0.09):
                ring((x - 0.113, 0, 0), 0.473, 0.047, orange, X, n=20, k=7)
            with at((0.491, 0, 0), rot=axes(X)):
                wedge((0, 0, -0.047), 0.723, 0.098, wood, -0.581, 3.191)
                disk((0, 0, 0.058), 0.193, 0.097, steel, Z)
        with fallen("Cheek", (0.439, -0.367), (0.115, 0.21, 0.687)):
            wedge(O, 0.722, 0.088, oak, 3.264, 5.546)
            for t in (3.491, 4.281, 5.144):
                bolt((0.61 * cos(t), 0.619 * sin(t), 0.092), 0.04, Z, chrome)
        if detail("Loose winding loops, strain relief and broken cable end"):
            curl(
                [
                    (-0.151, -0.203, 0.557),
                    (-0.433, -1.297, 0.113),
                    (1.697, -0.973, 0.022),
                    (1.118, 0.003, 0.056),
                ],
                0.047,
                orange,
            )
            curl(
                [
                    (1.118, 0.003, 0.056),
                    (0.601, 0.693, 0.093),
                    (0.553, -0.326, 0.071),
                    (1.495, -0.622, 0.061),
                ],
                0.048,
                orange,
            )
            stick((1.465, -0.612, 0.063), (1.586, -0.653, 0.061), 0.073, iron)
            for t in sides:
                stick(
                    (1.574, -0.65 + 0.021 * t, 0.061),
                    (1.71, -0.691 + 0.022 * t, 0.048),
                    0.011,
                    copper,
                    n=6,
                )
    else:
        for j, (x, y, a, b) in enumerate(
            [
                (-0.416, -0.117, 1.445, -0.139),
                (0.281, -0.019, 1.32, 0.427),
                (-0.453, 0.454, 0, -0.463),
                (0.126, 0.513, 0, -0.074),
                (0.779, 0.346, 1.463, 0.656),
            ]
        ):
            c = [red, gold, green, pink, aqua][j]
            with fallen("Can" + str(j), (x, y), (a, 0, b)):
                lathe(
                    O,
                    [
                        (0.213, 0),
                        (0.227, 0.044),
                        (0.227, 0.521),
                        (0.216, 0.536),
                        (0.198, 0.493),
                        (0.198, 0.047),
                    ],
                    chrome,
                    18,
                )
                cyl((0, 0, 0.467 if not a else 0.063), 0.211, 0.052, c)
                ring((0, 0, 0.519), 0.219, 0.021, steel, n=18)
                if detail(
                    "Open tins, wire handles and colored rims matching each spill"
                ):
                    arc((0, 0, 0.361), 0.241, 0.013, gun, P, T)
                    box((0, -0.218, 0.257), (0.283, 0.023, 0.197), ivory)
                    disk((0, -0.236, 0.249), 0.071, 0.021, c)
                    for u in row(3, 0.071):
                        ell(
                            (u, -0.223, 0.441),
                            (0.039, 0.037, 0.116 - 0.512 * u),
                            c,
                            n=8,
                        )
            if a:
                end = (x + 0.483 * sin(b), y - 0.519 * cos(b), 0.039)
                spill(
                    (end[0], end[1], j * 0.005),
                    0.53,
                    0.49,
                    c,
                    0.039,
                    7 + j,
                    tone(c, 1.24),
                )
                curl(
                    [
                        (end[0], end[1], 0.22),
                        (end[0], end[1] - 0.047, 0.17),
                        (end[0] + 0.09, end[1] - 0.08, 0.052),
                    ],
                    0.054,
                    c,
                )
        with fallen("Lid", (-0.093, -0.911), (0.07, 0.137, -0.391)):
            disk(O, 0.219, 0.03, iron, Z)
            disk((0, 0, 0.018), 0.191, 0.02, red, Z)


def fasteners(p, r, k, c=steel, seed=0):
    for j in range(k):
        a = (j + seed) * 2.399
        x, y = (
            p[0] + r * cos(a) * (0.587 + 0.386 * sin(a * 2)),
            p[1] + r * sin(a) * 0.683,
        )
        with at((x, y, 0.017), (0, 0, a)):
            if j % 2:
                ring(O, 0.032, 0.009, c, n=8, k=5)
            else:
                cylinder_end = (0.046, 0, 0)
                cyl(O, 0.012, 0.089, c, X, n=8)
                bolt(cylinder_end, 0.022, X, c)


@group(
    "salvage",
    "punctured_radial snapped_spokes damper_failure loose_leaf_pack oil_leak splintered_flatbed cart_axle_break winch_overrun folded_bumper buckled_radiator light_bar_out prop_strike",
)
def salvage(i, name):
    ident = [25, 35, 45, 49, 60, 67, 82, 108, 162, 166, 173, 193][i]
    damage(
        ident,
        [
            "Flat on one sidewall",
            "Rim cracked and spindles missing",
            "Split shock and bowed spring",
            "Spring clamp off",
            "Oil pan breached",
            "Three broken boards",
            "Right axle lost",
            "Wire rope birdnest",
            "Bent corner impact",
            "Grille pushed in",
            "Shattered lens bar",
            "Damaged propeller",
        ][i],
    )
    if i == 0:

        def blowout(v, key):
            x, y, z = v
            dz = max(0, -z - 0.174)
            q = dz / 0.207
            z = z if not dz else -0.174 - 0.041 * q - 0.039 * (1 - exp(-q * 4.91))
            return (x * (1 + 0.418 * q * q), y * (1 + 0.287 * q * q), z)

        with fallen("Tire", (0, 0), (0.033, 0.009, -0.674)):
            copy_mesh(25, mapper=blowout)
            socket("Axle", O)
            if detail(
                "Flared rubber crease, tread tear and a nail through the shoulder"
            ):
                with at((0.092, -0.301, -0.197), (0.422, 0, 0.702)):
                    ell(O, (0.109, 0.027, 0.047), ink, n=9)
                    disk((0, -0.039, 0), 0.027, 0.072, steel)
                    disk((0, -0.074, 0), 0.049, 0.014, gun)
        fragments((0, -0.111, 0), 0.398, 0.352, 7, [rubber, tire], 0.059, 0.021, 8)
    elif i == 1:
        with fallen("Rim", (-0.244, 0), (-0.993, 0.251, 0.214)):
            arc(O, 0.478, 0.046, wood, -0.176, 4.164, F, n=23)
            arc(O, 0.516, 0.023, iron, -0.285, 4.479, F, n=21)
            disk(O, 0.092, 0.17, bark)
            for j in range(9):
                a = j * T / 12
                stick(O, (0.478 * cos(a), 0, 0.478 * sin(a)), 0.029, oak, 0.019, n=8)
            for j in (9, 10, 11):
                a = j * T / 12
                stick(O, (0.19 * cos(a), 0, 0.19 * sin(a)), 0.028, oak, 0.016, n=8)
        with fallen("Arc", (0.412, -0.131), (-1.49, 0.221, 0.511)):
            arc(O, 0.48, 0.049, wood, 3.813, 5.488, F, n=10)
            if detail("Loose iron tire, exposed spoke ends and pulled nails"):
                arc(O, 0.521, 0.023, iron, 3.769, 5.798, F, n=13)
                for j in range(3):
                    a = 4.13 + j * 0.414
                    stick(
                        (0.33 * cos(a), 0, 0.33 * sin(a)),
                        (0.487 * cos(a), 0, 0.487 * sin(a)),
                        0.021,
                        oak,
                    )
        fragments((-0.044, -0.274, 0), 0.599, 0.438, 9, [sand, wood], 0.069, 0.019, 8)
    elif i == 2:
        with fallen("Strut", (-0.174, 0.014), (0.233, 1.383, 0.163)):
            cyl(O, 0.044, 0.304, gun)
            ring((0, 0, -0.182), 0.046, 0.019, steel, Y)
            for z in (-0.102, 0.15):
                cyl((0, 0, z), 0.083, 0.027, iron)
            tube(
                [
                    (
                        (0.071 + 0.001 * j) * cos(j * 0.641),
                        0.069 * sin(j * 0.641),
                        -0.089 + 0.0116 * j,
                    )
                    for j in range(31)
                ],
                0.013,
                red,
                n=6,
            )
        with fallen("Piston", (0.224, 0.123), (0.151, 1.474, 0.31)):
            cyl(O, 0.023, 0.318, chrome)
            ring((0, 0, 0.172), 0.044, 0.019, steel, Y)
            cyl((0, 0, 0.094), 0.084, 0.028, gun)
            if detail("Broken spring tail, exposed chrome piston and hydraulic oil"):
                tube(
                    [
                        (
                            0.072 * cos(j * 0.621),
                            0.069 * sin(j * 0.621),
                            0.076 - 0.0101 * j,
                        )
                        for j in range(18)
                    ],
                    0.013,
                    red,
                    n=6,
                )
        spill((0, 0, 0), 0.311, 0.184, ink, 0.013, 13, slate)
        with at(scale=0.527):
            fasteners((0.074, -0.203), 0.346, 6)
    elif i == 3:
        for j in range(5):
            d = 0.683 - 0.104 * j
            with fallen(
                "Leaf" + str(j),
                (-0.014 + j * 0.063, -0.148 + j * 0.069),
                (0, 0.061 - 0.062 * j, -0.353 + 0.158 * j),
                height=(4 - j) * 0.019,
            ):
                for k in range(8):
                    a = -d + k * 0.25 * d
                    b = a + d * 0.25
                    beam(
                        (a, 0, 0.446 * a * a),
                        (b, 0, 0.446 * b * b),
                        (0.139, 0.032),
                        gun,
                        0,
                    )
                if j == 0:
                    for t in sides:
                        ring((t * 0.682, 0, 0.216), 0.045, 0.02, iron, Y)
        if detail("Scattered U-bolts, lock nuts and torn center plate"):
            for j in range(2):
                with fallen(
                    "Clip" + str(j),
                    (-0.431 + 0.265 * j, -0.312),
                    (0.331, 1.388, 0.121 * j),
                ):
                    arc(O, 0.076, 0.014, steel, 0, P)
                    for t in sides:
                        cyl((t * 0.074, 0, -0.089), 0.014, 0.181, steel)
            fasteners((0.312, -0.299), 0.214, 6, gun)
            box((0.386, -0.26, 0.018), (0.141, 0.131, 0.036), iron, rot=(0, 0, 0.423))
    elif i == 4:

        def crush(v, key):
            x, y, z = v
            k = max(0, min(1, (0.011 - y - z * 0.216) / 0.617))
            return (x - 0.159 * k * k, y + 0.188 * k * k, z - 0.089 * x * k)

        with fallen("Block", (-0.11, 0.051), (-0.033, 0.251, -0.217)):
            copy_mesh(60, mapper=crush)
        spill((0.142, -0.163, 0), 0.886, 0.537, ink, 0.021, 16, slate)
        if detail("Pooled oil, loose piston, threaded plug and a torn fan belt"):
            with fallen("Piston", (0.513, -0.349), (0.712, 1.348, -0.139)):
                cyl(O, 0.097, 0.153, steel)
                for z in (0.036, 0.062):
                    ring((0, 0, z), 0.093, 0.009, gun, n=12, k=5)
                beam((0, 0, 0), (0, 0, -0.246), 0.039, gun)
                ring((0, 0, -0.243), 0.044, 0.016, gun, Y)
            with at((-0.011, -0.568, 0.022), (0, 0, -0.321), (0.967, 0.437, 1)):
                arc(O, 0.374, 0.017, rubber, -1.763, 3.786, Z, n=19)
            fasteners((0.43, 0.091), 0.47, 7)
    elif i == 5:
        for t in sides:
            box((t * 0.641, 0, 0.091), (0.128, 1.809, 0.176), gun)
        for j, y in enumerate(row(3, 0.812)):
            box((0, y, 0.109), (1.718, 0.079, 0.107), iron)
        for j, x in enumerate(row(8, 0.213)):
            if j in (2, 3, 4):
                length = [0.684, 1.063, 1.207][j - 2]
                split_board(
                    (x, 0.897 - length * 0.5, 0.201),
                    length,
                    0.209,
                    0.092,
                    oak,
                    (0, 0.023, -P / 2),
                )
                with fallen(
                    "Plank" + str(j),
                    (x - 0.12, -0.663 - 0.214 * (j % 2)),
                    (0.121 * j, -0.157, 1.362 + 0.136 * j),
                    height=0.008,
                ):
                    split_board(O, 1.769 - length, 0.209, 0.088, oak)
            else:
                box((x, 0, 0.204), (0.207, 1.795, 0.094), oak, 0.017)
                if detail(
                    "Popped carriage bolts, snapped board ends and displaced bearers"
                ):
                    for y in row(3, 0.789):
                        bolt((x, y, 0.257), 0.027, Z, iron)
        fragments(
            (-0.167, -0.428, 0), 1.067, 1.061, 15, [honey, wood, oak], 0.106, 0.046, 7
        )

    elif i == 6:
        with fallen("Cart", (-0.314, 0.154), (-0.081, 0.364, -0.238)):
            copy_mesh(
                82,
                exclude=["Wheel_R1"],
                mapper=lambda p, k: (p.x, p.y - 0.21 * max(0, p.x) * p.z, p.z),
            )
            cyl((0.762, 0.14, 0.321), 0.098, 0.157, gun, X)
            bolt((0.843, 0.145, 0.321), 0.069, X, steel)
        with fallen("LooseWheel", (0.984, 0.409), (0.049, -1.473, 0)):
            wheel(0.302, 0.192, ivory, detail=1)
        if detail("Exposed hub, splintered side rail and thrown lug nuts"):
            split_board(
                (0.574, -0.641, 0.051), 1.197, 0.123, 0.093, leaf, (0, 0.047, 1.176)
            )
            fasteners((0.839, -0.116), 0.311, 6)
    elif i == 7:
        with fallen("Winch", (-0.221, 0.111), (0.119, 0.07, 0.221)):
            copy_mesh(
                108,
                mapper=lambda p, k: (
                    p.x + 0.04 * sin(13 * p.x) * p.z,
                    p.y + 0.046 * p.z,
                    p.z * (1 - 0.731 * max(0, p.x)),
                ),
            )
        for j in range(4):
            r = 0.121 + 0.047 * j
            with at(
                (0.137 + j * 0.079, -0.271 - 0.031 * j, 0.048 + 0.021 * j),
                (0, 0.102 * j, -0.413 * j),
                scale=(1, 0.768, 1),
            ):
                ring(O, r, 0.016, gun, n=21, k=5)
        curl(
            [
                (-0.175, 0.094, 0.19),
                (-0.162, -0.517, 0.139),
                (-0.792, -0.387, 0.027),
                (-0.643, -0.611, 0.034),
            ],
            0.018,
            iron,
        )
        if detail("Frayed steel strands, loose thimble and battered hook latch"):
            for j in range(7):
                a = j * 2.399
                curl(
                    [
                        (-0.646, -0.611, 0.034),
                        (-0.63, -0.741, 0.04),
                        (
                            -0.584 + 0.103 * cos(a),
                            -0.769 + 0.049 * sin(a),
                            0.064 + 0.026 * sin(a),
                        ),
                    ],
                    0.006,
                    steel,
                    n=5,
                )
            ring((0.789, -0.361, 0.036), 0.062, 0.018, chrome, n=13, k=5)
            arc((0.921, -0.446, 0.044), 0.131, 0.039, gold, -1.866, 2.571, Z, n=12)
            stick((0.893, -0.546, 0.048), (0.814, -0.386, 0.063), 0.014, steel)
            stick((0.516, -0.339, 0.056), (0.773, -0.379, 0.044), 0.017, iron)
    elif i == 8:
        # The offset kink is a continuous metal skin across a swept set of stations.
        with at((0, 0, 0.121), (0, 0.074, -0.011)):
            path = [
                (-0.979, 0, 0.04),
                (-0.702, 0, 0.026),
                (0.164, 0, 0),
                (0.311, 0.059, 0.018),
                (0.419, 0.194, 0.044),
                (0.572, 0.253, 0.05),
                (0.871, 0.344, 0.137),
            ]
            vs = []
            for j, (x, y, z) in enumerate(path):
                vs.extend(
                    (x, y + 0.089 * a, z + 0.103 * b)
                    for a, b in [
                        (-0.77, -1),
                        (0.77, -1),
                        (1, -0.734),
                        (1, 0.734),
                        (0.77, 1),
                        (-0.77, 1),
                        (-1, 0.734),
                        (-1, -0.734),
                    ]
                )
            fs = []
            for j in range(len(path) - 1):
                fs += band_faces(j * 8, (j + 1) * 8, 8)
            fs.extend([tuple(reversed(range(8))), tuple(range(48, 56))])
            mesh(vs, fs, chrome)
            for j in [1, 5]:
                with at(path[j], (0, 0.057 * j, -0.129 if j == 1 else 0.364)):
                    box((0, -0.027, 0), (0.137, 0.229, 0.357), chrome, 0.043)
                    box((0, -0.147, 0), (0.092, 0.091, 0.262), rubber, 0.039)
            if detail("Creased buffer skin, displaced overrider and twisted bracket"):
                for j in range(3):
                    stick(
                        (0.01, -0.097, -0.066 + 0.043 * j),
                        (0.286, -0.043, -0.023 + 0.036 * j),
                        0.009,
                        gun,
                        n=6,
                    )
                bolt((-0.28, -0.1, 0), 0.036, F, gun)
                beam(
                    (0.649, 0.221, 0.064), (0.366, 0.469, -0.084), (0.116, 0.056), iron
                )
        fasteners((0.624, -0.123), 0.262, 4, gun)
    elif i == 9:
        with at((0, 0, 0.113), (0.181, 0.046, 0)):
            box(O, (1.958, 0.178, 0.209), gun, 0.069, k=2)
            tube(
                [
                    (-0.784, 0, 0),
                    (-0.737, 0, 0.477),
                    (-0.613, 0, 0.599),
                    (-0.123, 0.057, 0.568),
                    (0.076, 0.251, 0.367),
                    (0.443, 0.109, 0.542),
                    (0.632, 0.014, 0.571),
                    (0.737, 0, 0.441),
                    (0.781, 0, 0),
                ],
                0.054,
                iron,
            )
            for j, x in enumerate(row(13, 0.101)):
                s = exp(-(((x - 0.089) * 4.272) ** 2))
                curl(
                    [
                        (x, 0, 0.083),
                        (x + 0.104 * s, 0.378 * s, 0.219),
                        (x - 0.063 * s, 0.442 * s, 0.437 - 0.083 * s),
                        (x, 0.213 * s, 0.572 - 0.195 * s),
                    ],
                    0.019,
                    steel,
                    k=7,
                    n=6,
                )
            if detail("Deep central crush, bowed grille slats and bent shield"):
                for z in row(4, 0.094):
                    curl(
                        [
                            (-0.752, -0.024, 0.329 + z),
                            (-0.339, -0.031, 0.323 + z),
                            (0.069, 0.528, 0.273 + z),
                            (0.444, 0.069, 0.271 + z * 0.778),
                            (0.727, -0.01, 0.297 + z),
                        ],
                        0.017,
                        gun,
                        k=9,
                        n=6,
                    )
                with at((-0.319, -0.049, 0.286), (0, -0.513, 0)):
                    bolt(O, 0.086, F, brass)
        fasteners((0.131, -0.238), 0.317, 5)
    elif i == 10:
        with at((-0.21, 0, 0.089)):
            box(O, (0.911, 0.158, 0.152), gun, 0.044)
            for j, x in enumerate(row(8, 0.103)):
                if j == 6:
                    continue
                box((x, -0.079, 0), (0.087, 0.049, 0.103), lamp if j < 4 else fog)
            box((0.279, -0.077, 0.052), (0.214, 0.041, 0.027), iron, rot=(0, -0.194, 0))
        with fallen("Lens", (0.544, -0.119), (-0.513, 0.087, -0.396)):
            box(O, (0.386, 0.154, 0.154), gun, 0.022)
            for j, x in enumerate(row(3, 0.101)):
                box((x, -0.086, 0), (0.091, 0.054, 0.104), fog)
        if detail("Wire loom, cracked amber lens, shards and separated end block"):
            for j, c in enumerate((orange, ink, red)):
                curl(
                    [
                        (0.166, 0, 0.097),
                        (0.275, -0.033, 0.172 + 0.047 * j),
                        (0.361, 0.073, 0.044),
                        (0.477, -0.011, 0.076),
                    ],
                    0.012,
                    c,
                    n=6,
                )
            fragments(
                (0.294, -0.19, 0),
                0.517,
                0.224,
                17,
                [cream, ice, gold],
                0.043,
                0.018,
                17,
            )
            hairline(
                [
                    (-0.479, -0.109, 0.041),
                    (-0.492, -0.11, 0.089),
                    (-0.451, -0.11, 0.105),
                ],
                iron,
                0.006,
            )
    else:
        with fallen("Hoop", (-0.03, 0.097), (-1.216, 0.281, -0.173)):
            arc(O, 0.778, 0.047, orange, -0.091, 4.472, F, n=27)
            curl(
                [
                    (-0.223, 0, -0.746),
                    (-0.22, -0.244, -0.687),
                    (0.431, -0.298, -0.331),
                    (0.776, 0, -0.055),
                ],
                0.046,
                orange,
            )
            disk(O, 0.153, 0.312, gun)
            for j in range(5):
                with at(rot=(0, j * T / 5, 0)):
                    r = 0.417 if j not in (1, 2) else 0.219
                    ell((0, 0, r), (0.127, 0.049, r * 0.811), steel, (0, 0.157, 0.371))
            if detail("Sheared blade tips, torn guard rings and displaced motor cap"):
                for j in range(6):
                    a = 0.193 + j * 0.772
                    stick(
                        (0, 0.143, 0), (0.783 * cos(a), 0, 0.779 * sin(a)), 0.021, iron
                    )
                for r in (0.311, 0.59):
                    arc((0, 0.102, 0), r, 0.014, gun, 0.039, 4.121, F, n=21, k=5)
        for j in range(2):
            with fallen(
                "Blade" + str(j),
                (0.349 + 0.379 * j, -0.899 + 0.231 * j),
                (-1.571, 0.191, 1.139 + j),
            ):
                ell(O, (0.133, 0.056, 0.211), steel)
        ell((-0.597, -0.821, 0.113), 0.119, red)


def envelope(p, scale=1, angle=0):
    with at(p, (0, 0, angle), scale):
        box(O, (0.264, 0.174, 0.012), white)
        for t in sides:
            stick((t * 0.127, 0.077, 0.006), (0, -0.012, 0.006), 0.005, sand, n=5)
        disk((0, 0, 0.009), 0.023, 0.01, red, Z, n=8)


def downed_pole():
    from kits.street import mast, insulator

    mast(1.138, wood, 0.167)
    for j, (a, b) in enumerate(circle(9)):
        stick(
            (0.119 * a, 0.119 * b, 0.947),
            (0.087 * a, 0.137 * b, 1.287 + 0.223 * sin(j * 3)),
            0.053,
            honey,
            0.009,
            n=6,
        )
    with fallen("Crossarm", (0, 0.231), (-1.58, 0.103, -1.319)):
        cyl((0, 0, 3.236), 0.167, 6.49, wood)
        box((0, 0, 6.273), (3.383, 0.177, 0.216), oak)
        for t in sides:
            beam((0, -0.081, 5.514), (t * 1.123, -0.071, 6.271), 0.09, gun)
            for x in (0.683, 1.461):
                insulator((x * t, 0, 6.351))
        if detail("A jagged break, porcelain ferrules and torn loops of cable"):
            for j in range(8):
                a = j * T / 8
                stick(
                    (0.106 * cos(a), 0.104 * sin(a), 0.131),
                    (0.121 * cos(a), 0.124 * sin(a), -0.102 - 0.213 * (j % 2)),
                    0.051,
                    sand,
                    0.008,
                    n=6,
                )
            curl(
                [
                    (-1.459, 0, 6.604),
                    (-1.978, -0.194, 7.341),
                    (-2.471, -0.349, 6.614),
                    (-2.812, -0.079, 5.917),
                ],
                0.032,
                ink,
            )
    fragments((0.043, 0.121, 0), 1.042, 0.748, 18, [oak, sand, bark], 0.194, 0.077, 3)


@group(
    "roadside",
    "stop_sign_kink lantern_snap telephone_pole_down hydrant_jet bench_splinters shelter_shock mailbox_scatter bin_upset stall_collapse broken_fence_rail snowman_spill arch_afterparty",
)
def roadside(i, name):
    from kits.street import mast, gaslamp, timetable, enamel

    ident = [860, 880, 890, 894, 900, 902, 912, 917, 932, 946, 974, 1008][i]
    damage(
        ident,
        [
            "Post bent",
            "Lantern snapped at collar",
            "Pole broken at foot",
            "Cap knocked off",
            "Slats snapped",
            "Right pillars pushed inward",
            "Post broken and letters dropped",
            "Bin toppled",
            "Front counter crushed",
            "Both rails split",
            "Head and hat displaced",
            "Wedding arch collapsed",
        ][i],
    )
    if i == 0:
        mast(0.612)
        tube(
            [
                (0, 0, 0.579),
                (0.076, 0, 0.786),
                (0.237, 0.011, 0.887),
                (0.593, 0.061, 0.951),
                (1.612, 0.23, 1.295),
            ],
            0.062,
            gun,
            n=10,
        )
        with at((1.596, 0.213, 1.293), (-0.281, 0.471, 0.197)):
            with at(rot=(0, P / 8, 0)):
                disk(O, 0.759, 0.109, ivory, n=8)
                disk((0, -0.059, 0), 0.701, 0.043, red, n=8)
            for x, l in zip(row(4, 0.289), "STOP"):
                letter((x, -0.097, 0), 0.293, l)
            if detail("Impact kink, bent clamp, scrape and sign fasteners"):
                for t in sides:
                    bolt((0, -0.097, 0.427 * t), 0.031, F, chrome)
                for j in range(3):
                    stick(
                        (-0.277, -0.083, -0.374 - 0.041 * j),
                        (0.206 - 0.194 * j, -0.083, -0.313 - 0.046 * j),
                        0.011,
                        cream,
                        n=6,
                    )
        fragments((0, 0, 0), 0.414, 0.332, 8, [stone, slate], 0.083, 0.035)
    elif i == 1:
        mast(0.663, pine, 0.106)
        cyl((0, 0, 0.286), 0.212, 0.599, teal, r2=0.179)
        with fallen("Lamp", (0.133, 0.072), (0.094, 1.43, 0.094)):
            cyl((0, 0, 1.187), 0.106, 2.451, pine)
            cyl((0, 0, 0.127), 0.157, 0.339, teal, r2=0.142)
            ring((0, 0, 1.719), 0.151, 0.035, gilt, n=15)
            cyl((0, 0, 2.391), 0.349, 0.143, teal, n=6)
            for j, (a, b) in enumerate(circle(6)):
                if j not in (1, 2):
                    stick(
                        (a * 0.274, b * 0.274, 2.371),
                        (a * 0.437, b * 0.438, 3.056),
                        0.034,
                        teal,
                    )
            cyl((0, 0, 3.103), 0.501, 0.277, teal, r2=0.137, n=6)
            ell((0, 0, 3.286), 0.107, gilt)
            if detail("Broken lantern panes, dangling lead and wilted cage"):
                shard_shell(
                    (0, 0, 2.447),
                    [0.26, 0.319, 0.404],
                    0.618,
                    cream,
                    0,
                    [0.711, 0.321, 0.648, 1, 0.951, 0.861, 0.711],
                    k=6,
                    th=0.046,
                )
                for s in sides:
                    arc((s * 0.178, 0, 2.149), 0.163, 0.033, green)
        fragments(
            (2.891, 0.299, 0), 0.917, 0.64, 16, [cream, ice, glass], 0.132, 0.032, 4
        )
        curl(
            [
                (0, 0, 0.693),
                (-0.364, -0.346, 0.829),
                (0.417, -0.646, 0.141),
                (0.734, -0.866, 0.036),
            ],
            0.017,
            ink,
        )
    elif i == 2:
        downed_pole()
    elif i == 3:
        cyl(O, 0.253, 0.079, gun)
        cyl((0, 0, 0.127), 0.176, 0.246, cherry)
        ring((0, 0, 0.181), 0.204, 0.044, iron)
        with fallen("Hydrant", (0.62, 0.168), (0.203, 1.404, 0.233)):
            copy_mesh(894)
        with part("Spray", (0, 0, 0.197)):
            tube(
                [
                    (0, 0, 0.173),
                    (-0.051, 0, 0.711),
                    (-0.243, 0.046, 1.189),
                    (-0.476, 0.144, 1.479),
                ],
                [0.159, 0.141, 0.093, 0.164],
                aqua,
                n=12,
            )
            for j in range(7):
                a = j * 2.399
                x, y = cos(a), sin(a)
                curl(
                    [
                        (-0.439, 0.149, 1.433),
                        (-0.631 + 0.357 * x, 0.154 + 0.239 * y, 1.611 + 0.343 * cos(j)),
                        (-0.691 + 0.528 * x, 0.127 + 0.513 * y, 1.299 - 0.229 * sin(j)),
                    ],
                    0.043 + 0.019 * (j % 2),
                    ice,
                    n=8,
                )
                ell(
                    (-0.691 + 0.528 * x, 0.127 + 0.513 * y, 1.299 - 0.229 * sin(j)),
                    (0.069, 0.071, 0.117),
                    ice,
                    n=9,
                )
        spill((-0.263, 0.031, 0), 1.41, 0.861, water, 0.064, 3, ice)
        if detail("Escaping spray, sheared bolts and droplets below the broken valve"):
            for x, y in circle(6):
                bolt((0.213 * x, 0.213 * y, 0.059), 0.031, Z, steel)
            for j in range(9):
                a = j * 2.399
                ell(
                    (
                        -0.518 + 0.557 * cos(a),
                        0.126 + 0.583 * sin(a),
                        0.384 + 0.58 * cos(j) ** 2,
                    ),
                    (0.044, 0.044, 0.083),
                    sky,
                    n=9,
                )
    elif i == 4:
        for t in sides:
            with at((t * 0.764, 0, 0.013), (0, 0.127 * t, 0)):
                for u in sides:
                    beam((0, u * 0.316, 0.019), (0, u * 0.192, 0.509), 0.088, green)
                box((0, 0, 0.442), (0.119, 0.774, 0.094), green)
                beam((0, 0.244, 0.363), (0, 0.411, 1.139), 0.089, green)
                for j in range(4):
                    with at(scale=(-t, 1, 1)):
                        split_board(
                            (0.169, -0.234 + 0.133 * j, 0.512),
                            1.072 - 0.134 * sin(j * 3.587 + t),
                            0.12,
                            0.075,
                            oak,
                            (0, 0.221 + 0.184 * sin(j * 4.372 + t), 0),
                        )
                for j in range(3):
                    with at(scale=(-t, 1, 1)):
                        split_board(
                            (0.113, 0.288 + 0.039 * j, 0.732 + 0.166 * j),
                            0.813 + 0.134 * cos(3 * j + t),
                            0.142,
                            0.069,
                            oak,
                            (1.383, 0.187 - 0.184 * sin(j * 4.733 + t), 0),
                        )
        if detail("Split back rest, broken seat boards and iron end shoes"):
            for t in sides:
                for u in sides:
                    box((0.766 * t, 0.307 * u, 0.032), (0.188, 0.174, 0.072), gun)
            fragments(
                (0, -0.129, 0.001),
                0.857,
                0.534,
                16,
                [oak, sand, honey],
                0.126,
                0.041,
                3,
            )
            for j in range(2):
                with fallen(
                    "Slat" + str(j),
                    (0.139, -0.561 - 0.171 * j),
                    (0.236, 0.067, -0.447 + j * 0.54),
                ):
                    split_board(O, 1.016, 0.142, 0.096, oak)
    elif i == 5:
        for t in sides:
            box((-2.322, t * 0.933, 1.337), (0.121, 0.128, 2.697), teal)
            tube(
                [
                    (2.322, t * 0.932, 0.039),
                    (2.271, t * 0.894, 0.831),
                    (1.917, t * 0.947, 1.162),
                    (2.156, t * 0.921, 2.218),
                ],
                0.084,
                teal,
            )
        box((-2.313, 0, 1.39), (0.064, 1.793, 2.271), glass)
        box((-0.071, 0.946, 1.216), (4.469, 0.069, 2.064), glass)
        box((-0.041, 0.906, 1.261), (4.541, 0.123, 0.129), orange)
        with at((2.146, 0, 0.091), (0, 0, -P / 2)):
            broken_pane(
                [
                    (-0.911, 0.051),
                    (0.918, 0.051),
                    (0.832, 0.921),
                    (0.533, 0.452),
                    (0.182, 0.612),
                    (0.096, 0.26),
                    (-0.547, 0.961),
                ],
                0,
                glass,
                0.057,
            )
        bench((-0.819, 0.266, 0), 2.41, honey, gun)
        with at((-0.077, 0, 2.548), (0.034, 0.109, 0.016)):
            box(O, (5.139, 2.416, 0.231), teal, 0.087, k=2)
            enamel((-1.812, -1.196, 0.219), (1.332, 0.117, 0.641), navy)
            letter((-1.838, -1.263, 0.202), 0.409, "B")
        if detail("A hanging timetable, glass fragments and torn route strips"):
            with at((1.144, 0.803, 0.919), (0, 0.363, 0)):
                timetable(O, 1.017, 1.49)
            fragments(
                (2.012, -0.283, 0),
                1.086,
                1.137,
                19,
                [aqua, glass, ice],
                0.174,
                0.031,
                12,
                spec=white,
            )
            for j in range(4):
                box(
                    (1.927 - 0.414 * j, -0.861 + 0.211 * cos(j), 0.012 + j * 0.002),
                    (0.247, 0.442, 0.019),
                    white,
                    rot=(0, 0, 0.38 * j),
                )
    elif i == 6:
        box((0, 0, 0.342), (0.14, 0.152, 0.694), wood)
        for j in range(4):
            stick(
                (0.038 * (-1) ** j, 0.047 * cos(j), 0.631),
                (0.096 * sin(j * 4), 0.083 * cos(j), 0.758 + 0.13 * cos(j)),
                0.041,
                sand,
                0.007,
                n=5,
            )
        with fallen("Mailbox", (0.491, 0.131), (0.049, -1.345, 0.166)):
            box((0, 0, 0.193), (0.423, 0.849, 0.387), blue)
            disk((0, 0, 0.382), 0.216, 0.867, blue)
            box((0, -0.427, 0.199), (0.381, 0.033, 0.343), ink)
            disk((0, -0.43, 0.372), 0.186, 0.021, ink)
            box((0.241, -0.117, 0.506), (0.044, 0.048, 0.498), red)
            box((0.241, -0.042, 0.713), (0.043, 0.207, 0.121), red)
            box((0, 0, -0.068), (0.503, 0.991, 0.134), oak)
        with fallen("Flap", (0.277, -0.541), (-1.498, 0.074, -0.359)):
            box(O, (0.447, 0.043, 0.381), sky)
            disk((0, 0, 0.189), 0.219, 0.053, sky)
            box((0, -0.051, 0.311), (0.153, 0.089, 0.052), gun)
        if detail("Opened mailbox, addressed envelopes, red wax seals and splinters"):
            for j in range(6):
                envelope(
                    (
                        0.616 + 0.484 * cos(j * 2.399),
                        -0.71 + 0.277 * sin(j * 2.399),
                        0.01 + 0.009 * (j % 3),
                    ),
                    1.022,
                    0.883 * j,
                )
            fragments((-0.011, 0.018, 0), 0.456, 0.43, 8, [sand, wood], 0.079, 0.046)
    elif i == 7:
        with fallen("Bin", (-0.377, 0.393), (1.568, 0.035, 1.959)):
            copy_mesh(917, exclude=["Lid"])
        with fallen(
            "Lid", (-0.461, -0.633), (-0.072, 0.17, -0.78), origin=(0, 0, 1.143)
        ):
            copy_mesh(917, only=["Lid"])
        if detail("Lost hinge pin, loose cans, paper balls and a banana skin"):
            for j in range(5):
                a = j * 2.391
                with fallen(
                    "Tin" + str(j),
                    (0.616 + 0.39 * cos(a), -0.65 + 0.371 * sin(a)),
                    (0.174, 1.425, a),
                ):
                    cyl(O, 0.071, 0.197, green if j % 2 else sky)
                    for t in sides:
                        cyl((0, 0, t * 0.099), 0.074, 0.023, steel)
                    disk((0, -0.066, 0), 0.049, 0.023, cream)
            for j in range(6):
                stone_piece(
                    (0.28 + 0.526 * sin(2 * j), -0.391 + 0.478 * cos(j), 0.063),
                    0.084,
                    ivory,
                    j + 1,
                )
            for j in range(3):
                with at((0.39, -0.976, 0), (0, 0, j * 2.094)):
                    curl(
                        [
                            (0, 0, 0.163),
                            (0.096, 0.069, 0.088),
                            (0.161, 0, 0.011),
                            (0.229, 0, 0.089),
                        ],
                        0.027,
                        gold,
                    )
    elif i == 8:

        def collapse(p, k):
            x, y, z = p
            tilt = max(0, (x + 1.427) / 3.09) ** 1.58
            return (x - 0.13 * z * tilt, y + 0.074 * z * tilt, z * (1 - 0.411 * tilt))

        copy_mesh(932, mapper=collapse)
        for j in range(27):
            x = 0.627 + 1.314 * cos(j * 2.399) * (0.416 + 0.022 * j)
            y = -1.194 + 0.416 * sin(j * 2.399)
            fruit((x, y, 0.127), 0.138, [red, orange, green][j % 3])
        if detail("Fallen produce boxes, cracked counter trim and broken canopy post"):
            split_board((0.673, -1.286, 0.047), 1.637, 0.157, 0.093, oak, (0, 0, 0.082))
            with fallen("Basket", (-1.217, -1.361), (1.449, 0.119, 1.264)):
                basket(O, 0.431, 0.484, honey, False)
            fragments(
                (0.131, -1.352, 0), 1.623, 0.662, 13, [wood, oak, leaf], 0.151, 0.046, 5
            )
    elif i == 9:
        for t in sides:
            box((t * 1.643, 0, 0.668), (0.253, 0.261, 1.339), bark)
            cyl((t * 1.646, 0, 1.362), 0.181, 0.19, wood, n=4, r2=0.014)
            for j in range(2):
                with at(
                    (1.013 * t, 0, 0.52 + 0.501 * j), (0, 0, 0.239 * t * j), (-t, 1, 1)
                ):
                    split_board(
                        O,
                        1.62 - 0.234 * j,
                        0.169,
                        0.117,
                        oak,
                        (P / 2, 0.317 - 0.183 * j, 0),
                    )
        with fallen("Brace", (0.517, -0.319), (0.093, 0.148, -0.217)):
            split_board(O, 2.197, 0.179, 0.139, honey)
        if detail("Exposed ring shanks and bark splinters below the rail"):
            for t in sides:
                for z in (0.713, 1.086):
                    bolt((t * 1.641, -0.143, z), 0.037, F, steel)
            fragments(O, 1.432, 0.842, 17, [wood, oak, sand], 0.174, 0.047, 4)
    elif i == 10:
        pill((-0.316, 0.183, 0.484), (0.609, 0.621, 0.485), winter, lobe=0.071, seed=4)
        pill((-0.503, 0.147, 1.017), (0.476, 0.451, 0.391), winter, lobe=0.044, seed=8)
        with fallen("Snowball", (0.473, -0.184), (-0.339, 0.663, 0.513)):
            pill(O, (0.361, 0.368, 0.372), winter, lobe=0.043)
            eyes((0, -0.335, 0.052), 0.133, 0.051)
            for x in row(5, 0.077):
                ell((x, -0.333 + 0.818 * x * x, -0.152 + 1.96 * x * x), 0.025, ink, n=8)
        with fallen("Hat", (1.2, 0.141), (0.011, 1.116, 0.318)):
            cyl(O, 0.413, 0.068, coal)
            cyl((0, 0, 0.193), 0.302, 0.368, coal)
            cyl((0, 0, 0.076), 0.314, 0.089, cherry)
        ring((-0.497, 0.154, 1.262), 0.343, 0.076, red)
        if detail("A detached carrot, dropped coal buttons and a snapped twig"):
            stick((0.102, -0.541, 0.06), (0.436, -0.841, 0.031), 0.079, orange, 0.016)
            for j in range(3):
                ell(
                    (-0.723 + 0.194 * j, -0.506 - 0.154 * sin(j), 0.054),
                    0.059,
                    ink,
                    n=8,
                )
            stick((-0.701, 0.141, 1.032), (-1.166, -0.044, 1.414), 0.044, bark, 0.026)
            stick((-1.046, -0.038, 1.341), (-1.037, 0.061, 1.521), 0.027, bark)
            for j in range(7):
                ell(
                    (1.153 * cos(j * 0.971), 0.747 * sin(j * 0.971), 0.046),
                    (0.184, 0.167, 0.079),
                    winter,
                )
    else:
        for t in sides:
            cyl((t * 2.079, 0, 0.186), 0.34, 0.377, white, r2=0.268)
            cyl((t * 2.079, 0, 0.621), 0.212, 0.655, teal, r2=0.139)
            cyl((t * 2.079, 0, 0.824 + 0.232 * t), 0.093, 1.623 + 0.594 * t, ivory)
            with fallen(
                "Arch" + str(1 if t < 0 else 2),
                (t * 1.844, -0.361),
                (-1.37, 0.192, 0.59 * t),
            ):
                with at(scale=(-t, 1, 1)):
                    arc((2.077, 0, 0), 2.077, 0.126, white, 0.612 * P, P, F, n=16)
                    arc((2.077, 0, 0), 1.88, 0.067, gold, 0.617 * P, P, F, n=16)
                    for j in range(3):
                        a = 2.067 + j * 0.401
                        bouquet((2.077 + 2.065 * cos(a), -0.074, 2.068 * sin(a)), 0.327)
            if detail(
                "Collapsed flower sprays, draped ribbons and a heart that fell off"
            ):
                curl(
                    [
                        (t * 2.076, 0, 1.073 + 0.367 * t),
                        (t * 1.702, 0.512, 1.043),
                        (t * 1.9, -1.059, 0.317),
                        (t * 1.452, -1.37, 0.053),
                    ],
                    0.062,
                    rose,
                )
        with fallen("Heart", (0.014, -0.497), (-0.904, 0.113, 0.412)):
            heart(O, 0.579, rose)
        for j in range(14):
            a = j * 2.399
            flower(
                (1.527 * cos(a), -0.23 + 0.793 * sin(a), 0.017),
                0.158,
                rose if j % 2 else blush,
                cream,
                6,
            )


@group(
    "oddities",
    "junk_magnet potion_puddle cracked_core fluted_column_fall windmill_tangle broken_harp payday loose_head_helper egg_escape duck_deflated bowling_runaway grounded_rocket",
)
def strange_damage(i, name):
    ident = [314, 321, 322, 327, 329, 341, 343, 352, 361, 370, 374, 386][i]
    damage(
        ident,
        [
            "Magnet dislodged from cradle",
            "Two vessels broken",
            "Containment ring broken",
            "Column cracked",
            "Windmill blade snapped",
            "Dropped soundboard",
            "Chest opened on impact",
            "Head pulled off mount",
            "Hatchling emerged",
            "Losing air",
            "Blue case split",
            "Cargo stage off cradle",
        ][i],
    )
    if i == 0:
        with fallen(
            "Magnet", (-0.016, 0.196), (-1.29, 0.057, 0.214), 0.795, 0, (0, 0, 0.896)
        ):
            arc((0, 0, 0.841), 0.614, 0.231, red, P, T, F, 24, 16)
            for t in sides:
                cyl((t * 0.614, 0, 1.252), 0.231, 0.827, red, n=20)
                cyl((t * 0.614, 0, 1.68), 0.236, 0.081, ivory, n=20)
                cyl((t * 0.614, 0, 1.901), 0.231, 0.388, chrome, n=20)
                for z in row(3, 0.064):
                    ring((0.614 * t, 0, 1.891 + z), 0.229, 0.011, gun)
            if detail(
                "Magnetized spanners, stray washers, snapped pine chocks and hardware"
            ):
                from kits.workshop import spanner

                for t in sides:
                    with at((t * 0.631, -0.191, 2.013), (0.123, t * 0.854, 0)):
                        spanner(0.146, gun, True)
                    for j in range(3):
                        ring(
                            (t * 0.669 + 0.111 * sin(j * 2), 0.088 * cos(j * 2), 2.097),
                            0.087,
                            0.018,
                            iron,
                            n=11,
                            k=6,
                        )
        for t in sides:
            with at((0.571 * t, -0.773, 0.073), (0, 0, -0.39 * t), (-t, 1, 1)):
                split_board(O, 0.697, 0.539, 0.122, oak)
                box((-0.126, 0, 0.216), (0.277, 0.516, 0.336), wood)
                strap((-0.142, 0, 0.189), (0.076, 0.511, 0.531), orange)
        fasteners((0.266, 0.881), 0.289, 7)
    elif i == 1:
        box((0, 0, 0.067), (1.347, 0.681, 0.134), gun)
        for t in sides:
            with at((t * 0.618, 0, 0.071), (0, t * 0.281, 0)):
                tube(
                    [
                        (0, -0.261, 0),
                        (0, -0.258, 0.553),
                        (0, -0.21, 0.644),
                        (0, 0.224, 0.644),
                        (0, 0.264, 0.563),
                        (0, 0.261, 0),
                    ],
                    0.032,
                    gun,
                    n=7,
                )
        cyl((-0.436, 0, 0.394), 0.204, 0.562, teal, r2=0.061, n=18)
        cyl((-0.436, 0, 0.732), 0.068, 0.247, glass)
        cyl((-0.436, 0, 0.893), 0.069, 0.121, oak)
        for j, c in enumerate([purple, lime]):
            x = j * 0.432
            shard_shell(
                (x, 0, 0.124),
                [0.213, 0.178, 0.148, 0.117],
                0.461,
                c,
                0,
                [0.374, 0.297, 0.657, 1, 0.541, 0.694, 0.231, 0.123, 0.374],
                k=16,
                th=0.024,
                trim=ice,
            )
            spill((x + 0.017, -0.321, 0.129 + j * 0.001), 0.309, 0.163, c, 0.02, 2 + j)
            curl(
                [
                    (x, -0.219, 0.143),
                    (x, -0.427, 0.24),
                    (x + 0.089, -0.373, 0.076),
                    (x + 0.136, -0.459, 0.032),
                ],
                0.064,
                c,
            )
            spill(
                (x + 0.19, -0.607, 0.005 * j),
                0.511,
                0.436,
                c,
                0.038,
                7 - j,
                mix(c, white, 0.504),
            )
        if detail("Stoppers, measuring marks, colored trails and rising fizz"):
            for j in range(4):
                box(
                    (-0.436, -0.181 + 0.021 * j, 0.246 + 0.086 * j),
                    (0.108, 0.019, 0.024),
                    white,
                )
            for j in range(7):
                a = j * 2.399
                ell(
                    (0.32 + 0.124 * cos(a), -0.643 + 0.046 * sin(a), 0.057 + 0.067 * j),
                    0.058 - 0.004 * j,
                    "L95ff90",
                    n=9,
                )
            for j, x in enumerate((-0.111, 0.811)):
                with fallen("Stopper" + str(j), (x, -0.634), (1.461, 0, 0.7 * j)):
                    cyl(O, 0.067, 0.237, glass)
                    cyl((0, 0, 0.149), 0.069, 0.143, oak)
            fragments(
                (0.134, -0.616, 0),
                0.793,
                0.661,
                18,
                [ice, glass, white],
                0.061,
                0.024,
                5,
            )
    elif i == 2:
        cyl((-0.173, 0.13, 0.102), 0.578, 0.204, navy)
        with at((-0.173, 0.13, 0.741), (0.244, 0.773, -0.474)):
            for j in range(3):
                arc(
                    O,
                    0.631,
                    0.052,
                    gun,
                    -0.371 + j * 0.104,
                    4.606 - j * 0.179,
                    (sin(0.92 * j), cos(0.92 * j), 0.316),
                    n=19,
                )
            ell(O, 0.439, "L7ff3ff", n=20)
            for j in range(5):
                arc(
                    O,
                    0.451,
                    0.027,
                    teal,
                    j * 0.681,
                    2.478 + j * 0.77,
                    (sin(j), cos(j), 0.781),
                    n=14,
                    k=6,
                )
        with fallen("Segment", (0.456, -0.247), (-1.417, 0.138, 1.16)):
            arc(O, 0.629, 0.049, gun, -0.283, 1.693, n=15)
        if detail(
            "Flare through split rings, displaced insulators and chipped containment jacket"
        ):
            for j in range(6):
                a = j * 2.398
                ell((0.936 * cos(a), 0.713 * sin(a), 0.094), 0.096, orange)
            for j in range(4):
                with at((0.064, -0.124, 0.648), (0, 0.379 + 0.279 * j, -0.456)):
                    crystal(
                        O, 0.147, 0.626 - 0.051 * j, aqua, rot=(0.113, 0.084 * j, 0)
                    )
            fragments(O, 1.061, 0.977, 14, [gun, teal, ice], 0.113, 0.067, 4)
    elif i == 3:
        with at((-0.783, 0.153, 0)):
            box((0, 0, 0.132), (1.424, 1.423, 0.259), ivory)
            for z in (0.303, 0.432):
                cyl((0, 0, z), 0.642, 0.102, sand)
            cyl((0, 0, 0.569), 0.514, 0.628, cream, r2=0.492, n=24)
            for j, (x, y) in enumerate(circle(16)):
                h = 0.476 + 0.229 * cos(j * 4.327)
                stick(
                    (0.51 * x, 0.51 * y, 0.441),
                    (0.509 * x, 0.509 * y, 0.454 + h),
                    0.061,
                    ivory,
                )
            shard_shell(
                (0, 0, 0.786),
                0.501,
                0.396,
                cream,
                0,
                [0.118, 0.419, 0.714, 0.461, 0.97, 0.713, 0.297, 0.784, 0.228, 0.118],
                k=24,
                th=0.201,
            )
        with fallen(
            "Capital", (0.931, -0.186), (0.066, 1.483, -0.411), origin=(0, 0, 1.096)
        ):
            cyl((0, 0, 1.081), 0.491, 2.161, cream, r2=0.413, n=24)
            box((0, 0, 2.237), (1.423, 1.423, 0.26), ivory)
            for z in (1.987, 2.126):
                cyl((0, 0, z), 0.64, 0.092, sand)
            if detail("Uneven snapped flutes, scroll caps and a spray of stone chips"):
                for j, (x, y) in enumerate(circle(16)):
                    stick(
                        (0.483 * x, 0.483 * y, 0.092 * cos(j * 4.882)),
                        (0.409 * x, 0.409 * y, 2.034),
                        0.068,
                        ivory,
                        0.048,
                    )
                for t in sides:
                    cyl((0.528 * t, 0, 2.089), 0.17, 1.32, ivory, Y)
        fragments(
            (-0.327, -0.117, 0),
            1.973,
            1.492,
            22,
            [sand, stone, cream],
            0.223,
            0.183,
            21,
        )
    elif i == 4:
        with fallen("Hub", (-0.299, -0.054), (-1.552, 0.113, 0.198)):
            disk(O, 0.343, 0.617, iron)
            disk((0, -0.321, 0), 0.229, 0.192, brass)
            for j in range(4):
                with at(rot=(0, 0.419 + j * P / 2, 0)):
                    h = 3.311 if j in (0, 3) else 0.921 if j == 1 else 1.973
                    box((0, 0, h * 0.517), (0.181, 0.229, h), wood)
                    if j != 1:
                        box(
                            (0.364, 0, (h + 0.921) * 0.5),
                            (0.724, 0.08, h - 0.921),
                            cream,
                        )
                        if detail(
                            "Missing lattice sections, red tips and frayed batten ends"
                        ):
                            for k in range(7 if j != 2 else 3):
                                box(
                                    (0.339, -0.078, 1.04 + 0.367 * k),
                                    (0.808, 0.063, 0.072),
                                    oak,
                                )
                            if j != 2:
                                box((0.333, -0.091, 3.237), (0.827, 0.099, 0.18), red)
        with fallen("Panel", (1.401, -0.961), (0.061, 0.293, 0.467)):
            split_board(O, 2.317, 0.712, 0.093, cream)
            for u in row(6, 0.357):
                box((u, 0, 0.062), (0.081, 0.832, 0.083), oak)
            box((0, -0.351, 0.034), (2.443, 0.171, 0.174), wood)
            box((-1.091, 0, 0.103), (0.184, 0.818, 0.087), red)
        fragments(
            (0.148, 0.126, 0), 2.796, 2.181, 19, [wood, cream, honey], 0.229, 0.096, 7
        )
    elif i == 5:
        with fallen(
            "Harp", (-0.243, 0.093), (-1.422, 0.047, -0.461), origin=(0, 0, 0.857)
        ):
            box((0, 0, 0.117), (1.214, 0.339, 0.215), brass)
            beam((0.477, 0, 0.157), (-0.351, 0, 1.416), 0.132, wood)
            cyl((0.51, 0, 0.471), 0.081, 0.692, brass)
            curl(
                [
                    (-0.403, 0, 1.436),
                    (0.027, 0, 1.164),
                    (0.157, 0, 1.894),
                    (0.534, 0, 1.616),
                ],
                0.093,
                gilt,
            )
            ring((0.514, 0, 1.674), 0.087, 0.031, gilt, Y)
            if detail("Slack metallic strings, bent neck, uprights and pearl pins"):
                for j in range(12):
                    x = -0.252 + 0.065 * j
                    p = (x, 0, 0.157 + (0.477 - x) * 1.259 / 0.828)
                    ell((p[0], -0.059, p[2]), 0.021, white, n=8)
                    q = min(
                        bez(
                            [
                                (-0.403, 0, 1.436),
                                (0.027, 0, 1.164),
                                (0.157, 0, 1.894),
                                (0.534, 0, 1.616),
                            ],
                            100,
                        ),
                        key=lambda u: abs(u.x - x),
                    )
                    if j < 4 or j == 11:
                        stick(p, q, 0.011, gilt, n=6)
                    else:
                        curl(
                            [
                                p,
                                (p[0] + 0.23 * sin(j), -0.141, 0.863 - 0.048 * j),
                                (p[0] - 0.144, -0.041, 0.567),
                            ],
                            0.009,
                            gilt,
                            n=6,
                        )
                        stick(
                            q,
                            (p[0] + 0.046, 0, 1.059 + 0.121 * cos(j)),
                            0.009,
                            brass,
                            n=6,
                        )
        with fallen("Pillar", (0.679, -0.076), (0.029, 1.487, 1.039)):
            cyl(O, 0.079, 0.857, brass)
            for t in sides:
                ring((0, 0, 0.372 * t), 0.086, 0.022, gilt, n=12)
        fragments(
            (0.119, -0.126, 0), 0.968, 1.018, 11, [wood, sand, gilt], 0.087, 0.064, 16
        )
    elif i == 6:
        with at((-0.203, 0.156, 0)):
            box((0, 0, 0.244), (1.039, 0.709, 0.475), wood, 0.048)
            box((0, 0, 0.466), (0.968, 0.611, 0.047), nut)
            for t in sides:
                box((t * 0.391, 0, 0.257), (0.084, 0.746, 0.461), bark)
                ring((t * 0.548, 0, 0.344), 0.106, 0.027, gilt, X)
            with part("Lid", (0, 0.354, 0.471)), at((0, 0.354, 0.471), (-1.167, 0, 0)):
                with at((0, -0.354, 0), rot=axes(X)):
                    shard_shell(
                        (0, 0, -0.513),
                        0.359,
                        1.031,
                        wood,
                        0,
                        1,
                        P / 2,
                        3 * P / 2,
                        k=15,
                        th=0.049,
                    )
                for t in sides:
                    arc(
                        (t * 0.392, -0.352, 0),
                        0.356,
                        0.041,
                        brass,
                        P / 2,
                        3 * P / 2,
                        X,
                        n=14,
                    )
                    for a in [0.209, 0.511, 0.79]:
                        bolt(
                            (
                                t * 0.392,
                                -0.352 + 0.369 * cos(P * a),
                                0.369 * sin(P * a),
                            ),
                            0.026,
                            (0, cos(P * a), sin(P * a)),
                            gilt,
                        )
                    cyl((t * 0.394, 0, 0), 0.041, 0.162, brass, X)
                box((0, -0.701, 0.068), (0.198, 0.049, 0.141), brass)
            for j in range(28):
                a = j * 2.39
                cyl(
                    (0.378 * cos(a), 0.179 * sin(a * 2.156), 0.496 + 0.051 * (j % 3)),
                    0.081,
                    0.046,
                    gilt,
                    n=10,
                )
        for j in range(26):
            a = j * 2.399
            x = 0.366 + 0.69 * cos(a) * (0.297 + 0.031 * j)
            y = -0.494 + 0.484 * sin(a)
            cyl((x, y, 0.023), 0.083, 0.044, brass if j % 3 else gilt, n=12)
        if detail("Popped lock, spilled coins, pearl string and cut gems"):
            for j in range(13):
                a = 0.263 * j
                ell(
                    (-0.599 + 0.341 * cos(a), -0.333 - 0.367 * sin(a), 0.053),
                    0.046,
                    cream,
                    n=9,
                )
            for j, c in enumerate([red, aqua, lilac]):
                gem(
                    (0.312 + 0.219 * j, -0.547 + 0.138 * cos(2.212 * j), 0.109),
                    0.144,
                    c,
                )
            box((-0.023, -0.694, 0.046), (0.178, 0.224, 0.076), brass)
            with at((-0.023, -0.694, 0.079), (-P / 2, 0, 0)):
                keyhole(O, 0.094)

    elif i == 7:
        with fallen(
            "Body", (-0.349, 0.116), (-0.523, 0.247, -0.098), origin=(0, 0, 0.46)
        ):
            box((0, 0, 0.594), (0.611, 0.447, 0.533), aqua, 0.134, k=2)
            for t in sides:
                box(
                    (0.164 * t, -0.031, 0.196), (0.258, 0.426, 0.313), ivory, 0.109, k=2
                )
                p = (0.489 * t, -0.399, 0.663 + 0.109 * t)
                capsule((0.337 * t, 0, 0.764), p, 0.101, gun)
                with at(p, (1.077, 0.147, 0.06)):
                    arc((0, 0, -0.064), 0.116, 0.043, steel, -0.527, P + 0.524)
            disk((0, 0, 0.872), 0.151, 0.079, gun, Z)
            for x in row(4, 0.081):
                box((x, -0.231, 0.631), (0.057, 0.034, 0.104), coral if x < 0 else pane)
            for j, c in enumerate([red, lemon, iron]):
                curl(
                    [
                        (0, 0, 0.891),
                        (0.054, 0.109, 1.144),
                        (0.281, -0.016, 1.033 + 0.063 * j),
                        (0.311, -0.169, 0.949 + 0.029 * j),
                    ],
                    0.013,
                    c,
                )
        with fallen("Head", (0.451, -0.217), (-0.219, 0.391, 0.176)):
            box(O, (0.814, 0.611, 0.552), white, 0.177, k=3)
            box((0, -0.274, 0.027), (0.633, 0.141, 0.366), ink, 0.074, k=2)
            for t in sides:
                for u in sides:
                    stick(
                        (t * 0.143 - 0.069, -0.347, 0.024 + u * 0.063),
                        (t * 0.143 + 0.07, -0.346, 0.023 - u * 0.063),
                        0.021,
                        "L83edc4",
                        n=7,
                    )
            stick((0, 0, 0.22), (0.163, 0.037, 0.421), 0.024, chrome)
            ell((0.167, 0.038, 0.43), 0.061, red)
        if detail(
            "Broken display pixels, power leads, bent aerial and loose casing screws"
        ):
            fasteners((0.148, -0.463), 0.337, 7, gun)
            disk((-0.054, -0.382, 0.047), 0.109, 0.093, iron, Z)
            for a, b in circle(5):
                bolt((-0.054 + 0.071 * a, -0.382 + 0.071 * b, 0.094), 0.017, Z, chrome)
    elif i == 8:
        with at((-0.214, 0.127, 0)):
            cyl((0, 0, 0.133), 0.607, 0.246, gun, n=12)
            shard_shell(
                (0, 0, 0.226),
                [0.333, 0.493, 0.547, 0.556, 0.53],
                0.826,
                purple,
                0,
                [
                    0.41,
                    0.731,
                    0.626,
                    0.967,
                    0.663,
                    0.871,
                    0.302,
                    0.576,
                    0.241,
                    0.601,
                    0.333,
                    0.521,
                    0.41,
                ],
                k=24,
                th=0.048,
                trim=lime,
            )
            for j in range(7):
                with at(rot=(0, 0, j * T / 7)):
                    capsule((0, -0.537, 0.154), (0, -0.558, 0.589), 0.066, iron, 0.044)
                    ell((-0.136, -0.493, 0.417), (0.081, 0.064, 0.073), lime, n=9)
            with part("Hatchling", (0, 0, 0.411)):
                plush((0, 0, 0.811), (0.424, 0.361, 0.521), mint, q=0.806)
                ell((0.031, -0.147, 1.197), (0.486, 0.379, 0.392), lime)
                eyes((0.076, -0.471, 1.261), 0.19, 0.098, circle_white=1.391)
                smile((0.057, -0.528, 1.083), 0.108)
                for t in sides:
                    ell((t * 0.243, -0.451, 0.847), (0.12, 0.14, 0.118), mint)
                    curl(
                        [
                            (0.146 * t, 0, 1.376),
                            (0.211 * t, -0.018, 1.778),
                            (0.46 * t, -0.211, 1.613),
                        ],
                        0.031,
                        green,
                    )
                    ell((0.453 * t, -0.211, 1.614), 0.081, lemon)
            motion("Hatchling", "y", [-18, 19])
        if detail("Separated shell crown, tiny antenna bulbs and a lime cleavage line"):
            with fallen("Crown", (0.664, -0.377), (-0.513, 0.223, 0.541)):
                shard_shell(
                    O,
                    [0.433, 0.467, 0.42, 0.273, 0.094],
                    0.494,
                    purple,
                    [0.083, 0.197, 0.084, 0.324, 0.111, 0.327, 0.051, 0.083],
                    1,
                    k=21,
                    th=0.035,
                    trim=leaf,
                )
                ell((0, 0, 0.453), (0.201, 0.202, 0.074), purple)
                for j in range(7):
                    a = j * T / 7
                    ell((0.418 * cos(a), 0.421 * sin(a), 0.222), 0.061, lime, n=9)
            fragments(
                (-0.053, -0.079, 0),
                1.123,
                0.868,
                14,
                [purple, lilac, lime],
                0.114,
                0.061,
                12,
            )
    elif i == 9:
        # Retain the original soft-toy face above a buckled vinyl body.
        def wilt(v, key):
            x, y, z = v
            q = max(0, min(1, (1.91 - z) / 1.788))
            f = 0.359 + 0.527 * (1 - q)
            return (
                x * (1 + 0.226 * q) + 0.064 * sin(y * 6.77) * q - 0.061 * z,
                y + 0.174 * q * cos(3.23 * x + 0.41) - 0.093 * (1 - q),
                z * f + 0.056 * q * sin(5.47 * x - 1.431 * y),
            )

        with fallen("Vinyl", (0, 0), (0.238, -0.297, -0.142)):
            copy_mesh(370, mapper=wilt)
        if detail(
            "Twisted valve cap, flattened wing seam and a trail of soapy bubbles"
        ):
            with fallen("Stopper", (1.343, 0.241), (0.14, 1.293, 0)):
                cyl(O, 0.089, 0.241, coral)
                cyl((0, 0, 0.109), 0.166, 0.064, cherry)
            for j in range(9):
                a = j * 2.399
                r = 0.069 + 0.039 * (j % 3)
                ell((1.216 + 0.218 * cos(a), 0.394 + 0.397 * sin(a), r), r, glass, n=10)
                ell(
                    (
                        1.216 + 0.218 * cos(a) - 0.041,
                        0.394 + 0.397 * sin(a) - r * 0.718,
                        r * 1.482,
                    ),
                    r * 0.193,
                    white,
                    n=7,
                )
            for j in range(5):
                x = 0.349 * j - 0.691
                ell((x, 0.868, 0.146), (0.418, 0.386, 0.084), gold, (0, 0, -0.091 * j))
    elif i == 10:
        with at((-0.163, 0.232, 0)):
            crushed_crate(O, 1.307, 1.297, 0.386, blue)
        names = [
            (
                "Ball_%d_%d_%d" % (k, int(100 * (x + 0.5)), int(100 * (y + 0.5))),
                [red, aqua, purple, orange][int(abs(x * 10 + y * 12) + k) % 4],
            )
            for k in range(3)
            for x in row(3 - k, 0.406)
            for y in row(3 - k, 0.406)
        ]
        for j, (key, coat) in enumerate(names):
            if j < 6:
                x, y, z = -0.572 + 0.411 * (j % 3), 0.187 + 0.417 * (j // 3), 0.242
            else:
                x, y, z = [
                    (-0.997, -0.142),
                    (-1.077, -0.668),
                    (-0.817, -1.043),
                    (-0.354, -0.787),
                    (0.211, -1.329),
                    (0.473, -0.723),
                    (0.947, -0.516),
                    (1.216, -1.029),
                ][j - 6] + (0.197,)
            p = (x, y, z)
            with part(key, p), at(p, (0.346 * sin(j), 0.263 * cos(j), 0.916 * j)):
                ell(O, 0.199, coat, n=16)
                if detail(
                    "Recessed finger holes and 14 independently recoverable balls"
                ):
                    for u, v in circle(3):
                        ell((u * 0.052, -0.161, 0.102 + v * 0.042), 0.023, ink, n=8)
        fragments((0.117, -0.368, 0), 1.142, 0.732, 13, [wood, blue], 0.092, 0.046, 17)
    else:
        with fallen("Stage", (-0.216, 0.214), (P / 2, 0.009, 0.271)):
            cyl(O, 1.024, 5.18, white, n=24)
            for j in range(3):
                ring((0, 0, -0.293 + 0.518 * j), 1.009, 0.077, fog, n=24)
            for j in range(4):
                with at(rot=(0, 0, P / 4 + j * P / 2)):
                    poly(
                        [
                            (0.59, -2.271),
                            (1.608, -2.779),
                            (1.34, -1.366),
                            (0.836, -0.869),
                        ],
                        0,
                        0.213,
                        navy,
                        F,
                    )
            for x, y in circle(5):
                cyl((0.894 * x, 0.898 * y, -2.673), 0.144, 0.511, gun)
            cyl((0, 0, 2.607), 0.948, 0.128, gun, n=24)
            ring((0, 0, 2.666), 0.879, 0.069, steel, n=20)
            for x, y in circle(6):
                bolt((0.673 * x, 0.679 * y, 2.693), 0.119, Z, brass)
            if detail(
                "Separated cone, torn feed pipes, loose inspection hatch and cradle halves"
            ):
                for t in sides:
                    cyl((t * 0.721, -0.713, -0.651), 0.073, 3.866, chrome)
                    curl(
                        [
                            (t * 0.72, -0.714, 1.194),
                            (t * 0.719, -0.741, 2.317),
                            (t * 1.436, -0.477, 1.977),
                            (t * 1.372, -0.483, 2.76),
                        ],
                        0.073,
                        steel,
                    )
                for z in row(3, 0.57):
                    disk((0, -1.012, 0.493 + z), 0.197, 0.127, teal)
        with fallen("Nose", (1.511, -3.039), (1.037, -0.526, 0.419)):
            cyl(O, 1.21, 2.143, red, r2=0.083, n=24)
            cyl((0, 0, -1.053), 1.19, 0.146, cherry, n=24)
            cyl((0, 0, -1.141), 0.982, 0.092, iron, n=24)
        for t in sides:
            split_board(
                (1.419 * t, -0.347 + 0.837 * t, 0.098),
                1.691,
                0.371,
                0.191,
                wood,
                (0, 0, 0.612 * t),
            )
        fragments(
            (0.36, -2.129, 0), 2.47, 0.994, 22, [gun, navy, cream, red], 0.177, 0.089, 8
        )
