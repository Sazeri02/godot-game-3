"""Marine timber, curved hulls and associated cargo. Local Z up, bow toward -Y."""

from forms import *
from joinery import beech, walnut, chestnut
from volatile import regatta, vermilion, midnight, bunting

sea_blue = "236b92"
signal = "d9492e"
oyster = "faedcf"
pitch = "263345"


def buoy(p, axis, r):
    with at(p, axes(axis), r):
        ring(O, 0.785, 0.213, gloss("f24b14"), Z, n=32, k=9)
        cords = []
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                arc(O, 0.783, 0.224, white, -0.167, 0.167, Z, n=5, k=9)
            for k in range(6):
                t = j * P / 2 + k * P / 12
                w = 1.021 + 0.074 * abs(sin(2 * t))
                cords.append((w * cos(t), w * sin(t), 0.017))
        tube(cords, 0.03, cream, 6, True)


def tied_bitt(p, r):
    with at(p, scale=r):
        box((0, 0, 0.109), (1.803, 1.201, 0.237), gun, 0.09)
        cyl((0, 0, 0.562), 0.314, 0.865, iron, n=10)
        cyl((0, 0, 0.742), 0.152, 1.742, steel, X, n=8)
        cyl((0, 0, 1.017), 0.432, 0.219, gun, n=12)


def pennant(p, w, h, c, rot=0):
    with at(p, rot=(0, 0, rot), scale=(w, w, h)):
        curves = []
        for k in range(10):
            t = k / 9
            curves.append(
                [
                    (
                        sin(t * 7) * t * 0.129,
                        t,
                        (u - 1) * (0.99 - 0.93 * t) + 0.024 * sin(t * 8) - t * 0.423,
                    )
                    for u in [0, 0.5, 1]
                ]
            )
        surface(curves, c, back=c)


def gunnel(keel, chine, bow, color, boot=None):
    # Stations supplied from bow to stern. The forward spread narrows under
    # the waterline, with a separate raised rail following the sheer.
    rows = []
    top = []
    marks = []
    low = []
    for y, f, rocker, sheer in keel:
        h = bow + sheer
        side = [
            (
                x * f,
                y
                + (0.34 if y < 0 else -0.163)
                * min(1, rocker * 4)
                * (1 - z / 0.734) ** 2,
                z + rocker,
            )
            for x, z in chine
        ]
        side += [
            (0.861 * f, y, 0.822 + sheer * 0.638),
            (0.918 * f, y, 0.929 + sheer * 0.902),
            (0.921 * f, y, h),
        ]
        if boot:
            # A constant height along the waterline, independent of rocker.
            z = boot[0]
            a, b = next(
                (V(a), V(b)) for a, b in zip(side, side[1:]) if a[2] <= z < b[2]
            )
            waterline = a.lerp(b, (z - a.z) / (b.z - a.z))
            below = [V(q) for q in side if q[2] < z - 0.01]
            above = [V(q) for q in side if q[2] > z + 0.01]

            def stations(path, n):
                def sample(t):
                    f = t * (len(path) - 1)
                    j = min(int(f), len(path) - 2)
                    return path[j].lerp(path[j + 1], f - j)

                return [sample(i / n) for i in range(n + 1)]

            a = stations(below + [waterline], 5)
            b = stations([waterline] + above[:-3], 4)
            side = (
                a[:-1]
                + [waterline.lerp(a[-2], 0.012), waterline.lerp(b[1], 0.012)]
                + b[1:]
                + above[-3:]
            )
        low.append(side[-4])
        top.append(side[-1])
        marks.append(side[-3])
        rows.append(side + [(-x, y, z) for x, y, z in side[::-1]])
    for j in range(len(rows) - 1):
        # A short transom and a narrow stem cap either end of the continuous loft.
        assert rows[j + 1][0][1] > rows[j][0][1]
    k = len(source.model.active.v)
    skin(rows[::-1], color)
    if boot:
        obj = source.model.active
        n = len(rows[0])
        for j in range(k, len(obj.v)):
            idx = (j - k) % n
            idx = min(idx, n - 1 - idx)
            if idx <= 5:
                obj.c[j] = pigment(mix(boot[1], boot[2], min(1, idx / 3)))[1]
    for s in sides:
        for curve, r, c in [
            (top, 0.041, oyster),
            (marks, 0.034, midnight),
            (low, 0.019, oyster),
        ]:
            tube([(s * x, y, z) for x, y, z in curve], r, c, n=8)
    for i in [-1, 0]:
        x, y, z = top[i]
        tube([(-x, y, z), (x, y, z)], 0.041, oyster, n=8)
    # Plank the actual surface, trimmed at each frame.
    for j in range(13):
        left = (j / 13 * 2 - 1) + 0.007
        right = ((j + 1) / 13 * 2 - 1) - 0.007
        band = []
        for x, y, z in top:
            a = left * x
            b = right * x
            band.append(
                [
                    (a, y, z + 0.011),
                    (b, y, z + 0.011),
                    (b, y, z - 0.019),
                    (a, y, z - 0.019),
                ]
            )
        skin(band, board(["c69458", "bb8249", "c18c53", "d09959"][j % 4]), flat=True)
    return top


