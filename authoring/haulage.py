"""Highland road fleet. Shared chassis, job-specific coachwork and fittings."""

from coachwork import *


def clear_moving(prefixes):
    note(
        clearance=[
            key
            for key in source.model.parts
            if key.startswith(prefixes) and hull(key).v
        ]
    )


def cereal(p, r):
    """Two-colour ear of wheat on the farm equipment."""
    with at(p, scale=r):
        disk(O, 1, 0.071, pine, n=20)
        ring((0, -0.044, 0), 0.938, 0.042, cream, Y, n=20, k=5)
        stick((0, -0.055, -0.714), (0, -0.055, 0.463), 0.039, gold, n=6)
        for s in sides:
            for z in (-0.36, -0.016, 0.316):
                ell(
                    (s * 0.212, -0.056, z),
                    (0.123, 0.052, 0.266),
                    lemon,
                    (0, s * 0.778, 0),
                    n=8,
                    m=4,
                )
        ell((0, -0.067, 0.564), (0.14, 0.051, 0.23), lemon, n=8, m=4)


def hill_farm():
    # Fit the drive axle to the backs of the hub flanges. The original rear
    # treads cut into both foot boards and the front wheels were unsupported.
    tune(
        lambda p, d, c: near(p, (0, 0.693, 0.754)) and d.x > 1.7,
        scale=(0.786, 1, 1),
        expected=1,
    )
    tune(
        lambda p, d, c: near(p, (None, -0.181, 0.614)),
        move=(0, -0.243, -0.025),
        expected=2,
    )
    tune(lambda p, d, c: near(p, (0, 0.443, 2.246)), remove=True, expected=1)
    tune(lambda p, d, c: near(p, (0, -1.039, 1.131)), remove=True, expected=1)
    tune(
        lambda p, d, c: p.y > 1.414 and abs(p.x) > 0.91 and d.z < 0.26,
        move=(0, 0.116, 0.104),
        expected=6,
    )
    paint_swatches({green: PAINT})
    # Arched bonnet narrows above a deep rolled seam.
    press(
        (0, -1.035, 0),
        [
            (0.751, 0.861, 1.513, 0.142),
            (0.855, 1.038, 1.656, 0.132),
            (1.376, 1.052, 1.711, 0.133),
            (1.423, 1.025, 1.695, 0.133),
            (1.514, 0.892, 1.63, 0.184),
            (1.555, 0.706, 1.543, 0.256),
            (1.576, 0.383, 1.433, 0.189),
        ],
        PAINT,
        n=5,
    )
    cyl((0, -1.312, 0.427), 0.093, 1.236, iron, X, n=12)
    box((0, -1.288, 0.478), (0.487, 0.284, 0.315), gun, 0.058)
    cyl((0, -1.09, 0.421), 0.033, 1.103, steel, X, n=8)
    # Rollbar and canopy.
    press(
        (0, 0.428, 0),
        [
            (2.202, 1.503, 1.236, 0.173),
            (2.243, 1.771, 1.446, 0.151),
            (2.296, 1.753, 1.431, 0.152),
            (2.343, 1.48, 1.268, 0.231),
            (2.351, 1.306, 1.141, 0.26),
        ],
        ivory,
    )
    tube(
        [
            (-0.416, 0.845, 1.075),
            (-0.416, 0.582, 2.096),
            (-0.411, 0.488, 2.209),
            (0.402, 0.488, 2.209),
            (0.416, 0.582, 2.096),
            (0.416, 0.845, 1.075),
        ],
        0.043,
        gun,
    )
    box((0, 0.864, 2.127), (0.916, 0.092, 0.139), iron, 0.019)
    for side, key in zip(sides, ("L", "R")):
        x = side * 0.571
        # Adjust smaller tires so that the bottom of all four lugs is on the same plane.
        relocate("Steer_" + key, (0, 0, -0.0132))
        for tag in ("Steer_" + key, "Wheel_" + key + "1"):
            motion(tag, "x")
            socket("Axle_" + tag.removeprefix("Wheel_"), hull(tag).pos)
        cyl((x, -1.312, 0.427), 0.128, 0.077, gun, X, n=10)
        stick((x, -1.312, 0.427), (side * 0.523, -1.091, 0.416), 0.04, iron)
        # Two accessible levels of grating and a grab rail.
        for u in row(5, 0.064):
            box((x, u - 0.425, 0.641), (0.302, 0.024, 0.017), ink, 0.005)
        box((side * 0.716, -0.443, 0.366), (0.223, 0.362, 0.065), iron, 0.023)
        for y in (-0.589, -0.292):
            beam((side * 0.664, y, 0.583), (side * 0.724, y, 0.383), 0.039, gun)
        tube(
            [
                (side * 0.537, -0.276, 0.944),
                (side * 0.619, -0.215, 1.182),
                (side * 0.614, -0.247, 1.383),
                (side * 0.509, -0.336, 1.396),
            ],
            0.022,
            brass,
        )
        with at((side * 0.531, -0.542, 1.196), (0, 0, side * P * 0.5)):
            cereal(O, 0.149)
        capsule(
            (side * 0.509, -1.638, 1.381),
            (side * 0.509, -0.405, 1.381),
            0.026,
            cream,
            n=8,
        )
        # Three-point rear implement linkage and lugs.
        beam(
            (side * 0.382, 0.866, 0.745),
            (side * 0.492, 1.58, 0.505),
            (0.081, 0.106),
            gun,
        )
        beam((side * 0.334, 1.171, 1.045), (side * 0.45, 1.356, 0.6), 0.057, steel)
        ring((side * 0.487, 1.61, 0.493), 0.059, 0.029, gun, X, 12, 6)
        stick(
            (side * 0.316, 1.174, 1.039), (side * 0.053, 1.583, 0.972), 0.034, iron, n=8
        )
        box((side * 0.368, 1.048, 1.023), (0.177, 0.328, 0.139), gun)
        socket("Implement_" + key, (side * 0.487, 1.61, 0.493))
        # Rear canopy lamps and small amber position markers.
        disk((side * 0.321, 0.933, 2.137), 0.073, 0.116, gun, n=12)
        disk((side * 0.321, 0.998, 2.137), 0.056, 0.035, lamp, n=12)
        box((side * 0.723, -0.213, 2.25), (0.134, 0.066, 0.059), orange, 0.023)
    ring((0, 1.594, 0.966), 0.064, 0.025, gun, X, 12, 6)
    socket("Implement_Top", (0, 1.594, 0.966))
    socket("Seat", (0, 0.391, 1.265))
    socket("Roof", (0, 0.432, 2.351))
    cyl((0, 1.271, 0.823), 0.086, 0.451, steel, Y)
    cyl((0, 1.263, 0.822), 0.139, 0.249, brass, Y)
    # Reflective orange triangle, black undercut, cream date stripe.
    with at((0, 0.934, 1.437), (0, 0, P)):
        box((0, 0.039, -0.107), (0.243, 0.134, 0.263), iron, 0.032)
        poly([(-0.251, 0.174), (0, -0.218), (0.251, 0.174)], 0, 0.052, cherry, F)
        poly([(-0.192, 0.141), (0, -0.151), (0.192, 0.141)], 0.03, 0.012, orange, F)
    with at((0, -0.119, 1.573), (-0.46, 0, 0)):
        cyl(O, 0.066, 0.097, gun)
        for a in (-P / 2, 0, P):
            stick(O, (0.247 * cos(a), 0.247 * sin(a), 0), 0.018, gun, n=6)
    cyl((-0.346, 0.291, 1.231), 0.022, 0.408, gun)
    ell((-0.346, 0.291, 1.438), 0.056, cherry)
    # Low amber cowl beacon on the passenger side.
    cyl((0.552, 0.848, 2.355), 0.097, 0.146, iron)
    cyl((0.552, 0.848, 2.489), 0.081, 0.149, orange, b=0.027)
    clear_moving(("Wheel_", "Steer_"))
    note(drive="rear", wheel_radius=0.786, front_radius=0.46)
    edit(
        "Cut back the rear steps, gave the front wheels a solid axle and tie rod, and fitted the hitch with three implement markers and a guarded power shaft"
    )
    edit(
        "Pressed olive bonnet with a wheat badge, a braced canopy, handrail, slow vehicle triangle and a working seat marker"
    )


