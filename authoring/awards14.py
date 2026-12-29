"""The ten bureau prizes share a velvet sole and a stamped prize plaque."""

from craft14 import *


def plaque(text, w, c):
    width = min(w * 0.73, max(136, len(text) * 15 + 60))
    plate((0, -96, 35), width, 34, 5, 5, honey_gold, bevel=1)
    paper = Print("f5c473", 384, 75, aa=2)
    paper.rect("bc783e", 50, 50, 98, 91, 5)
    paper.rect("ffd98d", 50, 50, 96.2, 84, 5)
    paper.text(
        "582912", text, 50, 50, min(74, 78 * len(text) / (width / 17)), 47, track=1.11
    )
    for s in sides:
        rivet((s * (width * 0.5 - 12), -99.2, 35), 2.9, c=bronze)


def block(text, w=284, c=wine):
    """Routed block and back stamp. The large undercut is hand hold clearance."""
    puck((0, 0, 3), w - 20, 170, 6, "F284744", 12)
    press(
        O,
        [
            (5, w - 4, 196, 18),
            (9, w + 8, 205, 23),
            (16, w + 8, 205, 23),
            (24, w - 7, 190, 16),
            (49, w - 7, 190, 16),
            (52, w - 16, 182, 13),
        ],
        board(c),
        n=5,
    )
    puck((0, 0, 54), w, 192, 8, honey_gold, 17, 2)
    puck((0, 0, 60), w - 19, 173, 9, gloss(tone(c, 0.88)), 11, 2.5)
    gasket((0, 0, 17), w + 4, 201, 21, 1.8, light_gold, Z)
    plaque(text, w, c)
    twirl((0, 96, 35), 14, 6, bronze, Y, 20, 2)
    with at((0, 100, 35), (0, 0, P)):
        kiss(O, 8, light_gold, 0.36)
    for s in sides:
        with at((s * (w * 0.5 - 3), 0, 33), rot=(0, 0, s * P / 2)):
            for x in (-1, 0, 1):
                tile((14 * x, 0, 0), 6, 14, 3, brass, 2, 1)


def base_disc(text, r, c):
    twirl((0, 0, 3), r * 0.87, 6, "F274843", Z, 40)
    lathe(
        O,
        [
            (r - 4, 5),
            (r, 9),
            (r, 17),
            (r - 9, 22),
            (r - 12, 24),
            (r - 12, 46),
            (r - 17, 50),
        ],
        board(c),
        44,
    )
    lathe(O, [(r - 18, 49), (r - 6, 53), (r - 6, 60), (r - 15, 64)], light_gold, 44)
    ring((0, 0, 19), r - 3, 2.8, honey_gold, Z, 44)
    # Engraved insert lies on a chord cut into the upper face.
    width = min(r * 1.39, 178)
    tile((0, -r + 13, 36), width + 10, 36, 20, gloss(c), 9, 3.5)
    with at((0, -r + 99, 1)):
        plaque(text, (width - 1) / 0.73, c)


def sugar_bud(p, r, main):
    with at(p, (1.17, 0, 0), r):
        ell((0, 0, 0.05), (0.8, 0.76, 0.34), tone(main, 0.78))
        for i in range(5):
            a = i * T / 5
            with at(rot=(0, 0, a)):
                ell((0.458, 0, 0.22), (0.436, 0.468, 0.243), main, (0, -0.55, 0))
        v = []
        for j in range(28):
            t = j / 27
            a = t * T * 1.67
            v.append(
                ((0.51 - t * 0.5) * cos(a), (0.51 - t * 0.5) * sin(a), 0.41 + t * 0.31)
            )
        tube(v, 0.114, pink, n=5)
        for s in sides:
            with at(rot=(0, 0, s * 1.938)):
                lobe((0, 0.512, -0.085), (0.67, 0.94, 1.0), green, curve=0.18, n=5)


