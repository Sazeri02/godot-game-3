"""Rose garden and gala set. The wedding uses the same shades as cargo 0210."""

from pinecamp import *
from icing import fondant, coralbud, sugar, parfait, pistachio
from growth import petal
from weatherlab import bearing

shell = "Ffff4e3"
organza = "Ff7889a"
floss = "Fe44b71"
juniper = "376c44"
greenleaf = "76a049"
birch = "Bfff2d9"
glaze = "Jfbe2c5"
lemonbrass = "Me4a644"


def ribbons(p, rot=None, scale=1, swatch=floss, tail=1):
    with at(p, rot, scale):
        for s in sides:
            with at(scale=(s, 1, 1)):
                strip(
                    [
                        (0.018, -0.009, 0.002),
                        (0.127, -0.076, 0.024),
                        (0.241, -0.074, 0.053),
                        (0.314, -0.026, 0.037),
                        (0.331, 0.043, 0.027),
                        (0.221, 0.084, 0.034),
                        (0.089, 0.059, 0.004),
                        (0.019, 0, 0),
                    ],
                    0.18,
                    0.017,
                    swatch,
                    Z,
                )
                if tail:
                    strip(
                        [
                            (0.013, 0, 0),
                            (0.102, -0.034, -0.154 * tail),
                            (0.089, -0.081, -0.319 * tail),
                            (0.142, -0.109, -0.518 * tail),
                            (0.236, -0.212, -0.632 * tail),
                            (0.202, -0.257, -0.724 * tail),
                        ],
                        0.124,
                        0.019,
                        swatch,
                    )
        ell((0, -0.056, -0.003), (0.11, 0.089, 0.103), organza, n=9, m=5)
        ell((0, -0.131, 0.002), (0.048, 0.024, 0.044), gilt, n=8, m=4)


def posy(p, d, r, n=5):
    with at(p, axes(d), r):
        ell((0, 0, 0.019), (0.791, 0.699, 0.362), juniper, n=9, m=5)
        for i in range(2 * n):
            a = i * T / (2 * n)
            light = greenleaf if i % 3 else juniper
            p = rad(a, 0.488, 0.019)
            leaves(
                p,
                rad(a, 1.0, spread(-0.61, 0.34)),
                0.703,
                0.319,
                light,
                n=3,
                spread_angle=0.611,
            )
            if i % 3 == 0:
                tip = rad(a, 0.981, 0.366)
                stick(p, tip, 0.041, juniper, n=5)
                for j in range(3):
                    ell(tip + rad(j * T / 3, 0.079, 0.019), 0.106, sugar, n=5, m=3)
        for i in range(n):
            a = i * T / n + 0.38
            shrub_rose(
                rad(a, 0.604, 0.204),
                rad(a, 0.541, 0.914),
                [0.333, 0.49, 0.449, 0.369, 0.391][i % 5],
                (fondant, coralbud, parfait, fondant, coralbud)[i % 5],
                levels=2,
            )
        shrub_rose((-0.072, -0.033, 0.354), (0.041, -0.231, 0.98), 0.473, "f56686")


def arch():
    edit(
        "Draped the cake’s scallop pattern over a pair of bent ivory frames. Wired rose posies and beaded chains to the shoulders and added a swinging bell in its own brass cradle. Checked the opening with the strapped cake pickup."
    )
    r = 2.307
    h = 3.004
    for s in sides:
        x = s * r
        with at((x, 0, 0)):
            press(
                O,
                [
                    (0, 0.719, 0.862, 0.121),
                    (0.116, 0.774, 0.879, 0.103),
                    (0.167, 0.639, 0.801, 0.098),
                    (0.631, 0.481, 0.672, 0.094),
                    (0.681, 0.593, 0.735, 0.119),
                    (0.742, 0.543, 0.692, 0.084),
                ],
                glaze,
            )
            box((0, 0, 0.195), (0.639, 0.817, 0.052), lemonbrass, 0.021)
            blocker((0, 0, 0.337), (0.72, 0.874, 0.674))
            box((0, 0, 1.943), (0.201, 0.532, 2.563), birch, 0.047)
            for z in [0.821, 2.371, 3.041]:
                box((0, 0, z), (0.31, 0.727, 0.093), lemonbrass, 0.021)
            blocker((0, 0, 1.956), (0.304, 0.699, 2.651))
            for j in range(9):
                v = 0.711 + 0.301 * j
                pts = [
                    (0.144 * sin(a), 0.341 * cos(a), v + a * 0.051)
                    for a in [k * T / 14 for k in range(15)]
                ]
                tube(pts, 0.022, greenleaf, n=5)
                for k in [0, 3, 7, 12]:
                    pt = pts[k]
                    petal(
                        pt,
                        (pt[0] + s * 0.12, pt[1] + 0.12, pt[2] + 0.178),
                        0.086,
                        vary(pistachio),
                        F,
                    )
            for t in sides:
                posy((0, t * 0.351, 2.304), (0.127 * s, t, 0.437), 0.348, 4)
                ribbons(
                    (0, t * 0.443, 2.075), (0, 0, 0 if t < 0 else P), 0.673, tail=1.749
                )

    def top(a, y, z=0):
        return V((r * cos(a), y, h + r * sin(a) + z))

    for t in sides:
        pts = [(r, t * 0.292, 0.646)]
        pts.extend([top(k * P / 34, t * 0.292) for k in range(35)])
        pts.append((-r, t * 0.292, 0.646))
        tube(pts, 0.087, birch, n=11)
        tube(
            [top(k * P / 34, t * 0.292, 0.084) for k in range(35)],
            0.035,
            lemonbrass,
            n=7,
        )
        for k in range(4):
            start, end = top(k * P / 4, t * 0.292), top((k + 1) * P / 4, t * 0.292)

            def swag(u):
                return start.lerp(end, u) + V(
                    (0, t * 0.134 * sin(u * P), -0.324 * sin(u * P))
                )

            with at():
                rows = []
                for j in range(17):
                    u = j / 16
                    rows.append(
                        [
                            swag(u)
                            + V(
                                (
                                    0,
                                    0.041 * cos(v * P * 5),
                                    v * (0.036 + 0.182 * sin(P * u)),
                                )
                            )
                            for v in [n / 8 for n in range(9)]
                        ]
                    )
                surface(rows, shell, back="Feec8b7", thickness=0.007)
                tube([swag(j / 16) for j in range(17)], 0.036, organza, n=7)
                tube(
                    [
                        swag(j / 16) + V((0, 0, -0.129 * sin(j * P / 16)))
                        for j in range(17)
                    ],
                    0.012,
                    lemonbrass,
                    n=5,
                )
                for j in range(1, 10):
                    ell(
                        swag(j / 10) + V((0, 0, -0.129 * sin(j * P / 10))),
                        0.031,
                        "Jfff2d2",
                        n=6,
                        m=4,
                    )
        for j in range(5):
            p = top(j * P / 4, t * 0.317, 0.047)
            posy(
                p,
                (cos(P * j / 4) * 0.311, t, 0.373),
                0.517 if j == 2 else 0.421,
                5 if j % 2 == 0 else 3,
            )
    for k in range(13):
        a = k * P / 12
        stick(top(a, -0.312), top(a, 0.312), 0.04, lemonbrass, n=7)
        if k:
            bar_bound(top(a - P / 12, 0), top(a, 0), 0.119)
    for x in [-0.095, 0.095]:
        stick((x, 0, 5.323), (x, 0, 5.032), 0.028, brass, n=8)
        stick((x, 0, 5.319), (0, 0, 5.323), 0.031, brass, n=8)
    cyl((0, 0, 5.067), 0.033, 0.281, brass, X, n=9)
    with part("Bell", (0, 0, 5.067)), at((0, 0, 5.067)):
        bearing(O, 0.046, 0.083, 0.101, lemonbrass, X)
        turned(
            O,
            [
                (0.248, -0.604),
                (0.281, -0.603),
                (0.284, -0.558),
                (0.231, -0.527),
                (0.173, -0.381),
                (0.151, -0.193),
                (0.099, -0.124),
                (0.044, -0.103),
                (0.036, -0.137),
                (0.115, -0.211),
                (0.126, -0.372),
                (0.19, -0.551),
            ],
            lemonbrass,
            n=20,
            closed=True,
        )
        ring((0, 0, -0.506), 0.224, 0.013, "Mffe2ac", n=17, k=6)
        cyl((0, 0, -0.097), 0.055, 0.077, lemonbrass, n=10)
        cyl((0, 0, -0.347), 0.024, 0.56, gilt, n=8)
        ell((0, 0, -0.625), 0.074, brass, n=10, m=6)
    motion("Bell", "x", [-26, 26])
    for key in ["Center", "Passage"]:
        socket(key, O)
    note(clearance=["Bell"], opening=[3.382, 3.773])


