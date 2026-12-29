"""Waterfront addresses. Datum for piled dwellings is the WALKING edge of
the pier. Timbers extend below zero, with a separate Tide anchor for water."""

from terraces import *
from harbour import buoy, tied_bitt, pennant

naval = board("225173")
foam = board("f5e5c2")
copper_c = "377d76"
drift = board("805334")
coast_red = "bf4934"
waterline = -1.166


def jetty(
    w,
    d,
    counts=(3, 3),
    entry_x=0,
):
    """The outer lip is planed level with the walking surface of 0716."""
    n = round(d / 0.249)
    for y in row(n, d / n):
        box(
            (0, y, -0.067),
            (w, d / n - 0.009, 0.134),
            stain(board("af7751"), 0.132),
            0.009,
        )
    nx, ny = counts
    xs = list(row(nx, (w - 0.432) / (nx - 1)))
    ys = list(row(ny, (d - 0.412) / (ny - 1)))
    for x in xs:
        box((x, 0, -0.282), (0.231, d - 0.037, 0.304), drift, 0.022)
        for y in ys:
            with at((x, y, 0)):
                cyl((0, 0, -1.711), 0.171, 3.054, stain(drift), n=11, b=0.019, r2=0.188)
                for z in [-0.549, -0.783]:
                    cyl((0, 0, z), 0.206, 0.076, iron, n=11, b=0.004)
                cyl((0, 0, waterline - 0.21), 0.187, 0.433, "495848", n=12, b=0.011)
                for s in sides:
                    bolt((0.169 * s, 0, -0.399), 0.037, X, tin)
    for y in ys:
        box((0, y, -0.424), (w - 0.066, 0.208, 0.188), drift, 0.023)
    for a, b in zip(xs, xs[1:]):
        for s in sides:
            y = s * (d * 0.5 - 0.287)
            beam((a, y, -1.821), (b, y, -0.346), 0.137, drift, 0.013)
    socket("Tide", (0, 0, waterline))
    socket("Quay", (entry_x, -d * 0.5, 0))
    route_mark("Quay", 1.299, 2.083, "walk", (entry_x, -d * 0.5, 0.028), length=1.554)
    note(tide=waterline)


def quay_ropes(points, c=naval):
    for k, (x, y) in enumerate(points):
        with at((x, y, 0)):
            cyl((0, 0, 0.379), 0.103, 0.793, drift, n=10, b=0.009)
            cyl((0, 0, 0.685), 0.113, 0.211, foam, n=10, b=0.007)
            cyl((0, 0, 0.823), 0.131, 0.073, c, n=10, b=0.011)
            ring((0, 0, 0.527), 0.106, 0.032, beige, Z, n=12, k=5)
            if k + 1 == len(points):
                continue
            x1, y1 = points[k + 1]
            path = []
            for j in range(11):
                t = j / 10
                path.append(((x1 - x) * t, (y1 - y) * t, 0.532 - 0.826 * t * (1 - t)))
            tube(path, 0.037, hemp_tan, n=7)


def lobster_pot(p, yaw=0):
    with at(p, rot=(0, 0, yaw)):
        for s in sides:
            box((s * 0.516, 0, 0.06), (0.087, 0.883, 0.12), drift, 0.008)
            ring((s * 0.672, 0, 0.296), 0.16, 0.024, beige, X, n=14, k=5)
            for t in range(12):
                a = t * T / 12
                stick(
                    (s * 0.671, 0.157 * cos(a), 0.296 + 0.157 * sin(a)),
                    (s * 0.665, 0.407 * cos(a), 0.077 + 0.551 * (sin(a) + 1) * 0.5),
                    0.012,
                    tin,
                    n=6,
                )
        for x in row(6, 0.262):
            path = [
                (x, 0.431 * cos(j * P / 14), 0.126 + 0.527 * sin(j * P / 14))
                for j in range(15)
            ]
            tube(path, 0.031, pitchpine, n=6)
        for j in range(12):
            a = j * P / 11
            stick(
                (-0.666, 0.431 * cos(a), 0.126 + 0.528 * sin(a)),
                (0.666, 0.431 * cos(a), 0.126 + 0.528 * sin(a)),
                0.021,
                beige,
                n=6,
            )
        box((0, 0, 0.103), (1.379, 0.882, 0.074), drift, 0.009)


