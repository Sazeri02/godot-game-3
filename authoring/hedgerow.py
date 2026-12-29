"""Verge and garden shrubs. Clip lengths are centre-to-centre planting intervals."""

from growth import *
from conifers import spray


def interval(length):
    socket("RowStart", (-length * 0.5, 0, 0))
    socket("RowEnd", (length * 0.5, 0, 0))
    note(spacing=length)


def privet():
    edit(
        "Clipped the hedge in one continuous pass, leaving fresh spring shoots proud of the rounded corners and gnarled brown stems visible below. Aligned the ends to repeat every four metres."
    )
    interval(4)
    for i in range(5):
        x = (i - 2) * 0.823
        pos = V((x, spread(-0.112, 0.091), -0.035))
        rough_bark(
            [pos, pos + rad(0.421, 0.096, 0.268), pos + rad(2.211, 0.093, 0.549)],
            [0.111, 0.078, 0.052],
            "6d4931",
            7,
        )
        for s in sides:
            stick(
                pos + V(Z) * 0.088,
                pos + V((0.28, s * 0.299, 0.511)),
                0.053,
                "715031",
                0.021,
                6,
            )
    sections = [
        (0.233, 3.944, 0.979, 0.272),
        (0.309, 4.041, 1.322, 0.29),
        (0.559, 4.083, 1.533, 0.283),
        (1.213, 4.066, 1.364, 0.238),
        (1.467, 4.043, 1.244, 0.215),
        (1.566, 3.993, 1.064, 0.209),
        (1.609, 3.869, 0.896, 0.175),
    ]
    rings = []
    for k, (z, w, d, r) in enumerate(sections):
        pts = list(rim(w, d, r, 3))
        line = []
        for j, (x, y) in enumerate(pts):
            nx, ny = pts[(j + 1) % len(pts)]
            skip = 14 if abs(nx - x) > 1.15 else 4 if abs(ny - y) > 0.276 else 1
            for i in range(skip):
                u = i / skip
                line.append(
                    (
                        x + (nx - x) * u + spread(-0.027, 0.027),
                        y + (ny - y) * u + spread(-0.039, 0.039),
                        z + spread(-0.031, 0.032),
                    )
                )

        rings.append(line)
    k = len(source.model.active.v)
    skin(rings, "U437337")
    local_tint(
        [
            vary(
                mix("1f4e32", "97bd36", max(0, min(1, (z - 0.22) / 1.467)) ** 1.513),
                0.079,
            )
            for level in rings + [rings[0], rings[-1]]
            for (x, y, z) in level
        ],
        k,
    )
    for s in sides:
        for i in range(23):
            x = spread(-1.853, 1.834)
            z = spread(0.428, 1.518)
            y = 0.719 - 0.153 * max(z - 0.663, 0)
            p = V((x, s * y * 0.79, z))
            c = mix("3f782b", "8dbc3b", z - 0.419)
            cloud(
                p,
                (spread(0.126, 0.291), 0.164, 0.184),
                vary(c),
                order=7,
                facets=3,
                crag=0.171,
            )
            leaves(p, (0, s, spread(0.185, 0.714)), 0.276, 0.078, vary(c), 5)
        for x in row(9, 0.419):
            p = V((x + spread(-0.149, 0.128), s * spread(0.189, 0.429), 1.551))
            leaves(p, (0, s, 0.957), 0.226, 0.082, "b1c942", 5)
    flex(0.877, 1.789, 0.041)


