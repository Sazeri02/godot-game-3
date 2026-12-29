"""The launch district. All spacecraft insignia are modelled or printed in this book."""

from sights13 import *
from outcrop import cobble, crag
from pinewood13 import bench13
from metro13 import step13, lantern13

tangerine = "e76f39"
scarlet = "cc4332"
astral = "29486b"
bluepanel = "346688"
ceramic = "f2eddf"
alloy = "Mb9c6c2"
sail = "f7d19a"
spacegrey = "8394a1"
solar = "29617d"
cosmic = "385f90"
coalgrey = "182e40"
hazard_line = "f8ab3c"


def lattice_tower(p, w, h, n, body=scarlet, trim=ceramic, ladder=True):
    with at(p):
        for s in sides:
            for t in sides:
                box(
                    (s * w / 2, t * w / 2, h * 0.512),
                    (w * 0.092, w * 0.104, h * 1.024),
                    body,
                    0.014,
                )
                box(
                    (s * w / 2, t * w / 2, 0.176),
                    (w * 0.273, w * 0.281, 0.379),
                    astral,
                    0.017,
                )
        for side, length in four_sides(w, w):
            for j in range(n):
                z = h * j / n
                dz = h / n
                for t in sides:
                    beam(
                        (t * w * 0.47, t * 0.052, z + 0.091),
                        (-t * w * 0.47, t * 0.052, z + dz - 0.131),
                        0.117,
                        body,
                        0.006,
                    )
                box((0, 0, z), (w + 0.213, 0.192, 0.169), body, 0.016)
            if ladder and side == 3:
                for s in sides:
                    cyl((s * 0.307, -0.237, h / 2), 0.051, h, alloy, n=8)
                    for z in row(n, h / n):
                        box(
                            (s * 0.307, -0.12, z + h / 2),
                            (0.139, 0.237, 0.108),
                            astral,
                            0.009,
                        )
                for i in range(round(h / 0.374)):
                    box(
                        (0, -0.259, i * 0.374 + 0.176),
                        (0.729, 0.089, 0.066),
                        alloy,
                        0.004,
                    )
        box((0, 0, h), (w + 0.247, w + 0.249, 0.326), astral, 0.042)
        for j in range(2, n + 1, 3):
            z = j * h / n
            width = w + 0.971
            box((0, 0, z), (width, width, 0.197), trim, 0.014)
            for side, l in four_sides(width - 0.174, width - 0.174):
                if ladder and side == 3:
                    continue
                with at((0, 0, z + 0.074)):
                    garden_rail(l, 0.933, astral, "rungs")
        base_box(w + 0.287, w + 0.287, h)


def bell_nozzle(p, r, h):
    with at(p, scale=(r, r, h)):
        turned(
            O,
            [
                (0.807, 0),
                (0.99, 0.016),
                (1, 0.118),
                (0.736, 0.532),
                (0.433, 0.827),
                (0.41, 1),
                (0.236, 1.012),
                (0.241, 0.784),
                (0.626, 0.29),
            ],
            gun,
            n=16,
            closed=True,
            cap=False,
        )
        cyl((0, 0, 0.684), 0.411, 0.214, "Eed8747", n=13)
        for i in range(3):
            ring((0, 0, 0.216 + i * 0.131), 0.947 - i * 0.084, 0.033, alloy, n=16, k=6)


def countdown():
    edit(
        "Separated the flight stack from the gantry. Five hollow engine bells and two strap-on boosters rise together from the marked base. A checked band wraps the tank. The ground crew can receive pressure bottles below the service arm."
    )
    w = 13.154
    d = 10.397
    h = 1.389
    plinth(w, d, h, c="N817d76")
    box((0, 0, h - 0.043), (w - 0.169, d - 0.127, 0.084), astral, 0.061)
    base_box(w, d, h)
    for side, l in four_sides(w, d):
        for j, x in enumerate(row(round(l / 0.692), 0.687)):
            box(
                (x, -0.076, 0.895),
                (0.448, 0.064, 0.644),
                hazard_line if j % 2 else coalgrey,
                0.004,
                rot=(0, -0.361, 0),
            )
    for s in sides:
        for t in sides:
            box(
                (s * 6.293, t * 4.817, h + 0.213),
                (0.366, 0.364, 0.447),
                coalgrey,
                0.029,
            )
            ell(
                (s * 6.294, t * 4.813, h + 0.511),
                (0.121, 0.122, 0.143),
                "Eff5531",
                n=11,
            )
    with at((0, -5.243, 0)):
        step13(3.166, 7, h / 7, 0.377)
    socket("Entry", (0, -8.543, 0))
    lattice_tower((-4.793, 0.487, h), 2.138, 23.753, 9)
    mast((-5.664, -0.367, h + 23.88), 2.561, "Ff8603f", 1.431)
    for i, z in enumerate([6.869, 14.652, 22.569]):
        end = -2.977
        with at((0, 0.541, z)):
            box(((-4.115 + end) / 2, 0, 0), (end + 4.115, 1.412, 0.269), gun, 0.016)
            for t in sides:
                beam(
                    (-4.101, t * 0.547, -1.037),
                    (end - 0.113, t * 0.542, -0.111),
                    0.127,
                    scarlet,
                    0.013,
                )
                box(
                    (end - 0.056, t * 0.519, 0.272),
                    (0.167, 0.178, 0.683),
                    hazard_line,
                    0.019,
                )
    with at((0, 0, h)):
        cyl((0, 0, 0.066), 2.789, 0.132, coalgrey, n=29, b=0.031)
        ring((0, 0, 0.053), 2.94, 0.057, sail, n=32, k=6)
        socket("Base", (0, 0, 0.132))
        for s in sides:
            for t in sides:
                box((s * 1.726, t * 1.728, 0.126), (0.431, 0.487, 0.254), gun, 0.033)
        with part("LaunchStack", (0, 0, 0.139)), at((0, 0, 0.139)):
            bell_nozzle(O, 0.773, 1.113)
            for s in sides:
                bell_nozzle((0, s * 0.921, 0.034), 0.491, 0.818)
            core = [
                (1.332, 0.641),
                (1.543, 0.823),
                (1.593, 1.543),
                (1.593, 6.087),
                (1.592, 11.246),
                (1.596, 16.418),
                (1.594, 17.383),
                (1.643, 17.654),
                (1.642, 19.798),
                (1.592, 20.302),
                (1.457, 20.995),
                (1.173, 21.834),
                (0.794, 22.662),
                (0.291, 23.478),
                (0.062, 23.673),
            ]
            turned(
                O,
                core,
                ceramic,
                n=28,
                shade=lambda a, r, z, j: tone(ceramic, 0.938 + 0.062 * cos(a * 4)),
            )
            for z, r, d0, c in [
                (1.637, 1.621, 0.541, coalgrey),
                (4.742, 1.633, 0.162, spacegrey),
                (10.736, 1.648, 0.294, spacegrey),
                (11.105, 1.645, 0.187, astral),
                (16.918, 1.636, 0.781, astral),
                (17.738, 1.674, 0.193, gun),
                (19.688, 1.688, 0.844, scarlet),
                (20.133, 1.63, 0.158, tangerine),
            ]:
                cyl((0, 0, z), r, d0, c, n=28, b=0.022)
            for j in range(14):
                with at(rot=(0, 0, T * j / 14)):
                    box((0, -1.589, 11.639), (0.352, 0.074, 0.897), coalgrey, 0.011)
            # An offset umbilical race runs the length of the far side.
            box((0, 1.567, 8.912), (0.311, 0.317, 13.866), alloy, 0.042)
            for z in [3.722, 6.417, 9.116, 12.023, 14.611]:
                box((0, 1.639, z), (0.422, 0.339, 0.121), gun, 0.014)
            disk((0, -1.545, 14.594), 0.949, 0.241, cosmic, n=25, b=0.031)
            star((0, -1.701, 14.613), 0.754, porcelain, depth=0.179)
            for s in sides:
                with at((s * 2.021, 0, 0)):
                    bell_nozzle((0, 0, 0.011), 0.711, 0.866)
                    turned(
                        O,
                        [
                            (0.684, 0.616),
                            (0.797, 0.991),
                            (0.791, 8.611),
                            (0.814, 9.878),
                            (0.746, 10.378),
                            (0.642, 10.798),
                            (0.418, 11.43),
                            (0.103, 12.152),
                        ],
                        tangerine,
                        n=18,
                    )
                    for z, c in [
                        (1.283, astral),
                        (1.582, ceramic),
                        (7.718, ceramic),
                        (9.428, scarlet),
                    ]:
                        cyl((0, 0, z), 0.831, 0.268, c, n=18, b=0.023)
                    box((s * 0.788, 0, 2.142), (0.118, 0.194, 2.552), astral, 0.027)
        motion("LaunchStack", "y", [0, 42], "slide")
        note(launch_stack="LaunchStack")
        with at((4.414, -2.357, 0)):
            box((0, 0, 0.217), (2.419, 1.881, 0.434), steel, 0.042)
            box((0, 0, 0.433), (2.517, 1.945, 0.141), hazard_line, 0.021)
            dropoff("Gas", (0, 0, 0.5035), 315)
        for y in [0.497, 1.912, 3.353]:
            with at((4.541, y, 0)):
                turned(
                    O,
                    [
                        (0.529, 0),
                        (0.593, 0.149),
                        (0.617, 0.581),
                        (0.618, 2.579),
                        (0.563, 2.928),
                        (0.304, 3.136),
                    ],
                    ceramic,
                    n=16,
                )
                cyl((0, 0, 0.97), 0.643, 0.481, bluepanel, n=16)
                cyl((0, 0, 3.19), 0.219, 0.413, astral, n=10)
        tube(
            [(4.541, y, 3.381) for y in [0.497, 1.912, 3.353]]
            + [
                (4.255, 3.809, 3.381),
                (3.796, 3.892, 2.721),
                (3.779, 3.892, 0.277),
                (3.492, 3.891, 0.147),
                (-4.557, 3.903, 0.147),
                (-4.703, 3.639, 0.147),
                (-4.706, 0.483, 0.147),
            ],
            0.111,
            alloy,
            n=8,
        )


