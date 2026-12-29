"""River crossings. Travel is from -Y to +Y. Level changes happen in the deck."""

from roadbed import *
from masonry import gable_roof, round_window

limestone = "Nd8bd98"
riverstone = "Na99b84"
shadowstone = "N897761"
iron_blue = "31566b"
riveted = "456c79"
oxblood = "a93322"
rust_red = "b65332"
rimwhite = "f8dfaf"


def keystones(r, z, width, depth, c, blocks=17):
    """Radial wedge courses in local xz with a deeper keystone in the crown."""
    for i in range(blocks):
        a, b = (i + 0.019) * P / blocks, (i + 0.981) * P / blocks
        crown = i == blocks // 2
        h = width * (1.219 if crown else 1)
        pts = [
            (cos(t) * v, sin(t) * v + z)
            for t, v in ((a, r), (a, r + h), (b, r + h), (b, r))
        ]
        poly(pts, 0, depth * (1.297 if crown else 1), fleck(c, 0.072), F)


def parapets(r, c, h=0.721, w=0.361, stone=True):
    count = ceil(r.length / 1.029)
    l = r.length / count
    for s in sides:
        x = s * (r.width * 0.5 + w * 0.5)
        box((x, 0, h * 0.437), (w, r.length, h * 1.126), c, 0.029)
        for j, y in enumerate(row(count, l)):
            if stone:
                for q in range(2):
                    y1 = y + l * 0.5 * q
                    if q and j == count - 1:
                        continue
                    box(
                        (x, y1, h * (0.24 + q * 0.478)),
                        (w + 0.036, l - 0.014, 0.456 * h),
                        fleck(c, 0.116),
                        0.012,
                    )
            box(
                (x, y, h + 0.034),
                (w + 0.127, l - 0.013, 0.179),
                fleck(limestone),
                0.026,
            )
        if stone:
            for t in sides:
                box(
                    (x, t * (r.length * 0.5 - l * 0.235), h * 0.712),
                    (w + 0.038, l * 0.46, 0.462 * h),
                    fleck(c),
                    0.013,
                )


def spandrels(r, bays=3, drop=6.931, c=riverstone, belt=limestone, parapet=0.624):
    l = r.length / bays
    rad = l * 0.409
    z = -rad - 1.129
    w = r.width + 0.157
    with at(rot=(0, 0, P * 0.5)):
        box((0, 0, -0.311), (r.length, w + 0.664, 0.601), tone(c, 0.81), 0.017)
        box((0, 0, -0.141), (r.length - 0.005, w + 0.818, 0.216), belt, 0.016)
        for x in row(bays, l):
            with at((x, 0, 0)):
                pts = [(-l * 0.5, -0.405), (l * 0.5, -0.405), (l * 0.5, z)]
                pts.extend(
                    [
                        (rad * cos(j * P / 34), z + rad * sin(j * P / 34))
                        for j in range(35)
                    ]
                )
                pts.append((-l * 0.5, z))
                poly(pts, 0, w, c, F)
                for s in sides:
                    with at((0, s * w * 0.5, 0)):
                        keystones(rad - 0.053, z, 0.446, 0.258, belt, 17)
                        for sign in sides:
                            for i in range(5):
                                low = -0.836 - i * 0.501
                                start = (
                                    sqrt(max(0, (rad + 0.489) ** 2 - (low - z) ** 2))
                                    + 0.127
                                )
                                if start < l * 0.5 - 0.306:
                                    length = min(0.921, l * 0.5 - start - 0.173)
                                    with at(
                                        (sign * (start + length * 0.5), s * 0.016, low)
                                    ):
                                        box(
                                            O,
                                            (length, 0.043, 0.277),
                                            fleck(c, 0.119),
                                            0.009,
                                        )
        for i in range(bays + 1):
            center = i > 0 and i < bays
            x = l * (i - bays / 2)
            width = (l - 2 * rad) * (1 if center else 0.5)
            x = x if center else x + (0.5 * width if i == 0 else -0.5 * width)
            with at((x, 0, 0)):
                h = drop + z
                box(
                    (0, 0, z - h * 0.5),
                    (width, w + 0.027, h + 0.01),
                    tone(c, 0.944),
                    0.018,
                )
                box((0, 0, z - 0.044), (width + 0.213, w + 0.637, 0.264), belt, 0.021)
                box(
                    (0, 0, -drop + 0.273),
                    (width + 0.631, w + 0.811, 0.546),
                    tone(c, 0.864),
                    0.055,
                )
                for s in sides:
                    if center:
                        # The pointed nose deflects water around the upstream pier.
                        with at((0, s * w * 0.5, 0), scale=(1, s, 1)):
                            pts = [
                                (-width * 0.514, -0.035),
                                (width * 0.514, -0.035),
                                (width * 0.49, 0.262),
                                (0, 1.329),
                                (-width * 0.49, 0.262),
                            ]
                            poly(pts, z - h * 0.535, h - 0.416, shadowstone)
                            poly(
                                [(x * 0.978, y * 0.933) for x, y in pts],
                                z - 0.173,
                                0.297,
                                belt,
                            )
                            box(
                                (0, 0.066, z + 0.453),
                                (width * 0.663, 0.225, 1.081),
                                tone(c, 1.126),
                                0.013,
                            )
                    for j in range(max(1, round(h / 0.662))):
                        box(
                            (0, s * w * 0.502, z - 0.386 - j * 0.551),
                            (width - 0.059, 0.054, 0.431),
                            fleck(c),
                            0.009,
                        )
                    box(
                        (0, s * (w * 0.5 + 0.096), 0.193),
                        (0.681, 0.569, 1.411),
                        c,
                        0.026,
                    )
                    box(
                        (0, s * (w * 0.5 + 0.096), 0.92),
                        (0.756, 0.692, 0.194),
                        belt,
                        0.027,
                    )
    parapets(r, c, parapet)


