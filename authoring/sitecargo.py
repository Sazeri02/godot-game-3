"""Construction deliveries. Roof tiles, exposed timber, plant and heavy sections."""

from forms import *
from fieldwork import skid, walnut, chestnut, beech, cloth

oxide = "aa4a35"
concrete = "b5ada3"
hem = "276f72"
canvas = "dfb575"
safety = "e78a20"
speedwell = "3a6e90"


def rated_band(x, d, top, bottom=0.096, width=0.046, c=hem, r=0.027, corner=True):
    """Full tie around the lifted pallet boards. Thin seal at the facing join."""
    m = (top + bottom) / 2
    front = -d / 2
    mid = m + 0.061
    path = [(x, y, z + m) for z, y in rim(top - bottom + 0.008, d + 0.009, r, 5)]
    strip(path + [path[0]], width, 0.007, cloth(c))
    for s in sides:
        tube(
            [(x + s * width * 0.416, y, z) for a, y, z in path],
            0.0038,
            cloth(tone(c, 1.36)),
            5,
            loop=True,
        )
        if corner:
            box((x, -s * front * 0.969, top - 0.001), (0.121, 0.091, 0.011), gun, 0.003)
            box((x, -s * front, top - 0.041), (0.118, 0.015, 0.083), gun, 0.004)
    with at((x, front - 0.009, mid)):
        box(O, (width + 0.021, 0.024, 0.083), steel, 0.006)
        for z in [0.026, -0.026]:
            box((0, -0.014, z), (width + 0.011, 0.008, 0.012), iron, 0.003)
            for t in sides:
                disk((0.012 * t, -0.017, z), 0.004, 0.009, brass, Y, n=6)


def docket(p, w, h, qty, c=ink):
    with at(p):
        flat_panel(O, w, h, 0.01, 0.011, ivory, n=2)
        digits((w * 0.174, -0.007, -0.001), str(qty), h * 0.595, c)
        for i in range(7):
            box(
                (w * (-0.414 + i * 0.04), -0.006, 0),
                (w * (0.027 if i in (1, 3, 6) else 0.012), 0.004, h * 0.618),
                c,
                0,
            )


def fired_bricks():
    skid(1.372, 1.386, 8, label=25)
    for k in range(6):
        with at((0, 0, 0.205 + k * 0.13), rot=(0, 0, k * pi / 2)):
            for i, x in enumerate(row(4, 0.322)):
                for j, y in enumerate(row(8, 0.161)):
                    c = rng().choice(
                        [
                            "ac4b2d",
                            "c6653a",
                            "d46946",
                            "ae442e",
                            "c05a3a",
                            "d27748",
                            "bb4d2c",
                        ]
                    )
                    with at(
                        (x, y, rng().uniform(-0.00092, 0.00092)),
                        rot=(0, 0, 0.009 * sin(3 * i + j + k)),
                    ):
                        if k < 5:
                            box(O, (0.318, 0.159, 0.13), c, 0.007)
                        else:
                            cutout(
                                list(rim(0.319, 0.158, 0.013, n=2)),
                                [oval(u, 0, 0.035, n=8) for u in [-0.093, 0, 0.093]],
                                0.13,
                                c,
                            )
    for x in [-0.457, 0.457]:
        rated_band(x, 1.301, 0.925, c=hem)
    docket((0.016, -0.648, 0.468), 0.293, 0.111, 192)
    edit(
        "Stacked 192 fired perforated bricks in alternate directions, opened the three cores of each exposed brick and faced the pack with a matching quantity ticket. Sealed the straps under the deck outside the fork tracks"
    )


def chocked(w, floor, spacing, off, depth=0.126, h=0.211):
    # Toe on the inside, tall heel on the outside.
    for y in [-spacing, spacing]:
        box((0, y, floor / 2), (w, depth, floor), chestnut, 0.01)
        for s in sides:
            x = off * s
            with at((x, y, floor - 0.002), scale=(s, 1, 1)):
                poly(
                    [(-0.145, 0), (0.126, 0), (0.126, h), (0.068, h)],
                    0,
                    depth * 0.94,
                    beech,
                    F,
                )
                for t in sides:
                    disk(
                        (0.068, t * depth * 0.47, h * 0.343), 0.015, 0.013, gun, Y, n=8
                    )


def storm_pipe():
    # Bell and spigot with an internal gasket seat.
    z = 0.744
    chocked(1.443, 0.112, 0.649, 0.437, h=0.264)
    with at((0, 0, z), rot=(pi / 2, 0, 0)):
        sections = [
            (0.599, -1.133),
            (0.608, -1.122),
            (0.608, -1.017),
            (0.625, -1.01),
            (0.633, -0.989),
            (0.633, 0.659),
            (0.705, 0.735),
            (0.73, 0.785),
            (0.735, 0.838),
            (0.735, 1.071),
            (0.72, 1.097),
            (0.648, 1.093),
            (0.634, 1.079),
            (0.63, 1.032),
            (0.65, 1.024),
            (0.65, 0.981),
            (0.63, 0.97),
            (0.63, 0.826),
            (0.516, 0.821),
            (0.486, 0.801),
            (0.486, -1.118),
            (0.511, -1.133),
        ]

        def patina(t, r, h, j):
            v = (
                0.937
                + 0.044 * sin(17 * t + j * 6)
                + 0.018 * cos(6 * t - 4 * j)
                + 0.048 * (j in (1, 9))
            )
            return tone(concrete, v)

        turned(O, sections, concrete, 48, shade=patina, closed=True)
        ring((0, 0, 1), 0.628, 0.024, rubber, n=48, k=8)
        # Mould seams, exposed aggregate and a hand-painted crown stripe.
        for s in sides:
            box(
                (s * 0.633, 0, -0.173),
                (0.008, 0.016, 1.657),
                tone(concrete, 0.93),
                0.003,
            )
        for t, z0 in [(pi / 2, 1.07), (pi / 2, -0.798)]:
            with at(rot=(0, 0, t)):
                r = 0.735 if z0 > 0 else 0.633
                strip(
                    [
                        (r * cos(t * 0.013), r * sin(t * 0.013), z0 - 0.057)
                        for t in range(-5, 6)
                    ],
                    0.111,
                    0.006,
                    "427988",
                    Z,
                )
        for j in range(96):
            ang = rng().uniform(0, T)
            where = rng().uniform(-0.974, 0.643)
            with at(rot=(0, 0, ang)):
                r = rng().uniform(0.004, 0.013)
                ell(
                    (0.633, 0, where),
                    (0.0025, r, r * 0.76),
                    tone(concrete, 0.764 if j % 2 else 1.108),
                    n=6,
                    m=4,
                )
        for s in sides:
            with at((s * 0.626, -0.081, -0.141), rot=(0, s * pi / 2, 0)):
                flat_panel(O, 0.274, 0.079, 0.016, 0.014, "9f978c", Z, n=2)
                digits((0, 0, 0.01), "97", 0.056, ivory, Z)
    socket("Bell", (0, -1.086, z))
    socket("Spigot", (0, 1.133, z))
    note(bore_m=0.972, presentation_yaw=180)
    edit(
        "Matched a flared concrete bell to the opposite spigot and cut a circular gasket seat in the open bore. Placed it on wedges with exposed nail heads, crown stripes and socket markers at both ends"
    )


