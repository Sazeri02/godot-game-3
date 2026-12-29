"""Buttercup barn joinery. A three metre module, sawn fir and fieldstone."""

from forms import *

fir = board("a56039")
seasoned = board("814226")
heart = board("bd7545")
sap = board("d59352")
tie = "M42404a"
slab = "b39e8c"
safety = "edad35"
line = "f8c65a"
sashglass = "Tcce9ea"
mortar = "7e6f68"
rise = 0.48
ridge = 7.08


def sawn(c, spread=0.065):
    return tone(c, rng().uniform(1 - spread, 1 + spread))


def head(p, r=0.037, axis=F, metal=gun):
    cyl(p, r, r * 0.69, metal, axis, 0, 6)


def stones(w=3, h=0.94, d=0.32):
    # Three courses with broken joints on both faces of the wall.
    box((0, 0, h / 2), (w - 0.017, d - 0.09, h - 0.009), mortar, 0.006)
    for k in range(3):
        count = round(w / 0.599) + k % 2
        knots = (
            [-w * 0.5]
            + [
                -w * 0.5 + w * i / count + rng().uniform(-0.099, 0.099)
                for i in range(1, count)
            ]
            + [w * 0.5]
        )
        for a, b in zip(knots, knots[1:]):
            c = sawn(rng().choice(["a49282", "ac9988", "95867d", "ac9d90"]))
            box(
                ((a + b) / 2, 0, h * (k + 0.5) / 3),
                (b - a - 0.009, d + rng().uniform(-0.016, 0.011), h / 3 - 0.009),
                c,
                rng().uniform(0.041, 0.063),
            )
    box((0, 0, h + 0.038), (w - 0.003, d + 0.042, 0.081), "c5af99", 0.014)


def plank_field(w, z, h, c=fir, t=0.127):
    n = round(w / 0.232)
    box((0, 0, z + h / 2), (w - 0.005, 0.073, h - 0.003), board("673622"), 0)
    for x in row(n, w / n):
        box((x, 0, z + h / 2), (w / n - 0.006, t, h), sawn(c), 0.009)


def loft_window(w=2.68, b=1.82, h=1.82, columns=5, rows=3):
    # Glazing sits inside the rebates. Both faces are usable.
    box((0, 0, b + h * 0.5), (w, 0.022, h), sashglass, 0)
    for j in range(columns + 1):
        x = w * (j / columns - 0.5)
        t = 0.097 if j in (0, columns) else 0.047
        box(
            (x, 0, b + h * 0.5), (t, 0.14 if t > 0.05 else 0.084, h + 0.051), fir, 0.008
        )
    for j in range(rows + 1):
        z = b + j * h / rows
        t = 0.104 if j in (0, rows) else 0.045
        box((0, 0, z), (w + 0.104, 0.169 if t > 0.05 else 0.091, t), heart, 0.006)
    box((0, 0, b - 0.086), (w + 0.191, 0.33, 0.082), sap, 0.014)


def shed_panel(win=True):
    stones()
    if win:
        plank_field(3, 1, 0.796, heart)
        for s in sides:
            box((s * 1.421, 0, 2.729), (0.154, 0.13, 1.866), seasoned, 0.013)
        loft_window()
        plank_field(3, 3.664, 0.299, heart)
    else:
        plank_field(3, 1, 2.953, heart)
        for v in sides:
            box((0, v * 0.071, 2.69), (2.994, 0.072, 0.128), fir, 0.011)
            for x in row(7, 0.452):
                head((x, 0.114 * v, 2.69), 0.017)
    box((0, 0, 3.919), (3, 0.229, 0.162), fir, 0.016)
    box((0, 0, 1.106), (3, 0.195, 0.139), fir, 0.01)


def timber(corners=False):
    box((0, 0, 2.091), (0.29, 0.288, 3.818), fir, 0.022)
    box((0, 0, 0.155), (0.393, 0.397, 0.31), mortar, 0.042)
    box((0, 0, 0.395), (0.319, 0.328, 0.314), tie, 0.022)
    for z in (0.327, 0.541, 2.829):
        box((0, 0, z), (0.344, 0.35, 0.069), gun if z < 1 else tie, 0.008)
        for s in sides:
            head((0, 0.18 * s, z), 0.028)
    for s in ((1,) if corners else sides):
        beam((s * 0.049, 0, 2.865), (s * 1.122, 0, 4.017), 0.18, heart, 0.019)
        for v in sides:
            for a in (0.215, 0.88):
                head((s * a, v * 0.092, 2.814 + a * 1.073), 0.029, metal=tie)


