"""The headland, salt works and fishing harbour of Limone."""

from sights13 import *
from civic import civic_bell
from pinewood13 import foam, bench13, rainbow_fry

cardinal = "bc3932"
clotted = "ffecca"
adria = "1e6582"
jetblue = "214960"
duckegg = "4ab9b1"
gilded = "ffa82c"
harboroak = board("9a6439")
beachstone = "b89171"
chalk = "fff6d9"


def life_ring(p, r, rot=None):
    with at(p, rot, scale=r):
        ring(O, 0.782, 0.211, gloss("e54e36"), F, n=28, k=8)
        for i in range(4):
            a = i * P / 2 + 0.462
            arc(O, 0.783, 0.219, chalk, a, a + 0.394, F, 6, 8)
            for v in [a, a + 0.399]:
                arc(O, 0.787, 0.223, cream, v, v + 0.033, F, 2, 8)
        tube(
            [
                (0.988 * cos(j * T / 24), 0.034, 0.988 * sin(j * T / 24))
                for j in range(24)
            ],
            0.042,
            "ecbf77",
            loop=True,
            n=6,
        )


def round_bar(r, h, foot=0, col=iron, n=20):
    for a in range(n):
        cyl(radial(a * T / n, r, foot + h * 0.5), 0.044, h, col, n=8)
    for z in [foot + h * 0.444, foot + h]:
        ring((0, 0, z), r, 0.043, col, n=n * 2, k=6)


def wharf(p, w, d, h, slot, cargo, turn=0):
    with at(p, rot=(0, 0, radians(turn))):
        for x in [-w * 0.413, w * 0.413]:
            box((x, 0, (h - 0.102) * 0.5), (0.184, d, h - 0.102), harboroak, 0.027)
        n = round(d / 0.273)
        for i, y in enumerate(row(n, d / n)):
            box((0, y, h - 0.067), (w, d / n - 0.007, 0.134), stain(biscuit), 0.012)
            for t in sides:
                cyl((t * w * 0.414, y, h - 0.009), 0.026, 0.024, gun, n=8, b=0)
        dropoff(slot, (0, 0, h), cargo, turn)
        base_box(w, d, h)


def swallow_light():
    edit(
        "Re-cut the headland lighthouse in tapered bands. Its lantern has a brass pivot, rotating hood, faceted Fresnel lens and a beam marker beyond the glass. A handrail follows the gallery. Boxed lamps land on the keeper’s back step."
    )

    # The upper windows are staggered to follow an internal stair.
    def radius(z):
        return 3.067 - 0.093 * z

    turned(
        O,
        [
            (3.431, 0),
            (3.573, 0.197),
            (3.573, 0.511),
            (3.468, 0.709),
            (3.172, 1.177),
            (3.036, 1.346),
        ],
        "a48b78",
        n=28,
    )
    for i, col in enumerate([clotted, cardinal, clotted, cardinal, clotted]):
        a = 1.199 + 2.406 * i
        b = a + 2.406
        turned(
            O,
            [(radius(a) + 0.011, a), (radius(a), a + 0.031), (radius(b), b + 0.008)],
            col,
            n=32,
            shade=lambda q, r, z, j: tone(col, 0.969 + 0.063 * j / 2),
        )
        if i > 0:
            ring(
                (0, 0, a + 0.029), radius(a) - 0.006, 0.052, tone(col, 0.948), n=32, k=5
            )
        for k in [0, 1]:
            if i == 0:
                continue
            with at(rot=(0, 0, 1.693 * i + 0.358 + k * P)):
                z = a + 0.433
                with at((0, -radius(z), z), rot=(-0.09, 0, 0)):
                    poly(arch_points(0.724, 1.391, 0.381), -0.062, 0.341, jetblue, F)
                    fanlight(0.691, 1.362, 0.355, porcelain, "214958", 0.058, 2)
    for a in [0, P / 4]:
        with at(rot=(0, 0, a)):
            post_box(O, 3.339, 2.836)
    post_box((0, 0, 2.516), 2.492, 10.214)
    with at((0, -3.14, 0.827)):
        poly(arch_points(2.165, 3.339, 1.079), -0.339, 1.034, beachstone, F)
        poly(arch_points(1.892, 3.187, 0.914), 0.206, 0.192, clotted, F)
        poly(arch_points(1.441, 2.974, 0.738), 0.331, 0.201, jetblue, F)
        box((0, -0.427, 1.223), (1.386, 0.063, 2.293), adria, 0.039)
        for x in row(7, 0.181):
            box((x, -0.477, 1.195), (0.173, 0.061, 2.154), stain(board(adria)), 0.008)
        disk((0, -0.497, 1.676), 0.341, 0.104, brass, n=16, b=0.027)
        disk((0, -0.546, 1.674), 0.251, 0.063, "2b546d", n=14)
        disk((0.444, -0.584, 1.034), 0.089, 0.183, brass, n=9)
        for j in range(5):
            h = 0.827 - j * 0.1654
            box(
                (0, -0.477 - 0.326 * j, h / 2 - 0.827),
                (2.266 + 0.244 * j, 0.399, h),
                stain(sillstone),
                0.021,
            )
            base_box(2.245 + 0.247 * j, 0.383, h, -0.827, 0, -0.477 - 0.326 * j)
        socket("Entry", (0, -2.438, -0.827))
    for s in sides:
        with at(rot=(0, 0, s * 1.226)):
            with at((0, -2.943, 1.487), rot=(-0.088, 0, 0)):
                poly(arch_points(0.798, 1.512, 0.401), -0.128, 0.432, jetblue, F)
                fanlight(0.785, 1.513, 0.389, porcelain, "265169", 0.061, 2)
    with at((0, 2.924, 1.367), rot=(0, 0, P)):
        box((0, 0.093, 0.906), (1.892, 0.531, 2.242), jetblue, 0.063)
        box((0, -0.171, 0.886), (1.545, 0.129, 2.062), adria, 0.047)
        life_ring((0, -0.294, 1.082), 0.57)
    wharf((0, 4.137, 0), 2.391, 1.862, 1.432, "Lamps", 256, 180)
    # Masonry corbels under the storm balcony.
    for j in range(12):
        with at(rot=(0, 0, j * T / 12)):
            beam((0, -1.792, 12.453), (0, -2.656, 13.282), 0.249, jetblue, 0.034)
    turned(
        O,
        [
            (2.071, 13.039),
            (2.324, 13.102),
            (2.539, 13.246),
            (2.989, 13.357),
            (3.017, 13.607),
            (2.929, 13.664),
        ],
        jetblue,
        n=30,
    )
    round_bar(2.806, 1.014, 13.623, iron, 18)
    turned(
        O,
        [
            (1.881, 13.622),
            (1.937, 13.808),
            (1.882, 14.071),
            (1.797, 14.894),
            (1.876, 15.02),
        ],
        cardinal,
        n=24,
    )
    h = 16.161
    for j in range(12):
        a = T * j / 12
        cyl(radial(a, 1.733, h), 0.063, 2.442, jetblue, n=9)
        if j not in [0, 8, 9]:
            with at(rot=(0, 0, a + P / 12)):
                box((0, -1.672, h), (0.873, 0.032, 2.244), "Ga1dded", 0.002)
    ring((0, 0, 17.296), 1.741, 0.151, jetblue, n=24, k=7)
    cyl((0, 0, 15.069), 0.419, 0.329, iron, n=16)
    with part("Lamp", (0, 0, h)), at((0, 0, h)):
        turned(
            O,
            [
                (0.429, -0.914),
                (0.576, -0.857),
                (0.473, -0.582),
                (0.249, -0.361),
                (0.214, -0.173),
            ],
            brass,
            n=14,
        )
        oval_form((0, 0.251, 0), (0.942, 0.741, 0.899), jetblue, n=16, m=9, q=0.872)
        disk((0, -0.342, 0), 0.927, 0.264, brass, n=22, b=0.047)
        ell((0, -0.454, 0), (0.789, 0.529, 0.784), lamp, n=18, m=10)
        for j in range(5):
            rr = 0.174 + j * 0.138
            ring(
                (0, -0.457 - 0.523 * sqrt(1 - (rr / 0.811) ** 2), 0),
                rr,
                0.043,
                cream,
                F,
                n=24,
                k=6,
            )
        socket("Beam", (0, -1.892, 0.011))
    motion("Lamp", "y")
    animate("Lamp", 34.0)
    cap = [
        (1.844, 17.243),
        (2.104, 17.342),
        (2.109, 17.483),
        (1.823, 17.581),
        (1.696, 17.982),
        (1.404, 18.298),
        (0.979, 18.616),
        (0.352, 18.859),
        (0.151, 19.111),
    ]
    turned(
        O,
        cap,
        cardinal,
        n=24,
        shade=lambda a, r, z, k: tone(
            cardinal, 0.863 + 0.148 * sin(8 * a) + 0.162 * k / 9
        ),
    )
    for j in range(12):
        tube(
            [radial(j * P / 6, r + 0.019, z + 0.016) for r, z in cap[2:]],
            0.031,
            "e26341",
            n=6,
        )
    ell((0, 0, 19.209), 0.241, gilt, n=12)
    cyl((0, 0, 19.562), 0.051, 0.757, gun, n=8)