def wings():
    # Display shuttle. The heat shield projects a little past the off-white aeroshell.
    body = [
        (-5.457, 0.145, 0.123, -0.116),
        (-5.218, 0.561, 0.444, -0.083),
        (-4.257, 0.998, 0.777, 0.128),
        (-3.112, 1.134, 0.93, 0.227),
        (-1.983, 1.251, 0.982, 0.204),
        (1.872, 1.314, 1.063, 0.092),
        (3.426, 1.294, 1.144, 0.114),
        (4.224, 1.136, 1.017, 0.251),
    ]
    sections(
        body,
        ceramic,
        q=0.799,
        n=17,
        axis=Y,
        shade=lambda p, j, a: coalgrey if p.z < -0.561 or j < 2 else ceramic,
    )
    for s in sides:
        outline = [
            (0.73, -3.11),
            (1.295, -2.698),
            (1.764, -0.944),
            (4.916, 2.504),
            (5.237, 3.496),
            (2.287, 3.317),
            (1.031, 3.783),
            (0.655, 3.574),
        ]
        outline = [(s * x, y) for x, y in outline]
        poly(outline, -0.53, 0.286, coalgrey)
        poly(outline, -0.341, 0.182, ceramic)
        poly(
            [
                (s * 4.372, 1.961),
                (s * 4.858, 2.439),
                (s * 5.171, 3.446),
                (s * 4.572, 3.413),
            ],
            -0.233,
            0.081,
            scarlet,
        )
        poly(
            [
                (s * 1.659, 0.058),
                (s * 3.851, 2.551),
                (s * 4.102, 2.551),
                (s * 1.687, -0.287),
            ],
            -0.24,
            0.031,
            astral,
        )
        star((s * 2.754, 2.211, -0.227), 0.481, astral, depth=0.066, axis=Z)
        with at((s * 1.036, 2.786, 0.724), rot=(0.159, 0, 0)):
            oval_form(O, (0.39, 1.443, 0.549), ceramic, n=13, m=8)
            disk((0, 1.187, 0), 0.327, 0.508, gun, n=13)
        with at((s * 0.711, -3.669, 0.654), rot=(0.387, -s * 0.369, s * 0.273)):
            box(O, (0.692, 1.223, 0.151), coalgrey, 0.041)
            box((0, 0, 0.074), (0.553, 1.091, 0.061), bluepanel, 0.029)
            box((0, -0.063, 0.108), (0.659, 0.069, 0.061), coalgrey, 0.011)
        tube(
            [
                (s * 1.229, -1.976, 0.231),
                (s * 1.319, 0.993, 0.347),
                (s * 1.307, 2.589, 0.337),
            ],
            0.063,
            scarlet,
            n=8,
        )
    oval_form((0, -3.128, 0.881), (0.943, 1.257, 0.443), ceramic, q=0.726, n=14, m=8)
    with at((0, -3.922, 1.207), rot=(0.397, 0, 0)):
        box(O, (1.472, 0.812, 0.277), coalgrey, 0.081)
        for s in sides:
            box((s * 0.344, 0, 0.151), (0.577, 0.667, 0.063), bluepanel, 0.025)
    with at(rot=SIDE):
        poly(
            [
                (-0.271, 0.681),
                (1.784, 1.522),
                (3.756, 4.062),
                (4.488, 4.062),
                (4.216, 1.711),
                (4.698, 0.681),
            ],
            0,
            0.241,
            scarlet,
        )
        poly(
            [
                (1.651, 1.021),
                (2.246, 1.403),
                (4.262, 3.427),
                (4.126, 2.359),
                (3.318, 1.034),
            ],
            0,
            0.284,
            ceramic,
        )
    for x, z in [(-0.673, -0.153), (0.667, -0.153), (0, 0.689)]:
        with at((x, 4.991, z), rot=(P / 2, 0, 0)):
            bell_nozzle(O, 0.553, 1.176)


