"""A metre-based kit for the building frontage and roof. Mount_Base is the
reference on the receiving surface. Use kit.width and kit.height for the
host footprint and kit.opening for the reveal cut through the wall.
"""

from civic import *


def kit(kind, w, h, port=None, p=O, **fields):
    socket("Base", p)
    data = dict(kind=kind, width=w, height=h, **fields)
    if port:
        data["opening"] = port
    note(kit=data)


def roof_terracotta():
    edit(
        "Laid overlapping clay pans, continuous ridge bonnets and copper gutters on an eight-metre gable. Cut louvres into the cheeks and braced the rafters underneath. Marked the dormer sill and chimney locations at the actual roof pitch."
    )
    w = d = 8
    rise = 3.2
    kit("roof", w, d, pitch=0.8)
    gable(
        w, d, 0, rise, board("d79859"), "bc4c32", False, foam, "slats", 0.473, "pantile"
    )
    for t in sides:
        with at((0, t * 4.512, -0.408)):
            with at(rot=SIDE):
                xsect = [
                    (0.13 * cos(j * P / 8), -0.13 * sin(j * P / 8)) for j in range(9)
                ]
                xsect += [
                    (0.151 * cos(j * P / 8), -0.151 * sin(j * P / 8))
                    for j in range(8, -1, -1)
                ]
                poly(xsect, 0, 9.041, copper_trim)
            for x in row(10, 0.917):
                arc((x, 0, 0), 0.155, 0.022, gun, P, T, X, n=11, k=5)
                beam((x, 0, -0.14), (x, -0.319 * t, 0.152), 0.046, gun, 0.004)
            socket("Runoff" + ("A" if t == 1 else "B"), (-4.163, 0, -0.147))
    for x in row(4, 1.99):
        with at((x, 0, 0), rot=SIDE):
            box((0, -0.061, 0), (8.966, 0.178, 0.169), cedar, 0.009)
            box((0, 1.462, 0), (0.18, 3.139, 0.181), cedar, 0.011)
            for s in sides:
                beam((0, 3.16, 0), (4.415 * s, -0.364, 0), 0.174, chestnut, 0.017)
                beam((0, 0, 0), (2.226 * s, 1.341, 0), 0.167, cedar, 0.009)
            disk((0, 0, 0), 0.179, 0.213, tin, Z, n=9)
    socket("Dormers", (0, -2.946, 0.878))
    socket("Stack", (2.218, 1.118, 2.236))
    socket("Flue", (-2.089, 1.876, 1.739))


def slate_hip():
    edit(
        "Mitred the four slate pitches onto an eight-metre wall plate. Staggered the joints and cut every end slate to the hip. The short flat crown accepts a ventilator or a working bell cupola."
    )
    kit("roof", 8, 8, pitch=0.734)
    r = 4.443
    end = 1.438
    top = 2.206
    for j, width in four_sides(2 * r, 2 * r):
        run = r - end
        slope = top / run
        for k in range(8):
            low = k * run / 8
            high = low + run / 8 + 0.021
            n = 17 - k
            for i in range(n):
                a, b = [v * (2 * (r - low)) / n - (r - low) for v in (i, i + 1)]
                points = [
                    (a + 0.009, low),
                    (b - 0.009, low),
                    ((r - high) * (2 * (i + 1) / n - 1) - 0.009, high),
                    ((r - high) * (2 * i / n - 1) + 0.009, high),
                ]
                skin(
                    [
                        [
                            (x, y, -0.266 + y * slope - (y - low) * 0.198 + z)
                            for x, y in points
                        ]
                        for z in (-0.09, 0.007)
                    ],
                    stain("424e65", 0.154),
                    flat=True,
                )
        beam((-r, 0, -0.237), (-end, run, top - 0.266), 0.173, "303e53", 0.028)
        box((0, 0.051, -0.427), (r * 2, 0.194, 0.221), creamery, 0.018)
        box(
            (0, 0.126, -0.557),
            (2 * r + 0.038, 0.138, 0.093),
            tone(creamery, 0.866),
            0.009,
        )
        base = [(-r, 0), (r, 0), (end, run), (-end, run)]
        skin(
            [[(x, y, -0.426 + slope * y + v) for x, y in base] for v in (0, 0.059)],
            "32374a",
            flat=True,
        )
        for k in row(11, 0.747):
            reach = min(run, r - abs(k))
            beam(
                (k, 0, -0.474), (k, reach, -0.474 + slope * reach), 0.127, drift, 0.008
            )
    box((0, 0, 1.866), (3.017, 3.019, 0.196), gun, 0.039)
    box((0, 0, 1.986), (2.911, 2.912, 0.088), oyster, 0.013)
    socket("Crown", (0, 0, 2.03))
    socket("Stack", (-2.296, 0.347, 1.261))


def roof_works():
    edit(
        "Glazed three north lights on steel lattice trusses. The long side rails and centre ties register on the same eight-metre plan as the domestic roofs. Fitted caged work lights and a vent saddle between the ridges."
    )
    kit("roof", 8, 8, pitch=0.5625)
    mill_lights(8, 8, 0, 1.5, "96604c", 3, glass_c="G99c6c9", frame="405566")
    for y in row(3, 8 / 3):
        with at((0, y, -0.148)):
            box((0, 0, -0.521), (8.029, 0.101, 0.126), gun, 0.009)
            for x in row(8, 0.978):
                for s in sides:
                    beam((x, 0, -0.493), (x + 0.486 * s, 0, 0.146), 0.084, tin, 0.007)
            for x in (-2.312, 2.312):
                box((x, 0, -0.664), (2.163, 0.279, 0.227), tin, 0.019)
                box((x, 0, -0.777), (1.966, 0.218, 0.071), "Lffedc1", 0.016)
    with at((0.529, 1.968, 1.567)):
        for t in sides:
            with at((0.741 * t, 0, 0), rot=SIDE):
                poly(
                    [(-0.81, -0.092), (0.843, -1.042), (0.843, 0.084), (-0.812, 0.079)],
                    0,
                    0.155,
                    tin,
                )
        box((0, 0, 0.092), (1.936, 1.981, 0.113), steel, 0.021)
        socket("Vent", (0, 0, 0.149))


def turbine_cap():
    edit(
        "Bent twelve vanes around an open spinner, with cross braces, a raised spindle and hollow flashing. The wind-driven turbine turns above its own stationary collar."
    )
    kit("fitting", 1.759, 1.751, hosts={"596": "Crown", "597": "Vent"})
    box((0, 0, 0.041), (1.759, 1.751, 0.089), tin, 0.032)
    turned(
        O,
        [
            (0.774, 0.064),
            (0.861, 0.105),
            (0.677, 0.236),
            (0.574, 0.642),
            (0.489, 0.643),
            (0.488, 0.081),
        ],
        copper_c,
        21,
        closed=True,
    )
    for x, y in circle(6):
        bolt((0.677 * x, 0.677 * y, 0.212), 0.061, Z, steel)
    for j in range(4):
        box((0, 0, 0.306), (0.061, 1.088, 0.093), gun, 0.004, (0, 0, j * P / 4))
    cyl((0, 0, 0.491), 0.083, 0.377, steel, n=10)
    with part("Spinner", (0, 0, 0.738)):
        turned(
            O,
            [(0.671, 0.674), (0.738, 0.681), (0.722, 0.746), (0.599, 0.762)],
            copper_trim,
            24,
            closed=True,
        )
        for j in range(12):
            with at(rot=(0, 0, T * j / 12)):
                rows = []
                for k in range(10):
                    f = k / 9
                    r = 0.693 + 0.237 * sin(f * P)
                    points = []
                    for a in range(4):
                        theta = 0.206 * f + 0.118 * sin(P * f) + a * 0.153
                        radius = r - 0.096 * a / 3
                        points.append(
                            (
                                radius * cos(theta),
                                radius * sin(theta),
                                0.717 + 0.859 * f,
                            )
                        )
                    rows.append(points)
                surface(rows, copper_c, back="244d4a", thickness=0.026)
        turned(
            O,
            [
                (0.739, 1.557),
                (0.791, 1.606),
                (0.644, 1.717),
                (0.296, 1.856),
                (0.068, 1.884),
            ],
            copper_c,
            24,
        )
        for j in range(3):
            box((0, 0, 0.706), (0.063, 1.416, 0.038), tin, 0.009, (0, 0, j * P / 3))
        cyl((0, 0, 0.856), 0.121, 0.282, brass, n=12)
        ell((0, 0, 1.881), 0.081, brass, n=10)
    motion("Spinner", "y")


