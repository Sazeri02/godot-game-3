"""Counterweighted midway rides and the fair's experimental demonstration yard."""

from common12 import *
from crossings12 import pad12, striped_bar, DAMP
from machinery12 import gantry12, ENAMEL, INDIGO
from railstock12 import roof12

CANDY = "de3551"
CREAM = "ffebbc"
PEAR = "93ba3e"
PACIFIC = "148ca5"
MULBERRY = "71375f"
LIME = "bcdb54"
BUBBLE = "ec7692"
SUN = "ffc04a"
VELVET = "7f2841"
AMETHYST = "5d5295"


def kernel12(p, r, k):
    with at(p, rot=(k * 0.413, k * 0.212, k * 1.387), scale=r):
        ell((0, 0, -0.291), (0.532, 0.651, 0.684), "d99a45", n=9, m=6)
        for j in range(4):
            a = T * j / 4 + 0.731
            ell(
                (0.42 * cos(a), 0.431 * sin(a), 0.36 * cos(j * 1.221)),
                (0.657, 0.642, 0.617),
                ["ffedbf", "ffdb79", "fff7d5"][(j + k) % 3],
                n=8,
                m=5,
            )
        ell((0, 0, 0.529), (0.613, 0.674, 0.569), "ffefbe", n=8, m=5)


def fair_wheel12(key, p, r, band=VELVET, trim=SUN):
    with part(key, p), at(p, SIDE, scale=r):
        lathe(
            O,
            [
                (0.676, -0.184),
                (0.941, -0.163),
                (1, -0.124),
                (1, 0.114),
                (0.946, 0.151),
                (0.674, 0.147),
            ],
            ANVIL,
            n=24,
            closed=True,
        )
        lathe(
            O,
            [
                (0.606, -0.177),
                (0.769, -0.184),
                (0.826, -0.116),
                (0.816, 0.141),
                (0.766, 0.186),
                (0.62, 0.184),
            ],
            trim,
            n=20,
            closed=True,
        )
        for u, v in circle(9):
            stick(
                (0.109 * u, 0.109 * v, 0),
                (0.697 * u, 0.697 * v, 0),
                0.083,
                band,
                0.058,
                n=8,
            )
        cyl(O, 0.24, 0.449, band, b=0.031, n=12)
        for s in sides:
            bolt((0, 0, 0.244 * s), 0.142, Z, GILT)
    motion(key, "x")


def cannon12():
    edit(
        "Set the fairground popper on a scalloped two-wheel carriage. Flare the brass muzzle over a bored red barrel, set the trunnions in open bushes and keep a handful of hot kernels seated under the moving Pop marker."
    )
    z = 1.227
    y = 0.044
    for i, s in enumerate(sides):
        x = 0.717 * s
        # Profile of the painted carriage cheek.
        with at((x, 0, 0), SIDE):
            cutout(
                [
                    (-0.919, 0.281),
                    (0.938, 0.019),
                    (1.032, 0.091),
                    (0.933, 0.561),
                    (0.511, 0.766),
                    (0.356, 1.086),
                    (0.157, 0.943),
                    (-0.197, 1.041),
                    (-0.471, 0.751),
                    (-0.839, 0.676),
                ],
                [[(-0.374 + 0.068 * x0, 0.438 + 0.068 * y0) for x0, y0 in circle(14)]],
                0.139,
                PACIFIC,
            )
        bearing12((x, y, z), 0.241, 0.183, INDIGO, X, 0.391)
        for t in sides:
            beam(
                (x, y + t * 0.427, 0.693),
                (x, y + t * 0.108, 1.127),
                0.109,
                PACIFIC,
                0.017,
            )
            bolt((x + s * 0.076, y + t * 0.379, 0.662), 0.034, X, GILT)
        fair_wheel12("Cart" + str(i), (0.941 * s, -0.374, 0.438), 0.438, RED, GILT)
        bearing12((s * 0.72, -0.374, 0.438), 0.103, 0.149, IRON, X, 0.518)
        with reopen("Cart" + str(i)):
            spindle((s * 0.806, -0.374, 0.438), 0.043, 0.251, IRON)
        contact((x, -0.091, 0.612), (0.284, 1.611, 0.619))
    box((0, 0.828, 0.106), (1.474, 0.246, 0.151), INDIGO, 0.028)
    plain_print("POP", DARK_RED, IVORY, SUN, width=272, height=105, h=53, text_w=73)
    tilt = 0.548
    p = (0, y, z)
    with part("Barrel", p), at(p, rot=(tilt, 0, 0)):
        # Closed breech with a dark bore, separate fairground rings and draw chain.
        turned(
            O,
            [
                (0.123, -0.728),
                (0.332, -0.681),
                (0.481, -0.583),
                (0.542, -0.437),
                (0.523, 0.153),
                (0.447, 0.73),
                (0.455, 1.237),
                (0.501, 1.461),
                (0.651, 1.728),
                (0.673, 1.817),
                (0.524, 1.849),
                (0.432, 1.664),
                (0.301, 1.231),
            ],
            CANDY,
            n=28,
        )
        for h, r in [(-0.477, 0.541), (0.163, 0.531), (1.233, 0.476), (1.807, 0.678)]:
            lathe(
                (0, 0, h),
                [
                    (r - 0.052, -0.063),
                    (r + 0.018, -0.051),
                    (r + 0.023, 0.036),
                    (r + 0.016, 0.068),
                    (r - 0.077, 0.065),
                ],
                GILT,
                n=28,
                closed=True,
            )
        for j in range(9):
            a = T * j / 9
            with at(rot=(0, 0, a)):
                star((0, -0.498, 0.511), 0.129, IVORY, 0.071)
        spindle(O, 0.081, 1.716, LEAD)
        for s in sides:
            bolt((s * 0.86, 0, 0), 0.104, X, GILT)
            axis = (s, 0, 0)
            sign_face((s * 0.468, 0, 0.917), 0.464, 0.169, DARK_RED, axis, r=0.03)
        cyl((0, 0, 1.674), 0.426, 0.073, ANVIL, n=22)
        socket("Pop", (0, 0, 1.982))
        kernels = []
        for j in range(7):
            r = 0.301 if j else 0.0
            a = j * T / 6
            q = (r * cos(a), r * sin(a), 1.818 + 0.046 * cos(j * 3.447))
            key = "Popcorn" + str(j)
            with part(key, q):
                kernel12(q, 0.128 + 0.031 * cos(j * 3.271), j)
            kernels.append(key)
        equipment()["burst"] = kernels
        contact(
            (0, 0, 0.559),
            (1.017, 1.017, 2.493),
            "Barrel",
            "cylinder",
            rotate=(tilt, 0, 0),
        )
    motion("Barrel", "x", [-26, 31])
    cycle("Barrel", "swing", 1)
    linked("Cart0", Cart1=1.0)
    cycle("Cart0", "roll", 1, 0, 180 / (P * 0.438))
    checked("Barrel", "Cart0", "Cart1")


