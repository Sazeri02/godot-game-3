"""Fuel, electricity and service bays. Traffic envelopes are visible as
named threshold markers in Godot and tested using the loaded Bluebell pickup.
"""

from highstreet import *

petrol = gloss("c7372a")
signal = gloss("ee8b22")
marina = gloss("235569")
enamel_white = gloss("ffedc5")


def drive_specs(label, inside, reverse=True):
    source.model.info["passages"][label].update(drive_inside=inside, reverse=reverse)


def through_lane(name, p, w, h, length, normal=F, inside=0, kind="vehicle", add=True):
    if add:
        socket(name, p)
    route_mark(name, w, h, kind, V(p) + V((0, 0, 0.038)), axis=normal, length=length)
    drive_specs(name, inside if inside else 0.5 * length)


def loop_lead(x, y, z, height, c=petrol, hose=0.041, wide=0.359):
    # The nozzle hangs from the holster. The hose exits above it, dips below
    # the trigger and comes back to the ferrule at the back of the grip.
    with at((x, y, z)):
        line = bez(
            [
                (0, 0, height),
                (0.224, 0, height + 0.177),
                (wide, 0.012, height - 0.273),
                (wide, 0.02, height * 0.443),
            ],
            7,
        )
        line += bez(
            [
                (wide, 0.02, height * 0.443),
                (wide, -0.054, -0.121),
                (0.294, -0.204, -0.151),
                (0.196, -0.247, 0.394),
            ],
            8,
        )[1:]
        line += bez(
            [
                (0.196, -0.247, 0.394),
                (0.181, -0.267, 0.641),
                (0.181, -0.272, 0.634),
                (0.166, -0.275, 0.716),
            ],
            4,
        )[1:]
        tube(line, hose, rubber, n=8)
        cyl((0, 0, height), 0.076, 0.123, gun, X, b=0.012, n=10)
        box((-0.012, -0.162, 0.953), (0.136, 0.285, 0.286), gun, 0.017)
        with at((0.127, -0.269, 0.892), rot=(0, -0.234, 0)):
            cyl((0, 0, -0.177), 0.068, 0.129, tin, n=10)
            box(O, (0.131, 0.127, 0.313), rubber, 0.025)
            box((0, 0, 0.171), (0.199, 0.158, 0.154), c, 0.037)
            tube(
                [
                    (0.017, 0, -0.092),
                    (-0.142, 0, -0.056),
                    (-0.142, 0, 0.114),
                    (0, 0, 0.144),
                ],
                0.024,
                steel,
                n=7,
            )
            stick((-0.077, 0, 0.137), (-0.064, 0, -0.017), 0.026, iron, n=6)
            tube(
                [
                    (0, 0, 0.171),
                    (-0.113, 0.01, 0.174),
                    (-0.206, 0.074, 0.151),
                    (-0.299, 0.15, 0.119),
                ],
                0.046,
                chrome,
                n=8,
            )


def dial_station(x, i):
    with at((x, 0, 0.184)):
        press(
            O,
            [
                (0, 1.171, 0.821, 0.106),
                (0.137, 1.171, 0.821, 0.106),
                (0.169, 0.983, 0.664, 0.09),
            ],
            gun,
        )
        press(
            O,
            [
                (0.119, 0.964, 0.659, 0.094),
                (1.363, 0.896, 0.607, 0.102),
                (1.57, 1.091, 0.644, 0.112),
                (2.252, 1.112, 0.696, 0.114),
                (2.39, 0.862, 0.581, 0.143),
            ],
            petrol,
        )
        for z in [0.278, 1.314, 1.394, 2.141]:
            flat_panel(
                (0, 0, z), 1.129 if z > 1.47 else 0.987, 0.727, 0.052, 0.101, chrome, Z
            )
        for s in sides:
            with at(rot=(0, 0, P if s > 0 else 0)):
                flat_panel((0, -0.332, 1.823), 0.884, 0.593, 0.086, 0.123, creamery)
                gauge((-0.139, -0.35, 1.849), 0.223)
                flat_panel((0.239, -0.389, 1.906), 0.234, 0.168, 0.029, 0.026, ink)
                digits((0.239, -0.407, 1.902), str(i + 1), 0.113, white)
                disk((0.251, -0.39, 1.729), 0.056, 0.026, chrome, n=11)
                flat_panel((0, -0.312, 0.831), 0.547, 0.649, 0.067, 0.175, creamery)
                poly(
                    [
                        (0, 1.066),
                        (-0.117, 0.871),
                        (-0.139, 0.787),
                        (-0.094, 0.683),
                        (0, 0.644),
                        (0.104, 0.702),
                        (0.137, 0.811),
                    ],
                    0.351,
                    0.051,
                    marina,
                    F,
                )
        cyl((0, 0, 2.461), 0.137, 0.261, steel, n=14)
        disk((0, 0, 2.816), 0.394, 0.204, creamery, n=19, b=0.046)
        ring((0, 0, 2.816), 0.371, 0.046, chrome, Y, n=19, k=6)
        for s in sides:
            star((0, s * 0.101, 2.816), 0.299, petrol, 0.041, 5)
        with at(scale=(-1 if i % 2 else 1, 1, 1)):
            loop_lead(0.514, 0.08, 0.197, 1.779, petrol, 0.043, 0.578)
        socket("Pump_" + str(i + 1), (0, -0.512, 1.12))


