"""Six metre retaining runs along local X. The negative Y face faces the road."""

from wayside import *


def wall_links(d, h):
    with at(rot=(0, 0, -P / 2)):
        barrier(width=d, height=h)


def pitching(x, y, z, width, thickness, h, c):
    with at((x, y, z)):
        b = min(0.043, 0.139 * h)
        levels = [(b, -h * 0.5), (0.002, -h * 0.5 + b), (0, h * 0.5 - b), (b, h * 0.5)]
        lifts = []
        for k, (gap, top) in enumerate(levels):
            lifts.append(
                [
                    (
                        u + rng().uniform(-0.013, 0.013),
                        v + rng().uniform(-0.021, 0.021),
                        top + rng().uniform(-0.009, 0.009),
                    )
                    for u, v in rim(width - 2 * gap, thickness - 2 * gap, 0.066, 1)
                ]
            )
        skin(lifts, fleck(c, 0.111), flat=True)


def golden_blocks():
    edit(
        "Hand-set battered sandstone courses with alternating returns, sloping joints, split arrises and a lighter cap. Opened low weep spouts above the footing and set short fragments of grass at two joints."
    )
    wall_links(1.183, 3.196)
    box((0, 0.129, 1.53), (5.99, 0.609, 3.047), "N987047", 0.023)
    for i in range(6):
        n = 5 + (i + 1) % 2
        joints = (
            [-3]
            + [-3 + k * 6 / n + rng().uniform(-0.269, 0.255) for k in range(1, n)]
            + [3]
        )
        for l, r in zip(joints, joints[1:]):
            pitching(
                (l + r) * 0.5,
                0.038 * i - 0.132,
                0.253 + i * 0.492,
                r - l - 0.028,
                1.088 - i * 0.042,
                0.484,
                rng().choice(["Nd8a568", "Nc5995c", "Ne7bd80", "Ncf9557"]),
            )
    for x in row(5, 1.2):
        pitching(x, 0.052, 3.071, 1.176, 1.013, 0.226, "Nefcd93")
    for x in (-1.623, 0.091, 2.13):
        with at((x, -0.658, 0.716), axes(F)):
            turned(
                O,
                [(0.139, -0.098), (0.13, 0.091), (0.093, 0.091), (0.093, -0.079)],
                "8e6e4f",
                12,
                closed=True,
            )
            disk((0, 0, 0.051), 0.096, 0.013, ink, Z, n=12)
    for x, z in [(-2.072, 0.62), (1.942, 2.941), (-0.262, 1.051)]:
        with at((x, -0.687 + z * 0.084, z - 0.171), (0.463, 0, 0.114)):
            verge_grass(O, 0.845, "93a643", z > 2)


