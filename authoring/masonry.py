"""Village joinery. All wall openings are local to the facade, looking along +Y.
Sill dimensions include the distance from the storey floor, in metres. Roof
ridges and door swing envelopes have their own datums for the level editor.
"""

from alpine import *

cottage_white = "fff2d4"
wheat = "fadd9e"
apricot = "f5ba85"
vermilion = board("ac3b32")
juniper = board("225551")
firbeam = board("764332")
dusty = board("41687a")
oldwhite = board("f5e4c0")
cornblue = board("38658c")
terracotta = "c95f3b"
roofred = "b7422b"
shale = "4a596e"
verdigris = "397c78"
basalt = "8a7e75"
joint = "927c6b"
sillstone = "d6bc97"
pitchpine = board("bc7045")
tin = "M65757b"
plaster = "fbe3b2"
beige = "e1c69e"
wallglass = "G7eb7c8"
saffron = "edab44"
floor0 = 0.166
step = 3.204


def stain(c, s=0.088):
    return tone(c, rng().uniform(1 - s, 1 + s))


def brickwork(w, h, c, rows=3, thick=0.103, run=0.539, bevel=0.011):
    """Wall centred on X. Front plane is negative Y. Return corners at both ends."""
    for j in range(rows):
        n = max(2, round(w / run) + j % 2)
        z = (j + 0.5) * h / rows
        pieces = (
            [-w * 0.5]
            + [
                (k / n - 0.5) * w + rng().uniform(-0.18, 0.18) * w / n
                for k in range(1, n)
            ]
            + [w * 0.5]
        )
        for l, r in zip(pieces, pieces[1:]):
            box(
                ((l + r) * 0.5, -rng().uniform(-0.011, 0.011), z),
                (r - l - 0.009, thick, h / rows - 0.008),
                stain(c, 0.106),
                bevel,
            )


def four_sides(w, d):
    for j in range(4):
        length = w if j % 2 == 0 else d
        p = (
            (0, -d * 0.5, 0)
            if j == 0
            else (
                (w * 0.5, 0, 0)
                if j == 1
                else (0, d * 0.5, 0) if j == 2 else (-w * 0.5, 0, 0)
            )
        )
        with at(p, (0, 0, j * P * 0.5)):
            yield j, length


def plinth(w, d, h=floor0, c=basalt, stepout=0.13):
    body = max(h * 0.66, h - 0.020)
    box((0, 0, body * 0.5), (w + stepout, d + stepout, body), c, 0.022)
    box(
        (0, 0, h - 0.018),
        (w + stepout + 0.101, d + stepout + 0.101, 0.036),
        tone(c, 1.27),
        0.009,
    )


def slab(w, d, z, t=0.162, c=firbeam):
    box((0, 0, z - t * 0.5), (w + 0.105, d + 0.105, t), c, 0.015)


def pos_note(key, v):
    p = source.model.world(v)
    source.model.info[key] = [round(q, 6) for q in (p.x, p.z, -p.y)]


def route_mark(
    key,
    width,
    h,
    kind="walk",
    at_door=O,
    driver=None,
    opening=None,
    axis=None,
    length=2.2,
):
    """A clearance gauge at the specified passage, measured in the open pose."""
    p = source.model.world(at_door)
    n = source.model.linear @ V(F if axis is None else axis)

    def god(v):
        return [round(q, 6) for q in (v.x, v.z, -v.y)]

    spec = dict(
        point=god(p),
        normal=god(n.normalized()),
        width=width,
        height=h,
        length=length,
        kind=kind,
    )
    if driver:
        spec.update(driver=driver, open=opening)
    source.model.info.setdefault("passages", {})[key] = spec


def little_flowers(
    p, w, planter=juniper, buds=("dc5142", "f4b233", "f55d56"), n=None, ear=True
):
    n = n or max(3, round(w / 0.24))
    with at(p):
        # Clay box with a flared lip and paired iron straps under the sill.
        box(O, (w, 0.29, 0.212), planter, 0.022)
        box((0, 0.006, 0.089), (w + 0.054, 0.328, 0.069), tone(planter, 1.15), 0.011)
        box((0, 0.006, 0.127), (w - 0.069, 0.251, 0.023), choc, 0)
        if ear:
            for s in sides:
                box((s * w * 0.318, 0.092, -0.119), (0.058, 0.479, 0.048), iron, 0.004)
                box((s * w * 0.318, 0.292, 0.035), (0.058, 0.049, 0.299), iron, 0.004)
        for j, x in enumerate(row(n, w / n)):
            y = rng().uniform(-0.064, 0.068)
            dz = rng().uniform(0.203, 0.304)
            for s in sides:
                ell(
                    (x + 0.064 * s, y + 0.037 * s, dz * 0.61),
                    (0.176, 0.153, 0.108),
                    stain("50834b", 0.19),
                    rot=(0.37 * s, 0.29 * j, 0.9 * j),
                    n=6,
                    m=3,
                )
            color = rng().choice(buds)
            for k in range(3):
                a = 2.094 * k + j
                ell(
                    (x + 0.069 * cos(a), y - 0.067, dz + 0.056 * sin(a)),
                    (0.067, 0.068, 0.066),
                    stain(color, 0.118),
                    n=6,
                    m=3,
                )
            ell((x, y - 0.126, dz), 0.036, "ffe174", n=6, m=3)


def frame_lite(
    w,
    h,
    c=oldwhite,
    cols=2,
    rows=2,
    deep=0.194,
    glass_col=None,
    drape=False,
    hood=False,
):
    """Glazing with a true reveal and raised muntins, centre at local origin."""
    box(O, (w, 0.022, h), glass_col or wallglass, 0)
    for s in sides:
        box((s * (w * 0.5 - 0.018), 0, 0), (0.098, deep, h + 0.046), c, 0.007)
        box((0, 0, s * (h * 0.5 - 0.029)), (w + 0.063, deep + 0.012, 0.089), c, 0.007)
    for x in range(1, cols):
        box((w * (x / cols - 0.5), -0.019, 0), (0.054, 0.088, h - 0.066), c, 0)
    for j in range(1, rows):
        box((0, -0.031, h * (j / rows - 0.5)), (w - 0.055, 0.078, 0.053), c, 0)
    if hood:
        box(
            (0, -0.057, h * 0.5 + 0.073), (w + 0.282, 0.284, 0.155), tone(c, 1.1), 0.017
        )
        box(
            (0, -0.082, h * 0.5 + 0.164), (w + 0.36, 0.352, 0.049), tone(c, 0.95), 0.009
        )
    if drape:
        for s in sides:
            factor = 0.382 if s == 1 else 0.324
            grid = []
            for j, b in enumerate([0.0, 0.255, 0.718, 1]):
                start = 0.044 + 0.318 * sin(b * P) ** 2
                grid.append(
                    [
                        (
                            (start + (1 - start) * k / 6) * factor * w * s
                            + (0.514 - factor) * w * s,
                            0.127 + 0.024 * sin(2.816 * k),
                            h * (b - 0.474) + (0.018 * sin(2 * k) if not j else 0),
                        )
                        for k in range(7)
                    ]
                )
            surface(
                grid,
                drape if isinstance(drape, str) else "Fffdfa8",
                s > 0,
                back="Ffff2d2",
                thickness=0.006,
            )
        box((0, 0.12, h * 0.51), (w + 0.051, 0.059, 0.053), firbeam, 0)


