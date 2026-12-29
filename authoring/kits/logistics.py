"""Collection counters, freight transfer and roadside assistance. 1480–1500.

In Blender the driver reverses toward +Y. All Approach sockets accept the
root of the starter truck without rotation. Cargo sockets take a grounded model.
"""

from landscape import *
from kits.cargo import goldfish, icing_rose, churn
from kits.street import arrow, cross_symbol, mini_truck, rope_heap

GROUPS = []
group = group_into(GROUPS)
DECK = 0.863


def staging(approach, use, item=None, datum=(0, 0, DECK), pickup=1):
    note(ground=0, station=use, vehicle=pickup)
    socket("Approach", approach)
    if item:
        note(example_load=item)
        if datum is not None:
            socket("Cargo", datum)


def keypad(p, c=teal, wide=False):
    with at(p):
        w = 0.421 if wide else 0.278
        box(O, (w, 0.188, 0.357), c, 0.028)
        box((0, -0.091, 0.071), (w * 0.851, 0.063, 0.143), ink, 0.021)
        for j, x in enumerate(row(5, w * 0.133)):
            box((x, -0.126, 0.084), (0.016, 0.011, 0.049), lamp if j % 3 else mint)
        for j, x in enumerate(row(3, w * 0.291)):
            disk((x, -0.106, -0.084), 0.034, 0.042, [leaf, gold, red][j], n=10)
        if wide:
            box((0, -0.104, -0.15), (0.231, 0.032, 0.019), iron)
            box(
                (0, -0.147, -0.176), (0.158, 0.016, 0.107), white, 0.004, (-0.679, 0, 0)
            )


def hand_valve(p, r, col=red, axis=F):
    with at(p, axes(axis)):
        ring(O, r, 0.118 * r, col, n=16, k=6)
        cyl(O, 0.213 * r, 0.381 * r, brass, n=8)
        for a, b in circle(5):
            stick((0, 0, 0), (0.981 * r * a, 0.981 * r * b, 0), 0.071 * r, col, n=6)
        bolt((0, 0, 0.204 * r), 0.126 * r, Z, steel)


def patisserie():
    staging((0, -3.604, 0), "Collect a tiered cake", 210, None)
    # A patisserie window with a manually operated cake turntable.
    box((0, 0.123, 0.353), (3.763, 2.317, 0.706), mint, 0.091, k=2)
    box((0, 0.121, 0.123), (3.806, 2.356, 0.135), teal, 0.052)
    box((0, 0.161, 0.706), (3.938, 2.479, 0.136), ivory, 0.046, k=2)
    box((0, 1.192, 2.254), (3.779, 0.229, 3.029), blush, 0.049)
    box((0, 1.037, 2.181), (2.391, 0.178, 2.621), teal, 0.061)
    box((0, 0.921, 2.106), (2.193, 0.086, 2.307), pane)
    for t in sides:
        x = 1.702 * t
        cyl((x, 1.057, 2.258), 0.149, 2.992, ivory)
        cyl((x, 1.057, 1.048), 0.211, 0.641, teal, r2=0.171)
        for z in (1.342, 3.613):
            cyl((x, 1.057, z), 0.19, 0.123, brass)
        box((t * 0.559, 0.856, 2.099), (0.08, 0.075, 2.261), mint)
        for z in (1.764, 2.561):
            box((0.524 * t, 0.852, z), (1.059, 0.068, 0.068), ivory)
    with part("Stand", (0, 0, 0.789)):
        socket("Cargo", (0, 0, DECK))
        cyl((0, 0, 0.81), 0.919, 0.079, gilt, n=32)
        cyl((0, 0, 0.847), 0.881, 0.032, white, n=32)
        for j in range(12):
            a = T * j / 12
            ell((0.847 * cos(a), 0.847 * sin(a), 0.85), (0.019, 0.019, 0.01), rose, n=8)
    motion("Stand", "y")
    awning((0, 1.213, 3.937), 4.344, 2.683, rose, 13, 0.239)
    box((0, 1.193, 1.806), (4.126, 0.156, 0.153), rose)
    box((0, 1.193, 3.793), (4.215, 0.173, 0.218), ivory)
    if detail("Turntable inlay, pastry window, folded boxes, hearts and piped roses"):
        box((0, -1.049, 0.442), (2.463, 0.113, 0.317), ivory, 0.041)
        box((0, -1.119, 0.449), (2.364, 0.049, 0.229), rose, 0.021)
        for t in sides:
            for z in (0.368, 0.528):
                box((t * 0.699, -1.149, z), (0.816, 0.019, 0.013), cream)
            for j in range(3):
                box(
                    (t * 1.439, 0.454, 0.867 + j * 0.186),
                    (0.594, 0.584, 0.176),
                    [white, blush, ivory][j],
                    0.027,
                )
                box(
                    (t * 1.439, 0.454, 0.933 + j * 0.186),
                    (0.607, 0.593, 0.045),
                    pink if j != 1 else mint,
                )
                box((t * 1.439, 0.155, 0.87 + j * 0.186), (0.068, 0.026, 0.174), gold)
            box(
                (t * 1.773, -0.13, 3.517),
                (0.069, 2.774, 0.084),
                brass,
                rot=(0.239, 0, 0),
            )
            stick((t * 1.701, 1.051, 1.782), (t * 1.773, -1.112, 3.276), 0.046, brass)
            for j in range(3):
                icing_rose(
                    (t * (1.417 + 0.122 * j), -0.721 + 0.074 * (j % 2), 0.809),
                    0.17,
                    (0.29, 0, j * 1.67),
                    [red, pink, rose][j],
                )
        heart((0, -1.179, 0.433), 0.167, blush)
        for j in range(3):
            heart(
                ((j - 1) * 0.329, 0.778, 2.908),
                0.181 if j == 1 else 0.136,
                rose if j == 1 else pink,
            )


def bear_handoff():
    staging((0, -3.944, 0), "Move a sleeping bear", 1021)
    # Soft sling resting between two timber trestles.
    for t in sides:
        y = 1.057 * t
        for s in sides:
            x = 1.244 * s
            stick((x * 1.107, y, 0), (x * 0.972, y, 0.746), 0.123, bark, 0.088)
            box((x * 1.107, y, 0.063), (0.473, 0.462, 0.126), stone, 0.041)
            cyl((x, y, 1.291), 0.124, 2.023, wood, n=12)
            cyl((x, y, 2.282), 0.106, 0.057, sand, n=11)
            for k in range(3):
                ring((x, y, 0.972 + 0.049 * k), 0.139, 0.028, honey, n=12, k=6)
        cyl((0, y, 0.568), 0.153, 2.859, bark, X)
        box((1.244 * t, 0, 1.363), (0.139, 2.309, 0.141), oak)
        beam((1.224 * t, -1.037, 0.828), (1.224 * t, 1.037, 1.361), 0.109, wood)
        beam((1.224 * t, 1.037, 0.841), (1.224 * t, -1.037, 1.361), 0.109, wood)
    planks((0, 0, 0.672), (2.412, 2.493, 0.138), oak, 9)
    box((0, 0, 0.788), (2.032, 2.395, 0.15), green, 0.071, k=3)
    for t in sides:
        cyl((0.947 * t, 0, 0.91), 0.127, 2.427, mint, Y, b=0.065)
        for y in row(5, 0.517):
            box((t * 1.013, y, 0.877), (0.127, 0.191, 0.154), cream, 0.043, k=2)
    # Ranger's tarpaulin is highest at the ridge. Purlins end in a little bell.
    for s in sides:
        stick((1.244 * s, 1.053, 1.852), (1.347 * s, 1.249, 2.913), 0.111, bark)
        stick((1.244 * s, -1.057, 1.851), (1.347 * s, -1.249, 2.913), 0.111, bark)
        beam((0, 1.219, 3.734), (1.422 * s, 1.212, 2.806), 0.197, bark)
        beam((0, -1.227, 3.734), (1.422 * s, -1.219, 2.806), 0.197, bark)
        box(
            (0.859 * s, 0, 3.263), (2.074, 3.284, 0.131), pine, 0.054, (0, s * 0.554, 0)
        )
    cyl((0, 0, 3.777), 0.109, 3.533, bark, Y)
    disk((0, -1.307, 3.288), 0.441, 0.144, wood)
    if detail("Blanket toggles, carved paw plaque, honey jar and a brass wake-up bell"):
        disk((0, -1.403, 3.297), 0.372, 0.063, sand)
        ell((0, -1.442, 3.192), (0.159, 0.038, 0.112), bark, n=10)
        for j, x in enumerate(row(4, 0.134)):
            ell(
                (x, -1.446, 3.464 - 0.104 * (j in (0, 3))),
                (0.059, 0.043, 0.076),
                bark,
                (0, x * 2, 0),
            )
        for t in sides:
            for y in row(4, 0.58):
                stick(
                    (t * 1.166, y - 0.106, 1.314),
                    (t * 1.166, y + 0.104, 1.317),
                    0.035,
                    cream,
                    n=8,
                )
            p = (t * 1.373, -1.298, 2.794)
            stick(p, (p[0], p[1], 2.533), 0.024, honey)
            cyl((p[0], p[1], 2.487), 0.129, 0.186, brass, r2=0.051)
            ell((p[0], p[1], 2.366), 0.049, gilt)
        box((-1.489, -0.488, 0.773), (0.679, 0.731, 0.106), wood)
        beam((-1.241, -0.556, 0.438), (-1.696, -0.551, 0.749), 0.116, bark)
        jar((-1.561, -0.588, 0.829), 0.182, 0.37, orange, red)