def stone_basket():
    edit(
        "Filled two independently braced wire baskets with fractured rocks. Closed the rear and bottom mesh, inset the corner ties, capped the dividers and returned every wire at the edge for repeat use."
    )
    wall_links(0.92, 2.116)
    for x0 in (-1.496, 1.496):
        with at((x0, 0, 0)):
            for j in range(5):
                n = 6 + (j % 2)
                w = 2.781 / n
                for x in row(n, w):
                    for s in sides:
                        with at(
                            (x, s * 0.202, 0.219 + j * 0.395), scale=(w, 0.421, 0.404)
                        ):
                            rings = []
                            a = rng().uniform(-0.135, 0.135)
                            for z, b in [
                                (-0.5, 0.685),
                                (-0.254, 1.07),
                                (0.259, 1),
                                (0.549, 0.714),
                            ]:
                                rings.append(
                                    [
                                        (
                                            b * u
                                            + rng().uniform(-0.075, 0.075)
                                            + a * z,
                                            b * v + rng().uniform(-0.081, 0.081),
                                            z + rng().uniform(-0.112, 0.112),
                                        )
                                        for u, v in rim(0.988, 1.05, 0.264, 1)
                                    ]
                                )
                            skin(
                                rings,
                                fleck(
                                    rng().choice(
                                        [
                                            "947f70",
                                            "887972",
                                            "b79672",
                                            "af9989",
                                            "82665a",
                                            "70716c",
                                        ]
                                    ),
                                    0.166,
                                ),
                                flat=True,
                            )
            for s in sides:
                for t in sides:
                    box(
                        (1.441 * s, 0.482 * t, 1.052),
                        (0.077, 0.081, 2.101),
                        gunmetal,
                        0.009,
                    )
                    for h in (0.176, 1.069, 1.907):
                        box(
                            (s * 1.431, t * 0.492, h),
                            (0.113, 0.094, 0.142),
                            stainless,
                            0.009,
                        )
                        bolt((s * 1.431, 0.542 * t, h), 0.036, Y)
                for y in row(5, 0.243):
                    cyl((1.447 * s, y, 1.052), 0.014, 2.061, gunmetal, Z, n=5)
                for h in row(10, 0.218):
                    cyl((0, s * 0.486, 1.052 + h), 0.016, 2.892, stainless, X, n=5)
                    cyl((s * 1.446, 0, 1.052 + h), 0.019, 0.973, gunmetal, Y, n=5)
                for x in row(12, 0.227):
                    cyl((x, s * 0.487, 1.052), 0.017, 2.035, gunmetal, n=5)
                for h in (0.056, 2.037):
                    box((0, s * 0.48, h), (2.901, 0.068, 0.077), gunmetal, 0.011)
                    box((s * 1.444, 0, h), (0.078, 1.013, 0.081), gunmetal, 0.008)
            for h in (0.06, 2.064):
                for x in row(12, 0.227):
                    cyl((x, 0, h), 0.019, 0.982, stainless, Y, n=5)
                for y in (-0.163, 0.163):
                    cyl((0, y, h), 0.024, 2.911, gunmetal, X, n=6)
    for s in sides:
        for h in (0.197, 1.069, 1.909):
            box((0, 0.529 * s, h), (0.298, 0.06, 0.113), stainless, 0.012)
            for x in (-0.108, 0.108):
                bolt((x, s * 0.568, h), 0.041, Y, gunmetal)


def railway_crib():
    edit(
        "Alternated longitudinal sleepers with full-depth header beams. Banded the end grain, staggered coach bolts and exposed pieces of broken stone between courses. Left the face open enough to see the construction."
    )
    wall_links(1.391, 3.073)
    box((0, 0.09, 1.494), (5.994, 0.777, 2.937), darkbank, 0.022)
    for j in range(7):
        z = 0.143 + j * 0.442
        for s in sides:
            box(
                (0, s * 0.541, z), (5.988, 0.249, 0.252), fleck("Ba56036", 0.173), 0.022
            )
            if j < 6:
                for x in row(10, 0.561):
                    with at((x + rng().uniform(-0.093, 0.093), s * 0.371, z + 0.165)):
                        soft_rock(
                            O,
                            (0.339, 0.201, rng().uniform(0.178, 0.229)),
                            fleck("a28368", 0.226),
                        )
        for i, x in enumerate(row(4, 1.727)):
            if j != 6:
                with at((x, 0, z + 0.218)):
                    box(O, (0.244, 1.568, 0.224), fleck("Bc37a43"), 0.013)
                    for s in sides:
                        box((0, s * 0.749, 0), (0.263, 0.04, 0.236), gunmetal, 0.009)
                        disk((0, 0.782 * s, 0), 0.081, 0.041, "Bdf9a60", Y, n=10)
                        bolt((0, 0.81 * s, 0), 0.049, Y, gunmetal)
            elif j == 6:
                bolt((x, 0.518, z + 0.129), 0.08, Z)
                bolt((x, -0.518, z + 0.129), 0.08, Z)
    for x in row(4, 1.728):
        for s in sides:
            box((x + 0.233, s * 0.636, 1.511), (0.113, 0.116, 3.022), creosote, 0.013)
            for j in (0, 3, 6):
                h = 0.143 + j * 0.442
                box((x + 0.233, s * 0.697, h), (0.17, 0.036, 0.183), gunmetal, 0.009)
                bolt((x + 0.233, s * 0.721, h), 0.047, Y, stainless)
    for j, x in enumerate(row(15, 0.379)):
        soft_rock(
            (x, rng().uniform(-0.119, 0.124), 2.917),
            (
                rng().uniform(0.209, 0.311),
                rng().uniform(0.212, 0.449),
                rng().uniform(0.163, 0.248),
            ),
            fleck("92745c", 0.226),
        )
        if j % 4 == 1:
            verge_grass((x, 0.247, 2.966), 0.781, "929d47")


