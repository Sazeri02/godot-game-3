"""Road profiles. Cross sections are in metres. Blender chainage advances along +Y."""

from props import *

tar = "666476"
paver = "888395"
dirt = "dca266"
soil = "a66944"
gravel = "b29a89"
chalk = "fff0b2"
snow = "e0edf4"


class Route:
    """A centerline sampled with arc-length-like parameter t in [0,1].
    X offsets are measured along the plan normal. Elevation is absolute.
    The two extra tangent mounts allow snapping both heading and incline.
    """

    def __init__(
        self,
        length=12,
        angle=0,
        shift=0,
        height=0,
        wave=0,
        bank=0,
        sections=0,
        width=6,
        shape="smooth",
    ):
        self.length = length
        self.angle = angle
        self.shift = shift
        self.height = height
        self.wave = wave
        self.bank = bank
        self.width = width
        self.shape = shape
        self.n = sections or (
            max(12, ceil(abs(angle) * 12))
            if angle
            else 24 if shift or wave or height or bank else 1
        )
        if not refined() and self.n > 1:
            self.n = max(4, self.n // 3)

    def p(self, t, x=0, z=0):
        a = t * self.angle
        if self.angle:
            r = self.length / self.angle
            u, v = r * (1 - cos(a)), r * sin(a)
        elif self.shift:
            u, v = self.shift * (t * t * (3 - 2 * t) - 0.5), self.length * (t - 0.5)
            a = atan2(6 * self.shift * t * (1 - t), self.length)
        else:
            u, v = 0, self.length * (t - 0.5)
        grade = t if self.shape == "linear" else t * t * (3 - 2 * t)
        bump = (1 - cos(T * t)) * self.wave * 0.5
        if self.shape == "ripples":
            bump = (1 - cos(3 * T * t)) * self.wave * 0.5
        return (
            u + x * cos(a),
            v - x * sin(a),
            z + self.height * grade + bump + x * self.bank * sin(P * t) ** 2,
        )

    def mounts(self, prefix=""):
        for label, t, j in [("In", 0, 1), ("Out", 1, -1)]:
            socket(prefix + label, self.p(t))
            socket(prefix + label + "Axis", self.p(t + j * 0.035))
        note(ground=0)

    def sweep(self, profile, c, a=0, b=1, n=None):
        n = n or max(1, ceil(self.n * abs(b - a)))
        m = len(profile)
        pts = [
            self.p(a + (b - a) * j / n, x, z) for j in range(n + 1) for x, z in profile
        ]
        faces = [tuple(range(m)), tuple(range(n * m, (n + 1) * m))[::-1]]
        for j in range(n):
            for k in range(m):
                u, v = j * m + k, j * m + (k + 1) % m
                faces.append((u, u + m, v + m, v))
        mesh(pts, faces, c)

    def strip(self, x, w, z, thick, c, a=0, b=1, n=None):
        l = x - w / 2
        r = x + w / 2
        self.sweep([(l, z - thick), (r, z - thick), (r, z), (l, z)], c, a, b, n)

    def line(self, x, w, c=chalk, dash=0, z=0.014, start=0, end=1):
        if not dash:
            self.strip(x, w, z, 0.022, c, start, end)
        else:
            for j in range(dash):
                a = start + (end - start) * (j + 0.214) / dash
                b = start + (end - start) * (j + 0.786) / dash
                self.strip(x, w, z + 0.006, 0.027, c, a, b)

    def base(self, c=tar, shoulder=gravel, h=0.366, lip=0.35, mark=True):
        w = self.width / 2
        self.strip(0, self.width, 0, h, c)
        for s in sides:
            if refined():
                q = [
                    (w - 0.013, -h),
                    (w + lip + 0.078, -h),
                    (w + lip, -0.09),
                    (w + lip * 0.819, -0.031),
                    (w - 0.007, -0.031),
                ]
                if s < 0:
                    q = [(-x, z) for x, z in q[::-1]]
                self.sweep(q, shoulder)
            else:
                self.strip(s * (w + lip * 0.5), lip, -0.056, h - 0.056, shoulder)
        if mark and detail("Lane stripes, edge lines and contrasting shoulder seams"):
            for s in sides:
                self.line(s * (w - 0.266), 0.098, white)
            if mark == "double":
                for s in sides:
                    self.line(s * 0.141, 0.101, gold)
            elif mark == "solid":
                self.line(0, 0.139, lemon)
            else:
                self.line(0, 0.121, chalk, max(2, round(self.length / 3.421)))

    def posts(self, n=None, c=ivory, side=0):
        n = n or max(2, round(self.length / 3.71))
        for s in (sides if not side else [side]):
            x = (self.width / 2 + 0.156) * s
            for j in range(n):
                a = (j + 0.5) / n
                with at(self.p(a, x)):
                    box((0, 0, 0.362), (0.14, 0.119, 0.853), c)
                    box((0, 0, 0.61), (0.152, 0.141, 0.14), coal)
                    box(
                        (0, 0, 0.628),
                        (0.081, 0.169, 0.073),
                        orange if s == 1 else white,
                    )


def bridge_beams(r, h=0.396, c=wood):
    w = r.width / 2
    for s in sides:
        x = s * (w + 0.146)
        r.strip(x, 0.314, -0.109, h + 0.336, c)
        if detail("Longitudinal beams, end pads and bolted edge plates"):
            for a in (0, 1):
                box(r.p(a, x, -0.301), (0.538, 0.418, 0.692), stone)
            r.strip(s * (w - 0.511), 0.219, -0.141, h + 0.143, tone(c, 0.839))


def fence(r, side=0, n=7, h=1.172, c=oak, rope=False, plank=True):
    for s in sides if not side else [side]:
        x = (r.width / 2 + 0.066) * s
        for j in range(n):
            t = 0.031 + 0.938 * j / (n - 1)
            p = r.p(t, x)
            box(r.p(t, x, h * 0.441), (0.198, 0.192, h * 1.193), c, 0.026)
            if j:
                if rope:
                    a = before
                    b = p
                    mid = (V(a) + V(b)) * 0.5
                    for z in (h * 0.576, h * 0.944):
                        curl(
                            [
                                V(a) + V((0, 0, z)),
                                mid + V((0, 0, z - 0.47)),
                                V(b) + V((0, 0, z)),
                            ],
                            0.044,
                            honey,
                            k=8,
                        )
                else:
                    for z in ([h * 0.485, h * 0.886] if plank else [h * 0.851]):
                        beam(
                            V(before) + V((0, 0, z)),
                            V(p) + V((0, 0, z)),
                            (0.132, 0.159),
                            tone(c, 1.153),
                        )
            before = p
            if detail("Fence end caps, straps and countersunk hardware"):
                box(r.p(t, x, h + 0.036), (0.239, 0.227, 0.104), tone(c, 0.883), 0.023)
                if not r.angle:
                    bolt(r.p(t, x - s * 0.119, h * 0.886), 0.043, X)


def planked(r, n, c=oak, h=0.184):
    for j in range(n):
        r.strip(
            0,
            r.width,
            0,
            h,
            tone(c, [1, 0.939, 1.037, 0.884, 1.062][j % 5]),
            (j + 0.021) / n,
            (j + 0.979) / n,
            n=1,
        )
        if detail("Individual deck planks, twin nail lines and edge fasteners"):
            for s in sides:
                disk(
                    r.p((j + 0.5) / n, s * (r.width * 0.5 - 0.347), 0.011),
                    0.053,
                    0.031,
                    gun,
                    Z,
                    n=7,
                    b=0.005,
                )


def sleeper(p, w, c=wood):
    with at(p):
        box(O, (w, 0.266, 0.176), c, 0.037)


def rails(r, spacing=1.447, ties=0):
    n = ties or max(3, round(r.length / 1.034))
    r.strip(0, 3.094, -0.207, 0.331, gray)
    for i in range(n):
        t = (i + 0.5) / n
        u, v, _ = V(r.p(t, 1)) - V(r.p(t))
        with at(r.p(t, 0, -0.171), (0, 0, atan2(v, u))):
            sleeper(O, 2.612)
    for s in sides:
        x = s * spacing * 0.5
        r.strip(x, 0.131, 0, 0.133, steel)
        if detail("Rail shoes, reinforcing web and paired sleeper clips"):
            r.strip(x, 0.2, -0.087, 0.064, iron)
            for i in range(n):
                box(r.p((i + 0.5) / n, x, -0.069), (0.354, 0.239, 0.049), gun)


def support(p, w, z, h, c=stone):
    with at(p):
        box((0, 0, z - 0.198), (w, 0.948, 0.389), c, 0.071)
        for s in sides:
            box((s * w * 0.347, 0, z - h / 2), (0.642, 0.821, h), tone(c, 0.89), 0.097)
            if detail("Pier cornices, flared footings and collared column heads"):
                box((s * w * 0.349, 0, z - h + 0.252), (1.106, 1.191, 0.511), c)
                box((s * w * 0.347, 0, z - 0.411), (0.934, 1.045, 0.415), tone(c, 1.07))
