"""Painted reliefs pinned to the dispatch wall. The artwork uses ordinary meshes."""

from breakroom import *
from service import fasten

parchment = "ffebbf"
redink = "bd4a31"
oceanink = "35536c"
night = "293747"
pic_names = ["Goldfish", "Bear", "Magnet", "List"]
inks = ["c23526", "2f64a3", "dca339", "b54029"]
picture_positions = [
    (-0.586, 0.399, -0.104),
    (0.549, 0.401, 0.094),
    (-0.314, -0.394, 0.059),
    (0.671, -0.368, 0.092),
]


# Coordinates on each postcard are local XY. Local Z is depth from the paper.
def painted(points, c, z=0.02, d=0.006):
    high = z + d * 0.5
    low = -0.004 if z <= 0.184 else z - 0.031
    poly(points, (high + low) * 0.5, high - low, c)


def dash(path, c, z=0.025, w=0.015, d=0.008):
    high = z + d * 0.5
    low = -0.002 if z < 0.19 else z - 0.049
    strip(
        [(x, y, (high + low) * 0.5) for x, y in path],
        w,
        high - low,
        c,
        [
            V((0, 0, 1))
            .cross(
                V((*path[min(k + 1, len(path) - 1)], 0)) - V((*path[max(k - 1, 0)], 0))
            )
            .normalized()
            for k in range(len(path))
        ],
    )


def ink_drop(x, y, w, h, c, z=0.02, n=12):
    painted(oval(x, y, w, h, n), c, z, 0.008)