def golden_tier():
    edit(
        "Cast the three-tier cake in gold with porcelain swags, roses, a plinth and a matched pair of wedding rings. The plate swivels on the display block."
    )
    block("GOLDEN TIER", 298, "853245")
    twirl((0, 0, 70), 80, 13, bronze, Z, 36)
    with part("Turn", (0, 0, 76)):
        lathe(
            O, [(92, 76.6), (103, 78), (117, 85), (118, 90), (107, 93)], light_gold, 36
        )
        for i, r in enumerate([108, 82, 56]):
            z = 92 + i * 57
            lathe((0, 0, z), [(r - 6, 0), (r, 6), (r, 49), (r - 7, 58)], honey_gold, 40)
            ring((0, 0, z + 8), r - 1, 5, ivory, Z, 40)
            ring((0, 0, z + 48), r - 2, 3.3, light_gold, Z, 40)
            for j in range(6):
                a = T * j / 6 + i * 0.53
                curve = []
                for k in range(9):
                    t = k / 8
                    theta = a + T * t / 6
                    curve.append(
                        (r * sin(theta), -r * cos(theta), z + 44 - 20 * sin(t * P))
                    )
                tube(curve, 3, vanilla)
                with at(rot=(0, 0, a)):
                    if j % 2 == i % 2:
                        sugar_bud((0, -r + 1, z + 42), 14 - i, raspberry)
                    else:
                        ell((0, -r, z + 44), 5, white)
        for s in sides:
            ring((s * 15, s * 5, 282), 25, 5.3, light_gold, F, 30)
        kiss((0, -9, 312), 18, gloss(rose), 0.54)
    motion("Turn", "y")


def dozing_champion():
    edit(
        "Set the bronze cub on his red gingham pad. The drooping muzzle, embossed toes and curled haunches echo the sleeping delivery. A spring-mounted head nods."
    )
    block("SOUND ASLEEP", 324, pine)
    puck((0, 0, 82), 294, 176, 42, "Fd15753", 36, 15)
    gasket((0, 0, 81), 294, 176, 36, 2.8, ivory, Z)
    for s in sides:
        for i, x in enumerate(row(19, 12)):
            for j in (-1, 0, 1):
                if j or i % 2:
                    box(
                        (x, s * (88 - abs(j) * 3), 82 + j * 12),
                        (11.89, 1.6, 12),
                        "Fffe2bd" if j and i % 2 else "Fef8f71",
                        0.2,
                        rot=(s * j * 0.55, 0, 0),
                    )
        for j, y in enumerate(row(9, 12)):
            box(
                (s * 147, y, 82),
                (1.6, 11.91, 12),
                "Fffe2bd" if j % 2 else "Fef8f71",
                0.2,
            )
    ell((4, 20, 147), (120, 72, 60), bronze, n=22, m=12)
    ell((66, 77, 151), (27, 25, 26), copper)
    for s in sides:
        ell((72 * s, -43, 128), (49, 53, 31), "Hc37942", (0, 0, s * 0.21), n=16, m=8)
        for x in row(3, 17):
            ell((72 * s + x, -90, 125), (6, 9, 10), sand)
    with part("Head", (0, -7, 159)):
        with at((0, -17, 192), (0.18, 0.07, 0)):
            cub(O, 106, "Hbb6c37")
    motion("Head", "x", [-4, 4])


def fin_perfect():
    edit(
        "Sculpted the Comet award mid-jump with a double tail, ceramic scales and metal lips. Two rolled waves rise from a marine enamel foot, holding up the fish by its fins."
    )
    base_disc("FIN PERFECT", 139, petrolblue)
    lathe(O, [(111, 64), (107, 68), (95, 75), (88, 78)], gloss(teal), 32)
    for x, y, z, c, side in [(91, 5, 292, teal, 1), (65, -25, 192, sky, -1)]:
        path = bez(
            [
                (side * 53, y, 71),
                (-side * x * 1.65, y, 121),
                (-side * x * 1.41, y, z),
                (-side * x * 0.56, y, z - 5),
            ],
            16,
        )
        tube(path, [35 - 21 * (t / 16) for t in range(17)], gloss(c), n=12)
        tube([(p[0], p[1] - 25 + t, p[2] + 8) for t, p in enumerate(path)], 7.2, ice)
        a, b = path[-1], path[-3]
        ell(a, 19, white)
        ell(b, 13, ice)
    with at((24, 0, 234), (0, -0.535, 0)):
        comet(O, 1.71, "f57428")
    for x, y, z in [(-104, -13, 322), (-50, -7, 350), (113, 0, 343)]:
        stick((x, y, z), (x * 0.47, y * 0.4, 227), 2, light_gold)
        ell((x, y, z), 13, gloss(ice), n=12, m=8)
        ell((x - 5, y - 10, z + 4), 3.7, white)


