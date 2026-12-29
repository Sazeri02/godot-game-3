"""Trail camp beyond Pine Run. Fit the bedding and lantern to the tent.
Watercraft share the same launch interface as Minnow at the fuel pontoon."""

from commons import *
from outcrop import cobble
from coastguard import hemp
from contextlib import nullcontext

fly = "Fe96724"
deep_orange = "Fc6461e"
tarpaulin = "F156b63"
canvas = "Fffdb88"
camp_iron = "M283c44"
sand = "f5c576"


def fly_tent():
    edit(
        "Draped a striped ridge tent over paired A-frames. Stitched the hems, rolled both entrance flaps back with ties and pegged four diagonal guys. The groundsheet is open for the sleeping roll and storm lantern, with a separate hook under the ridge."
    )
    d = 1.538
    w = 1.447
    box((0, 0, 0.041), (2.84, 2.969, 0.082), tarpaulin, 0.036)
    blocker((0, 0, 0.038), (2.819, 2.971, 0.076))
    box((0, 0, 0.078), (2.601, 2.877, 0.035), "Fe8b462", 0.016)
    for s in sides:

        def roof(t, u):
            wave = sin(P * t)
            x = w * u - 0.062 * wave * sin(u * 3.14)
            z = (
                1.972
                - 1.901 * u
                - 0.083 * wave
                - 0.055 * sin(P * u) * wave
                + 0.03 * cos(u * 9 + t * 30) * wave
            )
            return V((s * x, (2 * t - 1) * d, z))

        for j, (lo, hi) in enumerate(
            [(0, 0.088), (0.088, 0.732), (0.732, 0.817), (0.817, 0.932), (0.932, 1)]
        ):
            n = 7 if j == 1 else 1
            grid = [
                [roof(i / 16, lo + (hi - lo) * k / n) for i in range(17)]
                for k in range(n + 1)
            ]
            surface(
                grid,
                [deep_orange, fly, canvas, fly, tarpaulin][j],
                reverse=s > 0,
                back="Fc87b2a",
                thickness=0.014,
            )
        for u in [0, 0.089, 0.937, 1]:
            if u == 0 and s < 0:
                continue
            tube(
                [roof(i / 16, u) for i in range(17)],
                0.021 if u < 0.01 else 0.013,
                tarpaulin if u > 0.9 else deep_orange,
                n=7,
            )
        box_span(
            roof(0.5, 1), roof(0.5, 0.022), 0.036, 2.916, rot=mat((0, -s * 0.652, 0))
        )
        for t in [0, 1]:
            a, b = roof(t, 1), roof(t, 0)
            v = 1 if t else -1
            stick(a, b, 0.041, board("b06938"), n=9)
            bar_bound(a, b, 0.039)
            stake = V((s * 1.977, (d + 0.491) * v, 0.03))
            stick(stake, stake + V((s * 0.058, v * 0.048, 0.163)), 0.027, steel, n=8)
            tube(
                [roof(t, 0.313), stake + V((0.032 * s, 0.029 * v, 0.096)), a],
                0.011,
                hemp,
                n=5,
            )
            cyl(stake + V((s * 0.029, v * 0.028, 0.103)), 0.044, 0.019, "f5bd26", n=8)
        a, b = (s * 1.031, -1.443, 0.126), (s * 0.047, -1.439, 1.884)
        grid = []
        for i in range(7):
            f = i / 6
            p = V(a).lerp(V(b), f)
            q = V((s * 1.421, -1.457, 0.057)).lerp(V((s * 0.038, -1.459, 1.906)), f)
            grid.append([p, p.lerp(q, 0.438) + V((0, -0.037, 0.019)), q])
        surface(grid, canvas, s < 0, deep_orange, 0.013)
        stick(a, b, 0.079, canvas, 0.024, n=11)
        p = V(a).lerp(V(b), 0.396)
        cyl(p, 0.071, 0.107, tarpaulin, V(b) - V(a), n=11)
        tube(
            [p, p + V((s * 0.149, -0.041, -0.135)), p + V((s * 0.23, -0.041, -0.036))],
            0.015,
            tarpaulin,
            n=5,
        )
        for i in range(5):
            p = (s * 1.392, -1.244 + 0.643 * i, 0.042)
            box(p, (0.103, 0.058, 0.084), gun, 0.011)
    poly([(-1.431, 0.051), (1.431, 0.051), (0, 1.957)], -1.458, 0.034, deep_orange, F)
    poly([(-0.407, 0.997), (0.409, 0.997), (0, 1.559)], -1.481, 0.031, tarpaulin, F)
    for j in range(4):
        box(
            (0, 1.504, 1.031 + 0.121 * j),
            (0.711 - 0.153 * j, 0.029, 0.022),
            canvas,
            0.006,
        )
    for s in sides:
        beam((s * 0.424, 1.496, 0.992), (0, 1.496, 1.594), 0.034, canvas, 0.004)
    blocker((0, 1.458, 0.651), (1.311, 0.039, 1.256))
    tube(
        [(0, -1.686, 1.976)]
        + [roof(i / 16, 0) for i in range(17)]
        + [(0, 1.686, 1.976)],
        0.041,
        board("944226"),
        n=9,
    )
    for s in sides:
        disk((0, s * 1.655, 1.974), 0.051, 0.084, brass, n=9)
    ring((0, -0.881, 1.823), 0.055, 0.012, brass, F, n=13, k=5)
    socket("Hook", (0, -0.882, 1.823))
    socket("Bed", (0.163, 0.143, 0.096))
    socket("Lamp", (-0.514, -0.99, 0.096))
    note(camp={"Lamp": 984, "Bed": 986})


