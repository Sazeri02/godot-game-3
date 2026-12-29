"""Rolled edges, die-cut brass, cast enamel and small figures for the display case.
All measurements here are mm inside the keepsake build transform.
"""

from screenprint import *
from signwriting import enamel

honey_gold = "Heba540"
light_gold = "Hffd780"
bright = "Hfff2c4"
bronze = "Hae6430"
pewter = "H9fadb8"
ebony = "282435"
bottle_green = "175455"
petrolblue = "18526e"
vanilla = "ffefce"
raspberry = "aa3743"


def twirl(p, r, depth, c, axis=F, n=24, edge=0):
    a = depth / 2
    k = min(a * 0.9, r * 0.44, edge)
    profile = (
        [(r - k, -a), (r, -a + k), (r, a - k), (r - k, a)] if k else [(r, -a), (r, a)]
    )
    lathe(p, profile, c, n, axis)


def puck(p, w, d, h, c, r=5, b=1.4, n=4, rot=None):
    """Rounded box, less bevel than corner. The large flat faces stay flat."""
    b = min(b, h * 0.46, r * 0.82, min(w, d) * 0.2)
    a = h * 0.5
    press(
        p,
        [
            (-a, w - 2 * b, d - 2 * b, r - b),
            (-a + b, w, d, r),
            (a - b, w, d, r),
            (a, w - 2 * b, d - 2 * b, r - b),
        ],
        c,
        rot,
        n,
    )


def tile(p, w, h, d, c, r=4, b=1.2, n=4):
    puck(p, w, h, d, c, r, b, n, axes(F))


def flare(p, r, h, c, axis=F):
    with at(p, axes(axis)):
        poly(
            [
                (
                    r * cos(i * P / 4) * (1 if i % 2 == 0 else 0.33),
                    h * sin(i * P / 4) * (1 if i % 2 == 0 else 0.33),
                )
                for i in range(8)
            ],
            0,
            r * 0.32,
            c,
        )


def kiss(p, r, c=cherry, depth=0.25, axis=F):
    pts = []
    for i in range(30):
        a = T * i / 30
        pts.append(
            (
                sin(a) ** 3,
                (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) / 16
                + 0.11,
            )
        )
    with at(p, axes(axis), r):
        poly(pts, 0, depth, c)


def rivet(p, r=2, axis=F, c=bronze):
    with at(p, axes(axis)):
        lathe(
            O,
            [(r, -r * 0.54), (r, r * 0.16), (r * 0.82, r * 0.33), (r * 0.57, r * 0.38)],
            c,
            9,
        )
        box((0, 0, r * 0.377), (r * 1.23, r * 0.2, r * 0.104), umber, 0, (0, 0, 0.67))


def flowerhead(p, r, c=white, dot=honey_gold, n=6, rot=None):
    with at(p, rot, r):
        for i in range(n):
            with at(rot=(0, T * i / n, 0)):
                ell((0, 0, 0.51), (0.255, 0.16, 0.5), c, (0.18, 0, 0))
        ell((0, -0.16, 0), (0.36, 0.19, 0.36), dot)


def lettering(p, s, w, h, c, thick=1.2, **kwargs):
    enamel(p, s, h, c, thick, name=None, width=w, **kwargs)


def hinge_rotor(p, r, shaft, c, axis=F):
    twirl(p, r, shaft, c, axis, 18, r * 0.21)
    tip = V(p) + V(axis) * shaft * 0.5
    ring(tip, r * 0.7, r * 0.12, bright, axis, 16, 5)
    rivet(tip, r * 0.39, axis)


def key_handle(p, r, c=light_gold):
    with at(p, scale=r):
        for s in sides:
            ring((s * 0.435, 0, 0.46), 0.423, 0.136, c, F, 16)
        box((0, 0, 0.2), (0.37, 0.233, 0.31), c, 0.09)
        box((0, 0, -0.28), (0.21, 0.176, 0.76), c, 0.03)


def roller(p, r, d, c, axis=X, hub=light_gold):
    with at(p, axes(axis)):
        lathe(
            O,
            [(0.83 * r, -d * 0.5), (r, -d * 0.36), (r, d * 0.36), (0.83 * r, d * 0.5)],
            c,
            20,
        )
        for s in sides:
            twirl((0, 0, s * d * 0.5), r * 0.59, d * 0.159, hub, Z, n=16)
            ring((0, 0, s * d * 0.52), r * 0.64, r * 0.059, brass, Z, 16)
            bolt((0, 0, s * d * 0.591), r * 0.23, Z, bronze)


