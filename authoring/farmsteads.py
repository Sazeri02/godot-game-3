"""Dairy valley. Heavy timber frames, wide working thresholds, pressed roofs and galvanized plant."""

from masonry import *

oxide = board("a74030")
barn_red = board("bb3e2e")
stable = board("a0562d")
dairy = board("3f8177")
marine = "M47687e"
milk = "ece4be"


def beams_at(w, d, z, every=3.55):
    n = max(2, round(d / every))
    for y in row(n + 1, (d - 0.134) / n):
        box((0, y, z - 0.17), (w, 0.203, 0.258), firbeam, 0.014)
        for s in sides:
            beam(
                ((w * 0.5 - 0.148) * s, y, z - 1.236),
                ((w * 0.5 - 1.363) * s, y, z - 0.214),
                0.141,
                pitchpine,
                0.011,
            )
            box(
                ((w * 0.5 - 0.148) * s, y, z * 0.5),
                (0.207, 0.218, z - 0.099),
                firbeam,
                0.017,
            )


def gambrel_roof(w, d, z, r, siding, roof, frame=trim, port=None):
    x1 = w * 0.5
    x2 = w * 0.337
    h = 0.658 * r
    outline = [(-x1, -0.012), (-x1, z * 0), (-x2, h), (0, r), (x2, h), (x1, -0.012)]
    with at((0, 0, z)):
        for s in sides:
            with at((0, s * 0.5 * d, 0), rot=(0, 0, 0 if s == -1 else P)):
                if s < 0 and port:
                    cut = port[2] + port[3] + 0.071
                    xx = x1 - (x1 - x2) * cut / h
                    assert cut < h
                    bond(xx * 2, cut, [port], siding)
                    for t in sides:
                        poly(
                            [(t * (xx - 0.016), 0), (t * x1, 0), (t * xx, cut)],
                            0.003,
                            0.175,
                            siding,
                            F,
                        )
                    poly(
                        [(-xx, cut), (-x2, h), (0, r), (x2, h), (xx, cut)],
                        0,
                        0.174,
                        siding,
                        F,
                    )
                else:
                    poly(
                        [(-x1, -0.012), (-x2, h), (0, r), (x2, h), (x1, -0.012)],
                        0,
                        0.174,
                        siding,
                        F,
                    )
                    round_window(0, h * 0.671, h * 0.253, frame)
                box((0, -0.11, 0.002), (w + 0.171, 0.204, 0.181), frame, 0.012)
                for u in sides:
                    beam((u * x2, -0.1, h), (0, -0.1, r), 0.145, frame, 0.009)
        with part("Roof", (0, 0, r)):
            for s in sides:
                with at(scale=(s, 1, 1)):
                    for t, base, high, run, rise in [
                        (0, 0, r, x2, r - h),
                        (1, x2, h, x1 - x2, h),
                    ]:
                        pitch = atan2(rise, run)
                        with at((base, 0, high), rot=(0, pitch, 0)), at(
                            rot=(0, 0, -P / 2)
                        ):
                            roof_pane(
                                d + 0.9,
                                hypot(run, rise) + (0.4 if t else 0.065),
                                roof,
                                "seam",
                                frame,
                            )
                    tube(
                        [
                            (x2 + 0.067, -d * 0.5 - 0.538, h + 0.091),
                            (x2 + 0.067, d * 0.5 + 0.538, h + 0.091),
                        ],
                        0.114,
                        tone(roof, 1.108),
                        n=9,
                    )
            with at(rot=(0, 0, P / 2)):
                ridge_tiles(d + 0.905, r + 0.105, roof, False)
            socket("Ridge", (0, 0, r + 0.266))


def cupola(p, w, h, c=oldwhite, cap=roofred):
    with at(p):
        box((0, 0, 0.222), (w, w, 0.444), c, 0.02)
        for j, l in four_sides(w, w):
            box((0, 0, h * 0.62), (l - 0.107, 0.036, h * 0.731), ink, 0)
            for t in sides:
                box((t * l * 0.451, 0, h * 0.632), (0.13, 0.139, h * 0.86), c, 0.008)
            for j in row(7, 0.104 * h):
                box(
                    (0, -0.06, h * 0.626 + j),
                    (0.837 * l, 0.113, 0.101 * h),
                    c,
                    0.005,
                    (0.372, 0, 0),
                )
        hip_roof(w, w, h, h * 0.42, cap, 0.064, 0.163, c, "metal", name=None)
        ell((0, 0, h * 1.44 + 0.188), 0.136, brass, n=10, m=5)
        cyl((0, 0, h * 1.44 + 0.444), 0.059, 0.555, brass, n=8, r2=0.017)


def climbing_ladder(p, h, c=steel, w=0.583, cage=True):
    with at(p):
        for s in sides:
            x = w * 0.5 * s
            tube(
                [
                    (x, 0, 0.157),
                    (x, 0, h + 0.344),
                    (x, 0.119, h + 0.511),
                    (x, 0.385, h + 0.523),
                    (x, 0.557, h + 0.36),
                    (x, 0.557, h - 0.011),
                ],
                0.044,
                c,
                n=8,
            )
            for z in row(5, h * 0.2):
                beam((x, 0, h * 0.5 + z), (x, 0.413, h * 0.5 + z), 0.054, iron, 0.006)
        n = round(h / 0.313)
        for z in row(n, (h - 0.147) / n):
            stick((-w * 0.5, 0, z + h * 0.5), (w * 0.5, 0, z + h * 0.5), 0.031, c, n=8)
        if cage and h > 4:
            for j in range(4):
                z = 2.581 + (h - 2.584) * j / 3
                arc((0, 0.032, z), w * 0.715, 0.033, c, P, T, Z, n=13, k=6)
                box((0, 0, z), (w * 1.465, 0.056, 0.053), c, 0)
            for a in (P * 1.25, P * 1.5, P * 1.75):
                cyl(
                    (w * 0.715 * cos(a), 0.032 + w * 0.715 * sin(a), (2.58 + h) * 0.5),
                    0.022,
                    h - 2.58,
                    c,
                    n=7,
                    b=0,
                )


