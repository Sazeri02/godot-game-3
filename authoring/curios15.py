"""Prize cargo. Preserve the characters, moving parts and exact loadouts."""

from fracture15 import *
from crystal15 import glass_chips
from vault import jewel


def junk_magnet():
    magnet = Original(
        314,
        "Magnet dislodged from cradle",
        "Dropped the horseshoe magnet out of its timber cradle. The skillet and teaspoon have stayed stuck to their respective poles. A loose end of orange webbing lies beside a bent shackle",
    )
    with at((-0.212, 0.806, 0)):
        magnet.take(skip=[0, 9, 10, 14, 15])

        def relax(v):
            return (
                v.x - 0.161 * soften((v.z - 0.277) / 0.418),
                v.y,
                v.z - 0.337 * soften((v.z - 0.277) / 0.434),
            )

        magnet.take("Harness", bend=relax)
    with loose(
        "Magnet",
        (0.061, -0.493),
        (-1.353, -0.062, -0.804),
        origin=(0, 0, 0.912),
        kind="settle",
    ):
        magnet.take(pick=[0, 9, 10, 14, 15])
        magnet.take(["Skillet", "Spoon"])
    with loose("Shackle", (0.744, 0.351), (-1.533, 0.084, 0.57), kind="bounce"):
        arc(O, 0.088, 0.014, gun, 0.041, 4.741)
        stick((0.088, 0, 0), (0.054, -0.084, 0), 0.017, chrome, n=7)
        cyl((0.055, -0.018, 0), 0.031, 0.017, steel, n=9)
    screws((-0.637, -0.702), 0.514, 8)


def potion_puddle():
    lab = Original(
        321,
        "Two vessels broken",
        "Split the measured necks of flasks two and three and knocked both stoppers free. Separate berry and lime spills run between the feet of the numbered rack, with turquoise reagent still sealed in flask one",
    )
    with at((-0.116, 0.293, 0)):
        lab.take(skip=[*range(40, 47), *range(48, 54), *range(56, 63), *range(64, 70)])
        for j, k in enumerate([40, 56]):
            x = 0.441 * j
            cut = plane((0.397 - 0.636 * j, -0.186, 1), 0.466 - 0.121 * j, "H92dded")
            lab.take(pick=[k], cut=invert(cut))
            for a in (-0.135, 0.143):
                hairline(
                    [
                        (x + a, -0.061, 0.241),
                        (x + a * 0.863, -0.109, 0.211),
                        (x + a * 0.815, -0.083, 0.101),
                    ],
                    "W6abcc9",
                    0.005,
                )
    for j, (k, p, r) in enumerate(
        [(48, (-0.003, -0.611), -1.089), (64, (0.784, -0.409), 0.473)]
    ):
        lab.drop("Stopper" + str(j), p, (-1.558, -0.046, r), pick=[k], kind="roll")
        stem = 40 + 16 * j
        cut = plane((0.397 - 0.636 * j, -0.186, 1), 0.466 - 0.121 * j, "H92dded")
        lab.drop(
            "Neck" + str(j),
            (-0.619 + 0.986 * j, -0.339 - 0.045 * j),
            (-1.393, 0.15, -1.092 - 0.868 * j),
            pick=[stem, *range(k + 1, k + 6)],
            center=(0.441 * j, 0, 0.713),
            cut=cut,
        )
    pool(
        "Berry",
        (-0.189, -0.378),
        0.588,
        0.321,
        "Jb33972",
        0.016,
        0.229,
        63,
        8,
        "Jec8bbc",
    )
    pool(
        "Lime", (0.598, -0.194), 0.391, 0.397, "J8dbd3f", 0.021, 0.612, 16, 7, "Jd7ec83"
    )
    glass_chips((0.043, -0.176), 1.137, 0.757, 29, 0.073, 96)
    crumbs((0.473, -0.178), 0.352, 0.256, "Jd0ee61", 13, 0.025, 82)


