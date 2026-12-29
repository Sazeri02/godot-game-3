"""Oversized deliveries. Each travels upright on the low flat rack."""

from forms import *
from harbour import (
    gunnel,
    wheelhouse,
    buoy,
    pennant,
    tied_bitt,
    oyster,
    pitch,
    signal,
    sea_blue,
)
from joinery import walnut, chestnut, beech

casting = "Mbe8240"
antique = "M785237"


def belfry():
    # Clear the beam under the shoulder for the whole swing.
    for s in sides:
        with at((s * 1.307, 0, 0)):
            box((0, 0, 0.126), (0.394, 2.817, 0.252), walnut, 0.026)
            box((0, 0, 1.241), (0.314, 0.367, 2.19), chestnut, 0.027)
            for t in sides:
                beam(
                    (0, 1.078 * t, 0.207),
                    (0, 0.104 * t, 1.918),
                    (0.193, 0.246),
                    beech,
                    0.025,
                )
                box((0, 1.181 * t, 0.216), (0.413, 0.236, 0.116), iron, 0.012)
                for i in sides:
                    for y, z in [(1.019, 0.334), (0.292, 1.592)]:
                        disk((i * 0.109, y * t, z), 0.059, 0.043, iron, X, n=9)
                        bolt((i * 0.136, y * t, z), 0.038, X, steel)
            box((0, 0, 2.191), (0.368, 0.439, 0.188), iron, 0.021)
            lathe(
                (0, 0, 2.435),
                [
                    (0.095, -0.183),
                    (0.165, -0.183),
                    (0.193, -0.148),
                    (0.193, 0.148),
                    (0.165, 0.183),
                    (0.095, 0.183),
                ],
                gun,
                24,
                X,
                closed=True,
            )
            for i in sides:
                ring((i * 0.154, 0, 2.435), 0.146, 0.031, brass, X, 18, 6)
    box((0, 1.237, 0.115), (2.613, 0.19, 0.228), walnut, 0.019)
    p = (0, 0, 2.435)
    with part("Bell", p):
        cyl(p, 0.081, 3.166, iron, X, n=14)
        box(p, (2.19, 0.361, 0.334), beech, 0.031)
        for s in sides:
            x = 0.327 * s
            box((x, 0, 2.433), (0.128, 0.401, 0.362), iron, 0.014)
            for t in sides:
                cyl((x, 0.186 * t, 2.36), 0.029, 0.613, gun, n=10)
                bolt((x, 0.186 * t, 2.68), 0.042, Z, steel)
                bolt((x, 0.21 * t, 2.46), 0.043, Y, brass)
            cyl((1.524 * s, 0, 2.435), 0.126, 0.049, brass, X, n=14)
            with at((x, 0, 2.149), rot=SIDE):
                arc(O, 0.174, 0.053, casting, 0, P, n=15)
        with at((1.039, 0, 2.435), rot=SIDE):
            for j in range(8):
                with at(rot=(0, 0, j * P / 4)):
                    beam((0, 0, 0), (0.967, 0, 0), 0.067, chestnut, 0.01)
            ring(O, 0.949, 0.054, walnut, Z, 40, 8)
            for s in sides:
                ring((0, 0, s * 0.036), 0.966, 0.033, beech, Z, 40, 6)
        # Thicker sound bow, thin waist and a dark interior, all one casting.
        profile = [
            (0.933, 0.442),
            (1.008, 0.441),
            (1.047, 0.468),
            (1.066, 0.503),
            (1.061, 0.551),
            (0.986, 0.591),
            (0.928, 0.661),
            (0.868, 0.769),
            (0.791, 0.967),
            (0.732, 1.231),
            (0.673, 1.617),
            (0.643, 1.807),
            (0.637, 1.923),
            (0.617, 1.998),
            (0.546, 2.071),
            (0.458, 2.104),
            (0.434, 2.162),
            (0.131, 2.177),
            (0.092, 2.045),
            (0.438, 2.002),
            (0.518, 1.94),
            (0.549, 1.818),
            (0.586, 1.58),
            (0.652, 1.209),
            (0.698, 0.965),
            (0.765, 0.753),
            (0.844, 0.58),
        ]
        turned(
            O,
            profile,
            casting,
            48,
            shade=lambda a, r, z, i: mix(
                "e4a952",
                "5e422f",
                (
                    0.6 + 0.126 * cos(3 * a)
                    if i >= 18
                    else 0.26 + 0.137 * sin(7 * z + 2 * a) + 0.075 * sin(10 * a + i)
                ),
            ),
            closed=True,
        )
        for z, r, w in [
            (0.579, 1.015, 0.024),
            (0.692, 0.904, 0.027),
            (0.89, 0.813, 0.02),
            (1.55, 0.687, 0.019),
            (1.61, 0.679, 0.033),
            (1.856, 0.642, 0.031),
            (1.92, 0.636, 0.014),
            (2.105, 0.471, 0.026),
        ]:
            ring((0, 0, z), r, w, brass, n=40, k=7)
        for j in range(12):
            with at(rot=(0, 0, P * j / 6)):
                with at((0.741, 0, 1.239), rot=(0, -0.158, 0)):
                    # Stamped three-lobed iris, projecting from the sloping skirt.
                    with at(rot=SIDE):
                        poly(
                            [
                                (-0.05, -0.119),
                                (-0.039, -0.05),
                                (-0.113, 0.025),
                                (-0.095, 0.081),
                                (-0.034, 0.018),
                                (-0.047, 0.109),
                                (0, 0.186),
                                (0.047, 0.109),
                                (0.034, 0.018),
                                (0.095, 0.081),
                                (0.113, 0.025),
                                (0.039, -0.05),
                                (0.05, -0.119),
                                (0, -0.078),
                            ],
                            0,
                            0.036,
                            brass,
                        )
                        box((0, -0.048, 0.022), (0.146, 0.031, 0.029), gilt, 0.006)
                        ell((0, -0.16, 0.009), (0.026, 0.039, 0.021), gilt, n=8)
                arch = []
                for i in range(9):
                    a = i * P / 48
                    r = 0.705 + 0.009 * sin(6 * a)
                    arch.append((r * cos(a), r * sin(a), 1.529 - 0.078 * sin(6 * a)))
                tube(arch, 0.019, brass, n=6)
        lathe(
            (0, 0, 1.931),
            [(0.041, -0.099), (0.085, -0.099), (0.085, 0.099), (0.041, 0.099)],
            antique,
            16,
            X,
            closed=True,
        )
        for s in sides:
            box((s * 0.062, 0, 2.043), (0.066, 0.103, 0.137), antique, 0.008)
        with part("Clapper", (0, 0, 1.931)):
            disk((0, 0, 1.931), 0.03, 0.355, steel, X, n=12)
            for s in sides:
                beam((0.154 * s, 0, 1.937), (0.146 * s, 0, 1.802), 0.043, iron, 0.007)
                beam((0.146 * s, 0, 1.802), (0, 0, 1.742), 0.046, iron, 0.009)
            lathe(
                O,
                [
                    (0.048, 0.213),
                    (0.073, 0.231),
                    (0.06, 0.431),
                    (0.122, 0.468),
                    (0.159, 0.533),
                    (0.167, 0.609),
                    (0.149, 0.671),
                    (0.119, 0.714),
                    (0.058, 0.752),
                    (0.044, 1.621),
                    (0.065, 1.701),
                    (0.041, 1.766),
                ],
                iron,
                18,
            )
            socket("Strike", (0, 0, 0.597))
        motion("Clapper", "x", [-24, 24])
    motion("Bell", "x", [-24, 24])
    note(clearance=["Bell", "Clapper"])
    edit(
        "Cut a hollow bronze profile with a widened sound bow, raised iris frieze and darker interior. Slung it on a spoked headstock with bored bearings and a second pin for an independently swinging clapper"
    )


