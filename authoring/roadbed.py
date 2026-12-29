"""Road construction in metres. Local X crosses the road, Y runs forward.
Plan curvature and bank are separate, so the inside rail and outside rail
match the visible deck through grade changes and on inclined turns.
"""

from forms import *
from roadway import Route

asphalt = "N676772"
asphalt_dark = "N53515b"
ash = "N8d8276"
chalk_line = "fff1cb"
saffron_line = "f1bd48"
reflector = "f5d087"
timber = "Ba36038"
creosote = "B724535"
spruce = "B306654"
kerbstone = "Nccbfaa"
basin = "Naba595"
pale_earth = "Se0b179"
loam = "Sb17a4b"
turf = "S88a64f"
darkbank = "S665334"
fieldstone = "a99176"
stainless = "M899398"
gunmetal = "M415064"
warmer = "ba583d"
red_paint = "c14032"
summer = "759c3c"


def godpos(p):
    x, y, z = source.model.world(p)
    return [round(v, 6) for v in (x, z, -y)]


def pector(v):
    x, y, z = source.model.linear @ V(v)
    return [round(q, 7) for q in (x, z, -y)]


def register_link(label, p, d, width=6, mode="road"):
    """d points INTO the model. Preserve the exact tangent at a seam."""
    inward = V(d).normalized()
    links = source.model.info.setdefault("links", {})
    assert label not in links
    socket(label, p)
    socket(label + "Axis", V(p) + 0.625 * inward)
    links[label] = dict(width=width, mode=mode, normal=pector(inward))


def add_course(name, points, start, end, material, mode="road", **extra):
    rows = source.model.info.setdefault("courses", {})
    assert name not in rows
    rows[name] = dict(
        start=start, end=end, mode=mode, surface=material, strip=points, **extra
    )


class Run(Route):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # No flat spot at an S-bend inflection. Divide the road into
        # equal parameter stations with finer spacing over vertical curves.
        self.n = max(
            self.n,
            ceil(
                self.length
                / (
                    0.561
                    if any((self.angle, self.bank, self.height, self.wave, self.shift))
                    else 1.21
                )
            ),
        )
        if self.n % 2:
            self.n += 1
        self.step = 1 / self.n

    def heading(self, t):
        return (
            self.angle * t
            if self.angle
            else atan2(6 * self.shift * t * (1 - t), self.length)
        )

    def tangent(self, t):
        a = self.heading(t)
        speed = (
            self.length
            if self.angle
            else hypot(self.length, self.shift * 6 * t * (1 - t))
        )
        dz = self.height * (1 if self.shape == "linear" else 6 * t * (1 - t))
        k = 3 if self.shape == "ripples" else 1
        dz += self.wave * P * k * sin(T * k * t)
        return V((sin(a), cos(a), dz / speed)).normalized()

    def frame(self, t):
        a = self.heading(t)
        right = V((cos(a), -sin(a), self.bank * sin(t * P) ** 2)).normalized()
        forward = self.tangent(t)
        normal = right.cross(forward).normalized()
        return Matrix(
            (tuple(right), tuple(normal.cross(right)), tuple(normal))
        ).transposed()

    def grid(self, t, x=0, z=0):
        # Evaluate on the stitched surface. A painted line that follows
        # a different chord can cut through a crest.
        k = min(self.n - 1, max(0, int(t * self.n)))
        return V(self.p(k / self.n, x, z)).lerp(
            V(self.p((k + 1) / self.n, x, z)), t * self.n - k
        )

    def marks(self, a=0, b=1):
        return (
            [a]
            + [j / self.n for j in range(1, self.n) if a + 1e-7 < j / self.n < b - 1e-7]
            + [b]
        )

    def path(
        self,
        material="asphalt",
        name="Main",
        start="In",
        end="Out",
        mode="road",
        low=None,
        high=None,
        a=0,
        b=1,
        skip=(),
        **options
    ):
        left = low if low is not None else -self.width * 0.5
        right = high if high is not None else self.width * 0.5

        def offset(x, t):
            return x(t) if callable(x) else x

        for label, t, s in ((start, a, 1), (end, b, -1)):
            if not label or label in skip:
                continue
            l, r = offset(left, t), offset(right, t)
            register_link(
                label,
                self.p(t, 0.5 * (l + r)),
                self.tangent(t) * s,
                round(r - l, 6),
                mode,
            )
        path = [
            [godpos(self.grid(t, offset(u, t))) for u in (left, right)]
            for t in self.marks(a, b)
        ]
        add_course(name, path, start, end, material, mode, **options)
        return self

    def ribbon(self, profile, c, a=0, b=1, stations=None, shade=None, reverse=False):
        """profile(t) is a piecewise section. Rows share vertices only
        where the shading is meant to be continuous."""
        if stations is None:
            stations = self.marks(a, b)
        m = None
        rows = []
        colors = []
        uv = []
        count = max(1, round(self.length / 4))
        for i, t in enumerate(stations):
            knots = profile(t) if callable(profile) else profile
            if m is None:
                m = len(knots)
            assert len(knots) == m
            rows.append([self.grid(t, x, z) for x, z in knots])
            for j, (x, z) in enumerate(knots):
                if shade:
                    colors.append(pigment(shade(t, x, z, i, j))[1])
                uv.append((x * 0.25 + 0.5 + z * 0.238, t * count - z * 0.319))
        obj = source.model.active
        offset = len(obj.v)
        surface(rows, c, reverse=reverse)
        if len(c) == 7 and c[0] in "NS":
            if not hasattr(obj, "mapping"):
                obj.mapping = {}
            obj.mapping[offset] = uv
        if shade:
            obj.c[offset:] = colors

    def painted(self, x, w, c=chalk_line, a=0, b=1, z=0.007):
        def hem(t):
            mid = x(t) if callable(x) else x
            span = w(t) if callable(w) else w
            return [(mid - span * 0.5, z), (mid + span * 0.5, z)]

        self.ribbon(hem, c, a, b)

    def at(self, t, x=0, z=0):
        return at(self.grid(t, x, z), self.frame(t))


def fleck(color, f=0.071):
    return tone(color, rng().uniform(1 - f, 1 + f))


def cut_bank(r, depth=0.361, base="N8d735b", lip=0.423, cap="Nad9a80", ends=True):
    # Sides and bottom of the road only. Top is a separate continuous layer.
    w = r.width * 0.5
    bottom = w + lip
    r.ribbon([(-bottom, -depth), (bottom, -depth)], base, reverse=True)
    for s in sides:
        rev = s < 0
        r.ribbon(
            [
                (s * w, -0.009),
                (s * (w + 0.177), -0.026),
                (s * (bottom - 0.061), -0.078),
                (s * bottom, -0.13),
            ],
            cap,
            reverse=rev,
        )
        r.ribbon([(s * bottom, -0.13), (s * bottom, -depth)], base, reverse=rev)
        r.ribbon([(s * w, 0.002), (s * w, -0.037)], tone(cap, 0.811), reverse=rev)
    if ends:
        outline = [
            (-bottom, -depth),
            (bottom, -depth),
            (bottom, -0.13),
            (bottom - 0.061, -0.078),
            (w + 0.177, -0.026),
            (w, -0.009),
            (w, 0),
            (-w, 0),
            (-w, -0.009),
            (-w - 0.177, -0.026),
            (-bottom + 0.061, -0.078),
            (-bottom, -0.13),
        ]
        for t in [0, 1]:
            pts = [r.p(t, x, z) for x, z in outline]
            faces = []
            for tri in source.tessellate_polygon([[V(u) for u in outline]]):
                faces.append(tuple(tri[::-1] if t else tri))
            mesh(pts, faces, base)


