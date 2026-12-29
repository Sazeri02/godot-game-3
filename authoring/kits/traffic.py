"""Civilian, public service and regional transport. IDs 1150–1204."""

from fleet import *

GROUPS = []
group = group_into(GROUPS)


def cabin_open(w, x0, x1, h, c):
    box((0, -0.146, h + 0.007), (1.467, 1.316, 0.049), choc, 0.02)
    box((0, x0 + 0.092, h + 0.057), (1.493, 0.186, 0.177), nut, 0.066, k=2)
    for t in sides:
        box((t * 0.366, -0.146, h + 0.066), (0.629, 0.581, 0.104), bark, 0.05, k=2)
        box((t * 0.366, -0.134, h + 0.089), (0.509, 0.508, 0.072), wood, 0.034)
        for u in row(3, 0.119):
            box((t * 0.366 + u, -0.134, h + 0.129), (0.018, 0.456, 0.014), honey, 0.006)
        for dx in row(2, 0.171):
            with at((t * 0.35 + dx, x0 + 0.196, h + 0.124), (0, 0, P)):
                gauge(O, 0.065)
    box((0, -0.161, h + 0.128), (0.174, 0.644, 0.239), nut, 0.059)
    ell((0, -0.228, h + 0.311), 0.061, choc)
    cyl((0, -0.228, h + 0.276), 0.018, 0.099, chrome)
    for t in sides:
        box(
            (w * 0.206 * t, 0.162, h + 0.115),
            (0.589, 0.211, 0.521),
            nut,
            0.086,
            (0.141, 0, 0),
            k=2,
        )
        box((w * 0.206 * t, 0.181, h + 0.363), (0.384, 0.181, 0.204), ivory, 0.079, k=2)
        beam(
            (t * w * 0.451, x0, h),
            (t * w * 0.388, x0 + 0.261, h + 0.507),
            0.073,
            chrome,
        )
        box((t * w * 0.452, x0 + 0.484, h), (0.084, 1.111, 0.073), nut)
    beam(
        (-w * 0.389, x0 + 0.264, h + 0.516),
        (w * 0.389, x0 + 0.264, h + 0.516),
        0.061,
        steel,
    )
    box(
        (0, x0 + 0.131, h + 0.261),
        (w * 0.817, 0.031, 0.576),
        glass,
        0.012,
        (-0.477, 0, 0),
    )
    with at((-w * 0.216, x0 + 0.281, h + 0.143), (1.056, 0, 0)):
        ring(O, 0.185, 0.027, rubber)
        cyl(O, 0.061, 0.139, gun)
        for a, b in circle(3):
            stick(O, (a * 0.177, b * 0.177, 0), 0.011, chrome)
    box((0, x1 - 0.219, h + 0.081), (w * 0.831, 0.412, 0.199), wine, 0.084, k=2)


def checkers(p, w, h, n=12):
    with at(p):
        box(O, (0.049, w, h), white)
        for a in sides:
            for j, u in enumerate(row(n, w / n)):
                box(
                    (0.023 * a, u, (-1) ** j * h * 0.243),
                    (0.022, w / n + 0.001, h * 0.5),
                    ink,
                    0.005,
                )


def posy(p, r):
    with at(p, scale=r):
        for j, (a, b) in enumerate(circle(5)):
            leafbud(O, 1.657, leaf, (0.314, 0.074, T * j / 5))
            flower((0.594 * a, 0.567 * b, 0.15), 0.59, rose if j % 2 else cream)
        flower((0, 0, 0.446), 0.673, pink, k=8)


@group(
    "cars",
    "pebble_two_door summer_wagon tailfin_cruiser rally_coupe village_taxi patrol_car orchard_roadster bubble_microcar ridge_suv wedding_limo",
)
def cars(i, name):
    d = [
        (1.611, 1.821, 1.653, -1.099, 1.033, 0.299),
        (1.881, 2.377, 2.357, -1.522, 1.424, 0.36),
        (1.972, 2.667, 2.698, -1.638, 1.611, 0.371),
        (1.81, 2.106, 2.003, -1.291, 1.263, 0.336),
        (1.866, 2.193, 2.272, -1.37, 1.286, 0.341),
        (1.986, 2.456, 2.385, -1.519, 1.417, 0.363),
        (1.697, 2.352, 1.982, -1.37, 1.342, 0.355),
        (1.497, 1.367, 1.219, -0.769, 0.699, 0.264),
        (1.97, 2.321, 2.441, -1.437, 1.543, 0.427),
        (2.067, 3.311, 3.544, -2.273, 2.51, 0.39),
    ][i]
    c = [mint, lagoon, coral, orange, gold, navy, red, "8a89c6", fern, shell][i]
    w, a, b, ys, r = compact_spec(d)
    style = [
        "road",
        "road",
        "classic",
        "sport",
        "road",
        "police",
        "classic",
        "road",
        "trail",
        "classic",
    ][i]
    accent = (
        chrome
        if i in (0, 2, 6, 9)
        else iron if i in (3, 8) else cream if i == 1 else gun
    )
    tw = 0.261 if i == 8 else 0.217
    travel_axles(w - tw * 0.876, ys, r, tw, style, steel if i in (3, 5, 8) else ivory)
    z = 2.233 * r
    low = r * 0.881
    foot = z + [0.325, 0.342, 0.269, 0.181, 0.331, 0.286, 0.204, 0.413, 0.348, 0.344][i]
    height = [0.544, 0.581, 0.49, 0.424, 0.534, 0.511, 0.481, 0.633, 0.591, 0.539][i]
    fender_blocks(w, a, b, ys, r, tw, z, c, accent)
    x0, x1, front_slope, back_slope = [
        (-0.891, 1.501, 0.362, 0.217),
        (-1.244, 2.123, 0.396, 0.164),
        (-1.019, 1.61, 0.537, 0.449),
        (-1.031, 1.619, 0.526, 0.572),
        (-1.093, 1.687, 0.433, 0.517),
        (-1.231, 1.622, 0.538, 0.48),
        (-0.82, 0.963, 0.22, 0.41),
        (-0.98, 1.092, 0.401, 0.254),
        (-1.294, 2.183, 0.257, 0.144),
        (-1.767, 2.688, 0.418, 0.389),
    ][i]
    arch_z = foot - 0.061
    coachwork(
        [
            (a, w * 0.809, low + 0.136, foot - 0.181),
            (a + 0.086, w * 0.939, low + 0.082, foot - 0.117),
            (a + 0.253, w, z - 0.113, arch_z),
            (x0, w, z - 0.131, foot),
            (x1, w, z - 0.123, foot),
            (max(b - 0.153, x1 + 0.031), w * 0.981, z - 0.081, foot - 0.047),
            (b, w * 0.856, low + 0.122, foot - 0.126),
        ],
        c,
        0.082,
    )
    if i != 6:
        roof = car_glass(
            w,
            x0,
            x1,
            foot - 0.022,
            height,
            c if i != 5 else white,
            ivory if i in (1, 4, 5, 7, 0) else c,
            front_slope,
            back_slope,
            3 if i in (1, 8) else 4 if i == 9 else 1 if i in (0, 3, 7) else 2,
        )
    else:
        cabin_open(w, x0, x1, foot, c)
    basic_trim(w, a - 0.038, b - 0.003, r + 0.087, foot - 0.23, accent)
    headlamp_pair(
        w * 0.727,
        a - 0.011,
        foot - 0.247,
        0.087 if i in (2, 3, 5) else 0.102,
        2 if i in (2, 5, 9) else 1 if i in (3, 8) else 0,
    )
    if i != 7:
        grille(
            w * 0.389,
            a - 0.021,
            foot - 0.283,
            0.236 if i != 9 else 0.364,
            i in (0, 2, 6, 9),
            3 if i != 8 else 6,
        )
    else:
        for j in range(3):
            box(
                (0, a - 0.04, foot - 0.253 - j * 0.064),
                (0.391 + 0.031 * j, 0.092, 0.036),
                iron,
            )
    if detail("Door reveals, fender mirrors, sill moldings and rear hatch latch"):
        low_mirror(w, x0 + 0.205, foot + 0.064, c)
        for s in sides:
            for j in range(1 if i in (0, 3, 6, 7) else 2):
                y = (
                    x0
                    + 0.17
                    + (x1 - x0 - 0.334)
                    * (0.87 if i in (0, 3, 6, 7) else (0.47 if j == 0 else 0.866))
                )
                handles((w * 0.5 + 0.034) * s, y, foot - 0.143, s)
                box(
                    (s * w * 0.5, y + 0.172, foot - 0.229),
                    (0.013, 0.014, 0.411),
                    tone(c, 0.62),
                    0.005,
                )
            box((s * w * 0.499, 0.032, z + 0.003), (0.04, b - a - 0.607, 0.062), accent)
        box((0, b + 0.015, foot - 0.187), (0.34, 0.084, 0.041), steel)
    if i == 0:
        box((0, b - 0.226, roof - 0.057), (w - 0.147, 0.193, 0.101), ivory, 0.041, k=2)
        for t in sides:
            arc(
                (0.054 * t, a - 0.121, foot - 0.227),
                0.033,
                0.014,
                brass,
                0.071,
                3.04,
                F,
            )
        box((0, 0.221, roof + 0.018), (0.897, 1.171, 0.068), pane, 0.033)
    if i == 1:
        roof_rack((0, 0.379, roof), 1.443, 2.056)
        for t in sides:
            box(
                (0, 0.433 + t * 0.396, roof + 0.411),
                (1.132, 0.736, 0.431),
                bark if t > 0 else clay,
                0.104,
                k=2,
            )
            for s in sides:
                strap(
                    (s * 0.347, 0.433 + t * 0.396, roof + 0.409),
                    (0.081, 0.747, 0.431),
                    sand,
                )
            box((t * w * 0.506, 0.377, z + 0.107), (0.049, 2.869, 0.16), wood)
    if i == 2:
        for s in sides:
            with at((s * w * 0.436, 1.68, foot), (0, 0, P / 2)):
                poly(
                    [(-0.477, -0.211), (0.998, -0.186), (1.059, 0.274), (0.901, 0.249)],
                    0,
                    0.22,
                    c,
                    F,
                )
                tube(
                    [(-0.339, 0, -0.102), (0.493, 0, 0.133), (0.987, 0, 0.263)],
                    0.044,
                    chrome,
                )
            box((s * 0.986, 0.309, z + 0.058), (0.048, 3.81, 0.104), ivory)
            disk((s * 0.871, b, foot + 0.063), 0.117, 0.143, red)
        ell((0, a + 0.507, foot - 0.017), (0.067, 0.236, 0.069), chrome)
    if i == 3:
        for t in sides:
            for s in sides:
                box(
                    (t * w * 0.513, s * 0.176, z + 0.013),
                    (0.052, 0.161, 0.307),
                    cream,
                    0.014,
                    (0.241, 0, 0),
                )
            disk((t * 0.327, a - 0.223, foot - 0.284), 0.126, 0.16, gun)
            disk((t * 0.326, a - 0.311, foot - 0.283), 0.097, 0.071, lamp)
            box(
                (0.256 * t, a + 0.617, foot - 0.044),
                (0.157, 1.027, 0.031),
                white,
                0.012,
                (0.093, 0, 0),
            )
            box((0.614 * t, b - 0.221, foot + 0.113), (0.076, 0.193, 0.373), ink)
        box(
            (0, b - 0.179, foot + 0.309),
            (w + 0.119, 0.273, 0.101),
            coal,
            0.041,
            (-0.131, 0, 0),
        )
        box((0, a - 0.129, foot - 0.313), (1.076, 0.164, 0.097), iron)
    if i == 4:
        box((0, 0.044, roof + 0.137), (0.72, 0.391, 0.249), lamp, 0.074, k=2)
        for t in sides:
            checkers((w * 0.513 * t, 0.039, foot - 0.227), 1.861, 0.156)
            with at((0, 0.044 - 0.19 * t, roof + 0.154), (0, 0, 0 if t > 0 else P)):
                arrow(O, 0.494, ink)
    if i == 5:
        beacon_bar((0, 0.177, roof + 0.067), 1.323)
        for t in sides:
            with at((w * 0.5 * t, -0.29, foot - 0.266), (0, 0, t * P / 2)):
                box(O, (1.037, 0.066, 0.475), white)
                star((0, -0.041, 0), 0.211, gilt, 0.048, points=6)
            box((t * 0.489, a - 0.166, 0.548), (0.087, 0.121, 0.468), gun)
        cyl((0.759, 1.99, foot + 0.471), 0.014, 1.087, coal)
    if i == 6:
        for t in sides:
            cyl((t * 0.96, 0.083, 0.462), 0.071, 1.766, chrome, Y)
            for y in row(4, 0.099):
                box(
                    (w * 0.506 * t, y - 1.153, foot - 0.169),
                    (0.047, 0.041, 0.199),
                    nut,
                    0.012,
                    (-0.329, 0, 0),
                )
        box((0, a + 0.971, foot - 0.016), (0.589, 0.713, 0.109), red, 0.054)
        box((0, a + 0.619, foot - 0.012), (0.481, 0.049, 0.068), ink)
    if i == 7:
        disk((0, b - 0.017, foot - 0.056), 0.291, 0.239, cream)
        ring((0, b + 0.089, foot - 0.047), 0.231, 0.038, c, Y)
        for t in sides:
            box((w * 0.496 * t, -0.077, z + 0.043), (0.053, 1.586, 0.088), white)
        cyl((0, 0.076, roof + 0.174), 0.024, 0.39, steel)
        ell((0, 0.077, roof + 0.382), 0.071, coral)
    if i == 8:
        roof_rack((0, 0.501, roof), 1.607, 2.347, False)
        for x in row(5, 0.329):
            disk((x, -0.576, roof + 0.237), 0.107, 0.161, gold)
        for t in sides:
            tube(
                [
                    (t * 0.573, a - 0.124, 0.541),
                    (t * 0.573, a - 0.203, foot - 0.054),
                    (t * 0.497, a - 0.222, foot + 0.039),
                    (0, a - 0.209, foot + 0.031),
                ],
                0.044,
                gun,
            )
        with at((0, b + 0.17, foot + 0.035), (0, 0, P / 2)):
            wheel(0.427, 0.248, honey, "mud", detail=0)
        box((0, b + 0.038, foot + 0.034), (0.459, 0.263, 0.292), iron)
    if i == 9:
        posy((0, -2.889, foot + 0.009), 0.228)
        for s in sides:
            beam(
                (0, -2.908, foot - 0.046),
                (s * 0.829, -1.738, foot + 0.039),
                (0.092, 0.042),
                pink,
            )
            posy((s * 0.811, -1.846, foot + 0.067), 0.158)
            box((s * w * 0.51, 0, z + 0.169), (0.053, 4.197, 0.064), brass)
        with at((0, b + 0.044, 0.989), (1.576, 0, 0)):
            posy(O, 0.257)
        for x in row(4, 0.257):
            z = 0.107 + (x + 0.517) * 0.194
            y = b + 1.012 + sin(x * 8) * 0.173
            stick((0, b, 0.486), (x, y, z), 0.012, honey)
            cyl((x, y, z), 0.071, 0.176, steel, Y)


