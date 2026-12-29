"""Workshop hand tools, dimensioned for the pegboard rack and the bench."""

from forms import *

shop_red = "c53f32"
ox_red = "8e2c24"
engine_blue = "36546f"
steelblue = "M587487"
toolyellow = "e6a033"
drop = "Mb8c4ce"
oil = "M333844"
cast = "M577180"
hickory = board("cea26a")


def thread(p, r, turns, pitch, c=steel, axis=Z, depth=None):
    with at(p, axes(axis)):
        tube(
            [
                (r * cos(j * T / 11), r * sin(j * T / 11), j * pitch / 11)
                for j in range(turns * 11 + 1)
            ],
            depth or pitch * 0.235,
            c,
            n=5,
        )


def wrench_body(size=19, light=False, closed=False):
    profile = [
        (-0.012, -0.051),
        (-0.03, -0.038),
        (-0.044, -0.021),
        (-0.048, 0.002),
        (-0.044, 0.024),
        (-0.033, 0.04),
        (-0.027, 0.04),
        (-0.023, 0.035),
        (-0.023, -0.004),
        (-0.018, -0.012),
        (-0.01, -0.016),
        (0.01, -0.016),
        (0.019, -0.012),
        (0.023, -0.006),
        (0.023, 0.035),
        (0.028, 0.04),
        (0.035, 0.039),
        (0.047, 0.013),
        (0.046, -0.009),
        (0.04, -0.024),
        (0.028, -0.036),
        (0.014, -0.049),
    ]
    flat_panel((0, 0, 0.193), 0.037, 0.286, 0.017, 0.016, drop, n=3)
    for sign in sides:
        flat_panel(
            (0, sign * 0.0086, 0.191), 0.022, 0.186, 0.00092, 0.0105, "M7d94a3", n=3
        )
        if not light:
            with at((0, sign * 0.0093, 0.196), (0, P / 2, P if sign > 0 else 0)):
                digits(O, str(size), 0.014, chrome, r=0.07)
                for t in sides:
                    flat_panel(
                        (0.046 * t, 0, 0), 0.045, 0.002, 0.0006, 0.0009, steel, n=2
                    )
    for i, s in enumerate((-1, 1)):
        with at(
            (0, 0, 0.193 + s * 0.136),
            (0, 0.199 if s > 0 else -0.252, 0),
            (0.843 if i == 0 else 1, 1, s),
        ):
            if closed and not i:
                with at(rot=(P / 2, 0, 0)):
                    cutout(
                        oval(0, 0, 0.036, n=16), [oval(0, 0, 0.021, n=6)], 0.025, chrome
                    )
            else:
                poly(profile, 0, 0.022, chrome, F)
                for y in sides:
                    poly(
                        [
                            (-0.01, -0.046),
                            (0.009, -0.046),
                            (0.028, -0.026),
                            (0.024, -0.021),
                            (-0.023, -0.021),
                            (-0.026, -0.027),
                        ],
                        y * 0.011,
                        0.001,
                        drop,
                        F,
                    )
                if not light:
                    for xx in sides:
                        box(
                            (xx * 0.023, 0, 0.013),
                            (0.0014, 0.023, 0.032),
                            steel,
                            0.0004,
                        )


def double_open():
    edit(
        "Drew a drop-forged shank with opposing offset mouths, milled flats and a recessed size mark. The pegboard rack uses the same jaw profile."
    )
    wrench_body(24)
    socket("Grip", (0, 0, 0.19))
    socket("Jaw", (0, 0, 0.335))


def claw_body():
    # Elliptical hickory haft widens to seat the wedged head.
    with at(scale=(1, 0.807, 1)):
        turned(
            O,
            [
                (0.023, 0.001),
                (0.028, 0.005),
                (0.031, 0.015),
                (0.028, 0.07),
                (0.024, 0.119),
                (0.021, 0.236),
                (0.023, 0.288),
                (0.026, 0.329),
                (0.019, 0.397),
            ],
            hickory,
            13,
            lambda a, r, z, j: (
                r * cos(a) - 0.016 * (0.98 - z / 0.397) ** 2,
                r * sin(a),
                z,
            ),
        )
        turned(
            O,
            [
                (0.031, 0.02),
                (0.033, 0.025),
                (0.0317, 0.055),
                (0.0308, 0.077),
                (0.028, 0.108),
                (0.027, 0.116),
            ],
            shop_red,
            13,
            lambda a, r, z, j: (
                r * cos(a) - 0.016 * (0.98 - z / 0.397) ** 2,
                r * sin(a),
                z,
            ),
        )
    box((0, 0, 0.36), (0.104, 0.069, 0.085), "M586271", 0.014, k=2)
    lathe(
        (0.042, 0, 0.362),
        [
            (0.033, 0),
            (0.029, 0.011),
            (0.021, 0.033),
            (0.022, 0.046),
            (0.036, 0.051),
            (0.038, 0.069),
            (0.035, 0.073),
        ],
        gun,
        18,
        X,
    )
    disk((0.116, 0, 0.362), 0.033, 0.004, chrome, X, n=17)
    ell((0, 0, 0.403), (0.028, 0.017, 0.004), hickory, n=12, m=6)
    box((0.002, 0.001, 0.406), (0.038, 0.0037, 0.005), steel, 0.001, (0, 0, -0.22))
    for side in sides:
        with at(scale=(1, side, 1)):
            # Follow the back of the claw to a sharpened, forked tip.
            path = [
                (-0.027, 0.396, 0.052, 0, 0.032),
                (-0.064, 0.403, 0.044, 0, 0.033),
                (-0.102, 0.395, 0.035, 0.002, 0.035),
                (-0.141, 0.37, 0.024, 0.005, 0.037),
                (-0.167, 0.332, 0.01, 0.011, 0.04),
                (-0.174, 0.313, 0.003, 0.016, 0.037),
            ]
            skin(
                [
                    [(x, a, z - h), (x, a, z), (x, b, z), (x, b, z - h)]
                    for x, z, h, a, b in path
                ],
                gun,
                flat=True,
            )
    for s in sides:
        flat_panel((0, s * 0.034, 0.363), 0.06, 0.028, 0.004, 0.011, iron)
        if s < 0:
            digits((0, -0.0364, 0.363), "16", 0.016, steel)


def claw_hammer():
    edit(
        "Curved the hickory handle through a wedged eye and tapered two split claws to the nail notch. The crowned striking face and end grip read from either side."
    )
    claw_body()
    socket("Grip", (-0.01, 0, 0.117))
    socket("Face", (0.118, 0, 0.362))


def turn_driver(c=shop_red, short=0, ph=False):
    z = 0.153 - short
    cyl((0, 0, 0.5 * z + 0.007), 0.0087, z - 0.01, steel, b=0.001, n=12)
    if not ph:
        press(
            O,
            [
                (0, 0.024, 0.003, 0.0007),
                (0.012, 0.026, 0.007, 0.001),
                (0.032, 0.0163, 0.0163, 0.008),
            ],
            chrome,
            n=2,
        )
    else:
        for k in (0, P / 2):
            with at(rot=(0, 0, k)):
                press(
                    O,
                    [
                        (0, 0.005, 0.002, 0.0009),
                        (0.014, 0.021, 0.005, 0.002),
                        (0.023, 0.015, 0.007, 0.003),
                    ],
                    chrome,
                    n=2,
                )
    with at((0, 0, z)):
        lathe(
            O,
            [
                (0.012, -0.013),
                (0.017, -0.009),
                (0.018, 0.004),
                (0.031, 0.009),
                (0.031, 0.018),
                (0.027, 0.022),
            ],
            iron,
            18,
        )
        turned(
            O,
            [
                (0.027, 0.019),
                (0.019, 0.034),
                (0.023, 0.045),
                (0.028, 0.058),
                (0.029, 0.121),
                (0.026, 0.136),
                (0.019, 0.144),
                (0.013, 0.145),
            ],
            gloss(c),
            24,
            lambda a, r, z, j: (
                (r - 0.0025 * (j in (3, 4)) * (abs(cos(a * 3)) ** 4)) * cos(a),
                (r - 0.0025 * (j in (3, 4)) * (abs(cos(a * 3)) ** 4)) * sin(a),
                z,
            ),
        )
        for a in range(6):
            with at(rot=(0, 0, a * P / 3)):
                capsule(
                    (0.025, 0, 0.061), (0.0257, 0, 0.119), 0.0033, tone(c, 0.67), n=6
                )
        cyl((0, 0, 0.146), 0.014, 0.004, iron, n=12)
        for angle in ((0, P / 2) if ph else (0,)):
            box((0, 0, 0.148), (0.019, 0.004, 0.0017), cream, 0.0007, (0, 0, angle))


