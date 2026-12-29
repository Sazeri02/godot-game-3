"""Small fittings for Bluebell. The attachment marker supplies position at unit scale."""

from refit import *
from body_shop import pickup_fit
from tackle import guide_plate, helical


def hood():
    # Exact datum above the center seam on the hood.
    pickup_fit("Front", (0, -0.621, -0.862))
    cyl((0, 0, 0.013), 0.109, 0.026, gun, n=18)
    cyl((0, 0, 0.033), 0.102, 0.018, chrome, n=18)
    for s in sides:
        bolt((s * 0.08, 0, 0.044), 0.009, Z, iron)


def medallion(r, goldrim=True):
    pickup_fit("Front", (0, 0.114, -0.408))
    disk((0, 0.048, 0), r * 0.423, 0.053, iron, n=14)
    disk((0, 0.015, 0), r, 0.044, brass if goldrim else steel, n=24)
    disk((0, -0.007, 0), r * 0.912, 0.022, navy, n=24)
    ring((0, -0.017, 0), r * 0.885, 0.007, gilt if goldrim else chrome, Y, 24, 6)
    for x in (-r * 0.64, r * 0.64):
        bolt((x, 0.038, 0), 0.016, Y, gun)
        box((x, 0.041, 0), (0.021, 0.006, 0.004), rubber, 0, (0, 0.64, 0))


def lamb():
    medallion(0.162)
    ell((0, -0.079, 0.009), (0.129, 0.078, 0.124), cream, n=18)
    for j, (x, z) in enumerate(circle(13)):
        r = 0.035 + 0.009 * sin(j * 3.48)
        ell((x * 0.102, -0.093 + 0.004 * j * 0.085, z * 0.098 + 0.018), r, ivory, n=10)
    for s in sides:
        with at((s * 0.128, -0.142, 0.021), (0, 0.38 * s, 0.077 * s)):
            ell(O, (0.066, 0.036, 0.034), "55362d", n=12)
            ell((0, -0.028, 0), (0.043, 0.011, 0.019), "b67864", n=10)
    ell((0, -0.137, -0.016), (0.081, 0.068, 0.091), "774739", n=18)
    for s in sides:
        ell((s * 0.036, -0.198, 0.004), (0.011, 0.01, 0.014), eye, n=12)
        ell((s * 0.036 - 0.002, -0.209, 0.007), 0.0035, white, n=7)
    ell((0, -0.193, -0.041), (0.052, 0.026, 0.039), "b67758", n=12)
    for s in sides:
        ell((s * 0.014, -0.218, -0.035), (0.006, 0.005, 0.004), umber, n=8)
    stamp(
        (0, -0.216, -0.052),
        [
            (-0.018, 0.002),
            (-0.007, -0.003),
            (0, 0.002),
            (0.007, -0.003),
            (0.018, 0.002),
        ],
        choc,
        0.0027,
    )
    for x, z, r in ((0, 0.084, 0.044), (0.046, 0.065, 0.033), (-0.044, 0.069, 0.037)):
        ell((x, -0.153, z), r, ivory, n=10)
    arc((-0.007, -0.192, 0.088), 0.017, 0.004, sand, 0.18, 5.696, n=10, k=5)
    edit(
        "Sculpted a sheep badge in shallow relief with two-tone ears, a clipped wool curl, split lip and threaded brass backing"
    )


def star_cap():
    medallion(0.136)
    with at((0, -0.024, 0), axes(F)):
        border = [
            (cos(pi / 2 + j * pi / 5) * r, sin(pi / 2 + j * pi / 5) * r, 0)
            for j in range(10)
            for r in [0.099 if j % 2 == 0 else 0.047]
        ]
        pts = border + [(0, 0, 0.067)]
        for j in range(10):
            face = [pts[j], pts[(j + 1) % 10], pts[-1]]
            facet(face, [(0, 1, 2)], gilt if j % 2 else brass)
        star((0, 0, -0.003), 0.104, "ac531b", 0.01, axis=Z, ratio=0.48)
        for j in range(5):
            t = pi / 2 + (j + 0.5) * T / 5
            bolt((cos(t) * 0.093, sin(t) * 0.093, 0.011), 0.01, Z, steel)
    edit(
        "Embossed ten separate facets into a five-point hub star with an inset enamel border and five silver rivets"
    )


