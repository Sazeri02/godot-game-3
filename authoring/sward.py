"""Near and mid-distance ground cover. All blades have a closed reverse."""

from growth import *
from hedgerow import interval
from conifers import spray


def grass_blade(p, a, w, h, lean, c, gust=O, bow=0.146):
    """A triangular fold swept to a tip. Ten triangles, or sixteen on a bent shoot."""
    foot = V(p)
    side = rad(a + 1.57, w)
    middle = foot + rad(a, lean * 0.311, h * (0.554 + bow)) + V(gust) * 0.204
    end = foot + rad(a, lean, h) + V(gust)
    crease = rad(a, -w * 0.437)
    v = [foot + side * 0.476, foot + crease * 0.731, foot - side * 0.476]
    f = [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5), (0, 2, 1)]
    values = [0.531, 0.593, 0.592]
    if V(gust).length > 0.239 or bow > 0.241:
        horizontal = V(gust) + rad(a, lean)
        upper = foot + horizontal * 0.557 + V(Z) * h * (0.808 + bow)
        middle = foot + horizontal * 0.164 + V(Z) * h * (0.468 + bow * 0.638)
        direction = (upper - middle).normalized()
        bent = V(Z).rotation_difference(direction)
        edge = bent @ side
        v += [
            middle + edge * 0.843,
            middle + bent @ crease * 0.713,
            middle - edge * 0.843,
        ]
        bent = V(Z).rotation_difference((end - middle).normalized())
        edge = bent @ side
        v += [
            upper + edge * 0.57,
            upper + bent @ crease * 0.473,
            upper - edge * 0.57,
            end,
        ]
        f += [(3, 4, 7, 6), (4, 5, 8, 7), (5, 3, 6, 8), (6, 7, 9), (7, 8, 9), (8, 6, 9)]
        values.extend((0.87, 0.928, 0.864, 1.06, 1.184, 1.093, 1.269))
    else:
        v += [
            middle + side * 0.767,
            middle + crease * 0.678,
            middle - side * 0.767,
            end,
        ]
        f += [(3, 4, 6), (4, 5, 6), (5, 3, 6)]
        values.extend((0.947, 1.13, 1.065, 1.296))
    first = len(source.model.active.v)
    # The blade faces get explicit normals to keep a sharp highlight along the fold.
    facet(v, f, c)
    palette = [tone(c, q) for q in values]
    local_tint([palette[j] for face in f for j in face], first)


def bunch(p, r, h, c, n, wind=O, tip=0.776, terrain=None):
    for j in range(n):
        a = j * 2.399 + spread(-0.324, 0.311)
        d = r * sqrt((j + 0.439) / n)
        x = V(p) + rad(a, d * 0.614, -0.012)
        if terrain is not None:
            cut, _ = terrain(x + V(Z) * 2, (0, 0, -1))
            if cut is None:
                continue
            x = cut - V(Z) * 0.011
        height = h * spread(0.738, 1.239) * (1 - 0.523 * d / r)
        lean = d * tip * spread(0.527, 1.187)
        grass_blade(
            x,
            a,
            min(height * 0.219, r * spread(0.116, 0.239)),
            height,
            lean,
            vary(c, 0.149),
            wind,
        )


def pasture():
    edit(
        "Lifted the green heart of a grazed pasture tuft above straw-coloured outer blades. The leaves have a sharp folded edge and a darker root. Each leaf uses ten opaque triangles for dense planting."
    )
    bunch(O, 0.329, 0.493, "7fba36", 19)
    bunch((-0.251, 0.112, 0), 0.149, 0.211, "9fb83b", 8)
    bunch((0.257, -0.119, 0), 0.137, 0.222, "a8be44", 7)
    for k in range(4):
        grass_blade(
            rad(k * 1.574, 0.117, -0.004),
            1.574 * k,
            0.031,
            0.076,
            0.292,
            vary("cbab4a"),
        )
    flex(0, 0.543, 0.061, 0.19)


def verge():
    edit(
        "Matched the verge to a three-metre planting interval. Short, dry blades meet the shoulder, taller meadow grass and ripening seedheads stand further back. Tapered both ends to hide seams."
    )
    interval(3)
    for i, x in enumerate(row(9, 0.334)):
        p = V((x + spread(-0.052, 0.061), 0.041 * sin(i * 2.4), 0))
        h = spread(0.257, 0.409)
        bunch(p, 0.228, h, vary("76a32e"), 9, (0.026, -0.017, 0))
        bunch(p - V((0.055, 0.267, 0)), 0.164, h * 0.468, "c6ad48", 6)
        if i % 3:
            continue
        e = p + rad(1.45, 0.211, h + 0.162)
        stick(p - V(Z) * 0.013, e, 0.009, "8d9933", 0.005, 4)
        for j in range(5):
            root = e.lerp(p - V(Z) * 0.013, 0.063 * j)
            petal(root, root + rad(j * 2.4, 0.044, 0.078), 0.014, "ddc463")
    flex(0.0, 0.584, 0.078, 0.159)


