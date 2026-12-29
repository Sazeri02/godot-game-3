"""Cirrus weather station. Moving stages and changeable indicators."""

from drywash import *

chalk = "Meee4ca"
slip = "Me25a22"
tealblue = "M176578"
blueblack = "M233e50"
safety = "Meda633"
screen = "143844"


def plinth(p, w, d, h):
    with at(p):
        box((0, 0, h * 0.5), (w, d, h), "Qb79c7a", min(0.027, h * 0.26))
        box((0, 0, h + 0.026), (w * 0.886, d * 0.886, 0.062), blueblack, 0.016)
        for x in sides:
            for y in sides:
                bolt(
                    (x * w * 0.361, y * d * 0.361, h + 0.069),
                    min(0.042, w * 0.076),
                    Z,
                    brass,
                )
        blocker((0, 0, h * 0.5), (w, d, h))


def bearing(p, inner, r, w, c, axis=Z):
    turned(
        p,
        [
            (inner, -w * 0.5),
            (r * 0.889, -w * 0.5),
            (r, -w * 0.391),
            (r, w * 0.398),
            (r * 0.904, w * 0.5),
            (inner, w * 0.5),
        ],
        c,
        n=16,
        closed=True,
        rot=axes(axis),
    )


def solar():
    edit(
        "Split a sun tracker into azimuth and elevation stages. Built a ballasted mast, bronze trunnions and bypass boxes with flexible return leads. Printed split-cell busbars onto four framed panels. The normal follows an aim vector in Godot."
    )
    a = Print("1d3557", 512, 512)
    for i in range(6):
        for j in range(12):
            x, y = (i + 0.5) * 100 / 6, (j + 0.5) * 100 / 12
            col = ["305680", "335881", "385e81", "31547e"][(i + j * 3) % 4]
            a.fill(
                col,
                [
                    (x + math.copysign(w, u), y + math.copysign(h, v))
                    for u, v, w, h in (
                        (-1, -1, 6.6, 3.82),
                        (1, -1, 6.6, 3.82),
                        (1, -1, 7.89, 2.9),
                        (1, 1, 7.89, 2.9),
                        (1, 1, 6.6, 3.82),
                        (-1, 1, 6.6, 3.82),
                        (-1, 1, 7.89, 2.9),
                        (-1, -1, 7.89, 2.9),
                    )
                ],
            )
            for k in [-1, 0, 1]:
                a.rect("5686ae", x, y + k * 1.9, 14, 0.27)
            for k in [-4.2, 4.2]:
                a.rect("94b6cb", x + k, y, 0.43, 8.334)
    plinth(O, 1.26, 1.13, 0.163)
    cyl((0, 0, 0.383), 0.351, 0.411, tealblue, n=12, r2=0.261)
    cyl((0, 0, 0.786), 0.166, 0.537, blueblack, n=13)
    cyl((0, 0, 1.033), 0.244, 0.176, slip, n=12)
    for j in range(4):
        with at(O, (0, 0, T * j / 4)):
            poly(
                [(0.204, 0.211), (0.468, 0.211), (0.173, 0.728)], 0, 0.079, tealblue, F
            )
    round_post((0, 0, 0.638), 0.265, 1.045)
    origin = (0, 0, 1.824)
    with part("Heading", (0, 0, 1.124)):
        cyl((0, 0, 1.176), 0.221, 0.089, gun, n=13)
        cyl((0, 0, 1.449), 0.124, 0.53, chalk, n=13)
        bearing(origin, 0.079, 0.147, 0.472, tealblue, X)
        round_post((0, 0, 1.422), 0.143, 0.562)
        with part("Collector", origin), at(origin, (math.radians(24), 0, 0)):
            cyl(O, 0.064, 1.789, gun, X, n=15)
            for s in sides:
                cyl((s * 0.259, 0, 0), 0.093, 0.032, brass, X, n=10)
                cyl((s * 0.836, 0, 0), 0.096, 0.193, slip, X, n=10)
                box((s * 0.838, 0, 0.106), (0.144, 1.886, 0.113), steel, 0.01)
                for t in sides:
                    beam(
                        (s * 0.847, t * 0.029, 0.033),
                        (s * 0.847, t * 0.722, 0.216),
                        0.068,
                        blueblack,
                        0.01,
                    )
                    x = s * (1.059 + 0.525 * t)
                    box((x, 0, 0.266), (1.032, 2.117, 0.113), chrome, 0.013)
                    box((x, 0, 0.217), (1.008, 2.06, 0.043), tealblue, 0.011)
                    print_face((x, 0, 0.323), 0.977, 2.06, axis=Z)
                    box((x, 0.602, 0.149), (0.241, 0.211, 0.097), blueblack, 0.022)
                    for yy in [-0.641, 0.638]:
                        box((x, yy, 0.185), (1.046, 0.091, 0.057), steel, 0.006)
                tube(
                    [
                        (s * 0.561, 0.532, 0.109),
                        (s * 0.627, 0.273, 0.048),
                        (s * 0.779, 0.208, -0.062),
                        (s * 1.037, 0.331, -0.084),
                        (s * 1.447, 0.327, 0.021),
                        (s * 1.565, 0.518, 0.121),
                    ],
                    0.022,
                    rubber,
                    n=7,
                )
            blocker((0, 0, 0.252), (4.182, 2.082, 0.124))
            socket("Normal", (0, 0, 0.323))
    motion("Heading", "y")
    motion("Collector", "x", [-24, 54])
    note(
        panel_tilt=24,
        display_pose={"Collector": 13},
        clearance=["Heading", "Collector"],
    )