def dormer_pair():
    edit(
        "Cut a matched pair of dormers to the tile roof pitch. The lining and folded valley cheeks tuck beneath the covering. Recessed panes, narrow gutters and flower troughs stay above the lower tile course."
    )
    kit("fitting", 5.763, 3.038, hosts={"595": "Dormers"}, pitch=0.8)
    for x in (-1.413, 1.413):
        with at((x, 0, 0)):
            dormer_head(
                O, 2.245, 2.069, 0.836, 2.587, board("edc883"), copper_c, foam, 3
            )
            for s in sides:
                with at((s * 1.207, 0, 0)):
                    beam(
                        (0, -0.067, -0.116),
                        (0, 2.617, 1.984),
                        (0.194, 0.15),
                        tin,
                        0.012,
                    )
                    box((0, 1.286, 1.974), (0.179, 2.893, 0.103), foam, 0.011)
            little_flowers(
                (0, -0.302, 0.296), 1.913, juniper, ("f4514a", "eaf78b", "d24d34")
            )
            socket("Sill" + ("L" if x < 0 else "R"), (0, -0.221, 0.383))
    beam((-2.58, 0.071, 0.066), (2.58, 0.071, 0.066), 0.166, tin, 0.014)


def triple_stack():
    edit(
        "Built alternating header and stretcher courses above sloped flashing. Three flared terracotta pots have open throats and separate smoke points under their rolled rims."
    )
    kit("fitting", 1.884, 1.56, hosts={"595": "Stack"}, pitch=-0.8)
    with at((0, 0, 0.327), rot=(-atan(0.8), 0, 0)):
        box(O, (1.916, 1.981, 0.089), tin, 0.015)
        for t in sides:
            box((0.819 * t, 0, 0.043), (0.091, 1.989, 0.127), steel, 0.009)
            box((0, 0.881 * t, 0.043), (1.754, 0.102, 0.118), steel, 0.013)
    w, d = 1.373, 1.026
    box((0, 0, 1.018), (w - 0.076, d - 0.083, 2.858), "825e4b", 0.016)
    for j, length in four_sides(w, d):
        for k in range(11):
            h = 0.222 * k
            n = 2 if j % 2 else 3
            if k % 2 == 0:
                n += 1
            for x in row(n, length / n):
                box(
                    (x, 0, h + 0.107),
                    (length / n - 0.011, 0.173, 0.207),
                    stain("b05036", 0.177),
                    0.019,
                )
    for z in (2.126, 2.386):
        box((0, 0, z), (1.767, 1.437, 0.138), clinker, 0.014)
    box((0, 0, 2.489), (1.801, 1.486, 0.172), sillstone, 0.017)
    for j, x in enumerate(row(3, 0.529)):
        with at((x, 0, 2.568)):
            height = 0.791 if j == 1 else 0.624
            turned(
                O,
                [
                    (0.25, 0),
                    (0.233, 0.121),
                    (0.197, height * 0.717),
                    (0.246, height - 0.128),
                    (0.251, height - 0.02),
                    (0.221, height),
                    (0.151, height - 0.012),
                    (0.15, 0.069),
                ],
                terracotta,
                17,
            )
            cyl((0, 0, 0.294), 0.152, 0.077, coal, n=15)
            socket("Smoke" + str(j), (0, 0, height))


def storm_flue():
    edit(
        "Bent a flue around the roof entry, added stepped joints, slip collars and a draught cowl. The weather vane rotates the mouth to leeward and carries the outlet marker with it."
    )
    kit("fitting", 1.506, 1.422, hosts={"595": "Flue"}, pitch=-0.8)
    with at((0, 0, 0.306), rot=(-atan(0.8), 0, 0)):
        box(O, (1.081, 1.553, 0.121), tin, 0.027)
        for x in sides:
            for y in sides:
                bolt((x * 0.449, y * 0.644, 0.054), 0.056, Z, steel)
    cyl((0, 0, 0.355), 0.344, 0.863, gun, n=18, r2=0.208)
    tube(
        [
            (0, 0, 0.457),
            (0, 0, 1.057),
            (0.056, 0, 1.24),
            (0.449, 0, 1.622),
            (0.496, 0, 1.844),
            (0.496, 0, 2.939),
        ],
        0.183,
        tin,
        n=15,
    )
    for x, z in ((0, 0.861), (0.496, 1.876), (0.496, 2.274), (0.496, 2.883)):
        cyl((x, 0, z), 0.214, 0.109, gun, n=16)
        ring((x, 0, z), 0.217, 0.019, brass, n=14, k=6)
    for s in sides:
        stick((s * 0.464, 0, 0.323), (0.496, 0, 2.243), 0.029, gun, n=7)
    with at((0.496, 0, 2.964)), part("Cowl"):
        cyl((0, 0, 0.186), 0.231, 0.341, tin, n=16)
        turned(
            (0, 0, 0.319),
            [
                (0.239, -0.212),
                (0.277, 0.412),
                (0.316, 0.463),
                (0.292, 0.498),
                (0.214, 0.495),
                (0.2, 0.169),
            ],
            gun,
            16,
            rot=axes(F),
        )
        disk((0, -0.194, 0.319), 0.2, 0.016, coal, n=16)
        with at(rot=SIDE):
            poly(
                [(0.046, 0.452), (0.79, 0.187), (0.789, 0.988), (0.389, 0.968)],
                0,
                0.059,
                copper_c,
            )
        box((0, 0.44, 0.397), (0.073, 0.942, 0.074), brass, 0.006)
        socket("Exhaust", (0, -0.516, 0.307))
    motion("Cowl", "y")


def tower_bell():
    edit(
        "Suspended a cast bell from a timber yoke in bored pivot blocks. Rebuilt the copper spire, compass finial and square timber returns to fit the slate roof crown."
    )
    kit("fitting", 2.531, 2.487, hosts={"596": "Crown"})
    bell_house((0, 0, 0.026), 0.816, board("eee1bb"), copper_c)
    for j, l in four_sides(2.411, 2.389):
        box((0, -0.057, 0.307), (l + 0.086, 0.149, 0.176), lab_blue, 0.006)
        for t in sides:
            beam((t * 0.937, 0, 1.947), (t * 0.421, 0, 2.445), 0.097, drift, 0.009)
        with at((0, 0, 2.519)):
            disk(O, 0.098, 0.204, brass, n=10)
    with at((0, 0, 4.284)):
        stick((-0.699, 0, 0), (0.627, 0, 0), 0.024, brass)
        poly([(0.601, -0.122), (0.837, 0), (0.601, 0.123)], 0, 0.034, gilt, F)
        poly(
            [(-0.721, -0.166), (-0.417, -0.101), (-0.417, 0.117), (-0.721, 0.182)],
            0,
            0.031,
            copper_c,
            F,
        )


def condenser():
    edit(
        "Dished a four-blade fan into the compressor case. A stationary wire guard covers the sweep. The service panel has intake slats and the copper refrigerant loop returns to two capped unions."
    )
    kit("fitting", 2.818, 2.818, hosts={"596": "Crown"})
    for s in sides:
        box((s * 1.039, 0, 0.114), (0.281, 2.761, 0.228), space, 0.024)
        for j in sides:
            bolt((s * 1.109, j * 1.317, 0.219), 0.048, Z, tin)
    box((0, 0, 0.848), (2.639, 2.539, 1.306), insulator, 0.119)
    for j, l in four_sides(2.639, 2.539):
        box((0, 0.009, 0.861), (l - 0.532, 0.092, 0.914), gun, 0.013)
        if j != 2:
            for i in range(7):
                box(
                    (0, -0.041, 0.488 + i * 0.122),
                    (l - 0.482, 0.081, 0.067),
                    tin,
                    0.004,
                    (-0.38, 0, 0),
                )
        else:
            for x in row(16, 0.121):
                box((x, -0.049, 0.866), (0.048, 0.074, 0.849), copper_trim, 0.005)
    turned(
        (0, 0, 1.438),
        [(1.213, 0), (1.213, 0.316), (1.164, 0.369), (1.083, 0.351), (1.106, 0.128)],
        tin,
        29,
        closed=True,
    )
    cyl((0, 0, 1.496), 1.136, 0.059, space, n=29)
    with at((0, 0, 1.627)), part("Extractor"):
        for j in range(4):
            with at(rot=(0, 0, P * j / 2)):
                path = [
                    (0.049, 0.154),
                    (0.261, 0.218),
                    (0.516, 0.704),
                    (0.507, 0.822),
                    (0.221, 0.988),
                    (-0.097, 1.039),
                    (-0.227, 0.917),
                    (-0.237, 0.761),
                    (-0.107, 0.286),
                ]
                poly(path, 0, 0.087, copper_c)
        cyl(O, 0.31, 0.171, steel, n=21)
        bolt((0, 0, 0.08), 0.061, Z, gun)
    motion("Extractor", "y")
    for r in (0.284, 0.448, 0.646, 0.844, 1.043):
        ring((0, 0, 1.821), r, 0.023, gun, Z, n=26, k=5)
    for j in range(6):
        with at(rot=(0, 0, P * j / 6)):
            box((0, 0, 1.821), (2.337, 0.046, 0.047), gun, 0.002)
    for t in sides:
        with at((t * 0.723, 1.223, 0)):
            disk((0, 0.101, 0.768), 0.183, 0.211, brass, n=12)
            tube(
                [
                    (0, 0.159, 0.766),
                    (0, 0.421, 0.766),
                    (0, 0.506, 0.686),
                    (0, 0.506, 0.246),
                    (0.108 * t, 0.506, 0.141),
                    (0.337 * t, 0.506, 0.141),
                ],
                0.086,
                copper_trim,
                n=12,
            )
            cyl((0.323 * t, 0.506, 0.141), 0.118, 0.148, brass, X, n=6, b=0.009)
            socket("Union" + ("A" if t == -1 else "B"), (0.397 * t, 0.506, 0.141))


