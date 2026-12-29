"""Route furnishings. Use group names and the stable catalog IDs for reuse."""

from grove import *
from village import door, light_window, awning, rail, shutters, hip, gable, timer_lamp
from roadway import tar, gravel, chalk
from kits.buildings import lifering, dish, pump, shop_icon

GROUPS = []
group = group_into(GROUPS)


def enamel(p, d, c, b=0.019):
    """Sandwich sign, finished face local -Y."""
    with at(p):
        box(O, d, white, b)
        box((0, -d[1] * 0.5, 0), (d[0] - 0.077, 0.031, d[2] - 0.078), c, b * 0.681)


def arrow(p, w, c=white, s=1, angle=0):
    with at(p, (0, angle, 0), (s * w, w, w)):
        poly(
            [
                (-0.521, -0.101),
                (0.057, -0.101),
                (0.057, -0.299),
                (0.52, 0),
                (0.057, 0.298),
                (0.057, 0.104),
                (-0.521, 0.104),
            ],
            0,
            0.041,
            c,
            F,
        )


def letter(p, h, char, c=white):
    """Hand-set single-stroke road lettering."""
    outlines = {
        "0": [[(0, 0), (0, 1), (0.621, 1), (0.621, 0), (0, 0)]],
        "1": [[(0.058, 0.806), (0.367, 1), (0.367, 0)], [(0.107, 0), (0.604, 0)]],
        "2": [[(0, 1), (0.639, 1), (0.639, 0.49), (0, 0.49), (0, 0), (0.633, 0)]],
        "3": [[(0, 1), (0.62, 1), (0.62, 0), (0, 0)], [(0.07, 0.5), (0.62, 0.5)]],
        "4": [[(0.056, 1), (0, 0.428), (0.667, 0.428)], [(0.556, 1), (0.556, 0)]],
        "5": [[(0.647, 1), (0, 1), (0, 0.532), (0.638, 0.532), (0.638, 0), (0, 0)]],
        "S": [[(0.626, 1), (0, 1), (0, 0.513), (0.616, 0.513), (0.616, 0), (0, 0)]],
        "T": [[(0, 1), (0.672, 1)], [(0.336, 1), (0.336, 0)]],
        "P": [[(0, 0), (0, 1), (0.641, 1), (0.641, 0.481), (0, 0.481)]],
        "O": [[(0, 0), (0, 1), (0.631, 1), (0.631, 0), (0, 0)]],
        "H": [[(0, 0), (0, 1)], [(0, 0.5), (0.644, 0.5)], [(0.644, 1), (0.644, 0)]],
        "I": [
            [(0.311, 0), (0.311, 1)],
            [(0.057, 1), (0.57, 1)],
            [(0.058, 0), (0.564, 0)],
        ],
        "B": [
            [
                (0, 0),
                (0, 1),
                (0.559, 1),
                (0.559, 0.515),
                (0.641, 0.515),
                (0.641, 0),
                (0, 0),
            ],
            [(0.559, 0.516), (0, 0.516)],
        ],
    }
    with at(p, scale=h):
        for line in outlines[char]:
            for (x, z), (u, v) in zip(line, line[1:]):
                beam(
                    (x - 0.321, 0, z - 0.5),
                    (u - 0.321, 0, v - 0.5),
                    (0.142, 0.081),
                    c,
                    0.02,
                )
            for x, z in line:
                disk((x - 0.321, 0, z - 0.5), 0.073, 0.082, c, n=9)


def mast(h, c=gun, r=0.059):
    cyl((0, 0, h * 0.5), r, h, c, n=12)
    if detail("Post socket, foot plate, anchor pins and bright collar"):
        cyl((0, 0, 0.19), r * 1.544, 0.394, tone(c, 0.847))
        cyl((0, 0, 0.052), r * 2.438, 0.107, gun)
        cyl((0, 0, 0.388), r * 1.733, 0.051, steel)
        for x, y in circle(4):
            bolt((x * r * 1.931, y * r * 1.931, 0.109), 0.181 * r, Z)


def mini_truck(p, r, c):
    with at(p, scale=r):
        box((-0.107, 0, 0.06), (0.877, 0.13, 0.556), c)
        box((0.439, 0, -0.017), (0.321, 0.122, 0.381), c)
        box((0.447, -0.071, 0.041), (0.156, 0.027, 0.112), white)
        for s in sides:
            disk((s * 0.337, -0.061, -0.223), 0.127, 0.091, c)


def sheep_icon(p, r):
    with at(p, scale=r):
        for x, y in circle(8):
            disk((x * 0.437, 0, y * 0.218), 0.226, 0.116, ink, n=8)
        disk((0, -0.067, 0), 0.423, 0.052, ink)
        disk((0.654, 0, 0.143), 0.276, 0.123, ink)
        disk((0.724, -0.091, 0.244), 0.058, 0.043, ivory)
        for x in row(3, 0.392):
            box((x, 0, -0.433), (0.116, 0.098, 0.469), ink)


@group(
    "signs",
    "stop yield no_entry steep_grade winding_route falling_rocks icy_road sheep_crossing ferry_point school_zone narrow_bridge truck_limit valley_speed low_clearance gas_station parking street_corner trail_fork village_boundary parcel_waypoint",
)
def signs(i, name):
    if i in (16, 17, 18, 19):
        if i == 16:
            mast(3.052, teal, 0.081)
            ell((0, 0, 3.074), 0.107, gilt)
            for j in range(2):
                with at((0, 0, 2.788 - 0.442 * j), (0, 0, P / 2 * j)):
                    enamel((0, -0.12, 0), (1.787, 0.108, 0.418), blue if j else green)
                    arrow((0.437, -0.203, 0), 0.47, white)
                    for t in (-1, 1):
                        box(
                            (-0.261, -0.197, t * 0.044),
                            (0.756 + (t * 0.14), 0.013, 0.041),
                            ice,
                        )
        if i == 17:
            mast(2.689, wood, 0.101)
            for j in range(3):
                s = 1 if j % 2 == 0 else -1
                with at(
                    (0.249 * s, -0.156, 2.422 - 0.428 * j), (0, 0.027 * s, 0), (s, 1, 1)
                ):
                    poly(
                        [
                            (-0.812, -0.211),
                            (0.639, -0.211),
                            (0.935, 0),
                            (0.639, 0.207),
                            (-0.812, 0.207),
                        ],
                        0,
                        0.131,
                        [oak, bark, wood][j],
                        F,
                    )
                    arrow((0.491, -0.074, 0), 0.437, cream)
                    if j == 0:
                        star((-0.42, -0.111, 0.002), 0.149, lemon)
                    if j == 1:
                        poly(
                            [(-0.66, -0.133), (-0.259, -0.133), (-0.439, 0.136)],
                            0.095,
                            0.039,
                            ivory,
                            F,
                        )
                    if j == 2:
                        box((-0.419, -0.078, -0.012), (0.311, 0.023, 0.204), ivory)
                    disk((-0.11, -0.077, 0), 0.031, 0.046, gun)
        if i == 18:
            for s in sides:
                with at((s * 0.93, 0, 0)):
                    mast(2.631, wood, 0.112)
            enamel((0, -0.107, 1.981), (2.793, 0.271, 1.427), pine)
            for j, x in enumerate(row(3, 0.664)):
                with at((x, -0.274, 1.887), scale=[0.7, 1, 0.8][j]):
                    box(O, (0.527, 0.077, 0.532), cream)
                    poly(
                        [(-0.354, 0.223), (0.352, 0.223), (0, 0.563)],
                        0.051,
                        0.044,
                        red,
                        F,
                    )
                    box((0, -0.061, -0.104), (0.147, 0.022, 0.321), wood)
            box((0, -0.074, 2.809), (3.164, 0.647, 0.166), wood)
        if i == 19:
            mast(2.409, teal, 0.097)
            disk((0, -0.093, 2.344), 0.717, 0.186, ivory)
            disk((0, -0.186, 2.344), 0.647, 0.06, teal)
            box((0, -0.236, 2.338), (0.816, 0.157, 0.711), oak)
            box((0, -0.317, 2.346), (0.195, 0.03, 0.719), cream)
            box((0, -0.314, 2.561), (0.828, 0.027, 0.097), honey)
            arrow((0, -0.19, 1.286), 0.964, gold)
        return
    h = 2.461 if i not in (4, 6, 9, 11, 13) else 2.281
    mast(h + 0.096)
    with at((0, -0.136, h)):
        if i == 0:
            with at(rot=(0, P / 8, 0)):
                disk(O, 0.758, 0.106, ivory, n=8)
                disk((0, -0.054, 0), 0.698, 0.039, red, n=8)
            for x, l in zip(row(4, 0.289), "STOP"):
                letter((x, -0.092, 0.001), 0.291, l)
        if i == 1:
            for u, d, c in ((1, 0.0, red), (0.741, 0.051, white)):
                poly(
                    [(-0.77 * u, 0.476 * u), (0.767 * u, 0.476 * u), (0, -0.792 * u)],
                    d,
                    0.096,
                    c,
                    F,
                )
        if i in (2, 11, 12, 13):
            disk(O, 0.664, 0.113, red, n=24)
            if i == 2:
                box((0, -0.072, 0), (0.891, 0.056, 0.177), white)
            else:
                disk((0, -0.061, 0), 0.542, 0.063, white)
                if i == 11:
                    mini_truck((0, -0.126, 0), 0.668, ink)
                    box(
                        (0, -0.191, 0),
                        (0.111, 0.047, 1.123),
                        red,
                        0.016,
                        (0, -0.741, 0),
                    )
                if i == 12:
                    for x, v in zip(row(2, 0.367), "30"):
                        letter((x, -0.142, 0.013), 0.423, v, ink)
                if i == 13:
                    for x, v in zip(row(2, 0.392), "45"):
                        letter((x, -0.131, 0), 0.314, v, ink)
                    disk((0, -0.19, -0.129), 0.052, 0.081, ink)
                    for s in sides:
                        poly(
                            [(-0.123, s * 0.437), (0.123, s * 0.437), (0, s * 0.271)],
                            0.163,
                            0.054,
                            ink,
                            F,
                        )
        if i in (3, 4, 5, 6, 7, 9, 10):
            box(O, (1.126, 0.091, 1.126), ink, 0.041, (0, P * 0.25, 0))
            box((0, -0.057, 0), (1.049, 0.069, 1.049), gold, 0.027, (0, P * 0.25, 0))
            with at((0, -0.119, 0)):
                if i == 3:
                    poly(
                        [(-0.397, -0.219), (0.409, -0.217), (-0.389, 0.092)],
                        0,
                        0.034,
                        ink,
                        F,
                    )
                    with at((0, -0.051, 0.153), (0, 0.321, 0)):
                        mini_truck(O, 0.434, ink)
                if i == 4:
                    tube(
                        [
                            (0, 0, -0.377),
                            (0.137, 0, -0.239),
                            (0.156, 0, -0.097),
                            (-0.117, 0, 0.069),
                            (-0.128, 0, 0.216),
                            (0, 0, 0.331),
                        ],
                        0.061,
                        ink,
                    )
                    poly(
                        [(-0.167, 0.287), (0.147, 0.254), (0.047, 0.499)],
                        0,
                        0.084,
                        ink,
                        F,
                    )
                if i == 5:
                    poly(
                        [
                            (-0.337, -0.277),
                            (-0.109, 0.314),
                            (0.079, 0.259),
                            (-0.113, -0.271),
                        ],
                        0,
                        0.063,
                        ink,
                        F,
                    )
                    for x, z, r in [
                        (0.148, 0.123, 0.083),
                        (0.281, -0.031, 0.067),
                        (0.098, -0.213, 0.09),
                        (0.347, -0.244, 0.041),
                    ]:
                        disk((x, 0, z), r, 0.066, ink, n=6)
                if i == 6:
                    for j in range(3):
                        with at(rot=(0, j * P / 3, 0)):
                            box(O, (0.073, 0.051, 0.897), ink)
                            for s in sides:
                                for t in sides:
                                    beam(
                                        (0, 0, s * 0.234),
                                        (t * 0.123, 0, s * 0.347),
                                        0.041,
                                        ink,
                                    )
                if i == 7:
                    sheep_icon((-0.022, 0, 0.006), 0.547)
                if i == 9:
                    for j, s in enumerate(sides):
                        with at((s * 0.149, 0, -0.076 * j), scale=0.861 - 0.267 * j):
                            disk((0, 0, 0.321), 0.091, 0.074, ink)
                            tube(
                                [
                                    (-0.179, 0, -0.361),
                                    (0.017, 0, -0.104),
                                    (0.068, 0, 0.173),
                                ],
                                0.071,
                                ink,
                            )
                            tube(
                                [
                                    (0.016, 0, -0.059),
                                    (0.163, 0, -0.258),
                                    (0.148, 0, -0.342),
                                ],
                                0.051,
                                ink,
                            )
                            beam((-0.091, 0, 0.099), (0.194, 0, 0.157), 0.087, ink)
                if i == 10:
                    for s in sides:
                        tube(
                            [
                                (0.276 * s, 0, -0.315),
                                (0.153 * s, 0, -0.159),
                                (0.153 * s, 0, 0.166),
                                (0.241 * s, 0, 0.318),
                            ],
                            0.062,
                            ink,
                        )
        if i in (8, 14, 15):
            enamel(O, (1.147, 0.131, 1.331), blue)
            if i == 15:
                letter((0, -0.119, 0.1), 0.723, "P")
                arrow((0, -0.109, -0.409), 0.476)
            if i == 8:
                poly(
                    [
                        (-0.394, -0.051),
                        (-0.243, -0.248),
                        (0.266, -0.248),
                        (0.414, -0.054),
                    ],
                    0.12,
                    0.079,
                    white,
                    F,
                )
                box((0, -0.125, 0.107), (0.392, 0.072, 0.272), white)
                box((-0.08, -0.133, 0.327), (0.131, 0.074, 0.237), cream)
                for s in sides:
                    arc((s * 0.21, -0.134, -0.439), 0.173, 0.039, ivory)
            if i == 14:
                box((-0.092, -0.109, 0), (0.413, 0.054, 0.659), white)
                box((-0.091, -0.143, 0.147), (0.284, 0.036, 0.167), navy)
                tube(
                    [
                        (0.11, -0.132, 0.088),
                        (0.191, -0.132, -0.247),
                        (0.321, -0.132, -0.224),
                        (0.29, -0.132, 0.226),
                        (0.202, -0.139, 0.341),
                    ],
                    0.034,
                    ivory,
                )
                box((-0.086, -0.141, -0.363), (0.643, 0.061, 0.071), white)
        if detail("Backing strap with plated sign clips and fasteners"):
            box((0, 0.077, 0.014), (0.291, 0.072, 0.659), gun)
            for s in sides:
                bolt((s * 0.103, 0.123, 0.236), 0.043, Y)


def traffic_head(p, c=iron, orient=0):
    with at(p, (0, 0, orient)):
        box(O, (0.629, 0.378, 1.757), c, 0.117, k=2)
        for j, z in enumerate(row(3, 0.539)):
            disk((0, -0.219, z), 0.224, 0.136, coal)
            disk((0, -0.298, z), 0.173, 0.071, [mint, orange, red][j])
            if detail("Shaded signal lenses, rain visors and mounting shoe"):
                box(
                    (0, -0.358, z + 0.206),
                    (0.438, 0.513, 0.068),
                    c,
                    0.023,
                    (0.141, 0, 0),
                )
                for s in sides:
                    box((s * 0.224, -0.327, z + 0.089), (0.044, 0.289, 0.268), c)
        box((0, 0.173, 0), (0.421, 0.306, 0.239), gun)


def shade(p, r, c=green):
    with at(p, scale=r):
        lathe(
            O,
            [(1, 0), (0.914, 0.153), (0.42, 0.311), (0.258, 0.644), (0.144, 0.639)],
            c,
        )
        ell((0, 0, -0.029), (0.493, 0.494, 0.341), lamp)
        if detail("Brass shade rim and ceramic socket"):
            ring(O, 0.977, 0.042, brass)
            cyl((0, 0, 0.682), 0.216, 0.193, iron)


def gaslamp(p, c=teal):
    with at(p):
        cyl((0, 0, 0.314), 0.263, 0.694, lamp, n=6, r2=0.414)
        cyl((0, 0, 0.726), 0.51, 0.273, c, r2=0.139, n=6)
        cyl((0, 0, -0.061), 0.351, 0.149, c, n=6)
        if detail("Hexagonal lantern cage and brass finials"):
            for a, b in circle(6):
                stick(
                    (a * 0.267, b * 0.267, 0),
                    (a * 0.417, b * 0.417, 0.687),
                    0.026,
                    c,
                    n=6,
                )
            ell((0, 0, 0.97), 0.11, gilt)
            ring((0, 0, 0.006), 0.269, 0.039, brass)


@group(
    "lights",
    "village_lantern twin_lantern road_lamp bend_lamp crossing_light suspended_signal quay_floodlight ground_beacon garden_lamp strand_lights",
)
def lights(i, name):
    if i < 2:
        h = 3.11 + i * 0.733
        mast(h, pine, 0.106)
        lathe(O, [(0.213, 0), (0.182, 0.689), (0.139, 0.767), (0.103, 1.279)], teal)
        if i == 0:
            gaslamp((0, 0, h))
            for s in sides:
                arc((0.175 * s, 0, h - 0.366), 0.167, 0.034, green)
                cyl((0, 0, h - 0.721), 0.148, 0.089, gilt)
        else:
            tube(
                [
                    (-0.808, 0, h + 0.197),
                    (-0.806, 0, h - 0.191),
                    (0, 0, h - 0.636),
                    (0.806, 0, h - 0.191),
                    (0.808, 0, h + 0.197),
                ],
                0.081,
                pine,
            )
            for s in sides:
                gaslamp((0.804 * s, 0, h + 0.109))
            ell((0, 0, h), 0.186, gilt)
    if i == 2:
        mast(5.451, steel, 0.123)
        tube(
            [(0, 0, 5.252), (0.173, 0, 5.636), (0.811, 0, 5.894), (1.977, 0, 6.036)],
            0.098,
            steel,
        )
        box((1.906, 0, 5.934), (1.227, 0.412, 0.296), gun, 0.131, k=2)
        box((1.966, 0, 5.786), (0.971, 0.324, 0.144), lamp, 0.061)
        if detail("Number collar, mid-pole flags and ventilation slots"):
            for z in (1.17, 1.31):
                cyl((0, 0, z), 0.134, 0.083, gold)
            for x in row(6, 0.132):
                box((x + 1.913, 0, 6.087), (0.057, 0.239, 0.047), iron)
    if i == 3:
        mast(4.971, teal, 0.131)
        curl(
            [(0, 0, 4.766), (0.069, 0, 5.713), (1.378, 0, 5.751), (1.271, 0, 4.991)],
            0.091,
            teal,
        )
        shade((1.273, 0, 4.752), 0.476, red)
        arc((0.573, 0, 4.651), 0.467, 0.049, brass, 0, P)
        box((0, -0.142, 3.142), (0.134, 0.086, 1.811), orange)
    if i == 4:
        mast(3.971, gun, 0.114)
        traffic_head((0, -0.311, 3.367))
        enamel((0, -0.184, 1.611), (0.424, 0.209, 0.629), teal)
        disk((0, -0.313, 1.647), 0.106, 0.106, gold)
        traffic_head((0.203, 0, 3.824), orient=P / 2)
    if i == 5:
        for x in row(2, 9.373):
            with at((x, 0, 0)):
                mast(6.528, gun, 0.139)
        curl([(-4.681, 0, 6.238), (0, 0, 5.982), (4.681, 0, 6.238)], 0.044, rubber)
        for x in row(2, 3.693):
            traffic_head((x, 0, 5.281), orange)
            traffic_head((x, 0.418, 5.278), orange, P)
            box((x, 0.238, 6.129), (0.331, 0.912, 0.159), iron)
    if i == 6:
        mast(7.109, gun, 0.122)
        for z in (6.553, 7.36):
            box((0, 0, z), (2.611, 0.192, 0.134), iron)
            for x in row(3, 0.879):
                with at((x, -0.162, z + 0.11), (0.228, 0, -x * 0.216)):
                    box(O, (0.762, 0.367, 0.612), gun, 0.093)
                    box((0, -0.193, 0), (0.651, 0.07, 0.491), lamp)
                    if detail("Individual grid baffles and heat sink fins"):
                        for j in row(3, 0.153):
                            box((j, -0.243, 0), (0.03, 0.077, 0.49), steel)
                        for j in row(4, 0.133):
                            box((j, 0.204, 0), (0.053, 0.141, 0.441), iron)
    if i == 7:
        cyl((0, 0, 0.211), 0.231, 0.422, orange)
        cyl((0, 0, 0.648), 0.161, 0.498, lamp)
        if detail("Black and yellow safety drum, wire cage and anchor ring"):
            for z in row(2, 0.183):
                cyl((0, 0, 0.231 + z), 0.243, 0.087, ink)
            cyl((0, 0, 0.927), 0.228, 0.121, iron)
            for x, y in circle(6):
                cyl((0.177 * x, 0.177 * y, 0.636), 0.018, 0.527, gun, n=6)
            ring((0, 0, 0.029), 0.236, 0.027, iron)
    if i == 8:
        mast(0.698, pine, 0.049)
        cyl((0, 0, 0.792), 0.174, 0.257, lamp)
        cyl((0, 0, 0.973), 0.313, 0.189, green, n=12, r2=0.097)
        for t in row(3, 0.073):
            ring((0, 0, 0.792 + t), 0.18, 0.014, gun)
        ell((0, 0, 1.086), 0.057, gilt)
    if i == 9:
        path = bez(
            [(-4, 0, 0), (-1.97, -0.079, -1.264), (1.614, 0.081, -1.419), (4, 0, 0)], 28
        )
        tube(path, 0.026, iron)
        for j, p in enumerate(path[1::2]):
            with at(p):
                cyl((0, 0, -0.069), 0.046, 0.166, iron)
                ell(
                    (0, 0, -0.231),
                    (0.093, 0.093, 0.123),
                    [lamp, coral, sky, cream, lemon][j % 5],
                )
                if detail("Screw caps, strain reliefs and brass hanging eyelets"):
                    cyl((0, 0, -0.163), 0.061, 0.037, brass)
        for s in sides:
            ring((s * 4, 0, 0), 0.114, 0.032, gun, Y)
        socket("Left", (-4, 0, 0))
        socket("Right", (4, 0, 0))
        note(ground=0)


