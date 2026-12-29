"""Utility props. Four individually hung wires on crossarms and two per pylon level."""

from streetscape import *
from lamplight import hood


def bell_insulator(base, body="Jb8dad6", rings=3, r=0.113, step=0.062, pin=0.125):
    with at(base):
        cyl((0, 0, 0.061), 0.042, 0.189, iron, n=9)
        lathe(
            (0, 0, pin),
            [
                (r * f, i * step + h * step)
                for i in range(rings)
                for f, h in [(1, 0), (0.986, 0.241), (0.429, 0.72), (0.405, 1)]
            ],
            body,
            n=10,
        )
        h = pin + rings * step
        cyl((0, 0, h + 0.015), r * 0.461, 0.086, "M464754", n=9)
        cyl((0, 0, h + 0.046), r * 0.699, 0.028, gun, n=10)
    return pin + rings * step + 0.049


def pole_fix(p, w, c=gun):
    with at(p):
        box(O, (w, 0.054, 0.083), c, 0.005)
        for x in sides:
            disk((x * (w * 0.5 - 0.05), -0.03, 0), 0.028, 0.049, steel, n=6, b=0)


def wood_pole(double=False):
    h = 7.837
    turned(
        O,
        [
            (0.192, 0),
            (0.179, 0.56),
            (0.158, 2.8),
            (0.145, 4.7),
            (0.137, 7.718),
            (0.128, h),
        ],
        board("935e44"),
        n=12,
        shade=lambda a, r, z, k: mix(
            "603d32", "b98660", 0.51 + 0.307 * sin(a * 5.11) + 0.09 * k / 5
        ),
    )
    lathe(
        O,
        [(0.218, 0), (0.206, 0.487), (0.211, 0.502), (0.221, 0.516), (0.197, 0.563)],
        "M555965",
        n=14,
    )
    for z in (0.094, 0.374):
        cyl((0, 0, z), 0.221, 0.043, gun, n=14)
    cyl((0, 0, h), 0.152, 0.073, gun, n=12)
    round_post((0, 0, h * 0.5), 0.16, h)
    groups = []
    for j in range(1 + int(double)):
        z = 7.533 - 0.911 * j
        box((0, -0.191, z), (3.416, 0.177, 0.227), board("d68e50"), 0.016)
        pole_fix((0, -0.286, z), 0.359)
        pole_fix((0, 0.138, z), 0.321)
        for s in sides:
            beam(
                (0, -0.113, z - 0.621),
                (s * 1.096, -0.252, z - 0.024),
                (0.05, 0.067),
                gun,
                0.007,
            )
            disk((s * 1.077, -0.292, z - 0.042), 0.037, 0.048, steel, n=6)
            if not j:
                box((s * 1.67, -0.191, z), (0.046, 0.182, 0.237), gun, 0.004)
        cyl((0, 0, z - 0.594), 0.169, 0.071, iron, n=14)
        g = []
        for x in (-1.462, -0.687, 0.687, 1.462):
            p = (x, -0.191, z + 0.09)
            b = bell_insulator(p, "J84c2b4" if not double else "Jf1e1b9", 3, 0.107)
            name = "Wire_" + str(j) + "_" + str(round(x * 10)).replace("-", "L")
            socket(name, (x, -0.191, z + 0.09 + b))
            g.append(name)
        groups.append(g)
    note(wire_rows=groups)


def phone_pole():
    edit(
        "Carved a tapered cedar butt and stepped crossarm with green ceramic pin insulators. The cable seats coincide with the four contacts of the span. Alternating climbing pegs stop below the braces."
    )
    wood_pole()
    for i in range(9):
        x = (-1) ** i
        z = 2.711 + 0.421 * i
        cyl((x * 0.232, 0, z), 0.023, 0.223, iron, X, n=7)
        stick((x * 0.327, 0, z), (x * 0.336, 0, z + 0.052), 0.022, gun, n=7)
    box((0, -0.169, 1.661), (0.192, 0.051, 0.331), "e2ad61", 0.017)
    for k in range(3):
        disk((0, -0.193, 1.561 + k * 0.1), 0.032, 0.027, brass, n=8)


