"""The garage is fitted with enamelled steel furniture and work-worn beech."""

from handtools import *
from loft import head, fir, sap, sawn, seasoned
from sitecargo import site_castor

oxblood = "88382f"
scarlet = "c94736"
verm = "de5843"
coolgray = "526879"
standgreen = "477860"
rackmint = "73aca1"
maple = board("dc9f63")


def cupboards(pos, width, depth, h, count, c=scarlet, serial=0, contents=None):
    # Extents include side plates. Draws down -Y. All sliding boxes are hollow.
    x0, y0, z0 = pos
    pitch = (h - 0.066) / count
    fw = width - 0.068
    with at(pos):
        for u in sides:
            box(
                (u * (width / 2 - 0.015), 0.024, h * 0.5),
                (0.029, depth - 0.048, h),
                tone(c, 0.877),
                0.005,
            )
            box(
                (0, 0.02, h * 0.5 + u * (h / 2 - 0.014)),
                (width - 0.028, depth - 0.04, 0.028),
                tone(c, 0.81),
                0.005,
            )
        box(
            (0, depth / 2 - 0.011, h * 0.5),
            (width - 0.012, 0.021, h - 0.013),
            tone(c, 0.719),
            0.003,
        )
        for j in range(count):
            z = h - 0.033 - pitch * (j + 0.5)
            w = fw - 0.028
            d = depth - 0.108
            height = pitch - 0.034
            y = -depth * 0.5
            prefix = "Drawer_%02d" % (j + serial + 1)
            for v in sides:
                box((v * (width / 2 - 0.032), 0, z), (0.008, d, 0.034), gun, 0.001)
            with part(prefix, (0, 0, z)), at((0, 0, z)):
                face = sawn(c, 0.021)
                box((0, y + 0.029, 0), (fw, 0.048, pitch - 0.008), face, 0.009)
                box((0, 0.0, -height * 0.5), (w, d, 0.014), coolgray, 0.002)
                box(
                    (0, 0.0, -height * 0.5 + 0.008),
                    (w - 0.027, d - 0.031, 0.004),
                    rubber,
                    0.001,
                )
                for t in sides:
                    box(
                        (t * (w * 0.5 - 0.006), 0, -0.002),
                        (0.012, d + 0.016, height),
                        tone(c, 0.759),
                        0.002,
                    )
                    box(
                        (t * (w * 0.5 + 0.005), 0.005, -0.002),
                        (0.011, d - 0.047, 0.023),
                        steel,
                        0.002,
                    )
                box((0, d * 0.5, 0), (w - 0.018, 0.019, height), tone(c, 0.751), 0.004)
                length = fw * 0.528
                box(
                    (0.029, y + 0.006, 0.001),
                    (length + 0.009, 0.012, 0.037),
                    tone(face, 0.64),
                    0.004,
                )
                for v in sides:
                    box(
                        (0.029 + v * (length / 2 - 0.017), y - 0.023, 0.0),
                        (0.037, 0.054, 0.029),
                        gun,
                        0.005,
                    )
                box(
                    (0.029, y - 0.046, 0.002),
                    (length + 0.011, 0.031, 0.035),
                    steel,
                    0.008,
                )
                x = -fw * 0.5 + 0.057
                flat_panel((x, y, 0.002), 0.071, 0.042, 0.011, 0.006, brass, n=2)
                box((x, y - 0.006, 0.002), (0.059, 0.003, 0.029), ivory, 0.0007)
                digits((x, y - 0.008, 0.002), str(j + serial + 1), 0.021, "605140")
                if contents:
                    contents(j, w, d, height)
            motion(prefix, "z", [0, round(depth * 0.733, 4)], "slide")
            source.model.info.setdefault("clearance", []).append(prefix)


def socket_row(j, w, d, h):
    if j == 0:
        for i, x in enumerate(row(8, w * 0.101)):
            r = min(0.0165 + i * 0.0029, w * 0.043)
            with at((x, -d * 0.157, -h * 0.5 + 0.009)):
                lathe(
                    O,
                    [
                        (r, 0),
                        (r, 0.025),
                        (r * 0.952, 0.029),
                        (r * 0.965, 0.035),
                        (r, 0.038),
                        (r, 0.049),
                        (r * 0.725, 0.049),
                        (r * 0.725, 0.001),
                    ],
                    chrome,
                    12,
                    cap=False,
                    closed=True,
                )
                cyl((0, 0, 0.021), r * 0.986, 0.019, gun, n=12)
        if h > 0.09:
            for x in (-0.145, 0.081):
                with at(
                    (w * x, d * 0.138, -h * 0.5 + 0.02), (0, P / 2, P / 2), scale=0.525
                ):
                    wrench_body(light=True, closed=x < 0)
    if j == 1:
        for x, c in zip(row(3, w * 0.243), (toolyellow, teal, shop_red)):
            with at((x, -0.177, -h * 0.5 + 0.039), (-P / 2, 0, 0.041)):
                turn_driver(c, 0.012, x > 0)


def blocktop(w, d, z):
    for j, y in enumerate(row(7, d / 7)):
        box((0, y, z - 0.041), (w, d / 7 - 0.001, 0.082), sawn(maple, 0.039), 0.003)
    for s in sides:
        box((s * (w / 2 - 0.035), 0, z - 0.048), (0.078, d + 0.001, 0.091), fir, 0.009)
        for v in sides:
            disk(
                (s * (w / 2 - 0.035), v * d * 0.368, z - 0.0014),
                0.014,
                0.005,
                gun,
                Z,
                n=9,
            )
    # Shallow nicks along the working edge.
    for j in range(19):
        x = rng().uniform(-0.431, 0.436) * w
        r = rng().uniform(0.012, 0.041)
        poly(
            [
                (x, -d * 0.5 + 0.006),
                (x + r * 0.198, -d * 0.5 + r * 0.411),
                (x + r, -d * 0.5 + 0.004),
            ],
            z + 0.00007,
            0.00013,
            seasoned,
        )


