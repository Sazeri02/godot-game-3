"""Convex fractures, stratification and sparse collision hulls for natural stone.

The cutting planes are in a unit rock. Positive distances point outwards.
Veins split the surface itself. They never rely on coplanar painted strips.
"""

from growth import *
from sward import bunch
from hedgerow import interval
import itertools


def collision(points):
    group = source.model.info.setdefault("solids", [])
    unique = list(dict.fromkeys(tuple(world_point(v)) for v in points))
    assert len(unique) >= 4
    group.append([list(p) for p in unique])


def chop(face, n, d):
    result = []
    for i, a in enumerate(face):
        b = face[(i + 1) % len(face)]
        f = n.dot(a) - d
        g = n.dot(b) - d
        if f <= 1e-6:
            result.append(a)
        if min(f, g) < -1e-6 and max(f, g) > 1e-6:
            result.append(a.lerp(b, f / (f - g)))
    return result


def intersection(planes):
    """Ordered boundaries of the intersection of outward facing half spaces."""
    pp = [(V(n), d) for n, d in planes]
    faces = []
    for j, (n, d) in enumerate(pp):
        mid = n * (d / n.length_squared)
        cross = V(Z) if abs(n.normalized().z) < 0.873 else V(X)
        u = n.cross(cross).normalized() * 6
        v = n.normalized().cross(u)
        poly = [mid - u - v, mid + u - v, mid + u + v, mid - u + v]
        for k, (test, r) in enumerate(pp):
            if k == j:
                continue
            poly = chop(poly, test, r)
            if len(poly) < 3:
                break
        if len(poly) >= 3:
            faces.append((n.normalized(), poly))
    return faces


def fracture(
    n=8,
    rough=0.171,
    cap=0.259,
    heel=0.169,
    shift=0.092,
    apex=(0, 0),
    base=(0, 0),
    lean=(0, 0),
    hollow=(),
    phase=None,
):
    s = spread(0, T) if phase is None else phase
    planes = [((-apex[0], -apex[1], 1), 1), ((base[0], base[1], -1), 1)]
    for j in range(n):
        a = s + (j + spread(-0.13, 0.13)) * T / n
        b = spread(-shift, shift) - cos(a) * lean[0] - sin(a) * lean[1]
        x = cos(a)
        y = sin(a)
        r = spread(1 - rough, 1 + rough) * cos(P / n)
        planes.append(((x, y, b), r))
        for height, sign in ((heel, -1), (cap, 1)):
            if height <= 0.0001:
                continue
            slope = spread(0.636, 1.197)
            f = height * spread(0.646, 1.337)
            planes.append(((x, y, b + sign * slope), r + slope * (1 - f)))
    return planes + list(hollow)


def hew(p, half, c, planes, rot=None, veins=(), solid=True, polish=0.15, shade=None):
    """Build one stone. Planes and bands are defined before non-uniform scale."""
    edges = intersection(planes)
    assert edges
    verts = []
    faces = []
    tints = []
    normals = []
    pieces = []
    for n, loop in edges:
        ready = [(loop, c)]
        for axis, value, width, shade0 in veins:
            axis = V(axis)
            nxt = []
            for polygon, ink0 in ready:
                lower = chop(polygon, axis, value - width * 0.5)
                upper = chop(polygon, -axis, -value - width * 0.5)
                band = chop(
                    chop(polygon, -axis, -value + width * 0.5),
                    axis,
                    value + width * 0.5,
                )
                for face, col in [(lower, ink0), (upper, ink0), (band, shade0)]:
                    if len(face) >= 3:
                        nxt.append((face, col))
            ready = nxt
        chroma = spread(0.938, 1.066)
        for poly, swatch in ready:
            if len(poly) < 3:
                continue
            indices = []
            for v in poly:
                indices.append(len(verts))
                verts.append(v)
                normals.append(n.lerp(v.normalized(), polish).normalized())
                tint = swatch if shade is None else shade(v, n, swatch)
                tints.append(tone(tint, chroma * (0.987 + 0.085 * v.z + 0.021 * n.z)))
            faces.append(tuple(indices))
        pieces.extend(loop)
    with at(p, rot, half):
        if solid:
            ids = {}
            for v in pieces:
                ids.setdefault(tuple(round(x, 4) for x in v), v)
            collision(list(ids.values()))
        first = len(source.model.active.v)
        mesh(verts, faces, "Q" + c[-6:], normals)
        local_tint(tints, first)


def crag(
    p, half, c, rot=None, n=8, solid=True, polish=0.21, veins=(), shade=None, **kw
):
    hew(p, half, c, fracture(n, **kw), rot, veins, solid, polish, shade)


def cobble(p, half, c, rot=None, solid=False, n=8, facet_cut=0.73, seam=False):
    """A flattened waterworn stone. Broad level sole and one convex collider."""
    phase = spread(0, T)
    rings = []
    tints = []
    radius = [spread(0.863, 1.062) for _ in range(n)]
    profile = [(-1, 0.51), (-0.773, 0.847), (0.123, 1), (0.798, 0.772), (1, 0.418)]
    if seam:
        profile[2:3] = [(-0.247, 0.987), (-0.136, 1), (0.062, 0.998), (0.182, 0.991)]
    for i, (z, r) in enumerate(profile):
        row0 = []
        for j, (x, y) in enumerate(circle(n)):
            swell = radius[j] * r
            hh = z + (0.057 * x - 0.138 * y) * max(0, 1 - z * z)
            row0.append(
                (
                    signedpow(x, facet_cut) * swell + 0.062 * z,
                    signedpow(y, facet_cut) * swell,
                    hh,
                )
            )
            col = "efe9d4" if seam and i in (3, 4) else c
            tints.append(tone(col, 0.978 + 0.104 * hh + 0.037 * cos(phase + 2.291 * j)))
        rings.append(row0)
    with at(p, rot, half):
        if solid:
            collision(sum(rings, []))
        k = len(source.model.active.v)
        skin(rings, "Q" + c[-6:])
        local_tint(tints + tints[:n] + tints[-n:], k)


