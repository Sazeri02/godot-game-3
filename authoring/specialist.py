"""Single-purpose vehicles. Geometry, markers and movement conventions in metres."""

from haulage import *


def harbor():
    running_set(1.859, [-1.291, 1.332], 0.449, 0.311, "mud")
    # Narrow V keel between the axles and a separate rolled gunwale.
    press(
        O,
        [
            (0.244, 0.66, 3.516, 0.217, 0.144),
            (0.373, 1.052, 3.946, 0.279, 0.066),
            (0.558, 1.386, 4.109, 0.31),
            (0.919, 1.439, 4.265, 0.282),
            (0.974, 1.663, 4.298, 0.308),
        ],
        teal,
    )
    press(
        O,
        [
            (0.961, 1.602, 4.249, 0.234),
            (1.033, 1.964, 4.461, 0.251),
            (1.179, 1.971, 4.451, 0.259),
            (1.247, 1.836, 4.322, 0.287),
        ],
        ivory,
    )
    with at((0, 0.064, 0.389), scale=(0.957, 0.903, 0.936)):
        cabover(1.726, aqua, ivory, "kei")
    tail_bay(1.823, 0.079, 2.236, 1.387, teal, 0.27, False, oak)
    box((0, 2.082, 0.891), (1.551, 0.197, 0.205), petrol, 0.051)
    rear_serial((0, 2.203, 0.934), "307")
    # Orange sponsons, lashed through their rub strips with a loose safety line.
    for s, key in zip(sides, ("A", "B")):
        x = s * 1.016
        capsule((x, -1.938, 1.209), (x, 1.925, 1.209), 0.197, orange, n=16)
        for y in (-1.596, -0.764, 0.03, 0.821, 1.662):
            cyl(
                (x, y, 1.209),
                0.207,
                0.069,
                ivory if abs(y) > 1.4 else ink,
                Y,
                0.01,
                n=14,
            )
            box((1.206 * s, y, 1.248), (0.071, 0.134, 0.093), petrol, 0.025)
        line = [
            (1.246 * s, -1.596 + 0.2037 * j, 1.266 - 0.116 * sin(P * (j % 4) * 0.25))
            for j in range(17)
        ]
        tube(line, 0.024, cream, n=7)
        # Rostrum lights, navigation lamps and two stern chocks.
        disk((0.637 * s, -2.204, 1.171), 0.156, 0.214, gun, n=12)
        face_lamp((0.637 * s, -2.341, 1.171), 0.117, gun)
        box((0.746 * s, 2.135, 0.817), (0.23, 0.133, 0.224), gun, 0.041)
        with at((0.746 * s, 2.201, 0.816), scale=0.729):
            tail_light(O)
        cap = (0.61 * s, -0.637, 2.493)
        cyl(cap, 0.072, 0.053, gun)
        cyl((cap[0], cap[1], 2.566), 0.059, 0.102, cherry if s < 0 else green, b=0.019)
        box((0.867 * s, 1.651, 1.526), (0.102, 0.242, 0.082), gun)
        stick((0.885 * s, 1.497, 1.613), (0.885 * s, 1.814, 1.613), 0.022, chrome)
        for y in (1.591, 1.738):
            cyl((0.885 * s, y, 1.571), 0.023, 0.086, chrome)
        socket("Moor_" + key, (0.888 * s, 1.655, 1.612))
        # Eccentric fins turn inside a stationary, bored propeller guard.
        p = (s * 0.362, 2.319, 0.57)
        with at(p):
            lathe(
                O,
                [
                    (0.274, -0.098),
                    (0.311, -0.107),
                    (0.331, -0.087),
                    (0.324, 0.096),
                    (0.281, 0.105),
                ],
                gun,
                22,
                Y,
                False,
                True,
            )
            stick((0, -0.421, 0.021), (0, -0.142, 0.017), 0.087, iron, n=12)
            for a in (-0.647, 0.647):
                beam((0, -0.258, 0.233), (0.217 * sin(a), -0.093, 0.266), 0.052, iron)
            with part("Propeller_" + key):
                cyl(O, 0.068, 0.261, brass, Y, n=14)
                for j in range(4):
                    with at(rot=(0, j * T / 4, 0)):
                        ell(
                            (0.023, 0, 0.149),
                            (0.076, 0.024, 0.111),
                            gilt,
                            (0, 0.214, 0.471),
                            n=10,
                        )
                ell((0, 0.113, 0), (0.072, 0.079, 0.072), brass, n=10)
        motion("Propeller_" + key, "z")
    box((0, -1.825, 1.254), (0.723, 0.694, 0.038), petrol, 0.016)
    ring((0, -1.842, 1.342), 0.265, 0.081, orange, Z, 20, 8)
    for j in range(4):
        with at((0, -1.842, 1.342), (0, 0, j * P / 2)):
            arc(O, 0.265, 0.091, ivory, -0.197, 0.197, Z, 5)
    stick((-0.488, -0.393, 2.417), (-0.558, -0.214, 3.081), 0.018, gun)
    ell((-0.558, -0.214, 3.081), 0.038, orange)
    socket("Roof", (0, -0.779, 2.47))
    note(drive="4x4", waterline=1.136)
    edit(
        "New cutwater, orange sponsons and rope loops. Rebuilt the stern with a recessed license plate, mooring cleats, guard tubes and two independent four-bladed screws"
    )


