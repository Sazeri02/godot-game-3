"""Cacti, desert wildflowers and wind-formed terrain."""

from outcrop import *
from blooms import cup
from sward import grass_blade


def open_flower(p, d, size, root, tip, count=8):
    with at(p, axes(d), size):
        ell(O, (0.52, 0.51, 0.389), "84a231", n=7, m=4)
        for j in range(count):
            a = T * j / count
            petal(
                O,
                rad(a, 0.95, 0.434 + 0.216 * (j % 2)),
                0.409,
                vary(tip),
                rad(a, -0.541, 1),
                -0.087,
                0.197,
            )
        for j in range(5):
            a = j * T / 5 + 0.221
            petal(O, rad(a, 0.467, 0.881), 0.279, root, rad(a, -1, 0.57), -0.092, 0.246)
        ell((0, 0, 0.564), (0.358, 0.36, 0.263), "ffc02a", n=7, m=4)


def spire(path, rs, c, n):
    rings = []
    colors = []
    path = list(map(V, path))
    # In the elbow the fluting turns continuously from the trunk toward the sky.
    axis = V(Y)
    for i, p in enumerate(path):
        tangent = (path[min(len(path) - 1, i + 1)] - path[max(0, i - 1)]).normalized()
        right = axis.cross(tangent).normalized()
        transverse = tangent.cross(right).normalized()
        band = []
        for j in range(n * 2):
            a = T * j / (n * 2) + 0.071 * i
            side = cos(a) * right + sin(a) * transverse
            band.append(p + rs[i] * side * (1 if j % 2 == 0 else 0.847))
            scale = (
                1.082 + 0.108 * sin(a * 3.97) + 0.096 * (p.z - 2) / 2
                if j % 2 == 0
                else 0.697
            )
            colors.append(
                tone(mix(c, "a1c649", 0.37 * (i / (len(path) - 1)) ** 4), scale)
            )
        rings.append(band)
    k0 = len(source.model.active.v)
    skin(rings, c)
    local_tint(colors + colors[: n * 2] + colors[-n * 2 :], k0)
    for j in range(0, 2 * n, 2):
        for i in range(1, len(rings) - 2):
            p = rings[i][j]
            normal = (p - path[i]).normalized()
            tuft(p, normal, 0.028 + 0.037 * rs[i], i + j)
    stem_collider(path[:-2], rs[:-2])


def tuft(p, d, k, j):
    with at(p, axes(d), k):
        v = [
            (0.41, 0, -0.31),
            (-0.083, 0.88, -0.32),
            (-0.469, 0, -0.41),
            (0.068, -0.68, -0.301),
            (0.098, 0.274, 1.169),
        ]
        f = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)]
        mesh(v, f, "f1cd73" if j % 3 else "ffe9b2")