def fish_transfer():
    staging((0, -3.626, 0), "Fill an aquarium", 303)
    box((0, 0, 0.357), (2.671, 1.934, 0.714), teal, 0.116, k=2)
    box((0, 0, 0.744), (2.821, 2.049, 0.19), chrome, 0.068, k=2)
    box((0, 0, 0.843), (2.244, 1.626, 0.04), tire)
    box((0, -0.979, 0.356), (2.31, 0.131, 0.391), navy, 0.057)
    # Pivot carries the fill nozzle and arm out of the way.
    cyl((1.165, 0.742, 1.73), 0.121, 2.16, brass)
    for z in (0.987, 2.597):
        cyl((1.165, 0.742, z), 0.176, 0.119, chrome)
    with part("Tap", (1.165, 0.742, 2.618)):
        tube(
            [
                (1.165, 0.742, 2.604),
                (1.165, 0.742, 2.902),
                (1.113, 0.717, 3.014),
                (0.978, 0.628, 3.099),
                (0.207, 0.139, 3.099),
                (0.064, 0.059, 3.014),
                (0, 0, 2.926),
                (0, 0, 2.553),
            ],
            0.112,
            chrome,
            n=12,
        )
        cyl((0, 0, 2.534), 0.16, 0.297, teal)
        ring((0, 0, 2.395), 0.142, 0.035, steel)
        socket("Spout", (0, 0, 2.359))
        for i in range(2):
            p = (0.259 + i * 0.58, 0.172 + i * 0.368, 3.098)
            cyl(p, 0.139, 0.107, teal, (1, 0.64, 0))
    motion("Tap", "y", [-98, 0])
    # Filter barrel and looping outlet return.
    cyl((-1.591, 0.237, 0.792), 0.473, 1.584, sky, n=20)
    for z in (0.073, 1.59):
        cyl((-1.591, 0.237, z), 0.501, 0.127, navy, n=20)
    cyl((-1.591, 0.237, 1.682), 0.36, 0.198, teal, r2=0.194)
    tube(
        [
            (-1.587, 0.237, 1.709),
            (-1.587, 0.237, 1.952),
            (-1.548, 0.352, 2.098),
            (-1.449, 0.677, 2.132),
            (-1.293, 1.094, 1.944),
            (-1.104, 1.158, 1.689),
            (-0.996, 1.113, 0.384),
            (-0.857, 0.842, 0.327),
        ],
        0.083,
        aqua,
        n=10,
    )
    if detail(
        "Aquarium outlet valve, water-level sight glass, pressure dial and fish emblem"
    ):
        for t in sides:
            for y in row(2, 1.319):
                box((t * 1.294, y, 0.896), (0.159, 0.283, 0.155), teal)
        gauge((-1.58, -0.221, 1.236), 0.242)
        box((-1.584, -0.232, 0.61), (0.193, 0.116, 0.675), pane)
        box((-1.584, -0.305, 0.539), (0.101, 0.033, 0.461), aqua)
        for z in row(6, 0.109):
            box((-1.478, -0.289, 0.624 + z), (0.068, 0.024, 0.019), white)
        with part("MainValve", (1.165, 0.51, 1.496)):
            disk((1.165, 0.54, 1.496), 0.063, 0.427, brass)
            hand_valve((1.165, 0.301, 1.496), 0.231)
        motion("MainValve", "z", [-152, 152])
        goldfish((-0.127, -1.069, 0.337), 0.243, 0.016)
        for j in range(3):
            disk(
                (0.359 + 0.159 * j, -1.058, 0.328 - 0.069 * cos(j * 3.1)),
                0.039 + 0.012 * j,
                0.051,
                ice,
            )
        for z in (0.324, 1.337):
            ring((-1.591, 0.237, z), 0.467, 0.034, steel)
        keypad((1.091, -0.676, 1.003))


def orchard_belt():
    staging((0, -3.895, 0), "Sort orchard baskets", 267, datum=(0, 0.015, DECK))
    conveyor((0, 0.955, 0.5965), 1.898, 3.868, 0, "Pack", green)
    for s in sides:
        for y in (-0.882, 1.258, 2.788):
            box((s * 0.847, y, 0.244), (0.158, 0.177, 0.488), wood)
            box((s * 0.847, y, 0.066), (0.304, 0.329, 0.132), bark)
        box((s * 1.013, 1.034, 0.901), (0.124, 4.194, 0.183), oak)
        x = s * 1.047
        box((x, 1.516, 1.554), (0.159, 0.191, 2.351), wood)
        for z in (0.49, 2.654):
            box((x, 1.516, z), (0.204, 0.224, 0.153), green)
    # Packing arch at the far end of the grading belt.
    box((0, 1.511, 2.494), (2.747, 0.214, 0.571), cream, 0.058)
    box((0, 1.514, 2.794), (2.956, 0.481, 0.127), green, 0.047)
    box((-1.552, 1.122, 0.425), (0.819, 1.61, 0.85), wood)
    box((-1.57, 1.123, 0.857), (1.064, 1.749, 0.125), oak)
    if detail("Apple stamp, rejected fruit bin, cleated feed belt and cut-off paddle"):
        for j in range(5):
            y = 1.82 - 0.302 * j
            for k in range(2):
                fruit(
                    (-1.443 - 0.299 * k, y, 0.997 + 0.041 * cos(4.98 * j)),
                    0.152,
                    [red, lime, gold][(j * 2 + k) % 3],
                    (j + k) % 2,
                )
        for s in sides:
            box((-1.581, 1.123 + s * 0.794, 0.994), (1.064, 0.064, 0.206), bark)
            box((-1.58 + 0.469 * s, 1.123, 0.994), (0.063, 1.525, 0.21), bark)
            for j in range(2):
                box((s * 0.824, 1.372, 2.427 + 0.127 * j), (0.536, 0.121, 0.032), green)
        with at((0, 1.326, 2.466), scale=(1, 0.464, 1)):
            fruit(O, 0.302, red)
        for y in row(4, 0.31):
            box((-1.926, 1.139 + y, 0.466), (0.153, 0.224, 0.538), oak)
        p = (1.045, 1.291, 1.25)
        with part("Stop", p):
            cyl(p, 0.11, 0.364, cherry, Y)
            box((0.067, 1.178, 1.212), (1.997, 0.117, 0.183), red)
            for x in row(6, 0.314):
                box((0.063 + x, 1.119, 1.212), (0.136, 0.021, 0.161), ivory)
        motion("Stop", "z", [-88, 0])
        keypad((1.188, 0.562, 0.974), green)
        box((1.123, 0.583, 0.744), (0.303, 0.207, 0.316), gun)


def milk_cooling():
    staging((0, -3.537, 0), "Collect chilled milk", 263)
    # White ceramic platform, powder blue rail and chilled holding tank.
    box((0, 0.13, 0.383), (3.311, 2.027, 0.766), blue, 0.074)
    box((0, 0.127, 0.787), (3.448, 2.198, 0.152), white, 0.038)
    for t in sides:
        box((t * 1.573, 0.181, 1.061), (0.164, 1.969, 0.38), white)
        cyl((t * 1.573, 0.194, 1.249), 0.08, 1.981, sky, Y)
        box((t * 1.606, -0.539, 0.476), (0.171, 0.587, 0.424), navy)
    cyl((0, 1.714, 1.551), 0.917, 2.788, steel, n=32, b=0.089)
    ell((0, 1.714, 2.934), (0.921, 0.918, 0.404), chrome, n=20)
    cyl((0, 1.714, 3.333), 0.49, 0.177, navy)
    for z in (0.287, 2.773):
        cyl((0, 1.714, z), 0.961, 0.156, blue, n=32)
    for x in row(2, 1.092):
        box((x, 1.697, 0.15), (0.39, 0.998, 0.3), navy)
    disk((0, 0.771, 2.18), 0.472, 0.24, blue)
    # Milk drop on the badge.
    ell((0, 0.639, 2.086), (0.211, 0.046, 0.218), white)
    poly([(-0.191, 2.155), (0, 2.506), (0.191, 2.155)], -0.629, 0.061, white, F)
    if detail("Glazed blue tile band, rinsing hose, calibrated vat and milk drop seal"):
        for j, x in enumerate(row(14, 0.22)):
            box(
                (x, -0.884, 0.451),
                (0.211, 0.051, 0.214),
                sky if j % 2 else white,
                0.012,
            )
        for x in row(2, 1.841):
            box((x, -0.966, 0.721), (0.142, 0.129, 0.191), navy)
            for y in row(4, 0.403):
                cyl((x, y, 0.883), 0.049, 0.313, chrome, X)
        churn((-1.296, 0.406, 0.863))
        gauge((0.701, 1.11, 2.389), 0.173)
        tube(
            [
                (0.871, 1.621, 2.327),
                (1.211, 1.621, 2.327),
                (1.371, 1.502, 2.149),
                (1.39, 0.857, 1.942),
                (1.411, 0.47, 1.991),
                (1.382, 0.131, 2.181),
                (1.344, -0.261, 1.921),
                (1.333, -0.342, 1.528),
            ],
            0.061,
            navy,
            n=10,
        )
        cyl((1.333, -0.342, 1.459), 0.083, 0.266, chrome)
        cyl((1.329, -0.342, 1.322), 0.047, 0.063, brass)
        with part("Hatch", (0, 2.152, 3.414)):
            cyl((0, 1.707, 3.446), 0.483, 0.096, chrome)
            arc((0, 1.715, 3.472), 0.144, 0.039, blue)
        motion("Hatch", "x", [-90, 0])
        for j in range(8):
            box(
                (-0.587, 1.001, 1.687 + 0.136 * j),
                (0.12 - 0.048 * (j % 2), 0.142, 0.029),
                navy,
            )


