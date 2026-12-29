"""Workshop steel and the rolling ladder frame. Primary rails run left to right."""

from refit import *
from decks import tie_loop, pad
from tackle import guide_plate
from towing import trailer_lamps


def tube_stock(p, length, w, h, t, c, direction=X):
    # Continuous inside wall. Ends are open right through, including the paint lip.
    with at(p, axes(direction)):
        x = length / 2
        press(
            O,
            [
                (-x, w - 0.006, h - 0.006, 0.012),
                (-x + 0.006, w, h, 0.014),
                (x - 0.006, w, h, 0.014),
                (x, w - 0.006, h - 0.006, 0.012),
                (x, w - 2 * t, h - 2 * t, 0.008),
                (-x, w - 2 * t, h - 2 * t, 0.008),
            ],
            c,
            n=3,
            closed=True,
        )


def punched(width, height, d, apw, aph, c, roundness=0.013):
    # Open bore between a pair of planar annuli. The profile also creates
    # the real inner side faces, so a bolt can go in from either side.
    outer = list(rim(width, height, 0.001, 3))
    inner = list(rim(apw, aph, roundness, 3))
    with at(rot=axes(F)):
        seq = [
            [(x, y, z) for x, y in profile]
            for profile, z in (
                (outer, -d / 2),
                (outer, d / 2),
                (inner, d / 2),
                (inner, -d / 2),
            )
        ]
        skin(seq, c, closed=True, flat=True)


def stock(i):
    l = 1.508
    m = l / 2
    c = [teal, iron, steel, "c97929", "37769f", "ae443d"][i]
    if i in (0, 4):
        tube_stock(O, l, 0.15, 0.15, 0.016, c)
        for s in sides:
            x = s * (m - 0.052)
            tube_stock((x, 0, 0), 0.059, 0.172, 0.174, 0.015, gun)
            if i == 0 or s < 0:
                cyl((x, 0, 0), 0.017, 0.196, steel, n=10)
                bolt((x, 0, 0.102), 0.031, Z, gun)
                bolt((x, 0, -0.103), 0.026, Z, brass)
            else:
                for t in sides:
                    cyl((x, 0.102 * t, 0), 0.041, 0.037, gun, Y, n=10)
                    bolt((x, t * 0.128, 0), 0.027, Y, gold)
        if i == 0:
            for x in (-0.412, 0.412):
                box((x, 0, 0.075), (0.023, 0.135, 0.004), gold, 0.001)
            for j in range(6):
                box(
                    (-0.316 + 0.039 * j, -0.075, 0.009),
                    (0.007, 0.006, 0.047 if j % 2 else 0.071),
                    cream,
                    0.001,
                )
    if i in (1, 2, 5):
        web_y = 0 if i == 5 else 0.061
        box((0, web_y, 0), (l, 0.029, 0.193), c, 0.008)
        for s in ([-1] if i == 2 else sides):
            box((0, 0, 0.099 * s), (l, 0.154, 0.026), c, 0.006)
        if i == 1:
            for j, x in enumerate(row(7, 0.207)):
                disk((x, 0.029, 0), 0.036, 0.041, steel, n=10)
                bolt((x, 0.001, 0), 0.024, F, iron)
                bolt((x, 0.079, 0), 0.021, F, steel)
        if i == 2:
            for x in (-0.659, -0.497, 0.497, 0.659):
                with at((x, 0, 0), SIDE):
                    poly(
                        [(-0.071, -0.092), (0.059, -0.092), (0.059, 0.076)],
                        0,
                        0.016,
                        gun,
                    )
            for x in (-0.563, 0.563):
                bolt((x, -0.032, -0.083), 0.018, Z, brass)
        if i == 5:
            for x in row(5, 0.354):
                box((x, 0, 0), (0.021, 0.136, 0.178), c, 0.004)
            for s in sides:
                for x in (-0.689, 0.689):
                    box((x, s * 0.067, 0), (0.164, 0.023, 0.171), gun)
                    for z in (-0.049, 0.049):
                        bolt((x, s * 0.081, z), 0.016, Y, steel)
    if i == 3:
        for x in row(8, l / 8):
            with at((x, 0, 0)):
                punched(l / 8 - 0.001, 0.134, 0.039, 0.112, 0.054, c, 0.026)
                socket("Slot_%02d" % round((x + 0.66) * 8 / l + 1), (0, 0, 0))
        for s in sides:
            box((0, 0.021, s * 0.068), (l, 0.101, 0.019), c, 0.005)
        note(slot_pitch=l / 8, opening_m=[0.112, 0.054])
    socket("A", (-m, 0, 0))
    if i == 4:
        with part("Slide", (0.951, 0, 0)):
            tube_stock((0.698, 0, 0), 1.152, 0.104, 0.105, 0.013, steel)
            tube_stock((1.264, 0, 0), 0.058, 0.145, 0.145, 0.021, gun)
            for k, x in enumerate(row(9, 0.044)):
                box(
                    (x + 1.003, -0.052, 0),
                    (0.009, 0.005, 0.066 if k % 4 == 0 else 0.037),
                    iron,
                    0.001,
                )
            socket("B", (1.293, 0, 0))
        motion("Slide", "x", [-0.411, 0.41], "slide")
        note(clearance=["Slide"])
    else:
        socket("B", (m, 0, 0))
    edit(
        [
            "Hollowed the box section, rolled the corners, and fitted steel end collars, cross pins and indexing marks",
            "Rebuilt the channel to a common span with inside socket heads, opposed nuts and a rolled web edge",
            "Cut a single L profile with four inset triangular gussets, foot fasteners and matching end markers",
            "Cut eight true rounded slots through the web and placed a mounting point at every station",
            "Ran a hollow aluminium spar through the bored outer housing, with a stop collar, etched increments and a moving end",
            "Re-sectioned the I beam with opposed web plates, paired shear bolts and five interior stiffeners",
        ][i]
    )


