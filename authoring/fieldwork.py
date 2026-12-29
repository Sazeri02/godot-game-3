"""Produce, dairy and agricultural loads with standard lifting pockets."""

from forms import *
from pantry import farm_box, wicker
from joinery import cloth, cushion, beech, walnut, chestnut

reed = "e7ae41"
straw = "facd69"
stalk = "cb8731"
twine = "984e27"


def skid(w, d, n=8, c="c5874e", label=None):
    """A reusable return pallet. Deck is 14 cm above floor, 101 mm fork datum."""
    for i, x in enumerate(row(3, w * 0.414)):
        box((x, 0, 0.011), (0.119, d, 0.022), board(tone(c, 1.084)), 0.005)
        box((x, 0, 0.093), (0.115, d, 0.025), board(tone(c, 0.937)), 0.004)
        for k, y in enumerate(row(3, d * 0.415)):
            box(
                (x, y, 0.053),
                (0.111, 0.134, 0.068),
                board(tone(c, 0.802 if k % 2 else 0.885)),
                0.005,
            )
        for y in row(n, d / n):
            for t in sides:
                disk((x + 0.031 * t, y, 0.139), 0.007, 0.005, gun, Z, n=7)
    planks((0, 0, 0.121), (w, d, 0.038), board(c), n, False, 0.018)
    socket("ForkEntry", (0, -d * 0.5, 0.061))
    for s in sides:
        socket("Strap_" + ("L" if s < 0 else "R"), (s * w * 0.444, 0, 0.137))
    note(fork_shoes=True, slot_pitch=0.542)
    if label:
        flat_panel((0, -0.415 * d - 0.066, 0.058), 0.096, 0.063, 0.009, 0.01, ivory)
        digits((0, -0.415 * d - 0.073, 0.058), str(label), 0.038, ink)


def rolled_hay():
    with at((0, 0, 0.736), rot=(0, pi / 2, 0)):
        # Slightly compressed around the resting flat.
        def tuft(a, r, z, k):
            r += (
                0.009 * sin(7 * a)
                + 0.007 * cos(9 * a + z * 3)
                + 0.004 * sin(18 * a - z)
            )
            return min(0.69, r * cos(a)), r * sin(a), z + 0.007 * sin(16 * a + z * 0.72)

        turned(
            O,
            [
                (0.413, -0.638),
                (0.615, -0.643),
                (0.677, -0.615),
                (0.693, -0.564),
                (0.702, -0.284),
                (0.692, 0.136),
                (0.703, 0.412),
                (0.693, 0.567),
                (0.671, 0.623),
                (0.576, 0.644),
                (0.391, 0.64),
            ],
            reed,
            64,
            tuft,
            lambda a, r, z, j: mix(
                stalk,
                straw,
                max(
                    0.02,
                    min(1, 0.53 + 0.199 * sin(9 * a) + 0.269 * cos(29 * a + j * 0.27)),
                ),
            ),
        )
        for s in sides:
            with at(scale=(1, 1, s)):
                spiral = []
                for k in range(226):
                    r = 0.023 + 0.002796 * k
                    a = k * 0.241
                    spiral.append((r * cos(a), r * sin(a), 0.636 + 0.006 * sin(3 * a)))
                tube(spiral, 0.017, "ba802a", n=5)
                for j in range(132):
                    a = j * 2.402
                    r = sqrt((j + 0.19) / 132) * 0.644
                    with at(rot=(0, 0, a)):
                        stick(
                            (r, -0.075, 0.636),
                            (r + 0.028 * sin(a * 13), 0.082, 0.669),
                            0.011,
                            straw if j % 3 else stalk,
                            0.002,
                            n=5,
                        )
        for j in range(98):
            a = j * 2.401
            z = 0.077 * sin(j * 13)
            with at(rot=(0, 0, a)):
                tube(
                    [
                        (0.671, 0, -0.627),
                        (0.70, -0.049, z - 0.373),
                        (0.703, 0.026, z + 0.106),
                        (0.69, 0.04, z + 0.413),
                        (0.664, 0.013, 0.63),
                    ],
                    [0.004, 0.012, 0.009, 0.008, 0.005],
                    tone(straw, 0.917 if j % 3 else 1.04),
                    n=5,
                )
        for z in [-0.364, 0.364]:
            for dz in [-0.016, 0.016]:
                tube(
                    [tuft(k * T / 48, 0.706, z + dz, 0) for k in range(48)],
                    0.014,
                    "c07732" if dz > 0 else "f3d68f",
                    n=6,
                    loop=True,
                )
    # Chocks prevent a roll out of the bed.
    for s in sides:
        with at((0, s * 0.449, 0), SIDE):
            poly(
                [
                    (s * 0.121, 0),
                    (-s * 0.126, 0),
                    (s * 0.055, 0.217),
                    (s * 0.123, 0.217),
                ],
                0,
                1.299,
                chestnut,
            )
    for t in sides:
        box((t * 0.512, 0, 0.027), (0.114, 1.044, 0.054), beech, 0.006)
    edit(
        "Rolled the bale into a tight spiral beneath loose stem ends and twin bindings. Lowered it between paired timber chocks so it sits crosswise without balancing on an edge"
    )


def rectangular_bales():
    skid(1.382, 0.942, 6, label=23)
    for i in range(3):
        with at(
            (0.031 * cos(i * 3), 0.041 * sin(i * 7), 0.326 + 0.361 * i),
            rot=(0, 0, 0.09 * sin(4 * i)),
        ):
            c = [straw, reed, "f4be52"][i]
            press(
                O,
                [
                    (-0.185, 1.091, 0.638, 0.137),
                    (-0.151, 1.212, 0.744, 0.126),
                    (-0.068, 1.243, 0.754, 0.09),
                    (0.089, 1.257, 0.763, 0.108),
                    (0.156, 1.208, 0.72, 0.125),
                    (0.186, 1.107, 0.635, 0.102),
                ],
                cloth(c),
                n=5,
            )
            for s in sides:
                for j in range(26):
                    z = -0.109 + 0.0092 * j
                    with at(scale=(1, s, 1)):
                        x0 = 0.022 * cos(j * 5)
                        y = 0.369 + 0.011 * sin(j * 8.83)
                        end = 0.518 + 0.051 * sin(j * 6.05)
                        path = [
                            (-end, y - 0.003, z - 0.017),
                            (-0.357, y + 0.024, z + 0.014),
                            (x0, y + 0.016, z + 0.021 * cos(j * 1.14)),
                            (0.248, y + 0.023, z + 0.017),
                            (0.48, y + 0.011, z),
                            (0.559, y - 0.015, z + 0.023),
                        ]
                        tube(path, 0.008, tone(c, rng().uniform(0.808, 1.094)), n=5)
                for j in range(28):
                    y = rng().uniform(-0.294, 0.291)
                    z = rng().uniform(-0.128, 0.128)
                    stick(
                        (0.607 * s, y, z),
                        (0.654 * s, y + 0.046 * sin(5 * j), z + 0.023),
                        0.013,
                        tone(c, rng().uniform(0.808, 1.129)),
                        0.006,
                        5,
                    )
                for dx in [-0.013, 0.013]:
                    gasket(
                        (0.324 * s + dx, 0, 0),
                        0.378,
                        0.791,
                        0.071,
                        0.013,
                        twine,
                        X,
                        n=5,
                        k=6,
                    )
                ell((s * 0.328, -0.397, 0.027), (0.039, 0.022, 0.022), twine, n=9)
                tube(
                    [
                        (s * 0.327, -0.394, 0.034),
                        (s * 0.359, -0.408, 0.016),
                        (s * 0.371, -0.404, -0.051),
                    ],
                    0.007,
                    twine,
                    6,
                )
    edit(
        "Layered compressed straw with cut ends, tied each course separately and cinched short knots at the side. The stack rides on a slatted pallet with clear fork slots"
    )