def lightning_plate(p, r, c="f4c131"):
    with at(p, scale=r):
        poly(
            round_loop([(-0.613, -0.428), (0.613, -0.428), (0, 0.629)], 0.093),
            0,
            0.037,
            ink,
            F,
        )
        poly([(-0.484, -0.361), (0.484, -0.361), (0, 0.487)], 0.018, 0.022, c, F)
        poly(
            [
                (-0.039, 0.264),
                (0.139, 0.264),
                (0.016, 0.027),
                (0.173, 0.044),
                (-0.098, -0.28),
                (-0.014, -0.048),
                (-0.162, -0.08),
            ],
            0.031,
            0.016,
            ink,
            F,
        )


def step_down():
    edit(
        "Separated the transformer cans and added a support cradle, braced shelf, a pair of top bushings on each lid and looped black jumpers to the second crossarm. Both tiers can carry the common span."
    )
    wood_pole(True)
    box((0, 0, 4.537), (2.074, 0.662, 0.131), gun, 0.013)
    for s in sides:
        beam((s * 0.091, 0, 3.912), (s * 0.911, 0, 4.527), 0.082, gun, 0.006)
        with at((s * 0.576, 0, 4.594)):
            lathe(
                O,
                [
                    (0.303, 0),
                    (0.354, 0.051),
                    (0.368, 0.098),
                    (0.368, 1.041),
                    (0.399, 1.09),
                    (0.394, 1.152),
                    (0.272, 1.188),
                ],
                "M93a4ae",
                18,
            )
            for z in (0.178, 0.911, 1.121):
                cyl((0, 0, z), 0.379 if z < 1 else 0.418, 0.052, iron, n=16, b=0.005)
            lightning_plate((0, -0.366, 0.579), 0.328)
            for t in sides:
                x = t * 0.165
                h = bell_insulator((x, 0, 1.15), "J704536", 2, 0.085)
                target = 0.886 * s if s == t else 0.111 * s
                curl(
                    [
                        (x, 0, 1.15 + h),
                        (x, 0.15, 1.71),
                        (target * 1.36, 0.121, 1.755),
                        (target, -0.191, 2.48),
                    ],
                    0.024,
                    "R353640",
                    k=14,
                    n=7,
                )
        round_post((s * 0.576, 0, 5.165), 0.374, 1.139)
    for z in (3.915, 4.541):
        cyl((0, 0, z), 0.194, 0.082, iron, n=14)
    stick((0, 0.21, 0.034), (0, 0.168, 4.512), 0.032, steel, n=8)
    for z in (1.511, 3.007):
        cyl((0, 0, z), 0.198, 0.057, iron, n=14, b=0.003)


