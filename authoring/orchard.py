"""Four cultivated trees with a removable hanging fruit at the Harvest marker."""

from growth import *
from contextlib import nullcontext


def pome(kind, r):
    # In the local fruit frame +Z points up toward the stem.
    if kind == "Apple":
        profile = [
            (0.13, -0.813),
            (0.573, -0.935),
            (0.924, -0.465),
            (1, 0.191),
            (0.853, 0.721),
            (0.487, 0.924),
            (0.131, 0.712),
        ]
        c0, c1 = "9f232f", "ff6941"
    elif kind == "Pear":
        profile = [
            (0.143, -1.017),
            (0.65, -0.937),
            (0.986, -0.496),
            (0.954, 0.018),
            (0.618, 0.549),
            (0.459, 1.061),
            (0.271, 1.283),
            (0.085, 1.162),
        ]
        c0, c1 = "9ba23a", "ffe478"
    elif kind == "Lemon":
        profile = [
            (0.103, -1.307),
            (0.257, -1.116),
            (0.602, -0.931),
            (0.924, -0.51),
            (1, 0.145),
            (0.777, 0.796),
            (0.284, 1.068),
            (0.119, 1.211),
        ]
        c0, c1 = "e89c12", "fff35b"
    else:
        profile = [
            (0.175, -0.95),
            (0.579, -0.797),
            (0.875, -0.491),
            (1, 0.042),
            (0.886, 0.463),
            (0.533, 0.811),
            (0.142, 0.93),
        ]
        c0, c1 = "dc5710", "ffb33a"

    def shape(a, w, z, k):
        f = 1 + (0.035 if kind == "Apple" else 0.016) * cos(5 * a)
        return (f * w * cos(a) + 0.11 * z * z * (kind == "Pear"), f * w * sin(a), z)

    def tint(a, w, z, k):
        return mix(
            c0, c1, min(1, max(0.017, 0.411 + 0.254 * z + 0.231 * cos(a - 0.53)))
        )

    with at(scale=r):
        turned(O, profile, c0, 7 if kind == "Lemon" else 9, shape, tint)
        z = profile[-1][1]
        stick((0, 0, z - 0.246), (0.136, 0.041, 1.889), 0.089, "68412a", 0.046, n=5)
        petal((0.049, 0.02, 1.365), (1.071, 0.662, 1.568), 0.395, "648830")
        if kind in ["Orange", "Lemon"]:
            for a in (0, 2.1, 4.2):
                petal((0, 0, z + 0.029), rad(a, 0.317, z - 0.116), 0.107, "498436")
        elif kind == "Apple":
            disk((0, 0, -0.822), 0.134, 0.047, "723029", Z, b=0, n=6)


def fruit(kind, start, d, hero=False):
    p = V(start)
    q = V(d)
    r = spread(0.124, 0.161) if kind == "Apple" else spread(0.118, 0.148)
    if kind == "Pear":
        r *= 0.873
    if hero:
        q.z -= 0.148
    a = spread(0.02, T)
    axis = rad(a, -0.093, 1.811)
    base = q + axis * r
    elbow = p.lerp(base, 0.573) + V((0, 0, 0.081))
    tube([p, elbow, base - V((0, 0, 0.019))], [0.029, 0.021, 0.012], "6f4628", 5)
    if hero:
        note(harvest=dict(node="Ripe", kind=kind, clearance=0.51))
        socket("Harvest", q)
    with part("Ripe", q) if hero else nullcontext():
        with at(q, rot=(0, -0.102, a)):
            pome(kind, r)


def apples():
    edit(
        "Cut the old apple into a low open vase. Crooked scaffolds carry cupped leaves and red fruit with a yellow cheek and a recessed stem. One low apple is a separate pickable piece."
    )
    tree_core(
        [(0, 0, 0), (0.088, 0, 0.348), (0.106, 0.053, 0.918), (-0.112, 0.144, 1.275)],
        [0.46, 0.317, 0.284, 0.228],
        "90523a",
        12,
        6,
        3,
    )
    for j in range(6):
        a = T * j / 6 - 0.723
        t = 1.02 + spread(-0.118, 0.093)
        p = V((0.071, 0.08, t))
        q = rad(a, spread(1.629, 1.996), spread(2.342, 2.849))
        knuckle = rad(a - 0.316, 0.846, 1.436 + spread(-0.153, 0.153))
        branch = rad(a + 0.121, 1.333, q.z - 0.688)
        rough_bark([p, knuckle, branch, q], [0.192, 0.136, 0.096, 0.062], "915138", 7)
        pad = q + V((0, 0, 0.234))
        leafy_pad(
            pad,
            (1.083, 0.893, 0.774),
            vary("568a33", 0.166),
            9,
            (0.13, -0.214, a),
            12,
            leafsize=0.237,
        )
        inner = rad(a + 0.296, 0.967, q.z + spread(0.696, 1.031))
        rough_bark(
            [knuckle, rad(a + 0.022, 0.826, 2.327), inner],
            [0.116, 0.083, 0.051],
            "95593e",
            6,
        )
        leafy_pad(
            inner,
            (0.896, 0.758, 1.111 if j % 2 else 0.757),
            vary("73983d"),
            8,
            (0.028, -0.394, a + 0.2),
            11,
        )
        for side in sides:
            start = q + rad(a + side * 1.14, 0.425, -0.078)
            p = q + rad(
                a + side * 0.471, spread(0.777, 0.948), -0.499 + spread(-0.134, 0.104)
            )
            fruit("Apple", start, p, j == 0 and side < 0)
        if j % 2:
            fruit("Apple", q + rad(a, 0.717), q + rad(a, 1.061, 0.087))
    with at((-0.201, -0.134, 0.774), axes((-0.801, -0.749, 0.446))):
        cyl(O, 0.118, 0.201, "K9b6844", r2=0.087, n=8)
        cyl((0, 0, 0.105), 0.076, 0.017, "c8995d", n=8)
    flex(1.492, 4.937, 0.075)


