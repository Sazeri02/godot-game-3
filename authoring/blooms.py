"""Meadow botany at driving distance. Early spring to midsummer."""

from growth import *


def ray_petal(
    angle,
    length,
    w,
    depth,
    reach,
    base,
    tip,
    rise=0.034,
    dip=0.146,
    bias=0,
    wide=0.09,
    crimp=0,
):
    """A cup-shaped petal with a pinched heel and a variable, rolled lip."""
    rings = []
    colors = []
    with at((0, 0, 0), (0, 0, angle)):
        for i, t in enumerate((0, 0.296, 0.619, 0.887, 1)):
            width = w * (0.098, 0.655, 1, 0.914, wide)[i]
            h = reach * t - dip * length * sin(P * t)
            thick = depth * (0.822, 0.971, 0.912, 0.761, 0.41)[i]
            row = []
            for side, dz in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                crinkle = crimp * side**2 * max(0, 3 * t - 2)
                row.append(
                    (
                        t * length + crinkle,
                        side * width + bias * t * t,
                        h + thick * dz + (rise * width if side else 0),
                    )
                )
                color = mix(base, tip, t)
                colors.append(tone(color, 1 + 0.037 * side + 0.093 * dz))
            rings.append(row)
        start = len(source.model.active.v)
        skin(rings, base)
        local_tint(colors + colors[:4] + colors[-4:], start)


def stems(p, q, d, r, c="6f9d3f"):
    p, q = V(p), V(q)
    b = p.lerp(q, 0.44) + V(d)
    f = p.lerp(q, 0.774) + V(d) * 0.613
    tube([p, b, f, q], [r * 1.199, r, r * 0.845, r * 0.721], c, 6)
    return b, f


def daisies():
    edit(
        "Scattered daisies at three stages of opening, with low notched leaves, cream margins and a cup of ochre pollen in each white flower. One half-closed bud sits below the taller blooms."
    )
    for i in range(7):
        a = i * 2.399
        p = rad(a, 0.106 + 0.051 * i, -0.012)
        e = p + rad(a, 0.122, 0.523 + spread(-0.184, 0.071))
        b, u = stems(p, e, rad(a + 1.744, 0.046), 0.012)
        for j in range(4):
            d = a + j * 1.73
            start = p.lerp(b, 0.311 * j)
            leaf_blade(
                start,
                start + rad(d, 0.196, 0.081 + 0.041 * j),
                0.036,
                vary("478939"),
                n=4,
                teeth=0.293,
            )
        orient = rad(a, 0.304 + 0.179 * sin(i), 0.884)
        with at(e, axes(orient), spread(0.857, 1.159)):
            ell((0, 0, -0.007), (0.039, 0.039, 0.024), "579037", n=7, m=3)
            ell((0, 0, 0.013), (0.053, 0.053, 0.028), "e4a014", n=10, m=4)
            for j in range(7):
                pos = rad(j * 2.399, 0.013 * sqrt(j), 0.037 - 0.0013 * j)
                ell(pos, (0.013, 0.013, 0.011), vary("ffcd33"), n=5, m=3)
            for j in range(13):
                d = T * j / 13 + 0.078 * sin(j * 5)
                f = 0.31 if i == 3 else 1
                ray_petal(
                    d,
                    spread(0.118, 0.158) * f,
                    0.023,
                    0.0045,
                    spread(-0.013, 0.036) + (0.103 if i == 3 else 0),
                    "f6cd82",
                    "fff9ea",
                    0.157,
                    0.079,
                    0.014,
                    0.476,
                )
    flex(0.034, 0.621, 0.059)


def sunflower():
    edit(
        "Nodded a heavy sunflower over a stout, crooked stalk. Spiralled ripe seeds out of a dark centre, with a second fringe of amber petals and folded green bracts under the head. Bowed broad leaves under their own weight."
    )
    base = V((0, 0, -0.024))
    path = [
        base,
        (-0.071, 0.068, 0.426),
        (0.011, 0.116, 1.018),
        (-0.033, 0.084, 1.523),
        (0.011, 0.039, 1.877),
        (0.076, -0.036, 1.96),
        (0.104, -0.155, 1.984),
    ]
    tube(path, [0.054, 0.051, 0.048, 0.044, 0.038, 0.037, 0.052], "68922d", 8)
    for j in range(7):
        a = j * 2.399 + 0.336
        start = axis_at(path, 0.302 + 0.207 * j)
        mid = start + rad(a, 0.192, 0.107)
        stick(start, mid, 0.022, "739433", 0.013, 6)
        with at(mid, (0, 0.124, a), 1.103 - 0.072 * j):
            end = V((0.471, 0.024, -0.229))
            leaf_blade(
                O,
                end,
                0.22,
                vary("528b32", 0.126),
                n=7,
                camber=0.363,
                teeth=0.121,
                fold=0.24,
                twist=0.411,
            )
            for s in sides:
                petal(O, (0.076, s * 0.124, 0.042), 0.087, "5f902c", Z, 0.136, 0.23)
    with at(path[-1], axes((0.192, -1, 0.399))):
        ell((0, 0, -0.027), (0.297, 0.296, 0.093), "65882a", n=17, m=6)
        ell((0, 0, 0.018), (0.269, 0.269, 0.089), "652f22", n=18, m=6)
        for i in range(25):
            d = T * i / 25
            if i % 2 == 1:
                petal(
                    rad(d, 0.147, -0.079),
                    rad(d, 0.409, -0.131),
                    0.083,
                    vary("689532"),
                    Z,
                    -0.112,
                    0.238,
                )
            ray_petal(
                d,
                spread(0.398, 0.517),
                0.079,
                0.013,
                spread(-0.103, 0.038),
                vary("da5e08"),
                "ffc228",
                0.233,
                0.04,
                0.048,
                0.126,
            )
        for j in range(17):
            a = T * j / 17 + 0.161
            ray_petal(
                a,
                0.454,
                0.072,
                0.012,
                spread(0.032, 0.159),
                "c4560e",
                vary("ffe34c"),
                0.247,
                0.041,
                -0.023,
                0.123,
            )
        # Sunflower phyllotaxis with a warm ring of opening disc florets.
        for j in range(151):
            t = sqrt(j / 151)
            r = 0.252 * t
            p = rad(j * P * (3 - sqrt(5)), r, 0.013 + 0.093 * sqrt(1 - 0.86 * t * t))
            color = mix("492328", "a95519", t**2.64)
            if t > 0.902:
                color = mix("bf6321", "fda82c", 0.236 + 0.72 * cos(j * 4.7) ** 2)
            ell(
                p,
                (0.019, 0.016, 0.024),
                vary(color, 0.145),
                (0, 0.438 * t, 2.399 * j),
                n=6,
                m=3,
            )
    flex(0.066, 2.436, 0.19)


