"""Red Rock trail. X across the rail gauge, Y along the track in Blender.
The walking beam and its connecting rod are solved from the crank angle."""

from pinecamp import *
from outcrop import crag
import math

russet = "B904222"
oxblood = "842619"
ochre = "d78936"
oxide = "Ma74c26"
slate = "M40444b"


def livery():
    edit(
        "Laid a scalloped saddle blanket over a peeled rail and added a shaped Western saddle with a horn, cantle, stirrup leathers and iron footplates. A lariat hangs at the left post. Two rings remain free for a lead rope."
    )
    for s, side in zip(sides, ["Left", "Right"]):
        x = 1.643 * s
        cyl((x, 0, 0.763), 0.121, 1.526, board("8c4827"), n=10, r2=0.104)
        cyl((x, 0, 0.116), 0.139, 0.232, slate, n=11)
        for z in [1.017, 1.439]:
            ring((x, 0, z), 0.109, 0.016, slate, n=11, k=5)
        disk((x, -0.12, 1.226), 0.049, 0.184, brass, n=8)
        round_post((x, 0, 0.745), 0.124, 1.49)
        p = (s * 1.223, -0.169, 1.163)
        ring(p, 0.092, 0.018, slate, Y, n=14, k=6)
        ring((s * 1.223, -0.117, 1.226), 0.071, 0.019, brass, X, n=13, k=6)
        socket(side, p)
    turned(
        (0, 0, 1.244),
        [
            (0.083, -1.98),
            (0.106, -1.875),
            (0.102, -0.637),
            (0.116, 0.491),
            (0.112, 1.884),
            (0.094, 1.978),
        ],
        board("ad6637"),
        n=11,
        rot=SIDE,
    )
    round_post((0, 0, 1.244), 0.104, 3.968, X)
    for j in range(5):
        with at((-0.973 + 0.029 * j, -0.211, 0.879), (0, 0.072, -0.036 * j)):
            tube(
                [
                    (
                        0.204 * cos(a * T / 22),
                        0.019 * cos(a * T / 11),
                        0.421 * sin(a * T / 22),
                    )
                    for a in range(22)
                ],
                0.023,
                hemp,
                n=6,
                loop=True,
            )
    for x in row(5, 0.052):
        ring((-1.019 + x, 0, 1.244), 0.137, 0.027, hemp, X, n=12, k=5)
    for k in range(4):
        ring((-0.902, -0.223, 1.201 + 0.033 * k), 0.143, 0.019, russet, n=11, k=5)
    blanket = [
        (0, -0.379, 0.714),
        (0, -0.302, 0.881),
        (0, -0.251, 1.147),
        (0, -0.171, 1.347),
        (0, -0.071, 1.414),
        (0, 0.077, 1.401),
        (0, 0.173, 1.334),
        (0, 0.243, 1.031),
        (0, 0.298, 0.747),
    ]
    strip(
        [(0, -0.138, 1.288), (0, -0.042, 1.365), (0, 0.058, 1.35), (0, 0.134, 1.293)],
        1.164,
        0.079,
        "F85391e",
    )
    strip(blanket, 1.218, 0.044, "F246868")
    for s in sides:
        for j in range(2):
            x = (0.423 + 0.091 * j) * s
            strip(
                [V((x, y, z)) for _, y, z in blanket],
                0.061,
                0.048,
                canvas if j else "Fe28a3c",
            )
        for x in row(16, 0.073):
            start = V((x, -0.379, 0.714) if s == -1 else (x, 0.298, 0.747))
            stick(
                start,
                start + V((0.009 * s, 0.026 * s, -spread(0.043, 0.079))),
                0.011,
                "Fffd58a",
                n=5,
            )
    with part("Saddle", (0, 0, 1.417)):
        press(
            (0, 0, 1.444),
            [
                (-0.041, 0.913, 0.501, 0.219),
                (0.031, 0.96, 0.557, 0.226),
                (0.113, 0.794, 0.429, 0.205),
                (0.137, 0.673, 0.39, 0.176),
            ],
            oxblood,
            n=6,
        )
        ell(
            (-0.386, 0, 1.602),
            (0.127, 0.31, 0.161),
            "8c3c21",
            (0, -0.391, 0),
            n=14,
            m=7,
        )
        ell((0.39, 0, 1.596), (0.141, 0.33, 0.18), "aa522a", n=13, m=6)
        turned(
            (0.418, 0, 1.727),
            [(0.092, 0), (0.042, 0.092), (0.082, 0.131), (0.077, 0.165)],
            russet,
            n=12,
        )
        for s in sides:
            strip(
                [
                    (0, 0, 1.518),
                    (0.057, s * 0.266, 1.493),
                    (0.118, s * 0.358, 1.289),
                    (0.104, s * 0.414, 1.142),
                ],
                0.366,
                0.054,
                "9c431f",
            )
            strip(
                [
                    (0.157, s * 0.302, 1.438),
                    (0.108, s * 0.454, 1.244),
                    (0.031, s * 0.472, 0.777),
                ],
                0.148,
                0.036,
                oxblood,
            )
            disk((0.113, s * 0.477, 1.179), 0.047, 0.024, brass, n=10)
            with at((0.031, s * 0.471, 0.673)):
                ring(O, 0.134, 0.022, brass, Y, n=14, k=6)
                box((0, 0, -0.116), (0.241, 0.097, 0.048), slate, 0.009)
    note(tie_points=["Left", "Right"])


