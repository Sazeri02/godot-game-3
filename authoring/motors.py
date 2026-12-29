"""Shared rolling stock. Truck centerline is X=0, nose points down -Y."""

from clay import *


def wheel(rad=0.35, width=0.21, rim=ivory, kind="road", spokes=6, hub=steel, detail=1):
    """Local axle is X. Hub faces +X. Mirror the entire local frame on port side."""
    r = rad
    w = width
    n = 24 if detail else 16
    cast = kind in ("sport", "race", "turbine", "police")
    chunky = kind in ("mud", "farm", "chain", "trail", "snow", "sand", "lug")
    u = 0.64 if cast else 0.47 if chunky else 0.55
    profile = [
        (r * u, -w * 0.43),
        (0.77 * r, -w * 0.50),
        (0.93 * r, -w * 0.46),
        (r, -w * 0.32),
        (r, w * 0.32),
        (0.93 * r, w * 0.46),
        (0.77 * r, w * 0.50),
        (r * u, w * 0.43),
    ]
    lathe(O, profile, rubber, n, X, False, True)
    if detail:
        for f in (-0.22, 0.22):
            ring((w * f, 0, 0), r * 0.992, r * 0.016, tire, X, n, 5)
        if chunky or kind == "winter":
            for j in range(n if kind != "farm" else 14):
                with at(rot=(T * j / (n if kind != "farm" else 14), 0, 0)):
                    for s in sides:
                        box(
                            (s * w * 0.24, 0, r),
                            (w * 0.56, r * 0.135, 0.085 * r),
                            tire,
                            0,
                            (0, 0, s * 0.36),
                        )
        elif kind not in ("race", "slick"):
            for j in range(20):
                with at(rot=(T * j / 20, 0, 0)):
                    box(
                        (0, 0, r * 0.999),
                        (0.71 * w, r * 0.058, 0.015 * r),
                        tire,
                        0,
                        (0, 0, 0.18),
                    )
        if kind in ("classic", "vintage"):
            ring((w * 0.488, 0, 0), r * 0.71, r * 0.068, white, X, n, 7)
        if kind == "chain":
            for j in range(10):
                with at(rot=(T * j / 10, 0, 0)):
                    tube(
                        [
                            (0.51 * w, 0, 0.73 * r),
                            (0.48 * w, 0, r),
                            (-0.48 * w, 0, r),
                            (-0.51 * w, 0, 0.73 * r),
                        ],
                        r * 0.028,
                        steel,
                        6,
                    )
    cyl(O, r * u, w * 0.84, rim, X, r * 0.046, n)
    ring((w * 0.416, 0, 0), r * (u - 0.033), r * 0.04, chrome if cast else rim, X, n, 6)
    cyl(
        (w * 0.435, 0, 0),
        r * (u - 0.10),
        r * 0.04,
        iron if cast else tone(rim, 0.70),
        X,
        0,
        n,
    )
    cyl((w * 0.472, 0, 0), r * 0.265, r * 0.105, rim, X, r * 0.022, n)
    for j in range(spokes if detail else 4):
        with at(rot=(T * j / (spokes if detail else 4), 0, 0)):
            if cast:
                box(
                    (w * 0.48, 0, 0.38 * r),
                    (0.07 * r, 0.095 * r, 0.40 * r),
                    rim,
                    r * 0.02,
                    (0.23, 0, 0),
                )
            else:
                cyl((w * 0.493, 0, r * 0.357), r * 0.058, 0.018 * r, iron, X, 0, 8)
            if detail:
                bolt((w * 0.56, 0, 0.189 * r), 0.036 * r, X, hub)
    cyl((w * 0.54, 0, 0), 0.127 * r, 0.116 * r, hub, X, r * 0.028, 12)


def shock(a, b, r=0.08, color=gold, turns=6):
    d = V(b) - V(a)
    with at(a, aim(d)):
        h = d.length
        cyl((0, 0, h * 0.34), r * 0.61, h * 0.55, iron)
        cyl((0, 0, h * 0.73), r * 0.31, h * 0.47, chrome)
        for z in (h * 0.18, h * 0.82):
            cyl((0, 0, z), r * 1.22, r * 0.48, gun)
        for z in (0, h):
            ring((0, 0, z), r * 0.62, r * 0.29, steel, Y, 12)
        tube(
            [
                (
                    r * cos(T * i / 10),
                    r * sin(T * i / 10),
                    h * (0.20 + 0.60 * i / (turns * 10)),
                )
                for i in range(turns * 10 + 1)
            ],
            r * 0.18,
            color,
            6,
        )


