"""Rosehill and the orchard fair, between the dairy and the sunflower fields."""

from sights13 import *
from civic import bell_house, civic_bell
from jubilee import posy, ribbons

salmon = "d96355"
azulejo = "2d6978"
ivorywood = board("fff3cd")
silk = "Ff7978b"


def rose_window(r):
    with at((0, -0.106, 0), scale=r):
        disk(O, 1, 0.11, midnight, n=40, b=0.036)
        ring((0, -0.043, 0), 1.027, 0.101, gesso, F, n=36, k=7)
        ring((0, -0.146, 0), 0.879, 0.046, "f0bf71", F, n=32, k=6)
        for i in range(12):
            with at(rot=(0, i * P / 6, 0)):
                c = ["66c4c1", "ee8964", "de5363", "77a6d9"][i % 4]
                ellipse = [
                    (0.139 * cos(a), 0.535 + 0.295 * sin(a))
                    for a in (j * T / 12 for j in range(12))
                ]
                poly(ellipse, 0.079, 0.069, gloss(c), F)
                tube(
                    [(x, -0.142, z) for x, z in ellipse],
                    0.015,
                    "f4ce91",
                    n=5,
                    loop=True,
                )
        disk((0, -0.129, 0), 0.222, 0.073, "fbc056", n=16)
        ring((0, -0.171, 0), 0.182, 0.041, gilt, F, n=20, k=6)
        star((0, -0.19, 0), 0.124, cream, depth=0.043, points=8)


def chapel():
    edit(
        "Opened the nave from the carpeted steps to the sanctuary. Set a twelve-petal rose window into the front gable, glazed the six side lancets and hung a bronze bell beside the nave. Both oak doors move from one hinge control."
    )
    w = 7.616
    d = 13.84
    base0 = 0.571
    h = 5.114
    plinth(w, d, base0, "a58679")
    c = "ffe7bd"

    def lights():
        fanlight(1.502, 3.264, 0.771, ivorywood, "32768c")
        for x in [-0.349, 0.349]:
            with at((x, -0.147, 2.144)):
                poly(
                    [(0, -0.331), (0.236, 0), (0, 0.331), (-0.236, 0)],
                    0,
                    0.045,
                    "eaa655",
                    F,
                )
                disk((0, -0.026, 0), 0.098, 0.046, "d8455e", n=10)
        arc((0, -0.114, 2.496), 0.87, 0.087, corbel, 0, P, F, 18, 6)

    bays = [opening(x, 1.502, 1.03, 3.264, lights) for x in [-4.416, 0.0, 4.416]]
    oak0 = board("8b4336")
    level(
        w,
        d,
        base0,
        h,
        c,
        [
            [
                swing_pair(
                    0,
                    2.624,
                    0,
                    3.139,
                    oak0,
                    ivorywood,
                    "Doors",
                    "Entry",
                    False,
                    kind="walk",
                )
            ],
            bays,
            [opening(0, 1.502, 1.03, 3.264, lights)],
            bays,
        ],
        sockle="c88f75",
        cornice="f4c599",
    )
    base_box(w + 0.19, d + 0.157, base0)
    for s in sides:
        base_box(0.296, d, h, base0, s * w * 0.5)
        base_box(2.56, 0.216, h, base0, s * 2.592, -d * 0.5)
    base_box(w, 0.24, h, base0, 0, d * 0.5)
    with at((0, -d * 0.5, base0)):
        with at((0, -0.085, 3.311)):
            fanlight(2.399, 0.934, 0.911, "f1c794", midnight, 0.066, 4)
            for j in [-2, -1, 0, 1, 2]:
                disk(
                    (0.4 * j, -0.088, 0.261),
                    0.108,
                    0.065,
                    ["70b2ce", "d65a5a"][j % 2],
                    n=12,
                )
        # Wedding runner starts on the last tread, below the door swing.
        for j in range(4):
            width = 4.088 + 0.31 * j
            height = base0 - 0.14275 * j
            y = -0.381 - 0.507 * j
            box(
                (0, y, -base0 + height * 0.5),
                (width, 0.768 if j == 0 else 0.565, height),
                stain(sillstone),
                0.017,
            )
            box(
                (0, y, height - base0 + 0.008),
                (1.762, 0.741 if j == 0 else 0.578, 0.017),
                "Faa2a43",
                0.003,
            )
            for s in sides:
                box(
                    (s * 0.75, y, height - base0 + 0.017),
                    (0.046, 0.758 if j == 0 else 0.558, 0.007),
                    sand,
                    0,
                )
            base_box(width, 0.522, height, -base0, 0, y)
        for s in sides:
            with at((s * 2.369, -0.244, 0)):
                arc_post(O, 0.186, 1.201, corbel)
                posy((0, -0.011, 1.29), (0, -0.828, 0.536), 0.444, 3)
                ribbons((0, -0.239, 1.14), None, 0.688)
            lantern_bracket((s * 1.889, -0.109, 2.88), 1.097)
    # Face each pier with split plinth blocks.
    for side in sides:
        for y in [-6.76, -2.231, 2.198, 6.734]:
            with at((side * w * 0.5, y, 0)):
                for z, width, depth, ht, t in [
                    (0, 0.856, 0.78, 0.952, "bd876c"),
                    (0.92, 0.873, 0.788, 0.21, gesso),
                    (1.1, 0.637, 0.521, 2.946, "e4b487"),
                    (4.016, 0.687, 0.556, 0.231, corbel),
                    (4.214, 0.453, 0.456, 1.401, "dba57e"),
                ]:
                    box((0, 0, z + ht * 0.5), (width, depth, ht), t, 0.021)
        for j in range(6):
            with at((side * 2.051, -3.837 + j * 1.236, base0)):
                box((0, 0, 0.453), (2.253, 0.482, 0.128), biscuit, 0.046)
                box(
                    (0, -0.194, 0.671),
                    (2.239, 0.148, 0.677),
                    umberbeam,
                    0.032,
                    (-0.116, 0, 0),
                )
                for t in sides:
                    box((t * 1.073, 0, 0.338), (0.178, 0.649, 0.677), pitchpine, 0.034)
    box((0, 0, base0 + 0.016), (1.752, 13.591, 0.029), "F932f43", 0.004)
    socket("Aisle", (0, -5.412, base0 + 0.031))
    box((0, 5.439, base0 + 0.121), (6.817, 2.934, 0.243), corbel, 0.034)
    box((0, 5.413, base0 + 0.879), (2.315, 0.819, 1.289), oldwhite, 0.028)
    box((0, 5.413, base0 + 1.535), (2.676, 0.99, 0.173), biscuit, 0.02)

    def rose(t):
        with at((0, 0, 1.222)):
            rose_window(0.986 if t < 0 else 0.912)

    gable(w, d, base0 + h, 3.454, c, "b8463c", ends=rose, over=0.636)
    # An offset square bell tower leaves the fanlight readable.
    with at((-4.792, 2.587, 0)):
        box((0, 0, 5.311), (3.111, 3.104, 10.586), wheat, 0.042)
        collider((0, 0, 5.318), (3.182, 3.182, 10.64))
        for z, ht, r, col in [
            (0, 1.174, 3.311, "bb886a"),
            (1.156, 0.169, 3.412, sillstone),
            (6.664, 0.23, 3.308, ivory),
            (10.181, 0.23, 3.317, sillstone),
        ]:
            box((0, 0, z + ht * 0.5), (r, r, ht), col, 0.037)
        for j, length in four_sides(3.128, 3.128):
            clock13(
                (0, -0.041, 8.601),
                1.146,
                patina,
                porcelain,
                "Tower" if j == 0 else None,
            )
            if j in [2, 3]:
                with at((0, 0.033, 2.245)):
                    fanlight(1.277, 2.74, 0.669, ivorywood)
        bell_house((0, 0, 10.212), 1.129, gesso, "ae473d")
        bell_bushings((0, 0, 10.212 + 2.526 * 1.129), 1.129)
        box((0, 0, 16.423), (0.133, 0.133, 1.285), brass, 0.013)
        box((0, 0, 16.604), (0.85, 0.166, 0.135), gilt, 0.019)
    animate("Bell", 0.57, wave=26)
    animate("Doors_A", 0.041, start=-47.5, wave=47.5, phase=-0.25)