def ore_truck():
    edit(
        "Rebuilt the mine cart across the tram gauge with two live axles and four cast wheels. Tapered the plank body between corner irons. Riveted the rim, fitted tow eyes and made the load of rusty, fractured ore removable."
    )
    r = 0.251
    for i, y in enumerate([-0.687, 0.687]):
        key = "Axle_" + str(i + 1)
        with part(key, (0, y, r)), at((0, y, r)):
            cyl(O, 0.051, 1.843, slate, X, n=11)
            for s in sides:
                with at((s * 0.7235, 0, 0), SIDE):
                    turned(
                        O,
                        [
                            (0.186, -0.096),
                            (0.228, -0.091),
                            (r, -0.071),
                            (r, 0.071),
                            (0.229, 0.091),
                            (0.187, 0.09),
                        ],
                        steel,
                        n=32,
                        closed=True,
                    )
                    cyl(O, 0.201, 0.089, slate, n=22)
                    cyl(O, 0.098, 0.21, oxide, n=11)
                    for j in range(7):
                        a = T * j / 7
                        stick(
                            rad(a, 0.077, s * 0.062),
                            rad(a, 0.2, s * 0.057),
                            0.02,
                            slate,
                            n=5,
                        )
                    cyl((0, 0, s * 0.105), 0.054, 0.043, brass, n=7)
                cyl((s * 0.912, 0, 0), 0.063, 0.037, brass, X, n=7)
                round_post((s * 0.7235, 0, 0), r, 0.173, X)
        motion(key, "x")
        for s in sides:
            x = s * 0.531
            with at((x, y, r), SIDE):
                turned(
                    O,
                    [(0.07, -0.074), (0.116, -0.073), (0.117, 0.073), (0.07, 0.074)],
                    gun,
                    n=11,
                    closed=True,
                )
            box((x, y, 0.408), (0.141, 0.173, 0.153), oxide, 0.009)
    for s in sides:
        box((s * 0.519, 0, 0.518), (0.154, 2.363, 0.107), russet, 0.011)
        box((0, s * 1.032, 0.567), (1.48, 0.127, 0.188), slate, 0.011)
        ring((0, s * 1.233, 0.557), 0.117, 0.029, slate, Z, n=15, k=6)
        box((0, s * 1.116, 0.553), (0.213, 0.216, 0.087), oxide, 0.009)
        socket("Hitch" + str(1 if s < 0 else 2), (0, s * 1.231, 0.557))
    box((0, 0, 0.643), (1.494, 2.199, 0.143), board("875037"), 0.018)
    for k in range(4):
        z = 0.71 + 0.231 * k
        w = 0.71 + 0.053 * k
        d = 1.039 + 0.063 * k
        press(
            (0, 0, z),
            [
                (0, 2 * w, 2 * d, 0.044),
                (0.217, 2 * w + 0.098, 2 * d + 0.119, 0.041),
                (0.217, 2 * w - 0.011, 2 * d + 0.008, 0.042),
                (0, 2 * w - 0.109, 2 * d - 0.111, 0.041),
            ],
            board(["874228", "984827", "ad572d", "bf6b3d"][k]),
            n=2,
            closed=True,
        )
    for sx in sides:
        for sy in sides:
            a = V((sx * 0.691, sy * 1.023, 0.643))
            b = V((sx * 0.921, sy * 1.298, 1.653))
            beam(a, b, 0.108, slate, 0.009)
            for k in range(4):
                p = a.lerp(b, 0.148 + 0.222 * k)
                disk(p + V((0, sy * 0.047, 0)), 0.028, 0.07, steel, n=7)
            a = V((sx * 0.741, sy * 0.723, 0.623))
            b = V((sx * 0.963, sy * 0.814, 1.653))
            beam(a, b, (0.071, 0.109), gun, 0.008)
            for k in range(4):
                cyl(a.lerp(b, 0.16 + 0.229 * k), 0.024, 0.113, steel, X, n=7)
    press(
        O,
        [
            (1.569, 1.957, 2.736, 0.063),
            (1.669, 1.986, 2.75, 0.068),
            (1.683, 1.721, 2.471, 0.047),
            (1.571, 1.712, 2.46, 0.061),
        ],
        slate,
        n=3,
        closed=True,
    )
    with part("Ore", (0, 0, 0.717)):
        press(
            O,
            [
                (0.718, 1.265, 1.907, 0.091),
                (1.466, 1.565, 2.191, 0.136),
                (1.631, 1.639, 2.264, 0.233),
                (1.861, 1.084, 1.431, 0.254),
            ],
            "Q623e32",
            n=3,
        )
        for i in range(28):
            x = (i % 4 - 1.5) * 0.347
            y = (i // 4 - 3) * 0.273
            z = 1.849 - 0.248 * abs(y) - 0.121 * abs(x)
            crag(
                (x, y, z),
                (0.217, 0.227, 0.237),
                ["96411d", "482f2c", "a95e2b", "704334", "362f34"][i % 5],
                (0, 0.262 * cos(i), i * 0.79),
                n=6,
                solid=False,
            )
    blocker((0, 0, 1.096), (1.704, 2.476, 0.99))
    note(clearance=["Axle_1", "Axle_2"], rail_spacing=1.447, wheel_radius=r, tip="Ore")


def pumpjack():
    edit(
        "Made a working oil jack with a four-bar crank, twin pitman rods, walking beam, curved horsehead and a traveling polish rod. Cut cast counterweights, open bearings and a trussed derrick. The beam carries the Red Rock field number."
    )
    jade = "M26665b"
    bronze = "Md18a34"
    hub = (0, 0, 3.76)
    crank = (-1.73, 0, 1.21)
    lower = (-1.224, 0, 1.21)
    upper = (-1.73, 0, 3.76)
    R = 2.37
    box((-0.707, 0, 0.082), (4.394, 1.742, 0.164), "Qc18f64", 0.04)
    blocker((-0.707, 0, 0.083), (4.371, 1.73, 0.166))

    # Fixed riser. A bore continues right through the stuffing box.
    def bush(p, r, outer, w, c, axis=Y):
        turned(
            p,
            [
                (r, -w / 2),
                (outer * 0.925, -w / 2),
                (outer, -w * 0.39),
                (outer, w * 0.43),
                (outer * 0.961, w * 0.5),
                (r, w * 0.5),
            ],
            c,
            n=18,
            rot=axes(axis),
            closed=True,
        )

    x = R + 0.017
    bush((x, 0, 0.081), 0.089, 0.411, 0.162, slate, Z)
    bush((x, 0, 0.526), 0.071, 0.17, 0.891, jade, Z)
    for z in [0.214, 0.723, 1.051, 1.138]:
        bush(
            (x, 0, z),
            0.061,
            0.231 if z < 1 else 0.164,
            0.172 if z == 1.051 else 0.079,
            oxide,
            Z,
        )
    disk((x, 0.284, 0.522), 0.093, 0.381, slate)
    ring((x, 0.476, 0.522), 0.143, 0.03, oxide, Y, n=12, k=6)
    for j in range(4):
        stick(
            (x, 0.467, 0.522),
            (x + 0.146 * cos(j * P / 2), 0.47, 0.522 + 0.146 * sin(j * P / 2)),
            0.016,
            oxide,
            n=6,
        )
    round_post((x, 0, 0.578), 0.193, 1.156)
    for s in sides:
        y = s * 0.362
        box((-0.681, y, 0.244), (4.178, 0.192, 0.184), slate, 0.017)
        for g in sides:
            a = (g * 0.946, y, 0.319)
            b = (0, y, 3.598)
            beam(a, b, (0.149, 0.163), jade, 0.008)
            box_span(a, b, 0.162)
            box((g * 0.944, y, 0.335), (0.351, 0.231, 0.124), oxide, 0.013)
        for z in [1.646, 2.769]:
            box((0, y, z), (1.88 * (3.611 - z) / 3.303, 0.117, 0.089), jade, 0.011)
        beam((-0.742, y, 1.017), (0.29, y, 2.73), 0.073, jade, 0.009)
        box((0, y, 3.572), (0.539, 0.219, 0.103), oxide, 0.008)
        bush((0, y, 3.76), 0.116, 0.184, 0.193, slate)
        box((-1.73, y * 0.593, 0.748), (0.578, 0.235, 0.621), jade, 0.061)
        bush((-1.73, y * 0.593, 1.21), 0.127, 0.237, 0.26, slate)
        box((-1.73, y * 0.593, 0.958), (0.797, 0.276, 0.164), oxide, 0.011)
    box((-1.729, 0, 0.561), (1.139, 0.661, 0.463), slate, 0.063)
    blocker((-1.729, 0, 0.861), (0.961, 0.653, 1.164))
    with part("WalkingBeam", hub):
        disk(hub, 0.094, 1.163, steel, n=18)
        for s in sides:
            disk((0, s * 0.545, 3.76), 0.144, 0.077, bronze, n=8)
        box((0.156, 0, 3.76), (4.041, 0.149, 0.283), jade, 0.016)
        for s in sides:
            box((0.121, 0, 3.76 + s * 0.171), (4.12, 0.344, 0.071), jade, 0.012)
            for u in [-1.343, -0.621, 0.623, 1.109]:
                box((u, 0.087 * s, 3.76), (0.046, 0.146, 0.339), jade, 0.006)
        disk(upper, 0.086, 1.839, steel, n=16)
        for s in sides:
            disk((-1.73, s * 0.891, 3.76), 0.126, 0.086, bronze, n=7)
            box((-1.743, s * 0.111, 3.76), (0.236, 0.137, 0.289), slate, 0.027)
        box((1.45, 0, 3.76), (0.551, 0.216, 0.281), jade, 0.01)
        for s in sides:
            with at((1.464, s * 0.11, 3.76), (0, 0, 0 if s == -1 else P)):
                enamel(O, "RR 8", 0.171, bone, depth=0.022, name=None)
        angle = 0.429

        # Circular face centred at the saddle bearing gives a fixed tangent.
        def point(r, a):
            return r * cos(a), 3.76 + r * sin(a)

        for s in sides:
            poly(
                [
                    point(2.086, -angle),
                    *[point(R - 0.031, -angle + j * angle / 9) for j in range(19)],
                    point(2.129, angle),
                    (1.753, 4.327),
                    (1.784, 3.073),
                ],
                s * 0.119,
                0.071,
                oxide,
                F,
            )
            disk((1.941, s * 0.142, 3.759), 0.111, 0.063, bronze, n=8)
            for z in [3.165, 4.292]:
                disk((1.956, s * 0.152, z), 0.044, 0.073, brass, n=7)
        poly(
            [point(R, -angle + j * angle / 9) for j in range(19)]
            + [point(R - 0.106, angle - j * angle / 9) for j in range(19)],
            0,
            0.416,
            ochre,
            F,
        )
        blocker((0.14, 0, 3.76), (4.09, 0.331, 0.411))
        blocker((2.072, 0, 3.75), (0.486, 0.421, 1.896))
    with part("Crank", crank):
        disk(crank, 0.089, 1.301, steel, n=17)
        for s in sides:
            y = s * 0.504
            with at((-1.73, y, 1.21)):
                counter = [
                    (0.633, -0.158),
                    (0.633, 0.158),
                    (-0.149, 0.162),
                    (-0.411, 0.467),
                ]
                counter += [
                    (0.833 * cos(a), 0.833 * sin(a))
                    for a in [2.391 + j * 0.125 for j in range(13)]
                ]
                counter += [(-0.411, -0.467), (-0.149, -0.162)]
                poly(counter, 0, 0.216, oxide, F)
                disk((0, 0.103 * s, 0), 0.182, 0.113, bronze, n=11)
                disk((0, 0.157 * s, 0), 0.112, 0.056, gun, n=8)
                for z in [-0.207, 0, 0.207]:
                    disk((-0.606, 0.106 * s, z), 0.054, 0.043, brass, n=7)
                disk((0.506, 0.177 * s, 0), 0.075, 0.461, steel, n=14)
                disk((0.506, 0.391 * s, 0), 0.107, 0.082, bronze, n=7)
                round_post(O, 0.812, 0.215, Y)
    with part("Pitman", lower):
        for s in sides:
            y = s * 0.749
            for p in (lower, upper):
                bush((p[0], y, p[2]), 0.103, 0.166, 0.153, jade)
            a = V((-1.224, y, 1.21))
            b = V((-1.73, y, 3.76))
            beam(a.lerp(b, 0.047), a.lerp(b, 0.953), (0.109, 0.119), ochre, 0.012)
            box_span(a, b, 0.121)
    with part("PolishRod", (x, 0, 2.2)):
        box((x, 0, 2.191), (0.117, 0.418, 0.123), slate, 0.013)
        cyl((x, 0, 1.567), 0.043, 1.368, steel, n=11)
        cyl((x, 0, 2.121), 0.081, 0.078, bronze, n=8)
    with part("Sleeve", (x, 0, 0.924)):
        bush((x, 0, 0.924), 0.047, 0.056, 0.842, steel, Z)
    with part("Bridle", (x, 0, 3.76)):
        for s in sides:
            stick((x, s * 0.163, 3.76), (x, s * 0.163, 2.253), 0.011, slate, n=7)
    motion("WalkingBeam", "z", [-21, 21])
    motion("Crank", "z")
    motion("Sleeve", "y", [-0.446, 0.446], "slide")
    motion("PolishRod", "y", [-0.892, 0.892], "slide")
    note(
        pumpjack=dict(span=1.73, radius=0.506, head=R, arm=(0.506**2 + 2.55**2) ** 0.5),
        falls=[dict(cable="Bridle", driver="PolishRod", length=1.507, offset=0.053)],
        drive_ratios={"PolishRod": {"Sleeve": 0.5}},
        clearance=["WalkingBeam", "Crank", "PolishRod", "Sleeve"],
    )


def field_cores():
    edit(
        "Built a braced rack of split drill cores. Five independently banded rods rest in each of six lined trays, with matching raised lot plates and end handles. The top-right tray can be carried away as a single sample."
    )
    for s in sides:
        x = 1.012 * s
        for y in [-0.397, 0.397]:
            box((x, y, 0.817), (0.084, 0.091, 1.634), slate, 0.009)
            box((x, y, 0.056), (0.113, 0.127, 0.112), oxide, 0.01)
        beam((x, -0.399, 0.213), (x, 0.399, 1.561), 0.061, gun, 0.005)
        for z in [0.264, 0.847, 1.424]:
            box((x, 0, z), (0.097, 0.997, 0.057), gun, 0.006)
            for t in sides:
                bolt((x, t * 0.507, z), 0.026, t * V(Y), brass)
        for j in range(3):
            z = 0.271 + 0.577 * j
            with (
                part("Sample", (0.484, 0, z + 0.0336))
                if j == 2 and s > 0
                else nullcontext()
            ), at((s * 0.481, 0, z + 0.0336)):
                deck = board("ad6031")
                box((0, 0, 0.024), (0.936, 0.893, 0.047), deck, 0.007)
                box((0, 0, 0.055), (0.83, 0.846, 0.023), "F592e21", 0.006)
                for e in sides:
                    box((0, 0.429 * e, 0.099), (0.929, 0.041, 0.198), deck, 0.007)
                    box((e * 0.447, 0, 0.091), (0.044, 0.823, 0.182), russet, 0.006)
                    box((e * 0.317, -0.455, 0.113), (0.039, 0.034, 0.184), brass, 0.003)
                    bolt((e * 0.317, -0.468, 0.143), 0.017, F, slate)
                box((0, -0.455, 0.102), (0.418, 0.027, 0.152), bone, 0.007)
                enamel(
                    (0, -0.471, 0.102),
                    "RR " + str(14 + j * 2 + int(s > 0)),
                    0.088,
                    oxblood,
                    0.011,
                    name=None,
                )
                tube(
                    [
                        (-0.124, 0.438, 0.117),
                        (-0.124, 0.509, 0.127),
                        (0.124, 0.509, 0.127),
                        (0.124, 0.438, 0.117),
                    ],
                    0.017,
                    slate,
                    n=7,
                )
                for i, xp in enumerate(row(5, 0.163)):
                    y = -0.388
                    shades = [
                        "Q8c644e",
                        "Qcb8352",
                        "Qaf6048",
                        "Qb89276",
                        "Q634642",
                        "Qdbc796",
                        "Q514542",
                        "Q703828",
                        "Qa57f74",
                    ]
                    for t in range(4):
                        size = [0.22, 0.063, 0.263, 0.167][t]
                        disk(
                            (xp, y + size / 2, 0.137),
                            0.076,
                            size,
                            shades[(j * 3 + i // 2 + t + s) % len(shades)],
                            n=10,
                            b=0,
                        )
                        y += size + 0.013
                    ring((xp, 0.281, 0.137), 0.075, 0.007, ochre, Y, n=10, k=4)
        beam((x, 0.411, 0.266), (-x, 0.411, 1.401), 0.046, slate, 0.005)
    for j in range(3):
        z = 0.271 + 0.577 * j
        box((0, 0, z), (2.063, 0.893, 0.065), slate, 0.009)
    blocker((0, 0, 0.811), (2.091, 0.927, 1.622))
    note(core="Sample")


def mesa_tank():
    edit(
        "Turned a riveted roof over a redwood stave tank with four tension hoops and a painted field badge. Braced the trestle on stone pads, ran a ladder to the catwalk and routed a draw pipe to a working handwheel."
    )
    redwood = board("aa4f2a")
    for s in sides:
        for t in sides:
            a = (s * 0.934, t * 0.934, 0.116)
            b = (s * 0.746, t * 0.746, 2.21)
            box((s * 0.934, t * 0.934, 0.113), (0.363, 0.363, 0.226), "Q9a7a58", 0.028)
            beam(a, b, 0.203, russet, 0.013)
            box_span(a, b, 0.223)
        for j in range(2):

            def edge(u, v):
                return (v, u) if j else (u, v)

            for t in sides:
                beam(
                    (*edge(-t * 0.909, s * 0.814), 0.314),
                    (*edge(t * 0.738, s * 0.631), 1.889),
                    0.088,
                    redwood,
                    0.009,
                )
            box(
                (*edge(0, 0.746 * s), 2.071),
                (2.392, 0.169, 0.222) if j == 0 else (0.17, 2.334, 0.208),
                russet,
                0.013,
            )
    for x in row(11, 0.243):
        box((x, 0, 2.225), (0.238, 2.551, 0.092), board(vary("b07142")), 0.009)
    blocker((0, 0, 2.191), (2.633, 2.512, 0.137))
    n = 26
    cyl((0, 0, 3.12), 0.978, 1.731, oxblood, n=n)
    for i in range(n):
        a = i * T / n
        with at(rad(a, 1.016, 3.12), (0, 0, a)):
            box(O, (0.112, 0.243, 1.721), board(vary("a24a22", 0.127)), 0.012)
    for z in [2.393, 2.703, 3.632, 3.901]:
        turned(
            (0, 0, z),
            [(1.057, -0.043), (1.104, -0.044), (1.104, 0.044), (1.061, 0.044)],
            slate,
            n=26,
            closed=True,
        )
        for i in range(3):
            with at(rad(T * i / 3 - 0.842, 1.102, z), (0, 0, T * i / 3 - 0.842)):
                box(O, (0.093, 0.174, 0.138), gun, 0.013)
                disk(O, 0.034, 0.263, steel, n=8)
    turned(
        (0, 0, 3.99),
        [
            (1.184, -0.062),
            (1.245, 0.023),
            (1.209, 0.077),
            (0.213, 0.413),
            (0.137, 0.439),
        ],
        "M376762",
        n=26,
    )
    for i in range(13):
        a = T * i / 13
        stick(rad(a, 1.228, 4.041), rad(a, 0.153, 4.421), 0.017, patina, n=6)
    cyl((0, 0, 4.451), 0.181, 0.189, slate, n=12)
    cyl((0, 0, 4.566), 0.27, 0.104, "M327876", Z, n=13, r2=0.121)
    round_post((0, 0, 3.198), 1.102, 1.905)
    a = Print(bone, 512, 256)
    a.rect(oxblood, 50, 50, 97, 94, 9)
    a.rect(bone, 50, 50, 94, 88, 7)
    a.text(oxblood, "RED ROCK", 50, 62, 78, 31)
    a.text("26504a", "WATER", 50, 29, 51, 19)
    for xx in [13, 87]:
        a.line(ochre, 4, (xx - 5, 29), (xx + 5, 29))
    for s in sides:
        plate(
            (0, 1.074 * s, 3.167),
            1.56,
            0.744,
            0.079,
            0.092,
            slate,
            rot=mat((P / 2, 0, 0 if s == -1 else P)),
        )
        box((0, 1.002 * s, 3.167), (1.19, 0.131, 0.131), russet, 0.007)
        x = 1.366
        tube(
            [
                (x, 0.286 + s * 0.246, 0.161),
                (x, 0.286 + s * 0.246, 2.725),
                (x - 0.054, 0.286 + s * 0.246, 2.799),
                (1.039, 0.286 + s * 0.246, 2.811),
            ],
            0.046,
            ochre,
            n=7,
        )
    for z in row(9, 0.276):
        disk((1.366, 0.286, 1.383 + z), 0.029, 0.486, steel, n=7)
    tube(
        [
            (-0.113, 0, 2.344),
            (-0.113, 0, 1.851),
            (-0.149, -0.094, 1.702),
            (-0.419, -1.221, 1.702),
            (-0.452, -1.336, 1.655),
            (-0.452, -1.449, 1.517),
            (-0.452, -1.449, 1.329),
        ],
        0.097,
        slate,
        n=11,
    )
    for z in [1.393, 1.525]:
        cyl((-0.452, -1.449, z), 0.126, 0.072, gun, n=12)
    p = (-0.18, -1.391, 1.557)
    cyl((-0.36, -1.391, 1.557), 0.052, 0.309, oxide, X, n=8)
    with part("Valve", p), at(p, SIDE):
        ring(O, 0.131, 0.023, oxide, n=15, k=6)
        for i in range(4):
            stick(O, rad(i * P / 2, 0.131), 0.013, oxide, n=6)
        cyl(O, 0.047, 0.049, brass, n=8)
    motion("Valve", "x", [0, 239])
    socket("Spout", (-0.452, -1.449, 1.329))
    note(clearance=["Valve"])


def airfield_sock():
    edit(
        "Sewed a rippled tapered windsock with an open mouth and a real hollow tail. Laced it to a swivelling bridle, reinforced both hems, and added a counterbalance and a bolted four-gusset mast."
    )
    cyl((0, 0, 0.094), 0.316, 0.188, "Qbf9064", n=9)
    cyl((0, 0, 0.212), 0.222, 0.107, slate, n=10)
    cyl((0, 0, 1.923), 0.112, 3.409, slate, n=11, r2=0.059)
    for i in range(4):
        with at((0, 0, 0.228), (0, 0, T * i / 4)):
            poly([(0.084, 0.014), (0.188, 0.014), (0.084, 0.379)], 0, 0.058, oxide, F)
            bolt((0.126, 0.117, 0.038), 0.032, Z, brass)
    for z in [3.451, 3.649]:
        cyl((0, 0, z), 0.079, 0.132, ochre, n=10)
    round_post((0, 0, 1.935), 0.107, 3.87)
    p = (0, 0, 4.11)
    with part("Vane", p), at(p):
        cyl((0, 0, -0.044), 0.087, 0.631, gun, n=11)
        cyl((0, 0, 0.071), 0.124, 0.172, ochre, n=10)
        ell((0, 0, 0.283), 0.108, brass, n=10, m=5)
        cyl((-0.246, 0, 0.079), 0.038, 0.596, gun, X, n=7)
        ell((-0.514, 0, 0.089), (0.143, 0.095, 0.102), oxide, n=10, m=6)

        def sock(t, i, dr=0.0):
            a = T * i / 22
            r = (0.427 - 0.284 * t) * (
                1 + (0.011 + 0.045 * t) * sin(4 * a + t * 4.2) + 0.024 * cos(t * 27 - a)
            ) + dr
            return (
                0.62 + 2.42 * t + 0.036 * sin(a * 4 - 3 * t) * t,
                0.055 * sin(t * 5) + r * cos(a),
                0.069 - 0.523 * t * t + 0.071 * sin(5 * t) + r * sin(a),
            )

        for i in range(5):
            stick((0.037, 0, 0.051), sock(0, i * 4.4), 0.009, brass, n=6)
        for i in range(7):
            grid = [[sock((i + j / 3) / 7, u) for u in range(23)] for j in range(4)]
            surface(
                grid,
                "Fda431c" if i % 2 == 0 else "Fffedbe",
                back="F944520" if i % 2 == 0 else "Fdb995b",
                thickness=0.005,
            )
        for t in (0, 1):
            tube(
                [sock(t, u) for u in range(22)],
                0.021 if t == 0 else 0.013,
                "Ff9ac40",
                loop=True,
                n=7,
            )
    motion("Vane", "y")
    note(clearance=["Vane"])


def longhorn():
    edit(
        "Sculpted a weathered longhorn skull with a tilted brow, recessed sockets, grooved cheekbones, split nasal opening and worn molars. Tapered both horns along swept curves with darker tips and fractured rings at the roots."
    )
    cream = "f7db9c"
    ash = "d8ac76"
    shadow = "895435"
    # The forehead and snout consist of irregular open rings, shaped in a
    # nose-to-crown frame. Set the skull down by the teeth and the occiput.
    with at((0, -0.219, 0.245), (0.274, 0, 0)):
        rings = []
        for y, w, h, z in [
            (-0.619, 0.092, 0.054, 0.039),
            (-0.555, 0.147, 0.086, 0.035),
            (-0.313, 0.174, 0.118, 0.056),
            (-0.167, 0.232, 0.173, 0.047),
            (0.024, 0.269, 0.218, 0.025),
            (0.223, 0.313, 0.259, 0.033),
            (0.426, 0.382, 0.28, 0.021),
            (0.521, 0.338, 0.212, 0.016),
            (0.576, 0.21, 0.112, 0.012),
        ]:
            rings.append(
                [
                    (w * math.copysign(abs(cos(a)) ** 0.743, cos(a)), y, z - h * sin(a))
                    for a in [i * T / 14 for i in range(14)]
                ]
            )
        skin(rings, cream)
        ell((0, 0.404, -0.167), (0.254, 0.248, 0.184), ash, (0.3, 0, 0), n=11, m=6)
        for s in sides:
            with at(scale=(s, 1, 1)):
                # Rim faces up, outwards and slightly towards the snout.
                with at((0.291, 0.126, 0.121), (0.448, 0.597, -0.167)):
                    loops = []
                    for z, w, h in [
                        (-0.129, 0.16, 0.179),
                        (0.009, 0.181, 0.193),
                        (0.093, 0.154, 0.169),
                        (0.111, 0.128, 0.144),
                        (0.076, 0.104, 0.117),
                        (-0.013, 0.083, 0.092),
                    ]:
                        loops.append(
                            [
                                (
                                    w * cos(a) + 0.022 * sin(a),
                                    h * sin(a),
                                    z + 0.036 * sin(a),
                                )
                                for a in [T * i / 13 for i in range(13)]
                            ]
                        )
                    skin(loops[:5], cream, cap=False)
                    skin(loops[4:], "a57046", cap=False)
                    ell(
                        (0, 0, 0.013),
                        (0.116, 0.123, 0.059),
                        "442c27",
                        (0.212, 0, 0),
                        n=12,
                        m=7,
                    )
                    tube(
                        [loops[2][k] for k in [12, 0, 1, 2, 3, 4, 5]],
                        [0.009, 0.023, 0.038, 0.041, 0.046, 0.032, 0.018],
                        bone,
                        n=7,
                    )
                tube(
                    [
                        (0.34, 0.146, 0.003),
                        (0.359, 0.029, -0.049),
                        (0.301, -0.117, -0.024),
                        (0.173, -0.309, -0.009),
                    ],
                    [0.089, 0.069, 0.044, 0.037],
                    ash,
                    n=9,
                )
                tube(
                    [
                        (0.297, 0.257, 0.211),
                        (0.243, 0.172, 0.254),
                        (0.147, 0.051, 0.225),
                        (0.083, -0.29, 0.176),
                        (0.024, -0.627, 0.084),
                    ],
                    [0.097, 0.091, 0.066, 0.051, 0.023],
                    cream,
                    n=9,
                )
                tube(
                    [
                        (0.196, 0.011, 0.071),
                        (0.213, -0.186, 0.041),
                        (0.161, -0.434, -0.031),
                        (0.124, -0.598, -0.02),
                    ],
                    [0.092, 0.076, 0.046, 0.024],
                    ash,
                    n=8,
                )
                for k in range(4):
                    box(
                        (0.13 + 0.024 * k, -0.416 + 0.083 * k, -0.074),
                        (0.077, 0.069, 0.09),
                        cream,
                        0.014,
                        (0.12, 0, -0.217),
                    )
                with at((0.064, -0.525, 0.125), (0.494, 0, -0.039)):
                    turned(
                        O,
                        [
                            (0.061, -0.036),
                            (0.063, 0.025),
                            (0.046, 0.034),
                            (0.037, 0.007),
                        ],
                        cream,
                        warp=lambda a, r, z, i: (cos(a) * r, sin(a) * r * 1.883, z),
                        n=11,
                        closed=True,
                    )
                    ell((0, 0, 0.013), (0.043, 0.079, 0.012), "593222", n=11, m=5)
                horn = [
                    (0.276, 0.413, 0.041),
                    (0.463, 0.439, 0.074),
                    (0.617, 0.481, 0.083),
                    (0.821, 0.492, 0.097),
                    (0.978, 0.436, 0.163),
                    (1.098, 0.279, 0.242),
                    (1.167, 0.159, 0.327),
                    (1.204, 0.084, 0.452),
                    (1.204, 0.069, 0.502),
                ]
                tube(
                    horn[:7],
                    [0.184, 0.138, 0.112, 0.097, 0.082, 0.063, 0.04],
                    "e2b673",
                    n=12,
                )
                tube(horn[5:], [0.064, 0.044, 0.021, 0.004], "925e39", n=11)
                for j in range(4):
                    x = 0.367 + j * 0.059
                    ring(
                        (x, 0.439 + 0.011 * j, 0.059 + 0.009 * j),
                        0.156 - 0.014 * j,
                        0.021,
                        ash if j != 3 else "b57843",
                        (1, 0.228, 0.062),
                        n=13,
                        k=6,
                    )
                tube(
                    [
                        (0.103, 0.483, 0.296),
                        (0.121, 0.381, 0.3),
                        (0.079, 0.35, 0.292),
                        (0.132, 0.298, 0.292),
                    ],
                    0.008,
                    "a46a36",
                    n=5,
                )
        tube(
            [
                (0, 0.531, 0.224),
                (-0.017, 0.447, 0.304),
                (0.01, 0.246, 0.292),
                (-0.03, 0.149, 0.274),
                (0.0, 0.048, 0.244),
                (0, -0.175, 0.221),
            ],
            [0.006, 0.008, 0.006, 0.005, 0.007, 0.003],
            ash,
            n=5,
        )
    source.model.interiors.pop("Hull", None)
    offset = min(p.z for p in hull().v)
    for v in hull().v:
        v.z -= offset
    blocker((0, -0.179, 0.257 - offset), (0.623, 1.153, 0.51))
    for s in sides:
        bar_bound((0.29 * s, 0.22, 0.356), (1.137 * s, 0.185, 0.552), 0.115)


def cattle_grid():
    edit(
        "Recessed a working cattle grid into a stone-lined pit. Four sleepers support fluted iron bars with exposed weld plates and safety-yellow reflector posts. A single uninterrupted collision deck keeps tires from snagging."
    )
    box((0, 0, -0.389), (6.338, 2.497, 0.114), "Q443638", 0.009)
    for s in sides:
        box((3.071 * s, 0, -0.179), (0.197, 2.492, 0.358), "Qbba076", 0.014)
        box((0, s * 1.167, -0.192), (6.04, 0.168, 0.383), "Qbba076", 0.013)
        for t in sides:
            with at((3.063 * s, 1.121 * t, 0)):
                cyl((0, 0, 0.137), 0.111, 0.28, slate, n=9)
                cyl((0, 0, 0.692), 0.076, 1.114, ochre, n=10)
                for z in [0.862, 1.146]:
                    cyl((0, 0, z), 0.079, 0.163, slate, n=10)
                cyl((0, 0, 1.017), 0.083, 0.13, bone, n=10)
                cyl((0, 0, 1.249), 0.086, 0.068, oxide, n=10, r2=0.061)
                round_post((0, 0, 0.64), 0.091, 1.28)
    for x in row(4, 1.914):
        box((x, 0, -0.224), (0.111, 2.367, 0.262), slate, 0.01)
        box((x, 0, -0.144), (0.139, 2.31, 0.046), gun, 0.009)
    for j, y in enumerate(row(13, 0.17)):
        box((0, y, -0.066), (6.04, 0.105, 0.132), gun if j % 3 else slate, 0.018)
        for x in row(4, 1.914):
            box((x, y, -0.127), (0.177, 0.13, 0.073), oxide, 0.008)
        for s in sides:
            box((s * 2.951, y, -0.04), (0.124, 0.119, 0.072), steel, 0.011)
            bolt((s * 2.951, y, -0.006), 0.023, Z, slate)
    blocker((0, 0, -0.216), (6.338, 2.497, 0.432))
    socket("Passage", O)
    note(opening=[5.772, 4.611], cutout=[6.338, 0.446, 2.497], deck=0.0)


def swinging_doors():
    edit(
        "Built a pair of two-way saloon doors with turned spindles, an arched crown, polished push plates and straps fitted over true pivot pins. Each leaf swings through 192 degrees, with the posts clear of the corners."
    )
    for s, key in zip(sides, ["West", "East"]):
        x = s * 1.117
        post = 1.371 * s
        box((post, 0, 1.32), (0.231, 0.259, 2.64), board("9c4a24"), 0.021)
        blocker((post, 0, 1.32), (0.231, 0.259, 2.64))
        for z in [0.239, 2.489]:
            box((post, 0, z), (0.297, 0.311, 0.262), russet, 0.013)
            box((post, 0, z + 0.132), (0.327, 0.336, 0.073), ochre, 0.012)
        ell((post, 0, 2.706), 0.124, russet, n=11, m=6)
        for z in [0.712, 1.541]:
            box((x + 0.131 * s, 0, z), (0.283, 0.121, 0.079), slate, 0.009)
            cyl((x, 0, z), 0.057, 0.096, oxide, n=10)
            cyl((x, 0, z), 0.029, 0.372, brass, n=10)
        with part(key, (x, 0, 1.12)), at((x, 0, 0), scale=(-s, 1, 1)):
            for z in [0.712, 1.541]:
                for t in sides:
                    turned(
                        (0, 0, z + 0.117 * t),
                        [
                            (0.042, -0.054),
                            (0.066, -0.054),
                            (0.067, 0.054),
                            (0.043, 0.054),
                        ],
                        slate,
                        n=11,
                        closed=True,
                    )
                    box((0.238, 0, z + 0.123 * t), (0.417, 0.092, 0.061), slate, 0.009)
                for b in [-1, 1]:
                    box((0.348, b * 0.072, z), (0.379, 0.032, 0.073), slate, 0.007)
                    studs(
                        (0.219, b * 0.094, z),
                        (0.478, b * 0.094, z),
                        3,
                        0.022,
                        b * V(Y),
                        brass,
                    )
            for u in [0.174, 1.029]:
                box(
                    (u, 0, 1.194 + u * 0.12),
                    (0.124, 0.139, 1.404 + u * 0.24),
                    board("a34f24"),
                    0.013,
                )
            for z in [0.607, 1.301, 1.671]:
                box((0.608, 0, z), (0.928, 0.117, 0.114), board("8a381c"), 0.012)
            for j, u in enumerate([0.297 + k * 0.12 for k in range(6)]):
                box((u, 0, 0.971), (0.113, 0.074, 0.593), board(vary("c16b32")), 0.009)
                turned(
                    (u, 0, 1.33),
                    [
                        (0.044, 0),
                        (0.049, 0.079),
                        (0.026, 0.133),
                        (0.035, 0.194),
                        (0.022, 0.241),
                        (0.045, 0.3),
                    ],
                    russet,
                    n=8,
                )
            poly(
                [
                    (0.142, 1.707),
                    (1.071, 1.707),
                    (1.071, 2.144),
                    (0.897, 2.139),
                    (0.799, 2.119),
                    (0.636, 2.017),
                    (0.526, 1.906),
                    (0.447, 1.866),
                    (0.143, 1.834),
                ],
                0,
                0.143,
                board("a3451c"),
                F,
            )
            for b in sides:
                disk((0.927, b * 0.072, 1.949), 0.115, 0.034, brass, n=14)
                disk((0.927, b * 0.095, 1.949), 0.079, 0.025, oxblood, n=10)
                box((1.026, b * 0.077, 1.294), (0.078, 0.028, 0.337), brass, 0.02)
                for z in [1.191, 1.399]:
                    bolt((1.025, b * 0.093, z), 0.012, b * V(Y), slate)
            blocker((0.61, 0, 1.338), (1.001, 0.166, 1.52))
        motion(key, "y", [-96, 96])
    socket("Threshold", O)
    note(
        walk_width=1.986,
        clearance=["West", "East"],
        display_pose={"West": 89, "East": -89},
    )


def pay_dirt():
    edit(
        "Built a timber sluice with staggered iron riffles, a working head gate and a catch pan. The stream can be drained down to the gravel bed. Separate the brass pan with its gold dust to collect the day's work."
    )
    wet = "W56c0c9"
    cedar = board("a35628")
    angle = 0.229
    for y in [-1.091, 1.117]:
        h = 0.873 + y * math.tan(angle)
        box((0, y, h), (1.64, 0.134, 0.151), russet, 0.015)
        for s in sides:
            x = s * 0.611
            box((x, y, h * 0.5), (0.179, 0.173, h), cedar, 0.013)
            blocker((x, y, h * 0.5), (0.181, 0.179, h))
            box((x, y, 0.094), (0.219, 0.224, 0.188), slate, 0.019)
            beam((s * 0.537, y, 0.209), (-s * 0.431, y, h - 0.067), 0.066, cedar, 0.009)
    with at((0, 0, 1.018), (angle, 0, 0)):
        box(O, (1.021, 3.532, 0.133), russet, 0.008)
        for s in sides:
            box((s * 0.548, 0, 0.162), (0.124, 3.57, 0.451), cedar, 0.017)
            for z in [-1.531, -0.179, 1.517]:
                box((s * 0.549, z, 0.11), (0.151, 0.071, 0.379), slate, 0.006)
                for f in [0.011, 0.211]:
                    bolt((s * 0.626, z, f), 0.023, s * V(X), brass)
            box((s * 0.555, 1.032, 0.611), (0.12, 0.094, 0.5), russet, 0.009)
        blocker((0, 0, 0.122), (1.183, 3.527, 0.362))
        for i in range(11):
            y = -1.539 + 0.215 * i
            box((0, y, 0.109), (1.004, 0.039, 0.104), patina, 0.006, (-0.216, 0, 0))
            for j in range(4):
                p = V(((j - 1.5) * 0.205 + spread(-0.046, 0.041), y + 0.121, 0.103))
                ell(
                    p,
                    (0.118, 0.085, spread(0.054, 0.091)),
                    ["Q915028", "Qd58e36", "Qb1947d", "Q867267", "Q6e5346"][
                        (i + j) % 5
                    ],
                    n=7,
                    m=4,
                )
                if (i + j) % 4 == 0:
                    ell(
                        p + V((0.049, 0, 0.061)),
                        (0.049, 0.039, 0.027),
                        "Mffb228",
                        n=6,
                        m=3,
                    )
        box((0, 1.729, 0.137), (1.036, 0.112, 0.483), cedar, 0.013)
        box((0, 1.03, 0.881), (1.241, 0.148, 0.086), slate, 0.011)
        with part("Gate", (0, 1.017, 0.069)):
            box((0, 1.017, 0.294), (0.946, 0.112, 0.442), oxide, 0.017)
            tube(
                [
                    (-0.186, 1.017, 0.464),
                    (-0.186, 1.017, 0.582),
                    (-0.129, 1.017, 0.636),
                    (0.131, 1.017, 0.636),
                    (0.186, 1.017, 0.59),
                    (0.186, 1.017, 0.476),
                ],
                0.029,
                brass,
                n=9,
            )
            for x in [-0.373, 0.373]:
                bolt((x, 0.964, 0.411), 0.032, F, brass)
        motion("Gate", "y", [0, 0.132], "slide")
        source.model.info["motion"]["Gate"]["axis_vector"] = godot(
            V((0, -sin(angle), cos(angle)))
        )
        with part("Pool", (0, 0, 0.136)):
            box((0, 1.378, 0.139), (0.985, 0.596, 0.161), wet, 0.003)
        with part("Jets", (0, 0, 0.128)):
            box((0, -0.423, 0.122), (0.977, 2.66, 0.095), wet, 0.009)
            for j in range(11):
                y = -1.512 + 0.215 * j
                for s in sides:
                    tube(
                        [
                            (
                                s * (0.144 + i * 0.053),
                                y + 0.037 * sin(i),
                                0.171 + 0.017 * sin(i * 1.13 + j),
                            )
                            for i in range(6)
                        ],
                        0.009,
                        "Wc3f8f4",
                        n=5,
                    )
    with reopen("Jets"):
        for i in range(15):
            t = (i - 7) / 7
            tube(
                [
                    (0.421 * t, -1.731, 0.763),
                    (0.417 * t, -1.787, 0.739),
                    (0.362 * t, -1.861, 0.652),
                    (0.297 * t, -1.924, 0.438),
                    (0.239 * t, -1.961, 0.104),
                ],
                [0.039, 0.037, 0.033, 0.027, 0.019],
                wet if i % 3 else "W97dfdc",
                n=6,
            )
        ring((0, -1.961, 0.132), 0.273, 0.018, "Wbde8d1", n=17, k=5)
    with part("Catch", (0, -1.861, 0)):
        turned(
            (0, -1.861, 0),
            [
                (0.334, 0),
                (0.477, 0.139),
                (0.492, 0.198),
                (0.467, 0.203),
                (0.448, 0.157),
                (0.32, 0.042),
            ],
            "Mb26b2e",
            n=24,
        )
        for i in range(24):
            ell(
                rad(2.39996 * i, 0.057 * i**0.5, 0.067) + V((0, -1.861, 0)),
                (0.067, 0.078, 0.036),
                brass if i % 3 else "Mfac03f",
                n=7,
                m=4,
            )
    note(
        water_parts=["Pool", "Jets"],
        clearance=["Gate"],
        display_pose={"Gate": 0.127},
        pan="Catch",
    )
