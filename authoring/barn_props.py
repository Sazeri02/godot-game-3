"""Tools left out from the previous shift, dispatch notices and keepsakes."""

from jobboard import *


def wall_rope():
    edit(
        "Laid one continuous caramel hemp rope on a forged peg with four turns, a binding and two whipped tails. The rear plate and screws set the wall plane."
    )
    socket("Wall", (0, 0, 0.706))
    flat_panel((0, -0.016, 0.69), 0.098, 0.212, 0.031, 0.033, iron)
    for z in [0.617, 0.762]:
        fasten((0, -0.032, z), 0.013, F)
    tube(
        [(0, -0.031, 0.682), (0, -0.25, 0.682), (0, -0.262, 0.693), (0, -0.271, 0.745)],
        0.019,
        gun,
        n=11,
    )
    ell((0, -0.272, 0.748), 0.024, gun, n=11)
    route = [
        (-0.067, -0.068, 0.198),
        (-0.137, -0.069, 0.278),
        (-0.127, -0.075, 0.57),
        (-0.059, -0.073, 0.703),
    ]
    for j in range(4 * 32 + 1):
        a = j * T / 32 + 0.026
        w = 0.159 + 0.011 * cos(a * 2.109) - 0.022 * cos(a)
        route.append(
            (
                w * sin(a),
                -0.076 - j * 0.00121,
                0.423 + 0.301 * cos(a) + 0.003 * sin(3 * a),
            )
        )
    route += [
        (0.083, -0.23, 0.689),
        (0.143, -0.217, 0.561),
        (0.176, -0.218, 0.362),
        (0.166, -0.214, 0.206),
        (0.142, -0.225, 0.128),
        (0.144, -0.218, 0.061),
    ]
    start = len(source.model.active.v)
    tube(route, 0.022, "Fca8c4f", n=8)
    piece = source.model.active
    for j in range(start, len(piece.v)):
        u, v = divmod(j - start, 8)
        piece.c[j] = pigment(["Fddb075", "Fcb995a", "Fcb995a", "Fb48049"][(u + v) % 4])[
            1
        ]
    for j in range(4):
        points = [
            (-0.153 + 0.049 * x, -0.152 + 0.112 * y, 0.426 + j * 0.018 + 0.008 * y)
            for x, y in circle(14)
        ]
        tube(points, 0.0099, "F914826", n=6, loop=True)
    for a, b in ((route[0], route[1]), (route[-1], route[-2])):
        stick(a, V(a).lerp(V(b), 0.603), 0.023, ox_red, n=11)
        stick(a, V(a).lerp(V(b), 0.11), 0.023, tire, n=11)
    socket("Peg", (0, -0.148, 0.702))