def poppies():
    edit(
        "Opened thin scarlet cups around a ring of black stamens and a ribbed seed capsule. Staggered the blooms over ragged leaves and curled one unopened bud down towards the ground."
    )
    for i in range(6):
        a = 2.399 * i
        p = rad(a, 0.135 + 0.044 * i, -0.013)
        e = p + rad(a, 0.108, 0.738 + 0.119 * sin(4.14 * i))
        b, u = stems(p, e, rad(a + 1.317, 0.066), 0.011, "6f9137")
        for k in range(3):
            start = p.lerp(b, 0.378 * k)
            d = a + k * 2.39
            with at(start, (0.015, -0.753, d)):
                petal(O, (0.346, 0, 0.011), 0.037, "4d843d")
                for n in range(3):
                    x = 0.057 + 0.071 * n
                    z = 0.04463 * x / 0.19722 if n < 2 else 0.04422
                    for s in sides:
                        petal(
                            (x, 0, z),
                            (0.124 + x, s * (0.087 - 0.014 * n), 0.036),
                            0.031,
                            vary("56853a"),
                        )
        if i == 2:
            tube(
                [
                    e,
                    e + rad(a, 0.052, 0.089),
                    e + rad(a, 0.129, 0.092),
                    e + rad(a, 0.145, 0.047),
                ],
                0.009,
                "789737",
                6,
            )
            ell(e + rad(a, 0.146, 0.008), (0.043, 0.041, 0.062), "90a637", n=8, m=4)
            continue
        with at(
            e, axes(rad(a, 0.213 + 0.349 * sin(i * 4.112), 1)), spread(0.796, 1.086)
        ):
            ell(O, (0.042, 0.042, 0.021), "414128", n=8, m=4)
            for j in range(5):
                angle = T * j / 5 + i * 0.96
                with at(O, (0, 0, angle)):
                    # Ruffled upper edge and dark blotch at the foot.
                    shade = vary("fa3720")
                    edge = spread(0.124, 0.166)
                    high = 0.086 + (j % 2) * 0.039
                    profile = [
                        (0.006, 0.011),
                        (0.031, 0.04),
                        (0.093, 0.089),
                        (0.146, 0.129),
                        (0.156, 0.082),
                    ]
                    bands = []
                    tint = []
                    for n, (x, w) in enumerate(profile):
                        t = n / 4
                        ring = []
                        for ca, sa in circle(10):
                            z = (
                                high * t**1.46
                                + 0.007 * sa
                                + 0.023 * ca * ca * t
                                + 0.018 * t * t * sin(ca * 4 + j)
                            )
                            ring.append(
                                (
                                    x * edge / 0.147 - 0.056 * ca * ca * t,
                                    ca * w + 0.017 * t,
                                    z,
                                )
                            )
                            tint.append(
                                tone(
                                    mix("4a101e", shade, min(1, t * 1.613)),
                                    0.927 + 0.113 * sa + 0.143 * t,
                                )
                            )
                        bands.append(ring)
                    k0 = len(source.model.active.v)
                    skin(bands, shade)
                    local_tint(tint + tint[:10] + tint[-10:], k0)
                    petal(
                        (0.0, 0, 0.014),
                        (0.079, 0, 0.046),
                        0.034,
                        "4c1625",
                        camber=-0.089,
                    )
            for j in range(13):
                d = T * j / 13
                q = rad(d, 0.049, 0.063 + spread(-0.009, 0.011))
                stick(O, q, 0.004, "392131", n=4)
                ell(q, 0.0083, "3b2530", n=5, m=3)
            turned(
                (0.0, 0, 0.033),
                [(0.014, -0.022), (0.031, 0.021), (0.017, 0.042), (0.029, 0.051)],
                "779735",
                10,
                lambda d, r, z, k: rad(d, r * (1 + 0.093 * cos(5 * d)), z),
            )
            star((0, 0, 0.086), 0.028, "c0bd65", 0.006, 7, 0.519, Z)
    flex(0.039, 0.996, 0.077)