@group(
    "public",
    "ambulance bakery_van florist_van touring_camper ice_cream_van hotel_shuttle school_bus city_double_decker trolleybus mobile_library",
)
def public_vehicles(i, name):
    w, length, r, h, paint, top = [
        (2.11, 5.74, 0.392, 2.767, white, white),
        (1.948, 4.971, 0.376, 2.432, cream, red),
        (1.736, 4.141, 0.312, 2.175, mint, white),
        (2.163, 5.683, 0.381, 2.679, teal, white),
        (2.181, 5.237, 0.374, 2.697, blush, white),
        (2.117, 6.578, 0.422, 2.917, blue, ivory),
        (2.323, 8.026, 0.464, 3.103, gold, gold),
        (2.513, 9.332, 0.468, 4.106, cherry, white),
        (2.424, 8.892, 0.453, 3.261, aqua, cream),
        (2.267, 7.159, 0.429, 3.132, purple, cream),
    ][i]
    a, b = -length * 0.49, length * 0.51
    front = a + (0.736 if i < 5 else 1.49 if i != 6 else 1.187)
    back = b - (0.869 if i < 5 else 1.754)
    axles = [front, back] if i != 7 else [front, back - 0.824, back + 0.599]
    tw = 0.252 if i < 5 else 0.287
    travel_axles(
        w - tw * 0.961, axles, r, tw, "road", chrome if i in (0, 7, 8) else ivory
    )
    fender_blocks(w, a, b, axles, r, tw, r * 2.168, paint, iron)
    x0 = a + 1.267 if i == 6 else a
    eave = h if i != 7 else 2.476
    sill = 1.217 if i == 7 else 1.422 if i >= 5 else 1.188
    stepvan(
        w,
        x0,
        b,
        eave,
        paint,
        top,
        sill,
        "old" if i in (1, 2, 3, 4, 6) else "van",
        r * 2.07,
        False,
    )
    socket("Roof", (0, 0.14, h + 0.023))
    if i not in (6, 7):
        loading_hatch(w, b, 0.873, h - 1.162, paint, i != 1)
    if i < 5:
        for t in sides:
            x = w * 0.498 * t
            if i == 0:
                side_emblem(x, 0.782, 1.937, t, "medic", 0.433)
                box((x, 0, 1.222), (0.076, length - 0.421, 0.212), red)
                box((x, 0.242, 1.043), (0.059, length - 0.902, 0.044), cherry)
                box((x, 1.836, 1.869), (0.072, 0.682, 0.819), pane)
                for y in row(2, 3.419):
                    box(
                        (t * w * 0.328, 0.2 + y, h + 0.056), (0.344, 0.312, 0.142), blue
                    )
            if i == 1:
                side_emblem(x, 0.736, 1.628, t, "bread", 0.584)
                for z in (1.154, 2.112):
                    box((x, 0.721, z), (0.064, 3.204, 0.082), red)
                for u in row(5, 0.491):
                    disk((x + 0.017 * t, 0.681 + u, 2.022), 0.129, 0.063, red, X)
            if i == 2:
                for j, y in enumerate(row(3, 0.766)):
                    side_emblem(
                        x + 0.031 * t, 0.712 + y, 1.544 - 0.104 * (j % 2), t, 3, 0.262
                    )
                box((x, 0.604, 1.011), (0.067, 2.604, 0.166), green)
            if i == 3:
                glass_band((x, 0.671, 1.776), 3, 1.198, 0.927)
                box((x, 0, 1.156), (0.074, length - 0.306, 0.274), cream)
                for y in row(4, 0.157):
                    box((x, 2.273, 1.756 + y), (0.081, 0.581, 0.051), white)
                for j in range(2):
                    box(
                        (0.552 * t, b + 0.116, 1.131 + j * 0.436),
                        (0.431, 0.252, 0.073),
                        gun,
                    )
            if i == 4:
                y = 1.053
                if t == 1:
                    box((x, 0.739, 1.797), (0.078, 2.321, 1.044), pane)
                    with part("HatchCover", (x, 0.719, 2.249)):
                        box(
                            (x + 0.427, 0.738, 2.491),
                            (0.969, 2.492, 0.106),
                            cream,
                            0.05,
                            (0, -0.316, 0),
                        )
                        for v in row(6, 0.414):
                            box(
                                (x + 0.427, 0.738 + v, 2.536),
                                (0.984, 0.201, 0.061),
                                red,
                                0.019,
                                (0, -0.316, 0),
                            )
                    box((x + 0.062, 0.747, 1.326), (0.544, 2.491, 0.114), ivory)
                    for j, v in enumerate(row(5, 0.356)):
                        cyl(
                            (x + 0.114, 0.799 + v, 1.481),
                            0.127,
                            0.241,
                            [rose, cream, sky, wood, mint][j],
                        )
                        cyl((x + 0.114, 0.799 + v, 1.624), 0.133, 0.046, chrome)
                else:
                    side_emblem(x, 0.743, 1.637, t, 1, 0.437)
                for j, v in enumerate(row(8, 0.509)):
                    disk(
                        (x, 0.141 + v, 1.081), 0.119, 0.052, rose if j % 2 else white, X
                    )
        if i == 0:
            beacon_bar((0, a + 0.531, h + 0.062), 1.554, 2)
            cross_symbol((0, a - 0.111, 2.349), 0.134, red)
            for t in sides:
                disk((t * 0.861, b, 2.412), 0.107, 0.116, red)
        if i == 1:
            roof_rack((0, 0.477, h + 0.028), 1.599, 2.379)
            for x in row(3, 0.457):
                ell((x, 0.492, h + 0.309), (0.224, 0.913, 0.243), oak, n=16, q=0.749)
                for y in row(4, 0.343):
                    ell(
                        (x, y + 0.474, h + 0.527),
                        (0.107, 0.061, 0.036),
                        cream,
                        (0, 0, -0.347),
                    )
        if i == 2:
            box((0, 0.429, h + 0.133), (1.417, 1.429, 0.246), wood)
            for j, v in enumerate(row(5, 0.251)):
                for t in sides:
                    stick(
                        (v, t * 0.36 + 0.48, h + 0.212),
                        (v * 1.13, 0.48 + t * 0.461, h + 0.559),
                        0.021,
                        leaf,
                    )
                    flower(
                        (v * 1.126, 0.474 + t * 0.466, h + 0.569),
                        0.179,
                        [gold, pink, rose, white, lilac][j],
                        rot=(0.774, 0, 0),
                    )
        if i == 3:
            box((0, 0.021, h + 0.172), (w * 0.899, 4.249, 0.301), cream, 0.144, k=2)
            box((0, 0.179, h + 0.329), (1.642, 3.634, 0.119), white, 0.054)
            with at((0, b + 0.153, 1.716), (0, 0, P / 2)):
                wheel(0.374, 0.239, white, "road", detail=0)
        if i == 4:
            shop_icon((0, 0.031, h + 0.366), 1, 0.486)
            box((0, a - 0.104, 2.362), (1.52, 0.083, 0.166), rose)
            for x in row(7, 0.219):
                disk((x, a - 0.176, 2.36), 0.053, 0.071, lamp)
    else:
        left = x0 + 1.41
        right = b - 0.193
        n = [5, 6, 7, 7, 4][i - 5]
        for t in sides:
            x = w * 0.499 * t
            if i == 9:
                if t < 0:
                    glass_band((x, 0.61, 2.144), 4, 1.142, 0.936)
                else:
                    box((x, 0.683, 1.817), (0.077, 4.671, 1.481), umber)
                    for j, z in enumerate(row(3, 0.452)):
                        box((x + 0.043, 0.696, 1.627 + z), (0.177, 4.733, 0.076), honey)
                        for k, y in enumerate(row(26, 0.169)):
                            d = 0.297 + 0.103 * cos(j + 2.393 * k)
                            box(
                                (x + 0.059, 0.691 + y, 1.653 + z + d * 0.5),
                                (0.138, 0.144, d),
                                [cream, green, red, blue, honey][(2 * k + j) % 5],
                            )
            else:
                space = (right - left) / n
                glass_band(
                    (x, (left + right) * 0.5, (sill + eave - 0.373) * 0.5),
                    n,
                    space,
                    eave - 0.403 - sill,
                    frame=ink if i == 6 else top,
                )
            if i == 7:
                glass_band((x, (a + b) * 0.5, 3.229), 9, (length - 0.489) / 9, 1.034)
                for z in [1.154, 2.442, 3.866]:
                    box((x, 0.099, z), (0.077, length - 0.303, 0.126), cream)
            if i == 6:
                for z in (1.054, 1.257, 2.69):
                    box((x, 0.699, z), (0.11, length - 1.763, 0.11), ink)
                if t < 0:
                    disk((x, -0.55, 1.951), 0.491, 0.237, red, X, n=8)
            if i in (5, 8):
                box(
                    (x, 0.082, 1.199),
                    (0.079, length - 0.423, 0.29),
                    cream if i == 5 else green,
                )
                box((x, 0.082, 0.968), (0.088, length - 0.614, 0.077), gold)
            if t > 0 and i != 9:
                for j in range(2):
                    y = left + 0.29 + j * 0.478
                    box((x + 0.077, y, 1.543), (0.078, 0.473, 1.949), ink)
                    for v in (1.176, 2.007):
                        box((x + 0.119, y, v), (0.037, 0.379, 0.741), bay)
                box((x + 0.089, left + 0.537, 0.579), (0.323, 1.043, 0.116), gun)
        if i == 5:
            box((0, a - 0.068, h - 0.343), (1.559, 0.091, 0.396), sky)
            for x in row(5, 0.293):
                star((x, a - 0.131, h - 0.314), 0.119, white, 0.052)
            roof_rack((0, 1.193, h + 0.051), 1.828, 2.862)
            for j, v in enumerate(row(3, 0.617)):
                box(
                    (v, 1.181, h + 0.512),
                    (0.603, 1.762, 0.721),
                    [cream, oak, clay][j],
                    0.1,
                    k=2,
                )
        if i == 6:
            box((0, a + 0.681, 1.121), (w * 0.759, 1.417, 0.789), gold, 0.154, k=2)
            grille(0.951, a - 0.039, 1.025, 0.512, False, 6)
            lamps(1.354, a - 0.04, 1.128, 0.117)
            box((0, x0 - 0.036, h - 0.274), (1.166, 0.121, 0.287), ink)
            for t in sides:
                for j in range(2):
                    disk(
                        (t * (0.756 + 0.209 * j), x0 - 0.094, h - 0.306),
                        0.094,
                        0.066,
                        red if j else orange,
                    )
            loading_hatch(w, b, 0.931, 1.793, gold)
        if i == 7:
            box(
                (0, 0.093, 3.161),
                (w - 0.009, length - 0.016, 1.699),
                cherry,
                0.164,
                k=2,
            )
            for t in sides:
                box(
                    (0, 0.09 + (length * 0.5 - 0.016) * t, 3.261),
                    (w * 0.829, 0.083, 1.053),
                    pane,
                )
                box(
                    (0, 0.09 + (length * 0.5 + 0.01) * t, 3.266),
                    (0.133, 0.081, 1.129),
                    red,
                )
            box(
                (0, 0.097, 4.041), (w - 0.073, length - 0.186, 0.171), white, 0.081, k=2
            )
            box((0, a - 0.057, 2.509), (1.161, 0.182, 0.367), ink)
            for t in sides:
                tail_light((t * 0.868, b, 1.228))
            box((0, b + 0.043, 1.802), (1.642, 0.074, 0.698), pane)
            box((0, b + 0.079, 1.801), (0.084, 0.091, 0.72), red)
            for v in row(3, 0.12):
                box((0, b + 0.052, 1.129), (0.991, 0.087, 0.057), wine)
        if i == 8:
            for t in sides:
                with part(
                    "Pole_" + ("L" if t < 0 else "R"), (t * 0.487, -0.623, h + 0.239)
                ):
                    stick(
                        (t * 0.487, -0.623, h + 0.239),
                        (t * 0.413, 3.632, h + 1.753),
                        0.052,
                        gun,
                    )
                    cyl((t * 0.413, 3.641, h + 1.763), 0.072, 0.451, iron, Y)
                box((t * 0.486, -0.621, h + 0.147), (0.341, 0.374, 0.293), gun)
            for j, y in enumerate(row(5, 0.323)):
                box((0, -1.996 + y, h + 0.112), (1.383, 0.231, 0.194), iron)
        if i == 9:
            shop_icon((0, -0.677, h + 0.156), 5, 0.625)
            with part("SideShade", (w * 0.501, 0.687, 2.661)):
                box(
                    (w * 0.5 + 0.574, 0.697, 2.547),
                    (1.289, 4.893, 0.124),
                    cream,
                    0.051,
                    (0, 0.183, 0),
                )
                for v in row(9, 0.532):
                    box(
                        (w * 0.5 + 0.578, 0.7 + v, 2.602),
                        (1.299, 0.249, 0.076),
                        purple,
                        0.021,
                        (0, 0.183, 0),
                    )
    if detail("Fleet route reflectors and lower rocker steps"):
        for t in sides:
            for y in row(4, length * 0.254):
                cyl((t * w * 0.508, y, 0.878), 0.042, 0.066, orange, X)
            box((t * w * 0.496, x0 + 0.861, 0.563), (0.169, 0.594, 0.069), gun)


