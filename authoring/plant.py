"""Freight for the valley foundry and the municipal yard."""

from forms import *
from pods import skids
from frame_shop import tube_stock
from fieldwork import beech, chestnut
from sitecargo import safety, speedwell, oxide, hem, site_castor

jade = "407f72"
kiln = "bb4b32"
petrol = "314e60"
cement = "c1c1b7"
putty = "c2c5b2"
saffron = "e4a439"


def baseplate(w, d, c=gun):
    skids(w, d, c)
    for s in sides:
        for t in sides:
            x = s * (w * 0.5 - 0.079)
            y = t * (d * 0.5 - 0.082)
            disk((x, y, 0.176), 0.033, 0.012, iron, Z, n=10)
            bolt((x, y, 0.187), 0.017, Z, steel)


def instrument(p, r, angle=1.19, tint=ivory):
    with at(p, axes(F), r):
        lathe(
            O,
            [
                (0.71, -0.28),
                (0.971, -0.158),
                (0.989, 0.208),
                (0.961, 0.251),
                (0.789, 0.256),
                (0.786, 0.116),
            ],
            gun,
            24,
        )
        cyl((0, 0, 0.136), 0.825, 0.052, tint, n=24)
        for i in range(19):
            a = -pi * 0.208 + 1.416 * pi * i / 18
            with at(rot=(0, 0, a)):
                box(
                    (0.66, 0, 0.17),
                    (0.177 if i % 3 == 0 else 0.091, 0.03, 0.038),
                    cherry if i < 3 else ink,
                    0,
                )
        stick(
            (-0.193 * cos(angle), -0.193 * sin(angle), 0.194),
            (0.666 * cos(angle), 0.666 * sin(angle), 0.194),
            0.044,
            red,
            0.024,
            n=6,
        )
        disk((0, 0, 0.182), 0.096, 0.086, gun, Z, n=9)
        ring((0, 0, 0.209), 0.898, 0.061, chrome, n=24, k=6)


def flange(p, r, c=gun, axis=Z, nuts=6, hole=0.485):
    with at(p, axes(axis), r):
        lathe(
            O,
            [
                (hole, -0.12),
                (0.963, -0.119),
                (1, -0.082),
                (1, 0.098),
                (0.954, 0.141),
                (hole, 0.139),
            ],
            c,
            24,
            closed=True,
        )
        for t, u in circle(nuts):
            bolt((0.806 * t, 0.806 * u, 0.162), 0.086, Z, chrome)


def motor_block(p, r, length, c, rot=None, fins=10):
    """Cast housing with longitudinal cooling fins, split end shield, terminal cover."""
    with at(p, rot):
        h = length * 0.5
        lathe(
            O,
            [
                (r * 0.583, -h),
                (r * 0.872, -0.928 * h),
                (r * 0.898, -0.87 * h),
                (r * 0.89, h * 0.776),
                (r * 0.842, h * 0.936),
                (r * 0.622, h),
            ],
            c,
            24,
        )
        for j in range(fins):
            with at(rot=(0, 0, j * T / fins)):
                box(
                    (0.915 * r, 0, -0.027 * h),
                    (0.212 * r, 0.091 * r, 1.34 * h),
                    tone(c, 1.13),
                    0.008,
                )
        for s in sides:
            cyl((0, 0, h * 0.764 * s), 0.981 * r, 0.12 * h, tone(c, 0.79), n=24)
        with at((0, 0, -h)):
            cyl(O, r * 0.685, 0.025, iron, n=22)
            for k in range(4):
                ring((0, 0, -0.012), r * (0.159 + k * 0.147), 0.031 * r, c, n=16, k=5)
            for a in [0, 1.047, 2.094]:
                box((0, 0, -0.012), (r * 1.268, r * 0.066, 0.016), c, 0.004, (0, 0, a))
            disk(O, 0.172 * r, 0.046, chrome, Z, n=9)


def handwheel(p, r, c, axis=F, k=3, knob=False):
    with at(p, axes(axis)):
        ring(O, 0.929 * r, 0.079 * r, c, n=24, k=7)
        lathe(
            O,
            [
                (0.145 * r, -0.31 * r),
                (0.223 * r, -0.116 * r),
                (0.217 * r, 0.054 * r),
                (0.164 * r, 0.09 * r),
            ],
            c,
            14,
        )
        for j in range(k):
            with at(rot=(0, 0, T * j / k + 0.204)):
                stick(
                    (0.133 * r, 0, -0.064 * r),
                    (0.937 * r, 0, 0),
                    0.067 * r,
                    c,
                    0.045 * r,
                    n=7,
                )
        bolt((0, 0, r * 0.096), r * 0.113, Z, steel)
        if knob:
            with at((0.902 * r, 0.188 * r, 0.012 * r), scale=r):
                cyl((0, 0, 0.242), 0.065, 0.469, chrome, n=9)
                turned(
                    O,
                    [(0.073, 0.111), (0.114, 0.167), (0.119, 0.481), (0.088, 0.558)],
                    rubber,
                    12,
                )


def power_unit():
    baseplate(1.464, 1.015)
    for x in [-0.642, 0.642]:
        with at((x, 0, 0), SIDE):
            tube(
                [
                    (-0.43, 0.181, 0),
                    (-0.43, 1.004, 0),
                    (-0.409, 1.067, 0),
                    (-0.369, 1.084, 0),
                    (0.369, 1.084, 0),
                    (0.419, 1.069, 0),
                    (0.43, 1.002, 0),
                    (0.43, 0.18, 0),
                ],
                0.033,
                iron,
                10,
            )
            for y in [-0.43, 0.43]:
                cyl((y, 0.208, 0), 0.044, 0.091, saffron, Y, n=10)
            cyl((0, 1.084, 0), 0.04, 0.413, rubber, X, n=12)
    for s in sides:
        for z in [0.24, 0.817]:
            cyl((0, 0.42 * s, z), 0.025, 1.303, gun, X, n=10)
    press(
        (0, 0, 0.784),
        [
            (0, 1.143, 0.672, 0.079),
            (0.029, 1.184, 0.76, 0.087),
            (0.173, 1.174, 0.728, 0.097),
            (0.205, 1.069, 0.649, 0.091),
        ],
        saffron,
        n=6,
    )
    gasket((0, 0, 0.855), 1.189, 0.749, 0.099, 0.015, "b96d21", Z, n=5)
    turned(
        (0.298, -0.01, 0.982),
        [
            (0.087, 0),
            (0.114, 0.023),
            (0.109, 0.037),
            (0.059, 0.043),
            (0.082, 0.058),
            (0.08, 0.077),
        ],
        iron,
        20,
    )
    for j in range(10):
        with at((0.298, -0.01, 1.043), rot=(0, 0, T * j / 10)):
            box((0.08, 0, 0), (0.015, 0.023, 0.028), rubber, 0.004)
    flat_panel((-0.32, -0.039, 0.989), 0.302, 0.191, 0.014, 0.021, "e5d8b9", Z)
    digits((-0.323, -0.04, 0.998), "3500", 0.092, ink, Z)
    box((-0.284, 0, 0.497), (0.564, 0.521, 0.48), petrol, 0.061)
    motor_block((0.261, 0, 0.491), 0.264, 0.625, "526c75", (0, -pi / 2, 0), 14)
    for x in [-0.44, 0.365]:
        for s in sides:
            box((x, s * 0.181, 0.222), (0.209, 0.104, 0.109), iron, 0.013)
    with at((-0.251, -0.31, 0.528)):
        box(O, (0.669, 0.113, 0.429), iron, 0.023)
        flat_panel((0, -0.064, 0), 0.635, 0.394, 0.018, 0.017, "324253")
        instrument((-0.174, -0.095, 0.031), 0.108)
        for x in [0.037, 0.211]:
            with at((x, -0.087, 0.035)):
                disk(O, 0.067, 0.061, speedwell if x > 0.1 else red, n=16)
                disk((0, -0.035, 0), 0.053, 0.015, ink, n=14)
                for a in range(3):
                    disk(
                        (0.024 * cos(a * T / 3), -0.045, 0.024 * sin(a * T / 3)),
                        0.011,
                        0.007,
                        brass,
                        n=8,
                    )
        for j in range(3):
            box(
                (-0.241 + 0.058 * j, -0.081, -0.12),
                (0.041, 0.024, 0.026),
                [lamp, green, red][j],
                0.005,
            )
        box((0.102, -0.085, -0.115), (0.171, 0.028, 0.043), ivory, 0.004)
        for x in [0.037, 0.075, 0.114, 0.15]:
            box((x, -0.109, -0.116), (0.021, 0.024, 0.026), gun, 0.004)
        for s in sides:
            for t in sides:
                bolt((0.292 * s, -0.075, 0.173 * t), 0.009, Y, steel)
    with at((0.335, -0.237, 0.482)):
        disk(O, 0.208, 0.163, saffron, F, n=22)
        disk((0, -0.084, 0), 0.175, 0.021, ink, F, n=22)
        for r in [0.09, 0.131, 0.164]:
            ring((0, -0.093, 0), r, 0.009, gun, Y, n=21, k=5)
        for a in range(6):
            with at(rot=(0, a * T / 6, 0)):
                box((0.119, -0.098, 0), (0.142, 0.02, 0.011), gun, 0.004)
        disk((0, -0.104, 0), 0.062, 0.019, saffron, n=14)
        tube(
            [(0.049, -0.057, 0.156), (0.092, -0.079, 0.223), (0.198, -0.102, 0.241)],
            0.008,
            rubber,
            6,
        )
        cyl((0.201, -0.102, 0.244), 0.02, 0.149, rubber, Z, n=10)
    box((-0.319, 0.274, 0.522), (0.351, 0.179, 0.376), gun, 0.031)
    for j in range(7):
        box(
            (-0.342, 0.369, 0.398 + j * 0.043),
            (0.232, 0.052, 0.018),
            iron,
            0.004,
            (0.28, 0, 0),
        )
    tube(
        [
            (-0.169, 0.312, 0.645),
            (-0.052, 0.312, 0.646),
            (-0.033, 0.322, 0.531),
            (0.069, 0.322, 0.519),
        ],
        0.041,
        steel,
        9,
    )
    lathe(
        (0.095, 0.322, 0.519),
        [(0.052, -0.059), (0.059, 0.051), (0.036, 0.051), (0.036, -0.006)],
        gun,
        15,
        X,
    )
    for s in sides:
        tube(
            [
                (0.173, 0.155 * s, 0.349),
                (0.096, 0.32 * s, 0.299),
                (-0.293, 0.327 * s, 0.24),
                (-0.371, 0.269 * s, 0.359),
            ],
            0.015,
            rubber,
            n=7,
        )
    edit(
        "Built an open tubular frame around a finned alternator and stamped fuel tank. Separated intake, guarded exhaust and pull start, and gave the inset panel a meter and two keyed sockets"
    )