def snowcat():
    for s in sides:
        with part("Tread_" + ("L" if s < 0 else "R"), (s * 1.091, 0, 0.524)):
            tracks((s * 1.091, 0, 0), 4.12, 0.714, 1, "b82f25", 5)
            for y in row(5, 0.78):
                cyl((s * 1.439, y, 0.5), 0.123, 0.052, gun, X, n=10)
                bolt((s * 1.471, y, 0.5), 0.048, X, brass)
        box((s * 1.071, -0.004, 1.068), (0.822, 4.026, 0.074), gun, 0.031)
        box((s * 1.449, 0, 1.105), (0.084, 3.934, 0.079), gold, 0.015)
        box((s * 1.021, -1.931, 1.283), (0.69, 0.181, 0.327), red, 0.053)
        flat_panel((s * 1.012, -2.024, 1.318), 0.429, 0.19, 0.091, 0.069, iron)
        for t in sides:
            disk((s * 1.017 + 0.103 * t, -2.081, 1.319), 0.068, 0.067, lamp)
        box((s * 1.026, 2.039, 0.962), (0.529, 0.114, 0.302), iron)
        tail_light((s * 1.016, 2.109, 0.964))
    box((0, 0, 0.747), (1.434, 4.015, 0.591), iron)
    with at((0, 0.161, 0.388), scale=(1.23, 1.28, 1.06)):
        cabover(1.739, red, ivory, "kei")
    tail_bay(2.212, 0.197, 2.269, 1.313, "993333", 0.341, True, oak)
    box((0, -1.978, 1.498), (1.294, 0.248, 0.639), red, 0.104, k=2)
    flat_panel((0, -2.13, 1.487), 1.133, 0.358, 0.065, 0.071, gun)
    for j in range(4):
        box((0, -2.177, 1.389 + j * 0.069), (0.973, 0.049, 0.026), steel, 0.01)
    # Forward roll bar, driving lights and spare snow shovel.
    tube(
        [
            (-1.043, -0.067, 1.687),
            (-1.043, -0.067, 2.752),
            (-0.908, -0.067, 2.859),
            (0.91, -0.067, 2.859),
            (1.043, -0.067, 2.752),
            (1.043, -0.067, 1.687),
        ],
        0.049,
        iron,
    )
    box((0, -1.451, 2.724), (1.863, 0.235, 0.127), gun)
    for s in sides:
        for i in (0, 1):
            p = (s * (0.743 - 0.339 * i), -1.452, 2.877)
            disk(p, 0.141, 0.198, gun, n=14)
            disk((p[0], -1.567, 2.877), 0.108, 0.046, lamp, n=12)
        tube(
            [
                (s * 1.356, -1.14, 1.089),
                (s * 1.376, -1.099, 1.432),
                (s * 1.381, -1.017, 1.477),
                (s * 1.372, 0.017, 1.477),
                (s * 1.369, 0.071, 1.138),
            ],
            0.032,
            steel,
            n=7,
        )
    field_beacon((0, -0.661, 2.759))
    for s in sides:
        stick((s * 1.161, 0.716, 1.62), (s * 1.16, 1.896, 1.62), 0.028, board(wood))
        ring((s * 1.158, 0.578, 1.619), 0.137, 0.026, ink, X, 12, 6)
        with at((s * 1.161, 1.96, 1.619), SIDE):
            poly(
                [
                    (-0.165, -0.03),
                    (-0.068, -0.139),
                    (0.179, -0.154),
                    (0.179, 0.154),
                    (-0.068, 0.139),
                    (-0.165, 0.036),
                ],
                0,
                0.07,
                steel,
            )
        for y in (0.828, 1.753):
            box((s * 1.146, y, 1.611), (0.107, 0.041, 0.128), gun)
    rear_serial((0, 2.189, 0.892), "048")
    box((0, 2.083, 0.889), (0.528, 0.209, 0.199), gun, 0.027)
    # Continuous rolled moldboard and replaceable steel cutting edge.
    p = (0, -2.128, 0.563)
    for s in sides:
        beam(
            (s * 0.436, -1.871, 0.563), (s * 0.435, -2.072, 0.563), (0.203, 0.176), gun
        )
        cyl((s * 0.435, -2.066, 0.563), 0.05, 0.17, steel, X)
    with part("Snowblade", p):
        for s in sides:
            beam(
                (s * 0.436, -2.192, 0.566),
                (s * 0.917, -2.768, 0.523),
                (0.151, 0.144),
                gold,
            )
            beam((s * 0.427, -2.207, 0.567), (s * 0.511, -2.808, 0.887), 0.066, steel)
        yz = [
            (-3.022 - 0.331 * ((j - 6) / 6) ** 2, 0.054 + j * 0.094) for j in range(13)
        ]
        yz = [(y + 0.216, z) for y, z in yz]
        with at(rot=SIDE):
            poly(yz + [(y + 0.102, z) for y, z in reversed(yz)], 0, 3.302, red)
            for t in sides:
                poly(
                    [
                        (-3.203, 0.04),
                        (-2.694, 0.059),
                        (-2.644, 0.872),
                        (-2.796, 1.177),
                        (-3.155, 1.218),
                    ],
                    1.621 * t,
                    0.092,
                    ink,
                )
                for x in (0.56, 1.189):
                    poly(
                        [(y + 0.082, z) for y, z in yz] + [(-2.536, 0.484)],
                        t * x,
                        0.081,
                        orange,
                    )
        box((0, -3.133, 0.112), (3.311, 0.17, 0.151), gun, 0.024)
        for x in row(16, 0.196):
            bolt((x, -3.227, 0.111), 0.029, F, steel)
        for s in sides:
            cyl((1.616 * s, -2.972, 1.637), 0.024, 1.072, orange)
            ell((1.616 * s, -2.972, 2.159), 0.072, cherry)
            safety_patch((s * 1.247, -3.166, 1.095), 0.58, 0.151)
        socket("Cutting_Edge", (0, -3.213, 0.036))
    motion("Snowblade", "x", [-22, 0])
    socket("Roof", (0, -0.832, 2.693))
    note(drive="tracked")
    edit(
        "Replaced a stepped plow with one curved moldboard, four ribs and a lower cutting edge. Fitted a lamp bridge, two snow shovels, drive covers and side rails"
    )