def windgrass():
    edit(
        "Swept the taller shoots nearly horizontal and left the stems upright near the soil. Bent the thinner seedheads past the shorter blades and staggered adjoining tussocks for an uneven lee edge."
    )
    for j in range(9):
        p = rad(2.399 * j, sqrt(j) * 0.289, -0.009)
        h = spread(0.54, 0.916)
        bunch(p, 0.311, h, vary("91aa39"), 13, (h * 0.857, 0.15 * h, -0.027), 0.481)
        if j % 2:
            continue
        q = p + V((h * 0.962, 0.137, h * 0.877))
        b = p + V((h * 0.316, 0.073, h * 0.741))
        tube([p, b, q], [0.018, 0.012, 0.006], "81953b", 5)
        for i in range(7):
            t = q.lerp(b, i * 0.069)
            petal(
                t,
                t + V((0.123, 0.047 * (-1) ** i, spread(0.052, 0.093))),
                0.039,
                "d3bf58",
                Z,
                0.071,
                0.319,
            )
    flex(0.0, 1.036, 0.089, 0.168)


def wheat():
    edit(
        "Filled a square planting cell with uneven rows of wheat. Ripe ears lean under their weight, with staggered rows of grains and projecting awns. The lower leaves have already begun to dry."
    )
    interval(1.576)
    note(row_depth=1.516)
    for j, x in enumerate(row(4, 0.386)):
        for i, y in enumerate(row(4, 0.376)):
            p = V((x + spread(-0.097, 0.088), y + spread(-0.087, 0.087), -0.016))
            a = spread(-1.819, 1.827)
            h = spread(0.826, 1.171)
            b = p + rad(a, 0.052, h * 0.717)
            f = p + rad(a, 0.122, h)
            lean = rad(a, 0.287, h + 0.234)
            mid = f + rad(a, 0.058, 0.103)
            tube(
                [p, b, f, mid, p + lean],
                [0.017, 0.013, 0.011, 0.008, 0.004],
                "c88d2d",
                5,
            )
            for k in range(4):
                q = p.lerp(b, k * 0.244)
                d = a + 2.398 * k
                grass_blade(
                    q,
                    d,
                    0.052,
                    spread(0.073, 0.307),
                    spread(0.217, 0.446),
                    vary("d7a438"),
                    bow=0.461,
                )
            color = mix("d7902d", "f5be47", i * 0.204)
            with at(f, axes(p + lean - f)):
                for k in range(12):
                    a = k * 2.396
                    q = V((0, 0, k * 0.02))
                    rad0 = 0.063 - 0.026 * (k / 12) ** 3
                    end = q + rad(a, rad0, 0.113)
                    petal(q, end, 0.037, vary(color), rad(a), 0.079, 0.936)
                    if k % 3:
                        petal(
                            q + rad(a, rad0 * 0.64, 0.059),
                            end + rad(a, 0.025, 0.107),
                            0.008,
                            "fbe481",
                        )
    flex(0.171, 1.637, 0.176, 0.12)


def rushes():
    edit(
        "Set broad marsh leaves beside slim jointed reeds in three loose colonies. Slender, open seed fans lean in one direction above pale lower sheaths. The root marker sits below the waterline."
    )
    socket("Waterline", (0, 0, 0.176))
    for j in range(3):
        pos = rad(j * 2.396, 0.373)
        for i in range(10):
            a = i * 2.398
            p = pos + rad(a, spread(0.123, 0.324), -0.019)
            grass_blade(
                p,
                a,
                spread(0.051, 0.089),
                spread(0.424, 1.31),
                spread(0.114, 0.36),
                vary("648833"),
                (0.083, 0.037, 0),
            )
            if i % 2:
                continue
            q = p + V((0.196, 0.018, spread(1.236, 1.671)))
            b = p.lerp(q, 0.547) - V((0.052, 0.044, 0))
            tube([p, b, q], [0.026, 0.019, 0.011], "8c982e", 5)
            stick(p, p.lerp(b, 0.45), 0.039, "b88b3e", 0.022, 6)
            for k in range(3):
                t = p.lerp(b, 0.438 + 0.237 * k)
                grass_blade(
                    t,
                    a + k * 2.35,
                    0.043,
                    spread(0.188, 0.41),
                    spread(0.349, 0.542),
                    "96b534",
                    bow=0.583,
                )
            for k in range(6):
                d = 2.399 * k
                t = q.lerp(b, 0.044 * k)
                petal(
                    t,
                    t + rad(d, 0.142, 0.236) + V((0.117, 0, 0.0)),
                    0.034,
                    vary("cb933c"),
                    Z,
                    0.143,
                    0.526,
                )
    flex(0.239, 1.832, 0.227)