def truss(i):
    half = 1.184 if i == 6 else 0.897
    depth = 0.124
    c = gold if i == 6 else navy
    if i == 6:
        for v in sides:
            box((0, 0, 0.193 * v), (2 * half, depth, 0.063), c)
        for j, x in enumerate(row(12, (2 * half - 0.147) / 12)):
            s = (-1) ** j
            beam(
                (x - 0.092, 0, s * 0.188),
                (x + 0.092, 0, -s * 0.188),
                (0.043, 0.066),
                c,
                0.004,
            )
        for x in row(7, (2 * half - 0.147) / 6):
            for t in sides:
                for s in sides:
                    with at((x, s * 0.067, 0.167 * t)):
                        poly(
                            [
                                (-0.075, 0.048 * t),
                                (0.075, 0.048 * t),
                                (0.037, -0.033 * t),
                                (-0.032, -0.033 * t),
                            ],
                            0,
                            0.013,
                            gun,
                            F,
                        )
                        bolt((0, 0.013 * s, 0.017 * t), 0.015, Y, steel)
    else:
        a = (-half, 0, 0)
        b = (half, 0, 0.489)
        d = (half, 0, -0.489)
        for p, q in ((a, b), (b, d), (d, a)):
            beam(p, q, (0.097, 0.071), navy, 0.009)
        # Fixed webs over two faces and an exposed threaded tension brace.
        for s in sides:
            with at((0, s * 0.052, 0)):
                poly(
                    [
                        (-half - 0.015, 0.062),
                        (-half + 0.232, 0.096),
                        (-half + 0.232, -0.096),
                        (-half - 0.015, -0.062),
                    ],
                    0,
                    0.021,
                    steel,
                    F,
                )
                for t in sides:
                    poly(
                        [
                            (half - 0.281, t * 0.43),
                            (half + 0.021, t * 0.541),
                            (half + 0.021, t * 0.283),
                        ],
                        0,
                        0.023,
                        gun,
                        F,
                    )
                    bolt((half - 0.077, 0.017 * s, 0.433 * t), 0.025, Y, steel)
        cyl((0.107, 0, 0), 0.017, 1.511, steel, X, n=10)
        cyl((0.151, 0, 0), 0.031, 0.361, brass, X, n=8)
        for t in sides:
            cyl((0.151 + t * 0.194, 0, 0), 0.037, 0.032, iron, X, n=6)
    for s in sides:
        x = s * half
        if i == 6:
            box((x, 0, 0), (0.054, 0.201, 0.492), gun)
            for t in sides:
                bolt((x + s * 0.032, 0, t * 0.165), 0.027, X, brass)
        else:
            for z in ((0,) if s < 0 else (-0.491, 0.491)):
                disk((x, 0, z), 0.078, 0.167, gun)
                bolt((x, -0.091, z), 0.049, F, steel)
        socket("A" if s < 0 else "B", (x, 0, 0))
    if i == 7:
        for s in sides:
            socket("Leg_" + str(s + 1), (half, 0, s * 0.491))
    edit(
        "Pinned each change of rake with pressed fishplates on both faces and capped the truss with through-bolted shoes"
        if i == 6
        else "Built the diagonal brace between bearing eyes, with a central tensioner, hex jam nuts and cropped corner plates"
    )