def rose_stem():
    edit(
        "Spiralled a vermilion garden rose from a tight inner curl to open, turned-back petals with warm peach rims. Added prickles, five-part serrated leaves and a side bud still caught between its sepals."
    )
    p = V((0.095, 0.015, 0.846))
    path = [
        (0, 0, -0.018),
        (-0.057, 0.027, 0.23),
        (-0.008, 0.042, 0.481),
        (0.052, -0.014, 0.632),
        p,
    ]
    tube(path, [0.023, 0.021, 0.017, 0.016, 0.014], "668138", 8)
    for i in range(10):
        h = 0.073 + i * 0.061
        t = axis_at(path, h)
        a = 2.343 * i
        stick(t, t + rad(a, 0.058, -0.034), 0.019, "ab4731", 0.003, 6)
        if i % 3 == 0 and i < 8:
            d = a + 0.846
            mid = t + rad(d, 0.184, 0.137)
            stick(t, mid, 0.008, "718339", n=5)
            for j in range(5):
                ang = d + (j - 2) * 0.973
                end = mid + rad(ang, 0.194 - 0.021 * abs(j - 2), 0.062)
                leaf_blade(
                    mid,
                    end,
                    0.071,
                    vary("3b7b3a"),
                    twist=spread(-0.211, 0.216),
                    n=8,
                    teeth=0.218,
                )
    bud = V((-0.176, 0.076, 0.734))
    b = V(path[2]).lerp(bud, 0.523) - V((0.056, 0, 0.049))
    tube([path[2], b, bud], [0.014, 0.011, 0.01], "568238", 6)
    ell(bud, (0.058, 0.054, 0.102), "d52b43", (0, -0.223, 0), n=9, m=5)
    for i in range(5):
        petal(
            bud - V(Z) * 0.068,
            bud + rad(i * T / 5, 0.081, 0.073),
            0.039,
            "608d38",
            rad(i * T / 5),
            0.21,
        )
    with at(p, axes((0.248, -0.557, 0.721))):
        ell(O, (0.054, 0.051, 0.044), "627e30", n=9, m=5)
        for j in range(6):
            petal(
                (0, 0, -0.02), rad(T * j / 6, 0.181, 0.031), 0.034, "538331", Z, -0.147
            )
        for k in range(26):
            t = k / 25
            a = k * 2.399
            height = 0.123 + 0.117 * t + 0.012 * cos(k * 4.1)
            radius = 0.189 * (1 - t) ** 1.49 + 0.019
            width = 0.498 * radius + 0.026
            with at(rad(a, 0.037 * (1 - t), 0.014 * k / 25), (0, 0, a)):
                rings = []
                col = []
                red0 = mix("c72e41", "930f30", t)
                pink0 = mix("ff9581", "e03745", sqrt(t))
                for l in range(7):
                    u = l / 6
                    centre = V(
                        (
                            radius * (0.762 * u**0.611 + 0.266 * u**4),
                            width * 0.744 * u * u,
                            height * (u + 0.126 * sin(P * u)),
                        )
                    )
                    section = []
                    for j, (x, y) in enumerate(circle(10)):
                        f = width * (0.176 + sin(P * 0.674 * u) ** 0.654)
                        side = f * y
                        r = 0.009 * x * (1 - 0.592 * u)
                        curl = 0.462 * y * y * f
                        z = -0.279 * f * y * y * u + 0.027 * f * sin(4 * y) * u
                        section.append(centre + V((r - curl, side, z)))
                        col.append(
                            tone(mix(red0, pink0, u**2), 1 + 0.062 * y + 0.047 * x)
                        )
                    rings.append(section)
                k0 = len(source.model.active.v)
                skin(rings, red0)
                local_tint(col + col[:10] + col[-10:], k0)
    flex(0.066, 1.123, 0.064)


def cup(
    a,
    r,
    h,
    w,
    base,
    edge,
    roll=0.193,
    opening=1,
    sharp=0.463,
    n=8,
    twist=0.173,
    mid=None,
):
    """Convex outer surface folded towards the flower axis with an interior return."""
    with at(O, (0, 0, a)):
        rings = []
        inks = []
        for t in (0, 0.197, 0.46, 0.706, 0.916, 1):
            cen = r * (t * opening + sin(t * P) * roll)
            dz = h * t
            row = []
            width = w * max(0.061, (sin(P * t) ** sharp if t < 0.997 else 0.116))
            tint = mix(base, edge, t**1.187)
            for u, v in circle(n):
                x = cen - 0.487 * v * v * width + 0.047 * u * w
                y = v * width + w * twist * t * t
                row.append((x, y, dz - v * v * h * 0.081 * t))
                col = tint
                if mid:
                    col = mix(col, mid, abs(v) ** 4 * t)
                inks.append(tone(col, 1 + 0.121 * u + 0.088 * sin(t * P + 0.381 * v)))
            rings.append(row)
        k0 = len(source.model.active.v)
        skin(rings, base)
        local_tint(inks + inks[:n] + inks[-n:], k0)