def mast(h, r=0.015):
    pickup_fit("Roof")
    cyl((0, 0, 0.018), 0.088, 0.036, iron, n=16)
    cyl((0, 0, 0.055), 0.052, 0.046, brass, n=10)
    cyl((0, 0, h / 2 + 0.021), r, h - 0.042, steel, n=10, r2=r * 0.71)
    for z in (0.081, 0.103, 0.125):
        ring((0, 0, z), r + 0.003, 0.006, iron, n=10, k=5)
    cyl((0, 0, h - 0.021), r * 1.61, 0.042, brass, n=10)


def flutter(rings, c, thickness=0.004):
    # Open cloth with a hem and a separate reverse, no double-sided shader.
    n = len(rings[0])
    pts = [p for strip in rings for p in strip]
    faces = [
        (j * n + k, (j + 1) * n + k, (j + 1) * n + k + 1, j * n + k + 1)
        for j in range(len(rings) - 1)
        for k in range(n - 1)
    ]
    mesh(pts, faces, c)
    mesh([(x + thickness, y, z) for x, y, z in pts], [f[::-1] for f in faces], c)


def ribbons():
    mast(0.881)
    ell((0, 0, 0.904), 0.037, gilt, n=12)
    with part("Vane", (0, 0, 0.749)):
        for z in (0.604, 0.811):
            lathe(
                O,
                [
                    (0.017, z - 0.02),
                    (0.032, z - 0.02),
                    (0.032, z + 0.02),
                    (0.017, z + 0.02),
                ],
                brass,
                12,
                Z,
                False,
                True,
            )
        rows = []
        for j in range(17):
            u = j / 16
            strip = []
            for k in range(5):
                v = k / 4
                a = 0.034 + 0.739 * u - 0.189 * u**4 * (1 - abs(v * 2 - 1))
                b = (
                    0.585
                    + v * (0.263 - 0.038 * u)
                    - 0.037 * u
                    + 0.038 * sin(5.5 * u) * u
                )
                c = 0.084 * sin(7 * u + 0.4 * v) * u**0.5
                strip.append((c, a, b))
            rows.append(strip)
        flutter(rows[:7], "Fce4134")
        flutter(rows[6:9], "Ff9d789")
        flutter(rows[8:], "Fce4134")
        for k in (0, 4):
            tube([q[k] for q in rows], 0.007, cream, n=5)
        for s in sides:
            path = [
                (0.003, 0.041, 0.814),
                (0.113 * s, 0.167, 0.927),
                (0.205 * s, 0.298, 0.789),
                (0.073 * s, 0.726, 0.781),
                (0.135 * s, 0.92, 0.837 if s > 0 else 0.692),
            ]
            tube(bez(path, 15), 0.012, "Ff1a53d" if s < 0 else "F3daab2", n=5)
    motion("Vane", "y")
    note(clearance=["Vane"])
    edit(
        "Cut a forked cloth pennant around a rolled stripe and wave the two unequal streamers on a vertical swivel"
    )


