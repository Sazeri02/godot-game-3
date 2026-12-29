"""Background traffic. Sculpt body panels on longitudinal stations with wheel clearances."""

from motors import *
from wildlife import *
from kits.street import cross_symbol, arrow, lifering, rope_heap
from kits.buildings import shop_icon

marine = "2e5677"
lagoon = "26868a"
shell = "f8edda"
oxide = "ba4136"
plum = "673747"
bay = "4c8591"
mustard = "e7a234"
cabglass = "41687c"
glint = "92c4d2"


def coachwork(stations, c, edge=0.086):
    """Longitudinal hull through (Y, full beam, keel, crown). Rounded shoulders."""
    v = []
    fs = []
    for j, (y, w, z, h) in enumerate(stations):
        x = w * 0.5
        a = min(edge, 0.416 * (h - z), x * 0.418)
        row = [
            (-x + a, y, z),
            (x - a, y, z),
            (x - 0.236 * a, y, z + 0.217 * a),
            (x, y, z + a),
            (x, y, h - a),
            (x - 0.298 * a, y, h - 0.243 * a),
            (x - a, y, h),
            (-x + a, y, h),
            (-x + 0.279 * a, y, h - 0.256 * a),
            (-x, y, h - a),
            (-x, y, z + a),
            (-x + 0.24 * a, y, z + 0.253 * a),
        ]
        v.extend(row)
        if j:
            fs.extend(f[::-1] for f in band_faces((j - 1) * 12, j * 12, 12))
        if j == 0 or j == len(stations) - 1:
            mesh(row, [tuple(range(12)) if not j else tuple(range(11, -1, -1))], c)
    mesh(v, fs, c)


def beacon_bar(p, w=0.927, kind=0):
    with at(p):
        box(O, (w, 0.242, 0.08), iron)
        for t in sides:
            c = [red, orange, blue][kind] if t < 0 else [blue, orange, red][kind]
            box((t * w * 0.277, 0, 0.103), (w * 0.391, 0.221, 0.158), c, 0.063, k=2)
        if detail("Transparent light-bar cowls and chrome base slats"):
            box((0, 0, 0.103), (w * 0.174, 0.206, 0.124), white)
            for s in sides:
                box(
                    (s * w * 0.283, -0.115, 0.122),
                    (0.22 * w, 0.012, 0.024),
                    peach if kind == 1 else ice,
                )


def headlamp_pair(w, y, z, r=0.088, kind=0):
    if kind != 2:
        lamps(w, y, z, r, style="round" if not kind else "slit")
    else:
        for t in sides:
            box((t * w * 0.5, y, z), (r * 3.932, 0.101, r * 2.296), chrome, 0.049, k=2)
            for a in sides:
                disk(
                    (t * w * 0.5 + a * r * 0.924, y - 0.053, z), r * 0.833, 0.062, lamp
                )


def travel_axles(
    w, ys, r, tw, kind="road", rim=ivory, lipped=False, paint=red, axle=True
):
    if axle:
        running(w, ys, r, tw, kind, rim, detail=0)
    for y in ys:
        for t in sides:
            with at((w * t / 2, y, r), scale=(t, 1, 1)):
                if lipped:
                    arch(O, r, tw * 1.15, paint, -0.058, P + 0.058)
                if kind == "classic":
                    ring((0.486 * tw, 0, 0), r * 0.71, r * 0.057, white, X, n=18, k=6)
    if axle:
        note(wheel_radius=r, axles=len(ys))