def cracked_core():
    gyro = Original(
        322,
        "Containment ring broken",
        "Lost the upper segment of the blue gimbal. A skewed brass spindle holds the glowing nucleus over the gauge while arcing energy picks out both fresh cuts",
    )
    cut = plane((0.261, 0.177, 1), 1.176, chrome)
    with at((-0.106, 0.234, 0)):
        gyro.take()
        gyro.take("Gimbal", cut=invert(cut), skip=[6])
        for s in sides:
            cyl((0.581 * s, 0, 0.907), 0.039, 0.182, chrome, X, n=9)
        p = V((0, 0, 0.907))
        rotation = mat((0.183, -0.321, 0.566))
        with at(p, rotation), at(-p):
            gyro.take(["Rotor", "Heart"])
        # The torn free upper spindle is still held by the bent lower one.
        a = gyro.center("Gimbal", [3])
        b = p + rotation @ (gyro.center("Rotor", [1]) - p)
        stick(a, b, 0.024, chrome, n=12)
        ell(b, 0.036, brass, n=12)
        for s in sides:
            tube(
                [
                    (s * 0.177, 0, 0.955),
                    (s * 0.227, -0.067, 1.027),
                    (s * 0.185, -0.087, 1.176),
                    (s * 0.244, -0.079, 1.142),
                    (s * 0.29, -0.046, 1.302),
                ],
                0.009,
                "D8cfbff",
                n=6,
            )
    gyro.drop(
        "Segment",
        (0.103, -0.531),
        (-1.356, 0.017, -0.182),
        "Gimbal",
        center=(0, -0.081, 1.24),
        cut=cut,
    )
    fragments(
        (0.098, -0.364, 0), 0.686, 0.375, 13, [gun, brass, "314e60"], 0.046, 0.02, 83
    )


def fluted_column_fall():
    post = Original(
        327,
        "Column cracked",
        "Cut through the tapered flutes on a skew plane and toppled the Ionic capital onto its scroll. Marble chips trace the fall across a snapped shaft and a square stepped base",
    )
    cut = plane((-0.403, 0.167, 1), 1.053, "d2bda3")
    with at((-1.184, 0.514, 0)):
        post.take(cut=invert(cut))
    post.drop(
        "Capital",
        (0.343, -0.167),
        (-1.384, -0.063, -1.827),
        center=(0, 0, 2.39),
        cut=cut,
        kind="settle",
    )
    fragments(
        (-0.382, -0.406, 0),
        1.887,
        0.873,
        37,
        ["dbcab6", "f1e4d0", "d2bda3"],
        0.174,
        0.149,
        26,
    )
    crumbs((-0.951, -0.184), 1.092, 0.906, ["f1e4d0", "d9c8af"], 24, 0.061, 84)


def windmill_tangle():
    mill = Original(
        329,
        "Windmill blade snapped",
        "Broke an outer sail across its ladder rungs, twisted the other three about the axle and lowered the detached rotor in front of the standing trestle",
    )
    cut = plane((0.828, -0.423, 1), 4.695, board("e4a964"))
    with at((-0.611, 2.229, 0)):
        mill.take()
    with loose(
        "Hub",
        (-0.061, -0.894),
        (-1.426, 0.055, -0.169),
        origin=(0, 0, 3.367),
        kind="settle",
    ):
        mill.take("Sails", range(1, 6))
        cyl((0, 0.055, 3.367), 0.104, 0.179, steel, Y, n=12)
        mill.take("Sails", [0], cut=plane((0, -1, 0), -0.083, steel))
        mill.take("Sails", range(6, 48), cut=invert(cut))
        for j in range(3):
            p = V((0, -0.015, 3.367))
            with at(p, (0, (0.051, -0.063, 0.229)[j], 0)), at(-p):
                mill.take("Sails", range(48 + j * 42, 90 + j * 42))
    mill.drop(
        "Axle",
        (-1.107, 0.596),
        (0.021, 0.047, -0.619),
        "Sails",
        [0],
        cut=plane((0, 1, 0), 0.083, steel),
        kind="roll",
    )
    mill.drop(
        "Panel",
        (2.107, 0.969),
        (-1.492, 0.121, -0.913),
        "Sails",
        range(6, 48),
        center=(1.362, 0, 4.828),
        cut=cut,
    )
    fragments(
        (1.654, 0.291, 0),
        1.57,
        1.13,
        21,
        [board("a75b30"), board(honey)],
        0.172,
        0.061,
        42,
    )
    screws((0.09, -0.982), 0.822, 6)