def grain_bin(p, r, h, c, roof=tin, ladder=True):
    with at(p):
        cyl((0, 0, 0.14), r + 0.213, 0.28, "9f9687", n=25, b=0.032)
        cyl((0, 0, h * 0.5), r, h, c, n=30, b=0.035)
        lathe(
            (0, 0, h - 0.031),
            [
                (r + 0.038, 0),
                (r + 0.038, 0.117),
                (0.984 * r, 0.26 * r),
                (0.814 * r, 0.518 * r),
                (0.538 * r, 0.692 * r),
                (0.228 * r, 0.797 * r),
                (0.182 * r, 0.831 * r),
            ],
            roof,
            30,
        )
        for z in row(6, (h - 0.706) / 5):
            cyl((0, 0, h * 0.5 + 0.182 + z), r + 0.046, 0.093, steel, n=30, b=0.006)
            cyl((0, 0, h * 0.5 + 0.136 + z), r + 0.041, 0.018, iron, n=30, b=0)
        for x, y in circle(24):
            stick(
                ((r + 0.014) * x, (r + 0.014) * y, 0.313),
                ((r + 0.014) * x, (r + 0.014) * y, h - 0.073),
                0.021,
                tone(c, 1.2),
                n=5,
            )
        cyl((0, 0, h + 0.833 * r), 0.292 * r, 0.13, iron, n=17)
        cyl((0, 0, h + 0.903 * r), 0.337 * r, 0.136, roof, n=17, r2=0.19)
        with at((0, -r - 0.062, 0.482)):
            box((0, 0, 0.416), (0.782, 0.13, 0.863), tone(c, 0.847), 0.027)
            box((0, -0.067, 0.416), (0.66, 0.088, 0.742), c, 0.013)
            for t in sides:
                box((t * 0.432, -0.051, 0.461), (0.133, 0.116, 0.051), iron, 0.006)
            box((0.126, -0.126, 0.411), (0.31, 0.082, 0.092), brass, 0.009)
        if ladder:
            with at(rot=(0, 0, P * 0.237)):
                climbing_ladder((0, -r - 0.278, 0), h + 0.057, tin, 0.534, h > 6.2)


def loft_barn():
    edit(
        "Built a two-stage gambrel with boxed eaves and a louvred ventilator. The loft has its own delivery doors, a tackle beam and fixed hook, and the lower team doors open onto a wagon floor."
    )
    w, d = 9.02, 13.4
    h = 4.725
    z = 0.071 + h
    plinth(w, d, 0.071, "948b7c")
    front = [
        swing_pair(0, 4.471, 0, 4.056, barn_red, oldwhite, port="Entry", depth=3.686),
        *simple_row([-3.337, 3.337], "plain", fg=oldwhite, w=1.118, b=1.336, h=1.574),
    ]
    side = simple_row(
        [-4.913, -1.681, 1.681, 4.913], "plain", w=1.191, b=1.414, h=1.673
    )
    level(
        w,
        d,
        0.071,
        h,
        oxide,
        [
            front,
            side,
            [
                swing_pair(
                    0, 3.601, 0, 3.708, oxide, oldwhite, "BackGate", "Exit", True, 3
                ),
                *simple_row([-3.22, 3.22], w=1.186, b=1.388, h=1.567),
            ],
            side,
        ],
        oldwhite,
        sockle="968679",
    )
    for j, l in four_sides(w, d):
        for x in row(32 if j % 2 else 21, l / (32 if j % 2 else 21)):
            if j % 2:
                if min(abs(x - p[0]) for p in side) < 0.743:
                    continue
            elif abs(x) < 2.479 or abs(abs(x) - 3.307) < 0.761:
                continue
            box((x, -0.088, 2.585), (0.071, 0.09, 3.963), stain(oxide), 0)
    beams_at(w, d, z)
    slab(w, d, z, 0.159, larch)
    port = swing_pair(
        0,
        2.702,
        0.144,
        2.152,
        barn_red,
        oldwhite,
        "Hay",
        "Loft",
        False,
        2,
        2.014,
        1.971,
        "loft",
    )
    gambrel_roof(w, d, z, 3.974, barn_red, "446080", oldwhite, port)
    cupola((0, -0.421, z + 3.907), 1.561, 1.53, oldwhite, roofred)
    with at((0, -d * 0.5, z + 2.713)):
        box((0, -0.662, 0), (0.19, 2.053, 0.252), firbeam, 0.013)
        beam((0, 0, 0.762), (0, -1.571, 0.071), 0.139, pitchpine, 0.012)
        disk((0, -1.502, -0.177), 0.176, 0.177, iron, X, n=12)
        disk((0, -1.502, -0.177), 0.06, 0.22, brass, X, n=10)
        tube(
            [
                (0, -1.656, -0.177),
                (0, -1.656, -0.751),
                (0, -1.597, -0.84),
                (0, -1.503, -0.838),
                (0, -1.453, -0.746),
            ],
            0.031,
            iron,
            n=8,
        )
        socket("Hoist", (0, -1.558, -0.831))
    socket("Park", (0, 0, 0.0718))


def valley_dairy():
    edit(
        "Formed a whitewashed cattle hall around the central milk-cart passage. Fitted the tank with its own access ladder and transfer pipe, and tucked a pair of milk cans beneath the striped entrance."
    )
    w, d = 8.8, 10.294
    h = 4.317
    plinth(w, d, 0.071, basalt)
    front = [
        swing_pair(0, 4.15, 0, 3.678, stable, oldwhite, port="Entry", glass_band=True),
        *simple_row([-3.229, 3.229], w=1.285, h=1.671, fg=dairy),
    ]
    level(
        w,
        d,
        0.071,
        h,
        cottage_white,
        [
            front,
            [
                hatch(-3.311, 1.787, 1.33, 1.417, fg=dairy),
                hatch(2.921, 1.787, 1.33, 1.417, fg=dairy),
            ],
            [
                hatch(0, 3.897, 1.092, 1.911, fg=dairy, cols=6),
                entry(3.147, c=dairy, key="Back", name="BackDoor", stepstone=False),
            ],
            simple_row([-3.168, 0, 3.168], w=1.875, fg=dairy, cols=3),
        ],
        firbeam,
        sockle="ac9885",
    )
    z = 0.071 + h
    beams_at(w, d, z)
    gambrel_roof(w, d, z, 3.178, milk, "478c75", oldwhite)
    pullout((0, -d * 0.5 - 0.102, 3.959), 5.396, 1.242, dairy, trim, 15, 0.537)
    grain_bin((6.484, -0.664, 0), 1.766, 7.925, "377a91")
    tube(
        [
            (5.724, -2.088, 6.444),
            (5.51, -2.612, 6.444),
            (5.237, -2.766, 6.443),
            (5.193, -2.81, 6.211),
            (5.193, -2.81, 1.259),
            (5.067, -2.81, 1.119),
            (4.287, -2.81, 1.119),
        ],
        0.081,
        tin,
        n=9,
    )
    for x, y in [(-3.619, -5.794), (-3.069, -5.922)]:
        with at((x, y, 0)):
            lathe(
                O,
                [
                    (0.217, 0),
                    (0.25, 0.046),
                    (0.23, 0.079),
                    (0.23, 0.531),
                    (0.154, 0.679),
                    (0.161, 0.754),
                    (0.189, 0.764),
                    (0.186, 0.828),
                ],
                steel,
                14,
            )
            for s in sides:
                tube(
                    [
                        (s * 0.181, 0, 0.433),
                        (s * 0.288, 0, 0.441),
                        (s * 0.288, 0, 0.622),
                        (s * 0.167, 0, 0.645),
                    ],
                    0.023,
                    iron,
                    n=7,
                )
            box((0, 0, 0.839), (0.207, 0.047, 0.057), iron, 0.012)
    socket("Park", (0, 0, 0.0718))


