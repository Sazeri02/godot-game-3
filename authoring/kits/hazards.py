"""Articulated hazards, environmental obstacles and crossing traffic. 1205-1269."""

from hazard_tools import *

GROUPS = []
group = group_into(GROUPS)


@group(
    "railway",
    "cinder_valley_steam pinewood_diesel riverton_express livestock_boxcar ballast_hopper refinery_tank_car timber_wagon alpine_coach brake_van handcar",
)
def railway(i, name):
    if i == 9:
        for t, n in zip(sides, ["Front", "Back"]):
            with part(n + "Axle", (0, 0.872 * t, 0.226)):
                cyl((0, 0.872 * t, 0.226), 0.044, 1.686, gun, X)
                for s in sides:
                    cyl((s * 0.7235, 0.872 * t, 0.226), 0.226, 0.11, iron, X)
                    cyl((s * 0.778, 0.872 * t, 0.226), 0.147, 0.044, red, X)
            box((t * 0.588, 0, 0.341), (0.182, 2.306, 0.233), wood)
            beam((t * 0.222, -0.448, 0.496), (t * 0.173, 0, 1.217), 0.092, iron)
            beam((t * 0.222, 0.448, 0.496), (t * 0.173, 0, 1.217), 0.092, iron)
        planks((0, 0, 0.512), (1.592, 2.362, 0.129), honey, 10, False)
        bearing((0, 0, 1.237), 0.13, 0.507, red)
        with part("Pump", (0, 0, 1.237)):
            box((0, 0, 1.238), (0.157, 1.796, 0.126), red, 0.03, (0.214, 0, 0))
            for t in sides:
                cyl((0, 0.863 * t, 1.238 + 0.189 * t), 0.049, 1.177, gun, X)
                for s in sides:
                    cyl(
                        (s * 0.462, 0.863 * t, 1.238 + 0.189 * t), 0.066, 0.277, wood, X
                    )
        motion("Pump", "x", [-27, 14])
        note(rail_spacing=1.447, ground=0)
        return
    l = [7.851, 9.622, 10.419, 7.312, 6.574, 8.774, 8.14, 10.832, 6.437][i]
    c = [cherry, mustard, cream, red, gun, marine, bark, green, red][i]
    a = -l * 0.5
    b = -a
    rail_base(l, c, b - (1.671 if i not in (3, 4, 8) else 1.172), i not in (3, 4, 8))
    if i == 0:
        y = a + 2.687
        # Short wheelbase saddle-tank locomotive.
        lathe(
            (0, y, 2.298),
            [(0.861, -2.665), (0.965, -2.507), (0.971, 1.776), (0.841, 2.541)],
            pine,
            24,
            Y,
        )
        for j, v in enumerate(row(4, 1.243)):
            disk((0, y + v, 2.298), 0.991, 0.092, brass if j != 1 else gun)
        disk((0, a + 0.441, 2.292), 1.004, 0.861, iron)
        disk((0, a - 0.027, 2.297), 0.851, 0.136, gun)
        ring((0, a - 0.104, 2.299), 0.797, 0.043, brass, Y)
        disk((0, a - 0.12, 2.29), 0.249, 0.113, brass)
        for x, z in circle(8):
            bolt((x * 0.656, a - 0.102, 2.298 + z * 0.656), 0.063, Y, iron)
        for t in sides:
            box((t * 0.749, y, 1.441), (0.677, 4.796, 0.811), pine, 0.104, k=2)
            disk((t * 1.039, y, 1.706), 0.052, 4.901, brass)
            box((t * 0.961, y, 1.219), (0.392, 4.881, 0.142), red)
            for u in row(3, 1.056):
                with part(
                    "Driver_" + str(int(t > 0)) + "_" + str(round(u + 1)),
                    (t * 1.191, y + u, 0.634),
                ):
                    cyl((t * 1.175, y + u, 0.634), 0.512, 0.128, iron, X)
                    cyl((t * 1.246, y + u, 0.634), 0.438, 0.066, cherry, X)
                    for r, s in circle(7):
                        stick(
                            (t * 1.287, y + u, 0.634),
                            (t * 1.287, y + u + r * 0.398, 0.634 + s * 0.398),
                            0.027,
                            brass,
                        )
                    cyl((t * 1.287, y + u, 0.633), 0.111, 0.104, chrome, X)
            box((t * 1.348, y, 0.716), (0.067, 2.415, 0.117), steel)
        lathe(
            (0, a + 1.063, 2.831),
            [
                (0.478, 0),
                (0.368, 0.41),
                (0.249, 0.824),
                (0.47, 1.296),
                (0.511, 1.478),
                (0.354, 1.478),
                (0.283, 1.188),
            ],
            iron,
        )
        ring((0, a + 1.063, 4.192), 0.491, 0.044, brass)
        cyl((0, y + 0.519, 3.268), 0.449, 0.741, green, b=0.218)
        cyl((0, y + 0.519, 3.523), 0.45, 0.102, brass)
        disk((0, a + 0.471, 3.404), 0.299, 0.456, brass)
        disk((0, a + 0.213, 3.402), 0.243, 0.101, lamp)
        doghouse((0, b - 1.439, 1.039), 2.429, 2.751, 2.844, green, iron)
        for t in sides:
            box((t * 1.208, b - 1.474, 1.478), (0.091, 2.273, 0.556), pine)
            disk((t * 1.278, b - 1.474, 1.463), 0.211, 0.086, brass, X)
    elif i == 1:
        y = a + 3.096
        box((0, y, 1.924), (1.889, 5.996, 1.734), mustard, 0.181, k=2)
        box((0, b - 0.547, 1.902), (2.182, 1.031, 1.746), orange, 0.138)
        doghouse((0, b - 2.257, 1.068), 2.493, 2.688, 2.973, orange, iron)
        box((0, a + 0.091, 1.764), (1.787, 0.173, 0.954), iron)
        for z in row(6, 0.121):
            box((0, a - 0.014, 1.769 + z), (1.602, 0.114, 0.062), gun)
        lamps(1.211, a + 0.065, 2.464, 0.147)
        for t in sides:
            for u in row(8, 0.577):
                box(
                    (t * 0.939, y + u, 2.097),
                    (0.069, 0.223, 1.029),
                    iron,
                    0.017,
                    (-0.246, 0, 0),
                )
            box((t * 0.982, y, 1.533), (0.041, 5.601, 0.239), red)
            for u in row(5, 1.392):
                cyl((t * 1.254, y + u, 1.557), 0.035, 1.049, iron)
            disk((t * 1.253, y, 2.065), 0.037, 5.659, iron)
            stack((t * 0.413, y + 1.546, 2.704), 0.801)
        caution((0, a - 0.081, 0.721), 2.261, 0.319, mustard)
    elif i == 2:
        coachwork(
            [
                (a, 2.013, 1.012, 1.794),
                (a + 0.543, 2.366, 0.991, 2.503),
                (a + 1.763, 2.647, 1.019, 3.563),
                (a + 2.542, 2.764, 1.043, 3.692),
                (b - 0.216, 2.764, 1.041, 3.66),
                (b, 2.656, 1.05, 3.583),
            ],
            cream,
            0.243,
        )
        box(
            (0, a + 1.127, 3.025),
            (2.286, 0.157, 1.537),
            pane,
            0.076,
            (-0.851, 0, 0),
            k=2,
        )
        headlamp_pair(1.414, a - 0.023, 1.503, 0.112, 2)
        coachwork(
            [
                (a - 0.056, 1.757, 1.139, 1.241),
                (a + 0.218, 2.258, 1.209, 1.352),
                (a + 1.613, 2.704, 1.724, 1.952),
                (a + 2.166, 2.791, 1.687, 1.966),
            ],
            marine,
            0.041,
        )
        box((0, a + 0.357, 2.213), (0.448, 0.078, 0.183), red, 0.032, (-0.719, 0, 0))
        box((0, a + 1.148, 3.051), (0.082, 0.179, 1.626), cream, 0.032, (-0.851, 0, 0))
        box((0, a - 0.083, 0.788), (1.516, 0.094, 0.251), marine)
        for t in sides:
            stick(
                (t * 0.781, a + 0.517, 2.585),
                (t * 0.209, a + 0.711, 2.768),
                0.023,
                iron,
            )
        for t in sides:
            box((1.377 * t, 0.981, 1.784), (0.061, 8.241, 0.398), marine)
            box((1.372 * t, 0.961, 1.522), (0.094, 8.263, 0.119), red)
            glass_band((1.373 * t, 1.195, 2.769), 7, 1.061, 0.916, pane, ivory)
            for u in (-2.092, 4.231):
                box((t * 1.39, u, 2.236), (0.09, 0.938, 2.27), marine)
                box((t * 1.441, u, 2.587), (0.048, 0.761, 1.107), pane)
            with at((t * 0.469, 0.637, 3.642)):
                for u in row(4, 0.287):
                    box((0, u, 0.117), (0.507, 0.234, 0.231), gun)
        box((0, b, 2.155), (1.184, 0.153, 2.478), iron)
    elif i in (3, 8):
        brake = i == 8
        length = l - (1.29 if brake else 0.294)
        box((0, 0, 2.338), (2.443, length, 2.571), bark, 0.077)
        for t in sides:
            for u in row(7, 0.334):
                box(
                    (t * 1.236, 0, 2.354 + u),
                    (0.085, length - 0.042, 0.318),
                    red if brake else clay,
                )
            for v in row(7, (length - 0.143) / 6):
                box(
                    (t * 1.276, v, 2.348),
                    (0.123, 0.14, 2.521),
                    cherry if brake else gun,
                )
            if brake:
                for j in (-1, 0, 1):
                    box((t * 1.341, j * 1.673, 2.658), (0.062, 0.936, 0.883), cream)
                    box((t * 1.367, j * 1.673, 2.658), (0.058, 0.765, 0.748), pane)
                    box((t * 1.391, j * 1.673, 2.658), (0.047, 0.071, 0.757), ivory)
                box((0, t * (b - 0.052), 1.596), (2.369, 0.081, 0.094), iron)
                for x in row(5, 0.557):
                    cyl((x, t * (b - 0.052), 1.307), 0.037, 0.907, gun)
                box((0, t * length * 0.496, 2.313), (1.032, 0.172, 2.342), wood)
                box((0, t * length * 0.513, 2.816), (0.734, 0.084, 0.917), pane)
            else:
                with part("Slider" + str(int(t > 0)), (t * 1.357, 0, 2.348)):
                    box((t * 1.359, 0, 2.332), (0.125, 2.341, 2.436), wood)
                    for u in row(6, 0.364):
                        box(
                            (t * 1.436, 0, 2.332 + u),
                            (0.066, 2.261, 0.191),
                            iron if u > 0 else oak,
                        )
                    beam(
                        (1.473 * t, -1.069, 1.229),
                        (1.473 * t, 1.069, 3.421),
                        0.106,
                        gun,
                    )
                motion("Slider" + str(int(t > 0)), "z", [-2.09, 2.09], "slide")
                for u in (-2.534, 2.534):
                    for z in row(3, 0.194):
                        box((1.287 * t, u, 2.895 + z), (0.092, 1.647, 0.094), umber)
        box((0, 0, 3.682), (2.798, length + 0.206, 0.307), iron, 0.151, k=2)
        if brake:
            doghouse((0, 0.355, 3.734), 2.086, 1.93, 1.037, red, iron)
            stack((0.73, -1.647, 3.739), 0.861)
            ladder_rail(
                (0.978, b + 0.012, 0.551), (0.978, b - 0.051, 3.741), 0.491, steel, 12
            )
    elif i == 4:
        for t in sides:
            box(
                (t * 1.026, 0, 2.004),
                (0.159, l - 0.329, 2.102),
                gun,
                0.024,
                (0, t * 0.321, 0),
            )
            for v in row(5, 1.456):
                beam((t * 0.779, v, 1.072), (t * 1.412, v, 2.959), 0.118, steel)
            box(
                (0, t * (b - 0.446), 2.031),
                (2.51, 0.218, 2.134),
                iron,
                0.044,
                (-t * 0.271, 0, 0),
            )
            box((t * 1.346, 0, 2.976), (0.166, l - 0.039, 0.164), steel)
        box((0, 0, 2.417), (2.231, l - 0.733, 0.861), basalt)
        for u in row(5, 1.069):
            for j, x in enumerate(row(3, 0.675)):
                stone_piece(
                    (x, u, 2.774),
                    (0.484, 0.832, 0.304 + rng().random() * 0.273),
                    [gray, basalt, slate][j],
                    s=j + int(u * 5),
                )
    elif i == 5:
        p = (0, 0, 2.252)
        lathe(
            p,
            [
                (0.58, a + 0.279),
                (0.995, a + 0.403),
                (1.216, a + 0.749),
                (1.242, a + 1.27),
                (1.242, b - 1.27),
                (1.216, b - 0.749),
                (0.995, b - 0.403),
                (0.58, b - 0.279),
            ],
            marine,
            24,
            Y,
        )
        for u in row(3, 2.517):
            disk((0, u, 2.252), 1.263, 0.181, steel, Y, n=24)
        for t in sides:
            box((t * 1.243, 0, 2.22), (0.063, l - 1.668, 0.263), cream)
            box((0, t * 2.872, 1.313), (2.396, 0.527, 0.627), gun)
            box((0, t * 1.036, 3.553), (1.622, 0.134, 0.148), steel)
            for x in row(2, 1.427):
                cyl((x, t * 1.036, 3.806), 0.038, 0.716, steel)
            disk((t * 0.711, 0, 4.154), 0.036, 2.174, gun)
        cyl((0, 0, 3.578), 0.639, 0.633, iron)
        cyl((0, 0, 3.921), 0.711, 0.137, orange)
        ladder_rail((0, a + 0.069, 1.122), (0, a + 0.138, 3.738), 0.587, gun)
        box((0, -2.577, 3.557), (0.765, 3.164, 0.126), gun)
    elif i == 6:
        planks((0, 0, 1.11), (2.458, l - 0.121, 0.11), honey)
        for v in row(4, 2.366):
            for t in sides:
                box((1.211 * t, v, 2.189), (0.139, 0.18, 2.266), gun)
        for k in range(3):
            for j, x in enumerate(row(3 - k, 0.691)):
                y = rng().uniform(-0.196, 0.196)
                dy = l - 0.472 - rng().random() * 0.204
                z = 1.492 + 0.583 * k
                disk(
                    (x, y, z), 0.336, dy, [wood, bark, umber][(k + j) % 3], Y, 0.051, 14
                )
                for t in sides:
                    disk((x, y + t * dy * 0.5, z), 0.298, 0.026, sand)
                    ring(
                        (x, y + t * (dy * 0.5 + 0.014), z), 0.165, 0.017, oak, Y, 14, 6
                    )
        for v in row(2, 3.194):
            tube(
                [
                    (-1.154, v, 1.113),
                    (-0.966, v, 1.843),
                    (-0.253, v, 2.957),
                    (0.221, v, 2.963),
                    (0.997, v, 1.728),
                    (1.143, v, 1.108),
                ],
                0.048,
                orange,
            )
    elif i == 7:
        box((0, 0, 2.337), (2.594, l - 0.18, 2.674), green, 0.162, k=2)
        box((0, 0, 3.719), (2.791, l - 0.042, 0.377), iron, 0.169, k=3)
        for t in sides:
            glass_band((1.297 * t, 0, 2.623), 8, 1.062, 1.159, pane, honey)
            for z in [1.625, 3.294]:
                box((1.299 * t, 0, z), (0.071, l - 0.396, 0.111), mustard)
            for u in row(2, l - 1.187):
                box((1.301 * t, u, 2.321), (0.11, 0.957, 2.413), wood)
                box((1.365 * t, u, 2.628), (0.067, 0.664, 1.284), pane)
                box((1.409 * t, u, 2.041), (0.059, 0.374, 0.069), brass)
            box((0, t * (b - 0.056), 2.372), (1.411, 0.371, 2.607), iron)
            box((0, t * (b + 0.139), 2.271), (1.077, 0.141, 2.379), umber)
            box((0, t * (b + 0.213), 2.641), (0.707, 0.091, 1.216), pane)
        for v in row(6, 1.376):
            cyl((0, v, 3.936), 0.272, 0.136, gun)