def log_cradle():
    staging((0, -4.349, 0), "Lift a timber bundle", 277)
    for s in sides:
        x = s * 0.792
        box((x, 0, 0.297), (0.327, 3.548, 0.433), bark)
        for y in row(3, 1.409):
            box((x, y, 0.136), (0.608, 0.414, 0.272), stone)
        # Uprights kick out at the lip so logs can be lowered from above.
        for u in sides:
            y = u * 1.144
            beam((s * 0.843, y, 0.486), (s * 1.123, y, 1.692), 0.196, wood)
            beam((s * 1.371, y, 0.47), (s * 0.954, y, 1.123), 0.132, bark)
            box((s * 1.371, y, 0.323), (0.258, 1.082, 0.284), wood)
            box(
                (s * 1.101, y, 1.617),
                (0.241, 0.248, 0.267),
                teal,
                0.022,
                (0, s * 0.226, 0),
            )
            box(
                (s * 1.131, y, 1.746),
                (0.186, 0.186, 0.032),
                sand,
                0.01,
                (0, s * 0.226, 0),
            )
    for j, y in enumerate(row(4, 1.015)):
        box((0, y, 0.533), (2.959, 0.251, 0.237), wood)
        for t in sides:
            box((1.373 * t, y, 0.326), (0.304, 0.387, 0.467), bark)
        cyl((0, y, 0.721), 0.142, 1.621, gun, X)
        for t in sides:
            cyl((t * 0.857, y, 0.716), 0.166, 0.167, teal, X)
            cyl((t * 0.961, y, 0.716), 0.091, 0.086, brass, X, n=8)
    if detail(
        "Log rollers, two manually operated dogs, binding bolts and sawyer's rule"
    ):
        for s in sides:
            key = "DogLeft" if s == -1 else "DogRight"
            p = (s * 0.921, 0, 0.612)
            with part(key, p):
                bearing(p, 0.181, 0.511, iron, Y)
                beam(p, (s * 1.018, 0, 1.314), 0.127, orange)
                box((s * 0.922, 0, 1.311), (0.267, 0.189, 0.086), gun)
                for j in range(3):
                    cyl(
                        (0.815 * s, (j - 1) * 0.057, 1.309), 0.032, 0.084, steel, X, n=7
                    )
            motion(key, "z", [-56, 0] if s > 0 else [0, 56])
            for u in sides:
                studs(
                    (s * 1.139, u * 1.261, 1.664),
                    (s * 1.083, u * 1.261, 1.563),
                    2,
                    0.024,
                    Y,
                    steel,
                )
        box((0, -1.743, 0.47), (2.639, 0.06, 0.127), cream)
        for j, x in enumerate(row(25, 0.1)):
            box(
                (x, -1.783, 0.467 - 0.016 * (j % 5 != 2)),
                (0.018, 0.027, 0.111 if j % 5 == 2 else 0.077),
                bark,
            )


def mail_table():
    staging((0, -4.296, 0), "Sort outgoing parcels", 256, datum=None)
    # A parcel turntable, with a movable loading position on the near edge.
    cyl((0, 0.216, 0.341), 1.592, 0.682, navy, n=32)
    cyl((0, 0.216, 0.617), 1.76, 0.177, steel, n=40)
    with part("Sorter", (0, 0.216, 0.768)):
        cyl((0, 0.216, 0.782), 1.702, 0.162, teal, n=48)
        for j in range(16):
            a = j * T / 16
            box(
                (1.597 * cos(a), 0.216 + 1.597 * sin(a), 0.838),
                (0.115, 0.19, 0.069),
                gold if j % 4 == 0 else white,
                0.012,
                (0, 0, a),
            )
        socket("Cargo", (0, -0.47, DECK))
        if detail(
            "String-wrapped parcels, airmail trim, stamp lever and rotating index marks"
        ):
            for j, (x, y, w, d, h) in enumerate(
                [
                    (-1.09, 0.718, 0.617, 0.471, 0.344),
                    (-0.481, 1.327, 0.572, 0.488, 0.514),
                    (0.314, 1.109, 0.871, 0.612, 0.291),
                    (1.064, 0.849, 0.484, 0.367, 0.611),
                ]
            ):
                with at((x, y, DECK + h * 0.5), (0, 0, 0.099 * j - 0.112)):
                    box(O, (w, d, h), [cream, oak, white, honey][j], 0.027)
                    box(O, (w + 0.005, 0.044, h + 0.016), bark)
                    box(O, (0.036, d + 0.012, h + 0.013), bark)
                    box(
                        (0.124 * w, 0.218 * d, h * 0.501),
                        (0.181, 0.124, 0.019),
                        ivory,
                        0.006,
                    )
    motion("Sorter", "y")
    for s in sides:
        x = 1.833 * s
        box((x, 0.077, 1.407), (0.369, 0.483, 2.814), blue, 0.041)
        box((x, 0.077, 0.089), (0.539, 0.706, 0.178), navy)
        box((x, 0.081, 1.788), (0.294, 0.519, 0.818), pane)
        if detail("Laser reader and mail scales fitted to both stanchions"):
            for z in row(4, 0.169):
                disk((x, -0.193, 1.781 + z), 0.044, 0.067, lamp)
            for j in range(3):
                box(
                    (x, -0.171, 0.463 + 0.19 * j),
                    (0.278, 0.031, 0.072),
                    white,
                    0.012,
                    (0, -0.238, 0),
                )
    box((0, 0.076, 2.937), (4.157, 0.613, 0.449), blue, 0.084, k=2)
    box((0, 0.076, 3.161), (4.091, 0.588, 0.09), navy)
    if detail("Raised envelope and two-color postmark"):
        box((0, -0.272, 2.999), (1.194, 0.132, 0.618), white, 0.044)
        for t in sides:
            beam((t * 0.551, -0.359, 3.248), (0, -0.359, 2.882), 0.052, red)
            for j in range(3):
                box(
                    (t * (1.012 + 0.281 * j), -0.246, 2.938),
                    (0.14, 0.044, 0.287),
                    red if j == 1 else white,
                    0.016,
                    (0, 0.25, 0),
                )
        keypad((1.826, -0.241, 1.109), cherry, True)


@group(
    "collection",
    "patisserie_turntable ranger_sling aquarium_fill orchard_packing_belt chilled_dairy timber_bunks parcel_sorter",
)
def collection(i, name):
    (
        patisserie,
        bear_handoff,
        fish_transfer,
        orchard_belt,
        milk_cooling,
        log_cradle,
        mail_table,
    )[i]()


def wire(fixed, moving, tag, r=0.027, c=iron):
    """Vertical, stretch from a fixed bearing to a matching socket on the moving part."""
    import clay

    assert tuple(fixed[:2]) == tuple(moving[:2])
    with part(tag, fixed):
        stick(fixed, moving, r, c, n=8)
    clay.model.info.setdefault("tethers", []).append(
        dict(part=tag, end=tag, length=abs(fixed[2] - moving[2]))
    )


def freight_lift():
    staging((0, -4.14, 0), "Send a piano to a loft", 230, datum=None)
    # Vertical rack elevator. Upper landing is open at the back.
    box((0, 0, 0.236), (3.499, 3.022, 0.472), slate, 0.084)
    for s in sides:
        x = 1.571 * s
        for u in sides:
            y = 1.299 * u
            box((x, y, 0.412), (0.552, 0.483, 0.823), stone)
            cyl((x, y, 3.184), 0.107, 5.644, teal)
            cyl((x, y, 5.943), 0.161, 0.328, brass)
            beam((x, y, 5.218), (x, 0.527 * u, 5.964), 0.116, teal)
        girder((x, 0, 0.374), (x, 0, 6.137), 0.384, steel)
        box((x, 0, 5.986), (0.289, 2.957, 0.242), teal)
        box((x, 0.011, 3.532), (0.287, 2.714, 0.216), teal)
        for z in (1.119, 3.722, 4.725):
            box((x, 0, z), (0.407, 0.339, 0.127), brass)
    box((0, 0, 6.063), (3.699, 3.106, 0.309), teal, 0.068)
    box((0, 0, 6.236), (3.757, 3.158, 0.119), mint, 0.047)
    with part("Lift", (0, 0, 0.708)):
        socket("Cargo", (0, 0, DECK))
        box((0, 0, 0.668), (2.866, 2.916, 0.286), bark)
        planks((0, 0, 0.804), (2.849, 2.868, 0.118), oak, 10)
        caution((0, -1.47, 0.673), 2.581, 0.228, gold, 13)
        for s, key in zip(sides, ("West", "East")):
            x = 1.252 * s
            with at((x, 0, DECK), (0, 0, P / 2)):
                safety_rail(O, 2.591, 1.044, teal, 4)
            box((x, 0, 1.421), (0.173, 0.394, 1.273), teal)
            socket(key, (x, 0, 1.976))
            bearing((1.359 * s, 0, 1.122), 0.157, 0.266, brass, Y)
    motion("Lift", "y", [0, 2.884], "slide")
    for s, k in zip(sides, ("West", "East")):
        wire((s * 1.252, 0, 6.061), (s * 1.252, 0, 1.976), k, 0.042)
    if detail("Twin lift ropes, brass landing indicator, interlock and masonry feet"):
        for s in sides:
            for t in sides:
                block_foot(1.571 * s, 1.299 * t, 0.174, 0.467, 0.495)
            x = s * 1.578
            disk((x, -1.358, 3.417), 0.153, 0.204, navy)
            disk((x, -1.44, 3.417), 0.091, 0.077, lamp)
            for u in range(8):
                box((x, -1.396, 4.161 + u * 0.192), (0.186, 0.044, 0.059), cream)
        keypad((1.581, -1.488, 1.518), cherry, True)
        disk((0, -1.598, 6.032), 0.463, 0.199, brass)
        with at((0, -1.739, 6.066), rot=(0, -P / 2, 0)):
            arrow(O, 0.516, teal)
        winch((0, 0.039, 6.69), 1.76, 0.263)