def cattails():
    edit(
        "Tapered the velvet seed heads and extended the thin stalk above each. One old head bursts into pale fluff. The flat rush leaves twist away from the waterline."
    )
    socket("Waterline", (0, 0, 0.224))
    for j in range(6):
        a = 2.4 * j
        p = rad(a, 0.191 + 0.044 * j, -0.016)
        top = p + rad(a, 0.216, spread(1.642, 2.237))
        lower = top.lerp(p, 0.224)
        stick(p, top, 0.024, "688d42", 0.014, 6)
        stick(top, top + (top - p) * 0.057, 0.014, "a3733c", 0.007, 6)
        with at(lower, axes(top - p)):
            h = (top - lower).length
            turned(
                O,
                [
                    (0.027, -0.012),
                    (0.054, 0.036),
                    (0.063, h * 0.694),
                    (0.057, h - 0.034),
                    (0.038, h),
                ],
                vary("8c4931", 0.16),
                9,
                lambda a, r, z, i: rad(a, r * (1 + 0.05 * sin(3 * a + i)), z),
                lambda a, r, z, i: mix(
                    "64342a", "b97544", 0.116 + 0.65 * z / h + 0.081 * cos(2 * a)
                ),
            )
            if j == 2:
                for k in range(11):
                    d = k * 2.397
                    pos = rad(d, 0.063, h * 0.56 + 0.097 * sin(k * 0.49))
                    cloud(
                        pos,
                        (0.053, 0.051, 0.072),
                        vary("ead5b1"),
                        order=6,
                        facets=3,
                        hem=0.891,
                    )
        for i in range(5):
            d = a + i * 2.421
            end = p + rad(d, spread(0.147, 0.447), spread(0.648, 1.433))
            leaf_blade(
                p,
                end,
                0.051,
                vary("438059", 0.22),
                rad(d, -1, 0.296),
                -0.116,
                0.392,
                n=4,
                twist=0.786,
            )
    flex(0.264, 2.392, 0.182)


def pampas():
    edit(
        "Arched silver grass around a darker core of dry leaves. Tilted feathery plumes to catch the breeze, giving each a tawny spine and cream fringe that opens towards the tip."
    )
    for j in range(34):
        a = j * 2.4
        p = rad(a, spread(0.061, 0.353), -0.015)
        end = p + rad(a, spread(0.324, 0.816), spread(0.216, 0.944))
        leaf_blade(
            p,
            end,
            spread(0.041, 0.081),
            vary("838d32" if j % 3 else "c4a753"),
            camber=0.381,
            n=5,
            fold=0.281,
            twist=0.421,
        )
    for j in range(9):
        a = j * 2.399
        p = rad(a, 0.199, -0.033)
        b = p + rad(a, 0.142, 0.786)
        f = p + rad(a, 0.311, spread(1.167, 1.724))
        e = f + rad(a, 0.243, spread(0.668, 0.961)) + V((0.173, 0.048, 0))
        tube([p, b, f, e], [0.028, 0.021, 0.016, 0.004], "c69849", 5)
        with at(f, axes(e - f), (1, 1, (e - f).length)):
            spray(O, (0.063, 0, 1), 0.091, 0.079, "ead3a4", knee=0.036, n=8, style=1)
            for k in range(25):
                d = k * 2.399
                t = k * 0.032
                point = V((0.012 * t, 0, t))
                tip = point + rad(d, 0.189 * (1 - t * 0.78), spread(0.211, 0.379))
                petal(
                    point,
                    tip,
                    0.043,
                    vary(mix("caaa69", "fff7e1", 0.476 + 0.62 * t)),
                    rad(d),
                    0.083,
                    0.362,
                )
    flex(0, 2.651, 0.252)


def sedge():
    edit(
        "Parted stiff bronze sedge around a low wedge of schist. Ran a pale seam across the exposed stone and set rusty flower heads on triangular stems just above the tussock."
    )
    rings = []
    for z, r in [(-0.035, 0.943), (0.129, 1), (0.269, 0.691), (0.32, 0.489)]:
        rings.append(
            [
                (r * x * 0.521 + 0.11 * z, r * y * 0.391, z + 0.066 * x - 0.051 * y)
                for x, y in circle(8)
            ]
        )
    skin(rings, "Q80746c", flat=True)
    tube(
        [
            (0.411, -0.201, 0.039),
            (0.381, -0.208, 0.204),
            (0.18, -0.191, 0.35),
            (0.039, -0.154, 0.353),
            (-0.204, -0.107, 0.278),
        ],
        0.016,
        "Qd2c09b",
        5,
    )
    for j in range(7):
        a = 2.399 * j
        root = rad(a, 0.517, -0.014)
        h = spread(0.283, 0.553)
        for i in range(11):
            d = i * 2.4
            pos = root + rad(d, 0.102)
            grass_blade(
                pos,
                d,
                0.026,
                h * spread(0.619, 1.127),
                spread(0.116, 0.266),
                vary("b48937" if i % 4 == 2 else "929237", 0.148),
            )
        t = root + rad(a, 0.111, h + 0.112)
        stick(root, t, 0.012, "b18832", 0.007, 4)
        for i in range(4):
            p = t.lerp(root, 0.051 * i)
            petal(p, p + rad(i * 2.4, 0.039, 0.081), 0.023, vary("8e4925"), keel=0.736)
    flex(0.343, 0.728, 0.079)


