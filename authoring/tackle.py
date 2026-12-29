"""Fairleads, drums and anchor fittings with actual rope paths."""

from lifting import forged_hook
from refit import *


def helical(p, d, r, span, turns, c=sand, axis=X, points=14):
    with at(p, axes(axis)):
        path = []
        for i in range(turns * points + 1):
            angle = i * T / points
            u = i / (turns * points)
            path.append((d * cos(angle), d * sin(angle), span * (u - 0.5)))
        tube(path, r, c, n=6)


def guide_plate(p, d, c=gun, r=0.016):
    x, y, h = d
    with at(p):
        flat_panel(O, x, y, h, r * 2.3, c, Z)
        for s in sides:
            for t in sides:
                x0, y0 = (x / 2 - 2 * r) * s, (y / 2 - 2 * r) * t
                bolt((x0, y0, h / 2 + r * 0.131), r, Z, steel)


def drum(i):
    width = [0.318, 0.707, 0.544][i]
    r = [0.102, 0.147, 0.119][i]
    side = width * 0.5
    p = V((0, 0, r + 0.101))
    color = [cherry, teal, gold][i]
    cable = [sand, iron, "d84b32"][i]
    roll = side - 0.078
    guide_plate((0, 0, 0.021), (width + 0.154, 2 * r + 0.164, 0.042), iron)
    for s in sides:
        x = s * (side + 0.019)
        with at((x, 0, 0), SIDE):
            poly(
                [
                    (-r - 0.046, 0.033),
                    (r + 0.046, 0.033),
                    (0.103, p.z + 0.014),
                    (0.062, p.z + 0.083),
                    (-0.061, p.z + 0.083),
                    (-0.104, p.z + 0.022),
                ],
                0,
                0.041,
                gun,
            )
            flat_panel((0, p.z, s * 0.031), 0.181, 0.153, 0.023, 0.044, color, Z)
            for a, b in circle(5):
                bolt((a * 0.065, p.z + b * 0.051, s * 0.051), 0.011, Z, steel)
        for t in sides:
            box((x - s * 0.013, t * (r + 0.009), 0.065), (0.091, 0.039, 0.089), gun)
    with part("Drum", p):
        cyl(p, r - 0.018, width - 0.094, gun, X, n=14)
        for s in sides:
            x = s * (side - 0.041)
            cyl((x, 0, p.z), r + 0.029, 0.041, color, X, 0.008, n=18)
            ring((x + s * 0.02, 0, p.z), r + 0.011, 0.008, steel, X, 18, 6)
            for a, b in circle(6):
                cyl(
                    (x + s * 0.021, (r - 0.018) * a, p.z + (r - 0.018) * b),
                    0.014,
                    0.008,
                    iron,
                    X,
                    0,
                    7,
                )
        turns = round(2 * roll / 0.026)
        helical(p, r - 0.003, 0.93 * roll / turns, 2 * roll, turns, cable)
        if i == 0:
            x = side + 0.114
            cyl((x - 0.023, 0, p.z), 0.039, 0.043, iron, X, n=10)
            beam((x, 0, p.z), (x, 0.057, p.z + 0.17), (0.039, 0.033), steel)
            cyl(
                (x + 0.096, 0.057, p.z + 0.17),
                0.039,
                0.176,
                board(wood),
                X,
                0.011,
                n=12,
            )
            for s in sides:
                cyl(
                    (x + 0.091 + s * 0.081, 0.057, p.z + 0.17),
                    0.041,
                    0.014,
                    brass,
                    X,
                    n=12,
                )
            socket("Grip", (x + 0.089, 0.057, p.z + 0.17))
    motion("Drum", "x")
    socket("Base")
    if i == 0:
        for s in sides:
            box((-0.226, s * 0.084, 0.151), (0.067, 0.088, 0.069), iron)
        # Reversible pawl and red release.
        cyl((-0.231, 0, p.z), 0.082, 0.036, brass, X, n=16)
        for j in range(12):
            with at((-0.231, 0, p.z), (j * T / 12, 0, 0)):
                box((0, 0.077, 0), (0.033, 0.035, 0.019), brass, 0.004, (0.418, 0, 0))
        beam((-0.249, -0.062, 0.139), (-0.249, -0.181, 0.24), (0.029, 0.019), gun)
        cyl((-0.251, -0.167, 0.236), 0.026, 0.043, color, X, n=12)
        socket("Lead", (0, -r - 0.032, p.z))
    if i == 1:
        x = side + 0.204
        cyl((x, 0, p.z), 0.131, 0.249, teal, X, 0.019, n=16)
        for u in row(5, 0.032):
            cyl((x + u, 0, p.z), 0.136, 0.012, gun, X, 0.003, n=16)
        for s in sides:
            y = s * 0.067
            cyl((x, y, p.z + 0.133), 0.031, 0.079, brass, n=8)
            tube(
                [
                    (x, y, p.z + 0.164),
                    (x + 0.048, y, p.z + 0.217),
                    (x + 0.131, y, p.z + 0.219),
                    (x + 0.203, y, p.z + 0.177),
                    (x + 0.211, y, p.z + 0.017),
                ],
                0.021,
                rubber,
                n=8,
            )
            cyl((x + 0.211, y, p.z + 0.036), 0.032, 0.061, steel, n=8)
            socket("Hydraulic_" + str(s + 1), (x + 0.211, y, p.z + 0.007))
        socket("Lead", (0, -r - 0.03, p.z))
    if i == 2:
        x = side + 0.156
        cyl((x, 0, p.z), 0.103, 0.202, gun, X, 0.014, n=16)
        for j in range(9):
            with at((x, 0, p.z), (j * T / 9, 0, 0)):
                box((0, 0, 0.099), (0.136, 0.014, 0.026), steel)
        box((x - 0.014, 0, p.z + 0.142), (0.214, 0.186, 0.116), gold, 0.027)
        box((x - 0.014, 0, p.z + 0.198), (0.227, 0.197, 0.043), iron, 0.012)
        for s in sides:
            cyl((x + 0.034 * s, 0, p.z + 0.231), 0.016, 0.031, brass, n=8)
            tube(
                [
                    (x + 0.034 * s, 0, p.z + 0.251),
                    (x + 0.034 * s, 0.117, p.z + 0.232),
                    (x + 0.073 * s, 0.133, p.z + 0.152),
                    (x + 0.071 * s, 0.088, p.z + 0.066),
                ],
                0.011,
                red if s > 0 else ink,
            )
        # True slot in the nose, with rolled lip.
        for s in sides:
            box((s * 0.172, -0.179, 0.121), (0.051, 0.077, 0.217), gun)
        gasket((0, -0.219, 0.154), 0.331, 0.103, 0.048, 0.026, steel, F)
        socket("Lead", (0, -0.226, 0.154))
    note(clearance=["Drum"])
    edit(
        [
            "Cut a working crank radius around the side bearing, turned a wood grip on brass collars and wound the drum beside a ratchet pawl",
            "Set a wound steel drum between cheek plates with separate grooved hydraulic drive and crimped return hose fittings",
            "Replaced solid cable outlet with a through fairlead and gave the drum its own pivot, finned electric motor, solenoid and terminal boots",
        ][i]
    )