def saguaro():
    edit(
        "Bent the side arms of a giant saguaro through continuous ribbed elbows. One side carries a third small bud. Set short golden spines on the ridge lines, added a woodpecker scar and clustered ivory flowers at the tips."
    )
    path = [
        (0, 0, -0.136),
        (0, 0, 0.243),
        (-0.046, 0.018, 0.966),
        (-0.078, 0.012, 1.657),
        (-0.071, 0.007, 2.336),
        (-0.027, 0, 3.089),
        (0.039, -0.019, 3.761),
        (0.064, 0, 4.331),
        (0.086, 0, 4.829),
        (0.081, 0, 5.035),
        (0.078, 0, 5.163),
        (0.076, 0, 5.227),
    ]
    spire(
        path,
        [
            0.278,
            0.324,
            0.381,
            0.391,
            0.42,
            0.431,
            0.412,
            0.389,
            0.368,
            0.325,
            0.223,
            0.087,
        ],
        "458249",
        12,
    )
    for j, (a, z, w, h, r) in enumerate(
        [
            (-0.196, 2.019, 1.242, 2.152, 0.313),
            (3.156, 1.203, 1.147, 2.102, 0.289),
            (1.497, 2.694, 0.869, 0.954, 0.208),
        ]
    ):
        p = axis_at(path, z)
        with at(p, (0, 0, a)):
            sweep = [
                (0, 0, 0),
                (0.471 * w, 0, 0.041 * h),
                (0.757 * w, 0, 0.103 * h),
                (0.929 * w, 0, 0.206 * h),
                (w, 0, 0.353 * h),
                (0.998 * w, -0.04, 0.632 * h),
                (0.976 * w, -0.072, h - 0.172),
                (0.971 * w, -0.071, h - 0.043),
                (0.97 * w, -0.074, h + 0.043),
            ]
            spire(
                sweep,
                [
                    r * x
                    for x in (
                        0.693,
                        0.842,
                        0.921,
                        0.997,
                        1.019,
                        0.989,
                        0.919,
                        0.553,
                        0.164,
                    )
                ],
                "4b9250" if j != 2 else "7fa23e",
                9,
            )
            if j < 2:
                for i in range(3 - j):
                    d = i * 2.341 + 0.411
                    open_flower(
                        V(sweep[-1]) + rad(d, r * 0.39, -0.039),
                        rad(d, 0.492, 1),
                        0.145,
                        "ffe298",
                        "fffae3",
                    )
    for j in range(5):
        a = 2.399 * j
        open_flower(
            (0.073 + 0.178 * cos(a), 0.173 * sin(a), 5.143),
            rad(a, 0.631, 1),
            spread(0.118, 0.183),
            "ffc854",
            "fff8de",
            7,
        )
    shoot = probe()
    p, n = shoot((0.087, -1, 3.677), Y)
    with at(p, axes(n)):
        turned(
            O,
            [
                (0.142, -0.07),
                (0.146, 0.021),
                (0.106, 0.046),
                (0.086, 0.02),
                (0.067, -0.036),
            ],
            "96632d",
            12,
            lambda a, r, z, i: (r * cos(a), r * 1.427 * sin(a), z),
            closed=True,
        )
        ell((0, 0, 0.018), (0.098, 0.139, 0.016), "402826", n=11, m=5)
    for center in ((-0.421, -0.244, -0.012), (0.387, 0.113, -0.016)):
        bunch(center, 0.193, 0.272, "ab9836", 14)
        for i in range(4):
            a = i * 2.399
            chips(
                V(center) + rad(a, spread(0.12, 0.37), 0.031),
                (0.142, 0.091, 0.067),
                vary("b76637"),
                (0, 0.113, a),
            )