def open_runabout(buggy):
    # Roll cages and seats are deliberately inside the suspension travel.
    c = "e75c3c" if buggy else "76c9a1"
    r = 0.432 if buggy else 0.25
    axles = (-1.105, 0.955)
    w = 1.221 if buggy else 1.009
    track = 1.802 if buggy else 1.225
    h = 0.648 if buggy else 0.38
    running_set(
        track, axles, r, 0.344 if buggy else 0.182, "sand" if buggy else "road", ivory
    )
    mid = 0.155
    press(
        (0, -0.091, 0),
        [
            (h - 0.248, w - 0.244, 2.722, 0.146),
            (h - 0.186, w - 0.045, 2.893, 0.142),
            (h - 0.031, w, 2.981, 0.124),
            (h, w - 0.058, 2.889, 0.144),
        ],
        c,
    )
    # Narrow cowl with a sloping nose.
    with at((0, -1.119, h), (-0.151, 0, 0)):
        press(
            O,
            [
                (-0.117, w - 0.04, 0.842, 0.148),
                (0.173, w, 0.771, 0.154),
                (0.262, w - 0.147, 0.711, 0.169),
                (0.307, w - 0.366, 0.619, 0.201),
            ],
            c,
        )
    for s, key in zip(sides, ("L", "R")):
        x = s * (w * 0.5 - 0.096)
        tube(
            [
                (x, -0.934, h + 0.121),
                (x, -0.627, h + 1.158),
                (x, -0.541, h + 1.263),
                (x, 0.41, h + 1.263),
                (x, 0.533, h + 1.197),
                (x, 0.553, h + 0.152),
            ],
            0.049 if buggy else 0.032,
            iron if buggy else petrol,
            n=9,
        )
        if buggy:
            with at((s * 0.292, 0.108, h)):
                press(
                    O,
                    [
                        (0.022, 0.52, 0.503, 0.127),
                        (0.069, 0.561, 0.614, 0.143),
                        (0.194, 0.578, 0.572, 0.143),
                        (0.231, 0.501, 0.511, 0.162),
                    ],
                    choc,
                )
                box(
                    (0, 0.201, 0.481),
                    (0.522, 0.184, 0.736),
                    umber,
                    0.083,
                    (-0.176, 0, 0),
                    k=2,
                )
                box(
                    (0, 0.109, 0.469),
                    (0.369, 0.084, 0.586),
                    leather,
                    0.041,
                    (-0.176, 0, 0),
                    k=2,
                )
                for u in (-0.116, 0.116):
                    tube(
                        [
                            (u, -0.067, 0.229),
                            (u, 0.062, 0.261),
                            (u, 0.095, 0.588),
                            (u, 0.114, 0.776),
                            (u, 0.203, 0.861),
                        ],
                        0.022,
                        gold,
                        n=6,
                    )
                box((0, 0.009, 0.269), (0.099, 0.08, 0.074), steel, 0.018)
                box((0, 0.244, 0.847), (0.421, 0.201, 0.21), choc, 0.084, k=2)
            beam((x, 0.454, h + 1.249), (s * 0.588, 1.291, h + 0.512), 0.069, iron)
            tube(
                [
                    (x, -0.819, h + 0.266),
                    (s * 0.648, -0.509, h + 0.188),
                    (s * 0.648, 0.361, h + 0.186),
                    (x, 0.559, h + 0.421),
                ],
                0.048,
                iron,
            )
            box((s * 0.618, -0.067, h + 0.073), (0.039, 0.864, 0.307), c, 0.017)
            with at((s * 0.647, -0.111, h + 0.042), (0, 0, P * s / 2)):
                flat_panel(O, 0.384, 0.206, 0.039, 0.061, ivory)
                digits((0, -0.032, 0), "17", 0.149, ink)
            face_lamp((s * 0.414, -1.499, h + 0.12), 0.133, gun)
            for y in axles:
                x0 = s * 0.616
                shock(
                    (s * 0.663, y, 0.386), (s * 0.563, y - 0.129, 0.912), 0.05, gold, 5
                )
                box((s * 0.639, y, 0.457), (0.134, 0.159, 0.174), gun, 0.03)
                beam((s * 0.683, y, 0.448), (s * 0.504, y + 0.311, 0.446), 0.079, gun)
            with at((s * 0.937, 0.978, 0.432), scale=(s, 1, 1)):
                arch(O, 0.442, 0.493, c, 0.281, 2.66)
            box((s * 0.622, 0.957, 0.957), (0.227, 0.403, 0.083), iron)
        else:
            with at(scale=(s, 1, 1)):
                tube(
                    [
                        (0.491, 0.271, 0.522),
                        (0.527, 0.206, 0.891),
                        (0.532, -0.169, 0.891),
                        (0.511, -0.217, 0.591),
                    ],
                    0.026,
                    gun,
                )
                box((0.514, -0.021, 0.889), (0.094, 0.388, 0.068), leather, 0.031)
                box((0.54, -0.406, 0.297), (0.319, 0.627, 0.076), petrol, 0.031)
                for y in row(4, 0.121):
                    box((0.562, -0.412 + y, 0.337), (0.23, 0.026, 0.017), cream, 0.006)
                for y in axles:
                    with at((0.609, y, r)):
                        arch(O, 0.268, 0.311, c)
            disk((s * 0.326, -1.51, 0.595), 0.119, 0.222, ivory)
            face_lamp((s * 0.326, -1.632, 0.597), 0.097)
            ell((s * 0.42, -1.536, 0.533), (0.053, 0.063, 0.057), orange, n=10)
        socket(
            "Seat" if s < 0 else "Passenger",
            (s * (0.292 if buggy else 0.238), 0.055, h + 0.231),
        )
    with at((-0.274, -0.496, h + 0.552), (0.897, 0, 0)):
        ring(O, 0.172, 0.026, seal, n=18, k=6)
        for j in range(3):
            a = T * j / 3 - P * 0.5
            beam(O, (0.167 * cos(a), 0.167 * sin(a), 0), 0.034, gun)
        cyl(O, 0.051, 0.054, iron)
    stick((-0.274, -0.49, h + 0.552), (-0.294, -0.92, h + 0.161), 0.04, gun)
    box((0, -0.801, h + 0.217), (w - 0.184, 0.244, 0.162), gun, 0.051)
    for x in (-0.271, 0.029):
        disk((x, -0.693, h + 0.243), 0.068, 0.073, ink, n=10)
    if buggy:
        tail_bay(1.331, 0.612, 1.648, 1.081, c, 0.276, False, "9d5a2b")
        # Sliding spare hanger and flag whip at far side of tray.
        for y in (-0.504, 0.389):
            cyl((0, y, 1.911), 0.053, 1.119, iron, X, n=10)
        for x in row(4, 0.277):
            disk((x, -0.469, 2.064), 0.144, 0.181, iron, n=12)
            face_lamp((x, -0.599, 2.064), 0.113)
        tube(
            [
                (-0.656, -1.489, 0.626),
                (-0.581, -1.662, 0.497),
                (-0.409, -1.739, 0.458),
                (0.389, -1.739, 0.458),
                (0.564, -1.662, 0.497),
                (0.656, -1.49, 0.626),
            ],
            0.057,
            iron,
        )
        for s in sides:
            beam((s * 0.319, -1.308, 0.507), (s * 0.352, -1.696, 0.46), 0.068, gun)
            box((s * 0.392, 1.38, 0.706), (0.109, 0.199, 0.457), iron, 0.021)
            tube(
                [
                    (s * 0.34, 0.974, 0.517),
                    (s * 0.344, 1.33, 0.616),
                    (s * 0.562, 1.499, 0.642),
                    (s * 0.589, 1.698, 0.712),
                ],
                0.067,
                gun,
            )
            cyl((s * 0.593, 1.718, 0.72), 0.063, 0.045, ink, Y, n=12)
            with at((s * 0.482, 1.604, 0.865), scale=0.783):
                tail_light(O)
        stick((0.61, 1.463, 1.311), (0.673, 1.716, 2.613), 0.017, gun)
        with at((0.669, 1.718, 2.499), SIDE):
            poly(
                [
                    (0, -0.137),
                    (0.281, -0.107),
                    (0.554, 0.01),
                    (0.308, 0.131),
                    (0, 0.131),
                ],
                0,
                0.019,
                orange,
            )
            for y, z in ((0.107, 0.056), (0.213, -0.048), (0.317, 0.056)):
                box((y, z, 0.014), (0.103, 0.104, 0.024), cream, 0.006)
        box((0, -1.126, 0.953), (0.193, 0.612, 0.016), cream, 0.007, (-0.151, 0, 0))
        rear_serial((0, 1.531, 0.591), "017")
        box((0, 1.469, 0.61), (0.759, 0.091, 0.226), gun)
        note(drive="4x4")
        edit(
            "Cut away the splash pans to expose the front shocks. Twin bucket seats with harnesses, a marked pennant, high rear fenders, split exhaust and a number board replace the flat bench"
        )
    else:
        box((0, 0.108, 0.508), (0.935, 0.536, 0.239), ivory, 0.112, k=3)
        box((0, 0.327, 0.841), (0.967, 0.171, 0.587), ivory, 0.081, (-0.117, 0, 0), k=2)
        for x in row(5, 0.166):
            box((x, 0.231, 0.841), (0.149, 0.039, 0.404), cream, 0.019, (-0.117, 0, 0))
        tail_bay(1.249, 0.601, 1.467, 0.722, c, 0.259, False, honey)
        # Scalloped sunshade, shallow vent screen and an open wicker rack.
        window(
            (0, -0.766, 1.194),
            0.897,
            0.792,
            0.071,
            rot=(1.274, 0, 0),
            frame=petrol,
            thick=0.048,
        )
        press(
            (0, -0.079, 0),
            [
                (1.613, 1.28, 1.733, 0.103),
                (1.691, 1.411, 1.861, 0.111),
                (1.751, 1.394, 1.833, 0.126),
                (1.792, 1.173, 1.688, 0.147),
            ],
            cream,
        )
        for j, x in enumerate(row(9, 0.141)):
            color = green if j % 2 == 0 else ivory
            box((x, -0.079, 1.792), (0.139, 1.749, 0.041), color, 0.012)
            for t in sides:
                with at((x, -0.079 + t * 0.915, 1.622), scale=(1, t, 1)):
                    box(O, (0.14, 0.062, 0.168), color, 0.021)
                    cyl((0, 0.001, -0.066), 0.07, 0.05, color, Y, n=12)
        for s in sides:
            box((0.468 * s, 0.532, 0.525), (0.146, 0.291, 0.33), c, 0.047)
            with at((s * 0.428, 1.412, 0.445), scale=0.612):
                tail_light(O)
            for y in row(4, 0.195):
                box(
                    (s * 0.547, 1.023 + y, 1.071),
                    (0.046, 0.067, 0.281),
                    board(wood),
                    0.009,
                )
            box((s * 0.552, 1.022, 1.204), (0.062, 0.724, 0.061), board(honey), 0.01)
        rear_serial((0, 1.488, 0.439), "021")
        box((0, 1.397, 0.451), (0.929, 0.132, 0.176), petrol)
        box((0, -1.607, 0.363), (1.282, 0.197, 0.136), ivory, 0.059, k=2)
        with at((0, -1.534, 0.564), scale=0.749):
            cereal(O, 0.14)
        socket("Roof", (0, -0.079, 1.813))
        edit(
            "Set the cart apart with a scalloped sunshade, open-sided cane basket, piped bench, running boards, screened windshield and close-fitting wheel arches"
        )