def crossbeam():
    # Datum at the underside of the bottom chord. Two clear triangles
    # either side of the king post let the high windows light the bay.
    box((0, 0, 0.122), (11.998, 0.26, 0.244), seasoned, 0.021)
    for s in sides:
        with at(scale=(s, 1, 1)):
            beam((0, 0, 2.934), (5.836, 0, 0.131), 0.225, fir, 0.016)
            beam((1.381, 0, 0.192), (3.508, 0, 1.242), 0.136, heart, 0.014)
            beam((3.507, 0, 0.192), (3.507, 0, 1.206), 0.156, fir, 0.012)
            for v in sides:
                box((5.558, v * 0.138, 0.127), (0.516, 0.034, 0.227), tie, 0.013)
                for x in (5.399, 5.692):
                    head((x, v * 0.16, 0.127), 0.035)
    box((0, 0, 1.51), (0.19, 0.2, 2.88), fir, 0.016)
    for v in sides:
        box((0, v * 0.137, 0.145), (0.33, 0.037, 0.271), tie, 0.014)
        box((0, v * 0.104, 0.412), (0.155, 0.037, 0.381), tie, 0.013)
        for x in (-0.089, 0.089):
            head((x, v * 0.162, 0.121))
        head((0, v * 0.13, 0.47))
    box((0, 0, 1.992), (3.889, 0.183, 0.171), heart, 0.013)


def end_gable():
    with at((0, 4.522, 0)):
        for side in sides:
            with at(scale=(side, 1, 1)):
                with at((4.12, 0, 0)):
                    stones(3.45, 0.9, 0.259)
                    plank_field(3.45, 0.941, 3.076, heart)
                    for z in (1.071, 3.717):
                        box((0, 0, z), (3.45, 0.201, 0.153), seasoned, 0.014)
                box((2.396, 0, 2), (0.265, 0.327, 4), fir, 0.019)
                beam((2.42, -0.196, 3.194), (3.233, -0.196, 4), 0.17, heart, 0.013)
                for z in (0.26, 0.837, 3.124, 3.773):
                    box((2.396, 0, z), (0.291, 0.354, 0.091), tie, 0.009)
                    head((2.396, -0.187, z))
                poly([(0, 5.813), (1.899, 5.813), (0, 6.907)], -0.024, 0.102, fir, F)
                poly(
                    [(1.807, 4.137), (5.784, 4.137), (1.807, 6.035)],
                    -0.012,
                    0.133,
                    heart,
                    F,
                )
                for j in range(12):
                    x = 1.902 + 0.315 * j
                    h = 2.87 - x * 0.48
                    box((x, 0, 4.146 + h * 0.5), (0.292, 0.152, h), sawn(fir), 0.012)
        box((0, 0, 4.089), (11.67, 0.193, 0.33), seasoned, 0.014)
        loft_window(3.627, 4.424, 1.338, 6, 2)


def stable_door(s):
    label = "Slide_A" if s < 0 else "Slide_B"
    p = (s * 3.66, 4.961, 1.94)
    with part(label, p), at(p, scale=(s, 1, 1)):
        with at((0, 0, -1.902)):
            plank_field(2.404, 0, 3.8, heart, 0.096)
        for v in sides:
            with at(scale=(1, v, 1)):
                for j in (-1, 1):
                    box((j * 1.105, -0.066, 0), (0.193, 0.085, 3.801), fir, 0.011)
                    box((0, -0.066, j * 1.797), (2.113, 0.087, 0.208), fir, 0.011)
                box((0, -0.061, 0.036), (2.113, 0.084, 0.172), sap, 0.012)
                for j in (-1, 1):
                    beam(
                        (-1, -0.058, 0.036 + j * 0.113),
                        (0.985, -0.058, 0.036 + j * 1.587),
                        0.133,
                        sap,
                        0.01,
                    )
                    for z in (-1.753, 0.027, 1.787):
                        box((j * 1.027, -0.118, z), (0.302, 0.021, 0.127), tie, 0.006)
                        for xx in (0.964, 1.11):
                            head((j * xx, -0.134, z), 0.023)
                box((-1.109, -0.118, -0.464), (0.14, 0.034, 0.591), tie, 0.011)
                tube(
                    [
                        (-1.11, -0.118, -0.672),
                        (-1.11, -0.197, -0.672),
                        (-1.11, -0.216, -0.644),
                        (-1.11, -0.216, -0.293),
                        (-1.11, -0.195, -0.271),
                        (-1.11, -0.116, -0.271),
                    ],
                    0.029,
                    gun,
                )
        for x in (-0.865, 0.865):
            # Plates straddle the rail. Clearance under the wheel 1.5 mm.
            for v in sides:
                box((x, v * 0.086, 2.018), (0.119, 0.041, 0.585), tie, 0.01)
                head((x, v * 0.119, 1.826))
            disk((x, 0, 2.2075), 0.08, 0.106, gun, n=14)
            disk((x, 0, 2.2075), 0.031, 0.245, tie, n=10)
    motion(label, "x", [0, 2.455] if s < 0 else [-2.455, 0], "slide")


def drain(length=3.8):
    box((0, 0, 0.0001), (0.233, length, 0.002), tie, 0)
    for s in sides:
        box((0.11 * s, 0, 0.0018), (0.022, length + 0.01, 0.002), gun, 0)
    n = round(length / 0.083)
    for y in row(n, length / n):
        box((0, y, 0.0018), (0.204, 0.033, 0.0023), "M7b716a", 0)