def fender_blocks(w, start, end, ys, r, tw, z, c, trim):
    """Close the rocker below the belt except at the tires."""
    inner = w - 2 * tw - 0.113
    low = r * 0.858
    box(
        (0, (start + end) * 0.5, low + 0.119),
        (inner, end - start - 0.311, 0.258),
        iron,
        0.051,
    )
    cuts = (
        [start + 0.037]
        + [v for y in ys for v in (y - r * 1.141, y + r * 1.141)]
        + [end - 0.037]
    )
    for a, b in zip(cuts[::2], cuts[1::2]):
        if b - a < 0.033:
            continue
        box(
            (0, (a + b) * 0.5, (z + low) * 0.5),
            (w - 0.066, b - a, z - low + 0.04),
            c,
            0.073,
            k=2,
        )
        for t in sides:
            box(
                (t * (w - 0.036) * 0.5, (a + b) * 0.5, low + 0.073),
                (0.061, b - a - 0.015, 0.123),
                trim,
                0.027,
            )
    for t in sides:
        for y in ys:
            with at((t * (w * 0.5 - tw * 0.415), y, r), scale=(t, 1, 1)):
                arch(O, r, tw * 1.233, c, -0.114, P + 0.114)
                if detail("Rolled fender lip surrounding a dark wheel well"):
                    arc_origin = (tw * 0.607, 0, 0)
                    tube(
                        [
                            (
                                arc_origin[0],
                                1.154 * r * cos(P * j / 18),
                                1.154 * r * sin(P * j / 18),
                            )
                            for j in range(19)
                        ],
                        0.018,
                        trim,
                        6,
                    )
                    # half-disk backing behind the tire
                    cyl((-0.676 * tw, 0, 0.016), r * 1.097, 0.079, ink, X, n=16)


def car_glass(w, y1, y2, foot, h, c, top, wind=0.3, tail=0.27, panels=2):
    """Painted window prism with inclined A and C posts, rubber seals and gutters."""
    f = y1 + wind
    b = y2 - tail
    z = foot + h
    ww = w * 0.462
    roof = ww * 0.915
    pts = [
        (-ww, y1, foot),
        (ww, y1, foot),
        (ww, y2, foot),
        (-ww, y2, foot),
        (-roof, f, z),
        (roof, f, z),
        (roof, b, z),
        (-roof, b, z),
    ]
    for j in range(4):
        m = (j + 1) % 4
        mesh([pts[j], pts[m], pts[m + 4], pts[j + 4]], [(0, 1, 2, 3)], cabglass)
        if j % 2:
            t = 1 if j == 1 else -1
            for x in range(1, panels):
                u = x / panels
                beam(
                    (t * ww, y1 + (y2 - y1) * u, foot - 0.01),
                    (t * roof, f + (b - f) * u, z + 0.023),
                    (0.078, 0.091),
                    c,
                )
            box((t * ww, (y1 + y2) * 0.5, foot + 0.022), (0.054, y2 - y1, 0.06), chrome)
    box(
        (0, (f + b) * 0.5, z + 0.017),
        (2 * roof + 0.119, b - f + 0.227, 0.131),
        top,
        0.061,
        k=2,
    )
    box(
        (0, (f + b) * 0.5, z + 0.062),
        (2 * roof - 0.021, b - f + 0.079, 0.116),
        top,
        0.057,
        k=2,
    )
    for t in sides:
        beam((t * ww, y1, foot - 0.021), (t * roof, f, z + 0.031), 0.11, c, 0.027)
        beam(
            (t * ww, y2 - 0.032, foot),
            (t * roof, b - 0.017, z + 0.011),
            (0.139, 0.165),
            c,
            0.034,
        )
    if detail("Glass reflections, front wiper arms and upper drip strip"):
        for s in sides:
            beam(
                (s * ww * 0.471 - 0.221, y1 - 0.031, foot + 0.037),
                (s * ww * 0.471 + 0.119, y1 + wind * 0.123 - 0.027, foot + h * 0.124),
                0.018,
                rubber,
                0.008,
            )
            beam(
                (s * (ww + 0.004), y1 + 0.236, foot + 0.044),
                (s * (roof + 0.007), f + 0.349, z - 0.027),
                (0.014, 0.058),
                glint,
                0.006,
            )
        # Two refraction streaks taper towards the driver, lying in the glass plane.
        for offset in (0, 0.162):

            def spec(x, u):
                return (x + offset, y1 + u * wind - 0.009, foot + u * h)

            mesh(
                [
                    spec(-ww * 0.871, 0.114),
                    spec(-ww * 0.744, 0.114),
                    spec(-ww * 0.072, 0.912),
                    spec(-ww * 0.188, 0.912),
                ],
                [(0, 1, 2, 3)],
                bay,
            )
    socket("Roof", (0, (f + b) * 0.5, z + 0.119))
    return z + 0.119