def courier():
    running_set(1.576, (-1.08, 1.167), 0.342, 0.237, "sport", white)
    press(
        O,
        [
            (0.249, 1.153, 3.281, 0.144),
            (0.441, 1.281, 3.444, 0.124),
            (0.691, 1.294, 3.414, 0.118),
        ],
        teal,
    )
    box((0, -0.029, 0.733), (1.453, 3.258, 0.081), pine, 0.036)
    cabover(1.688, "f3f3dc", "84dab1", "post")
    press(
        (0, -1.613, 0),
        [
            (0.45, 1.526, 0.271, 0.125),
            (0.542, 1.714, 0.417, 0.152),
            (1.236, 1.696, 0.364, 0.136),
            (1.323, 1.527, 0.207, 0.069),
        ],
        mint,
    )
    flat_panel((0, -1.834, 0.981), 1.529, 0.309, 0.097, 0.141, petrol)
    flat_panel((0, -1.862, 0.586), 1.13, 0.097, 0.066, 0.042, pine)
    # Cool white light bar has a break around the round badge.
    for s in sides:
        flat_panel((s * 0.437, -1.895, 0.979), 0.527, 0.106, 0.041, 0.051, "Ld2ffff")
        box((s * 0.619, -1.918, 0.983), (0.082, 0.02, 0.084), lamp, 0.009)
        for y in (-1.08, 1.167):
            with at((0.786 * s, y, 0.342), scale=(s, 1, 1)):
                arch(O, 0.333, 0.281, mint, 0.122, 2.991)
        box((s * 0.811, -0.012, 0.463), (0.148, 1.307, 0.22), white, 0.066)
        box((s * 0.903, -0.009, 0.442), (0.044, 1.223, 0.078), pine, 0.019)
        tail_light((s * 0.686, 1.781, 0.631))
        box((s * 0.697, 1.677, 0.619), (0.291, 0.212, 0.278), teal)
    disk((0, -1.909, 0.981), 0.121, 0.051, ivory)
    sunburst((0, -1.948, 0.98), 0.102, c=teal)
    # Clear cargo box. Slats roll onto a horizontal track under the roof.
    box((0, 0.834, 0.788), (1.756, 1.992, 0.123), mint, 0.043)
    box((0, 0.804, 0.85), (1.53, 1.797, 0.028), fog, 0.011)
    box((0, -0.084, 1.472), (1.68, 0.133, 1.36), teal, 0.043)
    press(
        (0, 0.831, 0),
        [
            (2.232, 1.748, 2.033, 0.102),
            (2.302, 1.781, 2.097, 0.142),
            (2.368, 1.692, 1.999, 0.154),
        ],
        mint,
    )
    for s in sides:
        x = 0.818 * s
        box((x, 0.849, 1.56), (0.137, 2.032, 1.487), mint, 0.057, k=2)
        box((s * 0.807, 1.846, 1.541), (0.118, 0.067, 1.322), petrol, 0.019)
        box((s * 0.894, 0.842, 1.027), (0.039, 1.81, 0.089), white, 0.014)
        # Enamel sprouting plug insignia.
        with at((s * 0.89, 0.811, 1.56), (0, 0, s * P / 2)):
            disk((0, -0.013, 0), 0.419, 0.032, teal, n=24)
            ring((0, -0.041, 0), 0.38, 0.018, ivory, Y, n=24, k=5)
            flat_panel((0, -0.054, 0.018), 0.263, 0.177, 0.026, 0.046, ivory)
            for t in sides:
                stick(
                    (t * 0.069, -0.055, 0.07),
                    (t * 0.069, -0.055, 0.214),
                    0.028,
                    lemon,
                    n=7,
                )
            tube(
                [
                    (0, -0.054, -0.044),
                    (0, -0.054, -0.176),
                    (0.057, -0.056, -0.231),
                    (0.142, -0.056, -0.209),
                    (0.169, -0.05, -0.162),
                ],
                0.027,
                white,
                n=7,
            )
            ell(
                (0.208, -0.055, -0.119), (0.043, 0.022, 0.083), lime, (0, 0.535, 0), n=9
            )
    # Housed charger and contact pins.
    p = (0.891, -0.372, 1.076)
    disk(p, 0.115, 0.058, petrol, X)
    for a in (-0.047, 0.047):
        disk((0.927, -0.373 + a, 1.074), 0.025, 0.023, brass, X, n=8)
    socket("Charge", (0.946, -0.371, 1.075))
    door = (0, 1.797, 0.868)
    with part("RollerDoor", door):
        for j in range(10):
            p = (0, 1.797, 0.927 + 0.118 * j)
            with part("Panel_%02d" % (j + 1), p), at(p):
                tambour_slat(1.446, 0.057, 0.118, 0.148, ivory if j else teal)
                if j == 0:
                    box((0, 0.027, 0), (0.329, 0.033, 0.074), gun, 0.017)
                    stick((-0.138, 0.043, 0), (0.138, 0.043, 0), 0.016, steel, n=6)
    motion("RollerDoor", "y", [0, 1.355], "slide")
    note(shutter=dict(driver="RollerDoor", turn=1.124, radius=0.148))
    box((0, 1.873, 2.141), (1.651, 0.062, 0.182), mint, 0.019)
    flat_panel((0, 1.917, 2.155), 0.71, 0.069, 0.032, 0.032, cherry, Y)
    # PV array inset in a continuous channel with three modules.
    flat_panel((0, 0.881, 2.367), 1.449, 1.791, 0.042, 0.069, petrol, Z)
    for x in row(3, 0.461):
        for y in row(5, 0.333):
            box((x, 0.881 + y, 2.396), (0.449, 0.32, 0.025), indigo, 0.012)
            for u in (-0.111, 0.111):
                box((x + u, 0.881 + y, 2.413), (0.009, 0.307, 0.006), sky, 0)
    box((0, 1.743, 0.486), (1.552, 0.209, 0.131), teal, 0.036)
    rear_serial((0, 1.867, 0.524), "308")
    socket("Deck", (0, 0.844, 0.864))
    note(deck_m=[1.466, 1.709], bay_height_m=1.171)
    edit(
        "Built an open cargo box with a ten-slat shutter with tapered joints that clear its overhead return in Godot. Recessed the charge contacts and added the local sprouting plug insignia and photovoltaic roof"
    )