def sheave(p, r, d, c, axis=Y):
    with at(p, axes(axis)):
        lathe(
            O,
            [
                (0.24 * r, -0.473 * d),
                (0.67 * r, -0.398 * d),
                (0.917 * r, -0.5 * d),
                (r, -0.449 * d),
                (r, -0.321 * d),
                (0.826 * r, -0.134 * d),
                (0.799 * r, 0),
                (0.826 * r, 0.134 * d),
                (r, 0.321 * d),
                (r, 0.449 * d),
                (0.917 * r, 0.5 * d),
                (0.67 * r, 0.398 * d),
                (0.24 * r, 0.473 * d),
            ],
            c,
            20,
            Z,
            False,
            True,
        )
        for s in sides:
            ring((0, 0, s * 0.437 * d), 0.38 * r, 0.067 * r, gun, Z, 14, 5)
            for x, y in circle(6):
                cyl(
                    (x * r * 0.55, y * r * 0.55, s * 0.412 * d),
                    0.092 * r,
                    d * 0.051,
                    iron,
                    Z,
                    0,
                    n=7,
                )


def double_block():
    z = 0.19
    for s in sides:
        y = 0.057 * s
        key = "Sheave_" + str(s + 1)
        with part(key, (0, y, z)):
            sheave((0, y, z), 0.171, 0.091, gold)
        motion(key, "z")
        for x in (-0.154, 0.154):
            socket("Lead_" + str(s + 1) + str(int(x > 0)), (x, y, z))
        outline = [
            (-0.108, 0.107),
            (-0.09, 0.051),
            (-0.043, 0.034),
            (0.043, 0.034),
            (0.09, 0.051),
            (0.109, 0.107),
            (0.091, 0.296),
            (0.053, 0.486),
            (-0.053, 0.486),
            (-0.091, 0.296),
        ]
        poly(outline, -s * 0.136, 0.041, cherry, F)
        disk((0, s * 0.163, z), 0.078, 0.027, gun)
        bolt((0, s * 0.193, z), 0.043, Y, steel)
        bolt((0, s * 0.163, 0.457), 0.028, Y, iron)
    disk((0, 0, z), 0.031, 0.366, steel)
    disk((0, 0, 0.448), 0.042, 0.286, iron)
    ring((0, 0, 0.517), 0.101, 0.029, iron, X, 20, 7)
    socket("Hang", (0, 0, 0.588))
    note(clearance=["Sheave_0", "Sheave_2"])
    edit(
        "Separated the two grooved brass sheaves on a through axle, tapered the pressed cheek plates and fitted a cross-pin to the hanger"
    )