def aisle():
    edit(
        "Set a two-sided arrangement of pink garden roses into a tall glazed urn. Added a fluted neck, removable bouquet, cast ears and trailing ribbons. A small brass foot ring protects the ceramic base."
    )
    turned(
        O,
        [
            (0.282, 0),
            (0.309, 0.027),
            (0.318, 0.068),
            (0.281, 0.111),
            (0.177, 0.147),
            (0.138, 0.286),
            (0.093, 0.744),
            (0.164, 0.949),
            (0.236, 1.047),
            (0.301, 1.091),
            (0.279, 1.128),
            (0.176, 1.108),
            (0.142, 1.014),
        ],
        glaze,
        n=18,
    )
    for i in range(9):
        a = T * i / 9
        tube(
            [
                rad(a, 0.146, 0.218),
                rad(a, 0.114, 0.527),
                rad(a, 0.093, 0.721),
                rad(a, 0.141, 0.91),
                rad(a, 0.207, 1.029),
            ],
            0.018,
            sugar,
            n=6,
        )
    for z, r in [(0.068, 0.313), (0.195, 0.153), (0.792, 0.114), (1.091, 0.292)]:
        ring((0, 0, z), r, 0.014, lemonbrass, n=17, k=6)
    for s in sides:
        with at(scale=(s, 1, 1)):
            tube(
                [
                    (0.118, 0, 0.803),
                    (0.284, 0, 0.886),
                    (0.343, 0, 0.977),
                    (0.337, 0, 1.046),
                    (0.306, 0, 1.069),
                    (0.221, 0, 1.028),
                ],
                0.029,
                lemonbrass,
                n=7,
            )
        ribbons((0, s * 0.156, 0.948), (0, 0, 0 if s == -1 else P), 0.569, tail=1.362)
    with part("Bouquet", (0, 0, 1.033)):
        cyl((0, 0, 1.127), 0.087, 0.224, juniper, n=8)
        posy((0, 0, 1.308), Z, 0.462, 6)
        for i in range(9):
            a = T * i / 9
            pos = rad(a, 0.251, 1.301)
            for u in range(4):
                nxt = rad(a + 0.021 * u, 0.493 + 0.022 * sin(i + u), 1.251 - 0.112 * u)
                stick(pos, nxt, 0.01, juniper, n=5)
                leaves(nxt, rad(a, 0.4, -1), 0.112, 0.052, greenleaf, n=3)
                pos = nxt
    round_post((0, 0, 0.565), 0.228, 1.13)
    note(flowers="Bouquet")


def wedding_seats():
    edit(
        "Turned four garden chairs with tapered legs, shell-shaped crests and ivory back spindles. Added rose-coloured fabric seat pads and tied the broad sashes at the back. Set a named sitting point on every cushion."
    )
    for j, x in enumerate(row(4, 0.709)):
        with at((x, 0, 0)):
            for s in sides:
                for t in sides:
                    a = (s * 0.237, t * 0.227, 0.009)
                    b = (s * 0.201, t * 0.196, 0.423)
                    stick(a, b, 0.026, birch, 0.036, n=9, bev=0.003)
                    ell((a[0], a[1], 0.018), (0.027, 0.027, 0.018), brass, n=7, m=4)
                disk((0.22 * s, 0, 0.208), 0.019, 0.438, birch, n=7)
                stick(
                    (0.211 * s, 0.189, 0.327),
                    (0.217 * s, 0.277, 0.981),
                    0.031,
                    birch,
                    n=9,
                )
                ell((0.217 * s, 0.274, 0.986), 0.047, glaze, n=9, m=5)
            cyl((0, 0.214, 0.228), 0.021, 0.458, birch, X, n=7)
            box((0, 0, 0.392), (0.519, 0.505, 0.071), birch, 0.028)
            press(
                O,
                [
                    (0.418, 0.491, 0.49, 0.067),
                    (0.468, 0.493, 0.479, 0.067),
                    (0.492, 0.421, 0.395, 0.089),
                ],
                "Ff79cab",
            )
            gasket((0, 0, 0.443), 0.483, 0.474, 0.069, 0.009, sugar, Z, n=3, k=5)
            for xx in row(4, 0.087):
                stick((xx, 0.204, 0.412), (xx, 0.27, 0.916), 0.017, birch, n=7)
            with at((0, 0.26, 0.939), (-0.118, 0, 0)):
                poly(
                    [
                        (-0.245, -0.059),
                        (0.245, -0.059),
                        (0.238, 0.023),
                        (0.184, 0.054),
                        (0, 0.081),
                        (-0.184, 0.054),
                        (-0.238, 0.023),
                    ],
                    0,
                    0.078,
                    birch,
                    F,
                )
            box((0, 0.248, 0.821), (0.539, 0.112, 0.124), organza, 0.021)
            ribbons((0.004 * j, 0.308, 0.824), (0, 0.081 * (j - 1), P), 0.477)
            blocker((0, 0, 0.245), (0.498, 0.475, 0.488))
            blocker((0, 0.245, 0.721), (0.491, 0.101, 0.582), (-0.131, 0, 0))
            place_seat("Guest" + str(j + 1), (0, 0, 0.492))