def solar_cells(p, w, d, rx):
    with at(p, rot=(rx, 0, 0)):
        box(O, (w, d, 0.159), alloy, 0.041)
        for x in row(4, w / 4):
            for y in row(7, d / 7):
                box((x, y, 0.087), (w / 4 - 0.043, d / 7 - 0.039, 0.051), cosmic, 0.009)
        for s in sides:
            box((s * (w / 2 - 0.137), 0, -0.164), (0.124, d, 0.207), steel, 0.011)


def shuttle_hall():
    edit(
        "Carved the shuttle heat shield and split the cockpit glass into individual panes. Three engines sit below the rudder. The display turns above paired solar arrays. The museum's side plinth takes the cryogenic pod."
    )
    w = 13.128
    d = 10.938
    plinth(w, d, 0.331, "N9da5a1")
    base_box(w, d, 5.891)
    # A ribbon of mirror glass wraps all four corners between rolled steel fascias.
    for z, t, w0, c in [
        (0.271, 1.889, 0.071, ceramic),
        (2.123, 1.931, -0.347, astral),
        (3.926, 1.756, 0.054, ceramic),
        (1.499, 0.171, 0.311, solar),
        (4.247, 0.189, 0.209, solar),
        (5.529, 0.121, -0.182, spacegrey),
    ]:
        loops = []
        for f, q in [(0, 0.192), (0.238, 0), (0.761, 0), (1, 0.172)]:
            loops.append(
                [(x, y, z + t * f) for x, y in rim(w + w0 - q, d + w0 - q, 1.531, n=7)]
            )
        skin(loops, c)
    for j, l in four_sides(w - 0.217, d - 0.217):
        for x in row(8, (l - 2.883) / 7):
            box((x, 0, 2.978), (0.108, 0.168, 2.069), alloy, 0.021)
        if j:
            for x in row(3, (l - 2.813) / 3):
                box((x, -0.199, 1.082), (1.862, 0.087, 0.491), bluepanel, 0.026)
                for i in range(3):
                    box(
                        (x, -0.257, 0.949 + i * 0.124),
                        (1.727, 0.036, 0.046),
                        alloy,
                        0.006,
                    )
    with at((0, -d / 2, 0)):
        box((0, -0.241, 1.998), (4.307, 1.013, 3.551), bluepanel, 0.097)
        for s in sides:
            with at((s * 0.894, -0.783, 1.829)):
                frame_lite(1.842, 2.898, porcelain, 2, 2, 0.133, astral)
            box((s * 1.867, -0.806, 1.818), (0.148, 0.246, 2.899), tangerine, 0.016)
        box((0, -0.518, 3.731), (5.184, 1.261, 0.919), astral, 0.111)
        enamel((0, -1.127, 3.73), "FLIGHT", 0.457, porcelain, width=3.614)
        pullout((0, -0.762, 2.879), 4.893, 1.449, tangerine, gesso, 13, 0.383)
        step13(4.846, 2, 0.159, 0.69)
        socket("Entry", (0, -2.903, 0))
        with at((4.733, -1.287, 0)):
            cyl((0, 0, 0.162), 1.481, 0.324, steel, n=16)
            cyl((0, 0, 0.364), 1.307, 0.178, tangerine, n=16, b=0.042)
            dropoff("Stasis", (0, 0, 0.453), 355)
            base_box(2.451, 2.412, 0.433)
    for s in sides:
        with at((s * 4.051, 0.528, 5.702)):
            solar_cells(O, 3.249, 6.114, 0.117)
            for t in sides:
                box((t * 1.146, 2.017, 0.071), (0.241, 0.379, 0.546), alloy, 0.023)
    cyl((0, 0, 6.721), 1.66, 2.359, astral, n=14, r2=1.063)
    cyl((0, 0, 7.842), 1.154, 0.161, brass, n=21, b=0.029)
    with part("Orbiter", (0, 0, 7.929)):
        cyl((0, 0, 8.183), 1.076, 0.496, coalgrey, n=16)
        with at((0, 0, 9.108), rot=(-0.162, 0.027, -0.304)):
            wings()
    motion("Orbiter", "y")
    animate("Orbiter", 8.974)


def dish(ink=bluepanel):
    """A shallow spun paraboloid with a spoke frame and a three-point feed."""
    ribs = [
        (0.293, -0.093),
        (0.792, -0.024),
        (1.267, 0.126),
        (1.767, 0.361),
        (2.18, 0.602),
        (2.398, 0.778),
    ]
    turned(O, ribs + [(r, z + 0.093) for r, z in ribs[::-1]], ceramic, n=28)
    ring((0, 0, 0.851), 2.415, 0.116, ink, n=28, k=8)
    for i in range(8):
        a = T * i / 8
        tube([radial(a, r, z - 0.018) for r, z in ribs], 0.036, ink, n=6)
    cyl((0, 0, -0.021), 0.673, 0.276, gun, n=16, b=0.053)
    for j in range(3):
        start = radial(0.268 + j * T / 3, 2.313, 0.801)
        stick(start, (0, 0, 2.287), 0.051, astral, n=8)
    turned(
        (0, 0, 2.206),
        [
            (0.169, -0.246),
            (0.289, -0.181),
            (0.342, 0.088),
            (0.314, 0.221),
            (0.127, 0.369),
        ],
        scarlet,
        n=13,
    )
    ring((0, 0, 2.177), 0.317, 0.042, hazard_line, n=12, k=6)


def array_head(index):
    a = "Antenna" + str(index)
    b = "Tilt" + str(index)
    h = 4.437
    turned(
        O,
        [
            (1.987, 0.081),
            (2.012, 0.349),
            (1.814, 0.551),
            (1.481, 0.631),
            (1.338, 0.898),
            (1.179, 1.291),
        ],
        ceramic,
        n=18,
    )
    cyl((0, 0, 1.35), 1.17, 0.192, astral, n=18, b=0.027)
    with part(a, (0, 0, 1.455)):
        cyl((0, 0, 1.679), 1.097, 0.448, bluepanel, n=18, b=0.023)
        ring((0, 0, 1.644), 1.126, 0.104, tangerine, n=18, k=7)
        cyl((0, 0, 2.031), 0.946, 0.451, coalgrey, n=15, b=0.031)
        for s in sides:
            beam(
                (s * 0.612, 0, 2.082),
                (s * 2.701, 0, 2.762),
                (0.513, 0.572),
                astral,
                0.046,
            )
            box((s * 2.753, 0, 3.587), (0.355, 0.684, 1.989), spacegrey, 0.036)
            disk((s * 2.82, 0, h), 0.386, 0.531, bluepanel, X, n=16, b=0.043)
            disk((s * 3.051, 0, h), 0.173, 0.224, scarlet, X, n=13, b=0.013)
        with part(b, (0, 0, h)), at((0, 0, h), rot=(0.889, 0, 0)):
            dish([bluepanel, scarlet, patina][index])
            disk((0, 0, -0.198), 0.206, 5.097, gun, X, n=11, b=0.015)
            for s in sides:
                beam((s * 2.036, 0, -0.19), (s * 1.714, 0, 0.39), 0.148, astral)
    motion(a, "y")
    oblique(b, X, [-21, 22])
    animate(a, 0.016 + index * 0.002, wave=41 + index * 12, phase=0.061 * index)
    animate(b, 0.062, wave=20, phase=0.332 * index)


