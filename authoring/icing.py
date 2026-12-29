"""The three-tier carriage cake. All the piping is geometry, down to the boutonnière."""

from forms import *

sugar = "fff6e7"
parfait = "f6d9ce"
fondant = "f98699"
coralbud = "e75371"
pistachio = "83a548"
suit = "23354a"
web = "Fff7414"


def piped_rose(p, r, rot, c=fondant, greenery=True):
    with at(p, rot, r):
        if greenery:
            for sx in sides:
                with at((sx * 0.32, 0, 0.04), (0.11, sx * 0.16, -sx * 1.38)):
                    lobe(O, (0.8, 1.43, 1.28), pistachio, fold=0.097, curve=-0.08, n=4)
                    tube(
                        [(0, 0, 0.018), (0.018, 0.67, -0.049), (0.056, 1.37, -0.051)],
                        [0.046, 0.025, 0.01],
                        "bad467",
                        5,
                    )
        ell((0, 0, -0.225), (0.457, 0.471, 0.446), mix(c, cherry, 0.24), n=9, m=5)
        ell((0, 0, 0.125), (0.775, 0.768, 0.38), mix(c, cherry, 0.27), n=12, m=5)
        # Cup each petal in section and roll its lip toward the next petal.
        for layer, (num, rad, width, h0, h1, phase) in enumerate(
            (
                (5, 0.807, 1.032, 0.15, 0.523, 0.73),
                (4, 0.505, 1.223, 0.27, 0.713, 0.35),
                (3, 0.23, 1.392, 0.44, 0.818, 0.06),
            )
        ):
            for j in range(num):
                p0 = T * j / num + phase + layer * 0.24
                tint = mix(c, "bf2041", 0.108 * layer + 0.045 * (j % 2))
                sections = []
                for k in range(7):
                    u = k / 6
                    v = 0.15 + 0.85 * sin(P * u) ** 0.71
                    a = p0 + (2 * u - 1) * width
                    lip = rad + 0.107 * (u - 0.5) + 0.114 * (v - 1)
                    top = h0 + (h1 - h0) * v + 0.032 * sin(a * 3)
                    low = h0 - 0.151
                    sections.append(
                        [
                            (r0 * cos(a), r0 * sin(a), z0)
                            for r0, z0 in [
                                (lip * 0.56, low),
                                (lip * 0.782, top - 0.091 * v),
                                (lip - 0.058, top),
                                (lip + 0.048 * v, top + 0.013),
                                (lip + 0.123 * v, top - 0.085 * v),
                                (lip - 0.023, low),
                            ]
                        ]
                    )
                skin(sections, tint)
        path = [
            (0.19 * (1 - u) * cos(7 * u), 0.19 * (1 - u) * sin(7 * u), 0.625 + 0.16 * u)
            for u in (j / 14 for j in range(15))
        ]
        tube(
            path,
            [0.117 - 0.071 * j / 14 for j in range(15)],
            mix(c, coralbud, 0.41),
            n=6,
        )


