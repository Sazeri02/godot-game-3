"""The foreman's desk and break area in the Buttercup valley workshop."""

from benches import *
from joinery import cushion

walnut = board("7d472e")
beech = board("c58955")
blond = board("e2ae6d")
apronblue = "3e6482"
claret = "963d37"


def shop_stool():
    edit(
        "Set five trailing casters below a foot ring, raised a piped red vinyl cushion on a sliding gas stem and gave its release lever a hinged boss."
    )
    for i in range(5):
        a = i * T / 5
        with at(rot=(0, 0, a)):
            path = [
                (0.043, 0, 0.189),
                (0.141, 0, 0.171),
                (0.214, 0, 0.132),
                (0.271, 0, 0.132),
            ]
            strip(path, 0.046, 0.036, gun, Y)
            with at((0.256, 0, -0.0004), scale=0.63):
                site_castor(O, 0.576 - i * 0.42)
            stick((0.129, 0, 0.17), (0.207, 0, 0.228), 0.011, steel, n=8)
    ring((0, 0, 0.227), 0.209, 0.013, steel, n=28, k=6)
    lathe(
        O,
        [
            (0.046, 0.126),
            (0.065, 0.146),
            (0.069, 0.185),
            (0.061, 0.229),
            (0.047, 0.253),
            (0.047, 0.319),
            (0.041, 0.332),
            (0.0328, 0.332),
            (0.0328, 0.125),
        ],
        gun,
        18,
        cap=False,
        closed=True,
    )
    lathe(
        O,
        [(0.041, 0.296), (0.052, 0.296), (0.052, 0.324), (0.042, 0.324)],
        rubber,
        15,
        cap=False,
        closed=True,
    )
    stem = (0, 0, 0.336)
    with part("Rise", stem):
        cyl((0, 0, 0.301), 0.031, 0.272, steel, n=16)
        with part("Seat", stem):
            lathe(
                O,
                [(0.038, 0.417), (0.14, 0.435), (0.223, 0.439), (0.234, 0.462)],
                iron,
                n=22,
            )
            lathe(
                O,
                [
                    (0.213, 0.448),
                    (0.237, 0.458),
                    (0.249, 0.476),
                    (0.252, 0.512),
                    (0.243, 0.542),
                    (0.21, 0.554),
                    (0.153, 0.565),
                    (0.073, 0.568),
                    (0.011, 0.568),
                ],
                gloss(shop_red),
                24,
            )
            ring((0, 0, 0.489), 0.251, 0.006, cream, n=23, k=6)
            for x, y in circle(10):
                disk((0.167 * x, 0.167 * y, 0.436), 0.013, 0.013, gun, Z, n=7)
            with part("Lever", (0.049, 0, 0.42)):
                tube(
                    [(0.038, 0, 0.421), (0.122, 0, 0.398), (0.236, 0, 0.392)],
                    0.009,
                    gun,
                    n=8,
                )
                ell((0.259, 0, 0.391), (0.047, 0.026, 0.026), rubber, n=10)
            socket("Sit", (0, 0, 0.569))
    motion("Rise", "y", [0, 0.134], "slide")
    motion("Seat", "y")
    motion("Lever", "z", [-16, 0])
    note(ground=0, clearance=["Rise"])


