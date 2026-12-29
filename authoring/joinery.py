"""Cabinetmaking, upholstery, musical instruments and household cargo."""

from forms import *

rosewood = board("884133")
walnut = board("5f342b")
beech = board("d49b59")
chestnut = board("9d5431")
mahogany = board("6b332a")
lacquer = gloss("2a2030")
ivories = "ffefd3"
satinbrass = "Meab55e"


def bead(p, w, h, c, r=0.008, corner=0.014):
    gasket(p, w, h, corner, r, c, n=3, k=6)


def piano_keys(p, c):
    # 52 white and 36 raised black keys, A0 through C8.
    with at(p):
        box((0, -0.119, -0.062), (1.478, 0.298, 0.087), c, 0.018)
        box((0, -0.112, 0.014), (1.354, 0.234, 0.079), ink, 0.01)
        box((0, -0.008, 0.052), (1.36, 0.041, 0.057), wine, 0.007)
        for s in sides:
            box((s * 0.709, -0.113, 0.012), (0.093, 0.273, 0.101), c, 0.018, k=2)
            box((s * 0.704, -0.243, 0.021), (0.096, 0.012, 0.015), satinbrass, 0.003)
        for j, x in enumerate(row(52, 0.0253)):
            box((x, -0.131, 0.031), (0.0243, 0.223, 0.048), ivories, 0.002)
            if (j + 5) % 7 in (0, 1, 3, 4, 5) and j != 51:
                box(
                    (x + 0.01266, -0.079, 0.074), (0.0147, 0.136, 0.041), lacquer, 0.002
                )
        box((0, -0.261, -0.048), (1.427, 0.013, 0.01), brass, 0.003)


def pedals(p, c, lyre=False):
    with at(p):
        box((0, 0, 0.097), (0.314, 0.171, 0.115), c, 0.023)
        if lyre:
            box((0, 0, 0.656), (0.388, 0.193, 0.081), c, 0.022)
            for s in sides:
                turned(
                    (s * 0.132, 0.02, 0.126),
                    [
                        (0.038, 0),
                        (0.038, 0.084),
                        (0.026, 0.124),
                        (0.029, 0.397),
                        (0.047, 0.432),
                        (0.04, 0.512),
                    ],
                    c,
                    14,
                )
                ring((s * 0.132, 0.02, 0.235), 0.034, 0.008, brass, n=14, k=5)
                stick(
                    (s * 0.112, 0.058, 0.121), (s * 0.215, 0.446, 0.696), 0.011, brass
                )
        for x in row(3, 0.089):
            if lyre:
                stick((x, 0.018, 0.139), (x, 0.018, 0.647), 0.009, satinbrass, n=8)
            beam((x, -0.052, 0.11), (x, -0.189, 0.072), (0.024, 0.025), brass, 0.004)
            ell(
                (x, -0.197, 0.074),
                (0.03, 0.059, 0.015),
                satinbrass,
                rot=(0.127, 0, 0),
                n=12,
                m=6,
            )


def harp_inset(p, r):
    with at(p, scale=r):
        ring(O, 0.911, 0.061, brass, F, n=24, k=5)
        for s in sides:
            curl(
                [
                    (0, 0, -0.564),
                    (s * 0.798, 0, -0.451),
                    (s * 0.241, 0, 0.326),
                    (s * 0.557, 0, 0.552),
                ],
                0.073,
                satinbrass,
                8,
                6,
            )
        for x in (-0.17, 0, 0.17):
            stick((x, 0.022, -0.405), (x, 0.022, 0.264), 0.032, gilt, n=5)
        box((0, 0, 0.289), (0.881, 0.141, 0.104), brass)
        box((0, 0, -0.552), (0.679, 0.116, 0.104), brass)


def concert():
    c = lacquer
    shoulder = [
        (0.787, -0.341, 0),
        (0.776, 0.45, 0),
        (0.18, 0.258, 0),
        (0.012, 0.671, 0),
    ]
    tip = [
        (0.012, 0.671, 0),
        (-0.119, 1.181, 0),
        (-0.185, 1.233, 0),
        (-0.443, 1.233, 0),
    ]
    back = [
        (-0.443, 1.233, 0),
        (-0.735, 1.233, 0),
        (-0.787, 1.112, 0),
        (-0.787, 0.942, 0),
    ]
    outer = [(-0.787, -0.696), (0.787, -0.696)]
    for i, line in enumerate((shoulder, tip, back)):
        outer.extend((v[0], v[1]) for v in bez(line, 15)[int(i != 0) :])

    def scaleout(s):
        # Offset the tangent lines instead of scaling the indented waist.
        result = []
        for j, pt in enumerate(outer):
            v = V(pt)
            a = (v - V(outer[j - 1])).normalized()
            b = (V(outer[(j + 1) % len(outer)]) - v).normalized()
            tangent = (a + b) / (1 + a.dot(b))
            normal = V((-tangent.y, tangent.x))
            result.append(tuple(v + normal * ((1 - s) * 0.756)))
        return result

    poly(outer, 0.718, 0.095, c)
    poly(scaleout(0.967), 0.786, 0.075, board("af6132"))
    cutout0 = scaleout(0.926)
    with at((0, 0, 0.87)):
        cutout(outer, [cutout0], 0.298, c)
    for z, r, sw in [
        (0.709, 0.014, brass),
        (0.742, 0.013, c),
        (1.006, 0.011, satinbrass),
    ]:
        tube([(x, y, z) for x, y in outer], r, sw, n=6, loop=True)
    for j, x in enumerate(row(41, 0.0323)):
        # Bass strings reach the tail, treble returns under the curved shoulder.
        y = 0.036 + 0.963 / (1 + exp(12 * (x + 0.131))) - 0.191 * x
        stick(
            (x, -0.582, 0.879),
            (x * 0.899 - 0.083, y, 0.874),
            0.0049 if j < 12 else 0.0032,
            copper if j < 12 else gilt,
            n=6,
        )
        cyl((x, -0.58, 0.857), 0.009, 0.064, chrome, n=6)
    box((0, -0.574, 0.832), (1.407, 0.116, 0.044), brass)
    for p, q in [
        ((-0.672, -0.539, 0.883), (-0.617, 0.973, 0.883)),
        ((-0.173, -0.555, 0.885), (-0.369, 1.118, 0.885)),
        ((0.357, -0.55, 0.883), (-0.102, 0.488, 0.883)),
        ((0.677, -0.58, 0.883), (0.648, -0.027, 0.883)),
    ]:
        beam(p, q, (0.048, 0.063), satinbrass, 0.01)
        for pt in [p, q]:
            cyl(pt, 0.047, 0.075, brass, n=12)
    tube([(x, y, 0.852) for x, y in scaleout(0.897)], 0.034, brass, 8, True)
    for x, y in [(-0.667, -0.639), (0.667, -0.639), (-0.397, 1.025)]:
        with at((x, y, 0)):
            cyl((0, 0, 0.045), 0.045, 0.067, brass, X, n=14)
            for s in sides:
                box((s * 0.039, 0, 0.074), (0.014, 0.067, 0.086), brass)
            turned(
                O,
                [
                    (0.054, 0.093),
                    (0.057, 0.12),
                    (0.051, 0.164),
                    (0.084, 0.547),
                    (0.099, 0.591),
                    (0.109, 0.659),
                    (0.108, 0.71),
                ],
                c,
                14,
            )
            for z, r in [(0.133, 0.055), (0.555, 0.087), (0.642, 0.109)]:
                ring((0, 0, z), r, 0.008, brass, n=14, k=5)
    pedals((0, -0.524, 0), c, True)
    with at((0, -0.677, 0)):
        box((0, -0.089, 0.749), (1.568, 0.218, 0.183), c, 0.018)
        piano_keys((0, -0.171, 0.742), c)
        box((0, -0.136, 0.922), (1.405, 0.105, 0.177), c, 0.019)
        box((0, -0.178, 0.875), (1.391, 0.021, 0.013), satinbrass, 0.003)
        harp_inset((0, -0.19, 0.942), 0.052)
        for s in sides:
            box((s * 0.73, -0.048, 0.892), (0.106, 0.188, 0.235), c, 0.02)
    hinge = (-0.792, 0, 1.033)
    angle = -0.493
    with part("Lid", hinge), at(hinge, (0, angle, 0)), at((0.792, 0, 0)):
        poly(outer, 0.037, 0.068, c)
        poly(scaleout(0.974), 0.003, 0.014, board("58342e"))
        tube([(x, y, 0.024) for x, y in outer], 0.009, brass, n=6, loop=True)
        box((-0.097, -0.449, -0.018), (0.128, 0.058, 0.052), brass, 0.01)
        socket("StayPin", (-0.097, -0.449, -0.044))
    motion("Lid", "z", [-degrees(0.493), 1.7])
    for y in (-0.491, 0.232, 0.798):
        cyl((-0.79, y, 1.022), 0.013, 0.131, brass, Y, n=10)
        box((-0.791, y, 0.984), (0.015, 0.094, 0.056), brass, 0.003)
    a = V((0.694, -0.449, 0.965))
    b = V(hinge) + Matrix.Rotation(angle, 3, "Y") @ V((0.695, -0.449, -0.044))
    box((0.705, -0.449, 0.961), (0.072, 0.052, 0.068), c, 0.009)
    with part("StayTube", a):
        stick(a, a.lerp(b, 0.605), 0.018, brass, n=12)
        stick(a.lerp(b, 0.556), a.lerp(b, 0.627), 0.021, ink, n=12)
        disk(a, 0.026, 0.07, brass)
    with part("StayRod", b):
        stick(b, b.lerp(a, 0.567), 0.01, steel, n=10)
        disk(b, 0.019, 0.069, brass)
    note(
        rams=[
            dict(
                body="StayTube",
                rod="StayRod",
                end="StayPin",
                min_length=0.703,
                max_length=1.071,
            )
        ],
        clearance=["Lid"],
        presentation_yaw=180,
    )
    edit(
        "Bent a continuous grand rim around a fan of bass and treble strings. Built a full 88-key manual, lyre pedals and brass castors. The lid folds shut on the spine with a two-piece telescoping stay"
    )