def figure(girl):
    skin_col = "eea476" if girl else "e59a69"
    hair = "8e4628" if girl else "44262b"
    dark = "4e2724" if girl else "301f24"
    cloth = sugar if girl else suit
    for s in sides:
        if not girl:
            ell((s * 0.033, -0.013, 0.019), (0.032, 0.052, 0.022), "372631", n=10, m=5)
            stick(
                (s * 0.033, 0, 0.026),
                (s * 0.027, 0, 0.117),
                0.024,
                "223144",
                0.028,
                n=10,
            )
    if girl:
        turned(
            O,
            [
                (0.102, 0),
                (0.117, 0.013),
                (0.112, 0.049),
                (0.063, 0.146),
                (0.05, 0.18),
                (0.059, 0.215),
                (0.036, 0.235),
            ],
            sugar,
            24,
            lambda a, r, z, j: (
                (r + 0.006 * cos(8 * a)) * cos(a),
                (r + 0.006 * cos(8 * a)) * sin(a),
                z,
            ),
            lambda a, r, z, j: mix("ffe0d0", sugar, 0.5 + 0.5 * sin(a * 8)),
        )
        ring((0, 0, 0.153), 0.06, 0.009, "f6b39f", n=16, k=6)
        for x, y in circle(13):
            ell((x * 0.047, y * 0.047, 0.226), 0.007, "fffef3", n=6, m=4)
    else:
        press(
            O,
            [
                (0.092, 0.122, 0.096, 0.027),
                (0.102, 0.142, 0.108, 0.041),
                (0.209, 0.151, 0.109, 0.037),
                (0.234, 0.099, 0.086, 0.03),
            ],
            suit,
            n=3,
        )
        poly([(-0.04, 0.223), (0, 0.139), (0.04, 0.223)], 0.055, 0.009, sugar, F)
        for s in sides:
            with at(scale=(s, 1, 1)):
                poly(
                    [
                        (0.04, 0.23),
                        (0.073, 0.197),
                        (0.048, 0.18),
                        (0.057, 0.164),
                        (0, 0.126),
                    ],
                    0.054,
                    0.008,
                    "395270",
                    F,
                )
                ell((0.023, -0.066, 0.212), (0.024, 0.014, 0.019), cherry, n=8, m=4)
        for z in (0.109, 0.134):
            disk((0, -0.055, z), 0.006, 0.009, gilt, n=7)
        ell((0, -0.073, 0.211), 0.012, red, n=9)
        lobe((0.044, -0.063, 0.171), (0.021, 0.039, 0.04), leaf, rot=(1.43, 0, -0.37))
        ell((0.051, -0.07, 0.19), (0.018, 0.014, 0.017), coralbud, n=9)
    for s in sides:
        if girl:
            elbow = (s * 0.078, -0.055, 0.168)
            end = (s * 0.025, -0.096, 0.19)
            capsule((s * 0.06, -0.006, 0.207), elbow, 0.017, skin_col, n=9)
            capsule(elbow, end, 0.015, skin_col, n=8)
            ell((s * 0.066, -0.015, 0.207), (0.025, 0.027, 0.031), sugar, n=9)
        else:
            end = (s * (0.097 if s < 0 else 0.094), -0.023, 0.122)
            capsule((s * 0.06, 0, 0.198), end, 0.022, suit, 0.018, n=9)
            cyl(end, 0.019, 0.018, sugar, n=9)
        ell((end[0], end[1] - 0.009, end[2] - 0.011), 0.018, skin_col, n=8, m=5)
    if girl:
        for x, z in ((0, 0.218), (-0.031, 0.183), (0.033, 0.189)):
            ell((x, -0.123, z - 0.004), (0.039, 0.025, 0.036), leaf, n=8)
            with at((x, -0.142, z), (1.429, 0, 0)):
                for u, v in circle(5):
                    ell((0.019 * u, 0.019 * v, 0), 0.016, pink if x else rose, n=7, m=4)
                ell((0, 0, 0.011), 0.017, sugar, n=8)
        for s in sides:
            stick(
                (s * 0.006, -0.112, 0.187),
                (-s * 0.018, -0.108, 0.125),
                0.006,
                leaf,
                n=6,
            )
    # Heads turn toward each other. The veil falls clear of the bouquet.
    cyl((0, 0, 0.24), 0.031, 0.064, skin_col, n=9)
    with at(
        (0, 0, 0.324), (-0.026, -0.089 if girl else 0.046, -0.183 if girl else 0.197)
    ):
        ell(O, (0.116, 0.102, 0.112), skin_col, n=20, m=12, q=0.918)
        for s in sides:
            ell((s * 0.111, 0, -0.014), (0.022, 0.019, 0.028), skin_col, n=9, m=5)
            ell((s * 0.041, -0.097, -0.014), (0.011, 0.008, 0.016), eye, n=10, m=5)
            ell((s * 0.041 - 0.003, -0.104, -0.008), 0.0031, white, n=6, m=4)
            ell(
                (s * 0.067, -0.079, -0.036),
                (0.019, 0.007, 0.012),
                "f4796c",
                rot=(0, 0, s * 0.561),
                n=9,
            )
            tube(
                [
                    (s * 0.024, -0.097, 0.018),
                    (s * 0.039, -0.094, 0.024),
                    (s * 0.055, -0.088, 0.02),
                ],
                0.0033,
                dark,
                n=5,
            )
            if girl:
                ell((s * 0.118, -0.02, -0.039), 0.011, gilt, n=8)
        ell((0, -0.104, -0.029), (0.011, 0.007, 0.008), tone(skin_col, 1.038), n=8)
        tube(
            [
                (-0.022, -0.095, -0.043),
                (-0.008, -0.093, -0.052),
                (0.007, -0.093, -0.052),
                (0.022, -0.095, -0.043),
            ],
            0.0033,
            umber,
            n=6,
        )
        ell((0, 0.023, 0.036), (0.126, 0.103, 0.104), hair, n=15, m=9)
        if girl:
            ell((0, 0.058, 0.119), (0.077, 0.065, 0.067), hair, n=13)
            for s in sides:
                ell(
                    (s * 0.063, -0.062, 0.081),
                    (0.074, 0.042, 0.039),
                    hair,
                    rot=(0, s * 0.581, 0),
                    n=12,
                )
                ell(
                    (s * 0.106, -0.022, 0.029),
                    (0.019, 0.037, 0.065),
                    hair,
                    rot=(0, -s * 0.34, 0),
                    n=9,
                )
                for j in range(3):
                    ell(
                        (s * (0.008 + 0.021 * j), -0.007 - 0.009 * j, 0.117),
                        0.012,
                        gilt if not j else sugar,
                        n=8,
                        m=4,
                    )
            with at((0, 0.075, 0.118), (0.21, 0, 0)):
                # Pointed pleats in a widening bell.
                with at(scale=(1, 0.382, 1)):
                    turned(
                        O,
                        [
                            (0.149, -0.274),
                            (0.171, -0.258),
                            (0.151, -0.217),
                            (0.134, -0.102),
                            (0.112, -0.065),
                            (0.054, -0.005),
                            (0.039, 0.008),
                        ],
                        "fff7f7",
                        24,
                        lambda a, r, z, k: (
                            (r + 0.012 * sin(8 * a)) * cos(a),
                            (r + 0.012 * sin(8 * a)) * sin(a),
                            z + 0.008 * cos(4 * a) if k < 2 else z,
                        ),
                    )
        else:
            for s in sides:
                ell((s * 0.105, -0.021, 0.033), (0.022, 0.036, 0.061), hair, n=10)
            ell(
                (-0.031, -0.062, 0.082),
                (0.097, 0.054, 0.051),
                hair,
                rot=(0, -0.309, -0.165),
                n=14,
                m=8,
            )
            ell(
                (0.083, -0.059, 0.061),
                (0.056, 0.035, 0.033),
                hair,
                rot=(0, 0.503, 0),
                n=10,
            )
            ell(
                (-0.02, -0.029, 0.129),
                (0.072, 0.047, 0.025),
                hair,
                rot=(0.3, -0.22, 0),
                n=10,
            )