def fishing_lodge():
    edit(
        "Built a broad plank landing on cross-braced tide piles with a clear approach. Fitted rope rails, lobster pots, marker floats, a chimney and a salt-worn lean-to over the windows. The front door opens on the deck datum."
    )
    jetty(8.439, 8.71, (4, 4), -1.212)
    w, d = 5.397, 4.979
    with at((-0.437, 0.864, 0)):
        plinth(w, d, 0.087, drift)
        door = entry(-0.775, 1.279, c=board("cf6033"), number="7", stepstone=False)
        side = [hatch(-1.086, 1.071, 0.979, 1.343), hatch(0.804, 1.121, 0.979, 1.343)]
        level(
            w,
            d,
            0.087,
            3.089,
            naval,
            [
                [door, hatch(1.191, 1.353, 0.916, 1.299, fg=foam)],
                side,
                [hatch(-0.743, 1.719, 1.061, 1.116, "leaf", foam, fg=drift, cols=3)],
                side,
            ],
            foam,
        )
        gable(w, d, 3.176, 1.913, naval, "9a4333", True, foam, "struts", 0.379, "seam")
        with at((0, -d * 0.5, 3.953)):
            disk(O, 0.626, 0.092, naval, n=15)
            buoy((0, -0.137, 0), F, 0.595)
        with at((w * 0.5, 0, 0), rot=(0, 0, P * 0.5)):
            with at((0, 0.146, 2.683), (0.167, 0, 0), scale=(1, -1, 1)):
                roof_pane(4.876, 1.626, copper_c, "seam", drift)
            for t in sides:
                box((t * 2.107, -1.243, 1.241), (0.134, 0.132, 2.482), drift, 0.013)
                beam(
                    (t * 2.107, -1.243, 1.81),
                    (t * 2.107, -0.512, 2.438),
                    0.102,
                    drift,
                    0.007,
                )
            for j, x in enumerate(row(6, 0.392)):
                h = 0.72 + 0.129 * (j % 3)
                stick((x, -0.214, h), (x, -0.214, 2.628), 0.014, beige, n=6)
                with at((x, -0.227, h)):
                    turned(
                        O,
                        [
                            (0.041, -0.147),
                            (0.137, -0.043),
                            (0.146, 0.09),
                            (0.091, 0.166),
                            (0.061, 0.253),
                        ],
                        (petrol, signal, gloss("45aab5"))[j % 3],
                        10,
                    )
                    cyl(O, 0.143, 0.091, quartz, n=10)
        cyl((-1.607, 1.112, 4.876), 0.157, 2.21, tin, n=10)
        cyl((-1.607, 1.112, 5.998), 0.282, 0.144, gun, n=11, r2=0.039)
        downspout(-w * 0.5 - 0.139, 1.657, 3.139, dx=0.19, dy=0.015)
    for s in sides:
        x = 3.957 * s
        quay_ropes(
            [
                (s * 2.618, -4.139),
                (x, -4.139),
                (x, -1.708),
                (x, 0.837),
                (x, 4.079),
                (s * 1.212, 4.079),
            ]
        )
        tied_bitt((s * 2.456, -3.537, 0.004), 0.252)
    lobster_pot((1.209, -2.711, 0), -0.132)
    lobster_pot((2.584, -3.127, 0), 0.197)
    with at((3.941, 1.967, 0), rot=(0, 0, P * 0.5)):
        buoy((0, -0.218, -0.286), F, 0.534)
        stick((0, 0, -0.272), (0, -0.216, 0.263), 0.022, beige)


def pilot_station():
    edit(
        "Raised an all-round glass signal cabin over a keeper's office. Wrapped a guard walk beneath the windows, bolted in the foghorns and linked the swept scanner on the roof to a real azimuth pivot."
    )
    w, d, z, h = 4.329, 4.016, floor0, 3.852
    plinth(w, d, z)
    side = [hatch(0.137, 1.453, 1.017, 1.474, "shut", naval)]
    level(
        w,
        d,
        z,
        h,
        "f3e7c9",
        [
            [
                entry(-0.894, 1.266, c=naval, number="2"),
                hatch(0.774, 1.046, 1.104, 1.463, fg=naval),
            ],
            side,
            [hatch(-0.523, 1.348, 0.938, 1.727, fg=naval)],
            side,
        ],
        naval,
        "629ba9",
    )
    buoy((0.931, -d * 0.5 - 0.23, 1.522), F, 0.474)
    with at((0, 0, z + h)):
        u, v = 6.481, 6.189
        box((0, 0, -0.103), (u, v, 0.263), naval, 0.034)
        for j, l in four_sides(u, v):
            if j != 2:
                garden_rail(l, 0.964, foam, "tube")
            else:
                for left, right in [(-l * 0.5, 1.103), (2.248, l * 0.5)]:
                    with at(((left + right) * 0.5, 0, 0)):
                        garden_rail(right - left, 0.964, foam, "tube")
            for s in sides:
                beam(
                    (1.703 * s, 0.997, -1.082),
                    (1.703 * s, 0.147, -0.213),
                    0.17,
                    naval,
                    0.014,
                )
        for j, l in four_sides(w + 0.377, d + 0.377):
            box((0, 0, 0.466), (l + 0.089, 0.151, 0.947), naval, 0.025)
            with at((0, 0, 1.764), rot=(-0.089, 0, 0)):
                frame_lite(l - 0.066, 1.758, foam, 4, 1, 0.181, glass_col="G517c94")
            box((0, -0.062, 2.673), (l + 0.439, 0.416, 0.218), naval, 0.014)
            for s in sides:
                with at((l * 0.491 * s, 0, 0.022)):
                    box((0, 0, 1.32), (0.172, 0.217, 2.648), foam, 0.013)
        hip_roof(
            w + 0.564, d + 0.601, 2.778, 1.277, roofred, 0.113, 0.43, foam, "metal"
        )
        cyl((0, 0, 4.416), 0.186, 0.832, gun, n=14)
        cyl((0, 0, 4.817), 0.368, 0.173, creamery, n=16)
        with part("Scanner", (0, 0, 4.953)):
            cyl((0, 0, 5.012), 0.283, 0.21, tin, n=14)
            box((0, 0, 5.297), (3.067, 0.342, 0.418), quartz, 0.114)
            box((0, -0.173, 5.297), (2.822, 0.039, 0.221), marina, 0.024)
            for s in sides:
                box((1.289 * s, 0, 5.291), (0.217, 0.35, 0.436), petrol, 0.022)
        motion("Scanner", "y")
        for s in sides:
            with at((s * 2.779, 1.738, 0)):
                cyl((0, 0, 2.242), 0.055, 4.579, tin, n=10)
                cyl((0, 0, 0.692), 0.145, 1.396, naval, n=12)
                pennant(
                    (0, 0, 4.409),
                    1.672,
                    0.891,
                    "Fed932b" if s < 0 else "Fb53529",
                    s * -0.446,
                )
                ell((0, 0, 4.539), 0.121, brass, n=9)
            with at((s * 1.446, -2.397, 0.689), rot=(0, 0, s * 0.154)):
                turned(
                    O,
                    [
                        (0.091, -0.323),
                        (0.139, 0.106),
                        (0.294, 0.514),
                        (0.337, 0.536),
                        (0.34, 0.593),
                        (0.272, 0.598),
                        (0.086, 0.141),
                    ],
                    tin,
                    18,
                    rot=axes(F),
                )
                disk((0, -0.147, 0), 0.093, 0.033, gun, n=12)
        socket("Lookout", (0, 0, 1.776))
    with at((-1.68, d * 0.5 + 1.347, 0), rot=(0, 0, P)):
        climbing_ladder(O, h + 0.158, c=tin, cage=False)
        for s in sides:
            for a in (0.336, 3.138):
                box((s * 0.291, 0.667, a), (0.068, 1.344, 0.083), tin, 0.004)
        socket("Ladder", (0, 0.121, 0))


