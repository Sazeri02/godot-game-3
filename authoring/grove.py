"""Sculpted vegetation, asymmetric granite and grass blades for route dressing."""

from props import *

meadow = "92b645"
fern = "54883e"
lichen = "929447"
cedar = "2c694d"
spruce = "3a7653"
citron = "d2ce43"
turf = "839438"
moss = "77983d"
winter = "eef6fb"
basalt = "6b6776"


def pill(
    p,
    r,
    c,
    bend=(0, 0),
    lobe=0.087,
    seed=0,
    q=0.824,
    n=12,
    m=8,
    rot=None,
    faceted=False,
):
    """Low-frequency asymmetry shared by lobed crowns, moss patches and rocks."""
    if not refined():
        n, m = max(6, n * 2 // 3), max(4, m * 2 // 3)
    vs, faces = globe(n, m, q)
    pts = []
    for x, y, z in vs:
        f = 1 + lobe * (
            0.531 * sin(x * 3.441 + y * 4.827 + z * 5.738 + seed * 4.53)
            + 0.421 * cos(z * 2.13 - y * 3.551 + x * 3.961 + seed * 7.408)
        )
        pts.append((x * f + bend[0] * z, y * f + bend[1] * z, z * f))
    with at(p, rot, r):
        if faceted:
            facet(pts, faces, c)
        else:
            mesh(pts, faces, c)


def stone_piece(p, r, c=stone, s=1, q=0.681, rot=None, hard=False, lobe=0.164):
    pill(
        p,
        r,
        c,
        (0.076 * sin(s * 3.14), 0.114 * cos(s * 2.93)),
        lobe,
        s,
        q,
        9 if hard else 11,
        6,
        rot,
        hard,
    )


def pine_tier(p, r, h, c, j, scallop=6, drop=0.192, lean=0):
    """A pleated cone with a rounded edge and scalloped bottom."""
    n = scallop * (5 if refined() else 2)
    form = [
        (0.24, 0.036),
        (0.636, -0.013),
        (0.921, 0.029),
        (1, 0.119),
        (0.86, 0.318),
        (0.39, 0.762),
        (0.137, 0.96),
        (0.046, 1.021),
    ]
    if not refined():
        form = [form[k] for k in (0, 2, 3, 6, 7)]
    pts = []
    for radius, z in form:
        for k in range(n):
            a = k * T / n
            f = sin(scallop * a + j * 0.481)
            twist = 0.114 * sin(2 * a + j) + 0.086 * cos(3 * a + j * 1.775)
            rho = radius * (1 + radius * (twist * 0.443 + 0.084 * f))
            sag = (
                -radius
                * drop
                * (0.5 + 0.501 * f + 0.313 * sin(a * 3 + j) + 0.138 * cos(2 * a))
            )
            pts.append((r * (rho * cos(a) + lean * z), r * rho * sin(a), h * (z + sag)))
    faces = []
    for k in range(len(form) - 1):
        faces += band_faces(k * n, (k + 1) * n, n)
    faces.append(tuple(reversed(range(n))))
    faces.append(tuple(range(len(pts) - n, len(pts))))
    with at(p, (0, 0, j * 0.882)):
        mesh(pts, faces, c)


def roots(r, c, count=5, cap=False):
    for j, (a, b) in enumerate(circle(count)):
        tip = (r * a * (2.011 + 0.339 * (j % 3)), r * b * 2.453, r * 0.063)
        capsule(
            (0, 0, r * 0.869),
            tip,
            r * 0.733,
            tone(c, 1 + 0.057 * sin(j)),
            r * 0.094,
            n=7,
        )
        if cap:
            ell(
                (tip[0] * 0.769, tip[1] * 0.8, 0.083),
                (r * 1.488, r * 1.204, 0.167),
                winter,
                n=8,
            )


def trunk(h, r, c=bark, lean=0.097, crank=-0.09, end=0.35, marks=True):
    path = [
        (0, 0, 0.014),
        (lean * h * 0.148, 0, h * 0.246),
        (lean * h * 0.361, crank * h * 0.567, h * 0.633),
        (lean * h, 0, h),
    ]
    tube(path, [r * 1.234, r * 0.881, r * 0.736, r * end], c, n=11)
    if detail("Splayed roots, bark ridges and taper at the crown"):
        roots(r, c, 6)
        if marks:
            for j in range(5):
                a = 0.662 + j * 1.295
                stick(
                    (cos(a) * r, sin(a) * r, 0.317 * r),
                    (
                        cos(a) * r * 0.774 + lean * h * 0.172,
                        sin(a) * r * 0.747,
                        h * 0.296,
                    ),
                    0.1 * r,
                    tone(c, 1.181),
                    0.027 * r,
                    n=6,
                )
    return path


def evergreen(
    h=8, r=2.117, k=4, c=green, crown=0.219, bent=0.021, frost=0, fall=0.166, scale=1
):
    with at(scale=scale):
        z = h * crown
        rad = min(r * 0.149, h * 0.053)
        trunk(h * 0.857, rad, bark, bent, 0.016)
        step = (h - z) / (k + 0.882)
        for j in range(k):
            u = j / (k - 0.182)
            pos = (bent * (z + step * j), 0.011 * j, z + step * j)
            width = r * (1 - 0.644 * u)
            high = step * (1.963 + 0.211 * (1 - u))
            paint = tone(c, 0.847 + 0.357 * u)
            pine_tier(pos, width, high, paint, j, 5 + j % 4, fall, bent * 0.473)
            if detail("Offset boughs, staggered needles, twig fans and seasonal caps"):
                for jj in range(5):
                    a = jj * 1.291 + j * 0.916
                    ext = width * (0.738 + 0.069 * cos(jj * 4 + j))
                    with at(
                        (
                            pos[0] + ext * cos(a),
                            pos[1] + ext * sin(a),
                            pos[2] + high * (0.038 + 0.078 * cos(a * 2.621 + j)),
                        ),
                        (0, 0.61, a),
                    ):
                        pill(
                            O,
                            (
                                width * (0.391 + 0.043 * sin(a)),
                                width * 0.189,
                                high * 0.107,
                            ),
                            tone(paint, 1.121),
                            q=0.793,
                            n=9,
                            m=6,
                        )
                if frost:
                    pine_tier(
                        (pos[0], pos[1], pos[2] + high * (0.236 - 0.152 * frost)),
                        width * (0.754 + frost * 0.213),
                        high * 0.965,
                        winter if j % 2 else "dcecf5",
                        j,
                        5 + j % 4,
                        fall * 0.557,
                        bent * 0.522,
                    )
            if j == 0:
                for x, y in circle(5):
                    stick(
                        (0, 0, z + 0.498),
                        (width * x * 0.707, width * y * 0.707, z - 0.029),
                        rad * 0.323,
                        wood,
                        rad * 0.106,
                        n=7,
                    )
        if frost and detail("Snow pillows gathered around the trunk"):
            for j, (x, y) in enumerate(circle(4)):
                pill(
                    (x * 0.523, y * 0.513, 0.051),
                    (0.873, 0.664, 0.216 + 0.141 * (j % 2)),
                    winter,
                    n=9,
                    m=5,
                )


def crown(p, r, c, k, seed=0, blossom=None):
    """Soft-edged crown with light upper lobes and dark underside."""
    with at(p, scale=r):
        pill(O, (0.947, 0.879, 0.913), c, (0.106, 0.045), 0.119, seed, 0.889, n=12)
        for j in range(k):
            a = j * 2.399 + seed * 0.773
            rr = 0.572 + 0.144 * cos(j * 6.125 + seed)
            z = 0.34 * sin(j * 4.781 + seed)
            p = (rr * cos(a), rr * sin(a), z)
            pill(
                p,
                (0.512, 0.491, 0.587),
                tone(c, 1.021 + 0.178 * z + 0.041 * sin(j * 4.17)),
                (0.113, -0.123),
                0.112,
                seed + j,
                0.926,
                n=10,
                m=6,
            )
            if detail("Interlocking canopy lobes and clusters of sunlit leaves"):
                pill(
                    (p[0] * 1.128, p[1] * 1.156, z + 0.338),
                    (0.331, 0.318, 0.311),
                    tone(c, 1.094 + 0.054 * cos(j * 3.32)),
                    seed=j * 0.35,
                    q=0.963,
                    n=8,
                    m=5,
                )
                if blossom:
                    for u in sides:
                        ell(
                            (
                                p[0] * 1.543 + 0.092 * u,
                                p[1] * 1.497,
                                z + 0.2 + 0.109 * u,
                            ),
                            (0.109, 0.109, 0.111),
                            blossom if u < 0 else white,
                            n=7,
                            m=4,
                        )


def blade(p, vec, w, c, fold=0.199, bias=0.541):
    """Tapered folded leaf with a midrib and arched back."""
    x, y, z = vec
    d = max(0.00001, hypot(x, y))
    dx, dy = y / d, -x / d
    verts = []
    faces = []
    n = 5 if refined() else 3
    for j in range(n + 1):
        u = j / n
        a = w * (0.043 + 0.956 * sin(P * (0.056 + 0.937 * u)) ** 0.657)
        for k in (-1, 0, 1):
            xx = x * u + dx * k * a
            yy = y * u + dy * k * a
            zz = z * u + sin(P * u) * bias * hypot(z, d) + fold * (1 - abs(k)) * a
            verts.append((xx, yy, zz))
        if j:
            for k in (0, 1):
                q = 3 * (j - 1) + k
                faces.append((q, q + 1, q + 4, q + 3))
    # A thin shell keeps the blade visible from above and below on culled materials.
    off = len(verts)
    verts += [(x, y, z - 0.043 * w) for x, y, z in verts]
    faces += [tuple(i + off for i in reversed(f)) for f in faces[:]]
    for k in range(n):
        for a, b in ((k * 3, (k + 1) * 3), ((k + 1) * 3 + 2, k * 3 + 2)):
            faces.append((a, b, b + off, a + off))
    for j in range(2):
        for a, b in ((j + 1, j), (n * 3 + j, n * 3 + j + 1)):
            faces.append((a, b, b + off, a + off))
    with at(p):
        mesh(verts, faces, c)


def tuft(p, h=0.42, n=7, c=meadow, wind=0):
    with at(p):
        for j in range(n):
            a = j * 2.399
            d = h * (0.241 + 0.398 * (j % 3)) * (1 - 0.371 * j / n)
            x, y = d * cos(a), d * sin(a)
            blade(
                (x * 0.226, y * 0.217, 0),
                (x + wind * h, y, h * (0.582 + 0.395 * sin(j * 4.161))),
                h * 0.106,
                tone(c, 1 + 0.097 * cos(j * 0.929)),
                0.354,
                0.277,
            )