carnival = ["Fdb3f46", "Fffb748", "F299993", "Ff98c91", "Fffe6af", "F4276aa"]
band_red = "Me44534"
band_teal = "M127877"
band_navy = "M2c4062"


def festival_post(x, z):
    with at((x, 0, 0)):
        turned(
            O,
            [
                (0.298, 0),
                (0.312, 0.121),
                (0.222, 0.311),
                (0.192, 0.535),
                (0.134, 0.623),
            ],
            band_teal,
            n=12,
        )
        for h, r in [(0.081, 0.301), (0.317, 0.219), (0.558, 0.183)]:
            ring((0, 0, h), r, 0.021, gilt, n=13, k=5)
        cyl((0, 0, 0.5 * z + 0.22), 0.099, z - 0.412, board("ac4a28"), n=11, r2=0.071)
        for h in [z - 0.732, z - 0.212, z]:
            cyl((0, 0, h), 0.104, 0.119, lemonbrass, n=10)
        ell((0, 0, z + 0.132), 0.146, slipred, n=12, m=6)
        round_post((0, 0, 0.251), 0.255, 0.502)
        round_post((0, 0, z * 0.5), 0.115, z)
        ribbons((0, -0.083, z - 0.594), scale=0.634, swatch="Fce3132", tail=1.894)


slipred = "Jd44531"


def pennants():
    edit(
        "Cut long pennants, forked streamers and shorter tapered flags from six different cloths. Stitched their hems to two sagging cords. Separate eyes on the poles accept a matching string of lamps. Left a clear lane for a high load."
    )
    for s, key in zip(sides, ["Left", "Right"]):
        x = s * 4.536
        festival_post(x, 6.287)
        p = (x, -0.159, 5.981)
        ring(p, 0.104, 0.012, brass, X, n=14, k=5)
        socket(key, p)
    for j in [0, 1]:

        def point(u):
            return V(
                (
                    9.072 * (u - 0.5),
                    j * 0.144 * sin(P * u),
                    6.178 - j * 0.644 - (0.753 + j * 0.093) * 4 * u * (1 - u),
                )
            )

        tube([point(k / 30) for k in range(31)], 0.018, hemp, n=6)
        for i in range(19):
            x = i if j == 0 else 18 - i
            index = (x + 2 * j) % 6
            col = carnival[index]
            first, last = point((i + 0.089) / 19), point((i + 0.906) / 19)
            direction = V(
                (
                    0.043 + 0.087 * sin(i * 0.993),
                    0.197 + 0.083 * sin(x),
                    -0.671 if j == 0 else -0.519,
                )
            )
            kind = (i + 2 * j) % 3

            def stitch(u, v):
                notch = 0.314 * (1 - abs(2 * u - 1)) if kind == 1 else 0
                cur = first.lerp(
                    last, 0.5 + (u - 0.5) * (1 - [0.925, 0.073, 0.447][kind] * v)
                )
                return (
                    cur
                    + direction * v * (1 - notch)
                    + V(
                        (
                            0,
                            v * (0.032 * cos(u * T) + 0.063 * sin(v * 5 + i)),
                            0.027 * sin(u * 7) * v,
                        )
                    )
                )

            surface(
                [[stitch(u / 6, v / 4) for u in range(7)] for v in range(5)],
                col,
                back=col,
                thickness=0.005,
            )
            strip(
                [stitch(u / 6, 0) + V((0, 0, -0.031)) for u in range(7)],
                0.019,
                0.046,
                "Fffdfae",
                right=Y,
            )
            if kind == 2:
                surface(
                    [
                        [stitch(u / 6, v) + V((0, -0.004, 0.005)) for u in range(7)]
                        for v in [0.536, 0.673]
                    ],
                    "Fffdfae",
                    back="Fffdfae",
                    thickness=0.003,
                )
    socket("Passage", O)
    note(opening=[8.166, 4.124], light_ends=["Left", "Right"])


def star_points(r, inner=0.5, n=5, angle=P * 0.5):
    return [
        (cos(a) * d, sin(a) * d)
        for i in range(2 * n)
        for d in [r * (1 if i % 2 == 0 else inner)]
        for a in [angle + P * i / n]
    ]


