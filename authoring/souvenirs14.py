"""Fourteen district miniatures. The windmill and tram are souvenirs of 1273 and 1204."""

from craft14 import *


def petal_music_box():
    edit(
        "Carved a miniature of the Four Sails Mill with a balcony, ribbed copper roof and linen vanes. The meadow turns on a lacquered rosewood drum with a winding key."
    )
    lathe(
        O,
        [
            (88, 0),
            (88, 5),
            (106, 6),
            (111, 10),
            (112, 15),
            (108, 20),
            (107, 38),
            (112, 43),
            (111, 49),
            (104, 53),
        ],
        gloss("d65d77"),
        40,
    )
    for z, r in [(6, 105), (17, 111), (39, 110), (47, 112)]:
        ring((0, 0, z), r, 2.6, light_gold, Z, 40)
    for i in range(20):
        with at(rot=(0, 0, T * i / 20)):
            with at((0, -107.4, 28)):
                if i % 2:
                    flare(O, 8, 9, vanilla)
                else:
                    kiss(O, 8, light_gold, 0.36)
    twirl((114, 0, 27), 11, 16, bronze, X)
    with part("Key", (124, 0, 27)):
        key_handle((130, 0, 27), 18, light_gold)
        stick((119, 0, 27), (131, 0, 27), 4, gilt)
    motion("Key", "x")
    with part("Turn", (0, 0, 51)):
        lathe(O, [(91, 50), (104, 54), (97, 62), (75, 66), (62, 67)], "7ea84e", 32)
        for i in range(9):
            with at(rot=(0, 0, i * T / 9)):
                flowerhead(
                    (0, -78, 66), 12, white if i % 3 else pink, rot=(-0.94, 0, 0)
                )
        lathe(
            O,
            [(59, 66), (59, 75), (55, 80), (42, 168), (39, 195), (38, 216)],
            board(cream),
            20,
        )
        ring((0, 0, 73), 58, 2.8, oak, n=24)
        ring((0, 0, 194), 40, 2.6, wood, n=24)
        tile((0, -54, 88), 29, 43, 8, bark, 11)
        tile((0, -59, 86), 24, 39, 4, cherry, 10)
        rivet((7, -62, 85))
        for i in range(6):
            with at(rot=(0, 0, T * i / 6)):
                z = 109 if i else 164
                with at((0, -50 if i else -42, z), rot=(-0.135, 0, 0)):
                    tile(O, 18, 25, 5, oak)
                    tile((0, -3, 0), 13, 20, 3, navy)
                    box((0, -4.6, 0), (2, 1.5, 21), white)
                    box((0, -4.6, 2), (15, 1.5, 1.8), white)
                    if i:
                        for s in sides:
                            tile((s * 12, 1, 0), 6, 23, 6, cherry, 1)
        lathe(O, [(48, 133), (60, 133), (60, 140), (49, 140)], wood, 24, closed=True)
        ring((0, 0, 157), 58, 1.6, oak, n=24)
        for i in range(12):
            with at(rot=(0, 0, T * i / 12)):
                beam((0, 50, 119), (0, 58, 137), 4, bark)
                stick((0, 58, 137), (0, 58, 158), 1.45, wood, n=6)
        lathe(
            O,
            [(48, 208), (48, 212), (39, 229), (25, 242), (7, 253)],
            gloss("dd5441"),
            20,
        )
        for j in range(8):
            with at(rot=(0, 0, T * j / 8)):
                tube(
                    [(48, 0, 211), (40, 0, 229), (26, 0, 242), (7, 0, 253)],
                    1.72,
                    copper,
                    n=5,
                )
        stick((0, 0, 249), (0, 0, 268), 2.6, gilt)
        poly([(0, 267), (10, 269), (29, 262), (16, 262), (0, 258)], 0, 2.4, red, F)
        # The axle projects beyond the gallery so the linen edges clear it.
        stick((0, -22, 201), (0, -72, 201), 9, wood)
        with part("Fan", (0, -75, 201)):
            for i in range(4):
                with at((0, -75, 201), rot=(0, T * i / 4 + P / 4, 0)):
                    beam(O, (0, 0, 104), 5.5, wood)
                    tile((10, 0, 70), 19, 66, 3, "Ffff2cb", 2)
                    box((20, -2, 69), (1.7, 4, 69), wood)
                    for z in row(6, 12):
                        box((10, -2, 70 + z), (21, 2, 1.9), wood)
            hinge_rotor((0, -78, 201), 12, 18, gloss(cherry))
        motion("Fan", "z")
    motion("Turn", "y")


def valley_cowbell():
    edit(
        "Flared the bell into an open mouth with a rolled lip and a visible swinging clapper. Riveted the almond-shaped strap in oxblood leather, with cream stitching and a painted daisy sprig."
    )
    lathe(
        O,
        [
            (67, 0),
            (72, 4),
            (72, 11),
            (66, 17),
            (58, 22),
            (51, 37),
            (41, 82),
            (33, 94),
            (20, 98),
            (17, 92),
            (29, 89),
            (35, 79),
            (46, 32),
            (54, 18),
            (64, 10),
            (63, 3),
        ],
        honey_gold,
        36,
        closed=True,
    )
    twirl((0, 0, 93), 19, 7, honey_gold, Z)
    for r, z in ((70, 6), (45, 67), (49, 49)):
        ring((0, 0, z), r, 2.2, light_gold, Z, 32)
    for s in sides:
        with at((0, -55 * s, 37), rot=(-0.36, 0, P if s < 0 else 0)):
            for t in sides:
                lobe(
                    (3 * t, 0, 1),
                    (19, 43, 30),
                    gloss(green),
                    rot=(1.4, t * 0.84, 0),
                    n=5,
                )
            flowerhead(O, 30, vanilla, honey_gold, 8)
    with part("Clapper", (0, 0, 92)):
        stick((0, 0, 93), (0, 0, 21), 4.5, bronze)
        ell((0, 0, 22), (14, 14, 17), iron)
    motion("Clapper", "z", [-29, 29])
    for s in sides:
        # The leather folds into an iron staple fixed in the bell crown.
        curl(
            [
                (s * 17, -16, 95),
                (s * 17, -19, 135),
                (s * 17, 19, 135),
                (s * 17, 16, 95),
            ],
            4,
            bronze,
        )
        stick((-18, 0, 119), (18, 0, 119), 4, bronze)

    def strap(a):
        return 47 * sin(a) * (1 - 0.14 * cos(a)), 0, 172 - 66 * cos(a)

    path = [strap(i * T / 36) for i in range(37)]
    strip(path, 24, 10, "85342b", Y)
    for s in sides:
        path = [(x, 12 * s, z) for x, y, z in path]
        tube(path[:-1], 1.9, "c37446", 6, loop=True)
        for i in range(30):
            a = T * (i + 0.17) / 30
            x, y, z = strap(a)
            u, v, w = strap(a + 0.11)
            stick((x, 12 * s, z), (u, 12 * s, w), 0.89, cream, n=5)
        tile((0, s * 12, 109), 43, 23, 7, wood, 9)
        for j in sides:
            rivet((j * 11, s * 16, 109), 3, (0, s, 0), honey_gold)
            twirl((j * 47, s * 13, 175), 9, 6, light_gold, (0, s, 0), 14, 1)
            bolt((j * 47, s * 17, 175), 4, (0, s, 0), bronze)
    with at((46, -1, 190), rot=(0, -0.1, 0)):
        gasket(O, 31, 29, 3, 2.6, light_gold, X)
        stick((0, -16, 0), (0, 16, 0), 2.2, honey_gold)