def foreman_chair():
    edit(
        "Bent the chair back into a shallow bow with individually tapered spindles, splayed the turned legs and scooped the seat. Matched its width to the desk opening."
    )
    for s in sides:
        for t in sides:
            p = V((s * 0.219, t * 0.217, 0.003))
            q = V((s * 0.176, t * 0.164, 0.428))
            with at(p, axes(q - p)):
                lathe(
                    O,
                    [
                        (0.016, 0),
                        (0.021, 0.005),
                        (0.022, 0.026),
                        (0.018, 0.043),
                        (0.021, 0.112),
                        (0.026, 0.158),
                        (0.02, 0.186),
                        (0.019, 0.278),
                        (0.029, 0.331),
                        (0.028, 0.395),
                        (0.022, 0.432),
                    ],
                    beech,
                    12,
                )
                disk((0, 0, 0.175), 0.025, 0.011, walnut, Z, n=11)
        stick((s * 0.204, -0.201, 0.164), (s * 0.204, 0.201, 0.164), 0.017, walnut)
        stick(
            (s * 0.185, 0.189, 0.412),
            (s * 0.215, 0.255, 0.951),
            0.025,
            beech,
            0.021,
            n=12,
        )
    stick((-0.206, -0.045, 0.16), (0.206, -0.045, 0.16), 0.014, beech, n=12)
    outline = list(rim(0.497, 0.472, 0.123, 5))

    def section(f, z):
        return [
            (x * f * (1 - 0.192 * y), y * f, z + 0.085 * f * y * y) for x, y in outline
        ]

    skin(
        [
            section(0.921, 0.407),
            section(1, 0.416),
            section(1, 0.459),
            section(0.956, 0.469),
            section(0.796, 0.465),
            section(0.429, 0.453),
            section(0.092, 0.451),
        ],
        maple,
    )
    for j, x in enumerate(row(5, 0.073)):
        y = 0.246 - 0.797 * x * x
        stick(
            (x, 0.173, 0.451), (1.119 * x, y + 0.028, 0.881), 0.014, beech, 0.011, n=10
        )
        stick(
            (x * 1.068, (y + 0.201) * 0.5, 0.662),
            (x * 1.082, 0.574 * y + 0.109, 0.751),
            0.017,
            beech,
            0.014,
            n=10,
        )
    path = [(u, 0.282 - u * u * 0.628, 0.93 - 0.501 * u * u) for u in row(13, 0.043)]
    strip(path, 0.134, 0.042, beech, Z)
    tube([(x, y - 0.021, z - 0.04) for x, y, z in path], 0.004, walnut, n=7)
    for s in sides:
        disk((s * 0.214, 0.234, 0.909), 0.011, 0.013, walnut, n=10)
    socket("Sit", (0, 0, 0.453))
    note(ground=0)


def pencil(p, length, c, rot=None):
    with at(p, rot):
        lathe(
            O,
            [(0.001, 0.001), (0.007, 0.026), (0.007, length - 0.018)],
            c,
            6,
            flat=True,
        )
        cyl((0, 0, 0.019), 0.003, 0.022, maple, n=6, r2=0.0073)
        cyl((0, 0, 0.005), 0.001, 0.012, oil, n=7, r2=0.003)
        cyl((0, 0, length - 0.017), 0.0072, 0.018, brass, n=10)
        cyl((0, 0, length - 0.005), 0.007, 0.011, coral, n=9)


def desk_tidies(j, w, d, h):
    y = -d * 0.5 + 0.101
    b = -0.5 * h + 0.012
    if j == 0:
        for x in [-0.117, -0.019, 0.091]:
            box((x, 0, b + 0.021), (0.008, d - 0.03, 0.044), beech, 0.002)
        for i in range(4):
            pencil(
                (-0.099 + i * 0.019, y, b + 0.008),
                0.177 + i * 0.016,
                [gloss(shop_red), toolyellow, pine, brass][i],
                (-P / 2, 0, 0),
            )
        disk((0.032, -0.08, b + 0.011), 0.039, 0.024, teal, Z, n=13)
    if j == 1:
        for i in range(6):
            with at((0, 0.063 - i * 0.044, b + i * 0.007), (0, 0, 0.056 * (i % 3 - 1))):
                box(
                    (0, 0, 0.006),
                    (w - 0.078, 0.247, 0.012),
                    ivory if i % 2 else cream,
                    0.002,
                )
                box((0, 0, 0.012), (0.032, 0.249, 0.005), honey, 0.001)