def portable_radio():
    edit(
        "Rebuilt the work radio as an enamel portable with a cloth grille, analogue frequency scale, folding wire aerial, battery hatch and carry handle. The tuning knob moves the dial needle."
    )
    socket("Seat")
    for s in sides:
        box((s * 0.189, 0, 0.011), (0.091, 0.14, 0.022), rubber, 0.004)
    c = "397d79"
    box((0, 0, 0.187), (0.557, 0.193, 0.338), gloss(c), 0.045, k=3)
    gasket((0, -0.081, 0.188), 0.539, 0.324, 0.041, 0.006, cream, n=3, k=5)
    p = (-0.101, -0.101, 0.189)
    disk(p, 0.144, 0.034, cream, n=24)
    disk((-0.101, -0.119, 0.189), 0.121, 0.006, "F614634", n=26)
    ring((-0.101, -0.12, 0.189), 0.128, 0.005, brass, F, 24, 6)
    for z in row(10, 0.021):
        w = 2 * (0.122**2 - z * z) ** 0.5
        flat_panel((-0.101, -0.124, 0.19 + z), w, 0.009, 0.007, 0.004, wood, n=2)
    flat_panel((0.144, -0.099, 0.255), 0.207, 0.101, 0.026, 0.014, gun, n=3)
    flat_panel((0.144, -0.113, 0.255), 0.189, 0.083, 0.007, 0.01, ivory, n=3)
    for j, x in enumerate(row(21, 0.0084)):
        box(
            (0.144 + x, -0.117, 0.273),
            (0.002, 0.002, 0.019 if j % 5 else 0.036),
            ink,
            0,
        )
    digits((0.084, -0.118, 0.24), "88", 0.016, ink)
    digits((0.202, -0.118, 0.24), "108", 0.016, ink)
    with part("Needle", (0.143, -0.12, 0.254)):
        box((0.143, -0.12, 0.255), (0.004, 0.002, 0.069), shop_red, 0)
    for key, x in [("Volume", 0.094), ("Tune", 0.192)]:
        disk((x, -0.098, 0.138), 0.046, 0.021, oil, n=14)
        with part(key, (x, -0.13, 0.138)):
            disk((x, -0.129, 0.138), 0.037, 0.039, cream, n=14)
            disk((x, -0.149, 0.138), 0.028, 0.008, brass, n=13)
            box((x, -0.154, 0.156), (0.004, 0.002, 0.021), iron, 0)
        motion(key, "z", [-138, 138] if key == "Tune" else [-124, 124])
    for z in (0.059, 0.068):
        box((0.141, -0.097, z), (0.143, 0.008, 0.004), brass, 0.001)
    flat_panel((0, 0.096, 0.141), 0.345, 0.139, 0.014, 0.017, "2f5e5e")
    box((0, 0.104, 0.187), (0.065, 0.011, 0.011), iron, 0.003)
    for x in row(12, 0.023):
        flat_panel((x, 0.097, 0.276), 0.01, 0.064, 0.004, 0.004, oil, n=2)
    for x in [-0.21, 0.21]:
        fasten((x, 0.094, 0.086), 0.016, Y)
    for x in row(4, 0.034):
        box(
            (x - 0.09, 0.001, 0.359),
            (0.029, 0.053, 0.019),
            shop_red if x < -0.049 else ivory,
            0.003,
        )
    strip(
        [
            (-0.192, -0.008, 0.336),
            (-0.192, -0.008, 0.424),
            (-0.181, -0.008, 0.442),
            (0.181, -0.008, 0.442),
            (0.192, -0.008, 0.424),
            (0.192, -0.008, 0.336),
        ],
        0.03,
        0.017,
        gun,
        Y,
    )
    box((0, -0.008, 0.443), (0.248, 0.047, 0.038), walnut, 0.009)
    base = (0.218, 0.056, 0.375)
    disk((0.218, 0.056, 0.358), 0.021, 0.024, iron, Z, n=11)
    with part("Aerial", base), at(base, rot=(0, 0.39, 0)):
        disk(O, 0.014, 0.024, brass, n=11)
        cyl((0, 0, 0.104), 0.008, 0.203, gun, n=9)
        cyl((0, 0, 0.291), 0.005, 0.191, steel, n=9)
        ell((0, 0, 0.386), 0.011, brass, n=9)
    motion("Needle", "x", [-0.078, 0.078], "slide")
    motion("Aerial", "z", [-41, 58])
    note(
        clearance=["Needle", "Volume", "Tune"],
        drive_ratios={"Tune": {"Needle": 0.078 / 138}},
        ground=0,
    )


def trailing_heart(p, w, theta, c):
    with at(p, (0, 0.197, theta), w):
        pts = [
            (0, 0),
            (-0.45, 0.154),
            (-0.751, -0.089),
            (-0.782, -0.57),
            (-0.577, -0.981),
            (-0.038, -1.593),
            (0.536, -1.053),
            (0.774, -0.574),
            (0.727, -0.122),
            (0.435, 0.125),
        ]
        verts = [(x, 0.109 + 0.264 * x * x - 0.058 * z, z) for x, z in pts] + [
            (0.041, -0.113, -0.437)
        ]
        faces = [(10, j, (j + 1) % 10) for j in range(10)]
        mesh(verts, faces, c)
        mesh(
            [(x, y + 0.067, z) for x, y, z in verts],
            [f[::-1] for f in faces],
            tone(c, 0.736),
        )
        mesh(
            verts[:10] + [(x, y + 0.067, z) for x, y, z in verts[:10]],
            [(j, 10 + j, 10 + (j + 1) % 10, (j + 1) % 10) for j in range(10)],
            tone(c, 0.74),
        )
        painted_vein = [(0, 0.109, 0), (0.04, -0.117, -0.412), (-0.018, 0.177, -1.39)]
        tube(painted_vein, 0.025, tone(c, 1.206), n=4)


