"""Tree and wild plant construction in metres. Each bough can follow its own tangent."""

from forms import *


def spread(a, b):
    return rng().uniform(a, b)


def vary(c, amp=0.075):
    return tone(c, spread(1 - amp, 1 + amp))


def rad(theta, d=1, z=0):
    return V((d * cos(theta), d * sin(theta), z))


def world_point(pt):
    p = source.model.world(pt)
    return [round(v, 5) for v in (p.x, p.z, -p.y)]


def stem_collider(path, r):
    data = source.model.info.setdefault("limbs", [])
    for i in range(1, len(path)):
        data.append(
            [
                world_point(path[i - 1]),
                world_point(path[i]),
                round(
                    (
                        source.model.linear @ V((r[i - 1] * 0.33 + r[i] * 0.67, 0, 0))
                    ).length,
                    4,
                ),
            ]
        )


def flex(root, top, bend, hue=0.08):
    note(
        foliage=dict(
            base=round(root, 4), tip=round(top, 4), sway=round(bend, 4), variation=hue
        )
    )


def rough_bark(path, rs, c="985c40", n=10, fluting=0.128, hard=False):
    """Turn a contour along the grain with a continuous light seam.
    Move the frame between successive crotches by parallel transport."""
    p = list(map(V, path))
    c = "K" + c[-6:]
    assert len(rs) == len(p)
    phase = spread(0, T)
    ridges = [spread(-0.45, 0.45) for _ in range(n)]
    grain = [spread(0.924, 1.079) for _ in range(n)]
    colors, points, norms, uv, faces = [], [], [], [], []
    dist = 0
    repeats = max(1, round(T * max(rs) / 1.53))
    for i, pt in enumerate(p):
        before = (pt - p[i - 1]).normalized() if i else V(O)
        after = (p[i + 1] - pt).normalized() if i < len(p) - 1 else V(O)
        t = (before + after).normalized()
        if i:
            h = prev.rotation_difference(t) @ h
            dist += (pt - p[i - 1]).length
        else:
            h = t.cross(V(X) if abs(t.z) > 0.665 else V(Z)).normalized()
        prev = t
        w = t.cross(h)
        for j in range(n + 1):
            a = phase + T * (j % n) / n + i * 0.055
            ripple = sin(3 * a + i * 0.126) * 0.5 + ridges[j % n] + 0.33 * sin(5 * a)
            nd = h * cos(a) + w * sin(a)
            points.append(pt + nd * rs[i] * (1 + fluting * ripple))
            slope = (rs[max(0, i - 1)] - rs[min(i + 1, len(rs) - 1)]) / (
                p[max(0, i - 1)] - p[min(i + 1, len(p) - 1)]
            ).length
            norms.append((nd + slope * t).normalized())
            tint = grain[j % n] * (1 + fluting * ripple * 0.54)
            colors.append(tone(c, tint))
            uv.append((j * repeats / n, dist / 1.816))
            if i and j:
                k = len(points) - 1
                faces.append((k - n - 2, k - n - 1, k, k - 1))
    for i, sign in ((0, -1), (len(p) - 1, 1)):
        start = len(points)
        for j in range(n):
            k = i * (n + 1) + j
            points.append(points[k])
            normalside = (p[i] - p[1 if not i else i - 1]).normalized()
            norms.append(normalside)
            uv.append((0.5 + 0.47 * cos(T * j / n), 0.5 + 0.47 * sin(T * j / n)))
            colors.append(c)
        faces.append(tuple(range(start, start + n))[::sign])
    obj = source.model.active
    first = len(obj.v)
    mesh(points, faces, c, norms)
    if not hasattr(obj, "mapping"):
        obj.mapping = {}
    obj.mapping[first] = uv
    obj.c[first:] = [pigment(color)[1] for color in colors]


def roots(r, c="985c40", count=6, foot=O, slope=0.13):
    """Buttresses spread where the trunk meets the terrain. Slight buried toe."""
    phase = spread(0, T)
    for i in range(count):
        a = phase + T * (i + spread(-0.23, 0.23)) / count
        length = r * spread(1.84, 2.81)
        f = V(foot)
        p = [
            f + rad(a, 0.47 * r, spread(1.02, 1.9) * r),
            f + rad(a, r, 0.49 * r),
            f + rad(a + spread(-0.23, 0.23), 0.744 * length, 0.124 * r),
            f + rad(a + 0.147, length, -slope * r),
        ]
        rough_bark(p, [r * 0.503, r * 0.49, r * 0.235, r * 0.082], vary(c), 6, 0.073)


def tree_core(path, rs, c="9e5d3f", n=12, count=7, stop=3):
    rough_bark(path, rs, c, n)
    if count:
        roots(rs[1], c, count, path[0])
    if stop:
        stem_collider(path[: stop + 1], rs[: stop + 1])