def visor():
    pickup_fit("Roof")
    for s in sides:
        x = s * 0.632
        with at((x, -0.295, 0.001), (0, 0.094 * s, 0)):
            box(O, (0.133, 0.166, 0.024), tire, 0.011)
        box((x, -0.295, 0.037), (0.11, 0.157, 0.061), steel, 0.012)
        for y in (-0.338, -0.249):
            bolt((x, y, 0.072), 0.014, Z, iron)
        with at((x, 0, 0), SIDE):
            poly(
                [
                    (-0.356, 0.038),
                    (-0.224, 0.044),
                    (-0.405, 0.097),
                    (-0.492, 0.093),
                    (-0.499, 0.051),
                ],
                0,
                0.042,
                gun,
            )
    with part("Shade", (0, -0.452, 0.152)):
        for s in sides:
            cyl((s * 0.701, -0.452, 0.152), 0.058, 0.081, chrome, X)
            bolt((s * 0.75, -0.452, 0.152), 0.027, X, gun)
        with at((0, -0.616, 0.135), (0.129, 0, 0)):
            press(
                O,
                [
                    (-0.036, 1.571, 0.481, 0.078),
                    (-0.019, 1.618, 0.514, 0.091),
                    (0.006, 1.618, 0.511, 0.092),
                    (0.029, 1.568, 0.481, 0.093),
                ],
                "69a4b5",
                n=5,
            )
            gasket((0, 0, -0.019), 1.612, 0.514, 0.091, 0.015, chrome, Z, n=4)
            for x in (-0.206, 0.206):
                box((x, 0, 0.028), (0.012, 0.466, 0.007), cream)
            for s in sides:
                for j in range(3):
                    flat_panel(
                        (s * (0.504 + j * 0.071), 0.043, 0.031),
                        0.029,
                        0.204,
                        0.013,
                        0.014,
                        pane,
                        Z,
                    )
        socket("Lip", (0, -0.86, 0.102))
    motion("Shade", "x", [0, 8])
    note(clearance=["Shade"])
    source.model.info["install"]["sweep"] = ["Shade"]
    edit(
        "Bow-pressed a blue enamel visor with six cooling slots, rolled chrome edge, roof feet and a pitched pivot"
    )


def sunflower():
    hood()
    lathe(
        O,
        [
            (0.068, 0.044),
            (0.069, 0.103),
            (0.092, 0.239),
            (0.104, 0.261),
            (0.107, 0.294),
            (0.081, 0.294),
            (0.071, 0.263),
            (0.06, 0.163),
        ],
        teal,
        18,
    )
    ring((0, 0, 0.282), 0.101, 0.009, brass, Z, 18, 5)
    tube(
        [
            (0.079, 0, 0.224),
            (0.146, 0, 0.23),
            (0.159, 0.009, 0.191),
            (0.144, 0.012, 0.151),
            (0.077, 0.01, 0.125),
        ],
        0.013,
        teal,
    )
    for j, (x, y, h, r) in enumerate(
        [
            (-0.143, -0.022, 0.469, 0.119),
            (0.036, 0.039, 0.652, 0.126),
            (0.186, -0.036, 0.484, 0.097),
        ]
    ):
        curve = [
            (x * 0.211, 0, 0.194),
            (x * 0.36, 0.016, h * 0.829),
            (x, 0.077, h - 0.043),
            (x, y, h),
        ]
        curl(curve, 0.011, green, 9, 7)
        with at((x, y, h), (-0.243, 0.073, 0.321 * (j - 1)), r):
            for k in range(13):
                with at(rot=(0, k * T / 13, 0)):
                    ell(
                        (0, 0.041, 0.688),
                        (0.192, 0.115, 0.405),
                        gold if k % 3 else "ffd045",
                        (0.16, 0, 0),
                        n=8,
                        m=5,
                    )
            ell(O, (0.554, 0.218, 0.549), bark, n=14)
            for k in range(15):
                v = 0.093 * sqrt(k)
                ell(
                    (v * cos(k * 2.4), -0.209 + 0.21 * v * v, v * sin(k * 2.4)),
                    0.063,
                    wood if k % 3 else umber,
                    n=7,
                )
        for s in sides:
            p = V(bez(curve, 10)[3])
            with at(p, (0.153, 0.807 * s, 0.371 * s)):
                poly(
                    [
                        (0, 0),
                        (-0.037, 0.032),
                        (-0.049, 0.083),
                        (0, 0.167),
                        (0.039, 0.118),
                        (0.053, 0.059),
                    ],
                    0,
                    0.013,
                    "4a8946",
                    F,
                )
                stick((0, -0.005, 0), (0, -0.008, 0.142), 0.004, lime, n=5)
    edit(
        "Turned a small glazed pipe vase for three sunflowers, each with blade leaves, a seed spiral and a different stem angle"
    )


def ornament(i):
    socket("Base")
    if i < 5:
        [lamb, star_cap, ribbons, visor, sunflower][i]()
    elif i < 10:
        [duck, horns, ears, crown, wings][i - 5]()
    else:
        [tassels, brass_bell, rallyplate, pinwheel, windsock][i - 10]()