def hatch(
    x,
    w=1.18,
    b=0.904,
    h=1.416,
    style="plain",
    c=juniper,
    fg=oldwhite,
    cols=2,
    rows=2,
    pot=False,
    glass_col=None,
):
    def draw():
        with at((0, 0, h / 2)):
            frame_lite(
                w,
                h,
                fg,
                cols,
                rows,
                glass_col=glass_col,
                drape=style in ("drape", "leaf", "screen"),
                hood=style in ("stone", "hood"),
            )
            box(
                (0, -0.064, -h * 0.5 - 0.026),
                (w + 0.19, 0.367, 0.105),
                fg if style != "stone" else sillstone,
                0.018,
            )
            if style in ("shut", "leaf", "slat", "screen"):
                u = 0.423 * w
                for s in sides:
                    with at((s * (w * 0.5 + u * 0.5 + 0.074), -0.146, 0)):
                        box(O, (u, 0.079, h + 0.026), stain(c, 0.034), 0.01)
                        if style in ("slat", "screen"):
                            n = max(4, round((h - 0.11) / 0.141))
                            for j in row(n, (h - 0.1) / n):
                                box(
                                    (0, -0.057, j),
                                    (u - 0.062, 0.067, 0.112),
                                    tone(c, 1.102),
                                    0,
                                    (0.412, 0, 0),
                                )
                        else:
                            for j in row(2, u / 3):
                                box(
                                    (j, -0.042, 0),
                                    (0.009, 0.009, h - 0.013),
                                    tone(c, 0.62),
                                    0,
                                )
                        for v in sides:
                            box(
                                (0, -0.043, v * h * 0.455),
                                (u * 0.96, 0.054, 0.085),
                                tone(c, 1.146),
                                0,
                            )
                            box(
                                (-s * 0.388 * u, 0.002, v * h * 0.351),
                                (0.33 * u, 0.139, 0.061),
                                iron,
                                0.006,
                            )
                        if style in ("leaf", "shut"):
                            with at((0, -0.052, h * 0.162)):
                                poly(
                                    [(0, 0.125), (0.073, 0), (0, -0.125), (-0.073, 0)],
                                    0,
                                    0.022,
                                    tone(c, 0.48),
                                    F,
                                )
        if pot:
            little_flowers(
                (0, -0.252, -0.18),
                w + 0.043,
                c,
                **(pot if isinstance(pot, dict) else {})
            )

    return (x, w, b, h, draw)


def entry(
    x,
    w=1.216,
    b=0,
    h=2.363,
    c=juniper,
    number=None,
    name="Door",
    key="Entry",
    stepstone=True,
):
    def draw():
        frontdoor(
            (0, w, 0, h),
            c,
            key=name,
            number=number or str(1 + (source.model.seed * 17) % 79),
            swing=(-96, 0),
            spindle=0.123,
        )
        if stepstone:
            box((0, -0.287, -0.058), (w + 0.392, 0.586, 0.113), sillstone, 0.014)
            box((0, -0.483, -0.1355), (w + 0.571, 0.797, 0.061), basalt, 0.017)
        if key:
            socket(key, (0, -0.526, 0.008))
            route_mark(
                key,
                round(w - 0.406, 3),
                min(2.066, h - 0.172),
                at_door=(0, 0, 0.048),
                driver=name,
                opening=-96,
                length=1.62,
            )

    return (x, w, b, h, draw)


def opening(x, w, b, h, fn=None):
    return (x, w, b, h, fn)


def bond(w, h, bays, c=plaster, z=0, t=0.174):
    """Full-thickness openings. Zero-width joints are omitted at floor lines."""
    cuts = [(x - u / 2, x + u / 2, z + y, z + y + v) for x, u, y, v, _ in bays]
    # A continuous outer skin. Paired faces share the sample coordinates
    # used for lighting so reveals cannot stain a whole strip of plaster.
    for j, (a, b, p, q) in enumerate(cuts):
        assert (
            -w * 0.5 - 0.001 <= a < b <= w * 0.5 + 0.001
            and z - 0.001 <= p < q <= z + h + 0.001
        ), (w, h, a, b, p, q)
        for i, u, v, y in cuts[j + 1 :]:
            assert b <= i + 0.001 or u <= a + 0.001 or q <= v + 0.001 or y <= p + 0.001

    def spans(values, margin=0.293):
        marks = sorted(set(round(x, 6) for x in values))
        out = [marks[0]]
        for a, b in zip(marks, marks[1:]):
            if b - a > 2 * margin + 0.412:
                out.extend([a + margin, b - margin])
            elif b - a > 0.534:
                out.append(0.5 * (a + b))
            out.append(b)
        return list(zip(out, out[1:]))

    xs = spans([-w * 0.5, w * 0.5] + [u for line in cuts for u in line[:2]])
    zs = spans([z, z + h] + [u for line in cuts for u in line[2:]])
    cells = {
        (i, k)
        for i, (a, b) in enumerate(xs)
        for k, (p, q) in enumerate(zs)
        if not any(
            l < (a + b) * 0.5 < r and bottom < (p + q) * 0.5 < top
            for l, r, bottom, top in cuts
        )
    }
    verts = []
    faces = []
    for i, k in sorted(cells):
        a, b = xs[i]
        p, q = zs[k]
        n = len(verts)
        verts.extend(
            [
                (x, y, zz)
                for y in (-t * 0.5, t * 0.5)
                for x, zz in ((a, p), (b, p), (b, q), (a, q))
            ]
        )
        faces.extend([(n, n + 1, n + 2, n + 3), (n + 7, n + 6, n + 5, n + 4)])
        for j, adj in enumerate(((i, k - 1), (i + 1, k), (i, k + 1), (i - 1, k))):
            if adj not in cells:
                x, y = n + j, n + (j + 1) % 4
                faces.append((y, x, x + 4, y + 4))
    if faces:
        facet(verts, faces, c)
    for x, u, y, v, fn in bays:
        if fn:
            with at((x, 0, z + y)):
                fn()


def dado(w, h=0.575, c="b0a08f", a=0, b=None, course=False):
    if b is None:
        b = w * 0.5
    with at(((a + b) * 0.5, -0.092, 0)):
        l = b - a
        if l < 0.011:
            return
        box((0, 0, h * 0.5), (l, 0.067, h), stain(c, 0.034), 0.003)
        if course:
            with at((0, -0.045, 0)):
                brickwork(l, h, c, 2, 0.072, 0.7, 0.012)
        box((0, -0.018, h), (l + 0.007, 0.153, 0.074), tone(c, 1.149), 0.009)


