"""Vehicle accessories made at the size of Bluebell's glovebox, in millimetres."""

from craft14 import *


def dashpad(r=37, paint=teal, ridge=honey_gold):
    lathe(O, [(r - 3, 0), (r, 1.8), (r, 5.1), (r - 4, 7)], rubber, 26)
    lathe(O, [(r - 4, 5), (r - 3, 7), (r - 7, 9), (r * 0.55, 10)], gloss(paint), 26)
    ring((0, 0, 6), r - 2, 1.05, ridge, Z, 28)


def soft_arm(a, b, r, c):
    stick(a, b, r, c, r * 0.88)
    ell(a, r, c)
    ell(b, r * 0.89, c)


def bobble_bear():
    edit(
        "Sculpted a waving postal cub in a peaked cap and knotted red scarf. The head, brass badge and button visor nod together over the coiled neck spring and small adhesive pad."
    )
    dashpad()
    for s in sides:
        ell((s * 16, -14, 20), (12, 14, 12), "aaf6a3a", (0, -0.34 * s, 0))
        ell((s * 16, -26, 21), (7, 3, 8), "Ff3ca91")
        for i in [-1, 0, 1]:
            ell((s * 16 + i * 4, -26, 27), (1.75, 1.61, 2.2), cream, n=6, m=4)
    ell((0, 0, 40), (23, 20, 29), "ac98a4e", n=16)
    ell((0, -14, 39), (16, 8, 19), sand)
    soft_arm((-14, 0, 52), (-33, -9, 33), 9.6, "ab97942")
    soft_arm((16, 0, 51), (37, -8, 61), 9.6, "ab97942")
    for x, y, z in [(-33, -11, 33), (37, -11, 61)]:
        ell((x, y - 5, z), (6, 3.7, 6), sand)
    ell((0, 18, 30), 7, "aac673a")
    spring((0, 0, 61), (0, 0, 79), 7.6, 1.52, 3, gun)
    stick((0, 0, 62), (0, 0, 82), 4.2, gun)
    with part("Nod", (0, 0, 74)):
        ring((0, 0, 74), 15, 6, "Fe13e31")
        strip([(9, -13, 75), (15, -18, 67), (14, -20, 59)], 7, 3.3, "Fd13b42")
        with at((0, 0, 102), rot=(-0.03, 0, -0.067)):
            cub(O, 39, oak, True)
            ell((0, 0, 24), (31, 30, 15), "F197e80", n=16, q=0.78)
            twirl((0, 0, 35), 4.3, 8, bronze, Z, 12)
            ell((0, -23, 17), (33, 24, 4), gloss(pine), n=16)
            twirl((0, -30, 26), 7, 4, honey_gold)
            star((0, -33, 26), 4.7, ivory, 2)
            for s in sides:
                rivet((s * 29, -8, 20), 2.3, (s, 0, 0), light_gold)
    motion("Nod", "x", [-11, 12])