def parquet():
    edit(
        "Built a dance platform with basket-weave blocks, a contrasting edge band, and an eight-point marquetry sunburst in the middle. Bolted lamps into the fascia and cut a shallow front ramp. The flat dancing area has its own placement marker."
    )
    box((0, 0, 0.111), (5.079, 5.079, 0.222), board("784128"), 0.037)
    blocker((0, 0, 0.127), (5.063, 5.063, 0.254))
    for i, x in enumerate(row(8, 0.54)):
        for j, y in enumerate(row(8, 0.54)):
            with at((x, y, 0.228), (0, 0, (i + j) * P / 2)):
                for k, u in enumerate(row(3, 0.18)):
                    c = ["a65a2f", "ca7a43", "da914b", "b06431", "b36b3a", "d3985c"][
                        int(spread(0, 5.99))
                    ]
                    box((u, 0, 0), (0.178, 0.538, 0.057), board(c), 0.004)
    for i in range(4):
        with at(O, (0, 0, P * i / 2)):
            box((0, -2.339, 0.223), (4.686, 0.347, 0.064), board("853d24"), 0.006)
            box((0, -2.221, 0.247), (4.437, 0.029, 0.021), gilt, 0.002)
            for x in row(8, 0.56):
                with at((x, -2.352, 0.256), (0.0, 0.0, 0.7854)):
                    box(O, (0.112, 0.112, 0.005), board("ffd587"), 0.001)
            box((0, -2.508, 0.213), (5.023, 0.058, 0.069), lemonbrass, 0.007)
            for x in row(9, 0.542):
                if i == 0 and abs(x) < 0.991:
                    continue
                disk((x, -2.535, 0.123), 0.067, 0.051, band_teal, n=11)
    with part("Marquee", (0, 0, 0.123)):
        for i in range(4):
            with at(O, (0, 0, P * i / 2)):
                for x in row(9, 0.542):
                    if i == 0 and abs(x) < 0.991:
                        continue
                    ell((x, -2.566, 0.123), (0.047, 0.029, 0.047), lamp, n=8, m=4)
                bulb("Lamp" + str(i), (0, -2.619, 0.132), "ffc560", 0.62, 1.526)
    cyl((0, 0, 0.255), 1.167, 0.009, board("863d22"), n=32, b=0)
    for r in [0.966, 1.101]:
        ring((0, 0, 0.261), r, 0.015, gilt, n=32, k=4)
    poly(star_points(1.068, 0.467, 8), 0.263, 0.006, board("ffe5a4"))
    for i in range(8):
        with at(O, (0, 0, P * i / 4)):
            poly([(0, 0), (0.393, -0.161), (1.038, 0)], 0.267, 0.004, board("d58b46"))
    cyl((0, 0, 0.267), 0.213, 0.013, lemonbrass, n=16)
    with at((0, -3.019, 0.116), (0.212, 0, 0)):
        box(O, (1.691, 1.053, 0.03), board("b76d37"), 0.006)
        blocker(O, (1.687, 1.053, 0.036))
        for s in sides:
            box((s * 0.807, 0, 0.016), (0.02, 1.053, 0.017), lemonbrass, 0.003)
    for s in sides:
        with at((s * 0.796, 0, 0), SIDE):
            poly(
                [(-3.543, 0.002), (-2.528, 0.001), (-2.528, 0.216)],
                0,
                0.073,
                russet_wood,
            )
    socket("Center", (0, 0, 0.2735))
    socket("Entry", (0, -3.548, 0))
    note(dance_floor=[4.319, 4.319], deck=0.2565)


russet_wood = board("a34e2b")


def photo_booth():
    edit(
        "Built a real sitting booth with a lens, seat, flash and output tray. Lettered the marquee and illustrated three different poses on the sample strip. The curtain closes in five moving folds and the print can be withdrawn independently."
    )
    a = Print(shell, 512, 512)
    a.rect(band_red, 50, 82, 100, 36)
    a.rect(shell, 50, 82, 96, 27, 7)
    a.text(band_teal, "PHOTOS", 50, 82, 82, 16, slant=0.074)
    for i in range(3):
        x = 17 + i * 33
        a.rect(band_navy, x, 32, 30, 58)
        face = "d88744"
        a.disk(face, x - 6.3, 42 + i * 3, 3.7, 8)
        a.disk(face, x + 6.3, 42 - i * 3, 3.7, 8)
        a.disk("ffbe71", x - 6.3, 42 + i * 3, 2.3, 4.8)
        a.disk("ffbe71", x + 6.3, 42 - i * 3, 2.3, 4.8)
        a.disk(face, x, 31, 10.55, 20)
        a.disk("ffce7e", x, 24, 6.9, 9.9)
        a.disk("361f28", x, 28, 2.96, 4)
        a.disk("ff9e81", x - 7, 26, 1.831, 3.517)
        a.disk("ff9e81", x + 7, 26, 1.831, 3.517)
        if i == 0:
            for s in sides:
                a.disk(ink, x + 4.1 * s, 36, 1.262, 2.89)
        elif i == 1:
            for s in sides:
                a.line(
                    ink, 1.91, (x + 2.7 * s, 33), (x + 4.1 * s, 36.6), (x + 5.7 * s, 34)
                )
        else:
            a.rect("1d2937", x, 36, 17, 3)
            for s in sides:
                a.disk(ink, x + 4.16 * s, 34, 3.382, 5.661)
                a.line(
                    sky, 1, (x + 4.16 * s - 1.21, 33), (x + 4.16 * s + 0.752, 36.977)
                )
    box((0, 0, 0.077), (2.152, 1.617, 0.154), band_teal, 0.043)
    blocker((0, 0, 0.078), (2.131, 1.605, 0.156))
    box((-1.026, 0, 1.212), (0.096, 1.517, 2.319), birch, 0.019)
    box((0, 0.719, 1.241), (2.066, 0.113, 2.268), band_teal, 0.023)
    blocker((-1.026, 0, 1.212), (0.096, 1.517, 2.319))
    blocker((0, 0.719, 1.241), (2.066, 0.113, 2.268))
    box((0.731, 0, 1.251), (0.684, 1.54, 2.313), band_red, 0.049)
    blocker((0.731, 0, 1.251), (0.684, 1.54, 2.313))
    for j in range(9):
        x = j * 0.144 - 0.889
        cyl((x, 0.612, 1.204), 0.077, 2.131, "F256772", n=9)
    box((-0.702, 0.039, 0.343), (0.517, 1.013, 0.422), band_teal, 0.037)
    box((-0.685, 0.039, 0.561), (0.573, 1.117, 0.137), slipred, 0.051)
    place_seat("Seat", (-0.644, 0.039, 0.6295), P / 2)
    blocker((-0.695, 0.039, 0.381), (0.523, 1.091, 0.497))
    cyl((0.361, 0.039, 1.426), 0.189, 0.153, band_navy, X, n=16)
    cyl((0.283, 0.039, 1.426), 0.147, 0.065, lemonbrass, X, n=14)
    ell((0.237, 0.039, 1.426), (0.041, 0.122, 0.122), "J1d495c", n=13, m=7)
    box((0.376, 0.039, 1.852), (0.081, 0.564, 0.249), band_navy, 0.028)
    with part("Flash", (0.343, 0.039, 1.852)):
        box((0.332, 0.039, 1.852), (0.031, 0.497, 0.184), "Lffefd2", 0.011)
        bulb(
            "FlashBulb",
            (0.296, 0.039, 1.852),
            "fff8e4",
            5.046,
            2.34,
            (-0.718, 0.039, 1.472),
            46,
        )
    socket("Lens", (0.19, 0.039, 1.426))
    for s in sides:
        box((0.731, s * 0.773, 1.248), (0.439, 0.084, 1.343), band_navy, 0.011)
        for z in [0.776, 1.76]:
            for px in [0.577, 0.881]:
                bolt((px, s * 0.818, z), 0.021, V(Y) * s, brass)
    for i in range(3):
        plate(
            (0.731, -0.832, 1.718 - 0.244 * i),
            0.338,
            0.227,
            0.031,
            0.011,
            bone,
            region=(i * 33 + 0.9, 0, 32, 63),
            bevel=0.004,
        )
    disk((0.73, -0.821, 1.004), 0.087, 0.074, gilt, n=12)
    disk((0.73, -0.861, 1.004), 0.045, 0.036, slipred, n=10)
    box((0.731, -0.819, 0.761), (0.42, 0.124, 0.141), iron, 0.007)
    box((0.731, -0.883, 0.768), (0.36, 0.021, 0.064), ink, 0.005)
    box((0.731, -0.891, 0.669), (0.435, 0.324, 0.051), lemonbrass, 0.01)
    with part("PrintOut", (0.731, -0.903, 0.766)):
        plate(
            (0.731, -0.970, 0.759),
            0.302,
            0.157,
            0.008,
            0.005,
            sugar,
            region=(0.24, 0, 99, 63),
            rot=mat((0.36, 0, 0)),
            bevel=0.002,
        )
    box((0, 0, 2.414), (2.237, 1.992, 0.223), band_teal, 0.047)
    blocker((0, 0, 2.431), (2.207, 1.939, 0.204))
    for s in sides:
        plate(
            (0, 0.616 * s, 2.602),
            2.016,
            0.561,
            0.141,
            0.109,
            lemonbrass,
            region=(0, 65, 100, 34),
            rot=mat((P / 2, 0, 0 if s < 0 else P)),
        )
        for x in row(9, 0.219):
            ell((x, s * 0.959, 2.422), 0.067, gilt, n=8, m=4)
    for i in range(6):
        x = -0.839 + i * 0.213
        y = -0.612 - i * 0.058
        key = "Fold" + str(i)
        with part(key, (x, y, 2.296)) if i else nullcontext(), at((x, y, 0)):
            grid = []
            for j in range(4):
                grid.append(
                    [
                        (
                            u * 0.138,
                            y2,
                            0.288 + 2.002 * j / 3 + 0.031 * cos(u * 6) * (1 - j / 3),
                        )
                        for u in [k / 5 - 1 for k in range(11)]
                        for y2 in [0.014 * cos(u * P)]
                    ]
                )
            surface(
                grid, ["Fad2845", "Fce354b"][i % 2], back="F8a2333", thickness=0.008
            )
            for u in [-1, 1]:
                tube([grid[k][5 + 5 * u] for k in range(4)], 0.007, "F922231", n=5)
            tube(grid[0], 0.011, lemonbrass, n=5)
            box((0, 0, 2.286), (0.071, 0.037, 0.031), gun, 0.006)
            if i == 5:
                tube(
                    [
                        (0.116, -0.02, 1.034),
                        (0.116, -0.062, 1.094),
                        (0.116, -0.062, 1.203),
                        (0.116, -0.02, 1.262),
                    ],
                    0.012,
                    gilt,
                    n=6,
                )
        if i:
            motion(key, "x", [-0.191 * i, 0], "slide")
    note(
        drive_ratios={"Fold5": {"Fold" + str(i): i / 5 for i in range(1, 5)}},
        clearance=["Fold" + str(i) for i in range(1, 6)],
        display_pose={"Fold5": -0.955},
        photo="PrintOut",
    )