def duck():
    hood()
    helical((0, 0, 0.085), 0.039, 0.007, 0.082, 4, gun, Z, 11)
    cyl((0, 0, 0.058), 0.055, 0.023, brass, n=12)
    with part("Bob", (0, 0, 0.13)):
        cyl((0, 0, 0.138), 0.059, 0.026, brass, n=12)
        ell((0, 0.011, 0.253), (0.157, 0.204, 0.124), "f5b022", n=20)
        # Flipped tail feathers and high head follow the same rocking joint.
        for s in sides:
            ell(
                (s * 0.131, 0.046, 0.267),
                (0.058, 0.107, 0.069),
                gold,
                (0.273, 0, -0.207 * s),
                n=12,
            )
            ell(
                (s * 0.042, 0.155, 0.318),
                (0.059, 0.104, 0.043),
                gold,
                (0.542, 0, 0),
                n=12,
            )
            for j in range(2):
                ell(
                    (s * 0.18, 0.051 + 0.037 * j, 0.259 + 0.014 * j),
                    (0.009, 0.031, 0.017),
                    "ffda52",
                    (0.314, 0, 0),
                    n=9,
                )
        with at((0, -0.092, 0.394), (0, -0.1, -0.174)):
            ell(O, (0.128, 0.121, 0.134), "ffca35", n=18)
            for s in sides:
                peeper((s * 0.079, -0.097, 0.009), 0.016)
                ell((s * 0.084, -0.081, -0.029), (0.022, 0.009, 0.013), "f78b2e", n=10)
            ell((0, -0.155, -0.049), (0.084, 0.061, 0.022), "d55423", n=12)
            ell((0, -0.145, -0.028), (0.088, 0.072, 0.023), orange, n=14)
            for s in sides:
                ell((s * 0.021, -0.178, -0.009), (0.005, 0.01, 0.004), bark, n=7)
            ell((0, 0.012, 0.123), (0.106, 0.091, 0.045), teal, n=14)
            ell((0, -0.052, 0.126), (0.116, 0.089, 0.017), pine, n=12)
            ell((0, 0.012, 0.17), 0.018, brass, n=9)
        ring((0, -0.088, 0.321), 0.103, 0.018, cherry, Z, 16, 6)
    motion("Bob", "x", [-22, 18])
    source.model.info["install"]["sweep"] = ["Bob"]
    edit(
        "Modeled a spring-mounted duck with separate beak halves, kicked tail, creased wings and a tilted courier cap"
    )


def horns():
    pickup_fit("Roof")
    guide_plate((0, 0.091, 0.027), (0.581, 0.211, 0.054), iron)
    cyl((0, 0.147, 0.138), 0.052, 0.602, gun, X, n=16)
    for j, x in enumerate((-0.214, 0, 0.214)):
        y = 0.088 - [0.511, 0.628, 0.419][j]
        r = [0.092, 0.112, 0.086][j]
        with at((x, 0, 0.178)):
            box((0, 0.087, -0.075), (0.082, 0.072, 0.099), gun)
            disk((0, 0.088, 0), 0.068, 0.109, brass, n=14)
            lathe(
                O,
                [
                    (r, y),
                    (r * 0.992, y + 0.027),
                    (r * 0.788, y + 0.073),
                    (r * 0.51, y + 0.141),
                    (0.028, 0.023),
                    (0.049, 0.046),
                    (0.031, 0.034),
                    (0.017, 0.019),
                    (r * 0.391, y + 0.136),
                    (r * 0.728, y + 0.057),
                    (r * 0.92, y + 0.019),
                ],
                brass,
                18,
                Y,
                False,
                True,
            )
            ring((0, y, 0), r, 0.009, gilt, Y, 18, 6)
            disk((0, y + 0.117, 0), r * 0.493, 0.019, umber, n=14)
            disk((0, 0.149, 0), 0.046, 0.03, gun, n=10)
            bolt((0, 0.169, 0), 0.022, Y, steel)
            socket("Bell_" + str(j + 1), (0, y, 0))
    tube(
        [
            (-0.211, 0.171, 0.131),
            (-0.17, 0.226, 0.093),
            (0.216, 0.226, 0.093),
            (0.204, 0.197, 0.13),
        ],
        0.013,
        "9e4d32",
    )
    socket("Air", (0, 0.226, 0.096))
    edit(
        "Flared three brass trumpets of unequal length around recessed throats, a shared cross pipe and captured mounting clamps"
    )