def pinecone_paperweight():
    edit(
        "Cut the cone into spiralling layers of separate diamond-shaped scales. Burnished the tips and tucked a fan of green needles under the stem. Weighted the desk piece with a cross-cut pine round."
    )
    lathe(O, [(47, 0), (60, 4), (64, 7), (64, 21), (57, 26)], board(wood), 26)
    twirl((0, 0, 26), 58, 3, board(sand), Z, 26)
    for r in [44, 50, 56]:
        ring((0, 0, 27.4), r, 0.65, oak, n=28, k=5)
    for i in range(24):
        with at(rot=(0, 0, T * i / 24)):
            stick((0, -63, 6), (-2, -63, 22), 1.65, bark, n=5)
    with at((0, 0, 25), rot=(0, 0.15, 0)):
        lathe(
            O,
            [(13, 0), (31, 8), (41, 25), (40, 63), (29, 92), (12, 126)],
            board(choc),
            18,
        )
        # Each exposed scale has a thick base, a curling tip and a small central umbo.
        for i, (z, r, count) in enumerate(
            [
                (4, 24, 7),
                (15, 34, 8),
                (27, 39, 9),
                (42, 41, 9),
                (57, 39, 9),
                (74, 33, 8),
                (89, 27, 7),
                (103, 21, 6),
                (116, 13, 6),
            ]
        ):
            for j in range(count):
                a = T * (j / count + i * 0.064) + rng().uniform(-0.05, 0.05)
                with at(rot=(0, 0, a)):
                    c = rng().choice([wood, clay, bark, "aa542e", "8e4925", "c2723d"])
                    b = 1 - (i / 12) ** 2
                    with at(
                        (0, -r * 0.67, z),
                        (0, 0, 0),
                        scale=(0.6 + b * 0.48, 0.39 + b * 0.65, 0.6 + b * 0.49),
                    ):
                        turned(
                            O,
                            [(3, 0), (9, 5), (17, 12), (18, 20), (12, 26), (4, 29)],
                            board(c),
                            8,
                            warp=lambda a, r, y, k: (
                                r * cos(a),
                                -y * 0.87 + r * 0.46 * sin(a),
                                y - 4 * sin(a),
                            ),
                            shade=lambda a, r, y, k: mix(
                                c, honey, 0.35 * clamp01((y - 12) / 10)
                            ),
                        )
                        ell((0, -24.4, 24), (5.4, 4.3, 3), tone(c, 0.75), n=6, m=4)
        stick((-1, 0, 109), (5, 0, 148), 7, bark, 4)
        with at((3, 0, 141)):
            for s in sides:
                for i in range(8):
                    a = 0.24 * i - 0.21
                    curl(
                        [
                            O,
                            (11 * cos(a), s * 7 * sin(a), 9),
                            (34 * cos(a), s * 31 * sin(a), 6 - 3 * i),
                        ],
                        [2.4, 2.6, 2, 1.6, 0.4],
                        rng().choice([pine, green, "619648"]),
                        4,
                        5,
                    )


def enamel_trail_mug():
    edit(
        "Turned a deep forest-green cup with an unbroken cream liner, rolled lip and spot-welded handle. Wrapped a two-peak sunrise illustration and a trail compass around the enamel."
    )
    lathe(
        O,
        [
            (43, 0),
            (50, 1),
            (54, 6),
            (55, 18),
            (59, 111),
            (61, 118),
            (59, 122),
            (54, 119),
            (53, 113),
            (49, 18),
            (46, 13),
        ],
        gloss(bottle_green),
        48,
    )
    lathe(
        O,
        [(55.8, 119), (52.6, 113), (48.6, 20), (45, 14), (40, 12)],
        gloss(vanilla),
        48,
        cap=False,
    )
    twirl((0, 0, 12), 41, 2, gloss(vanilla), Z, 48)
    ring((0, 0, 119), 58, 4.8, gloss(white), n=48)
    ring((0, 0, 10), 54.6, 1.7, gloss("d99740"), n=48)
    for x, z in [(56, 26), (59, 101)]:
        twirl((x, 0, z), 10, 9, gloss(vanilla), X)
    curl(
        [(55, 0, 26), (89, 0, 21), (99, 0, 46), (94, 0, 103), (57, 0, 101)],
        6.7,
        gloss(vanilla),
        20,
        n=12,
    )
    art = Print(bottle_green, 640, 160, aa=2)
    for x in [0, 50, 100]:
        art.disk("ebad55", x, 50, 11.3, 44)
        art.disk("fcf0ca", x, 50, 10.89, 42.2)
        art.disk("71cdbe", x, 50, 9.8, 37.2)
        if x != 50:
            art.disk(bottle_green, x, 50, 9.2, 35.2)
            for j in range(8):
                a = j * T / 8

                def tick(az, r):
                    return (x + r * sin(az), 50 + 3.8 * r * cos(az))

                art.fill(
                    "f2553c" if not j else vanilla,
                    [
                        tick(a, 7.7 if not j % 2 else 5.8),
                        tick(a + 0.37, 2.6),
                        (x, 50),
                        tick(a - 0.37, 2.6),
                    ],
                )
        else:
            art.disk("f58539", 53.3, 68, 2.8, 10.9)
            art.fill(petrolblue, [(40, 42), (47, 81), (54, 40)])
            art.fill(
                vanilla,
                [(43.6, 62), (47, 81), (49.5, 67), (48.1, 62), (46.8, 66), (45.7, 59)],
            )
            art.fill(
                "499251", [(43, 35), (53.8, 64), (59.5, 43), (56.6, 25), (46.2, 25)]
            )
            art.rect(bottle_green, 50, 32, 19, 20, 3)
            art.text(vanilla, "PINEWOOD", 50, 33, 16.9, 10.9, track=1.3)
            art.rect("ebad55", 50, 20, 10, 1.9)
            for j in range(3):
                u = 44 + j * 1.8
                art.fill(pine, [(u - 1.6, 40), (u, 57 + j % 2 * 3), (u + 1.4, 40)])
    wrapped(0, 0, 55.73, 59.7, 18, 111, n=48)