def kindling():
    edit(
        "Set eleven uneven stream stones into a dark ash bed. Split the ends of staggered, charred logs and arranged the coals below a group of curling flames. The entire fire and the glancing amber light switch off together, leaving only the hearth."
    )
    cyl((0, 0, 0.024), 0.756, 0.048, "S4c4140", n=20)
    for j in range(11):
        a = T * j / 11 + 0.19
        z = spread(0.132, 0.213)
        cobble(
            rad(a, spread(0.721, 0.798), z),
            (0.173, 0.278, z),
            ["86695a", "82736d", "8b8584", "795b4e"][j % 4],
            (0, 0, a + spread(-0.27, 0.27)),
            n=8,
        )
    round_post((0, 0, 0.152), 0.91, 0.301)
    for j, (p, q, r) in enumerate(
        [
            ((-0.481, 0.149, 0.154), (0.388, 0.314, 0.14), 0.111),
            ((-0.388, -0.31, 0.133), (0.41, -0.283, 0.161), 0.104),
            ((-0.329, 0.427, 0.264), (0.102, -0.469, 0.343), 0.109),
            ((0.531, -0.113, 0.189), (-0.273, 0.016, 0.517), 0.093),
            ((-0.41, -0.137, 0.184), (0.228, 0.051, 0.557), 0.086),
        ]
    ):
        v = V(q) - V(p)
        with at(p, axes(v)):
            length = v.length
            turned(
                O,
                [(r, 0), (r * 1.077, 0.121), (r * 0.943, length * 0.676), (r, length)],
                "K673824",
                n=10,
                shade=lambda a, r, z, k: tone(
                    "K5d3021",
                    (0.631 + 0.31 * (k == 0 or k == 3))
                    * (1.051 + 0.221 * sin(3 * a + z)),
                ),
            )
            for z in [0, length]:
                cyl((0, 0, z), r * 0.796, 0.008, "ae7852", n=9)
                for i in range(3):
                    a = i * 2.154 + j
                    stick(
                        rad(a, r * 0.149, z),
                        rad(a + 0.197, r * 0.81, z),
                        0.01,
                        "482c28",
                        0.003,
                        n=4,
                    )
            for k in range(6):
                a = T * k / 6
                tube(
                    [
                        rad(a, r, 0.03),
                        rad(a + 0.121, r * 1.058, 0.211),
                        rad(a - 0.173, r, length * 0.788),
                    ],
                    [0.011, 0.017, 0.007],
                    "322526",
                    n=5,
                )
    for j in range(24):
        a = j * 2.399
        cobble(
            rad(a, spread(0.127, 0.571), 0.076),
            (0.089, 0.134, 0.069),
            "413230",
            (0, 0, a),
            n=6,
        )
    with part("Flame", (0, 0, 0.168)):
        for j in range(51):
            a = j * 2.399
            ell(
                rad(a, spread(0.186, 0.568), 0.085),
                (0.081, 0.043, 0.037),
                ["Ee7140c", "Yfc740b", "Eaa160b"][j % 3],
                (0, 0, a),
                n=6,
                m=3,
            )
        for j in range(10):
            u = T * j / 9
            center = j == 9
            h = 1.274 if center else spread(0.441, 0.912)
            r = 0.24 if center else spread(0.086, 0.173)
            p = rad(
                u, 0 if center else spread(0.158, 0.327), 0.211 if center else 0.143
            )
            with at(p, (0, 0, u)):

                def tongue(t, r, z, k):
                    return rad(t, r, z) + V(
                        (
                            0.171 * sin(5 * z / h) * z / h,
                            0.085 * cos(4 * z / h) * z / h,
                            0,
                        )
                    )

                turned(
                    O,
                    [
                        (0.041, 0),
                        (r * 0.801, 0.134 * h),
                        (r, 0.331 * h),
                        (0.671 * r, 0.538 * h),
                        (0.607 * r, 0.752 * h),
                        (0.268 * r, 0.894 * h),
                        (0.004, h),
                    ],
                    "Yfff15a" if center or j % 2 else "Efc5721",
                    n=9,
                    warp=tongue,
                    shade=lambda a, r, z, k: mix(
                        "fa4a14",
                        "fff289",
                        (0.19 + 0.697 * z / h) if not center else 0.77 + 0.119 * sin(a),
                    ),
                )
        for j in range(9):
            a = j * 2.39
            start = rad(a, 0.331, 0.891 + 0.143 * (j % 4))
            stick(start, start + rad(a, 0.029, 0.097), 0.015, "Yffcd32", 0.006, n=5)
        bulb("FireGlow", (0, 0, 0.694), "ff8b3e", 3.396, 5.734)
    note(ember="Flame")


