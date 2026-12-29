"""Player garage. All wheels pivot about local X. Tow points are named empties."""

from motors import *


def mud(x, y, z, s, count=11):
    for j in range(count):
        r = rng().uniform(0.012, 0.055)
        ell(
            (s * x, y + rng().uniform(-0.34, 0.34), z + rng().uniform(-0.042, 0.116)),
            (0.007, r * 1.24, r * 0.81),
            rng().choice([wood, oak, "ac7960"]),
            n=8,
        )


def compact(i, name):
    c = [sky, coral, mint, red, ivory, aqua, green][i]
    age = i in (0, 3)
    tw = 0.238
    r = 0.375
    if i == 1:
        running(1.29, [0.92], 0.32, 0.215, "road", cream)
        with part("Wheel_Fork", (0, -1.175, 0.32)), at((0, -1.175, 0.32)):
            wheel(0.32, 0.192, steel)
            for s in sides:
                stick((s * 0.118, 0, 0), (s * 0.118, 0.095, 0.61), 0.04, iron)
            box((0, 0, 0.37), (0.339, 0.491, 0.09), c, 0.043, k=2)
        box((0, 0, 0.504), (0.95, 2.72, 0.196), iron, 0.051)
        cab(1.187, -1.196, -0.002, 0.61, 1.299, c, cream)
        box((0, -1.254, 0.894), (1.03, 0.211, 0.382), c, 0.10, k=3)
        lamps(0.72, -1.356, 1.005, 0.093)
        wood_bed(1.485, 0, 1.65, 0.812, c)
        for s in sides:
            arch((s * 0.64, 0.92, 0.32), 0.32, 0.32, c)
            tail_light((s * 0.54, 1.65, 0.682))
        if detail(
            "Fork fairing, split handlebar, delivery pennant and twin-horn badge"
        ):
            cyl((0, -1.367, 0.876), 0.119, 0.071, ivory, Y)
            star((0, -1.411, 0.876), 0.105, red)
            stick((0.58, 1.48, 0.94), (0.58, 1.48, 2.06), 0.016, chrome)
            with at((0.58, 1.48, 1.93), (0, 0, 1.57)):
                poly([(0, -0.112), (0.38, 0), (0, 0.112)], 0, 0.02, gold, F)
            for s in sides:
                stick((0, -1.04, 1.144), (s * 0.36, -0.86, 1.33), 0.029, gun)
                stick((s * 0.24, -0.92, 1.26), (s * 0.36, -0.86, 1.33), 0.039, rubber)
        socket("Hitch", (0, 1.79, 0.467))
        return
    if i in (2, 4):
        r = 0.305 if i == 2 else 0.376
        w = 1.56 if i == 2 else 1.886
        end = 1.954 if i == 2 else 2.49
        running(w - 0.216, [-1.03, end - 0.725], r, 0.224, "road", ivory)
        box((0, 0.317, 0.521), (w * 0.84, 2 * end - 0.81, 0.27), iron, 0.062)
        cab(w, -1.653, -0.138, 0.602, 1.466, c, ivory, False)
        box((0, -1.632, 0.777), (w, 0.212, 0.618), c, 0.098, k=2)
        grille(0.76, -1.748, 0.781, 0.337, False, 3)
        lamps(w * 0.758, -1.764, 0.925, 0.112, style="slit")
        box((0, -1.733, 0.517), (w + 0.019, 0.181, 0.179), slate, 0.059)
        if i == 2:
            wood_bed(1.614, -0.109, end, 0.764, c, height=0.283)
        else:
            box((0, 1.208, 1.338), (w * 0.999, 2.721, 1.697), c, 0.177, k=3)
            for s in sides:
                box((s * w * 0.5, 1.24, 1.389), (0.024, 2.10, 0.297), teal, 0.011)
                with part(
                    "Door_" + ("L" if s == -1 else "R"), (s * 0.851, 2.569, 1.27)
                ):
                    box((s * 0.426, 2.56, 1.32), (0.838, 0.073, 1.359), sand, 0.035)
                    box((s * 0.426, 2.586, 1.32), (0.804, 0.062, 1.322), c, 0.029)
                    box((s * 0.426, 2.612, 1.636), (0.666, 0.045, 0.51), pane, 0.021)
                    box((s * 0.11, 2.673, 1.244), (0.05, 0.061, 0.218), chrome, 0.021)
            socket("Roof", (0, 1.19, 2.194))
        for s in sides:
            for a in (-1.03, end - 0.725):
                arch((s * (w * 0.5 - 0.086), a, r), r, 0.31, c)
            tail_light((s * w * 0.41, end + 0.031, 0.616))
        if detail(
            "Service mirrors, illuminated cab visor and cab-over mud flaps"
            if i == 2
            else "Dispatch insignia, rain gutters and tubular roof carrier"
        ):
            if i == 2:
                for s in sides:
                    box(
                        (s * 0.648, end - 0.342, 0.346),
                        (0.276, 0.041, 0.36),
                        rubber,
                        0.016,
                    )
                    box(
                        (s * 0.553, -1.644, 2.026), (0.151, 0.079, 0.088), orange, 0.036
                    )
                box((0, -1.629, 2.033), (1.481, 0.22, 0.055), white, 0.024)
            else:
                for s in sides:
                    cyl((s * (w * 0.5 + 0.024), 1.29, 1.389), 0.308, 0.038, teal, X)
                    star((s * (w * 0.5 + 0.045), 1.29, 1.389), 0.237, ivory, axis=X)
                    box(
                        (s * (w * 0.5 - 0.062), 1.17, 2.093),
                        (0.092, 2.585, 0.067),
                        chrome,
                    )
                    stick(
                        (s * 0.674, 0.045, 2.299), (s * 0.674, 2.38, 2.299), 0.037, gun
                    )
                for y in (0.187, 0.933, 1.706, 2.275):
                    box((0, y, 2.271), (1.565, 0.086, 0.067), steel)
                    for s in sides:
                        box((s * 0.681, y, 2.214), (0.093, 0.111, 0.163), iron)
        socket("Hitch", (0, end + 0.151, 0.445))
        return
    # Short-nose vintage workhorse
    w = 1.79
    end = 2.073 if i != 5 else 2.649
    if i == 6:
        r = 0.61
        tw = 0.492
        w = 2.09
    track = w - 0.104
    y2 = end - 0.814
    running(
        track,
        [-1.304, y2],
        r,
        tw,
        "mud" if i == 6 else "vintage" if i == 3 else "road",
        cream if i != 6 else orange,
    )
    lift = 0.704 if i == 6 else 0
    with at((0, 0, lift)):
        box((0, (end - 2.05) * 0.5, 0.558), (w * 0.78, end + 1.936, 0.236), iron, 0.059)
        for s in sides:
            box((s * 0.58, 0.013, 0.486), (0.11, 3.93, 0.147), gun, 0.029)
        cab(
            1.754,
            -1.212,
            0.123,
            0.569,
            1.452,
            c,
            ivory if i in (3, 5) else c,
            beacon=orange if i == 5 else None,
        )
        box((0, -1.547, 0.889), (1.687, 1.074, 0.771), c, 0.228, k=3)
        box((0, -1.579, 1.23), (1.332, 0.977, 0.15), tone(c, 1.027), 0.071, k=3)
        grille(0.931, -2.078, 0.919, 0.499)
        lamps(1.308, -2.001, 1.002, 0.121)
        box(
            (0, -2.14, 0.564),
            (1.818, 0.211, 0.184),
            cream if age else chrome,
            0.083,
            k=3,
        )
        for s in sides:
            box((s * 0.706, -2.115, 0.57), (0.142, 0.244, 0.226), gun, 0.049, k=2)
            box((s * 0.79, -1.62, 0.793), (0.34, 0.775, 0.357), c, 0.131, k=2)
        if i == 3:
            wood_bed(w, 0.171, end, 0.839, wood, rails=False)
            for s in sides:
                for y in (0.245, 1.058, 1.929):
                    box((s * 0.839, y, 1.227), (0.096, 0.098, 0.874), bark)
                for z in (0.98, 1.224, 1.468):
                    box((s * 0.785, 1.113, z), (0.067, 1.834, 0.168), oak)
        else:
            wood_bed(w, 0.148, end, 0.85, c, rails=i != 5, height=0.352)
        box((0, end + 0.002, 0.551), (w * 0.96, 0.176, 0.113), iron, 0.04)
        for s in sides:
            tail_light((s * (w * 0.5 - 0.165), end + 0.02, 0.804))
        plate((0, end + 0.114, 0.57))
        cyl((0.56, end - 0.319, 0.429), 0.07, 1.07, chrome, Y)
        cyl((0.56, end + 0.225, 0.429), 0.052, 0.01, ink, Y, 0)
        socket("Hitch", (0, end + 0.18, 0.389))
        socket("Roof", (0, -0.535, 2.068))
        if i != 6:
            for y in (-1.304, y2):
                for s in sides:
                    with at((s * track * 0.5, y, r), scale=(s, 1, 1)):
                        arch(O, r, 0.349, c)
        if detail(
            [
                "Fender mud, handholds, tie-down hooks and grille badge",
                "",
                "",
                "Farm stake fasteners and timber tail rack",
                "",
                "Flush deck rollers and folding side reflectors",
                "Frame gussets, skid plate and four long-travel springs",
            ][i]
        ):
            for s in sides:
                for y in (-1.304, y2):
                    box(
                        (s * track * 0.5, y + 0.461, 0.342),
                        (0.235, 0.033, 0.275),
                        rubber,
                        0.014,
                    )
                if i == 0:
                    mud(0.9, -0.573, 0.619, s)
                    mud(0.899, 0.741, 0.769, s)
                    for j in range(13):
                        x = rng().uniform(-0.711, 0.711)
                        ell(
                            (x, end + 0.035, rng().uniform(0.86, 0.996)),
                            (0.033, 0.009, 0.021),
                            rng().choice([wood, oak]),
                            n=8,
                        )
                    box(
                        (s * 0.691, end + 0.127, 0.511),
                        (0.085, 0.068, 0.187),
                        chrome,
                        0.024,
                    )
                    ring((s * 0.691, end + 0.151, 0.446), 0.069, 0.014, steel, Y, 12)
                if i == 3:
                    for y in (0.245, 1.058, 1.929):
                        studs((s * 0.89, y, 0.98), (s * 0.89, y, 1.468), 3, 0.023, X)
                if i == 5:
                    for y in row(6, 0.374):
                        cyl((s * 0.773, 1.38 + y, 0.846), 0.055, 0.178, steel, X)
                        box((s * 0.903, 1.38 + y, 0.744), (0.035, 0.157, 0.056), orange)
            if i == 3:
                for z in (1, 1.22, 1.44):
                    box((0, 1.984, z), (1.758, 0.09, 0.178), honey)
            if i == 6:
                for x in sides:
                    for y in (-1.304, y2):
                        shock(
                            (x * 0.83, y, -0.179), (x * 0.52, y, 0.595), 0.098, orange
                        )
                        beam((x * 0.91, y, -0.118), (0, y, 0.39), 0.107, gun)
                box(
                    (0, -1.699, 0.316),
                    (1.259, 0.706, 0.118),
                    steel,
                    0.036,
                    (0.23, 0, 0),
                )
            cyl((0, -1.885, 1.319), 0.056, 0.119, brass, Y)
    note(drive="rear" if i != 6 else "4x4", wheel_radius=r)