def receiver_array():
    edit(
        "Separated the antenna from its short chimney stand. Bent the folded dipole around an insulated junction, cut the directors to descending lengths and put the aerial on an adjustable azimuth collar."
    )
    kit("fitting", 1.257, 1.257, hosts={"596": "Crown", "597": "Vent"})
    cyl((0, 0, 0.133), 0.943, 0.267, gun, n=6, b=0.021)
    for x, y in circle(3):
        cyl((0.777 * x, 0.777 * y, 0.236), 0.131, 0.241, steel, n=7)
        bolt((0.777 * x, 0.777 * y, 0.349), 0.067, Z, gun)
        stick((0.777 * x, 0.777 * y, 0.227), (0, 0, 1.365), 0.053, tin, n=8)
    cyl((0, 0, 1.162), 0.098, 2.064, steel, n=13)
    for z in (0.414, 1.466, 2.077):
        cyl((0, 0, z), 0.158, 0.136, gun, n=12)
    tube(
        [
            (0, 0, 2.07),
            (0, 0.183, 2.029),
            (0.046, 0.236, 0.894),
            (0.366, 0.607, 0.231),
            (0.631, 0.697, 0.121),
        ],
        0.029,
        rubber,
        n=6,
    )
    with at((0, 0, 2.204)), part("Aerial"):
        cyl((0, 0, 0.186), 0.148, 0.329, gun, n=12)
        box((0, -0.161, 0.401), (0.117, 3.115, 0.106), tin, 0.014)
        for j in range(7):
            with at((0, -1.617 + j * 0.339, 0.476)):
                if j == 5:
                    continue
                box(O, (0.216, 0.156, 0.172), space, 0.017)
                half = 0.538 + 0.084 * j
                cyl(O, 0.037, half * 2, steel, X, n=8)
                for s in sides:
                    cyl((s * half, 0, 0), 0.053, 0.115, copper_c, X, n=8)
        box((0, 0.097, 0.41), (0.321, 0.274, 0.247), lab_orange, 0.031)
        tube(
            [
                (0.148, 0.084, 0.496),
                (0.901, 0.084, 0.496),
                (0.983, 0.084, 0.574),
                (0.982, 0.084, 0.683),
                (0.9, 0.084, 0.774),
                (-0.916, 0.084, 0.774),
                (-0.989, 0.084, 0.685),
                (-0.989, 0.084, 0.561),
                (-0.87, 0.084, 0.496),
                (-0.148, 0.084, 0.496),
            ],
            0.036,
            steel,
            n=8,
        )
        for x in row(6, 0.454):
            beam((x, 1.207, 0.144), (x, 1.351, 0.937), 0.041, tin, 0.005)
        for z in (0.21, 0.869):
            box((0, 1.207 + (z - 0.144) * 0.181, z), (2.428, 0.069, 0.064), gun, 0.01)
        box((0, 1.293, 0.533), (0.111, 0.136, 0.744), lab_blue, 0.018, (-0.179, 0, 0))
        socket("Direction", (0, -1.761, 0.406))
    motion("Aerial", "y")


def twin_leaves(w, h, c, trim, low=1.196, cols=2, rows=2, bars=False):
    for t in sides:
        box((t * (w * 0.5 + 0.041), 0, h * 0.5), (0.142, 0.329, h + 0.066), trim, 0.01)
        box(
            (t * (w * 0.5 + 0.049), -0.13, 0.189),
            (0.196, 0.144, 0.349),
            tone(trim, 0.844),
            0.011,
        )
    box((0, 0, h + 0.079), (w + 0.354, 0.291, 0.158), trim, 0.022)
    box((0, 0.049, 0.013), (w + 0.109, 0.236, 0.026), brass, 0.003)
    for t in sides:
        key = "Left" if t < 0 else "Right"
        pivot = (t * (w * 0.5 - 0.021), -0.247, 0)
        for v in (0.449, h - 0.427):
            cyl((pivot[0], pivot[1], v - 0.097), 0.054, 0.154, steel, n=12)
            box(
                (t * (w * 0.5 + 0.041), -0.178, v - 0.119),
                (0.127, 0.192, 0.099),
                steel,
                0.006,
            )
        with part(key, pivot), at((t * (w * 0.25 - 0.023), -0.009, 0)):
            leaf = w * 0.5 - 0.176
            glass_h = h - low - 0.154
            with at((0, 0, low + glass_h * 0.5)):
                frame_lite(leaf - 0.163, glass_h, c, cols, rows, 0.134)
            for s in sides:
                box(
                    (s * (leaf * 0.5 - 0.074), 0, 0.5 * h),
                    (0.151, 0.133, h - 0.104),
                    c,
                    0.013,
                )
            box((0, 0, low * 0.5 + 0.047), (leaf - 0.101, 0.123, low - 0.013), c, 0.009)
            box((0, 0, h - 0.112), (leaf - 0.062, 0.139, 0.129), c, 0.009)
            for v in (0.449, h - 0.427):
                cyl(
                    (pivot[0] - t * (w * 0.25 - 0.023), -0.238, v + 0.089),
                    0.054,
                    0.194,
                    brass,
                    n=12,
                )
                box(
                    (t * (leaf * 0.5 - 0.077), -0.134, v + 0.078),
                    (0.172, 0.241, 0.112),
                    brass,
                    0.009,
                )
                box(
                    (t * leaf * 0.5, -0.221, v + 0.088),
                    (0.212, 0.051, 0.094),
                    brass,
                    0.007,
                )
            for face in sides:
                box((0, face * 0.063, low - 0.011), (leaf, 0.069, 0.164), trim, 0.007)
                box(
                    (0, face * 0.066, 0.161), (leaf - 0.094, 0.056, 0.123), brass, 0.008
                )
                if low > 0.911:
                    for x in row(2, leaf * 0.419):
                        flat_panel(
                            (x, face * 0.077, low * 0.557),
                            leaf * 0.318,
                            low - 0.468,
                            0.042,
                            0.049,
                            tone(c, 0.82),
                        )
                        gasket(
                            (x, face * 0.095, low * 0.557),
                            leaf * 0.316,
                            low - 0.462,
                            0.05,
                            0.021,
                            c,
                        )
                xh = -t * (leaf * 0.5 - 0.194)
                with at((xh, face * 0.063, 1.077), scale=(1, -face, 1)):
                    if bars:
                        for v in (-0.235, 0.241):
                            disk((0, -0.029, v), 0.069, 0.068, brass, n=11)
                        tube(
                            [
                                (0, -0.057, -0.231),
                                (0, -0.185, -0.231),
                                (0, -0.185, 0.241),
                                (0, -0.057, 0.241),
                            ],
                            0.034,
                            gilt,
                            n=7,
                        )
                    else:
                        box((0, -0.021, 0), (0.094, 0.063, 0.388), brass, 0.009)
                        disk((0, -0.062, 0.041), 0.045, 0.142, gun, n=9)
                        stick(
                            (0, -0.129, 0.048),
                            (0.157 * t, -0.129, 0.048),
                            0.036,
                            gilt,
                            n=9,
                        )
            if t < 0:
                box(
                    (leaf * 0.5 + 0.042, -0.102, h * 0.5),
                    (0.153, 0.037, h - 0.189),
                    c,
                    0.011,
                )
            socket(key + "Handle", (xh, -0.243, 1.077))
        motion(key, "y", [-97, 0] if t < 0 else [0, 97])
    note(drive_ratios={"Left": {"Right": -1}})
    socket("Entry", (0, -0.222, 0.031))
    route_mark(
        "Entry", w - 0.821, h - 0.212, "walk", (0, 0, 0.061), "Left", -97, length=1.616
    )


