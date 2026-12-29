"""Forest floor and firewood. Split logs, annual rings and exposed roots."""

from outcrop import *


def bole(
    r,
    h,
    col,
    coarse=False,
    bore=0,
    half=False,
    n=24,
    flare=0.212,
    checks=7,
    platform=False,
):
    """Local axis +Z. A hollow log has no end disk or central collider."""
    theta = [T * i / n for i in range(n)]
    pulse = [spread(0.937, 1.072) + 0.042 * sin(5 * a) for a in theta]
    top = [h + r * spread(-0.213, 0.287) if coarse else h for _ in theta]
    profile = []
    for k, (u, w) in enumerate(
        [
            (0, 1 + flare),
            (0.143, 1 + 0.523 * flare),
            (0.638, 0.976),
            (0.927, 0.989),
            (1, 0.951),
        ]
    ):
        profile.append(
            [rad(a, r * w * pulse[i], u * top[i]) for i, a in enumerate(theta)]
        )
    start = len(source.model.active.v)
    skin(profile, "K" + col, cap=False)
    local_tint(
        [
            tone(
                col,
                (0.713 + 0.087 * k)
                * (0.987 + 0.117 * cos(i * 4.381) + 0.062 * cos(i * 0.513)),
            )
            for k in range(5)
            for i in range(n)
        ],
        start,
    )
    # Pinched seams return into the bole and break up before the cut.
    for i in range(n):
        if i % 2:
            continue
        u = spread(0.05, 0.392)
        v = spread(0.582, 0.974)
        frames = []
        for j in range(5):
            a = u + (v - u) * j / 4
            k = sum(t <= a for t in (0.143, 0.638, 0.927))
            x = (0, 0.143, 0.638, 0.927, 1)
            q = profile[k][i].lerp(profile[k + 1][i], (a - x[k]) / (x[k + 1] - x[k]))
            out = rad(theta[i])
            t = rad(theta[i] + P / 2)
            frames.append(
                q
                + out * r * (-0.042 if j in (0, 4) else 0.006)
                + t * r * sin(j * 2.357 + i) * 0.026
            )
        tube(
            frames,
            [r * k for k in (0.019, 0.029, 0.047, 0.023, 0.011)],
            vary("K" + col, 0.133),
            5,
        )
    if bore:
        internal = []
        for j in range(5):
            internal.append(
                [
                    rad(
                        a,
                        r * bore * (1.0 + 0.043 * cos(j * 3 + i)),
                        top[i] * (1 - j / 4),
                    )
                    for i, a in enumerate(theta)
                ]
            )
        skin(internal, "K4a2c24", cap=False)
        # Annular segments keep the tunnel open for rays and small animals.
        for i in range(0, n, 2):
            collision(
                [
                    row[j % n]
                    for j in range(i, i + 3)
                    for row in (profile[0], profile[4], internal[0], internal[4])
                ]
            )
    for end in (0, 1):
        contour = profile[-1] if end else profile[0]
        if not end and half:
            mesh(contour, [tuple(reversed(range(n)))], "K5a3528")
            continue
        last = (
            internal[0 if end else 4]
            if bore
            else [V((0.047 * r, 0.083 * r, h if end else 0))] * n
        )
        rings = [contour]
        tones = [tone(col, 1.21)]
        for j in range(checks):
            u = (j + 0.5) / checks
            for a0, ink0 in [
                (u - 0.057 / checks, "edb871"),
                (u, "a55d36"),
                (u + 0.067 / checks, "d28349"),
            ]:
                row0 = []
                for i, p in enumerate(contour):
                    t = a0 + 0.081 * sin(2 * theta[i] + 0.813 * j) * sin(u * P) / checks
                    row0.append(p.lerp(last[i], t))
                rings.append(row0)
                tones.append(tone(ink0, 1.017 - u * 0.261))
        if bore:
            rings.append(last)
        if bore:
            tones.append("472f26")
        if not end:
            rings = [list(reversed(row0)) for row0 in rings]
        # Keep only the innermost disk. The outside already meets living bark.
        first = len(source.model.active.v)
        skin(rings, "Bdfad6f", cap=False)
        local_tint(
            [tone(c, 1 + 0.042 * cos(j * 2.439)) for c in tones for j in range(n)],
            first,
        )
        if not bore:
            mesh(rings[-1], [tuple(range(n))], "B78452c")
        if end:
            for i in range(3):
                j = (i * 7 + 3) % n
                line = [contour[j], contour[j].lerp(last[j], spread(0.136, 0.473))]
                tube(line, [0.021 * r, 0.004 * r], "70452f", 5)
    if platform:
        collision(profile[0] + profile[4])
    elif not bore:
        stem_collider([O, (0, 0, h)], [r, r * 0.969])