def prickly():
    edit(
        "Built an open fan of twisted prickly pear paddles. Placed thorn tufts on both broad faces using surface intersections. Hung ripe red pears with sunken crowns beside yellow-orange blooms and a small new pad."
    )

    def pad(p, d, h, r, angle, c, fruit=0):
        with at(p, axes(d)):
            with at(O, (0, 0, angle)):
                start = len(source.model.active.f)
                turned(
                    O,
                    [
                        (r * x, h * t)
                        for x, t in (
                            (0.24, -0.054),
                            (0.602, 0.089),
                            (0.91, 0.307),
                            (1, 0.595),
                            (0.957, 0.753),
                            (0.718, 0.904),
                            (0.366, 0.981),
                            (0.119, 1),
                        )
                    ],
                    c,
                    14,
                    lambda a, r, z, i: (cos(a) * r, sin(a) * r * 0.42, z),
                    lambda a, r, z, i: tone(
                        c, 0.74 + 0.419 * z / h + 0.044 * cos(5 * a)
                    ),
                )
                aim_at = probe(first=start)
                for s in sides:
                    for j in range(5):
                        for k in row(2 + j % 2, 0.593):
                            v = h * (0.169 + 0.157 * j)
                            x = k * r + 0.013 * cos(j * 2.419)
                            q, n = aim_at((x, 0.711 * s, v), (0, -s, 0))
                            if q:
                                tuft(q, n, 0.049, j)
                for j in range(fruit):
                    a = (j - (fruit - 1) * 0.5) * 0.746
                    ray = V((sin(a), 0.0, cos(a)))
                    pos, n = aim_at(V((0, 0, 0.61 * h)) + ray, -ray)
                    if j == fruit - 1 and fruit > 1:
                        open_flower(pos, n, 0.153, "ed6223", "ffb61f")
                    else:
                        with at(pos, axes(n), spread(0.187, 0.274)):
                            turned(
                                O,
                                [
                                    (0.158, -0.112),
                                    (0.31, 0.23),
                                    (0.429, 0.695),
                                    (0.39, 0.931),
                                    (0.3, 1),
                                    (0.18, 0.931),
                                ],
                                "c02d4e",
                                9,
                                shade=lambda a, r, z, i: [
                                    "9b6835",
                                    "b53d35",
                                    "de3256",
                                    "e7494d",
                                    "902435",
                                    "612239",
                                ][i],
                            )
                            for k in range(5):
                                a = k * T / 5
                                petal(
                                    rad(a, 0.29, 0.926),
                                    rad(a, 0.333, 1.168),
                                    0.089,
                                    "933626",
                                    rad(a),
                                )
        return V(p) + V(d).normalized() * (0.861 * h)

    b = pad((0, 0, -0.061), (0.089, 0, 1), 0.937, 0.343, 0.12, "788448")
    l = pad(b, (-0.842, 0.127, 0.868), 1.011, 0.347, -0.318, "56874b")
    r = pad(b, (0.911, -0.092, 0.663), 1.123, 0.419, 0.159, "3c8558")
    p = pad(b + V((0, 0, 0.038)), (-0.144, 0.283, 1), 1.101, 0.393, 0.632, "569956")
    pad(l, (-0.946, -0.166, 0.518), 0.771, 0.313, 0.21, "6d9f4f", 2)
    pad(l, (0.04, -0.157, 1), 0.657, 0.273, 0.591, "93ab48", 1)
    pad(r, (0.43, 0.28, 1), 0.917, 0.337, -0.846, "649641", 3)
    pad(r, (1, -0.311, 0.138), 0.565, 0.233, 0.413, "94b53b", 1)
    pad(p, (0.65, -0.357, 1), 0.648, 0.259, -0.583, "8eaa3e", 2)
    stem_collider([(0, 0, 0), b], [0.193, 0.134])


def golden_barrel():
    edit(
        "Twisted a barrel cactus into sunlit pleats with honey-coloured triple spines. Gave the offset pup a lower crown, a broken ring of ochre buds and one scarlet flower."
    )
    for j, (x, y, h, r) in enumerate(
        [(-0.239, 0.147, 1.556, 0.866), (0.634, -0.349, 0.824, 0.496)]
    ):
        with at((x, y, -0.059), (0.031, 0.197 if j else -0.109, 0.104)):
            profile = [
                (0.384, 0),
                (0.709, 0.144),
                (0.891, 0.279),
                (0.98, 0.478),
                (1, 0.632),
                (0.979, 0.77),
                (0.891, 0.9),
                (0.741, 0.984),
                (0.541, 1.019),
                (0.374, 0.977),
                (0.261, 0.942),
                (0.161, 0.936),
            ]
            n = 13 if not j else 9

            def point(a, w, z, i):
                return rad(a + 0.421 * z, w * r * (0.898 + 0.107 * cos(n * a)), z * h)

            turned(
                O,
                profile,
                "5e9746",
                3 * n,
                point,
                lambda a, w, z, i: tone(
                    mix("4c8a43", "bdc742", z**4 * 0.821), 0.886 + 0.176 * cos(n * a)
                ),
            )
            for k in range(n):
                for i in range(2, 9):
                    w, z = profile[i]
                    a = k * T / n
                    p = point(a, w, z, i)
                    normal = rad(a + 0.421 * z, 1, (z - 0.44) * 1.747)
                    with at(p, axes(normal), r * spread(0.083, 0.113)):
                        for theta in (0.0, 2.094, 4.189):
                            u = rad(theta, 0.188, -0.267)
                            v = rad(theta, 0.719, 1.114)
                            mesh(
                                [
                                    u,
                                    rad(theta + 1.571, 0.214, -0.199),
                                    rad(theta - 1.571, 0.214, -0.199),
                                    v,
                                ],
                                [(0, 1, 3), (1, 2, 3), (2, 0, 3), (2, 1, 0)],
                                "ffd357",
                            )
            for k in range(7 - j):
                a = T * k / 7 + 0.341 * j
                q = rad(a, r * 0.492, 0.997 * h)
                if k in ((1, 3, 4, 6) if not j else (5,)):
                    open_flower(
                        q,
                        rad(a, 0.321, 1),
                        spread(0.178, 0.243) * r,
                        "ff8832",
                        "f44629" if j else "ff6317",
                    )
                else:
                    with at(q, axes(rad(a, 0.44, 1)), r * 0.151):
                        turned(
                            O,
                            [
                                (0.418, -0.31),
                                (0.62, 0.247),
                                (0.56, 1.017),
                                (0.229, 1.423),
                            ],
                            "f39d24",
                            7,
                            shade=lambda a, r, z, i: [
                                "649238",
                                "ba8c2f",
                                "fc8528",
                                "c43c23",
                            ][i],
                        )
                        for b in range(4):
                            t = b * 1.571
                            petal(
                                rad(t, 0.343),
                                rad(t, 0.763, 0.916),
                                0.314,
                                "d78c2f",
                                rad(t),
                            )
            stem_collider([O, (0, 0, h * 0.88)], [r * 0.773, r * 0.876])