def site_castor(p, a=0):
    with at(p, rot=(0, 0, a)):
        cyl((0, 0, 0.18), 0.039, 0.089, gun, n=14)
        cyl((0, 0, 0.148), 0.054, 0.026, steel, n=14)
        for s in sides:
            beam((0.04 * s, 0, 0.134), (0.04 * s, 0.049, 0.059), 0.021, gun, 0.005)
        with at((0, 0.049, 0.063)):
            cyl(O, 0.062, 0.06, rubber, X, b=0.012, n=14)
            cyl(O, 0.041, 0.071, safety, X, b=0.004, n=12)
            cyl(O, 0.017, 0.112, steel, X, n=8)
        box((0, -0.044, 0.121), (0.089, 0.071, 0.015), red, 0.003, (0.24, 0, 0))


def scaffold():
    for i, x in enumerate([-0.267, 0.267]):
        for s in sides:
            y = 0.554 * s
            site_castor((x, y, 0), 0.215 * s)
            lathe(
                (x, y, 0),
                [
                    (0.034, 0.196),
                    (0.034, 2.069),
                    (0.027, 2.084),
                    (0.022, 2.079),
                    (0.022, 1.989),
                ],
                steel,
                14,
            )
            for z in [0.22, 0.632, 1.483, 1.894]:
                cyl((x, y, z), 0.046, 0.101, brass, n=12)
                cyl((x, y, z), 0.052, 0.021, gun, n=12)
                bolt((x, y + 0.045 * s, z), 0.014, Y, chrome)
        for z in [0.252, 0.531, 0.802, 1.074, 1.346, 1.614, 1.893]:
            cyl((x, 0, z), 0.021, 1.112, steel, Y, n=12)
            for s in sides:
                cyl((x, s * 0.502, z), 0.026, 0.062, gun, Y, n=10)
        # Nested diagonal braces on outside of the frames.
        for j, s in enumerate(sides):
            x0 = x + (-1 if i == 0 else 1) * (0.039 + 0.036 * j)
            stick((x0, -s * 0.541, 0.277), (x0, s * 0.541, 1.859), 0.017, gun, n=10)
            for k in sides:
                z0 = 0.277 if k < 0 else 1.859
                t = (x0, k * s * 0.541, z0)
                disk(t, 0.043, 0.025, speedwell, X, n=10)
                cyl(
                    ((x0 + x) / 2, t[1], z0), 0.012, abs(x0 - x) + 0.053, chrome, X, n=8
                )
            disk((x0, 0, 1.068), 0.029, 0.058, brass, X, n=10)
    for s in sides:
        for z in [0.34, 1.742]:
            cyl((0, s * 0.554, z), 0.023, 0.512, gun, X, n=12)
        box((0, s * 0.493, 0.321), (0.439, 0.183, 0.039), speedwell, 0.008)
        box((0, s * 0.462, 0.412), (0.331, 0.035, 0.184), speedwell, 0.009)
        for x in [-0.126, 0.126]:
            bolt((x, s * 0.481, 0.456), 0.017, Y, chrome)
        with at((0.084 * s, 0, 0.348)):
            box((0, 0, 0.785), (0.078, 0.861, 1.562), board("dfae6e"), 0.014)
            for y in [-0.399, 0.399]:
                box((0, y, 0.78), (0.096, 0.077, 1.584), board("d68024"), 0.007)
            for z in [0.017, 1.544]:
                box((0, 0, z), (0.113, 0.892, 0.047), steel, 0.006)
    for z in [0.649, 1.475]:
        path = [(x, y, z) for x, y in rim(0.748, 1.209, 0.112, 5)]
        strip(path + [path[0]], 0.04, 0.011, cloth("ca671c"), Z)
        box((0, -0.611, z), (0.154, 0.037, 0.071), gun, 0.006)
        for x in [-0.043, 0.043]:
            box((x, -0.638, z), (0.023, 0.026, 0.048), chrome, 0.004)
    edit(
        "Folded a complete pair of ladder frames over two wood stages with locked casters, bored uprights and offset cross-braces. Added pinned spreaders, cam fasteners and two temporary carry bands"
    )


def sandbags():
    skid(1.383, 1.365, 8, label=27)
    for k in range(6):
        with at(
            (0.014 * sin(k * 3.4), 0.017 * sin(k * 7), 0.223 + 0.16 * k),
            rot=(0, 0, pi / 2 * (k % 2)),
        ):
            for i, x in enumerate([-0.316, 0.316]):
                for j, y in enumerate(row(4, 0.321)):
                    with at(
                        (x, y + 0.01 * cos(i * 9 + j), 0),
                        rot=(0, 0, i * pi + 0.041 * cos(j * 7 + k * 66 + i * 4)),
                    ):
                        c = rng().choice(
                            ["e5bc7d", "e8c997", "d7b684", "c9975a", "d8b073"]
                        )
                        rings = []
                        for a, b, h, z in [
                            (-0.327, 0.278, 0.016, 0.012),
                            (-0.299, 0.293, 0.074, 0.016),
                            (-0.255, 0.302, 0.134, 0),
                            (-0.15, 0.327, 0.162, 0),
                            (0.019, 0.331, 0.164, 0),
                            (0.187, 0.32, 0.158, -0.002),
                            (0.267, 0.272, 0.126, 0.007),
                            (0.293, 0.237, 0.079, 0.012),
                            (0.303, 0.206, 0.018, 0.012),
                        ]:
                            rings.append(
                                [
                                    (
                                        a,
                                        t + 0.008 * sin(7 * a + j),
                                        u + z + 0.004 * cos(t * 27 + j),
                                    )
                                    for t, u in rim(b, h, 0.065, n=2)
                                ]
                            )
                        skin(rings, cloth(c))
                        tube(
                            [
                                (
                                    -0.328,
                                    y0 + 0.008 * sin(j - 2.29),
                                    0.013 + 0.004 * cos(y0 * 27 + j),
                                )
                                for y0 in row(9, 0.032)
                            ],
                            0.006,
                            cloth("a67a48"),
                            5,
                        )
                        for d in sides:
                            tube(
                                [
                                    (
                                        x0,
                                        d * (0.161 - 0.028 * (x0 / 0.34) ** 4)
                                        + 0.008 * sin(7 * x0 + j),
                                        0.003 + 0.01 * (x0 / 0.31) ** 4,
                                    )
                                    for x0 in row(5, 0.16)
                                ],
                                0.005,
                                cloth(tone(c, 1.033)),
                                5,
                            )
                        if k == 5:
                            for a in [-0.143, 0.143]:
                                strip(
                                    [
                                        (a, b, u + 0.004 * cos(27 * b + j))
                                        for b, u in [
                                            (-0.156, 0.018),
                                            (-0.145, 0.058),
                                            (-0.102, 0.08),
                                            (0.087, 0.081),
                                            (0.133, 0.064),
                                            (0.151, 0.033),
                                            (0.158, 0.007),
                                        ]
                                    ],
                                    0.038,
                                    0.006,
                                    cloth(oxide),
                                    X,
                                )
                            digits((0, 0, 0.083), "25", 0.116, oxide, Z, r=0.072)
    edit(
        "Slumped 48 sandbags across alternating courses on a square return pallet. Pinched each filled end under a corded seam and printed the exposed course with ochre bands and a weight mark"
    )