def pallet_shuttle():
    staging((0, -4.031, 0), "Bring brick pallets to the apron", 273, datum=None)
    # Blue hydraulic shuttle runs along the fixed rails between two bays.
    for t in sides:
        x = t * 1.133
        box((x, 1.837, 0.132), (0.478, 6.437, 0.264), steel)
        box((x, 1.838, 0.276), (0.192, 6.256, 0.181), iron)
        for y in (-1.271, 4.879):
            box((x, y, 0.304), (0.378, 0.224, 0.485), gun)
            box((x, y - 0.016, 0.554), (0.412, 0.231, 0.127), orange)
        for j in range(9):
            y = -0.724 + 0.613 * j
            for s in sides:
                bolt((x + 0.161 * s, y, 0.251), 0.052, Z, gun)
        for j in range(3):
            y = 2.032 + j * 1.349
            box((t * 1.579, y, 0.517), (0.112, 0.133, 1.033), orange)
        box((t * 1.579, 3.361, 1.037), (0.118, 3.539, 0.096), orange)
        box((t * 1.579, 3.361, 0.554), (0.074, 3.456, 0.061), gun)
    box((0, 1.84, 0.163), (0.371, 6.229, 0.266), gun)
    with part("Shuttle", (0, 0, 0.611)):
        box((0, 0, 0.649), (2.844, 2.374, 0.269), blue, 0.061)
        planks((0, 0, 0.803), (2.719, 2.316, 0.12), honey, 10, False)
        socket("Cargo", (0, 0, DECK))
        for s in sides:
            x = s * 1.133
            for y in row(2, 1.669):
                cyl((x, y, 0.514), 0.149, 0.248, tire, X)
                cyl((x + s * 0.135, y, 0.514), 0.087, 0.066, brass, X)
            box((1.23 * s, 0, 0.893), (0.138, 2.293, 0.111), gold)
            box((s * 0.834, -1.177, 0.624), (0.619, 0.098, 0.117), navy)
        for x in row(2, 0.647):
            box((x, -1.156, 0.648), (0.462, 0.165, 0.177), iron)
            box((x, -1.242, 0.646), (0.336, 0.023, 0.089), ink)
    motion("Shuttle", "z", [-3.601, 0], "slide")
    if detail(
        "Tail stop, rack teeth, pallet forks, safety fence and recessed roller hubs"
    ):
        for y in row(29, 0.206):
            box((0, y + 1.826, 0.337), (0.361, 0.093, 0.145), steel)
        box((0, 5.056, 0.566), (3.161, 0.353, 1.132), blue, 0.073)
        caution((0, 4.841, 0.828), 2.658, 0.361, gold, 15)
        for s in sides:
            warning_lamp((1.321 * s, 5.054, 1.139), orange, 0.139)
        box((-1.579, 1.653, 0.632), (0.306, 0.379, 1.264), navy)
        keypad((-1.579, 1.449, 1.174), orange, True)


def port_sling():
    staging((0, -3.844, 0), "Sling cargo across the quay", 306, datum=None)
    # A side-mounted harbour derrick. The tower rotates with the hook.
    x = 3.207
    box((x, 0, 0.218), (2.978, 3.148, 0.436), stone, 0.093)
    cyl((x, 0, 0.656), 1.327, 0.571, navy, n=24)
    cyl((x, 0, 1.028), 1.108, 0.217, steel, n=24)
    with part("Slew", (x, 0, 1.136)):
        cyl((x, 0, 1.34), 1.224, 0.404, orange, n=24)
        trellis((x, 0, 1.465), (x, 0, 6.179), 0.981, orange, 7, True)
        trellis((x, 0, 2.248), (0, 0, 5.488), 0.726, orange, 6, True)
        box((x + 0.897, 0, 1.875), (1.354, 1.623, 0.847), navy, 0.116)
        plant_seat((x, -1.078, 1.487), 1.298, 1.149, 1.736, orange)
        bearing((x, 0, 6.064), 0.348, 1.229, iron, Y)
        bearing((0, 0, 5.494), 0.309, 0.866, gun, Y)
        for s in sides:
            stick((x, s * 0.267, 6.339), (-0.038, s * 0.267, 5.764), 0.036, iron)
            stick(
                (x + 0.287, s * 0.268, 6.131), (x + 0.987, s * 0.268, 2.294), 0.032, gun
            )
        with part("Basket", (0, 0, 0.753)):
            socket("Cargo", (0, 0, DECK))
            socket("Line", (0, 0, 3.721))
            box((0, 0, 0.676), (1.864, 1.791, 0.213), navy)
            planks((0, 0, 0.809), (1.796, 1.761, 0.108), honey, 8)
            box((0, 0, 2.446), (1.808, 1.656, 0.212), orange, 0.053)
            for u in sides:
                for s in sides:
                    a, b = 0.836 * s, 0.769 * u
                    stick((a, b, 0.684), (a, b, 2.441), 0.036, iron)
                    stick((a, b, 2.516), (0, 0, 3.415), 0.032, gun)
            ring((0, 0, 3.422), 0.128, 0.04, brass, Y)
            cyl((0, 0, 3.638), 0.124, 0.189, iron)
            if detail(
                "Weathered slat carrier, spreader cables, tag-line rings and hook cheeks"
            ):
                caution((0, -0.801, 2.431), 1.51, 0.183, gold, 6)
                for t in sides:
                    ring((0.744 * t, -0.911, 0.711), 0.077, 0.022, steel, Y, n=12, k=5)
                    disk((0, 0.117 * t, 3.614), 0.116, 0.055, orange)
        wire((0, 0, 5.481), (0, 0, 3.721), "Line", 0.052)
        if detail("Cab step, slew drive, ladder stays and cable return"):
            with at((x + 0.531, 0, 0), (0, 0, P / 2)):
                ladder_rail((0, 0, 2.346), (0, 0, 5.934), 0.492, gun, 13)
            warning_lamp((x, 0, 6.367), red)
            for y in row(8, 0.163):
                box((x + 1.591, y, 1.873), (0.064, 0.063, 0.541), steel)
            box((x, -1.421, 1.326), (1.414, 0.814, 0.176), iron)
            box((x, -1.058, 1.391), (0.429, 1.041, 0.284), iron)
    motion("Slew", "y", [-155, 155])
    motion("Basket", "y", [-0.522, 1.321], "slide")
    for u, v in circle(12):
        bolt((x + u * 1.223, 1.223 * v, 0.939), 0.079, Z, steel)


