"""Final paint pass. Trace short visibility rays in each rigid local frame.
Using the shell's own frame avoids painting an immovable shadow of a tire
onto a body panel or leaving a dark footprint after moving a cargo item.
"""

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import pi, cos, sin, sqrt


def directions(n):
    for i in range(n):
        a = i * pi * (3 - sqrt(5))
        z = (i + 0.5) * 2 / n - 1
        yield (cos(a) * sqrt(1 - z * z), sin(a) * sqrt(1 - z * z), z)


DIRS = list(directions(28))
HEMI = [Vector(v) for v in DIRS]
D = np.array(DIRS, dtype=np.float32)


def paint(m, positions, normals, rgba, keys, material_indices):
    """Cosine-weighted cavity and occlusion tint, subtle lower-edge warmth."""
    size = np.ptp(positions, axis=0)
    extent = float(size.max())
    if extent <= 0:
        raise ValueError("zero extent")
    z = (positions[:, 2] - positions[:, 2].min()) / max(0.000001, size[2])
    rgba[:, :3] *= (0.925 + 0.075 * z)[:, None]
    rgba[:, 0] *= 1.009
    rgba[:, 2] *= 0.975 + 0.025 * z
    # Transparent surfaces do not cast baked shadows.
    opaque = [
        p.vertices[:]
        for p, j in zip(m.polygons, material_indices)
        if keys[j] not in "GWT"
    ]
    if not opaque:
        return
    tree = BVHTree.FromPolygons(positions.tolist(), opaque)
    length = min(0.58, max(0.012, extent * 0.135))
    offset = min(length * 0.006, extent * 0.00014)
    weights = np.maximum(0, normals @ D.T)
    occluded = np.zeros(len(positions), np.float32)
    cast = tree.ray_cast
    for i, (p, n) in enumerate(zip(positions.tolist(), normals.tolist())):
        origin = Vector(p) + Vector(n) * offset
        score = 0
        for j, dot in enumerate(weights[i].tolist()):
            if dot < 0.18:
                continue
            dist = cast(origin, HEMI[j], length)[3]
            if dist is not None:
                score += dot * (1 - dist / length) ** 2
        occluded[i] = score
    ratio = occluded / np.maximum(0.01, weights.sum(axis=1))
    rgba[:, :3] *= 1 - ratio[:, None] * np.array([0.235, 0.257, 0.251])
    rgba[:, :3] = np.clip(rgba[:, :3], 0, 1)
