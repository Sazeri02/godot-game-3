"""Riverton Quay. Keep the tide datum independent of the fixed deck.
All buoyancy markers refer to the still water plane through the object."""

from commons import *
from harbour import buoy, tied_bitt
from lamplight import pool
from math import asin

quay_iron = "M294150"
flare_red = "Mc83222"
hull_red = "99271e"
float_white = "Jffefcf"
hemp = "d8a75e"


def bitts():
    edit(
        "Recast the mooring posts on one flanged bedplate with recessed feet. The line makes a figure of eight with one crossing above the other. Added a five-tonne mark, painted caps and a protected lead for attaching a line."
    )
    press(
        O,
        [
            (0, 1.689, 0.863, 0.171),
            (0.069, 1.689, 0.863, 0.171),
            (0.092, 1.622, 0.793, 0.136),
            (0.118, 1.59, 0.781, 0.135),
        ],
        quay_iron,
        n=4,
    )
    blocker((0, 0, 0.062), (1.656, 0.823, 0.124))
    for s in sides:
        for x in [-0.639, 0, 0.639]:
            cyl((x, 0.311 * s, 0.124), 0.056, 0.024, gun, n=10)
            cyl((x, 0.311 * s, 0.142), 0.037, 0.031, steel, n=6)
        x = s * 0.406
        turned(
            (x, 0, 0),
            [
                (0.266, 0.109),
                (0.26, 0.162),
                (0.196, 0.207),
                (0.177, 0.315),
                (0.177, 0.652),
                (0.214, 0.743),
                (0.276, 0.762),
                (0.276, 0.796),
            ],
            quay_iron,
            18,
        )
        turned(
            (x, 0, 0),
            [(0.274, 0.789), (0.249, 0.831), (0.128, 0.848), (0.076, 0.849)],
            "Meda626",
            18,
        )
        for a in range(6):
            p = rad(a * T / 6, 0.238, 0.154) + V((x, 0, 0))
            stick(p, p + rad(a * T / 6, -0.059, 0.09), 0.019, quay_iron, n=6)
        round_post((x, 0, 0.462), 0.219, 0.711)
    # The tangents cross between the two posts.
    r = 0.229
    theta = asin(r / 0.406)
    start = P / 2 + theta
    rope = []
    for s in [-1, 1]:
        for j in range(27):
            a = -start + j * (T - 2 * theta) / 26
            rope.append(
                (s * (0.406 + r * cos(a)), r * sin(a), 0.31 if s == -1 else 0.419)
            )
    # join top of left to bottom of right and vice versa at separate heights
    for j in range(27):
        rope[j] = (rope[j][0], rope[j][1], 0.317 + 0.168 * j / 26)
        rope[j + 27] = (rope[j + 27][0], rope[j + 27][1], 0.484 - 0.167 * j / 26)
    tube(rope, 0.054, hemp, n=9, loop=True)
    for j in range(2):
        a = V(rope[j * 27 + 21])
        b = V(rope[j * 27 + 17])
        for t in range(4):
            ring(V(rope[j * 27 + 18 + t]), 0.054, 0.007, "985128", b - a, n=9, k=4)
    a = Print("ddaa44", 256, 128)
    a.text(quay_iron, "5 T", 50, 49, 68, 57)
    plate((0, -0.433, 0.051), 0.227, 0.089, 0.021, 0.011, brass, bevel=0.003)
    socket("Line", (-0.399, -0.232, 0.492))


def red_twelve():
    edit(
        "Built a red channel buoy with a hemispherical heel, anti-chafe belt, reflector stripe and cone topmark. Number 12 reads on both sides. Four cage struts shelter an independently lit Fresnel lens above the battery hatch."
    )
    turned(
        O,
        [
            (0.167, -0.481),
            (0.406, -0.398),
            (0.687, -0.197),
            (0.844, -0.047),
            (0.891, 0.134),
            (0.877, 0.301),
            (0.754, 0.479),
            (0.481, 0.513),
        ],
        hull_red,
        n=24,
        shade=lambda a, r, z, j: [
            quay_iron,
            hull_red,
            "Ma82c21",
            flare_red,
            flare_red,
            flare_red,
            "Md83b25",
            "Md8442e",
        ][j],
    )
    ring((0, 0, 0.203), 0.878, 0.051, gun, n=28, k=7)
    turned(
        O,
        [(0.862, 0.311), (0.876, 0.311), (0.821, 0.395), (0.802, 0.395)],
        float_white,
        24,
        closed=True,
    )
    ring((0, 0, -0.544), 0.137, 0.046, iron, Y, n=18, k=7)
    socket("Anchor", (0, 0, -0.544))
    socket("Waterline", O)
    round_post((0, 0, 0.088), 0.876, 0.682)
    for a in range(4):
        t = a * T / 4 + P / 4
        start = rad(t, 0.432, 0.477)
        end = rad(t, 0.191, 2.108)
        stick(start, end, 0.038, flare_red, 0.026, n=8)
        cyl(start + V((0, 0, 0.074)), 0.071, 0.101, quay_iron, n=8)
        ring(rad(t, 0.642, 0.511), 0.082, 0.018, brass, rad(t), n=11, k=5)
    for z, r in [(0.816, 0.39), (1.479, 0.288), (1.613, 0.264), (2.083, 0.194)]:
        ring((0, 0, z), r, 0.027, float_white if z == 1.479 else flare_red, n=16, k=6)
    cyl((0, 0, 0.705), 0.241, 0.411, quay_iron, n=14)
    cyl((0, 0, 0.908), 0.256, 0.057, brass, n=14)
    cyl((0, 0, 1.266), 0.076, 0.679, quay_iron, n=10)
    buoy_color = "b82e1e"
    a = Print(buoy_color, 256, 192)
    a.rect(bone, 50, 50, 95, 94, 6)
    a.rect(buoy_color, 50, 50, 91, 89, 3)
    a.text(bone, "12", 50, 51, 66, 69)
    for s in sides:
        plate(
            (0, s * 0.258, 1.094),
            0.578,
            0.454,
            0.046,
            0.041,
            flare_red,
            rot=mat((P / 2, 0, 0 if s < 0 else P)),
        )
    round_post((0, 0, 1.328), 0.237, 1.62)
    for z in [1.602, 2.046]:
        cyl((0, 0, z), 0.195, 0.091, quay_iron, n=16)
    with part("Signal", (0, 0, 1.828)):
        turned(O, [(0.144, 1.643), (0.149, 1.946), (0.142, 2.049)], "Xff4521", n=15)
        for j in range(5):
            ring((0, 0, 1.69 + j * 0.062), 0.149, 0.013, "Xff8d31", n=16, k=5)
        bulb("Beacon", (0, 0, 1.843), "ff4216", 2.21, 5.72)
    cyl((0, 0, 2.141), 0.069, 0.214, brass, n=12)
    turned(
        O,
        [(0.346, 2.227), (0.392, 2.255), (0.39, 2.321), (0.067, 2.884), (0.037, 2.908)],
        flare_red,
        n=18,
    )
    ring((0, 0, 2.283), 0.382, 0.018, "Me14424", n=18, k=5)
    round_post((0, 0, 2.491), 0.231, 0.62)
    note(afloat="Waterline")