def rally_cup():
    edit(
        "Spun an open, fluted brass bowl. Closed scroll handles terminate in laurel leaves. A pair of chequered flags frames the blue enamel racing number."
    )
    base_disc("TWIN PEAKS", 130, navy)
    lathe(
        O,
        [
            (86, 64),
            (94, 69),
            (88, 80),
            (46, 102),
            (27, 125),
            (20, 150),
            (28, 169),
            (37, 172),
            (29, 188),
            (22, 194),
        ],
        honey_gold,
        32,
    )
    for h, r in [(84, 75), (127, 25), (170, 33), (190, 26)]:
        ring((0, 0, h), r, 4, bright, Z, 32)
    turned(
        O,
        [
            (16, 179),
            (51, 190),
            (94, 213),
            (110, 247),
            (116, 299),
            (126, 335),
            (123, 343),
            (116, 342),
            (110, 318),
            (101, 249),
            (80, 218),
            (36, 199),
        ],
        light_gold,
        n=48,
        warp=lambda a, r, z, i: (
            (r + 2 * cos(a * 16) * (i in [1, 2, 3])) * cos(a),
            (r + 2 * cos(a * 16) * (i in [1, 2, 3])) * sin(a),
            z,
        ),
    )
    for h, r, c in [(243, 109, bronze), (334, 124, bright), (318, 121, bronze)]:
        ring((0, 0, h), r, 4.6, c, Z, 40)
    for s in sides:
        with at(scale=(s, 1, 1)):
            curl(
                [(113, 0, 301), (188, 0, 378), (208, 0, 269), (91, 0, 217)],
                10,
                honey_gold,
                18,
                10,
            )
            ell((110, 0, 303), (16, 18, 22), bronze)
            for j in range(3):
                ell(
                    (112 + j * 11, 0, 230 + j * 9),
                    (12, 6, 23),
                    light_gold,
                    (0, -0.44, 0),
                )
    twirl((0, -114, 270), 46, 20, bronze, F, 30, 3)
    twirl((0, -125, 270), 40, 8, gloss(navy), F, 32)
    for s in sides:
        with at((0, -129, 270), rot=(0, 0, P if s < 0 else 0)):
            if s == 1:
                lettering((0, -1, 0), "1", 22, 46, ivory, 4)
        with at((46 * s, -107, 283), rot=(0, s * 0.32, s * 0.47)):
            for j in range(3):
                for k in range(3):
                    box(
                        (s * j * 9, 0, 9 * (k - 1)),
                        (9, 13, 9),
                        ivory if (j + k) % 2 else ink,
                        0,
                    )


def salvage_laurels():
    edit(
        "Cut through the socket in each crossed spanner, rolled the jaws, and bent individual brass bay leaves around a glazed recovery badge. Its hex nut now turns."
    )
    block("ROAD RESCUE", 306, umber)
    tile((0, 6, 92), 119, 59, 32, bronze, 15)
    twirl((0, 5, 197), 132, 28, honey_gold, F, 36, 7)
    twirl((0, -10, 197), 125, 10, gloss(bottle_green), F, 36, 4)
    for y in (-16, 19):
        ring((0, y, 197), 119, 3.8, light_gold, F, 36)
    with at((0, 19, 197), (0, 0, P)):
        twirl(O, 89, 8, gloss(bottle_green), F, 32, 3)
        ring((0, -5, 0), 84, 3, bright, F, 36)
        for k in range(12):
            with at(rot=(0, k * T / 12, 0)):
                tile((0, -6, 67), 6, 14, 3, honey_gold, 2)
        star((0, -7, 0), 55, light_gold, 7, 5)
    for s in sides:
        with at((0, -24 - s * 7, 196), (0, s * 0.78, 0)):
            tile((0, 0, -7), 29, 233, 16, light_gold, 13, 3)
            tile((0, -8, -6), 14, 169, 2, bronze, 6)
            ring((0, 0, -130), 22, 10, honey_gold, F, 22)
            with at((0, 0, 117), axes(F)):
                poly(
                    round_loop(
                        [
                            (-27, -12),
                            (-11, -26),
                            (17, -20),
                            (35, 16),
                            (24, 41),
                            (12, 47),
                            (15, 16),
                            (-13, 12),
                            (-19, 42),
                            (-33, 27),
                        ],
                        5,
                    ),
                    0,
                    16,
                    honey_gold,
                )
            twirl((0, 12, 41), 13, 28, bronze, F)
        with at(scale=(s, 1, 1)):
            curve = bez(
                [(36, -54, 87), (91, -43, 79), (143, -21, 148), (144, -21, 235)], 9
            )
            tube(curve, 3.5, honey_gold)
            stick(curve[0], (35, -3, 85), 4, honey_gold)
            stick(curve[6], (107, -6, 171), 4, honey_gold)
            for k, q in enumerate(curve[1:-1]):
                for j in sides:
                    with at(q, rot=(P / 2, 1.07 - 0.143 * k + j * 0.57, 0)):
                        lobe(O, (15, 39, 30), light_gold if j == 1 else honey_gold, n=4)
    twirl((0, -42, 197), 33, 25, iron)
    with part("Hub", (0, -60, 197)):
        twirl((0, -61, 197), 29, 15, pewter, F, 6, 3)
        twirl((0, -71, 197), 18, 9, gun, F, 8)
        twirl((0, -77, 197), 13, 6, bronze, F, 8)
    motion("Hub", "z")


