"""Produce and pastries from the valley's farm shops."""

from forms import *
from icing import sugar
from motors import wheel

cheddar = "ffe493"
wax = "c34d32"
pith = "fff2cc"
vanilla = "fff1cd"
jam = "b91d3e"
chocolate = "622d27"
malt = "c37733"
toast = "963f18"
ginger = "e6a651"


def slate_board(r, h=0.072, c="62717a"):
    turned(O, [(r - 0.046, 0), (r, 0.031), (r, h - 0.014), (r - 0.013, h)], c, 40)
    ring((0, 0, h - 0.013), r - 0.006, 0.008, "9db3b1", n=38, k=5)


def emmental():
    def rind(a, b, eyes, face1, face2, steps):
        r = 0.657
        h = 0.391
        outer = [
            (r * cos(a + (b - a) * i / steps), r * sin(a + (b - a) * i / steps))
            for i in range(steps + 1)
        ]

        def cut_face(outline, spots, z):
            perforated(outline, [oval(x, y, w, n=14) for x, y, w in spots], cheddar, z)
            for x, y, w in spots:
                rows = []
                for rr, d in [
                    (1, 0),
                    (0.93, -0.076),
                    (0.9, -0.445),
                    (0.774, -0.719),
                    (0.531, -0.904),
                    (0.105, -1.036),
                ]:
                    rows.append(
                        [
                            (x + w * u * rr, y + w * v * rr, z + w * d)
                            for u, v in circle(14)
                        ]
                    )
                start = len(source.model.active.c)
                skin(rows, cheddar, cap=False)
                mesh(rows[-1], [tuple(range(14))], "d79731")
                for k, col in enumerate(
                    [cheddar, "fcd272", "ecb154", "e1a935", "d89a36", "ca8729"]
                ):
                    j = start + k * 14
                    source.model.active.c[j : j + 14] = [pigment(col)[1]] * 14

        cut_face([(0, 0)] + outer, eyes, h)
        bottom = [(0, 0, 0)] + [(x, y, 0) for x, y in outer]
        # Split the sector into triangles even if it covers most of the disc.
        mesh(bottom, [(0, j + 1, j) for j in range(1, len(bottom) - 1)], "ecd078")
        for s, phi, spots in [(1, a, face1), (-1, b, face2)]:
            with at(rot=(0, 0, phi), scale=(1, s, 1)), at(rot=(P / 2, 0, 0)):
                cut_face([(0, 0), (r, 0), (r, h), (0, h)], spots, 0)
        for outline, c in [
            (
                [
                    (1, 0),
                    (1.025, 0.006),
                    (1.05, 0.032),
                    (1.056, 0.108),
                    (1.054, 0.331),
                    (1.049, 0.36),
                    (1.018, 0.39),
                    (1, h),
                ],
                wax,
            ),
            ([(1.056, 0.125), (1.06, 0.143), (1.06, 0.266), (1.055, 0.281)], "f5c36a"),
        ]:
            rows = [
                [(x * factor, y * factor, z) for x, y in outer] for factor, z in outline
            ]
            surface(rows, c)
            for k in [0, -1]:
                line = [row[k] for row in rows]
                mesh(
                    line,
                    [
                        (
                            tuple(range(len(line)))
                            if k == -1
                            else tuple(reversed(range(len(line))))
                        )
                    ],
                    c,
                )

    slate_board(0.737)
    with at((0, 0, 0.072)):
        rind(
            -0.58,
            T - 1.84,
            [
                (0.512, -0.122, 0.088),
                (0.217, 0.109, 0.043),
                (0.124, 0.524, 0.067),
                (-0.312, 0.339, 0.112),
                (-0.276, -0.11, 0.066),
                (-0.504, -0.29, 0.045),
                (-0.309, -0.37, 0.051),
                (0.021, 0.278, 0.093),
                (0.427, 0.296, 0.051),
                (-0.499, 0.1, 0.052),
            ],
            [
                (0.116, 0.111, 0.05),
                (0.341, 0.235, 0.091),
                (0.532, 0.095, 0.047),
                (0.541, 0.318, 0.034),
            ],
            [(0.16, 0.245, 0.074), (0.33, 0.092, 0.049), (0.545, 0.244, 0.085)],
            38,
        )
        with part("Sample", (0.019, 0.11, 0.396)):
            with at((-0.264, -0.029, 0.392), rot=(0, 0, -0.181)):
                rind(
                    0.081,
                    1.341,
                    [
                        (0.255, 0.157, 0.063),
                        (0.504, 0.287, 0.054),
                        (0.206, 0.469, 0.064),
                    ],
                    [
                        (0.12, 0.127, 0.064),
                        (0.228, 0.304, 0.054),
                        (0.35, 0.142, 0.079),
                        (0.495, 0.273, 0.07),
                        (0.588, 0.084, 0.031),
                    ],
                    [(0.168, 0.18, 0.071), (0.35, 0.175, 0.04), (0.486, 0.261, 0.088)],
                    12,
                )
        motion("Sample", "y", [0, 0.33], "slide")
    edit(
        "Cut out a matching wedge. Recessed each cheese eye into the exposed faces and curled red wax over the rim. The sample lifts off a slate round"
    )


def farm_box(width, depth, height, c="bb763e", count=3, badge=None):
    # Outside dimensions include the corner straps.
    x = width / 2
    y = depth / 2
    h = height
    wood1 = board(c)
    wood2 = board(tone(c, 1.18))
    planks((0, 0, 0.032), (width - 0.066, depth - 0.066, 0.064), wood1, 6)
    dy = (h - 0.037) / count
    for s in sides:
        for t in sides:
            box(
                (s * (x - 0.095), t * (y - 0.095), h * 0.502),
                (0.09, 0.09, h),
                wood1,
                0.008,
            )
        for j in range(count):
            col = wood2 if j % 2 else wood1
            z = 0.014 + (j + 0.5) * dy
            box((0, s * (y - 0.034), z), (width - 0.047, 0.041, dy - 0.019), col, 0.005)
            if j == count - 1 and dy > 0.122:
                with at((s * (x - 0.033), 0, z), SIDE):
                    cutout(
                        list(rim(depth - 0.114, dy - 0.018, 0.012, n=2)),
                        [list(rim(0.334, 0.084, 0.041, 5))],
                        0.043,
                        col,
                    )
            else:
                box(
                    (s * (x - 0.033), 0, z),
                    (0.041, depth - 0.112, dy - 0.019),
                    col,
                    0.006,
                )
            for t in sides:
                disk((t * (x - 0.107), s * (y - 0.012), z), 0.014, 0.009, gun, n=7)
                disk((t * (x - 0.011), s * (y - 0.107), z), 0.014, 0.009, gun, X, n=7)
        for t in sides:
            for z in (0.066, h - 0.07):
                box(
                    (t * (x - 0.06), s * (y - 0.009), z),
                    (0.117, 0.017, 0.074),
                    gun,
                    0.006,
                )
                box(
                    (t * (x - 0.009), s * (y - 0.063), z),
                    (0.017, 0.119, 0.074),
                    gun,
                    0.006,
                )
                bolt((t * (x - 0.078), s * (y - 0.019), z), 0.014, Y, steel)
        if badge:
            with at((0, (y - 0.006) * s, h * 0.512), rot=(0, 0, 0 if s < 0 else P)):
                badge()


def melon_label():
    flat_panel(O, 0.497, 0.208, 0.021, 0.022, vanilla)
    gasket((0, -0.012, 0), 0.468, 0.184, 0.02, 0.005, pine)
    with at((-0.095, -0.011, 0.036), rot=(0, 0.191, 0)):
        for j, (r, c) in enumerate(
            [(0.114, pine), (0.099, "9cc947"), (0.087, ivory), (0.079, red)]
        ):
            poly(
                [(r * cos(pi * i / 16), -r * sin(pi * i / 16)) for i in range(17)],
                0.004 * j,
                0.006,
                c,
                F,
            )
        for x, z in [(-0.032, -0.029), (0.014, -0.046), (0.046, -0.026)]:
            ell((x, -0.017, z), (0.007, 0.003, 0.011), choc, n=7, m=4)
    digits((0.114, -0.012, 0), "14", 0.126, pine)


def melon(p, r, rot, c0="206353"):
    with at(p, rot, r):
        profile = [
            (0.166, -1.126),
            (0.482, -1.028),
            (0.758, -0.796),
            (0.944, -0.451),
            (1, 0),
            (0.958, 0.371),
            (0.779, 0.803),
            (0.51, 1.017),
            (0.276, 1.104),
            (0.098, 1.097),
        ]

        def tint(a, r, z, k):
            v = (
                0.42
                + 0.46 * cos(a * 7 + sin(z * 7) * 0.319)
                + 0.106 * sin(13 * a - 2 * z)
            )
            return mix(c0, "9aba44", min(1, max(0, v**2)))

        turned(O, profile, c0, 28, shade=tint)
        tube(
            [
                (0, 0, 1.068),
                (0.034, 0.036, 1.182),
                (0.102, 0.026, 1.232),
                (0.19, 0.026, 1.21),
            ],
            [0.079, 0.06, 0.049, 0.037],
            "78733a",
            n=6,
        )
        ell((0, 0, -1.114), (0.082, 0.091, 0.028), bark, n=7)


def harvest():
    farm_box(1.419, 1.369, 0.617, badge=melon_label)
    for j, y in enumerate(row(3, 0.406)):
        for k, x in enumerate(row(3, 0.409)):
            with at((x, y, 0.266), (0.123 * (j - 1), -0.053 * (k - 1), 0.15)):
                melon(
                    O, 0.195, (0.883 + (0.2 if k == 0 else 0), 0.179, (j + k) * 0.639)
                )
    for j, y in enumerate(row(2, 0.411)):
        for k, x in enumerate(row(2, 0.417)):
            melon((x, y, 0.573), 0.211, (1.074, 0.241, 0.498 + j - 0.417 * k))
    melon((0.032, 0.011, 0.879), 0.211, (1.143, 0.196, -0.988))
    edit(
        "Stacked fourteen striped melons with curled stems in a banded fruit case. Rounded hand holes break through both ends. A cut melon on the packing label identifies the load from either side"
    )


