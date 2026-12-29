"""The public gardens. Seats are measured at the sitting surface.
Give moving groups an origin on the real trunnion."""

from townscape import *
from growth import leaf_blade, petal, leaves, cloud, leafy_pad, shrub_rose, spread
from highstreet import char_fish

lagoon = "M20807b"
saffron = "Mefaf36"
sandstone = "Qd5bc91"
salmon = "Me45439"


def coping(p, r, w, h, count, c, twist=0):
    with at(p, (0, 0, twist)):
        for j in range(count):
            half = P / count - 0.0021
            with at(O, (0, 0, T * j / count)):
                rings = []
                e = min(h * 0.118, w * 0.097)
                for z, b in [(-h / 2, e), (-h / 2 + e, 0), (h / 2 - e, 0), (h / 2, e)]:
                    points = []
                    for sign in (1, -1):
                        radius = r + sign * (w * 0.5 - b)
                        for i in range(4):
                            a = (i / 1.5 - 1) * (half - b / r) * sign
                            points.append((radius * cos(a), radius * sin(a), z))
                    rings.append(points)
                skin(
                    rings,
                    tone(c, [0.948, 0.988, 1.021, 0.969, 1.043][j % 5]),
                    flat=True,
                )


def carp_pool():
    edit(
        "Rebuilt the fountain around three cast river fish. Their mouths throw separate parabolic streams onto ripple rings. The raised basin has an inlaid tile course, individually cut coping stones and a stepped foot. Water, jets and stone can be shown separately."
    )
    turned(
        O,
        [
            (2.237, 0),
            (2.292, 0.081),
            (2.284, 0.117),
            (2.166, 0.158),
            (2.12, 0.245),
            (2.132, 0.497),
            (1.965, 0.515),
            (1.963, 0.168),
        ],
        sandstone,
        n=48,
    )
    turned(
        O,
        [(2.137, 0.236), (2.139, 0.424), (2.103, 0.424), (2.104, 0.236)],
        "J277e81",
        n=48,
        closed=True,
    )
    coping((0, 0, 0.511), 2.055, 0.374, 0.152, 20, "Qefd9aa")
    for i in range(36):
        with at(O, (0, 0, T * i / 36)):
            box(
                (0, -2.135, 0.33),
                (0.092, 0.031, 0.092),
                gloss("ffdd82"),
                0.007,
                (0, P / 4, 0),
            )
    turned(
        O,
        [
            (0.898, 0.149),
            (0.886, 0.411),
            (0.812, 0.499),
            (0.702, 0.546),
            (0.564, 1.104),
            (0.706, 1.198),
            (0.721, 1.266),
            (0.592, 1.289),
        ],
        sandstone,
        n=24,
        shade=lambda a, r, z, k: tone(
            sandstone, 0.822 + 0.054 * sin(12 * a) + z * 0.153
        ),
    )
    for z, r in [(0.58, 0.688), (1.168, 0.687)]:
        ring((0, 0, z), r, 0.032, patina, n=24, k=6)
    turned(
        (0, 0, 1.24),
        [
            (0.261, 0),
            (0.318, 0.083),
            (0.226, 0.163),
            (0.117, 0.541),
            (0.207, 0.631),
            (0.104, 0.691),
        ],
        "M548972",
        n=12,
    )
    ell((0, 0, 1.975), (0.178, 0.178, 0.246), brass, n=14)
    mouths = []
    for i in range(3):
        angle = i * T / 3 - 0.124
        with at(O, (0, 0, angle)):
            with at((0, -0.528, 1.478), (0, 0.495, P / 2), 0.641):
                char_fish(O, back="M25746a", belly="Mbbbe71", sign=True)
                cyl((-1.008, 0, 0), 0.086, 0.109, brass, X, n=12)
            point = (0, -1.105, 1.791)
            socket("Jet%d" % i, point)
            mouths.append((point, angle))
    tune(lambda p, d, c: c == cream and d.z < 0.078, scale=1.43, expected=24)
    round_post((0, 0, 0.276), 2.209, 0.552)
    round_post((0, 0, 0.906), 0.756, 1.583)
    with part("Pool", (0, 0, 0.443)):
        cyl((0, 0, 0.388), 1.998, 0.11, "W54b7bb", n=48, b=0.004)
    with part("Jets", (0, 0, 0.443)):
        for p, angle in mouths:
            with at(O, (0, 0, angle)):
                path = [
                    (0, p[1] - t * 0.628, p[2] + 1.291 * t - 2.646 * t * t)
                    for t in [j / 23 for j in range(24)]
                ]
                tube(path, 0.032, "W94e3ed", n=7)
                for r in [0.103, 0.178, 0.249]:
                    ring((0, -1.733, 0.446), r, 0.009, "Wbff2e7", n=18, k=5)
                for k in range(5):
                    ell(
                        rad(k * T / 5, 0.079, 0.472 + 0.017 * cos(k * 2.413))
                        + V((0, -1.733, 0)),
                        (0.023, 0.024, 0.051),
                        ice,
                        n=6,
                        m=3,
                    )
    note(water_parts=["Pool", "Jets"], surface_height=0.443)