def straddle():
    staging((0, -3.994, 0), "Transfer a field generator between lanes", 288, datum=None)
    for s in sides:
        x = 4.319 * s
        for t in sides:
            y = t * 1.319
            # Rail head, flange and wheel chock assembly.
            box((x, y, 0.092), (0.171, 1.872, 0.184), steel)
            cyl((x, y, 0.438), 0.257, 0.268, iron, X)
            cyl((x + s * 0.143, y, 0.436), 0.149, 0.071, red, X)
            beam((x, y, 0.731), (x, t * 0.625, 5.129), 0.278, red)
            box((x, y, 0.586), (0.49, 0.842, 0.399), red, 0.071)
            box((x, y, 0.72), (0.541, 0.948, 0.172), cream)
            for h in (0.837, 2.945):
                box(
                    (x, t * (1.34 - 0.168 * (h - 0.71)), h), (0.32, 0.394, 0.174), cream
                )
            if s < 0:
                box((0, 0.621 * t, 5.153), (9.684, 0.441, 0.489), red)
        box((x, 0, 0.791), (0.412, 3.567, 0.357), navy)
        box((x, 0, 2.479), (0.243, 2.221, 0.167), red)
        for y in row(2, 2.614):
            box((x, y, 0.017), (0.838, 1.946, 0.034), navy)
        box((x, 0, 5.426), (0.336, 1.858, 0.144), navy)
    with part("Traveler", (0, 0, 5.493)):
        box((0, 0, 5.492), (2.017, 1.917, 0.206), gold)
        for t in sides:
            p = (0.717 * t, 0, 5.671)
            bearing(p, 0.22, 1.723, gun, Y)
        box((0, 0, 5.736), (0.94, 1.092, 0.446), teal)
        with part("Cradle", (0, 0, 0.776)):
            box((0, 0, 0.726), (2.236, 1.661, 0.274), teal)
            socket("Cargo", (0, 0, DECK))
            for s, key in zip(sides, ["Port", "Starboard"]):
                box((s * 0.951, 0, 1.882), (0.196, 0.194, 2.331), orange)
                socket(key, (s * 0.951, 0, 3.122))
                for t in sides:
                    beam(
                        (s * 0.951, t * 0.726, 0.72),
                        (s * 0.951, 0, 1.39),
                        0.111,
                        orange,
                    )
            box((0, 0, 3.039), (2.284, 0.476, 0.303), orange)
            caution((0, -0.251, 3.021), 1.819, 0.217, gold, 9)
        for s, key in zip(sides, ["Port", "Starboard"]):
            wire((s * 0.951, 0, 5.419), (s * 0.951, 0, 3.122), key, 0.047)
        warning_lamp((0, 0, 5.957))
    motion("Traveler", "x", [-2.298, 2.298], "slide")
    motion("Cradle", "y", [-0.53, 1.696], "slide")
    if detail(
        "Suspended operator booth, trolley buffer blocks and high visibility rail markings"
    ):
        plant_seat((4.286, -1.453, 3.174), 1.436, 1.36, 1.842, red)
        box((4.279, -1.361, 3.055), (1.577, 1.722, 0.243), navy)
        for s in sides:
            for j in range(2):
                box(
                    (s * (3.306 + 0.429 * j), -0.859, 5.141),
                    (0.214, 0.069, 0.434),
                    ivory,
                    0.019,
                    (0, 0.247, 0),
                )
            warning_lamp((4.319 * s, 0, 5.521), red)
            for t in sides:
                box((s * 4.718, t * 0.646, 5.472), (0.133, 0.561, 0.421), iron)
        with at((-4.49, 0, 0), rot=(0, 0, P / 2)):
            ladder_rail((0, 0, 0.866), (0, 0, 5.318), 0.588, gun, 13)


def gondola():
    staging((0, -4.057, 0), "Receive an alpine ice sculpture", 337, datum=None)
    for s in sides:
        x = 3.797 * s
        box((x, 0, 0.398), (1.547, 2.161, 0.796), stone, 0.076)
        for t in sides:
            beam((x, t * 0.723, 0.66), (x, t * 0.28, 5.97), 0.369, pine)
            box((x, t * 0.724, 0.92), (0.473, 0.443, 0.553), teal)
        box((x, 0, 5.917), (0.734, 2.809, 0.279), teal)
        for t in sides:
            disk((x, t * 0.969, 6.196), 0.432, 0.256, iron)
            disk((x, t * 1.123, 6.196), 0.301, 0.126, teal)
            bolt((x, t * 1.214, 6.196), 0.119, Y, gilt)
            beam((x, 0, 4.554), (x, t * 1.194, 5.887), 0.184, pine)
    for s in sides:
        cyl((0, 0.969 * s, 6.621), 0.047, 10.813, iron, X, n=10)
        cyl((0, 0.969 * s, 5.771), 0.029, 10.813, gun, X, n=8)
    socket("CableLeft", (-5.406, 0, 6.621))
    socket("CableRight", (5.406, 0, 6.621))
    with part("Gondola", (0, 0, 6.62)):
        socket("Cargo", (0, 0, DECK))
        box((0, 0, 0.627), (2.911, 2.86, 0.322), teal, 0.14, k=2)
        planks((0, 0, 0.798), (2.784, 2.759, 0.13), honey, 9)
        for s in sides:
            x = 1.331 * s
            for t in sides:
                beam((x, 1.297 * t, 0.714), (x * 0.716, t * 1.16, 3.637), 0.115, teal)
                beam((x * 0.716, t * 1.16, 3.637), (0, t * 0.973, 4.781), 0.125, cream)
            box((x, 0, 1.22), (0.13, 2.625, 0.751), red)
            cyl((x, 0, 1.612), 0.063, 2.736, ivory, Y)
            box((0, 0.969 * s, 5.692), (0.173, 0.161, 1.891), teal)
            box((0, 0.969 * s, 6.529), (1.286, 0.183, 0.23), teal)
            for u in sides:
                bearing((u * 0.396, 0.969 * s, 6.79), 0.157, 0.327, red, Y)
        box((0, 0, 3.657), (2.316, 2.724, 0.192), red, 0.073)
        box((0, 0, 4.788), (0.16, 2.139, 0.198), teal)
        if detail(
            "Snow cap, brass trolley wheels, removable gate and brass rescue badge"
        ):
            box((0, 0, 3.78), (2.291, 2.717, 0.097), white, 0.043, k=2)
            box((0, 1.289, 1.218), (2.625, 0.143, 0.747), red)
            disk((0, -1.445, 0.633), 0.197, 0.102, ivory)
            cross_symbol((0, -1.516, 0.622), 0.141, cherry)
            for j in range(7):
                x = -0.868 + j * 0.287
                ell(
                    (x, -1.364, 3.73),
                    (0.196, 0.089, 0.093 * (1 + 0.284 * cos(j * 1.91))),
                    white,
                    n=10,
                )
            for s in sides:
                for j in range(3):
                    box(
                        (1.397 * s, (j - 1) * 0.214, 1.169),
                        (0.028, 0.144, 0.492),
                        white,
                        0.013,
                        (0.276, 0, 0),
                    )
    motion("Gondola", "x", [-1.481, 1.481], "slide")


def containment():
    staging(
        (0, -4.195, 0), "Lower the research magnet into a field lock", 314, datum=None
    )
    cyl((0, 0, 0.287), 1.693, 0.574, indigo, n=16, b=0.082)
    cyl((0, 0, 0.564), 1.622, 0.151, steel, n=16)
    with part("Lock", (0, 0, 0.683)):
        cyl((0, 0, 0.712), 1.228, 0.302, navy, n=16)
        socket("Cargo", (0, 0, DECK))
        for j in range(12):
            with at(rot=(0, 0, j * T / 12)):
                box((0, -1.145, 0.822), (0.231, 0.083, 0.096), "L71edee", 0.014)
    motion("Lock", "y")
    for s, key in zip(sides, ("North", "South")):
        x = s * 1.72
        c = red if s < 0 else blue
        box((x, 0, 0.406), (0.878, 1.401, 0.812), gun, 0.081)
        box((x, 0, 1.682), (0.603, 0.823, 2.468), indigo, 0.106, k=2)
        cyl((x, 0, 1.709), 0.49, 1.732, copper)
        for j in range(9):
            ring((x, 0, 1.067 + 0.163 * j), 0.489, 0.063, brass, n=16, k=6)
        for z in (0.911, 2.527):
            cyl((x, 0, z), 0.604, 0.219, c)
        box((x, 0, 2.842), (0.716, 1.246, 0.281), c, 0.084)
        with part(key, (s * 1.192, 0, 1.678)):
            cyl((s * 1.173, 0, 1.678), 0.272, 0.707, steel, X)
            box((s * 1.103, 0, 1.678), (0.227, 0.942, 1.443), c, 0.105, k=2)
            box((s * 0.973, 0, 1.678), (0.09, 0.746, 1.253), ivory, 0.033)
        motion(key, "x", [-0.105, 0.19] if s > 0 else [-0.19, 0.105], "slide")
    if detail(
        "Red and blue coils, paired field shoes, polarity marks and isolated power loop"
    ):
        for s in sides:
            x = s * 1.72
            disk((x, -0.644, 2.814), 0.158, 0.061, white)
            box((x, -0.687, 2.817), (0.221, 0.047, 0.044), red if s < 0 else blue)
            if s < 0:
                box((x, -0.684, 2.816), (0.042, 0.048, 0.219), red)
            tube(
                [
                    (x, 0.293, 2.748),
                    (x, 0.857, 2.709),
                    (x, 1.143, 2.453),
                    (s * 1.608, 1.348, 1.044),
                    (s * 1.406, 1.376, 0.494),
                    (s * 1.186, 1.104, 0.407),
                ],
                0.085,
                rubber,
                n=9,
            )
            warning_lamp((x, 0, 2.981), red if s < 0 else sky)
            for j in range(3):
                disk(
                    (x + (j - 1) * 0.181, -0.698, 0.479),
                    0.052,
                    0.076,
                    ["L7ddfff", gold, red][j],
                )
        keypad((0, -1.673, 0.369), indigo, True)