def poured_wall():
    edit(
        "Removed the face dots and bored real tapered tie positions through the panels. Added sloped buttresses, a continuous base, recessed pour joints and two drain slots in each bay."
    )
    wall_links(1.197, 3.807)
    box((0, -0.292, 0.124), (5.997, 1.682, 0.246), shadowstone, 0.017)
    for x in [-1.995, 0, 1.995]:
        with at((x, 0, 0.0), axes(F)):
            w = 0.989
            slots = [list(rim(0.241, 0.134, 0.051, n=3))]
            holes = [
                oval(q, z, 0.053, n=10)
                for q in (-0.568, 0.568)
                for z in (0.773, 1.724, 2.772, 3.416)
            ]
            for q in (-0.506, 0.506):
                holes.append([(q + u, 0.476 + v) for u, v in slots[0]])
            cutout(
                [(-w, 0.196), (w, 0.196), (w, 3.661), (-w, 3.661)],
                holes,
                0.594,
                fleck("Nb7b6ac"),
            )
            for q in (-0.568, 0.568):
                for z in (0.773, 1.724, 2.772, 3.416):
                    turned(
                        (q, z, 0.287),
                        [(0.087, 0), (0.083, 0.014), (0.057, 0.014), (0.053, 0)],
                        "N928b7c",
                        10,
                        closed=True,
                    )
            box((0, 3.701, 0), (1.978, 0.189, 0.752), kerbstone, 0.013)
    for x in row(4, 1.871):
        with at((x, 0, 0), SIDE):
            poly(
                [(-1.013, 0.168), (-0.27, 0.168), (-0.233, 3.615), (-0.401, 3.608)],
                0,
                0.281,
                "Nccc8b4",
            )
        box((x, -0.651, 0.266), (0.321, 0.817, 0.16), basin, 0.018)
        box((x, -0.251, 3.399), (0.364, 0.489, 0.419), basin, 0.011)
    for x in [-0.997, 0.997]:
        box((x, 0, 1.922), (0.067, 0.529, 3.446), gunmetal)


def breezeway():
    edit(
        "Opened the painted blind arches into a pair of walkable stone passages. Dressed the barrel vaults with keyed radial courses on both faces. Marked each passage and separated the abutments in the collision plan."
    )
    wall_links(1.058, 4.611)
    r = 1.09
    h = 2.734
    for s in sides:
        with at((s * 1.499, 0, 0)):
            contour = [(-1.498, 0), (-1.498, 4.437), (1.498, 4.437), (1.498, 0), (r, 0)]
            contour.extend(
                (r * cos(i * P / 20), h + r * sin(i * P / 20)) for i in range(21)
            )
            contour.append((-r, 0))
            poly(contour, 0, 0.867, "N946e5a", F)
            for t in sides:
                with at((0, t * 0.401, 0)):
                    keystones(r - 0.01, h, 0.31, 0.287, limestone, 13)
                    box((0, t * 0.058, 4.253), (2.984, 0.216, 0.127), kerbstone, 0.015)
                    for k in [-1, 1]:
                        for j in range(6):
                            box(
                                (k * 1.244, 0, 0.224 + j * 0.447),
                                (0.317, 0.299, 0.438),
                                fleck(limestone),
                                0.012,
                            )
                        box(
                            (k * 1.23, 0, h - 0.099),
                            (0.426, 0.381, 0.221),
                            limestone,
                            0.013,
                        )
            for j in range(13):
                a = (j + 0.5) * P / 13
                with at(
                    ((r + 0.027) * cos(a), 0, h + (r + 0.027) * sin(a)), rot=(0, -a, 0)
                ):
                    box(O, (0.082, 0.697, 0.251), fleck("N99796a"), 0.009)
            socket("East" if s > 0 else "West")
    for x in row(7, 0.857):
        pitching(x, 0, 4.478, 0.827, 1.167, 0.222, "Ndbc792")
    for x in [0, -2.769, 2.769]:
        box((x, 0, 0.181), (0.448, 1.191, 0.358), riverstone, 0.018)
    note(walks={"East": [1.962, 2.604], "West": [1.962, 2.604]})
    source.model.info["barrier"]["blocks"] = [
        [x, 0, 0.593 if x else 0.847, 2.707] for x in [0, -2.699, 2.699]
    ] + [[0, 2.707, 6, 1.907]]


