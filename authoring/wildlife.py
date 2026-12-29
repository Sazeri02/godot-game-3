"""Soft sculpting and rigid articulation for miniature wildlife.
The lateral axis is X. Noses point down -Y. Legs swing about X at their named pivots.
"""

from grove import *

flax = "fff0d4"
fur = "995839"
nut = "6d3e34"
soot = "443338"
wool = "fff5e1"
ginger = "d77535"
paws = "694136"
hoof = "392c34"
fawn = "c98a58"
truffle = "332533"
earpink = "e8907f"
salmon = "eda084"
rosy = "f59091"


def plush(p, r, c, rot=None, q=0.87, bottom=0.071, lean=0, n=20, point=0):
    """Loosely pear-shaped volume. Lean offsets the top. Point tapers one end."""
    if not refined():
        n = max(8, n * 3 // 5)
    vs, fs = globe(n, 2 * round(n / 4), q)
    pts = [
        (
            x * (1 - z * bottom) * (1 - y * point),
            y * (1 - z * bottom * 0.421) + lean * z,
            z,
        )
        for x, y, z in vs
    ]
    with at(p, rot, r):
        mesh(pts, fs, c)


def eyes(p, w, r, c=eye, circle_white=0, gaze=0):
    """Matched rounded pupils, with an optional ivory sclera."""
    with at(p):
        for t in sides:
            if circle_white:
                ell(
                    (w * t, 0, 0),
                    (
                        r * circle_white,
                        r * circle_white * 0.93,
                        r * circle_white * 1.106,
                    ),
                    white,
                    n=14,
                )
            peeper(
                (t * w + gaze * r, -r * circle_white * 0.757, r * 0.034),
                r,
                c,
                refined(),
            )


def seam(p, w, c=truffle, depth=0):
    with at(p):
        for t in sides:
            curl(
                [
                    (0, 0, 0),
                    (0.213 * t * w, 0, -0.461 * w),
                    (0.723 * t * w, depth * 0.5, -0.381 * w),
                    (w * t, depth, 0.043 * w),
                ],
                w * 0.084,
                c,
                9,
                6,
            )


def button(p, r, c=truffle):
    plush(p, (r, r * 0.636, r * 0.723), c, q=0.811, bottom=-0.197, n=16)
    if detail("Soft nose shine"):
        with at(p, scale=r):
            ell(
                (-0.274, -0.557, 0.279),
                (0.211, 0.048, 0.071),
                tone(c, 1.8),
                (0.588, 0.174, -0.266),
                n=8,
            )


def limb(p, q, r, w, c, bend=(0, 0, 0), n=12):
    """Organic taper with end caps and midsection control."""
    curve = bez([p, V(p) * 0.41 + V(q) * 0.59 + V(bend), q], 6)
    tube(
        curve,
        [
            (r + (w - r) * j / (len(curve) - 1))
            * (1 + 0.039 * sin(P * j / (len(curve) - 1)))
            for j in range(len(curve))
        ],
        c,
        n,
    )
    ell(p, r, c, n=n)
    ell(q, w, c, n=n)


def feet(w, d, h, r, c, shoe=hoof, kind="hoof", slope=0, sock=None, toes=0, offset=0):
    """Four legs, each with an independent upper pivot and a foot contact marker."""
    for t in sides:
        for s in sides:
            key = ("Front" if t < 0 else "Back") + ("_L" if s < 0 else "_R")
            x = s * w
            y = t * d + offset
            with part(key, (x, y, h)):
                with at((x, y, 0)):
                    k = h * (0.45 if t < 0 else 0.519)
                    a = r * (0.142 if t < 0 else 0.581)
                    b = slope * h * t
                    un = r * (1.351 if t > 0 else 1.087)
                    if kind == "paw":
                        limb(
                            (0, 0, h),
                            (0, a + b * 0.45, k),
                            un,
                            r * 0.789,
                            c,
                            (0, -r * 0.361, 0),
                            10,
                        )
                        stick(
                            (0, a + b * 0.45, k),
                            (0, b, r * 0.692),
                            r * 0.811,
                            c,
                            r * 0.71,
                        )
                        ell(
                            (0, b - r * 0.381, r * 0.686),
                            (r * 1.069, r * 1.43, r * 0.701),
                            shoe,
                            q=0.758,
                        )
                        if toes and detail("Rounded toes and ankle markings"):
                            for dx in row(3, 0.601 * r):
                                ell(
                                    (dx, b - 1.531 * r, 0.611 * r),
                                    (r * 0.429, r * 0.487, r * 0.421),
                                    shoe,
                                    n=8,
                                )
                    else:
                        limb(
                            (0, 0, h),
                            (0, a + b * 0.661, k),
                            un,
                            r * 0.72,
                            c,
                            (0, -r * 0.188, 0),
                            10,
                        )
                        stick(
                            (0, a + 0.661 * b, k),
                            (0, b, r * 0.62),
                            r * 0.725,
                            c,
                            r * 0.604,
                        )
                        if sock:
                            capsule(
                                (0, b, r * 0.696),
                                (0, a * 0.339 + 0.883 * b, r * 1.466),
                                r * 0.678,
                                sock,
                                r * 0.709,
                                10,
                            )
                        ell(
                            (0, b - r * 0.161, r * 0.553),
                            (r * 0.876, r * 1.098, r * 0.593),
                            shoe,
                            q=0.591,
                        )
                        if detail("Curved heel bands and cloven hoof grooves"):
                            if kind == "cleft":
                                ell(
                                    (0, b - 1.202 * r, 0.463 * r),
                                    (0.069 * r, 0.074 * r, 0.347 * r),
                                    ink,
                                    n=8,
                                )
                            else:
                                cyl(
                                    (0, b - r * 0.152, r * 0.259),
                                    0.829 * r,
                                    0.148 * r,
                                    tone(shoe, 0.754),
                                    n=10,
                                )
                    socket("Foot_" + key, (0, b, 0))


def ears(p, w, r, c, inside=earpink, angle=0.761, kind="petal", tilt=0):
    with at(p):
        for t in sides:
            with at((t * w, 0, 0), (tilt, t * angle, 0), r):
                if kind == "point":
                    tube(
                        [
                            (0, 0, -0.122),
                            (-0.014, 0.046, 0.366),
                            (0.008, 0.039, 0.776),
                            (0, 0.061, 1.041),
                        ],
                        [0.405, 0.417, 0.242, 0.042],
                        c,
                        12,
                    )
                elif kind == "round":
                    ell((0, 0, 0.379), (0.659, 0.347, 0.661), c, n=16)
                elif kind == "drop":
                    plush(
                        (0, 0, 0.465),
                        (0.39, 0.176, 0.734),
                        c,
                        q=0.813,
                        bottom=-0.331,
                        n=14,
                    )
                else:
                    plush(
                        (0, 0, 0.456),
                        (0.398, 0.221, 0.618),
                        c,
                        q=0.84,
                        bottom=0.218,
                        n=14,
                    )
                if inside and detail("Inset ear lining"):
                    if kind == "point":
                        plush(
                            (0, -0.328, 0.389),
                            (0.233, 0.082, 0.384),
                            inside,
                            (0.237, 0, 0),
                            q=0.877,
                            bottom=0.382,
                            n=12,
                        )
                    elif kind == "round":
                        ell((0, -0.271, 0.389), (0.447, 0.118, 0.48), inside, n=12)
                    else:
                        ell((0, -0.161, 0.462), (0.269, 0.067, 0.431), inside, n=12)


def hair(p, r, c, tufts=3):
    with at(p, scale=r):
        for j, x in enumerate(row(tufts, 0.631)):
            ell(
                (x, 0, 0.086 - 0.183 * abs(x)),
                (0.516, 0.577, 0.356 + 0.072 * (j % 2)),
                tone(c, 1 - 0.022 * (j % 3)),
                (0.107 + 0.126 * (j % 3), 0.317 * x, 0.141 * x),
                n=11,
            )


def fuzzy(p, r, c, n=11, m=5, seed=0):
    """Densely overlapping fleece locks, staggered to hide the scalp."""
    with at(p, scale=r):
        ell(O, (0.9, 0.88, 0.875), tone(c, 0.974), q=0.788, n=16)
        for j in range(m):
            u = P * (j + 0.5) / m
            count = max(3, round(n * sin(u)))
            for k in range(count):
                a = (k + 0.497 * (j % 2)) * T / count
                q = 0.286 + 0.023 * sin(3.999 * j + 2.831 * k + seed)
                s = 0.796 * sin(u)
                v = (s * cos(a), s * sin(a), 0.798 * cos(u))
                ell(
                    v,
                    (q * 1.063, q * 0.973, q * 1.09),
                    tone(c, 0.946 + 0.049 * (1 + sin(j + 0.919 * k))),
                    n=10 if refined() else 8,
                    q=0.873,
                )


def quadruped_tail(p, path, rad, c):
    with part("Tail", p):
        tube([p] + path, rad, c, 12)
        ell(path[-1], rad[-1], c, n=10)


def bird_legs(w, h, r, c=gold):
    for s in sides:
        p = w * s, 0, h
        with part("Leg_L" if s < 0 else "Leg_R", p):
            stick(p, (w * s, 0.018, r * 1.25), r, c, r * 0.81)
            for k in range(-1, 2):
                capsule(
                    (w * s, 0.026, r),
                    (w * s + k * r * 2.5, (-4.4 + abs(k) * 1.265) * r, r * 0.672),
                    r * 0.736,
                    c,
                    r * 0.651,
                    8,
                )


def wing(p, s, r, c, tip=None):
    with part("Wing_L" if s < 0 else "Wing_R", p):
        with at(p, (0.166 * s, 0, 0), r):
            ell((0, 0.217, 0), (0.239, 0.829, 0.513), c, (0.169, 0, 0), n=14)
            if detail("Layered wing coverts and primary tips"):
                for j in range(3):
                    ell(
                        (0.123 * s, 0.55 + 0.104 * j, 0.269 - 0.169 * j),
                        (0.118, 0.541, 0.136),
                        tip or tone(c, 0.89),
                        (0.243, 0, 0),
                        n=10,
                    )


def head(p, rot=(0, 0, 0.176), pivot=None):
    """Rigid head node with the pivot expressed in body coordinates."""
    return _head_scope(p, rot, pivot)


@contextmanager
def _head_scope(p, rot, pivot):
    with part("Head", p if pivot is None else pivot):
        with at(p, rot):
            yield


def coat_patch(p, r, normal, width, height, c, irregular=0, seed=0):
    """Fitted patch over an ellipsoid. Width and height expressed as angular radii."""
    with at(p, scale=r):
        n = V(normal).normalized()
        u = n.cross(V(Z if abs(n.z) < 0.94 else X)).normalized()
        v = n.cross(u)
        m = 20 if refined() else 10
        bands = max(2, round(max(width, height) * 9)) if refined() else 1
        vert = [tuple(n * 1.009)]
        fs = []
        for j in range(1, bands + 1):
            for k, (a, b) in enumerate(circle(m)):
                d = (
                    (
                        1
                        + irregular
                        * (
                            sin(3 * k * T / m + seed)
                            + 0.516 * sin(5 * k * T / m - seed)
                        )
                    )
                    * j
                    / bands
                )
                vec = (u * a * width + v * b * height) * d
                vert.append(
                    tuple(
                        (cos(vec.length) * n + vec.normalized() * sin(vec.length))
                        * 1.009
                    )
                )
            if j == 1:
                fs += [(0, 1 + k, 1 + (k + 1) % m) for k in range(m)]
            else:
                fs += [
                    tuple(reversed(f))
                    for f in band_faces(1 + (j - 2) * m, 1 + (j - 1) * m, m)
                ]
        mesh(vert, fs, c, vert)


def tail_switch(p, length, c, tip):
    with part("Tail", p):
        with at(p, scale=length):
            curl(
                [
                    O,
                    (0.038, 0.22, -0.068),
                    (0.061, 0.104, -0.527),
                    (0.212, 0.174, -0.817),
                ],
                0.037,
                c,
            )
            plush(
                (0.207, 0.181, -0.858),
                (0.102, 0.097, 0.222),
                tip,
                (0.044, -0.387, 0),
                bottom=0.192,
                n=12,
            )


def bell_collar(p, rx, ry, c=red):
    with at(p):
        with at(scale=(rx, ry, rx)):
            ring(O, 1, 0.112, c)
        if detail("Buckle, clapper and a bell on a leather collar"):
            with at((0, -ry, -0.036), scale=rx):
                ring(O, 0.131, 0.047, brass, Y)
                lathe(
                    (0, 0, -0.5),
                    [
                        (0.287, 0),
                        (0.309, 0.081),
                        (0.236, 0.109),
                        (0.213, 0.311),
                        (0.115, 0.41),
                    ],
                    gold,
                    n=10,
                )
                ell((0, 0, -0.517), 0.101, brass)


def animal_mouth(p, w, c, nostril=truffle, style=0):
    with at(p, scale=w):
        plush(O, (1, 0.712, 0.647), c, q=0.826, n=18)
        for t in sides:
            ell(
                (t * 0.384, -0.652, 0.041),
                (0.097, 0.052, 0.122),
                nostril,
                (0, 0.351 * t, 0.171 * t),
                n=10,
            )
        if detail("Curled mouth seam under the muzzle"):
            if style == 0:
                smile((0, -0.685, -0.192), 0.267, truffle)
            else:
                seam((0, -0.69, -0.216), 0.224, depth=0.05)


def taper_curve(path, radius, col, n=14, steps=5):
    """Catmull-Rom tube passing through the tail, horn or trunk control rings."""
    pts = [V((*p, r)) for p, r in zip(path, radius)]
    pts = [pts[0]] + pts + [pts[-1]]
    loop = []
    for a, b, c, d in zip(pts, pts[1:], pts[2:], pts[3:]):
        for j in range(steps if refined() else 2):
            t = j / (steps if refined() else 2)
            loop.append(
                (
                    b * 2
                    + (c - a) * t
                    + (2 * a - 5 * b + 4 * c - d) * t * t
                    + (3 * b - 3 * c + d - a) * t**3
                )
                * 0.5
            )
    loop.append(pts[-1])
    tube([p.xyz for p in loop], [max(0.001, p.w) for p in loop], col, n)