def stubble():
    edit(
        "Cut the spruce stump flat for a usable landing surface. Followed the irregular bark outline with nine eccentric growth rings and three radial checks. A low root fans out towards the sawdust and chips."
    )
    bole(0.693, 0.756, "8c5135", half=True, checks=9, platform=True)
    landing((0, 0, 0.756), 0.306)
    with at(O, None, (1, 1, 0.43)):
        roots(0.581, "83513a", 6)
    for j in range(17):
        a = spread(-1.921, -0.084)
        p = rad(a, spread(0.841, 1.562), 0.011)
        with at(p, (0.139, -0.116, spread(0, T)), spread(0.068, 0.15)):
            poly(
                [(-1, -0.327), (0.857, -0.374), (0.941, 0.286), (-0.227, 0.45)],
                0,
                0.264,
                vary("Befa752"),
            )


def rotten():
    edit(
        "Scooped the pith out of a weathered stump. Broke the rim into torn splinters, met the old roots with a skirt of moss and rooted a young fern deep inside."
    )
    bole(0.672, 1.164, "684032", True, 0.689, n=24, checks=3)
    roots(0.632, "754029", 7)
    for j in range(17):
        a = 2.399 * j
        p = rad(a, 0.558, 0.836)
        q = p + rad(a, 0.141, spread(0.317, 1.236))
        rough_bark([p, p.lerp(q, 0.591), q], [0.128, 0.093, 0.021], vary("7c4a32"), 6)
        petal(
            p - rad(a, 0.069),
            q + V(Z) * 0.021,
            0.079,
            "b67949",
            rad(a, -1),
            0.046,
            0.324,
        )
    for j in range(6):
        p = rad(2.399 * j, 0.667, 0.411)
        cloud(p, (0.317, 0.288, 0.226), vary("69792d"), order=7, facets=3)
    ell((0, 0, 0.224), (0.549, 0.564, 0.387), "S4a3429", n=11, m=5)
    for i in range(7):
        a = i * 2.399
        p = rad(a, 0.07, 0.513)
        b = rad(a, 0.142, 1.317)
        u = rad(a, 0.411, spread(1.779, 2.043))
        e = rad(a, 0.849, u.z - 0.218)
        tube([p, b, u, e], [0.033, 0.026, 0.018, 0.007], "81a53e", 6)
        for k in range(7):
            t = b.lerp(u, k / 4) if k < 4 else u.lerp(e, (k - 4) / 3)
            for s in sides:
                petal(
                    t,
                    t + rad(a + s * 1.021, spread(0.163, 0.329), 0.071 - k * 0.011),
                    0.078,
                    vary("6f9d3c"),
                )


def hazel():
    edit(
        "Pollarded a hazel low and let a fan of young copper shoots spring from its collar. Put leaves along the shoots in alternating ranks and dangled pairs of yellow catkins below."
    )
    bole(0.321, 0.357, "91553b", half=True, checks=5)
    with at(O, None, (1, 1, 0.464)):
        roots(0.306, "7c4631", 5)
    for j in range(9):
        a = j * 2.398
        p = rad(a, 0.193, 0.104)
        e = rad(a, spread(0.517, 0.876), spread(1.413, 2.371))
        t = p.lerp(e, 0.39) + rad(a, 0.116, -0.139)
        rough_bark([p, t, e], [0.071, 0.037, 0.014], "915339", 6)
        for k in range(6):
            v = t.lerp(e, k * 0.194)
            d = a + (0.938 if k % 2 else -1.081)
            q = v + rad(d, 0.168, 0.099)
            stick(v, q, 0.014, "7f5c27", 0.007, 5)
            leaf_blade(
                q,
                q + rad(d, 0.228, 0.081),
                0.137,
                vary("6d9a2d", 0.16),
                n=5,
                teeth=0.176,
            )
            leaves(q, rad(d + 0.677, 1, 0.357), 0.184, 0.074, vary("8aac38"), 3)
            if k == 1:
                for side in sides:
                    f = q + rad(d + side * 1.323, 0.071, -0.204)
                    tube([q, f + V(Z) * 0.066, f], [0.013, 0.039, 0.023], "e2ac42", 6)
    flex(0.421, 2.603, 0.122)


def bracket(p, normal, r, col):
    with at(p, axes(normal), r):
        first = len(source.model.active.v)

        def top(a, r, z, i):
            return (
                r * cos(a) * (1 + 0.129 * sin(a * 3)),
                r * 0.611 * sin(a) + 0.164 * r,
                z - 0.111 * sin(3 * a) * r * r,
            )

        turned(
            O,
            [
                (0.316, -0.249),
                (0.791, -0.061),
                (0.993, 0.043),
                (1, 0.167),
                (0.859, 0.22),
                (0.749, 0.28),
                (0.573, 0.317),
                (0.431, 0.34),
                (0.18, 0.39),
            ],
            col,
            13,
            top,
            lambda a, r, z, i: [
                "7d4e33",
                "d6b871",
                "ffde99",
                "f1c171",
                "aa5229",
                "ae632c",
                "cf843d",
                "743c28",
                "8c4c2f",
            ][i],
        )