def lake():
    # A glass corner and the waterline frame a three-quarter fan-tailed fish.
    painted(
        [(-1.066, 0.484), (1.07, 0.552), (0.918, -0.662), (-0.936, -0.655)], "2b6277"
    )
    painted(
        [(-0.95, 0.342), (0.958, 0.391), (0.86, -0.536), (-0.862, -0.52)],
        "368ba0",
        0.027,
        0.013,
    )
    painted(
        [
            (-0.95, 0.342),
            (0.958, 0.391),
            (0.871, 0.103),
            (0.544, 0.093),
            (0.1, 0.146),
            (-0.449, 0.123),
            (-0.901, 0.087),
        ],
        "52b8bb",
        0.037,
        0.01,
    )
    for j, (x, y) in enumerate(
        [(-0.647, 0.19), (-0.719, 0.293), (-0.643, 0.394), (0.621, 0.192)]
    ):
        ring((x, y, 0.051), 0.048 if j % 2 == 0 else 0.033, 0.011, "daf6dc", n=10, k=4)
    painted(
        [
            (-0.905, -0.379),
            (-0.56, -0.489),
            (-0.287, -0.446),
            (0.244, -0.527),
            (0.623, -0.366),
            (0.883, -0.429),
            (0.873, -0.568),
            (-0.884, -0.552),
        ],
        "deb772",
        0.052,
        0.014,
    )
    for x in (-0.741, 0.724):
        for j in range(3):
            with at(
                (x + (j - 1) * 0.085, -0.478, 0),
                (0, 0, (j - 1) * 0.493),
                scale=(0.7, 0.707 + 0.341 * (j == 1), 1),
            ):
                painted(
                    [
                        (-0.044, -0.024),
                        (-0.061, 0.183),
                        (0.047, 0.572),
                        (0.085, 0.268),
                        (0.043, 0.052),
                    ],
                    ["7cbb49", "b1c844", "639856"][j],
                    0.069,
                    0.014,
                )
    for x, y, z in [
        (-0.507, -0.488, 0.081),
        (0.432, -0.469, 0.088),
        (0.222, -0.501, 0.066),
    ]:
        ink_drop(x, y, z, z * 0.62, cream, 0.067)
    # Fins in front of the water, the nearer lobe casts a small shadow.
    with at((0.018, -0.074, 0), rot=(0, 0, 0.138)):
        painted(
            [
                (0.168, 0.081),
                (0.41, 0.216),
                (0.573, 0.381),
                (0.641, 0.36),
                (0.617, 0.161),
                (0.537, 0.019),
                (0.664, -0.194),
                (0.609, -0.26),
                (0.382, -0.177),
                (0.188, -0.061),
            ],
            "e05c25",
            0.078,
            0.037,
        )
        painted(
            [
                (0.253, 0.041),
                (0.479, 0.188),
                (0.591, 0.317),
                (0.563, 0.146),
                (0.481, 0.031),
                (0.556, -0.087),
                (0.579, -0.204),
                (0.39, -0.134),
            ],
            "ffbb38",
            0.102,
            0.016,
        )
        painted(
            [
                (-0.117, 0.154),
                (-0.017, 0.33),
                (0.166, 0.381),
                (0.147, 0.269),
                (0.246, 0.198),
                (0.201, 0.124),
            ],
            "e46c23",
            0.075,
            0.031,
        )
        ell((-0.11, 0, 0.092), (0.494, 0.278, 0.047), "f68920", n=19, m=8)
        painted(
            [
                (-0.564, -0.079),
                (-0.314, -0.151),
                (0.031, -0.151),
                (0.191, -0.093),
                (0.063, -0.202),
                (-0.124, -0.253),
                (-0.36, -0.211),
            ],
            "ffbd48",
            0.132,
            0.012,
        )
        ink_drop(-0.373, 0.054, 0.112, 0.121, ivory, 0.146, 17)
        ink_drop(-0.392, 0.064, 0.064, 0.079, night, 0.154, 14)
        ink_drop(-0.423, 0.093, 0.017, 0.022, white, 0.16, 8)
        dash(
            [(-0.571, -0.068), (-0.514, -0.087), (-0.477, -0.056)],
            "853c28",
            0.143,
            0.016,
        )
        painted(
            [
                (-0.097, -0.025),
                (0.038, 0.004),
                (0.166, -0.051),
                (0.091, -0.116),
                (-0.026, -0.128),
            ],
            "e25620",
            0.145,
            0.017,
        )
        for x, y in [(0, 0.151), (0.129, 0.094), (0.221, 0.033)]:
            ink_drop(x, y, 0.024, 0.029, "ffcf67", 0.141, 8)
    for pts in [
        [(-1.059, 0.518), (-0.937, -0.628), (0.919, -0.636), (1.037, 0.556)],
        [(-1.126, 0.542), (1.126, 0.593)],
    ]:
        dash(pts, "343f48", 0.181, 0.067, 0.028)
    dash([(-1.043, 0.501), (0.997, 0.548)], "dbe9ca", 0.202, 0.02)
    dash([(-0.976, -0.254), (-0.913, 0.213)], "b1e0cd", 0.204, 0.017)