def winter_cliff():
    edit(
        "Carved a windward lip across a blue ice cut. Carried the same end profile to both joints. Swirled separate compressed strata into the vertical face and grew tapering icicles under the overhang, with small drifts at ground level."
    )
    wall_links(1.817, 3.967)
    profile = [
        (0.986, -0.041),
        (-1.219, -0.041),
        (-1.216, 0.177),
        (-1.033, 0.401),
        (-0.798, 0.513),
        (-0.673, 0.866),
        (-0.695, 1.495),
        (-0.743, 1.684),
        (-0.655, 1.754),
        (-0.549, 2.472),
        (-0.667, 2.648),
        (-0.603, 2.742),
        (-0.771, 3.165),
        (-0.979, 3.273),
        (-1.047, 3.439),
        (-0.952, 3.701),
        (-0.45, 3.93),
        (0.321, 4.009),
        (0.849, 3.821),
        (1.066, 3.648),
    ]
    colors = [
        "6793af",
        "cde1f0",
        "f8fdff",
        "f1f9fe",
        "eaf8fe",
        "88bcdb",
        "80b5d3",
        "a7d9e9",
        "709dbc",
        "92bdd4",
        "b0deed",
        "73a5c4",
        "72a0c1",
        "a0c7dc",
        "e1f5f8",
        "effaff",
        "fffffc",
        "f1f8ff",
        "dfeff7",
        "a1c5d7",
    ]

    def ripple(x, j, y, z):
        t = x * P / 3
        d = sin(t)
        q = (
            0.081 * sin(4 * t + j * 0.089)
            + 0.128 * sin(2 * t + 0.33)
            + 0.044 * sin(6 * t)
            + 0.033 * sin(11 * t + j * 0.37)
        ) * d
        return (
            x,
            y + q,
            z
            + (
                0.298 * sin(2 * t + 0.59)
                + 0.129 * cos(4 * t - z * 0.286)
                + 0.017 * sin(t * 8)
            )
            * 0.239
            * z
            * d,
        )

    curves = []
    for i in range(33):
        x = (i / 16 - 1) * 2.998
        curves.append([ripple(x, j, y, z) for j, (y, z) in enumerate(profile)])
    off = len(source.model.active.c)
    # Section winding in the Y,Z plane is clockwise.
    surface([p + [p[0]] for p in curves], "Sd5eaf7", reverse=True)
    source.model.active.c[off:] = [
        pigment(fleck(col, 0.039))[1] for i in range(33) for col in colors + [colors[0]]
    ]
    for s in sides:
        far = curves[0 if s < 0 else -1]
        fs = source.tessellate_polygon([[V(v) for v in profile]])
        mesh(far, [f if s < 0 else f[::-1] for f in fs], "S9ecde0")
    for x in (-2.713, -2.221, -1.157, 0.178, 0.537, 1.967, 2.477):
        for j in range(rng().randint(2, 4)):
            q = x + 0.142 * j
            p = ripple(q, 14, -0.891, 3.486)
            with at(p):
                h = rng().uniform(0.373, 1.239)
                turned(
                    O,
                    [(0.009, -h), (0.058, -h * 0.543), (0.111, -0.154), (0.09, -0.031)],
                    "a8ddef",
                    n=7,
                    warp=lambda a, r, z, k: (
                        r * cos(a) + 0.021 * sin(z * 4),
                        r * sin(a) + 0.042 * z,
                        z,
                    ),
                )
    for j in range(23):
        x = rng().uniform(-2.713, 2.76)
        a, b, c = ripple(x, 2, -1.131, 0.076)
        soft_rock(
            (a, b, c),
            (
                rng().uniform(0.103, 0.201),
                rng().uniform(0.161, 0.28),
                rng().uniform(0.101, 0.374),
            ),
            fleck("dbeefb", 0.039),
        )