def timber():
    # Slightly crooked split trunks, presented with registration paint out.
    for k in range(4):
        for i, x in enumerate(row(4 - k, 0.346)):
            length = 1.486 + 0.036 * cos(3 * k + i * 1.76)
            with at(
                (x, 0.036 * sin(k * 7.43 + i * 3.31), 0.284 + k * 0.299),
                rot=(pi / 2, 0, 0),
            ):
                bark0 = rng().choice(["703923", "925031", "874b32", "74402f", "865130"])

                def surface(a, r, z, j):
                    w = r + 0.0035 * cos(5 * a) + 0.0032 * sin(3 * a + z)
                    return w * cos(a) + 0.0041 * sin(z * 3.5), w * sin(a), z

                turned(
                    O,
                    [
                        (0.162, -length),
                        (0.173, -length + 0.019),
                        (0.174, -0.938),
                        (0.177, -0.193),
                        (0.169, 0.597),
                        (0.173, length - 0.051),
                        (0.168, length),
                    ],
                    board(bark0),
                    20,
                    surface,
                    lambda a, r, z, j: tone(
                        bark0, 0.974 + 0.132 * sin(7 * a) + 0.076 * cos(9 * a + z)
                    ),
                )
                for s in sides:
                    with at((0, 0, length * s), scale=(1, 1, s)):
                        end = board(tone("dfaa67", rng().uniform(0.912, 1.049)))
                        cyl(O, 0.156, 0.014, end, Z, 0.003, 16)
                        for t in [0.049, 0.082, 0.126]:
                            tube(
                                [
                                    (
                                        0.012 + t * cos(a),
                                        0.079 * t + 0.904 * t * sin(a),
                                        0.007,
                                    )
                                    for a in [T * v / 16 for v in range(16)]
                                ],
                                0.003,
                                board(tone(end, 0.791)),
                                n=4,
                                loop=True,
                            )
                        with at(rot=(0, 0, rng().uniform(0, T))):
                            tube(
                                [
                                    (0.151, 0, 0.006),
                                    (0.095, 0.013, 0.007),
                                    (0.066, -0.014, 0.007),
                                    (0.031, -0.016, 0.007),
                                ],
                                [0.007, 0.006, 0.004, 0.002],
                                umber,
                                n=5,
                            )
                        if (i + k) % 2 == 0:
                            poly(
                                [
                                    (-0.092, -0.097),
                                    (-0.079, -0.126),
                                    (0.109, 0.061),
                                    (0.073, 0.098),
                                ],
                                0.009,
                                0.007,
                                "237a9d",
                            )
                for j in range(9):
                    with at(rot=(0, 0, j * T / 9 + 0.091 * sin(k + i))):
                        q = rng().uniform(-1.42, 0.791)
                        tube(
                            [
                                (0.168, 0.022, q),
                                (0.174, 0.033, q + 0.12),
                                (0.173, 0.01, q + 0.427),
                                (0.162, -0.028, q + 0.643),
                            ],
                            [0.004, 0.009, 0.011, 0.003],
                            board(tone(bark0, 1.35 if j % 2 else 0.745)),
                            5,
                        )
                if i == 0 or i == 3 - k:
                    with at(rot=(0, 0, 2.356 if i == 0 else 0.799)):
                        z0 = rng().uniform(-0.666, 0.676)
                        cyl(
                            (0.163, 0, z0),
                            0.067,
                            0.082,
                            board(bark0),
                            X,
                            0.005,
                            10,
                            r2=0.043,
                        )
                        disk((0.203, 0, z0), 0.036, 0.006, beech, X, n=10)
    for y in [-0.943, 0.943]:
        box((0, y, 0.056), (1.448, 0.158, 0.112), chestnut, 0.012)
        for s in sides:
            box((0.678 * s, y, 0.137), (0.075, 0.161, 0.141), beech, 0.007)
        path = []
        for x, z, ang in [
            (0.519, 0.284, -pi / 2),
            (0, 1.181, pi / 6),
            (-0.519, 0.284, 5 * pi / 6),
        ]:
            path += [
                (x + 0.181 * cos(t), y, z + 0.181 * sin(t))
                for t in [ang + pi * j / 12 for j in range(9)]
            ]
        for dy in [-0.021, 0, 0.021]:
            tube([(x, y + dy, z) for x, y, z in path], 0.011, gun, 6, loop=True)
        for s in sides:
            with at((s * 0.425, y, 0.808), rot=(0, s * pi / 3, 0)):
                box(O, (0.144, 0.093, 0.034), iron, 0.007)
                for a in [-0.042, 0.042]:
                    bolt((a, 0, 0.018), 0.017, Z, steel)
    edit(
        "Cut ten crooked sawlogs to mixed lengths and scored the bark with low broken ridges. Marked split, knotty cut faces with a blue timber slash and tightened tripled wire strops around the stack and chocks"
    )