def alpine_postcard():
    painted(
        [
            (-1.127, 0.006),
            (-0.668, 0.569),
            (-0.383, 0.271),
            (-0.083, 0.512),
            (0.188, 0.221),
            (0.457, 0.411),
            (1.116, 0.074),
            (1.123, -0.644),
            (-1.121, -0.644),
        ],
        "619379",
        0.025,
        0.012,
    )
    painted(
        [
            (-0.923, 0.297),
            (-0.668, 0.569),
            (-0.408, 0.291),
            (-0.591, 0.364),
            (-0.619, 0.292),
            (-0.743, 0.417),
        ],
        "d9e5ba",
        0.037,
        0.012,
    )
    for x, y, s in [
        (-0.94, -0.081, 0.818),
        (-0.69, -0.117, 0.537),
        (0.931, -0.143, 0.585),
    ]:
        with at((x, y, 0), scale=(s, s, 1)):
            painted(
                [
                    (-0.2, 0),
                    (-0.092, 0.223),
                    (-0.151, 0.241),
                    (0, 0.62),
                    (0.136, 0.235),
                    (0.101, 0.231),
                    (0.207, 0),
                ],
                "215854",
                0.043,
                0.016,
            )
    painted(
        [
            (-1.132, -0.089),
            (-0.477, 0.032),
            (0.249, -0.041),
            (0.46, -0.083),
            (1.132, 0.073),
            (1.128, -0.71),
            (-1.132, -0.71),
        ],
        "a1b444",
        0.06,
        0.023,
    )
    ink_drop(0.079, -0.451, 0.907, 0.17, "6c813c", 0.08, 22)
    for x in (-0.958, -0.876, 0.79, 0.867, 1.01):
        ink_drop(
            x, -0.342 + x * 0.05 + sin(x * 127) * 0.134, 0.032, 0.029, cream, 0.092, 7
        )
    # A resting animal, folded paws and a compressed cheek.
    ell((-0.093, -0.151, 0.092), (0.707, 0.405, 0.046), "985033", n=17, m=9)
    ink_drop(-0.661, -0.24, 0.178, 0.188, "844331", 0.114)
    ink_drop(-0.679, -0.31, 0.149, 0.128, "995433", 0.119)
    ink_drop(-0.194, -0.296, 0.244, 0.154, "773628", 0.126)
    ink_drop(-0.222, -0.311, 0.208, 0.12, "995136", 0.136)
    for x in (0.123, 0.629):
        ink_drop(x, 0.048, 0.127, 0.14, "9a5130", 0.133, 13)
        ink_drop(x, 0.037, 0.081, 0.083, "663025", 0.14, 11)
        ink_drop(x + 0.066, -0.396, 0.158, 0.124, "7a3825", 0.138, 13)
    ell((0.38, -0.186, 0.146), (0.36, 0.298, 0.05), "b1633c", n=18, m=8)
    ink_drop(0.463, -0.298, 0.174, 0.128, "e4b06f", 0.195, 16)
    ink_drop(0.478, -0.255, 0.087, 0.053, "3c2924", 0.205, 13)
    for x in [0.298, 0.571]:
        dash(
            [
                (x - 0.061, -0.144),
                (x - 0.026, -0.172),
                (x + 0.021, -0.173),
                (x + 0.053, -0.148),
            ],
            "472622",
            0.204,
            0.022,
        )
    dash([(0.45, -0.332), (0.489, -0.361), (0.538, -0.321)], "653729", 0.207, 0.014)
    for j in range(3):
        with at(
            (0.246 + 0.237 * j, 0.172 + 0.128 * j, 0),
            rot=(0, 0, 0.206 - j * 0.177),
            scale=(0.137 + j * 0.044, 0.137 + j * 0.044, 1),
        ):
            dash(
                [(-0.41, 0.474), (0.383, 0.474), (-0.409, -0.47), (0.436, -0.47)],
                "fff8e7",
                0.062,
                0.217,
                0.01,
            )