def tulips():
    edit(
        "Turned the tulips into long tapering cups with two interleaved sets of petals. A late peach bud leans away from two striped scarlet flowers. Wax-green leaves twist out from ground level."
    )
    for i, (x, y, z, a, c, t) in enumerate(
        [
            (-0.291, -0.053, 0.444, 0.463, "c41e35", "ff654b"),
            (0.042, 0.291, 0.547, 1.971, "cd2851", "ff8564"),
            (0.214, -0.137, 0.373, -0.476, "e88a33", "ffc27b"),
            (-0.065, -0.257, 0.478, 2.344, "ca2148", "f24a46"),
            (0.28, 0.197, 0.506, 0.542, "ffac26", "ffe267"),
        ]
    ):
        p = V((x, y, -0.014))
        e = p + rad(a, 0.091, z)
        b, f = stems(p, e, rad(a + 2.111, 0.034), 0.018, "57953d")
        for k in range(3):
            d = a + k * 2.23
            end = p + rad(d, 0.163 + 0.063 * k, z * (1 - 0.113 * k))
            leaf_blade(
                p,
                end,
                0.084,
                vary("478354"),
                rad(d, -1, 0.338),
                -0.136,
                0.468,
                n=5,
                roundness=0.96,
                twist=spread(-0.834, 0.642),
            )
        with at(e, axes(rad(a, 0.219, 1)), spread(0.879, 1.042)):
            ell(O, (0.039, 0.039, 0.046), "8da137", n=7, m=4)
            for j in range(6):
                k = j % 2
                u = T * j / 6
                cup(
                    u,
                    0.102 - 0.022 * k,
                    0.224 - 0.021 * k,
                    0.096 - 0.016 * k,
                    c,
                    t,
                    0.617,
                    0.834 if i != 2 else 0.38,
                    0.391,
                    8,
                    0.346,
                    "fff0c1" if i < 2 else None,
                )
                if k == 1:
                    stick(O, rad(u, 0.041, 0.149), 0.006, "edbd42", n=5)
                    ell(rad(u, 0.041, 0.153), (0.008, 0.008, 0.021), "643431", n=6, m=3)
    flex(0, 0.798, 0.067)


def narcissus():
    edit(
        "Bent each daffodil neck to one side. Opened fluted orange trumpets into six pale, pointed petals and tucked a dry paper sheath behind the flower. Upright sword leaves rise directly from the bulbs."
    )
    for i in range(4):
        a = 2.398 * i - 1.743
        p = rad(a, 0.079 + i * 0.045, -0.019)
        h = spread(0.444, 0.688)
        f = p + rad(a, 0.063, h)
        d = a + spread(-0.553, 0.264)
        e = f + rad(d, 0.096, 0.034)
        tube(
            [p, p.lerp(f, 0.441) - rad(a, 0.033), f - V(Z) * 0.043, f, e],
            [0.015, 0.014, 0.011, 0.011, 0.009],
            "739c34",
            6,
        )
        leaf_blade(
            f - V(Z) * 0.058,
            f + rad(d + 2.93, 0.064, 0.068),
            0.03,
            "c6ac69",
            Z,
            0.21,
            twist=0.91,
        )
        for j in range(5):
            t = j * 2.37 + i
            end = p + rad(t, spread(0.098, 0.272), spread(0.311, 0.573))
            leaf_blade(
                p,
                end,
                0.032,
                vary("5a943d"),
                rad(t, -1, 0.143),
                -0.174,
                0.423,
                n=4,
                tip=0.236,
                twist=0.377,
            )
        with at(e, axes(rad(d, 1, spread(0.026, 0.397))), spread(0.81, 1.113)):
            for j in range(6):
                u = T * j / 6
                ray_petal(
                    u,
                    0.169 - 0.012 * (j % 2),
                    0.078,
                    0.009,
                    0.026 + 0.057 * (j % 2),
                    "f3b424",
                    vary("fff68a", 0.057),
                    0.247,
                    0.161,
                    0.013,
                )
            trumpet(O, Z, 0.086, 0.133, "ffac15", "b5410f", 0.181, 8, 0.678, 0.097)
            for j in range(5):
                d = T * j / 5
                t = rad(d, 0.024, 0.109)
                stick((0, 0, 0.026), t, 0.004, "fff188", n=4)
                ell(t, 0.01, "fff882", n=5, m=3)
    flex(0, 0.817, 0.063)


def crocus():
    edit(
        "Gathered violet and ivory crocuses into a tight early-spring drift, with pale tubes, contrasting saffron stigmas and striped narrow leaves. Open blooms face up, while the late buds stay pinched."
    )
    for j in range(8):
        a = j * 2.399
        p = rad(a, 0.056 + 0.034 * j, -0.012)
        e = p + rad(a, spread(0.027, 0.117), spread(0.083, 0.186))
        stick(p, e, 0.017, "e8da9f", 0.022, 6)
        for i in range(5):
            u = i * 2.17 + a
            t = p + rad(u, spread(0.118, 0.239), spread(0.14, 0.311))
            leaf_blade(
                p,
                t,
                0.016,
                vary("28683a"),
                rad(u, -1, 0.837),
                -0.138,
                0.322,
                n=3,
                roundness=0.434,
            )
            if i == 1:
                tube(
                    [p, p.lerp(t, 0.466) + rad(u, 0.048, -0.017), t],
                    [0.003, 0.004, 0.001],
                    "bdd597",
                    4,
                )
        with at(e, axes(rad(a, 0.391, 1)), spread(0.921, 1.193)):
            light = j in (0, 3, 5)
            late = j in (3, 7)
            for i in range(6):
                u = T * i / 6
                cup(
                    u,
                    0.096,
                    0.173 + 0.011 * (i % 2),
                    0.063,
                    "aa8dca" if light else "593b87",
                    "fffbee" if light else "b37add",
                    0.194,
                    0.287 if late else 1.042,
                    0.479,
                    6,
                    0.147,
                    "7251ad",
                )
            for i in range(3):
                t = rad(T * i / 3, 0.026, 0.142)
                stick(O, t, 0.005, "ef940e", n=5)
                stick(t, t + rad(T * i / 3, 0.021, 0.036), 0.013, "ffaf1c", 0.007, 5)
    flex(0, 0.431, 0.032)