def fairlead():
    # Rollers overlap only in projection. All four axes can turn independently.
    keys = []
    for s in sides:
        x = s * 0.281
        guide_plate((x, 0, 0.021), (0.106, 0.209, 0.042), iron, 0.009)
        box((x, 0.059, 0.16), (0.062, 0.119, 0.276), gun)
        for t in sides:
            z = 0.163 + t * 0.101
            box((x, -0.026, z), (0.068, 0.247, 0.071), gun)
            cyl((x + 0.041 * s, 0.041, z), 0.027, 0.024, steel, X, n=10)
        for z in (0.04, 0.279):
            box((s * 0.228, -0.073, z), (0.107, 0.134, 0.029), gun)
        for axis in ("x", "y"):
            name = "Roller_" + axis + str(s + 1)
            p = (
                (0, 0.043, 0.163 + s * 0.102)
                if axis == "x"
                else (s * 0.193, -0.077, 0.16)
            )
            direction = X if axis == "x" else Z
            length = 0.445 if axis == "x" else 0.197
            with part(name, p):
                cyl(p, 0.047, length, steel, direction, 0.007, n=14)
                for t in sides:
                    pos = V(p) + V(direction) * (length * 0.5 - 0.022) * t
                    cyl(pos, 0.049, 0.019, gun, direction, n=14)
            motion(name, axis)
            keys.append(name)
        bolt((s * 0.199, -0.077, 0.304), 0.023, Z, steel)
    socket("Lead", (0, -0.166, 0.163))
    socket("Return", (0, 0.108, 0.163))
    socket("Base")
    note(clearance=keys)
    edit(
        "Set vertical rollers forward of the horizontal pair so their ends clear, with through-hole throat, pin caps, feet and inner and outer rope guides"
    )


def corner():
    for z in (0.032, 0.217):
        poly(
            [
                (-0.237, -0.246),
                (-0.123, -0.246),
                (0.237, 0.113),
                (0.237, 0.243),
                (-0.237, 0.243),
            ],
            z,
            0.049,
            gold,
        )
        for x, y in [(-0.181, 0.177), (0.18, 0.189), (-0.18, -0.179)]:
            bolt((x, y, z + 0.026 if z > 0.1 else z - 0.026), 0.026, Z, gun)
    for x, y in [(-0.181, 0.177), (0.18, 0.184), (-0.18, -0.179)]:
        cyl((x, y, 0.129), 0.022, 0.164, gun, n=8)
    cyl((0, 0, 0.126), 0.032, 0.233, steel, n=12)
    bolt((0, 0, 0.261), 0.057, Z, gun)
    with part("Sheave", (0, 0, 0.129)):
        sheave((0, 0, 0.129), 0.19, 0.103, gun, Z)
    motion("Sheave", "y")
    socket("Lead", (0, -0.169, 0.129))
    socket("Return", (0.169, 0, 0.129))
    note(clearance=["Sheave"])
    edit(
        "Pierced the corner block between paired mounting plates and centered a flanged guide roller on the two right-angle rope leads"
    )


def capstan():
    guide_plate((0, 0, 0.032), (0.629, 0.628, 0.064), gun, 0.026)
    lathe(O, [(0.271, 0.053), (0.273, 0.103), (0.22, 0.142), (0.177, 0.143)], iron, 24)
    for u, v in circle(8):
        bolt((0.251 * u, 0.251 * v, 0.126), 0.023, Z, steel)
    with part("Head", (0, 0, 0.151)):
        lathe(
            O,
            [
                (0.18, 0.149),
                (0.211, 0.156),
                (0.201, 0.169),
                (0.161, 0.189),
                (0.149, 0.214),
                (0.147, 0.353),
                (0.153, 0.403),
                (0.227, 0.429),
                (0.231, 0.443),
                (0.192, 0.468),
            ],
            gun,
            n=24,
        )
        cyl((0, 0, 0.466), 0.163, 0.041, teal, n=18)
        for a, b in circle(6):
            bolt((a * 0.111, b * 0.111, 0.498), 0.019, Z, brass)
        bolt((0, 0, 0.502), 0.051, Z, iron)
    motion("Head", "y")
    helical((0, 0, 0.29), 0.185, 0.021, 0.139, 3, sand, Z, 21)
    tube(
        [(0.185, 0, 0.2205), (0.185, -0.267, 0.2205), (0.187, -0.366, 0.201)],
        0.024,
        sand,
        n=7,
    )
    tube(
        [(0.185, 0, 0.3595), (0.185, 0.246, 0.3595), (0.185, 0.321, 0.358)],
        0.024,
        sand,
        n=7,
    )
    for t in sides:
        y = 0.261 * t
        z = 0.3595 if t > 0 else 0.2205
        ring((0.191, y, z), 0.047, 0.012, brass, Y, 14, 6)
        beam((0.191, y, 0.082), (0.191, y, z - 0.041), 0.038, gun)
    socket("Base")
    socket("Lead", (0.187, -0.366, 0.201))
    socket("Return", (0.185, 0.321, 0.358))
    note(clearance=["Head"])
    edit(
        "Separated the capstan head from the base and ran the rope through a low inlet, three spaced helical turns and a high exit guide"
    )


def chain_link(p, width, length, r, c, rot=None):
    with at(p, rot):
        gasket(O, width, length, width * 0.499, r, c, F, n=3, k=5)