def flat_driver():
    edit(
        "Ground the screwdriver to a flat blade and cut six grip scallops into the red handle. Its butt carries a visible slot mark for sorting."
    )
    turn_driver()
    socket("Grip", (0, 0, 0.235))
    socket("Point")


def bench_vice():
    edit(
        "Recast the bench vise with a hollow guide, replaceable cheeks, milled anvil, locking feet and lead screw. The tommy bar winds with the moving jaw."
    )
    b = engine_blue
    lathe(
        O,
        [
            (0.132, 0),
            (0.136, 0.007),
            (0.136, 0.022),
            (0.12, 0.029),
            (0.11, 0.041),
            (0.094, 0.061),
        ],
        b,
        28,
    )
    cyl((0, 0, 0.026), 0.134, 0.009, gun, n=28)
    for a in (0.644, 2.57, 4.51):
        with at(rot=(0, 0, a)):
            disk((0.13, 0, 0.013), 0.033, 0.026, b, Z, n=14)
            disk((0.13, 0, 0.032), 0.016, 0.015, steel, Z, n=6)
    box((-0.089, 0, 0.071), (0.182, 0.142, 0.039), b, 0.009)
    for v in sides:
        box((-0.082, v * 0.059, 0.129), (0.168, 0.025, 0.103), b, 0.004)
        box((-0.085, v * 0.071, 0.129), (0.146, 0.008, 0.061), "335169", 0.003)
    box((-0.085, 0, 0.182), (0.17, 0.145, 0.028), b, 0.009)
    poly(
        [
            (-0.18, 0.169),
            (-0.181, 0.209),
            (-0.129, 0.217),
            (-0.088, 0.261),
            (-0.015, 0.252),
            (-0.01, 0.181),
        ],
        0,
        0.136,
        b,
        F,
    )
    box((-0.149, 0, 0.222), (0.115, 0.149, 0.025), steel, 0.006)
    box((-0.061, 0, 0.259), (0.078, 0.207, 0.046), b, 0.009)

    def jaw(s, x):
        with at((x, 0, 0.278), scale=(s, 1, 1)):
            box((-0.014, 0, 0), (0.021, 0.215, 0.048), steel, 0.004)
            for y in row(20, 0.0102):
                box((-0.003, y, 0), (0.006, 0.0038, 0.043), gun, 0.0006, (0.14, 0, 0))
            for v in sides:
                disk((-0.001, 0.091 * v, 0), 0.006, 0.0018, iron, X, b=0, n=6)

    jaw(1, 0)
    with part("Jaw", (0.134, 0, 0.133)):
        box((0.001, 0, 0.128), (0.341, 0.083, 0.063), gun, 0.004)
        box((0.18, 0, 0.145), (0.086, 0.128, 0.113), b, 0.013)
        poly(
            [
                (0.218, 0.117),
                (0.218, 0.155),
                (0.195, 0.222),
                (0.203, 0.265),
                (0.149, 0.274),
                (0.151, 0.147),
            ],
            0,
            0.117,
            b,
            F,
        )
        box((0.188, 0, 0.248), (0.068, 0.195, 0.059), b, 0.008)
        jaw(-1, 0.134)
        disk((0.227, 0, 0.134), 0.042, 0.047, steelblue, X, n=18)
        with part("Lead", (0.289, 0, 0.134)):
            disk((0.258, 0, 0.134), 0.019, 0.049, steel, X, n=14)
            thread((0.239, 0, 0.134), 0.019, 4, 0.008, gun, X)
            cyl((0.289, 0, 0.134), 0.031, 0.053, gun, X, n=16)
            cyl((0.289, 0, 0.134), 0.012, 0.322, steel, (0, 0.742, 0.67), n=10)
            for v in sides:
                ell((0.289, v * 0.121, 0.134 + v * 0.109), 0.022, iron, n=11)
        socket("Inner", (0.134, 0, 0.278))
    socket("Outer", (0, 0, 0.278))
    socket("Seat")
    motion("Jaw", "x", [-0.13, 0.033], "slide")
    motion("Lead", "x")
    note(ground=0, clearance=["Jaw"], drive_ratios={"Jaw": {"Lead": -360 / 0.008}})


def hanging_handle(h, w, c, heel=0.02):
    with at(rot=(P / 2, 0, 0)):
        outline = list(rim(w, h, 0.017, 4))
        outline = [(x, z + h * 0.5) for x, z in outline]
        cutout(outline, [oval(0, heel, w * 0.234, n=13)], w * 0.494, c)
    for v in sides:
        flat_panel(
            (0, w * 0.246 * v, h * 0.494 + 0.011),
            w * 0.656,
            h - 0.093,
            0.0024,
            w * 0.28,
            tone(c, 0.793),
        )
        flat_panel(
            (0, w * 0.273 * v, h * 0.494 + 0.011),
            w * 0.347,
            h - 0.116,
            0.0016,
            w * 0.16,
            tone(c, 1.093),
        )


def crescent():
    edit(
        "Milled an open slot around the brass worm, added a sliding jaw and coupled its travel to the adjuster. The forged handle has a recessed web and through-hole."
    )
    hanging_handle(0.247, 0.044, "M768797", 0.022)
    poly(
        [
            (-0.02, 0.221),
            (-0.048, 0.259),
            (-0.051, 0.297),
            (-0.017, 0.297),
            (-0.016, 0.26),
            (0.044, 0.26),
            (0.018, 0.221),
        ],
        0,
        0.036,
        gun,
        F,
    )
    box((0.046, 0, 0.262), (0.022, 0.034, 0.029), gun, 0.003)
    poly(
        [
            (-0.051, 0.316),
            (-0.061, 0.331),
            (-0.05, 0.365),
            (-0.038, 0.398),
            (-0.03, 0.405),
            (-0.018, 0.397),
            (-0.018, 0.316),
        ],
        0,
        0.043,
        drop,
        F,
    )
    for s in sides:
        box((0.006, s * 0.0175, 0.306), (0.109, 0.012, 0.021), drop, 0.002)
        for i, x in enumerate(row(10, 0.008)):
            box(
                (x + 0.006, s * 0.0236, 0.308),
                (0.0018, 0.001, 0.008 if i % 5 else 0.013),
                iron,
                0,
            )
    box((0.046, 0, 0.28), (0.022, 0.034, 0.032), gun, 0.002)
    cyl((0.013, 0, 0.28), 0.006, 0.074, gun, X, b=0)
    for s in sides:
        flat_panel((-0.034, s * 0.021, 0.335), 0.017, 0.056, 0.003, 0.006, steel)
        for z in (0.249, 0.252):
            box((0.032, 0.016 * s, z), (0.017, 0.002, 0.002), chrome, 0)
    # The rack and screw have separate pivots so either can be posed.
    with part("Adjuster", (0.011, 0, 0.28)):
        lathe(
            (0.011, 0, 0.28),
            [
                (0.013, -0.023),
                (0.016, -0.021),
                (0.016, 0.019),
                (0.013, 0.021),
                (0.008, 0.021),
                (0.008, -0.023),
            ],
            brass,
            14,
            X,
            False,
            True,
        )
        thread((-0.008, 0, 0.28), 0.016, 5, 0.00725, gilt, X, 0.0016)
    with part("Jaw", (0.035, 0, 0.317)):
        poly(
            [
                (0.034, 0.32),
                (0.067, 0.32),
                (0.078, 0.331),
                (0.066, 0.375),
                (0.052, 0.393),
                (0.038, 0.396),
                (0.034, 0.388),
            ],
            0,
            0.042,
            steel,
            F,
        )
        box((0.031, 0, 0.3069), (0.103, 0.019, 0.0167), gun, 0.001)
        box((0.049, 0, 0.318), (0.027, 0.019, 0.01), gun, 0.001)
        for v in sides:
            flat_panel((0.055, 0.021 * v, 0.35), 0.021, 0.043, 0.003, 0.009, drop)
        socket("Flat", (0.034, 0, 0.362))
    motion("Adjuster", "x")
    motion("Jaw", "x", [-0.049, 0.018], "slide")
    socket("Grip", (0, 0, 0.124))
    note(
        clearance=["Jaw", "Adjuster"], drive_ratios={"Jaw": {"Adjuster": 360 / 0.00725}}
    )


