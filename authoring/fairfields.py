"""Buttercup Ranch. Cattle-yard fittings, modular rail bays and the harvest.
The ranch gateway, fence posts and ends all share the same baseline."""

from market_day import *
from towing import ball_cup, BALL

barn = "B953e2c"
silo = "M68888e"
wheat = "e4a33a"


def drinker():
    edit(
        "Hollowed a long oval livestock trough over skids. Rolled the galvanized rim and pressed reinforcing ribs down its walls. A copper supply line reaches the surface beside a float ball and a separate drain."
    )
    for x in [-0.91, 0.91]:
        box((x, 0, 0.104), (0.209, 1.188, 0.208), board("855039"), 0.016)
        blocker((x, 0, 0.107), (0.211, 1.168, 0.201))
    press(
        O,
        [
            (0.168, 2.476, 0.979, 0.454),
            (0.198, 2.574, 1.051, 0.502),
            (0.711, 2.716, 1.207, 0.573),
            (0.784, 2.754, 1.239, 0.596),
            (0.789, 2.669, 1.167, 0.561),
            (0.274, 2.479, 0.972, 0.459),
        ],
        silo,
        n=8,
    )
    for z, w, d in [(0.26, 2.617, 1.106), (0.633, 2.724, 1.209), (0.773, 2.791, 1.276)]:
        press(
            O,
            [
                (z - 0.025, w - 0.037, d - 0.041, d / 2),
                (z - 0.019, w, d, d / 2),
                (z + 0.012, w, d, d / 2),
                (z + 0.023, w - 0.021, d - 0.036, d / 2),
                (z + 0.022, w - 0.096, d - 0.118, d / 2 - 0.069),
                (z - 0.019, w - 0.091, d - 0.115, d / 2 - 0.068),
            ],
            steel,
            n=7,
            closed=True,
        )
    for s in sides:
        for x in row(7, 0.222):
            stick(
                (x, s * 0.531, 0.276),
                (x, s * 0.595, 0.637),
                0.017,
                tone(silo, 1.142),
                n=6,
            )
    disk((0, -0.553, 0.344), 0.055, 0.091, brass, n=12)
    disk((0, -0.606, 0.344), 0.038, 0.029, iron, n=6)
    tube(
        [
            (-1.498, 0, 0.019),
            (-1.498, 0, 0.881),
            (-1.434, 0, 0.971),
            (-1.149, 0, 0.971),
            (-1.085, 0, 0.891),
            (-1.085, 0, 0.766),
        ],
        0.032,
        copper,
    )
    for z in [0.097, 0.716, 0.837]:
        cyl((-1.498, 0, z), 0.049, 0.066, brass, n=8)
    cyl((-1.084, 0, 0.752), 0.073, 0.123, gun, n=10)
    stick((-1.075, 0, 0.789), (-0.732, 0, 0.708), 0.012, brass)
    ell((-0.709, 0, 0.708), 0.093, brass, n=12, m=6)
    with part("Pool", (0, 0, 0.674)):
        press(
            O,
            [(0.577, 2.679, 1.151, 0.551), (0.674, 2.688, 1.156, 0.551)],
            "W74b3be",
            n=7,
        )
        for r in [0.089, 0.163, 0.226]:
            ring((-0.994, 0, 0.676), r, 0.007, "Wc8eeeb", n=19, k=5)
    note(water_parts=["Pool"], surface_height=0.674)
    socket("Drink", (0.462, -0.367, 0.674))
    blocker((0, 0, 0.469), (1.566, 1.194, 0.611))
    for s in sides:
        round_post((s * 0.761, 0, 0.469), 0.582, 0.61)


def fence_marks(width):
    socket("FenceL", (-width / 2, 0, 0))
    socket("FenceR", (width / 2, 0, 0))
    note(fence_span=width)


def buttercup_gate():
    edit(
        "Raised the timber portal over the tiered cake. Hung the Buttercup Ranch board on iron straps and drew a yellow buttercup crest for both approaches. Stone footings and diagonal braces guard the split-rail connection at each side."
    )
    a = Print("532823", 768, 192)
    a.rect(bone, 50, 49.88, 98, 91.06, 3.01)
    a.rect("7c3826", 50, 50, 97.1, 86.33, 3.04)
    a.text(bone, "BUTTERCUP RANCH", 55.48, 50, 80, 46, 1.581, 0.063)
    for j in range(5):
        t = j * T / 5 + P / 2
        a.disk("ffcb44", 8.716 + 3.024 * cos(t), 49.83 + 17.426 * sin(t), 2.34, 14.41)
    a.disk("753921", 8.716, 49.83, 1.407, 8.34)
    for s in sides:
        x = 4.113 * s
        cyl((x, 0, 2.864), 0.224, 5.723, board("82482e"), n=12, b=0.031)
        cyl((x, 0, 5.752), 0.249, 0.127, gun, n=12, b=0.016)
        for z in [0.758, 4.449, 5.158]:
            cyl((x, 0, z), 0.239, 0.141, iron, n=12, b=0.007)
        for j in range(3):
            box(
                (x, 0, 0.127 + j * 0.247),
                (0.683 - 0.035 * j, 0.731 - 0.037 * j, 0.254),
                tone(sandstone, 0.934 + j * 0.036),
                0.042,
            )
        beam(
            (x, 0, 3.876), (s * 2.703, 0, 5.452), (0.249, 0.252), board("a9633a"), 0.021
        )
        for t in sides:
            disk((x, 0.224 * t, 4.432), 0.07, 0.098, brass, n=7)
            box((s * 1.604, 0.093 * t, 5.165), (0.074, 0.046, 0.767), iron, 0.008)
        blocker((x, 0, 2.833), (0.571, 0.608, 5.656))
        box_span((x, 0, 3.876), (s * 2.703, 0, 5.452), 0.256)
    box((0, 0, 5.413), (9.119, 0.371, 0.321), board("be793e"), 0.029)
    box((0, 0, 5.566), (9.214, 0.439, 0.069), iron, 0.014)
    plate((0, 0, 4.889), 4.709, 0.734, 0.181, 0.123, barn, back=(0, 0, 100, 100))
    for s in sides:
        for t in sides:
            disk((s * 2.233, 0.102 * t, 4.892), 0.038, 0.049, brass, n=6)
            box((s * 1.604, 0.112 * t, 5.24), (0.103, 0.051, 0.176), iron, 0.009)
    blocker((0, 0, 5.102), (9.109, 0.341, 1.109))
    socket("Passage", O)
    fence_marks(8.226)
    note(opening=[6.293, 4.412], legend="Buttercup Ranch")