def heavy_frame(ident, end):
    """Twin pressed rails. Wheel bearings stop behind the drum faces."""
    three = ident not in (10, 14)
    axles = (-1.778, 1.11, 2.226) if three else (-1.831, 1.63)
    r = 0.514
    for y in (-2.717, -1.107, 0.076, 1.461, end - 0.211):
        box((0, y, 0.775), (1.474, 0.135, 0.269), gun, 0.019)
    for s in sides:
        box(
            (s * 0.659, (end - 2.934) / 2, 0.746),
            (0.204, end + 2.934, 0.348),
            iron,
            0.028,
        )
        box(
            (s * 0.573, (end - 2.934) / 2, 0.826),
            (0.066, end + 2.931, 0.066),
            steel,
            0.012,
        )
    for s in sides:
        box((s * 0.551, -1.889, 1.022), (0.231, 1.619, 0.288), gun)
        if ident != 13:
            box(
                (s * 0.615, (end - 0.719) / 2, 1.016),
                (0.172, end + 0.477, 0.241),
                gun,
                0.021,
            )
    for j, y in enumerate(axles):
        cyl((0, y, r), 0.106, 1.64, gun, X, 0, n=10)
        ell((0, y, r), (0.237, 0.206, 0.178), iron)
        for s, key in zip(sides, ("L", "R")):
            tag = key + str(j + 1)
            p = (1.026 * s, y, r)
            socket("Axle_" + tag, p)
            with part("Wheel_" + tag, p), at(p, scale=(s, 1, 1)):
                tin_wheel(r, 0.368, ivory if ident in (9, 12, 14) else steel, True)
                if ident == 13:
                    cyl((0.176, 0, 0), 0.143, 0.091, chrome, X, 0.034, n=16)
                if ident == 9:
                    for k in range(17):
                        with at(rot=(T * k / 17, 0, 0)):
                            box(
                                (0.138, 0, 0.484),
                                (0.107, 0.089, 0.055),
                                tire,
                                0.008,
                                (0, -0.17, -0.141),
                            )
            motion("Wheel_" + tag, "x")
            cyl((s * 0.782, y, r), 0.211, 0.124, iron, X, n=14)
            for a in (-0.314, 0.314):
                box((s * 0.722, y + a, 0.549), (0.132, 0.081, 0.214), gun, 0.017)
            box((s * 0.702, y, 0.48), (0.147, 0.809, 0.065), tire, 0.029)
    stick((0, axles[0], 0.536), (0, axles[-1], 0.528), 0.074, iron, n=10)
    for s in sides:
        with at(scale=(s, 1, 1)):
            # Shallow curved wings above the tires with clipped rear corners.
            for i, (a, b) in enumerate(((axles[0], axles[0]), (axles[1], axles[-1]))):
                z = 0.541
                profile = [
                    (a - 0.638, z),
                    (a - 0.623, 0.806),
                    (a - 0.414, 1.035),
                    (a - 0.313, 1.109),
                    (b + 0.308, 1.109),
                    (b + 0.419, 1.047),
                    (b + 0.628, 0.812),
                    (b + 0.647, z),
                    (b + 0.566, z),
                    (b + 0.517, 0.757),
                    (b + 0.339, 0.981),
                    (b + 0.28, 1.035),
                    (a - 0.297, 1.035),
                    (a - 0.367, 0.97),
                    (a - 0.543, 0.744),
                    (a - 0.567, z),
                ]
                with at(rot=SIDE):
                    poly(profile, 1.004, 0.484, PAINT if i == 0 else iron)
                    tube([(y, h, 1.244) for y, h in profile[:8]], 0.022, gun, n=7)
                box(
                    (1.03, b + 0.61, 0.407),
                    (0.407, 0.069, 0.47),
                    rubber,
                    0.027,
                    (-0.065, 0, 0),
                )
                box((1.029, b + 0.626, 0.601), (0.443, 0.078, 0.082), gun, 0.018)
                if i:
                    box((1.031, b + 0.665, 0.37), (0.306, 0.016, 0.043), cream)
            # Steps tucked behind steering wheel, tank clamped to frame.
            for y in (-1.057, -0.711):
                box((0.959, y, 0.721), (0.123, 0.079, 0.736), iron, 0.019)
            for z in (0.431, 0.722, 0.986):
                box((1.042, -0.886, z), (0.359, 0.454, 0.067), steel, 0.021)
                for x in (1.05, 1.14, 1.193):
                    box((x, -0.886, z + 0.034), (0.024, 0.415, 0.011), seal, 0.003)
            cyl(
                (0.966, -0.013, 0.67),
                0.234,
                0.953,
                steel if ident != 13 else chrome,
                Y,
                0.046,
                n=16,
            )
            cyl((0.966, -0.174, 0.871), 0.063, 0.113, gun, n=10)
            for y in (-0.294, 0.302):
                cyl((0.966, y, 0.669), 0.241, 0.076, iron, Y, 0.011, n=16)
                box((0.807, y, 0.765), (0.22, 0.092, 0.359), gun)
            box((0.844, end - 0.059, 0.727), (0.53, 0.203, 0.309), iron, 0.054)
            with at((0.932, end + 0.066, 0.737), scale=0.962):
                tail_light(O)
            for z in (0.67, 0.804):
                disk(
                    (0.727, end + 0.055, z),
                    0.053,
                    0.061,
                    lamp if z < 0.7 else red,
                    n=10,
                )
            socket("Step_" + ("L" if s < 0 else "R"), (1.067, -0.884, 0.474))
    box((0, end - 0.113, 0.738), (1.74, 0.257, 0.325), iron, 0.062)
    box((0, end - 0.137, 0.456), (1.96, 0.146, 0.121), gun, 0.029)
    rear_serial((0, end + 0.038, 0.731), str(610 + ident))
    for s in sides:
        box((s * 0.581, end - 0.129, 0.542), (0.094, 0.136, 0.252), gun, 0.026)
        ring((s * 0.398, end + 0.074, 0.641), 0.079, 0.021, brass, Y, n=12, k=6)
        box((s * 0.398, end + 0.058, 0.711), (0.142, 0.141, 0.12), iron)
    if ident != 10:
        socket("Hitch", (0, end + 0.148, 0.526))
        box((0, end + 0.039, 0.534), (0.218, 0.228, 0.093), iron)
        cyl((0, end + 0.148, 0.541), 0.061, 0.112, steel)
    note(wheel_radius=0.514, drive="6x6" if ident == 9 else "rear")