def cup_rotor():
    edit(
        "Balanced three hollow anemometer cups on a live shaft with a separate wind arrow. Flared the shield over the rain gauge and mounted the logging box on a staked tripod. The arrow can be set independently of the cup speed."
    )
    plinth(O, 0.387, 0.346, 0.061)
    cyl((0, 0, 1.926), 0.066, 3.703, blueblack, n=11, r2=0.043)
    round_post((0, 0, 1.911), 0.059, 3.694)
    for i in range(3):
        a = T * i / 3 + 0.417
        p = rad(a, 0.791, 0.044)
        cyl(p, 0.124, 0.086, slip, n=9)
        stick(p, (0, 0, 1.396), 0.042, tealblue, n=8)
        bar_bound(p, (0, 0, 1.396), 0.047)
        stick(rad(a, 0.722, 0.174), (0, 0, 0.197), 0.018, gun, n=6)
        cyl((p.x, p.y, 0.127), 0.035, 0.17, brass, n=7)
    for z in [1.371, 1.782, 2.126, 2.613, 3.107, 3.648]:
        cyl((0, 0, z), 0.106, 0.113, slip, n=10)
    for i in range(6):
        cyl((0, 0, 2.175 + i * 0.073), 0.224, 0.035, chalk, n=14, r2=0.153)
    box((0, -0.107, 1.581), (0.357, 0.222, 0.412), tealblue, 0.029)
    box((0, -0.201, 1.581), (0.334, 0.069, 0.387), chalk, 0.016)
    box((0, -0.231, 1.657), (0.264, 0.031, 0.124), screen, 0.009)
    enamel((0, -0.251, 1.657), "17.4", 0.081, "b8de9e", depth=0.014, name=None)
    for i in range(3):
        disk(
            (-0.092 + 0.092 * i, -0.236, 1.484),
            0.029,
            0.035,
            [slip, safety, blueblack][i],
            n=8,
        )
    tube(
        [
            (0.041, -0.13, 1.394),
            (0.126, -0.107, 1.267),
            (0.151, 0.063, 1.231),
            (0.039, 0.083, 1.388),
            (0.027, 0.07, 2.243),
        ],
        0.014,
        rubber,
        n=6,
    )
    with part("Wind", (0, 0, 3.326)), at((0, 0, 3.326)):
        bearing(O, 0.052, 0.118, 0.186, tealblue)
        for s in sides:
            cyl((s * 0.412, 0, 0), 0.026, 0.663, slip, X, n=8)
            poly(
                [(0.265, 0.021), (0.737, 0.227), (0.679, 0.019), (0.761, -0.218)],
                -0.027 * s,
                0.029,
                slip if s < 0 else chalk,
                F,
            )
        poly(
            [(-0.877, 0), (-0.55, -0.137), (-0.618, 0), (-0.55, 0.137)],
            0,
            0.073,
            safety,
            F,
        )
    cyl((0, 0, 3.739), 0.031, 0.087, steel, n=9)
    with part("Cups", (0, 0, 3.871)), at((0, 0, 3.871)):
        cyl(O, 0.095, 0.173, slip, n=12)
        ell((0, 0, 0.093), (0.083, 0.083, 0.068), chalk, n=9, m=5)
        for j in range(3):
            with at(O, (0, 0, T * j / 3)):
                cyl((0.23, 0, 0), 0.024, 0.402, steel, X, n=8)
                turned(
                    (0.552, 0, 0),
                    [
                        (0.049, -0.164),
                        (0.113, -0.119),
                        (0.16, -0.06),
                        (0.175, 0.019),
                        (0.176, 0.073),
                        (0.148, 0.073),
                        (0.144, 0.009),
                        (0.121, -0.058),
                        (0.081, -0.107),
                        (0.032, -0.127),
                    ],
                    chalk,
                    n=13,
                    rot=axes(Y),
                )
                ring((0.552, 0.059, 0), 0.167, 0.018, slip, Y, n=13, k=5)
    motion("Wind", "y")
    motion("Cups", "y")
    note(clearance=["Wind", "Cups"])