def camp_stool():
    edit(
        "Bent two tubular U frames of different widths around a common axle. The backrest counter-rotates as they close. The striped sling seat follows the top crossbars, with a separate tool pocket on the back and rubber feet under each rail."
    )
    a = 0.307
    b = 0.258
    h = 0.299
    for s in sides:
        cyl((s * 0.395, 0, h), 0.042, 0.017, brass, X, n=12)
        cyl((s * 0.465, 0, h), 0.036, 0.023, brass, X, n=9)
    cyl((0, 0, h), 0.018, 0.672, steel, X, n=10)
    for side, w, key in [(1, 0.361, "Fold"), (-1, 0.428, "Inner")]:
        with part(key, (0, 0, h)):
            for s in sides:
                p = V((s * w, -side * a, h - b))
                q = V((s * w, side * a, h + b))
                stick(p, q, 0.024, camp_iron, n=10)
                ell(p, 0.041, gun, n=10, m=8)
                cyl(q, 0.032, 0.064, camp_iron, X, n=10)
                bar_bound(p, q, 0.026)
                cyl((s * w, 0, h), 0.037, 0.048, gun, X, n=10)
            cyl((0, side * a, h + b), 0.024, w * 2, steel, X, n=10)
            if side == -1:
                socket("FrontRail", (0, -a, h + b))
            else:
                with part("Upright", (0, a, h + b)):
                    for s in sides:
                        x = 0.361 * s
                        stick(
                            (x, a + 0.039, h + b + 0.024),
                            (x, a + 0.167, h + b + 0.587),
                            0.022,
                            steel,
                            n=9,
                        )
                        ell((x, a + 0.167, h + b + 0.586), 0.031, gun, n=9, m=5)
                    with at((0, a + 0.12, h + b + 0.406), (-0.226, 0, 0)):
                        box(O, (0.758, 0.053, 0.341), deep_orange, 0.026)
                        for x in [-0.251, 0.251]:
                            box((x, -0.026, 0), (0.061, 0.013, 0.333), canvas, 0.005)
                        box((0.066, 0.056, 0), (0.353, 0.113, 0.197), tarpaulin, 0.022)
                        box(
                            (0.066, 0.098, 0.063),
                            (0.371, 0.062, 0.127),
                            tarpaulin,
                            0.014,
                        )
                        disk((0.066, 0.129, 0.027), 0.019, 0.017, brass, n=8)
                        blocker(O, (0.729, 0.076, 0.317))
                    with part("Sling", (0, a, h + b)):
                        box((0, 0, h + b + 0.037), (0.642, 2 * a, 0.024), fly, 0.009)
                        for s in sides:
                            box(
                                (0, s * (a - 0.004), h + b + 0.03),
                                (0.631, 0.019, 0.011),
                                deep_orange,
                                0.001,
                            )
                        for x in [-0.249, 0.249]:
                            box(
                                (x, 0, h + b + 0.049),
                                (0.056, 2 * a, 0.006),
                                canvas,
                                0.002,
                            )
                        for s in sides:
                            box(
                                (0.298 * s, 0, h + b + 0.041),
                                (0.034, 2 * a, 0.028),
                                deep_orange,
                                0.005,
                            )
                        place_seat("Seat", (0, 0, h + b + 0.049))
    motion("Fold", "x", [0, 38])
    motion("Inner", "x", [-38, 0])
    note(
        drive_ratios={"Fold": {"Inner": -1}},
        counterturn={"Upright": "Fold"},
        web_seat=dict(node="Sling", end="FrontRail", depth=2 * a, rise=b),
        collapsible=True,
    )


def kettle_barbecue():
    edit(
        "Raised a red enamel grill on three angled legs and a wire shelf. Cut the kettle and cover as separate hollow shells. A side thermometer, lid stop, steam slots and wooden handgrip follow the rear hinge. Removable links with grill marks lie above the coals."
    )
    c = "Jb7281a"
    for j in range(3):
        angle = 0.519 + T * j / 3
        p = rad(angle, 0.433, 0.047)
        q = rad(angle, 0.242, 0.746)
        stick(p, q, 0.031, steel, n=10)
        bar_bound(p, q, 0.031)
        ell(p, (0.061, 0.06, 0.047), gun, n=9, m=6)
        stick(q.lerp(p, 0.14), q, 0.049, camp_iron, n=9)
    for r in [0.127, 0.239, 0.374]:
        ring((0, 0, 0.267), r, 0.014, camp_iron, n=18, k=5)
    for j in range(3):
        stick(
            (0, 0, 0.267), rad(T * j / 3 + 0.519, 0.383, 0.267), 0.014, camp_iron, n=6
        )
    cyl((0, 0, 0.486), 0.219, 0.043, camp_iron, n=15, b=0.014)
    cyl((0, 0, 0.552), 0.113, 0.141, steel, n=11)
    turned(
        O,
        [
            (0.091, 0.586),
            (0.233, 0.617),
            (0.371, 0.711),
            (0.453, 0.824),
            (0.497, 0.946),
            (0.503, 1.021),
            (0.477, 1.024),
            (0.457, 0.919),
            (0.358, 0.769),
            (0.214, 0.674),
            (0.057, 0.648),
        ],
        c,
        n=28,
    )
    ring((0, 0, 0.998), 0.494, 0.024, camp_iron, n=28, k=6)
    round_post((0, 0, 0.831), 0.417, 0.371)
    tube(
        [
            (-0.182, -0.458, 0.924),
            (-0.151, -0.609, 0.937),
            (0.153, -0.609, 0.937),
            (0.182, -0.458, 0.924),
        ],
        0.019,
        camp_iron,
        n=8,
    )
    cyl((0, -0.611, 0.937), 0.039, 0.225, board("a87242"), X, n=10)
    for i in range(23):
        p = rad(i * 2.399, 0.341 * sqrt((i + 0.5) / 23), 0.831)
        box(
            p,
            (0.116, 0.119, 0.088),
            ["392e30", "69362c", "312832"][i % 3],
            0.024,
            (0.197 * sin(i), 0.188 * cos(1.8 * i), i * 2.08),
        )
    with part("Coals", (0, 0, 0.827)):
        for i in range(14):
            ell(
                rad(i * 2.43, 0.307 * sqrt((i + 0.5) / 14), 0.862),
                (0.074, 0.041, 0.027),
                "Efc4016",
                (0, 0, i),
                n=7,
                m=4,
            )
        bulb("Embers", (0, 0, 0.894), "ff6e2b", 0.213, 0.92)
    ring((0, 0, 0.987), 0.463, 0.019, steel, n=26, k=5)
    for x in row(16, 0.057):
        cyl((x, 0, 0.992), 0.011, 2 * sqrt(0.458**2 - x * x), camp_iron, Y, n=7)
    with part("Supper", (0, 0, 1.006)):
        for j, y in enumerate(row(3, 0.151)):
            with at((0, y, 1.065), (0, 0, 0.097 * sin(j))):
                path = [
                    V((0.277 * t, 0.057 * (1 - t * t), 0))
                    for t in np.linspace(-1, 1, 11)
                ]
                tube(
                    path,
                    [0.02, 0.055] + [0.061] * 7 + [0.055, 0.019],
                    ["bc5a24", "df7631", "b94c20"][j],
                    n=10,
                )
                for k in [2, 4, 6, 8]:
                    q = path[k]
                    arc(q, 0.058, 0.005, "7f371a", P / 2, 1.5 * P, X, n=8, k=4)
    p = (0, 0.553, 1.048)
    for s in sides:
        box((s * 0.176, 0.487, 0.998), (0.077, 0.171, 0.071), camp_iron, 0.009)
        cyl((s * 0.173, 0.553, 1.048), 0.038, 0.111, steel, X, n=11)
    with part("Lid", p):
        turned(
            O,
            [
                (0.473, 1.039),
                (0.513, 1.039),
                (0.506, 1.128),
                (0.441, 1.261),
                (0.293, 1.396),
                (0.088, 1.439),
                (0.052, 1.417),
                (0.264, 1.366),
                (0.412, 1.234),
                (0.467, 1.12),
            ],
            c,
            n=26,
            closed=True,
        )
        cyl((0, 0, 1.43), 0.108, 0.032, c, n=15)
        ring((0, 0, 1.062), 0.511, 0.018, gun, n=26, k=6)
        box((0, 0.498, 1.088), (0.171, 0.156, 0.076), camp_iron, 0.009)
        cyl(p, 0.035, 0.226, camp_iron, X, n=10)
        tube(
            [
                (-0.133, 0, 1.408),
                (-0.133, 0, 1.577),
                (0.133, 0, 1.577),
                (0.133, 0, 1.408),
            ],
            0.019,
            steel,
            n=8,
        )
        cyl((0, 0, 1.577), 0.041, 0.239, board("b87835"), X, n=11)
        with at((0, -0.306, 1.391), (0.656, 0, 0)):
            cyl(O, 0.083, 0.045, steel, n=13)
            cyl((0, 0, 0.026), 0.064, 0.012, bone, n=13)
            beam((0, 0, 0.033), (0.034, 0.039, 0.033), 0.009, "b5281a")
        with at((0.279, 0.04, 1.391), (0, 0.544, 0)):
            cyl(O, 0.107, 0.021, steel, n=15)
            for k in row(3, 0.047):
                box((k, 0, 0.011), (0.021, 0.121, 0.011), gun, 0.005)
        round_post((0, 0, 1.21), 0.424, 0.334)
    motion("Lid", "x", [-108, 0])
    note(clearance=["Lid"], display_pose={"Lid": -104}, supper="Supper", ember="Coals")


