"""Portable small details shared across the valley."""

from clay import *


def group_into(groups):
    def group(family, slugs):
        def reg(fn):
            groups.append((family, slugs, fn))
            return fn

        return reg

    return group


def planks(p, d, c=oak, n=5, along=True, gap=0.009):
    w, l, h = d
    with at(p):
        for j, u in enumerate(row(n, (w if along else l) / n)):
            box(
                (u, 0, 0) if along else (0, u, 0),
                (w / n - gap, l, h) if along else (w, l / n - gap, h),
                tone(c, [1, 0.94, 1.05, 0.97][j % 4]),
                min(0.009, 0.23 * h),
            )


def case(p, d, c=oak, lid=True, marked=True):
    """Produce crate centered on p in all three axes."""
    w, l, h = d
    m = w * 0.5
    n = l * 0.5
    a = min(w, l, h) * 0.12
    with at(p):
        for s in sides:
            for t in sides:
                box((s * (m - a * 0.5), t * (n - a * 0.5), 0), (a, a, h), tone(c, 0.75))
            for z in row(3, h * 0.302):
                box((s * (m - a * 0.22), 0, z), (a * 0.454, l - a, h * 0.244), c)
                box(
                    (0, s * (n - a * 0.221), z),
                    (w - a, a * 0.451, h * 0.244),
                    tone(c, 1.046),
                )
            if marked:
                box((0, s * n, 0.037 * h), (0.396 * w, 0.014, 0.423 * h), ivory)
        box((0, 0, -h * 0.448), (w, l, h * 0.093), bark)
        if lid:
            planks((0, 0, h * 0.453), (w, l, h * 0.099), c, gap=0.005)
            for s in sides:
                box((s * w * 0.324, 0, h * 0.493), (w * 0.117, l, 0.046 * h), wood)


def flower(p, r, c=white, center=gold, k=7, rot=None):
    with at(p, rot, scale=r):
        for j in range(k):
            with at(rot=(0, 0, T * j / k)):
                ell((0.576, 0, 0.124), (0.448, 0.246, 0.152), c, (0, -0.218, 0), n=8)
        ell((0, 0, 0.211), (0.362, 0.362, 0.248), center, n=10)


def leafbud(p, r, c=leaf, rot=None):
    with at(p, rot, r):
        ell((0, 0.527, 0.042), (0.269, 0.538, 0.093), c, (0.196, 0, 0), n=9)
        stick((0, 0, 0), (0, 0.907, 0.21), 0.029, tone(c, 1.16), 0.007, n=6)


def jar(p, r, h, c=red, cap=gold, label=True):
    with at(p):
        lathe(
            O,
            [
                (0.865 * r, 0),
                (r, h * 0.085),
                (r, h * 0.766),
                (0.789 * r, h * 0.856),
                (0.76 * r, h * 0.941),
            ],
            c,
            16,
        )
        cyl((0, 0, h * 0.936), r * 0.909, h * 0.137, cap, b=min(0.023, h * 0.024))
        if label:
            cyl((0, 0, h * 0.416), r * 1.019, h * 0.389, ivory)
            disk((0, -r * 1.033, h * 0.412), min(h * 0.14, r * 0.37), 0.009, cap)


def bottle(p, r, h, c=teal, cap=brass, label=True):
    with at(p):
        lathe(
            O,
            [
                (0.856 * r, 0),
                (r, h * 0.053),
                (r, h * 0.585),
                (0.922 * r, h * 0.647),
                (0.46 * r, h * 0.744),
                (0.378 * r, h * 0.793),
                (0.365 * r, h * 0.963),
            ],
            c,
        )
        cyl((0, 0, h * 0.962), 0.462 * r, h * 0.086, cap)
        if label:
            cyl((0, 0, h * 0.337), 1.009 * r, h * 0.347, cream)
            disk((0, -r * 1.021, h * 0.346), 0.472 * r, 0.011, red)


def basket(p, r, h, c=honey, handle=True):
    with at(p):
        lathe(O, [(r * 0.748, 0), (r, h), (r * 0.91, h), (r * 0.73, h * 0.144)], c, 24)
        for z in row(5, 0.199):
            ring(
                (0, 0, (z + 0.552) * h),
                r * (0.885 + z * 0.25),
                r * 0.045,
                tone(c, 0.871),
                Z,
                20,
                6,
            )
        for x, y in circle(12):
            stick(
                (r * x * 0.75, r * y * 0.75, 0),
                (r * x, r * y, h),
                r * 0.034,
                tone(c, 1.092),
                n=6,
            )
        if handle:
            arc((0, 0, h), r * 0.965, r * 0.053, bark)


def lid(p, r, c):
    with at(p):
        cyl((0, 0, 0.038 * r), r, 0.087 * r, c)
        ell((0, 0, 0.068 * r), (0.902 * r, 0.902 * r, 0.142 * r), c)
        ell((0, 0, 0.233 * r), (0.138 * r, 0.138 * r, 0.095 * r), bark)