def steamer():
    oxblood = "842f31"
    racing = "184a44"
    running_set(1.906, [-1.426, 1.362], 0.516, 0.288, "classic", brass)
    box((0, 0.064, 0.744), (1.483, 4.512, 0.342), oxblood, 0.041)
    for s in sides:
        box((s * 0.708, 0.036, 0.874), (0.096, 4.511, 0.098), brass)
        for y in (-1.426, 1.362):
            with at((s * 0.944, y, 0.516), scale=(s, 1, 1)):
                arch(O, 0.502, 0.424, oxblood, 0.043, 3.132)
                tube(
                    [
                        (0.197, 0.586 * cos(a), 0.586 * sin(a))
                        for a in [0.061 + j * (P - 0.122) / 20 for j in range(21)]
                    ],
                    0.014,
                    gilt,
                    n=6,
                )
        box((s * 0.821, -0.072, 0.673), (0.356, 1.159, 0.111), board(bark))
        for x in row(3, 0.084):
            box((s * (0.838 + x), -0.076, 0.739), (0.018, 1.101, 0.026), brass, 0.006)
    # Riveted Cornish boiler, chimney bore, safety valve and front smokebox door.
    lathe(
        (0, -1.255, 1.448),
        [
            (0.404, -1.206),
            (0.552, -1.149),
            (0.607, -1.094),
            (0.618, 0.97),
            (0.57, 1.076),
            (0.478, 1.104),
        ],
        racing,
        24,
        Y,
    )
    for y in (-2.291, -1.702, -0.902, -0.452):
        cyl((0, y, 1.448), 0.643, 0.069, brass, Y, 0.013, n=22)
    with at((0, -2.473, 1.449)):
        disk(O, 0.579, 0.183, iron, n=24)
        disk((0, -0.103, 0), 0.457, 0.106, "153337", n=24)
        ring((0, -0.147, 0), 0.405, 0.033, brass, Y, 24, 6)
        for x, z in circle(12):
            bolt((x * 0.521, -0.115, 0.521 * z), 0.032, F, copper)
        for x in (-0.421, 0.421):
            cyl((x, -0.199, 0), 0.042, 0.253, gun, n=8)
        digits((0, -0.171, 0), "19", 0.376, cream, r=0.067)
    with at((0, -1.99, 1.91)):
        lathe(
            O,
            [
                (0.26, 0),
                (0.267, 0.157),
                (0.209, 0.223),
                (0.139, 0.318),
                (0.148, 0.7),
                (0.178, 0.819),
                (0.306, 0.968),
                (0.331, 1.059),
                (0.254, 1.063),
                (0.135, 0.791),
                (0.114, 0.758),
                (0.113, 0.234),
            ],
            iron,
            20,
            Z,
            False,
            True,
        )
        for z, r in ((0.192, 0.238), (0.678, 0.151), (1.043, 0.314)):
            ring((0, 0, z), r, 0.029, copper, Z, 20, 6)
        cyl((0, 0, 0.318), 0.135, 0.031, ink, n=14)
    lathe(
        (0, -1.353, 1.979),
        [
            (0.264, 0),
            (0.255, 0.101),
            (0.185, 0.124),
            (0.179, 0.28),
            (0.142, 0.329),
            (0.076, 0.359),
        ],
        brass,
        n=16,
    )
    socket("Stack", (0, -1.99, 2.979))
    # Wooden glazed driving cabin with overhanging curved roof.
    press(
        (0, 0.278, 0),
        [
            (0.773, 1.523, 1.146, 0.097),
            (0.927, 1.712, 1.218, 0.09),
            (1.638, 1.722, 1.213, 0.071),
        ],
        board(bark),
    )
    window(
        (0, 0.841, 2.092),
        1.467,
        0.752,
        0.074,
        rot=(-P / 2, 0, 0),
        frame=board(wood),
        thick=0.113,
    )
    for t in sides:
        window(
            (t * 0.393, -0.315, 2.122),
            0.674,
            0.737,
            0.079,
            rot=(P / 2, 0, 0),
            frame=board(wood),
            thick=0.068,
        )
        with at(scale=(t, 1, 1)):
            window(
                (0.819, 0.273, 2.076),
                1.053,
                0.813,
                0.086,
                rot=SIDE,
                frame=board(bark),
                thick=0.079,
            )
            box((0.834, 0.276, 1.641), (0.162, 1.174, 0.122), board(wood), 0.046)
            for y in row(7, 0.148):
                box((0.859, 0.269 + y, 1.241), (0.041, 0.14, 0.636), board(wood), 0.018)
            for z in (0.961, 1.528):
                box((0.904, 0.279, z), (0.079, 1.181, 0.07), brass)
            handles(0.912, 0.547, 1.411, 1)
            for y in (-0.238, 0.789):
                cyl((0.799, y, 1.996), 0.081, 0.894, board(wood), n=8)
            tube(
                [
                    (0.603, -1.863, 1.731),
                    (0.766, -1.863, 1.68),
                    (0.799, -1.711, 1.466),
                    (0.801, -0.54, 1.456),
                    (0.798, -0.365, 1.571),
                    (0.689, -0.339, 1.699),
                ],
                0.052,
                copper,
            )
            for y in (-1.481, -0.645):
                cyl((0.799, y, 1.458), 0.074, 0.104, brass, Y, n=10)
                beam((0.48, y, 1.456), (0.799, y, 1.458), 0.057, iron)
            # Lamps and a narrow ladder to the running boards.
            stick((0.593, -2.189, 1.452), (0.732, -2.197, 1.645), 0.056, gun)
            face_lamp((0.77, -2.231, 1.651), 0.157, brass)
            cyl((0.782, -2.237, 1.869), 0.07, 0.081, copper)
            box((0.477, 0.579, 1.764), (0.532, 0.147, 0.459), leather, 0.054)
            box((0.853, 2.217, 0.879), (0.243, 0.212, 0.234), board(wood))
            disk((0.853, 2.347, 0.915), 0.117, 0.106, brass)
            disk((0.853, 2.412, 0.916), 0.079, 0.041, red)
            box((0.622, 1.562, 1.011), (0.153, 1.51, 0.293), board(bark))
        # Braced pilot and paired whistles.
        for j, h in enumerate((0.277, 0.407)):
            p = (0.491 * t, -0.643 - 0.131 * j, 1.82)
            cyl((p[0], p[1], p[2] + h * 0.537), 0.051, h, brass, n=10)
            cyl((p[0], p[1], p[2] + h), 0.071, 0.071, copper, n=10)
        beam((0, -2.856, 0.26), (0.975 * t, -2.38, 0.26), (0.094, 0.116), oxblood)
    for x in row(13, 0.144):
        beam(
            (x, -2.167, 0.881), (x, -2.857 + abs(x) * 0.485, 0.257), 0.069, brass, 0.011
        )
    press(
        (0, 0.236, 0),
        [
            (2.468, 1.979, 1.469, 0.14),
            (2.543, 1.996, 1.483, 0.149),
            (2.621, 1.667, 1.377, 0.141),
            (2.677, 1.117, 1.31, 0.136),
            (2.699, 0.702, 1.262, 0.124),
        ],
        oxblood,
    )
    box((0, 0.276, 1.658), (1.511, 0.418, 0.148), leather, 0.067)
    ring((-0.434, -0.086, 1.894), 0.159, 0.024, gun, (0, 0.91, 0.442), n=16, k=6)
    stick((-0.434, -0.086, 1.894), (-0.434, -0.159, 1.532), 0.036, iron)
    socket("Seat", (-0.434, 0.267, 1.727))
    socket("Roof", (0, 0.236, 2.699))
    tail_bay(1.882, 0.981, 2.38, 1.296, board(bark), 0.441, True, honey)
    rear_serial((0, 2.36, 0.808), "019", cherry)
    box((0, 2.261, 0.781), (0.743, 0.195, 0.244), iron)
    edit(
        "Rebuilt the cab with varnished panels and a cambered coach roof. Flared hollow smokestack, steam dome, valve whistles and riveted number plate define the boiler"
    )
    edit(
        "Raised the tail floor above the whitewall wheels and fitted working hinges and paired rear lanterns"
    )