def lamp_band12(h, r, count, c=DAY, span=0.067):
    for x, y in circle(count):
        ell((x * r, y * r, h), span, c, n=8, m=5)


def sweep12():
    edit(
        "Set three padded sweeps at different heights so a truck can pass under one, clip another or carry a tall load into the third. Band the pads in circus colours and drive them together from a lit central post."
    )
    turned(
        O,
        [
            (0.783, 0),
            (0.923, 0.046),
            (0.922, 0.161),
            (0.863, 0.243),
            (0.726, 0.347),
            (0.692, 0.557),
        ],
        PACIFIC,
        n=28,
    )
    ring((0, 0, 0.253), 0.861, 0.046, GILT, Z, n=28, k=6)
    lamp_band12(0.131, 0.911, 16, DAY, 0.052)
    cyl((0, 0, 0.563), 0.311, 0.211, LEAD, n=18)
    bearing12((0, 0, 0.547), 0.564, 0.191, INDIGO, Z, 0.612, n=18)
    with part("Sweep", (0, 0, 0.832)):
        turned(
            O,
            [
                (0.416, 0.671),
                (0.536, 0.716),
                (0.633, 0.879),
                (0.606, 2.087),
                (0.512, 2.239),
                (0.229, 2.378),
            ],
            CANDY,
            n=24,
        )
        for h, r in [(0.823, 0.598), (1.676, 0.628), (2.169, 0.581)]:
            ring((0, 0, h), r, 0.051, GILT, Z, n=22, k=7)
        lamp_band12(2.243, 0.493, 11, DAY, 0.071)
        cyl((0, 0, 2.397), 0.174, 0.226, GILT, n=15)
        star((0, 0, 2.731), 0.362, SUN, 0.159)
        for j, (c, h) in enumerate(
            [(PACIFIC, 0.987), (PEAR, 1.508), ("ed773f", 2.092)]
        ):
            a = j * T / 3 + 0.106
            with at(rot=(0, 0, a)):
                spindle((0.761, 0, h), 0.096, 0.626, LEAD)
                spindle((0.798, 0, h), 0.177, 0.282, GILT)
                lathe(
                    (0, 0, h),
                    [
                        (0.194, 0.821),
                        (0.319, 1.024),
                        (0.334, 1.169),
                        (0.319, 3.699),
                        (0.276, 3.871),
                        (0.052, 3.987),
                    ],
                    c,
                    n=18,
                    axis=X,
                )
                for x in row(5, 0.507):
                    lathe(
                        (x + 2.359, 0, h),
                        [
                            (0.304, -0.089),
                            (0.343, -0.082),
                            (0.345, 0.066),
                            (0.297, 0.094),
                        ],
                        IVORY,
                        n=18,
                        axis=X,
                        closed=True,
                    )
                ell(
                    (3.918, 0, h),
                    (0.326, 0.339, 0.348),
                    [MIDNIGHT, "507947", CANDY][j],
                    n=15,
                )
                ring((3.73, 0, h), 0.316, 0.043, GILT, X, n=16, k=6)
                contact((2.506, 0, h), (3.383, 0.628, 0.651), "Sweep", rotate=(0, a, 0))
        contact((0, 0, 1.511), (1.204, 1.204, 1.607), "Sweep", "cylinder")
    motion("Sweep", "y")
    cycle("Sweep", "spin")
    checked("Sweep")
    contact((0, 0, 0.319), (1.749, 1.749, 0.636), "Hull", "cylinder")