def trawler():
    # The broad transom leaves working space for a drum and net hauler.
    with part("Cradle"):
        for y in [-1.436, 2.039]:
            box((0, y, 0.128), (3.521, 0.311, 0.256), walnut, 0.021)
            for s in sides:
                with at(scale=(s, 1, 1)):
                    poly(
                        [
                            (0.143, 0.248),
                            (1.402, 0.248),
                            (1.32, 0.924),
                            (1.201, 0.996),
                            (0.831, 0.617),
                            (0.128, 0.354),
                        ],
                        -y,
                        0.263,
                        beech,
                        F,
                    )
                    for x in [0.469, 1.091]:
                        for t in sides:
                            bolt((x, y + t * 0.133, 0.344), 0.044, Y, gun)
                    beam(
                        (0.96, y, 0.725),
                        (1.241, y, 0.978),
                        (0.279, 0.084),
                        rubber,
                        0.006,
                    )
        for x in [-1.468, 0, 1.468]:
            box((x, 0.302, 0.137), (0.194, 4.326, 0.218), chestnut, 0.018)
    with at((0, 0, 0.249), scale=(1.837, 2.053, 1.927)):
        stations = [
            (-2.182, 0.037, 0.323, 0.197),
            (-2.104, 0.312, 0.235, 0.138),
            (-1.951, 0.597, 0.162, 0.107),
            (-1.707, 0.819, 0.089, 0.068),
            (-1.397, 0.951, 0.029, 0.031),
            (-1.16, 1, 0, 0),
            (-0.828, 1, 0, 0),
            (0.014, 1, 0, 0),
            (0.683, 1, 0, 0),
            (1.291, 1, 0, 0),
            (1.693, 0.983, 0.018, 0.022),
            (1.978, 0.945, 0.056, 0.041),
            (2.132, 0.906, 0.159, 0.062),
        ]
        chine = [
            (0.054, 0),
            (0.11, 0.031),
            (0.405, 0.142),
            (0.467, 0.18),
            (0.66, 0.377),
            (0.789, 0.582),
            (0.813, 0.655),
        ]
        top = gunnel(
            stations, chine, 1.019, gloss("1e5372"), (0.476, "78322b", "b33e2a")
        )
        for s in sides:
            with at(scale=(s, 1, 1)):
                rail = []
                for x, y, z in top:
                    cyl((x, y, z + 0.118), 0.013, 0.231, steel, n=7)
                    rail.append((x, y, z + 0.228))
                for h in [0.099, 0.228]:
                    tube(
                        [(x, y, z + h - 0.228) for x, y, z in rail],
                        0.019 if h > 0.198 else 0.011,
                        oyster,
                        n=7,
                    )
                for x, y, z in [(0.676, -1.514, 1.072), (0.723, 1.782, 1.045)]:
                    tied_bitt((x, y, z), 0.098)
                for y in [-1.084, -0.642, -0.203, 0.239]:
                    disk((0.861, y, 0.826), 0.072, 0.069, steel, X, n=12)
                    disk((0.897, y, 0.826), 0.059, 0.018, pitch, X, n=12)
                    disk((0.902, y, 0.823), 0.042, 0.017, gloss("6b9baa"), X, n=12)
                for y in [0.521, 1.307, -1.261]:
                    tube(
                        [
                            (0.899, y - 0.037, 1.232),
                            (0.951, y, 1.262),
                            (0.979, y, 1.184),
                            (0.99, y, 0.882),
                        ],
                        0.011,
                        cream,
                        n=6,
                    )
                    ring((0.982, y, 0.789), 0.139, 0.049, tire, X, 16, 8)
                for y in [-0.861, -0.487]:
                    flat_panel(
                        (0.687, y, 1.281), 0.276, 0.244, 0.037, 0.029, sea_blue, X
                    )
                    disk((0.71, y, 1.281), 0.087, 0.023, steel, X, n=12)
                    disk((0.728, y, 1.281), 0.068, 0.014, pitch, X, n=12)
        wheelhouse((0, -0.598, 1.018), 1.35, 1.148, 1.015, oyster, signal, signal)
        flat_panel((0, -1.181, 1.294), 0.589, 0.296, 0.032, 0.029, pitch, F)
        digits((0, -1.204, 1.289), "382", 0.206, oyster)
        flat_panel((0, -0.018, 1.369), 0.356, 0.674, 0.051, 0.063, beech, Y)
        disk((0, 0.006, 1.491), 0.119, 0.041, brass, Y, n=15)
        disk((0, 0.03, 1.491), 0.093, 0.016, pitch, Y, n=15)
        disk((0.109, 0.019, 1.307), 0.023, 0.049, steel, Y, n=10)
        for s in sides:
            buoy((s * 0.573, -0.009, 1.367), Y, 0.186)
            with at((s * 0.686, -0.093, 1.08)):
                for j in range(6):
                    cyl((0.051 * s, 0, 0.107 + j * 0.144), 0.012, 0.206, gun, Y, n=7)
                for y in [-0.097, 0.097]:
                    tube(
                        [
                            (0, y, 0),
                            (0.054 * s, y, 0.094),
                            (0.054 * s, y, 0.849),
                            (0.097 * s, y, 0.962),
                            (0.095 * s, y, 1.043),
                            (0.034 * s, y, 1.074),
                            (0.007 * s, y, 1.028),
                        ],
                        0.014,
                        steel,
                        n=7,
                    )
        with at((-0.316, -0.393, 2.023)):
            lathe(
                O,
                [
                    (0.134, 0),
                    (0.115, 0.439),
                    (0.14, 0.457),
                    (0.137, 0.488),
                    (0.1, 0.492),
                    (0.092, 0.341),
                ],
                pitch,
                14,
            )
            disk((0, 0, 0.336), 0.126, 0.088, signal, Z, n=14)
            disk((0, 0, 0.389), 0.112, 0.026, ink, Z, n=12)
        for x in [-0.216, 0.216]:
            stick((x, -1.542, 1.07), (x, -1.529, 1.195), 0.053, gun, n=9)
        cyl((0, -1.529, 1.191), 0.074, 0.596, iron, X, n=12)
        for i in range(8):
            ring(((i - 3.5) * 0.036, -1.529, 1.191), 0.09, 0.021, cream, X, 12, 6)
        tube(
            [
                (0, -1.532, 1.29),
                (0, -1.912, 1.15),
                (0, -2.147, 1.271),
                (0, -2.232, 1.2),
                (0, -2.199, 0.941),
            ],
            0.018,
            sand,
            n=7,
        )
        with at((0, -2.203, 0.992), rot=(0.52, 0, 0.218)):
            stick(O, (0, 0, -0.215), 0.018, iron)
            arc((0, 0, -0.116), 0.125, 0.019, iron, P * 1.122, P * 1.864, F, n=11)
            cyl((0, 0, -0.038), 0.012, 0.226, gun, X, n=8)
        # Stayed mast and a rigged derrick, topping lift and fall.
        stick((0, 0.393, 1.025), (0, 0.393, 2.953), 0.059, board("bd7a36"), 0.031, n=12)
        for z in [1.768, 2.283, 2.546, 2.861]:
            disk((0, 0.393, z), 0.067, 0.066, gun, Z, n=12)
        for s in sides:
            stick((0, 0.394, 2.731), (0.877 * s, 0.142, 1.034), 0.009, iron, n=6)
            stick((0.617 * s, 0.393, 2.442), (0.79 * s, 1.962, 1.076), 0.008, gun, n=6)
            stick(
                (0.031 * s, 0.393, 1.728),
                (0.522 * s, 1.791, 2.233),
                0.039,
                board(oak),
                0.028,
            )
            stick((0, 0.393, 2.923), (0.522 * s, 1.791, 2.233), 0.009, iron, n=7)
            stick((0.522 * s, 1.791, 2.233), (0.522 * s, 1.791, 1.785), 0.009, gun, n=6)
            ring((0.522 * s, 1.791, 1.761), 0.037, 0.011, iron, X, n=10, k=6)
            disk((0.522 * s, 1.791, 2.233), 0.047, 0.038, gun, X, n=9)
        stick((-0.641, 0.393, 2.442), (0.641, 0.393, 2.442), 0.024, beech, n=9)
        pennant((0, 0.39, 2.919), 0.501, 0.273, signal, -0.486)
        # Working drum rides on a shaft inside bored side bearings.
        y = 1.131
        z = 1.42
        for s in sides:
            with at((s * 0.559, y, z), rot=SIDE):
                cutout(
                    [
                        (-0.237, -0.402),
                        (0.237, -0.402),
                        (0.119, 0.088),
                        (0.09, 0.123),
                        (-0.087, 0.123),
                        (-0.121, 0.091),
                    ],
                    [oval(0, 0, 0.08)],
                    0.074,
                    gun,
                )
                box((0, -0.372, 0), (0.589, 0.064, 0.095), iron, 0.008)
                ring(O, 0.091, 0.018, brass, Z, n=16, k=6)
        with part("NetDrum", (0, y, z)), at(
            (0, y, z), rot=SIDE, scale=(1.927 / 2.053, 1, 1)
        ):
            cyl(O, 0.051, 1.291, steel, n=11)
            cyl(O, 0.183, 0.94, iron, n=16)
            for s in sides:
                disk((0, 0, 0.466 * s), 0.361, 0.055, signal, Z, n=25)
                ring((0, 0, 0.493 * s), 0.312, 0.022, cream, Z, 24, 6)
                disk((0, 0, 0.656 * s), 0.084, 0.024, brass, Z, n=10)
            for j in range(16):
                ring(
                    (0, 0, (j - 7.5) * 0.054),
                    0.227 + 0.01 * sin(j * 2),
                    0.04,
                    ["287b68", "378573", "339287"][j % 3],
                    Z,
                    22,
                    7,
                )
            for s in sides:
                for k in range(11):
                    path = []
                    for i in range(20):
                        a = T * k / 11 + s * i * 0.207
                        path.append((0.269 * cos(a), 0.269 * sin(a), (i - 9.5) * 0.045))
                    tube(path, 0.008, "94c790", n=5)
        motion("NetDrum", "x")
        # Cork line stowed on the stern bulwark.
        box((0, 2.112, 1.205), (1.72, 0.067, 0.307), pitch, 0.017)
        cord = [(x, 2.189, 1.291 - 0.121 * cos(2.011 * x)) for x in row(13, 0.128)]
        tube(cord, 0.018, cream, n=7)
        for j, p in enumerate(cord):
            ell(p, (0.053, 0.046, 0.09), orange if j % 3 else white, n=8, m=6)
        for s in sides:
            stick((s * 0.765, 2.103, 1.32), (s * 0.765, 2.189, 1.29), 0.013, brass, n=7)
    note(clearance=["NetDrum"])
    focus("Cradle", "Remove both keel supports as a unit when the boat is afloat.")
    edit(
        "Lofted a broad stern and painted waterline over contoured blocking. Rigged twin derricks with stays and hook eyes, wound a crosshatched green net onto a rotating drum and tethered the floats at the transom"
    )


from fossils import rex, fossil, ridge, bone, tip, suture, museum, strut_loop
from wildlife import taper_curve


def long_bone(a, b, r, c=fossil, bend=(0, 0, 0), n=9):
    a, b = V(a), V(b)
    p = a.lerp(b, 0.45) + V(bend)
    path = [a, a.lerp(p, 0.13), a.lerp(p, 0.36), p, p.lerp(b, 0.68), p.lerp(b, 0.85), b]
    tube(path, [r * f for f in [0.82, 1.12, 0.78, 0.694, 0.689, 1.129, 0.997]], c, n)
    for q in [a, b]:
        ell(q, (r * 1.09, r * 0.849, r * 0.987), c, n=n, m=5)