def warehouse():
    running_set(1.327, [-0.661, 0.774], 0.306, 0.217, "slick", gun)
    box((0, 0.121, 0.407), (0.977, 2.031, 0.407), gold, 0.102, k=2)
    box((0, 0.018, 0.661), (1.362, 1.957, 0.088), gold, 0.029)
    press(
        (0, 0.813, 0),
        [
            (0.639, 1.25, 0.791, 0.231),
            (0.708, 1.437, 0.944, 0.239),
            (1.008, 1.436, 0.942, 0.256),
            (1.156, 1.318, 0.917, 0.291),
            (1.203, 1.14, 0.816, 0.313),
        ],
        "e7a124",
    )
    box((0, 1.272, 0.845), (0.999, 0.138, 0.359), iron, 0.066)
    for x in row(6, 0.151):
        box((x, 1.348, 0.859), (0.045, 0.033, 0.232), gun, 0.012)
    box((0, 1.144, 0.523), (0.932, 0.293, 0.198), ink, 0.051)
    rear_serial((0, 1.339, 0.524), "007")
    for s in sides:
        box((s * 0.565, 1.18, 1.036), (0.157, 0.072, 0.097), cherry, 0.022)
        # Protective overhead frame and slatted viewing apertures.
        tube(
            [
                (s * 0.58, -0.579, 0.667),
                (s * 0.58, -0.48, 2.102),
                (s * 0.58, -0.39, 2.223),
                (s * 0.58, 0.512, 2.223),
                (s * 0.58, 0.614, 2.095),
                (s * 0.58, 0.616, 0.989),
            ],
            0.054,
            iron,
            n=8,
        )
        box((s * 0.58, -0.132, 2.213), (0.128, 1.341, 0.129), ink, 0.026)
        box((s * 0.673, -0.071, 0.527), (0.151, 0.472, 0.058), iron)
        for u in row(5, 0.084):
            box((s * 0.681, -0.069 + u, 0.559), (0.132, 0.024, 0.017), gun, 0.004)
        tube(
            [
                (s * 0.565, -0.582, 0.922),
                (s * 0.706, -0.584, 0.994),
                (s * 0.709, -0.538, 1.443),
                (s * 0.59, -0.53, 1.483),
            ],
            0.021,
            gold,
            n=7,
        )
        disk((s * 0.501, -0.667, 2.099), 0.101, 0.138, iron, n=12)
        disk((s * 0.501, -0.759, 2.098), 0.074, 0.056, lamp, n=12)
        with at((0.716 * s, 0.796, 0.879), (0, 0, s * P / 2)):
            flat_panel(O, 0.433, 0.272, 0.023, 0.062, ink)
            digits((0, -0.016, 0), "07", 0.192, cream)
        # Deep straight mast with roller channel, two rams and end pulleys.
        x = s * 0.456
        box((x, -1.034, 1.207), (0.147, 0.161, 2.332), iron, 0.019)
        box((x, -1.121, 1.193), (0.102, 0.031, 2.211), steel, 0.009)
        box((s * 0.327, -0.899, 0.69), (0.309, 0.301, 0.183), iron)
        box((s * 0.319, -0.984, 0.491), (0.42, 0.221, 0.672), gun)
        cyl((s * 0.236, -1.011, 0.704), 0.069, 1.272, red, n=10)
        cyl((s * 0.236, -1.011, 1.791), 0.044, 1.051, chrome, n=10)
        cyl((s * 0.236, -1.019, 2.318), 0.114, 0.108, gun, X, n=14)
        for y in (-1.137, -0.902):
            cyl((s * 0.236, y, 1.249), 0.017, 2.143, ink, n=7)
    box((0, -1.04, 2.37), (1.054, 0.196, 0.127), gun, 0.022)
    for x in row(7, 0.157):
        box((x, -0.073, 2.208), (0.061, 1.317, 0.066), gun, 0.014)
    for y in (-0.676, 0.506):
        box((0, y, 2.207), (1.186, 0.092, 0.094), iron)
    field_beacon((0.459, 0.483, 2.317))
    # Pan seat, three levers and an offset steering knob.
    box((0, 0.118, 0.782), (0.699, 0.609, 0.217), rubber, 0.084, k=2)
    box((0, 0.328, 1.099), (0.682, 0.147, 0.631), rubber, 0.068, (-0.172, 0, 0))
    for u in row(4, 0.101):
        box((0, 0.229, 1.114 + u), (0.542, 0.069, 0.084), tire, 0.031, (-0.176, 0, 0))
    stick((-0.101, -0.587, 0.675), (-0.1, -0.301, 1.252), 0.059, gun)
    ring((-0.101, -0.299, 1.254), 0.213, 0.029, rubber, (0, 0.583, 1), n=18, k=7)
    for s in sides:
        stick((-0.101, -0.299, 1.254), (-0.101 + s * 0.217, -0.302, 1.254), 0.019, gun)
    ell((0.098, -0.302, 1.296), 0.05, iron)
    for i, x in enumerate((0.214, 0.328, 0.445)):
        stick((x, -0.389, 0.641), (x, -0.296, 1.104 + 0.039 * i), 0.021, gun, n=6)
        ell((x, -0.296, 1.104 + 0.039 * i), 0.051, [red, ink, gold][i], n=8)
    socket("Seat", (0, 0.057, 0.889))
    with part("Lift", (0, -1.273, 0.211)):
        for z in (0.339, 0.812):
            box((0, -1.236, z), (1.243, 0.143, 0.131), gun, 0.016)
            safety_patch((0, -1.328, z), 1.209, 0.107, gold, ink, 8)
        for s, key in zip(sides, ("L", "R")):
            x = s * 0.271
            # Tapered toes slide through a pallet opening without a square tip catching.
            with at((x, 0, 0), SIDE):
                poly(
                    [
                        (-1.231, 0.104),
                        (-1.263, 0.947),
                        (-1.375, 0.947),
                        (-1.375, 0.124),
                        (-2.637, 0.124),
                        (-2.891, 0.082),
                        (-2.891, 0.051),
                        (-1.327, 0.051),
                    ],
                    0,
                    0.141,
                    steel,
                )
            box((s * 0.584, -1.239, 0.674), (0.064, 0.077, 1.021), iron)
            socket("Fork_" + key, (x, -2.286, 0.124))
        for x in row(7, 0.147):
            box((x, -1.213, 0.74), (0.044, 0.066, 0.86), gun)
        box((0, -1.231, 1.183), (1.224, 0.093, 0.08), iron)
        socket("Pallet", (0, -2.286, 0.124))
        socket("PalletRoot", (0, -2.286, 0.023))
    motion("Lift", "y", [0, 1.398], "slide")
    edit(
        "Replaced the solid roof with a visibility cage. Added a channeled mast, marked carrier, tapered forks, individual tine contacts and a moving pallet mount"
    )


def low_loader():
    # A low deck between flanged rails, with enough landing for a Bluebell.
    running_set(2.058, (-3.423, 2.633, 3.741), 0.464, 0.331, "dished", steel)
    for s, key in zip(sides, ("L", "R")):
        x = s * 0.666
        box((x, -0.015, 0.739), (0.245, 8.968, 0.349), iron)
        for z in (0.548, 0.931):
            box((x, -0.036, z), (0.284, 8.976, 0.047), gun)
        for y in (-2.159, -1.248, -0.183, 0.947, 1.968, 3.173, 4.321):
            box((s * 0.396, y, 0.842), (1.417, 0.106, 0.217), gun, 0.021)
        # Full-beam mudguards and rear lamp tubes.
        with at((1.036 * s, -3.424, 0.464), scale=(s, 1, 1)):
            arch(O, 0.462, 0.43, iron)
        for y in (-2.818, 4.309):
            box((1.022 * s, y, 0.426), (0.42, 0.094, 0.676), rubber, 0.02)
            box((1.012 * s, y, 0.557), (0.459, 0.124, 0.124), gun)
            box((1.032 * s, y + 0.061, 0.213), (0.354, 0.021, 0.066), ivory, 0.009)
        box((s * 0.926, -1.391, 0.598), (0.452, 1.493, 0.54), red, 0.062)
        with at((s * 1.143, -1.391, 0.597), SIDE, (1, 1, s)):
            flat_panel(O, 1.294, 0.413, 0.069, 0.046, steel, Z)
            for y in (-0.467, 0.467):
                box((y, 0, 0.043), (0.132, 0.117, 0.071), iron)
        cyl((s * 0.952, 0.639, 0.668), 0.202, 1.718, steel, Y, 0.032)
        for y in (-0.051, 1.217):
            cyl((s * 0.952, y, 0.668), 0.216, 0.074, iron, Y, n=14)
            box((s * 0.877, y, 0.756), (0.14, 0.084, 0.436), iron)
        box((s * 1.152, 1.085, 1.023), (0.193, 6.728, 0.162), iron, 0.024)
        for j, y in enumerate(row(10, 0.706)):
            p = (s * 1.234, y + 1.082, 1.013)
            ring(p, 0.067, 0.016, steel, X, 12, 6)
            socket("Tie_" + key + str(j + 1), p)
            box((s * 1.25, y + 0.874, 1.024), (0.034, 0.169, 0.064), orange, 0.009)
        box((s * 0.816, 4.352, 0.764), (0.651, 0.179, 0.263), gun)
        for j in range(3):
            disk(
                (s * (0.612 + j * 0.211), 4.471, 0.769),
                0.09,
                0.077,
                [cream, red, orange][j],
                n=12,
            )
        # Long open-web ramps. Return tread is on the loading face after folding.
        p = (0.821 * s, 4.617, 1.112)
        name = "Ramp_" + key
        with part(name, p), at(p):
            cyl(O, 0.108, 0.709, iron, X, n=12)
            for t in sides:
                with at((t * 0.317, 0, 0), SIDE):
                    poly(
                        [
                            (-0.071, -0.041),
                            (0.074, -0.037),
                            (0.074, 2.819),
                            (0.022, 3.148),
                            (-0.044, 3.148),
                        ],
                        0,
                        0.106,
                        gold,
                    )
            for j in range(14):
                box((0, -0.012, 0.145 + j * 0.211), (0.597, 0.108, 0.099), gun, 0.021)
                box((0, -0.073, 0.145 + j * 0.211), (0.564, 0.029, 0.031), steel, 0.008)
            box((0, -0.014, 2.957), (0.708, 0.093, 0.322), gold, 0.025)
            with at((0, 0.039, 2.946), (0, 0, P)):
                stripes(O, 0.646, 0.261, ink, 4)
            socket("Toe_" + key, (0, 0.022, 3.148))
        motion(name, "x", [-110, 0])
        for t in sides:
            box((p[0] + t * 0.412, 4.461, 0.993), (0.046, 0.233, 0.191), steel)
            beam(
                (p[0] + t * 0.413, 4.423, 0.984),
                (p[0] + t * 0.413, 4.617, 1.11),
                0.047,
                gun,
            )
            cyl((p[0] + t * 0.412, 4.617, 1.11), 0.055, 0.042, steel, X, n=10)
    box((0, -3.427, 0.911), (1.632, 2.089, 0.309), gun)
    with at((0, -1.724, -0.034)):
        road_cab(12, "722")
    planks((0, 1.071, 1.085), (2.174, 6.721, 0.073), board(honey), 10)
    box((0, 1.072, 0.996), (2.104, 6.721, 0.11), gun, 0.024)
    for t in sides:
        for x in (0, 0.814):
            box((x * t, -2.147, 2.04), (0.109, 0.106, 2.02), iron)
        field_beacon((t * 0.941, -2.128, 3.029))
    box((0, -2.131, 2.95), (2.194, 0.148, 0.167), gun, 0.033)
    for x in row(6, 0.326):
        box((x, -2.125, 2.957), (0.173, 0.21, 0.088), lamp, 0.019)
    for z in row(5, 0.302):
        box((0, -2.147, 2.108 + z), (1.917, 0.051, 0.076), steel, 0.01)
    with at((0, -1.87, 1.443), (0, 0, P)):
        winch(O, 1.001, 0.193)
    box((0, 4.319, 0.71), (1.788, 0.199, 0.212), iron)
    rear_serial((0, 4.446, 0.712), "722")
    socket("Deck", (0, 1.449, 1.1215))
    note(deck_m=[2.361, 5.829])
    edit(
        "Open-web loading ramps now hinge outside the rear crossmember and lower toward the road. Added ten tie points along each rail, a headboard, winch and secured side bins"
    )