def storm_channel():
    edit(
        "Cut three deep culverts through a block wall. Seated radial collars and vertical bars inside them, shaded a continuous flowing catch channel and pinned small eddies to the outlet mouths."
    )
    wall_links(0.736, 2.492)
    with at(rot=axes(F)):
        cutout(
            [(-2.996, 0.003), (2.996, 0.003), (2.996, 2.336), (-2.996, 2.336)],
            [oval(x, 1.194, 0.482, n=24) for x in row(3, 1.846)],
            0.725,
            "N937c65",
        )
    for x in row(6, 0.999):
        box((x, 0, 2.401), (0.986, 0.887, 0.177), fleck(limestone), 0.019)
    box((0, -1.028, 0.159), (5.993, 1.517, 0.306), basin, 0.021)
    box((0, -1.729, 0.387), (5.99, 0.163, 0.256), shadowstone, 0.017)
    for x in row(5, 1.193):
        box((x, -1.728, 0.524), (1.176, 0.239, 0.131), kerbstone, 0.019)
    for x in row(3, 1.846):
        with at((x, -0.381, 1.194), rot=axes(F)):
            turned(
                O,
                [
                    (0.488, -0.751),
                    (0.502, 0.093),
                    (0.479, 0.161),
                    (0.421, 0.161),
                    (0.411, 0.094),
                    (0.411, -0.751),
                ],
                gunmetal,
                n=24,
                closed=True,
            )
            ring((0, 0, 0.156), 0.456, 0.052, "Mbd7848", Z, n=24, k=6)
            for i in range(12):
                a = P * i / 6
                bolt((0.45 * cos(a), 0.45 * sin(a), 0.194), 0.028, Z, brass)
            for j in row(5, 0.143):
                box(
                    (j, 0, 0.046),
                    (0.044, 2 * sqrt(0.418**2 - j * j), 0.07),
                    stainless,
                    0.01,
                )
            for j in sides:
                box((0, j * 0.146, 0), (0.811, 0.051, 0.053), gunmetal, 0.006)
            arc(O, 0.591, 0.112, riverstone, 0, P, Z, 15, 5)
        with at((x, -0.618, 0.452)):
            for j in range(3):
                with at((0, 0, 0.009 * j), scale=(1, 0.467, 1)):
                    arc(
                        O,
                        0.31 + 0.166 * j,
                        0.016,
                        "a3e2de",
                        -0.922 * P,
                        -0.087 * P,
                        Z,
                        10,
                        5,
                    )
    rows = []
    for j in range(7):
        y = -1.73 + 0.231 * j
        rows.append(
            [
                (
                    x,
                    y,
                    0.43
                    + 0.021 * sin(x * 6 + j * 0.652)
                    + 0.009 * sin(x * 11.528 - j * 1.248),
                )
                for x in row(37, 0.1665)
            ]
        )
    surface(rows, "37949c")
    for j in range(16):
        x, y = rng().uniform(-2.643, 2.617), rng().uniform(-1.568, -0.523)
        step = (y + 1.73) / 0.231
        z = (
            0.433
            + 0.021 * sin(x * 6 + step * 0.652)
            + 0.009 * sin(x * 11.528 - step * 1.248)
        )
        with at((x, y, z), rot=(0, 0, 0.222)):
            ell(O, (rng().uniform(0.079, 0.276), 0.024, 0.017), "7ec5c3", n=7, m=3)