def candy_swirl(p, r, axis):
    with face_plate(p, axis):
        disk(O, r, 0.051, IVORY, n=26)
        for k in range(7):
            points = []
            for j in range(14):
                a = k * T / 7 + 0.141 * j
                u = r * (0.044 + j * 0.066)
                points.append(
                    [
                        (u * cos(a), -0.034, u * sin(a)),
                        (0.97 * u * cos(a + 0.396), -0.034, 0.97 * u * sin(a + 0.396)),
                    ]
                )
            surface(points, CANDY, reverse=True, back=CANDY, thickness=0.007)
        disk((0, -0.038, 0), 0.127 * r, 0.046, SUN, n=16)


def mallet12():
    edit(
        "Hang a wrapped candy hammer from a double-bearing yoke. Wind a continuous ribbon down the shaft, stamp a peppermint on each end and light its swing path from the top rail."
    )
    h = 5.421
    gantry12(4.016, h, 3.047, CANDY)
    y = -1.098
    # Trunnion and stationary retainer.
    box((0, -0.388, h), (0.884, 0.847, 0.732), INDIGO, 0.079)
    disk((0, -0.821, h), 0.241, 0.404, LEAD, n=18)
    disk((0, -1.064, h), 0.083, 0.823, GILT, n=18)
    disk((0, -1.479, h), 0.153, 0.081, LEAD, n=18)
    bolt((0, -1.534, h), 0.089, F, GILT)
    for s in sides:
        striped_bar((s * 4.016, -1.409, 0.391), 0.561, 0.19, 0.133, SUN, 4)
        sign_face((s * 1.989, -0.599, h), 2.162, 0.509, CANDY)
        box((s * 2, 0.579, h), (0.879, 0.119, 0.468), CANDY, 0.072)
        star((s * 2, 0.669, h), 0.286, IVORY, 0.079, axis=Y)
    plain_print("BONBON", VELVET, IVORY, GILT[-6:], h=51, width=314, height=91, t=1.493)
    y = -1.231
    with part("Mallet", (0, y, h)):
        bearing12((0, y, h), 0.319, 0.361, INDIGO, Y, 0.289, n=18)
        cyl((0, y, 3.367), 0.131, 3.657, CREAM, n=15)
        cyl((0, y, 5.018), 0.198, 0.214, GILT, n=15)
        cyl((0, y, 1.868), 0.217, 0.433, GILT, n=16)
        path = []
        for j in range(93):
            a = T * j / 16
            path.append((0.123 * cos(a), y + 0.123 * sin(a), 1.958 + j * 0.032))
        tube(path, 0.041, CANDY, n=7)
        z = 1.244
        lathe(
            (0, y, z),
            [
                (0.561, -0.991),
                (0.684, -0.889),
                (0.643, -0.706),
                (0.581, 0),
                (0.643, 0.716),
                (0.684, 0.891),
                (0.561, 0.992),
            ],
            CANDY,
            n=26,
            axis=X,
        )
        for s in sides:
            ring((s * 0.844, y, z), 0.647, 0.077, SUN, X, n=24, k=7)
            candy_swirl((s * 0.992, y, z), 0.559, (s, 0, 0))
        star((0, y - 0.568, z), 0.398, CREAM, 0.132)
        contact((0, y, z), (1.951, 1.217, 1.224), "Mallet")
        contact((0, y, 3.479), (0.284, 0.284, 3.296), "Mallet")
    motion("Mallet", "z", [-37, 37])
    cycle("Mallet", "swing")
    checked("Mallet")