def trestle():
    edit(
        "Reconstructed the tower as a waisted, four-foot truss. Alternating diagonals meet at horizontal nodes. Three open triangular arms carry paired hanging strings, with a red navigation light above the crown."
    )
    levels = [
        (0.317, 2.079, 1.576),
        (2.085, 1.712, 1.248),
        (3.758, 1.362, 1.019),
        (5.434, 1.019, 0.859),
        (7.103, 0.731, 0.701),
        (8.308, 0.57, 0.57),
        (9.488, 0.536, 0.493),
        (10.51, 0.534, 0.491),
        (11.69, 0.506, 0.449),
        (12.73, 0.486, 0.449),
        (13.91, 0.419, 0.394),
        (14.916, 0.162, 0.15),
    ]
    for x in sides:
        for y in sides:
            base = (2.079 * x, 1.576 * y, 0.279)
            box(base, (0.748, 0.761, 0.558), "968d80", 0.055)
            box((base[0], base[1], 0.566), (0.494, 0.484, 0.092), iron, 0.009)
            blocker(base, (0.725, 0.742, 0.558))
            for j in range(len(levels) - 1):
                z, w, d = levels[j]
                z1, w1, d1 = levels[j + 1]
                p = (x * w, y * d, z)
                q = (x * w1, y * d1, z1)
                c = ferric(j)
                beam(p, q, 0.163 if j < 4 else 0.123, c, 0)
                if j < 5:
                    bar_bound(p, q, 0.102)
                if not j:
                    continue
                if x > 0:
                    beam(p, (-w, y * d, z), 0.112, c, 0)
                if y > 0:
                    beam(p, (x * w, -d, z), 0.11, c, 0)
                if j < 4:
                    p0 = (0, y * (d + d1) * 0.5, (z + z1) * 0.5)
                    v = (x * (w + w1) * 0.5, 0, (z + z1) * 0.5)
                    for node in [p, q]:
                        beam(node, p0, 0.067, gun, 0)
                        beam(node, v, 0.067, gun, 0)
                else:
                    if (j % 2 == 0) == (x > 0):
                        beam(p, (-x * w1, y * d1, z1), 0.073, c, 0)
                    if (j % 2 == 0) == (y > 0):
                        beam(p, (x * w1, -y * d1, z1), 0.073, c, 0)
    levels_out = []
    for k, (r, z) in enumerate([(3.052, 9.488), (3.552, 11.69), (2.709, 13.91)]):
        c = ferric(6 + k * 2)
        row_names = []
        for s in sides:
            tip = (s * r, 0, z)
            for t in sides:
                ang = (s * 0.481, t * 0.424, z)
                e = (s * 0.517, t * 0.462, z - 1.165)
                beam(ang, tip, 0.123, c, 0.005)
                beam(e, tip, 0.103, c, 0.005)
                beam(e, (s * (r + 0.5) * 0.5, t * 0.213, z), 0.071, c, 0)
                beam(
                    (s * (r + 0.5) * 0.5, t * 0.213, z),
                    (s * r * 0.69, t * 0.153, z - 0.402),
                    0.061,
                    c,
                    0,
                )
            with at(tip, (P, 0, 0)):
                h = bell_insulator(O, "J6ca9af", 6, 0.143, 0.094, 0.092)
                key = f"Line_{k}_" + ("Left" if s < 0 else "Right")
                socket(key, (0, 0, h))
                row_names.append(key)
        levels_out.append(row_names)
    box((0, 0, 14.928), (0.542, 0.517, 0.157), gun, 0.02)
    cyl((0, 0, 15.057), 0.157, 0.184, iron, n=12)
    with part("Warning", (0, 0, 15.242)):
        ell((0, 0, 15.228), (0.119, 0.119, 0.177), "Xff502d", n=10)
        bulb("Aviation", (0, 0, 15.297), "ff492f", 0.82, 2.317)
    note(wire_rows=levels_out)


def ferric(j):
    return "Mc55138" if j in [4, 5, 6, 10] else ("Md6d6c8" if j > 6 else gun)


def wires():
    edit(
        "Rehung the span to match the four ceramic seats on both local pole types. Each wire owns its endpoints and can be fitted independently. Two orange warning balls sit on the outer sagging conductor."
    )
    lines = []
    for j, x in enumerate([-1.462, -0.687, 0.687, 1.462]):
        key = "Cable_" + str(j)
        lines.append(key)

        def p(t):
            return (x, t * 9, -(1 - t * t) * [1.246, 1.332, 1.217, 1.314][j])

        with part(key, (x, -9, 0)):
            tube([p(i / 16) for i in range(-16, 17)], 0.026, "R342d38", n=7)
            for s, label in zip(sides, ["Start", "End"]):
                socket(key + label, p(s))
                stick(p(0.996 * s), p(0.963 * s), 0.043, gun, n=9)
                stick(p(0.932 * s), p(0.91 * s), 0.031, steel, n=9)
            if not j:
                for f in [-0.375, 0.375]:
                    with at(p(f)):
                        ell(O, 0.244, orange, n=12, m=6)
                        ring(O, 0.244, 0.022, ivory, Y, n=14, k=5)
    socket("Start", (0, -9, 0))
    socket("End", (0, 9, 0))
    note(wires=lines, span=["Start", "End"])