@group(
    "crossings",
    "level_crossing_arm harbor_bascule canal_swing_span timber_teeter searchlight_lift_bridge rotating_road_disc flood_shutter retractable_bollards border_checkpoint quarry_chain_gate",
)
def crossing(i, name):
    if i == 0:
        x = -3.454
        box((x, 0, 0.683), (0.745, 0.86, 1.381), iron, 0.094, k=2)
        box((x, -0.408, 0.689), (0.591, 0.091, 1.089), gun)
        cyl((x, 0.344, 2.164), 0.114, 4.282, gun)
        for t in sides:
            box(
                (x, 0.157, 3.591),
                (1.952, 0.124, 0.241),
                white,
                0.027,
                (0, t * 0.518, 0),
            )
            for s in sides:
                box(
                    (x + s * 0.636, 0.067, 3.591 - t * s * 0.362),
                    (0.391, 0.082, 0.247),
                    red,
                    0.025,
                    (0, t * 0.518, 0),
                )
            disk((x + t * 0.452, 0.084, 2.562), 0.383, 0.366, iron)
            disk((x + t * 0.452, -0.119, 2.562), 0.252, 0.083, red)
            box((x + t * 0.452, -0.102, 2.857), (0.537, 0.513, 0.084), iron)
        bearing((x, -0.392, 1.29), 0.347, 0.468, gun, Y)
        with part("Arm", (x, -0.664, 1.297)):
            box((x + 2.712, -0.672, 1.297), (7.371, 0.239, 0.217), ivory)
            for v in row(8, 0.828):
                box((x + 3.181 + v, -0.672, 1.297), (0.416, 0.248, 0.232), red)
            box((x - 0.719, -0.663, 1.297), (0.74, 0.442, 0.567), gun)
            for v in row(3, 2.542):
                warning_lamp((x + 3.252 + v, -0.669, 1.421), red, 0.089)
            socket("Tip", (x + 6.381, -0.672, 1.297))
        motion("Arm", "z", [0, 82])
        note(ground=0)
    elif i <= 5:
        l = [0, 12, 14, 9, 12, 10][i]
        w = 4.091 if i == 3 else 6
        r = Route(l, width=w)
        col = [red, teal, red, wood, marine, mustard][i]
        p = (0, -l * 0.5 + 0.447, -0.257) if i == 1 else (0, 0, -0.348)
        with part("Span", p):
            if i == 3:
                planked(r, 17, oak)
                for u in sides:
                    r.strip(1.701 * u, 0.291, -0.169, 0.327, bark)
            elif i == 5:
                cyl((0, 0, -0.271), 5.013, 0.532, tar, n=40)
                ring((0, 0, -0.013), 4.897, 0.061, mustard, n=40)
                for t in sides:
                    box((t * 2.797, 0, 0.006), (0.124, 8.121, 0.015), cream)
                    for v in (1.331, 3.473):
                        box((0, v * t, 0.013), (0.117, 1.087, 0.019), gold)
                    with at((3.924 * t, 0, 0.014), (P / 2, 0, P / 2)):
                        arrow(O, 0.979, white, t)
            else:
                r.base(tar, gun, h=0.397, lip=0.114)
                bridge_beams(r, 0.477, col)
                fence(r, n=6, h=0.932, c=col)
            if i == 1:
                for t in sides:
                    x = t * 3.511
                    beam((x, -5.553, -0.168), (x, -6.747, -1.656), 0.354, teal)
                    box((x, -6.928, -1.779), (0.974, 1.526, 1.337), gun)
                    bearing((t * 3.292, p[1], p[2]), 0.51, 0.924, teal)
            if i in (2, 4):
                for t in sides:
                    trellis(
                        (t * 3.246, -l * 0.494, -0.637),
                        (t * 3.246, l * 0.494, -0.637),
                        0.93,
                        col,
                        10,
                    )
                    for s in sides:
                        warning_lamp((t * 3.056, s * l * 0.469, 1.062), orange, 0.109)
            if i == 3:
                for t in sides:
                    for j in range(5):
                        box(
                            (t * 1.906, (-3.511 + 1.757 * j), 0.015),
                            (0.239, 0.862, 0.051),
                            red,
                        )
                bearing(p, 0.253, 4.709, gun)
            r.mounts()
        if i == 1:
            for t in sides:
                block_foot(t * 3.397, p[1], -3.946, 3.328, 1.277)
                girder(
                    (t * 3.471, -5.482, -1.921),
                    (t * 3.438, -4.692, -0.476),
                    0.476,
                    teal,
                )
            motion("Span", "x", [0, 62])
        elif i == 2:
            cyl((0, 0, -2.078), 2.217, 2.116, stone)
            cyl((0, 0, -0.899), 2.557, 0.614, iron)
            cyl((0, 0, -0.457), 2.179, 0.326, red)
            motion("Span", "y", [-90, 90])
        elif i == 3:
            for t in sides:
                x = t * 2.181
                with at((x, 0, 0), (0, 0, P / 2)):
                    poly(
                        [
                            (-1.014, -1.464),
                            (1.014, -1.464),
                            (0.314, -0.331),
                            (-0.314, -0.331),
                        ],
                        0,
                        0.279,
                        wood,
                        F,
                    )
                box((x, 0, -1.442), (0.373, 2.413, 0.182), bark)
                bolt((x * 1.083, 0, -0.349), 0.162, X, chrome)
            motion("Span", "x", [-13, 13])
        elif i == 4:
            for s in sides:
                y = s * 5.461
                for t in sides:
                    x = t * 4.421
                    block_foot(x, y, -3.58, 3.496, 1.923)
                    trellis((x, y, -0.121), (x, y, 7.612), 1.318, marine, 7, True)
                    box((x, y, 7.745), (1.611, 1.498, 0.482), gun)
                    warning_lamp((x, y, 7.98), red, 0.198)
                    beam((x, y, 7.424), (x * 0.533, y, 6.381), 0.279, marine)
                    disk((x * 0.637, y - 0.237, 6.787), 0.337, 0.484, iron)
                    disk((x * 0.637, y - 0.496, 6.787), 0.289, 0.091, lamp)
                    cyl((x * 0.833, y, 3.076), 0.103, 8.174, chrome)
                girder((-4.407, y, 7.376), (4.407, y, 7.376), 0.765, marine)
                caution((0, y, 6.966), 4.928, 0.381, gold, 11)
            motion("Span", "y", [0, 4.917], "slide")
        else:
            cyl((0, 0, -0.79), 5.227, 0.42, stone, n=40)
            cyl((0, 0, -0.599), 4.871, 0.267, gun, n=40)
            if detail("Inset reflective road studs, bearing plate and traction arrows"):
                for x, y in circle(18):
                    cyl((4.642 * x, 4.642 * y, -0.604), 0.087, 0.213, steel)
                for x, y in circle(28):
                    cyl((5.111 * x, 5.111 * y, -0.421), 0.064, 0.404, orange, n=8)
            motion("Span", "y")
    elif i == 6:
        for t in sides:
            x = t * 3.665
            block_foot(x, 0, -0.386, 5.26, 0.975)
            girder((x * 0.896, -0.483, 0), (x * 0.896, -0.483, 5.382), 0.399, gun)
            warning_lamp((x, -0.426, 5.054), red, 0.162)
        girder((-4.211, 0, 4.968), (4.211, 0, 4.968), 0.649, iron)
        with part("Shutter", (0, -0.312, 3.129)):
            box((0, -0.416, 1.596), (6.613, 0.355, 3.21), marine)
            for v in row(7, 0.411):
                box((0, -0.588, 1.586 + v), (6.493, 0.176, 0.346), teal)
            for x in row(3, 2.251):
                box((x, -0.69, 1.594), (0.247, 0.197, 3.191), steel)
            caution((0, -0.799, 2.783), 6.506, 0.376, orange, 13)
            for t in sides:
                cyl((t * 2.256, -0.511, 4.402), 0.108, 2.927, gun)
        motion("Shutter", "y", [0, 3.841], "slide")
        note(ground=0)
    elif i == 7:
        box((0, 0, -0.171), (6.436, 1.067, 0.326), gun)
        for j, v in enumerate(row(5, 1.271)):
            cyl((v, 0, -0.129), 0.446, 0.338, iron)
            ring((v, 0, 0.039), 0.381, 0.025, chrome, n=16, k=5)
            key = "Post" + str(j)
            with part(key, (v, 0, 0)):
                cyl((v, 0, 0.483), 0.293, 1.142, steel, b=0.051)
                for u in (0.681, 0.869):
                    cyl((v, 0, u), 0.304, 0.106, red)
                cyl((v, 0, 1.043), 0.251, 0.069, iron)
                cyl((v, 0, 1.081), 0.187, 0.024, lamp)
            motion(key, "y", [-1.091, 0], "slide")
            if detail("Drain channels, seal rings and maintenance bolts"):
                for x, y in circle(6):
                    bolt((v + 0.352 * x, 0.352 * y, 0.064), 0.021, Z, steel)
        note(ground=0)
    elif i == 8:
        doghouse((-3.817, 0.276, 0.141), 2.091, 2.477, 2.719, cream, red)
        box((-3.818, 0.246, 0.114), (2.456, 3.534, 0.23), stone)
        warning_lamp((-3.837, 0.206, 2.886), orange, 0.19)
        for t in sides:
            x = 2.446 * t
            box((x, 0, 0.791), (0.421, 0.561, 1.632), gun)
            key = "Gate" + ("East" if t > 0 else "West")
            with part(key, (x, -0.248, 0.716)):
                box((x * 0.511, -0.319, 0.806), (2.416, 0.105, 1.177), red)
                for u in row(3, 0.587):
                    box((x * 0.511 + u, -0.321, 0.817), (0.243, 0.128, 1.066), white)
                for v in (0.214, 1.405):
                    box((x * 0.511, -0.321, v), (2.439, 0.182, 0.116), gun)
            motion(key, "y", [-90, 0] if t > 0 else [0, 90])
            warning_lamp((x, 0, 1.625), red)
    else:
        for t in sides:
            x = 2.977 * t
            block_foot(x, 0, 0, 0.488, 0.939)
            cyl((x, 0, 1.149), 0.211, 1.563, orange)
            for u in row(3, 0.491):
                cyl((x, 0, u + 1.141), 0.233, 0.206, iron)
            ring((x * 0.928, 0, 1.669), 0.164, 0.045, steel, F)
        with part("Chain", (0, 0, 0.807)):
            for j in range(23):
                x = (j - 11) * 0.239
                with at(
                    (x, 0, 0.969 + 0.094 * x * x),
                    (0, -atan(0.188 * x), 0),
                    (1.729, 1, 1),
                ):
                    ring(
                        O,
                        0.107,
                        0.027,
                        steel if j % 3 == 0 else iron,
                        Y if j % 2 else Z,
                        n=12,
                        k=5,
                    )
            box((0, -0.073, 0.687), (1.122, 0.127, 0.657), orange)
            disk((0, -0.152, 0.699), 0.273, 0.076, red)
            box((0, -0.19, 0.697), (0.421, 0.036, 0.126), white)
        if detail("Loop keeper, warning sign fasteners and cable fairlead"):
            for t in sides:
                bolt((t * 0.447, -0.154, 0.903), 0.038, F, gun)
        socket("Latch", (-2.784, 0, 1.668))