def limone_bells():
    edit(
        "Cut the bell stage into open paired arches and turned a bronze bell under a glazed green cap. All four clock faces advance together. The shaded side arcades shelter the lemon seller’s table and stone bench."
    )
    sandstone = "e28b58"
    pale = "ffdfa1"
    w = 4.426
    for z, h, width, c in [
        (0, 1.217, 4.723, "ba7350"),
        (1.176, 11.546, w, sandstone),
        (12.617, 0.993, 4.591, gesso),
    ]:
        box((0, 0, z + h * 0.5), (width, width, h), c, 0.046)
    base_box(4.693, 4.693, 13.486)
    for z, width, h, c in [
        (0.467, 4.817, 0.178, "a26149"),
        (1.198, 4.729, 0.213, corbel),
        (4.208, 4.642, 0.318, oldwhite),
        (8.607, 4.789, 0.244, oldwhite),
        (12.678, 4.994, 0.317, corbel),
        (13.378, 5.118, 0.356, oldwhite),
    ]:
        box((0, 0, z), (width, width, h), c, 0.031)
    for j, length in four_sides(w, w):
        for s in sides:
            x = s * (w * 0.5 - 0.109)
            box((x, -0.071, 6.445), (0.284, 0.241, 12.474), pale, 0.024)
            for k in range(4):
                box((x, -0.092, 1.677 + k * 0.692), (0.378, 0.261, 0.217), gesso, 0.016)
            with at((s * 0.748, -0.114, 5.233)):
                poly(arch_points(0.996, 2.571, 0.511), -0.074, 0.226, adria, F)
                fanlight(1.012, 2.58, 0.521, pale, "295467", 0.089, 2)
                arc((0, -0.119, 2.108), 0.641, 0.084, porcelain, 0, P, F, 14, 7)
        clock13(
            (0, -0.076, 10.679), 1.526, patina, porcelain, "Dials" + str(j), midnight
        )
        with at((0, -0.16, 13.318)):
            stone_arch(3.035, 2.182, 0.914, pale)
        if j == 0 or j == 2:
            with at((0, -0.183, 0.043)):
                poly(arch_points(2.299, 3.679, 1.118), -0.081, 0.569, pale, F)
                poly(arch_points(1.784, 3.366, 0.883), 0.244, 0.31, adria, F)
                fanlight(1.693, 3.312, 0.858, gilt, "377985", 0.068, 3, False)
                for s in sides:
                    box(
                        (s * 0.413, -0.397, 1.323),
                        (0.798, 0.087, 2.531),
                        juniper,
                        0.042,
                    )
                    box(
                        (s * 0.423, -0.443, 1.301), (0.584, 0.063, 2.111), patina, 0.027
                    )
                    ring((s * 0.219, -0.536, 1.419), 0.077, 0.021, gilt, F, n=11, k=6)
                    disk((s * 0.222, -0.504, 1.472), 0.047, 0.133, brass, n=9)
                    lantern_bracket((s * 1.576, 0.131, 2.861), 1.109)
    # Corner piers and oak beam keep the bronze bell clear of all four arches.
    for s in sides:
        for t in sides:
            p = (1.923 * s, 1.923 * t, 13.427)
            arc_post(p, 0.331, 3.287, pale, gesso)
            box((p[0], p[1], 13.762), (0.861, 0.866, 0.527), corbel, 0.024)
        box((s * 1.529, 0, 16.49), (0.278, 4.808, 0.397), umberbeam, 0.024)
    civic_bell((0, 0, 16.095), 1.728)
    bell_bushings((0, 0, 16.095), 1.728)
    animate("Bell", 0.481, wave=31)
    box((0, 0, 16.887), (5.033, 5.033, 0.447), pale, 0.037)
    hip_roof(
        4.886, 4.886, 17.06, 3.412, patina, 0.126, 0.233, porcelain, "metal", "Belfry"
    )
    ell((0, 0, 20.547), 0.286, gilt, n=14)
    cyl((0, 0, 20.98), 0.071, 0.593, brass, n=9)
    # Side markets are kept open towards the square.
    for s in sides:
        with at((s * 4.376, 0, 0)):
            plinth(4.091, 3.862, 0.216, beachstone)
            base_box(4.094, 3.856, 0.217)
            for x in [-1.763, 1.763]:
                for y in [-1.672, 1.672]:
                    arc_post((x, y, 0.176), 0.199, 3.057, gesso, beachstone)
                    post_box((x, y, 0.191), 0.238, 3.114)
            for j, d in four_sides(3.614, 3.423):
                with at((0, 0, 0.202)):
                    stone_arch(d - 0.311, 1.988, 0.768, pale)
            hip_roof(
                3.731,
                3.581,
                3.333,
                1.417,
                cardinal if s < 0 else adria,
                0.086,
                0.319,
                pale,
                "metal",
                "Bower" + ("E" if s > 0 else "W"),
            )
            if s > 0:
                bench13((0, 0.447, 0.212), 2.464, patina)
            else:
                for x in [-0.773, 0.773]:
                    box((x, 0, 0.608), (0.141, 0.988, 0.799), harboroak, 0.028)
                box((0, 0, 1.046), (2.164, 1.17, 0.143), harboroak, 0.027)
                dropoff("Lemonade", (0, 0, 1.1175), 305)
                base_box(2.15, 1.131, 0.928, 0.192)
    socket("Entry", (0, -3.493, 0))


