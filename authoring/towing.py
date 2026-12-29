"""Trailer shop. Match drawbar cups to the Bluebell and kingpins to the tractor."""

from decks import *
from motors import tail_light
from haulage import safety_patch

BALL = 0.392
SADDLE = 1.263347


def roadwheel(r, width, c, double=False, classic=False):
    # A small pressed disc. Keep the back of the running gear hollow.
    with at(scale=(width, r, r)):
        lathe(
            O,
            [
                (0.535, -0.399),
                (0.712, -0.494),
                (0.901, -0.452),
                (0.987, -0.349),
                (1, -0.284),
                (1, 0.284),
                (0.987, 0.349),
                (0.901, 0.452),
                (0.711, 0.494),
                (0.535, 0.399),
            ],
            rubber,
            20,
            X,
            False,
            True,
        )
        if double:
            with at((-1.087, 0, 0)):
                lathe(
                    O,
                    [
                        (0.548, -0.412),
                        (0.819, -0.493),
                        (1, -0.309),
                        (1, 0.309),
                        (0.819, 0.493),
                        (0.548, 0.412),
                    ],
                    tire,
                    16,
                    X,
                    False,
                    True,
                )
                cyl(O, 0.551, 0.897, gun, X, 0, 12)
            cyl((-0.546, 0, 0), 0.42, 0.476, iron, X, 0, 12)
        if classic:
            ring((0.476, 0, 0), 0.746, 0.064, ivory, X, 20, 6)
        lathe(
            O,
            [
                (0.484, -0.455),
                (0.579, -0.403),
                (0.576, 0.434),
                (0.538, 0.486),
                (0.486, 0.467),
                (0.426, 0.311),
                (0.303, 0.329),
                (0.224, 0.471),
            ],
            c,
            20,
            X,
        )
        cyl((0.439, 0, 0), 0.217, 0.207, gun, X, 0.02, 12)
        cyl((0.557, 0, 0), 0.134, 0.091, chrome if classic else brass, X, 0, 8)
        for j in range(6):
            with at(rot=(j * T / 6, 0, 0)):
                cyl((0.386, 0, 0.366), 0.081, 0.069, iron, X, 0, 7)
                if not double:
                    cyl((0.474, 0, 0.227), 0.041, 0.124, steel, X, 0, 6)


def axle(row_id, y, r, x, width, c, running, double=False, classic=False):
    inner = x - width * (1.591 if double else 0.503)
    cyl((0, y, r), r * 0.196, 2 * inner - 0.029, iron, X, 0.009, 12)
    for s in sides:
        label = ("R" if s > 0 else "L") + str(row_id + 1)
        p = (s * x, y, r)
        name = "Wheel_" + label
        socket("Axle_" + label, p)
        with part(name, p), at(p, scale=(s, 1, 1)):
            roadwheel(r, width, c, double, classic)
        motion(name, "x")
        running.append(name)
        cyl((s * (inner - 0.047), y, r), r * 0.401, 0.086, gun, X, n=12, b=0.009)
        # Two nested spring leaves and a pair of shackles.
        u = s * (inner - 0.148)
        for t in sides:
            for j in range(2):
                top = r + 0.019 * j
                beam(
                    (u, y, top),
                    (u, y + t * r * (0.863 - 0.14 * j), top + r * 0.247),
                    (0.066, 0.023),
                    gun if j else iron,
                    0.004,
                )
            box((u, y + t * r * 0.863, r * 1.371), (0.078, 0.093, r * 0.428), iron)
            bolt((u + s * 0.047, y + t * r * 0.863, r * 1.289), 0.021, X, steel)


def trailer_lamps(w, n, h):
    for s in sides:
        x = s * (w * 0.5 - 0.178)
        with at((x, n + 0.009, h), (0, 0, pi)):
            box(O, (0.326, 0.119, 0.157), iron, 0.026)
            for j, c in enumerate(("Lef4630", "Le74736", "Lef9b1e")):
                flat_panel(
                    ((j - 1) * 0.093, -0.063, 0), 0.083, 0.101, 0.031, 0.023, c, F, 3
                )
            for t in sides:
                bolt((t * 0.148, -0.059, 0), 0.009, F, steel)
    with at((0, n + 0.024, h), (0, 0, pi)):
        box(O, (0.394, 0.089, 0.149), iron, 0.014)
        flat_panel((0, -0.043, 0), 0.364, 0.119, 0.018, 0.018, cream, F, n=3)
        digits((0, -0.054, 0), f"{source.model.seed:04}", 0.079, ink)


def lowboy():
    # Parked on the road. The kingpin is at road height on the prime mover.
    ypin = -7.688
    length = 10.054
    body = 2.851
    wing = 1.858
    top = 1.133
    n = length * 0.5
    p = (0, ypin, SADDLE)
    socket("Tow", p)
    socket("Kingpin", p)
    note(
        tow_class="FifthWheel",
        tow_with=[13],
        ground=0,
        standard_width=2.785,
        extensions=["Wing_L", "Wing_R"],
    )
    # The bearing surface rests on the skid pads. Keep a small running tolerance.
    cyl((0, ypin, SADDLE + 0.059), 0.587, 0.089, gun, n=24)
    cyl((0, ypin, SADDLE - 0.019), 0.071, 0.121, steel, n=16)
    cyl((0, ypin, SADDLE - 0.093), 0.082, 0.039, iron, n=16)
    # A tapered gooseneck clears the tractor tyres even in a tight turn.
    with at(rot=SIDE):
        outline = [
            (ypin - 0.34, SADDLE + 0.091),
            (ypin + 1.798, SADDLE + 0.091),
            (-5.316, 0.974),
            (-4.79, 0.97),
            (-4.79, 1.127),
            (-5.27, 1.169),
            (ypin + 1.821, 1.595),
            (ypin - 0.302, 1.583),
            (ypin - 0.47, 1.473),
        ]
        for s in sides:
            poly(outline, s * 0.406, 0.204, navy)
    for y in row(5, 0.46):
        box((0, ypin + 0.688 + y, 1.442), (1.166, 0.13, 0.154), gun)
    flat_panel((0, ypin + 0.677, 1.59), 1.262, 2.251, 0.076, 0.184, navy, Z)
    for x in row(5, 0.193):
        box((x, ypin + 0.753, 1.631), (0.114, 1.713, 0.022), gun)
    for s in sides:
        with at((s * 0.393, ypin - 0.451, 1.494)):
            socket("Air_" + ("L" if s < 0 else "R"))
            disk(O, 0.083, 0.121, cherry if s < 0 else blue)
            disk((0, -0.081, 0), 0.056, 0.056, brass)
        x = s * 0.648
        box((x, 0, 0.849), (0.198, length, 0.33), iron, 0.019)
        box((x, 0, 0.674), (0.266, length, 0.067), navy, 0.008)
        # Retractable landing legs behind the neck.
        y = -4.27
        box((x, y, 0.673), (0.277, 0.277, 0.654), gun)
        with part("Jack_" + ("R" if s > 0 else "L"), (x, y, 0.41)):
            box((x, y, 0.365), (0.221, 0.233, 0.361), steel)
            box((x, y, 0.192), (0.384, 0.416, 0.061), iron)
        motion("Jack_" + ("R" if s > 0 else "L"), "y", [-0.161, 0], "slide")
        beam((x, y, 0.502), (x, -3.761, 0.933), (0.08, 0.083), iron)
    running = []
    for j, y in enumerate([1.422, 2.381, 3.34, 4.299]):
        axle(j, y, 0.406, 1.244, 0.247, steel, running, double=True)
    for y in row(13, (length - 0.18) / 12):
        box((0, y, 0.936), (body, 0.143, 0.182), gun, 0.016)
    for s in sides:
        x = s * (body * 0.5 - 0.052)
        box((x, 0, 0.96), (0.105, length, 0.273), navy)
        for y in row(10, 1.027):
            box(
                (x + s * 0.058, y, 0.961),
                (0.033, 0.623, 0.089),
                cream if y > 0 else gold,
            )
    box((0, 0, 1.034), (body - 0.079, length, 0.081), gun, 0.012)
    floorboards(body - 0.135, length - 0.062, top, 13, "b67840", 0.096)
    for y in row(6, 1.799):
        box((0, y, top - 0.015), (body, 0.08, 0.031), steel, 0.006)
    for s in sides:
        # Unbolt the wing and its telescopic support beams together.
        key = "Wing_" + ("L" if s < 0 else "R")
        with part(key, (s * body * 0.5, 0, 0.921)):
            u = s * (body * 0.5 + wing * 0.5)
            with at((u, 0, 0)):
                box((0, 0, 1.034), (wing - 0.019, length, 0.077), gun)
                floorboards(wing - 0.103, length - 0.062, top, 8, "cf8d54", 0.096)
                for y in row(6, 1.799):
                    box((0, y, top - 0.015), (wing, 0.08, 0.031), steel, 0.006)
                for y in row(13, (length - 0.18) / 12):
                    box(
                        (-s * 0.133, y, 0.931), (wing + 0.239, 0.127, 0.168), gun, 0.018
                    )
                    if y < 0.67:
                        beam(
                            (-s * (wing * 0.5 - 0.086), y, 0.642),
                            (s * (wing * 0.5 - 0.264), y, 0.921),
                            (0.089, 0.115),
                            navy,
                        )
                        box(
                            (-s * (wing * 0.5 - 0.086), y, 0.781),
                            (0.122, 0.128, 0.357),
                            gun,
                        )
                for k in sides:
                    box(
                        (k * (wing * 0.5 - 0.034), 0, 0.94), (0.071, length, 0.22), navy
                    )
            outer = body * 0.5 + wing
            for j, y in enumerate(row(13, (length - 0.356) / 12)):
                box(
                    (s * outer, y, 0.968),
                    (0.019, 0.401, 0.069),
                    orange if j % 2 else ivory,
                )
                tie_loop(s, y, outer, 0.868, steel, "Lash_" + key[-1] + str(j + 1))
            for t in sides:
                y = t * (n - 0.124)
                # End boards, diagonal stripes and marker flags.
                with at((s * (outer - 0.56), t * n, 0.952), (0, 0, pi if t > 0 else 0)):
                    safety_patch(O, 1.096, 0.211, gold, ink, 7)
                box((s * (outer - 0.002), y, 1.027), (0.098, 0.221, 0.269), iron)
                cyl((s * (outer - 0.032), y, 1.388), 0.019, 0.621, steel, n=8)
                with at((s * (outer - 0.032), y, 1.68), (0, 0, 0.294 * s)):
                    poly(
                        [(0, 0), (0.315 * s, -0.071), (0.314 * s, -0.28), (0, -0.234)],
                        0,
                        0.024,
                        red,
                        F,
                    )
                for v in (-0.076, 0.076):
                    flat_panel(
                        (s * (outer + 0.022), y + v, 1.062),
                        0.078,
                        0.041,
                        0.031,
                        0.017,
                        "Lffb437",
                        X,
                    )
        focus(
            key,
            "Remove as a unit for narrow loads. Recheck the load footprint when using just the centre deck.",
        )
    box((0, n, 0.812), (body + 0.063, 0.171, 0.377), navy)
    trailer_lamps(body, n + 0.084, 0.835)
    for s in sides:
        with at((s * 0.683, n + 0.094, 0.766), (0, 0, pi)):
            safety_patch(O, 0.721, 0.113, cream, red, 5)
        box((s * 0.908, n - 0.229, 0.528), (0.781, 0.079, 0.717), rubber)
    # Centerline on top of the end fasteners. Keep the four flag mounts
    # outside the working width even at the extreme corners of the rack.
    pad(6.382, 9.921, top + 0.00155)
    note(clearance=running, wheel_radius=0.406)
    edit(
        "Built an articulated 10 m transporter on four twin-wheel axles with gooseneck, kingpin, landing legs, 26 lashing eyes, corner flags and two detachable supported side decks for the farmhouse move. Set the load plane at the nail heads and narrowed the four flag mounts clear of the rated bed"
    )