def parts_desk():
    edit(
        "Inset a green writing surface and brass corner stops into the desk. Its three drawers contain a divided pencil tray and bundled bills. Added pigeonholes for the route ledger."
    )
    for x in [-0.708, 0.691]:
        for t in sides:
            beam((x, t * 0.318, 0.004), (x, t * 0.279, 0.768), 0.071, standgreen, 0.007)
            box((x, t * 0.318, 0.014), (0.073, 0.075, 0.029), pine, 0.004)
    box((-0.249, 0.279, 0.654), (0.902, 0.041, 0.203), standgreen, 0.005)
    box((-0.257, -0.304, 0.722), (0.859, 0.039, 0.076), standgreen, 0.006)
    for s in sides:
        box((s * 0.711, 0, 0.711), (0.068, 0.599, 0.113), standgreen, 0.006)
    cupboards(
        (0.431, -0.037, 0.174), 0.462, 0.597, 0.587, 3, standgreen, contents=desk_tidies
    )
    box((0, 0, 0.803), (1.652, 0.795, 0.087), beech, 0.018, k=2)
    flat_panel((-0.107, -0.096, 0.851), 0.785, 0.521, 0.013, 0.025, "F3d7065", Z)
    for x in (-0.484, 0.269):
        for y in [-0.343, 0.15]:
            disk((x, y, 0.858), 0.013, 0.004, brass, Z, n=9)
    for t in sides:
        box((0.55 + 0.214 * t, 0.168, 1.009), (0.021, 0.329, 0.35), walnut, 0.006)
    box((0.55, 0.321, 1.012), (0.44, 0.019, 0.321), beech, 0.003)
    for i in range(4):
        z = 0.858 + i * 0.104
        box((0.55, 0.164, z), (0.445, 0.327, 0.021), maple, 0.004)
        if i < 2:
            for j in range(4 - i):
                box(
                    (0.537 + j * 0.008, 0.179, z + 0.018 + 0.014 * j),
                    (0.316, 0.238, 0.014),
                    [cream, ivory, slate, cream][j],
                    0.002,
                    (0, 0, 0.046 * j),
                )
    socket("Work", (-0.107, -0.096, 0.858))
    socket("Lamp", (-0.658, 0.233, 0.847))
    socket("Pencil", (0.232, -0.167, 0.847))
    socket("Chair", (-0.228, -0.718, 0))
    note(ground=0)


def lodge_sofa():
    edit(
        "Built a short rolled-arm sofa on turned feet. Gave it two tufted seat backs, cording, a stuffed wool cushion, a striped throw over the left arm and separate sitting markers."
    )
    leather = "ad4736"
    for s in sides:
        for t in sides:
            lathe(
                (s * 0.698, t * 0.311, 0),
                [
                    (0.039, 0),
                    (0.045, 0.018),
                    (0.054, 0.079),
                    (0.041, 0.101),
                    (0.063, 0.139),
                    (0.052, 0.191),
                ],
                walnut,
                11,
            )
        x = s * 0.818
        press(
            (x, 0, 0),
            [
                (0.14, 0.188, 0.716, 0.04),
                (0.255, 0.221, 0.802, 0.067),
                (0.529, 0.202, 0.79, 0.063),
                (0.618, 0.171, 0.779, 0.073),
            ],
            "F96392d",
        )
        lathe(
            (x, 0, 0.612),
            [
                (0.091, -0.451),
                (0.127, -0.436),
                (0.136, -0.393),
                (0.136, 0.312),
                (0.117, 0.393),
                (0.083, 0.421),
            ],
            "Fbb5140",
            18,
            Y,
        )
        ring((x, -0.422, 0.612), 0.132, 0.008, "F763129", Y, n=18, k=5)
        disk((x, -0.451, 0.612), 0.024, 0.018, "F873329", Y, n=10)
        cushion(
            (0.351 * s, -0.092, 0.387),
            0.677,
            0.684,
            0.196,
            "c7583e",
            piping="e18560",
            grid=(8, 7),
            thick=0.009,
        )
        cushion(
            (0.35 * s, 0.232, 0.729),
            0.695,
            0.609,
            0.213,
            leather,
            (1.397, 0, 0),
            piping="803329",
            tufts=[(-0.443, 0.03), (0.443, 0.03)],
            grid=(12, 8),
            thick=0.008,
        )
        socket("Sit_" + ("Left" if s < 0 else "Right"), (0.352 * s, -0.1, 0.489))
    box((0, 0, 0.228), (1.796, 0.865, 0.184), "F8b362c", 0.062, k=2)
    box((0, 0, 0.161), (1.824, 0.879, 0.076), walnut, 0.022)
    box((0, 0.37, 0.619), (1.696, 0.179, 0.799), "F8b362c", 0.062, (-0.135, 0, 0), k=2)
    cushion(
        (0.441, 0.005, 0.663),
        0.382,
        0.404,
        0.153,
        "e0a846",
        (1.04, 0.203, 0.046),
        piping="fff0c6",
        tufts=[(0, 0.0)],
        thick=0.005,
        grid=(8, 8),
    )
    path = [
        (-1.008, 0.309),
        (-0.988, 0.434),
        (-0.97, 0.632),
        (-0.948, 0.691),
        (-0.904, 0.743),
        (-0.844, 0.764),
        (-0.792, 0.764),
        (-0.725, 0.74),
        (-0.689, 0.692),
        (-0.665, 0.615),
        (-0.657, 0.497),
        (-0.633, 0.424),
    ]
    for k in range(10):
        dy = 0.031
        rows = [
            [
                (
                    x + 0.012 * cos(1.314 * (k + j * 0.5)),
                    -0.306 + dy * (k + j * 0.5),
                    z + 0.015 * (1 - cos(1.691 * (k + j * 0.5))),
                )
                for x, z in path
            ]
            for j in range(3)
        ]
        surface(
            rows,
            "Ff4cf94" if k in (1, 2, 6, 8) else "F2b7475",
            back="F367171",
            thickness=0.004,
        )
    note(ground=0)


