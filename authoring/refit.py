"""Shared sculpting helpers for the second, in-context review of the library."""

import clay as source
from props import *
from hazard_tools import motion

# Local XY mapped onto YZ. Extrusions point to the rider's right.
SIDE = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))


def rim(w, d, r, n=4):
    r = min(r, w * 0.499, d * 0.499)
    for a, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(n + 1):
            t = (a + j / n) * P * 0.5
            yield ((w * 0.5 - r) * sx + r * cos(t), (d * 0.5 - r) * sy + r * sin(t))


def skin(rings, c, cap=True, closed=False, flat=False):
    """Loft open or closed contour rings, seams split at the caps."""
    k = len(rings[0])
    assert k >= 3 and all(len(p) == k for p in rings)
    verts = [v for row in rings for v in row]
    fs = []
    for j in range(1, len(rings)):
        fs += band_faces(k * (j - 1), k * j, k)
    if closed:
        fs += band_faces(k * (len(rings) - 1), 0, k)
    elif cap:
        start = len(verts)
        verts += rings[0] + rings[-1]
        fs.extend(
            [
                tuple(range(start + k - 1, start - 1, -1)),
                tuple(range(start + k, start + 2 * k)),
            ]
        )
    if flat:
        facet(verts, fs, c)
    else:
        mesh(verts, fs, c)


def press(p, profiles, c, rot=None, n=4, closed=False):
    """Rounded rectangular pressings. Each cross section is z, w, d, corner, [y, x]."""
    with at(p, rot):
        shapes = []
        for z, w, d, r, *off in profiles:
            dy, dx = (off + [0, 0])[:2]
            shapes.append([(x + dx, y + dy, z) for x, y in rim(w, d, r, n)])
        skin(shapes, c, closed=closed)


def flat_panel(p, w, h, t, r, c, axis=F, n=4):
    with at(p, axes(axis)):
        poly(list(rim(w, h, r, n)), 0, t, c)


def gasket(p, w, h, r, t, c, axis=F, n=4, k=7):
    with at(p, axes(axis)):
        tube([(x, y, 0) for x, y in rim(w, h, r, n)], t, c, n=k, loop=True)


def board(c):
    return "B" + c[-6:]


@contextmanager
def reopen(name):
    model = source.model
    old = model.active
    model.active = model.parts[name]
    try:
        yield
    finally:
        model.active = old


def focus(key, description):
    """Optional assembly notes on individual rigid nodes."""
    source.model.info.setdefault("fittings", {})[key] = description


def hang(key, p, guide, axis, limits=None, op="rot"):
    """Add a named marker to an existing rigid member and describe its motion."""
    with reopen(key):
        socket(guide, p)
    motion(key, axis, limits, op)


def stamp(p, coords, col, r=0.008, axis=F):
    """Short shallow relief lines on a plane. A None separates strokes."""
    with at(p, axes(axis)):
        line = []
        for pt in list(coords) + [None]:
            if pt is None:
                if len(line) > 1:
                    tube(line, r, col, n=5)
                line = []
            else:
                line.append((*pt, 0) if len(pt) == 2 else pt)


def digits(p, value, height, col=ivory, axis=F, step=0.69, r=0.055):
    """Die-stamped serial numerals with consistent spacing."""
    mapping = {
        "0": [
            (0, 0.76),
            (0.01, 0.17),
            (0.12, 0.04),
            (0.367, 0.04),
            (0.48, 0.174),
            (0.48, 0.822),
            (0.365, 0.954),
            (0.116, 0.954),
            (0, 0.815),
            (0, 0.74),
        ],
        "1": [
            (0.044, 0.764),
            (0.264, 0.955),
            (0.264, 0.036),
            None,
            (0.048, 0.048),
            (0.477, 0.048),
        ],
        "2": [
            (0, 0.751),
            (0.102, 0.938),
            (0.356, 0.938),
            (0.471, 0.819),
            (0.441, 0.609),
            (0.013, 0.179),
            (0.013, 0.052),
            (0.518, 0.052),
        ],
        "3": [
            (0.036, 0.934),
            (0.437, 0.934),
            (0.457, 0.833),
            (0.211, 0.558),
            (0.433, 0.457),
            (0.472, 0.199),
            (0.357, 0.049),
            (0.139, 0.045),
            (0.009, 0.17),
        ],
        "4": [
            (0.392, 0.012),
            (0.392, 0.936),
            (0.333, 0.936),
            (0.007, 0.384),
            (0.007, 0.32),
            (0.553, 0.32),
        ],
        "5": [
            (0.471, 0.932),
            (0.046, 0.932),
            (0.046, 0.559),
            (0.349, 0.559),
            (0.467, 0.413),
            (0.453, 0.186),
            (0.324, 0.049),
            (0.116, 0.043),
            (0, 0.14),
        ],
        "6": [
            (0.433, 0.91),
            (0.287, 0.935),
            (0.103, 0.803),
            (0.035, 0.561),
            (0.03, 0.171),
            (0.136, 0.058),
            (0.342, 0.05),
            (0.458, 0.173),
            (0.458, 0.391),
            (0.369, 0.502),
            (0.158, 0.517),
            (0.029, 0.396),
        ],
        "7": [(0.012, 0.929), (0.472, 0.929), (0.499, 0.881), (0.148, 0.019)],
        "8": [
            (0.245, 0.515),
            (0.071, 0.681),
            (0.055, 0.821),
            (0.127, 0.935),
            (0.346, 0.932),
            (0.448, 0.835),
            (0.429, 0.699),
            (0.25, 0.521),
            (0.054, 0.352),
            (0.046, 0.169),
            (0.152, 0.045),
            (0.348, 0.055),
            (0.468, 0.169),
            (0.451, 0.339),
            (0.24, 0.516),
        ],
        "9": [
            (0.027, 0.09),
            (0.251, 0.05),
            (0.435, 0.264),
            (0.458, 0.809),
            (0.307, 0.952),
            (0.098, 0.922),
            (0.011, 0.774),
            (0.035, 0.593),
            (0.172, 0.496),
            (0.36, 0.53),
            (0.463, 0.664),
        ],
        "-": [(0.065, 0.484), (0.438, 0.484)],
    }
    with at(p, axes(axis), height):
        for u, d in zip(row(len(str(value)), step), str(value)):
            stamp((u - 0.245, -0.499, 0), mapping[d], col, r, Z)