def tyrannosaur():
    # Keep the original cranium and interdigitating teeth at the scale of the mount.
    with at((0, -3.404, 2.68), scale=0.61):
        rex()
    # S-shaped cervical spine leads into the rib cage and the counterweight tail.
    centers = [
        (0, -2.475, 3.57, 0.13),
        (0, -2.246, 3.554, 0.163),
        (0, -1.961, 3.206, 0.174),
        (0, -1.707, 3.031, 0.174),
        (0, -1.295, 2.937, 0.185),
        (0, -0.351, 2.872, 0.202),
        (0, 0.414, 2.809, 0.232),
        (0.005, 0.996, 2.686, 0.211),
        (0.045, 1.86, 2.423, 0.158),
        (0.113, 2.683, 2.095, 0.117),
        (0.286, 3.403, 1.973, 0.078),
        (0.548, 4.061, 2.104, 0.051),
        (0.681, 4.406, 2.284, 0.026),
    ]

    def step(y):
        i = next((i for i, r in enumerate(centers[1:]) if y < r[1]), len(centers) - 2)
        a, b, c, d = map(
            V,
            [
                centers[max(0, i - 1)],
                centers[i],
                centers[i + 1],
                centers[min(len(centers) - 1, i + 2)],
            ],
        )
        t = (y - b.y) / (c.y - b.y)
        p = (
            2 * b
            + (c - a) * t
            + (2 * a - 5 * b + 4 * c - d) * t * t
            + (d - a + 3 * (b - c)) * t**3
        ) * 0.5
        return V((p.x, y, p.z)), p.w

    marks = (
        [-2.457, -2.314, -2.154, -2.009, -1.853, -1.679]
        + [-1.51 + 0.173 * i for i in range(14)]
        + [1.003 + 0.211 * i - 0.00323 * i * i for i in range(28)]
    )
    marks = [y for y in marks if y < 4.36] + [4.405]
    spine = [step(y)[0] for y in marks]
    tube(spine, [0.386 * step(y)[1] for y in marks], suture, 7)
    for j, y in enumerate(marks):
        p, r = step(y)
        q = spine[max(0, j - 1)]
        t = spine[min(j + 1, len(spine) - 1)]
        k = (max((t - p).length, 0.036) + max((q - p).length, 0.036)) * 0.222
        with at(p, axes((t - q).normalized())):
            lathe(
                O,
                [
                    (0.68 * r, -k),
                    (0.752 * r, -0.723 * k),
                    (0.541 * r, 0),
                    (0.746 * r, 0.771 * k),
                    (0.693 * r, k),
                ],
                fossil,
                8,
            )
        # Upright neural spines, transverse processes and caudal chevrons.
        with at(p, scale=r):
            stick(
                (0, 0, 0.328),
                (0, 0.244, 1.54 if j < 22 else 1.159),
                0.372,
                ridge,
                0.149,
                n=6,
            )
            if j < 31:
                stick((-1.289, 0.02, 0.073), (1.289, 0.02, 0.073), 0.249, bone, n=6)
            if 20 < j < 42:
                stick((0, 0.06, -0.46), (0, 0.431, -1.336), 0.206, bone, 0.106, n=6)
    for s in sides:
        with at(scale=(s, 1, 1)):
            # Swept ribs close behind a broad shoulder. Short abdominal ribs stop before the pelvis.
            for j, y in enumerate(marks[5:16]):
                p, r = step(y)
                span = 0.41 + 0.354 * sin(0.224 + 0.243 * j)
                h = 0.864 + 0.527 * sin(0.258 + 0.272 * j)
                if j > 7:
                    h -= 0.143 * (j - 7)
                path = [
                    (0.118, y, p.z + 0.019),
                    (0.324, y - 0.028, p.z - 0.128),
                    (span * 0.948, y + 0.041, p.z - 0.383),
                    (span, y + 0.153, p.z - h * 0.497),
                    (span * 0.712, y + 0.298, p.z - h * 0.826),
                    (span * 0.343, y + 0.412, p.z - h),
                ]
                taper_curve(
                    path,
                    [0.061, 0.058, 0.047, 0.043, 0.034, 0.018],
                    ridge if j % 4 else fossil,
                    7,
                    3,
                )
            # The blade flares at the coracoid. Two flexed digits per hand.
            long_bone(
                (0.569, -0.856, 2.674),
                (0.641, -1.556, 2.172),
                0.093,
                fossil,
                (0.086, 0, 0.023),
            )
            ell((0.612, -1.546, 2.115), (0.093, 0.189, 0.166), bone, n=10)
            long_bone((0.637, -1.606, 2.11), (0.691, -1.337, 1.801), 0.076)
            long_bone((0.69, -1.339, 1.821), (0.663, -1.723, 1.763), 0.052)
            stick((0.674, -1.351, 1.754), (0.617, -1.696, 1.715), 0.031, ridge, n=7)
            for j in range(2):
                y = -1.982 + 0.097 * j
                x = 0.579 + 0.129 * j
                taper_curve(
                    [
                        (0.652, -1.721, 1.756),
                        (x, y, 1.678 - 0.07 * j),
                        (x - 0.023, y - 0.051, 1.583 - 0.07 * j),
                        (x - 0.044, y - 0.048, 1.496 - 0.066 * j),
                    ],
                    [0.052, 0.04, 0.025, 0.004],
                    tip,
                    8,
                    3,
                )
            # Ilium, acetabulum, descending pubis and ischium.
            profile = [
                (-0.214, 2.731),
                (-0.182, 2.936),
                (0.197, 2.978),
                (0.62, 2.967),
                (1.011, 2.884),
                (1.267, 2.66),
                (0.861, 2.589),
                (0.671, 2.473),
                (0.493, 2.367),
                (0.318, 2.414),
                (0.201, 2.614),
            ]
            strut_loop(
                profile,
                [
                    [
                        (0.272, 2.628),
                        (0.433, 2.53),
                        (0.614, 2.621),
                        (0.576, 2.769),
                        (0.381, 2.772),
                    ]
                ],
                lambda y, z: 0.364 + 0.037 * cos(3 * y),
                fossil,
                0.132,
            )
            long_bone(
                (0.306, 0.331, 2.53), (0.124, -0.174, 1.44), 0.091, bone, (0, -0.063, 0)
            )
            long_bone((0.316, 0.731, 2.569), (0.142, 1.323, 1.798), 0.079)
            stick((0.036, 0.48, 2.802), (0.406, 0.484, 2.779), 0.162, fossil, n=10)
            ell((0.103, -0.168, 1.448), (0.127, 0.227, 0.09), fossil, n=11)
            # Opposed stride. Three splayed toes with individual phalanges and a small dew claw.
            d = 0.291 * s
            hip = (0.513, 0.445, 2.593)
            knee = (0.746, -0.087 + d, 1.751)
            ankle = (0.608, 0.684 + d, 0.806)
            foot = (0.588, 0.441 + d, 0.308)
            long_bone(hip, knee, 0.164, fossil, (0.032, -0.043, 0.018), 11)
            long_bone(knee, ankle, 0.131, ridge, (-0.018, 0.027, -0.039), 10)
            long_bone((0.853, -0.089 + d, 1.758), (0.733, 0.661 + d, 0.877), 0.058)
            for i in [-1, 0, 1]:
                x = 0.587 + 0.137 * i
                stick(
                    (0.611 + 0.071 * i, 0.692 + d, 0.804),
                    (x, 0.406 + d, 0.322),
                    0.06,
                    fossil,
                    0.072,
                    n=8,
                )
                y = -0.037 + d + 0.156 * abs(i)
                t = x + 0.105 * i
                long_bone((x, 0.435 + d, 0.294), (t, y + 0.097, 0.269), 0.076, ridge)
                ell((t, y + 0.036, 0.255), (0.079, 0.147, 0.078), bone, n=9)
                taper_curve(
                    [
                        (t, y, 0.264),
                        (t + 0.029 * i, y - 0.126, 0.246),
                        (t + 0.053 * i, y - 0.22, 0.189),
                    ],
                    [0.078, 0.041, 0.008],
                    tip,
                    9,
                    4,
                )
            tube(
                [
                    (0.491, 0.633 + d, 0.607),
                    (0.421, 0.657 + d, 0.456),
                    (0.443, 0.778 + d, 0.426),
                ],
                [0.033, 0.044, 0.009],
                ridge,
                n=7,
            )
    press(
        O,
        [
            (0, 1.958, 7.326, 0.23),
            (0.064, 2.036, 7.374, 0.24),
            (0.138, 2.036, 7.374, 0.24),
            (0.184, 1.983, 7.321, 0.217),
        ],
        walnut,
    )
    gasket((0, 0, 0.112), 2.028, 7.371, 0.231, 0.019, museum, Z)
    for y in [-2.386, -0.302, 2.806]:
        p, r = step(y)
        cyl((p.x, y, (p.z + 0.161) * 0.5), 0.034, p.z - 0.161, iron, n=10)
        lathe(
            (p.x, y, 0.177),
            [(0.135, 0), (0.148, 0.026), (0.11, 0.051), (0.06, 0.074), (0.056, 0.136)],
            gun,
            11,
        )
        ring((p.x, y, 0.296), 0.054, 0.014, museum, n=11, k=6)
    note(clearance=["Jaw"])
    edit(
        "Mounted a scaled copy of the 0334 tyrannosaur skull on an S-curved vertebral column. Arched individual ribs, offset the weight-bearing legs in a stride and tapered each digit, claw and tail vertebra"
    )