def sardines():
    edit(
        "Cast three leaping sardines in patinated bronze. The whole spray turns on a small bearing at the top of the fluted shaft. Each stream reaches a separate pool of bubbles. Laid a two-tone tile border over a scalloped stone basin."
    )
    pat = "247d80"
    plinth0 = "d59c62"
    n = 36
    lower = [
        (3.673, 0),
        (3.917, 0.114),
        (3.909, 0.249),
        (3.746, 0.347),
        (3.748, 0.734),
        (3.899, 0.836),
        (3.927, 0.956),
        (3.761, 1.066),
        (3.538, 1.063),
        (3.471, 0.796),
        (3.394, 0.341),
    ]

    def warp(a, r, z, j):
        return radial(a, r + 0.171 * cos(9 * a), z)

    turned(
        O,
        lower,
        plinth0,
        n=72,
        warp=warp,
        shade=lambda a, r, z, j: tone(
            plinth0, 0.848 + 0.334 * (j >= 5) + 0.073 * sin(9 * a)
        ),
    )
    for j in range(n):
        a = T * j / n
        r = 3.779 + 0.157 * cos(9 * a)
        with at(
            (r * cos(a), r * sin(a), 0.556), rot=(0, 0, a + P / 2 - 0.313 * sin(9 * a))
        ):
            poly(
                [(-0.296, 0), (0, -0.191), (0.296, 0), (0, 0.191)],
                0,
                0.132,
                adria if j % 2 else pat,
                F,
            )
            poly(
                [(-0.154, 0), (0, -0.094), (0.154, 0), (0, 0.094)],
                0.073,
                0.026,
                porcelain,
                F,
            )
    for j in range(4):
        with at(rot=(0, 0, j * P / 4)):
            base_box(7.382, 2.896, 0.981)
    turned(O, [(3.481, 0.359), (3.516, 0.771)], "W4dc1be", n=72, warp=warp)
    turned(
        O,
        [
            (1.331, 0.626),
            (1.322, 0.848),
            (1.113, 0.941),
            (0.922, 1.177),
            (0.728, 1.313),
            (0.601, 1.635),
            (0.596, 2.091),
            (0.713, 2.441),
            (0.934, 2.596),
            (1.207, 2.818),
            (1.619, 2.978),
            (1.864, 3.132),
            (1.943, 3.34),
            (1.882, 3.464),
            (1.713, 3.429),
            (1.561, 3.161),
        ],
        sillstone,
        n=28,
        shade=lambda a, r, z, j: mix("bb744e", clotted, min(z / 3.3, 1)),
    )
    for j in range(12):
        with at(rot=(0, 0, j * T / 12)):
            tube(
                [
                    (0, -r, z)
                    for r, z in [
                        (0.897, 1.154),
                        (0.716, 1.409),
                        (0.583, 1.714),
                        (0.567, 2.087),
                        (0.701, 2.389),
                        (0.876, 2.551),
                    ]
                ],
                0.116,
                clotted,
                n=7,
            )
    ring((0, 0, 1.117), 1.024, 0.059, brass, n=24, k=6)
    ring((0, 0, 3.348), 1.925, 0.053, brass, n=28, k=6)
    cyl((0, 0, 3.248), 1.725, 0.214, "W41b7bd", n=32)
    cyl((0, 0, 3.347), 0.782, 0.253, brass, n=22, b=0.031)
    # On the turning head, the columns of water move with the mouths.
    with part("Spray", (0, 0, 3.491)):
        cyl((0, 0, 3.566), 0.772, 0.158, pat, n=24, b=0.041)
        for i in range(3):
            with at(rot=(0, 0, i * T / 3 + 0.138)):
                path = [
                    (0, -0.137, 3.57),
                    (0, -0.364, 3.776),
                    (0, -0.493, 4.087),
                    (0, -0.489, 4.518),
                    (0, -0.602, 4.992),
                    (0, -0.828, 5.264),
                    (0, -1.107, 5.389),
                    (0, -1.319, 5.415),
                ]
                flute(
                    path,
                    [0.207, 0.162, 0.227, 0.342, 0.378, 0.281, 0.204, 0.112],
                    pat,
                    ry=[0.113, 0.188, 0.306, 0.388, 0.398, 0.341, 0.212, 0.129],
                    right=X,
                    n=14,
                    colors=lambda j, a: mix(
                        "1c5e68", "53c6b2", 0.451 + 0.388 * sin(a) + 0.14 * j / 8
                    ),
                )
                for s in sides:
                    oval_form(
                        (s * 0.279, -0.531, 4.482),
                        (0.227, 0.139, 0.53),
                        brass,
                        rot=(0.551, 0.417 * s, 0),
                        n=11,
                        m=6,
                        q=0.871,
                    )
                    ell((s * 0.237, -1.014, 5.423), 0.119, porcelain, n=10)
                    ell((s * 0.263, -1.092, 5.412), 0.067, midnight, n=9)
                    curl(
                        [
                            (s * 0.242, -0.921, 5.074),
                            (s * 0.312, -0.684, 5.079),
                            (s * 0.333, -0.727, 5.317),
                            (s * 0.189, -0.691, 5.512),
                        ],
                        0.029,
                        brass,
                        k=8,
                        n=6,
                    )
                disk((0, -1.313, 5.441), 0.152, 0.153, gilt, n=14, b=0.049)
                jet = bez(
                    [
                        (0, -1.381, 5.457),
                        (0, -2.397, 5.821),
                        (0, -2.748, 4.051),
                        (0, -2.671, 0.934),
                    ],
                    18,
                )
                flute(
                    jet,
                    [0.068 + 0.044 * (j / 18) ** 2 for j in range(19)],
                    "W80d9ea",
                    n=8,
                )
                tube(
                    [(p.x + 0.039, p.y - 0.056, p.z + 0.011) for p in jet],
                    0.017,
                    "dbf8f1",
                    n=5,
                )
                for j in range(8):
                    a = j * T / 8
                    ell(
                        (0.251 * cos(a), -2.677 + 0.214 * sin(a), 0.898),
                        (0.146, 0.153, 0.083 + 0.021 * cos(2 * a)),
                        porcelain,
                        n=8,
                        m=4,
                    )
                ell((0, -2.677, 0.928), (0.266, 0.239, 0.134), "a7e6e2", n=10, m=5)
                ring((0, -2.684, 0.797), 0.459, 0.018, porcelain, n=20, k=5)
    motion("Spray", "y")
    animate("Spray", 13)
    socket("Entry", (0, -4.603, 0))


