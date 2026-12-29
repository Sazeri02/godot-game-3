"""Street lighting at body scale. Each emitting lens has an independent switch."""

from streetscape import *

patina = "M23615b"
pool = "M24888b"
biscuit = "Lffdd8e"


def lamp_base(h, c=patina):
    lathe(
        O,
        [
            (0.239, 0),
            (0.246, 0.035),
            (0.246, 0.078),
            (0.214, 0.095),
            (0.193, 0.134),
            (0.151, 0.701),
            (0.179, 0.792),
            (0.176, 0.822),
            (0.134, 0.879),
            (0.104, 0.989),
            (0.088, 1.208),
            (0.071, h - 0.18),
            (0.108, h - 0.119),
            (0.103, h - 0.082),
            (0.152, h - 0.016),
            (0.153, h),
        ],
        c,
        16,
    )
    for a in range(8):
        stick(
            rad(a * P / 4, 0.192, 0.133),
            rad(a * P / 4, 0.153, 0.724),
            0.021,
            tone(c, 1.22),
            0.015,
            n=6,
        )
    for z, r in [(0.119, 0.209), (0.811, 0.179), (0.951, 0.122), (h - 0.168, 0.091)]:
        cyl((0, 0, z), r, 0.033, brass, n=16, b=0.005)
    for x in sides:
        for y in sides:
            cyl((0.149 * x, 0.149 * y, 0.089), 0.022, 0.025, iron, n=6)
    round_post((0, 0, h / 2), 0.106, h)
    round_post((0, 0, 0.404), 0.186, 0.808)


def lantern(p, key, c=patina, scale=1):
    with at(p, (0, 0, P / 6), scale):
        lathe(
            O,
            [
                (0.117, -0.041),
                (0.169, 0.016),
                (0.272, 0.047),
                (0.313, 0.092),
                (0.315, 0.138),
            ],
            c,
            n=6,
            flat=True,
        )
        lathe(O, [(0.323, 0.129), (0.324, 0.16), (0.309, 0.18)], brass, n=6, flat=True)
        with part(key, (0, 0, 0.453)):
            turned(
                O,
                [(0.293, 0.147), (0.307, 0.251), (0.371, 0.637), (0.371, 0.73)],
                biscuit,
                6,
                shade=lambda a, r, z, k: ["Lffb94e", "Lffdf92", "Lfff4bc", "Lffbf6a"][
                    k
                ],
            )
            bulb("Light" + key, (0, 0, 0.447), "ffd285", 1.84, 6.45)
        for i in range(6):
            u = i * T / 6
            stick(rad(u, 0.306, 0.149), rad(u, 0.388, 0.725), 0.026, c, 0.028, n=7)
            tube(
                [
                    rad(u, 0.318, 0.478),
                    rad(u + T / 12, 0.304, 0.642),
                    rad(u + T / 6, 0.318, 0.478),
                ],
                0.011,
                brass,
                n=6,
            )
        lathe(
            O,
            [
                (0.397, 0.718),
                (0.411, 0.736),
                (0.418, 0.776),
                (0.454, 0.806),
                (0.451, 0.843),
                (0.306, 0.889),
                (0.197, 0.957),
                (0.103, 1.079),
                (0.099, 1.116),
            ],
            c,
            6,
            flat=True,
        )
        lathe(O, [(0.416, 0.758), (0.43, 0.766), (0.426, 0.784)], brass, 6, flat=True)
        for j in range(6):
            a = j * T / 6
            tube(
                [
                    rad(a, 0.458, 0.835),
                    rad(a, 0.307, 0.893),
                    rad(a, 0.195, 0.96),
                    rad(a, 0.091, 1.11),
                ],
                0.012,
                tone(c, 1.26),
                6,
            )
        lathe(
            O,
            [
                (0.113, 1.093),
                (0.094, 1.129),
                (0.064, 1.153),
                (0.084, 1.206),
                (0.072, 1.251),
                (0.012, 1.314),
            ],
            brass,
            12,
        )
        round_post((0, 0, 0.529), 0.317, 1.044)