def bumper12():
    edit(
        "Set the pinball plunger on a visible return spring. Stamp the cap with a gold star over lacquered cream rings, recess a run of small lamps and raise the score on the front rim."
    )
    lathe(
        O,
        [
            (1.267, 0),
            (1.344, 0.065),
            (1.317, 0.205),
            (1.191, 0.337),
            (0.899, 0.383),
            (0.333, 0.383),
            (0.333, 0.051),
        ],
        INDIGO,
        n=28,
        closed=True,
    )
    for x, y in circle(10):
        bolt((1.223 * x, 1.223 * y, 0.286), 0.041, (x, y, 1.831), WORN)
    ring((0, 0, 0.185), 1.334, 0.056, GILT, Z, n=28, k=6)
    bearing12((0, 0, 0.335), 0.519, 0.211, LEAD, Z, 0.662)
    with part("Cap", (0, 0, 0.856)):
        turned(
            O,
            [
                (0.739, 0.758),
                (0.988, 0.803),
                (1.11, 0.895),
                (1.183, 1.027),
                (1.152, 1.237),
                (0.983, 1.335),
                (0.665, 1.416),
            ],
            CANDY,
            n=30,
        )
        cyl((0, 0, 0.636), 0.284, 0.464, LEAD, n=14)
        ring((0, 0, 1.014), 1.106, 0.128, CREAM, Z, n=28, k=8)
        ring((0, 0, 1.339), 0.954, 0.044, GILT, Z, n=26, k=7)
        for x, y in circle(13):
            ell((1.092 * x, 1.092 * y, 1.261), 0.107, DAY, n=9, m=6)
        cyl((0, 0, 1.421), 0.761, 0.079, VELVET, n=25)
        star((0, 0, 1.481), 0.714, GILT, 0.102, axis=Z)
        star((0, 0, 1.539), 0.523, SUN, 0.048, axis=Z)
        socket("Strike", (0, 0, 1.571))
        contact((0, 0, 1.117), (2.369, 2.369, 0.702), "Cap", "cylinder")
    # Stretch only the narrow spring wire, with the top contact on the cap.
    with part("Return", (0, 0, 0.353)):
        coil12((0, 0, 0.614), 0.517, 0.683, GILT, 3, 0.056, Z, 20)
    with reopen("Cap"):
        socket("SpringTop", (0, 0, 0.871))
    note(tethers=[dict(part="Return", end="SpringTop", length=0.518)])
    motion("Cap", "y", [-0.293, 0.063], "slide")
    cycle("Cap", "press", 1, 0.063, -0.293)
    plain_print("500", INDIGO, IVORY, GILT[-6:], h=54, width=211, height=81)
    for j in range(4):
        with at(rot=(0, 0, j * P / 2)):
            sign_face((0, -1.327, 0.184), 0.653, 0.277, INDIGO, r=0.066, t=0.094)
    signal("Pulse", (0, 0, 1.896), "ffac55", 1.147, 2.592)
    checked("Cap")
    contact((0, 0, 0.178), (2.677, 2.677, 0.341), "Hull", "cylinder")


def doughnut12():
    edit(
        "Shape a proofed ring with a pale frying stripe, run the sugar glaze over both rims and press coloured jimmies into the icing. Keep the centre open in the hit geometry as well as the pastry."
    )
    h = 1.804

    def surface_point(a, b, extra=0):
        major = 1.161 + 0.032 * cos(a * 5 + 0.193) + 0.021 * sin(a * 3)
        v = 0.596 + 0.017 * sin(9 * a) + 0.024 * cos(4 * a - 0.151)
        r = major + (v + extra) * cos(b)
        return V(
            (r * cos(a), r * sin(a), (0.613 + extra) * sin(b) + 0.011 * sin(6 * a))
        )

    with part("Doughnut", (0, 0, h)), at((0, 0, h), SIDE):
        n = 64
        rows = []
        colors = []
        for i in range(24):
            b = i * T / 24
            ring0 = []
            for j in range(n):
                a = j * T / n
                ring0.append(surface_point(a, b))
                c = tint(
                    "c8782c",
                    "ffd08b",
                    0.14 + 0.619 * exp(-sin(b) ** 2 / 0.083) + 0.073 * sin(a * 7),
                )
                colors.append(pigment(c)[1])
            rows.append(ring0)
        start = len(source.model.active.v)
        skin(rows, "c8782c", closed=True)
        source.model.active.c[start:] = colors

        # Drips vary in width and distance around the warm dough.
        def glaze(a, t, d=0.072):
            u = 0.536 - 0.136 * cos(11 * a) - 0.751 * max(0, sin(7 * a + 0.32)) ** 8
            v = 2.628 + 0.768 * max(0, cos(9 * a)) ** 10 + 0.139 * sin(4 * a)
            return surface_point(a, u * (1 - t) + v * t, d)

        rows = []
        for t, d in [
            (-0.001, -0.013),
            (0, 0.033),
            (0.018, 0.058),
            (0.061, 0.072),
            (0.162, 0.077),
            (0.292, 0.074),
            (0.423, 0.074),
            (0.534, 0.076),
            (0.669, 0.076),
            (0.782, 0.073),
            (0.886, 0.072),
            (0.969, 0.068),
            (0.998, 0.036),
            (1, -0.023),
        ]:
            rows.append([glaze(j * T / 96, t, d) for j in range(96)])
        skin(rows, "Je8607f", cap=False)
        for j in range(63):
            a = j * 2.398
            t = 0.194 + 0.583 * ((j * 0.772) % 1)
            p = glaze(a, t, 0.075)
            # Tangents sampled on the actual curved frosting.
            u = (glaze(a + 0.002, t, 0.075) - p).normalized()
            v = (glaze(a, t + 0.012, 0.075) - p).normalized()
            w = (u * cos(j * 1.648) + v * sin(j * 1.648)) * (
                0.059 + 0.014 * cos(3.171 * j)
            )
            stick(
                p - w,
                p + w,
                0.031,
                [SUN, IVORY, PACIFIC, "8a2948", LIME, "5282c9"][j % 6],
                n=8,
                bev=0.011,
            )
        for j in range(19):
            a = T * j / 19
            points = []
            for i in range(11):
                b = 3.753 + i * 0.195
                u = a + 0.151 * sin(i * 0.231 + a)
                points.append(surface_point(u, b, 0.004))
            tube(
                points,
                [0.012 + 0.031 * sin(i * P / 10) for i in range(11)],
                "fff1c4",
                n=7,
            )
    for j in range(13):
        a = T * j / 13
        contact(
            (0, 1.167 * cos(a), h + 1.167 * sin(a)),
            (1.126, 1.143, 0.611),
            "Doughnut",
            rotate=(a, 0, 0),
        )
    pts = source.model.parts["Doughnut"].v
    support = []
    for j in range(96):
        a = T * j / 96
        p = min(pts, key=lambda p: sin(a) * p.y + cos(a) * p.z)
        support.append((round(p.y, 5), round(p.z - h, 5)))
    equipment()["stone"] = dict(radius=h, profile=sorted(set(support)))
    motion("Doughnut", "x")
    cycle("Doughnut", "roll", 1, 0, 180 / (P * 1.766))