def chips(p, half, c, rot=None):
    with at(p, rot, half):
        rings = []
        for r, h in [(0.771, -0.946), (1, 0.047), (0.647, 0.847)]:
            rings.append(
                [
                    rad(T * j / 6, r * spread(0.746, 1.116), h + spread(-0.161, 0.154))
                    for j in range(6)
                ]
            )
        skin(rings, "Q" + c, flat=True)


def gravel():
    edit(
        "Broke small road chips into irregular facets and pressed their undersides into the surface. Followed the shoulder with three scattered pockets of slate, chert and crushed brick. The highest pieces stay below 46 mm."
    )
    interval(2.731)
    for i in range(48):
        m = i % 3
        x = spread(-0.471, 0.481) + (0.933 * m - 0.937)
        y = spread(-0.223, 0.22) + 0.119 * sin(3 * x)
        s = 0.028 + 0.093 * rng().random() ** 2
        h = s * spread(0.161, 0.244)
        c = rng().choice(["857665", "7b6e69", "c7ae81", "c08150", "a39d94", "777477"])
        chips(
            (x, y, h * 0.311),
            (s, s * spread(0.446, 0.877), h),
            vary(c),
            (0, spread(-0.041, 0.04), spread(-1.12, 1.13)),
        )
    note(surface_only=True)


def skipping():
    edit(
        "Smoothed a handful of flat river stones and drew a chalky band around one thumb-sized oval. Piled three broad skipping stones on their level faces and spread the others along the ground."
    )
    cluster = [
        (-0.191, 0.073, 0, 0.371, 0.281, 0.083, "867c79", 0.11),
        (-0.163, 0.069, 0.166, 0.281, 0.233, 0.072, "585865", 1.231),
        (-0.11, 0.072, 0.31, 0.233, 0.168, 0.057, "739297", 0.31),
        (0.396, 0.04, 0, 0.211, 0.179, 0.063, "bd865d", -0.47),
        (0.237, -0.331, 0, 0.257, 0.168, 0.058, "758190", 0.23),
        (-0.321, -0.37, 0, 0.127, 0.121, 0.064, "ada698", 0.6),
    ]
    for i, (x, y, z, r, d, h, c, a) in enumerate(cluster):
        cobble(
            (x, y, z + h),
            (r, d, h),
            c,
            (0, 0, a),
            n=11,
            facet_cut=0.91,
            seam=i in (1, 4),
        )
    note(surface_only=True)


def erratic():
    edit(
        "Fractured a single glacial boulder around a long tilted shoulder. Cut two quartz veins through every exposed face, packed rusty gravel under the overhang and planted clumps of grass on its sheltered side."
    )
    planes = fracture(
        9,
        0.176,
        0.311,
        0.297,
        0.136,
        (-0.218, -0.084),
        (0.04, 0),
        (0.146, 0.069),
        [((0.839, -0.47, 0.6), 0.959), ((-0.493, -1, -0.37), 0.897)],
    )
    veins = [
        ((0.339, -0.276, 1), 0.294, 0.055, "efd8bd"),
        ((0.339, -0.276, 1), 0.409, 0.021, "ceb18e"),
        ((0.713, 0.644, -0.271), -0.621, 0.017, "a6adaa"),
    ]
    hew(
        (0.051, -0.071, 1.614),
        (2.161, 1.732, 1.837),
        "82858b",
        planes,
        (0, -0.063, 0.164),
        veins,
        polish=0.27,
    )
    for i in range(13):
        d = i * 2.396
        pos = rad(d, spread(1.316, 2.103))
        r = spread(0.169, 0.466)
        crag(
            pos + V(Z) * (0.437 * r),
            (r, r * 0.774, r * 0.631),
            "988475",
            (0, 0.126, d),
            n=6,
            solid=False,
            cap=0.366,
        )
        if i % 3:
            bunch(pos + rad(d, 0.286), 0.179, 0.382, "979339", 7)
    # One broad secondary mass sits against the underside of the inclined block.
    crag(
        (-1.435, -0.881, 0.38),
        (1.076, 0.881, 0.697),
        "656872",
        (-0.071, 0.25, 0.56),
        cap=0.412,
    )


def stain(p, n, r, ink):
    """Lichen attached at its centre, with broken margins."""
    with at(p, axes(n), (r, r, r)):
        rows = []
        for h, rad0 in [(-0.096, 0.634), (0.014, 1), (0.093, 0.806), (0.131, 0.335)]:
            rows.append(
                [
                    rad(
                        2 * P * i / 11,
                        rad0 * (1 + 0.133 * sin(i * 1.858) + spread(-0.104, 0.117)),
                        h,
                    )
                    for i in range(11)
                ]
            )
        skin(rows, "U" + ink[-6:])


def lichen():
    edit(
        "Shaped a low, broad boulder with exfoliating plates. Scattered chartreuse lichen in broken colonies across the sunny faces and raised a thicker skirt of moss and strap ferns around the shaded base."
    )
    crag(
        (0, 0, 1.067),
        (2.076, 1.839, 1.534),
        "9b9385",
        (0.046, 0.073, 0),
        10,
        True,
        0.437,
        rough=0.123,
        apex=(-0.357, 0.118),
        cap=0.479,
        heel=0.256,
    )
    pick = probe()
    for j in range(13):
        a = j * 2.399
        start = rad(a, spread(0.323, 2.01), spread(1.069, 2.713)).normalized()
        v = start * 5
        v.z += 1.062
        t = V((0, 0, 1.06))
        hit, n = pick(v, t - v)
        if hit is None:
            continue
        pale = rng().choice(["b3ae61", "8b9a58", "c5b964", "a3b269"])
        for k in range(7):
            d = k * 2.4
            off = axes(n) @ rad(d, 0.156 * sqrt(k))
            p, n0 = pick(hit + off + n * 0.762, -n)
            if p is not None:
                stain(p, n0, spread(0.069, 0.244), vary(pale, 0.183))
    for i in range(3):
        # Additional flat crust at eye level on the face turned toward the lane.
        for j in range(8):
            p0 = rad(
                -1.336 + 0.464 * i + spread(-0.117, 0.102),
                3.34,
                spread(0.657, 1.195) + i * 0.331,
            )
            touch, n = pick(p0, V((0, 0, p0.z)) - p0)
            if touch is not None:
                stain(touch, n, spread(0.066, 0.223), vary("b7b355"))
    for i in range(9):
        p = rad(1.54 + i * 0.369, 1.746, 0.17)
        cloud(p, (0.486, 0.316, 0.317), vary("6c8038"), order=8, facets=4)
        leaves(p + V(Z) * 0.161, rad(i, 1, 0.773), 0.451, 0.116, "7b9d34", 5)