@group(
    "service",
    "fire_ladder_engine gutter_sweeper refuse_packer ready_mix_drum kerosene_tanker rescue_wrecker livestock_carrier orchard_cherry_picker alpine_snowplow timber_hauler",
)
def service(i, name):
    c = [red, lagoon, lime, orange, marine, mustard, green, white, oxide, pine][i]
    top = [white, white, green, ivory, white, orange, cream, blue, orange, honey][i]
    r = [0.46, 0.365, 0.488, 0.503, 0.49, 0.427, 0.455, 0.42, 0.5, 0.513][i]
    w = 2.292 if i not in (1, 5, 7) else 1.988 if i == 1 else 2.108
    l = [7.61, 4.247, 7.489, 7.43, 7.952, 6.38, 7.893, 5.77, 5.824, 8.963][i]
    a = -l * 0.51
    b = a + l
    end = a + [2.205, 1.481, 1.817, 1.954, 1.868, 1.851, 2.021, 1.793, 2.044, 1.965][i]
    d = b - end - 0.111
    m = b - d * 0.5
    h = 2.24 * r
    z = h + 0.128
    high = 1.962 if i != 1 else 1.773
    dual = i in (0, 2, 3, 4, 6, 9)
    ax = [a + (end - a) * 0.59] + (
        [b - 1.119 - 2.58 * r, b - 1.119] if dual else [b - 0.843]
    )
    travel_axles(
        w - 0.364,
        ax,
        r,
        0.344 if i != 1 else 0.288,
        "road" if i not in (8, 9) else "all",
        ivory,
        True,
        c,
    )
    box((0, (a + b) * 0.5, 0.684 * h), (w * 0.612, l - 0.164, 0.513 * h), iron, 0.077)
    cab(
        w,
        a,
        end,
        h,
        high,
        c,
        top if i != 0 else red,
        i in (0, 6, 8),
        True,
        beacon=orange if i in (1, 2, 5, 7, 8) else None,
    )
    headlamp_pair(w * 0.71, a - 0.019, h + 0.429, 0.121, i % 3)
    grille(w * 0.464, a - 0.006, h + 0.396, 0.524, i in (6, 8), 4)
    box(
        (0, a + 0.016, h - 0.153),
        (w + 0.075, 0.309, 0.321),
        chrome if i in (0, 6, 9) else gun,
        0.074,
        k=2,
    )
    box((0, m, z - 0.091), (w, d, 0.205), tone(c, 0.86))
    box((0, b - 0.112, z - 0.326), (w + 0.054, 0.238, 0.223), gun)
    for t in sides:
        tail_light((t * w * 0.371, b + 0.018, z - 0.309))
        box(
            (t * w * 0.393, end + 0.593, z - 0.328),
            (0.341, 1.113, 0.461),
            gun,
            0.082,
            k=2,
        )
        if detail(
            "Fuel cradle straps, step lights, front tie points and fleet markers"
        ):
            for v in row(2, 0.619):
                box(
                    (t * w * 0.403, end + 0.593 + v, z - 0.327),
                    (0.352, 0.054, 0.463),
                    steel,
                )
            for x in row(3, d * 0.362):
                cyl((t * w * 0.502, m + x, z - 0.099), 0.037, 0.029, orange, X, 0, 8)
            ring((t * 0.635, a - 0.136, h - 0.18), 0.072, 0.02, iron, F, n=12, k=6)
    plate((0, b + 0.023, z - 0.326))
    if i == 0:
        beacon_bar((0, a + 0.541, h + high + 0.082), 1.476, 2)
        box((0, m, z + 0.712), (w, d, 1.487), red, 0.096, k=2)
        for t in sides:
            x = t * w * 0.499
            box((x, m, z + 0.366), (0.052, d - 0.068, 0.188), white)
            for j, v in enumerate(row(3, 1.483)):
                y = m + v
                box((x, y, z + 0.834), (0.091, 1.31, 0.993), gun)
                box((x * 1.046, y, z + 0.826), (0.052, 1.207, 0.897), steel)
                for u in row(4, 0.175):
                    box((x * 1.076, y, z + 0.841 + u), (0.018, 1.158, 0.028), gun)
                box((x * 1.086, y, z + 0.491), (0.057, 0.49, 0.099), ink)
            for v in row(3, 0.459):
                disk((x * 1.033, m + v, z + 0.164), 0.115, 0.132, chrome, X)
        box((0, b, z + 0.732), (1.857, 0.117, 1.139), iron)
        for j in range(6):
            box((0, b + 0.074, z + 0.296 + 0.17 * j), (1.734, 0.071, 0.148), steel)
        box((0, b + 0.143, z + 0.344), (0.621, 0.107, 0.076), iron)
        for t in sides:
            box((t * 0.996, b, z + 1.156), (0.136, 0.16, 0.303), lamp)
        cyl((0, m + 0.794, z + 1.551), 0.735, 0.236, steel)
        with part("Turntable", (0, m + 0.794, z + 1.618)):
            cyl((0, m + 0.794, z + 1.706), 0.672, 0.222, red)
            with part("Ladder", (0, m + 0.794, z + 1.928)):
                for t in sides:
                    box((t * 0.427, m + 0.784, z + 1.894), (0.173, 0.592, 0.515), red)
                p = (0, m + 0.804, z + 2.015)
                q = (0, a + 0.426, z + 2.524)
                ladder_rail(p, q, 0.838, chrome, 18, 0.072)
                for t in sides:
                    for j in range(16):

                        def f(k):
                            return V(p).lerp(V(q), k / 16) + V(
                                (t * 0.417, 0, 0.302 * (k % 2))
                            )

                        stick(f(j), f(j + 1), 0.024, steel)
                    stick(
                        V(p) + V((t * 0.417, 0, 0.302)),
                        V(q) + V((t * 0.417, 0, 0.302)),
                        0.049,
                        chrome,
                    )
                with part("Basket", (0, q[1], q[2])):
                    box(
                        (0, q[1] - 0.167, q[2] + 0.196),
                        (1.233, 0.719, 0.596),
                        red,
                        0.062,
                    )
                    box((0, q[1] - 0.167, q[2] + 0.485), (1.28, 0.75, 0.079), white)
    elif i == 1:
        coachwork(
            [
                (m - d * 0.5, w - 0.25, z, z + 1.413),
                (m - 0.56, w, z, z + 1.654),
                (b - 0.25, w, z, z + 1.455),
                (b - 0.024, w - 0.109, z, z + 0.873),
            ],
            lagoon,
        )
        for t in sides:
            for j in range(5):
                box(
                    (w * 0.497 * t, m - 0.338 + 0.161 * j, z + 0.846),
                    (0.061, 0.072, 0.587),
                    pine,
                    0.019,
                    (-0.22, 0, 0),
                )
            pipe = [
                (t * 0.821, m + 0.575, z + 0.725),
                (t * 0.963, m + 0.395, z + 0.333),
                (t * 1.098, m - 0.21, 0.39),
                (t * 1.111, a - 0.039, 0.275),
            ]
            tube(pipe, 0.107, iron)
            p = (1.121 * t, a - 0.184, 0.209)
            beam((0.654 * t, a + 0.462, 0.465), p, 0.116, steel)
            with part("Broom_" + ("L" if t < 0 else "R"), p):
                cyl(p, 0.335, 0.132, orange)
                cyl((p[0], p[1], 0.102), 0.428, 0.179, iron, r2=0.277)
                for x, y in circle(18):
                    stick(
                        (p[0] + x * 0.297, p[1] + y * 0.297, 0.171),
                        (p[0] + x * 0.469, p[1] + y * 0.469, 0.026),
                        0.037,
                        slate,
                        n=6,
                    )
        box((0, b - 0.019, z + 0.38), (1.5, 0.128, 0.618), pine)
    elif i == 2:
        box((0, m - 0.41, z + 0.958), (w, d - 0.793, 1.961), green, 0.248, k=3)
        for t in sides:
            x = w * 0.481 * t
            box((x, m - 0.446, z + 1.093), (0.142, d - 1.112, 1.547), lime)
            for v in row(4, 0.879):
                box(
                    (x * 1.067, m - 0.446 + v, z + 0.994),
                    (0.065, 0.107, 1.728),
                    leaf,
                    0.025,
                    (-0.213, 0, 0),
                )
            box((x * 1.074, m - 0.441, z + 1.351), (0.06, d - 1.076, 0.152), white)
            stick((x, b - 1.273, z + 1.67), (x, b - 0.256, z + 0.192), 0.047, gun)
        with part("Compactor", (0, b - 0.921, z + 1.827)):
            box(
                (0, b - 0.447, z + 0.871),
                (w - 0.144, 1.043, 1.857),
                green,
                0.151,
                (0.238, 0, 0),
                k=2,
            )
            box(
                (0, b + 0.137, z + 0.714),
                (1.82, 0.287, 0.848),
                iron,
                0.071,
                (0.238, 0, 0),
            )
            box((0, b + 0.193, z + 0.182), (2.311, 0.542, 0.314), orange)
            with at((0, b + 0.472, z + 0.181), (0, 0, P)):
                stripes(O, 2.034, 0.241, iron, 8)
    elif i in (3, 4):
        for y in row(2, d * 0.524):
            box((0, m + y, z + 0.207), (1.706, 0.353, 0.439), gun)
        if i == 3:
            # The drive and pour ring share a tilted shaft, concrete leaves the high end.
            p = (0, m - 0.09, z + 1.162)
            ladder_rail(
                (0.774, b - 0.19, z),
                (0.712, b - 0.571, z + 1.828),
                0.355,
                steel,
                7,
                0.035,
            )
            with part("Mixer", p), at(p, (0.211, 0, 0)):
                lathe(
                    O,
                    [
                        (0.32, -2.115),
                        (0.64, -1.774),
                        (0.989, -1.169),
                        (1.063, -0.618),
                        (1.061, 0.308),
                        (0.94, 0.904),
                        (0.402, 2.243),
                        (0.389, 2.352),
                    ],
                    ivory,
                    28,
                    Y,
                )
                for u, ra, rb in [
                    (-0.802, 0.993, 1.074),
                    (-0.063, 1.072, 1.072),
                    (0.682, 1.049, 0.916),
                ]:
                    cyl((0, u, 0), ra, 0.364, orange, Y, 0.009, 28, rb)
                cyl((0, 2.341, 0), 0.471, 0.234, iron, Y)
            note(drum_axis=[0, 0.209, -0.978])
            box((0, m - d * 0.385, z + 0.482), (0.946, 0.488, 0.947), orange)
            box((0, b - 0.396, z + 0.607), (0.706, 0.356, 1.291), orange)
            stick((0, b - 0.406, z + 1.142), (0, b - 0.231, z + 1.777), 0.129, iron)
            disk((0, b - 0.241, z + 1.107), 0.171, 0.392, gun)
            with part("Chute", (0, b - 0.158, z + 1.022)):
                beam(
                    (0, b - 0.243, z + 1.099),
                    (0.642, b + 0.443, z + 0.56),
                    (0.488, 0.115),
                    steel,
                )
            cyl((0, b - 0.183, z + 1.891), 0.318, 0.584, steel, r2=0.57)
        else:
            lathe(
                (0, m, z + 1.062),
                [
                    (0.312, -d * 0.5),
                    (0.803, -d * 0.489),
                    (1.004, -d * 0.443),
                    (1.03, -d * 0.37),
                    (1.03, d * 0.37),
                    (1.002, d * 0.44),
                    (0.791, d * 0.488),
                    (0.243, d * 0.498),
                ],
                cream,
                28,
                Y,
            )
            for y in row(3, 1.873):
                cyl((0, m + y, z + 1.062), 1.044, 0.114, steel, Y, n=28)
                cyl((0, m + y, z + 2.114), 0.329, 0.144, marine)
            for t in sides:
                box((1.019 * t, m, z + 1.163), (0.066, d * 0.844, 0.362), red, 0.024)
                box((1.034 * t, m, z + 0.944), (0.042, d * 0.792, 0.067), mustard)
            ladder_rail(
                (0.48, b - 0.064, z + 0.013), (0.48, b - 0.169, z + 2.14), 0.411, gun, 8
            )
            disk((-0.29, b - 0.01, z + 1.074), 0.376, 0.212, orange)
    elif i == 5:
        for t in sides:
            box(
                (t * 0.834, m - 0.069, z + 0.356),
                (0.426, d - 0.233, 0.741),
                mustard,
                0.063,
            )
            for y in row(2, 1.592):
                box((t * 1.046, m + y, z + 0.328), (0.041, 1.427, 0.49), orange)
                box((t * 1.071, m + y, z + 0.454), (0.031, 0.332, 0.077), chrome)
            stick(
                (t * 0.771, m - 1.244, z + 0.653),
                (t * 0.386, m - 1.56, z + 1.633),
                0.044,
                gun,
            )
        hoist((0, m - 1.24, z), d * 0.846, mustard)
        beacon_bar((0, m - 1.56, z + 1.634), 1.25, 1)
        box((0, b + 0.467, 0.476), (1.757, 0.356, 0.188), iron)
        box((0, b + 0.179, 0.463), (0.375, 1.292, 0.247), gun)
    elif i == 6:
        wood_bed(w, end + 0.128, b, z + 0.144, green, True, 0.473)
        for t in sides:
            for y in row(5, d * 0.231):
                box((t * 1.019, m + y, z + 1.259), (0.115, 0.12, 2.251), green)
            for j in range(5):
                box(
                    (t * 1.063, m, z + 0.727 + j * 0.344),
                    (0.132, d, 0.213),
                    [wood, oak, honey, wood, oak][j],
                )
            y = end + 0.223 if t < 0 else b - 0.113
            for j in range(5):
                box((0, y, z + 0.727 + j * 0.344), (2.009, 0.134, 0.235), oak)
            for x in (-0.739, 0.739):
                box((x, y + 0.079 * t, z + 1.442), (0.112, 0.106, 1.888), green)
                for v in row(2, 1.371):
                    bolt((x, y + 0.137 * t, z + 1.469 + v), 0.035, Y, steel)
            if t > 0:
                beam(
                    (-0.714, y + 0.088, z + 0.706),
                    (0.714, y + 0.088, z + 2.107),
                    0.10,
                    green,
                )
        box((0, m, z + 2.416), (w + 0.085, d + 0.133, 0.167), cream, 0.081, k=2)
    elif i == 7:
        for t in sides:
            box((t * 0.781, m, z + 0.312), (0.471, d - 0.147, 0.655), white)
            for u in row(2, 1.689):
                box((t * 1.008, m + u, z + 0.314), (0.052, 1.456, 0.416), steel)
                box((t * 1.036, m + u, z + 0.45), (0.056, 0.352, 0.076), gun)
        cyl((0, b - 0.689, z + 0.52), 0.419, 1.101, blue)
        with part("Turntable", (0, b - 0.689, z + 1.051)):
            cyl((0, b - 0.689, z + 1.131), 0.444, 0.18, steel)
            with part("Boom", (0, b - 0.689, z + 1.31)):
                mid = (0, end + 0.753, z + 1.961)
                beam((0, b - 0.689, z + 1.31), mid, 0.411, blue)
                cyl(mid, 0.288, 0.542, gun, X)
                with part("Forearm", mid):
                    beam(mid, (0, b + 0.117, z + 2.683), (0.252, 0.309), white)
                    with part("Cage", (0, b + 0.117, z + 2.683)):
                        box(
                            (0, b + 0.348, z + 2.466),
                            (1.218, 0.985, 0.814),
                            blue,
                            0.117,
                            k=2,
                        )
                        box((0, b + 0.348, z + 2.854), (1.145, 0.932, 0.098), white)
                        box((0, b + 0.348, z + 2.897), (0.956, 0.697, 0.041), navy)
                        for t in sides:
                            for s in sides:
                                cyl(
                                    (t * 0.515, b + 0.348 + s * 0.401, z + 3.023),
                                    0.024,
                                    0.34,
                                    steel,
                                )
                        tube(
                            [
                                (
                                    0.449 * copysign(1, x) + 0.076 * x,
                                    b + 0.349 + 0.327 * copysign(1, y) + 0.076 * y,
                                    z + 3.18,
                                )
                                for x, y in [
                                    (cos((j + 0.5) * T / 16), sin((j + 0.5) * T / 16))
                                    for j in range(16)
                                ]
                            ],
                            0.035,
                            chrome,
                            loop=True,
                        )
    elif i == 8:
        with part("Blade", (0, a + 0.277, 0.532)):
            for t in sides:
                beam(
                    (0.53 * t, a + 0.268, 0.535),
                    (0.826 * t, a - 0.634, 0.413),
                    0.148,
                    iron,
                )
            shield_blade((0, a - 0.929, 0.071), 3.231, 1.022, orange, True)
        coachwork(
            [(end + 0.204, 1.892, z, z + 1.204), (b - 0.142, 1.892, z, z + 1.204)],
            mustard,
        )
        cyl((0, b + 0.104, z - 0.255), 0.61, 0.099, iron)
        box((0, b - 0.069, z + 0.343), (0.52, 0.631, 1.211), orange)
        for t in sides:
            box((t * 0.997, m, z + 0.974), (0.118, d - 0.389, 0.262), cherry)
            box((t * 0.99, m, z + 1.177), (0.124, d - 0.133, 0.122), orange)
        box((0, m, z + 1.188), (1.787, d - 0.461, 0.321), white, 0.122, k=3)
    elif i == 9:
        for y in row(3, d * 0.431):
            box((0, m + y, z + 0.056), (2.357, 0.17, 0.146), iron)
            for t in sides:
                box((1.109 * t, m + y, z + 1.016), (0.124, 0.144, 2.111), orange)
        for j in range(3):
            for k, x in enumerate(row(4 - j, 0.49)):
                dy = (k % 2) * 0.211 - 0.044 * j
                p = (x, m + dy, z + 0.405 + 0.428 * j)
                cyl(p, 0.244, d - 0.144, [bark, wood, nut][(j + k) % 3], Y, 0.014, 12)
                for t in sides:
                    y = p[1] + t * (d - 0.145) * 0.5
                    disk((x, y, p[2]), 0.211, 0.026, sand, Y, 0, 12)
                    if detail("End grain cuts and dog chains"):
                        ring((x, y + t * 0.011, p[2]), 0.137, 0.012, honey, Y, 12, 6)
        for y in row(2, d * 0.246):
            tube(
                [
                    (-1.023, m + y, z),
                    (-0.986, m + y, z + 0.766),
                    (-0.376, m + y, z + 1.57),
                    (0.376, m + y, z + 1.57),
                    (0.986, m + y, z + 0.766),
                    (1.023, m + y, z),
                ],
                0.042,
                iron,
            )