def upright():
    c = mahogany
    box((0, 0.106, 0.663), (1.393, 0.418, 1.225), c, 0.026)
    for z in (0.123, 0.516, 0.673, 1.199):
        box((0, 0.327, z), (1.463, 0.067, 0.07), chestnut, 0.005)
    for x in row(5, 0.329):
        box((x, 0.326, 0.663), (0.078, 0.09, 1.173), walnut, 0.011)
    for z in (0.461, 0.778):
        box((0, -0.113, z), (1.41, 0.117, 0.053), walnut, 0.007)
    for s in sides:
        x = s * 0.69
        box((x, 0.076, 0.659), (0.081, 0.531, 1.222), c, 0.015)
        box((x, -0.038, 0.102), (0.133, 0.832, 0.139), c, 0.021)
        with at((x, -0.35, 0)):
            for y in (0, 0.599):
                cyl((0, y, 0.034), 0.034, 0.061, brass, X, n=12)
            turned(
                O,
                [
                    (0.049, 0.146),
                    (0.066, 0.193),
                    (0.051, 0.242),
                    (0.037, 0.273),
                    (0.049, 0.375),
                    (0.062, 0.428),
                    (0.043, 0.462),
                    (0.041, 0.584),
                    (0.065, 0.603),
                    (0.067, 0.663),
                ],
                c,
                16,
            )
            for r, z in [(0.061, 0.181), (0.061, 0.427), (0.057, 0.604)]:
                ring((0, 0, z), r, 0.007, brass, n=16, k=5)
        with at((s * 0.465, -0.11, 1.021)):
            box(O, (0.347, 0.032, 0.306), rosewood, 0.009)
            bead((0, -0.02, 0), 0.311, 0.263, walnut, 0.015, 0.043)
            bead((0, -0.02, 0), 0.263, 0.205, brass, 0.005, 0.031)
            harp_inset((0, -0.023, 0), 0.08)
    pedals((0, -0.108, 0), c)
    piano_keys((0, -0.208, 0.735), c)
    box((0, -0.131, 0.721), (1.403, 0.194, 0.161), c, 0.011)
    box((0, 0.091, 1.272), (1.55, 0.551, 0.087), walnut, 0.021)
    box((0, 0.086, 1.224), (1.494, 0.519, 0.024), chestnut, 0.011)
    for x in row(2, 0.631):
        bead((x, -0.115, 0.366), 0.577, 0.347, chestnut, 0.02, 0.044)
    with at((0, -0.158, 1.007), (-0.241, 0, 0)):
        box(O, (0.601, 0.067, 0.302), chestnut, 0.017)
        box((0, -0.075, -0.137), (0.631, 0.144, 0.043), walnut, 0.012)
        for s in sides:
            with at((s * 0.129, -0.051, -0.011), rot=(0, 0, -s * 0.081)):
                box(O, (0.26, 0.044, 0.232), ivories, 0.007)
                box((0, 0.009, 0), (0.267, 0.038, 0.242), "394c67", 0.004)
                for j in range(6):
                    box(
                        (0, -0.024, 0.071 - 0.024 * j),
                        (0.187 if j != 5 else 0.101, 0.005, 0.004),
                        stone,
                        0.001,
                    )
    note(presentation_yaw=180)
    edit(
        "Fitted a walnut upright with a full keyboard, fluted front columns, paired lyre inlays, pedal rail and book ledge. Exposed the braced soundboard on the rear face"
    )


def plinth(p, w, d, h, c, reverse=False):
    # A shadow line separates the bead from the heavier ogee.
    with at(p, rot=(0, P if reverse else 0, 0)):
        press(
            O,
            [
                (h * (z - 0.5), w - b * h, d - b * h, min(0.039, 0.27 * h))
                for z, b in [
                    (0, 0.11),
                    (0.081, 0),
                    (0.346, 0.007),
                    (0.417, 0.061),
                    (0.511, 0.325),
                    (0.769, 0.576),
                    (0.79, 0.577),
                    (0.839, 0.382),
                    (0.947, 0.392),
                    (1, 0.499),
                ]
            ],
            c,
            n=3,
        )


def bun_foot(p, r, h, c):
    with at(p, scale=(r, r, h)):
        turned(
            O,
            [
                (0.64, 0),
                (0.693, 0.093),
                (0.594, 0.163),
                (0.867, 0.254),
                (0.978, 0.377),
                (0.97, 0.573),
                (0.874, 0.696),
                (0.587, 0.778),
                (0.671, 0.821),
                (0.782, 0.859),
                (0.782, 1.01),
            ],
            c,
            n=14,
        )


def inset_panel(p, w, h, c, field=None, arch=0, b=0.049):
    # Raised field with an integral framed molding. Local front faces -Y.
    flat_panel(p, w, h, b, min(w * 0.051, 0.018), c)
    with at(p, rot=(P / 2, 0, 0)):

        def shape(inset):
            coords = []
            for x, z in rim(w - 2 * inset, h - 2 * inset, 0.016 + inset * 0.12, 3):
                coords.append(
                    (x, z - arch * ((x / (0.5 * w - inset)) ** 2) if z > 0 else z)
                )
            if arch:
                # Replace the straight upper edge with the center crown.
                left = coords[3]
                right = coords[4]
                for j in range(9, 0, -1):
                    x = left[0] + (right[0] - left[0]) * j / 10
                    coords.insert(
                        4, (x, h * 0.5 - inset - arch * ((x / (0.5 * w - inset)) ** 2))
                    )
            return coords

        s = min(w, h) * 0.10
        rings = [
            [(x, z, d * b) for x, z in shape(s * inset)]
            for d, inset in (
                (0.49, 0.74),
                (0.614, 0.74),
                (0.802, 0.89),
                (0.851, 1.093),
                (0.643, 1.265),
                (0.606, 1.677),
                (0.912, 1.966),
            )
        ]
        skin(rings, c, cap=False)
        mesh(rings[-1], [tuple(range(len(rings[-1])))], field or c)


def timber_back(p, w, h, c, count=6, t=0.042):
    with at(p):
        for j, x in enumerate(row(count, w / count)):
            box(
                (x, 0, 0),
                (w / count - 0.001, t, h),
                board(tone(c, 0.954 + 0.075 * sin(5.5 * j))),
                0.006,
            )
        for s in sides:
            box((s * (w / 2 - 0.049), 0.029, 0), (0.084, 0.036, h), c, 0.007)
            box((0, 0.031, s * (h / 2 - 0.083)), (w - 0.17, 0.039, 0.083), c, 0.006)
            for x in row(3, w * 0.336):
                disk((x, 0.051, s * (h / 2 - 0.083)), 0.009, 0.006, iron, Y, n=7)


def armoire():
    oak_dark = board("88412b")
    oak_light = board("b66436")
    for s in sides:
        for t in sides:
            bun_foot((0.592 * s, 0.311 * t, 0), 0.089, 0.157, oak_dark)
        box((0.664 * s, 0.039, 1.112), (0.089, 0.764, 1.785), oak_dark, 0.01)
        with at((0.706 * s, 0.026, 1.113), rot=(0, 0, P * 0.5 * s)):
            inset_panel(O, 0.625, 1.546, oak_dark, board("955438"), b=0.021)
    timber_back((0, 0.381, 1.102), 1.277, 1.77, board("975739"))
    plinth((0, 0, 0.199), 1.482, 0.934, 0.137, oak_dark)
    plinth((0, 0, 2.05), 1.531, 0.967, 0.157, oak_dark, True)
    # Rail, shelves and two curved wooden hangers inside the working doors.
    for z in (0.308, 1.762):
        box((0, 0.019, z), (1.28, 0.647, 0.048), oak_light, 0.009)
    cyl((0, 0.013, 1.624), 0.028, 1.293, brass, X, n=12)
    for x in [0.222, 0.309, -0.311]:
        with at((x, 0.015, 1.391), rot=(0, 0, 0.088 * cos(x * 7))):
            with at((0, 0, 0.232), SIDE):
                arc(O, 0.034, 0.0065, brass, -0.291, 3.58, Z, k=6)
            stick((0, 0, 0.117), (0, -0.031, 0.218), 0.006, brass, n=6)
            strip(
                [
                    (0, -0.261, 0.009),
                    (0, -0.249, 0.029),
                    (0, -0.074, 0.119),
                    (0, 0, 0.127),
                    (0, 0.074, 0.119),
                    (0, 0.249, 0.029),
                    (0, 0.261, 0.009),
                ],
                0.031,
                0.025,
                beech,
            )
            cyl((0, 0, 0.017), 0.013, 0.509, beech, Y, n=8)
    for s, key in [(-1, "Door_L"), (1, "Door_R")]:
        for z in (1.118 - 0.662, 1.118 + 0.638):
            box((s * 0.686, -0.371, z - 0.101), (0.034, 0.103, 0.031), brass, 0.005)
            cyl((s * 0.672, -0.426, z - 0.100), 0.012, 0.04, brass, n=12)
        with part(key, (s * 0.662, -0.424, 1.117)):
            with at((s * 0.331, -0.393, 1.118)):
                box(O, (0.646, 0.061, 1.677), oak_light, 0.012)
                for h, z, arch in [(1.105, 0.247, 0.103), (0.411, -0.526, 0)]:
                    inset_panel(
                        (0, -0.034, z), 0.554, h, oak_light, oak_dark, arch, 0.024
                    )
                for z in (-0.662, 0.638):
                    cyl((s * 0.33, -0.037, z), 0.018, 0.157, brass, n=12)
                x = -0.243 * s
                flat_panel((x, -0.06, -0.031), 0.061, 0.211, 0.036, 0.028, brass)
                disk((x, -0.089, 0.011), 0.023, 0.05, brass)
                ell((x, -0.127, 0.011), (0.038, 0.026, 0.038), satinbrass)
                disk((x, -0.079, -0.075), 0.013, 0.006, choc, n=10)
                box((x, -0.08, -0.092), (0.012, 0.004, 0.022), choc)
        motion(key, "y", [-101, 0] if s < 0 else [0, 101])
    note(clearance=["Door_L", "Door_R"], presentation_yaw=180)
    edit(
        "Joined raised arched door panels to an oak case with bun feet and a plank back. Both doors swing clear to reveal a rail, shaped hangers and a high shelf"
    )