def yucca():
    note(distant_error=0.01)
    edit(
        "Opened the yucca flower spike into many smaller branches. Cream bells hang face down under rose-tipped buds. Beneath them the new sword leaves spring from a tangled gold skirt of old leaves."
    )
    p = V((0, 0, 0.256))
    rough_bark(
        [(0, 0, -0.054), (0.041, 0, 0.141), p], [0.164, 0.257, 0.203], "825033", 9
    )
    for j in range(21):
        a = j * 2.399
        end = rad(a, spread(0.379, 0.873), spread(0.012, 0.055))
        leaf_blade(
            p,
            end,
            0.047,
            vary("af7929", 0.146),
            camber=0.124,
            n=4,
            twist=spread(-1.1, 0.951),
            heel=0.182,
            tip=0.099,
        )
    for j in range(40):
        t = j / 39
        a = 2.399 * j
        length = spread(0.889, 1.317)
        b = t * 1.419 + spread(-0.139, 0.127)
        q = rad(a, length * cos(b), 0.258 + length * sin(b))
        leaf_blade(
            p,
            q,
            0.061,
            vary(mix("44703b", "b8bd42", t)),
            rad(a, -1, 0.493),
            camber=0.197 - 0.229 * t,
            fold=0.423,
            n=5,
            roundness=0.569,
            twist=spread(-0.821, 0.917),
            heel=0.297,
            tip=0.021,
        )
    path = [
        p,
        (0, 0.013, 1.212),
        (-0.084, 0.039, 1.823),
        (-0.058, 0.07, 2.291),
        (0.054, 0.028, 2.763),
        (0.153, 0.084, 3.183),
    ]
    tube(path, [0.087, 0.062, 0.056, 0.049, 0.034, 0.013], "82a544", 8)
    for i in range(13):
        t = i / 13
        a = i * 2.399
        root = axis_at(path, 1.453 + t * 1.563)
        knee = root + rad(a, 0.221 * (1 - 0.716 * t), 0.089)
        q = root + rad(a, spread(0.382, 0.523) * (1 - 0.719 * t), 0.271 - 0.114 * t)
        tube([root, knee, q], [0.033, 0.024, 0.011], "92a34b", 6)
        petal(root, knee + rad(a, 0.061, -0.168), 0.051, "b48439")
        for j in range(3 if i < 9 else 2):
            d = a + [0.083, 1.533, -1.436][j]
            b = q if j == 0 else knee.lerp(q, 0.269 if j == 1 else 0.609)
            start = b + rad(d, 0.086, 0.044)
            stick(b, start, 0.018, "95ae43", 0.011, 5)
            axis = rad(d, 0.579 + 0.25 * j, t * 1.224 - 0.978)
            if t > 0.664 and j == 0:
                ell(
                    start + axis.normalized() * 0.076,
                    (0.068, 0.066, 0.119),
                    "eca78f",
                    axes(axis),
                    7,
                    4,
                )
            else:
                trumpet(
                    start,
                    axis,
                    0.114 - 0.026 * t,
                    0.231 - 0.051 * t,
                    vary("fffadf", 0.056),
                    "d09942",
                    0.271,
                    5,
                    0.745,
                    0.269,
                )
    flex(0.832, 3.294, 0.127)