def saucer():
    oxidized = "M74a29a"
    chalk = "Mbed6cf"
    dash = "D65e9ff"
    impact = -0.694

    def hit(a):
        return max(0, 1 - abs((a - impact + P) % T - P) / 0.495)

    def bent(a, r, z, i=0):
        w = hit(a)
        u = w * min(1, max(0, (r - 1.077) / 1.18))
        d = r - u * (0.73 + 0.17 * sin(27 * a))
        return (
            d * cos(a),
            d * sin(a),
            z + u * (0.303 + 0.16 * sin(24 * a) - 0.082 * sin(9 * r)),
        )

    def coat(a, r, z, i):
        return mix(
            "739a99" if z < 1.179 else "d8e2d4",
            "604c48",
            hit(a) * min(1, max(0, (r - 1.401) * 1.552)),
        )

    profile = [
        (0.414, 0.493),
        (0.554, 0.501),
        (0.728, 0.589),
        (1.208, 0.718),
        (1.742, 0.815),
        (2.114, 0.919),
        (2.436, 1.039),
        (2.509, 1.127),
        (2.508, 1.218),
        (2.451, 1.288),
        (2.253, 1.339),
        (1.859, 1.408),
        (1.379, 1.496),
        (1.068, 1.532),
        (0.891, 1.547),
    ]
    turned(O, profile, chalk, 80, bent, coat)
    for r, z, t, c in [
        (2.469, 1.053, 0.051, iron),
        (2.507, 1.192, 0.039, oxidized),
        (2.378, 1.319, 0.029, copper),
        (1.101, 1.521, 0.042, iron),
    ]:
        tube([bent(j * T / 80, r, z) for j in range(80)], t, c, n=7, loop=True)
    for j in range(16):
        a = j * T / 16
        tube([bent(a, r, z + 0.002) for r, z in profile[9:14]], 0.014, oxidized, n=6)
        a += P / 16
        if hit(a) > 0.1:
            continue
        with at(rot=(0, 0, a)):
            with at((2.491, 0, 1.134), rot=SIDE):
                flat_panel(O, 0.423, 0.153, 0.061, 0.061, pitch, Z)
                flat_panel(
                    (0, 0.008, 0.04),
                    0.359,
                    0.091,
                    0.033,
                    0.039,
                    dash if j % 4 else "Eff7352",
                    Z,
                )
            with at((1.678, 0, 1.444), rot=(0, 0.172, 0)):
                if j % 2:
                    for k in range(4):
                        box(
                            (k * 0.081, 0, 0.008),
                            (0.043, 0.34 - 0.034 * k, 0.031),
                            iron,
                            0.01,
                        )
                else:
                    disk(O, 0.207, 0.05, oxidized, Z, n=16)
                    disk((0, 0, 0.021), 0.156, 0.036, gun, Z, n=16)
                    ell((0, 0, 0.027), (0.137, 0.136, 0.079), "J205068", n=12)
            for y in [-0.253, 0.253]:
                bolt((2.261, y, 1.332), 0.023, Z, steel)
    # Cable ends emerging from an impact tear, and a kicked-up inspection panel.
    with at(rot=(0, 0, impact)):
        ell((1.756, 0.014, 1.412), (0.343, 0.353, 0.148), iron, (0, -0.464, 0), n=14)
        for j, c in enumerate([signal, iron, brass, green]):
            path = bez(
                [
                    (1.521, 0.023 * j, 1.41),
                    (1.706, 0.077 * j, 2.34 - 0.167 * j),
                    (2.776, 0.118 * j - 0.116, 1.369),
                    (2.21 + 0.128 * j, 0.192 * j - 0.181, 0.517 + 0.282 * j),
                ],
                13,
            )
            tube(path, 0.029, c, n=7)
            stick(
                path[-2], path[-1] + (path[-1] - path[-2]) * 0.271, 0.019, copper, n=6
            )
        with at((1.808, -0.287, 1.588), rot=(0.773, -0.539, -0.097)):
            flat_panel(O, 0.674, 0.41, 0.054, 0.07, "M71847f", Z)
            for x in row(4, 0.107):
                box((x, 0, 0.033), (0.041, 0.284, 0.027), pitch, 0.004)
        for j in range(3):
            tube(
                [
                    (1.333, 0.155 * j - 0.452, 1.515),
                    (1.464, 0.181 * j - 0.459, 1.511),
                    (1.683, 0.183 * j - 0.524, 1.447),
                    (1.921, 0.139 * j - 0.616, 1.432),
                ],
                0.018,
                "534843",
                n=6,
            )
    # Three sprung landing pads. A buckled knee under the crushed rim has extra rake.
    for j in range(3):
        with at(rot=(0, 0, j * T / 3 - P / 2)):
            x = 1.757 if j == 0 else 1.638
            mid = (1.286, 0.248 if j == 0 else 0, 0.444)
            lathe(
                (x, 0, 0),
                [
                    (0.306, 0),
                    (0.374, 0.03),
                    (0.377, 0.089),
                    (0.314, 0.129),
                    (0.128, 0.148),
                ],
                iron,
                16,
            )
            ell((x, 0, 0.169), 0.132, gun, n=11)
            stick((x, 0, 0.163), mid, 0.081, chrome, n=11)
            stick(mid, (1.03, 0, 0.729), 0.114, gun, n=12)
            disk(mid, 0.127, 0.268, oxidized, Y, n=12)
            for s in sides:
                bolt((mid[0], mid[1] + s * 0.144, mid[2]), 0.056, Y, brass)
            beam((0.64, 0, 0.625), (x, 0, 0.18), (0.07, 0.081), steel, 0.008)
            lathe(
                (1.017, 0, 0.71),
                [(0.129, -0.132), (0.187, -0.061), (0.224, 0.064)],
                iron,
                14,
            )
    lathe(
        O, [(0.217, 0.374), (0.482, 0.396), (0.604, 0.45), (0.652, 0.545)], iron, n=24
    )
    ring((0, 0, 0.407), 0.446, 0.047, dash, n=28)
    # The bubble is a separate piece so the seat and pilot can also be used exposed.
    lathe(
        O,
        [(0.764, 1.461), (1.039, 1.513), (1.051, 1.599), (0.94, 1.667), (0.866, 1.691)],
        oxidized,
        36,
    )
    disk((0, 0, 1.675), 0.872, 0.048, ink, Z, n=32)
    ring((0, 0, 1.653), 0.948, 0.042, copper, n=32)
    with part("Canopy", (0, 0, 1.671)):
        lathe(
            O,
            [
                (0.923 * cos(a), 1.617 + 1.011 * sin(a))
                for a in [k * P / 24 for k in range(12)]
            ]
            + [(0.023, 2.63)],
            "Tacfff4",
            32,
        )
        ring((0, 0, 1.688), 0.922, 0.022, iron, n=32, k=6)
    focus("Canopy", "Remove to expose the pilot and instrument cup.")
    # Worried pilot with one antenna askew.
    box((0, 0.403, 1.907), (0.757, 0.261, 0.469), wine, 0.091, k=2)
    ell((0, 0.089, 1.805), (0.284, 0.331, 0.237), red, n=13)
    ring((0, 0.048, 1.953), 0.212, 0.051, white, n=16)
    with at((0, 0, 2.185), rot=(-0.084, 0.185, 0.163)):
        ell(O, (0.371, 0.31, 0.311), "9fcc5c", n=18)
        for s in sides:
            with at((s * 0.153, -0.268, 0.007), rot=(-0.036, s * 0.364, s * 0.311)):
                ell(O, (0.089, 0.049, 0.128), "J1c2332", n=13)
                ell((-0.019, -0.037, 0.054), 0.027, white, n=8)
            stick((s * 0.117, 0, 0.225), (s * 0.247, 0, 0.388), 0.016, green, n=7)
            ell((s * 0.247, 0, 0.388), 0.05, lime, n=8)
        arc((0, -0.268, -0.144), 0.044, 0.012, pine, 0.248, 2.872, F, n=8, k=5)
    arc((0, 0, 1.718), 0.59, 0.124, gun, -2.62, -0.515, Z, n=14, k=7)
    for s in sides:
        stick((0.194 * s, 0.043, 1.852), (0.356 * s, -0.41, 1.864), 0.081, red)
        ell((0.356 * s, -0.436, 1.888), 0.087, lime, n=10)
        for j in range(3):
            disk(
                (s * (0.069 + 0.086 * j), -0.576 + 0.024 * j, 1.842),
                0.031,
                0.046,
                dash if j == 1 else gold,
                Z,
                n=9,
            )
    tube(
        [
            (-1.22, 0.613, 1.442),
            (-1.26, 0.679, 1.971),
            (-1.036, 0.844, 2.074),
            (-1.514, 0.854, 2.284),
        ],
        0.042,
        gun,
        9,
    )
    ell((-1.514, 0.854, 2.284), 0.138, gloss(signal), n=16)
    edit(
        "Folded the outer skin and running lights around a single impact. Kinked the aerial, peeled up a hatch, left severed cables in the opening and seated a worried pilot under a removable bubble on three staggered landing feet"
    )


def tuft(a, b, w, d, c, roll=0, curl=0.122):
    # Single lock with a soft ridge on the outside and an offset tip.
    h = (V(b) - V(a)).length
    with at(a, aim(V(b) - V(a))), at(rot=(0, 0, roll), scale=(w, d, h)):
        turned(
            O,
            [
                (0.33, -0.12),
                (0.79, 0.011),
                (1, 0.303),
                (0.862, 0.588),
                (0.501, 0.827),
                (0.164, 0.961),
                (0.035, 1),
            ],
            c,
            9,
            lambda a, r, z, j: (
                r * cos(a) + curl * z * z,
                r * sin(a) + z**2 * 0.334,
                z,
            ),
            shade=lambda a, r, z, i: mix(c, "482632", 0.158 * z + 0.11 * abs(cos(a))),
        )


def ice_spike(p, r, h, rot=O):
    with at(p, rot):
        turned(
            O,
            [
                (r * 0.082, -h),
                (r * 0.414, -0.597 * h),
                (r * 0.753, -0.157 * h),
                (r, 0),
                (r * 0.762, 0.064),
            ],
            "Jb6ebfc",
            7,
            lambda a, w, z, i: (w * cos(a), w * sin(a) - 0.062 * z, z),
            shade=lambda a, w, z, i: mix(
                "75b6df", "edffff", 0.6 + 0.217 * sin(3 * a) - 0.152 * z / h
            ),
        )


