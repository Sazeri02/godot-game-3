"""Silhouette-led destinations for seven regions. ID range 1270-1324."""

from landscape import *

GROUPS = []
group = group_into(GROUPS)


@group(
    "buttercup",
    "rosehill_chapel orchard_reception buttercup_milk_house four_sails_mill peach_promenade_wheel sunflower_maze_gate poppy_keep meadow_balloon_launch",
)
def buttercup(i, name):
    note(region="Buttercup Valley")
    if i == 0:
        # White stucco and red tile with a bell tower offset from the nave.
        wall = "ffdfae"
        tile = "cb5d3c"
        endwall(7.24, 11.871, 0, 5.563, wall, 0.779, "ac8170")
        gable((0, 0, 5.581), 7.311, 11.898, 2.713, tile, wall, 0.329, "934c39", 8)
        for t in sides:
            for y in row(4, 2.819):
                with at((t * 3.62, y, 1.477), (0, 0, t * P / 2)):
                    arched_light(O, 3.113, 1.297, ivory, marine)
                    box((1.124, -0.118, 0.791), (0.383, 0.392, 4.576), cream)
            for v in row(2, 2.593):
                box((t * 3.301, v - 4.437, 2.766), (0.57, 0.656, 5.531), cream)
            box((t * 3.338, -6.116, 2.871), (0.471, 0.375, 5.442), ivory)
            box((t * 3.339, -6.123, 5.314), (0.601, 0.526, 0.298), cream)
            timer_lamp((t * 2.174, -5.954, 2.166), copper)
            for u in row(3, 0.232):
                pill(
                    (t * 2.724 + u, -6.251, 0.811),
                    (0.511, 0.413, 0.497),
                    fern,
                    seed=3 + u,
                )
            bouquet((t * 2.691, -6.539, 1.133), 0.443)
        box((0, -5.983, 0.338), (4.061, 2.213, 0.672), stone)
        step_bank((0, -7.016, 0), 4.071, 4, 0.168, 0.341)
        door((0, -5.963, 0.679), 2.394, 2.371, bark, ivory, "arch", 0)
        box((0, -6.141, 1.848), (0.073, 0.084, 2.349), wood)
        stone_arc((0, -6.166, 0.688), 1.292, 2.277, 0.212, 0.318, ivory)
        for t in sides:
            ring((t * 0.204, -6.261, 1.838), 0.109, 0.026, brass, F)
        disk((0, -5.954, 5.994), 0.981, 0.293, ivory)
        disk((0, -6.109, 5.994), 0.803, 0.073, marine)
        for x, z in circle(8):
            stick(
                (0, -6.143, 5.997), (0.771 * x, -6.143, 5.997 + 0.771 * z), 0.047, honey
            )
        heart((0, -6.176, 5.978), 0.353, blush)
        with at((-3.883, 2.637, 0)):
            endwall(3.368, 3.368, 0, 10.214, wall, 0.791, stone)
            for z in (4.722, 8.073, 10.091, 12.978):
                box((0, 0, z), (3.621, 3.621, 0.234), ivory)
            for j in range(4):
                with at(rot=(0, 0, j * P / 2)):
                    clockface((0, -1.686, 9.096), 0.763)
                    box((1.378, -1.375, 11.557), (0.547, 0.548, 2.81), wall)
                    stone_arc((0, -1.396, 10.196), 1.028, 1.402, 0.292, 0.57, ivory)
            bigbell((0, 0, 11.139), 0.852, copper)
            beam((-0.094, 0, 12.046), (0.094, 0, 12.817), 0.137, iron)
            hip((0, 0, 13.071), 3.291, 3.291, 1.351, tile, 0.041)
            cyl((0, 0, 15.056), 0.068, 1.464, brass)
            cyl((0, 0, 15.272), 0.068, 0.867, brass, X)
        cyl((0, 5.263, 2.367), 3.181, 4.731, wall, n=14)
        cyl((0, 5.263, 5.542), 3.583, 1.848, tile, r2=0.417, n=14)
        if detail("Entwined wedding garland, roses, sconces and chapel aisle"):
            arc((0, -6.393, 2.971), 1.414, 0.092, green)
            for k in range(11):
                a = P * k / 10
                flower(
                    (1.422 * cos(a), -6.467, 2.976 + 1.421 * sin(a)),
                    0.183,
                    white if k % 2 else pink,
                    gold,
                    6,
                    (P / 2, 0, 0),
                )
            box((0, -6.526, 0.687), (1.682, 1.105, 0.032), cherry)
            for k in range(4):
                box(
                    (0, -7.172 - 0.341 * k, 0.681 - 0.168 * k),
                    (1.691, 0.346, 0.039),
                    cherry,
                )
        front(-8.612)
        socket("Aisle", (0, -6.812, 0.723))
    elif i == 1:
        bandstand((0, 0, 0), 4.253, 3.882, white, pink, 12)
        flag((0, 0, 6.612), 2.031, rose, 0.629)
        for t in sides:
            x = t * 2.093
            y = -3.681
            curve = [
                (t * 1.139, -4.171, 3.722),
                (x, -4.169, 2.577),
                (t * 3.063, -3.136, 3.704),
            ]
            curl(curve, 0.089, rose)
            bouquet((t * 1.087, -4.201, 3.486), 0.578)
            for j, v in enumerate(row(3, 1.933)):
                with at((t * 2.411, v, 0.344), (0, 0, -t * P / 2)):
                    bench(O, 1.653, ivory, white)
        cyl((0, 1.821, 0.802), 0.503, 1.049, cream)
        cyl((0, 1.821, 1.331), 1.191, 0.159, ivory)
        # A striped canopy with the wedding emblem hung clear of the drip line.
        for j in range(12):
            with at(rot=(0, 0, j * P / 6)):
                tube(
                    [(0, -4.954, 4.031), (0, -3.282, 4.957), (0, -0.311, 6.732)],
                    0.046,
                    ivory,
                )
                for x in row(3, 0.691):
                    ell(
                        (x, -4.829, 3.911),
                        (0.383, 0.137, 0.249),
                        rose if j % 2 == 0 else ivory,
                        q=0.862,
                        n=10,
                    )
        stick((0, -4.101, 3.843), (0, -5.089, 3.994), 0.066, white)
        heart((0, -5.031, 4.036), 0.711, rose)
        socket("Cake", (0, 1.821, 1.412))
        front(-5.249)
    elif i == 2:
        lathe(
            O,
            [
                (3.294, 0.002),
                (3.533, 0.422),
                (3.422, 4.982),
                (3.297, 5.389),
                (2.08, 6.817),
                (2.067, 7.926),
            ],
            ivory,
            n=24,
        )
        for r, z in [(3.511, 0.578), (3.487, 4.966), (2.121, 7.443)]:
            cyl((0, 0, z), r, 0.254, teal, n=24)
        cyl((0, 0, 8.124), 2.354, 0.688, marine, b=0.187)
        cyl((0, 0, 8.512), 1.281, 0.292, teal)
        for t in sides:
            ring((3.411 * t, 0, 5.156), 0.842, 0.145, gun, F)
            with at((t * 3.403, 0, 2.559), (0, 0, t * P / 2)):
                light_window(O, 1.621, 1.976, teal, pane)
        door((0, -3.478, 0.131), 1.713, 2.411, teal, white)
        awning((0, -3.591, 2.991), 3.446, 1.311, sky)
        flower((0, -3.484, 4.011), 0.797, white, gold, 7, (P / 2, 0, 0))
        front(-5.144)
    elif i == 3:
        lathe(
            O,
            [(3.547, 0), (3.496, 0.841), (2.672, 6.617), (2.24, 9.486)],
            ivory,
            n=14,
            flat=True,
        )
        cyl((0, 0, 4.483), 3.892, 0.286, wood, n=14)
        roundwalk((0, 0, 4.619), 3.712, 1.077, wood)
        cyl((0, 0, 9.397), 2.654, 0.414, cherry)
        lathe(
            (0, 0, 9.506),
            [
                (2.659, 0),
                (2.379, 0.718),
                (1.844, 1.476),
                (0.706, 2.132),
                (0.129, 2.307),
            ],
            clay,
            14,
            flat=True,
        )
        for j in range(10):
            with at(rot=(0, 0, j * T / 10)):
                beam((0, -3.027, 3.593), (0, -3.766, 4.419), 0.179, wood)
                if j in (2, 5, 8):
                    light_window((0, -3.131, 2.437), 0.986, 1.543, bark, pane)
        door((0, -3.481, 0.119), 1.569, 2.349, bark, cream, "arch")
        disk((0, -3.013, 8.254), 0.402, 2.706, wood)
        with part("Sails", (0, -4.221, 8.254)):
            for k in range(4):
                with at((0, -4.291, 8.254), (0, k * P / 2 + 0.553, 0)):
                    box((0, 0, 3.423), (0.19, 0.189, 6.96), bark)
                    box((0.677, 0, 4.354), (1.214, 0.092, 4.823), cream)
                    for j in range(8):
                        box(
                            (0.536, -0.043, 1.922 + j * 0.71),
                            (1.811, 0.123, 0.081),
                            wood,
                        )
                    for v in (0.677, 1.302):
                        box((v, -0.058, 4.315), (0.072, 0.077, 5.074), wood)
            disk((0, -4.431, 8.254), 0.524, 0.464, red)
            disk((0, -4.691, 8.254), 0.237, 0.114, brass)
        motion("Sails", "z")
        flag((0, 0, 11.811), 1.742, red, 0.748)
        front(-4.836)
    elif i == 4:
        box((0, 0, 0.341), (14.927, 6.562, 0.687), stone)
        for t in sides:
            y = t * 1.889
            for s in sides:
                beam((s * 4.322, y, 0.563), (0, y, 9.524), 0.429, teal)
            disk((0, y, 9.524), 0.643, 0.678, teal)
        disk((0, 0, 9.524), 0.344, 4.651, gun)
        with part("Wheel", (0, 0, 9.524)):
            for t in sides:
                for u in (6.352, 7.318):
                    ring((0, t * 0.897, 9.524), u, 0.109, rose, F, n=36, k=7)
            for j in range(12):
                x = 7.312 * cos(T * j / 12)
                z = 9.524 + 7.312 * sin(T * j / 12)
                disk((x, 0, z), 0.111, 2.332, gun)
                for t in sides:
                    stick((0, t * 1.014, 9.524), (x, t * 0.911, z), 0.077, cream)
                    ell((x, t * 1.117, z), 0.194, lamp)
                key = "Seat" + str(j)
                with part(key, (x, 0, z)):
                    with at((x, 0, z)):
                        c = [red, orange, cream, teal][j % 4]
                        box((0, 0, -1.31), (1.774, 1.451, 0.926), c, 0.274, k=2)
                        box((0, 0, -0.844), (1.626, 1.324, 0.114), ivory)
                        for t in sides:
                            stick(
                                (0, t * 0.619, 0), (0, t * 0.657, -0.986), 0.061, steel
                            )
                        box((0, 0, -0.142), (1.636, 1.328, 0.176), c, 0.077, k=2)
                motion(key, "z")
        motion("Wheel", "z")
        heart((0, -2.398, 9.481), 1.407, red)
        step_bank((0, -3.24, 0.012), 4.393, 4, 0.166)
        front(-4.894)
    elif i == 5:
        for t in sides:
            x = 3.837 * t
            box((x, 0, 0.303), (1.842, 1.834, 0.64), stone)
            box((x, 0, 2.559), (0.837, 0.851, 4.781), wood)
            for u in row(2, 1.611):
                lean = t * (0.226 + u * 0.54)
                h = 4.611 + 1.043 * u
                taper_curve(
                    [
                        (x, -0.491, 0.31),
                        (x + lean, -0.598, h * 0.52),
                        (x + u, -0.683, h),
                    ],
                    [0.172, 0.143, 0.101],
                    fern,
                )
                flower(
                    (x + u, -0.687, h),
                    1.177 if u < 0 else 0.792,
                    gold,
                    bark,
                    13,
                    (1.287, t * 0.214, 0),
                )
                for j in range(3):
                    leafbud(
                        (x + lean, -0.552, 1.411 + 0.593 * j),
                        1.151,
                        green,
                        (0.42, 0, (-1) ** j * 1.547),
                    )
            for j in range(3):
                pill(
                    (x + 1.149 * t, j * 1.833, 0.842),
                    (1.553, 1.247, 1.281),
                    meadow,
                    seed=j,
                )
        box((0, 0, 5.224), (9.072, 1.029, 1.268), oak, 0.087)
        for v in row(5, 1.443):
            arrow((v, -0.582, 5.172), 0.891, cream, 1 if v > 0 else -1)
        flower((0, -0.641, 5.27), 1.611, lemon, bark, 13, (P / 2, 0, 0))
        bunting((-3.827, -0.581, 4.741), (3.827, -0.581, 4.741), 11)
        if detail(
            "Knee braces, check-in lanterns and dark seed clusters on the maze arch"
        ):
            for t in sides:
                beam((t * 3.74, 0, 3.121), (t * 2.208, 0, 4.729), 0.277, wood)
                timer_lamp((t * 3.396, -0.452, 2.363), iron)
            for x, z in circle(9):
                ell(
                    (x * 0.336, -1.351, 5.27 + z * 0.336),
                    (0.108, 0.085, 0.107),
                    wood,
                    n=8,
                )
        front(-2.416)
    elif i == 6:
        for t in sides:
            x = t * 4.673
            tower((x, 0, 0), 2.176, 9.614, cream, red, ivory, 10)
            flag((x, 0, 12.166), 1.974, cherry, 0.776)
            for j in range(5):
                box((t * (2.171 + j * 0.247), 0, 2.401), (0.339, 2.851, 4.797), sand)
        stone_arc((0, 0, 0.015), 2.269, 2.473, 0.962, 2.97, stone)
        box((0, 0.086, 6.264), (7.483, 3.379, 1.843), cream)
        for x in row(7, 1.148):
            box((x, 0.036, 7.449), (0.623, 3.321, 0.911), cream)
        for v in row(4, 1.427):
            arched_light((v, -1.598, 5.811), 1.189, 0.662, honey, pane)
        for t in sides:
            with at((4.733 * t, -1.881, 5.697)):
                poly(
                    [
                        (-0.743, 1.213),
                        (0.743, 1.213),
                        (0.743, -0.783),
                        (0, -1.437),
                        (-0.743, -0.783),
                    ],
                    0.227,
                    0.139,
                    cherry,
                    F,
                )
                flower((0, -0.343, 0.251), 0.632, orange, umber, 6, (P / 2, 0, 0))
        front(-3.242)
    else:
        cyl((0, 0, 0.152), 5.179, 0.303, wood, n=24)
        cyl((0, 0, 0.339), 4.964, 0.093, honey, n=24)
        ring((0, 0, 0.39), 3.561, 0.11, white, n=28)
        for j in range(10):
            a = 2.182 + T * j / 12
            p = (4.692 * cos(a), 4.692 * sin(a), 0.43)
            if p[1] < -3.773:
                continue
            with at(p):
                cyl((0, 0, 0.537), 0.138, 1.263, wood)
                ring((0, 0, 1.124), 0.163, 0.034, gun, Y)
                if j % 3 == 0:
                    warning_lamp((0, 0, 1.156), orange, 0.113)
        for t in sides:
            with at((t * 2.978, 2.528, 0.384)):
                for v in row(2, 0.727):
                    cyl((v, 0, 0.656), 0.316, 1.342, red, b=0.174)
                box((0, 0.526, 0.831), (1.661, 0.442, 1.612), gun)
                for v in row(2, 0.727):
                    gauge((v, 0.247, 1.369), 0.186)
        cyl((0, 4.436, 3.921), 0.096, 7.186, steel)
        for j in range(5):
            with at((j * 0.659, 4.427, 7.316 - j * 0.109), (0, P / 2 + 0.152, 0)):
                cyl(
                    O,
                    0.524 - j * 0.056,
                    0.694,
                    red if j % 2 == 0 else ivory,
                    r2=0.469 - 0.056 * j,
                )
        with at((0, 0, 0.408), (P / 2, 0, P / 2)):
            arrow(O, 3.884, red)
        socket("Basket", (0, 0, 0.498))
        front(-5.436)