def field_magnet():
    for x, y in [(-0.802, 0.413), (0.61, -0.431)]:
        ink_drop(x, y, 0.253, 0.083, "dce4d5", 0.02)
        for k, u in enumerate([0.026, -0.097]):
            ink_drop(x + u, y + 0.076, 0.101, 0.084, "dce4d5", 0.026 + k * 0.005)
    for x, y, a in [
        (0.585, 0.241, 0.49),
        (0.747, 0.022, 0.059),
        (0.661, -0.187, -0.468),
        (-0.689, 0.27, 2.89),
        (-0.53, 0.454, 2.328),
    ]:
        with at((x, y, 0), rot=(0, 0, a)):
            painted(
                [(0, -0.026), (0.29, -0.063), (0.297, 0.072), (0, 0.021)],
                "ffda41",
                0.062,
            )
    with at((-0.094, -0.007, 0), rot=(0, 0, -0.693)):
        # Outer red arch, lighter bevel following its inside, steel pole faces.
        for j, (h, c) in enumerate([(0.021, "742932"), (0.082, "df3a2a")]):
            outline = (
                [(0.511, -0.562)]
                + [
                    (0.511 * cos(t * P / 18), 0.121 + 0.511 * sin(t * P / 18))
                    for t in range(19)
                ]
                + [(-0.511, -0.562), (-0.22, -0.562)]
                + [
                    (0.22 * cos(t * P / 18), 0.121 + 0.22 * sin(t * P / 18))
                    for t in range(18, -1, -1)
                ]
                + [(0.22, -0.562)]
            )
            painted(outline, c, h, 0.065)
        for s in sides:
            box((0.365 * s, -0.489, 0.071), (0.293, 0.273, 0.143), gun, 0.013)
            box((0.365 * s, -0.462, 0.142), (0.29, 0.208, 0.015), chrome, 0.005)
            box((0.365 * s, -0.353, 0.115), (0.291, 0.039, 0.044), ivory, 0.004)
        arc((0, 0.129, 0.111), 0.441, 0.024, "ff7350", 0.347, 2.819, Z, 11, 5)
        box((-0.458, -0.091, 0.114), (0.04, 0.354, 0.019), "ff785a", 0.006)
    painted(
        [(-0.836, -0.344), (-0.65, -0.14), (-0.481, -0.293), (-0.699, -0.427)],
        "2e425e",
        0.081,
        0.04,
    )
    for j in range(3):
        box(
            (-0.774 + j * 0.148, -0.529, 0.037),
            (0.139, 0.068, 0.079),
            gun,
            0.009,
            (0, 0, j * 0.217 - 0.37),
        )


def thumbtack(p, c):
    with at(p):
        cyl((0, 0, 0.009), 0.012, 0.02, oil, b=0, n=9)
        lathe(
            O,
            [
                (0.037, 0.014),
                (0.041, 0.018),
                (0.037, 0.026),
                (0.019, 0.03),
                (0.017, 0.049),
                (0.041, 0.054),
                (0.043, 0.063),
                (0.038, 0.07),
            ],
            gloss(c),
            13,
        )


def card(i, child=False):
    if not child:
        edit(
            [
                "Painted the aquarium as a shallow relief with a waterline, fin lobes, reeds, bubbles and a glazed corner. Set a separate ruby pin into its paper border.",
                "Painted a sleeping bear on an alpine pasture in layered ochres. Folded paws sit under its cheek, with a pushed-in blue drawing pin above.",
                "Rebuilt the horseshoe magnet illustration with painted pole faces, loose iron scraps, a cream margin and a yellow-headed tack.",
            ][i]
        )
    with at(rot=(P / 2, 0, 0)):
        flat_panel((0, 0, 0.008), 0.913, 0.676, 0.016, 0.012, "f9e5bd", Z, n=2)
        flat_panel(
            (0, 0.005, 0.018),
            0.817,
            0.504,
            0.006,
            0.006,
            ["70c6d3", "83bdb3", "67aacc"][i],
            Z,
            n=2,
        )
        with at((0, 0.005, 0.02), scale=(0.353, 0.346, 0.203)):
            [lake, alpine_postcard, field_magnet][i]()
        box((0.0, -0.295, 0.018), (0.708, 0.003, 0.007), sand, 0)
        for x in row(3, 0.036):
            box(
                (x - 0.343, -0.298, 0.019),
                (0.019, 0.021, 0.006),
                inks[i],
                0.001,
                (0, 0, -0.19),
            )
        if child:
            thumbtack((0, 0.307, 0.016), inks[i])
        else:
            socket("Back")
            socket("Hole", (0, 0.307, 0.016))
            with part("Pin", (0, 0.307, 0.016)):
                thumbtack((0, 0.307, 0.016), inks[i])
    if not child:
        motion("Pin", "z", [0, 0.115], "slide")


def fish_ticket():
    card(0)


def bear_ticket():
    card(1)


def magnet_ticket():
    card(2)