def chain_block():
    p = (0, 0, 0.823)
    lathe(
        p,
        [
            (0.078, -0.117),
            (0.167, -0.112),
            (0.206, -0.086),
            (0.22, -0.061),
            (0.22, 0.065),
            (0.201, 0.097),
            (0.147, 0.127),
            (0.073, 0.129),
        ],
        orange,
        20,
        Y,
    )
    for s in sides:
        y = s * 0.114
        disk((0, y, p[2]), 0.141, 0.054, gun, n=16)
        for u, v in circle(6):
            bolt((u * 0.164, y, 0.823 + v * 0.164), 0.018, Y, steel)
    ring((0, 0, 1.108), 0.129, 0.037, iron, Y, 16, 7)
    socket("Hang", (0, 0, 1.193))
    for x in (-0.094, 0.094):
        for j in range(7):
            chain_link(
                (x, 0, 0.659 - j * 0.064),
                0.058,
                0.099,
                0.011,
                gun if j % 2 == 0 else iron,
                (0, 0, j % 2 * pi / 2),
            )
    for j in range(12):
        a = T * j / 12
        x = 0.117 * cos(a)
        z = 0.628 + 0.167 * sin(a)
        chain_link(
            (x + 0.244, 0, z), 0.051, 0.106, 0.009, brass, (0, -a, pi / 2 * (j % 2))
        )
    with part("Clutch", (0, -0.166, 0.823)):
        disk((0, -0.179, 0.823), 0.097, 0.049, red)
        bolt((0, -0.216, 0.823), 0.046, F, steel)
        beam((0, -0.196, 0.823), (-0.164, -0.198, 0.74), (0.031, 0.045), red)
        disk((-0.157, -0.204, 0.744), 0.037, 0.068, rubber, n=10)
    motion("Clutch", "z", [-26, 51])
    disk((0, 0, 0.241), 0.113, 0.116, gun)
    for s in sides:
        flat_panel((0, 0.068 * s, 0.241), 0.261, 0.169, 0.043, 0.046, orange)
        bolt((0, 0.101 * s, 0.241), 0.033, Y, iron)
    forged_hook((0, 0, 0.183), 0.837, steel)
    socket("Hook", (0, 0, -0.042))
    note(clearance=["Clutch"])
    edit(
        "Hung a return wheel between opposing chain runs, added a secondary brass haul loop and put the clutch lever on its own axle"
    )


def tackle(i):
    if i <= 2:
        return drum(i)
    [double_block, fairlead, corner, capstan, chain_block][i - 3]()


def webbing(x0, x1, y, z, w, c, stitch=True, edge=cream):
    x = (x0 + x1) / 2
    d = x1 - x0
    box((x, y, z), (d, w, 0.012), c, 0.003)
    if stitch:
        for s in sides:
            box((x, y + s * w * 0.38, z + 0.0062), (d - 0.017, 0.004, 0.0019), edge, 0)
        for t in sides:
            stick(
                (x0 + 0.012, y + t * 0.31 * w, z + 0.008),
                (x0 + w * 0.83, y - t * 0.31 * w, z + 0.008),
                0.0019,
                edge,
                n=5,
            )


def ratchet():
    # Open winding slit and sprung release beneath the lever.
    webbing(-0.481, -0.111, 0, 0.024, 0.083, orange)
    with at((-0.411, 0, 0.113)):
        cyl(O, 0.104, 0.091, orange, Y, n=26)
        for s in sides:
            for j in range(5):
                ring((0, s * 0.047, 0), 0.044 + j * 0.014, 0.003, "c65325", Y, 20, 5)
            disk((0, s * 0.046, 0), 0.034, 0.007, iron, Y, n=14)
        arc(O, 0.106, 0.007, gold, pi, T, F, n=14, k=6)
    for s in sides:
        y = s * 0.061
        poly(
            [
                (-0.196, 0.012),
                (0.119, 0.012),
                (0.123, 0.087),
                (0.044, 0.13),
                (-0.047, 0.129),
                (-0.11, 0.069),
                (-0.196, 0.066),
            ],
            -y,
            0.017,
            brass,
            F,
        )
        for x in (-0.158, 0.084):
            cyl((x, 0, 0.05), 0.017, 0.166, steel, Y, n=10)
            bolt((x, s * 0.084, 0.05), 0.021, Y, gun)
        disk((-0.011, s * 0.079, 0.073), 0.052, 0.021, iron, Y, n=12)
        for j in range(11):
            with at((-0.011, s * 0.079, 0.073), (0, T * j / 11, 0)):
                box((0, 0, 0.05), (0.019, 0.023, 0.02), gun, 0.004, (0, 0.44, 0))
    cyl((-0.011, 0, 0.076), 0.036, 0.097, orange, Y, n=12)
    with part("Latch", (-0.011, 0, 0.073)):
        with at((-0.011, 0, 0.073), (0, -0.316, 0)):
            for s in sides:
                y = 0.109 * s
                beam((-0.012, y, 0), (0.211, y, 0.062), (0.024, 0.028), steel, 0.006)
                disk((0, y, 0), 0.031, 0.031, brass)
                bolt((0, s * 0.128, 0), 0.016, Y, iron)
            cyl((0.209, 0, 0.062), 0.029, 0.258, ink, Y, n=12)
            for y in row(5, 0.031):
                ring((0.209, y, 0.062), 0.028, 0.003, tire, Y, 10, 4)
            box((0.137, 0, 0.052), (0.047, 0.202, 0.026), gold)
            socket("Grip", (0.209, 0, 0.062))
    motion("Latch", "z", [0, 82])
    socket("Tie", (-0.161, 0, 0.053))
    socket("Exit", (0.08, 0, 0.044))
    note(clearance=["Latch"])
    edit(
        "Rebuilt the strap ratchet with a steel release paddle, twin toothed side wheels, stitched web and a ribbed handle on an independent pin"
    )