def compressor():
    baseplate(1.593, 0.936)
    z = 0.547
    with at((0, 0, z), rot=(0, pi / 2, 0)):
        lathe(
            O,
            [
                (0.051, -0.756),
                (0.163, -0.739),
                (0.241, -0.676),
                (0.278, -0.596),
                (0.286, -0.539),
                (0.286, 0.539),
                (0.279, 0.593),
                (0.238, 0.676),
                (0.152, 0.742),
                (0.063, 0.755),
            ],
            kiln,
            30,
        )
        for s in sides:
            ring((0, 0, 0.53 * s), 0.286, 0.009, oxide, n=28, k=6)
            cyl((0, 0, 0.753 * s), 0.041, 0.043, brass, n=8)
    for x in [-0.478, 0.478]:
        box((x, 0, 0.828), (0.123, 0.278, 0.113), gun, 0.017)
        for s in sides:
            box((x, 0.146 * s, 0.28), (0.14, 0.081, 0.203), kiln, 0.013)
            bolt((x, 0.184 * s, 0.221), 0.018, Y, steel)
    box((0, 0, 0.909), (1.25, 0.434, 0.076), iron, 0.011)
    # Two compressor heads set into a V with a shared crankcase.
    with at((-0.243, 0, 1.033)):
        disk(O, 0.184, 0.274, "455b70", F, n=20)
        disk((0, -0.152, 0), 0.126, 0.062, steel, F, n=16)
        for s in sides:
            with at(rot=(0, s * 0.576, 0)):
                cyl((0, 0, 0.284), 0.091, 0.312, gun, n=12)
                for j in range(6):
                    cyl((0, 0, 0.181 + 0.037 * j), 0.118, 0.021, steel, n=12)
                box((0, 0, 0.417), (0.212, 0.216, 0.089), iron, 0.009)
                for x in [-0.081, 0.081]:
                    for y in [-0.078, 0.078]:
                        bolt((x, y, 0.466), 0.015, Z, steel)
                cyl((0, 0, 0.48), 0.043, 0.089, brass, n=8)
        handwheel((0, -0.213, 0), 0.139, petrol, F, 6)
    motor_block((0.366, 0.001, 1.132), 0.183, 0.414, speedwell, (pi / 2, 0, 0), 12)
    box((0.366, 0.051, 0.968), (0.266, 0.242, 0.099), speedwell, 0.01)
    with at((0.366, -0.204, 1.133)):
        disk(O, 0.064, 0.081, gun, n=16)
        bolt((0, -0.051, 0), 0.022, Y, brass)
    # Tangent belt paths straddle the two sheaves.
    path = [
        (0.366 + 0.057 * cos(a), -0.214, 1.133 + 0.057 * sin(a))
        for a in [-1.277 + 0.219 * j for j in range(15)]
    ]
    path += [
        (-0.243 + 0.132 * cos(a), -0.213, 1.033 + 0.132 * sin(a))
        for a in [1.858 + 0.226 * j for j in range(14)]
    ]
    strip(path + [path[0]], 0.034, 0.009, rubber, Y)
    tube(
        [
            (-0.526, 0, 1.464),
            (-0.506, 0, 1.59),
            (-0.427, 0, 1.632),
            (-0.035, 0, 1.632),
            (0.021, 0, 1.596),
            (0.041, 0, 1.453),
        ],
        0.021,
        copper,
        n=10,
    )
    tube(
        [
            (-0.072, 0, 1.628),
            (-0.057, 0.194, 1.581),
            (0.131, 0.249, 1.344),
            (0.107, 0.231, 0.8),
            (0.109, 0.174, 0.763),
        ],
        0.022,
        copper,
        9,
    )
    tube(
        [(-0.592, -0.134, 0.704), (-0.623, -0.228, 0.78), (-0.62, -0.262, 1.057)],
        0.021,
        brass,
        9,
    )
    instrument((-0.621, -0.271, 1.135), 0.104, 2.274)
    disk((-0.625, -0.28, 0.963), 0.043, 0.103, brass, n=8)
    handwheel((-0.625, -0.349, 0.966), 0.073, red)
    for j in range(4):
        ring((0.628 + 0.033 * j, 0.108, 0.896), 0.206, 0.018, rubber, X, n=22, k=6)
    cyl((0.653, 0.108, 1.094), 0.039, 0.319, gun, X, n=12)
    tube(
        [
            (0.714, -0.099, 0.933),
            (0.736, -0.234, 0.754),
            (0.618, -0.26, 0.579),
            (0.578, -0.254, 0.411),
        ],
        0.019,
        rubber,
        7,
    )
    stick((0.578, -0.254, 0.411), (0.544, -0.254, 0.351), 0.029, brass, n=8)
    flat_panel((0, -0.283, 0.542), 0.496, 0.167, 0.025, 0.036, ivory)
    digits((0, -0.298, 0.54), "250", 0.114, petrol)
    edit(
        "Rolled a welded receiver under a V twin compressor. Linked the motor sheave with a flat belt, looped copper over both heads and coiled the air hose on a bracket beside the pressure regulator"
    )


def switch_plate(p, which=0):
    with at(p):
        flat_panel(O, 0.174, 0.082, 0.027, 0.013, petrol)
        for s in sides:
            disk((s * 0.044, -0.013, 0), 0.03, 0.031, iron, n=12)
            disk((s * 0.044, -0.029, 0), 0.024, 0.028, red if s < 0 else mint, n=12)
        if which:
            digits((0, -0.019, 0.075), str(which), 0.052, ivory)