def ball_cup(n, c):
    p = (0, -n - 1.244, BALL)
    socket("Tow", p)
    note(tow_class="Hitch", tow_with=[1])
    with at(p):
        # Downward opening cup around the pickup's 54 mm tow ball.
        lathe(
            (0, 0.001, 0),
            [
                (0.057, -0.003),
                (0.059, -0.005),
                (0.06, 0.019),
                (0.054, 0.047),
                (0.033, 0.071),
                (0.004, 0.078),
                (0.003, 0.068),
                (0.026, 0.061),
                (0.047, 0.041),
                (0.056, 0.021),
            ],
            steel,
            18,
            Z,
            False,
            True,
        )
        box((0, 0.185, 0.061), (0.107, 0.245, 0.071), steel, 0.018)
        box((0, 0.116, 0.108), (0.084, 0.094, 0.067), gun, 0.014)
        cyl((0, 0.139, 0.129), 0.019, 0.104, chrome, X, n=10)
        beam((0, 0.117, 0.132), (0, 0.263, 0.165), (0.052, 0.032), c, 0.011)
        box((0, 0.25, 0.161), (0.07, 0.081, 0.041), rubber)
        box((0, 0.352, 0.057), (0.159, 0.199, 0.102), gun, 0.016)
        for t in sides:
            # Cable and clipped emergency link.
            tube(
                [
                    (t * 0.041, 0.183, 0.069),
                    (t * 0.094, 0.243, -0.024),
                    (t * 0.125, 0.359, -0.089),
                    (t * 0.144, 0.466, -0.038),
                    (t * 0.151, 0.553, 0.051),
                ],
                0.011,
                rubber,
                n=6,
            )
            ring((t * 0.147, 0.558, 0.062), 0.043, 0.01, steel, Y, 12, 6)
        for y in (0.232, 0.331):
            bolt((0, y, 0.111), 0.017, Z, iron)


def fender(x, y, r, c, s):
    with at((s * x, y, r), SIDE):
        a0 = 0.091
        b0 = pi - 0.091
        arc0 = lambda d, t: (d * cos(t), d * sin(t))
        pts = [arc0(r + 0.078, a0 + (b0 - a0) * j / 16) for j in range(17)]
        pts += [arc0(r + 0.033, b0 - (b0 - a0) * j / 16) for j in range(17)]
        poly(pts, 0, 0.284, c)
        tube([(u, v, s * 0.144) for u, v in pts[:17]], 0.011, steel, n=6)
        for t in sides:
            u = t * (r + 0.052)
            box((u, 0.047, 0), (0.069, 0.063, 0.293), gun)
            bolt((u, 0.048, s * 0.15), 0.019, Z, steel)
        box((r + 0.067, -0.064, 0), (0.034, 0.214, 0.238), rubber, 0.011)
        box((r + 0.09, 0.01, 0), (0.026, 0.044, 0.149), "Lef5436")