def wedding_feast():
    edit(
        "Set the cake on a rotating plinth under a scalloped silk marquee. Hand-looped the bulbs, laid two dining tables and left a front stair and open dance floor so visitors can approach from the orchard."
    )
    r = 5.274
    n = 12
    half = T / n / 2
    rim0 = r * cos(half)
    # A twelve-sided oak deck with a gilded perimeter.
    cyl((0, 0, 0.167), r, 0.334, umberbeam, n=n, b=0.042)
    cyl((0, 0, 0.348), r + 0.063, 0.124, biscuit, n=n, b=0.021)
    cyl((0, 0, 0.269), r + 0.083, 0.064, brass, n=n, b=0.01)
    cyl((0, 0, 0.416), 2.657, 0.022, "c57e4f", n=24, b=0.006)
    ring((0, 0, 0.421), 2.554, 0.024, cream, Z, n=36, k=5)
    for j in range(3):
        h = 0.407 - j * 0.135
        box(
            (0, -rim0 - 0.127 - j * 0.341, h * 0.5),
            (2.924 + 0.154 * j, 0.47, h),
            biscuit,
            0.024,
        )
    socket("Entry", (0, -6.682, 0))
    socket("Dance", (0, -0.739, 0.427))
    base_box(7.416, 7.416, 0.409)
    base_box(3.038, 1.26, 0.398, 0, 0, -5.349)
    peak = 7.156
    low = 4.449

    def cloth(a, t):
        rad = 0.17 + t * (r + 0.215 - 0.17)
        return (cos(a) * rad, sin(a) * rad, peak - (peak - low) * t**0.687)

    for j in range(n):
        a = -P / 2 + j * T / n
        key = j % 3
        # Shallow curved fabric facets with a separate drop valance.
        rows = [
            [cloth(a + half * (i / 4 - 1), t) for i in range(9)]
            for t in [0.0, 0.06, 0.19, 0.401, 0.643, 0.831, 1]
        ]
        col = ["Fef8d88", "Fffead3", "Ff9ad9d"][key]
        surface(rows, col, reverse=True, back=tone(col, 0.84), thickness=0.039)
        scallop = [
            (x, y, z - 0.273 - 0.277 * sin(i * P / 8))
            for i, (x, y, z) in enumerate(rows[-1])
        ]
        surface([scallop, rows[-1]], col, back=tone(col, 0.89), thickness=0.034)
        tube(scallop, 0.047, ivorywood, n=6)
        tube(
            [(line[0][0], line[0][1], line[0][2] + 0.022) for line in rows],
            0.054,
            gesso,
            n=6,
        )
        with at(rot=(0, 0, a + P / 2)):
            x = r * sin(half)
            arc_post((x, -rim0, 0.402), 0.118, low - 0.411, ivorywood, brass)
            post_box((x, -rim0, 0.4), 0.148, low - 0.4)
            beam(
                (x, -rim0, low - 0.051), (-x, -rim0, low - 0.051), 0.17, oldwhite, 0.013
            )
            beam((x, -rim0, 3.583), (x - 0.692, -rim0, 4.352), 0.116, ivorywood, 0.01)
            beam((-x, -rim0, 3.583), (-x + 0.692, -rim0, 4.352), 0.116, ivorywood, 0.01)
            if j not in [0, 5, 7]:
                with at((0, -rim0, 0.401)):
                    garden_rail(2 * x, 0.94, ivorywood, "cross")
                base_box(2 * x, 0.136, 0.997, 0.4, 0, -rim0)
            cord = [
                (
                    x * cos(i * P / 10),
                    -rim0 - 0.046,
                    3.909 - 0.58 * sin(i * P / 10) ** 2,
                )
                for i in range(11)
            ]
            tube(cord, 0.028, silk, n=6)
            for v in cord[1:-1:2]:
                ell(v, 0.088, lamp, n=7, m=4)
            if j in [0, 11]:
                posy((x, -rim0 - 0.169, 3.826), F, 0.495, 3)
                ribbons((x, -rim0 - 0.139, 3.439), None, 0.813, tail=0.883)
        beam(radial(a - half, r, 4.411), (0, 0, peak - 0.018), 0.116, ivorywood, 0.008)
    for s in sides:
        with at((s * 3.517, -0.171, 0.411), rot=(0, 0, -s * 0.037)):
            box((0, 0, 0.786), (1.184, 3.884, 0.163), oldwhite, 0.046)
            for t in sides:
                box((0, 1.58 * t, 0.383), (0.94, 0.17, 0.766), umberbeam, 0.023)
            for j in range(4):
                y = (j - 1.5) * 0.902
                cyl((0, y, 0.895), 0.312, 0.062, porcelain, n=16, b=0.025)
                box((0.387 * s, y, 0.901), (0.146, 0.401, 0.066), silk, 0.015)
                with at((-s * 0.34, y + 0.302, 0.865)):
                    cyl((0, 0, 0.127), 0.043, 0.254, brass, n=8)
                    ell((0, 0, 0.26), (0.091, 0.091, 0.118), glass, n=9)
            base_box(1.186, 3.883, 0.902)
    with at((0, 1.996, 0.427)):
        turned(
            O,
            [
                (0.811, 0),
                (0.847, 0.085),
                (0.791, 0.171),
                (0.399, 0.264),
                (0.257, 0.511),
                (0.334, 0.711),
                (0.783, 0.887),
                (0.941, 0.898),
                (0.963, 0.968),
                (0.799, 0.982),
            ],
            oldwhite,
            n=24,
        )
        ring((0, 0, 0.166), 0.762, 0.049, brass, n=24, k=6)
        with part("Platter", O):
            cyl((0, 0, 1.054), 1.037, 0.121, "fcbbc1", n=32, b=0.034)
            ring((0, 0, 1.056), 1.036, 0.027, gilt, n=32, k=6)
            dropoff("Cake", (0, 0, 1.1145), 210)
        motion("Platter", "y")
        animate("Platter", 11)
        base_box(1.62, 1.62, 1.113)
    cyl((0, 0, peak - 0.122), 0.441, 0.41, brass, n=16)
    mast((0, 0, peak + 0.062), 1.626, "Fe75364", 1.1)


def buttercup_badge(p, r):
    with at(p, scale=r):
        for j in range(7):
            with at(rot=(0, j * T / 7, 0)):
                oval_form(
                    (0, -0.021, 0.549),
                    (0.265, 0.118, 0.457),
                    porcelain,
                    (0.16, 0, 0),
                    q=0.76,
                    n=9,
                    m=5,
                )
        disk((0, -0.124, 0), 0.354, 0.283, gloss(gold), n=16, b=0.08)
        disk((0, -0.254, 0), 0.217, 0.069, lemon, n=14, b=0.024)


