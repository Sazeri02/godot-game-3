"""Riverton market square. Make stock specific to the vendor, keep a clear
approach to the counter and give the shopkeeper space at the rear."""

from commons import *
from orchard import pome
from blooms import trumpet
from postoffice import carmine

chalk = "233e3e"
deli = "M2b7474"
plank = "Bbb6d38"
canvas = "Ffff0ca"


def stand(w, d, h, c):
    for s in sides:
        for t in sides:
            x = s * (w / 2 - 0.091)
            box((x, t * (d / 2 - 0.091), h / 2), (0.129, 0.129, h), c, 0.017)
            box((x, t * (d / 2 - 0.091), 0.073), (0.162, 0.162, 0.146), iron, 0.009)
            blocker((x, t * (d / 2 - 0.091), h / 2), (0.13, 0.13, h))
        box((0, s * (d / 2 - 0.09), h - 0.116), (w - 0.149, 0.071, 0.165), c, 0.013)
        box((s * (w / 2 - 0.105), 0, h - 0.132), (0.087, d - 0.164, 0.144), c, 0.012)
    for z in [0.243, h - 0.079]:
        box((0, 0, z), (w - 0.226, d - 0.227, 0.058), plank, 0.008)
    box((0, 0, h - 0.022), (w, d, 0.082), board("de9b5a"), 0.012)
    blocker((0, 0, h - 0.09), (w, d, 0.196))
    blocker((0, 0, 0.246), (w - 0.214, d - 0.221, 0.054))
    socket("Counter", (0, 0, h + 0.019))
    socket("Vendor", (0, d / 2 + 0.431, 0))


def price(a, x, y, w, h, label):
    a.rect(chalk, x, y, w, h, 1.466)
    a.text(bone, label, x, y, w * 0.881, h * 0.616, 1.787, 0.058)


def greengrocer():
    edit(
        "Pitched a timber canopy over a tilted fruit and vegetable display. Set stem tomatoes, bunched carrots and leaf cabbages in individual crates with matching price slates. The back shelf and staff side stay accessible."
    )
    stand(3.586, 1.156, 0.819, board("82442d"))
    a = Print(bone, 512, 256)
    a.rect(bottle, 50, 80, 100, 40)
    a.text(bone, "VALLEY GARDENS", 50, 80, 91.2, 23, 1.842)
    for j, name in enumerate(["TOMATO 2", "CARROT 1", "GREENS 3"]):
        price(a, 100 * (j + 0.5) / 3, 29, 32, 47, name)
    for s in sides:
        x = s * 1.699
        box((x, 0.416, 1.8), (0.102, 0.117, 2.087), plank, 0.012)
        beam((x, 0.431, 1.815), (x, -0.651, 2.499), 0.086, plank, 0.012)
        beam((x, -0.978, 2.422), (x, 0.632, 2.751), 0.121, caramel, 0.012)
        blocker((x, 0.416, 1.782), (0.101, 0.116, 2.074))
    for y, z in [(-0.932, 2.496), (0.561, 2.779)]:
        box((0, y, z), (3.889, 0.109, 0.112), plank, 0.011)
    for i, x in enumerate(row(11, 0.36)):
        tint = "F287552" if not i % 2 else canvas
        strip(
            [
                (x, 0.689, 2.91),
                (x, 0.309, 2.796),
                (x, -0.4, 2.635),
                (x, -0.953, 2.559),
                (x, -1.109, 2.464),
                (x, -1.13, 2.384),
            ],
            0.359,
            0.036,
            tint,
        )
        poly(
            [
                (x - 0.179, 2.399),
                (x - 0.149, 2.297),
                (x, 2.253),
                (x + 0.149, 2.297),
                (x + 0.179, 2.399),
            ],
            1.129,
            0.031,
            tint,
            F,
        )
    plate(
        (0, -0.97, 2.686),
        2.424,
        0.336,
        0.123,
        0.039,
        plank,
        region=(0, 60, 100, 40),
        back=(0, 60, 100, 40),
    )
    blocker((0, -0.279, 2.733), (3.849, 1.779, 0.116), (0.199, 0, 0))
    for index, x in enumerate(row(3, 1.029)):
        for s in sides:
            beam(
                (x + 0.413 * s, -0.389, 0.806),
                (x + 0.413 * s, 0.392, 1.136),
                0.08,
                plank,
                0.01,
            )
        with at((x, -0.059, 0.997), (0.327, 0, 0)):
            box(O, (0.977, 0.85, 0.065), caramel, 0.008)
            for s in sides:
                for t in sides:
                    box(
                        (s * 0.446, t * 0.379, 0.071),
                        (0.057, 0.055, 0.195),
                        board("91422a"),
                        0.006,
                    )
                for j in range(2):
                    box(
                        (0, s * 0.419, 0.055 + 0.095 * j),
                        (0.984, 0.033, 0.081),
                        board("eaa459"),
                        0.003,
                    )
                    box(
                        (s * 0.468, 0, 0.057 + 0.095 * j),
                        (0.039, 0.819, 0.084),
                        board("cc8249"),
                        0.003,
                    )
            blocker((0, 0, 0.131), (0.969, 0.862, 0.275))
            plate(
                (0, -0.454, 0.097),
                0.559,
                0.148,
                0.044,
                0.015,
                chalk,
                region=(index * 100 / 3 + 1.1, 7, 31, 44),
            )
            if index == 0:
                for x in row(4, 0.212):
                    for y in row(4, 0.182):
                        with at(
                            (x, y, 0.129 + spread(-0.003, 0.005)),
                            (0, spread(-0.222, 0.222), spread(-P, P)),
                        ):
                            ell(
                                O,
                                (0.111, 0.102, 0.105),
                                vary("e23b26", 0.175),
                                n=9,
                                m=5,
                            )
                            stick(
                                (0, 0, 0.091), (0.03, 0.02, 0.143), 0.012, "45702c", n=5
                            )
                            for j in range(5):
                                petal(
                                    (0, 0, 0.107),
                                    rad(T * j / 5, 0.082, 0.079),
                                    0.021,
                                    "508338",
                                )
            elif index == 1:
                for j, x in enumerate(row(7, 0.128)):
                    with at(
                        (x, 0, 0.083 + 0.012 * (j % 2)),
                        (-P / 2, 0.127 * cos(5 * j), 0.062 * cos(j)),
                    ):
                        turned(
                            O,
                            [
                                (0.009, -0.369),
                                (0.047, -0.076),
                                (0.072, 0.154),
                                (0.062, 0.184),
                                (0.026, 0.223),
                            ],
                            vary("f5771f"),
                            n=8,
                        )
                        leaves(
                            (0, 0, 0.184), Z, 0.263, 0.059, "5d9833", 7, 2.731, 0.214
                        )
            else:
                for j, x in enumerate(row(3, 0.292)):
                    for k, y in enumerate(row(2, 0.389)):
                        with at((x, y, 0.151), rot=(0, 0.273 * cos(k + j), j + k * 2)):
                            cloud(O, (0.172, 0.173, 0.168), "90b43c", order=8, facets=4)
                            for i in range(7):
                                t = T * i / 7
                                leaf_blade(
                                    (0, 0, -0.113),
                                    rad(t, 0.183, 0.141),
                                    0.115,
                                    vary("46853d", 0.158),
                                    rad(t, -1, 0.344),
                                    0.241,
                                    0.072,
                                    n=3,
                                )
    for i in [-1, 1]:
        box((0.91 * i, 0, 0.419), (1.329, 0.635, 0.307), board("b96b40"), 0.021)
        for z in [0.331, 0.477]:
            box((0.91 * i, -0.319, z), (1.35, 0.038, 0.109), caramel, 0.005)
        flat_panel((0.91 * i, -0.339, 0.509), 0.27, 0.054, 0.012, 0.022, bark)