def whisper():
    edit(
        "Linked each of three shallow radio dishes to an independent azimuth bearing and a forked tilt mount. Small radial ribs stiffen the back. Cables cross the hardstand to a raised seismic feed between the antenna pads."
    )
    r = 8.114
    turned(O, [(r, 0), (r, 0.116), (r - 0.252, 0.264)], "Naba49b", n=29)
    post_box(O, r, 0.264)
    # A low chain of survey beacons stays below the dishes' swept envelope.
    for i in range(18):
        with at(rot=(0, 0, T * i / 18)):
            cyl((0, 7.576, 0.426), 0.101, 0.383, astral, n=9)
            cyl((0, 7.576, 0.664), 0.132, 0.157, "Effb345", n=10)
            if i % 3 == 0:
                for j in range(3):
                    box(
                        (j * 0.379 - 0.379, 7.258, 0.279),
                        (0.213, 0.551, 0.033),
                        hazard_line,
                        0.0,
                        rot=(0, 0, 0.351),
                    )
    for i, (x, y, a) in enumerate(
        [(4.494, 2.681, -0.423), (-4.369, 2.711, 0.902), (-0.241, -4.044, 0.298)]
    ):
        with at((x, y, 0.192), rot=(0, 0, a)):
            array_head(i)
            post_box(O, 1.917, 1.667)
            for j in range(6):
                with at(rot=(0, 0, T * j / 6)):
                    box((0, 1.816, 0.253), (0.211, 0.488, 0.247), gun, 0.018)
        tube(
            [
                (x, y, 0.337),
                (x * 0.627, y * 0.618, 0.339),
                (x * 0.253, y * 0.314, 0.334),
                (0.121, 0.593, 0.331),
            ],
            0.089,
            astral,
            n=7,
        )
    with at((0, 0.916, 0.246)):
        turned(
            O,
            [
                (1.491, 0),
                (1.538, 0.199),
                (1.324, 0.641),
                (1.17, 0.799),
                (1.122, 2.088),
                (1.237, 2.127),
                (1.23, 2.334),
            ],
            astral,
            n=15,
        )
        cyl((0, 0, 2.367), 1.311, 0.181, ceramic, n=17, b=0.029)
        for j in range(7):
            box((0, -1.13, 0.857 + j * 0.161), (1.237, 0.168, 0.089), alloy, 0.008)
        dropoff("Feed", (0, 0, 2.4575), 358)
        post_box(O, 1.182, 2.397)


def scanning_aerial(origin, index=0, scale=1, azimuth=0.261):
    with at(origin, rot=(0, 0, azimuth)):
        # A sealed bearing keeps the small drive train clear of the mast below.
        cyl((0, 0, 0.124 * scale), 0.298 * scale, 0.248 * scale, gun, n=13)
        key = "Scan" + str(index)
        with part(key, (0, 0, 0.255 * scale)), at((0, 0, 0.255 * scale), scale=scale):
            cyl((0, 0, 0.366), 0.116, 0.732, tangerine, n=10)
            cyl((0, 0, 0.089), 0.274, 0.167, alloy, n=12)
            with at((0, 0, 0.814), rot=(1.071, 0, 0), scale=0.337):
                dish(bluepanel)
        motion(key, "y")
        animate(key, 24.6)