def agave_leaf(p, a, h, w, lean, drop, c, teeth):
    with at(p, (0, 0, a)):
        rows = []
        tints = []

        def mid(t):
            return V(
                (
                    lean * (0.589 * t + 0.411 * t * t),
                    0.093 * w * sin(t * 4.63),
                    h * t + drop * sin(t * P),
                )
            )

        for j in range(10):
            t = j / 9
            v = mid(t)
            width = (0.564 * (1 - t) + 0.711 * sin(P * t) ** 0.917 + 0.034) * w
            tangent = (mid(t + 0.012) - mid(t - 0.012)).normalized()
            up = tangent.cross(V(Y))
            contour = []
            edge = mix("ffd479", "bed997", min(1, lean))
            for x, z, shade in [
                (-1, 0.322, edge),
                (-0.811, 0.067, c),
                (-0.284, -0.152, tone(c, 0.822)),
                (0.136, -0.176, tone(c, 0.783)),
                (0.818, 0.087, c),
                (1, 0.322, edge),
                (0.827, 0.332, c),
                (0.281, 0.189, tone(c, 1.159)),
                (-0.432, 0.231, tone(c, 1.1)),
                (-0.941, 0.348, c),
            ]:
                contour.append(v + V(Y) * x * width + up * z * width)
                tints.append(tone(shade, 0.784 + t * 0.293))
            rows.append(contour)
            if teeth and j in (2, 3, 4, 5, 6, 7):
                for k, s in [(0, -1), (5, 1)]:
                    pt = contour[k]
                    petal(
                        pt - V(Y) * s * 0.022,
                        pt + V(Y) * s * 0.032 + tangent * 0.046,
                        0.017,
                        "934522",
                        up,
                        0.026,
                        0.37,
                    )
        start = len(source.model.active.v)
        skin(rows, c)
        local_tint(tints + tints[:10] + tints[-10:], start)
        stick(mid(0.971), mid(1) + tangent * 0.084, 0.022, "8e3a1f", 0.004, 5)


def agave():
    note(distant_error=0.01)
    edit(
        "Curled each blue agave blade into a channel with a thick fleshy back, pale margins and a copper point. Outer leaves open low and carry teeth. A smaller offset grows from the foot of the rosette."
    )
    for j in range(24):
        t = j / 24
        a = j * 2.399
        h = 0.167 + t * 1.454 + spread(-0.084, 0.116)
        w = spread(0.204, 0.297) * (1 - 0.402 * t**2)
        l = (1 - t**1.327) * spread(1.183, 1.45)
        agave_leaf(
            (0, 0, 0.033 - 0.077 * t),
            a,
            h,
            w,
            l,
            0.293 - 0.419 * t,
            vary(mix("336f69", "7cc6bd", t)),
            j < 12,
        )
    for i in range(9):
        a = i * 2.399
        q = V((0.841, -0.518, -0.019))
        leaf_blade(
            q,
            q + rad(a, 0.429 - 0.039 * i, 0.136 + 0.053 * i),
            0.107,
            "78b8a3",
            rad(a, -1, 0.731),
            camber=0.184 - 0.034 * i,
            n=5,
        )
    flex(0.312, 1.72, 0.056)


def outline(pts):
    # Convex projection of the baked twigs onto the rolling plane.
    pts = sorted(set((round(v.z, 6), round(-v.y, 6)) for v in pts))

    def side(ps):
        result = []
        for p in ps:
            while len(result) > 1:
                a, b = result[-2:]
                if (b[0] - a[0]) * (p[1] - a[1]) > (b[1] - a[1]) * (p[0] - a[0]):
                    break
                result.pop()
            result.append(p)
        return result[:-1]

    return side(pts) + side(reversed(pts))