@group(
    "pinewood",
    "cedar_log_flume sawtooth_weir canopyside_ranger_hut century_tree_arch bear_sanctuary rainbow_trout_hatchery firefly_amphitheater pinewood_halt",
)
def pinewood(i, name):
    note(region="Pinewood Heights")
    if i == 0:
        box((0, -3.849, 0.421), (5.47, 5.049, 0.756), bark)
        box((0, -3.871, 0.824), (5.033, 4.761, 0.117), aqua)
        for t in sides:
            x = 1.543 * t
            for j in range(5):
                u = 2.026 * j - 2.039
                height = 1.14 + 0.471 * (u + 2)
                box((x, u, height * 0.5), (0.369, 0.41, height), wood)
                if t > 0:
                    box((0, u, height - 0.122), (3.921, 0.426, 0.29), wood)
                if j > 0:
                    beam((x, u, 0.387), (x, u - 1.987, height - 1.023), 0.178, bark)
                box((x, u, 0.127), (0.839, 0.84, 0.25), stone)
            beam((x, -2.578, 1.038), (x, 6.369, 5.247), (0.321, 0.686), honey)
            for j in range(3):
                a = j * 1.111
                pill(
                    (x * cos(a), -2.733 + 0.719 * sin(a), 0.924),
                    (0.659, 0.338, 0.312),
                    ice,
                    seed=j,
                )
        box((0, 1.831, 2.984), (3.006, 9.702, 0.286), aqua, 0.07, (0.44, 0, 0))
        with part("ChuteLog", (0, 2.174, 3.661)):
            timber_log((0, 0.49, 2.891), 3.689, 0.519, wood, (-1.13, 0, 0), markings=0)
        socket("Splash", (0, -2.624, 0.921))
        if detail("Front spillway lip, fish screens and water highlights"):
            for t in sides:
                box((2.581 * t, -3.841, 0.814), (0.246, 4.922, 0.244), oak)
            for x in row(7, 0.582):
                box((x, -6.291, 0.783), (0.265, 0.19, 0.391), steel)
            for j in range(4):
                arc((0, -2.912, 0.886), 0.92 + 0.454 * j, 0.033, white, 4.173, 5.576, Z)
        front(-6.982)
    elif i == 1:
        for j, x in enumerate(row(6, 2.676)):
            box((x, -0.024, 2.243), (1.012, 3.428, 4.552), stone, 0.143, (0.076, 0, 0))
            block_foot(x, -1.734, -0.021, 4.842, 1.023)
            warning_lamp((x, -1.702, 4.833), orange, 0.179)
        for j, x in enumerate(row(5, 2.676)):
            key = "Floodgate" + str(j)
            with part(key, (x, -0.565, 3.716)):
                box((x, -0.536, 2.254), (1.932, 0.515, 4.008), teal)
                for v in row(5, 0.742):
                    box((x, -0.762, 2.299 + v), (1.791, 0.149, 0.148), gun)
                cyl((x, -0.537, 5.019), 0.091, 2.592, steel)
            motion(key, "y", [0, 2.021], "slide")
            if j in [1, 3]:
                box(
                    (x, -1.401, 0.923), (1.972, 2.811, 1.247), sky, 0.273, (0.489, 0, 0)
                )
                for u in row(3, 0.581):
                    pill(
                        (x + u, -2.616, 0.571),
                        (0.481, 0.571, 0.302),
                        winter,
                        seed=j + u,
                    )
        box((0, -0.184, 4.653), (15.203, 1.813, 0.391), wood)
        safety_rail((0, -1.06, 4.803), 14.993, 0.972, gun, 12)
        front(-2.782)
    elif i == 2:
        for t in sides:
            with at((t * 2.316, 0.394, 0)):
                trunk(12.732, 0.631, bark, lean=t * 0.039)
                crown(
                    (t * 0.413, 0, 12.431),
                    (3.117, 3.149, 3.117),
                    fern if t > 0 else leaf,
                    8,
                    t + 1,
                )
            for y in row(2, 3.771):
                beam((t * 2.27, 0.336, 3.349), (t * 2.967, y, 5.445), 0.268, bark)
        planks((0, 0, 5.531), (7.672, 6.221, 0.269), wood, 15)
        box((0, 0, 5.362), (7.504, 5.972, 0.218), bark)
        with at((0, 0.492, 5.664)):
            endwall(4.286, 3.196, 0, 2.812, honey, 0.263, bark)
            gable((0, 0, 2.828), 4.518, 3.311, 1.841, pine, oak, 0.441)
            door((-0.936, -1.62, 0.011), 1.134, 2.331, green, cream)
            light_window((0.88, -1.62, 1.526), 1.369, 1.203, ivory, pane, green)
            side_windows(4.311, 3.198, 1.522, 2, 1.231, cream)
        for x in (-2.378, 2.378):
            rail((x, -3.001, 5.649), 2.44, 0.985, oak)
        for t in sides:
            with at((t * 3.757, 0, 5.643), (0, 0, P / 2)):
                rail(O, 5.973, 1.013, wood)
        ladder_rail((0, -4.158, 0.018), (0, -3.101, 5.713), 1.024, wood, 15, 0.082)
        flag((3.561, -2.791, 5.648), 3.213, orange, 0.664)
        socket("Platform", (0, -2.239, 5.667))
        front(-4.68)
    elif i == 3:
        for t in sides:
            x = 3.616 * t
            taper_curve(
                [
                    (x, 0, 0.124),
                    (x, -0.211, 1.758),
                    (x * 0.887, 0.181, 3.883),
                    (x * 0.712, 0.28, 5.561),
                    (x * 0.413, 0.193, 7.492),
                    (x * 0.197, 0.08, 9.258),
                ],
                [1.611, 1.328, 1.023, 1.246, 1.992, 2.157],
                bark,
                n=17,
            )
            for j in range(5):
                a = (j - 2) * 0.72
                taper_curve(
                    [
                        (x, 0, 2.427),
                        (x + t * 1.415 * cos(a), 1.229 * sin(a), 0.721),
                        (x + t * 2.794 * cos(a), 2.941 * sin(a), 0.087),
                    ],
                    [0.531, 0.5, 0.103],
                    wood,
                    n=9,
                )
            for j in range(3):
                p = (t * (2.616 + 1.443 * j), 0.511 + j * 0.461, 9.634 + 0.761 * j)
                limb((0, 0, 7.63), p, 0.887, 0.313, bark, (-0.336 * t, 0.14, -1.146))
                crown(p, (2.327, 1.982, 2.327), [leaf, fern, meadow][j], 6, j + 1)
            for j in range(4):
                x1 = t * (2.234 + 0.891 * j)
                ell((x1, -1.224, 0.237), (0.913, 0.494, 0.493), moss, n=10)
            for j in range(3):
                x1 = x + 0.468 * sin(j * 3.193)
                ell((x1, -1.108, 1.716 + j * 0.641), (0.691, 0.486, 0.211), clay)
        crown((0.266, 0.171, 12.433), (4.853, 3.752, 3.491), leaf, 8, 1)
        front(-3.386)
    elif i == 4:
        for t in sides:
            x = 3.37 * t
            timber_log((x, 0, 0), 5.238, 0.562, bark)
            block_foot(x, 0, -0.071, 1.217, 1.264)
            for y in (0.4, 1.96):
                beam((x, 0, 2.716), (x + 1.021 * t, y, 0.218), 0.271, wood)
            timer_lamp((x, -0.556, 3.431))
            for j in range(3):
                with at((x + t * (1.284 + j * 0.611), 0.541 + j * 0.537, 0)):
                    evergreen(
                        [3.041, 5.716, 3.518][j], 1.331, 3, fern if j % 2 else spruce
                    )
        timber_log((-4.513, 0, 5.093), 8.969, 0.396, wood, (0, P / 2, 0))
        gable((0, 0, 5.43), 8.817, 2.076, 1.436, pine, honey, 0.438)
        # Carved sleepy bear sign in the shape of the oversized delivery.
        for t in sides:
            ell((1.269 * t, -1.283, 6.761), (0.532, 0.285, 0.561), nut)
            ell((1.271 * t, -1.546, 6.68), (0.389, 0.178, 0.418), sand)
        plush((0, -1.381, 5.916), (1.628, 0.564, 1.393), wood)
        ell((0, -1.929, 5.431), (0.782, 0.263, 0.496), sand)
        ell((0, -2.19, 5.673), (0.304, 0.119, 0.179), choc)
        for t in sides:
            arc((t * 0.723, -1.886, 6.026), 0.248, 0.052, choc, 0, P, F)
        for t in sides:
            for v in row(3, 0.297):
                ell(
                    (t * 2.668 + v, -1.097, 6.073 + 0.117 * cos(v * 10)),
                    (0.111, 0.076, 0.162),
                    bark,
                )
            ell((t * 2.668, -1.096, 5.729), (0.326, 0.114, 0.209), bark)
        front(-2.975)
    elif i == 5:
        for j, x in enumerate(row(3, 3.152)):
            box((x, 0, 0.413), (2.981, 8.643, 0.872), stone)
            box((x, 0, 0.859), (2.294, 7.964, 0.186), aqua, 0.069)
            for t in sides:
                box((x + t * 1.342, 0, 0.928), (0.3, 8.682, 0.21), gray)
            for k in range(5):
                with at(
                    (x + 0.52 * cos(4.5 * k), k * 1.391 - 2.843, 0.951),
                    (0.153, 0, k * 2.39),
                ):
                    ell(O, (0.127, 0.414, 0.113), marine if (k + j) % 2 else teal)
                    ell((0, 0.337, 0.03), (0.144, 0.119, 0.053), coral)
        box((0, 4.392, 1.329), (9.561, 1.686, 2.721), wood)
        gable((0, 4.391, 2.699), 9.811, 1.764, 1.541, teal, cream, 0.31)
        for x in row(3, 3.152):
            disk((x, 3.273, 1.817), 0.328, 0.711, gun)
            box((x, 3.005, 1.353), (0.467, 0.417, 0.933), sky, 0.141, (0.34, 0, 0), k=2)
        for t in sides:
            box((4.772 * t, 0, 0.783), (0.473, 9.029, 0.557), oak)
        safety_rail((0, -4.223, 1.01), 9.074, 0.983, teal, 8)
        front(-5.179)
    elif i == 6:
        for j in range(4):
            rad = 4.927 + j * 0.946
            with at(rot=(0, 0, 0.047 * (j % 2))):
                for k in range(11):
                    a = (k - 5) * 0.246
                    with at((rad * sin(a), -rad * cos(a), 0.024), (0, 0, a)):
                        box(
                            (0, 0, 0.26 + j * 0.156),
                            (0.238 * rad, 0.787, 0.524 + 0.306 * j),
                            wood,
                        )
                        box(
                            (0, 0, 0.529 + j * 0.309),
                            (0.244 * rad, 0.819, 0.116),
                            honey,
                        )
        cyl((0, 0.878, 0.212), 3.464, 0.496, stone, n=20)
        cyl((0, 0.878, 0.502), 3.303, 0.156, oak, n=20)
        for t in sides:
            x = 2.791 * t
            timber_log((x, 1.961, 0.231), 4.014, 0.211, wood)
            for j in range(3):
                x1 = x + 0.461 * t * j
                box((x1, 0.468 - j, 0.691), (0.493, 0.462, 1.393), gun)
                disk((x1, 0.232 - j, 0.812), 0.194, 0.092, iron)
        bunting((-2.791, 1.962, 4.13), (2.791, 1.962, 4.13), 9)
        box((0, 1.948, 1.696), (4.183, 0.341, 2.438), pine)
        star((0, 1.754, 2.078), 0.869, lemon)
        socket("Stage", (0, 0.12, 0.588))
        front(-9.291)
    else:
        endwall(8.268, 4.513, 0.622, 3.842, cream, 0.51, stone)
        with at((0, 0, 4.434), (0, 0, P / 2)):
            gable(O, 4.847, 8.794, 1.978, pine, oak)
        box((0, -0.097, 0.299), (14.276, 7.551, 0.657), stone)
        planks((0, -3.126, 0.655), (14.28, 1.982, 0.169), oak, 6, False)
        for t in sides:
            light_window((t * 2.679, -2.276, 2.39), 1.729, 1.978, bark, pane, green)
            for j in (-1, 1):
                x = t * (5.678 + 0.446 * j)
                box((x, -3.441, 2.136), (0.163, 0.165, 3.023), wood)
            with at((5.489 * t, -0.643, 0.679), (0, 0, t * P / 2)):
                bench(O, 2.151, wood, pine)
        door((0, -2.291, 0.737), 1.628, 2.522, pine, ivory)
        box((0, -3.112, 3.886), (13.248, 2.294, 0.24), green, 0.047, (0.177, 0, 0))
        clockface((0, -4.221, 3.897), 0.683)
        chimney((-2.462, 0.612, 4.979), 0.896, 2.513)
        step_bank((5.842, -3.985, 0), 2.116, 4)
        socket("Stop", (0, -5.912, 0.012))
        with at((0, 2.266, 0.633), (0, 0, P)):
            door(O, 1.477, 2.429, green, cream)
            for x in row(2, 5.137):
                light_window((x, 0, 1.618), 1.343, 1.547, wood, pane, pine)
            step_bank((0, -1.407, -0.631), 2.291, 4, 0.152)
        front(5.061)