def quarry():
    running_set(3.408, [-2.275, 2.014], 1.013, 0.879, "lug", gold)
    # Narrow chassis inside the wheel envelopes. Starter sits to starboard.
    box((0, -0.081, 1.257), (2.178, 6.396, 1.213), iron, 0.169, k=2)
    box((0, -2.61, 2.337), (3.941, 2.091, 0.292), gold, 0.103, k=2)
    box((0, -3.498, 1.913), (3.939, 0.423, 1.081), gold, 0.151, k=2)
    grille(1.902, -3.725, 1.946, 0.889, False, 6)
    lamps(3.142, -3.807, 2.167, 0.193, style="square")
    box((0, -3.697, 1.351), (3.644, 0.398, 0.271), iron, 0.041)
    box((0, -3.867, 1.247), (2.539, 0.154, 0.237), gun, 0.055)
    with at((-0.638, -0.535, 0), scale=(1.036, 1.022, 1.037)):
        cab(1.831, -2.77, -1.212, 2.348, 1.693, "e88d20", ivory)
    socket("Seat", (-1.036, -2.317, 3.167))
    field_beacon((-1.012, -2.841, 4.246))
    for s in sides:
        # Split access ladders in front of the tire envelope.
        x = s * 1.592
        for t in sides:
            tube(
                [
                    (x + 0.243 * t, -3.62, 0.729),
                    (x + 0.243 * t, -3.965, 0.754),
                    (x + 0.243 * t, -3.965, 2.553),
                    (x + 0.243 * t, -3.861, 2.628),
                    (x + 0.243 * t, -3.571, 2.634),
                ],
                0.043,
                iron,
                n=8,
            )
        for z in row(5, 0.344):
            box((x, -3.953, 1.516 + z), (0.542, 0.191, 0.069), steel, 0.015)
        tube(
            [
                (x, -3.544, 2.414),
                (x, -3.538, 3.023),
                (x, -3.407, 3.165),
                (x, -1.903, 3.165),
                (x, -1.783, 2.399),
            ],
            0.051,
            gun,
        )
        for y in (-3.451, -1.728):
            box((x, y, 2.417), (0.49, 0.187, 0.129), iron)
        for y in (-2.275, 2.014):
            with at((s * 1.721, y, 1.013), scale=(s, 1, 1)):
                cyl((-0.583, 0, 0), 0.397, 0.231, gun, X, 0.03, n=18)
        box((s * 1.348, 0.024, 1.222), (0.838, 1.559, 1.399), gold, 0.102, k=2)
        for y in (-0.473, 0.498):
            box((s * 1.365, y, 1.221), (0.869, 0.079, 1.447), gun, 0.037)
        with at((s * 1.774, 0.028, 1.244), (0, 0, s * P / 2)):
            flat_panel(O, 0.713, 0.668, 0.034, 0.078, coal)
            digits((0, -0.028, 0), "23", 0.39, gold)
        box((s * 0.919, 3.138, 1.501), (0.439, 0.175, 0.484), gun)
        with at((s * 0.919, 3.249, 1.502), scale=1.537):
            tail_light(O)
        # Rear trunnion cheeks, hydraulic sockets and lower impact bumper.
        box((s * 0.841, 2.86, 1.929), (0.241, 0.514, 0.421), iron, 0.074)
        cyl((s * 0.854, 3.017, 2.012), 0.131, 0.303, steel, X, n=14)
    box((0.724, -2.491, 2.821), (1.197, 1.533, 0.792), gold, 0.157, k=2)
    for z in row(5, 0.109):
        box((1.334, -2.483, z + 2.821), (0.093, 1.12, 0.047), iron, 0.01)
    stack((1.114, -2.13, 2.888), 1.298, iron)
    # Fixed supports end below the minimum swept profile of the bed.
    p = (0, 3.311, 2.364)
    with part("Tipper", p):
        box((0, 1.256, 2.366), (4.109, 5.426, 0.338), "dd8925", 0.078)
        box((0, 1.298, 2.536), (3.744, 5.323, 0.046), gun, 0.018)
        box((0, -1.257, 3.416), (3.982, 0.252, 2.057), gold, 0.093)
        box((0, -1.603, 4.473), (4.114, 1.144, 0.179), gold, 0.051, (0.086, 0, 0))
        socket("Deck", (0, 1.373, 2.559))
        for t, key in zip(sides, ("L", "R")):
            x = 1.961 * t
            box((x, 1.205, 3.291), (0.193, 5.348, 1.982), gold, 0.074, (0, t * 0.14, 0))
            box((t * 2.114, 1.212, 4.239), (0.186, 5.361, 0.137), orange, 0.041)
            for y in row(6, 0.958):
                with at((2.091 * t, 1.177 + y, 3.196), (0, t * 0.138, 0)):
                    press(
                        O,
                        [
                            (-0.892, 0.226, 0.184, 0.033),
                            (-0.609, 0.194, 0.17, 0.029),
                            (0.949, 0.129, 0.142, 0.029),
                        ],
                        "df8c20",
                    )
                bolt((t * 2.239, 1.177 + y, 3.867), 0.066, X)
            with at((t * 2.127, 3.407, 3.574), (0, 0, t * P / 2)):
                safety_patch(O, 0.613, 0.215, ink, gold, 4)
            socket("Ram_" + key, (t * 0.672, 0.282, 2.209))
    motion("Tipper", "x", [-43, 0])
    for t, key in zip(sides, ("L", "R")):
        with part("Cylinder_" + key, (t * 0.672, 0.282, 1.837)):
            cyl((t * 0.672, 0.282, 2.023), 0.107, 0.372, steel)
        cyl((t * 0.672, 0.282, 1.718), 0.185, 0.234, gun)
    note(
        tethers=[
            dict(part="Cylinder_" + key, end="Ram_" + key, length=0.372)
            for key in ("L", "R")
        ],
        deck_m=[3.536, 4.863],
    )
    edit(
        "Raised the cab over the front axle and added ladder access, offset engine bay, exhaust and two fuel pods. Rebuilt the tipping body around a rear pin with two modeled lift cylinders"
    )