def road_cab(ident, serial=None):
    """Round-corner cab with a substantial lower sill, low steps and a split windshield."""
    c = PAINT
    roof = ivory if ident in (9, 10, 11, 12) else (white if ident == 14 else c)
    belt = ivory if ident in (9, 10, 12) else petrol if ident in (11, 14) else chrome
    w = 2.316
    split = ident in (9, 10, 12)
    # Bottom of the cab is between the wheel wells and never covers the tires.
    press(
        (0, -1.856, 0),
        [
            (0.809, 1.472, 2.057, 0.117),
            (1.123, 1.527, 2.086, 0.156),
            (1.149, w - 0.052, 2.084, 0.173),
            (1.193, w, 2.128, 0.17),
            (1.736, w, 2.111, 0.173),
            (1.827, w - 0.078, 2.093, 0.183),
        ],
        c,
    )
    box((0, -2.672, 1.186), (w, 0.605, 0.867), c, 0.117, k=2)
    box(
        (0, -3.066, 0.774),
        (2.443, 0.384, 0.369),
        iron if ident in (9, 10, 11) else steel,
        0.084,
        k=2,
    )
    box((0, -3.166, 0.576), (1.469, 0.166, 0.091), gun, 0.036)
    if ident != 9:
        for s in sides:
            ring((s * 0.581, -3.273, 0.67), 0.073, 0.018, gold, Y, n=12, k=6)
            box((s * 0.581, -3.246, 0.738), (0.139, 0.081, 0.102), gun, 0.021)
        with at((0, -3.281, 0.754), (0, 0, P)):
            rear_serial(O, serial or str(610 + ident))
    # Radiator lip and centered fleet crest.
    flat_panel(
        (0, -2.981, 1.312), 1.363, 0.719, 0.154, 0.155, gun if ident == 9 else chrome
    )
    flat_panel((0, -3.061, 1.309), 1.297, 0.647, 0.055, 0.124, ink)
    for j, z in enumerate(row(5, 0.107)):
        box(
            (0, -3.098, 1.303 + z),
            (1.218 - 0.016 * j, 0.032, 0.042),
            gun if ident == 9 else steel,
            0.014,
        )
    disk((0, -3.141, 1.353), 0.162, 0.082, petrol)
    ring((0, -3.184, 1.353), 0.141, 0.018, brass, Y, 16, 6)
    sunburst((0, -3.195, 1.352), 0.109)
    z = 2.173
    press(
        (0, -1.817, 0),
        [
            (2.539, 2.126, 1.953, 0.157),
            (2.597, 2.354, 2.051, 0.155),
            (2.691, 2.346, 2.079, 0.142),
            (2.764, 2.18, 1.906, 0.169),
            (2.787, 1.996, 1.721, 0.224),
        ],
        roof,
    )
    if split:
        for s in sides:
            window(
                (s * 0.469, -2.858, z),
                0.866,
                0.716,
                0.079,
                rot=(1.399, 0, 0),
                frame=c,
                thick=0.069,
            )
    else:
        window(
            (0, -2.858, z), 1.874, 0.721, 0.09, rot=(1.399, 0, 0), frame=c, thick=0.079
        )
    window(
        (0, -0.845, z), 1.731, 0.638, 0.088, rot=(-P / 2, 0, 0), frame=c, thick=0.106
    )
    # Visor is a thin rolled sheet and receives two little corner guides.
    box((0, -2.834, 2.574), (2.147, 0.47, 0.086), roof, 0.041, (0.161, 0, 0), k=2)
    box((0, -2.891, 1.755), (2.081, 0.123, 0.107), belt, 0.034)
    for j, x in enumerate(row(5, 0.336)):
        box(
            (x, -2.832, 2.681),
            (0.144, 0.114, 0.083),
            lamp if j in (1, 2, 3) else orange,
            0.031,
        )
    for s in sides:
        with at(scale=(s, 1, 1)):
            with at((0.897, -2.966, 1.297)):
                flat_panel(O, 0.418, 0.518, 0.119, 0.109, iron)
                if split:
                    face_lamp((0, -0.104, 0.039), 0.146)
                    flat_panel((0, -0.074, -0.171), 0.237, 0.069, 0.047, 0.031, orange)
                else:
                    flat_panel((0, -0.072, 0.041), 0.333, 0.239, 0.056, 0.053, lamp)
                    for x in row(3, 0.079):
                        box((x, -0.107, 0.044), (0.018, 0.013, 0.206), cream, 0.005)
                    flat_panel((0, -0.072, -0.157), 0.287, 0.068, 0.047, 0.019, orange)
            flat_panel(
                (0.921, -3.263, 0.764),
                0.265,
                0.114,
                0.038,
                0.036,
                lamp if ident not in (9, 11) else gold,
            )
            capsule(
                (1.002, -2.799, 1.753), (0.993, -2.68, 2.597), 0.128, c, 0.099, n=10
            )
            box((1, -0.912, 2.177), (0.232, 0.208, 0.862), c, 0.092, k=2)
            window((1.083, -1.816, z), 1.73, 0.699, 0.077, 0.13, SIDE, c, 0.073)
            stick((1.085, -2.332, 1.826), (1.085, -2.264, 2.511), 0.028, petrol, n=8)
            box((1.067, -1.811, 1.751), (0.188, 1.924, 0.127), c, 0.041)
            box((1.158, -1.834, 1.736), (0.042, 1.922, 0.103), belt, 0.013)
            with at((1.151, -1.804, 1.42), SIDE):
                flat_panel(O, 1.622, 0.571, 0.032, 0.072, seal, Z)
                flat_panel((0, 0, 0.017), 1.594, 0.543, 0.027, 0.061, c, Z)
                flat_panel(
                    (0.02, -0.052, 0.036), 1.287, 0.295, 0.02, 0.049, tone(c, 0.85), Z
                )
            # Fleet numbers are never mirrored.
            handles(1.211, -1.28, 1.622, 1)
            tube(
                [
                    (1.141, -0.931, 1.218),
                    (1.236, -0.896, 1.273),
                    (1.246, -0.903, 1.814),
                    (1.219, -0.941, 1.881),
                    (1.063, -0.942, 1.914),
                ],
                0.024,
                chrome,
                n=7,
            )
            for h in (1.823, 2.247):
                tube(
                    [
                        (1.113, -2.491, h),
                        (1.223, -2.511, h + 0.048),
                        (1.362, -2.578, h + 0.062),
                    ],
                    0.022,
                    gun,
                )
            box((1.354, -2.608, 2.094), (0.201, 0.113, 0.578), iron, 0.048, k=2)
            flat_panel((1.353, -2.541, 2.191), 0.162, 0.312, 0.022, 0.045, iceblue, Y)
            flat_panel((1.353, -2.541, 1.929), 0.162, 0.135, 0.022, 0.029, steel, Y)
            box((1.161, -2.633, 1.288), (0.042, 0.232, 0.084), orange, 0.02)
            # Upright bolstered seats and dashboard.
            box((0.494, -1.371, 1.592), (0.713, 0.541, 0.159), leather, 0.064)
            box(
                (0.494, -1.143, 1.914),
                (0.722, 0.201, 0.777),
                leather,
                0.095,
                (-0.131, 0, 0),
                k=2,
            )
            box((0.494, -1.097, 2.251), (0.498, 0.223, 0.236), saddle, 0.091, k=2)
            stick((0.269, -2.976, 1.789), (0.567, -2.935, 1.944), 0.018, gun, n=8)
            stick((0.21, -2.931, 1.892), (0.834, -2.911, 1.988), 0.016, rubber, n=7)
        with at((s * 1.202, -1.788, 1.366), (0, 0, s * P / 2)):
            digits(O, serial or str(610 + ident), 0.144, belt)
        socket("Seat" if s < 0 else "Passenger", (s * 0.494, -1.399, 1.812))
    box((0, -2.598, 1.806), (1.901, 0.476, 0.134), navy, 0.058, k=2)
    with at((-0.511, -2.219, 1.907), (0.821, 0, 0)):
        ring(O, 0.23, 0.029, seal, n=20, k=6)
        for a in (0, P, 1.5 * P):
            stick(O, (0.231 * cos(a), 0.231 * sin(a), 0), 0.019, steel, n=6)
        cyl(O, 0.062, 0.095, gun)
    stick((-0.51, -2.514, 1.639), (-0.511, -2.219, 1.907), 0.055, iron)
    socket("Roof", (0, -1.806, 2.787))
    edit(
        "Rebuilt the cab around open wheel wells, cut split steps, recessed the door handles and set the rotating hub markers at the wheel centers"
    )