@group(
    "clementine",
    "cape_swallow_light limone_campanile sardine_fountain whale_aquarium drydock_crane lighthouse_regatta salt_fort gelato_coil",
)
def clementine(i, name):
    note(region="Port Clementine")
    if i == 0:
        for j in range(5):
            a = 3.213 - j * 0.211
            cyl(
                (0, 0, 0.488 + 2.649 * (0.5 + j)),
                a,
                2.656,
                ivory if j % 2 == 0 else red,
                Z,
                0.041,
                24,
                a - 0.211,
            )
        cyl((0, 0, 0.342), 3.581, 0.681, stone, n=24)
        cyl((0, 0, 13.913), 2.998, 0.464, marine, n=24)
        roundwalk((0, 0, 14.093), 2.809, 1.163, gun, 16)
        cyl((0, 0, 14.493), 1.849, 0.864, red, n=16)
        cyl((0, 0, 16.124), 1.692, 2.464, glass, n=12)
        for x, y in circle(12):
            cyl((1.698 * x, 1.698 * y, 16.061), 0.072, 2.577, iron)
        with part("Lamp", (0, 0, 16.076)):
            cyl((0, 0, 15.879), 0.486, 1.927, brass)
            disk((0, -0.401, 16.132), 0.813, 1.328, gun)
            disk((0, -1.021, 16.132), 0.764, 0.271, lamp)
            for v in row(5, 0.187):
                ring((0, -1.177, 16.119), 0.413 + v, 0.037, cream, F)
            socket("Beam", (0, -1.448, 16.132))
        motion("Lamp", "y")
        cyl((0, 0, 17.398), 2.136, 0.306, marine, n=16)
        cyl((0, 0, 18.037), 2.156, 1.117, red, n=16, r2=0.472)
        cyl((0, 0, 18.982), 0.078, 1.357, brass)
        ell((0, 0, 19.398), 0.237, brass)
        for j in range(5):
            with at(rot=(0, 0, 0.931 + j * 1.446)):
                with at((0, -3.075 + j * 0.177, 2.276 + 2.233 * j), (-0.079, 0, 0)):
                    arched_light(O, 1.461, 0.801, cream, marine)
        door((0, -3.136, 0.636), 1.623, 2.533, marine, ivory, "arch")
        step_bank((0, -3.684, 0.02), 2.569, 4, 0.163)
        front(-5.441)
    elif i == 1:
        endwall(4.234, 4.234, 0, 12.587, "e4a269", 1.022, stone)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                box((1.931, -2.116, 6.66), (0.406, 0.347, 11.767), ivory)
                clockface((0, -2.113, 10.462), 1.278, white)
                for u in row(2, 1.176):
                    arched_light((u, -2.119, 5.316), 2.558, 0.893, ivory)
                box((1.756, -1.79, 14.223), (0.492, 0.493, 3.293), sand)
                stone_arc((0, -1.799, 12.431), 1.354, 1.732, 0.328, 0.517, cream)
        for z in (3.989, 8.652, 12.457, 15.796):
            box((0, 0, z), (4.634, 4.647, 0.317), ivory)
        bigbell((0, 0, 13.562), 1.043, copper)
        cyl((0, 0, 15.377), 0.119, 1.261, gun)
        steeple((0, 0, 15.928), 2.364, 4.431, teal, n=8)
        door((0, -2.127, 0.236), 1.729, 2.431, teal, cream, "arch")
        for t in sides:
            with at((t * 3.691, 0.467, 0)):
                c = red if t < 0 else blue
                tower(O, 1.887, 4.186, cream, c)
                timer_lamp((0, -1.818, 2.12))
        front(-3.211)
    elif i == 2:
        cyl((0, 0, 0.349), 3.691, 0.751, "c39474", n=16)
        cyl((0, 0, 0.721), 3.382, 0.276, aqua, n=16)
        ring((0, 0, 0.794), 3.584, 0.177, ivory, n=16)
        lathe(
            O,
            [
                (1.672, 0.673),
                (1.23, 1.213),
                (0.586, 1.472),
                (0.72, 2.646),
                (1.714, 3.273),
                (1.817, 3.559),
            ],
            sand,
            16,
        )
        ring((0, 0, 3.479), 1.78, 0.148, ivory, n=16)
        cyl((0, 0, 3.592), 1.622, 0.132, sky)
        for j in range(3):
            a = j * T / 3
            with at((0, 0, 3.621), (0, 0, a)):
                ell((0, -0.578, 0.981), (0.451, 0.499, 1.132), teal, (0.432, 0, 0))
                for t in sides:
                    ell(
                        (t * 0.392, -0.562, 0.922),
                        (0.127, 0.292, 0.524),
                        brass,
                        (0.429, 0, t * 0.192),
                    )
                    ell((t * 0.308, -1.263, 1.621), 0.111, ivory)
                    ell((t * 0.329, -1.35, 1.627), 0.066, iron)
                ell((0, -1.241, 1.918), (0.218, 0.178, 0.179), brass)
                curl(
                    [(0, -1.294, 1.921), (0, -2.67, 3.066), (0, -2.617, -2.586)],
                    0.053,
                    sky,
                    k=13,
                )
                if detail("Bronze scales, foaming water and flower plaques"):
                    for x in (-0.344, 0, 0.319):
                        ell((x, -2.656, -2.715), (0.323, 0.272, 0.174), ice)
                    flower((0, -3.681, -3.172), 0.284, rose, gold, 6, (P / 2, 0, 0))
        front(-4.236)
    elif i == 3:
        labpod((0, 0, 0), 12.094, 8.371, 5.531, teal, marine)
        box((0, -4.164, 1.576), (4.141, 0.611, 3.187), cream, 0.107)
        for x in row(2, 1.589):
            light_window((x, -4.494, 1.562), 1.406, 2.849, white, bay)
        awning((0, -4.458, 3.292), 5.821, 1.223, blue, 11)
        # A humpback on the roof marks the destination from across the harbor.
        with at((0.851, -0.54, 6.921), (0, 0.201, -0.341), (-1, 1, 1)):
            plush((0, 0, 0), (3.381, 1.664, 1.956), marine, q=0.798, n=24)
            plush((-0.246, -0.31, -0.917), (2.777, 1.482, 1.043), ice, q=0.853)
            taper_curve(
                [
                    (1.779, 0, 0.019),
                    (3.692, 0.237, -0.467),
                    (4.668, 0.334, 0.388),
                    (5.182, 0.39, 1.823),
                ],
                [1.224, 0.919, 0.57, 0.321],
                marine,
                n=17,
            )
            for t in sides:
                ell(
                    (5.117, 0.47 + 1.021 * t, 1.766),
                    (0.731, 1.337, 0.28),
                    marine,
                    (t * 0.334, 0.161, 0),
                )
                ell((-1.943, t * 1.443, 0.379), 0.221, ink)
                ell((-2.017, t * 1.584, 0.44), 0.065, white)
                ell(
                    (0.205, t * 1.654, -0.366),
                    (1.447, 0.773, 0.322),
                    blue,
                    (0, 0.437, t * 0.564),
                )
                taper_curve(
                    [
                        (-1.427, 0, 1.715),
                        (-1.443, 0, 2.771),
                        (-1.339 + t * 0.427, t * 0.641, 3.697),
                        (-1.357 + t * 0.956, t * 1.072, 3.269),
                    ],
                    [0.167, 0.182, 0.221, 0.072],
                    aqua,
                )
        for s in sides:
            for j in range(3):
                x = s * (3.29 + j * 0.904)
                ring((x, -4.227, 3.216 + 0.427 * j), 0.301, 0.057, ice, F)
        front(-6.024)
    elif i == 4:
        for t in sides:
            x = 3.281 * t
            box((x, 0, 0.236), (1.148, 8.607, 0.492), stone)
            for s in sides:
                y = s * 3.201
                box((x, y, 0.987), (1.417, 1.929, 1.064), gun)
                beam((x, y, 1.381), (x, s * 0.919, 10.43), 0.721, orange)
                for u in row(2, 1.114):
                    bearing((x, y + u, 0.672), 0.442, 1.596, iron)
                beam((x, y * 0.734, 4.63), (x, -s * 0.96, 9.763), 0.278, mustard)
            box((x, 0, 10.621), (1.534, 4.268, 0.688), orange)
            warning_lamp((x, -1.722, 10.967), orange, 0.243)
        for t in sides:
            trellis(
                (-4.361, t * 1.112, 10.936),
                (7.268, t * 1.112, 10.936),
                1.257,
                mustard,
                10,
                True,
            )
        doghouse((-3.25, -1.906, 8.669), 2.262, 2.296, 1.911, orange, cream)
        with part("Traveler", (0.617, 0, 10.221)):
            box((0.617, 0, 10.406), (2.068, 3.342, 0.617), gun)
            for t in sides:
                stick(
                    (0.617 + t * 0.681, 0, 10.202),
                    (0.617 + t * 0.119, 0, 5.271),
                    0.071,
                    iron,
                )
            box((0.617, 0, 5.058), (0.829, 0.811, 0.648), orange)
            arc((0.727, 0, 4.423), 0.372, 0.121, gun, P * 0.731, T + 0.343)
            socket("Hook", (0.677, 0, 4.139))
        motion("Traveler", "x", [-2.357, 5.392], "slide")
        front(-5.737)
    elif i == 5:
        for t in sides:
            x = 5.442 * t
            with at((x, 0, 0)):
                cyl((0, 0, 0.051), 1.316, 0.892, red, n=16)
                cyl((0, 0, 0.48), 1.137, 0.231, white)
                cyl((0, 0, 4.118), 0.121, 7.892, wood)
                cyl((0, 0, 5.959), 0.194, 0.517, steel)
                waving_pennant((0, 0, 8.019), 2.12, red if t < 0 else gold)
                for s in sides:
                    stick((0, 0, 4.751), (0.792 * s, 0.411, 0.574), 0.039, ivory)
                lifering((0, -0.119, 2.219), 0.731)
        bunting((-5.432, 0, 6.674), (5.44, 0, 6.674), 16)
        box((0, -0.084, 5.689), (3.064, 0.173, 1.24), marine)
        for j in range(2):
            for x in row(6, 0.468):
                box(
                    (x, -0.183, 5.423 + j * 0.509),
                    (0.472, 0.041, 0.501),
                    ivory if (j + round(x / 0.468 + 2.5)) % 2 else ink,
                )
        front(-2.673)
        note(waterline=0)
    elif i == 6:
        stone_arc((0, 0, 0), 2.993, 2.882, 1.067, 4.12, "ce9f73")
        box((0, 0, 7.312), (11.114, 4.184, 1.424), honey)
        for u in row(9, 1.181):
            box((u, 0, 8.306), (0.661, 4.046, 0.869), sand)
        for t in sides:
            x = t * 5.133
            with at((x, 0, 0)):
                cyl((0, 0, 4.443), 2.628, 8.791, sand, r2=2.122, n=12)
                for z, r in [(1.011, 2.692), (7.559, 2.314), (8.673, 2.549)]:
                    cyl((0, 0, z), r, 0.511, stone, n=12)
                for x1, y1 in circle(10):
                    with at((x1 * 2.131, y1 * 2.131, 9.271), (0, 0, atan2(y1, x1))):
                        box(O, (0.617, 0.781, 0.9), sand)
                arched_light((0, -2.294, 4.658), 2.016, 0.656, stone, pane)
                flag((0, 0, 8.721), 4.218, red, 0.608)
        for u in row(3, 2.107):
            disk((u, -2.119, 7.359), 0.373, 0.337, iron)
        box((0, 0, 6.851), (5.884, 3.794, 0.533), sand)
        front(-3.761)
    else:
        cyl((0, 0, 1.971), 3.176, 3.846, blush, n=16)
        cyl((0, 0, 3.797), 3.802, 0.44, rose, n=16)
        for j in range(12):
            with at(rot=(0, 0, T * j / 12)):
                box((0, -3.114, 2.041), (0.662, 0.133, 3.24), ivory)
        cyl((0, 0, 5.717), 0.922, 3.677, honey, r2=2.537, n=20)
        for j in range(6):
            ring((0, 0, 4.547 + j * 0.491), 1.194 + 0.223 * j, 0.087, oak)
        ring((0, 0, 7.424), 2.469, 0.197, oak)
        for j in range(4):
            r = 1.963 - 0.539 * j
            if j == 3:
                ell((0, 0, 9.941), (0.991, 0.991, 0.671), blush, n=20)
            else:
                ring(
                    (0, 0, 7.854 + 0.706 * j),
                    r,
                    0.832 - 0.106 * j,
                    [ivory, blush, pink][j],
                    n=24,
                    k=12,
                )
        ell((0, 0, 10.496), 0.684, red)
        stick((0.09, 0, 10.946), (0.429, 0.146, 11.739), 0.077, wood)
        leafbud((0.42, 0.13, 11.685), 1.168, green, (0.02, 0, -1.476))
        shutters((0, -3.183, 0.014), 2.663, 0.19, 2.641, 6, teal)
        awning((0, -3.397, 3.039), 3.943, 1.261, rose)
        front(-5.091)


