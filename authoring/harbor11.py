"""Five craft, each following a different set of hull stations.

The route origin sits on the waterline. The solid keel and transom extend
below it. Attach the wake to Wake and mooring lines to the cleat sockets.
"""

from cycles11 import *

HULL_BLUE = "16456b"
HARBOR = "15777b"
WAX = "fce5b5"
OAK = "ba6e3c"
TEAK = "c98a4f"
REDOX = "9d4532"
REEF = "Ff4dcac"
LINE = "d7bb8b"


def craft(
    length,
    breadth,
    h,
    draft,
    points,
    c,
    stripe,
    rail,
    deck,
    stern=None,
    copper=REDOX,
    belt=0.051,
):
    # points: longitudinal fraction, beam factor, immersion under this station.
    rows = [((v - 0.5) * length, r * breadth * 0.5, u * draft) for v, r, u in points]
    end = -length / 2 if stern is None else stern - length
    rows = [(y + length / 2 + end, x, d) for y, x, d in rows]

    def beam_at(y):
        for (a, x, d), (b, w, e) in zip(rows, rows[1:]):
            if y <= b:
                return x + (w - x) * (y - a) / (b - a)
        return rows[-1][1]

    def join(contour, col):
        rings = []
        for y, r, d in rows:
            # Clockwise contour, running from the right rail to the keel.
            pts = contour(r, d)
            rings.append(
                [(x, y, z) for x, z in pts] + [(-x, y, z) for x, z in reversed(pts)]
            )
        skin(rings, col)

    join(
        lambda r, d: [
            (0.947 * r, 0.008),
            (0.878 * r, -0.386 * d),
            (0.69 * r, -0.711 * d),
            (0.326 * r, -0.939 * d),
            (0.092 * r, -d),
        ],
        copper,
    )
    join(
        lambda r, d: [
            (r, h),
            (0.994 * r, 0.702 * h),
            (0.97 * r, 0.248 * h),
            (0.946 * r, -0.017),
        ],
        c,
    )
    # A convex rub strake broken into port and starboard sweeps.
    for side in sides:
        planes = []
        for i, (y, r, d) in enumerate(rows):
            z = h - 0.13 * h
            planes.append(
                [
                    (side * (r + offset), y, z + k * belt)
                    for offset, k in [
                        (-0.033, 0.831),
                        (0.019, 0.86),
                        (0.034, 0.57),
                        (0.034, -0.57),
                        (0.008, -0.82),
                        (-0.033, -0.82),
                    ]
                ]
            )
        skin(planes, stripe)
    outline = [
        (s * r, y, h) for s in sides for y, r, d in (rows if s == 1 else reversed(rows))
    ]
    tube(outline, 0.87 * belt, rail, n=8, loop=True)
    # Across-deck boards follow the varying sheer instead of projecting
    # through the bow. Lower their undersides into the shell.
    count = round(length / 0.191)
    for i in range(count):
        y0 = end + length * i / count + 0.005
        y1 = end + length * (i + 1) / count - 0.005
        x0 = beam_at(y0) - belt * 0.313
        x1 = beam_at(y1) - belt * 0.313
        poly(
            [(-x0, y0), (x0, y0), (x1, y1), (-x1, y1)],
            h + 0.002,
            0.023,
            board(tint(deck, "e9bd79", [0.021, 0.155, 0.061, 0.23, 0.112][i % 5])),
        )
    socket("Wake", (0, end + length, 0.011))
    note(ground=0, waterline=0.0, keel=round(draft, 5), freeboard=round(h, 5))
    bounds_body(
        (0, end + length * 0.604, (h - draft) * 0.5),
        (breadth * 0.978, length * 0.787, h + draft),
    )
    bounds_body(
        (0, end + length * 0.143, h * 0.216),
        (breadth * 0.556, length * 0.244, h * 0.93),
    )
    return beam_at


def cleat(p, t=1, rot=None, c=NICKEL):
    with at(p, rot, scale=t):
        box(O, (0.143, 0.286, 0.062), c, 0.019)
        for s in sides:
            stick((0, s * 0.076, 0.011), (0, s * 0.091, 0.137), 0.039, c, n=9)
        tube(
            [
                (0, -0.191, 0.151),
                (0, -0.139, 0.122),
                (0, 0.139, 0.122),
                (0, 0.191, 0.151),
            ],
            0.031,
            c,
            n=9,
        )


def float_ring(p, r, rot=None):
    with at(p, rot, scale=r):
        ring(O, 0.813, 0.192, "ed4828", Y, n=28, k=9)
        ring(O, 1.121, 0.046, REEF, Y, n=24, k=6)
        for i in range(4):
            with at(rot=(0, (i + 0.5) * P / 2, 0)):
                tube(
                    [(0.824 * cos(a), 0, 0.824 * sin(a)) for a in row(4, 0.129)],
                    0.207,
                    "fff1cf",
                    n=9,
                )
                box((1, 0, 0), (0.266, 0.089, 0.167), WAX, 0.032)