def ratchet_handle():
    edit(
        "Turned the ratchet head into a stepped through-bore for the drive and a recessed direction switch. Added a square socket, relief rings and a four-flat grip."
    )
    z = 0.252
    lathe(
        O,
        [
            (0.015, 0.003),
            (0.02, 0.011),
            (0.02, 0.115),
            (0.022, 0.124),
            (0.019, 0.138),
            (0.011, 0.146),
            (0.01, 0.211),
            (0.016, 0.226),
        ],
        chrome,
        17,
    )
    turned(
        O,
        [
            (0.019, 0),
            (0.022, 0.005),
            (0.022, 0.015),
            (0.021, 0.021),
            (0.022, 0.093),
            (0.024, 0.111),
            (0.024, 0.118),
            (0.021, 0.122),
        ],
        teal,
        20,
        lambda a, r, z, j: (
            signedpow(cos(a), 0.692) * r,
            signedpow(sin(a), 0.692) * r,
            z,
        ),
    )
    for zz in row(6, 0.0122):
        ring((0, 0, 0.058 + zz), 0.021, 0.0026, oil, n=16, k=5)
    lathe(
        (0, 0, z),
        [
            (0.024, -0.018),
            (0.036, -0.018),
            (0.039, -0.014),
            (0.039, 0.016),
            (0.037, 0.019),
            (0.024, 0.019),
        ],
        drop,
        24,
        Y,
        False,
        True,
    )
    with part("Drive", (0, 0, z)):
        disk((0, 0, z), 0.0228, 0.048, iron, n=19)
        box((0, 0.034, z), (0.025, 0.032, 0.025), steel, 0.0018)
        ell((0, 0.044, z + 0.012), 0.0037, chrome, n=8)
        disk((0, -0.026, z), 0.0145, 0.01, gun, n=15)
        disk((0, -0.03, z), 0.011, 0.004, steel, n=13)
    with part("Selector", (0, -0.024, z - 0.031)):
        disk((0, -0.024, z - 0.031), 0.008, 0.009, iron, n=12)
        box((0, -0.03, z - 0.039), (0.012, 0.006, 0.022), shop_red, 0.002)
    motion("Drive", "z")
    motion("Selector", "z", [-39, 39])
    socket("Square", (0, 0.051, z))
    socket("Grip", (0, 0, 0.067))
    note(clearance=["Drive", "Selector"])


def combination_pliers():
    edit(
        "Split the pliers through a riveted axle. Both forged halves turn in opposite directions, opening the finely toothed jaws, wire notch and insulated grips together."
    )
    p = (0, 0, 0.162)
    disk(p, 0.008, 0.041, chrome, n=14)
    for v in sides:
        disk((0, v * 0.021, 0.162), 0.015, 0.005, gun, n=14)
        disk((0, v * 0.023, 0.162), 0.009, 0.005, chrome, n=6)
    for j, s in enumerate(sides):
        key = "Arm_" + str(j)
        with part(key, p), at(p, scale=(s, s, 1)):
            with at((0, 0.009, 0), (P / 2, 0, 0)):
                shell = [
                    (-0.04, -0.08),
                    (-0.024, -0.081),
                    (-0.016, -0.053),
                    (-0.014, -0.023),
                    (0.015, -0.017),
                    (0.026, 0.009),
                    (0.022, 0.038),
                    (0.014, 0.076),
                    (0.003, 0.078),
                    (0.002, 0.053),
                    (0.012, 0.046),
                    (0.014, 0.035),
                    (0.011, 0.028),
                    (0.001, 0.022),
                    (-0.019, 0.015),
                    (-0.026, -0.008),
                    (-0.032, -0.052),
                ]
                cutout(shell, [oval(0, 0, 0.0093, n=12)], 0.016, gun)
            poly(
                [(0.002, 0.055), (0.013, 0.055), (0.012, 0.077), (0.002, 0.077)],
                -0.009,
                0.017,
                steel,
                F,
            )
            for z in row(5, 0.004):
                box((0.002, 0.009, 0.066 + z), (0.0023, 0.021, 0.002), drop, 0.0005)
            tube(
                [
                    (-0.029, 0.009, -0.061),
                    (-0.031, 0.008, -0.082),
                    (-0.039, 0.006, -0.116),
                    (-0.052, 0.003, -0.153),
                ],
                0.014,
                shop_red,
                n=10,
            )
            ell((-0.052, 0.003, -0.153), (0.014, 0.014, 0.008), ox_red, n=10)
            stick(
                (-0.027, 0.009, -0.053),
                (-0.029, 0.009, -0.065),
                0.019,
                toolyellow,
                n=10,
            )
            for z in row(4, 0.012):
                with at((-0.043 + z * 0.373, 0.006, z - 0.123), rot=(0, 0.35, 0)):
                    cyl(O, 0.0148, 0.0041, ox_red, n=11)
            socket("Tip_" + str(j), (0.001, 0.009, 0.072))
        motion(key, "z", [0, 17] if s < 0 else [-17, 0])
    note(clearance=["Arm_0", "Arm_1"], drive_ratios={"Arm_0": {"Arm_1": -1}})


def stillson():
    edit(
        "Cast a red pipe wrench around a through-slotted guide. Its toothed hook raises and lowers past the hardened foot, driving the ribbed adjustment collar."
    )
    with at((0.006, 0, 0)):
        hanging_handle(0.262, 0.049, shop_red, 0.026)
    for v in sides:
        box((-0.011, 0.024 * v, 0.255), (0.098, 0.011, 0.074), ox_red, 0.003)
        box((0.021, 0.026 * v, 0.241), (0.062, 0.011, 0.081), shop_red, 0.005)
    box((-0.066, 0, 0.252), (0.016, 0.056, 0.072), shop_red, 0.003)
    box((0.019, 0, 0.259), (0.061, 0.052, 0.052), shop_red, 0.007)
    box((0.038, 0, 0.294), (0.076, 0.061, 0.021), gun, 0.004)
    for x in row(11, 0.0063):
        box((x + 0.036, 0, 0.305), (0.004, 0.061, 0.005), steel, 0.0005, (0, 0.59, 0))
    with part("Hook", (-0.04, 0, 0.247)):
        box((-0.04, 0, 0.278), (0.03, 0.031, 0.205), gun, 0.004)
        box((0.008, 0, 0.383), (0.122, 0.045, 0.031), gun, 0.005)
        box((0.038, 0, 0.365), (0.067, 0.041, 0.014), steel, 0.002)
        for x in row(10, 0.006):
            box(
                (x + 0.037, 0, 0.357), (0.004, 0.041, 0.005), gun, 0.0007, (0, -0.55, 0)
            )
        for z in row(17, 0.007):
            box((-0.053, 0, 0.258 + z), (0.007, 0.032, 0.003), drop, 0.0006)
    with part("Knurl", (-0.04, 0, 0.314)):
        lathe(
            (-0.04, 0, 0.313),
            [
                (0.025, -0.02),
                (0.034, -0.018),
                (0.035, 0.014),
                (0.033, 0.021),
                (0.025, 0.022),
            ],
            iron,
            23,
            cap=False,
            closed=True,
        )
        for x, y in circle(18):
            cyl((-0.04 + 0.035 * x, 0.035 * y, 0.312), 0.002, 0.028, gun, n=6)
    motion("Knurl", "y")
    motion("Hook", "y", [-0.029, 0.047], "slide")
    socket("Grip", (0, 0, 0.118))
    note(clearance=["Hook", "Knurl"], drive_ratios={"Hook": {"Knurl": -360 / 0.007}})