def hawthorn():
    edit(
        "Laid thorn stems diagonally across a rough field bank. Dotted crimson haws along the overhanging wood and left pale new growth on top. Set a five metre laying interval for longer hedgerows."
    )
    interval(5)
    ell((0, 0, 0.126), (2.535, 0.933, 0.412), "S79573b", n=14, m=6, q=0.715)
    cloud(
        (-0.081, 0, 0.324),
        (2.492, 0.898, 0.443),
        "58813b",
        order=17,
        facets=4,
        crag=0.056,
    )
    for i, x in enumerate(row(7, 0.719)):
        height = spread(1.239, 1.778)
        p = V((x, 0.164 * sin(i * 4), 0.217))
        end = V((min(2.261, x + 0.913), spread(-0.421, 0.418), height))
        t = p.lerp(end, 0.686) + V((-0.073, 0.089, -0.234))
        rough_bark(
            [p, p + rad(0.143, 0.167, 0.398), t, end],
            [0.139, 0.081, 0.059, 0.039],
            "60372c",
            7,
        )
        cloud(
            end,
            (0.763, 0.812, spread(0.416, 0.725)),
            vary("7a972a"),
            order=10,
            crag=0.237,
        )
        for s in sides:
            q = V(
                (x + s * 0.106, s * spread(0.699, 0.941), height - spread(0.236, 0.499))
            )
            stick(t, q, 0.071, "644131", 0.029, 6)
            cloud(
                q * 0.796,
                (0.635, 0.427, 0.576),
                vary("526f2e"),
                order=9,
                facets=4,
                crag=0.178,
            )
            a = 1.562 * s
            for j in range(3):
                d = a + (j - 1) * 0.691
                f = q + rad(d, 0.247, spread(-0.137, 0.386))
                stick(q, f, 0.026, "734230", 0.018, 5)
                stick(f, f + rad(d, 0.167, 0.081), 0.023, "d5ae6c", 0.0045, 5)
                leaves(f, rad(d, 0.829, 0.481), 0.209, 0.083, vary("739432"), 4)
                if j == 0:
                    continue
                for side in sides:
                    ell(
                        f + rad(d + side * 0.872, 0.062, -0.056),
                        0.069,
                        vary("ce3021"),
                        n=6,
                        m=4,
                    )
            leaves(
                end + rad(a, 0.526, 0.279),
                rad(a, 0.4, 0.812),
                0.349,
                0.114,
                "b3bb41",
                5,
            )
    for s in sides:
        for i, x in enumerate(row(13, 0.369)):
            n = spread(0.063, 0.214)
            yy = 0.878 * sqrt(1 - 0.69 * (x / 2.41) ** 2) * s
            q = V((x + spread(-0.071, 0.091), yy, n * 0.556))
            ell(
                q,
                (n * 1.439, n * 0.978, n * 0.949),
                vary("S977146", 0.218),
                (0.104, 0.052, spread(-0.519, 0.588)),
                n=6,
                m=4,
                q=0.775,
            )
            leaves(q, rad(i * 1.363, 0.504, 1), n * 1.915, n * 0.229, vary("8b9638"), 6)
    flex(0.711, 2.45, 0.114)


def blueberry():
    edit(
        "Threaded a low mass of leathery leaves with red-brown canes. Nested berries on short stalks below pairs of new leaves and indented the calyx end of each ripe berry with a five-point crown."
    )
    for j in range(7):
        a = j * 2.399
        z = spread(0.582, 0.832) + 0.066 * j
        p = rad(a, 0.138, -0.021)
        end = rad(a, spread(0.719, 1.171) - 0.079 * j, z)
        knee = p.lerp(end, 0.633) - V((0, 0, 0.128))
        tube([p, knee, end], [0.054, 0.031, 0.021], "8c4e32", 6)
        cloud(
            knee + V((0.0, 0.0, 0.084)),
            (0.471, 0.398, 0.531),
            vary("326445"),
            (0, 0.339, a),
            9,
            4,
            0.218,
        )
        cloud(end, (0.416, 0.285, 0.219), vary("4a8841"), (0, -0.446, a), 9, 4, 0.263)
        for i in range(2):
            d = a + (i - 0.5) * 1.234
            q = end + rad(d, 0.397, 0.016 + 0.149 * i)
            tube([end, q + V(Z) * 0.043, q], 0.018, "a5753e", 5)
            leaves(q + V(Z) * 0.039, rad(d, 0.697, 0.652), 0.241, 0.092, "749e3c", 6)
            for k in range(3):
                e = q + rad(d + (k - 1) * 1.343, 0.112, -spread(0.063, 0.168))
                stick(q, e, 0.013, "88653b", 0.009, 5)
                n = rad(d + (k - 1) * 1.133, 0.894, -0.661).normalized()
                with at(e, axes(n), spread(0.074, 0.099)):
                    turned(
                        O,
                        [
                            (0.38, -0.89),
                            (0.889, -0.584),
                            (1, 0.111),
                            (0.83, 0.664),
                            (0.501, 0.813),
                            (0.291, 0.718),
                        ],
                        vary(rng().choice(["43417f", "4d5896", "4d4683", "7b6893"])),
                        8,
                    )
                    star((0, 0, 0.821), 0.393, "28213c", 0.167, 5, 0.639, Z)
    flex(0.221, 1.687, 0.076)