def broken_harp():
    harp = Original(
        341,
        "Dropped soundboard",
        "Separated the carved brass forepillar at the foot. Six early strings have broken and curl toward their tuning pins. The gold filigree, curved neck and pedal mechanism remain on the fallen harp",
    )
    cut = plane((0.118, 0.346, 1), 0.614, brass)
    threads = [71 + i * 3 for i in (0, 2, 4, 5, 8, 11)]
    with loose(
        "Harp",
        (-0.184, 0.014),
        (-1.473, 0.006, -1.106),
        origin=(0, 0, 0.988),
        kind="settle",
    ):
        harp.take(skip=[*range(27, 45), *threads])
        harp.take(pick=range(27, 45), cut=invert(cut))
        for j, k in enumerate(threads):
            v = harp.vertices("Hull", [k])
            p = max(v, key=lambda p: p.z)
            q = min(v, key=lambda p: p.z)
            color = harp.parts["Hull"].shells[k][4]
            curl(
                [
                    p,
                    p + V((0.012, -0.03, -0.079)),
                    p + V((0.017, -0.072, -0.413)),
                    p + V((-0.057, -0.119, -0.647)),
                    p + V((-0.217, -0.112, -0.632)),
                ],
                0.004,
                color,
                n=5,
            )
            stick(q, q + V((0.08, -0.022, 0.249 + 0.03 * j)), 0.004, color, n=6)
    harp.drop(
        "Pillar",
        (0.498, -0.914),
        (-1.611, 0.092, -1.328),
        pick=range(27, 45),
        center=(0.569, 0, 1.165),
        cut=cut,
        kind="roll",
    )
    fragments(
        (0.409, -0.773, 0), 0.89, 0.493, 18, [board("884133"), brass], 0.073, 0.027, 39
    )
    screws((0.264, -0.753), 0.491, 5, brass)


def payday():
    chest = Original(
        343,
        "Chest opened on impact",
        "Sprung the curved lid on its original brass hinge. Doubloons and cut stones from the left stack have spilled across the ground in small groups, with a snapped latch among the coins",
    )
    with at((-0.172, 0.337, 0)):
        chest.take(skip=[*range(60, 116), 575])
        p = V((0, 0.439, 0.569))
        with part("Lid", p), at(p, (-1.771, 0, 0)), at(-p):
            chest.take("Lid")
        role("Lid", "hinge")
    chest.drop(
        "Lock", (0.116, -0.311), (-1.49, 0.17, -1.235), pick=[575], kind="bounce"
    )
    indices = []
    for k in range(60, 116):
        verts = chest.vertices("Hull", [k])
        if max(v.x for v in verts) - min(v.x for v in verts) > 0.088:
            indices.append(k)
    rd = Random(345)
    for j, k in enumerate(indices):
        a = -0.173 - (j + 0.42) * 2.679 / len(indices)
        r = rd.uniform(0.381, 1.051)
        x = -0.153 + cos(a) * r
        y = -0.039 + 0.731 * sin(a) * r
        chest.drop(
            "Coin" + str(j), (x, y), (0.074, 0.126, j * 0.529), pick=[k], kind="bounce"
        )
    for j, (x, y, c) in enumerate(
        [
            (-0.216, -0.544, "Jd11b4a"),
            (0.473, -0.303, "J0d98a3"),
            (-0.523, -0.221, "J328657"),
            (0.141, -0.709, "Jf8bb2a"),
        ]
    ):
        with loose("Gem" + str(j), (x, y), (0.987, 0.141, 1.292 * j), kind="roll"):
            jewel(O, 0.081, c)


