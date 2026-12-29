"""Continuous sculpted profiles, sweeps, tapered ribbons and local vertex tints for V4."""

from refit import *


def grade(start, fn):
    """Pigment a newly built shape using its positions in asset space."""
    obj = source.model.active
    for j in range(start, len(obj.v)):
        obj.c[j] = pigment(fn(obj.v[j]))[1]


def turned(
    p, profile, c, n=22, warp=None, shade=None, rot=None, closed=False, cap=True
):
    """A turned section with optional custom contours. Widths are radii.

    warp(angle, radius, height, level) returns (x,y,z) at one sample.
    shade(...) returns a swatch in the base surface's finish.
    """
    with at(p, rot):
        rows = []
        colors = []
        for i, (r, z) in enumerate(profile):
            points = []
            tint = []
            for j in range(n):
                a = T * j / n
                points.append(warp(a, r, z, i) if warp else (r * cos(a), r * sin(a), z))
                if shade:
                    tint.append(pigment(shade(a, r, z, i))[1])
            rows.append(points)
            colors.extend(tint)
        obj = source.model.active
        first = len(obj.c)
        skin(rows, c, cap=cap, closed=closed)
        if shade:
            if cap and not closed:
                colors += colors[:n] + colors[-n:]
            assert len(colors) == len(obj.c) - first
            obj.c[first:] = colors


def surface(rows, c, reverse=False, back=None, thickness=0.0012):
    """A rectangular grid, across then up. Optional separately shaded reverse."""
    n = len(rows[0])
    assert n >= 2 and len(rows) >= 2 and all(len(x) == n for x in rows)
    verts = sum(rows, [])
    faces = [
        (k, k + 1, k + 1 + n, k + n)
        for j in range(len(rows) - 1)
        for k in range(j * n, j * n + n - 1)
    ]
    if reverse:
        faces = [f[::-1] for f in faces]
    mesh(verts, faces, c)
    if back:
        # Separate the reverse face. Cycles and double-sided previews must not
        # alternate between the two coincident surfaces at grazing angles.
        v = [V(p) for p in verts]
        normals = [V(O) for p in v]
        boundary = {}
        for f in faces:
            nrm = mathutils.geometry.normal([v[i] for i in f])
            for i, j in zip(f, f[1:] + f[:1]):
                normals[i] += nrm
                if (j, i) in boundary:
                    del boundary[(j, i)]
                else:
                    boundary[i, j] = True
        inner = [p - thickness * n.normalized() for p, n in zip(v, normals)]
        mesh(inner, [f[::-1] for f in faces], back)
        l = len(v)
        facet(v + inner, [(j, i, i + l, j + l) for i, j in boundary], c)


def strip(points, width, depth, c, right=X):
    """Flat web or band following a centerline. Place a dimension along right."""
    pts = list(map(V, points))
    rows = []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        r = V(right[i] if isinstance(right, list) else right)
        n = t.cross(r).normalized()
        u = n.cross(t)
        assert u.length > 0.95
        rows.append(
            [
                p + width * 0.5 * s * u + depth * 0.5 * d * n
                for s, d in [(1, 1), (-1, 1), (-1, -1), (1, -1)]
            ]
        )
    skin(rows, c, flat=True)


def lobe(
    p, d, c, rot=None, fold=0.11, curve=0.12, n=6, bend=0.04, tip=0.035, soft=0.03
):
    """A folded pointed leaf growing along Y, cupped along the center vein."""
    with at(p, rot, d):
        rings = []
        for j in range(n + 1):
            v = j / n
            spread = max(tip, sin(P * v) ** 0.71 * (0.93 + 0.21 * (1 - v)))
            z = curve * v * v
            x = bend * v * v
            ring0 = []
            for t, h in [
                (1, 0),
                (0.5, -fold * 0.78),
                (0, -fold),
                (-0.5, -fold * 0.78),
                (-1, 0),
                (-0.5, 0.04 - fold * 0.78),
                (0, 0.04 - fold),
                (0.5, 0.04 - fold * 0.78),
            ]:
                ring0.append(
                    (x + 0.5 * t * spread, v, z + spread * (h + soft * (1 - abs(t))))
                )
            rings.append(ring0)
        # Viewed from the +Y tip, local +X goes down first.
        skin(rings, c)