def dolly(i, w, l, c):
    n, m = l * 0.5, w * 0.5
    ball_cup(n, c)
    note(ground=0)
    end = 0.881 if i == 2 else n
    for s in sides:
        beam(
            (s * 0.032, -n - 0.931, 0.444),
            (s * m * 0.797, -n + 0.184, 0.471),
            (0.106, 0.115),
            gun,
            0.014,
        )
        box((s * (m - 0.069), (end - n) * 0.5, 0.484), (0.105, end + n, 0.161), gun)
        for u in (-0.527, 0.456):
            y = u * (end if u > 0 else n)
            box((s * (m - 0.013), y, 0.504), (0.051, 0.472, 0.079), iron)
            box((s * (m + 0.017), y, 0.5), (0.02, 0.307, 0.049), gold)
    for y in row(5, (end + n - 0.109) / 4):
        box((0, y + (end - n) * 0.5, 0.49), (w, 0.104, 0.142), iron)
    box((0, -n - 0.178, 0.472), (w * 0.97, 0.104, 0.122), gun)
    if i == 13:
        for s in sides:
            x = s * 0.607
            with at((x, 0, 0), SIDE):
                # Bent ash runner and blue laminated tip.
                profile = [
                    (-1.689, 0.395),
                    (-1.641, 0.23),
                    (-1.482, 0.053),
                    (-1.216, 0),
                    (1.257, 0),
                    (1.312, 0.026),
                    (1.298, 0.094),
                    (-1.198, 0.093),
                    (-1.431, 0.123),
                    (-1.569, 0.255),
                    (-1.611, 0.42),
                ]
                poly(profile, 0, 0.224, board(wood))
                tube([(u, v, 0.093 * s) for u, v in profile[:6]], 0.011, steel, n=6)
                beam((-1.645, 0.36, 0), (-1.602, 0.255, 0), (0.041, 0.255), blue, 0.009)
                for j, u in enumerate((-0.879, 0.805)):
                    beam((u, 0.086, 0), (u - 0.261, 0.448, 0), 0.069, gun)
                    beam((u, 0.086, 0), (u + 0.173, 0.448, 0), 0.069, gun)
                    cyl((u, 0.136, 0), 0.057, 0.267, steel, n=10)
                    for v in (-0.139, 0.139):
                        bolt((u, 0.136, v), 0.022, Z, iron)
                socket("Runner_" + str(s + 1))
        return []
    running = []
    tandem = i in (2, 4, 6, 7, 9, 10, 12)
    rows = [-0.243, 0.625] if tandem else [l * 0.121]
    for j, y in enumerate(rows):
        r = 0.296 if i != 0 else 0.259
        x = m + 0.154
        axle(j, y, r, x, 0.209, ivory if i != 7 else gun, running, classic=i in (3, 11))
        for s in sides:
            fender(x, y, r, c, s)
            box((s * (m - 0.005), y, r * 2 + 0.056), (0.193, 0.099, 0.057), gun)
            # The leaf shackle misses the crossrail when placed at the axle center.
            for t in sides:
                box(
                    (s * (m - 0.116), y + t * r * 0.863, 0.424),
                    (0.149, 0.105, 0.142),
                    gun,
                )
    # Kick stand winds down to the road. Keep its top guide out of the bed.
    key = "Stand"
    p = (0.197, -n - 0.611, 0.398)
    with at(p):
        box((-0.043, 0.047, 0.047), (0.151, 0.136, 0.085), iron)
        cyl((0, 0, 0.094), 0.043, 0.391, gun, n=12)
        with part(key):
            cyl((0, 0, -0.084), 0.029, 0.289, steel, n=10)
            box((0, 0, -0.242), (0.146, 0.168, 0.028), iron)
        tube(
            [(0, 0, 0.289), (0, 0, 0.334), (0.09, 0, 0.334), (0.09, 0, 0.396)],
            0.014,
            chrome,
            n=7,
        )
        cyl((0.09, 0, 0.399), 0.021, 0.081, c, n=9)
    motion(key, "y", [-0.142, 0], "slide")
    note(wheel_radius=r)
    return running


def garden_cart(w, l):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.634, 7, "d09456", 0.079)
    for s in sides:
        for j, tint in enumerate(("477955", "759453")):
            z = 0.731 + j * 0.167
            box((s * (m - 0.033), 0, z), (0.059, l, 0.161), board(tint), 0.014)
            if s < 0:
                box((0, -n + 0.021, z), (w - 0.114, 0.069, 0.161), board(tint), 0.013)
        for y in row(3, n - 0.048):
            x = s * (m - 0.023)
            box((x, y, 0.773), (0.099, 0.066, 0.481), gun, 0.011)
            box((x, y, 1.011), (0.105, 0.083, 0.031), steel)
            for z in (0.611, 0.749, 0.935):
                bolt((x + s * 0.054, y, z), 0.016, X, brass)
        box((s * (m - 0.038), 0, 0.984), (0.094, l, 0.041), pine)
        box((s * (m - 0.117), n - 0.033, 0.871), (0.132, 0.101, 0.142), iron)
        tie_loop(s, -0.432, m, 0.945, brass, "Front_" + str(s + 1))
    p = (0, n + 0.067, 0.663)
    with part("Gate", p):
        for j, z in enumerate((0.755, 0.921)):
            box((0, n + 0.097, z), (w - 0.125, 0.077, 0.161), board("659056"), 0.013)
        for s in sides:
            x = s * (m - 0.263)
            box((x, n + 0.141, 0.819), (0.059, 0.035, 0.346), pine)
            cyl((x, n + 0.067, 0.663), 0.033, 0.181, steel, X, n=12)
            for z in (0.766, 0.933):
                bolt((x, n + 0.169, z), 0.016, Y, steel)
        tube(
            [
                (-0.126, n + 0.144, 0.871),
                (-0.126, n + 0.207, 0.871),
                (0.126, n + 0.207, 0.871),
                (0.126, n + 0.144, 0.871),
            ],
            0.016,
            brass,
            n=8,
        )
    motion("Gate", "x", [-90, 0])
    pad(w - 0.253, l - 0.163, 0.634)
    edit(
        "Built a loaded-side garden trailer with green tongue-and-groove boards, a folding gate with brass grab handle, front tie rings and a winding stand"
    )
    return ["Gate"]


def towable(i):
    if i == 8:
        return lowboy()
    w = [
        1.358,
        1.797,
        1.901,
        1.94,
        1.833,
        1.774,
        1.965,
        1.982,
        2.17,
        1.961,
        2.091,
        1.812,
        1.945,
        1.473,
    ][i]
    l = [
        1.329,
        2.376,
        3.45,
        3.395,
        2.953,
        3.582,
        2.14,
        3.734,
        4.58,
        2.763,
        2.969,
        2.081,
        2.366,
        2.592,
    ][i]
    c = [
        "5f9254",
        "de7632",
        cherry,
        ivory,
        blue,
        "52888c",
        red,
        steel,
        navy,
        sky,
        gold,
        mint,
        gun,
        lilac,
    ][i]
    wheels = dolly(i, w, l, c)
    if i not in (2, 10):
        trailer_lamps(w, l * 0.5, 0.492)
    if i == 0:
        other = garden_cart(w, l)
    else:
        other = trailer_body(i, w, l, c)
    if wheels or other:
        note(clearance=wheels + other)


def barn_doors(w, l, z, h, c, style=steel):
    m, n = w / 2, l / 2
    keys = []
    for t in sides:
        key = "Door_" + ("L" if t < 0 else "R")
        x = t * (m - 0.035)
        for u in (0.18, h - 0.17):
            box((x, n + 0.009, z + u), (0.139, 0.119, 0.051), iron)
            cyl((x, n + 0.092, z + u), 0.043, 0.049, gun, n=10)
        with part(key, (x, n + 0.111, z)):
            y = n + 0.151
            flat_panel(
                (t * (m - 0.048) * 0.5, y, z + h * 0.5),
                m - 0.069,
                h - 0.043,
                0.051,
                0.035,
                style,
                Y,
            )
            gasket(
                (t * (m - 0.048) * 0.5, y + 0.041, z + h * 0.5),
                m - 0.157,
                h - 0.149,
                0.038,
                0.017,
                iron,
                Y,
                n=3,
                k=6,
            )
            for u in (0.264, h - 0.256):
                box(
                    (t * (m - 0.141), n + 0.192, z + u),
                    (0.296, 0.065, 0.071),
                    steel,
                    0.017,
                )
                cyl((x, n + 0.111, z + u), 0.056, 0.089, gun, n=10)
            p = t * 0.157
            cyl((p, n + 0.238, z + h * 0.5), 0.021, h - 0.164, gun, n=9)
            for u in (0.126, h - 0.119, h * 0.42):
                box((p, n + 0.214, z + u), (0.084, 0.096, 0.074), gun)
            beam(
                (p, n + 0.25, z + h * 0.432),
                (t * 0.369, n + 0.271, z + h * 0.419),
                (0.069, 0.042),
                c,
                0.016,
            )
            socket("Handle_" + key, (t * 0.31, n + 0.291, z + h * 0.421))
        motion(key, "y", [-112, 0] if t > 0 else [0, 112])
        keys.append(key)
    return keys