def basket_ivy():
    edit(
        "Hung a glazed flowerpot in a knotted three-cord sling. Different-length trailing shoots carry folded heart leaves that turn towards the window. The hanger can be hidden for shelf use."
    )
    h = 0.706
    socket("Pot", (0, 0, h))
    lathe(
        (0, 0, h),
        [
            (0.074, 0),
            (0.103, 0.016),
            (0.133, 0.073),
            (0.144, 0.134),
            (0.143, 0.178),
            (0.148, 0.192),
            (0.139, 0.208),
            (0.128, 0.208),
            (0.123, 0.14),
        ],
        gloss("38756a"),
        19,
    )
    ring((0, 0, h + 0.177), 0.145, 0.011, "86a27d", n=19, k=6)
    cyl((0, 0, h + 0.164), 0.134, 0.017, "63372a", n=18)
    with part("Sling", (0, 0, h + 0.714)):
        for j in range(3):
            with at(rot=(0, 0, j * T / 3 + 0.712)):
                tube(
                    [
                        (0, 0, h - 0.006),
                        (0.093, 0, h + 0.008),
                        (0.151, 0, h + 0.114),
                        (0.151, 0, h + 0.187),
                        (0.016, 0, h + 0.618),
                    ],
                    0.0085,
                    maple,
                    n=7,
                )
                for z in (0.121, 0.174):
                    ell((0.15, 0, h + z), 0.016, beech, n=7)
        cyl((0, 0, h + 0.613), 0.026, 0.071, brass, n=9)
        ring((0, 0, h + 0.669), 0.046, 0.009, iron, F, n=13, k=5)
        socket("Hang", (0, 0, h + 0.714))
    r = rng()
    for j in range(6):
        a = j * T / 6 - 0.059
        n = [6, 8, 6, 4, 5, 7][j]
        with at((0, 0, h), rot=(0, 0, a)):
            path = [
                (0, 0, 0.172),
                (0.046, -0.065, 0.256),
                (0.033, -0.146, 0.262),
                (0.011, -0.197, 0.217),
            ]
            for k in range(n):
                path.append(
                    (
                        0.027 * sin(k * 1.204 + j),
                        -0.22 - 0.031 * cos(k * 1.233),
                        0.15 - k * 0.108,
                    )
                )
            tube(path, 0.007, "406331", n=6)
            for k, (x, y, z) in enumerate(path[1:]):
                sign = (-1) ** k
                p = (x + 0.039 * sign, y - 0.036, z + 0.012)
                stick((x, y, z), p, 0.005, "6a8736", n=5)
                w = r.uniform(0.054, 0.098) * (1 - 0.027 * k)
                trailing_heart(
                    p,
                    w,
                    sign * r.uniform(0.05, 0.746),
                    r.choice(["679538", "80a538", "486e32", "a7b847", "56843f"]),
                )