def bay_paint():
    # Chipped corners and short centring bars. The painted faces are only a
    # millimetre above the slab, so tyre contacts remain on the concrete.
    for s in sides:
        for t in sides:
            with at((s * 1.42, t * 2.598, 0.0007), scale=(s, t, 1)):
                poly(
                    [
                        (-0.965, 0),
                        (-0.952, -0.04),
                        (-0.962, -0.104),
                        (-0.11, -0.104),
                        (-0.11, -0.818),
                        (-0.072, -0.825),
                        (-0.077, -0.866),
                        (0, -0.85),
                        (0, 0),
                    ],
                    0,
                    0.0011,
                    line,
                )
                for j in range(7):
                    x = rng().uniform(-0.843, -0.142)
                    y = rng().uniform(-0.084, -0.02)
                    poly(
                        [
                            (x, y),
                            (x + 0.041, y),
                            (x + 0.059, y + 0.008),
                            (x + 0.017, y + 0.011),
                        ],
                        0.00079,
                        0.00027,
                        slab,
                    )
        for y in row(3, 1.117):
            box((s * 1.362, y, 0.0007), (0.11, 0.635, 0.0011), safety, 0)
    with at((1.777, -0.056, 0)):
        drain(4.281)


def bay_floor():
    for s in sides:
        box((s * 1.29, 0, -0.118), (1.417, 5.998, 0.236), slab, 0.006)
        box((0, s * 2.72, -0.118), (1.16, 0.554, 0.236), slab, 0.004)
    with part("PitCover"):
        box((0, 0, -0.114), (1.157, 4.878, 0.228), slab, 0.007)
    socket("Pit")
    bay_paint()


def buttercup():
    edit(
        "Reframed the bay around the pickup. Built timber bents with pegged knee braces, clerestory and side glazing, a recessed floor insert, worn corner marks and a long grated drain."
    )
    edit(
        "Both doors now ride on the outside with paired trolleys. Drive Slide_A to close them together. Keep the shelf and noticeboard on the inside."
    )
    for s in sides:
        for j in (-1, 0, 1):
            box(
                (s * 4.092, j * 3.466, -0.142),
                (4.177, 3.461, 0.284),
                sawn(slab, 0.018),
                0.009,
            )
        box((0, s * 4.101, -0.132), (4, 2.198, 0.264), slab, 0.009)
    with part("BayFloor"):
        bay_floor()
    for y in row(4, 3):
        for s in sides:
            with at((s * 5.776, y, 0), scale=(-s, 1, 1)):
                timber(True)
        with at((0, y, 4)):
            crossbeam()
    for s in sides:
        with part("WestWall" if s < 0 else "EastWall", (5.941 * s, 0, 0)):
            for j in (-1, 0, 1):
                with at((s * 5.941, j * 3, 0), (0, 0, -s * P / 2)):
                    shed_panel(True)
        box((s * 5.827, 0, 4.115), (0.306, 9.576, 0.231), seasoned, 0.016)
    end_gable()
    box((0, 4.961, 4.025), (9.968, 0.083, 0.082), tie, 0.008)
    box((0, 4.961, 3.957), (9.964, 0.041, 0.085), gun, 0.005)
    for x in row(3, 4.816):
        box((x, 4.756, 4.019), (0.114, 0.373, 0.063), tie, 0.005)
        box((x, 4.615, 4.019), (0.189, 0.049, 0.317), tie, 0.009)
    for s in sides:
        stable_door(s)
    for key, p in dict(
        Bay=(0, 0, 0.003),
        Workbench=(-5.172, 0.091, 0),
        Dispatch=(4.103, 4.32, 2.054),
        Light=(0, -1.5, 4),
        Exit=(0, 4.5, 0),
        Roof=O,
        Entrance=(0, 4.321, 0),
        LampWest=(-2.783, 1.5, 4),
        LampEast=(2.783, 1.5, 4),
        BayInsert=O,
    ).items():
        socket(key, p)
    note(
        ground=0,
        clearance=["Slide_A", "Slide_B"],
        drive_ratios={"Slide_A": {"Slide_B": -1}},
    )


roof_metal = "Mba5540"
roof_joint = "Md96649"
window_len = 2.686
window_run = 1.262
pitch = atan(rise)
run = 6.45 / cos(pitch)


def tin(one, two, y0, y1, eave=False):
    dx = two - one
    n = round((y1 - y0) / 0.602)
    pitch = (y1 - y0) / n
    box(((one + two) / 2, (y0 + y1) / 2, 0.026), (dx, y1 - y0, 0.092), fir, 0.007)
    for j in range(n):
        y = y0 + pitch * (j + 0.5)
        box(
            ((one + two) / 2, y, 0.084),
            (dx, pitch, 0.037),
            sawn(roof_metal, 0.046),
            0.005,
        )
        box(
            ((one + two) / 2, y - pitch * 0.5 + 0.007, 0.116),
            (dx, 0.032, 0.062),
            roof_joint,
            0.009,
        )
        if eave:
            head((two - 0.152, y, 0.106), 0.022, Z, copper)
    if one == 0:
        box((0, (y1 + y0) * 0.5, 0.115), (0.312, y1 - y0, 0.047), roof_joint, 0.014)
    if eave:
        box(
            (two - 0.064, (y1 + y0) * 0.5, -0.022),
            (0.16, y1 - y0, 0.205),
            seasoned,
            0.009,
        )