def dairy():
    edit(
        "Shaped the entire creamery as a rolled enamel churn with a crimped blue cap, swivel handles and a working service shutter. The dairy lane at the back has a raised rack for two real milk cans."
    )
    bluebell = "23619a"
    blueglaze = gloss(bluebell)
    bisque = "fcf3d7"
    turned(
        O,
        [
            (3.731, 0),
            (3.827, 0.104),
            (3.827, 0.292),
            (3.653, 0.404),
            (3.596, 0.604),
            (3.596, 4.982),
            (3.537, 5.341),
            (3.378, 5.513),
            (2.361, 6.389),
            (2.211, 6.718),
            (2.211, 7.08),
            (2.279, 7.161),
        ],
        bisque,
        n=40,
        shade=lambda a, r, z, j: tone(
            bisque, 0.814 if j < 4 else 0.96 + 0.065 * sin(z * 0.579)
        ),
    )
    post_box(O, 3.77, 5.498)
    # Diagonal boxes follow the circular base more closely than a single square.
    with at(rot=(0, 0, P / 4)):
        base_box(6.71, 3.53, 5.188)
        base_box(3.53, 6.71, 5.188)
    base_box(7.46, 2.271, 5.24)
    for z, r, w, col in [
        (0.171, 3.816, 0.078, blueglaze),
        (0.629, 3.591, 0.093, blueglaze),
        (0.833, 3.586, 0.04, gloss("5eb6d8")),
        (4.972, 3.576, 0.043, blueglaze),
        (5.243, 3.521, 0.127, blueglaze),
        (6.968, 2.211, 0.088, "61acc6"),
    ]:
        ring((0, 0, z), r, w, col, n=40, k=7)

    def pleat(a, r, z, j):
        return radial(a, r + (0.046 * cos(36 * a) if j in [0, 1, 2] else 0), z)

    turned(
        O,
        [(2.439, 7.081), (2.453, 7.123), (2.45, 7.583), (2.317, 7.702), (1.997, 7.754)],
        blueglaze,
        n=108,
        warp=pleat,
    )
    ring((0, 0, 7.689), 2.261, 0.074, "68c0d4", n=40, k=6)
    ring((0, 0, 7.735), 1.846, 0.041, porcelain, n=36, k=6)
    with at((0, 0, 7.761), (P / 2, 0, 0)):
        buttercup_badge(O, 1.487)
    for s in sides:
        with at(rot=(0, 0, s * P / 2)):
            for x in [-0.626, 0.626]:
                disk((x, -3.512, 4.651), 0.294, 0.391, blueglaze, n=16, b=0.039)
                disk((x, -3.735, 4.651), 0.16, 0.097, chrome, n=12, b=0.024)
            tube(
                [
                    (-0.621, -3.738, 4.619),
                    (-0.632, -4.201, 4.921),
                    (-0.552, -4.372, 5.026),
                    (-0.388, -4.423, 5.071),
                    (0.388, -4.423, 5.071),
                    (0.552, -4.372, 5.026),
                    (0.632, -4.201, 4.921),
                    (0.621, -3.738, 4.619),
                ],
                0.124,
                steel,
                n=10,
            )
            box((0, -4.413, 5.079), (0.799, 0.306, 0.311), blueglaze, 0.092)
            with at((0, -3.619, 2.433)):
                frame_lite(1.587, 2.032, bluebell, 3, 3, 0.311, "447390", False, True)
                little_flowers(
                    (0, -0.172, -1.125), 1.906, ivorywood, (gold, "ffc145", white)
                )
            for t in sides:
                with at(rot=(0, 0, t * 0.748)):
                    with at((0, -3.604, 1.563)):
                        poly(
                            arch_points(1.082, 1.922, 0.513), -0.071, 0.236, azulejo, F
                        )
                        fanlight(1.084, 1.925, 0.513, azulejo, "3a7494", 0.057)
    with at((0, -3.677, 0)):
        box((0, 0.142, 2.168), (3.062, 0.673, 2.778), bluebell, 0.143)
        with at((0, -0.218, 2.136)):
            frame_lite(2.72, 2.386, porcelain, 4, 2, 0.132, "2e525f")
        for s in sides:
            x = s * 1.479
            box((x, -0.321, 2.211), (0.141, 0.348, 2.562), ivorywood, 0.024)
            beam((x, -0.451, 2.198), (x, -1.227, 2.921), 0.084, azulejo)
            box((x * 0.759, -0.457, 0.707), (0.157, 0.871, 0.208), bluebell, 0.034)
            beam((x * 0.759, -0.738, 0.725), (x * 0.759, 0.186, 0.146), 0.102, azulejo)
        box((0, -0.377, 0.923), (3.758, 1.084, 0.181), blueglaze, 0.057)
        base_box(3.742, 1.019, 0.991, 0, 0, -0.374)
        with part("Shutter", (0, -0.391, 2.518)):
            for i in range(6):
                box(
                    (0, -0.391, 1.177 + 0.215 * i),
                    (2.729, 0.116, 0.221),
                    "8ccde1",
                    0.013,
                )
            box((0, -0.414, 1.159), (2.795, 0.152, 0.161), bluebell, 0.023)
            disk((0, -0.515, 1.164), 0.073, 0.085, brass, n=10)
        motion("Shutter", "y", [0, 0.963], "slide")
        animate("Shutter", 0.055, start=0.4815, wave=0.4815, phase=0.125)
        pullout(
            (0, -0.204, 2.942), 4.054, 1.277, "59aace", porcelain, n=11, depth=0.516
        )
        box((0, 0.031, 4.159), (3.749, 0.421, 1.244), blueglaze, 0.164)
        box((0, -0.179, 4.136), (3.486, 0.091, 1.044), "5cacc9", 0.043)
        enamel(
            (0.431, -0.244, 4.126), "MILK", 0.628, porcelain, slant=0.045, width=1.98
        )
        buttercup_badge((-1.112, -0.278, 4.138), 0.524)
        socket("Entry", (0, -1.89, 0))
    with at((0, 3.667, 0), rot=(0, 0, P)):
        box((0, 0.086, 1.793), (2.631, 0.438, 2.971), azulejo, 0.111)
        for s in sides:
            x = s * 0.606
            box((x, -0.176, 1.91), (1.178, 0.111, 2.486), ivorywood, 0.038)
            with at((x, -0.242, 2.541)):
                frame_lite(0.926, 0.885, azulejo, 2, 2, 0.076)
            disk((s * 0.168, -0.302, 1.539), 0.076, 0.168, brass, n=11)
            for y in [-0.234, -1.436]:
                box((s * 1.419, y, 0.303), (0.224, 0.211, 0.606), azulejo, 0.024)
        box((0, -0.811, 0.535), (3.218, 1.779, 0.267), bluebell, 0.036)
        for i in range(7):
            box((0, -0.02 - i * 0.264, 0.693), (3.282, 0.259, 0.079), biscuit, 0.008)
        dropoff("Dairy", (0, -1.045, 0.7325), 263, 180)
        base_box(3.272, 1.786, 0.7325, 0, 0, -0.817)
        lantern_bracket((0, 0.068, 3.781), 1.149)