def utility_sink():
    edit(
        "Formed a hollow enamel bowl with rolled lip, strainer, ribbed drainer, exposed waste trap and hot and cold cross taps. Draped a two-stripe towel over the front rail."
    )
    socket("Base")
    for s in sides:
        x = s * 0.408
        for t in sides:
            box((x, t * 0.243, 0.411), (0.057, 0.059, 0.812), standgreen, 0.007)
            box((x, t * 0.243, 0.023), (0.063, 0.064, 0.046), pine, 0.005)
        box((x, 0, 0.191), (0.052, 0.501, 0.053), standgreen, 0.007)
        box((0, s * 0.239, 0.631), (0.869, 0.061, 0.084), standgreen, 0.009)
    c = gloss("e6ebdf")
    press(
        (0, 0, 0),
        [
            (0.659, 0.839, 0.559, 0.075),
            (0.681, 0.887, 0.604, 0.078),
            (0.846, 0.934, 0.639, 0.048),
            (0.864, 0.974, 0.666, 0.054),
            (0.897, 0.976, 0.668, 0.05),
            (0.914, 0.963, 0.656, 0.05),
            (0.914, 0.632, 0.486, 0.068, -0.036, -0.117),
            (0.902, 0.603, 0.447, 0.068, -0.036, -0.117),
            (0.746, 0.544, 0.377, 0.101, -0.036, -0.117),
            (0.708, 0.483, 0.311, 0.113, -0.036, -0.117),
            (0.697, 0.098, 0.097, 0.047, -0.041, -0.167),
        ],
        c,
        n=6,
    )
    box((0, 0.298, 1.019), (0.965, 0.059, 0.333), c, 0.023)
    for z in (1.117, 1.151):
        box((0, 0.267, z), (0.923, 0.007, 0.01), teal, 0.003)
    for x in row(5, 0.042):
        flat_panel((0.327 + x, -0.026, 0.917), 0.021, 0.392, 0.01, 0.009, c, Z, n=3)
    disk((-0.171, -0.04, 0.699), 0.054, 0.007, gun, Z, n=19)
    for x, y in circle(8):
        disk((-0.17 + x * 0.032, -0.04 + y * 0.032, 0.703), 0.007, 0.002, oil, Z, n=7)
    tube(
        [
            (-0.173, -0.041, 0.686),
            (-0.173, -0.041, 0.438),
            (-0.173, 0.0, 0.394),
            (-0.173, 0.047, 0.382),
            (-0.173, 0.102, 0.389),
            (-0.173, 0.143, 0.433),
            (-0.173, 0.143, 0.519),
            (-0.173, 0.179, 0.559),
            (-0.173, 0.314, 0.559),
        ],
        0.037,
        steel,
        n=12,
    )
    for z in [0.486, 0.598, 0.653]:
        cyl((-0.173, -0.041, z), 0.054, 0.041, gun, n=8)
    box((-0.117, 0.228, 0.945), (0.423, 0.074, 0.052), gun, 0.018)
    for j, s in enumerate(sides):
        x = -0.117 + s * 0.158
        cyl((x, 0.205, 0.973), 0.03, 0.108, steel, n=13)
        key = "Hot" if s < 0 else "Cold"
        with part(key, (x, 0.205, 1.029)):
            for axis in (X, Y):
                cyl((x, 0.205, 1.042), 0.012, 0.102, chrome, axis, n=10)
            cyl((x, 0.205, 1.044), 0.022, 0.033, gun, n=12)
            disk((x, 0.205, 1.06), 0.016, 0.009, [shop_red, blue][j], Z, n=11)
        motion(key, "y", [-83, 0])
    tube(
        [(-0.117, 0.233, 0.937), (-0.117, 0.233, 1.018)]
        + [
            (-0.117, 0.136 + 0.097 * cos(j * P / 12), 1.018 + 0.097 * sin(j * P / 12))
            for j in range(1, 13)
        ]
        + [(-0.117, 0.039, 1.003)],
        0.021,
        chrome,
        n=12,
    )
    cyl((-0.117, 0.039, 0.995), 0.025, 0.038, gun, n=12)
    socket("Water", (-0.117, 0.039, 0.976))
    tube(
        [
            (0.134, -0.289, 0.811),
            (0.13, -0.381, 0.811),
            (0.451, -0.381, 0.811),
            (0.446, -0.299, 0.811),
        ],
        0.014,
        chrome,
        n=10,
    )
    red_towel((0.301, -0.396, 0.789), 0.197)
    socket("Wall", (0, 0.328, 1.071))
    note(clearance=["Hot", "Cold"], ground=0)