def docket(child=False):
    if not child:
        edit(
            "Cut a torn margin across a carbon-copy work slip. Four individually hideable check marks sit beside hand-ruled entries, a red clip and a small stamped route number."
        )
    with at(rot=(P / 2, 0, 0)):
        loop = (
            [(-0.275, -0.308), (-0.249, -0.318)]
            + [
                (j * 0.019, -0.313 + rng().uniform(-0.012, 0.011))
                for j in range(-12, 13)
            ]
            + [(0.274, -0.303), (0.274, 0.322), (-0.274, 0.322)]
        )
        poly(loop, 0.005, 0.01, "ffe5ad")
        box(
            (0.013, 0.003, 0.012),
            (0.541, 0.618, 0.007),
            "fff0c9",
            0.002,
            (0, 0, -0.022),
        )
        box((-0.174, 0.229, 0.017), (0.116, 0.023, 0.005), redink, 0.001)
        box((0.036, 0.224, 0.017), (0.198, 0.006, 0.005), redink, 0)
        digits((0.191, 0.224, 0.017), "17", 0.051, redink, Z)
        for j in range(4):
            y = 0.106 - j * 0.105
            with at((-0.158, y, 0.017)):
                for s in sides:
                    box((0.032 * s, 0, 0), (0.006, 0.068, 0.004), umber, 0)
                    box((0, 0.032 * s, 0), (0.063, 0.005, 0.004), umber, 0)
                if j <= 1 or not child:

                    def check():
                        dash(
                            [(-0.026, 0.003), (-0.004, -0.021), (0.046, 0.043)],
                            pine,
                            0.008,
                            0.015,
                            0.013,
                        )

                    if not child:
                        with part("Tick_" + str(j)):
                            check()
                    else:
                        check()
            for x, w in [
                (-0.024, 0.098),
                (0.071, 0.062),
                (0.151, [0.072, 0.043, 0.085, 0.021][j]),
            ]:
                box(
                    (x, y + 0.008, 0.017),
                    (w, 0.01, 0.005),
                    "7e6354",
                    0.001,
                    (0, 0, 0.042 * cos(x * 15 + j)),
                )
            box((0.024, y - 0.019, 0.017), (0.187, 0.006, 0.005), "ae917c", 0)
        thumbtack((0.016, 0.279, 0.015), redink)
        if not child:
            socket("Back")
            socket("Hole", (0.016, 0.279, 0.016))


def job_board():
    edit(
        "Joined the oak frame on mitres, routed a chalk ledge and pinned four replaceable reliefs in the order of the garage sketch. Each picture has a matching empty socket behind it."
    )
    w, h = 2.603, 1.915
    socket("Wall", (0, 0.074, 0))
    box((0, 0.039, 0), (w - 0.046, 0.069, h - 0.051), walnut, 0.007)
    box((0, 0.012, 0), (w - 0.169, 0.024, h - 0.171), board("b07946"), 0.005)
    for s in sides:
        with at(scale=(s, 1, s)):
            r = w / 2
            u = h / 2
            poly(
                [(r - 0.124, u - 0.124), (r, u), (r, -u), (r - 0.124, -u + 0.124)],
                0.012,
                0.147,
                beech,
                F,
            )
            poly(
                [(-r, u), (-r + 0.124, u - 0.124), (r - 0.124, u - 0.124), (r, u)],
                0.012,
                0.147,
                maple,
                F,
            )
            box((r - 0.124, -0.056, 0), (0.023, 0.059, h - 0.233), walnut, 0.005)
            box((0, -0.056, u - 0.124), (w - 0.242, 0.054, 0.022), walnut, 0.005)
            for t in sides:
                disk((r - 0.061, -0.09, t * (u - 0.059)), 0.019, 0.017, brass, n=11)
    box((0, -0.094, -0.912), (2.69, 0.233, 0.07), beech, 0.013)
    box((0, -0.197, -0.871), (2.668, 0.031, 0.04), walnut, 0.007)
    for x, c in ((-0.693, white), (0.904, cream)):
        cyl((x, -0.126, -0.855), 0.023, 0.178, c, X, n=10)
    # Pinning angles use Godot +Z. The same positions accept the loose cards.
    slots = {}
    for i, (x, z, a) in enumerate(picture_positions):
        p = (x, -0.00035, z)
        k = pic_names[i]
        socket(k, p)
        with part(k, p), at(p, (0, -a, 0)):
            if i == 3:
                docket(True)
            else:
                card(i, True)
        slots[k] = dict(id=460 + i, roll=round(degrees(a), 5))
    note(illustrations=slots)