def berry(p, r, rot=None, c="e63a32"):
    with at(p, rot, r):
        p0 = [
            (0.27, 0),
            (0.71, 0.174),
            (0.922, 0.522),
            (0.927, 1.046),
            (0.795, 1.529),
            (0.553, 1.897),
            (0.31, 2.062),
            (0.127, 2.107),
        ]
        turned(
            O,
            p0,
            gloss(c),
            14,
            shade=lambda a, r, z, i: mix(
                "b11724", "f94a33", min(1, 0.14 + z * 0.473 + 0.094 * cos(a))
            ),
        )
        for j, (rad, z, n) in enumerate(
            ((0.925, 0.661, 6), (0.89, 1.199, 6), (0.677, 1.69, 5))
        ):
            for k in range(n):
                a = T * (k + j * 0.5) / n
                with at(rot=(0, 0, a)):
                    ell(
                        (rad, 0, z),
                        (0.046, 0.053, 0.101),
                        cream,
                        rot=(0, -j * 0.236, 0),
                        n=6,
                        m=4,
                    )


def piped_cream(p, r, h, c=sugar, tilt=0):
    # A single continuous iced ribbon with an off-center peak.
    pts = []
    radii = []
    for k in range(52):
        t = k / 51
        a = t * T * 2.69 + tilt
        u = r * (1 - t) ** 0.78 * 0.723
        pts.append(
            (
                u * cos(a) - r * 0.23 * t**10,
                u * sin(a),
                t * h * 0.845 + h * 0.222 * t**14,
            )
        )
        radii.append(r * (0.356 - 0.111 * t) * (1 - 0.87 * t**12))
    with at(p):
        tube(pts, radii, c, n=10)
        lathe(
            O, [(r * 0.832, 0), (0.518 * r, h * 0.618), (0.204 * r, h * 0.831)], c, n=13
        )


def dessert_plate(r, c="dcf3ef"):
    turned(
        O,
        [
            (0.38 * r, 0),
            (0.573 * r, 0.005),
            (0.602 * r, 0.031),
            (0.902 * r, 0.079),
            (0.996 * r, 0.123),
            (1 * r, 0.148),
            (0.971 * r, 0.161),
            (0.853 * r, 0.139),
            (0.733 * r, 0.106),
            (0.603 * r, 0.088),
        ],
        gloss(c),
        36,
    )
    ring((0, 0, 0.159), 0.959 * r, 0.007, gilt, n=36, k=5)
    ring((0, 0, 0.136), 0.841 * r, 0.009, gloss(teal), n=36, k=5)


def fruit_cherry(p, r):
    with at(p, scale=r):
        turned(
            O,
            [
                (0.196, -0.803),
                (0.614, -0.683),
                (0.921, -0.247),
                (0.991, 0.218),
                (0.815, 0.694),
                (0.461, 0.874),
                (0.18, 0.793),
                (0.132, 0.619),
            ],
            "Jcd193d",
            16,
        )
        tube(
            [
                (0, 0, 0.621),
                (0.09, 0.024, 1.26),
                (0.388, 0.045, 1.93),
                (0.795, 0.054, 2.556),
            ],
            [0.089, 0.079, 0.057, 0.051],
            pine,
            6,
        )
        lobe(
            (0.539, 0.052, 2.233),
            (0.86, 1.654, 1.794),
            leaf,
            rot=(0.472, -0.18, 1.489),
            curve=-0.423,
            fold=0.123,
        )
        ell(
            (-0.415, -0.771, 0.52),
            (0.193, 0.059, 0.062),
            "ffacb3",
            rot=(0.454, 0.698, -0.31),
            n=9,
            m=4,
        )


def ice_cream():
    turquoise = "J4daeb5"
    turned(
        O,
        [
            (0.282, 0),
            (0.337, 0.017),
            (0.341, 0.054),
            (0.309, 0.079),
            (0.144, 0.108),
            (0.097, 0.167),
            (0.081, 0.393),
            (0.139, 0.487),
            (0.317, 0.557),
            (0.395, 0.613),
            (0.492, 0.774),
            (0.534, 0.952),
            (0.531, 0.984),
            (0.498, 0.997),
            (0.458, 0.969),
            (0.404, 0.821),
            (0.273, 0.654),
            (0.117, 0.621),
        ],
        turquoise,
        48,
        lambda a, r, z, j: (
            cos(a) * (r + 0.016 * cos(12 * a) if j in (8, 9, 10) else r),
            sin(a) * (r + 0.016 * cos(12 * a) if j in (8, 9, 10) else r),
            z,
        ),
    )
    for z, r in [(0.066, 0.338), (0.397, 0.094), (0.912, 0.533), (0.984, 0.529)]:
        ring((0, 0, z), r, 0.011, gilt, n=30, k=5)
    ell((0, 0, 0.244), (0.13, 0.13, 0.093), turquoise, n=15, m=6)
    for j, c in enumerate(("fb8b91", "95d99b", "c17b4e")):
        a = T * j / 3 - 1.83
        with at(
            (0.237 * cos(a), 0.237 * sin(a), 1.139 - 0.013 * (j == 2)), (0.07, 0.112, a)
        ):
            ell(O, (0.278, 0.28, 0.286), c, n=20, m=11, q=0.937)
            for k in range(10):
                with at(rot=(0, 0, T * k / 10)):
                    ell(
                        (0.244, 0, -0.006),
                        (0.047, 0.076, 0.069),
                        tone(c, rng().uniform(0.918, 1.021)),
                        n=8,
                        m=4,
                    )
            for k in range(14):
                aa = rng().uniform(0, T)
                b = rng().uniform(0.39, 1.39)
                p = (0.278 * sin(b) * cos(aa), 0.28 * sin(b) * sin(aa), 0.285 * cos(b))
                ell(
                    p,
                    (0.021, 0.014, 0.016),
                    [gloss(jam), chocolate, "744431"][j],
                    rot=(0, b, aa),
                    n=7,
                    m=4,
                )
    for s in sides:
        with at(
            (0.127 * s, 0.247, 1.039), (-0.194, s * (0.406 if s < 0 else 0.253), 0)
        ):
            h = 0.816 if s < 0 else 0.717
            lathe(
                O,
                [
                    (0.05, 0),
                    (0.054, h - 0.007),
                    (0.046, h),
                    (0.034, h),
                    (0.029, h - 0.033),
                    (0.03, 0.021),
                ],
                ginger,
                14,
                Z,
                False,
                True,
            )
            cyl((0, 0, h - 0.048), 0.036, 0.026, choc, n=10)
            for t in sides:
                tube(
                    [
                        (
                            0.052 * cos(a * P / 8 + t * P * 0.5),
                            0.052 * sin(a * P / 8 + t * P * 0.5),
                            h * (a / 64) * 0.981,
                        )
                        for a in range(65)
                    ],
                    0.008,
                    toast,
                    5,
                )
    piped_cream((0, -0.019, 1.304), 0.282, 0.358)
    fruit_cherry((-0.042, -0.037, 1.673), 0.104)
    edit(
        "Fluted the enamel soda glass, added twin hollow rolled wafers and piped a spiral under a stemmed cherry. Fruit chips break up the three different scoops"
    )


def pudding():
    dessert_plate(0.759)
    cyl((0, 0, 0.102), 0.584, 0.026, "Jb41937", n=33)
    with part("Pudding", (0, 0, 0.109)):
        p = [
            (0.481, 0.096),
            (0.552, 0.109),
            (0.593, 0.154),
            (0.611, 0.229),
            (0.581, 0.456),
            (0.522, 0.684),
            (0.477, 0.728),
            (0.416, 0.751),
            (0.22, 0.758),
        ]

        def flan(a, r, z, i):
            wave = (1 + cos(10 * a)) * 0.5
            rr = r + (0.043 * (wave**0.611) - 0.019) * (1 if i < 7 else 0.61)
            return (rr * cos(a), rr * sin(a), z)

        turned(
            O,
            p,
            "Jdb3755",
            60,
            flan,
            lambda a, r, z, i: mix(
                "b51641",
                "ff9183",
                max(0, min(1, 0.45 * z + 0.184 * cos(10 * a) + 0.19)),
            ),
        )
        # A pale layer set separately in the same mould.
        turned(
            O,
            [
                (0.526, 0.643),
                (0.522, 0.685),
                (0.481, 0.739),
                (0.422, 0.767),
                (0.237, 0.776),
            ],
            gloss("ffe4d4"),
            60,
            flan,
            cap=False,
        )
        sauce((0, 0, 0.757), 0.451, 0.153, jam, n=60)
        for j in range(6):
            a = T * j / 6
            with at((0.181 * cos(a), 0.181 * sin(a), 0.759), (0, 0, a)):
                if j % 2:
                    piped_cream(O, 0.108, 0.135)
                else:
                    berry(O, 0.092, (0, 0.34, 0))
        lobe(
            (0.035, 0.025, 0.851), (0.145, 0.249, 0.21), leaf, rot=(0.564, 0.1, -0.199)
        )
        piped_cream((0, 0, 0.776), 0.131, 0.117)
        fruit_cherry((0, -0.015, 0.948), 0.105)
    motion("Pudding", "z", [-4, 4])
    edit(
        "Replaced separate lobes with a seamless fluted jelly mould. Set a vanilla collar, berry glaze and piped fruit crown over a gilt-edged dish. The jelly pivots at the plate"
    )