def whale_roof():
    # A painted humpback with a rising tail and double-fluked silhouette.
    deep = "24628a"
    fogblue = "bbdee0"
    path = [
        (0, -3.163, 0.731),
        (0, -2.969, 0.787),
        (0, -2.631, 0.966),
        (0, -1.922, 1.256),
        (0, -1.119, 1.451),
        (0, -0.476, 1.463),
        (0, 0.42, 1.393),
        (0.134, 1.317, 1.422),
        (0.476, 1.967, 1.736),
        (0.794, 2.58, 2.296),
        (0.928, 2.832, 3.053),
        (1.047, 2.853, 3.607),
    ]
    wide = [
        0.287,
        0.772,
        1.278,
        1.539,
        1.679,
        1.649,
        1.468,
        1.018,
        0.643,
        0.421,
        0.29,
        0.207,
    ]
    thick = [
        0.24,
        0.507,
        0.796,
        1.162,
        1.42,
        1.533,
        1.413,
        0.928,
        0.563,
        0.381,
        0.286,
        0.189,
    ]
    flute(
        path,
        wide,
        deep,
        ry=thick,
        right=X,
        n=24,
        colors=lambda j, a: (
            mix(deep, "4295ad", 0.304 - 0.246 * sin(a) + 0.023 * j)
            if sin(a) < 0.4 or j > 8
            else fogblue
        ),
    )
    for s in sides:
        root = (1.033, 2.813, 3.424)
        with at(root, rot=(0, 0.243, -0.313)):
            points = [
                (0, 0, 0),
                (0.283 * s, 0.106, 0.269),
                (0.789 * s, 0.183, 0.418),
                (1.24 * s, 0.177, 0.543),
                (1.584 * s, 0.066, 0.673),
            ]
            flute(
                points,
                [0.172, 0.426, 0.541, 0.392, 0.031],
                deep,
                ry=[0.153, 0.162, 0.158, 0.102, 0.013],
                right=Y,
                n=12,
                colors=lambda j, a: tone(deep, 0.954 + 0.051 * j),
            )
        # Glass eye in a scooped brow above an ivory under-jaw.
        ell((s * 1.325, -2.284, 1.276), (0.211, 0.186, 0.205), midnight, n=12)
        ell((s * 1.396, -2.423, 1.339), 0.067, white, n=9)
        with at((s * 1.504, -0.947, 1.069)):
            p = [
                (0, 0, 0),
                (s * 0.317, -0.066, -0.143),
                (s * 0.726, -0.25, -0.288),
                (s * 1.317, -0.659, -0.396),
                (s * 1.714, -0.962, -0.342),
            ]
            flute(
                p,
                [0.256, 0.435, 0.538, 0.411, 0.061],
                "347faf",
                ry=[0.149, 0.234, 0.198, 0.151, 0.043],
                right=Y,
                n=12,
            )
        curl(
            [
                (0, -3.145, 0.625),
                (s * 0.997, -3.243, 0.714),
                (s * 1.166, -2.739, 0.868),
                (s * 1.473, -2.154, 1.145),
            ],
            0.047,
            midnight,
            n=8,
        )
    oval_form(
        (0, -1.576, 0.419), (1.101, 1.614, 0.364), fogblue, rot=(0.029, 0, 0), n=18
    )
    for x in [-0.672, -0.321, 0, 0.321, 0.672]:
        y0 = -1.553 - 1.576 * sqrt(1 - (x / 1.124) ** 2)
        curl(
            [
                (x, y0 + 0.021, 0.564),
                (x, y0 - 0.041, 0.366),
                (x * 0.931, y0 + 0.248, 0.132),
                (x * 0.737, -2.107, 0.117),
            ],
            0.019,
            "769db1",
            n=6,
        )
    disk((0, -0.432, 2.938), 0.43, 0.24, deep, Z, n=18)
    with part("Spout", (0, -0.432, 3.081)):
        for j in range(5):
            a = j * 2.4
            z = 4.216 + 0.259 * cos(j * 3.951)
            p = bez(
                [
                    (0, -0.428, 3.085),
                    (0.116 * cos(a), -0.432 + 0.104 * sin(a), z + 0.123),
                    (0.675 * cos(a), -0.432 + 0.669 * sin(a), z + 0.616),
                    (1.071 * cos(a), -0.432 + 1.077 * sin(a), z - 0.054),
                ],
                12,
            )
            flute(p, [0.112 - 0.073 * i / 12 for i in range(13)], "W85d5eb", n=8)
            ell(p[-1], (0.097, 0.099, 0.183), "a2ebed", n=9, m=6)
    motion("Spout", "y")
    animate("Spout", 18)


def aquarium():
    edit(
        "Made a humpback the roof sign, from ivory pleated jaw to tail flukes and a turning spray. The corner glazing follows the hull. Curved sunshades shelter the public doors. A separate service pier is sized for the goldfish tank."
    )
    width = 12.261
    depth = 8.517
    # Rounded ends, boat-deck belt line and a ring of dark glass.
    for z, h, w, d, col in [
        (0, 0.494, 12.374, 8.648, jetblue),
        (0.462, 2.848, width, depth, patina),
        (3.247, 1.435, width + 0.214, depth + 0.241, adria),
        (4.635, 0.415, width + 0.483, depth + 0.537, "55b9b4"),
        (5.009, 0.412, width + 0.348, depth + 0.47, jetblue),
    ]:
        sections(
            [
                (z, w * 0.49, d * 0.49),
                (z + 0.081, w * 0.5, d * 0.5),
                (z + h - 0.059, w * 0.5, d * 0.5),
                (z + h, w * 0.495, d * 0.495),
            ],
            col,
            n=32,
            q=0.42,
        )
    base_box(width - 0.36, depth - 0.436, 5.421)
    for j, d in four_sides(width, depth):
        if j in [1, 3]:
            with at((0, 0.064, 1.916)):
                frame_lite(5.741, 1.869, duckegg, 5, 1, 0.271, "19455e", False, True)
                for i, x in enumerate(row(4, 1.252)):
                    with at(
                        (x, -0.139, 0.134 * sin(i * 3.651)),
                        rot=(0.0, 0.0, (-1) ** i * P / 2),
                        scale=0.874,
                    ):
                        rainbow_fry(O, 0, 1)
        elif j == 0:
            with at((0, -0.127, 1.545)):
                frame_lite(4.898, 3.014, cream, 4, 2, 0.416, "215171")
            for x in [-3.621, 3.621]:
                with at((x, 0.024, 1.665)):
                    frame_lite(1.791, 1.765, duckegg, 2, 2, 0.361, "235679")
            for s in sides:
                box((s * 0.194, -0.443, 1.294), (0.073, 0.133, 0.577), gilt, 0.034)
                for t in sides:
                    disk(
                        (s * 0.194, -0.293, 1.299 + t * 0.231), 0.049, 0.341, brass, n=9
                    )
            pullout((0, -0.163, 2.992), 5.894, 1.233, adria, porcelain, 13, 0.479)
            box((0, -0.168, 4.016), (5.736, 0.353, 0.932), jetblue, 0.136)
            enamel(
                (0, -0.342, 4.021),
                "AQUARIUM",
                0.532,
                porcelain,
                width=4.918,
                track=2.164,
            )
            base_box(4.899, 0.512, 3.553, 0, 0, -0.151)
        else:
            for s in sides:
                x = s * 0.708
                box((x, -0.063, 1.829), (1.337, 0.427, 2.916), jetblue, 0.048)
                for z in [1.169, 2.077]:
                    box((x, -0.283, z), (1.244, 0.089, 0.136), duckegg, 0.017)
                disk((x, -0.312, 2.672), 0.326, 0.094, chrome, n=14)
                disk((x, -0.359, 2.671), 0.266, 0.059, adria, n=12)
                life_ring((s * 3.536, -0.082, 1.815), 0.719)
        for k in range(5):
            x = (k - 2) * 1.266
            if j == 0:
                if k == 2:
                    continue
                x += 2.254 * (1 if k > 1 else -1)
            if abs(x) > d * 0.417:
                continue
            disk((x, 0.058, 3.999), 0.462, 0.382, jetblue, n=18)
            ring((x, -0.134, 3.999), 0.39, 0.059, cream, F, n=20, k=7)
            disk((x, -0.147, 3.999), 0.333, 0.046, "2c96b4", n=16)
    wharf((0, 5.449, 0), 2.614, 2.071, 0.813, "Tank", 303, 180)
    with at((0, 0.129, 5.336), rot=(0, 0, 0.301), scale=1.201):
        whale_roof()
    socket("Entry", (0, -5.992, 0))