def valley_crossing():
    edit(
        "Cut three true arches under a continuous gravel deck. Set radial stone courses and deeper crown stones over pointed cutwaters, with a staggered parapet and projecting caps above the piers."
    )
    r = Run(25.2, sections=38).path("gravel")
    ribbon_earth(r, "Se0b57b", "Sba864c", base=False, verges=False)
    spandrels(r)
    chippings(r, 42, 0.731, buried=True)
    # Stub of a drain below the string course on the low side.
    for y in row(3, 8.4):
        for x in sides:
            cyl((x * 3.399, y, -0.42), 0.095, 0.332, gunmetal, X, n=9)
            cyl((x * 3.568, y, -0.42), 0.068, 0.013, ink, X, n=9)


def timber_bent(y, drop, w=6.702, deep=False):
    with at((0, y, 0)):
        box((0, 0, -0.517), (w, 0.461, 0.371), creosote, 0.023)
        for s in sides:
            x = s * (w * 0.396)
            foot = x * (1.46 if deep else 1.074)
            stick((foot, 0, -drop), (x, 0, -0.572), 0.253, "B73422d", 0.208, n=9)
            if deep:
                stick(
                    (x * 0.43, 0, -drop),
                    (x * 0.46, 0, -0.541),
                    0.219,
                    "B8f4d36",
                    0.189,
                    n=9,
                )
            for a in sides:
                beam(
                    (x * 0.69, a * 0.231, -0.549),
                    (foot, a * 0.231, -1.667),
                    0.15,
                    timber,
                    0.009,
                )
                beam(
                    (x * 0.964, a * 0.148, -0.663),
                    (-foot, a * 0.148, -drop + 0.474),
                    0.188,
                    "B9d5737",
                    0.009,
                )
            with at((foot, 0, -drop + 0.193)):
                box(O, (0.81, 0.823, 0.386), riverstone, 0.065)
                cyl((0, 0, 0.24), 0.312, 0.159, gunmetal, n=10)
            for a in sides:
                box((x, a * 0.227, -0.515), (0.384, 0.037, 0.323), gunmetal, 0.01)
                bolt((x, 0.248 * a, -0.515), 0.071, (0, a, 0))
        if deep:
            for k in (0.481, 0.9):
                box(
                    (0, 0, -drop * k),
                    (w * (0.927 + 0.39 * k), 0.241, 0.277),
                    timber,
                    0.013,
                )


def pine_span():
    edit(
        "Aligned full-width split pine planks to the pile caps and stringers. Cross-braced each bent on its own stone shoes, clamped the knees with iron straps and matched the braces to the bridge rails."
    )
    r = Run(14).path("wood")
    plank_deck(r, 38, 6.546, "Bbb804a")
    for y in row(3, 5.816):
        timber_bent(y, 4.021)
    for s in sides:
        farm_rail(r, s, 7, 1.012, "Ba05530", offset=0.189)
        for j in (0, 3, 6):
            t = 0.019 + 0.962 * j / 6
            with r.at(t, s * 3.19):
                for k in range(3):
                    ring((0, 0, 0.446 + 0.043 * k), 0.121, 0.026, "e3b562", n=11, k=5)
        box((3.205 * s, 0, -0.192), (0.188, 14, 0.41), creosote, 0.023)
        for a in sides:
            beam(
                (s * 2.676, 0, -3.441),
                (s * 2.651, a * 5.881, -0.647),
                0.189,
                timber,
                0.01,
            )