def level(w, d, z, h, finish, faces, beam_c=None, sockle=False, cornice=None):
    """The four lists in faces are front, right, rear and left respectively."""
    assert len(faces) == 4
    with at((0, 0, z)):
        for j, length in four_sides(w, d):
            if faces[j] is None:
                continue
            bays = faces[j]
            color = finish[j] if isinstance(finish, tuple) else finish
            bond(length + 0.003 if j % 2 == 0 else length - 0.17, h, bays, color)
            if sockle:
                last = -length * 0.5 - 0.072
                for x, u, y, v, fn in sorted(bays):
                    if y >= 0.678:
                        continue
                    if x - u * 0.5 - last > 0.215:
                        dado(
                            length,
                            c=sockle if sockle != True else "b6a290",
                            a=last,
                            b=x - u * 0.5 - 0.117,
                            course=j in (0, 1),
                        )
                    last = x + u * 0.5 + 0.117
                if last < length * 0.5 - 0.023:
                    dado(
                        length,
                        c=sockle if sockle != True else "b6a290",
                        a=last,
                        b=length * 0.5 + 0.072,
                        course=j in (0, 1),
                    )
            if cornice:
                box(
                    (0, -0.118, h - 0.151),
                    (length + 0.324, 0.136, 0.158),
                    cornice,
                    0.012,
                )
        if beam_c:
            for x in sides:
                for y in sides:
                    box(
                        (x * w * 0.5, y * d * 0.5, h * 0.5),
                        (0.291, 0.295, h + 0.021),
                        beam_c,
                        0.017,
                    )
            for j, l in four_sides(w, d):
                box((0, -0.139, h - 0.142), (l, 0.167, 0.213), beam_c, 0.016)


def simple_row(xs, style="plain", c=lagoon, w=1.173, b=0.91, h=1.423, **kwargs):
    return [hatch(x, w, b, h, style, c, **kwargs) for x in xs]


def roof_pane(
    w,
    d,
    c,
    profile="pantile",
    rim_c=oldwhite,
    edge=True,
    pan=0,
    lap=0,
    seam_stop=0,
    flashing=0,
):
    """Slope runs from local Y=0 at the ridge down to Y=d at the eave.
    Each course has a solid shadow lip. Projected tiles taper with perspective.
    """
    # Low-detail underside. Visible seams are modelled on the outer face only.
    if profile == "rooflight":
        bays = 3
        for j, x in enumerate(row(bays, w / bays)):
            # Glass strip in each bay. Leave a solid band at the top and foot.
            width = w / bays
            cut = width * 0.317
            for s in sides:
                l = (width - cut) * 0.5
                box(
                    (x + s * (l + cut) * 0.5, d * 0.5, 0.036),
                    (l - 0.004, d, 0.144),
                    stain(c, 0.041),
                    0.003,
                )
                for u in (0.146, 0.5, 0.851):
                    box(
                        (x + s * (cut * 0.5 + u * l), d * 0.5, 0.118),
                        (0.056, d, 0.062),
                        tone(c, 1.142),
                        0.006,
                    )
                box((x + s * cut * 0.5, d * 0.5, 0.026), (0.127, d, 0.193), tin, 0.006)
            box((x, d * 0.5, 0.017), (cut, d - 0.487, 0.053), "G90bfd2", 0)
            for side in sides:
                box(
                    (x, d * 0.5 + side * (d * 0.5 - 0.156), 0.014),
                    (cut, 0.313, 0.121),
                    c,
                    0.011,
                )
            for y in row(5, (d - 0.654) / 4):
                box((x, d * 0.5 + y, 0.052), (cut, 0.083, 0.157), tin, 0.006)
    else:
        box((0, d * 0.5, 0), (w, d, 0.12), firbeam, 0.011)
    if profile == "seam":
        # The metal skin of a lean-to slips behind its ledger at the wall.
        box((0, (d - flashing) * 0.5, 0.067), (w, d + flashing, 0.047), c, 0)
        n = ceil(w / 0.536)
        for k in range(n + 1):
            box(
                (w * (k / n - 0.5), d * 0.5, 0.104),
                (0.055, d - 2 * seam_stop, 0.047),
                stain(c, 0.12),
                0.006,
            )
    elif profile != "rooflight":
        count = max(2, round(d / (0.456 if profile == "pantile" else 0.354)))
        cols = pan or max(3, round(w / (0.399 if profile == "pantile" else 0.459)))
        dy = d / count
        pitch = w / cols
        for j in range(count):
            y = j * dy
            tint = stain(c, 0.053)
            # Course lips cast a broken horizontal shadow which reads from road level.
            box(
                (0, y + 0.506 * dy, 0.092),
                (w, dy * 1.013, 0.077),
                tint,
                0,
                (0.085, 0, 0),
            )
            if profile == "pantile":
                for k, x in enumerate(row(cols, pitch)):
                    tint2 = stain(tint, 0.08)
                    a, b = y, y + dy * 1.019
                    x -= pitch * 0.392
                    # Folded ridge over each pan. Shared seams stay crisp and cheap.
                    rings = [
                        [
                            (x + u, Y, z + v)
                            for u, v in [
                                (-0.076, 0),
                                (-0.049, 0.05),
                                (0.006, 0.071),
                                (0.059, 0.044),
                                (0.076, 0),
                            ]
                        ]
                        for Y, z in [(a, 0.094), (b, 0.137)]
                    ]
                    skin(rings, tint2, flat=True)
            elif profile == "slate":
                for k in range(cols + j % 2):
                    a, b = max(-0.5 * w, pitch * (k - j % 2 * 0.5) - 0.5 * w), min(
                        0.5 * w, pitch * (k + 1 - j % 2 * 0.5) - 0.5 * w
                    )
                    box(
                        ((a + b) * 0.5, y + 0.486 * dy, 0.135),
                        (b - a - 0.009, dy * 0.966, 0.022),
                        stain(tint, 0.137),
                        0,
                        (0.085, 0, 0),
                    )
    if edge:
        for s in sides:
            box(
                (s * w * 0.5, d * 0.5, 0.006),
                (0.172 + lap, d + 0.113, 0.261),
                rim_c,
                0.018,
            )
    box((0, d - 0.022, -0.028), (w + 0.126, 0.139, 0.203), rim_c, 0.011)


def ridge_tiles(w, z, c=terracotta, tile=True):
    count = ceil(w / 0.556) if tile else 1
    for x in row(count, w / count):
        with at((x, 0, z), rot=SIDE):
            poly(
                [
                    (-0.194, -0.071),
                    (-0.159, 0.044),
                    (-0.106, 0.114),
                    (0, 0.155),
                    (0.108, 0.12),
                    (0.167, 0.055),
                    (0.194, -0.071),
                ],
                0,
                w / count - 0.003,
                stain(c, 0.06),
            )