def tractor_shed():
    edit(
        "Opened three full-depth tractor bays. The rafters meet at a raised ridge on king-post trusses. Stone shoes, numbered enamel plates and wheel stops mark the spaces on the concrete."
    )
    w, d, h = 12.6, 6.879, 4.138
    z = 0.056 + h
    plinth(w, d, 0.056, "9b9485")
    level(
        w,
        d,
        0.056,
        h,
        barn_red,
        [None, [], simple_row([-4.2, 0, 4.2], w=1.462, h=1.23, b=1.822, cols=3), []],
        sockle="928780",
    )
    for s in sides:
        with at((s * (w * 0.5 + 0.101), 0, 0.057), rot=(0, 0, s * P / 2)):
            stick_lines(-d * 0.5, d * 0.5, h - 0.186, depth=0.014, c=oxide)
    for x in row(4, 4.2):
        for s in sides:
            y = s * (d * 0.5 - 0.031)
            box((x, y, h * 0.5), (0.234, 0.237, h), firbeam, 0.017)
            box((x, y, 0.306), (0.419, 0.397, 0.611), basalt, 0.036)
            box((x, y, 0.643), (0.286, 0.31, 0.113), iron, 0.011)
            for t in sides:
                if abs(x + t * 1.04) < w * 0.5:
                    beam(
                        (x, y, z - 0.885),
                        (x + t * 0.861, y, z - 0.111),
                        0.147,
                        stain(pitchpine),
                        0.013,
                    )
        box((x, 0, z - 0.129), (0.282, d + 0.136, 0.258), firbeam, 0.016)
        for s in sides:
            beam((x, 0, z + 1.816), (x, s * d * 0.5, z - 0.103), 0.165, firbeam, 0.013)
        box((x, 0, z + 0.816), (0.155, 0.144, 1.886), firbeam, 0.011)
    box((0, -d * 0.5, z - 0.253), (w + 0.16, 0.234, 0.439), firbeam, 0.021)
    for j, x in enumerate(row(3, 4.2)):
        key = "Service_" + str(j)
        socket(key, (x, -d * 0.5 - 0.05, 0.056))
        route_mark(key, 3.073, 3.36, "vehicle", (x, -d * 0.5, 0.094), length=4.264)
        box((x, -d * 0.5 - 0.636, z - 0.397), (0.931, 0.127, 0.574), dairy, 0.023)
        for s in sides:
            box(
                (x + 0.331 * s, -d * 0.5 - 0.36, z - 0.298),
                (0.076, 0.554, 0.124),
                iron,
                0.008,
            )
        digits((x, -d * 0.5 - 0.704, z - 0.39), str(j + 1), 0.39, ivory)
        for t in sides:
            box((x + 0.786 * t, 2.918, 0.176), (0.771, 0.217, 0.247), basalt, 0.048)
            box((x + 1.711 * t, -0.188, 0.059), (0.086, 5.978, 0.008), "f6d46d", 0)
    gable(
        w,
        d,
        z,
        1.97,
        barn_red,
        shale,
        front=False,
        profile="rooflight",
        rim=oldwhite,
        ends="slats",
    )


def field_gate(x, w, h, c=stable, trim_c=oldwhite, key="Latch", mesh=False):
    """Single outward-swinging yard gate, suitable for a walkway or stall."""
    with at((x, 0, 0)):
        pin = (-w * 0.5, -0.156, h * 0.5)
        for z in (0.219, h - 0.214):
            box(
                (-w * 0.5 - 0.073, -0.124, z - 0.098),
                (0.222, 0.116, 0.074),
                iron,
                0.008,
            )
            cyl((pin[0], pin[1], z - 0.108), 0.046, 0.077, tin, n=8)
        with part(key, pin):
            width = w - 0.119
            if mesh:
                for j in row(5, h * 0.17):
                    box((0, 0, h * 0.5 + j), (width, 0.073, 0.079), c, 0.007)
            else:
                n = max(3, round(w / 0.263))
                for u in row(n, width / n):
                    box(
                        (u, 0, h * 0.5),
                        (width / n - 0.011, 0.097, h - 0.081),
                        stain(c),
                        0.007,
                    )
            for s in sides:
                box(
                    (s * (width * 0.5 - 0.059), -0.063, h * 0.5),
                    (0.126, 0.106, h - 0.074),
                    trim_c,
                    0.006,
                )
                box(
                    (0, -0.084, h * 0.5 + s * (h * 0.5 - 0.134)),
                    (width, 0.131, 0.119),
                    trim_c,
                    0.006,
                )
                beam(
                    (-0.416 * width, -0.078, 0.194 if s > 0 else h - 0.197),
                    (0.416 * width, -0.078, h - 0.197 if s > 0 else 0.194),
                    0.079,
                    trim_c,
                    0.004,
                )
            for z in (0.219, h - 0.214):
                cyl((pin[0], pin[1], z), 0.049, 0.103, iron, n=9)
                box((-w * 0.5 + 0.218, -0.137, z), (0.418, 0.068, 0.086), iron, 0.004)
            box(
                (w * 0.5 - 0.183, -0.172, h - 0.165),
                (0.179, 0.075, 0.113),
                brass,
                0.008,
            )
        motion(key, "y", [-92, 0])


def oak_cask(p, r=0.42, h=1.06, tap=False):
    with at(p):
        profile = [
            (0.806, 0),
            (0.886, 0.026),
            (0.964, 0.301),
            (1, 0.529),
            (0.969, 0.768),
            (0.864, 0.982),
            (0.82, 1),
            (0.739, 1),
            (0.738, 0.943),
        ]
        lathe(O, [(a * r, b * h) for a, b in profile], pitchpine, n=15)
        cyl((0, 0, h * 0.956), r * 0.756, h * 0.028, stain(stable), n=16, b=0)
        for a, b in ((0.91, 0.098), (0.994, 0.361), (0.998, 0.699), (0.925, 0.929)):
            cyl((0, 0, h * b), r * a, h * 0.064, tin, n=15, b=0.005)
        if tap:
            tube(
                [
                    (0, -r * 0.877, h * 0.269),
                    (0, -r * 1.231, h * 0.269),
                    (0, -r * 1.264, h * 0.184),
                ],
                r * 0.083,
                brass,
                n=7,
            )
            box((0, -r * 1.197, h * 0.307), (0.161, 0.04, 0.042), iron, 0.004)