def picnic():
    edit(
        "Drew a picnic trestle from splayed timbers with diagonal stays, a recessed central bearer and projecting pegs. Separated all planks and turned the two seats in each row toward the tabletop."
    )
    fir = "Bbd7040"
    for x in [-0.864, 0.864]:
        beam((x, 0, 0.691), (x * 0.211, 0, 0.357), 0.101, fir, 0.007)
        box((x, 0, 0.728), (0.147, 1.022, 0.127), board("945135"), 0.011)
        box((x, 0, 0.381), (0.137, 2.054, 0.12), fir, 0.014)
        for s in sides:
            beam(
                (x, s * 0.769, 0.023),
                (x, s * 0.291, 0.792),
                0.131,
                board("9a5131"),
                0.009,
            )
            for z, y in [(0.396, 0.583), (0.734, 0.324)]:
                cyl((x * 1.069, y * s, z), 0.042, 0.053, iron, X, n=6)
                cyl((x * 1.1, y * s, z), 0.027, 0.047, steel, X, n=6)
            blocker((x, s * 0.505, 0.409), (0.127, 0.148, 0.861), (s * 0.542, 0, 0))
    box((0, 0, 0.356), (2.056, 0.127, 0.136), fir, 0.012)
    for j, y in enumerate(row(5, 0.205)):
        box(
            (0, y, 0.822),
            (2.571, 0.193, 0.088),
            tone(board("d7894d"), 1 - 0.081 * (j % 3)),
            0.011,
        )
        for x in [-0.86, 0.86]:
            cyl((x, y, 0.866), 0.017, 0.008, gun, n=8, b=0)
    blocker((0, 0, 0.823), (2.569, 1.019, 0.086))
    socket("Table", (0, 0, 0.866))
    for s in sides:
        for j in [-1, 0, 1]:
            y = s * (0.867 + 0.143 * j)
            box(
                (0, y, 0.471),
                (2.654, 0.131, 0.074),
                tone(board("d08246"), 1 - 0.037 * j),
                0.012,
            )
            for x in [-0.864, 0.864]:
                cyl((x, y, 0.509), 0.014, 0.008, gun, n=7, b=0)
        blocker((0, s * 0.867, 0.466), (2.631, 0.421, 0.085))
        for i in sides:
            place_seat(
                "Seat%d%d" % (int(s > 0), int(i > 0)),
                (i * 0.593, 0.867 * s, 0.508),
                P if s < 0 else 0,
            )


def playground():
    edit(
        "Hung two scoop seats on separate bearing sleeves. Split each suspension into a pair of lower legs with protective grips. Braced tubular frames meet cast end fittings and four ground shoes. Seat sockets follow their pendulums."
    )
    h = 3.207
    for s in sides:
        for t in sides:
            p = (s * 2.119, t * 1.097, 0.066)
            q = (s * 1.916, 0, h)
            stick(p, q, 0.076, lagoon, n=10)
            bar_bound(p, q, 0.076)
            cyl(p, 0.146, 0.132, gun, n=10)
        tube([(s * 1.997, -0.702, 1.206), (s * 1.997, 0.702, 1.206)], 0.046, saffron)
        cyl((s * 1.944, 0, h), 0.147, 0.323, lagoon, X, n=12)
        cyl((s * 2.106, 0, h), 0.114, 0.029, brass, X, n=9)
    cyl((0, 0, h), 0.091, 4.187, saffron, X, n=16)
    round_post((0, 0, h), 0.099, 4.187, X)
    for i, x in enumerate([-0.855, 0.855]):
        key = "Swing_%d" % i
        for t in sides:
            for q in sides:
                cyl((x + t * 0.324 + q * 0.083, 0, h), 0.116, 0.039, gun, X, n=12)
        with part(key, (x, 0, h)), at((x, 0, 0)):
            for t in sides:
                u = t * 0.324
                with at((u, 0, h), axes(X)):
                    cutout(
                        oval(0, 0, 0.144, n=16), [oval(0, 0, 0.098, n=16)], 0.119, iron
                    )
                stick((u, 0, h - 0.132), (u, 0, 0.871), 0.019, steel, n=7)
                cyl((u, 0, 1.242), 0.035, 0.773, saffron, n=9)
                for q in sides:
                    stick((u, 0, 0.911), (t * 0.361, 0.143 * q, 0.52), 0.026, iron, n=7)
                    cyl((t * 0.358, 0.143 * q, 0.544), 0.047, 0.076, gun, X, n=8)
                ell((u, 0, 0.874), 0.054, gun, n=8, m=4)
            line = [
                (0.387 * cos(a), 0, 0.452 + 0.113 * cos(a) ** 4)
                for a in [j * P / 16 for j in range(17)]
            ]
            strip(line, 0.421, 0.071, salmon if i == 0 else "M3179aa", right=Y)
            place_seat("Seat%d" % i, (0, 0, 0.4875))
            blocker((0, 0, 0.481), (0.758, 0.411, 0.088))
        motion(key, "x", [-54, 54])
    note(clearance=["Swing_0", "Swing_1"], display_pose={"Swing_0": -36, "Swing_1": 24})


def chute():
    edit(
        "Lofted the slide along a curved descent with a rolled end and a short horizontal runout. Twin safety rails follow the changing slope. Rungs are broad, each has a grip strip and the landing connects to the top platform."
    )
    path = bez(
        [(-2.039, 0, 0.314), (-0.649, 0, 0.056), (-0.334, 0, 2.166), (1.151, 0, 2.166)],
        24,
    )
    strip(path, 0.827, 0.067, "efad39", right=Y)
    for u in range(0, 24, 3):
        a, b = path[u], path[u + 3]
        mid = (a + b) * 0.5
        blocker(
            mid,
            (V(b - a).length + 0.042, 0.811, 0.078),
            (0, -atan2(b[2] - a[2], b[0] - a[0]), 0),
        )
    for s in sides:
        rail = [V(p) + V((0, 0.399 * s, 0.116)) for p in path]
        strip(rail, 0.094, 0.309, salmon, right=Y)
        tube([p + V((0, 0, 0.127)) for p in rail], 0.059, salmon, n=8)
        for x in (0.863, 1.51):
            bar_bound((x, s * 0.389, 0.039), (x, s * 0.389, 2.12), 0.051)
            cyl((x, s * 0.389, 1.067), 0.061, 2.134, lagoon, n=10)
            cyl((x, s * 0.389, 0.057), 0.118, 0.114, gun, n=10)
        rail = [
            (2.312, s * 0.402, 0.034),
            (1.615, s * 0.402, 2.168),
            (1.471, s * 0.402, 2.832),
            (0.918, s * 0.402, 2.832),
            (0.815, s * 0.402, 2.123),
        ]
        tube(rail, 0.058, lagoon, n=9)
        bar_bound(rail[0], rail[1], 0.061)
        cyl((2.312, s * 0.402, 0.041), 0.098, 0.082, gun, n=9)
        box((1.196, s * 0.403, 2.331), (0.701, 0.091, 0.327), salmon, 0.051)
        box((1.189, s * 0.403, 2.834), (0.463, 0.136, 0.127), saffron, 0.054)
    for j in range(1, 8):
        with at((2.322 - j * 0.087, 0.0, 0.269 * j)):
            box(O, (0.196, 0.873, 0.071), lagoon, 0.012)
            box((0.031, 0, 0.036), (0.076, 0.63, 0.015), rubber, 0.003)
            blocker(O, (0.196, 0.86, 0.075))
    tube(
        [
            (-1.568, -0.327, 0.319),
            (-1.568, -0.274, 0.043),
            (-1.568, 0.274, 0.043),
            (-1.568, 0.327, 0.319),
        ],
        0.043,
        lagoon,
    )
    box((1.377, 0, 2.135), (0.529, 0.907, 0.123), lagoon, 0.018)
    blocker((1.377, 0, 2.135), (0.529, 0.899, 0.117))
    socket("Top", (1.289, 0, 2.201))
    socket("Runout", (-2.025, 0, 0.346))
    note(descent=[world_point(V(v) + V((0, 0, 0.034))) for v in path[::-1]])