def clock_chalet():
    edit(
        "Carved a chalet clock with a scalloped roof, flower rosettes, pine weights and brass pendulum. Set the hands on separate shafts with the minute hand driving the hour hand."
    )
    oak = board("9f5932")
    center = 0.785
    socket("Wall", (0, 0.107, center))
    poly(
        [
            (-0.322, 0.486),
            (-0.331, 0.966),
            (0, 1.227),
            (0.331, 0.966),
            (0.322, 0.486),
            (0.24, 0.428),
            (-0.24, 0.428),
        ],
        0,
        0.157,
        oak,
        F,
    )
    box((0, 0.092, 0.782), (0.42, 0.030, 0.499), walnut, 0.006)
    box((0, 0, 0.446), (0.724, 0.203, 0.057), walnut, 0.009)
    for s in sides:
        a = (0.41 * s, 0, 0.953)
        b = (0, 0, 1.261)
        beam(a, b, (0.26, 0.067), walnut, 0.009)
        for t in range(7):
            x = 0.389 * s - 0.053 * t * s
            z = 1.004 + 0.039 * t
            box(
                (x, 0, z),
                (0.092, 0.292, 0.032),
                board("b33e2f" if t % 2 else "a53623"),
                0.005,
                (0, 0.518 * s, 0),
            )
        for x, z in [(0.268, 0.512), (0.278, 0.965)]:
            with at((s * x, -0.079, z)):
                for u, v in circle(6):
                    ell(
                        (0.027 * u, 0, 0.027 * v), (0.014, 0.01, 0.014), ivory, n=6, m=4
                    )
                disk((0, -0.008, 0), 0.016, 0.018, brass, n=10)
        x = 0.223 * s
        y = 0.025
        extra = 0.061 if s > 0 else 0
        stick((x, y, 0.449), (x, y, 0.218 + extra), 0.005, brass, n=6)
        with at((x, y, 0.075 + extra)):
            lathe(
                O,
                [
                    (0.011, 0),
                    (0.029, 0.031),
                    (0.047, 0.087),
                    (0.047, 0.136),
                    (0.036, 0.172),
                    (0.019, 0.205),
                ],
                "M8e5b30",
                n=12,
            )
            for j in range(5):
                disk((0, 0, 0.079 + j * 0.019), 0.049, 0.009, brass, Z, n=10, b=0)
    disk((0, -0.084, center), 0.275, 0.063, walnut, n=32)
    disk((0, -0.113, center), 0.246, 0.022, cream, n=32)
    ring((0, -0.119, center), 0.246, 0.011, brass, F, 32, 6)
    for i, (u, v) in enumerate(circle(12)):
        if i % 3:
            disk((u * 0.21, -0.124, center + v * 0.21), 0.011, 0.005, umber, n=8)
        else:
            digits(
                (u * 0.197, -0.126, center + v * 0.201),
                str((3 - i) % 12 or 12),
                0.044,
                bark,
                r=0.081,
            )
    for name, angle, length, y, col, width in [
        ("Hour", -1.024, 0.142, -0.135, ink, 0.014),
        ("Minute", 1.063, 0.192, -0.15, iron, 0.009),
    ]:
        p = (0, y, center)
        with part(name, p), at(p, (0, angle, 0)):
            poly(
                [
                    (-width, -0.027),
                    (width, -0.027),
                    (width, length * 0.69),
                    (1.614 * width, length * 0.77),
                    (0, length),
                    (-1.614 * width, length * 0.77),
                    (-width, length * 0.69),
                ],
                0,
                0.009,
                col,
                F,
            )
            disk(O, 0.028, 0.013, col, n=12)
        motion(name, "z")
    disk((0, -0.164, center), 0.02, 0.014, brass, n=13)
    # The pivot is just below the case. Its swing never crosses the two weights.
    with part("Pendulum", (0, -0.032, 0.415)):
        cyl((0, -0.032, 0.266), 0.011, 0.295, brass, n=10)
        disk((0, -0.032, 0.093), 0.088, 0.039, brass, n=19)
        disk((0, -0.055, 0.093), 0.06, 0.012, "M8e5b30", n=14)
        disk((0, -0.061, 0.093), 0.049, 0.007, brass, n=14)
    motion("Pendulum", "z", [-14, 14])
    note(
        clearance=["Pendulum", "Hour", "Minute"],
        drive_ratios={"Minute": {"Hour": 1 / 12}},
    )


def rag():
    edit(
        "Fitted the looped cotton rag to the beech bench edge. Gave its corners different lengths, wove two narrow red selvedges and pushed a grease stain into the yarn."
    )
    c = "Ff6d9aa"
    socket("Edge")

    def point(u, v):
        x = u * 0.185
        ripple = 0.008 * sin(3 * P * u + 0.38) + 0.0038 * cos(6.84 * u + 2.53 * v)
        h = 0.658 * v - 0.302
        if h < -0.024:
            q = (-0.024 - h) / 0.278
            return (
                x,
                -0.013 - 0.027 * q + ripple - 0.003,
                h + 0.012 + q * (0.047 * u + 0.013 * cos(6 * u)),
            )
        if h < 0.017:
            a = P * 0.5 * (h + 0.024) / 0.041
            return (
                x,
                0.015 - 0.031 * cos(a) + ripple,
                -0.019 + 0.033 * sin(a) + 0.1 * ripple,
            )
        return (x, h + 0.004, 0.012 + ripple * 0.421 + 0.003 * cos(22 * h))

    for start, end, n, col in [
        (0, 0.053, 1, c),
        (0.053, 0.078, 1, "Fc04c3e"),
        (0.078, 0.103, 1, c),
        (0.103, 0.121, 1, "Fc04c3e"),
        (0.121, 0.421, 7, c),
        (0.421, 0.494, 5, c),
        (0.494, 1, 7, c),
    ]:
        a = len(source.model.active.v)
        surface(
            [
                [point(i / 9 - 1, start + (end - start) * j / n) for i in range(19)]
                for j in range(n + 1)
            ],
            col,
            back=col,
            thickness=0.0055,
        )
        if col == c:

            def stain(p):
                f = exp(
                    -(((p.x + 0.034) / 0.081) ** 2)
                    - ((p.z + 0.114) / 0.069) ** 2
                    - (p.y / 0.143) ** 2
                ) + 0.541 * exp(
                    -(((p.x - 0.077) / 0.056) ** 2)
                    - ((p.z + 0.142) / 0.043) ** 2
                    - (p.y / 0.098) ** 2
                )
                return mix(c, "F614637", min(0.71, round(f * 11) * 0.067))

            grade(a, stain)