def launch12():
    edit(
        "Cut the launch table open round the coil, put a chromed guide in each bored corner boot and key the spring to the moving deck. Raise a two-stage arrow between ribbed traction strips."
    )
    c = "286aa1"
    pad12((0, 0, -0.214), 4.249, 4.163, 0.212, DAMP, False)
    holes = [
        [(1.461 * s + 0.244 * x, 1.423 * t + 0.244 * y) for x, y in circle(19)]
        for s in sides
        for t in sides
    ]
    with at((0, 0, 0.121)):
        cutout(list(rim(4.077, 3.941, 0.083)), holes, 0.251, INDIGO)
    cyl((0, 0, 0.248), 0.811, 0.076, ANVIL, n=22)
    for s in sides:
        for t in sides:
            p = (1.461 * s, 1.423 * t, 0.349)
            bearing12(p, 0.337, 0.573, LEAD, Z, 0.634, n=20)
            bearing12((p[0], p[1], 0.619), 0.364, 0.177, IRON, Z, 0.593, n=18)
            ring((p[0], p[1], 0.651), 0.343, 0.053, AMBER, Z, n=18, k=7)
        striped_bar((0, s * 1.963, 0.168), 3.397, 0.163, 0.049, AMBER, 14, (0, s, 0))
    with part("Pad", (0, 0, 1.136)):
        box((0, 0, 1.143), (3.818, 3.729, 0.196), c, 0.041)
        for s in sides:
            for t in sides:
                cyl((s * 1.461, t * 1.423, 0.726), 0.199, 0.778, PALE, b=0.021, n=16)
                bolt((s * 1.594, t * 1.644, 1.238), 0.063, Z, GILT)
            for x in [1.438, 1.277]:
                box((x * s, 0, 1.242), (0.093, 3.145, 0.039), ANVIL, 0.014)
            for y in row(14, 0.224):
                box((s * 0.966, y, 1.243), (0.311, 0.076, 0.032), WORN, 0.013)
            striped_bar(
                (0, s * 1.854, 1.147), 3.568, 0.142, 0.063, AMBER, 15, (0, s, 0)
            )
        for y in row(3, 1.016):
            with at((0, y, 1.239)):
                poly(
                    [
                        (-0.524, 0.218),
                        (0, -0.398),
                        (0.524, 0.218),
                        (0.524, 0.488),
                        (0, -0.052),
                        (-0.524, 0.488),
                    ],
                    0,
                    0.023,
                    IVORY if y < 0 else AMBER,
                )
        socket("Deck", (0, 0, 1.241))
        contact((0, 0, 1.145), (3.741, 3.686, 0.192), "Pad")
    with part("Spring", (0, 0, 0.254)):
        coil12((0, 0, 0.698), 0.889, 0.664, COPPER, 5, 0.067, Z, 24)
    motion("Pad", "y", [-0.327, 0.337], "slide")
    cycle("Pad", "launch")
    checked("Pad")
    socket("Base", (0, 0, 0.254))
    note(tethers=[dict(part="Spring", end="Deck", length=0.987)])
    contact((0, 0, 0.097), (4.153, 4.013, 0.246))