def tarmac(r, c=asphalt, divider="dash", edge=True, base=True):
    w = r.width * 0.5
    if base:
        cut_bank(r, cap=ash)
    points = {-w, -w + 0.179, 0, w - 0.179, w}
    for k in (-0.5, 0.5):
        for side in (-1, 1):
            x = k * w + 0.807 * side
            points.update(
                x + f for f in (-0.318, -0.08, 0.077, 0.318) if abs(x + f) < w
            )

    def color(t, x, z, i, j):
        fade = 1 - 0.062 * exp(-(((abs(abs(x) - w * 0.5) - 0.807) / 0.194) ** 2))
        return tone(
            c, fade * (0.84 if abs(x) > w - 0.04 else 1) * rng().uniform(0.987, 1.017)
        )

    r.ribbon([(x, 0) for x in sorted(points)], c, shade=color)
    if edge:
        for s in sides:
            r.painted((w - 0.288) * s, 0.101, chalk_line, z=0.008)
    if divider == "dash":
        n = max(2, round(r.length / 3))
        for j in range(n):
            r.painted(0, 0.119, chalk_line, (j + 0.198) / n, (j + 0.802) / n)
    elif divider == "double":
        for s in sides:
            r.painted(s * 0.111, 0.091, saffron_line)
    elif divider == "single":
        r.painted(0, 0.117, saffron_line)


def catseye(r, t, x, col=reflector):
    with r.at(t, x, 0.017):
        box(O, (0.099, 0.088, 0.035), gunmetal, 0.007)
        for s in sides:
            box((0, s * 0.034, 0.009), (0.081, 0.023, 0.024), col, 0.003)


def soft_rock(p, d, col):
    """Two broken rings with a crust and a buried foot."""
    with at(p, scale=d):
        n = rng().randint(5, 8)
        off = rng().uniform(0, 1)
        pts = [
            (
                cos(a * T / n + off) * rng().uniform(0.789, 1.1),
                sin(a * T / n + off) * rng().uniform(0.786, 1.097),
            )
            for a in range(n)
        ]
        lower = [(x, y, -0.317) for x, y in pts]
        edge = [
            (x * 0.947, y * 0.948, 0.38 + rng().uniform(-0.247, 0.267)) for x, y in pts
        ]
        cap = [
            (0.634 * x + 0.117, 0.651 * y - 0.161, 0.88 + x * 0.071 - y * 0.13)
            for x, y in pts
        ]
        faces = [tuple(range(n - 1, -1, -1)), tuple(range(2 * n, 3 * n))]
        for j in (0, n):
            for i in range(n):
                a, b = i + j, (i + 1) % n + j
                faces.append((a, b, b + n, a + n))
        facet(lower + edge + cap, faces, col)


def verge_grass(p, sz=1, c=summer, flowered=False):
    """Folded blades with a central vein. Small closed wedges, no alpha mask."""
    with at(p, scale=sz):
        for j in range(5):
            with at(rot=(0, 0, T * j / 5 + 0.223)):
                v = rng().uniform(0.057, 0.19)
                z = rng().uniform(0.126, 0.282)
                w = rng().uniform(0.037, 0.063)
                pts = [
                    (-w, 0.011, -0.046),
                    (0, 0.04, 0.009),
                    (w, 0.011, -0.046),
                    (0, -0.018, -0.004),
                    (0.022, v, z),
                ]
                mesh(
                    pts,
                    [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0), (0, 1, 2, 3)],
                    fleck(c, 0.166),
                )
        if flowered:
            stick(O, (0, 0.031, 0.246), 0.013, "536b31", n=5)
            with at((0, 0.031, 0.238), (0.64, -0.382, 0.373)):
                for k in range(5):
                    with at(rot=(0, 0, T * k / 5)):
                        ell((0.036, 0, 0), (0.046, 0.025, 0.016), chalk_line, n=5, m=3)
                disk((0, 0, 0.021), 0.024, 0.026, gold, Z, n=6)


def mile_post(r, t, s, wood=False, at_x=None):
    x = at_x or s * (r.width * 0.5 + 0.163)
    with r.at(t, x):
        tint = creosote if wood else "ede2c7"
        box((0, 0, -0.012), (0.236, 0.234, 0.205), basin, 0.021)
        box((0, 0, 0.409), (0.143, 0.157, 0.883), tint, 0.017)
        box((0, 0, 0.849), (0.153, 0.164, 0.152), tint, 0.013, (0, 0.241 * s, 0))
        box((0, 0, 0.635), (0.153, 0.168, 0.219), gunmetal, 0.008)
        for a in sides:
            box(
                (0, a * 0.086, 0.661),
                (0.081, 0.024, 0.092),
                chalk_line if s * a < 0 else "f39541",
                0.008,
            )


def verge(r, s, patch=0, lush=False, a=0.023, b=0.977, flowers=False):
    n = max(2, int((b - a) * r.length / 2.05))
    for j in range(n):
        t = a + (j + rng().uniform(0.227, 0.773)) * (b - a) / n
        x = s * (r.width * 0.5 + rng().uniform(0.127, 0.256))
        with r.at(t, x, -0.041):
            if lush or j % 3 == 0:
                verge_grass(
                    O,
                    sz=rng().uniform(0.711, 1.23),
                    c=fleck(summer, 0.114),
                    flowered=flowers and (j + patch) % 4 == 0,
                )
            for k in range(rng().randint(1, 3)):
                sz = rng().uniform(0.046, 0.116)
                soft_rock(
                    (
                        s * rng().uniform(-0.196, 0.037),
                        rng().uniform(-0.268, 0.268),
                        0.009,
                    ),
                    (sz, sz * 1.16, sz * rng().uniform(0.43, 0.71)),
                    fleck(fieldstone, 0.189),
                )


def chippings(r, count=26, shoulder=0, c="a67d59", buried=False):
    w = r.width * 0.5
    for _ in range(count):
        s = rng().choice(sides)
        x = (
            rng().uniform(0, w - 0.188)
            if not shoulder
            else rng().uniform(w - shoulder, w - 0.042)
        )
        with r.at(rng().uniform(0.021, 0.979), s * x):
            for j in range(rng().randint(1, 3)):
                sz = rng().uniform(0.022, 0.091)
                with at((0.049 * j, 0.074 * j, 0), rot=(0, 0, rng().random() * T)):
                    if buried or sz < 0.051:
                        pts = [
                            (sz * u, sz * v * 0.559, 0.004 + rng().uniform(0, 0.0017))
                            for u, v in circle(5)
                        ]
                        mesh(pts, [(0, 1, 2, 3, 4)], fleck(c, 0.213))
                    else:
                        soft_rock(O, (sz, sz * 0.714, 0.023), fleck(c, 0.196))


def overband(r, t, x, angle=-0.45, length=1.9):
    with r.at(t, x, 0.006):
        for offset, lean, start, end in [
            (0, angle, -0.5, 0.5),
            (0.014, angle + 0.814, 0.0, 0.319),
        ]:
            with at((offset, 0, 0), rot=(0, 0, lean)):
                left = []
                right = []
                for j in range(9):
                    u = length * (start + (end - start) * j / 8)
                    y = rng().uniform(-0.071, 0.071)
                    w = 0.008 + 0.014 * sin(P * j / 8)
                    left.append((u, y - w, 0))
                    right.append((u, y + w, 0))
                surface([left, right], "38353d")