def popcorn_cart():
    c = "c7333a"
    press(
        O,
        [
            (0.233, 0.856, 0.616, 0.068),
            (0.29, 0.918, 0.688, 0.088),
            (0.776, 0.931, 0.71, 0.057),
            (0.799, 0.964, 0.737, 0.069),
        ],
        c,
    )
    for z in (0.301, 0.736):
        gasket((0, 0, z), 0.927, 0.707, 0.076, 0.011, brass, Z)
    flat_panel((0, -0.365, 0.507), 0.691, 0.34, 0.033, 0.081, vanilla)
    gasket((0, -0.384, 0.507), 0.663, 0.316, 0.069, 0.008, brass)
    # Three-kernel painted sign in a scalloped field.
    with at((0, -0.373, 0.541)):
        poly(
            [(-0.123, 0.009), (-0.081, -0.149), (0.081, -0.149), (0.123, 0.009)],
            0.012,
            0.016,
            red,
            F,
        )
        for s in (-1, 0, 1):
            poly(
                [
                    (s * 0.081 - 0.017, 0.009),
                    (s * 0.054 - 0.014, -0.133),
                    (s * 0.054 + 0.014, -0.133),
                    (s * 0.081 + 0.017, 0.009),
                ],
                0.024,
                0.01,
                white,
                F,
            )
        for x, z in [(-0.083, 0.037), (0.004, 0.079), (0.082, 0.041), (0.013, 0.019)]:
            ell((x, -0.022 - z * 0.07, z), (0.053, 0.019, 0.052), gold, n=11, m=6)
        for s in sides:
            for j in range(3):
                stick(
                    (0.187 * s, -0.013, -0.051 + j * 0.04),
                    ((0.229 + 0.027 * (j % 2)) * s, -0.013, -0.058 + j * 0.048),
                    0.009,
                    red,
                    n=6,
                )
    for x in row(2, 0.444):
        flat_panel((x, 0.354, 0.526), 0.415, 0.335, 0.023, 0.025, "e55241", Y)
        knob = (x + (0.138 if x < 0 else -0.138), 0.389, 0.526)
        ell(knob, 0.028, brass, n=9)
    y = -0.026
    cyl((0, y, 0.306), 0.038, 1.161, gun, X, n=12)
    for s in sides:
        name = "Wheel_" + ("L" if s < 0 else "R")
        with part(name, (s * 0.547, y, 0.306)), at(
            (s * 0.547, y, 0.306), scale=(s, 1, 1)
        ):
            lathe(
                O,
                [
                    (0.248, -0.048),
                    (0.287, -0.048),
                    (0.306, -0.029),
                    (0.306, 0.028),
                    (0.287, 0.048),
                    (0.248, 0.048),
                ],
                rubber,
                28,
                X,
                False,
                True,
            )
            lathe(
                O,
                [(0.228, -0.037), (0.272, -0.037), (0.272, 0.039), (0.228, 0.039)],
                vanilla,
                26,
                X,
                False,
                True,
            )
            for k in range(10):
                with at(rot=(T * k / 10, 0, 0)):
                    cyl((0, 0, 0.154), 0.018, 0.197, c, n=8)
            cyl(O, 0.081, 0.134, c, X, n=14)
            bolt((0.077, 0, 0), 0.046, X, brass)
        motion(name, "x")
        for t in sides:
            cyl((s * 0.405, t * 0.306, 1.177), 0.036, 0.765, c, n=9)
            for z in (0.854, 1.5):
                cyl((s * 0.405, t * 0.306, z), 0.042, 0.049, brass, n=12)
        box((s * 0.409, 0, 1.165), (0.013, 0.601, 0.687), "Tffecd2", 0.002)
        box((0, s * 0.31, 1.17), (0.814, 0.012, 0.713), "Tffecd2", 0.002)
    # Back stand keeps the vending cart upright when it's parked.
    tube(
        [
            (-0.348, 0.262, 0.394),
            (-0.376, 0.412, 0.074),
            (-0.293, 0.426, 0.025),
            (0.293, 0.426, 0.025),
            (0.376, 0.412, 0.074),
            (0.348, 0.262, 0.394),
        ],
        0.024,
        gun,
        n=8,
    )
    for x in [-0.228, 0.228]:
        disk((x, 0.426, 0.025), 0.025, 0.102, rubber, X, b=0.001, n=12)
    tube(
        [
            (0.421, -0.256, 0.684),
            (0.677, -0.251, 0.753),
            (0.789, -0.242, 0.877),
            (0.801, 0.247, 0.877),
            (0.669, 0.249, 0.752),
            (0.441, 0.259, 0.684),
        ],
        0.017,
        brass,
    )
    cyl((0.801, 0, 0.877), 0.032, 0.409, board(wood), Y, n=9)
    press(
        (0, 0, 0.809),
        [(-0.029, 0.975, 0.794, 0.078), (0.022, 0.979, 0.789, 0.08)],
        brass,
    )
    # Kettle under the canopy, with a swinging tip arm.
    with part("Kettle", (0, 0.051, 1.302)):
        lathe(
            (0, 0.051, 1.307),
            [
                (0.127, -0.118),
                (0.198, -0.072),
                (0.224, 0.074),
                (0.225, 0.102),
                (0.203, 0.103),
                (0.172, -0.05),
            ],
            steel,
            18,
        )
        cyl((0, 0.051, 1.408), 0.226, 0.018, brass, n=18)
    motion("Kettle", "x", [0, 48])
    cyl((0, 0.051, 1.302), 0.017, 1.049, gun, X, n=10)
    with part("Crank", (-0.531, 0.051, 1.302)):
        box((-0.507, 0.051, 1.228), (0.039, 0.046, 0.185), brass)
        cyl((-0.57, 0.051, 1.149), 0.027, 0.155, board(bark), X, n=10)
    motion("Crank", "x")
    for j in range(66):
        x = rng().uniform(-0.333, 0.333)
        y = rng().uniform(-0.224, 0.224)
        z = 0.862 + 0.18 * rng().random() * (1 - 0.664 * abs(x)) + 0.032 * cos(9 * x)
        with at((x, y, z), (x, y, 13 * y)):
            for p in ((0, 0, 0.028), (-0.03, -0.014, -0.006), (0.023, 0.017, -0.014)):
                ell(
                    p,
                    (0.049, 0.049, 0.049),
                    rng().choice([white, "ffe2a6", vanilla]),
                    n=7,
                    m=4,
                )
    box((0, 0, 0.882), (0.692, 0.478, 0.094), vanilla, 0.038)
    for j in range(11):
        x = 0.102 * (j - 5)
        with at((x, 0, 1.546), SIDE):
            cc = c if j % 2 == 0 else vanilla
            poly(
                [(-0.458, 0), (0.458, 0), (0.458, 0.058), (0, 0.239), (-0.458, 0.058)],
                0,
                0.1021,
                cc,
            )
            for s in sides:
                with at((0.45 * s, -0.013, 0)):
                    poly(
                        [
                            (-0.048, 0.034),
                            (-0.048, 0),
                            (-0.042, -0.033),
                            (0, -0.059),
                            (0.042, -0.033),
                            (0.048, 0),
                            (0.048, 0.034),
                        ],
                        0,
                        0.018,
                        cc,
                        X,
                    )
    stick((0, 0, 1.73), (0, 0, 1.95), 0.016, brass, n=8)
    ell((0, 0, 1.938), 0.036, brass, n=9)
    poly([(0, 1.771), (0.309, 1.831), (0, 1.921)], 0, 0.013, c, F)
    socket("Push", (0.801, 0, 0.877))
    edit(
        "Turned the snack machine into a pushcart with spoked wheels, parking leg, striped peaked canopy and corn emblem. A steel kettle tips inside the glazing and has its own winding crank"
    )


def pie(p, rot, lattice, flavour):
    with at(p, rot):

        def flute(a, r, z, i):
            v = r + 0.013 * cos(a * 18)
            return v * cos(a), v * sin(a), z

        turned(
            O,
            [
                (0.379, 0),
                (0.386, 0.019),
                (0.467, 0.136),
                (0.478, 0.153),
                (0.465, 0.165),
                (0.391, 0.126),
            ],
            steel,
            54,
            flute,
        )
        turned(
            O,
            [
                (0.397, 0.091),
                (0.425, 0.143),
                (0.447, 0.171),
                (0.331, 0.206),
                (0.106, 0.224),
            ],
            gloss(flavour),
            30,
        )
        for j in range(10):
            a = j * 2.4
            rad = 0.32 * j / 10
            ell(
                (rad * cos(a), rad * sin(a), 0.19),
                (0.094, 0.065, 0.043),
                gloss(tone(flavour, rng().uniform(0.87, 1.16))),
                n=8,
                m=4,
            )
        if lattice:
            for s in sides:
                for k, x in enumerate(row(6, 0.133)):
                    end = sqrt(0.458**2 - x**2)
                    path = []
                    for j in range(23):
                        y = end * (j / 11 - 1)
                        z = (
                            0.237
                            - 0.268 * (x * x + y * y)
                            + 0.017 * sin(y * P / 0.133) * (-1) ** k * s
                        )
                        path.append((x, y, z) if s > 0 else (y, x, z))
                    strip(
                        path,
                        0.072,
                        0.028,
                        "f3b454" if s > 0 else "e49334",
                        right=X if s > 0 else Y,
                    )
        else:
            cyl((0, 0, 0.196), 0.424, 0.069, "e8a646", b=0.029, n=24)
            for i in range(5):
                with at(rot=(0, 0, i * T / 5)):
                    ell((0.188, 0, 0.224), (0.093, 0.016, 0.016), choc, n=9, m=4)
        path = [
            (
                (0.457 + 0.012 * sin(22 * a)) * cos(a),
                (0.457 + 0.012 * sin(22 * a)) * sin(a),
                0.172 + 0.016 * sin(22 * a),
            )
            for a in [T * j / 88 for j in range(88)]
        ]
        tube(path, 0.043, "df8935", n=7, loop=True)


def cherry_pies():
    # The tray feet sit on the rolled rim, leaving space above the fruit.
    for j in range(4):
        key = "Pie_%d" % (j + 1)
        pos = (0.057 * sin(2 * j), 0.032 * cos(3 * j), 0.326 * j)
        with part(key, pos):
            with at(pos, rot=(0, 0, 0.3 * j + sin(j) * 0.274)):
                if j:
                    for k in range(4):
                        with at(rot=(0, 0, T * k / 4 + 0.47)):
                            box(
                                (0.426, 0, -0.023),
                                (0.115, 0.105, 0.182),
                                board(honey),
                                0.014,
                            )
                            box((0.433, 0, -0.112), (0.167, 0.133, 0.027), brass, 0.009)
                pie(O, None, j in (1, 3), ["d92846", "592445", "dc4330", "c5162e"][j])
        motion(key, "y", [0, 0.16], "slide")
    j = 3
    with reopen("Pie_4"):
        fruit_cherry((-0.088, 0.027, 1.293), 0.079)
    edit(
        "Wove alternating pastry strips over glossy fruit, crimped each crust, fluted the tins and seated them on wooden spacers. The four tins can be lifted separately"
    )