def hurricane():
    edit(
        "Lathed a copper pressure tank, crimped reflector and ribbed chimney. Bent the twin air tubes and crossed cage wires around an independently lit mantle. A folding bail rests on its own pins and carries a hanging marker."
    )
    enamel = "M196357"
    turned(
        O,
        [
            (0.112, 0.001),
            (0.149, 0.009),
            (0.147, 0.033),
            (0.128, 0.051),
            (0.121, 0.103),
            (0.089, 0.139),
            (0.082, 0.167),
        ],
        enamel,
        n=21,
    )
    for z, r in [(0.03, 0.144), (0.122, 0.108), (0.153, 0.085)]:
        ring((0, 0, z), r, 0.009, brass, n=19, k=5)
    disk((0, -0.106, 0.084), 0.042, 0.076, brass, n=11)
    disk((0, -0.149, 0.084), 0.034, 0.019, gun, n=10)
    box((0, -0.163, 0.084), (0.011, 0.017, 0.05), "eed898", 0.003)
    with part("Mantle", (0, 0, 0.266)):
        turned(
            O,
            [
                (0.064, 0.146),
                (0.098, 0.186),
                (0.102, 0.237),
                (0.089, 0.306),
                (0.078, 0.353),
            ],
            "Lfff3ce",
            n=18,
            shade=lambda a, r, z, k: [
                "Lffae57",
                "Lffd26a",
                "Lfff2b3",
                "Lffda73",
                "Lff9832",
            ][k],
        )
        bulb("Wick", (0, 0, 0.251), "ffc668", 1.739, 4.672)
    for s in sides:
        tube(
            [
                (0.081 * s, 0, 0.069),
                (0.142 * s, 0, 0.134),
                (0.155 * s, 0, 0.363),
                (0.131 * s, 0, 0.417),
                (0.067 * s, 0, 0.439),
            ],
            0.019,
            enamel,
            n=8,
        )
        for t in sides:
            tube(
                [
                    (0.138 * s, 0, 0.172),
                    (0.097 * s, 0.073 * t, 0.161),
                    (0, 0.116 * t, 0.256),
                    (-0.081 * s, 0.079 * t, 0.35),
                    (-0.15 * s, 0, 0.356),
                ],
                0.0045,
                brass,
                n=5,
            )
        cyl((s * 0.151, 0, 0.392), 0.028, 0.057, brass, X, n=9)
    turned(
        O,
        [
            (0.091, 0.339),
            (0.132, 0.357),
            (0.13, 0.379),
            (0.096, 0.409),
            (0.071, 0.413),
            (0.061, 0.471),
            (0.041, 0.513),
        ],
        enamel,
        n=19,
    )
    for z in [0.428, 0.459, 0.497]:
        cyl((0, 0, z), 0.076, 0.008, brass, n=17)
    for j in range(10):
        a = T * j / 10
        box(rad(a, 0.069, 0.444), (0.008, 0.021, 0.019), gun, 0.003, (0, 0, a))
    p = V((0, 0, 0.392))
    with part("Handle", p):
        arc(p, 0.198, 0.011, gun, n=20, k=7)
        arc(p, 0.198, 0.017, board("925124"), 0.36 * P, 0.64 * P, n=9, k=7)
        for s in sides:
            cyl((s * 0.199, 0, 0.392), 0.018, 0.037, steel, X, n=10)
        socket("Hang", (0, 0, 0.57))
    round_post((0, 0, 0.246), 0.143, 0.489)
    motion("Handle", "x", [-93, 93])
    note(clearance=["Handle"])