def box_trailer(w, l, c, reefer):
    from coachwork import sunburst
    from haulage import snowflake

    m, n = w / 2, l / 2
    z = 0.658
    h = 1.891 if reefer else 1.596
    box((0, 0, 0.601), (w, l, 0.093), gun)
    box((0, 0, 0.647), (w - 0.088, l - 0.038, 0.022), steel if reefer else board(oak))
    for s in sides:
        x = s * (m - 0.059)
        box(
            (x, 0, z + h / 2 - 0.019),
            (0.113, l, h + 0.042),
            white if reefer else c,
            0.034,
        )
        for y in (-n + 0.047, n - 0.052):
            box((x, y, z + h / 2 - 0.035), (0.154, 0.104, h + 0.084), steel)
        box((s * m, 0, z + 0.367), (0.041, l - 0.155, 0.191), blue if reefer else ivory)
        box(
            (s * m, 0, z + 0.227), (0.033, l - 0.156, 0.036), teal if reefer else cherry
        )
        for height in (0.098, h - 0.115):
            box((x, 0, z + height), (0.151, l - 0.025, 0.049), gun)
            studs(
                (s * (m + 0.027), -n + 0.149, z + height),
                (s * (m + 0.027), n - 0.149, z + height),
                8,
                0.012,
                X,
                chrome,
            )
        for y in row(5, (l - 0.304) / 4):
            box((s * (m - 0.123), y, z + h * 0.431), (0.035, 0.045, h * 0.817), steel)
        with at(
            (s * (m + 0.014), -0.134, z + h * 0.641),
            SIDE @ mat((0, pi if s < 0 else 0, 0)),
        ):
            if reefer:
                cyl(O, 0.394, 0.049, teal, n=24)
                ring((0, 0, 0.021), 0.354, 0.018, sky, n=24, k=6)
                snowflake((0, 0, 0.035), 0.285, white)
            else:
                # Signwritten sun and two cast speed lines.
                for j in range(2):
                    flat_panel(
                        (-0.316, 0.099 - j * 0.191, 0.011),
                        1.118 - 0.173 * j,
                        0.071,
                        0.016,
                        0.033,
                        ivory,
                        Z,
                    )
                cyl(O, 0.391, 0.055, cherry, n=24)
                ring((0, 0, 0.024), 0.365, 0.018, cream, n=24, k=6)
                sunburst((0, 0, 0.036), 0.304, Z, ivory)
    flat_panel(
        (0, 0, z + h),
        w + 0.107,
        l + 0.092,
        0.136,
        0.123,
        ivory if not reefer else sky,
        Z,
    )
    box((0, -n + 0.037, z + h / 2), (w - 0.142, 0.096, h), white if reefer else c)
    for v in row(5, (w - 0.286) / 4):
        box(
            (v, -n - 0.024, z + h * 0.503),
            (0.059, 0.066, h - 0.161),
            steel if not reefer else sky,
        )
    keys = barn_doors(w, l, z, h - 0.049, c, white if not reefer else ice)
    if reefer:
        box((0, -n - 0.207, z + 1.403), (1.472, 0.476, 0.711), white, 0.104, k=2)
        flat_panel((0, -n - 0.438, z + 1.421), 1.333, 0.533, 0.079, 0.141, navy)
        for s in sides:
            x = s * 0.322
            p = (x, -n - 0.496, z + 1.433)
            disk(p, 0.205, 0.032, ink)
            name = "Fan_" + ("L" if s < 0 else "R")
            with part(name, (x, -n - 0.533, z + 1.433)):
                with at((x, -n - 0.533, z + 1.433)):
                    for j in range(5):
                        with at(rot=(0, j * T / 5, 0)):
                            ell(
                                (0.016, 0, 0.107),
                                (0.049, 0.014, 0.078),
                                steel,
                                (0, 0.411, 0.074),
                                n=9,
                                m=5,
                            )
                    disk(O, 0.049, 0.031, sky)
            motion(name, "z")
            keys.append(name)
            ring((x, -n - 0.559, z + 1.433), 0.223, 0.023, steel, Y, n=20, k=6)
            for j, u in enumerate(row(5, 0.077)):
                d = sqrt(0.227**2 - u * u)
                stick(
                    (x - d, -n - 0.565, z + 1.433 + u),
                    (x + d, -n - 0.565, z + 1.433 + u),
                    0.009,
                    gun,
                    n=6,
                )
            tube(
                [
                    (x, -n - 0.264, z + 1.171),
                    (x, -n - 0.197, z + 0.862),
                    (x, -n - 0.113, z + 0.831),
                    (x, -n + 0.015, z + 0.823),
                ],
                0.026,
                gun,
                n=7,
            )
        box((0.56, -n - 0.069, z + 0.55), (0.251, 0.169, 0.236), iron)
        digits((0.56, -n - 0.158, z + 0.571), "-6", 0.078, "L87f1ef")
    pad(w - 0.322, l - 0.245, z, 0.038, h - 0.161)
    edit(
        "Cut a real insulated bay with twin rear locking bars, two moving condenser fans, refrigerant returns and a cold-store temperature display"
        if reefer
        else "Cut out the filled box, hung two opening doors on the rear posts and fitted a wood floor, inside stringers and signwritten sun roundels"
    )
    return keys


def horse_trailer(w, l, c):
    m, n = w * 0.5, l * 0.5
    z = 0.664
    h = 2.201
    box((0, 0, 0.596), (w, l, 0.092), gun)
    box((0, 0, 0.642), (w - 0.061, l - 0.023, 0.044), rubber)
    for s in sides:
        x = s * (m - 0.068)
        box((x, 0.05, z + 0.678), (0.133, l - 0.117, 1.462), navy)
        box((x, 0.05, z + 1.737), (0.146, l - 0.094, 0.761), c)
        box((x, 0.05, z + 1.353), (0.163, l - 0.135, 0.096), cream)
        for y in row(4, (l - 0.744) / 3):
            with at((s * (m + 0.014), y + 0.037, z + 1.713), SIDE):
                flat_panel(O, 0.448, 0.352, 0.049, 0.089, ivory, Z)
                flat_panel((0, 0, s * 0.023), 0.372, 0.279, 0.051, 0.069, pane, Z)
                for u in (-0.057, 0.049):
                    box((0, u, s * 0.061), (0.389, 0.024, 0.021), chrome)
        for y in (-n + 0.162, n - 0.058):
            box((x, y, z + 1.038), (0.183, 0.123, 2.167), steel)
            for u in (0.091, 0.956, 1.368, 1.985):
                bolt((s * (m + 0.029), y, z + u), 0.022, X, iron)
        for h0 in (0.07, 0.144, 0.22):
            box((s * (m + 0.003), 0.047, z + h0), (0.041, l - 0.192, 0.031), steel)
        with at((s * m, -0.367, z + 0.892), SIDE):
            arc(O, 0.265, 0.049, cream, 0.687 * pi, 2.313 * pi, Z, 16, 7)
            for j in range(7):
                a = 0.799 * pi + 1.442 * pi * j / 6
                bolt((0.264 * cos(a), 0.264 * sin(a), 0.052 * s), 0.018, Z, brass)
        box((s * (m - 0.131), 0.096, z + 0.758), (0.149, l - 0.353, 0.641), tire, 0.053)
    press(
        (0, -n + 0.096, z),
        [
            (0, w - 0.016, 0.436, 0.167),
            (1.446, w - 0.013, 0.436, 0.173),
            (2.1, w - 0.041, 0.39, 0.174, 0.048),
        ],
        navy,
    )
    press(
        (0, 0, z + 2.021),
        [
            (0, w + 0.012, l + 0.119, 0.163),
            (0.084, w + 0.078, l + 0.157, 0.194),
            (0.251, w - 0.121, l - 0.124, 0.274),
            (0.337, w - 0.376, l - 0.352, 0.311),
        ],
        "f4deaf",
    )
    for x in (-0.417, 0.417):
        box((x, -n - 0.179, z + 0.511), (0.691, 0.427, 0.677), board(wood), 0.073)
        box((x, -n - 0.189, z + 0.827), (0.719, 0.448, 0.126), board(oak))
        for t in sides:
            box((x + t * 0.211, -n - 0.409, z + 0.537), (0.044, 0.046, 0.627), gun)
        box((x, -n - 0.456, z + 0.761), (0.111, 0.063, 0.134), brass)
    y = n + 0.118
    p = (0, y, z)
    length = 2.002
    with part("Ramp", p):
        box((0, y, z + length * 0.5), (w - 0.107, 0.11, length), c)
        for u in row(11, 0.174):
            box((0, y - 0.064, z + length * 0.5 + u), (w - 0.267, 0.037, 0.051), rubber)
        for s in sides:
            x = s * (m - 0.129)
            box((x, y + 0.063, z + length * 0.5), (0.086, 0.051, length), steel)
            disk((x, y, z), 0.076, 0.228, gun, X, n=12)
            catches(s, m - 0.072, y, z + 1.789)
        for s in sides:
            with at((s * 0.497, y + 0.064, z + 0.298), (0, 0, pi)):
                poly(
                    [(-0.107, 0.057), (0.107, 0.057), (0, -0.123)],
                    0.003,
                    0.029,
                    cream,
                    F,
                )
                poly(
                    [(-0.079, 0.037), (0.079, 0.037), (0, -0.092)],
                    0.023,
                    0.016,
                    "Ldb442b",
                    F,
                )
        flat_panel((0, y + 0.063, z + 1.244), 1.475, 0.161, 0.022, 0.036, cream, Y)
        tube(
            [
                (-0.156, y + 0.083, z + 1.244),
                (-0.139, y + 0.142, z + 1.244),
                (0.139, y + 0.142, z + 1.244),
                (0.156, y + 0.083, z + 1.244),
            ],
            0.022,
            iron,
            n=8,
        )
        socket("RampToe", (0, y + 0.065, z + length))
    motion("Ramp", "x", [-106.5, 0])
    pad(w - 0.456, l - 0.523, z, 0.104, 1.953)
    edit(
        "Hollow horse float with padded kick panels, barred vents, leather tack trunks, gilt horseshoes and a full-height rear panel that doubles as a ribbed entry ramp"
    )
    return ["Ramp"]