def i_girder(x, length, z, h, c=iron_blue, width=0.441):
    box((x, 0, z), (width * 0.298, length, h), c, 0.009)
    for s in sides:
        box((x, 0, z + s * h * 0.5), (width, length, 0.098), tone(c, 1.139), 0.012)


def highway_deck(r, c=asphalt, stripe="dash"):
    tarmac(r, c, stripe, base=False)
    box((0, 0, -0.193), (r.width + 0.575, r.length, 0.353), basin, 0.009)
    for s in sides:
        box(
            (s * (r.width * 0.5 + 0.134), 0, -0.02),
            (0.278, r.length, 0.224),
            kerbstone,
            0.013,
        )


def bow_truss():
    edit(
        "Raised a clipped-end steel through truss on riveted built-up girders. Paired the inclined end posts with bolted knee plates, alternating Warren diagonals, overhead bracing and hazard flashes at the portals."
    )
    r = Run(24).path()
    highway_deck(r, stripe="double")
    for x in row(4, 1.978):
        i_girder(x, 24, -0.589, 0.714)
    for s in sides:
        x = s * 3.202
        for h in (0.423, 0.936):
            box((x, 0, h), (0.159, 23.266, 0.104), iron_blue, 0.011)
        ys = list(row(9, 2.866))
        heights = [1.271] + [5.496] * 7 + [1.271]
        for j, (y, z) in enumerate(zip(ys, heights)):
            with at((x, y, 0)):
                box((0, 0, z * 0.5), (0.218, 0.214, z + 0.038), riveted, 0.019)
                if j in (0, 8):
                    for n in range(4):
                        box(
                            (0, (-0.107 if j == 0 else 0.107), 0.331 + n * 0.229),
                            (0.198, 0.036, 0.164),
                            saffron_line,
                            0.009,
                            (0, 0.343 * s, 0),
                        )
                for top in (0, z):
                    with at((s * 0.139, 0, top)):
                        with at(rot=SIDE):
                            poly(
                                [
                                    (-0.316, -0.161),
                                    (-0.141, -0.303),
                                    (0.247, -0.303),
                                    (0.327, -0.192),
                                    (0.327, 0.242),
                                    (-0.221, 0.242),
                                    (-0.316, 0.107),
                                ],
                                0,
                                0.071,
                                iron_blue,
                            )
                        for a in sides:
                            for b in sides:
                                cyl(
                                    (s * 0.042, a * 0.185, b * 0.127),
                                    0.047,
                                    0.048,
                                    "M748580",
                                    X,
                                    n=7,
                                )
                if 0 < j < 8 and s > 0:
                    box((-x, 0, z), (6.524, 0.227, 0.221), iron_blue, 0.014)
                    for a in sides:
                        beam(
                            (-x + a * 3.225, 0, z - 1.144),
                            (-x + a * 1.954, 0, z),
                            0.152,
                            riveted,
                            0.009,
                        )
            if j:
                y0 = ys[j - 1]
                h = heights[j - 1]
                beam((x, y0, h), (x, y, z), 0.246, iron_blue, 0.012)
                if 1 < j < 8:
                    beam(
                        (x, y0, z if j % 2 else 0),
                        (x, y, 0 if j % 2 else z),
                        0.184,
                        riveted,
                        0.017,
                    )
                    beam((x, y0, 5.604), (-x, y, 5.604), 0.093, riveted, 0.005)
            if s > 0:
                box((0, y, -0.543), (6.715, 0.247, 0.421), iron_blue, 0.017)
        for a in sides:
            box(
                (s * 2.844, a * 11.433, -1.182), (0.904, 0.82, 0.417), riverstone, 0.022
            )


def sagging_boards(r, count=52, w=4.245, c="Bbd7e40"):
    for j in range(count):
        a = (j + 0.022) / count
        b = (j + 0.978) / count
        d = w * 0.5 + rng().uniform(-0.049, 0.018)
        r.sweep(
            [
                (-d, -0.157),
                (d, -0.157),
                (d, -0.021),
                (d - 0.018, 0),
                (-d + 0.018, 0),
                (-d, -0.021),
            ],
            fleck(c, 0.157),
            a,
            b,
            1,
        )
        for s in sides:
            if j % 2 == 0:
                with r.at((a + b) * 0.5, (d - 0.31) * s):
                    cyl((0, 0, -0.004), 0.035, 0.023, gunmetal, n=6)