def silk_swing():
    edit(
        "Sagged ten coloured fabric strips between timber spreaders. Added braided lines to two separate end eyes, a striped bolster, a piped edge and crossing oak feet. The bed swings from the line through the eyes and carries its seat with it."
    )
    frame = "B8e5031"
    for s in sides:
        x = 1.379 * s
        box((x, 0, 0.092), (0.233, 1.919, 0.184), frame, 0.019)
        blocker((x, 0, 0.089), (0.232, 1.918, 0.179))
        a, b = (s * 1.207, 0, 0.143), (s * 2.461, 0, 2.327)
        beam(a, b, (0.174, 0.143), board("c57a31"), 0.018)
        box_span(a, b, 0.171, 0.141)
        for t in sides:
            stick((x, 0.787 * t, 0.118), (s * 1.587, 0, 0.748), 0.033, steel, n=8)
            boltpos = (s * 2.363, 0.073 * t, 2.16)
            disk(boltpos, 0.041, 0.043, brass, n=8)
        beam((s * 2.351, 0, 2.153), (s * 2.245, 0, 2.153), 0.058, gun, 0.008)
        cyl((s * 2.247, 0, 2.153), 0.076, 0.026, camp_iron, X, n=12)
        ring((s * 2.233, 0, 2.153), 0.078, 0.016, brass, X, n=14, k=6)
    box((0, 0, 0.212), (3.086, 0.134, 0.163), frame, 0.015)
    blocker((0, 0, 0.223), (3.06, 0.117, 0.154))

    def bed(x, y):
        t = x / 1.618
        return V((x, y, 0.643 + 0.779 * t * t + 0.179 * (y / 0.624) ** 2 * (1 - t * t)))

    with part("Cradle", (0, 0, 2.153)):
        palette = [
            tarpaulin,
            "F2c95ae",
            bone,
            "Fda4326",
            bone,
            bone,
            "Fda4326",
            bone,
            "F2c95ae",
            tarpaulin,
        ]
        for i, swatch in enumerate(palette):
            surface(
                [
                    [bed(1.618 * (j / 12 - 1), 0.1248 * (i + k - 5)) for j in range(25)]
                    for k in [0, 1]
                ],
                swatch,
                back=swatch,
                thickness=0.014,
            )
        for s in sides:
            tube(
                [bed(1.618 * (j / 12 - 1), 0.624 * s) for j in range(25)],
                0.023,
                hemp,
                n=6,
            )
            x = s * 1.617
            cyl((x, 0, 1.42), 0.042, 1.462, board("cb7729"), Y, n=11)
            for y in row(11, 0.123):
                q = (s * 2.182, 0, 2.147)
                stick((x, y, 1.432), q, 0.012, hemp, n=6)
                ring((x, y, 1.428), 0.044, 0.011, tarpaulin, Y, n=10, k=5)
            cyl((s * 2.181, 0, 2.154), 0.047, 0.043, gun, X, n=9)
            cyl((s * 2.207, 0, 2.153), 0.033, 0.051, brass, X, n=9)
        with at((1.207, 0, 1.236), (0, -0.631, 0)):
            box(O, (0.461, 1.002, 0.243), fly, 0.113, k=3)
            for y in [-0.332, 0.332]:
                box((0, y, 0.109), (0.361, 0.041, 0.035), canvas, 0.016)
        place_seat("Seat", (0, 0, 0.643))
        for x in [-1.08, 0, 1.08]:
            z = bed(x, 0).z - 0.041
            blocker((x, 0, z), (1.11, 1.086, 0.116), (0, -0.559 * x, 0))
    motion("Cradle", "x", [-19, 19])
    note(clearance=["Cradle"])


def eiderdown():
    edit(
        "Sewed ten down baffles into a tapered bag over a foam mat. Rolled a blue lining back over the opening and ran a two-colour zipper to the foot. The separate piped pillow lifts out. The kit fits through the ridge tent entrance."
    )
    box((0, 0, 0.048), (0.921, 2.189, 0.096), "F245961", 0.043, k=2)
    press(
        O,
        [
            (0.091, 0.822, 2.073, 0.16),
            (0.119, 0.863, 2.133, 0.18),
            (0.171, 0.86, 2.091, 0.171),
            (0.2, 0.773, 1.964, 0.202),
        ],
        "Ff79035",
        n=5,
    )
    for i in range(10):
        f = i / 9
        width = 0.688 + 0.172 * sin(2.1 * f)
        y = -0.918 + 0.151 * i

        def row0(y, v):
            return [
                (0.5 * width * cos(a), y, 0.174 + (0.069 + 0.043 * v) * sin(a))
                for a in [T * k / 14 for k in reversed(range(14))]
            ]

        skin(
            [
                row0(y + dy, t)
                for dy, t in [
                    (-0.076, 0),
                    (-0.061, 0.641),
                    (-0.017, 1),
                    (0.033, 0.933),
                    (0.063, 0.596),
                    (0.076, 0),
                ]
            ],
            tone("Ff19129", 0.963 + 0.041 * cos(i)),
        )
    for s in sides:
        line = [
            (0.418 * s, 0.481, 0.169),
            (0.436 * s, 0.314, 0.172),
            (0.43 * s, -0.663, 0.166),
            (0.402 * s, -0.924, 0.159),
            (0.28 * s, -1.021, 0.143),
        ]
        tube(line, 0.016, camp_iron, n=7)
        for j in range(20):
            box(
                (s * 0.443, 0.278 - j * 0.054, 0.175),
                (0.014, 0.014, 0.023),
                brass,
                0.003,
            )
    box((0.425, 0.396, 0.172), (0.044, 0.082, 0.057), brass, 0.008)
    ring((0.443, 0.358, 0.137), 0.041, 0.009, gun, X, n=11, k=5)
    box((0, 0.461, 0.273), (0.822, 0.254, 0.081), "F286a7d", 0.04, k=2)
    tube(
        [
            (-0.407, 0.364, 0.304),
            (-0.241, 0.366, 0.312),
            (0.233, 0.374, 0.312),
            (0.415, 0.363, 0.304),
        ],
        0.012,
        canvas,
        n=7,
    )
    with part("Pillow", (0, 0.841, 0.201)):
        box((0, 0.841, 0.292), (0.736, 0.426, 0.184), "Ff7db93", 0.088, k=3)
        pts = [
            (x, y + 0.841, 0.291) for x, y in round_rect(0, 0, 0.742, 0.431, 0.076, 4)
        ]
        tube(pts, 0.011, "Fc6772e", n=6, loop=True)
    blocker((0, 0, 0.109), (0.895, 2.152, 0.22))
    socket("Base", O)
    socket("Sleep", (0, 0.116, 0.297))
    note(pillow="Pillow")