def recoil():
    p = (0, 0, 0.181)
    for s in sides:
        with at((0, 0.099 * s, 0.181)):
            lathe(
                O,
                [
                    (0.051, -0.032),
                    (0.156, -0.026),
                    (0.181, -0.011),
                    (0.176, 0.014),
                    (0.134, 0.039),
                    (0.041, 0.049),
                ],
                iron,
                18,
                (0, s, 0),
            )
            ring((0, s * 0.027, 0), 0.149, 0.009, orange, Y, 20, 6)
            for u, v in circle(6):
                bolt((u * 0.117, s * 0.045, v * 0.117), 0.014, Y, steel)
            disk((0, s * 0.06, 0), 0.057, 0.044, teal)
    cyl(p, 0.131, 0.142, teal, Y, n=18)
    for z in (0.057, 0.082):
        cyl((0.204, 0, z), 0.013, 0.187, steel, Y, n=10)
    for s in sides:
        beam((0.206, s * 0.079, 0.051), (0.054, s * 0.079, 0.204), (0.036, 0.039), gun)
    webbing(0, 0.455, 0, 0.07, 0.091, orange)
    with at((0.467, 0, 0.07)):
        gasket(O, 0.142, 0.151, 0.037, 0.015, steel, Z)
        box((-0.022, 0, 0), (0.093, 0.105, 0.027), rubber)
        socket("Tie", (0.068, 0, 0))
    with part("Rewind", (0, -0.201, 0.181)):
        disk((0, -0.208, 0.181), 0.061, 0.031, steel)
        box((0.031, -0.237, 0.181), (0.192, 0.037, 0.043), orange)
        disk((0.121, -0.266, 0.181), 0.032, 0.081, rubber, n=10)
    motion("Rewind", "z")
    socket("Base", (0, 0, 0))
    note(clearance=["Rewind"])
    edit(
        "Housed the recoil strap in a clamshell with a pair of feed rollers, a free turning return knob and a captive end loop"
    )


def hook_head(p, s, c=steel):
    with at(p, scale=(s, 1, 1)):
        ring(O, 0.032, 0.009, gun, Y, 14, 6)
        stick((0.024, 0, 0), (0.081, 0, 0.007), 0.017, c, n=8)
        path = [
            (0.059, 0, 0.006),
            (0.136, 0, 0.026),
            (0.177, 0, 0.061),
            (0.176, 0, 0.119),
            (0.142, 0, 0.147),
            (0.084, 0, 0.127),
            (0.059, 0, 0.091),
        ]
        tube(path, 0.016, c, n=8)
        stick((0.072, 0, 0.021), (0.061, 0, 0.106), 0.008, brass, n=6)
        disk((0.072, -0.014, 0.024), 0.012, 0.011, iron, n=8)


def hook_chain():
    step = 0.079
    for j, x in enumerate(row(12, step)):
        chain_link(
            (x, 0, 0.051),
            0.065,
            0.118,
            0.012,
            steel if j in (0, 11) else gun,
            mat((0, pi * 0.5, 0)) @ mat((0, 0, pi * 0.5 * (j % 2))),
        )
    for s in sides:
        x = s * 0.499
        hook_head((x, 0, 0.051), s, red)
        socket("Tie" if s < 0 else "Return", (x + s * 0.121, 0, 0.146))
    edit(
        "Interlaced twelve elongated chain links and added a keeper and swivel eye to both forged red hooks"
    )


def elastic_pair():
    for j in sides:
        c = red if j < 0 else "da8524"
        pts = []
        for k in range(25):
            u = k / 24
            d = sin(u * pi)
            pts.append(
                (
                    0.916 * (u - 0.5),
                    j * (0.041 + d * 0.067),
                    0.233 - d * (0.158 if j > 0 else 0.216),
                )
            )
        tube(pts, 0.016, c, n=8)
        for s in sides:
            x = s * 0.445
            y = j * 0.041
            lathe(
                (x, y, 0.231),
                [(0.021, -0.061), (0.025, -0.043), (0.025, 0.041), (0.021, 0.064)],
                rubber,
                10,
                X,
            )
            for u in row(3, 0.018):
                cyl((x + u, y, 0.231), 0.026, 0.009, c, X, n=8)
    for s in sides:
        tube(
            [
                (s * 0.459, -0.04, 0.231),
                (s * 0.529, -0.021, 0.258),
                (s * 0.529, 0.021, 0.258),
                (s * 0.461, 0.041, 0.231),
            ],
            0.017,
            steel,
            n=8,
        )
        with at((s * 0.542, 0, 0.27), scale=(s, 1, 1)):
            arc((0.049, 0, 0), 0.069, 0.014, gun, pi, 2.674 * pi, F, 14, 7)
            ell((0.012, 0, 0.057), 0.021, gold, n=8)
            socket("Tie" if s < 0 else "Return", (0.049, 0, -0.047))
    edit(
        "Gave the two cords different amounts of sag with fluted black ferrules, connecting eyes, open wire hooks and protective end caps"
    )