def ribbon_earth(r, c=pale_earth, track="Sbe8a52", soft=False, verges=True, base=True):
    if base:
        cut_bank(r, base=darkbank, lip=0.439, cap=loam)
    w = r.width * 0.5

    def rows(t):
        coords = [-w, -w + 0.092, -w + 0.236, -w + 0.469]
        for s in sides:
            dx = 0.066 * sin(t * T + 0.58) + s * 0.037 * sin(2 * T * t)
            coords.extend(
                [
                    s * 0.958 + a + dx
                    for a in [
                        -0.498,
                        -0.285,
                        -0.193,
                        -0.094,
                        0.034,
                        0.148,
                        0.209,
                        0.364,
                        0.479,
                    ]
                ]
            )
        coords.extend([w - 0.469, w - 0.236, w - 0.106, w])
        return [
            (x, 0 if j not in (0, len(coords) - 1) else -0.009)
            for j, x in enumerate(coords)
        ]

    def shade(t, x, z, i, j):
        delta = abs(abs(x - 0.066 * sin(t * T + 0.58)) - 0.958 - 0.037 * sin(2 * T * t))
        tint = mix(c, track, 0.949 * exp(-((delta / 0.206) ** 4)))
        if abs(x) > w - 0.51:
            tint = mix(tint, loam, min(0.891, max(0, (abs(x) - w + 0.51) * 1.852)))
        return fleck(tint, 0.034 if not soft else 0.021)

    r.ribbon(rows, c, shade=shade)
    if verges:
        for s in sides:

            def bank(t):
                m = 0.097 * cos(T * t * 3 + 0.815 * s) + 0.046 * sin(T * 8 * t)
                return [
                    (s * (w - 0.153 + m), 0.006),
                    (s * (w + 0.054), 0.037 + 0.022 * sin(T * 3 * t + s)),
                    (s * (w + 0.291), -0.012),
                    (s * (w + 0.371), -0.083),
                ]

            r.ribbon(
                bank,
                turf,
                reverse=s < 0,
                shade=lambda t, x, z, i, j: fleck(turf if j > 0 else "S8c793b", 0.143),
            )


def fresh_tarmac():
    edit(
        "Cut a six-metre carriageway with graded shoulders and a painted aggregate surface. Faded the running lanes, sealed two cracks and fitted inset glass reflectors between the centre dashes."
    )
    r = Run(length=12).path()
    tarmac(r)
    for j in range(1, 4):
        catseye(r, j / 4, 0)
    for s in sides:
        verge(r, s, patch=1)
        for t in (0.174, 0.824):
            mile_post(r, t, s)
    overband(r, 0.271, -1.52, 0.632)
    overband(r, 0.766, 1.588, -0.223, 1.231)
    chippings(r, 13, 0.217, "c0aa81", True)


def valley_lane():
    edit(
        "Ground two tire paths into a fine ochre gravel surface, with a grass lip into a darker cut bank. Scattered local stone chips and daisies outside the driving line. Matched the junction width and level."
    )
    r = Run(length=12, sections=24).path("gravel")
    ribbon_earth(r)
    for s in sides:
        verge(r, s, 0, True, flowers=True)
    chippings(r, 42, 0.652)
    chippings(r, 32, 0, "af8057", True)
    for s in sides:
        for t in ([0.294, 0.613] if s < 0 else [0.517, 0.836]):
            with r.at(t, s * 3.147, 0.026):
                soft_rock(O, (0.258, 0.337, 0.189), fleck(fieldstone))
                verge_grass((s * 0.132, -0.197, -0.014), 0.76, "568231", True)


def town_setts():
    edit(
        "Replaced the flat stone grid with staggered fan courses. Sunk a gutter into each side, interrupted the kerb for two open cast grates, and fitted separate capstones at flush road ends."
    )
    r = Run().path("cobbles")
    cut_bank(r, base=ash, cap=basin)
    r.ribbon([(-3, -0.014), (3, -0.014)], "635b56")
    for j in range(30):
        y = -6 + (j + 0.5) * 0.4
        n = 12 + (j % 2)
        joints = (
            [-2.61]
            + [
                (u / 12 - 0.5) * 5.22 - 0.217 * (j % 2) + rng().uniform(-0.047, 0.047)
                for u in range(1, n)
            ]
            + [2.61]
        )
        for x1, x2 in zip(joints, joints[1:]):
            c = rng().choice(["Nab9a83", "N9e9890", "Nbbab94", "Naca296", "Na69a88"])
            dy = 0.191
            # Match adjacent course curvature, including the straight end joints.
            pts = [
                (x, Y + 0.166 * (1 - (x / 2.61) ** 2) * sin(P * (Y + 6) / 12))
                for (x, Y) in [
                    (x1 + 0.008, y - dy),
                    (x2 - 0.008, y - dy),
                    (x2 - 0.008, y + dy),
                    (x1 + 0.008, y + dy),
                ]
            ]
            cx, cy = sum(x for x, y1 in pts) / 4, sum(y1 for x, y1 in pts) / 4
            z = rng().uniform(0.002, 0.012)
            mesh(
                [(x, t, -0.022) for x, t in pts]
                + [(x * 0.948 + cx * 0.052, t * 0.943 + cy * 0.057, z) for x, t in pts],
                [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)],
                c,
            )
    for s in sides:
        for j in range(12):
            y = j - 5.5
            box((s * 3.172, y, 0.035), (0.348, 0.994, 0.23), fleck(kerbstone), 0.03)
            if j == (3 if s < 0 else 9):
                with at((s * 2.804, y, 0)):
                    box((0, 0, -0.028), (0.383, 0.991, 0.034), ink, 0.004)
                    for x in (-0.162, 0.162):
                        box((x, 0, -0.018), (0.058, 0.99, 0.066), gunmetal, 0.004)
                    for y1 in row(10, 0.102):
                        box((0, y1, -0.013), (0.329, 0.039, 0.052), gunmetal, 0.004)
            else:
                for a in sides:
                    box(
                        (s * 2.805, y + 0.248 * a, -0.028),
                        (0.381, 0.489, 0.059),
                        fleck(basin),
                        0.009,
                    )


def pool(p, rx, ry, c, edge, turn=0, water=0.009):
    with at(p, (0, 0, turn)):
        n = 35

        def radius(a):
            return (
                0.937
                + 0.069 * sin(3 * a + 0.317)
                + 0.114 * sin(5 * a - 0.59)
                + 0.037 * sin(13 * a + 0.381)
            )

        lip = [
            (u * rx * radius(a * T / n), v * ry * radius(a * T / n), water)
            for a, (u, v) in enumerate(circle(n))
        ]
        inset = [(x * 0.904, y * 0.906, z) for x, y, z in lip]
        mesh(
            [(0.0, 0.0, water)] + inset,
            [(0, j + 1, 1 + (j + 1) % n) for j in range(n)],
            gloss(c),
        )
        skin(
            [
                [(x * 1.103, y * 1.091, -0.0025) for x, y, z in lip],
                [
                    (x, y, z + 0.007 * (1 + cos(4 * T * j / n)))
                    for j, (x, y, z) in enumerate(lip)
                ],
                inset,
            ],
            edge,
            False,
            False,
            True,
        )
        for a in (0.65, 1.2):
            x, y = rx * 0.38 * cos(a), ry * 0.49 * sin(a)
            mesh(
                [
                    (x + rx * u * 0.127, y + 0.018 * v, water + 0.003)
                    for u, v in circle(8)
                ],
                [tuple(range(8))],
                mix(c, "fff8ce", 0.591),
            )