def basic_trim(w, y1, y2, z, back, chrome_bar=chrome):
    box((0, y1, z), (w + 0.041, 0.173, 0.167), chrome_bar, 0.07, k=2)
    box((0, y2, z + 0.022), (w + 0.04, 0.194, 0.179), chrome_bar, 0.074, k=2)
    if detail("Recessed number plate, tail lamps and rolled exhaust pipe"):
        plate((0, y2 + 0.099, z + 0.164))
        for s in sides:
            tail_light((s * (w * 0.5 - 0.214), y2 - 0.031, back))
        cyl((w * 0.267, y2 - 0.216, z - 0.126), 0.061, 0.591, gun, Y)
        disk((w * 0.267, y2 + 0.081, z - 0.126), 0.04, 0.013, ink)


def roof_rack(p, w, d, rails=True):
    with at(p):
        for t in sides:
            box((w * 0.436 * t, 0, 0.083), (0.094, d, 0.154), slate)
            if rails:
                box((t * 0.449 * w, 0, 0.22), (0.053, d, 0.179), oak)
        for y in row(6, d * 0.185):
            box((0, y, 0.122), (w + 0.047, 0.112, 0.074), honey)
        if detail("Strap slots, end hooks and rack cross members"):
            for t in sides:
                for s in sides:
                    ring(
                        (s * 0.446 * w, t * d * 0.412, 0.152),
                        0.082,
                        0.018,
                        iron,
                        X,
                        n=10,
                    )


def low_mirror(w, y, z, c):
    for t in sides:
        stick(
            (w * 0.453 * t, y, z),
            ((w * 0.5 + 0.11) * t, y - 0.123, z + 0.071),
            0.039,
            gun,
        )
        ell(
            (t * (w * 0.5 + 0.123), y - 0.142, z + 0.112),
            (0.157, 0.086, 0.082),
            c,
            n=14,
            q=0.711,
        )
        ell(
            (t * (w * 0.5 + 0.124), y - 0.088, z + 0.112),
            (0.123, 0.037, 0.058),
            steel,
            n=12,
            q=0.664,
        )


def compact_spec(d):
    """Validate ordering used to compute wheel cutouts."""
    w, front, rear, a, b, r = d
    assert -front < a - r and rear > b + r
    return w, -front, rear, [a, b], r


def stepvan(
    w, start, end, z, c, roof, sill=1.346, kind="van", deck=0.822, back_lamps=True
):
    """Monocoque shell for vans and buses from sill to gutter."""
    coachwork(
        [
            (start, w * 0.861, deck + 0.049, z - 0.343),
            (start + 0.087, w * 0.966, deck - 0.03, z - 0.171),
            (start + 0.192, w, deck - 0.077, z - 0.11),
            (end - 0.219, w, deck - 0.042, z - 0.124),
            (end - 0.079, w * 0.971, deck - 0.014, z - 0.177),
            (end, w * 0.877, deck + 0.031, z - 0.291),
        ],
        c,
        0.16,
    )
    middle = (start + end) * 0.5
    box(
        (0, middle, z - 0.099),
        (w + 0.031, end - start - 0.162, 0.192),
        roof,
        0.093,
        k=3,
    )
    box(
        (0, middle, z - 0.021),
        (w - 0.203, end - start - 0.342, 0.104),
        roof,
        0.051,
        k=2,
    )
    wh = z - sill - 0.36
    mid = sill + 0.5 * wh
    box((0, start - 0.012, mid), (w * 0.843, 0.107, wh), cabglass, 0.052, k=2)
    box((0, start - 0.067, mid), (0.069, 0.056, wh), c, 0.017)
    for s in sides:
        x = w * s * 0.499
        box((x, start + 0.779, mid), (0.078, 1.048, wh), cabglass, 0.038, k=2)
        box((x, start + 0.488, mid), (0.098, 0.044, wh + 0.008), c)
        handles(x + 0.041 * s, start + 1.237, sill - 0.164, s)
        mirror(w * 0.5, start + 0.356, sill + 0.178, s, iron)
        if back_lamps:
            tail_light((s * (w * 0.5 - 0.232), end - 0.021, 1.1))
    lamps(
        w * 0.719,
        start - 0.044,
        sill - 0.299,
        0.116,
        style="round" if kind == "old" else "slit",
    )
    grille(w * 0.476, start - 0.057, sill - 0.376, 0.339, kind == "old", 4)
    basic_trim(
        w,
        start - 0.023,
        end - 0.025,
        deck - 0.196,
        0.841,
        chrome if kind == "old" else gun,
    )
    if detail("Roof vent, windshield arms, mirror seals and chassis steps"):
        for s in sides:
            stick(
                (s * 0.511 - 0.191, start - 0.108, sill + 0.063),
                (s * 0.511 + 0.327, start - 0.099, sill + 0.137),
                0.019,
                rubber,
                n=6,
            )
            box(
                (s * w * 0.496, start + 1.429, (sill + deck) * 0.5),
                (0.048, 0.042, sill - deck),
                tone(c, 0.813),
            )
        box((0, middle + 0.511, z + 0.037), (0.811, 1.151, 0.104), ivory, 0.046, k=2)