def valve_casting():
    edit(
        "Turned a hydrant casting with a waisted barrel, bolted bonnet, three ribbed caps and a pair of hanging chains. The pentagonal stem is free to turn in its brass packing nut."
    )
    c = "Jd5302d"
    lathe(
        O,
        [
            (0.242, 0),
            (0.251, 0.041),
            (0.244, 0.078),
            (0.198, 0.092),
            (0.177, 0.136),
            (0.154, 0.305),
            (0.164, 0.387),
            (0.164, 0.646),
            (0.187, 0.687),
            (0.217, 0.699),
            (0.221, 0.74),
        ],
        c,
        n=20,
    )
    lathe(
        O,
        [
            (0.216, 0.746),
            (0.229, 0.752),
            (0.224, 0.789),
            (0.194, 0.8),
            (0.182, 0.871),
            (0.154, 0.913),
            (0.111, 0.942),
            (0.069, 0.948),
        ],
        c,
        n=20,
    )
    cyl((0, 0, 0.74), 0.211, 0.023, iron, n=20)
    for j in range(8):
        a = T * j / 8 + P / 8
        cyl(rad(a, 0.203, 0.792), 0.021, 0.038, gun, n=6)
        cyl(rad(a, 0.209, 0.092), 0.022, 0.037, steel, n=6)
    cyl((0, 0, 0.946), 0.083, 0.049, brass, n=10)
    with part("Valve", (0, 0, 0.976)):
        lathe(
            (0, 0, 0.974),
            [
                (0.031, 0),
                (0.033, 0.028),
                (0.061, 0.034),
                (0.056, 0.107),
                (0.043, 0.112),
            ],
            "Mca8933",
            5,
            flat=True,
        )
        box((0.011, 0, 1.084), (0.066, 0.01, 0.009), ink, 0.001)
    motion("Valve", "y")
    for j in (-1, 0, 1):
        with at((0, 0, 0.503 + 0.058 * abs(j)), (0, 0, j * P / 2)):
            q = 1 if not j else 0.807
            with at((0, -0.105, 0), scale=q):
                lathe(
                    O,
                    [
                        (0.146, 0),
                        (0.144, 0.075),
                        (0.127, 0.117),
                        (0.132, 0.139),
                        (0.149, 0.149),
                        (0.152, 0.193),
                        (0.137, 0.207),
                    ],
                    c,
                    n=16,
                    axis=F,
                )
                disk((0, -0.217, 0), 0.126, 0.039, gun, n=16)
                for i in range(12):
                    x, v = sin(T * i / 12) * 0.121, cos(T * i / 12) * 0.121
                    stick(
                        (x, -0.211, v), (x * 0.925, -0.244, v * 0.925), 0.014, gun, n=6
                    )
                lathe(
                    (0, -0.223, 0),
                    [(0.112, 0), (0.118, 0.018), (0.097, 0.052), (0.045, 0.063)],
                    iron,
                    16,
                    axis=F,
                )
                lathe(
                    (0, -0.277, 0),
                    [(0.045, 0), (0.043, 0.058)],
                    brass,
                    5,
                    axis=F,
                    flat=True,
                )
                ring((0, -0.24, -0.108), 0.027, 0.01, brass, X, n=10, k=6)
            socket(("West", "Front", "East")[j + 1], (0, -0.105 - q * 0.34, 0))
    for s in sides:
        path = bez(
            [
                (s * 0.304, 0, 0.467),
                (s * 0.329, -0.195, 0.105),
                (s * 0.171, -0.322, 0.134),
                (s * 0.005, -0.357, 0.389),
            ],
            13,
        )
        for j, p in enumerate(path[:-1]):
            d = path[j + 1] - p
            with at(p + d * 0.5, aim(d) @ mat((0, 0, P * 0.5 * j))):
                tube(
                    [
                        (0, 0.018 * cos(a), 0.73 * d.length * sin(a))
                        for a in [T * k / 8 for k in range(8)]
                    ],
                    0.0064,
                    brass,
                    n=5,
                    loop=True,
                )
    round_post((0, 0, 0.459), 0.191, 0.918)
    round_post((0, 0, 0.555), 0.127, 0.786, X)
    note(clearance=["Valve"])