def pennant(p, w, h, c="fe8c23"):
    with at(p):
        skin(
            [
                [(-0.012, 0, -h), (-0.012, 0, 0), (0.012, 0, 0), (0.012, 0, -h)],
                [
                    (0.068, w * 0.525, -h * 0.67),
                    (0.068, w * 0.525, -h * 0.104),
                    (0.086, w * 0.525, -h * 0.104),
                    (0.086, w * 0.525, -h * 0.67),
                ],
                [
                    (-0.05, w, -h * 0.496),
                    (-0.05, w, -h * 0.45),
                    (-0.033, w, -h * 0.45),
                    (-0.033, w, -h * 0.496),
                ],
            ],
            "F" + c,
        )


def mast(p, h=1.765, color=iron, arm=0.537):
    with at(p):
        cyl((0, 0, h * 0.489), 0.046, h * 1.039, color, n=11, b=0.009)
        cyl((0, 0, h * 0.526), 0.031, arm * 2, color, X, n=10, b=0.008)
        for s in sides:
            stick((s * arm, 0, h * 0.526), (0, 0, h * 0.704), 0.009, LINE, n=6)
            stick((s * arm, 0, h * 0.526), (s * 0.073, 0, 0.021), 0.009, LINE, n=6)
            with at((s * arm, 0, h * 0.519)):
                beacon(O, "Xdc432e" if s < 0 else "A7ec689", 0.064)
        ell((0, 0, h * 1.012), (0.065, 0.065, 0.064), brass, n=9, m=6)
        pennant((0, 0, h * 0.964), 0.556, 0.246)


def lookout(p, w, d, h, c, roof, metal, stack=False):
    with at(p):
        box((0, 0, h * 0.499), (w, d, h), c, 0.084, k=2)
        for s in sides:
            with at((0, s * d * 0.5, h * 0.677), rot=(0, 0, 0 if s < 0 else P)):
                n = 3 if w > 1.85 else 2
                for x in row(n, (w - 0.169) / n):
                    pane(
                        (x, -0.013, 0),
                        (w - 0.229) / n - 0.051,
                        h * 0.441,
                        0.071,
                        metal,
                        glass="J225371",
                        shine=1,
                    )
            with at((s * w * 0.502, 0, h * 0.677), rot=(0, 0, s * P / 2)):
                for x in row(2, d * 0.443):
                    pane(
                        (x, -0.012, 0),
                        d * 0.419,
                        h * 0.442,
                        0.067,
                        metal,
                        glass="J2d6374",
                        shine=0,
                    )
        box((0, 0, h + 0.013), (w + 0.26, d + 0.263, 0.141), roof, 0.061, k=2)
        box((0, -0.134, h + 0.09), (w * 0.552, 0.664, 0.102), roof, 0.044)
        box((0, -d * 0.5, h * 0.934), (w + 0.194, 0.248, 0.059), metal, 0.023)
        for s in sides:
            box(
                (s * w * 0.381, -d * 0.351, h + 0.096),
                (0.179, 0.191, 0.071),
                metal,
                0.017,
            )
            beacon(
                (s * w * 0.381, -d * 0.351, h + 0.142),
                "Xf54d37" if s < 0 else "A7ec689",
                0.072,
            )
            disk((s * 0.371, -d * 0.519, h * 0.453), 0.027, 0.076, IRON11, n=9, b=0.004)
            stick(
                (s * 0.371, -d * 0.539, h * 0.453),
                (s * 0.561, -d * 0.539, h * 0.778),
                0.014,
                IRON11,
                n=7,
            )
        bounds_body((0, 0, h * 0.5), (w, d, h + 0.077))


def hand_line(x, ys, z, h, c=CHROME):
    for y in ys:
        stick((x, y, z), (x, y, z + h), 0.021, c, n=8)
    for j in (0.441, 1):
        stick((x, ys[0], z + h * j), (x, ys[-1], z + h * j), 0.017 * j + 0.007, c, n=8)


def net_winch(p, r, d, c):
    with at(p):
        for s in sides:
            x = s * (d / 2 + 0.052)
            beam((x, 0, -r * 1.42), (x, 0, 0.047), (0.086, r * 0.449), c, 0.014)
            cyl((x, 0, 0), r * 0.321, 0.101, iron, X, b=0.017, n=11)
        with revolver("NetDrum", O):
            for s in sides:
                cyl((s * (d * 0.5 - 0.036), 0, 0), r, 0.071, NICKEL, X, b=0.017, n=18)
            cyl(O, r * 0.741, d - 0.102, "F397256", X, n=18, b=0.019)
            for x in row(11, (d - 0.236) / 10):
                ring((x, 0, 0), r * 0.701, 0.028, "F83a157", X, n=17, k=6)
            for i in range(8):
                with at(rot=(T * i / 8, 0, 0)):
                    tube(
                        [
                            (x, 0.743 * r * cos(x), 0.743 * r * sin(x))
                            for x in row(9, (d - 0.17) / 8)
                        ],
                        0.012,
                        "F98b16e",
                        n=6,
                    )
    pose_set("winch", ["NetDrum"])