def drawer(p, w, d, h, c, face, pull=brass, flat=False):
    with at(p):
        flat_panel((0, -0.018, 0), w, h, 0.04, 0.011, c)
        if not flat:
            inset_panel((0, -0.039, 0), w - 0.056, h - 0.041, face, b=0.013)
        box((0, d * 0.5, -0.5 * h + 0.027), (w - 0.032, d, 0.021), beech, 0.003)
        for s in sides:
            box(
                (s * (w * 0.5 - 0.026), d * 0.5, -0.013),
                (0.022, d, h - 0.059),
                beech,
                0.004,
            )
            box((s * 0.071, -0.064, 0), (0.026, 0.066, 0.042), pull, 0.01)
        box((0, d - 0.01, -0.013), (w - 0.063, 0.021, h - 0.059), beech, 0.003)
        # Scooped shell with visible opening below the front pull.
        with at((0, -0.062, -0.007)):
            with at(rot=(0, 0, pi)):
                rows = []
                for t in (0, 0.44, 0.86, 1.19, 1.48, 1.561):
                    rows.append(
                        [
                            (
                                0.093 * cos(a) * cos(t),
                                0.053 * sin(a) * cos(t),
                                0.046 * sin(t),
                            )
                            for a in [P * j / 12 for j in range(13)]
                        ]
                    )
                surface(rows, pull, back=brass)
                tube(rows[0], 0.006, pull, n=5)


def longcase():
    duck = "558a9c"
    pale = "a4d8d6"
    edge = "315763"
    for s in sides:
        for t in sides:
            bun_foot((s * 0.727, t * 0.274, 0), 0.082, 0.133, edge)
        box((s * 0.809, 0.012, 0.524), (0.058, 0.679, 0.711), duck, 0.008)
        with at((0.836 * s, 0.016, 0.525), rot=(0, 0, P * 0.5 * s)):
            inset_panel(O, 0.567, 0.628, duck, "6fa1a8", b=0.019)
    box((0, -0.01, 0.524), (0.03, 0.633, 0.712), duck, 0.005)
    timber_back((0, 0.322, 0.529), 1.596, 0.719, board("a76945"), 9)
    plinth((0, -0.013, 0.157), 1.755, 0.811, 0.093, edge)
    plinth((0, -0.022, 0.892), 1.758, 0.846, 0.086, duck, True)
    flat_panel((0, -0.022, 0.953), 1.768, 0.856, 0.044, 0.035, beech, Z)
    for j in range(2):
        box((0, -0.019, 0.417 + j * 0.218), (1.613, 0.609, 0.018), duck, 0.004)
    for s, suffix in [(-1, "A"), (1, "B")]:
        for j in range(3):
            k = "Drawer_" + str(j) + suffix
            p = (0.397 * s, -0.338, 0.308 + 0.218 * j)
            for t in sides:
                box(
                    (p[0] + 0.301 * t, 0.001, p[2] - 0.09475),
                    (0.042, 0.578, 0.0285),
                    beech,
                    0.004,
                )
            with part(k, p):
                drawer(p, 0.748, 0.591, 0.192, duck, pale, satinbrass)
            motion(k, "z", [0, 0.42], "slide")
    note(clearance=list(source.model.info["motion"]), presentation_yaw=180)
    edit(
        "Closed the exposed drawer backs with a boarded rear panel. Cut six empty trays with scooped brass pulls, an oak cap, separators and independent 42 cm slides"
    )


def pendulum_clock():
    c = walnut
    for s in sides:
        for t in sides:
            bun_foot((s * 0.23, t * 0.169, 0), 0.068, 0.092, c)
    plinth((0, 0, 0.132), 0.692, 0.553, 0.114, c)
    box((0, 0, 0.301), (0.575, 0.42, 0.267), mahogany, 0.017)
    inset_panel((0, -0.205, 0.303), 0.512, 0.207, c, rosewood, b=0.027)
    plinth((0, 0, 0.455), 0.631, 0.489, 0.096, c, True)
    box((0, 0.174, 1.015), (0.43, 0.068, 1.123), c, 0.009)
    for s in sides:
        box((s * 0.207, 0.019, 1.027), (0.052, 0.377, 1.085), mahogany, 0.011)
        with at((s * 0.21, -0.164, 0.488)):
            turned(
                O,
                [
                    (0.038, 0),
                    (0.04, 0.126),
                    (0.029, 0.142),
                    (0.031, 0.857),
                    (0.041, 0.879),
                    (0.041, 1.044),
                ],
                c,
                n=14,
            )
            for z in [0.099, 0.132, 0.883, 0.923]:
                ring((0, 0, z), 0.039, 0.006, brass, n=14, k=5)
    flat_panel((0, -0.157, 1.01), 0.402, 1.023, 0.012, 0.022, "T94d5d8")
    bead((0, -0.17, 1.01), 0.349, 1.008, brass, 0.008, 0.036)
    for s in sides:
        z = 0.958 + 0.115 * s
        cyl((0.119 * s, 0.069, (1.551 + z) * 0.5), 0.004, 1.551 - z, brass, n=6)
        cyl((0.119 * s, 0.069, z), 0.041, 0.249, brass, b=0.015, n=14)
    with part("Pendulum", (0, -0.074, 1.496)):
        cyl((0, -0.074, 1.107), 0.012, 0.782, satinbrass, n=10)
        disk((0, -0.075, 0.719), 0.101, 0.064, brass, b=0.016, n=26)
        disk((0, -0.114, 0.719), 0.079, 0.021, satinbrass, n=22)
        disk((0, -0.126, 0.719), 0.056, 0.009, brass, n=22)
        ell((0, -0.128, 0.719), (0.026, 0.012, 0.026), gilt)
    motion("Pendulum", "z", [-5.25, 5.25])
    plinth((0, 0, 1.56), 0.671, 0.527, 0.117, c)
    box((0, 0, 1.84), (0.586, 0.434, 0.534), rosewood, 0.026)
    for s in sides:
        box((s * 0.272, -0.197, 1.851), (0.057, 0.104, 0.52), c, 0.01)
    plinth((0, 0, 2.111), 0.671, 0.51, 0.099, c, True)
    # Broken arch pediment and turned finials.
    for s in sides:
        with at((0, -0.19, 2.139), scale=(s, 1, 1)):
            curl(
                [
                    (0.307, 0, 0),
                    (0.205, 0, 0.036),
                    (0.126, 0, 0.223),
                    (0.03, 0, 0.116),
                    (0.119, 0, 0.079),
                ],
                0.035,
                c,
                12,
            )
            disk((0.111, 0, 0.086), 0.024, 0.076, brass, n=12)
        with at((s * 0.26, -0.133, 2.133)):
            turned(
                O,
                [
                    (0.025, 0),
                    (0.032, 0.031),
                    (0.021, 0.07),
                    (0.029, 0.102),
                    (0.012, 0.127),
                ],
                brass,
                12,
            )
    with at((0, -0.238, 1.856)):
        disk(O, 0.252, 0.082, c, n=40)
        ring((0, -0.045, 0), 0.232, 0.021, brass, F, n=38)
        disk((0, -0.046, 0), 0.229, 0.024, ivories, n=40)
        ring((0, -0.059, 0), 0.171, 0.004, "865433", F, n=36, k=5)
        for i in range(60):
            with at(rot=(0, i * T / 60, 0)):
                big = i % 5 == 0
                box(
                    (0, -0.061, 0.201),
                    (0.015 if big else 0.006, 0.006, 0.038 if big else 0.012),
                    choc,
                    0.002,
                )
        for key, r, y, a in [
            ("Hour", 0.122, -0.07, -0.946),
            ("Minute", 0.171, -0.082, 1.14),
        ]:
            with part(key, (0, y, 0)), at(rot=(0, a, 0)):
                lathe(
                    (0, y, 0),
                    [(0.017, -0.005), (0.017, 0.005), (0.008, 0.005), (0.008, -0.005)],
                    ink,
                    14,
                    Y,
                    closed=True,
                )
                box((0, y, 0.5 * r + 0.006), (0.014, 0.008, r - 0.013), ink, 0.002)
                ell((0, y, 0.7 * r), (0.018, 0.006, 0.041), ink, n=8, m=5)
            motion(key, "z")
        disk((0, -0.074, 0), 0.006, 0.044, brass, n=14)
        disk((0, -0.097, 0), 0.018, 0.016, brass, n=14)
    note(clearance=["Pendulum", "Hour", "Minute"], presentation_yaw=180)
    edit(
        "Built a split-scroll longcase with a glazed waist, suspended weights and a stepped brass bob. The hour and minute hands turn independently on a dial with sixty ticks"
    )


def cloth(c):
    return "F" + c[-6:]