def stay_clear():
    edit(
        "Replaced the placeholder lines with a painted safety sign. A hanging crate, pedestrian and diagonal no-entry slash convey the warning without words."
    )
    socket("Wall", (0, 0, 0.412))
    flat_panel((0, -0.01, 0.414), 0.644, 0.82, 0.02, 0.024, cream)
    with at((0, -0.02, 0.414), (P / 2, 0, 0)):
        flat_panel((0, 0, 0.003), 0.608, 0.785, 0.01, 0.016, ivory, Z)
        for s in sides:
            for v in sides:
                fasten((s * 0.293, v * 0.376, 0.009), 0.011, Z)
        for x in row(10, 0.053):
            for s in sides:
                poly(
                    [
                        (x - 0.024, 0.332 * s),
                        (x + 0.001, 0.332 * s),
                        (x + 0.024, 0.282 * s),
                        (x - 0.001, 0.282 * s),
                    ],
                    0.009,
                    0.002,
                    claret,
                )
        disk((0, 0, 0.009), 0.264, 0.004, "f4c75d", Z, n=32)
        # Hand and head point away from the suspended load.
        for s in sides:
            dash([(0.0, 0.235), (0.103 * s, 0.159)], ink, 0.014, 0.013, 0.004)
        box((0, 0.096, 0.013), (0.242, 0.131, 0.008), ink, 0.005)
        box((0, 0.096, 0.017), (0.215, 0.103, 0.004), honey, 0.003)
        for s in sides:
            dash([(s * 0.098, 0.138), (-s * 0.098, 0.052)], ink, 0.02, 0.012, 0.003)
        ink_drop(-0.087, -0.026, 0.033, 0.033, ink, 0.018)
        dash(
            [(-0.086, -0.051), (-0.077, -0.124), (-0.106, -0.163), (-0.149, -0.16)],
            ink,
            0.018,
            0.036,
        )
        dash([(-0.074, -0.114), (-0.018, -0.163), (0.022, -0.216)], ink, 0.018, 0.032)
        dash(
            [
                (-0.181, -0.084),
                (-0.155, -0.052),
                (-0.072, -0.074),
                (-0.02, -0.038),
                (0.027, -0.089),
            ],
            ink,
            0.018,
            0.028,
        )
        ring((0, 0, 0.021), 0.259, 0.022, redink, n=32, k=6)
        dash([(-0.181, 0.184), (0.183, -0.184)], redink, 0.028, 0.044, 0.012)


def bellis(p, r, a, k=0):
    with at(p, rot=a, scale=r):
        for j in range(9 - k):
            with at(rot=(0, 0, T * j / (9 - k) + 0.112 * k)):
                # Petals curve up from a warm throat to a pale broad end.
                surface(
                    [
                        [(w * u, y, z - 0.066 * (1 - u * u)) for u in (-1, 0, 1)]
                        for w, y, z in [
                            (0.094, 0.127, 0.0),
                            (0.221, 0.496, 0.059),
                            (0.234, 0.861, 0.148),
                            (0.138, 1, 0.148),
                        ]
                    ],
                    "fff2ca" if j % 2 else "fff8db",
                    back="e6c18a",
                    thickness=0.047,
                )
        ell((0, 0, 0.075), (0.317, 0.317, 0.206), "efb02e", n=10, m=5)
        ell((0, 0, -0.058), (0.26, 0.26, 0.117), "718d39", n=9, m=4)