def churn(p, i, yaw):
    with at(p, rot=(0, 0, yaw)):
        profile = [
            (0.174, 0),
            (0.21, 0.014),
            (0.215, 0.039),
            (0.21, 0.062),
            (0.21, 0.357),
            (0.206, 0.413),
            (0.196, 0.446),
            (0.134, 0.506),
            (0.127, 0.534),
            (0.129, 0.606),
            (0.168, 0.617),
            (0.173, 0.641),
            (0.119, 0.648),
            (0.104, 0.582),
        ]
        mat0 = "M95b4c7"
        turned(O, profile, mat0, 28)
        for z, r, w, co in [
            (0.031, 0.211, 0.013, gun),
            (0.096, 0.21, 0.009, chrome),
            (0.397, 0.209, 0.009, chrome),
            (0.547, 0.131, 0.015, gun),
            (0.629, 0.171, 0.009, steel),
        ]:
            ring((0, 0, z), r, w, co, n=24, k=6)
        for s in sides:
            with at((s * 0.184, 0, 0.447)):
                disk(O, 0.039, 0.058, steel, X)
                disk((s * 0.03, 0, 0), 0.022, 0.032, brass, X)
                tube(
                    [
                        (s * 0.027, -0.016, 0),
                        (s * 0.037, -0.064, -0.01),
                        (s * 0.033, -0.073, -0.088),
                        (s * 0.033, -0.048, -0.103),
                        (s * 0.033, 0.048, -0.103),
                        (s * 0.033, 0.074, -0.086),
                        (s * 0.037, 0.062, -0.01),
                        (s * 0.024, 0.009, 0),
                    ],
                    0.012,
                    gun,
                    n=7,
                )
                cyl((s * 0.033, 0, -0.101), 0.017, 0.083, steel, Y, n=10)
        # A dairy seal with a milk drop over the churn number.
        with at((0, -0.203, 0.304)):
            ell(O, (0.116, 0.015, 0.116), gloss("30658c"), n=20, m=8)
            ring((0, -0.011, 0), 0.091, 0.006, ivory, F, n=22, k=5)
            digits((0, -0.017, -0.039), "%02d" % i, 0.044, ivory)
            poly(
                [
                    (-0.028, 0.029),
                    (-0.026, 0.046),
                    (0, 0.078),
                    (0.025, 0.049),
                    (0.028, 0.028),
                    (0.012, 0.012),
                    (-0.012, 0.012),
                ],
                0.017,
                0.007,
                ivory,
                F,
            )
        k = "Lid_%02d" % i
        with part(k, (0, 0, 0.649)):
            cyl((0, 0, 0.658), 0.169, 0.035, steel, b=0.009, n=24)
            cyl((0, 0, 0.673), 0.142, 0.013, "M7a93a7", n=24)
            tube(
                [
                    (-0.063, 0, 0.678),
                    (-0.061, 0, 0.722),
                    (-0.03, 0, 0.74),
                    (0.034, 0, 0.74),
                    (0.062, 0, 0.724),
                    (0.064, 0, 0.678),
                ],
                0.014,
                chrome,
                n=8,
            )
            cyl((0, 0, 0.741), 0.019, 0.072, gun, X, n=10)
        motion(k, "y", [0, 0.167], "slide")


def milk():
    skid(1.498, 1.127, 9, label=6)
    for s in sides:
        for t in sides:
            box((0.691 * s, 0.492 * t, 0.246), (0.066, 0.066, 0.25), walnut, 0.008)
            for z in [0.211, 0.305]:
                bolt((0.729 * s, 0.492 * t, z), 0.014, X, brass)
                bolt((0.684 * s, 0.563 * t, z), 0.014, Y, brass)
        for z in [0.198, 0.304]:
            box((0, 0.537 * s, z), (1.473, 0.042, 0.064), beech, 0.006)
            box((0.721 * s, 0, z), (0.045, 1.063, 0.074), chestnut, 0.006)
        for k, x in enumerate(row(3, 0.475)):
            churn(
                (x, s * 0.253, 0.14),
                k + (1 if s < 0 else 4),
                (0.0 if s < 0 else P) + 0.066 * sin(k * 7 + s),
            )
    note(carrier=1, restraint=123)
    edit(
        "Fit six numbered churns into a low braced dairy skid. Rolled the rims, hinged side grips down and made each lid lift out with its own handle. Sized the load for the pickup, net and both fork sets"
    )