def cushion(
    p,
    w,
    d,
    h,
    c,
    rot=None,
    piping=None,
    tufts=None,
    thick=0.012,
    edge=0.22,
    grid=(12, 12),
    pattern=None,
):
    """Stitched shell with a domed face. Optional pairs of normalized button positions."""
    c = cloth(c)
    with at(p, rot):
        nx, ny = grid
        ru = min(w, d) * 0.076
        span = min(0.124, 0.058 * max(w, d))

        def face(u, v, front):
            dx, dy = abs(u), abs(v)
            # Squeeze just the corners, leaving a softer crown and gently slack edge.
            x = (w * 0.5 - ru * dy**7) * u
            y = (d * 0.5 - ru * dx**7) * v
            z = 1 - 0.192 * (dx**2 + dy**2) - edge * (dx**9 + dy**9)
            if tufts:
                for k, t in tufts:
                    r2 = ((u - k) * w) ** 2 + ((v - t) * d) ** 2
                    z -= 0.365 * exp(-r2 / (3.38 * span**2))
            return x, y, h * z * (0.5 if front else -0.5)

        def sew(front):
            rows = [
                [face(2 * i / nx - 1, 2 * j / ny - 1, front) for i in range(nx + 1)]
                for j in range(ny + 1)
            ]
            if front and pattern:
                for j in range(ny):
                    for i in range(nx):
                        mesh(
                            [
                                rows[j][i],
                                rows[j][i + 1],
                                rows[j + 1][i + 1],
                                rows[j + 1][i],
                            ],
                            [(0, 1, 2, 3)],
                            cloth(pattern(i, j)),
                        )
            else:
                surface(rows, c, reverse=not front)
            pts = (
                rows[0][:-1]
                + [a[-1] for a in rows[:-1]]
                + rows[-1][:0:-1]
                + [a[0] for a in rows[:0:-1]]
            )
            return pts

        upper = sew(True)
        lower = sew(False)
        middle = [(x * 1.036, y * 1.037, 0) for x, y, z in upper]
        skin(
            [
                lower,
                [(x * 1.027, y * 1.027, z * 0.739) for x, y, z in lower],
                middle,
                [(x * 1.026, y * 1.026, z * 0.741) for x, y, z in upper],
                upper,
            ],
            c,
            cap=False,
        )
        if piping:
            tube(middle, thick, cloth(piping), n=6, loop=True)
        if tufts:
            for u, v in tufts:
                a, b, z = face(u, v, True)
                r = min(0.025, min(w, d) * 0.036)
                ell((a, b, z + h * 0.055), (r, r, r * 0.744), tone(c, 0.674), n=9, m=6)


def upholstery(sofa):
    body = "23717a" if sofa else "bb4839"
    c = cloth(body)
    linen = "5fadb1" if sofa else "ffad72"
    cloth1 = cloth(linen)
    count = 3 if sofa else 1
    span = 0.586 if sofa else 0.689
    w = count * span + 0.409
    # Tapered feet tilt away from the frame.
    for s in sides:
        for t in sides:
            a = (s * (0.5 * w - 0.143), t * 0.408, 0.015)
            b = (s * (0.5 * w - 0.181), t * 0.373, 0.259)
            stick(a, b, 0.045, walnut, 0.063, n=10, bev=0.008)
            cyl((a[0], a[1], 0.028), 0.044, 0.056, brass, b=0.007, n=12)
    press(
        (0, 0, 0.209),
        [
            (-0.044, w - 0.146, 0.882, 0.094),
            (-0.036, w - 0.079, 0.923, 0.098),
            (0.033, w - 0.061, 0.952, 0.094),
        ],
        walnut,
    )
    press(
        O,
        [
            (0.221, w - 0.096, 0.927, 0.096),
            (0.247, w, 0.998, 0.103),
            (0.368, w, 1, 0.097),
            (0.426, w - 0.055, 0.934, 0.104),
        ],
        c,
    )
    gasket((0, 0, 0.28), w, 1, 0.101, 0.008, cloth1, Z, k=5)
    flat_panel((0, -0.507, 0.298), 0.132, 0.043, 0.012, 0.011, board("a87238"))
    for x in (-0.048, 0.048):
        disk((x, -0.515, 0.298), 0.007, 0.004, brass, n=8)
    # One continuous rear panel covers the gap under the loose cushions.
    backheight = 0.979 if sofa else 1.178
    press(
        O,
        [
            (0.328, w - 0.049, 0.227, 0.072, 0.384),
            (0.623, w - 0.063, 0.213, 0.069, 0.406),
            (backheight - 0.036, w - 0.139, 0.177, 0.073, 0.478),
            (backheight, w - 0.195, 0.132, 0.054, 0.487),
        ],
        c,
    )
    rear = probe()
    path = []
    for x, q in rim(w - 0.248, backheight - 0.449, 0.079, 6):
        pos, normal = rear((x, 0.911, (0.682 if sofa else 0.763) + q), F)
        path.append(pos + V((0, 0.003, 0)))
    tube(path, 0.009, cloth1, n=6, loop=True)
    for j, x in enumerate(row(count, span)):
        depth = 0.222 if sofa else 0.26
        width = span - 0.018
        cushion(
            (x, -0.092, 0.487),
            width,
            0.823,
            0.214,
            tone(body, 1.142),
            rot=(-0.041, 0.0, 0.004),
            piping=linen,
        )
        cushion(
            (x, 0.298, 0.807 if sofa else 0.887),
            width,
            0.674 if sofa else 0.895,
            depth,
            tone(body, 1.123),
            rot=(1.367 + 0.028 * cos(j), 0, 0),
            piping=linen,
            tufts=[
                (u, v)
                for u in [-0.333, 0.333]
                for v in ([-0.25, 0.333] if sofa else [-0.5, 0, 0.5])
            ],
            grid=(18, 24),
        )
    for s in sides:
        x = s * (w / 2 - 0.109)
        press(
            (x, -0.012, 0),
            [
                (0.309, 0.166, 0.815, 0.066),
                (0.398, 0.216, 0.971, 0.086),
                (0.588, 0.206, 0.967, 0.086),
                (0.692, 0.228, 0.951, 0.087),
            ],
            c,
            n=4,
        )
        if sofa:
            cushion(
                (x, -0.001, 0.705),
                0.254,
                0.969,
                0.191,
                body,
                piping=linen,
                thick=0.009,
                edge=0.193,
            )
        else:
            with at((x, -0.017, 0.723), rot=(0.14, 0, 0)):
                cyl(O, 0.147, 1.009, cloth("d05540"), axis=Y, b=0.043, n=24)
                ring((0, -0.486, 0), 0.129, 0.009, cloth1, F, n=22)
                disk((0, -0.503, 0), 0.077, 0.019, c, n=19)
                for u, v in circle(10):
                    disk((0.093 * u, -0.506, 0.093 * v), 0.008, 0.011, brass, n=7)
            with at((s * 0.409, 0.197, 0.916), (-0.273, 0, 0)):
                ell(O, (0.091, 0.273, 0.324), c, n=16, q=0.75)
                tube(
                    [(0.002, 0.267 * u, 0.322 * v) for u, v in circle(23)],
                    0.008,
                    cloth1,
                    n=6,
                    loop=True,
                )
        for z in (0.426, 0.513, 0.598):
            ell((x, -0.495, z), 0.009, brass, n=7, m=4)
    if sofa:
        for s, co in [(-1, "e6b744"), (1, "f59178")]:
            cushion(
                (s * 0.654, -0.022, 0.742),
                0.371,
                0.388,
                0.164,
                co,
                (1.172, -0.289 * s, 0.333 * s),
                ivory,
                [(0, 0)],
                0.009,
            )
        edit(
            "Crowned the three loose seat pads and pinched the cloth around twelve tuft buttons. Joined the back with a continuous upholstered panel, set two skewed throw pillows and ran pale welting along the seams"
        )
    else:
        # A folded striped blanket draped from the arm.
        path = [
            (-0.218, 0.57),
            (-0.276, 0.64),
            (-0.309, 0.81),
            (-0.374, 0.871),
            (-0.439, 0.885),
            (-0.539, 0.864),
            (-0.599, 0.797),
            (-0.604, 0.669),
            (-0.594, 0.557),
            (-0.617, 0.394),
        ]
        for j in range(9):
            pts = [(x, -0.164 + 0.043 * j, z + 0.014 * cos(j * 1.284)) for x, z in path]
            col = cloth("f0b54a" if j in (1, 7) else "317387" if j % 2 else "498d95")
            strip(pts, 0.046, 0.025, col, Y)
            for off in [-0.012, 0.012]:
                x, y, z = pts[-1]
                stick(
                    (x, y + off, z + 0.014),
                    (x - 0.006, y + off + 0.009, z - 0.039),
                    0.005,
                    cloth1,
                    n=5,
                )
        edit(
            "Distinguished the reading chair with a high wing back, recessed buttons, studded rolls and a fringed striped throw falling over the left arm"
        )
    note(presentation_yaw=180)