def ship_in_a_bottle():
    edit(
        "Rigged a red packet schooner with shrouds, billowing sails, a signal pennant and a tiny cream rail. Slung its corked bottle in two profiled saddles over a Port Clementine plate."
    )
    darkwood(380, 148, 33, wood)
    lettering((0, -69, 18), "PORT CLEMENTINE", 152, 7.6, choc, 1)
    for x in [-142, 74]:
        with at((x, 0, 116), SIDE):
            poly(
                [(k, -sqrt(93**2 - k * k)) for k in range(-76, 77, 4)]
                + [(76, -84), (-76, -84)],
                0,
                24,
                board(bark),
            )
            arc(O, 94, 3.5, light_gold, P + 0.59, T - 0.59, Z, 24)
    # A single layer of lightly tinted glass keeps the cordage legible.
    lathe(
        (0, 0, 116),
        [
            (78, -215),
            (92, -208),
            (94, -189),
            (94, 76),
            (91, 99),
            (76, 119),
            (45, 139),
            (29, 152),
            (27, 214),
        ],
        "Tc1f5fe",
        40,
        X,
        cap=False,
    )
    twirl((-215, 0, 116), 80, 6, "Tc1f5fe", X, 40)
    ring((-207, 0, 116), 89, 3.4, "G83c4ca", X, 40)
    ring((211, 0, 116), 27, 3, "G97e7e3", X, 28)
    ring((126, 0, 116), 65, 1.6, "G7ec2cd", X, 34)
    for a in [0.85, 2.17]:
        curl(
            [
                (-205, 83 * cos(a), 116 + 83 * sin(a)),
                (-190, 96 * cos(a), 116 + 96 * sin(a)),
                (-133, 93 * cos(a), 116 + 93 * sin(a)),
                (-81, 93 * cos(a), 116 + 93 * sin(a)),
            ],
            1.8,
            "Gffffff",
        )
    for q in [35, 55]:
        twirl((q, -0.72 * 93, 116 + 0.694 * 93), 3, 3, "Gffffff", (0, -0.72, 0.694), 10)
    lathe(
        (0, 0, 116),
        [(23, 178), (26, 222), (28, 229), (28, 254), (24, 257)],
        board(oak),
        22,
        X,
    )
    for x in [193, 199, 205]:
        ring((x, 0, 116), 28, 2.4, honey_gold, X, 24)
    seal = (196, -33, 106)
    twirl(seal, 17, 7, gloss(cherry), F, 20, 1.4)
    star((196, -37, 106), 12, light_gold, 2)
    with at((-47, 0, 0)):
        for i, y in enumerate(range(-46, 47, 15)):
            path = [
                (j * 14, y, 50 + 3.2 * cos(j * 1.97 + i * 1.536)) for j in range(-9, 10)
            ]
            tube(path, 13.9, ["69c6de", "399abc", "3597b1"][i % 3])
            for k in range(i % 3, 13, 5):
                curl(
                    [(x, y - 5, z + 9) for x, y, z in path[k : k + 4]], 2.6, white, 5, 6
                )
        # Keel, deck and sheer are full 3D profiles.
        press(
            O,
            [
                (53, 165, 31, 13),
                (57, 191, 46, 21),
                (71, 224, 59, 29),
                (82, 245, 68, 33),
            ],
            gloss(cherry),
        )
        puck((0, 0, 82), 247, 69, 6, vanilla, 33)
        puck((0, 0, 86), 233, 58, 4, board(oak), 27)
        for s in sides:
            for x in row(8, 23):
                twirl(
                    (x, s * (31 - max(0, abs(x) - 72) * 0.41), 73),
                    4,
                    4,
                    ebony,
                    (0, s, 0),
                    10,
                )
        for x, top in [(-43, 163), (21, 185)]:
            stick((x, 0, 84), (x, 0, top), 3.2, wood, 2.15)
            for s in sides:
                stick((x - 24, s * 25, 88), (x, 0, top - 16), 0.87, choc)
            # Loft the cloth as a triangular panel caught by the wind.
            extent = 63 if x > 0 else 54
            for j in [0, 1]:
                w = extent * (0.36 if j else 0.956)
                z = (top - 9) if j else (top - 38)
                h = 26 if j else (top - 136)
                q = []
                for i in range(6):
                    f = 0.998 * i / 5
                    q.append(
                        [
                            (
                                x - w * t * (1 - f),
                                -9 * sin(t * P) * (1 - f),
                                z - h * (1 - f) + t * 3 * (1 - f),
                            )
                            for t in [0, 0.17, 0.333, 0.5, 0.667, 0.83, 1]
                        ]
                    )
                surface(q, gloss(vanilla), True, cream, 0.9)
                tube(q[0], 1.9, red)
                tube([v[-1] for v in q], 1.45, wood, 6)
                beam((x - w, 0, z - h + 3), (x + 3, 0, z - h), 2.6, wood)
        stick((102, 0, 80), (144, 0, 98), 2.7, bark)
        poly([(22, 170), (23, 100), (120, 99)], 0, 1.7, white, F)
        for s in sides:
            poly([(26, 107), (26, 116), (91, 115), (103, 107)], 1.2 * s, 1.3, red, F)
        stick((21, 0, 181), (142, 0, 98), 1.2, choc)
        poly([(20, 186), (20, 174), (-16, 182), (-1, 182), (-4, 187)], 0, 2, red, F)