def hack_saw():
    edit(
        "Bent the rectangular saw frame in one length and cut a real hand opening into the moulded grip. A pinned two-tone blade carries 52 alternating teeth under tension."
    )
    path = [
        (-0.24, 0, 0.035),
        (-0.237, 0, 0.131),
        (-0.223, 0, 0.151),
        (-0.189, 0, 0.159),
        (0.142, 0, 0.159),
        (0.174, 0, 0.138),
        (0.198, 0, 0.125),
    ]
    strip(path, 0.026, 0.024, "M36757e", Y)
    strip(
        [(-0.211, 0, 0.167), (-0.193, 0, 0.171), (0.141, 0, 0.171), (0.167, 0, 0.163)],
        0.018,
        0.009,
        "M80bec0",
        Y,
    )
    with at(rot=(P / 2, 0, 0)):
        loop = [
            (0.144, 0.148),
            (0.154, 0.057),
            (0.184, 0.009),
            (0.252, 0.007),
            (0.284, 0.041),
            (0.258, 0.133),
            (0.191, 0.149),
        ]
        void = [
            (0.182, 0.103),
            (0.186, 0.063),
            (0.207, 0.04),
            (0.238, 0.042),
            (0.244, 0.061),
            (0.228, 0.104),
            (0.2, 0.114),
        ]
        cutout(loop, [void], 0.047, "efaa34")
    stick((0.267, 0, 0.041), (0.241, 0, 0.135), 0.024, rubber, n=13)
    for y in sides:
        for x, z in [(0.166, 0.127), (0.189, 0.031), (0.251, 0.027)]:
            disk((x, y * 0.023, z), 0.009, 0.007, gun, n=8)
    box((-0.038, 0.013, 0.02), (0.411, 0.004, 0.023), steel, 0.001)
    for i in range(52):
        x = -0.237 + i * 0.00759
        poly(
            [(x, 0.009), (x + 0.003, 0.002), (x + 0.007, 0.009)], -0.013, 0.004, drop, F
        )
    for x in (-0.237, 0.162):
        box((x, 0, 0.027), (0.022, 0.026, 0.041), gun, 0.003)
        disk((x, 0.015, 0.021), 0.006, 0.008, brass, n=8)
    cyl((-0.263, 0, 0.036), 0.008, 0.062, gun, X, n=9)
    thread((-0.286, 0, 0.036), 0.008, 6, 0.005, steel, X)
    with part("Tension", (-0.299, 0, 0.036)):
        cyl((-0.3, 0, 0.036), 0.014, 0.017, brass, X, n=13)
        box((-0.3, 0, 0.036), (0.013, 0.058, 0.012), brass, 0.003)
    motion("Tension", "x")
    socket("Grip", (0.247, 0, 0.078))


def mallet():
    edit(
        "Shaped the mallet with a hickory handle, rubber ferrule and a bellied steel centre. Black rubber and pale nylon faces let the artist show either striking end."
    )
    with at(scale=(1, 0.859, 1)):
        lathe(
            O,
            [
                (0.025, 0),
                (0.031, 0.006),
                (0.032, 0.014),
                (0.026, 0.059),
                (0.026, 0.112),
                (0.019, 0.237),
                (0.027, 0.33),
                (0.021, 0.437),
            ],
            hickory,
            17,
        )
        lathe(
            (0, 0, 0.084),
            [
                (0.033, -0.067),
                (0.033, -0.059),
                (0.03, -0.022),
                (0.03, 0.063),
                (0.023, 0.074),
            ],
            pine,
            17,
        )
        for z in row(6, 0.016):
            ring((0, 0, 0.082 + z), 0.03, 0.0021, rubber, n=16, k=5)
        cyl((0, 0, 0.314), 0.031, 0.061, rubber, n=14)
    lathe(
        (0, 0, 0.38),
        [
            (0.06, -0.091),
            (0.066, -0.079),
            (0.068, -0.063),
            (0.064, -0.045),
            (0.064, 0.045),
            (0.068, 0.063),
            (0.066, 0.079),
            (0.06, 0.091),
        ],
        gun,
        22,
        X,
    )
    for s, c in [(-1, rubber), (1, ivory)]:
        with at((s * 0.072, 0, 0.38), scale=(s, 1, 1)):
            lathe(
                O,
                [
                    (0.06, 0.01),
                    (0.065, 0.021),
                    (0.065, 0.056),
                    (0.059, 0.069),
                    (0.045, 0.071),
                ],
                c,
                24,
                X,
            )
            cyl((0.011, 0, 0), 0.068, 0.011, oil, X, n=20)
    for s in sides:
        disk((0, 0.064 * s, 0.38), 0.022, 0.008, brass, n=17)
        head_mark = (0, 0.069 * s, 0.38)
        disk(head_mark, 0.011, 0.003, gun, n=6)
    socket("Grip", (0, 0, 0.089))


def pistol_grip(p, body, trim):
    with at(p):
        press(
            O,
            [
                (0, 0.085, 0.078, 0.024),
                (0.038, 0.089, 0.067, 0.018, 0, 0.013),
                (0.126, 0.064, 0.061, 0.021, 0, -0.004),
                (0.149, 0.087, 0.081, 0.02, 0, -0.008),
            ],
            body,
            n=4,
        )
        beam((0.035, 0, 0.02), (0.017, 0, 0.134), 0.052, trim, 0.012)
        for j in range(5):
            box(
                (0.052 - j * 0.0027, 0, 0.048 + j * 0.016),
                (0.014, 0.049, 0.005),
                trim,
                0.001,
                (0, -0.13, 0),
            )


def drill():
    edit(
        "Wrapped a rubber grip around a raked drill body. Built a spinning keyed chuck, replaceable twist bit and a removable slide battery with exposed contacts and charge indicator."
    )
    b = toolyellow
    z = 0.244
    pistol_grip((0.056, 0, 0.069), b, rubber)
    box((0.006, 0, 0.168), (0.037, 0.035, 0.042), oil, 0.009, (0, -0.24, 0))
    box((0.051, 0, 0.082), (0.14, 0.094, 0.031), oil, 0.009)
    box((0.05, 0, 0.075), (0.103, 0.069, 0.041), gun, 0.006)
    with part("Battery", (0.06, 0, 0.037)):
        press(
            (0.054, 0, 0),
            [
                (0, 0.137, 0.102, 0.016),
                (0.011, 0.146, 0.107, 0.017),
                (0.051, 0.151, 0.11, 0.011),
                (0.053, 0.142, 0.094, 0.012),
            ],
            rubber,
            n=3,
        )
        box((0.054, 0, 0.047), (0.14, 0.112, 0.012), toolyellow, 0.002)
        box((-0.019, 0, 0.038), (0.016, 0.081, 0.028), shop_red, 0.003)
        for s in sides:
            for x in row(4, 0.012):
                box(
                    (x + 0.061, 0.054 * s, 0.027),
                    (0.007, 0.003, 0.012),
                    mint if x < 0.014 else gun,
                    0.001,
                )
        for y in row(4, 0.014):
            box((0.062, y, 0.053), (0.044, 0.009, 0.002), brass, 0.0005)
        for v in sides:
            box((0.05, v * 0.037, 0.059), (0.126, 0.004, 0.014), rubber, 0.0008)
    motion("Battery", "x", [-0.16, 0], "slide")
    lathe(
        (0, 0, z),
        [
            (0.039, -0.093),
            (0.051, -0.079),
            (0.053, -0.054),
            (0.056, 0.088),
            (0.05, 0.127),
            (0.042, 0.144),
        ],
        b,
        18,
        X,
    )
    disk((0.146, 0, z), 0.043, 0.016, rubber, X, b=0.005, n=18)
    disk((-0.079, 0, z), 0.056, 0.0434, oil, X, n=18)
    for j in range(15):
        with at((-0.083, 0, z), rot=(j * T / 15, 0, 0)):
            box((0, 0, 0.056), (0.028, 0.01, 0.004), gun, 0.001)
    for s in sides:
        with at((0, 0, z), scale=(1, s, 1)):
            for j in range(4):
                box(
                    (0.067 + j * 0.012, -0.053, 0.009),
                    (0.006, 0.006, 0.035),
                    oil,
                    0.002,
                    (0, 0.218, 0),
                )
            disk((-0.012, -0.054, 0.0), 0.027, 0.006, oil, n=16)
            with at((-0.012, -0.059, 0), scale=(s, 1, 1)):
                digits(O, "18", 0.024, ivory)
            disk((0.018, -0.042, -0.039), 0.009, 0.02, shop_red, n=12)
    box((0.04, 0, 0.301), (0.047, 0.032, 0.013), rubber, 0.004)
    with part("Chuck", (-0.13, 0, z)):
        lathe(
            (0, 0, z),
            [
                (0.013, -0.173),
                (0.021, -0.167),
                (0.034, -0.143),
                (0.039, -0.138),
                (0.039, -0.105),
                (0.03, -0.101),
            ],
            gun,
            16,
            X,
        )
        for j in range(14):
            with at((-0.123, 0, z), rot=(j * T / 14, 0, 0)):
                box((0, 0, 0.039), (0.026, 0.006, 0.005), rubber, 0.001)
        cyl((-0.215, 0, z), 0.007, 0.107, steel, X, n=10)
        for s in sides:
            with at((-0.26, 0, z), rot=(s * pi / 2, 0, 0)):
                thread(O, 0.007, 4, 0.019, drop, X, 0.0024)
        stick((-0.268, 0, z), (-0.279, 0, z), 0.007, gun, 0.0006)
        socket("Bit", (-0.279, 0, z))
    motion("Chuck", "x")
    socket("Grip", (0.056, 0, 0.119))
    note(clearance=["Chuck", "Battery"])