def hover():
    blue_shell = "375292"
    neon = "L68fff9"
    # A shallow boat-shaped body with two levels of wraparound glass.
    press(
        (0, -0.073, 0),
        [
            (0.124, 0.924, 3.118, 0.42),
            (0.189, 1.366, 3.817, 0.389),
            (0.37, 1.749, 4.251, 0.411),
            (0.656, 1.731, 4.251, 0.428),
            (0.737, 1.614, 3.971, 0.361),
        ],
        blue_shell,
        n=7,
    )
    press(
        (0, -1.162, 0),
        [
            (0.553, 1.69, 2.028, 0.364),
            (0.826, 1.722, 2.039, 0.368),
            (0.949, 1.617, 1.898, 0.316),
        ],
        white,
        n=7,
    )
    flat_panel((0, -2.197, 0.713), 1.295, 0.131, 0.05, 0.061, petrol)
    flat_panel((0, -2.228, 0.714), 1.161, 0.058, 0.023, 0.026, neon)
    window(
        (0, -1.826, 1.231),
        1.344,
        0.793,
        0.161,
        rot=(0.896, 0, 0),
        frame=white,
        thick=0.089,
    )
    window(
        (0, -0.191, 1.264),
        1.331,
        0.606,
        0.114,
        rot=(-P / 2, 0, 0),
        frame=teal,
        thick=0.076,
    )
    press(
        (0, -0.872, 0),
        [
            (1.51, 1.653, 1.481, 0.191),
            (1.581, 1.772, 1.642, 0.227),
            (1.692, 1.532, 1.451, 0.213),
            (1.71, 1.173, 1.207, 0.236),
        ],
        teal,
        n=6,
    )
    for s, key in zip(sides, ("L", "R")):
        with at(scale=(s, 1, 1)):
            window((0.79, -1.08, 1.242), 1.71, 0.626, 0.122, 0.448, SIDE, white, 0.078)
            capsule(
                (0.7, -1.981, 0.951), (0.712, -1.521, 1.551), 0.091, white, 0.067, n=9
            )
            box((0.733, -0.227, 1.252), (0.183, 0.177, 0.797), teal, 0.078, k=2)
            box((0.826, -1.113, 0.893), (0.136, 1.672, 0.137), white, 0.049)
            box((0.821, -1.118, 0.922), (0.142, 1.317, 0.049), neon, 0.017)
            box((0.414, -0.602, 0.969), (0.526, 0.595, 0.133), navy, 0.059)
            box(
                (0.414, -0.438, 1.184),
                (0.536, 0.166, 0.538),
                navy,
                0.073,
                (-0.129, 0, 0),
            )
            box((0.414, -0.48, 1.419), (0.364, 0.163, 0.116), orange, 0.051)
            with at((0.837, 1.392, 1.144), SIDE):
                poly(
                    [
                        (-0.768, -0.082),
                        (-0.491, 0.159),
                        (0.274, 0.813),
                        (0.388, 0.815),
                        (0.448, -0.085),
                    ],
                    0,
                    0.107,
                    blue_shell,
                )
                poly(
                    [(-0.093, 0.349), (0.328, 0.719), (0.396, 0.288), (0.116, 0.173)],
                    0.062,
                    0.027,
                    white,
                )
                tube(
                    [(-0.747, -0.061, 0), (0.29, 0.803, 0), (0.383, 0.813, 0)],
                    0.043,
                    neon,
                )
            for j in range(3):
                box(
                    (0.782, 1.869, 0.616 + j * 0.081),
                    (0.214, 0.091, 0.053),
                    orange,
                    0.026,
                )
            box((0.693, 1.747, 0.68), (0.326, 0.25, 0.193), teal)
        socket("Seat" if s < 0 else "Passenger", (s * 0.414, -0.666, 1.036))
        for j, y in enumerate((-1.267, 1.139)):
            x = s * 1.444
            name = "Jet_" + key + str(j + 1)
            p = (x, y, 0.485)
            with at(p):
                # Paired duct struts and vertical bearing pin retain the fan.
                box((s * -0.612, 0, 0.009), (0.464, 0.492, 0.271), gun, 0.076, k=2)
                for u in (-0.218, 0.218):
                    box((s * -0.606, u, 0.072), (0.561, 0.083, 0.199), white, 0.039)
                lathe(
                    O,
                    [
                        (0.35, -0.314),
                        (0.419, -0.367),
                        (0.473, -0.337),
                        (0.544, -0.183),
                        (0.559, 0.062),
                        (0.529, 0.232),
                        (0.459, 0.278),
                        (0.368, 0.278),
                        (0.344, 0.242),
                        (0.323, -0.178),
                    ],
                    teal,
                    28,
                    Z,
                    False,
                    True,
                )
                ring((0, 0, 0.251), 0.476, 0.041, white, Z, 28, 6)
                ring((0, 0, -0.298), 0.483, 0.029, neon, Z, 24, 6)
                ring((0, 0, -0.239), 0.518, 0.014, blue_shell, Z, 24, 6)
                for t in range(3):
                    a = t * T / 3
                    beam(
                        (0, 0, -0.031),
                        (0.43 * cos(a), 0.43 * sin(a), -0.084),
                        0.059,
                        gun,
                        0.009,
                    )
                for t in range(4):
                    with at(rot=(0, 0, t * P / 2 + 0.287)):
                        box((0, -0.547, 0.071), (0.117, 0.06, 0.294), blue_shell, 0.024)
                        box((0, -0.582, 0.108), (0.067, 0.022, 0.079), orange, 0.01)
                        for z in (-0.086, -0.026):
                            arc(
                                (0, 0, z),
                                0.559 + z * 0.048,
                                0.017,
                                petrol,
                                -1.301,
                                -0.344,
                                Z,
                                9,
                                5,
                            )
                cyl((0, 0, -0.051), 0.11, 0.173, iron)
                with part(name, (0, 0, 0.134)):
                    cyl((0, 0, 0.146), 0.076, 0.192, steel)
                    ell((0, 0, 0.233), (0.114, 0.114, 0.116), orange, n=12)
                    for k in range(8):
                        with at(rot=(0, 0, k * T / 8)):
                            ell(
                                (0.194, -0.023, 0.127),
                                (0.125, 0.057, 0.024),
                                chrome,
                                (0.363, 0.036, -0.34),
                                n=9,
                                m=5,
                            )
                motion(name, "y")
                socket("Exhaust_" + key + str(j + 1), (0, 0, -0.363))
        socket("Lift_" + key, (s * 1.444, 0, 0.113))
    for t in sides:
        flat_panel((t * 0.407, -2.199, 0.486), 0.539, 0.123, 0.043, 0.049, iron)
        for i in range(4):
            box(
                (t * (0.245 + i * 0.111), -2.226, 0.486),
                (0.042, 0.022, 0.091),
                gun,
                0.009,
                (0, t * 0.347, 0),
            )
        box((t * 0.827, -0.506, 1.058), (0.048, 0.134, 0.298), teal, 0.023)
    box((0, -1.616, 0.979), (1.382, 0.349, 0.199), navy, 0.061)
    tube(
        [
            (-0.582, -1.398, 1.131),
            (-0.506, -1.353, 1.019),
            (-0.226, -1.353, 1.019),
            (-0.171, -1.398, 1.131),
        ],
        0.031,
        seal,
    )
    stick((-0.369, -1.369, 1.019), (-0.369, -1.689, 0.853), 0.051, steel)
    tail_bay(1.743, -0.084, 1.939, 0.865, ice, 0.247, False, honey)
    for x in row(5, 0.239):
        box((x, 2.021, 0.469), (0.134, 0.061, 0.24), iron, 0.021)
        box((x, 2.062, 0.469), (0.069, 0.026, 0.191), neon, 0.014)
    rear_serial((0, 2.03, 0.686), "024")
    note(ground=-0.229, hover_clearance=0.347)
    edit(
        "Sculpted a sloped screen and stepped nose. Fixed four independent eight-blade fans to bearings inside stationary ducts, routed light strips along the fins and added nozzle markers"
    )
