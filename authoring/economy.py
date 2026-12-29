"""Trim duplicate or wholly internal triangles from the runtime mesh.

The .blend retains full clean shells for editing. Only volumes from within the
same rigid node participate. Neither glazed nor animated neighbors can hide a
triangle. There is no camera dependence. All three corners must lie strictly
inside a single convex volume for the whole triangle to be discarded.
"""

import numpy as np


def exterior(asset, piece, tris):
    pts = np.asarray(piece.v, dtype=np.float64)
    keep = np.ones(len(tris), dtype=bool)
    # Exact, same-winding faces. Keep the last coat specified by the artist.
    if len(tris) > 1:
        p = pts[tris]
        cross = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        keep &= (cross * cross).sum(1) > 1e-25
        positions = np.ascontiguousarray(pts).view(np.dtype((np.void, 24))).reshape(-1)
        _, labels = np.unique(positions, return_inverse=True)
        oriented = labels.ravel()[tris]
        k = np.argmin(oriented, axis=1)
        key = np.take_along_axis(
            oriented, (k[:, None] + np.arange(3)) % 3, axis=1
        ).astype(np.uint32)
        _, retain = np.unique(
            np.ascontiguousarray(key[::-1]).view(np.dtype((np.void, 12))).ravel(),
            return_index=True,
        )
        duplicate = np.ones(len(tris), bool)
        duplicate[len(keep) - 1 - retain] = False
        keep[duplicate] = False
    volumes = asset.interiors.get(piece.name, ())
    if not volumes or not keep.any():
        return keep
    spans = {entry[0]: entry[1] for entry in piece.shells}
    mid = pts[tris].mean(axis=1)
    by_x = np.argsort(mid[:, 0])
    mid_x = mid[by_x, 0]
    for kind, start, center, to_local, d in volumes:
        if start not in spans:
            continue
        hull = pts[start : spans[start]]
        center = np.asarray(center)
        # A centroid mismatch indicates a displaced fragment or an edited
        # primitive. Never cull on the basis of an obsolete volume.
        if np.max(np.abs(hull.mean(0) - center)) > 0.00003:
            continue
        mat = np.asarray(to_local)
        pmin = hull.min(0)
        pmax = hull.max(0)
        a, b = np.searchsorted(mid_x, [pmin[0], pmax[0]])
        ids = by_x[a:b]
        inside = np.all((mid[ids] > pmin) & (mid[ids] < pmax), axis=1) & keep[ids]
        ids = ids[inside]
        if not len(ids):
            continue
        # A relative plus absolute clearance prevents flat panels losing a
        # face to tiny roundoff in a coincident panel or a transformed frame.
        eps = 0.000008 * max(1, max(d))
        local = (pts[tris[ids]] - center) @ mat.T
        if kind == "box":
            hidden = (np.abs(local) < np.array(d) - eps).all((1, 2))
        elif kind == "cylinder":
            hidden = ((local[:, :, :2] ** 2).sum(2) < (d[0] - eps) ** 2).all(1) & (
                np.abs(local[:, :, 2]) < d[1] - eps
            ).all(1)
        else:
            raise KeyError(kind)
        keep[ids[hidden]] = False
    return keep