def pear():
    profile = [
        (0.206, 0),
        (0.376, 0.03),
        (0.505, 0.122),
        (0.624, 0.303),
        (0.661, 0.521),
        (0.62, 0.728),
        (0.519, 0.91),
        (0.402, 1.023),
        (0.329, 1.191),
        (0.292, 1.399),
        (0.226, 1.501),
        (0.098, 1.55),
        (0.044, 1.511),
    ]

    def shape(a, r, z, j):
        rr = r * (1 + 0.021 * sin(3 * a + z * 0.61) + 0.013 * sin(5 * a - z))
        return (rr * cos(a) - 0.159 * sin(z - 0.37) * z, 0.921 * rr * sin(a), z)

    def color(a, r, z, j):
        blush_factor = (
            max(0.0, cos(a + 0.863) * 0.723 + 0.19 * cos(z * 4.11 - 0.106)) ** 2
        )
        base = mix(
            "86ad3b", "efc743", (0.45 + 0.39 * sin(a * 2 + 0.5) + 0.086 * cos(z * 12))
        )
        return mix(base, "e05932", blush_factor)

    turned(O, profile, "c2be49", 36, shape, color)
    for k in range(88):
        a = rng().uniform(0, T)
        j = rng().randrange(2, 10)
        t = rng().random()
        v = V(shape(a, *profile[j], j)).lerp(V(shape(a, *profile[j + 1], j + 1)), t)
        ell(v, (0.009, 0.011, 0.013), "ae7539" if k % 3 == 0 else "ffde8b", n=6, m=4)
    twig = [
        (-0.213, 0, 1.44),
        (-0.239, 0, 1.623),
        (-0.215, 0, 1.766),
        (-0.183, 0, 1.852),
        (-0.17, 0, 1.914),
    ]
    tube(twig, [0.063, 0.048, 0.046, 0.043, 0.051], board("804429"), 8)
    with at((-0.231, 0, 1.726), (0.31, -0.064, -1.287)):
        lobe(O, (0.374, 0.757, 0.51), "5a8936", bend=0.15, curve=-0.62)
        tube(
            [
                (0, 0, 0),
                (0.018, 0.279, -0.059),
                (0.053, 0.497, -0.146),
                (0.054, 0.727, -0.28),
            ],
            [0.019, 0.013, 0.009, 0.005],
            "a2c158",
            n=6,
        )
    with at((-0.23, 0, 1.639)):
        ring(O, 0.055, 0.01, brass, n=12, k=6)
        tube(
            [
                (-0.043, -0.008, 0.008),
                (-0.165, -0.071, -0.058),
                (-0.277, -0.097, -0.113),
            ],
            0.009,
            red,
            n=6,
        )
        with at((-0.292, -0.103, -0.151), (-0.13, 0.37, 0)):
            disk(O, 0.124, 0.024, "277473", n=18)
            ring((0, -0.014, 0), 0.106, 0.007, gilt, Y, 19, 5)
            digits((0, -0.013, 0), "1", 0.136, ivory)
            for s in sides:
                box(
                    (s * 0.038, 0.019, -0.102),
                    (0.053, 0.016, 0.156),
                    cherry,
                    0.006,
                    (0, -s * 0.301, 0),
                )
    edit(
        "Sculpted an asymmetric prize pear with a bent neck, sun-red cheek, mottled freckles and a folded leaf. Tied a first-place rosette to its stem"
    )


def carrot(p, rot, c, h):
    with at(p, rot, (1, 1, h)):
        f = [
            (0.011, 0.003),
            (0.021, 0.091),
            (0.035, 0.153),
            (0.042, 0.252),
            (0.063, 0.32),
            (0.075, 0.475),
            (0.107, 0.673),
            (0.131, 0.816),
            (0.142, 0.898),
            (0.151, 0.973),
            (0.136, 1.043),
            (0.097, 1.063),
            (0.039, 1.041),
        ]

        def shape(a, r, z, i):
            return (r * cos(a) + 0.039 * sin(1.51 * P * z), r * 0.933 * sin(a), z)

        turned(
            O,
            f,
            c,
            13,
            shape,
            lambda a, r, z, k: mix(c, "ffce53", 0.098 + 0.086 * cos(3 * a + z)),
        )
        for j in [4, 6, 7, 9]:
            start = rng().random() * T
            pts = [
                shape(start + 0.18 * k, f[j][0], f[j][1] + 0.014 * sin(0.39 * k), j)
                for k in range(9)
            ]
            tube(
                pts,
                [0.002, 0.004, 0.006, 0.006, 0.006, 0.006, 0.006, 0.004, 0.002],
                tone(c, 0.68),
                n=5,
            )
        for j in range(3):
            a = T * j / 3 + 0.533
            with at((-0.039, 0, 1.01), (0, 0, a)):
                end = (0, 0.105, 0.326 - 0.071 * (j % 2))
                stick(O, end, 0.021, leaf, 0.016, n=5)
                for k in (1, 2):
                    for sign in sides:
                        with at(
                            V(end) * (0.327 * k),
                            (0.611, 0, sign * (0.623 + 0.16 * k)),
                            (0.813, 0.824, 0.927),
                        ):
                            lobe(
                                O,
                                (0.104, 0.223, 0.134),
                                ["87ac34", "669530", "387549"][j % 3],
                                fold=0.145,
                                curve=-0.247,
                                n=4,
                            )
                lobe(end, (0.112, 0.197, 0.16), leaf, (0.917, 0, 0), n=4)


def bunch():
    # Ball of hemp, double wrap, loop and tails.
    for k, (x, y) in enumerate(circle(6)):
        carrot(
            (0.252 * x, 0.252 * y, 0.012),
            (0.014 * x, -0.014 * y, T * k / 6),
            ["e46221", "f0831c", "dc541b"][k % 3],
            1 + 0.052 * sin(k * 3.416),
        )
    carrot(O, (0, 0.009, 0.241), "f97626", 1.11)
    for j in range(3):
        tube(
            [
                (0.361 * x, 0.361 * y, 0.702 + j * 0.036 + 0.022 * y + 0.009 * x)
                for x, y in circle(32)
            ],
            0.021,
            "dab379",
            loop=True,
        )
    ell((0, -0.367, 0.719), (0.079, 0.045, 0.043), honey, n=9, m=5)
    for s in sides:
        curl(
            [
                (0, -0.385, 0.723),
                (0.279 * s, -0.419, 0.835),
                (0.21 * s, -0.418, 0.623),
                (0, -0.398, 0.73),
            ],
            0.013,
            "e1b276",
            10,
            6,
        )
        curl(
            [
                (0, -0.374, 0.732),
                (0.061 * s, -0.433, 0.63),
                (0.041 * s, -0.412, 0.504),
                (0.093 * s, -0.415, 0.47 + s * 0.061),
            ],
            0.014,
            sand,
            9,
            6,
        )
    # A removable half bushel supports the pointed roots in transit.
    with part("HedgeBasket"):
        disk((0, 0, -0.021), 0.319, 0.054, board("bd7942"), Z, n=22)
        disk((0, 0, 0.019), 0.299, 0.054, board("845037"), Z, n=22)
        for k in range(18):
            with at(rot=(0, 0, k * T / 18)):
                with at((0.329, 0, 0.093), rot=(0, 0.157, 0)):
                    box(
                        O,
                        (0.036, 0.112, 0.271),
                        board(["d18c49", "cc8549", "db9754", "c47b37"][k % 4]),
                        0.006,
                    )
                    for z in [-0.089, 0.09]:
                        bolt((0.02, 0, z), 0.008, X, iron)
        for r, z in [(0.337, 0.006), (0.362, 0.186)]:
            ring((0, 0, z), r, 0.012, "7e4c30", n=20, k=6)
        for i in range(25):
            x, y = rng().uniform(-0.211, 0.211), rng().uniform(-0.172, 0.172)
            with at((x, y, 0.055), rot=(0, 0, rng().uniform(0, T))):
                tube(
                    [
                        (-0.11, 0, -0.017),
                        (-0.043, 0, 0.026),
                        (0.022, -0.016, 0.042),
                        (0.093, 0.011, 0.08),
                    ],
                    0.014,
                    sand if i % 3 else honey,
                    n=6,
                )
    focus(
        "HedgeBasket", "Remove the shallow lined basket to display the bunch on a hook."
    )
    edit(
        "Shaped seven tapering roots with shoulder creases, cut stems and spreading fronds. Lashed the bunch with three wraps of hemp and a bow and bedded it in straw in a removable stave basket"
    )


def cupcake():
    # Scored paper released from the scalloped paper cup at the lip.
    def paper(a, r, z, j):
        rr = r + 0.018 * cos(22 * a)
        return rr * cos(a), rr * sin(a), z

    turned(
        O,
        [
            (0.381, 0),
            (0.4, 0.028),
            (0.528, 0.521),
            (0.541, 0.542),
            (0.526, 0.563),
            (0.486, 0.543),
        ],
        "5bb8b3",
        44,
        paper,
        lambda a, r, z, j: "dff3d1" if cos(22 * a) < 0 else "238994",
    )
    lathe(
        O,
        [
            (0.46, 0.471),
            (0.547, 0.529),
            (0.57, 0.601),
            (0.541, 0.684),
            (0.459, 0.758),
            (0.331, 0.796),
        ],
        "b9662d",
        24,
    )
    piped_cream((0, 0, 0.747), 0.491, 0.664, "f68ba5")
    aim_at = probe()
    for j in range(34):
        a = j * 2.396
        t = j / 34
        point, n = aim_at(
            (0.82 * cos(a), 0.82 * sin(a), 0.786 + 0.51 * t), (-cos(a), -sin(a), 0)
        )
        if point is None:
            continue
        with at(point, aim(n)):
            ell(
                (0, 0, 0.006),
                (0.015, 0.034, 0.015),
                [vanilla, teal, gloss(red), lemon, lilac][j % 5],
                (0, 0, 0.961 * j),
                n=7,
                m=4,
            )
    with at((-0.021, 0, 1.268), (-0.027, -0.104, 0)):
        cyl((0, 0, 0.163), 0.059, 0.418, vanilla, n=16)
        tube(
            [
                (0.059 * cos(a * T / 12), 0.059 * sin(a * T / 12), a * 0.0091)
                for a in range(41)
            ],
            0.012,
            teal,
            6,
        )
        cyl((0, 0, 0.391), 0.009, 0.073, choc, n=7)
        with part("Flame", (0, 0, 0.401)):
            turned(
                (0, 0, 0.402),
                [(0.024, 0), (0.076, 0.052), (0.067, 0.109), (0.012, 0.211)],
                "Lffaf18",
                14,
                lambda a, r, z, j: (
                    r * cos(a) + 0.068 * (z / 0.211) ** 2,
                    r * sin(a),
                    z,
                ),
            )
            ell((0.002, -0.059, 0.056), (0.032, 0.018, 0.047), "Lfffdb2", n=9, m=5)
        motion("Flame", "z", [-11, 9])
    edit(
        "Pleated the paper liner, piped the pink frosting in a continuous coil and wound a turquoise stripe around the candle. The flame tips about a real wick"
    )