def mail_parcel(p, d, c=vanilla, s=raspberry):
    with at(p):
        w, l, h = d
        puck(O, w, l, h, c, 6.5, 4)
        for sign in sides:
            for i in sides:
                beam(
                    (sign * w * 0.49, i * l * 0.494, h * 0.45),
                    (sign * w * 0.49, 0, h * 0.14),
                    1.6,
                    tone(c, 0.74),
                    0,
                )
            box((0, sign * l * 0.5, 0), (w * 0.107, 1.8, h * 0.997), s)
            box((sign * w * 0.5, 0, 0), (1.8, l * 0.121, h * 0.995), s)
        for i, d0 in enumerate([(w * 0.107, l, 1.9), (w, l * 0.121, 1.9)]):
            box((0, 0, h * 0.5 + i * 0.7), d0, s)
        tile((w * 0.29, -l * 0.5, h * 0.27), w * 0.228, h * 0.25, 3, white, 2)
        kiss((w * 0.29, -l * 0.5 - 1.6, h * 0.27), w * 0.071, raspberry, 0.24)


def balancing_act():
    edit(
        "Counterbalanced wrapped parcels on a brass rocker arm. A notched level scale faces the courier and a pointer swings with the beam."
    )
    block("STEADY HAND", 329, teal)
    for s in sides:
        with at((0, s * 53, 0)):
            poly([(-63, 65), (63, 65), (22, 153), (-22, 153)], 0, 16, honey_gold, F)
            arc((0, -s * 0, 146), 55, 5, light_gold, P, 2 * P, F, 24)
        twirl((0, s * 62, 146), 19, 14, bronze, F)
        for j in range(-3, 4):
            with at((0, s * 65, 146), (0, j * 0.079, 0)):
                box(
                    (0, 0, -48),
                    (2, 8, 10 if j == 0 else 5),
                    pine if abs(j) < 2 else cherry,
                    0.35,
                )
    twirl((0, 0, 146), 8.6, 146, pewter, F)
    with part("Beam", (0, 0, 146)):
        tile((0, 0, 146), 324, 21, 48, light_gold, 9)
        tile((0, -24, 146), 300, 8, 4, bronze, 4)
        twirl((0, 0, 146), 25, 85, gloss(teal), F, 28, 3)
        with at((0, -76, 146)):
            poly([(-6, 0), (0, -49), (6, 0)], 0, 5, cherry, F)
            twirl(O, 14, 13, light_gold, F)
        for s in sides:
            x = 125 * s
            twirl((x, 0, 156), 30, 12, bronze, Z)
            puck((x, 0, 166), 113, 111, 10, light_gold, 12, 3)
            mail_parcel((x, 0, 219), (91, 91, 96), sand, "Jc64046")
    motion("Beam", "z", (-13, 13))