def steelwork():
    for k in range(2):
        z = 0.043 + k * 0.362
        for y in [-0.906, 0.906]:
            box((0, y, z), (1.391, 0.143, 0.086), beech, 0.008)
    for k in range(2):
        for i, x in enumerate(row(4, 0.318)):
            with at((x, 0.024 * cos(i + k), 0.224 + k * 0.362)):
                for s in sides:
                    with at((0, 0, 0.124 * s)):
                        cutout(
                            list(rim(0.298, 3.192, 0.013, n=2)),
                            [
                                oval(0.091 * u, 1.507 * t, 0.028, n=10)
                                for u in sides
                                for t in sides
                            ],
                            0.028,
                            primer := ("Mab4f3b" if (i + k) % 2 else "Mb75b40"),
                        )
                        for t in sides:
                            box(
                                (t * 0.148, 0, 0.001),
                                (0.005, 3.148, 0.009),
                                tone(primer, 1.187),
                                0.002,
                            )
                box(O, (0.031, 3.191, 0.232), "M904434", 0.006)
                for s in sides:
                    for t in sides:
                        with at(scale=(s, 1, t)):
                            poly(
                                [(0.014, 0.089), (0.043, 0.113), (0.014, 0.115)],
                                0,
                                3.176,
                                "M944737",
                                F,
                            )
                    box((0, 1.355 * s, 0), (0.228, 0.024, 0.229), "M984331", 0.004)
                    if i in [0, 3] and k == 1:
                        with at((s * 0.015, 0, 0), SIDE):
                            flat_panel(O, 0.396, 0.128, 0.011, 0.012, "e7c892", Z)
                            digits((0, 0, 0.01), "280", 0.083, ink, Z)
    # The bands sit outside the spacers.
    for y in [-1.166, 1.166]:
        with at((0, y, 0), rot=(0, 0, pi / 2)):
            rated_band(0, 1.258, 0.729, 0.08, 0.059, "2a4b5a", 0.026)
    edit(
        "Rolled eight primer-red I beams with radiused web roots, end stiffeners and open bolt holes in both flanges. Set the stack on transverse spacers and bound it outside the lift points"
    )


def site_tub():
    from pods import skids

    skids(1.23, 1.344, gun)
    c = "cd7824"
    press(
        O,
        [
            (0.172, 1.114, 1.255, 0.116),
            (0.204, 1.148, 1.263, 0.129),
            (0.846, 1.357, 1.413, 0.097),
            (0.916, 1.38, 1.442, 0.089),
            (0.916, 1.327, 1.386, 0.09),
            (0.772, 1.271, 1.345, 0.12),
        ],
        c,
    )
    for z, w, d in [(0.217, 1.151, 1.268), (0.902, 1.393, 1.459)]:
        gasket((0, 0, z), w, d, 0.11, 0.035, "e59a31", Z, n=5, k=6)
    for s in sides:
        for t in sides:
            beam(
                (0.42 * s, 0.614 * t, 0.184),
                (0.42 * s, 0.729 * t, 0.881),
                0.058,
                safety,
                0.007,
            )
            beam(
                (0.554 * s, 0.501 * t, 0.214),
                (0.692 * s, 0.501 * t, 0.921),
                0.055,
                brass,
                0.006,
            )
        with at((s * 0.683, 0, 0.847), SIDE):
            box((0, 0, 0), (0.356, 0.133, 0.033), iron, 0.006)
            for xx in [-0.137, 0.137]:
                bolt((xx, 0, 0.021), 0.02, Z, steel)
            arc((0, 0.019, 0), 0.117, 0.027, gun, 0, pi, Z, n=16, k=7)
        with at((0, s * 0.688, 0.634), rot=(0.107, 0, pi if s > 0 else 0)):
            flat_panel(O, 0.588, 0.193, 0.032, 0.032, "264657")
            for x in [-0.25, 0.25]:
                bolt((x, -0.02, 0), 0.013, Y, steel)
            digits((0.059, -0.02, 0), "30", 0.145, white)
            stamp(
                (-0.147, -0.02, 0),
                [
                    (0.044, 0.059),
                    (-0.013, 0.059),
                    (-0.046, 0.029),
                    (-0.046, -0.029),
                    (-0.014, -0.059),
                    (0.044, -0.059),
                ],
                white,
                0.009,
            )

    # Wet screed with a broad float mark.
    def marks():
        rows = []
        for k in range(27):
            y = k / 26 * 1.342 - 0.671
            w = 0.642 - max(0, abs(y) - 0.561) * 0.78
            surface_row = []
            for j in range(29):
                x = w * (2 * j / 28 - 1)
                q = (
                    sin(x * 8.1 + y * 3) * 0.009
                    + 0.0055 * cos(y * 12.1 - x)
                    + 0.0034 * cos(x * 22.1 - y * 6.411)
                )
                t = (x - 0.131 * y) ** 2 + (y + 0.421) ** 2
                q += (
                    0.014 * sin(4.2 * atan2(y + 0.42, x) + 48 * sqrt(t)) * exp(-2.7 * t)
                )
                surface_row.append((x, y, 0.819 + q))
            rows.append(surface_row)
        surface(rows, gloss("93918b"))

    start = len(source.model.active.f)
    marks()
    slurry = probe(first=start)
    for j in range(71):
        x = rng().uniform(-0.589, 0.572)
        y = rng().uniform(-0.604, 0.591)
        if abs(x) > 0.31 or abs(y) > 0.218:
            r = rng().uniform(0.009, 0.027)
            where = slurry((x, y, 1.5), (0, 0, -1))[0]
            ell(
                where,
                (1.3 * r, r, 0.015),
                rng().choice(["797674", "8a827a", "afa8a0"]),
                n=6,
                m=4,
            )
    for x in [-0.538, -0.171, 0.275, 0.522]:
        h = rng().uniform(0.04, 0.166)
        tube(
            [
                (x, -0.666, 0.816),
                (x, -0.687, 0.923),
                (x, -0.726, 0.944),
                (x, -0.763, 0.907),
                (x, -0.746, 0.852),
                (x, -0.725 + 0.11 * h, 0.852 - h),
            ],
            [0.018, 0.019, 0.022, 0.026, 0.031, 0.006],
            gloss("928b82"),
            8,
        )
    with at((-0.15, 0.117, 0.844), rot=(0.031, 0.073, -0.573)):
        flat_panel(O, 0.443, 0.146, 0.017, 0.029, steel, Z)
        for x in [-0.116, 0.116]:
            box((x, 0, 0.044), (0.039, 0.033, 0.087), gun, 0.009)
        cyl((0, 0, 0.089), 0.032, 0.311, chestnut, X, b=0.009)
        for x in [-0.152, 0.152]:
            cyl((x, 0, 0.089), 0.034, 0.018, brass, X)
    edit(
        "Flared the steel hopper under rolled rails and tied lifting eyes into side plates. Trowelled a wake into the wet mix, exposed aggregate and ran cement over the front lip. The steel shoes accept both fork sets"
    )


