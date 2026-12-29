"""Roadside barriers. Local -X faces approaching traffic along the near lane."""

from spans import *


def barrier(span=6, arc_angle=0, width=0.26, height=1.117, first="In", end="Out"):
    r = Run(span, arc_angle, width=0)
    for name, t, sign in [(first, 0, 1), (end, 1, -1)]:
        register_link(name, r.grid(t), r.tangent(t) * sign, 0, "barrier")
    note(
        barrier=dict(
            width=width, height=height, path=[godpos(r.grid(t)) for t in r.marks()]
        )
    )
    return r


def orchard_fence():
    edit(
        "Cut eased arrises and sloping weather caps into split oak posts. Added staggered struts, hand-forged square washers and two rails that finish flush against the next six metre section."
    )
    r = barrier(width=0.339, height=1.163)
    for s, h in zip(sides, (0.362, 0.928)):
        box((-0.109, 0, h), (0.116, 5.999, 0.166), fleck("Bac6b39"), 0.016)
    for i, y in enumerate(row(4, 1.921)):
        with at((0, y, 0)):
            box((0, 0, 0.528), (0.186, 0.211, 1.226), timber, 0.022)
            box((0, 0, 1.168), (0.196, 0.216, 0.091), "Bd3975c", 0.013, (0, 0.251, 0))
            box((0, 0, 0.103), (0.211, 0.232, 0.261), creosote, 0.018)
            for z in (0.362, 0.928):
                box((-0.168, 0, z), (0.019, 0.106, 0.111), gunmetal, 0.008)
                cyl((-0.194, 0, z), 0.036, 0.046, stainless, X, n=6)
            if i:
                beam(
                    (-0.039, -1.914, 0.338 if i % 2 else 0.945),
                    (-0.039, 0, 0.945 if i % 2 else 0.338),
                    (0.121, 0.102),
                    "B8f542f",
                    0.013,
                )
    for s in sides:
        with at((-0.077, s * 2.761, 0)):
            verge_grass(O, 0.867, summer, True)


def safety_beam():
    edit(
        "Formed a rolled double-wave rail with returned lips, post webs and concrete feet. Set a splice behind each joint and mounted amber or white tabs above the beam."
    )
    with at((-0.193, 0, 0)):
        rail_plate(Run(6, width=0), 1, 0.02, 0.98, 0.773, 4)
    barrier(width=0.312, height=0.978)
    for s in sides:
        box((0.049, 2.879 * s, 0.772), (0.039, 0.238, 0.28), gunmetal, 0.011)
        for z in (0.656, 0.883):
            for q in sides:
                cyl((-0.059, 2.874 * s + 0.057 * q, z), 0.026, 0.081, stainless, X, n=7)


def lifting_barrier():
    edit(
        "Cast the base around two real fork pockets at 542 mm pitch. Added a tapered waist, a full-length split reflector band and two cast-in lifting eyes. Marked the crosswise entry for the forklift."
    )
    r = barrier(width=0.832, height=1.23)
    r.sweep(
        [
            (-0.412, 0.123),
            (0.412, 0.123),
            (0.412, 0.202),
            (0.197, 0.562),
            (0.143, 1.164),
            (0.106, 1.197),
            (-0.106, 1.197),
            (-0.143, 1.164),
            (-0.197, 0.562),
            (-0.412, 0.202),
        ],
        basin,
        n=1,
    )
    for a, b in [(-3, -0.398), (-0.139, 0.139), (0.398, 3)]:
        box((0, (a + b) / 2, 0.066), (0.823, b - a, 0.132), fleck("N948c7c"), 0.011)
    for s in sides:
        y = s * 0.271
        box((0, y, 0.112), (0.844, 0.279, 0.022), gunmetal, 0.004)
        for t in sides:
            box((0, y + t * 0.123, 0.063), (0.845, 0.024, 0.116), gunmetal, 0.004)
        with at((0, s * 1.921, 1.189)):
            arc(O, 0.113, 0.027, gunmetal, n=10, k=5)
            for a in sides:
                box((a * 0.114, 0, 0.006), (0.063, 0.083, 0.044), stainless, 0.006)
        for j, x in enumerate(row(10, 0.592)):
            box(
                (s * 0.169, x, 0.917),
                (0.02, 0.581, 0.212),
                chalk_line if j % 2 else red_paint,
                0.005,
                (0, -s * 0.084, 0),
            )
    socket("ForkEntry", (-0.424, 0, 0.061))
    note(fork_shoes=True, slot_pitch=0.542, fork_axis="x")