def brambles():
    edit(
        "Bent raspberry canes in long arcs above a collar of new shoots. Folded the three-part leaves over sprays of bumpy ripe fruit and green buds. Small hooked thorns climb the older canes."
    )
    interval(3)
    for j, x in enumerate(row(6, 0.474)):
        d = 1 if j % 2 == 0 else -1
        p = V((x, -d * 0.136, -0.061))
        h = spread(1.156, 1.893)
        ang = 1.74 * d + spread(-0.454, 0.456)
        path = [
            p,
            p + rad(ang, 0.119, h * 0.452),
            p + rad(ang, 0.347, h * 0.889),
            p + rad(ang, 0.667, h),
            p + rad(ang, 0.892, h * 0.857),
        ]
        tube(path, [0.042, 0.034, 0.026, 0.02, 0.014], "935236", 7)
        for i in (1, 2, 3, 4):
            root = path[i]
            a = ang + (-1) ** i * 0.76
            if i != 4:
                stick(
                    root,
                    root + rad(a + 2.961, 0.071, -0.046),
                    0.026,
                    "c48c4e",
                    0.005,
                    5,
                )
            for s in sides:
                t = root + rad(a + s * 1.723, 0.123, 0.025)
                stick(root, t, 0.017, "96803c", 0.011, 5)
                for l in (-1, 0, 1):
                    theta = a + s * 1.396 + l * 0.916
                    e = t + rad(theta, spread(0.254, 0.381), spread(-0.109, 0.127))
                    color = vary("598e37", 0.157)
                    if l == 0 or i == 4:
                        leaf_blade(
                            t,
                            e,
                            0.095,
                            color,
                            camber=0.19,
                            n=5,
                            teeth=0.174,
                            twist=0.285 * l,
                        )
                    else:
                        petal(t, e, 0.095, color, camber=0.189)
        for i in (1, 4):
            p0 = path[i]
            for k in range(2):
                a = ang + (k - 0.5) * 1.947
                q = p0 + rad(a, 0.153, -0.133)
                stick(p0, q, 0.014, "819331", 0.009, 5)
                if k and not j % 3:
                    ell(q, (0.071, 0.071, 0.109), "cbc23f", n=6, m=3)
                    continue
                with at(q, (0.286, 0.212, a), spread(0.077, 0.102)):
                    ell((0, 0, -0.533), (0.877, 0.844, 1.077), "a62938", n=6, m=3)
                    for n in range(7):
                        u = n * 2.399
                        offset = (n - 3) * 0.278
                        b = rad(
                            u, 0.598 * (1 - offset * offset) ** 0.56, offset - 0.546
                        )
                        ell(b, 0.557, vary("e82c44", 0.163), n=5, m=3)
                    for k in range(4):
                        petal(O, rad(T * k / 4, 0.981, -0.043), 0.344, "95a232")
        for k in range(3):
            f = p + rad(ang + k * 2.011, 0.243, 0.414)
            stick(p, f, 0.026, "70832c", 0.017, 5)
            leaves(f, rad(ang + k * 2.011, 1, 0.527), 0.277, 0.122, "699935", 4)
    flex(0, 1.938, 0.147)


def alpine_juniper():
    edit(
        "Made a broad, prostrate juniper. Wound a strip of sun-bleached wood through the dark creeping runners and slipped blue cones into the forks between the sprays of short needles."
    )
    for i in range(8):
        a = 2.399 * i
        r = 1.562 - 0.074 * i
        q = rad(a, r, 0.239 + 0.084 * i)
        p = rad(a, 0.178, -0.044)
        b = q * 0.621 - V(Z) * 0.126
        c = q * 0.823 + rad(a + 0.641, 0.009, 0.171)
        rough_bark([p, b, c, q], [0.109, 0.083, 0.071, 0.046], "775341", 7)
        tube(
            [p, b + V(Z) * 0.067, c + V(Z) * 0.035, q],
            [0.047, 0.032, 0.027, 0.016],
            "d0966b",
            5,
        )
        for s in sides:
            tip = b + rad(a + s * 0.842, 0.793, spread(0.131, 0.428))
            spray(b * 0.713, tip, 0.289, 0.191, "215c4e", knee=0.14, style=4)
            leaves(tip.lerp(b, 0.132), rad(a, 0.693, 0.38), 0.164, 0.039, "72944f", 5)
        for k in range(4):
            d = a + (k - 1.5) * 0.884
            f = c.lerp(q, 0.19 * (k % 3))
            end = f + rad(d, spread(0.377, 0.921), spread(0.217, 0.673))
            spray(f, end, 0.273, 0.211, vary("26705d", 0.173), 0.097, 6, 0.696, 2)
            for s in (sides if k % 2 else [1]):
                h = end.lerp(f, 0.406)
                spray(
                    h,
                    h + rad(d + 0.663 * s, 0.284, 0.279),
                    0.123,
                    0.101,
                    vary("4d8b62"),
                    0.057,
                    5,
                    0.746,
                    2,
                )
            if k == 1 or k == 3:
                for u in range(3):
                    pos = end.lerp(f, 0.423) + rad(d - 0.991 + u * 2.17, 0.135, 0.147)
                    stick(h, pos, 0.017, "546c47", n=5)
                    ell(pos, 0.093, vary("354671"), n=6, m=3)
    flex(0.424, 1.887, 0.049)