def fenders():
    edit(
        "Hung three used road tyres at staggered heights. Each tyre has a recessed bead, interrupted sidewall lettering bars, shoulder wear and a doubled rope sling through its centre. The Quay peg lies on the top back edge of the mounting timber."
    )
    y = -0.238
    box((0, 0, 1.489), (3.633, 0.269, 0.282), board("75513b"), 0.021)
    blocker((0, 0, 1.49), (3.636, 0.271, 0.281))
    for x in [-1.611, -0.619, 0.616, 1.611]:
        box((x, -0.137, 1.494), (0.121, 0.035, 0.231), "M565c57", 0.009)
        for z in [1.439, 1.549]:
            disk((x, -0.158, z), 0.031, 0.033, steel, n=6)
    socket("Quay", (0, 0.199, 1.63))
    for x in [-1.499, 0, 1.499]:
        box((x, 0.163, 1.474), (0.228, 0.072, 0.217), gun, 0.008)
    for j, x in enumerate(row(3, 1.155)):
        z = [0.638, 0.505, 0.708][j]
        with at((x, y, z), axes(F) @ mat((0, 0, j * 1.69))):
            turned(
                O,
                [
                    (0.274, -0.091),
                    (0.349, -0.119),
                    (0.446, -0.107),
                    (0.479, -0.083),
                    (0.482, 0.069),
                    (0.455, 0.093),
                    (0.362, 0.128),
                    (0.274, 0.097),
                    (0.263, 0.082),
                    (0.263, -0.082),
                ],
                rubber,
                n=28,
                closed=True,
            )
            round_post(O, 0.478, 0.227)
            for s in sides:
                ring((0, 0, 0.112 * s), 0.309, 0.012, tire, n=26, k=4)
                for i in range(17):
                    a = i * T / 17
                    box(
                        rad(a, 0.477, 0.046 * s),
                        (0.041, 0.119, 0.085),
                        tire,
                        0.008,
                        (0.211 * s, 0, a),
                    )
            for m in [0, P]:
                for k in range(6):
                    a = m + (k - 2.5) * 0.1
                    box(
                        rad(a, 0.375, 0.124),
                        (0.057, 0.023, 0.011),
                        ["685e4c", "5f6260", "786e56"][j],
                        0.003,
                        (0, 0.13, a),
                    )
        for dx in [-0.036, 0.036]:
            with at((x + dx, 0, 0)):
                path = [
                    (0, -0.133, 1.582),
                    (0, -0.152, 1.259),
                    (0, -0.202, z + 0.521),
                    (0, -0.308, z + 0.49),
                    (0, -0.374, z + 0.412),
                    (0, -0.382, z + 0.283),
                    (0, -0.326, z + 0.222),
                    (0, -0.184, z + 0.226),
                    (0, -0.106, z + 0.311),
                    (0, -0.061, z + 0.615),
                    (0, 0.123, 1.322),
                    (0, 0.161, 1.379),
                    (0, 0.166, 1.614),
                    (0, 0.101, 1.665),
                    (0, -0.112, 1.665),
                    (0, -0.157, 1.61),
                ]
                tube(path, 0.035, hemp, n=7, loop=True)
        for k in range(3):
            ring((x, -0.123, 1.244 + 0.033 * k), 0.081, 0.016, "b4732c", Z, n=10, k=5)