def ridge_light():
    edit(
        "Gave the roof lantern its matching curb, sealed panes and flashings on a 48 percent slope. Seat it at the Skylight socket on the roof pair."
    )
    for s in sides:
        with at(scale=(s, 1, 1)), at(rot=(0, pitch, 0)):
            box((0.635, 0, 0.148), (1.289, window_len + 0.033, 0.026), sashglass, 0)
            for j in range(7):
                box(
                    (0.648, (j - 3) * window_len / 6, 0.158),
                    (1.358, 0.071, 0.116),
                    gun,
                    0.01,
                )
            for x in (0.053, 1.221):
                box((x, 0, 0.078), (0.086, window_len, 0.141), seasoned, 0.009)
                box((x, 0, 0.192), (0.168, window_len + 0.184, 0.064), steel, 0.012)
                for j in range(6):
                    head((x, (j - 2.5) * window_len / 6, 0.225), 0.017, Z, gun)
            for v in sides:
                box((0.64, v * 1.3, 0.058), (1.258, 0.076, 0.144), fir, 0.009)
                box((0.65, v * 1.348, 0.172), (1.303, 0.171, 0.116), steel, 0.01)
    cyl((0, 0, 0.224), 0.074, 2.939, gun, Y, n=14)
    socket("Seat")
    note(ground=0)


def roofpair():
    edit(
        "Reseated the two roof pitches on the 12 m barn. Formed standing seams, fascia boards, open half-round gutters and a removable infill for the ridge light."
    )
    for s in sides:
        with at((0, 0, ridge), scale=(s, 1, 1)):
            with at(rot=(0, pitch, 0)):
                h = window_len / 2
                tin(0, run, -5.46, -h, True)
                tin(0, run, h, 5.46, True)
                tin(window_run, run, -h, h, True)
                for y in (-5.426, 5.426):
                    box(
                        (run * 0.5, y, -0.007), (run + 0.11, 0.136, 0.261), heart, 0.014
                    )
                for x in (1.597, 3.59, 5.563):
                    box((x, 0, -0.062), (0.152, 10.844, 0.087), seasoned, 0.011)
            with at((6.567, 0, 3.924 - ridge)):
                q = [
                    (r * cos(a * P / 12), r * sin(a * P / 12))
                    for r, direction in (
                        (0.149, range(12, 25)),
                        (0.122, range(24, 11, -1)),
                    )
                    for a in direction
                ]
                poly(q, 0, 10.892, gun, F)
                for y in row(7, 1.706):
                    arc((0, y, 0), 0.154, 0.016, iron, P, 2 * P, F, n=9, k=5)
                    box((-0.137, y, 0.019), (0.104, 0.084, 0.081), tie, 0.009)
                for y in (-5.42, 5.42):
                    poly(
                        [(u * 1.034, v * 1.034) for u, v in q[:13]], -y, 0.046, iron, F
                    )
    with part("Infill", (0, 0, ridge)):
        for s in sides:
            with at((0, 0, ridge), scale=(s, 1, 1)), at(rot=(0, pitch, 0)):
                tin(0, window_run, -window_len / 2, window_len / 2)
    for sign in sides:
        poly(
            [
                (-0.22, ridge - 0.146),
                (0.22, ridge - 0.146),
                (0.22, ridge + 0.054),
                (0, ridge + 0.168),
                (-0.22, ridge + 0.054),
            ],
            sign * 5.477,
            0.051,
            heart,
            F,
        )
        head((0, 5.507 * sign, ridge), 0.035)
    socket("Skylight", (0, 0, ridge))
    socket("Barn")
    note(ground=0)


def service_module():
    edit(
        "Rebuilt the blind wall with staggered stone courses, half-lapped rails and a clear timber mounting face for the tools and cabinets."
    )
    shed_panel(False)
    socket("Shelf", (0, -0.109, 2.69))
    socket("Bench", (0, -0.636, 0))
    socket("Left", (-1.5, 0, 0))
    socket("Right", (1.5, 0, 0))


def shop_module():
    edit(
        "Set a fifteen-light sash above a double-sided projecting sill. Recessed translucent glazing and stepped dado line up with the barn side walls."
    )
    shed_panel(True)
    socket("Pot", (0, -0.12, 1.775))
    socket("Left", (-1.5, 0, 0))
    socket("Right", (1.5, 0, 0))


