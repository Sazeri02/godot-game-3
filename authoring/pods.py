"""Interchangeable vehicle containers. Sills use the same fork spacing as the pallets."""

from refit import *
from decks import pad, floorboards, tie_loop
from frame_shop import tube_stock, punched


def skids(w, l, c=gun, full=True):
    for s in sides:
        tube_stock((s * 0.271, 0, 0.0595), l, 0.232, 0.119, 0.018, c, Y)
    if full:
        box((0, 0, 0.145), (w, l, 0.058), c, 0.012)
    else:
        for s in sides:
            box((s * 0.271, 0, 0.129), (0.232, l - 0.02, 0.025), c, 0.006)
    socket("ForkEntry", (0, -l * 0.5, 0.06))
    note(slot_pitch=0.542, fork_shoes=True)


def skip(tip=False):
    # A bent sheet with a shallow loading lip at the front and a deeper end
    # at the truck. Duplicating the contour gives the wall its actual gauge.
    c = "cc5232" if tip else "dd8325"
    z = 0.259 if tip else 0.17
    a = -0.52 if tip else -0.577
    b = 0.731 if tip else 0.616
    h = 1.154 if tip else 1.018
    y0 = -0.939 if tip else -0.982
    y1 = 0.769 if tip else 0.794
    side = 0.65 if tip else 0.619
    slant = [(y0, h - 0.277), (a, z), (b, z), (y1, h), (-0.476, h), (-0.64, h - 0.106)]
    skids(side * 2 + 0.07, 1.2 if tip else 1.37, iron)
    if tip:
        for s in sides:
            x = s * 0.753
            with at((x, 0, 0), SIDE):
                poly(
                    [
                        (-0.576, 0.153),
                        (-0.656, 0.421),
                        (-0.549, 0.512),
                        (-0.41, 0.458),
                        (-0.01, 0.148),
                    ],
                    0,
                    0.047,
                    gun,
                )
                bolt((-0.556, 0.389, s * 0.033), 0.062, Z, steel)
            cyl((x, -0.556, 0.389), 0.099, 0.08, iron, X)
            box((s * 0.587, 0.47, 0.193), (0.101, 0.127, 0.048), gun)
            box((s * 0.704, -0.341, 0.151), (0.106, 0.437, 0.05), iron)
        front = -0.556
        with part("Tip", (0, front, 0.389)):
            socket("Interior", (0, 0.085, z + 0.044))
            pad(1.146, 0.94, z + 0.044, 0.085)
        motion("Tip", "x", [0, 72])
        note(clearance=["Tip"])
        focus(
            "Tip",
            "Raise the rear above the fork shoes to empty over the low front edge. Leave space below the lip.",
        )
        edit(
            "Replaced the solid base and false bottom door with fork shoes, a low pour lip and a forward tipping bin with trunnions"
        )
    else:
        socket("Interior", (0, 0, z + 0.044))
        pad(1.12, 1.069, z + 0.044)
        edit(
            "Pressed a raked builders’ skip with a low loading end, capped rails, lifting studs and open fork pockets"
        )
    with reopen("Tip" if tip else "Hull"):
        for s in sides:
            with at((s * side, 0, 0), SIDE):
                poly(slant, 0, 0.037, c)
                path = [
                    (a, z + 0.032),
                    (b, z + 0.032),
                    (y1 - 0.019, h - 0.015),
                    (-0.461, h - 0.015),
                    (-0.63, h - 0.119),
                    (y0 + 0.021, h - 0.288),
                    (a, z + 0.032),
                ]
                for u, v in zip(path, path[1:]):
                    beam(
                        (*u, s * 0.019),
                        (*v, s * 0.019),
                        (0.041, 0.062),
                        tone(c, 1.12),
                        0.006,
                    )
                for y in ((-0.088, 0.455) if tip else (-0.332, 0.349)):
                    box(
                        (y, (z + h) / 2, s * 0.028),
                        (0.101, h - z - 0.081, 0.047),
                        tone(c, 0.863),
                        0.014,
                    )
                    if not tip:
                        for r, w, x, col in [
                            (0.115, 0.036, 0.061, iron),
                            (0.056, 0.103, 0.108, gun),
                            (0.081, 0.036, 0.164, steel),
                        ]:
                            cyl((y, 0.737, s * x), r, w, col, n=14)
                        socket(
                            "Lug_" + ("L" if s < 0 else "R") + ("F" if y < 0 else "B"),
                            (y, 0.737, s * 0.122),
                        )
                if tip:
                    for k in range(3):
                        box(
                            (0.013 + k * 0.136, h - 0.118, s * 0.024),
                            (0.076, 0.135, 0.012),
                            ivory,
                            0.004,
                            (0, 0, -0.323),
                        )
                else:
                    with at((0.011, 0.554, s * 0.026), (0, pi if s < 0 else 0, 0)):
                        flat_panel(O, 0.384, 0.247, 0.021, 0.04, "21475b", Z)
                        digits((0, 0, 0.013), "48", 0.159, cream, Z)
        for u, v in zip(slant[:3], slant[1:4]):
            beam((0, *u), (0, *v), (side * 2 - 0.006, 0.079), tone(c, 0.94), 0.008)
        for y, zz in [(y0, h - 0.271), (y1, h)]:
            box(
                (0, y, zz),
                (2 * side + 0.077, 0.078, 0.074),
                gun if y < 0 else tone(c, 1.064),
                0.014,
            )
            for s in sides:
                box(
                    (s * 0.415, y + copysign(0.041, y), zz),
                    (0.221, 0.013, 0.039),
                    cream if y < 0 else cherry,
                    0.005,
                )
        if tip:
            for s in sides:
                cyl((0.675 * s, -0.556, 0.389), 0.086, 0.068, brass, X)
                if s == 1:
                    for u in (-0.337, 0.337):
                        tube(
                            [
                                (u - 0.102, 0.774, 0.86),
                                (u - 0.085, 0.865, 0.874),
                                (u + 0.085, 0.865, 0.874),
                                (u + 0.102, 0.774, 0.86),
                            ],
                            0.021,
                            iron,
                        )