def gable_roof(
    w,
    d,
    r,
    c,
    profile="pantile",
    trim_c=oldwhite,
    barge=True,
    pan=0,
    lap=0,
    seam_stop=0,
):
    """Centred ridge along X, eaves at local 0."""
    length = hypot(d * 0.5, r)
    for s in sides:
        with at((0, 0, r), (-s * atan2(2 * r, d), 0, 0), scale=(1, s, 1)):
            roof_pane(
                w,
                length,
                c,
                profile,
                trim_c,
                barge,
                pan,
                lap if s > 0 else 0,
                seam_stop,
            )
    ridge_tiles(w, r + 0.17, tone(c, 1.08), profile != "seam")
    for s in sides:
        with at((s * w * 0.5, 0, r), rot=SIDE):
            poly(
                [
                    (-0.156, -0.116),
                    (0.156, -0.116),
                    (0.096, 0.123),
                    (0, 0.162),
                    (-0.096, 0.123),
                ],
                0,
                0.198,
                trim_c,
            )
            disk((0, 0.012, 0.105 * s), 0.046, 0.019, brass, Z, 0, n=8)


def round_window(x, z, r=0.479, c=oldwhite, cross=True, back=True):
    with at((x, -0.135, z)):
        if back:
            disk((0, 0.019, 0), r, 0.071, "345462", n=20)
        disk(O, r, 0.051, wallglass, n=22)
        ring((0, -0.035, 0), r, 0.072, c, Y, n=24, k=7)
        ring((0, -0.028, 0), r + 0.075, 0.039, tone(c, 0.91), Y, n=22, k=5)
        if cross:
            box((0, -0.059, 0), (r * 1.877, 0.068, 0.061), c, 0)
            box((0, -0.059, 0), (0.061, 0.068, r * 1.877), c, 0)


def gable(
    w,
    d,
    z,
    r,
    c,
    tile=terracotta,
    front=True,
    rim=oldwhite,
    ends="round",
    over=0.504,
    profile="pantile",
    name="Roof",
    inset=0,
    lap=0,
    seam_stop=0,
):
    """Plaster attic with a lift-off roof. front=True faces the ridge end to the road."""
    if front:
        w, d = d, w
    slope = 2 * r / d
    with at((0, 0, z), rot=(0, 0, P * 0.5 if front else 0)):
        for t in sides:
            with at((t * (w * 0.5 - inset), 0, 0), rot=(0, 0, t * P * 0.5)):
                poly(
                    [
                        (-d * 0.5 - 0.029, -0.009),
                        (d * 0.5 + 0.029, -0.009),
                        (0, r + 0.053),
                    ],
                    0,
                    0.031 if c.startswith("G") else 0.174,
                    c,
                    F,
                )
                if ends == "round":
                    round_window(0, r * 0.342, min(0.524, r * 0.174), rim)
                if ends == "slats":
                    for j in range(5):
                        center = r * 0.248 + min(0.141, r * 0.104) * j
                        span = min(1.329 - 0.115 * j, 2 * (r - center - 0.148) / slope)
                        if span > 0.11:
                            box(
                                (0, -0.106, center),
                                (span, 0.189, min(0.112, r * 0.086)),
                                rim,
                                0,
                                (0.39, 0, 0),
                            )
                if ends == "struts":
                    for s in sides:
                        beam(
                            (0, -0.125, 0.096),
                            (d * 0.229 * s, -0.125, r * 0.489),
                            0.142,
                            rim,
                            0.011,
                        )
                    box((0, -0.129, r * 0.5), (0.128, 0.142, r), rim, 0.009)
                if callable(ends):
                    ends(t)
        # Saw the exposed ends of the posts and wall plates to the actual roof
        # slope. A rectangular plate otherwise pierces thin standing seam zinc.
        if profile in ("seam", "rooflight", "slate", "pantile"):
            inverse = source.model.linear.inverted()
            for vertex in source.model.active.v:
                v = inverse @ (vertex - source.model.offset)
                if (
                    abs(v.x) > w * 0.5 + 0.235
                    or not d * 0.5 - 0.174 < abs(v.y) < d * 0.5 + 0.242
                ):
                    continue
                if -0.42 < v.z <= 0.094:
                    cap = max(-0.324, slope * (d * 0.5 - abs(v.y)) + 0.028)
                    if cap < 0.096:
                        v.z = -0.42 + (0.42 + v.z) * (0.42 + cap) / 0.516
                        vertex[:] = source.model.world(v)
        for s in sides:
            box(
                ((w * 0.5 - inset + 0.113) * s, 0, -0.058),
                (0.185, d - 0.084, 0.198),
                rim,
                0.009,
            )
        with part(name, (0, 0, r)) if name else at():
            with at((0, 0, -over * slope)):
                gable_roof(
                    w + over * 2,
                    d + over * 2,
                    r + over * slope,
                    tile,
                    profile,
                    rim,
                    lap=lap,
                    seam_stop=seam_stop,
                )
            for s in sides:
                for x in row(max(3, round(w / 1.26)), w / max(3, round(w / 1.26))):
                    beam(
                        (x, s * (d * 0.5 - 0.525), slope * 0.525 - 0.138),
                        (
                            x,
                            s * (d * 0.5 + over - 0.088),
                            -slope * (over - 0.088) - 0.138,
                        ),
                        0.193,
                        stain(firbeam),
                        0.011,
                    )
                tube(
                    [
                        (
                            -w * 0.5 - over,
                            s * (d * 0.5 + over + 0.076),
                            -over * slope - 0.063,
                        ),
                        (
                            w * 0.5 + over,
                            s * (d * 0.5 + over + 0.076),
                            -over * slope - 0.063,
                        ),
                    ],
                    0.077,
                    tin,
                    n=8,
                )
            socket((name or "Eaves") + "_Ridge", (0, 0, r + 0.323))


def coalstack(p, h=2.04, c="a45338", n=2):
    with at(p):
        box((0, 0, h * 0.5), (0.731, 0.66, h), c, 0.018)
        for j in range(3):
            s = sides[j % 2]
            box(
                (0.22 * s, -0.326, h - 0.482 - 0.196 * j),
                (0.245, 0.031, 0.119),
                stain(c, 0.317),
                0.014,
            )
            box(
                (0.361 * s, 0.166, h - 0.747 - 0.258 * j),
                (0.048, 0.296, 0.154),
                tone(c, 1.24),
                0.018,
            )
        box((0, 0, h - 0.171), (0.839, 0.751, 0.126), tone(c, 0.775), 0.008)
        box((0, 0, h - 0.057), (0.927, 0.83, 0.141), sillstone, 0.016)
        for x in row(n, 0.397):
            lathe(
                (x, 0, h),
                [
                    (0.141, 0),
                    (0.175, 0.084),
                    (0.134, 0.222),
                    (0.183, 0.236),
                    (0.181, 0.291),
                    (0.097, 0.295),
                    (0.093, 0.161),
                ],
                terracotta,
                12,
            )
            cyl((x, 0, h + 0.183), 0.094, 0.029, ink, n=12, b=0)