def wheelhouse(p, w, d, h, c, trim, roof):
    with at(p, scale=(w, d, h)):
        press(
            O,
            [
                (-0.036, 0.999, 0.984, 0.059),
                (0.084, 1, 1, 0.067),
                (0.421, 0.973, 0.993, 0.061),
                (0.518, 0.965, 0.98, 0.059),
            ],
            c,
        )
        press(O, [(0.485, 0.936, 0.948, 0.047), (0.913, 0.99, 1.022, 0.066)], "J25495a")
        for s in sides:
            box((s * 0.489, 0, 0.724), (0.058, 0.046, 0.477), trim, 0.005)
            for t in sides:
                beam(
                    (s * 0.452, t * 0.45, 0.494),
                    (s * 0.484, t * 0.479, 0.939),
                    (0.07, 0.066),
                    c,
                    0.009,
                )
            beam((0, s * 0.484, 0.478), (0, s * 0.518, 0.942), (0.041, 0.059), c, 0.006)
        press(O, [(0.461, 1.014, 1.012, 0.054), (0.51, 1.019, 1.025, 0.062)], trim)
        press(O, [(0.902, 1.065, 1.075, 0.084), (0.949, 1.087, 1.091, 0.093)], c)
        press(
            O,
            [
                (0.934, 1.138, 1.174, 0.109),
                (0.989, 1.144, 1.176, 0.109),
                (1.017, 1.116, 1.145, 0.113),
                (1.044, 0.96, 1.01, 0.139),
                (1.06, 0.29, 0.356, 0.097),
            ],
            roof,
        )
        for t in [-0.243, 0.243]:
            stick(
                (t - 0.087, -0.488, 0.512), (t + 0.026, -0.517, 0.829), 0.013, gun, n=7
            )
            stick(
                (t - 0.113, -0.504, 0.685), (t + 0.081, -0.522, 0.854), 0.012, iron, n=7
            )
        disk((0.345, -0.551, 0.926), 0.069, 0.041, gun, n=14)
        disk((0.345, -0.574, 0.926), 0.052, 0.017, lamp, n=14)
        for s in sides:
            disk(
                (s * 0.566, 0.16, 0.982), 0.037, 0.044, red if s < 0 else green, X, n=10
            )