def hull(name="Hull"):
    return source.model.parts[name]


def bounds(vertices):
    return tuple((min(t), max(t)) for t in zip(*vertices))


def tune(
    match,
    node="Hull",
    *,
    col=None,
    move=O,
    scale=(1, 1, 1),
    rotate=None,
    remove=False,
    expected=None
):
    """Re-fit complete shapes owned by a rigid member.

    The predicate gets center, dimensions, and swatch. Re-index all polygons,
    interior volumes and paint spans after removing a complete primitive.
    """
    piece = hull(node)
    solids = {v[1]: v for v in source.model.interiors[node]}
    volumes = []
    points = []
    normals = []
    colors = []
    polys = []
    mats = []
    spans = []
    hits = 0
    if piece.shells and piece.shells[-1][1] != len(piece.v):
        raise ValueError("Incomplete shell data for " + node)
    delta = V(move)
    mat0 = mat(rotate) @ Matrix.Diagonal(V(xyz(scale)))
    normal = mat0.inverted().transposed()
    flip = mat0.determinant() < 0
    for a, b, u, v, c in piece.shells:
        vs = piece.v[a:b]
        ns = piece.n[a:b]
        cs = piece.c[a:b]
        fs = piece.f[u:v]
        ms = piece.m[u:v]
        limits = bounds(vs)
        center = V([(lo + hi) * 0.5 for lo, hi in limits])
        dim = V([hi - lo for lo, hi in limits])
        selected = match(center, dim, c)
        if selected:
            hits += 1
            if remove:
                continue
            if col:
                c = col(c) if callable(col) else col
                surface, rgb = pigment(c)
                cs = [rgb] * (b - a)
                ms = [surface] * (v - u)
            vs = [center + delta + mat0 @ (p - center) for p in vs]
            ns = [(normal @ n).normalized() if n is not None else None for n in ns]
            if flip:
                fs = [f[::-1] for f in fs]
        start = len(points)
        offset = start - a
        if not selected and a in solids:
            kind, _, *props = solids[a]
            volumes.append((kind, start, *props))
        spans.append((start, start + b - a, len(polys), len(polys) + v - u, c))
        points.extend(vs)
        normals.extend(ns)
        colors.extend(cs)
        polys.extend([tuple(i + offset for i in f) for f in fs] if offset else fs)
        mats.extend(ms)
    if expected is not None and hits != expected:
        raise ValueError(("Refit selection", source.model.seed, node, hits, expected))
    if hits:
        piece.v, piece.n, piece.c, piece.f, piece.m = (
            points,
            normals,
            colors,
            polys,
            mats,
        )
        piece.shells = spans
        source.model.interiors[node] = volumes
    return hits


def near(p, q, tol=0.006):
    return all(b is None or abs(a - b) <= tol for a, b in zip(p, q))


def paint_swatches(tints, node="Hull"):
    """Apply palette changes in a specific part without changing its topology."""
    obj = hull(node)
    for j, (a, b, u, v, c) in enumerate(obj.shells):
        if c not in tints:
            continue
        target = tints[c]
        surf, p = pigment(target)
        obj.c[a:b] = [p] * (b - a)
        obj.m[u:v] = [surf] * (v - u)
        obj.shells[j] = (a, b, u, v, target)


def retag(name, newname):
    target = source.model
    if newname in target.parts:
        raise ValueError(newname)
    target.parts = {newname if k == name else k: p for k, p in target.parts.items()}
    target.parts[newname].name = newname
    for v in target.parts.values():
        if v.parent == name:
            v.parent = newname
    target.interiors[newname] = target.interiors.pop(name, [])


def relocate(name, vec):
    # Positions are stored in asset space until the builder establishes parent links.
    part = hull(name)
    part.v = [p + V(vec) for p in part.v]
    part.pos += V(vec)
    for other in list(source.model.parts.values()):
        if other.parent == name:
            relocate(other.name, vec)


def tambour_slat(width, depth, pitch, radius, col, inward=1):
    """Incline the inside shoulders far enough to pass the next slat on the bend.

    The local YZ contour stays just inside the wedge occupied by a slat on
    the curved rail. Its outer face runs almost the full pitch on the straight.
    """
    t = depth * 0.5
    h = pitch * 0.486
    inner = h * (1 - t / radius) - pitch * 0.022
    assert inner > 0
    with at(rot=SIDE, scale=(1, 1, 1)):
        with at(scale=(inward, 1, 1)):
            poly(
                [
                    (-t, -inner),
                    (0, -h),
                    (0.6 * t, -h),
                    (t, -h * 0.91),
                    (t, h * 0.91),
                    (0.6 * t, h),
                    (0, h),
                    (-t, inner),
                ],
                0,
                width,
                col,
            )