def modern_pump(x, i, charger=False):
    with at((x, 0, 0.184)):
        accent = gloss("36ae95") if charger else signal
        foot = 1.036 if charger else 1.212
        press(
            O,
            [
                (0, foot + 0.1, 0.898, 0.15),
                (0.18, foot + 0.1, 0.898, 0.15),
                (0.238, foot, 0.726, 0.114),
            ],
            gun,
            n=3,
        )
        press(
            O,
            [
                (0.179, foot, 0.674, 0.119),
                (1.826, foot, 0.674, 0.119),
                (2.113, foot - 0.13, 0.617, 0.159),
            ],
            enamel_white,
            n=3,
        )
        press(
            O,
            [
                (2.01, foot + 0.048, 0.724, 0.119),
                (2.213, foot + 0.027, 0.684, 0.136),
                (2.292, foot - 0.052, 0.621, 0.168),
            ],
            accent,
            n=4,
        )
        for s in sides:
            with at(rot=(0, 0, P if s > 0 else 0)):
                flat_panel((0, -0.337, 1.569), 0.793, 0.772, 0.059, 0.109, marina)
                flat_panel((0, -0.374, 1.702), 0.629, 0.26, 0.033, 0.042, ink)
                digits(
                    (0, -0.396, 1.694),
                    "096" if charger else "168",
                    0.159,
                    "A77ffdb",
                    r=0.053,
                )
                for j, col in enumerate([red, leaf, lamp]):
                    box(
                        ((j - 1) * 0.178, -0.387, 1.384),
                        (0.127, 0.049, 0.094),
                        col,
                        0.016,
                    )
                flat_panel((0, -0.343, 0.736), 0.729, 0.732, 0.041, 0.119, accent)
                if charger:
                    poly(
                        [
                            (-0.184, 0.688),
                            (0.031, 1.007),
                            (0.144, 1.007),
                            (0.043, 0.807),
                            (0.194, 0.807),
                            (-0.082, 0.446),
                            (-0.031, 0.688),
                        ],
                        0.379,
                        0.038,
                        white,
                        F,
                    )
                else:
                    digits((0, -0.375, 0.744), str(i + 1), 0.371, white, r=0.071)
        for t in sides:
            with at(scale=(t, 1, 1)):
                loop_lead(
                    foot * 0.5 - 0.01,
                    0.104,
                    0.136,
                    1.751,
                    accent if t < 0 else marina,
                    0.038,
                    0.417,
                )
        socket(("Charge_" if charger else "Pump_") + str(i + 1), (0, -0.46, 1.126))


def bollard(p, c=signal):
    with at(p):
        cyl((0, 0, 0.057), 0.173, 0.117, gun, n=10, b=0.01)
        cyl((0, 0, 0.479), 0.108, 0.913, c, n=11, b=0.036)
        cyl((0, 0, 0.749), 0.111, 0.117, cream, n=11, b=0)


def fuel_island(center, width, depth, h, shade, n, style):
    with at(center):
        electric = style == "solar"
        rural = style == "old"
        streamline(O, width - 1.126, 1.961, 0.761, 0.193, basalt)
        streamline((0, 0, 0.076), width - 1.019, 1.995, 0.771, 0.139, gloss("d9d2b8"))
        for j, x in enumerate(row(n, (width - 1.13) / n)):
            if rural:
                dial_station(x, j)
            else:
                modern_pump(x, j, electric)
        xs = [0] if rural else list(row(n - 1, (width - 1.13) / n))
        for x in xs:
            with at((x, 0.426, 0)):
                box((0, 0, h * 0.5), (0.356, 0.369, h), marina, 0.028)
                box((0, 0, 0.667), (0.447, 0.459, 0.902), shade, 0.03)
                box((0, -0.206, h - 0.146), (0.319, depth - 0.363, 0.32), tin, 0.021)
                for s in sides:
                    beam(
                        (0, 0, h - 1.141),
                        (0, s * 1.208 - 0.246, h - 0.167),
                        0.156,
                        steel,
                        0.017,
                    )
                    for t in sides:
                        flat_panel(
                            (0.464 * s, t * 1.116, h - 0.043),
                            0.459,
                            1.117,
                            0.087,
                            0.081,
                            chrome,
                            Z,
                            n=2,
                        )
                        flat_panel(
                            (0.464 * s, t * 1.116, h - 0.099),
                            0.356,
                            0.989,
                            0.042,
                            0.057,
                            lamp,
                            Z,
                            n=2,
                        )
        for s in sides:
            for y in (-0.555, 0.556):
                bollard(((width * 0.5 - 1.083) * s, y, 0.208), shade)
        if not electric:
            streamline(
                (0, 0, h - 0.022), width + 0.124, depth + 0.109, 0.583, 0.212, chrome
            )
            streamline((0, 0, h + 0.113), width, depth, 0.545, 0.356, shade)
            streamline(
                (0, 0, h + 0.453), width + 0.035, depth + 0.043, 0.536, 0.153, creamery
            )
            if rural:
                enamel(
                    (0, -depth * 0.5 - 0.017, h + 0.311),
                    "GAS",
                    0.267,
                    cream,
                    0.062,
                    2.442,
                    slant=0.14,
                    name="CanopyLetters",
                )
                disk(
                    (-1.257, -depth * 0.5 - 0.031, h + 0.281),
                    0.362,
                    0.135,
                    marina,
                    n=20,
                    b=0.023,
                )
                star((-1.257, -depth * 0.5 - 0.119, h + 0.284), 0.287, cream, 0.038)
            else:
                enamel(
                    (0, -depth * 0.5 - 0.019, h + 0.309),
                    "FUEL",
                    0.278,
                    marina,
                    0.057,
                    1.951,
                    name="CanopyLetters",
                )
        else:
            streamline(
                (0, 0, h - 0.018), width + 0.067, depth + 0.117, 0.288, 0.227, shade
            )
            with at((0, 0, h + 0.741), (0.163, 0, 0)):
                for x in row(9, width / 9):
                    box((x, 0, -0.097), (0.108, depth, 0.17), chrome, 0.01)
                    for y in row(2, (depth - 0.108) * 0.5):
                        with at((x, y, 0)):
                            box(
                                O,
                                ((width - 0.049) / 9, depth * 0.5 - 0.093, 0.118),
                                chrome,
                                0.011,
                            )
                            box(
                                (0, 0, 0.07),
                                ((width - 0.672) / 9, depth * 0.5 - 0.182, 0.074),
                                gloss("274576"),
                                0.009,
                            )
                            for j in row(3, width / 36):
                                box(
                                    (j, 0, 0.112),
                                    (0.012, depth * 0.5 - 0.214, 0.01),
                                    steel,
                                    0,
                                )
                            box(
                                (0, 0, 0.117),
                                (width / 9 - 0.092, 0.023, 0.012),
                                steel,
                                0,
                            )
            for y in (-1.614, 1.614):
                box(
                    (0, y, h + 0.556 + 0.163 * y),
                    (width - 0.418, 0.157, 0.142),
                    tin,
                    0.009,
                )
                for x in xs:
                    box(
                        (x, y, h + 0.339 + y * 0.084),
                        (0.168, 0.214, 0.298 + 0.163 * y),
                        gun,
                        0.009,
                    )
        through_lane("Entry", (0, -3.026, 0), 3.054, h - 0.493, width, X, kind="lane")
        through_lane(
            "ReturnLane",
            (0, 3.026, 0),
            3.054,
            h - 0.493,
            width,
            (-1, 0, 0),
            kind="lane",
        )
        for s, label in [(-1, "West"), (1, "East")]:
            socket(label, (width * 0.5 * s, -3.026, 0))