def rope_span():
    edit(
        "Hung a sagging plank deck from two parabolic carrying ropes with vertical stays. Bound the end logs, slung a lower hand rope between each pair of stays and seated the deck cables on cross timbers."
    )
    r = Run(18, width=3.864, wave=-0.714, sections=54).path("wood")
    sagging_boards(r, 54)
    rope = "c49459"
    bright = "f6d997"
    for sign in sides:
        y = sign * 8.708
        box((0, y, -0.384), (4.937, 0.534, 0.446), creosote, 0.041)
        box((0, y, -1.272), (4.88, 0.568, 0.578), riverstone, 0.046)
        for s in sides:
            x = s * 2.179
            cyl((x, y, 0.728), 0.211, 3.717, creosote, b=0.039, n=11, r2=0.171)
            cyl((x, y, 2.588), 0.186, 0.094, "Bd19349", n=11)
            for j in range(4):
                ring((x, y, 2.239 + j * 0.072), 0.187, 0.045, rope, n=13, k=6)
            for j in range(2):
                ring((x, y, 0.398 + j * 0.068), 0.211, 0.042, bright, n=11, k=6)
            box((s * 1.824, y, -0.772), (0.448, 0.456, 0.541), timber, 0.022)
    for s in sides:
        x = s * 2.074
        for u in (0.9, 1.97):
            tube(
                [r.grid(j / r.n, s * u, -0.166) for j in range(r.n + 1)],
                0.094,
                creosote,
                n=9,
            )

        def arch(t):
            return 0.653 + 1.707 * (2 * t - 1) ** 2

        def pos(t, z):
            return (x, 17.416 * (t - 0.5), z)

        tube([pos(i / 44, arch(i / 44)) for i in range(45)], 0.077, rope, n=9)
        for j in range(15):
            u = j / 14
            t = 0.5 + (u - 0.5) * 17.416 / r.length
            p = r.grid(t, x, -0.176)
            if s > 0:
                box(p - V((x, 0, 0.086)), (4.381, 0.148, 0.191), creosote, 0.014)
            if j not in (0, 14):
                stick(p, pos(u, arch(u)), 0.038, bright, n=6)
                for z in (-0.047, 0.029):
                    ring(pos(u, arch(u) + z), 0.088, 0.021, bright, n=10, k=5)
            if j:
                a = (j - 1) / 14
                tube(
                    [
                        r.grid(
                            t - (8 - k) * 17.416 / (r.length * 14 * 8),
                            x,
                            0.654 - 0.112 * sin(k * P / 8),
                        )
                        for k in range(9)
                    ],
                    0.032,
                    rope,
                    n=6,
                )
    for s in sides:
        with r.at(0.5, 2.088 * s, -0.245):
            box(O, (0.212, 0.638, 0.287), timber, 0.016)