def wire_fence():
    edit(
        "Threaded three lightly sagging cables past bolted steel standards. Added swage sleeves and adjuster nuts either side of each wire clamp and capped the end posts in warning enamel."
    )
    r = barrier(width=0.296, height=1.16)
    for j, y in enumerate(row(4, 1.881)):
        with at((0, y, 0)):
            cyl((0, 0, 0.542), 0.084, 1.182, gunmetal, n=9)
            box((0, 0, 0.064), (0.31, 0.293, 0.143), basin, 0.021)
            cyl((0, 0, 1.051), 0.103, 0.183, saffron_line, n=9)
            cyl((0, 0, 1.157), 0.108, 0.045, stainless, n=9)
            for z in (0.343, 0.641, 0.941):
                box((-0.074, 0, z), (0.131, 0.158, 0.086), stainless, 0.013)
                cyl((-0.128, 0, z), 0.056, 0.241, gunmetal, Y, n=8)
                for s in sides:
                    cyl((-0.128, 0.131 * s, z), 0.061, 0.041, stainless, Y, n=6)
                if j:
                    tube(
                        [
                            (-0.128, -1.881 + 1.881 * t, z - 0.048 * sin(P * t))
                            for t in [k / 8 for k in range(9)]
                        ],
                        0.031,
                        stainless,
                        n=6,
                    )
    for s in sides:
        for z in (0.343, 0.641, 0.941):
            cyl((-0.128, s * 2.912, z), 0.033, 0.163, stainless, Y, n=6)


def split_stone():
    edit(
        "Rebuilt the parapet as uneven dry courses with staggered joints, a darker heart and upright split coping. Planted small sedums and flowering grass in individual gaps at the foot."
    )
    barrier(width=0.671, height=1.193)
    box((0, 0, 0.478), (0.342, 5.937, 0.936), "N77695e", 0.013)
    for k in range(4):
        n = (6, 8, 7, 9)[k]
        marks = (
            [-3]
            + [-3 + 6 * j / n + rng().uniform(-0.194, 0.194) for j in range(1, n)]
            + [3]
        )
        for a, b in zip(marks, marks[1:]):
            col = rng().choice(["N91846e", "N958479", "Nac8d71", "N95887c", "Nb3a48e"])
            with at((0.021 * sin(k * 1.641 + a), (a + b) * 0.5, 0.123 + 0.224 * k)):
                h = rng().uniform(0.213, 0.272)
                w = 0.639 - 0.045 * k + rng().uniform(-0.034, 0.064)
                box(
                    O,
                    (w, b - a - 0.027, h),
                    col,
                    0.044,
                    (rng().uniform(-0.083, 0.083), 0.033 * sin(a * 8), 0),
                )
    for j, y in enumerate(row(22, 6 / 22)):
        with at((0, y, 0.971)):
            d = rng().uniform(0.242, 0.399)
            box(
                (0, 0, d * 0.302),
                (0.612, 0.241, d),
                fleck(kerbstone, 0.131),
                0.039,
                (0.103 * sin(j * 2.92), -0.081, 0),
            )
    for y in (-2.262, -1.893, -0.28, 0.418, 2.454):
        with at((-0.323, y, 0.027)):
            verge_grass(O, 0.884, "78813e", y > 0)
            for u in range(3):
                soft_rock(
                    (-0.076, 0.12 * u, 0),
                    (0.099, 0.086, 0.074),
                    fleck(fieldstone, 0.176),
                )


def carriage_gate():
    edit(
        "Cut a braced green timber gate between two capped posts. Bored the hinge eyes around a separate pin, fitted an offset catch and tested the full 97 degree swing. Marked the five metre opening for a farm drive."
    )
    r = barrier(6.296, width=0.348, height=1.49)
    y0 = -2.789
    for s in sides:
        with at((0.071, 2.986 * s, 0)):
            box((0, 0, 0.713), (0.245, 0.199, 1.518), creosote, 0.021)
            box((0, 0, 1.499), (0.314, 0.274, 0.138), "Bd7a461", 0.019)
            box((0, 0, 0.117), (0.344, 0.322, 0.257), riverstone, 0.031)
    for h in (0.423, 1.109):
        box((0, -2.921, h - 0.146), (0.112, 0.387, 0.068), gunmetal, 0.011)
        cyl((0, y0, h), 0.041, 0.353, stainless, n=9)
        cyl((0, y0, h + 0.179), 0.06, 0.037, gunmetal, n=8)
    box((0.105, 2.851, 0.923), (0.112, 0.171, 0.301), gunmetal, 0.011)
    box((0.127, 2.757, 0.901), (0.046, 0.177, 0.19), "bd872c", 0.008)
    with part("LatchGate", (0, y0, 0.713)):
        for z in (0.307, 0.609, 0.923, 1.224):
            box((0, 0, z), (0.103, 5.316, 0.152), fleck("B337458", 0.043), 0.012)
        for y in (-2.599, 0.038, 2.599):
            box((0, y, 0.773), (0.182, 0.136, 1.227), spruce, 0.013)
            for z in (0.307, 1.224):
                bolt((-0.093, y, z), 0.034, (-1, 0, 0))
        for t in sides:
            beam(
                (0.071, t * 2.589, 0.293),
                (0.071, 0.039, 1.226),
                0.116,
                "B64916a",
                0.012,
            )
        for z in (0.423, 1.109):
            with at((0, y0, z)):
                turned(
                    O,
                    [(0.057, -0.081), (0.093, -0.081), (0.093, 0.082), (0.057, 0.082)],
                    gunmetal,
                    n=12,
                    closed=True,
                )
                box((0, 0.189, 0), (0.161, 0.272, 0.096), gunmetal, 0.006)
                box((-0.089, 0.516, 0), (0.043, 0.719, 0.094), gunmetal, 0.008)
                for d in (0.41, 0.786):
                    bolt((-0.116, d, 0), 0.028, (-1, 0, 0))
        box((-0.101, 2.569, 0.906), (0.069, 0.592, 0.095), gold, 0.009)
        box((-0.157, 2.414, 1.004), (0.058, 0.184, 0.179), gunmetal, 0.009)
        socket("Handle", (-0.197, 2.421, 0.989))
    motion("LatchGate", "y", [0, 97])
    socket("Drive", (0, 0, 0))
    note(clearance=["LatchGate"], gate=dict(driver="LatchGate", open=97, width=5.092))