def navigators_sextant():
    edit(
        "Opened the instrument frame and inlaid a calibrated ivory limb. The index arm pivots around the raised mirror. Added a stepped telescope with dark optics, shades and a wooden grip."
    )
    darkwood(273, 121, 33, bark)
    lettering((0, -56, 18), "PORT PILOT", 124, 8, choc, 1)
    for x in [-50, 50]:
        stick((x, 0, 32), (x, 0, 70), 6, bronze)
        twirl((x, 0, 36), 11, 4, honey_gold, Z)
    with at((0, 0, 238)):
        # The radius graduations are real little inlays. Their spacing increases
        # with the radius, with length cuts every five degrees.
        def sweep(r0, r1, b, e, c, dy, d):
            arc0 = [
                (r0 * sin(a), -r0 * cos(a))
                for a in [b + (e - b) * j / 32 for j in range(33)]
            ]
            arc1 = [
                (r1 * sin(a), -r1 * cos(a))
                for a in [e + (b - e) * j / 32 for j in range(33)]
            ]
            poly(arc0 + arc1, -dy, d, c, F)

        sweep(166, 193, -0.95, 0.95, honey_gold, 0, 21)
        sweep(169, 190, -0.93, 0.93, vanilla, -11, 2)
        sweep(51, 63, -0.92, 0.92, honey_gold, 0, 17)
        for i in range(-27, 28):
            with at(rot=(0, i * 0.03355, 0)):
                box(
                    (0, -12, -173 - max(0, (4 - i % 5) * 1.5) if not i % 5 else -173),
                    (2, 3, 17 if not i % 5 else 8),
                    ebony,
                )
        for a in [-0.91, 0, 0.91]:
            with at(rot=(0, a, 0)):
                beam(O, (0, 0, -173), (12, 15), brass, 2)
                for z in [-59, -177]:
                    rivet((0, -(9 if z == -59 else 12), z), 5)
        for s in sides:
            beam((0, 1, -60), (s * 116, 1, -93), 8, bronze)
            stick((s * 42, 6, -103), (s * 42, 43, -103), 5, brass)
            stick((s * 42, 6, -103), (s * 50, 6, -50), 5, brass)
        stick((-45, 43, -105), (45, 43, -105), 12, board(wood), n=14)
        twirl(O, 24, 26, honey_gold, F, 24, 4)
        with part("Index", O):
            with at(rot=(0, 0.394, 0)):
                beam((0, -24, 0), (0, -24, -194), (14, 6), honey_gold)
                box((0, -25, -194), (33, 12, 17), bronze, 2)
                twirl((18, -25, -198), 8, 11, gun, X, 16)
                twirl((0, -23, -153), 12, 13, honey_gold)
                rivet((0, -30, -153), 5)
            tile((0, -10, 22), 36, 44, 10, iron, 8)
            tile((0, -17, 22), 29, 36, 5, "H9acee7", 6)
        motion("Index", "z", [-29, 58])
        twirl((0, -26, 0), 15, 17, bronze, F, 18)
        rivet((0, -36, 0), 7, F, light_gold)
        for x in [82, 133]:
            beam((66, 0, -55), (x, -40, -42), 9, iron)
        with at((99, -46, -42), rot=(0, 0.1, 0)):
            lathe(
                O,
                [
                    (15, -78),
                    (16, -60),
                    (11, -56),
                    (11, 25),
                    (13, 30),
                    (13, 66),
                    (8, 69),
                ],
                iron,
                20,
                X,
            )
            for x, w in [(-77, 12), (-54, 7), (19, 8), (64, 23)]:
                twirl((x, 0, 0), 17, w, light_gold, X, 20, 1)
            for x in [-84, 77]:
                twirl((x, 0, 0), 12, 3, "H154061", X, 20)
        for k in range(2):
            with at((-53 - 12 * k, 0, -40), rot=(0.48 * k, 0, 0.35)):
                twirl((0, -20, 0), 20, 6, gun, F, 20)
                twirl((0, -25, 0), 15, 5, "H145461" if k else "H75393c", F, 20)
                stick(O, (0, -20, 0), 5, gun)


def clockface(p, r, art, case, ink0):
    with at(p, scale=r):
        twirl(O, 1.04, 0.26, case, F, 40, 0.06)
        print_face((0, -0.137, 0), 1.91, 1.91, oval(0, 0, 0.957, n=44))
        ring((0, -0.13, 0), 0.979, 0.048, light_gold, F, 44)
        for i in range(1, 13):
            a = i * T / 12
            art.text(
                ink0,
                str(i),
                50 + 37 * sin(a),
                50 + 37 * cos(a),
                6 if i < 10 else 10,
                8.4,
                track=1.3,
            )
            for j in range(4):
                q = a + (j + 1) * T / 60
                art.disk(ink0, 50 + 46 * sin(q), 50 + 46 * cos(q), 0.68)
        art.text(ink0, "FROSTPEAK", 50, 35, 27, 4.6)
        for j, (label, h, a, w, c) in enumerate(
            [
                ("Hour", 0.535, -0.978, 0.086, ink0),
                ("Minute", 0.785, 0.689, 0.052, cherry),
            ]
        ):
            y = -0.164 - j * 0.052
            with part(label, O):
                with at((0, y, 0), rot=(0, a, 0)):
                    poly(
                        [
                            (-w * 0.5, -0.12),
                            (w * 0.5, -0.12),
                            (w * 0.5, h * 0.73),
                            (0, h),
                            (-w * 0.5, h * 0.73),
                        ],
                        0,
                        0.038,
                        c,
                        F,
                    )
            motion(label, "z")
        hinge_rotor((0, -0.195, 0), 0.085, 0.215, bronze)


def chalet_cuckoo_clock():
    edit(
        "Reframed the cuckoo chalet with carved eaves, overlapping shingles and two working hands on a painted dial. A bluebird slides from the gable above the pine weights and swinging brass pendulum."
    )
    socket("Hook", (0, 0, 375))
    tile((0, 0, 306), 224, 222, 109, board(wood), 4)
    poly([(-112, 407), (0, 504), (112, 407)], 0, 110, board(honey), F)
    for z in row(7, 27):
        tile((0, -54, z + 308), 218, 24, 9, board(oak), 3)
    for s in sides:
        box((s * 104, -57, 316), (21, 18, 219), board(bark))
        with at((0, -7, 503), rot=(0, s * 0.629, 0)):
            box((92 * s, 0, 0), (202, 166, 19), board(bark), 4)
            for j in range(4):
                for k, y in enumerate(row(4, 40)):
                    puck(
                        ((j * 46 + 27) * s, y, 13 - j),
                        59,
                        39,
                        11,
                        gloss(["c95039", "db5d3d", "bb4234"][(k + j) % 3]),
                        7,
                        3,
                        rot=(0, -s * 0.13, 0),
                    )
            tile((s * 95, -83, -1), 205, 19, 12, board(bark), 6)
            for i in range(5):
                ell((s * (51 + 30 * i), -84, -8), (14, 5, 10), board(bark))
                rivet((s * (51 + 30 * i), -88, -8), 3, c=light_gold)
    twirl((0, -9, 515), 14, 172, gloss(cherry), Y)
    art = Print(vanilla, 320)
    clockface((0, -68, 309), 81, art, board(bark), choc)
    tile((0, -56, 428), 59, 70, 8, board(bark), 25)
    tile((0, -61, 428), 46, 57, 5, ebony, 22)
    puck((0, -78, 395), 81, 65, 7, board(bark), 7)
    with part("Cuckoo", (0, -64, 413)):
        ell((0, -69, 414), (17, 21, 16), gloss(blue))
        ell((0, -84, 426), 15, sky)
        for s in sides:
            ell((s * 14, -70, 415), (6, 13, 9), teal)
            peeper((s * 7, -96, 429), 2.8)
            stick((s * 7, -72, 409), (s * 7, -75, 398), 2.2, honey_gold)
        stick((0, -94, 424), (0, -108, 422), 5, orange, 0.5)
    motion("Cuckoo", "z", [-0.016, 0.016], "slide")
    box((0, -8, 202), (244, 121, 19), board(bark), 4)
    for s in sides:
        flowerhead((89 * s, -70, 229), 26, rose, light_gold)
        for a in [-0.88, 0.66]:
            lobe((s * 89, -67, 229), (19, 42, 40), green, (1.58, s * a, 0))
        stick((s * 62, 7, 210), (s * 62, 7, 85), 1.9, bronze)
        with at((s * 62, 7, 88)):
            for j in range(5):
                lathe(
                    O,
                    [(5, -37 + 12 * j), (14, -26 + 12 * j), (11, -18 + 12 * j)],
                    bronze,
                    10,
                )
            twirl((0, 0, 31), 7, 12, honey_gold, Z)
    with part("Pendulum", (0, -28, 207)):
        stick((0, -28, 207), (0, -28, 43), 4, light_gold)
        twirl((0, -28, 43), 40, 14, honey_gold, F, 28, 5)
        twirl((0, -35, 43), 28, 4, gloss(cherry))
        star((0, -38, 43), 22, light_gold, 4, points=8)
    motion("Pendulum", "z", [-28, 28])
    twirl((0, 56, 375), 21, 11, iron, Y)
    ring((0, 61, 375), 9, 2, light_gold, Y, 16)
    tile((0, 55, 285), 102, 92, 9, board(bark))
    for s in sides:
        rivet((0, 60, 285 + s * 32), 4, Y, brass)