def loading_hatch(w, y, z, h, c, panes=True):
    for t in sides:
        size = w * 0.43
        x = t * (size * 0.5 + 0.016)
        with part("Hatch_" + ("L" if t < 0 else "R"), (t * size, y, z + h * 0.5)):
            box((x, y, z + h * 0.5), (size, 0.082, h), gun, 0.029)
            box((x, y + 0.043, z + h * 0.5), (size - 0.044, 0.066, h - 0.051), c, 0.033)
            if panes:
                box(
                    (x, y + 0.081, z + h * 0.688),
                    (0.791 * size, 0.047, 0.337 * h),
                    pane,
                    0.023,
                )
            if detail("Rear access hinges and recessed latch grips"):
                box((t * 0.108, y + 0.091, z + 0.414 * h), (0.067, 0.07, 0.26), chrome)
                for v in row(2, 0.611):
                    box(
                        (t * size, y + 0.079, z + h * (0.5 + v)),
                        (0.099, 0.061, 0.176),
                        steel,
                    )


def glass_band(p, n, spacing, h, c=cabglass, frame=white):
    with at(p):
        for j, y in enumerate(row(n, spacing)):
            box((0, y, 0), (0.061, spacing - 0.059, h), c, 0.028, k=2)
            if detail("Opening top lights and a painted diagonal reflection"):
                box((0, y, 0.241 * h), (0.093, spacing - 0.053, 0.038), frame)
                if j % 2 == 0:
                    box(
                        (0, y - 0.14 * spacing, -0.115 * h),
                        (0.082, 0.069, h * 0.619),
                        bay,
                        0.018,
                        (-0.411, 0, 0),
                    )


def side_emblem(x, y, z, t, kind, size):
    with at((x, y, z), (0, 0, t * P / 2)):
        if kind == "medic":
            cross_symbol(O, size, red)
        elif kind == "bread":
            ell(O, (size, 0.101, 0.436 * size), honey, (0, -0.242, 0), n=18)
            for u in row(4, 0.273 * size):
                ell(
                    (u, -0.089, 0.218 * u),
                    (0.081 * size, 0.029, 0.302 * size),
                    cream,
                    (0, 0.311, 0),
                    n=10,
                )
        else:
            shop_icon(O, kind, size)


def ladder_rail(start, end, w, c=steel, n=9, rad=0.042):
    for t in sides:
        off = V((t * w * 0.5, 0, 0))
        beam(V(start) + off, V(end) + off, (rad * 1.15, rad * 2.5), c)
    for j in range(n):
        p = V(start).lerp(V(end), (j + 0.5) / n)
        cyl(p, rad * 0.633, w, c, X, n=8)


def shield_blade(p, width, height, c=gold, wing=False):
    """Rolled steel snow or earth blade with a replaceable scraper edge."""
    with at(p):
        for t in sides:
            with at((0, 0, 0), (0, 0, 0.278 * t if wing else 0)):
                x = width * 0.254 * t
                for i in range(4):
                    a = -0.58 + i * 0.36
                    box(
                        (
                            x,
                            cos(a) * height * 0.708 - height * 0.691,
                            height * (0.527 + 0.683 * sin(a)),
                        ),
                        (width * 0.51, height * 0.134, height * 0.274),
                        c,
                        0.019,
                        (a, 0, 0),
                    )
                box(
                    (x, -height * 0.193, 0.09 * height),
                    (width * 0.509, 0.138 * height, 0.15 * height),
                    gun,
                    0.014,
                    (0.69, 0, 0),
                )
                if detail("Segmented rolled blade with edge bolts and tip rods"):
                    studs(
                        (t * 0.081, -height * 0.198, 0.119 * height),
                        (t * width * 0.477, -height * 0.198, 0.119 * height),
                        6,
                        0.025,
                        F,
                        chrome,
                    )
                    box(
                        (t * width * 0.484, -0.024, 0.543 * height),
                        (0.07, 0.225, height * 0.892),
                        tone(c, 0.79),
                    )
                    if wing:
                        cyl(
                            (t * width * 0.46, -0.045, height * 1.031),
                            0.026,
                            height * 0.447,
                            orange,
                        )
                        ell((t * width * 0.46, -0.045, height * 1.267), 0.049, red)