def avalanche_fence():
    edit(
        "Separated all eight snow louvers from their frame and linked their rotations. Retained individual steel end pins inside open bushings, tied the frame back to buried footings and set two red depth discs on top."
    )
    barrier(6.132, width=0.309, height=2.576)
    panels = []
    for t in sides:
        y = t * 2.891
        box((0, y, 1.188), (0.159, 0.166, 2.391), gunmetal, 0.013)
        beam((0, y, 1.981), (0.98, y, 0.081), 0.104, stainless, 0.011)
        box((0.424, y, 0.077), (1.394, 0.212, 0.159), gunmetal, 0.011)
        for x in (-0.172, 0.974):
            bolt((x, y, 0.163), 0.044, Z)
        disk((0, y, 2.462), 0.176, 0.16, red_paint, X, n=14)
        for s in sides:
            disk((s * 0.079, y, 2.462), 0.097, 0.031, chalk_line, X, n=14)
    for j in range(8):
        z = 0.318 + j * 0.263
        for t in sides:
            with at((0, t * 2.801, z), axes(Y)):
                turned(
                    O,
                    [(0.058, -0.047), (0.058, 0.047), (0.031, 0.047), (0.031, -0.047)],
                    stainless,
                    n=9,
                    closed=True,
                )
        k = "Slat_" + str(j + 1)
        panels.append(k)
        with part(k, (0, 0, z)):
            with at((0, 0, z), rot=(0, 0.374, 0)):
                box(O, (0.083, 5.372, 0.186), fleck("Bde6726", 0.062), 0.019)
                for s in sides:
                    box((0, 2.657 * s, 0), (0.091, 0.097, 0.197), gunmetal, 0.009)
                    cyl((0, 2.741 * s, 0), 0.021, 0.124, stainless, Y, n=8)
                    box((0, 2.393 * s, 0), (0.086, 0.272, 0.19), chalk_line, 0.009)
        motion(k, "z", [-42, 42])
    note(drive_ratios={panels[0]: {k: 1 for k in panels[1:]}}, clearance=panels)


def promenade():
    edit(
        "Turned the bridge balusters with a neck bead and flared square foot. Gave the parapet a moulded handrail, bronze collars and two tapered acorn finials on recessed newels."
    )
    barrier(width=0.482, height=1.698)
    box((0, 0, 0.095), (0.412, 6, 0.189), riverstone, 0.014)
    box((0, 0, 0.211), (0.436, 6, 0.081), limestone, 0.012)
    for j, y in enumerate(row(10, 0.519)):
        with at((0, y, 0.239)):
            box((0, 0, 0.056), (0.263, 0.26, 0.127), kerbstone, 0.013)
            turned(
                O,
                [
                    (0.138, 0.102),
                    (0.142, 0.149),
                    (0.097, 0.196),
                    (0.081, 0.247),
                    (0.127, 0.31),
                    (0.143, 0.376),
                    (0.141, 0.447),
                    (0.079, 0.563),
                    (0.068, 0.652),
                    (0.094, 0.696),
                    (0.133, 0.729),
                    (0.136, 0.812),
                ],
                fleck("ead7b6"),
                n=11,
            )
            ring((0, 0, 0.678), 0.081, 0.021, limestone, n=11, k=5)
    for h, w, d, c in [
        (1.057, 0.291, 0.142, riverstone),
        (1.144, 0.409, 0.082, limestone),
        (1.19, 0.329, 0.059, kerbstone),
    ]:
        box((0, 0, h), (w, 5.402, d), c, 0.017)
    for s in sides:
        with at((0, s * 2.802, 0)):
            box((0, 0, 0.644), (0.423, 0.386, 1.29), kerbstone, 0.019)
            box((0, 0, 1.322), (0.46, 0.391, 0.138), limestone, 0.022)
            turned(
                O,
                [
                    (0.137, 1.379),
                    (0.153, 1.414),
                    (0.129, 1.463),
                    (0.177, 1.526),
                    (0.159, 1.613),
                    (0.091, 1.688),
                    (0.014, 1.729),
                ],
                limestone,
                n=12,
            )
            ring((0, 0, 1.465), 0.142, 0.021, brass, n=13, k=5)
            for f in sides:
                box((0.214 * f, 0, 0.641), (0.023, 0.241, 0.689), riverstone, 0.009)