def split_granite():
    edit(
        "Split a pink-grey granite block in two along a common rift. Tilted one half open to expose the unweathered faces and aligned mineral seams across the split. Added a few newly shed shards at its foot."
    )
    block = fracture(
        9, 0.093, 0.244, 0.112, 0.073, (-0.164, 0.083), (0.036, 0.04), (0.087, 0)
    )
    n = V((1, 0.119, 0.164))
    for s in sides:
        cut = block + [(-s * n, -0.044)]

        def fresh(v, normal, c):
            if c == "a59b9e" and normal.dot(n.normalized()) * (-s) > 0.997:
                return "d4b8a6"
            return c

        hew(
            (s * 0.228, 0, 1.34),
            (2.142, 1.592, 1.49),
            "a59b9e",
            cut,
            (-0.012, s * 0.107, s * 0.098),
            [
                ((-0.347, 0.082, 1), 0.216, 0.074, "e8d6c4"),
                ((-0.347, 0.082, 1), 0.087, 0.024, "7b6a69"),
            ],
            polish=0.092,
            shade=fresh,
        )
    for i in range(13):
        p = V((spread(-0.884, 1.346), spread(-2.053, -1.133), 0.018))
        size = spread(0.079, 0.327)
        chips(
            p,
            (size, size * 0.831, size * 0.714),
            vary("c19279"),
            (0.153, 0.066, i * 2.38),
        )


def stacking():
    edit(
        "Balanced five rounded stones on broad, level contact patches. A small rust-red wedge carries a long dark capstone with two pale veins. The stack narrows to a flint at its tip."
    )
    z = -0.178
    for i, (x, y, w, d, h, a, col) in enumerate(
        [
            (-0.143, 0.061, 1.792, 1.416, 0.937, 0.312, "806d61"),
            (0.131, 0.144, 0.867, 0.717, 0.642, -0.123, "a14c36"),
            (0.173, 0.102, 1.902, 0.791, 0.401, 0.418, "60626c"),
            (-0.084, 0.167, 0.756, 0.627, 0.603, 0.712, "b5967d"),
            (-0.109, 0.113, 0.413, 0.391, 0.29, -0.711, "746881"),
        ]
    ):
        veins = (
            [
                ((0.431, 0.021, 1), 0.242, 0.077, "eddbc5"),
                ((0.431, 0.021, 1), 0.427, 0.019, "d9cdbd"),
            ]
            if i == 2
            else []
        )
        crag(
            (x, y, z + h),
            (w, d, h),
            col,
            (0, 0, a),
            10,
            True,
            0.617,
            veins,
            rough=0.119,
            cap=0.382,
            heel=0.437,
            shift=0.178,
        )
        z += 2 * h
    socket("Summit", (-0.109, 0.113, z))
    for j in range(6):
        p = rad(j * 2.361, spread(1.279, 1.686))
        bunch(p, 0.195, 0.317, "b18332", 8)


def landing(p, r):
    key = f"Step_{len(source.model.info.get('steps',[]))+1:02}"
    socket(key, p)
    source.model.info.setdefault("steps", []).append([key, r])


def fordstones():
    edit(
        "Staggered eight flat stepping stones across a seven-metre ford, embedding each in the river bed. Marked a clear landing circle on every slab. Darkened the damp skirt and grew reeds and moss just beyond the walking line."
    )
    socket("Waterline", (0, 0, 0.327))
    xs = [-0.213, -0.056, 0.179, 0.284, 0.039, -0.213, -0.272, -0.068]
    for j, x in enumerate(xs):
        y = (j - 3.5) * 0.908
        z = [0.489, 0.538, 0.589, 0.527, 0.491, 0.549, 0.593, 0.54][j]
        dim = (spread(0.56, 0.717), spread(0.467, 0.552), z * 0.5 + 0.027)
        planes = fracture(10, 0.082, cap=0.119, heel=0.221, shift=0.068)
        hew(
            (x, y, z - dim[2]),
            dim,
            vary("877d77"),
            planes,
            (0, 0, spread(-0.316, 0.227)),
            veins=[(Z, -0.284, 0.671, "554d49")],
            polish=0.24,
        )
        landing((x, y, z), 0.261)
        s = 1 if j % 2 else -1
        for k in range(3):
            p = V((x + s * spread(0.387, 0.517), y + spread(-0.164, 0.179), z - 0.069))
            cloud(p, (0.116, 0.144, 0.096), vary("7b903e"), order=7, facets=3)
        if j in (2, 5, 6):
            bunch((x + s * 0.763, y, 0.0), 0.254, 0.737, "688334", 9)
            cobble((x + s * 0.809, y, 0.12), (0.284, 0.392, 0.271), "75655c", n=7)
    note(waterline=0.327)