def polarity12():
    edit(
        "Wind four visible copper coils on paired field blocks. Mark the poles in red and blue, drive the rotor markings in opposite directions and bring each field socket out to the air gap."
    )
    art = Print("155586", 246, 140)
    art.rect(RED, 25, 50, 50, 100)
    art.text(IVORY, "N", 25, 50, 27, 63)
    art.text(IVORY, "S", 75, 50, 27, 63)
    for i, s in enumerate(sides):
        x = s * 3.103
        c = RED if s < 0 else AZURE
        pad12((x, 0, -0.067), 1.296, 2.923, 0.293, DAMP, False)
        box((x, 0, 0.477), (1.029, 2.619, 0.541), LEAD, 0.051)
        box((x, 0, 1.42), (0.493, 2.424, 1.843), INDIGO, 0.083)
        box((x, 0, 2.361), (0.584, 2.407, 0.131), c, 0.041)
        porch_light((x, 0, 2.423), 0.166, STOP if s < 0 else "D8ae5ff", True)
        signal(
            "Field" + str(i),
            (x, 0, 2.866),
            "ff5433" if s < 0 else "53ccff",
            1.773,
            3.194,
        )
        for j, t in enumerate(sides):
            y = t * 0.635
            h = 1.479
            # The coil bore carries a moving pole, isolated by a ceramic bush.
            spindle((s * 2.956, y, h), 0.286, 1.139, LEAD)
            coil12((s * 2.516, y, h), 0.669, 0.434, COPPER, 7, 0.05, X, 17)
            for u in [2.167, 2.848]:
                spindle((s * u, y, h), 0.527, 0.071, WORN)
            key = "Pole" + str(i * 2 + j)
            with part(key, (s * 2.061, y, h)):
                spindle((s * 2.051, y, h), 0.493, 0.126, c)
                spindle((s * 1.987, y, h), 0.354, 0.116, IVORY)
                for k in range(4):
                    with at((s * 2.051, y, h), rot=(k * T / 4, 0, 0)):
                        box((-0.061 * s, 0, 0.419), (0.037, 0.156, 0.074), IVORY, 0.012)
                cyl((s * 1.92, y, h), 0.217, 0.051, c, X, n=16)
                box((s * 1.889, y, h), (0.036, 0.29, 0.054), IVORY, 0.009)
                if i == 0:
                    box((s * 1.886, y, h), (0.038, 0.054, 0.29), IVORY, 0.01)
            motion(key, "x")
            cycle(key, "spin", s * (1.0 + 0.25 * j))
            sign_face(
                (x, t * 1.229, 1.909),
                0.446,
                0.529,
                c,
                (0, t, 0),
                (50 * i, 0, 50, 100),
                r=0.091,
                t=0.066,
            )
            tube(
                [
                    (s * 3.164, y, 1.479),
                    (s * 3.592, y, 1.478),
                    (s * 3.72, y, 0.939),
                    (s * 3.6, y, 0.515),
                    (s * 3.312, y, 0.409),
                ],
                0.073,
                ANVIL,
                n=9,
            )
            with face_plate((x + s * 0.233, 0, 2.015), (s, 0, 0)):
                if t < 0:
                    ribs(O, 4, 0.095, 1.944, 0.067, WORN)
        socket("Coil" + str(i), (s * 1.862, 0, 1.473))
        contact((x, 0, 1.301), (1.031, 2.537, 2.349))
        contact((s * 2.34, 0, 1.493), (0.941, 2.263, 0.911))