def fish_bin(p, w, d, rot=0):
    with at(p, rot=(0, 0, rot)):
        box((0, 0, 0.141), (w, d, 0.297), board("a65a30"), 0.027)
        for s in sides:
            for z in (0.112, 0.269):
                box(
                    (s * w * 0.495, 0, z),
                    (0.038, d + 0.023, 0.126),
                    board("d57d40"),
                    0.008,
                )
                box(
                    (0, s * d * 0.496, z),
                    (w + 0.069, 0.041, 0.129),
                    board("e99751"),
                    0.011,
                )
            flat_panel((0, s * d * 0.533, 0.259), 0.243, 0.064, 0.014, 0.031, "6d3a25")
        for j, x in enumerate(row(3, 0.203)):
            with at((x, 0.026, 0.342), rot=(0, 0, (j % 2) * P)):
                sections(
                    [
                        (-0.258, 0.031, 0.034),
                        (-0.209, 0.079, 0.059),
                        (-0.088, 0.087, 0.071),
                        (0.069, 0.067, 0.06),
                        (0.161, 0.021, 0.029),
                        (0.24, 0.078, 0.014),
                    ],
                    "688ba1",
                    n=11,
                    axis=Y,
                    shade=lambda p, i, a: tint("366585", "ddeded", 0.526 - p.z * 8),
                )
                for s in sides:
                    ell(
                        (s * 0.039, -0.216, 0.052),
                        (0.016, 0.015, 0.013),
                        SEAL,
                        n=7,
                        m=4,
                    )


def mackerel():
    points = [
        (0, 0.058, 0.213),
        (0.043, 0.32, 0.416),
        (0.13, 0.637, 0.718),
        (0.244, 0.824, 0.902),
        (0.41, 0.982, 1),
        (0.599, 1, 0.97),
        (0.806, 0.937, 0.926),
        (0.944, 0.862, 0.873),
        (1, 0.723, 0.704),
    ]
    z = 0.847
    edge = craft(6.49, 2.59, z, 0.657, points, HARBOR, WAX, "fceaca", TEAK)
    lookout((0, -0.879, z), 1.816, 1.786, 1.441, WAX, HARBOR, "f9efd4")
    mast((0.191, -0.781, 2.41), 1.521)
    spot((-0.49, -1.619, 2.459), 0.121)
    for s in sides:
        float_ring((s * 0.971, -0.667, 1.264), 0.311, (0, 0, s * P / 2))
        hand_line(s * 1.047, [0.032, 0.838, 1.628, 2.371], z, 0.468)
        cleat((s * 0.471, 2.976, z))
        tube(
            [
                (s * 0.646, -2.299, z),
                (s * 0.628, -2.477, 1.214),
                (s * 0.111, -3.087, 1.329),
            ],
            0.026,
            NICKEL,
        )
        stick((s * 0.111, -3.087, z), (s * 0.111, -3.087, 1.323), 0.024, NICKEL)
    stick((-0.125, -3.087, 1.329), (0.125, -3.087, 1.329), 0.026, NICKEL)
    cleat((0, -2.756, z))
    socket("Bow", (0, -2.756, z + 0.131))
    net_winch((0, 1.046, 1.502), 0.471, 1.416, HARBOR)
    for s in sides:
        x = s * 0.901
        beam((x, 1.302, z), (x * 0.946, 1.242, 2.676), 0.106, board(OAK), 0.013)
        beam((x, 1.718, z), (x, 1.303, 1.683), 0.061, NICKEL, 0.009)
        ell((s * 0.773, 0.417, 1.129), (0.119, 0.116, 0.239), "ee6434", n=11, m=7)
        tube(
            [
                (s * 0.781, 0.414, 1.269),
                (s * 0.951, 0.416, 1.383),
                (s * 1.053, 0.421, 1.293),
            ],
            0.016,
            LINE,
        )
    cyl((0, 1.246, 2.668), 0.072, 2.192, NICKEL, X, n=12, b=0.013)
    ring((0, 1.223, 2.546), 0.107, 0.039, iron, Y, n=13, k=6)
    fish_bin((-0.431, 2.277, z), 0.681, 0.657, -0.061)
    fish_bin((0.42, 2.172, z), 0.678, 0.696, 0.113)
    a = Print("fff1cd", 256, 80)
    a.text("21536a", "TIDDLER", 50, 51, 89, 59)
    plate((0, -1.792, 1.174), 1.129, 0.296, 0.068, 0.057, HARBOR)
    with at((0, 3.246, 0.57), rot=(0, 0, P)):
        plate(O, 0.978, 0.223, 0.071, 0.042, HARBOR)
        for s in sides:
            disk((s * 0.668, -0.014, 0.062), 0.058, 0.071, AMBER, b=0.009, n=12)
    edit(
        "Shape a flared workboat around a planked fish deck. Wind netting over a turning drum, pin the floats to the rails and sort two bins of silver mackerel beneath the gantry."
    )