def lambing_shed():
    edit(
        "Separated four lambing pens with swing gates, straw beds and narrow troughs. The open front has a deep green hood. Glazed slots above the back rails let daylight reach the floor."
    )
    w, d, h = 12.88, 7.414, 3.08
    plinth(w, d, 0.062, "97836b")
    with at((0, 0, 0.062)):
        lights = simple_row([-1.55, 1.54], w=1.323, h=1.13, b=1.297, fg=oldwhite)
        level(
            w,
            d,
            0,
            h,
            stable,
            [
                None,
                lights,
                simple_row(list(row(4, w / 4)), w=2.264, b=1.663, h=0.952, cols=3),
                lights,
            ],
            firbeam,
            sockle=True,
        )
        for i, x in enumerate(row(5, w / 4)):
            box((x, -d * 0.5, h * 0.5), (0.212, 0.242, h), firbeam, 0.014)
            box((x, -d * 0.5, 0.217), (0.287, 0.325, 0.441), basalt, 0.017)
            beam(
                (x, -d * 0.5, h - 0.892),
                (x, -d * 0.5 - 1.024, h - 0.599),
                0.126,
                firbeam,
                0.009,
            )
            if i in (0, 4):
                continue
            for j in range(3):
                box((x, 0, 0.384 * j + 0.364), (0.123, d, 0.177), pitchpine, 0.009)
                box((x, -0.461 + j * 1.99, 0.761), (0.19, 0.194, 1.526), firbeam, 0.013)
        for i, x in enumerate(row(4, w / 4)):
            with at((x, -d * 0.5, 0)):
                k = "Pen_" + str(i + 1)
                field_gate(0, w * 0.25 - 0.396, 1.288, stable, trim, k)
                socket(k, (0, -0.456, 0.012))
                route_mark(k, 1.951, 1.876, "stall", (0, 0, 0.037), k, -92, length=2.02)
                if i == 0:
                    socket("Entry", (0, -0.47, 0.004))
                box(
                    (0, -0.022, h - 0.376),
                    (w * 0.25, 0.196, 0.687),
                    board("9f572d"),
                    0.009,
                )
                box((0, -0.143, h - 0.42), (0.446, 0.078, 0.385), dairy, 0.008)
                digits((0, -0.19, h - 0.41), str(i + 1), 0.238, ivory)
                # Hay bed and zinc pans.
                for j in range(6):
                    ell(
                        (
                            rng().uniform(-0.84, 0.74),
                            rng().uniform(2.316, 4.646),
                            0.111,
                        ),
                        (0.71, 1.151, 0.207),
                        stain("d69a42", 0.111),
                        rot=(0, 0, j * 0.241),
                        n=7,
                        m=4,
                    )
                with at((0, d - 1.023, 0)):
                    for s in sides:
                        box((s * 0.916, 0, 0.217), (0.111, 0.72, 0.445), firbeam, 0.008)
                        box(
                            (0, 0.23 * s, 0.457),
                            (2.364, 0.11, 0.526),
                            tin,
                            0.007,
                            (-0.47 * s, 0, 0),
                        )
                    box((0, 0, 0.253), (2.356, 0.351, 0.081), iron, 0.006)
                    box((0, 0, 0.456), (2.241, 0.361, 0.041), "G68a1ba", 0)
    gable(
        w,
        d,
        h + 0.062,
        1.947,
        board("af5f35"),
        "935433",
        False,
        oldwhite,
        "struts",
        profile="seam",
    )
    with at((0, -d * 0.5, 3.005), (0.328, 0, 0), scale=(1, -1, 1)):
        roof_pane(w + 0.506, 1.246, verdigris, "seam", juniper)


def bin_tower():
    edit(
        "Fitted galvanized hoops and a ladder cage to the grain bin. The fixed transfer pipe ends above a trailer berth, where a separate cable-operated gate uncovers the discharge."
    )
    r, h = 1.956, 8.932
    grain_bin(O, r, h, "aa4b35", tin, True)
    # A gravity-feed downspout on two braces.
    for s in sides:
        beam(
            (-0.82 + s * 0.523, -1.42, 2.853),
            (-0.792 + s * 0.335, -3.11, 4.511),
            0.143,
            iron,
            0.008,
        )
    tube(
        [
            (-0.792, -1.517, 7.373),
            (-0.792, -2.377, 6.906),
            (-0.792, -3.236, 4.801),
            (-0.792, -3.236, 4.506),
        ],
        0.289,
        tin,
        n=14,
    )
    with at((-0.792, -3.236, 0)):
        box((0, 0, 4.313), (0.864, 0.886, 0.358), oxide, 0.019)
        box((0, 0, 4.132), (0.896, 0.842, 0.101), gun, 0.012)
        box((0, 0, 4.081), (0.563, 0.567, 0.027), ink, 0.004)
        for s in sides:
            box((-0.229, s * 0.381, 4.041), (1.674, 0.059, 0.089), iron, 0.006)
        with part("Feed", (0, 0, 4.027)):
            box((0, 0, 4.026), (0.766, 0.681, 0.072), gold, 0.011)
            box((-0.377, 0, 4.029), (0.056, 0.687, 0.072), brass, 0.008)
        motion("Feed", "x", [-0.654, 0], "slide")
        socket("Funnel", (0, 0, 3.963))
        socket("Trailer", (0, 0, 0))
    with at(rot=(0, 0, -0.878)):
        with at((0, -r - 0.122, 0)):
            box((0, 0.049, 1.139), (0.747, 0.331, 0.777), tin, 0.029)
            box((0, -0.145, 1.133), (0.638, 0.079, 0.656), "deb358", 0.022)
            digits((0, -0.192, 1.136), "09", 0.344, iron)