def snowglobe_summit():
    edit(
        "Built a little snowed-in red refuge inside the globe. Added lit windows, a slate chimney, wind-sculpted snow, twin firs and an enamel star clasp on a fluted midnight-blue base."
    )
    lathe(
        O,
        [
            (99, 0),
            (110, 5),
            (111, 12),
            (99, 21),
            (96, 34),
            (103, 41),
            (103, 50),
            (92, 55),
        ],
        gloss(navy),
        40,
    )
    for z, r in ((7, 109), (17, 104), (45, 102)):
        ring((0, 0, z), r, 3, light_gold, n=40)
    for i in range(24):
        with at(rot=(0, 0, T * i / 24)):
            if i:
                flare((0, -99, 29), 5, 9, bright)
            else:
                twirl((0, -101, 29), 24, 12, gloss(petrolblue), F, 24, 2)
                star((0, -109, 29), 21, light_gold, 5)
    lathe(O, [(90, 49), (92, 53), (85, 58), (35, 63)], white, 28)
    for x, y, h in [(41, 17, 92), (27, 55, 63)]:
        with at((x, y, 50), scale=h / 100):
            stick(O, (0, 0, 105), 7, wood)
            for j in range(3):
                z = j * 25 + 14
                r = 36 - 8 * j

                def needles(a, r, z, i):
                    return r * cos(a), r * sin(a), z + (2 - i) * 1.8 * cos(7 * a)

                turned(
                    O, [(r * 0.65, z), (r, z + 4), (2, z + 58)], pine, 21, warp=needles
                )
                turned(
                    O,
                    [(r * 0.63, z + 9), (r * 0.91, z + 14), (1, z + 63)],
                    white,
                    21,
                    warp=needles,
                )
    with at((-23, -10, 59), rot=(0, 0, -0.294)):
        tile((0, 0, 22), 65, 53, 64, gloss(cherry))
        poly([(-34, 46), (0, 72), (34, 46)], 0, 64, red, F)
        for s in sides:
            with at((s * 19, 0, 60), rot=(0, s * 0.604, 0)):
                puck(O, 50, 84, 7, bark)
                puck((0, 0, 6), 53, 87, 9, white)
            with at((s * 33, 0, 24), rot=(0, 0, s * P / 2)):
                tile(O, 24, 23, 3, vanilla)
                tile((0, -2, 0), 20, 19, 2, lamp)
                box((0, -4, 0), (2, 3, 19), cream)
                box((0, -4, 0), (20, 3, 2), cream)
        tile((0, -33, 17), 23, 36, 5, white)
        tile((0, -36, 17), 17, 32, 3, board(wood))
        tile((0, -38, 25), 11, 9, 2, lamp)
        twirl((0, -34, 52), 6, 6, gilt, F, 12)
        box((17, 13, 70), (12, 15, 33), clay)
        box((17, 13, 87), (16, 18, 5), stone)
        ell((17, 13, 90), (11, 12, 4), white)
    # Tiny opaque flakes bonded to the inside surface in a ring, not floating shells.
    lathe(
        O,
        [
            (89, 51),
            (95, 65),
            (104, 87),
            (109, 107),
            (109, 134),
            (104, 158),
            (94, 180),
            (79, 199),
            (58, 216),
            (33, 226),
            (9, 230),
        ],
        "Tc0f4ff",
        36,
    )
    for i in range(30):
        a = i * 2.399963
        z = 75 + (37 * i) % 126
        if cos(a) > 0.32 and abs(sin(a)) < 0.468 and z < 149:
            continue
        r = sqrt(109**2 - (z - 121) ** 2)
        ell((r * sin(a), -r * cos(a), z), 2 + i % 3 * 0.8, white, n=8, m=4)


def ammonite_stand():
    edit(
        "Cut a ribbed ammonite with an expanding spiral, a fluted aperture and mineral seams. The specimen rests on bent brass fingers above a field tag stamped Dustbowl."
    )
    darkwood(220, 149, 48, wood)
    lettering((0, -69, 27), "DUSTBOWL", 91, 9, choc, 1)
    for s in sides:
        x = s * 54
        twirl((x, 0, 49), 12, 5, bronze, Z)
        stick((x, 0, 46), (x * 0.87, 0, 143), 5, honey_gold)
        curl(
            [(x, 0, 71), (x, -25, 82), (x * 0.84, -31, 112), (x * 0.71, -18, 137)],
            3.3,
            light_gold,
        )
        ell((x * 0.71, -18, 137), 5, honey_gold)
    with at((-9, 0, 161)):
        contours = []
        n = 220
        sides0 = 16
        for i in range(n + 1):
            t = i / n
            a = -0.71 + (1 - t) * T * 2.3
            r = 75 * exp(-0.185 * (a + 0.71))
            radius = (r * 0.563 + 2.6) * (0.945 + 0.061 * cos(36 * T * t - 0.2))
            contour = []
            for j in range(sides0):
                b = j * T / sides0
                rho = r + radius * cos(b)
                u = a + 0.04 * (1 - cos(b)) - 0.022 * sin(b) ** 2
                contour.append((rho * cos(u), radius * 0.72 * sin(b), rho * sin(u)))
            contours.append(contour)
        # A shallow concavity at the open end suggests the final chamber.
        for j in range(n):
            c = ["d6a66c", "edd0a2", "f5d8b4", "f5d8b4", "e0b881", "9e5d43"][
                round(j * 36 * 6 / n) % 6
            ]
            skin(contours[j : j + 2], c, cap=False)
        centre = sum((V(p) for p in contours[-1]), V(O)) / sides0
        hollows = [contours[-1]]
        for k, q in [(0.8, 0), (0.72, 7), (0.48, 21), (0.11, 28)]:
            hollows.append(
                [
                    centre + q * V((0.59, 0, 0.81)) + k * (V(p) - centre)
                    for p in contours[-1]
                ]
            )
        skin(hollows, "a06342", cap=False)
        ell(centre + V((16, 0, 23)), 8, bark)
        ell(O, (8, 5, 8), cream)
        tube(contours[-1], 2.75, cream, 6, loop=True)