def polypores():
    edit(
        "Felled a lichen-covered beech and followed each end grain around its changing diameter. Grew overlapping shelves of bracket fungus from one split, alternating russet bands and pale new growth."
    )
    with at((-1.78, 0, 0.536), SIDE):
        bole(0.546, 3.476, "6f4233", n=22, flare=0.076)
    for i in range(8):
        p = V((-1.381 + i * 0.371, -0.429, 0.771 + 0.111 * cos(i * 2.419)))
        n = V((0.047, -0.234, 0.972))
        bracket(p, n, spread(0.223, 0.524), "cf8136")
    for i in range(6):
        p = V((0.263 * sin(i * 3.412) + 0.784, 0.184, 0.983))
        cloud(p, (0.367, 0.273, 0.121), vary("709133"), order=8, facets=3)
    for j, x in enumerate([-0.916, 0.731]):
        p = V((x, 0.393, 0.494))
        q = p + V((0.118, 0.431, 0.149 + 0.067 * j))
        rough_bark([p, q], [0.201, 0.129], "764734", 8)
        stick(q, q + (q - p) * 0.031, 0.103, "dba557", n=8)


def windfall():
    edit(
        "Snapped off a low fork with stringy exposed wood at the heel. Forked again into fine brown twigs that still hold a few fading leaves and scattered broken pieces on the ground."
    )
    path = [
        (-1.842, 0.221, 0.138),
        (-1.041, -0.034, 0.116),
        (-0.347, -0.11, 0.104),
        (0.058, 0.133, 0.093),
        (0.827, 0.047, 0.148),
        (1.483, 0.473, 0.167),
        (2.119, 0.641, 0.091),
    ]
    radii = [0.164, 0.132, 0.114, 0.076, 0.061, 0.03, 0.012]
    rough_bark(path, radii, "7b412c", 9)
    for j in range(5):
        p = V(path[0]) + V((0.066, 0.076 * sin(j * 1.257), 0.076 * cos(j * 1.257)))
        q = p + V((-spread(0.164, 0.439), 0.041 * sin(j), -0.05 * cos(j)))
        stick(p, q, 0.066, "d0914a", 0.008, 5)
    for i in range(5):
        a = (1.347 if i % 2 else -1.119) + 0.111 * i
        p = V(path[i + 1])
        f = p + rad(a, spread(0.59, 1.251), spread(0.0, 0.311))
        b = p.lerp(f, 0.491) + V((0.129, 0.046, -0.06))
        rough_bark([p, b, f], [0.078, 0.043, 0.019], "88503b", 6)
        for k in range(3):
            d = a + k * 2.057
            q = b.lerp(f, k * 0.471)
            t = q + rad(d, 0.377, spread(-0.044, 0.214))
            stick(q, t, 0.024, "9c5732", 0.008, 5)
            if (k + i) % 3 == 0:
                for s in sides:
                    leaf_blade(
                        t,
                        t + rad(d + 0.623 * s, 0.217, -0.044),
                        0.086,
                        vary("ab7223", 0.173),
                        twist=0.62,
                        n=4,
                        teeth=0.14,
                    )


def billets():
    edit(
        "Split the logs lengthwise into wedge-shaped billets with a curved bark side and two pale split faces. Cross-stacked the end courses on a bed of hand-cut pieces, with axe marks in the cut grain."
    )
    stack = []
    for layer in range(4):
        turn = layer in (1, 3)
        count = (6, 6, 6, 5)[layer]
        with at((0, 0, layer * 0.2023), (0, 0, P / 2 if turn else 0)):
            for j, y in enumerate(row(count, 0.23)):
                length = spread(1.103, 1.409) - 0.064 * layer
                with at((spread(-0.101, 0.057), y, 0.1014), SIDE):
                    radius = spread(0.107, 0.1145)
                    turn0 = P if (j + layer) % 2 else 0
                    # A half-round billet alternates cut face up and down.
                    points = [
                        (radius * cos(t * P / 7), 0.208 * sin(t * P / 7) - 0.104)
                        for t in range(8)
                    ]
                    if turn0:
                        points = [(-x, -y0) for x, y0 in points]
                    for k in range(8):
                        a = points[k]
                        b = points[(k + 1) % 8]
                        pts = [
                            (*a, -length * 0.5),
                            (*b, -length * 0.5),
                            (*b, length * 0.5),
                            (*a, length * 0.5),
                        ]
                        mesh(
                            pts,
                            [(0, 1, 2, 3)],
                            vary("K80431f") if k < 7 else vary("Becac58"),
                        )
                    for s in sides:
                        cap = [(*p, length * 0.5 * s) for p in points]
                        mesh(cap, [tuple(range(8))[::s]], vary("Bdfa566"))
                        if layer in (0, 3):
                            stack.extend(
                                source.model.world(cap[j]) for j in (0, 3, 4, 7)
                            )
                        with at(
                            (0.006, (0.097 if turn0 else -0.097), s * length * 0.5)
                        ):
                            for k in range(2):
                                path = []
                                for i in range(8):
                                    d = i * P / 7
                                    path.append(
                                        (
                                            0.036 * (1 + k) * cos(d),
                                            0.069
                                            * (k + 1)
                                            * sin(d)
                                            * (-1 if turn0 else 1),
                                            0.001 * s,
                                        )
                                    )
                                tube(path, 0.006, "995327", 4)
    collision(stack)