def heavy_truck(ident):
    end = {9: 3.042, 10: 2.595, 11: 3.184, 12: 3.786, 13: 3.051, 14: 3.106}[ident]
    heavy_frame(ident, end)
    road_cab(ident)
    if ident == 9:
        expedition(end)
    elif ident == 10:
        recovery(end)
    elif ident == 11:
        hydraulic(end)
    elif ident == 12:
        timber_haul(end)
    elif ident == 13:
        prime(end)
    elif ident == 14:
        coldchain(end)
    clear_moving(
        (
            "Wheel_",
            "ColdDoor_",
            "Tailgate",
            "Tow_",
            "Outrigger_",
            "Crane_Slew",
            "Condenser_",
        )
    )


def snowflake(p, r, c):
    with at(p, scale=r):
        for j in range(6):
            with at(rot=(0, 0, j * T / 6)):
                stick(O, (0, 0.963, 0), 0.047, c, n=6)
                for s in sides:
                    stick((0, 0.562, 0), (0.249 * s, 0.752, 0), 0.046, c, n=6)
        ring(O, 0.238, 0.05, c, Z, 6, 5)


def coldchain(end):
    # Continuous load space from the rubber threshold to the air return.
    front = -0.721
    y = (front + end) * 0.5
    d = end - front
    box((0, y, 1.187), (2.366, d, 0.124), steel, 0.041)
    box((0, y, 1.253), (2.193, d - 0.031, 0.023), fog, 0.008)
    box((0, front + 0.052, 2.307), (2.353, 0.14, 2.326), white, 0.052)
    box((0, y, 3.458), (2.403, d + 0.02, 0.147), white, 0.064, k=2)
    for x in row(3, 0.491):
        box((x, y, 3.374), (0.136, d - 0.266, 0.044), cream, 0.011)
    for t, key in zip(sides, ("L", "R")):
        box((t * 1.134, y, 2.329), (0.121, d, 2.298), white, 0.04, k=2)
        box((t * 1.199, y, 1.625), (0.023, d - 0.042, 0.29), teal, 0.007)
        box((t * 1.199, y, 1.825), (0.018, d - 0.044, 0.059), sky, 0.007)
        for u in (front + 0.075, end - 0.064):
            box((t * 1.184, u, 2.355), (0.087, 0.109, 2.24), chrome, 0.027)
            for z in (1.396, 3.299):
                box((t * 1.228, u, z), (0.032, 0.098, 0.129), orange, 0.014)
        for u in row(5, 0.754):
            box((t * 1.194, y + u, 1.354), (0.045, 0.252, 0.077), orange, 0.019)
        # Double skin and cargo restraint runners inside.
        for z in (1.563, 2.281, 2.896):
            box((t * 1.071, y, z), (0.038, d - 0.138, 0.064), gun, 0.012)
        with at((t * 1.212, y, 2.605), SIDE, (1, 1, t)):
            disk((0, 0, 0.009), 0.623, 0.028, ice, n=30, axis=Z)
            disk((0, 0, 0.031), 0.516, 0.022, "3b89bb", n=30, axis=Z)
            snowflake((0, 0, 0.055), 0.44, white)
        # The hinge pin sits behind the door, clearing the pillars as it opens.
        x = t * 1.135
        p = (x, end + 0.178, 2.313)
        with part("ColdDoor_" + key, p):
            box((t * 0.585, end + 0.096, 2.314), (1.148, 0.118, 2.338), ice, 0.035)
            flat_panel(
                (t * 0.588, end + 0.155, 2.317), 1.012, 2.226, 0.028, 0.039, white, Y
            )
            gasket(
                (t * 0.588, end + 0.172, 2.317), 1.034, 2.244, 0.055, 0.012, petrol, Y
            )
            for z in (1.403, 2.335, 3.22):
                box((t * 1.028, end + 0.185, z), (0.258, 0.05, 0.11), steel, 0.016)
                cyl((x, end + 0.194, z), 0.042, 0.147, gun, n=10)
                bolt((t * 0.956, end + 0.215, z), 0.018, Y, iron)
            cyl((t * 0.317, end + 0.249, 2.319), 0.028, 2.194, gun, n=10)
            for z in (1.283, 2.943, 3.311):
                box((t * 0.315, end + 0.204, z), (0.154, 0.089, 0.111), steel, 0.018)
                cyl((t * 0.317, end + 0.248, z), 0.041, 0.107, steel, n=10)
            box((t * 0.492, end + 0.211, 1.87), (0.307, 0.136, 0.124), gun, 0.021)
            capsule(
                (t * 0.308, end + 0.283, 1.869),
                (t * 0.691, end + 0.303, 1.869),
                0.026,
                chrome,
                n=8,
            )
            box((t * 0.666, end + 0.241, 1.873), (0.082, 0.159, 0.092), brass)
            socket("Latch_" + key, (t * 0.554, end + 0.311, 1.869))
            box((t * 0.765, end + 0.179, 1.381), (0.318, 0.045, 0.086), red, 0.02)
        motion("ColdDoor_" + key, "y", [-116, 0] if t > 0 else [0, 116])
        # Wide radiator inlet with two individually turning, swept fans.
        a = (t * 0.369, -1.293, 3.185)
        disk((a[0], -1.199, a[2]), 0.281, 0.107, navy, n=20)
        ring((a[0], -1.253, a[2]), 0.264, 0.029, gun, Y, n=20, k=6)
        with part("Condenser_" + key, a), at(a):
            for k in range(6):
                with at(rot=(0, k * T / 6, 0)):
                    ell(
                        (0.016, 0, 0.119),
                        (0.057, 0.021, 0.102),
                        steel,
                        (0, 0.344, -0.282),
                        n=8,
                        m=5,
                    )
            cyl(O, 0.061, 0.076, iron, Y)
        motion("Condenser_" + key, "z")
    box((0, -0.949, 3.188), (1.727, 0.519, 0.687), white, 0.106, k=2)
    box((0, -1.187, 3.188), (1.525, 0.084, 0.582), ice, 0.037, k=2)
    box((0, -0.864, 2.844), (1.438, 0.265, 0.144), gun)
    # Ribbed aluminum threshold.
    box((0, end - 0.017, 1.225), (2.152, 0.094, 0.061), chrome, 0.009)
    socket("Deck", (0, y + 0.059, 1.2645))
    note(deck_m=[2.088, 3.592], bay_height_m=2.061)
    edit(
        "Hollow insulated box with a clear loading sill, three rails inside each wall and rear seals fitted to two outward swinging doors"
    )
    edit(
        "Deep blue ice roundel, reversing reflectors, lock rods with handles and paired spinning condenser fans"
    )