def daisies():
    edit(
        "Threw a tapered terracotta pot with a dipped cream band, dark soil and a rim. Gathered different heights of daisies into a loose fan, each with cupped two-sided petals."
    )
    claypot = "bf643e"
    socket("Seat")
    lathe(
        O,
        [
            (0.122, 0),
            (0.131, 0.014),
            (0.164, 0.213),
            (0.183, 0.221),
            (0.187, 0.237),
            (0.184, 0.278),
            (0.171, 0.29),
            (0.157, 0.284),
            (0.15, 0.231),
        ],
        claypot,
        24,
    )
    lathe(
        O,
        [(0.163, 0.18), (0.166, 0.204), (0.161, 0.205), (0.158, 0.182)],
        "f4c98e",
        24,
        cap=False,
        closed=True,
    )
    ring((0, 0, 0.253), 0.185, 0.0045, gloss("e5935b"), n=24, k=6)
    disk((0, 0, 0.242), 0.161, 0.033, "573523", Z, n=19)
    r = rng()
    for j in range(12):
        with at((0, 0, 0.257), rot=(0.03, 0.099 * sin(8 * j), 2.317 * j)):
            lobe(
                O,
                (r.uniform(0.064, 0.12), r.uniform(0.164, 0.262), 0.493),
                "548337" if j % 3 else "7b9635",
                rot=(1.093 - 0.031 * j, 0, 0),
                fold=0.029,
                curve=-0.118,
                n=4,
            )
    for j, (x, y, z, s) in enumerate(
        [
            (0.031, 0.043, 0.653, 0.084),
            (-0.067, 0.113, 0.541, 0.058),
            (-0.201, -0.018, 0.532, 0.073),
            (-0.108, -0.049, 0.597, 0.079),
            (0.177, 0.078, 0.537, 0.07),
            (0.113, -0.103, 0.513, 0.076),
            (0.205, -0.072, 0.455, 0.068),
            (-0.072, -0.177, 0.481, 0.063),
            (0.004, -0.109, 0.535, 0.065),
        ]
    ):
        path = bez(
            [
                (0.031 * x, 0.02 * y, 0.243),
                (0.3 * x, 0.73 * y, 0.406),
                (0.808 * x, 0.956 * y, z - 0.064),
                (x, y, z),
            ],
            7,
        )
        tube(path, 0.0068, leaf, n=6)
        bellis(
            (x, y, z),
            s,
            (0.848 - 0.274 * y * 4 + 0.096 * sin(j * 2), x * 2.142, j * 0.382 - 0.241),
            j % 2,
        )
    socket("Stem", (0, 0, 0.26))
    note(ground=0)


def coffee_mug():
    edit(
        "Drew a blue mountain range around an ivory enamel cup with a chip at the handle and a rolled ink rim. Made the dark drink a separate piece so the hollow mug also works empty."
    )
    c = gloss("f5e3bf")
    socket("Seat")
    lathe(
        O,
        [
            (0.048, 0),
            (0.055, 0.002),
            (0.058, 0.009),
            (0.059, 0.104),
            (0.061, 0.109),
            (0.058, 0.114),
            (0.054, 0.113),
            (0.054, 0.011),
            (0.049, 0.007),
        ],
        c,
        25,
    )
    ring((0, 0, 0.111), 0.059, 0.0049, engine_blue, n=25, k=6)
    ring((0, 0, 0.008), 0.057, 0.0025, engine_blue, n=25, k=5)
    path = bez(
        [(0.054, 0, 0.093), (0.127, 0, 0.117), (0.132, 0, 0.005), (0.054, 0, 0.032)], 18
    )
    tube(path, 0.0086, c, n=8)
    for z in [0.031, 0.091]:
        ell((0.057, 0, z), (0.009, 0.017, 0.014), c, n=9, m=6)
    for i in range(4):
        # Longitude samples follow the enamel rather than a flat label.
        theta = 0.251 + i * 0.501
        pts = [
            (-0.2505, 0.039),
            (-0.172, 0.055),
            (-0.027, 0.077),
            (0.156, 0.058),
            (0.2505, 0.039),
        ]
        rows = [
            [
                (
                    0.05945 * cos(theta + u),
                    -0.05945 * sin(theta + u),
                    v if upper else 0.029,
                )
                for u, v in pts
            ]
            for upper in (0, 1)
        ]
        surface(
            rows,
            engine_blue if i % 2 else "427b93",
            reverse=True,
            back="415877",
            thickness=0.0017,
        )
        if i % 2:
            rows = [
                [
                    (
                        0.05971 * cos(theta + u),
                        -0.05971 * sin(theta + u),
                        v if upper else q,
                    )
                    for u, v, q in [
                        (-0.138, 0.059, 0.057),
                        (-0.069, 0.071, 0.064),
                        (-0.027, 0.077, 0.06),
                        (0.031, 0.071, 0.064),
                        (0.118, 0.06, 0.058),
                    ]
                ]
                for upper in (0, 1)
            ]
            surface(rows, ivory, reverse=True)
    for a, z, d in [(0.29, 0.099, 0.004), (0.4, 0.101, 0.002), (2.993, 0.01, 0.004)]:
        ell(
            (0.0583 * cos(a), -0.0583 * sin(a), z),
            (0.0017, d, d * 0.708),
            iron,
            rot=(0, 0, -a),
            n=7,
            m=4,
        )
    with part("Coffee", (0, 0, 0.094)):
        cyl((0, 0, 0.051), 0.0536, 0.086, gloss("592819"), n=25)
        ring((0, 0, 0.094), 0.05, 0.0033, gloss("ac5433"), n=23, k=5)
        for j in range(4):
            ell(
                (0.046 * cos(2.47 + 0.17 * j), 0.046 * sin(2.47 + 0.17 * j), 0.0945),
                0.0029,
                gloss("dd9151"),
                n=7,
                m=4,
            )
    socket("Grip", (0.112, 0, 0.063))
    socket("Lip", (0, 0, 0.116))
    note(ground=0)