def loose_head_helper():
    bot = Original(
        352,
        "Head pulled off mount",
        "Unplugged the courier robot at the neck and tipped the body onto its mailbag. The same capped face now shows two fault marks beside a bent aerial. Three wires hang from the coupling",
    )
    with loose(
        "Body",
        (-0.389, 0.147),
        (-0.705, -0.141, -0.37),
        origin=(0, 0, 0.467),
        kind="settle",
    ):
        bot.take()
        bot.take(["Arm_L", "Arm_R"])
        for j, c in enumerate([red, ink, brass]):
            x = 0.065 * (j - 1)
            curl(
                [
                    (x, 0, 0.907),
                    (x + 0.022, 0.005, 0.996),
                    (x + 0.031, -0.028 * j, 1.081),
                    (x + 0.047, -0.137 * j, 1.117 - 0.031 * j),
                ],
                0.012,
                c,
                n=7,
            )
    with loose(
        "Head",
        (0.693, -0.123),
        (-0.53, 0.314, -0.234),
        origin=(0, 0, 1.231),
        kind="roll",
    ):
        bot.take("Head", skip=[3, 4, 9, 10, 15, 21, 22])
        for x in sides:
            for s in sides:
                p = V((0.151 * x - 0.061, -0.373, 1.241 + 0.06 * s))
                q = V((0.151 * x + 0.061, -0.373, 1.241 - 0.06 * s))
                stick(p, q, 0.019, "D8ce7fc", n=9)
                ell(p, 0.019, "D8ce7fc", n=7)
                ell(q, 0.019, "D8ce7fc", n=7)
        box((0, -0.364, 1.144), (0.123, 0.019, 0.017), "Ab1f5ac", 0.006)
        tube(
            [(0.226, 0.15, 1.568), (0.246, 0.15, 1.661), (0.463, 0.154, 1.704)],
            0.017,
            chrome,
            n=7,
        )
        ell((0.459, 0.153, 1.703), 0.046, "e75933", n=10)
    with loose("Coupling", (0.297, -0.641), (0.083, 0.091, 0.164), kind="bounce"):
        ring(O, 0.079, 0.017, gun, n=16, k=7)
        for x, y in circle(5):
            cyl((x * 0.079, y * 0.079, 0.019), 0.011, 0.018, brass, n=8)
    screws((0.094, -0.529), 0.437, 8)


def egg_escape():
    egg = Original(
        361,
        "Hatchling emerged",
        "Raised the same little green hatchling through the jagged purple seam. Both hands and antennae clear the shell. The upper half sits on its side with a dark plum lining and a glowing cut edge",
    )
    with at((-0.412, 0.159, 0)):
        egg.take()
        ell((0, 0, 0.786), (0.541, 0.541, 0.197), "69b090", n=21, m=9)
        with part("Hatchling", (0, 0, 0.998)), at((0, -0.021, 0.352)):
            egg.take("Cap", range(20))
            ell((0, 0, 0.769), (0.327, 0.308, 0.339), "74bda1", n=17, m=11)
            for s in sides:
                ell(
                    (s * 0.182, -0.23, 0.713),
                    (0.128, 0.181, 0.098),
                    "6eb494",
                    (0, 0.169 * s, -0.173 * s),
                    n=10,
                )
        role("Hatchling", "peek")
        motion("Hatchling", "y", [-18, 19])
    with loose(
        "Crown",
        (0.691, -0.159),
        (-1.166, 0.167, 0.219),
        origin=egg.center("Cap", range(20, 40)),
        kind="roll",
    ):
        egg.take("Cap", range(20, 40))
        # The intact shell hides its hollow interior. Continue from the
        # inner rim toward the pole, winding toward the viewer inside.
        edge = egg.vertices("Cap", [24])[:48]
        rings = [edge]
        for j in range(1, 8):
            ring_points = []
            for i, p in enumerate(edge):
                t = j / 7
                z = p.z + (1.855 - p.z) * t
                h = z - 0.226
                radius = (
                    0.553
                    * (1 - 0.124 * (h - 0.921))
                    * sqrt(1 - ((h - 0.924) / 0.751) ** 2)
                    - 0.052
                )
                angle = T * i / 48
                ring_points.append((cos(angle) * radius, sin(angle) * radius, z))
            rings.append(ring_points)
        skin(rings[::-1], "43325f", cap=False)
        mesh(rings[-1], [tuple(range(47, -1, -1))], "43325f")
    fragments(
        (0.164, -0.158, 0),
        1.147,
        0.737,
        21,
        ["66428a", "9e5fb1", "b86cc3"],
        0.077,
        0.04,
        56,
    )


def duck_deflated():
    duck = Original(
        370,
        "Losing air",
        "Pinched the admiral’s belly into creases, sagged the bill and squashed the sailor cap against the forehead. The stopper came out of the rear valve and the vinyl has gathered around the opening",
    )

    def crumple(v):
        x, y, z = v
        q = soften((0.811 + y) / 1.839)
        f = soften((0.784 - z) / 0.714)
        h = 0.68 - 0.467 * q
        ridge = 0.071 * sin(17 * y + 2 * x) * sin(6 * x) * soften(z / 0.243)
        return (
            x * (1 + 0.133 * f - 0.029 * q) + 0.091 * z,
            y * (1 + 0.051 * f) - 0.166 * z - 0.18 * q,
            z * h + ridge,
        )

    with loose("Vinyl", (-0.229, 0.167), (-0.047, 0.087, 0.421), kind="settle"):
        duck.take(skip=[52, 53], bend=crumple)
        p = V(crumple(V((0, 1.498, 0.528))))
        ring(p, 0.086, 0.014, "d5922d", Y, n=16, k=6)
        cyl(p, 0.069, 0.023, ink, Y, n=12)
        for j in range(4):
            a = j * 1.37
            q = p + V((0.226 * cos(a), -0.114, 0.112 * sin(a)))
            stick(p, q, 0.026, "Jefa524", 0.009, n=7)
    duck.drop(
        "Stopper", (1.161, -0.243), (-1.097, -0.719, 0.412), pick=[52, 53], kind="roll"
    )
    crumbs((0.989, -0.27), 0.612, 0.529, ["W70cadd", "Wafe4ed"], 14, 0.043, 73)