def expedition(end):
    # Rolled canvas sides kept above head height. Leave the bed clear.
    tail_bay(2.367, -0.531, end, 1.239, PAINT, 0.536, True, honey)
    for j, y in enumerate((-0.388, 0.66, 1.706, 2.819)):
        tube(
            [
                (-1.085, y, 1.711),
                (-1.085, y, 2.623),
                (-0.973, y, 2.803),
                (-0.876, y, 2.832),
                (0.897, y, 2.832),
                (0.976, y, 2.804),
                (1.085, y, 2.623),
                (1.085, y, 1.711),
            ],
            0.048,
            cream,
            n=8,
        )
        for s in sides:
            box((s * 1.119, y, 1.703), (0.143, 0.139, 0.24), petrol, 0.017)
            bolt((s * 1.204, y, 1.694), 0.029, X, brass)
    # A slight sag between hoops changes the silhouette.
    cols = [-0.494, -0.388, 0.126, 0.66, 1.162, 1.706, 2.248, 2.819, 2.91]
    paths = []
    for u, y in enumerate(cols):
        sag = [0.04, 0, 0.076, 0, 0.083, 0, 0.069, 0, 0.044][u]
        cross = [
            (-1.174, 2.525),
            (-1.152, 2.65),
            (-1.018, 2.853),
            (-0.919, 2.902),
            (-0.504, 2.935),
            (0, 2.957),
            (0.516, 2.934),
            (0.919, 2.907),
            (1.019, 2.853),
            (1.162, 2.65),
            (1.173, 2.525),
        ]
        shape = [(x, y, z - sag) for x, z in cross]
        paths.append(shape + [(x, y, z - 0.039) for x, y, z in reversed(shape)])
    skin(paths, "be915c")
    for t, key in zip(sides, ("L", "R")):
        x = 1.152 * t
        capsule((x, -0.423, 2.487), (x, 2.841, 2.487), 0.116, "9d6844", n=12)
        for u in (-0.384, 0.663, 1.716, 2.796):
            cyl((x, u, 2.489), 0.126, 0.082, umber, Y, 0.006, n=12)
            box((x + t * 0.117, u, 2.493), (0.039, 0.091, 0.112), brass, 0.013)
        for j, y in enumerate((-0.014, 1.125, 2.263)):
            with at((1.173 * t, y, 1.454), SIDE):
                flat_panel((0, 0, t * 0.016), 0.877, 0.279, 0.035, 0.042, "2f6e67", Z)
                flat_panel((0, 0, t * 0.034), 0.804, 0.216, 0.026, 0.032, "41978a", Z)
        # Roof basket with a sleeping roll and stove chest.
        box((t * 0.861, -1.746, 2.827), (0.162, 1.337, 0.172), gun)
        tube(
            [
                (t * 0.99, -2.336, 2.829),
                (t * 0.99, -2.267, 3.076),
                (t * 0.99, -2.161, 3.151),
                (t * 0.99, -1.109, 3.151),
                (t * 0.99, -1.008, 2.799),
            ],
            0.028,
            steel,
        )
        disk((t * 0.923, -2.493, 2.916), 0.132, 0.187, iron, n=16)
        face_lamp((t * 0.923, -2.613, 2.916), 0.106)
        box(
            (t * 0.591, -3.281, 1.021),
            (0.126, 0.259, 0.964),
            iron,
            0.027,
            (0.137, 0, 0),
        )
        ring((t * 0.894, -3.378, 0.578), 0.102, 0.028, orange, Y, n=12, k=6)
        box((t * 0.894, -3.316, 0.641), (0.134, 0.169, 0.128), gun)
    tube(
        [
            (-1.068, -3.128, 1.13),
            (-0.871, -3.257, 1.046),
            (-0.697, -3.263, 1.032),
            (-0.542, -3.222, 1.501),
            (-0.466, -3.22, 1.579),
            (0.466, -3.22, 1.579),
            (0.542, -3.222, 1.501),
            (0.697, -3.263, 1.032),
            (0.871, -3.257, 1.046),
            (1.068, -3.128, 1.13),
        ],
        0.037,
        steel,
        n=9,
    )
    box((0, -1.885, 2.902), (2.066, 1.317, 0.091), gun)
    with at((0.341, -1.441, 3.118), (0.01, 0, -0.044)):
        capsule((-0.497, 0, 0), (0.386, 0, 0), 0.204, "9c6547", n=14)
        for t in sides:
            cyl((t * 0.306, 0, 0), 0.216, 0.077, sand, X, 0.014, n=14)
            box((t * 0.306, -0.212, 0.038), (0.092, 0.054, 0.061), brass)
    # Spare carried horizontally, lashed to the basket.
    with at((-0.348, -1.97, 3.116), (0, P / 2, 0)):
        lathe(
            O,
            [
                (0.231, -0.121),
                (0.34, -0.152),
                (0.452, -0.137),
                (0.512, -0.092),
                (0.514, 0.101),
                (0.487, 0.139),
                (0.328, 0.161),
                (0.231, 0.131),
            ],
            rubber,
            22,
            X,
            False,
            True,
        )
        cyl(O, 0.233, 0.231, cream, X)
        cyl((-0.144, 0, 0), 0.089, 0.147, steel, X, n=12)
        for j in range(20):
            with at(rot=(j * T / 20, 0, 0)):
                box((0, 0, 0.514), (0.224, 0.046, 0.023), tire, 0)
    with at((0.552, -2.118, 3.081)):
        box(O, (0.516, 0.44, 0.289), red, 0.05)
        for x in (-0.161, 0.161):
            box((x, 0, 0), (0.056, 0.457, 0.311), umber, 0.023)
    with at((0, -3.344, 0.995), scale=0.878):
        winch(O, 1.03, 0.179)
    # Black protected intake.
    tube(
        [
            (-1.127, -1.017, 1.467),
            (-1.262, -0.999, 1.569),
            (-1.262, -0.955, 2.566),
            (-1.222, -1.008, 2.861),
            (-1.212, -1.142, 2.919),
        ],
        0.061,
        iron,
    )
    box((-1.211, -1.161, 2.928), (0.197, 0.28, 0.181), gun, 0.061)
    for z in row(3, 0.037):
        box((-1.215, -1.307, 2.932 + z), (0.152, 0.039, 0.016), ink)
    note(deck_m=[2.036, 3.211], bay_height_m=1.41, drive="6x6")
    edit(
        "Canvas canopy cut to four bows with a shallow sag, rolled curtains and leather holdbacks. Added a roof basket, stove chest, lashed spare, raised intake and brush guard"
    )
    edit(
        "Left the timber floor clear and hinged the tail for loading beneath the awning"
    )