def pastry(r, lattice, filling):
    with at(scale=r):
        turned(
            O, [(0.683, 0), (0.903, 0.218), (0.987, 0.261), (0.889, 0.293)], gun, n=18
        )
        turned(
            O,
            [(0.817, 0.23), (0.919, 0.304), (0.748, 0.397), (0.293, 0.451)],
            gloss(filling if lattice else "eca044"),
            n=17,
        )
        if lattice:
            for j in [-1, 1]:
                for i, x in enumerate(row(4, 0.383)):
                    end = sqrt(0.867**2 - x * x)
                    path = []
                    for k in range(11):
                        y = (k * 0.2 - 1) * end
                        z = (
                            0.493
                            - 0.195 * (x * x + y * y)
                            + 0.033 * sin(P * y / 0.389) * j * (-1) ** i
                        )
                        path.append((x, y, z) if j > 0 else (y, x, z))
                    strip(
                        path,
                        0.161,
                        0.068,
                        ["f1b455", "d8923c"][int(j > 0)],
                        X if j > 0 else Y,
                    )
        else:
            for i in range(5):
                ell(
                    rad(T * i / 5, 0.461, 0.432),
                    (0.181, 0.044, 0.043),
                    choc,
                    (0, 0.212, T * i / 5),
                    n=7,
                    m=3,
                )
        tube(
            [
                rad(
                    T * i / 50,
                    0.884 + 0.02 * sin(T * i / 5),
                    0.323 + 0.043 * cos(T * i / 5),
                )
                for i in range(50)
            ],
            0.086,
            "e99938",
            n=5,
            loop=True,
        )