def punt():
    # Two contoured bolsters can be removed for the dedicated 0087 trailer.
    with part("Cradle"):
        for y in [-0.667, 1.297]:
            box((0, y, 0.068), (1.808, 0.199, 0.136), chestnut, 0.015)
            for s in sides:
                with at(scale=(s, 1, 1)):
                    poly(
                        [
                            (0.108, 0.127),
                            (0.747, 0.127),
                            (0.739, 0.446),
                            (0.561, 0.587),
                            (0.501, 0.391),
                            (0.108, 0.241),
                        ],
                        -y,
                        0.161,
                        beech,
                        F,
                    )
                    bolt((0.475, y - 0.084, 0.266), 0.029, Y, gun)
                    bolt((0.475, y + 0.084, 0.266), 0.029, Y, gun)
                    box(
                        (0.424, y, 0.35),
                        (0.256, 0.193, 0.065),
                        rubber,
                        0.011,
                        (0, -0.36, 0),
                    )
        for x in [-0.772, 0.772]:
            box((x, 0.317, 0.056), (0.107, 2.531, 0.112), walnut, 0.013)
    with at((0, 0, 0.169)):
        socket("Keel", (0, -0.619, 0))
        socket("Eye", (0, -2.166, 0.827))
        stations = [
            (-2.202, 0.028, 0.419, 0.288),
            (-2.049, 0.257, 0.264, 0.201),
            (-1.818, 0.521, 0.156, 0.126),
            (-1.476, 0.784, 0.067, 0.069),
            (-1.122, 0.931, 0.013, 0.019),
            (-0.817, 1, 0, 0),
            (0.124, 1, 0, 0),
            (1.363, 1, 0, 0),
            (1.872, 0.929, 0.039, 0.033),
            (2.129, 0.836, 0.081, 0.054),
            (2.182, 0.791, 0.102, 0.058),
        ]
        chine = [
            (0.025, 0.0007),
            (0.034, 0.039),
            (0.103, 0.07488),
            (0.466, 0.21698),
            (0.496, 0.229),
            (0.523, 0.503),
            (0.623, 0.67),
        ]
        top = gunnel(stations, chine, 1.014, gloss(signal))
        for s in sides:
            # Thin metal rail along the bow and around the back of the cockpit.
            for half in [top[:6], top[6:]]:
                raised = []
                for x, y, z in half:
                    x *= s
                    cyl((x, y, z + 0.149), 0.018, 0.293, steel, n=8)
                    raised.append((x, y, z + 0.297))
                tube(raised, 0.021, chrome, n=8)
            for y in [-0.397, 0.148, 0.61]:
                with at((s * 0.898, y, 0.932), rot=SIDE):
                    disk(O, 0.071, 0.069, brass, Z, n=12)
                    disk((0, 0, s * 0.033), 0.051, 0.017, pitch, Z, n=14)
            for y in [-0.643, 0.799]:
                tube(
                    [
                        (s * 0.848, y, 1.019),
                        (s * 0.966, y, 1.092),
                        (s * 0.998, y, 0.967),
                        (s * 0.997, y, 0.832),
                    ],
                    0.015,
                    stone,
                    n=7,
                )
                with at((s * 0.982, y, 0.77), rot=SIDE):
                    ring(O, 0.153, 0.049, tire, Z, n=16, k=7)
            for y, z in [(-1.293, 1.054), (1.67, 1.031)]:
                tied_bitt((0.523 * s, y, z), 0.089)
        box((0, 2.159, 1.245), (1.523, 0.096, 0.327), sea_blue, 0.028)
        for x in [-0.69, 0.69]:
            bolt((x, 2.216, 1.249), 0.022, Y, steel)
        buoy((0.362, 2.236, 1.245), Y, 0.216)
        with at((-0.34, 2.214, 1.237), rot=(0, 0, P)):
            digits(O, "325", 0.199, oyster)
        # Wheelhouse, vents, life ring and flag.
        wheelhouse((0, -0.208, 1.016), 1.326, 1.393, 1.231, oyster, sea_blue, sea_blue)
        flat_panel((0, -0.913, 1.35), 0.606, 0.303, 0.036, 0.045, sea_blue)
        digits((0, -0.938, 1.354), "325", 0.201, oyster)
        for s in sides:
            buoy((s * 0.687, -0.166, 1.338), X, 0.227)
        flat_panel((0, 0.492, 1.559), 0.519, 0.976, 0.051, 0.054, beech)
        flat_panel((0, 0.524, 1.754), 0.389, 0.423, 0.031, 0.056, sea_blue)
        flat_panel((0, 0.549, 1.761), 0.313, 0.339, 0.031, 0.053, pitch)
        disk((-0.159, 0.545, 1.504), 0.034, 0.059, brass)
        for j in range(4):
            box((0, 0.521, 1.164 + 0.062 * j), (0.367, 0.032, 0.024), walnut, 0.005)
        with at((-0.42, 0.122, 2.205)):
            lathe(
                O,
                [
                    (0.101, 0),
                    (0.123, 0.119),
                    (0.107, 0.364),
                    (0.133, 0.395),
                    (0.125, 0.421),
                    (0.08, 0.414),
                    (0.078, 0.335),
                ],
                iron,
                16,
            )
            cyl((0, 0, 0.279), 0.116, 0.069, signal, n=16)
            disk((0, 0, 0.351), 0.08, 0.017, ink, Z)
        stick((0.086, -0.13, 2.279), (0.086, -0.13, 3.356), 0.043, walnut, 0.024)
        pennant((0.086, -0.13, 3.323), 0.665, 0.301, vermilion, -0.488)
        cyl((0.086, -0.13, 2.957), 0.025, 1.087, board(beech), X, n=9)
        for s in sides:
            stick(
                (0.086 + 0.5 * s, -0.13, 2.95), (0.086, -0.13, 3.204), 0.013, stone, n=6
            )
            ell((0.086 + 0.537 * s, -0.13, 2.96), 0.036, gilt, n=7)
        with at((0, -1.412, 1.074)):
            lathe(
                O,
                [
                    (0.124, 0),
                    (0.147, 0.084),
                    (0.119, 0.113),
                    (0.089, 0.114),
                    (0.088, 0.236),
                    (0.135, 0.251),
                    (0.131, 0.281),
                ],
                gun,
                16,
            )
            for z in [0.125, 0.155, 0.185, 0.215]:
                ring((0, 0, z), 0.099, 0.018, cream, k=6)
            tube(
                [
                    (0, -0.098, 0.139),
                    (0, -0.348, 0.134),
                    (0, -0.602, 0.227),
                    (0, -0.762, 0.257),
                    (0, -0.832, 0.206),
                    (0, -0.828, 0.076),
                ],
                0.017,
                cream,
                n=7,
            )
        stick((0, -2.076, 0.819), (0, -2.166, 0.861), 0.035, brass, n=10)
        ring((0, -2.222, 0.861), 0.058, 0.014, brass, X, n=13, k=6)
        # A divided bait box, with tied floats and an empty compartment.
        case((0.31, 1.365, 1.207), (0.694, 0.822, 0.378), beech, False, False)
        box((0.295, 1.365, 1.115), (0.543, 0.687, 0.12), "F72684d", 0.033, k=2)
        for j, y in enumerate([1.117, 1.384, 1.621]):
            with at(
                (0.269 + 0.071 * sin(j * 4), y, 1.265),
                rot=(0, 0.572 + (j * 0.463), 0.143),
            ):
                ell(O, (0.116, 0.118, 0.223), [white, orange, red][j], n=11)
                cyl(O, 0.12, 0.066, midnight, n=11)
                cyl((0, 0, 0.211), 0.04, 0.079, brass, n=9)
    focus("Cradle", "Hide when the Keel marker is seated on trailer 0087.")
    note(transport={"87": dict(carrier="Load", cargo="Keel", stow=["Cradle"])})
    edit(
        "Shaped a narrow V beneath a broad lobster-boat hull for the 0087 bunk rollers. Trimmed planks to the sheer, bent two rails over it and fitted a pennant mast, tire fenders, buoy locker and removable timber bolsters"
    )