def trailer_body(i, w, l, c):
    if i == 1 or i == 9:
        return box_trailer(w, l, c, i == 9)
    if i == 4:
        return horse_trailer(w, l, c)
    return specials(i, w, l, c)


def tilting(w, l, c):
    n, m = l * 0.5, w * 0.5
    y = 0.719
    z = 0.669
    for s in sides:
        x = s * 0.656
        box((x, y, 0.497), (0.311, 0.201, 0.199), iron)
        for u in (-0.143, 0.143):
            cyl((x + u, y, z), 0.065, 0.067, steel, X, n=12)
        box((s * 0.763, -n + 0.176, 0.614), (0.11, 0.117, 0.264), gun)
        bolt((s * 0.825, -n + 0.176, 0.598), 0.027, X, brass)
    with part("Tilt", (0, y, z)):
        box((0, 0, 0.807), (w, l, 0.116), c)
        floorboards(w - 0.138, l - 0.076, 0.923, 10, "926847", 0.066)
        for s in sides:
            x = s * 0.656
            cyl((x, y, z), 0.061, 0.183, gun, X, n=12)
            box((x, y, 0.741), (0.163, 0.126, 0.131), iron)
            box((s * (m - 0.034), 0, 0.868), (0.064, l, 0.163), gun)
            for j, v in enumerate(row(4, (l - 0.306) / 3)):
                tie_loop(s, v, m, 0.836, steel, "Loop_" + str(s + 1) + str(j))
            box((x, -n + 0.148, 0.971), (0.454, 0.158, 0.127), gold)
            for u in (-0.207, 0.207):
                box((x + u, n + 0.482, 0.866), (0.049, 1.074, 0.114), steel)
            for j, u in enumerate(row(8, 0.131)):
                box((x, n + 0.516 + u, 0.886), (0.414, 0.072, 0.072), iron)
            box((x, n + 0.998, 0.852), (0.469, 0.09, 0.094), gold)
            socket("Toe_" + ("L" if s < 0 else "R"), (x, n + 1.04, 0.804))
        box((0, -n + 0.033, 0.981), (w, 0.109, 0.226), c)
        trailer_lamps(w, n, 0.835)
        pad(w - 0.173, l - 0.347, 0.923, 0.123)
        socket("Latch", (0, -n, 0.878))
    motion("Tilt", "x", [-22.8, 0])
    edit(
        "Moved the pivot above the tandem carriage and shortened the fixed rails. The wood deck and two open runways tilt as a single carrier"
    )
    return ["Tilt"]


def tipper(w, l):
    m, n = w * 0.5, l * 0.5
    # Same hydraulic fitting as the slide-in skip on the workshop rails.
    with at((0, 0, 0.557)):
        rails(w, l, style=navy, eye=False)
        tip_tray(w, l)
    for s in sides:
        x = s * 0.407
        box((x, -n - 0.159, 0.693), (0.481, 0.311, 0.339), navy)
        box((x, -n - 0.33, 0.693), (0.403, 0.047, 0.27), gun)
        with at((x, -n - 0.363, 0.714)):
            cyl(O, 0.059, 0.043, gold, Y, n=10)
            box((0, -0.032, 0), (0.079, 0.038, 0.026), ink, 0.007, (0, 0.376, 0))
            for u in (-0.138, 0.138):
                bolt((u, 0, 0.015), 0.023, F, steel)
        tube(
            [
                (x, -n - 0.25, 0.796),
                (x, -n - 0.209, 0.949),
                (x, -n - 0.071, 0.986),
                (0.226 * s, -n + 0.077, 0.691),
            ],
            0.023,
            iron,
            n=7,
        )
    trailer_lamps(w, n, 0.487)
    with reopen("Tilt"):
        for s in sides:
            for j in (0, 1, 2):
                box(
                    (s * (m + 0.061), (0.657 * j) - 0.967, 1.231),
                    (0.022, 0.243, 0.072),
                    cream,
                    0.009,
                    (0.34, 0.147 * s, 0),
                )
    edit(
        "Seated the tipping body above a tandem wagon chassis with electrical controls and matching service hoses ahead of the lift"
    )
    return ["Tilt"]


def specials(i, w, l, c):
    if i == 2:
        return tilting(w, l, c)
    if i == 10:
        return tipper(w, l)
    if i == 3:
        return caravan(w, l, c)
    if i == 5:
        return boat_bunk(w, l, c)
    if i == 6:
        return timber_skid(w, l, c)
    if i == 7:
        return tanker(w, l, c)
    if i == 11:
        return camper(w, l, c)
    if i == 12:
        return reel_carriage(w, l, c)
    if i == 13:
        return snow_sled(w, l, c)
    raise ValueError(i)


def cafe_window(p, w, h, outer, split=True):
    with at(p):
        flat_panel(O, w, h, 0.061, 0.125, outer, Z)
        flat_panel((0, 0, 0.034), w - 0.091, h - 0.097, 0.036, 0.089, "335669", Z)
        gasket((0, 0, 0.054), w - 0.12, h - 0.129, 0.067, 0.016, ivory, Z)
        if split:
            box((0, 0, 0.062), (0.044, h - 0.118, 0.027), cream)
        for s in sides:
            x = s * (w * 0.5 - 0.135)
            for t in sides:
                poly(
                    [
                        (x - 0.077 * t, h * 0.5 - 0.092),
                        (x + 0.053 * t, h * 0.5 - 0.092),
                        (x + 0.011 * t, -h * 0.249),
                    ],
                    0.057,
                    0.016,
                    sand,
                    Z,
                )
            ell((x, -h * 0.21, 0.061), (0.047, 0.114, 0.014), sand, n=8)
        for x in (-0.131, 0.124):
            stick(
                (x - 0.039, -0.088, 0.053), (x + 0.044, 0.112, 0.053), 0.011, sky, n=6
            )