def swath():
    edit(
        "Laid a loose windrow of fresh hay in a four-metre strip. Rolled the cut stems into clumps following the rake and left wiry ends hanging from the ragged edge. Low shoulders can blend between neighbouring rows."
    )
    socket("RowStart", (0, -2, 0))
    socket("RowEnd", (0, 2, 0))
    note(spacing=4)
    with at(O, SIDE):
        # Y-long wedge: local X maps to Y, local Y to Z and local Z to X.
        row0 = []
        for i in range(17):
            y = -2.037 + 0.254 * i
            h = spread(0.187, 0.317)
            w = spread(0.416, 0.524)
            row0.append(
                [
                    (
                        y,
                        -0.013 + h * sin(P * k / 8) ** 0.76,
                        w * cos(P * k / 8) + 0.063 * sin(i * 0.639),
                    )
                    for k in range(9)
                ]
            )
        # ring normal points along the direction of travel
        skin([list(reversed(k)) for k in row0], "Bce9132")
    surface = probe()
    for i in range(18):
        y = -1.953 + 0.227 * i
        for j in range(16):
            x = spread(-0.52, 0.52)
            yy = y + spread(-0.077, 0.093)
            touch, _ = surface((x, yy, 1), (0, 0, -1))
            z = touch.z if touch is not None else -0.008
            p = V((x, yy, z))
            a = 1.573 + spread(-0.79, 0.59)
            reach = spread(0.289, 0.527)
            q = p + rad(a, reach, spread(-0.161, 0.047))
            if j % 2:
                petal(p, q, 0.027, vary("e4af53", 0.152), Z, 0.207, 0.382)
            else:
                petal(p, q, 0.032, vary("ffe279", 0.091), Z, 0.089, 0.517)
    for i in range(46):
        y = spread(-2, 2)
        x = rng().choice(sides) * spread(0.405, 0.595)
        p = V((x, y, -0.008))
        petal(
            p,
            p + rad(spread(0.677, 2.266), 0.417, 0.061),
            0.039,
            vary("dc9c32"),
            Z,
            0.167,
            0.179,
        )


def ruts():
    edit(
        "Matched the two flattened runs to the Bluebell pickup’s 1.642 metre axle track. Curled old stems forward in the tire marks and retained an unruly green centre strip. New sections join at three-metre intervals."
    )
    socket("RowStart", (0, -1.5, 0))
    socket("RowEnd", (0, 1.5, 0))
    note(spacing=3, wheel_tracks=[-0.821, 0.821])
    for side in sides:
        xc = side * 0.821
        for j in range(24):
            y = -1.464 + j * 0.124
            for k in range(3):
                x = xc + spread(-0.154, 0.154)
                p = V((x, y, -0.009))
                petal(
                    p,
                    p + rad(-1.572 + spread(-0.572, 0.631), 0.241, 0.032),
                    0.059,
                    vary("b6ac4c", 0.176),
                    Z,
                    0.037,
                    0.122,
                )
            for s in sides:
                p = V((xc + s * spread(0.214, 0.308), y, 0))
                grass_blade(
                    p,
                    spread(1, 3),
                    0.041,
                    spread(0.089, 0.256),
                    0.151,
                    vary("a0aa39"),
                    (0.034 * s, -0.066, 0),
                )
        for k, y in enumerate(row(8, 0.371)):
            for x in (0.312, 1.21):
                p = V(
                    (
                        side * x + spread(-0.046, 0.041),
                        y + spread(-0.055, 0.059),
                        -0.012,
                    )
                )
                height = spread(0.241, 0.446)
                bunch(p, 0.189, height, vary("6a9a2d", 0.155), 8, (0.021, -0.041, 0))
    for j, y in enumerate(row(9, 0.333)):
        bunch(
            (0.044 * sin(j * 1.356), y, 0.0),
            0.181,
            spread(0.254, 0.454),
            "929f31",
            6,
            (0, -0.061, 0),
        )
    flex(0.064, 0.483, 0.042)