def double_front():
    edit(
        "Rehung both glazed leaves on separate knuckles, cut recessed lower panels and fitted brass kick plates and paired pull handles on both faces. The linked doors fold away from the opening gauge."
    )
    kit("wall", 3.203, 3.101, [2.872, 2.881])
    twin_leaves(2.866, 2.863, juniper, foam, 1.517, 2, 2, True)
    box((0, -0.123, 3.048), (3.337, 0.412, 0.142), juniper, 0.019)
    for t in sides:
        bolt((t * 1.477, -0.346, 3.038), 0.049, F, brass)


def arched_front():
    edit(
        "Rebuilt a segmental stone arch around a hinged walnut door. The arched fanlight is cut to its reveal with radiating leadwork. A raised keystone, kick plate and carved panels finish the entry."
    )
    w = 1.693
    h = 2.673
    r = 0.862
    kit("wall", 2.419, 3.878, [2.173, 3.787])
    stone_arch(1.986, h, r, "d6b591")
    rec = entry(0, w, c=cedar, h=2.571, number="12", stepstone=False)
    rec[-1]()
    for s in sides:
        box((s * 0.941, 0.04, h * 0.5), (0.164, 0.211, h - 0.015), chestnut, 0.011)
    box((0, 0.019, h - 0.023), (2.068, 0.172, 0.134), chestnut, 0.009)
    with at((0, -0.043, h)):
        poly(
            [(cos(j * P / 22), r * sin(j * P / 22)) for j in range(23)],
            0,
            0.061,
            wallglass,
            F,
        )
        for j in range(1, 8):
            a = P * j / 8
            stick(
                (0, -0.068, 0.017),
                (0.981 * cos(a), -0.062, r * sin(a)),
                0.028,
                brass,
                n=7,
            )
        arc((0, -0.079, 0), 0.386, 0.031, brass, 0, P, F, n=16, k=6)
        disk((0, -0.058, 0.089), 0.084, 0.119, brass, n=13)
    box((0, -0.195, 0.011), (2.273, 0.671, 0.022), sillstone, 0.009)
    with reopen("Door"):
        box((0, -0.115, 0.222), (w - 0.424, 0.024, 0.118), brass, 0.007)


def bay_oriel():
    edit(
        "Cut a three-sided oriel with angled returns and a deep inside seat. Brass side lamps flank a six-pane outlook. A hipped seam cap drains to a narrow drip edge above carved sill brackets."
    )
    w, h = 3.826, 2.493
    kit("wall", 4.271, 3.229, [w, h], sill=0.837)
    points = [
        (-1.943, 0.112),
        (-1.943, -0.467),
        (-1.192, -1.247),
        (1.192, -1.247),
        (1.943, -0.467),
        (1.943, 0.112),
    ]
    for z in (0.031, 2.413):
        poly(points, z, 0.237, juniper)
        poly([(x * 1.04, y * 1.064) for x, y in points], z + 0.094, 0.124, foam)
    for a, b in zip(points, points[1:]):
        x, y = (0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1]))
        with at((x, y, 1.227), rot=(0, 0, atan2(b[1] - a[1], b[0] - a[0]))):
            frame_lite(
                hypot(b[1] - a[1], b[0] - a[0]), 2.169, foam, 3 if y < -1.18 else 1, 2
            )
        box((a[0], a[1], 1.218), (0.141, 0.161, 2.453), juniper, 0.016)
    box((1.943, 0.112, 1.218), (0.141, 0.161, 2.453), juniper, 0.016)
    top = [(x * 1.094, y * 1.154, 2.571) for x, y in points]
    crown = [(x * 0.536, y * 0.109, 3.343) for x, y in points]
    skin([top, crown], copper_c, flat=True)
    for a, b in zip(top, crown):
        stick(a, b, 0.048, tin, n=9)
    box((0, -0.393, 0.211), (2.511, 1.249, 0.154), "Fdd9845", 0.071)
    for s in sides:
        beam(
            (s * 1.226, 0.022, -0.641),
            (s * 1.226, -0.916, -0.104),
            0.176,
            juniper,
            0.019,
        )
        box((s * 1.216, 0, -0.333), (0.236, 0.153, 0.721), juniper, 0.029)
        lantern_bracket((s * 1.188, -1.332, 2.147), 1.267)
    socket("Seat", (0, -0.517, 0.298))


def window_shutters():
    edit(
        "Louvred the two shutters and set them on independent strap hinges outside a rebated six-light sash. Both leaves close across the glass and clear the planted sill below."
    )
    kit("wall", 4.081, 2.094, [1.883, 1.858], sill=0.862)
    with at((0, 0, 0.916)):
        frame_lite(1.853, 1.762, foam, 3, 2, 0.254, hood=True)
    box((0, 0, 0.021), (2.116, 0.474, 0.117), sillstone, 0.014)
    for s in sides:
        key = "LouverL" if s < 0 else "LouverR"
        x = 0.948 * s
        box((x, 0, 0.967), (0.132, 0.314, 1.789), foam, 0.011)
        pin = (x, -0.321, 0.939)
        for v in (0.316, 1.494):
            box((x, -0.193, v - 0.071), (0.101, 0.268, 0.108), gun, 0.012)
            cyl((x, -0.321, v - 0.063), 0.049, 0.11, tin, n=12)
        with part(key, pin), at((1.437 * s, -0.321, 0.951)):
            for t in sides:
                box((t * 0.391, 0, 0), (0.081, 0.127, 1.574), juniper, 0.018)
                box((0, 0, t * 0.729), (0.841, 0.119, 0.121), juniper, 0.009)
            for j, z in enumerate(row(13, 0.1)):
                box(
                    (0, 0, z),
                    (0.747, 0.134, 0.067),
                    stain(class_green),
                    0.007,
                    (-0.576, 0, 0),
                )
            for v in (0.316, 1.494):
                box((0, -0.092, v - 0.884), (0.851, 0.048, 0.084), gun, 0.007)
                cyl((-0.489 * s, 0, v - 0.875), 0.046, 0.139, brass, n=11)
                box((-0.44 * s, -0.062, v - 0.872), (0.144, 0.131, 0.079), gun, 0.006)
                for u in sides:
                    bolt((u * 0.357, -0.114, v - 0.882), 0.019, F, steel)
        motion(key, "y", [0, 180] if s < 0 else [-180, 0])
    little_flowers(
        (0, -0.396, -0.315), 2.343, vermilion, ("fbcc57", "eaa6d5", "b13e5b"), n=10
    )
    socket("Sill", (0, -0.081, 0.084))
    for s in sides:
        beam((0.916 * s, -0.111, -0.419), (0.916 * s, -0.318, 0.014), 0.086, gun, 0.009)


def porthole():
    edit(
        "Turned a thick open bronze frame and a separate dogged glass cover. The hinge pin sits ahead of the sealing bead. The circular insert fits a square reveal through its steel mounting plate."
    )
    kit("wall", 2.269, 2.224, [2.07, 2.07], sill=0.791)
    r = 1.073
    with at((0, 0, r)):
        with at(rot=axes(F)):
            cutout(
                [(-r, -r), (r, -r), (r, r), (-r, r)],
                [oval(0, 0, 0.743, n=32)],
                0.181,
                naval,
            )
        turned(
            O,
            [
                (0.719, -0.144),
                (0.982, -0.155),
                (1.032, -0.109),
                (1.037, 0.123),
                (0.969, 0.18),
                (0.816, 0.188),
                (0.784, 0.223),
                (0.719, 0.206),
            ],
            brass,
            36,
            rot=axes(F),
            closed=True,
        )
        ring((0, -0.214, 0), 0.771, 0.029, gun, Y, n=35, k=7)
        for i in range(14):
            if i in (0, 7):
                continue
            bolt(
                (0.928 * cos(i * T / 14), -0.178, 0.928 * sin(i * T / 14)),
                0.052,
                F,
                tin,
            )
        for s in sides:
            box((0.927, -0.226, 0.401 * s), (0.139, 0.294, 0.167), brass, 0.011)
            cyl((0.953, -0.342, 0.407 * s), 0.077, 0.178, tin, n=12)
        with part("Scuttle", (0.953, -0.342, 0)):
            disk((0, -0.291, 0), 0.721, 0.062, "G73b0bd", n=35)
            turned(
                O,
                [
                    (0.636, 0.263),
                    (0.817, 0.264),
                    (0.848, 0.319),
                    (0.817, 0.393),
                    (0.647, 0.391),
                ],
                copper_trim,
                35,
                rot=axes(F),
                closed=True,
            )
            cyl((0.953, -0.342, 0), 0.075, 0.598, gilt, n=13)
            for s in sides:
                box((0.836, -0.336, 0.193 * s), (0.276, 0.107, 0.103), brass, 0.011)
            for j in (-1, 0, 1):
                with at(rot=(0, j * 0.582, 0)):
                    disk((-0.761, -0.409, 0), 0.074, 0.141, brass, n=12)
                    box((-0.788, -0.506, 0), (0.287, 0.081, 0.071), gilt, 0.019)
            socket("Dog", (-0.798, -0.533, 0))
        motion("Scuttle", "y", [0, 110])