def job_list():
    docket()


def ledger():
    edit(
        "Crowned the two page blocks into a sewn leather gutter. Ruled the day columns, charted a winding delivery route, marked three stops and left a ribbon between the pages."
    )
    socket("Base")
    for s in sides:
        with at(scale=(s, 1, 1)):
            flat_panel((0.152, 0, 0.012), 0.297, 0.429, 0.024, 0.017, "F833135", Z, n=3)
            box((0.151, 0, 0.032), (0.285, 0.41, 0.026), sand, 0.004)
            for j in range(2):
                box((0.153, 0, 0.034 + 0.007 * j), (0.283, 0.411, 0.004), ivory, 0.001)

            def leaf(u, v, offset=0.0):
                return (
                    0.014 + 0.27 * u,
                    0.197 * v,
                    0.046 + 0.024 * sin(u * P * 0.889) + 0.004 * v + offset,
                )

            surface(
                [[leaf(i / 12, t) for i in range(13)] for t in [-1.0, 1.0]],
                "fff0d1",
                back="ebcc8f",
                thickness=0.004,
            )
            if s > 0:
                for j in range(12):
                    v = 0.788 - 0.146 * j
                    mesh(
                        [
                            leaf(i / 10, t, 0.00051)
                            for t in (v - 0.011, v + 0.011)
                            for i in range(1, 10)
                        ],
                        [(i, i + 1, i + 10, i + 9) for i in range(8)],
                        oceanink if j else redink,
                    )
                for u in (0.227, 0.667, 0.788):
                    strip(
                        [leaf(u, t, 0.001) for t in [-0.881, 0.823]],
                        0.003,
                        0.0004,
                        "cb8054",
                        X,
                    )
                for j in (1, 2, 4, 5, 8, 9):
                    color = redink if j == 4 else blue
                    v = 0.854 - 0.146 * j
                    u = 0.257
                    for b in range(j % 3 + 1):
                        strip(
                            [
                                leaf(t, v + 0.01 * sin(t * 48), 0.0011)
                                for t in (u, u + 0.047, u + 0.077)
                            ],
                            0.005,
                            0.0035,
                            color,
                            Y,
                        )
                        u += 0.105
            else:
                path = [
                    (0.097, 0.057),
                    (0.235, 0.499),
                    (0.379, 0.594),
                    (0.449, 0.551),
                    (0.552, 0.001),
                    (0.794, -0.269),
                    (0.758, -0.614),
                    (0.587, -0.723),
                ]
                tube([leaf(k, j, 0.003) for k, j in path], 0.0055, redink, n=6)
                for x, y in path[::3]:
                    disk(leaf(x, y, 0.004), 0.022, 0.006, toolyellow, Z, n=12)
                    disk(leaf(x, y, 0.008), 0.009, 0.005, umber, Z, n=8)
                for j in range(4):
                    u = 0.653 + 0.036 * j
                    strip(
                        [
                            leaf(u, t, 0.0012)
                            for t in (0.48 + 0.107 * sin(j * 1.45), 0.793)
                        ],
                        0.006,
                        0.0032,
                        pine,
                        X,
                    )
    cyl((0, 0, 0.022), 0.019, 0.421, "823737", Y, n=11)
    strip(
        [
            (0, 0.196, 0.04),
            (0, 0.02, 0.043),
            (-0.003, -0.196, 0.041),
            (-0.029, -0.219, 0.033),
            (-0.056, -0.243, 0.023),
        ],
        0.021,
        0.006,
        "Fc5402b",
    )
    socket("Page", (0.158, -0.041, 0.083))