def malt_house():
    edit(
        "Rebuilt the oast around a round malt kiln. A long white timber cowl turns on the ridge bearing, with an open throat and weather tail. Brick corbels carry the eaves above two bands of narrow windows."
    )
    w, d, h = 6.51, 7.497, 4.476
    plinth(w, d, 0.082)
    level(
        w,
        d,
        0.082,
        h,
        "b8623f",
        [
            [
                swing_pair(
                    -0.116,
                    3.146,
                    0,
                    3.167,
                    stable,
                    oldwhite,
                    "Door",
                    "Entry",
                    False,
                    3,
                    2.871,
                    2.315,
                    "cart",
                ),
                hatch(-2.479, 0.864, 1.569, 1.356, "plain", cols=1),
            ],
            [hatch(-2.638, 1.137, 1.424, 1.632, "plain")],
            simple_row([-1.549, 1.434], "stone", h=1.628),
            simple_row([-2.212, 0, 2.161], h=1.761, w=1.19),
        ],
        firbeam,
        sockle="9c8579",
    )
    gable(
        w,
        d,
        h + 0.082,
        2.366,
        "ae5937",
        shale,
        rim=firbeam,
        ends="slats",
        profile="slate",
    )
    with at((4.278, 0.142, 0)):
        turret(
            O, 2.489, 7.13, "ad5233", oldwhite, 1.0, oldwhite, 12, 2, (8, 9, 10), False
        )
        for j in range(21):
            with at(rot=(0, 0, T * j / 21)):
                box(
                    (0, -2.486, 6.647),
                    (0.312, 0.278, 0.346),
                    stain("b45936", 0.122),
                    0.017,
                )
        cyl((0, 0, 7.128), 2.651, 0.187, sillstone, n=24, b=0.019)
        for j in range(9):
            a = j / 9
            b = (j + 1) / 9
            height = 2.553
            cyl(
                (0, 0, 7.192 + (a + b) * height * 0.5),
                2.831 - 2.373 * a,
                0.297,
                stain("804333", 0.141),
                n=24,
                b=0,
                r2=2.781 - 2.373 * b,
            )
        cyl((0, 0, 9.794), 0.538, 0.147, tin, n=18)
        cyl((0, 0, 9.841), 0.327, 0.098, iron, n=14)
        with part("Cowl", (0, 0, 10.092)):
            cyl((0, 0, 10.145), 0.447, 0.503, oldwhite, b=0.023, n=18)
            # Pressed circular throat with a pitched timber back and vane.
            with at((0, 0, 10.607)):
                poly(
                    [
                        (-0.66, -0.409),
                        (0.613, -0.311),
                        (0.613, 0.489),
                        (-0.337, 0.408),
                        (-0.719, -0.111),
                    ],
                    0,
                    0.958,
                    oldwhite,
                    F,
                )
                box((0.63, 0, 0.073), (0.061, 0.817, 0.702), "45362d", 0.011)
                box(
                    (0.041, 0, 0.469), (1.372, 1.064, 0.099), tin, 0.008, (0, -0.074, 0)
                )
                for s in sides:
                    box((0.559, s * 0.456, 0.091), (0.41, 0.069, 0.83), trim, 0.008)
                beam((-0.541, 0, -0.028), (-1.716, 0, 0.054), 0.093, iron, 0.006)
                poly(
                    [
                        (-1.836, -0.437),
                        (-1.187, -0.173),
                        (-1.117, 0.374),
                        (-1.78, 0.706),
                    ],
                    0,
                    0.087,
                    oldwhite,
                    F,
                )
        motion("Cowl", "y")


def ciderhouse():
    edit(
        "Put the orchard press on the loading apron under its own roof. The threaded plunger descends into a slatted tub. Filled field crates, a tapped cask and a hanging apple sign identify the stop from the road."
    )
    from valley_houses import apple_bin

    w, d = 9.51, 6.999
    z = 4.321
    plinth(w, d, 0.089)
    level(
        w,
        d,
        0.089,
        z - 0.089,
        "d99b67",
        [
            [
                swing_pair(
                    -0.568, 3.784, 0, 3.246, stable, oldwhite, "Gate", "Entry", True, 3
                ),
                hatch(3.056, 1.333, 1.664, 1.758, "plain", fg=juniper),
            ],
            simple_row([-1.319, 1.532], "plain", w=1.341, b=1.17, h=1.83, fg=juniper),
            [
                entry(-2.38, c=juniper, name="Staff", key="Back", stepstone=False),
                hatch(1.923, 2.567, 1.026, 1.714, "plain", cols=4),
            ],
            simple_row([-1.917, 1.67], "slat", juniper, w=1.419),
        ],
        firbeam,
        sockle="a4876c",
    )
    gable(w, d, z, 2.243, "cc8e5d", terracotta, False, firbeam, "round")
    with at((2.971, -d * 0.5 - 0.154, 0)):
        ridge_porch((0, 0, 0), 2.889, 2.28, 3.479, firbeam, terracotta, 0.891)
        box((0, -1.273, 0.253), (1.748, 1.136, 0.136), firbeam, 0.019)
        for x in (-0.761, 0.761):
            box((x, -1.273, 1.091), (0.146, 0.151, 2.183), firbeam, 0.016)
            box((x, -1.273, 0.113), (0.274, 0.872, 0.222), iron, 0.021)
        with at((0, -1.273, 2.138)):
            cutout(
                list(rim(1.884, 0.284, 0.015, 2)),
                [oval(0, 0, 0.089, n=19)],
                0.239,
                firbeam,
            )
            for s in sides:
                ring((0, 0, s * 0.121), 0.105, 0.019, brass, n=16, k=6)
        with at((0, -1.273, 0)):
            for j in range(22):
                with at(rot=(0, 0, j * T / 22)):
                    box(
                        (0, -0.538, 0.781),
                        (0.137, 0.088, 0.941),
                        stain(pitchpine),
                        0.011,
                    )
            for h in (0.448, 1.101):
                ring((0, 0, h), 0.572, 0.044, iron, n=21, k=5)
            with part("Press", (0, 0, 1.541)):
                cyl((0, 0, 1.42), 0.489, 0.142, pitchpine, n=21)
                with part("Spindle", (0, 0, 2.2)):
                    cyl((0, 0, 2.27), 0.062, 1.552, iron, n=11)
                    tube(
                        [
                            (
                                0.064 * cos(j * 0.615),
                                0.064 * sin(j * 0.615),
                                1.51 + j * 0.009,
                            )
                            for j in range(166)
                        ],
                        0.012,
                        tin,
                        n=5,
                    )
                    box((0, 0, 3.023), (0.918, 0.076, 0.077), iron, 0.01)
                    for t in sides:
                        ell((0.441 * t, 0, 3.023), 0.064, vermilion, n=8, m=5)
            motion("Press", "y", [-0.639, 0], "slide")
            motion("Spindle", "y")
            source.model.info.setdefault("drive_ratios", {})["Press"] = {
                "Spindle": -360 / (T * 0.009 / 0.615)
            }
            socket("Barrel", (0, 0, 0.324))
    with at((-3.739, -d * 0.5 - 0.214, 0)):
        oak_cask((0.429, -0.721, 0), 0.462, 1.212, True)
        apple_bin((-0.553, -0.328, 0))
        apple_bin((-0.538, -1.016, 0))
        box((0, 0, 3.042), (0.137, 0.689, 0.113), iron, 0.009)
        disk((0, -0.266, 2.258), 0.861, 0.131, stain(larch), n=22)
        ring((0, -0.339, 2.258), 0.751, 0.047, brass, Y, n=25, k=6)
        from pods import apple_mark

        apple_mark((0, -0.356, 2.227), 3.654)