def bifold():
    edit(
        "Made two mirrored folding pairs from four windowed boards. Outboard pivots bear on the jambs and the inner pair folds back at twice the angle."
    )
    # Exterior goes towards -Y. The hinge line is behind all four leaves.
    zlist = (0.331, 1.778, 3.116)
    pitch = 1.059
    a = pitch * 2 + 0.026
    paint = board("af3630")
    rimcol = board("d24d38")

    def leaf_board(i):
        x = pitch * 0.5
        with at((x, -0.104, 0)):
            for v in sides:
                box((v * 0.455, 0, 1.716), (0.119, 0.112, 3.382), rimcol, 0.009)
                box((v * 0.455, 0.006, 0.212), (0.118, 0.115, 0.316), tie, 0.009)
            for z, d in (
                (0.106, 0.149),
                (1.979, 0.122),
                (2.942, 0.103),
                (3.336, 0.137),
            ):
                box((0, 0, z), (0.814, 0.106, d), rimcol, 0.009)
            for j in row(6, 0.1325):
                box((j, 0, 1.051), (0.128, 0.075, 1.749), sawn(paint), 0.005)
                box((j, 0, 3.131), (0.128, 0.075, 0.281), sawn(paint), 0.004)
            for v in sides:
                beam(
                    (-0.397, v * 0.033, 0.195),
                    (0.396, v * 0.033, 1.912),
                    0.074,
                    board("e86e42"),
                    0.008,
                )
            box((0, 0, 2.47), (0.805, 0.018, 0.888), sashglass, 0)
            for v in sides:
                box((v * 0.379, 0, 2.47), (0.043, 0.067, 0.868), board(ivory), 0.004)
                box(
                    (0, 0, 2.465 + v * 0.403),
                    (0.742, 0.067, 0.049),
                    board(ivory),
                    0.003,
                )
            box((0, 0, 2.471), (0.045, 0.067, 0.842), board(ivory), 0.004)
            box((0, -0.053, 0.208), (0.941, 0.029, 0.13), gun, 0.007)
            for i0 in sides:
                head((i0 * 0.411, -0.071, 0.208), 0.022)
            if i:
                box((0.321, 0, 1.39), (0.088, 0.143, 0.314), tie, 0.008)
                for v in sides:
                    tube(
                        [
                            (0.32, 0.065 * v, 1.489),
                            (0.32, 0.116 * v, 1.47),
                            (0.32, 0.116 * v, 1.316),
                            (0.32, 0.065 * v, 1.296),
                        ],
                        0.019,
                        steel,
                        7,
                    )
            for z in zlist:
                box((-0.436, 0.061, z), (0.157, 0.029, 0.093), tie, 0.009)
                box((-0.511, 0.083, z), (0.051, 0.069, 0.094), tie, 0.006)
                cyl((-x, 0.104, z), 0.032, 0.13, gun, n=10)
                if not i:
                    for v in sides:
                        box(
                            (0.456, 0.066, z + v * 0.101),
                            (0.145, 0.028, 0.052),
                            tie,
                            0.004,
                        )
                        box(
                            (0.511, 0.088, z + v * 0.101),
                            (0.047, 0.065, 0.052),
                            tie,
                            0.005,
                        )
                        cyl((x, 0.104, z + v * 0.101), 0.033, 0.056, tie, n=10)

    for s in sides:
        with at((s * a, 0, 0), scale=(-s, 1, 1)):
            box((-0.257, -0.069, 1.793), (0.114, 0.211, 3.586), tie, 0.012)
            for z in zlist:
                for v in sides:
                    box(
                        (-0.133, 0.011, z + v * 0.102),
                        (0.249, 0.036, 0.042),
                        gun,
                        0.003,
                    )
                    cyl((0, 0, z + v * 0.102), 0.033, 0.058, tie, n=12)
            outer, inner = ("Leaf_0", "Leaf_1") if s < 0 else ("Leaf_3", "Leaf_2")
            with part(outer):
                leaf_board(0)
                with part(inner, (pitch, 0, 0)), at((pitch, 0, 0)):
                    leaf_board(1)
        motion(outer, "y", [-86, 0] if s < 0 else [0, 86])
        motion(inner, "y", [0, 172] if s < 0 else [-172, 0])
    box((0, -0.083, 3.51), (4.887, 0.22, 0.155), gun, 0.009)
    box((0, -0.198, 3.54), (4.812, 0.053, 0.054), steel, 0.009)
    note(ground=0, drive_ratios={"Leaf_0": {"Leaf_1": -2, "Leaf_3": -1, "Leaf_2": 2}})
    focus("Leaf_0", "Swing from 0 to -86 degrees to fold both jamb pairs together.")


def brace_post():
    edit(
        "Re-cut the paired braces at the height of the barn’s tie beam. Each foot stands in a through-bolted iron shoe on a stone plinth."
    )
    timber()
    socket("Seat", (0, 0, 4))
    socket("Peg", (0, -0.144, 1.698))


def heavy_truss():
    edit(
        "Cut paired raking struts under the common rafters, through-bolted the king post and set out bearing points at the barn’s post spacing."
    )
    crossbeam()
    for s, n in zip(sides, ("Left", "Right")):
        socket(n, (s * 5.776, 0, 0))
    socket("Light")
    socket("Roof", (0, 0, ridge - 4))
    note(ground=0)