def coffee():
    edit(
        "Styled the espresso machine with rounded enamel sides, a gauge and a locking filter handle. Fitted a cup to the grooved drip tray and set a spoon in the coffee tin."
    )
    socket("Base")
    for s in sides:
        for t in sides:
            beam(
                (s * 0.374, t * 0.226, 0.004),
                (s * 0.344, t * 0.208, 0.739),
                0.067,
                standgreen,
                0.008,
            )
        box((s * 0.346, 0, 0.251), (0.06, 0.471, 0.067), pine, 0.008)
        box((0, s * 0.191, 0.71), (0.766, 0.069, 0.089), standgreen, 0.006)
    box((0, 0, 0.246), (0.769, 0.461, 0.038), beech, 0.005)
    for j, x in enumerate(row(4, 0.159)):
        with at((x, 0, 0.264), rot=(0, 0, -0.181 + j * 0.116)):
            h = 0.247 + j * 0.009
            press(
                O,
                [
                    (0, 0.118, 0.204, 0.008),
                    (0.063, 0.145, 0.222, 0.009),
                    (h - 0.052, 0.139, 0.2, 0.009),
                    (h - 0.03, 0.105, 0.041, 0.008),
                    (h, 0.151, 0.022, 0.006),
                ],
                "d69b51" if j % 2 else "e9c587",
                n=2,
            )
            flat_panel(
                (0, -0.105, 0.124),
                0.106,
                0.087,
                0.007,
                0.011,
                "874530" if j != 2 else teal,
            )
            coffee_bean((0, -0.111, 0.125), 0.04, cream)
    box((0, 0, 0.779), (0.905, 0.574, 0.076), maple, 0.016)
    with at((-0.149, 0, 0.817)):
        press(
            O,
            [
                (0, 0.508, 0.487, 0.051),
                (0.057, 0.521, 0.508, 0.049),
                (0.084, 0.516, 0.502, 0.051),
                (0.097, 0.47, 0.461, 0.051),
            ],
            shop_red,
        )
        press(
            (0, 0.115, 0.052),
            [
                (0, 0.45, 0.287, 0.038),
                (0.363, 0.446, 0.281, 0.055),
                (0.437, 0.44, 0.277, 0.049),
            ],
            ox_red,
        )
        box((0, 0, 0.414), (0.531, 0.476, 0.208), gloss(shop_red), 0.078, k=3)
        flat_panel((0, -0.23, 0.407), 0.396, 0.136, 0.043, 0.047, gun)
        gauge((0, -0.251, 0.407), 0.057)
        for s in sides:
            disk((s * 0.148, -0.262, 0.407), 0.035, 0.029, iron, n=13)
            disk(
                (s * 0.148, -0.278, 0.407),
                0.029,
                0.02,
                green if s > 0 else toolyellow,
                n=13,
            )
        box((0, -0.136, 0.101), (0.402, 0.206, 0.027), gun, 0.019)
        for x in row(11, 0.032):
            box((x, -0.136, 0.116), (0.017, 0.158, 0.005), steel, 0.001)
        cyl((-0.031, -0.141, 0.31), 0.077, 0.029, gun, n=17)
        pt = (-0.031, -0.141, 0.2939)
        with part("Filter", pt):
            lathe(
                pt,
                [(0.025, -0.044), (0.048, -0.033), (0.065, -0.009), (0.065, 0.001)],
                steel,
                n=17,
            )
            stick((-0.009, -0.184, 0.27), (0.119, -0.339, 0.27), 0.018, gun, n=9)
            stick(
                (0.053, -0.255, 0.27),
                (0.142, -0.357, 0.27),
                0.027,
                rubber,
                n=11,
                bev=0.006,
            )
            socket("Espresso", (-0.031, -0.141, 0.248))
        motion("Filter", "y", [-32, 12])
        with part("Demitasse", (-0.031, -0.143, 0.119)):
            with at((-0.031, -0.143, 0.119), rot=(0, 0, -0.287)):
                lathe(
                    O,
                    [(0.047, 0), (0.096, 0.009), (0.099, 0.016), (0.059, 0.012)],
                    gloss(cream),
                    16,
                )
                lathe(
                    O,
                    [
                        (0.033, 0.009),
                        (0.038, 0.016),
                        (0.046, 0.023),
                        (0.059, 0.057),
                        (0.062, 0.082),
                        (0.054, 0.081),
                        (0.05, 0.062),
                    ],
                    gloss("fff0cd"),
                    16,
                )
                ring((0, 0, 0.073), 0.06, 0.0026, shop_red, n=16, k=5)
                disk((0, 0, 0.064), 0.056, 0.004, gloss(choc), Z, n=16)
                curl(
                    [
                        (0.049, 0, 0.069),
                        (0.106, 0, 0.093),
                        (0.117, 0, 0.038),
                        (0.036, 0, 0.034),
                    ],
                    0.0075,
                    ivory,
                    8,
                    6,
                )
        tube(
            [(-0.198, -0.127, 0.361), (-0.198, -0.183, 0.25), (-0.231, -0.216, 0.175)],
            0.011,
            steel,
        )
        for v in sides:
            box((0.189 * v, 0, 0.532), (0.015, 0.286, 0.043), steel, 0.005)
    with at((0.277, 0.072, 0.817)):
        lathe(
            O,
            [
                (0.093, 0),
                (0.107, 0.018),
                (0.107, 0.194),
                (0.099, 0.207),
                (0.091, 0.207),
                (0.089, 0.15),
            ],
            gloss("edcd95"),
            18,
        )
        disk((0, 0, 0.151), 0.094, 0.01, choc, Z, n=17)
        ring((0, 0, 0.202), 0.102, 0.007, teal, n=18, k=5)
        coffee_bean((0, -0.107, 0.106), 0.069, "71332c")
        stick((0.016, 0, 0.136), (0.098, 0.037, 0.294), 0.009, steel)
        ell((0.1, 0.039, 0.295), (0.018, 0.008, 0.029), steel, (-0.219, 0.393, 0))
    socket("Mug", (0.259, -0.169, 0.817))
    note(ground=0, clearance=["Filter"])