GROUPS = [
    (
        "light_duty",
        "bluebell_pickup three_wheel_post kei_flatdeck orchard_stake_truck parcel_van long_flatbed bog_monster",
        compact,
    )
]


def tractor():
    r = 0.754
    running(1.748, [0.693], r, 0.406, "farm", cream)
    for s in sides:
        with part(
            "Steer_" + str(s).replace("-1", "L").replace("1", "R"),
            (s * 0.739, -1.312, 0.441),
        ), at((s * 0.739, -1.312, 0.441), scale=(s, 1, 1)):
            wheel(0.441, 0.235, cream, "mud")
        with at((s * 0.884, 0.693, r), scale=(s, 1, 1)):
            arch(O, r, 0.489, green, 0.086, 2.599)
        box((s * 0.566, -0.181, 0.614), (0.33, 0.412, 0.101), steel)
    box((0, -0.415, 0.724), (0.879, 2.941, 0.527), iron)
    box((0, -1.039, 1.131), (1.05, 1.70, 0.779), green, 0.161, k=3)
    grille(0.686, -1.872, 1.179, 0.53, bars=6)
    lamps(1.15, -1.767, 1.312, 0.119)
    box((0, -1.997, 0.698), (0.875, 0.331, 0.352), gun, 0.052)
    for s in sides:
        stick((s * 0.40, 0.88, 1.075), (s * 0.40, 0.88, 2.223), 0.052, iron)
        tail_light((s * 0.922, 1.433, 1.184))
    box((0, 0.443, 2.246), (1.567, 1.367, 0.14), ivory, 0.062, k=2)
    box((0, 0.485, 1.175), (0.657, 0.669, 0.177), choc, 0.082)
    box((0, 0.80, 1.381), (0.664, 0.17, 0.515), choc, 0.075)
    stick((0, -0.272, 1.179), (0, -0.124, 1.579), 0.046, gun)
    ring((0, -0.124, 1.579), 0.26, 0.027, rubber, (0, 0.5, 1))
    stack((0.32, -0.78, 1.2), 1.27)
    if detail("Engine louvers, exhaust bell, counterweight ribs and drawbar pin"):
        for x in row(6, 0.125):
            box((x, -2.161, 0.697), (0.071, 0.091, 0.297), iron)
        for s in sides:
            for y in row(8, 0.099):
                box(
                    (s * 0.526, -1.161 + y, 1.176),
                    (0.036, 0.041, 0.31),
                    pine,
                    0.013,
                    (-0.21, 0, 0),
                )
        box((0, 1.331, 0.599), (0.47, 0.689, 0.114), iron)
        cyl((0, 1.606, 0.677), 0.075, 0.23, steel)
    socket("Hitch", (0, 1.606, 0.696))