def trammel():
    edit(
        "Hung a diamond net in a catenary between braced, capped posts. Added orange cork floats, small lead weights, a bundled patch of net and contrasting repaired twine on one lower corner."
    )
    for s in sides:
        x = s * 1.867
        box((x, 0, 1.47), (0.137, 0.158, 2.94), board("ad6e3d"), 0.012)
        blocker((x, 0, 1.471), (0.147, 0.158, 2.942))
        box((x, 0, 0.066), (0.213, 1.193, 0.132), board("784124"), 0.018)
        blocker((x, 0, 0.057), (0.216, 1.192, 0.114))
        for t in sides:
            a, b = (x, t * 0.523, 0.103), (x, 0, 0.713)
            beam(a, b, 0.081, board("875339"), 0.009)
            box_span(a, b, 0.082)
        box((x, 0, 2.891), (0.182, 0.201, 0.154), pool, 0.014)
        for k in range(4):
            ring((x, 0, 2.541 + k * 0.049), 0.108, 0.032, hemp, n=11, k=5)
        for z in [0.239, 1.137]:
            cyl((x, 0, z), 0.033, 0.169, steel, X, n=8)
    w, h = 23, 10

    def coord(i, j):
        a = 2 * i / w - 1
        b = j / h
        return V(
            (
                a * 1.86,
                0.117 * (1 - b) * sin(6 * a + 2 * b) - 0.173,
                2.636 - 1.653 * (1 - b) - (0.334 + 0.211 * (1 - b)) * (1 - a * a),
            )
        )

    for j in [0, h]:
        tube([coord(i, j) for i in range(w + 1)], 0.031, hemp if j else "294e4d", n=7)
        for s in [0, w]:
            q = coord(s, j)
            stick(q, (q.x, 0.039, q.z), 0.024, hemp, n=6)
    for i in [0, w]:
        tube([coord(i, j) for j in range(h + 1)], 0.018, hemp, n=6)
    for sign in sides:
        for n in range(-h, w + h + 1, 2):
            line = [
                coord(n + sign * j, j) for j in range(h + 1) if 0 <= n + sign * j <= w
            ]
            if len(line) < 2:
                continue
            tube(
                line,
                0.012,
                "b95d2b" if n < 0 and sign == 1 and n > -6 else "205b58",
                n=4,
            )
    for k in range(1, w, 2):
        p = coord(k, h)
        with at(p, axes(coord(k + 1, h) - coord(k - 1, h))):
            turned(
                O,
                [
                    (0.044, -0.112),
                    (0.082, -0.087),
                    (0.096, -0.039),
                    (0.096, 0.041),
                    (0.082, 0.087),
                    (0.044, 0.112),
                ],
                ["df6025", "eed9b3"][int(k % 6 == 3)],
                n=9,
            )
        cyl(coord(k, 0), 0.049, 0.123, "M485358", X, n=7)
    for s in range(4):
        with at((1.866, -0.127, 0.787)):
            ring((0, -0.021 * s, -0.187), 0.287, 0.03, lagoon, F, n=15, k=6)
    tube(
        [
            (1.871, 0, 0.773),
            (1.874, -0.236, 0.693),
            (1.866, -0.259, 0.429),
            (1.877, -0.137, 0.28),
            (1.869, 0, 0.296),
        ],
        0.023,
        hemp,
        n=6,
    )


def lobster_pot():
    edit(
        "Bent four oak hoops over slats with open gaps. Wove two inward funnels, bound the corners, and hinged the three top battens over an access hole. One striped cork trails on a line beside the runner."
    )
    for x in row(7, 0.164):
        box((x, 0, 0.127), (0.143, 1.519, 0.081), board("b47844"), 0.012)
    for y in [-0.556, 0.553]:
        box((0, y, 0.046), (1.211, 0.136, 0.092), board("784331"), 0.009)
    blocker((0, 0, 0.091), (1.184, 1.539, 0.181))
    hoop = 0.563
    for j, y in enumerate([-0.69, -0.244, 0.244, 0.69]):
        path = [
            (0.563 * cos(a * P / 18), y, 0.164 + hoop * sin(a * P / 18))
            for a in range(19)
        ]
        strip(path, 0.082, 0.054, board("c1834b"), Y)
        if j in (1, 2):
            for t in sides:
                cyl((0.564 * t, y, 0.237), 0.027, 0.15, steel, X, n=7)
    for s in sides:
        for j in range(5):
            a = 0.068 + 0.242 * j
            p = (s * 0.599 * cos(a), 0, 0.171 + 0.599 * sin(a))
            with at(p, (0, -a * s, 0)):
                box(
                    O,
                    (0.056, 1.548, 0.102),
                    board("a96138" if j % 3 else "ce914e"),
                    0.008,
                )
                for y in [-0.689, 0.689]:
                    cyl((s * 0.031, y, 0), 0.015, 0.019, gun, X, n=7)
            if not j % 2:
                blocker(p, (0.129, 1.528, 0.179), (0, -a * s, 0))

        # The funnel is laced to the arch and to the deck below.
        def funnel(j, t):
            a = j * T / 18
            hole = rad(a, 0.135)
            outer = V(
                (0.544 * cos(a), 0, max(-0.223, min(0.334, 0.547 * sin(a) - 0.206)))
            )
            if j >= 9:
                outer = V((-0.535 + 1.07 * (j - 9) / 9, 0, -0.223))
            elif j in (1, 2, 7, 8):
                outer.x *= 0.979
            return outer.lerp(V((hole.x, 0, hole.y)), t) + V(
                (0, s * (0.693 - 0.331 * t), 0.406)
            )

        for k in range(18):
            stick(funnel(k, 0), funnel(k, 1), 0.012, "387368", 0.009, n=5)
        for t in [0, 0.377, 0.691, 1]:
            tube(
                [funnel(k, t) for k in range(18)],
                0.013 if t < 1 else 0.022,
                lagoon,
                n=6,
                loop=True,
            )
    p = (-0.233, 0, 0.828)
    for s in sides:
        box((-0.305, s * 0.533, 0.759), (0.061, 0.062, 0.181), quay_iron, 0.009)
        box((-0.266, s * 0.533, 0.828), (0.071, 0.061, 0.028), quay_iron, 0.005)
        cyl((p[0], s * 0.529, p[2]), 0.017, 0.094, brass, Y, n=9)
    with part("Hatch", p):
        for x in [-0.149, 0, 0.149]:
            box((x, 0, 0.792), (0.121, 1.472, 0.046), board("d8a361"), 0.009)
        for s in sides:
            box(
                (-0.01, 0.435 * s, 0.838), (0.469, 0.092, 0.051), board("a9562f"), 0.008
            )
            cyl((-0.233, 0.435 * s, 0.828), 0.047, 0.077, quay_iron, Y, n=10)
        with at((0.113, 0, 0.811), SIDE):
            arc(O, 0.081, 0.017, hemp, axis=Z, n=11, k=6)
        blocker((0, 0, 0.806), (0.427, 1.48, 0.078))
    motion("Hatch", "z", [0, 109])
    note(clearance=["Hatch"])
    socket("Catch", (0, 0, 0.168))
    tube(
        bez(
            [
                (0.561, 0.651, 0.241),
                (0.896, 0.571, 0.158),
                (0.942, 0.326, 0.018),
                (0.99, 0.174, 0.024),
            ],
            9,
        )
        + bez(
            [
                (0.99, 0.174, 0.024),
                (1.13, -0.169, 0.033),
                (0.996, -0.331, 0.069),
                (0.826, -0.478, 0.128),
            ],
            11,
        )[1:],
        0.023,
        hemp,
        n=6,
    )
    with at((0.823, -0.532, 0.163), (0, 1.09, -0.436)):
        turned(
            O,
            [
                (0.05, -0.228),
                (0.127, -0.106),
                (0.132, 0.071),
                (0.111, 0.154),
                (0.064, 0.21),
            ],
            "e65822",
            n=14,
        )
        cyl(O, 0.136, 0.091, float_white, n=14)
        ring((0, 0, 0.234), 0.051, 0.014, iron, Y, n=11, k=5)
    socket("Line", (0.574, 0.652, 0.241))