def lantern_room():
    # Octagonal pedestal, diamond fanlights and an open outer walk.
    lathe(
        O,
        [
            (0.811, 0),
            (0.833, 0.117),
            (1.154, 0.233),
            (1.206, 0.278),
            (1.204, 0.342),
            (1.159, 0.391),
        ],
        gloss("bd3a28"),
        16,
        flat=True,
    )
    lathe(
        O,
        [(0.719, 0.348), (0.708, 0.514), (0.687, 0.577), (0.636, 0.588)],
        "e3d8c8",
        16,
    )
    for i in range(16):
        a = i * T / 16
        with at(rot=(0, 0, a)):
            cyl((1.144, 0, 0.692), 0.021, 0.657, iron, n=8)
            disk((1.144, 0, 0.396), 0.044, 0.044, gun, Z, n=9)
            ell((1.144, 0, 1.021), 0.036, gun, n=8, m=5)
            for z in [0.251, 0.434]:
                bolt(((1.182 if z < 0.31 else 0.712), 0, z), 0.017, X, steel)
    for z in [0.703, 1.007]:
        ring((0, 0, z), 1.143, 0.021 if z < 1 else 0.027, iron, n=32, k=6)
    for i in range(10):
        with at(rot=(0, 0, T * (i + 0.5) / 10)):
            box((0.677, 0, 1.141), (0.054, 0.052, 1.177), iron, 0.011)
            with at(rot=(0, 0, P / 10)):
                box((0.643, 0, 1.097), (0.009, 0.418, 1.119), "T9cdde3", 0.002)
                box((0.656, 0, 1.472), (0.042, 0.442, 0.044), iron, 0.007)
                beam((0.652, -0.214, 1.466), (0.652, 0.21, 1.693), 0.021, iron, 0.004)
                beam((0.656, 0.214, 1.466), (0.656, -0.21, 1.693), 0.023, iron, 0.004)
    lathe(
        O,
        [
            (0.696, 1.652),
            (0.741, 1.698),
            (0.78, 1.731),
            (0.833, 1.744),
            (0.836, 1.814),
            (0.793, 1.825),
        ],
        iron,
        20,
    )
    lathe(
        O,
        [
            (0.798, 1.789),
            (0.781, 1.849),
            (0.638, 1.963),
            (0.467, 2.081),
            (0.238, 2.143),
            (0.181, 2.195),
        ],
        gloss(vermilion),
        28,
    )
    for i in range(12):
        with at(rot=(0, 0, i * T / 12)):
            tube(
                [
                    (0.793, 0, 1.843),
                    (0.638, 0, 1.972),
                    (0.461, 0, 2.087),
                    (0.234, 0, 2.148),
                ],
                0.014,
                "e35942",
                n=6,
            )
    lathe(
        O,
        [
            (0.241, 2.125),
            (0.222, 2.203),
            (0.123, 2.212),
            (0.11, 2.312),
            (0.188, 2.352),
            (0.193, 2.379),
            (0.063, 2.434),
            (0.024, 2.521),
        ],
        gun,
        14,
    )
    ell((0, 0, 2.525), 0.047, brass, n=10)
    # The stepped lenses ride a lantern turntable completely inside the glass.
    p = (0, 0, 1.06)
    with part("Beacon", p), at(p):
        lathe(
            O,
            [
                (0.27, -0.471),
                (0.332, -0.438),
                (0.332, -0.414),
                (0.239, -0.372),
                (0.213, -0.233),
            ],
            gun,
            20,
        )
        cyl(O, 0.159, 0.724, brass, Z, n=16)
        for i in range(3):
            with at(rot=(0, 0, T * i / 3 - 1.433)):
                with at((0.274, 0, 0.023), rot=SIDE):
                    lathe(
                        O,
                        [
                            (0.141, -0.154),
                            (0.277, -0.092),
                            (0.293, -0.024),
                            (0.298, 0.024),
                            (0.287, 0.044),
                            (0.236, 0.024),
                        ],
                        brass,
                        22,
                    )
                    disk(O, 0.255, 0.054, "Lffd157", Z, n=24)
                    for k in range(4):
                        r = 0.26 - 0.045 * k
                        lathe(
                            (0, 0, 0.032 + k * 0.023),
                            [
                                (r - 0.045, -0.028),
                                (r, -0.018),
                                (r - 0.023, 0.035),
                                (r - 0.049, 0.021),
                            ],
                            "Lffeda7",
                            24,
                            closed=True,
                        )
                    ell((0, 0, 0.101), (0.099, 0.099, 0.061), lamp, n=16)
        disk((0, 0, 0.356), 0.238, 0.086, iron, Z)
    motion("Beacon", "y")
    note(clearance=["Beacon"])
    edit(
        "Formed a ribbed red storm cap and rain hood over ten glazed bays with diamond fanlights. Stacked concentric Fresnel steps on three faces of an independently turning lantern behind the gallery railing"
    )