@group(
    "frostpeak",
    "ice_citadel summit_cable_station flying_fox_jump copper_sled_monument yeti_pass angler_village medevac_platform northern_igloo",
)
def frost(i, name):
    note(region="Frostpeak")
    if i == 0:
        endwall(10.831, 6.761, 0, 5.651, "b9ddea", 0.716, "83afca")
        scallop_snow((0, 0, 5.693), 11.009, 6.889, 0.343, True)
        ice_spire((0, 1.684, 5.246), 2.101, 11.829, "72cfe3")
        for t in sides:
            ice_spire((t * 4.916, -2.457, 0), 1.696, 9.833)
            ice_spire((t * 3.681, 2.953, 0), 1.264, 13.412)
            for j in range(3):
                crystal(
                    (t * (2.192 + j * 0.518), -3.447, 0.084),
                    0.488,
                    2.417 - j * 0.478,
                    ice,
                    (0, t * 0.151 * j, 0),
                )
            flag((t * 3.681, 2.953, 13.342), 2.044, marine, 0.628)
        arched_light((0, -3.389, 0.481), 4.051, 3.106, winter, marine, False)
        stone_arc((0, -3.536, 0.491), 1.558, 2.466, 0.341, 0.379, winter)
        for j in range(6):
            with at((0, -3.694, 4.932), (0, T * j / 6, 0)):
                box((0, 0, 0.429), (0.112, 0.113, 0.893), white)
                for t in sides:
                    stick((0, -0.019, 0.471), (0.269 * t, -0.021, 0.719), 0.041, white)
        step_bank((0, -3.411, 0), 3.887, 3, 0.166, 0.493, ice)
        front(-5.632)
    elif i == 1:
        for t in sides:
            x = t * 3.148
            for y in row(2, 6.125):
                block_foot(x, y, 0, 4.983, 0.981, stone)
            box((x, 0, 4.616), (0.846, 9.231, 0.618), gun)
            box((x, 0, 1.577), (1.716, 9.177, 0.529), wood)
            with at((x, 0, 1.809), (0, 0, P / 2)):
                safety_rail(O, 8.927, 0.811, red)
            socket("Cable" + str(int(t > 0)), (2.361 * t, -4.485, 4.137))
        with part("Bullwheel", (0, -0.381, 4.104)):
            ring((0, -0.381, 4.106), 2.362, 0.176, red, n=24)
            cyl((0, -0.381, 4.481), 0.441, 1.086, iron)
            for x, y in circle(8):
                stick(
                    (0, -0.381, 4.122), (x * 2.31, y * 2.31 - 0.381, 4.122), 0.082, red
                )
        motion("Bullwheel", "y")
        endwall(7.582, 9.462, 4.832, 1.167, red, 0.194, gun)
        gable((0, 0, 6), 7.914, 9.687, 2.471, winter, wood, 0.381)
        for t in sides:
            x = 4.182 * t
            for j in range(7):
                cyl(
                    (x, j * 1.37 - 4.1, 5.391),
                    0.019,
                    0.721 + 0.511 * sin(4 * j),
                    ice,
                    r2=0.131,
                    n=6,
                )
        clockface((0, -4.89, 6.763), 0.736)
        step_bank((3.201, -4.391, 0), 1.739, 9, 0.201)
        front(-8.377, 3.088)
    elif i == 2:
        # Sculpted ski ramp uses a smooth profile and explicit lip.
        def profile(a):
            return 10.701 - 10.911 * a + 3.682 * a * a + 1.569 * a**5

        points = [(-8 + 16 * j / 24, profile(j / 24)) for j in range(25)]
        for t in sides:
            x = 1.317 * t
            tube([(x, y, z) for y, z in points], 0.153, red)
            for j in range(4):
                a = 0.041 + 0.279 * j
                box(
                    (x, 16 * a - 8, profile(a) * 0.492),
                    (0.284, 0.487, profile(a) * 0.98),
                    gun,
                )
                if j > 0:
                    beam(
                        (x, 16 * a - 8, 0.138),
                        (x, 16 * a - 12.423, profile(a - 0.276) - 0.217),
                        0.219,
                        gun,
                    )
        with at(rot=(0, 0, P / 2)):
            poly(points + [(y, z - 0.261) for y, z in points[::-1]], 0, 2.62, winter, F)
        for x in row(2, 0.591):
            tube([(x, y, z + 0.038) for y, z in points], 0.047, sky)
        with at((0, -8.86, 10.748)):
            box((0, 0, -0.242), (4.232, 2.45, 0.473), wood)
            doghouse((0, -0.348, -0.018), 3.361, 1.651, 2.337, red, winter)
            flag((0, -0.347, 2.338), 2.751, orange, 0.681)
        ladder_rail((1.511, -9.184, 0.046), (1.511, -8.964, 10.735), 0.719, steel, 29)
        if detail("Snow gate flags, support feet, launch marker and twin rails"):
            for t in sides:
                flag((1.311 * t, 7.979, profile(1)), 1.646, red, 0.531)
                for j in range(4):
                    box(
                        (1.32 * t, 16 * (0.041 + 0.279 * j) - 8, 0.122),
                        (0.692, 0.96, 0.233),
                        stone,
                    )
        socket("Lip", (0, -7.98, 10.701))
        socket("Jump", (0, 7.989, profile(1)))
        front(-10.626)
    elif i == 3:
        cyl((0, 0, 0.296), 3.716, 0.587, stone, n=12)
        cyl((0, 0, 0.787), 2.927, 0.621, basalt, n=12)
        box((0, -2.817, 0.753), (1.762, 0.176, 0.419), brass)
        for t in sides:
            stone_piece(
                (0.897 * t, 0, 1.356), (0.846, 1.628, 0.768), gray, s=t, hard=True
            )
        with at((0, 0, 2.804), (0.413, 0, -0.354)):
            for t in sides:
                x = t * 1.184
                tube(
                    [
                        (x, 2.864, -0.47),
                        (x, -1.361, -0.47),
                        (x, -2.717, -0.289),
                        (x, -3.281, 0.069),
                        (x, -3.419, 0.682),
                        (x, -3.166, 1.242),
                        (x, -2.487, 1.384),
                    ],
                    0.144,
                    copper,
                )
                for u in (-1.187, 0.001, 1.799):
                    stick((x, u, -0.426), (x, u, 0.519), 0.111, brass)
                stick((x, -2.914, 1.316), (x, 2.562, 1.316), 0.114, copper)
                for u in row(3, 1.425):
                    cyl((x, u, 0.957), 0.058, 0.81, copper)
            planks((0, 0.379, 0.552), (2.425, 4.863, 0.181), honey, 7)
            for v in row(3, 1.436):
                box((0, v, 0.481), (2.606, 0.247, 0.233), copper)
            box((0, -2.652, 0.573), (2.627, 0.316, 0.292), brass)
            if detail(
                "Commemorative stars, rolled copper runners and numbered trophy plate"
            ):
                for t in sides:
                    for v in row(3, 1.371):
                        star((1.209 * t, v, 0.926), 0.269, gilt, 0.106, axis=X)
        front(-4.413)
    elif i == 4:
        for t in sides:
            stone_piece(
                (3.968 * t, 0, 2.316),
                (1.748, 3.384, 2.937),
                "a9c0d2",
                s=t + 2,
                hard=True,
            )
            pill((3.844 * t, 0, 3.721), (1.831, 3.219, 1.631), winter, seed=t)
            for j in range(3):
                ell(
                    (t * (3.068 + 0.806 * j), -2.342, 1.202),
                    (0.69, 0.962, 0.928),
                    white,
                )
        plush((0, 0.069, 6.114), (5.241, 3.443, 2.933), winter, bottom=0.087)
        for t in sides:
            plush((t * 1.744, -2.984, 6.714), (1.072, 0.484, 0.847), ice)
            peeper((t * 1.604, -3.397, 6.812), 0.349)
            taper_curve(
                [
                    (t * 3.884, -0.617, 7.517),
                    (t * 4.749, -0.597, 8.323),
                    (t * 4.487, -0.661, 9.487),
                ],
                [0.743, 0.446, 0.027],
                sand,
            )
            ell((t * 0.949, -2.711, 4.158), (0.318, 0.42, 0.916), ivory)
        plush((0, -3.073, 5.793), (0.984, 0.683, 0.617), navy)
        for j in range(7):
            x = (j - 3) * 0.694
            crystal(
                (x, -2.223, 4.729 + 0.106 * cos(j)),
                0.298,
                0.626 + (j % 3) * 0.297,
                ice,
                (P, 0, 0),
            )
        stone_arc((0, 0, 0.01), 2.431, 1.968, 0.577, 5.193, "bfd5e1")
        front(-3.991)
    elif i == 5:
        for j, (x, y, a) in enumerate(
            [(-3.973, 0.448, -0.355), (-0.388, 2.921, 0), (3.551, 0.479, 0.293)]
        ):
            with at((x, y, 0), (0, 0, a)):
                paint = [red, teal, mustard][j]
                endwall(2.561, 2.546, 0.165, 2.611, paint, 0.116, wood)
                gable((0, 0, 2.748), 2.713, 2.719, 1.111, winter, paint, 0.326)
                door((-0.386, -1.281, 0.177), 0.919, 1.972, cream, wood)
                light_window((0.72, -1.302, 1.533), 0.557, 0.699, ivory)
                chimney((0.408, 0.753, 3.324), 0.359, 1.058, iron)
                for t in sides:
                    disk((t * 0.896, 0, 0.176), 0.183, 3.268, wood)
                cyl((0, -2.387, 0.032), 0.691, 0.086, ice, n=16)
                cyl((0, -2.387, 0.078), 0.462, 0.057, marine, n=16)
                stick((0.516, -1.811, 0.081), (0.049, -2.27, 0.946), 0.044, bark)
                stick((0.049, -2.27, 0.946), (0, -2.323, 0.099), 0.011, steel)
        front(-3.745)
    elif i == 6:
        cyl((0, 0, 0.236), 6.246, 0.496, stone, n=12)
        cyl((0, 0, 0.497), 6.09, 0.144, slate, n=12)
        ring((0, 0, 0.567), 4.657, 0.136, white, n=32)
        for t in sides:
            box((t * 1.452, 0, 0.584), (0.572, 5.573, 0.061), white)
            box((0, 3.773 * t, 0.584), (1.061, 0.217, 0.049), gold)
        box((0, 0, 0.585), (2.961, 0.621, 0.062), white)
        for x, y in circle(12):
            warning_lamp((5.63 * x, 5.63 * y, 0.571), orange, 0.113)
        with at((5.144, 3.338, 0.022)):
            cyl((0, 0, 2.611), 0.087, 5.199, gun)
            for j in range(5):
                cyl(
                    (0.466 * j, 0, 5.117 - 0.078 * j),
                    0.328 - 0.036 * j,
                    0.502,
                    red if j % 2 else white,
                    (1, 0, -0.171),
                    r2=0.291 - 0.036 * j,
                )
        socket("Touchdown", (0, 0, 0.711))
        front(-6.916)
    else:
        ell((0, 0, 0.042), (4.824, 4.824, 4.922), winter, n=24)
        for j in range(7):
            count = 19 - j * 2
            r = 4.814 * cos(0.056 + 0.201 * j)
            z = 4.832 * sin(0.056 + 0.201 * j)
            for k in range(count):
                a = (k + 0.451 * (j % 2)) * T / count
                if j < 3 and min(a, T - a) < 0.343:
                    continue
                box(
                    (r * sin(a), -r * cos(a), z + 0.147),
                    (T * r * 0.991 / count, 1.134, 1.161),
                    white if (j + k) % 3 else winter,
                    0.156,
                    (-0.201 * j, 0, a),
                    k=2,
                )
        ell((0, 0, 4.953), (1.784, 1.784, 0.701), winter, q=0.713)
        stone_arc((0, -4.511, 0.021), 1.113, 1.48, 0.524, 3.297, ice)
        door((0, -4.887, 0.153), 1.756, 1.943, blue, ivory, "arch")
        for t in sides:
            timer_lamp((t * 1.393, -6.199, 1.607), marine)
            for j in range(3):
                x = t * (3.569 + j * 1.14)
                pill((x, -1, 0.262), (0.981, 0.817, 0.566), white, seed=j)
        flag((0, 0, 5.611), 2.981, red, 0.473)
        front(-7.053)