def farm_axle(label, w, y, r, tw, c, arched=False, chrome_nuts=True):
    cyl((0, y, r), r * 0.212, w, iron, X)
    box((0, y, r + 0.147), (w * 0.684, 0.364, 0.412), iron)
    for t in sides:
        p = (t * w * 0.5, y, r)
        with at(p, scale=(t, 1, 1)):
            with part("Wheel_" + label + ("R" if t > 0 else "L"), O):
                wheel(r * 0.962, tw, c, "farm", 5, gun)
            if arched:
                arch(O, r, tw * 1.166, c, 0.012, P - 0.109)


def shovels(y, w, z, c):
    p = (0, y, z)
    with part("Arms", p):
        for t in sides:
            x = t * w * 0.383
            beam((x, y, z), (x, y - 1.083, z - 0.366), (0.173, 0.238), c)
            beam((x, y - 1.059, z - 0.355), (x, y - 1.707, 0.629), (0.173, 0.23), c)
            ram((x, y, z - 0.531), (x, y - 1.013, z - 0.34), 0.092)
            cyl((x, y - 1.073, z - 0.353), 0.146, 0.192, gun, X)
        cyl((0, y - 1.649, 0.657), 0.137, w * 0.889, iron, X)
        with part("Bucket", (0, y - 1.684, 0.609)):
            skip_scoop((0, y - 1.769, 0.209), w + 0.461, 1.049, c)