def cooler():
    # Tapered inner liner and a gasket on the lid. The hinge line is behind
    # the rim so the rubber does not pass through the back panel.
    c = "50a9b5"
    for s in sides:
        for t in sides:
            cyl((s * 0.435, t * 0.523, 0.044), 0.112, 0.088, rubber, n=12)
    press(
        O,
        [
            (0.067, 0.963, 1.193, 0.123),
            (0.103, 1.054, 1.24, 0.13),
            (0.163, 1.094, 1.289, 0.133),
            (0.812, 1.153, 1.345, 0.126),
            (0.879, 1.177, 1.358, 0.121),
            (0.91, 1.17, 1.352, 0.12),
            (0.911, 1.008, 1.184, 0.069),
            (0.867, 0.989, 1.159, 0.073),
            (0.211, 0.92, 1.11, 0.082),
            (0.167, 0.844, 1.025, 0.09),
        ],
        c,
    )
    press(
        O,
        [
            (0.169, 0.855, 1.044, 0.074),
            (0.213, 0.915, 1.109, 0.082),
            (0.886, 0.993, 1.157, 0.077),
            (0.899, 0.998, 1.16, 0.078),
            (0.889, 0.979, 1.14, 0.08),
            (0.231, 0.897, 1.09, 0.082),
            (0.199, 0.842, 1.028, 0.086),
        ],
        "c3eee8",
    )
    socket("Interior", (0, 0, 0.199))
    pad(0.829, 1.021, 0.199, 0, 0.68)
    gasket((0, 0, 0.906), 1.099, 1.278, 0.085, 0.019, pine, Z)
    for s in sides:
        for u in row(4, 0.212):
            flat_panel((s * 0.55, u, 0.469), 0.502, 0.083, 0.047, 0.04, "438d9c", X)
        x = s * 0.326
        cyl((x, 0.728, 0.931), 0.044, 0.102, steel, X)
        box((x, 0.689, 0.852), (0.09, 0.145, 0.122), teal)
        box((x, -0.665, 0.801), (0.167, 0.074, 0.157), iron, 0.019)
        for t in sides:
            bolt((x + t * 0.049, -0.706, 0.769), 0.014)
        with at((s * 0.591, 0, 0.789), (0, 0, s * pi / 2)):
            box(O, (0.512, 0.116, 0.142), teal, 0.029)
            tube(
                [
                    (-0.155, -0.043, 0.01),
                    (-0.155, -0.101, -0.064),
                    (-0.139, -0.112, -0.204),
                    (-0.114, -0.113, -0.225),
                    (0.112, -0.113, -0.225),
                    (0.148, -0.112, -0.207),
                    (0.155, -0.101, -0.067),
                    (0.155, -0.043, 0.01),
                ],
                0.019,
                steel,
            )
            cyl((0, -0.113, -0.225), 0.043, 0.233, rubber, X, 0.009, n=12)
    disk((-0.393, -0.653, 0.229), 0.064, 0.089, navy)
    disk((-0.393, -0.702, 0.229), 0.042, 0.036, white, n=7)
    flat_panel((0, -0.664, 0.561), 0.337, 0.208, 0.03, 0.085, teal)
    for j in range(3):
        with at((0, -0.684, 0.562), (0, j * P / 3, 0)):
            stamp(
                O,
                [
                    (-0.083, 0),
                    (0.083, 0),
                    None,
                    (0.052, 0.014),
                    (0.068, 0),
                    (0.052, -0.014),
                    None,
                    (-0.052, 0.014),
                    (-0.068, 0),
                    (-0.052, -0.014),
                ],
                white,
                0.007,
            )
    with part("Cover", (0, 0.728, 0.931)):
        press(
            O,
            [
                (0.981, 1.156, 1.36, 0.125),
                (0.994, 1.211, 1.416, 0.142),
                (1.025, 1.215, 1.42, 0.144),
                (1.073, 1.185, 1.383, 0.15),
                (1.094, 1.127, 1.332, 0.143),
            ],
            ivory,
        )
        gasket((0, 0, 0.955), 1.088, 1.286, 0.092, 0.024, ice, Z)
        for s in sides:
            for t in sides:
                x = 0.328 * s
                cyl((x + 0.101 * t, 0.728, 0.931), 0.044, 0.079, ivory, X)
                box((x + 0.101 * t, 0.692, 0.991), (0.063, 0.084, 0.126), ivory, 0.017)
                ring((s * 0.394, t * 0.467, 1.094), 0.107, 0.014, sand, Z, 16, 6)
            box((s * 0.326, -0.734, 0.953), (0.094, 0.05, 0.191), navy, 0.019)
            box((s * 0.326, -0.769, 0.884), (0.134, 0.033, 0.05), steel, 0.011)
        for y in row(3, 0.091):
            flat_panel((0, y, 1.094), 0.829, 0.051, 0.012, 0.024, "e2cda9", Z)
    motion("Cover", "x", [-105, 0])
    note(clearance=["Cover"])
    edit(
        "Cut a double-walled ice well, relieved the lid for real hinge travel and gave the shell a drain, swing grips and cup rings"
    )