def pump():
    edit(
        "Opened the gooseneck and flared the cast foot. A curved lever drives a polished plunger in a bored sleeve. The two ends pivot so the plunger tracks the short arm."
    )
    c = "M2b7960"
    turned(
        O,
        [
            (0.289, 0),
            (0.317, 0.047),
            (0.317, 0.103),
            (0.222, 0.137),
            (0.173, 0.241),
            (0.151, 0.585),
            (0.217, 0.677),
            (0.213, 0.958),
            (0.229, 0.988),
            (0.205, 1.051),
            (0.112, 1.052),
            (0.101, 0.926),
        ],
        c,
    )
    for i in range(6):
        cyl(rad(T * i / 6, 0.264, 0.109), 0.028, 0.027, brass, n=6)
    for z, r in [(0.169, 0.219), (0.691, 0.221), (0.981, 0.226)]:
        ring((0, 0, z), r, 0.021, brass, n=20, k=6)
    tube(
        [
            (0, -0.149, 0.891),
            (0, -0.353, 0.92),
            (0, -0.485, 0.873),
            (0, -0.53, 0.838),
            (0, -0.552, 0.799),
            (0, -0.552, 0.749),
        ],
        0.08,
        c,
        n=12,
    )
    turned(
        (0, -0.552, 0.684),
        [
            (0.109, 0),
            (0.106, 0.045),
            (0.09, 0.064),
            (0.09, 0.091),
            (0.04, 0.091),
            (0.059, 0.008),
        ],
        c,
        n=14,
        closed=True,
    )
    cyl((0, -0.552, 0.731), 0.069, 0.022, ink, n=14)
    ring((0, -0.552, 0.699), 0.104, 0.014, brass, n=16, k=6)
    socket("Spout", (0, -0.552, 0.675))
    socket("Jug", (0, -0.606, 0))
    hinge = (0, 0.168, 1.394)
    for s in sides:
        beam((s * 0.091, 0.128, 0.949), (s * 0.091, 0.168, 1.398), 0.064, c, 0.007)
        cyl((s * 0.104, 0.168, 1.394), 0.078, 0.09, gun, X, n=12)
        cyl((s * 0.151, 0.168, 1.394), 0.044, 0.024, brass, X, n=6)
    top = V((0, 0, 1.394))
    with part("Lever", hinge):
        tube(
            [
                top,
                (0, 0.18, 1.394),
                (0, 0.367, 1.417),
                (0, 0.688, 1.254),
                (0, 0.959, 1.231),
            ],
            0.034,
            gun,
        )
        cyl(hinge, 0.071, 0.106, brass, X, n=14)
        cyl(top, 0.048, 0.079, iron, X, n=12)
        stick(
            (0, 0.671, 1.267), (0, 1.032, 1.216), 0.049, caramel, 0.057, n=12, bev=0.007
        )
        blocker((0, 0.679, 1.297), (0.084, 0.692, 0.081), (-0.262, 0, 0))
        socket("Grip", (0, 0.916, 1.245))
        socket("Plunger", top)
    motion("Lever", "x", [-29, 34])
    foot = (0, 0, 0.953)
    with part("Sleeve", foot):
        turned(
            foot,
            [
                (0.062, 0),
                (0.058, 0.114),
                (0.039, 0.141),
                (0.037, 0.185),
                (0.052, 0.189),
                (0.051, 0.219),
                (0.033, 0.224),
                (0.026, 0.213),
                (0.026, 0.006),
            ],
            brass,
            n=14,
            closed=True,
        )
    with part("Piston", top):
        cyl((0, 0, 1.2115), 0.021, 0.267, chrome, n=11)
        cyl((0, 0, 1.322), 0.024, 0.038, brass, n=9)
    note(
        clearance=["Lever"],
        display_pose={"Lever": -19},
        rams=[
            dict(
                body="Sleeve",
                rod="Piston",
                end="Plunger",
                min_length=0.332,
                max_length=0.531,
            )
        ],
    )
    round_post((0, 0, 0.526), 0.228, 1.052)
    blocker((0, -0.363, 0.826), (0.193, 0.483, 0.226))


def straw_fan(start, axis, length, breadth, n, c="dfac52"):
    with at(start, axes(axis)):
        for j in range(n):
            a = j * 2.399
            d = spread(0.68, 1.177) * length
            q = rad(a, breadth * sqrt((j + 0.5) / n))
            tube(
                [q * 0.48, q * 0.661 + V((0, 0, 0.573 * d)), q + V((0, 0, d))],
                [0.017, 0.015, 0.006],
                vary(c, 0.193),
                n=5,
            )