def cafe_blind():
    edit(
        "Drew a jointless scalloped valance below a striped outdoor blind. The entire frame tips on the wall roller. The underside has thin ribs and the cover is hemmed back against the leading tube."
    )
    kit("trim", 4.413, 1.753)
    for t in sides:
        box((2.171 * t, -0.166, 0.028), (0.151, 0.336, 0.466), juniper, 0.011)
        cyl((2.167 * t, -0.324, 0), 0.131, 0.156, tin, X, n=14)
        for h in (0.153, -0.153):
            bolt((2.169 * t, -0.331, h), 0.032, F, steel)
    with part("Shade", (0, -0.324, 0)), at((0, -0.324, 0)):
        cyl(O, 0.091, 4.154, tin, X, n=14)
        pullout((0, 0, -0.497), 4.017, 2.011, vermilion, foam, 11, 0.497, hinged=True)
        for t in sides:
            tube(
                [
                    (t * 1.912, 0, 0),
                    (t * 1.912, -0.681, -0.446),
                    (t * 1.912, -1.12, -0.211),
                ],
                0.033,
                tin,
                n=7,
            )
        socket("FrontHem", (0, -2.011, -0.524))
    motion("Shade", "x", [-8, 54])


def arcade_front():
    edit(
        "Set two deep display cases either side of a working shop door. Cut the transom into the fascia, fitted three hanging garments and a stack of fabric bolts, and isolated the raised lettering so another tenant can replace it."
    )
    w = 7.129
    kit("wall", 7.282, 4.217, [w, 4.012])
    aubergine = board("673a46")
    face = [entry(0, 1.503, h=2.687, c=aubergine, stepstone=False, number="18")]
    face += bays([-2.033, 2.033], foam, 2.178, 0.716, 2.107)
    bond(w, 4.064, face, aubergine)
    for t in sides:
        box((t * 3.471, 0, 1.987), (0.269, 0.486, 4.04), aubergine, 0.019)
        lantern_bracket((t * 3.443, -0.238, 2.566), 1.344)
        with at((t * 2.038, 0.512, 0)):
            for j in sides:
                box((j * 1.061, 0, 1.612), (0.107, 0.913, 2.347), aubergine, 0.011)
            box((0, 0.415, 1.614), (2.189, 0.117, 2.387), pitchpine, 0.008)
            for z in (0.682, 2.795):
                box((0, -0.208, z), (2.469, 1.361, 0.101), foam, 0.014)
            if t == 1:
                for j in range(6):
                    for x in row(7 - j, 0.271):
                        with at((x, 0, 0.862 + j * 0.23)):
                            disk(
                                O,
                                0.142,
                                0.673,
                                "F"
                                + rng().choice(
                                    ["ad3c41", "ecc753", "694652", "4d7174", "ab6a4d"]
                                ),
                                n=12,
                            )
                            disk((0, -0.337, 0), 0.067, 0.016, foam, n=11)
            else:
                cyl((0, 0, 2.541), 0.024, 2.216, brass, X, n=9)
                for j, x in enumerate(row(3, 0.626)):
                    with at((x, 0, 2.546)):
                        arc(
                            (0, 0, -0.032),
                            0.064,
                            0.011,
                            brass,
                            -0.147,
                            P + 0.376,
                            F,
                            n=9,
                            k=5,
                        )
                        stick((-0.061, 0, -0.04), (0, 0, -0.203), 0.011, gilt, n=6)
                        for s in sides:
                            stick(
                                (0, 0, -0.176),
                                (s * 0.236, 0, -0.248),
                                0.016,
                                cedar_honey,
                                n=6,
                            )
                        poly(
                            [
                                (-0.271, -0.23),
                                (-0.058, -0.161),
                                (0.069, -0.164),
                                (0.264, -0.219),
                                (0.312, -0.762),
                                (0.217, -0.841),
                                (0.293, -1.411),
                                (-0.279, -1.411),
                                (-0.218, -0.821),
                                (-0.282, -0.736),
                            ],
                            0,
                            0.226,
                            ("F206560", "Fc6503b", "Fe4b047")[j],
                            F,
                        )
                        for v in row(5, 0.124):
                            disk((0, -0.114, v - 0.731), 0.019, 0.026, creamery, n=7)
    for z in (3.012, 4.011):
        box((0, -0.079, z), (7.481, 0.467, 0.137), foam, 0.017)
    box((0, -0.137, 3.511), (7.031, 0.169, 0.848), aubergine, 0.014)
    enamel((0, -0.226, 3.492), "TAILOR", 0.67, creamery, width=4.029)
    socket("Sign", (0, -0.241, 3.479))


def shutter_module():
    edit(
        "Replaced the painted garage door with eighteen linked rigid panels and a glazing strip. Built the guides around their quarter turns, hung the return rails and fixed a three-button control to the right jamb."
    )
    w, h = 5.148, 4.529
    kit("wall", 6.244, 5.78, [w, h], overhead=1.31, return_depth=5.927)
    sectional(0, w, h, board("c65d34"), 0, 3.322, 18, 0.64, "Entry", foam)[-1]()
    for t in sides:
        x = t * (w * 0.5 + 0.197)
        box((x, 0.043, h * 0.5), (0.306, 0.316, h), lab_blue, 0.03)
        box((x, 2.929, 5.59), (0.173, 5.313, 0.159), tin, 0.014)
        for j in range(3):
            box((x, 0.619 + 2.366 * j, 5.357), (0.096, 0.117, 0.482), gun, 0.013)
        box((x, -0.121, 0.537), (0.351, 0.286, 1.109), signal, 0.023)
        for j in range(3):
            box(
                (x, -0.272, 0.254 + 0.303 * j),
                (0.339, 0.032, 0.144),
                gun,
                0.006,
                (0, 0, 0),
            )
        socket("Track" + ("Right" if t == 1 else "Left"), (x, 5.529, 5.658))
    box((0, -0.164, h + 0.249), (w + 0.781, 0.524, 0.435), lab_blue, 0.018)
    with at((w * 0.5 + 0.368, -0.36, 1.575)):
        box((0, 0.136, 0), (0.386, 0.318, 0.806), gun, 0.044)
        for i, c in enumerate(["43815a", signal, station_red]):
            disk((0, -0.061, 0.229 - i * 0.228), 0.071, 0.078, gloss(c), n=13)
        socket("Switch", (0, -0.133, 0))


def theater_canopy():
    from luminaires import porcelain_bulb

    edit(
        "Rounded the ends of a projecting cinema canopy and drilled the skirt for two strings of bulbs. The lettering can be replaced on its own. Two bracket rods and a recessed centre light finish the underside."
    )
    kit("trim", 6.616, 2.583)
    with at((0, -1.146, 0)):
        streamline((0, 0, -0.317), 6.346, 2.146, 0.397, 0.737, creamery)
        for b in (-0.524, 0.449):
            streamline((0, 0, b), 6.646, 2.347, 0.466, 0.233, station_red)
            streamline((0, 0, b + 0.073), 6.672, 2.363, 0.483, 0.109, gilt)
            for s in sides:
                for j in row(4, 0.431):
                    ell((s * 3.338, j, b + 0.142), 0.068, "Effdb7e", n=9, m=5)
            for j in row(22, 0.263):
                ell((j, -1.189, b + 0.142), 0.067, "Lfff3ca", n=8, m=5)
        enamel((0, -1.096, 0.039), "CINEMA", 0.614, lab_blue, width=4.519)
        socket("Sign", (0, -1.143, 0.041))
        cyl((0, 0, -0.521), 0.441, 0.11, brass, n=19)
        porcelain_bulb((0, 0, -0.771), 0.181, 5.177, 1.744, 0)
        for t in sides:
            x = t * 2.481
            stick((x, -0.731, 0.66), (x, 1.037, 2.271), 0.052, tin, n=9)
            disk((x, 1.016, 2.234), 0.19, 0.241, gun, n=12)
            box((x, 1.062, 0.089), (0.217, 0.288, 1.256), juniper, 0.014)
        for t in sides:
            box((0, 1.076, 0.069 + t * 0.443), (6.011, 0.226, 0.153), creamery, 0.016)