def clevis():
    # Clear bore through both bosses so the pin can be extracted.
    for s in sides:
        x = s * 0.134
        lathe(
            (x, 0, 0.061),
            [
                (0.025, -0.041),
                (0.051, -0.041),
                (0.061, -0.032),
                (0.061, 0.034),
                (0.054, 0.043),
                (0.025, 0.043),
            ],
            gun,
            14,
            X,
            False,
            True,
        )
        cyl((x, 0, 0.169), 0.042, 0.138, gun, n=12)
        cyl((x, 0, 0.13), 0.047, 0.034, steel, n=12)
    arc((0, 0, 0.229), 0.134, 0.042, gun, 0, pi, F, 16, 8)
    with part("Pin", (0, 0, 0.061)):
        cyl((0.013, 0, 0.061), 0.021, 0.426, brass, X, n=14)
        for y in row(5, 0.009):
            ring((y - 0.172, 0, 0.061), 0.021, 0.002, steel, X, 12, 5)
        cyl((0.203, 0, 0.061), 0.046, 0.05, orange, X, n=12)
        ring((0.261, 0, 0.061), 0.042, 0.011, orange, Y, 14, 6)
        socket("PinEye", (0.293, 0, 0.061))
    motion("Pin", "x", [0, 0.394], "slide")
    socket("Tie", (0, 0, 0.318))
    socket("Return", (0, 0, 0.084))
    note(clearance=["Pin"])
    edit(
        "Bored both shackle eyes, ran a bordered bronze pin through them and made the pin slide fully free by its orange pull ring"
    )


def tie_ring():
    guide_plate((0, 0, 0.014), (0.295, 0.197, 0.028), iron, 0.016)
    for s in sides:
        x = 0.089 * s
        box((x, 0, 0.047), (0.029, 0.098, 0.051), gun)
        cyl((x, 0, 0.072), 0.032, 0.027, steel, X, n=12)
        bolt((s * 0.11, 0, 0.072), 0.017, X, gun)
    with part("Eye", (0, 0, 0.073)):
        cyl((0, 0, 0.073), 0.021, 0.118, steel, X, n=12)
        tube(
            [
                (-0.049, 0, 0.073),
                (-0.055, 0, 0.149),
                (-0.033, 0, 0.182),
                (0.033, 0, 0.182),
                (0.055, 0, 0.149),
                (0.049, 0, 0.073),
            ],
            0.015,
            chrome,
            n=8,
        )
        socket("Tie", (0, 0, 0.166))
    motion("Eye", "x", [-94, 94])
    note(clearance=["Eye"])
    edit(
        "Hung a folding steel D eye between two capped posts on a four-bolt plate. The strap marker travels with the eye"
    )


def binder():
    for s in sides:
        x = 0.391 * s
        ring((x, 0, 0.059), 0.047, 0.012, gun, Y, n=16, k=7)
        cyl((s * 0.27, 0, 0.059), 0.019, 0.184, steel, X, n=12)
        for u in row(10, 0.009):
            ring((s * 0.239 + u, 0, 0.059), 0.019, 0.003, gun, X, 10, 4)
        with at((s * 0.129, 0, 0.059), axes(X)):
            lathe(
                O,
                [(0.026, -0.066), (0.041, -0.066), (0.043, 0.067), (0.026, 0.067)],
                red,
                12,
                Z,
                False,
                True,
            )
        box((0.018 * s, 0, 0.059), (0.123, 0.082, 0.077), cherry)
        cyl((s * 0.078, 0, 0.059), 0.049, 0.038, brass, X, n=8)
    with part("Lever", (0, 0, 0.059)):
        beam((0, -0.012, 0.116), (0, -0.163, 0.39), (0.038, 0.034), red)
        stick((0, -0.132, 0.341), (0, -0.214, 0.471), 0.034, rubber, n=10, bev=0.007)
        ring((0, 0, 0.059), 0.074, 0.014, gun, X, n=16, k=6)
        socket("Grip", (0, -0.189, 0.419))
    motion("Lever", "x", [-42, 39])
    socket("Tie", (-0.393, 0, 0.059))
    socket("Return", (0.393, 0, 0.059))
    note(clearance=["Lever"])
    edit(
        "Threaded the opposed binder studs, brazed terminal eyes at the ends and mounted a separate ratchet lever on the spindle"
    )