def timber_haul(end):
    # Open log cradle with heel stakes and a headboard guarding the cab.
    a, b = -0.461, end
    planks((0, (a + b) / 2, 1.179), (2.179, b - a, 0.109), board(oak), 9)
    for t in sides:
        box((1.113 * t, (a + b) / 2, 1.159), (0.119, b - a, 0.163), iron, 0.028)
        tube(
            [
                (t * 1.064, -0.491, 1.174),
                (t * 1.064, -0.491, 2.786),
                (t * 0.918, -0.491, 3.047),
                (t * 0.038, -0.491, 3.047),
            ],
            0.087,
            PAINT,
        )
        stack((t * 1.106, -0.66, 0.951), 2.24, gun)
        with at((1.121 * t, 1.405, 1.144), SIDE, (1, 1, t)):
            for y in (-1.613, -0.478, 0.527, 1.514):
                box((y, 0, 0.072), (0.219, 0.062, 0.039), orange)
    for x in row(7, 0.247):
        box((x, -0.477, 2.161), (0.077, 0.081, 1.684), gun, 0.014)
    for z in (1.383, 1.815, 2.885):
        box((0, -0.513, z), (2.051, 0.094, 0.151), iron, 0.021)
    for x in row(2, 1.431):
        cyl((x, -0.498, 3.058), 0.156, 0.237, iron, Y)
        disk((x, -0.632, 3.058), 0.112, 0.049, lamp, n=12)
    for j, y in enumerate((-0.073, 1.587, 3.416)):
        box((0, y, 1.296), (2.494, 0.208, 0.127), gold)
        box((0, y, 1.374), (2.162, 0.22, 0.051), ink, 0.011)
        for t, key in zip(sides, ("L", "R")):
            with at((t * 1.102, y, 1.262), (0, 0.058 * t, 0)):
                press(
                    O,
                    [
                        (0.012, 0.204, 0.207, 0.028),
                        (1.48, 0.151, 0.149, 0.02),
                        (1.738, 0.12, 0.119, 0.02),
                    ],
                    "e6a039",
                )
                box((0, 0, 1.607), (0.14, 0.144, 0.219), cherry, 0.011)
                box((0, 0, 1.65), (0.149, 0.147, 0.049), cream)
                box((0, 0, 0.137), (0.229, 0.296, 0.363), iron, 0.025)
                bolt((t * 0.127, 0, 0.15), 0.052, X)
                ring((0, 0, 1.798), 0.074, 0.026, gun, X, 12, 6)
                socket("Top_" + key + str(j + 1), (0, 0, 1.79))
            with at((t * 1.262, y, 1.345), scale=(t, 1, 1)):
                cyl(O, 0.097, 0.154, gun, X)
                ring((0.082, 0, 0), 0.087, 0.015, steel, X, 12, 6)
                # A loop of actual alternating links hangs just outside the tires.
                for k in range(12):
                    a = P * (k / 11)
                    with at(
                        (0.068, 0.068 * cos(a), -0.048 - 0.348 * sin(a)),
                        (a, 0, 0),
                        (0.95, 0.68, 1.19),
                    ):
                        ring(
                            O,
                            0.046,
                            0.012,
                            gun if k % 2 else steel,
                            X if k % 2 else Y,
                            8,
                            4,
                        )
            socket("Chain_" + key + str(j + 1), (1.324 * t, y, 1.345))
    socket("Deck", (0, 1.662, 1.3995))
    note(deck_m=[1.94, 3.68])
    edit(
        "Reprofiled log bolsters with raised pads and chain tensioners, tapered marked stakes and tie eyes. Added a full grille to protect the cab and rear working lamps"
    )