def rocker():
    c = board("985329")
    for s in sides:
        with at((s * 0.301, 0, 0)):
            q = [
                (0, 0.627 * (k / 11 - 1), 0.034 + 0.153 * (k / 11 - 1) ** 2)
                for k in range(23)
            ]
            strip(q, 0.074, 0.067, c, X)
            for pos in (q[0], q[-1]):
                ell(pos, (0.037, 0.026, 0.034), c, n=10)
            for t in sides:
                stick(
                    (0, t * 0.262, 0.061), (0, t * 0.209, 0.512), 0.031, c, 0.044, n=12
                )
            stick((0, -0.242, 0.47), (0, -0.208, 0.768), 0.032, chestnut, 0.04, n=12)
            stick((0, 0.201, 0.421), (0, 0.392, 1.282), 0.044, c, 0.033, n=12)
            ell((0, 0.393, 1.297), 0.039, chestnut, n=10)
            with at((0, 0, 0.755), rot=(0.058, 0, 0)):
                press(
                    O,
                    [
                        (-0.038, 0.072, 0.663, 0.036),
                        (-0.019, 0.109, 0.718, 0.054),
                        (0.012, 0.113, 0.724, 0.055),
                        (0.041, 0.089, 0.691, 0.044),
                    ],
                    c,
                )
                disk((0, -0.228, 0.041), 0.012, 0.011, brass, Z, n=8)
    for y in [-0.235, 0.235]:
        cyl((0, y, 0.212), 0.023, 0.636, chestnut, X, n=12)
    flat_panel((0, 0, 0.466), 0.695, 0.662, 0.069, 0.057, c, Z)
    cushion(
        (0, -0.042, 0.548),
        0.526,
        0.516,
        0.149,
        "e67355",
        piping=ivory,
        tufts=[(i, j) for i in [-1 / 3, 1 / 3] for j in [-1 / 3, 1 / 3]],
        grid=(18, 18),
    )
    with at((0, 0.225, 0.512), (-0.222, 0, 0)):
        for x in row(7, 0.075):
            turned(
                (x, 0, -0.034),
                [
                    (0.018, 0),
                    (0.017, 0.107),
                    (0.029, 0.114),
                    (0.019, 0.127),
                    (0.015, 0.341),
                    (0.024, 0.547),
                    (0.018, 0.571),
                    (0.019, 0.71),
                ],
                chestnut,
                10,
            )
        poly(
            [
                (-0.328, 0.688),
                (-0.335, 0.797),
                (-0.158, 0.831),
                (0, 0.867),
                (0.152, 0.831),
                (0.334, 0.797),
                (0.33, 0.691),
                (0.094, 0.716),
                (-0.096, 0.716),
            ],
            0,
            0.067,
            c,
            F,
        )
        with at((0, -0.035, 0.777), rot=(P / 2, 0, 0)):
            for s in sides:
                lobe(O, (0.047, 0.132, 0.081), beech, (0, 0, 1.31 * s), curve=0.014)
        disk((0, -0.043, 0.786), 0.027, 0.015, brass, n=10)
    socket("ArcCenter", (0, 0, 1.286))
    edit(
        "Shaped two continuous bent runners with a shared rocking center. Splayed the legs, raked the turned spindles and inset a small beech leaf in the shaped crest"
    )


def bedding_stack():
    pairs = [
        ("7ab2bc", "ece4c9"),
        ("e3c5a9", "fff2d8"),
        ("b0bab7", "fcf2d3"),
        ("ba6b79", "ffd8c5"),
        ("a2ccce", "326872"),
    ]
    for i, ((c, line), a) in enumerate(
        zip(pairs, [-0.037, 0.118, -0.183, 0.124, -0.082])
    ):
        pos = (0.073 * sin(2.704 * i), 0.047 * cos(i * 2.313), 0.112 + 0.216 * i)
        with part("Mattress_" + str(i + 1), pos), at(pos, rot=(0, 0, a)):
            press(
                O,
                [
                    (-0.113, 1.13, 1.814, 0.113),
                    (-0.108, 1.276, 1.947, 0.139),
                    (-0.078, 1.365, 1.99, 0.15),
                    (0.068, 1.367, 1.99, 0.15),
                    (0.094, 1.309, 1.966, 0.132),
                    (0.11, 1.177, 1.844, 0.117),
                ],
                cloth(c),
            )
            for s in sides:
                gasket((0, 0, 0.07 * s), 1.366, 1.99, 0.15, 0.011, cloth(line), Z)
                for y in (-0.469, 0.469):
                    strip(
                        [
                            (0.672 * s, y - 0.147, 0),
                            (0.712 * s, y - 0.124, 0),
                            (0.712 * s, y + 0.124, 0),
                            (0.672 * s, y + 0.147, 0),
                        ],
                        0.044,
                        0.014,
                        cloth(line),
                        Z,
                    )
            if i == 4:
                cushion(
                    (0, 0, 0.118),
                    1.244,
                    1.891,
                    0.099,
                    "f3e2bf",
                    tufts=[
                        (x, y)
                        for x in [-0.5, 0, 0.5]
                        for y in [-0.667, -0.333, 0, 0.333, 0.667]
                    ],
                    grid=(24, 30),
                )
            else:
                for x in row(3, 0.409):
                    for y in row(5, 0.334):
                        disk((x, y, 0.109), 0.028, 0.009, cloth(line), Z, n=8)
            with at((0.37, -0.994, 0.002)):
                flat_panel(O, 0.172, 0.081, 0.009, 0.004, ivory)
                for j in range(3):
                    box(
                        (-0.026, -0.005, 0.014 * j - 0.014),
                        (0.09 - 0.009 * j, 0.005, 0.006),
                        teal,
                        0.001,
                    )
                lobe(
                    (0.028, -0.004, -0.031),
                    (0.03, 0.069, 0.041),
                    leaf,
                    (1.4, -0.148, 0),
                )
        if i:
            motion("Mattress_" + str(i + 1), "y", [0, 0.394], "slide")
    note(stack_order=["Mattress_" + str(k) for k in range(5, 1, -1)])
    edit(
        "Gave each misaligned mattress its own center, two piped seams, fabric lifting handles and a care tab. Quilted the top pad around fifteen buttons. Lift from the top down"
    )


def rabbit_toy(p, s):
    with at(p, rot=(0.119, 0.008, -0.141), scale=s):
        fleece = cloth("ffdfb4")
        ell((0, 0, 0.117), (0.115, 0.102, 0.135), fleece, n=14)
        ell((0, -0.019, 0.275), (0.139, 0.117, 0.119), fleece, n=15)
        for a in sides:
            ell(
                (a * 0.078, -0.014, 0.424),
                (0.041, 0.04, 0.13),
                fleece,
                (0.133 * a, 0.267 * a, 0.04),
                n=10,
            )
            ell(
                (a * 0.078, -0.047, 0.431),
                (0.027, 0.014, 0.088),
                cloth("e69b8e"),
                (0.153 * a, 0.267 * a, 0.04),
                n=10,
            )
            ell((a * 0.059, -0.12, 0.287), 0.011, ink, n=7)
            ell((a * 0.084, -0.079, 0.055), (0.046, 0.063, 0.056), fleece, n=10)
            ell(
                (a * 0.11, -0.086, 0.132),
                (0.043, 0.043, 0.069),
                fleece,
                (0.326, -0.315 * a, 0.02),
                n=10,
            )
        ell((0, -0.136, 0.267), (0.018, 0.009, 0.011), rose, n=9)
        ring((0, 0, 0.196), 0.086, 0.021, cloth(teal), Z, 16, 6)