def cake():
    press(
        O,
        [
            (0, 1.469, 1.412, 0.427),
            (0.018, 1.503, 1.442, 0.443),
            (0.078, 1.503, 1.442, 0.443),
            (0.092, 1.49, 1.438, 0.432),
        ],
        board("bb7540"),
        n=6,
    )
    gasket((0, 0, 0.061), 1.501, 1.439, 0.443, 0.005, board("653029"), Z, 6, 5)
    lathe(
        O,
        [(0.708, 0.09), (0.724, 0.104), (0.715, 0.131), (0.68, 0.139)],
        "f5d8ab",
        n=48,
    )
    ring((0, 0, 0.119), 0.719, 0.006, gilt, n=44, k=5)
    socket("Board", O)
    # The two straps end in brass keeper plates on the removable board.
    # They can come off as a pair before the load starts to sway.
    for s in sides:
        socket("Strap_" + ("L" if s < 0 else "R"), (s * 0.61, 0, 0.721))
        for t in sides:
            press(
                (s * 0.61, t * 0.479, 0.092),
                [(0, 0.128, 0.079, 0.023), (0.021, 0.121, 0.073, 0.024)],
                brass,
            )
            for u in sides:
                bolt((s * 0.61 + 0.049 * u, t * 0.479, 0.116), 0.01, Z, gun)
    with part("Harness"):
        for s in sides:
            x = s * 0.61
            route = [
                (x, -0.479, 0.106),
                (x, -0.475, 0.276),
                (x, -0.47, 0.376),
                (x, -0.427, 0.604),
                (x, -0.382, 0.675),
                (x, -0.352, 0.706),
                (x, -0.313, 0.721),
                (x, 0.313, 0.721),
                (x, 0.352, 0.706),
                (x, 0.382, 0.675),
                (x, 0.427, 0.604),
                (x, 0.478, 0.422),
                (x, 0.479, 0.106),
            ]
            strip(route, 0.089, 0.021, web)
            for u in sides:
                tube(
                    [
                        (x + 0.037 * u, y, z - 0.009 if abs(y) < 0.42 else z)
                        for x, y, z in route
                    ],
                    0.0033,
                    "ffab43",
                    5,
                )
            with at((x, -0.478, 0.288), (-0.024, 0, 0), (0.902, 0.903, 1)):
                box(O, (0.127, 0.035, 0.158), iron, 0.009)
                for u in sides:
                    box((0.064 * u, -0.017, 0), (0.017, 0.066, 0.156), brass, 0.006)
                    cyl((0, -0.017, 0.067 * u), 0.018, 0.153, gilt, X, n=9)
                    bolt((u * 0.08, -0.018, -0.035), 0.016, X, steel)
                box((0, -0.036, 0), (0.091, 0.022, 0.053), coal, 0.005)
                cyl((0, -0.049, 0.007), 0.011, 0.126, gun, X, n=8)
                strip(
                    [(0, -0.029, -0.051), (0, -0.049, -0.108), (0, -0.054, -0.136)],
                    0.069,
                    0.012,
                    web,
                )
    note(load="upright", fits="0001", presentation_yaw=180, travel_part="Harness")
    focus(
        "Harness",
        "Travel straps bolt to the board. Hide the Harness node for plating or before tipping the bottom tier.",
    )

    # The seams sit just inside the piping so short angular poses are possible.
    def tier(j, z, r, h):
        key = "Tier_" + str(j + 1)
        with part(key, (0, 0, z)):

            def contour(a, rad, v, k):
                rr = rad + 0.0042 * sin(5 * a + j) + 0.0033 * cos(3 * a + j + 0.7 * v)
                return (
                    rr * cos(a),
                    rr * sin(a),
                    v + (0.0043 * sin(a * 5 + 0.33 * j) if k in (2, 3, 4, 5, 6) else 0),
                )

            profile = [
                (r - 0.062, -0.006),
                (r - 0.021, 0.008),
                (r - 0.006, 0.053),
                (r, 0.29 * h),
                (r + 0.003, h - 0.103),
                (r - 0.003, h - 0.056),
                (r - 0.029, h - 0.018),
                (r - 0.067, 0 + h - 0.001),
                (r - 0.132, h),
            ]
            turned(
                (0, 0, z),
                profile,
                sugar,
                48,
                contour,
                lambda a, rad, v, k: mix(
                    "f5d8cb", "fffaf0", min(1, 0.54 + v / h * 0.46 + 0.064 * sin(5 * a))
                ),
            )
            count = 10 - 2 * j
            for k in range(count):
                a0 = T * k / count - P * 0.5 - (P / count if j else 0)
                dh = rng().uniform(0.129, 0.152) - 0.009 * j
                path = []
                for step in range(13):
                    u = step / 12
                    a = a0 + u * T / count
                    rho = r + 0.01 + 0.004 * sin(5 * a + j)
                    path.append(
                        (
                            rho * cos(a),
                            rho * sin(a),
                            z + h - 0.111 - dh * sin(P * u) ** 0.713,
                        )
                    )
                tube(path, 0.023 - j * 0.002, "ff8fa3", 7)
                ell(path[0], (0.038, 0.038, 0.044), "ff9db0", n=9, m=5)
            # Individual hand-piped shells, flatter at the base and pinched at the leading edge.
            count = [31, 25, 18][j]
            for k in range(count):
                a = k * T / count - 0.4
                radius = (r + 0.003) * P / count
                with at((r * cos(a), r * sin(a), z + 0.033), (0.02, 0.045, a)):
                    ell(
                        (0, 0, 0.005),
                        (0.05, 0.99 * radius, 0.051),
                        sugar,
                        (0.132, 0, -0.11),
                        n=9,
                        m=6,
                        q=0.892,
                    )
            # Sides are kept clear around the board straps.
            layouts = [
                ((-2.16, 0.087), (0.963, 0.091), (2.141, 0.096)),
                ((-2.22, 0.125), (-0.711, 0.115), (1.33, 0.097)),
                ((-1.056, 0.117), (-2.873, 0.093), (2.073, 0.102)),
            ]
            for idx, (a, scale) in enumerate(layouts[j]):
                with at(rot=(0, 0, a)):
                    with at(
                        (r + (0.027 if j == 0 else 0.053), 0, z + 0.114), (0, 1.13, 0)
                    ):
                        piped_rose(
                            O,
                            scale,
                            (0, 0, 1.414 + 0.343 * idx),
                            ("f6768c", "f8889b", "df5d72")[idx],
                        )
            if j < 2:
                tier(j + 1, z + h, [0.503, 0.351][j], [0.465, 0.394][j])
            else:
                with part("Topper", (0, 0, z + h)):
                    # A rounded boss remains bedded in the icing through the swivel.
                    lathe(
                        (0, 0, z + h),
                        [
                            (0.21, -0.094),
                            (0.246, -0.062),
                            (0.27, -0.039),
                            (0.279, -0.011),
                            (0.277, 0.003),
                            (0.262, 0.009),
                        ],
                        "ffe7db",
                        28,
                    )
                    for s in sides:
                        with at(
                            (s * 0.118, 0, z + h + 0.009), (0, 0, -s * 0.085), 0.91
                        ):
                            figure(s > 0)
                    socket("Couple", (0, 0, z + h))
                motion("Topper", "z", [-6, 6])
        motion(key, "z", [[-2, 2], [-4, 4], [-6, 6]][j])

    tier(0, 0.137, 0.681, 0.567)
    edit(
        "Reshaped three fondant tiers with layered pink roses, piped swags and pearl borders. Sculpted a sugar couple with lapels, bouquet and veil. Two removable travel straps buckle onto a close-cut wooden board sized for both revolving counters. Each tier tilts with everything above it"
    )