@group(
    "plant",
    "orchard_tractor grain_combine mini_excavator quarry_dozer tandem_roller quarry_loader ride_on_mower airfield_tug creek_backhoe cedar_forwarder",
)
def works(i, name):
    c = [green, red, aqua, mustard, orange, gold, leaf, cream, orange, green][i]
    trim = [gold, cream, ivory, gun, gun, steel, gold, red, rubber, orange][i]
    if i in (0, 6, 8):
        scale = [1.12, 0.624, 1.253][(0, 6, 8).index(i)]
        with at(scale=scale):
            farm_axle("Front", 1.342, -1.037, 0.399, 0.284, cream if i == 8 else trim)
            farm_axle("Rear", 1.458, 0.821, 0.628, 0.363, trim, True)
            box((0, -0.146, 0.656), (1.019, 2.837, 0.404), iron)
            box((0, -0.86, 1.007), (0.877, 1.338, 0.644), c, 0.153, k=2)
            box((0, -1.543, 0.969), (0.642, 0.071, 0.499), iron)
            for t in sides:
                disk((t * 0.265, -1.594, 1.141), 0.083, 0.078, lamp)
                box((t * 0.431, -0.801, 1.175), (0.037, 1.087, 0.104), trim)
                box((t * 0.532, 0.024, 0.559), (0.368, 0.454, 0.064), gun)
                if detail("Bonnet gills, toe steps, drawbar and rear warning lamps"):
                    for u in row(5, 0.1):
                        box(
                            (t * 0.443, -1.078 + u, 1.001),
                            (0.017, 0.041, 0.169),
                            iron,
                            0.007,
                            (-0.227, 0, 0),
                        )
                    box((t * 0.662, 1.137, 1.305), (0.221, 0.097, 0.095), red)
            for x in row(6, 0.08):
                box((x, -1.583, 0.899), (0.031, 0.026, 0.289), steel)
            if i == 6:
                cyl((0, -0.041, 0.228), 0.806, 0.224, mustard, n=20)
                box((0.694, 0.112, 0.22), (0.556, 0.447, 0.239), gun)
                box((0, 0.448, 1.013), (0.816, 0.658, 0.401), iron)
                box(
                    (0, 0.748, 1.334),
                    (0.823, 0.19, 0.648),
                    rubber,
                    0.087,
                    (-0.105, 0, 0),
                )
                stick((0, -0.057, 1.065), (0, 0.016, 1.459), 0.065, gun)
                ring((0, 0.016, 1.47), 0.248, 0.039, rubber, (0, 0.426, 0.905))
                box((0, 1.613, 0.957), (1.135, 0.749, 0.961), gun, 0.114, k=2)
                box((0, 1.624, 1.415), (1.192, 0.832, 0.196), iron, 0.086, k=2)
            else:
                plant_seat((0, 0.527, 0.798), 1.041, 1.216, 1.497, c, i == 8)
                stack((-0.282, -0.653, 1.274), 0.978)
                cyl((0.246, -0.363, 1.45), 0.072, 0.534, iron)
                cyl((0.246, -0.363, 1.707), 0.128, 0.119, gun)
                box((0, 1.228, 0.608), (0.252, 0.557, 0.187), gun)
                socket("Hitch", (0, 1.523, 0.657))
                if i == 8:
                    shovels(-0.422, 1.409, 1.347, c)
                    with at((0, 1.172, 0.911), (0, 0, P)):
                        excavator_arm(O, 0.597, c)
                    for t in sides:
                        beam(
                            (0.303 * t, 1.201, 0.718),
                            (t * 0.973, 1.507, 0.269),
                            0.153,
                            iron,
                        )
                        box((t * 0.977, 1.507, 0.219), (0.361, 0.262, 0.118), gun)
                else:
                    box((0, -1.591, 0.531), (0.995, 0.269, 0.271), gun)
                    for x in row(5, 0.141):
                        box((x, -1.721, 0.533), (0.114, 0.085, 0.247), iron)
    elif i == 1:
        farm_axle("Front", 2.303, -1.102, 0.792, 0.493, ivory)
        farm_axle("Rear", 2.044, 1.692, 0.514, 0.362, red)
        box((0, 0.245, 1.22), (1.946, 4.534, 0.717), red)
        box((0, 1.002, 2.128), (2.306, 3.064, 1.348), red, 0.221, k=2)
        plant_seat((0, -1.339, 1.571), 1.796, 1.493, 1.731, red)
        box((0, 0.815, 2.986), (2.046, 1.895, 0.763), cherry, 0.09)
        box((0, 0.815, 3.361), (2.248, 2.091, 0.221), cream)
        box((0, 0.815, 3.47), (1.994, 1.88, 0.042), umber)
        for t in sides:
            box((t * 1.141, 1.062, 2.295), (0.069, 2.81, 0.211), cream)
            for u in row(6, 0.132):
                box((t * 1.149, 1.637 + u, 1.941), (0.077, 0.062, 0.372), wine)
            beam((0.623 * t, -1.439, 1.211), (0.69 * t, -2.661, 0.338), 0.232, iron)
        ladder_rail((1.415, -0.483, 0.388), (1.146, -0.483, 2.957), 0.414, iron, 8)
        with part("Auger", (-1.003, 0.523, 2.714)):
            tube(
                [
                    (-1.002, 0.523, 2.664),
                    (-1.563, 0.67, 3.446),
                    (-2.126, 2.812, 3.527),
                    (-2.218, 3.095, 3.148),
                ],
                0.139,
                cream,
            )
        with part("Header", (0, -1.719, 0.99)):
            box((0, -2.643, 0.294), (4.641, 1.312, 0.211), red)
            box((0, -2.201, 0.57), (4.677, 0.179, 0.788), red)
            for t in sides:
                bearing = (t * 2.229, -2.91, 0.907)
                beam((t * 2.229, -2.154, 0.61), bearing, 0.183, red)
                cyl(bearing, 0.157, 0.252, chrome, X)
                beam((t * 2.225, -2.041, 0.463), (t * 2.225, -3.779, 0.128), 0.211, red)
            with part("Reel", (0, -2.91, 0.907)):
                cyl((0, -2.91, 0.907), 0.078, 4.592, gun, X)
                for a, b in circle(5):
                    y = -2.91 + a * 0.528
                    z = 0.907 + b * 0.528
                    cyl((0, y, z), 0.048, 4.216, iron, X)
                    for x in row(4, 1.372):
                        stick((x, -2.91, 0.907), (x, y, z), 0.033, iron)
                    if detail("Reel tines, grain tank lip and sheave supports"):
                        for x in row(11, 0.371):
                            stick(
                                (x, y, z),
                                (x, y + 0.14 * a, z + 0.135 * b),
                                0.018,
                                gun,
                                n=6,
                            )
    elif i in (2, 3):
        scale = 0.87 if i == 2 else 1.246
        with at(scale=scale):
            for t in sides:
                tracks((t * 0.855, 0, 0), 3.161, 0.533, 0.722, c, 5)
            box((0, 0, 0.542), (1.761, 2.643, 0.38), iron)
            cyl((0, 0.027, 0.801), 0.781, 0.203, gun)
            if i == 2:
                with part("Slew", (0, 0.046, 0.861)):
                    box((0, 0.296, 1.137), (2.157, 2.211, 0.612), c, 0.211, k=3)
                    box((0, 0.893, 1.461), (2.117, 1.093, 0.773), c, 0.206, k=3)
                    plant_seat((0.489, -0.223, 1.37), 1.013, 1.222, 1.647, c)
                    excavator_arm((-0.511, -0.692, 1.445), 1, c)
                    stack((-0.68, 0.654, 1.733), 0.578)
                    for t in sides:
                        for u in row(5, 0.112):
                            box(
                                (t * 1.049, 0.842 + u, 1.515),
                                (0.058, 0.052, 0.334),
                                pine,
                            )
                for t in sides:
                    beam(
                        (t * 0.463, -0.871, 0.597),
                        (t * 0.493, -1.917, 0.338),
                        0.123,
                        gun,
                    )
                shield_blade((0, -1.916, 0.118), 2.423, 0.541, c)
            else:
                box((0, -0.019, 0.998), (1.761, 2.889, 0.521), mustard)
                box((0, -0.801, 1.348), (1.232, 1.404, 0.768), c, 0.13, k=2)
                grille(0.941, -1.495, 1.371, 0.571, False, 6)
                plant_seat((0, 0.571, 1.193), 1.494, 1.344, 1.695, iron)
                stack((-0.457, -0.593, 1.694), 1.122)
                with part("Blade", (0, -0.081, 0.514)):
                    for t in sides:
                        beam(
                            (t * 1.205, -0.081, 0.514),
                            (t * 1.121, -2.104, 0.372),
                            0.192,
                            mustard,
                        )
                        ram(
                            (t * 0.666, -1.205, 1.147),
                            (t * 0.751, -2.037, 0.399),
                            0.099,
                        )
                        cyl((t * 1.109, -0.081, 0.514), 0.162, 0.353, iron, X)
                    shield_blade((0, -2.153, 0.087), 2.935, 1.159, mustard)
            if detail("Counterweight badges and caged tail lights"):
                for t in sides:
                    box((t * 0.614, 1.447, 1.137), (0.251, 0.079, 0.136), red)
                    box((t * 0.634, 1.419, 1.264), (0.329, 0.139, 0.052), iron)
    elif i == 4:
        for j, t in enumerate(sides):
            p = (0, t * 1.372, 0.697)
            with part("Roller_" + str(j), p):
                cyl(p, 0.697, 1.929, gun, X, 0.043, 28)
                for u in sides:
                    cyl((u * 0.936, p[1], p[2]), 0.581, 0.119, iron, X)
                    cyl((u * 1.007, p[1], p[2]), 0.4, 0.075, mustard, X)
            for s in sides:
                box((1.063 * s, t * 1.241, 0.71), (0.156, 1.834, 0.301), orange)
                box((1.027 * s, t * 0.562, 0.982), (0.286, 0.526, 0.747), iron)
                cyl((1.156 * s, p[1], 0.697), 0.196, 0.102, gun, X)
            box((0, t * 2.103, 0.692), (2.146, 0.12, 0.212), gun)
        box((0, 0.129, 1.345), (2.092, 1.624, 0.478), orange)
        box((0, -1.008, 1.663), (1.925, 1.263, 0.395), orange, 0.143, k=2)
        plant_seat((0, 0.397, 1.524), 1.643, 1.538, 1.831, c, False)
        if detail("Drum wash spray bar and right handrail"):
            tube(
                [
                    (1.041, 0.754, 1.397),
                    (1.041, 0.725, 2.471),
                    (1.041, -0.137, 2.472),
                    (1.041, -0.309, 1.548),
                ],
                0.035,
                iron,
            )
            for t in sides:
                cyl((0, 1.897 * t, 1.289), 0.063, 1.944, steel, X)
                for u in sides:
                    beam(
                        (u * 0.894, t * 2.095, 0.707),
                        (u * 0.894, t * 1.89, 1.298),
                        0.063,
                        iron,
                    )
    elif i == 5:
        for t, k in zip(sides, ["Front", "Rear"]):
            farm_axle(k, 1.987, t * 1.348, 0.669, 0.483, mustard)
        box((0, 0, 0.975), (1.528, 4.081, 0.574), iron)
        box((0, 1.404, 1.638), (2.03, 1.547, 0.922), mustard, 0.172, k=2)
        box((0, -0.924, 1.347), (1.462, 1.574, 0.481), gold)
        plant_seat((0, -0.116, 1.266), 1.429, 1.389, 1.889, gold)
        shovels(-0.717, 2.133, 1.627, gold)
        stack((-0.571, 1.006, 2.017), 1.039)
        box((0, 2.169, 1.683), (1.122, 0.09, 0.51), iron)
        for v in row(4, 0.112):
            box((0, 2.226, 1.69 + v), (0.979, 0.031, 0.051), gun)
        for t in sides:
            tail_light((t * 0.774, 2.179, 1.554))
        for t in sides:
            box((t * 0.9, 0.03, 0.656), (0.399, 0.851, 0.136), gun)
            for u in row(4, 0.164):
                box(
                    (t * 1.012, 1.437 + u, 1.684),
                    (0.063, 0.084, 0.463),
                    iron,
                    0.022,
                    (-0.154, 0, 0),
                )
    elif i == 7:
        travel_axles(1.463, [-0.929, 0.912], 0.309, 0.229, paint=cream, lipped=True)
        box((0, -0.033, 0.547), (1.216, 2.901, 0.623), gun)
        for t in sides:
            box((0, t * 0.942, 0.851), (1.81, 1.116, 0.418), cream, 0.084, k=2)
            box((0, t * 1.478, 0.467), (1.906, 0.236, 0.341), rubber, 0.078)
            box((t * 0.739, -0.037, 0.488), (0.371, 0.803, 0.177), cream)
            disk((t * 0.732, -1.501, 0.873), 0.116, 0.083, lamp)
        plant_seat((0, 0.008, 0.768), 1.213, 1.173, 1.446, cream, False)
        with part("TowPin", (0, 1.728, 0.364)):
            box((0, 1.588, 0.356), (0.411, 0.522, 0.086), gun)
            cyl((0, 1.744, 0.473), 0.059, 0.342, red)
        if detail("Tow clearance stripes and paired reversing lights"):
            stripes((0, -1.507, 0.835), 1.092, 0.257, cherry, 5)
            for t in sides:
                tail_light((t * 0.689, 1.491, 0.831))
    else:
        for y, k in zip([-2.314, -1.191, 1.253, 2.401], "ABCD"):
            farm_axle(k, 2.017, y, 0.518, 0.365, orange)
        box((0, 0.061, 0.838), (1.491, 5.871, 0.466), iron)
        box((0, -1.911, 1.284), (2.063, 2.311, 0.588), green)
        plant_seat((0, -1.693, 1.567), 1.769, 1.701, 1.883, green)
        hoist((0, -0.367, 1.055), 2.734, orange, False, "Grapple")
        for y in row(3, 1.034):
            box((0, 1.604 + y, 1.176), (2.198, 0.179, 0.166), green)
            for t in sides:
                beam(
                    (t * 0.939, 1.604 + y, 1.177),
                    (t * 1.208, 1.604 + y, 2.454),
                    0.148,
                    orange,
                )
                if detail("Stake knuckles and reflective end caps"):
                    box((1.209 * t, 1.604 + y, 2.471), (0.166, 0.191, 0.183), lemon)
                    bolt((t * 1.092, 1.605 + y, 1.184), 0.059, X, gun)
        lamps(1.633, -3.053, 1.286, 0.101)
        grille(1.021, -3.072, 1.274, 0.401, False, 3)