def french_pair():
    edit(
        "Slimmed the paired doors to four rows of divided panes and fitted lever handles on both faces. Set a lower brass weather strip, rebated centre joint and transom above the linked leaves."
    )
    w, h = 2.413, 2.671
    kit("wall", 2.889, 3.491, [w, 3.339])
    twin_leaves(w, h, foam, naval, 0.351, 2, 4)
    with at((0, 0, 3.059)):
        frame_lite(w + 0.139, 0.598, naval, 5, 1, 0.232)
    box((0, -0.063, 3.407), (w + 0.554, 0.365, 0.142), foam, 0.019)
    for t in sides:
        with at((t * (w * 0.5 + 0.058), 0, 3.069)):
            box(O, (0.143, 0.357, 0.522), naval, 0.008)
            disk((0, -0.173, 0), 0.109, 0.084, gilt, n=11)


def balcony_module():
    edit(
        "Laid individual larch boards on corbelled beams. Cut the balusters to a pierced Alpine profile, fixed the flower boxes to the rail with painted cleats, and left room for the double-door swing."
    )
    w, d = 5.779, 2.324
    kit("landing", w, d, doors=[605, 606, 614])
    balcony((0, 0, -0.126), w, d, cedar, True, False)
    for y in row(11, d / 11):
        box(
            (0, y - d * 0.5, -0.043),
            (w - 0.051, d / 11 - 0.008, 0.086),
            stain(cedar_honey),
            0.006,
        )
    for x in row(3, 1.917):
        box((x, -0.051, -0.659), (0.226, 0.216, 1.321), cedar, 0.016)
        beam((x, -0.138, -1.207), (x, -1.991, -0.173), 0.192, chestnut, 0.014)
        box((x, -1.131, -0.248), (0.243, 2.259, 0.181), cedar_honey, 0.016)
        for z in (-1.156, -0.394):
            bolt((x, -0.172, z), 0.044, F, brass)
        little_flowers(
            (x, -d - 0.166, 0.712), 1.726, juniper, ("c42c28", "f9ad41", "f06662"), n=7
        )
        for s in sides:
            with at((x + s * 0.661, -d, 0.639)):
                tube(
                    [
                        (0, -0.373, 0.171),
                        (0, -0.373, -0.126),
                        (0, 0.017, -0.126),
                        (0, 0.017, 0.227),
                    ],
                    0.025,
                    tin,
                    n=6,
                )
    socket("Lookout", (0, -d + 0.342, 0.009))


def cast_gallery():
    edit(
        "Forged repeated oval loops and scrolls around a walking platform, added a brass top rail and a slatted grating underfoot. Triangular wall brackets share the doorway datum."
    )
    w, d = 6.198, 2.147
    kit("landing", w, d, doors=[605, 606, 614])
    for y in row(16, d / 16):
        box(
            (0, y - d * 0.5, -0.036), (w, d / 16 - 0.014, 0.072), stain("55616e"), 0.005
        )
    for x in row(4, 1.961):
        box((x, -d * 0.5, -0.113), (0.133, d + 0.088, 0.151), gun, 0.009)
        box((x, -0.072, -0.648), (0.218, 0.191, 1.198), gun, 0.012)
        beam((x, -0.126, -1.148), (x, -1.984, -0.137), 0.132, gun, 0.009)
        with at((x, -0.544, -0.513), rot=SIDE):
            ring(O, 0.319, 0.041, brass, Z, n=17, k=5)

    def rail(span, count):
        for z in (-0.073, 0.181, 1.034):
            box((0, 0, z), (span + 0.088, 0.124, 0.081 if z > 0 else 0.227), gun, 0.011)
        box((0, 0, 1.119), (span + 0.092, 0.132, 0.086), brass, 0.014)
        for j, x in enumerate(row(count + 1, span / count)):
            box((x, 0, 0.56), (0.083, 0.103, 1.163), gun, 0.007)
            if j < count:
                with at((x + span / count * 0.5, 0, 0.611), scale=(1, 1, 1.368)):
                    ring(O, 0.283, 0.039, brass, Y, n=17, k=6)
            if j % 3 == 0:
                ell((x, 0, 1.19), 0.109, gilt, n=9)

    with at((0, -d + 0.053, 0)):
        rail(w - 0.144, 9)
    for t in sides:
        with at((t * (w * 0.5 - 0.064), -d * 0.5, 0), rot=(0, 0, P * 0.5)):
            rail(d - 0.086, 3)
    socket("Lookout", (0, -d + 0.41, 0.007))


def porch_module():
    from luminaires import porcelain_bulb

    edit(
        "Framed a tiled entrance canopy on turned porch posts, fitted a suspended lamp under the ridge and divided the rail around a clear approach. The stepped deck accepts three doorway modules."
    )
    w, d, z = 6.729, 3.682, 0.337
    kit("landing", w, d, p=(0, 0, z), doors=[605, 606, 614])
    with at((0, -d * 0.5, 0)):
        plinth(w, d, z - 0.061, chestnut)
        for x in row(29, w / 29):
            box(
                (x, 0, z - 0.033),
                (w / 29 - 0.011, d + 0.036, 0.066),
                stain(pitchpine),
                0.005,
            )
    stair_course((0, -d - 0.112, 0), 3.27, 2, z * 0.5, 0.373, creamery, 3)
    for t in sides:
        with at((t * (w * 0.5 - 0.226), 0, z)):
            for y in (-0.121, -d + 0.224):
                doric_column((0, y, 0), 3.468, 0.198, foam)
                for v in (0.533, 2.919):
                    cyl((0, y, v), 0.269, 0.169, juniper, n=9)
            box((0, -d * 0.5, 3.416), (0.278, d + 0.141, 0.188), juniper, 0.017)
            with at((0, -d * 0.5, 0), rot=(0, 0, 0.5 * P)):
                garden_rail(d - 0.496, 0.946, foam, "cross")
            beam((0, -0.216, 2.516), (0, -1.269, 3.424), 0.116, foam, 0.008)
        with at((t * 2.394, -d + 0.215, z)):
            garden_rail(1.421, 1.023, foam, "cross")
    with at((0, -d + 0.207, z + 3.417)):
        box(O, (w, 0.198, 0.214), juniper, 0.017)
        for t in sides:
            beam((2.992 * t, 0, -0.818), (2.341 * t, 0, -0.054), 0.144, foam, 0.011)
            beam((0, 0, 0.041), (1.717 * t, 0, 1.016), 0.096, foam, 0.007)
        box((0, 0, 0.966), (0.136, 0.137, 1.881), juniper, 0.011)
        with at((0, 1.271, 0.011)):
            cyl((0, 0, 0.964), 0.031, 2.043, tin, n=12)
            cyl((0, 0, -0.041), 0.34, 0.166, juniper, n=17, r2=0.106)
            porcelain_bulb((0, 0, -0.317), 0.163, 5.521, 1.674, 0)
    with at((0, -1.878, z + 3.439), rot=(0, 0, P * 0.5)), part("Roof"):
        gable_roof(4.457, 7.366, 1.918, coast_red, "pantile", foam)
    socket("Approach", (0, -d + 0.27, z))
    route_mark(
        "Approach", 2.627, 2.619, "walk", (0, -d + 0.38, z + 0.066), length=2.267
    )