def joint(i):
    c = [steel, "257471", gun][i - 8]
    arms = {8: (0, 1, 2), 9: (0, 1, 2, 3), 10: (0, 1)}[i]
    names = ("Right", "Up", "Left", "Down")
    for j in arms:
        with at(rot=(0, -j * pi * 0.5, 0)):
            tube_stock((0.182, 0, 0), 0.244, 0.145, 0.145, 0.017, c)
            tube_stock((0.281, 0, 0), 0.049, 0.17, 0.17, 0.018, gun)
            socket(names[j], (0.302, 0, 0))
            cyl((0.209, 0, 0), 0.023, 0.172, iron, Y, n=10)
            for t in sides:
                bolt((0.209, t * 0.091, 0), 0.026, Y, brass)
            if (j + 1) % 4 in arms:
                poly(
                    [(0.069, 0.068), (0.174, 0.068), (0.069, 0.174)],
                    0,
                    0.066,
                    tone(c, 0.76),
                    F,
                )
    box(O, (0.174, 0.191, 0.174), c, 0.023)
    for s in sides:
        disk((0, s * 0.103, 0), 0.081, 0.04, iron, n=12)
        bolt((0, s * 0.131, 0), 0.045, Y, steel)
    socket("Center")
    edit(
        [
            "Three-way T socket with an open bore in every arm, locking pins and paired internal webs",
            "Four-way cast saddle with hollow sockets and a surrounding set of structural webs",
            "90 degree elbow with matched open stock ends, a double-faced boss and one diagonal reinforcement",
        ][i - 8]
    )


def swivel():
    guide_plate((0, 0, 0.036), (0.491, 0.491, 0.072), iron, 0.023)
    cyl((0, 0, 0.098), 0.213, 0.051, gun, n=20)
    with part("Pivot", (0, 0, 0.127)):
        cyl((0, 0, 0.158), 0.194, 0.061, red, n=22)
        for x, y in circle(8):
            bolt((x * 0.157, y * 0.157, 0.196), 0.016, Z, steel)
        lathe(
            (0, 0, 0.19),
            [
                (0.044, -0.016),
                (0.104, 0),
                (0.091, 0.051),
                (0.068, 0.146),
                (0.041, 0.146),
            ],
            steel,
            16,
            Z,
            False,
            True,
        )
        box((0.127, 0, 0.188), (0.049, 0.013, 0.014), ivory, 0.003)
        socket("B", (0, 0, 0.336))
    motion("Pivot", "y")
    note(clearance=["Pivot"])
    socket("A")
    edit(
        "Fitted a hollow turning boss over a fixed bearing with radial cap bolts, index line and a lower mounting pattern"
    )


def hinge():
    cyl(O, 0.021, 0.397, steel, Y, n=12)
    for t in sides:
        bolt((0, t * 0.204, 0), 0.031, Y, gun)
    for s in sides:
        key = "Leaf" if s > 0 else "Fixed"

        def leaf(c, rows):
            box((s * 0.154, 0, -0.022), (0.177, 0.341, 0.039), c, 0.009)
            for y in rows:
                lathe(
                    (0, y, 0),
                    [(0.025, -0.043), (0.051, -0.043), (0.053, 0.041), (0.025, 0.041)],
                    c,
                    14,
                    Y,
                    False,
                    True,
                )
                box((s * 0.063, y, -0.017), (0.077, 0.071, 0.038), c, 0.006)
            for y in row(3, 0.123):
                cyl((s * 0.181, y, -0.001), 0.027, 0.013, steel, n=12)
                box(
                    (s * 0.181, y, 0.006), (0.028, 0.006, 0.003), iron, 0, (0, 0, 0.444)
                )
            socket("B" if s > 0 else "A", (s * 0.211, 0, -0.042))

        if s > 0:
            with part("Leaf"):
                leaf(orange, [0])
        else:
            leaf("c3542d", [-0.102, 0.102])
    motion("Leaf", "z", [0, 142])
    note(clearance=["Leaf"])
    edit(
        "Alternated hollow knuckles around a continuous hinge pin, inset the countersunk screw slots and provided 142 degrees of fold"
    )