def hollow_log():
    edit(
        "Bored through the full length of an old oak, including both visible annular cuts. Split the collision shape into thin segments around the bore so small animals can pass through. Added a green moss cap and bracket fungi."
    )
    with at((-2.487, 0, 0.906), SIDE):
        bole(0.91, 4.974, "74442e", bore=0.711, flare=0.081, checks=4, n=26)
    for key, x in [("Tunnel", 0), ("TunnelIn", -2.487), ("TunnelOut", 2.487)]:
        socket(key, (x, 0, 0.906))
    note(bore_radius=0.557)
    for i, x in enumerate(row(7, 0.519)):
        cloud(
            (x, 0.081 * cos(i * 2.496), 1.716),
            (0.553, 0.609, 0.184),
            vary("619239"),
            order=9,
            facets=4,
        )
        if i % 3 == 1:
            bunch((x, 0.0, 1.814), 0.269, 0.261, "80a531", 7)
    for i in range(5):
        bracket(
            (0.736 + 0.246 * i, -0.774, 1.162 + 0.116 * sin(2.47 * i)),
            (0.134, -0.279, 0.952),
            spread(0.234, 0.362),
            "b25721",
        )
    for a in (0.079, 2.671):
        p = V((-1.273, 0.712 * cos(a), 1.213))
        q = p + V((0.316, 0.414 * cos(a), 0.316))
        rough_bark([p, q], [0.221, 0.181], "966043", 8)


def fallen_roots():
    edit(
        "Tore a soil plate from the ground behind a leaning snag. Curved the anchor roots through clods of earth and split off narrower pale tips. A broken branch props the trunk above the soil."
    )
    path = [
        (-1.533, 0, 1.074),
        (-0.973, 0.081, 0.929),
        (0.213, 0.07, 0.731),
        (2.913, -0.086, 0.451),
    ]
    tree_core(path, [0.764, 0.61, 0.514, 0.397], "855135", 12, 0, 3)
    with at(path[0], axes((-0.766, 0.092, 0.414))):
        start = len(source.model.active.v)
        ell(O, (1.41, 1.344, 0.387), "S60432b", n=13, m=5, q=0.713)
        plate = source.model.active.v[start:]
        for i in range(13):
            a = T * i / 13
            p = rad(a, 0.338, 0.066)
            k = rad(a + 0.195, 1.003, 0.367)
            f = rad(a, spread(1.377, 1.986), spread(0.273, 0.577))
            rough_bark([p, k, f], [0.203, 0.144, 0.059], "7a412b", 7)
            for s in sides:
                t = k.lerp(f, 0.736)
                e = t + rad(a + 1.329 * s, 0.381, 0.231)
                rough_bark(
                    [t, t.lerp(e, 0.497) - V(Z) * 0.113, e],
                    [0.087, 0.057, 0.011],
                    "a37144",
                    6,
                )
            chips(k, (0.336, 0.324, 0.183), vary("563a27"))
    collision(plate)
    p = V(path[-1])
    with at(p, axes((1, -0.09, -0.131))):
        for j in range(11):
            a = T * j / 11
            p0 = rad(a, 0.329, -0.178)
            q = rad(a, 0.421, spread(0.187, 0.783))
            stick(p0, q, 0.104, "79442c", 0.019, 6)
            petal(p0 * 0.847, q + V(Z) * 0.049, 0.057, "dea457", rad(a, -1))
    rough_bark(
        [(0.891, 0.0, 0.566), (1.274, -0.618, 0.548), (1.194, -0.947, -0.039)],
        [0.211, 0.163, 0.107],
        "80563c",
        7,
    )