def skip_scoop(p, width, height, c):
    # Bucket mouth points forward. Pivot on the cross tube at its heel.
    with at(p):
        w = width * 0.5
        box(
            (0, -0.37 * height, 0.083 * height),
            (width, 0.982 * height, 0.147 * height),
            c,
        )
        box(
            (0, 0.078 * height, 0.513 * height),
            (width, 0.176 * height, 0.971 * height),
            c,
            0.036,
            (0.109, 0, 0),
        )
        for t in sides:
            with at((t * (w - 0.051), 0, 0), (0, 0, P / 2)):
                poly(
                    [
                        (-0.871 * height, 0.123 * height),
                        (-0.265 * height, 0.941 * height),
                        (0.118 * height, 0.97 * height),
                        (0.171 * height, 0.051 * height),
                    ],
                    0,
                    0.109,
                    c,
                    F,
                )
        cyl((0, 0.106 * height, 0.367 * height), 0.083 * height, width + 0.067, iron, X)
        if detail("Toothed lip, hinge caps and sacrificial wear plates"):
            for x in row(6, width * 0.162):
                box(
                    (x, -0.914 * height, 0.056 * height),
                    (0.145 * height, 0.343 * height, 0.087 * height),
                    gun,
                    0.026,
                    (0.16, 0, 0),
                )
            for t in sides:
                bolt(
                    (t * (w + 0.047), 0.106 * height, 0.367 * height),
                    0.074 * height,
                    X,
                    chrome,
                )


def plant_seat(p, w, d, h, c, enclosed=True):
    """Pillar cab on a suspended operating station."""
    with at(p, scale=(w, d, h)):
        box((0, 0, 0.085), (0.989, 0.985, 0.174), tone(c, 0.79), 0.05, k=2)
        box((0, 0.205, 0.238), (0.461, 0.377, 0.148), iron, 0.052)
        box((0, 0.326, 0.416), (0.438, 0.123, 0.365), rubber, 0.048, (-0.098, 0, 0))
        stick((0, -0.331, 0.102), (0, -0.219, 0.409), 0.029, iron)
        with at((0, -0.217, 0.421), (0.662, 0, 0)):
            ring(O, 0.153, 0.014, rubber)
            cyl(O, 0.038, 0.029, gun)
            for x, y in circle(3):
                stick(O, (0.147 * x, 0.147 * y, 0), 0.011, gun)
        for t in sides:
            for s in sides:
                a = (t * 0.433, s * 0.427, 0.123)
                b = (t * 0.414, 0.389 * s, 0.934)
                beam(a, b, 0.071, c if enclosed else rubber, 0.017)
            if enclosed:
                box((t * 0.43, 0.019, 0.545), (0.028, 0.793, 0.776), glass)
                box((t * 0.433, 0.018, 0.296), (0.058, 0.812, 0.066), iron)
                box(
                    (0, 0.403 * t, 0.542),
                    (0.824, 0.022, 0.731),
                    glass,
                    0.009,
                    (t * 0.048, 0, 0),
                )
                if detail("Operator handholds and work lights on canopy"):
                    box((t * 0.455, 0.194, 0.442), (0.042, 0.17, 0.026), steel)
                    box((t * 0.337, -0.442, 0.897), (0.159, 0.081, 0.081), lamp)
        box((0, 0, 0.954), (1.035, 1.016, 0.127), c, 0.057, k=2)


def ram(a, b, r=0.061):
    stick(a, b, r * 0.66, chrome)
    stick(a, V(a).lerp(V(b), 0.612), r, iron)
    cyl(a, r * 1.397, r * 3.269, gun, X)
    cyl(b, r * 1.21, r * 3.112, gun, X)