def four_sails():
    edit(
        "Bent four linen panels out of plane to catch the wind. Iron stays fasten each to a curved trailing spar. Added the thatched cap, a walkable timber gallery and a sack rack tucked clear of the rotor."
    )
    brick = "b85439"
    wall = "f3cc8f"
    oak0 = board("905337")
    n = 16
    turned(
        O,
        [
            (3.277, 0),
            (3.291, 0.107),
            (3.23, 0.488),
            (3.131, 0.619),
            (2.473, 4.249),
            (2.011, 8.833),
            (2.003, 9.603),
        ],
        wall,
        n=n,
        shade=lambda a, r, z, i: tone(wall, 0.884 + 0.156 * min(0.98, z * 0.21)),
    )
    for z, r, col in [
        (0.206, 3.302, "996648"),
        (0.607, 3.131, "bf865e"),
        (4.015, 2.53, oak0),
        (8.319, 2.08, oak0),
        (9.504, 2.061, "854431"),
    ]:
        turned(
            (0, 0, z),
            [(r, -0.118), (r + 0.061, -0.093), (r + 0.04, 0.097), (r, 0.124)],
            col,
            n=n,
        )
    post_box(O, 3.335, 4.651)
    for a in [P / 4, -P / 4]:
        with at(rot=(0, 0, a)):
            base_box(3.394, 5.573, 3.931)
    with at((0, -3.151, 0)):
        poly(arch_points(1.711, 2.722, 0.839), -0.238, 0.656, oldwhite, F)
        poly(arch_points(1.397, 2.58, 0.684), 0.103, 0.131, oxblood, F)
        for i in range(-3, 4):
            x = i * 0.17
            h = 1.874 + 0.653 * sqrt(1 - (x / 0.691) ** 2)
            box(
                (x, -0.164, h * 0.5 + 0.011),
                (0.162, 0.059, h),
                stain(oxblood, 0.145),
                0.009,
            )
        for z in [0.386, 1.892]:
            box((0, -0.201, z), (1.284, 0.064, 0.097), brass, 0.011)
        ring((0.43, -0.284, 1.176), 0.119, 0.027, gilt, F, n=15, k=6)
        disk((0.43, -0.233, 1.276), 0.064, 0.14, brass, n=10)
        box((1.051, 0.591, 2.354), (0.287, 0.608, 0.312), oak0, 0.028)
        lantern_bracket((1.051, 0.316, 2.356), 1.092)
    # The timber gallery is tangent to the upper tower, behind the sails.
    r = 3.372
    cyl((0, 0, 4.127), r, 0.241, oak0, n=n, b=0.024)
    for j in range(n):
        with at(rot=(0, 0, j * T / n + P / n)):
            y = -r * cos(P / n)
            x = r * sin(P / n)
            for z in [4.494, 5.093]:
                box((0, y, z), (2 * x + 0.099, 0.085, 0.081), oak0, 0.009)
            box((x, y, 4.678), (0.105, 0.115, 0.979), biscuit, 0.017)
            beam((x, y, 4.018), (x * 0.8, -2.548, 3.177), 0.151, oak0)
            if j in [0, 6, 10, 13]:
                with at((0, -2.293, 6.114), (-0.092, 0, 0)):
                    poly(arch_points(0.789, 1.461, 0.381), -0.101, 0.302, oak0, F)
                    fanlight(0.791, 1.466, 0.381, oak0, "334957", 0.069)
    for a in [-0.943, 1.199, 2.154, -2.285]:
        with at(rot=(0, 0, a)):
            with at((0, -2.916, 2.119), (-0.162, 0, 0)):
                frame_lite(0.87, 1.285, oldwhite, 2, 2, 0.294, "284961", False, True)
                for s in sides:
                    box((s * 0.701, 0.074, 0), (0.356, 0.179, 1.316), oxblood, 0.024)
                    for z in [-0.39, 0.394]:
                        box((s * 0.702, -0.046, z), (0.424, 0.081, 0.092), oak0, 0.011)
    with at((0, 3.017, 0), rot=(0, 0, P)):
        box((0, 0.361, 1.378), (2.174, 1.034, 2.756), oak0, 0.038)
        for x in row(10, 0.194):
            box((x, -0.159, 1.42), (0.191, 0.094, 2.436), stain(umberbeam), 0.008)
        for s in sides:
            beam((0, -0.213, 0.335), (s * 0.978, -0.213, 2.529), 0.125, biscuit)
            box((s * 1.186, -0.598, 0.211), (0.231, 1.493, 0.419), umberbeam, 0.023)
        for j in range(7):
            box(
                (0, -0.065 - 0.231 * j, 0.443),
                (2.631, 0.226, 0.115),
                stain(biscuit),
                0.008,
            )
        dropoff("Grain", (0, -0.896, 0.5005), 268, 180)
        base_box(2.622, 1.641, 0.498, 0, 0, -0.687)
    # Ribbed, curved onion cap with crop-red weather vane.
    cap = [
        (2.232, 9.378),
        (2.419, 9.497),
        (2.358, 9.666),
        (1.958, 10.217),
        (1.556, 10.586),
        (0.663, 11.086),
        (0.281, 11.479),
        (0.153, 11.643),
    ]
    turned(
        O,
        cap,
        brick,
        n=24,
        shade=lambda a, r, z, i: tone(brick, 0.837 + 0.271 * (i / 7)),
    )
    for j in range(12):
        tube(
            [radial(j * T / 12, r, z + 0.029) for r, z in cap[1:]], 0.047, "da7953", n=6
        )
    mast((0, 0, 11.568), 1.482, "Fd8392f", 1.317)
    # The swept disc is clear of the ground, gallery and visitors.
    hub = (0, -4.032, 8.979)
    disk((0, -2.757, hub[2]), 0.273, 2.019, iron, n=14, b=0.023)
    disk((0, -3.644, hub[2]), 0.529, 0.261, iron, n=16, b=0.051)
    disk((0, -2.298, hub[2]), 0.629, 0.846, oak0, n=12, b=0.042)
    with part("Sails", hub), at(hub):
        disk(O, 0.547, 0.501, oxblood, n=16, b=0.052)
        disk((0, -0.261, 0), 0.383, 0.156, brass, n=12, b=0.033)
        disk((0, -0.391, 0), 0.227, 0.133, iron, n=8)
        for j in range(4):
            with at(rot=(0, j * P / 2 + 0.601, 0)):
                beam((0, 0, 0.312), (0, 0, 6.734), (0.211, 0.222), oak0, 0.022)

                def sail(t, u):
                    return (
                        0.059 - u * (1.306 + 0.286 * t),
                        0.061 + u * (0.346 - 0.27 * t) - 0.104 * sin(u * P),
                        1.904 + 4.573 * t + 0.211 * u,
                    )

                rows = [[sail(i / 9, u / 5) for u in range(6)] for i in range(10)]
                surface(rows, "Ffff0c8", reverse=True, back="Ff2ce9e", thickness=0.024)
                for i, row0 in enumerate(rows):
                    xx, y, z = row0[-1]
                    tube(
                        [(0.291, -0.052, row0[0][2])]
                        + [(x, y - 0.039, z) for x, y, z in row0]
                        + [(xx - 0.095, y - 0.043, z)],
                        0.042,
                        oak0,
                        n=6,
                    )
                tube([row0[-1] for row0 in rows], 0.076, oxblood, n=7)
                tube([row0[2] for row0 in rows], 0.031, biscuit, n=6)
                for i in [0.087, 0.928]:
                    surface(
                        [
                            [sail(t, u / 5) for u in range(6)]
                            for t in [i - 0.015, i + 0.015]
                        ],
                        "Fd84739",
                        reverse=True,
                        back="Fc84d34",
                        thickness=0.058,
                    )
                stick((0, 0.061, 1.097), sail(0, 1), 0.026, iron, n=7)
    motion("Sails", "z")
    animate("Sails", 22.5)
    socket("Entry", (0, -5.079, 0))