def coffee_bean(p, r, c):
    with at(p, (0, 0.53, 0), r):
        ell(O, (0.516, 0.101, 0.787), c, n=12)
        curl(
            [
                (0, -0.073, 0.684),
                (-0.323, -0.137, 0.198),
                (0.31, -0.141, -0.224),
                (-0.012, -0.071, -0.643),
            ],
            0.042,
            tone(c, 0.67),
            8,
            5,
        )


def bay_rug():
    edit(
        "Wove a low terracotta runner with an alpine zigzag, edge diamonds, alternating selvage and short, uneven fringe. Matched the workshop floor mat in the garage sketch."
    )
    wool = "Fab4736"
    bone = "Ff7cc91"
    flax = "Ff4ac66"
    dark = "F813537"
    marine = "F3a666b"
    # Thin layers sit just proud of the woven base, visible from both ends.
    box((0, 0, 0.01), (1.941, 1.242, 0.02), wool, 0.009)
    for s in sides:
        for y, d, c in [
            (0.562, 0.052, bone),
            (0.512, 0.027, dark),
            (0.488, 0.011, flax),
        ]:
            box((0, y * s, 0.0203), (1.918, d, 0.0031), c, 0)
        for x, d, c in [
            (0.909, 0.051, bone),
            (0.86, 0.023, dark),
            (0.833, 0.009, flax),
        ]:
            box((x * s, 0, 0.0208), (d, 1.108, 0.0032), c, 0)
        for j, y in enumerate(row(32, 0.0375)):
            a = 0.96 * s
            r = rng()
            h = r.uniform(0.051, 0.081) * s
            pos = V((a + h, y + r.uniform(-0.009, 0.009), 0.006))
            t = 0.013 + r.random() * 0.004
            mesh(
                [
                    (a, y - t, 0.016),
                    pos - V((0, t * 0.76, 0)),
                    pos + V((0, t * 0.76, 0)),
                    (a, y + t, 0.016),
                ],
                [(0, 1, 2, 3)] if s > 0 else [(0, 3, 2, 1)],
                bone if j % 6 else flax,
            )
        for x in row(17, 0.094):
            poly(
                [
                    (x - 0.02, s * 0.402),
                    (x, s * 0.382),
                    (x + 0.02, s * 0.402),
                    (x, s * 0.423),
                ],
                0.021,
                0.0032,
                bone if int(round(x / 0.094)) % 2 else dark,
            )
    for i in range(4):
        x = 0.389 * (i - 1.5)
        for t, col in [(-0.18, dark), (-0.122, flax), (0.014, bone), (0.169, marine)]:
            w = 0.108 if col == bone else (0.078 if col == marine else 0.039)
            top = t + 0.105 + w / 2
            poly(
                [
                    (x - 0.1945, top - 0.224),
                    (x, top),
                    (x + 0.1945, top - 0.224),
                    (x + 0.1945, top - w - 0.224),
                    (x, top - w),
                    (x - 0.1945, top - w - 0.224),
                ],
                0.021,
                0.0034,
                col,
            )
    for x in row(5, 0.389):
        poly(
            [(x - 0.045, 0.023), (x, 0.09), (x + 0.045, 0.023), (x, -0.044)],
            0.021,
            0.0036,
            bone,
        )
    socket("Floor")
    note(ground=0)


