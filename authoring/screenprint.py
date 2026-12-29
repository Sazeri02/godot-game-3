"""Draw the town's illustrations onto opaque UV-mapped faces, without fonts
or dependencies outside Blender. Art space is 100 x 100, lower left origin.
The same artwork can span a single sign or a page of smaller labels.
"""

from forms import *
from signwriting import drawn
import numpy as np


def round_rect(x, y, w, h, r=0, n=5):
    if not r:
        return [
            (x - w / 2, y - h / 2),
            (x + w / 2, y - h / 2),
            (x + w / 2, y + h / 2),
            (x - w / 2, y + h / 2),
        ]
    return [(x + dx, y + dy) for dx, dy in rim(w, h, r, n)]


def round_loop(pts, d=0.04, steps=4):
    out = []
    for (x0, y0), (x, y), (x1, y1) in zip(pts[-1:] + pts[:-1], pts, pts[1:] + pts[:1]):
        a = V((x0 - x, y0 - y))
        b = V((x1 - x, y1 - y))
        a *= min(0.48, d / a.length)
        b *= min(0.48, d / b.length)
        for j in range(steps + 1):
            q = j / steps
            out.append(tuple(V((x, y)) + (1 - q) ** 2 * a + q * q * b))
    return out


class Print:
    def __init__(self, paper, w=256, h=None, aa=3):
        self.w = w
        self.h = h or w
        self.aa = aa
        self.sx = w * aa / 100
        self.sy = self.h * aa / 100
        self.canvas = np.empty((self.h * aa, self.w * aa, 3), np.uint8)
        self.canvas[:] = self.rgb(paper)
        assert not hasattr(source.model, "artwork"), "one illustration sheet per model"
        source.model.artwork = self

    @staticmethod
    def rgb(c):
        return tuple(bytes.fromhex(c[-6:]))

    def raster(self):
        return (
            self.canvas[::-1].reshape(self.h, self.aa, self.w, self.aa, 3).mean((1, 3))
        )

    def fill(self, c, points, *holes):
        # Collect all edge crossings on pixel centres. Toggle at each crossing
        # so letter counters and edge chips retain the original background.
        rows = defaultdict(list)
        for path in (points,) + holes:
            loop = [(x * self.sx, y * self.sy) for x, y in path]
            for (x, y), (u, v) in zip(loop, loop[1:] + loop[:1]):
                if y == v:
                    continue
                step = (u - x) / (v - y)
                for j in range(
                    max(0, ceil(min(y, v) - 0.5)),
                    min(self.h * self.aa, ceil(max(y, v) - 0.5)),
                ):
                    rows[j].append(max(0, ceil(x + step * (j + 0.5 - y) - 0.5)))
        color = self.rgb(c)
        for j, pairs in rows.items():
            pairs.sort()
            for a, b in zip(pairs[::2], pairs[1::2]):
                self.canvas[j, a:b] = color

    def disk(self, c, x, y, r, h=None, n=36):
        self.fill(c, oval(x, y, r, h or r, n))

    def rect(self, c, x, y, w, h, r=0):
        self.fill(c, round_rect(x, y, w, h, r))

    def line(self, c, w, *pts, loop=False, square=False):
        r = w / 2
        for (x, y), (u, v) in zip(pts, pts[1:] + (pts[:1] if loop else ())):
            d = hypot(u - x, v - y)
            if d < 0.00001:
                continue
            dx = (u - x) * r / d
            dy = (v - y) * r / d
            self.fill(
                c,
                [
                    (x - dy, y + dx),
                    (u - dy, v + dx),
                    (u + dy, v - dx),
                    (x + dy, y - dx),
                ],
            )
        for x, y in (pts[1:-1] if square else pts):
            self.disk(c, x, y, r, n=15)

    def text(self, c, word, x, y, w, h, track=1.53, slant=0, arch=0):
        width = [drawn(letter)[1] if letter != " " else 3.98 for letter in word]
        size = sum(width) + track * (len(word) - 1)
        u = -size / 2
        for letter, step in zip(word, width):
            if letter != " ":
                self.fill(
                    c,
                    *[
                        [
                            (
                                x + w * (u + px + slant * (py - 5)) / size,
                                y
                                + h * (py - 5) * 0.1
                                + arch * (1 - ((u + px) * 2 / size) ** 2),
                            )
                            for px, py in path
                        ]
                        for path in drawn(letter)[0]
                    ]
                )
            u += step + track


def illustrated(verts, faces, uv, c="Iffffff"):
    obj = source.model.active
    if not hasattr(obj, "mapping"):
        obj.mapping = {}
    assert len(uv) == len(verts)
    obj.mapping[len(obj.v)] = uv
    mesh(verts, faces, c)


def print_face(p, w, h, loop=None, axis=F, region=(0, 0, 100, 100), rot=None):
    # Clockwise inputs are accepted. Optional region = x,y,width,height as
    # percentages of the full printed sheet, measured from its bottom left.
    if loop is None:
        loop = round_rect(0, 0, w, h)
    if sum(x * v - y * u for (x, y), (u, v) in zip(loop, loop[1:] + loop[:1])) < 0:
        loop = loop[::-1]
    verts = [(x, y, 0) for x, y in loop]
    x0, y0, width, height = region
    faces = tessellate_polygon([[V(p) for p in verts]])
    uv = [
        ((x0 + width * (0.5 + x / w)) * 0.01, (y0 + height * (0.5 + y / h)) * 0.01)
        for x, y in loop
    ]
    with at(p, rot if rot is not None else axes(axis)):
        illustrated(verts, faces, uv)


def plate(
    p,
    w,
    h,
    depth=0.038,
    r=0.051,
    edge=steel,
    loop=None,
    region=(0, 0, 100, 100),
    rot=None,
    back=None,
    bevel=0.006,
):
    """Single shell with front artwork, a rolled rim and a plain or printed back."""
    if loop is None:
        loop = round_rect(0, 0, w, h, r, 4)
    if sum(x * v - y * u for (x, y), (u, v) in zip(loop, loop[1:] + loop[:1])) < 0:
        loop = loop[::-1]
    t = depth * 0.5
    b = min(t * 0.65, bevel)
    with at(p, rot or axes(F)):
        skin(
            [
                [(x * (1 + 2 * d / w), y * (1 + 2 * d / h), z) for x, y in loop]
                for d, z in [(0, -t), (b, b - t), (b, t - b), (0, t)]
            ],
            edge,
            cap=False,
        )
        print_face((0, 0, t), w, h, loop, Z, region)
        if back:
            print_face(
                (0, 0, -t), w, h, [(-x, y) for x, y in loop], region=back, rot=(0, P, 0)
            )
        else:
            v = [(x, y, -t) for x, y in loop]
            mesh(
                v,
                [
                    tuple(reversed(tri))
                    for tri in tessellate_polygon([[V(pt) for pt in v]])
                ],
                edge,
            )