def pudding_counter():
    edit(
        "Replaced the open trestle with a glazed patisserie case, curved glass brow and open service back. Cherry lattice and apple crusts sit in fluted tins. The two pie trays slide out independently toward the baker."
    )
    a = Print(bone, 512, 256)
    a.rect(line_red, 50, 78, 100, 44)
    a.text(bone, "MIETTE", 50, 78, 86, 29, 2.821, 0.051, 3.81)
    price(a, 25, 27, 48, 43, "CHERRY")
    price(a, 75, 27, 48, 43, "APPLE")
    c = "M99393a"
    stand(3.016, 1.244, 0.943, c)
    for i, x in enumerate(row(11, 0.238)):
        box(
            (x, -0.535, 0.525),
            (0.233, 0.061, 0.742),
            tone(board("a64030"), 0.91 + 0.053 * (i % 3)),
            0.01,
        )
    # A cherry pair on the skirt echoes the bakery's red awning.
    flat_panel((0, -0.596, 0.52), 0.791, 0.672, 0.078, 0.231, brass)
    flat_panel((0, -0.639, 0.52), 0.755, 0.636, 0.034, 0.224, bone)
    for s in sides:
        disk((s * 0.131, -0.669, 0.426), 0.122, 0.033, carmine, n=16)
        disk((s * 0.131 - 0.035, -0.688, 0.461), 0.024, 0.009, "ffae77", n=8)
        curl(
            [
                (s * 0.133, -0.683, 0.538),
                (s * 0.109, -0.681, 0.651),
                (0.057, -0.681, 0.694),
            ],
            0.013,
            bark,
            k=8,
            n=6,
        )
        ell(
            (0.131 * s, -0.672, 0.686),
            (0.114, 0.014, 0.048),
            bottle,
            (0, -0.187 * s, 0),
            n=11,
            m=5,
        )
    for s in sides:
        for y in [-0.557, 0.432]:
            box((s * 1.412, y, 1.399), (0.067, 0.097, 0.923), brass, 0.013)
        box((s * 1.423, -0.059, 1.387), (0.024, 0.978, 0.842), "Tbbe0e4", 0.007)
        blocker((s * 1.418, -0.049, 1.389), (0.069, 0.984, 0.851))
        tube(
            [
                (s * 1.422, -0.561, 1.396),
                (s * 1.422, -0.553, 1.654),
                (s * 1.422, -0.476, 1.766),
                (s * 1.422, -0.326, 1.818),
                (s * 1.422, 0.429, 1.818),
            ],
            0.041,
            brass,
            n=7,
        )
    strip(
        [
            (0, -0.561, 0.937),
            (0, -0.561, 1.632),
            (0, -0.531, 1.703),
            (0, -0.462, 1.759),
            (0, -0.359, 1.808),
            (0, 0.443, 1.808),
        ],
        2.819,
        0.019,
        "Tcae4ee",
    )
    blocker((0, -0.55, 1.389), (2.833, 0.038, 0.867))
    box((0, 0.442, 1.824), (2.942, 0.151, 0.094), c, 0.017)
    box((0, -0.56, 1.361), (2.861, 0.063, 0.035), brass, 0.008)
    for i, z in enumerate([1.026, 1.431]):
        label = "Tray%d" % (i + 1)
        for s in sides:
            box((s * 1.346, -0.019, z - 0.052), (0.088, 1.112, 0.069), gun, 0.012)
        with part(label, (0, 0, z)):
            box((0, 0.004, z), (2.698, 0.969, 0.033), steel, 0.008)
            tube(
                [
                    (-0.251, 0.483, z),
                    (-0.206, 0.564, z),
                    (0.206, 0.564, z),
                    (0.246, 0.483, z),
                ],
                0.016,
                brass,
                n=7,
            )
            for j, x in enumerate(row(3, 0.854)):
                with at((x, 0.019, z + 0.016), rot=(0, 0, 0.281 * j)):
                    pastry(0.381, i == 1, "bd2c34")
            socket("Tray%d" % (i + 1), (0, 0.571, z))
        motion(label, "z", [-0.591, 0], "slide")
        plate(
            (-0.88, -0.614, z + 0.036),
            0.571,
            0.159,
            0.048,
            0.026,
            brass,
            region=(1 + 50 * (1 - i), 7, 48, 40),
        )
        stick((-0.88, -0.615, z - 0.031), (-0.88, -0.561, z - 0.043), 0.015, iron)
    for s in sides:
        box((s * 1.427, 0.452, 2.146), (0.099, 0.096, 0.744), c, 0.014)
    plate(
        (0, 0.425, 2.421),
        2.907,
        0.508,
        0.121,
        0.145,
        c,
        region=(0, 56, 100, 44),
        back=(0, 56, 100, 44),
    )
    note(clearance=["Tray1", "Tray2"], display_pose={"Tray2": -0.439})