def admiralty_anchor(p, r):
    with at(p, scale=r):
        ring((0, 0, 0.816), 0.146, 0.049, quartz, Y, n=17, k=5)
        stick((0, 0, 0.697), (0, 0, -0.813), 0.081, quartz, n=8)
        stick((-0.444, 0, 0.451), (0.444, 0, 0.451), 0.063, quartz, n=8)
        arc((0, 0, 0.119), 0.918, 0.079, quartz, 1.126 * P, 1.874 * P, F, n=24, k=7)
        for s in sides:
            with at(scale=(s, 1, 1)):
                poly(
                    [(0.531, -0.242), (0.931, 0.03), (1.034, -0.382)],
                    0,
                    0.111,
                    quartz,
                    F,
                )


def customs():
    edit(
        "Cut a vaulted inspection lane straight through the Customs House. Added the striped boom, flagstaff and anchor crest, put the clerk in a glazed side booth and kept a public door under a separate arcade."
    )
    w, d, z = 14.322, 9.737, 0.076
    lower = 5.253
    upper = 3.342
    lane = 2.689
    plinth(w, d, z)

    def check_arch():
        stone_arch(5.241, 3.477, 1.361, quartz)

    face = [
        entry(-5.147, 1.422, c=naval, key="Office", stepstone=False),
        strip_window(-2.308, 2.723, 1.077, 2.031, naval, 3),
        opening(lane, 5.241, 0, 5.161, check_arch),
    ]
    side = bays([-3.041, 0, 3.041], naval, 1.612, 1.506, 2.776, k=3)
    back = [opening(-lane, 5.241, 0, 5.161, check_arch)] + bays(
        [2.494, 5.312], naval, 1.889, 1.281, 2.373, k=3
    )
    level(w, d, z, lower, "e5c388", [face, side, back, side], quartz, "b5936c")
    slab(w, d, z + lower, 0.179, quartz)
    level(
        w,
        d,
        z + lower,
        upper,
        "fae7bd",
        [
            bays([-5.229, -2.628, 0.311, 5.359], naval, 1.739, 0.659, 1.921),
            bays([-3.146, 0, 3.146], naval, 1.628, 0.652, 1.941),
            bays([-5.37, -2.741, 0, 2.741, 5.37], naval, 1.657, 0.696, 1.796),
            bays([-2.441, 1.676], naval, 2.008, 0.707, 1.878),
        ],
        quartz,
    )
    with at((0, -d * 0.5, z)):
        with at((-3.721, 0.008, 3.859), (0.15, 0, 0), scale=(1, -1, 1)):
            roof_pane(6.466, 2.094, naval, "seam", creamery)
        for t in sides:
            box(
                (-3.721 + t * 2.747, -1.731, 1.793),
                (0.185, 0.183, 3.641),
                creamery,
                0.012,
            )
        with at((lane, -0.377, lower + 1.644)):
            disk(O, 1.229, 0.684, naval, n=24)
            ring((0, -0.339, 0), 1.118, 0.061, gilt, Y, n=24, k=6)
            admiralty_anchor((0, -0.352, 0), 1.037)
        with at((lane - 2.494, -2.637, -z)):
            box((0, 0, 0.569), (0.599, 0.476, 1.138), naval, 0.064)
            box((0, 0, 0.272), (0.738, 0.694, 0.539), basalt, 0.036)
            disk((0, -0.23, 1.003), 0.25, 0.19, gun, n=16)
            with part("Barrier", (0, -0.419, 1.003)), at((0, -0.419, 1.003)):
                box((2.168, 0, 0), (5.172, 0.155, 0.184), quartz, 0.024)
                for x in row(9, 0.543):
                    box((x + 2.218, 0, 0), (0.239, 0.161, 0.189), petrol, 0.006)
                disk(O, 0.208, 0.168, signal, n=14)
                disk((0, -0.119, 0), 0.081, 0.102, steel, n=8)
            oblique("Barrier", F, [0, 89])
        socket("Entry", (lane, -3.148, 0))
        route_mark(
            "Entry",
            3.844,
            3.578,
            "vehicle",
            (lane, -1.541, 0.038),
            "Barrier",
            89,
            length=4.983,
        )
        drive_specs("Entry", d + 2.162)
        through_lane("Exit", (lane, d, 0), 4.065, 3.434, 2.226, Y, d + 5.016)
        source.model.info["passages"]["Exit"]["also_open"] = ["Entry"]
    hip_roof(w, d, z + lower + upper, 2.316, "2d7476", 0.143, 0.337, quartz, "metal")
    with at((-4.561, 0, 9.911)):
        cyl((0, 0, 2.18), 0.073, 4.361, tin, n=12, r2=0.043)
        pennant((0, 0, 4.197), 2.288, 1.316, "Fe87331", -1.46)
        ell((0, 0, 4.357), 0.148, brass, n=10)