def mud_track():
    edit(
        "Recessed dark wheel runs under interrupted opposing tractor prints. Shaped irregular waterlines with dark wet lips and flecks of reflected sky, plus clay thrown up on the drier grass margins."
    )
    r = Run(sections=40).path("mud")
    ribbon_earth(r, "Sa46c42", "S68422d")
    for x, t, rx, ry, a in [
        (-1.078, 0.349, 0.842, 1.423, 0.27),
        (0.862, 0.677, 1.203, 1.295, -0.438),
        (-1.681, 0.781, 0.439, 0.68, 0.288),
        (0.743, 0.173, 0.311, 0.429, -0.406),
    ]:
        pool(r.grid(t, x), rx, ry, "817260", "S694631", a, 0.019)
    for s in sides:
        verge(r, s, 0, True)
        for k in range(45):
            t = (k + 0.496) / 45
            dx = 0.066 * sin(t * T + 0.58) + s * 0.037 * sin(2 * T * t)
            with r.at(t, 0.958 * s + dx):
                for side in sides:
                    if rng().random() < 0.23:
                        continue
                    with at(
                        (side * 0.106, side * 0.042, 0.003), rot=(0, 0, -0.547 * side)
                    ):
                        obj = rng().choice(["77432b", "69402a", "774529"])
                        box(O, (0.237, 0.079, 0.009), obj, 0)
                        if rng().random() < 0.33:
                            soft_rock(
                                (side * 0.199, 0.033, -0.009),
                                (0.156, 0.067, 0.039),
                                fleck("885435", 0.167),
                            )
    chippings(r, 53, 1.211, "704b32")


def bank_drift(r, s, amount=0.683, base="Sd0e3ee", cap="Sfffdf0"):
    w = r.width * 0.5

    def ringline(t):
        v = sin(t * T * 3 + 0.83 * s) * 0.21 + cos(t * T * 5 + 0.473) * 0.071 + 0.74
        z = amount * v * sin(P * t) ** 0.817
        x = w + 0.217 - 0.089 * z
        return [
            (s * (w - 0.064 - 0.131 * z), -0.008),
            (s * (x - 0.199 - 0.032 * z), 0.123 * z + 0.013),
            (s * (x - 0.109), 0.861 * z + 0.039),
            (s * (x + 0.094), z + 0.03),
            (s * (x + 0.244 + z * 0.421), 0.792 * z),
            (s * (x + 0.328 + 0.518 * z), 0.276 * z - 0.108),
            (s * (x + 0.266 + 0.402 * z), -0.257),
            (s * (w + 0.192), -0.222),
        ]

    palette = [
        base,
        mix(base, cap, 0.465),
        cap,
        cap,
        mix(cap, base, 0.28),
        base,
        tone(base, 0.932),
        base,
    ]
    r.ribbon(
        ringline,
        cap,
        reverse=s < 0,
        shade=lambda t, x, z, i, j: fleck(palette[j], 0.025),
    )
    # Close both drift ends with the same profile so duplicate sections join.
    for t in (0, 1):
        points = ringline(t)
        faces = source.tessellate_polygon([[V(p) for p in points]])
        verts = [r.grid(t, x, z) for x, z in points]
        mesh(verts, [f[::-1] if t == 1 else f for f in faces], base)


def marker_wand(r, t, s):
    with r.at(t, 3.148 * s):
        cyl((0, 0, 0.817), 0.046, 1.886, "f25623", n=9)
        for z in (1.081, 1.526):
            cyl((0, 0, z), 0.049, 0.213, chalk_line, n=9)
        cyl((0, 0, 1.767), 0.067, 0.079, gunmetal, n=9)
        box((0, 0, 1.311), (0.183, 0.104, 0.129), reflector, 0.019)


def ice_lane():
    edit(
        "Swept varied drifts behind tall striped snow stakes. Packed the driving grooves blue, placed glazed wind-scoured patches between them and graded loose powder into both shoulders."
    )
    r = Run(sections=50).path("packed_snow")
    cut_bank(r, cap="Sc6d4dd")
    ribbon_earth(r, "Sf0f5f3", "Sabcadc", soft=True, base=False, verges=False)
    for s in sides:
        bank_drift(r, s, 0.825 if s < 0 else 0.592)
        for t in (0.104, 0.536, 0.916):
            marker_wand(r, t, s)
        for i in range(24):
            with r.at(rng().uniform(0.076, 0.926), s * rng().uniform(2.179, 2.655)):
                sz = rng().uniform(0.034, 0.105)
                soft_rock(O, (sz, sz * 0.78, sz * 0.68), "edf5fa")
    for x, t, s in [
        (-1.089, 0.165, 0.758),
        (0.893, 0.799, 1.173),
        (-0.396, 0.537, 0.916),
    ]:
        pool(r.grid(t, x), 0.86 * s, 1.504 * s, "bbdfea", "eaf4ff", 0.39 * x)


def beach_run():
    edit(
        "Ran meandering wheel grooves between windblown sand banks. Added alternating ripple crests, clumps of marram grass and splintered tide posts banded with old rope."
    )
    r = Run(sections=48).path("sand")
    cut_bank(r, base="Sbe8f50", cap="Sdaa05b")
    ribbon_earth(r, "Sf4cf89", "Scc944c", verges=False, base=False)
    for s in sides:
        bank_drift(r, s, 0.412 if s < 0 else 0.754, "Sdeaa69", "Sffdf99")
        for i in range(42):
            t = (i + 0.498) / 42
            x = s * rng().uniform(1.68, 2.307)
            with r.at(t, x):
                l = rng().uniform(0.32, 0.86)
                z = rng().uniform(0.013, 0.033)
                rows = []
                for f, h in [(-0.09, -0.002), (0.005, z), (0.043, -0.002)]:
                    rows.append(
                        [
                            (
                                l * (j - 3) / 6,
                                f + 0.07 * ((j - 3) / 3) ** 2 - 0.081 * s * j / 6,
                                h * sin(P * j / 6) - 0.0009,
                            )
                            for j in range(7)
                        ]
                    )
                surface(rows, fleck("edc27d", 0.052))
        for j in range(6):
            t = (j + 0.68) / 6.15
            with r.at(t, 3.331 * s, 0.094):
                for k in range(3):
                    verge_grass(
                        (0.022 * s, k * 0.119, 0.008), 1.637 + k * 0.41, "9f9f47"
                    )
        for t in (0.173, 0.762) if s < 0 else (0.327, 0.823):
            with r.at(t, 3.199 * s, 0):
                with at(rot=(0.066, -s * 0.173, 0.316)):
                    cyl((0, 0, 0.534), 0.096, 1.282, "Bb88756", n=8, r2=0.077)
                    for i in range(3):
                        ring(
                            (0, 0, 0.839 + i * 0.043), 0.093, 0.024, "d6ab76", n=10, k=5
                        )
                    cyl((0, 0, 1.038), 0.085, 0.126, chalk_line, n=8)
    chippings(r, 38, 0.983, "f9e6b7", True)


def plank_deck(r, n=36, width=6.316, c="Bb37a4d", bolts=True):
    """Planks across a straight span with recessed spikes in two stringers."""
    for j in range(n):
        y = r.length * ((j + 0.5) / n - 0.5)
        length = r.length / n - 0.013
        box(
            (0, y, -0.073),
            (width + rng().uniform(-0.009, 0.04), length, 0.146),
            fleck(c, 0.132),
            0.017,
        )
        if j % 7 in (2, 3, 6):
            for a in sides:
                off = rng().uniform(-0.096, 0.096)
                reach = rng().uniform(0.32, 0.865)
                mesh(
                    [
                        (a * (width * 0.5 - 0.03), y + off + f, 0.002)
                        for f in (-0.014, 0.014)
                    ]
                    + [(a * (width * 0.5 - reach), y + off, 0.002)],
                    [(0, 1, 2) if a > 0 else (0, 2, 1)],
                    "613620",
                )
        if bolts:
            for a in sides:
                cyl((a * (width * 0.5 - 0.404), y, -0.001), 0.034, 0.015, gunmetal, n=7)
    for x in row(5, (width - 0.809) / 4):
        box((x, 0, -0.243), (0.254, r.length, 0.248), creosote, 0.019)