def peach_wheel():
    edit(
        "Hung twelve enamel gondolas from a steel double rim. A single wheel control keeps the floors level around the axle. Set the spokes clear of the side rails and added a boarding stair, ticket booth and festival lights."
    )
    r = 7.317
    h = 9.629
    jewel = ["dd5363", "539aac", "eb9235", "7fb886"]
    coast = "206a75"
    sunlit = "ffe6ac"
    box((0, 0, 0.197), (12.368, 6.309, 0.394), "bd8869", 0.079)
    base_box(12.361, 6.297, 0.394)
    for j in range(3):
        z = 0.393 - 0.131 * j
        box(
            (0, -3.212 - 0.384 * j, z * 0.5),
            (3.679 + j * 0.198, 0.552, z),
            biscuit,
            0.027,
        )
    base_box(3.894, 1.317, 0.368, 0, 0, -3.663)
    for s in sides:
        y = s * 2.087
        for t in sides:
            x = t * 4.093
            box((x, y, 0.713), (1.013, 1.306, 0.711), corbel, 0.053)
            box((x, y, 0.921), (0.922, 1.224, 0.269), azulejo, 0.034)
            base_box(1.186, 1.253, 2.012, 0.39, x, y)
            beam((x, y, 0.85), (0, y, h), (0.448, 0.397), coast, 0.041)
            beam(
                (x - 0.296 * t, y + 0.186 * s, 1.331),
                (0, y + 0.186 * s, h),
                (0.183, 0.165),
                "3492a1",
                0.023,
            )
        beam((-2.147, y, 5.234), (2.147, y, 5.234), 0.239, azulejo, 0.017)
        disk((0, y, h), 0.811, 0.789, coast, n=20, b=0.047)
        disk((0, s * 1.716, h), 0.448, 0.272, gun, n=16)
        with at((0, y + s * 0.381, h), rot=(0, 0, P if s > 0 else 0), scale=0.946):
            disk(O, 1.116, 0.31, jewel[0], n=28, b=0.052)
            ring((0, -0.174, 0), 0.998, 0.078, cream, F, 28, 6)
            star((0, -0.197, 0), 0.86, sunlit, depth=0.148)
            disk((0, -0.299, 0), 0.233, 0.162, gilt, n=10, b=0.043)
    with at((-4.169, -2.862, 0.393)):
        # Queue hut alongside the entrance.
        box((0, -0.806, 0.654), (1.685, 1.381, 1.313), coast, 0.087)
        box((0, -0.81, 1.285), (1.834, 1.529, 0.176), sunlit, 0.043)
        for s in sides:
            for t in sides:
                box(
                    (s * 0.732, t * 0.556 - 0.814, 1.891),
                    (0.117, 0.113, 1.441),
                    ivorywood,
                    0.019,
                )
        box((0, -0.831, 2.633), (2.154, 1.836, 0.324), jewel[0], 0.079)
        for j, x in enumerate(row(7, 0.298)):
            box(
                (x, -0.831, 2.817),
                (0.301, 1.891, 0.127),
                jewel[0] if j % 2 == 0 else sunlit,
                0.032,
            )
        box((0, -1.316, 2.993), (1.86, 0.197, 0.53), coast, 0.049)
        enamel((0, -1.407, 2.984), "TICKETS", 0.259, sunlit, width=1.608)
        base_box(1.822, 1.497, 2.762, 0, 0, -0.817)
        for s in sides:
            box((s * 0.694, -1.176, -0.19), (0.265, 0.328, 0.404), corbel, 0.021)
    with part("Wheel", (0, 0, h)):
        disk((0, 0, h), 0.542, 3.106, chrome, n=18, b=0.058)
        for s in sides:
            y = s * 1.213
            disk((0, y, h), 0.966, 0.294, jewel[0], n=16, b=0.041)
            for v, w, c in [
                (1.184, 0.088, jewel[0]),
                (r - 0.838, 0.107, jewel[0]),
                (r - 0.206, 0.152, jewel[0]),
            ]:
                ring((0, y, h), v, w, c, F, n=48, k=7)
            for j in range(12):
                a = j * T / 12

                def arm(t, R):
                    return (R * cos(t), y, h + R * sin(t))

                hub = arm(a, r)
                beam(arm(a, 0.804), hub, (0.211, 0.118), ivorywood, 0.015)
                for t in sides:
                    stick(
                        arm(a + t * 0.282, 1.027),
                        arm(a, r - 0.807),
                        0.032,
                        "b8dde4",
                        n=6,
                    )
                    beam(
                        arm(a, r - 0.223),
                        arm(a + t * P / 12, r - 0.851),
                        0.094,
                        cream,
                        0.012,
                    )
                disk(hub, 0.254, 0.228, jewel[0], n=11, b=0.033)
                disk((hub[0], y + s * 0.123, hub[2]), 0.116, 0.157, gilt, n=9, b=0.02)
                for k in [1, 2, 3]:
                    q = arm(a + k * P / 24, r - 0.21)
                    ell((q[0], q[1] + s * 0.134, q[2]), 0.114, lamp, n=7, m=4)
        for j in range(12):
            a = j * T / 12
            c = jewel[j % len(jewel)]
            p = (r * cos(a), 0, h + r * sin(a))
            name = f"Seat{j}"
            with at(p):
                for s in sides:
                    disk((0, s * 1.036, 0), 0.124, 0.289, gun, n=12)
                with part(name):
                    disk(O, 0.12, 1.762, brass, n=10, b=0.027)
                    # Flared carriage and bowed shade.
                    sections(
                        [
                            (-1.737, 0.621, 0.513),
                            (-1.681, 0.754, 0.633),
                            (-1.271, 0.882, 0.713),
                            (-1.127, 0.862, 0.738),
                            (-1.065, 0.801, 0.711),
                        ],
                        gloss(c),
                        n=14,
                        q=0.552,
                    )
                    box((0, 0, -1.109), (1.693, 1.446, 0.133), cream, 0.044)
                    box((0, 0, -1.039), (1.531, 1.286, 0.096), tone(c, 0.753), 0.042)
                    sections(
                        [
                            (-0.377, 0.912, 0.784),
                            (-0.288, 0.974, 0.826),
                            (-0.169, 0.794, 0.687),
                            (-0.068, 0.312, 0.288),
                        ],
                        gloss(c),
                        n=12,
                        q=0.56,
                    )
                    box((0, 0, -0.368), (1.883, 1.561, 0.086), sunlit, 0.04)
                    for s in sides:
                        for t in sides:
                            beam(
                                (s * 0.693, t * 0.587, -1.13),
                                (s * 0.777, t * 0.628, -0.319),
                                0.067,
                                cream,
                                0,
                            )
                        box((0, s * 0.61, -0.889), (1.523, 0.067, 0.057), brass, 0.008)
                        disk(
                            (0, s * 0.703, -1.388),
                            0.167,
                            0.088,
                            porcelain,
                            n=10,
                            b=0.013,
                        )
                        disk((0, s * 0.744, -1.389), 0.108, 0.055, brass, n=8)
                        beam((0, s * 0.768, -0.223), (0, s * 0.784, 0.0), 0.159, brass)
                    socket(f"Rider{j}", (0, 0, -0.991))
            motion(name, "z")
    motion("Wheel", "z")
    note(counterturn={f"Seat{j}": "Wheel" for j in range(12)})
    animate("Wheel", 7.5)
    socket("Entry", (0, -4.898, 0))