def orchard_guard():
    edit(
        "Tailored a patched work shirt over a leaning crosspiece. Added a stitched burlap face with a single mismatched button, tied kerchief, uneven straw bunches and a hat with one side of the brim turned up."
    )
    c = "F367d91"
    box((0, 0, 1.124), (0.146, 0.121, 2.248), board("86462c"), 0.012)
    round_post((0, 0, 1.006), 0.091, 2.012)
    with at((0, -0.082, 1.554), (0.029, -0.115, -0.098)):
        box((0, 0.043, 0.047), (2.079, 0.105, 0.103), caramel, 0.011)
        turned(
            O,
            [
                (0.314, -0.502),
                (0.329, -0.462),
                (0.237, -0.19),
                (0.311, 0.057),
                (0.297, 0.178),
                (0.148, 0.307),
            ],
            c,
            n=16,
            warp=lambda a, r, z, i: (
                1.105 * r * cos(a),
                r * 0.779 * sin(a),
                z + 0.029 * cos(a * 3) * (i <= 1),
            ),
            shade=lambda a, r, z, i: tone(c, 1 + 0.061 * cos(5 * a)),
        )
        for j in range(5):
            x = (j - 2) * 0.116
            straw_fan((x, -0.073, -0.344), (x, -0.109, -1), 0.322, 0.093, 6)
        for s in sides:
            with at((s * 0.196, 0, 0.089), (0, s * P / 2, 0)):
                turned(
                    O,
                    [
                        (0.15, 0),
                        (0.177, 0.124),
                        (0.117, 0.399),
                        (0.136, 0.476),
                        (0.106, 0.528),
                        (0.117, 0.626),
                    ],
                    c,
                    12,
                    lambda a, r, z, i: (
                        r * cos(a) + s * (0.161 * z - 0.013 * cos(i)),
                        r * sin(a),
                        z,
                    ),
                )
                cyl((s * 0.084, 0, 0.603), 0.135, 0.112, "F90b6b1", n=12, b=0.01)
                straw_fan((s * 0.08, 0, 0.64), (s * 0.163, 0, 1), 0.348, 0.132, 13)
        for i in range(3):
            disk(
                (0, [-0.231, -0.193, -0.215][i], 0.086 - 0.171 * i),
                0.034,
                0.023,
                bone,
                n=9,
            )
        with at((0.19, -0.164, -0.293), (-0.23, -0.181, 0.509)):
            box(O, (0.146, 0.032, 0.184), "Fde9534", 0.006)
            for x in [-0.049, 0.049]:
                for z in [-0.055, 0, 0.055]:
                    stick(
                        (x - 0.021, -0.024, z),
                        (x + 0.022, -0.024, z + 0.016),
                        0.006,
                        "fff0be",
                        n=5,
                    )
        with at((-0.186, -0.227, -0.004), (0.032, 0.114, -0.481)):
            box(O, (0.175, 0.048, 0.16), "F255674", 0.012)
            box((0, -0.026, 0.063), (0.179, 0.018, 0.041), "F85aca8", 0.006)
        # The scarf hides the gathered seam at the neck.
        ell((0, -0.004, 0.243), (0.295, 0.232, 0.109), "Fba3f33", n=14)
        ell((-0.178, -0.187, 0.249), (0.099, 0.079, 0.097), "Fda4a35", n=9)
        for j in (0, 1):
            strip(
                [
                    (-0.178, -0.19, 0.23),
                    (-0.28, -0.246, 0.195),
                    (-0.266 - j * 0.122, -0.21, -0.132 + j * 0.121),
                ],
                0.09,
                0.032,
                "Fbf392b",
                right=(0.871, 0.414, 0.12),
            )
        with at((0, -0.007, 0.557), (0, 0.09, 0.127)):
            ell(O, (0.318, 0.289, 0.323), "Feeba71", n=18, m=10, q=0.816)
            for s in sides:
                pos = (s * 0.119, -0.273, 0.034 + s * 0.017)
                disk(
                    pos,
                    0.057 if s > 0 else 0.044,
                    0.034,
                    asphalt if s > 0 else bark,
                    n=11,
                )
                for q in sides:
                    disk((pos[0] + q * 0.012, -0.291, pos[2]), 0.006, 0.011, bone, n=7)
            stick(
                (0, -0.278, -0.016),
                (0.025, -0.423, -0.048),
                0.042,
                "d67133",
                0.007,
                n=8,
            )
            tube(
                [
                    (x, -0.272 + 0.414 * x * x, -0.121 + 1.017 * x * x + 0.044 * x)
                    for x in row(9, 0.039)
                ],
                0.009,
                umber,
                n=6,
            )
            for x in row(6, 0.052):
                z = -0.121 + 1.017 * x * x + 0.044 * x
                stick(
                    (x - 0.01, -0.269 + 0.431 * x * x, z - 0.027),
                    (x + 0.014, -0.269 + 0.431 * x * x, z + 0.023),
                    0.007,
                    umber,
                    n=6,
                )
            for s in sides:
                straw_fan(
                    (s * 0.218, -0.062, 0.17),
                    (s * 0.942, -0.312, -0.65),
                    0.213,
                    0.113,
                    9,
                )
            with at((0.016, 0.012, 0.189), (-0.105, -0.221, 0.039)):
                turned(
                    O,
                    [
                        (0.541, -0.01),
                        (0.566, 0.017),
                        (0.388, 0.022),
                        (0.321, 0.049),
                        (0.318, 0.149),
                        (0.256, 0.301),
                        (0.113, 0.306),
                    ],
                    "Fda9d43",
                    n=27,
                    warp=lambda a, r, z, i: rad(
                        a, r, z + (0.048 * cos(2 * a) + 0.079 * cos(a)) * (i < 2)
                    ),
                )
                turned(
                    O,
                    [(0.337, 0.053), (0.329, 0.136), (0.316, 0.137), (0.319, 0.046)],
                    "F99482c",
                    n=20,
                    closed=True,
                )
                for i in range(3):
                    ring(
                        (0, 0, 0.196 + 0.028 * i),
                        0.302 - 0.013 * i,
                        0.011,
                        honey,
                        n=20,
                        k=5,
                    )
                for i in range(3):
                    petal(
                        (0.309, -0.094, 0.071),
                        (0.484 + i * 0.046, -0.052, 0.317 - i * 0.046),
                        0.043,
                        gold,
                    )
        blocker((0, 0, 0.078), (1.584, 0.292, 0.303))