def egg_case():
    pulp = "9fb89d"
    for x in [-0.552, 0.552]:
        box((x, 0, 0.478), (0.053, 0.932, 0.915), chestnut, 0.009)
        for s in sides:
            box((x, 0.439 * s, 0.477), (0.086, 0.084, 0.954), beech, 0.008)
            for z in [0.061, 0.343, 0.633, 0.902]:
                bolt((x, 0.485 * s, z), 0.015, Y, gun)
    for z in [0.046, 0.34, 0.634]:
        box((0, 0, z), (1.139, 0.906, 0.048), beech, 0.007)
        for s in sides:
            box((0, s * 0.426, z + 0.044), (1.134, 0.042, 0.067), beech, 0.006)
            for x in [-0.386, 0.386]:
                disk((x, s * 0.45, z + 0.041), 0.016, 0.008, gun, n=9)
    spots = []
    for j in range(3):
        k = "Tray_%d" % (j + 1)
        z0 = [0.0675, 0.3615, 0.6555][j]
        t = [pulp, "c89367", "c2ac77"][j]
        with part(k, (0, 0, z0)), at((0, 0, z0)):
            # Individual nests of recycled pulp, raised separators between eggs.
            flat_panel((0, 0, 0.026), 1.012, 0.798, 0.046, 0.031, t, Z, n=3)
            gasket((0, 0, 0.061), 1.01, 0.776, 0.029, 0.012, t, Z, n=2, k=5)
            for x in row(4, 0.197):
                for y in row(3, 0.196):
                    cyl((x, y, 0.079), 0.047, 0.109, t, n=7, r2=0.03)
            for h, x in enumerate(row(5, 0.198)):
                for m, y in enumerate(row(4, 0.195)):
                    lathe(
                        (x, y, 0.038),
                        [
                            (0.059, 0),
                            (0.094, 0.036),
                            (0.096, 0.048),
                            (0.081, 0.049),
                            (0.057, 0.019),
                        ],
                        t,
                        10,
                    )
                    with at(
                        (x, y, 0.049),
                        (0.035 * cos(h + m), 0.053 * sin(h + j), 0.24 * j),
                    ):
                        turned(
                            O,
                            [
                                (0.021, 0),
                                (0.061, 0.023),
                                (0.079, 0.063),
                                (0.076, 0.108),
                                (0.054, 0.162),
                                (0.032, 0.185),
                                (0.013, 0.192),
                            ],
                            (
                                rng().choice([ivory, "dd9758", "ffdfb3", "fff6db"])
                                if j == 1
                                else rng().choice(["fff4dd", "fbe8cc", "ffe8c8"])
                            ),
                            10,
                        )
        spots.append(k)
        if j == 2:
            motion(k, "y", [0, 0.376], "slide")
    for s in sides:
        with at((0, 0.465 * s, 0.384), rot=(0, 0, pi if s > 0 else 0)):
            flat_panel(O, 0.35, 0.109, 0.044, 0.019, ivory)
            ell((-0.097, -0.026, 0), (0.027, 0.008, 0.039), clay, n=10)
            digits((0.05, -0.028, 0), "60", 0.083, pine)
    note(stack_order=spots[::-1], clearance=["Tray_3"])
    edit(
        "Nested sixty eggs in modeled pulp wells. Separated the three trays with solid boards and exposed the upper tray for lifting. The egg label carries the actual count"
    )


def bee(p, a):
    with at(p, rot=(0, 0, a)):
        ell(O, (0.057, 0.033, 0.037), gold, n=12, m=7)
        for x in [-0.026, 0.014]:
            with at((x, 0, 0), scale=(1, 1, 1.056)):
                ring(O, 0.029, 0.007, choc, X, n=11, k=5)
        ell((0.048, 0, 0.008), 0.03, choc, n=10)
        for s in sides:
            ell(
                (-0.013, s * 0.034, 0.044),
                (0.038, 0.018, 0.019),
                "Gdef6ff",
                rot=(0.41 * s, 0.469, -0.572 * s),
                n=10,
                m=5,
            )


def hive():
    for x in row(2, 0.618):
        box((x, 0, 0.076), (0.109, 0.81, 0.148), chestnut, 0.012)
    box((0, -0.056, 0.157), (0.862, 0.913, 0.065), beech, 0.011)
    box((0, 0, 0.225), (0.771, 0.713, 0.1), walnut, 0.005)
    for j in range(4):
        z = 0.348 + j * 0.221
        with at((0, 0, z)):
            c = [board("eaae3c"), board("ffde7b"), board("6f9e83"), board("fff0c7")][j]
            box(O, (0.81, 0.742, 0.222), c, 0.006)
            for s in sides:
                for t in sides:
                    for k in range(4):
                        box(
                            (
                                s * (0.379 - 0.012 * (k % 2)),
                                t * (0.345 + 0.009 * (k % 2)),
                                0.05 * (k - 1.5),
                            ),
                            (0.063, 0.047, 0.046),
                            tone(c, 0.833),
                            0.004,
                        )
                flat_panel((0.406 * s, 0, 0.019), 0.083, 0.26, 0.012, 0.041, walnut, X)
                box((0.42 * s, 0, 0.067), (0.072, 0.287, 0.039), tone(c, 0.857), 0.01)
                if j == 0:
                    box((0, s * 0.374, -0.031), (0.426, 0.017, 0.061), ink, 0.005)
                else:
                    flat_panel(
                        (0, 0.37 * s, 0.019), 0.276, 0.067, 0.021, 0.029, tone(c, 0.738)
                    )
                    box((0, s * 0.391, 0.052), (0.32, 0.063, 0.024), c, 0.006)
    with part("Roof", (0, 0, 1.129)), at((0, 0, 0.018)):
        box((0, 0, 1.146), (0.947, 0.865, 0.072), board("f1e0bc"), 0.007)
        poly(
            [(-0.442, 1.179), (0.442, 1.179), (0, 1.387)], 0, 0.791, board("f1dfbc"), F
        )
        for s in sides:
            with at((s * 0.259, 0, 1.279), rot=(0, s * 0.438, 0)):
                box(O, (0.588, 0.993, 0.068), board("9c3931"), 0.014)
                for j, y in enumerate(row(8, 0.124)):
                    box(
                        (0, y, 0.036),
                        (0.576, 0.114, 0.037),
                        board("b94b34" if j % 3 else "ce5938"),
                        0.009,
                    )
            disk((0, s * 0.396, 1.248), 0.046, 0.023, walnut)
            ring((0, s * 0.41, 1.248), 0.046, 0.006, brass, F, n=12, k=5)
        box((0, 0, 1.431), (0.076, 0.998, 0.064), copper, 0.017)
    motion("Roof", "y", [0, 0.306], "slide")
    note(clearance=["Roof"])
    for x in row(8, 0.079):
        box((x, 0, 1.117), (0.072, 0.692, 0.019), beech, 0.004)
    flat_panel((0, -0.402, 0.787), 0.304, 0.144, 0.037, 0.04, board("784226"))
    for x, z in [(-0.058, 0.026), (0.058, 0.026), (0, -0.021)]:
        ring((x, -0.426, 0.787 + z), 0.035, 0.008, gold, F, n=6, k=5)
    box((0, -0.417, 0.262), (0.533, 0.218, 0.032), beech, 0.007)
    for i, x in enumerate([-0.151, 0.116]):
        bee((x, -0.419, 0.312), 0.563 + i * 1.141)
    edit(
        "Finger-jointed four honey supers with recessed grips. The seamed gable roof lifts to reveal eight frame tops. Set a pair of bees on the entrance landing and added a comb sign"
    )