def ridge_spur():
    edit(
        "Shaped a copper heel band over leather straps and buckle plates. The eight-point brass rowel turns on a secured arbor between two cheeks. Inlaid turquoise stones around the band."
    )
    darkwood(225, 92, 31, bark)
    lettering((0, -41, 17), "RIDGE", 58, 8, choc, 1)
    for s in sides:
        with at((80 * s, 0, 0)):
            tile((0, 0, 65), 31, 68, 37, board(bark), 5)
            tile((0, -19, 65), 26, 59, 9, "8f3f27", 4)
            tile((0, 18.8, 67), 25, 57, 7, "8f3f27", 4)
            for j in sides:
                gasket((0, j * 21, 68), 24, 34, 4, 2, light_gold)
                rivet((0, j * 24, 75), 6, (0, j, 0), honey_gold)
                for z in [47, 54, 59]:
                    twirl((0, j * (22 if j > 0 else 24), z), 2.2, 2, choc, (0, j, 0), 9)
    arc((0, 0, 81), 80, 12, copper, 0, P, F, 32, 12)
    arc((0, 0, 81), 68, 3, light_gold, 0, P, F, 32)
    arc((0, 0, 81), 92, 3, bronze, 0, P, F, 32)
    for j in range(11):
        a = P * (j + 1) / 12
        for s in sides:
            with at(
                (80 * cos(a), s * 11, 81 + 80 * sin(a)), rot=(0, 0, 0 if s == -1 else P)
            ):
                twirl(O, 7, 6, light_gold, F, 10)
                ell((0, -3, 0), (5, 2, 5), gloss(teal), n=8)
    for s in sides:
        y = 11 * s
        beam((27, y, 143), (61, y, 194), (18, 9), copper, 2)
        twirl((61, y, 194), 13, 8, copper, F, 16)
    with part("Rowel", (61, 0, 194)):
        star((61, 0, 194), 52, light_gold, 8, 8, 0.51)
        twirl((61, 0, 194), 21, 12, honey_gold)
        ring((61, -6, 194), 21, 1.4, bronze, F)
    motion("Rowel", "z")
    hinge_rotor((61, 0, 194), 10, 36, pewter)


def tin_tram():
    edit(
        "Miniaturised the Riverton streetcar with paired oak end doors, brass trim, opposed route boards, flanged wheels and an overhead current collector. Tied down the rails on wooden sleepers."
    )
    darkwood(397, 129, 25, wood)
    lettering((0, -59, 14), "RIVERTON", 106, 6, choc, 0.8)
    for x in row(11, 34):
        puck((x, 0, 27), 13, 115, 7, board(bark), 3)
    for s in sides:
        box((0, s * 40, 35), (394, 7, 11.6), iron)
        for b in sides:
            x = s * 102 + 26 * b
            for j in sides:
                roller((x, 40 * j, 61), 21, 11, gun, Y, iron)
                bolt((x, 48 * j, 61), 6, Y, pewter)
                beam((s * 102, 39 * j, 83), (x, j * 39, 61), 9, steel)
        box((s * 102, 0, 83), (89, 85, 21), iron)
    puck((0, 0, 94), 334, 115, 16, iron, 15)
    puck((0, 0, 122), 327, 106, 51, gloss(pine), 12, 4)
    puck((0, 0, 157), 323, 102, 60, gloss("1d3f51"), 10)
    for z in [104, 141, 182]:
        gasket((0, 0, z), 325, 106, 11, 2.4, ivory, Z)
    puck((0, 0, 199), 330, 106, 19, gloss(pine), 11)
    art = Print(bottle_green, 208, 48)
    art.text(white, "RIVERTON", 50, 50, 95, 76, track=1.4)
    for s in sides:
        with at(rot=(0, 0, P if s > 0 else 0)):
            for i in range(7):
                x = (i - 3) * 28
                tile((x, -52, 163), 26, 37, 4, gloss("225269"), 2)
                tile((x - 8, -54, 163), 2, 29, 1.7, sky, 1)
                box((x, -56, 177), (27, 2, 2), "He4c691")
            for x in row(8, 28):
                box((x, -54, 161), (3, 6, 45), ivory)
            for j in sides:
                x = 125 * j
                tile((x, -54, 143), 49, 86, 6, board(wood))
                for h in [-12, 12]:
                    tile((x + h, -57, 163), 18, 34, 5, board(bark))
                    tile((x + h, -60, 163), 13, 30, 2, gloss("214858"))
                    tile((x + h, -57, 123), 17, 32, 2, board(oak), 3)
                beam((x, -58, 101), (x, -58, 184), 2.9, bark)
                puck((x, -58, 98), 51, 21, 6, iron)
            with at((163, 0, 0), rot=(0, 0, P / 2)):
                plate((0, -3, 195), 79, 15, 4, 1.9, light_gold, bevel=0.8)
                for x in row(4, 28):
                    box((x, 0, 163), (3, 6, 46), cream)
                for j in sides:
                    twirl((31 * j, -2, 120), 5, 7, "Xfc5441", F, 14)
                twirl((0, -2, 121), 12, 9, light_gold)
                twirl((0, -7, 121), 9, 5, lamp)
                puck((0, -4, 91), 101, 18, 9, gun)
    puck((0, 0, 211), 344, 121, 13, gloss(cream), 24, 5)
    puck((0, 0, 217), 271, 65, 7, pine, 7)
    twirl((-11, 0, 222), 9, 26, iron, Y)
    with part("Pole", (-11, 0, 222)):
        stick((-11, 0, 222), (129, 0, 278), 3.2, iron)
        roller((129, 0, 278), 7, 15, gun, Y)
    motion("Pole", "z", [-14, 18])