def arch(p, r, w, c, start=-0.1, end=P + 0.1):
    # Rolled wheel arch with a lip along its outer edge.
    with at(p):
        vs = []
        fs = []
        for i in range(17):
            a = start + (end - start) * i / 16
            for dx, rr in (
                (-0.5, 1.09),
                (-0.5, 1.25),
                (0.22, 1.25),
                (0.44, 1.205),
                (0.50, 1.16),
                (0.50, 1.09),
            ):
                vs.append((dx * w, rr * r * cos(a), rr * r * sin(a)))
            if i:
                fs += band_faces((i - 1) * 6, i * 6, 6)
        fs += [tuple(range(5, -1, -1)), tuple(range(96, 102))]
        mesh(vs, [f[::-1] for f in fs], c)


def running(width, axles, r, tw, kind="road", rim=ivory, detail=1, front_track=None):
    for j, y in enumerate(axles):
        track = front_track if j == 0 and front_track else width
        cyl((0, y, r), r * 0.16, track, iron, X, 0, 10)
        if detail:
            ell((0, y, r), (r * 0.44, r * 0.34, r * 0.38), iron)
        for s in sides:
            key = ("L" if s < 0 else "R") + str(j + 1)
            p = (s * track * 0.5, y, r)
            with part("Wheel_" + key, p), at(p, scale=(s, 1, 1)):
                wheel(r, tw, rim, kind, detail=detail)
            if detail:
                box((s * track * 0.30, y, r * 1.06), (0.077, r * 2, 0.086), gun, 0.017)
    if len(axles) > 1:
        cyl(
            (0, (axles[0] + axles[-1]) * 0.5, r * 1.16),
            r * 0.14,
            axles[-1] - axles[0],
            gun,
            Y,
            0,
            10,
        )


def handles(x, y, z, s):
    box((x, y, z), (0.058, 0.235, 0.052), chrome, 0.025, k=2)
    for t in sides:
        box((x - s * 0.025, y + t * 0.076, z), (0.065, 0.035, 0.039), gun, 0.01)


def mirror(x, y, z, s, c):
    with at((s * x, y, z), scale=(s, 1, 1)):
        stick((-0.05, 0, 0), (0.16, -0.042, 0.113), 0.023, iron)
        box((0.18, -0.045, 0.16), (0.215, 0.098, 0.28), c, 0.046, k=3)
        box((0.18, 0.002, 0.16), (0.182, 0.012, 0.223), steel, 0.005)
        box((0.18, 0.01, 0.19), (0.155, 0.01, 0.14), ice, 0.004)


def plate(p):
    with at(p):
        box(O, (0.43, 0.034, 0.16), ivory, 0.015)
        for s in sides:
            bolt((s * 0.177, 0.018, 0), 0.014, Y, gun)
        box((0, 0.018, 0), (0.24, 0.008, 0.029), sand, 0)