def balance_beam():
    edit(
        "Reshaped the seesaw around a free spindle. The two inverted tyre sections are ground stops. The handles curve back toward contrasting seats with individual rider markers on the plank."
    )
    height = 0.793
    c = "M247b78"
    for s in sides:
        with at((0, 0.283 * s, 0)):
            for t in sides:
                beam((t * 0.371, 0, 0.048), (0, 0, height), 0.128, c, 0.012)
                box((t * 0.371, 0, 0.036), (0.26, 0.187, 0.072), iron, 0.014)
            box((0, 0, 0.311), (0.587, 0.112, 0.109), c, 0.017)
            cyl((0, s * 0.051, height), 0.163, 0.233, c, Y, n=16)
            cyl((0, s * 0.179, height), 0.088, 0.046, brass, Y, n=10)
            blocker((0, 0, 0.346), (0.511, 0.131, 0.688))
    with part("Balance", (0, 0, height)), at((0, 0, height)):
        cyl(O, 0.11, 0.43, steel, Y, n=16)
        box(O, (3.673, 0.277, 0.161), board("da8745"), 0.022)
        blocker(O, (3.657, 0.274, 0.155))
        for i, s in enumerate(sides):
            with at((s * 1.569, 0, 0.109)):
                press(
                    O,
                    [
                        (-0.041, 0.514, 0.496, 0.148),
                        (0.017, 0.562, 0.536, 0.151),
                        (0.098, 0.533, 0.491, 0.123),
                        (0.113, 0.504, 0.47, 0.111),
                    ],
                    salmon if i == 0 else saffron,
                )
                place_seat("Seat%d" % i, (0, 0, 0.113), -s * P / 2)
                blocker((0, 0, 0.042), (0.526, 0.477, 0.15))
            with at((s * 1.568, 0, -0.104), axes(F)):
                contour = [
                    (0.255 * cos(P * j / 12), -0.253 * sin(P * j / 12))
                    for j in range(13)
                ] + [
                    (0.136 * cos(P * j / 12), -0.137 * sin(P * j / 12))
                    for j in range(12, -1, -1)
                ]
                poly(contour, 0, 0.231, rubber)
                for j in [-1, 1]:
                    box((j * 0.171, 0, 0), (0.107, 0.099, 0.24), gun, 0.01)
            for q in sides:
                tube(
                    [
                        (s * 1.08, 0.08 * q, 0.04),
                        (s * 1.146, 0.094 * q, 0.47),
                        (s * 1.223, 0.119 * q, 0.563),
                        (s * 1.226, 0.319 * q, 0.563),
                    ],
                    0.032,
                    c,
                )
                cyl((s * 1.226, q * 0.239, 0.563), 0.051, 0.243, iron, Y, n=9)
            box((s * 1.11, 0, 0.093), (0.152, 0.271, 0.07), gun, 0.018)
    motion("Balance", "z", [-16.19, 16.19])
    note(clearance=["Balance"], display_pose={"Balance": -15})