def red_bridge():
    edit(
        "Set a weatherboard covered crossing on exposed stone shoes. Added a seam roof, clerestory slots between the diagonal braces, two painted sunbursts in the gables and individual wheel boards at the entry."
    )
    r = Run(15, width=5.336).path("wood")
    plank_deck(r, 42, 5.958, "Ba76940")
    with at((0, 0, 4.507), rot=(0, 0, P * 0.5)):
        gable_roof(14.708, 6.546, 1.802, "435963", "seam", rimwhite, seam_stop=0.018)
    for sign in sides:
        with at((0, -sign * 7.178, 0), rot=(0, 0, P if sign < 0 else 0)):
            box((0, 0, -0.443), (6.299, 0.621, 0.411), creosote, 0.033)
            for s in sides:
                box((2.491 * s, 0, -0.893), (0.891, 0.832, 0.635), riverstone, 0.081)
                box((2.804 * s, 0, 0.214), (0.534, 0.551, 0.951), limestone, 0.022)
            poly([(-3.083, 4.483), (3.083, 4.483), (0, 6.227)], 0, 0.212, "Ba0392f", F)
            box((0, -0.051, 4.291), (5.681, 0.21, 0.681), "Bac3d31", 0.013)
            box((0, -0.086, 3.93), (5.705, 0.27, 0.166), rimwhite, 0.009)
            box((0, -0.092, 4.555), (6.272, 0.249, 0.143), rimwhite, 0.012)
            for i in range(1, 8):
                angle = i * P / 8
                a = cos(angle)
                b = sin(angle)
                d = 1.603 / (b + 0.563 * abs(a))
                beam(
                    (0, -0.156, 4.567),
                    (d * a, -0.156, 4.567 + b * d),
                    0.082,
                    rimwhite,
                    0.007,
                )
            disk((0, -0.231, 4.671), 0.233, 0.092, "f0b33e", Y, n=14)
            for s in sides:
                beam(
                    (3.17 * s, -0.159, 4.488),
                    (0, -0.159, 6.268),
                    0.138,
                    rimwhite,
                    0.011,
                )
                beam(
                    (2.783 * s, 0, 3.079), (1.918 * s, 0, 3.973), 0.181, rimwhite, 0.016
                )
                box((2.748 * s, -0.16, 1.852), (0.157, 0.154, 0.536), gunmetal, 0.01)
                for h in (1.754, 1.94):
                    box((2.748 * s, -0.242, h), (0.103, 0.025, 0.106), reflector, 0.009)
    for s in sides:
        x = s * 2.802
        box((x, 0, 0.557), (0.138, 14.468, 1.192), "B97382b", 0.009)
        box((x, 0, 4.173), (0.183, 14.474, 0.631), "Ba23b31", 0.014)
        for y in row(56, 0.257):
            box(
                (x + s * 0.077, y, 0.584),
                (0.048, 0.24, 1.193),
                fleck("Bae342a", 0.127),
                0.005,
            )
        for h in (0.071, 1.219, 3.913, 4.449):
            box(
                (x, 0, h),
                (0.374, 14.612, 0.121),
                rimwhite if h > 0.5 else creosote,
                0.008,
            )
        for j, y in enumerate(row(6, 2.865)):
            box((x, y, 2.062), (0.224, 0.231, 4.649), "B8d3022", 0.009)
            if s > 0:
                box((0, y, 4.277), (5.714, 0.171, 0.189), timber, 0.012)
                if 0 < j < 5:
                    for q in sides:
                        beam((q * 2.814, y, 4.386), (0, y, 6.239), 0.146, timber, 0.008)
            if j:
                for q in sides:
                    beam(
                        (x + 0.034 * q, y, 2.563 + q * 1.321),
                        (x + 0.034 * q, y - 2.861, 2.563 - q * 1.321),
                        0.134,
                        creosote,
                        0.013,
                    )
                for q in sides:
                    box(
                        (x + s * 0.122, y - q * 0.004, 2.603 + q * 1.218),
                        (0.081, 0.474, 0.19),
                        oxblood,
                        0.015,
                    )
                    bolt((x + s * 0.175, y, 2.603 + 1.218 * q), 0.042, (s, 0, 0))
        box((s * 0.889, 0, 0.013), (0.641, 14.461, 0.041), "Bb67f4a", 0.017)
        for y in (-7.31, 7.31):
            box((s * 0.89, y, 0.014), (0.639, 0.169, 0.036), stainless, 0.008)


def ice_crossing():
    edit(
        "Cambered the frozen span over two arched girders. Packed snow against the blue handrails, exposed a line of ice below the rail seats and hung tapering icicles from the drip edges."
    )
    r = Run(12, width=4.541, wave=0.779, sections=42).path("packed_snow")
    frost = "Scee4eb"
    # Narrow snow section, with its own continuous shaded tracks.
    r.ribbon(
        [
            (x, 0)
            for x in (
                -2.2705,
                -1.771,
                -1.542,
                -1.255,
                -0.911,
                -0.759,
                -0.546,
                -0.21,
                0.21,
                0.546,
                0.759,
                0.911,
                1.255,
                1.542,
                1.771,
                2.2705,
            )
        ],
        frost,
        shade=lambda t, x, z, i, j: mix(
            "Sfbfaf3", "S83acc1", 0.711 * exp(-(((abs(x) - 0.916) / 0.27) ** 2))
        ),
    )
    r.strip(0, 5.062, -0.011, 0.337, "92c5d8")
    for s in sides:
        bank_drift(r, s, 0.339)
        x = 2.456 * s
        for j in range(9):
            t = 0.038 + j * 0.924 / 8
            with r.at(t, x):
                box((0, 0, 0.142), (0.106, 0.117, 1.479), "36718a", 0.017)
                box((0, 0, 0.875), (0.149, 0.149, 0.136), rimwhite, 0.022)
                box((0, 0, -0.191), (0.18, 0.297, 0.219), gunmetal, 0.019)
                if s > 0:
                    box((-x, 0, -0.403), (5.529, 0.208, 0.211), iron_blue, 0.008)
        for h in (0.561, 0.798):
            tube([r.grid(u, x, h) for u in r.marks(0.036, 0.964)], 0.052, "417e98", n=7)
        for away in (1.147, 2.247):
            r.strip(s * away, 0.182, -0.319, 0.441, iron_blue)
            r.strip(s * away, 0.317, -0.737, 0.067, "467285")
        for j in range(24):
            t = rng().uniform(0.016, 0.982)
            with r.at(t, x, -0.244):
                h = rng().uniform(0.114, 0.531)
                cyl((s * 0.057, 0, -h * 0.5), 0.006, h, "abebf2", n=6, r2=0.086)
    for s in sides:
        box((0, 5.68 * s, -0.834), (5.386, 0.562, 0.417), basin, 0.039)