def barrow_body(c):
    press(
        O,
        [
            (0.348, 0.386, 0.551, 0.106, 0.081),
            (0.367, 0.527, 0.701, 0.136, 0.049),
            (0.421, 0.631, 0.791, 0.165, 0.023),
            (0.692, 0.792, 1.178, 0.173, -0.094),
            (0.73, 0.818, 1.219, 0.169, -0.101),
            (0.731, 0.77, 1.176, 0.158, -0.101),
            (0.685, 0.751, 1.133, 0.155, -0.094),
            (0.454, 0.593, 0.766, 0.161, 0.021),
            (0.395, 0.435, 0.603, 0.111, 0.055),
        ],
        c,
        n=6,
    )
    gasket((0, -0.10, 0.728), 0.812, 1.215, 0.169, 0.02, tone(c, 0.818), Z, n=6, k=7)
    for s in sides:
        path = [
            (0.105 * s, -0.818, 0.219),
            (0.089 * s, -0.548, 0.191),
            (0.168 * s, -0.178, 0.336),
            (0.179 * s, 0.367, 0.336),
            (0.348 * s, 0.99, 0.626),
        ]
        tube(path, 0.028, gun, 10)
        stick(path[-1], (0.413 * s, 1.248, 0.755), 0.038, rubber, 0.044, 12)
        stick(
            (0.407 * s, 1.221, 0.741),
            (0.414 * s, 1.254, 0.757),
            0.047,
            safety,
            0.047,
            12,
        )
        tube(
            [
                (0.195 * s, 0.021, 0.348),
                (0.247 * s, 0.152, 0.047),
                (0.255 * s, 0.188, 0.019),
                (0.251 * s, 0.423, 0.019),
                (0.234 * s, 0.472, 0.046),
                (0.18 * s, 0.362, 0.371),
            ],
            0.019,
            gun,
            8,
        )
        for y in [-0.075, 0.311]:
            box((0.152 * s, y, 0.359), (0.084, 0.129, 0.057), chestnut, 0.011)
            disk((0.152 * s, y, 0.397), 0.018, 0.013, steel, Z, n=8)
        stick((0.098 * s, -0.613, 0.204), (0.251 * s, -0.348, 0.513), 0.018, steel, n=8)
        bolt((s * 0.127, -0.576, 0.202), 0.019, X, steel)
        with at((0.393 * s, 0.053, 0.647), SIDE):
            with at(rot=(-s * 0.263, 0, 0)):
                flat_panel(O, 0.161, 0.069, 0.024, 0.013, ivory, Z)
                digits((0, 0, s * 0.013), "90", 0.051, navy, Z)
    cyl((0, 0.246, 0.017), 0.015, 0.51, gun, X, n=12)
    # Brace across feet, seated on both rails.
    for s in sides:
        box((s * 0.253, 0.248, 0.014), (0.049, 0.098, 0.026), rubber, 0.006)
    tube(
        [
            (0.105, -0.818, 0.22),
            (0.09, -0.878, 0.23),
            (-0.09, -0.878, 0.23),
            (-0.105, -0.818, 0.22),
        ],
        0.027,
        gun,
        9,
    )
    with at((0, -0.579, 0.197)):
        lathe(
            O,
            [
                (0.082, -0.039),
                (0.126, -0.059),
                (0.161, -0.051),
                (0.196, -0.023),
                (0.196, 0.023),
                (0.163, 0.053),
                (0.139, 0.055),
                (0.082, 0.036),
            ],
            rubber,
            26,
            X,
            closed=True,
        )
        cyl(O, 0.119, 0.085, ivory, X, n=20)
        cyl(O, 0.027, 0.257, steel, X, n=12)
        for s in sides:
            disk((0.044 * s, 0, 0), 0.08, 0.014, c, X)
            ring((s * 0.039, 0, 0), 0.174, 0.009, tire, X, n=24, k=6)
            disk((0.13 * s, 0, 0), 0.024, 0.011, gun, X, n=8)


def barrows():
    # Two ready-to-use barrows in a yard carrier. Free lift at the top tier.
    for x in [-0.481, 0.481]:
        box((x, -0.081, 0.445), (0.064, 1.706, 0.069), gun, 0.009)
        for y in [-0.819, 0.657]:
            box((x, y, 0.477), (0.064, 0.067, 0.954), gun, 0.008)
            box((x, y, 0.944), (0.083, 0.082, 0.047), safety, 0.007)
    for z in [0.045, 0.911]:
        for y in [-0.574, 0.312]:
            box((0, y, z), (0.966, 0.148, 0.074), beech, 0.007)
        for x in [-0.453, 0.453]:
            box((x, -0.078, z), (0.128, 1.69, 0.089), chestnut, 0.007)
            for y in [-0.574, 0.312]:
                bolt((x, y, z + 0.044), 0.014, Z, steel)
        for y in [-0.727, -0.421]:
            box((0, y, z + 0.027), (0.326, 0.061, 0.1), beech, 0.007)
            box((0, y, z), (0.125, 0.241, 0.067), beech, 0.007)
    with part("Lower", (0, 0, 0.082)), at((0, 0, 0.082)):
        barrow_body("c85835")
    with part("Upper", (0, 0, 0.9485)), at((0, 0, 0.9485)):
        barrow_body("318680")
    motion("Upper", "y", [0, 0.791], "slide")
    note(clearance=["Upper"], stack_order=["Upper", "Lower"])
    edit(
        "Seated a pair of hollow pressed barrows on a two-level yard carrier with chocked tyres and weight on both leg braces. The top barrow lifts free with its frame and grips attached"
    )


def tar_rolls():
    # Roofing membrane. Both ends are a hollow spiral around a kraft core.
    for y in [-0.5, 0.516]:
        box((0, y, 0.045), (1.816, 0.153, 0.09), chestnut, 0.011)
        for x in [-0.793, 0, 0.793]:
            w = 0.179
            with at((x, y, 0.086)):
                poly(
                    [(-w * 0.63, 0), (w * 0.63, 0), (0.061, 0.198), (-0.064, 0.198)],
                    0,
                    0.144,
                    beech,
                    F,
                )
    for i, x in enumerate([-0.4, 0.4]):
        with at((x, 0.016 * sin(8 * i), 0.48), rot=(pi / 2, 0, 0)):
            lathe(
                O,
                [(0.069, -0.852), (0.097, -0.852), (0.097, 0.852), (0.069, 0.852)],
                "aa7240",
                24,
                closed=True,
            )
            lathe(
                O,
                [
                    (0.087, -0.824),
                    (0.382, -0.824),
                    (0.39, -0.818),
                    (0.39, 0.818),
                    (0.381, 0.824),
                    (0.088, 0.824),
                ],
                rubber,
                38,
                closed=True,
            )
            for s in sides:
                with at(scale=(1, 1, s)):
                    tube(
                        [
                            (
                                (0.112 + 0.00089 * j) * cos(0.217 * j),
                                (0.112 + 0.00089 * j) * sin(0.217 * j),
                                0.823,
                            )
                            for j in range(302)
                        ],
                        0.01,
                        "R4c5059",
                        n=5,
                    )
                    ring((0, 0, 0.846), 0.081, 0.009, cream, n=18, k=5)
            for z in [-0.654, 0.653]:
                lathe(
                    O,
                    [
                        (0.388, z - 0.04),
                        (0.398, z - 0.041),
                        (0.398, z + 0.041),
                        (0.388, z + 0.042),
                    ],
                    cloth("b56823"),
                    28,
                    closed=True,
                )
            lathe(
                O,
                [(0.388, -0.172), (0.394, -0.172), (0.394, 0.172), (0.388, 0.172)],
                cloth("d4b485"),
                32,
                closed=True,
            )
            for z in [-0.143, 0.143]:
                lathe(
                    O,
                    [
                        (0.393, z - 0.013),
                        (0.399, z - 0.013),
                        (0.399, z + 0.013),
                        (0.393, z + 0.013),
                    ],
                    cloth("884932"),
                    32,
                    closed=True,
                )
            with at((0, 0.395, 0), rot=(-pi / 2, 0, 0)):
                flat_panel(O, 0.253, 0.187, 0.019, 0.027, ink, Z)
                digits((0, 0, 0.012), "45", 0.138, ivory, Z)
    edit(
        "Opened kraft cores through both bitumen rolls, exposed coiled felt layers at each end and wrapped the middles in printed paper. Added cradle blocks to keep the rolls apart in transit"
    )