def drydock():
    edit(
        "Set the box truss on flanged bogies and added a glazed operator cab with a ladder. The trolley and the suspended cradle move on separate axes. The ropes pay out from the trolley and keep the full-size fishing boat level."
    )
    enamel0 = "e47527"
    darksteel = "M344959"
    h = 10.221
    span = 5.197
    # Rails under both travelling frames and an operator ladder on the port leg.
    for s in sides:
        x = s * span
        with at((x, 0, 0)):
            box((0, 0, 0.107), (0.928, 9.138, 0.214), "86776c", 0.041)
            box((0, 0, 0.247), (0.371, 9.001, 0.168), gun, 0.016)
            box((0, 0, 0.364), (0.497, 9.134, 0.074), chrome, 0.011)
            base_box(0.938, 9.125, 0.381)
            for t in sides:
                y = t * 3.252
                for j in [-0.606, 0.606]:
                    cyl((0, y + j, 0.854), 0.455, 0.686, iron, X, n=18, b=0.057)
                    cyl(
                        (s * 0.351, y + j, 0.854), 0.289, 0.104, steel, X, n=15, b=0.024
                    )
                    cyl((s * 0.411, y + j, 0.854), 0.149, 0.081, brass, X, n=8)
                box((0, y, 1.387), (1.197, 2.336, 0.449), darksteel, 0.074)
                for j in range(4):
                    box(
                        (s * 0.596, y - 0.818 + j * 0.531, 1.387),
                        (0.028, 0.164, 0.388),
                        gold,
                        0.008,
                        rot=(0.431, 0, 0),
                    )
                box((0, y, 1.706), (0.987, 1.59, 0.269), enamel0, 0.027)
                beam(
                    (0, y, 1.656),
                    (0, t * 0.928, h + 0.084),
                    (0.662, 0.756),
                    enamel0,
                    0.059,
                )
                beam(
                    (s * 0.323, y, 1.777),
                    (s * 0.323, t * 0.932, h + 0.011),
                    0.113,
                    lemon,
                    0.019,
                )
                beam(
                    (0, t * 2.439, 4.674),
                    (0, -t * 0.926, h - 0.322),
                    0.223,
                    cherry,
                    0.021,
                )
                base_box(1.123, 2.313, 2.011, 0.34, 0, y)
            beam((0, -2.273, 5.052), (0, 2.273, 5.052), (0.389, 0.277), enamel0, 0.039)
            beam(
                (0, -1.873, 9.893), (0, 1.873, 9.893), (0.565, 0.459), darksteel, 0.033
            )
            base_box(0.853, 5.958, 8.577, 1.509)
    # Twin box girders. The cradle and rollers pass between the lower chords.
    for s in sides:
        y = s * 1.091
        for z in [h - 0.196, h + 0.961]:
            box((0, y, z), (12.288, 0.339, 0.247), enamel0, 0.038)
            box((0, y, z + 0.141), (12.401, 0.391, 0.094), gold, 0.023)
        for x in row(10, 1.204):
            beam((x - 0.602, y, h - 0.167), (x, y, h + 0.931), 0.126, enamel0, 0.014)
            beam((x, y, h + 0.932), (x + 0.602, y, h - 0.161), 0.126, enamel0, 0.014)
            disk((x, y + s * 0.161, h + 0.966), 0.071, 0.089, chrome, n=9)
    for x in row(6, 2.401):
        box((x, 0, h + 0.939), (0.221, 2.224, 0.233), enamel0, 0.031)
    # Access cage and glazed front cabin.
    with at((-span, -2.392, h - 1.909)):
        box((0, 0, 0.273), (2.241, 2.433, 0.546), enamel0, 0.082)
        box((0, 0, 1.047), (2.112, 2.289, 1.126), "26607c", 0.111)
        box((0, 0, 1.683), (2.416, 2.583, 0.213), ivory, 0.048)
        for j, w in four_sides(2.107, 2.289):
            for x in row(4, w / 3 - 0.017):
                box((x, 0, 1.057), (0.082, 0.106, 1.193), enamel0, 0.006)
        enamel((0, -1.228, 0.292), "04", 0.309, porcelain)
        box((0, 0.993, -0.021), (2.618, 1.37, 0.273), gun, 0.028)
        cyl((-0.919, 0.927, 1.834), 0.137, 0.202, lamp, n=10)
    for y in [-0.477, 0.057]:
        cyl((-5.934, y, 4.161), 0.043, 8.226, steel, n=9)
        for z in [0.17, 5.04, 8.232]:
            beam((-5.941, y, z), (-5.12, y, z), 0.093, gun)
    for i in range(23):
        cyl((-5.949, -0.211, 0.267 + i * 0.353), 0.037, 0.563, gun, Y, n=7)
    x0 = 0.617
    top = h - 0.694
    # Four independent plumb lines. Each cable scales only across its free span.
    with at((x0, 0, 0)), part("Traveler", (0, 0, h)):
        box((0, 0, h - 0.176), (1.838, 1.779, 0.531), darksteel, 0.049)
        for s in sides:
            box((s * 1.216, 0, h - 0.581), (0.208, 5.186, 0.203), enamel0, 0.024)
            box((0, s * 0.628, h - 0.519), (2.622, 0.199, 0.193), enamel0, 0.017)
            cyl((s * 0.498, 0, h - 0.169), 0.279, 1.761, steel, Y, n=14)
            box((0, s * 2.428, h - 0.568), (2.619, 0.259, 0.229), enamel0, 0.019)
        for j in range(5):
            ring(
                (0.491, 0.093 * j - 0.161, h - 0.218), 0.253, 0.036, cream, Y, n=16, k=6
            )
        lines = []
        bottom = 0.599
        span0 = top - bottom
        for s in sides:
            for t in sides:
                name = "Rope" + ("W" if s < 0 else "E") + ("A" if t == 1 else "B")
                x = s * 1.239
                y = t * 2.411
                with part(name, (x, y, top)):
                    cyl(
                        (x, y, (top + bottom) * 0.5),
                        0.038,
                        span0 - 0.004,
                        gun,
                        n=8,
                        b=0,
                    )
                lines.append(dict(driver="Cradle", cable=name, length=round(span0, 6)))
        with part("Cradle", (0, 0, bottom)):
            for y in row(13, 0.39):
                box((0, y, 0.221), (2.706, 0.381, 0.141), stain(harboroak), 0.021)
            for s in sides:
                box((s * 1.224, 0, 0.112), (0.241, 5.198, 0.203), darksteel, 0.014)
                for t in sides:
                    cyl((s * 1.239, t * 2.411, 0.351), 0.127, 0.479, iron, n=10)
                    cyl((s * 1.239, t * 2.411, 0.472), 0.137, 0.089, brass, n=10)
            base_box(2.675, 4.994, 0.291, node="Cradle")
            dropoff("Boat", (0, 0, 0.2915), 325)
        # A second, unloaded hook rides just behind the cradle for small lifts.
        cyl((0, 2.899, h - 0.623), 0.164, 0.851, gun, Y, n=10)
        for s in sides:
            stick(
                (s * 0.493, 2.526, h - 0.554),
                (s * 0.074, 3.194, 6.362),
                0.033,
                darksteel,
                n=8,
            )
        disk((0, 3.183, 6.249), 0.322, 0.291, enamel0, n=12)
        disk((0, 3.061, 6.249), 0.172, 0.147, gun, n=10)
        path = [
            (0, 3.199, 6.083),
            (0, 3.199, 5.937),
            (-0.232, 3.199, 5.738),
            (-0.294, 3.199, 5.594),
            (-0.241, 3.199, 5.366),
            (0, 3.199, 5.289),
            (0.189, 3.199, 5.323),
            (0.263, 3.199, 5.558),
        ]
        tube(path, 0.081, iron, n=8)
        socket("Hook", (0, 3.199, 5.374))
    motion("Traveler", "x", [-3.112, 1.913], "slide")
    motion("Cradle", "y", [0, 4.089], "slide")
    animate("Traveler", 0.025, start=-0.604, wave=2.483)
    animate("Cradle", 0.05, start=2.036, wave=2.036, phase=-0.25)
    note(falls=lines)
    socket("Entry", (0, -5.816, 0))