def gourd(p, r, c, rot=None):
    with at(p, rot, r):
        section = [
            (0.182, 0.018),
            (0.353, 0),
            (0.541, 0.038),
            (0.757, 0.146),
            (0.939, 0.397),
            (1, 0.679),
            (0.979, 0.989),
            (0.897, 1.214),
            (0.733, 1.426),
            (0.519, 1.504),
            (0.287, 1.477),
            (0.174, 1.411),
            (0.068, 1.301),
        ]

        def ribs(a, s, z, j):
            phi = a + 0.029 * sin(z * 4) + 0.015 * sin(4 * a)
            v = 0.5 + 0.5 * cos(11 * phi)
            u = s * (
                0.992 - 0.103 * v**2 + 0.038 * sin(3 * a - 1.4) + 0.019 * sin(a * 5)
            )
            return (
                u * cos(a),
                u * sin(a),
                z * (1 - 0.037 * v**2 + 0.032 * cos(a * 3 - 0.8)),
            )

        turned(
            O,
            section,
            gloss(c),
            88,
            ribs,
            lambda a, s, z, j: mix(
                "ae380d",
                c,
                max(
                    0,
                    min(
                        0.99,
                        0.834
                        - 0.524
                        * max(
                            0, cos(11 * (a + 0.029 * sin(z * 4) + 0.014 * sin(4 * a)))
                        )
                        ** 4
                        + 0.12 * z
                        + 0.133 * sin(a * 3),
                    ),
                ),
            ),
        )
        stem = [
            (0.017, -0.011, 1.281),
            (0.024, 0, 1.431),
            (0.067, 0.023, 1.664),
            (0.235, 0.016, 1.792),
            (0.272, 0.028, 1.814),
        ]
        tube(stem, [0.146, 0.111, 0.083, 0.067, 0.071], board("656231"), n=9)
        for k in range(6):
            a = T * k / 6
            tube(
                [
                    (0.255 * cos(a), 0.255 * sin(a), 1.466),
                    (0.106 * cos(a), 0.106 * sin(a), 1.391),
                    (0.079 * cos(a) + 0.056, 0.076 * sin(a), 1.608),
                ],
                [0.024, 0.029, 0.017],
                pine,
                6,
            )
        path = [(0.061, 0.017, 1.494), (-0.116, 0.142, 1.629)]
        for i in range(17):
            a = i * 0.433
            h = 0.176 - i * 0.0083
            path.append(
                (-0.306 + h * cos(a), 0.112 + 0.026 * sin(i / 2), 1.621 + h * sin(a))
            )
        tube(path, 0.017, "75954f", n=7)
        for t, s in [(0.032, 1), (0.596, -1)]:
            with at((0.024, 0.041, 1.584), rot=(-0.177, 0.0, t + 1.23 * s)):
                lobe(O, (0.464, 0.62, 0.489), leaf, curve=-0.173, fold=0.181)
                curl(
                    [
                        (0, 0.0, 0),
                        (0.024, 0.277, -0.043),
                        (0.006, 0.494, -0.113),
                        (0.022, 0.604, -0.077),
                    ],
                    0.013,
                    "9ab14d",
                    8,
                )


def pumpkin():
    gourd(O, 0.686, "f87c1c")
    with at((0.102, -0.636, 0.552), rot=(-0.018, 0.04, 0.145)):
        marine = "28529a"
        for s in sides:
            with at((0.048 * s, 0.013, -0.122), rot=(0, -s * 0.196, 0)):
                poly(
                    [
                        (-0.041, 0.092),
                        (-0.041, -0.154),
                        (0, -0.102),
                        (0.048, -0.177),
                        (0.048, 0.092),
                    ],
                    0.001,
                    0.018,
                    cloth(marine),
                    F,
                )
        for j in range(18):
            with at(rot=(0, j * T / 18, 0)):
                ell(
                    (0, -0.014, 0.111),
                    (0.027, 0.026, 0.059),
                    cloth("346ec2" if j % 2 else marine),
                    (0.057, 0.126, 0.1),
                    n=8,
                    m=5,
                )
        disk((0, -0.014, 0), 0.104, 0.068, gloss(marine), n=24)
        ring((0, -0.049, 0), 0.081, 0.008, gilt, F, n=24, k=5)
        digits((0, -0.051, -0.002), "1", 0.102, ivory)
    note(presentation_yaw=180)
    edit(
        "Sculpted eleven uneven ribs as one continuous pumpkin and twisted a ridged stem into the crown. Two folded leaves, a curled tendril and a pleated first-place rosette give the load a distinct front"
    )


def orchard_apple(p, r, a, c, leaves=True):
    with at(p, a, r):

        def skin0(t, w, z, j):
            w *= 1 + 0.031 * cos(5 * t)
            return w * cos(t), w * sin(t), z + 0.046 * abs(z) * cos(5 * t)

        low = mix(c, "a0351c", 0.21)
        high = mix(c, "ffcf60", 0.497)
        turned(
            O,
            [
                (0.14, -0.649),
                (0.393, -0.796),
                (0.682, -0.661),
                (0.936, -0.221),
                (0.988, 0.268),
                (0.846, 0.671),
                (0.531, 0.807),
                (0.309, 0.771),
                (0.085, 0.566),
            ],
            gloss(c),
            11,
            skin0,
            lambda t, w, z, j: mix(
                low,
                high,
                max(
                    0,
                    cos(t * 0.0 + z) * (0.33 + 0.35 * cos(t - 0.47))
                    + 0.188 * sin(t * 6),
                ),
            ),
        )
        stick((0, 0, 0.518), (0.16, 0, 1.161), 0.081, bark, 0.054, n=6)
        if leaves:
            lobe(
                (0.095, 0, 0.883),
                (0.556, 1.051, 0.612),
                leaf,
                (0.249, -0.72, -0.432),
                n=4,
            )


def bushels():
    skid(1.489, 1.361, 8, label=35)
    for i, (x, y, a, top, c) in enumerate(
        [
            (-0.374, 0.309, -0.64, 0.573, "a0c341"),
            (0.374, 0.309, 0.685, 0.52, "ebb350"),
            (0, -0.327, -0.06, 0.489, "cc2a26"),
        ]
    ):
        with at((x, y, 0.14), rot=(0, 0, a)):
            cyl((0, 0, 0.025), 0.268, 0.053, beech, n=18)
            cyl(
                (0, 0, (top - 0.05) * 0.5),
                0.238,
                top - 0.068,
                board("ad6c32"),
                n=18,
                r2=0.311,
            )
            for j in range(18):
                with at(rot=(0, 0, j * T / 18)):
                    with at((0, -0.267, 0), rot=(0.133, 0, 0)):
                        poly(
                            [(-0.045, 0), (0.045, 0), (0.06, top), (-0.06, top)],
                            0,
                            0.023,
                            board(
                                rng().choice(["dc9959", "e0ac6d", "d99b5b", "e8b775"])
                            ),
                            F,
                        )
                    for z in [0.064, top - 0.043]:
                        disk((0, -0.29 - z * 0.135, z), 0.007, 0.01, gun, Y, n=6)
            for z in [0.061, 0.22, top - 0.046]:
                r = 0.288 + 0.134 * z
                lathe(
                    O,
                    [
                        (r - 0.009, z - 0.023),
                        (r, z - 0.023),
                        (r + 0.006, z + 0.024),
                        (r - 0.004, z + 0.024),
                    ],
                    board("a36136"),
                    18,
                    closed=True,
                )
            for s in sides:
                with at((s * (0.286 + 0.128 * top), 0, top - 0.076)):
                    for t in sides:
                        disk((-0.013 * s, t * 0.085, 0), 0.016, 0.047, gun, X, n=8)
                    tube(
                        [
                            (0, -0.085, 0),
                            (s * 0.033, -0.084, 0.043),
                            (s * 0.038, -0.068, 0.089),
                            (s * 0.038, 0.068, 0.089),
                            (s * 0.033, 0.084, 0.043),
                            (0, 0.085, 0),
                        ],
                        0.008,
                        gun,
                        6,
                    )
                    cyl((s * 0.038, 0, 0.088), 0.017, 0.12, chestnut, Y, n=10)
            flat_panel((0, -0.329, 0.249), 0.211, 0.139, 0.024, 0.014, ivory, n=2)
            ell((-0.054, -0.341, 0.247), (0.032, 0.007, 0.031), c, n=9)
            lobe(
                (-0.05, -0.341, 0.27),
                (0.021, 0.043, 0.011),
                pine,
                (1.04, -0.18, -0.781),
                n=3,
            )
            digits((0.037, -0.344, 0.246), str(12 + i * 2), 0.065, pine)
            for layer, (n, R, z, r) in enumerate(
                [
                    (9, 0.231, top - 0.021, 0.088),
                    (5, 0.127, top + 0.089, 0.094),
                    (1, 0, top + 0.205, 0.099),
                ]
            ):
                for j in range(n):
                    t = j * T / n + layer * 1.138 + i * 0.91
                    orchard_apple(
                        (R * cos(t), R * sin(t), z + 0.017 * cos(t * 4)),
                        r * rng().uniform(0.969, 1.06),
                        (
                            rng().uniform(-0.52, 0.52),
                            rng().uniform(-0.449, 0.42),
                            t + 1.21,
                        ),
                        tone(c, rng().uniform(0.88, 1.042)),
                        layer > 0 and j % 2 == 0,
                    )
    edit(
        "Packed three orchard varieties into individually tapered bushels. Built the dimpled fruit, blush, twigs and curled leaves, crimped wire grips and price tabs, and seated the bushels on a fork pallet"
    )