def balloons():
    edit(
        "Inflated a cluster of seven pear-shaped balloons, each with a tied neck and its own coloured cord. All the lines converge at a single brass swivel on a weighted gift box, so the entire bunch can lean together."
    )
    box((0, 0, 0.166), (0.539, 0.451, 0.332), band_teal, 0.038)
    box((0, 0, 0.301), (0.57, 0.489, 0.086), band_red, 0.019)
    box((0, 0, 0.175), (0.113, 0.505, 0.351), lemonbrass, 0.011)
    box((0, 0, 0.175), (0.578, 0.101, 0.357), lemonbrass, 0.012)
    ribbons((0, -0.259, 0.239), scale=0.456, swatch="Fef9d1d", tail=0.521)
    cyl((0, 0, 0.366), 0.081, 0.05, gilt, n=10)
    blocker((0, 0, 0.171), (0.55, 0.471, 0.342))
    with part("Bundle", (0, 0, 0.398)):
        for i in range(7):
            a = i * T / 6
            p = (
                rad(a, 0.754, 2.341 + (0.394 if i % 2 else 0) + 0.12 * cos(i))
                if i < 6
                else V((0, 0, 3.146))
            )
            c = ["eb5541", "fea628", "39a99b", "ff8592", "f18937", "4496c6", "e43a5c"][
                i
            ]
            rot = axes(p - V((0, 0, 0.381)))
            mouth = p + rot @ V((0, 0, -0.513))
            tube(
                [(0, 0, 0.398), mouth * 0.53 + V((0.051, -0.029, 0.139)), mouth],
                0.009,
                "F" + c,
                n=5,
            )
            with at(p, rot):
                turned(
                    O,
                    [
                        (0.031, -0.533),
                        (0.056, -0.479),
                        (0.141, -0.388),
                        (0.279, -0.20),
                        (0.344, -0.034),
                        (0.357, 0.116),
                        (0.308, 0.256),
                        (0.206, 0.367),
                        (0.11, 0.403),
                        (0.043, 0.414),
                    ],
                    gloss(c),
                    n=16,
                )
                cyl((0, 0, -0.564), 0.063, 0.077, "F" + c, n=8, r2=0.023)
                ring((0, 0, -0.516), 0.037, 0.014, "F" + c, n=9, k=5)
                if i % 2:
                    tube(
                        [rad(j * 0.887, 0.047, -0.589 - 0.021 * j) for j in range(16)],
                        0.008,
                        "F" + c,
                        n=5,
                    )
    motion("Bundle", "x", [-23, 23])
    note(clearance=["Bundle"], swivel="Bundle")