def old_filling():
    edit(
        "Built a drive-through island with two dial pumps, hanging hoses, four bollards, globe signs and an enamel canopy on a centre mast. Opened a cashier's cottage opposite the second lane."
    )
    fuel_island((0, -3.623, 0), 9.144, 6.79, 4.026, petrol, 2, "old")
    w, d, h = 7.237, 5.73, 3.816
    with at((0, 4.859, 0)):
        plinth(w, d)
        level(
            w,
            d,
            floor0,
            h,
            "ffe6ac",
            [
                [
                    entry(-1.772, 1.324, c=vermilion, number="8", key="Cashier"),
                    show_window(1.224, 3.414, vermilion, cols=3),
                ],
                simple_row([-0.884, 1.376], "shut", vermilion, w=1.051, h=1.476),
                [
                    entry(2.035, c=juniper, key="Store", name="Yard"),
                    hatch(-0.819, 2.344, 1.16, 1.156, cols=3),
                ],
                simple_row([0], "leaf", vermilion, 1.451, pot=True),
            ],
            vermilion,
            "b4513e",
        )
        hip_roof(w, d, h + floor0, 1.937, "c93c2c", 0.08, 0.367, creamery)
        coalstack((2.204, 1.397, 4.116), 1.821, "a85238", 1)
        with at((0, -d * 0.5, 0.166)):
            house_sign(w, marina, 3.119, "PAY", 0.391, cream, length=1.221)
            for s in sides:
                lantern_bracket((-1.798 + 0.933 * s, -0.115, 2.23), 0.794)
            with at((1.221, 0.412, 0.729)):
                box((0, 0, 0.216), (3.387, 0.536, 0.427), pitchpine, 0.032)
                box((0, 0.018, -0.363), (3.186, 0.473, 0.758), larch, 0.015)
                box((-0.649, 0, 0.607), (0.546, 0.469, 0.368), tin, 0.053)
                box((-0.647, -0.199, 0.633), (0.355, 0.099, 0.139), ink, 0.014)
                socket("Counter", (0.764, -0.608, 0.427))


def sectional(
    x,
    w,
    h,
    c,
    index=0,
    depth=3.621,
    n=16,
    radius=0.588,
    port=None,
    band=creamery,
    freight=False,
):
    """Door across a -Y facing wall. Pitch is arc length on the return.
    The hidden mechanism has its own Node3D. Each rigid child is centred
    on its two bearings in the travelling track, never scaled."""
    key = "Roller_" + str(index)
    port = port or "Service_" + str(index)

    def draw():
        pitch = h / n
        y = 0.262
        z = 0.031
        end = h + 0.272
        stop = h + 0.5 * P * radius + 0.004
        panels = []
        for t in sides:
            a = t * (w * 0.5 + 0.045)
            box((a, 0.028, h * 0.5), (0.182, 0.329, h), tin, 0.013)
            box((a, -0.156, h * 0.5), (0.117, 0.076, h), c, 0.008)
            box((a, -0.148, 0.412), (0.187, 0.163, 0.824), signal, 0.013)
            for j in range(3):
                box((a, -0.228, 0.146 + j * 0.216), (0.197, 0.03, 0.091), coal, 0)
            tube(
                [(a, y, 0.016), (a, y, h + z - 0.125)]
                + [
                    (
                        a,
                        y + radius * (1 - cos(P * k / 20)),
                        h + z + radius * sin(P * k / 20),
                    )
                    for k in range(11)
                ]
                + [(a, y + end, h + z + radius)],
                0.064,
                tin,
                n=7,
            )
            box(
                (a, y + end, h + z + radius + 0.137), (0.134, 0.093, 0.337), iron, 0.012
            )
            for k in range(3):
                box(
                    (a, y - 0.039, 0.416 + h * 0.375 * k),
                    (0.128, 0.208, 0.181),
                    gun,
                    0.008,
                )
        box((0, y + end, h + z + radius + 0.262), (w + 0.298, 0.177, 0.141), tin, 0.012)
        box((0, -0.129, h + 0.113), (w + 0.397, 0.21, 0.238), tin, 0.019)
        box((0, -0.196, h + 0.124), (w - 0.255, 0.086, 0.031), band, 0)
        with part(key, (0, y, z)):
            for j in range(n):
                point = (0, y, z + pitch * (j + 0.5))
                name = "Panel_%d_%02d" % (index, j)
                panels.append(name)
                with part(name, point), at(point):
                    l = w - 0.189
                    if j == round(n * 0.681):
                        for t in sides:
                            box(
                                (0, 0, t * pitch * 0.411),
                                (l, 0.061, pitch * 0.114),
                                tone(c, 0.908),
                                0.004,
                            )
                        for t in row(5, l / 5):
                            box(
                                (t, 0, 0),
                                (l / 5, 0.027, pitch * 0.731),
                                wallglass,
                                0.003,
                            )
                        for t in row(6, (l - 0.057) / 5):
                            box((t, 0, 0), (0.071, 0.069, pitch * 0.761), tin, 0.006)
                    else:
                        color = (
                            stain(c, 0.046)
                            if j not in (0, 1, 2, n - 2)
                            else (band if j else rubber)
                        )
                        tambour_slat(l, 0.084, pitch, radius, color, -1)
                        box(
                            (0, -0.043, 0.016),
                            (l - 0.045, 0.029, 0.032),
                            tone(color, 1.071),
                            0.003,
                        )
                        if j == 2:
                            tube(
                                [
                                    (-0.223, -0.035, 0),
                                    (-0.223, -0.135, 0),
                                    (0.223, -0.135, 0),
                                    (0.223, -0.035, 0),
                                ],
                                0.022,
                                iron,
                                n=8,
                            )
                    for t in sides:
                        cyl(
                            (t * (l * 0.5 + 0.026), 0, 0),
                            0.037,
                            0.074,
                            steel,
                            X,
                            b=0,
                            n=8,
                        )
        motion(key, "y", [0, stop], "slide")
        source.model.info.setdefault("shutters", []).append(
            dict(
                driver=key,
                turn=h,
                radius=radius,
                pitch=pitch,
                inward=-1.0,
                panels=panels,
            )
        )
        source.model.info.setdefault("linked_only", []).append(key)
        socket(port, (0, -0.236, 0))
        route_mark(
            port,
            w - 0.417,
            h - 0.188,
            "freight" if freight else "vehicle",
            (0, 0, 0.038),
            key,
            stop,
            length=2.61,
        )
        if not freight:
            drive_specs(port, depth)

    return opening(x, w, 0, h, draw)