def opera_masks():
    edit(
        "Bowled two pierced theatrical masks, one laughing and one in tears. Gilded the eye rims, cut ragged ribbon tails and knotted the head ties behind each mask."
    )
    darkwood(316, 154, 49, wine)
    lettering((0, -72, 27), "GRAND OPERA", 128, 9, choc)
    for s in sides:
        x, y, z = s * 72, s * 22, 175 + s * 21
        stick((x, 30 + y, 46), (x, 30 + y, z), 5, honey_gold)
        stick((x, 30 + y, z), (x, y, z), 6, honey_gold)
        with at((x, y, z), rot=(0, s * 0.316, s * 0.248)):
            paint = ivory if s < 0 else "cf4761"
            lips = "913346" if s < 0 else "672841"

            def almond(x0, y0, a, b, f):
                return [
                    (
                        x0 + a * cos(u * T / 24),
                        y0
                        + b * sin(u * T / 24) * (1 - 0.29 * cos(u * T / 24) ** 2)
                        + f * a * cos(u * T / 24),
                    )
                    for u in range(24)
                ]

            holes = [almond(t * 30, 15, 19, 8.2, -s * t * 0.212) for t in sides]
            smile = [
                (x, -39 + 13 * s - 18 * s * (x / 34) ** 2) for x in range(-34, 35, 2)
            ]
            smile += [
                (x, -49 + 7 * s - 10 * s * (x / 34) ** 2) for x in range(33, -34, -2)
            ]
            if s < 0:
                smile = [(x, -51 + 21 * (x / 34) ** 2) for x in range(-34, 35, 2)] + [
                    (x, -69 + 37 * (x / 34) ** 2) for x in range(33, -34, -2)
                ]
            holes.append(smile[::-1])
            outline = []
            for j in range(56):
                a = T * j / 56
                outline.append((73 * cos(a) * (1 + 0.273 * sin(a)), 96 * sin(a)))
            with at(rot=axes(F)):
                obj = source.model.active
                start = len(obj.v)
                cutout(outline, holes, 9, gloss(paint))
                inv = source.model.linear.inverted()
                for i in range(start, len(obj.v)):
                    q = inv @ (obj.v[i] - source.model.offset)
                    q.z -= 0.00371 * q.x * q.x
                    obj.v[i] = source.model.world(q)
            for j, loop in enumerate([outline] + holes):
                tube(
                    [(x, 0.00371 * x * x - 4.9, z) for x, z in loop],
                    2.65 if j != 3 else 4.7,
                    light_gold if j != 3 else gloss(lips),
                    7,
                    loop=True,
                )
            for t in sides:
                for i in range(1):
                    curl(
                        [
                            (t * 12, 0, 36 + 10 * s),
                            (t * 25, -6, 49 + 13 * s),
                            (t * 44, 3, 46 - 8 * s),
                            (t * 56, 9, 31 - 10 * s),
                        ],
                        4.75,
                        lips,
                        10,
                    )
                rivet((64 * t, 12, 6), 5)
                with at((62 * t, 13, 3)):
                    strip(
                        [(0, 0, 0), (-12 * t, 35, 1), (-64 * t, 45, 2)],
                        11,
                        3,
                        gloss(lips),
                        Z,
                    )
                    strip(
                        [
                            (0, 0, 0),
                            (9 * t, 4, -18),
                            (5 * t, 12, -46),
                            (16 * t, 8, -81),
                        ],
                        11,
                        3.1,
                        gloss(lips),
                    )
            ell((0, 0, 0), (11, 16, 25), gloss(paint), (-0.235, 0, 0))
            if s > 0:
                ell((39, 0, -8), (6, 4, 12), gloss(sky))
                ell((-36, 0, -12), (5, 4, 9), gloss(sky))
            else:
                for t in sides:
                    ell((t * 50, 4, -13), (10, 4, 7), pink)
            flare((0, -4, 68), 12, 18, light_gold)


def moonwalker_figurine():
    edit(
        "Sculpted a little surveyor mid-wave, with segmented mittens, a gold visor, mission patch, life-support pack, braided oxygen hoses and grooved moon boots. The wrist pivots below the orange cuff."
    )
    # Stubby boots tilt apart from a broad stance.
    for s in sides:
        with at((s * 43, 0, 0), rot=(0, 0, s * 0.15)):
            puck((0, -6, 13), 84, 94, 23, iron, 21, 5)
            for y in row(4, 21):
                box((0, y - 5, 6), (83, 9, 12), rubber, 2)
            press(
                O,
                [
                    (19, 85, 95, 20, -6),
                    (27, 83, 92, 20, -6),
                    (41, 78, 86, 20, -5),
                    (54, 69, 71, 20),
                ],
                gloss(ivory),
                n=4,
            )
            twirl((0, 0, 61), 34, 36, white, Z, 20, 5)
            ring((0, 0, 66), 34, 5.6, gloss(coral))
            for z in [47, 56]:
                ring((0, 0, z), 35, 3, pewter)
            stick((0, 0, 65), (0, 0, 109), 33, white, n=14)
        ell((s * 37, 0, 99), (42, 38, 37), white)
    press(
        O,
        [
            (87, 126, 71, 18),
            (106, 143, 97, 23),
            (155, 140, 102, 31),
            (177, 119, 89, 23),
        ],
        white,
    )
    gasket((0, 0, 103), 132, 100, 26, 4.3, iron, Z)
    tile((0, -52, 128), 73, 48, 23, gun, 8, 3)
    for i, c in enumerate([coral, gold, aqua]):
        twirl((20 * (i - 1), -66, 133), 7, 7, gloss(c))
    tile((0, -65, 117), 43, 7, 6, ebony, 3)
    for j in range(4):
        box((-15 + j * 7, -69, 117), (5, 3, 4), mint)
    # Backpack, hoses and heat exchanger.
    tile((0, 62, 128), 134, 117, 48, gloss(navy), 11, 4)
    tile((0, 88, 132), 107, 82, 8, white, 9)
    for z in row(4, 7):
        tile((0, 93, 118 + z), 76, 4, 4, iron, 1.9)
    twirl((0, 94, 157), 14, 6, gloss("f25e36"), Y)
    star((0, 98, 157), 10, vanilla, 3)
    for s in sides:
        twirl((s * 44, 80, 98), 8, 22, honey_gold, Z)
        hose = bez(
            [
                (54 * s, 77, 94),
                (104 * s, 85, 58),
                (104 * s, -32, 56),
                (56 * s, -46, 117),
            ],
            18,
        )
        tube(hose, 6, iron)
        for i, p in enumerate(hose):
            if i % 2:
                twirl(p, 7.6, 4, pewter, V(hose[i + 1]) - V(hose[i - 1]), 10)
        ell((56 * s, -46, 117), 8, bronze)
    stick((-53, 0, 144), (-96, -11, 108), 28, white, 21, n=14)
    ring((-95, -11, 110), 21, 5.5, iron, (-1, -0.2, -1))
    ell((-103, -16, 93), (23, 22, 23), gloss(orange))
    ell((-91, -33, 100), (11, 10, 15), gloss(coral))
    ell((-86, -21, 140), 14, navy)
    star((-86, -36, 140), 10, light_gold, 4)
    stick((56, 0, 148), (97, -8, 126), 26, white, 23, n=14)
    ell((96, -10, 130), (25, 28, 26), gloss(white))
    with part("Wave", (96, -10, 130)):
        stick((98, -12, 129), (122, -32, 159), 21, white, 19)
        twirl((117, -30, 154), 23, 13, iron, (0.7, -0.45, 1), 16, 4)
        ell((131, -39, 173), (22, 18, 24), gloss(orange))
        ell((113, -52, 172), (9, 8, 15), gloss(coral))
        for i in range(3):
            ell(
                (123 + i * 11, -42, 188 - 4 * i),
                (9, 12, 15),
                gloss(orange),
                (0, 0.42, 0),
            )
    motion("Wave", "z", [-15, 20])
    twirl((0, 0, 177), 66, 28, gun, Z, 28, 4)
    ring((0, 0, 183), 65, 6, orange, n=28)
    with at((0, -3, 248), rot=(0, -0.06, -0.18)):
        ell(O, (95, 83, 88), gloss(white), n=28, m=18, q=0.862)
        for s in sides:
            twirl((s * 89, 0, 0), 34, 19, pewter, X, 20, 4)
            twirl((s * 98, 0, 0), 27, 15, gloss(coral), X, 20, 4)
            twirl((s * 104, 0, 0), 17, 6, ivory, X, 20, 2)
        tile((0, -60, 3), 165, 118, 48, ebony, 48, 16, 8)
        press(
            (0, -75, 3),
            [
                (-10, 158, 108, 43),
                (8, 156, 106, 41),
                (23, 138, 95, 39),
                (33, 106, 71, 27),
                (38, 49, 32, 14),
            ],
            "Heca345",
            axes(F),
            n=7,
        )
        ell((-36, -107, 29), (16, 4, 6), bright, (0, -0.25, 0))
        ell((-52, -102.4, 18), (5, 6, 4), bright)
        flare((45, -106, 26), 7, 11, white)