def wire_net():
    edit(
        "Draped a diamond cable mesh over a battered rock face. Used the same height field for ropes and anchor plates, returned the cables to real caps, and cut rough mineral seams and low ledges into both sides of the rock."
    )
    wall_links(1.378, 5.357)

    def relief(x, z):
        return (
            -0.712
            + 0.084 * z
            - 0.109 * sin(2.2 * x + 0.726 * z)
            - 0.173 * cos(z * 1.762 - 0.814 * x)
            - 0.07 * cos(x * 3.355 + 0.826 * z)
        )

    def face(x, z):
        return V((x, relief(x, z) - 0.158, z))

    # A common front grid follows the cable envelope. The return has larger planes.
    rows = []
    for j in range(14):
        z = -0.193 + 0.431 * j
        points = []
        for i, x in enumerate(row(16, 0.398)):
            u = x if i in (0, 15) else x + rng().uniform(-0.086, 0.073)
            v = z + (
                rng().uniform(-0.131, 0.131)
                if j < 13
                else 0.381 + 0.311 * sin(x * 1.787) - 0.144 * cos(x * 2.938)
            )
            points.append((u, relief(u, v) + rng().uniform(-0.024, 0.106), v))
        rows.append(points)
    for j in range(13):
        for i in range(15):
            p = [rows[j][i], rows[j][i + 1], rows[j + 1][i + 1], rows[j + 1][i]]
            facet(
                p,
                [(0, 1, 2), (0, 2, 3)],
                fleck(
                    [
                        "908575",
                        "847868",
                        "8b7c6d",
                        "746862",
                        "a4907e",
                        "8a7766",
                        "766860",
                    ][j // 2],
                    0.09,
                ),
            )
    back = [
        [(x, 0.814 + 0.075 * cos(x * 3.885 + z * 0.332), z) for x, y, z in line]
        for line in rows
    ]
    surface(back, "N807162", reverse=True)
    for j in (0, -1):
        surface([rows[j], back[j]], "Nac9785" if j else darkbank, reverse=j == 0)
        surface([[a[j], b[j]] for a, b in zip(rows, back)], "N887962", reverse=j == 0)
    for s in sides:
        for j in range(-18, 19):
            x = j * 0.523
            a = max(0.182, -s * x - 2.841)
            b = min(5.062, -s * x + 2.841)
            if b - a < 0.021:
                continue
            tube(
                [
                    face(x + s * z, z) + V((0, 0.008 * s, 0))
                    for z in [
                        a + (b - a) * j / ceil((b - a) * 3.412)
                        for j in range(ceil((b - a) * 3.412) + 1)
                    ]
                ],
                0.018,
                gunmetal,
                n=5,
            )
        z = 0.182 if s < 0 else 5.062
        tube([face(x, z) for x in row(21, 0.2841)], 0.061, stainless, n=7)
    for x in row(3, 2.841):
        tube([face(x, 0.182 + 4.88 * j / 18) for j in range(19)], 0.068, stainless, n=8)
        for z in [0.182, 1.913, 3.581, 5.062]:
            with at(face(x, z)):
                disk((0, 0.117, 0), 0.074, 0.618, gunmetal)
                box(O, (0.208, 0.163, 0.216), stainless, 0.027, (0, 0.796, 0))
                disk((0, -0.113, 0), 0.091, 0.133, iron_blue, n=6)
                disk((0, -0.184, 0), 0.054, 0.081, brass, n=6)
    for j, (x, y, w, h) in enumerate(
        [
            (-2.261, -0.821, 1.089, 0.938),
            (-1.53, -1.035, 0.611, 0.634),
            (-1.829, -1.28, 0.839, 0.348),
            (-0.948, -0.981, 0.563, 0.251),
            (0.821, -1.023, 0.437, 0.438),
            (1.61, -1.071, 1.17, 0.631),
            (2.196, -0.947, 0.977, 0.943),
        ]
    ):
        schist(
            (x, y, -0.063),
            (w, 0.753, h),
            fleck("887364", 0.147),
            0.278 * j,
            0.143 * cos(j * 1.226),
        )
        if j % 2:
            verge_grass((x + 0.153, y - 0.196, 0.141), 1.166, "959345")
    for j in range(12):
        x = -2.731 + j * 0.476
        if -0.816 < x < 0.75:
            continue
        soft_rock((x, -1.313, 0.021), (0.192, 0.211, 0.206), fleck("8e7561", 0.189))