def work_smock():
    # Apron panels flare away from the wall. Sew one coarse canvas shape with
    # bias tape and a separate divided pocket above the hem.
    def panel(t, u, front=0):
        width = 0.132 + 0.002 * sin(4 * t) + 0.103 * min(1, t * 2.3)
        x = u * width
        y = (
            0.091
            - t * 0.093
            + 0.017 * cos(u * P * 2 - 0.32) * (0.3 + 0.7 * t)
            + 0.021 * u * u
            - front
        )
        z = 1.377 - 0.849 * t - 0.009 * sin(4 * u) * t * t
        return (x, y, z)

    surface(
        [[panel(j / 8, 1 - i / 6) for i in range(13)] for j in range(9)],
        "F466277",
        back="F34455c",
        thickness=0.007,
    )
    for s in sides:
        path = [panel(i / 10, s, 0.003) for i in range(11)]
        strip(path, 0.011, 0.008, "F9a7457", X)
    strip([panel(1, -1 + i / 6, 0.006) for i in range(13)], 0.014, 0.006, "Fbc8659", Z)
    surface(
        [
            [panel(0.54 + t * 0.25, 0.756 - i * 0.126, 0.018) for i in range(13)]
            for t in (0, 1)
        ],
        "F355065",
        back="F6b7983",
        thickness=0.018,
    )
    strip(
        [panel(0.54, -0.756 + i * 0.126, 0.022) for i in range(13)],
        0.018,
        0.009,
        "Faf7350",
        Z,
    )
    strip([panel(t, 0.0, 0.022) for t in [0.54, 0.7, 0.79]], 0.011, 0.009, "Fa05b37", X)
    tube(
        [
            panel(0, -0.837),
            (-0.049, 0.038, 1.534),
            (-0.019, 0.057, 1.556),
            (0, 0.048, 1.565),
            (0.022, 0.056, 1.556),
            (0.05, 0.028, 1.55),
            panel(0, 0.837),
        ],
        0.012,
        walnut,
        n=7,
    )
    for s in sides:
        disk(panel(0, s * 0.837, 0.011), 0.017, 0.011, brass, n=9)