def turning_center():
    baseplate(2.349, 1.011)
    for x, w in [(-0.79, 0.623), (0.823, 0.462)]:
        with at((x, 0, 0.174)):
            press(
                O,
                [
                    (0, w + 0.064, 0.691, 0.046),
                    (0.069, w + 0.055, 0.681, 0.048),
                    (0.113, w, 0.631, 0.046),
                    (0.543, w, 0.631, 0.046),
                    (0.578, w + 0.023, 0.657, 0.046),
                ],
                jade,
            )
            flat_panel((0, -0.32, 0.323), w - 0.065, 0.398, 0.031, 0.026, "305f5c")
            flat_panel((0, -0.338, 0.323), w - 0.091, 0.379, 0.016, 0.023, jade)
            for z in [0.203, 0.406]:
                box((-0.5 * w + 0.069, -0.352, z), (0.026, 0.029, 0.071), gun, 0.006)
            for z in [0.241, 0.285, 0.329, 0.373]:
                box(
                    (0, -0.353, z),
                    (w * 0.483, 0.034, 0.013),
                    petrol,
                    0.004,
                    (0.284, 0, 0),
                )
            disk((0.5 * w - 0.101, -0.362, 0.461), 0.019, 0.039, chrome, n=10)
    # Raised ways over a continuous return pan.
    press(
        (0, 0, 0.748),
        [
            (-0.009, 2.166, 0.697, 0.077),
            (0.074, 2.277, 0.804, 0.104),
            (0.074, 2.21, 0.743, 0.088),
            (0.034, 2.145, 0.681, 0.066),
        ],
        "385358",
    )
    for s in sides:
        tube_stock((0, s * 0.176, 0.836), 2.124, 0.111, 0.119, 0.018, iron, X)
        box((0, s * 0.176, 0.905), (2.123, 0.126, 0.027), chrome, 0.005)
    cyl((-0.04, -0.317, 0.849), 0.029, 1.953, steel, X, n=14)
    tube(
        [
            (
                i * 0.023 / 9 - 0.886,
                -0.317 + 0.028 * cos(T * i / 9),
                0.849 + 0.028 * sin(T * i / 9),
            )
            for i in range(658)
        ],
        0.006,
        gun,
        n=4,
    )
    for x in [-0.958, 0.922]:
        box((x, -0.288, 0.838), (0.117, 0.163, 0.126), jade, 0.013)
    with at((-0.819, 0, 0.912)):
        press(
            O,
            [
                (0, 0.513, 0.588, 0.064),
                (0.06, 0.529, 0.599, 0.062),
                (0.433, 0.501, 0.567, 0.069),
                (0.492, 0.486, 0.548, 0.071),
                (0.51, 0.463, 0.51, 0.071),
            ],
            jade,
        )
        box((0, 0, 0.516), (0.481, 0.536, 0.037), putty, 0.013)
        switch_plate((-0.026, -0.301, 0.127))
        for x in [-0.136, 0.094]:
            disk((x, -0.282, 0.311), 0.081, 0.043, gun)
            stick((x, -0.298, 0.311), (x + 0.064, -0.371, 0.365), 0.013, chrome)
            ell((x + 0.064, -0.371, 0.365), 0.028, rubber, n=9)
        for j in range(5):
            box((-0.247, 0, 0.178 + j * 0.048), (0.041, 0.289, 0.026), petrol, 0.005)
        disk((0.256, 0, 0.283), 0.173, 0.047, gun, X, n=20)
    z = 1.195
    with part("Chuck", (-0.536, 0, z)), at((-0.535, 0, z), SIDE):
        lathe(
            O,
            [
                (0.136, 0),
                (0.181, 0.009),
                (0.181, 0.112),
                (0.169, 0.129),
                (0.083, 0.129),
                (0.075, 0.124),
            ],
            steel,
            26,
        )
        for j in range(3):
            with at(rot=(0, 0, j * T / 3 + 0.072)):
                box((0.109, 0, 0.146), (0.122, 0.055, 0.055), gun, 0.007)
                box((0.08, 0, 0.172), (0.076, 0.051, 0.065), iron, 0.005)
                bolt((0.136, 0, 0.174), 0.012, Z, chrome)
                disk((0.182, 0, 0.058), 0.017, 0.009, ink, X, n=6)
        lathe(
            O,
            [
                (0.065, 0.127),
                (0.067, 0.339),
                (0.061, 0.362),
                (0.06, 0.652),
                (0.048, 0.674),
                (0.048, 0.923),
                (0.059, 0.929),
                (0.057, 1.084),
                (0.041, 1.098),
            ],
            brass,
            18,
        )
    motion("Chuck", "x")
    with at((0.846, 0, 0.919)):
        box(O, (0.406, 0.481, 0.077), petrol, 0.013)
        press(
            O,
            [
                (0.026, 0.357, 0.414, 0.098),
                (0.143, 0.328, 0.306, 0.077),
                (0.31, 0.301, 0.268, 0.079),
                (0.373, 0.26, 0.201, 0.064),
            ],
            jade,
        )
        disk((-0.194, 0, 0.276), 0.086, 0.173, steel, X)
        stick((-0.281, 0, 0.276), (-0.231, 0, 0.276), 0.005, gun, 0.063, 13)
        cyl((-0.167, 0, 0.276), 0.114, 0.025, petrol, X)
        cyl((0.191, 0, 0.276), 0.03, 0.139, chrome, X)
        handwheel((0.27, 0, 0.276), 0.097, iron, X, 3, True)
        stick((0.062, -0.127, 0.276), (0.059, -0.216, 0.39), 0.017, chrome)
        ell((0.059, -0.216, 0.39), 0.024, rubber)
    with part("Saddle", (0, 0, 0.9192)):
        box((0, 0, 0.9572), (0.328, 0.55, 0.077), jade, 0.008)
        box((0, -0.115, 0.989), (0.277, 0.51, 0.065), gun, 0.008)
        box((0, -0.367, 0.949), (0.258, 0.069, 0.112), jade, 0.017)
        with part("Traverse", (0, -0.428, 0.932)):
            handwheel((0, -0.432, 0.932), 0.093, iron, F, 3, True)
            disk((0, -0.414, 0.932), 0.031, 0.043, chrome)
        box((0, -0.181, 1.081), (0.212, 0.181, 0.139), iron, 0.011)
        box((0, -0.187, 1.164), (0.221, 0.187, 0.045), steel, 0.005)
        for i in [-0.069, 0.069]:
            for j in [-0.227, -0.139]:
                bolt((i, j, 1.189), 0.014, Z, iron)
        stick((0, -0.181, 1.189), (0.144, -0.249, 1.266), 0.014, steel)
        ell((0.144, -0.249, 1.266), 0.023, rubber)
        box((-0.058, -0.106, 1.135), (0.04, 0.091, 0.034), "846034", 0.004)
    motion("Saddle", "x", [-0.193, 0.426], "slide")
    motion("Traverse", "z")
    note(
        clearance=["Saddle", "Chuck", "Traverse"],
        drive_ratios={"Saddle": {"Traverse": -360 / 0.136}},
    )
    edit(
        "Separated the headstock, tailstock, ways and saddle around a stepped brass blank. The three-jaw chuck turns in its own bearing. A rack-driven handwheel follows the moving tool carriage"
    )


def drill_press():
    baseplate(0.962, 0.949)
    # Rear toothed column, sliding quill within the head and a slotted work rest.
    x = 0
    y = 0.27
    turned(
        (x, y, 0),
        [
            (0.151, 0.17),
            (0.163, 0.206),
            (0.153, 0.238),
            (0.097, 0.289),
            (0.089, 1.61),
            (0.121, 1.632),
        ],
        steel,
        20,
    )
    for t in range(22):
        box((0.091, y, 0.361 + 0.0525 * t), (0.036, 0.049, 0.038), gun, 0.006)
    with at((0, 0.23, 0.83)):
        cyl((0, 0, -0.037), 0.153, 0.193, jade, n=18)
        box((0, -0.164, -0.063), (0.205, 0.412, 0.129), jade, 0.023)
        stick((0.117, 0, 0.031), (0.19, -0.029, 0.12), 0.016, steel)
        ell((0.19, -0.029, 0.12), 0.027, rubber)
        cyl((0.184, 0, -0.056), 0.023, 0.197, steel, X)
        handwheel((0.278, 0, -0.056), 0.111, iron, X, 3, True)
    y = -0.141
    with at((0, y, 0.858)):
        cutout(
            list(rim(0.638, 0.505, 0.054)),
            [oval(0, 0, 0.049)]
            + [
                [(a + x, b + t * 0.138) for a, b in rim(0.17, 0.039, 0.018)]
                for t in sides
                for x in [-0.141, 0.141]
            ],
            0.068,
            gun,
        )
        for s in sides:
            box((s * 0.245, 0, -0.051), (0.059, 0.381, 0.076), jade, 0.008)
        for j in range(21):
            box(
                (-0.279 + 0.0279 * j, -0.227, 0.035),
                (0.003, 0.031 if j % 5 == 0 else 0.022, 0.005),
                cream,
                0,
            )
    box((0, 0.224, 1.611), (0.443, 0.446, 0.318), jade, 0.077)
    with at((0, y, 1.51)):
        lathe(
            O,
            [
                (0.084, -0.021),
                (0.144, -0.021),
                (0.159, 0.014),
                (0.155, 0.263),
                (0.187, 0.321),
                (0.167, 0.424),
                (0.084, 0.424),
            ],
            jade,
            24,
            closed=True,
        )
        lathe(
            O,
            [(0.066, -0.054), (0.143, -0.054), (0.148, 0.037), (0.066, 0.037)],
            gun,
            20,
            closed=True,
        )
        switch_plate((0, -0.168, 0.154))
        for s in sides:
            box((s * 0.158, 0.067, 0.179), (0.081, 0.269, 0.223), jade, 0.026)
        cyl((0.237, 0, 0.178), 0.05, 0.089, gun, X)
        with part("Feed", (0.282, 0, 0.178)):
            disk((0.317, 0, 0.178), 0.084, 0.068, gun, X)
            for j in range(3):
                a = 0.329 + j * T / 3
                p = (0.365, 0.248 * cos(a), 0.178 + 0.248 * sin(a))
                stick((0.336, 0, 0.178), p, 0.012, chrome, n=9)
                ell(p, 0.034, red, n=10)
            bolt((0.352, 0, 0.178), 0.027, X, brass)
    press(
        (0, 0.052, 1.832),
        [
            (0, 0.489, 0.808, 0.163),
            (0.046, 0.528, 0.846, 0.181),
            (0.154, 0.504, 0.831, 0.18),
            (0.186, 0.443, 0.769, 0.161),
        ],
        "36675d",
    )
    gasket((0, 0.052, 1.881), 0.524, 0.849, 0.184, 0.011, putty, Z)
    for j in range(6):
        flat_panel(
            (0, 0.106 + 0.04 * j, 2.017), 0.247, 0.018, 0.011, 0.007, petrol, Z, n=2
        )
    with part("Quill", (0, y, 1.38)):
        cyl((0, y, 1.556), 0.065, 0.37, chrome, n=16)
        with part("Chuck", (0, y, 1.314)), at((0, y, 1.314)):
            turned(
                O,
                [(0.034, -0.098), (0.081, -0.057), (0.089, 0.032), (0.07, 0.056)],
                gun,
                20,
            )
            for j in range(13):
                with at(rot=(0, 0, T * j / 13)):
                    box((0.085, 0, -0.008), (0.011, 0.009, 0.071), steel, 0.002)
            cyl((0, 0, -0.186), 0.014, 0.236, iron, n=12)
            for s in sides:
                tube(
                    [
                        (
                            0.012 * s * cos(k * 0.736),
                            0.012 * s * sin(k * 0.736),
                            -0.293 + 0.006 * k,
                        )
                        for k in range(26)
                    ],
                    0.006,
                    steel,
                    5,
                )
    motion("Quill", "y", [-0.115, 0], "slide")
    motion("Feed", "x", [-105, 0])
    motion("Chuck", "y")
    note(
        clearance=["Quill", "Feed", "Chuck"],
        drive_ratios={"Quill": {"Feed": 105 / 0.115}},
    )
    edit(
        "Bored the feed housing around a moving quill and fluted bit. Recut the work rest with five open slots and a depth rule, added a toothed standard and linked the three feed handles to the stroke"
    )