def insulator(p):
    with at(p):
        cyl((0, 0, 0.114), 0.061, 0.272, teal)
        for z in row(3, 0.072):
            cyl((0, 0, 0.13 + z), 0.116, 0.041, ice)
        ring((0, 0, 0.296), 0.059, 0.026, gun, Y)


@group(
    "utilities",
    "telephone_pole transformer_pole lattice_pylon power_span hydrant roadside_substation service_cabinet drainage_grate public_tap parking_meter",
)
def utilities(i, name):
    if i in (0, 1):
        mast(7.863, wood, 0.166)
        for k in range(i + 1):
            z = 7.652 - k * 0.77
            box((0, 0, z), (3.391, 0.176, 0.213), oak)
            for s in sides:
                beam((0, -0.073, z - 0.751), (s * 1.123, -0.072, z), 0.091, gun)
                for x in (0.687, 1.462):
                    insulator((x * s, 0, z + 0.062))
                    socket(
                        "Wire_"
                        + str(k)
                        + "_"
                        + str(round(x * s * 10)).replace("-", "L"),
                        (x * s, 0, z + 0.362),
                    )
        if i:
            for s in sides:
                cyl((s * 0.439, 0, 5.37), 0.381, 1.212, steel, b=0.081)
                cyl((s * 0.439, 0, 5.926), 0.423, 0.104, iron)
                box((0, 0, 4.681), (1.812, 0.612, 0.139), gun)
                insulator((s * 0.487, 0, 6.004))
                curl(
                    [
                        (s * 0.49, 0, 6.207),
                        (s * 1.451, 0.129, 6.27),
                        (s * 1.458, 0, 7.271),
                    ],
                    0.033,
                    rubber,
                )
    if i == 2:
        for s in sides:
            for t in sides:
                beam(
                    (s * 2.141, t * 1.631, 0),
                    (s * 0.248, t * 0.228, 14.562),
                    0.199,
                    gun,
                )
                box((s * 2.14, t * 1.626, 0.267), (0.77, 0.76, 0.567), gray)
                if detail(
                    "Alternating lattice panels, side braces and foundation embeds"
                ):
                    for j in range(6):
                        a, b = j / 6, (j + 1) / 6
                        beam(
                            (s * (2.14 - 1.89 * a), t * (1.611 - 1.388 * a), 14.56 * a),
                            (
                                -s * (2.14 - 1.89 * b),
                                t * (1.611 - 1.388 * b),
                                14.56 * b,
                            ),
                            0.091,
                            steel,
                        )
                        beam(
                            (s * (2.14 - 1.89 * a), t * (1.611 - 1.388 * a), 14.56 * a),
                            (
                                s * (2.14 - 1.89 * b),
                                -t * (1.611 - 1.388 * b),
                                14.56 * b,
                            ),
                            0.089,
                            gun,
                        )
            for j in range(3):
                x = 2.691 + (j % 2) * 0.618
                z = 9.128 + j * 2.072
                beam((0, 0, z), (s * x, 0, z), 0.208, gun)
                beam((s * 0.707, 0, z - 1.142), (s * x, 0, z), 0.139, gun)
                with at((s * x, 0, z - 0.073), (P, 0, 0), scale=2):
                    insulator(O)
        ell((0, 0, 14.713), 0.174, red)
    if i == 3:
        for j, x in enumerate(row(4, 0.716)):
            path = bez(
                [
                    (x, -9, 0),
                    (x, -1.736, -1.711 - 0.268 * j),
                    (x, 1.761, -1.638 - 0.268 * j),
                    (x, 9, 0),
                ],
                28,
            )
            tube(path, 0.037, rubber, n=7)
            if detail("Bundled cable rings, glass ends and two marker buoys"):
                for s in sides:
                    insulator((x, s * 9, -0.311))
                if j == 0:
                    for k in (9, 19):
                        ell(path[k], 0.268, orange)
        socket("Start", (0, -9, 0))
        socket("End", (0, 9, 0))
        note(ground=0)
    if i == 4:
        cyl((0, 0, 0.411), 0.181, 0.827, red)
        cyl((0, 0, 0.761), 0.242, 0.108, cherry)
        ell((0, 0, 0.827), (0.216, 0.216, 0.127), red)
        for s in sides:
            cyl((0.242 * s, 0, 0.538), 0.122, 0.237, red, X)
        if detail("Hexagonal caps, brass valve stem and chained safety cover"):
            cyl((0, 0, 0.066), 0.267, 0.112, gun)
            cyl((0, 0, 0.977), 0.074, 0.138, brass, n=6)
            disk((0, -0.172, 0.489), 0.148, 0.177, iron)
            for s in sides:
                cyl((0.32 * s, 0, 0.539), 0.147, 0.063, cherry, X)
                cyl((0.371 * s, 0, 0.537), 0.064, 0.084, gilt, X, n=6)
                curl(
                    [
                        (0.299 * s, 0, 0.444),
                        (0.411 * s, -0.18, 0.099),
                        (0.166 * s, -0.189, 0.091),
                        (0, -0.223, 0.426),
                    ],
                    0.013,
                    brass,
                )
            for x, y in circle(7):
                bolt((x * 0.22, y * 0.219, 0.134), 0.023, Z)
    if i in (5, 6):
        w, d, h = (2.411, 1.576, 2.34) if i == 5 else (1.031, 0.504, 1.333)
        box((0, 0, h * 0.473), (w, d, h * 0.931), green if i == 5 else gray, 0.051)
        box((0, 0, h * 0.953), (w + 0.143, d + 0.141, 0.191), pine if i == 5 else steel)
        for s in sides:
            with part("Door_" + str((s + 1) // 2), (s * w * 0.477, -d / 2, h * 0.461)):
                box(
                    (s * w * 0.239, -d / 2, h * 0.471),
                    (w * 0.466, 0.086, h * 0.851),
                    teal if i == 5 else fog,
                )
                if detail("Cabinet louvres, caution pictogram and stainless pulls"):
                    box(
                        (s * 0.076, -d / 2 - 0.089, h * 0.434),
                        (0.054, 0.067, 0.229),
                        gun,
                    )
                    for z in row(4, h * 0.049):
                        box(
                            (s * w * 0.286, -d / 2 - 0.041, h * 0.221 + z),
                            (w * 0.271, 0.123, 0.032),
                            slate,
                        )
                    if s < 0:
                        poly(
                            [
                                (-0.412 * w, h * 0.574),
                                (-0.091 * w, h * 0.574),
                                (-0.239 * w, 0.82 * h),
                            ],
                            d / 2 + 0.059,
                            0.051,
                            gold,
                            F,
                        )
        if i == 5:
            for x in row(4, 0.533):
                with at((x, 0.33, h), (0, 0, 0), scale=2.078):
                    insulator(O)
            for y in row(6, 0.19):
                box((w / 2, y, 0.919), (0.397, 0.073, 1.284), gun)
    if i == 7:
        box(O, (1.189, 0.771, 0.08), iron)
        for x in row(12, 0.091):
            box((x, 0, 0.047), (0.031, 0.681, 0.074), gun)
        if detail("Cast frame, cross ribs, screw heads and embossed key"):
            for y in row(3, 0.329):
                box((0, y, 0.064), (1.14, 0.053, 0.065), steel)
            for s in sides:
                box((s * 0.561, 0, 0.071), (0.073, 0.759, 0.063), gun)
                for t in sides:
                    bolt((s * 0.558, t * 0.323, 0.119), 0.037, Z)
    if i == 8:
        box((0, 0.124, 0.783), (0.389, 0.397, 1.557), stone, 0.074)
        box((0, -0.229, 0.246), (0.877, 1.093, 0.483), gray, 0.112)
        box((0, -0.317, 0.497), (0.693, 0.676, 0.039), pane)
        tube(
            [
                (0, -0.069, 1.284),
                (0, -0.34, 1.281),
                (0, -0.424, 1.216),
                (0, -0.428, 1.11),
            ],
            0.06,
            brass,
        )
        if detail("Brass cross tap, shield, reservoir rim and ripples"):
            disk((0, -0.084, 1.263), 0.167, 0.089, copper)
            cyl((0, -0.227, 1.341), 0.029, 0.169, gilt)
            cyl((0, -0.227, 1.438), 0.033, 0.261, brass, X)
            for k in (1, 2):
                ring((0, -0.421, 0.519), 0.096 * k, 0.011, aqua)
    if i == 9:
        mast(1.146, iron, 0.064)
        box((0, 0, 1.34), (0.416, 0.269, 0.537), teal, 0.087)
        disk((0, 0, 1.611), 0.25, 0.274, teal)
        gauge((0, -0.156, 1.592), 0.193)
        box((0, -0.138, 1.292), (0.211, 0.034, 0.04), ink)
        cyl((0, -0.168, 1.184), 0.062, 0.056, brass, Y)


def bench(p=O, w=1.971, c=oak, frame=green, back=True):
    with at(p):
        for x in row(2, w * 0.771):
            for s in sides:
                beam((x, 0.313 * s, 0.016), (x, 0.199 * s, 0.502), 0.086, frame)
            box((x, 0, 0.441), (0.119, 0.776, 0.096), frame)
            if back:
                beam((x, 0.241, 0.366), (x, 0.411, 1.141), 0.089, frame)
                tube(
                    [(x, 0.312, 0.784), (x, -0.219, 0.774), (x, -0.288, 0.533)],
                    0.038,
                    frame,
                )
        planks((0, 0, 0.516), (w, 0.631, 0.081), c, 5, False)
        if back:
            for j in range(3):
                box(
                    (0, 0.297 + 0.042 * j, 0.741 + 0.166 * j),
                    (w, 0.076, 0.146),
                    tone(c, 1 + j * 0.039),
                    0.017,
                    (-0.214, 0, 0),
                )
        if detail("Slatted seat, plated end shoes and exposed fasteners"):
            for x in row(2, w * 0.771):
                for s in sides:
                    box((x, 0.307 * s, 0.027), (0.183, 0.192, 0.057), gun)
                    bolt((x, 0.218 * s, 0.557), 0.022, Z)
                if back:
                    for j in range(3):
                        bolt((x, 0.242 + 0.042 * j, 0.731 + 0.166 * j), 0.017, Y)


def timetable(p, w, h):
    with at(p):
        box(O, (w, 0.093, h), ivory)
        for j, x in enumerate(row(3, w * 0.281)):
            box(
                (x, -0.071, h * 0.331),
                (w * 0.239, 0.036, h * 0.111),
                [red, blue, teal][j],
            )
            for z in row(6, h * 0.092):
                box(
                    (x, -0.058, z - h * 0.081),
                    (w * (0.221 if z > 0 else 0.189), 0.027, h * 0.022),
                    slate,
                )


def public_clock(p, h=3.712):
    with at(p):
        mast(h, teal, 0.137)
        for s in sides:
            box((s * 0.096, 0, 0.487), (0.103, 0.131, 0.984), green)
        disk((0, 0, h), 0.727, 0.344, pine)
        for j in range(2):
            with at((0, 0, h), (0, 0, j * P)):
                clockface((0, -0.184, 0), 0.667)
        cyl((0, 0, h + 0.721), 0.211, 0.191, brass)
        ell((0, 0, h + 0.876), 0.114, gilt)


@group(
    "town",
    "park_bench stone_seat bus_shelter tram_stop ticket_machine lamp_clock phone_box news_stand bike_rack pavement_cafe sidewalk_board public_map",
)
def street_furniture(i, name):
    if i == 0:
        bench()
    if i == 1:
        for s in sides:
            box((s * 0.846, 0, 0.244), (0.386, 0.689, 0.481), gray, 0.051)
            box((s * 0.844, 0, 0.094), (0.524, 0.816, 0.149), stone)
        box((0, 0, 0.513), (2.312, 0.714, 0.188), stone, 0.064)
        if detail("Curved cushion ends, raked grooves and anchor plates"):
            for s in sides:
                box((s * 1.079, 0, 0.651), (0.173, 0.744, 0.193), cream, 0.067)
            for x in row(7, 0.266):
                box((x, 0, 0.616), (0.231, 0.639, 0.051), honey)
    if i == 2:
        for s in sides:
            x = s * 2.322
            for t in sides:
                box((x, t * 0.937, 1.354), (0.124, 0.122, 2.704), teal)
            box((x, 0, 1.399), (0.064, 1.806, 2.271), glass)
            box((x, 0, 0.344), (0.111, 1.84, 0.506), blue)
            box((x, 0, 1.371), (0.096, 1.848, 0.106), lemon)
        box((0, 0.961, 1.441), (4.587, 0.074, 2.452), glass)
        box((0, 0.928, 1.425), (4.644, 0.138, 0.119), orange)
        box((0, 0, 2.748), (5.142, 2.422, 0.224), teal, 0.081)
        bench((-0.823, 0.271, 0.001), 2.429, honey, gun)
        if detail("Bus information, stop flag, interior lighting and glass etching"):
            timetable((1.461, 0.814, 1.613), 1.074, 1.54)
            box((0, 0, 2.621), (3.071, 0.269, 0.059), lamp)
            enamel((-1.828, -1.204, 2.949), (1.343, 0.111, 0.631), navy)
            letter((-1.843, -1.281, 2.942), 0.411, "B")
    if i == 3:
        mast(3.179, green, 0.089)
        disk((0, -0.156, 2.924), 0.463, 0.212, gold)
        disk((0, -0.267, 2.93), 0.381, 0.071, green)
        letter((0, -0.317, 2.924), 0.432, "T")
        timetable((0, -0.126, 1.662), 0.738, 1.274)
        for s in sides:
            box((s * 0.396, -0.13, 1.651), (0.046, 0.13, 1.343), green)
    if i == 4:
        box((0, 0, 0.952), (0.944, 0.752, 1.913), gold, 0.119, k=2)
        box((0, -0.369, 1.356), (0.809, 0.112, 0.893), iron)
        box((-0.086, -0.446, 1.496), (0.481, 0.066, 0.376), aqua)
        box((0, -0.342, 0.724), (0.679, 0.216, 0.288), coal)
        if detail("Card reader, payment keypad and protruding ticket"):
            for x in row(3, 0.133):
                for z in row(2, 0.109):
                    box((x - 0.067, -0.43, z + 1.133), (0.078, 0.033, 0.056), ivory)
            box((0.283, -0.45, 1.497), (0.157, 0.069, 0.061), brass)
            box((0, -0.469, 0.689), (0.335, 0.211, 0.059), white, 0.016, (0.277, 0, 0))
            box((0, 0, 1.919), (0.991, 0.881, 0.127), navy)
    if i == 5:
        public_clock(O)
    if i == 6:
        box((0, 0, 0.113), (1.329, 1.384, 0.221), red)
        for s in sides:
            for t in sides:
                box((s * 0.568, t * 0.592, 1.297), (0.167, 0.159, 2.328), cherry)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                box((0, -0.583, 1.283), (0.997, 0.082, 2.058), glass)
                for x in row(2, 0.331):
                    box((x, -0.631, 1.398), (0.046, 0.044, 1.88), red)
                for z in row(5, 0.391):
                    box((0, -0.634, 1.374 + z), (0.995, 0.044, 0.052), red)
                if detail(
                    "Payphone, raised roof dome, enamel legend panels and door pull"
                ):
                    box((0, -0.597, 0.347), (1.122, 0.121, 0.314), cherry)
                    box((0, -0.636, 2.417), (1.143, 0.176, 0.312), cream)
        box((0, 0, 2.646), (1.442, 1.419, 0.197), red)
        ell((0, 0, 2.701), (0.664, 0.662, 0.241), red, q=0.784)
        box((0, 0.389, 1.36), (0.519, 0.224, 0.706), gun)
        tube(
            [
                (-0.074, 0.247, 1.52),
                (-0.226, 0.147, 1.581),
                (-0.381, 0.14, 1.288),
                (-0.237, 0.209, 1.167),
            ],
            0.061,
            iron,
        )
        box((0.412, -0.697, 1.02), (0.071, 0.124, 0.372), brass)
    if i == 7:
        box((0, 0, 0.921), (2.896, 1.797, 1.773), green)
        for s in sides:
            for t in sides:
                box((s * 1.347, t * 0.773, 1.843), (0.117, 0.133, 2.198), pine)
        hip((0, 0, 2.839), 3.021, 1.811, 1.122, teal)
        box((0, -0.924, 1.783), (3.117, 0.562, 0.146), oak)
        if detail("Front racks of folded newspapers, postcard rows and counter awning"):
            awning((0, -0.849, 2.884), 3.211, 1.123, green)
            for j in range(3):
                box((0, -1.094, 0.386 + 0.422 * j), (2.838, 0.482, 0.096), wood)
                for k, x in enumerate(row(7, 0.384)):
                    box(
                        (x, -1.076, 0.619 + 0.422 * j),
                        (0.328, 0.087, 0.459),
                        [white, sky, cream, blush][(k + 3 * j) % 4],
                        0.017,
                        (-0.314, 0, 0),
                    )
                    box((x, -1.123, 0.717 + 0.422 * j), (0.227, 0.029, 0.037), navy)
    if i == 8:
        for y in row(2, 0.592):
            box((0, y, 0.031), (3.349, 0.131, 0.087), gun)
        for j, x in enumerate(row(6, 0.602)):
            with at((x, 0, 0), (0, 0, P / 2)):
                for s in sides:
                    cyl((s * 0.294, 0, 0.311), 0.047, 0.579, steel)
                arc((0, 0, 0.582), 0.297, 0.047, steel)
                if detail("Painted top grips, foot collars and bolts"):
                    arc((0, 0, 0.582), 0.297, 0.058, teal, 0.191 * P, 0.81 * P)
                    for s in sides:
                        cyl((s * 0.29, 0, 0.103), 0.082, 0.079, iron)
    if i == 9:
        cyl((0, 0, 0.397), 0.074, 0.794, teal)
        cyl((0, 0, 0.051), 0.404, 0.103, gun)
        cyl((0, 0, 0.833), 0.579, 0.095, white)
        for j in sides:
            with at((j * 0.848, 0, 0), (0, 0, -j * P / 2)):
                tapered_legs(0.327, 0.34, 0.464, 0.046, green, 0.049)
                box((0, 0, 0.472), (0.517, 0.512, 0.079), oak)
                for s in sides:
                    box((s * 0.212, 0.229, 0.751), (0.057, 0.067, 0.623), green)
                box((0, 0.232, 0.938), (0.477, 0.082, 0.214), honey)
        if detail("Coffee cups, saucers, spoons and red tablecloth stripe"):
            for s in sides:
                cyl((s * 0.309, 0, 0.899), 0.127, 0.027, cream)
                cyl((s * 0.309, 0, 0.981), 0.073, 0.128, white)
                cyl((s * 0.31, 0, 1.047), 0.056, 0.014, umber)
                arc(
                    (s * 0.308 + 0.069, 0, 0.979),
                    0.048,
                    0.011,
                    white,
                    -P * 0.5,
                    P * 0.5,
                )
            box((0, 0, 0.885), (0.256, 1.164, 0.016), red)
    if i == 10:
        for s in sides:
            with at((0, s * 0.181, 0.604), (0.309 * s, 0, 0)):
                box(O, (0.774, 0.079, 0.986), pine)
                for t in sides:
                    box((t * 0.379, 0, -0.041), (0.083, 0.121, 1.19), wood)
                    box((0, 0, t * 0.483), (0.783, 0.116, 0.073), oak)
                if detail("Chalk cup drawing, menu rules, hinges and spreader bar"):
                    for j in range(3):
                        box(
                            (-0.044, -0.044, -0.082 - 0.098 * j),
                            (0.463 - j * 0.033, 0.018, 0.026),
                            ivory,
                        )
                    box((-0.037, -0.043, 0.223), (0.264, 0.019, 0.191), ivory, 0.021)
                    arc((0.103, -0.046, 0.233), 0.078, 0.018, ivory, -P * 0.5, P * 0.5)
                    for t in sides:
                        cyl((t * 0.379, 0, 0.082), 0.017, 0.579, brass, Y)
    if i == 11:
        for s in sides:
            with at((s * 1.173, 0, 0)):
                mast(2.546, pine, 0.112)
        enamel((0, -0.077, 1.681), (2.474, 0.168, 1.666), mint)
        if detail("Map roads, river relief, location dots and you-are-here pin"):
            tube(
                [
                    (-0.912, -0.188, 2.436),
                    (-0.577, -0.188, 1.823),
                    (0.167, -0.188, 1.721),
                    (0.796, -0.188, 0.962),
                ],
                0.078,
                blue,
            )
            tube(
                [
                    (-1.106, -0.213, 1.156),
                    (-0.569, -0.211, 1.577),
                    (0.49, -0.218, 1.552),
                    (0.553, -0.223, 2.37),
                ],
                0.044,
                cream,
            )
            for x, z in [
                (-0.79, 1.973),
                (0.482, 1.569),
                (0.817, 1.417),
                (-0.593, 1.641),
            ]:
                disk((x, -0.281, z), 0.109, 0.081, orange)
            star((0.473, -0.312, 1.561), 0.19, red)
            box((0, 0, 2.628), (2.823, 0.774, 0.181), green)


@group(
    "mail",
    "rural_mailbox pillar_box parcel_locker newspaper_box litter_bin wheelie_bin recycling_station dumpster",
)
def mail(i, name):
    if i == 0:
        box((0, 0, 0.583), (0.139, 0.154, 1.174), wood)
        box((0, 0, 1.088), (0.503, 0.991, 0.141), oak)
        box((0, 0, 1.337), (0.426, 0.857, 0.386), blue)
        disk((0, 0, 1.534), 0.216, 0.864, blue)
        with part("Flap", (0, -0.443, 1.163)):
            box((0, -0.446, 1.332), (0.443, 0.043, 0.381), sky)
            disk((0, -0.451, 1.521), 0.218, 0.053, sky)
            box((0, -0.492, 1.679), (0.164, 0.101, 0.049), gun)
        if detail("Pivoting red flag, rivets, door lip and angled timber support"):
            with part("Flag", (0.227, -0.123, 1.411)):
                box((0.249, -0.124, 1.654), (0.044, 0.056, 0.517), red)
                box((0.249, -0.039, 1.863), (0.046, 0.208, 0.131), red)
                disk((0.269, -0.126, 1.427), 0.067, 0.081, chrome, X)
            beam((0, 0.029, 0.733), (0, 0.416, 1.094), 0.088, wood)
    if i == 1:
        cyl((0, 0, 0.683), 0.37, 1.359, red)
        cyl((0, 0, 0.141), 0.416, 0.283, gun)
        cyl((0, 0, 1.417), 0.439, 0.178, cherry)
        ell((0, 0, 1.502), (0.424, 0.424, 0.141), red)
        if detail("Mail slot hood, collection notice and ornamental post crest"):
            box((0, -0.359, 1.102), (0.512, 0.123, 0.113), ink)
            box((0, -0.419, 1.191), (0.598, 0.153, 0.061), red)
            box((0, -0.359, 0.731), (0.292, 0.053, 0.401), cream)
            star((0, -0.398, 0.771), 0.119, brass)
            ring((0, 0, 1.306), 0.377, 0.031, gilt)
    if i == 2:
        box((0, 0, 1.209), (3.51, 0.916, 2.417), navy)
        for j, x in enumerate(row(5, 0.674)):
            n = [3, 4, 2, 4, 5][j]
            for k, z in enumerate(row(n, 2.219 / n)):
                box(
                    (x, -0.467, z + 1.21),
                    (0.646, 0.084, 2.219 / n - 0.026),
                    orange if j == 2 else sky if j % 2 else blue,
                )
                if detail("Locker status lights, address cards and unlock terminal"):
                    box((x - 0.232, -0.522, z + 1.212), (0.044, 0.031, 0.104), mint)
                    if j != 2:
                        box(
                            (x + 0.154, -0.521, z + 1.231), (0.161, 0.027, 0.071), ivory
                        )
        box((0, -0.538, 1.63), (0.47, 0.174, 0.58), coal)
        box((0, -0.637, 1.683), (0.381, 0.056, 0.369), aqua)
    if i == 3:
        box((0, 0, 0.371), (0.607, 0.432, 0.741), blue)
        box((0, 0, 1.103), (0.838, 0.613, 0.887), navy, 0.079)
        box((0, -0.317, 1.166), (0.666, 0.056, 0.536), ice)
        if detail("Folded newspaper stack, headline bars and coin wheel"):
            for j in range(4):
                box((0, -0.327, 0.946 + j * 0.093), (0.514, 0.054, 0.077), cream)
            box((-0.07, -0.366, 1.337), (0.339, 0.019, 0.077), ink)
            disk((0, -0.338, 0.821), 0.063, 0.051, steel)
            box((0, 0, 1.568), (0.946, 0.676, 0.094), blue)
    if i == 4:
        cyl((0, 0, 0.491), 0.283, 0.981, green, r2=0.354)
        cyl((0, 0, 0.996), 0.31, 0.021, coal)
        for z, r in ((0.057, 0.284), (0.947, 0.354)):
            ring((0, 0, z), r, 0.051, pine)
        if detail("Tapered standing slats, metal lip and arched rain cover"):
            for a, b in circle(15):
                stick(
                    (a * 0.276, b * 0.276, 0.079),
                    (a * 0.349, b * 0.35, 0.941),
                    0.032,
                    pine,
                    n=7,
                )
            ell((0, 0, 1.278), (0.43, 0.428, 0.122), teal)
            for s in sides:
                box((s * 0.331, 0, 1.109), (0.061, 0.082, 0.303), gun)
    if i in (5, 7):
        w, d, h = (0.688, 0.787, 1.106) if i == 5 else (2.371, 1.431, 1.37)
        c = green if i == 5 else blue
        box((0, 0, h * 0.556), (w, d, h * 0.853), c, 0.079)
        for s in sides:
            for t in ([1] if i == 5 else sides):
                disk((s * w * 0.433, t * d * 0.316, 0.143), 0.141, 0.128, tire, X)
            box(
                (w * 0.296 * s, -d / 2, h * 0.554),
                (0.086, 0.086, h * 0.733),
                tone(c, 0.861),
            )
        with part("Lid", (0, d * 0.5, h)):
            box(
                (0, 0, h),
                (w + 0.111, d + 0.122, 0.119),
                pine if i == 5 else navy,
                0.044,
            )
            if detail("Ribbed lid, handle loops, wheel bosses and metal hinge"):
                for x in row(3 if i == 5 else 7, w / (4 if i == 5 else 8)):
                    box((x, 0, h + 0.067), (0.069, d * 0.908, 0.087), tone(c, 0.743))
                box((0, -d * 0.528, h), (0.346, 0.171, 0.139), tire)
                cyl((0, d * 0.5, h + 0.058), 0.061, w + 0.217, iron, X)
        if i == 7:
            for s in sides:
                box((s * w * 0.5, -0.044, h * 0.701), (0.219, d * 0.733, 0.312), gun)
    if i == 6:
        for j, x in enumerate(row(3, 0.939)):
            with at((x, 0, 0)):
                box(
                    (0, 0, 0.517),
                    (0.894, 0.834, 1.017),
                    [green, blue, orange][j],
                    0.112,
                )
                cyl((0, 0, 1.097), 0.414, 0.197, ivory, r2=0.311)
                cyl((0, 0, 1.196), 0.212, 0.032, coal)
                if detail(
                    "Separate bin apertures, category marks and raised front labels"
                ):
                    if j == 0:
                        bottle((0, -0.419, 0.347), 0.112, 0.471, ivory, white, False)
                    if j == 1:
                        for s in sides:
                            box(
                                (s * 0.071, -0.443, 0.498),
                                (0.272, 0.079, 0.436),
                                white,
                                0.008,
                                (0, 0.219 * s, 0),
                            )
                    if j == 2:
                        cyl((0, -0.456, 0.479), 0.147, 0.362, steel)
        box((0, 0, 0.063), (3.071, 1.068, 0.132), iron)


def simple_plants(p, w, n=5, c=red):
    with at(p):
        for j, x in enumerate(row(n, w / n)):
            with at((x, 0.071 * cos(j * 4.386), 0.033), (0, 0, j * 2.399)):
                tuft(O, 0.381, 5, leaf)
                stick(O, (0.092, 0, 0.426), 0.019, green)
                flower(
                    (0.091, 0, 0.412 + 0.061 * sin(2.361 * j)),
                    0.131,
                    c if j % 3 else white,
                    k=6,
                    rot=(0.719, -0.291, 0),
                )


@group(
    "park",
    "valley_fountain picnic_table swings play_slide seesaw climbing_dome park_planter birdbath gazebo_well bandstand park_bicycle garden_sundial",
)
def park(i, name):
    if i == 0:
        cyl((0, 0, 0.199), 2.179, 0.391, stone, n=24, b=0.111)
        cyl((0, 0, 0.412), 1.941, 0.082, aqua, n=24)
        ring((0, 0, 0.501), 2.031, 0.192, cream, n=28)
        lathe(
            O,
            [
                (0.641, 0.323),
                (0.694, 0.672),
                (0.369, 0.781),
                (0.262, 1.526),
                (0.527, 1.686),
                (0.991, 1.861),
                (1.094, 2.102),
                (0.961, 2.116),
                (0.573, 1.886),
            ],
            ivory,
            n=22,
        )
        cyl((0, 0, 2.081), 0.964, 0.061, aqua, n=22)
        if detail("Arcing water jets, finial, stone panels and ripples"):
            ell((0, 0, 2.292), 0.273, gilt)
            for j, (x, y) in enumerate(circle(8)):
                a, b = x * 1.564, y * 1.564
                curl(
                    [
                        (0.364 * x, 0.364 * y, 2.094),
                        (x * 1.136, y * 1.139, 3.441),
                        (a, b, 1.556),
                        (a, b, 0.442),
                    ],
                    0.039,
                    ice,
                    k=14,
                    n=6,
                )
                ring((a, b, 0.464), 0.194, 0.022, white, n=12, k=5)
                ell((x * 2.156, y * 2.156, 0.303), 0.103, wood)
    if i == 1:
        planks((0, 0, 0.864), (2.489, 1.051, 0.093), honey, 5, False)
        for s in sides:
            x = 1.021 * s
            for t in sides:
                beam((x, t * 0.814, 0.062), (x, t * 0.231, 0.854), (0.097, 0.134), wood)
            box((x, 0, 0.402), (0.121, 2.117, 0.108), wood)
            planks((0, s * 0.906, 0.483), (2.491, 0.419, 0.078), oak, 2, False)
            if detail("Through bolts, under-table beam and triangular end braces"):
                beam((0, 0, 0.807), (x, 0, 0.417), 0.103, wood)
                for t in sides:
                    bolt((x + s * 0.078, t * 0.574, 0.411), 0.046, X)
        box((0, 0, 0.754), (2.19, 0.209, 0.123), bark)
    if i == 2:
        for s in sides:
            for t in sides:
                stick((s * 2.04, t * 1.065, 0), (s * 1.941, 0, 3.213), 0.091, teal)
        cyl((0, 0, 3.216), 0.099, 4.251, gold, X)
        for s in sides:
            with part("Swing_" + str((s + 1) // 2), (s * 0.846, 0, 3.213)):
                box(
                    (s * 0.846, 0, 0.628),
                    (0.783, 0.437, 0.112),
                    red if s < 0 else blue,
                    0.044,
                )
                for t in sides:
                    cyl((s * 0.846 + t * 0.339, 0, 1.936), 0.027, 2.583, steel)
                    if detail("Swing couplings, seat edges, hand loops and cross ties"):
                        ring((s * 0.846 + t * 0.339, 0, 3.185), 0.113, 0.041, iron, X)
                        cyl((s * 0.846 + t * 0.339, 0, 1.056), 0.041, 0.477, gold)
            cyl((1.996 * s, 0, 1.141), 0.057, 1.423, orange, Y)
    if i == 3:
        path = bez(
            [
                (-1.961, 0, 0.171),
                (0.083, 0, 0.116),
                (0.073, 0, 2.296),
                (1.361, 0, 2.249),
            ],
            21,
        )
        for a, b in zip(path, path[1:]):
            beam(a, b, (0.978, 0.097), gold, 0.033)
        for s in sides:
            tube([(x, 0.463 * s, z + 0.08) for x, y, z in path], 0.092, red)
            stick((1.113, 0.437 * s, 0), (1.113, 0.439 * s, 2.309), 0.061, iron)
            tube(
                [
                    (1.125, s * 0.456, 2.23),
                    (1.203, s * 0.456, 2.784),
                    (1.751, s * 0.456, 2.781),
                    (2.261, s * 0.456, 0),
                ],
                0.068,
                teal,
            )
        box((1.421, 0, 2.247), (0.718, 1.057, 0.14), red)
        if detail("Ladder rungs, rubber foot shoes and side handle balls"):
            for z in row(7, 0.309):
                cyl((2.249 - 0.182 * (z + 1.139), 0, z + 1.139), 0.049, 0.911, teal, Y)
            for s in sides:
                ell((1.197, 0.458 * s, 2.766), 0.109, red)
    if i == 4:
        for s in sides:
            poly(
                [(-0.571, 0), (0.571, 0), (0.132, 0.813), (-0.132, 0.813)],
                s * 0.276,
                0.221,
                blue,
                F,
            )
        with part("Balance", (0, 0, 0.693)):
            with at((0, 0, 0.692), (0, -0.211, 0)):
                box(O, (3.821, 0.269, 0.149), honey)
                cyl(O, 0.121, 0.858, gun, Y)
                for s in sides:
                    box(
                        (s * 1.587, 0, 0.105),
                        (0.527, 0.553, 0.113),
                        gold if s > 0 else red,
                        0.049,
                    )
                    if detail("Handles, grip sheaths, bumpers and pivot bosses"):
                        cyl((1.166 * s, 0, 0.253), 0.049, 0.468, teal)
                        cyl((1.166 * s, 0, 0.467), 0.061, 0.668, green, Y)
                        cyl((s * 1.627, 0, -0.123), 0.209, 0.289, tire, Y)
    if i == 5:
        for j in range(6):
            with at((0, 0, 0.166), (0, 0, j * P / 6)):
                arc(
                    O,
                    1.613,
                    0.058,
                    [orange, red, gold, teal, blue, lime][j],
                    0,
                    P,
                    F,
                    n=16,
                )
        if detail("Latitude rungs, bolted foot pads and center disk"):
            for j, z in enumerate((0.499, 0.948, 1.332)):
                ring(
                    (0, 0, z + 0.166),
                    sqrt(1.613**2 - z * z),
                    0.064,
                    teal if j % 2 else gold,
                    n=16,
                )
            for x, y in circle(12):
                cyl((x * 1.61, y * 1.613, 0.109), 0.14, 0.211, gray)
            ell((0, 0, 1.776), 0.139, blue)
    if i == 6:
        box((0, 0, 0.331), (2.431, 0.843, 0.661), clay, 0.081)
        box((0, 0, 0.64), (2.563, 0.969, 0.189), cream, 0.043)
        box((0, 0, 0.736), (2.324, 0.768, 0.076), umber)
        if detail("Flower heads, inset panels and stone feet"):
            for s in sides:
                box((0.914 * s, 0, 0.042), (0.216, 0.911, 0.116), stone)
            simple_plants((0, 0, 0.738), 2.29, 8, rose)
            for x in row(4, 0.567):
                box((x, -0.421, 0.332), (0.463, 0.069, 0.283), honey)
    if i == 7:
        lathe(
            O,
            [
                (0.367, 0),
                (0.411, 0.144),
                (0.236, 0.196),
                (0.093, 0.937),
                (0.182, 1.057),
                (0.466, 1.134),
                (0.601, 1.231),
                (0.571, 1.324),
                (0.479, 1.291),
                (0.236, 1.166),
            ],
            stone,
        )
        cyl((0, 0, 1.282), 0.473, 0.041, aqua)
        if detail("Scalloped bowl lip, ripple and little brass bird"):
            ring((0, 0, 1.31), 0.551, 0.036, sand)
            ring((-0.118, -0.071, 1.304), 0.176, 0.013, ice)
            ell((0.391, -0.151, 1.481), (0.184, 0.104, 0.109), brass)
            ell((0.283, -0.161, 1.551), 0.091, gilt)
            stick((0.233, -0.151, 1.54), (0.119, -0.141, 1.502), 0.041, orange, 0.006)
            disk((0.247, -0.241, 1.576), 0.022, 0.018, ink)
    if i == 8:
        for j in range(3):
            for k in range(12):
                a = T * (k + 0.5 * (j % 2)) / 12
                box(
                    (0.883 * cos(a), 0.883 * sin(a), 0.199 + 0.392 * j),
                    (0.278, 0.449, 0.388),
                    stone if k % 2 else gravel,
                    0.042,
                    (0, 0, a),
                )
        ring((0, 0, 1.183), 0.897, 0.164, cream, n=24)
        cyl((0, 0, 0.151), 0.797, 0.082, pane)
        for s in sides:
            box((s * 0.91, 0, 1.722), (0.182, 0.163, 3.433), wood)
        gable((0, 0, 3.274), 2.374, 2.237, 1.034, red, wood, 0.207)
        with part("Spindle", (0, 0, 2.476)):
            cyl((0, 0, 2.467), 0.166, 2.451, bark, X)
            cyl((0, 0, 2.461), 0.189, 0.472, honey, X)
            box((1.231, 0, 2.189), (0.087, 0.117, 0.563), gun)
            cyl((1.387, 0, 1.941), 0.056, 0.342, oak, X)
        if detail("Rope and bucket with iron bands"):
            cyl((0.127, -0.181, 1.787), 0.023, 1.354, honey)
            cyl((0.127, -0.181, 0.862), 0.214, 0.436, oak, r2=0.269)
            ring((0.127, -0.18, 1.08), 0.262, 0.031, iron)
            arc((0.127, -0.181, 1.086), 0.259, 0.022, steel)
    if i == 9:
        cyl((0, 0, 0.211), 2.836, 0.408, stone, n=8)
        cyl((0, 0, 0.476), 2.732, 0.171, oak, n=8)
        for j, (x, y) in enumerate(circle(8)):
            with at((2.443 * x, 2.446 * y, 0.531), (0, 0, j * T / 8)):
                box((0, 0, 1.51), (0.186, 0.194, 3.098), ivory)
                for s in sides:
                    beam((0, 0, 2.382), (0, s * 0.671, 3.016), 0.107, white)
            if detail("Spindled railing with front stair opening and pavilion trim"):
                a = T * (j + 0.5) / 8
                if sin(a) > -0.866:
                    with at((2.249 * cos(a), 2.249 * sin(a), 0.558), (0, 0, a + P / 2)):
                        rail(O, 1.806, 0.976, white, 4)
        cyl((0, 0, 3.596), 3.021, 0.242, cream, n=8)
        cyl((0, 0, 4.479), 3.168, 1.673, teal, n=8, r2=0.168)
        ell((0, 0, 5.386), 0.164, gilt)
        for j in range(3):
            box((0, -3.221 + 0.312 * j, 0.089 + j * 0.152), (2.02, 0.413, 0.191), stone)
    if i == 10:
        for x in row(2, 1.163):
            ring((x, 0, 0.438), 0.396, 0.047, rubber, Y, n=28)
            ring((x, 0, 0.438), 0.363, 0.017, steel, Y)
            disk((x, 0, 0.438), 0.067, 0.193, gun)
            for u, v in circle(12):
                stick(
                    (x, 0, 0.439),
                    (x + 0.361 * u, 0, 0.438 + 0.361 * v),
                    0.0065,
                    steel,
                    n=5,
                )
        tube(
            [
                (-0.581, 0, 0.438),
                (-0.067, 0, 0.443),
                (0.348, 0, 0.973),
                (-0.186, 0, 0.916),
                (-0.581, 0, 0.438),
            ],
            0.034,
            teal,
        )
        tube([(0.583, 0, 0.441), (0.283, 0, 1.212), (0.466, 0, 1.291)], 0.037, chrome)
        stick((-0.067, 0, 0.389), (-0.223, 0, 1.143), 0.034, teal)
        ell((-0.267, 0, 1.146), (0.218, 0.149, 0.078), bark)
        cyl((0.466, 0, 1.291), 0.027, 0.581, gun, Y)
        if detail("Chain wheel, pedals, rear rack and wicker basket"):
            disk((-0.071, -0.049, 0.429), 0.131, 0.049, gun)
            for t in sides:
                box((-0.081 + 0.173 * t, 0.111 * t, 0.419), (0.079, 0.124, 0.036), iron)
                stick(
                    (-0.081, 0, 0.409),
                    (-0.081 + 0.173 * t, 0.091 * t, 0.419),
                    0.019,
                    steel,
                )
            basket((0.71, 0, 0.929), 0.22, 0.286, honey, False)
            box((-0.649, 0, 0.923), (0.474, 0.238, 0.053), teal)
            stick((-0.579, 0, 0.458), (-0.686, 0, 0.913), 0.019, gun)
    if i == 11:
        cyl((0, 0, 0.128), 0.577, 0.253, stone, n=8)
        cyl((0, 0, 0.743), 0.247, 1.066, cream, n=10)
        cyl((0, 0, 1.296), 0.697, 0.147, brass)
        poly([(-0.592, 1.372), (0.291, 1.37), (0.271, 1.952)], 0, 0.083, gun, F)
        if detail("Hour markings, bronze rim, plinth trim and gnomon rivet"):
            for a, b in circle(16):
                stick(
                    (a * 0.444, b * 0.441, 1.373),
                    (a * 0.601, b * 0.601, 1.373),
                    0.017,
                    ink,
                )
            ring((0, 0, 1.356), 0.678, 0.034, gilt)
            ring((0, 0, 0.319), 0.267, 0.061, sand)


def barrow_wheel(p, r=0.352):
    with at(p):
        ring(O, r, 0.053, rubber, X)
        ring(O, r * 0.868, 0.044, oak, X)
        for a, b in circle(10):
            stick(O, (0, a * r * 0.86, b * r * 0.86), 0.02, wood)
        cyl(O, 0.089, 0.218, iron, X)


def canopy(w, d, h, c):
    for s in sides:
        for t in sides:
            box((s * w * 0.461, t * d * 0.421, h / 2), (0.096, 0.091, h), wood)
    for t in sides:
        with at((0, 0, h + 0.427), (0, 0, (t + 1) * P * 0.5)):
            awning(O, w + 0.281, d * 0.712, c, 11, 0.401)
            box((0, -0.58 * d, -0.479), (w + 0.137, 0.111, 0.143), wood)
            for s in sides:
                stick(
                    (s * (w + 0.281) * 0.463, -0.017, -d * 0.564),
                    (s * w * 0.461, -0.421 * d, -0.634),
                    0.041,
                    gun,
                )
    if detail("Scalloped stall canvas, ridge hooks and post joints"):
        cyl((0, 0, h + 0.396), 0.083, w + 0.429, wood, X)
        for s in sides:
            for t in sides:
                bolt((s * w * 0.46, t * d * 0.467, h - 0.189), 0.041, Y)


@group(
    "market",
    "vegetable_stand pie_counter flower_cart umbrella_stall hotdog_cart lemonade_stall fish_barrel merchant_scales",
)
def market(i, name):
    if i in (0, 1, 5):
        w = [3.427, 2.844, 0, 0, 0, 2.177][i]
        canopy(w, 1.667, 2.614, green if i == 0 else red if i == 1 else gold)
        box((0, -0.481, 0.477), (w, 0.694, 0.957), wood)
        planks((0, -0.461, 0.996), (w + 0.121, 0.992, 0.081), oak, 4, False)
        for s in sides:
            box((s * w * 0.422, -0.849, 0.511), (0.147, 0.149, 0.951), bark)
        if i == 0:
            for j, x in enumerate(row(3, 1.029)):
                case((x, -0.517, 1.191), (0.979, 0.747, 0.318), sand, False, False)
                for y in row(3, 0.239):
                    for z in row(4, 0.236):
                        ell(
                            (x + z, -0.499 + y, 1.294 + (j % 2) * 0.058),
                            (0.129, 0.123, 0.143),
                            [red, orange, green][j],
                            n=9,
                            m=5,
                        )
        if i == 1:
            for x in row(3, 0.853):
                cyl((x, -0.422, 1.124), 0.262, 0.16, wood, r2=0.332)
                cyl((x, -0.422, 1.224), 0.31, 0.058, rose)
                for s in sides:
                    for u in row(5, 0.114):
                        box(
                            (
                                x + u if s == 1 else x,
                                -0.429 if s == 1 else -0.429 + u,
                                1.266 + s * 0.019,
                            ),
                            (
                                0.064 if s == 1 else 0.539 - 4 * u * u,
                                0.541 - 4 * u * u if s == 1 else 0.064,
                                0.049,
                            ),
                            honey,
                        )
                ring((x, -0.421, 1.272), 0.304, 0.044, sand)
        if i == 5:
            pitcher((-0.537, -0.48, 1.039), 0.257, 0.591, lemon)
            for x in row(4, 0.239):
                cyl((0.269 + x, -0.701, 1.198), 0.074, 0.334, cream, r2=0.108)
            disk((0, -0.842, 0.521), 0.319, 0.137, lemon)
            for a, b in circle(8):
                stick(
                    (0, -0.921, 0.523),
                    (a * 0.277, -0.921, 0.523 + b * 0.276),
                    0.016,
                    white,
                )
    if i in (2, 4):
        for s in sides:
            barrow_wheel((s * 0.951, 0, 0.423), 0.411)
            stick((s * 0.716, 0.137, 0.659), (s * 0.733, 1.041, 1.069), 0.047, wood)
        cyl((0, 0, 0.423), 0.069, 2.034, gun, X)
        box((0, 0, 0.681), (1.771, 1.119, 0.473), teal if i == 2 else red)
        box((0, 0, 0.934), (1.961, 1.247, 0.119), honey if i == 2 else steel)
        if i == 2:
            for j, x in enumerate(row(3, 0.593)):
                for s in sides:
                    pot((x, s * 0.291, 0.991), 0.231, 0.461, clay)
                    simple_plants((x, 0.293 * s, 1.41), 0.552, 3, [pink, gold, rose][j])
            if detail("Banner and end hooks"):
                bunting((-0.863, -0.621, 0.811), (0.86, -0.621, 0.818), 6)
        else:
            cyl((-0.679, 0.44, 1.9), 0.052, 1.996, iron)
            cyl((-0.671, 0.447, 2.691), 1.127, 0.471, red, n=12, r2=0.131)
            for x in row(4, 0.296):
                ell((x, -0.131, 1.132), (0.143, 0.309, 0.111), cream)
                ell((x, -0.126, 1.187), (0.063, 0.335, 0.084), wood)
            if detail("Condiment squeeze bottles, rail and red-white umbrella panels"):
                for s in sides:
                    bottle(
                        (0.483 + s * 0.181, 0.369, 1.019),
                        0.111,
                        0.389,
                        gold if s > 0 else red,
                        white,
                        False,
                    )
                ring((-0.669, 0.443, 2.473), 1.108, 0.056, white)
    if i == 3:
        legs_table(O, 2.938, 1.462, 1.036, wood, oak)
        cyl((0, 0, 1.731), 0.062, 3.439, steel)
        cyl((0, 0, 3.176), 2.055, 0.724, blue, n=16, r2=0.132)
        if detail("Striped canvas panels, rib tips, counter boxes and weighted stand"):
            for j in range(8):
                a, b = T * j / 8, T * j / 8 + P / 8
                mesh(
                    [
                        (0.096 * cos(a), 0.096 * sin(a), 3.556),
                        (2.064 * cos(a), 2.064 * sin(a), 2.83),
                        (2.064 * cos(b), 2.064 * sin(b), 2.83),
                        (0.096 * cos(b), 0.096 * sin(b), 3.556),
                    ],
                    [(0, 1, 2, 3)],
                    ivory,
                )
            for s in sides:
                case((0.754 * s, 0, 1.226), (1.165, 1.229, 0.381), oak, False, False)
            cyl((0, 0, 0.093), 0.621, 0.192, gun)
    if i == 6:
        lathe(
            O,
            [
                (0.491, 0),
                (0.594, 0.532),
                (0.531, 1.114),
                (0.496, 1.104),
                (0.489, 0.846),
            ],
            oak,
            n=18,
            flat=True,
        )
        for z, r in ((0.131, 0.547), (0.631, 0.612), (1.076, 0.562)):
            ring((0, 0, z), r, 0.049, iron)
        for j, x in enumerate(row(4, 0.226)):
            ell((x, 0, 1.027), (0.117, 0.349, 0.092), sky if j % 2 else steel)
            if detail("Finned catch nestled on crushed ice"):
                for t in sides:
                    ell(
                        (x + 0.047 * t, 0.316, 1.043),
                        (0.07, 0.147, 0.028),
                        navy,
                        (0, 0, 0.389 * t),
                    )
                ell((x, -0.211, 1.1), 0.026, ink)
                ell((x, 0.133, 1.014), (0.161, 0.116, 0.077), ice)
    if i == 7:
        cyl((0, 0, 0.039), 0.227, 0.081, brass)
        cyl((0, 0, 0.464), 0.044, 0.841, gun)
        ell((0, 0, 0.882), 0.081, gilt)
        with part("Yoke", (0, 0, 0.832)):
            box((0, 0, 0.821), (1.231, 0.041, 0.066), brass)
            for s in sides:
                with at((s * 0.559, 0, 0.424)):
                    cyl(O, 0.125, 0.082, copper, r2=0.24)
                    if detail("Pan chains, rolled lips and separate cast weights"):
                        for a, b in circle(3):
                            stick(
                                (0.23 * a, 0.23 * b, 0.039), (0, 0, 0.399), 0.009, gun
                            )
                        ring((0, 0, 0.044), 0.229, 0.024, gilt)
                        if s > 0:
                            cyl((0, 0, 0.099), 0.066, 0.117, iron)


def straw(p, a, n=8, c=gold):
    with at(p):
        for j in range(n):
            u = a[0] + a[1] * j / (n - 1)
            stick(
                O,
                (0.245 * cos(u), 0.055 * sin(j), 0.251 * sin(u)),
                0.018,
                tone(c, 0.887 + 0.083 * (j % 4)),
                0.009,
                6,
            )


def rope_heap(p, r, n=4, c=honey):
    with at(p):
        for j in range(n):
            ring(
                (0.011 * sin(j), 0.012 * cos(j), j * 0.131 * r),
                r * (0.837 + 0.047 * cos(j * 5)),
                r * 0.086,
                c,
            )


@group(
    "farm",
    "water_trough ranch_gateway antique_hand_pump field_scarecrow hay_wagon feeding_rack split_rail_fence grain_hopper prairie_wind_pump beekeeper_stand",
)
def farm(i, name):
    if i == 0:
        for s in sides:
            box((0.892 * s, 0, 0.141), (0.257, 1.12, 0.293), bark)
            box(
                (0, 0.463 * s, 0.479),
                (2.653, 0.119, 0.637),
                wood,
                0.019,
                (-s * 0.221, 0, 0),
            )
            box((1.259 * s, 0, 0.471), (0.115, 0.937, 0.632), oak)
        box((0, 0, 0.222), (2.57, 0.868, 0.148), oak)
        box((0, 0, 0.624), (2.471, 0.932, 0.076), aqua)
        if detail("Pegged end boards, hoops, and ripples on the water"):
            for s in sides:
                for t in sides:
                    box(
                        (s * 1.124, t * 0.529, 0.484),
                        (0.126, 0.062, 0.658),
                        gun,
                        0.014,
                        (-t * 0.22, 0, 0),
                    )
                    bolt((1.117 * s, 0.606 * t, 0.671), 0.035, Y)
                ring((s * 0.491, 0.069 * s, 0.668), 0.119 + s * 0.052, 0.008, ice)
    if i == 1:
        for s in sides:
            cyl((s * 3.85, 0, 2.949), 0.269, 5.897, bark, n=10, r2=0.187)
            cyl((s * 3.85, 0, 0.391), 0.323, 0.794, iron, n=8)
            beam((s * 3.85, 0, 3.877), (s * 2.362, 0, 5.182), 0.253, wood)
        box((0, 0, 5.232), (8.88, 0.413, 0.447), oak)
        if detail("Suspended carved brand board, forged bands and cream horns"):
            for s in sides:
                for z in (4.968, 5.508):
                    cyl((s * 3.85, 0, z), 0.255, 0.169, iron)
                cyl((s * 1.119, 0, 4.915), 0.056, 0.597, gun)
                tube(
                    [
                        (s * 0.313, -0.153, 4.213),
                        (s * 0.771, -0.161, 4.237),
                        (s * 1.051, -0.17, 4.418),
                        (s * 1.207, -0.197, 4.699),
                    ],
                    [0.124, 0.11, 0.075, 0.009],
                    ivory,
                )
            box((0, 0, 4.39), (3.24, 0.211, 0.936), bark, 0.098)
            star((0, -0.162, 4.368), 0.436, gold, 0.165)
    if i == 2:
        lathe(
            O,
            [
                (0.309, 0),
                (0.326, 0.121),
                (0.191, 0.193),
                (0.163, 0.662),
                (0.229, 0.732),
                (0.209, 1.117),
                (0.242, 1.213),
                (0.182, 1.301),
            ],
            green,
        )
        tube(
            [(0, 0, 0.985), (0, -0.356, 0.983), (0, -0.485, 0.918), (0, -0.511, 0.786)],
            0.099,
            green,
            12,
        )
        with part("Lever", (0, 0, 1.277)):
            beam((0, -0.118, 1.314), (0, 0.834, 0.854), 0.084, iron)
            capsule((0, 0.667, 0.939), (0, 0.943, 0.795), 0.055, wood)
        if detail("Pump rod, brass seals, iron yoke and spout lip"):
            for z, r in ((0.161, 0.238), (0.707, 0.213), (1.138, 0.228)):
                ring((0, 0, z), r, 0.04, brass)
            cyl((0, -0.515, 0.771), 0.115, 0.057, brass)
            cyl((0, 0, 1.272), 0.119, 0.442, gun, X)
            stick((0, 0.291, 1.141), (0, 0.237, 0.847), 0.039, brass)
    if i == 3:
        cyl((0, 0, 1.117), 0.076, 2.237, bark)
        with at((0, 0, 1.627), (0, -0.125, 0)):
            cyl(O, 0.069, 2.092, wood, X)
            cyl((0, 0, -0.132), 0.389, 0.844, teal, r2=0.261)
            ell((0, 0, 0.577), (0.349, 0.321, 0.331), cream, q=0.794)
            cyl((0, 0, 0.801), 0.594, 0.062, honey, n=20)
            cyl((0, 0, 0.919), 0.329, 0.268, honey, r2=0.224)
            for s in sides:
                stick((0, 0, 0.049), (0.819 * s, 0, -0.011), 0.221, teal, 0.119)
                peeper((s * 0.117, -0.302, 0.631), 0.051)
            if detail("Straw fingers, patched shirt, hat ribbon and tied kerchief"):
                for s in sides:
                    straw(
                        (0.789 * s, 0, -0.024), (-0.614 if s > 0 else P - 0.622, 1.277)
                    )
                for x in row(6, 0.119):
                    straw((x, 0, -0.479), (-2.026, 0.86), 4)
                box(
                    (0.182, -0.312, -0.322),
                    (0.172, 0.034, 0.197),
                    lime,
                    0.015,
                    (0, -0.267, -0.316),
                )
                ring((0, 0, 0.286), 0.271, 0.071, red)
                poly(
                    [(-0.218, 0.274), (0.194, 0.269), (-0.076, 0.017)],
                    0.319,
                    0.051,
                    red,
                    F,
                )
                smile((0, -0.319, 0.543), 0.129)
                cyl((0, 0, 0.871), 0.32, 0.091, red, r2=0.29)
    if i == 4:
        for s in sides:
            for t in sides:
                barrow_wheel((s * 0.991, t * 0.943, 0.566), 0.514)
            cyl((0, 0.949 * s, 0.566), 0.084, 2.068, iron, X)
            box((0.649 * s, -1.884, 0.749), (0.115, 2.921, 0.154), oak)
            for z in row(3, 0.193):
                box(
                    (s * 0.811, 0, 1.149 + z),
                    (0.133, 2.997, 0.153),
                    wood,
                    0.019,
                    (0, s * 0.229, 0),
                )
            for v in row(3, 1.341):
                box(
                    (s * 0.853, v, 1.141),
                    (0.121, 0.118, 0.821),
                    bark,
                    0.012,
                    (0, s * 0.181, 0),
                )
        planks((0, 0, 0.809), (1.729, 2.927, 0.169), honey, 7)
        if detail("Tie rings, layered hay load, and braced tail gate"):
            for j in range(3):
                pill(
                    (0.084 * cos(j), 0.01, 1.247 + j * 0.302),
                    (0.845 - 0.131 * j, 1.394 - j * 0.21, 0.41),
                    tone(gold, 1.018 - 0.06 * j),
                    seed=j,
                )
            for s in sides:
                ring((s * 0.659, -3.338, 0.749), 0.096, 0.031, iron, X)
            box((0, 1.467, 1.145), (1.694, 0.131, 0.508), wood)
    if i == 5:
        for x in row(7, 0.344):
            for s in sides:
                stick((x, 0.266 * s, 0), (x, -0.502 * s, 1.241), 0.052, oak)
        for s in sides:
            box((0, 0.493 * s, 1.191), (2.357, 0.113, 0.201), wood)
        if detail("Loose cut alfalfa, tie bar and keeper bolts"):
            box((0, 0, 0.429), (2.279, 0.155, 0.179), bark)
            for x in row(6, 0.365):
                pill(
                    (x, 0, 0.998),
                    (0.247, 0.369, 0.421 + 0.077 * cos(x * 3)),
                    citron,
                    seed=x,
                )
                for t in sides:
                    bolt((x, 0.553 * t, 1.162), 0.04, Y)
    if i == 6:
        for s in sides:
            box((s * 1.639, 0, 0.687), (0.204, 0.228, 1.375), bark)
            cyl((s * 1.639, 0, 1.393), 0.146, 0.124, wood, n=4, r2=0.028)
        for j in range(3):
            beam(
                (-1.672, -0.172, 0.275 + 0.381 * j),
                (1.678, -0.162, 0.322 + 0.373 * j),
                (0.17, 0.137),
                wood,
            )
        if detail("Hand cut brace and paired iron nails"):
            beam((-1.596, -0.294, 0.273), (1.591, -0.271, 1.058), 0.131, oak)
            for x in sides:
                for j in range(3):
                    bolt((x * 1.656, -0.24, 0.3 + j * 0.371), 0.037)
    if i == 7:
        for s in sides:
            for t in sides:
                cyl((0.759 * s, 0.754 * t, 1.167), 0.097, 2.346, iron)
            beam((s * 0.747, 0.724, 0.151), (-s * 0.754, 0.712, 1.957), 0.087, gun)
        lathe(
            O,
            [
                (0.203, 0.735),
                (0.207, 1.18),
                (1.158, 2.071),
                (1.161, 3.673),
                (0.127, 4.247),
            ],
            steel,
            16,
            flat=True,
        )
        if detail("Sliding chute, weather hood, rolled seams and ladder"):
            for z in (2.089, 2.669, 3.337):
                ring((0, 0, z), 1.157, 0.047, gun, n=16)
            cyl((0, 0, 3.973), 1.289, 0.691, red, r2=0.226)
            for t in sides:
                cyl((0.263 * t, -1.177, 2.028), 0.034, 4.046, gun)
            for z in row(11, 0.361):
                cyl((0, -1.198, 2.097 + z), 0.032, 0.56, steel, X)
            box((0, -0.104, 0.947), (0.507, 0.569, 0.107), red)
    if i == 8:
        for a, b in circle(4):
            stick((1.19 * a, 1.189 * b, 0), (0.213 * a, 0.214 * b, 6.444), 0.088, gun)
            for j in range(4):
                z = j * 1.466 + 0.277
                r = 1.19 - 0.153 * z
                stick(
                    (a * r, b * r, z),
                    (-b * (r - 0.218), a * (r - 0.219), z + 1.455),
                    0.044,
                    steel,
                )
        disk((0, 0, 6.372), 0.21, 1.144, gun)
        with part("Windmill", (0, -0.639, 6.372)):
            with at((0, -0.639, 6.372)):
                disk(O, 0.331, 0.412, red)
                for j in range(14):
                    with at(O, (0, j * T / 14, 0)):
                        stick(O, (0, 0, 1.886), 0.048, gun)
                        poly(
                            [
                                (-0.082, 0.602),
                                (0.097, 0.638),
                                (0.391, 1.854),
                                (-0.221, 1.847),
                            ],
                            0.017,
                            0.094,
                            white if j % 3 else red,
                            F,
                        )
                if detail("Sail brace hoops, crank cap, and outer red tip bands"):
                    ring((0, 0.077, 0), 1.683, 0.052, gun, Y)
                    disk((0, -0.211, 0), 0.167, 0.128, gold)
        if detail("Feather vane and delivery line"):
            stick((0, 0, 6.372), (0, 2.363, 6.651), 0.078, iron)
            box((0, 2.436, 6.615), (0.109, 1.207, 0.831), red)
            cyl((0, 0, 3.127), 0.08, 6.284, teal)
    if i == 9:
        legs_table(O, 2.496, 1.048, 0.439, bark, wood)
        for j, x in enumerate(row(3, 0.814)):
            for h in range(2 + j % 2):
                box(
                    (x, 0, 0.596 + 0.28 * h),
                    (0.693, 0.794, 0.273),
                    gold if h % 2 == 0 else ivory,
                )
            w = 0.983 + 0.28 * (j % 2)
            box((x, 0, w + 0.059), (0.774, 0.868, 0.146), green)
            if detail("Hive landing strips, hand slots and stamped bee emblems"):
                box((x, -0.431, 0.527), (0.534, 0.221, 0.061), oak)
                box((x, -0.396, 0.589), (0.351, 0.034, 0.05), choc)
                for s in sides:
                    ell(
                        (x + s * 0.066, -0.405, 0.878),
                        (0.082, 0.023, 0.049),
                        white,
                        (0, 0.405 * s, 0),
                    )
                ell((x, -0.433, 0.822), (0.052, 0.028, 0.083), umber)


def bed(w, d, edge=False):
    box((0, 0, 0.139), (w, d, 0.279), umber, 0.099, k=2)
    if edge:
        for s in sides:
            box((s * w * 0.491, 0, 0.166), (0.091, d + 0.121, 0.332), oak)
            box((0, d * 0.495 * s, 0.168), (w, 0.114, 0.327), wood)
            for t in sides:
                box((w * s * 0.489, d * t * 0.493, 0.205), (0.145, 0.178, 0.409), bark)
    else:
        for y in row(3, d * 0.296):
            pill(
                (0, y, 0.244),
                (w * 0.478, d * 0.157, 0.116),
                bark,
                (0.017, 0.006),
                0.052,
                seed=y,
            )


def gourd(p, r, c):
    with at(p, scale=r):
        for j, (a, b) in enumerate(circle(9)):
            ell(
                (0.538 * a, 0.54 * b, 0),
                (0.459, 0.344, 0.807),
                tone(c, 0.954 + 0.034 * (j % 3)),
                (0, 0, T * j / 9),
                n=10,
            )
        stick((0, 0, 0.614), (-0.098, 0.089, 1.029), 0.15, bark, 0.097)
        leafbud((0.16, 0, 0.784), 0.138, lime, (0.527, 0.793, 0))


def sheaf(p, scale=1, tilt=0):
    with at(p, (0, tilt, 0), scale):
        lathe(
            O,
            [(0.33, 0), (0.143, 0.483), (0.256, 0.879), (0.099, 1.011)],
            honey,
            12,
            flat=True,
        )
        ring((0, 0, 0.459), 0.147, 0.037, red)
        if detail("Stiff straw ends and seed heads above the twine"):
            for j, (a, b) in enumerate(circle(13)):
                stick(
                    (a * 0.333, b * 0.333, 0),
                    (0.125 * a, 0.125 * b, 0.447),
                    0.031,
                    sand,
                )
                stick(
                    (0.125 * a, 0.125 * b, 0.449),
                    (0.26 * a, 0.26 * b, 0.933),
                    0.028,
                    gold,
                )
                ell(
                    (0.291 * a, 0.291 * b, 1.011 + 0.04 * sin(j * 3)),
                    (0.056, 0.053, 0.181),
                    lemon,
                    (-0.4 * b, 0.4 * a, 0),
                    n=8,
                )


@group(
    "harvest",
    "unrolling_bale pyramid_bales sweetcorn furrow_pumpkins cabbage_patch tomato_trellis orchard_ladder strawberry_bed runner_beans grain_sheaves",
)
def harvest(i, name):
    if i == 0:
        cyl((0, 0, 0.725), 0.723, 1.332, gold, Y, 0.062, n=20)
        box((0.793, 0, 0.071), (1.744, 1.326, 0.143), gold, 0.071, k=2)
        if detail("Cut twine, spiral ends, loose straw and fanned fibers"):
            for j in range(16):
                y = (j - 7.5) * 0.079
                stick(
                    (0.159, y, 0.12),
                    (
                        1.72 + 0.31 * sin(j * 3.8),
                        y + 0.029 * sin(j),
                        0.085 + 0.032 * cos(j),
                    ),
                    0.056,
                    tone(sand if j % 2 else gold, 0.91 + 0.05 * (j % 4)),
                    0.031,
                    6,
                )
            for s in sides:
                curl(
                    [
                        (0.349, s * 0.445, 0.136),
                        (0.834, s * 0.454, 0.211),
                        (1.544, s * 0.857, 0.213),
                        (1.604, s * 0.741, 0.038),
                    ],
                    0.021,
                    cream,
                )
            for s in sides:
                arc((0, s * 0.451, 0.725), 0.726, 0.024, cream, -0.987, 4.78, F, n=24)
                tube(
                    [
                        (
                            (0.05 + 0.0055 * j) * cos(j * 0.281),
                            s * 0.669,
                            0.725 + (0.05 + 0.0055 * j) * sin(j * 0.281),
                        )
                        for j in range(103)
                    ],
                    0.026,
                    honey,
                    6,
                )
            for a, b in circle(15):
                cyl((0.7 * a, 0, 0.724 + 0.7 * b), 0.03, 1.257, sand, Y, n=6)
    if i == 1:
        for j in range(3):
            for k, x in enumerate(row(3 - j, 1.161)):
                with at(
                    (x, 0.022 * ((j + k) % 2), 0.243 + j * 0.48),
                    (0, 0, 0.03 * sin(j + 2 * k)),
                ):
                    box(
                        O,
                        (1.148, 0.773, 0.484),
                        tone(gold, 0.81 + 0.086 * ((k + j) % 3)),
                        0.094,
                        k=2,
                    )
                    if detail("Baling twine, rough straw and cut ends"):
                        for s in sides:
                            strap((0.321 * s, 0, 0), (0.038, 0.768, 0.469), cream)
                            for z in row(3, 0.108):
                                box((s * 0.564, 0, z), (0.034, 0.632, 0.059), honey)
    if i == 2:
        bed(3.484, 1.547)
        for s in sides:
            for j, x in enumerate(row(5, 0.628)):
                with at(
                    (x + s * 0.097, s * 0.319, 0.293),
                    scale=0.925 + 0.095 * cos(s + j * 4),
                ):
                    cyl((0, 0, 0.863), 0.061, 1.715, fern, r2=0.033, n=8)
                    for k in range(7):
                        a = 1.956 * k + j
                        blade(
                            (0, 0, 0.31 + 0.175 * k),
                            (0.487 * cos(a), 0.45 * sin(a), 0.227),
                            0.089,
                            meadow if k % 2 else fern,
                            bias=0.659,
                        )
                    if detail("Tassels, yellow cobs and peeled green husks"):
                        ell(
                            (0.069, -0.137, 1.014),
                            (0.092, 0.084, 0.229),
                            gold,
                            (0.311, 0.177, 0),
                            n=8,
                        )
                        blade(
                            (0, 0, 0.771),
                            (0.212, -0.309, 0.273),
                            0.09,
                            green,
                            bias=0.177,
                        )
                        for t in sides:
                            ell(
                                (t * 0.058, 0, 1.796),
                                (0.031, 0.041, 0.16),
                                cream,
                                (0, t * 0.482, 0),
                                n=8,
                            )
    if i == 3:
        bed(2.872, 1.498)
        for j, x in enumerate(row(3, 0.887)):
            for s in sides:
                r = 0.243 + 0.047 * ((j + s + 3) % 3)
                p = x + 0.072 * s, 0.322 * s, 0.285 + r * 0.689
                gourd(p, r, orange if j + s else gold)
                if detail("Twisting runners and ground leaves"):
                    curl(
                        [
                            (x - 0.383, s * 0.454, 0.326),
                            (x - 0.272, s * 0.759, 0.329),
                            (x + 0.198, s * 0.697, 0.344),
                            (x + 0.418, s * 0.441, 0.349),
                        ],
                        0.017,
                        fern,
                    )
                    blade(
                        (x + 0.029, s * 0.369, 0.334),
                        (0.387, s * 0.198, 0.121),
                        0.137,
                        meadow,
                    )
    if i == 4:
        bed(2.662, 1.386, True)
        for x in row(4, 0.641):
            for y in sides:
                with at((x, 0.321 * y, 0.383)):
                    ell(
                        (0, 0, 0.081),
                        (0.233, 0.241, 0.219),
                        lime if x * y > 0 else mint,
                        q=0.801,
                    )
                    if detail("Overlapping savoy leaves and pale leaf veins"):
                        for j, (a, b) in enumerate(circle(7)):
                            ell(
                                (a * 0.183, b * 0.181, 0.022),
                                (0.162, 0.078, 0.164),
                                fern if j % 2 else leaf,
                                (0.66, 0, T * j / 7 + P / 2),
                                n=8,
                            )
                            stick(
                                (a * 0.173, b * 0.173, 0.167),
                                (0.079 * a, 0.079 * b, 0.296),
                                0.013,
                                "cbe982",
                            )
    if i == 5:
        bed(2.721, 0.942, True)
        for z in row(3, 0.552):
            cyl((0, 0.119, 1.113 + z), 0.033, 2.59, wood, X)
        for j, x in enumerate(row(5, 0.567)):
            cyl((x, 0.131, 1.059), 0.045, 1.677, honey)
            tube(
                [
                    (x + 0.097 * sin(k), 0.032 + 0.051 * cos(k), 0.213 + k * 0.155)
                    for k in range(11)
                ],
                0.026,
                green,
            )
            for k in range(7):
                a = j + 2.304 * k
                blade(
                    (x, 0.033, 0.415 + 0.202 * k),
                    (0.313 * cos(a), 0.202 * sin(a) - 0.14, 0.062),
                    0.089,
                    fern,
                )
                if (
                    detail(
                        "Hanging trusses with green calyxes, twine ties and ripening tomatoes"
                    )
                    and (j + k) % 2
                ):
                    x1 = x + 0.128 * sin(j + k * 2)
                    z = 0.451 + 0.19 * k
                    cyl((x, 0.132, z), 0.061, 0.046, cream)
                    stick((x, 0.031, z + 0.182), (x1, -0.143, z + 0.067), 0.016, meadow)
                    ell(
                        (x1, -0.143, z),
                        (0.101, 0.092, 0.091),
                        coral if (j + k) % 4 == 1 else red,
                    )
                    star((x1, -0.149, z + 0.084), 0.064, leaf, 0.022, axis=Z)
    if i == 6:
        for s in sides:
            beam((s * 0.652, -0.551, 0), (0.269 * s, 0.438, 3.379), 0.124, wood)
        for j in range(9):
            u = (j + 1) / 10
            box(
                (0, -0.559 + 0.992 * u, 3.378 * u),
                (1.287 - 0.733 * u, 0.211, 0.078),
                honey,
            )
        beam((0, 0.438, 3.292), (0, 1.298, 0.019), 0.127, bark)
        if detail("Pivot cylinder, rubber pads and hooked picking basket"):
            cyl((0, 0.391, 3.218), 0.079, 0.819, iron, X)
            for s in sides:
                box((s * 0.637, -0.547, 0.063), (0.173, 0.196, 0.143), rubber)
            basket((0.741, -0.049, 1.939), 0.278, 0.431, oak)
            for a, b in circle(5):
                ell((0.739 + 0.127 * a, -0.038 + 0.13 * b, 2.349), 0.087, red)
            stick((0.379, 0.184, 2.431), (0.741, -0.047, 2.544), 0.031, iron)
    if i == 7:
        bed(2.384, 1.21, True)
        for s in sides:
            for j, x in enumerate(row(5, 0.461)):
                with at((x, 0.285 * s, 0.29)):
                    for a, b in circle(5):
                        blade(
                            O,
                            (a * 0.211, b * 0.216, 0.157),
                            0.097,
                            green if j % 2 else fern,
                        )
                    if detail(
                        "Berries with leafy caps, white flowers and gold centers"
                    ):
                        for t in sides:
                            ell((0.096 * t, -0.142, 0.111), (0.061, 0.067, 0.076), red)
                            star((0.097 * t, -0.145, 0.181), 0.051, lime, 0.014, axis=Z)
                        flower((0, 0.041, 0.205), 0.09, white, rot=(-0.976, 0, 0))
    if i == 8:
        bed(1.67, 1.64)
        cyl((0, 0, 2.483), 0.117, 0.15, wood)
        for j, (a, b) in enumerate(circle(6)):
            stick(
                (0.682 * a, 0.682 * b, 0.164),
                (-0.138 * a, -0.138 * b, 2.895),
                0.032,
                honey,
            )
            pts = []
            for k in range(14):
                r = 0.682 - 0.055 * k
                p = (
                    r * a + 0.059 * cos(j + 2 * k),
                    r * b + 0.059 * sin(j + 2 * k),
                    0.249 + k * 0.159,
                )
                pts.append(p)
                if k % 2:
                    blade(
                        p,
                        (0.233 * b + 0.114 * a, -0.237 * a + 0.121 * b, 0.053),
                        0.087,
                        meadow,
                    )
                if detail("String ties, runner beans and red blossoms") and k in (
                    4,
                    8,
                    11,
                ):
                    capsule(
                        p,
                        (p[0] + a * 0.115, p[1] + b * 0.115, p[2] - 0.217),
                        0.029,
                        lime,
                        0.017,
                        8,
                    )
                    ell(
                        (p[0] + a * 0.064, p[1] + b * 0.067, p[2] + 0.044),
                        (0.057, 0.038, 0.06),
                        coral,
                        n=8,
                    )
            tube(pts, 0.023, fern, 6)
            ring((0, 0, 2.322 + j * 0.039), 0.135, 0.022, bark)
    if i == 9:
        for j, (a, b) in enumerate(circle(5)):
            with at((a * 0.523, b * 0.522, 0.071), (0, 0, T * j / 5)):
                sheaf(O, 0.867 + 0.106 * (j % 3), -0.346)
        sheaf((0, 0, 0.113), 1.309)


def buoy_float(p, r, c=orange):
    with at(p, scale=r):
        ell(O, (0.931, 0.932, 1.137), c)
        cyl((0, 0, 0.88), 0.447, 0.631, navy, r2=0.301)
        ring((0, 0, 1.277), 0.247, 0.084, iron, Y)
        if detail("Retroreflective stripe and lower eye"):
            cyl(O, 0.949, 0.331, white)
            ring((0, 0, -1.177), 0.237, 0.077, iron, X)


@group(
    "harbor",
    "mooring_bitts channel_marker dock_fenders net_drying_frame lobster_trap dinghy_cradle tidal_gauge quay_life_station fishing_poles marina_fuel_pier",
)
def harbor(i, name):
    if i == 0:
        box((0, 0, 0.09), (1.467, 0.746, 0.178), gun)
        for x in sides:
            cyl((x * 0.39, 0, 0.469), 0.19, 0.626, iron, r2=0.217)
            cyl((x * 0.39, 0, 0.821), 0.273, 0.126, gold)
            if detail("Cast bases, cross bollard mooring line, anchor lugs"):
                for t in sides:
                    bolt((x * 0.599, 0.229 * t, 0.177), 0.062, Z)
                cyl((x * 0.39, 0, 0.211), 0.262, 0.131, iron)
        for z in (0.314, 0.448):
            tube(
                [
                    (0.647 * cos(t), 0.251 * sin(2 * t), z + 0.042 * sin(t))
                    for t in [T * j / 36 for j in range(36)]
                ],
                0.053,
                honey,
                8,
                True,
            )
    if i == 1:
        note(ground=0)
        lathe(
            O,
            [
                (0.316, -0.433),
                (0.888, -0.089),
                (0.886, 0.329),
                (0.413, 0.634),
                (0.402, 0.721),
            ],
            red,
            n=16,
        )
        cyl((0, 0, 0.194), 0.889, 0.169, white)
        cyl((0, 0, 1.436), 0.109, 1.581, red)
        cyl((0, 0, 2.379), 0.373, 0.647, red, r2=0.043)
        if detail("Marker cage, battery hatch, beacon and mooring eye"):
            for a, b in circle(4):
                stick(
                    (0.379 * a, 0.379 * b, 0.693),
                    (0.174 * a, 0.174 * b, 2.079),
                    0.034,
                    red,
                )
            ring((0, 0, 1.219), 0.309, 0.039, white)
            ring((0, 0, -0.539), 0.153, 0.046, iron, Y)
            cyl((0, 0, 1.982), 0.257, 0.201, lamp)
            cyl((0, 0, 0.791), 0.242, 0.264, iron)
            socket("Anchor", (0, 0, -0.549))
    if i == 2:
        beam((-1.74, 0, 1.426), (1.74, 0, 1.426), 0.233, bark)
        for j, x in enumerate(row(3, 1.138)):
            ring((x, -0.178, 0.593 - 0.137 * (j % 2)), 0.408, 0.157, tire, Y)
            stick((x, -0.186, 0.924 - 0.123 * (j % 2)), (x, -0.121, 1.506), 0.05, honey)
            if detail("Rope wraps, inner bead, zigzag blocks and end cap bolts"):
                ring((x, -0.178, 0.593 - 0.137 * (j % 2)), 0.35, 0.123, rubber, Y)
                for a, b in circle(17):
                    box(
                        (x + 0.493 * a, -0.261, 0.593 - 0.137 * (j % 2) + 0.493 * b),
                        (0.154, 0.121, 0.081),
                        coal,
                        0.014,
                        (0, -atan2(b, a), 0),
                    )
                for k in row(3, 0.077):
                    ring((x + k, 0, 1.421), 0.159, 0.044, sand, X)
        socket("Quay", (0, 0.096, 1.419))
    if i == 3:

        def netpos(a, b):
            return (
                a * 1.737,
                0.164 * cos(a * 4 + b * 2) * b,
                2.633 - 0.499 * (1 - a * a) - 1.653 * b + 0.126 * b * sin(4 * a),
            )

        for s in sides:
            cyl((s * 1.773, 0, 1.461), 0.104, 2.915, wood, r2=0.077)
        for j in range(17):
            u = j / 8 - 1
            tube([netpos(u, k / 7) for k in range(8)], 0.013, teal, 5)
            if j % 2 == 0:
                ell(netpos(u, 0), (0.095, 0.113, 0.127), white if j % 4 else orange)
        for k in range(9):
            tube(
                [netpos(j / 8 - 1, k / 8) for j in range(17)],
                0.038 if not k else 0.017,
                honey if not k else green,
                6,
            )
        if detail("Lead sinkers, knotted end wraps and floats"):
            for j in range(8):
                ell(netpos(j / 4 - 0.88, 1), 0.048, gun, n=8)
            for s in sides:
                for z in row(4, 0.067):
                    ring((s * 1.762, 0, 2.617 + z), 0.111, 0.04, sand)
    if i == 4:
        planks((0, 0, 0.057), (1.354, 1.31, 0.118), wood, 6)
        for y in row(4, 0.391):
            arc((0, y, 0.088), 0.607, 0.046, oak, axis=F, n=16)
        for j in range(9):
            a = (j + 1) * P / 10
            cyl(
                (0.608 * cos(a), 0, 0.088 + 0.611 * sin(a)), 0.047, 1.274, honey, Y, n=8
            )
        if detail("Funnel mesh, weighted door and orange tether ball"):
            for t in sides:
                ring((0, 0.419 * t, 0.319), 0.184, 0.029, green, Y)
                for j in range(11):
                    a = P * j / 10
                    stick(
                        (0.183 * cos(2 * a), 0.421 * t, 0.319 + 0.184 * sin(2 * a)),
                        (
                            0.577 * cos(2 * a),
                            0.589 * t,
                            max(0.118, 0.239 + 0.393 * sin(2 * a)),
                        ),
                        0.014,
                        teal,
                        n=6,
                    )
            buoy_float((0.866, -0.205, 0.218), 0.17)
            curl(
                [
                    (0.277, 0, 0.65),
                    (0.72, 0.316, 0.917),
                    (0.948, 0.181, 0.588),
                    (0.865, -0.213, 0.423),
                ],
                0.021,
                bark,
            )
    if i == 5:
        for s in sides:
            for t in sides:
                beam(
                    (0.691 * s, t * 1.027, 0.016),
                    (-0.176 * s, t * 1.029, 0.926),
                    0.117,
                    wood,
                )
            box((s * 0.469, 0, 0.147), (0.156, 2.773, 0.191), bark)
            beam((0, 1.467, 0.601), (0.761 * s, 0.793, 0.979), 0.136, teal)
            beam((0.757 * s, 0.809, 0.979), (0.676 * s, -1.441, 0.966), 0.143, teal)
        with at((0, 0, 0.943)):
            poly(
                [
                    (-0.713, -1.546),
                    (0.713, -1.546),
                    (0.771, 0.618),
                    (0.673, 0.984),
                    (0.33, 1.38),
                    (0, 1.679),
                    (-0.33, 1.38),
                    (-0.673, 0.984),
                    (-0.771, 0.618),
                ],
                0.087,
                0.155,
                teal,
            )
            for j in range(4):
                w = 0.701 - j * 0.107
                outline = [
                    (-w, -1.537 + j * 0.047),
                    (w, -1.537 + j * 0.047),
                    (w * 1.063, 0.613),
                    (0.879 * w, 1.083),
                    (0.336 * w, 1.517 - 0.087 * j),
                    (0, 1.621 - 0.081 * j),
                    (-0.336 * w, 1.517 - 0.087 * j),
                    (-0.88 * w, 1.083),
                    (-1.063 * w, 0.613),
                ]
                poly(outline, 0.164 + j * 0.102, 0.123, white if j == 1 else sky)
            if detail("Skeg, keel runner, stern plates and boat rollers"):
                beam((0, -1.447, 0.557), (0, 1.296, 0.552), 0.087, wood)
                poly(
                    [(-0.279, 0.518), (0.094, 0.531), (0.167, 0.781), (-0.186, 0.717)],
                    1.101,
                    0.105,
                    wood,
                    F,
                )
                for s in sides:
                    cyl((s * 0.252, -1.349, 0.326), 0.039, 0.366, steel)
    if i == 6:
        note(ground=0)
        cyl((0, 0, 0.22), 0.153, 4.482, bark)
        box((0, -0.146, 0.118), (0.315, 0.085, 4.05), ivory)
        for j in range(18):
            box(
                (-0.045 if j % 2 else 0, -0.196, -1.773 + j * 0.222),
                (0.17 if j % 2 else 0.318, 0.034, 0.064),
                red if j % 4 else navy,
            )
        if detail("Graduated low tide numbers and buoyant pointer"):
            for j in range(4):
                letter((0.073, -0.21, -1.542 + j * 0.891), 0.119, str(j), ink)
            with part("Float", O):
                ring(O, 0.276, 0.117, orange)
                poly(
                    [(-0.25, 0.156), (-0.116, 0), (-0.251, -0.156)],
                    0.217,
                    0.071,
                    orange,
                    F,
                )
            cyl((0, 0, 2.454), 0.189, 0.176, steel, r2=0.069)
    if i == 7:
        box((0, 0, 0.907), (0.172, 0.157, 1.812), white)
        box((0, 0, 1.416), (1.173, 0.207, 1.175), red, 0.103)
        lifering((0, -0.218, 1.371), 0.519)
        if detail("Rescue oar, throw bag, base and rain cap"):
            box((0, 0, 2.031), (1.363, 0.483, 0.094), white, 0.031)
            box((0, 0, 0.074), (0.573, 0.562, 0.163), gun)
            stick((0.247, -0.013, 0.05), (0.773, 0, 1.881), 0.037, honey)
            box(
                (0.277, -0.017, 0.278),
                (0.208, 0.084, 0.569),
                orange,
                0.038,
                (0, 0.281, 0),
            )
            rope_heap((-0.412, -0.071, 0.062), 0.267, 6)
    if i == 8:
        for t in sides:
            stick((t * 0.466, 0, 0.011), (t * 0.466, 0, 0.621), 0.046, gun)
            rod = [
                (t * (0.279 + 0.717 * u), u * 2.921, 0.121 + u * 2.414 - u * u * 1.437)
                for u in [j / 14 for j in range(15)]
            ]
            tube(rod, [0.044 - j * 0.00238 for j in range(15)], green if t > 0 else red)
            stick(rod[0], rod[3], 0.047, bark)
            disk(rod[2], 0.094, 0.137, steel, X)
            if detail("Rod eyelets, reel handles, floats and line"):
                for k in [4, 7, 10, 13]:
                    ring(rod[k], 0.054, 0.011, iron, Y)
                stick(rod[-1], (t, 2.93, 0.287 + t * 0.187), 0.006, cream, n=5)
                buoy_float((t, 2.927, 0.227 + t * 0.181), 0.081)
                stick(
                    rod[2], tuple(V(rod[2]) + V((t * 0.109, 0.109, 0.107))), 0.021, gun
                )
        box((0, 0.699, 0.586), (1.268, 0.137, 0.105), wood)
        for t in sides:
            stick((t * 0.466, 0, 0.597), (t * 0.466, 0.712, 0.601), 0.043, gun)
    if i == 9:
        planks((0, 0, 0.276), (3.096, 2.377, 0.203), honey, 10)
        for s in sides:
            box((0, s * 1.053, 0.129), (2.941, 0.272, 0.268), iron)
            for t in sides:
                cyl((t * 1.399, s * 1.049, 0.581), 0.104, 0.494, wood)
        box((-0.738, 0.358, 1.237), (0.768, 0.694, 1.82), coral, 0.117, k=2)
        box((-0.74, 0, 1.69), (0.591, 0.141, 0.491), white)
        gauge((-0.729, -0.091, 1.69), 0.188)
        if detail("Rolled hose, pump trigger, dock cleats and service pipe"):
            curl(
                [
                    (-0.432, 0.287, 1.727),
                    (0.584, 0.191, -0.194),
                    (0.647, 0.361, 1.249),
                    (0.213, 0.319, 1.631),
                ],
                0.044,
                rubber,
            )
            box((0.181, 0.302, 1.658), (0.177, 0.139, 0.443), red)
            stick((0.177, 0.301, 1.798), (0.523, 0.313, 1.816), 0.038, steel)
            cyl((0.127, 0.458, 1.067), 0.054, 1.561, iron)
            for s in sides:
                cyl((s * 1.119, -1.104, 0.463), 0.056, 0.201, steel)
                box((s * 1.119, -1.104, 0.537), (0.309, 0.086, 0.084), gun)


def ski(p, c, angle=0):
    with at(p, (0, angle, 0)):
        box((0, 0, 0.892), (0.159, 0.055, 1.774), c, 0.025)
        ell((0, -0.036, 1.823), (0.081, 0.052, 0.171), c, (0.291, 0, 0))
        box((0, -0.063, 0.886), (0.148, 0.081, 0.361), coal)
        if detail("Ski bindings, color bands and heel plates"):
            for z in (0.714, 0.989):
                box((0, -0.106, z), (0.143, 0.11, 0.096), steel)
            for z in (1.453, 1.569):
                box((0, -0.028, z), (0.164, 0.019, 0.067), white)


def cross_symbol(p, r, c):
    with at(p, scale=r):
        box(O, (0.627, 0.11, 1.86), c)
        box((0, -0.006, 0), (1.811, 0.124, 0.583), c)


@group(
    "alpine",
    "ski_rack slalom_gate snow_cannon piste_levels snowman sledge ski_lift_chair rescue_cache avalanche_fence tube_return",
)
def ski_resort(i, name):
    if i == 0:
        for s in sides:
            box((s * 1.292, 0, 0.497), (0.138, 0.147, 0.997), oak)
            box((s * 1.292, 0, 0.103), (0.167, 0.746, 0.211), bark)
        for z in (0.233, 0.912):
            box((0, 0, z), (2.779, 0.139, 0.163), wood)
        for j, x in enumerate(row(5, 0.471)):
            for s in sides:
                ski(
                    (x + 0.112 * s, -0.131, 0),
                    [red, sky, lime, gold, teal][j],
                    0.011 * s,
                )
    if i == 1:
        for s in sides:
            cyl((s * 0.697, 0, 1.079), 0.036, 2.151, red)
            cyl((s * 0.698, 0, 0.334), 0.071, 0.689, iron)
        box((0, 0, 1.547), (1.378, 0.047, 0.879), red)
        if detail("White pennant stripe, flexible pole boots and snow plugs"):
            arrow((0, -0.04, 1.551), 0.867)
            for s in sides:
                cyl((s * 0.694, 0, 0.81), 0.052, 0.248, gold)
                ell((s * 0.701, 0, 0.081), (0.252, 0.277, 0.121), winter)
    if i == 2:
        for s in sides:
            disk((s * 0.679, 0.166, 0.321), 0.314, 0.239, rubber, X)
            disk((s * 0.734, 0.172, 0.324), 0.143, 0.171, gold, X)
            box((s * 0.336, -0.611, 0.169), (0.088, 0.101, 0.32), gun)
            beam((s * 0.297, 0, 0.511), (s * 0.661, 0, 1.187), 0.171, orange)
        box((0, 0, 0.397), (1.232, 1.462, 0.316), orange)
        with part("Nozzle", (0, 0, 1.244)):
            with at((0, 0, 1.276), (-0.409, 0, 0)):
                cyl(O, 0.697, 1.347, orange, Y, r2=0.546)
                disk((0, -0.671, 0), 0.609, 0.107, iron)
                if detail("Jet nozzles, fan vanes, axle pins and inlet fins"):
                    for a, b in circle(14):
                        disk((0.643 * a, -0.729, 0.643 * b), 0.058, 0.109, chrome)
                    for j in range(7):
                        ell(
                            (0.321 * cos(j * T / 7), -0.737, 0.321 * sin(j * T / 7)),
                            (0.273, 0.028, 0.086),
                            steel,
                            (0, -j * T / 7 - 0.242, 0),
                        )
                    disk((0, -0.762, 0), 0.149, 0.17, gun)
                    cyl(O, 0.126, 1.587, gun, X)
        if detail("Water hose and quick coupler"):
            curl(
                [
                    (0.403, 0.253, 0.462),
                    (1.021, 1.6, 0.487),
                    (0.286, 0.959, 0.214),
                    (0.091, 0.721, 0.387),
                ],
                0.048,
                teal,
            )
    if i == 3:
        cyl((0, 0, 1.373), 0.073, 2.779, gun)
        for j in range(3):
            x = (-1 if j == 1 else 1) * 0.471
            z = 1.108 + j * 0.591
            enamel((x, -0.182, z), (1.876, 0.137, 0.528), navy)
            if detail("Color-coded trail shapes, direction marks and post clamps"):
                arrow((x + 0.417, -0.278, z), 0.583, s=1 if x > 0 else -1)
                if j == 0:
                    disk((x - 0.516, -0.284, z), 0.18, 0.039, lime)
                else:
                    box(
                        (x - 0.52, -0.281, z),
                        (0.281, 0.039, 0.277),
                        sky if j == 1 else coal,
                        0.012,
                        (0, (j - 1) * P / 4, 0),
                    )
                cyl((0, 0, z), 0.131, 0.12, steel)
    if i == 4:
        for j, r in enumerate((0.609, 0.491, 0.368)):
            pill(
                (0, 0, [0.478, 1.212, 1.876][j]), (r, r, r), winter, lobe=0.041, seed=j
            )
        for s in sides:
            peeper((s * 0.133, -0.342, 1.942), 0.052)
            stick(
                (0.278 * s, 0.019, 1.281),
                (s * 0.999, -0.045, 1.579),
                0.044,
                bark,
                0.036,
            )
        stick((0, -0.311, 1.841), (0.024, -0.718, 1.868), 0.073, orange, 0.012)
        ring((0, 0, 1.588), 0.36, 0.098, red)
        if detail("Coal smile, buttons, forked arms, knitted scarf and tilted hat"):
            for s in sides:
                stick(
                    (0.759 * s, -0.025, 1.479), (0.827 * s, -0.025, 1.697), 0.03, bark
                )
            for z in row(3, 0.193):
                ell((0, -0.479 + z * z, 0.0 + 1.198 + z), 0.06, ink)
            for x in row(5, 0.077):
                ell((x, -0.331 + 0.891 * x * x, 1.742 + 1.98 * x * x), 0.025, coal)
            box(
                (0.239, -0.431, 1.331),
                (0.197, 0.119, 0.614),
                red,
                0.044,
                (-0.245, -0.18, 0),
            )
            with at((0, 0, 2.176), (0, -0.164, 0)):
                cyl(O, 0.474, 0.064, ink)
                cyl((0, 0, 0.213), 0.251, 0.417, coal, r2=0.295)
                cyl((0, 0, 0.119), 0.27, 0.088, red)
    if i == 5:
        for s in sides:
            x = s * 0.337
            tube(
                [
                    (x, 0.749, 0.061),
                    (x, -0.762, 0.061),
                    (x, -0.958, 0.124),
                    (x, -1.058, 0.264),
                    (x, -1.038, 0.403),
                    (x, -0.918, 0.477),
                    (x, -0.693, 0.469),
                ],
                0.058,
                wood,
            )
            for t in sides:
                box((x, t * 0.525, 0.241), (0.091, 0.101, 0.349), oak)
        planks((0, 0, 0.426), (0.863, 1.498, 0.113), red, 7)
        if detail("Bow rope, waxed steel runners and seat crossbars"):
            for t in sides:
                box((0, 0.514 * t, 0.366), (0.861, 0.114, 0.114), bark)
                box((0.336 * t, -0.024, 0.018), (0.102, 1.652, 0.033), steel)
            curl(
                [
                    (-0.339, -0.947, 0.451),
                    (-0.612, -1.701, 0.078),
                    (0.507, -1.877, 0.056),
                    (0.337, -0.947, 0.451),
                ],
                0.028,
                honey,
            )
    if i == 6:
        box((0, 0, 0.682), (2.746, 0.813, 0.199), blue, 0.09, k=2)
        box((0, 0.361, 1.073), (2.759, 0.179, 0.861), sky, 0.086, (-0.155, 0, 0), k=2)
        tube(
            [
                (-1.4, 0, 0.684),
                (-1.4, 0.52, 1.574),
                (-0.419, 0.561, 1.923),
                (0, 0.521, 1.951),
                (0.42, 0.554, 1.92),
                (1.4, 0.527, 1.574),
                (1.399, 0, 0.687),
            ],
            0.071,
            gun,
        )
        tube(
            [
                (0, 0.517, 1.872),
                (0, 0.559, 2.863),
                (0, 0.273, 3.17),
                (0, 0, 3.203),
                (0, 0, 3.417),
            ],
            0.098,
            iron,
        )
        socket("Cable", (0, 0, 3.473))
        with part("SafetyBar", (0, 0.452, 1.356)):
            tube(
                [
                    (-1.396, 0.452, 1.356),
                    (-1.417, -0.583, 1.232),
                    (1.418, -0.581, 1.232),
                    (1.396, 0.451, 1.356),
                ],
                0.051,
                orange,
            )
            if detail("Ski rests and padded safety bar"):
                for x in row(3, 0.907):
                    stick((x, -0.573, 1.231), (x, -0.76, 0.087), 0.031, gun)
                    cyl((x, -0.761, 0.076), 0.041, 0.651, iron, X)
                    cyl((x, -0.583, 1.229), 0.082, 0.617, rubber, X)
        if detail("Cable hanger rollers and seat pads"):
            for t in sides:
                disk((0, 0.127 * t, 3.468), 0.119, 0.204, gun, X)
            for x in row(3, 0.879):
                box((x, -0.062, 0.798), (0.811, 0.672, 0.086), navy, 0.041)
    if i == 7:
        for s in sides:
            box((s * 0.632, 0, 0.521), (0.153, 0.169, 1.066), wood)
            box((s * 0.631, 0, 0.054), (0.349, 0.373, 0.129), stone)
        box((0, 0, 1.334), (1.541, 0.69, 1.231), red)
        box((0, -0.349, 1.327), (1.368, 0.092, 1.089), white)
        cross_symbol((0, -0.417, 1.348), 0.426, red)
        if detail("Latch, hinges, roof ridge, snow patches and hanging flares"):
            gable((0, 0, 1.966), 1.676, 0.824, 0.374, winter, wood, 0.119, teal, 2)
            for t in sides:
                box((-0.691, -0.403, 1.309 + t * 0.318), (0.136, 0.062, 0.191), gun)
            box((0.586, -0.442, 1.317), (0.057, 0.08, 0.243), iron)
            for t in sides:
                cyl((0.834, 0.141 * t, 1.08), 0.079, 0.548, gold)
    if i == 8:
        for x in row(4, 1.631):
            beam((x, 0, 0.082), (x, 0.641, 2.839), 0.129, gun)
            beam((x, 1.997, 0.129), (x, 0.486, 2.102), 0.141, bark)
            box((x, 1.916, 0.128), (0.257, 0.314, 0.258), gray)
        for j in range(7):
            box(
                (0, 0.066 + 0.086 * j, 0.33 + j * 0.375),
                (5.28, 0.126, 0.241),
                wood,
                0.015,
                (-0.224, 0, 0),
            )
        if detail("Snow lips, rivets and steel toe plates"):
            for x in row(4, 1.631):
                for j in range(7):
                    bolt((x, -0.007 + 0.086 * j, 0.325 + j * 0.375), 0.037)
                box((x, 0, 0.144), (0.256, 0.255, 0.287), gun)
            for x in row(6, 0.831):
                pill((x, 0.553, 2.758), (0.599, 0.219, 0.146), winter, seed=x)
    if i == 9:
        for j in range(3):
            with at((0, 0, 0.211 + j * 0.386), (0, 0, j * 0.696)):
                ring(O, 0.534, 0.218, [teal, red, gold][j])
                if detail("Tube lanyards, handles, valve caps and fabric pads"):
                    for s in sides:
                        arc((0.543 * s, 0, 0.169), 0.113, 0.036, coal, axis=F, n=9)
                        ell((0, 0.526 * s, 0.011), (0.226, 0.242, 0.222), white)
                    cyl((0.377, -0.356, 0.214), 0.037, 0.084, gun)
        cyl((0, 0, 0.806), 0.085, 1.611, wood)
        if detail("Stacking rod with bright park flag"):
            poly([(0.041, 1.556), (0.043, 1.206), (0.709, 1.431)], 0, 0.049, orange, F)


def campfire(p):
    with at(p):
        for j, (a, b) in enumerate(circle(11)):
            stone_piece(
                (0.693 * a, 0.693 * b, 0.144),
                (0.238, 0.186, 0.177),
                basalt if j % 3 else stone,
                s=j,
                rot=(0, 0, T * j / 11),
            )
        for j, (a, b) in enumerate(circle(6)):
            with at((0, 0, 0), (0, 0, j * T / 6)):
                stick((0.579, 0, 0.181), (0.041, 0, 0.587), 0.108, bark)
                stick((0.598, 0, 0.167), (0.572, 0, 0.186), 0.081, sand)
        with part("Flame", (0, 0, 0.239)):
            for j, (a, b) in enumerate(circle(5)):
                p = 0.274 * a, 0.272 * b, 0.269
                tube(
                    [
                        p,
                        (a * 0.371, b * 0.372, 0.605),
                        (0.291 * a, 0.297 * b, 0.868),
                        (0.156 * a + 0.141, 0.169 * b, 0.996 + 0.234 * sin(j * 2)),
                    ],
                    [0.142, 0.193, 0.091, 0.008],
                    orange if j % 2 else gold,
                    9,
                )
            if detail("Leaning yellow flame core and coals"):
                tube(
                    [
                        (0, 0, 0.249),
                        (-0.111, 0, 0.882),
                        (0.036, 0.063, 1.244),
                        (0.169, 0.016, 1.416),
                    ],
                    [0.374, 0.257, 0.143, 0.009],
                    lamp,
                    10,
                )
                for a, b in circle(6):
                    ell((a * 0.456, b * 0.455, 0.106), (0.139, 0.166, 0.113), red)


def campseat(p, c=teal):
    with at(p):
        for t in sides:
            beam((0.287 * t, -0.271, 0.025), (0.286 * t, 0.292, 0.511), 0.041, steel)
            beam((0.287 * t, 0.258, 0.025), (0.287 * t, -0.266, 0.478), 0.047, steel)
            beam((0.286 * t, 0.281, 0.439), (0.286 * t, 0.429, 1.103), 0.04, steel)
        box((0, 0, 0.496), (0.589, 0.552, 0.078), c)
        box((0, 0.373, 0.923), (0.608, 0.068, 0.349), c, 0.028, (-0.196, 0, 0))
        if detail("Hinges, painted feet, arm rests and striped canvas"):
            for t in sides:
                for s in sides:
                    ell((s * 0.286, 0.265 * t, 0.031), (0.044, 0.053, 0.033), coal)
                cyl((t * 0.29, 0, 0.244), 0.049, 0.079, gun, X)
                box((t * 0.308, 0.081, 0.698), (0.083, 0.538, 0.047), wood)
                cyl((t * 0.306, -0.125, 0.58), 0.02, 0.256, steel)
                box(
                    (t * 0.153, 0.335, 0.927),
                    (0.053, 0.024, 0.342),
                    white,
                    0.011,
                    (-0.196, 0, 0),
                )


@group(
    "camp",
    "ridge_tent stone_fire_ring collapsible_seat charcoal_grill camp_lantern striped_hammock sleeping_roll bear_food_pole trail_guide canoe_stand",
)
def camp(i, name):
    if i == 0:
        for t in sides:
            beam((t * 1.137, -1.233, 0.049), (-0.069 * t, -1.233, 1.793), 0.066, wood)
            beam((t * 1.137, 1.283, 0.049), (-0.069 * t, 1.283, 1.793), 0.061, wood)
            box(
                (t * 0.604, 0.021, 0.871),
                (2.15, 2.47, 0.077),
                orange,
                0.021,
                (0, t * 0.945, 0),
            )
        poly([(-1.111, 0.051), (1.11, 0.051), (0, 1.706)], -1.227, 0.073, wood, F)
        box((0, 0, 0.072), (2.352, 2.489, 0.116), teal)
        cyl((0, 0, 1.691), 0.064, 2.881, honey, Y)
        if detail("Open flaps, guy ropes, tent pegs, sleeping pad and pillow"):
            for s in sides:
                poly(
                    [
                        (1.142 * s, 0.047),
                        (0.762 * s, 0.062),
                        (0.207 * s, 0.973),
                        (0, 1.693),
                    ],
                    1.177,
                    0.069,
                    gold,
                    F,
                )
                for t in sides:
                    stick(
                        (s * 0.757, t * 1.099, 0.69),
                        (s * 1.826, t * 1.538, 0.063),
                        0.018,
                        cream,
                    )
                    stick(
                        (s * 1.838, t * 1.539, 0.011),
                        (s * 1.793, t * 1.565, 0.287),
                        0.039,
                        steel,
                    )
            box((0.073, -0.019, 0.194), (1.303, 2.149, 0.186), blue, 0.086, k=2)
            ell((0.072, -0.706, 0.287), (0.518, 0.305, 0.127), winter, q=0.672)
    if i == 1:
        campfire(O)
    if i == 2:
        campseat(O, red)
    if i == 3:
        lathe(
            O,
            [
                (0.174, 0.583),
                (0.296, 0.667),
                (0.393, 0.854),
                (0.394, 0.933),
                (0.347, 0.939),
                (0.228, 0.768),
            ],
            cherry,
        )
        ring((0, 0, 0.932), 0.38, 0.034, steel)
        for a, b in circle(3):
            stick(
                (a * 0.459, b * 0.459, 0.048), (a * 0.216, b * 0.216, 0.723), 0.032, gun
            )
        cyl((0, 0.373, 0.935), 0.047, 0.206, gun, X)
        with part("Lid", (0, 0.371, 0.923)):
            with at((0, 0.372, 0.941), (-1.23, 0, 0)):
                lathe(
                    (0, -0.389, 0),
                    [(0.388, 0), (0.344, 0.126), (0.23, 0.218), (0.046, 0.261)],
                    red,
                )
                if detail("Bakelite lid handle, air vents and grill bars"):
                    arc((0, -0.389, 0.242), 0.122, 0.033, coal)
                    for j in range(4):
                        ell(
                            (0.092 + j * 0.048, -0.509, 0.244 - j * 0.029),
                            (0.011, 0.069, 0.019),
                            ink,
                        )
        if detail("Wooden hooks, grilled links and removable coal grate"):
            for y in row(13, 0.056):
                cyl((0, y, 0.957), 0.012, 2 * sqrt(0.373**2 - y * y), gun, X, n=6)
            for x in row(4, 0.122):
                capsule((x, -0.167, 1.016), (x, 0.126, 1.026), 0.053, wood)
    if i == 4:
        lathe(O, [(0.152, 0), (0.151, 0.104), (0.103, 0.161), (0.087, 0.177)], green)
        ell((0, 0, 0.252), (0.128, 0.129, 0.161), lamp)
        lathe(O, [(0.143, 0.361), (0.103, 0.413), (0.074, 0.468), (0.028, 0.517)], teal)
        tube(
            [
                (-0.131, 0, 0.074),
                (-0.181, 0, 0.157),
                (-0.177, 0, 0.361),
                (-0.089, 0, 0.421),
                (0.088, 0, 0.421),
                (0.18, 0, 0.36),
                (0.178, 0, 0.157),
                (0.137, 0, 0.074),
            ],
            0.022,
            green,
        )
        if detail("Wire cage, bail handle, vent stack and adjuster"):
            arc((0, 0, 0.344), 0.18, 0.012, iron)
            cyl((0, 0, 0.347), 0.021, 0.401, gun, X)
            for j in sides:
                stick(
                    (j * 0.089, -0.067, 0.123), (-j * 0.099, -0.106, 0.407), 0.009, gun
                )
            disk((0, -0.158, 0.087), 0.037, 0.054, brass)
            cyl((0, 0, 0.471), 0.083, 0.063, green)
    if i == 5:
        for s in sides:
            beam((s * 1.039, 0, 0.121), (s * 2.497, 0, 2.262), 0.146, wood)
            box((s * 1.036, 0, 0.089), (0.234, 1.492, 0.175), bark)
            cyl((s * 1.673, 0, 1.251), 0.064, 1.096, honey, Y)
            for t in row(9, 0.122):
                stick((s * 1.671, t, 1.252), (s * 2.377, 0, 2.053), 0.013, cream)
        box((0, 0, 0.178), (2.239, 0.16, 0.211), bark)
        for j, y in enumerate(row(9, 0.118)):
            tube(
                [
                    (x, y, 0.543 + 0.252 * x * x + 0.529 * y * y * (1 - abs(x) / 1.671))
                    for x in row(17, 0.209)
                ],
                0.073,
                cream if j % 2 else teal,
                8,
            )
        if detail("Pillow, braided edge fringe and end hooks"):
            ell((1.048, 0, 0.979), (0.394, 0.428, 0.15), gold, (0, -0.46, 0), q=0.659)
            for s in sides:
                ring((s * 2.329, 0, 2.071), 0.095, 0.027, iron, Y)
                for x in row(18, 0.171):
                    capsule(
                        (x, 0.458 * s, 0.686 - 0.071 * abs(x) + 0.253 * x * x),
                        (x, s * 0.503, 0.513 - 0.077 * abs(x) + 0.253 * x * x),
                        0.017,
                        ivory,
                        n=6,
                    )
    if i == 6:
        ell((0, 0.021, 0.117), (0.463, 1.077, 0.128), orange, q=0.438, n=16)
        ell((0, 0.746, 0.225), (0.371, 0.324, 0.121), ivory, q=0.644)
        box((0, -0.257, 0.196), (0.859, 1.519, 0.189), gold, 0.091, k=2)
        if detail("Quilted ridges, lining, zipper track and pull loop"):
            for y in row(7, 0.198):
                ell((0, y - 0.231, 0.289), (0.434, 0.103, 0.05), orange, q=0.561)
            ell((0, 0.469, 0.299), (0.407, 0.133, 0.086), teal, q=0.621)
            box((0.438, -0.294, 0.174), (0.031, 1.432, 0.043), gun)
            ring((0.447, 0.412, 0.166), 0.052, 0.013, steel, X)
    if i == 7:
        cyl((0, 0, 2.68), 0.147, 5.351, bark)
        box((0, 0, 4.912), (3.231, 0.159, 0.161), oak)
        for s in sides:
            beam((0, 0, 4.028), (s * 0.887, 0, 4.927), 0.123, wood)
            p = 1.332 * s, 0, 3.681
            ring((1.337 * s, 0, 4.757), 0.13, 0.041, iron, Y)
            stick((1.331 * s, 0, 4.711), p, 0.02, sand)
            ell(p, (0.379, 0.343, 0.452), teal if s > 0 else red, q=0.716)
            if detail("Cinched top sacks, warning patches and cleats"):
                cyl((s * 1.342, 0, 4.102), 0.08, 0.255, wood, r2=0.22)
                box((s * 1.324, -0.33, 3.645), (0.277, 0.033, 0.23), white)
                box((s * 0.161, -0.059, 1.128), (0.122, 0.242, 0.069), gun)
    if i == 8:
        for s in sides:
            box((s * 0.817, 0, 1.177), (0.166, 0.188, 2.354), bark)
        box((0, 0, 1.627), (1.99, 0.139, 1.372), wood)
        box((0, -0.091, 1.631), (1.725, 0.061, 1.106), ivory)
        box((0, 0, 2.361), (2.052, 0.568, 0.11), green)
        if detail("Relief map with tiny peaks, switchbacks and camp pin"):
            for x in [-0.574, -0.279, 0.426]:
                poly(
                    [(x - 0.229, 1.779), (x + 0.227, 1.778), (x, 2.094)],
                    0.138,
                    0.032,
                    leaf,
                    F,
                )
            tube(
                [
                    (-0.753, -0.141, 1.204),
                    (-0.263, -0.142, 1.389),
                    (-0.459, -0.136, 1.551),
                    (0.187, -0.139, 1.749),
                    (0.359, -0.142, 1.523),
                    (0.728, -0.144, 1.446),
                ],
                0.029,
                orange,
            )
            disk((0.717, -0.159, 1.446), 0.07, 0.071, red)
            arrow((0.069, -0.143, 1.284), 0.384, green)
    if i == 9:
        for y in sides:
            box((0, y * 1.121, 0.857), (0.15, 0.166, 1.714), wood)
            box((0, y * 1.118, 0.084), (2.267, 0.177, 0.169), oak)
            for z in (0.628, 1.386):
                box((0, y * 1.119, z), (2.296, 0.122, 0.119), honey)
        for t in sides:
            for j in range(2):
                with at((t * 0.594, 0, 0.695 + j * 0.761)):
                    canoe_shell([teal, red, orange, blue][(t + 1) + j])
                    if detail("Canoe thwarts and rack end pegs"):
                        for y in sides:
                            box((0, 0.647 * y, 0.301), (0.711, 0.169, 0.054), cream)
                        for y in sides:
                            cyl((t * 0.513, y * 1.12, 0.043), 0.041, 0.229, iron)


def canoe_shell(c):
    """Open pearwood canoe with curved gunwales and an inset footwell."""
    n = 32 if refined() else 14

    def course(rx, ry, z, rocker):
        return [
            (rx * a * (1 - 0.411 * b * b), ry * b, z + rocker * b**6)
            for a, b in circle(n)
        ]

    def layers(curves, col):
        faces = []
        for j in range(1, len(curves)):
            faces += band_faces((j - 1) * n, j * n, n)
        mesh(sum(curves, []), faces, col)

    bottom = course(0.213, 1.388, -0.006, 0)
    top = course(0.436, 2.089, 0.319, 0.194)
    layers([bottom, course(0.374, 1.863, 0.088, 0.128), top], c)
    mesh(bottom, [tuple(reversed(range(n)))], c)
    foot = course(0.209, 1.337, 0.039, 0)
    layers(
        [
            top,
            course(0.388, 2.034, 0.313, 0.163),
            course(0.314, 1.736, 0.123, 0.085),
            foot,
        ],
        wood,
    )
    mesh(foot, [tuple(range(n))], bark)
    if detail("Curved gunwale and contrasting keel"):
        tube(top, 0.032, honey, 6, True)
        box((0, 0, -0.016), (0.065, 2.731, 0.051), wood)


@group(
    "canyon",
    "hitching_rail old_mine_cart oil_horse core_sample_rack camp_water_tower wind_sock sun_bleached_skull cattle_guard saloon_doors ore_sluice",
)
def canyon(i, name):
    if i == 0:
        for s in sides:
            cyl((1.553 * s, 0, 0.716), 0.119, 1.433, bark)
            cyl((1.553 * s, 0, 1.438), 0.133, 0.087, gun)
        cyl((0, -0.111, 1.137), 0.121, 3.867, wood, X)
        if detail("Tie loops, wrap knots and saddle blanket"):
            for s in sides:
                for x in row(4, 0.066):
                    ring((s * 1.259 + x, -0.111, 1.142), 0.139, 0.034, honey, X)
                ring((s * 1.273, -0.276, 0.843), 0.219, 0.029, sand, Y)
            box((-0.23, -0.113, 1.216), (0.832, 0.498, 0.137), coral)
            for s in sides:
                box((-0.236, -0.114 + 0.186 * s, 0.887), (0.84, 0.119, 0.688), coral)
                for z in (0.631, 0.714):
                    box((-0.233, -0.116 + 0.242 * s, z), (0.823, 0.027, 0.032), ivory)
    if i == 1:
        for t in sides:
            cyl((0.599 * t, 0, 0.247), 0.073, 1.263, iron, Y)
            for s in sides:
                disk((0.6 * t, 0.563 * s, 0.242), 0.236, 0.169, gun, Y)
                disk((0.6 * t, 0.619 * s, 0.249), 0.109, 0.093, iron, Y)
        box((0, 0, 0.419), (1.827, 1.129, 0.211), iron)
        for k in range(4):
            box(
                (0, 0, 0.586 + 0.211 * k),
                (1.547 + 0.163 * k, 1.07 + 0.084 * k, 0.218),
                wood if k % 2 else oak,
                0.027,
            )
        for s in sides:
            box(
                (s * 0.875, 0, 0.918),
                (0.139, 1.282, 0.968),
                gun,
                0.016,
                (0, 0.347 * s, 0),
            )
            for t in sides:
                box(
                    (s * 0.594, t * 0.619, 0.941),
                    (0.134, 0.079, 0.948),
                    iron,
                    0.017,
                    (-0.191 * t, 0, 0),
                )
        if detail("Riveted top lip, coal load with copper ore and towing eyes"):
            box((0, 0, 1.339), (2.213, 1.491, 0.139), iron)
            for x in sides:
                ring((1.099 * x, 0, 0.52), 0.147, 0.044, gun, X)
            for j in range(18):
                x = (j % 6 - 2.5) * 0.311
                stone_piece(
                    (x, (j // 6 - 1) * 0.389, 1.377 + 0.229 * (1 - abs(x * 1.118))),
                    (0.274, 0.267, 0.236),
                    coal if j % 4 else copper,
                    j,
                    hard=True,
                )
            for x in sides:
                for z in row(3, 0.298):
                    bolt((0.591 * x, -0.664 - 0.194 * z, 0.961 + z), 0.044)
    if i == 2:
        box((0, 0, 0.187), (5.073, 1.488, 0.388), gun)
        for t in sides:
            for s in sides:
                beam((1.052 * s, 0.556 * t, 0.377), (0, 0.352 * t, 3.491), 0.202, teal)
            box((-1.569, 0.424 * t, 1.019), (0.997, 0.367, 1.364), iron)
        cyl((0, 0, 3.441), 0.252, 1.454, gun, Y)
        with part("WalkingBeam", (0, 0, 3.447)):
            with at((0, 0, 3.447), (0, 0.237, 0)):
                box(O, (4.877, 0.594, 0.321), gold)
                poly(
                    [
                        (2.043, 0.756),
                        (2.719, 0.569),
                        (2.839, 0.163),
                        (2.781, -0.473),
                        (2.432, -0.937),
                        (2.122, -0.747),
                    ],
                    0,
                    0.984,
                    orange,
                    F,
                )
                box((-2.184, 0, 0), (0.389, 1.346, 0.466), orange)
        with part("Crank", (-1.578, 0, 1.042)):
            cyl((-1.577, 0, 1.056), 0.651, 1.411, red, Y)
            for s in sides:
                beam(
                    (-1.274, s * 0.689, 0.728),
                    (-1.987, s * 0.693, 1.758),
                    0.214,
                    orange,
                )
        for t in sides:
            stick((-1.984, 0.703 * t, 1.736), (-2.117, 0.584 * t, 3.934), 0.094, gun)
        if detail("Polished rod, wellhead, control valves and crank bosses"):
            cyl((2.714, 0, 1.551), 0.067, 2.41, steel)
            cyl((2.718, 0, 0.364), 0.274, 0.724, red)
            for t in sides:
                disk((-1.59, 0.733 * t, 1.063), 0.138, 0.179, gun)
                ring((2.718, 0.414 * t, 0.391), 0.221, 0.044, red, Y)
            cyl((2.717, 0, 0.391), 0.077, 0.913, iron, Y)
    if i == 3:
        for s in sides:
            beam((s * 0.811, 0.41, 0), (s * 0.829, 0.41, 1.541), 0.097, iron)
            beam((s * 0.814, -0.46, 0.026), (s * 0.814, 0.32, 1.478), 0.101, gun)
        for j in range(3):
            with at((0, -0.118 + 0.152 * j, 0.307 + 0.444 * j), (0.214, 0, 0)):
                case(O, (1.859, 0.693, 0.239), wood, False, False)
                for y in row(4, 0.141):
                    for k, x in enumerate(row(3, 0.563)):
                        cyl(
                            (x, y, 0.043),
                            0.069,
                            0.514,
                            [stone, clay, cream, coal, sand][(k + j) % 5],
                            X,
                        )
                        if detail("Sample end tags and colored stratum bands"):
                            cyl((x + 0.037, y, 0.043), 0.071, 0.044, white, X)
                if detail("Cabinet sample card"):
                    box((0.497, -0.35, 0.011), (0.368, 0.043, 0.166), ivory)
    if i == 4:
        for s in sides:
            for t in sides:
                beam(
                    (0.962 * s, 0.961 * t, 0),
                    (0.724 * s, 0.722 * t, 2.137),
                    0.159,
                    bark,
                )
            for a in sides:
                beam(
                    (0.881 * a, 0.857 * s, 0.138),
                    (-0.741 * a, 0.761 * s, 1.88),
                    0.091,
                    oak,
                )
        planks((0, 0, 2.016), (2.386, 2.411, 0.187), wood, 11)
        cyl((0, 0, 3.063), 1.049, 1.981, wood, n=16)
        cyl((0, 0, 4.233), 1.201, 0.508, gun, r2=0.129, n=16)
        if detail("Stave seams, steel hoops, overflow spout and pull cord"):
            for a, b in circle(16):
                cyl((a * 1.045, b * 1.045, 3.06), 0.031, 1.904, oak, n=6)
            for z in row(4, 0.555):
                cyl((0, 0, 3.074 + z), 1.077, 0.081, gun, n=16)
            tube(
                [
                    (0, 0, 2.938),
                    (0, -1.554, 2.944),
                    (0, -1.778, 2.789),
                    (0, -1.776, 2.398),
                ],
                0.106,
                gun,
            )
            cyl((0, -1.276, 2.146), 0.023, 1.681, honey, n=6)
            ring((0, -1.281, 1.206), 0.109, 0.023, iron, Y)
    if i == 5:
        cyl((0, 0, 2.013), 0.077, 4.031, gun)
        cyl((0, 0, 0.173), 0.226, 0.349, iron)
        with part("Vane", (0, 0, 3.911)):
            beam((0, 0, 3.961), (0.484, 0, 3.961), 0.079, steel)
            ring((0.498, 0, 3.97), 0.392, 0.029, gun, X)

            def hoop(u):
                return [
                    (
                        0.495 + u * 2.48,
                        (0.398 - 0.257 * u) * a,
                        3.967 - u * u * 0.655 + (0.396 - 0.255 * u) * b,
                    )
                    for a, b in circle(14)
                ]

            for j in range(7):
                pts = hoop(j / 7) + hoop((j + 1) / 7)
                fs = band_faces(0, 14, 14)
                mesh(pts, fs, orange if j % 2 == 0 else white)
                mesh(
                    [(x, y * 0.977, z - 0.004) for x, y, z in pts],
                    [f[::-1] for f in fs],
                    wood if j % 2 == 0 else cream,
                )
            if detail("Wind hoops, pilot lamp and collar bearing"):
                tube(hoop(1), 0.019, white, 8, True)
                cyl((0, 0, 4.116), 0.156, 0.214, lamp)
                cyl((0, 0, 3.913), 0.121, 0.285, iron)
    if i == 6:
        ell((0, 0, 0.246), (0.39, 0.338, 0.286), ivory, q=0.692)
        ell((0, -0.267, 0.16), (0.204, 0.374, 0.152), cream, (0.112, 0, 0), q=0.583)
        for s in sides:
            tube(
                [
                    (0.244 * s, 0.038, 0.332),
                    (0.603 * s, 0.092, 0.318),
                    (0.918 * s, 0.197, 0.394),
                    (1.143 * s, 0.201, 0.623),
                    (1.193 * s, 0.13, 0.794),
                ],
                [0.15, 0.113, 0.084, 0.062, 0.008],
                cream,
                11,
            )
            ell((0.246 * s, -0.252, 0.326), (0.103, 0.126, 0.083), umber, (0.461, 0, 0))
        if detail("Nasal cavity, broken teeth, horn collars and brow ridges"):
            for t in sides:
                ell((0.07 * t, -0.593, 0.188), (0.047, 0.066, 0.053), bark)
                cyl((0.362 * t, 0.048, 0.333), 0.153, 0.098, honey, X)
                ell(
                    (0.221 * t, -0.189, 0.419),
                    (0.149, 0.073, 0.062),
                    white,
                    (-0.21, t * 0.23, 0),
                )
                for y in row(3, 0.085):
                    box((t * 0.147, -0.42 + y, 0.044), (0.067, 0.074, 0.076), ivory)
    if i == 7:
        note(ground=0)
        box((0, 0, -0.372), (6.053, 2.339, 0.228), slate)
        for j, x in enumerate(row(5, 1.461)):
            box((x, 0, -0.199), (0.161, 2.468, 0.17), iron)
        for y in row(11, 0.207):
            cyl((0, y, -0.073), 0.078, 6.101, steel, X, n=10)
        if detail("Reflecting gate markers and edge rails"):
            for s in sides:
                box((3.044 * s, 0, 0.049), (0.131, 2.41, 0.103), gun)
                for t in sides:
                    cyl((s * 3.01, t * 1.064, 0.553), 0.084, 1.149, gold)
                    cyl((s * 3.011, t * 1.063, 0.919), 0.088, 0.181, ink)
    if i == 8:
        for s in sides:
            box((s * 1.268, 0, 1.381), (0.18, 0.211, 2.761), bark)
            with part("West" if s < 0 else "East", (s * 1.164, 0, 1.266)):
                for j in range(6):
                    h = 1.088 + 0.361 * cos(j * 0.721)
                    box(
                        (s * (0.139 + j * 0.181), 0, 0.678 + h * 0.5),
                        (0.176, 0.123, h),
                        oak,
                        0.019,
                    )
                    if detail("Curved panel heads, batten bolts and return hinges"):
                        ell(
                            (s * (0.138 + j * 0.181), 0, 0.662 + h),
                            (0.089, 0.063, 0.094),
                            wood,
                        )
                        for z in (0.801, 1.257):
                            bolt((s * (0.139 + j * 0.18), -0.109, z), 0.026)
                for z in (0.806, 1.261):
                    box((s * 0.603, -0.069, z), (1.099, 0.084, 0.105), wood)
                    cyl((1.149 * s, 0, z), 0.084, 0.244, iron)
    if i == 9:
        for y, h in [(-1.459, 0.628), (1.415, 1.237)]:
            for s in sides:
                box((s * 0.477, y, h * 0.5), (0.146, 0.164, h), wood)
        with at((0, 0, 0.938), (0.211, 0, 0)):
            box(O, (1.128, 3.881, 0.124), oak)
            for s in sides:
                box((s * 0.528, 0, 0.158), (0.108, 3.89, 0.392), wood)
            for y in row(10, 0.357):
                box((0, y, 0.121), (1.081, 0.078, 0.092), gun)
            if detail("Water channel, pebbles and glints of ore"):
                box((0, 0, 0.091), (0.958, 3.883, 0.07), aqua)
                for j in range(15):
                    stone_piece(
                        (0.337 * sin(j * 2.021), -1.411 + 0.19 * j, 0.141),
                        (0.08, 0.073, 0.071),
                        gray if j % 3 else gold,
                        j,
                        hard=True,
                    )


def grid_panel(p, cols, rows, pitch=0.39):
    with at(p):
        box(O, (cols * pitch + 0.086, rows * pitch + 0.086, 0.112), steel)
        for x in row(cols, pitch):
            for y in row(rows, pitch):
                box((x, y, 0.062), (pitch - 0.011, pitch - 0.01, 0.034), navy)
                if detail("Photovoltaic cell traces and frame tabs"):
                    box((x, y, 0.081), (0.011, pitch - 0.034, 0.008), blue)
                    for t in sides:
                        box(
                            (x + 0.116 * t, y, 0.082),
                            (0.006, pitch - 0.037, 0.009),
                            sky,
                        )


@group(
    "research",
    "solar_tracker wind_monitor launch_box weather_radar safety_shower sample_kiosk cooling_pipes security_scanner",
)
def research(i, name):
    if i == 0:
        box((0, 0, 0.118), (1.201, 1.151, 0.24), stone)
        cyl((0, 0, 0.957), 0.167, 1.68, gun)
        cyl((0, 0, 1.671), 0.249, 1.139, steel, X)
        with part("Collector", (0, 0, 1.661)):
            with at((0, 0, 1.661), (0.573, 0, 0)):
                grid_panel((0, 0, 0.224), 11, 6)
                for s in sides:
                    box((s * 0.521, 0, 0.077), (0.09, 2.253, 0.23), iron)
    if i == 1:
        cyl((0, 0, 1.929), 0.066, 3.86, steel)
        for j, (a, b) in enumerate(circle(3)):
            stick((0.739 * a, 0.739 * b, 0.036), (0, 0, 1.201), 0.041, teal)
        with part("Cups", (0, 0, 3.911)):
            cyl((0, 0, 3.911), 0.139, 0.191, red)
            for j in range(3):
                with at((0, 0, 3.903), (0, 0, j * T / 3)):
                    cyl((0.291, 0, 0), 0.026, 0.566, gun, X)
                    lathe(
                        (0.602, 0, 0),
                        [
                            (0.188, -0.064),
                            (0.191, 0.016),
                            (0.137, 0.131),
                            (0.047, 0.167),
                        ],
                        white,
                        n=12,
                        axis=Y,
                    )
                    disk((0.602, -0.066, 0), 0.157, 0.022, gray)
        if detail("Battery box, sensor shields and radio aerial"):
            box((0, -0.097, 1.471), (0.397, 0.251, 0.513), gold)
            for j in range(5):
                cyl((0, 0, 2.174 + 0.121 * j), 0.223, 0.088, white, r2=0.136)
            cyl((0.146, -0.032, 1.963), 0.019, 0.739, iron)
    if i == 2:
        box((0, 0, 0.093), (0.874, 0.737, 0.184), slate)
        box((0, 0, 0.623), (0.441, 0.458, 1.119), teal)
        with at((0, 0, 1.158), (0.287, 0, 0)):
            box(O, (0.998, 0.752, 0.183), coal)
            cyl((0.203, -0.064, 0.164), 0.164, 0.178, red)
            if detail("Glass safety cover, striped caution strip and selector keys"):
                box((0.203, -0.067, 0.23), (0.422, 0.422, 0.292), glass, 0.044)
                for u in row(4, 0.172):
                    box((-0.312, u, 0.098), (0.192, 0.134, 0.038), steel)
                    stick((-0.32, u, 0.112), (-0.31, u - 0.06, 0.224), 0.027, ivory)
                for u in row(5, 0.108):
                    box(
                        (0.19 + u, 0.256, 0.097),
                        (0.046, 0.099, 0.012),
                        gold,
                        0.006,
                        (0, 0, -0.46),
                    )
    if i == 3:
        for a, b in circle(4):
            stick((a * 1.397, b * 1.396, 0), (a * 0.819, b * 0.831, 2.319), 0.095, gun)
        cyl((0, 0, 2.219), 1.356, 0.287, blue, n=8)
        ell((0, 0, 3.261), (1.485, 1.483, 1.54), white, n=14, m=8)
        if detail("Radome seams, access cable and deck guard"):
            for j in range(6):
                with at((0, 0, 3.261), (0, 0, j * P / 6)):
                    arc(O, 1.49, 0.016, fog, -0.661, P + 0.664, F, n=18)
            for a, b in circle(8):
                cyl((a * 1.676, b * 1.676, 2.517), 0.034, 0.619, orange)
            for z in [2.271, 2.777]:
                ring((0, 0, z), 1.693, 0.046, orange, n=8)
            cyl((0, 0, 2.219), 1.748, 0.137, steel, n=8)
            for t in sides:
                stick((0.016, 1.293 * t, 0.316), (0.904, 0, 1.994), 0.04, steel)
    if i == 4:
        box((0, 0, 0.069), (1.152, 1.299, 0.129), steel)
        tube(
            [
                (0, 0.587, 0.051),
                (0, 0.587, 2.321),
                (0, 0.517, 2.414),
                (0, 0.388, 2.471),
                (0, -0.077, 2.472),
                (0, -0.186, 2.409),
                (0, -0.186, 2.299),
            ],
            0.061,
            gold,
            12,
        )
        cyl((0, -0.184, 2.239), 0.278, 0.209, green, r2=0.067)
        cyl((0, 0.261, 1.028), 0.126, 0.228, teal, r2=0.309)
        if detail("Drain grate, pull chain, eyewash heads and safety cross"):
            for x in row(9, 0.108):
                box((x, -0.016, 0.134), (0.039, 0.964, 0.021), iron)
            tube(
                [(0, 0.376, 2.443), (0.41, 0.361, 2.317), (0.419, 0.349, 1.468)],
                0.024,
                gun,
            )
            ring((0.416, 0.354, 1.354), 0.119, 0.023, red, Y)
            box((0, 0.506, 1.792), (0.572, 0.107, 0.514), green)
            cross_symbol((0, 0.441, 1.816), 0.193, white)
            for t in sides:
                ell((t * 0.136, 0.201, 1.131), 0.066, red)
    if i == 5:
        box((0, 0, 0.931), (1.348, 0.813, 1.862), ivory, 0.119, k=2)
        box((0, -0.409, 1.175), (1.163, 0.139, 1.064), navy)
        box((0, -0.481, 1.377), (0.912, 0.104, 0.379), aqua)
        box((0, -0.52, 0.761), (0.918, 0.419, 0.087), gun)
        if detail("Sample vials, scan line, readout bars and status lamp"):
            for j, x in enumerate(row(5, 0.168)):
                cyl(
                    (x, -0.578, 0.921), 0.057, 0.232, [gold, teal, coral, sky, green][j]
                )
                cyl((x, -0.58, 1.048), 0.062, 0.058, white)
                box((x, -0.533, 1.317), (0.083, 0.019, 0.107 + j * 0.039), white)
            for x in row(4, 0.167):
                disk((x, -0.473, 0.538), 0.052, 0.172, red if x < 0 else green)
            cyl((0.369, 0, 1.918), 0.119, 0.223, lamp)
    if i == 6:
        for x in row(3, 1.747):
            box((x, 0, 0.127), (0.267, 1.363, 0.251), stone)
            box((x, 0, 0.426), (0.119, 0.122, 0.749), iron)
            box((x, 0, 0.454), (0.137, 1.749, 0.124), gun)
        for j, y in enumerate(row(3, 0.587)):
            tube(
                [
                    (-2.026, y, 0.712),
                    (1.764, y, 0.717),
                    (2.128, y, 0.911),
                    (2.34, y, 1.236),
                    (2.34, y, 2.038),
                ],
                0.233,
                [sky, white, orange][j],
                12,
            )
            if detail("Joint flanges, intake screens and bolted saddles"):
                for x in row(3, 1.741):
                    cyl((x, y, 0.713), 0.276, 0.094, gun, X, n=12)
                cyl((2.34, y, 2.033), 0.272, 0.103, steel)
                cyl((2.34, y, 2.088), 0.191, 0.023, ink)
                for z in row(3, 0.08):
                    cyl((-2.04, y, 0.71 + z), 0.016, 0.368, gun, Y)
    if i == 7:
        for t in sides:
            box((t * 1.119, 0, 1.363), (0.282, 0.862, 2.741), white, 0.083)
            box((t * 1.124, -0.423, 1.693), (0.186, 0.069, 1.716), teal)
            box((t * 1.114, 0, 0.192), (0.469, 1.107, 0.379), navy)
        box((0, 0, 2.731), (2.544, 0.861, 0.309), blue, 0.081)
        if detail("Infrared beam ports, overhead camera and status lamps"):
            for s in sides:
                for z in row(9, 0.227):
                    cyl((s * 0.984, 0, 1.389 + z), 0.047, 0.104, red, X)
                box((0.786 * s, -0.441, 2.714), (0.517, 0.09, 0.133), mint)
            box((0, -0.221, 2.494), (0.412, 0.321, 0.217), gun)
            disk((0, -0.386, 2.484), 0.103, 0.078, ink)
            disk((0, -0.432, 2.487), 0.064, 0.037, aqua)


def heart(p, r, c):
    with at(p, scale=r):
        for s in sides:
            ell((s * 0.36, 0, 0.16), (0.508, 0.26, 0.694), c, (0, 0.532 * s, 0), n=14)
        poly([(-0.789, 0.083), (0, -0.948), (0.791, 0.087)], 0, 0.247, c, F)


def bouquet(p, r):
    with at(p, scale=r):
        for j, (a, b) in enumerate(circle(5)):
            blade(O, (1.238 * a, 0.359, 1.281 * b), 0.314, fern, bias=0.187)
            flower(
                (0.593 * a, -0.256, 0.606 * b),
                0.501,
                white if j % 2 else pink,
                cream,
                k=6,
                rot=(1.38, 0, 0),
            )
        flower((0, -0.589, 0), 0.618, rose, cream, 8, (1.41, 0, 0))


@group(
    "celebration",
    "wedding_arch aisle_stand guest_chairs string_of_flags dance_floor photo_booth balloon_cluster festival_speaker band_drum festival_kite confetti_tubes finish_banner",
)
def party(i, name):
    if i == 0:
        for t in sides:
            cyl((t * 2.079, 0, 1.703), 0.096, 3.398, ivory)
            cyl((t * 2.079, 0, 0.187), 0.342, 0.381, white, r2=0.273)
            cyl((t * 2.079, 0, 0.623), 0.219, 0.657, teal, r2=0.138)
        arc((0, 0, 3.328), 2.077, 0.124, white, axis=F, n=28)
        arc((0, 0, 3.314), 1.883, 0.065, gold, axis=F, n=24)
        heart((0, -0.176, 5.307), 0.561, rose)
        if detail("Rose sprays, greenery, curled ribbons and heart clasp"):
            for s in sides:
                for j in range(3):
                    ang = 0.127 + j * 0.58
                    p = (2.052 * s * cos(ang), -0.134, 3.312 + 2.082 * sin(ang))
                    bouquet(p, 0.377 if j == 0 else 0.281)
                for t in sides:
                    curl(
                        [
                            (2.061 * s, -0.144, 3.462),
                            (2.787 * s, -0.398, 2.833),
                            (1.636 * s, -0.591, 2.662),
                            ((2.188 + t * 0.18) * s, -0.467, 1.868),
                        ],
                        0.054,
                        blush if t > 0 else rose,
                    )
                for j in range(7):
                    ang = j * 0.206
                    stick(
                        (1.866 * s * cos(ang), 0, 3.312 + 1.882 * sin(ang)),
                        (
                            s * 2.078 * cos(ang + 0.084),
                            0,
                            3.31 + 2.074 * sin(ang + 0.084),
                        ),
                        0.033,
                        gilt,
                    )
            socket("Center", (0, 0, 0))
    if i == 1:
        lathe(
            O,
            [
                (0.311, 0),
                (0.311, 0.136),
                (0.144, 0.216),
                (0.091, 0.897),
                (0.269, 1.02),
                (0.323, 1.168),
            ],
            white,
            n=12,
            flat=True,
        )
        pill((0, 0, 1.249), (0.461, 0.423, 0.247), leaf)
        if detail("Wrapped ribbon, floral crown, gold foot and trailing leaves"):
            for j, (a, b) in enumerate(circle(6)):
                with at((a * 0.341, b * 0.341, 1.286), (0.0, 0, j * T / 6 + P / 2)):
                    bouquet(O, 0.158)
                    blade(O, (0.072, -0.053, -0.48), 0.076, green)
            flower((0, 0, 1.475), 0.264, pink)
            ring((0, 0, 0.233), 0.146, 0.037, gilt)
            ring((0, 0, 0.873), 0.116, 0.048, rose)
    if i == 2:
        for x in row(4, 0.736):
            with at((x, 0, 0)):
                for t in sides:
                    box((t * 0.249, 0.239, 0.509), (0.058, 0.063, 1.028), ivory)
                    box((t * 0.248, -0.23, 0.241), (0.06, 0.061, 0.481), ivory)
                box((0, 0, 0.492), (0.549, 0.521, 0.083), white)
                box((0, 0.232, 0.923), (0.542, 0.059, 0.224), white)
                if detail("Spindles, seat pad and bows on the chair backs"):
                    for t in row(4, 0.112):
                        cyl((t, 0.247, 0.691), 0.021, 0.337, white)
                    box((0, 0, 0.558), (0.527, 0.483, 0.068), blush, 0.033)
                    box((0, 0.231, 0.912), (0.573, 0.101, 0.094), rose)
                    for s in sides:
                        ell(
                            (s * 0.094, 0.179, 0.924),
                            (0.111, 0.051, 0.069),
                            pink,
                            (0, -s * 0.232, 0),
                        )
                    ell((0, 0.129, 0.932), 0.058, rose)
    if i == 3:
        for t in sides:
            cyl((t * 4.528, 0, 3.265), 0.089, 6.532, wood)
            cyl((t * 4.531, 0, 0.194), 0.293, 0.393, gun)
        bunting((-4.53, 0, 6.421), (4.529, 0, 6.423), 18)
        if detail("Second string of pennants, gold finials and side ribbons"):
            bunting((-4.534, 0.104, 6.153), (-0.015, 0.024, 5.469), 9)
            bunting((0.019, 0.001, 5.472), (4.53, 0.077, 6.151), 9)
            for t in sides:
                ell((t * 4.528, 0, 6.534), 0.19, gold)
    if i == 4:
        box((0, 0, 0.131), (4.747, 4.732, 0.249), bark)
        for j, x in enumerate(row(8, 0.563)):
            for k, y in enumerate(row(8, 0.563)):
                box(
                    (x, y, 0.261), (0.556, 0.556, 0.077), ivory if (j + k) % 2 else wood
                )
        if detail("Festival light border, stage feet and brass corners"):
            for i1 in range(4):
                with at(O, (0, 0, i1 * P / 2)):
                    box((-2.256, -2.258, 0.249), (0.229, 0.237, 0.118), brass)
                    for j, x in enumerate(row(11, 0.389)):
                        disk((x, -2.367, 0.134), 0.073, 0.042, [lamp, red, sky][j % 3])
    if i == 5:
        box((0, 0, 0.127), (1.869, 1.551, 0.233), navy)
        box((0, 0.683, 1.337), (1.831, 0.138, 2.459), teal)
        for s in sides:
            box((s * 0.87, 0, 1.382), (0.119, 1.452, 2.551), red)
        box((0, 0, 2.567), (1.947, 1.576, 0.316), cream)
        box((-0.483, 0.119, 0.623), (0.687, 0.876, 0.831), wood)
        box((-0.489, 0.021, 1.078), (0.71, 0.931, 0.116), pink)
        for j in range(7):
            cyl(
                (0.181 + j * 0.088, -0.694 + 0.061 * sin(j * 2), 1.376),
                0.08,
                2.171,
                wine if j % 2 else red,
            )
        if detail("Flash bulbs, portrait lens, marquee star and photo strip"):
            for x in row(9, 0.209):
                disk((x, -0.802, 2.577), 0.061, 0.054, lamp)
            star((0, -0.847, 2.59), 0.246, gold)
            disk((-0.404, 0.57, 1.748), 0.213, 0.206, coal)
            disk((-0.407, 0.451, 1.747), 0.124, 0.081, sky)
            box((0.935, -0.266, 1.367), (0.068, 0.293, 0.659), white)
            for z in row(3, 0.203):
                box((0.971, -0.269, 1.361 + z), (0.037, 0.21, 0.154), blue)
    if i == 6:
        cyl((0, 0, 0.094), 0.267, 0.187, gold, r2=0.168)
        for j in range(9):
            a = j * 2.399
            r = 0.523 if j != 8 else 0
            x, y = r * cos(a), r * sin(a)
            z = 1.953 + (j % 3) * 0.415 if j != 8 else 3.119
            c = [red, teal, lemon, pink, mint, orange, lilac, coral, sky][j]
            ell((x, y, z), (0.29, 0.307, 0.407), c, (-y * 0.32, x * 0.316, 0), n=16)
            stick((0, 0, 0.147), (0.91 * x, 0.91 * y, z - 0.367), 0.012, honey, n=6)
            if detail("Tied nozzles, trailing party ribbons and balloon highlights"):
                cyl((0.906 * x, 0.912 * y, z - 0.394), 0.043, 0.068, c, r2=0.014)
                ell(
                    (x - 0.117, y - 0.242, z + 0.151),
                    (0.036, 0.031, 0.074),
                    white,
                    (-0.33, -0.11, -0.396),
                    n=8,
                )
                if j % 3 == 0:
                    tube(
                        [
                            (
                                x * 0.89 + 0.07 * cos(v),
                                y * 0.89 + 0.071 * sin(v),
                                z - 0.393 - 0.047 * v,
                            )
                            for v in range(26)
                        ],
                        0.015,
                        c,
                        6,
                    )
    if i == 7:
        for a, b in circle(3):
            stick((a * 0.663, b * 0.656, 0.032), (0, 0, 0.58), 0.046, iron)
        cyl((0, 0, 0.986), 0.052, 1.58, gun)
        box((0, 0, 1.985), (0.851, 0.738, 1.311), coal, 0.073, k=2)
        for z, r in ((1.791, 0.349), (2.331, 0.168)):
            disk((0, -0.374, z), r, 0.073, ink)
            disk((0, -0.419, z), r * 0.831, 0.051, slate)
            ell((0, -0.441, z), (r * 0.343, 0.065, r * 0.343), rubber)
        if detail("Surround rings, side handles, corner pads and indicator lights"):
            for z, r in ((1.791, 0.349), (2.331, 0.168)):
                ring((0, -0.416, z), r * 0.899, 0.027, gun, Y)
            for s in sides:
                box((s * 0.421, 0, 2.003), (0.048, 0.31, 0.121), gun)
                disk((0.31 * s, -0.384, 2.485), 0.036, 0.059, lamp)
    if i == 8:
        disk((0, 0, 0.652), 0.601, 0.741, red)
        for s in sides:
            disk((0, s * 0.369, 0.652), 0.582, 0.046, white)
            ring((0, s * 0.366, 0.652), 0.588, 0.049, brass, Y)
        for a, b in circle(12):
            cyl((0.586 * a, 0, 0.652 + 0.586 * b), 0.027, 0.747, steel, Y)
        if detail("Starburst logo, bass pedal and leaning beaters"):
            star((0, -0.403, 0.651), 0.364, gold, 0.051)
            for t in sides:
                stick(
                    (t * 0.441, -0.532, 0.049), (t * 0.797, -0.481, 0.839), 0.031, wood
                )
                ell((t * 0.797, -0.489, 0.839), 0.094, ivory)
                beam((t * 0.424, 0, 0.386), (t * 0.698, 0, 0.027), 0.077, gun)
            box((0, 0.561, 0.049), (0.246, 0.554, 0.096), iron)
            stick((0, 0.563, 0.094), (0, 0.461, 0.511), 0.021, gun)
            ell((0, 0.455, 0.514), 0.067, cream)
    if i == 9:
        for s in sides:
            poly(
                [(0, 2.714), (s * 0.615, 2.111), (0, 2.107)],
                0,
                0.052,
                red if s < 0 else gold,
                F,
            )
            poly(
                [(0, 2.109), (s * 0.618, 2.11), (0, 1.257)],
                0,
                0.051,
                blue if s < 0 else mint,
                F,
            )
        tube(
            [
                (0.239 * sin(j * 0.36), 0.06 * cos(j * 0.39), 1.271 - j * 0.056)
                for j in range(23)
            ],
            0.017,
            honey,
            6,
        )
        if detail("Bamboo spars and ribbon bow tails"):
            cyl((0, 0.026, 1.927), 0.024, 1.534, wood)
            cyl((0, 0.021, 2.107), 0.025, 1.251, bark, X)
            for j in range(3, 23, 4):
                x = 0.238 * sin(j * 0.36)
                for s in sides:
                    poly(
                        [
                            (x, 1.268 - j * 0.056),
                            (x + s * 0.122, 1.349 - j * 0.056),
                            (x + 0.131 * s, 1.206 - j * 0.056),
                        ],
                        -0.06 * cos(j * 0.39),
                        0.029,
                        orange,
                        F,
                    )
        socket("Tow", (0, -0.034, 2.116))
    if i == 10:
        box((0, 0, 0.121), (1.577, 0.816, 0.259), indigo)
        for t in sides:
            for j, x in enumerate(row(4, 0.362)):
                with at((x, t * 0.177, 0.175), (-t * 0.376, x * 0.541, 0)):
                    cyl((0, 0, 0.358), 0.132, 0.725, [red, pink, blue, green][j], n=12)
                    cyl((0, 0, 0.727), 0.104, 0.018, ink)
                    if detail(
                        "Gold lips, wrapped bands, cardboard cores and star print"
                    ):
                        ring((0, 0, 0.724), 0.124, 0.021, brass)
                        for z in (0.211, 0.57):
                            cyl((0, 0, z), 0.138, 0.062, gold)
                        star((0, -0.123, 0.398), 0.101, ivory, 0.032)
    if i == 11:
        for s in sides:
            cyl((s * 3.816, 0, 3.159), 0.126, 6.317, white)
            cyl((s * 3.816, 0, 0.237), 0.39, 0.472, teal, r2=0.249)
        box((0, 0, 5.52), (7.784, 0.124, 1.326), teal)
        for s in sides:
            for j in range(6):
                for k in range(4):
                    box(
                        (s * (1.928 + 0.331 * j), -0.067, 5.019 + k * 0.331),
                        (0.332, 0.039, 0.337),
                        white if (k + j) % 2 else coal,
                        0.008,
                    )
        mini_truck((0, -0.143, 5.491), 1.474, ivory)
        if detail("Checkered panel trim, star medallions and trailing flags"):
            for s in sides:
                star((1.409 * s, -0.081, 5.52), 0.347, gold, 0.083)
                poly(
                    [(s * 3.817, 6.312), (s * 3.817, 5.617), (s * 4.872, 6.112)],
                    0,
                    0.051,
                    orange,
                    F,
                )
                ell((s * 3.814, 0, 6.353), 0.217, gold)
            socket("Finish", O)