def regatta():
    edit(
        "Built two anchored harbour floats around a clear finish lane. Rope loops hold the life rings. Pennants follow a sagging cable, each side of a double-faced racing board. Wind can turn each masthead flag."
    )
    r = 5.979
    color = gloss(cardinal)
    for s in sides:
        with at((r * s, 0, 0)):
            turned(
                O,
                [
                    (1.304, 0),
                    (1.417, 0.142),
                    (1.581, 0.382),
                    (1.617, 0.792),
                    (1.493, 1.124),
                    (1.328, 1.244),
                ],
                color,
                n=20,
            )
            ring((0, 0, 0.304), 1.525, 0.098, porcelain, n=20, k=7)
            cyl((0, 0, 1.287), 1.245, 0.124, porcelain, n=20, b=0.047)
            post_box(O, 1.671, 1.366)
            turned(
                O,
                [
                    (0.546, 1.303),
                    (0.463, 1.539),
                    (0.218, 1.751),
                    (0.154, 2.128),
                    (0.104, 7.472),
                ],
                harboroak,
                n=14,
            )
            for z in [1.776, 3.416, 6.692, 7.308]:
                cyl((0, 0, z), 0.203, 0.147, chrome, n=10)
            with at((0, -0.279, 2.746)):
                life_ring(O, 0.981)
                for t in sides:
                    curl(
                        [
                            (0, 0.234, 0.577),
                            (t * 0.251, 0.084, 0.96),
                            (t * 0.414, -0.118, 1.039),
                            (t * 0.629, -0.167, 0.646),
                        ],
                        0.039,
                        cream,
                        k=9,
                        n=6,
                    )
                    tube(
                        [
                            (t * 0.431, 0.273, -0.817),
                            (t * 0.441, -0.149, -0.936),
                            (t * 0.482, -0.196, -0.541),
                        ],
                        0.033,
                        cream,
                        n=6,
                    )
            key = "FlagW" if s < 0 else "FlagE"
            with part(key, (0, 0, 7.482)):
                mast(
                    (0, 0, 7.483),
                    1.282,
                    "Fdf372b" if s < 0 else "Ff8bc30",
                    1.226,
                    0.132,
                )
            motion(key, "y", [-41, 41])
            animate(key, 0.132 + s * 0.026, start=2, wave=33, phase=0.142 * s)
            post_box((0, 0, 1.333), 0.184, 6.148)
    path = [
        (r * cos(i * P / 28), 0.049, 6.712 - 0.906 * sin(i * P / 28) ** 2)
        for i in range(29)
    ]
    tube(path, 0.057, cream, n=7)
    for j in list(range(2, 11)) + list(range(18, 26)):
        p = V(path[j])
        q = V(path[j + 1])
        if min(abs(p.x), abs(q.x)) < 1.915:
            continue
        down = (p + q) * 0.5 + V((0.058, 0.136, -0.664))
        c = ["Ff5b728", "Fdb442d", "Ffff4dc", "F48a4af"][j % 4]
        surface(
            [[p, q], [down + V((0.028, 0, 0)), down - V((0.018, 0, 0))]],
            c,
            back=c,
            thickness=0.017,
        )
    # Checkerboard insets span both sides of the sign, with no coplanar faces.
    box((0, 0, 5.928), (4.011, 0.281, 1.557), jetblue, 0.078)
    for j, x in enumerate(row(9, 0.417)):
        for i in range(3):
            if (j + i) % 2 == 0:
                box(
                    (x, 0, 5.928 + (i - 1) * 0.42),
                    (0.423, 0.331, 0.426),
                    porcelain,
                    0.021,
                )
    for s in sides:
        box((0, 0, 5.928 + s * 0.724), (4.13, 0.296, 0.092), gilt, 0.017)
        tube(
            [
                (s * 1.581, 0, 6.583),
                (s * 1.681, 0, 6.948),
                (s * 2.437, 0, 6.213),
                (s * 2.791, 0, 6.015),
            ],
            0.044,
            cream,
            n=7,
        )
    crossing(2.421, 7.273, 4.866)