def mortar_mixer():
    baseplate(1.403, 1.28)
    pivot = (0, 0, 1.077)
    for s in sides:
        for t in sides:
            beam(
                (0.609 * s, 0.504 * t, 0.176),
                (0.649 * s, 0.046 * t, 0.983),
                0.083,
                petrol,
                0.011,
            )
            box((s * 0.607, 0.499 * t, 0.191), (0.132, 0.16, 0.063), gun, 0.014)
        with at((s * 0.647, 0, pivot[2]), SIDE):
            cutout(
                list(rim(0.226, 0.202, 0.064)), [oval(0, 0, 0.055, n=16)], 0.118, iron
            )
            flange((0, 0, s * 0.059), 0.098, gun, (0, 0, s), 4, 0.548)
    with part("Tip", pivot), at(pivot):
        for s in sides:
            cyl((0.662 * s, 0, 0), 0.043, 0.235, chrome, X, n=16)
            disk((0.769 * s, 0, 0), 0.072, 0.04, saffron, X, n=12)
        with at(rot=(1.083, 0, 0)):
            for s in sides:
                beam((0.562 * s, 0, 0), (0.562 * s, 0, -0.345), 0.043, petrol, 0.007)
                beam(
                    (0.562 * s, 0, -0.337), (0.496 * s, 0, -0.598), 0.046, petrol, 0.007
                )
                box((0.562 * s, 0, 0), (0.038, 0.113, 0.15), petrol, 0.011)
                bolt((0.573 * s, 0, 0.05), 0.016, X, chrome)
            box((0, 0, -0.619), (1.061, 0.134, 0.097), petrol, 0.023)
            motor_block((0, 0, -0.69), 0.196, 0.189, "486777", fins=12)
            cyl((0, 0, -0.55), 0.069, 0.126, steel, n=14)
            with part("Bowl"):
                turned(
                    O,
                    [
                        (0.112, -0.483),
                        (0.264, -0.47),
                        (0.411, -0.367),
                        (0.49, -0.207),
                        (0.497, -0.057),
                        (0.5, 0.146),
                        (0.488, 0.183),
                        (0.343, 0.556),
                        (0.34, 0.608),
                        (0.348, 0.629),
                        (0.332, 0.644),
                        (0.306, 0.631),
                        (0.305, 0.585),
                        (0.307, 0.545),
                        (0.454, 0.158),
                        (0.454, -0.108),
                        (0.414, -0.241),
                        (0.307, -0.368),
                        (0.19, -0.412),
                    ],
                    "ee8226",
                    36,
                )
                for z, r in [(-0.169, 0.497), (0.145, 0.501), (0.606, 0.341)]:
                    ring((0, 0, z), r, 0.017, oxide, Z, n=32, k=6)
                for k in range(3):
                    with at(rot=(0, 0, k * T / 3)):
                        strip(
                            [
                                (0.339, -0.107, -0.324),
                                (0.395, -0.041, -0.131),
                                (0.398, 0.025, 0.115),
                                (0.29, 0.098, 0.401),
                            ],
                            0.133,
                            0.026,
                            "b85c26",
                            X,
                        )
                        for h in [-0.08, 0.019, 0.117]:
                            bolt((0.493, 0, h), 0.014, X, gun)
                lathe(
                    O,
                    [
                        (0.494, -0.109),
                        (0.517, -0.098),
                        (0.517, -0.021),
                        (0.494, -0.011),
                    ],
                    gun,
                    32,
                    closed=True,
                )
                for j in range(36):
                    with at(rot=(0, 0, j * T / 36)):
                        box((0.521, 0, -0.06), (0.022, 0.037, 0.062), iron, 0.003)
                socket("Pour", (0, 0, 0.63))
            oblique("Bowl", Z)
    with part("TipWheel", (0.804, 0, pivot[2])):
        handwheel((0.878, 0, pivot[2]), 0.281, petrol, X, 5, True)
        cyl((0.833, 0, pivot[2]), 0.036, 0.085, chrome, X)
    motion("Tip", "x", [-23, 64])
    motion("TipWheel", "x")
    note(drive_ratios={"Tip": {"TipWheel": -6}}, clearance=["Bowl", "Tip", "TipWheel"])
    edit(
        "Rolled a hollow mixing bowl with an open lip, three internal fins and geared band. The bowl spins on its own inclined shaft as the carrying frame tips. Geared the side wheel to the tipping angle"
    )


def gate_valves():
    baseplate(1.582, 1.029)
    for x in [-0.527, 0.527]:
        for s in sides:
            box((x, s * 0.17, 0.287), (0.114, 0.098, 0.232), petrol, 0.017)
        box((x, 0, 0.347), (0.091, 0.411, 0.063), petrol, 0.013)
    with at((0, 0.03, 0.486)):
        lathe(
            O,
            [(0.131, -0.779), (0.189, -0.779), (0.189, 0.779), (0.131, 0.779)],
            speedwell,
            26,
            X,
            closed=True,
        )
        for s in sides:
            flange((0.749 * s, 0, 0), 0.252, petrol, (s, 0, 0), 8, 0.518)
    moves = []
    for i, x in enumerate([-0.483, 0, 0.483]):
        hand = "Valve_" + str(i + 1)
        moves.append(hand)
        with at((x, 0, 0.486)):
            z = 1.067 - 0.486 + 0.079 * (i == 1)
            c = [kiln, saffron, speedwell][i]
            cyl((0, 0, 0.209), 0.151, 0.282, speedwell, n=16, r2=0.13)
            flange((0, 0, 0.348), 0.169, petrol, Z, nuts=6)
            lathe(
                O,
                [
                    (0.062, 0.334),
                    (0.149, 0.359),
                    (0.137, 0.414),
                    (0.095, 0.458),
                    (0.071, z - 0.109),
                    (0.0246, z - 0.098),
                    (0.0246, 0.393),
                ],
                speedwell,
                16,
                closed=True,
            )
            lathe(
                O,
                [
                    (0.026, z - 0.147),
                    (0.071, z - 0.147),
                    (0.078, z - 0.106),
                    (0.057, z - 0.069),
                    (0.025, z - 0.069),
                ],
                brass,
                14,
                closed=True,
            )
            with part(hand, (0, 0, z)):
                cyl((0, 0, z - 0.085), 0.023, 0.156, chrome, n=12)
                handwheel((0, 0, z), 0.196, c, Z, k=5)
                for k in range(5):
                    with at(rot=(0, 0, k * T / 5 + 0.204)):
                        ell((0.184, 0, z), (0.025, 0.033, 0.024), c, n=9)
            motion(hand, "y")
            lathe(
                (0, -0.251, 0),
                [
                    (0.046, -0.096),
                    (0.112, -0.094),
                    (0.113, 0.116),
                    (0.066, 0.124),
                    (0.062, -0.043),
                ],
                petrol,
                16,
                F,
            )
            flange((0, -0.356, 0), 0.159, speedwell, F, 6, 0.412)
            cyl((0, -0.234, 0.191), 0.029, 0.223, brass, n=8)
            instrument((0, -0.261, 0.338), 0.103, [0.468, 2.244, 1.716][i])
            with at((0, -0.176, 0.157)):
                flat_panel(O, 0.107, 0.064, 0.044, 0.019, ivory)
                digits((0, -0.026, 0), str(i + 1), 0.05, ink)
            socket("Outlet_" + str(i + 1), (0, -0.386, 0))
    note(clearance=moves)
    edit(
        "Opened the header through both end flanges, seated three numbered outlets on it and added a pressure dial to each takeoff. Individual handwheels sit on their own brass glands"
    )