def beach_villa():
    edit(
        "Stepped whitewashed plaster around a two-sided terrace. Set indigo shutters beside recessed sashes and gave the roof room a sliding door. Added a striped entrance shade, rose canes and a roofline broken by a clay chimney."
    )
    w, d = 9.687, 7.76
    deep = board("285a94")
    wall_c = "f9eccd"
    plinth(w, d, 0.166, "ae9c7f")
    front = [
        entry(-1.008, 1.36, c=deep, number="38"),
        hatch(-3.404, 1.164, 0.898, 1.676, "leaf", deep),
        hatch(2.302, 1.794, 0.773, 1.591, "slat", deep),
    ]
    side = simple_row([-1.994, 1.949], "leaf", deep, w=1.443, b=0.867, h=1.579)
    level(
        w,
        d,
        floor0,
        3.438,
        wall_c,
        [
            front,
            side,
            [
                entry(-2.841, 1.303, c=deep, name="Back", key="Rear"),
                *simple_row([0.133, 2.839], "slat", deep, w=1.081),
            ],
            side,
        ],
        sockle="678eae",
    )
    top = 3.604
    flat_coping(w, d, top, wall_c, 0.277, terracotta)
    for j, length in four_sides(w, d):
        with at((0, 0, top + 0.302)):
            garden_rail(length, 0.727, deep, "tube")
            for x in row(4, (length - 0.214) / 3):
                box((x, 0, 0.316), (0.227, 0.264, 0.821), wall_c, 0.019)
                box((x, 0, 0.714), (0.373, 0.348, 0.111), terracotta, 0.018)
    with at((0.833, 0.782, top + 0.174)):
        a, b = 5.864, 4.122
        level(
            a,
            b,
            0,
            3.054,
            wall_c,
            [
                [
                    slide_glass(-0.859, 2.32, 2.25, deep, "Slider", "Sundeck"),
                    hatch(1.567, 1.057, 0.746, 1.437, "slat", deep),
                ],
                simple_row([0], "leaf", deep, w=1.457),
                simple_row([-1.343, 1.288], "slat", deep, w=1.019),
                [hatch(0.023, 1.524, 0.961, 1.422, fg=deep)],
            ],
        )
        hip_roof(
            a, b, 3.054, 1.228, terracotta, 0.065, 0.357, creamery, "tile", "VillaTop"
        )
        coalstack((1.787, 0.986, 3.297), 1.838, wall_c, n=2)
        pullout((-0.837, -b * 0.5 - 0.071, 2.61), 3.156, 1.02, deep, foam, 9, 0.367)
        for j in range(3):
            garden_pot(-3.723, j - 1.636, 0, coast_red, 0.496 - 0.074 * (j % 2))
    pullout((-1.034, -d * 0.5 - 0.038, 2.793), 2.92, 1.23, deep, creamery, 9, 0.341)
    with at((w * 0.5, -0.051, 0), rot=(0, 0, P * 0.5)):
        arbor(O, 1.419, 3.697, drift)
    for x in (-2.411, 0.394):
        garden_pot(x, -d * 0.5 - 0.581, 0, terracotta, 0.429)
    for s in sides:
        downspout(4.02 * s, d * 0.5 + 0.193, top, -s * 0.204, -0.385)


def cabana():
    edit(
        "Cut a real dressing-room door beneath a curved sun fan. Painted alternating boards, hung a life ring and set a slatted rear shade over a changing bench. Cut the sand steps and built an outside shower with a drain grate."
    )
    w, d = 3.199, 3.774
    pale = "8ecac8"
    plinth(w + 0.381, d + 1.617, 0.249, drift)
    for x in row(14, 0.247):
        box((x, 0, 0.274), (0.241, d + 1.641, 0.057), stain(pitchpine), 0.002)
    level(
        w,
        d,
        0.302,
        2.786,
        board(pale),
        [
            [entry(0, 1.317, c=naval, stepstone=False, number="9")],
            [hatch(0.664, 1.433, 1.91, 0.567, fg=foam, rows=1)],
            [],
            [hatch(0.226, 1.773, 1.916, 0.573, fg=foam, cols=3, rows=1)],
        ],
        foam,
    )
    for i, l in four_sides(w, d):
        for x in row(13, l / 13):
            if i == 0 and abs(x) < 0.818:
                continue
            h = 1.796 if i % 2 else 2.781
            box((x, -0.089, h * 0.5 + 0.3), (0.112, 0.032, h), foam, 0.003)
        if i:
            box((0, -0.073, 0.421), (l + 0.221, 0.16, 0.191), foam, 0.014)
        else:
            for s in sides:
                box((s * 1.198, -0.073, 0.421), (1.001, 0.16, 0.191), foam, 0.014)
    gable(w, d, 3.088, 1.338, board(pale), "db5541", True, foam, None, 0.318)
    with at((0, -d * 0.5 - 0.127, 3.494)):
        disk(O, 0.387, 0.127, quartz, n=19)
        for j in range(9):
            with at(rot=(0, T * j / 9, 0)):
                box((0, 0, 0.452), (0.067, 0.087, 0.222), saffron, 0.009)
        disk((0, -0.066, 0), 0.304, 0.084, signal, n=21, b=0.026)
    with at((0, -d * 0.5 - 0.827, 0)):
        box((0, -0.234, 0.083), (1.938, 0.452, 0.166), larch, 0.019)
        for t in sides:
            box((t * 0.879, -0.202, 0.143), (0.142, 0.479, 0.086), foam, 0.012)
    with at((0, d * 0.5, 0), rot=(0, 0, P)):
        with at((0, 0.054, 2.222), (0.321, 0, 0), scale=(1, -1, 1)):
            roof_pane(3.313, 1.126, naval, "seam", creamery)
        for t in sides:
            box((t * 0.998, -0.358, 0.522), (0.161, 0.417, 0.469), foam, 0.009)
            beam(
                (t * 1.319, -0.064, 1.38),
                (t * 1.319, -0.827, 1.957),
                0.111,
                foam,
                0.009,
            )
        for q in row(4, 0.115):
            box((0, -0.391 + q, 0.741), (2.537, 0.105, 0.089), pitchpine, 0.009)
        buoy((0.023, -0.203, 1.434), F, 0.549)
    with at((w * 0.5, -0.584, 0), rot=(0, 0, P * 0.5)):
        box((0, -0.934, 0.081), (1.181, 1.378, 0.162), sillstone, 0.019)
        for j in row(10, 0.111):
            box((j, -0.939, 0.188), (0.097, 1.268, 0.063), stain(larch), 0.003)
        tube(
            [
                (0, -0.362, 0.202),
                (0, -0.362, 2.251),
                (0, -0.444, 2.398),
                (0, -1.081, 2.398),
                (0, -1.194, 2.277),
            ],
            0.033,
            brass,
        )
        cyl((0, -1.193, 2.24), 0.154, 0.108, tin, n=13, r2=0.057)
        disk((0, -0.372, 1.081), 0.053, 0.377, tin, n=10)
        with part("Tap", (0, -0.613, 1.081)):
            handwheel((0, -0.613, 1.081), 0.16, petrol, F, 4)
        oblique("Tap", F, [0, 180])
        socket("Shower", (0, -1.191, 2.183))