def golden_head(p, r=1):
    with at(p, scale=r):
        oval_form((0, 0.063, 0), (0.567, 0.153, 0.571), moss, n=11, m=6)
        for j in range(14):
            with at(rot=(0, j * T / 14, 0)):
                color = ("f2a622", "faca3d", "ffde67")[j % 3]
                sections(
                    [
                        (0.262, 0.077, 0.058),
                        (0.514, 0.183, 0.104),
                        (0.717, 0.186, 0.143, -0.061),
                        (0.977, 0.091, 0.087, -0.036),
                        (1.047, 0.031, 0.036),
                    ],
                    color,
                    n=7,
                    q=0.902,
                    shade=lambda p, k, a: mix("d77c18", color, min(k * 0.418, 1)),
                )
        oval_form((0, -0.126, 0), (0.478, 0.194, 0.476), "884024", n=14, m=6)
        for j in range(13):
            a = j * 2.4
            R = 0.114 * sqrt(j)
            ell(
                (R * cos(a), -0.298 + R**2 * 0.381, R * sin(a)),
                (0.063, 0.048, 0.074),
                stain("d4803b", 0.179),
                n=6,
                m=3,
            )


def maze_entry():
    edit(
        "Re-cut the maze as a drivable opening between clipped hedge walls. Grew distinct flower heads up either jamb, hung an enamel sign from two brass irons and looped a string of pennants under the beam."
    )
    w = 7.166
    for s in sides:
        x = s * 3.727
        with at((x, 0, 0)):
            # A running bond low wall supports the trained hedge.
            for j in range(2):
                for i in range(7):
                    k = 1.101 * i - 3.27
                    box(
                        (s * 1.599, k, 0.163 + 0.308 * j),
                        (2.184, 1.086, 0.311),
                        stain("b17d59"),
                        0.046,
                    )
            base_box(2.237, 7.697, 2.629, 0, s * 1.598, 0)
            for j in range(5):
                y = -3.013 + 1.557 * j
                rr = 1.266 + 0.147 * sin(j * 7.226 + s)
                oval_form(
                    (s * 1.537, y, 1.698),
                    (1.244, 1.18, rr),
                    "U82993f",
                    q=0.552,
                    n=12,
                    m=7,
                    warp=lambda v: v * (1 + 0.046 * sin(v.y * 7.13 + v.x * 11.82)),
                    shade=lambda v: mix("436834", "b1bd4f", 0.48 + 0.487 * v.z),
                )
                for t in range(5):
                    a = t * 2.603 + j * 4
                    v = V(
                        (
                            signedpow(cos(a), 0.552) * 0.836,
                            signedpow(sin(a), 0.552) * 0.836,
                            0.757,
                        )
                    )
                    v *= 1 + 0.046 * sin(v.y * 7.13 + v.x * 11.82)
                    ell(
                        (1.537 * s + 1.244 * v.x, y + 1.18 * v.y, 1.698 + rr * v.z),
                        (0.315, 0.274, 0.318),
                        stain("U81a443", 0.196),
                        n=7,
                        m=4,
                    )
            box((0, 0, 0.447), (1.274, 1.637, 0.894), corbel, 0.052)
            box((0, 0, 0.898), (1.325, 1.738, 0.161), biscuit, 0.031)
            box((0, 0, 3.715), (0.665, 0.712, 5.814), pitchpine, 0.057)
            base_box(0.977, 1.657, 6.567)
            beam((0, 0, 4.64), (-s * 1.511, 0, 6.059), 0.377, pitchpine, 0.051)
            for z in [1.306, 4.702, 5.92]:
                box((0, 0, z), (0.732, 0.766, 0.213), azulejo, 0.013)
                disk((0, -0.379, z), 0.111, 0.112, brass, n=8)
            for i, (x0, y0, z, r) in enumerate(
                [
                    (s * 0.556, -0.977, 4.411, 1.139),
                    (-s * 0.432, -0.551, 6.573, 0.828),
                    (s * 0.983, -2.776, 3.502, 0.813),
                ]
            ):
                x1 = x0 - s * 0.241
                path = bez(
                    [
                        (x1, y0 * 0.838, 0.118),
                        (x0 + s * 0.432, y0 * 0.892, z * 0.627),
                        (x1, y0, z * 0.86),
                        (x0, y0, z),
                    ],
                    10,
                )
                tube(path, 0.113 if i == 0 else 0.087, "U4c7d37", n=7)
                for t in [3, 5, 7]:
                    a = path[t]
                    sign0 = s * (-1 if t == 5 else 1)
                    b = a + V((sign0 * 0.46, -0.133, 0.249))
                    c = a + V((sign0 * 0.852, -0.205, 0.349 + 0.196 * sin(t)))
                    lock(
                        [a, b, c],
                        0.347,
                        "U628838",
                        thick=0.248,
                        right=(0, 0, 1),
                        steps=6,
                    )
                with at((x0, y0, z), rot=(0.105, 0.134 * s, 0.239 * s - 0.119 * i)):
                    golden_head(O, r)
    box((0, 0, 6.239), (w + 2.067, 0.847, 0.729), pitchpine, 0.104)
    box((0, 0, 6.597), (w + 2.291, 0.949, 0.133), biscuit, 0.042)
    base_box(w + 2.011, 0.822, 0.743, 5.883)
    path = [
        (4.255 * cos(i * P / 20), 0.47, 6.074 - 1.125 * sin(i * P / 20) ** 2)
        for i in range(21)
    ]
    tube(path, 0.044, cream, n=7)
    for j in range(2, 18):
        a = V(path[j])
        b = V(path[j + 1])
        if abs(a.x) > 3.717:
            continue
        c = (a + b) * 0.5 + V((0.021, 0.064, -0.571))
        tone0 = ["Fdd5341", "F45a393", "Fffbf2e", "Ffff1ce"][j % 4]
        surface(
            [[a, b], [c + V((0.006, 0, 0)), c - V((0.006, 0, 0))]],
            tone0,
            back=tone0,
            thickness=0.034,
        )
    pivot = (0, -0.747, 6.601)
    for s in sides:
        x = s * 1.641
        box((x, -0.34, 6.587), (0.316, 1.206, 0.18), gun, 0.032)
    with part("Sign", pivot), at(pivot):
        for x in [-1.642, 1.642]:
            box((x, 0, -0.451), (0.092, 0.088, 0.671), brass, 0.012)
        box((0, 0, -0.778), (4.577, 0.239, 1.061), ivorywood, 0.081)
        box((0, -0.124, -0.773), (4.392, 0.091, 0.903), patina, 0.036)
        enamel(
            (0, -0.173, -0.768),
            "MAZE",
            0.662,
            porcelain,
            slant=0.035,
            width=3.14,
            name=None,
        )
        for s in sides:
            disk((s * 1.896, -0.191, -0.77), 0.126, 0.081, brass, n=10)
    motion("Sign", "x", [-5, 9])
    animate("Sign", 0.276, start=2, wave=7)
    crossing(4.293, 5.134, 4.107)