def screw(p, r, key="Prop", n=3):
    with revolver(key, p, "z"), at(p, scale=r):
        lathe(
            O,
            [
                (0.194, -0.481),
                (0.288, -0.272),
                (0.311, 0.314),
                (0.206, 0.574),
                (0.104, 0.617),
            ],
            brass,
            14,
            Y,
        )
        for i in range(n):
            with at(rot=(0, T * i / n, 0)):
                sections(
                    [
                        (0.221, 0.116, 0.083, 0, 0.0),
                        (0.504, 0.192, 0.095, 0.015, -0.071),
                        (0.776, 0.191, 0.062, 0.044, -0.199),
                        (0.952, 0.088, 0.027, 0.061, -0.293),
                    ],
                    brass,
                    n=11,
                    q=0.863,
                    warp=lambda p, j, a: (p.x, p.y + 0.536 * p.x, p.z),
                )
    pose_set("screw", [key])


def runabout():
    c = "753421"
    points = [
        (0, 0.061, 0.194),
        (0.059, 0.426, 0.625),
        (0.18, 0.797, 0.909),
        (0.319, 0.962, 0.992),
        (0.517, 1, 1),
        (0.746, 0.966, 0.951),
        (0.91, 0.894, 0.871),
        (1, 0.816, 0.739),
    ]
    z = 0.449
    a = craft(
        5.19,
        2.019,
        z,
        0.388,
        points,
        board(c),
        WAX,
        CHROME,
        "a5532f",
        stern=2.36,
        belt=0.032,
        copper="f6d4a1",
    )
    for s in sides:
        # A pair of continuous, tapered chrome side spears.
        tube(
            [(s * a(y), y, 0.264 + 0.083 * cos(y)) for y in row(15, 0.318)],
            0.012,
            WAX,
            n=6,
        )
        cleat((s * 0.399, -2.09, z), 0.747)
        cleat((s * 0.668, 1.977, z), 0.819)
        box((s * 0.731, 0.592, 0.594), (0.206, 2.066, 0.296), board(c), 0.087, k=2)
        box((s * 0.753, 0.571, 0.745), (0.161, 1.927, 0.069), WAX, 0.034, k=2)
        for j in range(4):
            box(
                (s * 0.223, 1.713 + j * 0.071, 0.5),
                (0.249, 0.029, 0.031),
                NICKEL,
                0.007,
            )
        box((s * 0.214, 1.804, 0.466), (0.329, 0.386, 0.042), IRON11, 0.016)
    box((0, 0.661, 0.476), (1.306, 1.704, 0.052), "R6f3b2c", 0.012)
    box((0, 1.318, 0.669), (1.421, 0.267, 0.444), board(c), 0.074)
    box((0, 1.238, 0.808), (1.366, 0.181, 0.206), WAX, 0.064, k=2)
    for x in row(2, 0.667):
        box((x, 0.688, 0.559), (0.315, 0.411, 0.149), NICKEL, 0.019)
        bucket((x, 0.682, 0.649), "c78b55", "fff0cb", 0.919)
        disk((x, -0.223, 0.787), 0.103, 0.038, CHROME, n=14, b=0.009)
        disk((x, -0.196, 0.787), 0.089, 0.041, IRON11, n=13, b=0.004)
        tube([(x, -0.168, 0.787), (x - 0.049, -0.168, 0.823)], 0.009, WAX, n=7)
    box((0, -0.382, 0.693), (1.458, 0.331, 0.462), board("9d4b23"), 0.071, k=2)
    stick((-0.364, -0.211, 0.716), (-0.364, 0.073, 0.829), 0.036, CHROME, n=10)
    pilot_wheel((-0.364, 0.073, 0.829), 0.183, board(c), CHROME, 1.218)
    with at((0, -0.303, 1.073), rot=(-0.368, 0, 0)):
        box(O, (1.533, 0.031, 0.519), "G5590a9", 0.011)
        gasket(O, 1.56, 0.522, 0.036, 0.028, CHROME, F, n=3, k=7)
        box(O, (0.034, 0.061, 0.533), NICKEL, 0.013)
        for s in sides:
            stick(
                (s * 0.189, -0.036, -0.238),
                (s * 0.339, -0.036, 0.112),
                0.013,
                IRON11,
                n=7,
            )
    for s in sides:
        stick((s * 0.767, -0.2, 1.244), (s * 0.731, 0.178, 0.709), 0.026, CHROME, n=9)
    press(
        (0, -2.421, z),
        [
            (-0.012, 0.171, 0.286, 0.066),
            (0.1, 0.137, 0.254, 0.066),
            (0.128, 0.101, 0.185, 0.049),
        ],
        CHROME,
        n=3,
    )
    for s in sides:
        ell(
            (s * 0.074, -2.437, 0.494),
            (0.027, 0.091, 0.047),
            "Xcb3024" if s < 0 else "A3cb985",
            n=10,
            m=6,
        )
    # Bolt the outboard to its kingpin through a fixed mounting bracket.
    box((0, 2.41, 0.265), (0.519, 0.163, 0.207), IRON11, 0.041)
    p = (0, 2.68, 0.374)
    box((0, 2.497, 0.271), (0.316, 0.129, 0.169), NICKEL, 0.023)
    with limb("Outboard", p, "y", [-21, 21]):
        cyl((0, 2.68, 0.311), 0.117, 0.686, HULL_BLUE, b=0.022, n=16)
        press(
            O,
            [
                (0.432, 0.396, 0.481, 0.12, 2.68),
                (0.514, 0.539, 0.586, 0.153, 2.706),
                (0.819, 0.558, 0.604, 0.159, 2.706),
                (0.937, 0.412, 0.476, 0.147, 2.641),
            ],
            "295575",
            n=4,
        )
        box((0, 2.701, 0.793), (0.573, 0.619, 0.117), "d6462b", 0.051, k=2)
        box((0, 2.698, 0.731), (0.568, 0.615, 0.037), WAX, 0.017)
        for s in sides:
            for y in row(5, 0.052):
                box(
                    (s * 0.268, 2.701 + y, 0.629),
                    (0.028, 0.031, 0.086),
                    SEAL,
                    0.006,
                    rot=(0.284, 0, 0),
                )
        box((0, 2.731, -0.207), (0.142, 0.254, 0.594), HULL_BLUE, 0.053, k=2)
        ell((0, 2.723, -0.203), (0.103, 0.24, 0.108), HULL_BLUE, n=14, m=8)
        disk((0, 2.946, -0.205), 0.027, 0.04, CHROME, n=10, b=0.003)
        screw((0, 3.064, -0.205), 0.201)
    pose_set("steer", ["Outboard"])
    socket("Bow", (0, -2.512, z + 0.114))
    socket("Ride", (-0.337, 0.691, 0.817))
    bounds_body((0, 0.441, 0.779), (1.563, 1.781, 0.606))
    edit(
        "Lay a mahogany speedboat around a twin cream cockpit. Arc the windscreen and side spears back to the engine grille, and carry a separately spinning bronze screw on a steerable outboard."
    )