def soundbox():
    edit(
        "Cut a curved baffle and a moulded bass horn into a teal PA cabinet. The two woofers travel inside separate rubber surrounds. Added a carrying grip, jack plate, coiled cable and a locking tripod stand."
    )
    for j in range(3):
        a = T * j / 3 + 0.559
        low = rad(a, 0.619, 0.042)
        high = V((0, 0, 0.843))
        stick(low, high, 0.035, band_navy, n=8)
        bar_bound(low, high, 0.038)
        stick(low.lerp(high, 0.304), (0, 0, 0.43), 0.019, gun, n=8)
        cyl(low, 0.068, 0.084, rubber, n=9)
    cyl((0, 0, 0.857), 0.053, 0.927, steel, n=11)
    for z in [0.433, 0.811, 1.226]:
        cyl((0, 0, z), 0.083, 0.1, band_navy, n=10)
        disk((0, -0.089, z), 0.021, 0.093, brass, n=7)
    round_post((0, 0, 0.826), 0.056, 1.04)
    press(
        O,
        [
            (1.303, 0.804, 0.498, 0.069),
            (1.388, 0.933, 0.621, 0.081),
            (2.827, 0.945, 0.638, 0.117),
            (2.884, 0.819, 0.571, 0.098),
        ],
        band_teal,
    )
    blocker((0, 0, 2.094), (0.914, 0.621, 1.528))
    flat_panel((0, -0.328, 2.099), 0.847, 1.424, 0.092, 0.074, band_navy)
    for j in range(2):
        z = 1.807 + 0.587 * j
        scale = [1.0, 0.733][j]
        key = "Bass" if not j else "Midrange"
        with at((0, -0.371, z), axes(F), scale):
            cyl(O, 0.343, 0.031, "182233", n=21)
            for r, w, c in [(0.328, 0.019, lemonbrass), (0.289, 0.026, rubber)]:
                ring((0, 0, 0.037), r, w, c, n=20, k=6)
            with part(key, (0, 0, 0.046)):
                turned(
                    O,
                    [(0.031, 0.047), (0.254, 0.096), (0.255, 0.108), (0.064, 0.078)],
                    "2d3853",
                    n=18,
                )
                ell((0, 0, 0.078), (0.117, 0.117, 0.041), rubber, n=13, m=6)
            for k in range(8):
                bolt(rad(T * k / 8, 0.327, 0.059), 0.014, Z, steel)
        motion(key, "z", [-0.013, 0.012], "slide")
    for s in sides:
        with at((s * 0.476, 0, 2.22), SIDE):
            box(O, (0.339, 0.278, 0.061), band_navy, 0.012)
            tube(
                [(-0.13, 0, 0), (-0.091, 0, 0.069), (0.091, 0, 0.069), (0.134, 0, 0)],
                0.027,
                rubber,
                n=7,
            )
        disk((s * 0.274, -0.376, 2.689), 0.066, 0.04, blueblack_audio, n=13)
        disk((s * 0.274, -0.407, 2.689), 0.046, 0.027, brass, n=11)
    flat_panel((0, -0.377, 2.708), 0.357, 0.119, 0.076, 0.016, lemonbrass)
    enamel((0, -0.418, 2.707), "QUAY", 0.074, blueblack_audio, 0.017, name=None)
    box((0, 0.308, 2.009), (0.564, 0.084, 0.814), band_navy, 0.023)
    for k in range(6):
        box((0, 0.36, 2.291 - 0.048 * k), (0.408, 0.046, 0.019), gun, 0.003)
    for x in row(3, 0.158):
        disk((x, 0.379, 1.964), 0.048, 0.074, lemonbrass, n=10)
    disk((0.118, 0.387, 1.743), 0.066, 0.164, rubber, n=11)
    tube(
        [
            (0.118, 0.459, 1.743),
            (0.149, 0.547, 1.684),
            (0.193, 0.532, 1.404),
            (0.141, 0.441, 1.249),
            (0.019, 0.239, 1.197),
            (0.009, 0.087, 1.179),
            (-0.063, 0.031, 0.408),
            (-0.213, 0.112, 0.021),
        ],
        0.017,
        rubber,
        n=6,
    )
    for z in [0.021, 0.049, 0.078]:
        with at((-0.537, 0.163, z), (0, 0, z * 3), (0.967, 0.763, 1)):
            ring(O, 0.341, 0.018, rubber, n=19, k=6)
    socket("Jack", (-0.676, 0.399, 0.024))
    note(clearance=["Bass", "Midrange"], drive_ratios={"Bass": {"Midrange": 0.71}})


blueblack_audio = "M23344d"


def parade_drum():
    edit(
        "Stretched two calfskin heads over a turned cherry shell, with eight adjustable tension rods and a raised sun badge on the rear head. Both felt beaters pivot toward the skin and stop just short of contact."
    )
    h = 0.93
    for s in sides:
        y = s * 0.286
        for t in sides:
            p = (t * 0.721, y, 0.056)
            q = (t * 0.39, y, 0.684)
            stick(p, q, 0.048, band_teal, n=8)
            bar_bound(p, q, 0.048)
            cyl(p, 0.069, 0.112, rubber, n=9)
            disk(q, 0.066, 0.198, brass, n=10)
        disk((0.684 * s, 0, 0.143), 0.042, 0.647, gun, n=8)
    disk((0, 0, h), 0.633, 0.821, band_red, n=32)
    round_post((0, 0, h), 0.662, 0.956, Y)
    for s in sides:
        disk((0, s * 0.428, h), 0.632, 0.059, "Fffdfae", n=27)
        ring((0, s * 0.429, h), 0.652, 0.052, gilt, Y, n=25, k=7)
        ring((0, s * 0.463, h), 0.567, 0.013, band_teal, Y, n=26, k=6)
        ring((0, s * 0.187, h), 0.632, 0.019, lemonbrass, Y, n=25, k=6)
    for i in range(8):
        a = i * T / 8 + P / 8
        x, z = 0.659 * cos(a), h + 0.659 * sin(a)
        disk((x, 0, z), 0.019, 0.905, steel, n=7)
        for s in sides:
            disk((x, s * 0.459, z), 0.038, 0.067, band_teal, n=7)
    with at((0, 0.453, h), axes(Y)):
        poly(star_points(0.476, 0.711, 12), 0.009, 0.012, band_red)
        cyl((0, 0, 0.021), 0.279, 0.018, gilt, n=22)
        poly(star_points(0.222, 0.517), 0.035, 0.016, band_teal)
    for s, key in zip(sides, ["L", "R"]):
        a = V((0.365 * s, -0.794, 0.353))
        b = V((0.221 * s, -0.794, 1.036))
        stick((s * 0.562, -0.286, 0.353), (s * 0.481, -0.739, 0.353), 0.027, gun, n=9)
        bearing((s * 0.481, -0.794, 0.353), 0.034, 0.071, 0.087, brass, X)
        with part("Mallet" + key, a):
            cyl((s * 0.437, -0.794, 0.353), 0.024, 0.211, steel, X, n=9)
            cyl((s * 0.551, -0.794, 0.353), 0.042, 0.043, band_red, X, n=9)
            stick(a.lerp(b, -0.211), b, 0.031, board("b9723d"), 0.022, n=9)
            stick(a.lerp(b, -0.244), a.lerp(b, 0.119), 0.041, band_teal, n=9)
            stick(a.lerp(b, 0.754), a.lerp(b, 0.884), 0.037, gilt, n=9)
            ell(b, 0.098, shell, n=12, m=7)
        motion("Mallet" + key, "x", [-20, 12])
    note(clearance=["MalletL", "MalletR"])