def pantiles():
    skid(1.421, 1.38, 8, label=56)
    # Overlapping S-shaped tiles. Full sections at the edges and recesses at
    # the top of the stack. Flat lugs transfer weight into two timber skids.
    xseq = [
        -0.159,
        -0.143,
        -0.135,
        -0.102,
        -0.068,
        -0.031,
        0,
        0.025,
        0.046,
        0.072,
        0.091,
        0.111,
        0.126,
        0.136,
        0.151,
        0.161,
    ]
    zseq = [
        0.088,
        0.085,
        0.067,
        0.035,
        0.025,
        0.025,
        0.035,
        0.058,
        0.091,
        0.103,
        0.104,
        0.098,
        0.084,
        0.059,
        0.046,
        0.045,
    ]
    for j, y in enumerate(row(2, 0.639)):
        for i, x in enumerate(row(4, 0.332)):
            with at((x, y, 0.14)):
                for k in range(18):
                    z = 0.037 * k
                    c = rng().choice(
                        ["bf5534", "b84b30", "db693a", "ce673b", "dca163", "d37646"]
                    )
                    if k % 6 == 0:
                        c = "973821"
                    poly(
                        [(x, z + u) for x, u in zip(xseq, zseq)]
                        + [(x, z + u - 0.025) for x, u in zip(xseq, zseq)][::-1],
                        0,
                        0.635,
                        c,
                        F,
                    )
                    # Retain spacing at the front and back of each course.
                    for t in sides:
                        box((-0.05, 0.231 * t, z + 0.019), (0.04, 0.066, 0.038), c, 0)
                    if k == 17:
                        for a in [0.064, 0.099]:
                            disk((a, 0.237, z + 0.102), 0.009, 0.006, "6d3629", Z, n=7)
    for y in [-0.476, 0.476]:
        box((0, y, 0.887), (1.364, 0.117, 0.043), beech, 0.005)
        with at((0, y, 0), rot=(0, 0, pi / 2)):
            rated_band(0, 1.37, 0.914, 0.111, 0.041, "2c4d53")
    docket((-0.068, -0.642, 0.456), 0.238, 0.091, "144", walnut[-6:])
    edit(
        "Nested eight packs of eighteen terracotta pantiles. Each S section has bearing lugs below the valley and the exposed courses carry nail seats. Laid two timber battens under the strapping to spread pressure"
    )


def insulation():
    skid(1.512, 1.382, 8, label=14)
    for k in range(3):
        for j, x in enumerate(row(3 - k, 0.483)):
            with at((x, 0.012 * cos(j * 6 + k), 0.379 + 0.418 * k), rot=(pi / 2, 0, 0)):
                c = rng().choice(["ffdb84", "f6d986", "edbe69", "f3ce69"])

                def fluff(a, r, z, m):
                    q = r + 0.003 * cos(16 * a + m) + 0.002 * sin(13 * a - m)
                    return q * cos(a), q * sin(a), z + 0.007 * cos(7 * a)

                turned(
                    O,
                    [
                        (0.105, -0.662),
                        (0.208, -0.657),
                        (0.235, -0.631),
                        (0.237, -0.592),
                        (0.229, 0),
                        (0.236, 0.574),
                        (0.233, 0.649),
                        (0.212, 0.664),
                        (0.126, 0.656),
                    ],
                    cloth(c),
                    28,
                    fluff,
                )
                for s in sides:
                    with at(scale=(1, 1, s)):
                        # Roll profile across one exposed face, a shared strip instead
                        # of two overlapping cords with completely hidden backs.
                        pts = [(0.023 + 0.00209 * i, i * 0.306) for i in range(89)]
                        start = len(source.model.active.c)
                        surface(
                            [
                                [
                                    (
                                        (r + dr) * cos(t),
                                        (r + dr) * sin(t),
                                        0.658 + height + 0.005 * cos(6 * t),
                                    )
                                    for dr, height in [
                                        (0, -0.012),
                                        (0.006, 0.008),
                                        (0.021, 0.014),
                                        (0.034, 0.007),
                                        (0.043, -0.014),
                                    ]
                                ]
                                for r, t in pts
                            ],
                            cloth(c),
                        )
                        for i in range(start, len(source.model.active.c)):
                            source.model.active.c[i] = pigment(
                                tone(
                                    c,
                                    [0.621, 0.771, 1.089, 1.025, 0.69][(i - start) % 5],
                                )
                            )[1]
                lathe(
                    O,
                    [(0.221, -0.477), (0.239, -0.48), (0.239, 0.476), (0.232, 0.483)],
                    cloth("faf1d6"),
                    n=28,
                    closed=True,
                )
                for s in sides:
                    for z in [0.395, 0.436]:
                        lathe(
                            O,
                            [
                                (0.237, s * z - 0.011),
                                (0.243, s * z - 0.011),
                                (0.243, s * z + 0.011),
                                (0.237, s * z + 0.011),
                            ],
                            cloth("317f79"),
                            24,
                            closed=True,
                        )
                for a in [pi / 2] if k == 2 else []:
                    with at(rot=(0, 0, a)):
                        with at((0.231, 0, 0), rot=SIDE):
                            flat_panel(O, 0.209, 0.301, 0.043, 0.024, "317f79", Z)
                            with at(rot=(0, 0, -pi / 2)):
                                digits((0, 0, 0.023), "80", 0.159, ivory, Z)
    for y in [-0.508, 0.508]:
        path = []
        for x, z, ang in [
            (0.483, 0.379, -pi / 2),
            (0, 1.215, pi / 6),
            (-0.483, 0.379, 5 * pi / 6),
        ]:
            path += [
                (x + 0.242 * cos(t), y, z + 0.242 * sin(t))
                for t in [ang + pi * j / 12 for j in range(9)]
            ]
        strip(path + [path[0]], 0.056, 0.009, cloth("27796f"), Y)
        for s in sides:
            tube(
                [(x, y + s * 0.021, z) for x, y, z in path], 0.006, cream, 6, loop=True
            )
    edit(
        "Unrolled a soft spiral at the exposed ends of six fibre batts. Gave the wrap a pair of printed green rules and a thickness tag, then tensioned contrast-bound straps around the pyramid"
    )