def pullout(p, w, d, c=vermilion, flavor=oldwhite, n=9, depth=0.44, hinged=False):
    with at(p):
        pitch = w / n
        for j, x in enumerate(row(n, pitch)):
            a = c if j % 2 == 0 else flavor
            section = [
                (0, depth),
                (-d * 0.347, depth * 0.946),
                (-d * 0.695, depth * 0.71),
                (-d * 0.898, depth * 0.36),
                (-d, 0.013),
            ]
            with at((x, 0, 0), rot=SIDE):
                poly(
                    section + [(u, v - 0.036) for u, v in section[::-1]],
                    0,
                    pitch - 0.001,
                    "F" + a[-6:],
                )
            with at((x, -d, 0)):
                poly(
                    [(-pitch * 0.5, 0.016), (pitch * 0.5, 0.016)]
                    + [
                        (
                            pitch * 0.499 * cos(k * P / 7),
                            -0.076 - pitch * 0.341 * sin(k * P / 7),
                        )
                        for k in range(8)
                    ],
                    0,
                    0.041,
                    "F" + a[-6:],
                    F,
                )
        tube([(-w * 0.5, 0, depth), (w * 0.5, 0, depth)], 0.043, iron, n=8)
        for s in sides:
            x = s * (w * 0.5 - 0.097)
            tube(
                [
                    (x, -0.681 if hinged else 0.046, 0.051 if hinged else -0.221),
                    (x, -d, 0),
                    (x, 0, depth),
                ],
                0.033,
                iron,
                n=8,
            )
            cyl((x, -d, -0.031), 0.053, 0.162, brass, X, b=0, n=10)


def balcony(p, w, d=0.968, c=firbeam, boards=False, blooms=False, height=1.014, t=0):
    with at(p):
        box((0, -d * 0.5, 0), (w, d, 0.179), c, 0.015)
        for i in range(3):
            length = w - 0.101 if i == 0 else d - 0.059
            x = [0, (w - 0.111) * 0.5, -(w - 0.111) * 0.5][i]
            y = [0.05 - d, -d * 0.5, -d * 0.5][i]
            with at((x, y, 0), (0, 0, [0, P * 0.5, -P * 0.5][i])):
                for z, size in [(height, 0.112), (0.21, 0.088)]:
                    box((0, 0, z), (length + 0.118, 0.111, size), c, 0.011)
                n = max(1, round(length / (0.213 if boards else 0.173)))
                for j, u in enumerate(row(n, length / n)):
                    if boards:
                        r = length / n * 0.49
                        with at((u, 0, height * 0.5 + 0.08)):
                            poly(
                                [
                                    (-r, -0.383),
                                    (r, -0.383),
                                    (r, -0.192),
                                    (r * 0.47, -0.083),
                                    (r * 0.725, 0.054),
                                    (r, 0.113),
                                    (r, 0.372),
                                    (-r, 0.372),
                                    (-r, 0.113),
                                    (-r * 0.725, 0.054),
                                    (-r * 0.47, -0.083),
                                    (-r, -0.192),
                                ],
                                0,
                                0.068,
                                stain(c),
                                F,
                            )
                    else:
                        box(
                            (u, 0, height * 0.5 + 0.081),
                            (0.042, 0.043, height - 0.143),
                            c,
                            0,
                        )
        for s in sides:
            for y in [-d + 0.051, -0.089]:
                box(
                    (s * (w - 0.111) * 0.5, y, height * 0.5),
                    (0.14, 0.145, height + 0.106),
                    c,
                    0.013,
                )
                cyl(
                    (s * (w - 0.111) * 0.5, y, height + 0.064),
                    0.122,
                    0.087,
                    tone(c, 1.215),
                    n=4,
                    b=0.006,
                    r2=0.058,
                )
        for x in row(1 + ceil(w / 1.871), (w - 0.358) / ceil(w / 1.871)):
            beam(
                (x, -0.056, -0.51),
                (x, -d * 0.871, -0.084),
                0.128,
                tone(c, 0.803),
                0.013,
            )
        if blooms:
            n = round(w / 2)
            for x in row(n, w / (n + 0.115)):
                little_flowers(
                    (x, -d - 0.127, 0.821),
                    w / n * 0.76,
                    stain(vermilion, 0.116),
                    buds=("ff3b41", "f23053", "fd583a", "fe8e75"),
                )


def arbor(p, w, h, c=juniper):
    with at(p):
        for s in sides:
            for v in sides:
                box((s * 0.454 * w, v * 0.318, h * 0.5), (0.122, 0.12, h), c, 0.01)
            for j in range(6):
                box(
                    (s * 0.454 * w, 0, 0.357 + j * 0.392),
                    (0.066, 0.668, 0.073),
                    c,
                    0.008,
                )
            box((0, s * 0.317, h), (w + 0.276, 0.163, 0.142), c, 0.011)
        for u in row(9, w / 8):
            box((u, 0, h + 0.103), (0.111, 1.066, 0.119), tone(c, 1.087), 0.008)
        path = [
            (-w * 0.449, -0.226, 0.034),
            (-w * 0.449, -0.322, h - 0.25),
            (-w * 0.396, -0.294, h + 0.153),
            (w * 0.39, -0.358, h + 0.088),
            (w * 0.451, -0.343, h - 0.061),
            (w * 0.45, -0.267, 0.048),
        ]
        tube(path, 0.047, board("60482b"))
        for a, b in zip(path, path[1:]):
            m = ceil((V(a) - V(b)).length / 0.181)
            for j in range(m):
                t = j / m
                x, y, z = V(a).lerp(V(b), t)
                u = V((x + 0.101 * sin(j * 3.71), y + 0.068 * sin(4.82 * j), z))
                ell(u, (0.197, 0.19, 0.211), stain("60863e", 0.202), n=7, m=4)
                if j % 3:
                    q = u + V((0.078 * sin(j * 1.882), -0.178, 0.029))
                    ell(q, (0.138, 0.079, 0.147), stain("d4344e", 0.135), n=8, m=4)
                    ell(
                        q + V((0.014, -0.058, 0.034)),
                        (0.072, 0.044, 0.068),
                        stain("fb7689"),
                        n=8,
                        m=4,
                    )


def downspout(x, y, z, dx=0, dy=0.462, c=tin, foot=0.223):
    tube(
        [
            (x + dx, y + dy, z),
            (x + dx, y + dy, z - 0.117),
            (x, y, z - 0.423),
            (x, y, foot + 0.208),
            (x, y, foot + 0.125),
            (x + dx * 0.363, y + dy * 0.479, foot),
        ],
        0.064,
        c,
        n=9,
    )
    for zz in (foot + 0.478, z - 0.586):
        cyl((x, y, zz), 0.079, 0.071, tone(c, 0.715), b=0, n=10)