def board_walk():
    edit(
        "Rebuilt the causeway on five long timber stringers, with peg marks directly above them. Seated the bearer beams on stone shoes, split the plank ends and installed low bridled timber curbs."
    )
    r = Run().path("wood")
    plank_deck(r)
    for y in row(3, 4.92):
        box((0, y, -0.48), (6.556, 0.397, 0.304), timber, 0.019)
        for s in sides:
            box((2.766 * s, y, -0.914), (0.729, 0.784, 0.608), fieldstone, 0.038)
            box((2.766 * s, y, -0.657), (0.821, 0.88, 0.186), basin, 0.017)
    for s in sides:
        for y in row(4, 3):
            box((s * 3.091, y, 0.094), (0.178, 2.976, 0.187), fleck(creosote), 0.019)
            for a in sides:
                with at((s * 3.091, y + a * 1.061, 0.096)):
                    box(O, (0.197, 0.136, 0.213), gunmetal, 0.007)
                    bolt((0, 0, 0.107), 0.033, Z)


def chevron_board(r, t, s, sign, c="f5ba30", at_x=None, top=1.287, turn=0):
    """Reflective double face, with the direction reversed on the back."""
    with r.at(t, at_x if at_x is not None else (r.width * 0.5 + 0.164) * s):
        cyl((0, 0, top * 0.499), 0.054, top + 0.275, stainless, n=8)
        cyl((0, 0, 0.071), 0.127, 0.229, basin, n=8)
        with at((0, 0, top), rot=(0, 0, turn)):
            box(O, (0.739, 0.083, 0.754), ink, 0.024)
            for i in sides:
                with at(rot=(0, 0, P if i < 0 else 0)):
                    box((0, -0.043, 0), (0.692, 0.018, 0.708), c, 0.007)
                    poly(
                        [
                            (sign * i * x, z)
                            for x, z in [
                                (-0.228, -0.33),
                                (0.048, -0.33),
                                (0.293, 0),
                                (0.048, 0.33),
                                (-0.228, 0.33),
                                (0.024, 0),
                            ]
                        ],
                        0.056,
                        0.009,
                        ink,
                        F,
                    )
                    for dx in sides:
                        cyl((0.286 * dx, -0.053, 0), 0.018, 0.017, stainless, Y, n=6)


def farm_rail(
    r, s, n=7, h=0.886, c=timber, a=0.019, b=0.981, offset=0.178, rope_rail=False
):
    x = (r.width * 0.5 + offset) * s
    stations = [a + (b - a) * j / (n - 1) for j in range(n)]
    for j, t in enumerate(stations):
        bend = rng().uniform(-0.089, 0.089)
        with r.at(t, x):
            with at(rot=(0, bend, 0)):
                top = h + rng().uniform(-0.021, 0.041)
                box(
                    (0, 0, 0.5 * top - 0.056),
                    (0.161, 0.198, top + 0.135),
                    fleck(c, 0.158),
                    0.019,
                )
                box(
                    (0, 0, top + 0.017),
                    (0.166, 0.202, 0.058),
                    fleck("Bd6a26f", 0.126),
                    0.008,
                    (0, -s * 0.156, 0),
                )
                if j % 3 == 0:
                    box((0, 0, top - 0.083), (0.169, 0.206, 0.061), chalk_line, 0.006)
                if not rope_rail:
                    for z in (0.341, 0.76):
                        cyl((-0.144 * s, 0, z * h), 0.028, 0.143, gunmetal, X, n=8)
        if not j:
            continue
        for z in (0.341, 0.76):
            if rope_rail:
                tube(
                    [
                        r.grid(
                            stations[j - 1] + (t - stations[j - 1]) * k / 8,
                            x - s * 0.062,
                            z * h - 0.083 * sin(P * k / 8),
                        )
                        for k in range(9)
                    ],
                    0.035,
                    "c99455",
                    n=6,
                )
                continue
            pts = [r.grid(v, x - s * 0.106, z * h) for v in (stations[j - 1], t)]
            beam(*pts, (0.136, 0.071), fleck(c, 0.169), 0.009)
            if j == 3 and z < 0.36:
                beam(
                    pts[0] + V((0, 0, 0.0)),
                    pts[1] + V((0, 0, 0.419 * h)),
                    0.078,
                    creosote,
                    0.006,
                )


def rail_plate(r, s, a=0.03, b=0.97, high=0.681, count=8):
    """Pressed double wave with turned-back edges, mounted on a post web."""
    x = r.width * 0.5 + 0.193
    profile = [
        (0.072, -0.164),
        (0.012, -0.148),
        (-0.057, -0.087),
        (0.001, 0),
        (-0.057, 0.087),
        (0.012, 0.148),
        (0.072, 0.164),
        (0.086, 0.154),
        (0.023, 0.132),
        (-0.037, 0.087),
        (0.021, 0),
        (-0.037, -0.087),
        (0.023, -0.132),
        (0.086, -0.154),
    ]
    for idx in range(count):
        t = a + (b - a) * idx / (count - 1)
        with r.at(t, (x + 0.086) * s):
            box((0, 0, high * 0.518), (0.109, 0.139, high * 1.23), gunmetal, 0.009)
            box((0, 0, 0.019), (0.213, 0.231, 0.159), basin, 0.011)
            for d in sides:
                bolt((-0.141 * s, 0, high + d * 0.083), 0.026, (-s, 0, 0))
            if idx % 2 == 0:
                box(
                    (s * -0.091, 0, high + 0.16),
                    (0.152, 0.063, 0.12),
                    chalk_line,
                    0.009,
                )
                for j in sides:
                    box(
                        (s * -0.091, 0.03 * j, high + 0.169),
                        (0.119, 0.017, 0.071),
                        "fc803b" if s * j == 1 else reflector,
                        0.005,
                    )
    # Sweep the corrugation along every deck station, avoiding facets through the banked curves.
    points = [((x + dx) * s, high + z) for dx, z in profile]
    points = points[::-1] if s > 0 else points
    r.sweep(points, "Maeada5", a, b, n=max(r.n, count))
    for t in (a, b):
        with r.at(t, s * x, high):
            box(O, (0.159, 0.096, 0.349), gunmetal, 0.023)


def new_jersey(r, x=0, c="Nbdaf98", length=3.12, high=0.829, inked=False):
    n = max(1, round(r.length / length))
    for j in range(n):
        p = j / n + (0.001 if j else 0)
        q = (j + 1) / n - (0.001 if j < n - 1 else 0)
        profile = [
            (u + x, z * high)
            for u, z in [
                (-0.28, -0.049),
                (0.28, -0.049),
                (0.28, 0.185),
                (0.149, 0.395),
                (0.089, 0.96),
                (0.061, 1),
                (-0.061, 1),
                (-0.089, 0.96),
                (-0.149, 0.395),
                (-0.28, 0.185),
            ]
        ]
        r.sweep(profile, fleck(c), p, q, n=max(3, ceil(r.n / n)))
        with r.at((p + q) / 2, x, high):
            box(
                O,
                (0.164, 0.416, 0.04),
                saffron_line if j % 2 == 0 or inked else chalk_line,
                0.011,
            )
            if inked:
                for s in sides:
                    box(
                        (0.118 * s, 0, -0.209),
                        (0.018, 0.356, 0.172),
                        ink,
                        0.003,
                        (0, 0.142 * s, 0),
                    )


def high_meadow():
    edit(
        "Swept ochre gravel round a 45 degree bend, with two continuous polished ruts. Pinned a braced orchard fence to the outer shoulder. Added grass, quartz and a flowering inner verge."
    )
    r = Run(18, P / 4).path("gravel")
    ribbon_earth(r)
    farm_rail(r, -1, 9)
    for s in sides:
        verge(r, s, 1, True, flowers=s > 0)
    chippings(r, 43, 0.871)
    chippings(r, 18, 0, "c08a4e", True)