def lavender():
    edit(
        "Massed narrow, silver leaves against the ground. Raised violet spikes of different ages on single bowed stems, with a pair of papery bracts at each tip. Set a three metre row spacing."
    )
    interval(3)
    for j, x in enumerate(row(5, 0.603)):
        origin = V((x, 0.096 * sin(j * 2.85), -0.023))
        cloud(
            origin + V(Z) * 0.136,
            (0.235, 0.224, 0.219),
            vary("527649"),
            order=8,
            facets=3,
        )
        for i in range(34):
            a = i * 2.399 + j
            e = origin + rad(a, spread(0.19, 0.549), spread(0.112, 0.656))
            petal(
                origin,
                e,
                0.061,
                vary("74945c", 0.169),
                rad(a, -0.791, 0.591),
                0.13,
                0.219,
            )
        for i in range(7):
            a = i * 2.397 + j
            p = origin + rad(a, 0.155, 0.146)
            h = spread(0.648, 1.063) - i * 0.022
            stem = origin + rad(a, spread(0.159, 0.476), h)
            b = p.lerp(stem, 0.439) + rad(a, 0.048, -0.052)
            tube([p, b, stem], [0.021, 0.016, 0.012], "68964e", 5)
            leaves(b, rad(a, 0.527, 0.83), 0.217, 0.038, "89a85f", 3, 0.73)
            up = (stem - b).normalized()
            with at(stem, axes(up), spread(0.873, 1.161)):
                purple0 = rng().choice(["624287", "784797", "7250a6", "6a50a1"])
                prof = [
                    (0.022, -0.036),
                    (0.063, 0.018),
                    (0.057, 0.094),
                    (0.067, 0.132),
                    (0.052, 0.206),
                    (0.021, 0.238),
                ]
                turned(
                    O,
                    prof,
                    purple0,
                    6,
                    lambda d, r, z, k: rad(
                        d + z * 1.612,
                        r * (1 + 0.14 * cos(d * 3 + k)),
                        z + 0.011 * sin(2 * d + k),
                    ),
                    lambda d, r, z, k: mix(purple0, "d59aec", max(0, z * 2.74)),
                )
                for k in range(5):
                    d = k * 2.371
                    f = V((0, 0, 0.036 * k))
                    petal(
                        f,
                        f + rad(d, 0.101, 0.068),
                        0.039,
                        vary("a18ad6"),
                        rad(d, 1, -0.17),
                        0.062,
                    )
                for s in sides:
                    petal(
                        (0, 0, 0.197),
                        (0.032 * s, 0.017 * s, 0.347 - 0.027 * s),
                        0.032,
                        "c699e8",
                        X,
                        0.083,
                    )
    flex(0.103, 1.312, 0.121)


def rhodo():
    edit(
        "Pushed pink flower trusses through a low, dark bank of waxy leaves. Each bloom opens into a fluted trumpet with a deep berry throat and protruding yellow anther."
    )
    for j in range(7):
        a = 2.403 * j
        p = rad(a, 0.731 - 0.066 * j, 0.689 + 0.138 * j)
        root = rad(a, 0.193, -0.019)
        stick(root, p, 0.068, "745336", 0.039, 6)
        cloud(
            p * 0.839, (0.551, 0.531, 0.538), vary("255e3f"), (0, 0.16, a), 11, 5, 0.182
        )
        for side in sides:
            d = a + side * 0.642
            leaves(
                p * 0.811 + rad(d, 0.391, -0.14),
                rad(d, 0.81, -0.324),
                0.32,
                0.124,
                "54893a",
                6,
            )
        for k in range(3):
            d = a + (k - 1) * 1.379
            f = p + rad(d, 0.521, spread(0.074, 0.31))
            stick(p, f, 0.036, "638340", 0.021, 5)
            for i in range(6):
                angle = d + i * 1.047
                v = f + rad(angle, spread(0.264, 0.422), spread(-0.193, 0.082))
                color = vary("3d813f", 0.161)
                if i % 2:
                    leaf_blade(f, v, 0.108, color, twist=0.19, roundness=0.682, n=3)
                else:
                    petal(f, v, 0.118, color)
            if k and not (k == 2 and j in (2, 5)):
                continue
            for i in range(5):
                e = rad(a + i * 2.399, 1 - 0.167 * i, 0.479 + 0.145 * i)
                u = f + e * 0.107
                stick(f, u, 0.027, "8f9b48", 0.022, 5)
                trumpet(u, e, 0.137, 0.224, vary("fa7099", 0.127), "a5204e", 0.291)
                stick(u, u + e.normalized() * 0.237, 0.011, "ffd2ab", 0.008, 5)
                ell(u + e.normalized() * 0.241, 0.024, "f7bf4a", n=5, m=3)
    flex(0.557, 2.112, 0.118)