def minnow():
    edit(
        "Lofted a hollow double-skinned dinghy through eleven sections. Fitted an oak keel strip, lap seams, raised floorboards, two thwarts, stowed oars and a painted transom name. The boat rests upside down on padded trestles and can be lifted clear and righted at its waterline."
    )
    for s in sides:
        y = -0.571 if s == -1 else 0.849
        box((0, y, 0.599), (1.675, 0.169, 0.127), board("a15a33"), 0.018)
        blocker((0, y, 0.591), (1.674, 0.163, 0.146))
        for t in sides:
            a = V((0.743 * t, y, 0.037))
            b = V((0.421 * t, y, 0.604))
            beam(a, b, (0.101, 0.147), board("804224"), 0.011)
            box_span(a, b, 0.101, 0.147)
            box((a.x, y, 0.052), (0.174, 0.235, 0.104), gun, 0.013)
            box((0.567 * t, y, 0.687), (0.476, 0.173, 0.061), rubber, 0.011)
            disk((t * 0.428, y - 0.086, 0.593), 0.033, 0.032, gun, n=7)
        box((0, y, 0.249), (1.363, 0.117, 0.081), board("ae7041"), 0.008)
    for s in sides:
        box((s * 0.603, 0.101, 0.214), (0.087, 2.041, 0.121), board("895335"), 0.011)
        blocker((s * 0.603, 0.101, 0.214), (0.091, 2.041, 0.124))
    origin = V((0, 0, 1.496))
    with part("Dinghy", origin), at(origin, (0, P, 0)):
        stations = [
            (-1.864, 0.045, 0.183),
            (-1.728, 0.226, 0.139),
            (-1.497, 0.421, 0.076),
            (-1.107, 0.591, 0.042),
            (-0.613, 0.709, 0.016),
            (-0.11, 0.754, 0),
            (0.419, 0.733, 0),
            (0.853, 0.694, 0.014),
            (1.221, 0.627, 0.049),
            (1.479, 0.537, 0.083),
            (1.644, 0.41, 0.124),
        ]

        def hullpt(w, y, k, scale, height):
            return V((w * scale, y, height + k * (1 - height / 0.739)))

        panels = []
        laps = [[], [], [], []]
        for y, w, k in stations:
            profile = [
                (0.209, 0.063),
                (0.547, 0.127),
                (0.741, 0.227),
                (0.847, 0.338),
                (0.937, 0.506),
                (1, 0.731),
                (0.94, 0.731),
                (0.878, 0.503),
                (0.756, 0.313),
                (0.632, 0.232),
                (0.271, 0.169),
            ]
            side = [hullpt(w, y, k, u, z) for u, z in profile]
            panels.append(list(reversed(side)) + [V((-v.x, v.y, v.z)) for v in side])
            for n, i in enumerate([2, 3, 4, 5]):
                laps[n].append(side[i])
        skin(panels, gloss("398999"), flat=True)
        for s in sides:
            with at(scale=(s, 1, 1)):
                for j, line in enumerate(laps):
                    tube(
                        line,
                        (
                            ([0.0018, 0.007] + [[0.009, 0.014, 0.017][j]] * 9)
                            if j < 3
                            else 0.047
                        ),
                        ["225263", "e7eee0", bone, "c27a42"][j],
                        n=8,
                    )
                for y, w, k in stations[3:-2:2]:
                    rib = [
                        hullpt(w, y, k, u, z)
                        for u, z in [
                            (0.008, 0.164),
                            (0.281, 0.172),
                            (0.628, 0.234),
                            (0.747, 0.32),
                            (0.874, 0.506),
                            (0.932, 0.708),
                        ]
                    ]
                    strip(rib, 0.072, 0.031, board("925035"), Y)
        for i in (0, -1):
            y, w, k = stations[i]
            outline = [
                (0.209 * w, 0.063 + k * 0.915),
                (0.547 * w, 0.127 + k * 0.828),
                (0.741 * w, 0.227 + k * 0.693),
                (0.847 * w, 0.338 + k * 0.543),
                (0.937 * w, 0.506 + k * 0.315),
                (w, 0.726),
            ]
            poly(
                outline + [(-x, z) for x, z in reversed(outline)],
                -y,
                0.058,
                board("bd7c42"),
                F,
            )
            box((0, y, 0.73), (w * 2 + 0.042, 0.088, 0.068), board("c27339"), 0.011)
        for y, w in [(-0.571, 1.248), (0.849, 1.205)]:
            box((0, y, 0.487), (w, 0.27, 0.064), board("e4aa5b"), 0.012)
            for x in [-0.419, 0.419]:
                box((x, y, 0.38), (0.051, 0.169, 0.214), board("81412a"), 0.007)
                cyl((x, y, 0.511), 0.024, 0.021, brass, n=8)
        # A sealed sole is above the water, below the footboards and
        # entirely inside the hull. Clip it against the inside at each station.
        path = []
        for y, w, k in stations[1:]:
            z = (0.295 - k) / (1 - k / 0.739)
            u = (
                0.271 + 0.357 * (z - 0.169) / 0.063
                if z < 0.232
                else 0.628 + 0.128 * (z - 0.232) / 0.081
            )
            path.append((u * w + 0.003, y))
        outline = path + [(-x, y) for x, y in reversed(path)]
        poly(outline, 0.282, 0.026, board("723e27"))
        for x, l in [
            (0, 2.995),
            (0.133, 2.867),
            (-0.133, 2.867),
            (0.266, 2.591),
            (-0.266, 2.591),
            (0.399, 1.697),
            (-0.399, 1.697),
        ]:
            box((x, 0.089, 0.301), (0.124, l, 0.017), board("a56037"), 0.004)
        for s in sides:
            x = 0.223 * s
            cyl((x, -0.084, 0.341), 0.031, 1.904, board("b67539"), Y, n=11)
            cyl((x, 0.831, 0.342), 0.039, 0.271, lagoon, Y, n=10)
            with at((x, -1.011, 0.341), (P / 2, 0, 0)):
                press(
                    O,
                    [
                        (-0.076, 0.061, 0.052, 0.022),
                        (0.023, 0.121, 0.039, 0.023),
                        (0.32, 0.151, 0.027, 0.012),
                        (0.428, 0.107, 0.034, 0.016),
                    ],
                    board("dca569"),
                    n=3,
                )
        line = [(0, y, 0.058 + k * 0.915) for y, w, k in stations]
        strip(line, 0.097, 0.066, board("713a26"))
        ring((0, -1.876, 0.604), 0.091, 0.016, brass, X, n=12, k=6)
        a = Print("1b5163", 512, 128)
        a.text(bone, "MINNOW", 50, 48, 86, 53)
        plate((0, 1.679, 0.516), 0.661, 0.16, 0.031, 0.035, brass, rot=(P / 2, 0, P))
        for i in range(1, len(stations)):
            a, w, k = stations[i - 1]
            b, u, j = stations[i]
            blocker(
                (0, 0.5 * (a + b), 0.434 + 0.34 * k),
                ((w + u) * 0.913, b - a, 0.612 - 0.63 * k),
            )
        socket("Waterline", (0, 0, 0.251))
        socket("Row", (0, 0.849, 0.519))
        socket("Bow", (0, -1.895, 0.606))
    note(launch=dict(node="Dinghy", lift=0.997, anchor="Waterline", thwart="Row"))