def boat_shed():
    edit(
        "Laid out the long shed around the trailed fishing boat and its towing vehicle. Set daylight bands between the posts, opened the back for the mechanic and gave the launch door its own returning track and eighteen folding sections."
    )
    w, d, z, h = 10.239, 16.534, 0.081, 6.891
    wall = board("3f8198")
    plinth(w, d, z)
    side = [hatch(x, 2.226, 2.718, 2.423, cols=3, fg=foam) for x in row(5, 3.157)]
    back = [
        entry(2.731, 1.409, c=naval, key="Rear", stepstone=False),
        strip_window(-1.437, 4.76, 1.618, 2.121, foam, 5),
    ]
    level(
        w,
        d,
        z,
        h,
        wall,
        [
            [
                sectional(
                    0,
                    6.688,
                    5.264,
                    coast_red,
                    depth=8.652,
                    n=18,
                    radius=0.729,
                    port="Entry",
                )
            ],
            side,
            back,
            side,
        ],
        foam,
        naval,
    )
    for i, l in four_sides(w, d):
        if i % 2:
            for x in row(6, 3.157):
                box((x, 0, h * 0.5), (0.183, 0.372, h + 0.112), foam, 0.019)
                for t in sides:
                    beam(
                        (x, 0.083, 5.513),
                        (x + t * 1.106, 0.083, 6.671),
                        0.134,
                        foam,
                        0.013,
                    )
            for b in (0.528, 2.474, 5.386):
                box((0, -0.071, b), (l, 0.16, 0.119), naval, 0.009)
        else:
            for s in sides:
                for j in range(4):
                    box(
                        (s * (3.882 + j * 0.264), -0.104, 3.297),
                        (0.074, 0.079, 6.579),
                        wall,
                        0.004,
                    )
        box((0, 0, h - 0.058), (l + 0.283, 0.351, 0.306), foam, 0.021)
    with at((0, -d * 0.5, z)):
        enamel((0, -0.135, 6.069), "BOAT YARD", 0.711, foam, depth=0.096, width=6.825)
        for s in sides:
            buoy((s * 4.253, -0.234, 2.686), F, 0.681)
            bollard((s * 3.724, -1.047, -z))
            downspout(s * 4.916, -0.243, 6.749, 0.489 * s, 0.169)
        for t in sides:
            x = 2.787 * t
            box((x, d * 0.49, 0.007), (0.128, d - 0.733, 0.016), "bdb087", 0)
            for y in (3.515, 12.43):
                box((x, y, 0.009), (0.792, 0.102, 0.021), "bdb087", 0)
        socket("TowPosition", (0, 5.427, 0))
    gable(w, d, z + h, 3.131, wall, "a83b2e", True, foam, "round", 0.619, "rooflight")
    for y in (-4.577, 4.577):
        with at((0, y, z + h + 2.673)):
            box((0, 0, 0.378), (1.459, 1.977, 1.396), naval, 0.013)
            for t in range(4):
                box((0, 0, 0.521 + t * 0.144), (1.604, 2.126, 0.069), foam, 0.007)
            with at((0, 0, 1.079)):
                gable_roof(2.375, 1.922, 0.422, coast_red, "seam", foam)


def longboard(p, angle, c, special, h=2.744):
    with at(p, rot=(0, angle, 0), scale=h):
        strips = []
        for j in range(19):
            u = j / 18
            z = 0.5 - 0.5 * cos(u * P)
            r = 0.009 + 0.118 * sin(P * z) ** 0.47 * (0.95 + 0.093 * cos(2 * P * z))
            q = (z - 0.441) ** 2 * 0.139
            strips.append([(r * x, q + 0.018 * y, z) for x, y in circle(10)])
        skin(strips, gloss(c))
        for k in range(1, 17):
            a, b = [strips[j][7] for j in (k, k + 1)]
            stick((0, a[1], a[2]), (0, b[1], b[2]), 0.006, foam, n=6)
        for s in sides:
            poly(
                [(s * 0.084, 0.622), (s * 0.081, 0.659), (0, 0.576), (0, 0.521)],
                0.017,
                0.009,
                special,
                F,
            )
        with at(rot=(0, 0, P * 0.5)):
            poly(
                [(0.028, 0.078), (0.096, 0.059), (0.082, 0.099), (0.019, 0.201)],
                0,
                0.013,
                special,
                F,
            )