@group(
    "dustbowl",
    "bootspur_inn red_rock_headframe hoodoo_outlook springhead_ram sundown_drive_in thunderbone_arch prospector_turntable",
)
def canyon(i, name):
    note(region="Dustbowl Canyon")
    if i == 0:
        # Bent boot, heel and welt follow the same curved last.
        with at(rot=(0, 0, -0.678)):
            box((0, 1.892, 0.527), (4.873, 3.581, 1.041), choc, 0.362, k=3)
            coachwork(
                [
                    (-5.671, 1.762, 0.351, 0.991),
                    (-5.314, 3.136, 0.133, 0.929),
                    (-4.131, 4.344, 0.047, 0.677),
                    (-2.726, 5.124, 0.014, 0.712),
                    (0.211, 5.314, 0.761, 1.375),
                    (3.216, 5.191, 0.764, 1.388),
                    (3.716, 4.551, 0.817, 1.332),
                ],
                umber,
                0.221,
            )
            coachwork(
                [
                    (-5.519, 1.714, 0.719, 1.631),
                    (-5.039, 3.363, 0.557, 2.139),
                    (-3.784, 4.437, 0.533, 2.757),
                    (-2.118, 4.878, 0.53, 3.051),
                    (-0.551, 4.864, 0.919, 4.497),
                    (0.592, 4.747, 0.925, 4.974),
                    (2.116, 4.658, 1.064, 4.431),
                    (3.373, 4.347, 1.099, 2.741),
                ],
                wood,
                0.593,
            )
            lathe(
                (0, 1.216, 1.211),
                [
                    (2.224, 0.007),
                    (2.282, 2.086),
                    (2.152, 3.431),
                    (2.526, 6.691),
                    (2.732, 7.893),
                ],
                wood,
                20,
            )
            for z, r, c in [
                (4.163, 2.349, choc),
                (7.821, 2.606, oak),
                (9.012, 2.881, bark),
            ]:
                cyl((0, 1.217, z), r, 0.43, c, n=20)
            cyl((0, 1.213, 9.216), 2.564, 0.083, choc)
            for t in sides:
                x = t * 2.533
                box((x, 1.039, 8.839), (0.222, 0.621, 1.973), honey, 0.091, k=2)
                star((x * 1.061, 1.047, 7.161), 1.026, gilt, 0.147, axis=X)
                for v in (0, 1.477, 2.528):
                    with at((t * 2.281, v, 5.669), (0, 0, t * P / 2)):
                        light_window(O, 0.766, 1.01, cream, pane)
            door((0, -5.226, 0.371), 1.423, 1.671, bark, cream)
            awning((0, -5.083, 2.284), 2.419, 0.901, red, 7)
            socket("Entry", (0, -6.63, 0.013))
            note(ground=0)
    elif i == 1:
        for t in sides:
            x = t * 2.031
            for s in sides:
                beam((x, s * 3.014, 0), (x, s * 0.983, 12.831), 0.741, wood)
                block_foot(x, s * 3.014, -0.133, 1.219, 1.309)
            for j in range(4):
                z = 0.863 + j * 2.83
                u = 2.863 - 0.478 * j
                box((x, 0, z), (0.751, u * 2, 0.333), wood)
                for s in sides:
                    beam((x, s * u, z), (x, -s * (u - 0.447), z + 2.84), 0.209, bark)
        for v in (0.829, 6.946, 12.209):
            box((0, 0, v), (5.419, 4.817, 0.423), wood)
            if v > 1:
                safety_rail((0, -2.289, v + 0.192), 5.37, 0.97, iron, 6)
        planks((0, 0, 12.485), (5.338, 4.294, 0.159), oak, 9)
        with part("Pulley", (0, 0, 13.426)):
            ring((0, 0, 13.426), 1.773, 0.163, iron, F, n=24)
            for x, z in circle(8):
                stick((0, 0, 13.426), (1.771 * x, 0, 13.426 + z * 1.771), 0.081, red)
            bearing((0, 0, 13.426), 0.354, 3.144, gun, Y)
        motion("Pulley", "z")
        for t in sides:
            stick((t * 1.77, 0, 13.41), (t * 1.77, 0, 1.073), 0.059, gun)
        with at((0, 0, 15.912)):
            gable(O, 5.476, 3.313, 0.956, clay, None)
        for t in sides:
            for s in sides:
                box((t * 2.337, s * 1.221, 14.233), (0.281, 0.276, 3.593), wood)
            for s in sides:
                beam(
                    (t * 1.558, 1.141 * s, 12.618), (0, s * 1.138, 13.473), 0.198, bark
                )
        ladder_rail((2.583, 1.617, 0.01), (2.576, 0.979, 12.418), 0.544, gun, 31)
        front(-4.304)
    elif i == 2:
        stratum((0, 0, -3.873), (4.713, 3.274), 8.387, "cf7542", 0.61, 6)
        stratum((2.546, 0.786, 2.614), (2.161, 1.493), 4.753, "b95538", 3.19, 4)
        stratum((-1.773, 0.034, 1.889), (1.792, 1.827), 8.376, "ce6547", 4.996, 6)
        pill(
            (-1.557, 0.073, 10.186),
            (2.157, 1.867, 0.669),
            sand,
            seed=4,
            q=0.654,
            faceted=True,
        )
        planks((0.443, -3.116, 3.092), (6.876, 4.211, 0.236), oak, 11)
        for t in sides:
            x = 0.427 + t * 3.312
            beam((x, -5.019, 3.049), (x, -1.041, -0.641), 0.342, wood)
            with at((x, -3.218, 3.201), (0, 0, P / 2)):
                rail(O, 3.974, 1.101, bark)
        rail((0.412, -5.191, 3.216), 6.724, 1.069, wood)
        flag((-2.786, -4.839, 3.208), 4.614, red, 0.612)
        with at((2.132, -4.53, 3.217)):
            cyl((0, 0, 0.716), 0.091, 1.426, iron)
            for x in row(2, 0.249):
                disk((x, -0.113, 1.441), 0.162, 0.529, steel)
        ladder_rail((3.872, -2.181, -0.121), (3.492, -2.181, 3.177), 0.741, wood, 9)
        front(-5.668)
        socket("Lookout", (0.417, -3.958, 3.213))
    elif i == 3:
        cyl((0, 0, 0.422), 3.511, 0.932, clay, n=10)
        cyl((0, 0, 1.028), 2.868, 0.528, honey, n=10)
        plush((0, 0.221, 3.315), (1.671, 1.891, 2.221), copper, n=18)
        plush((0, -0.319, 5.841), (1.608, 1.561, 1.677), "dc934c")
        plush((0, -1.656, 5.223), (1.117, 0.851, 0.85), sand)
        for t in sides:
            ell((t * 0.503, -2.391, 5.422), (0.159, 0.119, 0.097), bark)
            ell((t * 0.797, -1.643, 6.13), (0.199, 0.134, 0.216), iron)
            tube(
                [
                    (t * 1.243, -0.181, 6.727),
                    (t * 1.703, -0.279, 7.184),
                    (t * 2.237, -0.473, 7.174),
                    (t * 2.661, -0.727, 6.587),
                    (t * 2.522, -0.967, 5.926),
                    (t * 2.177, -1.047, 5.697),
                    (t * 1.876, -1.114, 5.899),
                    (t * 1.919, -1.168, 6.379),
                ],
                [0.421, 0.461, 0.401, 0.342, 0.316, 0.234, 0.173, 0.043],
                copper,
                n=12,
            )
            for j in range(2):
                ell(
                    (t * 0.927, -0.669 + j * 1.539, 1.892),
                    (0.572, 0.477, 0.838),
                    "b16841",
                )
                cyl((t * 0.921, -0.773 + j * 1.637, 1.519), 0.493, 0.516, gun)
        disk((0, -2.331, 4.894), 0.221, 0.139, brass)
        box((0, -2.677, 0.894), (3.246, 2.403, 0.991), stone)
        box((0, -2.734, 1.39), (2.84, 1.93, 0.123), teal)
        curl([(0, -2.316, 4.861), (0, -3.421, 4.671), (0, -3.238, 1.462)], 0.124, sky)
        if detail("Ram pedestal badges, flowing spout and splash rings"):
            for x in row(3, 0.858):
                star((x, -3.917, 0.938), 0.23, brass)
            for u in row(2, 0.243):
                ring((0, -3.221, 1.451), 0.365 + u, 0.039, ice, n=14, k=5)
            for u in row(3, 0.277):
                ell((u, -3.119, 1.593), (0.226, 0.146, 0.172), ice)
        front(-4.982)
    elif i == 4:
        for x in row(5, 3.653):
            box((x, 0, 6.138), (0.372, 0.461, 12.283), gun)
            beam((x, 3.626, 0.031), (x, 0.017, 6.92), 0.287, iron)
            for v in (0, 3.6):
                box((x, v, 0.121), (0.788, 0.886, 0.243), stone)
        box((0, -0.274, 7.833), (16.516, 0.457, 9.396), cherry)
        box((0, -0.522, 7.838), (15.961, 0.124, 8.739), "184268")
        disk((3.614, -0.607, 8.89), 2.278, 0.052, "ffc454", n=24)
        poly(
            [
                (-7.839, 3.446),
                (-7.839, 6.796),
                (-5.842, 6.973),
                (-4.393, 8.313),
                (-2.212, 8.417),
                (-1.042, 6.591),
                (1.8, 6.237),
                (2.581, 7.173),
                (3.606, 7.261),
                (4.844, 5.984),
                (7.819, 6.714),
                (7.819, 3.487),
            ],
            0.649,
            0.054,
            clay,
            F,
        )
        for j, x in enumerate(row(5, 1.897)):
            star((x - 2.402, -0.621, 9.543 + 0.761 * cos(2.79 * j)), 0.214, ivory)
        poly(
            [(-2.57, 3.504), (2.507, 3.504), (0.248, 6.398), (-0.028, 6.398)],
            0.69,
            0.034,
            coal,
            F,
        )
        for z in row(3, 0.896):
            box((0, -0.725, 4.892 + z), (0.109, 0.036, 0.516), cream)
        endwall(5.372, 3.148, 0, 2.693, ivory)
        flat_top((0, 0, 2.724), 5.382, 3.169, red)
        shutters((0, -1.606, 0.097), 3.163, 0.11, 1.938, 7, teal)
        awning((0, -1.717, 2.219), 4.643, 0.955, red)
        for t in sides:
            for j in range(9):
                ell((t * 8.091, -0.513, 3.626 + j * 1.057), 0.137, lamp, n=9)
        front(-3.777)
    elif i == 5:
        for t in sides:
            x = t * 3.176
            stratum((x, 0, 0), (1.043, 2.331), 1.976, clay, t, 3)
        for j in range(7):
            y = (j - 3) * 0.671
            r = 3.033 - 0.11 * abs(j - 3)
            arc((0, y, 2.93), r, 0.172, ivory, 0.013, P - 0.012, F, n=16, k=7)
            for t in sides:
                stick((t * r, y, 2.941), (t * 3.044, y, 1.366), 0.167, ivory, 0.093)
            box((0, y, 2.929 + r), (0.551, 0.603, 0.587), sand, 0.152, k=2)
            stick(
                (0, y, 2.96 + r),
                (0, y + 0.252, 3.821 + r - 0.071 * abs(j - 3)),
                0.187,
                ivory,
                0.071,
            )
        # Broad, hollow brow sockets sit over an open passage.
        ell((0, -2.403, 5.871), (1.743, 0.933, 1.012), ivory)
        for t in sides:
            ell((t * 0.719, -3.262, 5.947), (0.406, 0.164, 0.469), umber)
            stick(
                (t * 1.194, -2.486, 6.178),
                (t * 1.921, -3.454, 7.003),
                0.344,
                sand,
                0.071,
            )
            for j in range(3):
                cyl(
                    (t * (0.249 + 0.328 * j), -3.059, 4.991),
                    0.048,
                    0.62 + 0.136 * cos(j * 4),
                    white,
                    r2=0.143,
                )
        if detail("Fossil site barrier ropes, rib ties and cast dig plates"):
            for t in sides:
                for u in row(2, 4.061):
                    cyl((t * 2.327, u, 0.586), 0.092, 1.156, wood)
                curl(
                    [
                        (2.327 * t, -2.03, 1.056),
                        (2.327 * t, 0, 0.441),
                        (2.327 * t, 2.03, 1.056),
                    ],
                    0.044,
                    honey,
                )
                disk((t * 2.291, -1.673, 1.291), 0.343, 0.184, brass)
                stick(
                    (t * 2.291, -1.688, 0.221), (t * 2.291, -1.688, 1.284), 0.079, wood
                )
        front(-4.052)
    else:
        cyl((0, 0, -0.745), 6.381, 0.411, stone, n=32)
        lathe(
            O,
            [
                (6.201, -0.614),
                (6.343, -0.279),
                (6.341, 0.046),
                (5.881, 0.046),
                (5.883, -0.621),
            ],
            wood,
            36,
            closed=True,
        )
        ring((0, 0, -0.493), 5.257, 0.063, steel, n=32)
        cyl((0, 0, -0.449), 2.004, 0.613, iron)
        with part("Table", O):
            box((0, 0, -0.322), (3.087, 11.379, 0.383), bark)
            r = Route(11.247)
            rails(r)
            r.mounts("Track")
            for t in sides:
                with at((t * 1.366, 0, 0.023), (0, 0, P / 2)):
                    safety_rail(O, 10.377, 1.103, orange, 9)
                cyl((0, 4.657 * t, -0.374), 0.194, 3.198, gun, X)
            doghouse((1.667, 0.011, -0.071), 1.262, 1.799, 2.163, green, red)
        motion("Table", "y")
        front(-7.083)