def fin_shape(path, c, scale=1):
    # End-on section loops follow the tangent of the fluke along X.
    with at(rot=SIDE, scale=scale):
        skin(
            [
                [(y + u * r, z + v * h, x) for u, v in circle(12)]
                for x, y, z, r, h in path
            ],
            c,
        )


def whale():
    # Mounted harbour sign, with the head sweeping up into a rounded snout.
    cerulean = "J207994"
    flank = "J3e9eb1"
    base = [
        (-2.058, 0.136, 0.164, 1.215),
        (-2.003, 0.436, 0.342, 1.218),
        (-1.782, 0.757, 0.571, 1.238),
        (-1.448, 0.887, 0.711, 1.269),
        (-0.987, 0.988, 0.821, 1.314),
        (-0.435, 1.043, 0.888, 1.301),
        (0.117, 0.996, 0.834, 1.246),
        (0.611, 0.811, 0.746, 1.189),
        (0.965, 0.619, 0.547, 1.153),
        (1.219, 0.419, 0.395, 1.163),
        (1.561, 0.231, 0.242, 1.368),
        (1.861, 0.157, 0.211, 1.787),
        (1.978, 0.224, 0.206, 1.986),
    ]

    def face(a, r, y, j):
        z = base[j][3]
        h = base[j][2]
        return (r * cos(a), y, z + h * sin(a))

    def mottling(a, r, y, j):
        if sin(a) < -0.27:
            return mix("d5f2dc", "85d6ce", max(0, -sin(a) - 0.51))
        return mix(
            "4cbed0",
            "164e79",
            max(0.04, 0.146 + 0.738 * sin(a) + 0.045 * sin(2 * y + 4 * a)),
        )

    turned(
        O,
        [(w, y) for y, w, h, z in base[::-1]],
        cerulean,
        32,
        lambda a, r, y, j: face(a, r, y, len(base) - 1 - j),
        mottling,
    )
    cast = probe()
    for s in sides:
        edge = []
        for y, w, h, z in base[:6]:
            b = 0.18 if y > -0.6 else -0.081 if y < -1.4 else 0.01
            edge.append((s * w * sqrt(1 - b * b), y, z + h * b))
        tube(
            [(0, -2.058, 1.199)] + edge,
            [0.023, 0.023, 0.027, 0.028, 0.029, 0.031, 0.024],
            midnight,
            8,
        )
        for j in range(6):
            x = (0.069 + 0.137 * j) * s
            line = []
            for k in range(20):
                y = -2.023 + 0.124 * k
                p, _ = cast((x, y, 0), Z)
                if p:
                    line.append(p)
            if len(line) > 1:
                tube(line, 0.01, "689f9d", 6)
        with at(scale=(s, 1, 1)):
            # Flippers flatten and turn out from the lower half of the body.
            fin_shape(
                [
                    (0.733, -0.07, 1.082, 0.062, 0.051),
                    (0.893, -0.148, 0.989, 0.25, 0.201),
                    (1.157, -0.01, 0.824, 0.43, 0.181),
                    (1.349, 0.17, 0.712, 0.386, 0.146),
                    (1.576, 0.559, 0.671, 0.19, 0.092),
                    (1.604, 0.711, 0.676, 0.043, 0.022),
                ],
                cerulean,
            )
            fin_shape(
                [
                    (0.041, 1.979, 2.012, 0.165, 0.133),
                    (0.222, 2.028, 2.086, 0.324, 0.173),
                    (0.582, 2.073, 2.24, 0.389, 0.157),
                    (0.934, 2.083, 2.403, 0.299, 0.112),
                    (1.188, 1.934, 2.498, 0.157, 0.072),
                    (1.271, 1.834, 2.571, 0.031, 0.014),
                ],
                cerulean,
            )
            with at((0.941, -0.931, 1.548), rot=(0, -0.187, -0.252)):
                ell(O, (0.064, 0.152, 0.144), midnight, n=14)
                ell((0.045, -0.025, 0.027), (0.029, 0.076, 0.085), pitch, n=11)
                ell((0.073, -0.04, 0.063), 0.033, white, n=9)
            for j in range(7):
                y = 0.012 + 0.157 * j
                z = 1.703 - 0.154 * sin(j * 0.85) - 0.047 * j
                p, n = cast((2.11 * s, y, z), (-s, 0, 0))
                if p is not None:
                    p.x *= s
                    ell(
                        p,
                        (0.043, 0.078, 0.038),
                        flank,
                        rot=(0, -0.156, 0.413),
                        n=8,
                        m=5,
                    )
    ell((0, 1.977, 2.004), (0.246, 0.178, 0.161), cerulean, n=15, m=9)
    # Forked spray sculpted as carved curls with no detached droplets.
    ell((0, -0.441, 2.172), (0.137, 0.101, 0.046), pitch, n=14)
    for i in range(3):
        with at((0, -0.434, 2.158), rot=(0, 0, 2.094 * i - 0.493)):
            path = bez(
                [
                    (0.012, 0, 0),
                    (0.049, 0, 0.628),
                    (0.271, 0, 0.88),
                    (0.574, 0, 0.724),
                    (0.599, 0, 0.466),
                ],
                16,
            )
            tube(path, [0.059 + 0.009 * sin(j * 0.4) for j in range(17)], "J7ddbee", 10)
            ell(path[-1], (0.081, 0.084, 0.123), "J7ddbee", (0.09, 0.106, 0), n=10)
    with at(scale=(1, 1.785, 1)):
        lathe(
            O,
            [
                (0.887, 0),
                (0.921, 0.063),
                (0.926, 0.183),
                (0.868, 0.236),
                (0.741, 0.249),
            ],
            board("825339"),
            28,
        )
        ring((0, 0, 0.216), 0.884, 0.023, brass, n=28)
        lathe(
            O,
            [
                (0.727, 0.165),
                (0.794, 0.228),
                (0.787, 0.293),
                (0.543, 0.405),
                (0.417, 0.594),
            ],
            teal,
            22,
        )
    for i in range(24):
        a = i * T / 24
        with at((0.761 * cos(a), 1.371 * sin(a), 0.297), rot=(0, 0, a)):
            ell(O, (0.096, 0.168, 0.127), "J96dddc", n=9, m=5)
            ell((0, 0.086, 0.079), (0.091, 0.122, 0.108), gloss("ebfbf4"), n=8, m=5)
    edit(
        "Swept a blue whale from a broad chin to a raised fan tail on a carved harbour plinth. Ran pale throat pleats around the rounded belly, curved the flippers astern and gave the forked spray three fluted arcs"
    )