def excavator_arm(p, scale=1, c=gold, tag="Digger"):
    with at(p, scale=scale):
        cyl(O, 0.22, 0.616, iron, X)
        with part(tag + "Boom", O):
            q = (0, -1.153, 1.652)
            r = (0, -2.316, 1.887)
            s = (0, -2.871, -0.141)
            beam(O, q, (0.344, 0.426), c)
            beam(q, r, (0.348, 0.347), c)
            cyl(q, 0.244, 0.409, c, X)
            cyl(r, 0.214, 0.462, iron, X)
            ram((0, -0.061, 0.399), (0, -0.604, 1.042), 0.086)
            ram((0, -1.124, 1.867), (0, -2.209, 2.083), 0.066)
            with part(tag + "Stick", r):
                beam((0, -2.224, 2.234), s, (0.276, 0.302), c)
                ram((0, -2.493, 1.72), (0, -2.983, 0.127))
                with part(tag + "Bucket", s):
                    with at((0, -2.93, -0.436), (0, 0, P)):
                        skip_scoop(O, 0.883, 0.742, iron)
            if detail("Grease points, hose return and articulated bucket joint"):
                for v in sides:
                    for point in (O, q, r, s):
                        bolt(
                            V(point) + V((v * (0.319 if point == O else 0.222), 0, 0)),
                            0.079,
                            X,
                            chrome,
                        )
                tube(
                    [
                        (0.103, 0.036, 0.17),
                        (0.121, -0.75, 1.566),
                        (0.132, -1.066, 1.987),
                        (0.122, -1.973, 2.174),
                        (0.064, -2.243, 2.197),
                    ],
                    0.025,
                    iron,
                )


def spoked(p, r, w, c, count, name, chunky=False):
    with part(name, p), at(p):
        ring(O, r - w, w, rubber, X, 28, 8)
        ring(O, r - 1.827 * w, 0.519 * w, c, X, 24, 6)
        cyl(O, 0.043 if chunky else 0.033, 0.126, gun, X)
        for j, (y, z) in enumerate(circle(count)):
            a = T * j / count + 0.264
            stick(
                (0.046 * (1 - 2 * (j % 2)), 0.024 * cos(a), 0.024 * sin(a)),
                (0, y * (r - 1.817 * w), z * (r - 1.817 * w)),
                0.005 if not chunky else 0.008,
                steel,
                n=5,
            )
        if detail("Tensioned spokes with valve, braking surface and hub nuts"):
            for s in sides:
                bolt((s * 0.066, 0, 0), 0.022, X, chrome)
            cyl((0, 0, r - 2.931 * w), 0.008, 0.081, gun)
            if chunky:
                for j in range(24):
                    with at(rot=(j * T / 24, 0, 0)):
                        box(
                            (0, 0, r - 0.004),
                            (0.97 * w, 0.027, 0.012),
                            tire,
                            0,
                            (0, 0, 0.236),
                        )


def scooter_grips(p, w, classic=True):
    with at(p):
        path = [
            (-w, 0.062, 0.044),
            (-w * 0.688, 0, 0.049),
            (-0.099, -0.04, -0.044),
            (0.099, -0.04, -0.044),
            (w * 0.688, 0, 0.049),
            (w, 0.062, 0.044),
        ]
        tube(path, 0.023, chrome)
        for s in sides:
            stick((s * w, 0.065, 0.044), (s * w * 0.687, 0, 0.049), 0.032, rubber)
            stick(
                (s * w * 0.657, -0.015, 0.046),
                (s * w * 0.936, -0.055, 0.007),
                0.011,
                steel,
            )
            if classic:
                stick(
                    (s * w * 0.682, 0, 0.042),
                    (s * w * 0.956, -0.049, 0.217),
                    0.011,
                    chrome,
                )
                disk((s * w * 0.955, -0.046, 0.215), 0.059, 0.034, iron)
                disk((s * w * 0.955, -0.025, 0.215), 0.051, 0.01, chrome)