def copper_lantern():
    edit(
        "Based the fluted standard on a turned casting with a brass collar. Six separate glazing bars and small pointed arches surround warm opal glass. Folded seams meet under a brass finial."
    )
    lamp_base(3.006)
    lantern((0, 0, 3.003), "Glow")
    for s in sides:
        ring((s * 0.141, 0, 4.183), 0.065, 0.012, brass, n=12, k=6)
        socket("EyeL" if s < 0 else "EyeR", (s * 0.141, 0, 4.183))
    cyl((0, 0, 2.703), 0.029, 0.754, patina, X, n=10, b=0.003)
    for s in sides:
        ell((s * 0.374, 0, 2.703), 0.056, brass, n=10, m=6)
        curl(
            [
                (s * 0.061, 0, 2.448),
                (s * 0.087, 0, 2.634),
                (s * 0.18, 0, 2.711),
                (s * 0.321, 0, 2.703),
            ],
            0.021,
            patina,
            k=7,
            n=7,
        )


def twin_scrolls():
    edit(
        "Replaced the straight V-shaped fork with two cast scroll brackets carrying a pair of smaller lanterns. A turned spear finishes the centre column. The warm bulbs have separate light mounts."
    )
    c = "M263f4b"
    lamp_base(3.727, c)
    lathe(
        (0, 0, 3.721),
        [
            (0.104, 0),
            (0.091, 0.062),
            (0.043, 0.109),
            (0.087, 0.212),
            (0.062, 0.288),
            (0.012, 0.384),
        ],
        brass,
        12,
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            path = bez(
                [
                    (0.05, 0, 3.037),
                    (0.495, 0, 3.422),
                    (1.022, 0, 3.012),
                    (1.022, 0, 3.751),
                ],
                17,
            )
            tube(path, 0.057, c, 9)
            curl(
                [
                    (0.061, 0, 2.694),
                    (0.348, 0, 3.074),
                    (0.906, 0, 2.844),
                    (0.994, 0, 3.472),
                ],
                0.034,
                c,
                13,
                7,
            )
            tube(
                [
                    (0.52 + 0.24 * cos(a * 0.34), 0, 3.431 + 0.177 * sin(a * 0.34))
                    for a in range(-6, 7)
                ],
                0.031,
                "M475861",
                7,
            )
            for x in [0.078, 0.94]:
                cyl((x, 0, 3.244 if x > 0.6 else 3.077), 0.04, 0.125, brass, Y, n=10)
            cyl((1.022, 0, 3.71), 0.135, 0.091, c, n=12)
        lantern((s * 1.022, 0, 3.751), "Left" if s < 0 else "Right", c, 0.877)


def base_shoe(h, r=0.095, c="M667a8c", dye=gun):
    cyl((0, 0, h / 2), r * 1.48, h, c, Z, 0.008, 14, r)
    lathe(
        O,
        [
            (0.216, 0),
            (0.214, 0.036),
            (0.18, 0.074),
            (0.166, 0.081),
            (0.161, 0.273),
            (0.172, 0.281),
            (0.174, 0.322),
            (0.147, 0.357),
        ],
        dye,
        n=12,
    )
    for x in sides:
        for y in sides:
            cyl((x * 0.125, y * 0.125, 0.06), 0.026, 0.058, iron, n=6, b=0.003)
    round_post((0, 0, h / 2), r * 1.28, h)


def street_led():
    edit(
        "Bent a tubular arm over the lane. The two part aluminium casting has an access joint, cooling ribs, a recessed emitter grid and a focused pool of light. The height leaves room under the lens for the cake."
    )
    c = "M8b9eaa"
    base_shoe(5.161, 0.082, c)
    a = bez([(0, 0, 5.031), (0, 0, 5.577), (0.541, 0, 5.841), (1.589, 0, 5.903)], 12)
    tube(a, 0.08, c, n=12)
    cyl((0, 0, 4.932), 0.102, 0.231, gun, n=14, b=0.011)
    cyl((0, 0, 1.628), 0.152, 0.138, gold, n=12, b=0.008)
    for j in (0, 1):
        disk((0, -0.105, 4.876 + 0.115 * j), 0.026, 0.027, steel, n=6)
    cyl((1.535, 0, 5.896), 0.109, 0.291, iron, X, n=14)
    with at((2.19, 0, 5.899), (0, -0.041, 0)):
        press(
            O,
            [
                (-0.114, 1.089, 0.417, 0.139),
                (-0.058, 1.239, 0.536, 0.164),
                (0.016, 1.271, 0.533, 0.211),
                (0.092, 1.124, 0.469, 0.196),
                (0.146, 0.856, 0.341, 0.122, 0, -0.113),
            ],
            "M74899b",
            n=4,
        )
        press(
            O,
            [(-0.137, 1.079, 0.387, 0.117), (-0.101, 1.151, 0.463, 0.134)],
            "M303e4d",
            n=4,
        )
        for j in range(6):
            x = -0.388 + j * 0.111
            box((x, 0, 0.137), (0.042, 0.398, 0.072), gun, 0.012)
        with part("Panel", (0, 0, -0.15)):
            for x in row(4, 0.185):
                for y in sides:
                    flat_panel(
                        (0.108 + x, 0.08 * y, -0.146),
                        0.165,
                        0.139,
                        0.029,
                        0.036,
                        "Lffedc3",
                        Z,
                        n=2,
                    )
            bulb("Beam", (0.131, 0, -0.181), "ffedd5", 7.6, 11.3, (0.27, 0, -5.905), 45)
        flat_panel((-0.372, 0, -0.14), 0.236, 0.271, 0.042, 0.049, steel, Z)
        blocker(O, (1.203, 0.501, 0.234))


def quay_bell():
    edit(
        "Bent a blue enamel crook around a suspended red bell. A gold return brace, fluted socket, white inner reflector and domed frosted lamp face the towpath."
    )
    c = "M227781"
    lamp_base(4.203, c)
    tube(
        [
            (0.74 - 0.74 * cos(j * P / 25), 0, 4.157 + 0.74 * sin(j * P / 25))
            for j in range(26)
        ],
        0.072,
        c,
        n=12,
    )
    curl(
        [(0.049, 0, 3.812), (0.354, 0, 4.58), (0.91, 0, 4.46), (1.422, 0, 4.34)],
        0.038,
        brass,
        16,
        9,
    )
    for z in (3.773, 3.901):
        cyl((0, 0, z), 0.104, 0.061, brass, n=14)
    with at((1.48, 0, 4.127)):
        lathe(
            O,
            [
                (0.114, -0.18),
                (0.143, -0.131),
                (0.139, -0.032),
                (0.107, 0.015),
                (0.095, 0.121),
            ],
            c,
            n=16,
        )
        lathe(
            O,
            [
                (0.533, -0.479),
                (0.55, -0.458),
                (0.55, -0.431),
                (0.439, -0.419),
                (0.334, -0.376),
                (0.222, -0.278),
                (0.192, -0.16),
                (0.168, -0.129),
                (0.114, -0.119),
            ],
            "Jd44938",
            n=24,
            cap=False,
        )
        lathe(
            O,
            [
                (0.133, -0.161),
                (0.16, -0.202),
                (0.202, -0.292),
                (0.302, -0.386),
                (0.421, -0.442),
                (0.533, -0.479),
            ],
            "Jffe3b0",
            n=24,
            cap=False,
        )
        ring((0, 0, -0.461), 0.54, 0.017, brass, n=24, k=6)
        with part("Globe", (0, 0, -0.398)):
            ell((0, 0, -0.369), (0.245, 0.245, 0.231), "Lffdd9b", n=16, m=9)
            bulb("Down", (0, 0, -0.516), "ffcf8b", 3.4, 7.25, (0, 0, -4.1), 59)
        round_post((0, 0, -0.384), 0.426, 0.229)


def hood(p, r, depth, c, angle=0.26, n=12):
    with at(p):
        path = []
        for v in (0, 1):
            path.append(
                [
                    (
                        (r + 0.012 * v) * cos(a),
                        -v * depth * (0.78 + 0.22 * sin(a)),
                        (r + 0.012 * v) * sin(a),
                    )
                    for a in [-angle + (P + angle * 2) * k / n for k in range(n + 1)]
                ]
            )
        surface(path, c, back="222232", thickness=0.008)


signals = [("Red", "Xff3839"), ("Amber", "Yffae23"), ("Green", "Z42e197")]


def traffic_case(p, k, c, heading=0, scale=1, unit=""):
    with at(p, (0, 0, heading), scale):
        flat_panel(O, 0.578, 1.567, 0.238, 0.106, c, n=4)
        flat_panel((0, -0.119, 0), 0.549, 1.549, 0.058, 0.085, "303242", n=4)
        blocker(O, (0.55, 0.329, 1.568))
        for j, (light, color) in enumerate(signals):
            z = 0.49 * (1 - j)
            disk((0, -0.152, z), 0.222, 0.073, iron, b=0.011, n=16)
            hood((0, -0.174, z), 0.217, 0.234, c, angle=0.16)
            with part(k + light, (0, -0.192, z)):
                ell((0, -0.186, z), (0.182, 0.043, 0.182), color, n=16, m=8)
                bulb(
                    k + "Light" + light,
                    (0, -0.233, z),
                    color,
                    0.54,
                    2.68,
                    (0, -2.23, z),
                    33,
                    unit + light,
                )
            for side in sides:
                cyl(
                    (side * 0.263, -0.13, z + 0.011),
                    0.033,
                    0.142,
                    brass,
                    Z,
                    n=8,
                    b=0.003,
                )
            box((0, 0.115, z), (0.436, 0.021, 0.36), tone(c, 0.92), 0.007)
        for z in [-0.752, 0.752]:
            for x in (-0.166, 0.166):
                disk((x, -0.15, z), 0.019, 0.021, steel, n=6, b=0.002)


def pedestrian_box(p, heading):
    with at(p, (0, 0, heading)):
        flat_panel(O, 0.531, 0.937, 0.254, 0.067, "Mdb9a32")
        flat_panel((0, -0.127, 0), 0.486, 0.866, 0.043, 0.044, "242637")
        blocker(O, (0.505, 0.269, 0.904))
        for j, k in enumerate(["Wait", "Cross"]):
            with at((0, -0.15, 0.212 - j * 0.428)):
                disk(O, 0.201, 0.024, ink, n=18)
                hood(O, 0.211, 0.168, iron)
                with part(k, O):
                    c = "Xff413b" if not j else "Z40dc80"
                    disk((0.023 * j, -0.018, 0.103), 0.036, 0.018, c, n=9, b=0)
                    tube(
                        [(0.02 * j, -0.024, 0.047), (-0.015 * j, -0.024, -0.016)],
                        0.03,
                        c,
                        8,
                    )
                    for s in sides:
                        v = s * 0.082 * j
                        tube(
                            [
                                (0, -0.021, -0.017),
                                (v * 0.51 + 0.026 * s, -0.021, -0.061),
                                (
                                    v + 0.024 * s,
                                    -0.021,
                                    -0.131 + j * 0.053 * (s + 1) * 0.5,
                                ),
                            ],
                            0.016,
                            c,
                            7,
                        )
                        tube(
                            [
                                (0.006 * j, -0.021, 0.04),
                                (s * 0.065, -0.021, 0.019 + 0.008 * s * j),
                                (
                                    s * 0.072 + v * 0.4,
                                    -0.021,
                                    -0.035 + j * 0.051 * (1 + s) * 0.5,
                                ),
                            ],
                            0.013,
                            c,
                            7,
                        )
                    bulb(k + "Light", (0, -0.072, 0), c, 0.254, 1.78, (0, -1, 0), 36, k)


def crosswalk():
    edit(
        "Set a hood over each traffic lens, added a walk and wait pair on the perpendicular crossing and put a push button and walking direction within reach on the pole. The two approaches have their own light channels."
    )
    base_shoe(4.024, 0.082, "M385058")
    for dz in (3.201, 3.917):
        cyl((0, 0, dz), 0.115, 0.081, gun, n=12)
        stick((0, -0.03, dz), (0, -0.252, dz), 0.033, gun)
    traffic_case((0, -0.334, 3.53), "Main", "M445764")
    for z in (2.468, 2.93):
        cyl((0, 0, z), 0.121, 0.074, gun, n=12)
        cyl((0.156, 0, z), 0.036, 0.22, gun, X, n=9)
    pedestrian_box((0.336, 0, 2.695), P / 2)
    with at((0.147, 0, 1.158), (0, 0, P / 2)):
        flat_panel(O, 0.234, 0.382, 0.145, 0.035, "Mdfa52d")
        disk((0, -0.069, -0.051), 0.085, 0.041, iron, n=14)
        disk((0, -0.095, -0.051), 0.058, 0.027, lemon, n=14, b=0.008)
        poly(
            [
                (-0.075, 0.071),
                (0.028, 0.071),
                (0.028, 0.041),
                (0.084, 0.093),
                (0.028, 0.136),
                (0.028, 0.113),
                (-0.075, 0.113),
            ],
            0.074,
            0.011,
            ink,
            F,
        )
        socket("Button", (0, -0.114, -0.051))
    note(
        states={
            "Stop": ["Red", "Cross"],
            "Wait": ["Amber", "Wait"],
            "Go": ["Green", "Wait"],
            "Hold": ["Red", "Wait"],
        }
    )


def overpass_signals():
    edit(
        "Suspended two hooded signal cases at staggered stations along a sagging messenger, each facing incoming traffic. Pinned cable clamps and two hangers keep each housing upright. The open centre has a measured truck clearance."
    )
    for s in sides:
        with at((4.933 * s, 0, 0)):
            base_shoe(7.161, 0.114, gun, iron)
            for z in (6.38, 6.96):
                cyl((0, 0, z), 0.154, 0.144, iron, n=14)
                cyl((-s * 0.147, 0, z), 0.047, 0.174, steel, X, n=10)
            ell((0, 0, 7.151), (0.137, 0.137, 0.061), gun, n=12, m=5)

    def height(x):
        return 6.96 - 0.458 * (1 - (x / 4.933) ** 2)

    tube([(x, 0, height(x)) for x in row(43, 9.866 / 42)], 0.032, rubber, 7)
    stick((-4.88, 0, 6.38), (4.88, 0, 6.38), 0.018, gun, n=7)
    for s in sides:
        k = "Near" if s > 0 else "Far"
        x = 1.781 * s
        traffic_case((x, 0, 5.432), k, "Me1982e", 0 if s > 0 else P, 1.027)
        for t in sides:
            u = x + t * 0.164
            z = height(u)
            box((u, 0, z), (0.127, 0.089, 0.101), iron, 0.007)
            box((u, 0, 6.384), (0.091, 0.075, 0.085), gun, 0.008)
            stick((u, 0, 6.218), (u, 0, z), 0.023, steel)
            disk((u, -0.041, z), 0.022, 0.035, steel, n=6, b=0)
        curl(
            [
                (x + 0.052, 0, 6.188),
                (x + 0.414, 0, 6.189),
                (x + 0.461, 0.019, 6.441),
                (x + 0.241, 0, 6.537),
            ],
            0.021,
            rubber,
            k=9,
            n=7,
        )
    socket("Passage")
    note(
        states={"Stop": ["Red"], "Wait": ["Amber"], "Go": ["Green"]},
        opening=[9.31, 4.57],
    )


def dock_lights():
    edit(
        "Mounted four glazed floodlights on one aimable carrier. Vent fins and tapered rear castings face away from the quay. A forked trunnion gives the bank a 63 degree vertical adjustment and carries the light with it."
    )
    base_shoe(6.21, 0.137, steel, "M3b5264")
    lathe(
        O,
        [
            (0.312, 0.008),
            (0.311, 0.084),
            (0.246, 0.146),
            (0.225, 0.686),
            (0.212, 0.704),
        ],
        "M3b5264",
        12,
    )
    cyl((0, 0, 0.607), 0.239, 0.103, orange, n=12)
    for x in sides:
        for y in sides:
            cyl((x * 0.192, y * 0.192, 0.112), 0.031, 0.061, steel, n=6)
    lathe((0, 0, 6.126), [(0.121, 0), (0.222, 0.098), (0.205, 0.17)], gun, 12)
    for s in sides:
        with at(scale=(s, 1, 1)):
            tube(
                [
                    (0, 0, 6.261),
                    (0.784, 0, 6.261),
                    (0.933, 0, 6.372),
                    (0.933, 0, 7.082),
                ],
                0.064,
                gun,
                10,
            )
            cyl((0.951, 0, 7.082), 0.137, 0.172, gun, X, n=14)
            cyl((1.046, 0, 7.082), 0.071, 0.076, brass, X, n=6)
    p = (0, 0, 7.082)
    with part("Tilt", p), at(p):
        cyl(O, 0.079, 1.719, steel, X, n=12)
        for s in sides:
            box((s * 0.226, 0.062, 0), (0.096, 0.128, 1.073), iron, 0.008)
            for t in sides:
                with at((s * 0.404, 0, t * 0.331)):
                    press(
                        O,
                        [
                            (-0.188, 0.476, 0.31, 0.072),
                            (-0.153, 0.531, 0.402, 0.076),
                            (0.041, 0.751, 0.548, 0.062),
                            (0.088, 0.757, 0.552, 0.061),
                        ],
                        "M294457",
                        axes(F),
                        n=3,
                    )
                    for j in row(5, 0.105):
                        box((j, 0.172, 0), (0.057, 0.119, 0.37), gun, 0.008)
                    flat_panel((0, -0.088, 0), 0.723, 0.518, 0.038, 0.051, steel, n=3)
                    flat_panel(
                        (0, -0.112, 0), 0.666, 0.459, 0.021, 0.039, "Lffecc2", n=3
                    )
                    for x in row(4, 0.141):
                        box((x, -0.119, 0), (0.022, 0.017, 0.464), steel, 0.005)
                    box((0, -0.136, 0.26), (0.742, 0.165, 0.033), gun, 0.007)
        bulb("Beam", (0, -0.236, 0), "fff1cd", 11, 18, (0, -5.73, -0.391), 36)
        blocker(O, (1.565, 0.334, 1.217))
    motion("Tilt", "x", [0, 63])
    note(clearance=["Tilt"], display_pose={"Tilt": 39})


def amber_bollard():
    edit(
        "Drew a demountable hazard beacon with a heavy rubber foot, orange jacket, reflective chevrons and a ribbed amber lens. Four guards rise into a carrying hoop."
    )
    lathe(
        O,
        [(0.248, 0), (0.266, 0.021), (0.254, 0.074), (0.213, 0.097), (0.205, 0.124)],
        rubber,
        16,
    )
    lathe(
        O,
        [
            (0.208, 0.088),
            (0.227, 0.119),
            (0.201, 0.291),
            (0.189, 0.364),
            (0.199, 0.391),
        ],
        "e97429",
        18,
    )
    for j in range(16):
        surface(
            [
                [
                    rad(
                        T * (j + t / 4) / 16 + 0.28 * k / 3,
                        0.227 - 0.012 * k / 3,
                        0.163 + 0.030 * k,
                    )
                    for t in range(5)
                ]
                for k in range(4)
            ],
            ivory if j % 2 else "eb6024",
        )
    lathe(O, [(0.19, 0.376), (0.218, 0.405), (0.217, 0.439), (0.171, 0.448)], iron, 16)
    with part("Beacon", (0, 0, 0.634)):
        turned(
            O,
            [(0.165, 0.441)]
            + [
                (0.162 + (0.01 if j % 2 == 0 else 0), 0.456 + j * 0.047)
                for j in range(9)
            ]
            + [(0.145, 0.853)],
            "Lffbb3a",
            16,
            shade=lambda a, r, z, k: "Lffc943" if k % 2 == 0 else "Lff972a",
        )
        bulb("Light", (0, 0, 0.626), "ff982d", 0.75, 2.75)
    for j in range(4):
        a = (j + 0.5) * P / 2
        stick(rad(a, 0.181, 0.434), rad(a, 0.18, 0.867), 0.019, iron, n=7)
    lathe(O, [(0.183, 0.826), (0.204, 0.847), (0.201, 0.877), (0.067, 0.909)], gun, 16)
    arc((0, 0, 0.886), 0.117, 0.021, iron, n=11, k=7)
    round_post((0, 0, 0.45), 0.211, 0.90)


def path_mushroom():
    edit(
        "Used the bell shape of a snowdrop for a garden path light. A folded green hood shades two angled brass louvres and a warm glass core. A small access cover sits behind the stem."
    )
    lathe(
        O,
        [
            (0.15, 0),
            (0.15, 0.041),
            (0.12, 0.052),
            (0.112, 0.176),
            (0.093, 0.199),
            (0.079, 0.676),
            (0.106, 0.71),
        ],
        patina,
        14,
    )
    cyl((0, 0, 0.175), 0.119, 0.046, brass, n=14)
    box((0, 0.085, 0.411), (0.087, 0.027, 0.239), "M39494c", 0.01)
    for z in [0.331, 0.497]:
        disk((0, 0.096, z), 0.016, 0.016, brass, n=6, b=0)
    with part("Opal", (0, 0, 0.783)):
        lathe(
            O,
            [(0.124, 0.657), (0.16, 0.705), (0.163, 0.882), (0.136, 0.916)],
            "Lffe9a7",
            16,
        )
        bulb("Light", (0, 0, 0.767), "ffd697", 0.73, 2.81)
    for z in [0.652, 0.762]:
        lathe(
            (0, 0, z),
            [(0.134, 0), (0.219, -0.014), (0.217, 0.01), (0.153, 0.034)],
            "Mc28336",
            16,
            closed=True,
            cap=False,
        )
    turned(
        O,
        [
            (0.315, 0.82),
            (0.346, 0.841),
            (0.347, 0.857),
            (0.219, 0.91),
            (0.113, 0.996),
            (0.042, 1.081),
        ],
        pool,
        n=30,
        warp=lambda a, r, z, k: rad(
            a, r * (1 + 0.035 * cos(a * 10)), z + r * 0.045 * (k < 3) * cos(a * 10)
        ),
    )
    ell((0, 0, 1.064), (0.079, 0.079, 0.061), brass, n=12, m=7)
    round_post((0, 0, 0.326), 0.103, 0.652)
    round_post((0, 0, 0.83), 0.251, 0.333)


def festoon():
    edit(
        "Strung coloured pear bulbs on a slack, dark cable with tapered collars and brass end clips. Warm and cool glass alternate with off-white bulbs. The end eyes set an eight metre spacing for repeated spans."
    )

    def path(x):
        return (x, 0, -0.851 * (1 - (x / 4) ** 2))

    tube([path(x) for x in row(41, 0.2)], 0.018, "R29313b", n=7)
    for s, k in zip(sides, ["Left", "Right"]):
        ring((s * 4, 0, 0), 0.064, 0.016, brass, axis=Y, n=12, k=6)
        stick((3.922 * s, 0, -0.034), (3.822 * s, 0, -0.079), 0.035, gun, n=9)
        socket(k, (4 * s, 0, 0))
    colors = ["Lffd07c", "Le86745", "Lffe7ab", "L80cfb0", "Lffdf88", "Lff8f82"]
    for j, x in enumerate(row(15, 0.514)):
        c = colors[j % len(colors)]
        with at(path(x), (0, 0.068 * sin(0.91 * j), 0)):
            lathe(
                O,
                [
                    (0.042, -0.166),
                    (0.061, -0.142),
                    (0.055, -0.093),
                    (0.024, -0.08),
                    (0.017, 0.015),
                ],
                "R29383b",
                9,
            )
            cyl((0, 0, -0.147), 0.057, 0.027, brass, n=9, b=0.003)
            with part("Glass_%02d" % j, (0, 0, -0.163)):
                lathe(
                    O,
                    [
                        (0.021, -0.337),
                        (0.061, -0.308),
                        (0.079, -0.26),
                        (0.072, -0.229),
                        (0.043, -0.176),
                        (0.039, -0.147),
                    ],
                    c,
                    10,
                )
                bulb("Lamp_%02d" % j, (0, 0, -0.28), c, 0.233, 1.97)
    note(span=["Left", "Right"])