def caravan(w, l, c):
    m, n = w * 0.5, l * 0.5
    z = 0.651
    body = "f5dfbd"
    stripe = "51a39b"
    # A camper with alder cabinetwork and salmon-red upholstery.
    floorboards(w - 0.031, l - 0.027, z, 9, "cb9564", 0.098)
    box((0, n - 0.5, 0.864), (w - 0.199, 0.821, 0.428), board(wood))
    box((0, n - 0.522, 1.126), (w - 0.198, 0.813, 0.164), coral, 0.067, k=2)
    for y in (0.776, 1.103):
        ell(
            (-0.634, y, 1.231),
            (0.177, 0.184, 0.294),
            cream if y < 1 else sky,
            n=11,
            q=0.592,
        )
    box((-0.628, -0.364, 1.039), (0.494, 1.879, 0.799), board(oak))
    box((-0.607, -0.378, 1.438), (0.543, 1.956, 0.077), cream)
    flat_panel((-0.602, -0.84, 1.486), 0.362, 0.495, 0.044, 0.087, steel, Z)
    for y in (-0.923, -0.738):
        cyl((-0.601, y, 1.512), 0.086, 0.016, gun, n=12)
    for y in row(3, 0.503):
        box((-0.367, y - 0.386, 1.067), (0.074, 0.464, 0.589), stripe)
        box((-0.314, y - 0.268, 1.291), (0.042, 0.147, 0.038), brass)
    for s in sides:
        y = s * (n - 0.054)
        box((0, y, 1.386), (w - 0.016, 0.117, 1.503), body, 0.053)
        box((0, y + s * 0.009, 1.019), (w + 0.024, 0.146, 0.417), stripe, 0.04)
        with at(
            (0, y + s * 0.081, 1.671),
            axes((0, s, 0)) if s < 0 else mat((pi * 0.5, 0, pi)),
        ):
            cafe_window(O, 1.39, 0.686, teal)
        if s < 0:
            for u in (-0.346, 0.346):
                lathe(
                    (u, -n - 0.249, 0.54),
                    [
                        (0.167, 0),
                        (0.185, 0.039),
                        (0.186, 0.429),
                        (0.152, 0.491),
                        (0.079, 0.539),
                    ],
                    "c95740",
                    18,
                )
                cyl((u, -n - 0.249, 1.122), 0.067, 0.125, steel, n=10)
                ring((u, -n - 0.249, 1.172), 0.123, 0.021, gun, n=14, k=6)
                box((u, -n - 0.241, 0.524), (0.469, 0.447, 0.123), gun)
                ring((u, -n - 0.249, 0.756), 0.184, 0.013, brass, Z, 16, 6)
        else:
            for u in (-0.691, 0.691):
                disk((u, n + 0.068, 0.976), 0.083, 0.034, "Ld94132")
            for u in (-0.375, 0.375):
                beam((u, n + 0.017, 0.69), (u, n + 0.192, 0.703), 0.061, gun)
                beam((u, n + 0.159, 0.691), (u, n + 0.252, 1.06), 0.049, gun)
            cyl((0, n + 0.245, 1.038), 0.028, 0.886, steel, X)
    # A clear aperture, with a step beneath the threshold.
    for s in sides:
        x = s * (m - 0.043)
        intervals = (
            [(-n + 0.022, n - 0.022)]
            if s < 0
            else [(-n + 0.022, -1.393), (-0.58, n - 0.022)]
        )
        for a, b in intervals:
            box((x, (a + b) / 2, 1.404), (0.091, b - a, 1.517), body, 0.031)
            box(
                (x + s * 0.007, (a + b) / 2, 1.017), (0.111, b - a, 0.404), stripe, 0.02
            )
            box(
                (x + s * 0.013, (a + b) / 2, 0.821), (0.13, b - a, 0.041), chrome, 0.013
            )
        with at(
            (s * (m + 0.009), 0.471, 1.693), SIDE @ mat((0, pi if s < 0 else 0, 0))
        ):
            cafe_window(O, 1.469, 0.666, teal)
            for j in range(5):
                flat_panel(
                    (0.037 * j - 0.842, 0.147 - 0.067 * j, 0),
                    0.262,
                    0.031,
                    0.065,
                    0.012,
                    brass,
                    Z,
                )
        if s < 0:
            with at((s * (m + 0.006), -0.982, 1.652), SIDE @ mat((0, pi, 0))):
                cafe_window(O, 0.732, 0.602, teal, False)
    press(
        O,
        [
            (2.126, w + 0.008, l + 0.014, 0.07),
            (2.181, w + 0.066, l + 0.103, 0.091),
            (2.318, w - 0.056, l - 0.091, 0.142),
            (2.492, w - 0.198, l - 0.616, 0.21),
            (2.516, w - 0.344, l - 1.093, 0.211),
        ],
        body,
    )
    gasket((0, 0, 2.187), w + 0.061, l + 0.11, 0.098, 0.029, teal, Z)
    for y in (-0.669, 0.611):
        flat_panel((0, y, 2.546), 0.768, 0.407, 0.119, 0.067, steel, Z)
        for u in row(4, 0.084):
            box((0, u + y, 2.611), (0.625, 0.033, 0.019), gun)
    with at((m + 0.014, -0.981, 0.534)):
        box(O, (0.536, 0.682, 0.108), steel)
        for x in row(4, 0.082):
            box((x + 0.078, 0, 0.057), (0.04, 0.564, 0.013), tire)
    pivot = (m + 0.087, -1.369, 0.707)
    with part("Door", pivot):
        with at((m + 0.029, -0.986, 1.392), SIDE):
            flat_panel(O, 0.761, 1.436, 0.097, 0.102, teal, Z)
            flat_panel((0, 0, 0.057), 0.689, 1.371, 0.022, 0.077, board(honey), Z)
            cyl((0, 0.295, 0.084), 0.224, 0.081, ivory, n=20)
            cyl((0, 0.295, 0.127), 0.172, 0.041, pane, n=20)
            ring((0, 0.295, 0.148), 0.167, 0.013, steel, Z, n=20, k=6)
            flat_panel((0, -0.487, 0.073), 0.511, 0.167, 0.016, 0.012, gun, Z)
            for j in range(3):
                box((0, -0.533 + 0.048 * j, 0.089), (0.426, 0.018, 0.016), steel)
            box((0.246, -0.113, 0.093), (0.096, 0.168, 0.063), gun)
            box((0.202, -0.107, 0.143), (0.197, 0.036, 0.039), brass)
        for h in (0.866, 1.904):
            cyl((pivot[0], pivot[1], h), 0.042, 0.108, steel, n=12)
    motion("Door", "y", [-97, 0])
    socket("Step", (m + 0.165, -0.981, 0.595))
    socket("Bunk", (0, n - 0.494, 1.208))
    edit(
        "Rounded two-tone touring shell with an opening porthole door, fold-out step, timber galley, bunk cushions, curtains and collared gas cylinders"
    )
    return ["Door"]


def camper(w, l, c):
    n, m = l * 0.5, w * 0.5
    z = 1.297
    box((0, 0, 0.873), (w, l, 0.631), "67ac9c", 0.089, k=2)
    flat_panel((0, 0, 1.206), w + 0.065, l + 0.038, 0.141, 0.102, cream, Z)
    flat_panel((0, 0, 1.274), w - 0.076, l - 0.067, 0.041, 0.086, gun, Z)
    for s in sides:
        with at((s * (m + 0.016), 0, 0.921), SIDE):
            flat_panel(O, 1.678, 0.372, 0.073, 0.069, teal, Z)
            for j in (-0.603, 0.603):
                for u in row(3, 0.083):
                    box((j, u, s * 0.041), (0.319, 0.031, 0.036), gun)
            flat_panel((0, 0, s * 0.039), 0.644, 0.264, 0.037, 0.037, cream, Z)
            box((0, 0.053, s * 0.076), (0.197, 0.031, 0.047), brass)
        x = 0.374 * s
        box((x, -n - 0.209, 0.797), (0.623, 0.476, 0.461), board(wood), 0.077)
        box((x, -n - 0.219, 1.022), (0.655, 0.497, 0.096), board(oak))
        for t in sides:
            box((x + t * 0.179, -n - 0.453, 0.821), (0.059, 0.061, 0.471), iron)
            box((x + t * 0.179, -n - 0.459, 0.976), (0.088, 0.047, 0.117), brass)
    with part("Canopy", (0, 0, z)):
        for s in sides:
            x = s * (m - 0.116)
            box((x, 0, z + 0.454), (0.067, l - 0.197, 0.914), sand)
            for side in sides:
                tube(
                    [
                        (x, side * (n - 0.137), z),
                        (x, side * (n - 0.216), z + 0.396),
                        (x, side * (n - 0.157), z + 0.912),
                    ],
                    0.023,
                    wood,
                    n=7,
                )
            with at(
                (s * (m - 0.063), 0, z + 0.447), SIDE @ mat((0, pi if s < 0 else 0, 0))
            ):
                flat_panel(O, 1.225, 0.519, 0.057, 0.124, pine, Z)
                flat_panel((0, 0, 0.029), 1.14, 0.425, 0.044, 0.122, pane, Z)
                box((0, 0.018, 0.071), (0.033, 0.481, 0.044), ivory)
                cyl((0, 0.264, 0.063), 0.059, 1.36, ivory, X, n=10)
                for v in sides:
                    cyl((0.481 * v, 0.264, 0.066), 0.067, 0.081, wood, X, n=10)
            box((0, s * (n - 0.119), z + 0.454), (w - 0.194, 0.064, 0.914), cream)
            for t in sides:
                beam(
                    (t * 0.58, s * (n - 0.08), z + 0.014),
                    (-t * 0.581, s * (n - 0.08), z + 0.91),
                    (0.043, 0.042),
                    wood,
                    0.006,
                )
    with part("Roof", (0, 0, z + 0.921)):
        press(
            O,
            [
                (z + 0.917, w + 0.049, l + 0.057, 0.066),
                (z + 0.96, w + 0.124, l + 0.091, 0.072),
                (z + 1.069, w + 0.038, l + 0.019, 0.11),
                (z + 1.143, w - 0.199, l - 0.22, 0.153),
            ],
            "e7ddbd",
        )
        gasket((0, 0, z + 0.966), w + 0.099, l + 0.081, 0.073, 0.021, teal, Z)
        socket("Fabric", (0, 0, z + 0.921))
        for s in sides:
            x = s * 0.641
            for t in sides:
                box((x, t * 0.722, z + 1.172), (0.081, 0.096, 0.115), gun)
            cyl((x, 0, z + 1.223), 0.027, 1.563, steel, Y, n=10)
    motion("Roof", "y", [-0.844, 0], "slide")
    note(tethers=[dict(part="Canopy", end="Fabric", length=0.921)])
    edit(
        "Lifting hard top with a compressible canvas bellows, rolled window flaps, external luggage rails and two strapped chests on the drawbar"
    )
    return ["Roof"]