def drawer_cabinet():
    c = "236461"
    for s in sides:
        box((s * 0.686, 0, 0.384), (0.067, 0.71, 0.754), c, 0.026)
        box((s * 0.638, 0, 0.041), (0.131, 0.707, 0.082), iron, 0.012)
        for z in (0.178, 0.336, 0.508, 0.651):
            box((s * 0.651, 0.001, z), (0.035, 0.621, 0.019), gun)
        tube(
            [
                (s * 0.713, -0.184, 0.65),
                (s * 0.8, -0.173, 0.65),
                (s * 0.82, -0.156, 0.65),
                (s * 0.82, 0.168, 0.65),
                (s * 0.799, 0.184, 0.65),
                (s * 0.713, 0.184, 0.65),
            ],
            0.022,
            chrome,
        )
        cyl((s * 0.82, 0, 0.65), 0.036, 0.274, rubber, Y, n=12)
    box((0, 0.331, 0.406), (1.344, 0.041, 0.73), c)
    for z in (0.066, 0.757):
        box((0, 0, z), (1.394, 0.699, 0.062), c)
    box((0, 0, 0.779), (1.432, 0.697, 0.053), board(oak), 0.018)
    # Individual tray depth and internal partitions for sockets and spanners.
    for i, (floor, h) in enumerate([(0.108, 0.248), (0.374, 0.182), (0.571, 0.136)]):
        key = "Drawer_" + str(i + 1)
        with part(key, (0, -0.364, floor + h * 0.5)):
            box(
                (0, -0.365, floor + h * 0.5),
                (1.283, 0.043, h),
                ["327e77", "3b8883", "419891"][i],
                0.013,
            )
            box((0, -0.393, floor + 0.569 * h), (0.976, 0.022, 0.068), pine, 0.01)
            box((0, -0.412, floor + 0.639 * h), (0.928, 0.05, 0.031), steel, 0.009)
            flat_panel(
                (-0.539, -0.391, floor + 0.506 * h), 0.112, 0.076, 0.011, 0.012, brass
            )
            digits((-0.54, -0.398, floor + 0.506 * h), str(i + 1), 0.041, umber)
            box((0, -0.036, floor + 0.019), (1.229, 0.645, 0.029), gun)
            box((0, -0.033, floor + 0.035), (1.201, 0.612, 0.015), rubber)
            for s in sides:
                box(
                    (s * 0.607, -0.03, floor + h * 0.411),
                    (0.017, 0.635, h * 0.756),
                    gun,
                )
                box((s * 0.621, -0.029, floor + 0.052), (0.016, 0.538, 0.027), steel)
            box((0, 0.28, floor + h * 0.411), (1.213, 0.026, h * 0.775), gun)
            socket("Tray_" + str(i + 1), (0, -0.032, floor + 0.043))
            if i == 2:
                for j in range(5):
                    x = -0.503 + 0.116 * j
                    r = 0.029 + 0.005 * j
                    lathe(
                        (x, 0.176, 0.61),
                        [(r, 0), (r, 0.058), (r * 0.631, 0.058), (r * 0.631, 0.012)],
                        steel,
                        10,
                    )
                for j, y in enumerate((-0.189, 0.039)):
                    x = 0.25 - 0.09 * j
                    with at((x, y, 0.634), (0, 0, 0.19)):
                        ring((-0.19, 0, 0), 0.043, 0.014, steel, n=10, k=5)
                        box((0.011, 0, 0), (0.335, 0.032, 0.024), steel, 0.006)
                        arc(
                            (0.185, 0, 0),
                            0.052,
                            0.016,
                            steel,
                            0.784,
                            T - 0.784,
                            Z,
                            n=11,
                            k=6,
                        )
                disk((0.56, -0.402, 0.637), 0.043, 0.062, brass)
                box((0.56, -0.436, 0.637), (0.011, 0.009, 0.049), ink)
            else:
                for x in row(2 + i, 0.348):
                    box((x, -0.034, floor + h * 0.358), (0.017, 0.619, h * 0.56), gun)
        motion(key, "z", [0, 0.456], "slide")
    for j in range(3):
        flat_panel(
            (0, 0.356, 0.451 + j * 0.065), 1.132, 0.043, 0.021, 0.016, "1c5658", Y
        )
    note(clearance=["Drawer_1", "Drawer_2", "Drawer_3"])
    edit(
        "Opened the shop chest behind three unequal drawer fronts, built sliding trays, a lined socket drawer and a hardwood worktop"
    )