def bale(p, w, d, h, c, k=24):
    with at(p):
        # The square shoulders round off between the two baling strings.
        press(
            O,
            [
                (0.009, w - 0.112, d - 0.083, 0.044),
                (0.069, w - 0.027, d - 0.018, 0.063),
                (0.357 * h, w, d, 0.08),
                (0.764 * h, w - 0.018, d - 0.009, 0.068),
                (h - 0.051, w - 0.056, d - 0.024, 0.059),
                (h - 0.006, w - 0.127, d - 0.081, 0.061),
            ],
            "O" + c[-6:],
            n=2,
        )
        for s in sides:
            x = s * w * 0.246
            with at((x, 0, h * 0.5), SIDE):
                ring0 = rim(d - 0.018, h - 0.013, 0.06, 3)
                tube([(y, z, 0) for y, z in ring0], 0.012, "a0662b", n=6, loop=True)
                tube(
                    [(y, z, 0.015) for y, z in rim(d - 0.014, h - 0.015, 0.06, 3)],
                    0.008,
                    "fff0b7",
                    n=5,
                    loop=True,
                )
        for i in range(k):
            s = 1 if i % 2 else -1
            if i % 5 == 0:
                b = V((spread(-0.371, 0.371) * w, spread(-0.261, 0.261) * d, h - 0.027))
                end = b + V((spread(-0.147, 0.145), 0.053, 0.047))
            elif i % 3 == 0:
                b = V(
                    (
                        s * (w * 0.5 - 0.034),
                        spread(-0.34, 0.34) * d,
                        spread(0.19, 0.776) * h,
                    )
                )
                end = b + V(
                    (
                        s * spread(0.059, 0.115),
                        spread(-0.059, 0.134),
                        spread(-0.089, 0.057),
                    )
                )
            else:
                b = V(
                    (
                        spread(-0.412, 0.412) * w,
                        s * (d * 0.5 - 0.024),
                        spread(0.225, 0.769) * h,
                    )
                )
                end = b + V(
                    (
                        spread(-0.162, 0.172),
                        s * spread(0.042, 0.069),
                        spread(-0.037, 0.082),
                    )
                )
            stick(b, end, 0.0115, vary("ffd47b", 0.173), 0.003, n=4)