def cold_frame():
    edit(
        "Separated the greenhouse glass from its iron frame. Cut a working roof vent on each pitch and a full-height entrance between two staging benches. Climbing tomatoes share the benches with seed trays and spare clay pots."
    )
    w, d = 5.381, 9.596
    h = 2.767
    z = 0.076 + h
    plinth(w, d, 0.076, "aea68e")
    with at((0, 0, 0.076)):
        for j, l in four_sides(w, d):
            n = 10 if j % 2 else 6
            if j != 0:
                box((0, 0, 0.166), (l, 0.167, 0.332), "a16d4b", 0.018)
                with at((0, 0, h * 0.5 + 0.156)):
                    frame_lite(l, h - 0.327, juniper, n, 2, 0.129)
            else:
                # Slim central door opens toward the road, between the staging tables.
                entry(0, c=juniper, key="Entry", number="10", stepstone=False)[-1]()
                for s in sides:
                    b = (w - 1.273) * 0.5
                    x = s * (b * 0.5 + 0.636)
                    box((x, 0, 0.166), (b, 0.166, 0.332), "a16d4b", 0.012)
                    with at((x, 0, h * 0.5 + 0.156)):
                        frame_lite(b, h - 0.327, juniper, 2, 2, 0.129)
                with at((0, 0, 2.571)):
                    frame_lite(1.333, 0.329, juniper, 2, 1, 0.165)
            if j % 2 == 0:
                for s in sides:
                    box((s * l * 0.5, 0, h * 0.5), (0.161, 0.158, h), juniper, 0.009)
        rise = 1.613
        length = hypot(w * 0.5, rise)
        for s in sides:
            with at((0, s * d * 0.5, h)):
                poly([(-w * 0.5, 0), (w * 0.5, 0), (0, rise)], 0, 0.027, wallglass, F)
                for j in range(-2, 3):
                    p = (1 - abs(j) / 3) * rise
                    box((j * w / 6, 0, p * 0.5), (0.081, 0.119, p), juniper, 0.006)
            box((s * w * 0.5, 0, h), (0.128, d + 0.319, 0.157), juniper, 0.006)
            # The vent pivots at the ridge, and covers just the centre two bays.
            with at((0, 0, h + rise), (0, atan2(2 * rise, w) * s, 0), scale=(s, 1, 1)):
                for j in range(10):
                    y = d * ((j + 0.5) / 10 - 0.5)
                    cut = 1.597 if j in (4, 5) else 0
                    box(
                        ((cut + length) * 0.5, y, 0),
                        (length - cut, d * 0.0994, 0.023),
                        wallglass,
                        0,
                    )
                for y in row(11, d * 0.1):
                    start = 1.579 if abs(y) < 0.15 else 0
                    box(
                        ((length + start) * 0.5, y, 0),
                        (length - start + 0.044, 0.061, 0.113),
                        juniper,
                        0.006,
                    )
                box((1.61, 0, 0.026), (0.078, d + 0.136, 0.101), juniper, 0.005)
                name = "Vent_" + ("West" if s < 0 else "East")
                with part(name, (0.136, 0, 0.068)):
                    box((0.821, 0, 0.031), (1.393, 1.768, 0.022), wallglass, 0)
                    for t in sides:
                        box(
                            (0.821 + t * 0.687, 0, 0.052),
                            (0.057, 1.818, 0.081),
                            juniper,
                            0.006,
                        )
                        box(
                            (0.821, t * 0.871, 0.051),
                            (1.394, 0.063, 0.081),
                            juniper,
                            0.006,
                        )
                    box((0.821, 0, 0.058), (1.409, 0.063, 0.081), juniper, 0.006)
                    for t in sides:
                        cyl((0.136, t * 0.662, 0.082), 0.061, 0.152, brass, Y, 0, 9)
                # Rotation about Blender Y corresponds to -Z in the export.
                motion(name, "z", [0, 49] if s > 0 else [-49, 0])
        box((0, 0, h + rise), (0.142, d + 0.24, 0.148), juniper, 0.014)
        for s in sides:
            for j in (-1, 1):
                with at((s * 1.662, j * 2.126, 0)):
                    box((0, 0, 0.649), (0.98, 3.978, 0.154), pitchpine, 0.013)
                    for t in sides:
                        for q in sides:
                            box(
                                (0.344 * t, 1.799 * q, 0.328),
                                (0.093, 0.101, 0.656),
                                firbeam,
                                0.009,
                            )
                    if j == 1:
                        box((0.093 * s, 0, 0.777), (0.74, 3.847, 0.131), choc, 0.006)
                        for k in range(5):
                            x = 0.147 * s
                            y = (k - 2) * 0.716
                            size = rng().uniform(1.16, 1.961)
                            stick(
                                (x, y, 0.752),
                                (x, y, size + 0.84),
                                0.024,
                                pitchpine,
                                n=7,
                            )
                            for l in range(6):
                                with at(
                                    (x, y, 0.871 + size * l / 6), (0, 0, l * 2.421 + k)
                                ):
                                    lobe(
                                        O,
                                        (0.267, 0.562, 0.51),
                                        stain("467c35", 0.187),
                                        (0.221, 0.238, 0.121),
                                        n=4,
                                    )
                                    if not l % 2:
                                        stick(
                                            (0, 0, 0.033),
                                            (0.119, 0.126, -0.032),
                                            0.015,
                                            leaf,
                                            n=6,
                                        )
                                        ell(
                                            (0.119, 0.146, -0.101),
                                            0.105,
                                            stain("d84132", 0.118),
                                            n=8,
                                            m=4,
                                        )
                    else:
                        for k in range(5):
                            y = (k - 2) * 0.716
                            if k < 2:
                                for t in sides:
                                    garden_pot(
                                        0.21 * t, y, 0.724, terracotta, 0.169, False
                                    )
                            else:
                                garden_pot(
                                    0.144 * s, y, 0.724, stain(terracotta), 0.328, True
                                )