def container(i):
    socket("Base")
    if i == 0:
        skip()
    elif i == 1:
        cooler()
    elif i == 2:
        drawer_cabinet()
    elif i == 9:
        skip(True)
    elif i == 3:
        road_tank()
    elif i == 4:
        stock_pod()
    elif i == 5:
        orchard()
    else:
        [canvas, vault, collapsible][i - 6]()


def road_tank():
    # Potable-water bowser, saddles shaped to the cylinder underside.
    skids(1.165, 1.41)
    center = (0, 0, 0.735)
    lathe(
        center,
        [
            (0.287, -0.876),
            (0.444, -0.822),
            (0.537, -0.742),
            (0.568, -0.646),
            (0.571, 0.666),
            (0.541, 0.751),
            (0.441, 0.831),
            (0.263, 0.876),
        ],
        "88bfd3",
        28,
        Y,
    )
    for s in sides:
        y = s * 0.45
        ring((0, s * 0.745, 0.735), 0.532, 0.014, steel, Y, 28, 6)
        profile = (
            [(-0.59, 0.161), (0.59, 0.161), (0.567, 0.501), (0.529, 0.534)]
            + [
                (0.577 * cos(t), 0.735 + 0.577 * sin(t))
                for t in [-0.42 - 0.19 * i for i in range(13)]
            ]
            + [(-0.53, 0.533), (-0.571, 0.497)]
        )
        poly(profile, -y, 0.141, gun, F)
        lathe(
            (0, y, 0.735),
            [(0.559, -0.06), (0.591, -0.056), (0.591, 0.056), (0.559, 0.06)],
            navy,
            28,
            Y,
            False,
            True,
        )
        for t in sides:
            box((t * 0.551, y, 0.504), (0.069, 0.162, 0.173), steel, 0.011)
            bolt((t * 0.59, y, 0.504), 0.031, X, gun)
            tie_loop(t, y, 0.589, 0.204)
    # Sight glass protected by two valves.
    tube(
        [
            (0.445, 0, 0.372),
            (0.611, 0, 0.372),
            (0.621, 0, 0.409),
            (0.621, 0, 1.075),
            (0.61, 0, 1.098),
            (0.429, 0, 1.098),
        ],
        0.028,
        "227694",
    )
    for y in (-0.069, 0.069):
        cyl((0.625, y, 0.733), 0.012, 0.761, steel, n=8)
    for z in (0.373, 1.091):
        box((0.621, 0, z), (0.113, 0.202, 0.089), gun, 0.015)
    for j in range(7):
        box(
            (0.638, -0.042, 0.491 + j * 0.083),
            (0.013, 0.097 if j % 2 == 0 else 0.056, 0.024),
            ivory,
        )
    for s in sides:
        with at((0, s * 0.874, 0.768), (0, 0, pi if s > 0 else 0)):
            disk(O, 0.226, 0.035, navy, n=22)
            ring((0, -0.012, 0), 0.206, 0.008, cream, Y, 22, 5)
            poly(
                [
                    (-0.099, -0.032),
                    (-0.086, -0.096),
                    (-0.049, -0.124),
                    (0, -0.134),
                    (0.068, -0.109),
                    (0.096, -0.064),
                    (0.098, -0.015),
                    (0.066, 0.059),
                    (0, 0.156),
                    (-0.073, 0.046),
                ],
                0.019,
                0.012,
                ice,
                F,
            )
            stamp(
                (0, -0.027, 0),
                [(-0.068, -0.027), (-0.063, -0.064), (-0.044, -0.086)],
                white,
                0.008,
            )
    cyl((0, 0.158, 1.318), 0.181, 0.119, steel)
    cyl((0, 0.158, 1.356), 0.218, 0.042, navy)
    with part("Filler", (0, 0.158, 1.394)):
        cyl((0, 0.158, 1.409), 0.221, 0.052, teal)
        for a, b in circle(10):
            cyl((0.217 * a, 0.158 + 0.217 * b, 1.404), 0.022, 0.049, teal, n=8)
        tube(
            [
                (-0.09, 0.158, 1.422),
                (-0.089, 0.158, 1.5),
                (-0.066, 0.158, 1.515),
                (0.066, 0.158, 1.514),
                (0.091, 0.158, 1.493),
                (0.089, 0.158, 1.424),
            ],
            0.016,
            gun,
        )
    motion("Filler", "y", [0, 0.266], "slide")
    # Draw-off pipe and a separate shut-off wheel.
    tube(
        [
            (0, -0.683, 0.377),
            (0, -1.142, 0.377),
            (0, -1.203, 0.335),
            (0, -1.238, 0.274),
            (0, -1.238, 0.163),
        ],
        0.054,
        brass,
        n=12,
    )
    disk((0, -1.107, 0.377), 0.092, 0.116, copper, n=10)
    cyl((0, -1.238, 0.193), 0.071, 0.061, steel, n=10)
    cyl((0, -1.107, 0.49), 0.032, 0.176, brass, n=10)
    with part("Valve", (0, -1.107, 0.61)):
        ring((0, -1.107, 0.61), 0.166, 0.023, cherry, n=18, k=6)
        for a, b in circle(3):
            stick((0, -1.107, 0.61), (0.166 * a, -1.107 + 0.166 * b, 0.61), 0.012, red)
        cyl((0, -1.107, 0.61), 0.038, 0.053, brass, n=6)
    socket("Spout", (0, -1.238, 0.16))
    motion("Valve", "y", [-90, 90])
    note(clearance=["Filler", "Valve"])
    edit(
        "Turned domed tank ends, fitted saddle bands and gave the removable hatch, caged sight tube and draw-off valve distinct silhouettes"
    )


