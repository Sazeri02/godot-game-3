"""Hand-placed fracture, spill and deformation tools.

Damage models are grounded replacement tableaux. A fallen chunk has its own
rigid node. Shards, broken staves and crumbs are part of the surrounding mesh.
All dimensions and cut planes refer to the corresponding intact prop.
"""

import clay as sculpt
from landscape import *
from kits import cargo as freight
from kits.cargo import (
    icing_rose,
    berries,
    sugar_person,
    keyboard,
    vase,
    carton,
    pipe,
    cable_reel,
    goldfish,
    churn,
)
from kits.street import letter
from plan import BOOKS, book
from importlib import import_module


def original(ident):
    """Resolve a stable item number directly against its Blender recipe."""
    for key, _, _ in BOOKS:
        prefix, start, count, _ = book(key)
        if start <= ident < start + count:
            idx = ident - start
            for family, names, fn in import_module("kits." + key).GROUPS:
                names = names.split() if isinstance(names, str) else names
                if idx < len(names):
                    return fn, idx, names[idx]
                idx -= len(names)
    raise KeyError(ident)


def damage(ident, event):
    fn, idx, slug = original(ident)
    note(replaces=ident, intact=slug, damage=event)


def copy_mesh(ident, only=None, exclude=(), mapper=None):
    """Flatten a source into the current rigid fragment without its old sockets.
    Useful for a section bent out of alignment, or a toppled surviving subassembly.
    Optional mapper receives the vertex and original rigid node name.
    """
    fn, idx, slug = original(ident)
    current = sculpt.model
    try:
        source = sculpt.reset(ident, current.stage)
        fn(idx, slug)
    finally:
        sculpt.model = current
    dst = current.active
    for key, obj in source.parts.items():
        if not obj.v or key in exclude or only and key not in only:
            continue
        off = len(dst.v)
        dst.v.extend(
            current.world(mapper(p.copy(), key) if mapper else p) for p in obj.v
        )
        dst.f.extend(
            (
                tuple(off + i for i in f)
                if current.linear.determinant() > 0
                else tuple(off + i for i in reversed(f))
            )
            for f in obj.f
        )
        matrix = current.linear.inverted().transposed()
        dst.n.extend(
            [
                (matrix @ n).normalized() if n is not None and mapper is None else None
                for n in obj.n
            ]
        )
        dst.c.extend(obj.c)
        dst.m.extend(obj.m)


@contextmanager
def fallen(name, xy, rot=None, scale=1, height=0, origin=O):
    """Set a loose part down on its lowest transformed point. Use at top level."""
    before = sculpt.model
    with part(name), at((xy[0], xy[1], 0), rot, scale), at(tuple(-u for u in origin)):
        piece = before.active
        yield
        if not piece.v:
            raise ValueError(name)
        dz = height - min(p.z for p in piece.v)
        for p in piece.v:
            p.z += dz
        for child in before.parts.values():
            if child.parent == piece.name:
                child.pos.z += dz
        piece.pos = V(
            [
                (max(v[j] for v in piece.v) + min(v[j] for v in piece.v)) * 0.5
                for j in range(3)
            ]
        )


def spill(p, w, d, c, h=0.033, seed=1, gloss=None):
    """A continuous, softened wavy spill with a few satellite drops."""
    with at(p, scale=(w, d, h)):
        n = 38 if refined() else 18
        rim = []
        for j, (x, y) in enumerate(circle(n)):
            a = j * T / n
            r = (
                0.891
                + 0.118 * cos(3 * a + seed * 0.246)
                + 0.077 * sin(7 * a + seed * 1.581)
                + 0.055 * cos(11 * a)
            )
            rim.append((x * r, y * r))
        vs = [
            (r * x, r * y, z)
            for r, z in (
                (0.921, 0),
                (1, 0.312),
                (0.978, 0.677),
                (0.863, 0.849),
                (0.584, 0.952),
            )
            for x, y in rim
        ]
        fs = []
        for j in range(4):
            fs += band_faces(j * n, (j + 1) * n, n)
        fs.append(tuple(reversed(range(n))))
        fs.append(tuple(range(n * 4, n * 5)))
        mesh(vs, fs, c)
        for j in range(5):
            a = seed + 0.932 * j
            r = 0.058 + 0.03 * (j % 3)
            ell((1.191 * cos(a), 1.093 * sin(a), 0.199), (r, r * 0.773, 0.246), c, n=9)
        if gloss:
            for a in (0.41, 2.884, 4.291):
                ell(
                    (0.657 * cos(a), 0.686 * sin(a), 0.928),
                    (0.153, 0.037, 0.062),
                    gloss,
                    (0, 0, a + P * 0.5),
                    n=9,
                )