def cab(
    w,
    front,
    back,
    floor,
    h,
    c,
    roof=None,
    vintage=True,
    clear=True,
    details=True,
    beacon=None,
):
    """Cab with separate front and rear glazing, B posts, bench, mirrors and dash."""
    mid = (front + back) * 0.5
    length = back - front
    body = h * 0.493
    depth = length * 0.98
    wind = glass if clear else pane
    with at((0, mid, floor)):
        box((0, 0, body * 0.5), (w, length, body), c, 0.117, k=3)
        z = body - 0.018
        top = h - 0.105
        box(
            (0, 0.035, h - 0.08),
            (w * 0.986, length * 0.997, 0.187),
            roof or c,
            0.088,
            k=3,
        )
        box(
            (0, 0.036, h - 0.017),
            (w * 0.90, length * 0.92, 0.116),
            roof or c,
            0.056,
            k=3,
        )
        a = -length * 0.5 + 0.071
        b = length * 0.5 - 0.074
        slope = 0.105 if vintage else 0.041
        for s in sides:
            x = s * (w * 0.5 - 0.082)
            beam(
                (x, a, z - 0.04),
                (x * 0.958, a + slope, top + 0.05),
                (0.116, 0.122),
                c,
                0.042,
            )
            box((x, b, (top + z) * 0.5), (0.152, 0.162, top - z + 0.1), c, 0.07, k=2)
            box(
                (x, (a + b) * 0.5, (top + z) * 0.5),
                (0.024, b - a - 0.075, top - z - 0.032),
                wind,
                0.01,
            )
            box((x, a + 0.241, (top + z) * 0.5), (0.035, 0.039, top - z), gun, 0.01)
            box((x + s * 0.052, 0.02, z), (0.055, length * 0.86, 0.047), chrome, 0.021)
            box(
                (s * w * 0.5, 0, 0.43 * body),
                (0.018, length * 0.815, body * 0.67),
                tone(c, 0.78),
                0.008,
            )
            box(
                (s * (w * 0.5 + 0.011), 0, 0.43 * body),
                (0.017, length * 0.778, body * 0.64),
                c,
                0.007,
            )
            handles(s * (w * 0.5 + 0.05), length * 0.286, z - 0.145, s)
            mirror(w * 0.5, a + 0.125, z + 0.08, s, iron)
            if details:
                box(
                    (s * (w * 0.50 + 0.034), 0.05, 0.025),
                    (0.196, length * 0.85, 0.082),
                    steel,
                    0.028,
                )
                box(
                    (s * (w * 0.5 + 0.048), 0.05, 0.069),
                    (0.144, length * 0.78, 0.026),
                    rubber,
                    0.012,
                )
        angle = -atan2(slope, top - z)
        box(
            (0, a + slope * 0.5, (z + top) * 0.5),
            (w * 0.867, 0.034, top - z + 0.01),
            wind,
            0.012,
            (angle, 0, 0),
        )
        box((0, b, (z + top) * 0.5), (w * 0.85, 0.025, top - z), wind, 0.01)
        for xf in (-0.37, 0.37):
            stick(
                (xf - 0.26, a - 0.035, z + 0.025),
                (xf + 0.18, a - 0.03, z + 0.072),
                0.013,
                rubber,
                n=7,
            )
        if clear:
            box((0, a + 0.09, z - 0.027), (w * 0.86, 0.215, 0.146), slate, 0.056)
            for s in sides:
                box(
                    (s * w * 0.225, b - 0.153, z + 0.094),
                    (0.376 * w, 0.207, 0.44),
                    umber,
                    0.091,
                    k=2,
                )
                box(
                    (s * w * 0.225, b - 0.179, z + 0.299),
                    (0.235 * w, 0.19, 0.205),
                    wood,
                    0.07,
                    k=2,
                )
            with at((-w * 0.23, a + 0.28, z + 0.13), (0.77, 0, 0)):
                ring(O, 0.181, 0.024, rubber)
                cyl(O, 0.056, 0.075, gun)
                for x, y in circle(3):
                    stick(O, (x * 0.18, y * 0.18, 0), 0.016, gun)
        if beacon:
            cyl((0, 0.02, h + 0.068), 0.125, 0.055, iron)
            cyl((0, 0.02, h + 0.152), 0.093, 0.149, beacon, b=0.035)
            ring((0, 0.02, h + 0.111), 0.094, 0.009, gilt)


def grille(w, y, z, h, classic=True, bars=4):
    with at((0, y, z), scale=(w, 1, h)):
        box(O, (1, 0.115, 1), chrome, 0.055, k=3)
        box((0, -0.05, 0), (0.924, 0.042, 0.812), ink, 0.019)
        for i in row(bars, 0.75 / bars):
            box((0, -0.077, i), (0.925, 0.04, 0.24 / bars), steel, 0.018)
        if classic:
            ell((0, -0.107, 0.062), (0.105, 0.034, 0.147), ivory)
            star((0, -0.143, 0.063), 0.071, brass)