def kingfisher():
    edit(
        "Illustrated a kingfisher in flight across a bowed diamond sail with a warm sun and river ripples. Bound the bamboo spars at four corners. Added a three-line bridle, a tow point and a trailing ribbon with six bows."
    )
    a = Print("319fa5", 512, 512)
    a.disk("ee9c37", 50, 69, 24, 22)
    a.disk("ffe69c", 50, 69, 22, 20)
    a.fill("296d91", [(0, 0), (100, 0), (100, 29), (0, 49)])
    for i in range(5):
        for j in range(5):
            x = 13 + 19 * i + 5 * (j % 2)
            y = 12 + j * 6
            a.line(
                "8bd3b1",
                1.141,
                (x - 6, y + 1),
                (x - 3, y),
                (x, y + 0.4),
                (x + 4, y + 1.7),
            )
    a.fill(
        "1d3855",
        [
            (52, 38),
            (58, 58),
            (60, 78),
            (65, 84),
            (66, 69),
            (75, 78),
            (72, 66),
            (82, 73),
            (79, 60),
            (88, 64),
            (81, 51),
            (71, 43),
            (64, 43),
            (62, 31),
        ],
    )
    a.fill("154d72", [(73, 42), (87, 46), (66, 33), (57, 39)])
    a.fill("fff1b8", [(33, 46), (41, 56), (53, 56), (69, 41), (54, 33), (41, 37)])
    a.fill(
        "de4a21", [(34, 48), (42, 54), (47, 49), (54, 45), (65, 43), (54, 34), (42, 35)]
    )
    a.fill("213451", [(10, 42), (37, 49), (38, 46), (34, 44)])
    a.disk("135b81", 38, 52, 9.5, 7)
    a.disk("fff0bc", 35, 52, 4.9, 3.6)
    a.disk("273349", 34, 52, 2.91, 2.23)
    a.disk("fff4da", 33, 53, 1.1, 0.84)
    a.fill(
        "17557b",
        [
            (56, 43),
            (63, 49),
            (55, 66),
            (50, 74),
            (32, 81),
            (32, 76),
            (39, 70),
            (24, 74),
            (28, 66),
            (36, 61),
            (21, 62),
            (25, 57),
            (43, 53),
        ],
    )
    for i in range(3):
        a.line(
            "5ebdba",
            2.8,
            (31 + 2.8 * i, 59 + 8 * i),
            (41 + 2.4 * i, 57 + 5 * i),
            (55, 47),
        )
    a.line("1c385e", 2.36, (50, 0), (100, 56), (50, 100), (0, 56), loop=True)
    with at((0, 0, 1.953), axes(F)):
        # Sections bow out from the central spine.
        for side in sides:
            with at(scale=(side, 1, 1)):
                rows = [
                    [(0, -0.869, 0.146), (0, 0.103, 0.146), (0, 0.869, 0.146)],
                    [
                        (0.421, -0.383, 0.101),
                        (0.421, 0.103, 0.101),
                        (0.421, 0.486, 0.101),
                    ],
                    [(0.842, 0.103, 0.021)],
                ]
                verts = sum(rows, [])
                faces = [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 4), (4, 6, 5)]
                uv = [(0.5 + side * x / 1.684, 0.5 + y / 1.738) for x, y, z in verts]
                illustrated(verts, faces, uv)
                other = [(x, y, z - 0.008) for x, y, z in verts]
                illustrated(other, [tuple(reversed(f)) for f in faces], uv)
                for v in [0, 2]:
                    tube([row[v] for row in rows[:-1]] + rows[-1], 0.019, organza, n=6)
        tube(
            [
                (-0.843, 0.103, 0.011),
                (-0.421, 0.103, 0.091),
                (0, 0.103, 0.137),
                (0.421, 0.103, 0.091),
                (0.843, 0.103, 0.011),
            ],
            0.018,
            board("ffcc6a"),
            n=7,
        )
        cyl((0, 0, 0.122), 0.018, 1.769, board("ec924b"), Y, n=7)
        for p in [(0, 0.721, 0.139), (0.646, 0.103, 0.055), (-0.646, 0.103, 0.055)]:
            stick(p, (0, 0.048, 0.536), 0.009, hemp, n=6)
        ring((0, 0.048, 0.549), 0.033, 0.009, gilt, Y, n=10, k=5)
        socket("Tow", (0, 0.047, 0.55))
    chain = [
        (0.093 * sin(k * 0.226), 0.045 * sin(k * 0.501), 1.093 - 1.073 * k / 36)
        for k in range(37)
    ]
    tube(chain, 0.011, hemp, n=6)
    for i in range(6):
        with at(chain[i * 6 + 4], (0.0, 0.269 * sin(i * 5), 0.356 * cos(i * 5))):
            for s in sides:
                with at(scale=(s, 1, 1)):
                    poly(
                        [(0, 0), (0.166, -0.058), (0.121, 0.017), (0.161, 0.073)],
                        0,
                        0.018,
                        carnival[i],
                        F,
                    )
            ell(O, 0.044, lemonbrass, n=7, m=4)