def mammoth():
    # Jagged shoreline, darker blue below a crust of opaque, sloped snow.
    outline = [
        (-0.781, -2.207),
        (0.115, -2.376),
        (0.693, -2.248),
        (1.336, -1.629),
        (1.518, -0.677),
        (1.416, 0.253),
        (1.555, 0.747),
        (1.293, 1.862),
        (0.471, 2.453),
        (-0.081, 2.337),
        (-0.74, 2.427),
        (-1.424, 2.051),
        (-1.604, 0.771),
        (-1.369, -0.387),
        (-1.547, -1.075),
        (-1.167, -1.96),
    ]
    skin(
        [
            [(x * f, y * f, z) for x, y in outline]
            for f, z in [(0.949, 0), (1, 0.116), (0.981, 0.246), (0.932, 0.318)]
        ],
        gloss("80c8e4"),
        flat=True,
    )
    skin(
        [
            [
                (x * (f + 0.013 * sin(11 * y)), y * (f + 0.012 * sin(15 * x)), z)
                for x, y in outline
            ]
            for f, z in [(0.979, 0.211), (1, 0.266), (0.934, 0.337)]
        ],
        "e5f6f6",
        flat=True,
    )
    for i in [1, 4, 5, 7, 9, 12, 14]:
        x, y = outline[i]
        with at((x * 0.826, y * 0.824, 0.284), rot=(0, 0, atan2(y, x))):
            for j in range(3):
                with at(
                    (0.062 * sin(3 * j), 0.146 * (j - 1), 0),
                    rot=(0.219 - 0.221 * j, 0.321, 0.491 * j),
                ):
                    h = 0.147 + 0.105 * j + 0.083 * cos(i)
                    lathe(
                        O,
                        [(0.077, 0), (0.097, 0.63 * h), (0.037, h)],
                        gloss("a2d8ed" if j == 2 else "c9eff9"),
                        5,
                        flat=True,
                    )
    hide = "855048"
    russet = "b76032"
    cinnamon = "c77745"
    # The shoulder is higher than the rump. The skirt falls in uneven locks.
    ringdata = [
        (-1.203, 0.367, 1.884, 0.667),
        (-1.022, 0.862, 1.962, 0.952),
        (-0.702, 1.036, 1.991, 1.169),
        (-0.316, 1.151, 1.975, 1.287),
        (0.075, 1.237, 1.927, 1.341),
        (0.564, 1.268, 1.873, 1.303),
        (0.986, 1.214, 1.818, 1.198),
        (1.478, 1.069, 1.787, 1.103),
        (1.869, 0.769, 1.778, 0.939),
        (2.077, 0.391, 1.726, 0.604),
        (2.156, 0.122, 1.711, 0.263),
    ]

    def contour(a, r, y, j):
        _, w, z, h = ringdata[-1 - j]
        return r * signedpow(cos(a), 0.796), y, z + h * signedpow(sin(a), 0.876)

    turned(
        O,
        [(r, y) for y, r, _, _ in reversed(ringdata)],
        hide,
        24,
        contour,
        lambda a, r, y, j: mix(
            "653338", "c9733d", 0.51 + 0.44 * sin(a) - 0.105 * sin(y * 2)
        ),
    )
    cast = probe()
    for s in sides:
        with at(scale=(s, 1, 1)):
            for i in range(13):
                y = -0.975 + 0.232 * i
                z = 1.69 + 0.133 * sin(i * 2.312)
                p, n = cast((s * 2, y, z), (-s, 0, 0))
                if p:
                    a = (s * p.x - 0.117, y, z)
                    b = (
                        s * p.x + 0.025,
                        y + 0.176 + 0.112 * sin(i * 2.33 + s),
                        z - 0.621 - 0.137 * cos(3 * i + 0.98 * s),
                    )
                    tuft(
                        a,
                        b,
                        0.161,
                        0.245 + 0.057 * cos(2.36 * i + s),
                        [russet, "a35531", "b76239", "ab5a31"][i % 4],
                        roll=0.16 + 0.284 * sin(i * 3.711 + s),
                    )
            for i in range(9):
                y = -0.758 + 0.341 * i + 0.079 * sin(i * 2.165 + s)
                z = 2.131 + 0.136 * sin(2.824 * i + s) + 0.19 * cos(y * 1.93)
                p, n = cast((s * 2, y, z), (-s, 0, 0))
                if p:
                    tuft(
                        (s * p.x - 0.136, y, z),
                        (
                            s * p.x + 0.179,
                            y + 0.36 + 0.091 * sin(i * 3.21 + s),
                            z - 0.593 - 0.148 * sin(i * 2.07),
                        ),
                        0.172,
                        0.294 + 0.056 * cos(i * 4.66 + s),
                        ["bf6633", "be6035", "b05b35", "c86739"][i % 4],
                        0.131 + 0.239 * sin(i * 4.33),
                    )
            # Continue the skirt over the haunches, parting it round the tail.
            for i in range(5):
                x = 0.098 + i * 0.173
                z = 1.904 + 0.172 * sin(i * 1.615 - 0.38 * s)
                p, n = cast((s * x, 3, z), (0, -1, 0))
                if p:
                    tuft(
                        (x, p.y - 0.123, z),
                        (x + 0.161, p.y + 0.081, z - 0.547 - 0.122 * sin(i * 3.87)),
                        0.251,
                        0.152,
                        ["b55c32", "a95d35", "b05b35"][i % 3],
                        0.112 + sin(i * 2.31) * 0.331,
                    )
            for i in range(7):
                y = -0.693 + 0.365 * i
                z = 2.621 + 0.129 * cos(1.694 * y) + 0.102 * sin(i * 2.646)
                p, n = cast((s * 2, y, z), (-s, 0, 0))
                if p:
                    tuft(
                        (s * p.x - 0.132, y, z),
                        (
                            s * p.x + 0.271,
                            y + 0.352 + 0.076 * cos(i * 2.232 + s),
                            z - 0.483 - 0.14 * sin(i * 0.994),
                        ),
                        0.196,
                        0.331,
                        ["be6c3b", "c3693c", "c76c40"][i % 3],
                        0.346 + 0.247 * cos(i * 3.334),
                    )
            for j, y in enumerate([-0.697 + 0.126 * s, 1.314 - 0.104 * s]):
                x = 0.697 if j else 0.619
                with at((x, y, 0.326)):
                    turned(
                        O,
                        [
                            (0.307, 0),
                            (0.406, 0.052),
                            (0.427, 0.224),
                            (0.371, 0.485),
                            (0.318, 0.774),
                            (0.407, 1.139),
                            (0.419, 1.448),
                        ],
                        hide,
                        14,
                        lambda a, w, z, i: (
                            cos(a) * w,
                            sin(a) * w - 0.116 * max(0, 0.47 - z),
                            z,
                        ),
                        shade=lambda a, w, z, i: mix("643938", "a75531", z * 0.554),
                    )
                    for i in [-1, 0, 1]:
                        with at(rot=(0, 0, i * 0.516 + 0.104)):
                            ell(
                                (0, -0.454, 0.141),
                                (0.093, 0.046, 0.107),
                                "e9baa1",
                                n=10,
                                m=6,
                                q=0.731,
                            )
                    for k in range(7):
                        with at(rot=(0, 0, k * T / 7)):
                            tuft(
                                (0.293, 0, 0.976),
                                (0.411, 0.026, 0.429 + 0.109 * sin(k * 3.94)),
                                0.135,
                                0.19,
                                russet if k % 2 else "994732",
                                0.321,
                            )
    taper_curve(
        [
            (0, 1.777, 2.149),
            (0, 2.143, 1.899),
            (-0.115, 2.301, 1.384),
            (-0.307, 2.32, 1.058),
        ],
        [0.137, 0.083, 0.065, 0.042],
        hide,
        n=9,
    )
    tuft((-0.243, 2.324, 1.173), (-0.343, 2.311, 0.767), 0.127, 0.126, "8a4231")

    # A curled trunk and tusks with a slight inward turn at the point.
    ell((0, -1.328, 2.132), (0.954, 0.857, 1.025), hide, (-0.179, 0, 0), n=22, q=0.882)
    for s in sides:
        with at(scale=(s, 1, 1)):
            with at((0.944, -1.234, 2.195), rot=(-0.091, 0.014, 0.53)):
                ell(O, (0.475, 0.217, 0.546), russet, n=16)
                ell((0, -0.112, -0.024), (0.381, 0.137, 0.422), "cd8264", n=14)
                arc(
                    (0, -0.152, 0.003),
                    0.367,
                    0.066,
                    "a45134",
                    -0.684,
                    1.823,
                    F,
                    n=12,
                    k=8,
                )
            with at((0.572, -2.026, 2.273), rot=(0, -0.091, 0.506)):
                ell(O, (0.127, 0.079, 0.137), choc, n=13)
                ell((-0.019, -0.056, 0.046), 0.036, white, n=9)
                curl(
                    [
                        (-0.117, -0.013, 0.178),
                        (0.021, -0.148, 0.232),
                        (0.189, 0.022, 0.174),
                    ],
                    0.037,
                    "602b28",
                    9,
                    8,
                )
                ell((0.129, -0.001, -0.152), (0.121, 0.032, 0.061), "bc6451", n=11)
            ell((0.399, -1.962, 1.802), (0.316, 0.327, 0.357), "98513c", n=14)
            taper_curve(
                [
                    (0.398, -2.079, 1.759),
                    (0.607, -2.351, 1.593),
                    (0.878, -2.462, 1.447),
                    (1.183, -2.516, 1.503),
                    (1.401, -2.584, 1.796),
                    (1.418, -2.691, 2.098),
                    (1.236, -2.839, 2.332),
                    (0.976, -2.982, 2.484),
                ],
                [0.213, 0.201, 0.179, 0.148, 0.104, 0.076, 0.052, 0.008],
                ivory,
                n=14,
                steps=4,
            )
            for i in range(3):
                ice_spike(
                    (1.007 + i * 0.137, -2.523, 1.382 + [0, 0.081, 0.159][i]),
                    0.049,
                    0.214 + 0.118 * sin(i * 3.8),
                )
            tuft(
                (0.592, -1.683, 2.585),
                (0.925, -1.774, 1.87),
                0.189,
                0.259,
                russet,
                1.02,
            )
            tuft(
                (0.755, -1.461, 2.417),
                (1.023, -1.666, 1.694),
                0.139,
                0.234,
                cinnamon,
                1.157,
            )
    taper_curve(
        [
            (0, -1.917, 2.254),
            (0.016, -2.182, 1.808),
            (-0.04, -2.298, 1.382),
            (-0.092, -2.431, 0.917),
            (0.002, -2.693, 0.695),
            (0.158, -2.976, 0.791),
            (0.177, -3.14, 1.071),
        ],
        [0.371, 0.291, 0.247, 0.196, 0.171, 0.157, 0.151],
        "965443",
        n=16,
        steps=4,
    )
    with at((0.177, -3.142, 1.072), rot=(0.439, 0, 0)):
        ell(O, (0.151, 0.162, 0.076), "b3725e", n=13)
        for s in sides:
            ell((s * 0.067, -0.01, 0.064), (0.036, 0.054, 0.021), umber, n=9)
    face = probe()
    for i in range(5):
        line = []
        for u in row(9, 0.036):
            x = -0.094 + 0.023 * i + u
            z = 1.046 + 0.186 * i + u * u
            p, _ = face((x, -2.82, z), Y)
            if p:
                line.append(p)
        tube(line, 0.015, "743b36", 6)
    for i in range(7):
        x = (i - 3) * 0.216
        p = (x * 0.832, -1.617 + 0.1 * abs(x), 3.051 - 0.336 * x * x)
        q = (
            x + 0.106,
            -2.242 + 0.382 * x * x,
            2.483 + 0.107 * sin(i * 2.363) + 0.12 * x * x,
        )
        tuft(p, q, 0.193, 0.212, [cinnamon, "bc663c", "ba5e34"][i % 3], roll=0.073)
    ell((0, -1.369, 3.05), (0.661, 0.634, 0.246), "f7fbfb", n=15)
    for x in [-0.543, -0.364, 0, 0.261, 0.419]:
        ell((x, -1.697, 3.071 - 0.287 * x * x), (0.241, 0.213, 0.138), "e3faff", n=10)
    # A single rim of melting snow clings to the uneven shoulder.
    rows = []
    for fraction, h in [
        (0.935, -0.061),
        (1, 0.026),
        (0.959, 0.081),
        (0.836, 0.134),
        (0.561, 0.179),
        (0.188, 0.184),
    ]:
        band = []
        for i in range(46):
            a = i * T / 46
            q = fraction * (1 + 0.083 * sin(5 * a) + 0.061 * cos(8 * a))
            x = 0.697 * cos(a) * q + 0.117
            y = 0.981 * sin(a) * q + 0.177
            p, n = cast((x, y, 3.9), (0, 0, -1))
            band.append((x, y, p.z + h))
        rows.append(band)
    skin(rows, "f0fcff")
    for i in range(4):
        x, y = [(-0.597, 0.693), (0.724, 0.602), (0.405, 1.204), (-0.716, 0.351)][i]
        p, n = cast((x, y, 3.9), (0, 0, -1))
        ell(p, (0.161, 0.153, 0.107), "f4fafa", n=10)
    edit(
        "Gave the mammoth a high shoulder, two layers of tapered wool, padded feet and a folded trunk. Swept the tusks out then in and placed icicles and uneven snow on an ice floe split by blue crystal edges"
    )