def axis_at(path, z):
    pp = list(map(V, path))
    for a, b in zip(pp, pp[1:]):
        if z <= b.z:
            return a.lerp(b, (z - a.z) / (b.z - a.z))
    return pp[-1]


def local_tint(inks, first):
    source.model.active.c[first:] = [pigment(v)[1] for v in inks]


def petal(start, end, breadth, c, normal=Z, camber=0.111, keel=0.133, peak=0.57):
    """A folded lanceolate leaf, closed along both edges, visible from below."""
    a, b = V(start), V(end)
    d = b - a
    side = d.cross(V(normal))
    if side.length < 0.0001:
        side = d.cross(V(X))
    if side.length < 0.0001:
        side = d.cross(V(Y))
    side.normalize()
    up = side.cross(d).normalized()
    mid = a.lerp(b, peak) + up * (camber * d.length)
    edge = side * breadth
    sculpt = up * keel * breadth
    v = [a, mid + edge, mid + sculpt, b, mid - edge, mid - 0.47 * sculpt]
    f = [
        (0, 1, 2),
        (2, 1, 3),
        (3, 4, 2),
        (4, 0, 2),
        (0, 5, 1),
        (1, 5, 3),
        (3, 5, 4),
        (4, 5, 0),
    ]
    k = len(source.model.active.v)
    # Long pointed sheaths need stable tip normals where the two sides meet.
    colors = [tone(c, s) for s in (0.8, 1, 1.14, 1.1, 0.935, 0.75)]
    if d.length > 8 * breadth:
        facet(v, f, c)
        local_tint([colors[j] for face in f for j in face], k)
    else:
        mesh(v, f, c)
        local_tint(colors, k)


def cloud(p, shape, c, rot=None, order=11, facets=5, crag=0.142, hem=0.68, peak=0.06):
    """One mass of young shoots. Broken contour, denser shadow at the undercut."""
    phase = spread(0, T)
    n = order
    levels = [
        (-0.942, 0.352),
        (-0.644, 0.829),
        (-0.114, 1),
        (0.427, 0.926),
        (0.82, 0.636),
        (0.981, 0.237),
    ]
    if facets <= 4:
        levels = [
            (-0.915, 0.447),
            (-0.488, 0.936),
            (0.223, 1),
            (0.761, 0.67),
            (0.943, 0.281),
        ]
    if facets <= 3:
        levels = [(-0.883, 0.461), (-0.175, 0.977), (0.517, 0.899), (0.917, 0.362)]
    r = 3 if order <= 10 else 4
    rings = []
    inks = []
    for k, (z, maxr) in enumerate(levels):
        points = []
        for j in range(n):
            a = T * j / n + 0.078 * sin(k * 3.04)
            lobe = cos(phase + r * a + 0.463 * z)
            swell = crag * (
                0.724 * lobe
                + 0.547 * sin(2 * a + 1.333 * k - phase)
                + spread(-0.437, 0.612)
            )
            radius = maxr * (1 + swell)
            x = radius * cos(a) + peak * z
            y = radius * sin(a)
            hh = (
                z
                + crag
                * (sin(phase + 3 * a + 0.414 * k) + spread(-0.374, 0.562))
                * 0.579
                * maxr
            )
            points.append((x, y, hh if hh > 0 else hh * hem))
            f = 0.897 + 0.167 * z + 0.026 * lobe + spread(-0.079, 0.093)
            hue = (
                mix(c, "d7de62", 0.091 * max(0, z + 0.245))
                if c[-6] in "3456789abc"
                else c
            )
            inks.append(tone(hue, f))
        rings.append(points)
    at_v = len(source.model.active.v)
    with at(p, rot, shape):
        skin(rings, "U" + c[-6:])
    local_tint(inks + inks[:n] + inks[-n:], at_v)


def leaves(center, dir, length, width, c, n=4, spread_angle=1.504, cupping=0.077):
    """A spray of folded leaves. Directions sweep about the shoot's bearing."""
    p = V(center)
    yaw = atan2(dir[1], dir[0])
    lift = atan2(dir[2], hypot(dir[0], dir[1]))
    for j in range(n):
        a = yaw + spread_angle * (j * 2 / max(n - 1, 1) - 1) + spread(-0.134, 0.16)
        b = lift + spread(-0.517, 0.218)
        l = length * spread(0.774, 1.127)
        f = p + rad(a, l * cos(b), l * sin(b))
        petal(
            p,
            f,
            width * spread(0.843, 1.146),
            vary(c, 0.134),
            rad(a + 1.52, spread(-0.43, 0.32), 0.943),
            cupping,
            spread(0.11, 0.36),
        )