def furnace():
    baseplate(1.36, 1.261)
    for s in sides:
        for t in sides:
            box((s * 0.428, t * 0.409, 0.259), (0.149, 0.132, 0.188), iron, 0.019)
        box((s * 0.475, 0, 0.923), (0.147, 0.997, 1.24), oxide, 0.023)
        for h in [0.389, 1.489]:
            box((0.547 * s, 0, h), (0.038, 1.014, 0.109), "873525", 0.008)
            for y in row(4, 0.293):
                bolt((0.571 * s, y, h), 0.014, X, gun)
        for y in row(5, 0.142):
            box((s * 0.55, y, 0.918), (0.035, 0.042, 0.861), kiln, 0.007)
    box((0, 0.431, 0.924), (0.976, 0.153, 1.228), oxide, 0.018)
    box((0, 0, 0.476), (1.041, 0.995, 0.338), oxide, 0.019)
    box((0, 0, 1.459), (1.106, 1.011, 0.198), kiln, 0.021)
    with at((0, -0.483, 1.005), axes(F)):
        cutout(list(rim(1.083, 0.841, 0.027)), [oval(0, 0, 0.331, n=32)], 0.088, kiln)
        lathe(
            O,
            [
                (0.331, -0.196),
                (0.397, -0.031),
                (0.409, 0.041),
                (0.409, 0.068),
                (0.334, 0.066),
            ],
            iron,
            32,
            closed=True,
        )
        for j in range(14):
            with at(rot=(0, 0, j * T / 14)):
                bolt((0.375, 0, 0.067), 0.017, Z, steel)
    for x in row(7, 0.097):
        box((x, -0.038, 0.665), (0.061, 0.803, 0.057), iron, 0.006)
    for j in range(67):
        x = rng().uniform(-0.346, 0.346)
        y = rng().uniform(-0.427, 0.306)
        z = 0.71 + 0.039 * sin(j)
        ell(
            (x, y, z),
            (0.079, 0.081, 0.077),
            rng().choice(["6b3830", "Lef6022", "Lfb9913", "b34725", coal]),
            (0.236, 0.493, j),
            n=6,
            m=4,
        )
    box((0, 0.344, 1.015), (0.733, 0.028, 0.663), "Lff7c2c", 0.005)
    for y in [-0.09, 0.127]:
        for x in [-0.217, 0.067, 0.245]:
            with at((x, y, 0.773), scale=rng().uniform(0.63, 1.132)):
                turned(
                    O,
                    [
                        (0.107, 0),
                        (0.097, 0.069),
                        (0.078, 0.145),
                        (0.071, 0.184),
                        (0.012, 0.303),
                    ],
                    "Lfc8817",
                    10,
                    lambda a, r, z, k: (
                        r * cos(a) + 0.033 * sin(k * 1.94),
                        r * sin(a),
                        z,
                    ),
                    lambda a, r, z, k: mix("ffe286", "e53d14", k / 4),
                )
    for x in row(6, 0.125):
        box((x, 0.313, 1.014), (0.065, 0.068, 0.599), oxide, 0.009)
    for s in sides:
        box((-0.449, -0.557, 1.005 + 0.219 * s), (0.161, 0.149, 0.062), gun, 0.009)
        cyl((-0.451, -0.625, 1.005 + 0.219 * s), 0.036, 0.084, iron, n=12)
    with part("Firedoor", (-0.451, -0.625, 1.005)):
        with at((0, -0.624, 1.005)):
            box((-0.384, 0, 0), (0.128, 0.056, 0.156), gun, 0.013)
            cyl((-0.451, 0, 0), 0.027, 0.351, gun, n=12)
            with at(rot=axes(F)):
                cutout(oval(0, 0, 0.386, n=32), [oval(0, 0, 0.214, n=26)], 0.091, iron)
                ring((0, 0, 0.046), 0.347, 0.021, gun, Z, n=30, k=6)
                disk((0, 0, -0.021), 0.219, 0.019, "Gff9530", Z, n=24)
                for x in row(5, 0.073):
                    box((x, 0, 0.027), (0.023, 0.452, 0.025), gun, 0.008)
                for y in [-0.124, 0.124]:
                    box((0, y, 0.049), (0.423, 0.028, 0.021), gun, 0.004)
            tube(
                [
                    (0.289, -0.047, -0.122),
                    (0.376, -0.134, -0.114),
                    (0.377, -0.133, 0.105),
                    (0.299, -0.033, 0.119),
                ],
                0.021,
                steel,
                8,
            )
            cyl((0.375, -0.134, 0), 0.03, 0.183, rubber)
    motion("Firedoor", "y", [-96, 0])
    note(clearance=["Firedoor"])
    box((0, -0.515, 0.462), (0.827, 0.067, 0.228), petrol, 0.013)
    for x in row(7, 0.099):
        flat_panel((x, -0.55, 0.46), 0.069, 0.128, 0.013, 0.029, ink)
    cyl((0.242, 0.157, 1.574), 0.263, 0.097, gun, n=20)
    lathe(
        (0.242, 0.157, 1.571),
        [
            (0.216, 0.014),
            (0.147, 0.123),
            (0.145, 0.43),
            (0.174, 0.476),
            (0.124, 0.477),
            (0.123, 0.043),
        ],
        iron,
        24,
        closed=True,
    )
    ring((0.242, 0.157, 1.927), 0.15, 0.01, gun, Z, n=22, k=6)
    for z in [0.614, 1.297]:
        box((0, 0.518, z), (0.813, 0.048, 0.064), iron, 0.008)
        for x in [-0.366, 0.366]:
            bolt((x, 0.543, z), 0.018, Y, steel)
    with at((0, 0.515, 0.957), rot=(0, 0, pi)):
        flat_panel(O, 0.662, 0.58, 0.049, 0.052, "8b3729")
        flat_panel((0, -0.024, 0), 0.621, 0.531, 0.033, 0.036, kiln)
        for z in row(5, 0.052):
            box(
                (0, -0.059, z + 0.069), (0.472, 0.054, 0.028), iron, 0.005, (0.37, 0, 0)
            )
        flat_panel((0, -0.054, -0.161), 0.259, 0.104, 0.023, 0.018, brass)
        digits((0, -0.068, -0.16), "1896", 0.072, ink)
    edit(
        "Built a lined firebox behind a hinged ring door with heat glass and grate bars. Set the glow behind cast ribs, shaped a smoke collar and bore and opened an ash register beneath the sill"
    )


def steam_receiver():
    baseplate(1.739, 1.276)
    z = 0.827
    tank = "M799aa0"
    with at((0, 0, z)):
        lathe(
            O,
            [
                (0.11, -0.794),
                (0.249, -0.769),
                (0.394, -0.706),
                (0.459, -0.615),
                (0.473, -0.512),
                (0.473, 0.512),
                (0.459, 0.615),
                (0.39, 0.709),
                (0.236, 0.778),
                (0.134, 0.792),
            ],
            tank,
            32,
            X,
        )
        for s in sides:
            x = s * 0.476
            with at((x, 0, 0), SIDE):
                cutout(
                    [
                        (-0.45, -0.662),
                        (0.45, -0.662),
                        (0.37, -0.234),
                        (0.294, -0.234),
                        (0.186, -0.355),
                        (0, -0.384),
                        (-0.186, -0.355),
                        (-0.294, -0.234),
                        (-0.37, -0.234),
                    ],
                    [],
                    0.112,
                    petrol,
                )
                lathe(
                    O,
                    [
                        (0.465, -0.042),
                        (0.481, -0.04),
                        (0.488, -0.018),
                        (0.488, 0.024),
                        (0.483, 0.046),
                        (0.468, 0.044),
                    ],
                    iron,
                    32,
                    closed=True,
                )
                for t in range(14):
                    with at(rot=(0, 0, t * T / 14)):
                        disk((0.487, 0, 0), 0.017, 0.019, brass, X, n=9)
                for dy in [-0.414, 0.414]:
                    bolt((dy, -0.506, s * 0.059), 0.018, Z, chrome)
            flange((s * 0.793, 0, 0), 0.178, copper, (s, 0, 0), 8)
            disk((s * 0.783, 0, 0), 0.095, 0.056, gun, X, n=18)
    # A pair of gauges and a guarded sight glass.
    for x, t in [(-0.306, 0.72), (-0.066, 1.563)]:
        tube(
            [(x, -0.381, 0.99), (x, -0.479, 0.977), (x, -0.497, 1.071)], 0.021, brass, 9
        )
        instrument((x, -0.511, 1.153), 0.104, t)
    for z1 in [0.601, 1.035]:
        disk((0.276, -0.434, z1), 0.047, 0.19, brass, n=10)
        disk((0.276, -0.517, z1), 0.061, 0.048, copper, Z, n=12)
    cyl((0.276, -0.519, 0.82), 0.037, 0.41, "Ga7e7f4", n=14)
    cyl((0.276, -0.519, 0.742), 0.026, 0.259, "W58b6c9", n=12)
    for x in [0.228, 0.324]:
        cyl((x, -0.519, 0.82), 0.008, 0.397, brass, n=6)
    # Steam loop over the tank. Threaded valve spindle and cast wheel.
    tube(
        [
            (-0.407, 0.086, 1.215),
            (-0.407, 0.086, 1.493),
            (-0.351, 0.086, 1.558),
            (-0.29, 0.086, 1.579),
            (0.312, 0.086, 1.579),
            (0.366, 0.086, 1.524),
            (0.366, 0.086, 1.233),
        ],
        0.043,
        copper,
        12,
    )
    for x in [-0.407, 0.366]:
        flange((x, 0.086, 1.299), 0.119, gun, Z, 6, 0.38)
    with at((0.073, 0.086, 1.579)):
        ell(O, (0.111, 0.09, 0.095), brass)
        for s in sides:
            cyl((s * 0.106, 0, 0), 0.069, 0.038, brass, X, n=8)
        lathe(
            O,
            [(0.026, 0.059), (0.058, 0.071), (0.057, 0.12), (0.022, 0.128)],
            gun,
            16,
            closed=True,
        )
        with part("Steam", (0, 0, 0.181)):
            handwheel((0, 0, 0.181), 0.158, kiln, Z, 5)
            cyl((0, 0, 0.143), 0.0196, 0.091, chrome, n=12)
    motion("Steam", "y")
    note(clearance=["Steam"])
    with at((0, 0.413, 1.169), rot=(0, 0, pi)):
        tube(
            [
                (-0.239, 0.061, -0.194),
                (-0.238, -0.103, -0.122),
                (-0.153, -0.115, -0.041),
                (0.288, -0.122, -0.038),
                (0.351, -0.017, -0.153),
            ],
            0.019,
            brass,
            n=8,
        )
    edit(
        "Gave the boiler a riveted pressure shell with dished ends, relief ports and contoured cradles. Connected the copper return over the crown, protected a partly filled sight glass and separated the steam control"
    )