def space_stage():
    # Four swept paddles straddle the saddles without lowering the skids.
    coral_red = gloss("ce3b31")
    bluecoat = gloss("246185")
    coat = gloss("ede8d8")
    height = 1.474
    with part("Cradle"):
        for y in [-1.816, 1.232]:
            box((0, y, 0.113), (2.902, 0.381, 0.226), chestnut, 0.025)
            for s in sides:
                with at(scale=(s, 1, 1)):
                    poly(
                        [
                            (0.081, 0.216),
                            (1.186, 0.216),
                            (1.052, 1.356),
                            (0.901, 1.352),
                            (0.832, 1.016),
                            (0.614, 0.754),
                            (0.331, 0.585),
                            (0.081, 0.503),
                        ],
                        -y,
                        0.281,
                        beech,
                        F,
                    )
                    for t in sides:
                        for x, z in [(0.398, 0.342), (0.91, 0.352), (0.94, 0.902)]:
                            bolt((x, y + 0.148 * t, z), 0.041, Y, gun)
                    box((1.022, y, 1.307), (0.267, 0.302, 0.193), iron, 0.021)
                    cyl((1.073, y, 1.513), 0.041, 0.318, steel, n=10)
                    bolt((1.078, y, 1.669), 0.067, Z, brass)
            lathe(
                (0, y, height),
                [(0.982, -0.132), (1.028, -0.132), (1.028, 0.132), (0.982, 0.132)],
                iron,
                36,
                F,
                closed=True,
            )
            lathe(
                (0, y, height),
                [(1.009, -0.096), (1.042, -0.096), (1.042, 0.096), (1.009, 0.096)],
                "Fc57334",
                36,
                F,
                closed=True,
            )
            for s in sides:
                box((s * 1.049, y, height + 0.088), (0.231, 0.271, 0.079), gun, 0.008)
                stick(
                    (s * 1.041, y, height + 0.096),
                    (s * 0.992, y, height + 0.32),
                    0.036,
                    gun,
                    n=9,
                )
        for x in [-1.24, 1.24]:
            box((x, -0.311, 0.125), (0.161, 3.84, 0.168), walnut, 0.018)
    with at((0, 0, height), rot=(P / 2, 0, 0)):
        lathe(
            O,
            [
                (0.932, -2.732),
                (0.974, -2.656),
                (0.985, -2.323),
                (0.985, 1.942),
                (0.966, 2.184),
                (0.93, 2.391),
            ],
            coat,
            36,
        )
        lathe(
            O,
            [
                (0.928, 2.274),
                (0.963, 2.319),
                (0.935, 2.486),
                (0.817, 2.841),
                (0.614, 3.204),
                (0.346, 3.566),
                (0.116, 3.811),
                (0.041, 3.844),
            ],
            coral_red,
            36,
        )
        for z, r, w, c in [
            (-2.638, 0.994, 0.122, iron),
            (-2.431, 0.992, 0.166, bluecoat),
            (-2.192, 0.986, 0.083, steel),
            (-0.681, 0.993, 0.131, bluecoat),
            (-0.564, 0.991, 0.051, signal),
            (0.231, 0.99, 0.059, steel),
            (1.531, 0.989, 0.091, chrome),
            (2.088, 0.989, 0.091, bluecoat),
            (2.344, 0.959, 0.079, steel),
        ]:
            lathe(
                O,
                [
                    (r - 0.044, z - w / 2),
                    (r + 0.012, z - w / 2),
                    (r + 0.014, z + w / 2),
                    (r - 0.044, z + w / 2),
                ],
                c,
                36,
                closed=True,
            )
        for k in range(4):
            with at(rot=(0, 0, k * P / 2 + P / 4)):
                with at(rot=(P / 2, 0, 0)):
                    poly(
                        [
                            (0.928, -2.657),
                            (1.586, -3.027),
                            (1.814, -3.012),
                            (1.784, -2.647),
                            (1.343, -1.849),
                            (1.071, -1.571),
                            (0.953, -1.541),
                        ],
                        0,
                        0.114,
                        bluecoat,
                    )
                    poly(
                        [
                            (1.586, -3.027),
                            (1.818, -3.033),
                            (1.807, -2.611),
                            (1.714, -2.463),
                            (1.589, -2.711),
                        ],
                        0,
                        0.122,
                        coral_red,
                    )
                    poly(
                        [
                            (1.34, -2.838),
                            (1.443, -2.891),
                            (1.443, -2.037),
                            (1.34, -1.843),
                        ],
                        0,
                        0.12,
                        coat,
                    )
                box((0.994, 0, -2.124), (0.169, 0.217, 1.203), bluecoat, 0.029)
                for y in [-0.074, 0.074]:
                    studs((1.081, y, -2.636), (1.081, y, -1.623), 5, 0.016, X, chrome)
                # Inspection panels and narrow service raceway.
                box((0.981, 0, 0.147), (0.069, 0.134, 2.112), steel, 0.013)
                cyl((1.013, 0, 0.138), 0.039, 2.063, white, n=9)
                for z in [-0.924, 0.315, 1.118]:
                    box((1.013, 0, z), (0.104, 0.181, 0.082), gun, 0.012)
                    bolt((1.067, 0, z), 0.024, X, brass)
        for j in range(12):
            with at(rot=(0, 0, j * P / 6)):
                for z in [-2.642, 0.23, 1.524]:
                    bolt((1.008, 0, z), 0.019, X, gun)
                with at((0.981, 0, -1.949), rot=SIDE):
                    for y in row(5, 0.109):
                        box((0, y, 0.014), (0.283, 0.053, 0.036), steel, 0.009)
        for s in sides:
            with at(scale=(s, 1, 1)):
                with at((0.969, 0, 0.83), rot=SIDE):
                    lathe(
                        O,
                        [
                            (0.249, -0.052),
                            (0.264, 0.058),
                            (0.24, 0.089),
                            (0.199, 0.089),
                            (0.186, 0.056),
                            (0.179, 0.006),
                        ],
                        bluecoat,
                        24,
                    )
                    disk((0, 0, 0.058), 0.211, 0.053, gun, Z, n=20)
                    ell((0, 0, 0.079), (0.183, 0.183, 0.052), gloss("316f84"), n=16)
                    ell((0.043, -0.071, 0.126), (0.049, 0.074, 0.012), ice, n=9)
                    for x, y in circle(10):
                        bolt((x * 0.233, y * 0.233, 0.091), 0.016, Z, steel)
                flat_panel((0.981, 0, -0.127), 0.469, 0.431, 0.063, 0.047, coral_red, X)
                with at((1.022, 0, -0.114), rot=SIDE):
                    # In the YZ plane, local +Y on the drawing reads as "up".
                    with at(rot=(0, 0, -P / 2), scale=(s, 1, 1)):
                        digits(O, "06", 0.286, white, Z)
        # Four dark, fluted nozzle bells, recessed between the swept fins.
        disk((0, 0, -2.738), 0.86, 0.158, gun, Z, n=24)
        ring((0, 0, -2.801), 0.883, 0.055, iron, Z, n=32)
        for j in range(4):
            with at(rot=(0, 0, T * j / 4)), at((0.488, 0, -2.75)):
                cyl((0, 0, -0.113), 0.298, 0.224, copper, n=16)
                lathe(
                    O,
                    [
                        (0.296, -0.961),
                        (0.36, -0.958),
                        (0.369, -0.914),
                        (0.271, -0.659),
                        (0.193, -0.429),
                        (0.199, -0.291),
                        (0.243, -0.255),
                        (0.231, -0.184),
                        (0.126, -0.181),
                        (0.124, -0.446),
                        (0.223, -0.692),
                    ],
                    iron,
                    n=20,
                    closed=True,
                )
                for z, r in [
                    (-0.312, 0.21),
                    (-0.532, 0.237),
                    (-0.664, 0.271),
                    (-0.934, 0.361),
                ]:
                    ring((0, 0, z), r, 0.022, copper if z > -0.6 else gun, n=20, k=6)
                for k in range(8):
                    with at(rot=(0, 0, k * P / 4)):
                        tube(
                            [(0.202, 0, -0.436), (0.29, 0, -0.698), (0.358, 0, -0.9)],
                            0.015,
                            steel,
                            n=6,
                        )
    focus("Cradle", "Remove the linked supports with both transport collars.")
    edit(
        "Shaped a curved vermilion nose, four swept stabilizers, glazed ports and separate recessed exhaust bells around a cream cylindrical stage. Spaced the two removable transport collars between the seams and fins"
    )