def lupines():
    edit(
        "Stacked pea flowers in whorls along tapering indigo spires, opening from the foot upwards. Pulled the leaves down the stems and spread seven fingers radially from each stalk."
    )
    for j in range(3):
        a = 2.399 * j
        p = rad(a, 0.226, -0.017)
        t = p + rad(a, 0.112, 1.266 - 0.154 * j)
        b, f = stems(p, t, rad(a + 2.097, 0.037), 0.022)
        for k in range(5):
            d = a + k * 2.343
            root = p.lerp(b, k * 0.183)
            end = root + rad(d, 0.262, 0.146)
            stick(root, end, 0.009, "527934", n=5)
            for l in range(7):
                dir = T * l / 7
                petal(
                    end,
                    end + rad(dir, spread(0.137, 0.206), spread(-0.044, 0.047)),
                    0.043,
                    vary("4e9049"),
                    Z,
                    0.218,
                )
        for k in range(29):
            u = k / 29
            point = b.lerp(f, u * 2) if u < 0.5 else f.lerp(t, 2 * u - 1)
            dir = 2.399 * k
            color = mix(["4d37a3", "762d9d", "47379b"][j], "ebafce", u**1.537)
            with at(point, (0, -0.073 - u * 0.525, dir), 0.142 * (1 - 0.486 * u)):
                petal(O, (0.993, 0, 0.277), 0.411, color, Z, -0.071, 0.59)
                for s in sides:
                    petal(
                        O,
                        (0.814, 0.288 * s, 0.584),
                        0.358,
                        tone(color, 1.212),
                        Y,
                        0.053,
                        0.536,
                    )
                leaf_blade(
                    O,
                    (0.361, 0, 1.094),
                    0.493,
                    vary(mix(color, "f8d4e3", 0.425)),
                    X,
                    -0.089,
                    0.568,
                    3,
                    0.749,
                    0.21,
                )
                petal(
                    (0.189, 0, 0.236),
                    (0.678, 0, 0.651),
                    0.202,
                    "ffe9ca",
                    Z,
                    0.066,
                    0.319,
                )
        ell(t, (0.047, 0.048, 0.067), "e197cc", n=7, m=4)
    flex(0.042, 1.433, 0.12)


def bluebells():
    edit(
        "Curved all the bluebells on a stalk to one side as the bells get heavier. The rolled lips reveal pale anthers. Unopened buds at the tip follow the curve away from the broad, flat leaves."
    )
    for j in range(4):
        a = 2.4 * j
        p = rad(a, 0.162 + j * 0.032, -0.014)
        d = -1.212 + j * 0.59
        f = p + rad(d, 0.024, 0.452 + 0.061 * j)
        path = [
            p,
            p.lerp(f, 0.42) - rad(d, 0.058),
            f,
            f + rad(d, 0.084, 0.099),
            f + rad(d, 0.193, 0.123),
            f + rad(d, 0.276, 0.068),
        ]
        tube(path, [0.018, 0.016, 0.012, 0.011, 0.009, 0.006], "5f873d", 6)
        for i in range(5):
            u = a + i * 2.233
            q = p + rad(u, spread(0.19, 0.396), spread(0.123, 0.44))
            leaf_blade(
                p,
                q,
                0.054,
                vary("458839"),
                rad(u, -0.716, 0.548),
                -0.286,
                0.211,
                5,
                0.724,
                0.057,
                0.128,
            )
        for i in range(6):
            k = 1 + (i + 1) // 2
            root = V(path[k]).lerp(V(path[k + 1]), 0.867 if i % 2 == 0 else 0.339)
            direction = d + (0.638 if i % 2 else -0.813)
            mid = root + rad(direction, 0.061, 0.031)
            end = mid + rad(direction, 0.031, -0.072)
            tube([root, mid, end], [0.008, 0.007, 0.005], "618f3d", 5)
            if i == 5:
                ell(
                    end,
                    (0.036, 0.036, 0.064),
                    "808ec9",
                    rot=(0.147, 0.257, d),
                    n=7,
                    m=4,
                )
                continue
            v = rad(direction, 0.331 + 0.134 * i, -1)
            with at(end, axes(v), 1 - 0.062 * i):
                trumpet(
                    O, Z, 0.067, 0.144, vary("4865d9"), "bdd5fa", 0.211, 6, 0.621, 0.159
                )
                for k in range(4):
                    e = rad(T * k / 4, 0.019, 0.133)
                    stick((0, 0, 0.019), e, 0.0033, "d7e5ff", n=4)
                    ell(e, 0.0074, "ffe5b1", n=5, m=3)
        ell(path[-1], (0.016, 0.016, 0.033), "879cbc", n=7, m=4)
    flex(0.051, 0.729, 0.059)