def ears():
    pickup_fit("Roof")
    for s in sides:
        x = s * 0.327
        box((x, 0, 0.038), (0.239, 0.182, 0.074), tire, 0.031, k=2)
        flat_panel((x, 0, 0.083), 0.271, 0.199, 0.047, 0.059, teal, Z)
        for j in (-1, 1):
            cyl((x + 0.102 * j, 0, 0.146), 0.037, 0.033, gun, X, n=12)
            bolt((x + 0.126 * j, 0, 0.146), 0.021, X, brass)
            box((x + 0.104 * j, 0, 0.106), (0.029, 0.058, 0.063), teal)
        key = "Ear_L" if s < 0 else "Ear_R"
        with part(key, (x, 0, 0.148)), at((x, 0, 0.148), scale=(s, 1, 1)):
            cyl(O, 0.037, 0.146, steel, X, n=12)
            profile = [
                (0.018, 0.082, 0.076, 0, 0.006),
                (0.141, 0.154, 0.114, 0.01, 0.038),
                (0.394, 0.218, 0.136, 0.036, 0.117),
                (0.58, 0.199, 0.127, 0.038, 0.152),
                (0.708, 0.119, 0.11, 0.028, 0.147),
                (0.754, 0.043, 0.05, 0.011, 0.139),
            ]
            if s > 0:
                profile[3:] = [
                    (0.543, 0.194, 0.144, 0.014, 0.181),
                    (0.594, 0.158, 0.162, -0.031, 0.212),
                    (0.606, 0.089, 0.119, -0.125, 0.226),
                    (0.587, 0.043, 0.054, -0.197, 0.235),
                ]
            press(O, [(z, w, h, 0.047, y, x) for z, w, h, y, x in profile], ivory, n=3)
            inner = []
            for i, new in enumerate(
                [
                    (0.132, 0.061, 0.064, -0.031, 0.041),
                    (0.247, 0.104, 0.068, -0.015, 0.075),
                    (0.423, 0.125, 0.072, -0.016, 0.122),
                    (0.513, 0.091, 0.067, -0.026, 0.144),
                    (0.578, 0.047, 0.054, -0.017, 0.157),
                ]
            ):
                z, w, h, y, x0 = new
                inner.append(
                    (
                        z,
                        w,
                        h,
                        0.031,
                        y - ((i - 2) * 0.037 if i >= 3 and s > 0 else 0),
                        x0 + (0.029 if s > 0 and i >= 3 else 0),
                    )
                )
            press(O, inner, "Ff08e97", n=3)
        motion(key, "x", [-34, 11])
    note(clearance=["Ear_L", "Ear_R"])
    source.model.info["install"]["sweep"] = ["Ear_L", "Ear_R"]
    edit(
        "Curved two fabric-lined ears from different sections, folding one tip over the brow and attaching each to its own rocking bracket"
    )