def split_shop(x, d, h, c="e4ccab", door=None):
    with at((x, 0, 0), rot=(0, 0, P * 0.5)):
        bond(d - 0.084, h, [door] if door else [], c)
        box((0, 0, 0.174), (d, 0.194, 0.348), tin, 0.009)


def roof_air(p, sz=1, tint=steel):
    with at(p, scale=sz):
        box((0, 0, 0.161), (1.75, 1.189, 0.32), tin, 0.02)
        box((0, 0, 0.566), (1.878, 1.277, 0.629), tint, 0.041)
        for u in sides:
            box((0, u * 0.636, 0.56), (1.532, 0.079, 0.431), iron, 0.014)
            for z in row(5, 0.076):
                box(
                    (0, u * 0.686, z + 0.553),
                    (1.479, 0.087, 0.052),
                    tint,
                    0.005,
                    (u * 0.374, 0, 0),
                )
        tube(
            [
                (-0.49, 0.644, 0.39),
                (-0.49, 1.142, 0.39),
                (-0.551, 1.288, 0.254),
                (-0.551, 1.287, 0.016),
            ],
            0.089,
            gun,
            n=8,
        )
        for x in [-0.442, 0.442]:
            cyl((x, 0, 0.884), 0.362, 0.043, coal, n=14, b=0.005)
            ring((x, 0, 0.921), 0.367, 0.041, tin, n=15, k=6)
            for y in row(5, 0.109):
                box(
                    (x, y, 0.923),
                    (2 * sqrt(0.354**2 - y**2), 0.027, 0.041),
                    steel,
                    0.004,
                )


def services():
    edit(
        "Kept the fuel island clear of the repair bay by offsetting it down the road. Built three twin-hose dispensers, a glazed snack counter, an articulated shutter with paired overhead tracks and a louvred rooftop condenser."
    )
    fuel_island((-3.484, -4.078, 0), 12.442, 6.824, 4.578, signal, 3, "modern")
    with at((0, 5.556, 0)):
        w, d, h = 15.169, 7.798, 5.034
        z = 0.078
        plinth(w, d, z, "878481")
        front = [
            show_window(-4.942, 4.123, marina, 0.81, 2.338, 4),
            entry(-1.262, 1.39, c=jade, stepstone=False, key="Cashier"),
            show_window(1.036, 1.946, marina, 0.81, 2.336, 2),
            sectional(4.964, 4.037, 3.846, signal, depth=3.646),
        ]
        side = simple_row([-1.848, 1.848], w=2.051, b=1.491, h=1.718, cols=3, fg=marina)
        level(
            w,
            d,
            z,
            h,
            "e7dfc2",
            [
                front,
                side,
                [
                    hatch(-4.971, 3.101, 1.613, 1.813, fg=marina, cols=4),
                    entry(
                        -0.394,
                        1.393,
                        c=jade,
                        name="Kitchen",
                        key="Store",
                        stepstone=False,
                    ),
                ]
                + simple_row([2.686, 5.368], b=1.63, h=1.66, w=1.95, fg=marina),
                simple_row(
                    [-1.497, 1.731],
                    "plain",
                    w=2.119,
                    b=0.91,
                    h=2.263,
                    fg=marina,
                    cols=3,
                ),
            ],
            marina,
            "df9556",
        )
        with at((0, -d * 0.5, z)):
            with at((-2.486, 0, 0)):
                house_sign(9.684, marina, 3.811, "STOP", 0.594, white, length=3.364)
            box((4.911, -0.125, 4.431), (4.928, 0.34, 0.581), signal, 0.023)
            enamel(
                (4.904, -0.318, 4.431),
                "OIL",
                0.398,
                marina,
                0.066,
                name="GarageLetters",
            )
        split_shop(2.421, d, h + z)
        flat_coping(w, d, h + z, marina, 0.326)
        for j, l in four_sides(w, d):
            box((0, -0.151, h - 0.107), (l + 0.461, 0.227, 0.138), signal, 0.009)
        roof_air((-3.632, 0.718, h + z + 0.15), 1.113)
        roof_air((0.146, -1.414, h + z + 0.136), 0.824)
        with at((-4.724, -d * 0.5 + 0.968, z)):
            box((0, 0, 0.571), (4.366, 0.757, 1.146), signal, 0.024)
            box((0, 0, 1.142), (4.515, 0.836, 0.179), tin, 0.022)
            for x in row(6, 0.666):
                with at((x, 0.042, 0)):
                    flat_panel((0, -0.423, 0.741), 0.603, 0.537, 0.044, 0.044, marina)
                    box((0, -0.466, 0.939), (0.234, 0.041, 0.051), steel, 0.007)
            box((1.621, 0, 1.396), (0.645, 0.404, 0.371), gun, 0.044)
            socket("Counter", (-0.654, -0.403, 1.233))
        for s in sides:
            downspout(s * (w * 0.5 + 0.19), d * 0.5 - 0.359, h + 0.058, dx=0, dy=0.491)


def rest_point():
    edit(
        "Sized four pull-in electric stalls to the delivery pickup. Recessed paired leads, display glazing, impact guards and the signal band. A tilted array of eighteen framed solar panels supplies the whole bank."
    )
    fuel_island((0, 0, 0), 14.214, 6.267, 4.426, gloss("35a083"), 4, "solar")
    for j, x in enumerate(row(4, (14.214 - 1.13) / 4)):
        for t in sides:
            suffix = ("A" if t < 0 else "B") + str(j + 1)
            socket("Stall_" + suffix, (x, 3.852 * t, 0))
    for j in sides:
        with at((j * 6.993, 0, 4.483), rot=(0, 0, j * P * 0.5)):
            disk((0, -0.111, 0.019), 0.538, 0.134, marina, n=24)
            ring((0, -0.179, 0.019), 0.491, 0.031, chrome, Y, n=23, k=6)
            poly(
                [
                    (-0.219, -0.049),
                    (0.054, 0.364),
                    (0.183, 0.364),
                    (0.038, 0.094),
                    (0.246, 0.094),
                    (-0.113, -0.378),
                    (-0.061, -0.049),
                ],
                0.19,
                0.038,
                "A87ecc8",
                F,
            )