def wicker(r, h, c="cd873e", bundles=16):
    """Turns of split reed alternate above and below the uprights."""
    profile = [(0.747 * r, 0), (0.861 * r, 0.149 * h), (0.946 * r, 0.599 * h), (r, h)]

    def radius(t):
        return 0.789 + 0.307 * t - 0.094 * t * t

    col = tone(c, 0.65)
    turned(
        O,
        [(w * 0.96, z) for w, z in profile]
        + [(0.953 * r, h), (0.84 * r, 0.179 * h), (0.724 * r, 0.042 * h)],
        col,
        32,
    )
    for j in range(8):
        t = (j + 0.5) / 8
        path = []
        for i in range(bundles * 3):
            a = T * i / (bundles * 3)
            u = r * (radius(t) + 0.021 * cos(bundles * a * 0.5 + j * pi))
            path.append((u * cos(a), u * sin(a), h * t))
        tube(path + [path[0]], h * 0.069, tone(c, rng().uniform(0.914, 1.114)), n=6)
    for x, y in circle(bundles):
        tube(
            [
                (x * radius(t) * r, y * radius(t) * r, h * t)
                for t in (0, 0.24, 0.51, 0.764, 1.0)
            ],
            r * 0.028,
            tone(c, 1.19),
            n=6,
        )
    ring((0, 0, 0.013), r * 0.793, 0.027, board(c), Z, 32, 6)
    ring((0, 0, h), r, 0.042, board(c), Z, 36, 7)


def baguette(p, rot, h, c):
    with at(p, rot, (0.134, 0.121, h)):
        turned(
            O,
            [
                (0.473, 0),
                (0.847, 0.053),
                (0.982, 0.162),
                (1.013, 0.461),
                (0.975, 0.773),
                (0.902, 0.891),
                (0.696, 0.951),
                (0.353, 0.992),
                (0.114, 1),
            ],
            c,
            16,
            lambda a, r, z, i: (
                r * cos(a) + 0.211 * sin(3 * z),
                r * sin(a) - 0.093 * z,
                z,
            ),
            lambda a, r, z, i: mix(
                "ffd288", c, 0.501 + 0.27 * cos(z * 7) + 0.174 * sin(6 * a)
            ),
        )
    with at(p, rot):
        for j in range(4):
            z = (0.418 + 0.131 * j) * h
            with at((0.027 + 0.001 * j, -0.12, z), (0.098, -0.462, 0)):
                ell(O, (0.113, 0.024, 0.041), tone(c, 0.83), n=10, m=5)
                ell((0.006, -0.009, 0.01), (0.106, 0.021, 0.026), "ffe0a4", n=10, m=5)
                tube(
                    [
                        (-0.086, -0.022, -0.017),
                        (-0.049, -0.039, -0.027),
                        (0.055, -0.033, -0.023),
                        (0.094, -0.012, -0.013),
                    ],
                    0.009,
                    ginger,
                    n=5,
                )


def loaves():
    with at((0, 0, 0.014), scale=(1, 0.784, 1)):
        wicker(0.627, 0.521)
        ell((0, 0, 0.084), (0.477, 0.454, 0.079), "Ff4cf9a", n=20, m=6, q=0.648)

        # Drop the corners of the linen into the weave.
        def cloth(a, r, z, k):
            return (
                r * cos(a),
                r * sin(a),
                z - 0.143 * (max(0, sin(a * 3 - 0.222)) ** 6 if k == 0 else 0),
            )

        turned(
            O,
            [
                (0.674, 0.494),
                (0.667, 0.559),
                (0.622, 0.586),
                (0.583, 0.554),
                (0.551, 0.419),
            ],
            "Fbf333b",
            32,
            cloth,
            cap=False,
        )
    for j, (x, y, a, b, h) in enumerate(
        [
            (-0.327, 0.11, -0.126, -0.308, 1.388),
            (-0.099, 0.156, -0.163, -0.142, 1.247),
            (0.162, 0.194, -0.132, 0.11, 1.471),
            (0.399, 0.153, -0.088, 0.367, 1.251),
            (-0.382, -0.143, 0.221, -0.145, 1.139),
            (0.038, -0.02, 0.141, 0.082, 1.072),
        ]
    ):
        baguette(
            (x, y, 0.106), (a, b, 0.317 * x), h, ["b96a2f", "d88538", "c87a2e"][j % 3]
        )
    for x, z, q in [(0.3, 0.548, -0.171), (-0.157, 0.594, 0.242)]:
        with at((x, -0.226, z), (0.441, q, q)):
            ell(O, (0.224, 0.177, 0.216), "dc9037", n=14)
            for a in (-0.082, 0, 0.081):
                ell(
                    (a, -0.106, 0.123),
                    (0.021, 0.079, 0.081),
                    "ffe3aa",
                    (0.668, 0.026, 0.17),
                    n=9,
                    m=4,
                )
    edit(
        "Wove a low oval pannier and draped a dipped red cloth under six scored baguettes and two split rolls. Differing bake colors and lengths distinguish the loaves"
    )


def bun(x, y, z, r, layer, levels=6):
    with at((x, y, z)):
        prof = (
            [
                (0.793 * r, 0),
                (0.946 * r, 0.016),
                (r, 0.057),
                (0.995 * r, 0.122),
                (0.937 * r, 0.154),
                (0.731 * r, 0.166),
            ]
            if layer == 0
            else [
                (0.755 * r, 0),
                (0.969 * r, 0.015),
                (r, 0.064),
                (0.967 * r, 0.157),
                (0.853 * r, 0.244),
                (0.616 * r, 0.309),
                (0.359 * r, 0.339),
                (0.156 * r, 0.346),
            ]
        )
        first = len(hull().f)
        turned(
            O,
            prof,
            malt,
            32,
            lambda a, u, v, k: (
                cos(a) * (u + 0.005 * cos(a * 5)),
                sin(a) * (u + 0.005 * cos(a * 5)),
                v,
            ),
            lambda a, u, v, k: mix(
                "efba71",
                "b9591d",
                0.09 + 0.55 * min(1.0, v / 0.215) + 0.073 * cos(6 * a + v * 13),
            ),
        )
        if layer:
            on_top = probe(first=first)
            for j in range(39):
                a = 2.39996 * j
                d = 0.466 * sqrt((j + 0.5) / 39)
                pos, n = on_top((d * cos(a), d * sin(a), 0.6), (0, 0, -1))
                if pos:
                    with at(pos, aim(n)):
                        ell(
                            (0, 0, 0.004),
                            (0.013, 0.032, 0.009),
                            vanilla,
                            (0, 0, 1.628 * j),
                            n=6,
                            m=4,
                        )


def tomato(p, r):
    with at(p):
        cyl(O, r, 0.08, gloss("e43a2e"), b=0.009, n=18)
        cyl((0, 0, 0.04), 0.861 * r, 0.004, "f87541", n=16)
        for j in range(4):
            with at(rot=(0, 0, T * j / 4)):
                ell((0.534 * r, 0, 0.041), (0.207 * r, 0.303 * r, 0.006), red, n=8, m=4)


def snack():
    bun(0, 0, 0, 0.57, 0)
    for j in range(2):

        def frill(a, r, z, i):
            rad = r * (1 + 0.067 * sin(11 * a + 1.7 * j) + 0.026 * cos(19 * a))
            return (
                rad * cos(a),
                rad * sin(a),
                z + 0.031 * sin(8 * a + j) + 0.014 * cos(17 * a + j),
            )

        turned(
            (0, 0, 0.195 + j * 0.038),
            [
                (0.334, -0.043),
                (0.586, -0.026),
                (0.649, 0.023),
                (0.627, 0.042),
                (0.472, 0.027),
                (0.318, 0.036),
            ],
            "8eb232" if j else "50993e",
            64,
            frill,
        )
    # Steak has a ridged, irregular charred edge.
    turned(
        (0.022, 0.002, 0.237),
        [
            (0.493, 0),
            (0.554, 0.01),
            (0.582, 0.063),
            (0.587, 0.117),
            (0.561, 0.157),
            (0.48, 0.184),
        ],
        "82412a",
        44,
        lambda a, r, z, k: (
            r * cos(a) + 0.009 * cos(15 * a),
            r * sin(a) + 0.011 * sin(17 * a),
            z + 0.009 * cos(11 * a),
        ),
        lambda a, r, z, k: mix(
            "532724", "934830", 0.24 + 0.37 * (k % 2) + 0.22 * cos(9 * a)
        ),
    )
    with at((0, 0, 0.434), rot=(0, 0, 0.304)):
        rings = []
        for w, z in [
            (0.953, -0.028),
            (0.998, -0.011),
            (1.007, 0.013),
            (0.996, 0.031),
            (0.891, 0.036),
        ]:
            rings.append(
                [
                    (x, y, z - 0.142 * min(1, max(0, (hypot(x, y) - 0.504) * 6.1)) ** 2)
                    for x, y in rim(w, w, 0.041, 4)
                ]
            )
        skin(rings, "Jffb813")
    for j in range(5):
        a = T * j / 5 - 0.48
        tomato((0.334 * cos(a), 0.334 * sin(a), 0.493 + 0.007 * (j % 3)), 0.254)
    for j in range(3):
        a = T * j / 3
        for u in range(2):
            ring(
                (0.272 * cos(a), 0.272 * sin(a), 0.56 + 0.013 * j),
                0.29 - 0.044 * u,
                0.022,
                "de9bad" if u else "9e4675",
                Z,
                18,
                6,
            )
    bun(0.029, 0.012, 0.591, 0.594, 1)
    with at((0.049, 0, 0.834), (0.046, -0.104, 0)):
        cyl((0, 0, 0.224), 0.017, 0.581, board(honey), n=8)
        ell((0, 0, 0.529), 0.032, cream, n=8)
        poly(
            [(0, 0.483), (0.347, 0.471), (0.266, 0.369), (0.358, 0.274), (0, 0.273)],
            0,
            0.017,
            "Fdc3926",
            F,
        )
        for j in range(3):
            box(
                (0.085, -0.012, 0.325 + 0.047 * j),
                (0.119 - 0.024 * (j % 2), 0.006, 0.028),
                vanilla,
                0.003,
            )
    edit(
        "Built a toasted sesame crown, wrinkled lettuce leaves and tomato slices around a rough-edged patty. Cheddar folds over four corners beneath a small diner pennant"
    )