def haywain():
    edit(
        "Built a four-wheel stake wagon around Bluebell’s tow cup. The bales come off as one stack. Two clear loading bays take individual farm deliveries. The tailboard folds flat past the rear wheel rims."
    )
    ball_cup(1.877, caramel)
    for s in sides:
        beam(
            (s * 0.037, -2.816, 0.453),
            (s * 0.661, -1.496, 0.574),
            (0.107, 0.109),
            gun,
            0.008,
        )
        box((s * 0.517, 0, 0.591), (0.179, 3.852, 0.216), board("8d4525"), 0.018)
    box((0, -2.633, 0.469), (0.543, 0.079, 0.088), gun, 0.011)
    box((0, -2.671, 0.457), (0.311, 0.202, 0.107), gun, 0.011)
    for x in row(9, 0.211):
        box((x, 0, 0.752), (0.205, 3.796, 0.12), vary(caramel), 0.009)
    socket("FrontLoad", (0, -0.869, 0.812))
    socket("RearLoad", (0, 0.869, 0.812))
    socket("Platform", (0, 0, 0.812))
    blocker((0, 0, 0.704), (1.896, 3.779, 0.216))
    wheels = []
    for t in sides:
        y = t * 1.277
        cyl((0, y, 0.412), 0.083, 2.003, iron, X, n=12)
        box((0, y, 0.579), (1.816, 0.24, 0.236), board("6f392a"), 0.016)
        for s in sides:
            cyl((s * 0.942, y, 0.412), 0.141, 0.134, gun, X, n=10)
            key = ("Front" if t < 0 else "Rear") + ("L" if s < 0 else "R")
            pivot = (s * 1.104, y, 0.412)
            wheels.append(key)
            with part(key, pivot), at(pivot):
                with at(rot=axes(X)):
                    turned(
                        O,
                        [
                            (0.375, -0.058),
                            (0.409, -0.047),
                            (0.412, 0.046),
                            (0.389, 0.064),
                            (0.347, 0.063),
                            (0.342, -0.056),
                        ],
                        gun,
                        n=24,
                        closed=True,
                    )
                ring(O, 0.349, 0.046, board("aa552b"), X, n=24, k=7)
                cyl(O, 0.113, 0.18, barn, X, n=12)
                cyl((s * 0.099, 0, 0), 0.069, 0.058, steel, X, n=10)
                for j in range(12):
                    a = j * P / 6
                    stick(
                        (0, 0, 0),
                        (0, 0.351 * cos(a), 0.351 * sin(a)),
                        0.026,
                        caramel,
                        0.016,
                        n=7,
                    )
                round_post(O, 0.411, 0.127, X)
            motion(key, "x")
    for s in sides:
        for i, y in enumerate(row(5, 0.876)):
            box((0.924 * s, y, 1.006), (0.093, 0.098, 0.741), barn, 0.008)
            box((0.924 * s, y, 0.836), (0.109, 0.124, 0.257), gun, 0.009)
            for z in [1.084, 1.286]:
                cyl((0.976 * s, y, z), 0.019, 0.031, brass, X, n=6)
        for z in [0.963, 1.183]:
            box((s * 0.875, 0, z), (0.061, 3.633, 0.17), vary(caramel), 0.009)
        blocker((s * 0.909, 0, 1.091), (0.113, 3.646, 0.558))
        box((s * 0.824, -1.818, 1.236), (0.109, 0.102, 0.988), barn, 0.01)
    for j in range(4):
        box(
            (0, -1.768, 0.921 + 0.224 * j),
            (1.722, 0.078, 0.196),
            tone(caramel, 1 - 0.037 * j),
            0.009,
        )
    blocker((0, -1.797, 1.244), (1.729, 0.103, 0.899))
    hinge = (0, 1.951, 0.854)
    for s in sides:
        cyl((0.866 * s, 1.951, 0.854), 0.049, 0.179, gun, X, n=10)
        box((s * 0.89, 1.909, 0.801), (0.086, 0.17, 0.135), gun, 0.011)
    with part("Tailboard", hinge):
        cyl(hinge, 0.039, 1.546, steel, X, n=10)
        for j in range(3):
            box((0, 1.963, 0.987 + 0.194 * j), (1.633, 0.062, 0.159), caramel, 0.012)
        for x in [-0.613, 0.613]:
            box((x, 1.99, 1.12), (0.083, 0.058, 0.559), gun, 0.009)
            disk((x, 2.031, 1.221), 0.052, 0.041, vermilion, n=10)
        blocker((0, 1.979, 1.143), (1.632, 0.088, 0.555))
    motion("Tailboard", "x", [-96, 0])
    with part("Bales", (0, 0, 0.812)):
        for j, (x, y) in enumerate(
            [(0, -1.103), (0, -0.032), (0, 1.039), (0.026, -0.611), (0.006, 0.461)]
        ):
            z = 0.81775 + 0.548 * (j >= 3)
            bale(
                (x, y, z),
                1.474,
                1.021,
                0.533,
                [wheat, "db9d37", "e4ad48", "efb74c", "e5a93c"][j],
                37,
            )
        blocker((0, 0, 1.098), (1.477, 3.116, 0.564))
        blocker((0, 0, 1.61), (1.475, 2.091, 0.542))
    note(
        clearance=wheels + ["Tailboard"],
        wheel_radius=0.412,
        display_pose={"Tailboard": -90},
        wagon=dict(
            near="FrontLoad",
            far="RearLoad",
            stock="Bales",
            loads=list(range(261, 270)),
            span=[1.621, 1.626],
        ),
    )


def manger():
    edit(
        "Cut the rack into two inclined combs with an open trough between. A loose swath of hay rests at the bottom and long stalks escape between the battens. Cross feet now end in broad shoes."
    )
    for x in [-1.078, 0, 1.078]:
        for s in sides:
            beam(
                (x, 0.507 * s, 0.057),
                (x, -0.612 * s, 1.441),
                0.109,
                board("985631"),
                0.01,
            )
            box((x, 0.509 * s, 0.041), (0.199, 0.246, 0.082), caramel, 0.014)
            blocker((x, 0, 0.735), (0.106, 0.111, 1.773), (0.677 * s, 0, 0))
        cyl((x, 0, 0.694), 0.047, 0.174, iron, X, n=7)
    for s in sides:
        for z, y in [(0.746, 0.107), (1.412, 0.612)]:
            box((0, y * s, z), (2.417, 0.163, 0.127), board("aa6537"), 0.009)
        for x in row(13, 0.176):
            beam((x, 0.084 * s, 0.748), (x, 0.622 * s, 1.387), 0.051, caramel, 0.007)
            disk((x, 0.702 * s, 1.401), 0.014, 0.029, iron, n=8)
        blocker((0, 0.354 * s, 1.077), (2.397, 0.114, 0.878), (-0.674 * s, 0, 0))
    box((0, 0, 0.823), (2.283, 0.287, 0.078), plank, 0.009)
    with part("Feed", (0, 0, 0.916)):
        press(
            O,
            [
                (0.846, 2.149, 0.181, 0.067),
                (0.994, 2.221, 0.476, 0.094),
                (1.314, 2.256, 0.963, 0.153),
                (1.481, 2.137, 0.932, 0.164),
                (1.598, 1.973, 0.663, 0.198),
            ],
            "Oecc05a",
        )
        for i, x in enumerate(row(13, 0.168)):
            ell(
                (x, 0.115 * sin(i * 3.733), 1.419),
                (0.194, 0.433, 0.195 + 0.107 * sin(i * 2.716)),
                vary("Of7cc69", 0.091),
                (0.281 * sin(i), 0.223 * cos(i), 0.08),
                n=9,
                m=5,
                q=0.744,
            )
        for i in range(101):
            q = V((spread(-1.06, 1.06), spread(-0.36, 0.36), 1.5))
            d = rad(2.3999 * i, spread(0.09, 0.273), spread(0.131, 0.304))
            tube(
                [q, q + d * 0.7 + V((0, 0, 0.082)), q + d],
                [0.023, 0.016, 0.004],
                vary("ecb452", 0.191),
                n=5,
            )
        for s in sides:
            for x in row(12, 0.177):
                straw_fan((x, s * 0.383, 1.327), (0.13, s, -0.376), 0.352, 0.061, 4)
    socket("Feed", (0, 0, 1.536))