def lookout_penguin():
    edit(
        "Knitted a pom-pom hat and striped scarf for a little sentry with a white mask, two-piece beak, flared wings and webbed feet. One flipper salutes from its shoulder."
    )
    dashpad(38, ice, steel)
    for s in sides:
        with at((s * 14, -17, 13), rot=(0, 0, s * 0.19)):
            ell(O, (13, 20, 5.6), gloss("ffb435"))
            for j in range(3):
                ell(((j - 1) * 7, -16, 1), (5, 7, 4), orange)
    turned(
        O,
        [(19, 13), (29, 22), (34, 45), (31, 69), (30, 80), (25, 91), (16, 97)],
        "a1b324a",
        24,
        warp=lambda a, r, z, i: (r * cos(a), r * 0.93 * sin(a), z),
        shade=lambda a, r, z, i: mix("162336", "305378", i * 0.13),
    )
    ell((0, -20, 44), (26, 14, 31), "Fffeece", n=16)
    for s in sides:
        ell((s * 11, -24, 76), (15, 10, 18), ivory, (0, 0.3 * s, 0))
        peeper((s * 12, -33, 79), 5)
        ell((s * 18, -31, 72), (5, 2, 3), pink)
    ell((0, -36, 69), (9, 9, 5), gloss("ffa02a"))
    ell((0, -35, 66), (8, 7, 3), gloss("e97020"))
    ell((-31, -4, 45), (9, 11, 23), "a234572", (0.06, 0.358, 0))
    with part("Flipper", (29, -3, 59)):
        ell((35, -6, 46), (9, 11, 21), "a234572", (0.15, -0.426, 0))
    motion("Flipper", "z", [-10, 81])
    ring((0, 0, 61), 31.5, 5.6, "Fc8333d")
    ring((0, 0, 60), 36.7, 1.25, white, n=24)
    with at((19, -28, 47), rot=(0, -0.14, 0.31)):
        tile(O, 14, 31, 8, "Fde433f", 4)
        for z in [-6, -11]:
            tile((0, -4, z), 14, 2, 2, vanilla, 1)
        for x in row(5, 2.75):
            stick((x, 0, -13), (x, 0, -22), 1.1, vanilla, n=5)
    with at((0, 0, 91), rot=(0, 0.157, 0)):
        lathe(O, [(26, -2), (31, 4), (27, 14), (21, 20), (12, 24)], "Fd83a39", 24)
        ring(O, 28, 5.6, "afff4d8", n=24)
        for i in range(14):
            with at(rot=(0, 0, T * i / 14)):
                curl(
                    [(28, 0, 0), (30, 0, 12), (15, 0, 23), (6, 0, 24)],
                    1.3,
                    "Fed6049",
                    6,
                    5,
                )
        ell((7, 0, 25), 9, "afffdea")
        for i in range(8):
            ell(
                (8 + 7 * cos(i * T / 8), 7 * sin(i * T / 8), 25 + i % 3),
                (4, 4, 5),
                "afffdea",
                n=7,
            )