@group(
    "cycles",
    "parcel_scooter canyon_sidecar mountain_bicycle road_racer bakery_tricycle",
)
def cycles(i, name):
    c = [rose, marine, orange, aqua, red][i]
    r = [0.21, 0.329, 0.358, 0.339, 0.306][i]
    a = [-0.611, -0.737, -0.579, -0.565, -0.802][i]
    b = [0.59, 0.731, 0.551, 0.504, 0.562][i]
    if i == 0:
        for j, y in enumerate((a, b)):
            p = (0, y, r)
            with part(("FrontWheel", "RearWheel")[j], p), at(p):
                wheel(r, 0.109, white, "classic", 4)
            arch(p, r, 0.157, c, 0.172, P - 0.096)
        box((0, -0.052, 0.256), (0.478, 0.929, 0.118), c, 0.055, k=3)
        box((0, -0.136, 0.311), (0.397, 0.617, 0.037), rubber)
        box((0, 0.438, 0.487), (0.546, 0.804, 0.457), c, 0.214, k=3)
        box((0, 0.366, 0.731), (0.45, 0.738, 0.141), umber, 0.065, k=3)
        box((0, -0.398, 0.539), (0.538, 0.124, 0.643), c, 0.06, (-0.247, 0, 0), k=3)
        for t in sides:
            x = t * 0.067
            stick((x, a, r), (x, -0.374, 0.936), 0.035, steel)
            stick((x, 0.251, 0.386), (x, b, r), 0.035, iron)
            shock((t * 0.098, b, r), (t * 0.123, 0.423, 0.507), 0.037, c, 4)
            box((0.254 * t, 0.531, 0.509), (0.022, 0.356, 0.065), ivory)
        box((0, -0.368, 0.851), (0.26, 0.193, 0.259), c, 0.084, k=2)
        scooter_grips((0, -0.375, 0.977), 0.351)
        disk((0, -0.476, 0.92), 0.133, 0.119, chrome)
        disk((0, -0.541, 0.92), 0.109, 0.046, lamp)
        box((0, 0.807, 0.755), (0.542, 0.48, 0.107), gun)
        with part("ParcelBox", (0, 0.803, 0.819)):
            box((0, 0.814, 0.994), (0.513, 0.426, 0.424), rose, 0.069, k=2)
            box((0, 0.814, 1.16), (0.542, 0.451, 0.128), cream, 0.048)
            for t in sides:
                x = t * 0.256
                box((x, 0.814, 0.969), (0.024, 0.251, 0.153), ivory)
                for s in sides:
                    stick(
                        (x * 1.044, 0.814, 0.949),
                        (x * 1.044, 0.814 + s * 0.121, 1.042),
                        0.008,
                        clay,
                        n=6,
                    )
        if detail(
            "Passenger pegs, rubber foot strips, red tail lens and chrome muffler"
        ):
            for y in row(4, 0.101):
                box((0, -0.121 + y, 0.334), (0.372, 0.021, 0.012), iron)
            disk((0, 0.831, 0.633), 0.056, 0.052, red)
            disk((0.193, 0.583, 0.241), 0.069, 0.627, chrome)
            disk((0.193, 0.896, 0.241), 0.043, 0.028, iron)
    elif i == 1:
        spoked((0, a, r), r, 0.061, chrome, 14, "FrontWheel")
        spoked((0, b, r), r, 0.064, chrome, 14, "BackWheel")
        spoked((1.024, 0.326, r), r, 0.061, chrome, 14, "SideWheel")
        for x, y in [(0, a), (0, b), (1.024, 0.326)]:
            arch((x, y, r), r, 0.153, marine, 0.323, P + 0.118)
        for t in sides:
            x = t * 0.085
            tube(
                [
                    (x, -0.464, 0.914),
                    (x, -0.292, 0.312),
                    (x, 0.214, 0.316),
                    (x, 0.36, 0.774),
                    (x, -0.464, 0.914),
                ],
                0.034,
                iron,
            )
            stick((x, a, r), (x, -0.425, 1.046), 0.032, steel)
            stick((x, b, r), (x, 0.099, 0.371), 0.039, gun)
            shock((x, b, r), (x, 0.547, 0.71), 0.038, steel, 5)
            disk((t * 0.195, 0.417, 0.246), 0.06, 0.981, chrome)
            for j in range(4):
                cyl((0.103 * t, -0.11, 0.449 + 0.046 * j), 0.111, 0.034, gun)
            tube(
                [
                    (t * 0.111, -0.152, 0.593),
                    (t * 0.135, -0.316, 0.562),
                    (t * 0.193, -0.298, 0.251),
                    (t * 0.193, 0.153, 0.248),
                ],
                0.024,
                chrome,
            )
        ell((0, -0.207, 0.845), (0.206, 0.323, 0.173), marine, q=0.81)
        cyl((0, -0.183, 1.019), 0.053, 0.031, steel)
        disk((0, -0.558, 0.917), 0.138, 0.203, gun)
        disk((0, -0.66, 0.918), 0.113, 0.047, lamp)
        scooter_grips((0, -0.419, 1.08), 0.451)
        box((0, 0.389, 0.786), (0.422, 0.773, 0.153), bark, 0.072, k=3)
        for v in row(2, 0.353):
            box((0, 0.386 + v, 0.853), (0.374, 0.312, 0.091), wood, 0.042, k=2)
        for u in row(2, 0.641):
            cyl((0.536, 0.115 + u, 0.321), 0.042, 1.024, gun, X)
        with at((0.642, 0.036, 0.314)):
            coachwork(
                [
                    (-0.731, 0.105, 0.018, 0.24),
                    (-0.597, 0.417, -0.05, 0.319),
                    (-0.271, 0.564, -0.049, 0.346),
                    (0.544, 0.57, -0.021, 0.38),
                    (0.68, 0.477, 0.016, 0.375),
                ],
                marine,
                0.096,
            )
            box((0, 0.16, 0.361), (0.416, 0.621, 0.065), umber, 0.03)
            box(
                (0, 0.401, 0.48),
                (0.429, 0.162, 0.316),
                wood,
                0.068,
                (-0.146, 0, 0),
                k=2,
            )
            box((0, -0.187, 0.481), (0.487, 0.047, 0.309), glass, 0.021, (-0.221, 0, 0))
            disk((0, -0.719, 0.215), 0.107, 0.123, chrome)
            disk((0, -0.782, 0.215), 0.086, 0.064, lamp)
            if detail("Leather tub edge, wind deflector trim and side step"):
                for t in sides:
                    stick(
                        (0.237 * t, -0.215, 0.321),
                        (0.237 * t, -0.151, 0.624),
                        0.024,
                        chrome,
                    )
                cyl((0, -0.151, 0.625), 0.024, 0.501, chrome, X)
                box((0.263, -0.216, -0.05), (0.219, 0.393, 0.054), iron)
                for t in sides:
                    box((0.278 * t, 0.167, 0.236), (0.018, 0.821, 0.059), ivory)
    else:
        multi = i == 4
        spoked((0, b, r), r, 0.023 if i == 3 else 0.034, gun, 16, "RearWheel", i == 2)
        u = 0.413 if multi else 0.0
        for j, x in enumerate((-u, u) if multi else [0.0]):
            spoked(
                (x, a, r),
                r,
                0.03 if i != 3 else 0.019,
                gun,
                16,
                "FrontWheel" + str(j),
                i == 2,
            )
        p = (0, 0.114, 0.301)
        q = (0, 0.202, 0.867)
        v = (0, -0.392, 0.713)
        saddle = (0, 0.236, 0.999)
        for s in sides:
            x = 0.054 * s
            stick((x, b, r), p, 0.021, c)
            stick((x, b, r), q, 0.017, c)
            if not multi:
                stick((x, a, r), (x, -0.461, 0.611), 0.029 if i == 2 else 0.019, gun)
                stick((x, -0.488, 0.54), v, 0.023, steel)
            x = 0.072 * s
            beam(
                (x, 0.114, 0.301), (x, 0.114 + 0.089 * s, 0.301 + 0.151 * s), 0.023, gun
            )
            box(
                (x * 1.816, 0.114 + 0.089 * s, 0.301 + 0.151 * s),
                (0.123, 0.073, 0.03),
                rubber,
            )
        stick(q, p, 0.032, c)
        stick(p, v, 0.038, c)
        stick((0, 0.184, 0.725 if i == 2 else 0.841), (0, -0.376, 0.81), 0.024, c)
        stick((0, -0.422, 0.673), (0, -0.343, 0.901), 0.032, c)
        stick(q, saddle, 0.022, chrome)
        ell(saddle, (0.119, 0.151, 0.037), nut if multi else rubber, q=0.82)
        stick((0, -0.347, 0.89), (0, -0.431, 0.975), 0.022, gun)
        ring((0.061, 0.114, 0.301), 0.107, 0.013, iron, X)
        disk((0.061, b, r), 0.059, 0.02, steel, X)
        for t in sides:
            stick(
                (0.061, b, r + t * 0.058),
                (0.061, 0.114, 0.301 + t * 0.103),
                0.008,
                iron,
                n=6,
            )
        if multi:
            cyl((0, a, r), 0.04, 0.861, iron, X)
            box((0, a, 0.424), (0.706, 0.826, 0.137), c)
            beam((0, -0.347, 0.57), (0, -0.77, 0.356), 0.068, iron)
            case((0, a, 0.721), (0.694, 0.752, 0.493), oak, False, False)
            for j, x in enumerate(row(3, 0.174)):
                ell(
                    (x, a + 0.035, 0.971),
                    (0.084, 0.21, 0.242),
                    [honey, sand, oak][j],
                    (0.353, -0.242, 0.133),
                )
            for t in sides:
                arch((u * t, a, r), r, 0.111, c)
        if i == 3:
            for t in sides:
                x = t * 0.242
                tube(
                    [
                        (0, -0.436, 0.968),
                        (x, -0.449, 0.968),
                        (x, -0.562, 0.932),
                        (x, -0.598, 0.834),
                        (x, -0.539, 0.777),
                        (x, -0.409, 0.771),
                    ],
                    0.021,
                    rubber,
                )
            bottle((0, 0.097, 0.524), 0.049, 0.151, red, white, False)
            ring((0, 0.097, 0.588), 0.052, 0.008, steel)
            beam((0, 0.074, 0.522), (0, 0.152, 0.522), 0.018, steel)
        else:
            scooter_grips((0, -0.433, 1.014), 0.384, False)
        if detail("Cable loops, safety reflectors and saddle rails"):
            tube(
                [
                    (0.124, -0.449, 0.964),
                    (0.19, -0.51, 0.791),
                    (0.121, -0.379, 0.703),
                    (0.019, -0.208, 0.592),
                ],
                0.007,
                iron,
                n=6,
            )
            disk((0, -0.451, 0.847), 0.041, 0.098, white)
            stick((0, -0.421, 0.866), (0, -0.356, 0.862), 0.016, gun)
            disk((0, 0.253, 0.916), 0.037, 0.048, red)
            for t in sides:
                stick((t * 0.045, 0.314, 0.967), (0, 0.206, 0.902), 0.009, steel, n=6)