def swan_boat():
    snow = "fff6df"
    ice = "7fc6d3"
    pool = "4290a8"
    points = [
        (0, 0.22, 0.294),
        (0.067, 0.576, 0.702),
        (0.177, 0.803, 0.897),
        (0.346, 0.964, 1),
        (0.592, 1, 0.982),
        (0.816, 0.934, 0.926),
        (0.939, 0.809, 0.814),
        (1, 0.722, 0.687),
    ]
    z = 0.32
    craft(
        3.091,
        1.931,
        z,
        0.294,
        points,
        snow,
        ice,
        "ffb866",
        "ebb461",
        stern=1.294,
        copper=pool,
        belt=0.042,
    )
    # One unbroken S curve runs from the chest up into the head.
    sections(
        [
            (0.241, 0.232, 0.242, -0.951),
            (0.426, 0.32, 0.534, -0.96),
            (0.593, 0.368, 0.539, -0.957),
            (0.764, 0.319, 0.399, -1.015),
            (0.95, 0.231, 0.217, -1.056),
            (1.173, 0.176, 0.166, -1.011),
            (1.418, 0.157, 0.166, -0.956),
            (1.619, 0.163, 0.192, -0.986),
            (1.751, 0.207, 0.252, -1.061),
            (1.819, 0.216, 0.261, -1.138),
        ],
        snow,
        n=21,
    )
    ell((0, -1.206, 1.886), (0.296, 0.416, 0.316), snow, n=21, m=14)
    sections(
        [
            (-1.857, 0.076, 0.036, 1.793),
            (-1.805, 0.146, 0.075, 1.815),
            (-1.651, 0.176, 0.097, 1.834),
            (-1.49, 0.137, 0.086, 1.862),
        ],
        "ed7a21",
        axis=Y,
        n=16,
    )
    ell((0, -1.568, 1.917), (0.133, 0.043, 0.117), SEAL, n=14, m=9)
    tube(
        [
            (-0.145, -1.606, 1.8),
            (-0.169, -1.718, 1.796),
            (0, -1.853, 1.775),
            (0.169, -1.718, 1.796),
            (0.145, -1.606, 1.8),
        ],
        0.008,
        "a7441b",
        n=6,
    )
    for s in sides:
        ell((s * 0.241, -1.406, 1.908), (0.056, 0.064, 0.081), SEAL, n=14, m=8)
        ell((s * 0.266, -1.444, 1.952), (0.019, 0.021, 0.022), white, n=9, m=5)
        ell((s * 0.244, -1.327, 1.813), (0.028, 0.066, 0.027), "f4b27d", n=11, m=6)
        press(
            O,
            [
                (0.298, 0.286, 0.788, 0.128, 0.141, s * 0.726),
                (0.446, 0.291, 1.164, 0.142, 0.177, s * 0.744),
                (0.607, 0.183, 1.264, 0.088, 0.217, s * 0.75),
            ],
            snow,
            n=3,
        )
        for j in range(3):
            with at(
                (s * (0.769 + j * 0.017), 0.279 + j * 0.163, 0.739 + j * 0.132),
                rot=(0.176 + j * 0.062, 0, 0),
            ):
                sections(
                    [
                        (-0.806 + j * 0.162, 0.051, 0.041),
                        (-0.703 + j * 0.159, 0.128, 0.142),
                        (-0.374 + j * 0.071, 0.161, 0.201),
                        (0.188, 0.144, 0.184),
                        (0.527, 0.092, 0.117),
                        (0.842 - j * 0.045, 0.018, 0.031),
                    ],
                    ("ffe4be", "ffedcd", "fff8eb")[j],
                    axis=Y,
                    n=14,
                )
        box((s * 0.31, 0.274, 0.463), (0.598, 0.709, 0.261), ice, 0.103, k=3)
        box(
            (s * 0.31, 0.632, 0.794),
            (0.599, 0.207, 0.703),
            "58bbb8",
            0.1,
            rot=(-0.206, 0, 0),
            k=3,
        )
        box((s * 0.31, 0.341, 0.587), (0.571, 0.579, 0.092), "87d1de", 0.042, k=2)
        # Folded wire rails reach the hand grips.
        tube(
            [
                (s * 0.591, -0.49, z),
                (s * 0.582, -0.403, 0.749),
                (s * 0.563, -0.286, 0.827),
                (s * 0.563, -0.194, 0.824),
            ],
            0.022,
            NICKEL,
            n=9,
        )
        stick((s * 0.563, -0.29, 0.827), (s * 0.563, -0.143, 0.826), 0.038, SEAL, n=10)
        socket("Seat" + sign(s), (s * 0.31, 0.252, 0.638))
        beam((s * 0.623, 1.062, 0.217), (s * 0.623, 1.594, 0.082), 0.088, pool, 0.021)
        cyl((s * 0.614, 1.581, 0.077), 0.099, 0.137, iron, X, b=0.016, n=12)
    p = (0, 1.581, 0.077)
    with revolver("PedalWheel", p), at(p):
        cyl(O, 0.076, 1.09, pool, X, b=0.012, n=14)
        for s in sides:
            cyl((s * 0.446, 0, 0), 0.192, 0.041, pool, X, n=17, b=0.009)
        for j in range(7):
            with at(rot=(T * j / 7, 0, 0)):
                box((0, 0, 0.201), (1.041, 0.041, 0.107), "68d4c7", 0.011)
    pose_set("paddle", ["PedalWheel"])
    socket("Bow", (0, -1.556, z))
    bounds_body((0, -1.104, 1.131), (0.459, 0.617, 1.687))
    bounds_body((0, 0.371, 0.742), (1.746, 1.411, 0.736))
    edit(
        "Loft a single serpentine neck into the swan’s broad breast. Layer the wing feathers around a twin vinyl seat, turn seven stern paddles on a shared axle and leave both seat sockets free."
    )