def foxgloves():
    edit(
        "Hung graduated bells with a lower landing lip from one face of two foxglove spires. Painted a cream throat with irregular wine-coloured spots, tapered the unopened buds and gathered the downy leaves in a ground rosette."
    )
    for j, a in enumerate((-2.412, 0.543)):
        p = rad(a, 0.242, -0.023)
        q = p + rad(a, 0.11, 1.36 + 0.264 * j)
        b, f = stems(p, q, rad(a + 0.677, 0.052), 0.027, "779333")
        for i in range(11):
            u = i * 2.449
            end = p + rad(u, 0.411 - 0.016 * i, spread(0.057, 0.413))
            leaf_blade(
                p,
                end,
                0.116,
                vary("4c8545"),
                n=6,
                teeth=0.14,
                roundness=0.622,
                camber=0.267,
                twist=0.281,
            )
        for i in range(16):
            u = i / 16
            d = -1.333 + 1.341 * sin(i * 2.324 + j) + 0.761 * j
            pos = b.lerp(f, u * 1.781) if u <= 0.561 else f.lerp(q, (u - 0.561) / 0.439)
            start = pos + rad(d, 0.073 - 0.026 * u, 0.018)
            stick(pos, start, 0.014, "709039", 0.009, 5)
            if i > 11:
                ell(
                    start,
                    (0.053, 0.043, 0.082),
                    mix("c6648c", "a1ae48", (i - 11) / 4),
                    (0, 0.737, d),
                    n=7,
                    m=4,
                )
                continue
            with at(start, (0, 0.534, d), 0.149 * (1 - 0.511 * u)):
                # Local X follows the sloping tube, local Z points to the roof.
                profile = [
                    (0.0, 0.184),
                    (0.476, 0.481),
                    (1.192, 0.531),
                    (1.339, 0.542),
                    (1.339, 0.461),
                    (0.989, 0.427),
                    (0.379, 0.271),
                ]
                rings = []
                inks = []
                col = mix("be2664" if j else "c53258", "f780a9", u)
                for k, (x, r) in enumerate(profile):
                    section = []
                    for y, z in circle(10):
                        extend = 0.273 * max(0, -z) ** 2 * max(0, (x - 1) * 3)
                        flared = 0.097 * max(0, x - 0.978) * cos(atan2(z, y) * 5)
                        section.append(
                            (x + extend, y * (r + flared), z * (r + flared) - 0.069 * x)
                        )
                        inks.append(
                            mix(
                                col,
                                "ffefd0",
                                (0.083 if k < 3 else 0.623 if k == 3 else 0.917)
                                - 0.071 * z,
                            )
                        )
                    rings.append(section)
                start0 = len(source.model.active.v)
                skin(rings, col)
                local_tint(inks + inks[:10] + inks[-10:], start0)
                for k in range(6):
                    x = 1.062 + 0.109 * (k % 3)
                    y = (-0.193 if k < 3 else 0.183) + spread(-0.103, 0.097)
                    z = -sqrt(0.438**2 - y * y) - 0.069 * x
                    ell((x, y, z), (0.06, 0.056, 0.057), "941a48", n=5, m=3)
    flex(0.033, 1.741, 0.095)


def dandelion():
    from contextlib import nullcontext

    edit(
        "Opened the windward side of the seed head to reveal the tan core. Real stems carry little star-shaped parachutes. The highest seed lifts out as a separate piece at its stem, above deeply notched basal leaves."
    )
    p = V((0, 0, -0.013))
    e = V((0.113, -0.049, 0.548))
    tube(
        [
            p.lerp(e, k / 9) + V((-0.113, 0.051, 0.007)) * sin(k * P / 9)
            for k in range(10)
        ],
        0.017,
        "819c3f",
        7,
    )
    for j in range(8):
        a = j * 2.393
        with at(p, (0, spread(-0.613, -0.22), a), spread(0.744, 1.203)):
            leaf_blade(O, (0.352, 0, -0.03), 0.046, vary("589836"), teeth=0.379, n=7)
            for k in range(3):
                for s in sides:
                    x = 0.101 + 0.073 * k
                    petal(
                        (x, 0, 0.031),
                        (0.004 + x, s * 0.079, 0.046),
                        0.039,
                        vary("4b8c38"),
                    )
    ell(e, 0.067, "deb573", n=12, m=6)
    for i in range(7):
        petal(e, e + rad(T * i / 7, 0.079, -0.138), 0.018, vary("798c38"))
    for i in range(75):
        z = 0.841 - 1.767 * (i - 1) / 74 if i else 1.0
        v = rad(i * 2.4, sqrt(1 - z * z), z)
        if v.x > 0.629 and v.y < 0.391:
            continue
        pos = e + v * 0.054
        if i == 0:
            socket("Seed", pos)
        with part("Seed", pos) if not i else nullcontext():
            with at(pos, axes(v), spread(0.94, 1.046)):
                stick(O, (0, 0, 0.044), 0.009, vary("9b602b"), 0.005, 5)
                stick((0, 0, 0.036), (0, 0, 0.145), 0.0039, "fff7db", 0.0028, 4)
                for j in range(7):
                    d = T * j / 7
                    petal(
                        (0, 0, 0.14),
                        rad(d, 0.054 if i else 0.045, 0.178),
                        0.011,
                        vary("fff8e8", 0.048),
                        Z,
                        -0.071,
                        0.227,
                    )
    note(seed={"node": "Seed", "direction": [0, 1, 0]})
    flex(0.026, 0.799, 0.059)