def concrete_head(y, drop=6.089, columns=2):
    with at((0, y, 0)):
        box((0, 0, -1.183), (6.21, 0.897, 0.404), basin, 0.028)
        # Chamfered hammerhead and rubber beam bearings.
        poly(
            [(-3.036, -1.294), (-2.286, -1.818), (2.286, -1.818), (3.036, -1.294)],
            0,
            0.804,
            "Nac9f8c",
            F,
        )
        for x in row(4, 1.879):
            box((x, 0, -0.98), (0.647, 0.661, 0.135), gunmetal, 0.019)
        for x in row(columns, 3.616):
            length = drop - 1.653
            with at((x, 0, -1.634)):
                cyl((0, 0, -length * 0.499), 0.592, length, "Nbaae99", n=10, r2=0.491)
                for j in (1, 2):
                    cyl(
                        (0, 0, -length * j / 3),
                        0.538 + (j - 1) * 0.041,
                        0.034,
                        "N938d84",
                        n=10,
                    )
                box((0, 0, -length + 0.247), (1.52, 1.655, 0.495), basin, 0.027)
                cyl((0, 0, -length + 0.55), 0.671, 0.227, "a59b86", n=10)


def flyover():
    edit(
        "Cast a three-bent flyover with independent beam seats, hammerheads and flared columns on spread footings. Shaped the edge barriers and cut two expansion strips across the deck."
    )
    r = Run(30).path()
    highway_deck(r)
    for x in row(4, 1.879):
        i_girder(x, 30, -0.611, 0.607, "N9b9589", 0.533)
    for s in sides:
        new_jersey(r, 3.281 * s, high=0.767)
    for y in row(3, 10.005):
        concrete_head(y)
    for a in (1 / 3, 2 / 3):
        transverse(r, 0, 5.99, a - 0.004, a + 0.004, gunmetal, z=0.011)
        for side in sides:
            transverse(
                r,
                0,
                5.96,
                a + side * 0.0031 - 0.00081,
                a + side * 0.0031 + 0.00081,
                stainless,
                0.014,
            )
    for y in row(4, 9.823):
        box((0, y, -0.618), (6.117, 0.217, 0.444), basin, 0.015)
        for s in sides:
            with at((s * 3.214, y, 0)):
                box((0, 0, 0.649), (0.255, 0.28, 0.182), "e0bf54", 0.01)
    for s in sides:
        box((3.128 * s, 0, -0.361), (0.258, r.length, 0.169), "Na39278", 0.016)
        for y in row(3, 10.005):
            tube(
                [
                    (s * 3.183, y, -0.318),
                    (s * 3.183, y, -1.415),
                    (s * 3.126, y, -1.583),
                    (s * 2.422, y, -1.913),
                    (s * 2.36, y, -2.016),
                    (s * 2.36, y, -5.406),
                    (s * 2.418, y, -5.543),
                    (s * 2.664, y, -5.643),
                ],
                0.099,
                "M7a817c",
                n=9,
            )
            for h in (-2.352, -4.496):
                box((s * 2.326, y, h), (0.281, 0.223, 0.091), gunmetal, 0.012)


def log_bridge():
    edit(
        "Rescaled the log kerbs outside the wheel clearance and carved their sawn end grain. Added transverse bearers, hand-cut deck boards with toe irons and iron-bound end bollards on both sides."
    )
    r = Run(10, width=3.983).path("wood")
    plank_deck(r, 23, 4.488, "Bc08754")
    for s in sides:
        x = s * 2.143
        cyl((x, 0, 0.068), 0.158, 9.646, "B7e4830", Y, n=10)
        for t in sides:
            cyl((x, t * 4.825, 0.068), 0.121, 0.016, "c99559", Y, n=11)
            for radius in (0.051, 0.092):
                ring(
                    (x - 0.009, t * 4.839, 0.059), radius, 0.005, creosote, Y, n=10, k=4
                )
            with at((x, 4.354 * t, 0)):
                cyl((0, 0, -0.229), 0.211, 2.04, creosote, n=9, r2=0.177)
                cyl((0, 0, 0.781), 0.19, 0.064, "e4b96d", n=9)
                for h in (0.302, 0.631, -0.299):
                    cyl((0, 0, h), 0.214, 0.087, gunmetal, n=9)
                    bolt((0.219 * s, 0, h), 0.031, (s, 0, 0))
                box((0, 0, -1.232), (0.618, 0.647, 0.397), riverstone, 0.033)
            box((0.88 * s, 4.691 * t, 0.009), (0.717, 0.589, 0.027), gunmetal, 0.01)
            for q in sides:
                box(
                    (0.883 * s + q * 0.236, 4.691 * t, 0.026),
                    (0.066, 0.398, 0.023),
                    stainless,
                    0.008,
                )
        for j in row(3, 2.981):
            with at((x, j, 0)):
                tube(
                    [
                        (0.174 * s, 0, -0.239),
                        (0.173 * s, 0, 0.049),
                        (0.106 * s, 0, 0.212),
                        (-0.093 * s, 0, 0.218),
                        (-0.17 * s, 0, 0.074),
                        (-0.174 * s, 0, -0.032),
                    ],
                    0.031,
                    gunmetal,
                    n=6,
                )
    for y in row(4, 2.917):
        box((0, y, -0.456), (4.386, 0.342, 0.227), "B79452b", 0.013)
    box((0, 0, -0.249), (0.469, 10, 0.223), creosote, 0.019)