def leafy_pad(
    center,
    shape,
    c,
    groups=6,
    rot=None,
    order=12,
    crag=0.154,
    leafsize=0.22,
    offset=0.858,
):
    """Small outlying twigs soften the silhouette without hundreds of detached cards."""
    with at(center, rot):
        cloud(O, shape, c, order=order, crag=crag, hem=0.829)
        w, d, h = shape
        start = spread(0, T)
        for j in range(groups):
            a = start + j * 2.4
            z = spread(-0.428, 0.864)
            f = V((w * cos(a), d * sin(a), 0)) * sqrt(1 - z * z)
            f.z = z * h
            shoot = f * offset
            t = spread(0.817, 1.16)
            if j % 2 == 0:
                cloud(
                    shoot,
                    (0.432 * w * t, 0.337 * d * t, 0.361 * h * t),
                    vary(c),
                    order=7,
                    facets=3,
                )
            else:
                stick(
                    f * 0.57,
                    f * 1.143,
                    0.029 * min(1.17, w),
                    tone(c, 0.791),
                    0.017 * min(1.17, w),
                    5,
                )
                leaves(
                    f * 1.109,
                    rad(a, 1, z + 0.145),
                    leafsize * t * 1.211,
                    leafsize * 0.372,
                    tone(c, 1.186),
                    5,
                    1.17,
                )


def leaf_blade(
    start,
    end,
    w,
    c,
    up=Z,
    camber=0.16,
    fold=0.15,
    n=4,
    roundness=0.811,
    tip=0.009,
    twist=0.0,
    teeth=0.0,
    heel=0.035,
):
    """Curved blade. Closed under the rib and visible without a double-sided material."""
    p, q = map(V, (start, end))
    d = q - p
    side = d.cross(V(up))
    if side.length < 0.0001:
        side = d.cross(V(Y))
    side.normalize()
    normal = side.cross(d).normalized()
    rings = []
    colors = []
    for j in range(n + 1):
        t = j / n
        pt = p.lerp(q, t) + normal * (d.length * camber * 4 * t * (1 - t))
        width = max(heel if j == 0 else tip, sin(P * t) ** roundness)
        if j % 2:
            width *= 1 + teeth
        breadth = w * width
        spun = side * cos(t * twist) + normal * sin(t * twist)
        rim = normal * (fold * breadth)
        # In projection along d, cross(-side, +normal) points along d.
        rings.append(
            [
                pt - spun * breadth,
                pt + rim,
                pt + spun * breadth,
                pt - normal * (0.112 * breadth),
            ]
        )
        colors.extend(tone(c, k * (0.817 + 0.261 * t)) for k in (1, 1.146, 0.93, 0.779))
    k = len(source.model.active.v)
    skin(rings, c)
    local_tint(colors + colors[:4] + colors[-4:], k)


def trumpet(pos, axis, r, h, c, throat, flare=0.214, n=5, neck=0.527, skirt=0.13):
    """Lobed, open bell. A coloured interior return runs deep into the throat."""
    with at(pos, axes(axis), (r, r, h)):
        prof = [
            (0.286, 0.0),
            (neck, 0.39),
            (0.739, 0.772),
            (1, 0.951),
            (0.917, 0.978),
            (0.647, 0.766),
            (0.368, 0.377),
            (0.273, 0.273),
        ]

        def warp(a, rr, z, i):
            f = max(0, z - 0.615) * 2.74
            bulge = 1 + flare * f * (0.729 * cos(a * n) + 0.228 * sin(2 * a))
            return (
                rr * cos(a) * bulge,
                rr * sin(a) * bulge,
                z + f * skirt * (0.593 * cos(n * a) + 0.49 * sin(a)),
            )

        def shade(a, rr, z, i):
            return tone(
                mix(c, throat, [0.596, 0.183, 0.073, 0.022, 0.013, 0.186, 0.723, 1][i]),
                1 + 0.088 * cos(n * a),
            )

        turned(O, prof, c, n * 2, warp, shade)


def shrub_rose(p, d, r, c, levels=3):
    """Fold a sequence of overlapping petals around a darker curled heart."""
    with at(p, axes(d), r):
        ell((0, 0, 0.136), (0.781, 0.724, 0.495), tone(c, 0.711), n=5, m=3)
        for j in range(levels):
            f = 1 - 0.259 * j
            count = 6 - j
            for k in range(count):
                u = T * k / count + j * 1.74
                start = rad(u - 0.361, 0.184 * f, 0.114 * j)
                tip = rad(u + 0.328, 1.115 * f, 0.579 + 0.166 * j)
                petal(
                    start,
                    tip,
                    0.607 * f,
                    vary(mix(c, "ffc4b9", 0.08 + j * 0.074)),
                    rad(u, -1, 0.453),
                    -0.176,
                    0.338,
                    0.628,
                )
        ell((0, 0, 0.677), (0.259, 0.263, 0.259), tone(c, 0.89), n=5, m=3)