def red_bench():
    edit(
        "Opened the leg space, built a slatted shelf around the green toolbox and mortised a beech block top over six working drawers. The vise spindle hangs beyond the front edge."
    )
    for x in (-1.257, 0.607, 1.276):
        for y in (-0.296, 0.318):
            box((x, y, 0.436), (0.085, 0.093, 0.872), scarlet, 0.009)
            box((x, y, 0.033), (0.102, 0.108, 0.067), oil, 0.009)
            head((x, y - 0.05, 0.138), 0.017)
    box((-1.265, 0.014, 0.455), (0.064, 0.641, 0.771), scarlet, 0.01)
    for y in row(4, 0.157):
        box((-0.32, y, 0.149), (1.843, 0.151, 0.053), sawn(fir), 0.008)
    for s in sides:
        box((-0.32, s * 0.27, 0.115), (1.865, 0.064, 0.072), oxblood, 0.008)
    for x in (-0.767, 0.125):
        cupboards((x, 0, 0.618), 0.883, 0.749, 0.248, 1, scarlet, 0 if x < 0 else 1)
    cupboards((0.944, 0, 0.073), 0.618, 0.749, 0.793, 4, scarlet, 2)
    box((0, 0.004, 0.866), (2.599, 0.792, 0.059), oxblood, 0.011)
    blocktop(2.683, 0.837, 0.963)
    box((0, 0.386, 0.995), (2.666, 0.041, 0.106), sawn(fir), 0.012)
    for x in row(5, 0.579):
        head((x, 0.365, 0.997), 0.012)
    socket("Vise", (-0.957, -0.314, 0.964))
    socket("Tools", (0, 0.332, 0.9633))
    socket("Box", (-0.714, 0, 0.176))
    socket("Top", (0, 0, 0.963))
    socket("Shelf", (0, 0.335, 2.331))
    socket("Rag", (-0.379, -0.419, 0.963))
    note(ground=0)


def pegboard():
    edit(
        "Bored the hole grid through the panel. Added six forged spanners in descending sizes, a split-claw hammer, slotted driver rack, tape and four little parts cups on real hooks."
    )
    w, h = 2.466, 1.114
    outline = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]
    holes = [
        oval(x, z + h / 2, 0.0145, n=7) for x in row(25, 0.092) for z in row(10, 0.099)
    ]
    with at((0, 0.0, 0), (P / 2, 0, 0)):
        cutout(outline, holes, 0.039, board("c68447"))
    box((0, 0.034, h / 2), (w, 0.016, h), board("613c29"), 0.003)
    for v in sides:
        box((v * w / 2, -0.008, h / 2), (0.086, 0.122, h + 0.075), seasoned, 0.008)
        box((0, -0.008, (v + 1) * h * 0.5), (w - 0.08, 0.12, 0.075), fir, 0.008)
        for t in sides:
            head((v * w / 2, -0.072, h * 0.5 + t * 0.501), 0.022, Y, brass)
    pz = h / 2 + 0.3465
    for j, x in enumerate(row(6, 0.184)):
        X0 = x - 0.644
        k = 1.662 - 0.166 * j
        hook(x=X0, z=pz)
        with part("Wrench_%02d" % (j + 1), (X0, -0.092, pz)), at(
            (X0, -0.091, pz - 0.325 * k), scale=k
        ):
            wrench_body(24 - j * 2, True, j % 2)
    for j in range(4):
        x = 0.184 + j * 0.184
        with part("Driver_%02d" % (j + 1), (x, -0.104, 0.606)), at(
            (x, -0.104, 0.387), scale=1.38
        ):
            turn_driver(shop_red if j != 3 else ox_red, 0.012 * (j % 3), j % 2)
    for x in row(5, 0.184):
        box((0.46 + x, -0.1, 0.577), (0.109, 0.181, 0.047), sawn(fir, 0.031), 0.006)
    box((0.46, -0.041, 0.577), (0.819, 0.074, 0.061), fir, 0.005)
    box((0.46, -0.161, 0.576), (0.839, 0.054, 0.057), sap, 0.006)
    for x in (0.092, 0.828):
        head((x, -0.196, 0.577), 0.015)
    for x in (0.92, 1.104):
        hook(x, pz)
    with part("Claw", (1.026, -0.105, pz)), at(
        (1.023, -0.104, pz - 0.449), scale=1.431
    ):
        claw_body()
    hook(0, 0.4085)
    with part("MaskingTape", (0, -0.083, 0.334)):
        lathe(
            (0, -0.093, 0.327),
            [
                (0.112, -0.043),
                (0.121, -0.037),
                (0.121, 0.034),
                (0.115, 0.04),
                (0.074, 0.04),
                (0.074, -0.043),
            ],
            "e6b34d",
            24,
            Y,
            False,
            True,
        )
        lathe(
            (0, -0.093, 0.327),
            [(0.076, -0.044), (0.076, 0.041), (0.068, 0.041), (0.068, -0.044)],
            cream,
            21,
            Y,
            False,
            True,
        )
    for j, x in enumerate(row(4, 0.285)):
        x -= 0.747
        with at((x, -0.123, 0.125)):
            box((0, 0.091, 0.039), (0.192, 0.038, 0.129), gun, 0.006)
            press(
                O,
                [
                    (0, 0.201, 0.132, 0.018),
                    (0.039, 0.202, 0.14, 0.022),
                    (0.128, 0.229, 0.169, 0.026),
                    (0.125, 0.203, 0.143, 0.019),
                    (0.025, 0.176, 0.109, 0.015),
                ],
                ("437972", "457384", "356267", "b85838")[j],
                n=2,
            )
            box((0, -0.076, 0.072), (0.081, 0.009, 0.032), ivory, 0.003, (-0.119, 0, 0))
            for t in sides:
                with at((t * 0.052, 0.005, 0.019), (0.079, 0.119 * t, 0)):
                    cyl((0, 0, 0.069), 0.016, 0.143, steel, n=9)
                    cyl((0, 0, 0.142), 0.026, 0.019, gun, n=6)
    socket("Seat", (0, 0.035, -0.0375))
    socket("Wall", (0, 0.053, h / 2))