def rope_coil():
    path = []
    for k in range(181):
        t = k / 180
        a = t * 5 * T
        r = 0.304 + 0.021 * sin(a * 2 + 0.463) + 0.01 * cos(a * 3)
        path.append((r * cos(a) * 1.18, r * sin(a), 0.028 + t * 0.19))
    tube(
        [(0.62, -0.27, 0.021), (0.456, -0.187, 0.027)]
        + path
        + [(0.361, 0.131, 0.208), (0.213, 0.271, 0.244), (0.09, 0.284, 0.242)],
        0.02,
        "d6b07a",
        n=8,
    )
    for a in (0.907, 3.791):
        r = 0.304 + 0.021 * sin(a * 2 + 0.463) + 0.01 * cos(a * 3)
        with at((r * cos(a) * 1.18, r * sin(a), 0.124), (0, 0, a)):
            for y in row(4, 0.028):
                gasket((0, y, 0), 0.083, 0.239, 0.038, 0.014, cherry, F, n=3, k=5)
    # Spliced tail and compact whipping.
    with at((0.579, -0.24, 0.023), (0, 0.085, -0.49)):
        for x in row(5, 0.009):
            cyl((x, 0, 0), 0.023, 0.006, red, X, n=8)
        for a, b in circle(5):
            stick(
                (0.021, a * 0.009, b * 0.009),
                (0.091, a * 0.019, b * 0.012),
                0.006,
                sand,
                0.003,
                n=6,
            )
    socket("Tie", (0.643, -0.264, 0.024))
    socket("Return", (0.09, 0.284, 0.242))
    edit(
        "Laid a continuous, slightly oval five-turn coil with two groups of red seizings, a loose tail, whipping and teased fibres"
    )


def cam_buckle():
    webbing(-0.364, 0.227, 0, 0.031, 0.077, teal)
    for s in sides:
        box((0, 0.058 * s, 0.046), (0.184, 0.016, 0.081), gun)
        bolt((0.019, 0.071 * s, 0.079), 0.016, Y, steel)
    cyl((-0.063, 0, 0.054), 0.012, 0.086, steel, Y, n=8)
    box((-0.004, 0, 0.009), (0.181, 0.121, 0.017), steel)
    with part("Tongue", (0.018, 0, 0.085)):
        disk((0.018, 0, 0.085), 0.028, 0.089, brass)
        beam((0.024, 0, 0.089), (-0.109, 0, 0.131), (0.091, 0.023), orange, 0.008)
        for u in row(4, 0.021):
            box(
                (u - 0.062, 0, 0.131 - 0.32 * u),
                (0.009, 0.073, 0.014),
                gold,
                0.004,
                (0, 0.326, 0),
            )
        for y in row(6, 0.013):
            box((0.029, y, 0.055), (0.024, 0.009, 0.015), gun, 0.003)
    motion("Tongue", "z", [-28, 0])
    gasket((0.258, 0, 0.034), 0.131, 0.115, 0.033, 0.011, gun, Z)
    box((0.203, 0, 0.035), (0.069, 0.081, 0.023), teal)
    socket("Tie", (0.302, 0, 0.035))
    socket("Return", (-0.361, 0, 0.032))
    note(clearance=["Tongue"])
    edit(
        "Fed a stitched teal strap under the toothed cam, cut a ribbed thumb pad and hung a separate rolled attachment eye"
    )


def cargo_mesh():
    # Fit Bluebell's four real anchors. Flags identify the short sides.
    w, d = 0.721, 0.596
    z = 0.707
    # Web crossings follow the six lifting grips, with a few millimetres
    # left over for rounding and movement of individual handles.
    warp = [-w, -0.598, -0.475, -0.231, 0, 0.231, 0.475, 0.598, w]
    weft = [-d, -0.446, -0.253, -0.123, 0, 0.123, 0.253, 0.446, d]
    for k in range(2):
        for i in range(9):
            verts = []
            for j in range(9):
                x, y = (warp[i], weft[j]) if k == 0 else (warp[j], weft[i])
                h = z + 0.008 * (-1) ** (i + j + k)
                verts.append((x, y, h))
            c = iron if i in (0, 8) else ("c95327" if k else "e27926")
            for a, b in zip(verts, verts[1:]):
                beam(a, b, (0.037 if i in (0, 8) else 0.026, 0.009), c, 0.003)
    for s in sides:
        for t in sides:
            p = (s * 0.941, t * 0.803, 0)
            key = "Tie_" + ("L" if s < 0 else "R") + ("1" if t < 0 else "2")
            socket(key, p)
            # The lip drops below the top of the eye, in the gap between
            # the outer face of the stake and the inboard edge of the ring.
            with at(p, scale=(s, 1, 1)):
                tube(
                    [
                        (0.004, 0, -0.018),
                        (0.023, 0, -0.016),
                        (0.034, 0, 0.017),
                        (0.031, 0, 0.049),
                        (0.013, 0, 0.073),
                        (0.012, -0.016 * t, 0.119),
                    ],
                    0.006,
                    brass,
                    n=7,
                )
                box((0.013, -0.018 * t, 0.121), (0.032, 0.071, 0.029), gun)
            start = (s * 0.954, t * 0.785, 0.122)
            bend = (s * 0.944, t * 0.77, 0.217)
            mid = (s * 0.824, t * 0.713, 0.641)
            beam(start, bend, (0.041, 0.014), orange, 0.004)
            beam(bend, mid, (0.041, 0.014), orange, 0.004)
            for corner in (
                (s * w, t * d, z),
                (s * warp[6], t * d, z),
                (s * w, t * weft[6], z),
            ):
                beam(mid, corner, (0.033, 0.013), orange, 0.004)
            p1 = (s * 0.903, t * 0.752, 0.369)
            with at(p1, (0.111 * t, -0.167 * s, 0)):
                box(O, (0.084, 0.067, 0.109), gun)
                box((0, t * 0.036, 0.007), (0.049, 0.019, 0.069), brass)
    socket("Tie", (0, 0, z))
    note(
        carrier=1,
        restraint_load=263,
        anchor_set=["Tie_L1", "Tie_R1", "Tie_L2", "Tie_R2"],
    )
    edit(
        "Set the net crossings over the six churn handles, with four corner bridles and buckles spaced to the pickup’s actual tie points"
    )