def city_radius():
    edit(
        "Laid separate radial kerbs and paving flags round the inside and outside of a town corner. Marked a pedestrian crossing with tactile stone buffers and eased the kerb across both ends of the crossing."
    )
    r = Run(14.924, P / 2, sections=40).path()
    tarmac(r, "N77727a", divider=None, edge=False, base=False)
    cut_bank(r, cap=kerbstone)
    for j in range(4):
        r.painted(0, 0.106, chalk_line, 0.281 + j * 0.18, 0.351 + j * 0.18)
    for j in range(13):
        r.painted((j - 6) * 0.433, 0.236, chalk_line, 0.066, 0.189)
    for s in sides:
        r.strip(s * 3.649, 1.341, -0.069, 0.267, "Na89784")
        for j in range(20):
            a, b = (j + 0.007) / 20, (j + 0.994) / 20
            h = 0.035 if j in (1, 2, 3) else 0.159
            r.strip(s * 3.113, 0.235, h, 0.187, fleck(kerbstone), a, b, n=2)
            for k in (0, 1):
                swatch = "Ndaa452" if j in (1, 2, 3) and k == 0 else "Nad9f8e"
                r.strip(
                    s * (3.505 + 0.539 * k),
                    0.531,
                    h - 0.009,
                    0.179,
                    fleck(swatch),
                    a,
                    b,
                    n=2,
                )
        with r.at(0.131, 3.504 * s, 0.027):
            for j in range(7):
                for x in (-0.141, 0, 0.141):
                    cyl((x, (j - 3) * 0.169, 0), 0.034, 0.015, "eab552", n=7)
        for t in (0.239, 0.907):
            with r.at(t, 3.461 * s, 0.148):
                turned(
                    O,
                    [
                        (0.154, 0.0),
                        (0.154, 0.08),
                        (0.083, 0.119),
                        (0.063, 0.56),
                        (0.104, 0.624),
                        (0.098, 0.693),
                        (0.063, 0.719),
                    ],
                    gunmetal,
                    10,
                )
                cyl((0, 0, 0.48), 0.079, 0.101, chalk_line, n=10)
                ring((0, 0, 0.127), 0.091, 0.016, stainless, n=10, k=5)


def sweep_curve():
    edit(
        "Rebuilt the broad thirty degree bend with pressed steel outer rail, double no-passing paint, inner reflector posts and aggregate shaded beneath the traffic."
    )
    r = Run(29.323, P / 6).path()
    tarmac(r, divider="double")
    rail_plate(r, -1, count=13)
    for j in range(9):
        catseye(r, (j + 0.56) / 9, 0)
    for j in range(5):
        mile_post(r, (j + 0.452) / 5, 1)
    for s in sides:
        verge(r, s)


def farm_hairpin():
    edit(
        "Re-cut the tight 180 degree hairpin with tangent-correct sockets. Faced three direction boards each way round the bend, set the outer fence on the verge and edged the apex with boulders."
    )
    r = Run(28.27433, P).path("gravel")
    ribbon_earth(r, "Sdaab72", "Sb27b41")
    farm_rail(r, -1, 17, 0.854, "B9d5b30")
    for i in range(3):
        chevron_board(r, 0.229 + 0.171 * i, -1, 1, top=1.479, turn=0.236)
    for k in range(13):
        t = 0.172 + 0.054 * k
        with r.at(t, 3.363, -0.082):
            z = rng().uniform(0.198, 0.516)
            soft_rock(
                O,
                (rng().uniform(0.334, 0.455), rng().uniform(0.291, 0.631), z),
                fleck(fieldstone, 0.159),
            )
    for s in sides:
        verge(r, s, 1, True, flowers=True)
    chippings(r, 54, 0.955)


def cross_slope():
    edit(
        "Bent the safety rail with the curve through its inflection and shortened it before the next piece. Alternated white and amber edge markers on the far bank, keeping both shoulders flush at the joints."
    )
    r = Run(26, shift=7.5).path()
    tarmac(r, asphalt_dark)
    rail_plate(r, -1, count=11)
    for j in range(6):
        mile_post(r, (j + 0.5) / 6, 1)
    for s in sides:
        verge(r, s)
    for k in range(1, 9):
        catseye(r, k / 9, 0)


def lane_shift():
    edit(
        "Poured independent barrier sections beside the offset lanes. Added top reflectors, black face patches and two-sided direction boards following the change of heading."
    )
    r = Run(14, shift=-3.672).path()
    tarmac(r, divider="double")
    for s in sides:
        new_jersey(r, 3.312 * s, inked=True)
        chevron_board(r, 0.174 if s < 0 else 0.821, s, s, top=1.372, at_x=s * 3.319)


def transverse(r, mid, span, a, b, c, z=0.011):
    r.ribbon([(mid - span * 0.5, z), (mid + span * 0.5, z)], c, a, b)


def incline():
    edit(
        "Eased a 4.2 metre climb into level entrances at both ends. Keyed three uphill warning bars to each lane, fitted six alternating post pairs and a rubble verge that follows the gradient."
    )
    r = Run(18, height=4.2).path()
    tarmac(r, "N757179", "double")
    for s in sides:
        for t in (0.067, 0.233, 0.394, 0.601, 0.766, 0.931):
            mile_post(r, t, s)
        verge(r, s, 1, True)
        for i in range(3):
            t = 0.724 + i * 0.038 if s > 0 else 0.263 - i * 0.038
            transverse(r, 1.482 * s, 1.477, t, t + 0.014, chalk_line)
    chippings(r, 23, 0.171, "9c8c83", True)


def cable_rail(r, s, h=0.943, count=8, dist=0.174, slack=0.053):
    x = s * (r.width * 0.5 + dist)
    marks = [0.019 + 0.962 * j / (count - 1) for j in range(count)]
    for i, t in enumerate(marks):
        with r.at(t, x):
            radius = 0.092 if i in (0, count - 1) else 0.061
            cyl((0, 0, h * 0.469), radius, h + 0.132, gunmetal, n=9)
            cyl((0, 0, 0.023), 0.116, 0.135, basin, n=8)
            cyl((0, 0, h + 0.027), radius + 0.009, 0.079, red_paint, n=8)
            for z in (0.297, 0.55, 0.828):
                cyl((0, 0, h * z), radius + 0.028, 0.064, stainless, n=8)
        if i:
            for z in (0.297, 0.55, 0.828):
                tube(
                    [
                        r.grid(
                            marks[i - 1] + (t - marks[i - 1]) * j / 8,
                            x,
                            h * z - slack * sin(P * j / 8),
                        )
                        for j in range(9)
                    ],
                    0.023,
                    stainless,
                    n=6,
                )


def road_dip():
    edit(
        "Lowered the bottom of the road 2.049 metres. Slung triple wire ropes between steel standards and marked the floor with paired reflectors visible on both approaches."
    )
    r = Run(18, wave=-2.049, sections=44).path()
    tarmac(r, divider="single")
    for s in sides:
        cable_rail(r, s)
        for j in range(6):
            catseye(r, (j + 0.5) / 6, 2.559 * s, "ff8754")
        verge(r, s)
    for s in sides:
        with r.at(0.5, 3.319 * s, -0.191):
            box(O, (0.186, 0.846, 0.283), basin, 0.009)
            for y in row(7, 0.096):
                box((0, y, 0.14), (0.147, 0.049, 0.034), gunmetal, 0.005)