def tower_tank():
    for x in [-0.67, 0.67]:
        for y in [-0.67, 0.67]:
            box((x, y, 0.094), (0.421, 0.424, 0.188), "978d78", 0.039)
            beam(
                (x, y, 0.141),
                (x * 0.862, y * 0.862, 1.931),
                0.154,
                board("8d5739"),
                0.02,
            )
            box((x, y, 0.265), (0.186, 0.19, 0.194), iron, 0.014)
            for s in sides:
                bolt((x, 0.778 * s, 0.277), 0.032, Y, steel) if y * s > 0 else None
    for i in range(4):
        with at(rot=(0, 0, P * i / 2)):
            beam(
                (-0.678, -0.684, 0.337),
                (0.568, -0.683, 1.656),
                (0.087, 0.093),
                beech,
                0.009,
            )
            beam(
                (0.65, -0.662, 0.386),
                (-0.579, -0.612, 1.637),
                (0.074, 0.064),
                chestnut,
                0.009,
            )
            box((0, -0.636, 1.706), (1.819, 0.201, 0.158), walnut, 0.017)
    for x in row(7, 0.31):
        box((x, 0, 1.839), (0.258, 2.133, 0.131), beech, 0.011)
    for i in range(26):
        with at(rot=(0, 0, T * i / 26)):
            box(
                (1.102, 0, 2.799),
                (0.117, 0.272, 1.801),
                board(["b76f3d", "9a552c", "c27a43", "ae6031"][i % 4]),
                0.014,
            )
    cyl((0, 0, 2.795), 1.067, 1.793, walnut, n=26)
    for z in [1.967, 2.412, 3.096, 3.62]:
        ring((0, 0, z), 1.161, 0.032, iron, n=26, k=7)
        box((0, -1.159, z), (0.213, 0.072, 0.108), iron, 0.014)
        for s in sides:
            bolt((s * 0.069, -1.203, z), 0.019, Y, brass)
    lathe(
        O,
        [(1.182, 3.648), (1.316, 3.684), (1.319, 3.743), (0.185, 4.227), (0.16, 4.312)],
        gloss("ab3929"),
        26,
        flat=True,
    )
    for i in range(13):
        with at(rot=(0, 0, T * i / 13)):
            stick((1.318, 0, 3.733), (0.152, 0, 4.237), 0.018, vermilion, n=7)
    cyl((0, 0, 4.309), 0.206, 0.182, gun, n=14)
    cyl((0, 0, 4.46), 0.286, 0.15, vermilion, n=14, r2=0.039)
    with at(rot=(0, 0, -0.681)):
        for x in [-0.231, 0.231]:
            tube(
                [
                    (x, -1.343, 0.136),
                    (x, -1.344, 3.74),
                    (x, -1.349, 3.949),
                    (x, -1.337, 4.058),
                    (x, -1.293, 4.109),
                    (x, -1.223, 4.097),
                    (x, -1.125, 3.799),
                ],
                0.027,
                gun,
                9,
            )
            for z in [2.241, 3.419]:
                cyl((x, -1.206, z), 0.032, 0.313, iron, Y, n=10)
        for i in range(13):
            cyl((0, -1.344, 0.237 + 0.291 * i), 0.026, 0.474, steel, X, n=9)
    tube(
        [
            (0.331, 0.497, 1.936),
            (0.331, 0.497, 1.133),
            (0.316, 0.471, 1.023),
            (0.224, 0.408, 0.993),
            (-0.019, -0.532, 0.974),
            (-0.063, -0.848, 0.943),
            (-0.063, -0.983, 0.907),
            (-0.063, -1.051, 0.751),
        ],
        0.069,
        gun,
        12,
    )
    disk((-0.039, -0.721, 0.955), 0.107, 0.07, copper)
    socket("Spout", (-0.063, -1.051, 0.751))
    edit(
        "Assembled a coopered timber tank under a standing-seam conical roof. Bowed the feet outward onto stone pads, clamped four hoops around the staves and bent a walk-over ladder and drain pipe beneath the eaves"
    )