def bowling_runaway():
    rack = Original(
        374,
        "Blue case split",
        "Pulled the front boards clear of their brass ends and preserved the bowling stamp. Five balls sit on the slats, nine have rolled clear and every grip retains its three drilled holes",
    )
    with at((-0.228, 0.46, 0)):
        rack.take(skip=[10, 12, *range(30, 38)])
    rack.drop(
        "Labelled",
        (-0.625, -0.555),
        (-1.508, 0.075, -0.316),
        pick=[10, 12, *range(30, 38)],
    )
    keys = [k for k in rack.parts if k.startswith("Ball_")]
    inside = [
        (-0.386, 0),
        (-0.401, 0.408),
        (0.003, 0.394),
        (0.409, 0.407),
        (0.224, -0.008),
    ]
    outside = [
        (-1.23, -0.052),
        (-1.316, -0.801),
        (0.338, -0.621),
        (0.829, -0.326),
        (0.844, 0.248),
        (1.408, -0.218),
        (0.673, -1.089),
        (-0.153, -1.137),
        (-0.876, -1.276),
    ]
    for j, (key, (x, y)) in enumerate(zip(keys, inside + outside)):
        rack.drop(
            key,
            (x - 0.228, y + 0.46) if j < 5 else (x, y),
            (0.517 * sin(j), 0.574 * cos(j), 0.778 * j),
            key,
            height=0.100 if j < 5 else 0,
            kind="roll",
        )
    fragments(
        (0.179, -0.477, 0),
        1.27,
        0.527,
        16,
        [board("2a637c"), board("bb8354")],
        0.083,
        0.031,
        17,
    )


def grounded_rocket():
    rocket = Original(
        386,
        "Cargo stage off cradle",
        "Kept the numbered stage, nozzle cluster and four striped fins together. The red nose has sheared at its steel clamp. A ribbed bulkhead and severed cables now show inside the front opening",
    )
    with loose(
        "Stage",
        (0.006, 0.269),
        (0.089, -0.378, -0.989),
        origin=(0, 0.616, 1.474),
        kind="settle",
    ):
        rocket.take(skip=[1, 10])
        p = V((0, -2.391, 1.474))
        cyl(p, 0.921, 0.057, gun, Y, n=28)
        ring(p, 0.839, 0.071, chrome, Y, n=28, k=6)
        for x, z in circle(10):
            v = p + V((0.669 * x, -0.043, 0.669 * z))
            cyl(v, 0.066, 0.037, brass, Y, n=6)
        cyl(p, 0.318, 0.124, steel, Y, n=18)
        for j, c in enumerate([red, gun, "J246185"]):
            x = 0.216 * (j - 1)
            curl(
                [
                    (x, -2.457, 1.474),
                    (x + 0.043, -2.623, 1.39),
                    (x + 0.239, -2.874, 1.141),
                    (x + 0.331, -2.944, 1.228),
                ],
                0.043,
                c,
                n=7,
            )
    rocket.drop(
        "Nose",
        (-0.129, -2.526),
        (-0.537, 0.174, 0.399),
        pick=[1, 10],
        center=(0, -2.863, 1.474),
        kind="roll",
    )
    rocket.drop(
        "Timber",
        (-2.41, 1.656),
        (0.044, 0.034, -0.314),
        "Cradle",
        pick=range(21),
        center=(0, -1.817, 0.624),
    )
    fragments(
        (-1.38, -1.827, 0),
        2.071,
        1.413,
        32,
        ["Jce3b31", gun, chrome, board(honey)],
        0.176,
        0.105,
        65,
    )
    screws((-1.012, -2.066), 0.861, 13)