def wall_calendar():
    edit(
        "Bound a June calendar with wire loops, a lakeside mountain print and thirty dated cells. The pencilled ring on the seventeenth is a movable piece, matching the desk slip."
    )
    socket("Wall", (0, 0, 0.4))
    flat_panel((0, -0.019, 0.389), 0.585, 0.781, 0.038, 0.019, board("975533"))
    flat_panel((0, -0.045, 0.385), 0.562, 0.749, 0.019, 0.011, ivory)
    with at((0, -0.055, 0.579), rot=(P / 2, 0, 0)):
        box(O, (0.533, 0.291, 0.006), "83bacf", 0.001)
        ink_drop(0.139, 0.074, 0.049, 0.049, "ffdd88", 0.006, n=15)
        painted(
            [
                (-0.261, -0.097),
                (-0.261, 0.026),
                (-0.19, 0.085),
                (-0.112, 0.019),
                (-0.041, 0.131),
                (0.086, 0.006),
                (0.199, 0.073),
                (0.259, 0.028),
                (0.259, -0.097),
            ],
            "556d88",
            0.011,
        )
        painted(
            [
                (-0.092, 0.051),
                (-0.041, 0.131),
                (0.012, 0.078),
                (-0.021, 0.086),
                (-0.031, 0.069),
                (-0.054, 0.091),
            ],
            ivory,
            0.015,
        )
        painted(
            [
                (-0.261, -0.122),
                (-0.261, -0.023),
                (-0.119, 0.04),
                (0.03, -0.047),
                (0.189, 0.018),
                (0.259, 0.001),
                (0.259, -0.122),
            ],
            "477649",
            0.018,
        )
        box((0, -0.097, 0.021), (0.523, 0.091, 0.007), "3e928d", 0)
        for j in range(7):
            box(
                (0.142 + 0.025 * sin(j * 2), -0.064 - 0.011 * j, 0.026),
                (0.089 - 0.006 * j, 0.004, 0.003),
                "fbda82",
                0,
            )
        for x in [-0.217, -0.185, -0.121]:
            painted(
                [
                    (x - 0.04, -0.136),
                    (x, 0.037 + sin(127 * x) * 0.046),
                    (x + 0.034, -0.136),
                ],
                "234e42",
                0.031,
            )
    for x in row(7, 0.078):
        ring((x, -0.027, 0.758), 0.036, 0.005, iron, X, n=16, k=5)
    with at((0, -0.055, 0.394), rot=(P / 2, 0, 0)):
        for strokes in [
            [
                (-0.06, 0.021),
                (-0.024, 0.021),
                (-0.024, -0.011),
                (-0.037, -0.02),
                (-0.056, -0.01),
            ],
            [
                (-0.007, 0.021),
                (-0.007, -0.013),
                (0.003, -0.02),
                (0.016, -0.014),
                (0.016, 0.021),
            ],
            [(0.035, -0.021), (0.035, 0.021), (0.058, -0.021), (0.058, 0.021)],
        ]:
            dash(strokes, oceanink, 0.003, 0.006, 0.003)
    for j in range(6):
        box((0, -0.056, 0.034 + j * 0.062), (0.516, 0.002, 0.0024), sand, 0)
    for j in range(30):
        x = (j % 7 - 3) * 0.073
        z = 0.316 - 0.062 * (j // 7)
        digits(
            (x, -0.0557, z),
            str(j + 1),
            0.032,
            claret if j % 7 >= 5 else "405263",
            r=0.061,
        )
        if j == 16:
            with part("Circle", (x, -0.06, z)):
                ring((x, -0.06, z), 0.028, 0.0038, redink, F, n=15, k=5)
    socket("First", (-0.219, -0.06, 0.316))
    note(date_grid=dict(columns=7, rows=5, step=[0.073, -0.062], count=30, circled=17))


def swept_up():
    edit(
        "Fanned two rows of bristles beneath a screw-fixed broom head. Added a hanging loop, painted ferrule and a separate bent dustpan with an open mouth and shovel grip."
    )
    x = -0.154
    box((x, 0, 0.144), (0.427, 0.122, 0.068), maple, 0.013)
    box((x, 0, 0.165), (0.342, 0.095, 0.037), shop_red, 0.011)
    cyl((x, 0, 0.215), 0.033, 0.104, engine_blue, n=13)
    cyl((x, 0, 0.881), 0.019, 1.337, beech, n=12)
    for v in sides:
        stick((x + 0.116 * v, 0, 0.17), (x + 0.019 * v, 0, 0.281), 0.008, gun, n=7)
        fasten((x + 0.14 * v, 0, 0.186), 0.013)
        fasten((x + 0.031 * v, 0, 0.21), 0.012, (v, 0, 0))
    for j in range(3):
        disk((x, 0, 0.239 + j * 0.014), 0.034, 0.008, brass, Z, n=12)
    r = rng()
    for v in sides:
        for u in row(17, 0.023):
            top = (x + u, v * 0.019, 0.118)
            bottom = (x + u * 1.108, 0.038 * v + r.uniform(-0.006, 0.006), 0.003)
            stick(
                top,
                bottom,
                0.012,
                r.choice(["bb7342", "c58242", "985630", "e3a452"]),
                0.019,
                n=5,
            )
    cyl((x, 0, 1.494), 0.023, 0.119, shop_red, n=12)
    ring((x, 0, 1.577), 0.037, 0.01, iron, F, n=12, k=6)
    socket("Grip", (x, 0, 1.114))
    with part("Pan", (0.214, 0, 0)), at((0.214, 0, 0), rot=(0, 0, -0.227)):
        c = gloss("317277")
        pts = [
            (-0.127, -0.174),
            (0.127, -0.174),
            (0.103, 0.141),
            (0.078, 0.162),
            (-0.078, 0.162),
            (-0.103, 0.141),
        ]
        poly(pts, 0.006, 0.012, c)
        box((0, -0.173, 0.009), (0.261, 0.029, 0.016), rubber, 0.004)
        box((0, 0.145, 0.063), (0.199, 0.021, 0.119), c, 0.011)
        for s in sides:
            with at((0.108 * s, 0, 0), rot=mat((0, 0, 0.074 * s)) @ SIDE):
                poly(
                    [
                        (-0.166, 0.006),
                        (0.149, 0.006),
                        (0.146, 0.117),
                        (0.031, 0.105),
                        (-0.129, 0.046),
                    ],
                    0,
                    0.017,
                    c,
                )
            tube(
                [
                    (0.12 * s, -0.15, 0.027),
                    (0.104 * s, 0.022, 0.11),
                    (0.096 * s, 0.138, 0.12),
                    (0, 0.145, 0.12),
                ],
                0.007,
                teal,
                n=7,
            )
        disk((0, 0.133, 0.107), 0.046, 0.049, gun, n=10)
        tube(
            [(0, 0.15, 0.105), (0, 0.202, 0.131), (0, 0.229, 0.186), (0, 0.25, 0.365)],
            0.023,
            gun,
            n=8,
        )
        stick((0, 0.24, 0.293), (0, 0.26, 0.419), 0.027, teal, n=10)
        ring((0, 0.261, 0.433), 0.025, 0.01, teal, F, n=12, k=6)
        socket("PanGrip", (0, 0.247, 0.357))
    socket("Base")
    note(ground=0)