def wish():
    p = (1.11, 0, 0.419)
    cyl(O, 0.061, 0.292, steel, Y, n=14)
    for t in sides:
        bolt((0, t * 0.151, 0), 0.042, Y, iron)
    with part("Swing"):
        for pos in (O, p):
            lathe(
                pos,
                [
                    (0.067, -0.111),
                    (0.123, -0.11),
                    (0.131, -0.097),
                    (0.131, 0.097),
                    (0.123, 0.11),
                    (0.067, 0.111),
                ],
                iron,
                18,
                Y,
                False,
                True,
            )
            for t in sides:
                ring(V(pos) + V((0, t * 0.114, 0)), 0.089, 0.014, brass, Y, 18, 6)
        profile = [
            (0.104, 0.073),
            (0.674, 0.131),
            (0.996, 0.431),
            (1.038, 0.326),
            (0.714, 0.019),
            (0.108, -0.057),
        ]
        for t in sides:
            poly(profile, t * 0.063, 0.034, red, F)
        beam((0.129, 0, -0.021), (0.983, 0, 0.331), 0.053, steel)
        beam((0.614, 0, 0.049), (0.383, 0, 0.127), (0.069, 0.127), gun)
        socket("B", p)
    motion("Swing", "z", [-21, 45])
    socket("A")
    note(clearance=["Swing"])
    edit(
        "Boxed the bent lever with two profiled cheeks and a diagonal tie, and pressed bronze lips onto both working through-bushes"
    )


def structure(i):
    if i < 6:
        return stock(i)
    if i < 8:
        return truss(i)
    if i < 11:
        return joint(i)
    if i == 11:
        return swivel()
    if i == 12:
        return hinge()
    if i == 13:
        return wish()
    if i == 14:
        return chassis()
    if i == 15:
        return cage()
    if i == 16:
        return basket_roof()
    if i == 17:
        return tow_bar()
    raise ValueError(i)


def running_beam(y, j):
    axle = 0.38
    cyl((0, y, axle), 0.061, 1.457, iron, X, n=12)
    ell((0, y, axle), (0.196, 0.171, 0.164), gun, n=16)
    for s in sides:
        key = ("L" if s < 0 else "R") + str(j)
        x = 0.638 * s
        for t in sides:
            beam(
                (x * 0.68, y + t * 0.473, 0.6),
                (x * 0.721, y, 0.376),
                (0.063, 0.047),
                gun,
                0.008,
            )
            eye = (x * 0.68, y + t * 0.381, 0.571)
            box(eye, (0.094, 0.166, 0.134), iron)
            bolt((s * 0.49, eye[1], 0.547), 0.033, X, steel)
        disk((s * 0.717, y, axle), 0.133, 0.105, gun, X, n=16)
        disk((s * 0.778, y, axle), 0.082, 0.038, steel, X, n=16)
        socket("Hub_" + key, (s * 0.797, y, axle))
        socket("Axle_" + key, (s * 0.922, y, axle))
        # Clear bored shock seats with 12 mm radial pins 560 mm apart.
        yy = y - 0.211
        for z in (0.329, 0.889):
            socket(("Link_" if z < 0.4 else "Upper_") + key, (x, yy, z))
            cyl((x, yy, z), 0.012, 0.207, steel, Y, n=10)
            bolt((x, yy - 0.118, z), 0.022, F, brass)
        box((x, y - 0.095, 0.35), (0.084, 0.087, 0.107), gun)
        box((x, y - 0.104, 0.881), (0.094, 0.081, 0.099), gun)
        beam((x * 0.631, y - 0.096, 0.689), (x, y - 0.098, 0.876), (0.091, 0.077), gun)
        bolt((x + 0.046 * s, y - 0.099, 0.89), 0.018, X, steel)