def tide_staff():
    edit(
        "Painted an actual four-metre scale in ten-centimetre divisions and marked the zero on both sides. A buoyant orange collar slides past the face without scraping. Its white stripe sits on the same datum as the channel buoy."
    )
    a = Print("fff1c9", 192, 1536)
    for k in range(-20, 21):
        y = 50 + k * 100 / 4.14 / 10
        c = "b12921" if k < 0 else "193e5a"
        w = 19 if k % 5 else 36
        a.rect(c, 5 + w * 0.5, y, w, 0.539 if k % 5 else 0.813)
        if k % 5 == 0:
            n = ("%g" % (k / 10)).replace("-0.", "-.").replace("0.", ".")
            a.text(c, n, 70, y, min(48, 22 * len(n)), 2.888, track=1.7)
    post = board("935234")
    box((0, 0, 0), (0.307, 0.256, 4.537), post, 0.016)
    blocker((0, 0, 0), (0.322, 0.298, 4.539))
    plate((0, -0.131, 0), 0.299, 4.14, 0.031, 0.019, brass, bevel=0.003)
    plate(
        (0, 0.131, 0), 0.299, 4.14, 0.031, 0.019, brass, bevel=0.003, rot=(P / 2, 0, P)
    )
    for s in sides:
        box((0, 0, 2.181 * s), (0.427, 0.372, 0.101), quay_iron, 0.022)
        box((0, 0, 2.24 * s), (0.376, 0.354, 0.059), brass, 0.013)
        for x in sides:
            disk((x * 0.104, -0.186, 2.184 * s), 0.024, 0.023, brass, n=7)
    cyl((0, 0, 2.28), 0.169, 0.064, quay_iron, n=12, r2=0.138)
    ell((0, 0, 2.377), (0.102, 0.102, 0.123), brass, n=12)
    with part("Float", O):
        turned(
            O,
            [
                (0.265, -0.097),
                (0.321, -0.106),
                (0.382, -0.054),
                (0.382, 0.058),
                (0.337, 0.112),
                (0.261, 0.101),
                (0.239, 0.066),
                (0.239, -0.06),
            ],
            gloss("f47911"),
            n=20,
            closed=True,
        )
        turned(
            O,
            [(0.377, -0.015), (0.389, -0.015), (0.389, 0.015), (0.377, 0.015)],
            bone,
            n=20,
            closed=True,
        )
        box((-0.359, 0, 0.001), (0.111, 0.031, 0.022), quay_iron, 0.003)
        for s in sides:
            poly(
                [(-0.377, -0.104), (-0.164, 0), (-0.377, 0.103)],
                s * 0.236,
                0.029,
                "ce3b16",
                F,
            )
            stick((-0.336, -s * 0.237, 0), (-0.257, -s * 0.195, 0), 0.027, brass, n=6)
    motion("Float", "y", [-1.976, 1.976], "slide")
    note(clearance=["Float"], tide="Float")
    socket("Datum", O)