def pear_spurs():
    edit(
        "Kept a single pear leader over four ascending secondary stems. Made bronze-green leaf clusters, swollen lower cheeks and tapered necks on the hanging fruit. Separated a reachable pear on the south limb."
    )
    trunk = [
        (0, 0, 0),
        (-0.048, 0.038, 0.433),
        (0.081, 0.073, 1.373),
        (0.182, -0.123, 2.633),
        (-0.041, 0.014, 4.066),
        (-0.104, 0.186, 5.281),
    ]
    tree_core(trunk, [0.363, 0.252, 0.212, 0.157, 0.099, 0.037], "89553c", 11, 6, 3)
    c = "547038"
    for j in range(4):
        a = T * j / 4 - 0.947
        start = axis_at(trunk, 1.021 + 0.255 * j)
        stem = rad(a, 1.038, 1.914 + 0.218 * j)
        lower = rad(a + 0.247, 1.465, 2.477 + 0.163 * j)
        upper = rad(a + 0.117, 1.147, 3.874 + 0.183 * j)
        rough_bark(
            [start, stem, lower, upper], [0.157, 0.108, 0.081, 0.042], "83533e", 7
        )
        leafy_pad(
            lower + V((0, 0, 0.143)),
            (0.885, 1.085, 0.909),
            vary(c),
            8,
            (0, 0.159, a),
            12,
        )
        leafy_pad(upper, (0.718, 0.817, 1.176), vary("738c3d"), 8, (0, -0.319, a), 11)
        for s in sides:
            q = lower + rad(a + s * 0.729, 0.898, -0.463 - 0.107 * s)
            fruit("Pear", lower + rad(a + s * 0.982, 0.53), q, j == 0 and s < 0)
        fruit("Pear", upper + rad(a, 0.461), upper + rad(a, 0.962, -0.373))
    for i in range(3):
        h = 2.96 + i * 1.036
        leafy_pad(
            axis_at(trunk, h),
            (1.253 - 0.17 * i, 1.29 - 0.171 * i, 1.163),
            vary(mix(c, "a6bd3c", 0.237 * i)),
            5,
            order=13,
        )
    flex(1.368, 6.14, 0.107)