def dashboard_compass():
    edit(
        "Tilted a brass marching compass on a fitted walnut wedge. Engraved 72 divisions, the rose and cardinal points into the deep-green dial. The needle turns around the inclined spindle below the glass."
    )
    dashpad(56, wood)
    with at((0, 0, 38), rot=(0.437, 0, 0)):
        lathe(
            O,
            [
                (49, -11),
                (55, -8),
                (56, -3),
                (56, 8),
                (52, 12),
                (49, 9),
                (49, 5),
                (45, 3),
            ],
            honey_gold,
            40,
        )
        ring((0, 0, 11), 52, 2, light_gold, n=40)
        twirl((0, 0, 4), 48, 4, gloss(pine), Z, 36)
        art = Print("0f4547", 264)
        for r, c in [(47, cream), (46, pine), (29, cream), (28, pine)]:
            art.disk(c, 50, 50, r)
        for j in range(72):
            a = T * j / 72

            def tick(r, b=a):
                return (50 + r * sin(b), 50 + r * cos(b))

            art.line(
                vanilla,
                1.1 if not j % 3 else 0.66,
                tick(41 if not j % 3 else 43),
                tick(46),
            )
            if not j % 9:
                extent = 31 if not j % 18 else 20
                art.fill(
                    "ffc772",
                    [(50, 50), tick(11, a - 0.525), tick(extent), tick(11, a + 0.525)],
                )
                art.fill("df892f", [(50, 50), tick(11, a - 0.525), tick(extent)])
            if not j % 18:
                art.text(white, "NESW"[j // 18], *tick(36), 7, 8.3)
        print_face((0, 0, 6.36), 96, 96, oval(0, 0, 48, n=40), Z)
        twirl((0, 0, 12.7), 52, 1.7, "Tbfedff", Z, 40)
        twirl((0, 57, 0), 9, 16, bronze, Y, 16)
        for z in row(4, 2.6):
            ring((0, 58 + z, 0), 8.5, 1, light_gold, Y, n=16)
        with part("Needle", (0, 0, 8)):
            with at(rot=(0, 0, -0.32)):
                for s in sides:
                    poly(
                        [(-6, 0), (6, 0), (0, s * 40)],
                        8.3,
                        2.8,
                        gloss(red if s > 0 else white),
                    )
                twirl((0, 0, 8), 6, 6, pewter, Z, 18, 1)
        oblique("Needle", Z)
    # Flat lower face and inclined upper support follow the dial.
    skin(
        [
            [
                (
                    r * cos(a * T / 28),
                    r * sin(a * T / 28),
                    z + tilt * r * sin(a * T / 28),
                )
                for a in range(28)
            ]
            for r, z, tilt in [(37, 7, 0), (42, 17, 0.17), (39, 31, 0.4)]
        ],
        board(wood),
    )


def sweetpea_clip():
    edit(
        "Cut a sprung double jaw for the vent and curled a stitched pod around three peas. Gave each pea its own expression and tucked a spiral tendril and folded leaf into the stalk."
    )
    socket("Clip", (0, 32.8, 0))
    tile((0, 7, 0), 70, 23, 12, gun, 6)
    for s in sides:
        with at((s * 23, 0, 0), SIDE):
            poly(
                [
                    (8, -7),
                    (31, -7),
                    (31, -3),
                    (15, -2),
                    (15, 2),
                    (31, 3),
                    (31, 7),
                    (8, 7),
                ],
                0,
                9,
                iron,
            )
            for j in sides:
                twirl((30, 5 * j, 0), 2.8, 9, rubber, Z, 8)
    ell((0, 0, -3), (60, 16, 16), "F1f5748", (0, -0.107, 0), n=18)
    for j, x in enumerate([-34, 0, 34]):
        with at((x, -10, 11 + x * 0.16), rot=(0, -0.09 * j, 0)):
            c = ["96c34a", mint, "65a54e"][j]
            ell(O, 18.9, "a" + c, n=14, m=8)
            for s in sides:
                if j == 2 and s > 0:
                    crescent((s * 6, -17, 2), 3, choc, 0.93, True)
                else:
                    peeper((s * 6, -17, 3), 2.15)
                ell((s * 10, -16, -1), (3, 1.8, 1.6), pink)
            if j != 1:
                crescent((0, -18, -1), 3.4, choc, 0.74)
            else:
                ell((0, -18, -1), (1.6, 1.3, 2.1), choc)
    edge = bez([(-57, 0, -7), (-60, -31, -22), (48, -32, -18), (59, -7, 11)], 20)
    tube(edge, [6 + 6 * sin(P * i / 20) for i in range(21)], "F37845e", n=10)
    tube([(x, y - 5, z + 5) for x, y, z in edge], 2.3, "F9ac345")
    curl(
        [(49, 0, 6), (73, 0, 28), (67, 0, 50), (53, 0, 48), (52, 0, 37), (59, 0, 39)],
        1.9,
        lime,
    )
    lobe((51, 0, 9), (11, 26, 11), green, (0.14, 0.5, -0.944))
    flowerhead((-53, -16, -4), 7.5, ivory, lemon, n=5)


def pendant(z=0):
    socket("Cord", (0, 0, z))
    ring((0, 0, z - 5.44), 4.25, 1.33, bronze, F, 14)
    for s in sides:
        stick((s * 2, 0, z - 7), (s * 4, 0, z - 28), 1.32, "F653934", n=6)
    ell((0, 0, z - 29), (5, 3.7, 4), honey_gold)
    stick((-4, 0, z - 28), (4, 0, z - 28), 2, wood)


def fuzzy_sixes():
    edit(
        "Sewed a pair of rounded plush dice with cream pip insets and piped corners. The opposite faces add to seven. Each hangs on a separate length of cord with a brass eye."
    )
    pendant()
    for s in sides:
        p = (s * 40, -6 * s, -101 + 21 * s)
        col = red if s > 0 else cherry
        rot = (s * 0.21, -s * 0.19, s * 0.367)
        q = mat(rot) @ V((0, 0, 34)) + V(p)
        stick((0, 0, -29), q, 1.72, cream)
        with at(p, rot):
            press(
                O,
                [
                    (-32, 43, 43, 6),
                    (-29, 59, 59, 11),
                    (-22, 64, 64, 13),
                    (22, 64, 64, 13),
                    (29, 59, 59, 11),
                    (32, 43, 43, 6),
                ],
                "a" + col,
            )
            for j in sides:
                gasket((0, 0, 24 * j), 62, 62, 11, 1.3, "F" + tone(col, 0.8), Z)
            for n, a in [
                (1, Z),
                (6, (0, 0, -1)),
                (2, F),
                (5, Y),
                (3, X),
                (4, (-1, 0, 0)),
            ]:
                with at(rot=axes(a)):
                    for x, y in (
                        [(0, 0)] * (n % 2)
                        + [(-1, -1), (1, 1)] * (n >= 2)
                        + [(-1, 1), (1, -1)] * (n >= 4)
                        + [(-1, 0), (1, 0)] * (n == 6)
                    ):
                        twirl((x * 13, y * 13, 32), 4.3, 2, "Ffffadd", Z, 12, 0.6)
            ring((0, 0, 36), 5, 1.5, light_gold, F, 14)
            twirl((0, 0, 32), 6, 6, bronze, Z)


def copper_fox():
    edit(
        "Cut a folded copper charm with two-sided cloisonné cheeks, closed eyes and black ear tips. A real eyelet takes the cord. Below the nose hangs a fan of turquoise leather strips."
    )
    pendant()
    ring((0, 0, -38), 8, 2.5, honey_gold, F)
    with at((0, 0, -78)):
        outline = round_loop(
            [
                (-34, 9),
                (-34, 43),
                (-12, 30),
                (12, 30),
                (34, 43),
                (34, 9),
                (19, -14),
                (0, -28),
                (-19, -14),
            ],
            3,
            4,
        )
        poly(outline, 0, 9, copper, F)
        ring((0, 0, 31), 5, 2.4, light_gold, Y, 14)
        twirl((0, 0, 29), 6, 9, honey_gold)
        for s in sides:
            with at(rot=(0, 0, 0 if s < 0 else P)):
                for q in sides:
                    poly(
                        [
                            (q * x, z)
                            for x, z in [
                                (32, 9),
                                (27, 16),
                                (14, 6),
                                (0, -21),
                                (0, -26),
                                (17, -13),
                            ]
                        ],
                        5,
                        2.2,
                        gloss(ivory),
                        F,
                    )
                    poly(
                        [(q * 30, 36), (q * 30, 21), (q * 17, 28)],
                        5,
                        2.6,
                        gloss(wine),
                        F,
                    )
                    poly([(q * 34, 42), (q * 34, 33), (q * 26, 38)], 5, 2, ebony, F)
                    crescent((15 * q, -6, 5), 6.9, choc, 1.5)
                    ell((18 * q, -6, -2), (4.6, 2.2, 2.4), rose)
                tube(
                    [(x, -4.5, z) for x, z in outline], 1.11, light_gold, n=5, loop=True
                )
                ell((0, -6, -18), (6, 4, 4.6), gloss(ink))
                flare((0, -5, 18), 4, 7, light_gold)
        ring((0, 0, -29), 4, 1.65, bronze, F, 12)
        ell((0, 0, -35), (5, 5, 6), light_gold)
        for i in range(9):
            with at(rot=(0, 0, T * i / 9)):
                strip(
                    [(0, 0, -36), (0, 4, -45), (2, 7, -58 - i % 3)],
                    5,
                    1.31,
                    "F" + [pine, teal, "319b95"][i % 3],
                )
        twirl((0, 0, -41), 5.6, 4, honey_gold, Z, 16)


def citrus_freshener():
    edit(
        "Cut an eight-segment orange slice from illustrated card. Inked little juice cells and three ivory pips on the face, and a Port Clementine label on the reverse. A twisted strip of rind falls below."
    )
    pendant()
    for s in sides:
        stick((4 * s, 0, -28), (0, 0, -51), 1.4, "F75332f")
    art = Print("ffe9bd", 512, 256)
    for u in [25, 75]:
        art.disk("ec8722", u, 50, 25.4, 50.8)
        art.disk("ffdfac", u, 50, 23.7, 47.4)
    for j in range(8):
        a = T * j / 8

        def citrus(r, t):
            return (25 + r * sin(t), 50 + 2 * r * cos(t))

        art.fill(
            [orange, "faa72d"][j % 2],
            [citrus(2, a + 0.11), citrus(2, a + 0.71)]
            + [citrus(22, a + 0.74 - k * 0.068) for k in range(11)],
        )
        for i in range(6):
            angle = a + i * 0.11 + 0.14
            art.line(
                "ffcd75",
                0.36,
                citrus(4 + rng().random() * 5, angle),
                citrus(19 - rng().random() * 6, angle - 0.074),
            )
    art.disk("1f7561", 75, 50, 21, 42)
    art.text(lemon, "PORT", 75, 74, 19, 8.6)
    art.text(white, "CLEMENTINE", 75, 60, 36, 9)
    art.text("ffbd4d", "CITRUS", 75, 44, 29, 13)
    art.text("ffe8a7", "FRESH", 75, 29, 21, 8)
    art.rect(white, 75, 52, 31, 1.5)
    plate(
        (0, 0, -96),
        98,
        98,
        8,
        1,
        gloss(gold),
        loop=oval(0, 0, 49, n=40),
        region=(0, 0, 50, 100),
        back=(50, 0, 50, 100),
        bevel=1.3,
    )
    ring((0, -4, -55), 5.8, 2, light_gold, F, 14)
    for j in [1, 4, 7]:
        with at((0, -4, -96), rot=(0, T * (j + 0.51) / 8, 0)):
            ell((0, 0, 26), (2.8, 1.1, 5.3), gloss(ivory))
    lobe((6, -4, -57), (21, 44, 31), green, (1.4, 0.91, 0))
    tube([(8, -4, -55), (32, -5, -38), (39, -5, -33)], 1.3, lime, n=5)
    path = bez([(32, 0, -130), (34, 6, -149), (5, 11, -158), (16, -5, -183)], 16)
    strip(
        path,
        7.4,
        2.4,
        gloss(gold),
        [V((cos(i * 0.312), sin(i * 0.312), 0.12)) for i in range(17)],
    )


def tissue_whale():
    edit(
        "Cut a slot into the back of a blue felt whale. The tissues are folded panels with contrasting undersides. Stitched on a white belly, blush patches and two swept flukes above a flat adhesive pad."
    )
    puck((-13, 0, 4), 149, 96, 8, rubber, 30, 2)
    press(
        (-13, 0, 0),
        [
            (6, 163, 105, 35),
            (19, 185, 116, 41),
            (49, 200, 119, 51),
            (78, 193, 114, 44),
            (94, 164, 84, 35),
            (102, 119, 51, 19),
        ],
        "F267e98",
        n=8,
    )
    press(
        (-34, 0, 0),
        [(6, 122, 87, 29), (16, 154, 118, 44), (31, 157, 122, 47)],
        "Fffeec9",
        n=8,
    )
    for s in sides:
        y = 55 * s
        ell((84, s * 27, 68), (43, 19, 9), "F5aabd0", (s * 0.25, -0.61, s * 0.62))
        ell((2, y, 40), (37, 18, 11), "F69b6da", (0, 0.27, 0.18 * s))
        peeper((-67, y, 57), 7.3)
        ell((-52, 58 * s, 47), (9, 3, 5), pink)
        for k in range(10):
            x = -61 + 11 * k
            stick((x, 58 * s, 34), (x + 6, 58 * s, 34), 0.97, cream, n=5)
        curl(
            [(-109, 28 * s, 48), (-103, 41 * s, 38), (-80, 53 * s, 45)], 1.47, ink, 7, 6
        )
    puck((-17, 0, 103), 107, 36, 12, gloss(navy), 11, 4)
    puck((-17, 0, 109), 91, 21, 4, ink, 7)
    gasket((-17, 0, 108), 97, 27, 8, 2.1, sky, Z)
    for j in [-1, 1]:
        folds = [
            [(-46, 5 * j, 108), (-19, 2 * j, 108), (14, 5 * j, 108)],
            [(-49, 8 * j, 128), (-24, 2 * j, 127), (16, 9 * j, 134)],
            [
                (-64, 11 * j, 151 - 7 * j),
                (-20, 6 * j, 141 - 5 * j),
                (22, 14 * j, 159 - 3 * j),
            ],
        ]
        surface(folds, white, j > 0, ice, 1.5)


def folded_ferry():
    edit(
        "Folded the hull, prow and sail from separate sheets. Ran blue trim and a row of punched cabin lights along each gunwale. The red and yellow ferry tips on a brass trunnion between the waves."
    )
    dashpad(43, teal)
    for i, y in enumerate(row(4, 17)):
        ell((0, y, 12), (44, 12, 8), gloss([sky, aqua, ice, blue][i]), n=16)
    twirl((0, 0, 16), 6, 61, bronze, X, 14)
    with part("Rock", (0, 0, 16)):
        puck((0, 0, 19), 63, 15, 8, vanilla)
        for s in sides:
            with at((0, 0, 19), rot=(s * -0.35, 0, 0)):
                offset = -7 * s
                poly([(-31, 0), (-68, 37), (68, 37), (31, 0)], offset, 2.4, ivory, F)
                poly([(-31, 0), (-68, 37), (-13, 37)], offset - s * 1.4, 1.5, cream, F)
                poly(
                    [(-65, 34), (65, 34), (61, 30), (-61, 30)],
                    offset - s * 2,
                    1.5,
                    gloss(blue),
                    F,
                )
                for x in row(5, 15):
                    twirl((x, -offset + s * 1.4, 20), 3.5, 3, navy, F, 10)
                poly([(-63, 35), (0, 9), (52, 35)], offset + s * 2, 1, sand, F)
        stick((21, 0, 16), (21, 0, 128), 1.9, wood)
        ell((21, 0, 128), 3.3, honey_gold)
        poly([(-52, 50), (20, 53), (18, 111)], 0, 2.3, red, F)
        poly([(19, 114), (-13, 121), (19, 127)], 0, 2.1, sky, F)
        poly([(21, 54), (56, 53), (22, 97)], 0, 1.9, gold, F)
        for s in sides:
            with at(rot=(0, 0, 0 if s > 0 else P)):
                kiss((-2 * s, -1.75, 71), 8, vanilla)
    motion("Rock", "x", [-12, 12])


def cherry_sprite():
    edit(
        "Set five notched cherry petals around a smiling face and tipped both stamens with pollen. Two sculpted leaves flank the spring stem. The blossom dances from a pin behind the centre."
    )
    dashpad(36, leaf)
    for s in sides:
        with at(rot=(0, 0, s * 1.39)):
            lobe((0, 0, 10), (21, 42, 18), green if s > 0 else lime, (0.63, 0, 0), n=7)
            stick((0, 0, 10), (0, 31, 32), 1.42, leaf)
    curl([(0, 4, 9), (-14, 4, 41), (17, 8, 41), (0, 3, 83)], 5.1, green)
    twirl((0, 3, 82), 9, 18, bronze, F, 16)
    with part("Bloom", (0, 0, 82)):
        for i in range(5):
            with at((0, 2, 82), rot=(0, 0.688 + i * T / 5, 0)):
                turned(
                    O,
                    [(5, 7), (13, 16), (17, 29), (14, 39), (6, 48)],
                    gloss(pink),
                    14,
                    warp=lambda a, r, z, k: (
                        r * cos(a),
                        r * 0.423 * sin(a) + 3 * cos(2 * a),
                        z - (7 * abs(sin(a)) ** 4 if k == 4 else 0),
                    ),
                    shade=lambda a, r, z, k: mix("d95476", "ffc1ca", k * 0.25),
                )
        for s in sides:
            stick((s * 3, -7, 98), (s * 7, -8, 118), 1.3, gilt)
            ell((s * 7, -8, 118), 4, vanilla)
        ell((0, -6, 82), (26, 17, 24), gloss("ffb835"), n=20, m=10)
        for s in sides:
            peeper((s * 9, -22, 84), 3)
            ell((s * 14, -19, 78), (4.2, 2, 2.7), gloss(rose))
        crescent((0, -23, 79), 4.2, choc, 1.2)
        twirl((0, 7, 82), 17, 7, green, F, 16)
    motion("Bloom", "z", [-19, 19])