def chassis():
    # The fixed rails house a second telescoping set. Keep the rear axle,
    # spring seats, hitch and body attachment together on the moving section.
    for s in sides:
        x = s * 0.43
        tube_stock((x, -0.918, 0.68), 3.796, 0.178, 0.176, 0.018, gun, Y)
        tube_stock((x, 0.892, 0.68), 0.111, 0.202, 0.204, 0.017, iron, Y)
        for y in (-2.209, -1.311, -0.014, 0.622):
            bolt((x + 0.098 * s, y, 0.672), 0.031, X, steel)
        box((x, -2.096, 0.856), (0.137, 1.301, 0.189), iron)
        for j, y in enumerate((-1.813, -2.429)):
            box((x, y, 0.89), (0.16, 0.17, 0.114), gun)
            bolt((x + 0.083 * s, y, 0.899), 0.032, X, brass)
        box((x, -0.393, 0.857), (0.122, 1.463, 0.19), iron)
        for y in (-0.948, 0.173):
            if s > 0:
                box((0, y, 0.862), (1.523, 0.118, 0.178), gun)
            box((s * 0.607, y, 0.949), (0.291, 0.167, 0.023), rubber)
        # Non-slip steps under the driver and passenger bays.
        box((s * 0.681, -0.281, 0.673), (0.371, 0.986, 0.124), gun)
        for x1 in row(3, 0.078):
            box((s * 0.697 + x1, -0.281, 0.742), (0.044, 0.894, 0.021), rubber)
        tube(
            [
                (s * 0.538, -0.822, 0.702),
                (s * 0.791, -0.784, 0.699),
                (s * 0.873, -0.704, 0.689),
                (s * 0.873, 0.148, 0.689),
                (s * 0.791, 0.203, 0.693),
                (s * 0.538, 0.232, 0.694),
            ],
            0.034,
            steel,
            n=8,
        )
        # Underframe tanks, connected by a guarded line across the centre.
        cyl((s * 0.262, -0.397, 0.548), 0.121, 0.986, iron, Y, 0.047, 14)
        for u in (-0.732, -0.071):
            ring((s * 0.262, u, 0.547), 0.121, 0.014, steel, Y, 16, 6)
    for y in (-2.591, -1.526, -1.061, 0.29, 0.813):
        box((0, y, 0.636), (0.711, 0.127, 0.092), gun)
    plate = (0, -2.092, 0.948)
    flat_panel(plate, 1.078, 1.356, 0.036, 0.056, "526c71", Z)
    socket("Power", (0, -2.09, 0.966))
    socket("Cab", (0, -0.393, 0.961))
    socket("Front", (0, -2.906, 0.709))
    flat_panel((0, -2.84, 0.681), 1.629, 0.177, 0.218, 0.061, "c5883a", Z, n=3)
    for s in sides:
        disk((s * 0.572, -2.92, 0.691), 0.087, 0.051, iron, n=12)
        disk((s * 0.572, -2.951, 0.691), 0.063, 0.021, lamp, n=12)
        bolt((s * 0.343, -2.94, 0.703), 0.031, F, gun)
        box((s * 0.736, -2.793, 0.699), (0.093, 0.177, 0.169), iron)
    running_beam(-2.039, 1)
    # A slip yoke shortens and extends as the wheelbase changes.
    lathe(
        (0, -0.473, 0.387),
        [(0.036, -1.497), (0.063, -1.497), (0.063, 1.414), (0.036, 1.414)],
        gun,
        14,
        Y,
        False,
        True,
    )
    with part("Rear", (0, 1.47, 0.38)):
        for s in sides:
            x = s * 0.43
            tube_stock((x, 1.052, 0.68), 2.334, 0.119, 0.11, 0.014, steel, Y)
            box((x, 1.599, 0.835), (0.122, 1.161, 0.187), iron)
            box((x, 1.599, 0.937), (0.133, 1.161, 0.049), gun)
            for y in (1.117, 1.971):
                box((x, y, 0.89), (0.148, 0.163, 0.128), gun)
                bolt((x + 0.081 * s, y, 0.898), 0.019, X, brass)
        for y in (1.192, 1.939):
            box((0, y, 0.669), (0.8, 0.131, 0.103), gun)
        cyl((0, 0.721, 0.387), 0.031, 1.478, steel, Y, n=12)
        running_beam(1.557, 2)
        box((0, 2.191, 0.632), (1.484, 0.147, 0.229), iron)
        trailer_lamps(1.49, 2.267, 0.638)
        socket("Body", (0, 1.391, 0.962))
        socket("RearRail", (0, 2.264, 0.632))
        box((0, 2.274, 0.313), (0.149, 0.401, 0.083), iron)
        beam((0, 2.135, 0.554), (0, 2.287, 0.311), 0.116, gun)
        p = (0, 2.407, 0.401)
        cyl((0, 2.407, 0.356), 0.031, 0.082, steel, n=10)
        ell(p, 0.053, chrome, n=12)
        socket("Hitch", (0, 2.407, 0.394))
    motion("Rear", "z", [-0.886, 0], "slide")
    note(
        frame_body_length=1.64,
        rail_span=0.86,
        hub_face=0.797,
        eye_spacing_m=0.56,
        clearance=["Rear"],
    )
    focus(
        "Rear",
        "Travel is negative Godot Z. Move half the additional bed length to keep its front aligned with the start of the body section.",
    )
    edit(
        "Built an extendible chassis with two sliding rails, a slip yoke, rear axle carrier and attachment points for wheels, springs, engine, cockpit and drop-on bed"
    )