def lamps(w, y, z, r, c=cream, style="round"):
    for s in sides:
        with at((s * w * 0.5, y, z)):
            if style == "round":
                cyl(O, r * 1.22, 0.132, chrome, Y, 0.033, n=20)
                cyl((0, -0.061, 0), r, 0.089, lamp, Y, 0.038, n=20)
                cyl((0, -0.015, -r * 1.76), r * 0.41, 0.066, orange, Y, 0.018)
            else:
                box(O, (r * 2.5, 0.074, r * 1.45), iron, 0.035)
                box((0, -0.041, 0), (r * 2.21, 0.063, r * 1.176), lamp, 0.028)
                box((s * r * 1, -0.079, 0), (r * 0.36, 0.025, r * 1.12), orange, 0.011)


def tail_light(p):
    with at(p):
        box(O, (0.216, 0.091, 0.251), iron, 0.044, k=2)
        box((0, 0.047, 0.06), (0.173, 0.051, 0.085), orange, 0.024, k=2)
        box((0, 0.047, -0.044), (0.179, 0.055, 0.12), red, 0.026, k=2)


def wood_bed(w, a, b, z, c, rails=True, height=0.39, tail=True, prefix="", deck=True):
    l = b - a
    if deck:
        box((0, (a + b) / 2, z - 0.119), (w, l, 0.224), c, 0.061, k=2)
        for j, x in enumerate(row(8, (w - 0.086) / 8)):
            box(
                (x, (a + b) / 2, z - 0.018),
                ((w - 0.10) / 8 - 0.007, l - 0.061, 0.046),
                [oak, honey, wood, oak][j % 4],
                0.009,
            )
    for s in sides:
        if rails:
            box(
                (s * (w * 0.5 - 0.049), (a + b) / 2, z + height * 0.46),
                (0.11, l, height),
                c,
                0.05,
                k=2,
            )
            box(
                (s * (w * 0.5 - 0.049), (a + b) / 2, z + height * 0.95),
                (0.138, l + 0.01, 0.076),
                c,
                0.035,
                k=2,
            )
            box(
                (s * (w * 0.5 - 0.113), (a + b) / 2, z + height * 0.43),
                (0.036, l - 0.09, 0.68 * height),
                wood,
                0.015,
            )
        for j, y in enumerate([a + 0.16, b - 0.163]):
            socket(
                prefix + "Tie_" + ("L" if s < 0 else "R") + str(j + 1),
                (s * (w * 0.5 + 0.02), y, z + height * 0.64 if rails else z - 0.08),
            )
            with at(
                (s * (w * 0.5 + 0.022), y, z + height * 0.64 if rails else z - 0.08)
            ):
                box(O, (0.06, 0.124, 0.101), gun, 0.019)
                ring((s * 0.03, 0, -0.035), 0.052, 0.012, chrome, X, 12, 6)
    if rails:
        box((0, a + 0.042, z + height * 0.46), (w - 0.1, 0.084, height), c, 0.035)
        if tail:
            with part(prefix + "Tailgate", (0, b, z)):
                box(
                    (0, b - 0.034, z + height * 0.46),
                    (w - 0.19, 0.115, height),
                    tone(c, 0.94),
                    0.046,
                    k=2,
                )
                box(
                    (0, b - 0.034, z + height * 0.94),
                    (w - 0.156, 0.126, 0.076),
                    c,
                    0.034,
                    k=2,
                )
                box(
                    (0, b + 0.021, z + height * 0.48),
                    (w - 0.43, 0.025, height * 0.57),
                    c,
                    0.011,
                )
                for s in sides:
                    cyl((s * w * 0.32, b + 0.018, z + 0.014), 0.038, 0.26, gun, X, 0.01)
                    box(
                        (s * w * 0.391, b + 0.029, z + height * 0.74),
                        (0.081, 0.044, 0.122),
                        chrome,
                        0.016,
                    )
    socket(prefix + "Deck", (0, (a + b) * 0.5, z + 0.01))
    note(
        deck_m=[
            round(w - (0.245 if rails else 0.028), 3),
            round(l - (0.2 if rails else 0.04), 3),
        ]
    )


def winch(p, width=0.61, rad=0.142):
    with at(p):
        cyl(O, rad, width * 0.89, wood, X, 0)
        for x in row(12, width * 0.069):
            ring((x, 0, 0), rad, rad * 0.126, sand, X, 14, 6)
        for s in sides:
            cyl((s * width * 0.449, 0, 0), rad * 1.35, 0.068, red, X)
            box(
                (s * width * 0.509, 0, -rad * 0.38),
                (0.059, rad * 1.67, rad * 2.38),
                iron,
            )
            bolt((s * width * 0.555, 0, 0), rad * 0.31, X)
        box((0, 0, -rad * 1.51), (width * 1.2, rad * 2.75, 0.08), gun)