def guarded_switch():
    edit(
        "Set a large red plunger inside a hinged glass safety hood. Added an arming key, a power toggle, three telltales and a printed launch plate on a vented console. The cover and plunger have separate travel."
    )
    plinth(O, 0.759, 0.707, 0.102)
    press(
        O,
        [
            (0.131, 0.603, 0.477, 0.103),
            (0.328, 0.495, 0.411, 0.086),
            (1.002, 0.437, 0.403, 0.073),
            (1.067, 0.661, 0.517, 0.092),
        ],
        tealblue,
    )
    blocker((0, 0, 0.602), (0.493, 0.467, 0.938))
    for i in range(5):
        box((0, -0.216, 0.393 + i * 0.064), (0.303, 0.033, 0.033), blueblack, 0.009)
    tube(
        [
            (0, 0.211, 0.378),
            (0, 0.287, 0.381),
            (0, 0.412, 0.486),
            (0.237, 0.389, 0.679),
            (0.283, 0.326, 1.133),
        ],
        0.028,
        rubber,
        n=7,
    )
    a = Print(chalk, 512, 128)
    a.rect(slip, 50, 50, 98, 93, 11)
    a.text(white, "LAUNCH", 50, 50, 88, 61)
    with at((0, 0, 1.121), (0.261, 0, 0)):
        box(O, (1.148, 0.856, 0.176), blueblack, 0.043)
        box((0, 0, 0.077), (1.136, 0.837, 0.11), tealblue, 0.033)
        box((0, 0, 0.136), (1.073, 0.782, 0.029), chalk, 0.014)
        blocker((0, 0, 0.02), (1.133, 0.827, 0.253))
        for x in sides:
            for y in sides:
                bolt((x * 0.487, y * 0.354, 0.154), 0.016, Z, gun)
        box((0.162, 0.011, 0.157), (0.586, 0.617, 0.023), blueblack, 0.011)
        plate(
            (0.162, -0.307, 0.17),
            0.426,
            0.112,
            0.021,
            0.011,
            blueblack,
            rot=mat(),
            bevel=0.004,
        )
        for i in range(3):
            y = 0.211 - i * 0.183
            cyl((-0.422, y, 0.171), 0.048, 0.052, blueblack, n=12)
            col = ["Z61e89c", "Yffcd4a", "Xff4939"][i]
            key = ["Ready", "Armed", "Hold"][i]
            with part(key, (-0.422, y, 0.198)):
                ell((-0.422, y, 0.199), (0.034, 0.034, 0.031), col, n=10, m=5)
                bulb(key + "Light", (-0.422, y, 0.236), col, 0.071, 0.511, channel=key)
        for y in [-0.114, 0.169]:
            cyl((-0.273, y, 0.183), 0.083, 0.078, gun, n=8)
            cyl((-0.273, y, 0.218), 0.058, 0.043, blueblack, n=11)
        with part("Key", (-0.273, 0.169, 0.24)):
            box((-0.273, 0.169, 0.268), (0.023, 0.063, 0.054), brass, 0.003)
            box((-0.273, 0.169, 0.337), (0.042, 0.137, 0.093), slip, 0.016)
            cyl((-0.273, 0.169, 0.337), 0.026, 0.049, blueblack, X, n=8)
        stick((-0.273, -0.114, 0.229), (-0.273, -0.172, 0.319), 0.019, steel, n=8)
        ell((-0.273, -0.172, 0.319), 0.039, safety, n=9, m=5)
        cyl((0.163, 0.036, 0.201), 0.188, 0.074, gun, n=17)
        bearing((0.163, 0.036, 0.268), 0.111, 0.171, 0.099, slip)
        with part("Button", (0.163, 0.036, 0.354)):
            turned(
                (0.163, 0.036, 0.255),
                [
                    (0.094, 0.015),
                    (0.095, 0.097),
                    (0.134, 0.104),
                    (0.136, 0.139),
                    (0.113, 0.173),
                    (0.068, 0.18),
                ],
                "Jd82026",
                n=16,
            )
        cyl((0.159, 0.342, 0.235), 0.027, 0.652, brass, X, n=11)
        for s in sides:
            box((0.159 + 0.278 * s, 0.339, 0.19), (0.039, 0.077, 0.116), slip, 0.007)
        with part("Cover", (0.159, 0.342, 0.235)):
            bearing((0.159, 0.342, 0.235), 0.034, 0.049, 0.501, steel, X)
            for s in sides:
                x = 0.159 + 0.229 * s
                box((x, 0.042, 0.351), (0.016, 0.486, 0.31), glass, 0.004)
                box((x, -0.199, 0.345), (0.019, 0.022, 0.334), tealblue, 0.004)
                box((x, 0.044, 0.507), (0.024, 0.517, 0.019), tealblue, 0.004)
            box((0.159, -0.2, 0.354), (0.471, 0.014, 0.304), glass, 0.003)
            box((0.159, 0.294, 0.368), (0.471, 0.014, 0.263), glass, 0.003)
            box((0.159, 0.045, 0.509), (0.442, 0.493, 0.013), glass, 0.004)
            box((0.159, -0.198, 0.51), (0.478, 0.023, 0.019), tealblue, 0.004)
            box((0.159, -0.225, 0.218), (0.201, 0.069, 0.035), safety, 0.007)
    motion("Cover", "x", [-114, 0])
    for key, limits, action in [
        ("Key", [0, 87], "rot"),
        ("Button", [-0.031, 0], "slide"),
    ]:
        motion(key, "y", limits, action)
        source.model.info["motion"][key]["axis_vector"] = [0, cos(0.261), sin(0.261)]
    note(
        default_state="Safe",
        states={"Safe": ["Hold"], "Key": ["Armed"], "Test": ["Ready"]},
        display_pose={"Cover": -112},
        clearance=["Key", "Cover", "Button"],
    )