def aerofoil():
    # Planform, twist and thickness vary independently. Transition continuously from
    # a round bolt flange to a cambered section with a rounded leading edge.
    # y, chord, thickness/chord, root blend, pitch, sweep, prebend
    sections = [
        (-4.631, 1.247, 0.5, 1, 0, 0, 0.97),
        (-4.142, 1.249, 0.5, 1, 0, 0, 0.97),
        (-3.551, 1.264, 0.47, 0.879, -0.129, -0.013, 0.97),
        (-3.123, 1.364, 0.425, 0.651, -0.217, 0.023, 0.973),
        (-2.664, 1.477, 0.395, 0.372, -0.329, 0.082, 0.975),
        (-2.061, 1.671, 0.338, 0.112, -0.418, 0.157, 0.978),
        (-1.467, 1.832, 0.295, 0, -0.371, 0.239, 0.982),
        (-0.92, 1.878, 0.28, 0, -0.314, 0.275, 0.978),
        (-0.306, 1.783, 0.246, 0, -0.234, 0.257, 0.981),
        (0.558, 1.561, 0.217, 0, -0.156, 0.226, 0.991),
        (1.294, 1.312, 0.177, 0, -0.094, 0.188, 1.018),
        (1.973, 1.17, 0.152, 0, -0.041, 0.174, 1.062),
        (2.534, 1.014, 0.137, 0, -0.017, 0.169, 1.111),
        (3.278, 0.869, 0.127, 0, 0.013, 0.188, 1.181),
        (3.599, 0.812, 0.12, 0, 0.026, 0.21, 1.224),
        (3.926, 0.747, 0.116, 0, 0.033, 0.247, 1.283),
        (4.225, 0.641, 0.116, 0, 0.041, 0.296, 1.343),
        (4.481, 0.509, 0.114, 0, 0.05, 0.391, 1.411),
        (4.687, 0.303, 0.14, 0, 0.05, 0.494, 1.49),
        (4.774, 0.066, 0.23, 0, 0.03, 0.587, 1.561),
    ]

    def airfoil(info, scale=1):
        y, chord, h, blend, twist, x, z = info
        loop = []
        for a in [T * (i + 0.5) / 36 for i in range(36)]:
            u = (1 + cos(a)) / 2
            thick = (
                5
                * h
                * (
                    0.2969 * sqrt(u)
                    - 0.126 * u
                    - 0.3516 * u**2
                    + 0.2843 * u**3
                    - 0.1015 * u**4
                )
            )
            camber = 0.126 * u * (1 - u)
            t = blend * sin(a) * 0.5 + (1 - blend) * (camber + copysign(thick, sin(a)))
            b = chord * (u - 0.5) * scale
            v = chord * t * scale
            loop.append(
                (
                    x + b * cos(twist) - v * sin(twist),
                    y,
                    z + b * sin(twist) + v * cos(twist),
                )
            )
        return loop

    rings = [airfoil(s) for s in sections]
    for j, k, c in [
        (0, 13, "f4f0dc"),
        (13, 14, "d14928"),
        (14, 15, "f7f3ea"),
        (15, 19, "e65030"),
    ]:
        skin(rings[j : k + 1][::-1], gloss(c), cap=False)
    mesh(rings[-1], [tuple(reversed(range(36)))], gloss("e65030"))
    # A real opening behind the bolt flange. The inner shell ends in a bulkhead.
    lathe(
        (0, 0, 0.97),
        [
            (0.519, -4.66),
            (0.633, -4.66),
            (0.636, -4.575),
            (0.537, -4.537),
            (0.498, -3.498),
            (0.459, -3.365),
            (0.431, -3.346),
            (0.433, -3.541),
            (0.49, -4.571),
        ],
        "b7ae95",
        36,
        Y,
        closed=True,
    )
    disk((0, -3.529, 0.97), 0.501, 0.084, "8a8073", Y, n=28)
    lathe(
        (0, -4.685, 0.97),
        [
            (0.469, -0.058),
            (0.649, -0.058),
            (0.678, -0.041),
            (0.675, 0.038),
            (0.648, 0.064),
            (0.466, 0.064),
            (0.443, 0.03),
            (0.443, -0.038),
        ],
        gun,
        36,
        Y,
        closed=True,
    )
    for x, z in circle(24):
        p = (x * 0.566, -4.741, z * 0.566 + 0.97)
        disk(p, 0.049, 0.021, iron, Y, n=10)
        bolt((p[0], -4.764, p[2]), 0.029, F, steel)
    for j in [8, 10]:
        for s in sides:
            p = rings[j][0 if s > 0 else 17]
            ell(p, (0.021, 0.124, 0.017), steel, n=9, m=4)
    # Two unlike saddles cut directly against the lower skin. Follow with flat belts
    # around the entire chord, including the underside inside the blocks.
    cast = probe()
    with part("Cradle"):
        for j in (1, 12):
            info = sections[j]
            y, _, _, _, _, x, z = info
            width = 0.86 if j == 1 else 0.708
            box((x, y, 0.106), (2.173, 0.449, 0.212), chestnut, 0.015)
            pts = [(-width, 0.206), (width, 0.206)]
            limits = [max(q[0] for q in rings[j]), min(q[0] for q in rings[j])]
            for k in range(27):
                u = 0.025 + (k / 26) * 0.95
                a = limits[0] * (1 - u) + limits[1] * u
                b, n = cast((a, y, 0), Z)
                pts.append((a - x, b.z + 0.008))
            with at((x, y, 0)):
                poly(pts, 0, 0.327, beech, F)
                for s in sides:
                    for t in sides:
                        for h in ([0.29, 0.754] if j > 1 else [0.343]):
                            bolt((s * 0.486, t * 0.166, h), 0.029, Y, gun)
                    beam(
                        (0.946 * s, 0, 0.181),
                        (0.431 * s, 0, 0.319 if j == 1 else 0.923),
                        0.088,
                        gun,
                        0.012,
                    )
            for w in [-0.081, 0.081]:
                for t in sides:
                    box(
                        (x + 0.962 * t, y + w, 0.122), (0.114, 0.074, 0.24), iron, 0.007
                    )
            inner = airfoil(info, 1.027 if j == 1 else 1.197)
            strip(inner + [inner[0]], 0.159, 0.023, "Fce6c27", Y)
            for s in sides:
                k = 17 if s < 0 else 0
                corner = V(inner[k])
                q = (x + 0.823 * s, y, 0.208)
                beam(corner, q, (0.146, 0.029), "Fa95022", 0.005)
                box(q, (0.165, 0.229, 0.063), iron, 0.006)
                bolt((q[0], y, 0.244), 0.026, Z, steel)
    focus(
        "Cradle",
        "Both restraints and lined blocks can be removed as one transport kit.",
    )
    edit(
        "Blended a wide root tube into a cambered, twisting foil with a counter-swept tip. Recessed a real inner bulkhead, set 24 studs in the root flange and profiled the two timber rests against the lower skin"
    )


def loop_rail():
    # A one-turn helix connects two separate ends. These rails can receive a
    # vehicle at the front and return it to the back without a crossing.
    radius = 2.123
    height = 2.584
    pitch0 = 1.381
    rail = 0.387
    ramp = "Jcb332a"
    ocean = "1c6478"

    def track(a, r, u=0):
        return V((r * sin(a), pitch0 * (a / T - 0.5) + u, height - r * cos(a)))

    for s in sides:
        box((0, s * 0.972, 0.101), (4.661, 0.246, 0.202), ocean, 0.014)
        box((0, s * 0.972, 0.198), (4.617, 0.26, 0.039), steel, 0.007)
        box((s * 2.123, 0.0, 0.104), (0.215, 2.652, 0.208), ocean, 0.014)
        for t in sides:
            for u in sides:
                bolt((s * 2.12, t * 0.971 + 0.064 * u, 0.23), 0.029, Z, steel)
            box((s * 2.13, t * 1.214, 0.055), (0.408, 0.298, 0.11), gun, 0.021)
            for u in sides:
                bolt((s * 2.13 + u * 0.145, t * 1.216, 0.119), 0.034, Z, chrome)
        for k in [0, 1]:
            y = s * (0.318 + 0.636 * k)
            box((0, y, 0.102), (2.028, 0.193, 0.2), ocean, 0.016)
        box((s * 0.681, 0, 0.126), (0.184, 2.345, 0.188), ocean, 0.022)
    for j in [0, 1]:
        # Soles bridge to the box spine under the entry and exit.
        for i in range(3):
            a = (j * T) + (i - 1) * P / 14
            p = track(a, radius + 0.195)
            box(
                (p.x, p.y, (p.z + 0.121) * 0.5), (0.138, 0.649, p.z - 0.121), gun, 0.018
            )
    for s in sides:
        a = 0.988 if s > 0 else T - 0.988
        p = track(a, radius + 0.202)
        for t in sides:
            foot = (s * 2.121, t * 0.967, 0.194)
            beam(foot, p, (0.157, 0.184), ocean, 0.014)
            stick((s * 0.676, t * 0.967, 0.164), p, 0.056, ocean, n=8)
        cyl(p, 0.15, 0.473, gun, Y, n=12)
        for t in sides:
            bolt(p + V((0, t * 0.257, 0)), 0.063, Y, steel)
    angles = [(j - 5) * T / 112 for j in range(123)]
    for offset, r, w, c in [
        (-rail, radius, 0.059, ramp),
        (rail, radius, 0.059, ramp),
        (0, radius + 0.198, 0.092, ocean),
    ]:
        tube([track(a, r, offset) for a in angles], w, c, n=10)
        for a in [angles[0], angles[-1]]:
            p = track(a, r, offset)
            d = (track(a + 0.001, r, offset) - p).normalized()
            stick(p - 0.043 * d, p + 0.043 * d, w + 0.027, gun, n=12)
            socket(
                ("In" if a < 0 else "Out")
                + ("C" if offset == 0 else ("L" if offset < 0 else "R")),
                p,
            )
    for i in range(43):
        a = (i - 2) * P / 19
        pos = track(a, radius + 0.095)
        with at(pos, rot=(0, -a, 0)):
            box(O, (0.117, 1.022, 0.111), signal, 0.024)
            for s in sides:
                beam((0, 0, -0.102), (0, 0.409 * s, 0.004), (0.103, 0.07), gold, 0.008)
                disk((0, 0.491 * s, 0.006), 0.061, 0.056, brass, Y, n=10)
                disk((0, 0.531 * s, 0.006), 0.042, 0.027, lamp, Y, n=9)
        if i % 4 == 0:
            p = track(a, radius + 0.197)
            with at(p, rot=(0, -a, 0)):
                disk(O, 0.125, 0.133, gun, X, n=14)
                disk(O, 0.137, 0.044, brass, X, n=14)
    # A short single car rides on four wheels. The driving site slides along the
    # axis and turns the car once over the same distance as the track offset.
    with part("Travel", (0, 0, height)), part("Car", (0, -pitch0 * 0.5, height)), at(
        (0, -pitch0 * 0.5, height - radius)
    ):
        cx = 0.219
        d = radius - 0.059 - 0.109 - 0.0013
        cz = radius - sqrt(d * d - cx * cx)
        for s in sides:
            y = s * pitch0 * asin(cx / d) / T
            cyl((s * cx, y, cz), 0.047, 0.919, gun, Y, n=11)
            for t in sides:
                p = (s * cx, y + t * rail, cz)
                cyl(p, 0.109, 0.116, rubber, Y, n=18, b=0.008)
                disk((p[0], p[1] + t * 0.062, p[2]), 0.076, 0.029, chrome, Y, n=12)
                bolt((p[0], p[1] + t * 0.081, p[2]), 0.037, Y, gun)
        box((0, 0, 0.233), (0.624, 0.604, 0.151), gun, 0.018)
        press(
            O,
            [
                (0.245, 0.794, 0.724, 0.127),
                (0.279, 0.862, 0.816, 0.171),
                (0.417, 0.907, 0.829, 0.189),
                (0.454, 0.901, 0.799, 0.182),
            ],
            gloss("e89c26"),
        )
        for t in sides:
            with at((0, t * 0.366, 0)):
                poly(
                    [
                        (-0.381, 0.396),
                        (0.448, 0.394),
                        (0.493, 0.539),
                        (0.357, 0.676),
                        (0.212, 0.629),
                        (0.119, 0.52),
                        (-0.143, 0.523),
                        (-0.259, 0.713),
                        (-0.373, 0.712),
                    ],
                    0,
                    0.103,
                    gloss("f2ad25"),
                    F,
                )
                disk((0.021, t * 0.059, 0.382), 0.116, 0.031, red, Y, n=16)
                star((0.021, t * 0.078, 0.382), 0.088, white, 0.013, axis=Y)
            with at((0, 0.168 * t, 0.441)):
                box(
                    (-0.216, 0, 0.257),
                    (0.151, 0.317, 0.591),
                    gloss("a83732"),
                    0.051,
                    (0, -0.157, 0),
                    2,
                )
                box((-0.033, 0, 0.045), (0.321, 0.319, 0.123), wine, 0.036, k=2)
                tube(
                    [
                        (-0.169, -0.133, 0.338),
                        (-0.027, -0.133, 0.305),
                        (0.077, -0.104, 0.23),
                        (0.104, 0, 0.211),
                        (0.077, 0.104, 0.23),
                        (-0.027, 0.133, 0.305),
                        (-0.169, 0.133, 0.338),
                    ],
                    0.028,
                    ink,
                    n=8,
                )
        box((0.37, 0, 0.523), (0.18, 0.711, 0.217), gold, 0.044, k=2)
        for t in sides:
            disk((0.456, t * 0.206, 0.533), 0.076, 0.047, steel, X, n=14)
            disk((0.487, t * 0.206, 0.533), 0.052, 0.027, lamp, X, n=12)
        socket("CarSeat", (0, 0, 0.544))
    motion("Travel", "z", [-pitch0, 0], "slide")
    motion("Car", "z", [0, 360])
    note(drive_ratios={"Travel": {"Car": -360 / pitch0}})
    focus(
        "Travel",
        "Set 0 at the entry or -1.381 m at the exit. Car rotation follows automatically.",
    )
    edit(
        "Offset the two ends of the red coaster spiral and cross-braced the track on separate steel feet. Fitted a two-seat car with a linked axial slide and rotation so all four wheel treads follow the rails through a full circuit"
    )