def moonwalk():
    edit(
        "Shaped a moon basin around four sprung landing pads. A folded foil skirt wraps the descent stage. The tilted dish turns above the faceted cabin. Paired tracks lead to a level platform for the survey rover."
    )
    # Keep a flat dusty centre inside the irregular ejecta ring.
    profile = [
        (9.681, 0),
        (9.538, 0.117),
        (8.314, 0.681),
        (7.913, 0.811),
        (7.611, 0.781),
        (6.716, 0.249),
        (6.316, 0.198),
    ]

    def moon(a, r, z, j):
        dr = 1 + 0.043 * cos(a * 7) + 0.026 * sin(13 * a)
        if j == len(profile) - 1:
            dr = 1
        dz = 1 + 0.183 * sin(8 * a + 0.667) + 0.123 * cos(17 * a)
        if j >= 5:
            dz = 1
        return radial(a, r * dr, z * dz)

    turned(
        O,
        profile,
        "Qaa9a95",
        n=43,
        warp=moon,
        shade=lambda a, r, z, j: mix(
            "Q887e80", "Qd5c7bb", 0.186 + 0.594 * z + 0.093 * sin(a * 9)
        ),
    )
    post_box(O, 8.043, 0.241)
    from mathutils.bvhtree import BVHTree

    shell = source.model.active
    soil = BVHTree.FromPolygons(shell.v, shell.f)

    def seat(dx, dy):
        q = source.model.world((dx, dy, 0))
        q.z = 3
        hit = soil.ray_cast(q, (0, 0, -1))[0]
        return hit.z

    for j in range(24):
        a = T * j / 24 + 0.087 * sin(j * 2.089)
        r = 7.783 + 0.429 * sin(2.437 * j)
        k = 0.284 + 0.849 * (0.497 + 0.499 * sin(1.777 * j))
        with at(radial(a, r, 0), rot=(0, 0, a)):
            cobble(
                (0.129, 0, max(0.867 * k, seat(0.129, 0) + 0.299 * k)),
                (0.921 * k, 1.319 * k, 0.866 * k),
                stain("95888a", 0.117),
                n=8,
            )
            cobble(
                (-0.592, 0.796, max(0.513 * k, seat(-0.592, 0.796) + 0.133 * k)),
                (0.524 * k, 0.638 * k, 0.512 * k),
                "a79691",
                n=6,
            )
            if k > 0.56:
                base_box(1.867, 2.189, 0.391 + 0.654 * k)
    h = 0.198
    for a in [0.815, 2.239, 3.913, 5.411]:
        # Four forked struts, spread load across a footpad with a stepped sole.
        with at((0, 0.921, h), rot=(0, 0, a)):
            foot = (3.814, 0, 0.228)
            turned(
                (3.814, 0, 0),
                [
                    (0.604, 0),
                    (0.763, 0.092),
                    (0.668, 0.183),
                    (0.499, 0.266),
                    (0.279, 0.289),
                ],
                gun,
                n=11,
            )
            stick(foot, (1.711, 0, 2.992), 0.113, brass, n=12)
            stick((3.717, 0, 0.36), (2.968, 0, 1.342), 0.152, alloy, n=11)
            for s in sides:
                beam((3.654, 0, 0.372), (1.283, s * 1.052, 1.562), 0.108, gun, 0.011)
                tube(
                    [
                        (1.323, s * 1.031, 1.567),
                        (2.558, s * 0.731, 1.268),
                        (3.694, 0, 0.372),
                    ],
                    0.047,
                    brass,
                    n=8,
                )
            base_box(1.107, 1.062, 0.391, 0, 3.819)
    with at((0, 0.921, h)):
        bell_nozzle((0, 0, 0.617), 0.936, 1.241)
        turned(
            O,
            [
                (1.446, 1.374),
                (1.944, 1.611),
                (2.071, 1.793),
                (2.116, 2.724),
                (1.921, 3.191),
                (1.679, 3.399),
            ],
            brass,
            n=16,
            shade=lambda a, r, z, j: tone(
                brass, 0.812 + 0.331 * abs(sin(4.386 * a + j))
            ),
        )
        for j in range(8):
            with at(rot=(0, 0, T * j / 8)):
                box((0, 1.961, 2.288), (0.771, 0.696, 0.901), stain(gilt, 0.127), 0.079)
                for s in sides:
                    beam(
                        (s * 0.468, 2.114, 1.714),
                        (-s * 0.517, 2.135, 2.924),
                        0.061,
                        alloy,
                    )
        cyl((0, 0, 3.216), 1.931, 0.219, coalgrey, n=11)
        # Hexagonal upper module with a pair of slanted cockpit windows.
        with at(rot=(0, 0, P / 8)):
            turned(
                O,
                [
                    (1.633, 3.287),
                    (1.853, 3.789),
                    (1.827, 4.827),
                    (1.488, 5.506),
                    (0.953, 5.911),
                ],
                ceramic,
                n=8,
            )
        for s in sides:
            with at((s * 0.534, -1.691, 4.549), rot=(0.257, -s * 0.18, s * 0.12)):
                box(O, (1.073, 0.234, 0.917), gun, 0.088)
                box((0, -0.127, 0), (0.941, 0.14, 0.776), cosmic, 0.071)
            with at((s * 1.714, 0, 4.236), rot=(0, 0, s * P / 2)):
                disk(O, 0.491, 0.232, astral, n=12)
                disk((0, -0.123, 0), 0.373, 0.143, bluepanel, n=12)
                for j in range(3):
                    cyl((j * 0.261 - 0.261, 0.238, 1.16), 0.091, 0.889, alloy, n=9)
                    ell((j * 0.261 - 0.261, 0.238, 1.616), 0.139, scarlet, n=9)
        scanning_aerial((0, 0, 5.876))
        box((0, -1.927, 3.692), (1.146, 0.243, 0.644), astral, 0.017)
        # Sloping ladder and tangerine hand rails.
        box((0, -2.496, 3.298), (1.596, 1.469, 0.146), alloy, 0.011)
        for s in sides:
            beam(
                (s * 0.552, -3.176, 3.414),
                (s * 0.552, -4.278, 0.079),
                0.076,
                alloy,
                0.016,
            )
            tube(
                [
                    (s * 0.688, -1.893, 3.247),
                    (s * 0.688, -2.036, 4.168),
                    (s * 0.688, -3.237, 4.216),
                    (s * 0.688, -3.718, 2.085),
                ],
                0.043,
                tangerine,
                n=8,
            )
        for i in range(11):
            box(
                (0, -4.186 + i * 0.099, 0.323 + i * 0.306),
                (1.211, 0.227, 0.101),
                gun,
                0.009,
            )
        post_box((0, 0, 0.816), 2.389, 4.781)
    with at((-3.509, -3.966, h)):
        cobble((0, 0, 0.322), (0.766, 0.917, 0.447), "8c7b7c", n=9)
        mast((0, 0, 0.081), 4.493, "Fd74a3b", 1.386)
    with at((2.797, -4.423, h)):
        dropoff("Rover", O, 351)
        for s in sides:
            for j in range(7):
                t = j / 6
                box(
                    (s * 0.931 + 0.669 * t * t, 1.064 + 0.279 * j, 0.008),
                    (0.331, 0.084, 0.029),
                    gun,
                    0.0,
                    rot=(0, 0, -0.502 * t),
                )


def synchrotron():
    edit(
        "Assembled a segmented blue race with copper ribs and alternating cabinets. In the middle a curved gimbal orbits the test pedestal. Amber beacons mark the base and the experimental core sits clear of the moving cage."
    )
    r = 7.016
    z = 2.984
    ice = "59b8c3"
    turquoise0 = "278493"
    ring((0, 0, z), r, 0.849, ice, n=64, k=12)
    ring((0, 0, 1.711), r, 0.128, astral, n=57, k=8)
    for j in range(14):
        a = j * T / 14 + 0.121
        c = ceramic if j % 2 else bluepanel
        with at(rot=(0, 0, a)):
            with at((0, -r, 0)):
                box((0, 0, 0.222), (2.167, 2.183, 0.444), "N898783", 0.091)
                box((0, 0, 0.961), (1.283, 1.364, 1.396), gun, 0.041)
                box((0, 0, 1.497), (1.479, 1.584, 0.267), alloy, 0.041)
                box((0, 0, 1.886), (1.636, 1.782, 0.331), astral, 0.047)
                box((0, 0, z), (1.778, 2.357, 2.267), c, 0.316, k=2)
                for s in sides:
                    box((s * 0.729, 0, z), (0.132, 2.351, 2.056), alloy, 0.041)
                    disk((0, s * 1.132, z), 0.503, 0.251, coalgrey, n=13)
                    disk((0, s * 1.276, z), 0.337, 0.137, "D59cbea", n=13, b=0.021)
                    ring((0, s * 1.284, z), 0.421, 0.077, alloy, F, n=14, k=6)
                for x in row(4, 0.296):
                    box((x, 0, z + 1.141), (0.184, 1.133, 0.268), tangerine, 0.041)
                base_box(1.949, 2.287, 4.197)
            for k in [-1, 0, 1]:
                with at(rot=(0, 0, 0.2244 + k * 0.044)):
                    ring(
                        (0, -r, z),
                        0.891,
                        0.122 if k == 0 else 0.081,
                        brass if k == 0 else turquoise0,
                        X,
                        n=14,
                        k=7,
                    )
            for x in [-0.567, 0.567]:
                tube(
                    [
                        (x, -r + 0.491, 0.533),
                        (x, -5.551, 0.414),
                        (x, -5.122, 0.221),
                        (x, -2.112, 0.221),
                        (x, -1.861, 0.443),
                        (x, -1.627, 0.914),
                    ],
                    0.089,
                    alloy,
                    n=8,
                )
    turned(
        O,
        [
            (1.997, 0),
            (2.103, 0.133),
            (1.818, 0.811),
            (1.642, 1.421),
            (1.374, 1.714),
            (1.176, 3.511),
            (1.213, 4.323),
            (1.327, 4.573),
        ],
        astral,
        n=20,
    )
    for i in range(4):
        ring((0, 0, 1.896 + i * 0.587), 1.397 - i * 0.054, 0.109, ice, n=22, k=7)
    cyl((0, 0, 4.646), 1.475, 0.322, brass, n=22, b=0.056)
    post_box(O, 1.732, 4.736)
    dropoff("Experiment", (0, 0, 4.807), 322)
    # The blue hoop runs on a stationary circular race with an open floor.
    ring((0, 0, 0.911), 3.117, 0.148, gun, n=27, k=8)
    for i in range(6):
        with at(rot=(0, 0, i * T / 6)):
            box((0, -3.111, 0.427), (0.764, 0.736, 0.854), steel, 0.046)
    with part("InnerRing", (0, 0, 4.807)):
        ring((0, 0, 1.211), 3.117, 0.138, tangerine, n=35, k=8)
        for s in sides:
            x = 3.127 * s
            beam((x, 0, 1.237), (x, 0, 4.991), 0.316, turquoise0, 0.036)
            for t in sides:
                beam((2.982 * s, 1.049 * t, 1.259), (x, 0, 3.664), 0.148, brass, 0.024)
            disk((x, 0, 4.991), 0.616, 0.343, astral, n=18)
            disk((x, 0, 4.991), 0.49, 0.467, brass, n=18)
            star((x, -0.238, 4.991), 0.388, ceramic, depth=0.117)
        for u in [-1, 1]:
            tube(
                [
                    (
                        3.127 * cos(P * j / 22),
                        u * 0.113,
                        4.977 + 3.127 * sin(P * j / 22),
                    )
                    for j in range(23)
                ],
                0.199,
                ice,
                n=9,
            )
        for j in [3, 6, 9, 12, 15]:
            a = P * j / 18
            with at((3.127 * cos(a), 0, 4.977 + 3.127 * sin(a)), rot=(0, -a, 0)):
                box(O, (0.542, 0.896, 0.427), tangerine, 0.08)
                disk((0, -0.446, 0), 0.162, 0.091, "D78ffff", n=11)
        for i in range(4):
            with at(rot=(0, 0, (i + 0.5) * P / 2)):
                box((0, -3.124, 1.306), (0.931, 0.642, 0.476), turquoise0, 0.083)
                ell((0, -3.111, 1.551), (0.208, 0.208, 0.279), "Eff762d", n=13)
    motion("InnerRing", "y")
    animate("InnerRing", 27.48)