def doppler():
    edit(
        "Tessellated the radome into staggered triangular gores and seated it on a guarded catwalk with an access ladder. Remove the cover for inspection. The parabolic antenna and its three-arm feed rotate together on the turntable."
    )
    for i in range(4):
        a = T * i / 4 + P / 4
        leg = rad(a, 1.523, 0.107)
        high = rad(a, 1.027, 1.903)
        plinth((leg.x, leg.y, 0), 0.389, 0.389, 0.122)
        beam(leg, high, 0.169, tealblue, 0.009)
        box_span(leg, high, 0.17)
        if i != 2:
            for s in [-1, 1]:
                beam(
                    rad(a + (s + 1) * P / 4, 1.489, 0.241),
                    rad(a + (-s + 1) * P / 4, 1.103, 1.761),
                    0.084,
                    slip,
                    0.011,
                )
    for s in sides:
        x = s * 0.267
        tube(
            [
                (x, -1.499, 0.079),
                (x, -1.676, 1.966),
                (x, -1.676, 2.679),
                (x, -1.616, 2.726),
                (x, -1.528, 2.729),
            ],
            0.033,
            safety,
            n=7,
        )
        for z in [0.391, 1.461]:
            disk((x, -1.221, z), 0.029, 0.934, steel, n=7)
    for z in [0.391, 1.461]:
        y = 1.095 - 0.198 * z
        box((0, -y, z), (2 * y + 0.089, 0.093, 0.082), blueblack, 0.011)
    for i in range(8):
        disk((0, -1.504 - 0.021 * i, 0.171 + 0.234 * i), 0.031, 0.554, steel, X, n=8)
    cyl((0, 0, 1.867), 1.512, 0.127, blueblack, n=24)
    cyl((0, 0, 1.961), 1.653, 0.116, tealblue, n=24)
    round_post((0, 0, 1.915), 1.613, 0.201)
    for i in range(12):
        a = T * (i + 0.5) / 12
        cyl(rad(a, 1.582, 2.349), 0.037, 0.783, slip, n=8)
        if i != 8:
            for z in [2.329, 2.706]:
                stick(rad(a, 1.582, z), rad(a + T / 12, 1.582, z), 0.028, safety, n=7)
    cyl((0, 0, 2.134), 1.047, 0.244, blueblack, n=24)
    cyl((0, 0, 2.259), 1.179, 0.118, slip, n=24)
    bearing((0, 0, 2.417), 0.971, 1.162, 0.224, chalk)
    with part("Scanner", (0, 0, 2.337)):
        cyl((0, 0, 2.368), 0.594, 0.082, gun, n=19)
        box((0, 0, 2.673), (0.259, 0.354, 0.557), blueblack, 0.038)
        with at((0, 0.068, 3.035), (1.096, 0, 0)):
            turned(
                O,
                [
                    (0.152, -0.138),
                    (0.33, -0.079),
                    (0.541, 0.016),
                    (0.772, 0.174),
                    (0.764, 0.223),
                    (0.512, 0.08),
                    (0.282, 0.002),
                    (0.082, -0.027),
                ],
                chalk,
                n=27,
            )
            ring((0, 0, 0.193), 0.766, 0.027, tealblue, n=27, k=6)
            for a in [j * T / 3 for j in range(3)]:
                stick(rad(a, 0.733, 0.193), (0, 0, 0.648), 0.019, slip, n=7)
            cyl((0, 0, 0.651), 0.096, 0.154, slip, n=11)
            cyl((0, 0, 0.579), 0.143, 0.074, gun, n=13, r2=0.084)
    with part("Dome", (0, 0, 2.541)):
        turned(
            (0, 0, 2.633),
            [(1.038, -0.095), (1.139, -0.084), (1.153, 0.055), (1.107, 0.082)],
            tealblue,
            n=24,
            closed=True,
        )
        crown = V((0, 0, 3.145))

        def vertex(k, i, factor=1.179):
            a = -0.419 + k * 0.2233
            return crown + rad(T * (i + k * 0.5) / 18, factor * cos(a), factor * sin(a))

        for k in range(8):
            for i in range(18):
                for tri in [
                    (vertex(k, i), vertex(k, i + 1), vertex(k + 1, i)),
                    (vertex(k, i + 1), vertex(k + 1, i + 1), vertex(k + 1, i)),
                ]:
                    center = sum(tri, V(O)) / 3
                    outward = (center - crown).normalized()
                    tint = ["eceddf", "cee1df", "f0eed8", "e4eadf", "d7ebe6"][
                        (i * 5 + k * 2 + i // 3 + int(tri[0].z > 3.5)) % 5
                    ]
                    skin(
                        [
                            list(tri),
                            [p.lerp(center, 0.046) + outward * 0.014 for p in tri],
                        ],
                        tint,
                        cap=False,
                        flat=True,
                    )
                    mesh(
                        [p.lerp(center, 0.046) + outward * 0.014 for p in tri],
                        [(0, 1, 2)],
                        tint,
                    )
        cyl((0, 0, 4.317), 0.248, 0.067, slip, n=13, r2=0.191)
        ell((0, 0, 4.369), (0.117, 0.117, 0.093), chalk, n=11, m=6)
        round_post((0, 0, 3.32), 1.162, 1.538)
    motion("Scanner", "y")
    note(hood_node="Dome", clearance=["Scanner"])


def rinse():
    edit(
        "Piped the drench shower and eye wash to a common riser. Perforated the shower rose, open drain and wash bowl, illustrated the safety sign and linked the pull ring to two separate spray patterns."
    )
    enamel_green = "M158363"
    a = Print("10825e", 256, 256)
    a.rect(white, 50, 50, 96, 96, 9)
    a.rect("18885a", 50, 50, 91, 91, 6)
    a.rect(white, 30, 52, 33, 11)
    a.rect(white, 30, 52, 11, 33)
    a.line(white, 4, (54, 81), (68, 81), (72, 78), (72, 69))
    a.fill(white, [(57, 61), (67, 72), (77, 72), (87, 61)])
    for j in range(4):
        for y in [53, 41, 29]:
            x = 72 + (j - 1.5) * (7 + (51 - y) * 0.17)
            a.line(white, 3.5, (x, y + 2), (x + 0.8 * (j - 1.5), y - 2))
    box((0, 0, 0.039), (1.247, 1.216, 0.078), blueblack, 0.026)
    for s in sides:
        box((s * 0.597, 0, 0.061), (0.069, 1.19, 0.122), safety, 0.009)
        box((0, s * 0.568, 0.061), (1.153, 0.089, 0.122), safety, 0.009)
    for j, y in enumerate(row(14, 0.075)):
        box((0, y, 0.097), (1.134, 0.046, 0.043), steel, 0.005)
    blocker((0, 0, 0.06), (1.237, 1.197, 0.12))
    cyl((0, 0.468, 0.221), 0.142, 0.242, enamel_green, n=11)
    tube(
        [
            (0, 0.468, 0.229),
            (0, 0.468, 2.434),
            (0, 0.448, 2.486),
            (0, 0.387, 2.516),
            (0, -0.027, 2.516),
            (0, -0.098, 2.49),
            (0, -0.131, 2.409),
            (0, -0.131, 2.306),
        ],
        0.047,
        safety,
        n=10,
    )
    round_post((0, 0.468, 1.266), 0.063, 2.42)
    plate((0, 0.409, 1.717), 0.463, 0.463, 0.031, 0.024, enamel_green)
    with at((0, -0.131, 2.313)):
        turned(
            O,
            [
                (0.298, -0.093),
                (0.331, -0.073),
                (0.333, -0.026),
                (0.101, 0.034),
                (0.061, 0.118),
            ],
            enamel_green,
            n=25,
        )
        cyl((0, 0, -0.094), 0.259, 0.018, chrome, n=24)
        for j in range(16):
            p = rad(j * T / 16, 0.207, -0.104)
            cyl(p, 0.018, 0.011, gun, n=7)
    for z in [0.359, 0.792, 1.271, 2.247, 2.467]:
        cyl((0, 0.468, z), 0.072, 0.097, enamel_green, n=9)
    cyl((0.212, 0.477, 2.263), 0.039, 0.399, safety, X, n=10)
    bearing((0.451, 0.477, 2.263), 0.028, 0.057, 0.117, enamel_green)
    with part("Pull", (0.451, 0.477, 2.347)):
        cyl((0.451, 0.477, 1.977), 0.016, 1.042, steel, n=8)
        cyl((0.451, 0.477, 2.466), 0.041, 0.089, slip, n=10)
        ring((0.451, 0.477, 1.338), 0.132, 0.027, slip, Y, n=14, k=6)
    motion("Pull", "y", [-0.093, 0], "slide")
    tube(
        [
            (0, 0.468, 0.824),
            (-0.471, 0.471, 0.824),
            (-0.497, 0.398, 0.824),
            (-0.497, 0.212, 0.824),
            (-0.497, 0.204, 0.917),
        ],
        0.049,
        safety,
        n=10,
    )
    turned(
        (-0.497, 0.204, 0.904),
        [
            (0.093, -0.082),
            (0.236, 0.06),
            (0.234, 0.094),
            (0.208, 0.102),
            (0.191, 0.034),
            (0.073, -0.034),
        ],
        enamel_green,
        n=19,
    )
    for s in sides:
        x = -0.497 + 0.121 * s
        cyl((x, 0.231, 0.982), 0.028, 0.141, safety, n=9)
        ell((x, 0.231, 1.052), (0.046, 0.05, 0.034), slip, n=10, m=5)
    round_post((-0.497, 0.204, 0.94), 0.205, 0.136)
    with part("Jets", (0, -0.131, 2.208)):
        for i in range(16):
            p = rad(i * T / 16, 0.207, 2.208)
            tube(
                [
                    p + V((0, -0.131, 0)),
                    rad(i * T / 16, 0.278, 1.518) + V((0, -0.131, 0)),
                    rad(i * T / 16, 0.337, 0.116) + V((0, -0.131, 0)),
                ],
                [0.011, 0.009, 0.006],
                "W98eff2",
                n=5,
            )
            ring(
                rad(i * T / 16, 0.337, 0.126) + V((0, -0.131, 0)),
                0.061,
                0.006,
                "Wb3eafb",
                n=10,
                k=4,
            )
        for s in sides:
            tube(
                [
                    (
                        -0.497 + s * (0.121 - 0.113 * t),
                        0.231 - 0.142 * t,
                        1.061 + t - 1.151 * t * t,
                    )
                    for t in [k / 17 for k in range(18)]
                ],
                0.013,
                "W54c4e3",
                n=6,
            )
    note(water_parts=["Jets"], handle="Pull", clearance=["Pull"])


def assay():
    edit(
        "Built a sample terminal with six capped tubes, paired matching reader strips, illuminated status and a removable laboratory carrier. Glazed a chart of measured peaks, vented the rear panel and routed the power cable."
    )
    plinth(O, 1.536, 0.869, 0.151)
    press(
        O,
        [
            (0.194, 1.328, 0.664, 0.127),
            (0.41, 1.384, 0.741, 0.134),
            (1.886, 1.384, 0.741, 0.134),
            (2.083, 1.218, 0.641, 0.136),
        ],
        chalk,
    )
    box((0, 0, 0.504), (1.399, 0.751, 0.123), tealblue, 0.036)
    box((0, 0.361, 1.244), (1.074, 0.088, 1.307), tealblue, 0.027)
    for i in range(9):
        box((0, 0.423, 1.632 - i * 0.051), (0.829, 0.087, 0.029), blueblack, 0.008)
    for x in [-0.453, 0.453]:
        for z in [0.723, 1.787]:
            bolt((x, 0.403, z), 0.031, Y, steel)
    tube(
        [
            (-0.404, 0.389, 0.813),
            (-0.404, 0.526, 0.786),
            (-0.404, 0.547, 0.68),
            (-0.406, 0.561, 0.458),
            (-0.261, 0.523, 0.367),
            (-0.211, 0.343, 0.357),
        ],
        0.024,
        rubber,
        n=7,
    )
    blocker((0, 0, 1.064), (1.337, 0.731, 1.987))
    a = Print(screen, 512, 256)
    a.text("b1efdf", "SAMPLE", 23, 83, 32, 13)
    a.text("ece0a6", "B 06", 82, 83, 24, 13)
    for j in range(6):
        y = 11 + j * 11
        a.line("21576a", 0.51, (6, y), (94, y))
    for i in range(12):
        x = 6 + i * 8
        a.line("21576a", 0.52, (x, 11), (x, 66))
    pts = [
        (
            x,
            18
            + 5 * sin(x * 0.414)
            + sum(
                k * math.exp(-0.28 * (x - i) ** 2)
                for i, k in ((19, 16), (28, 48), (38, 12), (53, 31), (74, 47), (84, 37))
            ),
        )
        for x in range(6, 95)
    ]
    a.line("7febc7", 1.191, *pts)
    a.line("eb9c53", 0.72, (6, 45), (94, 45))
    box((0, -0.352, 1.544), (1.239, 0.168, 0.733), blueblack, 0.047)
    plate((0, -0.449, 1.549), 1.084, 0.557, 0.043, 0.026, tealblue)
    for i in range(6):
        box(
            ((i - 2.5) * 0.166, -0.436, 1.219),
            (0.12, 0.038, 0.029),
            [slip, safety, "329a8b"][i % 3],
            0.006,
        )
    with part("Status", (0, 0, 2.135)):
        cyl((0, 0, 2.124), 0.085, 0.096, "Z60f992", n=11)
        bulb("StatusLight", (0, 0, 2.197), "55f398", 0.44, 1.323)
    cyl((0, 0, 2.081), 0.117, 0.063, blueblack, n=11)
    box((0, -0.504, 0.751), (1.241, 0.422, 0.113), slip, 0.024)
    blocker((0, -0.496, 0.746), (1.202, 0.394, 0.11))
    for s in sides:
        beam(
            (0.493 * s, -0.38, 0.473),
            (0.493 * s, -0.612, 0.724),
            0.074,
            tealblue,
            0.009,
        )
    with part("Carrier", (0, -0.555, 0.808)), at((0, 0, -0.00256)):
        box((0, -0.555, 0.846), (1.162, 0.267, 0.071), blueblack, 0.013)
        for k in range(6):
            x = (k - 2.5) * 0.181
            col = [safety, slip, "J358ba1"][k % 3]
            cyl((x, -0.555, 0.989), 0.066, 0.254, glass, n=12)
            cyl(
                (x, -0.555, 0.948),
                0.054,
                0.167,
                ["Jca5628", "J347e88", "Jc79039", "J8c6389", "J5cbb95", "Jfdb145"][k],
                n=11,
            )
            cyl((x, -0.555, 1.123), 0.073, 0.058, col, n=12)
            cyl((x, -0.555, 1.047), 0.068, 0.061, chalk, n=12)
            box((x, -0.688, 0.85), (0.129, 0.014, 0.038), col, 0.006)
    note(specimen="Carrier")


def coolant():
    edit(
        "Bent the hot and cold return lines around insulated standoffs. Left the four flanged mouths open with real bolt holes and placed a pipe socket at each lip. Added a pressure dial, service valves, and opposite flow arrows."
    )
    for x in [-1.48, 0, 1.48]:
        plinth((x, 0, 0), 0.439, 1.583, 0.172)
        for s in sides:
            box((x, s * 0.411, 0.313), (0.244, 0.376, 0.266), blueblack, 0.014)
            bearing((x, s * 0.411, 0.571), 0.216, 0.297, 0.167, gun, X)
    for i, (y, col) in enumerate([(-0.411, tealblue), (0.411, slip)]):
        row_key = "Cold" if i == 0 else "Hot"
        with at((0, y, 0)):
            path = []
            for s in sides:
                ringpath = [
                    (s * (1.873 + 0.381 * sin(a)), 0, 0.952 - 0.381 * cos(a))
                    for a in [P * j / 14 for j in range(8)]
                ]
                ringpath.append((s * 2.254, 0, 1.317))
                if s < 0:
                    path.extend(reversed(ringpath))
                else:
                    path.extend(ringpath)
                with at((s * 2.254, 0, 1.334)):
                    # Shoulder flange and bored pipe at both ends.
                    bearing((0, 0, -0.026), 0.228, 0.246, 0.122, blueblack)
                    bearing((0, 0, 0.146), 0.179, 0.239, 0.299, col)
                    with at((0, 0, 0.301)):
                        holes = [
                            oval(r.x, r.y, 0.027, n=7)
                            for r in [rad(T * j / 8, 0.288) for j in range(8)]
                        ]
                        cutout(
                            oval(0, 0, 0.346, n=24),
                            [oval(0, 0, 0.181, n=18), *holes],
                            0.084,
                            steel,
                        )
                    socket(row_key + ("West" if s < 0 else "East"), (0, 0, 0.343))
                round_post((s * 2.254, 0, 1.179), 0.268, 0.933)
                with at((1.004 * s, 0, 0.792), (0, 0, P * i)):
                    poly(
                        [
                            (-0.196, -0.046),
                            (0.049, -0.046),
                            (0.049, -0.102),
                            (0.196, 0),
                            (0.049, 0.102),
                            (0.049, 0.046),
                            (-0.196, 0.046),
                        ],
                        0,
                        0.026,
                        chalk,
                    )
            tube(path, 0.23, col, n=17)
            round_post((0, 0, 0.578), 0.237, 4.617, X)
            for x in [-1.77, 0.381, 1.721]:
                cyl((x, 0, 0.571), 0.266, 0.073, blueblack, X, n=14)
            p = (0.641, 0, 1.133)
            cyl((0.641, 0, 0.913), 0.059, 0.377, gun, n=11)
            cyl((0.641, 0, 1.061), 0.104, 0.097, safety, n=7)
            with part(row_key, p), at(p):
                ring(O, 0.174, 0.026, slip if not i else tealblue, n=16, k=6)
                for k in range(5):
                    stick(O, rad(T * k / 5, 0.174), 0.017, gun, n=6)
                cyl(O, 0.051, 0.044, brass, n=8)
            motion(row_key, "y", [0, 450])
    a = Print(chalk, 256, 256)
    for j in range(17):
        v = rad(P * (1.244 - j * 0.093))
        lo = 29 if j % 4 == 0 else 36
        a.line(
            slip if j > 12 else blueblack,
            3.7 if j % 4 == 0 else 2,
            (50 + lo * v.x, 50 + lo * v.y),
            (50 + 44 * v.x, 50 + 44 * v.y),
        )
    a.text(blueblack, "BAR", 50, 23, 29, 13)
    cyl((-0.694, -0.411, 0.918), 0.061, 0.346, gun, n=10)
    p = (-0.694, -0.411, 1.318)
    disk(p, 0.278, 0.152, blueblack, n=24)
    print_face((-0.694, -0.4876, 1.318), 0.486, 0.486, oval(0, 0, 0.243, n=24))
    with part("Needle", (-0.694, -0.511, 1.318)):
        with at((-0.694, -0.511, 1.318)):
            poly([(-0.022, -0.073), (0.022, -0.073), (0.002, 0.21)], 0, 0.015, slip, F)
            disk(O, 0.042, 0.038, brass, n=9)
    motion("Needle", "z", [-130, 130])
    note(
        clearance=["Cold", "Hot", "Needle"],
        pipes={"Cold": ["ColdWest", "ColdEast"], "Hot": ["HotWest", "HotEast"]},
    )


def inspection():
    edit(
        "Sized the inspection arch for a loaded pickup, with two linked traveling scanners inside the uprights. Marked the apron clearance, hooded the overhead camera and wired separate pass, wait and hold lenses."
    )
    a = Print(blueblack, 512, 128)
    a.text(chalk, "INSPECTION", 35, 50, 61, 62, track=1.3)
    a.rect(safety, 83, 50, 26, 68, 6)
    a.text(blueblack, "4.1 M", 83, 50, 22, 38, track=1)
    for s, side in zip(sides, ["West", "East"]):
        x = 2.463 * s
        plinth((x, 0, 0), 0.703, 1.338, 0.197)
        box((x, 0, 2.347), (0.496, 0.789, 4.427), tealblue, 0.059)
        box((x - 0.006 * s, 0, 2.426), (0.511, 0.408, 4.196), blueblack, 0.043)
        cyl((x - 0.383 * s, 0, 2.383), 0.043, 3.994, steel, n=10)
        for z in [0.464, 4.354]:
            box((x - 0.245 * s, 0, z), (0.422, 0.191, 0.083), safety, 0.014)
        for k in range(10):
            box(
                (x, -0.396, 1.247 + 0.283 * k),
                (0.387, 0.034, 0.049),
                slip if k in (2, 6, 9) else chalk,
                0.009,
            )
        box((x, 0, 0.548), (0.541, 0.967, 0.627), chalk, 0.043)
        for k in range(3):
            box(
                (x, -0.486, 0.372 + k * 0.169),
                (0.353, 0.024, 0.077),
                slip,
                0.008,
                (0, -s * 0.261, 0),
            )
        blocker((x, 0, 2.32), (0.527, 0.86, 4.33))
        with part("Reader" + side, (x, 0, 1.033)):
            with at((x - 0.383 * s, 0, 1.033)):
                bearing(O, 0.054, 0.105, 0.184, slip)
                box((-0.119 * s, 0, 0), (0.121, 0.315, 0.303), chalk, 0.027)
                cyl((-0.183 * s, 0, 0), 0.106, 0.052, blueblack, X, n=12)
                ell((-0.216 * s, 0, 0), (0.034, 0.083, 0.083), "J40c0c8", n=11, m=6)
                blocker((-0.122 * s, 0, 0), (0.187, 0.283, 0.291))
        motion("Reader" + side, "y", [0, 3.036], "slide")
    box((0, 0, 4.581), (5.599, 1.012, 0.667), chalk, 0.093)
    box((0, 0, 4.917), (5.409, 0.941, 0.136), tealblue, 0.034)
    blocker((0, 0, 4.607), (5.531, 0.961, 0.719))
    for s in sides:
        plate(
            (0, s * 0.536, 4.607),
            2.171,
            0.529,
            0.083,
            0.047,
            blueblack,
            rot=mat((P / 2, 0, 0 if s < 0 else P)),
        )
        for x in sides:
            box((1.798 * x, s * 0.501, 4.621), (0.986, 0.088, 0.424), blueblack, 0.042)
            for j, (key, c) in enumerate(
                [("Stop", "Xff3021"), ("Wait", "Yffb82a"), ("Go", "Z49df89")]
            ):
                p = (1.798 * x + 0.316 * (j - 1), s * 0.556, 4.621)
                tag = key + str(int(x > 0) * 2 + int(s > 0))
                with part(tag, p):
                    ell(p, (0.124, 0.05, 0.124), c, n=13, m=7)
                    bulb(
                        tag + "Light",
                        (p[0], s * 0.631, p[2]),
                        c,
                        0.215,
                        1.951,
                        channel=key,
                    )
    with at((0, -0.419, 4.267), (-0.344, 0, 0)):
        box(O, (0.467, 0.447, 0.174), tealblue, 0.031)
        disk((0, -0.211, 0), 0.104, 0.115, blueblack, n=12)
        ell((0, -0.277, 0), (0.077, 0.034, 0.077), "J3d7396", n=11, m=6)
    socket("Passage", O)
    note(
        opening=[3.49, 4.1],
        drive_ratios={"ReaderWest": {"ReaderEast": 1.0}},
        states={"Stop": ["Stop"], "Wait": ["Wait"], "Go": ["Go"]},
        clearance=["ReaderWest", "ReaderEast"],
    )