landing = 2.56
walk_depth = 0.279
steps = 13
threshold = walk_depth * steps / 2


def mezzanine():
    edit(
        "Set a centred opening for the stair landing, staggered floorboard joints over real joists and carried the load down braced timber legs in iron shoes."
    )
    for s in sides:
        for t in sides:
            x = s * 1.851
            y = t * 1.293
            box((x, y, 1.195), (0.173, 0.173, 2.39), fir, 0.014)
            box((x, y, 0.123), (0.2, 0.201, 0.246), tie, 0.012)
            head((x, y + 0.101 * t, 0.155), 0.026)
            for u, v in [(-s, 0), (0, -t)]:
                beam(
                    (x, y, 1.586),
                    (x + u * 0.591, y + v * 0.591, 2.221),
                    0.101,
                    heart,
                    0.011,
                )
        box((0, s * 1.293, 2.291), (4.038, 0.184, 0.16), seasoned, 0.012)
    for x in row(7, 0.624):
        box((x, 0, 2.41), (0.102, 2.975, 0.139), heart, 0.009)
    for j, y in enumerate(row(14, 3 / 14)):
        split = (j % 5 - 2) * 0.624
        for a, b in [(-2.04, split), (split, 2.04)]:
            box(
                ((a + b) / 2, y, landing - 0.042),
                (b - a - 0.005, 3 / 14 - 0.005, 0.084),
                sawn(sap),
                0.006,
            )
    for v in sides:
        box((v * 1.989, 0, 2.417), (0.088, 3.015, 0.141), seasoned, 0.006)
        box((0, v * 1.458, 2.423), (4, 0.081, 0.125), seasoned, 0.006)
    posts = {(-1.959, y) for y in (-1.411, 0, 1.411)}
    posts.update((1.959, y) for y in (-1.411, 0, 1.411))
    posts.update((x, -1.411) for x in (-0.736, 0.736))
    posts.update((x, 1.411) for x in (-0.68, 0.68))
    for x, y in sorted(posts):
        box((x, y, landing + 0.516), (0.103, 0.103, 1.037), fir, 0.008)
        box((x, y, landing + 0.095), (0.116, 0.119, 0.192), tie, 0.007)
        head((x, y - 0.064, landing + 0.103), 0.019)
    for z, t, c in (
        (0.068, 0.121, heart),
        (0.529, 0.065, "M427376"),
        (1.026, 0.077, "M2b6770"),
    ):
        for v in sides:
            box((v * 1.959, 0, landing + z), (0.087, 2.915, t), c, 0.013)
            box((v * 1.347, -1.411, landing + z), (1.288, 0.095, t), c, 0.011)
            if z == 1.026:
                box(
                    (v * 0.734, -1.409, landing + 1.064),
                    (0.133, 0.131, 0.044),
                    safety,
                    0.008,
                )
        box((0, 1.411, landing + z), (3.91, 0.093, t), c, 0.011)
    socket("Stair", (0, -1.513, landing))
    socket("Loft", (0, 0, landing))


def staircase():
    edit(
        "Matched thirteen equal rises and non-slip tread nosings to the mezzanine. Sloped teal handrails align with the opening and leave the landing clear."
    )
    step = landing / steps
    for j in range(steps):
        y = -threshold + (j + 0.5) * walk_depth
        z = step * (j + 1)
        box((0, y, z - 0.041), (1.259, walk_depth - 0.004, 0.082), sawn(sap), 0.007)
        box(
            (0, y - walk_depth * 0.5 + 0.022, z - 0.017),
            (1.261, 0.046, 0.038),
            safety if j in (0, 12) else tie,
            0.005,
        )
        for v in sides:
            x = v * 0.558
            head((x, y, z), 0.015, Z, tie)
            if j % 3 == 0:
                x = v * 0.604
                box((x, y, z - 0.038), (0.108, 0.139, 0.131), tie, 0.009)
                cyl((x, y, z + 0.466), 0.031, 0.953, "M39767b", n=10)
                cyl((x, y, z + 0.063), 0.044, 0.128, "M2b515a", n=10)
                ell((x, y, z + 0.939), 0.047, "M38777b", n=9, m=6)
    for v in sides:
        for dz, r in ((0.94, 0.043), (0.48, 0.017)):
            a = (v * 0.604, -threshold + walk_depth * 0.5, step + dz)
            b = (v * 0.604, threshold - walk_depth * 0.5, landing + dz)
            stick(a, b, r, "M357679", n=10)
            if dz > 0.7:
                stick(
                    b, (v * 0.604, threshold - 0.009, landing + dz), r, "M357679", n=10
                )
        beam(
            (v * 0.503, -threshold + 0.047, 0.054),
            (v * 0.503, threshold - 0.07, landing - 0.099),
            0.136,
            seasoned,
            0.012,
        )
        box((v * 0.501, -threshold + 0.148, 0.063), (0.18, 0.282, 0.126), tie, 0.009)
        box(
            (v * 0.502, threshold - 0.061, landing - 0.196),
            (0.164, 0.115, 0.242),
            tie,
            0.009,
        )
    socket("Top", (0, threshold, landing))
    socket("Start", (0, -threshold, 0))
    note(ground=0)