def coop():
    edit(
        "Built two separate hinged nesting lids with straw and eggs inside, a sliding pop-hole shutter and a cleated boarding ramp. Raised the coop on sleeved legs and ventilated the gable."
    )
    w, d = 2.841, 2.289
    h = 1.781
    z = 0.661
    for x in sides:
        for y in sides:
            box((x * 1.173, y * 0.923, 0.367), (0.184, 0.173, 0.732), firbeam, 0.013)
            box((x * 1.173, y * 0.923, 0.123), (0.216, 0.211, 0.246), tin, 0.013)
    slab(w, d, z, 0.158, pitchpine)
    level(
        w,
        d,
        z,
        h,
        barn_red,
        [
            [
                opening(-0.536, 0.859, 0, 0.813),
                hatch(0.741, 0.684, 0.516, 0.791, "plain", fg=oldwhite),
            ],
            [opening(0.143, 1.639, 0.103, 0.51)],
            [hatch(0, 1.176, 0.644, 0.664, "plain", cols=3)],
            [opening(0.143, 1.639, 0.103, 0.51)],
        ],
        oldwhite,
    )
    gable(
        w,
        d,
        z + h,
        1.14,
        barn_red,
        verdigris,
        rim=oldwhite,
        ends="slats",
        profile="seam",
        over=0.274,
    )
    with at((-0.536, -d * 0.5, z)):
        for s in sides:
            box((s * 0.461, -0.152, 0.846), (0.089, 0.143, 1.649), oldwhite, 0.009)
        with part("Shutter", (0, -0.251, 0.461)), at((0, -0.064, 0)):
            box((0, -0.187, 0.46), (0.942, 0.044, 0.872), stain("efb44e"), 0.009)
            for t in sides:
                box((0, -0.221, 0.476 + t * 0.338), (0.896, 0.061, 0.078), larch, 0.004)
            ring((0, -0.248, 0.774), 0.084, 0.016, iron, Y, n=11, k=6)
        motion("Shutter", "y", [0, 0.779], "slide")
        route_mark(
            "Ramp",
            0.716,
            0.691,
            "poultry",
            (0, 0, 0.032),
            "Shutter",
            0.779,
            length=0.638,
        )
        socket("Hatch", (0, -0.257, 0.002))
        with at((0, -0.059, -0.046), (atan2(0.591, 1.747), 0, 0)):
            box((0, -0.91, 0), (0.789, 1.874, 0.078), stain(pitchpine), 0.011)
            for y in row(9, 0.201):
                box((0, y - 0.936, 0.059), (0.763, 0.071, 0.047), oldwhite, 0.005)
    for s in sides:
        key = "Lid_W" if s < 0 else "Lid_E"
        with at((s * w * 0.5, s * 0.143, z + 0.093), rot=(0, 0, s * P * 0.5)):
            box((0, -0.415, 0.062), (1.762, 0.741, 0.124), pitchpine, 0.013)
            for x in row(4, 0.568):
                with at((x, 0, 0), rot=SIDE):
                    poly(
                        [
                            (-0.753, 0.093),
                            (-0.753, 0.4),
                            (-0.073, 0.625),
                            (-0.073, 0.093),
                        ],
                        0,
                        0.074,
                        stable,
                    )
            box((0, -0.766, 0.255), (1.806, 0.124, 0.388), oxide, 0.012)
            with part(key, (0, -0.203, 0.691)):
                box(
                    (0, -0.574, 0.596),
                    (1.912, 0.793, 0.135),
                    juniper,
                    0.013,
                    (0.271, 0, 0),
                )
                for t in sides:
                    cyl((t * 0.654, -0.203, 0.691), 0.057, 0.184, brass, X, b=0, n=9)
            motion(key, "z", [0, 58] if s > 0 else [-58, 0])
            for x in (-0.564, 0, 0.564):
                ell((x, -0.436, 0.167), (0.247, 0.264, 0.088), honey, n=12, m=4)
                for t in sides:
                    ell(
                        (x + 0.068 * t, -0.446, 0.291),
                        (0.071, 0.076, 0.108),
                        ivory if t == 1 else cream,
                        rot=(0, 0.321 * t, 0),
                        n=9,
                        m=5,
                    )
    socket("Street", (-0.536, -2.91, 0.021))


def parlor():
    edit(
        "Fitted three independently opening wash bays with high glass doors and enamel numbers. The delivery aisle is clear between the feed rails. Two ventilator cowls, a pitched zinc roof and a piped wash tank finish the rear."
    )
    w, d, h = 12.117, 8.641, 4.39
    plinth(w, d, 0.071, "948b7c")
    gates = [
        swing_pair(
            x,
            3.578,
            0,
            3.477,
            dairy,
            trim,
            "Bay" + str(i + 1),
            "Entry" if i == 1 else "Gate_" + str(i + 1),
            True,
            2,
            3.27,
            2.691,
        )
        for i, x in enumerate(row(3, w / 3))
    ]
    side = simple_row([-2.318, 2.318], w=2.278, b=1.373, h=1.781, fg=dairy, cols=3)
    level(
        w,
        d,
        0.071,
        h,
        "f4eee2",
        [
            gates,
            side,
            simple_row([-4.038, 0, 4.038], w=2.381, b=1.516, h=1.712, cols=4, fg=dairy),
            side,
        ],
        sockle="7b857b",
    )
    for i, x in enumerate(row(3, w / 3)):
        box((x, -d * 0.5 - 0.173, 3.941), (0.536, 0.277, 0.427), juniper, 0.017)
        digits((x, -d * 0.5 - 0.314, 3.936), str(i + 1), 0.282, ivory)
        with at((x, 0, 0)):
            for v in sides:
                box(
                    (v * 1.548, 0.358, 0.126), (0.145, d - 0.761, 0.12), oldwhite, 0.009
                )
                tube(
                    [
                        (v * 1.548, y, z)
                        for y, z in [
                            (-2.71, 0.093),
                            (-2.71, 1.014),
                            (-2.595, 1.105),
                            (3.159, 1.105),
                            (3.346, 0.941),
                            (3.346, 0.114),
                        ]
                    ],
                    0.049,
                    tin,
                    n=8,
                )
                for y in row(3, 1.788):
                    cyl((v * 1.548, y, 0.616), 0.044, 0.971, tin, n=9, b=0)
                box((v * 1.579, 3.741, 0.389), (0.399, 0.476, 0.658), dairy, 0.016)
    gable(
        w,
        d,
        h + 0.071,
        2.26,
        "e4eee2",
        "548bb7",
        False,
        dairy,
        ends="round",
        profile="seam",
    )
    for x in sides:
        with at((x * 3.006, 0, h + 2.268)):
            cyl((0, 0, 0.36), 0.537, 0.788, tin, n=15)
            for i in range(4):
                cyl(
                    (0, 0, 0.394 + i * 0.106),
                    0.6,
                    0.073,
                    steel,
                    n=15,
                    b=0.007,
                    r2=0.554,
                )
            cyl((0, 0, 0.877), 0.822, 0.366, "457997", n=15, r2=0.201)
    with at((w * 0.5 - 2.143, d * 0.5 + 0.894, 0)):
        cyl((0, 0, 1.33), 0.678, 2.645, steel, n=16, b=0.143)
        for h in [0.217, 2.243]:
            cyl((0, 0, h), 0.698, 0.123, tin, n=16)
        cyl((0, 0, 2.708), 0.33, 0.149, tin, n=15)
        tube(
            [
                (-0.322, 0, 1.903),
                (-1.316, 0, 1.903),
                (-1.429, 0, 1.822),
                (-1.429, 0, 0.448),
                (-1.429, -0.88, 0.448),
            ],
            0.084,
            tin,
            n=9,
        )