from joinery import (
    rosewood,
    satinbrass,
    ivories,
    lacquer,
    plinth,
    timber_back,
    inset_panel,
)


def manual(p):
    # Five octaves plus the high C.
    with at(p):
        box((0, -0.135, -0.035), (1.543, 0.294, 0.066), walnut, 0.008)
        box((0, -0.119, 0.014), (1.454, 0.225, 0.029), ink, 0.004)
        for j, x in enumerate(row(36, 0.0395)):
            box((x, -0.143, 0.031), (0.0381, 0.247, 0.033), ivories, 0.003)
            if j % 7 in (0, 1, 3, 4, 5) and j < 35:
                box((x + 0.01975, -0.093, 0.064), (0.024, 0.145, 0.043), lacquer, 0.004)
        for s in sides:
            box((s * 0.747, -0.154, 0.038), (0.061, 0.263, 0.131), rosewood, 0.012)
            disk((s * 0.747, -0.282, 0.03), 0.017, 0.01, brass, n=10)
        box((0, -0.28, -0.021), (1.503, 0.012, 0.015), satinbrass, 0.001)
        box((0, -0.017, 0.052), (1.435, 0.03, 0.022), wine, 0.002)


def pipe_organ():
    # Ebonized recessed key desk with two raked manuals, two ranks of stops
    # on either cheek, and an arced pedalboard.
    plinth((0, 0.035, 0.104), 3.549, 1.319, 0.208, walnut)
    plinth((0, 0.051, 1.456), 3.644, 1.321, 0.156, rosewood, True)
    box((0, 0.077, 0.784), (3.282, 1.037, 1.276), walnut, 0.029)
    timber_back((0, 0.621, 0.776), 3.171, 1.266, chestnut, 9, 0.126)
    for s in sides:
        with at((s * 1.653, 0.047, 0.804), rot=(0, 0, s * P / 2)):
            inset_panel(O, 1.177, 1.227, rosewood, chestnut, b=0.103)
        with at((s * 1.516, -0.519, 0)):
            inset_panel((0, 0, 0.794), 0.347, 1.23, walnut, rosewood, b=0.133)
            for z in [0.23, 1.346]:
                box((0, -0.063, z), (0.268, 0.038, 0.059), satinbrass, 0.01)
            with at((0, -0.117, 0.801)):
                diamond = [(-0.096, 0), (0, -0.411), (0.096, 0), (0, 0.411)]
                poly(diamond, 0, 0.019, brass, F)
                disk(O, 0.068, 0.045, rosewood, Y, n=13)
                disk((0, -0.022, 0), 0.044, 0.026, gilt, Y, n=13)
        inset_panel(
            (s * 1.068, -0.549, 0.919), 0.48, 0.913, rosewood, "421f23", b=0.187
        )
        for i, x in enumerate([0.981, 1.165]):
            for j in range(5):
                z = 0.626 + 0.143 * j + 0.057 * i
                disk((s * x, -0.697, z), 0.042, 0.129, brass, n=10)
                disk((s * x, -0.765, z), 0.064, 0.058, ivories if j < 4 else red, n=14)
                disk((s * x, -0.796, z), 0.038, 0.009, walnut, Y, n=11)
                disk((s * x, -0.801, z), 0.029, 0.01, ivories if j < 4 else red, n=10)
    box((0, -0.554, 0.82), (1.719, 0.304, 1.094), rosewood, 0.023)
    box((0, -0.717, 0.958), (1.604, 0.084, 0.681), lacquer, 0.013)
    manual((0, -0.914, 0.839))
    manual((0, -0.771, 0.998))
    # Fretwork music desk, with a narrow slot along the ledge.
    with at((0, -0.791, 1.342), rot=(1.407, 0, 0)):
        outline = list(rim(1.213, 0.511, 0.086, 4))
        holes = [[(x, y) for x, y in oval(0, 0, 0.159, 0.182, 18)]]
        for s in sides:
            for x, h in [(0.268, 0.159), (0.393, 0.147), (0.514, 0.109)]:
                holes.append(oval(x * s, 0, 0.048, h, 12))
        cutout(outline, holes, 0.047, rosewood)
        ring(O, 0.129, 0.016, brass, Z, n=18, k=6)
        stick((-0.171, 0, 0), (0.171, 0, 0), 0.014, brass, n=7)
        stick((0, -0.189, 0), (0, 0.189, 0), 0.014, brass, n=7)
        ell(O, (0.049, 0.049, 0.022), gilt, n=9)
        box((0, -0.253, 0.051), (1.318, 0.051, 0.136), chestnut, 0.012)
    box((0, -0.846, 0.109), (1.632, 0.593, 0.087), walnut, 0.013)
    for i, x in enumerate(row(18, 0.084)):
        with at((x, -0.651, 0.184 + 0.037 * x * x), rot=(0.028, 0, -x * 0.127)):
            box((0, -0.247, 0), (0.073, 0.581, 0.079), beech, 0.011)
            if i % 7 in (0, 1, 3, 4, 5) and i < 17:
                box((0.041, -0.127, 0.068), (0.049, 0.263, 0.086), walnut, 0.009)

    # A three-towered prospect. Open crown, raised mouth shield, narrow foot
    # and retaining girdle on each front pipe.
    def metal_pipe(x, y, z, h, r, c, front):
        with at((x, y, z)):
            lathe(
                O,
                [
                    (r * 0.347, -0.086),
                    (r * 0.374, 0.046),
                    (r * 0.908, 0.163),
                    (r, 0.185),
                    (r, h - 0.046),
                    (r * 1.024, h - 0.027),
                    (r * 1.024, h),
                    (r * 0.812, h),
                    (r * 0.812, h - 0.183),
                ],
                c,
                14,
            )
            disk((0, 0, h - 0.144), r * 0.842, 0.019, pitch, Z, n=13)
            ring((0, 0, 0.18), r * 0.948, 0.011, satinbrass, n=14, k=6)
            if front:
                w = r * 0.598
                with at((0, -r * 0.933, 0.284)):
                    poly(
                        [
                            (-w, -0.079),
                            (w, -0.079),
                            (w, 0.057),
                            (0, 0.146),
                            (-w, 0.057),
                        ],
                        0,
                        0.023,
                        brass,
                        F,
                    )
                    flat_panel((0, -0.013, 0), w * 1.797, 0.095, 0.013, 0.011, pitch)
                    box((0, -0.027, -0.043), (w * 2, 0.025, 0.022), gilt, 0.005)

    for j, x in enumerate(row(19, 0.176)):
        h = 1.231 + 0.428 * cos(x * 4.171) + 0.406 * exp(-x * x * 3)
        metal_pipe(x, 0.368, 1.501, h, 0.081, steel, False)
    for j, x in enumerate(row(15, 0.213)):
        u = abs(j - 7)
        h = [2.168, 1.969, 1.636, 1.323, 1.129, 1.452, 1.726, 1.916][u]
        metal_pipe(
            x,
            -0.16 - 0.16 * cos(3.93 * x),
            1.532,
            h,
            0.103,
            brass if u > 1 and u < 6 else satinbrass,
            True,
        )
    for s in sides:
        for x, r in [(1.663, 1.972), (0.521, 1.672)]:
            turned(
                (s * x, -0.244, 1.498),
                [
                    (0.106, 0),
                    (0.119, 0.082),
                    (0.104, 0.129),
                    (0.079, 0.154),
                    (0.071, r - 0.194),
                    (0.11, r - 0.155),
                    (0.12, r - 0.104),
                    (0.089, r - 0.074),
                ],
                rosewood,
                14,
            )
            for z in [0.12, r - 0.186]:
                ring((s * x, -0.244, 1.498 + z), 0.099, 0.017, satinbrass, n=14, k=6)
            ell((s * x, -0.244, 1.481 + r), 0.099, satinbrass, n=11)
            tube(
                [
                    (s * x, -0.234, 1.437 + r),
                    (s * x, 0.078, 1.481 + r),
                    (s * x, 0.37, 1.316 + r),
                    (s * x, 0.464, 1.211 + r),
                    (s * x, 0.464, 1.434),
                ],
                0.044,
                walnut,
                n=8,
            )
    for z in [1.616, 2.161]:
        rail = [(x, -0.298 - 0.158 * cos(3.93 * x), z) for x in row(29, 0.121)]
        tube(rail, 0.023, satinbrass, n=7)
        for j in [0, 7, 14, 21, 28]:
            ell(rail[j], 0.04, gilt, n=9)
    edit(
        "Carved a three-towered rosewood organ with graduated open brass and pewter pipes. Recessed two 61-key manuals, twenty turned drawknobs, a radiating pedalboard and an openwork music stand"
    )