def bear_cache():
    edit(
        "Hoisted two cinched waterproof food bags under rain caps. Replaced static cords with independent pulley lines tied to two crank drums. A paw emblem and FOOD sign mark the correct camp storage point."
    )
    z = 4.538
    wood = "B904520"
    cyl((0, 0, 2.318), 0.136, 4.636, wood, n=11, r2=0.108)
    cyl((0, 0, 0.209), 0.196, 0.418, camp_iron, n=12)
    round_post((0, 0, 2.357), 0.133, 4.714)
    for z0 in [0.419, 0.899, 3.984, 4.32]:
        ring((0, 0, z0), 0.144 - 0.008 * z0, 0.022, brass, n=12, k=6)
    box((0, 0, z), (3.57, 0.189, 0.157), wood, 0.016)
    blocker((0, 0, z), (3.566, 0.188, 0.159))
    for s in sides:
        beam((0, 0, z - 0.859), (0.794 * s, 0, z), 0.096, wood, 0.009)
        box_span((0, 0, z - 0.859), (0.794 * s, 0, z), 0.093)
        cyl((s * 0.797, 0, z), 0.027, 0.218, brass, Y, n=7)
    box((0, 0, 4.684), (3.687, 0.572, 0.136), tarpaulin, 0.061)
    fall = []
    ratios = {}
    for j, s in enumerate(sides):
        winch = "Winch" + str(j + 1)
        line = "Rope" + str(j + 1)
        bag = "Sack" + str(j + 1)
        x = s * 1.421
        v = s * 0.441
        drum = V((v, 0, 1.19))
        box((s * 0.296, 0.111, 1.19), (0.459, 0.093, 0.142), camp_iron, 0.009)
        with part(winch, drum):
            disk(drum, 0.103, 0.099, gun, n=13)
            for y in [-0.056, 0.056]:
                disk((v, y, 1.19), 0.139, 0.014, brass, n=14)
            beam((v, -0.073, 1.213), (v, -0.073, 0.981), 0.033, gun, 0.006)
            disk((v, -0.139, 0.981), 0.036, 0.169, wood, n=9)
        motion(winch, "z")
        disk((x, -0.093, z - 0.183), 0.096, 0.059, brass, n=12)
        box((x, -0.133, z - 0.113), (0.063, 0.021, 0.247), camp_iron, 0.007)
        box((x, -0.086, z - 0.031), (0.068, 0.134, 0.069), camp_iron, 0.008)
        p = V((x + s * 0.082, -0.019, z - 0.196))
        lead = 0.808
        tip = p - V((0, 0, lead))
        tube(
            [
                (s * 0.557, 0, 1.21),
                (s * 0.557, 0, 4.36),
                (s * 0.63, 0, 4.414),
                (x, 0, 4.421),
                (p.x, -0.019, 4.362),
                p + V((0, 0, 0.00081)),
            ],
            0.011,
            hemp,
            n=6,
        )
        with part(line, p):
            cyl(p - V((0, 0, lead * 0.5)), 0.012, lead - 0.0011, hemp, n=6, b=0)
        with part(bag, tip), at(tip):
            c = fly if j else "F267479"
            ring((0, 0, -0.067), 0.054, 0.012, brass, Y, n=11, k=6)
            cyl((0, 0, -0.014), 0.027, 0.026, camp_iron, n=10)
            turned(
                O,
                [
                    (0.123, -0.949),
                    (0.267, -0.909),
                    (0.353, -0.816),
                    (0.36, -0.448),
                    (0.319, -0.347),
                    (0.135, -0.219),
                    (0.113, -0.167),
                    (0.141, -0.114),
                ],
                c,
                n=14,
                warp=lambda a, r, z, k: rad(
                    a, r * (1 + 0.038 * cos(5 * a + k * 0.22)), z
                ),
            )
            for k in range(3):
                ring((0, 0, -0.212 + k * 0.032), 0.129, 0.019, hemp, n=12, k=5)
            for u in [-1, 1]:
                tube(
                    [
                        (u * 0.109, 0, -0.19),
                        (u * 0.237, 0, -0.283),
                        (u * 0.139, -0.174, -0.398),
                    ],
                    0.016,
                    hemp,
                    n=7,
                )
            disk((0, -0.352, -0.616), 0.166, 0.033, bone, n=14)
            with at((0, -0.376, -0.62), axes(F)):
                ell((0, -0.042, 0), (0.077, 0.056, 0.013), camp_iron, n=10, m=4)
                for i in range(4):
                    ell(
                        rad(i * 0.672 + 0.519, 0.097),
                        (0.022, 0.036, 0.012),
                        camp_iron,
                        (0, 0, i * 0.673 - 0.941),
                        n=7,
                        m=4,
                    )
        fall.append(dict(cable=line, driver=bag, length=lead))
        ratios[bag] = {winch: s * 180 / P / 0.107}
        motion(bag, "y", [-2.317, 0], "slide")
    a = Print("1c513e", 256, 128)
    a.text(bone, "FOOD", 50, 50, 82, 52)
    plate((0, -0.136, 2.286), 0.787, 0.394, 0.07, 0.034, brass)
    note(
        falls=fall,
        drive_ratios=ratios,
        display_pose={"Sack1": -1.928, "Sack2": -0.163},
        clearance=list(ratios),
    )