def oar(p, angle, length, blade=flare_red):
    with at(p, (0, angle, 0)):
        cyl((0, 0, 0.631 * length), 0.029, 0.735 * length, board("de964b"), n=11)
        cyl((0, 0, 0.978 * length), 0.037, 0.061 * length, "944a24", n=9)
        press(
            O,
            [
                (0, 0.191, 0.025, 0.014),
                (0.054, 0.211, 0.026, 0.012),
                (0.213 * length, 0.189, 0.034, 0.018),
                (0.256 * length, 0.113, 0.044, 0.022),
                (0.301 * length, 0.061, 0.053, 0.026),
            ],
            blade,
            n=3,
        )
        for p in [0.119, 0.176]:
            box((0, 0, p), (0.21, 0.034, 0.037), bone, 0.006)


def rescue_station():
    edit(
        "Set a four-band lifebuoy on independent brass clips. The loose throw line hangs on a horn next to a separate rescue oar. A cream and red SOS board identifies the quay from both approaches. The ring slides straight off the board."
    )
    for s in sides:
        x = 0.481 * s
        box((x, 0, 0.047), (0.28, 0.504, 0.094), quay_iron, 0.017)
        for t in sides:
            cyl((x, 0.177 * t, 0.097), 0.028, 0.04, steel, n=7)
        box((x, 0, 1.079), (0.139, 0.132, 2.136), board("873e2a"), 0.013)
        blocker((x, 0, 1.074), (0.141, 0.137, 2.148))
    for j, x in enumerate(row(7, 0.194)):
        box(
            (x, -0.102, 1.337),
            (0.188, 0.082, 1.473),
            [flare_red, hull_red, "b92d1a"][j % 3],
            0.009,
        )
        for z in [0.713, 1.908]:
            disk((x, -0.142, z), 0.018, 0.017, quay_iron, n=8)
    blocker((0, -0.107, 1.331), (1.347, 0.078, 1.47))
    for z in [0.718, 1.881]:
        box((0, 0.104, z), (1.36, 0.117, 0.138), board("a65336"), 0.011)
    a = Print(bone, 512, 128)
    a.text("c32d23", "S O S", 50, 50, 48, 61, track=2.294)
    for t in [12, 88]:
        for y in [37, 64]:
            a.line(
                lake, 1.59, *[(t + q, y + 6.881 * sin(q * 0.547)) for q in range(-8, 9)]
            )
    for s in sides:
        plate(
            (0, s * 0.172, 1.909),
            1.388,
            0.311,
            0.047,
            0.036,
            quay_iron,
            rot=(P / 2, 0, 0 if s < 0 else P),
        )
    box((0, -0.036, 2.128), (1.546, 0.554, 0.092), bone, 0.021, (-0.053, 0, 0))
    p = (0, -0.286, 1.172)
    with part("Ring", p):
        buoy(p, F, 0.531)
    for s in sides:
        with at(p, (0, -s * 0.611, 0)):
            box((0, 0.077, -0.6069), (0.109, 0.187, 0.033), brass, 0.005)
    box((0, -0.092, 0.589), (0.119, 0.094, 0.188), quay_iron, 0.01)
    peg = (-0.023, -0.131, 0.544)
    disk(peg, 0.034, 0.291, brass, n=10)
    for j in range(4):
        ring(
            (0, -0.216 - 0.027 * j, 0.302),
            0.212 + 0.009 * cos(j * 2),
            0.022,
            hemp,
            F,
            n=19,
            k=5,
        )
    for j in range(3):
        with at((0, -0.252, 0.486), (0, 0, P / 2)):
            ring((0, 0, 0.033 * j), 0.087, 0.019, lagoon, n=12, k=5)
    oar((0.721, 0, 0.013), 0.121, 1.812)
    for z in [0.719, 1.511]:
        box((0.667 + z * 0.06, 0.019, z), (0.407, 0.132, 0.061), quay_iron, 0.009)
        ring((0.721 + 0.121 * z, 0, z), 0.066, 0.016, brass, n=12, k=5)
    note(throw_ring="Ring")