def outdoor_transformer():
    baseplate(1.531, 1.216)
    c = "6a8070"
    press(
        O,
        [
            (0.169, 1.026, 0.847, 0.091),
            (0.238, 1.096, 0.947, 0.093),
            (1.24, 1.098, 0.946, 0.091),
            (1.299, 1.119, 0.969, 0.084),
        ],
        c,
        n=5,
    )
    for z in [0.245, 1.272]:
        flat_panel((0, 0, z), 1.223, 1.057, 0.068, 0.11, "46594f", Z, n=5)
        for s in sides:
            for x in row(5, 0.252):
                bolt((x, 0.494 * s, z + 0.043), 0.017, Z, chrome)
    for s in sides:
        for z in [0.378, 1.138]:
            cyl((s * 0.574, 0, z), 0.039, 0.76, gun, Y, n=12)
        for i, y in enumerate(row(10, 0.079)):
            with at((0.573 * s, y, 0.755)):
                box(
                    (0, 0, 0),
                    (0.25, 0.026, 0.831),
                    tone(c, 0.921 if i % 3 else 0.967),
                    0.008,
                )
                box((0.104 * s, 0, 0), (0.034, 0.041, 0.788), tone(c, 1.12), 0.006)
        with at((s * 0.45, 0.345, 1.346), axes(F)):
            cutout(
                list(rim(0.145, 0.19, 0.047)), [oval(0, 0.026, 0.034, n=12)], 0.051, gun
            )
    for j, (y, count) in enumerate([(-0.158, 3), (0.168, 4)]):
        for k, x in enumerate(row(count, 0.369 if count == 3 else 0.26)):
            h = 0.411 if j == 0 else 0.264
            r = 0.082 if not j else 0.058
            with at((x, y, 1.315)):
                flange(O, r * 1.316, gun, Z, nuts=6)
                cyl(
                    (0, 0, h * 0.468),
                    r * 0.558,
                    h,
                    gloss("753924" if j == 0 else ivory),
                    n=14,
                )
                for i in range(5 - j * 2):
                    with at((0, 0, 0.059 + i * 0.071)):
                        turned(
                            O,
                            [
                                (0.45 * r, -0.016),
                                (0.986 * r, -0.021),
                                (1.061 * r, -0.015),
                                (r, 0.003),
                                (0.491 * r, 0.026),
                            ],
                            gloss("8d4528" if j == 0 else white),
                            16,
                        )
                cyl((0, 0, h + 0.031), r * 0.294, 0.111, brass, n=10)
                box((0, 0, h + 0.078), (0.063, 0.05, 0.072), copper, 0.009)
                bolt((0, -0.03, h + 0.083), 0.013, Y, brass)
    box((0, 0.476, 0.815), (0.586, 0.127, 0.54), tone(c, 0.879), 0.039)
    for x in row(4, 0.113):
        cyl((x, 0.473, 0.544), 0.041, 0.119, iron, n=8)
        tube(
            [
                (x, 0.481, 0.524),
                (x, 0.493, 0.449),
                (x + 0.041, 0.493, 0.391),
                (x + 0.041, 0.398, 0.328),
            ],
            0.02,
            rubber,
            n=8,
        )
    with at((0, -0.481, 0.799)):
        flat_panel(O, 0.477, 0.587, 0.023, 0.017, petrol)
        poly([(-0.166, -0.029), (0.166, -0.029), (0, 0.229)], 0.014, 0.013, saffron, F)
        poly(
            [
                (0.026, 0.167),
                (-0.054, 0.068),
                (-0.011, 0.065),
                (-0.046, -0.011),
                (0.061, 0.094),
                (0.013, 0.094),
            ],
            0.022,
            0.009,
            ink,
            F,
        )
        digits((0.003, -0.016, -0.164), "11000", 0.094, white)
    tube(
        [
            (0.428, -0.441, 0.482),
            (0.428, -0.518, 0.475),
            (0.428, -0.51, 0.306),
            (0.564, -0.514, 0.232),
            (0.567, -0.458, 0.185),
        ],
        0.016,
        copper,
        n=8,
    )
    edit(
        "Separated high and low bushings in two rows of skirted ceramics with bolted lugs. Shaped banks of cooling fins, pierced lifting eyes, ran the earth braid down to the skid and recessed a lightning mark"
    )


def twisted_vane(p, r, h, c, skew=0.35, twist=0.81):
    with at(p):
        rings = []
        for j in range(6):
            t = j / 5
            roll = 0.644 + twist * t * 0.471
            pts = []
            for u, v in rim(0.147 + 0.068 * t, 0.021 - 0.007 * t, 0.009, n=2):
                pts.append(
                    (
                        r + h * t,
                        u * cos(roll) - v * sin(roll) + skew * (t * t - 0.25 * t),
                        u * sin(roll) + v * cos(roll) + 0.021 * cos(11 * u),
                    )
                )
            rings.append(pts)
        skin(rings, c)


def turbine_rotor():
    baseplate(1.411, 1.433)
    z = 0.956
    for s in sides:
        with at((0, 0.617 * s, z), rot=axes((0, s, 0))):
            # A-frame end supports. Top bearing is a real bore.
            for sign in sides:
                beam(
                    (sign * 0.086, 0.142 * s, 0),
                    (sign * 0.413, 0.782 * s, 0),
                    0.091,
                    petrol,
                    0.009,
                )
            ring(O, 0.158, 0.049, gun, Z, n=20, k=8)
            flange(O, 0.185, gun, Z, nuts=8, hole=0.527)
    p = (0, 0, z)
    with part("Rotor", p), at(p, rot=axes(F)):
        cyl(O, 0.078, 1.624, steel, n=22)
        for j, (z0, r, h, n) in enumerate(
            [
                (-0.434, 0.231, 0.367, 15),
                (-0.153, 0.227, 0.394, 16),
                (0.138, 0.194, 0.428, 17),
                (0.398, 0.189, 0.467, 18),
            ]
        ):
            with at((0, 0, z0)):
                turned(
                    O,
                    [
                        (0.098, -0.133),
                        (r, -0.09),
                        (r + 0.031, -0.048),
                        (r + 0.031, 0.051),
                        (r, 0.094),
                        (0.085, 0.115),
                    ],
                    gun,
                    24,
                )
                for i in range(n):
                    with at(rot=(0, 0, i * T / n + 0.167 * j)):
                        twisted_vane(
                            O, r, h, steel if j % 2 else "M87969d", 0.22 * h, 1.224
                        )
                for s in sides:
                    ring((0, 0, s * 0.069), r + 0.019, 0.014, brass, n=24, k=5)
        for s in sides:
            disk((0, 0, 0.721 * s), 0.095, 0.049, gun, Z, n=12)
            disk((0, 0, 0.786 * s), 0.071, 0.088, brass, Z, n=10)
        socket("Coupler", (0, 0, 0.824))
    motion("Rotor", "z")
    note(clearance=["Rotor"])
    edit(
        "Lofted four staggered stages of curved turbine blades that twist along the span and grow in chord toward the rim. Dressed the shaft with collars and carried it in two bored A frames on a common axis"
    )


def pump_skid():
    baseplate(2.073, 1.128)
    z = 0.628
    motor_block((0.482, 0.112, z), 0.306, 0.903, "3d7192", (0, -pi / 2, 0), 16)
    for x in [-0.606, 0.214, 0.769]:
        box((x, 0.112, 0.251), (0.131, 0.622, 0.153), petrol, 0.019)
        for s in sides:
            box((x, 0.112 + s * 0.126, 0.358), (0.119, 0.083, 0.144), "3d7192", 0.016)
            bolt((x, 0.112 + s * 0.261, 0.338), 0.021, Z, steel)
    with at((-0.573, 0.112, z), SIDE):
        # Scroll casing winds into the delivery throat.
        def scroll(a, r, h, i):
            r *= 1 + 0.089 * (1 + cos(a - 0.87))
            return (r * cos(a), r * sin(a), h)

        turned(
            O,
            [
                (0.117, -0.178),
                (0.225, -0.158),
                (0.318, -0.099),
                (0.339, -0.015),
                (0.324, 0.091),
                (0.251, 0.159),
                (0.119, 0.181),
            ],
            "2b5975",
            32,
            scroll,
        )
        lathe(
            O,
            [
                (0.085, -0.377),
                (0.139, -0.375),
                (0.147, -0.19),
                (0.211, -0.151),
                (0.137, -0.127),
                (0.085, -0.164),
            ],
            "5585a2",
            24,
            closed=True,
        )
        flange((0, 0, -0.377), 0.187, "315969", (0, 0, -1), 8, 0.461)
        flange((0, 0, -0.158), 0.259, gun, (0, 0, -1), 10, 0.572)
        cyl((0, 0, 0.229), 0.094, 0.166, gun, n=18)
        cyl((0, 0, 0.414), 0.061, 0.451, chrome)
    # Visible guard over the two-piece coupling.
    with at((-0.136, 0.112, z), SIDE):
        angles = [pi + 0.425 - j * (pi + 0.85) / 22 for j in range(23)]
        poly(
            [(0.175 * cos(a), 0.175 * sin(a)) for a in angles]
            + [(0.159 * cos(a), 0.159 * sin(a)) for a in reversed(angles)],
            0,
            0.348,
            safety,
        )
        tube(
            [
                (0.176 * cos(t), 0.176 * sin(t), 0)
                for t in [j * pi / 14 for j in range(15)]
            ],
            0.008,
            "b55c17",
            n=6,
        )
        for x in [-0.174, 0.174]:
            tube(
                [
                    (0.174 * cos(a), 0.174 * sin(a), x)
                    for a in [pi + 0.425 - j * (pi + 0.85) / 22 for j in range(23)]
                ],
                0.012,
                "ce671e",
                6,
            )
        for s in sides:
            box((s * 0.156, -0.147, 0), (0.039, 0.206, 0.213), safety, 0.008)
            box((s * 0.156, -0.311, 0), (0.036, 0.21, 0.067), gun, 0.009)
    # Delivery elbow faces forward over the skid.
    tube(
        [
            (-0.572, 0.397, 0.714),
            (-0.572, 0.399, 1.133),
            (-0.572, 0.361, 1.236),
            (-0.572, 0.293, 1.297),
            (-0.572, 0.21, 1.325),
            (-0.572, -0.301, 1.325),
        ],
        0.112,
        "cf6d2e",
        16,
    )
    flange((-0.572, 0.397, 1.031), 0.166, gun, Z, 6, 0.567)
    flange((-0.572, -0.344, 1.325), 0.18, gun, F, 8, 0.541)
    lathe(
        (-0.572, -0.314, 1.325),
        [(0.091, -0.063), (0.112, -0.063), (0.116, 0.047), (0.094, 0.066)],
        "c57131",
        20,
        F,
        closed=True,
    )
    cyl((-0.393, 0.187, 1.329), 0.02, 0.352, brass, X, n=8)
    instrument((-0.214, 0.169, 1.326), 0.113, 2.25)
    box((0.52, 0.048, 0.951), (0.311, 0.317, 0.184), petrol, 0.029)
    flat_panel((0.52, -0.115, 0.965), 0.211, 0.091, 0.016, 0.012, ivory)
    digits((0.524, -0.124, 0.965), "315", 0.066, navy)
    for i in range(2):
        tube(
            [
                (0.681, 0.02 + 0.069 * i, 0.966),
                (0.824, 0.02 + 0.069 * i, 0.961),
                (0.911, -0.164, 0.71),
                (0.883, -0.284, 0.375),
                (0.869, -0.259, 0.213),
            ],
            0.026,
            rubber,
            n=8,
        )
    socket("Intake", (-0.962, 0.112, z))
    socket("Delivery", (-0.572, -0.371, 1.325))
    edit(
        "Grew the blue volute into its delivery elbow, bolted down the paired legs and closed a folded ochre guard over the coupling. Exposed intake and discharge markers, discharge pressure dial and motor cable glands"
    )


