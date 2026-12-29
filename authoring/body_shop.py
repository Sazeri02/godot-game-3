"""Chassis and roof equipment. Positive local Y points back toward the truck."""

from refit import *
from haulage import safety_patch
from tackle import guide_plate, helical
from frame_shop import tube_stock, punched
from balance import cylinder_wall


def pickup_fit(target="Front", plug=O, carrier=1):
    socket("Chassis", plug)
    note(install=dict(carrier=carrier, host=target, plug="Chassis"))


def face_plate():
    pickup_fit()
    for s in sides:
        x = s * 0.312
        box((x, -0.061, 0), (0.127, 0.122, 0.124), iron, 0.014)
        box((x, -0.067, 0), (0.166, 0.046, 0.152), gun, 0.012)
        for u in (-0.048, 0.048):
            bolt((x + u, -0.073, 0.081), 0.014, Z, steel)


def driving_lamp(p, r=0.125, c=iron, grill=False, color=lamp):
    with at(p, scale=r):
        lathe(
            O,
            [
                (0.921, -0.422),
                (1, -0.367),
                (0.972, 0.187),
                (0.848, 0.392),
                (0.607, 0.519),
                (0.331, 0.573),
            ],
            c,
            n=18,
            axis=Y,
        )
        ring((0, -0.406, 0), 0.894, 0.094, chrome, Y, 18, 6)
        disk((0, -0.429, 0), 0.866, 0.169, color, b=0.067, n=18)
        for j in range(-2, 3):
            x = j * 0.28
            h = sqrt(0.703 - x * x)
            cyl((x, -0.524, 0), 0.024, h * 2, cream, n=5)
        if grill:
            for t in (-0.557, 0, 0.557):
                b = sqrt(0.863 - t * t)
                tube(
                    [
                        (t, -0.409, -b),
                        (t, -0.65, -b * 0.763),
                        (t, -0.657, b * 0.765),
                        (t, -0.415, b),
                    ],
                    0.058,
                    gun,
                    n=6,
                )
        for u in (-0.671, 0.671):
            bolt((u, -0.476, 0.621), 0.063, Y, gun)
        disk((0, 0.516, 0), 0.411, 0.205, gun, n=10)
        bolt((0, 0.623, 0), 0.194, Y, steel)
        cyl((0, 0, -1.011), 0.246, 0.397, gun, n=10)


def chrome_guard():
    # Wide molding follows the front corners with a small upturn at each end.
    spine = []
    trim = []
    for s, y, z in [
        (-1.042, -0.023, 0.062),
        (-1.056, -0.081, 0.034),
        (-1.03, -0.151, 0.011),
        (-0.979, -0.184, 0.006),
        (-0.847, -0.203, 0.001),
        (-0.622, -0.212, 0),
        (0.622, -0.212, 0),
        (0.847, -0.203, 0.001),
        (0.979, -0.184, 0.006),
        (1.03, -0.151, 0.011),
        (1.056, -0.081, 0.034),
        (1.042, -0.023, 0.062),
    ]:
        spine.append((s, y, z))
        trim.append((s * 1.061, y - 0.055, z - 0.007))
    with at(scale=(1, 1, 1.324)):
        tube(spine, 0.081, chrome, n=12)
    tube(trim, 0.017, gun, n=7)
    for s in sides:
        x = 0.628 * s
        box((x, -0.213, 0.017), (0.119, 0.185, 0.394), chrome, 0.053, k=3)
        box((x, -0.293, 0.028), (0.082, 0.122, 0.291), tire, 0.036, k=2)
        for h in (-0.071, 0.108):
            bolt((x, -0.347, h), 0.013, Y, steel)
        for u in (-0.017, 0.289):
            bolt((s * (0.431 + u), -0.27, 0.05), 0.023, Y, steel)
        box((s * 0.309, -0.124, 0), (0.144, 0.107, 0.117), gun)
    flat_panel((0, -0.304, 0.017), 0.443, 0.188, 0.029, 0.026, navy)
    gasket((0, -0.321, 0.017), 0.403, 0.168, 0.024, 0.006, cream)
    digits((0, -0.324, 0.018), "1954", 0.107, ivory)
    for s in sides:
        bolt((s * 0.178, -0.323, 0.017), 0.011, Y, brass)
    edit(
        "Bent a chrome bar around the pickup nose with vertical rubber buffers and a rolled-edge 1954 plate"
    )


def rally():
    box((0, -0.159, -0.013), (1.449, 0.16, 0.117), iron, 0.021)
    tube(
        [
            (-0.674, -0.151, -0.014),
            (-0.622, -0.179, 0.13),
            (-0.538, -0.214, 0.384),
            (-0.476, -0.221, 0.443),
            (-0.386, -0.227, 0.452),
            (0.379, -0.227, 0.452),
            (0.472, -0.222, 0.443),
            (0.528, -0.215, 0.382),
            (0.636, -0.179, 0.127),
            (0.674, -0.151, -0.014),
        ],
        0.035,
        "364b57",
        n=9,
    )
    for j, x in enumerate((-0.389, -0.131, 0.131, 0.389)):
        with at(
            (x, -0.212, 0.193), (0, 0, (-0.123 if j == 0 else 0.123 if j == 3 else 0))
        ):
            driving_lamp(O, 0.119, gun, False, lamp if j in (1, 2) else "Lffaf27")
            socket("Light_" + str(j + 1), (0, -0.076, 0))
            tube(
                [
                    (0, 0.072, 0),
                    (0.041, 0.089, -0.026),
                    (0.042, 0.089, -0.126),
                    (0.003, 0.028, -0.158),
                ],
                0.009,
                rubber,
                n=6,
            )
    for s in sides:
        x = s * 0.533
        box((x, -0.151, -0.029), (0.101, 0.18, 0.156), red, 0.017)
        ring((x, -0.279, -0.064), 0.069, 0.016, red, X, 14, 6)
        cyl((x, -0.222, -0.074), 0.027, 0.126, gun, X, n=10)
        bolt((x, -0.249, 0.01), 0.024, Y, steel)
    edit(
        "Set two wide amber lamps outside a white driving pair, each with a rear pigtail and wired socket on the tubular hoop"
    )