def weighbridge():
    staging((0, 0, 0.253), "Weigh a truck and load")
    for s in sides:
        x = 1.731 * s
        box((x, 0, 0.091), (0.538, 6.222, 0.182), stone)
        for y in row(3, 2.484):
            cyl((x, y, 0.247), 0.171, 0.257, gun)
            cyl((x, y, 0.357), 0.138, 0.093, gold)
        box((x, 0, 0.43), (0.243, 6.041, 0.189), orange)
        with at((0, 3.471 * s, 0), rot=(0, 0, 0 if s > 0 else P)):
            # Ramp profile in YZ.
            with at(rot=(0, 0, P / 2)):
                poly(
                    [(-0.548, 0), (0.781, 0), (0.781, 0.041), (-0.548, 0.253)],
                    0,
                    2.973,
                    slate,
                    F,
                )
        for j in range(7):
            box((x, (j - 3) * 0.856, 0.434), (0.25, 0.419, 0.193), cream)
    box((0, 0, 0.044), (2.943, 5.844, 0.088), iron)
    with part("Pan", (0, 0, 0.18)):
        socket("Vehicle", (0, 0, 0.253))
        box((0, 0, 0.178), (2.972, 5.85, 0.15), gun, 0.032)
        for t in sides:
            x = 0.879 * t
            box((x, 0, 0.224), (0.732, 5.744, 0.055), slate)
            for j in range(10):
                box((x, (j - 4.5) * 0.568, 0.247), (0.719, 0.061, 0.012), steel, 0.006)
    motion("Pan", "y", [-0.052, 0], "slide")
    # Scale read-out sits to the driver's left and clear of the mirror.
    box((-2.324, 0.761, 0.129), (1.443, 1.041, 0.258), stone)
    cyl((-2.318, 0.762, 1.117), 0.114, 1.917, green)
    disk((-2.318, 0.76, 2.149), 0.612, 0.297, green)
    disk((-2.318, 0.59, 2.149), 0.536, 0.061, cream)
    if detail(
        "Weighbridge sight dial, pressure feet, receipt slot and red limit sector"
    ):
        for j in range(16):
            a = -0.672 + j * 0.299
            c = red if j < 4 else green
            stick(
                (-2.318 + 0.39 * cos(a), 0.547, 2.149 + 0.39 * sin(a)),
                (-2.318 + 0.478 * cos(a), 0.547, 2.149 + 0.478 * sin(a)),
                0.017,
                c,
                n=6,
            )
        with part("Needle", (-2.318, 0.504, 2.149)):
            stick((-2.379, 0.498, 2.069), (-2.085, 0.498, 2.51), 0.033, red, 0.012)
            disk((-2.318, 0.486, 2.149), 0.063, 0.087, brass)
        motion("Needle", "z", [-198, 91])
        keypad((-2.32, 0.573, 1.243), green, True)
        for t in sides:
            box((1.797 * t, -2.693, 0.702), (0.143, 0.147, 0.423), gun)
            warning_lamp((1.797 * t, -2.693, 0.912), orange)


@group(
    "transfer",
    "loft_freight_lift pallet_shuttle quayside_sling straddle_hoist ice_gondola field_lock weighbridge",
)
def transfer(i, name):
    (
        freight_lift,
        pallet_shuttle,
        port_sling,
        straddle,
        gondola,
        containment,
        weighbridge,
    )[i]()


def rescue_winch():
    staging((0, -4.38, 0), "Recover a truck by the hitch")
    # Rock anchors, D shackles, opposed hawse rollers, a motor and a brake.
    box((0, 0.015, 0.214), (3.793, 2.362, 0.428), stone, 0.073)
    box((0, 0, 0.501), (3.319, 1.792, 0.162), navy)
    for s in sides:
        x = s * 0.944
        poly(
            [
                (x - 0.172, 0.53),
                (x + 0.172, 0.53),
                (x + 0.138, 1.648),
                (x - 0.143, 1.648),
            ],
            -0.029,
            0.889,
            orange,
            F,
        )
        bearing((x, 0, 1.241), 0.307, 0.468, iron)
        for t in sides:
            beam((x, 0, 1.338), (x, 0.763 * t, 0.562), 0.167, orange)
            bolt((x, 0.783 * t, 0.612), 0.097, Z, gun)
            box((s * 1.613, 0.887 * t, 0.457), (0.316, 0.326, 0.08), gun)
            bolt((s * 1.615, 0.887 * t, 0.547), 0.107, Z, steel)
        cyl((0.761 * s, -1.031, 0.801), 0.126, 0.847, red)
        cyl((0.761 * s, -1.031, 0.873), 0.153, 0.467, steel)
    with part("Drum", (0, 0, 1.241)):
        cyl((0, 0, 1.241), 0.444, 1.746, gun, X)
        for t in sides:
            cyl((t * 0.714, 0, 1.241), 0.667, 0.097, red, X, n=24)
        for x in row(15, 0.084):
            ring((x, 0, 1.241), 0.469, 0.056, sand, X, n=20, k=6)
        if detail(
            "Braided winch drum, rewind clutch, guide rollers and flanged disc hubs"
        ):
            for j in range(6):
                a = j * T / 6
                for t in sides:
                    bolt(
                        (t * 0.78, 0.571 * cos(a), 1.241 + 0.571 * sin(a)),
                        0.049,
                        X,
                        steel,
                    )
    motion("Drum", "x")
    for z in (0.543, 1.094):
        cyl((0, -1.019, z), 0.115, 1.542, chrome, X)
    tube(
        [
            (0.027, -0.12, 0.777),
            (0.015, -0.467, 0.737),
            (0, -0.962, 0.719),
            (0, -1.311, 0.623),
            (0, -1.722, 0.477),
        ],
        0.056,
        sand,
        n=9,
    )
    cyl((1.411, 0, 1.237), 0.367, 0.587, teal, X)
    box((1.424, 0, 0.657), (0.491, 0.659, 0.398), gun)
    socket("Cable", (0, -1.766, 0.463))
    if detail("Cast tow hook, drum brake, recessed motor fins and beacon stalks"):
        with part("Hook", (0, -1.752, 0.47)):
            cyl((0, -1.719, 0.476), 0.101, 0.212, steel, (0, -1, -0.365))
            arc((0, -1.894, 0.334), 0.129, 0.049, brass, 2.951, 7.527, X, n=18)
            box((0, -1.855, 0.421), (0.088, 0.176, 0.105), brass, 0.025)
        motion("Hook", "x", [-16, 24])
        for x in row(5, 0.078):
            cyl((x + 1.399, 0, 1.237), 0.402, 0.032, teal, X)
        for s in sides:
            x = 1.612 * s
            cyl((x, 0.746, 1.387), 0.073, 1.794, iron)
            box((x, 0.747, 1.961), (0.342, 0.232, 0.445), orange)
            disk((x, 0.614, 1.968), 0.122, 0.091, lamp)
            warning_lamp((x, 0.741, 2.28), orange)
        keypad((-1.364, -0.432, 0.984), orange)
        box((-1.367, -0.231, 0.736), (0.363, 0.457, 0.659), iron)


def rollback():
    staging((0, 0, 0.63), "Tip a disabled truck onto a recovery bed")
    # A short ramp is part of the bed. Negative local X rotation lifts the front.
    for s in sides:
        x = 1.237 * s
        box((x, 0, 0.161), (0.643, 5.196, 0.322), steel)
        box((x, -0.16, 0.304), (0.381, 4.239, 0.19), iron)
        box((x, 1.981, 0.337), (0.407, 0.827, 0.354), orange)
        bearing((x, 2.067, 0.425), 0.184, 0.619, gun)
        for y in row(5, 1.122):
            bolt((x * 1.176, y, 0.323), 0.049, Z, gun)
    with part("Tilt", (0, 4.212, 0.019)):
        socket("Vehicle", (0, 0, 0.63))
        box((0, 0, 0.523), (3.02, 5.837, 0.214), navy, 0.061)
        for s in sides:
            x = s * 1.454
            box((x, 0, 0.686), (0.193, 5.799, 0.214), orange)
            for y in row(8, 0.687):
                box((x, y, 0.704), (0.207, 0.286, 0.19), cream)
            box((s * 0.856, 0, 0.623), (0.706, 5.633, 0.014), slate, 0.005)
            for j in range(16):
                box((s * 0.852, (j - 7.5) * 0.344, 0.627), (0.559, 0.038, 0.014), steel)
            box((1.261 * s, -2.752, 1.141), (0.212, 0.222, 1.173), orange)
            warning_lamp((1.261 * s, -2.752, 1.736))
        for z in (0.846, 1.628):
            box((0, -2.797, z), (2.917, 0.184, 0.172), orange)
        with at((0, 2.901, 0.413), rot=(0, 0, P / 2)):
            poly(
                [(-0.043, 0), (1.311, -0.394), (1.311, -0.322), (-0.043, 0.216)],
                0,
                3.009,
                navy,
                F,
            )
        if detail(
            "Tow strop rings, guide markings, punched headboard and a hand capstan"
        ):
            caution((0, -2.884, 1.344), 2.417, 0.261, gold, 11)
            for j in row(8, 0.276):
                box((j, -2.798, 1.217), (0.116, 0.093, 0.942), gun)
            winch((0, -2.626, 0.89), 0.942, 0.176)
            for t in sides:
                for y in row(4, 1.247):
                    ring((1.546 * t, y, 0.693), 0.086, 0.019, steel, X, n=12, k=6)
        for s, key in zip(sides, ("NearRam", "FarRam")):
            socket(key, (s * 0.93, -1.518, 0.463))
    motion("Tilt", "x", [-5.9, 0])
    # The ramp toe stays on the floor while the cylinders telescope under the bed.
    for s, key in zip(sides, ("NearRam", "FarRam")):
        wire((s * 0.93, -1.518, 0.166), (s * 0.93, -1.518, 0.463), key, 0.102, chrome)

        box((s * 0.93, -1.506, 0.189), (0.337, 0.742, 0.258), gun)
        cyl((s * 0.93, -1.518, 0.336), 0.143, 0.237, orange)
        for y in row(2, 4.403):
            box((s * 0.898, y, 0.083), (0.521, 0.673, 0.166), navy)