def stock_pod():
    skids(1.419, 1.647)
    floorboards(1.346, 1.573, 0.207, 7, "b68357", 0.04)
    socket("Interior", (0, 0, 0.207))
    pad(1.238, 1.474, 0.207, 0, 1.039)
    for s in sides:
        x = s * 0.683
        for y in [-0.78, 0.004, 0.784]:
            box((x, y, 0.729), (0.063, 0.079, 1.125), teal)
            for z in (0.244, 0.683, 1.263):
                bolt((x + s * 0.046, y, z), 0.024, X, brass)
        for j in range(3):
            box(
                (x, 0, 0.283 + j * 0.151),
                (0.044, 1.58, 0.137),
                board(tone(honey, 0.89 + 0.087 * j)),
                0.013,
            )
        for z in (0.694, 1.27):
            box((x, 0, z), (0.082, 1.631, 0.073), pine, 0.017)
        for u in row(8, 0.183):
            cyl((x, u, 0.993), 0.019, 0.557, gun, n=8)
        for y in (-0.537, 0.54):
            tie_loop(s, y, 0.714, 0.68)
        # Crimped arched roof above bar height.
        with at((0, 0.807 * s, 0)):
            for j in range(3):
                (
                    box(
                        (0, 0, 0.291 + j * 0.142),
                        (1.271, 0.045, 0.126),
                        board(oak),
                        0.009,
                    )
                    if s > 0
                    else None
                )
            if s > 0:
                box((0, 0, 0.692), (1.315, 0.074, 0.062), teal)
                for u in row(8, 0.164):
                    cyl((u, 0, 0.99), 0.021, 0.561, gun, n=8)
            box((0, 0, 1.269), (1.357, 0.062, 0.073), pine)
            path = [
                (-0.743, 0, 1.266),
                (-0.651, 0, 1.347),
                (-0.417, 0, 1.421),
                (0, 0, 1.462),
                (0.417, 0, 1.421),
                (0.651, 0, 1.347),
                (0.743, 0, 1.266),
            ]
            tube(path, 0.033, teal)
    outline = [
        (-0.754, 1.302),
        (-0.682, 1.396),
        (-0.441, 1.485),
        (0, 1.523),
        (0.441, 1.485),
        (0.682, 1.396),
        (0.754, 1.302),
    ]
    poly(outline + [(x, z - 0.056) for x, z in reversed(outline)], 0, 1.676, cream, F)
    for v in (-0.526, -0.186, 0.186, 0.526):
        tube([(x, v, z - 0.004) for x, z in outline], 0.015, sand, n=6)
    # Door opens to the left beyond the kick board.
    for z in (0.383, 1.084):
        box((-0.689, -0.847, z), (0.083, 0.097, 0.092), steel)
        cyl((-0.693, -0.906, z), 0.041, 0.102, iron)
    with part("Gate", (-0.693, -0.906, 0.736)):
        for x in (-0.57, 0.592):
            box((x, -0.851, 0.714), (0.074, 0.067, 0.991), teal)
        for z in (0.253, 0.68, 1.174):
            box((0, -0.85, z), (1.203, 0.079, 0.072), teal)
        for x in row(6, 0.167):
            cyl((x, -0.848, 0.913), 0.018, 0.482, steel)
        for j in range(3):
            box((0, -0.846, 0.323 + j * 0.131), (1.112, 0.034, 0.118), board(honey))
        for z in (0.383, 1.084):
            box((-0.606, -0.901, z - 0.097), (0.203, 0.039, 0.06), steel)
            cyl((-0.693, -0.906, z - 0.097), 0.046, 0.079, gun)
        disk((0.502, -0.919, 0.699), 0.076, 0.085, brass, n=10)
        box((0.397, -0.974, 0.699), (0.256, 0.042, 0.039), steel, 0.012)
        box((0.475, -0.867, 0.894), (0.045, 0.051, 0.407), gun)
        socket("Handle", (0.341, -0.974, 0.699))
    motion("Gate", "y", [-111, 0])
    note(clearance=["Gate"])
    edit(
        "Rebuilt as a ventilated stock crate with a pressed barrel roof, timber kick boards and a side-hung gate clear of the floor"
    )