def crescent(p, r, c=ebony, b=1.2, smiling=False):
    f = 0.28 if smiling else -0.28
    with at(p):
        curl(
            [
                (-r, 0, -f * r),
                (-0.32 * r, -0.11 * r, 0.62 * f * r),
                (0.236 * r, -0.11 * r, 0.62 * f * r),
                (r, 0, -f * r),
            ],
            b,
            c,
            7,
            5,
        )
        for s in sides:
            ell((s * r, 0, -f * r), b, c, n=6, m=4)


def cub(p, r, c, awake=False):
    """Honey bear from the pine ranger patch."""
    with at(p, scale=r):
        for s in sides:
            ell((s * 0.643, -0.018, 0.645), (0.315, 0.224, 0.323), c)
            ell((s * 0.646, -0.174, 0.658), (0.21, 0.107, 0.225), tone(c, 0.7))
        turned(
            O,
            [
                (0.38, -0.72),
                (0.679, -0.64),
                (0.88, -0.5),
                (0.99, -0.31),
                (1, -0.16),
                (0.934, 0.21),
                (0.817, 0.5),
                (0.581, 0.712),
                (0.33, 0.793),
            ],
            c,
            n=24,
            warp=lambda a, r, z, i: (r * cos(a), r * 0.756 * sin(a), z),
        )
        ell((0, -0.642, -0.214), (0.468, 0.26, 0.316), sand)
        ell((0, -0.854, -0.127), (0.178, 0.098, 0.127), ebony)
        ell((-0.052, -0.931, -0.066), (0.054, 0.025, 0.022), vanilla, n=6)
        stick((0, -0.902, -0.183), (0, -0.903, -0.323), 0.018, choc, n=6)
        for s in sides:
            curl(
                [
                    (0, -0.902, -0.319),
                    (s * 0.066, -0.9, -0.388),
                    (s * 0.133, -0.874, -0.381),
                    (s * 0.155, -0.867, -0.315),
                ],
                0.018,
                choc,
                6,
                5,
            )
            if awake:
                peeper((s * 0.416, -0.657, 0.052), 0.083)
            else:
                with at((s * 0.429, -0.646, 0.042), (0, 0, s * 0.36)):
                    crescent(O, 0.147, choc, 0.026)
            ell(
                (s * 0.588, -0.609, -0.168),
                (0.141, 0.033, 0.087),
                "e9896e",
                (0, 0, s * 0.51),
            )
        for i in (-1, 0, 1):
            ell(
                (i * 0.162, -0.571, 0.432),
                (0.052, 0.057, 0.095),
                tone(c, 0.88),
                (0.692, 0.16, 0),
                n=8,
            )


def comet(p, r=1, paint=orange):
    """The aquarium's broad-finned fancy goldfish, swimming to the right."""
    with at(p, scale=r):
        with at(rot=SIDE):
            turned(
                O,
                [(8, -59), (17, -42), (32, -20), (39, 4), (37, 22), (24, 43), (11, 50)],
                gloss(paint),
                20,
                warp=lambda a, r, z, i: (0.83 * r * cos(a), r * sin(a), z),
                shade=lambda a, r, z, i: mix(
                    paint, ivory, clamp01(-sin(a) * 1.32 - 0.4)
                ),
            )
        lip = (50, 0, -4)
        ring(lip, 7.5, 3, gloss(coral), X, 14)
        twirl(lip, 6, 2, cherry, X, 16)
        for s in sides:
            ell((22, 24 * s, 6), (15, 10, 16), ivory)
            ell((25, 32 * s, 7), (9, 4.8, 10), ink)
            ell((28, 36 * s, 11), 3, white)
            ell((-7, 31 * s, -9), (24, 9, 13), gloss(gold), (0.13, 0.47, s * -0.36))
            for i in range(3):
                arc(
                    (-24 + 8 * i, s * (22 + 3 * i), 3 + 6 * (i % 2)),
                    5,
                    1.3,
                    peach,
                    0.52,
                    2.83,
                    F,
                    6,
                )
            with at((-49, 0, 0), (0, 0, 0)):
                curl(
                    [(0, 0, 0), (-10, 0, 7 * s), (-24, 1, 20 * s), (-37, 2, 29 * s)],
                    [7, 10, 13, 14, 15, 14, 10, 6, 1.2],
                    gloss(coral),
                    8,
                )
        ell((-4, 0, 33), (24, 6, 13), coral, (0, 0.23, 0))