def bars():
    # Cut stock, clustered six wide. Raised ribs concentrated on exposed rods.
    for k in range(6):
        for i, x in enumerate(row(6 - k, 0.112)):
            center = 0.041 * sin(k * 19 + i * 22)
            with at((x, center, 0.133 + k * 0.097), rot=(pi / 2, 0, 0)):
                length = 1.541 + 0.027 * sin(k + 3 * i)
                c = rng().choice(["M646774", "M70534a", "M5b5f71", "M4c5260"])
                cyl(O, 0.0556, 2 * length, c, n=12, b=0.004)
                for s in sides:
                    cyl((0, 0, s * length), 0.043, 0.004, steel, Z, n=10)
                    if k == 0 or (k + i) % 3 == 0:
                        cyl((0, 0, s * (length - 0.02)), 0.053, 0.027, "ab4e2b", n=10)
                if i == 0 or i == 5 - k or k == 0:
                    # Diagonal lugs leave slim sightlines of the rolled metal beneath.
                    for u in row(19, 0.159):
                        with at((0, 0, u), rot=(0.257, 0.017, 0)):
                            lathe(
                                O,
                                [
                                    (0.047, -0.019),
                                    (0.058, -0.009),
                                    (0.059, 0.006),
                                    (0.045, 0.019),
                                ],
                                tone(c, 1.231),
                                8,
                                cap=False,
                            )
                    stick(
                        (0, 0.052, -length + 0.068),
                        (0, 0.052, length - 0.068),
                        0.007,
                        iron,
                        n=5,
                    )
    for y in [-1.091, 0, 1.091]:
        box((0, y, 0.038), (0.808, 0.128, 0.076), chestnut, 0.007)
        path = []
        for x, z, a in [
            (0.28, 0.133, -pi / 2),
            (0, 0.618, pi / 6),
            (-0.28, 0.133, 5 * pi / 6),
        ]:
            path += [
                (x + 0.066 * cos(t), y, z + 0.066 * sin(t))
                for t in [a + pi * j / 9 for j in range(7)]
            ]
        for dy in [-0.017, 0, 0.017]:
            tube([(x, y + dy, z) for x, y, z in path], 0.009, steel, n=5, loop=True)
        tube(
            [
                (0.035, y - 0.017, 0.677),
                (0.007, y + 0.018, 0.696),
                (-0.018, y - 0.014, 0.695),
                (0.024, y - 0.037, 0.727),
            ],
            0.01,
            steel,
            n=6,
        )
    edit(
        "Marked saw cuts in a bundle of 21 ribbed steel bars. Preserved mill scale between the raised ribs, oxide paint at selected ends and twisted tie wire above three bearers"
    )


def civil_barriers():
    skid(1.451, 1.397, 9, label=64)
    for order, x in enumerate([-0.349, 0.349]):
        name = "LeftBlock" if order == 0 else "RightBlock"
        with part(name, (x, 0, 0.1419)), at((x, 0, 0.1419)):
            for y in [-0.497, 0, 0.497]:
                box((0, y, 0.052), (0.638, 0.217, 0.104), concrete, 0.013)
            shape = [
                (0.093, 0.621, 1.332, 0.034),
                (0.111, 0.647, 1.357, 0.039),
                (0.244, 0.647, 1.357, 0.039),
                (0.267, 0.621, 1.357, 0.039),
                (0.491, 0.343, 1.348, 0.029),
                (0.525, 0.299, 1.348, 0.029),
                (0.914, 0.241, 1.321, 0.026),
                (0.943, 0.217, 1.289, 0.017),
            ]
            press(O, shape, tone(concrete, 1.064 if order else 0.993))
            for s in sides:
                with at((0.143 * s, 0, 0.725), SIDE):
                    with at(rot=(s * 0.074, 0, 0), scale=(s, 1, s)):
                        flat_panel(O, 1.182, 0.227, 0.016, 0.024, "e48119", Z)
                        for v in row(6, 0.181):
                            with at((v, 0, 0.009)):
                                poly(
                                    [
                                        (-0.081, -0.098),
                                        (-0.012, -0.098),
                                        (0.08, 0.098),
                                        (0.011, 0.098),
                                    ],
                                    0,
                                    0.008,
                                    ink,
                                )
                        for sign in sides:
                            bolt((0.553 * sign, 0, 0.012), 0.012, Z, chrome)
                for y0 in [-0.39, 0.39]:
                    disk((0.151 * s, y0, 0.531), 0.022, 0.008, "7b766f", X, n=10)
                    disk((0.323 * s, y0, 0.192), 0.023, 0.008, "8d857c", X, n=10)
                arc((0, s * 0.426, 0.937), 0.079, 0.017, iron, 0, pi, F, 13, 7)
                for u in sides:
                    disk((u * 0.074, s * 0.426, 0.943), 0.032, 0.015, gun, Z, n=9)
                with at((0, 0.671 * s, 0.65), rot=(0, 0, pi if s > 0 else 0)):
                    flat_panel(O, 0.197, 0.281, 0.016, 0.016, "cac3b5")
                    poly(
                        [
                            (-0.087, -0.021),
                            (0.087, -0.105),
                            (0.087, -0.029),
                            (-0.087, 0.055),
                        ],
                        0.01,
                        0.009,
                        red,
                        F,
                    )
                    digits((0, -0.011, 0.084), str(21 + order), 0.078, ink)
                    disk((0, 0, -0.234), 0.071, 0.024, "948a7e")
                    disk((0, 0, -0.234), 0.053, 0.031, "6c655e")
            socket("LiftingEye_" + str(order + 1), (0, 0, 1.012))
        motion(name, "y", [0, 0.45], "slide")
    note(clearance=["LeftBlock", "RightBlock"])
    edit(
        "Shaped precast barrier slopes and drainage feet, set the lifting loops into cast sockets and wrapped the recesses in black and amber boards. Either numbered block can be lifted separately"
    )