@group(
    "riverton",
    "tram_exchange_clock grand_central_concourse monorail_stop riverside_grandstand orbit_cinema tilted_museum conservatory_arcade brass_crown_tower",
)
def riverton(i, name):
    note(region="Riverton City")
    if i == 0:
        cyl((0, 0, 0.371), 3.477, 0.739, stone, n=8)
        endwall(3.414, 3.414, 0.62, 8.976, green, 0.646, bark)
        for z, w in [
            (0.827, 3.921),
            (3.481, 3.666),
            (8.942, 4.392),
            (9.273, 4.71),
            (12.969, 4.876),
        ]:
            box((0, 0, z), (w, w, 0.343), cream, 0.047)
        box((0, 0, 11.179), (4.293, 4.266, 3.626), teal)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                clockface((0, -2.166, 11.193), 1.652, white)
                box((0, -1.738, 2.193), (2.839, 0.218, 1.877), pine)
                for u in row(5, 0.277):
                    box((0, -1.87, 2.201 + u), (2.399, 0.091, 0.083), ivory)
                for u in row(3, 0.872):
                    arched_light((u, -1.718, 4.211), 3.928, 0.563, cream, marine, False)
                box((1.621, -1.621, 5.061), (0.401, 0.407, 8.266), honey)
                timer_lamp((1.47, -1.786, 2.883), brass)
        hip((0, 0, 13.176), 4.442, 4.441, 3.537, copper, 0.021)
        ell((0, 0, 16.829), 0.424, gilt)
        flag((0, 0, 17.173), 2.611, green, 0.859)
        front(-4.191)
    elif i == 1:
        endwall(17.886, 8.647, 0, 6.813, clay, 0.652, sand)
        hip((0, 0, 6.793), 18.008, 8.739, 2.863, gun, 0.619)
        for t in sides:
            with at((t * 6.454, -0.061, 0)):
                endwall(4.716, 9.942, 0, 8.899, "be684f", 0.909, sand)
                hip((0, 0, 8.887), 4.952, 10.031, 3.042, teal, 0.073)
                for u in row(3, 1.19):
                    arched_light((u, -5.021, 4.511), 3.529, 0.841, ivory, marine)
                    light_window((u, -5.026, 2.249), 0.781, 1.863, cream, pane)
                for v in (3.824, 8.473):
                    box((0, 0, v), (5.037, 10.143, 0.293), cream)
            with at((8.837 * t, 0, 4.437), (0, 0, t * P / 2)):
                for v in row(4, 2.141):
                    arched_light((v, 0, 0), 3.463, 1.453, cream, pane)
        endwall(7.957, 9.327, 0.618, 9.384, sand, 0.401, stone)
        gable((0, 0, 9.994), 8.239, 9.346, 2.64, teal, cream, 0.337)
        arched_light((0, -4.687, 3.289), 6.013, 6.123, ivory, marine)
        stone_arc((0, -4.804, 3.329), 3.108, 2.971, 0.412, 0.42, ivory)
        for x in row(3, 2.074):
            door((x, -4.697, 0.673), 1.511, 2.526, green, ivory)
        clockface((0, -5.178, 9.906), 1.161)
        awning((0, -4.918, 3.807), 7.641, 2.115, teal, 13, 0.129)
        step_bank((0, -4.689, 0), 7.984, 4, 0.169, 0.539)
        front(-7.832)
    elif i == 2:
        for t in sides:
            y = t * 4.283
            box((0, y, 2.913), (1.712, 1.376, 5.911), stone)
            box((0, y, 0.279), (2.314, 1.881, 0.521), gray)
            for s in sides:
                beam((s * 0.474, y, 3.846), (s * 3.994, y, 6.166), 0.619, stone)
        box((0, 0, 6.223), (9.022, 13.842, 0.529), steel)
        box((0, 0, 6.741), (0.726, 18.733, 0.673), gun)
        for t in sides:
            x = t * 3.316
            box((x, 0, 6.664), (2.557, 13.703, 0.329), cream)
            box((t * 2.212, 0, 6.827), (0.214, 13.653, 0.041), mustard)
            with at((4.418 * t, 0, 6.817), (0, 0, P / 2)):
                safety_rail(O, 13.361, 1.133, steel, 13)
            for u in row(4, 4.193):
                beam((t * 3.881, u, 6.837), (t * 3.218, u, 10.671), 0.231, teal)
            for u in row(3, 3.941):
                bench((t * 3.457, u, 6.809), 1.973, aqua, steel)
        box((0, 0, 10.612), (8.817, 14.131, 0.587), teal, 0.249, k=2)
        box((0, 0, 10.927), (7.897, 13.924, 0.434), ivory, 0.193, k=2)
        box((0, -7.104, 10.344), (3.411, 0.397, 0.816), marine)
        for x in row(3, 0.893):
            arrow((x, -7.327, 10.341), 0.83, white)
        with at((3.126, 3.772, 0.07)):
            box((0, 0, 3.321), (2.219, 2.293, 6.669), pane)
            for z in row(5, 1.346):
                box((0, 0, 3.412 + z), (2.299, 2.39, 0.166), teal)
            door((0, -1.166, 0), 1.632, 2.533, steel, cream)
        socket("Platform", (-2.744, 0, 6.832))
        front(-7.889)
    elif i == 3:
        for j in range(6):
            y = -3.869 + 1.384 * j
            z = 0.53 + 0.719 * j
            box((0, y, z * 0.5), (16.492, 1.409, z), stone)
            for k, x in enumerate(row(14, 1.106)):
                if k in (4, 9):
                    continue
                c = red if j in (0, 5) or k % 5 in (0, 3) else ivory
                box((x, y, z + 0.289), (0.821, 0.779, 0.189), c, 0.086, k=2)
                box(
                    (x, y + 0.281, z + 0.618),
                    (0.821, 0.187, 0.686),
                    c,
                    0.083,
                    (-0.121, 0, 0),
                    k=2,
                )
                box((x, y, z + 0.131), (0.391, 0.391, 0.272), gun)
        for t in sides:
            x = 8.414 * t
            for y in (-2.178, 3.478):
                box((x, y, 4.467), (0.427, 0.417, 8.971), navy)
            girder((x, -4.176, 8.984), (x, 4.182, 8.29), 0.529, gun)
            flag((x, 3.161, 8.528), 2.746, red, 0.81)
        box((0, 0.31, 8.844), (17.642, 8.418, 0.293), marine, 0.059, (-0.078, 0, 0))
        box((0, -3.871, 9.017), (17.622, 0.087, 0.371), gold)
        box((0, -4.183, 8.049), (4.713, 0.474, 2.017), iron)
        for t in sides:
            disk((1.209 * t, -4.471, 8.072), 0.799, 0.166, cherry if t < 0 else blue)
            star((1.209 * t, -4.586, 8.072), 0.522, ivory)
        if detail("Stepped aisles and roof lights"):
            for x in (-2.787, 2.787):
                for j in range(12):
                    box(
                        (x, -4.531 + j * 0.692, j * 0.356 + 0.343),
                        (0.941, 0.686, 0.321),
                        gray,
                    )
            for x in row(10, 1.782):
                ell((x, -3.425, 8.838), (0.348, 0.341, 0.222), lamp)
        front(-5.983)
    elif i == 4:
        endwall(11.816, 8.392, 0, 7.176, rose, 0.662, marine)
        flat_top((0, 0, 7.196), 11.816, 8.392, ivory)
        for x in row(3, 2.004):
            door((x, -4.231, 0.056), 1.753, 2.971, marine, honey)
        for t in sides:
            x = t * 4.451
            box((x, -4.232, 2.347), (1.928, 0.255, 3.972), mustard)
            box((x, -4.406, 2.351), (1.697, 0.152, 3.619), indigo)
            star((x, -4.509, 2.438), 0.813, lemon)
            for j in range(4):
                box(
                    ((5.14 + j * 0.216) * t, -4.344, 5.598),
                    (0.146, 0.387, 3.019 - 0.479 * j),
                    blush,
                )
        box((0, -4.467, 5.691), (7.531, 2.374, 2.411), cherry, 0.521, k=3)
        box((0, -5.436, 5.698), (6.643, 0.686, 1.701), cream, 0.287, k=2)
        for x in row(7, 0.883):
            star((x, -5.829, 5.638), 0.338, red)
        for t in sides:
            for v in row(13, 0.487):
                ell((v, -5.649, 5.647 + t * 1.018), 0.108, lamp)
        for t in sides:
            with at((t * 5.909, 0, 3.998), (0, 0, t * P / 2)):
                for x in row(3, 2.329):
                    box((x, 0, 0), (1.903, 0.207, 3.496), cherry)
                    box((x, -0.131, 0), (1.621, 0.128, 3.16), indigo)
                    star((x, -0.217, 0.221), 0.724, mustard)
        cyl((0, 0, 8.998), 0.651, 3.432, gun)
        ell((0, 0, 11.206), 3.207, orange, n=22)
        with at((0, 0, 11.182), (0.17, 0.443, -0.137)):
            ring(O, 4.306, 0.411, cream, n=28, k=8)
            ring(O, 4.908, 0.216, red, n=28, k=6)
            for a in (1.39, 2.59, 4.316):
                stick((0, 0, 0), (cos(a) * 4.938, sin(a) * 4.938, 0), 0.066, steel)
        front(-6.647)
    elif i == 5:
        box((0, 0, 0.419), (14.317, 9.691, 0.84), stone)
        labpod((0, 0, 0.816), 11.143, 7.667, 3.967, ivory)
        box((0, 0.581, 7.27), (6.598, 4.981, 6.34), navy)
        for j in range(3):
            with at(
                (sin(j * 3.227), -0.117 + j * 0.681, 5.609 + j * 2.643),
                (0, (-1) ** j * 0.126, 0.217 * j - 0.176),
            ):
                box(
                    O,
                    (12.427 - 1.916 * j, 7.432, 2.821),
                    [white, teal, mustard][j],
                    0.238,
                    k=2,
                )
                box((0, 0, -0.477), (12.56 - 1.918 * j, 7.542, 0.536), marine)
                if detail("Cantilevered window frames and sculpture terrace rails"):
                    for x in row(6, 1.926 - 0.337 * j):
                        box((x, -3.728, -0.451), (0.114, 0.118, 0.748), steel)
        for t in sides:
            for v in row(3, 0.641):
                box((4.736 * t + v, -3.144, 2.446), (0.264, 2.811, 3.278), copper)
            ring((t * 5.311, -4.376, 2.496), 1.411, 0.231, red, F, n=20)
        door((0, -3.894, 0.833), 2.291, 2.964, marine, teal)
        step_bank((0, -4.811, 0.004), 5.999, 5, 0.166, 0.551)
        front(-8.557)
    elif i == 6:
        for t in sides:
            with at((5.506 * t, 0.014, 0.068)):
                greenhouse(O, 5.124, 9.238, 3.727, green)
                gable((0, 0, 3.827), 5.194, 9.273, 2.059, teal, None, 0.247, green)
                flag((0, 0, 6.279), 1.746, lime, 0.746)
        stone_arc((0, 0, 0.026), 2.987, 3.412, 0.557, 8.672, cream)
        for y in row(6, 1.75):
            arc((0, y, 3.413), 3.457, 0.153, green, 0, P, F, n=18)
        for t in sides:
            for j in range(6):
                x = t * (2.654 + 0.547 * j)
                pill(
                    (x, -4.364, 1.921 + 0.917 * sin(j * 1.279)),
                    (0.718, 0.622, 1.036),
                    leaf,
                    seed=j,
                )
                flower(
                    (x, -4.891, 2.287 + 0.915 * sin(j * 1.236)),
                    0.388,
                    gold,
                    umber,
                    8,
                    (1.427, 0, 0),
                )
        clockface((0, -4.418, 6.213), 0.896)
        front(-5.311)
    else:
        endwall(9.753, 9.659, 0, 3.693, marine, 1.021, gun)
        for j in range(4):
            a = 9.376 - j * 1.643
            z = 3.627 + j * 6.013
            box((0, 0, z + 3.017), (a, a, 6.226), pane, 0.439, k=2)
            for k in range(4):
                with at((0, 0, z), (0, 0, k * P / 2)):
                    for x in row(5, a * 0.204):
                        box((x, -a * 0.5, 3.162), (0.24, 0.213, 6.287), sand)
                    for u in row(3, 1.831):
                        box((0, -a * 0.501, u + 3.139), (a - 0.334, 0.166, 0.261), teal)
            box((0, 0, z + 6.076), (a + 0.381, a + 0.391, 0.447), brass, 0.191, k=2)
        steeple((0, 0, 27.751), 2.519, 7.348, copper)
        for t in sides:
            x = t * 3.817
            box((x, 0, 8.843), (2.456, 10.211, 17.659), stone)
            box((x, -5.108, 8.923), (1.576, 0.352, 16.346), marine)
            for u in row(9, 1.709):
                box((x, -5.294, u + 8.776), (2.167, 0.123, 0.257), sand)
            with at((t * 5.032, 0.016, 8.727), (0, 0, t * P / 2)):
                for y in row(5, 1.911):
                    box((y, 0, 0), (1.516, 0.193, 15.739), marine)
                for z in row(8, 1.839):
                    box((0, -0.119, z), (9.941, 0.127, 0.17), sand)
            steeple((x, -3.876, 17.686), 1.376, 4.213, brass)
        door((0, -4.861, 0.21), 2.477, 3.173, brass, ivory)
        awning((0, -4.864, 3.839), 5.049, 1.779, green)
        front(-6.711)