def climbing_net():
    edit(
        "Replaced radial hoops with a triangulated climbing frame. Stepped the mesh from ten ground anchors to a five-way crown, with inset sockets at the joints. The lower rung is interrupted at the entrance."
    )
    rings = []
    for k, (n, r, h, shift) in enumerate(
        [
            (10, 1.693, 0.091, -P / 2 - P / 10),
            (10, 1.436, 0.878, -P / 2),
            (5, 0.896, 1.461, -P / 2 + P / 10),
            (1, 0, 1.75, 0),
        ]
    ):
        points = [
            rad(shift + T * j / n, r, h + 0.065 * (j % 2) if k == 1 else h)
            for j in range(n)
        ]
        rings.append(points)
        for j, p in enumerate(points):
            if not k:
                cyl(p, 0.139, 0.182, iron, n=10)
            ell(p, 0.078 if k else 0.092, "M5a6464" if k < 3 else saffron, n=8, m=4)
            if k in (1, 2):
                outer = p + rad(shift + T * j / n, 0.058)
                cyl(outer, 0.041, 0.031, saffron, axis=outer - p, n=6)

    def link(a, b, c):
        stick(a, b, 0.034, c, n=7)
        bar_bound(a, b, 0.035)

    for k, ring0 in enumerate(rings[:3]):
        for j, p in enumerate(ring0):
            if k or j:
                link(p, ring0[(j + 1) % len(ring0)], [lagoon, saffron, salmon][k])
            if k == 0:
                for t in (0, -1):
                    link(p, rings[k + 1][j + t], lagoon)
            if k == 1:
                link(p, rings[2][j // 2], lagoon)
                if not j % 2:
                    link(p, rings[2][j // 2 - 1], salmon)
            if k == 2:
                link(p, rings[3][0], saffron)
    socket("Inside", O)


def petunias():
    edit(
        "Made a cast terracotta window trough with a rolled lip, foot pads and three recessed panels. Filled it with layered nasturtium leaves, orange and gold flowers and stems trailing over the edges."
    )
    c = "Jb25b3b"
    for x in [-0.951, 0.951]:
        box((x, 0, 0.065), (0.271, 0.667, 0.13), "Qb27f5f", 0.019)
    press(
        O,
        [
            (0.101, 2.066, 0.619, 0.119),
            (0.162, 2.135, 0.664, 0.092),
            (0.526, 2.289, 0.816, 0.118),
            (0.542, 2.274, 0.81, 0.138),
        ],
        c,
    )
    press(
        O,
        [
            (0.488, 2.379, 0.909, 0.119),
            (0.518, 2.446, 0.946, 0.127),
            (0.629, 2.471, 0.954, 0.133),
            (0.658, 2.373, 0.893, 0.128),
            (0.653, 2.168, 0.689, 0.076),
            (0.587, 2.151, 0.683, 0.063),
        ],
        "Je79e62",
    )
    press(
        O,
        [
            (0.541, 2.219, 0.704, 0.076),
            (0.635, 2.165, 0.683, 0.077),
            (0.671, 2.131, 0.626, 0.082),
        ],
        "S68452f",
    )
    for s in sides:
        for x in [-0.715, 0, 0.715]:
            with at((x, 0.378 * s, 0.343), (0.192 if s < 0 else -0.192, 0, 0)):
                gasket(O, 0.572, 0.204, 0.072, 0.018, "Jd38452", n=3, k=6)
                with at((0, 0.013 * s, 0), (0, 0, 0 if s == -1 else P)):
                    for t in sides:
                        ell(
                            (0.078 * t, -0.002, 0),
                            (0.103, 0.023, 0.039),
                            gloss("f7c780"),
                            (0, -0.486 * t, 0),
                            n=8,
                            m=4,
                        )
    blocker((0, 0, 0.343), (2.351, 0.846, 0.617))
    for j in range(8):
        a = 1.964 * j
        base = V((-0.984 + 0.281 * j, 0.145 * sin(a), 0.639))
        head = base + rad(a, 0.124, 0.354 + 0.143 * sin(j * 1.577))
        stick(base, head, 0.016, "628335", n=6)
        cloud(
            base.lerp(head, 0.236), (0.258, 0.241, 0.177), "508837", order=7, facets=3
        )
        for k in range(6):
            angle = 2.4 * k + a
            p = base.lerp(head, 0.316 + 0.057 * k)
            d = rad(angle, 0.251, 0.183 - 0.018 * k)
            stick(p, p + d * 0.766, 0.009, "70943e", n=5)
            with at(p + d * 0.718, (0.381, 0.313 * sin(j + k), angle)):
                loop = [
                    rad(T * m / 10, 0.132, -0.016 + 0.029 * sin(T * m / 10 + 0.752))
                    for m in range(10)
                ]
                crown = [V((0, 0, 0.027)), *loop, V((0, 0, -0.048))]
                mesh(
                    crown,
                    [(0, 1 + m, 1 + (m + 1) % 10) for m in range(10)]
                    + [(11, 1 + (m + 1) % 10, 1 + m) for m in range(10)],
                    vary("76a536", 0.148),
                )
        for k in range(2):
            d = rad(a + 2.378 * k, 0.721, 0.788)
            b = head + d * 0.081 * k
            stick(head - d * 0.009, b + d * 0.013, 0.009, "78993c", n=6)
            with at(b, axes(d), 0.139 if not k else 0.092):
                ink = ["e95721", "ffb42b", "f47922", "fbb12d"][(j + k * 2) % 4]
                for m in range(5):
                    angle = m * T / 5
                    petal(O, rad(angle, 1, 0.339), 0.67, ink, camber=0.113)
                ell((0, 0, 0.18), (0.309, 0.316, 0.262), "fbda55", n=6, m=4)


def robin_bath():
    edit(
        "Carved a fluted birdbath, lowered its water line below the rim and set a robin on the edge. Its russet bib, fine toes, folded wing tips and pale eye rings read from either side. The robin and pool can be removed."
    )
    c = "Qd4c398"
    turned(
        O,
        [
            (0.327, 0),
            (0.364, 0.021),
            (0.361, 0.119),
            (0.264, 0.149),
            (0.229, 0.192),
            (0.197, 0.331),
            (0.134, 0.878),
            (0.17, 0.947),
            (0.269, 0.983),
            (0.336, 1.053),
            (0.542, 1.108),
            (0.607, 1.194),
            (0.592, 1.211),
            (0.537, 1.206),
            (0.483, 1.123),
            (0.271, 1.081),
        ],
        c,
        n=32,
        warp=lambda a, r, z, j: rad(
            a, r * (1 + (0.062 * cos(8 * a) if 4 <= j <= 7 else 0)), z
        ),
        shade=lambda a, r, z, j: tone(
            c, 1 - (0.122 * (1 - cos(8 * a)) if 4 <= j <= 7 else 0)
        ),
    )
    ring((0, 0, 0.978), 0.224, 0.038, patina, n=20)
    round_post((0, 0, 0.569), 0.232, 1.138)
    round_post((0, 0, 1.13), 0.574, 0.143)
    with part("Pool", (0, 0, 1.171)):
        cyl((0, 0, 1.153), 0.521, 0.036, "W8fcfca", b=0.003, n=32)
        for rr in [0.096, 0.167]:
            ring((0.147, 0, 1.172), rr, 0.005, "Wdeeee2", n=18, k=5)
    pos = (0.552, 0.087, 1.208)
    socket("Perch", pos)
    with part("Robin", pos), at(pos, (0, 0, 0.681)):
        plum = "664632"
        for s in sides:
            stick((0, s * 0.046, 0.006), (0.012, s * 0.048, 0.117), 0.009, iron, n=6)
            for j in range(2):
                stick(
                    (0, s * 0.046, 0.017),
                    (-0.059, 0.044 * s + j * 0.029, 0.004),
                    0.008,
                    iron,
                    n=5,
                )
        ell((0, 0, 0.142), (0.173, 0.11, 0.108), bone, (0, 0.364, 0), n=13)
        ell((0.049, 0, 0.179), (0.146, 0.106, 0.099), plum, (0, 0.421, 0), n=12)
        ell((-0.119, 0, 0.253), 0.101, plum, n=13)
        ell((-0.151, 0, 0.211), (0.077, 0.091, 0.115), "d55b22", (0, -0.659, 0), n=13)
        stick((-0.189, 0, 0.245), (-0.295, 0, 0.224), 0.036, iron, 0.002, n=7)
        for s in sides:
            ell((-0.158, s * 0.081, 0.279), 0.022, bone, n=7)
            ell((-0.161, s * 0.091, 0.279), 0.018, ink, n=8)
            ell(
                (0.064, 0.087 * s, 0.167),
                (0.139, 0.041, 0.057),
                "8f644c",
                (0, 0.416, 0.114 * s),
                n=11,
            )
            for j in range(3):
                ell(
                    (0.113, 0.113 * s, 0.124 + j * 0.016),
                    (0.077, 0.012, 0.011),
                    plum,
                    (0, 0.291, 0),
                    n=7,
                    m=3,
                )
            petal((0.068, 0.022 * s, 0.162), (0.377, 0.05 * s, 0.187), 0.049, plum)
    note(water_parts=["Pool"], surface_height=1.171)


def wishing_well():
    edit(
        "Coursed the stone drum around an open shaft. The stave bucket rises on a measured fall and turns the crank to match the line taken up by the spindle. Lapped cedar shingles sit on a braced roof."
    )
    for j in range(4):
        coping(
            (0, 0, 0.108 + 0.216 * j),
            1.041,
            0.361,
            0.217,
            13,
            ["Qc8a384", "Qa88e73", "Qc8ac8a", "Qb69e81"][j],
            j * P / 13,
        )
    coping((0, 0, 0.957), 1.035, 0.482, 0.199, 13, "Qefd4ac", 4 * P / 13)
    turned(
        O,
        [(1.152, 0.019), (1.144, 0.981), (0.947, 0.981), (0.917, 0.019)],
        "Q6b5554",
        n=28,
        closed=True,
    )
    cyl((0, 0, 0.105), 0.947, 0.186, "W42757d", n=24)
    round_post((0, 0, 0.516), 1.214, 1.032)
    wood0 = "B713e2d"
    h = 2.527
    for s in sides:
        x = 1.063 * s
        box((x, 0, 2.139), (0.193, 0.229, 2.511), caramel, 0.014)
        box((x, 0, 1.169), (0.241, 0.277, 0.232), gun, 0.017)
        for y in sides:
            beam((x, 0, 2.84), (x, 0.721 * y, 3.318), 0.121, wood0, 0.011)
            cyl((x, 0.132 * y, 1.174), 0.036, 0.027, brass, Y, n=8)
        cyl((x, 0, h), 0.146, 0.267, gun, X, n=14)
        blocker((x, 0, 2.126), (0.211, 0.226, 2.314))
        box((x, 0, 3.343), (0.174, 2.357, 0.188), wood0, 0.012)
    with part("Spindle", (0, 0, h)):
        cyl((0, 0, h), 0.121, 1.855, caramel, X, n=20)
        for s in sides:
            cyl((s * 0.707, 0, h), 0.171, 0.061, wood0, X, n=16)
        for x in row(11, 0.043):
            ring((x, 0, h), 0.136, 0.023, board("d59e5a"), X, n=18, k=6)
        cyl((1.297, 0, h), 0.087, 0.198, steel, X, n=12)
        beam((1.359, 0, h - 0.317), (1.359, 0, h + 0.059), 0.077, gun, 0.01)
        cyl((1.522, 0, h - 0.31), 0.057, 0.367, caramel, X, n=10)
        socket("Crank", (1.552, 0, h - 0.31))
    motion("Spindle", "x")
    # The cable shrinks toward its upper pivot. Keep the independent revolute
    # and sliding groups clear of each other at the limits of their travel.
    length = 1.451
    with part("Rope", (0, -0.17855, h)):
        cyl(
            (0, -0.17855, h - length * 0.5),
            0.019,
            length - 0.0012,
            board("d49e5b"),
            n=8,
            b=0,
        )
    with at((0, -0.17855, h - length)), part("Bucket"):
        tube(
            [
                (-0.256, 0, -0.382),
                (-0.255, 0, -0.191),
                (-0.13, 0, -0.071),
                (0, 0, -0.0185),
                (0.13, 0, -0.071),
                (0.255, 0, -0.191),
                (0.256, 0, -0.382),
            ],
            0.018,
            iron,
        )
        cyl((0, 0, -0.023), 0.028, 0.0455, brass, n=9, b=0.004)
        for s in sides:
            cyl((s * 0.227, 0, -0.386), 0.036, 0.098, iron, X, n=9)
        turned(
            O,
            [(0.182, -0.731), (0.239, -0.287), (0.217, -0.278), (0.153, -0.689)],
            caramel,
            n=13,
            shade=lambda a, r, z, k: tone(caramel, 0.856 + 0.19 * cos(a * 4)),
        )
        for z, r in [(-0.677, 0.186), (-0.366, 0.23)]:
            ring((0, 0, z), r, 0.021, gun, n=16, k=6)
        socket("Pail", (0, 0, -0.685))
    motion("Bucket", "y", [0, 1.186], "slide")
    note(
        clearance=["Spindle", "Bucket"],
        drive_ratios={"Bucket": {"Spindle": -180 / P / 0.159}},
        falls=[dict(cable="Rope", driver="Bucket", length=length)],
        display_pose={"Bucket": 0.991},
    )
    for x in [-1.329, 1.329]:
        for s in sides:
            beam((x, 0, 4.367), (x, s * 1.286, 3.254), 0.164, wood0, 0.016)
        box((x, 0, 3.377), (0.131, 2.312, 0.137), caramel, 0.011)
    box((0, 0, 4.356), (3.178, 0.164, 0.211), wood0, 0.019)
    for s in sides:
        with at((0, 0.653 * s, 3.866), (-0.709 * s, 0, 0)):
            box(O, (3.121, 1.735, 0.139), wood0, 0.019)
            for i in range(5):
                n = 7 + i % 2
                for j, x in enumerate(row(n, 3.188 / n)):
                    box(
                        (x, s * (0.695 - i * 0.342), 0.104),
                        (3.188 / n - 0.007, 0.397, 0.081),
                        tone(board("b24e32"), 1 + 0.136 * sin(i * 19.3 + j * 2.785)),
                        0.011,
                        (-0.129 * s, 0, 0),
                    )
            blocker(O, (3.16, 1.741, 0.219))
    cyl((0, 0, 4.549), 0.117, 3.29, caramel, X, n=10)
    for s in sides:
        box((0, s * 1.077, 3.358), (2.788, 0.171, 0.192), wood0, 0.008)


def music_pavilion():
    edit(
        "Gave the bandstand a walkable octagonal stage, four broad steps and a clear entrance. Sculpted cut arches, tapered posts and turned balusters, including what the player sees under the eaves. Ribbed copper roof and pendant lamp above a marked centre."
    )
    ivory0 = "Bfff1c9"
    a = P / 8
    rd = 2.749
    for z, r, d, c in [
        (0.142, 2.956, 0.284, sandstone),
        (0.387, 2.858, 0.291, "Qb79f87"),
        (0.551, 2.936, 0.13, "Qedc796"),
        (0.655, 2.791, 0.079, caramel),
    ]:
        with at(rot=(0, 0, a)):
            cyl((0, 0, z), r, d, c, n=8, b=0.017)
    with at(rot=(0, 0, a)):
        for i in range(4):
            with at(rot=(0, 0, a + P * i / 4)):
                blocker((0, 0, 0.346), (5.101, 2.107, 0.692))
    socket("Stage", (0, 0, 0.6945))
    for j in range(4):
        y = -3.785 + j * 0.361
        z = (j + 1) * 0.1389
        box((0, y, z * 0.5), (1.738, 0.43, z), sandstone, 0.014)
        box(
            (0, y - 0.042, z - 0.036),
            (1.821, 0.406, 0.072),
            tone(sandstone, 1.165),
            0.011,
        )
        blocker((0, y, z * 0.5), (1.798, 0.388, z))
    socket("Entrance", (0, -4.136, 0))
    for k in range(8):
        with at(O, (0, 0, P * k / 4)):
            with at((-0.98, -2.367, 0)):
                box((0, 0, 0.896), (0.246, 0.244, 0.436), ivory0, 0.015)
                for z in [1.106, 1.254, 3.39, 3.571]:
                    box((0, 0, z), (0.249, 0.245, 0.071), ivory0, 0.013)
                turned(
                    O,
                    [
                        (0.113, 1.086),
                        (0.092, 1.181),
                        (0.099, 1.29),
                        (0.079, 3.169),
                        (0.132, 3.414),
                        (0.138, 3.619),
                    ],
                    ivory0,
                    n=8,
                )
                blocker((0, 0, 2.142), (0.22, 0.212, 2.919))
            if k:
                for z, c in [(0.816, ivory0), (1.593, ivory0), (1.652, caramel)]:
                    box((0, -2.367, z), (1.877, 0.128, 0.069), c, 0.011)
                for x in row(8, 0.214):
                    turned(
                        (x, -2.367, 0.84),
                        [
                            (0.034, 0),
                            (0.039, 0.107),
                            (0.021, 0.201),
                            (0.045, 0.347),
                            (0.026, 0.409),
                            (0.023, 0.638),
                            (0.034, 0.729),
                        ],
                        ivory0,
                        n=7,
                    )
                blocker((0, -2.369, 1.207), (1.915, 0.123, 0.94))
            for s in sides:
                with at((0, -2.367, 0), scale=(s, 1, 1)):
                    brace = [
                        (0.88, 2.896),
                        (0.91, 3.647),
                        (0.214, 3.647),
                        (0.214, 3.586),
                    ]
                    brace += [
                        (
                            0.211 + 0.633 * cos(j * P / 22),
                            2.906 + 0.649 * sin(j * P / 22),
                        )
                        for j in range(11, -1, -1)
                    ]
                    with at(rot=axes(F)):
                        cutout(
                            (
                                brace[::-1]
                                if sum(
                                    x * v - y * u
                                    for (x, y), (u, v) in zip(
                                        brace, brace[1:] + brace[:1]
                                    )
                                )
                                < 0
                                else brace
                            ),
                            [oval(0.751, 3.462, 0.079, n=12)],
                            0.097,
                            ivory0,
                        )
            box((0, -2.367, 3.654), (2.194, 0.219, 0.208), ivory0, 0.014)
            box((0, -2.795, 3.833), (2.387, 0.176, 0.176), ivory0, 0.016)
            beam((-0.996, -2.368, 3.622), (-0.037, 0, 4.156), 0.119, caramel, 0.01)
            beam((-1.168, -2.811, 3.832), (-0.963, -2.372, 3.652), 0.176, ivory0, 0.012)
    with at(rot=(0, 0, a)):
        turned(
            O,
            [
                (3.084, 3.79),
                (3.278, 3.941),
                (2.524, 4.163),
                (0.967, 4.883),
                (0.478, 5.187),
                (0.439, 5.241),
            ],
            "M317f75",
            n=8,
        )
        for j in range(8):
            tube(
                [
                    rad(T * j / 8, r, z)
                    for r, z in [
                        (3.277, 3.937),
                        (2.528, 4.161),
                        (0.976, 4.88),
                        (0.456, 5.221),
                    ]
                ],
                0.038,
                "M579e87",
                n=7,
            )
    round_post((0, 0, 4.093), 2.969, 0.646)
    turned(
        (0, 0, 5.233),
        [(0.331, 0), (0.357, 0.087), (0.121, 0.141), (0.065, 0.383)],
        brass,
    )
    ell((0, 0, 5.653), 0.137, brass, n=12, m=6)
    stick((0, 0, 3.819), (0, 0, 3.229), 0.038, patina)
    turned(
        (0, 0, 3.195),
        [(0.316, 0), (0.315, 0.053), (0.143, 0.19), (0.046, 0.241)],
        patina,
        n=12,
    )
    with part("Globe", (0, 0, 3.114)):
        ell((0, 0, 3.088), (0.227, 0.227, 0.224), lamp, n=14, m=7)
        bulb("StageLamp", (0, 0, 2.934), "ffdb95", 1.69, 5.776, (0, 0, 0.691), 65)


def townie():
    edit(
        "Built the bakery bicycle to park in the four-place street rack. The front fork passes between the wheel hoops. Both spoked wheels turn, the crank carries free pedals, and the rear mudguard supports a narrow parcel shelf. Added a low step-through frame, basket, brake cables, sprung saddle and foot stand."
    )
    c = "M21857c"
    leather = "964729"
    # Front wheel toward Blender -Y. Preserve this spacing in street_check.
    for k, y in enumerate([-0.603, 0.603]):
        pivot = (0, y, 0.34)
        key = "Front" if not k else "Rear"
        socket(key, (0, y, 0))
        with part(key + "Wheel", pivot), at(pivot):
            ring(O, 0.31, 0.03, tire, X, n=32, k=9)
            for s in sides:
                ring((s * 0.021, 0, 0), 0.296, 0.006, ivory, X, n=32, k=5)
            ring(O, 0.283, 0.013, chrome, X, n=32, k=6)
            cyl(O, 0.037, 0.068, gun, X, n=12, b=0.005)
            for j in range(14):
                t = T * j / 14
                stick(
                    ((-1) ** j * 0.018, 0.024 * cos(t + 0.81), 0.024 * sin(t + 0.81)),
                    (0, 0.281 * cos(t), 0.281 * sin(t)),
                    0.004,
                    steel,
                    n=5,
                )
            round_post(O, 0.338, 0.06, X)
        motion(key + "Wheel", "x")
        for s in sides:
            cyl((s * 0.047, y, 0.34), 0.028, 0.022, gun, X, n=8, b=0.002)
            cyl((s * 0.057, y, 0.34), 0.018, 0.009, chrome, X, n=6, b=0.002)
        line = [
            (0, y + 0.367 * cos(q), 0.34 + 0.367 * sin(q))
            for q in [
                (-0.219 if k else 0.475) + (2.544 if k else 2.029) * i / 20
                for i in range(21)
            ]
        ]
        strip(line, 0.081, 0.013, c, right=X)
    for s in sides:
        # Head tube and rear stays
        tube(
            [
                (s * 0.048, -0.603, 0.34),
                (s * 0.047, -0.545, 0.471),
                (s * 0.047, -0.472, 0.737),
                (0, -0.453, 0.767),
            ],
            0.013,
            c,
            n=8,
        )
        tube(
            [
                (s * 0.049, 0.603, 0.34),
                (s * 0.047, 0.487, 0.487),
                (s * 0.041, 0.301, 0.715),
                (0, 0.251, 0.776),
            ],
            0.014,
            c,
            n=8,
        )
        tube(
            [
                (s * 0.048, 0.603, 0.34),
                (s * 0.053, 0.454, 0.328),
                (s * 0.052, 0.165, 0.315),
                (s * 0.018, 0.091, 0.313),
            ],
            0.014,
            c,
            n=8,
        )
        stick((s * 0.048, 0.603, 0.34), (s * 0.099, 0.716, 0.775), 0.009, gun, n=6)
        stick((s * 0.043, 0.606, 0.378), (s * 0.101, 0.509, 0.776), 0.011, gun, n=6)
        tube(
            [
                (0, -0.383, 1.087),
                (s * 0.24, -0.366, 1.141),
                (s * 0.298, -0.191, 1.156),
                (s * 0.298, -0.108, 1.142),
            ],
            0.014,
            chrome,
            n=9,
        )
        stick(
            (s * 0.298, -0.242, 1.154), (s * 0.298, -0.101, 1.143), 0.023, leather, n=10
        )
        stick((s * 0.298, -0.27, 1.151), (s * 0.28, -0.171, 1.095), 0.009, gun, n=6)
        curl(
            [
                (s * 0.264, -0.268, 1.126),
                (s * 0.205, -0.551, 1.006),
                (s * 0.023, -0.411, 0.973),
                (s * 0.032, -0.462, 0.763),
            ],
            0.005,
            iron,
            k=9,
            n=5,
        )
    tube(
        [
            (0.0, -0.408, 0.84),
            (0, -0.303, 0.593),
            (0, -0.206, 0.434),
            (0, -0.036, 0.333),
            (0, 0.091, 0.312),
        ],
        0.035,
        c,
        n=10,
    )
    tube(
        [(0, -0.41, 0.941), (0, -0.286, 0.697), (0, -0.104, 0.562), (0, 0.181, 0.547)],
        0.024,
        c,
    )
    stick((0, -0.453, 0.751), (0, -0.371, 0.995), 0.033, c, n=12)
    stick((0, -0.392, 0.949), (0, -0.368, 1.093), 0.019, chrome, n=10)
    stick((0, 0.09, 0.293), (0, 0.263, 0.821), 0.028, c, n=10)
    stick((0, 0.231, 0.762), (0, 0.284, 0.899), 0.021, steel)
    for s in sides:
        tube(
            [(0, 0.254, 0.801), (s * 0.063, 0.323, 0.874), (s * 0.063, 0.194, 0.885)],
            0.009,
            steel,
            n=7,
        )
    press(
        (0, 0.239, 0.862),
        [
            (0, 0.156, 0.228, 0.061, 0.033),
            (0.044, 0.211, 0.308, 0.082),
            (0.076, 0.224, 0.319, 0.088),
            (0.097, 0.188, 0.296, 0.076),
        ],
        leather,
    )
    place_seat("Saddle", (0, 0.24, 0.959))
    for x in [-0.089, 0, 0.089]:
        box((x, 0.611, 0.783), (0.071, 0.366, 0.029), board("d99a59"), 0.007)
    for y in [0.461, 0.715]:
        box((0, y, 0.763), (0.219, 0.041, 0.023), gun, 0.005)
    box((0, 0.809, 0.763), (0.136, 0.043, 0.047), vermilion, 0.008)
    socket("Pannier", (0, 0.623, 0.7975))
    cylinder = (0, 0.091, 0.313)
    cyl(cylinder, 0.061, 0.132, c, X, n=12)
    for s in sides:
        with part("PedalL" if s < 0 else "PedalR", (s * 0.096, 0.091, 0.313)):
            tube(
                [
                    (s * 0.081, 0.091, 0.313),
                    (s * 0.111, 0.091, 0.31),
                    (s * 0.118, 0.091, 0.314 + s * 0.164),
                ],
                0.014,
                steel,
                n=8,
            )
            stick(
                (s * 0.111, 0.091, 0.313 + s * 0.164),
                (s * 0.197, 0.091, 0.313 + s * 0.164),
                0.009,
                iron,
                n=7,
            )
            box(
                (s * 0.163, 0.091, 0.313 + s * 0.164),
                (0.085, 0.063, 0.033),
                rubber,
                0.006,
            )
            box(
                (s * 0.162, 0.124, 0.313 + s * 0.164),
                (0.057, 0.006, 0.013),
                orange,
                0.002,
            )
            if s == 1:
                ring((0.087, 0.091, 0.313), 0.107, 0.012, gun, X, n=16, k=6)
                for j in range(5):
                    t = T * j / 5
                    stick(
                        (0.092, 0.091, 0.313),
                        (0.087, 0.091 + 0.107 * cos(t), 0.313 + 0.107 * sin(t)),
                        0.009,
                        gun,
                        n=6,
                    )
            cyl((s * 0.084, 0.091, 0.313), 0.028, 0.031, gun, X, n=10)
        motion("PedalL" if s < 0 else "PedalR", "x")
    chain = [
        (0.079, 0.091 - 0.134 * sin(P * i / 12), 0.313 + 0.134 * cos(P * i / 12))
        for i in range(13)
    ]
    chain += [
        (0.079, 0.603 + 0.076 * sin(P * i / 8), 0.341 - 0.076 * cos(P * i / 8))
        for i in range(9)
    ]
    tube(chain, 0.008, iron, n=6, loop=True)
    cyl((0.08, 0.603, 0.341), 0.071, 0.016, gun, X, n=12)
    cyl((0.064, 0.603, 0.341), 0.019, 0.032, iron, X, n=8)
    for s in sides:
        tube(
            [
                (s * 0.049, -0.599, 0.349),
                (s * 0.045, -0.663, 0.681),
                (s * 0.132, -0.717, 0.816),
            ],
            0.009,
            steel,
            n=7,
        )
        tube(
            [
                (0, -0.436, 0.839),
                (s * 0.103, -0.548, 0.814),
                (s * 0.121, -0.834, 0.818),
            ],
            0.012,
            steel,
            n=8,
        )
    basket((0, -0.711, 0.814), 0.249, 0.286, "c88442", False)
    socket("Basket", (0, -0.711, 0.855))
    disk((0, -0.758, 0.769), 0.057, 0.124, iron, n=12)
    disk((0, -0.828, 0.769), 0.046, 0.029, "Jffe19e", n=12)
    stick((0, -0.743, 0.778), (0, -0.708, 0.863), 0.015, gun)
    tube(
        [(-0.048, 0.352, 0.318), (-0.134, 0.433, 0.017), (-0.148, 0.484, 0.011)],
        0.011,
        iron,
        n=7,
    )
    blocker((0, 0.028, 0.556), (0.145, 1.156, 0.528))
    round_post((0, -0.711, 0.956), 0.243, 0.293)
    note(
        clearance=["FrontWheel", "RearWheel", "PedalL", "PedalR"],
        wheel_radius=0.34,
        wheelbase=1.206,
        drive_ratios={"PedalL": {"PedalR": 1}},
    )


def shadow_clock():
    edit(
        "Calculated hour marks at 44 degrees north, pierced the triangular bronze gnomon and engraved its alignment arrow. The sloping edge is parallel to the polar axis. Set the whole dial on a carved, stepped column."
    )
    a = Print("e7bb69", 512)
    dark = "56372b"
    a.disk(dark, 50, 50, 49.2, n=88)
    a.disk("efc978", 50, 50, 48.3, n=88)
    a.disk("ad7744", 50, 50, 44.3, n=88)
    a.disk("ffe39a", 50, 50, 43.6, n=88)
    lat = radians(44)
    origin = V((50, 43))
    marks = []
    for j in range(-14, 15):
        t = P * j / 24
        angle = atan2(sin(lat) * sin(t), cos(t))
        unit = V((sin(angle), cos(angle)))
        length = 7 * cos(angle) + sqrt(42.5**2 - 49 * sin(angle) ** 2)
        a.line(
            dark,
            0.831 if j % 2 == 0 else 0.46,
            origin + unit * (length - 11 if j % 2 else 3),
            origin + unit * (length - 8.5),
        )
        if j % 2 == 0:
            x, y = origin + unit * (length - 3.76)
            label = str((12 + j // 2 - 1) % 12 + 1)
            a.text(asphalt, label, x, y, 3.09 * len(label), 4.884, 1.15)
            marks.append([12 + j // 2, round(degrees(angle), 5)])
    a.text(dark, "RIVERTON", 50, 22, 44, 6.21, 1.97, 0, 2.33)
    a.text(dark, "44 N", 50, 15, 18, 4.611, 1.44)
    a.disk(dark, 50, 43, 6.39)
    for s in sides:
        a.line(dark, 1.09, (50 + s * 27, 28.5), (50 + s * 35, 28.5))
        a.disk(dark, 50 + s * 26, 28.5, 1.716)
    c = "Qd8b58a"
    with at(rot=(0, 0, P / 8)):
        cyl((0, 0, 0.071), 0.536, 0.142, c, n=8)
        cyl((0, 0, 0.183), 0.431, 0.113, c, n=8)
    turned(
        O,
        [
            (0.337, 0.207),
            (0.344, 0.261),
            (0.29, 0.297),
            (0.227, 0.443),
            (0.196, 1.007),
            (0.267, 1.156),
            (0.382, 1.209),
            (0.377, 1.253),
            (0.554, 1.264),
            (0.673, 1.341),
            (0.686, 1.408),
            (0.65, 1.45),
        ],
        c,
        28,
        warp=lambda a, r, z, k: rad(a, r + 0.027 * cos(a * 7) * (k in (3, 4)), z),
    )
    ring((0, 0, 1.227), 0.373, 0.023, patina, n=24, k=7)
    cyl((0, 0, 1.462), 0.678, 0.058, brass, n=40, b=0.016)
    print_face((0, 0, 1.4915), 1.306, 1.306, oval(0, 0, 0.653, n=52), axis=Z)
    origin = (0, -0.07 * 1.306, 1.492)
    with at(origin, SIDE):
        cutout(
            [(0, 0), (0.474, 0), (0.474, 0.474 * tan(lat))],
            [oval(0.344, 0.131, 0.082, n=18)],
            0.031,
            patina,
        )
        box((0.266, 0, 0), (0.471, 0.026, 0.084), patina, 0.007)
        for x in [0.066, 0.439]:
            cyl((x, 0.005, 0), 0.034, 0.021, brass, Y, n=8)
    socket("North", (0, 0.638, 1.492))
    socket("Origin", origin)
    note(latitude=44, hours=marks)
    round_post((0, 0, 0.129), 0.479, 0.255)
    round_post((0, 0, 0.753), 0.234, 1.089)
    round_post((0, 0, 1.397), 0.655, 0.193)