def prime(end):
    # A sleeper with a swept crown and kick-outs in the streamlining.
    press(
        (0, -0.314, 0),
        [
            (0.902, 1.898, 0.986, 0.117),
            (1.127, 2.247, 1.112, 0.127),
            (2.778, 2.23, 1.117, 0.138),
            (3.21, 2.093, 1.099, 0.135),
            (3.307, 1.924, 1.011, 0.201),
        ],
        PAINT,
    )
    press(
        (0, -1.319, 0),
        [
            (2.662, 2.214, 2.751, 0.201),
            (2.816, 2.264, 2.666, 0.217, 0.078),
            (3.169, 2.179, 1.931, 0.221, 0.374),
            (3.327, 2.033, 1.567, 0.209, 0.552),
            (3.362, 1.719, 1.31, 0.242, 0.638),
        ],
        PAINT,
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            with at((1.123, -0.359, 2.345), SIDE):
                flat_panel(O, 0.697, 0.401, 0.064, 0.124, iron, Z)
                flat_panel((0, 0, 0.037), 0.606, 0.289, 0.031, 0.091, pane, Z)
                box((0, 0, 0.051), (0.032, 0.29, 0.023), steel)
                flat_panel(
                    (0.082, -0.913, 0.002), 0.518, 0.743, 0.058, 0.063, "254d76", Z
                )
                flat_panel(
                    (0.082, -0.913, 0.021), 0.491, 0.714, 0.046, 0.052, "3c75a8", Z
                )
                box((0.08, -0.747, 0.062), (0.143, 0.061, 0.044), chrome)
            # Silver bird motif flowing back from the door numbers.
            with at(rot=SIDE):
                poly(
                    [
                        (-1.564, 1.394),
                        (-0.993, 1.476),
                        (-0.993, 1.395),
                        (-1.191, 1.385),
                    ],
                    1.19,
                    0.029,
                    white,
                )
                poly(
                    [
                        (-0.993, 1.476),
                        (-0.662, 1.983),
                        (0.068, 2.012),
                        (-0.617, 1.861),
                        (-0.993, 1.395),
                    ],
                    1.127,
                    0.028,
                    white,
                )
                poly(
                    [(-0.932, 1.307), (-0.546, 1.748), (0.101, 1.874), (-0.533, 1.63)],
                    1.126,
                    0.034,
                    sky,
                )
            # Vertical insulated stacks with flared, turned-out cut tips.
            cyl((1.102, 0.264, 1.812), 0.122, 1.599, chrome)
            cyl((1.102, 0.264, 2.592), 0.079, 1.292, gun)
            tube(
                [
                    (1.102, 0.264, 3.221),
                    (1.103, 0.264, 3.42),
                    (1.127, 0.314, 3.49),
                    (1.164, 0.411, 3.572),
                ],
                0.077,
                chrome,
                n=12,
            )
            for z in (1.315, 2.316):
                cyl((1.102, 0.264, z), 0.139, 0.072, iron)
                box((0.998, 0.21, z), (0.302, 0.284, 0.062), gun)
            for z in row(7, 0.117):
                box((1.226, 0.264, 1.842 + z), (0.026, 0.113, 0.049), gun, 0.011)
            disk((1.169, 0.423, 3.579), 0.061, 0.022, ink, (0.037, 0.097, 0.082))
            beam((0.728, -2.173, 2.963), (0.713, -1.221, 3.273), 0.046, iron)
            stick((0.71, -1.63, 3.179), (0.718, -2.309, 3.067), 0.057, chrome, 0.103)
            disk((0.718, -2.342, 3.061), 0.093, 0.026, iron)
            # Rear hose connectors, each with a different free coil.
            box((0.399, 0.284, 1.973), (0.268, 0.131, 0.268), iron)
            disk((0.395, 0.369, 1.944), 0.083, 0.126, brass)
            path = [(0.396, 0.404, 1.947)]
            for j in range(47):
                a = 10 * P * j / 46
                path.append(
                    (0.397 + 0.076 * cos(a), 0.584 + 0.071 * sin(a), 1.913 - j * 0.014)
                )
            path += [(0.406, 0.553, 1.179), (0.393, 0.489, 1.119)]
            tube(path, 0.023, cherry if s < 0 else gold, n=6)
            socket("Air_" + ("L" if s < 0 else "R"), (0.393, 0.489, 1.119))
    box((0, 0.576, 1.041), (1.391, 0.578, 0.124), steel, 0.026)
    for u in row(9, 0.14):
        box((u, 0.591, 1.104), (0.061, 0.41, 0.026), gun, 0.008)
    box((0, 1.718, 0.951), (1.263, 1.215, 0.177), gun)
    for s in sides:
        cyl((s * 0.441, 1.728, 1.098), 0.152, 0.253, iron, X)
        bolt((s * 0.589, 1.728, 1.093), 0.086, X)
    # Fifth-wheel slot is cut through the whole saddle. No painted-on gap.
    with at((0, 1.669, 0)):
        contour = [
            (-0.558, 0.639),
            (-0.627, 0.517),
            (-0.622, -0.262),
            (-0.506, -0.497),
            (-0.313, -0.589),
            (0.328, -0.589),
            (0.519, -0.478),
            (0.634, -0.243),
            (0.632, 0.491),
            (0.566, 0.647),
            (0.316, 0.637),
            (0.118, 0.147),
            (0.119, -0.049),
            (0.046, -0.116),
            (-0.062, -0.114),
            (-0.118, -0.051),
            (-0.116, 0.146),
            (-0.321, 0.647),
        ]
        poly(contour, 1.193, 0.113, iron)
        for t in sides:
            box((t * 0.442, 0.006, 1.249), (0.172, 0.687, 0.019), gun, 0.009)
            box(
                (t * 0.273, -0.262, 1.253),
                (0.056, 0.296, 0.017),
                gun,
                0.008,
                (0, 0, -t * 0.383),
            )
            socket("Saddle_" + ("L" if t < 0 else "R"), (t * 0.429, 0, 1.2585))
    socket("FifthWheel", (0, 1.669, 1.2585))
    edit(
        "Sculpted a sloped sleeper fairing and a pair of swept exhaust stacks. Replaced the solid coupling disk with a slotted fifth wheel, trunnions, coiled air lines and skid pads"
    )


def field_beacon(p, wide=False):
    with at(p):
        if wide:
            box(O, (1.838, 0.293, 0.092), iron, 0.042, k=2)
            box((0, 0, 0.109), (1.746, 0.231, 0.177), cream, 0.069, k=2)
            for s in sides:
                box((s * 0.624, 0, 0.116), (0.578, 0.296, 0.211), orange, 0.086, k=2)
                box((s * 0.423, 0, -0.083), (0.179, 0.212, 0.133), gun, 0.021)
        else:
            cyl(O, 0.116, 0.107, iron)
            cyl((0, 0, 0.129), 0.091, 0.198, orange, b=0.041, n=12)
            ring((0, 0, 0.103), 0.093, 0.009, gilt, Z, 12, 5)


def safety_patch(p, w, h, back=gold, inkcol=ink, number=6):
    with at(p):
        box(O, (w, 0.033, h), back, 0.013)
        stripes((0, -0.021, 0), w * 0.983, h * 0.967, inkcol, number)


def suspended_hook(p, length=0.843, drop=0.842):
    # This upright is a child of the boom tip. A local counter-rotation
    # in the inspection helper keeps the cable vertical as the boom rises.
    with part("Crane_Head", p), at(p):
        with part("Crane_Line"):
            stick(O, (0, 0, -length), 0.018, iron, n=8)
        center = (0, 0, -length)
        with part("Crane_Hook", center), at(center):
            socket("Crane_End")
            disk(O, 0.124, 0.186, iron, n=14)
            for t in sides:
                box((0, t * 0.087, -0.067), (0.232, 0.081, 0.224), gold, 0.039)
                with at((0, t * 0.132, -0.095), (0, 0, P if t > 0 else 0)):
                    stripes(O, 0.188, 0.133, ink, 2)
                bolt((0, t * 0.128, 0.018), 0.042, Y, steel)
            cyl((0, 0, -0.211), 0.051, 0.14, gun)
            arc((0.086, 0, -0.331), 0.111, 0.037, steel, P * 0.72, T + 0.418, F, 16, 7)
            stick((0.018, 0, -0.235), (0.162, 0, -0.335), 0.016, gun, n=6)
            socket("Crane_Lift", (0.087, 0, -0.402))
    motion("Crane_Hook", "y", [-drop, max(0.031, length - 0.293)], "slide")
    note(
        tethers=[dict(part="Crane_Line", end="Crane_End", length=length)],
        counterturn={"Crane_Head": "Crane_Boom"},
    )


def recovery(end):
    # Two pivot ears, common crossbar, working tow shoes.
    field_beacon((0, -1.944, 2.904), True)
    box((0, 1.018, 1.19), (2.343, 3.127, 0.142), iron)
    for s, key in zip(sides, ("L", "R")):
        x = s * 0.904
        box((x, 0.946, 1.474), (0.528, 3.022, 0.564), PAINT, 0.083, k=2)
        box((x, 0.968, 1.762), (0.549, 2.935, 0.083), coal, 0.034)
        for y in (0.012, 0.981, 1.952):
            with at((s * 1.173, y, 1.459), SIDE, (1, 1, s)):
                flat_panel(O, 0.887, 0.463, 0.033, 0.053, iron, Z)
                flat_panel((0, 0, 0.022), 0.852, 0.432, 0.024, 0.047, "ed9a23", Z)
                flat_panel((0, 0.053, 0.047), 0.228, 0.079, 0.024, 0.024, gun, Z)
                box((0, 0.061, 0.069), (0.156, 0.029, 0.04), steel)
        box((x, 2.44, 1.661), (0.289, 0.088, 0.099), red)
        with at((s * 0.901, 2.485, 1.421), (0, 0, P)):
            safety_patch(O, 0.474, 0.254, ivory, cherry, 4)
        rear = (x, -0.465, 2.436)
        beam((x, -0.462, 1.619), rear, (0.099, 0.084), gun)
        disk(rear, 0.136, 0.231, gun, n=12)
        disk((x, -0.341, 2.436), 0.096, 0.03, lamp, n=12)
        # Recovery ladders nested in the body boxes.
        for t in range(3):
            beam(
                (x - 0.221, 0.473 + t * 0.442, 1.819),
                (x + 0.221, 0.473 + t * 0.442, 1.819),
                0.05,
                gun,
            )
    box((0, -0.464, 2.244), (2.016, 0.102, 0.177), gun)
    with at((0, -0.46, 2.251), (0, 0, P)):
        safety_patch((0, -0.062, 0), 1.482, 0.147)
    # A lifting cradle pivots behind the reinforced bumper.
    cyl((0, end + 0.277, 0.57), 0.121, 0.59, gun, X, n=12)
    for t in sides:
        beam(
            (t * 0.292, end - 0.119, 0.741), (t * 0.292, end + 0.277, 0.573), 0.126, gun
        )
    with part("Tow_Yoke", (0, end + 0.277, 0.57)):
        box((0, end + 0.833, 0.569), (0.328, 0.714, 0.174), PAINT, 0.028)
        lathe(
            (0, end + 0.277, 0.57),
            [(0.143, -0.201), (0.208, -0.201), (0.208, 0.201), (0.143, 0.201)],
            PAINT,
            18,
            X,
            False,
            True,
        )
        socket("Hitch", (0, end + 1.203, 0.652))
        box((0, end + 1.203, 0.574), (1.832, 0.201, 0.156), iron, 0.047)
        for t, key in zip(sides, ("L", "R")):
            p = (t * 0.699, end + 1.253, 0.581)
            with at(p):
                box(O, (0.434, 0.319, 0.191), gold, 0.032)
                box((0, 0.25, -0.047), (0.438, 0.318, 0.097), gun, 0.021)
                box((0, 0.409, -0.019), (0.441, 0.059, 0.143), gold, 0.012)
                cyl((0, 0.013, 0.134), 0.066, 0.113, iron)
                socket("Shoe_" + key, (0, 0.276, 0.005))
    motion("Tow_Yoke", "x", [-16, 32])
    cyl((0, 0.269, 1.299), 0.551, 0.119, steel, n=16)
    with part("Crane_Slew", (0, 0.269, 1.372)):
        cyl((0, 0.269, 1.434), 0.559, 0.121, gun, n=16)
        for s in sides:
            beam(
                (s * 0.428, 0.012, 1.485),
                (s * 0.428, 0.287, 2.151),
                (0.19, 0.182),
                PAINT,
            )
            beam(
                (s * 0.428, 0.608, 1.485),
                (s * 0.428, 0.273, 2.154),
                (0.179, 0.19),
                PAINT,
            )
            cyl((s * 0.435, 0.269, 2.12), 0.199, 0.194, iron, X, n=14)
            bolt((s * 0.54, 0.269, 2.12), 0.062, X, brass)
        cyl((0, 0.269, 2.117), 0.081, 0.836, steel, X, n=12)
        with part("Crane_Boom", (0, 0.269, 2.117)):
            for t in sides:
                a = (t * 0.204, 0.243, 2.117)
                b = (t * 0.094, 3.143, 2.714)
                beam(a, b, (0.181, 0.244), PAINT, 0.032)
                beam(
                    (t * 0.293, 0.423, 2.172),
                    (t * 0.197, 3.044, 2.709),
                    0.064,
                    cream,
                    0.012,
                )
                tube(
                    [
                        (t * 0.179, 0.732, 2.569),
                        (t * 0.124, 2.815, 2.883),
                        (t * 0.103, 3.164, 2.883),
                    ],
                    0.017,
                    iron,
                )
                cyl((t * 0.083, 3.167, 2.712), 0.174, 0.147, gun, X, n=16)
            box((0, 2.916, 2.675), (0.593, 0.358, 0.299), iron, 0.059)
            winch((0, 0.691, 2.397), 0.591, 0.167)
            suspended_hook((0, 3.337, 2.708), 0.943, 0.781)
    motion("Crane_Boom", "x", [0, 36])
    motion("Crane_Slew", "y", [-9, 9])
    focus(
        "Tow_Yoke",
        "Raise forks for wheel pickup. At rest the crane line stays above the split tow shoes.",
    )
    edit(
        "Replaced the generic crane with a twin-rail recovery boom, level hook, telescoping cable, rear work lights, lockable side lockers and pivoting tow shoes"
    )


def hydraulic(end):
    # Swing clear of the cab and lift on an independently extending fly section.
    field_beacon((0.718, -1.564, 2.794))
    field_beacon((-0.718, -1.564, 2.794))
    box((0, 1.331, 1.221), (2.367, 3.711, 0.188), PAINT, 0.047)
    box((0, 1.338, 1.322), (2.229, 3.612, 0.043), gun, 0.011)
    for s, key in zip(sides, ("L", "R")):
        for j, y in enumerate((-0.323, 2.992)):
            x = s * 1.438
            lathe(
                (x, y, 0),
                [
                    (0.097, 0.568),
                    (0.151, 0.568),
                    (0.167, 0.592),
                    (0.167, 1.469),
                    (0.098, 1.469),
                ],
                gun,
                14,
                Z,
                False,
                True,
            )
            cyl((x, y, 1.351), 0.178, 0.251, PAINT, n=14)
            cyl((x, y, 1.479), 0.137, 0.033, gun, n=14)
            box((s * 1.089, y, 1.157), (0.681, 0.339, 0.257), iron, 0.029)
            with at((x, y, 1.291), (0, 0, s * P * 0.5)):
                safety_patch((0, -0.184, 0), 0.316, 0.258, gold, ink, 3)
            # Sleeves cover the join at the plate but remain clear at full travel.
            tag = "Outrigger_" + key + str(j + 1)
            with part(tag, (x, y, 0.338)):
                cyl((x, y, 0.402), 0.079, 0.56, steel)
                cyl((x, y, 0.068), 0.236, 0.124, iron, n=14)
                cyl((x, y, 0.145), 0.134, 0.129, red, n=14)
                socket("Jack_" + key + str(j + 1), (x, y, 0.006))
            motion(tag, "y", [0, 0.321], "slide")
        with at((1.029 * s, 0.853, 1.405), scale=(s, 1, 1)):
            box(O, (0.264, 1.113, 0.161), iron)
            for i, y in enumerate(row(5, 0.214)):
                p = (0.041, y, 0.243)
                stick(O if i == 2 else (0, y, 0), p, 0.023, chrome, n=7)
                ell(p, 0.048, cherry if i == 1 else ink, n=8, m=5)
        for y in (1.969, 2.746):
            tube(
                [(s * 0.831, y, 1.353), (s * 0.878, y, 1.674), (s * 1.048, y, 1.756)],
                0.025,
                steel,
            )
        stick((s * 1.048, 1.969, 1.756), (s * 1.048, 2.746, 1.756), 0.034, gun)
        for z in row(7, 0.156):
            box((s * 0.803, 2.328 + z, 1.351), (0.384, 0.083, 0.033), iron, 0.01)
        with at((s * 1.187, 1.593, 1.218), (0, 0, s * P / 2)):
            safety_patch(O, 2.554, 0.139, ivory, cherry, 11)
    # Stop the lower pedestal just below the rotating carousel.
    cyl((0, 0.561, 1.437), 0.591, 0.203, iron, n=22)
    ring((0, 0.561, 1.464), 0.58, 0.026, brass, Z, 20, 6)
    p = (0, 0.561, 1.549)
    with part("Crane_Slew", p):
        cyl((0, 0.561, 1.664), 0.576, 0.22, PAINT, n=20)
        box((0, 0.16, 2.041), (1.113, 0.62, 0.802), iron, 0.108, k=2)
        for t in sides:
            with at((0.508 * t, 0.143, 2.02), SIDE, (1, 1, t)):
                for z in row(4, 0.101):
                    box((0.009, z, 0.047), (0.351, 0.045, 0.037), gun, 0.011)
            beam(
                (0.32 * t, 0.679, 1.634),
                (0.323 * t, 0.568, 2.683),
                (0.214, 0.437),
                PAINT,
            )
            cyl((0.338 * t, 0.561, 2.702), 0.235, 0.225, PAINT, X, n=16)
            cyl((0.433 * t, 0.561, 2.702), 0.157, 0.093, iron, X, n=14)
            bolt((0.485 * t, 0.561, 2.702), 0.069, X, chrome)
        with part("Crane_Boom", (0, 0.561, 2.702)):
            box((0, 1.417, 2.703), (0.459, 2.304, 0.444), PAINT, 0.039)
            box((0, 2.441, 2.701), (0.524, 0.232, 0.51), iron, 0.037)
            for t in sides:
                with at((t * 0.239, 1.711, 2.713), (0, 0, t * P / 2)):
                    safety_patch(O, 1.136, 0.195, ivory, red, 6)
            winch((0, 0.682, 2.998), 0.437, 0.098)
            with part("Crane_Extension", (0, 2.397, 2.702)):
                box((0, 2.423, 2.702), (0.298, 2.282, 0.331), steel, 0.032)
                box((0, 3.452, 2.701), (0.369, 0.253, 0.407), orange, 0.042)
                cyl((0, 3.576, 2.701), 0.17, 0.39, iron, X, n=16)
                for t in sides:
                    bolt((0.206 * t, 3.576, 2.701), 0.075, X)
                suspended_hook((0, 3.744, 2.701), 0.764, 0.661)
    motion("Crane_Slew", "y", [-91, 91])
    motion("Crane_Boom", "x", [0, 57])
    motion("Crane_Extension", "z", [-1.16, 0], "slide")
    focus("Outriggers", "Raise for travel. Lower all four plates before lifting.")
    edit(
        "Built a separate turntable, boom, fly section, cable, hook and four sliding foot plates. Added side valve controls and tread plates with handholds"
    )