def shop_roof(w, d, z, c, roof, vents=0):
    flat_coping(w, d, z, c, 0.361, roof)
    if vents:
        for j, t in enumerate(row(vents, (w - 1.416) / vents)):
            with at((t, 0.186, z + 0.161)):
                a, b = 2.043, d * 0.529
                box((0, 0, 0.158), (a, b, 0.318), tin, 0.016)
                # An opaque back tilted into the north-facing glass.
                with at((0, 0, 0.313)):
                    for s in sides:
                        with at((0, s * (b * 0.5 - 0.051), 0)):
                            poly(
                                [(-a * 0.5, -0.036), (a * 0.5, -0.036), (-0.71, 0.841)],
                                0,
                                0.136,
                                c,
                                F,
                            )
                    box((0.152, 0, 0.386), (2.037, b, 0.159), c, 0.016, (0, 0.446, 0))
                    with at((-0.86, 0, 0.374), rot=(0, -1.206, 0)):
                        box(O, (1.019, b, 0.074), wallglass, b=0.003)
                        for p in row(6, b / 5):
                            box((0, p, 0.041), (1.174, 0.072, 0.124), steel, 0.008)
                        for x in sides:
                            box(
                                (x * 0.503, 0, 0.039),
                                (0.139, b + 0.074, 0.151),
                                steel,
                                0.013,
                            )
                    box((-0.707, 0, 0.824), (0.298, b + 0.171, 0.131), tin, 0.014)


def driveline_badge(p, r, c, teeth=11):
    with at(p, rot=axes(F), scale=r):
        outline = []
        for j in range(teeth):
            for a, d in [
                (0, 0.804),
                (0.233, 0.807),
                (0.326, 1),
                (0.686, 1),
                (0.816, 0.807),
            ]:
                t = T * (j + a) / teeth
                outline.append((d * cos(t), d * sin(t)))
        cutout(
            outline,
            [oval(0, 0, 0.301, n=18)]
            + [oval(0.549 * x, 0.549 * y, 0.122, n=9) for x, y in circle(5)],
            0.187,
            c,
        )
        ring((0, 0, 0.096), 0.328, 0.051, steel, n=15, k=6)


def bay_trim(x, d, z=0):
    for s in sides:
        box((x + 1.439 * s, -0.083, z + 0.008), (0.08, d - 0.672, 0.014), ivory, 0)
        for y in row(6, (d - 0.779) / 6):
            box(
                (x + s * 1.346, y, z + 0.006),
                (0.135, 0.372, 0.012),
                gold,
                0,
                (0, 0, 0.58 * s),
            )
        with at((x + s * 1.305, 0.284, z + 4.789)):
            box(O, (0.209, 3.279, 0.069), tin, 0.014)
            box((0, 0, -0.057), (0.172, 3.128, 0.069), lamp, 0.007)
    socket(
        "Hoist_"
        + str(1 + sum(key.startswith("Mount_Hoist_") for key in source.model.parts)),
        (x, 0, z + 0.002),
    )


def transmission():
    edit(
        "Set two independently retracting doors behind striped steel jambs and drilled the gear sign through to the wall. Each bay has a pair of slung fluorescent strips, an unobstructed pickup berth and its own fitting point."
    )
    w, d, h = 14.146, 8.632, 5.284
    c = gloss("317679")
    z = 0.063
    plinth(w, d, z)
    bays = []
    for i, x in enumerate((-4.689, -0.039)):
        bays.append(sectional(x, 3.992, 3.763, c, i, 3.866))
        bay_trim(x, d, z)
        box((x, -d * 0.5 - 0.142, 4.491), (0.682, 0.278, 0.663), signal, 0.042)
        digits((x, -d * 0.5 - 0.292, 4.49), str(i + 1), 0.417, cream)
        for s in sides:
            with at((x + s * 1.294, 0.304, z + 4.964)):
                for p in [-1.413, 1.413]:
                    stick((0, p, -0.219), (0, p, 0.231), 0.026, tin, n=7)
    bays.extend(
        [
            entry(3.382, 1.334, c=vermilion, stepstone=False),
            show_window(5.573, 1.862, marina, b=0.774, h=1.838, cols=2),
        ]
    )
    level(
        w,
        d,
        z,
        h,
        "efcd98",
        [
            bays,
            simple_row([-1.961, 1.961], w=2.589, h=1.781, b=1.328, fg=marina, cols=3),
            [entry(-4.839, 1.315, c=c, stepstone=False, name="Office", key="Yard")]
            + simple_row([0.041, 4.683], w=2.947, h=1.541, b=1.614, cols=4, fg=marina),
            simple_row(
                [-2.579, 0, 2.579], w=1.858, b=1.541, h=1.672, fg=marina, cols=3
            ),
        ],
        marina,
        "6e8281",
    )
    with at((4.681, -d * 0.5, z)):
        disk((0, -0.133, 3.811), 1.099, 0.18, signal, n=21, b=0.032)
        driveline_badge((0, -0.29, 3.811), 0.923, tin)
        for s in sides:
            lantern_bracket((1.449 * s, -0.104, 3.824), 0.984)
    split_shop(2.438, d, h + z)
    shop_roof(w, d, z + h, marina, "958881", 3)
    for j, l in four_sides(w, d):
        box((0, -0.115, h - 0.127), (l + 0.426, 0.209, 0.165), signal, 0.008)
    for x in sides:
        downspout(x * (w * 0.5 + 0.184), d * 0.5 - 0.343, h, dy=0.408)