def rods():
    edit(
        "Bent a pair of unequal fishing rods through their guides on a folding stand. Added split cork grips, side reels and two painted quill floats. Winding each handle moves only its own float and shortens the visible line to match."
    )
    box((0, 0, 0.719), (1.684, 0.154, 0.144), board("aa613a"), 0.019)
    blocker((0, 0, 0.718), (1.668, 0.145, 0.157))
    for j, s in enumerate(sides):
        x = s * 0.693
        for t in sides:
            a, b = (x, t * 0.39, 0.024), (x, 0, 0.73)
            stick(a, b, 0.036, quay_iron, n=9)
            bar_bound(a, b, 0.035)
            cyl((x, 0.389 * t, 0.033), 0.068, 0.066, gun, n=9)
        disk((x, 0, 0.716), 0.071, 0.197, steel, n=10)
        q = V((s * 0.488, 0, 0.872))
        color = [flare_red, pool][j]
        ring(q, 0.065, 0.021, gun, Y, n=13, k=6)
        stick((q.x, 0, 0.739), q, 0.029, steel, n=8)
        p = q + V((-s * 0.179, 0.916, -0.485))
        end = q + V((s * 0.513, -2.137 - 0.389 * j, 0.664 - 0.209 * j))
        curve = bez(
            [
                q,
                q + V((s * 0.18, -0.897, 0.564)),
                end + V((-s * 0.217, 0.826, 0.494)),
                end,
            ],
            22,
        )
        tube(
            [p] + curve,
            [0.031, 0.031] + [0.029 - 0.000871 * k for k in range(22)],
            color,
            n=9,
        )
        for a, b in [(0, 0.279), (0.459, 0.879)]:
            stick(p.lerp(q, a), p.lerp(q, b), 0.041, "c8904d", 0.039, n=8)
        for k in [0, 0.067, 0.279, 0.459, 0.879]:
            cyl(p.lerp(q, k), 0.046, 0.038, quay_iron, q - p, n=9)
        for k in [2, 7, 11, 15, 18, 21]:
            w = curve[k]
            v = (curve[k + 1] - curve[k - 1]).normalized()
            cyl(w, 0.033 - 0.00066 * k, 0.043, brass, v, n=7)
            ring(w - V((0, 0, 0.057)), 0.043, 0.009, gun, v, n=10, k=5)
        key = "Reel" + str(j + 1)
        hook = "Float" + str(j + 1)
        line = "Line" + str(j + 1)
        center = p.lerp(q, 0.391) - V((0, 0, 0.117))
        stick(center, p.lerp(q, 0.383), 0.018, gun, n=8)
        cyl(center, 0.076, 0.109, quay_iron, X, n=12)
        reel = center + V((0.122 * s, 0, 0))
        with part(key, reel), at(reel):
            cyl(O, 0.071, 0.133, "ced1aa", X, n=13)
            for t in sides:
                cyl((0.058 * t, 0, 0), 0.096, 0.017, color, X, n=13)
            cyl((0.081 * s, 0, 0), 0.024, 0.067, brass, X, n=8)
            beam((s * 0.104, 0, 0), (s * 0.104, 0, 0.112), 0.029, gun, 0.005)
            cyl((0.151 * s, 0, 0.114), 0.027, 0.119, board("ae6439"), X, n=9)
        lead = [center - V((0, 0.052, 0.063))] + [v - V((0, 0, 0.064)) for v in curve]
        tube(lead, 0.006, "cccba5", n=5)
        pole = lead[-1] - V((0, 0, 0.0062))
        length = pole.z + 0.224
        with part(line, pole):
            cyl(
                pole - V((0, 0, length * 0.5)),
                0.006,
                length - 0.0017,
                "dadaab",
                n=5,
                b=0,
            )
        tip = pole - V((0, 0, length))
        with part(hook, tip), at(tip):
            turned(
                O,
                [
                    (0.019, -0.314),
                    (0.062, -0.253),
                    (0.081, -0.16),
                    (0.057, -0.104),
                    (0.023, -0.093),
                    (0.017, -0.001),
                ],
                color,
                n=11,
            )
            cyl((0, 0, -0.161), 0.083, 0.048, bone, n=11)
            socket("Water" + str(j + 1), (0, 0, -0.164))
            curl(
                [(0, 0, -0.28), (0, 0, -0.489), (0.111, 0, -0.435), (0.077, 0, -0.375)],
                0.009,
                steel,
                n=6,
                k=9,
            )
        motion(key, "x")
        motion(hook, "y", [-0.863, 0.963], "slide")
        group_record("falls", dict(cable=line, driver=hook, length=round(length, 6)))
        source.model.info.setdefault("drive_ratios", {})[hook] = {key: -180 / P / 0.071}
    note(fishing=["Float1", "Float2"], clearance=["Float1", "Float2", "Reel1", "Reel2"])