def tape_rule():
    edit(
        "Gave the tape case a contrasting rubber boot, sliding thumb brake and bent belt clip. The removable 30 cm strip is graduated in centimetres and millimetres with a hooked zero end."
    )
    with at((0.006, 0, 0.059), rot=(P / 2, 0, 0)):
        press(
            O,
            [
                (-0.035, 0.122, 0.113, 0.037),
                (-0.03, 0.136, 0.118, 0.039),
                (0.027, 0.136, 0.118, 0.038),
                (0.035, 0.119, 0.104, 0.032),
            ],
            toolyellow,
            n=5,
        )
    box((0.004, 0.0, 0.015), (0.136, 0.063, 0.027), oil, 0.006)
    box((-0.063, 0, 0.014), (0.011, 0.064, 0.027), gun, 0.003)
    disk((0.014, -0.035, 0.067), 0.044, 0.012, rubber, n=24)
    disk((0.014, -0.044, 0.067), 0.033, 0.011, cream, n=22)
    digits((0.014, -0.051, 0.069), "3", 0.037, ox_red)
    for i in range(10):
        a = 0.176 * i
        with at((0.014, -0.041, 0.067), rot=(0, -a, 0)):
            box((0.039, 0, 0), (0.004, 0.001, 0.001), ivory, 0)
    with at((0.014, 0.037, 0.059)):
        strip(
            [
                (0, 0, 0.016),
                (0, 0.012, 0.026),
                (0, 0.022, 0.02),
                (0, 0.013, -0.031),
                (0, 0.024, -0.036),
            ],
            0.033,
            0.005,
            steel,
        )
        disk((0, 0.019, 0.014), 0.007, 0.009, gun, n=6)
    box((-0.014, 0, 0.117), (0.06, 0.036, 0.011), rubber, 0.003)
    with part("Lock", (-0.014, 0, 0.128)):
        box((-0.014, 0, 0.128), (0.026, 0.038, 0.01), shop_red, 0.002)
        for x in row(4, 0.005):
            box((x - 0.014, 0, 0.133), (0.002, 0.034, 0.003), ox_red, 0.0005)
    motion("Lock", "x", [-0.012, 0.012], "slide")
    with part("Blade", (-0.067, 0, 0.018)):
        box((-0.217, 0, 0.018), (0.302, 0.035, 0.0025), "edc143", 0.0006)
        for j in range(300):
            x = -0.367 + j * 0.001
            n = 0.010 if j % 10 == 0 else 0.007 if j % 5 == 0 else 0.004
            if j:  # Printed ink only needs the visible face of each graduation.
                mesh(
                    [
                        (x + u, -0.017 + v, 0.01941)
                        for u, v in (
                            (-0.000235, 0),
                            (0.000235, 0),
                            (0.000235, n),
                            (-0.000235, n),
                        )
                    ],
                    [(0, 1, 2, 3)],
                    ink,
                )
            if j % 50 == 0:
                digits((x, 0.006, 0.0199), str(j // 10), 0.0085, shop_red, Z, r=0.069)
        box((-0.367, 0, 0.011), (0.003, 0.038, 0.022), steel, 0.0005)
        box((-0.361, 0, 0.019), (0.014, 0.036, 0.002), gun, 0.0003)
        for y in sides:
            cyl((-0.358, 0.007 * y, 0.02), 0.0017, 0.002, chrome, n=8)
        socket("End", (-0.367, 0, 0))
    socket("Mouth", (-0.067, 0, 0.018))
    note(clearance=["Lock"], ground=0)


def torque_bar():
    edit(
        "Cut a dual-row setting scale alongside the shaft and a serrated lock ring into the torque wrench. The square output and micrometer sleeve turn on separate axes."
    )
    lathe(
        O,
        [
            (0.011, 0.104),
            (0.017, 0.12),
            (0.017, 0.156),
            (0.016, 0.423),
            (0.013, 0.466),
            (0.016, 0.496),
            (0.021, 0.504),
        ],
        chrome,
        18,
    )
    for j in range(17):
        z = 0.187 + j * 0.012
        box((-0.006 * (-1) ** j, -0.016, z), (0.012, 0.0015, 0.002), gun, 0.0004)
    for j in range(4):
        digits((0.002, -0.017, 0.211 + j * 0.048), str(40 + 20 * j), 0.01, ink)
    lathe(
        (0, 0, 0.548),
        [
            (0.03, -0.018),
            (0.049, -0.017),
            (0.052, -0.013),
            (0.052, 0.013),
            (0.048, 0.019),
            (0.029, 0.019),
        ],
        gun,
        23,
        Y,
        False,
        True,
    )
    with part("Socket", (0, 0, 0.548)):
        disk((0, 0, 0.548), 0.028, 0.047, drop, n=18)
        box((0, 0.042, 0.548), (0.03, 0.042, 0.03), gun, 0.003)
        disk((0, -0.026, 0.548), 0.021, 0.013, oil, n=14)
        box(
            (-0.011, -0.034, 0.543),
            (0.024, 0.008, 0.013),
            shop_red,
            0.003,
            (0, 0.253, 0),
        )
    with part("Setting", (0, 0, 0.087)):
        lathe(
            O,
            [
                (0.011, 0),
                (0.023, 0.007),
                (0.025, 0.024),
                (0.024, 0.147),
                (0.027, 0.154),
                (0.027, 0.167),
                (0.022, 0.171),
                (0.019, 0.171),
                (0.019, 0.003),
            ],
            rubber,
            18,
            cap=False,
            closed=True,
        )
        for z in row(8, 0.013):
            ring((0, 0, 0.086 + z), 0.023, 0.0032, tire, n=16, k=5)
        for a in range(12):
            with at(rot=(0, 0, a * P / 6)):
                box(
                    (0.027, 0, 0.16),
                    (0.002, 0.002, 0.012),
                    toolyellow if a % 3 == 0 else steel,
                    0.0007,
                )
        disk((0, 0, 0.003), 0.019, 0.006, steel, Z, n=14)
    motion("Socket", "z")
    motion("Setting", "y")
    note(clearance=["Socket", "Setting"])
    socket("Grip", (0, 0, 0.09))


def gas_torch():
    edit(
        "Rolled seams around the canister, painted a flame emblem and bent the gas tube up to a hollow, discoloured tip. The brass valve carries an indexed red knob."
    )
    c = "376c92"
    lathe(
        O,
        [
            (0.061, 0.003),
            (0.069, 0.008),
            (0.071, 0.02),
            (0.071, 0.161),
            (0.068, 0.173),
            (0.056, 0.188),
            (0.022, 0.193),
        ],
        c,
        23,
    )
    for z in (0.008, 0.164):
        cyl((0, 0, z), 0.0725, 0.016, steel, n=23)
    cyl((0, 0, 0.044), 0.0717, 0.027, cream, n=23, b=0.0006)
    cyl((0, 0, 0.203), 0.033, 0.042, gun, n=16)
    cyl((0, 0, 0.222), 0.031, 0.019, brass, n=6)
    disk((0, -0.069, 0.111), 0.037, 0.007, cream, n=23)
    with at((0, -0.0736, 0.111), scale=0.04):
        poly(
            [
                (-0.03, -0.711),
                (-0.37, -0.547),
                (-0.55, -0.119),
                (-0.17, 0.416),
                (-0.151, 0.741),
                (0.326, 0.344),
                (0.314, -0.017),
                (0.534, 0.21),
                (0.575, -0.171),
                (0.407, -0.561),
            ],
            0,
            0.071,
            shop_red,
            F,
        )
    tube(
        [(0, 0, 0.222), (0, 0, 0.259), (-0.018, 0, 0.277), (-0.127, 0, 0.313)],
        0.015,
        brass,
        n=13,
    )
    with at((-0.064, 0, 0.292), rot=(0, 0.319, 0)):
        lathe(
            O,
            [
                (0.016, 0.0),
                (0.021, -0.009),
                (0.021, -0.031),
                (0.031, -0.051),
                (0.031, -0.12),
                (0.027, -0.128),
                (0.024, -0.128),
                (0.024, -0.06),
                (0.012, -0.054),
            ][::-1],
            gun,
            18,
            X,
            False,
            True,
        )
        cyl((-0.101, 0, 0), 0.0325, 0.018, oil, X, n=18)
        for y in sides:
            for x in row(4, 0.01):
                flat_panel(
                    (x - 0.068, y * 0.031, 0), 0.006, 0.022, 0.0016, 0.0029, iron, n=2
                )
        socket("Mouth", (-0.128, 0, 0))
    cyl((0.029, 0, 0.233), 0.018, 0.0836, brass, X, n=11)
    with part("Regulator", (0.077, 0, 0.233)):
        lathe(
            (0.077, 0, 0.233),
            [(0.014, -0.006), (0.031, -0.006), (0.032, 0.019), (0.028, 0.023)],
            shop_red,
            16,
            X,
        )
        for y, z in circle(12):
            cyl(
                (0.084, 0.032 * y, 0.233 + 0.032 * z), 0.003, 0.023, ox_red, X, b=0, n=6
            )
        box((0.101, 0, 0.248), (0.003, 0.004, 0.014), ivory, 0.001)
    motion("Regulator", "x", [-142, 0])
    note(clearance=["Regulator"])
    socket("Grip", (0, 0, 0.103))


def seal_gun():
    edit(
        "Cut the gun back to an open frame, added a replaceable cartridge, bent plunger rod and separate squeeze lever. A small clip holds the nozzle cap."
    )
    z = 0.146
    for x in (-0.149, 0.129):
        disk((x, 0, z), 0.049, 0.021, shop_red, X, n=19)
    for y in sides:
        box((-0.012, 0.036 * y, z - 0.031), (0.279, 0.015, 0.016), shop_red, 0.003)
    with part("Cartridge", (0, 0, z)):
        lathe(
            (0, 0, z),
            [
                (0.013, -0.167),
                (0.017, -0.154),
                (0.039, -0.145),
                (0.04, -0.14),
                (0.04, 0.11),
                (0.038, 0.119),
            ],
            ivory,
            21,
            X,
        )
        cyl((-0.2, 0, z), 0.005, 0.108, cream, X, n=12, r2=0.014)
        for x, r, c in [
            (-0.119, 0.031, teal),
            (-0.089, 0.01, toolyellow),
            (0.072, 0.049, shop_red),
        ]:
            cyl((x, 0, z), 0.0408, r, c, X, b=0.0003, n=21)
        for y in sides:
            with at((-0.012, 0.04 * y, z), scale=(-y, y, 1)):
                digits(O, "300", 0.033, gun)
        socket("Bead", (-0.254, 0, z))
        with part("Cap", (-0.237, 0, z)):
            cyl((-0.245, 0, z), 0.009, 0.025, shop_red, X, b=0.002, n=12)
            disk((-0.235, 0, z), 0.011, 0.005, ox_red, X, b=0.001, n=12)
            tube(
                [
                    (-0.234, 0, z + 0.009),
                    (-0.225, 0, z + 0.016),
                    (-0.197, 0, z + 0.017),
                    (-0.186, 0, z + 0.012),
                ],
                0.0026,
                shop_red,
                n=6,
            )
        motion("Cap", "x", [-0.072, 0], "slide")
    grip = (0.137, 0, 0.108)
    beam(grip, (0.177, 0, 0.01), 0.038, shop_red, 0.008)
    beam((0.149, 0, 0.084), (0.175, 0, 0.015), 0.042, rubber, 0.01)
    box((0.15, 0, 0.118), (0.038, 0.056, 0.112), shop_red, 0.005)
    tube(
        [
            (0.151, 0, z),
            (0.292, 0, z),
            (0.31, 0, z + 0.012),
            (0.31, 0, z + 0.066),
            (0.298, 0, z + 0.073),
        ],
        0.009,
        gun,
    )
    for x in row(10, 0.01):
        disk((0.232 + x, 0, z), 0.011, 0.004, steel, X, b=0, n=8)
    with part("Lever", (0.091, 0, 0.095)):
        strip(
            [(0.091, 0, 0.099), (0.083, 0, 0.07), (0.088, 0, 0.047), (0.111, 0, 0.008)],
            0.028,
            0.015,
            gun,
            Y,
        )
        disk((0.091, 0, 0.095), 0.012, 0.036, oil, n=11)
    for y in sides:
        box((0.118, y * 0.024, 0.095), (0.086, 0.009, 0.028), shop_red, 0.005)
        disk((0.091, y * 0.029, 0.095), 0.009, 0.006, brass, n=9)
    motion("Lever", "z", [-16, 0])
    note(clearance=["Lever"])
    socket("Grip", (0.158, 0, 0.049))


def oil_pump():
    edit(
        "Pulled the body into a swept spun-steel pear, flared the handle and tapered a curved oiler tube to a brass ferrule. Set the pump lever behind the neck."
    )
    lathe(
        O,
        [
            (0.073, 0.003),
            (0.092, 0.011),
            (0.096, 0.025),
            (0.095, 0.059),
            (0.084, 0.094),
            (0.066, 0.122),
            (0.044, 0.139),
            (0.037, 0.167),
        ],
        gloss(shop_red),
        23,
    )
    for r, z in ((0.095, 0.012), (0.094, 0.035), (0.057, 0.129)):
        ring((0, 0, z), r, 0.0039, cream, n=23, k=5)
    cyl((0, 0, 0.164), 0.041, 0.024, gun, n=17)
    cyl((-0.013, 0, 0.188), 0.019, 0.026, brass, n=13)
    path = bez(
        [(-0.013, 0, 0.197), (-0.063, 0, 0.337), (-0.14, 0, 0.367), (-0.234, 0, 0.359)],
        15,
    )
    for i, (a, b) in enumerate(zip(path, path[1:])):
        stick(a, b, 0.0115 - 0.00046 * i, steel, 0.0115 - 0.00046 * (i + 1), n=10)
    stick(path[-2], path[-1] + V((-0.009, 0, 0)), 0.008, brass, 0.0047, n=11)
    socket("Tip", path[-1] + V((-0.009, 0, 0)))
    strip(
        [
            (0.044, 0, 0.129),
            (0.082, 0, 0.145),
            (0.119, 0, 0.141),
            (0.139, 0, 0.116),
            (0.135, 0, 0.048),
            (0.114, 0, 0.029),
            (0.085, 0, 0.026),
        ],
        0.026,
        0.013,
        shop_red,
        Y,
    )
    for y in sides:
        box((0.022, 0.018 * y, 0.188), (0.018, 0.01, 0.038), gun, 0.003)
        disk((0.022, 0.024 * y, 0.197), 0.009, 0.009, brass, n=9)
    with part("Pump", (0.022, 0, 0.197)):
        disk((0.022, 0, 0.197), 0.008, 0.0254, brass, n=10)
        strip(
            [(0.016, 0, 0.197), (0.046, 0, 0.206), (0.081, 0, 0.199)],
            0.022,
            0.01,
            brass,
            Y,
        )
        flat_panel((0.089, 0, 0.199), 0.038, 0.026, 0.014, 0.009, oil, Z)
    motion("Pump", "z", [-12, 2])
    note(clearance=["Pump"])
    socket("Grip", (0.134, 0, 0.079))


def cord_reel():
    edit(
        "Bent a continuous stand around a free-turning reel. The front has three recessed outlets, a breaker and a winding peg. A clipped plug follows the last coil on the back."
    )
    centre = (0, 0, 0.215)
    frame = "M445565"
    with part("Spool", centre):
        cyl(centre, 0.137, 0.184, oil, Y, n=26)
        for s in sides:
            with at((0, 0, 0.215), scale=(1, s, 1)):
                cyl((0, 0.098, 0), 0.188, 0.019, teal, Y, 0.0038, 32)
                ring((0, 0.107, 0), 0.174, 0.004, "398a8b", Y, 32, 5)
                disk((0, 0.121, 0), 0.04, 0.03, pine, n=20)
                disk((0, 0.143, 0), 0.023, 0.029, gun, n=16)
                for j in range(3):
                    with at(rot=(0, T * j / 3 - 0.246, 0)):
                        if s < 0:
                            disk((0, 0.109, 0.098), 0.048, 0.011, oil, n=14)
                            disk((0, 0.117, 0.098), 0.04, 0.01, cream, n=14)
                            for x in sides:
                                disk(
                                    (x * 0.014, 0.123, 0.098),
                                    0.0068,
                                    0.003,
                                    coal,
                                    n=8,
                                    b=0,
                                )
                            box((0, 0.123, 0.077), (0.009, 0.002, 0.012), brass, 0.001)
                        else:
                            flat_panel(
                                (0, 0.109, 0.106), 0.024, 0.124, 0.007, 0.011, pine, n=2
                            )
                            disk((0, 0.113, 0.14), 0.0075, 0.005, steel, n=6)
        cable = "ef7626"
        # Tangent wraps share a single helix rather than a pile of separate donuts.
        tube(
            [
                (
                    0.145 * cos(j * T / 26),
                    -0.082 + 0.163 * j / 260,
                    0.215 + 0.145 * sin(j * T / 26),
                )
                for j in range(261)
            ],
            0.0085,
            cable,
            n=6,
        )
        tube(
            [
                (0.145, 0.08, 0.215),
                (0.167, 0.082, 0.215),
                (0.191, 0.091, 0.215),
                (0.199, 0.107, 0.215),
                (0.193, 0.124, 0.215),
                (0.172, 0.13, 0.215),
                (0.139, 0.13, 0.215),
            ],
            0.0085,
            cable,
            n=7,
        )
        with at((0.141, 0.13, 0.215)):
            cyl(O, 0.012, 0.033, oil, X, n=9)
            box((-0.032, 0, 0), (0.044, 0.037, 0.051), rubber, 0.009)
            for s in sides:
                disk((-0.066, 0, s * 0.012), 0.003, 0.026, brass, X, n=7)
            strip(
                [
                    (-0.006, -0.022, 0.022),
                    (-0.006, 0.017, 0.023),
                    (-0.006, 0.024, 0),
                    (-0.006, 0.019, -0.023),
                    (-0.006, -0.022, -0.023),
                ],
                0.013,
                0.004,
                "509b94",
            )
        flat_panel((-0.084, -0.114, 0.308), 0.05, 0.034, 0.016, 0.009, oil)
        box(
            (-0.084, -0.125, 0.308),
            (0.033, 0.013, 0.022),
            shop_red,
            0.004,
            (-0.21, 0, 0),
        )
        cyl((0.103, -0.12, 0.107), 0.018, 0.025, steel, Y, n=12)
        cyl((0.103, -0.143, 0.107), 0.02, 0.027, toolyellow, Y, n=13)
        socket("Wind", (0.103, -0.144, 0.107))
    motion("Spool", "z")
    note(clearance=["Spool"])
    for s in sides:
        y = s * 0.176
        tube(
            [
                (0.144, y, 0.016),
                (0.13, y, 0.013),
                (-0.119, y, 0.013),
                (-0.131, y, 0.027),
                (-0.119, y, 0.052),
                (0, y, 0.215),
                (-0.067, y, 0.398),
                (-0.065, y, 0.432),
                (-0.055, y, 0.444),
                (-0.055, 0, 0.444),
            ],
            0.012,
            frame,
        )
        disk((0, y, 0.215), 0.027, 0.036, frame, n=13)
        disk((0, y + s * 0.019, 0.215), 0.014, 0.008, steel, n=6)
        for x in [-0.095, 0.111]:
            cyl((x, y, 0.014), 0.014, 0.051, rubber, X, n=9)
    cyl((-0.055, 0, 0.444), 0.023, 0.212, rubber, Y, n=13)
    socket("Grip", (-0.055, 0, 0.444))


def welding_mask():
    edit(
        "Formed an open-backed helmet with a bent brow and chin, padded headband, adjustable side pivots and a hinged green filter over a real sight aperture."
    )
    c = "283850"
    # The rectangular opening has planar sides. Two cheeks continue around the head.
    outline = [
        (-0.078, 0.005),
        (0.078, 0.005),
        (0.113, 0.058),
        (0.117, 0.316),
        (0.099, 0.363),
        (0.088, 0.381),
        (-0.088, 0.381),
        (-0.099, 0.363),
        (-0.117, 0.316),
        (-0.113, 0.058),
    ]
    with at((0, -0.138, 0), (P / 2, 0, 0)):
        cutout(
            outline, [[(x, 0.238 + y) for x, y in rim(0.175, 0.087, 0.012)]], 0.013, c
        )
    for s in sides:
        with at(scale=(s, 1, 1)):
            rows = []
            for z, w, h, end in [
                (0.005, 0.075, 0.113, -0.035),
                (0.057, 0.106, 0.148, 0.016),
                (0.147, 0.109, 0.162, 0.102),
                (0.218, 0.11, 0.165, 0.132),
                (0.314, 0.11, 0.165, 0.121),
                (0.362, 0.092, 0.142, 0.099),
                (0.381, 0.082, 0.121, 0.073),
            ]:
                rows.append(
                    [
                        (w, -0.144, z),
                        (w + 0.011, -0.141, z),
                        (h - 0.009, -0.107, z),
                        (h, -0.053, z),
                        (h, 0.5 * (-0.053 + end), z),
                        (h - 0.009, end, z),
                    ]
                )
            surface(rows, c, back=oil, thickness=0.012)
            path = [r[-1] for r in rows]
            tube(path, 0.008, oil, n=7)
            disk((0.163, 0.013, 0.228), 0.041, 0.024, toolyellow, X, n=16)
            disk((0.176, 0.013, 0.228), 0.027, 0.006, brass, X, n=10)
            box((0.179, 0.013, 0.228), (0.002, 0.03, 0.006), oil, 0.001, (0.88, 0, 0))
            cyl((0.14, 0.013, 0.228), 0.025, 0.049, gun, X, n=15)
            for i in range(3):
                strip(
                    [
                        (0.078, -0.146, 0.087 + i * 0.022),
                        (0.053, -0.146, 0.079 + i * 0.022),
                        (0.012, -0.146, 0.077 + i * 0.022),
                    ],
                    0.008,
                    0.005,
                    oil,
                    Z,
                )
            disk((0.119, -0.178, 0.296), 0.014, 0.025, gun, X, n=14)
            box((0.121, -0.156, 0.296), (0.026, 0.055, 0.027), oil, 0.003)
    surface(
        [
            [(x * w, y, z + 0.017 * (1 - x * x)) for x in [-1, -0.62, 0, 0.62, 1]]
            for w, y, z in [
                (0.09, -0.144, 0.376),
                (0.12, -0.089, 0.381),
                (0.123, 0.011, 0.381),
                (0.115, 0.071, 0.381),
            ]
        ],
        c,
        back=oil,
        thickness=0.009,
    )
    strip(
        [(0.124 * x, 0.027 + 0.123 * y, 0.228) for x, y in circle(24)]
        + [(0.124, 0.027, 0.228)],
        0.034,
        0.009,
        "R4c4043",
        Z,
    )
    strip(
        [
            (-0.124 * cos(j * P / 12), 0.011, 0.229 + 0.124 * sin(j * P / 12))
            for j in range(13)
        ],
        0.041,
        0.006,
        rubber,
        Y,
    )
    flat_panel((0, 0.149, 0.227), 0.072, 0.045, 0.014, 0.01, gun)
    gasket((0, -0.146, 0.238), 0.19, 0.102, 0.015, 0.009, rubber)
    axis = (0, -0.178, 0.296)
    with part("Filter", axis), at((0, -0.014, 0)):
        flat_panel((0, -0.165, 0.238), 0.209, 0.109, 0.016, 0.013, "M324153")
        flat_panel((0, -0.174, 0.238), 0.175, 0.081, 0.004, 0.007, gloss("114343"))
        flat_panel((0, -0.156, 0.238), 0.175, 0.081, 0.004, 0.007, gloss("243736"))
        with at((0, -0.1765, 0.238)):
            for x, w in [(-0.069, 0.013), (-0.048, 0.005), (0.053, 0.008)]:
                poly(
                    [
                        (x, -0.039),
                        (x + w, -0.039),
                        (x + w + 0.029, 0.039),
                        (x + 0.029, 0.039),
                    ],
                    0,
                    0.001,
                    "467a72",
                    F,
                )
        cyl((0, -0.164, 0.296), 0.011, 0.212, iron, X, n=11)
        flat_panel((0, -0.176, 0.183), 0.061, 0.019, 0.024, 0.006, gun)
    motion("Filter", "x", [-106, 0])
    note(clearance=["Filter"])
    socket("Head", (0, 0.022, 0.228))


def spirit_level():
    edit(
        "Opened three windows in the aluminium beam and inset the vertical, horizontal and diagonal vials. Each air bubble slides independently between the end stops."
    )
    cuts = []
    motions = []
    for i, (x, angle) in enumerate([(-0.274, P / 2), (0, 0), (0.274, P / 4)]):
        p = (x, 0, 0.047)
        w = 0.076 if i else 0.069
        h = 0.035
        cuts.append(
            [
                (
                    x + u * cos(angle) - v * sin(angle),
                    0.047 + u * sin(angle) + v * cos(angle),
                )
                for u, v in rim(w, h, 0.011, 3)
            ]
        )
        with at(p, (0, -angle, 0)):
            for s in sides:
                gasket(
                    (0, 0.02 * s, 0), w + 0.005, h + 0.005, 0.011, 0.004, oil, n=3, k=5
                )
            cyl(O, 0.0155, w + 0.009, "Gbcdd48", X, n=13)
            with at(scale=(1, 0.941, 1)):
                lathe(
                    O,
                    [
                        (0.009, -w / 2),
                        (0.013, -w / 2 + 0.006),
                        (0.013, w / 2 - 0.006),
                        (0.009, w / 2),
                    ],
                    "Wbfe637",
                    11,
                    X,
                )
            for s in sides:
                ring((s * 0.014, 0, 0), 0.0156, 0.0015, iron, X, n=12, k=5)
            key = "Air_" + str(i)
            with part(key):
                ell(O, (0.009, 0.008, 0.009), "fffad1", n=10, m=6)
            oblique(key, X, [-0.017, 0.017], "slide")
            motions.append(key)
    with at(rot=(P / 2, 0, 0)):
        cutout([*rim_at(0.716, 0.079, 0.004, 0.047)], cuts, 0.041, toolyellow)
    for s in sides:
        box((0, 0, 0.047 + s * 0.04), (0.721, 0.056, 0.007), steel, 0.001)
        box((s * 0.366, 0, 0.047), (0.034, 0.058, 0.093), oil, 0.006)
        box((s * 0.369, 0, 0.047), (0.029, 0.06, 0.066), rubber, 0.003)
        for j in range(2):
            flat_panel(
                (s * 0.147, 0.0207 * (-1) ** j, 0.047),
                0.112,
                0.035,
                0.002,
                0.014,
                "eaba52",
                n=3,
            )
    note(clearance=motions)
    socket("Grip", (0.128, 0, 0.047))


def rim_at(w, h, r, z):
    return [(a, b + z) for a, b in rim(w, h, r, 3)]


def clamp():
    edit(
        "Drew a ribbed cast-iron G frame with a through-bored boss. A sliding swivel shoe feeds a threaded spindle with an offset T handle."
    )
    outline = [
        (0.048, 0.07),
        (-0.035, 0.067),
        (-0.065, 0.073),
        (-0.082, 0.095),
        (-0.093, 0.178),
        (-0.091, 0.23),
        (-0.077, 0.258),
        (-0.051, 0.274),
        (0.016, 0.28),
        (0.059, 0.27),
        (0.066, 0.259),
        (0.062, 0.245),
        (-0.021, 0.238),
        (-0.047, 0.223),
        (-0.053, 0.155),
        (-0.044, 0.121),
        (-0.027, 0.109),
        (0.047, 0.107),
    ]
    poly(outline, 0, 0.034, shop_red, F)
    for s in sides:
        tube(
            [(x, 0.017 * s, z) for x, z in outline] + [(0.048, 0.017 * s, 0.07)],
            0.004,
            ox_red,
            n=6,
        )
        tube(
            [
                (-0.009, 0.017 * s, 0.088),
                (-0.055, 0.017 * s, 0.09),
                (-0.067, 0.017 * s, 0.108),
                (-0.074, 0.017 * s, 0.208),
                (-0.064, 0.017 * s, 0.241),
                (-0.031, 0.017 * s, 0.256),
                (0.041, 0.017 * s, 0.26),
            ],
            0.0034,
            "e75943",
            n=6,
        )
    x = 0.069
    # Spindle bore must stay clear of both ribs where the head joins the web.
    box((x, 0, 0.254), (0.065, 0.059, 0.047), shop_red, 0.007)
    disk((x, 0, 0.229), 0.026, 0.008, gun, Z, n=13)
    lathe(
        (x, 0, 0.088),
        [
            (0.014, -0.026),
            (0.026, -0.026),
            (0.029, -0.022),
            (0.029, 0.021),
            (0.026, 0.026),
            (0.014, 0.026),
        ],
        shop_red,
        16,
        cap=False,
        closed=True,
    )
    with part("Feed", (x, 0, 0.155)):
        lathe(
            (x, 0, 0.155),
            [(0.009, -0.012), (0.027, -0.004), (0.028, 0.005), (0.025, 0.008)],
            gun,
            14,
        )
        disk((x, 0, 0.164), 0.025, 0.004, steel, Z, n=15)
        with part("Screw", (x, 0, 0.105)):
            cyl((x, 0, 0.085), 0.0105, 0.136, drop, n=11)
            thread((x, 0, 0.035), 0.0109, 15, 0.007, chrome, depth=0.00167)
            cyl((x, 0, 0.017), 0.017, 0.034, gun, n=11)
            cyl((x - 0.017, 0, 0.016), 0.005, 0.136, steel, X, n=9)
            for s in sides:
                cyl((x - 0.017 + s * 0.068, 0, 0.016), 0.009, 0.013, gun, X, n=9)
    motion("Feed", "y", [-0.024, 0.024], "slide")
    motion("Screw", "y")
    socket("Face", (x, 0, 0.225))
    note(clearance=["Feed"], drive_ratios={"Feed": {"Screw": 360 / 0.007}})