def sky_dome():
    # Segment the hemisphere on planes parallel to the slot. The barrel clears
    # both rails at any compass bearing and from 18 to 70 degrees above horizontal.
    lathe(
        O,
        [
            (1.321, 0),
            (1.362, 0.058),
            (1.351, 0.141),
            (1.261, 0.186),
            (1.254, 0.646),
            (1.316, 0.704),
            (1.319, 0.756),
        ],
        "ddd1b1",
        36,
    )
    for i in range(12):
        with at(rot=(0, 0, i * T / 12)):
            with at((1.237, 0, 0.414), rot=SIDE):
                flat_panel(O, 0.397, 0.304, 0.064, 0.057, sea_blue, Z)
                flat_panel((0, 0, 0.03), 0.329, 0.24, 0.039, 0.046, midnight, Z)
                for y in [-0.069, 0, 0.069]:
                    box((0, y, 0.047), (0.307, 0.023, 0.027), gun, 0.003)
    ring((0, 0, 0.74), 1.283, 0.062, gun, n=42)
    p = (0, 0, 0.945)
    with at(p), part("Azimuth"):
        lathe(
            O,
            [
                (0.952, -0.137),
                (1.416, -0.137),
                (1.467, -0.091),
                (1.457, -0.013),
                (1.398, 0.034),
                (1.274, 0.027),
                (1.11, -0.082),
                (0.981, -0.097),
            ],
            midnight,
            40,
            closed=True,
        )
        ring((0, 0, -0.078), 1.462, 0.021, brass, n=40, k=6)
        # Two half bowls and a rear panel between them.
        R = 1.387
        C = 0.412

        def section(x, r, t):
            y = sqrt(r * r - x * x)
            return x, -y * cos(t), y * sin(t)

        for s in sides:
            with at(scale=(s, 1, 1)):
                grid = [
                    [section(x, R, j * P / 30) for j in range(31)]
                    for x in [
                        C,
                        0.529,
                        0.811,
                        1.017,
                        1.187,
                        1.294,
                        1.355,
                        1.382,
                        1.38699,
                    ]
                ]
                surface(grid, "9bc5ca", reverse=True, back="495e6d", thickness=0.015)
                for x in [C, 0.976, 1.284]:
                    tube(
                        [section(x, R, j * P / 30) for j in range(31)],
                        0.032 if x > C else 0.052,
                        steel,
                        n=7,
                    )
                for t in [0.16, 0.535, 1.474, 2.187, 2.861]:
                    q = section(C + 0.032, R + 0.035, t)
                    ell(q, 0.039, brass, n=7)
                box((0.31, 0, 0.053), (0.058, 0.137, 0.236), gun, 0.017)
                lathe(
                    (0.315, 0, 0.284),
                    [(0.056, -0.04), (0.128, -0.04), (0.128, 0.04), (0.056, 0.04)],
                    gun,
                    14,
                    X,
                    closed=True,
                )
        surface(
            [
                [
                    section(x, R, P * 0.617 + j * P * 0.383 / 13)
                    for x in [-C, -0.24, 0, 0.24, C]
                ]
                for j in range(14)
            ],
            "5f8ca5",
            back=gun,
            thickness=0.019,
        )
        for j in range(14):
            tube(
                [
                    section(x, R + 0.005, P * 0.617 + j * P * 0.383 / 13)
                    for x in [-C, -0.24, 0, 0.24, C]
                ],
                0.021,
                steel,
                n=6,
            )
        disk((0, 0, -0.069), 0.658, 0.111, midnight, Z, n=28)
        # Yoke bearings are bored on both sides for a free elevation spindle.
        for s in sides:
            lathe(
                (s * 0.344, 0, 0.284),
                [(0.057, -0.051), (0.102, -0.051), (0.1, 0.051), (0.057, 0.051)],
                brass,
                16,
                X,
                closed=True,
            )
        with part("Elevation", (0, 0, 0.284)), at((0, 0, 0.284), rot=(-0.716, 0, 0)):
            cyl(O, 0.039, 0.71, steel, X, n=12)
            lathe(
                O,
                [
                    (0.138, -0.181),
                    (0.222, -0.103),
                    (0.232, 0.124),
                    (0.211, 0.216),
                    (0.211, 1.172),
                    (0.247, 1.192),
                    (0.252, 1.552),
                    (0.196, 1.566),
                    (0.181, 1.473),
                ],
                "2c5473",
                24,
                F,
            )
            for y, r in [
                (0.073, 0.224),
                (-0.074, 0.234),
                (-0.357, 0.214),
                (-1.221, 0.253),
                (-1.532, 0.255),
            ]:
                ring((0, y, 0), r, 0.019, brass, Y, n=24, k=6)
            disk((0, -1.486, 0), 0.183, 0.04, midnight, n=24)
            ell((0, -1.508, 0), (0.181, 0.036, 0.18), gloss("226987"), n=18)
            ell((0.077, -1.532, 0.057), (0.051, 0.014, 0.027), ice, (0, 0.46, 0), n=8)
        motion("Elevation", "x", [-29, 23])
    motion("Azimuth", "y")
    note(clearance=["Azimuth", "Elevation"])
    edit(
        "Split the observatory shell into two real hemispherical wings with a ribbed shutter behind the slot. Set a glazed brass objective in a barrel on independent altitude and azimuth bearings"
    )