def desk_orrery():
    edit(
        "Turned a walnut instrument base with a compass rose and stacked brass bearings. All four worlds have independent orbits, separate counterweights and tilted axes. A copper ring encircles the outer planet."
    )
    lathe(
        O,
        [
            (68, 0),
            (92, 5),
            (97, 10),
            (97, 16),
            (84, 27),
            (80, 39),
            (79, 46),
            (89, 51),
            (90, 58),
            (81, 65),
        ],
        board(wood),
        36,
    )
    for r, z in [(95, 10), (87, 24), (89, 57)]:
        ring((0, 0, z), r, 3.3, honey_gold, n=36)
    twirl((0, 0, 64), 78, 6, gloss(petrolblue), Z, 40, 2)
    art = Print(petrolblue, 256)
    for r, c in [(48, cream), (47, petrolblue), (35, sand), (34, petrolblue)]:
        art.disk(c, 50, 50, r)
    for i in range(32):
        a = i * T / 32

        def p(r, a=a):
            return (50 + r * sin(a), 50 + r * cos(a))

        art.line(cream, 0.9, p(44), p(46))
        if not i % 4:
            spread = 0.27
            art.fill(
                "ffc85e",
                [
                    (50, 50),
                    p(17, a + spread),
                    p(32 if i % 8 == 0 else 24),
                    p(17, a - spread),
                ],
            )
            art.fill(
                "de8a43", [(50, 50), p(17, a + spread), p(32 if i % 8 == 0 else 24)]
            )
        if not i % 8:
            art.text(vanilla, "NESW"[i // 8], *p(39), 4.4, 5.1)
    print_face((0, 0, 67.35), 148, 148, oval(0, 0, 74, n=44), Z)
    lathe(
        O,
        [(29, 66), (29, 74), (18, 80), (10, 95), (8, 199), (16, 213), (17, 223)],
        honey_gold,
        24,
    )
    for i, (a, r, z, h, rad, c) in enumerate(
        [
            (4.85, 73, 176, 204, 13, blue),
            (3.16, 109, 151, 206, 18, coral),
            (1.66, 145, 128, 156, 23, teal),
            (0.26, 201, 101, 202, 31, orange),
        ]
    ):
        with part("Orbit" + str(i), (0, 0, z)):
            with at(rot=(0, 0, a)):
                # The rods travel inside out. Their crossbars stack below the inner races.
                twirl((0, 0, z), 17, 16, bronze, Z, 18, 3)
                ring((0, 0, z), 16, 2, light_gold)
                stick((-31, 0, z), (r, 0, z), 3.6, honey_gold)
                ell((-32, 0, z), 7.3, bronze)
                ell((r, 0, z), 6, honey_gold)
                stick((r, 0, z), (r, 0, h), 3.4, honey_gold)
                with at((r, 0, h), (0, 0.43, 0)):
                    ell(O, rad, gloss(c), n=18, m=10)
                    twirl(O, 2.5, rad * 2.52, honey_gold, Z, 12)
                    if i == 0:
                        ell((0, -rad * 0.88, 4), (6, 3, 5), green)
                    if i == 1:
                        for q in [0, 1.64, 2.2]:
                            with at(rot=(0, 0, q)):
                                ell((0, rad * 0.92, 1), (6, 2, 5), cherry)
                    if i == 2:
                        for q in [-0.41, -0.21, 0.51]:
                            ring((0, 0, rad * q), rad * sqrt(1 - q * q), 1.5, ice, n=20)
                    if i == 3:
                        ring(O, 39, 3.5, honey_gold, n=36)
                        ring(O, 44, 2.4, bronze, n=36)
                        stick((-40, 0, 0), (40, 0, 0), 2, light_gold)
        motion("Orbit" + str(i), "y")
    turned(
        (0, 0, 247),
        [(45 * sin(P * i / 15), -45 * cos(P * i / 15)) for i in range(1, 15)],
        "Hffba39",
        26,
        shade=lambda a, r, z, i: mix("ff9d30", "fff191", (z + 45) / 90),
    )
    twirl((0, 0, 293), 7, 11, light_gold, Z, 12, 2)
