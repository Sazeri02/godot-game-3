"""Air mail, rescue flights and local connections.

Book 13 measures the pad from the rotor axis, the balloon ground from
the wicker floor and the gondola cable from its two traction rollers.
The tram is on standard 1.447 metre streetside rail centres.
"""

from harbor11 import *

RESCUE = "ee6124"
RESCUE_GOLD = "ffc034"
AVIATION = "b82e27"


def laid_glass(beam, ray, m, n, trim=SEAL):
    # Fit each pane to the actual hull triangles. Keep a slight dark gasket
    # outside the wall so even the far mesh retains the window silhouette.
    rows = []
    edges = []
    for i in range(m + 1):
        inner = []
        outer = []
        path = []
        for j in range(n + 1):
            p, v = ray(i / m, j / n)
            q, r = beam(p, v)
            assert q is not None
            if r.dot(v) < 0:
                r = -r
            inner.append(q - r * 0.015)
            outer.append(q + r * 0.021)
            path.append(q + r * 0.017)
        rows.append(outer + list(reversed(inner)))
        edges.append(path)
    skin(rows, "J245875")
    outline = (
        edges[0][:-1]
        + [p[-1] for p in edges[:-1]]
        + list(reversed(edges[-1]))[:-1]
        + [p[0] for p in reversed(edges[1:])]
    )
    tube(outline, 0.019, trim, n=7, loop=True)
    return edges


def helicopter_glass():
    shoot = probe()
    p = V((0, -0.99, 1.762))
    for s in sides:

        def aim_at(i, j):
            a = 0.037 + i * (1.277 + 0.116 * j)
            b = (-0.286 + 0.246 * i) + j * (0.964 - 0.241 * i)
            return p, V((s * sin(a) * cos(b), -cos(a) * cos(b), sin(b)))

        outer = laid_glass(shoot, aim_at, 16, 12, "343948")
        tube([outer[k][9] for k in range(1, 8)], 0.009, "477f98", n=6)
        for y0, y1, top, end in [
            (-0.978, -0.113, 2.378, 1.557),
            (0.026, 0.894, 2.325, 1.601),
        ]:

            def aim_side(i, j):
                y = y0 + (y1 - y0) * i
                z = end + j * (top - end)
                return V((0, y, z)), V((s, 0, 0))

            laid_glass(shoot, aim_side, 8, 6)
        # A shallow stamped door seam and a horizontal sliding handle.
        path = []
        for i in range(17):
            t = i / 16
            q, r = shoot((0, -0.952 + t * 1.882, 1.359), (s, 0, 0))
            path.append(q)
        tube(path, 0.034, "ffce59", n=8)
        for y in (-0.304, 0.722):
            q, r = shoot((0, y, 1.477), (s, 0, 0))
            stick(q, q + V((0, 0.171, 0)), 0.023, IRON11, n=9)
        for y in (-0.059, 0.961):
            path = []
            for j in range(9):
                q, r = shoot((0, y, 1.177 + j * 0.153), (s, 0, 0))
                path.append(q)
            tube(path, 0.011, "943e27", n=6)