def canopy(p, r, c, panels=12):
    # Scalloped canvas is a little tauter by each rib. The metal ribs are
    # visible from underneath the parasol and terminate in ferrules.
    with at(p, scale=r):
        turned(
            O,
            [(0.06, -0.063), (0.074, 0.063), (0.048, 0.102), (0.013, 0.121)],
            brass,
            n=12,
        )
        for j in range(panels):
            with at(rot=(0, 0, T * j / panels)):
                col = c if j % 2 == 0 else canvas

                def point(i, w, z, roll=0):
                    a = T * i / panels
                    d = sin(P * i)
                    return rad(a, w * (1 - 0.034 * d), z - d * roll)

                curve = [(0.026, 0.051), (0.297, 0.009), (0.741, -0.144), (1, -0.287)]
                ribs = [point(0, w, z - 0.018) for w, z in curve]
                tube(ribs, 0.012, gun, n=5)
                stick((0, 0, -0.403), ribs[2], 0.011, steel, n=5)
                top = [
                    [point(i / 6, w, z, 0.013 * w) for i in range(7)] for w, z in curve
                ]
                surface(top, col, reverse=True, back=tone(col, 0.889), thickness=0.009)
                surface(
                    [top[-1], [point(i / 6, 1, -0.309, 0.083) for i in range(7)]],
                    col,
                    reverse=True,
                    back=tone(col, 0.94),
                    thickness=0.009,
                )
                ell(ribs[-1], 0.018, brass, n=6, m=3)
        cyl((0, 0, -0.422), 0.057, 0.074, brass, n=10)
    round_post((p[0], p[1], p[2] - 0.21 * r), r * 0.964, r * 0.22)


def barrow(food):
    c = carmine if food else deli
    # Axle, parking leg and drawable handles.
    y = 0.014
    box((0, 0, 0.699), (1.756, 1.137, 0.467), c, 0.037)
    blocker((0, 0, 0.7), (1.752, 1.133, 0.461))
    for j in range(6):
        box(
            (0, -0.483 + 0.19 * j, 0.942),
            (1.852, 0.187, 0.066),
            steel if food else tone(caramel, 0.957 + 0.054 * (j % 2)),
            0.008,
        )
    cyl((0, y, 0.424), 0.046, 1.94, gun, X, n=12)
    for k, s in enumerate(sides):
        tube(
            [
                (s * 0.699, 0.251, 0.587),
                (s * 0.698, 0.947, 0.912),
                (s * 0.701, 1.114, 1.138),
                (s * 0.702, 1.39, 1.152),
            ],
            0.034,
            iron if food else plank,
            n=8,
        )
        cyl((s * 0.701, 1.294, 1.15), 0.045, 0.267, bark, Y, n=10)
        box((s * 0.741, y, 0.476), (0.194, 0.206, 0.191), gun, 0.019)
        cyl((s * 0.961, y, 0.424), 0.089, 0.032, gun, X, n=10, b=0.005)
        tube(
            [
                (s * 0.682, 0.398, 0.51),
                (s * 0.669, 0.57, 0.042),
                (s * 0.412, 0.57, 0.044),
            ],
            0.042,
            iron,
            n=7,
        )
        box((s * 0.556, 0.572, 0.022), (0.319, 0.121, 0.044), iron, 0.007)
        pivot = (s * 1.032, y, 0.424)
        name = "WheelL" if k == 0 else "WheelR"
        with part(name, pivot), at(pivot):
            ring(O, 0.388, 0.036, tire, X, n=28, k=8)
            ring(O, 0.349, 0.032, c if food else caramel, X, n=28, k=7)
            cyl(O, 0.092, 0.102, steel if food else plank, X, n=14)
            cyl((0.071 * s, 0, 0), 0.067, 0.059, brass, X, n=7)
            for m in range(10):
                a = T * m / 10
                stick(
                    O,
                    (0, 0.34 * cos(a), 0.34 * sin(a)),
                    0.024,
                    steel if food else caramel,
                    0.016,
                    n=7,
                )
            round_post(O, 0.421, 0.07, X)
        motion(name, "x")
        box_span((s * 0.695, 0.341, 0.621), (s * 0.695, 1.283, 1.152), 0.076)
        blocker((s * 0.572, 0.532, 0.237), (0.222, 0.121, 0.469))
    note(clearance=["WheelL", "WheelR"])
    socket("Push", (0, 1.549, 0))
    socket("Counter", (0, 0, 0.975))