def harbor_tug():
    z = 1.042
    hull = [
        (0, 0.139, 0.361),
        (0.06, 0.587, 0.659),
        (0.155, 0.837, 0.832),
        (0.306, 0.971, 0.941),
        (0.457, 1, 1),
        (0.661, 0.988, 0.977),
        (0.85, 0.921, 0.903),
        (0.963, 0.814, 0.772),
        (1, 0.618, 0.656),
    ]
    edge = craft(
        8.61, 3.712, z, 1.082, hull, HULL_BLUE, WAX, "ba3b2a", TEAK, belt=0.092
    )
    ochre = "efa02c"
    scarlet = "d8432c"
    box((0, 0.024, 1.734), (2.653, 5.128, 1.418), WAX, 0.226, k=3)
    box((0, 0.009, 2.38), (2.759, 5.321, 0.284), "eac384", 0.124, k=2)
    box((0, 0.012, 2.535), (2.638, 5.203, 0.151), WAX, 0.069, k=2)
    lookout((0, -1.24, 2.584), 2.247, 2.217, 1.559, ochre, HULL_BLUE, WAX)
    mast((-0.219, -0.971, 4.25), 1.821, NICKEL, 0.858)
    for s in sides:
        # White-painted porthole collars, rubber fenders hung on hemp.
        for y in (-1.823, -0.891, 0.041):
            cyl((s * 1.338, y, 1.799), 0.242, 0.079, brass, X, b=0.019, n=14)
            cyl((s * 1.382, y, 1.799), 0.177, 0.051, "J16455e", X, b=0.011, n=14)
            ring((s * 1.406, y, 1.799), 0.177, 0.014, WAX, X, n=16, k=6)
        float_ring((s * 1.403, 1.144, 1.778), 0.436, (0, 0, s * P / 2))
        for i, y in enumerate([-2.56, -0.927, 0.77, 2.399]):
            x = edge(y)
            lift = 0.79 if i % 2 else 0.711
            ring((s * (x + 0.131), y, lift), 0.383, 0.124, TREAD, X, n=21, k=8)
            ring((s * (x + 0.234), y, lift), 0.398, 0.031, WALL, X, n=21, k=6)
            tube(
                [
                    (s * x, y - 0.241, z - 0.067),
                    (s * (x + 0.193), y - 0.086, lift + 0.436),
                    (s * (x + 0.201), y + 0.091, lift + 0.388),
                    (s * x, y + 0.213, z - 0.041),
                ],
                0.034,
                LINE,
            )
        hand_line(s * 1.576, [-2.473, -1.791, -0.724, 0.399, 1.683, 2.641], z, 0.542)
        for y in (-3.273, 3.499):
            cleat((s * 0.863, y, z), 1.341)
        spot((s * 1.061, -2.559, 1.927), 0.144)
        tube(
            [
                (s * 1.222, -3.077, z),
                (s * 1.161, -3.197, 1.492),
                (s * 0.463, -3.966, 1.566),
                (s * 0.269, -4.085, 1.562),
            ],
            0.037,
            WAX,
        )
    stick((-0.29, -4.085, 1.562), (0.29, -4.085, 1.562), 0.037, WAX)
    # Plated funnel, steam whistle and capstan.
    with at((0, 1.217, 2.582), rot=(-0.098, 0, 0)):
        turned(
            O,
            [
                (0.666, -0.084),
                (0.666, 0.206),
                (0.561, 0.323),
                (0.509, 1.561),
                (0.473, 2.437),
                (0.387, 2.482),
            ],
            "233142",
            n=23,
        )
        lathe(
            O,
            [(0.511, 1.623), (0.536, 1.718), (0.535, 2.115), (0.508, 2.196)],
            scarlet,
            n=21,
        )
        ring((0, 0, 2.198), 0.521, 0.047, IRON11, n=21, k=7)
        ring((0, 0, 2.417), 0.463, 0.055, iron, n=21, k=7)
        cyl((0, 0, 2.476), 0.391, 0.037, SEAL, n=21, b=0.012)
        stick((0.387, 0.0, 0.427), (0.692, 0, 0.732), 0.073, NICKEL, n=11)
        cyl((0.69, 0, 1.107), 0.061, 0.852, brass, n=12, b=0.013)
        cyl((0.69, 0, 1.552), 0.093, 0.173, brass, n=12, b=0.022)
    for i in range(5):
        box(
            (0, 2.579, 1.463 + i * 0.137),
            (1.173, 0.084, 0.068),
            HULL_BLUE,
            0.013,
            rot=(0.202, 0, 0),
        )
    p = (0, 3.318, 1.209)
    cyl((0, 3.318, 1.113), 0.616, 0.189, IRON11, n=19, b=0.022)
    with revolver("Capstan", p, "y"):
        with at(p):
            turned(
                O,
                [
                    (0.548, 0),
                    (0.591, 0.084),
                    (0.462, 0.208),
                    (0.393, 0.331),
                    (0.414, 0.549),
                    (0.556, 0.646),
                    (0.553, 0.757),
                    (0.293, 0.787),
                ],
                scarlet,
                n=19,
            )
            for i in range(4):
                ring((0, 0, 0.252 + i * 0.077), 0.424, 0.049, LINE, n=18, k=7)
            for a, b in circle(6):
                cyl((a * 0.351, b * 0.351, 0.766), 0.042, 0.063, NICKEL, n=7, b=0.006)
    pose_set("winch", ["Capstan"])
    socket("Towline", (0, 3.813, 1.612))
    cleat((0, -3.692, z), 1.43)
    socket("Bow", (0, -3.712, z + 0.179))
    a = Print("183854", 256, 80)
    a.text("fff4d8", "BRUNO", 50, 50, 83, 64)
    plate((0, -2.558, 1.812), 1.484, 0.422, 0.079, 0.086, ochre)
    bounds_body((0, 0, 1.835), (2.638, 5.107, 1.511))
    bounds_body((0, 1.324, 3.772), (1.044, 1.11, 2.496))
    edit(
        "Curve a deep tug hull around eight hanging tyres. Put the striped funnel and whistle behind a mustard pilothouse, coil line on a live capstan and leave stern access to the towline."
    )