def fragments(
    p, w, d, n, c, size=0.062, thick=0.028, seed=1, arc_range=(0, T), spec=None
):
    """Unequal split shards, with their broad cut faces lying on the floor."""
    rd = Random(719 * seed + n)
    with at(p):
        for j in range(n):
            a = (
                arc_range[0]
                + (arc_range[1] - arc_range[0]) * (j + 0.076 + rd.random() * 0.819) / n
            )
            dist = rd.uniform(0.489, 1.091)
            r = size * rd.uniform(0.542, 1.342)
            h = thick * rd.uniform(0.691, 1.192)
            with at(
                (w * dist * cos(a), d * dist * sin(a), 0), (0, 0, rd.uniform(-P, P))
            ):
                pts = [
                    (-r, -r * 0.261),
                    (r * 0.794, -0.433 * r),
                    (r * 0.246, r * 0.644),
                ]
                if j % 2:
                    pts.append((-0.472 * r, 0.491 * r))
                shade = rd.choice(c) if isinstance(c, (list, tuple)) else c
                poly(pts, h * 0.5, h, shade)
                if spec and j % 3 == 0:
                    stick(
                        (-r * 0.817, -r * 0.264, h),
                        (0.533 * r, -0.369 * r, h),
                        0.057 * r,
                        spec,
                        n=5,
                    )


def wedge(p, r, h, c, a, b, ri=0, n=32):
    k = max(2, round((b - a) / T * (n if refined() else n * 0.59)))
    angles = [a + (b - a) * j / k for j in range(k + 1)]
    arcpts = [(r * cos(t), r * sin(t)) for t in angles]
    arcpts += [(ri * cos(t), ri * sin(t)) for t in reversed(angles)] if ri else [(0, 0)]
    with at(p):
        poly(arcpts, 0.5 * h, h, c)


def shard_shell(p, r, h, c, lo, hi, a=0, b=T, k=18, th=0.049, trim=None):
    """Broken open vessel. Non-periodic upper and lower crack heights."""
    with at(p):
        n = k if refined() else max(4, k * 2 // 3)
        pts = []
        for j in range(n + 1):
            u = j / n

            def level(q):
                if isinstance(q, (float, int)):
                    return q
                pos = u * (len(q) - 1)
                return q[int(pos)] + (
                    q[min(int(pos) + 1, len(q) - 1)] - q[int(pos)]
                ) * (pos % 1)

            def rad(t):
                if isinstance(r, (float, int)):
                    return r
                f = t * (len(r) - 1)
                return r[int(f)] + (r[min(int(f) + 1, len(r) - 1)] - r[int(f)]) * (
                    f % 1
                )

            t = a + (b - a) * u
            base = level(lo)
            top = level(hi)
            rings = []
            for z in (base, (base + top) * 0.5, top):
                for dr in (0, -th):
                    rings.append(
                        ((rad(z) + dr) * cos(t), (rad(z) + dr) * sin(t), h * z)
                    )
            pts.extend(rings)
        fs = []
        for q in range(0, 6 * n, 6):
            for j in (q, q + 2):
                fs.extend([(j, j + 6, j + 8, j + 2), (j + 3, j + 9, j + 7, j + 1)])
            fs.extend([(q + 1, q + 7, q + 6, q), (q + 4, q + 10, q + 11, q + 5)])
        if b - a < T - 0.0001:
            for j in (0, 2):
                fs.extend(
                    [
                        (j, j + 2, j + 3, j + 1),
                        tuple(
                            reversed(
                                [6 * n + j, 6 * n + j + 2, 6 * n + j + 3, 6 * n + j + 1]
                            )
                        ),
                    ]
                )
        facet(pts, fs, c)
        if trim:
            tube(pts[4::6], th * 0.394, trim, n=5)


def split_board(p, length, width, depth, c=wood, rot=None):
    """Splintered plank along X, intact at its negative end."""
    with at(p, rot, scale=(length, width, depth)):
        pts = [
            (-0.5, -0.5),
            (0.377, -0.5),
            (0.502, -0.366),
            (0.31, -0.203),
            (0.473, -0.071),
            (0.396, -0.043),
            (0.504, 0.263),
            (0.326, 0.283),
            (0.457, 0.5),
            (-0.5, 0.5),
        ]
        poly(pts, 0, 1, c)
        if refined():
            poly(
                [(0.27, -0.171), (0.405, -0.299), (0.31, -0.203), (0.455, -0.079)],
                0.509,
                0.026,
                sand,
            )
            poly([(0.147, 0.226), (0.454, 0.209), (0.333, 0.285)], 0.512, 0.029, honey)


def hairline(path, c=ink, w=0.009):
    for p, q in zip(path, path[1:]):
        stick(p, q, w, c, n=6)
    for p in path[1:-1]:
        ell(p, w, c, n=7)