def rinse():
    staging(O, "Rinse road mud from the truck")
    # A hoop of small brass jets rides along two ceiling rails.
    for t in sides:
        x = 1.971 * t
        box((x, 0, 0.147), (0.612, 6.197, 0.294), sky, 0.071)
        for y in row(2, 5.524):
            box((x, y, 1.846), (0.396, 0.542, 3.627), teal, 0.071)
            box((x, y, 0.576), (0.479, 0.577, 0.849), navy)
            for z in (1.026, 3.384):
                box((x, y, z), (0.454, 0.626, 0.13), white)
        box((x, 0, 3.613), (0.461, 6.321, 0.311), aqua, 0.043)
        cyl((x * 0.823, 0, 3.453), 0.078, 6.249, chrome, Y)
        for j in range(3):
            y = 2.614 * (j - 1)
            box((x * 0.906, y, 3.613), (0.638, 0.142, 0.194), aqua)
        for y in row(8, 0.737):
            box((x, y, 0.28), (0.536, 0.11, 0.037), navy)
    for y in row(2, 5.664):
        box((0, y, 3.787), (4.592, 0.612, 0.49), aqua, 0.151, k=2)
        box((0, y, 4.031), (4.208, 0.604, 0.076), white, 0.036)
    with part("Rinse", (0, 0, 3.457)):
        for s in sides:
            x = s * 1.622
            cyl((x, 0, 3.453), 0.15, 0.441, teal, Y)
            box((x, 0, 3.291), (0.238, 0.314, 0.337), blue)
            cyl((x, 0, 1.87), 0.088, 2.739, steel)
            cyl((x, 0, 0.491), 0.11, 0.084, teal)
            for z in row(6, 0.427):
                cyl(
                    (s * 1.507, 0, 1.794 + z),
                    0.066,
                    0.172,
                    brass,
                    X,
                    r2=0.038 if s < 0 else 0.067,
                )
        cyl((0, 0, 3.219), 0.11, 3.196, chrome, X)
        for x in row(7, 0.42):
            cyl((x, 0, 3.077), 0.054, 0.162, brass, r2=0.077)
            ring((x, 0, 3.019), 0.047, 0.021, teal, n=10, k=6)
    motion("Rinse", "z", [-2.23, 2.23], "slide")
    if detail("Spray nozzles, reservoir, coin box, station lights and soap bubbles"):
        for t in sides:
            disk((t * 1.871, -3.162, 3.762), 0.156, 0.082, lamp)
            for j, r in enumerate([0.081, 0.179, 0.11]):
                disk(
                    (t * (0.934 + 0.269 * j), -3.139, 3.754 + 0.072 * cos(j * 2.1)),
                    r,
                    0.067,
                    white,
                )
                disk(
                    (t * (0.934 + 0.269 * j), -3.178, 3.754 + 0.072 * cos(j * 2.1)),
                    r * 0.74,
                    0.023,
                    sky,
                )
        mini_truck((0, -3.193, 3.791), 0.827, navy)
        keypad((-1.964, -3.071, 1.328), cherry, True)
        cyl((2.66, 0.461, 0.927), 0.457, 1.854, sky)
        ell((2.66, 0.461, 1.866), (0.454, 0.454, 0.197), ice)
        cyl((2.66, 0.461, 2.064), 0.181, 0.104, blue)
        for z in (0.261, 1.726):
            ring((2.66, 0.461, z), 0.444, 0.039, teal, n=18, k=6)
        tube(
            [
                (2.681, 0.476, 2.023),
                (2.681, 0.476, 2.471),
                (2.53, 0.476, 2.767),
                (2.014, 0.476, 3.301),
                (1.997, 0.476, 3.564),
            ],
            0.068,
            aqua,
        )


def tire_cart():
    from kits.workshop import casters, fronts, spanner, driver

    staging((3.093, 0, 0), "Swap a blown tire")
    casters(2.274, 1.026, 0.139, 0.139)
    box((0, 0, 0.332), (2.741, 1.257, 0.199), cherry, 0.06)
    box((-0.569, 0, 0.758), (1.432, 1.183, 0.826), red, 0.081)
    fronts((-0.563, -0.588, 0.756), 1.19, 0.651, 4, cherry)
    box((-0.577, 0, 1.174), (1.564, 1.251, 0.136), honey, 0.038)
    for x in (0.349, 1.198):
        cyl((x, 0, 0.663), 0.059, 0.582, gun)
        cyl((x, 0, 0.854), 0.111, 0.073, orange)
    with part("Spindle", (0.774, 0, 0.922)):
        with at((0.774, 0, 0.922), rot=(0, 0, -P / 2)):
            wheel(0.463, 0.257, ivory, "road", 6, gun)
    motion("Spindle", "z")
    cyl((0.774, 0, 0.93), 0.068, 1.128, gun, Y)
    box((0.774, 0.488, 0.929), (0.176, 0.211, 1.133), iron)
    box((0.774, -0.548, 0.928), (0.483, 0.151, 0.073), orange, rot=(0, 0.47, 0))
    box((-0.558, 0.531, 1.721), (1.407, 0.11, 1.126), teal, 0.042)
    box((-0.558, 0.543, 2.304), (1.548, 0.307, 0.109), cherry)
    if detail(
        "Torque key, socket tray, rubber air hose, patch tin and colour-coded pressure gauge"
    ):
        for j in range(3):
            with at((-0.992 + 0.174 * j, 0.402, 1.864), (0, 0, 0.12)):
                spanner(0.048 + 0.009 * j, steel, j != 2)
            disk((-0.996 + 0.175 * j, 0.434, 2.011), 0.035, 0.123, brass)
        gauge((-0.206, 0.44, 1.931), 0.235)
        box((-0.783, -0.227, 1.293), (0.864, 0.402, 0.124), navy)
        for j, x in enumerate(row(6, 0.126)):
            cyl((-0.78 + x, -0.246, 1.39), 0.045, 0.136, chrome, n=8)
            cyl((-0.78 + x, -0.246, 1.459), 0.022 + 0.002 * j, 0.009, iron, n=6)
        cyl((-0.084, 0.088, 1.339), 0.146, 0.219, cream)
        cyl((-0.084, 0.088, 1.452), 0.156, 0.04, blue)
        for t in sides:
            box((-1.442, t * 0.378, 1.139), (0.258, 0.076, 0.081), gun)
        cyl((-1.542, 0, 1.139), 0.057, 0.794, tire, Y)
        for j in range(4):
            ring((-1.347 - j * 0.047, 0, 0.76), 0.311 + 0.012 * j, 0.032, navy, X, k=6)
        tube(
            [
                (-1.477, 0.116, 0.431),
                (-1.551, -0.347, 0.309),
                (-1.487, -0.718, 0.549),
                (-1.352, -0.747, 0.946),
                (-1.203, -0.665, 1.137),
            ],
            0.029,
            navy,
        )
        box((-1.214, -0.643, 1.143), (0.153, 0.083, 0.214), gun, 0.016, (0, 0.512, 0))
        stick((-1.18, -0.649, 1.205), (-1.014, -0.663, 1.258), 0.018, chrome)


def fuel_stop():
    staging((3.303, -0.086, 0), "Refuel beside the island")
    box((0, 0, 0.117), (2.719, 4.231, 0.234), stone, 0.107, k=3)
    box((0, 0, 0.233), (2.672, 4.147, 0.057), cream)
    for s in sides:
        cyl((0.911, s * 1.731, 0.646), 0.111, 0.948, red)
        cyl((0.911, s * 1.731, 0.942), 0.122, 0.222, white)
        ell((0.911, 1.731 * s, 1.074), (0.112, 0.111, 0.099), red)
    # A curved porcelain pump and a clockwork dial under a swept canopy.
    box((0.386, -0.481, 0.386), (1.062, 0.862, 0.246), navy, 0.087)
    box((0.386, -0.481, 1.229), (0.957, 0.757, 1.707), red, 0.147, k=3)
    box((0.386, -0.487, 1.711), (1.003, 0.784, 0.943), ivory, 0.167, k=3)
    gauge((0.386, -0.886, 1.797), 0.312)
    disk((0.936, -0.466, 1.737), 0.247, 0.189, navy, X)
    cyl((0.39, -0.481, 2.246), 0.127, 0.313, red)
    disk((0.39, -0.481, 2.491), 0.352, 0.244, red)
    disk((0.39, -0.642, 2.491), 0.296, 0.108, lamp)
    poly(
        [
            (0.276, 2.299),
            (0.391, 2.464),
            (0.267, 2.464),
            (0.432, 2.714),
            (0.412, 2.529),
            (0.533, 2.529),
        ],
        0.711,
        0.031,
        coral,
        F,
    )
    cyl((-0.741, 0.411, 1.918), 0.178, 3.369, teal)
    cyl((-0.741, 0.411, 0.699), 0.271, 0.976, navy, r2=0.226)
    box((0.111, 0, 3.598), (3.847, 4.413, 0.287), red, 0.143, k=3)
    box((0.137, 0, 3.738), (3.624, 4.267, 0.166), ivory, 0.081, k=3)
    for s in sides:
        beam((-0.743, 0.408, 2.913), (0.764, 1.327 * s, 3.521), 0.114, teal)
    if detail("Return hose, stowed trigger, card slot, canopy tubes and an oil shelf"):
        socket("Nozzle", (0.947, -0.84, 1.193))
        with part("Hose", (0.899, -0.459, 1.758)):
            curl(
                [
                    (0.936, -0.484, 1.726),
                    (1.45, -0.456, 2.128),
                    (1.41, -0.639, 0.284),
                    (1.152, -0.893, 0.337),
                ],
                0.045,
                tire,
                n=10,
            )
            curl(
                [
                    (1.152, -0.893, 0.337),
                    (0.847, -1.094, 0.381),
                    (1.268, -0.839, 1.011),
                    (0.958, -0.862, 1.081),
                ],
                0.045,
                tire,
                n=10,
            )
            box(
                (0.944, -0.859, 1.121),
                (0.139, 0.144, 0.337),
                teal,
                0.03,
                (0, -0.287, 0),
            )
            stick((0.928, -0.825, 1.223), (0.801, -0.724, 1.364), 0.039, chrome)
        motion("Hose", "x", [-8, 12])
        for y in row(2, 3.349):
            box((0.212, y, 3.432), (2.688, 0.203, 0.077), lamp)
        for z in (0.337, 0.962):
            box((-0.256, 1.346, z), (1.364, 0.681, 0.12), teal)
        for s in sides:
            box((-0.256 + s * 0.617, 1.34, 0.668), (0.119, 0.648, 0.766), navy)
        for j in range(4):
            bottle(
                (-0.666 + 0.262 * j, 1.39, 0.399),
                0.106,
                0.426,
                [gold, red, sky, teal][j],
                navy,
            )
        box((0.386, -0.855, 1.104), (0.631, 0.07, 0.141), navy)
        box((0.386, -0.902, 1.127), (0.358, 0.044, 0.024), ink)
        for j in range(3):
            box((0.375, -0.872, 0.684 + j * 0.086), (0.411, 0.032, 0.038), cream)