def fan12():
    edit(
        "Twist six broad blades inside a rolled air duct. Turn the whole caged fan on bronze side pins, brace the A-frames and set the air socket out beyond the protective grille."
    )
    h = 2.311
    box((0, 0, 0.169), (4.413, 2.414, 0.329), INDIGO, 0.079)
    for i, s in enumerate(sides):
        x = s * 2.001
        for t in sides:
            beam(
                (x, t * 0.896, 0.249),
                (x, t * 0.113, h - 0.163),
                (0.171, 0.211),
                PACIFIC,
                0.017,
            )
            box((x, t * 0.911, 0.397), (0.224, 0.344, 0.171), LEAD, 0.027)
            for u in sides:
                bolt((x, t * 0.911 + u * 0.123, 0.491), 0.034, Z, PALE)
        spindle((x, 0, h), 0.247, 0.219, INDIGO)
        spindle((s * 1.933, 0, h), 0.077, 0.429, GILT)
        bolt((s * 2.161, 0, h), 0.104, X, IRON)
        box((x, 0, 1.064), (0.157, 1.214, 0.128), PACIFIC, 0.019)
        with face_plate((s * 2.058, -0.871, 0.497), (s, 0, 0)):
            striped_bar(O, 0.274, 0.188, 0.066, AMBER, 2)
        contact((x, 0, 1.207), (0.222, 1.327, 2.073))
    p = (0, 0, h)
    with part("Tilt", p):
        for s in sides:
            bearing12((s * 1.746, 0, h), 0.151, 0.242, WORN, X, 0.551)
        # Hinge brackets, drawn outer skin and rounded inlet bead.
        lathe(
            p,
            [
                (1.474, -0.449),
                (1.588, -0.471),
                (1.655, -0.416),
                (1.683, -0.213),
                (1.661, 0.326),
                (1.608, 0.476),
                (1.47, 0.519),
                (1.391, 0.463),
                (1.394, -0.407),
            ],
            PACIFIC,
            n=36,
            axis=Y,
            closed=True,
        )
        for y in [-0.161, 0.284]:
            ring((0, y, h), 1.663, 0.039, INDIGO, Y, n=32, k=6)
        ring((0, -0.479, h), 1.498, 0.099, CREAM, F, n=36, k=8)
        # Rear motor on curved support arms.
        disk((0, 0.658, h), 0.326, 0.746, LEAD, n=21)
        disk((0, 1.037, h), 0.286, 0.067, IRON, n=19)
        for y in [0.646, 0.771, 0.896]:
            ring((0, y, h), 0.326, 0.026, WORN, Y, n=19, k=6)
        disk((0, 0.02, h), 0.074, 1.344, GILT, n=16)
        for i, (x, z) in enumerate(circle(6)):
            beam(
                (x * 0.254, 0.431, h + z * 0.254),
                (x * 1.501, 0.351, h + z * 1.501),
                0.093,
                INDIGO,
                0.012,
            )
            stick(
                (x * 0.104, -0.617, h + 0.104 * z),
                (x * 1.548, -0.49, h + z * 1.548),
                0.024,
                IRON,
                n=8,
            )
        for r in [0.431, 0.744, 1.036, 1.334]:
            ring((0, -0.629 + r * 0.089, h), r, 0.017, LEAD, Y, n=28, k=6)
        disk((0, -0.619, h), 0.189, 0.136, IRON, n=21)
        disk((0, -0.691, h), 0.147, 0.029, GILT, n=15)
        with part("Blades", p):
            bearing12(p, 0.254, 0.432, OCHRE, Y, 0.333, n=18)
            for i in range(6):
                with at(p, rot=(0, i * T / 6, 0)):
                    rows = []
                    for u, r, w in [
                        (0, 0.154, 0.057),
                        (0.199, 0.427, 0.134),
                        (0.51, 0.92, 0.269),
                        (0.786, 1.236, 0.228),
                        (0.899, 1.281, 0.126),
                        (1, 1.297, 0.076),
                    ]:
                        a = 0.811 - u * 1.371
                        xs = 0.216 * u * u
                        rows.append(
                            [
                                (
                                    xs + v * cos(a) - t * sin(a),
                                    v * sin(a) + t * cos(a),
                                    r,
                                )
                                for v, t in [
                                    (-w, -0.036),
                                    (0.449 * w, -0.053),
                                    (w, -0.019),
                                    (w, 0.029),
                                    (0.531 * w, 0.066),
                                    (-w, 0.043),
                                ]
                            ]
                        )
                    skin(rows, LACQUER if i % 2 else OCHRE)
        socket("Air", (0, -0.837, h))
        contact(
            (0, 0, h), (3.224, 3.224, 0.912), "Tilt", "cylinder", rotate=(P / 2, 0, 0)
        )
    motion("Tilt", "x", [-19, 22])
    motion("Blades", "z")
    cycle("Tilt", "swing")
    cycle("Blades", "spin", 3.5)
    contact((0, 0, 0.171), (4.238, 2.25, 0.338))
    checked("Tilt")


def flux12():
    edit(
        "Set a full rotating field ring in the road trench. Mark every third flux shoe with a luminous inset. Shield the outer drive pods and leave a clear aperture for a loaded pickup."
    )
    h = 2.068
    r = 2.886
    # The lower arc runs in a pit below the road. Its bearing cases
    # are outboard of the rotating shoes and the drivable envelope.
    for i, s in enumerate(sides):
        x = 3.594 * s
        pad12((x, 0, -0.269), 1.099, 2.522, 0.344, DAMP, False)
        press(
            (x, 0, 0),
            [
                (0.057, 0.871, 2.137, 0.166),
                (0.918, 0.691, 1.679, 0.168),
                (1.239, 0.646, 0.998, 0.125),
                (2.047, 0.621, 0.789, 0.145),
                (2.403, 0.578, 0.726, 0.122),
            ],
            AMETHYST,
        )
        for t in sides:
            with face_plate((x, t * 0.856, 0.623), (0, t, 0)):
                ribs(O, 4, 0.117, 0.476, 0.063, MIDNIGHT)
            # Overslung cap around the rotating ring.
            beam((x, 0.513 * t, 0.339), (x, 0.716 * t, h), 0.116, IRON, 0.014)
            beam((x, 0.716 * t, h), (s * 2.671, 0.716 * t, h), 0.129, INDIGO, 0.014)
            disk((s * 2.886, 0.627 * t, h), 0.296, 0.263, ENAMEL, n=18)
            disk((s * 2.886, 0.772 * t, h), 0.169, 0.061, INDIGO, n=14)
            bolt((s * 2.886, 0.821 * t, h), 0.087, Y, ICE)
        porch_light((x, 0.0, 2.386), 0.141, "Vaa8efd", True)
        signal("Field" + str(i), (x, 0, 2.761), "b686ff", 1.899, 3.714)
        contact((x, 0, 1.163), (0.813, 1.611, 2.389))
    with part("Flux", (0, 0, h)):
        ring((0, 0, h), r, 0.174, OCEAN12, Y, n=44, k=10)
        for s in sides:
            ring((0, 0.151 * s, h), r, 0.053, "D79f0fa", Y, n=44, k=6)
        for j in range(18):
            a = T * j / 18
            with at((0, 0, h), rot=(0, -a, 0)):
                box((r, 0, 0), (0.466, 0.483, 0.363), AMETHYST, 0.078, k=2)
                box((r, 0, 0), (0.507, 0.354, 0.138), MULBERRY, 0.047)
                for t in sides:
                    box(
                        (r, 0.248 * t, 0),
                        (0.317, 0.071, 0.161),
                        "D84f9fd" if j % 3 else "Vae9fff",
                        0.032,
                    )
                if j % 3 == 0:
                    star((r, -0.289, 0), 0.093, IVORY, 0.032)
                    signal("Spark" + str(j), (r, -0.381, 0), "5adefa", 1.118, 2.556)
                contact((r, 0, 0), (0.369, 0.436, 0.977), "Flux", rotate=(0, 0, a))
    motion("Flux", "z")
    cycle("Flux", "spin", 0.5)
    checked("Flux")