def tumble():
    edit(
        "Curved the tumbleweed branches back towards the dry crown. Thinner double forks, straw tips and the broken stalk remain visible through its open centre. Added a roll pivot and a ground profile from the tips for uneven rolling."
    )
    with part("Roll", (0, 0, 0)):
        base = V((-0.127, 0.073, -0.521))
        rough_bark(
            [(0.027, 0.031, -0.896), base, (0, 0, -0.337)],
            [0.036, 0.083, 0.052],
            "9a522a",
            7,
        )
        for j in range(13):
            a = T * j / 13 + spread(-0.137, 0.142)
            span = spread(0.619, 0.907)
            d = spread(0.12, 1.297)
            path = [
                base,
                rad(a, 0.496, -0.473),
                rad(a - 0.086, span, -0.176),
                rad(a + 0.057, span, 0.208),
                rad(a + 0.213, span * 0.662, 0.574),
                rad(a + d, 0.238, 0.767),
            ]
            if j % 4 == 3:
                path = path[:-1]
            col = vary("b17532", 0.139)
            tube(path, [0.044, 0.033, 0.027, 0.019, 0.013, 0.006][: len(path)], col, 5)
            for k in range(1, len(path) - 1):
                t = path[k]
                tangent = (path[k + 1] - t).normalized()
                s = -1 if (j + k) % 2 else 1
                end = t + tangent * 0.173 + rad(a + s * 1.617, 0.292)
                if end.length > 0.879:
                    end = end.normalized() * 0.881
                f = end.lerp(t, 0.383) + rad(a, 0.029)
                tube([t, f, end], [0.024, 0.014, 0.006], tone(col, 1.18), 5)
                for i in range(3):
                    p = f.lerp(end, 0.469 * (i - 1)) if i else t.lerp(f, 0.564)
                    q = p + rad(
                        a + s * (0.63 + i * 0.912), 0.112, spread(-0.131, 0.181)
                    )
                    stick(p, q, 0.013, "d8a257", 0.002, 4)
                    if i == 0:
                        petal(p * 0.876 + t * 0.124, q, 0.029, "e4b457", t, 0.156)
    obj = source.model.parts["Roll"]
    floor = min(pt.z for pt in obj.v)
    for v in obj.v:
        v.z -= floor
    obj.pos.z -= floor
    note(tread=outline([p - obj.pos for p in obj.v]))
    motion("Roll", "x")
    socket("Center", obj.pos)


def rabbitbrush():
    note(distant_error=0.01)
    edit(
        "Swept a brittle grey-green rabbitbrush to one side above its low, woody forks. Dried seedheads remain beside the clusters of yellow florets and windblown stones shelter its root."
    )
    foot = V((-0.227, 0.067, -0.047))
    for i in range(11):
        a = 2.399 * i
        h = spread(0.625, 1.044)
        length = spread(0.452, 0.976)
        p = foot + rad(a, 0.071)
        knee = p + rad(a, length * 0.487, h * 0.311)
        q = p + rad(a, length, h) + V((0.218, -0.041, 0))
        mid = knee.lerp(q, 0.547) + V((-0.11, 0, 0.07))
        tube([p, knee, mid, q], [0.047, 0.037, 0.021, 0.008], vary("8e5532"), 6)
        for j in range(5):
            v = knee.lerp(mid, 0.281 * j) if j < 4 else mid
            d = a + 0.217 + j * 2.643
            w = (
                q
                if j == 4
                else v
                + rad(d, spread(0.138, 0.243), spread(0.161, 0.348))
                + V((0.071, 0, 0))
            )
            if j < 4:
                stick(v, w, 0.016, "a37931", 0.006, 5)
            for l in range(3):
                t = v.lerp(w, 0.274 * l + 0.125)
                for s in sides:
                    petal(
                        t,
                        t + rad(d + (l + 0.362) * s, 0.137, spread(0.072, 0.18)),
                        0.029,
                        vary("93a164", 0.159),
                        peak=0.768,
                    )
            if (j + i) % 4 == 0:
                for s in sides:
                    petal(w, w + rad(d + s, 0.069, 0.089), 0.037, "c18838", rad(d))
            elif j % 2 == 0:
                for l in range(4):
                    b = w + rad(l * 2.399, 0.027, 0.015 * (l % 2))
                    ell(b, (0.044, 0.037, 0.047), vary("f5ae1c", 0.131), n=5, m=3)
    for j in range(5):
        d = j * 2.399
        chips(
            foot + rad(d, spread(0.233, 0.779), 0.101),
            (0.211, 0.169, 0.099),
            vary("ae6f44"),
            (0.133, 0.143, d),
        )
    flex(0.091, 1.081, 0.127, 0.159)