def hook(x, z):
    tube(
        [(x, 0.016, z), (x, -0.136, z), (x, -0.153, z + 0.018), (x, -0.153, z + 0.051)],
        0.012,
        gun,
        n=8,
    )
    disk((x, -0.021, z), 0.023, 0.018, steel, n=11)


def mobile_chest():
    edit(
        "Set a lockable curved red chest on offset braked casters. Six removable steel trays include chrome sockets and three screwdrivers. The long push rail clears the top lip."
    )
    for x in sides:
        for y in sides:
            site_castor((x * 0.332, y * 0.181, 0.0), x * 0.24 + y * 0.107)
    box((0, 0, 0.214), (0.907, 0.572, 0.057), oxblood, 0.014)
    cupboards((0, 0, 0.234), 0.886, 0.555, 0.724, 6, scarlet, contents=socket_row)
    for s in sides:
        box((s * 0.449, 0, 0.606), (0.055, 0.578, 0.757), scarlet, 0.021, k=2)
        for z in (0.275, 0.897):
            box((s * 0.463, 0, z), (0.042, 0.51, 0.016), oxblood, 0.004)
        box((s * 0.438, -0.287, 0.594), (0.023, 0.019, 0.661), verm, 0.005)
    box((0, 0, 0.963), (0.942, 0.594, 0.053), shop_red, 0.011)
    box((0, 0, 0.987), (0.886, 0.532, 0.021), rubber, 0.009)
    for x in sides:
        box((x * 0.462, 0, 0.994), (0.03, 0.594, 0.047), gun, 0.007)
    for v in sides:
        disk((v * 0.435, -0.304, 0.937), 0.018, 0.023, brass)
        box((v * 0.435, -0.317, 0.937), (0.004, 0.004, 0.023), oil, 0.0004)
    tube(
        [
            (0.453, -0.189, 0.851),
            (0.573, -0.189, 0.851),
            (0.599, -0.151, 0.851),
            (0.599, 0.151, 0.851),
            (0.573, 0.189, 0.851),
            (0.453, 0.189, 0.851),
        ],
        0.017,
        steel,
    )
    cyl((0.599, 0, 0.851), 0.025, 0.277, rubber, Y, n=12)
    socket("Tray", (0, 0, 0.998))


def spare_wheel(r=0.37, w=0.26, c=cream, aggressive=False):
    with at(scale=(w, r, r)):
        lathe(
            O,
            [
                (0.55, -0.38),
                (0.668, -0.486),
                (0.805, -0.495),
                (0.937, -0.389),
                (0.978, -0.281),
                (0.978, 0.273),
                (0.937, 0.389),
                (0.805, 0.495),
                (0.668, 0.486),
                (0.55, 0.38),
            ],
            rubber,
            21,
            X,
            cap=False,
            closed=True,
        )
        for v in sides:
            with at(scale=(v, 1, 1)):
                ring((0.485, 0, 0), 0.725, 0.026, tire, X, n=18, k=4)
                lathe(
                    O,
                    [
                        (0.546, 0.193),
                        (0.574, 0.387),
                        (0.569, 0.48),
                        (0.474, 0.496),
                        (0.443, 0.428),
                        (0.365, 0.329),
                        (0.238, 0.392),
                        (0.191, 0.49),
                    ],
                    c,
                    18,
                    X,
                    cap=False,
                )
                disk((0.492, 0, 0), 0.193, 0.021, gun, X, b=0, n=14)
                for a, b in circle(5):
                    disk((0.374, 0.365 * a, 0.365 * b), 0.065, 0.022, iron, X, b=0, n=7)
                    disk(
                        (0.498, 0.154 * a, 0.154 * b), 0.027, 0.039, steel, X, b=0, n=6
                    )
        count = 16 if aggressive else 21
        for j in range(count):
            with at(rot=(j * T / count, 0, 0)):
                for s in sides:
                    box(
                        (s * 0.163, 0, 0.975),
                        (
                            0.29,
                            0.204 if aggressive else 0.133,
                            0.058 if aggressive else 0.036,
                        ),
                        tire,
                        0,
                        (0, 0, s * (0.61 if aggressive else 0.29)),
                    )
        disk(O, 0.554, 0.418, gun, X, b=0, n=16)


def tire_rack():
    edit(
        "Replaced smooth placeholder rings with seven removable spares, stamped dished hubs, two tread cuts and marked shelves. Each wheel seats on the two lower tubes."
    )
    for s in sides:
        x = s * 1.001
        box((x, 0, 0.039), (0.18, 0.923, 0.078), oil, 0.01)
        for y in (-0.343, 0.343):
            box((x, y, 0.957), (0.073, 0.072, 1.881), engine_blue, 0.005)
            box((x, y, 1.902), (0.082, 0.08, 0.027), gun, 0.003)
            head((x, y * 1.208, 0.081), 0.022, Z)
        for z in (0.183, 1.077):
            box((x, 0, z), (0.071, 0.704, 0.081), steelblue, 0.005)
            for t in sides:
                head((x + s * 0.039, t * 0.251, z), 0.026, X)
        beam((x, -0.322, 0.351), (x, 0.35, 1.004), 0.038, gun, 0.004)
    for j, z in enumerate([0.183, 1.077]):
        for v in sides:
            cyl((0, v * 0.243, z), 0.038, 2.044, gun, X, n=14)
            if v > 0:
                box((0, 0.448, z + 0.442), (2.048, 0.038, 0.073), engine_blue, 0.004)
                for sx in sides:
                    box(
                        (sx * 0.991, 0.391, z + 0.442),
                        (0.072, 0.124, 0.076),
                        gun,
                        0.004,
                    )
        x = -0.871 if j else 0.821
        box((x, -0.293, z), (0.236, 0.029, 0.146), toolyellow, 0.011)
        digits((x, -0.312, z), str(18 if j else 15), 0.077, oxblood)
    for j, z in enumerate([0.183, 1.077]):
        n = 3 if j else 4
        for i, x in enumerate(row(n, 0.614 if j else 0.476)):
            r = 0.398 if j else 0.35
            k = "Tire_%d" % (1 + i + j * 4)
            p = (x, 0, z + r + 0.054)
            with part(k, p), at(p, rot=(0.07 * i, 0, 0)):
                spare_wheel(
                    r, 0.352 if j else 0.293, [verm, ivory, teal][(i + j) % 3], bool(j)
                )
            settle(k, "Hull", limit=0.189, step=0.013)
            motion(k, "y", [0, 0.382 if j else 0.125], "slide")
    note(clearance=["Tire_%d" % i for i in range(1, 8)])