def broom():
    edit(
        "Fanned out wiry green rods, with small trifoliate leaves low down and paired yellow pea blossoms along the upper reaches. Left a few brown pods below the new flowers."
    )
    for j in range(14):
        a = j * 2.4
        p = rad(a, 0.108, -0.021)
        f = rad(a, spread(0.429, 1.019), spread(0.928, 1.816))
        t = f * 0.472 + rad(a, -0.142)
        b = t.lerp(f, 0.528) + rad(a, 0.059)
        tube([p, t, b, f], [0.032, 0.023, 0.018, 0.007], "7b8731", 6)
        u = t + rad(a + 1.198, 0.486, 0.428)
        stick(t, u, 0.017, "788133", 0.012, 5)
        for i in range(4):
            d = a + i * 2.26
            leaves(
                t.lerp(u, i * 0.331), rad(d, 1, 0.453), 0.181, 0.043, "91a23c", 3, 0.883
            )
        for k in range(7):
            pos = t.lerp(b, k * 0.291) if k < 4 else b.lerp(f, (k - 3) * 0.319)
            d = a + k * 2.398
            if k == 0 and j % 2:
                leaf_blade(
                    pos,
                    pos + rad(d, 0.117, -0.229),
                    0.042,
                    "70452b",
                    rad(d, 0.758, 0.147),
                    twist=0.434,
                )
                continue
            with at(pos, (0.0, -0.056, d), spread(0.816, 1.191)):
                c = vary("fba907")
                petal(O, (0.149, 0, 0.052), 0.071, c, Z, 0.051, 0.676)
                petal(O, (0.096, 0.074, 0.113), 0.066, "ffd72a", Y, 0.126, 0.53)
                petal(O, (0.096, -0.074, 0.113), 0.066, "ffca1c", Y, 0.137, 0.523)
                leaf_blade(
                    O,
                    (0.048, 0.004, 0.162),
                    0.075,
                    "ffda29",
                    X,
                    -0.223,
                    0.437,
                    3,
                    0.611,
                    0.138,
                )
    flex(0.064, 1.919, 0.128)


def fern():
    edit(
        "Curled two young fiddleheads inside a spreading fern. Tapered the leaflets in alternating pairs along drooping ribs and left the younger fronds upright and paler."
    )
    for j in range(10):
        a = 2.399 * j
        length = spread(0.885, 1.439) - 0.054 * j
        h = 0.577 + 0.047 * j
        origin = rad(a, 0.076, -0.012)

        def pt(t):
            return origin + rad(
                a,
                length * (t**1.514),
                h * (t + 0.438 * sin(P * t)) - 0.276 * length * t * t,
            )

        path = [pt(k / 12) for k in range(13)]
        tube(path, [0.023 - 0.015 * k / 12 for k in range(13)], "80a640", 5)
        col = mix("1d663c", "89b743", j * 0.093)
        for k in range(1, 12):
            for s in sides:
                t = (k + 0.142 * s) / 12
                y = sin(P * t) ** 0.699
                base = pt(t)
                end = pt(t + 0.144 * y) + rad(
                    a + 1.57 * s, 0.265 * y * length, -0.062 * y
                )
                p = base.lerp(end, 0.894)
                petal(base, end, 0.071 * y, vary(col), Z, 0.163, 0.29, 0.433)
                if 2 <= k <= 7:
                    petal(base, p + rad(a, 0.088, 0.014), 0.053, tone(col, 1.096))
        petal(pt(0.875), pt(1.089), 0.069, tone(col, 1.233))
    for j in range(2):
        with at(
            (0.151 * j, 0.083 * j, 0),
            (0.0, -0.192 + 0.313 * j, 0.415 + j),
            1 - j * 0.234,
        ):
            p = [(0, 0, -0.011), (0, 0, 0.386), (0.091, 0, 0.746)]
            for k in range(18):
                d = k * 0.531
                r = 0.151 - 0.006 * k
                p.append((0.269 - cos(d) * r, 0, 0.886 + sin(d) * r))
            tube(
                p, [0.028 + max(0, j - 4) * 0.00066 for j in range(len(p))], "9bbe45", 7
            )
    flex(0.087, 1.042, 0.108)


def palmetto():
    edit(
        "Layered a short palm with fibrous old leaf bases. A flattened, creased fan radiates from each stalk, split deeply at the rim, with long drooping tips on older leaves."
    )
    path = [
        (0, 0, 0),
        (0.034, -0.003, 0.293),
        (-0.055, -0.041, 0.919),
        (0.063, 0, 1.476),
    ]
    tree_core(path, [0.366, 0.323, 0.234, 0.239], "946340", 10, 6, 3)
    for j in range(25):
        a = j * 2.399
        p = axis_at(path, 0.136 + 0.048 * j)
        end = p + rad(a, 0.387, 0.336)
        petal(
            p + rad(a, 0.146, -0.147), end, 0.149, vary("af7145"), rad(a), 0.096, 0.456
        )
    crown = V(path[-1])
    for j in range(12):
        a = j * 2.399
        lift = -0.347 + j * 0.161
        length = spread(0.643, 1.127)
        direction = rad(a, cos(lift), sin(lift))
        origin = crown + direction * length
        stick(crown, origin, 0.062, "ab9a43", 0.041, 7)
        with at(origin, (0, -lift, a)):
            for k in range(13):
                d = (k - 6) * 0.193
                spread0 = spread(0.84, 1.226) * (1.0 - 0.213 * abs(d))
                end = rad(d, spread0, -0.349 + j * 0.028)
                shade = "ad823a" if j < 2 else mix("226b51", "99b93b", j * 0.082)
                mid = rad(d, spread0 * 0.792, 0.017)
                leaf_blade(
                    O,
                    end,
                    0.108,
                    vary(shade, 0.115),
                    camber=0.139,
                    fold=0.436,
                    n=4,
                    roundness=0.821,
                    tip=0.081,
                )
                if k % 2 == 0:
                    petal(O, mid, 0.066, tone(shade, 1.149), Z, 0.117, 0.246)
    flex(1.277, 3.86, 0.193)