def flower_barrow():
    edit(
        "Made a flower seller’s pushcart with a prop stand and two running wheels. A pocket of cut roses, paper-wrapped lilies and a spray of butter-yellow daisies rise to different heights above galvanized pails."
    )
    barrow(False)
    for x in [-0.682, 0.682]:
        box((x, -0.586, 0.71), (0.078, 0.032, 0.397), caramel, 0.008)
        for z in [0.593, 0.825]:
            disk((x, -0.613, z), 0.017, 0.019, brass, n=7)
    a = Print(bone, 256, 128)
    a.text(bottle, "FLOWERS", 50, 52, 88, 44, 2.45, 0.163, 6.05)
    plate((0, -0.584, 0.735), 1.212, 0.313, 0.051, 0.076, plank)
    for j, (x, y, i) in enumerate(
        [
            (-0.596, 0.221, 1),
            (0.067, 0.213, 0),
            (0.644, 0.216, 2),
            (-0.441, -0.314, 2),
            (0.351, -0.298, 0),
        ]
    ):
        height = 0.453 if y > 0 else 0.359
        with at((x, y, 0.973)):
            turned(
                O,
                [
                    (0.157, 0),
                    (0.171, 0.031),
                    (0.225, height - 0.029),
                    (0.228, height),
                    (0.207, height + 0.003),
                    (0.189, height - 0.069),
                ],
                steel if j < 3 else gloss("ce6549"),
                n=14,
            )
            ring((0, 0, height - 0.027), 0.219, 0.016, bone, n=14, k=6)
            if j == 1:
                turned(
                    (0, 0, 0.208),
                    [
                        (0.109, 0),
                        (0.212, 0.277),
                        (0.299, 0.493),
                        (0.276, 0.477),
                        (0.142, 0.189),
                    ],
                    "Ff7c88c",
                    n=9,
                    warp=lambda a, r, z, k: rad(
                        a, r, z + 0.077 * (k > 1 and k < 4) * cos(3 * a)
                    ),
                )
            for m in range(5):
                yaw = m * 2.398 + j
                center = V((0, 0, height - 0.157))
                d = rad(
                    yaw,
                    0.158 + 0.033 * (m % 2),
                    (0.343 if j > 2 else 0.491) + 0.136 * cos(m * 0.94),
                )
                end = center + d
                tube([center, center.lerp(end, 0.737), end], 0.012, "5a863d", n=5)
                leaves(center.lerp(end, 0.463), d, 0.226, 0.079, "618f3b", 3, 0.914)
                normal = rad(yaw, 0.649, 0.673)
                if i == 1:
                    shrub_rose(end, normal, 0.119, vary("c92f52", 0.147), levels=2)
                elif i == 2:
                    with at(end, axes(normal)):
                        for q in range(8):
                            petal(
                                O,
                                rad(T * q / 8, 0.139, 0.042),
                                0.049,
                                "ffca38",
                                camber=0.231,
                            )
                        ell((0, 0, 0.026), (0.047, 0.047, 0.031), "af5418", n=7, m=4)
                else:
                    trumpet(
                        end,
                        normal,
                        0.113,
                        0.146,
                        vary("fff1d4"),
                        "eb9922",
                        0.319,
                        6,
                        0.389,
                        0.077,
                    )


def pottery():
    edit(
        "Split the parasol into tensioned gores with brass tip caps and scalloped skirts. Replaced empty boxes with two slatted display risers and a collection of nested shallow bowls, handled jugs and striped storage jars."
    )
    stand(2.999, 1.368, 0.933, "Baa673b")
    cyl((0, 0, 0.126), 0.451, 0.252, gun, n=16)
    cyl((0, 0, 1.734), 0.054, 3.468, plank, n=12)
    canopy((0, 0, 3.479), 2.034, "F277999")
    round_post((0, 0, 1.639), 0.063, 3.254)
    for s in sides:
        with at((s * 0.794, 0.328, 0.943)):
            box((0, 0, 0.157), (1.188, 0.478, 0.298), board("914824"), 0.016)
            for k in range(3):
                box(
                    (0, -0.236, 0.046 + 0.104 * k),
                    (1.218, 0.034, 0.089),
                    caramel,
                    0.005,
                )
            for i, x in enumerate(row(3, 0.391)):
                with at((x, 0, 0.302), scale=[1, 0.73, 0.91][i]):
                    c = gloss(["1a8583", "de622e", "4a6a94"][i])
                    turned(
                        O,
                        [
                            (0.136, 0),
                            (0.181, 0.137),
                            (0.19, 0.244),
                            (0.146, 0.373),
                            (0.082, 0.413),
                            (0.089, 0.55),
                            (0.113, 0.563),
                            (0.114, 0.597),
                            (0.089, 0.599),
                            (0.071, 0.423),
                            (0.116, 0.371),
                            (0.136, 0.294),
                        ],
                        c,
                        n=16,
                    )
                    for z, r in [(0.237, 0.19), (0.259, 0.186), (0.281, 0.181)]:
                        ring((0, 0, z), r, 0.009, bone, n=16, k=5)
                    if i != 1:
                        curl(
                            [
                                (0.084, 0, 0.518),
                                (0.328, 0, 0.567),
                                (0.287, 0, 0.269),
                                (0.163, 0, 0.169),
                            ],
                            0.021,
                            c,
                            k=12,
                            n=7,
                        )
    for j, x in enumerate(row(5, 0.565)):
        for k in range([2, 4, 1, 3, 2][j]):
            with at((x, -0.323, 0.951 + 0.074 * k)):
                c = gloss(["eee4c7", "ba4927", "346494", "319398"][(j + k) % 4])
                turned(
                    O,
                    [
                        (0.143, 0),
                        (0.149, 0.029),
                        (0.236, 0.11),
                        (0.266, 0.196),
                        (0.248, 0.194),
                        (0.189, 0.109),
                        (0.121, 0.063),
                    ],
                    c,
                    n=14,
                )
                ring((0, 0, 0.183), 0.261, 0.012, gloss(bone), n=14, k=5)


