"""Earned trophies, souvenirs and functional dressing for the delivery garage. 1325-1389."""

from landscape import *
from kits.cargo import goldfish, icing_rose, keyboard, gourd, harp, cable_reel
from kits.street import letter, mini_truck, ski
from kits.workshop import spanner, driver

GROUPS = []
group = group_into(GROUPS)


def prize_stand(width=2.691, c=nut, roundel=False, plate=True):
    if roundel:
        lathe(
            O,
            [
                (width * 0.492, 0),
                (width * 0.518, 0.114),
                (width * 0.411, 0.256),
                (width * 0.416, 0.486),
                (width * 0.463, 0.531),
                (width * 0.392, 0.641),
            ],
            c,
            24,
        )
        ring((0, 0, 0.158), width * 0.478, 0.052, gilt)
        if detail("Inlaid foot, felt pad and turned gold shoulder"):
            cyl((0, 0, 0.62), width * 0.421, 0.057, brass)
            cyl((0, 0, 0.021), width * 0.501, 0.061, pine)
    else:
        box((0, 0, 0.317), (width, 1.821, 0.568), c, 0.091, k=2)
        box((0, 0, 0.107), (width + 0.223, 1.96, 0.217), tone(c, 0.748), 0.063, k=2)
        box((0, 0, 0.587), (width + 0.118, 1.788, 0.127), brass, 0.043)
        if plate:
            box((0, -0.912, 0.353), (width * 0.666, 0.083, 0.284), gilt)
        if detail("Brass nameplate rivets and inset foot pads"):
            if plate:
                for t in sides:
                    bolt((width * 0.291 * t, -0.967, 0.353), 0.046, F, gun)
            for x in sides:
                for y in sides:
                    cyl(
                        (x * width * 0.386, y * 0.721, -0.007), 0.128, 0.053, pine, n=10
                    )


def little_bear(p, r, c=oak, sleep=True):
    with at(p, scale=r):
        for t in sides:
            ell((0.636 * t, 0, 0.657), (0.358, 0.238, 0.381), c)
            ell((0.639 * t, -0.18, 0.657), (0.239, 0.107, 0.259), sand)
        plush(O, (0.983, 0.721, 0.821), c, q=0.843, n=16)
        ell((0, -0.593, -0.171), (0.464, 0.221, 0.314), sand)
        ell((0, -0.829, -0.073), (0.169, 0.081, 0.109), choc)
        for t in sides:
            if sleep:
                arc((t * 0.433, -0.654, 0.096), 0.149, 0.028, choc, P, T, F, n=8, k=5)
            else:
                peeper((t * 0.416, -0.668, 0.047), 0.095)
            ell((t * 0.553, -0.606, -0.157), (0.151, 0.052, 0.098), coral, n=8)
        smile((0, -0.82, -0.254), 0.083)


@group(
    "awards",
    "golden_tier dozing_champion fin_perfect rally_cup salvage_laurels balancing_act minute_master forklift_chalice postmasters_seal crown_of_frost",
)
def award(i, name):
    note(
        display="shelf",
        theme=[
            "Wedding cake",
            "Sleeping bear",
            "Aquarium",
            "Rally",
            "Recovery",
            "Balanced load",
            "Express",
            "Loading",
            "Post",
            "Snow",
        ][i],
    )
    with at(scale=0.1):
        if i == 0:
            prize_stand(2.769, wine)
            for k in range(3):
                r = 1.09 - 0.247 * k
                z = 0.661 + k * 0.576
                cyl((0, 0, z + 0.279), r, 0.571, gilt, n=24, b=0.079)
                ring((0, 0, z + 0.084), r, 0.063, cream, n=20, k=6)
                for j in range(4):
                    with at(rot=(0, 0, (j + 0.5) * P / 2)):
                        icing_rose((0, -r, z + 0.363), 0.257, (1.411, 0, 0), pink)
            heart((0, 0, 2.686), 0.473, rose)
        elif i == 1:
            prize_stand(3.239, pine, False)
            box((0, 0, 0.821), (2.944, 1.663, 0.386), wine, 0.186, k=3)
            little_bear((0, -0.087, 1.691), 1.212, copper)
            for t in sides:
                ell((t * 0.639, -0.571, 1.079), (0.53, 0.571, 0.313), copper)
                for u in row(3, 0.167):
                    ell(
                        (t * 0.623 + u, -1.042, 1.177), (0.072, 0.102, 0.077), sand, n=8
                    )
        elif i == 2:
            prize_stand(2.751, marine, True)
            for j in range(3):
                a = j * 0.337
                curl(
                    [
                        (0.693 - 0.261 * j, 0.077 * j, 0.624),
                        (0.124, 0.077 * j, 1.593),
                        (-1.45, 0.077 * j, 1.028),
                        (-1.037, 0.077 * j, 2.218 + a),
                    ],
                    0.167 - 0.027 * j,
                    [teal, sky, aqua][j],
                )
            with at((0.163, 0, 2.193), (0, -0.414, 0)):
                goldfish(O, 1.209)
            for x, y, z in [
                (0.834, -0.028, 3.359),
                (1.186, -0.069, 3.698),
                (-1.134, 0.078, 3.115),
            ]:
                ell((x, y, z), 0.132, ice)
                stick(
                    (x, y, z),
                    (0.916 if x > 0 else -0.932, 0.012, 2.532 if x > 0 else 2.461),
                    0.025,
                    glass,
                )
            cyl((0.221, 0, 1.267), 0.103, 1.251, sky)
        elif i == 3:
            prize_stand(2.432, marine, True)
            lathe(
                O,
                [
                    (0.839, 0.632),
                    (0.877, 0.812),
                    (0.332, 1.193),
                    (0.24, 1.869),
                    (0.71, 2.084),
                    (1.048, 2.462),
                    (1.211, 3.574),
                    (1.079, 3.612),
                    (0.942, 2.781),
                    (0.548, 2.246),
                ],
                gilt,
                24,
            )
            for t in sides:
                curl(
                    [
                        (1.019 * t, 0, 3.254),
                        (2.162 * t, 0, 3.912),
                        (1.781 * t, 0, 2.46),
                        (0.777 * t, 0, 2.221),
                    ],
                    0.099,
                    brass,
                )
            disk((0, -1.059, 2.87), 0.441, 0.239, marine)
            star((0, -1.193, 2.881), 0.347, gilt)
            ring((0, 0, 3.559), 1.167, 0.081, brass)
        elif i == 4:
            prize_stand(2.891, bark)
            disk((0, 0, 1.898), 1.319, 0.453, pine)
            for t in sides:
                with at((0, -0.259, 1.994), (0, t * 0.659, 0)):
                    spanner(0.341, brass, True)
                for j in range(6):
                    a = P * 0.056 + j * 0.195
                    ell(
                        (t * 1.406 * cos(a), -0.244, 2.187 - 1.41 * sin(a)),
                        (0.14, 0.09, 0.289),
                        gilt,
                        (0, -t * a, 0),
                    )
            disk((0, -0.479, 1.812), 0.427, 0.212, gun)
            bolt((0, -0.599, 1.813), 0.26, F, chrome)
        elif i == 5:
            prize_stand(3.274, teal)
            poly([(-0.664, 0.649), (0.664, 0.649), (0, 1.506)], 0, 0.721, brass, F)
            with part("Beam", (0, 0, 1.421)):
                box((0, 0, 1.504), (3.871, 0.529, 0.169), gilt)
                for t in sides:
                    with at((1.361 * t, 0, 1.591)):
                        box((0, 0, 0.456), 0.927, honey, 0.051)
                        for u in sides:
                            box((u * 0.231, 0, 0.446), (0.137, 0.953, 0.959), red)
                        box((0, -0.476, 0.458), (0.771, 0.062, 0.111), brass)
                bearing((0, 0, 1.428), 0.209, 1.037, teal, Y)
            motion("Beam", "z", [-13, 13])
        elif i == 6:
            prize_stand(2.574, marine)
            disk((0, 0, 1.958), 1.341, 0.687, gun, n=28)
            clockface((0, -0.418, 1.959), 1.26, ivory)
            cyl((0, 0, 3.442), 0.166, 0.438, gilt)
            cyl((0, 0, 3.68), 0.257, 0.161, copper)
            ring((0, 0, 3.781), 0.352, 0.052, brass, F, n=16)
            for t in sides:
                for j in range(3):
                    ell(
                        (t * (1.364 + 0.093 * j), 0, 1.782 + 0.372 * j),
                        (0.703, 0.144, 0.194),
                        gilt,
                        (0, -0.382 * t, 0),
                    )
        elif i == 7:
            prize_stand(3.413, gun)
            box((-0.673, 0.043, 1.08), (1.692, 1.439, 0.657), gilt, 0.169, k=2)
            for t in sides:
                for x in (-1.206, 0.029):
                    disk((x, t * 0.652, 0.994), 0.419, 0.337, iron)
                for x in (-1.206, 0.029):
                    disk((x, t * 0.822, 0.994), 0.208, 0.16, chrome)
                box((0.447, t * 0.411, 1.713), (0.152, 0.163, 2.264), gun)
                box((0.917, t * 0.393, 2.198), (1.174, 0.229, 0.116), chrome)
            box((1.057, 0, 2.723), 1.011, brass)
            star((1.038, -0.531, 2.753), 0.296, white)
            with at((-0.798, 0, 1.384), scale=0.91):
                plant_seat(O, 1.48, 1.433, 1.308, brass, False)
        elif i == 8:
            prize_stand(2.826, cherry)
            lathe(
                O,
                [
                    (1.076, 0.631),
                    (1.121, 0.823),
                    (0.591, 0.986),
                    (0.336, 1.119),
                    (0.183, 1.344),
                ],
                brass,
            )
            ell((0, 0, 1.636), (0.542, 0.484, 0.684), wood)
            disk((0, 0, 2.86), 1.033, 0.301, gilt)
            disk((0, -0.167, 2.862), 0.929, 0.114, wine)
            box((0, -0.256, 2.839), (1.438, 0.126, 1.091), cream, 0.059)
            for t in sides:
                stick((t * 0.697, -0.332, 3.341), (0, -0.332, 2.769), 0.048, clay)
            heart((0, -0.391, 2.789), 0.341, red)
        elif i == 9:
            prize_stand(3.166, blue, True)
            cyl((0, 0, 1.143), 1.087, 1.012, ivory, r2=1.312, n=14)
            for j in range(8):
                with at(rot=(0, 0, j * P / 4)):
                    crystal(
                        (0, -1.083, 1.054),
                        0.49,
                        1.727 + 0.741 * (j % 2),
                        ice,
                        (0.187, 0, 0),
                    )
                    gem((0, -1.437, 1.577), 0.312, marine)
            ring((0, 0, 0.849), 1.14, 0.137, gilt, n=16)
            ring((0, 0, 1.281), 1.287, 0.118, brass, n=16)


def souvenir_train(p, r, c):
    with at(p, scale=r):
        box((0, 0, 0.822), (3.427, 1.126, 1.186), c, 0.132, k=2)
        for t in sides:
            box((0, 0.567 * t, 1.336), (3.122, 0.066, 0.681), cream)
            for x in row(6, 0.506):
                box((x, t * 0.604, 1.366), (0.359, 0.046, 0.438), pane)
            box((1.669 * t, 0, 1.301), (0.107, 1.083, 0.738), c)
            box((1.723 * t, 0, 1.31), (0.052, 0.881, 0.474), pane)
            cyl((1.081 * t, 0, 0.269), 0.271, 1.173, iron, Y)
            cyl((t * 1.731, 0, 0.711), 0.105, 0.08, brass, X)
        box((0, 0, 1.76), (3.582, 1.331, 0.224), bark, 0.102, k=2)
        box((0, 0, 1.916), (2.387, 0.739, 0.177), cream)
        if detail("Contact pole, conductor platform, buffers and painted sill"):
            stick((-0.361, 0, 1.947), (1.089, 0, 2.664), 0.052, gun)
            for t in sides:
                box((0, 0.571 * t, 0.884), (3.282, 0.073, 0.115), gilt)
                box((1.693 * t, 0, 0.449), (0.264, 1.247, 0.169), gun)
            disk((1.101, 0, 2.667), 0.097, 0.424, gun)