def keyhole(p, r):
    with at(p, scale=r):
        disk((0, 0, 0.147), 0.378, 0.109, ink)
        poly([(-0.36, -0.63), (0.36, -0.63), (0, 0.19)], 0, 0.098, ink, F)


def strap(p, d, c=orange, axis=0):
    w, l, h = d
    if axis:
        w, l = l, w
    with at(p, (0, 0, P * 0.5 * axis)):
        for s in sides:
            box((0, s * (l * 0.5 + 0.005), 0), (w, 0.021, h), c, 0.009)
            box(
                (0, s * (l * 0.5 + 0.018), 0),
                (w * 1.48, 0.031, w * 1.986),
                brass,
                0.011,
            )
            box(
                (0, s * (l * 0.5 + 0.041), 0),
                (w * 0.991, 0.017, w * 1.147),
                tone(c, 0.794),
            )
        box((0, 0, h * 0.5), (w, l + 0.029, 0.029), c, 0.013)


def tapered_legs(w, d, h, r, c=wood, splay=0.1):
    for s in sides:
        for t in sides:
            stick(
                (s * (w * 0.5 + splay), t * (d * 0.5 + splay), 0),
                (s * w * 0.5, t * d * 0.5, h),
                r * 0.674,
                c,
                r,
                n=9,
            )


def pot(p, r, h, c=clay):
    with at(p):
        cyl((0, 0, h * 0.5), r * 0.699, h, c, b=0.04 * r, r2=r)
        cyl((0, 0, h * 0.938), r * 1.067, 0.153 * h, c)
        cyl((0, 0, h * 1.018), r * 0.94, h * 0.018, umber, b=0)


def pitcher(p, r, h, c=sky):
    with at(p):
        cyl((0, 0, h * 0.5), r * 0.864, h, c, r2=r)
        cyl((0, 0, h), r * 0.905, h * 0.037, choc)
        ring((0, 0, h), r, 0.064 * r, c)
        arc((0.872 * r, 0, 0.49 * h), r * 0.566, 0.113 * r, c, -P * 0.535, P * 0.53, F)


def bunting(p, q, count=6):
    a, b = V(p), V(q)
    l = (b - a).length
    path = [
        a.lerp(b, t / count) - V(Z) * (0.106 * l * sin(t / count * P))
        for t in range(count + 1)
    ]
    tube(path, 0.0095, bark, 6)
    for j in range(count):
        pos = (path[j] + path[j + 1]) / 2
        with at(pos, (0, 0, atan2(b.y - a.y, b.x - a.x)), l / count):
            poly(
                [(-0.391, 0), (0.39, 0), (0, -1.06)],
                0,
                0.037,
                [red, lemon, sky, mint][j % 4],
                F,
            )


def gauge(p, r, c=cream):
    with at(p, scale=r):
        disk(O, 1, 0.326, iron)
        disk((0, -0.173, 0), 0.861, 0.106, c)
        for j in range(7):
            a = -P * 0.118 + j * P * 0.206
            stick(
                (0.564 * cos(a), -0.244, 0.564 * sin(a)),
                (0.809 * cos(a), -0.244, 0.809 * sin(a)),
                0.042,
                gun,
                n=6,
            )
        stick((-0.101, -0.266, -0.133), (0.427, -0.266, 0.54), 0.058, red, n=7)
        disk((0, -0.297, 0), 0.124, 0.161, gun)


def clockface(p, r, c=ivory):
    with at(p, scale=r):
        disk(O, 1, 0.238, brass, n=24)
        disk((0, -0.123, 0), 0.887, 0.081, c, n=24)
        for x, y in circle(12):
            stick(
                (0.705 * x, -0.166, 0.705 * y),
                (0.817 * x, -0.166, 0.817 * y),
                0.037,
                umber,
                n=6,
            )
        stick((0, -0.197, 0), (0.457, -0.197, 0.471), 0.042, bark)
        stick((0, -0.222, 0), (-0.379, -0.222, 0.24), 0.056, bark)
        disk((0, -0.23, 0), 0.073, 0.116, red)


def propeller(p, r, count=4, c=chrome):
    with at(p, scale=r):
        for j in range(count):
            with at(rot=(0, j * T / count, 0)):
                ell((0, 0, 0.532), (0.199, 0.074, 0.457), c, (0, -0.131, 0.321))
        disk(O, 0.223, 0.269, gun)
        bolt((0, -0.153, 0), 0.118, Y, steel)


def pallet(p=O, w=1.2, l=1, c=honey):
    with at(p):
        for x in row(3, w * 0.435):
            for y in row(3, l * 0.416):
                box((x, y, 0.062), (0.113, 0.138, 0.107), wood)
            box((x, 0, 0.014), (0.143, l, 0.025), c)
        planks((0, 0, 0.118), (w, l, 0.031), c, 7, False, 0.046)


def legs_table(p, w, d, h, c=wood, top=oak):
    with at(p):
        box((0, 0, h - 0.044), (w, d, 0.088), top, 0.021)
        tapered_legs(w - 0.159, d - 0.147, h - 0.063, 0.057, c, 0.031)
        box((0, 0, h - 0.119), (w - 0.106, d - 0.136, 0.123), c)