def apple_mark(p, size=1):
    with at(p, scale=size):
        poly(
            [
                (-0.125, 0.031),
                (-0.111, 0.088),
                (-0.064, 0.11),
                (-0.006, 0.091),
                (0.057, 0.111),
                (0.109, 0.087),
                (0.128, 0.022),
                (0.096, -0.083),
                (0.049, -0.121),
                (-0.009, -0.103),
                (-0.059, -0.116),
                (-0.101, -0.08),
            ],
            0,
            0.008,
            cherry,
            F,
        )
        tube([(-0.008, -0.003, 0.078), (0.013, -0.003, 0.157)], 0.009, umber)
        ell((-0.044, -0.004, 0.134), (0.048, 0.009, 0.021), pine, (0, 0.4, 0), n=9)
        stamp(
            (0, -0.007, 0),
            [(-0.087, -0.002), (-0.079, 0.04), (-0.057, 0.059)],
            peach,
            0.009,
        )


def orchard():
    skids(1.198, 1.298, "435557", False)
    floorboards(1.199, 1.293, 0.194, 8, "cc854d", 0.063)
    for s in sides:
        for t in sides:
            x, y = s * 0.562, t * 0.608
            box((x, y, 0.562), (0.093, 0.111, 0.818), board(wood))
            box((x, y, 0.205), (0.13, 0.143, 0.112), pine, 0.012)
            for w in (0.26, 0.831):
                bolt((s * 0.658, y, w), 0.018, X, gun)
        for j in range(5):
            z = 0.266 + j * 0.154
            c = board(tone(honey, [1.045, 0.871, 0.966, 1.017, 0.894][j]))
            box(
                (s * 0.625, 0.002, z),
                (0.049, 1.393, 0.13),
                c,
                0.011,
                (0.006 * (j - 2), 0, 0),
            )
            if j < 4:
                box(
                    (0, s * 0.678, z),
                    (1.222, 0.048, 0.128),
                    c,
                    0.008,
                    (0, 0.003 * (j - 2), 0),
                )
            else:
                for v in sides:
                    box((v * 0.389, s * 0.678, z), (0.441, 0.048, 0.126), c, 0.009)
                box((0, s * 0.678, 0.904), (0.405, 0.048, 0.054), c, 0.01)
            for t in sides:
                bolt((s * 0.561, t * 0.708, z), 0.012, Y, iron)
                if 0 < j < 4:
                    bolt((s * 0.652, t * 0.608, z), 0.012, X, iron)
        with at((0, s * 0.707, 0.492), (0, 0, pi if s > 0 else 0)):
            flat_panel(O, 0.548, 0.368, 0.021, 0.037, "f3ce90")
            gasket((0, -0.013, 0), 0.504, 0.319, 0.034, 0.007, pine)
            apple_mark((-0.072, -0.016, -0.014), 0.923)
            digits((0.132, -0.016, -0.045), "12", 0.092, pine)
            stamp((0.128, -0.016, 0.05), [(-0.071, 0), (0.071, 0)], pine, 0.009)
            for t in sides:
                bolt((t * 0.217, -0.011, 0.118), 0.011, Y, iron)
        for y in (-0.438, 0.438):
            x = s * 0.655
            box((x, y, 0.575), (0.019, 0.056, 0.754), pine)
            box((s * 0.633, y, 0.945), (0.072, 0.056, 0.027), pine)
            for z in (0.267, 0.878):
                bolt((x + 0.013 * s, y, z), 0.012, X, steel)
    pad(0.997, 1.051, 0.194)
    socket("Interior", (0, 0, 0.194))
    edit(
        "Separated orchard slats with air gaps and nail heads, cut real handholds and painted an apple stencil on each end panel"
    )