def loon_lake():
    edit(
        "Drew a trail map for Loon Lake with a lakeshore path, a second route to the summit, tent and canoe symbols and a red location mark. Set it behind a pinned cedar frame under a folded rain hood."
    )
    a = Print("e6da96", 768, 512)
    a.rect("c0cc8b", 50, 42, 97, 78)
    a.rect("214d46", 50, 90, 100, 20)
    a.text(bone, "LOON LAKE", 50, 90, 72, 11, track=2.19)
    for x, y, r in [(25, 48, 36), (87, 19, 29), (76, 60, 19)]:
        for j in range(5):
            f = r * (1 - j * 0.16)
            path = [
                (
                    x + f * cos(q) * (0.923 + 0.103 * cos(5 * q)),
                    y + f * sin(q) * (0.882 + 0.176 * cos(4 * q)),
                )
                for q in [k * T / 39 for k in range(40)]
            ]
            last = None
            for u, v in path:
                if 1 < u < 99 and 3 < v < 78:
                    if last:
                        a.line("95a668", 0.243, last, (u, v))
                    last = (u, v)
                else:
                    last = None
    a.fill(
        "689448",
        [
            (3, 46),
            (22, 71),
            (43, 56),
            (54, 74),
            (68, 55),
            (86, 74),
            (97, 66),
            (97, 79),
            (3, 79),
        ],
    )
    for x, y in [
        (8, 51),
        (13, 57),
        (18, 52),
        (34, 66),
        (58, 65),
        (87, 54),
        (92, 55),
        (29, 12),
        (22, 15),
        (13, 23),
        (52, 16),
        (53, 72),
        (66, 67),
        (74, 66),
        (86, 58),
    ]:
        a.fill(bottle, [(x - 2.156, y - 1), (x, y + 7.3), (x + 2.156, y - 1)])
        a.rect(bottle, x, y, 1, 7)
    shore = [
        (21, 35),
        (31, 47),
        (38, 43),
        (57, 56),
        (76, 44),
        (66, 39),
        (70, 31),
        (60, 22),
        (43, 25),
        (38, 32),
        (27, 28),
    ]
    a.line(bone, 3.7, *shore, loop=True)
    a.fill("3295b7", shore)
    for x, y in [(35, 38), (45, 34), (55, 43), (58, 32)]:
        a.line(
            "a2f0f1",
            0.694,
            (x - 3, y),
            (x - 1, y + 0.871),
            (x + 2, y - 0.341),
            (x + 4, y + 0.597),
        )
    path = [
        (10, 9),
        (17, 19),
        (16, 39),
        (29, 55),
        (34, 52),
        (53, 62),
        (81, 49),
        (76, 32),
        (82, 16),
        (67, 9),
        (50, 11),
        (35, 21),
        (17, 19),
    ]
    a.line(bone, 3, *path)
    a.line("b44a29", 1.323, *path)
    a.line(bottle, 1.147, (82, 16), (92, 27), (87, 36), (94, 44), (91, 68))
    for x, y in [(84, 19), (32, 54)]:
        a.rect(bone, x, y, 11, 15, 2)
        a.fill(
            "b66829",
            [(x - 4.389, y - 4), (x - 0.311, y + 5.216), (x + 4.333, y - 4)],
            [(x - 1.33, y - 3.735), (x + 0.237, y + 1.777), (x + 1.677, y - 3.735)],
        )
    a.disk(bone, 12, 10, 5, 7)
    a.disk("d63026", 12, 10, 3.336, 4.585)
    a.fill("f0a52a", [(49, 35), (61, 35), (58, 31), (52, 31)])
    a.line("243345", 0.893, (52, 28), (59, 40))
    for s in sides:
        x = 1.079 * s
        box((x, 0.042, 1.375), (0.139, 0.218, 2.751), board("8b4a2c"), 0.019)
        box((x, 0.035, 0.176), (0.178, 0.262, 0.351), camp_iron, 0.011)
        blocker((x, 0.042, 1.371), (0.157, 0.221, 2.744))
        beam((x, 0.036, 2.441), (x, -0.328, 2.79), 0.068, board("a05123"), 0.009)
        for z in [1.034, 2.522]:
            if s < 0:
                box((0, 0.039, z), (2.226, 0.146, 0.142), board("ba753d"), 0.014)
            disk((x, -0.083, z), 0.039, 0.067, brass, n=8)
    box((0, 0.021, 1.781), (2.065, 0.146, 1.451), board("9d5834"), 0.017)
    blocker((0, 0.01, 1.771), (2.076, 0.145, 1.511))
    plate((0, -0.061, 1.778), 1.967, 1.357, 0.066, 0.039, camp_iron)
    with at((0, -0.026, 2.838)):
        for t in sides:
            box(
                (0, t * 0.222, -0.044),
                (2.589, 0.496, 0.082),
                "M286159",
                0.023,
                (-0.244 * t, 0, 0),
            )
        cyl(O, 0.061, 2.577, brass, X, n=10)
    socket("Read", (0, -0.951, 1.776))
    note(legend="LOON LAKE")