def pancakes():
    dessert_plate(0.74)
    for k in range(8):
        a = k * 2.4
        x = 0.052 * cos(a)
        y = 0.044 * sin(a)
        if k == 7:
            x, y = 0.01, 0.009
        with at((x, y, 0.09 + 0.109 * k), (0.017 * sin(a), 0.012 * cos(a), a)):
            prof = [
                (0.421, 0),
                (0.477, 0.007),
                (0.514, 0.039),
                (0.514, 0.076),
                (0.476, 0.104),
                (0.346, 0.115),
            ]
            turned(
                O,
                prof,
                ginger,
                32,
                lambda a, r, z, k: (
                    r * cos(a) + 0.017 * sin(4 * a),
                    r * sin(a) + 0.01 * cos(7 * a),
                    z + 0.003 * sin(5 * a),
                ),
                lambda a, r, z, k: [
                    "b97438",
                    "d88f4f",
                    "f2bf72",
                    "f3ca7e",
                    "d48635",
                    "be6223",
                ][k],
            )
            if k == 7:
                sauce((0, 0, 0.111), 0.541, 0.41, "a3461d", n=80)
                for j in range(2):
                    box(
                        (j * 0.148 - 0.099, 0.036 - 0.091 * j, 0.203 - 0.013 * j),
                        (0.236, 0.192, 0.071),
                        "ffe680",
                        0.023,
                        (0, 0.039, 0.425 - j * 0.841),
                        k=2,
                    )
    for k in range(4):
        with at(
            (
                0.567 * cos(4.129 + 0.213 * k),
                0.567 * sin(4.129 + 0.213 * k),
                0.153 + 0.041 * (k == 1),
            ),
            scale=0.068,
        ):
            ell(O, 1, gloss("43416d"), n=10, m=6)
            cyl((0, 0, 0.937), 0.339, 0.132, "5b569a", n=8)
    edit(
        "Toasted the tops and left the centres pale on eight imperfect pancakes. Added a continuous sheet of maple syrup, softened butter and blueberries on a ringed plate"
    )


def noodles():
    celadon = "Jfff2d7"
    blueware = "J25567e"
    # A pair of alternating scallops printed around a straight portion of the bowl.
    turned(
        O,
        [
            (0.288, 0),
            (0.339, 0.019),
            (0.34, 0.096),
            (0.304, 0.11),
            (0.438, 0.202),
            (0.527, 0.312),
            (0.592, 0.44),
            (0.648, 0.662),
            (0.683, 0.709),
            (0.684, 0.741),
            (0.672, 0.753),
            (0.639, 0.737),
            (0.605, 0.655),
            (0.526, 0.457),
            (0.439, 0.342),
        ],
        celadon,
        56,
    )
    for z, r, w in [
        (0.045, 0.339, 0.018),
        (0.3, 0.518, 0.012),
        (0.35, 0.546, 0.024),
        (0.661, 0.646, 0.011),
        (0.726, 0.68, 0.015),
    ]:
        ring((0, 0, z), r, w, blueware, n=52, k=6)

    def doton(a, z):
        r = 0.592 + (z - 0.44) * (0.056 / 0.222)
        return (r * cos(a), r * sin(a), z)

    for k in range(13):
        a = T * (k + 0.12) / 13
        for l, r in enumerate([0.144, 0.102, 0.06]):
            path = []
            for j in range(12):
                phi = P * j / 11
                z = 0.447 + r * sin(phi)
                path.append(doton(a + r * cos(phi) / 0.598, z))
            tube(path, 0.012, blueware, n=5)
        ell(
            doton(a + 0.237, 0.593),
            (0.008, 0.02, 0.024),
            blueware,
            rot=(0, -0.25, a + 0.237),
            n=7,
            m=4,
        )
    cyl((0, 0, 0.614), 0.61, 0.095, gloss("bc5921"), b=0.016, n=42)
    for j in range(5):
        a0 = 0.54 * j
        pts = []
        for k in range(83):
            a = k * T / 39 + a0
            r = 0.332 + 0.053 * sin(a * 7 + j * 0.99) + 0.11 * cos(a * 2 + j * 2.843)
            pts.append(
                (
                    r * cos(a) + 0.043,
                    r * 0.95 * sin(a),
                    0.664 + 0.011 * j + 0.02 * cos(a * 5.5 + j),
                )
            )
        tube(pts, 0.022, cheddar, n=7)
    for x, y, z, angle in [
        (-0.287, -0.061, 0.765, 0.231),
        (-0.095, 0.172, 0.746, -0.687),
    ]:
        with at((x, y, z), (0.362, 0.087, angle)):
            ell(O, (0.148, 0.205, 0.094), pith, n=18, m=10)
            ell((0, -0.037, 0.079), (0.092, 0.102, 0.036), gloss("ff9811"), n=18, m=8)
    for j in range(3):
        with at(
            (0.082 + j * 0.144, -0.339 + j * 0.089, 0.746 + 0.004 * j),
            (0.345, -0.354, 0.36),
        ):
            turned(
                O,
                [(0.071, -0.039), (0.094, -0.031), (0.095, 0.015), (0.083, 0.021)],
                ivory,
                32,
                lambda a, r, z, k: (
                    (r + 0.007 * cos(11 * a)) * cos(a),
                    (r + 0.007 * cos(11 * a)) * sin(a),
                    z,
                ),
            )
            tube(
                [
                    (
                        (0.012 + 0.0009 * k) * cos(k * 0.34),
                        (0.012 + 0.0009 * k) * sin(k * 0.34),
                        0.021,
                    )
                    for k in range(46)
                ],
                0.009,
                rose,
                n=6,
            )
    for j in range(14):
        phi = j * 0.184 + 0.44
        r = 0.435 + 0.096 * sin(j * 1.712)
        with at(
            (r * cos(phi), r * sin(phi), 0.673 + 0.016 * sin(j * 0.64) ** 2),
            (0.34 * cos(j), 0.32 * sin(j * 0.832), phi),
            (1, 1.33, 1),
        ):
            lathe(
                O,
                [(0.037, -0.034), (0.042, 0.026), (0.025, 0.026), (0.025, -0.034)],
                leaf,
                n=8,
                closed=True,
            )
    for s in sides:
        start = (0.127 + s * 0.064, 0.061, 0.588)
        tip = (0.492 + s * 0.11, 0.151 + 0.046 * s, 1.574)
        v = V(tip) - V(start)
        stick(start, tip, 0.014, board(oak), 0.023, 10)
        stick(V(start) + v * 0.653, tip, 0.022, gloss(wine), 0.024, 10)
        for t in [0.727, 0.765, 0.97]:
            stick(
                V(start) + v * t, V(start) + v * (t + 0.016), 0.0245, gilt, 0.0245, 10
            )
    edit(
        "Turned a footed bowl in cream and cobalt with an arc border. Staggered the chopsticks among loops of noodles, two egg halves, sliced scallion and pink fishcake spirals"
    )


def fountain():
    lacquer = gloss("a9272a")
    ganache = gloss("743424")
    for x, y in circle(4):
        cyl((x * 0.36, y * 0.36, 0.041), 0.069, 0.082, rubber)
    turned(
        O,
        [
            (0.373, 0.049),
            (0.458, 0.067),
            (0.49, 0.114),
            (0.488, 0.162),
            (0.46, 0.174),
            (0.437, 0.238),
            (0.437, 0.293),
            (0.466, 0.336),
            (0.481, 0.405),
        ],
        lacquer,
        42,
    )
    for z, r in [(0.093, 0.479), (0.145, 0.487), (0.332, 0.463)]:
        ring((0, 0, z), r, 0.011, brass, n=42, k=6)
    gauge((0, -0.48, 0.222), 0.099)
    disk((0.207, -0.401, 0.235), 0.032, 0.043, iron, axis=(0.417, -0.91, 0))
    ell((0.219, -0.418, 0.235), 0.025, lamp)
    turned(
        O,
        [
            (0.346, 0.357),
            (0.516, 0.386),
            (0.617, 0.438),
            (0.65, 0.496),
            (0.65, 0.524),
            (0.639, 0.537),
            (0.613, 0.53),
            (0.58, 0.489),
            (0.508, 0.461),
        ],
        brass,
        50,
    )
    turned(
        O,
        [
            (0.541, 0.434),
            (0.621, 0.496),
            (0.58, 0.513),
            (0.532, 0.53),
            (0.445, 0.51),
            (0.328, 0.506),
        ],
        ganache,
        50,
    )
    # Local variation in width and phase follows the same rim down to the pool.
    for j, r0 in enumerate((0.462, 0.332, 0.199)):
        z0 = 0.504 + 0.393 * j
        n = [7, 6, 4][j]

        def flow(a, r, z, k):
            ripple = (
                sin(a * n + j + 0.455 * z * 4)
                + 0.61 * sin(a * 3 - j * 3.2 + z * 2.79)
                + 0.38 * cos(8 * a + z)
            )
            radius = r0 * r + 0.013 * ripple
            return (
                radius * cos(a),
                radius * sin(a),
                z + 0.012 * sin(a * 4 + j + z * 3),
            )

        def mixture(a, r, z, k):
            return mix(
                "57201b",
                "98442c",
                min(
                    0.99,
                    0.45
                    + 0.164 * sin(a * n + j + 0.455 * z * 4)
                    + 0.139 * r
                    - 0.231 * z
                    + 0.084 * cos(2 * a),
                ),
            )

        turned(
            (0, 0, z0),
            [
                (1.047, -0.037),
                (1.111, 0.034),
                (0.991, 0.056),
                (0.92, 0.121),
                (0.917, 0.25),
                (0.946, 0.317),
                (0.989, 0.338),
                (0.959, 0.378),
                (0.85, 0.398),
                (0.698, 0.402),
                (0.593, 0.399),
                (0.365, 0.394),
            ],
            ganache,
            54,
            flow,
            mixture,
        )
        for k in range(n):
            a = (T * k + 1.56 - j) / n
            path = [
                flow(a - 0.86 * z / n, r, z, i)
                for i, (r, z) in enumerate(
                    [
                        (1.005, 0.026),
                        (0.957, 0.051),
                        (0.927, 0.097),
                        (0.92, 0.192),
                        (0.948, 0.289),
                        (0.972, 0.353),
                        (0.91, 0.372),
                    ]
                )
            ]
            with at((0, 0, z0)):
                tube(
                    path, [0.047, 0.032, 0.023, 0.016, 0.022, 0.031, 0.016], ganache, 8
                )
    turned(
        (0, 0, 1.644),
        [
            (0.144, 0),
            (0.159, 0.055),
            (0.125, 0.094),
            (0.081, 0.124),
            (0.052, 0.153),
            (0.018, 0.162),
        ],
        ganache,
        28,
    )
    edit(
        "Formed three continuous curtains of tempered chocolate. Rippled each spillway into the next pool and seated the copper tray on a stepped enamel warmer with a thermometer"
    )