def canyon():
    edit(
        "Stretched five continuous stone vaults between tall piers. Cut staggered block panels and shielded the springing stones with stepped cutwaters. Kept a painted asphalt deck above the older masonry."
    )
    r = Run(35).path()
    tarmac(r, asphalt_dark, "single", base=False)
    spandrels(r, 5, 12.463, "N867b78", "Nbbb097", 0.953)
    for s in sides:
        for y in row(5, 7):
            box((s * 3.328, y, 0.516), (0.191, 3.16, 0.506), shadowstone, 0.018)
            box((s * 3.454, y, 0.52), (0.089, 3.38, 0.649), riverstone, 0.016)
            for a in sides:
                box(
                    (s * 3.476, y + 1.034 * a, 0.514),
                    (0.089, 0.19, 0.682),
                    limestone,
                    0.007,
                )
            catseye(r, 0.5 + y / 35, s * 2.549)
        for y in row(4, 7):
            with at((s * 3.257, y, 0)):
                box((0, 0, 1.089), (0.621, 0.786, 0.291), limestone, 0.028)
                for a in sides:
                    box((0, 0.394 * a, 1.075), (0.312, 0.035, 0.123), "e6a439", 0.006)


def stayed_deck(r, c):
    highway_deck(r, asphalt, "dash")
    for x in row(3, 2.572):
        i_girder(x, r.length, -0.62, 0.748, c)
    for s in sides:
        x = 3.383 * s
        i_girder(x, r.length, -0.27, 0.541, c)
        cable_rail(r, s, 0.911, int(r.length / 2.417) + 1, 0.111, 0.018)
    for y in row(round(r.length / 3.192), 3.112):
        box((0, y, -0.576), (7.063, 0.231, 0.414), c, 0.009)


def suspension_tower(y, height, c, batter=0):
    with at((0, y, 0)):
        for s in sides:
            x = s * 3.682
            with at((x, 0, 0)):
                pts = []
                for z, w, d, shift in [
                    (-3.839, 0.642, 0.721, 0.122),
                    (0.037, 0.429, 0.633, 0.074),
                    (height * 0.516, 0.38, 0.537, 0.015),
                    (height, 0.277, 0.339, -batter),
                ]:
                    pts.append(
                        [(u + s * shift, v, z) for u, v in rim(2 * w, 2 * d, 0.106, 1)]
                    )
                skin(pts, c, flat=True)
                box((s * 0.069, 0, -4.08), (2.064, 2.531, 0.841), basin, 0.075)
                box((s * 0.069, 0, -3.714), (1.811, 2.168, 0.324), riverstone, 0.036)
                box(
                    (s * 0.071, 0, -0.337), (1.212, 1.427, 1.091), tone(c, 0.843), 0.033
                )
                for j in range(2):
                    box(
                        (s * 0.106, 0, -2.013 + j * 0.217),
                        (1.208, 1.389, 0.118),
                        rimwhite,
                        0.012,
                    )
                with at((-batter * s, 0, height)):
                    box((0, 0, -0.155), (0.692, 0.947, 0.491), tone(c, 0.829), 0.052)
                    box((0, 0, 0.079), (0.697, 0.991, 0.077), rimwhite, 0.024)
                    cyl((0, 0, 0.148), 0.112, 0.226, "Eeb543a", n=10)
        box((0, 0, -2.976), (7.481, 0.824, 0.829), c, 0.013)