def field_surface(rows, inks, c):
    """Triangulate the visible top explicitly. Use the same edges for physics."""
    width = len(rows[0])
    assert all(len(line) == width for line in rows)
    index = []
    for i in range(len(rows) - 1):
        for j in range(width - 1):
            a = i * width + j
            b = a + 1
            d = a + width
            e = d + 1
            index.extend(
                ((a, b, e), (a, e, d)) if (j + i) % 2 else ((a, b, d), (b, e, d))
            )
    start = len(source.model.active.v)
    mesh(sum(rows, []), index, c)
    local_tint(inks, start)
    note(
        relief=dict(
            width=width, vertices=[world_point(p) for line in rows for p in line]
        )
    )


def dune():
    edit(
        "Swept the dune into a crescent with trailing horns and a thin slip face. Small transverse ripples die away toward the crest. Buried the low edges, planted dry grasses on the calmer side and matched the relief collider to every visible facet."
    )
    rows = []
    tints = []

    def shape(t, u):
        # A long gradual windward side breaks over a sharp lip.
        horns = 1 - t * t
        x = t * 6.74
        width = 0.254 + 0.842 * horns**0.683
        ridge = 0.784 - 4.23 * (abs(t) ** 2.187) + 0.434 * sin(4.7 * t)
        y = ridge + width * u * (5.19 if u > 0 else 3.94)
        h = (1 - u) ** 1.491 if u > 0 else 1 + u
        ripple = sin((u * 34.231) + (2.13 * t) + 0.66 * sin(7 * t))
        amp = (1 if u > 0 else 0.221) * 0.078
        h = 2.331 * h - 0.098 + amp * ripple * sin(P * abs(u)) ** 0.51
        z = (h + 0.164) * horns**0.777 * (1 + 0.089 * cos(5.4 * t)) - 0.164
        return V((x, y, z)), ripple

    for j in range(34):
        u = (j - 7) / 7 if j < 7 else (j - 7) / 26
        line = []
        for i in range(29):
            t = (i - 14) / 14
            v, ripple = shape(t, u)
            line.append(v)
            c = (
                mix("cf7940", "ffd07e", min(1, max(0, (v.z + 0.237) * 0.411)))
                if u < 0
                else mix("ffe297", "e5a657", u)
            )
            tints.append(tone(c, 1 + 0.066 * ripple - 0.028 * cos(6 * t)))
        rows.append(line)
    field_surface(rows, tints, "Se6a455")
    floor = probe()
    point, _ = floor((0, 0.784, 4), (0, 0, -1))
    socket("Crest", point)
    for x, y in [
        (-3.721, -2.232),
        (-4.174, -2.518),
        (-4.916, -2.927),
        (2.871, -1.711),
        (3.422, -1.336),
    ]:
        bunch(
            (x, y, 0.38),
            0.411,
            0.57,
            vary("b6a342"),
            13,
            (0.135, -0.117, 0),
            terrain=floor,
        )
    for j in range(10):
        x = spread(-5.036, -3.728)
        y = spread(-3.166, -2.429)
        p, _ = floor((x, y, 3), (0, 0, -1))
        if p is None:
            continue
        chips(p, (0.192, 0.136, 0.113), vary("ad5b30"), (0.176, 0.211, spread(0, 3)))