def gingham(w, h, n, m, c=cherry, round_lid=False, wave=None):
    def xyznap(x, y):
        if wave:
            return wave(x, y)
        if round_lid:
            return (
                x * sqrt(1 - 1.94 * (y / h) ** 2),
                y * sqrt(1 - 1.94 * (x / w) ** 2),
                0.0,
            )
        return (x, y, 0.0)

    for j in range(m):
        for i in range(n):
            sw = (ivory, mix(c, ivory, 0.494), c)[(i % 2) + (j % 2)]
            pts = [
                xyznap(w * ((i + u) / n - 0.5), h * ((j + v) / m - 0.5))
                for u, v in [(0, 0), (1, 0), (1, 1), (0, 1)]
            ]
            mesh(pts, [(0, 1, 2, 3)], "F" + sw)


def preserves():
    colours = [("ae173c", cherry), ("ed8018", orange), ("512459", indigo)]
    farm_box(1.468, 1.045, 0.329, "bf8254", count=2)
    for j, x in enumerate(row(3, 0.417)):
        c, cap = colours[j]
        for s in sides:
            with at(
                (x, 0.208 * s, 0.062),
                rot=(0, 0, (pi if s > 0 else 0) + 0.043 * sin(j * 5 + s)),
            ):
                profile = [
                    (0.127, 0.008),
                    (0.174, 0.018),
                    (0.185, 0.049),
                    (0.185, 0.462),
                    (0.17, 0.495),
                    (0.146, 0.514),
                    (0.143, 0.555),
                ]
                turned(
                    O,
                    profile,
                    gloss(c),
                    24,
                    shade=lambda a, r, z, i: mix(
                        c,
                        "290d25",
                        0.088 + 0.24 * (1 - z * 1.7) + 0.063 * sin(a * 7 + 0.81 * i),
                    ),
                )
                turned(
                    O,
                    [
                        (0.14, 0),
                        (0.172, 0.007),
                        (0.192, 0.033),
                        (0.191, 0.469),
                        (0.174, 0.502),
                        (0.149, 0.524),
                        (0.147, 0.569),
                    ],
                    "Tc9f4ff",
                    24,
                )
                for r, z in [(0.179, 0.02), (0.183, 0.469), (0.155, 0.524)]:
                    ring((0, 0, z), r, 0.009, "Tddfbff", n=20, k=5)
                turned(
                    O,
                    [
                        (0.159, 0.515),
                        (0.178, 0.529),
                        (0.179, 0.565),
                        (0.169, 0.58),
                        (0.158, 0.581),
                    ],
                    gloss(cap),
                    24,
                )
                ring((0, 0, 0.536), 0.176, 0.006, gilt, n=24, k=5)
                with at((0, 0, 0.582)):
                    gingham(0.311, 0.311, 7, 7, cap, True)
                # Labels follow the outer jar. Keep the illustration legible from the back.
                with at((0, -0.186, 0.349)):
                    ell(O, (0.134, 0.026, 0.101), vanilla, n=18, m=8, q=0.785)
                    if j == 0:
                        for sign in sides:
                            x0 = 0.036 * sign
                            ell((x0, -0.024, -0.016), (0.035, 0.011, 0.037), red, n=12)
                            curl(
                                [
                                    (x0, -0.025, 0.01),
                                    (x0 * 0.91, -0.03, 0.054),
                                    (0.012, -0.024, 0.064),
                                ],
                                0.005,
                                pine,
                                6,
                                5,
                            )
                    elif j == 1:
                        disk((0, -0.024, -0.004), 0.061, 0.014, orange, n=12)
                        disk((0, -0.034, -0.004), 0.049, 0.007, lemon, n=12)
                        for a, b in circle(6):
                            stick(
                                (0, -0.038, -0.004),
                                (a * 0.05, -0.038, b * 0.05 - 0.004),
                                0.004,
                                ivory,
                                n=5,
                            )
                    else:
                        for a, b in [(-0.035, 0.014), (0.035, 0.014), (0, -0.029)]:
                            ell(
                                (a, -0.026, b),
                                (0.034, 0.012, 0.034),
                                "55578c",
                                n=9,
                                m=5,
                            )
                            star((a, -0.037, b), 0.015, ink, 0.004)
                    lobe(
                        (0.015, -0.025, 0.048),
                        (0.047, 0.061, 0.043),
                        leaf,
                        rot=(1.49, -0.01, -0.079),
                        curve=0.04,
                    )
        for s in sides:
            with at((x, s * 0.514, 0.167), rot=(0, 0, P if s > 0 else 0)):
                flat_panel(O, 0.231, 0.079, 0.013, 0.013, ivory)
                for k in range(3):
                    ell(
                        ((k - 1) * 0.059, -0.005, 0), (0.018, 0.006, 0.019), c, n=9, m=4
                    )
    edit(
        "Built separate glass and jam surfaces with rounded shoulders and rolled lid seams. Used woven checks and cherry, orange and blueberry labels on both sides of a braced timber case"
    )


def pizza():
    box_h = 0.134
    n = 9
    tomato_paper = "c9382e"
    basil = "277561"
    flour = "ffe3ab"

    # Opposed lugs and glue folds along the corners.
    def carton_shell(k):
        box((0, 0, 0.009), (1.061, 1.061, 0.018), sand, 0.005)
        for s in sides:
            box((s * 0.518, 0, 0.068), (0.024, 1.018, 0.121), flour, 0.004)
            box((0, s * 0.519, 0.068), (1.059, 0.023, 0.121), flour, 0.004)
            for t in sides:
                box((s * 0.532, 0.417 * t, 0.058), (0.008, 0.177, 0.081), sand, 0.004)
                box(
                    (s * 0.419, 0.535 * t, 0.067),
                    (0.157, 0.009, 0.107),
                    tomato_paper,
                    0.002,
                )
            for m in range(3):
                box(
                    (0.139 * (m - 1), s * 0.531, 0.063),
                    (0.111, 0.006, 0.026),
                    basil,
                    0.002,
                )
                box(
                    (s * 0.531, 0.148 * (m - 1), 0.063),
                    (0.111, 0.006, 0.024),
                    tomato_paper,
                    0.002,
                    (0, 0, P / 2),
                )

    for j in range(n + 1):
        with at(
            (0.058 * sin(j * 0.92), 0.051 * cos(j * 2.48), j * box_h),
            (0, 0, 0.176 * sin(j * 2.371) if j < n else 0),
        ):
            carton_shell(j)
            shade = tomato_paper if j % 3 else basil
            if j < n:
                box((0, 0, 0.124), (1.085, 1.087, 0.02), shade, 0.004)
                box((0, -0.543, 0.108), (0.201, 0.012, 0.044), shade, 0.006)
                continue
            box((0, 0.5244, 0.1277), (0.962, 0.021, 0.0095), shade, 0.003)
            note(clearance=["Lid"])
            with part("Lid", (0, 0.536, 0.137)), at(
                (0, 0.536, 0.137), rot=(-1.70, 0, 0)
            ):
                box((0, -0.533, 0.012), (1.073, 1.075, 0.023), shade, 0.006)
                box((0, -0.537, 0.001), (1.035, 1.034, 0.011), flour, 0.003)
                for s in sides:
                    box((s * 0.53, -0.535, 0.043), (0.019, 1.032, 0.062), shade, 0.005)
                for k in range(13):
                    for s in sides:
                        box(
                            (s * 0.451, 0.073 * k - 0.978, -0.006),
                            (0.066, 0.07, 0.012),
                            shade if k % 2 else ivory,
                            0.001,
                        )
                with at((0, -0.52, 0.025), rot=(0, 0, pi)):
                    ring(O, 0.327, 0.017, ivory, n=34, k=6)
                    poly(
                        [(-0.166, 0.169), (0.167, 0.169), (0.019, -0.239)],
                        0,
                        0.009,
                        cheddar,
                    )
                    curl(
                        [
                            (-0.169, 0.159, 0.003),
                            (-0.116, 0.213, 0.003),
                            (0.087, 0.218, 0.003),
                            (0.169, 0.159, 0.003),
                        ],
                        0.034,
                        honey,
                        12,
                    )
                    for x0, y0 in [(-0.078, 0.11), (0.074, 0.089), (0.018, -0.034)]:
                        cyl((x0, y0, 0.006), 0.043, 0.009, tomato_paper, n=10)
                with at((0, -0.52, -0.011), rot=(pi, 0, 0)):
                    ring(O, 0.317, 0.021, shade, n=34, k=6)
                    for off, a in [(-0.115, 0.284), (0.12, -0.255)]:
                        ell(
                            (off, -0.042, 0),
                            (0.123, 0.149, 0.015),
                            tomato_paper,
                            (0, 0, a),
                            n=14,
                            m=6,
                        )
                        lobe(
                            (off, 0.077, 0.009),
                            (0.129, 0.193, 0.15),
                            basil,
                            (0.097, 0.021, off * 10),
                        )
                    lobe(
                        (-0.062, 0.073, 0.003),
                        (0.108, 0.191, 0.108),
                        leaf,
                        (-0.059, 0.201, 0.128),
                    )
            # The top carton stays square to the hinge axis.
            motion("Lid", "x", [-14, 94])

            def bake(a, r, z, k):
                s = r * (1 + 0.014 * sin(7 * a) + 0.022 * sin(4 * a))
                return s * cos(a), s * sin(a), z + 0.006 * cos(7 * a)

            turned(
                O,
                [
                    (0.411, 0.015),
                    (0.45, 0.028),
                    (0.472, 0.062),
                    (0.46, 0.091),
                    (0.441, 0.106),
                    (0.403, 0.098),
                    (0.357, 0.064),
                ],
                malt,
                48,
                bake,
                lambda a, r, z, k: mix(
                    "ac4b19",
                    "ffd690",
                    min(0.99, 0.61 + 0.241 * sin(9 * a + k) + 0.121 * sin(4 * a)),
                ),
            )
            turned(
                O,
                [(0.404, 0.06), (0.417, 0.091), (0.406, 0.097), (0.365, 0.099)],
                gloss(red),
                48,
                bake,
            )
            turned(
                O,
                [(0.397, 0.083), (0.387, 0.098), (0.379, 0.104), (0.327, 0.109)],
                gloss(cheddar),
                48,
                bake,
            )
            for j in range(9):
                x, y = 0.29 * cos(j * T / 9), 0.29 * sin(j * T / 9)
                cyl((x, y, 0.111), 0.067, 0.016, "Jbe3b23", b=0.004, n=14)
                a = (j + 0.433) * T / 9
                x, y = 0.236 * cos(a), 0.236 * sin(a)
                ring((x, y, 0.112), 0.024, 0.009, "45433e", n=10, k=5)
            for j in range(4):
                a = 0.93 + j * T / 4
                cyl(
                    (0.109 * cos(a), 0.109 * sin(a), 0.11),
                    0.064,
                    0.014,
                    "Jc63f26",
                    n=12,
                )
                lobe(
                    (0, 0, 0.109),
                    (0.071, 0.101, 0.05),
                    leaf,
                    (0.056, 0, a + 0.626),
                    curve=0.098,
                    fold=0.06,
                )
    edit(
        "Folded and staggered ten striped cartons. The hinged lid on the top box reveals a tomato seal and a fire-blistered pizza with individual olives, basil and pepperoni"
    )