def surf_school():
    edit(
        "Opened a hire counter below a long scalloped shade. Shaped five laminated boards with fins and deck stripes, made space for them on a stepped rack and put a rope rail on the sun porch. The door swings clear of the rack."
    )
    w, d = 9.817, 6.816
    wall = board("f3cc73")
    deck = 0.351
    sea = board("278790")
    plinth(w + 0.537, d + 2.417, deck - 0.071, drift)
    for x in row(41, 0.252):
        box((x, 0, deck - 0.038), (0.245, d + 2.416, 0.076), stain(pitchpine), 0.004)
    side = [hatch(x, 1.431, 1.111, 1.529, "shut", sea) for x in (-1.738, 1.738)]
    face = [
        entry(-0.779, 1.424, c=sea, number="5", stepstone=False),
        hatch(-3.226, 2.117, 1.13, 1.423, fg=sea, cols=3),
    ]
    level(
        w,
        d,
        deck,
        3.882,
        wall,
        [
            face,
            side,
            [
                slide_glass(0, 3.117, 2.43, sea, "Patio", "Deck"),
                hatch(-3.244, 1.826, 1.106, 1.499, fg=sea),
                hatch(3.244, 1.826, 1.106, 1.499, fg=sea),
            ],
            side,
        ],
        sea,
        sea,
    )
    hip_roof(w, d, deck + 3.882, 1.782, "dc753e", 0.167, 0.573, foam, "metal")
    with at((0, -d * 0.5, deck)):
        pullout((0, -0.092, 3.101), 10.397, 1.766, "e05640", foam, 13, 0.376)
        box((-3.224, -0.402, 1.119), (2.482, 0.699, 0.113), sea, 0.021)
        for x in (-3.997, -2.154):
            beam((x, -0.514, 1.065), (x, -0.094, 0.54), 0.112, sea, 0.009)
        box((0.017, -0.142, 3.54), (6.072, 0.247, 0.812), sea, 0.068)
        enamel((0.016, -0.28, 3.529), "SURF CLUB", 0.536, creamery, width=5.31)
        for s in sides:
            box((s * 4.821, -0.981, 1.362), (0.134, 0.148, 2.773), sea, 0.016)
        with at((2.46, 0, 0)):
            for t in sides:
                box((t * 1.703, -0.411, 0.543), (0.122, 0.321, 1.129), sea, 0.012)
            for j in (0.181, 0.998):
                box((0, -0.291, j), (3.523, 0.144, 0.096), sea, 0.017)
            box((0, -0.525, 0.066), (3.824, 0.534, 0.132), sea, 0.017)
            for i, c in enumerate(["cb4935", "f5bb35", "e8eedc", "51abc1", "2f566f"]):
                x = -1.129 + i * 0.584
                longboard(
                    (x, -0.543, 0.112),
                    -0.103 + i * 0.046,
                    c,
                    "dc5441" if i == 2 else creamery,
                    2.143 + 0.25 * (i % 3),
                )
                box((x - 0.279, -0.441, 0.998), (0.052, 0.421, 0.073), drift, 0.007)
        box((-0.78, -1.424, -0.26), (2.946, 0.508, 0.182), drift, 0.014)
    with at((0, d * 0.5 + 0.994, deck)):
        quay_ropes([(x, 0) for x in row(5, 2.419)], sea)
        for t in sides:
            with at((t * 2.871, -0.438, 0)):
                for j in row(3, 0.118):
                    box((0, j, 0.424), (2.313, 0.109, 0.086), sea, 0.01)
                for s in sides:
                    box((s * 0.863, 0, 0.197), (0.152, 0.353, 0.394), drift, 0.016)


def pier_hotel():
    edit(
        "Gave the hotel a covered arrival on the promenade with a glazed corner lounge, a mansard penthouse, striped blinds and three pairs of sea-view balconies. The entrance and the three balcony doors have independent travel."
    )
    w, d = 15.016, 9.361
    z = 0.166
    wall = "e7ab87"
    ink = board("24635e")
    lh = 3.103
    plinth(w, d)
    ground = 4.413
    xs = [-5.458, -2.738, 0, 2.738, 5.458]
    ends = [-2.86, 0, 2.86]
    face = [
        swing_pair(
            0,
            2.947,
            0,
            2.811,
            ink,
            key="Lobby",
            port="Entry",
            glass_band=True,
            kind="walk",
            depth=1.843,
        )
    ]
    face += [strip_window(s * 4.542, 4.693, 0.742, 2.197, ink, 4, True) for s in sides]
    flank = bays(ends, ink, 2.153, 0.72, 2.254, k=3)
    back = [
        entry(-5.441, c=ink, name="Cook", key="Kitchen"),
        *bays(xs[1:], ink, 1.723, 0.984, 1.893),
    ]
    level(w, d, z, ground - z, oyster, [face, flank, back, flank], ink, ink)
    with at((0, -d * 0.5, 0)):
        for s in sides:
            pullout((s * 4.776, -0.086, 3.293), 4.567, 1.151, ink, foam, 9, 0.308)
            with at((s * 2.051, -3.134, 0.02)):
                cyl((0, 0, 1.547), 0.095, 3.167, ink, n=10)
                for v in (0.279, 2.831):
                    cyl((0, 0, v), 0.158, 0.526, brass, n=13)
                garden_pot(s * 0.621, 0.067, -0.02, ink, 0.471)
        streamline((0, -1.798, 3.125), 5.261, 3.907, 0.611, 0.388, ink)
        for z0 in (3.151, 3.395):
            streamline((0, -1.805, z0), 5.307, 3.953, 0.611, 0.128, brass)
        for x in row(8, 0.617):
            cyl((x, -3.143, 3.079), 0.116, 0.155, "Effdc7a", n=12, b=0.032)
        enamel((0, -0.146, 3.806), "HOTEL PIER", 0.586, ink, width=6.759)
        socket("Drop", (0, -3.987, 0.012))
    for j in range(3):
        h = ground + lh * j
        slab(w + 0.258, d + 0.258, h, 0.209, oyster)
        face = [
            slide_glass(
                s * 5.263,
                2.649,
                2.326,
                ink,
                "Sea" + str(j) if s > 0 else None,
                "Suite" + str(j),
            )
            for s in sides
        ]
        face += bays(xs[1:-1], ink, 1.437, 0.696, 1.752, k=2)
        ends0 = bays(ends, ink, 1.443, 0.71, 1.699, row_index=j)
        level(
            w,
            d,
            h,
            lh,
            wall,
            [face, ends0, bays(xs, ink, 1.419, 0.713, 1.786, row_index=j), ends0],
            oyster,
        )
        with at((0, -d * 0.5, h)):
            for s in sides:
                curve_balcony((s * 5.263, -0.006, -0.033), 3.392, 1.532, ink, oyster)
                box((s * 3.349, -0.011, 1.536), (0.248, 0.344, 3.086), oyster, 0.013)
            if j == 2:
                for x in xs[1:-1]:
                    pullout((x, -0.137, 2.733), 1.964, 0.944, ink, creamery, 5, 0.246)
    top = ground + lh * 3
    hip_roof(w, d, top, 2.284, "536279", 0.587, 0.452, oyster, "metal")
    for s in sides:
        for x in row(3, 3.718):
            with at((x, s * 3.886, top + 0.337), rot=(0, 0, P if s == 1 else 0)):
                dormer_head(O, 1.71, 1.386, 0.562, 1.426, oyster, "3f4e68", ink)
        coalstack((s * 5.918, 0, top + 0.508), 2.757, "a75a42", n=3)
    for t in sides:
        downspout(t * 6.936, d * 0.5 + 0.177, top, 0.066, -0.361)