def tire_service():
    from spares import casing
    from motors import wheel

    edit(
        "Set three real tire sizes into an external rack. Added an air line with chuck and pressure gauge. A whitewall rotates on the parapet above a fully stowable overhead door."
    )
    c = gloss("c74b2d")
    w, d, z, h = 9.681, 8.373, 0.071, 5.179
    plinth(w, d, z)
    front = [
        sectional(-2.346, 4.23, 3.983, c, depth=3.817, band=signal),
        entry(1.372, 1.286, c=marina, number="9", stepstone=False),
        show_window(3.388, 1.954, marina, 0.936, 1.647, 2),
    ]
    side = simple_row(
        [-1.972, 1.956], "plain", w=2.306, b=1.502, h=1.656, cols=3, fg=marina
    )
    level(
        w,
        d,
        z,
        h,
        "f6d599",
        [
            front,
            side,
            [
                hatch(2.045, 2.679, 1.318, 1.66, cols=3),
                entry(-2.375, c=juniper, name="Office", key="Yard", stepstone=False),
            ],
            side,
        ],
        marina,
        "57606c",
    )
    shop_roof(w, d, z + h, marina, "a48973")
    roof_air((2.195, 1.81, z + h + 0.142), 0.819)
    split_shop(0.118, d, z + h)
    with at((0, -d * 0.5, z)):
        with at((2.451, 0, 0)):
            house_sign(4.438, c, 3.782, "TYRES", 0.487, length=2.619)
        for s in sides:
            with at((3.388 + s * 0.847, -0.498, -z)):
                box((0, 0, 0.478), (0.096, 0.644, 0.957), tin, 0.012)
                box((0, 0, 0.103), (0.171, 0.738, 0.206), rubber, 0.017)
        for t in sides:
            box((3.388, -0.498 + t * 0.193, 0.165), (1.741, 0.114, 0.218), gun, 0.013)
        for j, x in enumerate([2.882, 3.323, 3.834]):
            with at((x, -0.511, 0.61), rot=SIDE, scale=[0.95, 1.075, 1.142][j]):
                casing(j)
        with at((0.161, -0.251, 1.276)):
            flat_panel(O, 0.534, 1.258, 0.292, 0.093, c)
            gauge((0, -0.161, 0.326), 0.218)
            tube(
                [
                    (0.031, -0.109, -0.46),
                    (0.167, -0.368, -0.518),
                    (0.196, -0.531, -0.107),
                    (0.072, -0.541, 0.117),
                ],
                0.036,
                rubber,
                n=7,
            )
            for i in range(3):
                ring((0, -0.267 - 0.089 * i, -0.19), 0.257, 0.041, rubber, Y, n=15, k=6)
            tube(
                [
                    (0.068, -0.533, 0.114),
                    (0.083, -0.527, 0.293),
                    (0.201, -0.338, 0.345),
                ],
                0.039,
                steel,
                n=8,
            )
            socket("AirChuck", (0.201, -0.351, 0.346))
    # A real axle just behind the lettering. Enough clearance for the entire
    # tyre to turn past the roof curb, with a stem passing through its centre.
    with at((-1.826, -2.722, z + h + 0.174)):
        for t in sides:
            box((0.593 * t, 0.694, 0.106), (0.303, 1.469, 0.261), tin, 0.017)
            beam((0.593 * t, 0.779, 0.119), (0, 0.791, 2.125), 0.187, iron, 0.021)
        disk((0, 0.716, 2.128), 0.218, 0.36, chrome, n=16, b=0.017)
        with part("Whitewall", (0, 0, 2.128)):
            with at((0, 0, 2.128), rot=(0, 0, -P * 0.5)):
                wheel(1.669, 1.032, creamery, "road", 5, brass)
                ring((0.493, 0, 0), 1.277, 0.084, ivory, X, n=26, k=6)
                disk((-0.462, 0, 0), 0.234, 0.133, iron, X, n=11)
        motion("Whitewall", "z")


def scrubber(height, r, count=10, c="4a91c0", alternate="96c4dc", n=13):
    cyl(O, 0.094, height + 0.348, steel, b=0.011, n=13)
    cyl(O, 0.301, height - 0.018, rubber, b=0.021, n=15)
    pitch = height / count
    for j, z in enumerate(row(count, pitch)):
        col = c if j % 3 else alternate
        with at((0, 0, z), rot=(0, 0, 0.183 * j)):
            cyl(O, 0.361, pitch - 0.008, "F" + col, n=14, b=0.008)
            for t in range(n):
                with at(rot=(0, 0, t * T / n)):
                    # Taper and twist on the free ends of the cloth blades.
                    a = stain("F" + col, 0.128)
                    u = r * rng().uniform(0.941, 1.012)
                    p = pitch * 0.472
                    pts = [
                        [
                            (0.313, -0.046, s * p * 0.811),
                            (0.444, 0.002, s * p),
                            (0.836 * u, 0.063, s * p + 0.012),
                            (u, 0.166, s * p * 0.862 + 0.036),
                        ]
                        for s in sides
                    ]
                    surface(pts, a, back=tone(a, 0.929), thickness=0.037)