def picnic():
    leather = "783f29"
    with at((0, 0, 0.014), scale=(1.26, 0.864, 1)):
        wicker(0.531, 0.573, "b0632c", 20)
        turned(
            (0, 0, 0.589),
            [(0.501, -0.029), (0.53, -0.022), (0.532, 0.024), (0.522, 0.04)],
            board("e6ab60"),
            n=36,
        )
    # A bent ash handle, with brass hinge pins fastened to the rim.
    for s in sides:
        with at((0.667 * s, 0, 0.504)):
            cyl(O, 0.081, 0.083, leather, X, n=16)
            disk((s * 0.049, 0, 0), 0.043, 0.043, brass, X)
            bolt((s * 0.074, 0, 0), 0.021, X, gilt)
    with part("Bail", (0, 0, 0.504)):
        pts = []
        for i in range(27):
            a = P * i / 26
            pts.append((0.675 * cos(a), 0, 0.484 + 0.804 * (max(0, sin(a)) ** 0.767)))
        strip(pts, 0.067, 0.043, board(wood), Y)
        tube(pts[10:17], 0.051, leather, 10)
        for i in [10, 16]:
            disk(pts[i], 0.056, 0.017, brass, (V(pts[i + 1]) - V(pts[i - 1])))
    motion("Bail", "x", [-15, 12])
    for x in [-0.287, 0.287]:
        for s in sides:
            with at((x, 0, 0), scale=(1, s, 1)):
                strip(
                    [
                        (0, 0.362, 0.128),
                        (0, 0.405, 0.278),
                        (0, 0.44, 0.465),
                        (0, 0.459, 0.584),
                        (0, 0.424, 0.642),
                        (0, 0.248, 0.644),
                        (0, 0.024, 0.644),
                        (0, -0.011, 0.644),
                    ],
                    0.093,
                    0.022,
                    leather,
                )
                gasket((0, 0.453, 0.455), 0.122, 0.119, 0.02, 0.011, brass)
                for k in range(3):
                    ell(
                        (0, 0.439 - 0.007 * k, 0.401 - 0.036 * k),
                        (0.011, 0.006, 0.011),
                        brass,
                        n=6,
                        m=4,
                    )
    with at((-0.117, -0.076, 0.627), (0, 0, -0.147)):
        box((0, 0, 0.022), (0.455, 0.401, 0.047), "Fdb7760", 0.016)
        box((0.03, 0.043, 0.056), (0.373, 0.298, 0.039), "Fefbe9e", 0.012)
        with at((0.03, 0.043, 0.076)):
            gingham(0.369, 0.298, 9, 7)
    with at((0.271, 0.087, 0.653)):
        turned(
            O,
            [
                (0.112, 0),
                (0.128, 0.018),
                (0.129, 0.309),
                (0.121, 0.341),
                (0.104, 0.355),
            ],
            gloss(teal),
            22,
        )
        for z in (0.034, 0.306):
            ring((0, 0, z), 0.125, 0.009, chrome, k=6)
        lathe(
            (0, 0, 0.346),
            [(0.105, 0), (0.116, 0.019), (0.117, 0.107), (0.104, 0.119)],
            steel,
            22,
        )
        arc((0.114, 0, 0.405), 0.041, 0.012, gun, -pi / 2, pi / 2, F)
        for z in (0.14, 0.161, 0.193):
            ring((0, 0, z), 0.129, 0.006, ivory, n=23, k=5)
    edit(
        "Wove the hamper in an ellipse, wrapped a grip around the ash bow and joined the pins to the rim. The folded picnic cloth shares a strapped lid with a vacuum flask and cup"
    )


def tart():
    dessert_plate(0.738)

    def pastry(a, r, z, k):
        r += 0.015 * cos(26 * a)
        return r * cos(a), r * sin(a), z

    turned(
        O,
        [
            (0.492, 0.086),
            (0.541, 0.117),
            (0.615, 0.227),
            (0.62, 0.266),
            (0.601, 0.283),
            (0.552, 0.278),
            (0.504, 0.209),
        ],
        malt,
        78,
        pastry,
        lambda a, r, z, k: mix(
            "c56a24",
            "ffd686",
            max(0.02, min(0.99, 0.52 + 0.35 * cos(a * 26) + 0.123 * cos(7 * a))),
        ),
    )
    turned(
        O,
        [(0.534, 0.219), (0.569, 0.267), (0.55, 0.301), (0.442, 0.309), (0.225, 0.369)],
        gloss(vanilla),
        32,
    )
    for j in range(11):
        a = T * j / 11 + 0.074
        with at(rot=(0, 0, a)):
            berry(
                (0.392, 0, 0.276), 0.11, (0.049, 0.389 + 0.061 * cos(j * 4), 0.311 * j)
            )
            # A dollop beside each strawberry.
            with at(rot=(0, 0, P / 11)):
                turned(
                    (0.51, 0, 0.278),
                    [
                        (0.042, 0),
                        (0.067, 0.032),
                        (0.068, 0.066),
                        (0.052, 0.101),
                        (0.012, 0.139),
                    ],
                    sugar,
                    18,
                    lambda a, r, z, j: (
                        (r * (1 + 0.20 * cos(a * 6 - j * 1.546))) * cos(a) + 0.012 * j,
                        r * (1 + 0.20 * cos(a * 6 - j * 1.546)) * sin(a),
                        z,
                    ),
                )
    for j in range(6):
        a = T * j / 6 - 0.323
        r = 0.217
        with at((r * cos(a), r * sin(a), 0.317), rot=(0, 0, a)):
            berry(O, 0.107, (-0.09, -0.022, a))
    piped_cream((0, 0, 0.351), 0.136, 0.19)
    berry((0, 0, 0.496), 0.102, (0.081, -0.121, -0.059))
    for angle in [1.598, 2.311, 0.689]:
        lobe(
            (0, 0, 0.501),
            (0.106, 0.251, 0.215),
            leaf,
            (0.194, 0.104, angle),
            fold=0.071,
            curve=0.082,
        )
    edit(
        "Pressed the crust into a fluted tin profile and toasted the ridges. Arranged strawberries over custard in two concentric fans with twisted cream peaks and mint"
    )


def candy():
    blue_foil = "317487"
    turned(
        O,
        [
            (0.326, 0),
            (0.373, 0.021),
            (0.372, 0.068),
            (0.349, 0.087),
            (0.35, 0.117),
            (0.428, 0.349),
            (0.453, 0.366),
            (0.451, 0.393),
            (0.424, 0.409),
        ],
        gloss(blue_foil),
        36,
    )
    ring((0, 0, 0.062), 0.371, 0.009, gilt, n=36, k=5)
    ring((0, 0, 0.386), 0.449, 0.011, gilt, n=36, k=5)
    for k in range(16):
        with at(rot=(0, 0, T * k / 16)):
            with at((0, -0.386, 0.219), (0.307, 0, 0)):
                poly(
                    [(0, 0.118), (0.071, 0.0), (0, -0.118), (-0.071, 0.0)],
                    0.001,
                    0.012,
                    ivory if k % 2 else "ff867b",
                    F,
                )
    for j, c in enumerate(["fa84ac", "87dfeb", "c59ce1"]):
        s = j - 1
        high = 0.184 if not s else 0
        with at((s * 0.214, 0, 0.392), rot=(s * 0.084, s * 0.386, 0)):
            disk(O, 0.073, 0.034, brass, Z)
            stick(O, (0, 0, 0.779 + high), 0.023, white, 0.044, 12)
            tube(
                [
                    (
                        (0.023 + 0.000379 * k) * cos(0.665 * k),
                        (0.023 + 0.000379 * k) * sin(0.665 * k),
                        0.0096 * k,
                    )
                    for k in range(66 + (18 if not s else 0))
                ],
                0.01,
                cherry,
                n=6,
            )
            # Floss catches around the cone in staggered spirals.
            profile = [
                (0.029, -0.404),
                (0.099, -0.385),
                (0.205, -0.293),
                (0.294, -0.152),
                (0.348, 0.044),
                (0.353, 0.193),
                (0.31, 0.33),
                (0.226, 0.449),
                (0.101, 0.512),
                (0.033, 0.522),
            ]
            with at((0, 0, 0.879 + high)):
                turned(
                    O,
                    profile,
                    c,
                    28,
                    lambda a, r, z, i: (
                        0.78 * r * cos(a),
                        0.78 * r * sin(a),
                        0.91 * z + 0.027 * (r / 0.352) * cos(a * 4 + z * 9),
                    ),
                )
                for k in range(25):
                    t = k / 24
                    a = 2.402 * k + j
                    r = 0.227 * sin(pi * t) ** 0.847
                    d = 0.141 + 0.047 * sin(t * pi)
                    z = t * 0.718 - 0.288
                    p = (r * cos(a), r * sin(a), z)
                    first = len(hull().c)
                    ell(
                        p,
                        (d * 0.879, d * 1.19, d),
                        mix(c, white, 0.349),
                        (0, 0.081, a),
                        n=11,
                        m=7,
                        q=0.955,
                    )
                    grade(
                        first,
                        lambda v: mix(
                            c, white, 0.18 + 0.43 * min(1, max(0.0, v.z - 0.94))
                        ),
                    )
    edit(
        "Set three individually spun colors in brass sockets. Twisted barbershop stripes around the paper sticks and layered rounded tufts with pale tips above a diamond enamel stand"
    )