def banked_turn():
    edit(
        "Profiled a banked ninety-degree bend. Carried the road paint all the way through the changing crossfall, guarded the outside with pressed steel and aimed four black arrows down the approaches."
    )
    r = Run(24, -P / 2, bank=-0.18, sections=54).path()
    tarmac(r, "N665e62", "double")
    rail_plate(r, 1, count=12)
    for i in range(4):
        chevron_board(r, 0.136 + 0.244 * i, 1, -1, top=1.368, turn=-0.32)
    for i in range(5):
        mile_post(r, (i + 0.499) / 5, -1)
    verge(r, -1, 1, True, flowers=True)
    for j in range(8):
        catseye(r, (j + 0.5) / 8, 0)


def crest():
    edit(
        "Cut a smooth hilltop with a 2.941 metre rise and an unbroken caution stripe. Fitted twin sets of approach bars, reflector poles and gold markers that follow the sight line over the crest."
    )
    r = Run(19, wave=2.941, sections=48).path()
    tarmac(r, "N655e6b", "single")
    for s in sides:
        for i in range(5):
            mile_post(r, (i + 0.5) / 5, s)
        verge(r, s, 0, True)
        for j in range(3):
            t = 0.084 + j * 0.039 if s < 0 else 0.901 - j * 0.039
            for side in sides:
                transverse(r, 1.302 * side, 2.337, t, t + 0.014, saffron_line)
        for j in range(4):
            catseye(r, 0.326 + j * 0.121, s * 2.474)


def waterbars():
    edit(
        "Lowered the three humps from 50 to 28.7 cm to clear the pickup’s rear bumper. Worked strips of worn gravel over the crests. Bound the banks with grass, added slim red and white depth stakes on both sides of each low spot and stones at the toes of the slopes."
    )
    r = Run(18, wave=0.287, sections=60, shape="ripples").path("gravel")
    ribbon_earth(r, "Scfa56b", "Sa67447")
    for s in sides:
        verge(r, s, 0, True)
        for t in (0.064, 0.327, 0.671, 0.936):
            with r.at(t, s * 3.119):
                cyl((0, 0, 0.483), 0.056, 1.12, red_paint, n=8)
                for j in range(4):
                    cyl((0, 0, 0.294 + 0.197 * j), 0.059, 0.094, chalk_line, n=8)
    chippings(r, 34, 0.753)


def slow_lines():
    edit(
        "Replaced square ridges with rounded rubber strips set into the road, grouped the colour changes in threes and attached recessed keepers. The smooth collision surface skips the small ribs."
    )
    r = Run().path("asphalt", rumble=[0.329, 0.671])
    tarmac(r, divider=None)
    for a, b in [(0, 0.287), (0.719, 1)]:
        r.painted(0, 0.11, chalk_line, a, b)
    for s in sides:
        for j in range(9):
            with r.at(0.5 + 0.041 * (j - 4), s * 1.349):
                box(O, (2.431, 0.148, 0.054), gunmetal, 0.017)
                c = "eca633" if j % 3 == 0 else "e5ddcb"
                box((0, 0, 0.024), (2.337, 0.122, 0.042), c, 0.018, k=2)
                for a in sides:
                    cyl((a * 1.083, 0, 0.044), 0.052, 0.012, gunmetal, n=9)
                    cyl((a * 1.083, 0, 0.051), 0.029, 0.009, stainless, n=6)
        for t in (0.283, 0.719):
            mile_post(r, t, s)


def schist(p, d, c, turn=0, tilt=0):
    """Broken, slightly sheared rock beds. Wide foot, steep split faces."""
    w, l, h = d
    with at(p, (tilt * 0.35, -tilt, turn), scale=d):
        axis = rng().uniform(-0.127, 0.127)
        line = [
            (-0.5, -0.202),
            (-0.374, -0.401),
            (0.114, -0.48),
            (0.44, -0.323),
            (0.502, -0.102),
            (0.459, 0.342),
            (0.276, 0.486),
            (-0.167, 0.424),
            (-0.501, 0.277),
        ]
        uvs = [
            (x + rng().uniform(-0.039, 0.039), y + rng().uniform(-0.039, 0.039))
            for x, y in line
        ]
        n = len(uvs)
        rings = []
        for level, k in [(-0.161, 1.0), (0.102, 1.087), (0.749, 0.953), (0.974, 0.736)]:
            rings.append(
                [
                    (
                        x * k + axis * level + rng().uniform(-0.022, 0.022),
                        y * k + level * 0.049,
                        level
                        + (x * 0.17 if level > 0 else 0)
                        + rng().uniform(-0.056, 0.056),
                    )
                    for x, y in uvs
                ]
            )
        start = len(source.model.active.v)
        skin(rings, c, flat=True)
        mat = source.model.linear.inverted()
        origin = source.model.offset
        grade(
            start, lambda q: tone(c, min(1.144, 0.798 + (mat @ (q - origin)).z * 0.329))
        )


def rock_cut(r, s, high=4):
    n = round(r.length / 2.48)
    for j in range(n):
        t = (j + 0.5) / n
        q = 0.461 + 0.604 * sin(P * t) ** 1.19 + 0.189 * cos(T * t * 3 + 0.56)
        # Follow the curve along the inside kerb, where the radius is smaller.
        step = r.length / n * (1 - s * r.angle * 4.19 / r.length)
        with r.at(t, s * 4.948, -0.178):
            h = high * q
            for g in range(3):
                y = (g % 2) * 0.076
                w = rng().uniform(2.821, 3.347)
                c = rng().choice(
                    ["Na28a72", "N82736a", "N857269", "Nac9381", "N9c8a80"]
                )
                schist(
                    (s * g * 0.201, y, h * 0.319 * g),
                    (w, step * rng().uniform(1.11, 1.296), h * 0.407),
                    c,
                    rng().uniform(-0.138, 0.146),
                    0.127 * s,
                )
                if g == 2 and j % 3:
                    schist(
                        (s * 0.53, 0.163, h * 0.974),
                        (w * 0.913, step * 0.994, h * 0.083),
                        turf,
                        0.154,
                        0.128 * s,
                    )
                    for k in range(3):
                        verge_grass(
                            (
                                s * rng().uniform(0.066, 0.815),
                                rng().uniform(-0.213, 0.221),
                                h * 1.026,
                            ),
                            1.624,
                            "708438",
                        )
        with r.at(t, 3.427 * s, -0.16):
            for k in range(3):
                sz = rng().uniform(0.24, 0.64)
                soft_rock(
                    (0.095, (k - 1) * step * 0.312, 0),
                    (sz * 0.858, sz, sz * 1.131),
                    fleck(fieldstone, 0.194),
                )


def cliff_curve():
    edit(
        "Cut an ascending gravel shelf through tilted beds of schist, avoiding an overhang into the driving lane. Braced the edge with a three-piece rail and flowered the grass pockets below the outer posts."
    )
    r = Run(17.814, -P / 4, height=3.275).path("gravel")
    ribbon_earth(r)
    rock_cut(r, -1, 4.829)
    farm_rail(r, 1, 9, 0.864, "B815332")
    for s in sides:
        verge(r, s, 0, True, flowers=s > 0)
    chippings(r, 61, 1.183)