def callout():
    from kits.workshop import spanner

    staging((3.629, 0, 0), "Call the tow dispatcher")
    box((0, 0, 0.144), (3.316, 3.038, 0.288), slate, 0.083)
    box((0, 0.171, 0.984), (2.498, 2.214, 1.439), cherry, 0.073)
    for t in sides:
        for u in sides:
            box((1.174 * t, 0.171 + 1.027 * u, 2.227), (0.158, 0.171, 1.817), ivory)
        box((t * 1.163, 0.16, 2.273), (0.096, 1.928, 1.337), pane)
        for y in (-0.281, 0.583):
            box((t * 1.222, y, 2.313), (0.081, 0.081, 1.317), white)
    box((0, -0.822, 2.337), (2.238, 0.128, 1.263), pane)
    box((0, 1.21, 2.294), (2.261, 0.139, 1.336), pane)
    box((0, -0.957, 1.656), (2.56, 0.711, 0.145), honey, 0.037)
    box((0, 0.138, 3.033), (2.671, 2.453, 0.272), ivory, 0.063)
    hip((0, 0.138, 3.226), 2.622, 2.521, 0.49, red, 0.253)
    disk((0, -1.398, 3.179), 0.468, 0.178, cream)
    with at((0, -1.509, 3.176), (0, 0.767, 0)):
        spanner(0.081, navy, True)
    if detail(
        "Call box receiver, tow pictogram, dispatch log, rooftop radio and magnetic pen"
    ):
        mini_truck((-0.398, -0.956, 0.988), 0.972, white)
        stick((-0.863, -0.976, 1.303), (-0.971, -0.981, 1.411), 0.034, white)
        stick((-0.971, -0.981, 1.411), (-0.971, -0.981, 1.171), 0.024, gilt)
        ring((-0.971, -1.002, 1.128), 0.044, 0.014, gilt, Y)
        box((0.511, -0.972, 0.991), (0.726, 0.316, 0.891), teal, 0.073, k=2)
        for x in row(3, 0.119):
            for z in row(4, 0.099):
                box((0.579 + x, -1.138, 1.126 + z), (0.084, 0.049, 0.072), ivory)
        box((0.569, -1.143, 0.763), (0.286, 0.048, 0.044), navy)
        p = (0.251, -1.193, 1.03)
        with part("Receiver", p):
            box(p, (0.092, 0.108, 0.501), navy, 0.039, k=2)
            for t in sides:
                disk((0.251, -1.238, 1.03 + t * 0.234), 0.116, 0.178, navy)
        curl(
            [
                (0.257, -1.275, 0.738),
                (0.12, -1.271, 0.352),
                (0.46, -1.273, 0.27),
                (0.439, -1.046, 0.719),
            ],
            0.029,
            rubber,
        )
        box((0.451, -1.021, 1.746), (0.454, 0.356, 0.061), white, 0.014, (0, 0, -0.227))
        stick((0.518, -1.147, 1.803), (0.739, -1.036, 1.798), 0.016, blue)
        box((-0.841, 1.063, 3.583), (0.241, 0.238, 0.738), chrome)
        stick((-0.841, 1.063, 3.909), (-0.892, 1.082, 5.283), 0.034, gun, 0.018)
        for z in row(3, 0.173):
            stick((-1.211, 1.085, 4.944 + z), (-0.591, 1.085, 4.944 + z), 0.031, steel)
        warning_lamp((-0.893, 1.083, 5.28), red, 0.091)
        clockface((-0.588, -0.916, 2.411), 0.323)
        for x in row(3, 0.517):
            box((0.068 + x, -0.913, 2.297), (0.042, 0.061, 1.272), ivory)


def reception():
    staging((0, -4.697, 0), "Present the wedding cake", 210, None)
    # Oval outdoor dance floor, small cake table and four bentwood arches.
    with at(scale=(1.31, 1, 1)):
        cyl((0, 0.022, 0.106), 2.164, 0.212, wood, n=32, b=0.043)
        cyl((0, 0.022, 0.221), 2.129, 0.062, honey, n=32)
        ring((0, 0.022, 0.236), 2.042, 0.032, sand, n=36, k=6)
    cyl((0, 0, 0.329), 0.734, 0.159, white, n=28, r2=0.54)
    lathe(
        O,
        [(0.547, 0.37), (0.416, 0.431), (0.283, 0.551), (0.443, 0.696), (0.847, 0.72)],
        ivory,
        n=24,
    )
    with part("Dais", (0, 0, 0.796)):
        cyl((0, 0, 0.756), 0.982, 0.123, gilt, n=36)
        cyl((0, 0, 0.837), 0.961, 0.052, white, n=36)
        socket("Cargo", (0, 0, DECK))
    motion("Dais", "y")
    for t in sides:
        y = t * 1.032
        for s in sides:
            x = 1.916 * s
            cyl((x, y, 0.569), 0.276, 0.658, white, r2=0.224)
            cyl((x, y, 1.879), 0.106, 2.256, ivory)
            for z in (0.897, 2.833):
                cyl((x, y, z), 0.15, 0.126, gilt)
            with at((x, y, 2.957), rot=(0, 0, P / 2)):
                if t < 0:
                    arc((1.032, 0, 0), 1.032, 0.078, white, 0, P, n=20)
        arc((0, y, 2.94), 1.919, 0.122, white, 0.0, P, n=32)
        arc((0, y, 2.969), 1.724, 0.054, gilt, 0, P, n=28)
        for j in range(11):
            a = (j + 1) * P / 12
            stick(
                (1.699 * cos(a), y, 2.971 + 1.71 * sin(a)),
                (1.947 * cos(a), y, 2.94 + 1.947 * sin(a)),
                0.028,
                ivory,
            )
    cyl((0, 0, 4.861), 0.113, 2.163, ivory, Y)
    heart((0, -1.163, 4.822), 0.423, rose)
    if detail(
        "Double gold tracery, flower garlands, bentwood arches, candles and table skirt"
    ):
        for s in sides:
            x = 1.921 * s
            for t in sides:
                cyl((x, t * 1.013, 2.978), 0.213, 0.19, white)
                bouquet((x, t * 1.038 - 0.085, 2.789), 0.384)
            for j in range(4):
                a = 0.297 + 0.269 * j
                p = (1.873 * s * cos(a), -1.082, 2.871 + 1.871 * sin(a))
                icing_rose(
                    p, 0.301, (1.338, 0.314, -s * 0.483), [blush, pink, rose, blush][j]
                )
            for j in range(3):
                x0 = s * (1.484 + 0.228 * j)
                z = 0.521 + 0.122 * ((j + 1) % 3)
                y = -1.479 + 0.123 * j
                cyl((x0, y, (z + 0.249) * 0.5), 0.089, z - 0.249, white)
                cyl((x0, y, 0.273), 0.124, 0.049, brass)
                ell((x0, y, z + 0.071), (0.038, 0.037, 0.094), lamp, (0, 0.077 * j, 0))
        for j in range(18):
            a = j * T / 18
            ell(
                (0.917 * cos(a), 0.917 * sin(a), 0.718),
                (0.158, 0.086, 0.092),
                pink if j % 2 else blush,
                (0, 0, a + P / 2),
                n=10,
            )
        for j in range(12):
            a = j * 2.398
            r = 1.149 + 0.061 * j
            ell(
                (1.259 * r * cos(a), r * sin(a), 0.26),
                (0.067, 0.043, 0.012),
                [pink, ivory, rose][j % 3],
                (0, 0, a * 3.047),
                n=8,
            )


@group(
    "recovery",
    "canyon_winch tilt_recovery_bed rain_ring tire_cart lightning_fuel tow_call_box rosehill_cake_dais",
)
def recovery(i, name):
    (rescue_winch, rollback, rinse, tire_cart, fuel_stop, callout, reception)[i]()