def spiral_yew():
    edit(
        "Sheared a continuous winding ribbon of yew, narrower and brighter at the top. Let the main stem show through the turns. Seated it in a terracotta planter with a banded lip, three feet and soil."
    )
    for j in range(3):
        cyl(rad(j * T / 3, 0.302, 0.051), 0.097, 0.102, "95412a", n=7, b=0.012)
    profile = [
        (0.428, 0.079),
        (0.452, 0.164),
        (0.448, 0.193),
        (0.571, 0.6),
        (0.609, 0.611),
        (0.616, 0.729),
        (0.592, 0.761),
        (0.515, 0.761),
        (0.481, 0.654),
        (0.368, 0.207),
    ]
    turned(
        O,
        profile,
        "b75535",
        20,
        shade=lambda a, r, z, i: (
            "ce7343" if 4 <= i <= 6 else "9c4a31" if i < 4 else "7b3928"
        ),
    )
    ring((0, 0, 0.546), 0.548, 0.024, "e5ac61", n=20, k=6)
    ell((0.016, 0, 0.666), (0.512, 0.503, 0.083), "S4b2e22", n=13, m=4)
    rough_bark(
        [(0, 0, 0.681), (0.048, -0.051, 1.263), (-0.097, 0, 2.722), (0, 0, 3.579)],
        [0.139, 0.118, 0.084, 0.048],
        "78442b",
        9,
    )
    stem_collider([(0, 0, 0), (0, 0, 0.701)], [0.377, 0.519])
    stem_collider([(0, 0, 0.701), (0, 0, 3.586)], [0.136, 0.078])
    rings = []
    inks = []
    for i in range(63):
        t = i / 62
        a = t * 18.92 + 0.415
        z = 0.961 + t * 2.724
        r = 0.569 - 0.417 * t
        size = (0.357 - 0.187 * t) * min(1, 0.217 + 18.61 * min(t, 1 - t))
        if i % 8 == 5:
            stick((0, 0, z - 0.198), rad(a, r, z), 0.056, "70462b", 0.036, 6)
        ring0 = []
        for j, (x, y) in enumerate(circle(11)):
            u = spread(0.908, 1.098)
            ring0.append(rad(a, r + x * size * u, z - y * size * 1.164 * u))
            inks.append(vary(mix("14523a", "9cca32", 0.129 + 0.61 * t - y * 0.247)))
        rings.append(ring0)
        if i % 2:
            col = mix("3e792a", "88aa29", t)
            cloud(
                rad(a, r + size * 0.617, z + size * 0.157),
                (size * 0.691, size * 0.777, size * 0.712),
                vary(col),
                order=7,
                facets=3,
                crag=0.173,
            )
            leaves(
                rad(a, r + size * 0.791, z + size * 0.424),
                rad(a, 1, 0.326),
                size * 0.703,
                size * 0.241,
                tone(col, 1.28),
                4,
            )
    first = len(source.model.active.v)
    skin(rings, "U367d31")
    local_tint(inks + inks[:11] + inks[-11:], first)
    leafy_pad((0, 0, 3.792), (0.313, 0.279, 0.343), "92b93b", 5, leafsize=0.14)
    flex(1.079, 4.128, 0.063)