def dwarf_wall():
    edit(
        "Changed the low wall to a rubble core with three staggered courses, a projecting cap, two bolted setting-out plates and paired sockets for uprights."
    )
    stones(d=0.417)
    socket("Center", (0, 0, 1.0185))
    for s, k in zip(sides, ("Left", "Right")):
        x = s * 1.205
        with part("Plate" + k, (x, 0, 1.0185)):
            box((x, 0, 1.032), (0.388, 0.39, 0.033), gun, 0.006)
            for a in sides:
                for b in sides:
                    head((x + a * 0.144, b * 0.148, 1.05), 0.019, Z, tie)
        socket(k, (x, 0, 1.049))


def service_pit():
    edit(
        "Sized the inspection well to the removable bay cover and pickup track. Recessed the work lights, fitted a seven-rung access ladder to the near end and graded the lower courses toward a slatted sump."
    )
    note(ground=0)
    box((0, 0, -1.652), (1.151, 4.871, 0.176), "725e55", 0.024)
    for s in sides:
        box((0, s * 2.373, -0.79), (1.144, 0.123, 1.572), slab, 0.009)
        box((s * 0.528, 0, -0.79), (0.094, 4.629, 1.572), "8e8376", 0.006)
        for j in range(6):
            for y in row(7, 0.66):
                box(
                    (s * 0.484, y, -0.136 - j * 0.261),
                    (0.029, 0.652, 0.255),
                    sawn(tone("c5beaf", 1 - j * 0.07)),
                    0.008,
                )
        for y in row(3, 1.537):
            box((s * 0.455, y, -0.343), (0.063, 0.831, 0.151), tie, 0.017)
            box((s * 0.412, y, -0.343), (0.049, 0.771, 0.113), lamp, 0.018)
            for i in row(6, 0.141):
                box((s * 0.419, y + i, -0.343), (0.085, 0.014, 0.161), gun, 0.005)
        box((s * 0.511, 0, 0.008), (0.128, 4.866, 0.034), tie, 0.003)
        for y in row(17, 0.281):
            with at((s * 0.51, y, 0.026)):
                poly(
                    [
                        (-0.057, -0.086),
                        (0.057, -0.014),
                        (0.057, 0.118),
                        (-0.057, 0.046),
                    ],
                    0,
                    0.003,
                    safety,
                )
        cyl((s * 0.314, -2.191, -0.796), 0.024, 1.51, gun, n=10)
        for z in (-1.441, -0.158):
            stick((s * 0.314, -2.181, z), (s * 0.314, -2.337, z), 0.031, tie)
        box((0, s * 2.377, 0.005), (0.884, 0.108, 0.029), tie, 0.006)
    for z in row(7, 0.226):
        stick((-0.317, -2.191, z - 0.809), (0.317, -2.191, z - 0.809), 0.023, steel)
        cyl((0, -2.191, z - 0.809), 0.025, 0.53, rubber, X, b=0, n=8)
    with at((0, 0.758, -1.564)):
        drain(1.134)
    socket("Rim")
    socket("Bottom", (0, 0, -1.564))