@group(
    "works",
    "aggregate_belt overhead_scrap_magnet salvage_shear ore_bucket_tip stamp_press mill_wheel traveling_pipe mine_cage wash_rotors cable_wrecking_ball",
)
def works(i, name):
    if i == 0:
        angle = 0.253
        length = 7.558
        conveyor((0, 0, 1.731), 2.712, length, angle)
        for s in sides:
            x = 1.21 * s
            for v in row(3, 3.272):
                h = 1.731 + v * tan(angle)
                box((x, v, h * 0.489), (0.239, 0.237, h), iron)
                box((x, v, 0.086), (0.598, 0.686, 0.188), gun)
                if v < 2:
                    beam((x, v, 0.267), (x, v + 3.189, h + 0.44), 0.158, gun)
            with at((x, 0, 1.731), (angle, 0, 0)):
                box((0, 0, 0.322), (0.114, length, 0.366), mustard)
                for u in row(4, 1.977):
                    box((s * 0.184, u, 0.173), (0.346, 0.171, 0.543), gun)
        box((0, 3.376, 2.348), (2.514, 0.322, 0.124), gun)
        cyl((1.031, 3.29, 2.792), 0.061, 0.498, gun)
        warning_lamp((1.031, 3.29, 2.972), orange, 0.129)
    elif i in (1, 4, 8):
        c = [None, mustard, None, None, red, None, None, None, aqua][i]
        w = [0, 6.742, 0, 0, 3.582, 0, 0, 0, 4.469][i]
        h = 5.621 if i == 1 else 4.714
        gantry(w, h, 2.843, c)
        if i == 1:
            with part("Trolley", (0, 0, h)):
                box((0, 0, h - 0.111), (1.277, 0.964, 0.813), orange)
                for t in sides:
                    for s in sides:
                        disk((t * 0.39, s * 0.47, h - 0.064), 0.186, 0.158, gun)
                with part("Sway", (0, 0, h - 0.483)):
                    for x, y in circle(3):
                        stick(
                            (0, 0, h - 0.384),
                            (x * 0.677, y * 0.677, 2.626),
                            0.037,
                            iron,
                        )
                    with part("Magnet", (0, 0, 2.453)):
                        cyl((0, 0, 2.688), 0.469, 0.471, iron)
                        cyl((0, 0, 2.356), 1.042, 0.497, mustard, n=24)
                        cyl((0, 0, 2.1), 1.064, 0.158, gun)
                        ring((0, 0, 2.018), 0.881, 0.053, chrome)
                        for j in range(12):
                            with at((0, 0, 2.361), (0, 0, j * T / 12)):
                                box(
                                    (1.043, 0, 0),
                                    (0.051, 0.193, 0.351),
                                    iron,
                                    0.014,
                                    (-0.32, 0, 0),
                                )
                        socket("Grab", (0, 0, 1.972))
            motion("Trolley", "x", [-2.372, 2.372], "slide")
            motion("Sway", "z", [-36, 36])
            motion("Magnet", "y")
        elif i == 4:
            box((0, 0, 0.332), (4.337, 3.086, 0.631), iron)
            box((0, 0, 0.738), (3.424, 2.74, 0.261), steel)
            box((0, 0, h - 0.401), (3.571, 1.941, 0.78), red)
            with part("Stamp", (0, 0, 2.968)):
                box((0, 0, 2.761), (3.278, 2.432, 0.72), gun)
                box((0, 0, 2.346), (2.976, 2.194, 0.197), steel)
                caution((0, -1.242, 2.767), 3.194, 0.436, orange, 8)
                for t in sides:
                    cyl((t * 1.053, 0, 4.178), 0.27, 2.512, chrome)
            for t in sides:
                cyl((t * 1.053, 0, 4.836), 0.487, 2.036, iron)
            motion("Stamp", "y", [-1.352, 0.487], "slide")
        else:
            for j, t in enumerate(sides):
                x = 1.819 * t
                key = "Brush" + str(j)
                with part(key, (x, 0, 2.082)):
                    cyl((x, 0, 2.197), 0.124, 4.421, gun)
                    for k in range(8):
                        z = 0.478 + k * 0.412
                        col = sky if k % 2 else marine
                        cyl((x, 0, z), 0.598, 0.426, col, n=14, r2=0.476)
                        for v in range(12):
                            with at((x, 0, z), (0, 0, (k * 0.121 + T * v / 12))):
                                box(
                                    (0.497, 0, 0),
                                    (0.449, 0.159, 0.336),
                                    col,
                                    0.039,
                                    (0, -0.245, 0.234),
                                )
                motion(key, "y")
            with part("TopBrush", (0, 0.725, 3.514)):
                cyl((0, 0.725, 3.514), 0.165, 5.462, steel, X)
                for j, v in enumerate(row(10, 0.361)):
                    cyl((v, 0.725, 3.514), 0.573, 0.348, sky if j % 2 else marine, X)
            motion("TopBrush", "x")
            for t in sides:
                box((t * 2.524, 0.536, 3.663), (0.266, 0.833, 1.027), gun)
    elif i == 2:
        box((0, 0, 0.248), (3.196, 3.461, 0.528), iron)
        for t in sides:
            x = t * 1.326
            girder((x, 0, 0.438), (x, 0, 3.213), 0.469, mustard)
            box((x, 0, 2.469), (0.513, 2.241, 1.838), orange)
            for u in row(2, 1.004):
                bearing((x, u, 2.441), 0.302, 0.748, gun)
        for j, v in enumerate(row(2, 1.004)):
            key = "Roll" + str(j)
            with part(key, (0, v, 2.441)):
                cyl((0, v, 2.441), 0.369, 2.657, gun, X)
                for u in row(5, 0.389):
                    teeth_wheel(
                        (u + 0.078 * (-1) ** j, v, 2.441), 0.558, 0.151, 7, steel
                    )
            motion(key, "x")
        for t in sides:
            box(
                (0, t * 1.239, 3.517),
                (2.832, 0.131, 0.916),
                orange,
                0.034,
                (-0.346 * t, 0, 0),
            )
        caution((0, -1.147, 1.821), 3.028, 0.399, mustard, 8)
        box((0, 0, 1.048), (2.723, 2.112, 0.947), gun)
        box((0, -1.092, 1.027), (2.209, 0.186, 0.604), ink)
    elif i == 3:
        for t in sides:
            x = t * 1.616
            box((x, 0, 0.219), (0.92, 3.248, 0.486), stone)
            for s in sides:
                beam((x, s * 1.214, 0.382), (x, 0, 2.466), 0.241, iron)
            bearing((x, 0, 2.381), 0.327, 0.501, gun)
            ram((x, 0.99, 0.521), (x, 0.305, 1.826), 0.123)
        with part("Skip", (0, 0, 2.381)):
            cyl((0, 0, 2.381), 0.187, 3.544, gun, X)
            box((0, 0, 1.542), (2.671, 1.714, 0.206), iron)
            for t in sides:
                box(
                    (0, t * 1.049, 2.479),
                    (2.699, 0.148, 2.084),
                    mustard,
                    0.043,
                    (-t * 0.241, 0, 0),
                )
                with at((t * 1.309, 0, 0), (0, 0, P / 2)):
                    poly(
                        [
                            (-0.843, 1.467),
                            (-1.327, 3.489),
                            (1.327, 3.489),
                            (0.843, 1.467),
                        ],
                        0,
                        0.143,
                        orange,
                        F,
                    )
                box((0, t * 1.314, 3.446), (2.964, 0.193, 0.177), gun)
                for s in sides:
                    beam(
                        (t * 1.388, 0.733 * s, 1.655),
                        (t * 1.388, s * 1.203, 3.416),
                        0.1,
                        cherry,
                    )
            for u in row(3, 0.757):
                stone_piece(
                    (u, 0, 3.232), (0.549, 1.231, 0.451), basalt, s=round(62 * u)
                )
            socket("Spill", (0, -1.298, 3.51))
        motion("Skip", "x", [0, 116])
    elif i == 5:
        for t in sides:
            x = t * 1.316
            for s in sides:
                beam((x, s * 1.064, 0), (x, 0, 2.783), 0.214, wood)
            box((x, 0, 0.123), (0.436, 2.773, 0.224), stone)
            bearing((x, 0, 2.698), 0.329, 0.662)
        with part("Runner", (0, 0, 2.693)):
            cyl((0, 0, 2.693), 0.23, 3.527, bark, X)
            for t in sides:
                for u in (1.713, 2.18):
                    ring((t * 0.687, 0, 2.693), u, 0.126, bark, X, n=24, k=6)
                for y, z in circle(8):
                    beam(
                        (t * 0.692, 0, 2.693),
                        (t * 0.692, 2.246 * y, 2.693 + 2.246 * z),
                        0.171,
                        oak,
                    )
            for j in range(16):
                with at((0, 0, 2.693), (j * T / 16, 0, 0)):
                    box((0, 0, 2.161), (1.902, 0.152, 0.684), honey)
                    box((0, 0.148, 2.401), (1.886, 0.392, 0.134), wood)
            teeth_wheel((1.891, 0, 2.693), 0.842, 0.222, 13, copper)
        motion("Runner", "x")
    elif i == 6:
        for t in sides:
            box((0, t * 1.626, 0.109), (7.792, 0.418, 0.261), gun)
            for s in sides:
                box((s * 3.719, t * 1.622, 0.639), (0.282, 0.729, 1.323), orange)
        with part("Dolly", O):
            for t in sides:
                for s in sides:
                    disk((t * 0.881, s * 1.618, 0.472), 0.281, 0.314, rubber)
                    disk((t * 0.881, s * 1.756, 0.472), 0.191, 0.126, steel)
            box((0, 0, 0.721), (2.918, 3.672, 0.267), iron)
            for t in sides:
                for u in row(2, 2.131):
                    box(
                        (t * 1.092, u, 0.962),
                        (0.441, 0.539, 0.357),
                        mustard,
                        0.086,
                        (0, 0.551 * t, 0),
                    )
            with part("Pipe", (0, 0, 1.894)):
                lathe(
                    (0, 0, 1.894),
                    [
                        (1.03, -2.479),
                        (1.073, -2.348),
                        (1.073, 2.348),
                        (1.03, 2.479),
                        (0.796, 2.479),
                        (0.796, -2.479),
                    ],
                    stone,
                    24,
                    Y,
                    closed=True,
                )
                for v in row(2, 3.52):
                    ring((0, v, 1.894), 1.074, 0.061, iron, Y)
        motion("Dolly", "x", [-2.176, 2.176], "slide")
        motion("Pipe", "z")
        if detail("Paired rail end stops and control lever"):
            box((3.715, -1.631, 1.478), (0.316, 0.363, 0.412), gun)
            disk((3.715, -1.827, 1.487), 0.123, 0.064, red)
    elif i == 7:
        for t in sides:
            x = t * 2.048
            trellis((x, 0, 0), (x, 0, 7.845), 1.173, iron, 8, True)
            box((x, 0, 0.164), (1.819, 2.331, 0.337), stone)
            cyl((x * 0.681, 0, 3.859), 0.091, 7.812, steel)
        girder((-2.787, 0, 7.771), (2.787, 0, 7.771), 0.652, mustard)
        bearing((0, 0, 7.853), 0.746, 0.528)
        with part("Cage", (0, 0, 0.271)):
            box((0, 0, 0.271), (2.803, 2.687, 0.231), gun)
            box((0, 0, 3.136), (2.791, 2.649, 0.202), mustard)
            for t in sides:
                for s in sides:
                    box((t * 1.311, s * 1.193, 1.698), (0.166, 0.166, 2.681), iron)
                for u in row(6, 0.352):
                    cyl((1.313 * t, u, 1.728), 0.032, 2.633, steel)
                box((t * 1.311, 0, 1.532), (0.158, 2.504, 0.147), mustard)
            with part("Gate", (0, -1.286, 0.411)):
                for v in row(7, 0.449):
                    box((v, -1.286, 0.934), (0.067, 0.097, 1.117), steel)
                caution((0, -1.286, 1.447), 2.681, 0.188)
            socket("Deck", (0, 0, 0.387))
            for t in sides:
                stick((t * 1.033, 0, 3.229), (0, 0, 3.727), 0.061, gun)
            socket("Cable", (0, 0, 3.711))
        motion("Cage", "y", [0, 3.168], "slide")
        motion("Gate", "x", [0, 90])
        socket("Sheave", (0, 0, 7.462))
        with part("LiftCable", (0, 0, 7.462)):
            cyl((0, 0, 5.584), 0.034, 3.785, iron)
        note(tethers=[dict(part="LiftCable", end="Cable", length=3.751)])
    else:
        box((0, 0, 0.284), (3.231, 3.447, 0.534), iron)
        cyl((0, 0, 0.614), 1.474, 0.483, mustard)
        with part("Slew", (0, 0, 0.738)):
            plant_seat((0.533, 0.226, 0.758), 1.357, 1.702, 1.93, orange)
            start = (-0.746, -0.387, 1.009)
            tip = (-0.746, -4.527, 5.673)
            trellis(start, tip, 0.791, mustard, 9, True)
            box((-0.437, 0.941, 1.311), (1.448, 1.11, 0.981), gun)
            winch((-0.667, 0.781, 1.982), 0.961, 0.271)
            bearing(tip, 0.381, 1.107)
            stick((-0.668, 0.754, 2.188), (-0.746, -4.511, 5.966), 0.048, iron)
            with part("Pendulum", tip):
                for j in range(13):
                    with at((-0.746, -4.534, 5.617 - 0.263 * j), scale=(1, 1, 1.473)):
                        ring(O, 0.138, 0.039, gun, X if j % 2 else F, n=10, k=5)
                ell((-0.746, -4.541, 1.581), 0.871, iron, n=20)
                cyl((-0.746, -4.541, 2.354), 0.277, 0.248, steel)
                ring((-0.746, -4.541, 1.573), 0.853, 0.053, mustard, n=20)
        motion("Slew", "y")
        motion("Pendulum", "x", [-32, 61])