def bunks():
    c = board("a55631")
    frame = "a43a32"
    for s in sides:
        for t in sides:
            x, y = s * 1.01, t * 0.468
            with at((x, y, 0)):
                box((0, 0, 0.994), (0.091, 0.091, 1.987), c, 0.011)
                turned(
                    (0, 0, 1.966),
                    [
                        (0.051, 0),
                        (0.055, 0.019),
                        (0.027, 0.053),
                        (0.043, 0.076),
                        (0.048, 0.113),
                        (0.021, 0.149),
                    ],
                    c,
                    12,
                )
                for z in (0.352, 1.343, 1.811):
                    bolt((0, t * 0.048, z), 0.018, Y, brass)
    for j, z in enumerate([0.347, 1.339]):
        for s in sides:
            box((0, 0.461 * s, z), (2.019, 0.074, 0.142), frame, 0.011)
            box((0, 0.498 * s, z + 0.026), (1.925, 0.013, 0.015), ivory, 0.004)
            for x in [-0.987, 0.987]:
                box((x, 0, z + 0.067 + s * 0.166), (0.068, 0.894, 0.107), c, 0.012)
        for x in row(8, 0.25):
            box((x, 0, z - 0.015), (0.169, 0.897, 0.036), beech, 0.005)
        flat_panel((0, 0, z + 0.086), 1.943, 0.876, 0.162, 0.102, cloth("ffefdc"), Z)
        gasket((0, 0, z + 0.09), 1.942, 0.873, 0.102, 0.009, cloth("e7cca6"), Z, k=5)
        cushion(
            (-0.717, 0, z + 0.194),
            0.406,
            0.695,
            0.2,
            "fff5df",
            rot=(0, 0.272, 0.04),
            piping="d7c29d",
            thick=0.009,
        )

        def patches(a, b):
            k = (a // 3 + b // 3) % 2
            palette = [("5294a8", "73b7ba"), ("e2ab5a", "e7704d")][j]
            if a < 3:
                return "f7e4b3"
            return palette[k]

        cushion(
            (0.217, 0, z + 0.189),
            1.43,
            0.829,
            0.116,
            "408595" if not j else "e07b42",
            piping="f9ebca",
            pattern=patches,
            grid=(21, 12),
        )
    # Offset ladder at the opening in the upper guard.
    for s in sides:
        w = 1.259 if s < 0 else 2.021
        x = -0.355 if s < 0 else 0
        for z in [1.68, 1.822]:
            box((x, s * 0.462, z), (w, 0.062, 0.083), frame, 0.009)
        if s < 0:
            box((0.224, -0.462, 1.59), (0.071, 0.071, 0.487), c, 0.009)
    for k, x in enumerate([0.344, 0.829]):
        stick((x, -0.677, 0.02), (x, -0.492, 1.708), 0.038, c, 0.036, 12)
        cyl((x, -0.674, 0.046), 0.043, 0.086, rubber, n=12)
        for z in (0.366, 1.337):
            disk((x, -0.542, z), 0.027, 0.169, brass, Y, n=10)
    for i in range(5):
        z = 0.268 + i * 0.271
        box(
            (0.587, -0.68 + 0.113 * z, z), (0.52, 0.079, 0.049), c, 0.012, (0.084, 0, 0)
        )
    rabbit_toy((-0.509, -0.105, 1.531), 0.794)
    note(presentation_yaw=180)
    edit(
        "Built slatted beds, turned finials, a bolted ladder and an opening in the upper guard. Two patchwork quilts have different colors. A small sewn rabbit sits against the top pillow"
    )


def library_case():
    case = board("955331")
    warm = board("c58442")
    plinth((0, -0.006, 0.086), 1.418, 0.563, 0.138, case)
    plinth((0, 0, 1.816), 1.487, 0.592, 0.148, case, True)
    timber_back((0, 0.195, 0.969), 1.329, 1.641, board("ae7044"), 9, 0.031)
    for s in sides:
        box((0.646 * s, -0.021, 0.952), (0.081, 0.487, 1.734), case, 0.012)
        with at((0.682 * s, -0.029, 0.926), rot=(0, 0, P * 0.5 * s)):
            for z in (-0.386, 0.423):
                inset_panel((0, 0, z), 0.416, 0.726, case, warm, b=0.021)
        for t in sides:
            bun_foot((s * 0.604, t * 0.2, 0), 0.058, 0.077, case)
        box((s * 0.643, -0.268, 0.954), (0.041, 0.016, 1.538), warm, 0.005)
    palettes = [
        (wine, "293c53", "ac6431"),
        (pine, "5a7b78", "cc974f"),
        ("7e4441", choc, "d2613f"),
        ("334660", "675577", "41787b"),
    ]

    def volume(p, w, d, h, c, t=0):
        with at(p, rot=(0, t, 0)):
            box(
                (0, 0, h * 0.5),
                (w * 0.869, d - 0.035, h - 0.024),
                board("ecd397"),
                0.004,
            )
            box((0, -d * 0.5 + 0.009, h * 0.5), (w, 0.031, h), c, 0.013)
            for s in sides:
                box((s * (w / 2 - 0.006), 0, h * 0.5), (0.011, d, h), c, 0.003)
            if w > 0.041:
                for z in [h * 0.166, h * 0.71, h * 0.817]:
                    box(
                        (0, -d * 0.5 - 0.008, z),
                        (w * 0.883, 0.009, 0.009 if w > 0.074 else 0.006),
                        brass,
                        0.001,
                    )
                if w > 0.083:
                    poly(
                        [
                            (-0.018, h * 0.534),
                            (0, h * 0.454),
                            (0.018, h * 0.534),
                            (0, h * 0.615),
                        ],
                        d * 0.5 + 0.009,
                        0.006,
                        ivory,
                        F,
                    )

    for j in range(4):
        z = 0.162 + j * 0.403
        box((0, -0.028, z - 0.02), (1.267, 0.457, 0.04), warm, 0.006)
        box((0, -0.243, z - 0.012), (1.243, 0.053, 0.034), case, 0.008)
        x = -0.598
        end = [0.316, 0.286, 0.376, 0.596][j]
        k = 0
        while x + 0.054 < end:
            w = min(end - x - 0.003, rng().uniform(0.056, 0.116))
            hh = (
                [0.288, 0.323, 0.276, 0.293][j]
                if k < 3
                else rng().uniform(0.221, 0.326)
            )
            d = 0.284 + 0.034 * sin(k * 2 + j)
            volume(
                (x + w / 2, -0.023 - 0.033 * cos(j + k), z),
                w,
                d,
                hh,
                palettes[j][(k // 3 + j) % 3],
            )
            x += w + 0.006
            k += 1
        if j in (0, 1):
            for k in range(4 - j):
                volume(
                    (0.587 - 0.059 * k, 0, z + 0.009),
                    0.059,
                    0.251,
                    0.252 + 0.024 * cos(k + j),
                    palettes[3 - j][k % 3],
                    -0.037 * (k + 1),
                )
        elif j == 2:
            volume((0.429, -0.029, z + 0.012), 0.09, 0.287, 0.257, "36747a", -0.197)
            volume((0.535, -0.014, z + 0.006), 0.07, 0.323, 0.296, "5f3838", -0.187)
    # A loose pair lies flat in a deliberately shortened row.
    with at((0.444, -0.047, 1.795), rot=(0, 0, 0.187)):
        volume((-0.148, 0.006, 0.129), 0.081, 0.241, 0.281, teal, P * 0.5)
        volume((-0.164, -0.038, 0.207), 0.079, 0.208, 0.278, red, P * 0.5)
    note(presentation_yaw=180)
    edit(
        "Cut proper shelf clearances, set trimmed cloth spines around pale page blocks and grouped volumes by binding. Angled short runs against the dividers and laid two books flat on the crown"
    )


def escritoire():
    c = board("85412b")
    panels = board("b46a39")
    for s in sides:
        x = s * 0.541
        plinth((x, 0.029, 0.067), 0.43, 0.819, 0.12, c)
        for t in sides:
            box((x + t * 0.173, 0.018, 0.417), (0.034, 0.727, 0.676), c, 0.009)
        for j in range(3):
            z = 0.128 + j * 0.202
            box((x, 0.028, z), (0.357, 0.67, 0.032), c, 0.004)
            for sign in sides:
                box(
                    (x + 0.097 * sign, 0.013, z + 0.029),
                    (0.036, 0.601, 0.027),
                    walnut,
                    0.004,
                )
            key = "Bay_" + ("L" if s < 0 else "R") + str(j + 1)
            p = (x, -0.35, z + 0.111)
            with part(key, p):
                drawer(p, 0.294, 0.609, 0.167, c, panels, flat=True)
            motion(key, "z", [0, 0.388], "slide")
        with at((x + 0.194 * s, 0, 0.433), rot=(0, 0, s * P / 2)):
            inset_panel(O, 0.542, 0.524, c, panels, b=0.027)
        box((x, 0.341, 0.276), (0.352, 0.047, 0.392), c, 0.01)
    timber_back((0, 0.366, 0.764), 1.463, 0.926, c, 8)
    box((0, -0.236, 1.193), (1.416, 0.044, 0.137), c, 0.011)
    box((0, -0.254, 1.146), (1.431, 0.027, 0.022), panels, 0.006)
    bead((0, -0.259, 1.208), 0.467, 0.077, satinbrass, 0.004, 0.029)
    disk((0, -0.262, 1.208), 0.024, 0.009, brass, n=12)
    plinth((0, -0.069, 0.77), 1.559, 0.964, 0.069, c, True)
    # Stationery pigeonholes behind a tambour, free space above for the return track.
    box((0, 0.245, 0.959), (1.396, 0.151, 0.025), chestnut, 0.005)
    box((0, 0.245, 1.073), (1.396, 0.15, 0.026), chestnut, 0.005)
    for i, x in enumerate(row(7, 0.211)):
        box((x, 0.251, 0.968), (0.016, 0.148, 0.207), chestnut, 0.004)
    for i in [1, 2, 4]:
        for j in range(3):
            box(
                ((i - 2.5) * 0.211, 0.243, 0.976 + j * 0.021),
                (0.176, 0.131, 0.022),
                ivory if j % 2 else "cadacf",
                0.006,
                (0, 0, 0.083 * sin(i + j)),
            )
    for s in sides:
        x = 0.713 * s
        with at((x, 0, 0), SIDE):
            poly(
                [
                    (-0.251, 0.8),
                    (0.403, 0.8),
                    (0.403, 1.267),
                    (-0.171, 1.267),
                    (-0.219, 1.247),
                    (-0.251, 1.205),
                ],
                0,
                0.067,
                c,
            )
            for y, z in [
                (-0.208, 0.845),
                (-0.208, 1.186),
                (0.343, 1.186),
                (0.343, 0.845),
            ]:
                disk((y, z, s * 0.033), 0.014, 0.014, brass, Z, n=8)
            tube(
                [(-0.202, 0.801, -0.034 * s), (-0.202, 1.13, -0.034 * s)]
                + [
                    (
                        -0.086 - 0.116 * cos(k * P / 16),
                        1.13 + 0.116 * sin(k * P / 16),
                        -0.034 * s,
                    )
                    for k in range(1, 9)
                ]
                + [(0.361, 1.246, -0.034 * s)],
                0.011,
                walnut,
                n=6,
            )
    plinth((0, 0.084, 1.296), 1.529, 0.717, 0.072, c, True)
    base = (0, -0.199, 0.81)
    with part("Tambour", base):
        for k in range(10):
            p = (0, -0.199, 0.826 + 0.032 * k)
            with part("Slat_%02d" % (k + 1), p), at(p):
                tambour_slat(1.326, 0.027, 0.032, 0.102, panels if k else c, -1)
                if k == 0:
                    for x in [-0.131, 0.131]:
                        disk((x, -0.031, 0), 0.011, 0.043, brass, n=8)
                    cyl((0, -0.052, 0), 0.013, 0.288, satinbrass, X, n=10)
    motion("Tambour", "y", [0.0, 0.281], "slide")
    note(
        shutter=dict(
            driver="Tambour",
            turn=0.314,
            radius=0.102,
            inward=-1.0,
            pitch=0.032,
            stop_y=1.098,
        ),
        clearance=[key for key in source.model.parts if key.startswith("Bay_")],
        presentation_yaw=180,
    )
    flat_panel((0, -0.394, 0.812), 0.914, 0.26, 0.017, 0.019, "24524c", Z)
    gasket((0, -0.394, 0.821), 0.877, 0.226, 0.015, 0.004, brass, Z, k=5)
    with at((-0.121, -0.391, 0.827), rot=(0, 0, -0.084)):
        box(O, (0.244, 0.182, 0.011), ivories, 0.004)
        for j in range(5):
            box((-0.027, 0.044 - j * 0.02, 0.006), (0.127, 0.005, 0.003), "836351", 0)
    with at((0.167, -0.387, 0.829), rot=(0, 0, 0.661)):
        cyl(O, 0.01, 0.217, indigo, X, n=8)
        cyl((0.092, 0, 0), 0.011, 0.013, gilt, X, n=8)
        cyl((-0.118, 0, 0), 0.002, 0.033, brass, X, n=8, r2=0.011)
    edit(
        "Rolled ten jointed slats around a curved track into the space over the pigeonholes. Fitted six pedestal drawers, a brass pen and a leather blotter with a letter in progress"
    )


def billiards():
    c = walnut
    clothgreen = cloth("307f64")
    # Full depth slate and six real drops, lined individually.
    holes = [
        (x, s * (0.527 if x else 0.548)) for s in sides for x in [-1.089, 0, 1.089]
    ]
    for s in sides:
        for t in sides:
            with at((0.932 * s, 0.417 * t, 0)):
                turned(
                    O,
                    [
                        (0.113, 0.013),
                        (0.119, 0.047),
                        (0.096, 0.082),
                        (0.08, 0.159),
                        (0.127, 0.37),
                        (0.091, 0.417),
                        (0.089, 0.487),
                        (0.121, 0.529),
                        (0.127, 0.604),
                    ],
                    c,
                    16,
                )
                cyl((0, 0, 0.024), 0.117, 0.048, brass, n=16)
                for h, r in [(0.387, 0.118), (0.487, 0.088)]:
                    ring((0, 0, h), r, 0.011, brass, n=16, k=5)
        box((0, 0.557 * s, 0.659), (2.266, 0.066, 0.174), c, 0.012)
        box((1.119 * s, 0, 0.659), (0.07, 1.127, 0.174), c, 0.012)
        box((0, 0.594 * s, 0.607), (2.238, 0.014, 0.018), satinbrass, 0.005)
        box((1.154 * s, 0, 0.607), (0.014, 1.091, 0.018), satinbrass, 0.005)
    flat_panel((0, 0, 0.601), 2.21, 1.116, 0.074, 0.064, c, Z)
    with at((0, 0, 0.771)):
        cutout(
            list(rim(2.451, 1.385, 0.127, 6)),
            [oval(x, y, 0.078, n=18) for x, y in holes],
            0.075,
            clothgreen,
        )
        for x, y in holes:
            turned(
                (x, y, 0),
                [
                    (0.065, -0.147),
                    (0.079, -0.035),
                    (0.079, 0.041),
                    (0.069, 0.044),
                    (0.062, -0.031),
                    (0.041, -0.106),
                ],
                "231e2d",
                18,
            )
            ring((x, y, 0.04), 0.078, 0.008, board("49242b"), n=18, k=5)
    for s in sides:
        for x in [-0.542, 0.542]:
            flat_panel((x, 0.637 * s, 0.831), 0.988, 0.126, 0.107, 0.041, c, Z)
            box((x, 0.549 * s, 0.833), (0.924, 0.072, 0.067), cloth("226352"), 0.02)
            for m in row(3, 0.257):
                with at((x + m, 0.633 * s, 0.886)):
                    poly(
                        [(-0.013, 0), (0, -0.023), (0.013, 0), (0, 0.023)],
                        0,
                        0.006,
                        ivory,
                    )
        flat_panel((1.167 * s, 0, 0.831), 0.115, 0.903, 0.107, 0.04, c, Z)
        box((1.084 * s, 0, 0.833), (0.068, 0.864, 0.067), cloth("226352"), 0.021)
        for m in row(3, 0.223):
            disk((1.166 * s, m, 0.886), 0.015, 0.006, ivory, Z, n=8)
        for t in sides:
            with at((s * 1.083, t * 0.526, 0.804), scale=(s, t, 1)):
                arc(O, 0.133, 0.039, brass, -0.26, 1.872, Z, n=14, k=7)
                arc((0, 0, 0.034), 0.128, 0.037, brass, -0.247, 1.782, Z, n=14, k=7)
    tint = [
        "fff8df",
        "efc14a",
        "236298",
        "c33129",
        "855190",
        "ff8130",
        "118d5e",
        "7a2032",
        "232134",
    ]

    def ball(x, y, i):
        p = (x, y, 0.84655)
        with part("Ball_%02d" % i, p), at(p, (0.433, 0.15 * sin(i), 0.27 * cos(i))):
            co = tint[i if i <= 8 else i - 8]
            ell(O, 0.038, gloss(co if i <= 8 else ivory), n=14, m=9)
            if i > 8:
                lathe(
                    O,
                    [(0.033, -0.019), (0.039, 0), (0.033, 0.019)],
                    gloss(co),
                    14,
                    cap=False,
                )
            if i:
                disk((0, 0, 0.037), 0.019, 0.004, gloss(ivories), Z, n=12)
                digits((-0.001, 0, 0.039), str(i), 0.017, ink, Z, r=0.05)

    ball(-0.626, 0.113, 0)
    i = iter([1, 11, 5, 10, 8, 3, 7, 4, 14, 15, 12, 2, 13, 6, 9])
    for j in range(5):
        for y in row(j + 1, 0.08):
            ball(0.414 + j * 0.071, y, next(i))
    for x, y, a in [(-0.81, -0.319, 0.13), (-0.776, 0.413, -0.153)]:
        with at((x, y, 0.824), rot=(0, 0, a)):
            cyl(O, 0.013, 0.297, board(bark), X, n=10)
            stick((0.132, 0, 0), (0.204, 0, 0), 0.013, brass, 0.012, n=9)
            stick((0.183, 0, 0), (0.976, 0, 0), 0.012, beech, 0.006, n=10)
            disk((0.976, 0, 0), 0.006, 0.009, blue, X, n=8)
    note(ball_radius_m=0.038, bed_y=0.8085)
    edit(
        "Pierced the cloth bed with six lined pockets and shaped the cushion ends around them. Arranged fifteen numbered solids and stripes with a cue ball and two cues. Ball origins sit at their centers"
    )


def porcelain_cup(p, r, c="faeed5", band=teal, rot=None):
    with at(p, rot, r):
        turned(
            O,
            [
                (0.49, 0),
                (0.842, 0.019),
                (1.48, 0.106),
                (1.578, 0.212),
                (1.533, 0.259),
                (1.129, 0.196),
                (0.684, 0.152),
            ],
            gloss(c),
            28,
        )
        ring((0, 0, 0.255), 1.529, 0.025, brass, n=26, k=5)
        turned(
            (0, 0, 0.134),
            [
                (0.491, 0),
                (0.567, 0.026),
                (0.571, 0.125),
                (0.679, 0.18),
                (0.856, 0.341),
                (0.97, 0.653),
                (1, 1.164),
                (0.982, 1.209),
                (0.919, 1.212),
                (0.905, 1.173),
                (0.866, 0.742),
                (0.782, 0.434),
                (0.634, 0.329),
            ],
            gloss(c),
            26,
        )
        for z, w, t, k in [
            (1.341, 0.949, 0.032, brass),
            (1.136, 0.991, 0.051, gloss(band)),
            (0.991, 0.986, 0.018, gloss(band)),
        ]:
            ring((0, 0, z), w, t, k, n=26, k=6)
        curl(
            [
                (0.892, 0, 1.077),
                (1.691, 0, 1.506),
                (1.773, 0, 0.506),
                (0.759, 0, 0.484),
            ],
            0.093,
            gloss(c),
            13,
        )
        cyl((0, 0, 1.073), 0.926, 0.101, "J693022", n=26)
        ring((0, 0, 1.119), 0.901, 0.023, gloss("d5924c"), n=22, k=5)


def cafe():
    c = "244353"
    turned(
        O,
        [
            (0.182, 0.013),
            (0.293, 0.033),
            (0.291, 0.073),
            (0.245, 0.133),
            (0.133, 0.183),
            (0.113, 0.23),
            (0.106, 0.266),
            (0.086, 0.313),
            (0.058, 0.517),
            (0.052, 0.625),
            (0.089, 0.703),
            (0.084, 0.749),
            (0.146, 0.788),
            (0.271, 0.804),
            (0.291, 0.854),
        ],
        c,
        n=22,
    )
    for z, r in [(0.071, 0.289), (0.261, 0.108), (0.659, 0.079), (0.791, 0.193)]:
        ring((0, 0, z), r, 0.012, brass, n=22, k=6)
    for k in range(4):
        with at(rot=(0, 0, k * P / 2 + 0.654)):
            curl(
                [
                    (0.07, 0, 0.233),
                    (0.227, 0, 0.119),
                    (0.417, 0, 0.169),
                    (0.417, 0, 0.042),
                ],
                0.036,
                c,
                10,
            )
            cyl((0.417, 0, 0.021), 0.057, 0.042, brass, n=12)
            curl(
                [
                    (0.072, 0, 0.498),
                    (0.032, 0, 0.756),
                    (0.344, 0, 0.636),
                    (0.356, 0, 0.856),
                ],
                0.025,
                c,
                12,
            )
    turned(
        O,
        [
            (0.456, 0.843),
            (0.532, 0.853),
            (0.584, 0.875),
            (0.608, 0.91),
            (0.604, 0.94),
            (0.563, 0.945),
        ],
        board("965738"),
        36,
    )
    ring((0, 0, 0.927), 0.606, 0.012, satinbrass, n=40, k=6)
    cyl((0, 0, 0.949), 0.578, 0.024, "eadfc8", n=48)
    for k in range(24):
        with at(rot=(0, 0, k * T / 24)):
            poly(
                [(0.343, 0), (0.452, -0.058), (0.571, 0), (0.452, 0.058)],
                0.96,
                0.014,
                gloss("2e8d91" if k % 2 else "384e71"),
            )
    ring((0, 0, 0.962), 0.335, 0.008, gloss("1c606b"), n=38, k=5)
    porcelain_cup((0.153, -0.17, 0.964), 0.112, rot=(0, 0, -0.142))
    porcelain_cup((-0.205, 0.171, 0.964), 0.094, "f8dbb1", red, (0, 0, 2.76))
    for x, y, a in [(-0.205, -0.176, -0.268), (0.158, 0.194, -0.761)]:
        with at((x, y, 0.968), (0, 0, a)):
            # Hand-twisted, overlapping baked crescents taper to the horns.
            pts = []
            radii = []
            for j in range(23):
                t = j / 22
                phi = 0.12 + (P - 0.24) * t
                r = 0.014 + 0.057 * sin(t * P) ** 0.881
                pts.append((0.113 * cos(phi), 0.119 * sin(phi) - 0.054, r * 0.871))
                radii.append(r)
            tube(pts, radii, "e29637", n=10)
            for j in range(4, 20, 3):
                ring(
                    pts[j],
                    radii[j] * 0.944,
                    0.009,
                    "fab853",
                    V(pts[j + 1]) - V(pts[j - 1]),
                    n=12,
                    k=5,
                )
    edit(
        "Set a ring of glazed mosaic diamonds flush with the table around two cups and a pair of curled croissants. Paired the scrolled brackets with four adjustable feet"
    )


def vanity():
    pale = "fae8cb"
    mauve = "d69286"
    for s in sides:
        for t in sides:
            with at((s * 0.473, t * 0.208, 0)):
                turned(
                    O,
                    [
                        (0.033, 0.012),
                        (0.037, 0.064),
                        (0.041, 0.401),
                        (0.057, 0.53),
                        (0.063, 0.588),
                        (0.064, 0.641),
                    ],
                    pale,
                    n=12,
                )
                cyl((0, 0, 0.041), 0.039, 0.082, brass, n=12)
        with at((s * 0.483, 0.111, 0.743)):
            turned(
                O,
                [
                    (0.062, 0),
                    (0.074, 0.062),
                    (0.052, 0.105),
                    (0.031, 0.145),
                    (0.034, 0.525),
                    (0.046, 0.577),
                    (0.04, 0.647),
                    (0.026, 0.689),
                ],
                mauve,
                14,
            )
            for z in [0.028, 0.101, 0.549, 0.632]:
                ring(
                    (0, 0, z),
                    0.041 if z > 0.192 else 0.068 if z < 0.05 else 0.052,
                    0.009,
                    brass,
                    n=14,
                    k=6,
                )
            disk((0, 0, 0.583), 0.023, 0.163, brass, X)
            disk((s * 0.056, 0, 0.583), 0.039, 0.036, satinbrass, X)
    plinth((0, 0, 0.682), 1.154, 0.559, 0.131, pale, True)
    flat_panel((0, 0, 0.756), 1.173, 0.575, 0.048, 0.106, mauve, Z)
    for x in row(2, 0.479):
        inset_panel((x, -0.285, 0.679), 0.443, 0.088, pale, b=0.021)
        ell((x, -0.319, 0.679), (0.028, 0.023, 0.027), brass, n=12)
    p = (0, 0.111, 1.326)
    with part("LookingGlass", p), at(p, rot=(-0.057, 0, 0), scale=(0.816, 1, 1)):
        turned(
            O,
            [
                (0.411, -0.038),
                (0.487, -0.031),
                (0.504, 0),
                (0.493, 0.041),
                (0.446, 0.054),
                (0.411, 0.052),
            ],
            mauve,
            n=46,
            rot=(P / 2, 0, 0),
        )
        disk((0, -0.049, 0), 0.422, 0.021, "Hdef5f5", n=44)
        for y, r in [(-0.064, 0.426), (-0.032, 0.49), (0.034, 0.422)]:
            ring((0, y, 0), r, 0.011, brass, F, n=42, k=6)
        for i in range(12):
            phi = T * i / 12
            u, v = cos(phi), sin(phi)
            with at((0.466 * u, -0.064, 0.466 * v), scale=(1.2, 1, 1)):
                disk(O, 0.034, 0.051, brass)
                ell((0, -0.036, 0), (0.039, 0.044, 0.039), "Lfff1c7", n=11)
    motion("LookingGlass", "x", [-15, 10])
    for x, r, h, c in [(0.294, 0.066, 0.14, "9f716c"), (0.397, 0.042, 0.19, "63afa9")]:
        with at((x, -0.093, 0.779)):
            lathe(
                O,
                [
                    (0.781 * r, 0),
                    (r, 0.02),
                    (r, 0.51 * h),
                    (0.53 * r, 0.719 * h),
                    (0.41 * r, 0.83 * h),
                ],
                gloss(c),
                14,
            )
            cyl((0, 0, h * 0.85), 0.494 * r, 0.048, brass, n=12)
            ell((0, 0, h * 1.082), r * 0.513, ivories, n=10)
    with at((-0.293, -0.094, 0.799), rot=(0.0, 0.0, 0.678)):
        ell(O, (0.075, 0.111, 0.023), mauve, n=15)
        ring((0, 0, 0.023), 0.041, 0.006, brass, Z, n=14)
        stick((0, -0.071, 0), (0, -0.226, 0), 0.021, mauve, 0.016, n=10)
    note(presentation_yaw=180)
    edit(
        "Suspended a tilting oval on two turned posts with twelve socketed bulbs. Fitted twin jewelry drawers, a brush and perfume bottles to the rose lacquer table"
    )


def stand():
    c = board("793825")
    turned(
        O,
        [
            (0.078, 0.107),
            (0.102, 0.141),
            (0.081, 0.219),
            (0.048, 0.28),
            (0.044, 1.586),
            (0.062, 1.622),
            (0.058, 1.661),
            (0.044, 1.754),
            (0.059, 1.823),
            (0.042, 1.907),
            (0.077, 1.956),
            (0.067, 2.019),
            (0.02, 2.055),
        ],
        c,
        14,
    )
    for z, r in [(0.197, 0.091), (1.609, 0.058), (1.657, 0.059), (1.846, 0.059)]:
        ring((0, 0, z), r, 0.008, brass, n=16, k=6)
    for k in range(4):
        with at(rot=(0, 0, 0.278 + T * k / 4)):
            curl(
                [
                    (0.021, 0, 0.428),
                    (0.081, 0, 0.034),
                    (0.492, 0, 0.332),
                    (0.454, 0, 0.034),
                ],
                0.036,
                c,
                18,
            )
            ell((0.451, 0, 0.034), (0.045, 0.041, 0.034), brass, n=11)
            curl(
                [
                    (0.177, 0, 0.202),
                    (0.245, 0, 0.538),
                    (0.275, 0, 0.202),
                    (0.154, 0, 0.191),
                ],
                0.018,
                c,
                12,
            )
    ring((0, 0, 0.346), 0.23, 0.017, c, n=24)
    for k in range(6):
        with at(rot=(0, 0, T * k / 6)):
            curl(
                [
                    (0.026, 0, 1.843),
                    (0.249, 0, 1.857),
                    (0.301, 0, 1.586),
                    (0.182, 0, 1.577),
                    (0.236, 0, 1.778),
                ],
                0.021,
                c,
                18,
            )
            ell((0.236, 0, 1.778), 0.029, brass, n=10)
            curl(
                [(0.228, 0, 1.649), (0.141, 0, 1.528), (0.032, 0, 1.591)], 0.016, c, 10
            )
    with at((-0.041, -0.003, 1.931), rot=(0.099, -0.229, 0.21)):
        turned(
            O,
            [
                (0.167, 0),
                (0.303, 0.014),
                (0.332, 0.027),
                (0.331, 0.042),
                (0.202, 0.047),
                (0.19, 0.068),
                (0.18, 0.204),
                (0.151, 0.246),
                (0.073, 0.257),
            ],
            cloth("375372"),
            30,
            lambda a, r, z, k: (
                r * cos(a),
                r * sin(a) * 1.107,
                z
                + (
                    0.023 * cos(a * 2)
                    if k in (1, 2, 3)
                    else -0.012 * sin(2 * a) ** 2 if k > 6 else 0
                ),
            ),
        )
        cyl((0, 0, 0.111), 0.192, 0.056, cloth("c6883b"), n=26)
    with at(rot=(0, 0, -pi / 3)):
        for j in range(6):
            pts = [
                (0.145, -0.06, 1.044),
                (0.169, -0.04, 1.42),
                (0.163, -0.014, 1.724),
                (0.197, 0.012, 1.779),
                (0.239, 0.032, 1.788),
                (0.274, 0.046, 1.731),
                (0.303, 0.043, 1.212),
                (0.286, 0.069, 0.699),
            ]
            pts = [
                (x, y + 0.031 * (j - 2.5), z + 0.011 * cos(j * 1.3)) for x, y, z in pts
            ]
            strip(
                pts, 0.033, 0.021, cloth("be3040" if j in (0, 2, 3, 5) else "e76e50"), Y
            )
            x, y, z = pts[-1]
            for off in [-0.01, 0.01]:
                tube(
                    [
                        (x, y + off, z + 0.004),
                        (x - 0.006, y + off, z - 0.062),
                        (x - 0.018, y + off + 0.009, z - 0.086),
                    ],
                    0.004,
                    cloth(ivory),
                    5,
                )
    edit(
        "Swept the bentwood hooks back into the stem and flared four curled feet around the umbrella ring. Draped a woven scarf and a dented trilby over the rack"
    )