def gathered(p, rot, c, pattern, h):
    with at(p, rot, (0.286, 0.256, h)):

        def wrinkle(a, r, z, k):
            q = 0.027 + 0.041 * abs(2 * z - 1) + 0.074 * (z > 0.641)
            dr = q * (
                0.62 * cos(6 * a + 3 * z)
                + 0.36 * sin(10 * a - 4 * z)
                + 0.58 * cos(3 * a + 0.79)
            )
            return (
                r * (1 + dr) * cos(a) + 0.124 * z * z,
                r * (1 + dr) * sin(a),
                z + 0.018 * sin(3 * a + 1.91) * z,
            )

        turned(
            O,
            [
                (0.697, 0),
                (0.934, 0.034),
                (1.043, 0.145),
                (1.044, 0.397),
                (0.926, 0.598),
                (0.808, 0.689),
                (0.72, 0.75),
                (0.386, 0.807),
                (0.211, 0.853),
                (0.39, 0.931),
                (0.505, 0.965),
                (0.484, 0.99),
                (0.421, 0.98),
                (0.27, 0.912),
            ],
            cloth(c),
            32,
            wrinkle,
            lambda a, r, z, k: (
                tone(c, 0.721 + 0.239 * cos(6 * a + 3 * z))
                if k > 7
                else tone(c, 0.963 + 0.049 * sin(10 * a - 4 * z))
            ),
        )
        for t in [0, pi]:
            with at(rot=(0, 0, t)):
                for angle in [-0.097, 0, 0.086]:
                    tube(
                        [
                            wrinkle(angle, r, z, 0)
                            for r, z in [
                                (0.827, 0.026),
                                (1.043, 0.145),
                                (1.044, 0.397),
                                (0.926, 0.598),
                                (0.808, 0.689),
                                (0.72, 0.75),
                                (0.386, 0.807),
                                (0.211, 0.853),
                            ]
                        ],
                        0.023,
                        pattern,
                        n=5,
                    )
        with at((0.09, 0, 0.852)):
            for z in [-0.008, 0.008]:
                ring((0, 0, z), 0.247, 0.031, pattern, n=16, k=5)
            tube(
                [(0, -0.24, 0), (0.34, -0.43, -0.111), (0.368, -0.706, -0.164)],
                0.035,
                pattern,
                n=6,
            )

        def patch(a, z):
            radius = 1.046 - 0.121 * max(0, z - 0.397) / 0.201
            x, y, Z0 = wrinkle(a - pi / 2, radius, z, 0)
            return x, y - 0.005, Z0

        pts = [-0.62, -0.585, -0.483, -0.26, -0.16, 0, 0.12, 0.25, 0.43, 0.53, 0.616]
        surface(
            [
                [patch(t, z) for t in pts]
                for z in [0.202, 0.26, 0.296, 0.397, 0.493, 0.571, 0.62]
            ],
            pattern,
        )
        for z in (0.231, 0.593):
            tube([patch(t, z) for t in pts], 0.017, ivory, n=5)
        for t in [-0.225, 0.134]:
            tube([patch(t, z) for z in [0.25, 0.42, 0.539]], 0.017, cream, 5)
            for k in range(4):
                for s in sides:
                    x, y, z = patch(t + 0.065 * s, 0.362 + 0.046 * k)
                    ell(
                        (x, y - 0.044, z),
                        (0.067, 0.042, 0.03),
                        ivory,
                        (0, -s * 0.628, 0),
                        n=6,
                        m=4,
                    )


def seeds():
    skid(1.318, 1.113, 7, label=11)
    for i, (x, y, yaw) in enumerate(
        [
            (-0.307, -0.257, -0.22),
            (0.298, -0.254, 0.227),
            (-0.301, 0.267, -2.574),
            (0.297, 0.267, 2.676),
        ]
    ):
        gathered(
            (x, y, 0.14),
            (0, 0, yaw),
            ["deb177", "edd6a6", "d3aa74", "ead3a3"][i],
            [pine, "9f3928", "996039", pine][i],
            0.868 + 0.063 * (i % 3),
        )
    edit(
        "Pulled crimped mouths above corded necks, gathered the canvas over uneven fill and curved two-colour wheat prints around the bulge. Bound the seams in the lot colour and placed four independent sack shapes on runners"
    )