def tide_eye():
    with at((0, -0.201, 7.269)):
        disk(O, 1.059, 0.184, adria, n=26, b=0.052)
        disk((0, -0.096, 0), 0.904, 0.074, clotted, n=26, b=0.013)
        ring((0, -0.133, 0), 0.976, 0.043, gilt, F, n=28, k=6)
        for i in range(16):
            with at(rot=(0, i * P / 8, 0)):
                box(
                    (0, -0.144, 0.774),
                    (0.048, 0.029, 0.166 if i % 4 == 0 else 0.071),
                    adria,
                    0.006,
                )
        # Wave bands under the pointer and a sunrise above it.
        for j in range(2):
            a = [
                (x, -0.151, -0.269 - j * 0.201 + 0.051 * sin(x * 12.81 + j))
                for x in row(18, 0.068)
            ]
            tube(a, 0.033, duckegg if j == 0 else adria, n=6)
        disk((0, -0.152, 0.438), 0.174, 0.041, gold, n=14)
        with part("Tide", (0, -0.211, 0)):
            with at((0, -0.209, 0), rot=(0, -0.828, 0)):
                poly(
                    [
                        (-0.079, -0.226),
                        (0.079, -0.226),
                        (0.081, 0.383),
                        (0.169, 0.336),
                        (0, 0.682),
                        (-0.176, 0.339),
                        (-0.077, 0.389),
                    ],
                    0,
                    0.044,
                    cardinal,
                    F,
                )
                disk((0, -0.032, 0), 0.111, 0.099, brass, n=9)
        oblique("Tide", Y, [-34, 127])
        animate("Tide", 0.031, start=46, wave=79)


def salt_fort():
    edit(
        "Battered the walls toward the sea, corbelled out the crenellations and opened a continuous stone vault overhead. The harbour tide hand swings over two enamel waves. The land side keeps a narrow parapet and door set into each tower."
    )
    sandy = "efbf79"
    salt = "ffedc1"
    radius = 2.629
    for s in sides:
        x = s * 5.694
        with at((x, 0, 0)):
            prof = [
                (2.863, 0.0),
                (2.893, 0.237),
                (2.818, 0.664),
                (2.757, 0.734),
                (2.652, 0.943),
                (2.221, 8.714),
                (2.546, 9.013),
                (2.647, 9.287),
                (2.731, 9.499),
                (2.732, 9.632),
            ]
            turned(
                O,
                prof,
                sandy,
                n=20,
                shade=lambda a, r, z, j: tone(
                    sandy, 0.794 + 0.19 * min(1, z / 1.127) + 0.06 * sin(a * 5)
                ),
            )
            for j in range(16):
                with at(rot=(0, 0, j * P / 8)):
                    if j % 2 == 0:
                        wedge = [
                            (-0.39, -2.72),
                            (0.39, -2.72),
                            (0.363, -2.036),
                            (-0.363, -2.036),
                        ]
                        poly(wedge, 10.121, 0.981, sandy)
                        box((0, -2.378, 10.626), (0.927, 0.791, 0.146), salt, 0.036)
                    box(
                        (0, -2.375, 8.889),
                        (0.336, 0.447, 0.749),
                        sillstone,
                        0.039,
                        (-0.311, 0, 0),
                    )
            for z, r, h, c in [
                (0.328, 2.893, 0.236, "967866"),
                (0.916, 2.72, 0.149, "c37e4c"),
                (8.363, 2.334, 0.213, salt),
                (9.311, 2.719, 0.244, salt),
            ]:
                cyl((0, 0, z), r, h, c, n=20, b=0.034)
            for a in [0, s * 1.427, s * 3.046, -s * 0.796]:
                with at(rot=(0, 0, a)):
                    with at((0, -2.427, 5.397), rot=(-0.055, 0, 0)):
                        poly(
                            arch_points(0.796, 1.926, 0.401),
                            -0.066,
                            0.357,
                            beachstone,
                            F,
                        )
                        fanlight(0.771, 1.886, 0.396, salt, "2c3d50", 0.082, n=2)
                        box((0, -0.109, 1.907), (0.247, 0.283, 0.311), clotted, 0.019)
                    if abs(a) > 2:
                        poly(arch_points(1.501, 2.893, 0.771), 2.669, 0.522, corbel, F)
                        poly(
                            arch_points(1.154, 2.652, 0.581), 2.927, 0.171, harboroak, F
                        )
                        for z in [0.358, 1.966]:
                            box((0, -3.056, z), (1.086, 0.095, 0.134), iron, 0.015)
                        ring((0.31, -3.121, 1.112), 0.117, 0.031, brass, F, n=13, k=6)
                        disk((0.31, -3.049, 1.204), 0.071, 0.227, gilt, n=10)
            for a in [0, P / 4]:
                with at(rot=(0, 0, a)):
                    post_box(O, radius + 0.094, 9.625)
            mast((0, 0, 9.563), 3.497, "Ff4b532" if s > 0 else "Fb73736", 1.594)
            with at((0, 0, 9.591)):
                cyl((0, 0, 0.111), 0.398, 0.222, oldwhite, n=10)
                for i in range(3):
                    stick(
                        (0, 0, 0.759),
                        radial(i * T / 3, 0.766, 0.001),
                        0.044,
                        brass,
                        n=7,
                    )
    width = 6.529
    # Vault fill is continuous along the passage. Decorative keys are separate.
    outline = arch_points(width, 6.039, 1.822)[2:] + [
        (-width / 2, 6.365),
        (width / 2, 6.365),
    ]
    poly(outline, 0, 2.868, sandy, F)
    box((0, 0, 7.171), (7.919, 3.154, 1.819), sandy, 0.027)
    for a in [0, P]:
        with at((0, 0, 0), rot=(0, 0, a)):
            with at((0, -1.449, 0)):
                stone_arch(width, 4.217, 1.822, sillstone)
                for x in row(6, 1.351):
                    box((x, 0, 8.358), (0.753, 0.596, 0.733), sandy, 0.028)
                    box((x, 0, 8.757), (0.831, 0.685, 0.138), salt, 0.019)
                for z in [6.397, 8.06]:
                    box((0, 0.031, z), (7.892, 0.667, 0.149), clotted, 0.023)
                for s in sides:
                    x = s * 2.128
                    disk((x, -0.148, 7.234), 0.421, 0.327, beachstone, n=16)
                    disk((x, -0.307, 7.234), 0.311, 0.164, jetblue, n=14)
                    ring((x, -0.363, 7.234), 0.308, 0.043, brass, F, n=18, k=6)
                    lantern_bracket((x * 1.579, -0.254, 4.869), 1.614)
                    base_box(0.368, 0.422, 4.293, 0, s * 3.408)
                if a == 0:
                    tide_eye()
                else:
                    disk((0, -0.169, 7.21), 0.621, 0.267, adria, n=18)
                    star((0, -0.31, 7.21), 0.497, gilt, points=8, depth=0.119)
    base_box(7.817, 3.169, 2.021, 6.073)
    crossing(3.639, 5.477, 4.683)