def edelweiss():
    edit(
        "Spread the downy white bracts in unequal stars. Each star holds a knot of distinct butter-yellow flower heads with recessed centres. A compact silvery rosette sits below the woolly stems."
    )
    for j in range(14):
        d = j * 2.399
        e = rad(d, spread(0.137, 0.29), spread(0.067, 0.239))
        leaf_blade(
            (0, 0, -0.02), e, 0.044, vary("84956e", 0.219), camber=0.218, twist=0.361
        )
    for j in range(3):
        u = j * 2.114
        p = rad(u, 0.038, -0.018)
        q = rad(u, 0.196, 0.287 + 0.069 * j)
        b, f = stems(p, q, rad(u + 0.716, 0.031), 0.017, "acb78e")
        leaves(b, rad(u, 0.337, 0.93), 0.144, 0.032, "b2bf91", 3)
        with at(q, axes(rad(u, 0.533, 0.851)), 1 + j * 0.087):
            for i in range(10):
                d = i * 2.399
                ray_petal(
                    d,
                    spread(0.103, 0.178) - i * 0.004,
                    0.043,
                    0.012,
                    spread(-0.022, 0.078),
                    "afad7b",
                    vary("ffffed", 0.037),
                    0.296,
                    0.07,
                    0.013,
                    0.081,
                )
            for i in range(6):
                d = i * T / 5
                e = rad(d, 0.041 if i != 5 else 0, 0.023 if i != 5 else 0.052)
                stick(O, e, 0.017, "978849", n=6)
                turned(
                    e,
                    [
                        (0.016, -0.014),
                        (0.023, 0.009),
                        (0.022, 0.024),
                        (0.016, 0.027),
                        (0.009, 0.024),
                    ],
                    "c89227",
                    8,
                    shade=lambda a, r, z, i: [
                        "b49157",
                        "dbab43",
                        "ffe773",
                        "ffcf48",
                        "9e6a17",
                    ][i],
                )
                for k in range(3):
                    spot = e + rad(i + 2.094 * k, 0.012, 0.027)
                    ell(spot, (0.009, 0.009, 0.008), vary("eba117"), n=5, m=3)
    flex(0.037, 0.526, 0.035)


def iris():
    edit(
        "Shaped iris standards above three drooping falls. Set a pale yellow beard along each violet blade, with veins running into indigo edges. One spear-like bud remains furled between its leaf sheaths."
    )
    for j in range(3):
        a = j * 2.396
        p = rad(a, 0.261, -0.02)
        tip = p + rad(a, 0.137, 0.713 + 0.116 * j)
        b, f = stems(p, tip, rad(a + 1.772, 0.013), 0.022, "489140")
        for i in range(5):
            u = a + (P if i % 2 else 0) + spread(-0.636, 0.743)
            q = p + rad(u, spread(0.107, 0.379), spread(0.429, 0.876))
            leaf_blade(
                p,
                q,
                0.073,
                vary("4c913e"),
                rad(u, -0.994, 0.177),
                -0.12,
                0.286,
                n=4,
                twist=0.377,
            )
        secondary = f + rad(a + 1.391, 0.211, 0.193)
        stick(b, secondary, 0.019, "709943", 0.013, 5)
        with at(secondary, (0, 0.528, a + 1.391)):
            for i in range(3):
                cup(
                    T * i / 3, 0.044, 0.187, 0.049, "383479", "846ac1", 0.438, 0.28, n=6
                )
                petal(
                    (0, 0, -0.041),
                    rad(T * i / 3, 0.066, 0.107),
                    0.044,
                    "689941",
                    rad(T * i / 3),
                    0.17,
                )
        with at(tip, axes(rad(a, 0.349, 0.941))):
            ell(O, (0.039, 0.04, 0.071), "739942", n=7, m=5)
            for i in range(3):
                d = T * i / 3
                cup(
                    d,
                    0.091,
                    0.248,
                    0.139,
                    "7468ba",
                    "ccb7fb",
                    0.599,
                    0.459,
                    0.617,
                    8,
                    0.19,
                )
                with at(O, (0, 0, d + P / 3)):
                    # Falls arch out flat from the throat and tip down at the rim.
                    rings = []
                    inks = []
                    for k, (x, w, z) in enumerate(
                        [
                            (0.0, 0.014, 0.014),
                            (0.054, 0.044, 0.077),
                            (0.119, 0.066, 0.093),
                            (0.187, 0.104, 0.066),
                            (0.219, 0.109, 0.016),
                            (0.234, 0.077, -0.052),
                            (0.238, 0.016, -0.077),
                        ]
                    ):
                        row = []
                        for y, v in circle(8):
                            row.append(
                                (
                                    x,
                                    y * w,
                                    z
                                    + 0.009 * v
                                    + 0.017 * y * y
                                    + 0.011 * sin(3 * y + k),
                                )
                            )
                            shade = mix(
                                "eedbee",
                                "523798",
                                min(1, abs(y) + max(0.0, (k - 1) / 4.9)),
                            )
                            inks.append(shade)
                        rings.append(row)
                    k0 = len(source.model.active.v)
                    skin(rings, "6436a2")
                    local_tint(inks + inks[:8] + inks[-8:], k0)
                    tube(
                        [
                            (0.019, 0, 0.047),
                            (0.069, 0, 0.089),
                            (0.11, 0, 0.101),
                            (0.153, 0, 0.084),
                        ],
                        [0.012, 0.023, 0.017, 0.006],
                        "ffbe22",
                        6,
                    )
                    ray_petal(
                        0, 0.131, 0.048, 0.012, 0.167, "7769b8", "ac87d2", 0.31, 0.025
                    )
    flex(0.067, 1.218, 0.094)