def shale():
    edit(
        "Raised a fan of narrow shale beds with broken crowns. Raked the laminations along the long direction of each slab. Smaller flakes collect in the lee of the tall, sharply tilted outcrop."
    )
    for j in range(7):
        x = -1.684 + j * 0.476
        h = spread(1.019, 1.841) - 0.131 * abs(j - 3)
        d = spread(0.811, 1.326)
        twist = spread(-0.103, 0.154)
        # The geological dip is constant across the slates, with a slight fan.
        tilt = 0.356 + 0.041 * j
        c = mix("48495d", "888694", 0.086 * j + 0.211)
        strata = [
            ((1, 0.091, 0.04), v, w, shade)
            for v, w, shade in [
                (-0.551, 0.146, "47455a"),
                (-0.284, 0.04, "aea8a8"),
                (0.542, 0.112, "404052"),
            ]
        ]
        crag(
            (x, h * 0.082, h * 0.712),
            (0.24, d, h),
            c,
            (twist, tilt, 0.141),
            7,
            True,
            0.044,
            strata,
            rough=0.073,
            apex=(0.006, 0.169),
            cap=0.227,
            heel=0.148,
        )
    for j in range(18):
        p = V((spread(-2.179, 2.117), spread(-1.623, -0.733), 0.058))
        chips(
            p,
            (spread(0.143, 0.439), 0.201, 0.106),
            vary("69687b"),
            (0.347, 0.194, spread(-0.53, 0.79)),
        )


def crystal(p, axis, r, h, c, end=None, n=6, solid=False, tip=0.78, opaque=False):
    """Prismatic growth ending in uneven, individually shaded facets."""
    with at(p, axes(axis), (r, r, h)):
        verts = []
        colors = []
        faces = []
        for i, (z, w) in enumerate(
            [(0.0, 0.723), (0.269, 1), (0.591, 0.955), (tip, 0.913), (0.961, 0.219)]
        ):
            for j in range(n):
                d = T * j / n + 0.077
                pos = rad(d, w, z + (0.052 * sin(2 * d + 0.58) if i == 3 else 0))
                if i == 4:
                    pos += V((0.122, 0.083, 0.0))
                verts.append(pos)
                shade = mix(c, end or "e2ffff", [0.0, 0.143, 0.471, 0.612, 0.976][i])
                colors.append(
                    tone(shade, 0.91 + 0.087 * sin(j * 1.216) + 0.081 * cos(j * 0.832))
                )
                if i:
                    f = i * n + j
                    g = i * n + (j + 1) % n
                    faces.append((f - n, g - n, g, f))
        faces += [tuple(range(n - 1, -1, -1)), tuple(range(4 * n, 5 * n))]
        first = len(source.model.active.v)
        facet(verts, faces, ("Q" if opaque else "J") + c[-6:])
        local_tint(
            [
                tone(colors[j], 1 + 0.114 * cos((k % n) * 2.43))
                for k, f in enumerate(faces)
                for j in f
            ],
            first,
        )
        if solid:
            collision(verts)


def quartz():
    edit(
        "Grew a tilted cluster from a split host rock. The large six-sided quartz points change from deep teal to milky tips, with smaller crystals crowding the cracks. Flecks of host rock break up the base."
    )
    crag(
        (0, 0.143, 0.263),
        (1.572, 1.279, 0.531),
        "696979",
        (0.167, -0.171, 0.059),
        9,
        veins=[((1, 0.94, 0.37), -0.081, 0.183, "788f91")],
    )
    bed = probe()
    for j, (x, y, dx, dy, r, h) in enumerate(
        [
            (-0.041, 0.143, 0.172, 0.043, 0.378, 2.447),
            (-0.556, -0.116, -0.33, -0.083, 0.284, 1.746),
            (0.661, 0.153, 0.486, 0.061, 0.257, 1.64),
            (-0.349, 0.596, -0.291, 0.513, 0.269, 1.392),
            (0.338, -0.43, 0.159, -0.349, 0.316, 1.348),
        ]
    ):
        crystal((x, y, 0.427), (dx, dy, 1), r, h, "14647b", "e5f9ee", 6, True)
    for j in range(27):
        a = 2.399 * j
        v = rad(a, spread(0.456, 1.061), 2)
        p, _ = bed(v, (0, 0, -1))
        q = rad(a, spread(0.233, 0.951), 1)
        p = p - q * 0.197 if p is not None else rad(a, 0.762, 0.321)
        crystal(
            p, q, spread(0.079, 0.167), spread(0.418, 0.912), vary("25849c"), "bcf0ea"
        )
    for i in range(15):
        p = rad(i * 2.397, spread(1.131, 1.517), 0.076)
        chips(p, (0.244, 0.234, 0.192), vary("897977"), (0, 0.184, i * 0.543))


def amethyst():
    edit(
        "Hollowed a broken geode and wrapped its real return edge in nested bands of agate. Short violet crystals grow towards the centre from the inner wall. Kept the dark stone back and lower shell intact."
    )
    # From the rear of the nodule, over the lip and down into the cavity.
    rows = [
        (0.42, 0.971),
        (0.785, 0.616),
        (0.962, 0.153),
        (1, -0.337),
        (0.911, -0.824),
        (0.823, -0.856),
        (0.776, -0.881),
        (0.727, -0.872),
        (0.673, -0.856),
        (0.628, -0.817),
        (0.641, -0.573),
        (0.589, -0.217),
        (0.483, 0.206),
        (0.323, 0.476),
        (0.097, 0.613),
    ]
    n = 23
    wav = [spread(0.937, 1.068) for i in range(n)]
    depth = [spread(-0.107, 0.057) for i in range(n)]
    rings = []
    colors = []
    swatches = [
        "463e4c",
        "4e454d",
        "695957",
        "694f4c",
        "806053",
        "b18371",
        "e5aa81",
        "fff1c5",
        "d7b5cc",
        "7d4874",
        "4e245b",
        "3a234e",
        "573374",
        "6d5696",
        "432549",
    ]
    for k, (r, y) in enumerate(rows):
        loop = []
        for j in range(n):
            d = T * j / n
            x = r * (1 + 0.213 * sin(d + 0.34)) * cos(d) * wav[j]
            z = sin(d) * r * wav[j]
            y1 = y + depth[j] * r + 0.063 * cos(d * 2)
            loop.append(V((x * 1.611, y1, max(-0.131, z * 1.557 + 1.391))))
            colors.append(vary(swatches[k], 0.082))
        rings.append(loop)
    start = len(source.model.active.v)
    skin(rings, "Q5d4c51")
    local_tint(colors + colors[:n] + colors[-n:], start)
    collision(rings[0] + rings[1] + rings[13])
    for i in range(8):
        collision(
            [
                rings[k][j % n]
                for j in range(i * 3, min(n, i * 3 + 3) + 1)
                for k in (1, 2, 3, 4, 9, 11, 12)
            ]
        )
    inner = probe()
    for j in range(62):
        t = j / 61
        a = j * 2.399
        pt = V((cos(a) * 1.182 * sqrt(t), -1.8, 1.434 + sin(a) * 1.092 * sqrt(t)))
        hit, n0 = inner(pt, Y)
        if hit is None:
            continue
        inward = V((0.086, -1.439, 1.39)) - hit
        axial = (inward.normalized() * 0.622 + n0 * 0.378).normalized()
        h = spread(0.212, 0.443) + 0.284 * t
        crystal(
            hit - axial * h * 0.284,
            axial,
            spread(0.097, 0.211),
            h,
            vary("462278", 0.194),
            rng().choice(["ecbafd", "cd86ec", "e1a4ff", "c883ff"]),
            6,
        )
    for i in range(11):
        p = V((spread(-0.967, 1.11), spread(-0.824, -0.716), 0.073))
        chips(p, (0.273, 0.246, 0.161), vary("766168"), (0, 0.153, i * 2.34))