def chock():
    with at(rot=SIDE):
        outline = [
            (-0.226, 0.034),
            (0.229, 0.034),
            (0.224, 0.273),
            (0.141, 0.277),
            (0.059, 0.149),
            (-0.036, 0.081),
            (-0.197, 0.07),
        ]
        poly(outline, 0, 0.247, gold)
        for t in sides:
            poly(
                [
                    (-0.066, 0.058),
                    (0.198, 0.058),
                    (0.193, 0.248),
                    (0.157, 0.248),
                    (0.078, 0.116),
                ],
                t * 0.128,
                0.013,
                "a45e21",
            )
            for x, y in ((0.137, 0.096), (0.155, 0.176)):
                bolt((x, y, t * 0.14), 0.018, Z, steel)
            beam((0.072, 0.156, t * 0.135), (0.15, 0.266, t * 0.135), 0.019, ink)
    for y in row(7, 0.067):
        box((0, y, 0.026), (0.248, 0.042, 0.052), rubber, 0.006)
    for j in range(5):
        y = 0.016 + 0.027 * j
        z = 0.124 if not j else 0.137 + 0.029 * j
        box((0, y, z), (0.261, 0.022, 0.023), ink, 0.006, (0.889, 0, 0))
    tube(
        [
            (-0.067, 0.227, 0.116),
            (-0.079, 0.281, 0.127),
            (-0.071, 0.324, 0.188),
            (0.071, 0.324, 0.188),
            (0.079, 0.281, 0.127),
            (0.067, 0.227, 0.116),
        ],
        0.019,
        gun,
    )
    box((0, 0.323, 0.189), (0.127, 0.044, 0.041), rubber)
    socket("Tie", (0, 0.314, 0.189))
    socket("Contact", (0, 0.059, 0.149))
    edit(
        "Profiled a stepped rubber tread against the tyre, inset steel cheeks into the wedge and bent a rear grab loop over the nonslip heel"
    )


def clamp():
    for t in sides:
        box((-0.132, 0.053 * t, 0.242), (0.036, 0.021, 0.397), pine)
    # Leave the guide open above the screw.
    poly(
        [
            (-0.176, 0),
            (0.098, 0),
            (0.111, 0.032),
            (0.108, 0.066),
            (-0.064, 0.068),
            (-0.094, 0.114),
            (-0.094, 0.338),
            (-0.059, 0.388),
            (0.012, 0.388),
            (0.012, 0.473),
            (-0.157, 0.473),
            (-0.176, 0.419),
        ],
        0,
        0.092,
        teal,
        F,
    )
    lathe(
        (0.067, 0, 0.427),
        [
            (0.024, -0.051),
            (0.067, -0.051),
            (0.072, -0.032),
            (0.066, 0.051),
            (0.024, 0.051),
        ],
        gun,
        14,
        Z,
        False,
        True,
    )
    box((0.049, 0, 0.074), (0.13, 0.112, 0.023), rubber, 0.005)
    with part("Screw", (0.067, 0, 0.141)):
        cyl((0.067, 0, 0.371), 0.015, 0.419, steel, n=12)
        for j in range(18):
            ring((0.067, 0, 0.217 + j * 0.019), 0.016, 0.003, gun, Z, 10, 4)
        disk((0.067, 0, 0.147), 0.071, 0.039, gun, Z, n=16)
        disk((0.067, 0, 0.122), 0.063, 0.016, tire, Z, n=14)
        cyl((0.067, 0, 0.587), 0.036, 0.075, brass, n=10)
        cyl((0.067, 0, 0.594), 0.014, 0.297, steel, X, n=10)
        for s in sides:
            ell((0.067 + 0.142 * s, 0, 0.594), 0.023, gun, n=8)
        socket("Grip", (0.067, 0, 0.114))
    motion("Screw", "y", [-0.027, 0.186], "slide")
    socket("Tie", (0.067, 0, 0.086))
    note(clearance=["Screw"])
    edit(
        "Hollowed the threaded guide and separated the travelling pad, T-handle and long screw from the cast C-shaped foot"
    )


def hold(i):
    [
        ratchet,
        recoil,
        hook_chain,
        elastic_pair,
        clevis,
        tie_ring,
        binder,
        rope_coil,
        cam_buckle,
        cargo_mesh,
        chock,
        clamp,
    ][i]()