def canvas():
    # Strain in the side walls is concentrated at the four strap returns.
    # A soft, asymmetric inner skin runs back down into the tub.
    skids(1.284, 1.178, gun)
    profile = []
    ring_pts = list(rim(1.246, 1.12, 0.134, 4))
    for p, q in zip(ring_pts, ring_pts[1:] + ring_pts[:1]):
        gap = (V(p) - V(q)).length
        steps = max(1, round(gap / 0.102))
        profile += [tuple(V(p).lerp(V(q), u / steps)) for u in range(steps)]
    shapes = []
    rim_path = []
    for j, (height, thick) in enumerate(
        [
            (0.154, 0),
            (0.236, 0),
            (0.359, 0),
            (0.385, 0),
            (0.412, 0),
            (0.572, 0),
            (0.71, 0),
            (0.809, 0),
            (0.852, 0),
            (0.857, 0.026),
            (0.764, 0.044),
            (0.426, 0.042),
            (0.224, 0.065),
            (0.205, 0.081),
        ]
    ):
        ringpts = []
        for k, (x, y) in enumerate(profile):
            u = k / len(profile)
            a = abs(x)
            b = abs(y)
            strain = 1 - ((a / 0.65) * (b / 0.568)) ** 1.8
            w = (
                0.041
                - 0.058 * height
                + 0.029 * sin(23 * u + 2 * height)
                + 0.011 * cos(4 * k)
            ) * strain
            w += [
                -0.028,
                -0.016,
                0.007,
                -0.024,
                -0.007,
                0.019,
                0.009,
                0.006,
                0.003,
                0.001,
                0.006,
                0.009,
                0,
                0,
            ][j]
            h = height + min(0.7, height) * (
                0.027 * sin(3 * T * u) + 0.009 * cos(13 * T * u)
            )
            q = (x * (1 + 1.57 * (w - thick)), y * (1 + 1.72 * (w - thick)), h)
            ringpts.append(q)
        shapes.append(ringpts)
        if j == 8:
            rim_path = ringpts
    skin(shapes, "F547c58")
    tube(rim_path, 0.036, "F9ba060", n=7, loop=True)
    for s in sides:
        for t in sides:
            x, y = s * 0.573, t * 0.46
            box(
                (s * 0.631, y, 0.486),
                (0.058, 0.118, 0.711),
                "Fbc914c",
                0.018,
                (0, -0.035 * s, 0),
            )
            box((x, t * 0.55, 0.482), (0.084, 0.076, 0.688), "Fcfad68", 0.012)
            box((s * 0.656, y, 0.318), (0.032, 0.144, 0.151), board(wood))
            studs(
                (s * 0.673, y - 0.045, 0.324),
                (s * 0.673, y + 0.045, 0.324),
                2,
                0.015,
                X,
                brass,
            )
        with at((0, s * 0.543, 0.43), (0, 0, pi if s > 0 else 0)):
            tube(
                [
                    (-0.49, -0.018, 0.412),
                    (-0.459, -0.018, 0.517),
                    (-0.35, -0.012, 0.594),
                    (-0.21, -0.015, 0.631),
                    (0.213, -0.017, 0.631),
                    (0.35, -0.012, 0.589),
                    (0.436, -0.016, 0.527),
                    (0.47, -0.019, 0.419),
                ],
                0.034,
                "Fcfad68",
                n=7,
            )
            cyl((0, -0.015, 0.63), 0.044, 0.415, board(bark), X, 0.015, n=14)
            for x in (-0.469, 0.469):
                box((x, -0.028, 0.271), (0.072, 0.052, 0.312), "Fcfad68", 0.012)
                bolt((x, -0.059, 0.137), 0.018, Y, brass)
            flat_panel((-0.187, -0.061, -0.064), 0.298, 0.176, 0.025, 0.018, "Fbd7e49")
            for x in (-0.307, -0.069):
                for z in (-0.122, -0.007):
                    bolt((x, -0.078, z), 0.009, Y, brass)
            stamp(
                (-0.19, -0.078, -0.091),
                [
                    (-0.09, 0),
                    (-0.026, 0.066),
                    (0.014, 0.021),
                    (0.049, 0.049),
                    (0.095, 0),
                ],
                cream,
                0.008,
            )
    socket("Interior", (0, 0, 0.223))
    edit(
        "Sculpted a sagging double canvas liner with a puckered fold, continuous cord edge, soft sling handles and stitched leather patches"
    )


def vault():
    c = "2f4654"
    skids(1.272, 1.235, gun)
    for s in sides:
        box((s * 0.571, 0, 0.71), (0.151, 1.19, 1.092), c, 0.043, k=2)
        for y in (-0.481, 0.481):
            box((s * 0.652, y, 0.723), (0.027, 0.093, 0.923), gun, 0.011)
            studs((s * 0.674, y, 0.305), (s * 0.674, y, 1.123), 4, 0.017, X, steel)
    for z in (0.229, 1.189):
        box((0, 0, z), (1.269, 1.18, 0.131), c, 0.039, k=2)
    box((0, 0.553, 0.708), (1.124, 0.083, 0.961), c, 0.021)
    box((0, 0.081, 0.725), (1.034, 0.89, 0.052), gun)
    for y in (-0.303, 0.297):
        box((0, y, 0.737), (0.931, 0.243, 0.046), "F91443d")
    for z in (0.298, 0.762):
        socket("Shelf_" + str(int(z > 0.4)), (0, 0.073, z))
    gasket((0, -0.593, 0.707), 1.179, 0.977, 0.071, 0.016, brass)
    for z in (0.387, 1.021):
        cyl((-0.61, -0.699, z), 0.069, 0.155, gun, n=14)
        box((-0.612, -0.632, z), (0.094, 0.138, 0.133), gun)
        bolt((-0.61, -0.699, z + 0.081), 0.041, Z, brass)
    with part("Door", (-0.61, -0.699, 0.707)):
        flat_panel((0, -0.671, 0.707), 1.055, 0.911, 0.102, 0.058, "355766", F)
        gasket((0, -0.734, 0.707), 0.936, 0.808, 0.063, 0.013, brass)
        for z in (0.496, 0.921):
            for s in sides:
                cyl((s * 0.399, -0.569, z), 0.056, 0.147, steel, X, n=12)
                box((s * 0.341, -0.592, z), (0.113, 0.105, 0.158), gun, 0.021)
        for z in (0.545, 0.865):
            cyl((-0.61, -0.699, z), 0.061, 0.115, steel, n=12)
            box((-0.538, -0.699, z), (0.202, 0.058, 0.087), steel)
            bolt((-0.468, -0.738, z), 0.027, F, brass)
        # Wheel and dial both live on the moving door.
        disk((-0.081, -0.769, 0.632), 0.101, 0.098, gun, n=16)
        with part("Wheel", (-0.081, -0.85, 0.632)):
            ring((-0.081, -0.85, 0.632), 0.228, 0.03, brass, Y, 24, 7)
            for u, v in circle(3):
                stick(
                    (-0.081, -0.85, 0.632),
                    (-0.081 + u * 0.226, -0.85, 0.632 + v * 0.226),
                    0.031,
                    steel,
                    0.016,
                )
            disk((-0.081, -0.85, 0.632), 0.073, 0.097, brass, n=16)
            bolt((-0.081, -0.904, 0.632), 0.032, F, iron)
        disk((0.253, -0.75, 0.89), 0.128, 0.067, brass, n=24)
        with part("Dial", (0.253, -0.812, 0.89)):
            disk((0.253, -0.802, 0.89), 0.111, 0.041, iron, n=24)
            for j, (a, b) in enumerate(circle(24)):
                box(
                    (0.253 + 0.091 * a, -0.826, 0.89 + 0.091 * b),
                    (0.029 if j % 4 == 0 else 0.015, 0.009, 0.009),
                    ivory,
                    0.001,
                    (0, -j * T / 24, 0),
                )
            disk((0.253, -0.843, 0.89), 0.066, 0.062, gun, n=12)
            stamp((0.253, -0.877, 0.89), [(0, 0.014), (0, 0.064)], gold, 0.006)
        poly([(0.222, 1.041), (0.253, 0.993), (0.279, 1.041)], 0.74, 0.029, brass, F)
    motion("Door", "y", [-123, 0])
    motion("Wheel", "z", [-63, 63])
    motion("Dial", "z")
    note(clearance=["Door"])
    edit(
        "Gave the safe a deep two-shelf interior with boltwork and offset hinges carrying a brass wheel and numbered dial ticks"
    )