def oil_drop(p, r, c):
    with at(p, scale=r):
        poly(
            [
                (-0.31, 0),
                (-0.26, 0.19),
                (0, 0.6),
                (0.26, 0.19),
                (0.314, 0),
                (0.274, -0.189),
                (0.135, -0.275),
                (0, -0.314),
                (-0.22, -0.232),
            ],
            0,
            0.041,
            c,
            F,
        )


def lube_can(p, c, r=0.105, h=0.281, style=0):
    with at(p):
        lathe(
            O,
            [
                (r * 0.91, 0),
                (r, 0.009),
                (r, h - 0.017),
                (r * 0.94, h - 0.005),
                (r * 0.83, h),
            ],
            c,
            20,
        )
        for z in (0.01, h - 0.014):
            cyl((0, 0, z), r * 1.018, 0.019, steel, n=18, b=0.004)
        cyl((0, 0, h * 0.501), r * 1.013, h * 0.401, cream, n=20, b=0)
        if style:
            flat_panel((0, -r * 1.017, h * 0.52), 0.104, 0.07, 0.009, 0.013, c)
            digits((0, -r * 1.077, h * 0.518), str(10 + style * 5), 0.047, ivory)
            cyl((-0.031, 0, h + 0.012), r * 0.328, 0.032, gun, n=12)
            cyl((-0.031, 0, h + 0.028), r * 0.356, 0.015, scarlet, n=12)
        else:
            oil_drop((0, -r * 1.022, h * 0.47), h * 0.336, c)
            cyl((0, 0, h), r * 0.794, 0.009, gun, n=21)
            for t in sides:
                disk((r * t, 0, h * 0.8), 0.018, 0.018, gun, X, n=10)
            arc((0, 0, h * 0.795), r * 1.027, 0.005, gun, pi, 2 * pi, F, n=14, k=5)


def oil_shelf():
    edit(
        "Paired the shelf with the tool wall. Added triangular braces, wire bails, oil-grade stamps, a folded funnel and a drip tray with a turned lip."
    )
    box((0, 0, 0.399), (2.241, 0.444, 0.068), maple, 0.014)
    for s in sides:
        x = 0.857 * s
        box((x, 0.187, 0.191), (0.094, 0.071, 0.382), seasoned, 0.007)
        box((x, 0, 0.344), (0.091, 0.405, 0.061), fir, 0.006)
        beam((x, 0.165, 0.042), (x, -0.174, 0.341), 0.059, seasoned, 0.006)
        head((x, -0.184, 0.338), 0.018)
        box((s * 1.079, 0.076, 0.473), (0.069, 0.294, 0.095), fir, 0.009)
    box((0, 0.187, 0.463), (2.173, 0.056, 0.1), fir, 0.006)
    for j, (x, c, h) in enumerate(
        [
            (-0.9, standgreen, 0.268),
            (-0.665, rackmint, 0.24),
            (-0.39, scarlet, 0.306),
            (-0.091, toolyellow, 0.362),
            (0.211, engine_blue, 0.362),
            (0.496, scarlet, 0.284),
        ]
    ):
        with at((x, -0.029, 0.433), rot=(0, 0, 0.176 * sin(26 * x))):
            lube_can(O, c, 0.134 if j in (2, 3, 4) else 0.101, h, j % 3)
    with at((0.826, -0.037, 0.433)):
        turn = [
            (0.117, 0.001),
            (0.131, 0.006),
            (0.139, 0.037),
            (0.13, 0.037),
            (0.117, 0.011),
        ]
        lathe(O, turn, gun, 20)
        lathe(
            (0, 0, 0.011),
            [
                (0.132, 0.002),
                (0.135, 0.012),
                (0.126, 0.016),
                (0.023, 0.152),
                (0.017, 0.268),
                (0.012, 0.268),
                (0.018, 0.152),
                (0.118, 0.009),
            ],
            teal,
            21,
            closed=True,
            cap=False,
        )
        ring((0.069, 0, 0.126), 0.031, 0.008, gun, F, n=12, k=5)
    socket("Wall", (0, 0.222, 0.394))
    socket("Center", (0, 0, 0.433))