def lunch_cart():
    edit(
        "Moved the grill and cart handles clear of the red parasol. Scored the sausages, split the buns and piped on mustard. Added a cold tray, two squeeze bottles and a hand-lettered lunch sign. Both wheels turn."
    )
    barrow(True)
    a = Print(line_red, 384, 128)
    a.text(bone, "HOT DOGS", 50, 52, 88, 61, 2.215, 0.208, 4.133)
    plate((0, -0.586, 0.712), 1.584, 0.361, 0.047, 0.081, brass)
    cyl((-0.711, 0.415, 1.847), 0.041, 1.869, steel, n=12)
    canopy((-0.711, 0.415, 2.753), 1.339, "Fd73729", 10)
    round_post((-0.711, 0.415, 1.771), 0.046, 1.711)
    box((-0.233, -0.121, 0.987), (1.281, 0.768, 0.104), gun, 0.029)
    for y in row(10, 0.069):
        cyl((-0.232, y - 0.121, 1.063), 0.033, 1.177, steel, X, n=8)
    for j, x in enumerate(row(4, 0.287)):
        with at((x - 0.241, -0.124, 1.157), (0.0, 0.0, 0.043 * cos(j))):
            for s in sides:
                ell(
                    (0.051 * s, 0, 0.022),
                    (0.078, 0.288, 0.098),
                    "e49343",
                    (0, 0.052 * s, 0),
                    n=13,
                    q=0.74,
                )
            ell((0, 0, 0.086), (0.067, 0.327, 0.072), gloss("ac3929"), n=14, q=0.716)
            for y in [-0.21, 0.214]:
                for i in range(2):
                    stick(
                        (-0.034, y + 0.032 * i, 0.144),
                        (0.025, y + 0.032 * i + 0.024, 0.152),
                        0.006,
                        umber,
                        n=5,
                    )
            if j != 2:
                tube(
                    [
                        (0.04 * sin(8 * P * t), 0.377 * t - 0.189, 0.155)
                        for t in [k / 26 for k in range(27)]
                    ],
                    0.012,
                    gloss("ffc426"),
                    n=6,
                )
    for i, x in enumerate([0.535, 0.779]):
        with at((x, 0.294, 0.975)):
            turned(
                O,
                [
                    (0.078, 0),
                    (0.097, 0.045),
                    (0.1, 0.241),
                    (0.097, 0.303),
                    (0.079, 0.361),
                    (0.051, 0.373),
                ],
                gloss(["bf2820", "f9ad23"][i]),
                n=12,
            )
            cyl((0, 0, 0.386), 0.072, 0.048, bone, n=12)
            cyl((0, 0, 0.451), 0.036, 0.111, bone, n=10, r2=0.011)
    press(
        (0.671, -0.191, 0.972),
        [
            (0, 0.366, 0.51, 0.054),
            (0.217, 0.397, 0.543, 0.063),
            (0.214, 0.365, 0.513, 0.056),
            (0.143, 0.337, 0.479, 0.06),
        ],
        steel,
    )
    for k in range(7):
        box(
            (0.676, -0.374 + 0.053 * k, 1.181),
            (0.298, 0.044, 0.141),
            tone(bone, 1 - 0.025 * (k % 3)),
            0.006,
            (0.072 * k, 0, 0),
        )