def crown():
    pickup_fit("Roof")
    cyl((0, 0, 0.027), 0.238, 0.054, rubber, n=24)
    ell((0, 0, 0.226), (0.301, 0.301, 0.199), "Fa83349", n=20)
    lathe(
        O,
        [
            (0.232, 0.046),
            (0.289, 0.047),
            (0.316, 0.087),
            (0.317, 0.163),
            (0.324, 0.196),
            (0.298, 0.202),
            (0.264, 0.141),
        ],
        brass,
        28,
        Z,
        False,
        True,
    )
    for z, r in [(0.064, 0.294), (0.181, 0.323)]:
        ring((0, 0, z), r, 0.014, gilt, Z, 28, 6)
    for j in range(8):
        with at(rot=(0, 0, j * T / 8)):
            # A genuine metal peak and a central stone in its own bezel.
            poly(
                [
                    (-0.133, 0.183),
                    (-0.092, 0.208),
                    (-0.051, 0.297),
                    (0, 0.418),
                    (0.043, 0.309),
                    (0.097, 0.211),
                    (0.131, 0.181),
                ],
                0.306,
                0.033,
                brass,
                F,
            )
            ell((0, -0.306, 0.407), 0.032, gilt, n=10)
            disk((0, -0.324, 0.126), 0.047, 0.034, gilt, n=12)
            ell(
                (0, -0.349, 0.126),
                (0.032, 0.027, 0.035),
                teal if j % 2 else cherry,
                n=8,
            )
            if j % 2 == 0:
                curl(
                    [
                        (0, -0.304, 0.207),
                        (0, -0.234, 0.416),
                        (0, -0.09, 0.432),
                        (0, 0, 0.43),
                    ],
                    0.012,
                    gilt,
                    k=7,
                    n=6,
                )
    ell((0, 0, 0.431), 0.062, brass, n=12)
    edit(
        "Set alternating cabochons along the rim and arched a four-band brass crown over a stitched velvet cap"
    )


def wings():
    medallion(0.108, False)
    for s in sides:
        with at(scale=(s, 1, 1)):
            for j in range(3):
                length = 0.443 - 0.059 * j
                z = 0.047 - j * 0.067
                y = 0.005 + j * 0.011
                with at((0, y, z)):
                    poly(
                        [
                            (0.051, -0.044),
                            (0.179, -0.037),
                            (length - 0.074, 0.003),
                            (length - 0.026, 0.039),
                            (length, 0.087),
                            (length - 0.053, 0.091),
                            (0.18, 0.062),
                            (0.044, 0.038),
                        ],
                        0,
                        0.043,
                        chrome,
                        F,
                    )
                    stamp(
                        (0, -0.024, 0),
                        [(0.107, -0.006), (0.179, 0.001), (length - 0.041, 0.057)],
                        gun if j > 0 else steel,
                        0.006,
                    )
    # Two-tone rising sun motif matches the pickup's factory grille.
    disk((0, -0.023, -0.004), 0.047, 0.013, brass, n=14)
    for j in range(5):
        a = 0.314 + j * 0.625
        stick(
            (0.059 * cos(a), -0.027, 0.059 * sin(a)),
            (0.079 * cos(a), -0.027, 0.079 * sin(a)),
            0.006,
            gilt,
        )
    for j in range(2):
        box((0, -0.034, -0.022 - j * 0.022), (0.135 - 0.024 * j, 0.014, 0.012), teal)
    edit(
        "Stamped three stepped metal feathers into each side of a silver grille badge around the delivery fleet’s rising sun"
    )


def tassels():
    mast(0.531, 0.018)
    cyl((0, 0, 0.509), 0.031, 0.481, gun, X, n=12)
    for s in sides:
        key = "Cord_" + ("L" if s < 0 else "R")
        x = 0.197 * s
        cyl((x + 0.061 * s, 0, 0.509), 0.027, 0.039, brass, X, n=10)
        with part(key, (x, 0, 0.509)):
            with at((x, 0, 0.509), scale=(s, 1, 1)):
                ring(O, 0.045, 0.009, brass, X, 14, 5)
                with at((0, 0, -0.039), (0, -0.117, 0)):
                    color = cherry if s < 0 else teal
                    for u in (-0.019, 0.019):
                        stick((0, 0, 0), (u, 0, -0.123), 0.009, sand)
                    ell((0, 0, -0.127), (0.066, 0.066, 0.078), "F" + color, n=12)
                    for j in range(4):
                        ring((0, 0, -0.166 + 0.009 * j), 0.061, 0.006, brass, n=14, k=5)
                    for j, (a, b) in enumerate(circle(13)):
                        end = 0.348 + 0.023 * sin(j * 1.823) + 0.019 * max(a, 0)
                        path = [
                            (0.041 * a, 0.041 * b, -0.183),
                            (0.061 * a, 0.065 * b, -0.224),
                            (0.085 * a - 0.01, 0.085 * b, -0.293),
                            (0.076 * a + 0.014, 0.092 * b, -end),
                        ]
                        tube(
                            bez(path, 5),
                            0.019,
                            "F" + tone(color, [1.1, 0.95, 0.89, 1.19][j % 4]),
                            n=6,
                        )
                    cyl((0, 0, -0.236), 0.046, 0.144, tone(color, 0.76), n=10, r2=0.029)
        motion(key, "x", [-43, 43])
    note(clearance=["Cord_L", "Cord_R"])
    source.model.info["install"]["sweep"] = ["Cord_L", "Cord_R"]
    edit(
        "Suspended two individually swinging cords with wrapped knots, brass loops and loose red and teal fringes"
    )