def rollup():
    edit(
        "Hung nineteen individually profiled sections from a curved overhead guide. The handle, neoprene bottom rail, vision strip and pressed ribs follow the moving door."
    )
    enamel = "M346482"
    edging = "M284153"
    inset = "M77a9c4"
    radius = 0.373
    pitch = 0.174
    turn = pitch * 19
    z0 = 0.008
    gap = 2.074
    length = 3.498
    for s in sides:
        x = s * 2.132
        box((x, 0, 1.713), (0.127, 0.193, 3.426), edging, 0.012)
        for z in row(5, 0.674):
            box((x, -0.105, z + 1.678), (0.114, 0.046, 0.17), gun, 0.012)
            head((x, -0.132, z + 1.678), 0.028)
        y0 = turn + z0
        curve = (
            [(x, 0, y0 - 0.036)]
            + [
                (x, radius * (1 - cos(P * j / 24)), y0 + radius * sin(P * j / 24))
                for j in range(13)
            ]
            + [(x, length, y0 + radius)]
        )
        strip(curve, 0.102, 0.128, gun)
        box((x, length - 0.048, y0 + radius + 0.116), (0.112, 0.056, 0.321), tie, 0.005)
        box((x, length - 0.048, y0 + radius + 0.266), (0.27, 0.112, 0.043), gun, 0.004)
        box((x, -0.129, 3.379), (0.109, 0.201, 0.077), tie, 0.005)
        box((x, 0, 0.143), (0.126, 0.239, 0.286), safety, 0.013)
        for y in (0.071, -0.071):
            head((x, y, 0.299), 0.026, Z)
    box((0, -0.298, 3.594), (4.391, 0.218, 0.512), enamel, 0.037)
    box((0, -0.401, 3.454), (4.308, 0.036, 0.067), ivory, 0.006)
    box((0, length - 0.059, 3.847), (4.234, 0.079, 0.073), gun, 0.006)
    with part("Slats", (0, 0, z0)):
        for j in range(19):
            p = (0, 0, z0 + pitch * (j + 0.5))
            with part("Slat_%02d" % (j + 1), p), at(p):
                if j == 12:
                    for t in sides:
                        box((0, 0, t * 0.069), (4.098, 0.039, 0.026), enamel, 0.004)
                    for x in row(6, 0.68):
                        box((x, 0, 0), (0.621, 0.014, 0.128), glass, 0.005)
                    for x in row(7, 0.68):
                        box((x, 0, 0), (0.052, 0.052, 0.119), edging, 0.005)
                else:
                    c = (
                        edging
                        if j == 0
                        else ivory if j in (10, 14) else sawn(inset, 0.021)
                    )
                    tambour_slat(4.106, 0.071, pitch, radius, c, -1)
                    if j != 0:
                        box((0, -0.036, 0.016), (4.094, 0.017, 0.022), c, 0.004)
                        box((0, 0.036, -0.016), (4.094, 0.016, 0.023), c, 0.004)
                    if j == 1:
                        tube(
                            [
                                (-0.246, -0.025, 0),
                                (-0.246, -0.131, 0),
                                (-0.204, -0.144, 0),
                                (0.204, -0.144, 0),
                                (0.246, -0.13, 0),
                                (0.246, -0.025, 0),
                            ],
                            0.021,
                            edging,
                        )
                        cyl((0, -0.143, 0), 0.022, 0.37, rubber, X, n=10)
                    if j == 0:
                        box((0, -0.02, -0.071), (4.106, 0.031, 0.045), rubber, 0.005)
                for v in sides:
                    disk((2.049 * v, 0, 0), 0.032, 0.036, steel, X, n=8)
    motion("Slats", "y", [0, 3.6], "slide")
    note(
        ground=0,
        shutter=dict(
            driver="Slats",
            turn=turn,
            radius=radius,
            inward=-1.0,
            pitch=pitch,
            stop_y=3.625,
        ),
    )
    socket("Entry")


def marked_floor():
    edit(
        "Converted the cast apron to the same four by six metre insert as the barn. PitCover comes out independently. The tyre lanes, end dashes and grated channel stay in place."
    )
    bay_floor()
    socket("Bay", (0, 0, 0.003))
    note(ground=0)


def shade_awning():
    edit(
        "Cut individual scallops and contrast piping to the sail width. Mounted the striped canvas on two triangular bolted brackets with an exposed front valance pole."
    )
    w = 3.483
    n = 11
    pole = "M304552"
    for s in sides:
        x = s * 1.416
        box((x, 0, 0.467), (0.103, 0.092, 0.934), pole, 0.009)
        for z in (0.085, 0.463, 0.836):
            head((x, -0.053, z), 0.027)
        beam((x, -0.01, 0.923), (x, -1.424, 0.437), 0.075, pole, 0.003)
        beam((x, -0.033, 0.116), (x, -1.376, 0.438), 0.066, gun, 0.003)
        tube(
            bez(
                [
                    (x, -0.046, 0.345),
                    (x, -0.174, 0.67),
                    (x, -0.469, 0.668),
                    (x, -0.861, 0.621),
                ],
                8,
            ),
            0.022,
            pole,
            6,
        )
        disk((s * 1.817, -1.414, 0.466), 0.063, 0.069, brass, X, n=12)
    cyl((0, -1.418, 0.465), 0.043, 3.621, gun, X)
    box((0, -0.041, 0.985), (w + 0.15, 0.136, 0.136), gun, 0.016)
    for j, x in enumerate(row(n, w / n)):
        c = "Fbc4032" if not j % 2 else "Fffedc4"

        def point(v, u):
            return (
                x + u * w / n,
                -0.047 - 1.427 * v,
                1.004
                - 0.49 * v
                - 0.109 * sin(v * P)
                - 0.027 * (1 - 4 * u * u) * sin(v * P),
            )

        surface(
            [[point(jj / 6, u) for u in (0.5, 0, -0.5)] for jj in range(7)],
            c,
            back=c,
            thickness=0.013,
        )
        tube([point(jj / 6, 0.5) for jj in range(7)], 0.007, cream, n=5)
        bottom = [
            (
                x + w / n * 0.5 * cos(jj * P / 10),
                0.383 - w / n * 0.449 * sin(jj * P / 10),
            )
            for jj in range(11)
        ]
        poly(
            [(x - w / n * 0.5, 0.522), (x + w / n * 0.5, 0.522)] + bottom,
            1.473,
            0.016,
            c,
            F,
        )
        tube([(a, -1.482, z) for a, z in bottom], 0.009, cream, n=6)
    socket("Wall", (0, 0.046, 0.465))
    note(ground=0)