def lemon_fan():
    edit(
        "Trained the lemon along six old wood arms against a wired trellis. Tied each spur below its fork, tucked white blossom between waxy leaf pairs, and gave the pendant lemons pointed ends. One fruit lifts away at the harvest marker."
    )
    axis = [
        (0, 0, 0),
        (0.06, 0, 0.374),
        (-0.063, 0.094, 1.274),
        (0.058, 0.051, 2.146),
        (-0.087, 0.036, 3.145),
        (0.074, 0.026, 3.937),
    ]
    tree_core(axis, [0.256, 0.169, 0.161, 0.109, 0.074, 0.038], "996548", 10, 4, 4)
    heights = [1.03, 2.085, 3.129]
    for s in sides:
        x = 2.512 * s
        box((x, 0.244, 1.889), (0.135, 0.151, 3.874), board("c48c50"), 0.017)
        box((x, 0.244, 0.164), (0.178, 0.197, 0.456), "M697273", 0.017)
        box((x, 0.244, 3.768), (0.173, 0.182, 0.118), board("9e693f"), 0.014)
        stem_collider([(x, 0.244, 0), (x, 0.244, 3.783)], [0.077, 0.077])
        for y in heights:
            cyl((x, 0.244, y), 0.122, 0.079, "M6b7067", n=8)
            cyl((x, 0.122, y), 0.024, 0.109, steel, Y, n=7)
    for j, h in enumerate(heights):
        stick((-2.512, 0.207, h), (2.512, 0.207, h), 0.013, "M6b7067", n=6)
        for s in sides:
            p = axis_at(axis, h - 0.393)
            end = 2.385 - j * 0.136
            rough_bark(
                [
                    p,
                    (s * 0.363, 0, h - 0.046),
                    (s * 1.23, 0.017, h + 0.077),
                    (s * end, -0.021, h + 0.117),
                ],
                [0.104, 0.084, 0.063, 0.023],
                "905837",
                7,
            )
            for x in [0.504, 1.917]:
                with at((s * x, 0.096, h + 0.052)):
                    ring((0.026, 0, 0), 0.164, 0.033, "bc8a50", X, n=8, k=4)
            for m in range(4):
                x = s * (0.403 + (end - 0.583) * m / 3.0)
                q = V((x, 0, h + 0.034 * m))
                v = q + V((0.146 * s, spread(-0.15, 0.141), spread(0.238, 0.418)))
                stick(q, v, 0.039, "866032", 0.019, n=5)
                leafy_pad(
                    v,
                    (0.468, 0.537, 0.421),
                    vary("357e47", 0.174),
                    3,
                    (0.061, 0.281 * s, 0.077),
                    8,
                    leafsize=0.247,
                )
                d = -1 if m % 3 else 1
                if j != 1 or m != 1:
                    fruit(
                        "Lemon",
                        v - V((0, 0, 0.087)),
                        q + V((s * 0.13, d * 0.419, -0.271)),
                        s == 1 and j == 0 and m == 2,
                    )
                if (j + m) % 2:
                    center = v + V((0, d * 0.476, 0.167))
                    stick(v, center, 0.013, "557f31", n=5)
                    for u in range(5):
                        petal(
                            center,
                            center + rad(u * T / 5, 0.143, 0.036),
                            0.057,
                            "fff4df",
                            Z,
                            0.069,
                            0.484,
                        )
                    ell(center, 0.064, "f3bd4a", n=7, m=3)
    leafy_pad(axis[-1], (0.517, 0.441, 0.543), "4b9b4e", 5, order=9, leafsize=0.193)


def oranges():
    edit(
        "Set the orange tree inside a segmented fired-clay watering rim with a shallow soil well and a rubber drip line. Grew a rounded citrus canopy with dark leaf whorls, clusters of two and three oranges and a removable low fruit."
    )
    axis = [
        (0, 0, 0),
        (-0.051, 0.011, 0.414),
        (0.069, -0.075, 1.172),
        (0.063, 0.069, 1.821),
    ]
    tree_core(axis, [0.293, 0.269, 0.221, 0.146], "946641", 11, 5, 3)
    with at((0, 0, 0.098)):
        cyl(O, 1.389, 0.208, "S825134", n=36)
        for j in range(22):
            with at(rot=(0, 0, j * T / 22)):
                block = [
                    (1.366, -0.188),
                    (1.581, -0.216),
                    (1.581, 0.216),
                    (1.366, 0.188),
                ]
                poly(block, 0.091, 0.296, vary("ca6a42", 0.117))
        ring((0, 0, 0.134), 0.963, 0.024, rubber, n=32, k=6)
        stick((0, -0.973, 0.134), (0, -1.209, 0.134), 0.032, rubber, n=9)
        cyl((0, -1.209, 0.224), 0.064, 0.196, brass, n=8)
        box((0, -1.209, 0.349), (0.189, 0.048, 0.064), teal, 0.014)
    for j in range(7):
        a = j * T / 7 - 0.862
        p = axis_at(axis, 1.068 + spread(0, 0.628))
        outer = rad(a, spread(1.525, 1.754), 2.463 + spread(-0.211, 0.196))
        inner = rad(a - 0.251, 0.993, 3.455 + spread(-0.124, 0.214))
        fork = p.lerp(outer, 0.551) + V((0, 0, 0.16))
        rough_bark([p, fork, outer], [0.173, 0.104, 0.031], "8d6035", 7)
        rough_bark([fork, inner], [0.098, 0.037], "865339", 6)
        leafy_pad(
            outer,
            (1.131, 0.984, 0.976),
            vary("31794d", 0.143),
            7,
            (0, -0.119, a),
            11,
            leafsize=0.252,
        )
        leafy_pad(
            inner,
            (1.014, 0.872, 0.91),
            vary("408a44", 0.122),
            5,
            (0, 0, a),
            11,
            leafsize=0.218,
        )
        for b in [-0.486, 0.331]:
            pos = outer + rad(
                a + b,
                1.105 if j == 0 and b < 0 else 0.851,
                -0.649 if j == 0 and b < 0 else -0.521,
            )
            fruit("Orange", outer + rad(a + b, 0.519, -0.123), pos, j == 0 and b < 0)
        if j % 2:
            fruit("Orange", outer + rad(a, 0.534), outer + rad(a, 1.189, 0.064))
        fruit("Orange", inner + rad(a, 0.574), inner + rad(a + 0.229, 1.162, 0.054))
    leafy_pad((0, 0, 3.854), (1.132, 1.107, 0.929), "568946", 6)
    flex(1.651, 4.807, 0.064)