def brass_bell():
    pickup_fit("Roof")
    flat_panel((0, 0.021, 0.027), 0.375, 0.371, 0.054, 0.05, teal, Z)
    for s in sides:
        for t in sides:
            bolt((0.135 * s, 0.128 * t, 0.062), 0.017, Z, brass)
    tube(
        [
            (0, 0.168, 0.042),
            (0, 0.168, 0.413),
            (0, 0.131, 0.48),
            (0, 0.031, 0.504),
            (0, -0.142, 0.504),
        ],
        0.026,
        gun,
        n=9,
    )
    for y in (-0.124, 0.018):
        box((0, y, 0.473), (0.049, 0.023, 0.105), iron, 0.01)
        disk((0, y, 0.431), 0.026, 0.034, gun, n=12)
        bolt((0, y - 0.021, 0.431), 0.014, Y, brass)
    with part("Bell", (0, -0.052, 0.431)):
        with at((0, -0.052, 0.431)):
            cyl(O, 0.023, 0.083, brass, Y, n=10)
            lathe(
                O,
                [
                    (0.176, -0.277),
                    (0.179, -0.241),
                    (0.143, -0.22),
                    (0.121, -0.174),
                    (0.104, -0.062),
                    (0.087, -0.046),
                    (0.059, -0.039),
                    (0.046, -0.021),
                    (0.016, -0.022),
                    (0.018, -0.054),
                    (0.071, -0.069),
                    (0.091, -0.104),
                    (0.106, -0.219),
                    (0.131, -0.255),
                    (0.155, -0.277),
                ],
                brass,
                24,
                Z,
                False,
                True,
            )
            for r, z in ((0.175, -0.247), (0.104, -0.095), (0.139, -0.214)):
                ring((0, 0, z), r, 0.007, gilt, Z, 22, 5)
            disk((0, -0.113, -0.146), 0.041, 0.019, pine, n=12)
            poly(
                [
                    (-0.031, -0.154),
                    (0, -0.111),
                    (0.031, -0.154),
                    (0.01, -0.15),
                    (0.025, -0.169),
                    (-0.025, -0.169),
                    (-0.01, -0.15),
                ],
                0.129,
                0.012,
                cream,
                F,
            )
            with part("Clapper", (0, 0, -0.077)):
                cyl((0, 0, -0.156), 0.012, 0.174, gun, n=8)
                ell((0, 0, -0.261), 0.044, iron, n=10)
    motion("Bell", "z", [-27, 27])
    motion("Clapper", "z", [-19, 19])
    note(clearance=["Bell", "Clapper"])
    source.model.info["install"]["sweep"] = ["Bell"]
    edit(
        "Hollowed the flared brass lip, decorated the bell with a pine medallion and hung a separate clapper inside the rocker"
    )


def rallyplate():
    pickup_fit("Front", (0, 0.064, 0))
    for s in sides:
        box((s * 0.214, 0.038, 0), (0.084, 0.05, 0.074), iron)
    flat_panel(O, 0.697, 0.219, 0.031, 0.053, ivory)
    gasket((0, -0.017, 0), 0.651, 0.184, 0.038, 0.007, teal)
    for s in sides:
        for j in range(3):
            for k in range(2):
                if (j + k) % 2 == 0:
                    box(
                        (s * (0.147 + 0.051 * j), -0.016, -0.031 + 0.062 * k),
                        (0.049, 0.009, 0.061),
                        ink,
                        0.002,
                    )
        bolt((s * 0.297, -0.021, 0), 0.011, Y, steel)
    disk((0, -0.026, 0), 0.132, 0.03, cherry, n=22)
    ring((0, -0.042, 0), 0.119, 0.006, gilt, Y, 22, 5)
    digits((0, -0.043, 0), "07", 0.111, white, F)
    edit(
        "Lettered a checkered rally plaque with a rolled jade border, entry number 07 and a pair of offset bumper clips"
    )