def pasture_rail():
    edit(
        "Split three irregular rails between capped, pointed posts. Each end has a join marker. Adjacent bays reuse the post already in place. Low nails and a leaning brace appear on opposite faces."
    )
    width = 3.414
    fence_marks(width)
    for s, k in zip(sides, ["L", "R"]):
        p = (s * width / 2, 0, 0)
        with part("Post" + k, p), at(p):
            press(
                O,
                [
                    (0, 0.203, 0.233, 0.031),
                    (1.31, 0.193, 0.221, 0.023),
                    (1.395, 0.12, 0.132, 0.011),
                    (1.468, 0.047, 0.052, 0.009),
                ],
                board("834831"),
                n=2,
            )
            box((0, 0, 0.142), (0.224, 0.261, 0.284), board("66432d"), 0.011)
            blocker((0, 0, 0.706), (0.205, 0.238, 1.412))
    for i, z in enumerate([0.379, 0.774, 1.161]):
        # Slightly waney edge on the tops of the boards.
        points = []
        for x in [-1.674, -1.13, -0.341, 0.613, 1.1, 1.674]:
            bottom = z + 0.024 * cos(i * 13 + x * 1.7)
            points.append(
                [
                    (x, -0.059, bottom - 0.067),
                    (x, 0.055, bottom - 0.06),
                    (x, 0.055, bottom + 0.072),
                    (x, -0.059, bottom + 0.088),
                ]
            )
        skin(points, [caramel, board("b87544"), board("a95f32")][i], flat=True)
        blocker((0, 0, z), (3.241, 0.118, 0.151))
        for s in sides:
            for t in sides:
                disk((s * 1.581, 0.061 * t, z), 0.018, 0.023, gun, n=7)
    beam(
        (-1.564, 0.098, 0.321),
        (1.592, 0.098, 1.196),
        (0.108, 0.098),
        board("cf8858"),
        0.006,
    )
    for x, z in [(-1.561, 0.351), (1.551, 1.181)]:
        disk((x, 0.151, z), 0.022, 0.027, iron, n=8)


def corn_bin():
    edit(
        "Extended the hopper to an open grain throat and a sliding cutoff plate with a return handle. Raised the funnel between braced uprights for filling sacks. The caged ladder and sight glass follow the wall curvature."
    )
    c = "M8ba3a3"
    for i in range(4):
        with at(rot=(0, 0, P * i / 2)):
            x = 0.819
            box((x, x, 0.063), (0.298, 0.281, 0.126), gun, 0.011)
            box((x, x, 1.399), (0.121, 0.118, 2.674), gun, 0.012)
            blocker((x, x, 1.391), (0.131, 0.136, 2.767))
            for t in sides:
                beam(
                    (x, x, 0.157),
                    (t * 0.058, x, 2.116) if t < 0 else (x, 0.159, 2.139),
                    0.069,
                    gun,
                    0.01,
                )
            box((0, x, 2.062), (1.677, 0.101, 0.139), gun, 0.006)
    turned(
        O,
        [
            (0.211, 1.042),
            (0.241, 1.277),
            (1.046, 2.07),
            (1.146, 2.309),
            (1.146, 3.896),
            (0.176, 4.287),
            (0.131, 4.278),
            (0.957, 3.827),
            (0.94, 2.21),
            (0.136, 1.187),
            (0.151, 1.042),
        ],
        c,
        n=20,
        closed=True,
    )
    for j in range(7):
        z = 2.297 + 0.243 * j
        ring((0, 0, z), 1.146, 0.034, gun if j in (0, 6) else steel, n=20, k=6)
    for j in range(10):
        a = T * j / 10
        stick(rad(a, 1.159, 2.283), rad(a, 1.159, 3.813), 0.018, steel, n=6)
    turned(
        O,
        [(1.227, 3.866), (1.239, 3.957), (0.319, 4.399), (0.201, 4.409)],
        carmine,
        n=20,
    )
    for j in range(10):
        stick(
            rad(j * P / 5, 1.23, 3.952),
            rad(j * P / 5, 0.309, 4.396),
            0.024,
            "Md25033",
            n=6,
        )
    cyl((0, 0, 4.458), 0.29, 0.118, gun, n=16)
    round_post((0, 0, 3.201), 1.135, 2.012)
    for z, r in [(1.276, 0.231), (1.682, 0.586), (1.989, 0.852)]:
        round_post((0, 0, z), r, 0.292)
    for s in sides:
        for z in [2.303, 3.829]:
            stick((s * 0.221, -1.117, z), (s * 0.221, -1.414, z), 0.028, gun, n=6)
        cyl((s * 0.221, -1.396, 2.172), 0.028, 4.344, gun, n=8)
        box((s * 0.274, -0.11, 0.992), (0.069, 0.781, 0.133), gun, 0.007)
    for z in [0.296 * i for i in range(1, 15)]:
        cyl((0, -1.395, z), 0.026, 0.466, steel, X, n=7)
    for z in [2.306, 2.939, 3.546, 4.176]:
        arc((0, -1.32, z), 0.412, 0.023, silo, P, T, Z, n=12, k=6)
    for a in [P, P * 1.5, T]:
        p = V((0, -1.32, 0)) + rad(a, 0.412)
        stick((p[0], p[1], 2.29), (p[0], p[1], 4.195), 0.019, gun, n=6)
        if a != P * 1.5:
            for h in [2.306, 4.176]:
                stick((p[0], p[1], h), (p[0] * 0.51, -1.393, h), 0.02, gun, n=6)
    blocker((0, -1.377, 2.168), (0.466, 0.07, 4.299))
    with at(O, (0, 0, -0.691)):
        box((0, -1.14, 3.072), (0.191, 0.096, 1.071), gun, 0.023)
        box((0, -1.19, 3.076), (0.137, 0.035, 0.946), "2d3c43", 0.009)
        box((0, -1.207, 2.918), (0.071, 0.021, 0.622), gold, 0.006)
        for z in row(7, 0.126):
            box((0.051, -1.212, 3.072 + z), (0.063, 0.018, 0.013), bone, 0.002)
    for z in [0.922, 1.064]:
        with at((0, 0, z)):
            cutout(
                round_rect(0, 0, 0.604, 0.497, 0.038),
                [oval(0, 0, 0.148, n=14)],
                0.051,
                gun,
            )
    with part("Slide", (0, 0, 0.993)):
        box((0, 0, 0.991), (0.466, 0.471, 0.051), carmine, 0.007)
        tube(
            [
                (-0.177, -0.201, 0.988),
                (-0.154, -0.404, 0.991),
                (0.154, -0.404, 0.991),
                (0.177, -0.201, 0.988),
            ],
            0.026,
            iron,
            n=8,
        )
        socket("Handle", (0, -0.403, 0.986))
        blocker((0, 0, 0.991), (0.464, 0.456, 0.046))
    motion("Slide", "z", [0, 0.407], "slide")
    socket("Sack", O)
    socket("Outlet", (0, 0, 0.896))
    note(clearance=["Slide"], display_pose={"Slide": 0.397})