def fork_drive():
    baseplate(1.491, 1.125)
    z = 0.628
    motor_block((-0.037, 0.041, z), 0.351, 0.967, "a94636", (0, pi / 2, 0), 16)
    for x in [-0.358, 0.302]:
        for s in sides:
            box((x, 0.04 + 0.162 * s, 0.264), (0.103, 0.248, 0.186), oxide, 0.01)
            bolt((x, 0.043 + s * 0.246, 0.368), 0.018, Z, gun)
    with at((0.404, 0.041, z), SIDE):
        lathe(
            O,
            [
                (0.091, 0.056),
                (0.241, 0.018),
                (0.25, 0.041),
                (0.142, 0.137),
                (0.09, 0.156),
            ],
            "M788999",
            22,
            closed=True,
        )
        lathe(
            O,
            [(0.08, 0.092), (0.105, 0.094), (0.094, 0.158), (0.08, 0.158)],
            gun,
            20,
            closed=True,
        )
        for x, y in circle(8):
            bolt((0.2 * x, 0.2 * y, 0.087), 0.016, Z, gun)
        with part("Spline", (0, 0, 0.115)):
            lathe(
                O,
                [
                    (0.07, 0.06),
                    (0.078, 0.112),
                    (0.078, 0.169),
                    (0.059, 0.179),
                    (0.058, 0.327),
                    (0.05, 0.335),
                    (0.019, 0.333),
                    (0.019, 0.253),
                ],
                steel,
                18,
            )
            for j in range(12):
                with at(rot=(0, 0, T * j / 12)):
                    box((0.06, 0, 0.251), (0.017, 0.014, 0.122), gun, 0.004)
            socket("Output", (0, 0, 0.331))
    motion("Spline", "x")
    note(clearance=["Spline"])
    box((0.417, -0.136, 0.621), (0.264, 0.069, 0.268), iron, 0.017)
    with at((-0.153, 0.037, 0.998)):
        box(O, (0.441, 0.395, 0.173), petrol, 0.033)
        flat_panel((0, 0, 0.092), 0.424, 0.373, 0.029, 0.039, gun, Z)
        for s in sides:
            for t in sides:
                bolt((s * 0.166, t * 0.136, 0.111), 0.013, Z, chrome)
        for i in range(3):
            x = -0.125 + 0.125 * i
            boot = "eb7b20"
            disk((x, -0.193, 0.003), 0.051, 0.065, brass, F, n=10)
            tube(
                [
                    (x, -0.219, 0),
                    (x, -0.308, 0),
                    (x, -0.386, -0.052),
                    (x, -0.403, -0.131),
                    (x + 0.079, -0.43, -0.236),
                    (x + 0.326, -0.407, -0.276 - 0.074 * i),
                    (x + 0.474, -0.314, -0.276 - 0.092 * i),
                ],
                0.029,
                boot,
                8,
            )
            stick(
                (x + 0.453, -0.322, -0.276 - 0.092 * i),
                (x + 0.544, -0.271, -0.276 - 0.092 * i),
                0.041,
                rubber,
                n=8,
            )
            stick(
                (x + 0.54, -0.275, -0.276 - 0.092 * i),
                (x + 0.546, -0.149, -0.276 - 0.092 * i),
                0.032,
                iron,
                n=10,
            )
        flat_panel((0, 0, 0.107), 0.29, 0.177, 0.009, 0.011, ivory, Z)
        digits((0, 0, 0.114), "48", 0.127, ink, Z)
    for x in [-0.381, 0.306]:
        with at((x, 0.113, 0.943), axes(F)):
            cutout(
                list(rim(0.127, 0.166, 0.039)),
                [oval(0, 0.027, 0.035, n=12)],
                0.059,
                gun,
            )
    edit(
        "Set a ribbed 48 V traction motor on four cast feet. Recessed the shaft through a tapered bearing cover, cut twelve splines and routed three orange leads from a bolted terminal lid to the winding end"
    )


def workshop_saw():
    baseplate(1.439, 1.191)
    press(
        O,
        [
            (0.172, 0.964, 0.883, 0.068),
            (0.228, 0.945, 0.874, 0.069),
            (0.724, 0.86, 0.784, 0.05),
        ],
        "c26b2b",
    )
    for x in [-0.267, 0.267]:
        box((x, 0, 0.857), (0.342, 0.78, 0.318), "c26b2b", 0.028)
    box((0, 0.37, 0.856), (0.823, 0.058, 0.298), oxide, 0.011)
    box((0, -0.365, 0.957), (0.882, 0.055, 0.116), gun, 0.014)
    with at((0, 0, 1.043)):
        cutout(
            list(rim(1.317, 1.129, 0.043)),
            [list(rim(0.056, 0.803, 0.017))],
            0.078,
            steel,
        )
        for s in sides:
            tube_stock((0, 0.539 * s, -0.063), 1.422, 0.072, 0.067, 0.011, iron, X)
            for k in range(22):
                box(
                    (s * (0.047 + k * 0.027), -0.523, 0.04),
                    (0.004, 0.016 if k % 4 else 0.042, 0.005),
                    gun,
                    0,
                )
        for x in [-0.269, 0.228]:
            box((x, 0, 0.039), (0.019, 1.075, 0.005), gun, 0.001)
    with at((0, 0, 1.073), SIDE):
        p = []
        for i in range(30):
            t = i * T / 30
            for k, r in [(0, 0.292), (0.096, 0.312), (0.148, 0.312), (0.155, 0.291)]:
                p.append((r * cos(k + t), r * sin(k + t)))
        holes = [oval(0.161 * x, 0.161 * y, 0.032, n=10) for x, y in circle(6)]
        with part("Disk"):
            cutout(p, holes, 0.017, "M8a98ad")
            disk(O, 0.061, 0.03, gun, Z, n=16)
            cyl(O, 0.018, 0.045, steel, Z, n=8)
    for s in sides:
        disk((s * 0.026, 0, 1.073), 0.017, 0.005, gun, X, n=12)
    # The transparent crown guard straddles the blade on its own rear post.
    box((0, 0.437, 1.253), (0.053, 0.051, 0.363), gun, 0.009)
    box((0, 0.093, 1.426), (0.089, 0.709, 0.033), saffron, 0.009)
    for s in sides:
        with at((s * 0.048, 0, 0), SIDE):
            poly(
                [
                    (-0.342, 1.097),
                    (-0.341, 1.257),
                    (-0.228, 1.426),
                    (0.191, 1.426),
                    (0.36, 1.249),
                    (0.362, 1.099),
                ],
                0,
                0.009,
                "Gdcebe3",
            )
            for y in [-0.17, 0.128]:
                disk((y, 1.415, 0), 0.011, 0.014, iron, Z, n=8)
    motion("Disk", "x")
    with part("Fence", (-0.497, 0, 1.087)):
        tube_stock((-0.497, 0, 1.141), 1.181, 0.074, 0.106, 0.008, putty, Y)
        for s in sides:
            box((-0.497, 0.607 * s, 1.064), (0.14, 0.061, 0.148), safety, 0.011)
            box((-0.497, s * 0.443, 1.089), (0.105, 0.076, 0.008), gun, 0.003)
        stick((-0.497, -0.631, 1.101), (-0.497, -0.744, 1.168), 0.012, chrome)
        ell((-0.497, -0.741, 1.163), 0.029, rubber, n=10)
    motion("Fence", "x", [-0.063, 0.354], "slide")
    note(clearance=["Fence", "Disk"])
    with at((0, -0.421, 0.569), rot=(-0.084, 0, 0)):
        box(O, (0.672, 0.091, 0.496), petrol, 0.019)
        for j in range(5):
            box((0.132, -0.051, 0.151 - 0.051 * j), (0.253, 0.041, 0.028), gun, 0.008)
        switch_plate((0.119, -0.058, -0.144))
        handwheel((-0.147, -0.113, 0.024), 0.129, steel, F, 3, True)
        cyl((-0.147, -0.075, 0.024), 0.026, 0.094, iron, Y, n=10)
    for s in sides:
        disk((s * 0.433, 0, 0.511), 0.121, 0.086, gun, X, n=16)
        disk((s * 0.482, 0, 0.511), 0.089, 0.016, ink, X, n=16)
    edit(
        "Cut a working throat and rip scale into the iron table. The toothed blade turns under a clear crown guard and the box-section fence slides on front and rear rails. Inset the controls and a wheel in the cabinet face"
    )