def hoist(p, length=2.8, c=gold, twin=False, label="Crane"):
    with at(p):
        cyl((0, 0, 0.089), 0.37, 0.18, gun)
        with part(label + "_Slew", O):
            cyl((0, 0, 0.224), 0.319, 0.125, c)
            box((0, 0, 0.624), (0.412, 0.499, 0.84), c, 0.082)
            with part(label + "_Boom", (0, 0, 0.954)):
                beam((0, 0, 0.954), (0, length, 1.62), (0.263, 0.28), c, 0.025)
                beam((0, 0.061, 0.416), (0, length * 0.59, 1.29), 0.117, steel, 0.023)
                stick((0, 0.229, 0.5), (0, length * 0.33, 0.899), 0.09, iron)
                winch((0, 0, 1.121))
                stick((0, 0.012, 1.29), (0, length, 1.801), 0.019, iron)
                cyl((0, length, 1.638), 0.169, 0.349, iron, X)
                for s in sides:
                    bolt((s * 0.194, length, 1.638), 0.072, X)
                with part(label + "_Hook", (0, length + 0.13, 1.68)):
                    stick(
                        (0, length + 0.125, 1.672),
                        (0, length + 0.125, 0.693),
                        0.023,
                        gun,
                    )
                    box((0, length + 0.125, 0.674), (0.148, 0.164, 0.224), orange)
                    arc(
                        (0.062, length + 0.125, 0.469),
                        0.098,
                        0.037,
                        steel,
                        P * 0.84,
                        T + 0.41,
                    )
                    socket(label + "_Lift", (0.062, length + 0.125, 0.4))


def tracks(p, length, width, height, c=gold, rollers=4):
    """Tread belt with articulated road-wheel silhouettes. Long axis is Y."""
    with at(p):
        r = 0.5 * height
        span = length - height
        for y in row(rollers, span / (rollers - 1)):
            cyl((0, y, r), r * 0.826, width * 0.88, rubber, X, n=16)
            cyl((0, y, r), r * 0.642, width * 0.94, c, X, n=16)
            cyl((0, y, r), r * 0.3, width * 0.989, gun, X, n=12)
            for s in sides:
                bolt((s * 0.498 * width, y, r), r * 0.203, X)
        for s in sides:
            arc(
                (0, s * span / 2, r),
                r * 0.87,
                r * 0.135,
                iron,
                (-0.5 if s == 1 else 0.5) * P,
                (0.5 if s == 1 else 1.5) * P,
                X,
            )
        box((0, 0, r), (width * 0.48, span, r * 0.49), iron)
        num = max(5, round(span / (r * 0.41)))
        for s in sides:
            for y in row(num, span / num):
                box(
                    (0, y, r + s * r * 0.929),
                    (width, span * 0.927 / num, r * 0.183),
                    rubber,
                    0.011,
                )
                box(
                    (0, y, r + s * r * 0.988),
                    (width * 1.035, span * 0.64 / num, r * 0.105),
                    slate,
                    0,
                )
            for j in range(8):
                with at(
                    (0, s * span * 0.5, r),
                    ((j + 0.5) * P / 8 + (P if s > 0 else 0), 0, 0),
                ):
                    box((0, 0, r * 0.931), (width, 0.365 * r, r * 0.18), rubber, 0.012)
                    box(
                        (0, 0, r * 0.988),
                        (width * 1.04, 0.223 * r, r * 0.095),
                        slate,
                        0,
                    )


def stack(p, h=1, c=gun):
    with at(p):
        cyl((0, 0, h * 0.5), 0.067, h, c)
        cyl((0, 0, h * 0.36), 0.103, h * 0.536, iron)
        for z in (0.145, 0.6):
            ring((0, 0, h * z), 0.103, 0.012, steel)
        cyl((0, 0, h), 0.092, 0.09, c)
        cyl((0, 0, h + 0.05), 0.059, 0.012, ink, Z, 0)