def minute_master():
    edit(
        "Mounted a winding crown, bow and split pushers on the winged stopwatch. The stepped dial carries sixty marked divisions and a separately driven sweep hand."
    )
    block("MINUTE MASTER", 300, navy)
    tile((0, 0, 83), 157, 42, 71, bronze, 17, 4)
    for s in sides:
        with at(scale=(s, 1, 1)):
            for i in range(3):
                with at((96, 0, 175 + 36 * i), rot=(0, -0.27, 0)):
                    poly(
                        round_loop(
                            [
                                (0, -17),
                                (41, -19),
                                (90 + i * 11, 6),
                                (106 + i * 10, 32),
                                (99 + i * 10, 44),
                                (-9, 9),
                            ],
                            7,
                        ),
                        0,
                        24,
                        light_gold,
                        F,
                    )
                    for t in sides:
                        beam(
                            (31, 11 * t, -4),
                            (84 + i * 9, 11 * t, 19),
                            (3, 4),
                            bronze,
                            0,
                        )
    twirl((0, 0, 215), 139, 77, gloss(navy), F, 40, 15)
    twirl((0, -36, 215), 132, 22, light_gold, F, 44, 5)
    twirl((0, -46, 215), 119, 6, ivory, F, 44)
    twirl((0, 0, 355), 17, 24, honey_gold, Z)
    twirl((0, 0, 372), 24, 15, raspberry, Z)
    ring((0, 0, 392), 33, 6, honey_gold, F, 24)
    for s in sides:
        with at((0, 0, 215), (0, s * 0.63, 0)):
            twirl((0, 0, 144), 10, 18, pewter, Z)
            twirl((0, 0, 159), 16, 15, bronze, Z)
    for j in range(60):
        with at((0, -49, 215), (0, j * T / 60, 0)):
            box(
                (0, 0, 108),
                (5 if j % 5 == 0 else 2, 2, 13 if j % 5 == 0 else 6),
                navy,
                0,
            )
    for i, mark in enumerate(("60", "15", "30", "45")):
        a = P * i / 2
        lettering((84 * sin(a), -50, 215 + 84 * cos(a)), mark, 26, 19, navy, 2)
    ring((0, -50, 176), 22, 2, pewter, F, 24)
    with part("Seconds", (0, -54, 215)):
        tile((0, -54, 252), 6, 127, 4, gloss(cherry), 2)
        ring((0, -54, 181), 9, 2.5, raspberry, F, 12)
    with part("Minutes", (0, -60, 215)):
        tile((0, -60, 246), 11, 70, 5, navy, 3)
    motion("Seconds", "z")
    motion("Minutes", "z")
    twirl((0, -56, 215), 11, 22, honey_gold, F, 20)
    twirl((0, 36, 215), 93, 11, bronze, Y, 32)
    with at((0, 43, 215), rot=(0, 0, P)):
        twirl(O, 80, 7, honey_gold, F, 32)
        star((0, -4, 0), 51, light_gold, 6)


def forklift_chalice():
    edit(
        "Cast a working miniature of the depot forklift, with a handwheel, black cage, chromed rails and shield on the counterweight. Its forks raise a ribboned parcel."
    )
    block("LIFT CREW", 366, slate)
    puck((-58, 0, 118), 207, 115, 50, honey_gold, 13, 6)
    puck((-133, 0, 153), 62, 126, 57, bronze, 13, 5)
    for s in sides:
        for x, r in [(-122, 32), (12, 37)]:
            roller((x, s * 64, 64 + r), r, 25, iron, Y, light_gold)
        y = s * 53
        for x in [-133, 12]:
            stick((x, y, 138), (x + 4, y, 253), 5, iron)
        box((48, y * 0.75, 196), (16, 13, 247), gun)
        stick((58, y * 0.75, 79), (58, y * 0.75, 316), 4.5, bright)
        bolt((48, y * 0.9, 296), 4, Y, bronze)
        ell((-134, s * 62, 157), (14, 6, 8), cherry)
    box((-69, 0, 145), (42, 53, 19), ebony)
    tile((-86, 0, 178), 28, 44, 74, ebony, 5)
    puck((-69, 0, 156), 52, 72, 17, ebony, 7)
    stick((-3, 0, 136), (-29, 0, 199), 5, gun)
    for s in sides:
        stick((-29, 0, 199), (-29, s * 23, 199), 2, bronze)
        stick((-29, 0, 199), (-29 + s * 21, 0, 199 - s * 9.45), 2, bronze)
    ring((-29, 0, 199), 23, 4, bronze, (0.45, 0, 1), 18)
    puck((-59, 0, 253), 181, 136, 11, light_gold, 12, 3)
    for s in sides:
        box((-57, 60 * s, 263), (148, 5, 10), honey_gold)
    box((47, 0, 314), (21, 94, 14), iron)
    box((43, 0, 83), (25, 96, 21), iron)
    twirl((48, 0, 201), 6, 222, light_gold, Z)
    with part("Carriage", (67, 0, 202)):
        box((68, 0, 215), (18, 102, 62), pewter)
        for s in sides:
            beam((72, 31 * s, 191), (175, 31 * s, 191), (18, 9), chrome)
            roller((64, 31 * s, 216), 10, 9, iron, Y)
        mail_parcel((126, 0, 242), (98, 96, 95), gloss("d5903d"), wine)
        star((100, -49, 237), 16, ivory, 3)
    motion("Carriage", "y", [-0.084, 0.059], "slide")