def fusebox(w, d, h, large):
    back = d / 2
    front = -back
    c = "M317069" if large else "M89a4ad"
    dark = "M1b5354" if large else "M45566b"
    # Skin and returned edge. The inside of the cabinet remains open.
    box((0, 0, 0.079), (w + 0.124, d + 0.125, 0.158), "908a7c", 0.024)
    box((0, 0, 0.2), (w + 0.021, d, 0.137), dark, 0.013)
    box((0, 0, h - 0.074), (w + 0.089, d + 0.132, 0.134), dark, 0.017)
    box((0, 0, h - 0.013), (w + 0.132, d + 0.16, 0.057), c, 0.02)
    box((0, back - 0.053, h * 0.5), (w - 0.03, 0.095, h - 0.2), c, 0.012)
    box((0, back - 0.111, h * 0.5), (w - 0.132, 0.052, h - 0.364), "24414a", 0.011)
    blocker((0, 0, h / 2), (w, d, h))
    for s in sides:
        box((s * (w / 2 - 0.041), 0, h * 0.514), (0.079, d - 0.02, h - 0.251), c, 0.009)
        for z in [0.383, h - 0.256]:
            box((0, back - 0.182, z), (w - 0.127, 0.113, 0.067), steel, 0.008)
        key = "Door_" + str((s + 1) // 2)
        pivot = (s * (w * 0.5 - 0.015), front - 0.061, h * 0.5 + 0.06)
        for z in [0.255, h - 0.135]:
            box((pivot[0], front - 0.018, z), (0.073, 0.11, 0.056), gun, 0.008)
            cyl((pivot[0], pivot[1], z), 0.046, 0.064, gun, n=10)
        with part(key, pivot):
            center = (s * (w * 0.25), front - 0.061, h * 0.5 + 0.06)
            with at(center):
                size = (w * 0.5 - 0.029, 0.083, h - 0.46)
                box(O, size, tone(c, 1.069), 0.013)
                blocker(O, size)
                pos = -s * (w * 0.25 - 0.09)
                box((pos, -0.063, 0.013), (0.077, 0.052, 0.211), dark, 0.011)
                disk((pos, -0.111, -0.021), 0.027, 0.071, brass, n=8)
                box((pos, -0.16, 0.016), (0.039, 0.041, 0.174), gun, 0.007)
                if not large and s == 1:
                    flat_panel((0, -0.045, 0.216), 0.252, 0.224, 0.038, 0.027, gun)
                    flat_panel((0, -0.066, 0.216), 0.204, 0.181, 0.013, 0.016, pane)
                    box((0, -0.07, 0.223), (0.164, 0.008, 0.047), "265054", 0)
                elif s < 0:
                    lightning_plate(
                        (0.072 if large else 0.027, -0.043, 0.294 if large else 0.192),
                        0.436 if large else 0.234,
                    )
                for j in range(5 if large else 3):
                    with at((0, -0.044, -h * 0.228 + 0.079 * j)):
                        box(O, (w * 0.332, 0.024, 0.049), ink, 0.003)
                        box(
                            (0, -0.026, 0.026),
                            (w * 0.354, 0.065, 0.027),
                            c,
                            0.004,
                            (-0.472, 0, 0),
                        )
                if large:
                    box((0, 0.051, 0.096), (0.68, 0.017, 0.55), "e4c486", 0.006)
                    for j in range(5):
                        y = 0.309 - j * 0.099
                        box((-0.04, 0.062, y), (0.514, 0.012, 0.027), bark, 0.004)
            for u in sides:
                cyl(
                    (pivot[0], pivot[1], pivot[2] + u * (h * 0.5 - 0.324)),
                    0.044,
                    0.188,
                    gun,
                    n=10,
                )
        motion(key, "y", [-108, 0] if s < 0 else [0, 108])
    note(clearance=["Door_0", "Door_1"], display_pose={"Door_0": -101, "Door_1": 101})
    socket("Panel", (0, front - 0.11, h * 0.5))


def switchyard():
    edit(
        "Opened the transformer enclosure and built the coil bank, ceramic risers and copper bus inside. Hatches swing clear of the side radiators. Louver hoods and the warning flash face the road."
    )
    w, d, h = 2.489, 1.488, 2.371
    fusebox(w, d, h, True)
    for s in sides:
        with at((s * (w * 0.5 + 0.078), 0, 1.081)):
            box(O, (0.223, 0.86, 1.35), gun, 0.026)
            for y in row(8, 0.129):
                box((s * 0.09, y, 0), (0.266, 0.05, 1.436), "M3e575d", 0.019)
            blocker((s * 0.085, 0, 0), (0.28, 0.979, 1.456))
    for j, x in enumerate(row(3, 0.689)):
        bell_insulator((x, 0.081, h - 0.02), "Jc0d7ce", 5, 0.195, 0.093, 0.089)
        with at((x, 0.043, 0.243)):
            lathe(
                O,
                [
                    (0.268, 0),
                    (0.271, 0.087),
                    (0.211, 0.133),
                    (0.214, 1.119),
                    (0.276, 1.151),
                    (0.257, 1.286),
                ],
                gun,
                n=12,
            )
            for k in range(8):
                cyl((0, 0, 0.201 + k * 0.121), 0.243, 0.096, copper, n=14)
            stick((0, 0, 1.206), (0, 0.023, 2.01), 0.067, brass)
            stick((0, 0, 1.394), (0, -0.338, 1.394), 0.035, copper)
            for s in sides:
                box((s * 0.16, -0.226, 0.639), (0.051, 0.037, 1.29), gun, 0.009)
    box((0, -0.291, 1.638), (2.011, 0.063, 0.116), copper, 0.017)


def relay_box():
    edit(
        "Built the street cabinet as a shallow blue-grey double door box. A rear conduit enters three coloured fuse rows. The two panel leaves turn independently and the meter can be read from the pavement."
    )
    w, d, h = 1.242, 0.523, 1.487
    fusebox(w, d, h, False)
    for j, z in enumerate([0.459, 0.798, 1.127]):
        box((0, 0.069, z), (1.009, 0.131, 0.087), gun, 0.012)
        for k, x in enumerate(row(6, 0.151)):
            box((x, -0.016, z), (0.139, 0.134, 0.229), ivory, 0.011)
            box((x, -0.093, z + 0.011), (0.097, 0.037, 0.116), ink, 0.006)
            box(
                (x, -0.122, z + 0.027),
                (0.083, 0.046, 0.056),
                [red, blue, gold][j],
                0.005,
            )
            disk((x, -0.087, z - 0.077), 0.014, 0.01, iron, n=7)
    for s in sides:
        tube(
            [
                (s * 0.366, 0.334, 0),
                (s * 0.366, 0.334, 0.553),
                (s * 0.399, 0.309, 0.614),
                (s * 0.396, 0.206, 0.66),
            ],
            0.048,
            gun,
            n=8,
        )
        cyl((s * 0.366, 0.334, 0.434), 0.056, 0.068, iron, n=10)


def storm_grate():
    edit(
        "Built a hinged grate over an open, recessed catch basin. Alternating rows let the road show through to the drain. The fixed iron frame sits level with the pavement and the lid opens against the rear curb."
    )
    c = "M394358"
    for s in sides:
        box((s * 0.572, 0, -0.151), (0.092, 0.744, 0.301), c, 0.008)
        box((0, s * 0.346, -0.151), (1.067, 0.075, 0.301), gun, 0.009)
        for t in sides:
            cyl((s * 0.567, t * 0.336, 0.002), 0.021, 0.006, steel, n=6, b=0.002)
        box((s * 0.497, 0, -0.131), (0.093, 0.623, 0.059), iron, 0.008)
        box((0, s * 0.278, -0.131), (0.947, 0.094, 0.059), iron, 0.006)
    box((0, 0, -0.313), (1.146, 0.709, 0.042), rubber, 0.011)
    pos = (0, 0.251, -0.046)
    for x in sides:
        cyl((x * 0.513, 0.251, -0.046), 0.042, 0.061, gun, X, n=12, b=0.002)
    with part("Grate", pos):
        cyl(pos, 0.039, 0.958, steel, X, n=12, b=0.003)
        blocker((0, -0.023, -0.041), (0.948, 0.529, 0.073))
        for s in sides:
            box((s * 0.454, -0.023, -0.046), (0.053, 0.524, 0.079), gun, 0.006)
            box((0, -0.024 + s * 0.241, -0.041), (0.949, 0.063, 0.072), c, 0.008)
        box((0, -0.023, -0.043), (0.932, 0.041, 0.079), c, 0.005)
        for j, x in enumerate(row(12, 0.08)):
            box((x, -0.032, -0.042), (0.039, 0.469, 0.076), "M687486", 0.005)
            if j % 2 == 0:
                box((x, -0.136, -0.004), (0.016, 0.158, 0.006), gun, 0.002)
    motion("Grate", "x", [-94, 0])
    socket("Cutout", (0, 0, 0))
    note(
        clearance=["Grate"],
        opening_below=[1.238, 0.772, 0.337],
        display_pose={"Grate": -74},
    )
    for s in sides:
        blocker((0.558 * s, 0, -0.153), (0.111, 0.761, 0.298))
        blocker((0, 0.343 * s, -0.153), (1.019, 0.074, 0.298))
    blocker((0, 0, -0.315), (1.126, 0.693, 0.036))


def town_basin():
    edit(
        "Hollowed a speckled stone basin and added a recessed drain, iron slats and a brass spout with a real bore. The T handle turns above it. The jug marker sits on the slats below the outlet."
    )
    s = "Qd4b28a"
    press(
        (0, -0.13, 0),
        [
            (0, 0.821, 1.112, 0.29),
            (0.078, 0.841, 1.134, 0.321),
            (0.337, 0.836, 1.106, 0.294),
            (0.397, 0.877, 1.15, 0.302),
            (0.416, 0.821, 1.115, 0.27),
            (0.416, 0.713, 1.007, 0.219),
            (0.372, 0.68, 0.987, 0.21),
            (0.133, 0.616, 0.894, 0.173),
        ],
        s,
        n=6,
    )
    press(
        (0, 0.243, 0),
        [
            (0.163, 0.551, 0.397, 0.112),
            (0.433, 0.523, 0.387, 0.113),
            (0.52, 0.431, 0.321, 0.109),
            (1.349, 0.402, 0.287, 0.078),
            (1.412, 0.524, 0.385, 0.079),
            (1.464, 0.534, 0.389, 0.079),
            (1.591, 0.141, 0.132, 0.05),
        ],
        s,
        n=4,
    )
    cyl((0, -0.299, 0.134), 0.119, 0.021, iron, n=16)
    for x in row(5, 0.036):
        box((x, -0.298, 0.144), (0.016, 0.127, 0.013), ink, 0.003)
    for j in row(7, 0.081):
        box((j, -0.279, 0.356), (0.027, 0.569, 0.025), gun, 0.007)
    for t in sides:
        box((0, -0.284 + t * 0.243, 0.347), (0.717, 0.031, 0.029), iron, 0.005)
    blocker((0, -0.13, 0.207), (0.823, 1.105, 0.411))
    blocker((0, 0.251, 0.938), (0.436, 0.325, 1.153))
    disk((0, 0.074, 1.13), 0.151, 0.093, "Mbd7139", n=20)
    disk((0, 0.019, 1.13), 0.108, 0.095, brass, n=14)
    tube(
        [
            (0, 0.027, 1.13),
            (0, -0.198, 1.13),
            (0, -0.266, 1.107),
            (0, -0.299, 1.07),
            (0, -0.308, 0.997),
        ],
        0.059,
        brass,
        12,
    )
    lathe(
        (0, -0.308, 0.978),
        [
            (0.032, -0.031),
            (0.078, -0.031),
            (0.081, 0.018),
            (0.067, 0.042),
            (0.036, 0.038),
        ],
        brass,
        n=14,
        cap=False,
        closed=True,
    )
    cyl((0, -0.31, 0.985), 0.036, 0.004, ink, n=12)
    cyl((0, -0.129, 1.182), 0.077, 0.13, brass, n=8)
    with part("Valve", (0, -0.129, 1.25)):
        cyl((0, -0.129, 1.285), 0.039, 0.07, copper, n=10)
        ell((0, -0.129, 1.321), (0.187, 0.043, 0.038), "J315e79", n=12, m=8, q=0.66)
        cyl((0, -0.129, 1.361), 0.023, 0.016, gilt, n=6)
    motion("Valve", "y", [0, 94])
    socket("Outlet", (0, -0.308, 0.945))
    socket("Jug", (0, -0.308, 0.369))
    note(clearance=["Valve"])


def coin_meter():
    edit(
        "A brass pointer sweeps the numbered dial behind a shallow crystal. The separate coin opening and turn lever sit above a locked collection door. The top lip keeps rain off the scale."
    )
    c = "M1c7679"
    cyl((0, 0, 0.639), 0.067, 1.276, "M596470", n=12)
    lathe(
        O,
        [
            (0.149, 0),
            (0.154, 0.054),
            (0.123, 0.068),
            (0.091, 0.26),
            (0.095, 0.312),
            (0.076, 0.362),
        ],
        iron,
        n=14,
    )
    lathe((0, 0, 1.138), [(0.078, 0), (0.138, 0.066), (0.146, 0.121)], gun, n=12)
    press(
        (0, 0, 1.215),
        [
            (-0.01, 0.249, 0.213, 0.051),
            (0.046, 0.359, 0.287, 0.071),
            (0.409, 0.36, 0.268, 0.061),
            (0.475, 0.284, 0.253, 0.07),
        ],
        c,
    )
    flat_panel((0, 0.14, 1.443), 0.291, 0.304, 0.031, 0.03, gun, Y, n=3)
    disk((0, 0.156, 1.462), 0.041, 0.027, brass, n=12)
    box((0, 0.174, 1.462), (0.008, 0.007, 0.039), ink, 0.001)
    flat_panel((0, -0.14, 1.531), 0.228, 0.082, 0.027, 0.022, steel)
    flat_panel((0, -0.156, 1.531), 0.119, 0.019, 0.011, 0.006, ink)
    disk((0, -0.156, 1.363), 0.096, 0.082, brass, b=0.009, n=16)
    with part("Winder", (0, -0.205, 1.363)):
        disk((0, -0.229, 1.363), 0.073, 0.056, gun, b=0.008, n=12)
        box((0, -0.266, 1.363), (0.052, 0.069, 0.21), brass, 0.021)
    disk((0, 0, 1.867), 0.289, 0.281, c, n=30, b=0.031)
    hood((0, -0.097, 1.867), 0.279, 0.163, gun, angle=-0.183, n=18)
    lathe(
        (0, -0.13, 1.867),
        [
            (0.279, 0),
            (0.281, 0.037),
            (0.27, 0.071),
            (0.238, 0.074),
            (0.233, 0.058),
            (0.234, 0),
        ],
        steel,
        n=28,
        cap=False,
        closed=True,
        axis=F,
    )
    a = Print("fff3d6", 256)
    a.disk("eec978", 50, 50, 6)
    a.fill(
        "d93d37",
        [(50, 50)]
        + [
            (50 + 49 * cos(k * P / 48), 50 + 49 * sin(k * P / 48))
            for k in range(37, 51)
        ],
    )
    asphalt_color = "283746"
    for j in range(25):
        angle = P - j * P / 24
        u, v = cos(angle), sin(angle)
        k = 36.3 if not j % 6 else 41.7
        a.line(
            asphalt_color,
            2.1 if j % 6 == 0 else 1.2,
            (50 + 44 * u, 50 + 44 * v),
            (50 + k * u, 50 + k * v),
        )
    for j in range(5):
        angle = P - j * P / 4
        a.text(
            asphalt_color,
            str(j * 15),
            50 + 27.7 * cos(angle),
            50 + 27.7 * sin(angle),
            11 if j else 6,
            8.1,
        )
    a.text(c, "MIN", 50, 27, 32.4, 11.6, 2.3)
    print_face((0, -0.155, 1.867), 0.498, 0.498, oval(0, 0, 0.249, n=32))
    with part("Needle", (0, -0.172, 1.867)):
        with at((0, -0.172, 1.867)):
            poly(
                [
                    (-0.011, -0.053),
                    (0.012, -0.053),
                    (0.007, 0.176),
                    (0, 0.219),
                    (-0.007, 0.167),
                ],
                0,
                0.009,
                "a91f30",
                F,
            )
            disk(O, 0.026, 0.02, brass, n=12)
    disk((0, -0.195, 1.867), 0.236, 0.012, "Tdefeff", n=30, b=0.002)
    motion("Winder", "z", [-90, 0])
    motion("Needle", "z", [-90, 90])
    round_post((0, 0, 0.632), 0.076, 1.264)
    blocker((0, 0, 1.657), (0.418, 0.326, 0.903))
    note(clearance=["Winder", "Needle"], display_pose={"Winder": -47, "Needle": 43})