def streamers():
    edit(
        "Made a five-colour confetti stand with hollow flared mouths, padded clamps and side handles. A separate spray of curled streamers and paper diamonds sits over each tube. Each nozzle has its own origin and direction marker."
    )
    box((0, 0, 0.134), (1.891, 0.702, 0.268), band_teal, 0.047)
    blocker((0, 0, 0.136), (1.878, 0.691, 0.272))
    for s in sides:
        tube(
            [
                (s * 0.933, -0.201, 0.144),
                (s * 1.066, -0.201, 0.144),
                (s * 1.086, -0.161, 0.144),
                (s * 1.086, 0.161, 0.144),
                (s * 1.071, 0.203, 0.144),
                (s * 0.933, 0.203, 0.144),
            ],
            0.027,
            lemonbrass,
            n=7,
        )
        for x in row(9, 0.198):
            with at((x, s * 0.352, 0.136), axes(V(Y) * s)):
                poly(star_points(0.064), 0, 0.016, gilt)
    for j, x in enumerate(row(5, 0.363)):
        tag = "Tube" + str(j + 1)
        key = "Paper" + str(j + 1)
        with at((x, 0, 0.291), (0, 0.209 * (j - 2), 0)):
            hue = carnival[(2 * j) % 5]
            c = "J" + hue[-6:]
            h = 0.677 + 0.046 * sin(j * 2.07)
            turned(
                O,
                [
                    (0.097, -0.056),
                    (0.132, 0.082),
                    (0.12, h * 0.6),
                    (0.178, h),
                    (0.157, h + 0.014),
                    (0.119, h * 0.777),
                    (0.101, 0.089),
                ],
                c,
                n=16,
            )
            ring((0, 0, h), 0.169, 0.021, gilt, n=15, k=6)
            ring((0, 0, h * 0.619), 0.125, 0.016, gilt, n=14, k=5)
            cyl((0, 0, 0.089), 0.143, 0.091, band_navy, n=11)
            for s in sides:
                with at((0, 0.128 * s, h * 0.397), axes(V(Y) * s)):
                    poly(star_points(0.087), 0, 0.026, sugar)
            socket(tag, (0, 0, h))
            socket(tag + "Aim", (0, 0, h + 1))
            round_post((0, 0, h * 0.5), 0.127, h)
            with part(key, (0, 0, h)), at((0, 0, h)):
                for k in range(2):
                    a = k * P + j * 1.58
                    path = []
                    right = []
                    for i in range(21):
                        u = i / 20
                        b = u * 11.829 + a
                        path.append(
                            rad(
                                a,
                                0.063 + 0.379 * u,
                                0.067 + u * (2.07 + 0.212 * j * 0.1 - 1.376 * u),
                            )
                            + rad(b, 0.096 * u, 0.036 * sin(b))
                        )
                        right.append(rad(b))
                    strip(path, 0.033, 0.006, carnival[(k + j + 1) % 6], right)
                for i in range(22):
                    f = (i + 0.5) / 22
                    p = rad(i * 2.399 + j, 0.46 * f, f * 1.26 + spread(0.042, 0.203))
                    box(
                        p,
                        (0.063, 0.013, 0.112),
                        carnival[(i + j * 2) % 6],
                        0,
                        (spread(-1.3, 1.3), spread(-1.73, 1.73), spread(-2.4, 2.4)),
                    )
        group_record("confetti", dict(source=key, origin=tag, aim=tag + "Aim"))


def gala():
    edit(
        "Stitched a two-sided FINISH banner between tapered posts. Wrapped the checker stripe around real curved fabric, rolled contrasting hems and laced all four corners to brass rings. Marked the timing line and left room for the tallest cake."
    )
    a = Print(band_red, 1024, 256)
    a.rect("862337", 50, 50, 100, 96)
    a.rect("e33236", 50, 50, 100, 89)
    for s in sides:
        for i in range(7):
            for j in range(9):
                x = 50 + s * (47.95 - 2.91 * i)
                a.rect(
                    "fff2c9" if (i + j) % 2 else "162f44",
                    x,
                    5.55 + j * 11.11,
                    2.92,
                    11.12,
                )
        for c, y in [(gilt, 22), (shell, 50), (gilt, 78)]:
            a.fill(
                c,
                [
                    (50 + s * 25.081 + x * 0.25, y + h)
                    for x, h in star_points(9.447, 0.483)
                ],
            )
    a.text("a32835", "FINISH", 50.42, 47.7, 41.39, 61.8, slant=0.113)
    a.text("fffae3", "FINISH", 50, 52, 41.382, 61.82, slant=0.113)
    width = 8.644
    for s in sides:
        x = s * 4.571
        festival_post(x, 6.723)
        for z in [4.808, 6.381]:
            cyl((x, 0, z), 0.114, 0.096, gilt, n=10)
            ring((s * 4.449, 0, z), 0.079, 0.021, brass, Y, n=12, k=5)
            tube(
                [
                    (s * 4.424, 0, z - 0.043),
                    (s * 4.241, 0, z),
                    (s * 4.428, 0, z + 0.05),
                ],
                0.02,
                hemp,
                n=6,
            )
        poly([(x, 6.433), (x + s * 0.552, 6.54), (x, 6.735)], 0, 0.019, organza, F)

    def sail(u, v, d=0):
        bow = sin(P * u)
        return (
            (u - 0.5) * width,
            d
            + bow
            * (0.068 * sin(7.37 * u + v * 1.841) + 0.043 * sin(T * u * 5 + 0.673 * v)),
            4.676 + v * 1.82 - bow * (0.253 + 0.058 * cos(P * v)),
        )

    n = 40
    m = 8
    for s in sides:
        verts = [
            sail(i / n, j / m, 0.009 * s) for j in range(m + 1) for i in range(n + 1)
        ]
        uv = [
            (i / n if s < 0 else 1 - i / n, j / m)
            for j in range(m + 1)
            for i in range(n + 1)
        ]
        faces = []
        for j in range(m):
            for i in range(n):
                k = i + j * (n + 1)
                faces.append((k, k + 1, k + 2 + n, k + 1 + n)[::-s])
        illustrated(verts, faces, uv)
    for t in [0, 1]:
        tube([sail(i / n, t) for i in range(n + 1)], 0.023, lemonbrass, n=6)
        tube([sail(t, i / m) for i in range(m + 1)], 0.029, band_teal, n=7)
        for v in [0.078, 0.93]:
            disk(sail(t, v), 0.046, 0.059, gilt, n=8)
    for j in range(6):
        a = V(sail(j / 6, 0))
        b = V(sail((j + 1) / 6, 0))
        blocker((a + b) * 0.5 + V((0, 0, 0.961)), (1.444, 0.157, 1.757))
    socket("Passage", O)
    socket("Finish", O)
    note(opening=[8.064, 4.278], line=[[-4.195, 0, 0], [4.195, 0, 0]])