def postmasters_seal():
    edit(
        "Built a real round postmark into the back of the scarlet seal. A folded letter and raised wax heart occupy the front die, with the turned handle passing into a brass collar."
    )
    block("SPECIAL POST", 288, cherry)
    lathe(
        O,
        [(89, 64), (92, 73), (86, 86), (57, 92), (38, 101), (21, 114), (20, 146)],
        light_gold,
        32,
    )
    lathe(O, [(23, 101), (42, 110), (46, 135), (32, 169), (24, 212)], board(bark), 22)
    for z, r in [(111, 41), (165, 33), (189, 29)]:
        ring((0, 0, z), r, 3, honey_gold)
    twirl((0, 0, 279), 114, 53, light_gold, F, 44, 8)
    twirl((0, -24, 279), 103, 14, gloss(raspberry), F, 40, 4)
    tile((0, -33, 279), 148, 100, 16, vanilla, 9)
    for s in sides:
        for t in sides:
            beam(
                (s * 69, -40, 279 + t * 45), (0, -40, 267), (3, 5), tone(sand, 0.84), 1
            )
    twirl((0, -45, 265), 26, 11, gloss(cherry), F, 22, 4)
    kiss((0, -51, 265), 15, light_gold)
    with at((0, 27, 279), rot=(0, 0, P)):
        ring(O, 94, 3, bronze, F, 36)
        ring(O, 84, 1.7, bronze, F, 32)
        lettering((0, 0, 27), "VALLEY", 132, 26, bronze, 5, bow=8)
        lettering((0, 0, -16), "017", 66, 28, bronze, 5)
        for s in sides:
            star((s * 58, 0, -14), 12, bronze, 5)
        for z in [4, -36]:
            box((0, 0, z), (138, 6, 3), bronze, 0)


def crown_of_frost():
    edit(
        "Faceted the ice crown into a halo of alternating crystal points and gold bezels. A forked snowflake climbs from the centre of a royal blue velvet cap."
    )
    base_disc("FROSTPEAK", 150, navy)
    lathe(O, [(103, 64), (113, 72), (119, 136), (112, 154)], gloss(blue), 36)
    lathe(O, [(99, 128), (105, 168), (87, 207), (57, 228), (18, 239)], "F254875", 28)
    for h, r in [(83, 116), (149, 124)]:
        ring((0, 0, h), r, 8, light_gold, Z, 36)
        ring((0, 0, h - 8), r - 1, 2, bright, Z, 36)
    for i in range(10):
        with at(rot=(0, 0, i * T / 10)):
            with at((0, -109, 95), (0.18, 0, 0)):
                z = 181 if i % 2 else 132
                lathe(
                    O,
                    [(18, 0), (36, 59), (32, z - 41), (4, z + 14)],
                    gloss(ice),
                    6,
                    flat=True,
                )
                lathe((0, -32, 24), [(20, -12), (19, 9), (12, 12)], honey_gold, 8, F)
                lathe(
                    (0, -42, 24),
                    [(14, 0), (12, 9), (6, 13)],
                    gloss(teal),
                    7,
                    F,
                    flat=True,
                )
    stick((0, 0, 222), (0, 0, 304), 7, light_gold)
    for i in range(6):
        with at((0, 0, 303), rot=(0, i * T / 6, 0)):
            stick(O, (0, 0, 55), 4.3, light_gold)
            for s in sides:
                stick((0, 0, 22), (s * 14, 0, 38), 3.4, light_gold)
    twirl((0, 0, 303), 12, 20, gloss(ice), F, 10)