def wood_steps():
    edit(
        "Set eighteen open treads to a full storey with pegged stringers and a slatted landing. Added a contrasting nosing and doubled the braces at the upper end. Recorded the rise and every tread centre."
    )
    w, count, run, d = 1.829, 18, 0.323, 1.457
    rise = step / count
    length = count * run + d
    kit("stairs", w, length, p=(0, 0, step), rise=step)
    socket("Foot", (0, -length, 0))
    socket("Top", (0, 0, step))
    route_mark(
        "Top", w - 0.42, 2.129, "walk", (0, -d * 0.5, step + 0.033), length=d - 0.042
    )
    path = []
    for j in range(count):
        h, y = rise * (j + 1), -length + (j + 0.5) * run
        path.append([0, round(h, 6), round(-y, 6)])
        box((0, y, h - 0.041), (w, run + 0.029, 0.082), stain(pitchpine), 0.009)
        box(
            (0, y - run * 0.5 - 0.003, h - 0.026),
            (w + 0.002, 0.042, 0.054),
            board("e9bf7f"),
            0.005,
        )
        for s in sides:
            disk((s * (w * 0.5 - 0.205), y, h), 0.021, 0.01, chestnut, Z, n=7)
    path.append([0, step, d * 0.5])
    source.model.info.setdefault("stairs", []).append(
        dict(points=path, width=w - 0.311, tread=run, riser=rise)
    )
    for j in range(9):
        box(
            (0, -d / 9 * (j + 0.5), step - 0.042),
            (w, d / 9 - 0.008, 0.084),
            stain(pitchpine),
            0.009,
        )
    for s in sides:
        x = s * (w * 0.5 - 0.09)
        col = board("8c4733")
        for y in (-0.114, -d - 0.061):
            box((x, y, step * 0.483), (0.146, 0.144, step - 0.077), col, 0.011)
            box((x, y, 0.063), (0.227, 0.221, 0.192), sillstone, 0.011)
        beam((x, -d - 0.097, 0.277), (x, -0.126, step - 0.28), 0.106, oldwhite, 0.009)
        box((x, -d * 0.5, step - 0.182), (0.191, d + 0.184, 0.21), col, 0.014)
        start = -length + run * 0.5
        beam(
            (x - s * 0.062, start, rise - 0.153),
            (x - s * 0.062, -d, step - 0.095),
            0.207,
            col,
            0.016,
        )
        for j in (0, 4, 8, 13, 17):
            y = start + j * run
            h = (j + 1) * rise
            box((x, y, h + 0.407), (0.098, 0.1, 1.211), juniper, 0.011)
            disk((x + s * 0.051, y, h - 0.116), 0.032, 0.022, tin, X, n=7)
        box((x, -0.072, step + 0.479), (0.101, 0.113, 1.122), juniper, 0.009)
        for height, thick in ((0.513, 0.053), (1.011, 0.098)):
            beam(
                (x, start, rise + height),
                (x, -d - 0.5 * run, step + height),
                thick,
                juniper,
                0.009,
            )
            box(
                (x, -(d + 0.23) * 0.5, step + height),
                (thick, d + 0.17, thick),
                juniper,
                0.009,
            )
        for y, h in ((start, rise), (-d - 0.5 * run, step), (-0.072, step)):
            cyl((x, y, h + 1.087), 0.103, 0.112, oldwhite, n=8, r2=0.039)
    for y in (-0.114, -d - 0.061):
        beam((-0.783, y, 0.252), (0.783, y, step - 0.348), 0.113, col, 0.009)
        beam((-0.783, y, step - 0.348), (0.783, y, 0.252), 0.113, col, 0.009)


def stone_flight():
    edit(
        "Divided the eight shallow steps into five courses of dressed stone with a paved upper landing. Cast handrails, cut the cheek walls to the slope and marked the clear walking line between them."
    )
    w, count, d = 4.61, 8, 1.60
    h, run = 0.158 * count, 0.423
    length = count * run + d
    kit("stairs", w + 0.514, length, p=(0, 0, h), rise=h)
    socket("Foot", (0, -length, 0))
    socket("Top", (0, 0, h))
    route_mark("Top", 3.682, 2.103, "walk", (0, -d * 0.5, h + 0.03), length=d - 0.061)
    stair_course((0, -d, 0), w, count)
    box(
        (0, -0.5 * d, 0.5 * (h - 0.09)), (w, d, h - 0.09), tone(sillstone, 0.827), 0.009
    )
    for j in range(3):
        for x in row(5, w / 5):
            box(
                (x, -(j + 0.5) * d / 3, h - 0.049),
                (w / 5 - 0.009, d / 3 - 0.01, 0.098),
                stain(sillstone),
                0.009,
            )
    for s in sides:
        with at((s * (w * 0.5 + 0.117), 0, 0), rot=SIDE):
            poly(
                [
                    (-length, 0),
                    (0, 0),
                    (0, h + 0.427),
                    (-d, h + 0.427),
                    (-length, 0.427),
                ],
                0,
                0.247,
                beige,
            )
            beam((-length, 0.423, 0), (-d, h + 0.423, 0), 0.281, creamery, 0.016)
            box((-d * 0.5, h + 0.423, 0), (d, 0.281, 0.281), creamery, 0.009)
            for y, l in ((-length, 0.699), (-d, h + 0.711), (-0.167, h + 0.711)):
                box((y, l * 0.5, 0), (0.368, l, 0.346), sillstone, 0.018)
                box((y, l + 0.016, 0), (0.481, 0.117, 0.453), creamery, 0.017)
                box((y, l - 0.076, 0), (0.391, 0.063, 0.385), basalt, 0.009)
                ell((y, l + 0.217, 0), 0.188, creamery, n=10, m=6)


def escape_link():
    edit(
        "Built a modular two-flight fire escape with a turning landing, tube guards and a continuous return. Both floor edges now match a 3.204 m storey. Marked the route from the outside foot to the upstairs door."
    )
    iron_flights(O, 1)
    kit("stairs", 6.486, 2.963, p=(2.4, 0, step), rise=step)
    socket("Top", (2.4, 0, step))
    socket("Foot", (2.4, -2.963, 0))
    for x in (-3.088, 3.088):
        for y in (-0.156, -2.807):
            box((x, y, 0.071), (0.396, 0.372, 0.23), basalt, 0.021)
    for j in (-1, 1):
        s = j
        z = step if s > 0 else step * 0.5
        for t in (-0.329, -2.693):
            beam(
                (3.063 * s, t, z - 0.693), (2.212 * s, t, z - 0.137), 0.081, iron, 0.007
            )


def open_freight():
    edit(
        "Set the platform to the pickup bed, built rubber impact blocks and side guards and left an open transfer lane behind the dock. Matched the garage shutter and tested the marked cargo handoff."
    )
    h = deck_top[1]
    kit("landing", 6.159, 3.249, p=(0, 0, h), doors=[612])
    key = berth(0, 0, h, 1, 1, 340, 6.159, ledge=3.249, paint=lab_blue)
    socket(key, (0, 0, h))
    route_mark(key, 3.53, 3.164, "freight", (0, 0, h + 0.038), length=1.537)
    source.model.info["berths"][key]["travel"] = 1.226
    # Anti-slip shoulders and alternating hazard tape sit outside the path.
    for s in sides:
        x = s * 2.181
        box((x, -1.74, h + 0.003), (0.624, 2.817, 0.012), gun, 0.003)
        for y in row(13, 0.208):
            box((x, y - 1.74, h + 0.016), (0.575, 0.053, 0.029), tin, 0.009)
        box((s * 1.759, -1.739, h + 0.002), (0.112, 2.881, 0.008), signal, 0.002)
        box((s * 2.206, -3.241, 0.398), (0.693, 0.101, 0.376), rubber, 0.036)
        for u in row(4, 0.144):
            box((s * 2.206 + u, -3.298, 0.398), (0.061, 0.034, 0.32), coal, 0.01)
        for k in range(6):
            a = 0.403 + 0.366 * k
            poly(
                [
                    (s * a, 0.677),
                    (s * (a + 0.177), 0.677),
                    (s * (a + 0.305), 0.785),
                    (s * (a + 0.129), 0.785),
                ],
                3.327,
                0.011,
                signal,
                F,
            )
        for y in (-0.341, -2.876):
            box((2.808 * s, y, h + 0.037), (0.347, 0.249, 0.099), iron, 0.017)
            for dx in sides:
                disk(
                    (2.808 * s + 0.122 * dx, y, h + 0.089), 0.032, 0.026, brass, Z, n=6
                )
    for s in sides:
        with at((s * 3.014, -1.741, 0.379), rot=(0, 0, s * P * 0.5)):
            box(O, (2.736, 0.07, 0.344), lab_blue, 0.012)
            for a in row(9, 0.283):
                box((a, -0.048, 0), (0.142, 0.031, 0.098), tin, 0.01)
    box((0, -3.236, 0.382), (1.046, 0.093, 0.442), lab_blue, 0.012)
    enamel((0, -3.291, 0.383), "A1", 0.309, creamery, width=0.592, depth=0.026)