def ventilated_crib():
    edit(
        "Splayed the crib walls to shelter the corn. Replaced a solid backing with a layered golden pile behind open slats. Two independent bottom gates rise to let the grain out between the stone piers."
    )
    w, d, h = 7.534, 4.571, 3.487
    for x in [-w * 0.5, 0, w * 0.5]:
        for y in [-d * 0.5, 0, d * 0.5]:
            box((x, y, 0.296), (0.486, 0.458, 0.592), stain("9a8771"), 0.038)
            cyl((x, y, 0.636), 0.441, 0.217, tin, n=9, r2=0.274)
        box((x, 0, 0.762), (0.223, d + 0.248, 0.206), firbeam, 0.017)
    planks((0, 0, 0.862), (w + 0.149, d + 0.132, 0.124), stable, 19, False)
    for j, l in four_sides(w, d):
        pitch = -0.094
        n = 4 if j % 2 else 5
        with at((0, 0, 0.91), (pitch, 0, 0)):
            for x in row(n, l / (n - 1)):
                box((x, 0, h * 0.5), (0.197, 0.216, h), firbeam, 0.012)
            for k in range(15):
                z = 0.118 + k * 0.227
                if k < 4 and j == 0:
                    for x, u in [(-3.247, 1.116), (0, 2.472), (3.247, 1.116)]:
                        box(
                            (x, -0.104, z),
                            (u, 0.098, 0.158),
                            stain(pitchpine, 0.149),
                            0.008,
                        )
                else:
                    box(
                        (0, -0.094, z),
                        (l + 0.664, 0.087, 0.162),
                        stain(pitchpine, 0.13),
                        0.008,
                    )
    for s in sides:
        x = 3.957 * s
        y = 2.302
        for v in sides:
            beam(
                (x - 0.206 * s, v * y, 0.911),
                (x + 0.091 * s, (2.582) * v, 4.358),
                0.242,
                firbeam,
                0.017,
            )
        p = (1.958 * s, -d * 0.5 - 0.581, 1.411)
        with at(p):
            for v in sides:
                box((v * 0.797, 0.157, 0.424), (0.117, 0.157, 1.994), iron, 0.008)
                box((v * 0.797, 0.331, 0.298), (0.106, 0.514, 0.156), tin, 0.009)
            with part("Feed_L" if s < 0 else "Feed_R"):
                box(O, (1.694, 0.109, 1.063), stable, 0.013)
                for t in sides:
                    box((0, -0.066, t * 0.42), (1.698, 0.099, 0.122), firbeam, 0.012)
                box((0, -0.114, -0.271), (0.33, 0.161, 0.066), iron, 0.006)
            motion("Feed_L" if s < 0 else "Feed_R", "y", [0, 0.86], "slide")
    with part("Maize"):
        for v in sides:
            box((v * 1.828, 0, 1.956), (3.392, 4.136, 2.093), "bd8533", 0.121)
            for x in row(7, 0.481):
                for y in row(7, 0.591):
                    dz = (
                        3.074
                        + rng().uniform(-0.028, 0.124)
                        + 0.681 * (1 - abs(x) * 0.289) * (1 - abs(y) * 0.283)
                    )
                    ell(
                        (v * 1.828 + x, y, dz - 0.271),
                        (0.451, 0.556, 0.624),
                        stain("d59839", 0.137),
                        n=6,
                        m=3,
                    )
            for x in row(11, 0.297):
                for j in range(5):
                    ell(
                        (v * 1.828 + x, -2.148, 1.161 + j * 0.47),
                        (0.151, 0.156, 0.309),
                        stain("ecad41", 0.163),
                        rot=(0.11, sin(x + j), 0),
                        n=6,
                        m=3,
                    )
    gable(
        w + 0.612,
        d + 0.612,
        4.312,
        1.776,
        "cf8744",
        verdigris,
        False,
        firbeam,
        ends="slats",
        profile="seam",
    )


def bee_room():
    edit(
        "Inset three colours of hive supers into a purpose-built cabinet, each with a separate landing board and slotted handle. Fitted a hinged entry and a honeybee weathervane in front of the ventilated attic."
    )
    w, d, h = 6.094, 4.71, 3.428
    plinth(w, d, 0.118, "997d66")
    side = simple_row([-1.188, 1.173], "plain", fg=juniper, w=1.104, h=1.381)
    level(
        w,
        d,
        0.118,
        h,
        "f1bf67",
        [
            [
                entry(-1.733, c=juniper, number="13", stepstone=False),
                opening(0.988, 3.263, 0.368, 2.324),
            ],
            side,
            [hatch(0, 2.141, 1.028, 1.379, "shut", juniper, cols=3)],
            side,
        ],
        firbeam,
    )
    with at((0.988, -d * 0.5, 0.484)):
        box((0, 0.436, 1.166), (3.383, 0.091, 2.423), firbeam, 0.012)
        for x in row(4, 1.071):
            box((x, 0.019, 1.163), (0.079, 0.947, 2.412), board("77452e"), 0.009)
        for j in range(4):
            box((0, 0.012, j * 0.751), (3.267, 0.902, 0.089), pitchpine, 0.011)
        for i, x in enumerate(row(3, 1.071)):
            for j in range(3):
                z = 0.372 + j * 0.751
                key = "Super_" + str(i + 1) + str(j + 1)
                with part(key, (x, 0, z)), at((x, -0.062, z)):
                    c = stain(
                        [board("eb9236"), oldwhite, board("5a9587")][(i + j) % 3], 0.038
                    )
                    box((0, 0, 0), (0.949, 0.891, 0.58), c, 0.019)
                    box(
                        (0, -0.392, 0.221), (0.978, 0.229, 0.107), tone(c, 1.128), 0.007
                    )
                    box((0, -0.433, -0.162), (0.431, 0.078, 0.068), choc, 0.004)
                    box((0, -0.539, -0.215), (0.535, 0.206, 0.051), pine, 0.007)
                    box((0, -0.448, 0.092), (0.305, 0.039, 0.059), firbeam, 0.009)
                motion(key, "z", [0, 0.541], "slide")
    gable(
        w,
        d,
        h + 0.118,
        2.186,
        "e8b251",
        verdigris,
        rim=firbeam,
        ends="slats",
        profile="seam",
        lap=0.018,
    )
    with at((0, -1.314, 5.947)):
        cyl((0, 0, 0.275), 0.044, 0.554, iron, n=9, b=0.007)
        with part("Bee", (0, 0, 0.742)):
            ell((0, 0, 0.819), (0.534, 0.24, 0.26), saffron, n=14, m=7)
            for x in (-0.237, -0.076, 0.113):
                ell(
                    (x, 0, 0.815),
                    (0.069, 0.25 - 0.22 * x * x, 0.27 - 0.28 * x * x),
                    choc,
                    n=10,
                    m=6,
                )
            ell((0.397, 0, 0.915), 0.216, choc, n=11, m=6)
            for s in sides:
                ell(
                    (-0.163, s * 0.101, 1.102),
                    (0.128, 0.089, 0.306),
                    sillstone,
                    rot=(0.418 * s, -0.594, 0),
                    n=10,
                    m=6,
                )
                stick((0.435, 0, 1.017), (0.571, 0.198 * s, 1.204), 0.022, iron, n=6)
        motion("Bee", "y")