def heavy(i, name):
    if i == 0:
        return tractor()
    c = [green, teal, gold, coral, red, blue, ice][i]
    ax = [-1.778, 1.142, 2.186] if i in (1, 3, 4, 5) else [-1.831, 1.63]
    nose = -2.934
    w = 2.315
    end = [0, 2.938, 2.595, 3.184, 3.786, 2.91, 3.106][i]
    r = 0.513
    running(
        2.019,
        ax,
        r,
        0.369,
        "mud" if i == 1 else "road",
        ivory if i in (1, 4) else steel,
    )
    box((0, (end + nose) / 2, 0.737), (1.696, end - nose, 0.351), iron)
    cab(
        w,
        nose + 0.076,
        -0.798,
        0.839,
        1.995,
        c,
        ivory if i in (2, 3, 6) else c,
        vintage=False,
        beacon=orange if i in (2, 3) else None,
    )
    box((0, nose + 0.1, 1.227), (w, 0.439, 0.715), c, 0.131, k=2)
    grille(1.175, nose - 0.112, 1.249, 0.592, False, 5)
    box((0, nose - 0.163, 0.76), (w + 0.096, 0.336, 0.388), gun, 0.081, k=2)
    lamps(1.894, nose - 0.325, 0.761, 0.153, style="square")
    for s in sides:
        for y in ax:
            with at((s * 1.012, y, r), scale=(s, 1, 1)):
                arch(O, r, 0.425, iron)
        box((s * 0.951, -0.573, 0.704), (0.349, 0.907, 0.441), steel, 0.098)
        if i != 6:
            stack((s * 0.901, -0.631, 0.882), 2.339)
        tail_light((s * 0.764, end, 0.716))
    if i == 1:
        wood_bed(2.308, -0.426, end, 1.179, teal, height=0.494)
        for y in row(4, 0.967):
            tube(
                [
                    (-1.107, y + 1.21, 1.54),
                    (-1.107, y + 1.21, 2.46),
                    (-0.914, y + 1.21, 2.662),
                    (0.914, y + 1.21, 2.662),
                    (1.107, y + 1.21, 2.46),
                    (1.107, y + 1.21, 1.54),
                ],
                0.061,
                cream,
            )
    if i in (2, 3):
        box((0, (end - 0.49) * 0.5, 1.086), (2.248, end + 0.49, 0.273), c)
        hoist((0, 0.001 if i == 2 else 0.424, 1.218), 2.415 if i == 2 else 2.658, c)
        if i == 2:
            for s in sides:
                box((s * 0.912, 0.672, 1.439), (0.392, 2.149, 0.527), gold, 0.072)
                box((s * 0.915, 0.74, 1.716), (0.381, 2.055, 0.052), gun)
        else:
            for s in sides:
                for y in (-0.297, 2.918):
                    box((s * 1.079, y, 1.014), (0.651, 0.31, 0.243), iron)
                    cyl((s * 1.316, y, 0.92), 0.123, 0.713, steel)
                    cyl((s * 1.316, y, 0.567), 0.238, 0.105, iron)
    if i == 4:
        wood_bed(2.13, -0.422, end, 1.216, gun, rails=False)
        for y in (0, 1.65, 3.381):
            box((0, y, 1.264), (2.397, 0.116, 0.15), iron)
            for s in sides:
                box(
                    (s * 1.119, y, 2.026),
                    (0.134, 0.136, 1.745),
                    gold,
                    0.025,
                    (0, 0.064 * s, 0),
                )
    if i == 5:
        box((0, -0.389, 1.975), (2.15, 0.681, 2.101), blue, 0.145, k=2)
        box((0, -1.295, 2.989), (2.23, 2.219, 0.62), blue, 0.247, k=3)
        cyl((0, 1.644, 1.143), 0.639, 0.201, gun, b=0.045)
        box((0, 1.974, 1.235), (0.138, 0.824, 0.048), ink)
        socket("FifthWheel", (0, 1.644, 1.266))
    if i == 6:
        box((0, 1.241, 2.284), (2.365, 3.871, 2.39), white, 0.091, k=2)
        for s in sides:
            box((s * 1.182, 1.225, 1.613), (0.026, 3.81, 0.314), aqua)
            with part(
                "ColdDoor_" + ("L" if s < 0 else "R"), (s * 1.127, end + 0.098, 2.19)
            ):
                box((s * 0.572, end + 0.094, 2.302), (1.137, 0.081, 2.23), ice, 0.033)
                cyl((s * 0.205, end + 0.163, 2.302), 0.033, 2.21, steel)
        box((0, -0.833, 3.216), (1.439, 0.578, 0.555), white, 0.08)
        for s in sides:
            disk((s * 0.311, -1.134, 3.205), 0.223, 0.082, iron)
    if detail(
        [
            "",
            "Spotlight rail, roof duffels and recovery winch",
            "Warning chevrons, paired roof strobes and lowered tow shoe",
            "Striped outrigger feet, valve bank and steel cable guards",
            "Chocks, bolster fasteners and stake collars",
            "Twin air tanks, fairing marker bulbs and fifth-wheel latch",
            "Evaporator fans, rear hinges and raised snowflake seals",
        ][i]
    ):
        for s in sides:
            for y in (-0.91, -0.28):
                box((s * 1.127, y, 0.689), (0.055, 0.073, 0.443), iron)
            for y in ax:
                box((s * 1.018, y + 0.579, 0.397), (0.39, 0.082, 0.569), rubber)
            if i == 1:
                box((s * 0.568, -1.517, 3.027), (0.982, 0.879, 0.325), bark, 0.146, k=2)
                for u in sides:
                    box(
                        (s * 0.568 + u * 0.235, -1.517, 3.032),
                        (0.063, 0.892, 0.336),
                        sand,
                        0.029,
                    )
            if i == 2:
                box((s * 0.805, -1.497, 2.976), (0.318, 0.222, 0.158), orange)
                box((s * 0.682, end + 0.166, 0.512), (0.836, 0.469, 0.134), gold)
                stripes((s * 0.902, -0.412, 1.446), 0.38, 0.223, ink, 2)
            if i == 3:
                for y in (-0.297, 2.918):
                    ring((s * 1.316, y, 0.661), 0.143, 0.041, red)
                for y in row(4, 0.195):
                    stick(
                        (s * 0.945, y + 0.655, 1.194),
                        (s * 0.908, y + 0.699, 1.509),
                        0.033,
                        gun,
                    )
            if i == 4:
                for y in (0, 1.65, 3.381):
                    box((s * 1.087, y, 1.411), (0.211, 0.221, 0.316), iron, 0.019)
                    bolt((s * 1.199, y, 1.441), 0.049, X)
                    box(
                        (s * 0.793, y, 1.392),
                        (0.329, 0.191, 0.111),
                        oak,
                        0.024,
                        (0, -s * 0.36, 0),
                    )
            if i == 5:
                cyl((s * 0.98, 0.306, 1.029), 0.17, 0.871, chrome, Y)
                box(
                    (s * 0.27, 1.91, 1.23),
                    (0.174, 0.62, 0.088),
                    iron,
                    0.026,
                    (0, 0, s * 0.366),
                )
            if i == 6:
                for z in (1.49, 2.367, 3.187):
                    box((s * 1.076, end + 0.168, z), (0.223, 0.071, 0.139), steel)
                for j in range(6):
                    a = T * j / 6
                    stick(
                        (s * 1.209, 1.201, 2.479),
                        (s * 1.209, 1.201 + 0.498 * cos(a), 2.479 + 0.498 * sin(a)),
                        0.039,
                        sky,
                    )
                    with at((s * 0.311, -1.181, 3.205), (0, a, 0)):
                        ell((0, 0, 0.122), (0.049, 0.019, 0.106), slate)
        for x in row(5, 0.319):
            box((x, nose + 0.182, 2.818), (0.176, 0.127, 0.076), lamp)
        if i == 1:
            winch((0, -3.277, 0.919))
    socket("Hitch", (0, end + 0.123, 0.604))
    note(wheel_radius=r)