def porthole(p, r):
    with at(p, scale=r):
        disk(O, 1.147, 0.437, alloy, n=18, b=0.096)
        disk((0, -0.238, 0), 1.017, 0.234, coalgrey, n=20, b=0.042)
        disk((0, -0.323, 0), 0.831, 0.174, bluepanel, n=19, b=0.058)
        ring((0, -0.371, 0), 0.824, 0.091, gesso, F, n=19, k=7)
        for j in range(7):
            with at(rot=(0, j * T / 7, 0)):
                disk((0, -0.233, 1.023), 0.059, 0.107, brass, n=8)
        tube(
            [
                (-0.617 * cos(a * 0.13), -0.412, 0.617 * sin(a * 0.13))
                for a in range(3, 11)
            ],
            0.044,
            "acc8d5",
            n=6,
        )


def capsule():
    edit(
        "Rounded the visitors' centre like a return capsule. Each window tilts with its wall. Two sliding leaves open on tracks on either side of a recessed vestibule. A numbered check-in pad accepts the balloon rig."
    )
    rings = [
        (5.047, 0),
        (5.319, 0.253),
        (5.454, 0.753),
        (5.394, 1.176),
        (5.281, 2.993),
        (5.117, 4.099),
        (4.342, 5.653),
        (3.012, 7.341),
        (2.686, 7.591),
    ]
    turned(O, rings, ceramic, n=36)
    cyl((0, 0, 0.561), 5.492, 1.122, astral, n=36, b=0.108)
    ring((0, 0, 1.114), 5.408, 0.113, tangerine, n=36, k=8)
    ring((0, 0, 3.721), 5.159, 0.086, bluepanel, n=36, k=8)
    post_box(O, 5.919, 4.171)
    for j in range(14):
        with at(rot=(0, 0, j * T / 14)):
            with at((0, -4.673, 5.174), rot=(-0.521, 0, 0)):
                porthole(O, 0.739)
            beam(
                (1.154, -4.897, 4.096), (0.647, -2.881, 7.347), 0.092, spacegrey, 0.007
            )
            if j:
                with at((0, -5.326, 2.281), rot=(-0.112, 0, 0)):
                    box(O, (1.567, 0.362, 1.618), spacegrey, 0.129)
                    box((0, -0.131, 0), (1.397, 0.166, 1.412), ceramic, 0.078)
                    if j % 2:
                        for h in row(5, 0.209):
                            box((0, -0.233, h), (1.203, 0.131, 0.102), astral, 0.018)
                    else:
                        disk((0, -0.204, 0), 0.613, 0.184, scarlet, n=17, b=0.019)
                        star((0, -0.316, 0), 0.49, porcelain, depth=0.088)
    turned(
        (0, 0, 7.422),
        [(2.382, 0), (2.756, 0.086), (2.834, 0.301), (2.672, 0.607), (2.314, 0.748)],
        scarlet,
        n=24,
    )
    cyl((0, 0, 8.311), 2.164, 0.577, astral, n=19, b=0.178)
    turned(
        (0, 0, 8.399),
        [(0.847, 0), (0.604, 0.317), (0.273, 0.417), (0.186, 2.141)],
        gun,
        n=11,
    )
    ell((0, 0, 10.531), 0.497, "Eff683f", n=15)
    ring((0, 0, 10.499), 0.484, 0.053, sail, n=17, k=6)
    with at((0, -5.747, 0)):
        box((0, 0, 1.847), (4.82, 1.723, 3.694), ceramic, 0.213)
        box((0, -0.842, 1.789), (4.992, 0.416, 3.387), bluepanel, 0.151)
        box((0, -1.072, 1.761), (2.376, 0.211, 2.945), coalgrey, 0.129)
        for s, name in [(-1, "Port"), (1, "Starboard")]:
            with part(name, (s * 0.551, -1.251, 1.721)), at((s * 0.551, -1.251, 1.721)):
                box(O, (1.076, 0.132, 2.647), scarlet, 0.071)
                box((0, -0.084, -0.448), (0.736, 0.136, 1.397), tangerine, 0.027)
                porthole((0, -0.094, 0.754), 0.318)
                box((-s * 0.383, -0.166, -0.268), (0.117, 0.154, 0.713), alloy, 0.018)
            motion(name, "x", [-1.047, 0] if s < 0 else [0, 1.047], "slide")
        note(drive_ratios={"Port": {"Starboard": -1}})
        animate("Port", 0.098, start=-0.516, wave=0.516, phase=-0.25)
        box((0, -1.181, 3.594), (3.662, 0.696, 0.796), astral, 0.089)
        enamel((0, -1.521, 3.572), "VISITORS", 0.367, porcelain, width=3.119)
        for s in sides:
            box((s * 2.379, -1.146, 1.779), (0.224, 0.242, 3.421), tangerine, 0.061)
            box((s * 2.054, -1.043, 3.443), (0.301, 0.482, 0.449), "Effac6c", 0.036)
        with at((0, -1.166, 0)):
            step13(3.482, 2, 0.168, 0.462)
        base_box(4.886, 1.944, 3.557)
        socket("Entry", (0, -2.809, 0))
    mast((-3.641, -4.717, 0), 5.129, "Fca4c33", 1.462)
    box((-3.644, -4.711, 0.189), (0.958, 0.893, 0.378), spacegrey, 0.061)
    with at((4.497, -5.347, 0)):
        cyl((0, 0, 0.143), 1.642, 0.286, steel, n=14, b=0.052)
        cyl((0, 0, 0.31), 1.549, 0.153, cosmic, n=14, b=0.027)
        ring((0, 0, 0.358), 1.431, 0.072, tangerine, n=22, k=6)
        dropoff("Forecast", (0, 0, 0.3865), 356)
        post_box(O, 1.734, 0.379)