def harp():
    edit(
        "Tapered a single eccentric pylon, gave the rear stays a shorter anchoring run and carried the deck girders all the way into the abutments. Each strand terminates in a socket and an inclined ferrule."
    )
    r = Run(38).path()
    c = "ebe5cf"
    stayed_deck(r, iron_blue)
    suspension_tower(-3, 12.421, c, 0.617)
    for y in (-3,):
        for z in (5.714, 11.517):
            box((0, y, z), (6.831, 0.61, 0.618), c, 0.029)
        for s in sides:
            beam((s * 3.417, y, 6.096), (s * 0.083, y, 11.435), 0.254, c, 0.018)
    for s in sides:
        for t in sides:
            for j in range(7):
                dz = 7.262 + j * 0.702
                start = V((s * (3.517 - j * 0.062), -3 + t * 0.265, dz))
                end = V(
                    (
                        s * 3.444,
                        -3 + t * (3.412 + j * (2.972 if t > 0 else 1.959)),
                        0.03,
                    )
                )
                stick(start, end, 0.063, "318782", n=7)
                axis = (start - end).normalized()
                for p, d in [(start - axis * 0.654, 0.71), (end, 0.577)]:
                    stick(p, p + axis * d, 0.108, stainless, 0.081, n=9)
                box(end, (0.391, 0.508, 0.451), c, 0.027)
                cyl(end + V((s * 0.201, 0, 0)), 0.101, 0.062, gunmetal, X, n=8)
    for s in sides:
        box((0, s * 18.694, -1.173), (7.129, 0.553, 0.576), basin, 0.011)


def high_trestle():
    edit(
        "Joined five splayed timber bents with long cap and sill beams, diagonal sway braces and flanged footings. Laid a doubled plank deck across stringers and added a wood rail with triangular bracing."
    )
    r = Run(24).path("wood")
    plank_deck(r, 66, 6.658, "Bac6938")
    for y in row(5, 5.611):
        timber_bent(y, 8.421, 6.877, True)
    for s in sides:
        farm_rail(r, s, 13, 1.039, creosote, offset=0.229)
        box((s * 3.119, 0, -0.217), (0.346, 24, 0.412), creosote, 0.021)
        for h, k in [(-4.06, 3.31), (-7.594, 3.84)]:
            box((s * k, 0, h), (0.276, 22.819, 0.292), "B613f30", 0.019)
        for j, y in enumerate(row(4, 5.611)):
            for k in (0, 1):
                a = (s * 2.829, y - 2.796 * (-1) ** j, -0.588)
                b = (s * 3.477, y + 2.796 * (-1) ** j, -4.11)
                d = (s * 3.876, y - 2.796 * (-1) ** j, -7.576)
                beam(*((a, b) if not k else (b, d)), 0.197, timber, 0.011)


def vermilion_span():
    edit(
        "Suspended the deck on two parabolic main cables with full-height hangers and bands. Cut open braces through both tower heads, stepped the pier footings and turned the end anchor blocks to follow the cable slope."
    )
    r = Run(48, sections=50).path()
    c = "c8432b"
    stayed_deck(r, oxblood)
    d = 11.655
    for t in sides:
        y = d * t
        suspension_tower(y, 10.58, c)
        for z in (5.463, 7.932, 10.074):
            box((0, y, z), (7.481, 0.572, 0.401), c, 0.019)
        for s in sides:
            beam((s * 3.465, y, 4.269), (s * 2.001, y, 5.481), 0.311, c, 0.014)
            beam((s * 3.465, y, 5.58), (-s * 3.527, y, 7.93), 0.226, oxblood, 0.012)
            for q in (0, 1):
                beam(
                    (s * 3.366 * q, y, 9.99),
                    (s * 3.341 * (1 - q), y, 8.112),
                    0.227,
                    c,
                    0.014,
                )
        box((0, t * 23.285, -1.194), (7.657, 0.993, 0.884), riverstone, 0.058)
    for s in sides:
        x = s * 3.672

        def cable(u):
            return (
                x,
                d * u,
                (
                    2.918 + 7.642 * u * u
                    if abs(u) <= 1
                    else 10.562
                    - 10.318 * (abs(u) - 1)
                    - 2.011 * (abs(u) - 1) * (2 - abs(u))
                ),
            )

        tube([cable(j / 22) for j in range(-44, 45)], 0.147, oxblood, n=10)
        for j in range(-15, 16):
            u = j / 8
            if abs(j) == 8:
                continue
            foot = V((s * 3.491, u * d, -0.117))
            head = V(cable(u))
            stick(foot, head, 0.052, c, n=7)
            box(foot, (0.386, 0.271, 0.717), oxblood, 0.024)
            box(head, (0.322, 0.226, 0.349), c, 0.023)
            cyl(foot + V((s * 0.193, 0, 0.216)), 0.079, 0.031, stainless, X, n=8)
        for t in sides:
            with at((s * 3.616, t * d * 2, -0.151)):
                box(O, (1.013, 1.178, 1.232), basin, 0.053)
                box(
                    (0, -t * 0.221, 0.366),
                    (0.589, 0.611, 1.114),
                    c,
                    0.031,
                    (0.729 * t, 0, 0),
                )