@group(
    "rocket_ridge",
    "countdown_pad shuttle_museum whisper_array moonwalk_crater synchrotron_ring capsule_visitors_center zeppelin_mooring stratosphere_radar",
)
def ridge(i, name):
    note(region="Rocket Ridge")
    if i == 0:
        box((0, 0, 0.496), (12.94, 10.439, 1.006), stone)
        box((0, 0, 1.17), (11.836, 9.197, 0.447), gun)
        caution((0, -4.603, 1.166), 11.73, 0.396, mustard, 19)
        trellis((-4.363, 1.227, 1.326), (-4.363, 1.227, 23.675), 2.377, red, 13, True)
        for z in row(4, 5.416):
            box((-4.353, 1.086, z + 12.417), (3.382, 3.683, 0.367), gun)
            safety_rail((-4.352, -0.682, z + 12.535), 3.307, 1.216, mustard, 5)
            beam((-4.29, 1.213, z + 12.608), (-0.717, 0.214, z + 12.632), 0.477, iron)
        flag((-4.441, 1.117, 23.596), 3.413, red, 0.547)
        with part("LaunchStack", (0, 0, 1.445)):
            lathe(
                O,
                [
                    (1.31, 1.918),
                    (1.632, 2.721),
                    (1.744, 6.842),
                    (1.744, 17.108),
                    (1.522, 18.646),
                    (1.522, 20.327),
                    (1.489, 21.131),
                    (1.143, 22.42),
                    (0.566, 23.512),
                    (0.076, 24.441),
                ],
                ivory,
                24,
            )
            cyl((0, 0, 19.201), 1.548, 1.194, red, n=24)
            for z in (5.881, 6.523, 15.947):
                cyl((0, 0, z), 1.772, 0.333, iron, n=24)
            for x, y in circle(3):
                cyl((0.691 * x, 0.691 * y, 1.896), 0.688, 1.162, gun, r2=0.471)
            for t in sides:
                x = 2.166 * t
                cyl((x, 0, 6.487), 0.731, 9.291, orange, n=16)
                cyl((x, 0, 12.106), 0.731, 2.049, cream, r2=0.074)
                cyl((x, 0, 1.718), 0.647, 0.669, gun, r2=0.399)
                box((x, 0, 6.24), (0.826, 0.753, 1.571), orange)
            disk((0, -1.707, 13.824), 0.741, 0.291, marine)
            star((0, -1.867, 13.826), 0.579, white)
            socket("Base", (0, 0, 1.389))
        for x in (3.476, 4.827):
            tank((x, 3.13, 1.388), 0.587, 4.386, white, teal)
        front(-6.899)
    elif i == 1:
        labpod((0, 0, 0), 12.416, 8.842, 4.936, ivory, marine)
        for t in sides:
            grid_panel((t * 4.369, 0.271, 5.078), 4, 7, 0.677)
        cyl((0, 0, 6.041), 1.296, 2.376, gun)
        with at((0, 0, 7.981), (-0.277, 0, -0.376)):
            lathe(
                O,
                [
                    (0.044, -5.651),
                    (0.432, -5.433),
                    (0.838, -4.642),
                    (1.118, -3.321),
                    (1.126, 3.438),
                    (0.937, 4.776),
                ],
                white,
                22,
                Y,
            )
            poly(
                [
                    (0, -3.347),
                    (1.152, -1.003),
                    (4.283, 2.997),
                    (4.367, 4.14),
                    (0.581, 3.709),
                ],
                -0.327,
                0.241,
                ivory,
                Z,
            )
            poly(
                [
                    (0, -3.347),
                    (-1.152, -1.003),
                    (-4.283, 2.997),
                    (-4.367, 4.14),
                    (-0.581, 3.709),
                ],
                -0.327,
                0.241,
                ivory,
                Z,
            )
            with at(rot=(0, 0, P / 2)):
                poly(
                    [(1.016, 0.527), (4.119, 3.209), (4.799, 3.143), (4.416, 0.637)],
                    0,
                    0.246,
                    red,
                    F,
                )
            for t in sides:
                box(
                    (t * 0.703, -3.491, 0.548),
                    (0.607, 1.01, 0.303),
                    pane,
                    0.139,
                    (-0.186, 0.491 * t, -0.218 * t),
                    k=2,
                )
                disk((t * 0.524, 4.496, 0), 0.436, 1.307, gun)
                disk((t * 0.524, 5.153, 0), 0.369, 0.061, ink)
                star((2.793 * t, 2.794, -0.192), 0.512, blue, 0.095, axis=Z)
                beam((t * 1.342, 0.263, -0.163), (t * 4.299, 3.415, -0.237), 0.112, red)
            disk((0, -4.996, 0), 0.471, 0.581, iron)
        door((0, -4.437, 0.132), 2.411, 2.977, marine, white)
        awning((0, -4.519, 3.671), 5.239, 1.173, orange)
        front(-6.062)
    elif i == 2:
        cyl((0, 0, 0.319), 7.382, 0.642, gray, n=20)
        for j in range(3):
            a = 0.656 + j * T / 3
            x = 4.461 * cos(a)
            y = 4.461 * sin(a)
            cyl((x, y, 0.823), 2.322, 0.412, ivory, n=14)
            with part("Antenna" + str(j), (x, y, 1.038)), at(
                (x, y, 1.036), (0, 0, 0.176 + 0.514 * j)
            ):
                dish(O, 2.84, white, 0.611 + 0.124 * j)
                for u in range(6):
                    v = u * 0.975
                    box(
                        (cos(v) * 0.873, sin(v) * 0.873, 0.411),
                        (0.281, 0.272, 0.703),
                        orange,
                    )
            motion("Antenna" + str(j), "y")
        cyl((0, 0, 1.551), 1.336, 2.051, teal)
        cyl((0, 0, 2.574), 1.568, 0.267, ivory)
        for x, y in circle(10):
            cyl((6.921 * x, 6.921 * y, 0.857), 0.096, 0.421, steel)
        socket("Feed", (0, 0, 2.729))
        front(-7.849)
    elif i == 3:
        lathe(
            O,
            [
                (8.986, -0.377),
                (9.122, 0.113),
                (7.611, 0.684),
                (6.516, 1.604),
                (5.917, 1.447),
                (5.238, 0.374),
                (3.657, 0.044),
                (1.496, -0.318),
            ],
            "9d9194",
            24,
            flat=True,
        )
        for j, (x, y) in enumerate(circle(13)):
            a = 6.429 + 0.432 * sin(j * 4.511)
            stone_piece(
                (a * x, a * y, 1.271),
                (0.982, 1.297, 0.463 + 0.381 * cos(j * 1.849)),
                stone,
                j,
                hard=True,
            )
        for t in sides:
            for s in sides:
                p = (2.542 * t, 2.111 * s, 0.131)
                stick(p, (1.134 * t, 0.918 * s, 2.789), 0.127, gilt)
                cyl(p, 0.621, 0.219, gun)
        with at((0, 0, 2.929)):
            cyl((0, 0, -0.721), 0.903, 1.427, gun, r2=0.611)
            cyl(O, 2.032, 1.56, gilt, n=8)
            lathe(
                (0, 0, 0.766),
                [(1.477, 0), (1.871, 0.417), (1.793, 1.509), (1.207, 2.664)],
                ivory,
                8,
                flat=True,
            )
            box((0, -1.668, 1.893), (1.327, 0.471, 1.059), marine)
            box((0, -1.913, 1.88), (0.097, 0.121, 1.111), steel)
            dish((0.457, 0.185, 3.343), 0.776, chrome)
            ladder_rail((0, -2.741, -3.067), (0, -1.941, 0.307), 0.73, white, 9)
        flag((-3.78, 1.476, 0.016), 4.736, red, 0.627)
        if detail("Moon dust, small ejecta and safety beacons"):
            for j, (x, y) in enumerate(circle(11)):
                stone_piece(
                    (4.294 * x, 4.294 * y, 0.141), (0.439, 0.387, 0.312), basalt, j
                )
                if j % 3 == 0:
                    warning_lamp((8.009 * x, 8.009 * y, 0.453), red, 0.118)
        front(-9.627)

    elif i == 4:
        ring((0, 0, 2.815), 7.116, 0.982, steel, n=40, k=12)
        ring((0, 0, 2.815), 6.583, 0.782, aqua, n=40)
        for j in range(12):
            with at(rot=(0, 0, T * j / 12)):
                box((7.112, 0, 1.467), (1.119, 1.066, 2.914), gun)
                box((7.112, 0, 0.191), (1.849, 1.673, 0.472), stone)
                box(
                    (7.116, 0, 2.791),
                    (2.416, 1.682, 2.353),
                    white if j % 2 else blue,
                    0.239,
                    k=2,
                )
                for x in row(3, 0.34):
                    box((7.018 + x, 0, 4.012), (0.183, 1.221, 0.187), orange)
                box((8.354, 0, 2.836), (0.109, 1.102, 1.217), marine)
                ell((8.424, 0, 2.871), (0.064, 0.27, 0.278), lamp)
                if detail("Conduit raceway, insulating rings and control hatches"):
                    ring((7.116, 0.967, 2.786), 1.026, 0.107, gun, Y)
        cyl((0, 0, 1.488), 1.691, 3.012, indigo, n=18)
        ring((0, 0, 3.014), 1.239, 0.254, gilt)
        with part("InnerRing", (0, 0, 4.807)):
            ring((0, 0, 4.807), 2.339, 0.206, teal, F, n=24)
            for x, z in circle(5):
                ell((2.337 * x, 0, 4.807 + 2.337 * z), 0.354, orange)
        motion("InnerRing", "y")
        socket("Experiment", (0, 0, 4.807))
        front(-9.363)
    elif i == 5:
        lathe(
            O,
            [
                (4.817, 0.192),
                (5.184, 1.126),
                (4.87, 3.524),
                (3.63, 6.202),
                (2.911, 7.119),
                (2.465, 7.543),
            ],
            ivory,
            24,
        )
        cyl((0, 0, 0.541), 5.26, 0.879, gun, n=24)
        cyl((0, 0, 7.319), 2.817, 0.459, red, n=24)
        cyl((0, 0, 7.628), 2.226, 0.59, marine, n=24)
        cyl((0, 0, 9.113), 0.186, 2.773, gun)
        ell((0, 0, 10.361), 0.416, red)
        for j in range(12):
            with at(rot=(0, 0, T * j / 12)):
                with at((0, -4.269, 4.762), (-0.429, 0, 0)):
                    disk(O, 0.857, 0.273, teal)
                    disk((0, -0.149, 0), 0.682, 0.121, pane)
                    ring((0, -0.246, 0), 0.702, 0.068, chrome, F, n=16)
                if j != 0:
                    box(
                        (0, -5.034, 2.137),
                        (0.964, 0.231, 1.695),
                        red if j % 3 == 0 else stone,
                    )
                    for u in row(3, 0.261):
                        box((0, -5.182, 2.171 + u), (0.711, 0.136, 0.093), gun)
        door((0, -5.177, 0.369), 2.341, 2.786, teal, cream)
        step_bank((0, -5.29, 0), 3.058, 2)
        flag((2.88, -5.43, 0), 5.462, red, 0.347)
        front(-6.711)
    elif i == 6:
        # Mooring mast with a short dirigible nosed into its docking shoe.
        trellis((0, -6.236, 0.116), (0, -6.236, 11.327), 1.731, red, 9, True)
        box((0, -6.231, 0.381), (3.972, 3.413, 0.781), stone)
        cyl((0, -6.211, 9.014), 1.614, 0.262, gun)
        roundwalk((0, -6.211, 9.131), 1.508, 0.966, iron, 10)
        box((0, -6.213, 11.514), (1.243, 0.797, 0.651), orange)
        with part("Airship", (0, -5.932, 11.61)):
            lathe(
                (0, 1.287, 11.607),
                [
                    (0.523, -7.301),
                    (1.771, -6.759),
                    (2.413, -5.881),
                    (2.949, -4.492),
                    (3.365, -1.631),
                    (3.411, 0.524),
                    (3.183, 2.779),
                    (2.982, 3.677),
                    (2.118, 5.544),
                    (0.997, 6.886),
                    (0.291, 7.433),
                ],
                cream,
                24,
                Y,
            )
            for y, r in [(-3.216, 2.976), (-0.361, 3.411), (4.077, 3.211)]:
                disk((0, y, 11.607), r, 0.248, red, Y, n=24)
            for j in range(4):
                with at((0, 0, 11.608), (0, T * j / 4, 0)):
                    with at(rot=(0, 0, P / 2)):
                        poly(
                            [
                                (4.281, 2.564),
                                (7.693, 4.377),
                                (8.263, 4.244),
                                (8.263, 0.614),
                                (5.167, 0.827),
                            ],
                            0,
                            0.222,
                            teal,
                            F,
                        )
                if j < 2:
                    t = sides[j]
                    with at((3.287 * t, 1.531, 11.716), (0, 0, t * P / 2)):
                        disk(O, 1.227, 0.329, red)
                        star((0, -0.214, 0), 0.968, ivory, 0.176)
            doghouse((0, 0.151, 6.933), 2.417, 4.116, 1.887, teal, gun)
            for t in sides:
                disk((t * 1.526, 0.781, 7.917), 0.397, 1.818, red)
                propeller((t * 1.533, -0.232, 7.918), 0.916, 3, gun)
        motion("Airship", "y", [-25, 25])
        ladder_rail((0.766, -7.189, 0.669), (0.766, -7.123, 9.167), 0.613, steel, 24)
        front(-8.817)
    else:
        stratum((0, 0, -2.946), (7.792, 5.836), 6.283, basalt, 2.172, 5)
        cyl((0, 0, 3.533), 4.877, 0.496, white, n=16)
        cyl((0, 0, 4.86), 3.606, 2.421, teal, n=20)
        for j in range(10):
            with at(rot=(0, 0, j * T / 10)):
                box((0, -3.551, 4.979), (1.472, 0.283, 0.879), pane)
                box((0, -3.721, 4.66), (1.616, 0.073, 0.157), orange)
        cyl((0, 0, 6.237), 3.924, 0.416, gun, n=18)
        ell((0, 0, 8.644), (4.207, 4.209, 4.171), white, n=14, m=8)
        for j in range(8):
            with at((0, 0, 8.646), (0, 0, P * j / 8)):
                arc(O, 4.201, 0.054, steel, 0, P, F, n=12, k=5)
        for z in (-1.634, 0.021, 1.611, 2.962):
            ring((0, 0, 8.64 + z), sqrt(4.203**2 - z * z), 0.066, steel, n=16, k=6)
        roundwalk((0, 0, 3.74), 4.616, 1.038, gun, 16)
        trellis((4.296, 2.437, 1.253), (4.296, 2.437, 14.251), 1.216, red, 11, True)
        warning_lamp((4.296, 2.437, 14.372), red, 0.312)
        for t in sides:
            with at((t * 3.167, -3.172, 2.711), (0.323, 0, 0)):
                grid_panel(O, 4, 3, 0.726)
        door((0, -3.693, 3.777), 1.617, 2.041, orange, white)
        ladder_rail((0, -6.22, 0.034), (0, -4.452, 3.873), 0.914, iron, 13)
        front(-6.961)