@group(
    "souvenirs",
    "petal_music_box valley_cowbell pinecone_paperweight enamel_trail_mug ship_in_a_bottle navigators_sextant chalet_cuckoo_clock snowglobe_summit ammonite_stand ridge_spur tin_tram opera_masks moonwalker_figurine desk_orrery",
)
def souvenirs(i, name):
    note(
        region=[
            "Buttercup Valley",
            "Pinewood Heights",
            "Port Clementine",
            "Frostpeak",
            "Dustbowl Canyon",
            "Riverton City",
            "Rocket Ridge",
        ][i // 2],
        display="shelf",
    )
    with at(
        scale=[
            0.077,
            0.069,
            0.056,
            0.053,
            0.091,
            0.087,
            0.113,
            0.07,
            0.082,
            0.071,
            0.092,
            0.082,
            0.084,
            0.091,
        ][i]
    ):
        if i == 0:
            cyl((0, 0, 0.241), 1.447, 0.492, pink, n=20)
            for z in (0.083, 0.463):
                ring((0, 0, z), 1.429, 0.076, gilt)
            cyl((0, 0, 0.581), 1.339, 0.149, leaf)
            with part("Turn", (0, 0, 0.661)):
                cyl((0, 0, 1.693), 0.812, 2.104, cream, r2=0.541)
                cyl((0, 0, 3.101), 0.837, 0.849, red, r2=0.096)
                box((0, -0.743, 1.086), (0.494, 0.197, 0.857), wood, 0.082)
                for x, y in circle(7):
                    flower((x * 1.074, y * 1.074, 0.681), 0.251, white, gold, 5)
                disk((0, -0.634, 2.367), 0.119, 0.784, gun)
                with part("Fan", (0, -0.936, 2.367)):
                    for j in range(4):
                        with at((0, -0.936, 2.367), (0, 0.738 + j * P / 2, 0)):
                            box((0, 0, 0.604), (0.093, 0.094, 1.206), bark)
                            box((0.132, 0, 0.829), (0.324, 0.057, 0.743), white)
                    disk((0, -0.966, 2.367), 0.147, 0.194, red)
            motion("Turn", "y")
            motion("Fan", "z")
            if detail("Wind-up butterfly, drum bearings and gold music box rims"):
                cyl((1.671, 0, 0.291), 0.049, 0.647, gilt, X)
                for s in sides:
                    ring((1.972, 0.157 * s, 0.301), 0.176, 0.062, gilt, X, n=12, k=6)
        elif i == 1:
            bigbell((0, 0, 0.011), 1.031, brass)
            with at((0, 0.068, 2.395), scale=(0.711, 1, 1.115)):
                ring(O, 0.739, 0.203, bark, Y, n=20)
                ring((0, -0.144, 0), 0.731, 0.069, honey, Y, n=20)
            flower((0, -0.759, 0.633), 0.533, white, gold, 6, (1.109, 0, 0))
            if detail("Enamel leaves, collar studs and a leather keeper"):
                for t in sides:
                    bolt((0.518 * t, -0.128, 2.398), 0.113, F, gilt)
                box((0, 0.065, 3.117), (0.442, 0.461, 0.343), bark, 0.13, k=2)
                for t in sides:
                    ell(
                        (t * 0.517, -0.534, 0.773),
                        (0.161, 0.103, 0.347),
                        green,
                        (0, 0.716 * t, -0.253 * t),
                    )
        elif i == 2:
            disk((0, 0, 0.154), 1.249, 0.308, wood, Z, n=18)
            plush((0, 0, 1.403), (0.762, 0.76, 1.316), nut)
            for j in range(6):
                r = 0.404 + 0.367 * sin((0.473 + j) * P / 6)
                for k in range(7):
                    with at(rot=(0, 0, T * k / 7 + 0.41 * j)):
                        ell(
                            (r, 0, 0.572 + j * 0.328),
                            (0.237, 0.321, 0.392),
                            [wood, oak, bark][(k + j) % 3],
                            (0, 0.438 + 0.091 * j, 0),
                            n=10,
                            q=0.784,
                        )
            if detail("Burnished scale tips, needles and a pine twig"):
                stick((0.051, 0, 2.473), (0.217, 0.11, 2.912), 0.078, bark)
                for k in range(9):
                    stick(
                        (0.147, 0, 2.663),
                        (0.886, 0.286 * cos(k * 4.03), 2.691 + 0.29 * sin(k * 4.03)),
                        0.039,
                        pine,
                        n=6,
                    )
        elif i == 3:
            lathe(
                O,
                [
                    (0.966, 0),
                    (1.096, 0.137),
                    (1.181, 2.272),
                    (1.224, 2.329),
                    (1.098, 2.334),
                    (1.01, 0.139),
                ],
                green,
                n=24,
            )
            ring((0, 0, 2.312), 1.178, 0.094, ivory)
            with at((1.212, 0, 1.211), scale=(0.76, 1, 1.057)):
                arc(O, 0.766, 0.12, ivory, -P * 0.581, P * 0.581, F, n=18)
            disk((0, -1.119, 1.147), 0.742, 0.143, cream)
            with at((0, -1.21, 1.217)):
                poly(
                    [(-0.591, -0.372), (-0.127, 0.467), (0.366, -0.372)],
                    0,
                    0.051,
                    pine,
                    F,
                )
                poly(
                    [(-0.064, -0.423), (0.331, 0.271), (0.626, -0.423)],
                    0,
                    0.064,
                    fern,
                    F,
                )
                if detail("Mountain emblem, enamel rim, sun and snowcap"):
                    disk((0.314, -0.038, 0.381), 0.173, 0.063, orange)
                    poly(
                        [
                            (-0.313, 0.147),
                            (-0.125, 0.452),
                            (0.064, 0.137),
                            (-0.14, 0.211),
                        ],
                        0.039,
                        0.067,
                        white,
                        F,
                    )
                    ring((0, 0.038, -0.062), 0.671, 0.032, bark, F)
        elif i == 4:
            box((0, 0, 0.177), (3.442, 1.236, 0.379), wood, 0.113, k=2)
            for u in row(2, 2.146):
                box((u, 0, 0.411), (0.224, 1.237, 0.507), bark)
            lathe(
                (0, 0, 1.427),
                [
                    (0.991, -2.241),
                    (1.087, -2.112),
                    (1.107, 0.886),
                    (1.056, 1.276),
                    (0.841, 1.599),
                    (0.393, 1.902),
                    (0.348, 2.589),
                    (0.404, 2.641),
                    (0.393, 2.822),
                ],
                "T96ddfc",
                24,
                X,
            )
            cyl((2.837, 0, 1.426), 0.298, 0.564, oak, X)
            for u in row(3, 0.104):
                ring((2.435 + u, 0, 1.422), 0.381, 0.046, brass, X)
            with at((-0.301, 0.003, 0.761), (0, 0, P / 2)):
                skiff(O, 2.376, red)
                cyl((0, 0, 0.869), 0.037, 1.496, wood)
                with at(rot=(0, 0, P / 2)):
                    poly(
                        [(0.069, 0.507), (0.824, 0.506), (0.064, 1.461)],
                        0,
                        0.031,
                        ivory,
                        F,
                    )
                    poly(
                        [(-0.081, 0.506), (-0.798, 0.502), (-0.068, 1.214)],
                        0,
                        0.027,
                        white,
                        F,
                    )
            ell((-0.411, 0, 0.548), (1.472, 0.593, 0.225), aqua)
            if detail("Wave crests under glass and turned oak cradle"):
                for u in row(6, 0.46):
                    ell((u - 0.314, -0.346, 0.663), (0.294, 0.183, 0.103), ice)
                box((0, -0.637, 0.195), (1.657, 0.062, 0.224), gilt)
        elif i == 5:
            box((0, 0, 0.131), (2.964, 1.283, 0.251), nut)
            for t in sides:
                box((0.671 * t, 0, 0.41), (0.137, 0.181, 0.541), brass)
            arc((0, 0, 2.664), 2.226, 0.166, gilt, P * 1.221, P * 1.786, F, n=20)
            for t in sides:
                beam((0, 0, 2.721), (1.736 * t, 0, 1.201), 0.144, brass)
            beam((0, 0, 2.657), (0.062, 0, 0.538), 0.186, brass)
            cyl((0.871, 0, 1.977), 0.138, 2.581, gun, X)
            cyl((1.876, 0, 1.977), 0.208, 0.389, brass, X)
            disk((0, -0.126, 2.616), 0.301, 0.149, gun)
            disk((-0.658, -0.218, 1.981), 0.347, 0.109, brass)
            if detail("Fine radial scale and indexing screw"):
                for j in range(21):
                    a = P * (1.252 + 0.025 * j)
                    stick(
                        (2.137 * cos(a), -0.151, 2.664 + 2.137 * sin(a)),
                        (2.339 * cos(a), -0.151, 2.664 + 2.339 * sin(a)),
                        0.021,
                        ink,
                        n=5,
                    )
                bolt((0, -0.227, 2.618), 0.127, F, chrome)
        elif i == 6:
            box((0, 0, 2.286), (2.177, 0.863, 2.087), wood, 0.112, k=2)
            gable((0, 0, 3.208), 2.461, 1.041, 1.079, red, oak, 0.201, bark, 3)
            clockface((0, -0.569, 2.367), 0.88)
            disk((0, -0.563, 3.593), 0.284, 0.102, umber)
            ell((0, -0.751, 3.589), (0.137, 0.221, 0.177), sky)
            cyl((0, -0.951, 3.591), 0.096, 0.147, gold, F, r2=0.018)
            with part("Pendulum", (0, 0, 1.541)):
                cyl((0, 0, 0.932), 0.052, 1.372, gilt)
                disk((0, 0, 0.347), 0.346, 0.139, brass)
            motion("Pendulum", "z", [-28, 28])
            for t in sides:
                cyl((t * 0.638, 0, 0.912), 0.019, 1.237, iron)
                ell((t * 0.637, 0, 0.487), (0.166, 0.133, 0.311), nut)
                flower((t * 0.923, -0.477, 1.616), 0.294, pink, gold, 6, (P / 2, 0, 0))
            if detail("Cuckoo eyes, vane and window ledge"):
                for t in sides:
                    ell((t * 0.069, -0.918, 3.656), 0.033, choc)
                box((0, -0.826, 3.394), (0.644, 0.591, 0.093), sand)
            socket("Hook", (0, 0.431, 3.166))
            note(display="wall")
        elif i == 7:
            lathe(
                O,
                [(1.539, 0.02), (1.609, 0.173), (1.362, 0.413), (1.419, 0.667)],
                navy,
                n=24,
            )
            ring((0, 0, 0.641), 1.372, 0.091, gilt)
            ell((0, 0, 1.562), 1.621, "T8ad6ff", n=24, m=14)
            cyl((0, 0, 0.701), 1.342, 0.188, winter)
            with at((-0.369, -0.119, 0.757), (0, 0, -0.167), 0.231):
                endwall(4.318, 3.739, 0, 3.339, red, 0)
                gable((0, 0, 3.273), 4.493, 3.826, 1.946, winter, red)
                door((0, -1.879, 0.031), 1.356, 2.207, honey, cream)
                chimney((1.193, 0.311, 4.017), 0.621, 1.627, wood)
            with at((0.594, 0.266, 0.752), scale=0.417):
                evergreen(4.092, 1.036, 3, pine, frost=0.711)
            if detail("Suspended snow flurries, brass foot and star medallion"):
                ring((0, 0, 0.133), 1.556, 0.062, brass)
                star((0, -1.475, 0.376), 0.274, gilt, 0.213)
            for j in range(19):
                a = j * 2.399
                z = 1.411 + 0.688 * cos(j * 1.674)
                ell((0.959 * cos(a), 0.956 * sin(a), z), 0.044, white, n=7)
        elif i == 8:
            prize_stand(2.517, wood)
            pts = []
            rad = []
            for j in range(53):
                a = j * 0.278
                r = 0.059 + 0.021 * j
                pts.append((r * cos(a), 0, 1.989 + r * sin(a)))
                rad.append(0.055 + 0.0058 * j)
            tube(pts, rad, sand, n=12)
            for t in sides:
                stick((0.662 * t, 0.02, 0.616), (0.716 * t, 0.008, 1.538), 0.077, brass)
            if detail("Ribbed ammonite chambers and brass support arms"):
                for j in range(14, 52, 2):
                    a = j * 0.278
                    ring(pts[j], rad[j], 0.023, oak, (-sin(a), 0, cos(a)), n=10, k=5)
        elif i == 9:
            arc((0, 0.009, 0.611), 1.039, 0.217, copper, 0, P, F, n=20)
            for t in sides:
                box((t * 1.027, 0, 0.489), (0.407, 0.889, 0.906), bark)
                bolt((t * 1.047, -0.471, 0.536), 0.156, F, brass)
            beam((0, 0, 1.56), (0.596, 0, 2.239), 0.228, copper)
            with part("Rowel", (0.607, -0.137, 2.242)):
                star((0.607, -0.162, 2.242), 0.872, gilt, 0.222, points=9, ratio=0.496)
                disk((0.607, -0.299, 2.242), 0.233, 0.164, chrome)
                bolt((0.607, -0.392, 2.242), 0.128, F, copper)
            motion("Rowel", "z")
            if detail("Hand-tooled spur straps and bright studwork"):
                for t in sides:
                    for u in row(3, 0.177):
                        bolt((t * 1.047, -0.473, 0.191 + u * 0.531), 0.044, F, gilt)
                for j in range(9):
                    a = 0.173 + j * 0.346
                    ell(
                        (1.051 * cos(a), -0.186, 0.613 + 1.026 * sin(a)),
                        0.071,
                        brass,
                        n=8,
                    )
        elif i == 10:
            souvenir_train((0, 0, 0.364), 1, green)
            box((0, 0, 0.132), (4.279, 1.461, 0.269), oak)
            for y in row(2, 0.996):
                cyl((0, y, 0.303), 0.063, 4.221, iron, X)
        elif i == 11:
            prize_stand(3.455, wine)
            for t in sides:
                stick(
                    (t * 0.797, 0, 0.59), (t * 0.636, 0, 2.239 + 0.29 * t), 0.046, brass
                )
                with at((t * 0.716, 0, 2.054 + 0.289 * t), (0, 0.29 * t, 0.147 * t)):
                    plush(
                        O,
                        (0.842, 0.43, 1.061),
                        cream if t < 0 else rose,
                        q=0.747,
                        bottom=-0.194,
                    )
                    for u in sides:
                        ell(
                            (u * 0.326, -0.411, 0.183),
                            (0.221, 0.089, 0.084),
                            wine,
                            (0, 0.264 * t * u, 0),
                        )
                    arc(
                        (0, -0.437, -0.376),
                        0.281,
                        0.064,
                        wine,
                        0 if t > 0 else P,
                        P if t > 0 else T,
                        F,
                    )
        elif i == 12:
            plush((0, 0, 1.374), (0.812, 0.643, 0.91), white, q=0.747)
            box((0, 0.616, 1.577), (1.56, 0.536, 1.493), gun, 0.133, k=2)
            plush((0, 0, 2.773), (1.113, 0.94, 1.046), ivory, q=0.823)
            plush((0, -0.624, 2.762), (0.912, 0.536, 0.681), brass, q=0.677)
            ell((0.41, -1.064, 2.979), (0.216, 0.059, 0.103), white, (0, -0.387, 0))
            for t in sides:
                box((t * 0.431, -0.127, 0.417), (0.763, 1.21, 0.762), white, 0.191, k=2)
                box((t * 0.431, -0.127, 0.099), (0.787, 1.221, 0.177), gun)
                limb(
                    (t * 0.554, -0.114, 1.612),
                    ((1.461 if t > 0 else 1.168) * t, -0.416, 1.45 + 0.626 * t),
                    0.276,
                    0.249,
                    white,
                    (0.154 * t, -0.094, -0.201 if t > 0 else 0.063),
                )
                ell(
                    ((1.461 if t > 0 else 1.169) * t, -0.447, 1.416 + 0.723 * t),
                    0.31,
                    orange,
                )
            if detail("Chest panel, brass visor glint and EVA pack stripes"):
                box((0, -0.667, 1.43), (0.791, 0.209, 0.531), gun)
                for j, x in enumerate(row(3, 0.233)):
                    disk((x, -0.814, 1.429), 0.077, 0.081, [red, gold, aqua][j])
                for t in sides:
                    disk((t * 0.991, 0, 2.799), 0.294, 0.383, orange, X)
        else:
            prize_stand(2.537, wood, True)
            cyl((0, 0, 1.518), 0.081, 1.812, brass)
            ell((0, 0, 2.68), 0.54, gilt)
            for j, c in enumerate((sky, red, teal, orange)):
                z = 2.142 - 0.317 * j
                l = 1.12 + j * 0.261
                with part("Orbit" + str(j), (0, 0, z)), at(
                    (0, 0, z), (0, 0, 0.177 + j * 2.287)
                ):
                    cyl((0, 0, 0), 0.197, 0.209, copper)
                    stick(O, (l, 0, 0), 0.047, gilt)
                    stick((l, 0, 0), (l, 0, 0.568 + 0.193 * j), 0.037, brass)
                    ell((l, 0, 0.569 + 0.193 * j), 0.143 + 0.071 * j, c)
                    if j == 3:
                        ring((l, 0, 1.148), 0.441, 0.041, brass, (0.416, 0.251, 1))
                    if detail("Nested arm collars and brass counterweights"):
                        stick(O, (-l * 0.369, 0, 0), 0.043, gun)
                        ell((-l * 0.37, 0, 0), 0.111, gilt)
                motion("Orbit" + str(j), "y")


def bolt_strike(p, r, c):
    with at(p, scale=r):
        poly(
            [
                (0.51, 1),
                (-0.141, 1),
                (-0.542, -0.117),
                (0.004, -0.116),
                (-0.23, -1.001),
                (0.604, 0.171),
                (0.031, 0.173),
            ],
            0,
            0.156,
            c,
            F,
        )


def wall_key(p, h, c=brass):
    with at(p, scale=h):
        ring(O, 0.171, 0.057, c, F, n=13, k=6)
        cyl((0, 0, -0.531), 0.058, 0.731, c)
        for j in range(2):
            box((0.071, 0, -0.803 + 0.168 * j), (0.224 + j * 0.062, 0.086, 0.088), c)


@group(
    "wall",
    "forecourt_clock piston_hat_rack hill_climb_pennant express_enamel twin_peak_rally_plate solstice_wreath ember_neon volt_atlas dispatch_key_board endurance_medals drivers_pin_map",
)
def wall(i, name):
    note(display="wall")
    with at(
        scale=[
            0.151,
            0.221,
            0.231,
            0.212,
            0.141,
            0.181,
            0.254,
            0.307,
            0.221,
            0.226,
            0.301,
        ][i]
    ):
        socket("Hook", O)
        if i == 0:
            disk((0, -0.242, 0.091), 1.29, 0.491, cherry, n=32, b=0.133)
            disk((0, -0.487, 0.092), 1.143, 0.159, chrome, n=24)
            clockface((0, -0.582, 0.092), 1.061)
            for t in sides:
                for j in range(3):
                    ell(
                        (1.332 * t + j * t * 0.041, -0.221, -0.442 + 0.31 * j),
                        (0.741 + 0.146 * j, 0.142, 0.157),
                        [red, cream, red][j],
                        (0, -0.073 * t, 0),
                        q=0.681,
                    )
            if detail("Forecourt dial, sweep second hand and hood ornament"):
                stick((-0.213, -0.866, -0.317), (0.442, -0.866, 0.82), 0.018, red)
                disk((0, -0.893, 0.091), 0.065, 0.082, gun)
                ell((0, -0.302, 1.371), (0.496, 0.203, 0.133), chrome)
                bolt_strike((0, -0.286, 1.651), 0.35, gilt)
        elif i == 1:
            planks((0, -0.126, 0), (4.954, 0.248, 1.089), wood, 5, True)
            for t in sides:
                box((t * 2.183, -0.27, 0), (0.209, 0.137, 1.109), gun)
            for j, x in enumerate(row(4, 1.059)):
                disk((x, -0.277, 0.091), 0.327, 0.136, iron)
                with at((x, -0.292, 0.074), (0.991, 0, 0)):
                    cyl((0, 0, 0.332), 0.103, 0.618, chrome)
                    cyl((0, 0, 0.631), 0.246, 0.277, [red, aqua, gold, coral][j])
                    if detail(
                        "Machined keeper rings, bright piston ends and collar bolts"
                    ):
                        for a in (0.587, 0.669):
                            ring((0, 0, a), 0.234, 0.024, iron, n=13, k=5)
                        cyl((0, 0, 0.762), 0.187, 0.071, chrome)
                for t in sides:
                    bolt((x + 0.232 * t, -0.373, 0.074), 0.044, F, brass)
        elif i == 2:
            poly(
                [
                    (-1.071, -1.823),
                    (-1.071, 0.411),
                    (1.071, 0.411),
                    (1.071, -1.823),
                    (0, -2.792),
                ],
                0.167,
                0.134,
                navy,
                F,
            )
            poly(
                [
                    (-0.893, -1.671),
                    (-0.893, 0.312),
                    (0.893, 0.312),
                    (0.893, -1.671),
                    (0, -2.544),
                ],
                0.242,
                0.071,
                red,
                F,
            )
            poly(
                [
                    (-0.784, -1.372),
                    (-0.137, -0.392),
                    (0.192, -1.008),
                    (0.391, -0.689),
                    (0.844, -1.373),
                ],
                0.302,
                0.044,
                white,
                F,
            )
            cyl((0, -0.158, 0.464), 0.116, 2.694, wood, X)
            for t in sides:
                stick((1.182 * t, -0.163, 0.431), (0, -0.062, 1.251), 0.048, cream)
            if detail("Chevron binding, embroidered altitude markers and pole finials"):
                for t in sides:
                    ell((t * 1.307, -0.163, 0.464), 0.161, gilt)
                    stick((t * 0.76, -0.311, -1.681), (0, -0.307, -2.286), 0.05, cream)
                for x in row(3, 0.452):
                    star((x, -0.309, -0.104), 0.192, gold, 0.067)
                disk((0.433, -0.277, -0.476), 0.134, 0.077, lemon)
        elif i == 3:
            with at((0, -0.114, 0), scale=(1.843, 1, 1)):
                disk(O, 1.336, 0.224, orange, n=32)
                disk((0, -0.109, 0), 1.217, 0.093, cream, n=32)
                disk((0, -0.154, 0), 1.108, 0.092, teal, n=32)
            mini_truck((0.195, -0.406, -0.033), 2.006, cream)
            box((1.09, -0.59, 0.048), (0.271, 0.057, 0.161), teal)
            if detail("Enamel reflection, van hubs and postal speed lines"):
                for t in sides:
                    bolt((t * 2.128, -0.288, 0), 0.084, F, iron)
                    disk((0.195 + t * 0.676, -0.658, -0.488), 0.137, 0.048, coral)
                for j in range(3):
                    box(
                        (-1.323, -0.311, 0.271 - 0.266 * j),
                        (0.581 + j * 0.111, 0.066, 0.101),
                        gold,
                    )
                heart((-0.371, -0.553, 0.091), 0.338, red)
        elif i == 4:
            box((0, -0.133, 0), (3.986, 0.268, 1.937), ivory, 0.136, k=2)
            box((0, -0.253, 0), (3.701, 0.084, 1.761), red, 0.041)
            box((0, -0.296, 0), (3.564, 0.062, 1.63), ivory)
            for t, ch in zip(sides, "24"):
                letter((t * 0.513, -0.359, 0), 1.157, ch, ink)
            if detail(
                "Chequerboard tallies and corner fixings on a pressed rally number"
            ):
                for t in sides:
                    for h in sides:
                        bolt((1.844 * t, -0.309, h * 0.717), 0.071, F, chrome)
                    for j in range(2):
                        for k in range(5):
                            if (j + k) % 2 == 0:
                                box(
                                    (t * (1.199 + 0.243 * j), -0.333, 0.248 * (k - 2)),
                                    (0.244, 0.057, 0.245),
                                    ink,
                                )
        elif i == 5:
            ring((0, -0.24, 0), 1.067, 0.231, pine, F, n=27)
            for j in range(19):
                with at((0, -0.252, 0), (0, j * T / 19, 0)):
                    ell(
                        (0, 0, 1.216),
                        (0.411, 0.216, 0.201),
                        [leaf, green, pine][j % 3],
                        (0, -0.541, 0),
                        n=10,
                    )
                    ell(
                        (-0.176, -0.091, 0.942),
                        (0.409, 0.168, 0.147),
                        [pine, green, mint][j % 3],
                        (0, 0.476, 0),
                        n=10,
                    )
                    if j % 3 == 0:
                        for t in sides:
                            ell((0.086 * t, -0.236, 1.111 + 0.041 * t), 0.13, red)
            if detail("Velvet bow and forked ribbon tails, bells among the holly"):
                for t in sides:
                    ell(
                        (0.329 * t, -0.584, -1.153),
                        (0.422, 0.137, 0.229),
                        wine,
                        (0, -0.359 * t, 0),
                        q=0.822,
                    )
                    poly(
                        [
                            (0.104 * t, -1.191),
                            (0.673 * t, -1.947),
                            (0.414 * t, -1.923),
                            (0.329 * t, -2.064),
                            (-0.096 * t, -1.201),
                        ],
                        0.548,
                        0.13,
                        red,
                        F,
                    )
                    bigbell((t * 0.631, -0.428, 0.76), 0.192)
                ell((0, -0.732, -1.18), 0.207, red)
        elif i == 6:
            path = [
                (-0.683, -1.03),
                (-1.002, -0.662),
                (-1.151, -0.163),
                (-0.903, 0.612),
                (-0.777, 0.111),
                (-0.413, -0.046),
                (-0.232, 0.34),
                (-0.357, 1.231),
                (-0.141, 1.729),
                (0.147, 1.223),
                (0.747, 0.647),
                (0.887, 0.039),
                (1.14, 0.468),
                (1.147, -0.346),
                (0.893, -0.957),
                (0.429, -1.16),
                (-0.151, -1.211),
            ]
            poly(path, 0.111, 0.217, ink, F)
            for j, (x, z) in enumerate(path):
                u, v = path[(j + 1) % len(path)]
                capsule((x, -0.25, z), (u, -0.25, v), 0.064, "Lff5431", n=8)
            if detail("Secondary amber flame, transformer box and telephone cord"):
                box((0, -0.124, -1.33), (1.312, 0.241, 0.242), coal)
                curl(
                    [
                        (-0.363, -0.128, -1.366),
                        (-0.462, -0.167, -2.074),
                        (0.432, -0.119, -1.732),
                        (0.334, -0.141, -1.388),
                    ],
                    0.033,
                    ink,
                )
                tube(
                    [
                        (-0.228, -0.271, -0.848),
                        (-0.438, -0.271, -0.513),
                        (-0.163, -0.271, -0.293),
                        (0.137, -0.271, 0.391),
                        (0.463, -0.271, -0.364),
                        (0.377, -0.271, -0.699),
                        (0.11, -0.271, -0.812),
                    ],
                    0.054,
                    "Lffcb3a",
                    n=8,
                )
        elif i == 7:
            disk((0, -0.094, 0), 0.971, 0.186, iron, n=24)
            for t in sides:
                for j in range(3):
                    poly(
                        [
                            (t * 0.413, -0.431 + j * 0.331),
                            ((1.631 + j * 0.44) * t, -0.337 + j * 0.359),
                            ((1.873 + j * 0.466) * t, -0.057 + j * 0.41),
                            (t * 0.458, -0.117 + j * 0.343),
                        ],
                        0.119,
                        0.134,
                        cream,
                        F,
                    )
            disk((0, -0.219, 0), 0.924, 0.223, gilt, n=24)
            disk((0, -0.333, 0), 0.804, 0.069, blue, n=24)
            bolt_strike((0, -0.426, 0), 0.71, lemon)
            if detail("Bent feather channels and inset brass studs"):
                for t in sides:
                    for j in range(3):
                        bolt(
                            (t * (1.543 + 0.386 * j), -0.192, -0.19 + j * 0.389),
                            0.061,
                            F,
                            brass,
                        )
                    star((t * 0.547, -0.382, 0), 0.174, white, 0.036)
        elif i == 8:
            box((0, -0.128, 0.009), (3.214, 0.252, 1.416), wood, 0.087, k=2)
            box((0, -0.268, 0.311), (2.946, 0.11, 0.579), pine)
            box((0, -0.288, 0.808), (3.522, 0.594, 0.164), bark)
            for j, (x, c) in enumerate(zip(row(4, 0.717), (coral, sky, lemon, lilac))):
                with at((x, -0.146, 0)):
                    disk((0, -0.254, -0.199), 0.067, 0.418, chrome)
                    disk((0, -0.451, -0.199), 0.103, 0.079, brass)
                    box((0, -0.189, 0.302), (0.526, 0.084, 0.287), ivory)
                    if j != 1:
                        with at((0, -0.352, -0.387), (0, 0.129 * j - 0.161, 0)):
                            wall_key(O, 0.911, brass if j != 2 else steel)
                            box(
                                (-0.144, -0.106, -0.361), (0.294, 0.09, 0.337), c, 0.042
                            )
                    if detail("Numbered hook labels and a set of spare lock rings"):
                        letter((0, -0.24, 0.311), 0.171, str(j + 1), choc)
                        ring((0, -0.221, -0.217), 0.121, 0.027, c, F, n=12, k=6)
        elif i == 9:
            box((0, -0.096, -0.104), (3.496, 0.189, 2.672), bark, 0.094)
            box((0, -0.196, -0.111), (3.264, 0.071, 2.441), sand)
            box((0, -0.239, -0.106), (3.146, 0.073, 2.331), indigo)
            for j, x in enumerate(row(3, 0.921)):
                with at((x, -0.294, 0.901)):
                    c = [copper, gilt, chrome][j]
                    for t in sides:
                        box(
                            (t * 0.129, 0, -0.478),
                            (0.218, 0.073, 1.063),
                            [teal, red, sky][j],
                            rot=(0, -0.254 * t, 0),
                        )
                    ring((0, -0.056, -0.958), 0.131, 0.038, c, F, n=12)
                    disk((0, -0.117, -1.363), 0.405, 0.143, c, n=18)
                    if detail("Ribbon pin bars, laurel edging and stamped ranks"):
                        box((0, -0.037, 0.041), (0.698, 0.12, 0.079), gilt)
                        ring((0, -0.186, -1.369), 0.345, 0.04, c, F, n=18)
                        letter((0, -0.204, -1.39), 0.303, str([3, 1, 2][j]), choc)
        else:
            box((0, -0.081, 0.068), (4.207, 0.157, 2.818), bark)
            box((0, -0.181, 0.068), (4.044, 0.093, 2.668), honey)
            box((0, -0.236, 0.068), (3.694, 0.037, 2.426), ivory)
            for j, t in enumerate(sides):
                ell(
                    (0.916 * t, -0.249, 0.492 * t),
                    (0.667, 0.019, 0.583),
                    mint,
                    (0, -0.797, 0),
                    n=17,
                )
            with at((0, -0.249, 0), scale=(1, 0.318, 1)):
                curl(
                    [
                        (-1.821, -0.026, 0.523),
                        (0.327, -0.026, 1.034),
                        (-0.768, -0.026, -1.442),
                        (1.821, -0.026, -0.73),
                    ],
                    0.124,
                    sky,
                )
            pts = [
                (-1.412, -0.336, -0.779),
                (-1.067, -0.336, 0.158),
                (-0.328, -0.336, 0.937),
                (0.313, -0.336, 0.571),
                (0.756, -0.336, -0.526),
                (1.434, -0.336, 0.269),
            ]
            for p, q in zip(pts, pts[1:]):
                stick(p, q, 0.031, wine, n=7)
            for x, y, z in pts:
                stick((x, -0.183, z), (x, -0.406, z), 0.033, iron)
                ell((x, -0.427, z), 0.1, red)
            if detail("Threaded route, fold creases and legend tacked to cork"):
                for x in row(3, 1.069):
                    box((x, -0.255, 0.07), (0.021, 0.011, 2.344), cream)
                with at((1.449, -0.334, 0.871), (0, -0.191, 0)):
                    box(O, (0.699, 0.043, 0.591), lemon)
                    for j in range(3):
                        box(
                            (-0.078, -0.021, 0.082 - 0.121 * j),
                            (0.396 - j * 0.061, 0.029, 0.044),
                            bark,
                        )
                    disk((0, -0.064, 0.229), 0.067, 0.058, teal)

    # Put the marker exactly on the back plane including rolled edges.
    import clay

    clay.model.parts["Mount_Hook"].pos.y = max(
        v.y for part_ in clay.model.parts.values() for v in part_.v
    )


def coin_slot(p, scale=1):
    with at(p, scale=scale):
        box(O, (0.497, 0.094, 0.672), gun, 0.046)
        box((0, -0.081, 0.121), (0.162, 0.088, 0.312), steel)
        box((0, -0.137, 0.112), (0.059, 0.032, 0.229), ink)
        box((0, -0.094, -0.163), (0.281, 0.143, 0.086), red)


def wind_key(p, scale=1):
    with at(p, scale=scale):
        cyl((0, 0, 0.336), 0.08, 0.672, gilt)
        for t in sides:
            ring((0.206 * t, 0, 0.733), 0.229, 0.087, gilt, F, n=12, k=6)


def saucer(p, r, c):
    with at(p, scale=r):
        lathe(
            O,
            [(0.78, 0), (0.911, 0.094), (1, 0.286), (0.921, 0.318), (0.771, 0.16)],
            c,
            20,
        )
        ring((0, 0, 0.287), 0.958, 0.047, cream, n=18)


def slot_machine_pulley(p, r, c):
    with at(p, scale=r):
        disk(O, 1, 0.331, c, n=20)
        disk((0, -0.186, 0), 0.769, 0.104, ink)
        for j in range(6):
            with at((0, -0.248, 0), (0, j * T / 6, 0)):
                box((0, 0, 0.472), (0.147, 0.084, 0.631), c)
        disk((0, -0.231, 0), 0.29, 0.126, c)
        bolt((0, -0.333, 0), 0.134, F, gun)


@group(
    "shelf",
    "helper_bot ironheart_engine fernarium wax_lamp pocket_pinball sugar_orbit souvenir_viewer prickly_cuppa clockwork_mouse lucky_paw",
)
def shelf(i, name):
    note(display="shelf")
    with at(
        scale=[0.083, 0.102, 0.094, 0.112, 0.151, 0.13, 0.091, 0.067, 0.073, 0.079][i]
    ):
        if i == 0:
            for t in sides:
                box((0.454 * t, -0.144, 0.244), (0.849, 1.481, 0.441), teal, 0.17, k=2)
                cyl((0.451 * t, 0, 0.591), 0.251, 0.411, gun)
            box((0, 0, 1.364), (1.812, 1.22, 1.392), sky, 0.221, k=2)
            box((0, -0.631, 1.382), (1.194, 0.128, 0.801), cream, 0.062)
            heart((0, -0.733, 1.416), 0.413, red)
            for t in sides:
                disk((t * 0.922, 0, 1.766), 0.267, 0.343, copper, X)
                shock(
                    (t * 1.057, 0, 1.724),
                    (t * 1.424, -0.288, 1.436 + 0.693 * t),
                    0.173,
                    steel,
                    4,
                )
                with at(
                    (t * 1.464, -0.336, 1.413 + 0.957 * t),
                    (0, 0.416 * t + (P if t < 0 else 0), 0),
                ):
                    arc(O, 0.274, 0.113, iron, 0.81 * P, 2.19 * P)
            with part("Head", (0, 0, 2.122)):
                cyl((0, 0, 2.069), 0.383, 0.441, chrome)
                box((0, 0, 2.807), (2.174, 1.591, 1.292), teal, 0.276, k=2)
                box((0, -0.771, 2.779), (1.881, 0.157, 0.946), ink, 0.078, k=2)
                for t in sides:
                    disk((t * 0.463, -0.858, 2.828), 0.187, 0.106, lamp)
                    disk((t * 1.107, 0, 2.736), 0.294, 0.194, copper, X)
                if detail("Spring antenna, round ear caps and screen grin"):
                    smile((0, -0.867, 2.681), 0.141, lamp)
                    stick((0.371, 0, 3.392), (0.598, 0.084, 4.003), 0.052, iron)
                    ell((0.599, 0.084, 4.005), 0.213, red)
            motion("Head", "y", [-45, 45])
        elif i == 1:
            box((0, 0, 0.141), (2.633, 2.102, 0.271), bark, 0.078)
            box((0, 0, 0.911), (1.641, 1.684, 1.276), red, 0.14, k=2)
            for t in sides:
                with at((0.489 * t, 0, 1.123), (0, 0.791 * t, 0)):
                    box((0, 0, 0.689), (0.827, 1.819, 1.407), iron)
                    for j in range(4):
                        box((0, 0, 0.442 + 0.203 * j), (0.914, 1.91, 0.099), chrome)
                    box((0, 0, 1.437), (0.893, 1.983, 0.418), cherry, 0.146, k=2)
                    for y in row(3, 0.551):
                        curl(
                            [
                                (0.389 * t, y, 0.937),
                                (1.126 * t, y, 0.979),
                                (1.151 * t, y, 0.326),
                                (1.041 * t, y, -0.331),
                            ],
                            0.101,
                            copper,
                        )
            cyl((0, 0, 1.83), 0.414, 0.794, gun)
            cyl((0, 0, 2.241), 0.724, 0.243, chrome)
            with part("Flywheel", (0, -0.953, 0.934)):
                slot_machine_pulley((0, -0.916, 0.946), 0.613, brass)
            motion("Flywheel", "z")
            if detail("Twin belts on paired pulleys, breather ridges and base bolts"):
                slot_machine_pulley((0, -0.962, 1.853), 0.36, steel)
                for t in sides:
                    stick(
                        (0.581 * t, -0.98, 1.116), (0.357 * t, -0.98, 1.96), 0.056, ink
                    )
                    for u in sides:
                        bolt((1.137 * t, 0.878 * u, 0.306), 0.091, Z, gilt)
                for x in row(5, 0.197):
                    box((x, 0, 2.352), (0.099, 0.941, 0.063), gun)
        elif i == 2:
            profile = [(1.231, 0.139), (1.586, 1.443), (0.557, 2.687)]
            lathe(O, profile, "Ta7ecdb", n=6, flat=True)
            for a, b in circle(6):
                tube([(a * r, b * r, z) for r, z in profile], 0.038, brass, n=6)
            for r, z in profile:
                ring((0, 0, z), r, 0.053, brass, n=6, k=6)
            cyl((0, 0, 0.141), 1.281, 0.27, wood, n=6)
            cyl((0, 0, 0.331), 1.179, 0.218, nut, n=6)
            for x, y, r, c in [
                (-0.397, 0.166, 1.157, pine),
                (0.41, -0.281, 0.714, mint),
                (0.466, 0.492, 0.818, leaf),
            ]:
                for j in range(9):
                    leafbud(
                        (x, y, 0.416),
                        r * (1.171 - 0.071 * j),
                        tone(c, 0.84 + 0.033 * j),
                        (0.503 + 0.099 * j, 0, j * 2.399),
                    )
            if detail("Layered gravel, vent catch and a red-capped mushroom"):
                for j, (a, b) in enumerate(circle(13)):
                    ell(
                        (a * 0.921, b * 0.856, 0.442),
                        (0.194, 0.144, 0.114),
                        [sand, stone, ivory][j % 3],
                        n=8,
                    )
                cyl((-0.374, -0.594, 0.653), 0.082, 0.441, white)
                ell((-0.374, -0.594, 0.921), (0.271, 0.272, 0.177), red)
                box((0, -0.467, 2.721), (0.291, 0.173, 0.126), brass)
        elif i == 3:
            lathe(
                O,
                [(0.873, 0), (0.994, 0.116), (0.667, 0.527), (0.893, 1.131)],
                indigo,
                n=24,
            )
            lathe(O, [(0.843, 1.104), (1.044, 1.662), (0.524, 3.817)], "Tfb8aa7", 22)
            ring((0, 0, 1.118), 0.871, 0.051, chrome)
            cyl((0, 0, 4.033), 0.529, 0.473, indigo, r2=0.401, n=22)
            for x, y, z, r in [
                (-0.091, 0, 1.466, 0.644),
                (0.387, 0.112, 2.064, 0.316),
                (-0.36, 0, 2.489, 0.327),
                (-0.137, 0, 2.789, 0.318),
                (0.164, 0, 3.417, 0.331),
            ]:
                ell((x, y, z), (r, 0.79 * r, 1.194 * r), "Lff5e46", n=14)
            if detail("Wax droplets, gold trim and a rocker switch"):
                ring((0, 0, 3.831), 0.49, 0.045, gilt)
                for a, b, c in [
                    (0.437, -0.441, 2.673),
                    (0.162, -0.389, 2.398),
                    (-0.444, 0.17, 2.02),
                ]:
                    ell((a, b, c), 0.091, lamp)
                box((0, -0.834, 0.271), (0.366, 0.162, 0.182), gun)
                box((0, -0.919, 0.287), (0.226, 0.091, 0.131), lemon, rot=(0, 0.131, 0))
        elif i == 4:
            for t in sides:
                for u in sides:
                    cyl((t * 0.886, u * 1.42, 0.272), 0.093, 0.56, gun)
                    cyl((t * 0.886, u * 1.42, 0.084), 0.128, 0.169, tire)
            box((0, 1.599, 1.153), (2.181, 0.414, 1.886), red, 0.114)
            box((0, 1.363, 1.64), (1.947, 0.074, 0.646), navy)
            for x in row(3, 0.522):
                star((x, 1.311, 1.671), 0.231, gold)
            with at((0, 0, 0.657), (0.138, 0, 0)):
                box(O, (2.217, 3.682, 0.512), teal)
                box((0, 0, 0.259), (1.97, 3.367, 0.074), navy)
                for t in sides:
                    box((t * 1.025, 0, 0.327), (0.148, 3.547, 0.183), red)
                    for j in range(3):
                        cyl(
                            ((0.406 + 0.224 * (j % 2)) * t, 0.146 + 0.446 * j, 0.366),
                            0.178,
                            0.147,
                            [orange, green, gold][j],
                        )
                    with part(
                        "Flipper" + ("L" if t < 0 else "R"), (0.647 * t, -0.793, 0.329)
                    ):
                        stick(
                            (0.654 * t, -0.785, 0.359),
                            (0.156 * t, -1.16, 0.363),
                            0.111,
                            ivory,
                            0.052,
                        )
                ell((0.097, 0.142, 0.437), 0.123, chrome)
                if detail("Plunger, rim lights, score halo and polished steel ball"):
                    for t in sides:
                        for j in row(6, 0.563):
                            cyl((1.031 * t, j, 0.426), 0.052, 0.033, lamp)
                    disk((0.813, -1.944, 0.033), 0.069, 0.322, chrome)
                    disk((0.813, -2.112, 0.034), 0.144, 0.113, red)
        elif i == 5:
            lathe(
                O,
                [
                    (1.049, 0.014),
                    (1.087, 0.164),
                    (0.911, 0.253),
                    (0.707, 1.483),
                    (0.853, 1.697),
                ],
                cherry,
                24,
            )
            ell((0, 0, 2.51), 1.271, "Tbbf9fc", n=20)
            for j in range(5):
                z = 1.696 + 0.367 * j
                for k in range(7):
                    a = T * k / 7 + 0.486 * j
                    r = 0.583 + 0.257 * sin(j * 0.881)
                    ell(
                        (r * cos(a), r * sin(a), z),
                        0.233,
                        [blue, gold, red, mint, orange, rose][(j * 23 + k) % 6],
                        n=10,
                    )
                ell((0, 0, z), 0.274, [coral, lime][j % 2], n=10)
            cyl((0, 0, 3.696), 0.712, 0.203, cherry)
            ell((0, 0, 3.839), 0.17, gilt)
            disk((0, -0.803, 0.928), 0.364, 0.277, chrome)
            box((0, -0.981, 0.956), (0.561, 0.141, 0.118), iron)
            if detail("Dispensing trap, coin receiver and scalloped candy trim"):
                box((0, -0.897, 0.413), (0.591, 0.204, 0.373), gun)
                box((0, -1.089, 0.278), (0.727, 0.558, 0.107), chrome)
                disk((0, -0.838, 1.409), 0.17, 0.181, steel)
                box((0, -0.947, 1.411), (0.042, 0.033, 0.184), ink)
                ring((0, 0, 1.586), 0.79, 0.065, gilt)
        elif i == 6:
            # Two-lens stereoscopic reel viewer
            box((0, 0, 0.852), (3.077, 1.376, 1.713), red, 0.342, k=3)
            for t in sides:
                disk((t * 0.763, -0.736, 0.952), 0.653, 0.597, cherry)
                disk((t * 0.763, -1.083, 0.952), 0.528, 0.281, cream)
                disk((t * 0.763, -1.247, 0.952), 0.374, 0.14, ink)
                disk((t * 0.763, -1.319, 0.952), 0.267, 0.086, pane)
            with part("Reel", (0, 0, 1.517)):
                disk((0, 0, 1.517), 1.478, 0.095, white, n=32)
                for j in range(14):
                    with at((0, 0, 1.517), (0, T * j / 14, 0)):
                        box(
                            (0, 0, 1.159),
                            (0.326, 0.176, 0.452),
                            [pine, ink, teal, wine][j % 4],
                        )
                        box((0, 0, 0.717), (0.101, 0.147, 0.053), gun)
            motion("Reel", "z")
            if detail("Advance lever, glass reflections and padded eyecups"):
                box((1.543, 0.293, 0.84), (0.321, 0.271, 0.317), cherry)
                stick((1.58, 0.291, 0.927), (1.947, 0.307, 1.682), 0.078, gun)
                box((1.968, 0.311, 1.693), (0.263, 0.399, 0.307), red)
                for t in sides:
                    ell(
                        (t * 0.731 - 0.096, -1.366, 1.066),
                        (0.074, 0.034, 0.103),
                        white,
                        (0, 0.396, 0),
                    )
        elif i == 7:
            saucer(O, 1.462, gold)
            pot((0, 0, 0.211), 1.04, 1.651, ivory)
            with at((1.041, 0, 1.196), scale=(0.804, 1, 1)):
                arc(O, 0.537, 0.12, ivory, -P * 0.629, P * 0.612)
            heart((0, -0.944, 1.083), 0.506, rose)
            for x, z, r, h, rot in [
                (0, 2.606, 0.581, 1.177, -0.12),
                (0.623, 2.526, 0.387, 0.697, 0.596),
                (-0.601, 2.997, 0.367, 0.68, -0.714),
            ]:
                with at((x, 0, z), (0, rot, 0)):
                    ell(O, (r, 0.822 * r, h), green, q=0.764)
                    if x < 0:
                        flower((0, 0, h), 0.416, pink, gold, 7, (0.649, 0, 0))
                    if detail("Cactus stitches, rosy blossom and glazed saucer lip"):
                        for j in range(3):
                            ell(
                                (0, -0.803 * r, (j - 1) * 0.414 * h),
                                (0.042, 0.047, 0.079),
                                cream,
                                n=7,
                            )
        elif i == 8:
            plush((0, 0, 0.806), (0.921, 1.219, 0.743), fog, q=0.839)
            plush((0, -0.962, 0.814), (0.82, 0.708, 0.611), gray, q=0.84)
            ell((0, -1.66, 0.772), 0.188, choc)
            for t in sides:
                ell((t * 0.738, -0.581, 1.301), (0.512, 0.276, 0.533), gray)
                ell((t * 0.728, -0.756, 1.301), (0.363, 0.134, 0.421), pink)
                peeper((t * 0.387, -1.617, 0.993), 0.106)
                disk((t * 0.644, 0, 0.293), 0.313, 0.217, tire, X)
                for j in range(2):
                    stick(
                        (t * 0.165, -1.559, 0.807 - j * 0.136),
                        (t * 0.917, -1.854, 1.033 - j * 0.301),
                        0.031,
                        ink,
                        n=6,
                    )
            curl(
                [
                    (0, 0.862, 0.464),
                    (0.071, 2.74, 0.544),
                    (1.671, 1.416, 1.306),
                    (1.441, 0.763, 0.299),
                ],
                0.066,
                pink,
            )
            if detail("Winding butterfly key, axle caps and red tail stop"):
                wind_key((0, 0.184, 1.417))
                ell((1.439, 0.759, 0.304), 0.144, red)
                for t in sides:
                    disk((t * 0.785, 0, 0.291), 0.163, 0.119, copper, X)
        elif i == 9:
            plush((0, 0, 1.046), (0.884, 0.807, 0.963), ivory, q=0.763)
            plush((0, 0, 2.407), (1.047, 0.866, 0.938), ivory, q=0.854)
            for t in sides:
                with at((t * 0.636, 0, 3.027), (0, t * 0.26, 0)):
                    cyl((0, 0, 0.146), 0.416, 0.829, ivory, r2=0.071)
                    poly(
                        [(-0.214, -0.021), (0.193, -0.021), (0, 0.396)],
                        0.237,
                        0.089,
                        pink,
                        F,
                    )
                arc((t * 0.403, -0.827, 2.517), 0.148, 0.044, choc, 0, P)
                ell((t * 0.491, -0.439, 0.309), (0.466, 0.604, 0.309), ivory)
                for j in range(2):
                    stick(
                        (t * 0.547, -0.779, 2.289 - j * 0.137),
                        (t * 1.036, -0.643, 2.364 - j * 0.239),
                        0.026,
                        choc,
                        n=6,
                    )
            ring((0, 0, 1.758), 0.731, 0.132, cherry)
            ell((0, -0.841, 2.303), (0.137, 0.081, 0.09), rose)
            smile((0, -0.851, 2.187), 0.116)
            with part("Paw", (-0.693, -0.237, 1.119)):
                limb(
                    (-0.696, -0.241, 1.123),
                    (-1.086, -0.339, 2.063),
                    0.293,
                    0.291,
                    ivory,
                    (-0.241, 0, 0),
                )
                ell((-1.132, -0.316, 2.271), (0.402, 0.441, 0.546), ivory)
                for x in row(3, 0.188):
                    ell((x - 1.133, -0.717, 2.446), (0.076, 0.066, 0.109), pink)
            motion("Paw", "z", [-15, 4])
            with at((0.18, -0.752, 1.029), (0, 0.426, 0), scale=(0.756, 1, 1)):
                disk(O, 0.663, 0.213, gilt, n=20)
                ring((0, -0.111, 0), 0.551, 0.037, brass, F)
                if detail("Blessing tablet, lucky bell and painted toe lines"):
                    box((0, -0.127, 0), (0.248, 0.041, 0.261), wood)
                    for t in sides:
                        box((0, -0.127, 0.291 * t), (0.432, 0.051, 0.062), brass)
            ell((0.627, -0.77, 1.138), (0.337, 0.324, 0.494), ivory)
            ell((-0.16, -0.814, 1.766), 0.162, gilt)


def dash_pad(c, r=0.817):
    cyl((0, 0, 0.083), r, 0.164, rubber, n=16)
    cyl((0, 0, 0.187), r * 0.922, 0.133, c, r2=r * 0.726, n=16)
    socket("Pad", O)


def cord(end, z=0):
    loop = (0.021, 0.019, z)
    for t in sides:
        stick(loop, (end[0] + 0.076 * t, end[1], end[2]), 0.031, bark, n=7)
    ring(loop, 0.123, 0.029, copper, Y, n=14, k=6)
    socket("Cord", (0, 0, z + 0.123))


def die(p, r, c, rot):
    with at(p, rot, r):
        box(O, 2, c, 0.326, k=3)
        for j, axis in enumerate((Z, F, X, (-1, 0, 0), Y, (0, 0, -1))):
            with at(rot=axes(axis)):
                for x, y in (
                    ([(0, 0)] if j % 2 == 0 else [])
                    + ([(1, 1), (-1, -1)] if j >= 1 else [])
                    + ([(-1, 1), (1, -1)] if j >= 3 else [])
                    + ([(1, 0), (-1, 0)] if j == 5 else [])
                ):
                    cyl(
                        (0.493 * x, 0.493 * y, 0.998),
                        0.154,
                        0.043,
                        ivory,
                        n=10,
                        b=0.013,
                    )


@group(
    "dashboard",
    "bobble_bear lookout_penguin dashboard_compass sweetpea_clip fuzzy_sixes copper_fox citrus_freshener tissue_whale folded_ferry cherry_sprite",
)
def charms(i, name):
    note(display="mirror" if i in (4, 5, 6) else "vent" if i == 3 else "dashboard")
    with at(
        scale=[0.041, 0.038, 0.052, 0.026, 0.037, 0.036, 0.043, 0.064, 0.047, 0.041][i]
    ):
        if i == 0:
            dash_pad(teal)
            ell((0, 0, 0.847), (0.613, 0.556, 0.697), oak)
            for t in sides:
                ell((0.438 * t, -0.429, 0.359), (0.271, 0.381, 0.28), oak)
                limb(
                    (0.454 * t, 0, 1.096),
                    (0.843 * t, -0.223, 1.092 + 0.375 * t),
                    0.216,
                    0.197,
                    oak,
                )
                ell((t * 0.856, -0.226, 1.079 + 0.383 * t), 0.238, sand)
            shock((0, 0, 1.234), (0, 0, 2.001), 0.192, iron, 4)
            with part("Nod", (0, 0, 1.736)):
                little_bear((0, 0, 2.472), 1.014, oak, False)
                if detail("Parcel carrier cap, brass badge and tiny chin scarf"):
                    ell((0, 0, 3.091), (0.711, 0.733, 0.398), teal, q=0.736)
                    ell((0, -0.593, 3.003), (0.868, 0.541, 0.093), pine)
                    disk((0, -0.704, 3.19), 0.178, 0.107, gilt)
                    ring((0, 0, 1.724), 0.353, 0.144, red)
            motion("Nod", "x", [-11, 12])
        elif i == 1:
            dash_pad(ice, 0.926)
            plush((0, 0, 1.501), (0.846, 0.82, 1.278), navy, bottom=0.166, q=0.826)
            ell((0, -0.427, 1.199), (0.736, 0.517, 0.858), white)
            for t in sides:
                ell((0.36 * t, -0.636, 1.966), (0.359, 0.217, 0.433), white)
                ell(
                    (0.831 * t, -0.084, 1.293),
                    (0.223, 0.401, 0.607),
                    navy,
                    (0, -0.389 * t, 0),
                )
                ell((0.365 * t, -0.571, 0.344), (0.369, 0.561, 0.163), gold)
            eyes((0, -0.814, 1.964), 0.34, 0.112)
            ell((0, -0.846, 1.69), (0.226, 0.29, 0.141), orange)
            ring((0, 0, 1.515), 0.836, 0.121, red)
            if detail("Pom-pom cap, stocking trim and long knitted scarf"):
                ell((0.043, 0, 2.581), (0.769, 0.682, 0.426), red)
                ring((0, 0, 2.436), 0.654, 0.116, white)
                ell((0.317, 0.061, 2.988), 0.236, ivory)
                box(
                    (0.493, -0.791, 1.202),
                    (0.303, 0.221, 0.716),
                    red,
                    0.108,
                    (0, -0.217, 0),
                    2,
                )
                for x in row(4, 0.084):
                    cyl((x + 0.559, -0.792, 0.793), 0.034, 0.18, cream, n=6)
        elif i == 2:
            dash_pad(wood, 1.118)
            with at((0, 0, 0.646), (0.431, 0, 0)):
                cyl((0, 0, -0.036), 1.077, 0.329, brass, n=28)
                cyl((0, 0, 0.148), 0.958, 0.124, pine, n=28)
                for j in range(8):
                    with at(rot=(0, 0, j * P / 4)):
                        poly(
                            [
                                (-0.136, 0.089),
                                (0.126, 0.097),
                                (0, 0.773 if j % 2 == 0 else 0.549),
                            ],
                            0.216,
                            0.036,
                            gilt if j % 2 == 0 else sand,
                        )
                ring((0, 0, 0.271), 1.019, 0.061, gilt)
                with part("Needle", (0, 0, 0.311)):
                    for t in sides:
                        poly(
                            [(-0.147, 0), (0, 0.849 * t), (0.147, 0)],
                            0.297,
                            0.067,
                            red if t > 0 else white,
                        )
                    cyl((0, 0, 0.336), 0.134, 0.105, chrome)
                if detail("Brass compass crown and fine engraving around the rose"):
                    for j in range(32):
                        with at(rot=(0, 0, j * T / 32)):
                            box(
                                (0, 0.871, 0.207),
                                (0.037, 0.14 if j % 4 == 0 else 0.071, 0.046),
                                ivory,
                            )
                    disk((0, 1.193, 0), 0.176, 0.314, brass)
        elif i == 3:
            for x in sides:
                box((0.821 * x, 0.451, 0), (0.289, 1.626, 0.266), gun)
            socket("Clip", (0, 1.091, 0))
            plush((0, 0, 0), (2.157, 0.609, 0.629), pine, (0, -0.169, 0), q=0.77)
            for j, x in enumerate(row(3, 1.188)):
                with at((x, -0.359, 0.233 + 0.171 * x), (0, -0.084 * j, 0)):
                    ell(O, 0.664, [lime, mint, leaf][j])
                    eyes((0, -0.621, 0.076), 0.223, 0.063)
                    if detail(
                        "Different smiles on the three peas, rolled lip and a curling tendril"
                    ):
                        if j != 1:
                            smile((0, -0.657, -0.096), 0.097)
                        else:
                            ell((0, -0.682, -0.087), (0.069, 0.039, 0.087), choc)
            curl(
                [
                    (-2.089, -0.186, -0.359),
                    (-1.103, -1.097, -0.906),
                    (0.983, -1.222, -0.716),
                    (2.137, -0.307, 0.263),
                ],
                0.26,
                green,
            )
            curl(
                [
                    (1.879, -0.113, 0.536),
                    (2.881, 0.09, 1.552),
                    (1.413, 0, 1.81),
                    (1.78, -0.117, 1.077),
                ],
                0.066,
                lime,
            )
            leafbud((1.831, 0, 0.463), 0.933, green, (0.292, 0, -1.386))
        elif i == 4:
            cord((0.062, 0, -0.717))
            for t in sides:
                pos = (0.998 * t, -0.168 * t, -2.928 + 0.624 * t)
                stick((0.051, 0, -0.682), pos, 0.043, cream)
                die(
                    pos,
                    0.761,
                    red if t > 0 else cherry,
                    (0.197 * t, 0.233 * t, 0.34 * t),
                )
                if detail("Cord stops, corner loops and embroidered satin dots"):
                    ell((0.714 * t, -0.119 * t, pos[2] + 0.747), 0.137, gilt)
                    ring(
                        (0.693 * t, -0.131 * t, pos[2] + 0.69),
                        0.151,
                        0.053,
                        cream,
                        F,
                        n=10,
                        k=6,
                    )
            ell((0, 0, -0.697), 0.117, brass)
        elif i == 5:
            cord((0, 0, -1.226))
            ring((0, 0, -1.207), 0.174, 0.086, brass, F)
            with at((0, 0, -2.297)):
                shape = [
                    (-0.921, 0.221),
                    (-0.926, 1.283),
                    (-0.352, 0.851),
                    (0.352, 0.851),
                    (0.926, 1.283),
                    (0.923, 0.221),
                    (0.506, -0.531),
                    (0, -0.892),
                    (-0.506, -0.531),
                ]
                poly(shape, 0, 0.257, copper, F)
                for t in sides:
                    poly(
                        [
                            (0.814 * t, 0.421),
                            (0.88 * t, 0.226),
                            (0.471 * t, -0.441),
                            (0, -0.732),
                            (0.389 * t, 0.022),
                        ],
                        0.148,
                        0.069,
                        ivory,
                        F,
                    )
                    arc((t * 0.462, -0.193, 0.166), 0.176, 0.037, choc, P, T)
                    if detail("Inlaid ears, cheek enamel and knotted leather tassel"):
                        poly(
                            [
                                (0.741 * t, 0.951),
                                (0.769 * t, 0.546),
                                (0.491 * t, 0.714),
                            ],
                            0.14,
                            0.076,
                            wine,
                            F,
                        )
                        ell((0.541 * t, -0.199, -0.133), (0.128, 0.057, 0.078), rose)
                ell((0, -0.173, -0.581), (0.181, 0.109, 0.143), ink)
                cyl((0, 0, -1.182), 0.229, 0.731, teal, r2=0.094)
                ell((0, 0, -0.917), 0.154, gilt)
        elif i == 6:
            cord((0, 0, -1.431))
            disk((0, 0, -2.278), 1.135, 0.193, gold, n=24)
            disk((0, -0.093, -2.278), 1.049, 0.097, ivory, n=24)
            for j in range(8):
                with at((0, -0.153, -2.278), (0, j * P / 4, 0)):
                    poly(
                        [(0.074, 0.139), (0.673, 0.671), (0.363, 0.86), (0.063, 0.937)],
                        0,
                        0.043,
                        orange if j % 2 == 0 else gold,
                        F,
                    )
            if detail("Rind twist, seed pips, eyelet and green stem"):
                for j in range(3):
                    t = j * 2.106
                    ell(
                        (
                            0.576 * sin(t + 0.347),
                            -0.187,
                            -2.278 + 0.576 * cos(t + 0.347),
                        ),
                        (0.061, 0.033, 0.137),
                        cream,
                        (0, t + 0.347, 0),
                    )
                ring((0, -0.067, -1.361), 0.107, 0.04, brass, Y, n=11, k=6)
                leafbud((0.104, 0, -1.23), 1.041, green, (0.068, 0.919, -1.476))
                curl(
                    [
                        (0.813, 0, -3.028),
                        (1.069, 0.12, -3.631),
                        (0.239, 0.034, -3.843),
                        (0.653, -0.106, -4.119),
                    ],
                    0.067,
                    gold,
                )
        elif i == 7:
            plush((0, 0, 0.883), (1.681, 1.097, 0.872), teal, q=0.664)
            ell((-0.28, -0.216, 0.437), (1.349, 0.917, 0.426), ivory, q=0.676)
            for t in sides:
                ell(
                    (1.513, 0.496 * t, 1.101),
                    (0.637, 0.436, 0.179),
                    sky,
                    (0, -0.593, t * 0.683),
                )
                ell(
                    (0.166, 0.918 * t, 0.684),
                    (0.599, 0.412, 0.164),
                    sky,
                    (0, 0.23, t * 0.204),
                )
                peeper((-0.933, 0.997 * t, 0.966), 0.114)
            box((-0.121, 0, 1.721), (1.569, 0.443, 0.174), navy, 0.083)
            poly(
                [
                    (-0.671, 1.776),
                    (-0.831, 2.473),
                    (-0.137, 2.284),
                    (0.379, 2.597),
                    (0.532, 1.771),
                ],
                0,
                0.188,
                white,
                F,
            )
            if detail("Folded tissue, rosy cheeks and separate whale flukes"):
                for t in sides:
                    ell((-0.691, t * 1.038, 0.778), (0.157, 0.073, 0.084), pink)
                poly(
                    [(-0.493, 1.747), (0.121, 2.369), (-0.147, 1.766)],
                    0.11,
                    0.097,
                    ivory,
                    F,
                )
                arc((-1.629, 0, 0.888), 0.348, 0.026, navy, P, T, (-1, 0, 0))
        elif i == 8:
            dash_pad(blue, 0.941)
            for j in range(4):
                ell(
                    (0, 0.357 * (j - 1.5), 0.289),
                    (0.864, 0.243, 0.177),
                    [sky, aqua, ice, blue][j],
                )
            with part("Rock", (0, 0, 0.348)):
                for t in sides:
                    with at((0, 0.022 * t, 0), (-0.263 * t, 0, 0)):
                        poly(
                            [
                                (-1.467, 1.177),
                                (1.467, 1.177),
                                (0.684, 0.409),
                                (-0.684, 0.409),
                            ],
                            0,
                            0.077,
                            ivory if t > 0 else white,
                            F,
                        )
                box((0, 0, 0.419), (1.357, 0.334, 0.096), cream)
                poly([(-1.183, 1.011), (0.791, 1.01), (0.423, 2.418)], 0, 0.067, red, F)
                poly(
                    [(0.541, 1.067), (0.672, 2.103), (1.342, 1.073)], 0, 0.066, gold, F
                )
                if detail("Paper fold, fine mast and messenger pennant"):
                    cyl((0.487, 0, 1.641), 0.042, 2.297, wood)
                    poly(
                        [(0.467, 2.759), (-0.357, 2.584), (0.453, 2.402)],
                        0,
                        0.081,
                        sky,
                        F,
                    )
                    for t in sides:
                        stick(
                            (0.642, 0.137 * t, 0.39),
                            (1.417, 0.327 * t, 1.126),
                            0.032,
                            sand,
                        )
            motion("Rock", "x", [-12, 12])
        else:
            dash_pad(leaf, 0.873)
            leafbud((0, 0, 0.294), 1.282, green, (0.281, 0, 1.249))
            leafbud((0, 0, 0.294), 1.197, lime, (0.49, 0, -1.618))
            curl(
                [
                    (0, 0, 0.226),
                    (0.479, 0.184, 0.763),
                    (-0.673, 0, 1.034),
                    (-0.171, 0.063, 1.881),
                ],
                0.131,
                green,
            )
            with part("Bloom", (-0.091, 0, 1.589)):
                flower((-0.091, 0.131, 1.974), 1.312, pink, peach, 5, (1.227, 0, 0.211))
                ell((0.057, -0.296, 2.119), (0.586, 0.451, 0.591), gold, q=0.823)
                eyes((0.026, -0.702, 2.226), 0.268, 0.09)
                if detail("Two dimples, painted face and a pollen crown"):
                    smile((0.051, -0.756, 2.067), 0.171)
                    for t in sides:
                        ell(
                            (0.336 * t + 0.021, -0.673, 2.016),
                            (0.133, 0.057, 0.084),
                            coral,
                        )
                        stick(
                            (0.107 * t, -0.253, 2.461),
                            (0.244 * t, 0, 2.907),
                            0.038,
                            orange,
                        )
                        ell((0.244 * t, 0, 2.907), 0.101, ivory)
            motion("Bloom", "z", [-19, 19])


def lp(p, r, c):
    with at(p, scale=r):
        cyl(O, 1, 0.056, ink, n=32)
        cyl((0, 0, 0.028), 0.314, 0.023, c)
        for j in range(4):
            ring((0, 0, 0.026), 0.429 + 0.132 * j, 0.009, slate, n=24, k=4)
        cyl((0, 0, 0.044), 0.046, 0.056, chrome, n=10)


def machine_feet(w, l):
    for t in sides:
        for u in sides:
            cyl((t * w, u * l, 0.063), 0.101, 0.137, rubber, n=10)
            cyl((t * w, u * l, 0.123), 0.112, 0.076, chrome, n=10)


@group(
    "lounge",
    "rally_beanbag race_rocker parcel_jackpot moon_diner_jukebox orchard_soda pixel_pass alley_toss vinyl_console cloud_projector reef_table",
)
def lounge(i, name):
    note(display="floor")
    with at(
        scale=[0.32, 0.281, 0.289, 0.469, 0.591, 0.531, 0.453, 0.341, 0.237, 0.391][i]
    ):
        if i == 0:
            lathe(
                O,
                [
                    (0.832, 0),
                    (1.372, 0.061),
                    (1.536, 0.244),
                    (1.578, 0.609),
                    (1.498, 1.028),
                    (1.286, 1.181),
                    (0.877, 1.141),
                    (0.737, 0.701),
                ],
                rubber,
                28,
            )
            ell(
                (0, 0.513, 1.361),
                (1.258, 0.927, 1.081),
                cherry,
                (-0.354, 0.071, -0.104),
                n=16,
                q=0.747,
            )
            ell((0, -0.114, 1.103), (1.167, 1.131, 0.447), red, q=0.779, n=16)
            for a in row(5, 0.327):
                ell(
                    (a, -0.212 + 0.151 * abs(a), 1.888 - 0.154 * a * a),
                    (0.086, 0.139, 0.093),
                    wine,
                )
            for j in range(26):
                with at(rot=(0, 0, j * T / 26)):
                    for t in sides:
                        box(
                            (0, 1.559, 0.604 + 0.161 * t),
                            (0.143, 0.096, 0.391),
                            tire,
                            0.027,
                            (0, 0.387 * t, 0),
                        )
            if detail("Sidewall piping, valve stem and folded cushions"):
                ring((0, 0, 1.107), 1.353, 0.042, white, n=28, k=6)
                for x in row(5, 0.332):
                    ell(
                        (x, -0.67, 1.491 - 0.087 * x * x), (0.091, 0.128, 0.049), cherry
                    )
                with at((1.409, -0.251, 1.096), (0, 0.562, 0)):
                    cyl(O, 0.043, 0.197, gun)
                    cyl((0, 0, 0.106), 0.059, 0.081, brass)
        elif i == 1:
            for t in sides:
                curl(
                    [
                        (t * 1.049, -1.886, 0.429),
                        (t * 1.049, -1.069, -0.136),
                        (t * 1.049, 1.093, -0.137),
                        (t * 1.049, 1.869, 0.43),
                    ],
                    0.124,
                    wood,
                )
                for u in sides:
                    stick(
                        (t * 1.048, u * 0.923, 0.139),
                        (t * 0.914, u * 0.743, 0.943),
                        0.111,
                        steel,
                    )
                box((0, 0.921 * t, 0.154), (2.131, 0.134, 0.136), bark)
            box((0, -0.019, 1.109), (2.288, 2.541, 0.657), navy, 0.289, k=3)
            box((0, -0.114, 1.392), (1.673, 2.347, 0.484), sky, 0.212, k=2)
            with at((0, 0.962, 1.103), (-0.169, 0, 0)):
                box((0, 0, 1.149), (2.207, 0.831, 2.812), navy, 0.387, k=3)
                box((0, -0.279, 1.168), (1.328, 0.618, 2.311), sky, 0.291, k=2)
                box((0, -0.027, 2.683), (1.491, 0.841, 0.831), navy, 0.339, k=2)
                for t in sides:
                    box(
                        (t * 0.598, -0.534, 1.301),
                        (0.213, 0.131, 1.783),
                        cream,
                        0.064,
                        rot=(0, t * -0.063, 0),
                    )
                    box((t * 0.454, -0.397, 1.986), (0.38, 0.361, 0.293), iron)
                if detail("Seat channels, harness guides and hand-stitched headrest"):
                    for z in row(4, 0.263):
                        box((0, -0.597, 1.116 + z), (0.937, 0.088, 0.077), blue)
                    star((0, -0.471, 2.716), 0.311, cream, 0.093)
                    for t in sides:
                        box(
                            (t * 0.998, -1.234, 0.524),
                            (0.477, 1.793, 0.577),
                            navy,
                            0.216,
                            k=2,
                        )
                        for y in (-0.687, -1.667):
                            cyl((t * 0.982, y, 0.026), 0.081, 0.662, chrome)
        elif i == 2:
            machine_feet(1.029, 0.713)
            box((0, 0, 1.826), (2.627, 1.917, 3.483), red, 0.242, k=2)
            box((0, -0.327, 2.918), (2.867, 1.697, 1.546), wine, 0.219, k=2)
            box((0, -1.146, 2.97), (2.596, 0.261, 1.242), gold, 0.122, k=2)
            for j, x in enumerate(row(3, 0.794)):
                with part("Drum" + str(j), (x, -1.044, 2.967)):
                    cyl((x, -1.044, 2.967), 0.561, 0.729, white, X, n=20)
                    for k in range(3):
                        with at((x, -1.044, 2.967), (T * k / 3, 0, 0)):
                            box((0, -0.527, 0), 0.404, oak, 0.034)
                            box((0, -0.547, 0), (0.094, 0.417, 0.422), red)
                    motion("Drum" + str(j), "x")
            box((0, -1.161, 1.746), (2.858, 0.973, 0.396), gold, 0.143)
            for j, x in enumerate(row(3, 0.574)):
                cyl((x, -1.469, 2.014), 0.183, 0.141, [red, teal, red][j])
            box((0, -0.983, 0.81), (2.018, 0.129, 0.719), ink)
            box((0, -1.188, 0.494), (2.199, 0.511, 0.213), chrome)
            disk((1.397, -0.292, 1.991), 0.363, 0.487, iron, X)
            with part("Lever", (1.631, -0.298, 1.998)):
                stick((1.636, -0.299, 2.001), (1.723, -0.654, 3.518), 0.093, chrome)
                ell((1.728, -0.656, 3.536), 0.276, red)
            motion("Lever", "x", [0, 68])
            if detail("Marquee bulbs, delivery insignia and loose coin pile"):
                disk((0, -0.336, 3.761), 0.937, 0.538, gilt)
                disk((0, -0.625, 3.758), 0.794, 0.1, teal)
                mini_truck((0, -0.79, 4.027), 1.106, ivory)
                for j in range(9):
                    a = 0.249 + j * 0.336
                    ell((0.864 * cos(a), -0.61, 3.759 + 0.861 * sin(a)), 0.081, lamp)
                for j in range(4):
                    cyl(
                        (-0.287 + 0.014 * j, -1.196, 0.635 + j * 0.074),
                        0.236,
                        0.076,
                        brass,
                    )
        elif i == 3:
            box((0, 0, 1.116), (2.409, 1.233, 2.141), wood, 0.161, k=2)
            disk((0, 0, 2.089), 1.207, 1.218, wood, n=28)
            box((0, 0, 0.163), (2.622, 1.393, 0.338), pine, 0.136)
            disk((0, -0.622, 2.114), 1.055, 0.124, navy, n=24)
            for r, c in [(1.11, gold), (0.899, lamp), (0.736, cherry)]:
                arc((0, -0.711, 2.101), r, 0.087, c, 0, P, n=20)
                for t in sides:
                    cyl((r * t, -0.7, 1.223), 0.091, 1.811, c)
            disk((0, -0.712, 2.097), 0.617, 0.096, ink)
            disk((0, -0.779, 2.101), 0.218, 0.064, red)
            box((0, -0.712, 1.111), (1.352, 0.208, 1.347), pine)
            box((0, -0.804, 1.801), (1.942, 0.623, 0.466), teal, 0.141)
            if detail("Chrome speaker lattice, record hub, lit arch and selector tabs"):
                disk((0, -0.839, 2.099), 0.057, 0.104, chrome)
                for j, x in enumerate(row(13, 0.121)):
                    box(
                        (x, -1.107, 1.823),
                        (0.11, 0.104, 0.257),
                        ivory if j % 3 else red,
                    )
                for j in range(6):
                    for t in sides:
                        a = (j - 2.5) * 0.333
                        stick(
                            (
                                t * max(-0.562, -0.562 + a),
                                -0.832,
                                0.975 + max(-0.562, -0.562 - a),
                            ),
                            (
                                t * min(0.562, 0.562 + a),
                                -0.832,
                                0.975 + min(0.562, 0.562 - a),
                            ),
                            0.032,
                            brass,
                        )
                for t in sides:
                    for z in (0.501, 1.496, 2.122):
                        box((0.914 * t, -0.747, z), (0.551, 0.323, 0.104), chrome)
                star((0, -0.886, 1.041), 0.344, gold)
        elif i == 4:
            machine_feet(0.671, 0.493)
            box((0, 0, 1.546), (1.747, 1.186, 2.928), mint, 0.157, k=2)
            box((0, -0.582, 1.623), (1.607, 0.196, 2.602), cream, 0.096)
            box((0, -0.682, 2.566), (1.533, 0.128, 0.477), pine, 0.063)
            for x in row(4, 0.321):
                fruit((x, -0.754, 2.58), 0.129, orange, True)
            box((-0.226, -0.703, 1.615), (0.984, 0.16, 1.272), teal)
            for j in range(2):
                box((-0.226, -0.816, 1.05 + 0.616 * j), (1.016, 0.434, 0.09), chrome)
                for k, x in enumerate(row(4, 0.226)):
                    bottle(
                        (x - 0.223, -0.87, 1.093 + 0.617 * j),
                        0.094,
                        0.537,
                        [green, red, orange, pine][k],
                        cream,
                        label=False,
                    )
            box((-0.237, -1.031, 1.609), (1.019, 0.026, 1.276), "T86effe")
            coin_slot((0.522, -0.701, 1.799), 0.837)
            box((-0.076, -0.696, 0.647), (1.247, 0.121, 0.323), ink)
            if detail("Bottle guard rails, soda buttons, fruit logo and delivery flap"):
                for j in range(2):
                    box(
                        (-0.227, -0.976, 1.288 + 0.609 * j),
                        (0.998, 0.074, 0.077),
                        cream,
                    )
                for j in range(3):
                    disk(
                        (0.521, -0.702, 1.421 - j * 0.169),
                        0.061,
                        0.11,
                        [red, gold, green][j],
                    )
                box(
                    (-0.079, -0.774, 0.728),
                    (1.172, 0.196, 0.124),
                    gun,
                    rot=(0.286, 0, 0),
                )
                for t in sides:
                    for z in row(4, 0.086):
                        box((0.874 * t, 0.177, 0.611 + z), (0.037, 0.476, 0.051), pine)
        elif i == 5:
            machine_feet(0.553, 0.527)
            box((0, 0.046, 1.62), (1.39, 1.229, 3.084), indigo, 0.061)
            for t in sides:
                with at((0.713 * t, 0, 0), (0, 0, P / 2)):
                    poly(
                        [
                            (-0.972, 0.097),
                            (0.721, 0.097),
                            (0.721, 3.376),
                            (-0.537, 3.41),
                            (-0.836, 3.002),
                            (-0.631, 2.779),
                            (-0.774, 2.11),
                            (-1.014, 2.08),
                            (-1.203, 1.881),
                            (-1.207, 1.634),
                            (-0.738, 1.491),
                        ],
                        0,
                        0.147,
                        purple,
                        F,
                    )
                    bolt_strike((-0.134, 0, 1.296), 0.749, gold)
                    disk((-0.127, -t * 0.087, 1.059), 0.477, 0.091, navy)
                    bolt_strike((-0.174, -t * 0.139, 1.051), 0.426, lemon)
            with at((0, -0.648, 2.44), (-0.166, 0, 0)):
                box(O, (1.334, 0.191, 0.974), ink, 0.091)
                box((0, -0.133, 0), (1.161, 0.121, 0.816), navy, 0.053, k=2)
                rocket((0, -0.224, -0.294), 0.521, orange)
                for x, z in [
                    (-0.387, 0.176),
                    (0.269, -0.099),
                    (0.32, 0.211),
                    (-0.234, -0.173),
                ]:
                    star((x, -0.211, z), 0.064, white, 0.056)
            box((0, -0.578, 3.144), (1.409, 0.48, 0.466), ink)
            box((0, -0.831, 3.144), (1.297, 0.084, 0.336), teal)
            for x in row(5, 0.216):
                star((x, -0.887, 3.15), 0.103, gold)
            with at((0, -0.874, 1.803), (0.284, 0, 0)):
                box(O, (1.414, 0.682, 0.299), rose, 0.056)
                cyl((-0.367, -0.027, 0.27), 0.049, 0.294, chrome)
                ell((-0.366, -0.021, 0.453), 0.119, red)
                for j, x in enumerate(row(3, 0.199)):
                    cyl((0.263 + x, -0.116, 0.179), 0.083, 0.096, [gold, aqua, red][j])
            coin_slot((0.189, -0.739, 0.931), 0.84)
            if detail("Moulded trim, bumper kick and heat vents"):
                box((0, -0.856, 0.227), (1.52, 0.241, 0.201), coal)
                box((0, -0.651, 0.911), (1.368, 0.16, 1.187), ink)
                for t in sides:
                    for j in range(4):
                        box(
                            (0.793 * t, 0.31, 0.426 + 0.1 * j),
                            (0.061, 0.411, 0.047),
                            ink,
                        )
        elif i == 6:
            tapered_legs(1.149, 3.762, 0.997, 0.126, bark)
            box((0, 0.117, 1.052), (1.792, 5.232, 0.447), red, 0.061)
            box((0, -0.496, 1.283), (1.443, 3.797, 0.131), honey)
            for t in sides:
                box((t * 0.833, 0.111, 1.336), (0.117, 5.179, 0.313), cream)
                box((t * 0.789, 2.536, 2.139), (0.194, 0.191, 1.878), red)
            with at((0, 1.949, 1.736), (0.738, 0, 0)):
                box(O, (1.667, 1.871, 0.183), green)
                for j in range(3):
                    ring((0, 0.177 * j, 0.149), 0.74 - 0.229 * j, 0.057, ivory, n=20)
                for t in sides:
                    ring((t * 0.527, 0.587, 0.13), 0.167, 0.041, gold, n=12, k=6)
            box((0, 2.625, 2.213), (1.827, 0.224, 1.963), red)
            for x in row(4, 0.334):
                ell((x, -1.866, 1.517), 0.169, blue)
            if detail("Ball stop, illuminated score arch and four return balls"):
                box((0, -2.034, 1.376), (1.448, 0.083, 0.14), wood)
                disk((0, 2.581, 3.124), 0.611, 0.227, red)
                star((0, 2.412, 3.228), 0.394, lemon, 0.113)
                for t in sides:
                    for j in range(4):
                        ell((t * 0.747, 2.451, 2.402 + j * 0.194), 0.076, lamp)
        elif i == 7:
            tapered_legs(2.477, 1.342, 0.757, 0.147, bark)
            box((0, 0, 1.256), (3.187, 1.983, 1.13), wood, 0.143, k=2)
            for x in row(2, 1.577):
                box((x, -0.986, 1.262), (1.346, 0.113, 0.898), cream)
                for u in row(7, 0.176):
                    box((u + x, -1.065, 1.259), (0.086, 0.091, 0.758), bark)
            with part("Deck", (-0.366, 0.019, 1.918)):
                cyl((-0.366, 0.019, 1.836), 0.859, 0.126, gun)
                lp((-0.366, 0.019, 1.916), 0.816, red)
            motion("Deck", "y")
            with part("Arm", (0.764, 0.641, 2.09)):
                cyl((0.764, 0.641, 1.977), 0.157, 0.311, chrome)
                tube(
                    [
                        (0.764, 0.641, 2.096),
                        (0.716, -0.336, 2.093),
                        (0.19, -0.512, 2.073),
                    ],
                    0.046,
                    brass,
                )
                box((0.193, -0.512, 2.011), (0.246, 0.213, 0.133), ivory)
            motion("Arm", "y", [-8, 44])
            with part("Cover", (0, 0.902, 1.802)):
                with at((0, 0.902, 1.802), (0.23, 0, 0)):
                    box((0, 0, 0.951), (3.219, 0.19, 1.919), oak)
                    box((0, -0.107, 0.958), (2.819, 0.107, 1.554), mint)
                    disk((0, -0.204, 0.99), 0.666, 0.113, navy)
                    star((0, -0.278, 1.037), 0.43, cream)
            motion("Cover", "x", [-25, 25])
            if detail("Tone dial, hinges, brass lift and balance slider"):
                for t in sides:
                    box((1.262 * t, 0.868, 1.84), (0.361, 0.247, 0.167), brass)
                cyl((1.19, -0.582, 1.907), 0.139, 0.183, iron)
                box((1.119, 0.104, 1.832), (0.117, 0.686, 0.08), choc)
                box((1.12, 0.013, 1.892), (0.239, 0.107, 0.09), chrome)
        elif i == 8:
            note(display="shelf")
            box((0, 0, 0.166), (2.722, 1.766, 0.341), bark, 0.093)
            box((-0.13, 0, 1.087), (2.176, 1.371, 1.473), mint, 0.186, k=2)
            cyl((1.16, 0, 1.249), 0.529, 0.627, gun, X)
            cyl((1.757, 0, 1.253), 0.436, 0.844, chrome, X)
            disk((2.177, 0, 1.253), 0.485, 0.206, iron, X)
            disk((2.292, 0, 1.254), 0.341, 0.117, pane, X)
            socket("Beam", (2.341, 0, 1.253))
            for j, t in enumerate(sides):
                p = (t * 1.016, -0.221, 2.573)
                beam((0, 0, 1.673), p, 0.187, iron)
                with part("Spool" + str(j), p):
                    disk(p, 0.903, 0.503, ink, n=24)
                    for u in sides:
                        disk((p[0], p[1] + u * 0.239, p[2]), 0.986, 0.081, steel, n=24)
                        for a, b in circle(5):
                            disk(
                                (p[0] + a * 0.573, p[1] + u * 0.281, p[2] + b * 0.573),
                                0.216,
                                0.053,
                                iron,
                                n=10,
                            )
                    disk((p[0], -0.547, p[2]), 0.236, 0.151, gold)
                motion("Spool" + str(j), "z")
            if detail("Belt, grille slats, take-up shaft and focus dial"):
                for j in range(6):
                    box(
                        (-0.704, -0.706, 0.779 + j * 0.126), (0.519, 0.067, 0.049), pine
                    )
                disk((0.297, -0.717, 1.094), 0.299, 0.19, ivory)
                bolt((0.297, -0.844, 1.094), 0.134, F, gun)
                stick((-1.016, -0.221, 3.471), (1.016, -0.221, 3.471), 0.048, bark)
        else:
            box((0, 0, 0.157), (3.172, 1.797, 0.289), wood, 0.126, k=2)
            box((0, 0, 0.342), (3.049, 1.688, 0.133), sand)
            box((0, 0, 0.692), (3.019, 1.661, 0.856), "T70dfeb")
            box((0, 0, 1.147), (3.381, 2.003, 0.123), "Tbaedfa", 0.053, k=2)
            for t in sides:
                for u in sides:
                    cyl((t * 1.437, u * 0.743, 0.689), 0.084, 0.821, brass)
                box((t * 1.50, 0, 1.069), (0.15, 1.764, 0.111), teal)
                box((0, t * 0.837, 1.073), (3.117, 0.134, 0.111), teal)
                goldfish(
                    (0.554 * t, -0.212 * t, 0.741),
                    0.407 if t > 0 else 0.369,
                    0 if t > 0 else P,
                )
            if detail("Polished glass corners, waterline, pebble bed and fan coral"):
                box((0, 0, 1.009), (2.926, 1.616, 0.051), "T43c5cb")
                for j in range(21):
                    a = j * 2.391
                    ell(
                        (1.041 * cos(a), 0.561 * sin(a), 0.421),
                        (0.177, 0.114, 0.088),
                        [cream, stone, honey][j % 3],
                        n=8,
                    )
                for t in sides:
                    for j in range(5):
                        blade(
                            (t * 1.127, 0.23, 0.392),
                            (0.274 * cos(j * 2), 0.231 * sin(j * 2), 0.527 - 0.039 * j),
                            0.073,
                            [green, leaf][j % 2],
                        )