GROUPS.append(
    (
        "heavy_duty",
        "hill_tractor expedition_six rescue_wrecker hydraulic_crane logging_rig highway_prime_mover frozen_freight",
        heavy,
    )
)


def utility(i, name):
    if i == 0:
        running(1.813, [-1.291, 1.332], 0.449, 0.311, "mud", ivory)
        box((0, 0, 0.71), (1.675, 4.08, 0.574), teal, 0.237, k=3)
        box((0, 0, 1.038), (1.884, 4.269, 0.266), ivory, 0.122, k=3)
        cab(1.59, -1.58, -0.089, 0.981, 1.24, aqua, ivory)
        wood_bed(1.638, 0.046, 1.949, 1.151, teal, height=0.221)
        for s in sides:
            capsule((s * 0.992, -1.881, 1.11), (s * 0.992, 1.898, 1.11), 0.192, orange)
            tail_light((s * 0.587, 2.037, 0.839))
            with part(
                "Propeller_" + ("A" if s < 0 else "B"), (s * 0.392, 2.139, 0.603)
            ), at((s * 0.392, 2.139, 0.603)):
                cyl(O, 0.112, 0.476, gun, Y)
                for j in range(3):
                    with at((0, 0.209, 0), (0, j * T / 3, 0)):
                        ell((0, 0, 0.174), (0.084, 0.04, 0.181), brass, (0, 0, 0.478))
        lamps(1.258, -2.095, 1.103, 0.121)
        if detail("Twin pontoon cinches and bow lifebuoy with colored bands"):
            for s in sides:
                for y in (-1.349, -0.593, 0.326, 1.342):
                    ring((s * 0.992, y, 1.11), 0.192, 0.029, ink, Y)
            ring((0, -1.837, 1.195), 0.244, 0.069, orange)
            for j in range(4):
                with at((0, -1.837, 1.195), (0, 0, j * P / 2)):
                    arc(O, 0.244, 0.072, ivory, -0.18, 0.18, Z, 5)
    elif i == 1:
        for s in sides:
            with part("Tread_" + ("L" if s < 0 else "R"), (s * 1.091, 0, 0.524)):
                tracks((s * 1.091, 0, 0), 4.12, 0.714, 1, red, 5)
        box((0, 0, 0.783), (1.897, 4.123, 0.584), iron)
        cab(2.014, -2.012, 0.15, 1.045, 1.636, red, ivory, beacon=orange)
        wood_bed(2.261, 0.154, 2.246, 1.188, gun)
        lamps(1.581, -2.036, 1.588, 0.132, style="oblong")
        with part("Snowblade", (0, -1.993, 0.579)):
            for s in sides:
                beam((s * 0.75, -1.89, 0.658), (s * 0.773, -2.735, 0.512), 0.14, orange)
            for j in range(3):
                box(
                    (0, -2.774 - 0.074 * (j - 1) ** 2, 0.243 + j * 0.334),
                    (3.21, 0.127, 0.373),
                    red,
                    0.044,
                    ((j - 1) * 0.386, 0, 0),
                )
            box((0, -2.965, 0.112), (3.285, 0.111, 0.154), gun)
            if detail(
                "Blade cutting-edge bolts, reinforced wings and snow depth wands"
            ):
                studs((-1.53, -3.034, 0.118), (1.53, -3.034, 0.118), 16, 0.031)
                for s in sides:
                    box((s * 1.555, -2.91, 0.588), (0.09, 0.52, 1.061), iron)
                    cyl((s * 1.559, -2.941, 1.441), 0.024, 1.121, orange)
                    ell((s * 1.559, -2.941, 1.999), 0.083, red)
    elif i in (2, 6):
        buggy = i == 2
        w = 1.59 if buggy else 1.202
        r = 0.432 if buggy else 0.249
        c = coral if buggy else mint
        running(
            w,
            [-1.105, 0.933],
            r,
            0.348 if buggy else 0.174,
            "sand" if buggy else "road",
            ivory,
        )
        box((0, -0.124, r + 0.082), (w, 2.991, 0.233), c, 0.114, k=3)
        box((0, -1.108, r + 0.318), (w, 0.734, 0.401), c, 0.151, (-0.142, 0, 0), k=3)
        lamps(w * 0.685, -1.483, r + 0.334, 0.113)
        box(
            (0, 0.208, r + 0.35),
            (w * 0.88, 0.584, 0.262),
            choc if buggy else ivory,
            0.114,
            k=2,
        )
        box(
            (0, 0.451, r + 0.62),
            (w * 0.88, 0.191, 0.714),
            choc if buggy else ivory,
            0.088,
            k=2,
        )
        stick((-0.301, -1.09, r + 0.32), (-0.301, -0.491, r + 0.846), 0.054, iron)
        ring((-0.301, -0.491, r + 0.846), 0.186, 0.023, ink, (0, 0.68, 1))
        wood_bed(w, 0.524, 1.513, r + 0.499, c, height=0.27)
        for s in sides:
            x = s * (w / 2 - 0.074)
            tube(
                [
                    (x, -1.027, r + 0.376),
                    (x, -0.673, r + 1.454),
                    (x, -0.51, r + 1.529),
                    (x, 0.444, r + 1.529),
                    (x, 0.543, r + 1.452),
                    (x, 0.67, r + 0.376),
                ],
                0.051,
                iron,
            )
        if buggy:
            for y in (-0.518, 0.358):
                stick((-0.733, y, 1.935), (0.733, y, 1.935), 0.066, iron)
            for s in sides:
                stick((s * 0.722, 0.49, 1.839), (s * 0.751, 1.393, 0.84), 0.054, iron)
        else:
            box((0, -0.051, 1.779), (1.386, 1.784, 0.119), cream, 0.058, k=3)
            box((0, -0.79, 1.338), (1.041, 0.022, 0.805), glass, 0.01, (-0.308, 0, 0))
        if detail(
            "Cage rally lamps, cross bracing, racing stripe and whip flag"
            if buggy
            else "Country club awning stripes, tee-box handles and basket"
        ):
            if buggy:
                for x in row(4, 0.294):
                    disk((x, -0.542, 2.081), 0.141, 0.191, gun)
                    disk((x, -0.632, 2.081), 0.116, 0.065, lamp)
                box(
                    (0, -1.098, r + 0.523),
                    (0.25, 0.696, 0.022),
                    ivory,
                    0.01,
                    (-0.142, 0, 0),
                )
                stick((0.666, 1.39, 1.05), (0.666, 1.594, 2.35), 0.014, gun)
                with at((0.666, 1.594, 2.226), (0, 0, 1.57)):
                    poly([(0, -0.113), (0.481, 0.014), (0, 0.116)], 0, 0.02, orange, F)
            else:
                for x in row(5, 0.242):
                    box((x, -0.05, 1.841), (0.116, 1.689, 0.013), green)
                for s in sides:
                    tube(
                        [
                            (s * 0.53, 0.31, 0.683),
                            (s * 0.53, 0.334, 0.951),
                            (s * 0.53, -0.077, 0.951),
                            (s * 0.53, -0.099, 0.645),
                        ],
                        0.027,
                        gun,
                    )
                    for y in row(5, 0.153):
                        box((s * 0.55, 1 + y, 1.119), (0.043, 0.071, 0.371), wood)
                box((0, 1, 1.325), (1.181, 0.909, 0.055), wood)
    elif i == 3:
        running(1.551, [-1.18, 1.174], 0.352, 0.242, "sport", white)
        box((0, 0, 0.547), (1.617, 3.412, 0.377), teal, 0.159, k=3)
        cab(1.704, -1.631, -0.105, 0.663, 1.496, white, mint, False)
        box((0, -1.621, 0.916), (1.618, 0.312, 0.597), mint, 0.151, k=3)
        box((0, -1.767, 1.009), (1.202, 0.081, 0.189), pine, 0.037)
        for s in sides:
            box((s * 0.409, -1.821, 1.012), (0.32, 0.034, 0.086), lamp)
        box((0, 0.868, 1.434), (1.715, 1.878, 1.486), mint, 0.179, k=3)
        with part("RollerDoor", (0, 1.822, 2.019)):
            box((0, 1.797, 1.404), (1.458, 0.071, 1.236), ivory)
            for z in row(8, 0.137):
                box((0, 1.833, 1.402 + z), (1.423, 0.023, 0.022), honey)
        if detail("Solar cells, charge hatches and electrical fleet emblem"):
            for x in row(3, 0.466):
                for y in row(5, 0.309):
                    box((x, y + 0.862, 2.187), (0.439, 0.291, 0.032), indigo)
            for s in sides:
                disk((s * 0.859, 0.829, 1.495), 0.397, 0.026, teal, X)
                with at((s * 0.884, 0.829, 1.495), (0, 0, s * P / 2)):
                    poly(
                        [
                            (-0.171, -0.321),
                            (0.195, 0.079),
                            (0.029, 0.079),
                            (0.184, 0.326),
                            (-0.157, -0.034),
                            (-0.035, -0.034),
                        ],
                        0,
                        0.013,
                        lemon,
                        F,
                    )
                box((s * 0.853, -0.498, 1.039), (0.042, 0.198, 0.197), teal, 0.018)
        socket("Charge", (0.91, -0.498, 1.04))
    elif i == 4:
        running(1.76, [-1.426, 1.317], 0.517, 0.287, "classic", brass)
        box((0, 0, 0.751), (1.718, 4.339, 0.302), wine)
        cyl((0, -1.274, 1.35), 0.633, 2.251, pine, Y, n=24)
        cyl((0, -2.434, 1.35), 0.579, 0.124, iron, Y, n=24)
        for y in (-2.356, -1.693, -0.816, -0.273):
            ring((0, y, 1.35), 0.628, 0.041, brass, Y)
        lathe(
            (0, -1.945, 1.882),
            [(0.247, 0), (0.151, 0.24), (0.162, 0.684), (0.281, 0.944), (0.307, 0.98)],
            iron,
        )
        ring((0, -1.945, 2.856), 0.301, 0.035, copper)
        cab(1.794, -0.412, 0.849, 0.904, 1.591, bark, wine)
        wood_bed(1.891, 0.922, 2.278, 1.01, wood)
        lamps(1.421, -2.032, 1.663, 0.148)
        if detail("Copper steam loop, boiler dogs and riveted cowcatcher"):
            for s in sides:
                tube(
                    [
                        (s * 0.445, -1.841, 1.564),
                        (s * 0.774, -1.84, 1.483),
                        (s * 0.774, -1.729, 1.209),
                        (s * 0.774, -0.518, 1.208),
                    ],
                    0.068,
                    copper,
                )
            for x, y in circle(12):
                bolt((x * 0.505, -2.515, 1.35 + y * 0.505), 0.039, Y, brass)
            for x in row(13, 0.139):
                beam(
                    (x, -2.166, 0.845),
                    (x, -2.657 + abs(x) * 0.293, 0.216),
                    0.084,
                    brass,
                )
            disk((0, -2.501, 1.35), 0.243, 0.129, brass)
            star((0, -2.587, 1.35), 0.2, wine)
    elif i == 5:
        running(1.186, [-0.673, 0.781], 0.309, 0.208, "slick", gun)
        box((0, 0.1, 0.463), (1.305, 2.103, 0.539), gold, 0.134, k=2)
        box((0, 0.793, 0.751), (1.369, 0.871, 0.839), gold, 0.207, k=2)
        box((0, 0.153, 0.769), (0.677, 0.622, 0.207), rubber)
        box((0, 0.357, 1.043), (0.675, 0.199, 0.676), rubber, 0.074)
        stick((0, -0.576, 0.678), (0, -0.319, 1.238), 0.052, gun)
        ring((0, -0.319, 1.238), 0.221, 0.033, rubber, (0, 0.7, 1))
        for s in sides:
            for y in (-0.656, 0.489):
                box((s * 0.576, y, 1.317), (0.083, 0.093, 1.648), iron)
            box((s * 0.451, -1.074, 1.182), (0.128, 0.161, 2.326), iron)
        box((0, -0.056, 2.157), (1.305, 1.468, 0.116), ink)
        box((0, -1.066, 2.297), (1.018, 0.169, 0.138), gun)
        with part("Lift", (0, -1.19, 0.204)):
            box((0, -1.188, 0.473), (1.284, 0.127, 0.314), gun)
            for s in sides:
                box((s * 0.396, -1.239, 0.466), (0.163, 0.136, 0.853), steel)
                box((s * 0.396, -1.891, 0.081), (0.163, 1.402, 0.075), steel)
            socket("Pallet", (0, -1.89, 0.119))
        if detail("Hydraulic rams, counterweight vents and safety cage slats"):
            for x in row(5, 0.225):
                box((x, 1.234, 0.879), (0.116, 0.062, 0.289), iron)
            for s in sides:
                cyl((s * 0.252, -1.051, 0.728), 0.069, 1.259, red)
                cyl((s * 0.252, -1.051, 1.78), 0.04, 0.892, chrome)
                for y in row(5, 0.137):
                    box((s * 0.667, y + 0.801, 0.652), (0.029, 0.062, 0.172), ink)
    elif i == 7:
        running(2.039, [-3.424, 2.633, 3.741], 0.465, 0.328, "road", steel)
        box((0, 0, 0.831), (2.281, 9.08, 0.368), iron)
        cab(2.245, -4.426, -2.477, 0.947, 1.97, red, white)
        lamps(1.778, -4.551, 1.282, 0.146, style="slit")
        grille(1.272, -4.473, 1.46, 0.536)
        wood_bed(2.404, -2.325, 4.476, 1.131, gun, False)
        for s in sides:
            with part("Ramp_" + ("L" if s < 0 else "R"), (s * 0.696, 4.51, 1.091)):
                box((s * 0.696, 4.51, 2.169), (0.657, 0.181, 2.211), gold)
                for z in row(10, 0.19):
                    box((s * 0.696, 4.619, 2.169 + z), (0.591, 0.072, 0.071), iron)
        if detail("Perforated side tie strips, recovery drum and chevron toe plates"):
            winch((0, -1.935, 1.498), 1.044, 0.244)
            for s in sides:
                for y in row(10, 0.664):
                    ring((s * 1.196, 1.036 + y, 1.041), 0.079, 0.022, chrome, X, 10)
                stripes((s * 0.69, 4.406, 3.09), 0.634, 0.286, ink, 3)
    elif i == 8:
        running(3.227, [-2.227, 2.014], 1.012, 0.888, "lug", gold)
        box((0, 0, 1.257), (3.01, 6.478, 1.197), iron)
        box((0, -2.534, 2.095), (3.679, 2.008, 0.777), gold)
        cab(1.747, -3.126, -1.482, 2.324, 1.709, orange, gold, beacon=orange)
        grille(1.959, -3.543, 2.081, 0.68, False, 6)
        lamps(3.06, -3.541, 2.174, 0.191, style="square")
        with part("Tipper", (0, 3.229, 2.263)):
            box((0, 1.237, 2.311), (3.986, 5.476, 0.357), gold)
            box((0, -1.364, 3.232), (3.872, 0.243, 1.962), gold)
            for s in sides:
                box(
                    (s * 1.926, 1.196, 3.194),
                    (0.197, 5.475, 1.837),
                    gold,
                    0.066,
                    (0, 0.14 * s, 0),
                )
            socket("Deck", (0, 1.236, 2.515))
            if detail("Dump box reinforcing fins, spill guard and edge reflectors"):
                for s in sides:
                    for y in row(6, 0.925):
                        box(
                            (s * 2.044, y + 1.196, 3.194),
                            (0.154, 0.152, 1.887),
                            orange,
                            0.031,
                            (0, 0.14 * s, 0),
                        )
                        bolt((s * 2.175, y + 1.196, 3.776), 0.064, X)
                box((0, -1.649, 4.246), (3.978, 0.897, 0.155), orange)
    elif i == 9:
        box((0, 0, 0.489), (1.825, 3.868, 0.594), indigo, 0.243, k=3)
        cab(1.712, -1.648, -0.215, 0.614, 1.198, white, aqua)
        wood_bed(1.89, -0.109, 1.866, 0.84, ice, height=0.217)
        for s in sides:
            for y in (-1.131, 1.198):
                with part(
                    "Jet_" + ("L" if s < 0 else "R") + ("1" if y < 0 else "2"),
                    (s * 1.114, y, 0.483),
                ), at((s * 1.114, y, 0.483)):
                    lathe(
                        O,
                        [
                            (0.416, -0.374),
                            (0.538, -0.236),
                            (0.541, 0.109),
                            (0.423, 0.232),
                            (0.318, 0.223),
                            (0.286, -0.30),
                        ],
                        teal,
                        24,
                        cap=False,
                        closed=True,
                    )
                    ring((0, 0, -0.286), 0.494, 0.047, "L71ffe4")
                    cyl(O, 0.301, 0.321, gun)
        box((0, -1.898, 0.574), (1.299, 0.115, 0.076), "L72fff7")
        if detail("Turbine impellers, twin dorsal fins and spectral engine strips"):
            for s in sides:
                for y in (-1.131, 1.198):
                    with at((s * 1.114, y, 0.664)):
                        for j in range(7):
                            with at(rot=(0, 0, T * j / 7)):
                                ell(
                                    (0.181, 0, 0),
                                    (0.152, 0.043, 0.023),
                                    chrome,
                                    (0.184, 0, 0.297),
                                )
                        ell(O, 0.118, orange)
                with at((s * 0.852, 1.467, 1.018), (0, 0, P / 2)):
                    poly(
                        [(-0.642, -0.128), (0.279, 0.617), (0.31, -0.079)],
                        0,
                        0.086,
                        indigo,
                        F,
                    )
                    beam((-0.642, 0, -0.121), (0.277, 0, 0.618), 0.054, "L71ffe4")
        note(ground=-0.23, hover_clearance=0.339)
        for s in sides:
            socket("Lift_" + ("L" if s < 0 else "R"), (s * 1.117, 0, 0.122))


GROUPS.append(
    (
        "specialist",
        "pontoon_amphibian alpine_snowcat dune_buggy electric_courier steam_lorry warehouse_forklift clubhouse_cart lowboy_transporter quarry_tipper vector_hover",
        utility,
    )
)