def rose_gate():
    edit(
        "Bent a double garden trellis high enough for the cake pickup, with a repeating diamond lattice, stone shoes and gold finials. Trained two rambling roses up the ribs. Flowers thicken towards one shoulder, leaving a clear passage."
    )
    r = 1.968
    rise = 2.421

    def centre(t):
        if t < 0:
            return V((r, 0, rise + t))
        if t > P:
            return V((-r, 0, rise - (t - P)))
        return rad(0, r * cos(t), rise + r * sin(t))

    def direction(t):
        return rad(0, cos(min(P, max(0, t))), sin(min(P, max(0, t))))

    way = (
        [-rise, -1.58, -0.815]
        + [i * P / 20 for i in range(21)]
        + [P + 0.815, P + 1.58, P + rise]
    )
    for side in sides:
        x = r * side
        press(
            (x, 0, 0),
            [
                (0, 0.421, 0.846, 0.071),
                (0.161, 0.426, 0.863, 0.066),
                (0.237, 0.381, 0.814, 0.066),
                (0.3, 0.337, 0.782, 0.077),
            ],
            "Qcab298",
            n=2,
        )
        for s in sides:
            y = s * 0.276
            cyl((x, y, 0.456), 0.084, 0.421, "587460", n=8)
            for z in (0.354, 0.669, 2.387):
                cyl((x, y, z), 0.081, 0.067, brass, n=8, b=0.012)
        for j in range(4):
            z = 0.481 + 0.486 * j
            for sign in sides:
                beam(
                    (x, -0.274, z + 0.243 - 0.246 * sign),
                    (x, 0.274, z + 0.243 + 0.246 * sign),
                    (0.032, 0.032),
                    "608372",
                    0,
                )
        path = [centre(t) + V(Y) * (0.273 * side) for t in way]
        tube(path, 0.046, "416358", 8)
        corners = [path[0], *path[3:24:4], path[-1]]
        stem_collider(corners, [0.079] * len(corners))
    for j in range(11):
        p = centre(j * P / 10)
        stick(p - V(Y) * 0.313, p + V(Y) * 0.313, 0.039, "577e68", n=7)
        for s in sides:
            ell(p + V(Y) * 0.343 * s, 0.057, "c9974c", n=7, m=4)
    coords = (
        [-rise + 0.135 + j * 0.214 for j in range(11)]
        + [i * P / 25 for i in range(26)]
        + [P + 0.156 + j * 0.214 for j in range(11)]
    )
    for s in sides:
        vine = [
            centre(t)
            + direction(t) * (0.091 * sin(1.07 * j))
            + V(Y) * s * (0.267 + 0.107 * cos(1.07 * j))
            for j, t in enumerate(coords)
        ]
        tube(vine, 0.042, "5e7630", 6)
        for j, (p, t) in enumerate(zip(vine, coords)):
            if j % 2 and j > 18:
                continue
            color = mix("1d5236", "608b35", 0.41 + 0.33 * sin(j * 0.37))
            up = direction(t)
            arc_angle = atan2(up.z, up.x)
            density = 0.696 + 0.267 * sin(j * 0.711 + s) + 0.171 * cos(j * 0.433 - s)
            radius = 0.369 * density
            if density > 0.636:
                cloud(
                    p,
                    (0.211 * density, 0.237 * density, 0.287 * density),
                    vary(color),
                    (0, -arc_angle, 0.0),
                    order=6,
                    facets=3,
                    crag=0.228,
                )
            for side in sides:
                end = p + V(Y) * s * 0.128 + up * (side * radius * spread(0.133, 0.746))
                stick(p, end, 0.016, "536f2e", 0.008, 4)
                leaves(
                    end,
                    up * 0.425 * side + V(Y) * s,
                    0.178,
                    0.071,
                    vary("56862b"),
                    3,
                    1.72,
                )
                if (j + side + s) % 6 == 0:
                    bend = end + up * 0.227
                    f = bend - V(Z) * 0.258 + V(Y) * s * 0.06
                    tube([end, bend, f], [0.014, 0.011, 0.006], "55853a", 5)
                    leaves(bend, up, 0.143, 0.062, "8ba836", 4)
                    leaves(f, up - V(Z) * 1.33, 0.131, 0.062, "99b542", 3)
            leaves(p, up + V(Y) * s, 0.387, 0.097, vary("68903a"), 3)
            if (j * 7 + s) % 5 in (1, 4) or (j > 16 and j % 3 == 0):
                continue
            outward = up * spread(-0.334, 0.933) + V(Y) * s
            p1 = p + outward * 0.189
            stick(p, p1, 0.014, "8a832f", n=5)
            shrub_rose(
                p1,
                outward,
                spread(0.113, 0.199),
                rng().choice(["cf344a", "e95261", "b93343", "ea8174", "f64965"]),
                2,
            )
    for key, y in [("Passage", 0), ("PassageIn", -0.863), ("PassageOut", 0.863)]:
        socket(key, (0, y, 0.0))
    note(opening=[2.82, 3.106])


def ivy():
    edit(
        "Fanned a wall vine sideways from two trunks. Joined the leaves to short stalks, cut deep lobes into each blade and sent the new, lime-green shoots searching along the wall. The wall marker sits behind the vine."
    )
    socket("Wall")
    note(facing=[0, 0, 1])
    for j in range(5):
        root = V((-0.338 if j < 2 else 0.211, -0.016, -0.029))
        p = root
        path = [p]
        h = [1.987, 3.129, 2.595, 3.467, 2.148][j]
        x2 = [-1.314, -0.393, -0.133, 0.648, 1.239][j]
        for i in range(1, 16):
            t = i / 15
            end = V(
                (
                    root.x + (x2 - root.x) * t + 0.103 * sin(j * 1.706 + 1.149 * i),
                    -0.048 - 0.028 * cos(i * 1.071),
                    h * t,
                )
            )
            path.append(end)
        tube(path, [0.032 - 0.019 * i / 15 for i in range(16)], "806034", 5)
        for i in range(1, len(path)):
            s = 1 if (i + j) % 2 else -1
            pos = path[i]
            e = pos + V(
                (s * spread(0.059, 0.237), spread(-0.067, -0.027), spread(0.046, 0.131))
            )
            stick(pos, e, 0.016, "73973b", 0.008, 5)
            c = mix("154d32", "92b53f", min(1, (pos.z / 3.216) ** 1.624))
            with at(
                e,
                (
                    spread(-0.218, 0.139),
                    -s * 0.711 + spread(-0.214, 0.363),
                    spread(-0.283, 0.161),
                ),
                spread(0.12, 0.197) * (1 - 0.24 * i / 15),
            ):
                loop = [
                    (0, 0),
                    (0.553, -0.192),
                    (0.925, 0.079),
                    (0.74, 0.431),
                    (1.113, 0.91),
                    (0.406, 0.812),
                    (0.0, 1.936),
                    (-0.412, 0.838),
                    (-1.088, 0.936),
                    (-0.673, 0.428),
                    (-0.911, 0.068),
                    (-0.528, -0.176),
                ]
                pts = [(x, -0.127 * z - 0.081 * abs(x), z) for x, z in loop]
                pts += [(0, -0.409, 0.482), (0, -0.32, 0.431)]
                faces = [(j, (j + 1) % 12, 12) for j in range(12)] + [
                    (j, (j - 1) % 12, 13) for j in range(12)
                ]
                start = len(source.model.active.v)
                mesh(pts, faces, c)
                local_tint(
                    [tone(c, 0.93 + 0.11 * z) for x, z in loop]
                    + [tone(c, 1.316), tone(c, 0.831)],
                    start,
                )
                tube(
                    [O, (0, -0.415, 0.47), (0, -0.292, 1.743)],
                    [0.049, 0.038, 0.013],
                    mix(c, "d0d976", 0.341),
                    5,
                )