from kits.nature import log as timber, flakes, crystal
from kits.cargo import fruit, barrel


def spill(p, rx, ry, c, height, seed, steps=31):
    with at(p):
        vs = []
        for j, (x, y) in enumerate(circle(steps)):
            a = j * T / steps
            f = (
                1
                + 0.138 * sin(4 * a + seed)
                + 0.163 * cos(3 * a - seed * 0.371)
                + 0.061 * cos(8 * a + seed * 0.311)
            )
            vs.append((x * rx * f, y * ry * f))
        poly(vs, 0, height, c)


@group(
    "landslide",
    "quarry_rolling_stone blown_over_oak log_chute pothole_run apple_cart_spill canyon_rockfall bale_train washboard_ruts storm_power_line dust_devil",
)
def landslide(i, name):
    r = rng()
    if i == 0:
        with part("Roll", (0, 0, 1.248)):
            stone_piece(
                (0, 0, 1.248),
                (1.261, 1.108, 1.208),
                basalt,
                6,
                0.843,
                hard=True,
                lobe=0.271,
            )
            stone_piece(
                (0.483, 0.218, 1.674), (0.842, 0.803, 0.721), stone, 3, 0.712, hard=True
            )
            for t in sides:
                stone_piece(
                    (0.479 * t, -0.668, 1.071),
                    (0.571, 0.46, 0.64),
                    gray,
                    t,
                    0.705,
                    hard=True,
                )
            if detail("Fresh break face and fine copper vein at the fracture"):
                for j in range(5):
                    stone_piece(
                        (0.649 - 0.186 * j, -0.423 + 0.211 * j, 1.898 + 0.127 * j),
                        (0.249, 0.263, 0.221),
                        copper,
                        j,
                        0.629,
                        hard=True,
                    )
                stone_piece(
                    (-0.524, 0.824, 1.124),
                    (0.448, 0.429, 0.561),
                    gun,
                    2,
                    0.619,
                    hard=True,
                )
        motion("Roll", "x")
    elif i == 1:
        with part("FallenTrunk", (-2.781, 0, 0.74)):
            taper_curve(
                [
                    (-2.849, 0, 0.72),
                    (-1.27, 0.106, 0.412),
                    (0.725, -0.172, 0.502),
                    (2.103, -0.114, 0.794),
                    (3.619, 0.116, 0.614),
                ],
                [0.504, 0.388, 0.294, 0.201, 0.093],
                wood,
            )
            for j, (y, z) in enumerate(circle(8)):
                limb(
                    (-2.672, 0.041, 0.656),
                    (-3.631 - 0.163 * j % 1, y * 1.041, 0.789 + z * 0.924),
                    0.213,
                    0.067,
                    wood,
                    (-0.307, 0.016, 0.165),
                    8,
                )
                if j % 2 == 0:
                    stone_piece(
                        (-3.142, 0.65 * y, 0.763 + z * 0.586),
                        (0.477, 0.611, 0.514),
                        soil,
                        j,
                    )
            for j in range(5):
                x = 0.234 + 0.581 * j
                p = (x + 1.222, 1.093 * (-1) ** j, 0.829 + 0.323 * (j % 3))
                limb((x, 0, 0.572), p, 0.175, 0.069, bark, (0.423, 0, 0.18), 8)
                crown(
                    p, (1.039, 0.759, 0.81), [leaf, meadow, fern, lime, leaf][j], 4, j
                )
        note(ground=0)
    elif i == 2:
        for t in sides:
            x = t * 1.741
            box((x, 0.126, 0.426), (0.341, 4.119, 0.417), bark, 0.03, (0.176, 0, 0))
            for u in (-1.156, 1.293):
                h = 0.317 + 0.17 * u
                box((x, u, h * 0.47), (0.611, 0.451, h + 0.189), stone)
            with part("Stop" + str(int(t > 0)), (x, -1.206, 0.374)):
                box((x, -1.206, 0.703), (0.239, 0.291, 1.073), orange)
                bearing((x, -1.206, 0.377), 0.186, 0.468)
        for j in range(3):
            y = -0.537 + j * 0.96
            z = 1.011 + 0.168 * y
            with part("Log" + str(j), (0, y, z)):
                timber(
                    (-2.331, y, z),
                    4.511 - 0.164 * j,
                    0.445,
                    [wood, bark, nut][j],
                    (0, P / 2, 0),
                    markings=1,
                )
            motion("Log" + str(j), "x")
        for j in range(2):
            motion("Stop" + str(j), "x", [0, 87])
    elif i == 3:
        lane = Route(9)
        lane.base()
        lane.mounts()
        for j, (x, y, f) in enumerate(
            [
                (-1.22, -2.44, 0.963),
                (1.58, -1.438, 1.141),
                (-0.846, 0.756, 0.682),
                (1.083, 2.143, 1.334),
            ]
        ):
            with at((x, y, 0.018), (0, 0, 0.371 * j), f):
                spill(O, 0.826, 0.591, "3b3745", 0.039, j)
                spill((0, 0, 0.022), 0.529, 0.348, soil, 0.034, j)
                spill((0, 0, 0.038), 0.464, 0.294, "7e929b", 0.016, j)
                if detail("Spalled road edges, muddy water level and broken asphalt"):
                    for k in range(10):
                        u = cos(k * 0.673)
                        v = sin(k * 0.673)
                        stone_piece(
                            (0.816 * u, 0.591 * v, 0.048),
                            (0.146, 0.123, 0.069),
                            slate,
                            k,
                            0.663,
                            hard=True,
                        )
                    for k in range(3):
                        box(
                            (0.133 * k - 0.213, 0.063 * k, 0.048),
                            (0.088 + 0.047 * k, 0.042, 0.008),
                            fog,
                            0.003,
                            (0, 0, 0.184),
                        )
    elif i == 4:
        with at((-1.363, 0.073, 0.723), (0, 1.044, -0.354)):
            case(O, (1.171, 1.572, 0.607), honey, False, False)
            for t in sides:
                p = (t * 0.687, 0.276, -0.358)
                spoked(p, 0.391, 0.047, wood, 11, "Wheel" + str(int(t > 0)))
                stick((t * 0.433, 0.659, -0.228), (t * 0.413, 1.86, -0.136), 0.061, oak)
            cyl((0, 0.276, -0.358), 0.072, 1.441, iron, X)
        for j in range(27):
            x = -0.653 + (j % 6) * 0.486 + r.uniform(-0.102, 0.139)
            y = (j // 6) * 0.496 - 0.871 + r.uniform(-0.171, 0.097)
            v = r.uniform(0.123, 0.171)
            fruit((x, y, v * 0.907), v, [red, leaf, gold, red, cherry][j % 5])
        note(ground=0)
    elif i == 5:
        for j in range(16):
            x = -2.743 + 0.723 * (j % 8) + r.uniform(-0.321, 0.167)
            a = 1.151 - 0.119 * (x + 2.621) + r.uniform(-0.23, 0.223)
            y = (j // 8) * 1.203 - 0.621 + r.uniform(-0.311, 0.306)
            stone_piece(
                (x, y, a * 0.341),
                (a * 1.147, a, a * 0.94),
                [clay, wood, honey, "b35b3a"][j % 4],
                j,
                0.567,
                (0.082 * j, -0.327, j * 0.891),
                True,
            )
        stone_piece(
            (-1.451, 0.148, 1.093),
            (1.067, 0.827, 1.246),
            clay,
            4,
            0.587,
            (0.124, 0.338, 0.263),
            True,
        )
        if detail("Loose shale, bent detour marker and sand wedges"):
            flakes((-0.041, -0.118, 0.042), (3.522, 1.623, 0.836), oak, 17)
            with at((0.469, -0.486, 0.256), (0, 0.431, 0)):
                box((0, 0, 0.533), (0.098, 0.164, 1.191), wood)
                box((0, -0.097, 1.021), (1.003, 0.115, 0.48), gold)
                arrow((0, -0.165, 1.021), 0.721, iron)
        note(ground=0)
    elif i == 6:
        for j, (x, y, a) in enumerate(
            [
                (-1.751, 0.247, 0.481),
                (-0.466, 0.017, -0.082),
                (0.778, 0.134, -0.176),
                (1.881, -1.27, 0.656),
            ]
        ):
            p = (x, y, 0.663)
            with part("Bale" + str(j), p), at(p, (0, 0, a)):
                cyl(O, 0.658, 1.181, honey, X, b=0.093, n=20)
                for u in row(2, 0.726):
                    cyl((u, 0, 0), 0.665, 0.091, cream, X, n=20)
                if detail("Cut straw spiral, paired bindings and loose stalks"):
                    for t in sides:
                        tube(
                            [
                                (
                                    t * 0.593,
                                    cos(k * 0.453) * (0.061 + 0.01 * k),
                                    sin(k * 0.453) * (0.061 + 0.01 * k),
                                )
                                for k in range(48)
                            ],
                            0.021,
                            sand,
                            n=5,
                        )
                    for k in range(7):
                        a = k * 2.392
                        stick(
                            (0.236 * cos(5 * a), 0.603 * cos(a), 0.603 * sin(a)),
                            (
                                0.27 * cos(5 * a),
                                0.709 * cos(a) + 0.114 * sin(a),
                                0.715 * sin(a),
                            ),
                            0.015,
                            sand,
                            n=5,
                        )
        note(ground=0)
    elif i == 7:
        lane = Route(8)
        lane.base(soil, dirt, mark=False)
        lane.mounts()
        for t in sides:
            for u in (0.697, 2.263):
                for j in range(4):
                    y = j * 1.797 - 2.682
                    pill(
                        (t * u, y, 0.016),
                        (0.291, 1.153, 0.052),
                        tone(bark, 1 + 0.022 * j),
                        seed=j,
                    )
                    if detail(
                        "Slick brown wheel grooves, raised clods, tire ridges and pools"
                    ):
                        ell((t * u, y, 0.064), (0.157, 0.772, 0.023), "997358")
                        for k in range(4):
                            box(
                                (t * u, y - 0.641 + 0.38 * k, 0.079),
                                (0.364, 0.112, 0.104),
                                soil,
                                0.038,
                                (0.109, 0, 0.301 * t),
                            )
            for j in range(10):
                pill(
                    (1.457 * t, j * 0.762 - 3.56, 0.038),
                    (0.483, 0.297, 0.199 + 0.086 * sin(j * 4.31)),
                    dirt,
                    seed=j,
                )
    elif i == 8:
        with at((-2.816, 0, 0), (0, 1.281, 0.123)):
            cyl((0, 0, 2.966), 0.191, 5.912, wood, r2=0.124)
            for j, z in enumerate((4.971, 5.666)):
                box((0, 0, z), (0.185, 2.281, 0.162), bark)
                for v in row(3, 0.894):
                    cyl((0, v, z + 0.186), 0.091, 0.316, teal)
                    for a in (0.127, 0.237):
                        cyl((0, v, z + a), 0.124, 0.053, cream)
                    if detail("Glazed insulators, line hangers and a broken crossbar"):
                        bolt((0.099, v, z), 0.046, X, iron)
        for t in sides:
            tip = V((-2.816, 0, 0)) + mat((0, 1.281, 0.123)) @ V((0, t * 0.894, 5.98))
            tube(
                [
                    tip,
                    tip + V((0.071, 0.228 * t, -0.193)),
                    (2.229, 0.711 + 1.189 * t, 0.651),
                    (1.062, 1.201 * t, 0.169),
                    (-0.438, 1.371 * t, 0.044),
                    (-2.423, 1.6 * t, 0.034),
                ],
                0.032,
                iron,
            )
        for j in range(6):
            a = j * 1.11
            stick(
                (-2.946, 0.117 * sin(a), 0.024),
                (-2.866 + 0.191 * cos(a), 0.234 * sin(a), 0.533 + 0.212 * cos(a)),
                0.119,
                wood,
                0.021,
            )
        note(ground=0)
    else:
        with part("Vortex", (0, 0, 1.481)):
            for j in range(4):
                pts = []
                rs = []
                for k in range(22):
                    f = k / 21
                    a = f * T * 1.636 + j * 1.571
                    u = 0.297 + 1.161 * f + 0.104 * sin(a * 1.384)
                    pts.append(
                        (
                            0.347 * f + u * cos(a),
                            u * sin(a),
                            0.131 + 2.731 * f + 0.256 * sin(0.75 * a),
                        )
                    )
                    rs.append(0.013 + 0.114 * sin(P * f) ** 0.691)
                tube(pts, rs, [honey, dirt, sand, cream][j], n=7)
            if detail("Newspapers, dry grass, stones and lifted loose leaves"):
                for j in range(21):
                    f = j / 21
                    u = 0.617 + f * 1.331
                    a = j * 2.399
                    p = (u * cos(a), u * sin(a), 0.092 + 2.496 * f)
                    if j % 5 == 0:
                        with at(p, (0.713, -0.48, a)):
                            box(O, (0.269, 0.359, 0.014), ivory)
                            for y in row(3, 0.061):
                                box((0, y, 0.009), (0.186, 0.021, 0.007), bark, 0)
                    else:
                        leafbud(
                            p, 0.213, [oak, lime, leaf][j % 3], (a * 0.731, -0.19, a)
                        )
        motion("Vortex", "y")


from kits.cargo import skiff


@group(
    "seasonal",
    "tidal_lock burst_water_main fishing_net_boom bell_buoy swamped_dinghy avalanche_barrier rotary_snow_cutter runaway_snowball overhanging_cornice cracked_ice_crossing",
)
def season(i, name):
    if i == 0:
        for t in sides:
            x = 3.287 * t
            block_foot(x, 0, -2.747, 5.516, 1.008, stone)
            warning_lamp((x, 0, 2.744), green if t > 0 else red, 0.188)
            hinge = t * 2.981
            cyl((hinge, -0.376, 0.122), 0.167, 4.416, gun)
            key = "Sluice" + str(int(t > 0))
            with part(key, (hinge, -0.376, 0)):
                for u in row(10, 0.284):
                    box((t * 1.523 + u, -0.468, -0.179), (0.268, 0.289, 4.064), wood)
                for z in row(4, 1.232):
                    box((t * 1.519, -0.636, z - 0.115), (2.937, 0.151, 0.216), gun)
                    for u in row(5, 0.606):
                        bolt((t * 1.523 + u, -0.733, z - 0.099), 0.057, F, steel)
                beam(
                    (t * 0.222, -0.712, 1.692), (t * 2.777, -0.721, -1.928), 0.146, iron
                )
                box((t * 1.482, -0.493, 1.899), (2.904, 0.851, 0.129), honey)
                safety_rail((t * 1.494, -0.248, 1.957), 2.836, 0.706, gun)
                warning_lamp((t * 0.166, -0.696, 1.948), orange, 0.143)
            motion(key, "y", [-83, 0] if t < 0 else [0, 83])
        note(ground=0, waterline=0)
    elif i == 1:
        spill((0, 0, 0.003), 2.154, 1.331, "6cacc8", 0.024, 2)
        cyl((0, 0, 0.193), 0.609, 0.376, iron)
        for j in range(8):
            a = j * T / 8
            bolt((0.5 * cos(a), 0.5 * sin(a), 0.371), 0.062, Z, steel)
        with part("Fountain", (0, 0, 0.397)):
            for j in range(6):
                a = j * T / 6
                v = V((cos(a), sin(a), 0))
                path = [
                    V((0, 0, 0.279)) + v * 0.097,
                    V((0, 0, 1.178)) + v * 0.307,
                    V((0, 0, 1.922 + 0.388 * sin(j))) + v * 0.657,
                    V((0, 0, 1.531 + 0.413 * sin(j))) + v * 1.177,
                ]
                taper_curve(
                    path, [0.201, 0.173, 0.118, 0.042], sky if j % 2 else aqua, 10, 4
                )
                if detail("Whitewater crests, brass flange and hanging beads of spray"):
                    for k in range(4):
                        ell(
                            path[-1]
                            + v * (0.081 + 0.128 * k)
                            - V((0, 0, 0.162 + 0.29 * k)),
                            (0.067, 0.067, 0.112),
                            ice,
                        )
            for j in range(8):
                ell(
                    (
                        0.33 * cos(j * 2.39),
                        0.33 * sin(j * 2.39),
                        0.593 + 0.113 * sin(j),
                    ),
                    (0.213, 0.184, 0.274),
                    ice,
                )
        note(ground=0)
    elif i == 2:

        def netp(x, q):
            return (
                x,
                0.221 * cos(1.791 * x),
                0.089 + 0.143 * sin(x * 2.713) - q * (1.486 - 0.09 * x * x),
            )

        for j, v in enumerate(row(15, 0.391)):
            p = netp(v, 0)
            ell(p, (0.166, 0.129, 0.143), orange if j % 3 else cream)
            stick(p, netp(v, 1), 0.014, green, n=5)
            if j % 2 == 0:
                cyl(netp(v, 1), 0.084, 0.119, iron)
        for q in range(5):
            tube(
                [netp(v, q / 4) for v in row(15, 0.391)],
                0.024 if q == 0 else 0.014,
                pine,
                n=5,
            )
        if detail("Knotted green netting, orange floats and end barrel hoops"):
            for t in sides:
                p = (t * 2.963, 0.031, 0.021)
                barrel((p[0], p[1], -0.443), wood, 0.336, 0.864)
                stick((p[0], p[1], 0.202), netp(t * 2.737, 0), 0.046, wood)
                ring((p[0], p[1], 0.459), 0.109, 0.024, iron, F)
        note(ground=0, waterline=0)
    elif i == 3:
        lathe(
            O,
            [
                (0.328, -0.749),
                (0.914, -0.286),
                (1.089, -0.074),
                (1.049, 0.161),
                (0.801, 0.486),
            ],
            red,
            24,
        )
        ring((0, 0, 0.026), 1.079, 0.099, ivory, n=24)
        for x, y in circle(4):
            stick(
                (x * 0.652, y * 0.652, 0.454), (x * 0.306, y * 0.306, 2.264), 0.069, red
            )
        cyl((0, 0, 2.241), 0.536, 0.146, red)
        warning_lamp((0, 0, 2.309), red, 0.236)
        with part("Bell", (0, 0, 2.141)):
            cyl((0, 0, 2.041), 0.061, 0.371, iron)
            lathe(
                O,
                [
                    (0.382, 1.325),
                    (0.431, 1.306),
                    (0.441, 1.385),
                    (0.323, 1.546),
                    (0.269, 1.887),
                    (0.182, 1.947),
                ],
                brass,
            )
            ell((0, 0, 1.312), 0.114, gun)
        motion("Bell", "x", [-26, 26])
        note(ground=0, waterline=0)
    elif i == 4:
        with at((0, 0, -0.351), (0.189, 0.346, 0.635)):
            skiff(O, 3.724, teal, False)
            for v in row(3, 0.933):
                box((0, v, 0.531), (1.162, 0.284, 0.123), oak)
            box((0, 0.097, 0.149), (0.679, 2.726, 0.087), wood)
            if detail("Oarlock, fouled mooring rope and faded plank patches"):
                rope_heap((-0.14, 0.119, 0.614), 0.293)
                stick((-0.369, -0.967, 0.693), (0.763, 1.553, 0.641), 0.037, honey)
                box(
                    (0.694, 1.471, 0.667),
                    (0.239, 0.602, 0.086),
                    honey,
                    0.039,
                    (0, 0, -0.412),
                )
        with at((1.339, -0.826, 0.037), (P / 2, 0, 0.684)):
            lifering(O, 0.384)
        for u in row(3, 0.211):
            arc((0.121, 0, 0.024), 1.976 + u, 0.023, ice, -0.751, 0.121, Z)
        note(ground=0, waterline=0)
    elif i == 5:
        for t in sides:
            x = t * 3.243
            block_foot(x, 0, -0.121, 4.267, 0.668, gun)
            for z in row(5, 0.703):
                box((x, 0, z + 2.316), (0.681, 0.683, 0.326), orange)
            warning_lamp((x, 0, 4.152), red, 0.173)
        with part("SnowNet", (0, -0.339, 3.788)):
            for j in range(6):
                box((0, -0.367, 3.559 - 0.621 * j), (6.768, 0.189, 0.389), wood)
            for x in row(7, 1.039):
                box((x, -0.484, 2.031), (0.174, 0.139, 3.536), gun)
            for t in sides:
                beam((0, -0.573, 0.421), (t * 3.149, -0.574, 3.608), 0.142, steel)
            caution((0, -0.638, 2.352), 2.976, 0.497, orange, 7)
            for j, x in enumerate(row(8, 0.813)):
                pill(
                    (x, -0.429, 3.79),
                    (0.753, 0.314, 0.161 + 0.078 * cos(j * 4.23)),
                    winter,
                    seed=j,
                )
        motion("SnowNet", "x", [-80, 0])
    elif i == 6:
        box((0, 0, 1.151), (3.364, 0.674, 2.289), orange, 0.226, k=3)
        for t in sides:
            for v in row(2, 1.586):
                box((t * 1.407, v * 0.414, 0.547), (0.392, 0.832, 0.982), iron)
            box((t * 1.384, -0.376, 1.316), (0.396, 0.642, 1.689), mustard)
            warning_lamp((t * 1.369, -0.383, 2.144), orange)
        cyl((0, -0.342, 1.171), 1.167, 0.457, gun, Y, n=22)
        cyl((0, -0.586, 1.171), 1.029, 0.104, iron, Y)
        with part("Cutter", (0, -0.628, 1.167)):
            for j in range(6):
                with at((0, -0.709, 1.17), (0, j * T / 6, 0)):
                    poly(
                        [
                            (-0.109, 0),
                            (0.128, 0),
                            (0.456, 0.616),
                            (0.355, 0.93),
                            (0.049, 1.021),
                            (0.126, 0.738),
                        ],
                        0,
                        0.153,
                        orange,
                        F,
                    )
                    box(
                        (0.199, -0.088, 0.876),
                        (0.336, 0.099, 0.136),
                        steel,
                        0.023,
                        (0, -0.264, 0),
                    )
            disk((0, -0.796, 1.163), 0.291, 0.288, gun)
            disk((0, -0.947, 1.163), 0.168, 0.098, chrome)
        tube(
            [
                (0, 0.081, 1.935),
                (0, 0.081, 2.763),
                (0.388, 0.081, 3.144),
                (1.208, 0.081, 3.238),
            ],
            0.342,
            orange,
        )
        cyl((1.224, 0.081, 3.242), 0.391, 0.164, gun, X)
        cyl((1.312, 0.081, 3.241), 0.302, 0.027, ink, X)
        motion("Cutter", "z")
    elif i == 7:
        with part("Snowball", (0, 0, 1.39)):
            pill(
                (0, 0, 1.403),
                (1.441, 1.479, 1.389),
                winter,
                lobe=0.039,
                seed=2,
                n=21,
                m=13,
                q=1,
            )
            for j in range(7):
                a = j * T / 7
                v = cos(4.236 * j)
                pill(
                    (1.279 * cos(a), 1.289 * sin(a), 1.421 + 0.581 * v),
                    (0.326, 0.323, 0.282),
                    white,
                    seed=j,
                )
            if detail("Embedded ski tips, loose scarf tail and coal buttons"):
                for j, x in enumerate((-0.566, 0.077)):
                    with at((x, -0.421, 2.62), (-0.211, 0.309 - 0.565 * j, -0.143)):
                        box((0, 0, 0.333), (0.207, 0.083, 1.111), red, 0.041)
                        box(
                            (0, -0.066, 0.854),
                            (0.209, 0.186, 0.27),
                            cherry,
                            0.049,
                            (0.54, 0, 0),
                        )
                        box((0, 0, 0.527), (0.213, 0.097, 0.134), white)
                for u in (-0.37, 0.173, 0.657):
                    ell((u, -1.372, 1.319 - 0.245 * u), (0.153, 0.126, 0.128), iron)
                with at((0.963, -0.841, 2.02), scale=(1, 1, 0.507)):
                    tube(
                        [
                            (0, 0, 0),
                            (0.441, 0.272, -0.181),
                            (0.763, 0.884, -0.151),
                            (1.048, 1.082, 0.591),
                        ],
                        0.156,
                        red,
                    )
                for u in row(4, 0.058):
                    stick(
                        (1.952 + u, 0.238, 2.283),
                        (2.088 + u, 0.296, 2.492),
                        0.024,
                        cherry,
                        n=6,
                    )
                ell((0.956, -0.71, 1.923), (0.226, 0.219, 0.223), red)
        motion("Snowball", "x")
    elif i == 8:
        for j, x in enumerate(row(7, 1.022)):
            high = 0.88 + 0.267 * sin(j)
            stone_piece((x, 0.27, 0.964), (0.971, 1.148, high), ice, j)
            pill((x, -0.067, 1.373), (0.961, 1.472, 0.541), winter, seed=j)
            if j % 2 == 1:
                stone_piece(
                    (x, -0.264, 0.54), (0.911, 1.134, 0.491), "8eb6d7", j, hard=True
                )
        with part("Lip", (0, -0.567, 1.353)):
            for j, x in enumerate(row(10, 0.671)):
                pill((x, -1.107, 1.306), (0.684, 0.783, 0.354), white, seed=j)
                crystal(
                    (x, -1.349, 1.301),
                    0.206,
                    0.72 + 0.391 * sin(j * 4.311),
                    ice,
                    (P, 0.157, 0),
                )
        motion("Lip", "x", [0, 74])
    else:
        lane = Route(9.41)
        lane.mounts()
        lane.base("75acd0", ice, mark=False)
        lane.strip(0, 5.937, 0.029, 0.048, "6a9eb7")
        for j in range(9):
            with part("Floater" + str(j), (0, j - 4, 0.039)):
                y = j - 4
                poly(
                    [
                        (-2.91, y - 0.472),
                        (-1.441, y - 0.394),
                        (0.616, y - 0.521),
                        (2.916, y - 0.397),
                        (2.942, y + 0.531),
                        (0.616, y + 0.418),
                        (-1.442, y + 0.559),
                        (-2.957, y + 0.464),
                    ],
                    0.031,
                    0.104,
                    ["b9e9f3", "cdebf9", ice][j % 3],
                )
                if detail(
                    "Splayed cracks, short reflection streaks and silver ice chips"
                ):
                    x = 2.661 * (-1) ** j
                    tube(
                        [
                            (x, y - 0.407, 0.088),
                            (0.764 * x, y - 0.119, 0.089),
                            (0.629 * x, y - 0.146, 0.087),
                            (0.311 * x, y + 0.289, 0.086),
                        ],
                        0.023,
                        sky,
                    )
                    for t in sides:
                        box(
                            (1.451 * t, y, 0.087),
                            (0.577, 0.049, 0.016),
                            white,
                            0.006,
                            (0, 0, 0.338),
                        )
            motion("Floater" + str(j), "x", [-13, 13])
        for t in sides:
            for j in range(6):
                stone_piece(
                    (3.144 * t, j * 1.491 - 3.791, 0.052),
                    (0.402, 0.796, 0.257),
                    winter,
                    j,
                )


@group(
    "experiments",
    "popcorn_cannon carnival_sweep candy_mallet pinball_bumper runaway_doughnut spring_launch_pad polarity_bar crosswind_fan flux_arch solar_mirror",
)
def experiments(i, name):
    if i == 0:
        for t in sides:
            x = t * 0.783
            box((x, 0, 0.556), (0.177, 1.822, 0.778), teal, 0.071)
            spoked(
                (x * 1.176, 0, 0.476), 0.476, 0.082, gold, 11, "Cart" + str(int(t > 0))
            )
            bearing((x, 0.067, 1.162), 0.227, 0.377)
            box((x, 0, 0.881), (0.182, 0.794, 0.873), teal)
        cyl((0, 0, 0.476), 0.097, 1.919, iron, X)
        with part("Barrel", (0, 0.044, 1.167)), at((0, 0.044, 1.167), (0.548, 0, 0)):
            lathe(
                O,
                [
                    (0.493, -0.942),
                    (0.681, -0.411),
                    (0.673, 0.244),
                    (0.589, 0.866),
                    (0.781, 1.727),
                    (0.786, 1.914),
                    (0.617, 1.914),
                    (0.477, 1.442),
                ],
                red,
                20,
                Z,
            )
            for z, r in [(-0.427, 0.684), (0.719, 0.609), (1.791, 0.794)]:
                cyl((0, 0, z), r + 0.024, 0.156, gold)
            cyl((0, 0, 1.887), 0.611, 0.037, ink)
            for x, y in circle(8):
                with at((x * 0.677, y * 0.677, 0.081), (0, 0, atan2(y, x) + P * 0.5)):
                    star(O, 0.216, ivory)
            socket("Pop", (0, 0, 1.988))
            if detail("Striped paper cone, popcorn kernels and brass lip"):
                for j in range(6):
                    a = j * T / 6
                    with at(
                        (0.344 * cos(a), 0.344 * sin(a), 1.868 + 0.077 * sin(j * 3.87))
                    ):
                        for x, y in circle(3):
                            ell(
                                (0.069 * x, 0.069 * y, 0.116),
                                (0.121, 0.143, 0.149),
                                cream if j % 3 == 0 else white,
                            )
        motion("Barrel", "x", [-26, 31])
    elif i == 1:
        cyl((0, 0, 0.212), 1.192, 0.534, teal)
        cyl((0, 0, 0.614), 0.791, 0.632, cream)
        with part("Sweep", (0, 0, 0.832)):
            cyl((0, 0, 1.164), 0.746, 1.152, red, b=0.237, n=20)
            for j in range(3):
                with at(rot=(0, 0, j * T / 3)):
                    cyl((2.21, 0, 1.108), 0.132, 4.031, iron, X)
                    cyl(
                        (2.622, 0, 1.108),
                        0.352,
                        3.279,
                        [gold, sky, lime][j],
                        X,
                        b=0.173,
                    )
                    ell((4.241, 0, 1.108), 0.44, [red, blue, green][j])
                    for u in row(4, 0.747):
                        cyl((2.578 + u, 0, 1.108), 0.363, 0.189, ivory, X)
            if detail("Crown lights, bell top and padded struts"):
                for x, y in circle(6):
                    ell((0.51 * x, 0.51 * y, 1.703), 0.091, lamp)
                ell((0, 0, 1.747), (0.337, 0.337, 0.289), gold)
        motion("Sweep", "y")
    elif i == 2:
        gantry(6.051, 5.574, 2.382, red)
        bearing((0, -0.181, 5.218), 0.639, 1.276, gun, Y)
        with part("Mallet", (0, -0.734, 5.221)):
            cyl((0, -0.763, 3.297), 0.196, 4.122, honey)
            for u in row(4, 0.528):
                cyl((0, -0.763, 3.386 + u), 0.202, 0.154, red)
            cyl((0, -0.763, 1.207), 0.791, 2.156, rose, X, 0.146, 22)
            for t in sides:
                cyl((0.923 * t, -0.763, 1.207), 0.842, 0.413, red, X, 0.141)
                cyl((1.114 * t, -0.763, 1.207), 0.502, 0.121, cream, X)
                star((1.184 * t, -0.763, 1.207), 0.412, gold, 0.063, axis=X)
            disk((0, -1.537, 1.184), 0.476, 0.203, ivory)
            star((0, -1.663, 1.184), 0.395, rose)
        motion("Mallet", "z", [-37, 37])
    elif i == 3:
        cyl((0, 0, 0.136), 1.341, 0.262, iron, n=28)
        cyl((0, 0, 0.457), 0.783, 0.674, marine)
        ring((0, 0, 0.424), 1.02, 0.141, gilt)
        with part("Cap", (0, 0, 0.856)):
            cyl((0, 0, 0.962), 1.023, 0.651, red, b=0.237, n=28)
            ring((0, 0, 0.873), 1.033, 0.173, ivory)
            cyl((0, 0, 1.267), 0.792, 0.133, cherry)
            star((0, 0, 1.348), 0.652, lemon, 0.084, axis=Z)
            if detail("Carousel bulbs, rebound rubber, star and enamel bevel"):
                for x, y in circle(12):
                    ell((x * 0.876, y * 0.876, 1.182), 0.091, lamp)
        motion("Cap", "y", [-0.293, 0.063], "slide")
    elif i == 4:
        with part("Doughnut", (0, 0, 1.774)):
            ring((0, 0, 1.774), 1.253, 0.526, honey, X, n=32, k=14)
            for t in sides:
                ring((t * 0.351, 0, 1.774), 1.252, 0.324, pink, X, n=28, k=12)
                for j in range(13):
                    a = T * j / 13 + 0.132
                    ell(
                        (t * 0.321, 1.511 * cos(a), 1.774 + 1.507 * sin(a)),
                        (0.211, 0.152, 0.198),
                        pink,
                    )
                if detail("Melted raspberry icing and colored candy rods"):
                    for j in range(38):
                        a = T * j / 38 + 0.031
                        r = 1.244 + 0.174 * sin(j * 1.493)
                        with at(
                            (
                                t * (0.681 - 0.049 * abs(sin(j * 1.493))),
                                r * cos(a),
                                1.774 + r * sin(a),
                            ),
                            (j * 2.39, 0, 0),
                        ):
                            cyl(
                                O,
                                0.033,
                                0.166,
                                [aqua, ivory, gold, rose, purple][j % 5],
                                Y,
                                n=7,
                            )
        motion("Doughnut", "x")
    elif i == 5:
        box((0, 0, -0.213), (4.216, 4.104, 0.439), iron)
        for t in sides:
            for s in sides:
                x = t * 1.367
                y = s * 1.239
                cyl((x, y, 0.193), 0.383, 0.832, gun)
                cyl((x, y, 0.631), 0.237, 0.812, chrome)
        with part("Pad", (0, 0, 1.136)):
            box((0, 0, 1.092), (4.023, 3.816, 0.274), blue)
            for t in sides:
                caution((0, 1.886 * t, 1.081), 4.022, 0.293, gold, 10)
            for v in row(3, 0.976):
                with at((0, v, 1.238), (P / 2, 0, P * 0.5)):
                    arrow(O, 0.886, lemon)
            socket("Deck", (0, 0, 1.241))
            if detail("Spring seats, guide tubes, arrows and yellow limit markings"):
                for t in sides:
                    for s in sides:
                        cyl((1.367 * t, s * 1.239, 0.747), 0.298, 0.546, blue)
        with part("Spring", (0, 0, 0.028)):
            tube(
                [
                    (
                        0.841 * cos(j * T / 16),
                        0.841 * sin(j * T / 16),
                        0.046 + 0.91 * j / 64,
                    )
                    for j in range(65)
                ],
                0.096,
                copper,
                n=8,
            )
        motion("Pad", "y", [-0.327, 0.337], "slide")
        socket("Base", (0, 0, 0.028))
        note(ground=0, tethers=[dict(part="Spring", end="Deck", length=1.213)])
    elif i == 6:
        for t in sides:
            x = t * 2.699
            box((x, 0, 0.288), (1.061, 2.913, 0.581), gun)
            box((x, 0, 1.406), (0.681, 2.056, 1.939), marine)
            for j in range(2):
                y = j * 1.393 - 0.691
                cyl((x * 0.943, y, 1.473), 0.452, 1.114, iron, X)
                for u in row(5, 0.131):
                    ring((x * 0.973 + u, y, 1.473), 0.471, 0.063, copper, X, n=18, k=6)
                cyl((x * 0.723, y, 1.473), 0.511, 0.271, red if t > 0 else sky, X)
                cyl((x * 0.677, y, 1.473), 0.367, 0.094, white, X)
                box(
                    (x * 0.653, y, 1.476),
                    (0.083, 0.42, 0.097),
                    cherry if t > 0 else blue,
                )
                if t > 0:
                    box((x * 0.651, y, 1.475), (0.086, 0.109, 0.412), cherry)
            warning_lamp((x, 0, 2.363), red if t > 0 else blue, 0.214)
            socket("Coil" + str(int(t > 0)), (x * 0.622, 0, 1.473))
            if detail("Copper jumpers, cable clamps and ceramic foot blocks"):
                tube(
                    [
                        (x, 0.726, 1.597),
                        (x + t * 0.761, 0.726, 1.548),
                        (x + t * 0.952, 0.489, 0.678),
                        (x + t * 0.786, -0.747, 0.38),
                        (x, -0.693, 0.423),
                    ],
                    0.117,
                    rubber,
                )
    elif i == 7:
        box((0, 0, 0.256), (3.148, 2.416, 0.527), iron)
        for t in sides:
            box((t * 1.402, 0, 1.319), (0.279, 1.112, 2.546), teal)
            bearing((1.428 * t, 0.104, 2.306), 0.261, 0.722, gun)
        with part("Tilt", (0, 0, 2.329)):
            lathe(
                (0, 0, 2.329),
                [
                    (1.478, -0.634),
                    (1.679, -0.519),
                    (1.631, 0.435),
                    (1.514, 0.667),
                    (1.423, 0.521),
                    (1.377, -0.467),
                ],
                teal,
                28,
                Y,
                closed=True,
            )
            ring((0, -0.617, 2.329), 1.526, 0.121, cream, F, n=28)
            for v in row(7, 0.409):
                dy = sqrt(1.471**2 - v * v)
                cyl((v, -0.624, 2.329), 0.026, dy * 2, steel)
            for a in range(4):
                with at((0, 0.324, 2.329), (0, P * a / 4, 0)):
                    box(O, (3.032, 0.175, 0.093), iron)
            with part("Blades", (0, 0, 2.329)):
                propeller((0, 0, 2.329), 1.389, 7, orange)
            socket("Air", (0, -0.749, 2.329))
            if detail("Safety cage rings, keeper and fan hub"):
                for r in (0.575, 1.061):
                    ring((0, -0.641, 2.329), r, 0.036, gun, F)
                disk((0, -0.646, 2.329), 0.292, 0.119, chrome)
        motion("Blades", "z")
        motion("Tilt", "x", [-19, 22])
    elif i == 8:
        box((0, 0, 0.13), (6.811, 2.893, 0.276), iron)
        for t in sides:
            box((t * 2.61, 0, 0.662), (1.47, 2.497, 1.186), indigo)
            box((t * 2.614, 0, 1.029), (1.611, 2.642, 0.207), aqua)
        with part("Flux", (0, 0, 2.542)):
            ring((0, 0, 2.542), 2.746, 0.293, marine, F, n=32, k=9)
            ring((0, -0.137, 2.542), 2.493, 0.117, aqua, F, n=32, k=7)
            for j in range(12):
                with at((0, 0, 2.542), (0, j * T / 12, 0)):
                    box((0, 0, 2.731), (0.462, 0.821, 0.691), indigo, 0.117, k=2)
                    box((0, -0.414, 2.719), (0.231, 0.046, 0.453), ice)
                    if detail("Magnetic ring spacers and illuminated induction fins"):
                        for t in sides:
                            box((0.213 * t, 0, 2.748), (0.041, 0.719, 0.518), purple)
        motion("Flux", "z")
        note(ground=0)
    else:
        cyl((0, 0, 0.257), 1.383, 0.509, gun)
        cyl((0, 0, 1.048), 0.254, 1.346, steel)
        with part("Mount", (0, 0, 1.647)):
            box((0, 0, 1.984), (1.414, 0.724, 0.747), mustard)
            for t in sides:
                box((t * 0.634, 0, 2.456), (0.248, 0.413, 1.231), gun)
            with part("Mirror", (0, 0, 2.881)), at((0, 0, 2.889), (-0.546, 0, 0)):
                bearing(O, 0.292, 1.748)
                lathe(
                    (0, -0.167, 0),
                    [
                        (0.151, -0.163),
                        (0.889, -0.067),
                        (1.833, 0.213),
                        (2.307, 0.51),
                        (2.312, 0.667),
                        (1.752, 0.377),
                        (0.917, 0.117),
                        (0.069, 0.012),
                    ],
                    steel,
                    28,
                    F,
                )
                ring((0, -0.763, 0), 2.307, 0.099, orange, F, n=28)
                for x, z in circle(3):
                    stick((x * 1.913, -0.634, z * 1.913), (0, -1.752, 0), 0.037, gun)
                disk((0, -1.731, 0), 0.294, 0.527, orange)
                if detail("Ribbed mirror backing, actuator pin and focusing eye"):
                    for x, z in circle(8):
                        stick((0, 0.121, 0), (x * 2.243, -0.629, z * 2.243), 0.065, gun)
                    disk((0, -2.017, 0), 0.181, 0.08, lamp)
        motion("Mount", "y")
        motion("Mirror", "x", [-33, 31])


@group("roadworks", "road_mill sprung_manhole flagger_trailer tar_kettle street_trench")
def roadworks(i, name):
    if i == 0:
        for t in sides:
            tracks((0.823 * t, 0.362, 0), 2.427, 0.443, 0.652, orange)
        box((0, 0.421, 0.784), (2.139, 2.364, 0.496), orange)
        box((0, 0.956, 1.257), (1.934, 1.321, 0.722), mustard, 0.137, k=2)
        plant_seat((-0.394, -0.341, 1.022), 1.073, 1.147, 1.663, mustard, False)
        warning_lamp((-0.337, -0.191, 2.694), orange)
        with part("Lower", (0, -0.592, 0.832)):
            for t in sides:
                beam((t * 0.841, -0.646, 0.826), (t * 1.212, -1.579, 0.568), 0.259, gun)
                beam(
                    (t * 1.127, -1.426, 0.479),
                    (t * 1.123, -1.704, 1.046),
                    0.198,
                    orange,
                )
            box((0, -1.648, 1.009), (2.641, 1.116, 0.177), orange)
            caution((0, -2.197, 1.011), 2.588, 0.171, orange)
            with part("Drum", (0, -1.677, 0.457)):
                cyl((0, -1.677, 0.457), 0.391, 2.295, gun, X, n=20)
                for j, x in enumerate(row(7, 0.318)):
                    with at((x, -1.677, 0.457), (0.201 * j, 0, 0)):
                        teeth_wheel(O, 0.436, 0.169, 8, steel)
        motion("Lower", "x", [-29, 0])
        motion("Drum", "x")
        if detail("Bit wear plates, hot exhaust and cooling ribs"):
            stack((0.641, 0.436, 1.493), 1.106)
            for t in sides:
                for u in row(5, 0.173):
                    box(
                        (0.957 * t, 0.928 + u, 1.329),
                        (0.059, 0.069, 0.398),
                        iron,
                        0.018,
                        (-0.264, 0, 0),
                    )
    elif i == 1:
        lathe(
            O,
            [
                (0.917, -0.318),
                (0.926, 0.008),
                (0.751, 0.074),
                (0.681, 0.067),
                (0.668, -0.334),
            ],
            gun,
            24,
            closed=True,
        )
        cyl((0, 0, -0.309), 0.732, 0.041, ink)
        bearing((0, 0.743, 0.128), 0.121, 0.634)
        with part("Cover", (0, 0.722, 0.126)):
            with at((0, 0.716, 0.118), (-0.417, 0, 0)):
                cyl((0, -0.704, 0), 0.689, 0.136, iron, n=24)
                for x in row(7, 0.156):
                    disk((x, -0.71, 0.063), 0.023, 2 * sqrt(0.594**2 - x * x), gun)
                if detail("Lifting eyes, raised tread and flanged manhole rim"):
                    ring((0, -0.712, 0.063), 0.644, 0.026, steel, n=24)
                    for t in sides:
                        disk((t * 0.412, -0.721, 0.091), 0.061, 0.031, ink, Z)
        motion("Cover", "x", [-64, 23])
        note(ground=0)
    elif i == 2:
        travel_axles(1.924, [0.128], 0.351, 0.237, paint=orange, lipped=True)
        box((0, 0.077, 0.726), (1.799, 1.566, 0.341), mustard)
        for t in sides:
            beam((0, 1.946, 0.571), (t * 0.766, 0.61, 0.71), 0.152, gun)
            box((t * 0.689, 0, 1.374), (0.151, 0.151, 1.296), iron)
            box((0.751 * t, -0.441, 0.457), (0.124, 0.12, 0.938), gun)
        socket("Hitch", (0, 1.977, 0.587))
        with part("Sign", (0, 0, 2.293)):
            box((0, 0, 2.353), (2.656, 0.316, 1.514), iron, 0.119, k=2)
            box((0, -0.151, 2.353), (2.479, 0.124, 1.328), ink, 0.058)
            arrow((0, -0.211, 2.351), 1.967, orange, -1)
            for t in sides:
                warning_lamp((t * 1.03, 0, 3.113), orange, 0.149)
                for u in row(3, 0.463):
                    disk((t * 1.113, -0.221, 2.353 + u), 0.087, 0.059, lamp)
        motion("Sign", "y", [-57, 57])
    elif i == 3:
        travel_axles(1.688, [0.211], 0.322, 0.201, paint=mustard, lipped=True)
        box((0, 0.074, 0.642), (1.439, 1.726, 0.281), iron)
        cyl((0, 0.231, 1.241), 0.721, 1.089, mustard, b=0.151)
        for u in row(2, 0.637):
            ring((0, 0.231, 1.283 + u), 0.715, 0.037, gun)
        cyl((0, 0.231, 1.794), 0.613, 0.143, gun)
        cyl((0, 0.231, 1.863), 0.496, 0.029, ink)
        stack((-0.496, 0.701, 1.366), 1.233)
        tube(
            [
                (0.061, -0.282, 1.146),
                (0.04, -0.776, 1.102),
                (0.22, -1.177, 0.683),
                (0.332, -1.293, 0.241),
            ],
            0.11,
            rubber,
        )
        box((0.061, -0.632, 0.356), (0.127, 0.118, 0.711), gun)
        if detail("Nozzle, spill highlights, filler neck and valve lever"):
            spill((0.37, -1.339, 0.033), 1.242, 0.741, ink, 0.06, 2)
            for j in range(4):
                arc(
                    (0.247, -1.411, 0.063),
                    0.271 + 0.151 * j,
                    0.013,
                    slate,
                    0.211 + j,
                    1.027 + j,
                    Z,
                )
            ring((0.049, -0.731, 1.411), 0.231, 0.027, red, F)
            cyl((0.049, -0.731, 1.319), 0.043, 0.396, gun)
    else:
        lane = Route(6.119)
        lane.mounts()
        lane.base(tar, gravel, mark=False)
        lane.strip(-1.693, 2.578, 0.074, 0.121, tar)
        lane.strip(2.557, 0.889, 0.074, 0.121, tar)
        box((0.812, 0, 0.041), (2.481, 5.847, 0.091), umber)
        for x in row(3, 0.558):
            cyl((0.773 + x, 0, 0.131), 0.106, 5.963, blue if x > 0 else orange, Y)
            for u in row(5, 1.196):
                cyl((0.773 + x, u, 0.136), 0.127, 0.101, gun, Y)
        for j, v in enumerate(row(4, 1.351)):
            key = "Plate" + str(j)
            with part(key, (-0.667, v, 0.268)):
                with at(
                    (0.857, v, 0.294), (0.014, 0.041 if j == 1 else -0.021, j * 0.022)
                ):
                    box(O, (3.182, 1.271, 0.092), gun)
                    for t in sides:
                        box((t * 1.373, 0, 0.059), (0.129, 1.242, 0.051), gold)
                        for s in sides:
                            bolt((t * 1.044, 0.432 * s, 0.062), 0.057, Z, iron)
            motion(key, "z", [0, 18])
        if detail("Reflective studs, removable deck plates and exposed service lines"):
            for v in row(4, 1.224):
                box((-2.611, v, 0.103), (0.157, 0.611, 0.078), white)
                cyl((-1.093, v, 0.124), 0.106, 0.11, orange)