def quoin():
    edit(
        "Returned the masonry around a genuine external corner, alternating the long and short beds. Added a projecting dressed base course, stepped cornice and two orthogonal wall datums. Repeat height is one storey."
    )
    kit("corner", 0.894, step, returns=[0.894, 0.894])
    socket("WallA", (0.894, 0, 0))
    socket("WallB", (0, 0.894, 0))
    socket("Top", (0, 0, step))

    def elbow(z, h, w, d, a, c):
        r = 0.047
        back = 0.084 - 0.30 * a
        pts = [
            (-a, -a + r),
            (-a + r, -a),
            (w - r, -a),
            (w, -a + r),
            (w, back),
            (back, back),
            (back, d),
            (-a + r, d),
            (-a, d - r),
        ]
        poly(pts, z + 0.5 * h, h, c)

    elbow(0.012, 0.218, 0.812, 0.812, 0.172, basalt)
    elbow(0.226, 0.089, 0.776, 0.776, 0.148, sillstone)
    elbow(0.303, 0.051, 0.712, 0.712, 0.122, creamery)
    elbow(0.338, 2.574, 0.463, 0.463, 0.069, joint)
    for i in range(8):
        w, d = (0.817, 0.472) if i % 2 else (0.472, 0.817)
        z = 0.354 + i * 0.317
        c = stain(sillstone, 0.112)
        elbow(z, 0.312, w, d, 0.122, c)
        elbow(z + 0.029, 0.259, w - 0.041, d - 0.041, 0.143, tone(c, 1.068))
        for t in sides:
            if (i + t) % 4 == 0:
                p = (
                    (w - 0.142, -0.143, z + 0.16)
                    if t == 1
                    else (-0.143, d - 0.142, z + 0.16)
                )
                disk(p, 0.023, 0.012, basalt, F if t == 1 else X, n=7)
    elbow(2.896, 0.122, 0.703, 0.703, 0.131, creamery)
    elbow(3.018, 0.075, 0.847, 0.847, 0.192, sillstone)
    elbow(3.093, 0.111, 0.894, 0.894, 0.217, creamery)


def vine_bloom(p, size, rose, angle):
    with at(p, (1.32, rng().uniform(-0.27, 0.27), angle), size):
        for j in range(5):
            with at(rot=(0, 0, j * T / 5)):
                ell(
                    (0, 0.502, 0.096),
                    (0.424, 0.53, 0.198),
                    stain(rose, 0.102),
                    (0.28, -0.158, 0.027),
                    n=7,
                    m=3,
                )
        for j in range(3):
            with at(rot=(0, 0, j * T / 3 + 0.387)):
                ell(
                    (0, 0.237, 0.319),
                    (0.293, 0.367, 0.184),
                    tone(rose, 1.216),
                    (0.451, 0, 0.156),
                    n=6,
                    m=3,
                )
        ell((0, 0, 0.429), 0.232, "f7b530", n=6, m=3)


def rose_lattice():
    edit(
        "Interlaced two diagonal runs of battens in a pegged frame. Wove a pair of climbing rose canes across the lattice, turning each blossom towards the light. Offset the mount for the back battens."
    )
    w, h = 2.816, 3.17
    kit("trim", w + 0.186, h + 0.215, p=(0, 0.087, 0))
    for t in sides:
        with at((t * w * 0.5, -0.019, 0)):
            box((0, 0, h * 0.5), (0.145, 0.141, h), juniper, 0.014)
            for z in (0.183, h - 0.203):
                box((0, 0.064, z), (0.168, 0.114, 0.146), tin, 0.012)
                bolt((0, -0.068, z), 0.031, F, brass)
            box((0, 0, h), (0.203, 0.199, 0.071), foam, 0.013)
            cyl((0, 0, h + 0.093), 0.138, 0.151, juniper, n=4, r2=0.025)
    for z in (0.108, h - 0.108):
        box((0, -0.007, z), (w, 0.131, 0.123), juniper, 0.009)
    for t in sides:
        for k in range(-5, 6):
            a = k * 0.5
            x0 = max(-w * 0.5, 0.11 - h * 0.5 - a)
            x1 = min(w * 0.5, h * 0.5 - 0.11 - a)
            beam(
                (x0 * t, 0.023 * t, h * 0.5 + x0 + a),
                (x1 * t, 0.023 * t, h * 0.5 + x1 + a),
                0.054,
                stain(oldwhite),
                0.004,
            )
    for j, path in enumerate(
        [
            [
                (-0.961, 0.061),
                (-1.122, 0.52),
                (-0.94, 1.163),
                (-0.628, 1.419),
                (-0.498, 1.926),
                (0.031, 2.439),
                (0.387, 2.52),
                (0.818, 2.468),
                (1.07, 2.784),
                (0.928, 3.103),
            ],
            [
                (-0.951, 0.073),
                (-0.616, 0.398),
                (-0.409, 0.841),
                (0.244, 1.014),
                (0.842, 0.775),
                (1.045, 1.1),
                (1.196, 1.658),
                (0.978, 1.977),
            ],
            [
                (-0.618, 1.414),
                (-0.908, 1.845),
                (-1.14, 2.441),
                (-1.095, 2.862),
                (-0.711, 2.988),
                (-0.552, 2.86),
            ],
        ]
    ):
        pts = [
            (x, -0.084 - 0.063 * sin(i * 1.37 + j), z) for i, (x, z) in enumerate(path)
        ]
        tube(pts, 0.032 - 0.004 * j, board("6d6132"), n=6)
        for k, (x, y, z) in enumerate(pts[1:]):
            for t in sides:
                angle = rng().uniform(0.681, 2.177) * t
                lobe(
                    (x, y, z),
                    (0.194, 0.359, 0.186),
                    stain("396736", 0.243),
                    (1.257, angle, 0.197 * t),
                    curve=0.356,
                    n=3,
                )
            if (k + j) % 3:
                p = (x + 0.106 * cos(k), -0.263, z + 0.063)
                stick((x, y, z), p, 0.019, "365735", n=5)
                vine_bloom(
                    p,
                    rng().uniform(0.118, 0.184),
                    "ee503e" if j != 1 else "ff8b68",
                    0.38 * sin(k),
                )


def window_herbs():
    edit(
        "Formed an enamel sill box with scrolled iron supports and drainage holes. Planted three loose clumps of marigolds among sage and trailing nasturtiums. Exposed the wall fixings for placement below a sill."
    )
    w = 2.227
    kit("trim", w + 0.094, 1.12, p=(0, 0.087, 0))
    box((0, -0.312, 0.013), (w, 0.433, 0.38), gloss("27786c"), 0.037)
    box((0, -0.312, 0.176), (w + 0.094, 0.506, 0.08), gloss("418e79"), 0.016)
    box((0, -0.312, 0.213), (w - 0.076, 0.354, 0.039), "533530", 0.016)
    for z in (-0.106, 0.101):
        box((0, -0.528, z), (w - 0.028, 0.013, 0.026), brass, 0.005)
    for x in row(3, 0.839):
        box((x, -0.039, -0.192), (0.103, 0.086, 0.634), gun, 0.009)
        box((x, -0.291, -0.198), (0.098, 0.533, 0.061), gun, 0.009)
        beam((x, -0.034, -0.481), (x, -0.473, -0.202), 0.05, gun, 0.005)
        with at((x, -0.175, -0.282), rot=SIDE):
            ring(O, 0.073, 0.018, gun, Z, n=12, k=5)
        bolt((x, -0.079, -0.461), 0.031, F, brass)
    for x in row(6, 0.374):
        cyl((x, -0.314, -0.186), 0.044, 0.034, rubber, n=8)
    for i, x in enumerate(row(9, 0.231)):
        p = (x, -0.331, 0.219)
        for j in range(4):
            lobe(
                p,
                (0.141, rng().uniform(0.239, 0.463), 0.192),
                stain("467342" if i % 2 else "89a863", 0.127),
                (rng().uniform(0.35, 1.26), 0.133, T * j / 4 + 0.766 * i),
                curve=-0.415,
                n=4,
            )
        if i % 3 != 1:
            for j in range(2):
                a = (
                    x + (-1 if j else 1) * 0.082,
                    -0.242 - 0.195 * j,
                    rng().uniform(0.513, 0.718) - j * 0.124,
                )
                stick(p, a, 0.018, "507440", 0.013, n=5)
                vine_bloom(
                    a,
                    0.124 + j * 0.021,
                    "ff9521" if i % 2 else "db5238",
                    0.347 * cos(i),
                )
        if i in (2, 5, 8):
            pts = [
                p,
                (x, -0.559, 0.314),
                (x - 0.053, -0.628, 0.167),
                (x + 0.103, -0.681, 0.037),
                (x + 0.049, -0.648, -0.141),
                (x - 0.133, -0.619, -0.207),
            ]
            tube(pts, 0.017, "497537", n=5)
            for j, (u, v, z) in enumerate(pts[1:]):
                ell(
                    (u + (-1) ** j * 0.07, v, z),
                    (0.126, 0.044, 0.113),
                    stain("49884b", 0.226),
                    (0.487, 0.737 * j, 0.418),
                    n=7,
                    m=3,
                )