def bolstered_seat(x, c):
    with at((x, 0.118, 0)):
        flat_panel((0, 0, 0.091), 0.482, 0.437, 0.156, 0.047, gun, Z)
        box((0, 0, 0.222), (0.545, 0.518, 0.166), c, 0.079, k=2)
        box((0, 0.202, 0.543), (0.536, 0.167, 0.626), c, 0.077, (-0.113, 0, 0), k=2)
        for v in row(5, 0.086):
            box(
                (v, 0.116, 0.543),
                (0.077, 0.048, 0.463),
                tone(c, 1.17),
                0.018,
                (-0.113, 0, 0),
            )
        for t in sides:
            cyl((t * 0.134, 0.243, 0.848), 0.014, 0.227, steel, n=8)
            box((t * 0.273, 0.071, 0.281), (0.054, 0.132, 0.14), gun, 0.021)
            box((t * 0.273, 0.071, 0.353), (0.043, 0.071, 0.045), red, 0.009)
        box((0, 0.257, 0.947), (0.393, 0.139, 0.173), c, 0.063, k=2)
        beam((-0.23, 0.087, 0.783), (0.188, 0.022, 0.309), (0.06, 0.022), tire, 0.006)


def cage():
    from props import gauge

    m = 0.678
    d = 0.56
    socket("Base")
    for t in sides:
        y = t * d
        tube(
            [
                (-m, y, 0.036),
                (-m, y, 0.224),
                (-0.646, y, 1.057),
                (-0.583, y, 1.226),
                (-0.496, y, 1.277),
                (0.496, y, 1.277),
                (0.583, y, 1.226),
                (0.646, y, 1.057),
                (m, y, 0.224),
                (m, y, 0.036),
            ],
            0.051,
            "db652a",
            n=10,
        )
        for s in sides:
            x = s * m
            guide_plate((x, y, 0.027), (0.196, 0.176, 0.054), iron, 0.012)
            cyl((x, y, 0.107), 0.067, 0.123, gun, n=12)
            for h in (0.323, 0.994):
                tube(
                    [(x, y, h - 0.077), (s * 0.654, y, h + 0.077)], 0.061, rubber, n=10
                )
    for s in sides:
        beam((s * 0.514, -d, 1.271), (s * 0.514, d, 1.271), 0.069, orange)
        tube(
            [
                (s * m, -d, 0.32),
                (s * m, -0.318, 0.32),
                (s * m, 0.287, 0.44),
                (s * m, d, 0.44),
            ],
            0.039,
            gun,
            n=9,
        )
        beam((s * 0.513, d, 0.131), (-s * 0.514, d, 1.257), 0.051, gun)
        tube(
            [(s * 0.578, -d, 0.69), (s * 0.767, -d, 0.793), (s * 0.797, -d, 0.898)],
            0.016,
            gun,
        )
        box((s * 0.803, -d, 0.921), (0.153, 0.066, 0.194), iron, 0.027)
        flat_panel((s * 0.803, -d + 0.036, 0.921), 0.121, 0.157, 0.019, 0.033, ice, Y)
        socket("Foot_" + str(s + 1), (s * 0.514, 0, 1.318))
    with part("Cockpit"):
        box((0, 0, 0.031), (1.247, 1.269, 0.06), gun)
        for x in row(2, 0.612):
            bolstered_seat(x, "915837")
        box((0, -0.501, 0.573), (1.317, 0.263, 0.246), "23554f", 0.064, k=2)
        for x in (-0.421, -0.234):
            with at((x, -0.366, 0.594), (0, 0, P)):
                gauge(O, 0.073)
        for j in range(4):
            bolt(
                (0.046 + 0.071 * j, -0.356, 0.582), 0.019, Y, [red, cream, gun, gold][j]
            )
        stick((-0.317, -0.527, 0.411), (-0.317, -0.261, 0.672), 0.032, gun)
        with at((-0.317, -0.232, 0.689), (0.759, 0, 0)):
            ring(O, 0.166, 0.021, rubber, Z, 18, 7)
            for u, v in circle(3):
                stick(O, (0.161 * u, 0.161 * v, 0), 0.013, steel, n=7)
            cyl(O, 0.051, 0.071, gun, n=14)
        stick((0, -0.266, 0.051), (0, -0.193, 0.446), 0.014, steel, n=9)
        ell((0, -0.187, 0.456), 0.041, red, n=10)
        socket("Seat", (-0.306, 0.113, 0.304))
        socket("Passenger", (0.306, 0.113, 0.304))
    socket("Roof", (0, 0, 1.331))
    focus("Cockpit", "Hide the insert to use this part as an open safety hoop.")
    edit(
        "Bent a proper double hoop with rubber head pads and a removable two-seat cockpit, belts, shifter, dials and a pair of mirror stalks"
    )