def cheese_press():
    # A free turning screw rides in a brass bush over the sliding follower.
    for s in sides:
        box((s * 0.419, 0, 0.072), (0.143, 0.797, 0.144), chestnut, 0.021)
        box((s * 0.419, 0, 0.612), (0.124, 0.156, 1.16), beech, 0.014)
        for k in [0.243, 0.949]:
            box((s * 0.419, 0, k), (0.136, 0.173, 0.064), iron, 0.008)
            bolt((s * 0.419, -0.09, k), 0.02, Y, brass)
        for t in sides:
            beam(
                (s * 0.419, 0.3 * t, 0.083),
                (s * 0.419, 0, 0.427),
                0.08,
                chestnut,
                0.009,
            )
            bolt((s * 0.419, 0.279 * t, 0.147), 0.023, Z, iron)
    with at((0, 0, 1.076)):
        cutout(
            list(rim(1.008, 0.206, 0.019)), [oval(0, 0, 0.069, n=24)], 0.126, chestnut
        )
    for s in sides:
        bolt((s * 0.419, -0.103, 1.076), 0.031, Y, iron)
        bolt((s * 0.419, 0, 1.202), 0.025, Z, iron)
    lathe(
        (0, 0, 1.076),
        [
            (0.06, -0.091),
            (0.086, -0.092),
            (0.086, -0.063),
            (0.075, -0.049),
            (0.075, 0.064),
            (0.082, 0.068),
            (0.082, 0.095),
            (0.056, 0.095),
        ],
        brass,
        24,
        closed=True,
    )
    planks((0, 0, 0.136), (0.918, 0.671, 0.08), chestnut, 7, True, 0.003)
    with at((0, 0, 0.174)):
        turned(
            O,
            [
                (0.297, 0),
                (0.347, 0.018),
                (0.352, 0.047),
                (0.341, 0.061),
                (0.32, 0.033),
                (0.267, 0.029),
            ],
            steel,
            32,
        )
        cyl((0, 0, 0.182), 0.27, 0.31, gloss("ffd170"), n=26, b=0.025)
        for j in range(19):
            with at(rot=(0, 0, j * T / 19)):
                box((0, -0.271, 0.171), (0.081, 0.03, 0.303), beech, 0.006)
        for z in [0.063, 0.279]:
            lathe(
                O,
                [
                    (0.281, z - 0.022),
                    (0.293, z - 0.019),
                    (0.293, z + 0.02),
                    (0.281, z + 0.02),
                ],
                copper,
                n=22,
                closed=True,
            )
            for x in [-0.03, 0.023]:
                disk((x, -0.291, z), 0.009, 0.01, brass, n=7)
        poly(
            [(-0.043, -0.27), (-0.038, -0.453), (0.035, -0.453), (0.047, -0.27)],
            0.028,
            0.015,
            steel,
        )
        for s in sides:
            box((0.037 * s, -0.363, 0.039), (0.009, 0.181, 0.032), chrome, 0.003)
    with at((0, -0.503, 0)):
        lathe(
            O,
            [(0.072, 0), (0.092, 0.008), (0.117, 0.152), (0.103, 0.157), (0.08, 0.02)],
            "M718694",
        )
        ring((0, 0, 0.15), 0.114, 0.008, chrome, n=18, k=6)
        cyl((0, 0, 0.054), 0.087, 0.043, gloss("ecd283"))
        arc((0, 0, 0.124), 0.121, 0.006, gun, 0, pi, F, 16, 6)
        for s in sides:
            disk((s * 0.115, 0, 0.125), 0.016, 0.025, steel, X)
    with part("Follower", (0, 0, 0.516)):
        turned(
            O,
            [
                (0.238, 0.5115),
                (0.264, 0.519),
                (0.273, 0.544),
                (0.268, 0.587),
                (0.212, 0.605),
            ],
            beech,
            28,
        )
        cyl((0, 0, 0.606), 0.122, 0.037, iron, n=16)
        for a in range(6):
            bolt(
                (0.095 * cos(a * T / 6), 0.095 * sin(a * T / 6), 0.626), 0.012, Z, brass
            )
        with part("Spindle", (0, 0, 0.625)):
            cyl((0, 0, 1.002), 0.036, 0.754, gun, n=16)
            tube(
                [
                    (
                        0.037 * cos(t * T / 15),
                        0.037 * sin(t * T / 15),
                        0.669 + 0.037 * t / 15,
                    )
                    for t in range(271)
                ],
                0.011,
                steel,
                n=6,
            )
            cyl((0, 0, 0.648), 0.059, 0.046, brass)
            turned(
                O,
                [(0.04, 1.349), (0.061, 1.366), (0.063, 1.442), (0.039, 1.462)],
                iron,
                16,
            )
            for s in sides:
                with at((0, 0, 1.406), rot=(0, s * pi / 2, 0)):
                    turned(
                        O,
                        [
                            (0.023, 0.011),
                            (0.024, 0.132),
                            (0.033, 0.234),
                            (0.038, 0.304),
                            (0.034, 0.358),
                            (0.043, 0.365),
                            (0.043, 0.396),
                            (0.031, 0.407),
                        ],
                        chestnut,
                        16,
                    )
                    cyl((0, 0, 0.361), 0.041, 0.023, brass)
    motion("Follower", "y", [0, 0.209], "slide")
    motion("Spindle", "y")
    note(
        clearance=["Follower", "Spindle"],
        drive_ratios={"Follower": {"Spindle": 360 / 0.037}},
    )
    edit(
        "Turned a 37 mm pitch screw through a bored crosshead and coupled its rotation to the press travel. Overhauled the slatted mold, drip tray and little whey pail with a wire bail"
    )


def rails():
    # Stack fifteen pointed stakes like cordwood. Arrange the bands around
    # the three corners of the bundle, with paired battens underneath.
    for k in range(5):
        for j, x in enumerate(row(5 - k, 0.225)):
            with at(
                (x, 0.042 * sin(2.77 * j + k * 0.65), 0.188 + k * 0.195),
                rot=(pi / 2, 0, 0),
            ):
                c = rng().choice(["9f5831", "ba7641", "92522a", "ad6b35", "c78046"])
                turned(
                    O,
                    [
                        (0.1, -1.284),
                        (0.111, -1.273),
                        (0.113, -1.003),
                        (0.11, 0.084),
                        (0.114, 0.927),
                        (0.111, 1.053),
                    ],
                    board(c),
                    12,
                    lambda a, r, z, b: (
                        (r + 0.002 * sin(3 * a + b)) * cos(a),
                        r * sin(a),
                        z + 0.003 * cos(7 * a),
                    ),
                )
                lathe(
                    O,
                    [(0.112, 1.032), (0.108, 1.091), (0.053, 1.251), (0.009, 1.339)],
                    beech,
                    7,
                    flat=True,
                )
                disk((0, 0, -1.284), 0.097, 0.014, board("e5a661"), Z, n=12)
                ring((0.011, 0.009, -1.291), 0.055, 0.003, board(c), n=12, k=4)
                tube(
                    [
                        (-0.092, 0, -1.291),
                        (-0.041, 0.017, -1.294),
                        (-0.02, 0.011, -1.294),
                    ],
                    0.004,
                    bark,
                    n=5,
                )
                for a in [1.893, 4.269, 5.311]:
                    with at(rot=(0, 0, a + j * 0.821)):
                        tube(
                            [
                                (0.11, 0, -0.98),
                                (0.113, 0.016, -0.817),
                                (0.112, 0.01, -0.34),
                                (0.11, 0.013, -0.184),
                            ],
                            [0.004, 0.011, 0.008, 0.004],
                            board(tone(c, 0.78)),
                            5,
                        )
    for y in [-0.727, 0.727]:
        box((0, y, 0.039), (1.147, 0.118, 0.078), chestnut, 0.008)

        def wrap(pt, a, b):
            x, z = pt
            return [
                (x + 0.122 * cos(t), y, z + 0.122 * sin(t))
                for t in [a + (b - a) * j / 6 for j in range(7)]
            ]

        path = (
            wrap((0.45, 0.188), -pi / 2, pi / 6)
            + wrap((0, 0.968), pi / 6, 5 * pi / 6)
            + wrap((-0.45, 0.188), 5 * pi / 6, 1.5 * pi)
        )
        strip(path + [path[0]], 0.059, 0.012, cloth("354a59"), Y)
        for s in sides:
            with at((s * 0.344, y, 0.624), rot=(0, s * pi / 3, 0)):
                box(O, (0.155, 0.092, 0.026), gun, 0.008)
                for x in [-0.044, 0.047]:
                    box((x, 0, 0.016), (0.018, 0.086, 0.012), chrome, 0.003)
    edit(
        "Stacked fifteen stripped poles in a triangular bundle. Exposed faceted points and cracked end grain, marked planes of bark and routed two stitched bands through metal tensioners over oak bearers"
    )