def carwash():
    edit(
        "Opened the full wash lane through front and rear arches. Alternating cloth blades twist on two coupled scrubbers and an overhead roller. Fitted separate inlet and rinse manifolds, a vented dryer and three recessed drains."
    )
    w, d, z, h = 5.849, 12.284, 0.079, 5.064
    aqua_c = gloss("308bc4")
    wall = gloss("6bc9c1")
    # The lowered grille surface sits between the tyre runs.
    plinth(w, d, z, "3f4754")
    for s in sides:
        box((s * 1.782, 0, z + 0.12), (0.197, d, 0.24), signal, 0.017)
        for j in row(6, d / 6):
            box((s * 1.782, j, 0.201), (0.209, 0.358, 0.259), iron, 0.006)
        box((s * 1.571, 0, z + 0.003), (0.067, d - 0.416, 0.005), lemon, 0)
    for y in [-4.897, 0.487, 4.283]:
        box((0, y, z + 0.00031), (0.958, 0.48, 0.0005), ink, 0)
        for x in row(14, 0.064):
            box((x, y, z + 0.00067), (0.038, 0.49, 0.001), tin, 0.0002)
    side = simple_row(
        [-4.297, -1.429, 1.429, 4.297],
        w=2.491,
        b=0.721,
        h=3.472,
        fg=creamery,
        cols=2,
        rows=2,
    )
    level(
        w,
        d,
        z,
        h,
        wall,
        [[opening(0, 4.49, 0, 4.23)], side, [opening(0, 4.49, 0, 4.23)], side],
        aqua_c,
        "416577",
    )
    flat_coping(w, d, z + h, aqua_c, 0.257)
    roof_air((0, 4.318, z + h + 0.146), 1.046)
    for s in sides:
        with at((0, d * 0.5 * s, z), rot=(0, 0, P if s > 0 else 0)):
            name = "Entry" if s < 0 else "Exit"
            through_lane(name, (0, 0, 0), 2.472, 3.041, 2.311, inside=d + 0.521)
            for t in sides:
                box((t * 2.182, -0.066, 2.094), (0.23, 0.443, 4.187), aqua_c, 0.02)
                for j in range(3):
                    disk(
                        (t * 2.522, -0.121, 3.376 + 0.281 * j), 0.117, 0.129, iron, n=11
                    )
                    disk(
                        (t * 2.522, -0.19, 3.376 + 0.281 * j),
                        0.088,
                        0.045,
                        ["A6bff98", honey, red][j],
                        n=11,
                    )
            flat_panel((0, -0.201, 4.588), 4.882, 0.881, 0.304, 0.437, marina)
            enamel(
                (0, -0.388, 4.607),
                "WASH" if s < 0 else "EXIT",
                0.551,
                white,
                0.107,
                slant=0.154,
                width=2.581,
                name="Lettering" if s < 0 else "Reverse",
            )
            for j, q in enumerate([-0.261, 0.011, 0.286]):
                disk(
                    (-1.842 + q, -0.387, 4.646 - 0.296 * (j % 2)),
                    0.121 + 0.033 * j,
                    0.081,
                    "85dceb",
                    n=13,
                )
                disk(
                    (-1.868 + q, -0.432, 4.692 - 0.296 * (j % 2)),
                    0.056,
                    0.019,
                    white,
                    n=8,
                )
            for i in [-0.194, 0.194]:
                with at((1.819 + i, -0.382, 4.584)):
                    poly(
                        [
                            (-0.141, -0.224),
                            (0.089, 0),
                            (-0.141, 0.224),
                            (0.004, 0.224),
                            (0.233, 0),
                            (0.004, -0.224),
                        ],
                        0,
                        0.073,
                        lemon,
                        F,
                    )
    for j, s in enumerate(sides):
        x = s * 1.956
        with at((x, -2.896, z + 2.253)):
            name = "Brush_" + str(j)
            with part(name):
                scrubber(3.608, 0.638, 12, "168cc5", "74dada")
            motion(name, "y")
            for t in sides:
                cyl((0, 0, 2.064 * t), 0.296, 0.166, tin, n=13, b=0.009)
                if t < 0:
                    cyl((0, 0, -2.182), 0.237, 0.172, gun, n=11, b=0.023)
                if t > 0:
                    cyl((0, 0, 2.461), 0.201, 0.762, gun, n=12)
                    box((s * 0.321, 0, 2.309), (1.216, 0.311, 0.211), steel, 0.019)
    with at((0, -0.218, z + 3.867)):
        with part("Roller"), at(rot=SIDE):
            scrubber(4.116, 0.672, 13, "27649c", "cce1f3")
        motion("Roller", "x")
        for t in sides:
            cyl((2.503 * t, 0, 0), 0.226, 0.535, tin, X, b=0.02, n=12)
            box((t * 2.637, 0, 0.464), (0.354, 0.369, 1.29), iron, 0.023)
    for y in (-4.723, -1.431, 2.09):
        for s in sides:
            with at((s * 2.041, y, z)):
                cyl((0, 0, 2.222), 0.084, 4.442, chrome, b=0, n=9)
                for k in range(5):
                    cyl(
                        (-0.088 * s, 0, 0.706 + k * 0.682),
                        0.092,
                        0.167,
                        marina,
                        X,
                        b=0.008,
                        n=9,
                    )
        cyl((0, y, z + 4.368), 0.109, 4.189, chrome, X, b=0.009, n=11)
        for x in row(6, 0.611):
            cyl((x, y, z + 4.256), 0.083, 0.177, marina, n=9, b=0.011)
    with at((0, 4.381, z + 4.324)):
        box(O, (4.179, 1.026, 1.288), aqua_c, 0.087)
        for j in range(3):
            box(
                (0, -0.31 + j * 0.298, -0.62),
                (3.862, 0.163, 0.222),
                gun,
                0.027,
                (0.218 * j - 0.154, 0, 0),
            )
    note(drive_ratios={"Brush_0": {"Brush_1": -1, "Roller": 1.163}})


def ranger_badge(p, r):
    with at(p, scale=r):
        boundary = [
            (0, -1.176),
            (-0.74, -0.592),
            (-1, 0.216),
            (-0.823, 0.976),
            (0.824, 0.976),
            (1, 0.216),
            (0.74, -0.592),
        ]
        poly(boundary, 0, 0.154, larch, F)
        poly(
            [(0.89 * x, 0.899 * y) for x, y in boundary],
            0.107,
            0.115,
            gloss("225644"),
            F,
        )
        box((0, -0.181, -0.521), (0.103, 0.086, 0.482), cream, 0.017)
        for j in range(3):
            radius = 0.581 - 0.137 * j
            z = -0.421 + 0.317 * j
            poly(
                [(-radius, z), (0, z + 0.517), (radius, z)],
                0.19 + 0.024 * j,
                0.054,
                cream,
                F,
            )


