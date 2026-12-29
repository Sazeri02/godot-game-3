"""Give each opaque point a single visible surface within one rigid part.

Painter's order is the order in the source mesh. A later shell may cover
part of an earlier one. Only cut where *both* triangles face the same way
and lie on the same plane. Opposite contacts, glazing and neighbours on
different joints must survive independently. Work in barycentric coordinates
to keep the original UVs, linear vertex paint and shading across new edges.
"""

from collections import defaultdict
import numpy as np


def dot(a, b):
    return np.sum(a * b, axis=-1)


def candidates(tri):
    """Sweep an oblique interval on each quantised plane, then do exact
    forward and reverse half-plane tests. Edge contacts are not overlaps."""
    norm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    area = np.linalg.norm(norm, axis=1)
    norm /= np.maximum(area[:, None], 1e-15)
    dist = dot(norm, tri[:, 0])
    key = np.rint(np.column_stack([norm * 1e3, dist * 2e3])).astype(np.int64)
    _, grp = np.unique(key.view("V32").ravel(), return_inverse=True)
    coord = tri @ np.array([0.867, -0.384, 0.741])
    coord /= max(1.0, float(np.ptp(coord)) * 1.03)
    low, high = coord.min(1) + grp.ravel(), coord.max(1) + grp.ravel()
    index = np.argsort(low, kind="stable")
    end = np.searchsorted(low[index], high[index] - 1e-9)
    count = np.maximum(0, end - np.arange(1, len(tri) + 1))
    a = np.repeat(np.arange(len(tri)), count)
    if not len(a):
        return
    b = a + 1 + np.arange(len(a)) - (np.cumsum(count) - count)[a]
    i = np.minimum(index[a], index[b])
    j = np.maximum(index[a], index[b])
    keep = (area[i] > 1e-9) & (area[j] > 1e-9)
    i, j = i[keep], j[keep]
    mn, mx = tri.min(1), tri.max(1)
    keep = np.all((mx[i] + 2e-6 > mn[j]) & (mx[j] + 2e-6 > mn[i]), axis=1)
    i, j = i[keep], j[keep]
    if not len(i):
        return
    good = dot(norm[i], norm[j]) > 0.99999999
    for p, q in ((i, j), (j, i)):
        distance = dot(tri[p] - tri[q, :1], norm[q, None])
        good &= (np.abs(distance) < 1.85e-6).all(1)
    i, j = i[good], j[good]
    if not len(i):
        return

    # For each directed edge of q, all vertices of p must not lie outside.
    def margins(p, q):
        e = tri[q][:, [1, 2, 0]] - tri[q]
        inside = np.cross(norm[q, None], e)
        inside /= np.maximum(1e-14, np.linalg.norm(inside, axis=2, keepdims=True))
        return (inside @ tri[p].transpose(0, 2, 1)) - dot(inside, tri[q])[:, :, None]

    f = margins(j, i)
    keep = (f.max(2) > 2.0e-6).all(1)
    i, j = i[keep], j[keep]
    if not len(i):
        return
    g = margins(i, j)
    keep = (g.max(2) > 2.0e-6).all(1)
    for u, v, distances in zip(i[keep], j[keep], g[keep]):
        yield int(u), int(v), distances


def subtract(poly, planes):
    """Keep convex pieces outside this cutter. The inside remainder
    passes to the next edge. Conservation tests run before tessellation."""
    pieces = []
    current = poly
    for side in planes:
        values = current @ side
        if values.max() <= 1e-10:
            return [poly]
        if values.min() >= -1e-10:
            continue
        values[np.abs(values) < 1e-10] = 0
        outside = []
        inside = []
        for j, b in enumerate(values):
            a = values[j - 1]
            if a * b < 0:
                crossing = current[j - 1] + (current[j] - current[j - 1]) * (
                    a / (a - b)
                )
                inside.append(crossing)
                outside.append(crossing)
            if b >= 0:
                inside.append(current[j])
            if b <= 0:
                outside.append(current[j])
        if len(outside) >= 3:
            pieces.append(np.array(outside))
        current = np.array(inside)
        if len(current) < 3:
            return [poly]
    return pieces


def separate(tris, which, pos, normal, color, uv, opaque):
    """Inputs and output match compile_asset.write_glb array layout."""
    original = tris, which, pos, normal, color, uv
    subset = np.flatnonzero(opaque[which])
    if len(subset) < 2:
        return original
    tri = pos[tris[subset]].astype(float)
    links = defaultdict(list)
    for i, j, s in candidates(tri):
        links[i].append((j, s))
    if not links:
        return original
    remove = np.zeros(len(tris), bool)
    parents = []
    weights = []
    extra = []
    materials = []
    for i, stencils in links.items():
        t = subset[i]
        polys = [np.eye(3)]
        for j, hp in sorted(stencils, key=lambda x: x[0], reverse=True):
            if not polys:
                break
            polys = [p for poly in polys for p in subtract(poly, hp)]
        remove[t] = True
        # Triangulate only the uncovered pieces.
        ids = tris[t]
        vertices = {tuple(np.eye(3)[k]): int(ids[k]) for k in range(3)}

        def index(v):
            token = tuple(v.round(10))
            if token not in vertices:
                vertices[token] = len(pos) + len(parents)
                parents.append(ids)
                weights.append(v)
            return vertices[token]

        area = 0.0
        for poly in polys:
            for k in range(2, len(poly)):
                w = poly[[0, k - 1, k]]
                fraction = np.linalg.det(w)
                assert fraction > -1.0e-7, fraction
                if fraction < 1.0e-11:
                    continue
                area += fraction
                extra.append([index(v) for v in w])
                materials.append(which[t])
        assert area <= 1.0000001
    if not extra:
        return tris[~remove], which[~remove], pos, normal, color, uv
    if parents:
        parents = np.array(parents)
        weights = np.array(weights)

        def extended(array, kind=""):
            if array is None:
                return None
            fresh = np.einsum("ik,ikj->ij", weights, array[parents])
            if kind == "normal":
                divisor = np.linalg.norm(fresh, axis=1, keepdims=True)
                if np.any(divisor < 1e-7):
                    # Opposed smoothed normals on a flat cap.
                    mask = divisor[:, 0] < 1e-7
                    fresh[mask] = array[parents[mask, 0]]
                    divisor[mask] = 1.0
                fresh /= divisor
            if kind == "color":
                fresh = np.rint(np.clip(fresh, 0, 65535))
            return np.concatenate([array, fresh.astype(array.dtype)])

        pos = extended(pos)
        normal = extended(normal, "normal")
        color = extended(color, "color")
        uv = extended(uv)
    extra = np.array(extra, dtype=tris.dtype)
    xyz = pos[extra].astype(float)
    norm = np.cross(xyz[:, 1] - xyz[:, 0], xyz[:, 2] - xyz[:, 0])
    valid = np.linalg.norm(norm, axis=1) > 1e-11
    return (
        np.concatenate([tris[~remove], extra[valid]]),
        np.concatenate([which[~remove], np.array(materials, dtype=which.dtype)[valid]]),
        pos,
        normal,
        color,
        uv,
    )