def lemonade():
    edit(
        "Tucked a real pitcher of lemonade, a stack of paper cups and a crate of orchard lemons under a stitched canvas sunshade. A cut lemon hangs from two hooks. The price is displayed on both approaches."
    )
    c = "M31968f"
    stand(2.476, 0.849, 0.873, board("22857b"))
    for j, x in enumerate(row(9, 0.254)):
        box(
            (x, -0.315, 0.468),
            (0.244, 0.083, 0.774),
            board("5db699" if j % 2 else "51aa98"),
            0.009,
        )
    a = Print("f5ce35", 512, 256)
    a.fill(bone, [(0, 45), (100, 45), (100, 100), (0, 100)])
    a.text(bottle, "LEMONADE", 50, 72, 91.1, 32, 1.884, 0.164, 5.192)
    a.text(bottle, "1 A CUP", 50, 21.437, 84, 31, 1.54)
    for s in sides:
        x = s * 1.113
        cyl((x, 0.227, 1.76), 0.059, 1.811, c, n=12)
        beam((x, 0.233, 1.867), (x, -0.366, 2.44), 0.051, c, 0.007)
        beam((x, -0.818, 2.33), (x, 0.578, 2.792), 0.068, c, 0.006)
        blocker((x, 0.224, 1.799), (0.117, 0.121, 1.93))
    for i, x in enumerate(row(9, 0.317)):
        shade = "Fffbd28" if i % 2 else canvas
        strip(
            [
                (x, 0.626, 2.847),
                (x, -0.139, 2.611),
                (x, -0.796, 2.373),
                (x, -0.826, 2.194),
            ],
            0.316,
            0.024,
            shade,
        )
    box((0, -0.768, 2.337), (2.819, 0.089, 0.071), c, 0.012)
    plate(
        (0, -0.824, 2.52),
        2.277,
        0.476,
        0.118,
        0.156,
        brass,
        region=(0, 45, 100, 55),
        back=(0, 45, 100, 55),
    )
    plate((0.767, -0.39, 0.517), 0.794, 0.278, 0.075, 0.059, c, region=(1, 0, 98, 45))
    blocker((0, -0.075, 2.589), (2.841, 1.46, 0.108), (0.321, 0, 0))
    for s in sides:
        stick(
            (s * 0.207 - 0.162, -0.419, 0.869),
            (s * 0.207 - 0.162, -0.524, 0.617),
            0.014,
            brass,
            n=7,
        )
    # Citrus badge in relief.
    with at((-0.162, -0.536, 0.436), axes(F)):
        cyl(O, 0.336, 0.116, bone, n=28, b=0.018)
        ring((0, 0, 0.048), 0.312, 0.017, lemon, n=28, k=6)
        for j in range(8):
            with at((0, 0, 0.062), (0, 0, T * j / 8)):
                poly(
                    round_loop(
                        [
                            (0.031, 0),
                            (0.26, -0.101),
                            (0.286, -0.016),
                            (0.275, 0.084),
                            (0.26, 0.105),
                        ],
                        0.014,
                        2,
                    ),
                    0,
                    0.011,
                    "febd23",
                )
    with at((-0.172, -0.041, 0.891)):
        turned(
            O,
            [
                (0.188, 0),
                (0.217, 0.04),
                (0.201, 0.411),
                (0.264, 0.591),
                (0.25, 0.611),
                (0.197, 0.512),
                (0.188, 0.128),
            ],
            "Tcbebda",
            n=18,
            warp=lambda a, r, z, i: rad(
                a, r + 0.121 * (z > 0.576) * max(0, cos(a)) ** 10, z
            ),
        )
        cyl((0, 0, 0.241), 0.193, 0.402, "ffc829", n=16)
        curl(
            [
                (-0.218, 0, 0.482),
                (-0.511, 0, 0.724),
                (-0.493, 0, 0.009),
                (-0.206, 0, 0.091),
            ],
            0.028,
            "Tdce5df",
            k=14,
        )
        for j in range(4):
            box(
                rad(j * 2.32, 0.102, 0.447),
                (0.097, 0.11, 0.086),
                "Gfff9de",
                0.012,
                (0.1, j * 0.201, j),
            )
        stick((0.079, 0.069, 0.37), (0.183, 0.12, 0.779), 0.016, plank, n=8)
    for j, x in enumerate([0.424, 0.733, 1.042]):
        n = [1, 1, 4][j]
        for k in range(n):
            with at((x, 0.057, 0.891 + 0.039 * k)):
                turned(
                    O,
                    [(0.076, 0), (0.117, 0.302), (0.11, 0.311), (0.092, 0.24)],
                    bone,
                    n=12,
                )
                ring((0, 0, 0.248), 0.116, 0.012, c, n=12, k=5)
                if n == 1:
                    cyl((0, 0, 0.256), 0.102, 0.041, "fed344", n=12)
    basket((-0.896, 0.041, 0.891), 0.278, 0.221, honey, False)
    for j in range(5):
        with at(
            V((-0.896, 0.041, 1.063)) + rad(T * j / 5, 0.143, 0.039 * cos(j * 2.49)),
            (0.515, 1.435, j * 1.22),
        ):
            pome("Lemon", 0.093)


def fishmongers():
    edit(
        "Laid the catch on an uneven bed of chipped ice. Gave the fish forked tails, silvery bellies and blue backs. Built the barrel from curved staves under three dark hoops. Attached the quay label to the front."
    )
    a = Print(lake, 256, 128)
    a.text(bone, "QUAY", 50, 74, 61, 29, 2.1)
    a.text(bone, "FRESH", 50, 31, 89, 36)
    turned(
        O,
        [
            (0.458, 0.016),
            (0.558, 0.442),
            (0.493, 1.043),
            (0.417, 1.042),
            (0.427, 0.962),
        ],
        board("76402b"),
        n=20,
    )
    for j in range(20):
        z = spread(-0.013, 0.013)
        with at(rot=(0, 0, T * j / 20)):
            skin(
                [
                    [
                        (r * cos(q), r * sin(q), h)
                        for r, q in [
                            (r, -0.151),
                            (r, 0.151),
                            (r - 0.055, 0.151),
                            (r - 0.055, -0.151),
                        ]
                    ]
                    for r, h in [
                        (0.501, 0),
                        (0.561, 0.313),
                        (0.593, 0.583),
                        (0.576, 0.819),
                        (0.517, 1.061 + z),
                    ]
                ],
                vary(board("ba7441"), 0.121),
                flat=True,
            )
    for z, r in [(0.089, 0.523), (0.617, 0.596), (0.963, 0.551)]:
        turned(
            (0, 0, z),
            [
                (r, -0.051),
                (r + 0.013, -0.039),
                (r + 0.013, 0.037),
                (r, 0.046),
                (r - 0.019, 0.046),
                (r - 0.019, -0.041),
            ],
            gun,
            n=20,
            closed=True,
        )
        for j in range(7):
            cyl(
                rad(T * j / 7, r + 0.011, z),
                0.017,
                0.017,
                steel,
                axis=rad(T * j / 7),
                n=6,
                b=0,
            )
    cyl((0, 0, 0.971), 0.47, 0.149, "a2d5dc", n=19)
    for i in range(36):
        centre = rad(T * i * 0.618, 0.445 * sqrt((i + 0.5) / 36), spread(1.031, 1.075))
        box(
            centre,
            (0.105, 0.099, 0.088),
            vary("ccf0ec", 0.113),
            0.018,
            (0.424, 0.733, i * 2.415),
        )
    for j, x in enumerate(row(4, 0.211)):
        with at((x, 0.018, 1.119 + 0.012 * cos(j)), (0.033, 0, 0.146)):
            with at(
                rot=((-0.88 if j % 2 else 0.797), 0.13, P / 2 if j != 1 else -P / 2)
            ):
                char_fish(
                    O,
                    0.412 - 0.068 * int(j in (0, 3)),
                    ["2c5770", "29757b", "40678b", "38585f"][j],
                    "e6f2ea",
                    True,
                )
    tune(lambda center, d, c: c == cream and d.z < 0.057, scale=1.431, expected=32)
    plate((0, -0.621, 0.541), 0.495, 0.371, 0.051, 0.019, caramel)
    for s in sides:
        stick((s * 0.152, -0.542, 0.817), (s * 0.121, -0.637, 0.671), 0.013, plank, n=6)
    round_post((0, 0, 0.526), 0.578, 1.049)