def rescue():
    c = RESCUE
    red = AVIATION
    sections(
        [
            (-2.654, 0.174, 0.19, 1.569),
            (-2.568, 0.474, 0.431, 1.579),
            (-2.331, 0.777, 0.656, 1.611),
            (-1.913, 0.967, 0.848, 1.653),
            (-1.33, 1.048, 0.984, 1.711),
            (-0.501, 1.057, 1.024, 1.733),
            (0.552, 1.035, 0.996, 1.742),
            (1.149, 0.921, 0.84, 1.799),
            (1.563, 0.679, 0.608, 1.924),
            (1.871, 0.327, 0.361, 2.043),
        ],
        c,
        n=32,
        q=0.782,
        axis=Y,
    )
    helicopter_glass()
    # Twin roof engines on a red doghouse, power takeoff and swashplate.
    press(
        O,
        [
            (2.458, 1.556, 2.226, 0.325, 0.157),
            (2.807, 1.496, 2.182, 0.344, 0.182),
            (3.093, 1.154, 1.794, 0.281, 0.163),
            (3.162, 0.955, 1.404, 0.213, 0.151),
        ],
        red,
        n=5,
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            disk((0.479, -0.845, 2.844), 0.181, 0.134, IRON11, n=17, b=0.028)
            ring((0.479, -0.909, 2.844), 0.167, 0.032, NICKEL, Y, n=17, k=6)
            disk((0.491, 1.262, 2.873), 0.207, 0.744, IRON11, n=16, b=0.037)
            disk((0.491, 1.635, 2.873), 0.147, 0.031, SEAL, n=17, b=0.008)
            for j in range(5):
                box(
                    (0.731, -0.303 + 0.126 * j, 2.822),
                    (0.127, 0.049, 0.272),
                    IRON11,
                    0.011,
                    rot=(0.226, 0, 0),
                )
            tube(
                [
                    (0.857, -2.027, 0.332),
                    (0.857, -1.794, 0.106),
                    (0.857, -1.592, 0.066),
                    (0.857, 1.319, 0.066),
                    (0.857, 1.481, 0.133),
                ],
                0.066,
                IRON11,
                n=12,
            )
            for y in (-1.031, 0.862):
                stick((0.417, y, 1.039), (0.857, y, 0.066), 0.073, c, n=12)
                stick((0.611, y, 0.583), (0.882, y, 0.583), 0.028, NICKEL, n=9)
            stick((0.888, -1.111, 0.582), (0.888, 0.938, 0.582), 0.026, NICKEL, n=10)
    for y in (-1.031, 0.862):
        tube(
            [
                (-0.859, y, 0.055),
                (-0.419, y, 0.311),
                (0.419, y, 0.311),
                (0.859, y, 0.055),
            ],
            0.047,
            IRON11,
            n=9,
        )
    cyl((0, 0, 3.366), 0.107, 0.475, IRON11, n=13, b=0.019)
    cyl((0, 0, 3.344), 0.273, 0.117, NICKEL, n=15, b=0.023)
    for a, b in circle(3):
        stick(
            (0.291 * a, 0.291 * b, 3.013),
            (0.097 * a, 0.097 * b, 3.521),
            0.026,
            CHROME,
            n=9,
        )
    p = (0, 0, 3.65)
    with revolver("Rotor", p, "y"), at(p):
        cyl((0, 0, 0.038), 0.278, 0.166, IRON11, n=17, b=0.037)
        cyl((0, 0, 0.121), 0.179, 0.096, red, n=15, b=0.036)
        for j in range(3):
            with at(rot=(0, 0, T * j / 3 + 0.337)):
                stick((0, 0.174, 0.039), (0, 0.685, 0.039), 0.083, NICKEL, n=11)
                poly(
                    [
                        (-0.13, 0.529),
                        (0.13, 0.529),
                        (0.167, 3.938),
                        (0.124, 4.59),
                        (-0.189, 4.511),
                        (-0.174, 3.892),
                    ],
                    0.023,
                    0.057,
                    IRON11,
                )
                box((-0.021, 4.379, 0.022), (0.281, 0.144, 0.066), RESCUE_GOLD, 0.009)
    # The boom rises beneath the main disc. Landing-pad tests use its
    # whole tail arc rather than the hub centre alone.
    sections(
        [
            (1.223, 0.36, 0.41, 1.997),
            (1.738, 0.41, 0.446, 2.082),
            (4.311, 0.214, 0.237, 2.323),
            (5.88, 0.159, 0.179, 2.489),
            (6.337, 0.134, 0.153, 2.586),
        ],
        c,
        n=16,
        axis=Y,
    )
    for level in (3.427, 3.679):
        q = level - 1.738
        r = 0.431 - 0.076 * q
        sections(
            [
                (level, r, r + 0.034, 2.082 + 0.094 * q),
                (level + 0.141, r - 0.011, r + 0.023, 2.096 + 0.094 * q),
            ],
            WAX,
            n=16,
            axis=Y,
        )
    with at(rot=SIDE):
        poly(
            [
                (5.536, 2.463),
                (6.076, 3.617),
                (6.527, 3.652),
                (6.366, 2.497),
                (6.723, 1.734),
                (6.418, 1.658),
            ],
            0,
            0.151,
            red,
        )
        poly(
            [(5.967, 3.381), (6.537, 3.381), (6.517, 3.502), (6.027, 3.502)],
            0,
            0.177,
            WAX,
        )
    beacon((0, 6.243, 3.642), "Xf14d32", 0.061)
    for s in sides:
        poly(
            [
                (s * 0.036, 4.415),
                (s * 1.513, 4.667),
                (s * 1.51, 5.008),
                (s * 0.049, 4.993),
            ],
            2.383,
            0.085,
            red,
        )
        beacon((s * 1.35, 4.823, 2.426), "Xdb332b" if s < 0 else "A62cf9c", 0.061)
    cyl((0.111, 6.138, 2.693), 0.128, 0.251, NICKEL, X, n=14, b=0.016)
    p = (0.293, 6.138, 2.693)
    with revolver("TailRotor", p), at(p):
        cyl(O, 0.144, 0.111, IRON11, X, b=0.023, n=13)
        for i in range(3):
            with at(rot=(T * i / 3 + 0.164, 0, 0)):
                box((0, 0, 0.454), (0.053, 0.151, 0.797), WAX, 0.017)
                box((0, 0, 0.731), (0.062, 0.16, 0.11), red, 0.017)
    pose_set("rotors", ["Rotor", "TailRotor"])
    # The search head pans and tilts independently; its anchor carries
    # a real spotlight in the game.
    cyl((0, -1.62, 0.799), 0.087, 0.241, iron, n=13, b=0.017)
    p = (0, -1.62, 0.677)
    with limb("SearchPan", p, "y", [-69, 69]), at(p):
        cyl((0, 0, -0.044), 0.223, 0.088, IRON11, n=14, b=0.019)
        for s in sides:
            box((s * 0.211, 0, -0.167), (0.061, 0.071, 0.267), NICKEL, 0.018)
            cyl((s * 0.19, 0, -0.274), 0.051, 0.052, NICKEL, X, n=11, b=0.006)
        q = (0, 0, -0.274)
        with limb("Searchlight", q, "x", [-11, 64]), at(q, rot=(0.203, 0, 0)):
            disk(O, 0.163, 0.157, red, n=17, b=0.031)
            spot((0, -0.084, 0), 0.137)
            socket("Beam", (0, -0.171, 0))
    pose_set("scan", ["SearchPan", "Searchlight"])
    socket("Lift", (0, 0, 0.706))
    note(rotor_radius=4.6, ground=0)
    bounds_body((0, -0.423, 1.782), (2.019, 3.567, 2.138))
    bounds_body((0, 3.903, 2.277), (0.56, 4.869, 0.588))
    bounds_body((0, 6.221, 2.652), (0.334, 0.649, 1.714))
    edit(
        "Fit the rescue canopy to the curved nose and separate the two skids. Set a three-bladed rotor over the engine fairings, clear the tail rotor and aim a two-axis searchlight from under the chin."
    )


def fabric_wing(p, upper):
    with at(p):
        rows = []
        for sign_x in sides:
            for i, station in enumerate((0.356, 2.342, 3.701, 4.098, 4.369, 4.502)):
                x = sign_x * station
                shift = (0, 0, 0, 0, 0.028, 0.043)[i]
                edge = (1, 1, 1, 0.936, 0.816, 0.631)[i]
                height = (1, 1, 1, 0.912, 0.689, 0.422)[i]
                profile = [
                    (-0.8, -0.021),
                    (-0.684, -0.071),
                    (-0.199, -0.085),
                    (0.578, -0.057),
                    (0.578, 0.022),
                    (0.247, 0.066),
                    (-0.223, 0.103),
                    (-0.611, 0.092),
                    (-0.784, 0.051),
                ]
                rows.append([(x, y * edge + shift, z * height) for y, z in profile])
        skin(sorted(rows, key=lambda a: a[0][0]), "ffb647")
        for side in sides:
            with at(scale=(side, 1, 1)):
                for x in (1.481, 3.793):
                    # Contrasting doped reinforcing tape.
                    box((x, -0.114, 0.001), (0.14, 1.292, 0.201), "ffd783", 0.039)
                if upper:
                    # The stamp is an envelope, also visible at altitude.
                    cyl((2.879, -0.097, 0.091), 0.563, 0.043, WAX, n=24, b=0.009)
                    cyl((2.879, -0.097, 0.112), 0.479, 0.033, AVIATION, n=21, b=0.008)
                    box((2.879, -0.1, 0.132), (0.61, 0.436, 0.029), WAX, 0.013)
                    tube(
                        [
                            (2.598, -0.281, 0.142),
                            (2.879, -0.019, 0.147),
                            (3.16, -0.281, 0.142),
                        ],
                        0.032,
                        HULL_BLUE,
                        n=7,
                    )
                else:
                    beacon(
                        (4.318, -0.133, 0.069),
                        "Xe84a2f" if side < 0 else "A6dc797",
                        0.077,
                    )
        if upper:
            for side in sides:
                p0 = (side * 2.807, 0.611, -0.008)
                key = "Aileron" + sign(side)
                with limb(key, p0, "x", [-19, 19]), at(p0):
                    cyl(O, 0.032, 2.358, NICKEL, X, b=0.009, n=8)
                    box((0, 0.166, -0.032), (2.278, 0.329, 0.071), "f18d23", 0.031, k=2)
                    for s in sides:
                        box(
                            (s * 0.921, 0.169, -0.027),
                            (0.106, 0.328, 0.082),
                            WAX,
                            0.022,
                        )
            pose_set("bank", ["Aileron_L"])
            note(drive_ratios={"Aileron_L": {"Aileron_R": -1}})


def biplane():
    c = "cd382b"
    y = -1.223
    z = 1.631
    sections(
        [
            (-2.214, 0.61, 0.624, z),
            (-1.744, 0.747, 0.704, z),
            (-0.895, 0.726, 0.714, z),
            (0.264, 0.563, 0.564, 1.561),
            (0.974, 0.469, 0.402, 1.478),
            (2.366, 0.297, 0.26, 1.36),
            (3.256, 0.147, 0.132, 1.291),
        ],
        c,
        n=27,
        axis=Y,
    )
    # The pilot sits in a dark recessed oval behind a short windscreen.
    ell((0, 0.207, 2.096), (0.369, 0.687, 0.117), SADDLE, n=19, m=9)
    ell((0, 0.21, 2.148), (0.321, 0.607, 0.074), SEAL, n=18, m=8)
    box(
        (0, 0.58, 2.204),
        (0.501, 0.177, 0.369),
        "R8e4026",
        0.088,
        rot=(-0.184, 0, 0),
        k=3,
    )
    with at((0, -0.359, 2.286), rot=(-0.368, 0, 0)):
        flat_panel(O, 0.657, 0.354, 0.031, 0.166, "G6ebad1")
        gasket(O, 0.656, 0.355, 0.166, 0.021, CHROME)
    # Two cambered wings with close-fitting opposed ailerons.
    fabric_wing((0, -0.942, 1.201), False)
    fabric_wing((0, -1.183, 2.866), True)
    for s in sides:
        for q in (-0.612, 0.37):
            stick(
                (s * 2.969, -0.942 + q, 1.222),
                (s * 3.127, -1.183 + q, 2.849),
                0.051,
                board("894428"),
                n=10,
            )
            stick(
                (s * 0.401, -0.871 + q, 1.947),
                (s * 0.693, -1.077 + q, 2.854),
                0.047,
                c,
                n=10,
            )
            stick(
                (s * 0.699, -1.091 + q, 2.791),
                (s * 2.971, -0.927 + q, 1.262),
                0.012,
                IRON11,
                n=7,
            )
            stick(
                (s * 0.687, -0.911 + q, 1.231),
                (s * 3.128, -1.168 + q, 2.842),
                0.012,
                IRON11,
                n=7,
            )
        stick((s * 0.34, -1.557, 1.351), (s * 0.887, y, 0.381), 0.063, IRON11, n=11)
        stick((s * 0.304, -0.111, 1.282), (s * 0.887, y, 0.381), 0.061, IRON11, n=11)
        tube(
            [
                (s * 0.39, -1.981, 1.342),
                (s * 0.543, -1.823, 1.213),
                (s * 0.546, -1.527, 1.073),
            ],
            0.073,
            IRON11,
            n=11,
        )
        # Tailplane, strakes and ivory pinstriping.
        if s < 0:
            sections(
                [(1.519, 0.418, 0.36, 1.429), (1.821, 0.379, 0.325, 1.397)],
                WAX,
                n=19,
                axis=Y,
            )
        poly(
            [
                (0, 2.056),
                (s * 0.948, 2.259),
                (s * 1.424, 2.578),
                (s * 1.41, 2.897),
                (s * 0.979, 2.979),
                (0, 2.98),
            ],
            1.376,
            0.087,
            "fcac39",
        )
        stick((s * 0.176, 2.439, 1.412), (s * 0.949, 2.648, 1.421), 0.013, NICKEL, n=8)
        p = (s * 1.046, y, 0.356)
        key = "Wheel" + sign(s)
        with revolver(key, p, "x", 0.356), at(p, scale=(s, 1, 1)):
            radial(0.356, 0.204, c, "road")
    cyl((0, y, 0.356), 0.069, 1.881, iron, X, b=0.011, n=12)
    p = (0, 2.687, 0.193)
    with revolver("TailWheel", p, "x", 0.193), at(p):
        radial(0.193, 0.117, c)
    for s in sides:
        stick((s * 0.093, 2.687, 0.193), (s * 0.094, 2.383, 1.217), 0.027, NICKEL, n=9)
        stick((s * 0.094, 2.687, 0.193), (s * 0.122, 2.928, 1.29), 0.027, c, n=9)
    with at(rot=SIDE):
        poly(
            [
                (2.153, 1.382),
                (2.424, 2.069),
                (2.713, 2.392),
                (3.026, 2.431),
                (3.086, 1.318),
            ],
            0,
            0.122,
            c,
        )
        poly(
            [(2.381, 1.961), (2.463, 2.104), (3.021, 2.104), (3.031, 1.961)],
            0,
            0.139,
            WAX,
        )
    disk((0, 3.067, 1.711), 0.023, 0.037, NICKEL, n=11, b=0.004)
    with limb("Rudder", (0, 3.119, 1.691), "y", [-19, 19]):
        with at(rot=SIDE):
            poly(
                [
                    (3.108, 1.481),
                    (3.143, 2.409),
                    (3.372, 2.263),
                    (3.489, 1.733),
                    (3.412, 1.481),
                ],
                0,
                0.119,
                c,
            )
            poly(
                [(3.132, 1.961), (3.137, 2.104), (3.408, 2.104), (3.441, 1.961)],
                0,
                0.133,
                WAX,
            )
        cyl((0, 3.125, 1.673), 0.038, 0.351, NICKEL, n=8, b=0.008)
    pose_set("steer", ["Rudder"])
    # Exposed radial cylinders, engine ring and laminated wooden airscrew.
    disk((0, -2.229, z), 0.701, 0.247, IRON11, b=0.051, n=22)
    ring((0, -2.331, z), 0.661, 0.061, NICKEL, Y, n=23, k=7)
    for j in range(9):
        with at((0, -2.404, z), rot=(0, T * j / 9, 0)):
            cyl((0, 0, 0.398), 0.107, 0.317, iron, b=0.019, n=11)
            for h in (0.317, 0.411, 0.505):
                cyl((0, 0, h), 0.129, 0.043, NICKEL, b=0.006, n=11)
    disk((0, -2.482, z), 0.283, 0.361, IRON11, b=0.034, n=17)
    p = (0, -2.683, z)
    with revolver("Propeller", p, "z"), at(p):
        lathe(
            O,
            [(0.057, -0.371), (0.191, -0.311), (0.26, -0.102), (0.258, 0.019)],
            WAX,
            18,
            Y,
        )
        for s in sides:
            with at(rot=(0, 0.661 + (P if s < 0 else 0), 0)):
                sections(
                    [
                        (0.167, 0.068, 0.041, -0.12),
                        (0.426, 0.121, 0.045, -0.124, -0.044),
                        (0.919, 0.154, 0.042, -0.129, -0.094),
                        (1.171, 0.116, 0.031, -0.133, -0.096),
                        (1.258, 0.059, 0.017, -0.14, -0.081),
                    ],
                    board("a55b31"),
                    n=12,
                    q=0.833,
                    warp=lambda p, j, a: (p.x, p.y + 0.267 * p.x, p.z),
                )
                with at((-0.097, -0.161, 1.068), rot=(0, 0, 0.263)):
                    box(O, (0.293, 0.092, 0.067), WAX, 0.023)
    pose_set("airscrew", ["Propeller"])
    note(ground=0, axles=2, wheelbase=3.91)
    socket("Cockpit", (0, 0.159, 2.222))
    bounds_body((0, -0.963, 1.614), (1.323, 3.363, 1.274))
    bounds_body((0, 1.873, 1.41), (0.69, 2.761, 0.657))
    for y, z in ((-1.183, 2.866), (-0.942, 1.201)):
        bounds_body((0, y, z), (8.7, 1.219, 0.184))
    edit(
        "Round the tips of two cambered wings and paint envelope roundels on the upper fabric. Oppose the ailerons, pivot the rudder and turn a timber air screw clear of the radial engine."
    )


def gore(j, n=16):
    # Double seams take the tension at both ends. The envelope bulges
    # between them and the diamonds widen with the inflated midsection.
    mantle = [
        (0.638, 3.006),
        (0.697, 3.289),
        (1.023, 3.782),
        (1.652, 4.542),
        (2.356, 5.306),
        (2.909, 5.966),
        (3.308, 6.617),
        (3.384, 6.782),
        (3.51, 7.067),
        (3.674, 7.548),
        (3.784, 8.141),
        (3.788, 8.297),
        (3.792, 8.479),
        (3.738, 8.982),
        (3.576, 9.486),
        (3.332, 9.935),
        (2.893, 10.407),
        (2.282, 10.811),
        (1.503, 11.102),
        (0.762, 11.265),
        (0.269, 11.289),
    ]
    col = ["c63129", "ee5a21", "fdac2d", "ffe3a4"][j % 4]
    other = ["f39926", "ffd67a", "c42e26", "ef6128"][j % 4]
    p = []
    for i, (r, z) in enumerate(mantle):
        line = []
        for k in range(7):
            t = k / 6
            d = r * (0.971 + 0.029 * sin(P * t))
            a = (j + t) * T / n
            line.append((d * cos(a), d * sin(a), z))
        p.append(line)
    # Each panel has one continuous inside face and a painted outer face.
    for k0, k1, color in (
        (0, 6, col),
        (6, 7, "fce9a3"),
        (7, 11, other),
        (11, 12, "fce9a3"),
        (12, len(p) - 1, col),
    ):
        strip0 = []
        for line in p[k0 : k1 + 1]:
            strip0.append(
                line + [(x * 0.983, y * 0.983, z) for x, y, z in reversed(line)]
            )
        skin(strip0, "F" + color)
    # A kite laid over the mid-belt follows the curvature of each gore.
    stripes = []
    for i, span in zip(range(7, 12), (0.125, 1.0, 2.0, 1.0, 0.125)):
        edge = []
        for k in range(9):
            u = 3 + span * (k - 4) / 4
            lo = int(u)
            x, y, z = V(p[i][lo]).lerp(V(p[i][lo + 1]), u - lo)
            edge.append((x * 1.004, y * 1.004, z))
        stripes.append(edge + [(x * 0.987, y * 0.987, z) for x, y, z in reversed(edge)])
    skin(stripes, "F" + col)


def wicker():
    box((0, 0, 0.091), (1.543, 1.281, 0.182), board("854a29"), 0.071, k=2)
    for s in sides:
        for t in sides:
            beam(
                (s * 0.67, t * 0.548, 0.128),
                (s * 0.799, t * 0.703, 1.054),
                0.138,
                board("935029"),
                0.031,
            )
        for i in range(11):
            z = 0.173 + 0.079 * i
            width = 0.712 + 0.121 * z
            depth = 0.59 + 0.121 * z
            for j in range(2):
                r = width if j == 0 else depth
                y0 = depth if j == 0 else width
                n = 14 if j == 0 else 12
                with at(rot=(0, 0, P / 2 if j else 0)):
                    # Each strip crosses the vertical reeds on alternating sides.
                    rings = []
                    for k in range(n + 1):
                        x = r * (2 * k / n - 1)
                        y = s * (y0 + 0.023 * ((k + i) % 2 - 0.5))
                        rings.append(
                            [
                                (x, y + dy, z + dz)
                                for dy, dz in (
                                    (-0.023, -0.041),
                                    (0.023, -0.041),
                                    (0.031, 0.017),
                                    (0.02, 0.041),
                                    (-0.024, 0.041),
                                )
                            ]
                        )
                    skin(rings, board(["c5783b", "d4904a", "d99654"][i % 3]))
        for i in range(2):
            with at(rot=(0, 0, P / 2 if i else 0)):
                h = 0.59 if not i else 0.712
                for x in row(5 if not i else 4, 0.275):
                    stick(
                        (x, s * h, 0.066),
                        (1.131 * x, s * (h + 0.127), 1.089),
                        0.041,
                        board("a96937"),
                        n=7,
                    )
    for z, w, d, r, c in (
        (0.13, 1.419, 1.162, 0.061, LINE),
        (1.044, 1.678, 1.431, 0.099, SADDLE),
    ):
        gasket((0, 0, z), w, d, 0.168, r, c, Z, n=5, k=8)


def sunrise():
    for i in range(16):
        gore(i)
    ring((0, 0, 3.024), 0.63, 0.072, "F883529", n=32, k=8)
    cyl((0, 0, 11.289), 0.342, 0.088, "Fb63121", n=22, b=0.031)
    wicker()
    for side in sides:
        # Cross braces converge on a dual burner frame.
        for t in sides:
            p = (side * 0.761, t * 0.622, 1.036)
            q = (side * 0.456, t * 0.434, 2.437)
            stick(p, q, 0.034, IRON11, n=9)
            stick(p, (side * 0.699, t * 0.584, 1.332), 0.049, SADDLE, n=10)
            stick(q, (side * 0.446, t * 0.449, 3.044), 0.023, LINE, n=7)
            for s in sides:
                a = P / 4 + s * P / 8
                stick(
                    q,
                    (side * 0.636 * cos(a), t * 0.636 * sin(a), 3.033),
                    0.011,
                    LINE,
                    n=6,
                )
        cyl((side * 0.582, 0.281, 0.539), 0.161, 0.711, iron, n=13, b=0.049)
        cyl((side * 0.582, 0.281, 0.906), 0.054, 0.092, brass, n=10, b=0.011)
        tube(
            [
                (side * 0.582, 0.281, 0.949),
                (side * 0.751, 0.557, 1.11),
                (side * 0.446, 0.421, 2.339),
                (side * 0.164, 0.089, 2.357),
            ],
            0.016,
            SEAL,
            n=7,
        )
        # Ballast hangs clear of the wicker on its own short bail.
        x = side * 0.548
        stick((x, -0.667, 1.047), (x, -0.972, 1.036), 0.033, LINE, n=10)
        p = (x, -0.972, 1.005)
        key = "Ballast" + sign(side)
        with limb(key, p, "y", [-16, 16]), at(p):
            tube(
                [
                    (-0.041, 0, -0.246),
                    (-0.046, 0, -0.091),
                    (0, 0, -0.014),
                    (0.046, 0, -0.091),
                    (0.043, 0, -0.246),
                ],
                0.013,
                HANDLE,
                n=7,
            )
            sections(
                [
                    (-0.628, 0.079, 0.063),
                    (-0.561, 0.144, 0.104),
                    (-0.417, 0.146, 0.118),
                    (-0.261, 0.071, 0.053),
                    (-0.222, 0.031, 0.035),
                    (-0.143, 0.057, 0.061),
                ],
                "Fd7a76e",
                n=13,
            )
            ring((0, 0, -0.221), 0.052, 0.017, SADDLE, n=10, k=6)
            ring((0, 0, -0.477), 0.129, 0.015, "Ffbdda5", n=13, k=7)
        with at((side * 0.196, 0, 2.399)):
            turned(
                O,
                [
                    (0.115, -0.216),
                    (0.139, -0.173),
                    (0.109, -0.036),
                    (0.154, 0.149),
                    (0.181, 0.216),
                ],
                IRON11,
                n=12,
            )
            for z in row(3, 0.051):
                ring((0, 0, z + 0.047), 0.143, 0.022, brass, n=13, k=6)
            cyl((0, 0, 0.209), 0.117, 0.052, "Lffad54", n=13, b=0.014)
            socket("Fire" + sign(side), (0, 0, 0.231))
    gasket((0, 0, 2.417), 0.943, 0.883, 0.111, 0.058, iron, Z)
    stick((-0.448, 0, 2.417), (0.448, 0, 2.417), 0.047, NICKEL, n=10)
    socket("Ride", (0, 0, 0.184))
    pose_set("swing", ["Ballast_L", "Ballast_R"])
    note(ground=0)
    bounds_body((0, 0, 0.574), (1.691, 1.458, 1.143))
    bounds_body((0, 0, 8.192), (6.987, 6.987, 5.487))
    bounds_body((0, 0, 4.371), (2.927, 2.927, 2.654))
    edit(
        "Inflate sixteen separate fabric gores around a cream kite belt. Weave the tapered basket, brace two gas burners and suspend the ballast bags from leather bails above the landing floor."
    )


def ice_crystal(p, c):
    with at(p):
        for s in range(6):
            with at(rot=(0, s * T / 6, 0)):
                stick(O, (0, 0, 0.238), 0.017, c, n=7)
                for t in sides:
                    stick((0, 0, 0.091), (t * 0.054, 0, 0.157), 0.013, c, n=7)


def gondola():
    c = "c83830"
    bone = "fff4cb"
    blue = "G4c818d"
    box((0, 0, 0.069), (2.232, 2.778, 0.138), IRON11, 0.059, k=2)
    box((0, 0, 0.125), (2.122, 2.689, 0.038), NICKEL, 0.018)
    press(
        O,
        [
            (2.118, 2.111, 2.706, 0.172),
            (2.196, 2.333, 2.851, 0.244),
            (2.267, 2.361, 2.867, 0.256),
            (2.389, 2.112, 2.678, 0.216),
        ],
        bone,
        n=4,
    )
    for s in sides:
        with at((0, 1.279 * s, 0), rot=(0, 0, 0 if s < 0 else P)):
            box((0, 0, 0.507), (2.115, 0.199, 0.771), c, 0.088, k=3)
            box((0, -0.037, 0.671), (2.123, 0.162, 0.083), bone, 0.04)
            box((0, -0.016, 2.091), (2.089, 0.156, 0.164), c, 0.063)
            for t in sides:
                pane(
                    (t * 0.468, -0.031, 1.462),
                    0.887,
                    1.131,
                    0.125,
                    bone,
                    blue,
                    open=True,
                )
                box((t * 0.963, 0.013, 1.453), (0.171, 0.171, 1.284), c, 0.079, k=2)
            box((0, -0.032, 1.473), (0.089, 0.087, 1.337), c, 0.038)
            ice_crystal((0, -0.111, 0.409), bone)
            for t in sides:
                box((t * 0.683, -0.093, 0.384), (0.36, 0.041, 0.139), SEAL, 0.018)
                for i in range(3):
                    box(
                        (t * 0.684, -0.117, 0.331 + 0.046 * i),
                        (0.311, 0.023, 0.019),
                        IRON11,
                        0.005,
                    )
            box((0, 0.283, 0.349), (1.966, 0.426, 0.417), board("87472d"), 0.047)
            for y in row(4, 0.108):
                box(
                    (0, 0.273 + y, 0.569), (1.996, 0.096, 0.057), board("be6b3a"), 0.017
                )
            box((0, 0.132, 0.798), (1.949, 0.104, 0.451), "R81422c", 0.042, k=2)
            for t in sides:
                socket(
                    ("Uphill" if s < 0 else "Valley") + sign(t),
                    (t * 0.47, 0.341, 0.601),
                )
        for t in sides:
            box((s * 0.993, t * 0.918, 0.506), (0.106, 0.747, 0.779), c, 0.052, k=2)
            box((s * 0.991, t * 0.919, 0.672), (0.145, 0.747, 0.092), bone, 0.032)
            box((s * 0.987, t * 0.938, 2.102), (0.127, 0.761, 0.187), c, 0.051)
            box((s * 0.995, t * 0.576, 1.362), (0.093, 0.093, 1.687), c, 0.039)
            pane(
                (s * 0.994, t * 0.892, 1.451),
                0.563,
                1.119,
                0.092,
                bone,
                blue,
                (0, 0, P / 2 * s),
                open=True,
            )
            key = ("Uphill" if t < 0 else "Valley") + sign(s)
            limit = [0, 0.589] if t < 0 else [-0.589, 0]
            p = (s * 1.12, t * 0.291, 0.162)
            with limb(key, p, "z", limit, "slide"), at(p, scale=(s, t, 1)):
                box((0, 0, 0.371), (0.084, 0.577, 0.743), c, 0.034, k=2)
                box((0.013, 0, 0.507), (0.093, 0.575, 0.095), bone, 0.036)
                box((0, 0, 1.909), (0.083, 0.571, 0.138), c, 0.032)
                for y in (-0.256, 0.256):
                    box((0, y, 1.272), (0.064, 0.059, 1.209), c, 0.022)
                pane(
                    (0, 0, 1.294),
                    0.424,
                    1.122,
                    0.083,
                    bone,
                    blue,
                    (0, 0, P / 2),
                    open=True,
                )
                tube(
                    [
                        (0.013, -0.169, 0.423),
                        (0.062, -0.169, 0.462),
                        (0.062, -0.169, 0.631),
                        (0.018, -0.169, 0.673),
                    ],
                    0.015,
                    IRON11,
                    n=7,
                )
                bounds_body((0, 0, 0.972), (0.085, 0.577, 1.931), key=key)
            pose_set("doors", [key])
        box((s * 1.102, 0, 0.138), (0.158, 2.341, 0.045), NICKEL, 0.018)
        box((s * 1.102, 0, 2.171), (0.177, 2.369, 0.058), IRON11, 0.019)
    for s in sides:
        for t in sides:
            beam((s * 0.834, t * 0.904, 2.364), (0, 0, 2.611), 0.106, NICKEL, 0.021)
    box((0, 0, 2.509), (0.637, 0.667, 0.357), IRON11, 0.076)
    p = (0, 0, 2.6885)
    with part("Hanger", p):
        box((0, 0, 2.7635), (0.539, 0.411, 0.15), CHROME, 0.044)
        cyl((0, 0, 2.931), 0.183, 0.471, IRON11, X, b=0.034, n=15)
        for s in sides:
            cyl((s * 0.239, 0, 2.931), 0.119, 0.031, NICKEL, X, b=0.013, n=13)
        tube(
            [
                (0, 0, 2.937),
                (0.357, 0, 3.193),
                (0.361, 0, 4.582),
                (0.244, 0, 4.813),
                (0.244, 0, 5.111),
            ],
            0.109,
            NICKEL,
            n=9,
        )
        stick((0.244, -0.51, 5.126), (0.244, 0.51, 5.126), 0.079, IRON11, n=9)
        for side in sides:
            p = (0, 0.417 * side, 5.1235)
            cyl((0.236, p[1], p[2]), 0.116, 0.191, iron, X, b=0.016, n=13)
            key = "Carrier" + sign(side)
            with revolver(key, p):
                lathe(
                    p,
                    [
                        (0.207, -0.139),
                        (0.231, -0.119),
                        (0.231, -0.087),
                        (0.168, -0.054),
                        (0.159, -0.029),
                        (0.159, 0.029),
                        (0.168, 0.054),
                        (0.231, 0.087),
                        (0.231, 0.119),
                        (0.207, 0.139),
                    ],
                    CHROME,
                    24,
                    X,
                )
                cyl((-0.14, p[1], p[2]), 0.132, 0.033, IRON11, X, b=0.009, n=14)
                cyl((-0.16, p[1], p[2]), 0.081, 0.039, NICKEL, X, b=0.013, n=12)
        socket("Wire", (0, 0, 4.9195))
    note(
        carriers={"Carrier_L": 0.159, "Carrier_R": 0.159},
        wire_radius=0.044,
        threshold=0.144,
        ground=0,
    )
    bounds_body((0, 0, 0.076), (2.281, 2.699, 0.151))
    for s in sides:
        bounds_body((0, s * 1.079, 1.149), (2.063, 0.517, 2.166))
        bounds_body((s * 1.001, s * 0.693, 1.153), (0.129, 0.324, 2.151))
        bounds_body((s * 1.001, -s * 0.693, 1.153), (0.129, 0.324, 2.151))
    bounds_body((0, 0, 2.251), (2.266, 2.749, 0.239))
    edit(
        "Cut the gondola open all the way through. Slide four glazed door leaves over opposing benches and carry the frame from a pair of grooved rollers that hug an 88 mm cable."
    )


def street_bogie(key, y):
    p = (0, y, 0.321)
    with limb(key, p, "y", [-9, 9]), at(p):
        box((0, 0, 0.145), (1.004, 1.804, 0.177), IRON11, 0.051)
        cyl((0, 0, 0.284), 0.301, 0.169, NICKEL, n=15, b=0.021)
        for s in sides:
            x = s * 0.971
            box((x, 0, 0.112), (0.143, 1.867, 0.209), iron, 0.044)
            beam((s * 0.44, 0, 0.088), (x, 0, 0.088), 0.148, IRON11, 0.031)
            for t in sides:
                cyl((x, t * 0.606, 0), 0.142, 0.31, NICKEL, X, n=15, b=0.011)
                cyl((x * 1.164, t * 0.606, 0), 0.081, 0.048, iron, X, n=9, b=0.013)
                for j in range(4):
                    cyl(
                        (x, t * 0.246, 0.168 + j * 0.041),
                        0.094,
                        0.044,
                        IRON11,
                        n=12,
                        b=0.007,
                    )
        for s in sides:
            q = (0, s * 0.606, 0)
            with revolver(key + "Axle" + sign(s), q, "x", 0.321), at(q):
                cyl(O, 0.052, 1.57, iron, X, n=13, b=0.011)
                for t in sides:
                    with at((t * 0.7235, 0, 0), scale=(t, 1, 1)):
                        lathe(
                            O,
                            [
                                (0.166, -0.091),
                                (0.298, -0.089),
                                (0.321, -0.061),
                                (0.321, 0.059),
                                (0.292, 0.081),
                                (0.238, 0.067),
                                (0.214, 0.028),
                                (0.108, 0.022),
                                (0.082, 0.091),
                            ],
                            NICKEL,
                            24,
                            X,
                        )
                        cyl((0.03, 0, 0), 0.201, 0.047, IRON11, X, b=0.01, n=16)
                        cyl((0.085, 0, 0), 0.103, 0.012, iron, X, b=0.005, n=11)


def streetcar():
    green = "176758"
    trim = "fce6a9"
    wood = board("a5502b")
    clear = "G487b8d"
    dark = "093d35"
    for key, dy in (("BogieA", -2.535), ("BogieB", 2.535)):
        street_bogie(key, dy)
    pose_set("steer", ["BogieA"])
    note(
        drive_ratios={"BogieA": {"BogieB": -1}},
        rail_spacing=1.447,
        ground=0,
        axles=4,
        wheelbase=5.07,
        threshold=0.843,
    )
    # Through-aisle tram floor with a rounded end apron at either side.
    box((0, 0, 0.766), (2.622, 8.713, 0.151), IRON11, 0.057, k=2)
    box((0, 0, 0.818), (2.581, 8.562, 0.051), board("915133"), 0.022)
    box((0, 0, 2.993), (2.638, 8.631, 0.288), green, 0.137, k=3)
    press(
        O,
        [
            (3.083, 2.823, 8.904, 0.341),
            (3.183, 2.84, 8.883, 0.344),
            (3.259, 2.706, 8.817, 0.353),
            (3.337, 2.186, 8.53, 0.417),
        ],
        trim,
        n=6,
    )
    box((0, 0, 3.343), (1.303, 6.87, 0.112), green, 0.046)
    signboard = Print("123a30", 384, 96)
    signboard.text("ffd047", "5", 11, 51, 13, 61)
    signboard.text("ffefcc", "RIVERTON", 59, 51, 72, 61, track=2.011)
    for s in sides:
        with at((0, s * 4.187, 0), rot=(0, 0, P if s > 0 else 0)):
            press(
                O,
                [
                    (0.443, 2.354, 0.496, 0.207),
                    (0.71, 2.574, 0.552, 0.231),
                    (0.883, 2.592, 0.558, 0.239),
                    (1.652, 2.594, 0.551, 0.241),
                ],
                green,
                n=5,
            )
            box((0, 0.059, 0.514), (2.584, 0.711, 0.176), dark, 0.077, k=2)
            box((0, -0.088, 1.598), (2.516, 0.424, 0.159), trim, 0.073)
            box((0, -0.071, 0.909), (2.538, 0.431, 0.113), trim, 0.047)
            spot((0, -0.289, 1.237), 0.173, brass)
            for t in sides:
                disk((t * 0.811, -0.283, 1.234), 0.099, 0.078, brass, n=14, b=0.014)
                disk((t * 0.811, -0.32, 1.234), 0.077, 0.064, BRAKE, n=14, b=0.016)
                box(
                    (t * 1.177, -0.032, 2.241), (0.188, 0.361, 1.477), green, 0.089, k=2
                )
                stick(
                    (t * 1.268, 0.127, 1.076),
                    (t * 1.268, 0.127, 2.367),
                    0.023,
                    brass,
                    n=9,
                )
            for x in row(3, 0.725):
                pane((x, -0.199, 2.176), 0.673, 1.094, 0.083, trim, clear, open=True)
                if x < 0:
                    disk((x - 0.143, -0.214, 1.73), 0.033, 0.079, IRON11, n=10, b=0.004)
                    stick(
                        (x - 0.143, -0.248, 1.73),
                        (x + 0.106, -0.248, 2.238),
                        0.016,
                        IRON11,
                        n=8,
                    )
            for x in (-0.361, 0.361):
                box((x, -0.192, 2.211), (0.071, 0.083, 1.216), green, 0.026)
            box((0, -0.131, 2.881), (2.29, 0.303, 0.497), green, 0.11, k=2)
            plate((0, -0.294, 2.885), 1.749, 0.343, 0.066, 0.076, trim)
            for x in row(7, 0.203):
                box((x, -0.234, 3.197), (0.134, 0.047, 0.106), dark, 0.017)
            box((0, 0.497, 1.477), (1.27, 0.473, 0.176), wood, 0.054)
            cyl((-0.297, 0.504, 1.622), 0.087, 0.216, iron, n=12, b=0.018)
            pilot_wheel((-0.297, 0.499, 1.717), 0.176, board("7d3721"), brass, 0.191)
        # Saloon glazing separated by stout cream stanchions.
        x = s * 1.184
        box((x, 0, 1.199), (0.133, 5.38, 0.764), green, 0.031)
        box((x, 0, 0.944), (0.174, 5.378, 0.077), trim, 0.029)
        box((x, 0, 1.631), (0.172, 5.379, 0.166), trim, 0.041)
        box((x, 0, 2.811), (0.179, 5.458, 0.222), trim, 0.042)
        for j in range(7):
            y = (j - 3) * 0.766
            pane(
                (x, y, 2.214),
                0.683,
                1.037,
                0.086,
                "Fffedbf",
                clear,
                rot=(0, 0, s * P / 2),
                open=True,
            )
            box((x, y, 2.517), (0.078, 0.711, 0.039), trim, 0.013)
        for j in range(8):
            box((x, (j - 3.5) * 0.766, 2.166), (0.134, 0.097, 1.369), green, 0.028)
        for y in row(5, 1.018):
            deck_seat(s * 0.726, y, 0.84, 0.716, "R813f2b")
        tube(
            [
                (s * 0.452, -2.53, 0.828),
                (s * 0.452, -2.535, 2.663),
                (s * 0.452, 2.535, 2.663),
                (s * 0.452, 2.53, 0.828),
            ],
            0.032,
            brass,
            n=9,
        )
        for y in row(6, 0.767):
            stick((s * 0.452, y, 2.664), (s * 0.452, y, 2.472), 0.019, SADDLE, n=8)
            ring((s * 0.452, y, 2.415), 0.064, 0.014, WAX, Y, n=11, k=6)
        # Wood doors run outside the cabin below the rain lip.
        for t in sides:
            box((s * 1.187, t * 3.827, 1.822), (0.171, 0.298, 2.112), green, 0.066)
            box((s * 1.192, t * 2.689, 1.771), (0.163, 0.106, 2.103), green, 0.038)
            box((s * 1.335, t * 2.893, 0.822), (0.163, 2.18, 0.063), NICKEL, 0.013)
            box((s * 1.346, t * 2.894, 2.872), (0.14, 2.226, 0.089), green, 0.029)
            p = (s * 1.349, t * 3.214, 0.855)
            key = ("Front" if t < 0 else "Back") + "Door" + sign(s)
            with limb(key, p, "z", [-1.042, 0] if t < 0 else [0, 1.042], "slide"), at(
                p
            ):
                box((0, 0, 0.408), (0.07, 1.019, 0.816), wood, 0.026)
                for j in range(4):
                    box(
                        (s * 0.037, (j - 1.5) * 0.218, 0.406),
                        (0.022, 0.181, 0.641),
                        board("b96634"),
                        0.011,
                    )
                for y in (-0.459, 0, 0.459):
                    box((0, y, 1.303), (0.069, 0.088, 1.197), wood, 0.023)
                for y in (-0.229, 0.229):
                    pane(
                        (0, y, 1.343),
                        0.328,
                        1.079,
                        0.083,
                        "df9c4d",
                        clear,
                        rot=(0, 0, s * P / 2),
                        open=True,
                    )
                box((0, 0, 1.901), (0.071, 1.021, 0.128), wood, 0.022)
                bounds_body((0, 0, 0.98), (0.071, 1.021, 1.961), key=key)
            pose_set("doors", [key])
    # Leave the pole free to lower into the running envelope.
    p = (0, 0.042, 3.473)
    box((0, 0.042, 3.343), (0.639, 0.784, 0.071), NICKEL, 0.029)
    with limb("TrolleyPole", p, "x", [-16, 4]):
        cyl(p, 0.073, 0.448, iron, X, b=0.014, n=14)
        tip = (0, 3.51, 5.312)
        stick(p, tip, 0.063, IRON11, 0.041, n=11)
        cyl(tip, 0.068, 0.391, brass, X, b=0.011, n=14)
        for s in sides:
            cyl((s * 0.183, 3.51, 5.312), 0.088, 0.039, IRON11, X, b=0.008, n=12)
        socket("Wire", (0, 3.51, 5.38))
    pose_set("poles", ["TrolleyPole"])
    socket("Aisle", (0, 0, 0.845))
    bounds_body((0, 0, 0.746), (2.597, 8.692, 0.191))
    bounds_body((0, 0, 3.071), (2.691, 8.708, 0.403))
    for s in sides:
        bounds_body((s * 1.18, 0, 1.815), (0.172, 5.384, 2.207))
        bounds_body((0, s * 4.112, 1.733), (2.493, 0.671, 2.402))
    edit(
        "Give Riverton route 5 a varnished cabin with grab loops and four moving pocket doors. Couple two bogies in opposite yaw on 1.447 m track and fit the collector shoe to the named overhead wire."
    )