OCEAN12 = "165872"


def mirror12():
    edit(
        "Mount a shallow parabolic reflector on a slewing cradle. Separate the silver mirror panels with radial ribs, aim three struts at a brass receiver and give the rear face its own trusswork and motor."
    )
    h = 3.322
    pad12((0, 0, -0.129), 2.549, 2.581, 0.284, DAMP, False)
    turned(
        O,
        [
            (1.172, 0.121),
            (1.247, 0.196),
            (1.178, 0.334),
            (0.971, 0.401),
            (0.956, 0.531),
        ],
        LEAD,
        n=24,
    )
    ring((0, 0, 0.392), 1.041, 0.053, OCHRE, n=24, k=6)
    with part("Mount", (0, 0, 0.614)):
        cyl((0, 0, 0.612), 1.026, 0.139, IRON, n=24)
        box((0, 0, 0.804), (2.474, 1.311, 0.314), ENAMEL, 0.063)
        for s in sides:
            x = s * 2.461
            # Fork clears the full back of the reflector at maximum tilt.
            beam((0.918 * s, 0, 0.804), (x, 0, 1.292), (0.187, 0.331), LEAD, 0.031)
            box((x, 0, 2.239), (0.224, 0.361, 2.022), LEAD, 0.033)
            spindle((x, 0, h), 0.319, 0.367, TOOL12)
            spindle((s * 2.402, 0, h), 0.091, 0.367, GILT)
            bolt((s * 2.671, 0, h), 0.158, X, IRON)
            contact((x, 0, 2.16), (0.294, 0.397, 2.327), "Mount")
        p = (0, 0, h)
        with part("Mirror", p), at(p, rot=(-0.521, 0, 0)):
            # Rim looks along -Y. Focus is out in front of the rim.
            def panel(r, a, d=0):
                return (r * cos(a), 0.624 - 0.127 * r * r + d, r * sin(a))

            for j in range(14):
                a = T * j / 14
                b = a + T / 14
                strips = []
                for k in range(5):
                    u = a + (b - a) * k / 4
                    strips.append(
                        [
                            panel(r, u)
                            for r in [0.202, 0.464, 0.827, 1.137, 1.477, 1.826, 2.121]
                        ]
                    )
                surface(
                    strips,
                    ["Hc4e4e5", "H9ac4cd", "Hcee7ea", "Hb7d9df"][j % 4],
                    back=LEAD,
                    thickness=0.048,
                )
                tube(
                    [panel(r, a, -0.008) for r in [0.211, 0.628, 1.164, 1.731, 2.119]],
                    0.026,
                    WORN,
                    n=7,
                )
                if j % 2 == 0:
                    beam(
                        (0.413 * cos(a), 0.876, 0.413 * sin(a)),
                        panel(1.991, a, 0.061),
                        0.083,
                        IRON,
                        0.013,
                    )
            ring((0, 0.054, 0), 2.119, 0.093, LACQUER, Y, n=36, k=8)
            disk((0, 0.651, 0), 0.508, 0.24, IRON, n=20)
            disk((0, 0.811, 0), 0.401, 0.184, LEAD, n=18)
            for s in sides:
                bearing12((s * 2.187, 0, 0), 0.174, 0.161, WORN, X, 0.564)
            for a in [0.314, 2.408, 4.503]:
                stick(
                    panel(1.919, a),
                    (0.151 * cos(a), -1.11, 0.151 * sin(a)),
                    0.037,
                    LEAD,
                    n=9,
                )
            disk((0, -1.112, 0), 0.214, 0.417, OCHRE, n=18)
            lens((0, -1.324, 0), 0.194, DAY)
            signal("Focus", (0, -1.526, 0), "ffca66", 1.733, 3.12)
            contact(
                (0, 0.221, 0),
                (4.127, 4.127, 0.654),
                "Mirror",
                "cylinder",
                rotate=(P / 2 - 0.521, 0, 0),
            )
    motion("Mount", "y")
    motion("Mirror", "x", [-33, 31])
    cycle("Mount", "spin", 0.333)
    cycle("Mirror", "swing", 1.5)
    contact((0, 0, 0.412), (2.259, 2.257, 0.827), "Hull", "cylinder")
    checked("Mount")


TOOL12 = "e56a29"