def ridge_porch(p, w, d, z, c=oldwhite, cap=terracotta, r=0.81, posts=True):
    """A projecting gable. Post feet at supplied floor. Back edge against facade."""
    with at(p):
        for s in sides:
            x = s * (w * 0.5 - 0.224)
            box((x, -0.5 * d, z - 0.071), (0.174, d, 0.217), c, 0.013)
            if posts:
                box((x, -d + 0.16, 0.211), (0.277, 0.264, 0.422), sillstone, 0.019)
                box((x, -d + 0.16, z * 0.5), (0.156, 0.156, z), c, 0.012)
                box(
                    (x, -d + 0.16, z - 0.571),
                    (0.182, 0.184, 0.105),
                    tone(c, 0.882),
                    0.011,
                )
                beam(
                    (x, -d + 0.16, z - 0.77),
                    (x, -d + 0.807, z - 0.094),
                    0.126,
                    c,
                    0.009,
                )
            else:
                box((x, 0, z - 0.418), (0.162, 0.191, 0.907), c, 0.01)
                beam((x, 0, z - 0.857), (x, -d + 0.14, z - 0.11), 0.126, c, 0.009)
        box((0, 0.084 - d, z - 0.053), (w - 0.201, 0.144, 0.157), c, 0.011)
        for s in sides:
            beam(
                (s * (w * 0.5 - 0.212), 0.084 - d, z - 0.053),
                (0, 0.084 - d, z + r - 0.031),
                0.132,
                c,
                0.007,
            )
        box((0, 0.085 - d, z + 0.39 * r), (0.113, 0.132, r), c, 0.011)
        with at((0, -0.5 * d, z), (0, 0, P * 0.5)):
            gable_roof(d + 0.162, w, r, cap, "seam", c)


def dormer_head(p, w, h, r, l, c=plaster, cap=terracotta, trim_c=oldwhite, muntins=2):
    """Front walls close the dormer. Triangular cheeks die into the roof below."""
    with at(p):
        # Interior lining below the sill meets the main roof.
        spec = hatch(0, w * 0.674, 0.314, h - 0.468, fg=trim_c, cols=muntins)
        bond(w, h, [spec], c)
        poly(
            [(-w * 0.5, h - 0.009), (w * 0.5, h - 0.009), (0, h + r + 0.013)],
            0,
            0.145,
            c,
            F,
        )
        for s in sides:
            with at((s * w * 0.5, 0, 0), rot=SIDE):
                poly([(0, 0), (l, h - 0.007), (0, h)], 0, 0.132, c)
            box((s * w * 0.5, -0.062, h * 0.5), (0.133, 0.134, h), trim_c, 0.008)
        box((0, -0.067, h), (w + 0.116, 0.139, 0.122), trim_c, 0.009)
        with at((0, l * 0.5, h - 0.067), rot=(0, 0, P / 2)):
            gable_roof(l + 0.531, w + 0.318, r + 0.103, cap, "seam", trim_c)


def hip_roof(
    w, d, z, r, c, flat=0.116, e=0.401, edge=oldwhite, style="tile", name="Roof"
):
    """Hipped roof with mitred hips and a level ring at the crown."""
    a, b = w * 0.5 + e, d * 0.5 + e
    minimum = min(a, b)
    u, v = a - minimum * (1 - flat), b - minimum * (1 - flat)
    height = r + e * r / max(0.5, minimum * (1 - flat) - e)
    with at((0, 0, z + r - height)), part(name, (0, 0, height)) if name else at():

        def loop(x, y, z):
            return [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]

        skin([loop(a, b, -0.141), loop(a, b, 0.0), loop(u, v, height)], c, flat=True)
        for j, length in four_sides(2 * a, 2 * b):
            l = length * 0.5
            run = minimum * (1 - flat)
            box((0, -0.013, -0.092), (length + 0.164, 0.191, 0.223), edge, 0.013)
            box(
                (0, 0.074, -0.196),
                (length - 0.015, 0.167, 0.094),
                tone(edge, 0.801),
                0.007,
            )
            if style == "tile":
                count = max(3, round(hypot(run, height) / 0.427))
                for k in range(count):
                    f, t = k / count, (k + 1) / count
                    end, src = l - t * run, l - f * run

                    def face(q, tint):
                        # One trapezoidal course, positive slope toward the ridge.
                        rows = []
                        for dy in (0, 0.073):
                            rows.append(
                                [
                                    (-src, run * f, f * height + dy - 0.012),
                                    (src, run * f, f * height + dy - 0.012),
                                    (end, run * t, t * height + dy - 0.077),
                                    (-end, run * t, t * height + dy - 0.077),
                                ]
                            )
                        skin(rows, tint, flat=True)

                    face(f, stain(c, 0.059))
                n = round((l * 2) / 0.41)
                for x in row(n, l * 2 / n):
                    depth = min(run, l - abs(x))
                    stick(
                        (x, -0.039, 0.086),
                        (x, depth, 0.044 + height * depth / run),
                        0.046,
                        tone(c, 1.09),
                        n=5,
                    )
            elif style == "metal":
                n = ceil((l * 2) / 0.624)
                for x in row(n, l * 2 / n):
                    depth = min(run, l - abs(x))
                    beam(
                        (x, -0.011, 0.032),
                        (x, depth, 0.032 + height * depth / run),
                        0.062,
                        tone(c, 1.086),
                        0.004,
                    )
        for s in sides:
            for t in sides:
                stick(
                    (a * s, b * t, 0.036),
                    (u * s, v * t, height + 0.076),
                    0.119,
                    tone(c, 1.119),
                    n=9,
                )
        box(
            (0, 0, height + 0.062),
            (u * 2 + 0.116, v * 2 + 0.116, 0.117),
            tone(c, 0.96),
            0.028,
        )
        key = (name or "Cap") + "_Ridge"
        if name is None and ("Mount_" + key) in source.model.parts:
            key += "_" + str(
                1 + sum(k.startswith("Mount_Cap_Ridge") for k in source.model.parts)
            )
        socket(key, (0, 0, height + 0.121))


def turret(
    at_p,
    r,
    h,
    c=apricot,
    cap=shale,
    rise=2.573,
    frame=oldwhite,
    sections=10,
    loft=2,
    skip=(),
    top=True,
    rim=0.277,
):
    """Radius to flats of an octagonal or decagonal tower. Skip party walls behind the join."""
    n = sections
    side = 2 * r * tan(P / n)
    rad = r / cos(P / n)
    with at(at_p):
        with at(rot=(0, 0, -P / 2 - P / n)):
            cyl((0, 0, 0.293), rad + 0.087, 0.586, basalt, n=n, b=0.013)
            for m in range(loft):
                end = (m + 1) * h / loft
                cyl((0, 0, end - 0.146), rad + 0.076, 0.146, frame, n=n, b=0.011)
                cyl((0, 0, end - 0.062), rad + 0.146, 0.096, frame, n=n, b=0.009)
        for j in range(n):
            if j in skip:
                continue
            with at(rot=(0, 0, j * T / n)), at((0, -r, 0)):
                for k in range(loft):
                    dh = h / loft
                    lights = []
                    if side > 0.771 and (j % 2 == 0 or sections <= 8):
                        lights.append(
                            hatch(
                                0,
                                side * 0.627,
                                dh * 0.261,
                                dh * 0.512,
                                "plain",
                                fg=frame,
                                cols=2,
                                rows=3,
                            )
                        )
                    bond(side + 0.041, dh, lights, c, z=k * dh)
                    box(
                        (side * 0.501, -0.066, k * dh + dh * 0.5),
                        (0.095, 0.138, dh),
                        tone(frame, 0.91),
                        0.005,
                    )
        if top:
            with at((0, 0, h), rot=(0, 0, -P / 2 - P / n)):
                for i in range(8):
                    a = i / 8
                    b = (i + 1) / 8
                    r0 = (rad + rim) * (1 - a) ** 1.16
                    r1 = (rad + rim) * (1 - b) ** 1.16
                    cyl(
                        (0, 0, rise * (a + b) * 0.5),
                        r0 + 0.098,
                        rise / 8 + 0.036,
                        stain(cap, 0.062),
                        n=n,
                        b=0,
                        r2=r1 + 0.046,
                    )
                for x, y in circle(n):
                    tube(
                        [
                            (
                                (rad + rim + 0.083) * x * (1 - k / 5) ** 1.16,
                                (rad + rim + 0.083) * y * (1 - k / 5) ** 1.16,
                                rise * k / 5 + 0.017,
                            )
                            for k in range(6)
                        ],
                        0.043,
                        tone(cap, 1.19),
                        n=6,
                    )
                cyl((0, 0, 0.017), rad + rim + 0.098, 0.145, frame, n=n, b=0.011)
                cyl((0, 0, rise + 0.149), 0.065, 0.491, brass, n=9)
                ell((0, 0, rise + 0.353), 0.174, brass, n=14)