def boat_bunk(w, l, c):
    n, m = w * 0.5, l * 0.5
    # Keep the keel clear. Drawbar winch sits on a raked stand above the rollers.
    for s in sides:
        x = 0.428 * s
        with at((x, 0.245, 0.821), (0, -s * 0.373, 0)):
            box(O, (0.197, l - 0.687, 0.109), board(oak), 0.023)
            box((0, 0, 0.066), (0.217, l - 0.687, 0.037), teal, 0.015)
            for t in sides:
                box(
                    (0, t * (l - 0.689) * 0.499, 0.011),
                    (0.223, 0.051, 0.153),
                    tire,
                    0.021,
                )
        for y in row(3, (l - 0.96) * 0.5):
            beam((s * 0.55, y, 0.508), (x, y + 0.184, 0.784), (0.071, 0.079), gun)
            bolt((s * 0.553, y, 0.589), 0.023, X, steel)
        x = 0.751 * s
        for j, y in enumerate(row(3, (l - 1.038) * 0.5)):
            y += 0.328
            u = (x, y, 0.851)
            beam((s * 0.651, y, 0.47), u, (0.079, 0.068), steel)
            with at(u, (0, -s * 0.349, 0)):
                cyl((0, 0, 0.116), 0.094, 0.341, orange, n=14)
                for k in sides:
                    cyl((0, 0, 0.116 + k * 0.179), 0.079, 0.041, iron, n=12)
                for z in (0.036, 0.196):
                    ring((0, 0, z), 0.088, 0.011, gold, Z, 14, 5)
            socket("Guide_" + str(s + 1) + str(j), u)
    for j, y in enumerate(row(4, (l - 0.173) / 3)):
        for s in sides:
            box((s * 0.161, y, 0.593), (0.049, 0.11, 0.171), gun)
        lathe(
            (0, y, 0.673),
            [
                (0.084, -0.137),
                (0.089, -0.102),
                (0.041, -0.039),
                (0.041, 0.039),
                (0.089, 0.102),
                (0.084, 0.137),
            ],
            gold,
            12,
            X,
        )
        cyl((0, y, 0.673), 0.024, 0.416, steel, X, n=9)
    beam((0, -m - 0.186, 0.539), (0, -m + 0.216, 1.457), (0.132, 0.127), teal)
    beam((0, -m + 0.314, 0.483), (0, -m + 0.115, 1.156), (0.096, 0.091), iron)
    p = (0, -m + 0.234, 1.398)
    with at(p):
        for s in sides:
            box((0.186 * s, 0, 0), (0.044, 0.237, 0.283), gun)
            bolt((s * 0.216, 0, 0), 0.039, X, chrome)
        cyl(O, 0.122, 0.311, orange, X, n=14)
        for j, x in enumerate(row(8, 0.028)):
            ring((x, 0, 0), 0.118, 0.014, ivory, X, 16, 6)
        socket("Bow", (0, 0.141, 0))
        with part("Winch", (0.25, 0, 0)):
            beam((0.25, 0, 0), (0.25, 0.087, -0.147), (0.036, 0.037), steel)
            cyl((0.331, 0.087, -0.147), 0.033, 0.176, ink, X, n=10)
    motion("Winch", "x")
    socket("Load", (0, 0.183, 0.714))
    edit(
        "Opened the keel channel, pitched the two carpeted bunks inward and added six guide rollers, a bow support and a rotating winch handle"
    )
    return ["Winch"]


def timber_skid(w, l, c):
    n, m = l / 2, w / 2
    box((0, 0, 0.586), (w, l, 0.067), gun)
    for y in (-n + 0.214, n - 0.214):
        box((0, y, 0.703), (w - 0.035, 0.23, 0.216), iron)
        box((0, y, 0.822), (w - 0.126, 0.216, 0.038), rubber)
        for t in sides:
            x = t * (m - 0.071)
            # Peg through the stake pocket secures removable cant hooks.
            box((x, y, 0.892), (0.203, 0.286, 0.526), cherry)
            box((x, y, 1.128), (0.231, 0.292, 0.063), gun)
            box((x, y, 1.531), (0.144, 0.174, 1.612), c)
            for z in (2.026, 2.159):
                box((x, y, z), (0.148, 0.179, 0.066), ivory)
            box((x, y, 2.332), (0.164, 0.191, 0.074), gun)
            for z in (0.826, 1.042):
                bolt((t * (m + 0.041), y, z), 0.028, X, steel)
            for s in sides:
                box((x, y + s * 0.114, 1.627), (0.056, 0.049, 0.974), iron)
            ytag = "F" if y < 0 else "B"
            tie_loop(t, y, m + 0.022, 0.946, steel, "Stake_" + str(t + 1) + ytag)
            arc((x, y, 2.358), 0.056, 0.017, steel, 0, pi, F, 9, 6)
            socket("Hook_" + str(t + 1) + ytag, (x, y, 2.394))
    for s in sides:
        box((s * 0.881, 0, 0.769), (0.194, 0.536, 0.301), gun)
        with at((s * 0.993, 0, 0.768), SIDE):
            box(O, (0.459, 0.23, 0.049), iron)
            disk((0, 0, s * 0.049), 0.094, 0.131, steel, Z, n=14)
            for y in row(6, 0.029):
                ring((0, 0, s * (y + 0.077)), 0.091, 0.014, orange, Z, n=12, k=5)
    pad(w - 0.439, l - 0.151, 0.841)
    edit(
        "Built two rubber-topped transverse sleepers with removable barred stakes, top hooks, twin strap reels and narrow cream bands visible above a log load"
    )
    return []


