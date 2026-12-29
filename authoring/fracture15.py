"""V4 impact workshop.

A fragment inherits its intact parent's *reviewed* shells, paint, UVs and scale.
Shell ranges below refer to modeling operations, independent of runtime culling.
A plane (normal, distance, swatch) retains the positive half-space. An optional
second material closes the fresh edge, separately shaded from the skin.
"""

from importlib import import_module
from mathutils.geometry import delaunay_2d_cdt
from mathutils.bvhtree import BVHTree
from forms import *
from impact import damage, original, split_board, fragments, wedge, hairline
import paintshop


def clamp(t):
    return max(0.0, min(1.0, t))


def soften(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def plane(n, d, tint):
    return (V(n), d, tint)


def invert(cut):
    return (-V(cut[0]), -cut[1], cut[2])


def split_surface(vertices, faces, colors, normals, uv, cut):
    """Clip piecewise planar faces. Keep boundary intersections shared and
    interpolate pigment in the original vertex domain. Discard unused vertices.
    """
    n, d, _ = cut
    n = V(n)
    depth = [p.dot(n) - d for p in vertices]
    links = {}
    output = []
    lines = []
    for face in faces:
        result = []
        edge = []
        for i, j in zip(face, face[1:] + face[:1]):
            a, b = depth[i], depth[j]
            if a >= 0:
                result.append(i)
            if (a >= 0) == (b >= 0):
                continue
            key = (min(i, j), max(i, j))
            if key not in links:
                if abs(a) < 1.0e-7:
                    k = i
                elif abs(b) < 1.0e-7:
                    k = j
                else:
                    k = len(vertices)
                    t = a / (a - b)
                    vertices.append(vertices[i].lerp(vertices[j], t))
                    colors.append(
                        tuple(u + t * (v - u) for u, v in zip(colors[i], colors[j]))
                    )
                    if uv:
                        uv.append(tuple(u + t * (v - u) for u, v in zip(uv[i], uv[j])))
                    u, v = normals[i], normals[j]
                    normals.append(
                        u.lerp(v, t).normalized()
                        if u is not None and v is not None
                        else None
                    )
                links[key] = k
            idx = links[key]
            result.append(idx)
            edge.append(idx)
        result = tuple(dict.fromkeys(result))
        if len(result) > 2:
            output.append(result)
        for i, j in zip(edge[::2], edge[1::2]):
            if i != j:
                lines.append((vertices[i], vertices[j]))
    used = sorted(set(i for f in output for i in f))
    refs = {i: j for j, i in enumerate(used)}
    return (
        [vertices[i] for i in used],
        [tuple(refs[i] for i in f) for f in output],
        [colors[i] for i in used],
        [normals[i] for i in used],
        [uv[i] for i in used] if uv else [],
        lines,
    )


def sectioned(axis, stations):
    """Add vertices at load points before bending long rails and continuous panels."""

    def decorate(bend):
        bend.sections = [plane((X, Y, Z)[axis], t, None) for t in stations]
        return bend

    return decorate


def split_sections(pos, fs, cs, ns, uv, planes):
    """Clip both sides together and weld shared intersections on each plane."""
    for shape in planes:
        d = [p.dot(shape[0]) - shape[1] for p in pos]
        if min(d) >= 0 or max(d) <= 0:
            continue
        old = fs
        fs = []
        links = {}
        for face in old:
            edges = [d[k] for k in face]
            if min(edges) >= 0 or max(edges) <= 0:
                fs.append(face)
                continue
            positive = []
            negative = []
            for i, j in zip(face, face[1:] + face[:1]):
                a, b = d[i], d[j]
                if a >= -1e-6:
                    positive.append(i)
                if a <= 1e-6:
                    negative.append(i)
                if a * b >= 0 or min(abs(a), abs(b)) < 1e-6:
                    continue
                key = (min(i, j), max(i, j))
                if key not in links:
                    t = a / (a - b)
                    links[key] = len(pos)
                    pos.append(pos[i].lerp(pos[j], t))
                    cs.append(tuple(u + t * (v - u) for u, v in zip(cs[i], cs[j])))
                    ns.append(None)
                    if uv:
                        uv.append(tuple(u + t * (v - u) for u, v in zip(uv[i], uv[j])))
                positive.append(links[key])
                negative.append(links[key])
            fs.extend([tuple(f) for f in (positive, negative) if len(f) >= 3])
    return fs


def fracture_face(cut, lines):
    n, d, c = cut
    if not c or not lines:
        return
    # Project contour segments on the exposed cutting plane. A winding parity
    # test keeps the bore of a vase, the rim of a plate and hollow tubes open.
    n = V(n)
    basis = axes(-n)
    inv = basis.transposed()
    origin = n * (d / n.length_squared)
    points = []
    edges = []
    for p, q in lines:
        a, b = (inv @ (u - origin) for u in (p, q))
        if (a - b).length < 0.000005:
            continue
        k = len(points)
        points.extend([a.xy, b.xy])
        edges.append((k, k + 1))
    if len(points) < 6:
        return
    verts, _, tris, *_ = delaunay_2d_cdt(points, edges, [], 1, 0.000002, False)
    faces = []
    for face in tris:
        if len(face) != 3:
            continue
        a, b, e = (verts[k] for k in face)
        # Reject sub-micrometre slivers where two cut sections meet.
        span = max((b - a).length, (e - b).length, (a - e).length)
        if abs((b - a).cross(e - a)) < 0.000002 * span:
            continue
        x, y = (a + b + e) / 3
        parity = 0
        for i, j in edges:
            (u, v), (s, t) = points[i], points[j]
            if (v > y) != (t > y) and u + (s - u) * (y - v) / (t - v) > x:
                parity ^= 1
        if parity:
            faces.append(tuple(face))
    if not faces:
        return
    used = sorted(set(i for f in faces for i in f))
    ids = {k: i for i, k in enumerate(used)}
    mesh(
        [origin + basis @ verts[k].to_3d() for k in used],
        [tuple(ids[j] for j in f) for f in faces],
        c,
        [-n.normalized()] * len(used),
    )


class Original:
    """Isolate the reviewed source while constructing a damaged scene."""

    def __init__(self, ident, event, change):
        from plan import BOOKS, book

        damage(ident, event)
        edit(change)
        fn, i, name = original(ident)
        for key, _, _ in BOOKS:
            _, first, count, _ = book(key)
            if first <= ident < first + count:
                break
        family = next(
            f
            for f, names, func in import_module("kits." + key).GROUPS
            if func == fn and name in names
        )
        review = import_module("review." + key)
        model = source.model
        try:
            old = source.reset(ident, 4)
            review.build(ident, family, i, name, fn)
            review.finish(ident, family, i, name)
            assert old.edits, (ident, "Missing V4 source")
        finally:
            source.model = model
        self.parts = old.parts
        self.ident = ident
        self.maps = {}
        self.floor = old.info.get(
            "ground", min(v.z for part in self.parts.values() for v in part.v)
        )
        if hasattr(old, "artwork"):
            model.artwork = old.artwork

    def center(self, node="Hull", pick=None):
        vs = self.vertices(node, pick)
        return V([(a + b) / 2 for a, b in bounds(vs)])

    def vertices(self, node="Hull", pick=None):
        p = self.parts[node]
        return [
            v
            for i, (a, b, *_) in enumerate(p.shells)
            if pick is None or i in pick
            for v in p.v[a:b]
        ]

    def take(
        self,
        node="Hull",
        pick=None,
        *,
        skip=(),
        bend=None,
        cut=None,
        paint=None,
        joined=False
    ):
        """Transfer a selection of shells into the active fragment in one frame."""
        if isinstance(node, (tuple, list)):
            for key in node:
                self.take(
                    key, pick, skip=skip, bend=bend, cut=cut, paint=paint, joined=joined
                )
            return
        seam = []
        old = self.parts[node]
        model = source.model
        dst = model.active
        frame = model.linear
        norm = frame.inverted().transposed()
        flip = frame.determinant() < 0
        if pick is not None:
            pick = set(pick)
            assert pick and min(pick) >= 0 and max(pick) < len(old.shells), (
                self.ident,
                node,
                len(old.shells),
                pick,
            )
        for index, (a, b, u, v, col) in enumerate(old.shells):
            if (pick is not None and index not in pick) or index in skip:
                continue
            pos = old.v[a:b]
            ns = old.n[a:b]
            cs = old.c[a:b]
            fs = [tuple(i - a for i in f) for f in old.f[u:v]]
            uv = []
            if len(col) == 7 and col[0] in paintshop.TEXTURED:
                if node not in self.maps:
                    self.maps[node] = paintshop.project(old, self.ident).tolist()
                uv = self.maps[node][a:b]
            if cut:
                pos, fs, cs, ns, uv, lines = split_surface(pos, fs, cs, ns, uv, cut)
                if not fs:
                    continue
            if bend:
                if hasattr(bend, "sections"):
                    fs = split_sections(pos, fs, cs, ns, uv, bend.sections)
                pos = [bend(v.copy()) for v in pos]
                ns = [None] * len(pos)
            if paint and col in paint:
                col = paint[col]
                cs = [pigment(col)[1]] * len(pos)
            if flip:
                fs = [f[::-1] for f in fs]
            ns = [(norm @ n).normalized() if n is not None else None for n in ns]
            off = len(dst.v)
            dst.add([model.world(p) for p in pos], fs, col, ns)
            dst.c[off:] = cs
            if uv:
                if not hasattr(dst, "mapping"):
                    dst.mapping = {}
                dst.mapping[off] = uv
            if cut and lines:
                assert not bend or not cut[-1]
                if joined:
                    seam.extend(lines)
                else:
                    fracture_face(cut, lines)
        if seam:
            fracture_face(cut, seam)

    def drop(
        self,
        name,
        xy,
        rot=None,
        node="Hull",
        pick=None,
        *,
        center=None,
        scale=1,
        height=0,
        support=(),
        kind="fall",
        skip=(),
        bend=None,
        cut=None,
        paint=None
    ):
        if center is None:
            center = self.center(node, pick) if isinstance(node, str) else O
        with loose(name, xy, rot, scale, height, center, support, kind):
            self.take(node, pick, skip=skip, bend=bend, cut=cut, paint=paint)


def role(name, kind="fall"):
    source.model.info.setdefault("debris", {})[name] = kind


@contextmanager
def loose(name, xy, rot=None, scale=1, height=0, origin=O, support=(), kind="fall"):
    """Rotate a component about a known point, then lower it to a bearing surface.
    Flat-footed clusters can be born at a fixed height. Curved and irregular
    surfaces can be lowered to first contact against one or more other parts.
    """
    model = source.model
    with part(name), at((xy[0], xy[1], 0), rot, scale), at(-V(origin)):
        obj = model.active
        yield
    assert obj.v, name
    role(name, kind)
    obj.pos = V([(l + h) / 2 for l, h in bounds(obj.v)])
    dz = height - min(p.z for p in obj.v)
    relocate(name, (0, 0, dz))
    if support:
        ground_on(name, support)


def ground_on(name, names):
    """Vertical contact between two polygon soups. For each pair of overlapping
    projected triangles, extrema are at a vertex or at an edge crossing.
    Ray contacts set a safe lower bound. A BVH overlap bracket refines it.
    """
    if isinstance(names, str):
        names = [names]
    obj = hull(name)
    vs = []
    fs = []
    for key in names:
        p = hull(key)
        off = len(vs)
        vs.extend(p.v)
        fs.extend(tuple(index + off for index in face) for face in p.f)
    other = BVHTree.FromPolygons(vs, fs)
    moving = BVHTree.FromPolygons(obj.v, obj.f)
    top = max(max(v.z for v in vs), max(v.z for v in obj.v)) + 0.2
    bottom = min(min(v.z for v in vs), min(v.z for v in obj.v)) - 0.2
    lo = 0
    for v in obj.v:
        q = other.ray_cast((v.x, v.y, top), (0, 0, -1))[0]
        if q:
            lo = max(lo, q.z - v.z)
    for v in vs:
        q = moving.ray_cast((v.x, v.y, bottom), Z)[0]
        if q:
            lo = max(lo, v.z - q.z)

    def overlap(dz):
        shift = V((0, 0, dz))
        moving = BVHTree.FromPolygons([p + shift for p in obj.v], obj.f)
        return bool(other.overlap(moving))

    hi = lo + 0.00012
    if overlap(hi):
        step = 0.007
        while overlap(hi):
            hi += step
            step *= 1.35
        for k in range(12):
            mid = (lo + hi) * 0.5
            if overlap(mid):
                lo = mid
            else:
                hi = mid
    relocate(name, (0, 0, hi))


def pool(name, xy, w, d, c, h=0.028, heading=0, seed=1, drips=7, shine=None):
    """Stream-fed puddle. A raised meniscus rolls under at the edge."""
    with part(name, (*xy, 0)), at((*xy, 0), (0, 0, heading)):
        n = 55

        def curve(a):
            return (
                0.886
                + 0.11 * cos(3 * a + seed)
                + 0.084 * sin(5 * a + seed * 0.413)
                + 0.058 * cos(9 * a - seed * 0.75)
                + 0.037 * sin(15 * a)
            )

        def outline(a, r, z, j):
            q = curve(a) * r
            return w * q * cos(a), d * q * sin(a), z * h

        turned(
            O,
            [
                (0.92, 0),
                (0.998, 0.23),
                (1, 0.49),
                (0.969, 0.74),
                (0.884, 0.88),
                (0.691, 0.93),
                (0.29, 0.995),
            ],
            c,
            n,
            outline,
            lambda a, r, z, j: mix(
                c, "ffffff", 0.156 if j == 3 else 0.065 if j == 4 else 0.002
            ),
        )
        rd = Random(seed * 197)
        for j in range(drips):
            a = (j + rd.uniform(0.03, 0.94)) * T / drips
            k = curve(a) + rd.uniform(0.108, 0.32)
            q = rd.uniform(0.016, 0.07) * min(1.4, max(0.46, w))
            ell(
                (w * k * cos(a), d * k * sin(a), h * 0.237),
                (q, q * 0.695, h * 0.234),
                c,
                (0, 0, a + 0.14),
                n=10,
                m=6,
            )
        if shine:
            for t in (0.28, 2.64, 4.48):
                x = w * 0.73 * curve(t) * cos(t)
                y = d * 0.73 * curve(t) * sin(t)
                a = atan2(d * cos(t), -w * sin(t))
                ell(
                    (x, y, h * 0.925),
                    (0.069 * w, 0.012 * d, 0.074 * h),
                    shine,
                    (0, 0, a),
                    n=10,
                    m=4,
                )
    role(name, "flow")


def crumbs(xy, rx, ry, c, k=18, r=0.036, seed=0, angles=(0, T)):
    rd = Random(seed * 21 + 51)
    for j in range(k):
        a = rd.uniform(*angles)
        m = rd.uniform(0.52, 1.13)
        s = r * rd.uniform(0.38, 1.23)
        tint = rd.choice(c) if isinstance(c, (tuple, list)) else c
        ell(
            (xy[0] + rx * m * cos(a), xy[1] + ry * m * sin(a), s * 0.597),
            (s, rd.uniform(0.51, 0.92) * s, s * 0.624),
            tint,
            (0, 0, a * 0.9),
            n=7,
            m=4,
            q=0.68,
        )


def screws(xy, d, amount=5, col=gun):
    for j in range(amount):
        a = 2.412 * j + 0.461
        r = d * (0.71 + 0.31 * cos(3.5 * j))
        with at((xy[0] + r * cos(a), xy[1] + r * sin(a), 0.015), (0.0, 0, a)):
            cyl(O, 0.009, 0.084, col, X, n=7)
            cyl((0.042, 0, 0), 0.016, 0.012, steel, X, n=6)
            for u in (0.015, 0.024, 0.033):
                cyl((-u, 0, 0), 0.011, 0.003, iron, X, n=7)


def tidy():
    """Keep paint in asset space while giving all loose pieces local pivots."""
    model = source.model
    claimed = model.info["debris"]
    for key, body in model.parts.items():
        if not body.v:
            continue
        assert body.shells and body.shells[-1][1] == len(body.v), key
        assert all(b - a == len(body.v[a:b]) for a, b, *_ in body.shells)
        if key != "Hull" and not body.parent:
            claimed.setdefault(key, "stay")
    floor = min(v.z for obj in model.parts.values() for v in obj.v)
    assert -0.016 < floor < 0.05, (model.seed, floor)
    # Parts are translated after modeling, so old axis-aligned occlusion
    # volumes must never hide a surface that is exposed by the cut.
    model.interiors.clear()