def lighthouse_keeper():
    edit(
        "Turned a tapered striped light tower with inset landings beside a red-trimmed keeper's house. Built a Fresnel drum, lens hood, service gallery and a driven beacon carrying both the lamp and aiming point. A rear door and two flues complete the cottage."
    )
    w, d = 7.298, 5.656
    red = board("b33727")
    plaster_c = "f9edcf"
    with at((-1.793, -0.363, 0)):
        plinth(w, d)
        face = [
            entry(-0.311, 1.356, c=red, number="1"),
            hatch(-2.373, 1.153, 0.889, 1.518, "shut", red, fg=red),
            hatch(1.931, 1.432, 0.889, 1.518, "leaf", red),
        ]
        level(
            w,
            d,
            floor0,
            3.497,
            plaster_c,
            [
                face,
                [],
                [
                    entry(1.123, 1.347, c=red, name="Back", key="Rear"),
                    hatch(-1.586, 1.216, 0.91, 1.416, fg=red),
                ],
                simple_row([-1.347, 1.347], "plain", red, w=1.539, fg=red),
            ],
            sockle=red,
        )
        hip_roof(w, d, 3.663, 1.817, "384859", 0.167, 0.427, foam, "metal")
        coalstack((-2.321, 0.612, 3.826), 2.402, "a9452f", n=2)
        ridge_porch(
            (-0.311, -d * 0.5 + 0.047, 0.031),
            2.283,
            1.013,
            2.786,
            red,
            roof_slate,
            0.583,
            False,
        )
        for s in sides:
            garden_pot(0.977 * s - 0.313, -d * 0.5 - 0.399, 0, naval, 0.322)
    with at((4.021, 1.114, 0)):
        high = 10.774
        cyl((0, 0, 0.361), 2.604, 0.722, basalt, n=32, b=0.048, r2=2.412)
        for i, c in enumerate([plaster_c, "cd432e", plaster_c, "cd432e", plaster_c]):
            r = 2.418 - 0.113 * i
            h = (high - 0.663) * 0.2
            z = 0.663 + h * i
            cyl((0, 0, z + h * 0.5), r, h + 0.005, c, n=32, r2=r - 0.113, b=0.0)
            with at((0, 0, z + h * 0.5), rot=(0, 0, -0.686 + i * 1.468)):
                box((0, -r + 0.136, 0), (0.871, 0.366, 1.476), tone(c, 0.768), 0.108)
                box((0, -r - 0.039, 0), (0.627, 0.146, 1.269), naval, 0.106)
                box((0, -r - 0.081, -0.647), (0.949, 0.274, 0.134), foam, 0.022)
                box((0, -r - 0.101, 0.12), (0.663, 0.082, 0.094), oyster, 0.016)
        with at((0, 0, high)):
            turned(
                O,
                [
                    (1.843, -0.476),
                    (2.136, -0.338),
                    (2.317, -0.067),
                    (2.675, -0.034),
                    (2.691, 0.184),
                ],
                iron,
                32,
            )
            for j in range(20):
                with at(rot=(0, 0, T * j / 20)):
                    cyl((0, -2.583, 0.731), 0.047, 1.153, gun, n=7, b=0.0)
                    if j % 2:
                        beam((0, -1.8, -0.651), (0, -2.541, -0.019), 0.107, gun, 0.012)
            for v in [0.344, 0.832, 1.312]:
                ring((0, 0, v), 2.581, 0.044 if v < 1 else 0.068, gun, Z, n=40, k=6)
            cyl((0, 0, 0.422), 1.402, 0.532, iron, n=24)
            cyl((0, 0, 0.72), 1.525, 0.213, brass, n=24)
            cyl((0, 0, 2.963), 1.512, 0.146, gun, n=24)
            for i in range(10):
                with at(rot=(0, 0, T * (i + 0.5) / 10)):
                    cyl((0, -1.385, 1.871), 0.057, 2.288, gun, n=9)
                    box(
                        (0.408, -1.262, 1.874),
                        (0.848, 0.034, 2.208),
                        "T8ac1bf",
                        0.003,
                        (0, 0, P / 10),
                    )
            with part("Beacon", (0, 0, 1.858)), at((0, 0, 1.858)):
                cyl((0, 0, -0.694), 0.291, 0.666, tin, n=18)
                turned(
                    (0, 0, 0.019),
                    [
                        (0.183, -0.617),
                        (0.523, -0.514),
                        (0.748, -0.21),
                        (0.831, 0.214),
                        (0.837, 0.418),
                        (0.779, 0.514),
                        (0.712, 0.172),
                        (0.421, -0.328),
                    ],
                    brass,
                    24,
                    rot=axes(F),
                )
                with part("Bulb"):
                    disk((0, -0.461, 0), 0.73, 0.168, "Effca58", n=28, b=0.051)
                    for t in range(5):
                        ring(
                            (0, -0.54, 0),
                            0.128 + 0.132 * t,
                            0.072,
                            "Effeb97",
                            F,
                            n=26,
                            k=6,
                        )
                    ell((0, -0.578, 0), (0.173, 0.098, 0.173), "Effffff", n=13)
                socket("Light", (0, -0.701, 0))
                socket("Aim", (0, -1.26, -0.058))
            motion("Beacon", "y")
            note(
                luminaire=dict(
                    range=120, energy=8, cone=12, color="ffda93", source="Bulb"
                )
            )
            turned(
                O,
                [
                    (1.694, 3.042),
                    (1.761, 3.134),
                    (1.704, 3.214),
                    (1.348, 3.612),
                    (0.654, 3.941),
                    (0.216, 3.99),
                    (0.138, 4.226),
                ],
                coast_red,
                24,
            )
            ell((0, 0, 4.329), 0.202, brass, n=14)
            cyl((0, 0, 4.866), 0.048, 1.158, brass, n=8)
            socket("Gallery", (0, -2.008, 0.188))