def perforated(loop, openings, c, z=0):
    """Constrain planar triangulation to the outline and leave the inner loops empty."""
    from mathutils.geometry import delaunay_2d_cdt

    verts = []
    edges = []
    for points in [loop, *openings]:
        k = len(verts)
        verts.extend(V((x, y)) for x, y in points)
        edges.extend((k + i, k + (i + 1) % len(points)) for i in range(len(points)))
    # The output modes for merged faces can close an empty inner boundary
    # when a mesh has edges but no originating faces. Keep the CDT triangles
    # and classify their centroids in the exact input loops instead.
    out = delaunay_2d_cdt(verts, edges, [], 1, 1e-6, False)

    def inside(x, y, points):
        odd = False
        ax, ay = points[-1]
        for bx, by in points:
            if (ay > y) != (by > y) and ax + (y - ay) * (bx - ax) / (by - ay) > x:
                odd = not odd
            ax, ay = bx, by
        return odd

    fs = []
    for f in out[2]:
        a, b, d = [out[0][i] for i in f]
        x, y = (a + b + d) / 3
        if inside(x, y, loop) and not any(inside(x, y, hole) for hole in openings):
            fs.append(f)
    assert fs
    mesh([(p[0], p[1], z) for p in out[0]], fs, c)


def cutout(outline, holes, thickness, c):
    """Solid flat shape, outline and any number of through holes. CCW contours."""
    for s in sides:
        with at(scale=(1, 1, s)):
            perforated(outline, holes, c, thickness * 0.5)
    for points in [outline, *[list(reversed(h)) for h in holes]]:
        skin(
            [[(x, y, d * thickness * 0.5) for x, y in points] for d in sides],
            c,
            cap=False,
            flat=True,
        )


def oval(x, y, w, h=None, n=16):
    return [(x + u * w, y + v * (w if h is None else h)) for u, v in circle(n)]


def gloss(c):
    return "J" + c[-6:]


def sauce(p, r, h, c, drips=7, n=63, tilt=None):
    """Flow around a rim. Vary the lip along an irregular series of crests."""
    with at(p, tilt, (r, r, h)):
        lobes = [
            (
                T * (i + rng().uniform(-0.21, 0.21)) / drips,
                rng().uniform(0.36, 1),
                rng().uniform(0.135, 0.224),
            )
            for i in range(drips)
        ]

        def pour(a, w, z, j):
            d = max(
                m
                * max(
                    0, 1 - ((abs((phi - a + pi) % T - pi) / (spread * 7 / drips)) ** 2)
                )
                ** 1.09
                for phi, m, spread in lobes
            )
            strength = (1, 1, 1, 0.27, 0, 0, 0)[j]
            rr = w + 0.015 * sin(7 * a + 0.319) + d * 0.024 * strength
            return (rr * cos(a), rr * sin(a), z - d * strength)

        turned(
            O,
            [
                (0.939, -0.071),
                (0.991, -0.092),
                (1, -0.016),
                (0.996, 0.022),
                (0.968, 0.071),
                (0.858, 0.109),
                (0.55, 0.131),
            ],
            gloss(c),
            n,
            pour,
            cap=False,
        )
        cyl((0, 0, 0.107), 0.628, 0.04, gloss(c), n=32)


def probe(current=None, first=0):
    """Freeze the current surface. Trace a ray in local coordinates for laying details on it."""
    from mathutils.bvhtree import BVHTree

    model = source.model
    part0 = current or model.active
    basis = model.linear.inverted()
    bvh = BVHTree.FromPolygons(
        [basis @ (p - model.offset) for p in part0.v], part0.f[first:]
    )

    def shoot(origin, direction):
        p, n, idx, d = bvh.ray_cast(V(origin), V(direction).normalized())
        return (p, n)

    return shoot


def settle(node, base, step=0.002, limit=0.076, gap=0.00013):
    """Lower a rigid component onto another from a known clear start.

    Bracket the first contact in steps shorter than the foot thickness, then
    bisect the gap. Use in ascending stack order on supported, nearly flat feet.
    """
    from mathutils.bvhtree import BVHTree

    piece = hull(node)
    other = hull(base)
    fixed = BVHTree.FromPolygons(other.v, other.f)

    def contact(t):
        v = V((0, 0, t))
        return fixed.overlap(BVHTree.FromPolygons([p - v for p in piece.v], piece.f))

    if contact(0):
        raise ValueError((node, base, "starts in contact"))
    for j in range(1, ceil(limit / step) + 1):
        b = step * j
        if contact(b):
            break
    else:
        raise ValueError((node, base, "no support"))
    a = b - step
    for _ in range(9):
        m = (a + b) / 2
        if contact(m):
            b = m
        else:
            a = m
    relocate(node, (0, 0, gap - a))
    return a - gap


def oblique(name, direction, limits=None, op="rot"):
    """Drive a spindle on a non-cardinal axis. Take a vector in current Blender space."""
    n = (source.model.linear @ V(direction)).normalized()
    assert n.length > 0.99
    vec = [n.x, n.z, -n.y]
    j = max(range(3), key=lambda j: abs(vec[j]))
    motion(name, "xyz"[j], limits, op)
    source.model.info["motion"][name]["axis_vector"] = vec