def brush():
    box((0, -0.17, 0), (2.159, 0.141, 0.193), gun, 0.047, k=2)
    tube(
        [
            (-0.518, -0.181, 0.026),
            (-0.457, -0.19, 0.557),
            (-0.388, -0.179, 0.667),
            (-0.302, -0.177, 0.681),
            (0.311, -0.177, 0.681),
            (0.403, -0.181, 0.658),
            (0.464, -0.191, 0.54),
            (0.52, -0.181, 0.026),
        ],
        0.049,
        iron,
        n=10,
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            tube(
                [
                    (0.459, -0.184, 0.527),
                    (0.759, -0.161, 0.528),
                    (0.939, -0.129, 0.508),
                    (1.028, -0.087, 0.469),
                    (1.051, -0.032, 0.387),
                    (1.047, -0.044, 0.129),
                    (0.972, -0.16, 0.047),
                ],
                0.039,
                gun,
                n=9,
            )
            for z in (0.235, 0.361):
                stick((0.483, -0.184, z), (1.043, -0.062, z), 0.022, steel, n=8)
            with at((0.369, 0, 0), SIDE):
                poly(
                    [
                        (-0.214, -0.097),
                        (-0.249, 0.041),
                        (-0.223, 0.536),
                        (-0.185, 0.507),
                        (-0.133, 0.089),
                        (-0.083, -0.077),
                    ],
                    0,
                    0.074,
                    iron,
                )
                for z in (0.214, 0.381):
                    bolt((-0.199, z, 0.045), 0.021, Z, steel)
            box((0.369, -0.254, 0.222), (0.095, 0.093, 0.402), tire, 0.029)
            box((0.899, -0.241, 0.004), (0.233, 0.027, 0.087), orange, 0.013)
            bolt((0.768, -0.252, 0), 0.021)
    for z in (0.267, 0.404):
        cyl((0, -0.191, z), 0.031, 0.716, iron, X, n=10)
    tube(
        [
            (-0.419, -0.149, -0.054),
            (-0.332, -0.139, -0.201),
            (-0.272, -0.117, -0.231),
            (0.277, -0.117, -0.231),
            (0.347, -0.134, -0.199),
            (0.425, -0.157, -0.055),
        ],
        0.031,
        gun,
        n=8,
    )
    for x in row(5, 0.094):
        stick((x, -0.189, -0.037), (x, -0.124, -0.225), 0.018, steel)
    edit(
        "Wrapped twin brush hoops around the lamp corners with central rubber pads, amber markers and a lower sump hoop"
    )


def blade():
    # Push frame on the two bumper pads. The blade travels upward in a
    # channel rather than passing a lower pivot through the truck's nose.
    for s in sides:
        stick((s * 0.311, -0.069, 0.034), (s * 0.394, -0.322, -0.132), 0.048, gun)
        stick((s * 0.313, -0.091, -0.033), (s * 0.377, -0.331, 0.13), 0.043, iron)
        box((s * 0.39, -0.343, 0.056), (0.129, 0.107, 0.674), gun, 0.017)
        for z in (-0.236, 0.329):
            bolt((s * 0.39, -0.278, z), 0.037, Y, steel)
    box((0, -0.294, 0.066), (0.765, 0.082, 0.073), iron)
    with part("Blade", (0, -0.542, -0.11)):
        # Six bends in the mouldboard. A rolled rubber lip throws snow
        # forward and a separate steel knife meets the road.
        path = [
            (-0.712, -0.381),
            (-0.617, -0.297),
            (-0.544, -0.177),
            (-0.497, -0.026),
            (-0.51, 0.091),
            (-0.569, 0.214),
            (-0.636, 0.302),
        ]
        with at(rot=SIDE):
            poly(path + [(y + 0.071, z) for y, z in reversed(path)], 0, 2.416, "e87623")
        for x in row(5, 0.528):
            with at((x, 0, 0), SIDE):
                poly(
                    [(y + 0.039, z) for y, z in path]
                    + [(-0.419, 0.286), (-0.407, -0.215)],
                    0,
                    0.062,
                    "b45726",
                )
                bolt((-0.478, -0.069, 0.038), 0.024, Z, brass)
        box((0, -0.75, -0.376), (2.443, 0.058, 0.126), steel, 0.013, (-0.096, 0, 0))
        studs((-1.134, -0.789, -0.359), (1.134, -0.789, -0.359), 13, 0.023, Y, iron)
        tube(
            [
                (-1.222, -0.592, 0.286),
                (-1.188, -0.62, 0.312),
                (1.188, -0.62, 0.312),
                (1.222, -0.588, 0.286),
            ],
            0.029,
            rubber,
        )
        for s in sides:
            x = s * 1.119
            box((s * 0.39, -0.421, -0.092), (0.19, 0.042, 0.211), iron)
            stick((x, -0.588, 0.114), (x + s * 0.119, -0.62, 0.659), 0.014, gun)
            stick(
                (x + s * 0.093, -0.614, 0.54),
                (x + s * 0.119, -0.62, 0.665),
                0.036,
                orange,
                n=8,
            )
            with at((s * 0.844, -0.561, 0.14), (-0.532, 0, 0)):
                safety_patch(O, 0.462, 0.13, ivory, red, 3)
            socket("Marker_" + str(int(s > 0)), (x + s * 0.119, -0.62, 0.666))
        socket("CuttingEdge", (0, -0.756, -0.44))
    motion("Blade", "y", [0, 0.272], "slide")
    source.model.info["install"]["sweep"] = ["Blade"]
    note(clearance=["Blade"])
    edit(
        "Bent the plow face around five back ribs with a replaceable bolted edge, two sight poles and lift guides for 272 mm of clearance"
    )


def mesh_grid(p, w, h, r=0.008, c=gun, step=0.112):
    # Both directions end ON the border. No clipped wire ends sticking out.
    with at(p):
        slope = 0.731
        for s in sides:
            for j in range(
                -round((h + w * slope) / (2 * step)),
                round((h + w * slope) / (2 * step)) + 1,
            ):
                lo = max(-w / 2, (-h / 2 - step * j) / slope)
                hi = min(w / 2, (h / 2 - step * j) / slope)
                if hi - lo < 0.018:
                    continue
                stick(
                    (lo * s, -s * 0.006, lo * slope + step * j),
                    (hi * s, -s * 0.006, hi * slope + step * j),
                    r,
                    c,
                    n=5,
                )


def rad():
    flat_panel((0, -0.124, 0.004), 1.166, 0.155, 0.129, 0.041, navy)
    gasket((0, -0.119, 0.391), 1.043, 0.672, 0.105, 0.046, chrome)
    mesh_grid((0, -0.122, 0.386), 1.013, 0.642, 0.011, "374755", 0.091)
    gasket((0, -0.133, 0.392), 0.984, 0.621, 0.078, 0.019, navy, n=4, k=6)
    for s in sides:
        x = s * 0.439
        box((x, -0.169, 0.374), (0.039, 0.057, 0.632), gun, 0.013)
        for z in (0.099, 0.635):
            bolt((x, -0.202, z), 0.022, Y, steel)
        bolt((s * 0.478, -0.204, 0.007), 0.022, Y, steel)
    flat_panel((0.016, -0.157, 0.432), 0.254, 0.117, 0.021, 0.051, teal)
    digits((0.016, -0.171, 0.431), "8", 0.081, ivory)
    edit(
        "Clipped the diamond wire to a chromed grille surround with a little enamel badge and standoff brackets"
    )


def protection(i):
    if i < 5:
        face_plate()
        [chrome_guard, rally, brush, blade, rad][i]()
    else:
        [flank, partition, skid, slider, step][i - 5]()


def flank():
    # Two separate side rail modules with bed clamps clear of the corner eyes.
    pickup_fit("Deck", (0, 0.010, -0.369))
    for s in sides:
        x = 0.85 * s
        for y in (-0.614, 0.024, 0.601):
            box((x, y, 0.017), (0.131, 0.143, 0.034), rubber, 0.009)
            box((x, y, 0.046), (0.167, 0.144, 0.038), gun, 0.01)
            box((x, y, 0.306), (0.062, 0.069, 0.524), teal)
            box((x, y, 0.559), (0.086, 0.094, 0.066), iron, 0.009)
            for z in (0.157, 0.317, 0.492):
                bolt((x + 0.04 * s, y, z), 0.014, X, steel)
            for t in sides:
                bolt((x + 0.059 * t, y, 0.066), 0.014, Z, steel)
        tube(
            [
                (x, -0.705, 0.147),
                (x, -0.753, 0.226),
                (x, -0.752, 0.467),
                (x, -0.711, 0.513),
                (x, -0.663, 0.529),
                (x, 0.681, 0.529),
                (x, 0.724, 0.513),
                (x, 0.751, 0.467),
                (x, 0.751, 0.192),
                (x, 0.693, 0.136),
                (x, -0.655, 0.136),
                (x, -0.704, 0.147),
            ],
            0.027,
            steel,
            n=8,
        )
        for j in range(2):
            box(
                (x - s * 0.049, 0, 0.254 + j * 0.141),
                (0.051, 1.476, 0.118),
                board(oak if j else honey),
                0.009,
            )
        for t in sides:
            y = 0.458 * t
            ring((x, y, 0.55), 0.054, 0.014, gun, X, 14, 6)
            socket("Lash_" + str(s + 1) + str(t + 1), (x, y, 0.588))
            box(
                (x + s * 0.037, 0.622 * t, 0.107),
                (0.024, 0.127, 0.062),
                orange if t < 0 else cherry,
            )
    edit(
        "Raised the pickup box with two clamped timber rails, round corner tubes, four upper tie rings and orange front reflectors"
    )


def partition():
    pickup_fit("Deck", (0, 0.679, -0.003))
    for s in sides:
        x = s * 0.624
        box((x, 0, 0.018), (0.189, 0.126, 0.036), iron)
        for t in sides:
            bolt((x + t * 0.064, 0, 0.038), 0.016, Z, steel)
        with at((x, 0, 0), SIDE):
            poly(
                [(-0.044, 0.036), (0.219, 0.036), (0.032, 0.39), (-0.044, 0.39)],
                0,
                0.078,
                iron,
            )
        box((x, 0.117, 0.026), (0.141, 0.257, 0.052), gun)
        bolt((x, 0.214, 0.065), 0.021, Z, steel)
    tube(
        [
            (-0.638, 0, 0.066),
            (-0.648, 0, 0.898),
            (-0.596, 0, 1.071),
            (-0.527, 0, 1.104),
            (0.527, 0, 1.104),
            (0.602, 0, 1.071),
            (0.648, 0, 0.914),
            (0.637, 0, 0.074),
        ],
        0.044,
        teal,
        n=9,
    )
    for z in (0.134, 0.38, 1.031):
        cyl((0, 0, z), 0.035, 1.272, iron, X, n=10)
    for j in range(3):
        box((0, 0, 0.17 + j * 0.077), (1.272, 0.057, 0.054), gun, 0.012)
    mesh_grid((0, 0.008, 0.704), 1.29, 0.631, 0.012, gun, 0.146)
    for s in sides:
        beam((0, 0.041, 0.358), (0.611 * s, 0.041, 0.985), 0.044, teal, 0.009)
        x = s * 0.46
        box((x, 0, 1.132), (0.243, 0.119, 0.118), iron, 0.033)
        box((x, 0.067, 1.133), (0.211, 0.054, 0.073), "Lffab4c", 0.019)
        socket("Marker_" + str(s + 1), (x, 0.091, 1.133))
    edit(
        "Separated the lower kick rails from an open diamond window guard and fitted the base gussets to the pickup floor"
    )


def skid():
    pickup_fit("Front", (0, -2.181, 0.238))
    profile = [
        (-0.639, 0.051),
        (-0.437, 0.013),
        (-0.332, 0),
        (0.526, 0),
        (0.662, 0.038),
    ]
    with at(rot=SIDE):
        poly(
            profile + [(y, z + 0.034) for y, z in reversed(profile)], 0, 1.013, "748795"
        )
    for s in sides:
        x = s * 0.482
        for y in (-0.283, 0.44):
            box((s * 0.412, y, 0.108), (0.061, 0.144, 0.15), gun)
            box((s * 0.412, y, 0.172), (0.158, 0.154, 0.025), iron)
            bolt((s * 0.412, y, -0.004), 0.024, Z, iron)
        with at((x, 0, 0), SIDE):
            poly(
                profile + [(0.61, 0.102), (-0.293, 0.095), (-0.623, 0.082)],
                0,
                0.048,
                steel,
            )
    for u in (-0.325, -0.236, 0.236, 0.325):
        flat_panel((u, 0.096, 0.036), 0.047, 0.714, 0.027, 0.023, gun, Z)
        flat_panel((u, 0.096, -0.009), 0.065, 0.725, 0.032, 0.029, steel, Z)
    for x in row(6, 0.145):
        box((x, -0.543, 0.073), (0.079, 0.152, 0.023), iron, 0.009, (-0.189, 0, 0))
    # Service cover above a raised steel reinforcement ring.
    cyl((0, 0.09, 0.038), 0.178, 0.038, gun)
    ring((0, 0.09, 0.057), 0.134, 0.014, brass)
    bolt((0, 0.09, 0.063), 0.039, Z, iron)
    for u, v in circle(6):
        bolt((u * 0.154, 0.09 + 0.154 * v, 0.061), 0.014, Z, steel)
    edit(
        "Bent the front and tail edges of the skid plate around underbody clearances and embossed stiffening ribs around a service plug"
    )


def slider():
    pickup_fit("Step_R", (0.913, -0.414, 0.274))
    for s in sides:
        x = s * 0.978
        tube(
            [
                (s * 0.894, -0.633, 0.053),
                (s * 1.047, -0.626, 0.062),
                (s * 1.058, -0.508, 0.07),
                (s * 1.058, 0.547, 0.07),
                (s * 1.044, 0.619, 0.07),
                (s * 0.882, 0.635, 0.056),
            ],
            0.047,
            gun,
            n=10,
        )
        stick((s * 0.879, -0.63, 0.056), (s * 0.875, 0.631, 0.056), 0.038, iron)
        box((x, -0.21, 0.084), (0.17, 0.711, 0.036), iron, 0.015)
        for k in range(6):
            y = -0.48 + 0.106 * k
            box((x, y, 0.109), (0.107, 0.042, 0.024), rubber, 0.007)
        for y in (-0.502, -0.156, 0.475):
            beam((s * 0.377, y, 0.062), (s * 1.039, y, 0.051), (0.072, 0.048), gun)
            box((s * 0.396, y, 0.115), (0.096, 0.117, 0.169), iron)
            bolt((s * 1.011, y, 0.108), 0.016, Z, steel)
        socket("Step_" + str(s + 1), (x, -0.216, 0.122))
    edit(
        "Formed a tapered double rail around the pickup step with an inset tread pad and three frame outriggers on each side"
    )


def step():
    pickup_fit("Hitch", (0, 0, 0.153))
    for s in sides:
        x = s * 0.381
        box((x, 0.109, 0.121), (0.066, 0.167, 0.117), gun)
        box((x, 0.174, 0.128), (0.102, 0.085, 0.124), iron)
        cyl((x, 0.221, 0.135), 0.071, 0.091, iron, X, n=12)
        bolt((x + s * 0.05, 0.221, 0.135), 0.032, X, steel)
    with part("Step", (0, 0.221, 0.135)):
        for s in sides:
            x = s * 0.301
            cyl((x, 0.221, 0.135), 0.053, 0.055, steel, X, n=12)
            with at((x, 0, 0), SIDE):
                poly(
                    [(0.207, 0.093), (0.418, 0.01), (0.451, 0.068), (0.243, 0.172)],
                    0,
                    0.046,
                    gun,
                )
        flat_panel((0, 0.449, 0.071), 1.012, 0.28, 0.048, 0.046, gun, Z)
        for x in row(13, 0.073):
            box((x, 0.444, 0.107), (0.043, 0.218, 0.029), rubber, 0.008)
        for x in (-0.388, 0.388):
            box((x, 0.586, 0.069), (0.191, 0.023, 0.042), cherry, 0.009)
        socket("Foot", (0, 0.454, 0.123))
    motion("Step", "x", [0, 84])
    source.model.info["install"]["sweep"] = ["Step"]
    note(clearance=["Step"])
    edit(
        "Shortened and hinged a rear step beside the hitch, with raised nonslip ribs and two rear reflectors"
    )


def foglights():
    face_plate()
    for s in sides:
        x = s * 0.311
        tube(
            [
                (x, -0.089, 0),
                (x, -0.184, -0.006),
                (0.512 * s, -0.165, -0.016),
                (0.669 * s, -0.169, 0.008),
            ],
            0.034,
            gun,
        )
        p = (s * 0.667, -0.166, 0.143)
        with at(p, (0, 0, 0.133 * s)):
            driving_lamp(O, 0.138, teal, True, "Lffd34f")
            ring((0, 0.01, 0), 0.133, 0.013, gun, Y, 16, 6)
            tube(
                [
                    (0, 0.083, 0),
                    (-0.027 * s, 0.1, -0.035),
                    (-0.033 * s, 0.079, -0.127),
                    (-0.077 * s, 0, -0.139),
                ],
                0.009,
                rubber,
            )
            socket("Beam_" + ("L" if s < 0 else "R"), (0, -0.105, 0))
    edit(
        "Moved separate yellow foglamps out to the corners, fitted front stone guards, angle brackets and flexible supply cables"
    )


def lightbar():
    pickup_fit("Roof")
    for s in sides:
        x = 0.52 * s
        with at((x, 0, 0.004), (0, 0.066 * s, 0)):
            flat_panel(O, 0.231, 0.186, 0.021, 0.032, rubber, Z)
        box((x, 0, 0.029), (0.178, 0.121, 0.034), iron)
        box((x + 0.069 * s, 0, 0.119), (0.032, 0.103, 0.226), gun, 0.009)
        for u in (-0.052, 0.052):
            bolt((x + u, 0, 0.048), 0.017, Z, steel)
        bolt((x + 0.096 * s, 0, 0.162), 0.029, X, steel)
    key = "Tilt"
    with part(key, (0, 0, 0.161)):
        flat_panel((0, 0, 0.161), 1.12, 0.157, 0.124, 0.046, iron)
        flat_panel((0, -0.062, 0.161), 1.051, 0.123, 0.024, 0.039, rubber)
        for j, x in enumerate(row(11, 0.091)):
            with at((x, -0.082, 0.161)):
                disk(O, 0.041, 0.023, chrome, n=10)
                disk(
                    (0, -0.009, 0),
                    0.03,
                    0.03,
                    "Lfff8ce" if j > 0 and j < 10 else "Lffa145",
                    n=10,
                )
                box((0, -0.026, 0), (0.017, 0.005, 0.029), white)
        for z in row(4, 0.031):
            box((0, 0.064, 0.161 + z), (1.012, 0.047, 0.012), gun, 0.004)
        socket("Beam", (0, -0.111, 0.161))
    motion(key, "x", [-17, 13])
    note(clearance=[key])
    source.model.info["install"]["sweep"] = [key]
    edit(
        "Recessed eleven reflectors into a finned housing and replaced the floating bar with a tilting light between roof feet"
    )


def beacon():
    pickup_fit("Roof")
    lathe(
        O,
        [(0.11, 0), (0.168, 0.012), (0.176, 0.026), (0.166, 0.071), (0.134, 0.096)],
        iron,
        20,
    )
    ring((0, 0, 0.073), 0.151, 0.012, gun, Z, 20, 5)
    for u, v in circle(6):
        bolt((0.156 * u, 0.156 * v, 0.058), 0.014, Z, steel)
    # A thin amber cover reveals a rotating lamp and silver backing cup.
    lathe(
        O,
        [
            (0.145, 0.086),
            (0.139, 0.266),
            (0.127, 0.323),
            (0.094, 0.344),
            (0.046, 0.354),
        ],
        "Gff8f27",
        22,
    )
    for z in (0.103, 0.138, 0.171, 0.257, 0.286):
        ring((0, 0, z), 0.144 - z * 0.038, 0.007, "Gff8125", Z, 20, 5)
    for u, v in circle(4):
        stick(
            (u * 0.161, v * 0.161, 0.059), (u * 0.14, v * 0.14, 0.343), 0.009, gun, n=7
        )
    ring((0, 0, 0.341), 0.138, 0.012, gun, Z, 20, 6)
    with part("Reflector", (0, 0, 0.209)):
        cyl((0, 0, 0.131), 0.038, 0.065, brass)
        disk((0, 0.017, 0.216), 0.092, 0.073, orange, n=18)
        disk((0, -0.018, 0.216), 0.08, 0.044, "Lff9826", n=16)
        ell((0, -0.038, 0.216), (0.054, 0.054, 0.064), "Lfff5ae")
        socket("Beam", (0, -0.133, 0.216))
    motion("Reflector", "y")
    note(clearance=["Reflector"])
    edit(
        "Separated the rotating cup from its amber prismatic lens and bolted cage so the light socket can revolve inside the cover"
    )


def spotlight():
    pickup_fit("Roof")
    cyl((0, 0, 0.024), 0.231, 0.048, rubber, n=20)
    cyl((0, 0, 0.067), 0.21, 0.052, gun, n=20)
    for u, v in circle(8):
        bolt((0.179 * u, 0.179 * v, 0.098), 0.019, Z, brass)
    with part("Pan", (0, 0, 0.117)):
        cyl((0, 0, 0.147), 0.159, 0.076, teal, n=20)
        tube(
            [
                (-0.246, 0, 0.42),
                (-0.246, 0, 0.231),
                (-0.214, 0, 0.178),
                (-0.117, 0, 0.155),
                (0.117, 0, 0.155),
                (0.214, 0, 0.178),
                (0.246, 0, 0.231),
                (0.246, 0, 0.42),
            ],
            0.032,
            gun,
            n=8,
        )
        for s in sides:
            cyl((s * 0.244, 0, 0.418), 0.064, 0.073, iron, X, n=14)
            bolt((s * 0.286, 0, 0.418), 0.039, X, brass)
        with part("Aim", (0, 0, 0.418)):
            lathe(
                (0, 0, 0.418),
                [
                    (0.187, -0.209),
                    (0.197, -0.193),
                    (0.197, -0.157),
                    (0.179, -0.134),
                    (0.171, 0.098),
                    (0.153, 0.153),
                    (0.126, 0.187),
                    (0.077, 0.211),
                ],
                "eab03d",
                22,
                Y,
            )
            for y in (0.051, 0.084, 0.116):
                ring((0, y, 0.418), 0.169 - y * 0.057, 0.012, gun, Y, 20, 6)
            for s in sides:
                cyl((s * 0.177, 0, 0.418), 0.037, 0.053, steel, X, n=12)
            disk((0, -0.211, 0.418), 0.171, 0.031, steel, n=20)
            disk((0, -0.231, 0.418), 0.151, 0.042, lamp, n=20)
            ring((0, -0.255, 0.418), 0.132, 0.008, cream, Y, 20, 5)
            ell((0, -0.249, 0.418), (0.066, 0.029, 0.066), white)
            tube(
                [
                    (-0.089, 0.159, 0.414),
                    (-0.087, 0.272, 0.413),
                    (-0.056, 0.297, 0.413),
                    (0.059, 0.297, 0.413),
                    (0.088, 0.275, 0.413),
                    (0.089, 0.162, 0.414),
                ],
                0.018,
                gun,
            )
            cyl((0, 0.297, 0.413), 0.026, 0.126, board(wood), X, n=12)
            socket("Beam", (0, -0.289, 0.418))
    motion("Pan", "y")
    motion("Aim", "x", [-23, 14])
    note(clearance=["Pan", "Aim"])
    source.model.info["install"]["sweep"] = ["Aim"]
    edit(
        "Nested an aim pivot inside the rotating yoke and turned a concentric reflector, cooling fins and a wooden steering grip"
    )


def electrics(i):
    if i < 4:
        [foglights, lightbar, beacon, spotlight][i]()
    else:
        [battery, alternator, solar, camera][i - 4]()


def battery():
    socket("Base")
    flat_panel((0, 0, 0.014), 0.421, 0.259, 0.028, 0.019, iron, Z)
    press(
        (0, 0, 0.024),
        [
            (0, 0.382, 0.212, 0.021),
            (0.017, 0.397, 0.224, 0.024),
            (0.197, 0.401, 0.225, 0.027),
            (0.209, 0.398, 0.219, 0.029),
        ],
        "273839",
    )
    for x in row(6, 0.066):
        box((x, 0.111, 0.132), (0.022, 0.014, 0.178), pine, 0.005)
    for s in sides:
        for y in (-0.067, 0.067):
            box((s * 0.196, y, 0.122), (0.02, 0.016, 0.187), iron, 0.004)
        for x in (-0.16, 0.16):
            box((x, s * 0.112, 0.11), (0.033, 0.014, 0.16), teal, 0.003)
        cyl((s * 0.194, 0, 0.227), 0.023, 0.054, gun, X, n=12)
        bolt((s * 0.253, 0, 0.227), 0.014, X, steel)
    box((0, 0, 0.252), (0.419, 0.242, 0.051), red, 0.013)
    box((0, 0, 0.279), (0.394, 0.217, 0.016), "92362b", 0.006)
    for x in row(6, 0.056):
        cyl((x, 0.061, 0.298), 0.019, 0.029, tire, n=10)
        box((x, 0.061, 0.313), (0.027, 0.005, 0.004), steel, 0.001)
    for s in sides:
        x = s * 0.153
        cyl((x, -0.054, 0.302), 0.027, 0.042, red if s > 0 else iron, n=12)
        cyl((x, -0.054, 0.328), 0.017, 0.031, steel, n=12)
        ring((x, -0.054, 0.323), 0.021, 0.007, brass if s > 0 else gun, n=12, k=5)
        socket("Positive" if s > 0 else "Negative", (x, -0.054, 0.343))
        x *= 0.626
        box((x, -0.054, 0.289), (0.025, 0.006, 0.005), cream, 0.001)
        if s > 0:
            box((x, -0.054, 0.288), (0.006, 0.025, 0.005), cream, 0.001)
    flat_panel((0, -0.113, 0.137), 0.262, 0.128, 0.007, 0.014, sand)
    flat_panel((-0.068, -0.119, 0.137), 0.108, 0.111, 0.005, 0.01, pine)
    poly(
        [
            (-0.043, 0.186),
            (-0.087, 0.167),
            (-0.104, 0.126),
            (-0.069, 0.135),
            (-0.081, 0.091),
            (-0.026, 0.148),
            (-0.061, 0.148),
        ],
        0.124,
        0.004,
        gold,
        F,
    )
    digits((0.055, -0.119, 0.147), "12", 0.065, umber)
    stamp((0.055, -0.12, 0.104), [(-0.053, 0), (0.053, 0)], red, 0.004)
    with part("Handle", (0, 0, 0.227)):
        tube(
            [
                (-0.236, 0, 0.227),
                (-0.236, 0, 0.336),
                (-0.183, 0, 0.402),
                (-0.119, 0, 0.409),
                (0.125, 0, 0.409),
                (0.185, 0, 0.402),
                (0.236, 0, 0.336),
                (0.236, 0, 0.227),
            ],
            0.012,
            gun,
            n=8,
        )
        cyl((0, 0, 0.409), 0.023, 0.255, tire, X, 0.006, n=12)
        for x in row(7, 0.033):
            ring((x, 0, 0.409), 0.022, 0.003, "R474450", X, 10, 5)
        socket("Grip", (0, 0, 0.409))
    motion("Handle", "x", [-21, 17])
    note(clearance=["Handle"])
    edit(
        "Moulded cooling ribs into the case with a recessed 12 volt label, separate polarity posts, vent plugs and a pivoting bail"
    )


def alternator():
    # Compact alternator with exposed copper armature visible through real gaps.
    socket("Base")
    p = V((0, 0, 0.173))
    for s in sides:
        x = s * 0.134
        box((x, 0, 0.017), (0.099, 0.244, 0.034), gun)
        with at((0, 0, 0)):
            poly(
                [
                    (x - 0.044, 0.023),
                    (x + 0.044, 0.023),
                    (x + 0.019, 0.128),
                    (x - 0.024, 0.124),
                ],
                0,
                0.082,
                steel,
                F,
            )
        for y in (-0.087, 0.087):
            bolt((x, y, 0.041), 0.014, Z, steel)
    for s in sides:
        y = s * 0.12
        lathe(
            p + V((0, y, 0)),
            [
                (0.052, -0.021),
                (0.132, -0.021),
                (0.143, -0.011),
                (0.143, 0.01),
                (0.131, 0.021),
                (0.054, 0.021),
            ],
            gun,
            22,
            Y,
            False,
            True,
        )
        ring(p + V((0, y, 0)), 0.139, 0.009, steel, Y, n=22, k=5)
    for j in range(14):
        with at(p, (0, T * j / 14, 0)):
            box((0, 0, 0.134), (0.021, 0.221, 0.024), steel, 0.005, (0, 0.038, 0.126))
            for k in range(3):
                ring((0, (k - 1) * 0.053, 0.084), 0.029, 0.007, copper, Y, 10, 5)
            if j % 2 == 0:
                bolt((0, -0.141, 0.106), 0.013, Y, iron)
    disk(p, 0.094, 0.212, iron)
    disk((0, 0.164, 0.173), 0.089, 0.082, iron)
    for s in sides:
        disk((s * 0.037, 0.211, 0.173), 0.024, 0.037, red if s > 0 else gun, n=9)
        bolt((s * 0.037, 0.235, 0.173), 0.014, Y, brass)
    with part("Pulley", (0, -0.166, 0.173)):
        disk((0, -0.138, 0.173), 0.046, 0.056, gun, n=14)
        lathe(
            (0, -0.176, 0.173),
            [
                (0.05, -0.046),
                (0.067, -0.038),
                (0.067, -0.029),
                (0.049, -0.023),
                (0.049, -0.015),
                (0.068, -0.011),
                (0.068, -0.003),
                (0.049, 0.004),
                (0.049, 0.011),
                (0.068, 0.017),
                (0.068, 0.022),
                (0.047, 0.026),
            ],
            steel,
            18,
            Y,
        )
        bolt((0, -0.228, 0.173), 0.03, Y, iron)
        socket("Belt", (0, -0.191, 0.173))
    motion("Pulley", "z")
    note(clearance=["Pulley"])
    edit(
        "Opened the alternator casing around copper coils and cut two V grooves into a rotating pulley with rear terminals and mounting ears"
    )


def panel(w, d, cols, rows):
    box(O, (w, d, 0.045), gun, 0.011)
    box((0, 0, 0.021), (w - 0.034, d - 0.041, 0.016), "1a344d", 0.008)
    for s in sides:
        box((s * (w / 2 - 0.009), 0, 0.022), (0.018, d, 0.032), steel, 0.005)
        box((0, s * (d / 2 - 0.009), 0.022), (w, 0.018, 0.031), steel, 0.005)
    dx = (w - 0.062) / cols
    dy = (d - 0.061) / rows
    for j, x in enumerate(row(cols, dx)):
        for k, y in enumerate(row(rows, dy)):
            with at((x, y, 0.031)):
                m, n = dx * 0.477, dy * 0.478
                b = 0.017
                poly(
                    [
                        (-m + b, -n),
                        (m - b, -n),
                        (m, -n + b),
                        (m, n - b),
                        (m - b, n),
                        (-m + b, n),
                        (-m, n - b),
                        (-m, -n + b),
                    ],
                    0,
                    0.007,
                    ["3f507c", "385779", "3a4b77", "455c87"][(j + 2 * k) % 4],
                )
                for s in sides:
                    box((m * s * 0.433, 0, 0.004), (0.004, dy, 0.002), "92b4c5", 0)


def solar():
    pickup_fit("Roof")
    for s in sides:
        box((s * 0.257, 0, 0.034), (0.074, 0.558, 0.068), iron, 0.01)
        box((s * 0.257, 0, 0.08), (0.117, 0.676, 0.037), steel, 0.009)
        for y in (-0.317, 0.317):
            bolt((s * 0.256, y, 0.102), 0.014, Z, gun)
    with at((0, 0, 0.116)):
        panel(0.88, 0.703, 4, 4)
    box((0, 0.157, 0.061), (0.23, 0.141, 0.061), iron, 0.011)
    for s in sides:
        x = s * 0.463
        tube(
            [
                (0.081 * s, 0.182, 0.064),
                (0.173 * s, 0.235, 0.051),
                (0.159 * s, 0.312, 0.047),
                (0.14 * s, 0.369, 0.039),
                (0.097 * s, 0.391, 0.039),
            ],
            0.009,
            rubber if s < 0 else red,
        )
        socket("Wire_" + str(s + 1), (s * 0.097, 0.391, 0.039))
        label = "Panel_L" if s < 0 else "Panel_R"
        for y in (-0.237, 0.237):
            cyl((x, y, 0.178), 0.028, 0.087, gun, Y, n=10)
            beam((s * 0.411, y, 0.119), (x, y, 0.17), (0.037, 0.059), gun, 0.006)
        with part(label, (x, 0, 0.178)):
            with at((s * 0.684, 0, 0.116)):
                panel(0.391, 0.703, 2, 4)
            for y in (-0.237, 0.237):
                for t in sides:
                    u = y + t * 0.071
                    cyl((x, u, 0.178), 0.022, 0.039, steel, Y, n=10)
                    beam((s * 0.514, u, 0.129), (x, u, 0.175), 0.027, steel, 0.005)
            box((s * 0.786, 0, 0.086), (0.062, 0.368, 0.022), teal, 0.007)
    motion("Panel_L", "z", [-180, 0])
    motion("Panel_R", "z", [0, 180])
    note(clearance=["Panel_L", "Panel_R"], fold_order=["Panel_L", "Panel_R"])
    source.model.info["install"]["sweep"] = ["Panel_L", "Panel_R"]
    edit(
        "Split the solar roof into a fixed center array and two independently folding wings with bus wires, hinge knuckles and a junction box"
    )


def camera():
    # Keep the lens facing the back of the truck and aim downward by default.
    pickup_fit("Tail", (0, 0.059, -0.01))
    flat_panel((0, 0.071, 0.016), 0.232, 0.104, 0.027, 0.026, iron, Z)
    for s in sides:
        x = s * 0.1
        tube([(x, 0.044, 0.021), (x, 0.086, 0.082), (x, 0.099, 0.121)], 0.012, steel)
        cyl((x, 0.102, 0.12), 0.023, 0.028, gun, X, n=10)
        bolt((s * 0.119, 0.102, 0.12), 0.013, X, brass)
    with part("Angle", (0, 0.102, 0.12)):
        with at((0, 0.102, 0.12), (0.253, 0, P)):
            box(O, (0.163, 0.104, 0.105), tire, 0.022, k=2)
            box((0, -0.043, 0.055), (0.163, 0.13, 0.012), gun, 0.005)
            disk((0, -0.052, 0), 0.043, 0.038, teal)
            disk((0, -0.071, 0), 0.039, 0.019, iron)
            disk((0, -0.083, 0), 0.031, 0.013, "263a55")
            disk((0, -0.09, 0), 0.016, 0.006, "17283b")
            ell((-0.012, -0.096, 0.011), (0.006, 0.003, 0.005), sky, n=7)
            for x in (-0.058, 0.058):
                for z in (-0.016, 0.016):
                    disk((x, -0.052, z), 0.008, 0.008, lamp, n=7)
            socket("Lens", (0, -0.102, 0))
    motion("Angle", "x", [-19, 10])
    note(clearance=["Angle"])
    source.model.info["install"]["sweep"] = ["Angle"]
    edit(
        "Recessed a blue lens under a rain hood with four reversing LEDs and an angle-adjustable steel bracket"
    )