def clover():
    edit(
        "Laid a low bed of clover on creeping runners. Folded heart-shaped leaves into threes, with one four-leafed sprig. Blushed the lowest florets pink and tipped the newest ones in cream."
    )
    for j in range(7):
        a = 2.399 * j
        p = rad(a, 0.062, -0.012)
        q = rad(a, 0.321 + 0.021 * j, 0.016)
        stick(p, q, 0.012, "6e9236", n=5)
        for k in range(3):
            v = p.lerp(q, 0.291 * (k + 1))
            end = v + rad(a + k * 2.143, 0.148, spread(0.063, 0.199))
            stick(v, end, 0.009, "7d9e3d", 0.006, 5)
            n = 4 if j == 2 and not k else 3
            for i in range(n):
                d = a + T * i / n
                color = vary("50982d", 0.181)
                with at(end, (0, spread(-0.447, 0.064), d)):
                    for side in sides:
                        ray_petal(
                            0.317 * side,
                            0.128,
                            0.039,
                            0.008,
                            0.032,
                            color,
                            tone(color, 0.961),
                            0.14,
                            -0.082,
                            0.003,
                            0.488,
                        )
                        petal(
                            (0.035, 0, 0.013),
                            (0.078, side * 0.039, 0.044),
                            0.012,
                            tone(color, 1.625),
                            Z,
                            0.038,
                        )
        f = q + rad(a, -0.037, spread(0.213, 0.351))
        b = q.lerp(f, 0.542) + rad(a + 0.598, 0.061)
        tube([q, b, f], 0.011, "568733", 5)
        with at(f, (0.043, 0.434, a), spread(0.071, 0.097)):
            color = "fba5af" if j % 3 else "fffade"
            ell(O, (0.68, 0.68, 0.934), tone(color, 0.798), n=8, m=5)
            for k in range(33):
                d = k * 2.399
                lift = k / 33
                start = rad(d, 0.343, -0.616 + lift * 1.274)
                e = rad(d, 0.921 * sqrt(1 - (lift - 0.19) ** 2), -0.696 + lift * 1.946)
                petal(
                    start,
                    e,
                    0.216,
                    mix("c64069" if j % 3 else "ba9055", color, 0.383 + 0.614 * lift),
                    rad(d),
                    -0.157,
                    0.492,
                )
    flex(0.019, 0.442, 0.044)


def snowdrops():
    edit(
        "Dropped white lanterns from bent green stalks below narrow spathes. Three longer outer petals part around a shorter cup, each inner petal marked in green. Paired grey-green leaves rise straight through the snow."
    )
    for j in range(6):
        a = j * 2.426
        p = rad(a, 0.102 + 0.041 * j, -0.019)
        d = spread(-0.516, 0.084) + a
        h = spread(0.337, 0.511)
        b = p + rad(d, 0.028, h)
        path = [
            p,
            p + rad(d, -0.041, h * 0.577),
            b - V(Z) * 0.036,
            b + rad(d, 0.072, 0.028),
            b + rad(d, 0.148, 0.021),
            b + rad(d, 0.173, -0.046),
        ]
        tube(path, 0.009, "6a942e", 6)
        petal(path[2], b + rad(d, 0.132, 0.102), 0.024, "82a637", Z, 0.126)
        for side in sides:
            u = d + side * 1.486
            leaf_blade(
                p,
                p + rad(u, spread(0.104, 0.197), spread(0.239, 0.446)),
                0.043,
                vary("4d8470"),
                rad(u, -1, 0.227),
                -0.091,
                0.303,
                n=4,
                tip=0.237,
                twist=0.451,
            )
        with at(path[-1], axes(rad(d, 0.149, -1)), spread(0.786, 1.112)):
            ell((0, 0, 0.02), (0.034, 0.034, 0.048), "739834", n=8, m=4)
            for k in range(3):
                u = k * T / 3
                cup(
                    u,
                    0.061,
                    0.197,
                    0.071,
                    "b8d9c9",
                    "fffef5",
                    0.277,
                    1.217,
                    0.647,
                    6,
                    0.16,
                )
                cup(
                    u + P / 3,
                    0.038,
                    0.153,
                    0.044,
                    "ffffed",
                    "6db229",
                    0.227,
                    0.874,
                    0.413,
                    6,
                )
    flex(0.018, 0.602, 0.059)