def garden_pot(x, y, z, c=terracotta, r=0.339, greenery=True):
    with at((x, y, z), scale=r):
        lathe(
            O,
            [
                (0.647, 0),
                (0.759, 0.076),
                (0.885, 0.997),
                (1.017, 1.029),
                (1.006, 1.273),
                (0.84, 1.277),
                (0.78, 0.947),
            ],
            c,
            14,
        )
        cyl((0, 0, 1.156), 0.842, 0.033, choc, n=12, b=0)
        if greenery:
            for j in range(7):
                with at((0, 0, 1.109), (0, 0, j * 2.41)):
                    lobe(
                        (0, 0.168, 0),
                        (0.51, 1.51 + j * 0.14, 1.4),
                        stain("568546", 0.229),
                        rot=(0.691 + j * 0.109, 0.089, 0.42),
                        n=4,
                    )


def glass_roof(w, d, r, c=juniper, material=wallglass, name="GlassRoof", spacing=0.711):
    with part(name, (0, 0, r)) if name else at():
        for s in sides:
            length = hypot(w * 0.5, r)
            pitch = atan2(r, w * 0.5)
            with at((0, 0, r), (0, pitch * s, 0), scale=(s, 1, 1)):
                box((length * 0.5, 0, 0), (length + 0.154, d + 0.2, 0.042), material, 0)
                n = ceil(d / spacing)
                for y in row(n + 1, d / n):
                    box((length * 0.5, y, 0), (length + 0.207, 0.072, 0.127), c, 0.006)
                for x in row(4, length / 3):
                    box((x + 0.5 * length, 0, 0.017), (0.053, d + 0.147, 0.082), c, 0)
            with at((0, s * d * 0.5, 0)):
                poly([(-w * 0.5, 0), (w * 0.5, 0), (0, r)], 0, 0.026, material, F)
                for j in range(-2, 3):
                    x = j * w / 6
                    h = r * (1 - abs(2 * x / w))
                    box((x, 0, h * 0.5), (0.067, 0.127, h), c, 0)
            box((s * w * 0.5, 0, 0), (0.153, d + 0.179, 0.186), c, 0.009)
        box((0, 0, r + 0.058), (0.117, d + 0.306, 0.127), c, 0.011)


def flat_coping(w, d, z, edge=oldwhite, h=0.357, top="83766e", name="Roof"):
    with at((0, 0, z)), part(name) if name else at():
        box((0, 0, 0), (w + 0.376, d + 0.376, 0.242), edge, 0.021)
        box((0, 0, 0.133), (w + 0.105, d + 0.105, 0.084), top, 0.017)
        for j, u in four_sides(w, d):
            box((0, 0, h * 0.5 + 0.1), (u + 0.099, 0.192, h), edge, 0.008)
            box((0, 0, h + 0.124), (u + 0.201, 0.276, 0.082), tone(edge, 0.916), 0.011)


def chimney_can(p, c=iron):
    with at(p):
        cyl((0, 0, 0.316), 0.113, 0.641, c, n=12)
        cyl((0, 0, 0.637), 0.152, 0.111, c, n=12)
        cyl((0, 0, 0.772), 0.272, 0.225, c, n=12, r2=0.041)


def flue_course(w, d, z, c="a7765e"):
    for j, l in four_sides(w, d):
        box((0, -0.043, z), (l + 0.236, 0.19, 0.183), c, 0.013)
        box((0, -0.076, z + 0.118), (l + 0.289, 0.23, 0.063), tone(c, 1.134), 0.011)


def stone_arch(w, h, r=None, c=sillstone, piers=sides):
    """Arcade centred at local X. Clear aisle width w and spring line h."""
    r = r or min(w * 0.46, 0.813)
    edge = w * 0.5

    def pt(k, d):
        return ((edge + d) * cos(k * P / 13), h + (r + d) * sin(k * P / 13))

    outline = [pt(k, 0) for k in range(14)] + [
        (-edge, h + r + 0.33),
        (edge, h + r + 0.33),
    ]
    poly(outline, 0, 0.356, c, F)
    for k in range(13):
        rise = 0.286 if k == 6 else 0.187
        poly(
            [pt(k, 0), pt(k + 0.993, 0), pt(k + 0.993, rise), pt(k, rise)],
            0.029,
            0.452,
            stain(c, 0.058),
            F,
        )
    for s in piers:
        x = s * (edge + 0.13)
        box((x, 0, h * 0.5), (0.26, 0.371, h), c, 0.009)
        for z, size in [(0.142, 0.428), (h, 0.401)]:
            box((x, 0, z), (size, 0.499, 0.181), tone(c, 0.887), 0.014)
            box((x, 0, z + 0.111), (size + 0.038, 0.55, 0.084), stain(c), 0.007)


def garden_rail(w, h=0.92, c=iron, style="bar"):
    box((0, 0, 0.135), (w, 0.067, 0.067), c, 0.006)
    box((0, 0, h), (w + 0.044, 0.12, 0.091), c, 0.009)
    n = ceil(w / 1.628)
    for x in row(n + 1, w / n):
        box((x, 0, h * 0.5), (0.09, 0.107, h + 0.024), c, 0.009)
        if style == "bar":
            ell((x, 0, h + 0.066), 0.069, brass, n=8, m=4)
    if style == "bar":
        for x in row(round(w / 0.221), 0.221):
            box((x, 0, h * 0.54), (0.044, 0.039, h * 0.91), c, 0)
    elif style == "cross":
        for x in row(n, w / n):
            for s in sides:
                beam(
                    (x + s * (w / n * 0.5 - 0.034), s * 0.035, 0.126),
                    (x - s * (w / n * 0.5 - 0.034), s * 0.035, h),
                    (0.074, 0.054),
                    c,
                    0.004,
                )
    else:
        for v in (0.351, 0.628):
            box((0, 0, h * v), (w, 0.068, 0.079), c, 0.006)