def paddling():
    edit(
        "Built four open canoes with turned-up ends, wooden thwarts, contrasting rub rails, internal ribs and tie loops. Padded the two rack crossbars directly beneath each keel. The top red canoe can lift off, float at its waterline and return to the same pads."
    )
    wood = "B814425"
    for s in sides:
        y = 0.834 * s
        box((0, y, 0.081), (2.692, 0.212, 0.162), wood, 0.013)
        box((0, y, 1.057), (0.177, 0.176, 2.018), wood, 0.016)
        blocker((0, y, 0.097), (2.651, 0.208, 0.191))
        blocker((0, y, 1.015), (0.163, 0.157, 2.022))
        for z in [0.373, 1.271]:
            box((0, y, z), (2.649, 0.136, 0.118), board("bc7038"), 0.011)
            blocker((0, y, z), (2.649, 0.135, 0.116))
            for t in sides:
                box((t * 0.664, y, z + 0.083), (0.893, 0.141, 0.053), gun, 0.009)
                box((t * 1.295, y, z + 0.139), (0.101, 0.136, 0.298), camp_iron, 0.019)
                cyl((t * 1.283, y, z), 0.031, 0.167, brass, Y, n=7)
                stick((0, y, z - 0.237), (t * 0.394, y, z), 0.036, camp_iron, n=8)
        box((0, y, 2.044), (0.217, 0.241, 0.088), camp_iron, 0.013)
    box((0, 0, 1.028), (0.109, 1.721, 0.162), wood, 0.011)
    a = Print("f2df91", 512, 128)
    a.text("193a45", "LOON", 50, 50, 83, 65)
    for i in range(4):
        c = ["M2c8962", "Me59321", "M246998", "Mce3924"][i]
        p = (0.663 * (1 if i % 2 else -1), 0, 0.484 + 0.898 * (i // 2))
        with part("Canoe", p) if i == 3 else nullcontext(), at(p):
            stages = [
                (-1.992, 0.034, 0.288, 0.669),
                (-1.832, 0.117, 0.133, 0.548),
                (-1.49, 0.267, 0.059, 0.473),
                (-0.937, 0.414, 0, 0.421),
                (-0.423, 0.466, 0, 0.386),
                (0, 0.477, 0, 0.376),
            ]
            stages += [(-y, w, k, h) for y, w, k, h in stages[-2::-1]]
            loft = []
            rail = []
            strake = []
            inlay = []
            for j, (y, w, k, h) in enumerate(stages):

                def v(u, z):
                    return V((w * u, y, k + z * (h - k)))

                side = [
                    v(0.31, 0),
                    v(0.73, 0.137),
                    v(0.956, 0.373),
                    v(1, 0.701),
                    v(0.989, 1),
                    v(0.917, 1),
                    v(0.936, 0.68),
                    v(0.862, 0.416),
                    v(0.637, 0.245),
                    v(0.308, 0.148),
                ]
                loft.append(
                    list(reversed(side)) + [V((-p0.x, p0.y, p0.z)) for p0 in side]
                )
                rail.append(side[4])
                strake.append(side[3])
                if 2 <= j <= 8:
                    inlay.append((0.954 * w, y))
                    if j % 2 == 1:
                        rib = [
                            v(u, z)
                            for u, z in [
                                (0.877, 0.793),
                                (0.831, 0.454),
                                (0.561, 0.231),
                                (0.193, 0.156),
                            ]
                        ]
                        strip(
                            rib + [V((-p0.x, p0.y, p0.z)) for p0 in reversed(rib)],
                            0.039,
                            0.022,
                            wood,
                            Y,
                        )
            skin(loft, c, flat=True)
            for s in sides:
                with at(scale=(s, 1, 1)):
                    tube(rail, 0.024, board("d6974d"), n=7)
                    tube(
                        strake,
                        [0.0014, 0.005] + [0.012] * 7 + [0.005, 0.0014],
                        bone,
                        n=5,
                    )
                stick((0, s * 1.99, 0.287), (0, s * 1.99, 0.671), 0.037, wood, n=8)
                ring((0, s * 2.021, 0.587), 0.055, 0.013, brass, X, n=9, k=5)
                for a0 in [-0.081, 0.081]:
                    stick(
                        (a0, s * 1.852, 0.526), (0, s * 1.986, 0.661), 0.018, brass, n=7
                    )
            floor = inlay + [(-x, y) for x, y in reversed(inlay)]
            poly(floor, 0.177, 0.022, board("965434"))
            for y in [-0.789, 0.789]:
                box((0, y, 0.339), (0.859, 0.214, 0.044), board("e4a362"), 0.009)
                for x in [-0.332, 0.332]:
                    cyl((x, y, 0.36), 0.016, 0.011, brass, n=7)
            cyl((0, 0, 0.311), 0.026, 0.917, wood, X, n=9)
            if i == 3:
                for s in sides:
                    plate(
                        (s * 0.479, 0, 0.249),
                        0.387,
                        0.104,
                        0.028,
                        0.013,
                        brass,
                        rot=(P / 2, 0, P * 0.5 * s),
                    )
            for y, w in [(-1.449, 0.53), (0, 0.887), (1.449, 0.53)]:
                blocker((0, y, 0.211), (w, 0.958 if y else 1.928, 0.371))
            if i == 3:
                socket("Waterline", (0, 0, 0.158))
                socket("Row", (0, 0.789, 0.361))
                socket("Bow", (0, -2.022, 0.587))
    note(
        launch=dict(
            node="Canoe", anchor="Waterline", thwart="Row", lift=1.048, upright=True
        )
    )