def sail(p, d, h, colors, reverse=False):
    # Airfoil sections are broadest below the draft stripe. A thin solid
    # shell keeps the canvas visible from both sides in Godot.
    with at(p, scale=(1, -1 if reverse else 1, 1)):

        def point(t, s, side=0):
            w = d * (1 - t * 0.979 + 0.06 * sin(t * P))
            bulge = 0.119 * w * sin(P * s) * (0.795 + 0.205 * sin(P * t))
            return (bulge + 0.009 * side, w * s, h * t + 0.073 * s * (1 - t))

        for (t0, c), (t1, _) in zip(colors, colors[1:]):
            rings = []
            n = max(2, round(12 * (t1 - t0)))
            for j in range(n + 1):
                t = t0 + (t1 - t0) * j / n
                ring0 = [
                    point(t, k / 12, s)
                    for s in sides
                    for k in (range(13) if s == 1 else reversed(range(13)))
                ]
                rings.append(ring0)
            skin(rings, "F" + c)
        for k in (0, 1):
            tube([point(i / 16, k) for i in range(17)], 0.019, WAX, n=7)
        for t in (0.376, 0.602, 0.824):
            tube([point(t, j / 12) for j in range(13)], 0.014, "Fd5c395", n=6)


def regatta():
    points = [
        (0, 0.047, 0.208),
        (0.093, 0.407, 0.658),
        (0.262, 0.864, 0.821),
        (0.402, 0.978, 0.954),
        (0.501, 1, 1),
        (0.666, 0.927, 0.972),
        (0.8, 0.827, 0.846),
        (0.952, 0.677, 0.649),
        (1, 0.481, 0.513),
    ]
    z = 0.577
    craft(
        6.386,
        2.267,
        z,
        0.493,
        points,
        WAX,
        HULL_BLUE,
        board("955834"),
        "e29c5d",
        copper="326a8a",
        belt=0.054,
    )
    press(
        O,
        [
            (0.551, 1.612, 2.572, 0.197, -0.004),
            (0.783, 1.557, 2.534, 0.195, -0.091),
            (1.016, 1.304, 2.143, 0.151, -0.077),
            (1.074, 1.137, 1.98, 0.119, -0.071),
        ],
        "fff4d5",
        n=4,
    )
    for s in sides:
        for i in range(3):
            y = -0.749 + 0.711 * i
            cyl((s * 0.743, y, 0.816), 0.128, 0.113, brass, X, b=0.011, n=14)
            cyl((s * 0.791, y, 0.816), 0.091, 0.049, "J235875", X, b=0.007, n=14)
        tube(
            [
                (s * 0.971, -0.872, z),
                (s * 0.977, -0.899, 0.987),
                (s * 0.914, -1.348, 1.041),
                (s * 0.596, -2.112, 1.092),
                (s * 0.127, -2.922, 1.076),
                (s * 0.127, -2.922, z),
            ],
            0.021,
            CHROME,
        )
        tube(
            [
                (s * 0.797, 1.189, z),
                (s * 0.818, 1.237, 1.092),
                (s * 0.571, 2.665, 1.096),
                (s * 0.413, 2.859, 0.991),
                (s * 0.413, 2.859, z),
            ],
            0.021,
            CHROME,
        )
        stick((s * 0.948, -0.541, z), (s * 0.594, -0.436, 4.659), 0.013, LINE, n=6)
        stick((s * 0.594, -0.436, 4.659), (0, -0.431, 6.692), 0.013, LINE, n=6)
        cleat((s * 0.359, -2.302, z), 0.711)
        box((s * 0.536, 1.949, 0.711), (0.305, 1.322, 0.266), board("b96937"), 0.067)
        box((s * 0.542, 1.882, 0.867), (0.319, 1.098, 0.099), "F7096ad", 0.044)
    stick((-0.144, -2.922, 1.076), (0.144, -2.922, 1.076), 0.021, CHROME)
    box((0, 0.348, 1.098), (0.72, 0.773, 0.082), board(OAK), 0.037)
    box((0, 0.313, 1.137), (0.603, 0.617, 0.068), "J315e71", 0.027)
    y = -0.432
    cyl((0, y, 3.957), 0.064, 5.949, NICKEL, n=14, b=0.011)
    cyl((0, y, 4.653), 0.031, 1.246, NICKEL, X, b=0.006, n=11)
    pennant((0, y, 6.892), 0.532, 0.241, "da432b")
    ell((0, y, 6.963), (0.067, 0.061, 0.066), brass, n=11, m=7)
    stick((0, -2.956, z), (0, -0.428, 6.467), 0.014, NICKEL, n=6)
    sail(
        (0, -0.627, 1.182),
        2.116,
        4.982,
        [
            (0, "f08545"),
            (0.071, "f8d179"),
            (0.096, "d74732"),
            (0.816, "f56832"),
            (1, None),
        ],
        True,
    )
    # Swivel a full mainsail about the mast, with the spreader and shroud
    # wires in front of its leading edge.
    p = (0, y, 1.523)
    with limb("Mainsail", p, "y", [-23, 23]):
        stick((0, y + 0.0655, 1.523), (0, 2.481, 1.578), 0.061, board(OAK), n=12)
        sail(
            (0, y + 0.123, 1.557),
            2.703,
            4.857,
            [
                (0, "fef3d1"),
                (0.054, HULL_BLUE),
                (0.084, "fff1cb"),
                (0.105, "268797"),
                (0.145, "f8e7bd"),
                (0.191, "22738b"),
                (0.206, "fff8de"),
                (1, None),
            ],
        )
        for h in row(5, 0.933):
            disk((0, y + 0.101, 3.929 + h), 0.019, 0.071, brass, n=9)
    pose_set("trim", ["Mainsail"])
    p = (0, 3.303, 0.713)
    box((0, 3.212, 0.317), (0.191, 0.083, 0.277), NICKEL, 0.019)
    with limb("Rudder", p, "y", [-23, 23]):
        cyl((0, 3.303, 0.189), 0.048, 1.132, NICKEL, n=12, b=0.011)
        with at(rot=SIDE):
            poly(
                [
                    (3.284, 0.147),
                    (3.542, 0.066),
                    (3.698, -0.462),
                    (3.373, -0.583),
                    (3.272, -0.229),
                ],
                0,
                0.107,
                HULL_BLUE,
            )
        stick((0, 3.309, 0.722), (0, 2.573, 0.849), 0.039, board("9c532d"), n=9)
    pose_set("steer", ["Rudder"])
    socket("Bow", (0, -2.981, z + 0.063))
    bounds_body((0, 0.023, 0.782), (1.473, 2.437, 0.511))
    bounds_body((0, y, 3.921), (0.159, 0.159, 5.833))
    edit(
        "Bow the jib and mainsail into separate cloth airfoils with sewn edging. Turn the striped boom clear of the shrouds, steer the rudder with its tiller and keep the cockpit open."
    )