def ranger_depot():
    from farmsteads import cupola

    edit(
        "Reframed the long ranger station in fir. Opened three tall two-leaf gates with glass lights. Cut the ranger shield in relief over the office, continued the glazing around to the yard and vented the ridge with paired cupolas."
    )
    w, d, h = 18.477, 8.713, 5.209
    z = 0.076
    green_c = board("265a46")
    plinth(w, d, z)
    front = [
        entry(5.611, 1.368, c=green_c, number="15", stepstone=False),
        hatch(7.683, 1.643, 0.812, 1.769, fg=oldwhite),
    ]
    for j, x in enumerate([-6.751, -2.157, 2.425]):
        key = "Service_" + str(j)
        front.append(
            swing_pair(
                x, 3.939, 0, 3.98, green_c, creamery, "Gate" + str(j + 1), key, True, 3
            )
        )
        with at((x, -d * 0.5 - 0.224, 4.673)):
            flat_panel(O, 0.944, 0.672, 0.299, 0.219, larch)
            digits((0, -0.161, 0), str(j + 1), 0.41, ivory)
            for t in sides:
                disk((t * 0.35, -0.144, 0), 0.049, 0.044, brass, n=9)
        socket("Parking_" + str(j), (x, 0, z))
    side = simple_row([-2.165, 2.165], "stone", green_c, 2.482, 1.398, 2.281, cols=3)
    level(
        w,
        d,
        z,
        h,
        board("bf7746"),
        [
            front,
            side,
            [entry(-6.158, 1.392, c=green_c, name="Yard", key="Store", stepstone=False)]
            + simple_row([-2.4, 2.156, 6.751], w=2.782, b=1.984, h=1.846, cols=4),
            side,
        ],
        firbeam,
        "827363",
    )
    for j in range(3):
        drive_specs("Service_" + str(j), 4.079)
    split_shop(4.679, d, z + h)
    ranger_badge((6.681, -d * 0.5 - 0.194, 3.847), 0.857)
    for j, l in four_sides(w, d):
        if j in (1, 3):
            box((0, -0.158, h * 0.519), (0.178, 0.188, h), firbeam, 0.015)
            for t in sides:
                beam(
                    (0, -0.154, 3.239),
                    (t * 2.097, -0.154, h - 0.161),
                    0.166,
                    firbeam,
                    0.009,
                )
        elif j == 2:
            for x in (-4.737, -0.163, 4.667):
                box((x, -0.119, h * 0.5), (0.177, 0.177, h), firbeam, 0.016)
        else:
            for x in [-4.454, 0.142, 4.722]:
                box((x, -0.123, h * 0.5), (0.181, 0.177, h), firbeam, 0.009)
    gable(
        w,
        d,
        h + z,
        2.471,
        "b26740",
        "377c59",
        False,
        green_c,
        ends="struts",
        profile="seam",
        over=0.536,
    )
    for t in sides:
        cupola((t * 4.12, 0, h + 2.476), 1.586, 1.623, oldwhite, "b95634")
        downspout(t * (w * 0.5 + 0.261), d * 0.5 - 0.359, h - 0.295, dy=1.011)
        lantern_bracket((t * 0.865 + 5.58, -d * 0.5 - 0.158, 2.596), 0.878)


def roof_radio(p, h=2.881):
    with at(p):
        cyl((0, 0, h * 0.5), 0.073, h, tin, n=10, r2=0.043)
        for t, u in circle(3):
            beam((0, 0, h * 0.622), (0.632 * t, 0.632 * u, 0.053), 0.071, tin, 0.009)
            box((0.632 * t, 0.632 * u, 0.102), (0.321, 0.234, 0.246), gun, 0.021)
        for t in range(5):
            cyl(
                (0, 0, h * 0.663 + t * 0.216),
                0.031,
                2.231 - 0.266 * t,
                steel,
                X,
                b=0,
                n=9,
            )
        ell((0, 0, h), 0.068, "Eff4c39", n=8)


def impound_office():
    from lifting import forged_hook

    edit(
        "Put the tow dispatcher in a three-sided glass booth beneath a radio aerial. Rounded the exposed hook, hung the sectional door on a return track and added glazed rear access to the service yard."
    )
    w, d, h, z = 9.633, 8.007, 5.163, 0.07
    plinth(w, d, z)
    side = simple_row(
        [-1.846, 1.846], "plain", w=2.256, b=1.107, h=2.071, cols=3, fg=marina
    )
    level(
        w,
        d,
        z,
        h,
        "d8c3a1",
        [
            [
                sectional(-2.34, 3.959, 3.864, petrol, depth=3.866),
                entry(1.292, 1.38, c=marina, number="8", stepstone=False),
                show_window(3.297, 1.796, marina, b=0.963, h=1.597, cols=2),
            ],
            side,
            [
                show_window(-2.316, 2.661, marina, b=0.822, h=1.753),
                entry(
                    2.687,
                    1.406,
                    c=vermilion,
                    number="8",
                    name="Back",
                    key="Yard",
                    stepstone=False,
                ),
            ],
            side,
        ],
        marina,
        "855343",
    )
    split_shop(0.063, d, h + z)
    with at((2.286, -d * 0.5, z)):
        house_sign(4.648, petrol, 3.591, "TOW", 0.543, length=2.148)
        for s in sides:
            box((s * 1.759, -0.169, 3.89), (0.129, 0.242, 0.728), tin, 0.017)
            with at((s * 1.759, -0.33, 3.601)):
                forged_hook(O, 1.86, signal)
                box((0, 0.085, 0), (0.124, 0.169, 0.152), tin, 0.013)
    flat_coping(w, d, h + z, marina, 0.244)
    roof_air((3.169, -1.881, h + z + 0.147), 1.046)
    with at((-1.798, -0.499, z + h + 0.174)):
        a, b, q = 5.27, 6.041, 3.173
        windows = [hatch(0, 4.667, 0.691, 1.906, fg=creamery, cols=5)]
        level(
            a,
            b,
            0,
            q,
            "a05037",
            [
                windows,
                [
                    hatch(-0.981, 3.351, 0.684, 1.903, fg=creamery, cols=4),
                    entry(
                        1.761,
                        1.353,
                        c=juniper,
                        name="Upper",
                        key="Dispatch",
                        stepstone=False,
                    ),
                ],
                simple_row([-1.41, 1.41], "drape", w=1.469, b=0.783, h=1.762),
                [hatch(0, 5.162, 0.691, 1.906, fg=creamery, cols=6)],
            ],
            marina,
        )
        flat_coping(a, b, q, oldwhite, 0.284, name="UpperRoof")
        roof_radio((-0.618, 0.701, q + 0.164))
        with at((0, -b * 0.5 - 0.189, 1.066)):
            for s in sides:
                beam(
                    (1.743 * s, 0.073, -0.112),
                    (1.743 * s, 0.416, -0.181),
                    0.096,
                    copper,
                    0.011,
                )
            box((0, 0.527, -0.141), (4.413, 0.75, 0.164), firbeam, 0.013)
            box((0.697, 0.472, 0.076), (0.482, 0.288, 0.31), gun, 0.029)
        with at((a * 0.5, 1.823, 0), rot=(0, 0, P * 0.5)):
            for s in sides:
                with at((s * 1.121, -1.427, 0), rot=(0, 0, P * 0.5)):
                    garden_rail(2.716, c=iron)
            with at((0, -2.723, 0)):
                garden_rail(2.256, c=iron)