def gull():
    edit(
        "Set the Gull pump on two sealed pontoons with rubbed timber edges and plated corners. The face has an original flying gull, an arched scale and a working needle. Pegs take a matching fender, cleat, rescue station and rod rack on the same deck."
    )
    for x in [-1.749, 1.749]:
        press(
            (x, 0, 0),
            [
                (0, 0.919, 3.054, 0.289),
                (0.067, 1.171, 3.336, 0.317),
                (0.384, 1.22, 3.397, 0.316),
                (0.464, 1.14, 3.377, 0.243),
            ],
            quay_iron,
            n=6,
        )
        for y in [-1.035, 0.959]:
            box((x, y, 0.262), (1.237, 0.117, 0.419), gun, 0.026)
        blocker((x, 0, 0.233), (1.204, 3.336, 0.466))
    for y in [-1.681, 0.0, 1.681]:
        box((0, y, 0.536), (5.074, 0.219, 0.16), board("7b4631"), 0.019)
    for x in row(20, 0.25):
        box((x, 0, 0.634), (0.241, 3.409, 0.116), board(vary("b27548", 0.119)), 0.011)
        for y in [-1.591, 1.591]:
            cyl((x, y, 0.692), 0.016, 0.007, gun, n=8)
    blocker((0, 0, 0.572), (5.051, 3.55, 0.241))
    for s in sides:
        box((0, s * 1.739, 0.587), (5.24, 0.128, 0.21), board("87442c"), 0.014)
        box((s * 2.572, 0, 0.586), (0.144, 3.477, 0.208), board("895032"), 0.011)
        for t in sides:
            p = (2.427 * s, 1.577 * t, 0)
            cyl((p[0], p[1], 0.692), 0.144, 0.557, board("784631"), n=11)
            cyl((p[0], p[1], 0.921), 0.159, 0.099, quay_iron, n=11)
            ring((p[0], p[1], 0.899), 0.142, 0.024, brass, n=11, k=6)
            round_post((p[0], p[1], 0.789), 0.151, 0.36)
    deck = 0.692
    for key, x, y, h in [
        ("Waterline", 0, 0, 0.241),
        ("Deck", 0, 0, deck),
        ("Bitts", -1.373, -1.083, deck),
        ("Rail", -1.129, -1.803, 0.772),
        ("RailR", 1.129, -1.803, 0.772),
        ("Rescue", -1.586, 1.119, deck),
        ("Fishing", 1.382, -0.953, deck),
    ]:
        socket(key, (x, y, h))
    with at((0.318, 0.694, deck)):
        press(
            O,
            [
                (0, 1.33, 0.949, 0.157),
                (0.081, 1.33, 0.949, 0.157),
                (0.199, 1.196, 0.857, 0.128),
            ],
            quay_iron,
            n=5,
        )
        press(
            O,
            [
                (0.18, 1.058, 0.711, 0.113),
                (0.294, 1.022, 0.687, 0.128),
                (1.174, 1.022, 0.687, 0.128),
                (1.336, 1.063, 0.757, 0.174),
            ],
            pool,
            n=6,
        )
        blocker((0, 0, 0.677), (1.129, 0.738, 1.352))
        for z in [0.271, 1.222]:
            press(
                O,
                [(z, 1.071, 0.736, 0.134), (z + 0.049, 1.071, 0.736, 0.134)],
                brass,
                n=5,
            )
        box((0, 0, 1.731), (1.193, 0.883, 1.079), bone, 0.148, k=3)
        blocker((0, 0, 1.721), (1.174, 0.88, 1.071))
        box((0, 0, 2.217), (1.162, 0.856, 0.216), pool, 0.102, k=3)
        # The lower half of the illustration carries the maker's badge.
        a = Print(bone, 512, 768)
        a.rect("12434e", 50, 25, 100, 50)
        a.fill("edd070", [(6, 31), (21, 47), (79, 47), (94, 31)])
        a.fill(
            "156d76",
            [(0, 31), (22, 36), (52, 31), (76, 36), (100, 31), (100, 0), (0, 0)],
        )
        a.fill(
            bone,
            [
                (11, 43),
                (28, 44),
                (45, 42),
                (52, 39),
                (65, 44),
                (74, 45),
                (91, 42),
                (66, 41),
                (53, 34),
                (38, 40),
            ],
        )
        a.text(bone, "GULL", 50, 19, 76, 12, slant=0.145)
        a.text("ffc262", "MARINE", 50, 8, 65, 4, track=3.3)
        a.rect("f9ebba", 50, 75, 94, 46, 5)
        for i in range(21):
            u = P * (0.183 + i * 0.0317)
            r = 0.255 if not i % 5 else 0.183
            color = quay_iron if i < 16 else flare_red
            a.line(
                color,
                1.443 if i % 5 else 2.331,
                (50 + 53 * cos(u), 59 + 34.1 * sin(u)),
                (50 + 156 * r * cos(u), 59 + 101 * r * sin(u)),
            )
        a.text(quay_iron, "L", 50, 72, 5, 4)
        a.text(quay_iron, "0", 12, 66, 6, 5)
        a.text(flare_red, "80", 88, 66, 11, 5)
        plate(
            (0, -0.355, 0.741),
            0.711,
            0.819,
            0.051,
            0.076,
            brass,
            region=(0, 0, 100, 50),
        )
        for s in sides:
            plate(
                (0, s * 0.452, 1.747),
                0.973,
                0.728,
                0.071,
                0.118,
                quay_iron,
                region=(0, 50, 100, 50) if s == -1 else (0, 0, 100, 50),
                rot=(P / 2, 0, 0 if s == -1 else P),
            )
        p = V((0, -0.514, 1.514))
        with part("Needle", p):
            poly(
                [
                    (-0.021, 1.473),
                    (0.021, 1.473),
                    (0.009, 1.892),
                    (0, 1.936),
                    (-0.009, 1.892),
                ],
                0.518,
                0.024,
                flare_red,
                F,
            )
            disk(p, 0.054, 0.052, brass, n=12)
        motion("Needle", "z", [-57, 57])
        note(
            clearance=["Needle"],
            display_pose={"Needle": 27.93},
            rail_scale=0.601,
            gauge_litres=80,
            afloat="Waterline",
        )
        tube(
            bez(
                [
                    (0.449, 0, 0.658),
                    (0.949, 0, 0.813),
                    (0.653, -0.209, 0.291),
                    (1.017, -0.231, 0.294),
                ],
                11,
            )
            + bez(
                [
                    (1.017, -0.231, 0.294),
                    (1.372, -0.212, 0.299),
                    (1.084, 0, 0.843),
                    (0.883, 0, 1.198),
                ],
                13,
            )[1:],
            0.056,
            rubber,
            n=9,
        )
        for x, z in [(0.539, 0.684), (0.893, 1.184)]:
            ell((x, 0, z), (0.073, 0.076, 0.067), brass, n=9, m=4)
        box((0.725, 0, 1.521), (0.227, 0.291, 0.19), quay_iron, 0.022)
        tube(
            [(0.86, 0, 1.243), (0.753, 0, 1.621), (0.67, 0, 1.753), (0.557, 0, 1.764)],
            0.042,
            steel,
            n=9,
        )
        beam((0.909, 0, 1.17), (0.789, 0, 1.591), (0.14, 0.119), flare_red, 0.029)
        socket("Nozzle", (0.863, 0, 1.402))
        for x in [-0.291, 0.291]:
            box((x, 0, 2.348), (0.079, 0.091, 0.143), quay_iron, 0.013)
        with part("Crown", (0, 0, 2.469)):
            press(
                O,
                [
                    (2.377, 0.981, 0.369, 0.168),
                    (2.431, 1.079, 0.391, 0.172),
                    (2.566, 0.989, 0.361, 0.163),
                    (2.642, 0.759, 0.316, 0.149),
                ],
                "Lffe2a6",
                n=6,
            )
            bulb("Light", (0, 0, 2.477), "ffcd7b", 1.471, 4.632)