def pan_balance():
    edit(
        "Cut a forked bearing for the beam and hung two hammered pans on three-point bridles. Each bridle counter-rotates so the weighing surfaces stay level as the beam rocks. A pair of calibrated weights sits on the right."
    )
    turned(
        O,
        [
            (0.296, 0),
            (0.309, 0.029),
            (0.271, 0.089),
            (0.17, 0.116),
            (0.139, 0.145),
            (0.06, 0.207),
            (0.052, 0.52),
            (0.082, 0.62),
        ],
        municipal,
    )
    ring((0, 0, 0.107), 0.204, 0.011, brass)
    for s in sides:
        tube(
            [(0, 0, 0.586), (0, 0.112 * s, 0.714), (0, 0.112 * s, 0.973)],
            0.034,
            municipal,
        )
        disk((0, 0.106 * s, 0.949), 0.093, 0.087, brass, n=14)
        disk((0, 0.152 * s, 0.949), 0.047, 0.042, gun, n=9)
    round_post((0, 0, 0.472), 0.112, 0.944)
    with part("Yoke", (0, 0, 0.949)):
        box((0, 0, 0.947), (1.348, 0.043, 0.056), brass, 0.008)
        disk((0, 0, 0.949), 0.068, 0.109, gun, n=14)
        poly([(-0.029, 0.97), (0.029, 0.97), (0, 1.174)], 0, 0.028, brass, F)
        blocker((0, 0, 0.948), (1.316, 0.071, 0.069))
        for s in sides:
            x = s * 0.627
            tube(
                [
                    (0, 0, 1.011),
                    (s * 0.221, 0, 1.049),
                    (s * 0.503, 0, 1.026),
                    (x, 0, 0.951),
                ],
                0.015,
                brass,
            )
            disk((x, 0, 0.949), 0.043, 0.062, gun, n=12)
            pos = (x, 0, 0.949)
            key = "PanL" if s < 0 else "PanR"
            with part(key, pos), at(pos):
                for t in sides:
                    stick((0, t * 0.047, 0), (0, t * 0.043, -0.091), 0.012, gun, n=7)
                    disk((0, t * 0.047, 0), 0.026, 0.022, brass, n=9)
                tube(
                    [(0, -0.047, -0.087), (0, 0, -0.119), (0, 0.047, -0.087)],
                    0.013,
                    gun,
                    n=7,
                )
                for i in range(3):
                    stick(
                        (0, 0, -0.113), rad(T * i / 3, 0.231, -0.491), 0.009, iron, n=6
                    )
                turned(
                    O,
                    [
                        (0.132, -0.581),
                        (0.204, -0.551),
                        (0.245, -0.493),
                        (0.236, -0.476),
                        (0.156, -0.542),
                        (0.093, -0.557),
                    ],
                    copper,
                    n=20,
                )
                ring((0, 0, -0.488), 0.242, 0.011, brass, n=20, k=6)
                round_post((0, 0, -0.538), 0.232, 0.078)
                if s > 0:
                    for u, j in [(0.066, 0.733), (-0.058, 1)]:
                        with at((u, 0.017, -0.558), scale=j):
                            turned(
                                O,
                                [
                                    (0.073, 0),
                                    (0.066, 0.132),
                                    (0.047, 0.15),
                                    (0.031, 0.154),
                                    (0.039, 0.191),
                                ],
                                gun,
                                n=10,
                            )
                            cyl((0, 0, 0.193), 0.039, 0.026, brass, n=10)
                socket(key, (0, 0, -0.556))
    motion("Yoke", "z", [-14, 14])
    note(
        clearance=["Yoke"],
        counterturn={"PanL": "Yoke", "PanR": "Yoke"},
        display_pose={"Yoke": -12},
    )