def pinwheel():
    mast(0.555, 0.014)
    disk((0, -0.027, 0.538), 0.042, 0.07, gun, n=12)
    with part("Spin", (0, -0.071, 0.538)), at((0, -0.071, 0.538)):
        for j, c in enumerate(
            ("db463d", "58a792", "edac31", "4d83bb", "c46483", "74afc7")
        ):
            with at(rot=(0, j * T / 6, 0)):
                # Fold one corner back to the spindle, making a cupped vane.
                pts = [
                    (0, -0.021, 0),
                    (-0.009, -0.084, 0.097),
                    (-0.109, -0.112, 0.17),
                    (-0.131, -0.046, 0.242),
                    (0.044, 0.001, 0.247),
                    (0.09, -0.003, 0.138),
                    (0.029, -0.006, 0.031),
                ]
                fs = [(0, 1, 6), (1, 2, 5, 6), (2, 3, 4, 5)]
                facet(pts, fs, c)
                facet(
                    [(x, y - 0.004, z) for x, y, z in pts],
                    [f[::-1] for f in fs],
                    mix(c, white, 0.211),
                )
                tube([pts[0], pts[1], pts[2], pts[3]], 0.004, ivory, n=5)
        disk((0, -0.023, 0), 0.051, 0.039, brass, n=14)
        ell((0, -0.047, 0), 0.031, gilt, n=10)
    motion("Spin", "z")
    note(clearance=["Spin"])
    edit(
        "Bent six cupped vanes around a freely turning spindle and piped the rolled edge of each in ivory"
    )


def windsock():
    mast(0.683)
    with part("Heading", (0, 0, 0.73)):
        cyl((0, 0, 0.735), 0.033, 0.094, gun, n=12)
        ell((0, 0, 0.786), 0.031, brass, n=9)
        r = 0.167
        for x, z in circle(4):
            stick(
                (0, 0, 0.727), (0.165 * x, 0.261, 0.723 + z * 0.165), 0.009, sand, n=5
            )
        ring((0, 0.261, 0.723), r, 0.014, steel, Y, 18, 6)
        with part("Dip", (0, 0.261, 0.723)):
            # Open both ends of the flexible sleeve.
            def edge(i, smaller=0):
                k = i / 6
                x = 0.078 * k * sin(k * 7)
                z = 0.723 - 0.189 * k**2
                y = 0.261 + 0.947 * k
                return [
                    (
                        x + (r - 0.105 * k - smaller) * a,
                        y,
                        z - (r - 0.105 * k - smaller) * b,
                    )
                    for a, b in circle(16)
                ]

            for j in range(6):
                c = "Fcf4932" if j % 2 == 0 else "Ff6e5c7"
                skin(
                    [edge(j), edge(j + 1), edge(j + 1, 0.008), edge(j, 0.008)],
                    c,
                    closed=True,
                )
            tube(edge(6), 0.01, cherry, n=6, loop=True)
            for s in sides:
                curl(
                    [
                        (0.05, 1.201, 0.533 + s * 0.062),
                        (0.087, 1.341, 0.521 + s * 0.071),
                        (-0.007, 1.446, 0.45 + s * 0.081),
                        (0.053, 1.526, 0.452 + s * 0.054),
                    ],
                    0.012,
                    red,
                    k=10,
                    n=6,
                )
            socket("Tail", (0.05, 1.208, 0.531))
    motion("Heading", "y")
    motion("Dip", "x", [-6, 11])
    note(clearance=["Heading", "Dip"])
    source.model.info["install"]["sweep"] = ["Heading", "Dip"]
    edit(
        "Opened the striped windsock at both ends, set four bridle lines on a swivel and let the sleeve drop on a second pivot"
    )