def airship():
    edit(
        "Tailored the airship envelope with gold and vermilion gores, a navy keel and four tapered tail fins. A pair of propellers turn at the gondola. The entire vessel weathervanes at the bow, leaving room for a silk delivery beside the mast."
    )
    h = 12.129
    y = -7.383
    with at((0, y, 0)):
        box((0, 0, 0.283), (4.068, 3.921, 0.566), "Nb4a290", 0.071)
        base_box(4.026, 3.896, 0.577)
        lattice_tower((0, 0, 0.559), 2.233, 7.867, 5, scarlet, gesso)
        turned(
            (0, 0, 8.441),
            [(0.702, 0), (0.681, 0.393), (0.491, 0.743), (0.347, 1.907)],
            brass,
            n=12,
        )
        cyl((0, 0, 10.431), 0.294, 0.383, coalgrey, n=12)
        with at((3.481, 0.035, 0)):
            box((0, 0, 0.266), (2.573, 2.293, 0.532), astral, 0.049)
            for x in row(7, 0.357):
                box((x, 0, 0.566), (0.346, 2.279, 0.094), biscuit, 0.009)
            base_box(2.591, 2.317, 0.615)
            dropoff("Silk", (0, 0, 0.613), 349)
        socket("Entry", (0, -2.841, 0))
    with part("Airship", (0, y, h)), at((0, 0, h)):
        cyl((0, y, -0.992), 0.244, 0.997, gun, n=13)
        tube(
            [(0, y, -0.583), (0, y, -0.263), (0, y + 0.179, -0.034), (0, -6.387, 0)],
            0.21,
            brass,
            n=9,
        )
        disk((0, -6.914, 0), 0.394, 0.588, scarlet, n=13)
        stations = [
            (-6.89, 0.283, 0.277),
            (-6.684, 0.933, 0.903),
            (-6.183, 1.707, 1.648),
            (-5.291, 2.379, 2.311),
            (-4.037, 2.941, 2.867),
            (-2.111, 3.327, 3.211),
            (0.274, 3.451, 3.303),
            (2.694, 3.276, 3.09),
            (4.857, 2.978, 2.821),
            (6.444, 2.443, 2.352),
            (7.727, 1.794, 1.725),
            (8.811, 0.934, 0.898),
            (9.217, 0.451, 0.472),
            (9.332, 0.117, 0.119),
        ]
        canvas = "Ff5dca3"
        stripe = "Fc53f36"

        def tint(p, j, a):
            base = stripe if j in [2, 9] else canvas
            f = 0.93 + 0.06 * cos(a * 5) + 0.021 * sin(1.667 * j)
            return tone(base, f)

        sections(stations, canvas, n=32, q=1, axis=Y, shade=tint)
        for j in range(16):
            a = j * T / 16
            tube(
                [
                    ((rx + 0.006) * cos(a), t, (rz + 0.006) * sin(a))
                    for t, rx, rz in stations[1:-1]
                ],
                0.027,
                "e4b767",
                n=6,
            )
        for i in [3, 5, 8, 10]:
            y0, rx, rz = stations[i]
            tube(
                [
                    ((rx + 0.003) * cos(T * j / 32), y0, (rz + 0.003) * sin(T * j / 32))
                    for j in range(32)
                ],
                0.079,
                scarlet,
                n=8,
                loop=True,
            )
        for s in sides:
            x = s * 3.304
            disk((x, 0.347, 0), 1.343, 0.414, scarlet, X, n=26, b=0.091)
            disk((x + s * 0.167, 0.347, 0), 1.202, 0.178, astral, X, n=21, b=0.031)
            star((x + s * 0.269, 0.347, 0), 1.107, porcelain, depth=0.133, axis=X)
            # Spread the cabin's four suspension frames into the envelope.
            for t in sides:
                stick(
                    (s * 0.869, t * 1.891, -3.821),
                    (s * 2.113, t * 2.879, -1.934),
                    0.061,
                    brass,
                    n=8,
                )
                stick(
                    (s * 0.869, t * 1.891, -3.821),
                    (s * 1.277, t * 0.608, -2.866),
                    0.051,
                    gun,
                    n=8,
                )
        box((0, 0, -4.567), (2.516, 4.831, 1.612), astral, 0.311, k=2)
        box((0, 0, -3.842), (2.616, 4.947, 0.191), gold, 0.079)
        box((0, 0, -4.921), (2.594, 4.859, 0.149), scarlet, 0.049)
        for side, l in four_sides(2.472, 4.797):
            for t in row(4 if side % 2 else 2, 1.02):
                with at((t, -0.033, -4.353)):
                    frame_lite(0.863, 0.64, corbel, 1, 1, 0.134, "5ba2ac")
        for j in range(4):
            with at(rot=(0, j * P / 2, 0)):
                fins = [
                    (0.428, 5.796),
                    (2.118, 5.761),
                    (4.196, 7.477),
                    (4.646, 8.764),
                    (1.474, 8.619),
                    (0.489, 9.119),
                ]
                poly(fins, 0, 0.264, patina)
                poly(
                    [(3.411, 6.858), (4.166, 7.462), (4.597, 8.701), (3.639, 8.656)],
                    0,
                    0.286,
                    scarlet,
                )
                box((2.873, 8.221, 0), (2.831, 0.119, 0.316), brass, 0.028)
        for s, key in [(-1, "PortProp"), (1, "StarboardProp")]:
            x = s * 2.383
            box((s * 1.708, 0.774, -4.758), (1.478, 0.224, 0.238), brass, 0.027)
            oval_form((x, 0.827, -4.758), (0.344, 0.827, 0.362), tangerine, n=13, m=8)
            disk((x, 1.453, -4.758), 0.146, 0.521, gun, n=13)
            pin = (x, 1.798, -4.758)
            with part(key, pin), at(pin):
                disk(O, 0.184, 0.149, astral, n=11)
                for j in range(3):
                    with at(rot=(0, j * T / 3, 0)):
                        poly(
                            [
                                (0, 0.077),
                                (0.156, 0.286),
                                (0.186, 0.639),
                                (0.116, 0.937),
                                (-0.091, 0.932),
                                (-0.124, 0.694),
                                (-0.093, 0.258),
                            ],
                            0,
                            0.109,
                            brass,
                            F,
                        )
                        box((0.016, 0, 0.884), (0.186, 0.122, 0.148), scarlet, 0.031)
            motion(key, "z")
            animate(key, s * 288)
    motion("Airship", "y", [-25, 25])
    animate("Airship", 0.024, wave=23.92)