def frost_bush():
    edit(
        "Cupped fresh snow around the crown of winter holly. Serrated the exposed leaves, pushed crimson berries through the snow and drew fine, translucent-looking blue drips beneath the lip."
    )
    for j in range(6):
        d = 2.399 * j
        p = rad(d, 0.061, -0.023)
        q = rad(d, 0.84 - 0.059 * j, 0.617 + 0.112 * j)
        rough_bark(
            [p, p.lerp(q, 0.646) - V((0, 0, 0.142)), q],
            [0.094, 0.068, 0.041],
            "6b4335",
            6,
        )
        cloud(
            q, (0.679, 0.618, 0.612), vary("186349"), (0, 0.127, d), 9, 4, 0.179, 0.88
        )
        ell(
            q + V(Z) * 0.36,
            (0.688, 0.659, 0.359),
            "e4f0fc",
            (0.062, -0.122, d),
            n=11,
            m=6,
            q=0.753,
        )
        for k in range(3):
            e = d + (k - 1) * 0.791
            point = q + rad(e, 0.553, 0.046)
            stick(q, point, 0.031, "754436", 0.019, 5)
            for i in range(4):
                a = e + (i - 1.5) * 1.047
                end = point + rad(a, 0.36, spread(-0.187, 0.139))
                leaf_blade(
                    point,
                    end,
                    0.121,
                    vary("2f804f"),
                    camber=0.122,
                    n=6,
                    teeth=0.417,
                    roundness=0.756,
                )
            if k != 2:
                for i in range(3):
                    e2 = point + rad(e + i * 2.361, 0.112, 0.041 * (i - 1))
                    stick(point, e2, 0.019, "744634", n=5)
                    ell(e2, 0.091, vary("db3021", 0.133), n=7, m=4)
            else:
                for i in range(3):
                    p1 = q + rad(e + i * 0.13, 0.619, 0.34)
                    stick(
                        p1, p1 - V(Z) * spread(0.196, 0.432), 0.052, "a6c8eb", 0.008, 6
                    )
    flex(0.342, 1.935, 0.037, 0.022)


def sagebrush():
    edit(
        "Spread a low tangle of pale, woody stems over a bare centre. Bunched narrow three-tipped leaves in grey-green sprays. Warm ochre seed spikes rise above the silvery canopy."
    )
    for j in range(12):
        a = j * 2.399
        p = rad(a, 0.168, -0.026)
        q = rad(a, spread(0.62, 1.043) - j * 0.042, 0.389 + j * 0.054)
        b = p.lerp(q, 0.64) + rad(a + 0.621, 0.116, -0.196)
        rough_bark([p, b, q], [0.063, 0.044, 0.023], "957053", 6)
        for k in range(3):
            d = a + (k - 1) * 1.023
            f = q + rad(d, 0.234, spread(0.023, 0.336))
            stick(b, f, 0.029, "987743", 0.014, 5)
            cloud(
                f, (0.18, 0.146, 0.209), vary("849253"), (0, 0.524, d), 7, 3, crag=0.229
            )
            for i in range(3):
                e = d + i * 2.33
                start = f + rad(e, 0.116, 0.028)
                stick(f, start, 0.016, "8f945c", n=5)
                leaves(
                    start, rad(e, 0.67, 0.737), 0.273, 0.046, vary("acb473"), 3, 0.519
                )
            if k == 1 and j % 3:
                u = f + rad(d, 0.114, 0.389)
                stick(f, u, 0.017, "c8a252", 0.009, 5)
                for i in range(6):
                    mid = u.lerp(f, 0.097 * i)
                    petal(
                        mid,
                        mid + rad(i * 2.411, 0.068, 0.094),
                        0.042,
                        "d4aa50",
                        keel=0.59,
                    )
    flex(0.142, 1.798, 0.125)