def poppy_keep():
    edit(
        "Opened a vaulted roadway between the twin towers. Lift the iron portcullis through a real slot in the wall walk. A stepped postern, festival flags, brass poppies and a pair of tiled ogive caps identify the keep from either direction."
    )
    cherryroof = "bb3e35"
    limestone = "ebcb92"
    r = 2.348
    h = 9.926
    span = 6.026
    for s in sides:
        x = s * 5.772
        with at((x, 0, 0)):
            body = [
                (r + 0.141, 0),
                (r + 0.212, 0.121),
                (r + 0.174, 0.796),
                (r + 0.063, 0.899),
                (r, 1.132),
                (r, 7.537),
                (r + 0.165, 7.859),
                (r + 0.237, 7.961),
                (r + 0.183, 8.173),
                (r + 0.151, h),
            ]
            turned(
                O,
                body,
                limestone,
                n=16,
                shade=lambda a, R, z, j: tone(
                    limestone,
                    [
                        0.711,
                        0.729,
                        0.769,
                        0.938,
                        0.921,
                        1.03,
                        1.098,
                        1.018,
                        0.999,
                        0.943,
                    ][j],
                ),
            )
            post_box(O, r + 0.134, h)
            with at(rot=(0, 0, P / 4)):
                post_box(O, r + 0.134, h)
            for z, R, color in [
                (0.709, r + 0.217, "ac7a62"),
                (0.898, r + 0.161, corbel),
                (3.457, r + 0.023, oldwhite),
                (7.956, r + 0.298, corbel),
                (8.169, r + 0.213, oldwhite),
                (h - 0.115, r + 0.25, "a23732"),
            ]:
                cyl((0, 0, z), R, 0.171, color, n=16, b=0.018)
            for i in [0, 2, 4, 6, 8, 10, 12, 14]:
                a = i * T / 16 + P / 16
                with at(rot=(0, 0, a)):
                    if abs(x + r * sin(a)) > 3.71:
                        with at((0, -r - 0.052, 8.452)):
                            fanlight(0.58, 1.258, 0.365, corbel, "2a434d", 0.064, 1)
                        if i == 8 and s == 1:
                            poly(
                                arch_points(1.318, 2.797, 0.692),
                                r + 0.237,
                                0.468,
                                corbel,
                                F,
                            )
                            poly(
                                arch_points(1.074, 2.645, 0.538),
                                r + 0.498,
                                0.132,
                                umberbeam,
                                F,
                            )
                            for z in [0.391, 1.895]:
                                box(
                                    (0, -r - 0.588, z),
                                    (0.975, 0.127, 0.142),
                                    brass,
                                    0.01,
                                )
                            disk((0.278, -r - 0.633, 1.083), 0.104, 0.173, gilt, n=9)
                            for k in range(2):
                                box(
                                    (0, -r - 0.581 - k * 0.379, 0.15 - 0.068 * k),
                                    (1.797, 0.599, 0.297 - k * 0.133),
                                    corbel,
                                    0.025,
                                )
                        else:
                            with at((0, -r + 0.061, 1.563)):
                                fanlight(
                                    0.732, 1.412, 0.454, corbel, "324653", 0.075, 2
                                )
                    if abs(x + r * sin(a)) > 3.594:
                        with at((0, -r + 0.03, 4.817)):
                            if abs(sin(a)) < 0.343:
                                continue
                            fanlight(0.383, 1.66, 0.287, oldwhite, "25424b", 0.064, 1)
            for a in [0, P]:
                with at((0, 0, 0), rot=(0, 0, a)):
                    z = 7.501
                    beam((-1.099, -r - 0.148, z), (1.099, -r - 0.148, z), 0.086, brass)
                    for t in sides:
                        disk((t * 0.978, -r + 0.011, z), 0.122, 0.691, gilt, n=10)
                    with at((0, -r - 0.166, z)):
                        poly(
                            [
                                (-0.871, 0),
                                (0.871, 0),
                                (0.871, -2.311),
                                (0, -3.16),
                                (-0.871, -2.311),
                            ],
                            0,
                            0.052,
                            "Fa53138",
                            F,
                        )
                        tube(
                            [
                                (-0.797, -0.027, -0.016),
                                (-0.797, -0.027, -2.269),
                                (0, -0.027, -3.048),
                                (0.797, -0.027, -2.269),
                                (0.797, -0.027, -0.016),
                            ],
                            0.034,
                            cream,
                            n=6,
                        )
                        for j in range(5):
                            a0 = j * T / 5 + 0.121
                            ell(
                                (0.343 * cos(a0), -0.035, 0.342 * sin(a0) - 1.529),
                                (0.292, 0.059, 0.292),
                                gold,
                                n=9,
                                m=5,
                            )
                        disk((0, -0.073, -1.529), 0.247, 0.102, midnight, n=12)
            cap = [
                (2.777, h - 0.156),
                (2.938, h + 0.031),
                (2.899, h + 0.217),
                (2.62, h + 0.269),
                (2.026, h + 0.883),
                (1.329, h + 1.809),
                (0.462, h + 3.527),
                (0.142, h + 3.897),
            ]
            turned(
                O,
                cap,
                cherryroof,
                n=24,
                shade=lambda a, R, z, j: tone(
                    cherryroof, 0.889 + 0.117 * (j > 3) + 0.127 * cos(12 * a)
                ),
            )
            for j in range(12):
                tube(
                    [radial(j * T / 12, R + 0.012, z + 0.017) for R, z in cap[1:]],
                    0.036,
                    "d76040",
                    n=6,
                )
            ring((0, 0, h + 0.142), 2.917, 0.043, cream, n=24, k=6)
            mast((0, 0, h + 3.812), 1.487, "Fe4433d", 1.241)
    harch = 4.427
    rise = 1.376
    # Two mirrored arcade fronts leave an uninterrupted channel for the draw gate.
    for a in [0, P]:
        with at(rot=(0, 0, a)):
            with at((0, -1.162, 0)):
                stone_arch(span, harch, rise, "c99670")
                outline = arch_points(span, harch + rise, rise)[2:] + [
                    (-span / 2, 6.06),
                    (span / 2, 6.06),
                ]
                poly(outline, -0.47, 0.814, limestone, F)
                box((0, 0.027, 6.922), (6.977, 0.377, 1.727), limestone, 0.029)
                for z in [6.169, 7.74]:
                    box((0, 0, z), (7.185, 0.552, 0.147), corbel, 0.03)
                for i in [-2, -1, 0, 1, 2]:
                    x = i * 1.383
                    with at((x, -0.164, 6.518)):
                        fanlight(0.597, 0.904, 0.311, oldwhite, "455662", 0.052, 1)
                    box((x, 0, 8.018), (0.877, 0.456, 0.565), limestone, 0.046)
                    box((x, 0, 8.269), (0.956, 0.528, 0.137), corbel, 0.027)
                for t in sides:
                    lantern_bracket((t * 3.122, -0.211, 4.73), 1.361)
            box((0, -0.686, 6.105), (6.747, 0.841, 0.231), limestone, 0.017)
            for t in sides:
                box((t * 3.251, -0.801, 3.535), (0.793, 1.061, 7.072), limestone, 0.046)
                box((t * 2.869, -0.403, 3.334), (0.398, 0.231, 6.668), iron, 0.016)
    for t in sides:
        box((t * 2.814, 0, 4.181), (0.279, 0.796, 8.183), iron, 0.017)
        base_box(0.679, 1.678, 6.978, 0, t * 3.079)
    base_box(6.513, 2.704, 2.088, 5.857)
    for t in sides:
        box((t * 2.815, 0, 8.739), (0.282, 0.733, 1.72), iron, 0.022)
        box((0, t * 0.37, 8.665), (5.547, 0.132, 1.812), umberbeam, 0.026)
        beam(
            (-2.652, t * 0.483, 7.886), (2.652, t * 0.483, 9.431), 0.123, biscuit, 0.013
        )
    box((0, 0, 9.672), (5.986, 1.216, 0.291), cherryroof, 0.057)
    with at((0, 0, 4.211)), part("Portcullis"):
        for x in row(13, 0.412):
            box((x, 0, 2.846), (0.124, 0.136, 4.804), iron, 0.016)
            cyl((x, 0, 0.325), 0.022, 0.456, brass, n=6, r2=0.14, b=0)
        for j in range(9):
            z = 0.65 + j * 0.56
            box((0, -0.047, z), (5.326, 0.109, 0.114), gun, 0.011)
            if j % 3 == 1:
                for x in row(7, 0.824):
                    disk((x, -0.113, z), 0.039, 0.073, brass, n=8, b=0)
        base_box(5.299, 0.171, 5.192, 0.084, node="Portcullis")
    motion("Portcullis", "y", [-4.211, 0], "slide")
    crossing(3.142, 5.073, 4.166, driver="Portcullis", angle=0)
    source.model.info["passages"]["Entry"]["closed"] = -4.211