def change_bench():
    edit(
        "Opened a slatted shoe rack under a beech bench, put work boots on it and hung a pocketed mechanic's apron on a forged double hook. Left four free hanging points."
    )
    for s in sides:
        x = s * 0.727
        for t in sides:
            box((x, t * 0.203, 0.23), (0.059, 0.066, 0.453), standgreen, 0.006)
        for z in [0.094, 0.399]:
            box((x, 0, z), (0.067, 0.455, 0.061), standgreen, 0.006)
        box((x, 0.204, 1.189), (0.057, 0.051, 1.399), pine, 0.005)
        beam((x, 0.195, 1.621), (x, -0.06, 1.822), 0.041, standgreen, 0.005)
    for y in row(3, 0.171):
        box((0, y, 0.456), (1.661, 0.161, 0.066), sawn(beech, 0.039), 0.008)
    for y in row(6, 0.071):
        cyl((0, y, 0.111), 0.014, 1.461, gun, X, n=9)
    for s in sides:
        with part(
            "Boot_" + ("L" if s < 0 else "R"), (0.37 + s * 0.104, -0.018, 0.125)
        ), at((0.37 + s * 0.104, -0.018, 0.1247), rot=(0, 0, 0.223 * s)):
            locker_shoe()
    box((0, 0.138, 1.534), (1.629, 0.065, 0.182), maple, 0.008)
    box((0, 0.082, 1.852), (1.676, 0.328, 0.063), beech, 0.008)
    for i, x in enumerate(row(5, 0.337)):
        disk((x, 0.1, 1.541), 0.044, 0.038, gun, n=14)
        tube(
            [(x, 0.093, 1.541), (x, 0.021, 1.541), (x, 0.01, 1.567), (x, 0.001, 1.614)],
            0.013,
            brass,
            n=8,
        )
        ell((x, 0.001, 1.617), 0.021, brass, n=9)
        socket("Hook_" + str(i), (x, 0.028, 1.561))
    with part("Apron", (-0.337, 0.043, 1.56)), at((-0.337, 0, 0)):
        work_smock()
    socket("Shelf", (0, 0.038, 1.884))
    socket("Sit", (0.313, -0.03, 0.489))
    note(ground=0)