def eroded_verge():
    edit(
        "Broke the edge open on the outside of the offset. Cut angled slips back under the grass lip, left displaced stones below the wheel line and tied low double ropes to the posts on the opposite shoulder."
    )
    r = Run(16, shift=3.123).path("gravel")
    ribbon_earth(r, "Se0b178", "Sb3834e", verges=False, base=False)

    def slip(t):
        return 0.24 * sin(t * T * 3) + 0.17 * sin(t * T * 8) - 0.76 * sin(P * t) ** 2

    r.ribbon(
        [
            (-3, -0.009),
            (-3.229, 0.012),
            (-3.438, -0.07),
            (-3.394, -0.444),
            (-3.287, -0.615),
        ],
        turf,
        reverse=True,
    )
    r.ribbon([(-3.287, -0.615), (3.484, -0.615)], darkbank, reverse=True)
    r.ribbon(
        lambda t: [
            (3, -0.009),
            (3.196 + slip(t) * 0.224, -0.062),
            (3.356 + slip(t) * 0.225, -0.15),
            (3.4 + slip(t) * 0.271, -0.412),
            (3.484, -0.615),
        ],
        "S9d602e",
        shade=lambda t, x, z, i, j: fleck("Sbc8043" if j < 3 else "S85512b", 0.134),
    )
    for t in (0, 1):
        pts = [
            (-3.287, -0.615),
            (3.484, -0.615),
            (3.4, -0.412),
            (3.356, -0.15),
            (3.196, -0.062),
            (3, -0.009),
            (-3, -0.009),
            (-3.229, 0.012),
            (-3.438, -0.07),
            (-3.394, -0.444),
        ]
        mesh(
            [r.grid(t, x, z) for x, z in pts],
            [
                tri[::-1] if t else tri
                for tri in source.tessellate_polygon([[V(p) for p in pts]])
            ],
            loam,
        )
    for j in range(12):
        t = (j + 0.48 + 0.148 * sin(j * 1.293)) / 12
        with r.at(t, 3.122 + 0.178 * sin(j * 2.181), -0.046):
            a = rng().uniform(0.31, 0.749)
            schist(
                (0.116, 0, -0.39),
                (rng().uniform(0.58, 0.82), rng().uniform(0.814, 1.221), a),
                "N986740",
                rng().uniform(-0.27, 0.27),
                -0.513,
            )
            for k in range(3):
                soft_rock(
                    (rng().uniform(-0.046, 0.49), rng().uniform(-0.38, 0.38), -0.414),
                    (0.383, 0.321, 0.216),
                    fleck(fieldstone, 0.16),
                )
        if j % 3 == 1:
            with r.at(t, 2.53):
                surface(
                    [
                        [(-0.402, -0.312, 0.004), (-0.482, -0.302, 0.004)],
                        [(0, 0.084, 0.003), (0, 0.133, 0.003)],
                        [(0.474, 0.005, 0.004), (0.472, 0.201, 0.004)],
                    ],
                    "785034",
                    reverse=True,
                )
    farm_rail(r, -1, 8, 0.812, creosote, rope_rail=True)
    verge(r, -1, 0, True)
    chippings(r, 59, 1.227)


def divided():
    edit(
        "Split the wider deck into two signed carriageways. Provided left and right collision ribbons, dashed dividers and cast median segments with high-vis cap strips. Retained the full-width connection at both ends."
    )
    r = Run(18, width=9.6)
    for label, t, k in (("In", 0, 1), ("Out", 1, -1)):
        register_link(label, r.grid(t), V(Y) * k, 9.6)
    tarmac(r, divider=None)
    new_jersey(r, high=0.617)
    for s, name in zip(sides, ["Left", "Right"]):
        low, high = sorted((s * 0.29, s * 4.8))
        r.path("asphalt", name, "In" + name, "Out" + name, low=low, high=high)
        r.painted(s * 0.467, 0.102, saffron_line)
        for j in range(6):
            r.painted(s * 2.571, 0.091, chalk_line, (j + 0.222) / 6, (j + 0.801) / 6)
            catseye(r, (j + 0.5) / 6, s * 0.651)
        for j in range(4):
            mile_post(r, (j + 0.5) / 4, s)


def comb_joints():
    edit(
        "Inset four steel expansion joints with opposing cast fingers, a dark movement gap and bolted edge rails. Interrupted lane paint before each steel plate and removed protruding studs from the ride height."
    )
    r = Run(11.34).path()
    tarmac(r, divider=None, edge=False)
    for i, y in enumerate(row(4, 2.674)):
        with at((0, y, 0)):
            box(O, (6, 0.518, 0.011), ink, 0.004)
            for s in sides:
                box((0, 0.194 * s, 0.005), (5.992, 0.144, 0.023), gunmetal, 0.005)
                for x in row(19, 0.304):
                    cyl((x, 0.201 * s, 0.015), 0.034, 0.018, stainless, n=7)
                for x in row(16, 0.364):
                    span = 0.154
                    point = x + 0.088 * s
                    poly(
                        [
                            (point + dx, 0.121 * s + u * s)
                            for dx, u in [
                                (-0.08, 0.023),
                                (0.08, 0.023),
                                (0.068, -0.198),
                                (0.039, -0.224),
                                (-0.055, -0.224),
                                (-0.081, -0.197),
                            ]
                        ],
                        0.008,
                        0.018,
                        "M8e928f",
                    )
    for i in range(5):
        a = 0 if not i else (0.5 + (-4.011 + (i - 1) * 2.674 + 0.292) / 11.34)
        b = 1 if i == 4 else (0.5 + (-4.011 + i * 2.674 - 0.292) / 11.34)
        for s in sides:
            r.painted(2.758 * s, 0.11, chalk_line, a, b)
        if i % 2 == 0:
            r.painted(0, 0.119, chalk_line, a + 0.018, b - 0.018)


def rain_lane():
    edit(
        "Replaced solid gutters with slotted cast grates on individual stone beds. Flushed the access covers with the lane and added cross-hatching, lifting eyes and a faint ring of old asphalt."
    )
    r = Run(14.2).path()
    tarmac(r, "N77727b", edge=False)
    for s in sides:
        for j in range(14):
            with r.at((j + 0.5) / 14, s * 2.814):
                box(
                    (s * 0.361, 0, 0.064), (0.317, 0.999, 0.21), fleck(kerbstone), 0.017
                )
                box(O, (0.342, 1.002, 0.011), ink, 0)
                for a in sides:
                    box((a * 0.165, 0, 0.011), (0.035, 1.003, 0.022), gunmetal, 0.006)
                for y in row(8, 0.125):
                    box(
                        (0, y, 0.013),
                        (0.315, 0.041, 0.019),
                        "M626476",
                        0.003,
                        (0, 0, -0.072 * s),
                    )
        with at((s * 1.559, 3.721 * s, 0)):
            cyl(O, 0.58, 0.013, asphalt_dark, n=22)
            cyl((0, 0, 0.008), 0.48, 0.019, gunmetal, n=26)
            ring((0, 0, 0.012), 0.439, 0.015, stainless, n=24, k=5)
            for j in sides:
                with at(rot=(0, 0, j * 0.82)):
                    for x in row(9, 0.076):
                        length = 2 * sqrt(0.408**2 - x * x)
                        box(
                            (x, 0, 0.019 + j * 0.0009),
                            (0.017, length, 0.008),
                            "M747678",
                            0,
                        )
                cyl((0, 0.388 * j, 0.024), 0.039, 0.009, ink, n=8)
    for s in sides:
        overband(r, 0.42 + 0.123 * s, 1.517 * s, 0.32 * s)


def ascent():
    edit(
        "Joined two levels six metres apart with a full ascending switchback. Cut the inside bank into layered rock terraces, adjusted fence spacing to the longer outside radius and marked the blind turn in both directions."
    )
    r = Run(36, angle=P, height=6.071, sections=70).path("gravel")
    ribbon_earth(r, "Sdcab6c", "Sb27b45")
    rock_cut(r, 1, 2.176)
    farm_rail(r, -1, 20, 1.014, "B80502d", rope_rail=True)
    for i in range(4):
        chevron_board(r, 0.167 + 0.196 * i, -1, 1, top=1.592, turn=0.516)
    for s in sides:
        verge(r, s, 0, True, flowers=True)
    chippings(r, 87, 0.914)