def stratosphere():
    edit(
        "Set the summit station into angled rock courses. Added a glazed ribbed dome over a turning scanner, a red signal tower with an access ladder and an apron for the replacement dish."
    )
    # Erosion changes from the heavy dark sole up to the pale summit.
    for j, (dx, dy, z, w, d, h, ink) in enumerate(
        [
            (0, 0, 1.172, 8.861, 7.144, 1.172, "655f69"),
            (0.239, 0.651, 2.734, 7.884, 6.754, 1.262, "827a81"),
            (-0.331, 0.182, 3.994, 7.413, 6.198, 0.911, "958b89"),
            (-0.152, 0.364, 4.967, 7.181, 5.761, 0.984, "7d7682"),
        ]
    ):
        crag(
            (dx, dy, z),
            (w, d, h),
            ink,
            rot=(0, 0, 0.113 * j),
            solid=False,
            n=9,
            rough=0.121,
            heel=0.176,
            cap=0.173,
            veins=[((0.059, -0.104, 1), 0.241, 0.169, "ac9f97")],
        )
        base_box(1.692 * w, 1.674 * d, h * 2, z - h, dx, dy)
    for i, x in enumerate([-6.763, -4.932, -2.157, 1.392, 3.941, 5.312]):
        h = 0.691 + 0.756 * sin(i * 0.687 + 1.132) ** 2
        cobble((x, -4.232, h), (1.534, 1.978, h), "766d79", n=9, seam=i % 2 == 1)
    h = 5.793
    with at((-0.864, 0.244, h)):
        cyl((0, 0, 0.209), 5.467, 0.418, alloy, n=24, b=0.077)
        cyl((0, 0, 0.634), 4.534, 0.611, astral, n=22, b=0.093)
        cyl((0, 0, 1.844), 4.283, 2.817, ceramic, n=24, b=0.107)
        cyl((0, 0, 2.409), 4.321, 1.377, bluepanel, n=24, b=0.103)
        ring((0, 0, 1.686), 4.285, 0.128, tangerine, n=26, k=7)
        post_box(O, 4.786, 3.586)
        for j in range(24):
            with at(rot=(0, 0, j * T / 24)):
                box((0, -4.277, 2.466), (0.176, 0.192, 1.549), astral, 0.014)
                if j != 0:
                    beam((0, -5.208, 0.346), (0, -5.208, 1.554), 0.076, astral, 0.009)
        for k in [0.596, 1.421]:
            tube(
                [radial(-P / 2 + T * i / 24, 5.208, k) for i in range(1, 24)],
                0.056,
                astral,
                n=8,
            )
        box((0, -4.477, 1.799), (2.431, 0.661, 2.963), ceramic, 0.109)
        box((0, -4.847, 1.597), (1.542, 0.227, 2.383), scarlet, 0.087)
        porthole((0, -4.977, 2.131), 0.483)
        box((0.471, -5.084, 1.243), (0.077, 0.242, 0.411), alloy, 0.016)
        box((0, -4.778, 3.132), (2.627, 1.417, 0.224), astral, 0.024)
        box((0, -6.367, 0.317), (1.749, 2.731, 0.22), alloy, 0.024)
        for i in [-1, 1]:
            tube(
                [
                    (i * 0.811, -5.188, 1.449),
                    (i * 0.811, -7.123, 1.449),
                    (i * 0.477, -7.778, 1.013),
                    (i * 0.477, -8.926, -5.691),
                ],
                0.089,
                astral,
                n=9,
            )
            beam(
                (i * 0.817, -6.136, 0.311),
                (i * 0.817, -6.137, 1.457),
                0.107,
                astral,
                0.011,
            )
            beam(
                (i * 0.742, -7.441, 0.272),
                (i * 0.742, -4.521, -1.792),
                0.126,
                astral,
                0.021,
            )
        for z in row(18, 0.351):
            box((0, -8.409 + 0.172 * z, z - 2.612), (1.091, 0.196, 0.083), steel, 0.009)
        # The summit drive can be seen through the translucent skin.
        cyl((0, 0, 3.439), 4.651, 0.371, astral, n=27, b=0.073)
        cyl((0, 0, 3.893), 4.439, 0.667, ceramic, n=28, b=0.064)
        ring((0, 0, 4.132), 4.39, 0.143, bluepanel, n=33, k=8)
        cyl((0, 0, 5.091), 0.496, 1.796, gun, n=13)
        cyl((0, 0, 6.091), 0.631, 0.264, bluepanel, n=13)
        with part("Radar", (0, 0, 6.229)):
            box((0, 0, 6.581), (0.756, 0.639, 0.693), tangerine, 0.049)
            cyl((0, 0, 7.147), 0.242, 0.844, alloy, n=13)
            with at((0, 0, 7.622), rot=(1.183, 0, 0), scale=0.928):
                dish(bluepanel)
                box((0, 0, -0.363), (3.717, 0.396, 0.491), gun, 0.071)
                for s in sides:
                    beam(
                        (s * 1.664, 0, -0.353),
                        (s * 2.114, 0, 0.614),
                        0.139,
                        alloy,
                        0.017,
                    )
        motion("Radar", "y")
        animate("Radar", 76.16)
        n = 21

        def radome(j, k):
            a = T * j / n
            t = 1.513 * k / 12
            return radial(a, 4.194 * cos(t), 4.168 + 6.864 * sin(t))

        for j in range(n):
            panel = [[radome(i, k) for i in [j, j + 1]] for k in range(13)]
            surface(panel, "Gbedede", back="Gbedede", thickness=0.037)
            tube([radome(j, k) for k in range(13)], 0.056, alloy, n=6)
        for k in [2, 5, 8, 10]:
            tube([radome(j, k) for j in range(n)], 0.063, alloy, n=7, loop=True)
        ell((0, 0, 11.031), (0.404, 0.4, 0.271), alloy, n=13)
        ell((0, 0, 11.248), 0.184, "Eff4736", n=11)
    # The mast is cut into the east cliff with independent vertical access.
    box((5.721, 0.787, 4.677), (2.902, 2.917, 2.972), "N817671", 0.083)
    lattice_tower((5.713, 0.789, 6.117), 1.591, 11.194, 7)
    cyl((5.713, 0.789, 17.741), 0.219, 1.407, alloy, n=11)
    ell((5.713, 0.789, 18.584), 0.377, "Eff6544", n=13)
    with at((-6.953, -8.327, 0)):
        cyl((0, 0, 0.332), 2.251, 0.664, "N999394", n=13, b=0.073)
        cyl((0, 0, 0.754), 2.111, 0.204, astral, n=13, b=0.023)
        ring((0, 0, 0.823), 1.972, 0.051, hazard_line, n=16, k=7)
        dropoff("Spare", (-0.177, -0.217, 0.856), 338)
        post_box(O, 2.252, 0.842)
    socket("Entry", (-0.864, -9.784, 0))