def guard_turn():
    edit(
        "Bent a paired safety rail around a true 60 degree bend. Rotated each foot, post, splice and bidirectional warning panel into the tangent frame. Added exact end sockets for banks of curved barriers."
    )
    r = barrier(8.271, P / 3, width=0.322, height=1.082)
    r.strip(0, 0.152, 0.619, 0.227, gunmetal)
    r.strip(0, 0.136, 1.099, 0.238, stainless)
    for h in (0.444, 1.071):
        for s in sides:
            r.strip(s * 0.075, 0.043, h, 0.049, iron_blue)
    for j in range(6):
        t = 0.036 + 0.928 * j / 5
        with r.at(t, 0.068):
            box((0, 0, 0.522), (0.178, 0.169, 1.114), iron_blue, 0.008)
            box((0, 0, 0.111), (0.542, 0.398, 0.236), basin, 0.034)
            for q in sides:
                bolt((q * 0.202, 0, 0.243), 0.039, Z)
                bolt((-0.136, 0.044 * q, 0.993), 0.027, (-1, 0, 0))
        if j % 2:
            chevron_board(r, t, -1, 1, top=1.617, at_x=0.071, turn=0.422)


def crash_end():
    edit(
        "Built a sliding attenuator with staggered steel shoes, six folded cushions and a replaceable front chevron. The first five cartridges retract in proportion to their distance from the rear stop."
    )
    barrier(4.269, width=1.683, height=1.234)
    box((0, 0, 0.079), (1.715, 4.268, 0.154), gunmetal, 0.026)
    box((0, 2.077, 0.624), (1.511, 0.094, 1.156), iron_blue, 0.013)
    for s in sides:
        box((s * 0.823, 0, 0.177), (0.097, 4.263, 0.157), stainless, 0.009)
        box((s * 0.787, 0, 0.263), (0.071, 4.261, 0.064), gunmetal, 0.007)
        for y in row(7, 0.684):
            cyl((s * 0.821, y, 0.311), 0.03, 0.056, stainless, n=6)
    for h in (0.427, 0.937):
        box((0, 2.01, h), (1.381, 0.143, 0.168), gunmetal, 0.011)
    names = []
    for j in range(6):
        y = -1.661 + 0.689 * j
        k = "Cartridge_" + str(j + 1)
        with part(k, (0, y, 0.669)) if j < 5 else at():
            with at((0, y, 0)):
                box((0, 0, 0.204), (1.434, 0.39, 0.09), iron_blue, 0.017)
                box(
                    (0, 0, 0.729),
                    (1.408, 0.416, 0.999),
                    saffron_line if j % 2 == 0 else "ed842e",
                    0.058,
                    k=2,
                )
                for h in (0.427, 0.937):
                    box((0, 0, h), (1.448, 0.422, 0.101), gunmetal, 0.014)
                    for s in sides:
                        cyl((0.737 * s, 0, h), 0.057, 0.054, stainless, X, n=8)
                for s in sides:
                    box((0.661 * s, 0, 1.171), (0.119, 0.377, 0.109), reflector, 0.027)
                if not j:
                    box((0, -0.258, 0.763), (1.48, 0.16, 0.937), saffron_line, 0.033)
                    for q in (-0.17, 0.17):
                        for s in sides:
                            beam(
                                (s * 0.661, -0.367, 1.001 + q),
                                (0, -0.367, 0.551 + q),
                                0.134,
                                ink,
                                0.009,
                            )
                    socket("Bumper", (0, -0.437, 0.747))
        if j < 5:
            motion(k, "z", [-1.196 * (1 - j / 5), 0], "slide")
            names.append(k)
    note(
        drive_ratios={names[0]: {k: 1 - (j + 1) / 5 for j, k in enumerate(names[1:])}},
        clearance=names,
    )