def stamp_press():
    baseplate(1.379, 1.096)
    for s in sides:
        x = s * 0.477
        tube_stock((x, 0, 1.008), 1.656, 0.173, 0.286, 0.036, petrol, Z)
        for z in [0.211, 1.797]:
            box((x, 0, z), (0.262, 0.404, 0.094), iron, 0.009)
            for t in sides:
                bolt((x, 0.159 * t, z + 0.052), 0.021, Z, steel)
        for t in sides:
            beam((x, t * 0.138, 0.564), (x, t * 0.411, 0.188), 0.071, petrol, 0.007)
        box((x, -0.145, 1.274), (0.149, 0.033, 0.548), gun, 0.013)
        for j in range(8):
            disk((x, -0.163, 1.079 + j * 0.058), 0.017, 0.013, ink, Y, n=10)
            box((x + 0.041, -0.168, 1.078 + j * 0.058), (0.021, 0.009, 0.005), cream, 0)
        cyl((x, 0, 0.803), 0.048, 0.546, chrome, Y)
    for z in [0.828, 1.701]:
        box((0, 0, z), (1.109, 0.426, 0.169), jade, 0.024)
        for s in sides:
            for x in row(4, 0.287):
                bolt((x, 0.217 * s, z), 0.022, Y, gun)
        box((0, -0.219, z), (0.621, 0.031, 0.09), saffron, 0.006)
        for a in row(7, 0.081):
            with at((a, -0.236, z)):
                poly(
                    [
                        (-0.048, -0.038),
                        (-0.007, -0.038),
                        (0.041, 0.038),
                        (0.004, 0.038),
                    ],
                    0,
                    0.005,
                    ink,
                    F,
                )
    for x in [-0.153, 0.153]:
        box((x, 0, 0.945), (0.249, 0.341, 0.075), iron, 0.009)
        box((x, 0, 0.996), (0.183, 0.281, 0.068), gun, 0.011)
    # Ram rod runs inside an annular lower guide.
    lathe(
        O,
        [
            (0.074, 1.383),
            (0.133, 1.391),
            (0.135, 1.422),
            (0.164, 1.438),
            (0.164, 1.586),
            (0.206, 1.592),
            (0.203, 1.627),
            (0.073, 1.627),
        ],
        kiln,
        24,
        closed=True,
    )
    lathe(
        O,
        [(0.068, 1.347), (0.101, 1.348), (0.112, 1.37), (0.112, 1.412), (0.069, 1.414)],
        steel,
        20,
        closed=True,
    )
    with part("Punch", (0, 0, 1.229)):
        cyl((0, 0, 1.423), 0.066, 0.376, chrome, n=18)
        cyl((0, 0, 1.253), 0.081, 0.061, iron, n=14)
        box((0, 0, 1.186), (0.384, 0.286, 0.087), gun, 0.007)
        box((0, 0, 1.138), (0.227, 0.156, 0.047), steel, 0.005)
    motion("Punch", "y", [-0.079, 0], "slide")
    note(clearance=["Punch"])
    instrument((0, -0.262, 1.84), 0.11)
    cyl((0, -0.238, 1.793), 0.032, 0.123, brass, n=8)
    with at((0.591, 0.129, 1.203)):
        box(O, (0.114, 0.198, 0.468), iron, 0.013)
        cyl((0.089, 0, 0.071), 0.037, 0.488, gun, n=12)
        stick((0.089, 0.006, 0.314), (0.089, -0.083, 0.538), 0.021, chrome)
        stick((0.089, -0.083, 0.529), (0.089, -0.155, 0.707), 0.032, kiln, n=10)
    tube(
        [
            (0.617, 0.178, 1.339),
            (0.713, 0.21, 1.513),
            (0.691, 0.284, 1.605),
            (0.528, 0.318, 1.672),
            (0.143, 0.318, 1.652),
            (0.081, 0.223, 1.504),
            (0.069, 0.116, 1.492),
        ],
        0.019,
        rubber,
        8,
    )
    switch_plate((-0.377, -0.237, 0.83))
    edit(
        "Pinned the bed between perforated uprights and seated two removable dies on its wear plates. The ram travels within a chrome gland. Coupled the head and hand pump with a looped hydraulic line"
    )


def shop_fan():
    baseplate(1.631, 0.865)
    z = 0.969
    for s in sides:
        x = 0.71 * s
        tube(
            [
                (s * 0.496, 0, 0.213),
                (x, 0, 0.242),
                (0.775 * s, 0, 0.307),
                (0.775 * s, 0, z),
            ],
            0.032,
            petrol,
            n=10,
        )
        for y in [-0.182, 0.182]:
            beam((s * 0.669, y, 0.164), (0.775 * s, 0, 0.52), 0.063, gun, 0.009)
        cyl((s * 0.757, 0, z), 0.053, 0.127, steel, X, n=14)
        disk((s * 0.812, 0, z), 0.073, 0.034, gun, X, n=8)
        bolt((s * 0.832, 0, z), 0.036, X, brass)
    with at((0, 0, z), rot=axes(F)):
        lathe(
            O,
            [
                (0.633, -0.191),
                (0.647, -0.213),
                (0.694, -0.215),
                (0.726, -0.177),
                (0.728, 0.162),
                (0.715, 0.218),
                (0.69, 0.224),
                (0.64, 0.212),
                (0.625, 0.187),
            ],
            "308581",
            38,
            closed=True,
        )
        for s in sides:
            ring((0, 0, s * 0.138), 0.729, 0.01, "205558", n=36, k=6)
            ring((0, 0, s * 0.186), 0.65, 0.02, iron, n=36, k=6)
            for i in range(9 if s > 0 else 6):
                with at(rot=(0, 0, T * i / (9 if s > 0 else 6))):
                    tube(
                        [
                            (0.059, 0, s * 0.237),
                            (0.261, 0, s * 0.229),
                            (0.493, 0, s * 0.212),
                            (0.663, 0, s * 0.187),
                        ],
                        0.009 if s > 0 else 0.012,
                        gun,
                        6,
                    )
            for r in [0.138, 0.261, 0.393, 0.516]:
                ring(
                    (0, 0, s * (0.24 - 0.052 * (r / 0.676) ** 1.27)),
                    r,
                    0.008,
                    gun,
                    n=28,
                    k=5,
                )
        disk((0, 0, 0.237), 0.116, 0.056, petrol, Z, n=22)
        ring((0, 0, 0.262), 0.091, 0.009, cream, Z, n=20, k=6)
        for t in range(3):
            with at(rot=(0, 0, t * T / 3)):
                ell((0, 0.046, 0.261), (0.016, 0.031, 0.009), cream, (0, 0, 0.283), n=8)
        motor_block((0, 0, -0.281), 0.139, 0.251, petrol, fins=12)
        disk((0, 0, -0.161), 0.072, 0.063, gun, Z, n=16)
        with part("Rotor"):
            turned(
                O,
                [
                    (0.046, -0.128),
                    (0.103, -0.086),
                    (0.15, -0.063),
                    (0.154, 0.071),
                    (0.118, 0.097),
                    (0.073, 0.128),
                ],
                saffron,
                22,
            )
            for i in range(6):
                with at(rot=(0, 0, T * i / 6)):
                    rings = []
                    for j in range(8):
                        t = j / 7
                        r = 0.11 + t * 0.464
                        width = 0.123 + 0.194 * t - 0.125 * t**9
                        row0 = []
                        for u, v in rim(width, 0.019, 0.008, n=2):
                            a = 0.702 - 0.211 * t
                            row0.append(
                                (
                                    r - 0.27 * t * u,
                                    0.121 * t * t + u * cos(a) - v * sin(a),
                                    u * sin(a) + v * cos(a),
                                )
                            )
                        rings.append(row0)
                    skin(rings, "64b0a0")
    motion("Rotor", "z")
    note(clearance=["Rotor"])
    with at((0.506, -0.157, 0.245), rot=(0, 0, 0.091)):
        box(O, (0.212, 0.191, 0.153), petrol, 0.013)
        switch_plate((0, -0.095, 0))
    tube(
        [
            (0.517, -0.09, 0.262),
            (0.511, 0.151, 0.22),
            (0.38, 0.239, 0.269),
            (0.344, 0.287, 0.502),
            (0.083, 0.317, 0.848),
            (0.014, 0.318, 0.936),
        ],
        0.015,
        rubber,
        8,
    )
    edit(
        "Curved six paddles around a weighted hub and placed a fine bowed guard on both sides of the shroud. Floated the rotor in the motor bearing and ran a flexible lead up from the control box"
    )