def basket_roof():
    socket("Base")
    for s in sides:
        x = s * 0.514
        for t in sides:
            y = t * 0.456
            box((x, y, 0.032), (0.146, 0.134, 0.064), iron)
            box((x, y, 0.079), (0.167, 0.157, 0.047), gun)
            bolt((x, y, 0.108), 0.023, Z, steel)
        box((x, 0, 0.131), (0.092, 1.489, 0.059), iron)
    for y in row(8, 0.182):
        box((0, y, 0.186), (1.421, 0.099, 0.054), gun, 0.009)
    for z in (0.224, 0.453):
        gasket((0, 0, z), 1.436, 1.482, 0.183, 0.029, iron, Z, n=5, k=7)
    for s in sides:
        for v in row(4, 0.359):
            for x, y in ((s * 0.719, v), (v, s * 0.741)):
                cyl((x, y, 0.334), 0.022, 0.266, gun, n=8)
                ring((x, y, 0.439), 0.024, 0.009, gold, Z, n=10, k=5)
        for y in (-0.491, 0.491):
            tie_loop(s, y, 0.737, 0.349, brass)
    for j, x in enumerate(row(4, 0.248)):
        box((x, -0.765, 0.317), (0.207, 0.137, 0.189), iron, 0.037)
        flat_panel((x, -0.843, 0.313), 0.171, 0.137, 0.023, 0.039, lamp)
        for u in (-0.046, 0.046):
            box((x + u, -0.861, 0.313), (0.013, 0.016, 0.157), gun)
    pad(1.3, 1.327, 0.213)
    edit(
        "Made a basket from bent tube hoops with exposed deck slats, rack shoes at cage spacing, four lashing loops and independently caged work lamps"
    )


def tow_bar():
    # The forward pair is fixed to the crossmember. The ball is on the drawbar.
    socket("Base", (0, -0.481, 0))
    for s in sides:
        x = 0.587 * s
        box((x, -0.442, 0), (0.174, 0.084, 0.226), gun)
        for t in sides:
            bolt((x, -0.387, t * 0.074), 0.026, Y, steel)
        tube_stock(
            (s * 0.307, 0.011, 0),
            1.089,
            0.092,
            0.115,
            0.012,
            iron,
            (s * 0.568, -0.892, 0),
        )
        lathe(
            (s * 0.569, -0.321, 0),
            [(0.034, -0.073), (0.071, -0.073), (0.078, 0.073), (0.034, 0.073)],
            steel,
            14,
            X,
            False,
            True,
        )
        ring((s * 0.446, -0.103, -0.057), 0.061, 0.018, gun, Y, 14, 7)
        socket("Chain_" + str(s + 1), (s * 0.446, -0.103, -0.093))
    box((0, -0.156, 0), (0.929, 0.089, 0.091), gun)
    box((0, 0.469, 0), (0.169, 0.416, 0.086), iron)
    cyl((0, 0.59, 0.084), 0.036, 0.097, steel)
    cyl((0, 0.59, 0.046), 0.063, 0.056, brass, n=8)
    ell((0, 0.59, 0.13), 0.054, chrome, n=12)
    bolt((0, 0.59, -0.061), 0.038, Z, iron)
    socket("Hitch", (0, 0.59, 0.122))
    edit(
        "Braced a diverging pair of box tubes between mounting shoes, added safety eyes and seated an exposed ball over the neck nut"
    )