def porch_bay(w, d, h, z, c, cap, frame, hip=True, cols=3):
    with at((0, -d * 0.5, z)):
        plinth(w, d, 0.138)
        level(
            w,
            d,
            0,
            h,
            c,
            [
                [hatch(0, w * 0.809, 0.776, h - 1.197, "plain", fg=frame, cols=cols)],
                [hatch(0, d * 0.602, 0.776, h - 1.197, fg=frame, cols=1)],
                None,
                [hatch(0, d * 0.602, 0.776, h - 1.197, fg=frame, cols=1)],
            ],
            beam_c=frame,
            sockle=True,
        )
        if hip:
            hip_roof(w, d, h, 0.81, cap, e=0.179, edge=frame, name=None)
        else:
            flat_coping(w, d, h, frame, h=0.136, name=None)


def swing_pair(
    x,
    w,
    b,
    h,
    c,
    trim_c=oldwhite,
    key="Gate",
    port="Service",
    glass_band=False,
    windows=3,
    opening_height=None,
    depth=2.62,
    kind="vehicle",
):
    """Public outward-opening pair. Hinge barrels at the two jambs are separate halves."""
    a, bkey = key + "_A", key + "_B"

    def draw():
        box((0, -0.026, h + 0.097), (w + 0.398, 0.264, 0.209), trim_c, 0.013)
        for s in sides:
            box(((w * 0.5 + 0.074) * s, 0, h * 0.5), (0.166, 0.261, h), trim_c, 0.008)
            name = a if s < 0 else bkey
            pin = (s * (w * 0.5 - 0.015), -0.212, h * 0.5)
            for z in (0.411, h - 0.546):
                box(
                    ((w * 0.5 + 0.065) * s, -0.17, z - 0.146),
                    (0.186, 0.134, 0.081),
                    iron,
                    0.008,
                )
                cyl((pin[0], pin[1], z - 0.146), 0.061, 0.122, tin, n=10, b=0.006)
            with part(name, pin):
                with at((w * 0.25 * s, 0, 0)):
                    fw = w * 0.5 - 0.069
                    m = h * 0.657
                    r = h * 0.214
                    if glass_band:
                        box(
                            (0, -0.019, m * 0.5 + 0.02), (fw, 0.129, m - 0.057), c, 0.01
                        )
                        box(
                            (0, -0.019, (m + r + h) * 0.5 - 0.029),
                            (fw, 0.129, h - m - r - 0.039),
                            c,
                            0.009,
                        )
                        for t in sides:
                            box(
                                (t * (fw * 0.5 - 0.073), -0.019, m + r * 0.5),
                                (0.146, 0.128, r + 0.085),
                                c,
                                0.009,
                            )
                        with at((0, -0.019, m + r * 0.5)):
                            frame_lite(fw - 0.263, r, trim_c, windows, 1, 0.167)
                    else:
                        box((0, -0.019, h * 0.5), (fw, 0.127, h - 0.084), c, 0.012)
                    for t in sides:
                        box(
                            (t * (fw * 0.5 - 0.093), -0.105, h * 0.5),
                            (0.159, 0.102, h - 0.079),
                            tone(c, 0.913),
                            0.008,
                        )
                    levels = [0.162, h - 0.157, m - 0.105]
                    if glass_band:
                        levels.append(m + r + 0.097)
                    for zz in levels:
                        box(
                            (0, -0.106, zz),
                            (fw - 0.031, 0.099, 0.163),
                            tone(c, 1.104),
                            0.011,
                        )
                    for j in row(
                        max(2, round(fw / 0.246)), fw / max(2, round(fw / 0.246))
                    ):
                        box(
                            (j, -0.085, m * 0.5),
                            (0.014, 0.011, m - 0.271),
                            tone(c, 0.637),
                            0,
                        )
                    beam(
                        (s * (fw * 0.5 - 0.162), -0.102, 0.218),
                        (-s * (fw * 0.5 - 0.161), -0.102, m - 0.124),
                        0.125,
                        stain(c),
                        0.009,
                    )
                    xh = s * (w * 0.25 - 0.015)
                    for y in [0.411, h - 0.546]:
                        cyl((xh, -0.212, y), 0.068, 0.153, iron, n=10, b=0.005)
                        box(
                            (xh - s * 0.185, -0.184, y),
                            (0.361, 0.065, 0.106),
                            iron,
                            0.009,
                        )
                        for j in [0.131, 0.306]:
                            bolt((xh - s * j, -0.222, y), 0.027, F, steel)
                    xh = -s * (fw * 0.5 - 0.12)
                    tube(
                        [
                            (xh, -0.128, 0.841),
                            (xh, -0.248, 0.841),
                            (xh, -0.248, 1.179),
                            (xh, -0.128, 1.179),
                        ],
                        0.032,
                        iron,
                        n=8,
                    )
            motion(name, "y", [-95, 0] if s < 0 else [0, 95])
        source.model.info.setdefault("drive_ratios", {})[a] = {bkey: -1}
        if port:
            if "Mount_" + port not in source.model.parts:
                socket(port, (0, -0.348, 0))
            route_mark(
                port,
                round(w - 0.748, 3),
                opening_height or h - 0.126,
                kind,
                at_door=(0, 0, 0.038),
                driver=a,
                opening=-95,
                length=depth,
            )

    return (x, w, b, h, draw)


def yard_steps(p, width, rise, count, run, c=oldwhite, tread=larch):
    with at(p):
        pitch = run / count
        dy = rise / count
        for j in range(count):
            y = -(j + 0.5) * pitch
            h = rise - j * dy
            box(
                (0, y, h - 0.05),
                (width, pitch + 0.034, 0.099),
                stain(tread, 0.032),
                0.011,
            )
            box(
                (0, y - 0.463 * pitch, h - dy * 0.61),
                (width - 0.034, 0.044, dy - 0.048),
                tone(tread, 0.791),
                0.004,
            )
            if j % 3 == 0 or j == count - 1:
                for s in sides:
                    box(
                        ((width * 0.5 - 0.053) * s, y, h + 0.436),
                        (0.099, 0.11, 0.919),
                        c,
                        0.011,
                    )
        for s in sides:
            x = s * (width * 0.5 - 0.051)
            for z, thick in [(-0.126, 0.163), (0.42, 0.064), (0.896, 0.109)]:
                beam(
                    (x, -pitch * 0.5, rise + z),
                    (x, -run + pitch * 0.5, dy + z),
                    thick,
                    c,
                    0.007,
                )


def stick_lines(x0, x1, h, z=0, depth=0.101, spacing=0.229, c=firbeam):
    count = round((x1 - x0) / spacing)
    for u in row(count, (x1 - x0) / count):
        box(
            (u + (x0 + x1) * 0.5, -depth, z + h * 0.5),
            ((x1 - x0) / count - 0.014, 0.059, h),
            stain(c),
            0,
        )