def pumpmill():
    edit(
        "Fanned sixteen pitched vanes between two rim hoops. The swept weather tail carries the ranch buttercup. Built a cross-braced, tapered steel tower around the pump riser with a service landing, an access ladder and feet."
    )

    def leg(z):
        return 0.971 - z * 0.113

    for k in range(4):
        with at(rot=(0, 0, P * k / 2)):
            x = leg(0)
            box((x, x, 0.099), (0.349, 0.354, 0.198), "Q9b8e77", 0.021)
            p = (x, x, 0.102)
            q = (leg(6.184), leg(6.184), 6.184)
            beam(p, q, 0.111, gun, 0.008)
            box_span(p, q, 0.106)
            for j in range(5):
                lo = 0.187 + j * 1.149
                hi = lo + 1.159
                stick(
                    (leg(lo), leg(lo), lo), (-leg(hi), leg(hi), hi), 0.028, steel, n=6
                )
                stick((-leg(lo), leg(lo), lo), (leg(hi), leg(hi), hi), 0.028, silo, n=6)
                box((0, leg(hi), hi), (leg(hi) * 2 + 0.054, 0.071, 0.071), gun, 0.006)
    for j in range(15):
        z = 0.31 + j * 0.318
        stick((-0.351, leg(z), z), (0.351, leg(z), z), 0.023, gun, n=7)
    for x in [-0.308, 0.308]:
        stick((x, 0.953, 0.051), (x, leg(4.935), 4.922), 0.031, gun)
        for z in [1.227, 2.485, 3.511, 4.771]:
            stick(
                (x, leg(z), z), (0.94 * x / 0.308 * leg(z), leg(z), z), 0.024, gun, n=6
            )
    for s in sides:
        box((s * 0.392, 0, 4.839), (0.131, 1.332, 0.094), gun, 0.009)
    for y in row(7, 0.193):
        box((0, y, 4.918), (1.321, 0.185, 0.083), board("b47647"), 0.012)
    box((0, 0, 6.031), (0.697, 0.697, 0.119), gun, 0.012)
    cyl((0, 0, 3.13), 0.058, 6.181, iron, n=10)
    turned(
        O,
        [
            (0.23, 0),
            (0.249, 0.119),
            (0.109, 0.312),
            (0.116, 0.858),
            (0.191, 0.891),
            (0.124, 1.028),
        ],
        deli,
        n=10,
    )
    tube(
        [(0, 0, 0.798), (0, -0.501, 0.797), (0, -0.559, 0.741), (0, -0.569, 0.608)],
        0.064,
        deli,
    )
    h = 6.426
    disk((0, 0, h), 0.267, 0.698, silo, n=14)
    disk((0, -0.533, h), 0.097, 0.457, gun, n=14)
    cyl((0, 0, 6.162), 0.183, 0.329, gun, n=12)
    a = Print(line_red, 256, 128)
    for j in range(5):
        q = j * T / 5 + P / 2
        a.disk("ffd265", 61 + 11.4 * cos(q), 50 + 20 * sin(q), 10.44, 16)
    a.disk(barn, 61, 50, 6.79, 10.593)
    a.line(bone, 4.31, (0, 30), (40, 30))
    a.line(bone, 4.31, (0, 70), (40, 70))
    for t in sides:
        beam((0, 0.129, h), (0, 2.55, h + t * 0.284), 0.061, gun, 0.007)
    plate(
        (0, 2.147, h),
        1.891,
        1.181,
        0.06,
        0.043,
        carmine,
        loop=round_loop(
            [
                (-0.81, -0.182),
                (0.531, -0.577),
                (0.92, -0.534),
                (0.803, 0.003),
                (0.921, 0.534),
                (0.531, 0.577),
                (-0.81, 0.182),
            ],
            0.081,
        ),
        back=(0, 0, 100, 100),
        rot=SIDE,
    )
    with part("Windmill", (0, -0.934, h)), at((0, -0.934, h), axes(F)):
        cyl(O, 0.262, 0.342, carmine, n=20)
        cyl((0, 0, 0.177), 0.163, 0.104, bone, n=14)
        cyl((0, 0, 0.224), 0.079, 0.077, brass, n=6)
        for r in [0.707, 1.659]:
            ring((0, 0, -0.052), r, 0.033, gun, n=32, k=6)
        for j in range(16):
            with at(rot=(0, 0, T * j / 16)):
                tube(
                    [(0.181, 0, -0.054), (0.663, 0, -0.067), (1.843, 0, -0.081)],
                    0.029,
                    gun,
                    n=6,
                )
                for lo, hi, col in [
                    (0.688, 1.532, steel),
                    (1.532, 1.683, bone),
                    (1.683, 1.929, carmine),
                ]:

                    def section(r):
                        return [
                            (r, -0.162 * r, -0.113),
                            (r, -0.018 * r, -0.071),
                            (r, 0.11 * r, 0.014),
                            (r, 0.147 * r, 0.119),
                        ]

                    surface(
                        [section(lo), section(hi)],
                        col,
                        reverse=True,
                        back=tone(col, 0.812),
                        thickness=0.026,
                    )
        round_post(O, 1.934, 0.174, Z)
    motion("Windmill", "z")
    note(clearance=["Windmill"])