def plywood():
    skid(1.477, 1.422, 9, label=63)
    # Compressed veneer plies at the edge. A turnover leaf bears the grade patch.
    for j in range(24):
        with at(
            (0.006 * cos(7 * j), 0.004 * sin(7 * j), 0.157 + j * 0.034),
            rot=(0, 0, 0.006 * sin(j * 4.7)),
        ):
            c = rng().choice(["c48b52", "e4ae6c", "e5b576", "ca8546"])
            box(O, (1.404, 1.398, 0.034), board(c), 0.002)
            for s in sides:
                box(
                    (0, 0.699 * s, 0.005),
                    (1.394, 0.002, 0.006),
                    board(tone(c, 0.773)),
                    0,
                )
                box(
                    (0.702 * s, 0, 0.005),
                    (0.002, 1.391, 0.006),
                    board(tone(c, 0.764)),
                    0,
                )
    for s in sides:
        for t in sides:
            with at((s * 0.658, t * 0.654, 0.941), scale=(s, t, 1)):
                box((0, 0, 0.022), (0.121, 0.136, 0.016), gun, 0.005)
                box((0, 0.054, 0), (0.122, 0.016, 0.051), gun, 0.003)
                box((0.05, 0, 0), (0.016, 0.123, 0.051), gun, 0.004)
        rated_band(0.419 * s, 1.421, 0.963, 0.096, 0.042, "3b6983")
    # Three grain knots with nested rings in the exposed face.
    for x, y in [(-0.132, -0.46), (0.214, 0.327), (-0.576, 0.461)]:
        with at((x, y, 0.957), rot=(0, 0, 0.053)):
            ell(O, (0.053, 0.014, 0.003), board("97643c"), n=11, m=4)
            for k in [0.021, 0.034]:
                tube(
                    [
                        (0.091 * cos(t) + 0.015 * cos(2 * t), k * sin(t), 0)
                        for t in [T * j / 18 for j in range(18)]
                    ],
                    0.002,
                    board("bb8147"),
                    4,
                    loop=True,
                )
    docket((0.034, -0.704, 0.785), 0.327, 0.14, "24")
    with at((0.112, -0.107, 0.96), rot=(0, 0, -0.192)):
        flat_panel(O, 0.341, 0.193, 0.009, 0.02, ivory, Z)
        for j in range(5):
            box((-0.092, -0.054 + j * 0.025, 0.006), (0.101, 0.012, 0.005), pine, 0)
        digits((0.061, 0, 0.006), "34", 0.115, pine, Z)
    edit(
        "Exposed the alternation of face veneer and dark core on twenty-four ply sheets. Added small overlaps, knot marks, formed corner protectors and a top grade ticket between the load bands"
    )


def drum():
    # Dual bearing stands for an unreeler. All four sides keep the envelope clear.
    z = 0.837
    for s in sides:
        x = s * 0.734
        box((x, 0, 0.066), (0.113, 1.334, 0.132), chestnut, 0.014)
        for t in sides:
            beam((x, t * 0.549, 0.123), (x, 0, z), 0.094, beech, 0.009)
            bolt((s * 0.769, t * 0.517, 0.127), 0.027, X, gun)
            if s > 0:
                box((0, 0.584 * t, 0.063), (1.508, 0.132, 0.126), chestnut, 0.011)
        with at((x, 0, z), SIDE):
            cutout(
                [(-0.197, -0.184), (0.197, -0.184), (0.089, 0.119), (-0.093, 0.119)],
                [oval(0, 0, 0.065, n=18)],
                0.103,
                gun,
            )
            for u in sides:
                bolt((u * 0.111, -0.118, s * 0.052), 0.024, Z, chrome)
    cyl((0, 0, z), 0.058, 1.657, steel, X, n=20)
    for s in sides:
        disk((0.827 * s, 0, z), 0.074, 0.031, iron, X, n=8)
    with part("Reel", (0, 0, z)), at((0, 0, z), SIDE):
        lathe(
            O,
            [(0.107, -0.55), (0.357, -0.55), (0.357, 0.55), (0.107, 0.55)],
            walnut,
            32,
            closed=True,
        )
        for s in sides:
            with at(scale=(1, 1, s)):
                # Plank seams and a take-up hole around each bearing.
                with at((0, 0, 0.579)):
                    cutout(
                        oval(0, 0, 0.723, n=40),
                        [oval(0, 0, 0.093, n=24), oval(0, 0.505, 0.053, n=14)],
                        0.076,
                        beech,
                    )
                    ring((0, 0, 0.007), 0.711, 0.016, board("b67538"), n=36, k=5)
                    for i in [-3, -2, -1, 1, 2, 3]:
                        y = i * 0.173
                        w = sqrt(0.718**2 - y * y)
                        if i == 3:
                            for u in sides:
                                box(
                                    (u * (w + 0.054) * 0.5, y, 0.037),
                                    (w - 0.054, 0.006, 0.005),
                                    chestnut,
                                    0.001,
                                )
                        else:
                            box((0, y, 0.037), (2 * w, 0.006, 0.005), chestnut, 0.001)
                    for i in range(8):
                        with at(rot=(0, 0, i * pi / 4 + 0.393)):
                            disk((0.591, 0, 0.039), 0.044, 0.021, gun, Z, n=12)
                            bolt((0.591, 0, 0.056), 0.024, Z, steel)
                    lathe(
                        O,
                        [
                            (0.064, -0.038),
                            (0.178, -0.031),
                            (0.181, 0.061),
                            (0.113, 0.065),
                            (0.085, 0.072),
                            (0.064, 0.065),
                        ],
                        gun,
                        22,
                        closed=True,
                    )
                    for i in range(6):
                        bolt(
                            (0.146 * cos(i * T / 6), 0.146 * sin(i * T / 6), 0.065),
                            0.016,
                            Z,
                            chrome,
                        )
                    digits((0, -0.369, 0.041), "400", 0.14, ink, Z)
        # Two visible returns give the outer layer a real helical lead.
        lathe(
            O,
            [(0.343, -0.537), (0.502, -0.537), (0.502, 0.538), (0.34, 0.538)],
            "Rbb4d20",
            32,
            closed=True,
        )
        points = [
            (0.536 * cos(t), 0.536 * sin(t), -0.498 + 0.084 * t / T)
            for t in [T * j / 32 for j in range(381)]
        ]
        tube(points, 0.043, "Rdd601c", n=9)
        for s in sides:
            for r in [0.391, 0.464]:
                ring((0, 0, 0.508 * s), r, 0.037, "Rec7522", n=30, k=7)
        tube(
            [
                points[-1],
                (0.464, -0.301, 0.497),
                (0.544, -0.183, 0.474),
                (0.586, -0.043, 0.419),
                (0.611, 0.092, 0.323),
            ],
            0.037,
            "Rdd601c",
            8,
        )
        stick((0.611, 0.091, 0.323), (0.619, 0.179, 0.213), 0.046, rubber, n=10)
        for q in [-0.018, 0.017]:
            stick(
                (0.619 + q, 0.174, 0.221), (0.622 + q, 0.223, 0.154), 0.011, copper, n=8
            )
    motion("Reel", "x")
    note(clearance=["Reel"])
    edit(
        "Ran a single helical cable around a perforated timber drum and dressed its cut end in a rubber boot. Recessed the bearing plates over a stationary through-axle so the entire coil can turn in its stand"
    )