def balloon_field():
    edit(
        "Kept a full-size balloon pad free under a pivoting windsock. Replaced the raised arrow with flush inlaid boards, tied off the perimeter posts and fitted propane bottles with protected valve collars and retaining straps."
    )
    radius = 5.579
    height = 0.498
    cyl((0, 0, 0.224), radius, 0.448, "b56e48", n=36, b=0.063)
    ring((0, 0, 0.243), radius, 0.046, brass, n=36, k=6)
    pitch = radius / 14
    for j, x in enumerate(row(28, pitch)):
        side = sqrt(radius**2 - (abs(x) + pitch * 0.5) ** 2)
        c = stain(biscuit, 0.103)
        box((x, 0, 0.451), (pitch - 0.009, max(1.397, side * 2), 0.094), c, 0.007)
    ring((0, 0, 0.441), radius - 0.123, 0.071, pitchpine, n=36, k=7)
    with at(rot=(0, 0, P / 4)):
        base_box(8.12, 8.12, height)
    base_box(8.075, 8.075, height)
    # Paint the regulation marker as a very shallow relief, avoiding the basket.
    turned(
        O,
        [(3.651, 0.487), (3.651, 0.504), (3.364, 0.504), (3.364, 0.487)],
        porcelain,
        n=48,
        closed=True,
    )
    for s in sides:
        box((1.691 * s, 0, 0.496), (0.339, 3.751, 0.014), porcelain, 0.002)
    poly(
        [
            (-0.297, -1.658),
            (0.297, -1.658),
            (0.297, -2.271),
            (0.827, -2.271),
            (0, -3.106),
            (-0.827, -2.271),
            (-0.297, -2.271),
        ],
        0.497,
        0.014,
        orange,
    )
    for j in range(3):
        z = 0.448 - j * 0.149
        box(
            (0, -radius + 0.031 - 0.383 * j, z * 0.5), (2.577, 0.573, z), biscuit, 0.028
        )
    base_box(2.511, 1.287, 0.429, 0, 0, -5.907)
    for side in sides:
        previous = None
        for a in [0.347, 0.873, 1.401, 1.967]:
            x = side * sin(a) * 5.168
            y = -cos(a) * 5.168
            with at((x, y, height - 0.031)):
                arc_post(O, 0.112, 0.922, pitchpine, gun)
                cyl((0, 0, 0.938), 0.142, 0.111, brass, n=10)
                post_box(O, 0.131, 0.998)
            p = V((x, y, height + 0.733))
            if previous is not None:
                tube(
                    [
                        previous.lerp(p, j * 0.125)
                        + V((0.0, 0, -0.281 * sin(j * P / 8)))
                        for j in range(9)
                    ],
                    0.034,
                    cream,
                    n=7,
                )
            previous = p
        with at((4.224 * side, 3.282, height - 0.104), rot=(0, 0, side * 0.711)):
            coast0 = "277683"
            box((0, 0.43, 0.544), (1.412, 0.127, 1.206), coast0, 0.054)
            box((0, 0, 0.065), (1.619, 1.081, 0.13), coast0, 0.02)
            for x in [-0.342, 0.342]:
                with at((x, 0, 0.122)):
                    turned(
                        O,
                        [
                            (0.217, 0),
                            (0.247, 0.059),
                            (0.242, 0.142),
                            (0.296, 0.191),
                            (0.296, 1.081),
                            (0.248, 1.219),
                            (0.153, 1.293),
                            (0.063, 1.32),
                        ],
                        gloss("d54732"),
                        n=14,
                    )
                    cyl((0, 0, 1.307), 0.083, 0.25, brass, n=9)
                    ring((0, 0, 1.414), 0.114, 0.026, brass, n=11, k=6)
                    for i in sides:
                        box((i * 0.189, 0, 1.368), (0.047, 0.112, 0.358), red, 0.012)
                    ring((0, 0, 1.548), 0.194, 0.039, red, n=14, k=6)
            box((0, -0.316, 0.733), (1.444, 0.123, 0.145), gun, 0.022)
            for t in sides:
                box((t * 0.654, 0.047, 0.449), (0.126, 0.829, 0.791), coast0, 0.017)
            base_box(1.636, 1.185, 1.76, -0.039)
    with at((0, 4.961, height - 0.089)):
        turned(
            O,
            [
                (0.43, 0),
                (0.47, 0.138),
                (0.356, 0.47),
                (0.191, 0.713),
                (0.115, 0.852),
                (0.089, 7.313),
            ],
            gun,
            n=12,
        )
        for z in [1.171, 6.374]:
            cyl((0, 0, z), 0.17, 0.118, white, n=11)
        post_box(O, 0.226, 7.331)
        pivot = (0, 0, 7.422)
        with part("Wind", pivot), at(pivot):
            cyl(O, 0.145, 0.199, chrome, n=12)
            for s in sides:
                stick((0, 0, 0), (0.72, 0.0, 0.46 * s), 0.031, cream, n=7)
            ring((0.721, 0, 0), 0.482, 0.057, red, X, n=16, k=6)

            def cord(t, a):
                r = 0.482 - 0.311 * t
                return (
                    0.721 + 3.442 * t,
                    r * cos(a) + 0.129 * sin(t * 5.76),
                    r * sin(a) - 0.087 * t - 0.961 * t * t,
                )

            for j in range(5):
                t = j / 5
                color = "Ff0563e" if j % 2 == 0 else "Ffff7e2"
                surface(
                    [
                        [cord(t + u / 15.0, v * T / 14.0) for v in range(15)]
                        for u in range(4)
                    ],
                    color,
                    back=tone(color, 0.877),
                    thickness=0.021,
                )
        motion("Wind", "y")
        animate("Wind", 0.057, start=19, wave=43)
    dropoff("Basket", (0, 0, height), 1202)
    socket("Entry", (0, -6.984, 0))