def drying_net(p, width, h, col):
    """A pair of catenaries, with the lower one hanging fuller."""
    with at(p):

        def strand(f, v):
            k = 4 * f * (1 - f)
            return (
                (f - 0.5) * width,
                -0.134 - 0.223 * k - 0.217 * v * k,
                -0.27 * k - (0.72 + 0.28 * k) * v * h,
            )

        for index in range(14):
            tube([strand(index / 13, v * 0.125) for v in range(9)], 0.012, col, n=5)
        for j in range(9):
            tube(
                [strand(i / 13, j * 0.125) for i in range(14)],
                0.021 if j in [0, 8] else 0.012,
                col,
                n=5,
            )
        for i in (0, 13):
            box(
                (strand(i / 13, 0)[0], -0.116, -0.046),
                (0.107, 0.319, 0.096),
                iron,
                0.005,
            )
        for i in range(1, 13, 2):
            with at(strand(i / 13, 0), rot=(0, -0.272 * (i - 6) / 6, 0)):
                cyl(O, 0.108, 0.233, signal, X, n=10, b=0.032)
                cyl(O, 0.111, 0.087, quartz, X, n=10)
        for i in range(2, 13, 3):
            ell(strand(i / 13, 1), (0.064, 0.064, 0.117), iron, n=7, m=4)


def net_loft():
    edit(
        "Hung weighted nets on drying pegs and lifted the loft on a braced jetty. The lower double doors open for baskets. The upper bay has its own pulley, line and hook with more than five metres of free travel."
    )
    jetty(10.987, 15.06, (4, 5))
    w, d = 8.388, 9.996
    h = 6.996
    c = board("357484")
    z = 0.086
    with at((-0.233, 1.248, 0)):
        plinth(w, d, z, drift)
        face = [
            swing_pair(
                0,
                3.452,
                0,
                3.106,
                naval,
                foam,
                "Gate",
                "Entry",
                depth=2.167,
                kind="cart",
            ),
            swing_pair(
                0,
                2.522,
                3.447,
                2.792,
                foam,
                drift,
                "Loft",
                "Gallery",
                depth=2.124,
                kind="loft",
            ),
        ]
        for x in (-2.876, 2.876):
            face.append(hatch(x, 1.082, 4.131, 1.814, fg=foam))
        side = simple_row([-3.321, 0, 3.321], "plain", naval, 1.673, 4.547, 1.482)
        back = [entry(0.247, 1.343, c=naval, name="Back", key="Rear", stepstone=False)]
        back += bays([-2.181, 2.181], foam, 1.746, 3.749, 1.991)
        level(w, d, z, h, c, [face, side, back, side], drift, drift)
        slab(w - 0.26, d - 0.271, 3.533, 0.197, drift)
        for j, l in four_sides(w, d):
            box((0, -0.084, 3.437), (l + 0.183, 0.147, 0.156), drift, 0.009)
            if j % 2:
                for x in row(2, 4.706):
                    drying_net(
                        (x, -0.041, 2.816),
                        3.664,
                        1.987,
                        hemp_tan if x > 0 else "6bb7a8",
                    )
                    for s in sides:
                        box(
                            (x + s * 1.83, -0.119, 1.819),
                            (0.149, 0.142, 3.177),
                            drift,
                            0.006,
                        )
                for x in row(2, 3.32):
                    box((x, -0.071, 5.479), (0.082, 0.125, 2.922), foam, 0.009)
            if j == 2:
                for s in sides:
                    lobster_pot((s * 2.557, -0.733, 0.001), 0.087 * s)
        gable(w, d, h + z, 2.769, c, "724236", True, foam, None, 0.515, "seam")
        with at((0, -d * 0.5, 0)):
            box((-0.519, -1.262, 8.503), (0.411, 3.902, 0.347), drift, 0.028)
            for s in sides:
                beam(
                    (s * 2.142, -0.086, 6.107),
                    (-0.519 + s * 0.079, -2.279, 8.422),
                    0.171,
                    drift,
                    0.011,
                )
            goods_hoist((-0.519, -2.791, 7.452), 6.576)
            for x in (-2.961, 2.961):
                with at((x, -0.266, 1.868)):
                    buoy(O, F, 0.61)
    for t in sides:
        quay_ropes(
            [
                (t * 3.187, -7.326),
                (t * 5.217, -7.326),
                (t * 5.217, -4.217),
                (t * 5.217, -2.911),
            ]
        )
        tied_bitt((t * 3.631, -6.481, 0.001), 0.261)
    lobster_pot((2.868, -4.934, 0), 0.348)