def collapsible():
    c = "dc9d32"
    box((0, 0, 0.121), (1.16, 1.24, 0.014), iron, 0.009)
    for s in sides:
        tube_stock((s * 0.271, 0, 0.058), 1.266, 0.212, 0.116, 0.015, gun, Y)
    socket("ForkEntry", (0, -0.633, 0.058))
    note(slot_pitch=0.542, fork_shoes=True)
    # First the end walls, then the longer sides onto a second hinge level.
    for k in range(4):
        s = -1 if k % 2 == 0 else 1
        side = k > 1
        h = 0.291 if side else 0.169
        r = 0.566 if side else 0.572
        label = ["Front", "Back", "Left", "Right"][k]
        w = 1.205 if side else 1.023
        rise = 0.651 - h
        with at(
            (s * r, 0, h) if side else (0, s * r, h),
            (0, 0, s * pi * 0.5 if side else (P if s > 0 else 0)),
        ):
            if side:
                box((0, 0, -0.108), (w, 0.042, 0.147), c, 0.007)
            for x in (-0.344, 0.344):
                for t in sides:
                    cyl((x + t * 0.127, 0, 0), 0.031, 0.073, gun, X, n=10)
                    box(
                        (x + 0.127 * t, 0, (0.122 - h) * 0.5),
                        (0.065, 0.046, h - 0.122),
                        gun,
                    )
            with part(label, O):
                for x in (-0.344, 0.344):
                    cyl((x, 0, 0), 0.029, 0.169, steel, X, n=10)
                    box((x, 0, 0.027), (0.142, 0.039, 0.061), steel)
                box((0, 0, rise * 0.5 + 0.023), (w, 0.046, rise - 0.046), c, 0.014)
                for x in row(5, 0.207):
                    flat_panel(
                        (x, -0.028, rise * 0.467),
                        0.103,
                        rise - 0.115,
                        0.026,
                        0.033,
                        tone(c, 0.843),
                    )
                for x in (-w / 2 + 0.057, w / 2 - 0.057):
                    box((x, -0.028, rise - 0.067), (0.059, 0.027, 0.114), iron)
                    bolt((x, -0.045, rise - 0.047), 0.013, F, steel)
                box((0, 0, rise - 0.022), (w, 0.061, 0.039), gold, 0.009)
                if side:
                    box((0, -0.046, rise - 0.093), (0.369, 0.021, 0.085), gun, 0.009)
                    box((0, -0.067, rise - 0.071), (0.311, 0.035, 0.037), rubber, 0.009)
                else:
                    flat_panel(
                        (0, -0.046, rise - 0.154), 0.283, 0.174, 0.022, 0.024, ivory
                    )
                    stamp(
                        (0, -0.06, rise - 0.159),
                        [
                            (-0.091, 0.047),
                            (-0.054, 0.047),
                            (-0.054, -0.047),
                            (0.057, -0.047),
                            (0.057, 0.047),
                            (0.092, 0.047),
                        ],
                        umber,
                        0.009,
                    )
        axis = "z" if side else "x"
        # +local X at front rotates the vertical direction OUT. Fold inward.
        motion(label, axis, [0, 90] if s > 0 else [-90, 0])
    note(
        clearance=["Front", "Back", "Left", "Right"],
        fold_order=["Front", "Back", "Left", "Right"],
    )
    socket("Interior", (0, 0, 0.128))
    pad(1.045, 1.046, 0.128)
    edit(
        "Split the returnable bin into four ribbed panels with two hinge heights so the short ends tuck under the sides"
    )