def layer_hen(p, rot):
    with at(p, rot):
        ell((0, 0.07, 0.197), (0.151, 0.216, 0.142), ivory, (0.093, 0, 0), n=15)
        turned(
            (0, -0.111, 0.149),
            [(0.08, 0), (0.118, 0.089), (0.084, 0.171), (0.073, 0.23), (0.044, 0.261)],
            ivory,
            n=16,
        )
        ell((0, -0.126, 0.387), (0.091, 0.092, 0.096), white, n=14)
        for s in sides:
            ell((0.065 * s, -0.184, 0.399), (0.019, 0.019, 0.022), eye, n=9)
            ell((0.065 * s, -0.201, 0.405), 0.006, white, n=6)
            ell(
                (0.126 * s, 0.064, 0.206),
                (0.044, 0.149, 0.087),
                "e8bc71",
                (0.376, 0.018, 0.039),
                n=12,
            )
            stick((0.052 * s, 0.049, 0), (0.052 * s, 0.041, 0.119), 0.015, orange, n=8)
            for dx in [-0.029, 0, 0.029]:
                stick(
                    (0.052 * s, 0.046, 0.009),
                    (0.052 * s + dx, -0.031, 0.007),
                    0.009,
                    orange,
                    0.006,
                    n=5,
                )
            ell((0.019 * s, -0.189, 0.335), (0.02, 0.026, 0.041), red, n=10)
        cyl((0, -0.246, 0.372), 0.037, 0.082, orange, F, n=5, r2=0.005)
        for i in range(3):
            ell(
                (0, -0.169 + 0.046 * i, 0.477 + 0.016 * (1 - i)),
                (0.027, 0.039, 0.047),
                red,
                n=10,
            )
        for x in [-0.046, 0, 0.046]:
            lobe(
                (x, 0.18, 0.205),
                (0.109, 0.234, 0.125),
                walnut if x else chestnut,
                (0.762, 0.196, -x * 6),
                curve=0.109,
            )


def coop():
    redwood = board("bd4834")
    trim = board("ffe7b8")
    for s in sides:
        for t in sides:
            box((s * 0.517, t * 0.541, 0.713), (0.103, 0.093, 1.426), beech, 0.008)
            box((s * 0.517, t * 0.541, 0.071), (0.113, 0.103, 0.119), gun, 0.009)
        box((0, s * 0.516, 0.336), (1.162, 0.107, 0.121), chestnut, 0.014)
    planks((0, 0, 0.418), (1.165, 1.233, 0.057), beech, 10, False, 0.004)
    # Open hatch and windows framed in tongue and groove.
    for row_id in range(9):
        z = 0.503 + row_id * 0.109
        c = board(tone(redwood, 0.958 + 0.063 * sin(row_id * 23.51)))
        box((0, 0.587, z), (1.098, 0.058, 0.108), c, 0.004)
        if row_id > 6:
            box((0, -0.587, z), (1.098, 0.059, 0.109), c, 0.005)
        else:
            for s in sides:
                box((s * 0.399, -0.587, z), (0.303, 0.059, 0.109), c, 0.004)
        for s in sides:
            if row_id not in (2, 3, 4, 5):
                box((s * 0.546, 0, z), (0.055, 1.153, 0.109), c, 0.005)
            else:
                for t in sides:
                    box((s * 0.546, 0.426 * t, z), (0.055, 0.309, 0.109), c, 0.005)
    for s in sides:
        for t in sides:
            box((s * 0.559, t * 0.582, 0.938), (0.079, 0.103, 1.087), trim, 0.005)
            box((s * 0.557, t * 0.286, 0.898), (0.101, 0.05, 0.437), trim, 0.006)
        for z in [0.672, 1.113]:
            box((s * 0.561, 0, z), (0.121, 0.629, 0.062), trim, 0.006)
        for y in [-0.198, 0.198]:
            cyl((s * 0.539, y, 0.879), 0.009, 0.396, gun, n=8)
        poly(
            [
                (-0.574, 1.397),
                (0.574, 1.397),
                (0.574, 1.501),
                (0, 1.86),
                (-0.574, 1.501),
            ],
            s * 0.583,
            0.073,
            redwood,
            F,
        )
        for z, w in [(1.489, 0.323), (1.548, 0.26), (1.607, 0.166)]:
            flat_panel((0, 0.621 * s, z), w, 0.033, 0.012, 0.014, walnut, Y)
        for k in range(6):
            x = 0.051 + 0.107 * k
            z = 1.858 - 0.601 * x
            with at((s * x, 0, z), rot=(0, s * 0.541, 0)):
                box(
                    O,
                    (0.142, 1.508, 0.057),
                    board(tone("41525c", 1.051 if k % 2 else 0.946)),
                    0.007,
                )
                box((0.058 * s, 0, 0.034), (0.017, 1.513, 0.025), gun, 0.005)
        for t in sides:
            beam(
                (0, 0.736 * t, 1.875), (0.669 * s, 0.736 * t, 1.465), 0.081, trim, 0.007
            )
    cyl((0, 0, 1.893), 0.042, 1.538, "M447478", Y, n=10)
    for s in sides:
        box((s * 0.329, -0.638, 0.84), (0.093, 0.069, 0.792), trim, 0.007)
        for z in [0.542, 1.111]:
            bolt((s * 0.325, -0.676, z), 0.018, Y, gun)
        box((s * 0.324, -0.699, 0.435), (0.083, 0.141, 0.053), iron, 0.007)
        cyl((s * 0.328, -0.751, 0.445), 0.032, 0.095, gun, X)
        box((s * 0.491, 0, 0.365), (0.071, 1.10, 0.061), chestnut, 0.007)
    box((0, -0.632, 1.264), (0.771, 0.076, 0.085), trim, 0.008)
    with part("Ramp", (0, -0.751, 0.445)), at((0, -0.751, 0.445)):
        planks((0, 0, 0.373), (0.508, 0.043, 0.736), board("277d77"), 4, True, 0.003)
        for i in range(7):
            box((0, 0.039, 0.069 + 0.102 * i), (0.494, 0.042, 0.037), beech, 0.006)
        for z in [0.073, 0.682]:
            box((0, -0.034, z), (0.516, 0.034, 0.066), board("235c5b"), 0.008)
            for x in [-0.211, 0.211]:
                disk((x, -0.052, z), 0.011, 0.007, brass, Y, n=8)
        beam(
            (-0.207, -0.036, 0.097),
            (0.219, -0.036, 0.669),
            0.043,
            board("235c5b"),
            0.005,
        )
        cyl(O, 0.034, 0.541, gun, X)
        cyl(O, 0.013, 0.559, chrome, X)
        for x in [-0.181, 0.181]:
            box((x, -0.055, 0.065), (0.039, 0.029, 0.155), iron, 0.008)
            bolt((x, -0.071, 0.127), 0.012, Y, brass)
    motion("Ramp", "x", [0, 123.24])
    # Nest box at the back. Board returns come under the painted lid.
    for s in sides:
        box((0.394 * s, 0.735, 0.653), (0.044, 0.347, 0.414), chestnut, 0.006)
        box((0.373 * s, 0.89, 0.644), (0.049, 0.047, 0.41), trim, 0.004)
        beam((0.297 * s, 0.587, 0.324), (0.297 * s, 0.828, 0.524), 0.074, beech, 0.008)
    box((0, 0.736, 0.514), (0.804, 0.373, 0.071), beech, 0.006)
    box((0, 0.872, 0.675), (0.771, 0.046, 0.294), redwood, 0.009)
    box((0, 0.769, 0.866), (0.876, 0.411, 0.048), board("386e69"), 0.009, (-0.16, 0, 0))
    box((0, 0.909, 0.629), (0.199, 0.033, 0.059), iron, 0.005)
    for x in [-0.244, 0.23]:
        box((x, 0, 0.543), (0.328, 0.461, 0.197), beech, 0.013)
        layer_hen((x * 1.32, 0, 0.64), (0, 0, 1.44 if x > 0 else -1.416))
    note(clearance=["Ramp"])
    edit(
        "Reframed the poultry house with open barred windows, vented gables and a rear nest box. Set a hen on each perch. The teal hatch folds down into a cleated ramp"
    )