def spiral_cone():
    with at((0, 0, 0)):
        waffle = [
            (0.553, 0.0),
            (0.723, 0.212),
            (1.617, 2.44),
            (1.767, 2.519),
            (1.79, 2.682),
            (1.674, 2.761),
        ]
        turned(
            O,
            waffle,
            "d98939",
            n=28,
            shade=lambda a, r, z, j: mix("bc6828", "edaf55", z / 2.781),
        )
        for j in range(13):
            for s in sides:
                path = []
                for k in range(12):
                    t = k / 11
                    a = T * j / 13 + s * log(1 + 1.28 * t) * 2.279
                    path.append(radial(a, 0.737 + 0.883 * t, 0.206 + 2.231 * t))
                tube(path, 0.041, "f5b669", n=6)
        for z, r in [(0.277, 0.766), (2.343, 1.585), (2.694, 1.769)]:
            ring((0, 0, z), r, 0.084, "f1ad59", n=28, k=6)
        # One continuous strawberry and vanilla ribbon tapers to a lifted hook.
        path = []
        radii = []
        for j in range(137):
            t = j / 136
            a = t * T * 3.281 - 1.961
            r = 1.612 * (1 - t) ** 0.883
            path.append(
                radial(a, r, 2.739 + 3.027 * t + 0.642 * t**13)
                + V((-0.348 * t**8, 0, 0))
            )
            radii.append((0.831 - 0.252 * t) * (1 - 0.951 * t**16))

        def flavor(j, a):
            mix0 = 0.48 + 0.472 * sin(2 * a + j * 0.031)
            return mix("f68195", "ffefd3", mix0)

        flute(
            path,
            radii,
            gloss("f8859a"),
            ry=radii,
            right=Z,
            n=18,
            q=1,
            colors=flavor,
            creases=0.051,
        )
        turned(O, [(1.963, 2.677), (1.36, 4.166), (0.414, 5.617)], "f69c99", n=20)
        oval_form(
            (0.147, 0.022, 6.195),
            (0.567, 0.564, 0.546),
            gloss("dc3143"),
            n=16,
            m=10,
            warp=lambda p: (p.x, p.y, p.z - 0.261 * p.z**11),
        )
        curl(
            [
                (0.149, 0, 6.487),
                (0.306, 0, 6.941),
                (0.319, 0.021, 7.362),
                (-0.247, 0.093, 7.467),
            ],
            0.061,
            "764331",
            n=7,
        )
        lock(
            [(0.201, 0.044, 7.19), (0.766, 0.117, 7.626), (1.481, 0.043, 7.227)],
            0.33,
            "U3e8f51",
            thick=0.284,
            right=Z,
            steps=9,
        )


def gelato():
    edit(
        "Piped a single twisting strawberry ribbon over a diamond waffle cone. The sign turns on a brass bearing above the striped parlour. The red serving counter is wide enough to accept the sundae and leaves the front queue clear."
    )
    mauve = "d34e63"
    cove = "207571"
    r = 3.699
    n = 24
    base_box(6.312, 6.278, 4.593)
    with at(rot=(0, 0, P / 4)):
        base_box(6.29, 6.29, 4.593)
    turned(
        O,
        [
            (3.758, 0),
            (3.847, 0.118),
            (3.813, 0.391),
            (3.612, 0.443),
            (3.621, 4.063),
            (3.873, 4.162),
            (3.917, 4.368),
        ],
        clotted,
        n=24,
    )
    for j in range(n):
        a = T * j / n
        if j % 2 == 0:
            with at(rot=(0, 0, a + P / n)):
                box((0, -3.612, 2.192), (0.937, 0.071, 3.856), "f2a8ac", 0.043)
        if j % 6 == 0:
            with at(rot=(0, 0, a)):
                if j == 0:
                    box((0, -3.553, 2.158), (4.278, 0.583, 3.599), cove, 0.106)
                    with at((0, -3.892, 2.193)):
                        frame_lite(3.992, 3.012, porcelain, 4, 3, 0.162, "30576b")
                    pullout(
                        (0, -3.789, 3.665),
                        4.818,
                        1.342,
                        mauve,
                        porcelain,
                        n=13,
                        depth=0.466,
                    )
                    box((0, -4.273, 0.989), (4.394, 1.797, 0.147), mauve, 0.065)
                    for s in sides:
                        x = s * 1.838
                        arc_post((x, -4.148, 0), 0.153, 0.958, porcelain, gilded)
                        beam((x, -4.137, 0.558), (x, -4.656, 0.938), 0.117, cream)
                    base_box(4.34, 1.787, 1.056, 0, 0, -4.278)
                    dropoff("Sundae", (0, -4.586, 1.0625), 213)
                elif j == 12:
                    box((0, -3.629, 1.542), (2.036, 0.422, 3.083), cove, 0.08)
                    box((0, -3.847, 1.441), (1.678, 0.123, 2.854), duckegg, 0.053)
                    with at((0, -3.923, 2.054)):
                        frame_lite(1.274, 1.052, porcelain, 2, 2, 0.083)
                    disk((0.619, -3.969, 1.242), 0.104, 0.174, brass, n=9)
                else:
                    box((0, -3.497, 2.261), (3.183, 0.537, 2.47), cove, 0.129)
                    with at((0, -3.763, 2.258)):
                        frame_lite(2.964, 2.146, porcelain, 4, 2, 0.17, "31526c", True)
                    box((0, -3.774, 1.091), (3.397, 0.449, 0.139), mauve, 0.042)
    turned(
        O,
        [
            (3.698, 4.029),
            (4.058, 4.157),
            (4.241, 4.355),
            (4.193, 4.609),
            (3.972, 4.711),
            (3.398, 4.768),
        ],
        mauve,
        n=32,
    )
    ring((0, 0, 4.296), 4.216, 0.068, clotted, n=32, k=7)
    box((0, -4.092, 4.559), (4.077, 0.309, 0.961), cove, 0.142)
    enamel(
        (0, -4.266, 4.557),
        "GELATO",
        0.546,
        porcelain,
        slant=0.071,
        width=3.41,
        track=1.749,
    )
    turned(O, [(1.331, 4.633), (1.062, 4.996), (0.673, 5.201)], duckegg, n=20)
    ring((0, 0, 5.107), 0.756, 0.063, brass, n=20, k=6)
    with at((0, 0, 5.209)), part("Cone"):
        spiral_cone()
    motion("Cone", "y")
    animate("Cone", 16.3)
    socket("Entry", (0, -5.719, 0))