def tanker(w, l, c):
    m, n = w * 0.5, l * 0.5
    z = 1.49
    r = 0.827
    half = n - 0.291
    profile = [
        (0.162, -half - 0.213),
        (0.431, -half - 0.182),
        (0.629, -half - 0.119),
        (0.783, -half + 0.046),
        (0.827, -half + 0.223),
        (0.827, half - 0.223),
        (0.783, half - 0.046),
        (0.629, half + 0.119),
        (0.431, half + 0.182),
        (0.162, half + 0.213),
    ]
    lathe((0, 0, z), profile, steel, 32, Y)
    for s in sides:
        x = 0.682 * s
        for t in sides:
            y = t * 0.97
            box((x, y, 0.646), (0.213, 0.229, 0.211), gun)
            beam((x, y, 0.69), (x * 0.86, y, 1.008), 0.149, iron, 0.014)
            bolt((s * 0.81, y, 0.637), 0.028, X, steel)
        y = s * 0.97
        cyl((0, y, z), 0.851, 0.11, "267e7b", Y, n=32)
        for u in (-0.056, 0.056):
            ring((0, y + u, z), 0.845, 0.018, gun, Y, 28, 6)
        # Painted cream belt with short blue enamel keyline.
        x = s * 0.832
        box((x, 0, z), (0.055, 2.704, 0.229), teal, 0.027)
        box((x + 0.024 * s, 0, z + 0.132), (0.033, 2.672, 0.038), cream, 0.011)
        with at((s * 0.873, -0.112, z), SIDE @ mat((0, pi if s < 0 else 0, 0))):
            cyl(O, 0.333, 0.081, teal, n=24)
            ring((0, 0, 0.041), 0.318, 0.019, cream, Z, 24, 7)
            poly(
                [
                    (0, 0.258),
                    (0.118, 0.075),
                    (0.144, -0.051),
                    (0.089, -0.171),
                    (0, -0.198),
                    (-0.089, -0.171),
                    (-0.144, -0.051),
                    (-0.118, 0.075),
                ],
                0.05,
                0.019,
                ivory,
            )
            arc((0, -0.041, 0.065), 0.101, 0.014, sky, pi, 1.554 * pi, Z, 8, 5)
        x = s * 0.817
        tube(
            [
                (x, -n + 0.328, 0.826),
                (x, -n + 0.42, 0.689),
                (x, -n + 0.624, 0.617),
                (x, n - 0.384, 0.617),
                (x, n - 0.263, 0.726),
            ],
            0.047,
            rubber,
        )
        for y in row(5, 0.519):
            ring((x, y, 0.617), 0.05, 0.013, brass, Y, 12, 5)
    # Rear fill point, hose outlet, ladder and shutoff wheel.
    cyl((0, -0.412, 2.325), 0.317, 0.17, gun, n=18)
    cyl((0, -0.412, 2.426), 0.344, 0.063, teal, n=20)
    for a, b in circle(8):
        bolt((a * 0.273, -0.412 + b * 0.273, 2.464), 0.023, Z, steel)
    tube(
        [
            (-0.106, -0.412, 2.441),
            (-0.091, -0.412, 2.539),
            (0.091, -0.412, 2.539),
            (0.106, -0.412, 2.441),
        ],
        0.021,
        gun,
    )
    socket("Fill", (0, -0.412, 2.527))
    for s in sides:
        x = 0.359 + 0.194 * s
        tube(
            [
                (x, n - 0.25, 0.572),
                (x, n + 0.078, 0.654),
                (x, n + 0.072, 2.267),
                (x, n - 0.119, 2.403),
                (x, n - 0.667, 2.266),
                (x, n - 0.737, 2.066),
            ],
            0.023,
            gun,
            n=8,
        )
    for t in row(7, 0.241):
        cyl((0.359, n + 0.073, 1.507 + t), 0.019, 0.409, steel, X, n=9)
    cyl((-0.251, n - 0.091, 1.473), 0.102, 0.391, gun, Y)
    tube(
        [
            (-0.251, n + 0.076, 1.47),
            (-0.251, n + 0.144, 1.41),
            (-0.251, n + 0.144, 0.956),
            (-0.251, n + 0.327, 0.813),
        ],
        0.069,
        teal,
    )
    cyl((-0.251, n + 0.316, 0.831), 0.086, 0.13, brass, Y, n=12)
    socket("Outlet", (-0.251, n + 0.389, 0.831))
    v = (-0.251, n + 0.249, 1.272)
    disk((-0.251, n + 0.18, 1.272), 0.04, 0.078, brass)
    with part("Valve", v), at(v):
        ring(O, 0.157, 0.023, red, Y, 18, 7)
        disk(O, 0.056, 0.053, brass)
        for a, b in circle(4):
            stick(O, (a * 0.157, 0, b * 0.157), 0.014, red, n=7)
    motion("Valve", "z", [-140, 140])
    edit(
        "Formed a tank with domed ends on saddles, circumferential hoops, water-drop medallions, clipped hoses, handwheel and a bent return ladder"
    )
    return ["Valve"]


def reel_carriage(w, l, c):
    m, n = w * 0.5, l * 0.5
    z = 1.391
    for s in sides:
        x = 0.837 * s
        with at((x, 0, z)):
            lathe(
                O,
                [
                    (0.071, -0.076),
                    (0.137, -0.076),
                    (0.153, -0.041),
                    (0.153, 0.047),
                    (0.121, 0.083),
                    (0.071, 0.083),
                ],
                gun,
                16,
                X,
                False,
                True,
            )
        for t in sides:
            y = 0.897 * t
            beam((x, y, 0.533), (x, 0, z - 0.102), (0.117, 0.123), gold)
            bolt((x + 0.067 * s, y, 0.643), 0.035, X, iron)
        box((x, 0, 0.75), (0.08, 1.314, 0.078), iron)
        box((x, 0, 0.587), (0.176, l - 0.244, 0.123), orange)
        with at((s * 0.602, n - 0.18, 0.577)):
            box(O, (0.139, 0.105, 0.251), gun)
    cyl((0, n - 0.178, 0.691), 0.062, 1.199, steel, X)
    with part("Reel", (0, 0, z)):
        cyl((0, 0, z), 0.058, 1.965, iron, X, n=14)
        cyl((0, 0, z), 0.514, 1.113, navy, X, n=26)
        for u in row(20, 0.054):
            ring((u, 0, z), 0.529, 0.029, "343744", X, 24, 6)
        for s in sides:
            with at((s * 0.606, 0, z), SIDE):
                cyl(O, 0.714, 0.087, board("c68446"), Z, n=24)
                ring((0, 0, s * 0.037), 0.691, 0.021, iron, Z, n=24, k=6)
                for u in row(7, 0.184):
                    v = sqrt(0.669**2 - u * u)
                    box((u, 0, s * 0.041), (0.009, v * 1.979, 0.008), wood)
                cyl((0, 0, s * 0.056), 0.193, 0.064, gun, n=14)
                for u, v in circle(8):
                    bolt((u * 0.432, v * 0.432, s * 0.054), 0.026, Z, steel)
            disk((s * 0.995, 0, z), 0.102, 0.116, red, X, n=14)
        socket("Lead", (0, 0.526, z))
    motion("Reel", "x")
    socket("Guide", (0, n - 0.178, 0.76))
    edit(
        "Loaded the empty supports with a wood-flanged rotating spool, twenty concentric turns of service cable and a fixed payoff roller"
    )
    return ["Reel"]


def snow_sled(w, l, c):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.642, 8, "c47c46", 0.088)
    for s in sides:
        x = s * (m - 0.051)
        for j, y in enumerate(row(4, (l - 0.207) / 3)):
            box((x, y, 0.793), (0.067, 0.081, 0.429), gun, 0.012)
            bolt((s * (m - 0.011), y, 0.726), 0.016, X, brass)
        tube(
            [
                (x, -n + 0.028, 0.725),
                (x, -n + 0.113, 1.065),
                (x, -n + 0.184, 1.105),
                (x, n - 0.161, 1.105),
                (x, n - 0.046, 0.991),
                (x, n - 0.045, 0.633),
            ],
            0.036,
            indigo,
            n=8,
        )
        for z in (0.761, 0.914):
            box((x, 0, z), (0.053, l - 0.076, 0.097), board("7773a6"), 0.008)
        for j, y in enumerate(row(4, 0.618)):
            tube(
                [
                    (x, y - 0.161, 0.863),
                    (x + s * 0.074, y - 0.092, 0.798),
                    (x + s * 0.082, y + 0.013, 0.689),
                    (x + s * 0.045, y + 0.076, 0.742),
                    (x, y + 0.173, 0.869),
                ],
                0.018,
                cream,
                n=6,
            )
            socket("Rope_" + str(s + 1) + str(j), (x + s * 0.042, y, 0.73))
        beam((s * 0.607, -1.643, 0.353), (s * 0.479, -n + 0.09, 0.569), 0.046, steel)
        box((s * 0.477, -n + 0.099, 0.91), (0.074, 0.063, 0.499), gun)
    box((0, -n + 0.09, 0.861), (w - 0.056, 0.078, 0.416), indigo)
    board0 = "a599ce"
    for j in range(3):
        box((0, -n + 0.036, 0.724 + j * 0.137), (w - 0.077, 0.033, 0.104), board0)
    tube(
        [
            (-0.624, -n + 0.115, 1.006),
            (-0.522, -n + 0.115, 1.253),
            (0.522, -n + 0.115, 1.253),
            (0.624, -n + 0.115, 1.006),
        ],
        0.044,
        steel,
    )
    pad(w - 0.219, l - 0.284, 0.642, 0.08)
    edit(
        "Bent laminated ski tips into steel-edged runners, replaced the reel stand with a low violet rescue sled, continuous rails, rope loops and an open tail"
    )
    return []