def wool():
    skid(1.373, 1.097, 7, label=43)
    for k in range(3):
        with at(
            (0.008 * sin(13 * k), 0, 0.357 + 0.409 * k),
            rot=(0, 0, 0.027 * sin(3.37 * k)),
        ):
            col = rng().choice(["efe0cb", "f6e6cc", "f1dfc7"])

            def form(z, w, d, r, t):
                return [
                    (
                        x * (1 + t * 0.046 * cos(11 * y)),
                        y * (1 - t * 0.057 * cos(15 * x)),
                        z * (1 + t * 0.083 * sin(7 * x + 6 * y)),
                    )
                    for x, y in rim(w, d, r, 6)
                ]

            skin(
                [
                    form(*q)
                    for q in [
                        (-0.219, 0.983, 0.79, 0.178, 0.1),
                        (-0.173, 1.193, 0.871, 0.136, 0.4),
                        (-0.113, 1.217, 0.906, 0.135, 1),
                        (0.099, 1.212, 0.894, 0.141, 1),
                        (0.188, 1.154, 0.883, 0.162, 0.3),
                        (0.22, 0.916, 0.779, 0.179, 0),
                    ]
                ],
                cloth("d6bc94"),
            )
            for s in sides:
                for j in range(13):
                    x = 0.084 * (j - 6)
                    y = 0.403 + 0.019 * cos(14 * j + k)
                    for z in [-0.079, 0.071]:
                        ell(
                            (x, y * s, z + 0.015 * sin(j * 1.52)),
                            (0.099, 0.089, 0.103 + 0.017 * sin(j * 7.45)),
                            cloth(tone(col, rng().uniform(0.947, 1.047))),
                            (0.25 * cos(j + k), 0.051 * j, 0.108),
                            n=8,
                            m=5,
                            q=0.9,
                        )
                for j in range(9):
                    y = 0.085 * (j - 4)
                    ell(
                        (s * (0.55 + 0.037 * sin(j * 34.14)), y, 0.013),
                        (0.09, 0.101, 0.164),
                        cloth(col),
                        (0.252 * cos(j * 4 + k), 0.138, 0),
                        n=9,
                        m=6,
                        q=0.88,
                    )
            for j in range(4):
                p = 0.217 * (j - 1.5)
                tube(
                    [
                        (
                            x,
                            0.143 * sin(6 * x) + p,
                            0.223 - 0.135 * max(0, abs(x) - 0.39),
                        )
                        for x in row(14, 0.09)
                    ],
                    0.014,
                    cloth(col),
                    6,
                )
            if k == 2:
                for j in range(36):
                    x = 0.183 * (j % 6 - 2.5)
                    y = 0.127 * (j // 6 - 2.5)
                    ell(
                        (x, y, 0.174),
                        (0.118, 0.117, rng().uniform(0.065, 0.088)),
                        cloth(tone(col, rng().uniform(0.979, 1.044))),
                        n=9,
                        m=5,
                        q=0.83,
                    )
    for s in sides:
        with at((0.451 * s, 0, 0.759)):
            path = [(0, y, z) for z, y in rim(1.32, 1.01, 0.179, 6)]
            strip(path + [path[0]], 0.064, 0.017, cloth("427c86"))
            for edge in [-0.023, 0.023]:
                tube([(edge, y, z) for x, y, z in path], 0.004, cream, 5, loop=True)
            box((0, -0.506, -0.058), (0.086, 0.037, 0.139), brass, 0.006)
            box((0, -0.529, -0.057), (0.053, 0.028, 0.073), gun, 0.005)
            box((0, -0.544, -0.062), (0.058, 0.011, 0.016), chrome, 0.004)
            strip(
                [(0, -0.536, -0.092), (0.019, -0.549, -0.187), (0.057, -0.601, -0.232)],
                0.046,
                0.014,
                cloth(teal),
            )
    with at((-0.388, -0.558, 0.827), rot=(0, 0.17, 0)):
        flat_panel(O, 0.194, 0.119, 0.011, 0.012, ivory, n=2)
        disk((-0.068, 0, 0), 0.011, 0.022, brass, Y, n=8)
        tube(
            [(-0.042, 0.049, 0.031), (-0.081, -0.007, 0), (-0.075, 0.059, -0.031)],
            0.005,
            bark,
            5,
        )
        digits((0.023, -0.01, 0), "48", 0.079, pine)
    edit(
        "Rumpled individual fleece locks along the seams of three canvas bales. Tensioned two woven straps into brass cams and threaded a stock ticket into one loose end"
    )