@group(
    "harbor",
    "mackerel_launch mahogany_runabout swan_pedal_boat harbor_tug regatta_sloop",
)
def boats(i, name):
    w, l, h, c, trim = [
        (2.466, 6.551, 1.493, teal, ivory),
        (1.926, 5.421, 0.964, wood, cream),
        (1.738, 2.864, 0.644, white, sky),
        (3.671, 8.524, 2.101, marine, red),
        (2.227, 6.416, 1.132, cream, navy),
    ][i]
    boat_shell(w, l, h, c, trim, i in (1, 4))
    z = 0.581 * h
    if i in (0, 3):
        tall = i == 3
        k = 1.331 if tall else 1
        with at((0, 0, z), scale=k):
            if tall:
                box((0, 0.136, 0.494), (1.953, 3.736, 1.067), cream, 0.179, k=2)
                for t in sides:
                    for y in row(4, 0.732):
                        disk((t * 0.983, y + 0.242, 0.597), 0.199, 0.079, brass, X)
                        disk((t * 1.025, y + 0.242, 0.597), 0.151, 0.047, pane, X)
                doghouse((0, -0.571, 1.005), 1.752, 1.631, 1.21, gold, marine)
                cyl((0, 1.105, 1.802), 0.399, 1.774, iron, r2=0.33)
                cyl((0, 1.105, 2.302), 0.382, 0.304, red)
                cyl((0, 1.105, 2.672), 0.429, 0.143, gun)
                cyl((0, 1.105, 2.744), 0.308, 0.034, ink)
                winch((0, 2.246, 0.375), 1.323, 0.218)
                for t in sides:
                    for v in row(4, 1.084):
                        with at((1.312 * t, v, -0.297), (0, 0, P * 0.5)):
                            ring(O, 0.303, 0.112, rubber, F)
                            stick((0, 0.022, 0.229), (0, 0.077 * t, 0.487), 0.027, wood)
                    with at((t * 0.995, 0.94, 0.619), (0, 0, t * P / 2)):
                        lifering(O, 0.324)
            else:
                doghouse((0, -0.641, 0), 1.531, 1.84, 1.673, white, teal)
                for t in sides:
                    with at((t * 0.802, -0.677, 0.443), (0, 0, t * P / 2)):
                        lifering(O, 0.314)
                    for u in row(3, 0.637):
                        stick(
                            (t * 0.993, 0.978 + u, 0.021),
                            (t * 0.993, 0.978 + u, 0.681),
                            0.028,
                            chrome,
                        )
                    disk((t * 0.993, 0.978, 0.671), 0.026, 1.544, steel)
                    stick(
                        (t * 0.87, 1.541, 0.196), (t * 0.682, 1.383, 1.836), 0.058, wood
                    )
                cyl((0, 1.381, 1.859), 0.057, 1.865, steel, X)
                with part("NetDrum", (0, 1.496, 0.419)):
                    cyl((0, 1.496, 0.419), 0.332, 1.396, pine, X)
                    for u in row(7, 0.187):
                        ring((u, 1.496, 0.419), 0.334, 0.027, leaf, X, 16, 6)
                    for t in sides:
                        cyl((t * 0.694, 1.496, 0.419), 0.408, 0.091, iron, X)
                case((0.317, 2.349, 0.285), (0.72, 0.767, 0.482), oak)
                rope_heap((-0.51, 2.374, 0.147), 0.316, 5)
            high = 2.21 if tall else 1.655
            cyl((0, -0.57, high + 0.681), 0.046, 1.515, gun)
            cyl((0, -0.57, high + 0.863), 0.037, 1.252, cream, X)
            waving_pennant((0, -0.57, high + 1.419), 0.616, orange)
            cyl((0, -0.57, high + 1.466), 0.071, 0.082, lamp)
            rope_heap((0, -2.174, 0.115), 0.302)
    elif i == 1:
        box((0, 0.48, z + 0.012), (1.521, 2.047, 0.159), bark, 0.074, k=2)
        for t in sides:
            x = t * 0.393
            box((x, 0.668, z + 0.139), (0.681, 0.842, 0.213), ivory, 0.083, k=3)
            box(
                (x, 1.053, z + 0.343),
                (0.677, 0.243, 0.597),
                ivory,
                0.098,
                (-0.19, 0, 0),
                k=2,
            )
            for u in row(3, 0.14):
                box(
                    (x + u, 0.941, z + 0.361),
                    (0.022, 0.046, 0.463),
                    sand,
                    0.009,
                    (-0.19, 0, 0),
                )
            box((t * 0.812, 0.408, z + 0.129), (0.107, 2.248, 0.204), oak, 0.053, k=2)
        box((0, -0.429, z + 0.214), (1.592, 0.287, 0.345), nut, 0.097, k=3)
        ring((-0.362, -0.196, z + 0.419), 0.202, 0.024, cream, (0, 1, 0.69))
        disk((-0.362, -0.291, z + 0.376), 0.039, 0.223, gun)
        box((0, -0.419, z + 0.532), (1.547, 0.043, 0.496), glass, 0.018, (-0.395, 0, 0))
        for u in row(3, 0.779):
            stick((u, -0.553, z + 0.251), (u, -0.307, z + 0.783), 0.032, chrome)
        cyl((0, -0.311, z + 0.773), 0.031, 1.588, chrome, X)
        with part("Outboard", (0, 2.373, 0.523)):
            box((0, 2.562, 0.612), (0.652, 0.663, 0.617), marine, 0.146, k=3)
            box((0, 2.562, 0.701), (0.669, 0.697, 0.116), red)
            box((0, 2.613, 0.027), (0.217, 0.329, 0.643), iron)
            with part("Prop", (0, 2.781, -0.159)):
                propeller((0, 2.774, -0.159), 0.243, 3)
        for u in row(5, 0.199):
            box((u, 1.924, z + 0.058), (0.107, 0.507, 0.056), brass)
    elif i == 2:
        for t in sides:
            box((t * 0.328, 0.218, z + 0.11), (0.571, 0.677, 0.209), sky, 0.104, k=2)
            box(
                (t * 0.312, 0.482, z + 0.337),
                (0.604, 0.274, 0.552),
                aqua,
                0.127,
                (-0.097, 0, 0),
                k=2,
            )
            for k in range(3):
                ell(
                    (t * (0.677 + 0.068 * k), 0.124 + 0.221 * k, z + 0.254 + 0.051 * k),
                    (0.134, 0.734 - k * 0.077, 0.299 - 0.048 * k),
                    ivory if k == 1 else white,
                    (0.268 + 0.063 * k, 0, 0),
                    q=0.83,
                )
        taper_curve(
            [
                (0, -0.73, 0.408),
                (0, -1.152, 0.742),
                (0, -1.141, 1.181),
                (0, -0.983, 1.516),
                (0, -1.112, 1.819),
            ],
            [0.426, 0.282, 0.157, 0.154, 0.211],
            white,
        )
        ell((0, -1.199, 1.833), (0.263, 0.346, 0.273), white)
        for s in sides:
            ell((s * 0.191, -1.415, 1.871), (0.045, 0.068, 0.073), choc)
            ell((s * 0.21, -1.437, 1.891), 0.02, white)
        ell((0, -1.587, 1.763), (0.167, 0.227, 0.086), orange, (-0.117, 0, 0), q=0.759)
        with part("PedalWheel", (0, 1.209, 0.078)):
            cyl((0, 1.181, 0.078), 0.127, 1.287, gun, X)
            for j in range(6):
                with at((0, 1.207, 0.078), (T * j / 6, 0, 0)):
                    box((0, 0, 0.194), (1.098, 0.069, 0.179), aqua)
    else:
        cyl((0, -0.498, 3.847), 0.054, 6.487, gun)
        cyl((0, 0.823, 1.796), 0.064, 2.697, wood, Y)
        for t in sides:
            stick((t * 0.871, -0.069, 0.67), (0, -0.497, 6.363), 0.015, steel)
            if t > 0:
                stick((0, -3.082, 0.796), (0, -0.492, 6.274), 0.016, steel)
            for j in range(5):
                u = j * 0.628 - 1.299
                stick((t * 1.009, u, 0.682), (t * 1.009, u, 1.118), 0.017, steel)
            disk((t * 1.01, -0.049, 1.118), 0.019, 2.566, chrome)
        with at(rot=(0, 0, P / 2)):
            poly(
                [(-0.417, 1.876), (2.185, 1.912), (-0.248, 6.834), (-0.423, 6.938)],
                0,
                0.034,
                ivory,
                F,
            )
            poly([(-0.655, 1.572), (-2.87, 1.278), (-0.645, 6.072)], 0, 0.046, red, F)
            for j in range(3):
                z0 = 2.166 + j * 0.273
                y0 = 2.012 - 0.137 * j
                poly(
                    [
                        (-0.421, z0),
                        (y0, z0),
                        (y0 - 0.091, z0 + 0.169),
                        (-0.421, z0 + 0.169),
                    ],
                    0,
                    0.047,
                    marine if j == 0 else sky,
                    F,
                )
        waving_pennant((0, -0.496, 7.087), 0.869, orange)
        box((0, 0.351, 0.869), (1.436, 1.981, 0.502), ivory, 0.139, k=3)
        for t in sides:
            for v in row(3, 0.441):
                disk((t * 0.712, v + 0.369, 0.914), 0.127, 0.064, pane, X)
        box((0, 1.897, 0.742), (1.173, 0.821, 0.12), bark)
        ring((0, 1.539, 1.156), 0.291, 0.029, wood, F)
        cyl((0, 1.539, 0.933), 0.048, 0.424, chrome)
        for x, y in circle(5):
            stick((0, 1.539, 1.156), (0.313 * x, 1.539, 1.156 + 0.313 * y), 0.019, wood)