def clamp01(x):
    return max(0, min(1, x))


def wrapped(x, y, r0, r1, z0, z1, start=-P, end=P, n=40, region=(0, 0, 100, 100)):
    """One unbroken wrap with independent UV coordinates at the seam. Front theta = 0."""
    verts, faces, uv = [], [], []
    u, v, w, h = region
    for i in range(n + 1):
        t = i / n
        a = start + (end - start) * t
        for j, (r, z) in enumerate(((r0, z0), (r1, z1))):
            verts.append((x + r * sin(a), y - r * cos(a), z))
            uv.append(((u + t * w) * 0.01, (v + j * h) * 0.01))
        if i:
            k = 2 * i
            faces.append((k - 2, k, k + 1, k - 1))
    illustrated(verts, faces, uv)


def darkwood(w=265, d=148, h=49, c=bark):
    with at(scale=(1, 1, h / 49)):
        puck((0, 0, 3), w - 25, d - 25, 6, "F414257", 8)
        press(
            O,
            [
                (5, w - 5, d - 5, 10),
                (8, w, d, 12),
                (14, w, d, 12),
                (17, w - 15, d - 15, 7),
                (36, w - 15, d - 15, 7),
                (40, w - 8, d - 8, 10),
                (49, w - 17, d - 17, 8),
            ],
            board(c),
        )
        gasket((0, 0, 39), w - 10, d - 10, 10, 2.2, honey_gold, Z)
        for s in sides:
            tile((0, s * (d * 0.5 - 7.5), 27), w * 0.58, 18, 4, light_gold, 4)
            for j in sides:
                rivet((w * 0.26 * j, s * (d * 0.5 - 5), 27), 2, (0, s, 0))


def pins(p, w, h, rad=2.5, c=bronze):
    with at(p):
        for s in sides:
            for j in sides:
                rivet((s * w * 0.5, 0, j * h * 0.5), rad, F, c)


def spring(p, end, rad, wire, coils=4, c=pewter):
    axis = V(end) - V(p)
    with at(p, axes(axis)):
        tube(
            [
                (
                    rad * cos(j * T / 12),
                    rad * sin(j * T / 12),
                    axis.length * j / (coils * 12),
                )
                for j in range(coils * 12 + 1)
            ],
            wire,
            c,
            n=6,
        )


def pinball_star(art, x, y, w, h, c, points=5):
    art.fill(
        c,
        [
            (
                x + w * sin(a * T / (points * 2)) * (0.426 if a % 2 else 1),
                y + h * cos(a * T / (points * 2)) * (0.426 if a % 2 else 1),
            )
            for a in range(points * 2)
        ],
    )


def candy_ball(p, r, c):
    ell(p, r, gloss(c), n=10, m=6)
    x, y, z = p
    ell((x - r * 0.34, y - r * 0.73, z + r * 0.54), r * 0.167, white, n=6, m=3)


def knob(p, r, d, c, axis=F):
    with at(p, axes(axis)):
        twirl(O, r, d, iron, Z, 20, d * 0.22)
        ring((0, 0, d * 0.4), r * 0.85, r * 0.137, pewter, Z, 20)
        twirl((0, 0, d * 0.64), r * 0.68, d * 0.83, c, Z, 18, d * 0.185)


def rubber_feet(w, d, h=18, r=23):
    for s in sides:
        for j in sides:
            twirl((s * w * 0.5, j * d * 0.5, h * 0.5), r, h, rubber, Z, 14, 2)


def grill(p, w, h, n, c=ink):
    with at(p):
        for y in row(n, h / n):
            tile((0, 0, y), w, h * 0.53 / n, 3, c, h * 0.25 / n, 0.7)


def cash_slot(p, w=180, h=226, d=34, c=gloss(cherry)):
    with at(p, scale=(w / 180, d / 34, h / 226)):
        tile(O, 180, 226, 34, iron, 16, 4)
        tile((0, -19, 0), 154, 205, 16, ebony, 11, 5)
        for s in sides:
            tile((47 * s, -32, 19), 53, 122, 19, pewter, 5, 3)
            knob((47 * s, -46, 46), 21, 14, c)
            tile((47 * s, -43, -17), 12, 42, 9, ink, 3)
        tile((0, -31, -76), 106, 38, 15, gun, 9)
        tile((0, -40, -74), 91, 25, 9, ink, 7)
        pins((0, -17, 0), 152, 192, 4, pewter)