def boat_shell(w, l, h, c, rail, deep=False):
    """V-section hull with lap over the waterline and raised gunwale."""
    stations = [
        (-0.537, 0.037, 0.593, 0.815),
        (-0.493, 0.267, 0.211, 0.756),
        (-0.387, 0.671, -0.144, 0.673),
        (-0.244, 0.933, -0.345, 0.597),
        (-0.084, 1, -0.397, 0.57),
        (0.123, 0.997, -0.397, 0.571),
        (0.297, 0.947, -0.353, 0.611),
        (0.421, 0.857, -0.261, 0.622),
        (0.463, 0.701, -0.126, 0.61),
    ]
    with at(scale=(w, l, h)):
        v = []
        faces = []
        for j, (y, width, a, b) in enumerate(stations):
            f = width * 0.5
            low = 0.037 if deep else 0.203
            ringpts = [
                (-f * low, y, a),
                (f * low, y, a),
                (0.761 * f, y, a + (b - a) * 0.269),
                (0.963 * f, y, b - 0.201),
                (f, y, b - 0.096),
                (0.997 * f, y, b - 0.06),
                (-0.997 * f, y, b - 0.06),
                (-f, y, b - 0.096),
                (-0.963 * f, y, b - 0.201),
                (-0.761 * f, y, a + (b - a) * 0.269),
            ]
            v.extend(ringpts)
            if j:
                faces.extend(f[::-1] for f in band_faces((j - 1) * 10, j * 10, 10))
            if j == 0 or j == len(stations) - 1:
                mesh(
                    ringpts,
                    [tuple(range(10)) if j == 0 else tuple(range(9, -1, -1))],
                    c,
                )
        mesh(v, faces, c)
        coachwork(
            [(y, wid * 1.013, b - 0.081, b + 0.01) for y, wid, a, b in stations],
            rail,
            0.021,
        )
        coachwork(
            [(y, wid * 0.938, b - 0.039, b + 0.016) for y, wid, a, b in stations],
            honey,
            0.012,
        )
    for t in sides:
        tube(
            [
                (w * wid * t * 0.496, y * l, (b - 0.134) * h)
                for y, wid, a, b in stations
            ],
            0.028 * h,
            cream,
            6,
        )
        if detail("Foredeck bollards, scupper pipe, bow strake and timber deck seams"):
            for k in (2, 6):
                y, u, a, b = stations[k]
                p = (w * u * 0.372 * t, y * l, b * h)
                cyl(p, 0.044 * w, 0.112 * w, iron)
                disk((p[0], p[1], p[2] + 0.053 * w), 0.031 * w, 0.157 * w, steel)
            for dx in (0.061, 0.155, 0.252, 0.343):
                tube(
                    [
                        (w * wid * t * dx, y * l, (b + 0.014) * h)
                        for y, wid, a, b in stations[1:]
                    ],
                    0.007 * h,
                    oak,
                    5,
                )
    note(ground=0, waterline=0)


def doghouse(p, w, l, h, c, roof):
    with at(p):
        box((0, 0, h * 0.467), (w, l, h * 0.934), c, 0.097, k=2)
        box((0, 0, h * 0.953), (w + 0.231, l + 0.212, h * 0.126), roof, 0.068, k=2)
        for s in sides:
            for u in row(3, w * 0.29):
                box(
                    (u, s * l * 0.495, h * 0.621),
                    (w * 0.26, 0.087, h * 0.412),
                    cabglass,
                    0.034,
                    k=2,
                )
            for u in row(2, l * 0.441):
                box(
                    (s * w * 0.491, u, h * 0.621),
                    (0.097, l * 0.388, h * 0.412),
                    pane,
                    0.047,
                    k=2,
                )
            if detail("Paired red and green navigation lights"):
                cyl(
                    (s * w * 0.41, -l * 0.396, h * 1.052),
                    0.069,
                    0.173,
                    red if s < 0 else lime,
                )
                box((s * w * 0.493, 0, 0.32 * h), (0.072, l * 0.923, 0.052), roof)


def waving_pennant(p, r, c=red):
    with at(p, scale=r):
        for j in range(5):
            u = j / 5
            v = (j + 1) / 5

            def outline(t):
                return (0.091 * sin(6 * t), t, -0.17 + 0.113 * t)

            strip = [V(outline(u)), V(outline(v))]
            q = strip[0]
            a = 0.35 - 0.279 * u
            b = 0.35 - 0.279 * v
            vs = [
                tuple(q + V((0, 0, s * k * 0.5)))
                for s in sides
                for q, k in zip(strip, (a, b))
            ]
            pts = [
                tuple(V(vs[idx]) + V((t * 0.009, 0, 0)))
                for t in sides
                for idx in (0, 1, 3, 2)
            ]
            facet(pts, band_faces(0, 4, 4) + [(3, 2, 1, 0), (4, 5, 6, 7)], c)