def fastener_bin():
    edit(
        "Made twenty separate open-top bins with scooped fronts and recessed label pulls. Each bin slides out, with hex hardware in the first two rows."
    )
    width = 0.218
    pitch = 0.165
    box((0, 0.185, 0.362), (1.14, 0.038, 0.718), engine_blue, 0.011)
    for z in range(5):
        box((0, 0, 0.026 + z * pitch), (1.161, 0.395, 0.019), coolgray, 0.005)
    for x in row(6, width):
        box((x, 0.001, 0.36), (0.012, 0.374, 0.681), engine_blue, 0.003)
    for x in sides:
        box((x * 0.569, 0, 0.355), (0.031, 0.417, 0.71), coolgray, 0.008)
        box((x * 0.489, 0, 0.016), (0.063, 0.391, 0.031), rubber, 0.005)
    labels = []
    for i in range(4):
        for j, x in enumerate(row(5, width)):
            k = "Bin_%02d" % (i * 5 + j + 1)
            labels.append(k)
            p = (x, -0.038, 0.0359 + (3 - i) * pitch)
            c = (
                [rackmint, "4486a2", "36747e", "426180"][i]
                if not (i == 2 and j == 4)
                else verm
            )
            with part(k, p), at(p):
                box((0, 0, 0.007), (0.198, 0.372, 0.014), c, 0.002)
                for s in sides:
                    with at((s * 0.092, 0, 0), rot=SIDE):
                        poly(
                            [
                                (-0.185, 0.006),
                                (0.182, 0.006),
                                (0.182, 0.137),
                                (-0.119, 0.137),
                                (-0.157, 0.091),
                                (-0.185, 0.084),
                            ],
                            0,
                            0.011,
                            c,
                        )
                box((0, 0.178, 0.069), (0.19, 0.011, 0.132), c, 0.002)
                box((0, -0.179, 0.047), (0.192, 0.014, 0.088), c, 0.003)
                box((0, -0.192, 0.096), (0.2, 0.055, 0.019), tone(c, 1.216), 0.003)
                box((0, -0.187, 0.048), (0.142, 0.009, 0.049), tone(c, 0.689), 0.003)
                box((0, -0.192, 0.047), (0.129, 0.002, 0.039), ivory, 0)
                digits((0, -0.195, 0.048), str((i + 1) * 10 + j), 0.026, ink, r=0.067)
                if i < 2:
                    for q in range(j + 3):
                        with at(((q % 3 - 1) * 0.053, (q // 3 - 1) * 0.064, 0.014)):
                            lathe(
                                O,
                                [
                                    (0.024, 0.001),
                                    (0.024, 0.021),
                                    (0.011, 0.021),
                                    (0.011, 0.001),
                                ],
                                steel if not i else brass,
                                6,
                                cap=False,
                                closed=True,
                                flat=True,
                            )
            motion(k, "z", [0, 0.295], "slide")
    note(ground=0, clearance=labels)


def hat_on_shelf(c=toolyellow):
    ell((0, -0.074, 0.038), (0.146, 0.182, 0.016), c, (0.083, 0, 0), n=17, m=6)
    turned(
        O,
        [
            (0.132, 0.031),
            (0.136, 0.042),
            (0.133, 0.091),
            (0.117, 0.146),
            (0.074, 0.177),
            (0.015, 0.191),
        ],
        c,
        20,
    )
    cyl((0, 0, 0.032), 0.142, 0.037, c, n=19)
    box((0, 0, 0.157), (0.055, 0.164, 0.059), c, 0.017)


def locker_shoe():
    press(
        O,
        [
            (0, 0.132, 0.296, 0.05),
            (0.026, 0.14, 0.302, 0.053),
            (0.038, 0.13, 0.296, 0.048),
        ],
        rubber,
        n=3,
    )
    press(
        O,
        [
            (0.029, 0.129, 0.29, 0.05),
            (0.067, 0.127, 0.291, 0.051),
            (0.107, 0.111, 0.233, 0.05, 0.021),
            (0.134, 0.109, 0.148, 0.05, 0.054),
            (0.247, 0.122, 0.134, 0.048, 0.057),
            (0.249, 0.097, 0.107, 0.04, 0.057),
            (0.119, 0.088, 0.101, 0.042, 0.057),
        ],
        "99583d",
        n=3,
    )
    for z in (0.154, 0.181, 0.207):
        box((0, -0.01, z), (0.129, 0.03, 0.017), sand, 0.005)
    box((0, 0.127, 0.245), (0.044, 0.019, 0.083), umber, 0.006)


def steel_lockers():
    edit(
        "Opened the three pressed-steel locker interiors and punched slotted vents through each numbered door. A pair of work boots and a hard hat belong to the mechanic at bay 17."
    )
    base = 0.111
    h = 1.816
    z = base + h / 2
    box((0, 0.25, z), (1.416, 0.027, h), pine, 0.006)
    for x in row(4, 0.459):
        box((x, 0.018, z), (0.031, 0.484, h), standgreen, 0.005)
        box((x, -0.011, 0.065), (0.042, 0.411, 0.13), pine, 0.004)
    for zz in (base, base + h):
        box((0, 0, zz), (1.433, 0.552, 0.039), standgreen, 0.008)
    keys = []
    for j, x in enumerate(row(3, 0.459)):
        c = ("477862", "4e8263", "407562")[j]
        p = (x - 0.218, -0.261, z)
        box((x, 0.014, 1.561), (0.441, 0.435, 0.023), standgreen, 0.005)
        box((x, 0.014, 0.422), (0.44, 0.438, 0.035), standgreen, 0.004)
        stick((x - 0.22, 0.01, 1.473), (x + 0.22, 0.01, 1.473), 0.017, steel)
        if j == 1:
            with at((x, 0.034, 1.5591)):
                hat_on_shelf()
            for s in sides:
                with at((x + s * 0.096, -0.04, 0.131), (0, 0, 0.064 * s)):
                    locker_shoe()
        for v in sides:
            for u in sides:
                q = z + 0.593 * v + u * 0.083
                cyl((x - 0.218, -0.261, q), 0.008, 0.039, gun, n=9)
                box((x - 0.224, -0.237, q), (0.012, 0.054, 0.028), gun, 0.003)
        k = "Door_" + str(j)
        keys.append(k)
        with part(k, p), at((x, -0.26, z)):
            vents = [(sign * 0.693 + j * 0.049) for sign in sides for j in (-1, 0, 1)]
            with at(rot=(P / 2, 0, 0)):
                cutout(
                    list(rim(0.417, h - 0.067, 0.014, 2)),
                    [
                        [(a, b + v) for a, b in rim(0.284, 0.024, 0.009, 2)]
                        for v in vents
                    ],
                    0.031,
                    c,
                )
            for zz in vents:
                box(
                    (0, -0.025, zz + 0.009),
                    (0.307, 0.036, 0.017),
                    tone(c, 1.107),
                    0.004,
                    (0.604, 0, 0),
                )
            for v in sides:
                box(
                    (v * 0.184, -0.017, 0), (0.009, 0.009, 1.586), tone(c, 0.867), 0.002
                )
                cyl((-0.218, -0.001, v * 0.593), 0.016, 0.123, gun, n=12)
            flat_panel((0, -0.023, 0.478), 0.201, 0.11, 0.021, 0.015, brass)
            flat_panel((0, -0.035, 0.478), 0.176, 0.086, 0.006, 0.007, ivory)
            digits((0, -0.039, 0.478), str(16 + j), 0.062, oxblood, r=0.072)
            flat_panel(
                (0.123, -0.021, 0.02), 0.073, 0.217, 0.017, 0.014, tone(c, 0.644)
            )
            tube(
                [
                    (0.123, -0.017, 0.097),
                    (0.123, -0.082, 0.083),
                    (0.123, -0.082, -0.026),
                    (0.123, -0.021, -0.039),
                ],
                0.015,
                steel,
            )
            disk((0.123, -0.033, -0.107), 0.026, 0.021, brass)
            box((0.123, -0.047, -0.107), (0.006, 0.005, 0.028), oil, 0.001)
        motion(k, "y", [-89, 0])
    note(ground=0, clearance=keys)
    socket("Top", (0, 0, base + h + 0.02))


def red_towel(p, w=0.226, c="Ff5e2ba"):
    with at(p):

        def path(u, v):
            a = sin(u * 6 * pi + 0.34)
            d = -0.244 + 0.491 * v
            wave = 0.008 * cos(u * 5 * P + v * 4) + 0.004 * a
            if d <= -0.026:
                return (u * w, -0.021 + wave, d + 0.044 + 0.013 * a)
            elif d < 0.034:
                ang = (d + 0.026) / 0.06 * (pi / 2)
                return (
                    u * w,
                    0.024 - 0.045 * cos(ang) + wave,
                    0.018 + 0.045 * sin(ang),
                )
            f = min(1, max(0, (d - 0.039) / 0.126))
            return (
                u * w,
                d - 0.01,
                0.065 - 0.085 * f * f * (3 - 2 * f) + wave * (1 - 0.83 * f),
            )

        def sew(start, end, n, mat):
            surface(
                [
                    [
                        path(i / 12 - 0.5, start + (end - start) * j / n)
                        for i in range(13)
                    ]
                    for j in range(n + 1)
                ],
                mat,
                back=mat,
                thickness=0.006,
            )

        for a, b, m, color in [
            (0, 0.077, 2, c),
            (0.077, 0.109, 1, "Fb83e2f"),
            (0.109, 0.134, 1, c),
            (0.134, 0.15, 1, "Fb83e2f"),
            (0.15, 1, 18, c),
        ]:
            sew(a, b, m, color)


def green_cart():
    edit(
        "Folded return lips around three open trays, offset the four braked casters and formed a continuous push handle. The shop cloth lifts off the top rail."
    )
    for s in sides:
        for t in sides:
            site_castor((0.385 * s, t * 0.179, 0), 0.117 * s - 0.223 * t)
            cyl((0.405 * s, t * 0.209, 0.582), 0.023, 0.775, steel, n=10)
            cyl((0.405 * s, t * 0.209, 0.966), 0.026, 0.028, oil, n=10)
        stick((0.411, s * 0.212, 0.85), (0.583, s * 0.212, 0.994), 0.022, gun)
    cyl((0.583, 0, 0.994), 0.023, 0.463, gun, Y)
    cyl((0.583, 0, 0.994), 0.03, 0.346, rubber, Y, n=12)
    for z in (0.219, 0.527, 0.842):
        box((0, 0, z), (0.925, 0.538, 0.037), rackmint, 0.009)
        box((0, 0, z + 0.018), (0.871, 0.493, 0.014), oil, 0.006)
        for v in sides:
            box((0, v * 0.262, z + 0.044), (0.933, 0.021, 0.104), rackmint, 0.006)
            box((0, v * 0.266, z + 0.098), (0.949, 0.029, 0.018), teal, 0.003)
            box((v * 0.454, 0, z + 0.044), (0.027, 0.542, 0.106), rackmint, 0.005)
            for s in sides:
                head((v * 0.473, s * 0.219, z + 0.047), 0.014, X)
    with part("Towel", (-0.248, -0.269, 0.931)):
        red_towel((-0.248, -0.278, 0.894))
    socket("Tray", (0, 0, 0.868))


def drawer_island():
    edit(
        "Replaced the solid block with two banks of six drawers under an end-grain work surface. Drilled through dog holes on both edges with movable brass stops."
    )
    for s in sides:
        with at(rot=(0, 0, 0 if s < 0 else P)):
            for j, x in enumerate([-0.362, 0.362]):
                index = j * 3 + (6 if s > 0 else 0)
                cupboards((x, -0.242, 0.079), 0.718, 0.478, 0.721, 3, standgreen, index)
                if s > 0:
                    for i in range(3):
                        motion(
                            "Drawer_%02d" % (index + i + 1), "z", [-0.35, 0], "slide"
                        )
        box((s * 0.716, 0, 0.421), (0.054, 0.958, 0.736), pine, 0.009)
        for v in sides:
            box((0.654 * s, 0.394 * v, 0.044), (0.134, 0.147, 0.088), oil, 0.011)
        box(
            (0, s * 0.461, 0.799), (1.453, 0.076, 0.048), tone(standgreen, 0.931), 0.006
        )
    box((0, 0, 0.083), (1.487, 0.954, 0.056), pine, 0.006)
    for y in row(7, 0.138):
        box((0, y, 0.858), (1.58, 0.137, 0.094), sawn(maple), 0.003)
    for v in sides:
        holes = [oval(x, 0, 0.026, n=12) for x in row(10, 0.143)]
        with at((0, v * 0.552, 0.858)):
            cutout(list(rim(1.581, 0.135, 0.016, 2)), holes, 0.094, sap)
        label = "Dog_" + ("A" if v < 0 else "B")
        p = (v * 0.3575, v * 0.552, 0.899)
        with part(label, p):
            cyl(p, 0.023, 0.155, brass)
            cyl((p[0], p[1], 0.9153), 0.037, 0.02, brass)
            box((p[0], p[1], 0.969), (0.066, 0.049, 0.033), brass, 0.004)
        motion(label, "y", [0, 0.139], "slide")
        source.model.info.setdefault("clearance", []).append(label)
    socket("Work", (0, 0, 0.905))


def paint_cabinet():
    edit(
        "Separated the blue cabinet into a stepped case, two hinged frame doors and a paint shelf. The hanging cleat sets the box flush against a wall."
    )
    c = "517997"
    top = 0.735
    for v in sides:
        box((v * 0.575, 0, 0.37), (0.041, 0.401, 0.698), c, 0.008)
        box((0, 0, 0.372 + v * 0.345), (1.217, 0.418, 0.044), c, 0.007)
        box((0, 0.217, 0.369 + v * 0.251), (1.091, 0.044, 0.067), seasoned, 0.006)
    box((0, 0.185, 0.372), (1.143, 0.039, 0.712), navy, 0.006)
    box((0, 0.006, 0.369), (1.114, 0.352, 0.028), ivory, 0.004)
    for j in range(4):
        lube_can(
            (-0.405 + j * 0.241, -0.033, 0.383),
            [verm, teal, standgreen, brass][j],
            0.092,
            0.207,
        )
    labels = []
    for j, s in enumerate(sides):
        x = s * 0.292
        p = (0.581 * s, -0.247, 0.369)
        for v in sides:
            for t in sides:
                z = 0.369 + v * 0.234 + t * 0.056
                cyl((s * 0.581, -0.247, z), 0.007, 0.029, gun, n=10)
                box((s * 0.586, -0.221, z), (0.016, 0.054, 0.024), gun, 0.003)
        k = "Door_" + str(j)
        with part(k, p), at((x, -0.241, 0.372), scale=(s, 1, 1)):
            box((0, 0, 0), (0.546, 0.038, 0.594), "89b2bc", 0.009)
            for u in sides:
                box((u * 0.242, 0, 0), (0.075, 0.063, 0.666), "82b3cb", 0.006)
                box((0, 0, 0.291 * u), (0.451, 0.062, 0.085), "82b3cb", 0.005)
                cyl((0.289, -0.006, u * 0.234 - 0.003), 0.014, 0.079, gun, n=10)
                box(
                    (0.276, -0.012, u * 0.234 - 0.003),
                    (0.029, 0.024, 0.063),
                    gun,
                    0.003,
                )
            gasket((0, -0.018, 0), 0.394, 0.49, 0.02, 0.008, "6191a1", n=3, k=6)
            disk((-0.242, -0.047, -0.17), 0.015, 0.04, brass)
            ell((-0.242, -0.07, -0.17), (0.032, 0.022, 0.032), gilt, n=12)
            flat_panel((-0.242, 0.032, 0.011), 0.03, 0.087, 0.016, 0.008, c)
        motion(k, "y", [0, 106] if s > 0 else [-106, 0])
        labels.append(k)
    socket("Wall", (0, 0.239, 0.498))
    note(clearance=labels, ground=0)


def travelling_case():
    edit(
        "Formed a deep enamel toolbox with reinforced feet and an independently hinged lid. A lift-out tray with a real handle divides the spanners from the lower well."
    )
    c = "377063"
    # An open drawn steel base and two corner rails.
    press(
        O,
        [
            (0.012, 0.556, 0.26, 0.035),
            (0.029, 0.599, 0.31, 0.027),
            (0.18, 0.599, 0.31, 0.021),
            (0.191, 0.602, 0.32, 0.024),
            (0.201, 0.602, 0.32, 0.024),
            (0.201, 0.57, 0.284, 0.016),
            (0.033, 0.57, 0.284, 0.013),
        ],
        c,
        n=4,
    )
    for t in sides:
        box((t * 0.258, 0, 0.018), (0.084, 0.312, 0.036), gun, 0.006)
        box((t * 0.298, 0, 0.055), (0.016, 0.326, 0.089), tone(c, 0.812), 0.004)
        for u in sides:
            head((t * 0.277, u * 0.165, 0.055), 0.013)
            box((t * 0.272, u * 0.157, 0.051), (0.061, 0.019, 0.099), gun, 0.003)
        box((t * 0.264, 0, 0.098), (0.047, 0.283, 0.012), iron, 0.002)
        box((0.203 * t, -0.167, 0.167), (0.063, 0.02, 0.049), steel, 0.004)
        box((0.203 * t, -0.184, 0.187), (0.049, 0.026, 0.046), brass, 0.005)
        box((0.203 * t, -0.181, 0.208), (0.042, 0.016, 0.012), brass, 0.002)
        for u in sides:
            cyl((0.178 * t + u * 0.067, 0.194, 0.212), 0.014, 0.066, gun, X, n=10)
        for u in sides:
            box((0.178 * t + u * 0.067, 0.17, 0.191), (0.049, 0.056, 0.025), gun, 0.004)
    flat_panel((0, -0.156, 0.131), 0.167, 0.069, 0.01, 0.009, oil)
    digits((0, -0.164, 0.131), "017", 0.039, cream)
    with part("Lid", (0, 0.194, 0.212)):
        press(
            O,
            [
                (0.251, 0.56, 0.283, 0.021),
                (0.211, 0.573, 0.3, 0.021),
                (0.206, 0.606, 0.326, 0.026),
                (0.245, 0.608, 0.326, 0.026),
                (0.276, 0.579, 0.308, 0.03),
                (0.29, 0.555, 0.271, 0.037),
            ],
            standgreen,
            n=4,
        )
        for t in sides:
            x = t * 0.089
            cyl((t * 0.178, 0.194, 0.212), 0.014, 0.061, steel, X, n=10)
            box((t * 0.178, 0.172, 0.224), (0.053, 0.055, 0.024), steel, 0.004)
            box((x, 0, 0.29), (0.05, 0.071, 0.015), gun, 0.004)
            box((x, 0, 0.328), (0.018, 0.042, 0.082), brass, 0.006)
            box((t * 0.203, -0.168, 0.239), (0.052, 0.014, 0.033), chrome, 0.003)
        box((0, 0, 0.365), (0.211, 0.052, 0.036), seasoned, 0.012)
    motion("Lid", "x", [-106, 0])
    with part("Tray", (0, 0, 0.105)):
        box((0, 0, 0.112), (0.556, 0.251, 0.014), coolgray, 0.005)
        for v in sides:
            box((0, v * 0.122, 0.139), (0.554, 0.012, 0.057), gun, 0.003)
            box((v * 0.272, 0, 0.139), (0.012, 0.246, 0.057), gun, 0.002)
        box((0, 0, 0.137), (0.545, 0.009, 0.061), oil, 0.003)
        tube(
            [
                (-0.073, 0, 0.157),
                (-0.073, 0, 0.189),
                (-0.054, 0, 0.208),
                (0.054, 0, 0.208),
                (0.073, 0, 0.189),
                (0.073, 0, 0.157),
            ],
            0.009,
            brass,
        )
        for t in sides:
            with at((-0.183, t * 0.06, 0.13), (P / 2, 0, P / 2), scale=0.896):
                wrench_body(17, True, t > 0)
    motion("Tray", "y", [0, 0.342], "slide")
    socket("Floor", (0, 0, 0.034))
    note(ground=0, clearance=["Lid", "Tray"])
    focus(
        "Tray",
        "Release the lid to -106 degrees before lifting this tray out of the base.",
    )


def plan_roll(p, c, h, r, rx=0, ry=0, twist=0):
    with at(p, (rx, ry, twist)):
        # Spiral-wound paper with a cut end, a coloured tie and a small area
        # of visible drafting ink on the final turn.
        rows = []
        for z in (0, h):
            rows.append(
                [
                    (
                        r * (0.839 + 0.161 * k / 34) * cos(k * P / 11),
                        r * (0.839 + 0.161 * k / 34) * sin(k * P / 11),
                        z,
                    )
                    for k in range(35)
                ]
            )
        surface(rows, c, back=tone(c, 0.821), thickness=0.0035)
        lathe(
            (0, 0, h - 0.193),
            [
                (r * 0.934, -0.018),
                (r * 1.03, -0.021),
                (r * 1.043, 0.021),
                (r * 0.918, 0.022),
            ],
            "b88656",
            21,
            closed=True,
            cap=False,
        )
        if c == "39759e":
            for j in (-0.512, 0.64):
                box(
                    (r * j, -r * 0.803, h - 0.143), (0.003, 0.011, 0.219), ivory, 0.0005
                )
            for z in (h - 0.128, h - 0.071):
                tube(
                    [
                        (r * 0.996 * sin(u / 10), -r * 0.996 * cos(u / 10), z)
                        for u in range(-6, 7)
                    ],
                    0.0019,
                    "bcdedc",
                    5,
                )


def plan_bucket():
    edit(
        "Coopered the barrel from individual tapered staves, with riveted iron hoops, spiral paper edges and a topographic blue print among the tied survey sheets."
    )
    profile = [
        (0.281, 0.016),
        (0.296, 0.129),
        (0.319, 0.373),
        (0.309, 0.55),
        (0.29, 0.665),
    ]
    for i in range(15):
        with at(rot=(0, 0, (i + 0.5) * T / 15)):
            rings = []
            for r, z in profile:
                rings.append(
                    [
                        (r - 0.028, -0.194 * r, z),
                        (r, -0.207 * r, z),
                        (r, 0.207 * r, z),
                        (r - 0.028, 0.194 * r, z),
                    ]
                )
            skin(rings, sawn(fir if i % 4 else sap, 0.135), flat=True)
    cyl((0, 0, 0.045), 0.279, 0.087, seasoned, n=15)
    for z, r in [(0.096, 0.298), (0.528, 0.317), (0.644, 0.30)]:
        lathe(
            (0, 0, z),
            [
                (r - 0.018, -0.027),
                (r + 0.011, -0.029),
                (r + 0.012, 0.021),
                (r + 0.007, 0.029),
                (r - 0.017, 0.028),
            ],
            gun,
            30,
            closed=True,
            cap=False,
        )
        for x, y in circle(12):
            ell((x * (r + 0.011), y * (r + 0.011), z), 0.014, steel, n=7, m=4)
    for j, (x, y, c, h, r, rx, ry) in enumerate(
        [
            (-0.108, -0.113, ivory, 1.098, 0.069, 0.037, -0.043),
            (0.052, -0.099, "39759e", 1.213, 0.078, 0.052, 0.085),
            (0.027, 0.095, "ecd3a8", 1.092, 0.085, -0.157, 0.052),
            (-0.116, 0.058, "f6eada", 0.898, 0.064, -0.067, -0.111),
        ]
    ):
        with part("Roll_%d" % (j + 1), (x, y, 0.09)):
            plan_roll((x, y, 0.088), c, h, r, rx, ry, -0.15 * j)
    socket("Plans", (0, 0, 0.09))