def flute(p, r, h, col, base=-0.31, tilt=(0, 0), solid=True):
    """Weathered six-sided column with a broken shoulder and iron stained top."""
    planes = fracture(
        6, rough=0.036, cap=0.114, heel=0.061, shift=0.013, apex=tilt, phase=0.0
    )
    # Hexagonal joint faces remain aligned to their neighbours.
    for i in range(2, len(planes)):
        norm, off = planes[i]
        a = ((i - 2) // 3) * P / 3
        planes[i] = ((cos(a), sin(a), norm[2]), off)
    seams = (
        [
            ((0.037, -0.018, 1), 0.461, 0.031, "4a474d"),
            ((0.037, -0.018, 1), 0.512, 0.019, "7a7268"),
        ]
        if h > 1.126
        else []
    )

    def tint(v, n, col):
        return mix(col, "bfa382", 0.435) if n.z > 0.886 else col

    hew(
        (p[0], p[1], (h + base) / 2),
        (r, r, (h - base) / 2),
        col,
        planes,
        veins=seams,
        polish=0.038,
        shade=tint,
        solid=solid,
    )


def organ_pipes():
    edit(
        "Tessellated a sloping bank of basalt columns with independently broken shoulders and iron-stained top faces. Axial joints separate the pillars. Slender young ferns fill two sheltered pockets at the toe."
    )
    for j in range(-2, 3):
        for k in range(-2, 3):
            x = (k + 0.5 * (j % 2)) * 1.031
            y = j * 0.893
            d = hypot(x, y)
            if d > 2.704:
                continue
            h = (
                0.697
                + 3.251 * exp(-0.338 * ((x + 0.683) ** 2 + (y - 0.47) ** 2))
                + 0.449 * y
                + spread(-0.431, 0.772)
            )
            h = max(0.367, h)
            flute(
                (x, y),
                0.618,
                h,
                vary("555568", 0.174),
                -0.117,
                (spread(-0.119, 0.131), spread(-0.128, 0.077)),
            )
    for j in range(13):
        p = rad(3.183 + j * 0.218, spread(2.361, 2.844), 0.071)
        chips(p, (0.31, 0.247, 0.243), vary("716774"), (0.211, 0, j))
        if j in (4, 9):
            leaves(p, rad(j, 0.182, 0.933), 0.641, 0.087, "8a9d33", 8)


def slate():
    edit(
        "Leant a blue slate monolith across a shallow bed of splinters. Cut the crest on a diagonal and split thin upright blades from the sheltered side. A milky seam crosses both the long face and the broken planes."
    )
    planes = fracture(
        7,
        0.113,
        0.089,
        0.041,
        0.079,
        (0.182, -0.066),
        (0.0, 0.0),
        (0.166, 0.083),
        [((0.416, 0.14, 1), 0.996)],
    )
    cuts = [
        ((0.263, 0.097, 1), 0.259, 0.044, "c0bebe"),
        ((0.269, 0.097, 1), 0.334, 0.018, "d8cab2"),
        ((1, 0.238, -0.114), 0.728, 0.042, "475162"),
    ]
    hew(
        (0, 0.096, 3.731),
        (1.067, 0.846, 4.463),
        "535669",
        planes,
        (0, 0.092, -0.106),
        cuts,
        polish=0.063,
    )
    for i in range(7):
        a = i * T / 7 + 0.111
        pos = rad(a, 0.91, 0.0)
        h = spread(1.363, 3.957)
        crag(
            pos + V(Z) * h * 0.417,
            (0.231, 0.6, 0.634 * h),
            vary("6b7283"),
            (0.088, 0.214, a),
            6,
            True,
            0.036,
            apex=(-0.184, 0.052),
            cap=0.169,
        )
    for j in range(18):
        p = rad(j * 2.4, spread(1.032, 1.558), 0.054)
        chips(p, (0.247, 0.189, 0.123), vary("686676"), (0.0, 0.283, j * 0.423))


def shelfstone(p, half, c, rake=0.03, roll=0.018, angle=0.0, solid=True, extra=()):
    """A continuous sedimentary bed with one or two bands crossing the worn lip."""
    vein = [
        ((0.039, -0.066, 1), 0.144, 0.136, tone(c, 1.157)),
        ((0.031, -0.057, 1), -0.366, 0.044, tone(c, 0.656)),
    ]
    crag(
        p,
        half,
        c,
        (0, 0, angle),
        n=10,
        polish=0.229,
        veins=vein,
        solid=solid,
        rough=0.113,
        cap=0.337,
        heel=0.255,
        apex=(rake, roll),
        hollow=extra,
    )


def mushroom():
    edit(
        "Carved a sheltered waist below a projecting cap of hard sandstone. Carried pale sediment bands round the sloping lip and undercut one side down to a narrow wind-polished stem. Left fallen fragments at the base."
    )
    shelfstone((0, 0, 0.303), (1.697, 1.328, 0.592), "cc6c45")
    for i, (x, z, w, d, h, c) in enumerate(
        [
            (0.18, 1.066, 1.051, 0.864, 0.629, "c56439"),
            (0.123, 1.874, 0.843, 0.743, 0.447, "c65c34"),
            (0.169, 2.176, 0.713, 0.67, 0.411, "ce7249"),
            (-0.119, 2.626, 0.738, 0.831, 0.33, "c9613a"),
            (-0.151, 2.957, 1.173, 1.056, 0.281, "b64f32"),
            (-0.161, 3.235, 1.677, 1.217, 0.281, "dc7641"),
            (-0.071, 3.942, 2.311, 1.663, 0.723, "d47247"),
            (0.216, 4.794, 2.207, 1.718, 0.39, "f19d60"),
        ]
    ):
        shelfstone((x, 0.113 * sin(z), z), (w, d, h), c, -0.157, -0.032, i * 0.082)
    for i in range(11):
        a = 2.396 * i
        s = spread(0.091, 0.393)
        chips(
            rad(a, spread(1.051, 1.673), 0.032),
            (s, s * 0.877, s * 0.46),
            vary("c76441"),
            (0.274, 0.113, a),
        )


def gold_lode():
    edit(
        "Cut two offset quartz lodes through dark porphyry. Hammered warm metallic flakes and angular grains directly into the pale bands instead of resting nuggets on top. The largest cluster catches light at driver height."
    )
    normal = (0.713, -0.056, 1)
    bands = [
        (normal, 0.321, 0.246, "e5c69a"),
        (normal, 0.39, 0.038, "d08219"),
        ((0.718, -0.056, 1), 0.513, 0.031, "edc288"),
        ((-0.435, 0.381, 1), -0.116, 0.059, "f2c168"),
    ]
    crag(
        (0, 0.012, 0.926),
        (1.527, 1.253, 1.206),
        "62535a",
        n=9,
        veins=bands,
        apex=(-0.227, -0.038),
        cap=0.476,
    )
    pick = probe()
    for j in range(58):
        x = spread(-1.277, 1.376)
        face = 1 if j % 4 == 0 else -1
        z = (
            0.926
            + (0.321 - 0.713 * x / 1.527 + 0.052 * face + spread(-0.088, 0.061)) * 1.206
        )
        p, n = pick((x, face * 2.59, z), (0, -face, 0))
        if p is None:
            continue
        size = spread(0.041, 0.124)
        if abs(x - 0.61) < 0.271:
            size *= 1.573
        with at(p, axes(n), size):
            with at(rot=(0.035, 0.263, spread(-0.173, 0.647))):
                ell(O, (1.381, 0.712, 0.652), vary("Mffb51f", 0.082), n=7, m=4, q=0.691)
                if j % 3 == 0:
                    ell(
                        (0.894, 0.534, 0.136),
                        (0.489, 0.577, 0.361),
                        "Mffd34a",
                        n=6,
                        m=3,
                        q=0.71,
                    )
    for i in range(12):
        d = spread(3.291, 4.487) if i < 8 else spread(5.223, 6.881)
        p = rad(d, spread(1.119, 1.637), 0.033)
        w = spread(0.081, 0.293)
        chips(p, (w, w * 0.914, w * 0.631), vary("836661"), (0.116, 0.277, d))


def iron_lode():
    edit(
        "Folded rusty jasper and dark hematite into a banded iron formation. Tilted the seams through a broken corner, tucked metallic blades in the split and scattered a fan of spalled red shards underneath."
    )
    n = (-0.488, 0.27, 1)
    veins = []
    for loc, h, c in [
        (-0.79, 0.094, "9e3e2c"),
        (-0.628, 0.147, "bf6b3e"),
        (-0.342, 0.038, "e2954c"),
        (-0.24, 0.141, "873526"),
        (-0.096, 0.117, "ad552c"),
        (0.216, 0.201, "aa3922"),
        (0.376, 0.062, "db9664"),
        (0.873, 0.144, "a84631"),
    ]:
        veins.append((n, loc, h, c))
    crag(
        (-0.093, 0.08, 0.873),
        (1.489, 1.084, 1.246),
        "41444d",
        (0, -0.097, 0.052),
        9,
        True,
        0.05,
        veins,
        apex=(0.093, 0.036),
        cap=0.24,
    )
    crag(
        (0.541, -0.838, 0.331),
        (0.864, 0.62, 0.57),
        "70554d",
        (0.267, -0.517, 0.386),
        8,
        True,
        0.082,
        veins[:6],
    )
    project = probe()
    for j in range(27):
        x = spread(-1.366, 0.159) if j < 21 else spread(0.611, 1.219)
        z = 1.423 + 0.511 * x + spread(-0.086, 0.114)
        p, n = project((x, -2, z), Y)
        if p is None:
            continue
        size = spread(0.046, 0.17)
        with at(p, axes(n), size):
            shear = spread(-0.296, 0.196)
            rings = []
            for w, h in [(0.71, -0.711), (1, 0.317), (0.711, 0.917)]:
                rings.append(
                    [
                        V((x * 1.177 * w, y * 0.583 * w, h + z * h))
                        for x, y, z in [
                            (-1, -1, -0.41),
                            (0.74, -0.91, -0.153),
                            (1, 0.213, 0.361),
                            (0.87, 1, 0.328),
                            (-0.65, 0.68, -0.113),
                        ]
                    ]
                )
            with at(rot=(0.123, shear, 0.558)):
                skin(rings, vary("M675454", 0.311), flat=True)
    for j in range(11):
        chips(
            (spread(-1.432, 0.124), spread(-1.453, -0.981), 0.029),
            (0.267, 0.133, 0.092),
            vary("99492c"),
            (0, spread(0.06, 0.478), 0.467),
        )


def peak_marker():
    edit(
        "Stacked a cairn of individually split fieldstones. Kept their resting ledges level and painted a faded two-colour path blaze directly into the middle course. A final upright stone acts as a finial."
    )
    z = -0.093
    sizes = [
        (0.719, 0.574, 0.221, "736762"),
        (0.551, 0.499, 0.214, "a6967a"),
        (0.596, 0.391, 0.194, "807571"),
        (0.377, 0.314, 0.119, "685b5c"),
        (0.294, 0.241, 0.127, "a57755"),
        (0.138, 0.161, 0.245, "777079"),
    ]
    for i, (w, d, h, col) in enumerate(sizes):
        x = 0.053 * sin(i * 1.63)
        if i == 2:
            bands = [(Z, 0.337, 0.454, "fff1cf"), (Z, -0.159, 0.427, "bd382c")]
        else:
            bands = []
        crag(
            (x, 0.029 * cos(i * 3.419), z + h),
            (w, d, h),
            col,
            (0, 0, i * 0.951),
            n=8,
            polish=0.411,
            veins=bands,
            cap=0.313,
            heel=0.237,
            rough=0.094,
            shift=0.066,
        )
        z += 2 * h
    socket("Summit", (x, 0.029 * cos(i * 3.419), z))
    for k in range(5):
        p = rad(k * 2.396, 0.589, 0.042)
        chips(p, (0.176, 0.156, 0.143), vary("8d7965"), (0, 0.136, k))
        if k % 2:
            leaves(p, rad(k, 0.641, 0.834), 0.276, 0.049, "a2ad39", 5)


def mossy():
    edit(
        "Flaked the mossy stone into a flat bench. Lapped cushions of springy moss over two edges, grew a cluster of red waxcaps out of one corner and reserved a clear landing in the centre."
    )
    crag(
        (0, 0, 0.386),
        (2.473, 1.6, 0.606),
        "7b7267",
        n=11,
        rough=0.096,
        cap=0.215,
        heel=0.168,
        veins=[((-0.083, 0.138, 1), 0.297, 0.056, "bea58d")],
    )
    slab = probe()
    landing((0, 0, 0.992), 0.644)
    for j in range(19):
        a = T * j / 19
        if 4.194 < a < 5.221:
            continue
        t = V((1.979 * cos(a), 1.247 * sin(a), 2.416))
        pos, n = slab(t, (0, 0, -1))
        if pos is None:
            continue
        cloud(
            pos - V(Z) * 0.056,
            (0.59, 0.496, 0.234),
            vary("679635", 0.143),
            (0.0, 0.035, a),
            10,
            4,
            crag=0.193,
            hem=0.862,
        )
        f = t.copy()
        f.x *= 1.154
        f.y *= 1.113
        p, n = slab(f, (0, 0, -1))
        if p is not None:
            cloud(
                p - V(Z) * 0.032,
                (0.434, 0.329, 0.266),
                vary("549332"),
                (0.114, 0.077, a),
                8,
                4,
            )
    for k in range(4):
        p = V((-1.382 - 0.147 * k, -0.813 + 0.121 * sin(1.44 * k), 0.904))
        h = spread(0.266, 0.583)
        q = p + V((0.119 * cos(k), 0.067 * sin(k), h))
        stick(p, q, 0.041, "ffe3aa", 0.029, 7)
        with at(q, (0.077, 0.241 * sin(k), k), h * 0.379):
            turned(
                O,
                [
                    (0.213, -0.022),
                    (0.897, -0.17),
                    (1, -0.094),
                    (0.977, 0.187),
                    (0.71, 0.626),
                    (0.286, 0.81),
                ],
                "d84023",
                10,
                shade=lambda a, r, z, i: [
                    "ffda92",
                    "ffc365",
                    "fa671e",
                    "ee4221",
                    "d33f24",
                    "ff6350",
                ][i],
            )
    for j in range(5):
        p = V((1.489 + 0.165 * sin(j), 0.677 + 0.19 * j, 0.92))
        leaves(p, rad(j, 0.681, 0.84), 0.467, 0.089, "9ac341", 6)


def talus():
    edit(
        "Set a shallow wedge of broken rock against a fall line. Lodged larger splinters against the bank and scattered progressively smaller chips towards its toe. Two plants grow between the stable blocks."
    )
    planes = fracture(9, 0.073, 0.089, 0.096, 0.05, apex=(0.039, 0.754))
    hew((0, 0.127, 0.536), (2.294, 1.376, 0.632), "836656", planes)
    base = probe()
    for j in range(53):
        x, y = spread(-2.443, 2.459), spread(-1.773, 1.151)
        t = 0.43 + 0.571 * (y + 1.77) / 2.94
        p, n = base((x, y, 3), (0, 0, -1))
        if p is None:
            p = V((x, y, -0.033))
        size = spread(0.254, 0.819) * t
        c = vary(rng().choice(["8c786c", "737075", "907b71", "939198"]), 0.135)
        rot = (spread(0.166, 0.688), spread(-0.528, 0.349), spread(-0.442, 0.471))
        crag(
            p,
            (size, 0.786 * size, 0.657 * size),
            c,
            rot,
            n=5,
            solid=size > 0.432,
            polish=0.104,
            cap=0.344,
            heel=0.127,
        )
    for j in range(39):
        p = V((spread(-2.333, 2.31), spread(-1.966, -1.129), 0.049))
        chips(p, (0.196, 0.143, 0.122), vary("927669"), (0, 0.137, j))
    for j in range(33):
        x = spread(-1.752, 1.827)
        h = spread(0.082, 0.728)
        p, n = base((x, -3, h), Y)
        if p is None:
            continue
        w = spread(0.137, 0.344)
        chips(
            p,
            (w, w * 0.922, w * 0.642),
            vary("9e8371", 0.21),
            (0.268, 0.156, spread(-0.63, 0.35)),
        )
    for x in (-1.617, 0.287):
        bunch((x, -1.377, 0), 0.271, 0.514, "739138", 13)


def clinker():
    edit(
        "Formed the teardrop skin of a volcanic bomb from fitted plates over a low-emission core. Split and curled the edges as if the crust had cooled first. An irregular broken tip and small scoria fragments mark its impact."
    )
    centre = V((0.11, 0.054, 1.027))
    with at(centre, (0, 0.231, -0.416), (1.457, 1.139, 1.206)):
        ell(O, 0.886, "Eee5415", n=19, m=10)
        directions = []
        for j in range(47):
            z = 1 - 2 * (j + 0.5) / 47
            directions.append(
                rad(j * 2.399 + spread(-0.306, 0.384), sqrt(1 - z * z), z)
            )
        volume = []
        for j, d in enumerate(directions):
            close = sorted(
                [u for u in directions if d != u], key=lambda u: (u - d).length
            )[:15]
            points = []
            for b, c in itertools.combinations(close, 2):
                u = (d - b).cross(d - c).normalized()
                if u.dot(d) < 0:
                    u = -u
                if all(u.dot(d - x) > -1e-5 for x in directions):
                    points.append(u)
            assert 3 <= len(points) <= 10
            x = d.cross(V(Z)).normalized()
            y = d.cross(x)
            points.sort(key=lambda v: atan2(v.dot(y), v.dot(x)))
            rings = []
            inks = []
            size = spread(0.941, 1.104) + max(0, d.x - 0.714) * 0.69
            inset = spread(0.032, 0.163)
            for level, (radius, weight) in enumerate(
                [
                    (0.781, 0.827),
                    (0.932, inset),
                    (0.991, inset + 0.042),
                    (1, 0.264),
                    (1.034, 0.716),
                ]
            ):
                row = []
                for corner in points:
                    u = corner.lerp(d, weight).normalized()
                    point = u * (radius * size if level else 0.721)
                    if level == 4:
                        point *= spread(0.979, 1.034)
                    row.append(point)
                    inks.append(
                        vary(["c33818", "883120", "39303a", "514353", "4d4751"][level])
                    )
                rings.append(row)
            start = len(source.model.active.v)
            skin(rings, "Q57423c")
            local_tint(inks + inks[: len(points)] + inks[-len(points) :], start)
            volume.extend([rings[3][0], rings[4][len(points) // 2]])
        collision(volume)
    for k in range(14):
        d = spread(4.737, 6.718) if k < 9 else spread(1.177, 3.238)
        p = rad(d, spread(0.738, 1.512), 0.016)
        w = spread(0.063, 0.267)
        chips(p, (w, w * 0.81, w * 0.676), vary("493b3e"), (0.142, 0.1, d))


def ammonite(origin, r, angle, tint, turns=2.16):
    # Logarithmic coiling. Bone, deeper septa and the visible aperture share one skin.
    with at(origin, (0, 0, angle), r):
        rings = []
        inks = []
        for j in range(154):
            t = j / 153
            d = (t - 1) * T * turns
            radius = exp(0.191 * d)
            width = 0.493 * radius
            ridge = 0.5 + 0.5 * sin(d * 24 + 0.211)
            row = []
            for u, v in circle(12):
                amp = width * (0.971 + 0.109 * ridge)
                a = d + 0.037 * u * u
                p = rad(a, radius + u * amp, 0.011 - v * amp * 0.656 + 0.023 * radius)
                row.append(p)
                col = mix("b27e51", tint, 0.187 + 0.756 * ridge)
                inks.append(tone(col, 1 - 0.127 * v))
            rings.append(row)
        for y, scale, col in [
            (0.036, 1, "ffdd96"),
            (0.084, 0.827, "dca75f"),
            (0.017, 0.734, "8c5333"),
            (-0.027, 0.646, "70422b"),
        ]:
            rings.append(
                [
                    (1 + u * 0.492 * scale, y, 0.034 - v * 0.331 * scale)
                    for u, v in circle(12)
                ]
            )
            inks += [col] * 12
        k0 = len(source.model.active.v)
        skin(rings, "Qe8bf76")
        local_tint(inks + inks[:12] + inks[-12:], k0)


def fossil():
    edit(
        "Exposed a chambered ammonite and a smaller companion in the broken face of a limestone slab. Wound the shell in a widening spiral with relief ribs and a dark aperture. Split the edges along thin beds of ochre and chalk."
    )
    with at((0, 0, 1.13), (-0.164, 0, -0.066)):
        cuts = [(F, 0.672)]
        veins = [
            ((0.173, 0.118, 1), 0.686, 0.061, "d6b994"),
            ((0.173, 0.118, 1), -0.632, 0.137, "9e7765"),
            ((0.173, 0.118, 1), -0.777, 0.027, "e5c295"),
        ]
        crag(
            O,
            (2.016, 0.887, 1.351),
            "b29471",
            n=9,
            veins=veins,
            apex=(-0.078, 0.113),
            shift=0.079,
            cap=0.224,
            hollow=cuts,
            phase=0.184,
        )
        with at((0, -0.596, 0), axes(F)):
            ammonite((-0.338, 0.089, -0.009), 0.688, -0.856, "ffe1ae")
            ammonite((0.957, 0.306, -0.003), 0.229, 1.146, "ebbb78", 1.69)
            for j in range(6):
                p = V((0.602 + 0.11 * j, 0.913 - 0.043 * j, 0.006))
                with at(p, (0, 0, 2.36), spread(0.046, 0.091)):
                    ell(O, (0.313, 1.461, 0.326), "Qd4b279", n=6, m=4)
    for i in range(8):
        p = V((spread(-1.978, 1.912), spread(-1.026, -0.579), 0.071))
        chips(
            p,
            (0.342, 0.219, 0.174),
            vary("af8f70"),
            (0.217, spread(-0.326, 0.411), 0.939),
        )