@group(
    "skyline",
    "lookout_helicopter postal_biplane sunrise_balloon glacier_gondola riverton_streetcar",
)
def skyline(i, name):
    if i == 0:
        for t in sides:
            tube(
                [
                    (t * 0.959, -2.162, 0.312),
                    (t * 0.959, -1.919, 0.127),
                    (t * 0.959, -1.641, 0.086),
                    (t * 0.959, 1.207, 0.086),
                    (t * 0.959, 1.403, 0.146),
                ],
                0.084,
                iron,
            )
            for u in row(2, 1.581):
                stick((t * 0.94, u, 0.094), (t * 0.597, u, 0.991), 0.073, steel)
        plush((0, -0.062, 1.713), (1.142, 2.039, 1.214), orange, q=0.817, n=24)
        plush((0, -1.016, 1.804), (1.069, 1.356, 0.887), pane, q=0.824, n=24)
        tube(
            [
                (0, -1.553, 2.651),
                (0, -2.041, 2.421),
                (0, -2.338, 2.143),
                (0, -2.372, 1.703),
                (0, -2.292, 1.413),
                (0, -1.951, 1.078),
            ],
            0.061,
            mustard,
        )
        box((0, 0.387, 2.751), (1.42, 2.062, 0.883), red, 0.427, k=3)
        for t in sides:
            box((t * 1.086, -0.018, 1.944), (0.154, 0.881, 0.97), pane, 0.072, k=2)
            box((t * 1.071, -0.391, 1.85), (0.211, 0.126, 1.21), orange, 0.057)
            box((t * 1.111, 0.267, 1.342), (0.087, 0.225, 0.057), chrome)
            disk((t * 0.436, 1.271, 2.663), 0.202, 0.699, gun)
            disk((t * 0.436, 1.631, 2.663), 0.161, 0.017, ink)
        stick((0, 1.082, 2.021), (0, 6.252, 2.542), 0.515, orange, 0.131, n=16)
        with at((0, 6.101, 2.516), (0, 0, P / 2)):
            poly(
                [
                    (-0.326, -0.741),
                    (0.099, -0.561),
                    (0.531, 1.471),
                    (0.174, 1.432),
                    (-0.451, 0.136),
                ],
                0,
                0.144,
                red,
                F,
            )
        box((0, 4.911, 2.403), (2.176, 0.487, 0.113), red, 0.055, k=2)
        cyl((0, 0, 3.331), 0.13, 0.788, gun)
        with part("Rotor", (0, 0, 3.625)):
            cyl((0, 0, 3.667), 0.316, 0.228, iron)
            for j in range(3):
                with at((0, 0, 3.656), (0, 0, T * j / 3 + 0.173)):
                    box(
                        (0, 2.397, 0), (0.288, 4.486, 0.066), iron, 0.023, (0, 0.118, 0)
                    )
                    box(
                        (0, 4.373, 0), (0.291, 0.341, 0.079), gold, 0.016, (0, 0.118, 0)
                    )
        cyl((0.083, 6.193, 2.721), 0.141, 0.579, gun, X)
        with part("TailRotor", (0.291, 6.193, 2.721)), at(
            (0.291, 6.193, 2.721), (0, 0, P / 2)
        ):
            propeller(O, 0.842, 3, cream)
        if detail("Searchlight swivel, inspection vent and skid steps"):
            with part("Searchlight", (0, -1.451, 0.971)):
                disk((0, -1.421, 0.764), 0.278, 0.519, gun)
                disk((0, -1.684, 0.765), 0.209, 0.057, lamp)
            for t in sides:
                box((t * 0.966, -0.091, 0.568), (0.329, 1.121, 0.088), gun)
                for v in row(4, 0.219):
                    box((t * 0.706, 0.377 + v, 2.772), (0.066, 0.114, 0.294), wine)
    elif i == 1:
        lathe(
            (0, 0, 1.631),
            [
                (0.607, -2.314),
                (0.741, -1.653),
                (0.733, -0.884),
                (0.572, 0.201),
                (0.334, 1.857),
                (0.114, 3.197),
            ],
            red,
            24,
            Y,
        )
        for j in range(2):
            z = 1.154 + j * 1.673
            y = -0.673 - 0.234 * j
            box((0, y, z), (7.794 + 0.61 * j, 1.551, 0.196), mustard, 0.09, k=3)
            for t in sides:
                ell(
                    (t * (3.769 + 0.304 * j), y, z),
                    (0.411, 0.769, 0.098),
                    mustard,
                    q=0.768,
                )
                box((t * 3.412, y, z), (0.285, 1.55, 0.21), cream)
                if j == 1:
                    disk((t * 2.611, y, z + 0.094), 0.483, 0.043, red, Z)
                    disk((t * 2.611, y, z + 0.126), 0.374, 0.035, white, Z)
                    box((t * 2.611, y, z + 0.149), (0.513, 0.328, 0.026), marine)
                    for a in sides:
                        stick(
                            (t * 2.611 + a * 0.242, y - 0.149, z + 0.169),
                            (t * 2.611, y + 0.063, z + 0.169),
                            0.021,
                            white,
                        )
        for t in sides:
            for x in (0.846, 2.867):
                for y in (-0.163, -1.204):
                    stick((t * x, y, 1.153), (t * x, y - 0.234, 2.819), 0.054, wood)
            stick((0.221 * t, -1.259, 1.083), (1.026 * t, -1.223, 0.343), 0.086, iron)
            stick((0.233 * t, -0.221, 1.132), (1.026 * t, -1.223, 0.343), 0.068, gun)
            p = (1.046 * t, -1.223, 0.356)
            with part("Wheel_" + ("R" if t > 0 else "L"), p), at(p, scale=(t, 1, 1)):
                wheel(0.356, 0.173, red, "classic", 6, chrome, 0)
        ell((0, 2.548, 1.656), (1.557, 0.562, 0.093), mustard)
        ell((0, 2.581, 2.035), (0.086, 0.663, 0.786), red, (-0.17, 0, 0))
        disk((0, -2.271, 1.631), 0.709, 0.499, iron)
        disk((0, -2.531, 1.631), 0.552, 0.121, steel)
        with part("Propeller", (0, -2.683, 1.631)):
            for t in sides:
                ell(
                    (t * 0.322, -2.661, 1.631 + t * 0.673),
                    (0.168, 0.083, 0.783),
                    oak,
                    (0, 0.438, 0.394),
                )
            ell((0, -2.776, 1.631), (0.294, 0.318, 0.292), white)
        ell((0, 0.369, 2.138), (0.391, 0.444, 0.103), choc)
        ell((0, 0.546, 2.207), (0.277, 0.286, 0.268), bark)
        ell((0, 0.092, 2.28), (0.371, 0.224, 0.367), glass)
        if detail("Cowl bands, rigging wires and tail skid"):
            for t in sides:
                stick((t * 0.845, -1.221, 1.181), (t * 2.869, -0.41, 2.821), 0.016, gun)
            disk((0, -2.064, 1.63), 0.739, 0.119, chrome)
            stick((0, 2.533, 1.586), (0, 2.962, 0.992), 0.071, gun)
            cyl((0, 2.946, 0.971), 0.148, 0.109, rubber, X)
    elif i == 2:
        basket(O, 1.103, 1.224, oak, False)
        for x, y in circle(6):
            stick(
                (x * 1.027, y * 1.027, 1.143), (x * 0.732, y * 0.732, 3.29), 0.039, gun
            )
            stick(
                (x * 1.07, y * 1.07, 1.124), (x * 1.074, y * 1.074, 0.827), 0.024, wood
            )
            ell((x * 1.061, y * 1.061, 0.612), (0.173, 0.162, 0.287), sand)
        ring((0, 0, 2.661), 0.81, 0.067, gun)
        cyl((0, 0, 2.536), 0.303, 0.586, gun)
        cyl((0, 0, 2.798), 0.34, 0.167, copper)
        for x in sides:
            stick((x * 0.766, 0, 2.653), (0, 0, 2.628), 0.048, iron)
        profile = [
            (0.722, 3.115),
            (0.924, 3.692),
            (1.511, 4.563),
            (2.442, 5.627),
            (3.199, 6.812),
            (3.497, 7.851),
            (3.444, 8.527),
            (3.225, 9.224),
            (2.687, 9.984),
            (2.012, 10.489),
            (1.188, 10.872),
            (0.507, 10.994),
        ]
        for j in range(16):
            vs = []
            for r, z in profile:
                for k in range(5):
                    a = (j + k / 4) * T / 16
                    rad = r * (1 + 0.033 * sin(k * P * 0.25))
                    vs.append((cos(a) * rad, sin(a) * rad, z))
            for u in range(len(profile) - 1):
                band = (
                    [red, orange, ivory, gold][j % 4]
                    if u not in (0, 4, 5, 10)
                    else [cherry, red, cream, orange][(j + (u in (4, 5))) % 4]
                )
                mesh(
                    vs[5 * u : 5 * u + 10],
                    [(k, k + 1, k + 6, k + 5) for k in range(4)],
                    band,
                )
        cyl((0, 0, 10.977), 0.586, 0.109, red)
        ring((0, 0, 3.155), 0.761, 0.079, cherry)
        if detail("Envelope binding seams, burner support and valve cap"):
            for x, y in circle(16):
                tube([(x * r, y * r, z) for r, z in profile], 0.017, cream, 5)
            cyl((0, 0, 11.065), 0.364, 0.096, cream)
            ell((0, 0, 2.954), (0.127, 0.127, 0.229), orange)
    elif i == 3:
        coachwork(
            [
                (-1.311, 1.598, 0.31, 1.997),
                (-1.119, 2.019, 0.131, 2.145),
                (-0.814, 2.211, 0.057, 2.173),
                (0.814, 2.211, 0.057, 2.173),
                (1.119, 2.019, 0.131, 2.145),
                (1.311, 1.598, 0.31, 1.997),
            ],
            red,
            0.197,
        )
        for t in sides:
            box((0, 1.278 * t, 1.377), (1.633, 0.156, 1.104), pane, 0.073, k=2)
            box((0, 1.348 * t, 1.37), (0.062, 0.057, 1.114), red)
            for s in sides:
                box(
                    (1.094 * t, s * 0.461, 1.373),
                    (0.099, 0.784, 1.034),
                    pane,
                    0.048,
                    k=2,
                )
                box((1.119 * t, s * 0.428, 0.832), (0.064, 0.841, 0.057), chrome)
                stick((t * 0.778, s * 0.673, 2.118), (t * 0.151, 0, 2.681), 0.077, gun)
            box((t * 1.093, 0, 0.569), (0.092, 1.734, 0.146), ivory)
        box((0, 0, 2.128), (2.139, 2.28, 0.266), ivory, 0.124, k=2)
        box((0, 0, 0.119), (1.977, 1.839, 0.241), gun)
        with part("Hanger", (0, 0, 2.687)):
            tube(
                [
                    (0, 0, 2.638),
                    (0.531, 0, 3.17),
                    (0.536, 0, 4.298),
                    (0.25, 0, 4.606),
                    (0, 0, 4.613),
                ],
                0.111,
                gun,
            )
            cyl((0, 0, 2.643), 0.168, 0.536, iron, X)
            box((0, 0, 4.583), (0.334, 1.281, 0.289), iron)
            for t in sides:
                cyl((0, t * 0.462, 4.71), 0.211, 0.468, steel, X)
                cyl((0, t * 0.462, 4.71), 0.166, 0.487, gun, X)
            socket("Wire", (0, 0, 4.918))
        if detail("Door split, edge grabs and alpine snowflake medallion"):
            for t in sides:
                box((1.114 * t, 0, 1.193), (0.047, 0.039, 1.819), wine)
                for j in range(3):
                    a = j * P / 3
                    stick(
                        (sin(a) * 0.199, t * 1.322, 0.577 + cos(a) * 0.199),
                        (-sin(a) * 0.199, t * 1.322, 0.577 - cos(a) * 0.199),
                        0.027,
                        ivory,
                    )
    else:
        w = 2.493
        coachwork(
            [
                (-4.336, 1.929, 0.536, 2.933),
                (-4.082, 2.369, 0.513, 2.979),
                (-3.338, w, 0.511, 2.992),
                (3.338, w, 0.511, 2.992),
                (4.082, 2.369, 0.513, 2.979),
                (4.336, 1.929, 0.536, 2.933),
            ],
            green,
            0.219,
        )
        box((0, 0, 3.016), (2.569, 8.543, 0.298), cream, 0.139, k=3)
        box((0, 0, 3.24), (1.696, 6.813, 0.322), teal, 0.127, k=3)
        for t in sides:
            box((0, t * 4.323, 2.179), (1.882, 0.161, 1.103), marine)
            for x in row(2, 0.642):
                box((x, t * 4.398, 2.174), (0.073, 0.069, 1.159), cream)
            box((0, t * 4.369, 1.474), (1.997, 0.171, 0.218), cream)
            disk((0, t * 4.409, 1.111), 0.231, 0.239, chrome)
            disk((0, t * 4.514, 1.111), 0.177, 0.143, lamp)
            box((0, t * 4.312, 0.491), (2.015, 0.491, 0.222), iron)
            glass_band((t * w * 0.499, 0, 2.158), 7, 0.833, 1.102, marine, honey)
            for y in row(2, 6.789):
                box((t * 1.221, y, 1.622), (0.171, 0.857, 2.244), wood)
                for u in row(2, 0.345):
                    box((t * 1.306, y + u, 2.016), (0.054, 0.253, 1.234), pane)
                box((t * 1.266, y, 0.571), (0.311, 0.924, 0.127), steel)
            for z in (1.462, 0.761):
                box(
                    (1.229 * t, 0, z),
                    (0.112, 5.924, 0.157),
                    cream if z > 1 else mustard,
                )
            with part("Bogie" + ("A" if t < 0 else "B"), (0, t * 2.535, 0.321)):
                box((0, t * 2.535, 0.442), (1.546, 2.003, 0.361), iron)
                for v in row(2, 1.123):
                    cyl((0, t * 2.535 + v, 0.314), 0.314, 1.71, gun, X)
        with part("TrolleyPole", (0, 0.042, 3.473)):
            cyl((0, 0.042, 3.436), 0.314, 0.223, gun)
            stick((0, 0.042, 3.498), (0, 3.499, 5.293), 0.054, iron)
            cyl((0, 3.519, 5.271), 0.121, 0.464, gun, X)
            socket("Wire", (0, 3.51, 5.38))
        if detail(
            "Destination box, trolley pole return line and polished roof timbers"
        ):
            for t in sides:
                box((0, 4.391 * t, 2.857), (1.342, 0.105, 0.307), wood)
                box((0, 4.449 * t, 2.861), (1.231, 0.044, 0.222), cream)
                for y in row(6, 0.857):
                    box((0.839 * t, y, 3.266), (0.067, 0.573, 0.112), honey)
            stick((0, 3.471, 5.224), (0, 4.363, 2.955), 0.014, iron)