def honey_stand():
    from fieldwork import bee

    edit(
        "Built three hives of different heights with open entrances and landing boards. Individual roofs lift from the frame bars. A pressed comb emblem, two resting bees and contrasting entry colours distinguish the colonies."
    )
    for s in sides:
        for t in sides:
            box((s * 1.214, t * 0.313, 0.227), (0.113, 0.128, 0.454), plank, 0.012)
            box((s * 1.214, t * 0.313, 0.034), (0.156, 0.177, 0.068), iron, 0.011)
            blocker((s * 1.214, t * 0.31, 0.218), (0.108, 0.125, 0.435))
        box((0, 0.313 * s, 0.373), (2.89, 0.117, 0.141), board("8a5832"), 0.011)
    lids = []
    for j, x in enumerate(row(3, 0.938)):
        n = [3, 4, 2][j]
        with at((x, 0, 0.431)):
            color = [board("288274"), board("da8832"), board("40769b")][j]
            box((0, 0, 0.071), (0.822, 0.809, 0.126), plank, 0.013)
            box((0, -0.483, 0.06), (0.769, 0.209, 0.047), board("e9b764"), 0.011)
            for s in sides:
                box((0.329 * s, -0.479, 0.092), (0.098, 0.246, 0.051), color, 0.009)
            box((0, -0.413, 0.131), (0.558, 0.044, 0.077), ink, 0.011)
            for k in range(n):
                z = 0.251 + 0.246 * k
                c = [color, board("ffe2a2"), color, board("ffbe43")][k]
                for t in sides:
                    box((0, 0.372 * t, z), (0.808, 0.061, 0.2464), c, 0.011)
                    box((0.381 * t, 0, z), (0.059, 0.713, 0.2464), c, 0.009)
                    flat_panel(
                        (0.417 * t, -0.031, z + 0.041),
                        0.061,
                        0.237,
                        0.037,
                        0.021,
                        board("82491d"),
                        X,
                    )
                    box(
                        (0, t * 0.402, z + 0.099),
                        (0.767, 0.052, 0.017),
                        tone(c, 0.78),
                        0.004,
                    )
            h = 0.1274 + 0.246 * n
            blocker((0, 0, 0.5 * h), (0.809, 0.793, h))
            box((0, 0, h - 0.113), (0.729, 0.721, 0.061), board("98632c"))
            for x1 in row(8, 0.086):
                box((x1, 0, h - 0.061), (0.049, 0.727, 0.101), board("fbce77"), 0.008)
            disk((0, -0.412, 0.511), 0.102, 0.024, gun, b=0.004, n=6)
            disk((0, -0.426, 0.511), 0.081, 0.016, gold, b=0.003, n=6)
            disk((0, -0.441, 0.511), 0.042, 0.021, board("803d23"), n=6)
            key = "Roof%d" % (j + 1)
            with part(key, (0, 0, h)):
                press(
                    (0, 0, h),
                    [
                        (0.002, 0.891, 0.908, 0.024),
                        (0.066, 0.901, 0.912, 0.026),
                        (0.112, 0.819, 0.84, 0.031),
                    ],
                    deli if j != 2 else gun,
                    n=2,
                )
                box((0, 0, h + 0.151), (0.32, 0.186, 0.089), board("a66638"), 0.018)
                blocker((0, 0, h + 0.054), (0.881, 0.891, 0.099))
            motion(key, "y", [0, 0.461], "slide")
            lids.append(key)
            socket("Hive%d" % (j + 1), (0, 0, h))
            if j != 1:
                bee((0.184 * (-1) ** j, -0.522, 0.121), 1.681 if j else -0.711)
    note(clearance=lids, display_pose={"Roof2": 0.383})
