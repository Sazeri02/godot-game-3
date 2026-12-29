"""Handheld toys, houseplant pieces and mechanical novelties for the garage."""

from craft14 import *


def helper_bot():
    edit(
        "Built a walking tin robot on treaded feet. Gave it a heart badge, listening aerial, grille, battery cover and coiled arms ending in waving pincers. Its little monitor turns independently."
    )
    for s in sides:
        with at((s * 43, -9, 0)):
            puck((0, 0, 10), 79, 123, 19, iron, 16, 6)
            for k in row(5, 23):
                box((0, k, 7), (78, 13, 14), rubber, 3)
            press(
                O,
                [
                    (17, 81, 118, 19),
                    (22, 86, 120, 21),
                    (36, 81, 114, 18),
                    (48, 69, 84, 23, 9),
                ],
                gloss(teal),
            )
            twirl((0, 7, 54), 22, 27, chrome, Z, 18)
            ring((0, 7, 52), 23, 4, iron)
            tile((0, -57, 29), 38, 12, 7, lamp)
    tile((0, 0, 117), 149, 113, 92, gloss(sky), 27, 13, 7)
    tile((0, -48, 119), 103, 76, 18, vanilla, 9, 3)
    pins((0, -58, 119), 84, 57, 4)
    kiss((0, -58, 118), 34, gloss(red))
    tile((0, 48, 124), 88, 83, 9, gloss(navy), 9)
    grill((0, 54, 125), 62, 42, 6)
    pins((0, 54, 123), 71, 65, 3)
    for s in sides:
        x = s * 75
        twirl((x, 0, 142), 24, 17, copper, X, 18, 4)
        endpoint = (126 * s, -13, 142 + s * 47)
        spring((x, 0, 142), endpoint, 14, 4, 5, gun)
        stick((x, 0, 142), endpoint, 7, iron)
        with at(endpoint, rot=(0, 0.315 * s + (P if s < 0 else 0), 0)):
            twirl(O, 18, 16, copper, Z, 16)
            twirl((0, 0, 12), 12, 22, pewter, Z, 14)
            with at((0, 0, 44), rot=(0, 0, 0)):
                arc(O, 25, 7, iron, P - 0.4, T + 0.4, F, 18)
            for j in sides:
                ell((j * 23, 0, 54), 7, iron)
    twirl((0, 0, 183), 32, 40, pewter, Z)
    ring((0, 0, 186), 31, 5, gun)
    with part("Head", (0, 0, 185)):
        tile((0, 0, 238), 191, 105, 117, gloss(teal), 32, 17, 7)
        tile((0, -52, 237), 173, 91, 24, gun, 21, 5)
        tile((0, -64, 237), 156, 78, 12, "J232039", 17, 5)
        for s in sides:
            twirl((95 * s, 0, 239), 28, 17, copper, X, 22, 4)
            twirl((104 * s, 0, 239), 19, 9, light_gold, X, 20, 2)
            rivet((109 * s, 0, 239), 9, (s, 0, 0))
            ell((s * 42, -71, 241), (13, 4, 15), lamp)
            for k in range(3):
                tile((s * (44 + 6 * k), -71, 223), 3, 8, 3, rose, 1)
        crescent((0, -71, 230), 15, lamp, 2.33)
        tile((0, 57, 239), 118, 56, 7, gloss(pine), 8)
        grill((0, 62, 240), 75, 31, 5)
        pins((0, 61, 239), 103, 42, 3)
        twirl((25, 0, 290), 13, 16, bronze, Z)
        spring((25, 0, 291), (51, 0, 337), 5.6, 1.9, 5, pewter)
        stick((25, 0, 291), (51, 0, 337), 3.4, iron)
        ell((51, 0, 337), 17, gloss(red))
    motion("Head", "y", [-45, 45])


def spoked(p, r, t, c, d=6):
    with at(p, scale=r):
        lathe(
            O,
            [
                (0.81, -t * 0.5 / r),
                (0.96, -t * 0.5 / r),
                (1, -t * 0.36 / r),
                (1, t * 0.36 / r),
                (0.94, t * 0.5 / r),
                (0.81, t * 0.5 / r),
            ],
            c,
            26,
            F,
            closed=True,
        )
        for j in range(d):
            with at(rot=(0, j * T / d, 0)):
                beam(O, (0, 0, 0.85), (0.12, t * 0.73 / r), c, 0.02)
        hinge_rotor(O, 0.255, t * 1.31 / r, c)


def ironheart_engine():
    edit(
        "Cut cooling fins into a red V6 desk engine and bent three exhaust primaries per bank. Linked the flywheel and smaller pulley with two taut runs of belt, then added a scored air cleaner and rear fan."
    )
    puck((0, 0, 16), 294, 199, 32, board(bark), 18, 6)
    rubber_feet(216, 159, 7, 13)
    tile((0, 0, 88), 175, 124, 141, gloss(red), 18, 15)
    for s in sides:
        for j in sides:
            bolt((120 * s, j * 79, 33), 11, Z, honey_gold)
        with at((48 * s, 0, 96), rot=(0, s * 0.74, 0)):
            puck((0, 0, 64), 75, 171, 132, iron, 12, 4)
            for k in range(4):
                d = k * 18 + 61
                puck((0, 0, d), 87, 182, 6, steel, 11)
            puck((0, 0, 138), 93, 194, 33, gloss(cherry), 15, 8)
            tile((0, -97, 138), 61, 14, 6, gloss("dd5742"))
            lettering((0, -101, 138), "V6", 24, 10, cream, 2)
            for y in row(3, 57):
                rivet((23, y, 153), 5, Z, pewter)
                bolt((-23, y, 154), 6, Z, pewter)
        for y in row(3, 52):
            curl(
                [
                    (127 * s, y, 128),
                    (221 * s, y, 96),
                    (133 * s, y, 25),
                    (98 * s, y, 62),
                ],
                8.1,
                copper,
            )
            stick((102 * s, y, 58), (84 * s, y, 66), 8.2, copper)
            twirl((138 * s, y, 122), 12, 18, bronze, (s, 0, -0.35))
    twirl((0, 0, 164), 38, 61, gun, Z)
    twirl((0, 0, 199), 58, 29, chrome, Z, 28, 7)
    for x in row(7, 13):
        length = 2 * sqrt(47**2 - x * x)
        puck((x, 0, 213), 7, length, 3, gun, 3, 1)
    twirl((0, 0, 215), 7, 7, light_gold, Z)
    for z, r in [(92, 52), (165, 29)]:
        twirl((0, -76, z), r * 0.32, 82, iron, F)
    with part("Flywheel", (0, -91, 92)):
        spoked((0, -91, 92), 50, 17, honey_gold)
    with part("Pulley", (0, -91, 165)):
        spoked((0, -91, 165), 27, 16, pewter)
    motion("Flywheel", "z")
    motion("Pulley", "z")
    for s in sides:
        beam((s * 50, -92, 108), (s * 27, -92, 175), (7, 11), rubber)
    twirl((0, 79, 91), 48, 31, iron, Y, 24, 4)
    with part("Fan", (0, 95, 91)):
        for j in range(6):
            with at((0, 96, 91), rot=(0, T * j / 6, 0)):
                ell((0, 0, 24), (9, 5, 19), pewter, (0, 0.27, 0.42))
        twirl((0, 98, 91), 12, 12, bronze, Y)
    motion("Fan", "z")
    note(drive_ratios={"Flywheel": {"Pulley": 50 / 27, "Fan": 1}})


def fernarium():
    edit(
        "Soldered a hexagonal greenhouse with a crown vent, wire catch and copper ribs. Moss, river pebbles and a spotted mushroom surround a spreading fern with paired leaflets and a curled shoot."
    )
    lathe(
        O,
        [(104, 0), (122, 7), (130, 32), (130, 43), (115, 43), (113, 38), (108, 13)],
        board(wood),
        6,
        flat=True,
    )
    lathe(O, [(112, 26), (130, 43), (109, 53), (57, 60)], choc, 6, flat=True)
    profile = [(129, 35), (152, 164), (56, 253)]
    lathe(O, profile, "Tbbeede", 6, flat=True, cap=False)
    for r, z in profile:
        tube(
            [(r * cos(a * T / 6), r * sin(a * T / 6), z) for a in range(6)],
            4,
            honey_gold,
            loop=True,
        )
    for j in range(6):
        with at(rot=(0, 0, j * T / 6)):
            tube([(r, 0, z) for r, z in profile], 4, bronze)
    tile((0, -49, 251), 27, 11, 13, honey_gold, 4)
    rivet((0, -56, 250), 4, F, iron)
    for j in range(21):
        with at(rot=(0, 0, T * j / 21)):
            ell(
                (97, 0, 47),
                (14, 17, 12),
                rng().choice([stone, sand, "be7761", "f2c587", ivory]),
                n=8,
            )
            ell((77, 13, 53), (23, 17, 9), rng().choice([leaf, lime, green]), n=8)
    for x, y, d in [(-41, -65, 1), (-6, -82, 0.6)]:
        with at((x, y, 52), rot=(0, x * 0.004, 0), scale=d):
            lathe(O, [(13, 0), (11, 9), (7, 35), (6, 43)], ivory, 12)
            lathe(
                O,
                [(6, 39), (23, 37), (27, 41), (25, 48), (19, 56), (11, 61)],
                gloss(cherry),
                18,
            )
            ell((0, 0, 61), (11, 11, 4), red)
            for j in range(7):
                with at(rot=(0, 0, T * j / 7)):
                    ell((19, 0, 55), (4, 4, 3), white)
    for x, y, z, turn, c in [
        (-64, 5, 179, -0.15, pine),
        (69, 15, 164, -0.33, green),
        (-80, 7, 127, 0.2, "2b8a4b"),
        (108, 4, 100, -0.43, leaf),
        (48, -47, 115, 1.3, green),
        (-34, 69, 143, 0.67, leaf),
    ]:
        path = bez(
            [
                (0, 0, 52),
                (x * 0.25, y * 0.6, z * 0.98),
                (x * 0.6, y, z * 1.1),
                (x, y, z),
            ],
            11,
        )
        tube(path, 2.2, green, 6)
        for j in range(2, 11):
            with at(path[j], rot=(0, 0.34 * x / 60, turn)):
                for s in sides:
                    width = 15 * (1 - (j / 16) ** 2)
                    lobe(
                        O,
                        (width, width * 2.33, width),
                        tone(c, 1 + j * 0.025),
                        rot=(1.46, s * 0.874, 0),
                        n=4,
                    )
    curl([(0, 0, 49), (22, 20, 135), (-12, 16, 171), (20, 14, 206)], 3.2, leaf)
    arc((30, 14, 196), 14, 3.6, leaf, -2, 2.4, F, 13)


def wax_lamp():
    edit(
        "Revolved a midnight-blue hourglass shell with brass edging, a vented skirt and an amber rocker. Inside the tapered glass a peach wax column breaks into drifting drops under the cap."
    )
    lathe(
        O,
        [
            (87, 0),
            (111, 7),
            (111, 16),
            (89, 41),
            (82, 68),
            (101, 113),
            (107, 128),
            (100, 139),
        ],
        gloss("44386d"),
        36,
    )
    for r, z in [(110, 17), (82, 65), (105, 129)]:
        ring((0, 0, z), r, 4, honey_gold, n=36)
    for i in range(16):
        with at(rot=(0, 0, T * i / 16)):
            if i:
                tile((0, -95, 40), 8, 19, 8, ink, 4)
    tile((0, -98, 38), 47, 25, 17, iron, 8)
    box((0, -108, 39), (28, 8, 15), "Yffb549", 3, (0.31, 0, 0))
    lathe(O, [(93, 133), (109, 175), (108, 189), (58, 438)], "Gedd6d6", 32)
    lathe(O, [(59, 429), (62, 437), (54, 465), (45, 478), (32, 481)], gloss(indigo), 34)
    ring((0, 0, 437), 61, 4, light_gold, n=32)
    knob((0, 0, 481), 16, 7, bronze, Z)
    # Wax drops are suspended in the fluid, with their independent travel
    # limited to avoid poking through the tapered shell.
    turned(
        O,
        [
            (85, 128),
            (90, 148),
            (78, 174),
            (42, 182),
            (19, 202),
            (14, 223),
            (24, 239),
            (14, 253),
        ],
        "Lff6142",
        24,
        warp=lambda a, r, z, k: (
            r * cos(a) + 19 * sin(z * 0.043) * clamp01((z - 148) / 52),
            r * sin(a),
            z,
        ),
        shade=lambda a, r, z, k: mix("ff4121", "ffbb7a", clamp01((z - 140) / 125)),
    )
    for j, (x, y, z, w, h, v) in enumerate(
        [
            (-42, 0, 283, 38, 49, 32),
            (38, 10, 253, 29, 37, 27),
            (19, 2, 375, 43, 51, 32),
            (-42, -14, 368, 12, 15, 25),
            (39, -29, 310, 13, 18, 47),
            (-58, -33, 209, 10, 12, 29),
        ]
    ):
        name = "Wax" + str(j)
        with part(name, (x, y, z)):
            turned(
                (x, y, z),
                [(w * sin(P * i / 11), h * (-cos(P * i / 11))) for i in range(1, 11)],
                "Lff6953",
                16,
                warp=lambda a, r, z, k: (
                    r * cos(a) * (1 - 0.11 * z / h),
                    r * sin(a),
                    z,
                ),
                shade=lambda a, r, z, k: mix("ff402d", "ffc047", (k / 10) ** 1.42),
            )
            ell(
                (x - w * 0.41, y - w * 0.7, z + h * 0.47),
                (w * 0.15, w * 0.075, h * 0.15),
                lamp,
            )
        motion(name, "y", [-v * 0.0005, v * 0.0005], "slide")
    flare((0, -88, 88), 10, 17, light_gold)


def pocket_pinball():
    edit(
        "Built a tabletop flipper toy with separate plunger, ball and two bats. Set the shooting lane and rubber posts under a three-star backboard. The illustrated playfield tracks a tiny moon mission."
    )
    rubber_feet(258, 429, 64, 16)
    puck((0, 0, 76), 322, 509, 73, gloss(teal), 11, 5)
    tile((0, 239, 184), 336, 225, 56, gloss(red), 14, 4)
    art = Print(navy, 456, 816, aa=2)
    # Backglass occupies a separate strip above the playfield.
    art.rect(ink, 50, 89, 100, 22)
    art.text("fdd780", "MOON RUN", 50, 91, 89, 7.4, slant=0.14)
    art.text(coral, "002450", 50, 82.5, 36, 4.6)
    art.line(peach, 0.52, (9, 27), (9, 64), (29, 74), (65, 74), (83, 68), (83, 20))
    art.line("66b1cd", 1.25, (41, 4), (9, 12), (21, 24), (34, 21))
    art.line("66b1cd", 1.25, (49, 4), (82, 12), (66, 24), (54, 21))
    art.disk("326693", 45, 43, 29, 16)
    art.disk("f39336", 45, 43, 23, 12.82)
    art.line(cream, 2.4, (12, 39), (76, 48))
    art.disk("dc6a45", 52, 50, 4, 2.23)
    for k in range(43):
        x, y = rng().uniform(7, 89), rng().uniform(8, 74)
        if 22 < x < 73 and 29 < y < 53:
            continue
        pinball_star(art, x, y, 1.6, 0.93, vanilla)
    art.text(white, "BONUS", 44, 24, 35, 4)
    plate((0, 209, 218), 296, 124, 14, 9, gilt, region=(0, 78, 100, 22), bevel=3)
    for x in row(3, 56):
        star((x, 198, 266), 11, light_gold, 9)
    plate(
        (0, -16, 113),
        287,
        450,
        9,
        9,
        gloss(teal),
        region=(0, 0, 100, 77),
        rot=axes(Z),
        bevel=2,
    )
    for s in sides:
        puck((149 * s, -11, 120), 26, 488, 48, gloss(red), 5, 3)
        for y in row(7, 61):
            twirl((149 * s, y, 146), 6, 7, lamp, Z, 12)
        twirl((s * 152, -169, 91), 18, 38, gloss(gold), X, 16)
        for x, y in [(78, -127), (113, -79), (108, 132)]:
            twirl((s * x - 15, y, 133), 11, 31, pewter, Z, 14)
            ring((s * x - 15, y, 139), 11, 3, red)
        name = "Flipper" + ("L" if s < 0 else "R")
        with part(name, (s * 81 - 15, -142, 126)):
            with at((s * 81 - 15, -142, 126), rot=(0, 0, s * 0.52)):
                stick(O, (-65 * s, 0, 0), 11, ivory, 6, n=12)
                twirl(O, 11, 24, honey_gold, Z, 16)
        motion(name, "y", [-35, 0] if s > 0 else [0, 35])
    for j, (x, y) in enumerate(
        [(-64, 26), (35, 26), (-84, 112), (54, 112), (-15, 153)]
    ):
        twirl((x, y, 131), 26, 30, iron, Z, 16, 3.3)
        ring((x, y, 141), 25, 4, white, n=18)
        twirl((x, y, 155), 25, 19, gloss([gold, aqua, coral, leaf, rose][j]), Z, 18, 5)
        star((x, y, 166), 15, cream, 3, axis=Z)
    box((97, -41, 125), (8, 317, 24), pewter, 2)
    twirl((116, -259, 87), 17, 21, gun, F)
    with part("Plunger", (116, -253, 87)):
        twirl((116, -277, 87), 7, 71, chrome, F)
        twirl((116, -306, 87), 19, 18, gloss(red), F, 16, 4)
    motion("Plunger", "z", [0, 0.028], "slide")
    with part("Ball", (-19, 35, 134)):
        ell((-19, 35, 134), 16, "Hddeeff", n=16, m=10)
    motion("Ball", "z", [-0.06, 0.123], "slide")
    tile((0, 267, 207), 187, 92, 9, gloss(cherry), 5)
    grill((0, 272, 208), 133, 57, 6)
    pins((0, 271, 207), 157, 70, 4)


def sugar_orbit():
    edit(
        "Stepped the red dispenser on a rubber sole and wrapped its globe in a scalloped brass seat. Added a working chrome coin knob, gum return chute and individually stacked candy in seven flavours."
    )
    lathe(
        O,
        [
            (94, 0),
            (110, 7),
            (114, 18),
            (98, 38),
            (81, 149),
            (92, 183),
            (101, 190),
            (101, 204),
        ],
        gloss(cherry),
        36,
    )
    ring((0, 0, 19), 111, 5, honey_gold, n=36)
    ring((0, 0, 196), 102, 8, honey_gold, n=36)
    for j in range(20):
        with at(rot=(0, 0, T * j / 20)):
            ell((0, -98, 195), (18, 9, 19), ivory)
    tile((0, -97, 48), 88, 52, 32, chrome, 13)
    tile((0, -116, 43), 64, 31, 12, rubber, 7)
    puck((0, -120, 25), 93, 89, 14, steel, 12, 4)
    gasket((0, -123, 33), 83, 72, 12, 5, pewter, Z)
    twirl((0, -89, 116), 43, 44, gun, F, 26, 4)
    twirl((0, -111, 116), 36, 13, chrome, F, 24, 2)
    twirl((0, -94, 172), 19, 33, pewter, F, 20, 3)
    tile((0, -111, 172), 5, 20, 7, ink, 2)
    with part("Crank", (0, -123, 116)):
        twirl((0, -118, 116), 13, 23, iron, F, 14)
        tile((0, -126, 116), 72, 16, 23, gun, 7, 2)
        tile((0, -138, 116), 57, 5, 5, bright, 2)
    motion("Crank", "z")
    twirl((0, 84, 115), 43, 16, bronze, Y, 26, 5)
    with at((0, 96, 115), rot=(0, 0, P)):
        lettering(O, "5", 33, 47, vanilla, 9)
    # Stagger the spherical layers to keep individual balls legible.
    for j, (r, z, k) in enumerate(
        [(69, 219, 8), (102, 266, 12), (115, 315, 14), (108, 364, 13), (88, 411, 11)]
    ):
        for h in range(k):
            a = h * T / k + j * 0.227
            ell(
                (r * cos(a), r * sin(a), z),
                29,
                gloss([coral, sky, lemon, pink, aqua, mint, gold][(h + 3 * j) % 7]),
                n=11,
                m=7,
            )
        for h in range(3):
            a = h * T / 3 + j * 0.7
            ell(
                (33 * cos(a), 33 * sin(a), z),
                31,
                gloss([pink, orange, blue][h]),
                n=9,
                m=6,
            )
    ell((0, 0, 446), 39, gloss(sky), n=14)
    ell((0, 0, 331), (157, 157, 157), "Tbbedfc", n=30, m=18)
    lathe(O, [(102, 445), (107, 459), (102, 473), (68, 481), (33, 488)], gloss(red), 32)
    ring((0, 0, 452), 105, 5, honey_gold, n=32)
    twirl((0, 0, 490), 21, 14, honey_gold, Z, 16, 4)
    ell((0, 0, 510), (20, 20, 17), light_gold)


def souvenir_viewer():
    edit(
        "Paired the padded eye cups with two blue lenses, an advance lever and finger ridges. Drew eight little route landscapes on the slide wheel, with a second route badge on the red shell."
    )
    tile((0, 0, 91), 286, 165, 113, gloss(red), 32, 13, 6)
    gasket((0, -23, 94), 285, 163, 28, 3.4, gloss(cherry))
    tile((0, 54, 91), 230, 101, 17, gloss(cherry), 21, 5)
    pins((0, 64, 91), 181, 76, 4, pewter)
    with at((0, 64, 92), rot=(0, 0, P)):
        lettering((0, -2, 0), "MILES", 145, 38, ivory, 7, slant=0.15)
        tile((0, -2, -28), 135, 6, 6, gold)
    for s in sides:
        x = s * 72
        lathe(
            (x, 0, 88), [(58, 43), (63, 65), (60, 93), (50, 103)], gloss(cherry), 26, F
        )
        twirl((x, -108, 88), 48, 27, gloss(ivory), F, 24, 7)
        ring((x, -126, 88), 36, 9, rubber, F, n=26)
        ell((x, -123, 88), (33, 8, 33), "H226583", n=18, m=10)
        ell((x - 11, -130, 99), (8, 3, 8), ice)
        for z in row(5, 15):
            tile((s * 142, 0, 88 + z), 9, 8, 56, gloss("ce3532"))
    twirl((139, 4, 118), 17, 51, gun, X)
    with part("Advance", (157, 4, 118)):
        stick((158, 4, 118), (181, 4, 188), 8, gun)
        tile((182, 4, 190), 29, 31, 36, gloss(cherry), 7)
        for s in sides:
            rivet((182, 17 * s + 4, 190), 4, (0, s, 0), honey_gold)
    motion("Advance", "z", [-19, 16])
    art = Print("164453", 512, 192, aa=2)
    for i in range(8):
        x = i * 12.5
        art.rect([sky, "ee8e70", mint, "52539b"][i % 4], x + 6.25, 50, 12, 97)
        art.disk(lemon, x + 4, 69, 2.33, 6.2)
        art.fill(
            [teal, navy][i % 2],
            [(x, 47), (x + 5, 62), (x + 7, 33), (x + 11, 51), (x + 12, 22), (x, 17)],
        )
        art.fill(ivory, [(x + 3, 56), (x + 5, 62), (x + 6, 50), (x + 5, 54)])
        art.rect([green, pine, blue, cherry][i % 4], x + 6, 12, 12, 22)
        art.text(cream, str(i + 1), x + 6, 12, 4, 17)
    with part("Reel", (0, 0, 159)):
        twirl((0, 0, 159), 128, 7, vanilla, F, 40, 1.5)
        for j in range(16):
            with at((0, 0, 159), rot=(0, T * j / 16, 0)):
                tile((0, 0, 98), 35, 42, 9, ebony, 3)
                plate(
                    (0, -5, 98),
                    30,
                    36,
                    2,
                    2,
                    ebony,
                    region=(j % 8 * 12.5 + 1, 1, 10.5, 97),
                    bevel=0.4,
                    back=(j % 8 * 12.5 + 1, 1, 10.5, 97),
                )
                plate(
                    (0, 5, 98),
                    30,
                    36,
                    2,
                    2,
                    ebony,
                    region=(j % 8 * 12.5 + 1, 1, 10.5, 97),
                    bevel=0.4,
                    rot=axes(Y),
                )
                tile((0, 0, 68), 7, 9, 9, iron, 2)
        twirl((0, 0, 159), 13, 10, pewter)
    motion("Reel", "z")


def prickly_cuppa():
    edit(
        "Wheel-threw a heart mug with a glazed saucer and coffee-brown soil. Shaped the cactus into three ribbed pads with raised golden areoles, clusters of spines and a pair of pink flowers."
    )
    lathe(
        O,
        [
            (62, 0),
            (77, 6),
            (100, 17),
            (107, 26),
            (102, 33),
            (89, 24),
            (69, 14),
            (41, 11),
        ],
        gloss("f1ab40"),
        32,
    )
    ring((0, 0, 31), 103, 3.8, vanilla, n=32)
    lathe(
        O,
        [
            (42, 11),
            (46, 15),
            (53, 37),
            (68, 96),
            (69, 118),
            (63, 122),
            (57, 115),
            (55, 74),
        ],
        gloss(cream),
        32,
    )
    ring((0, 0, 118), 67, 6, gloss(white), n=32)
    twirl((0, 0, 112), 61, 12, board(choc), Z, 26)
    curl(
        [(57, 0, 86), (118, 0, 107), (123, 0, 9), (50, 0, 37)],
        7.4,
        gloss(white),
        19,
        12,
    )
    kiss((0, -60, 72), 31, gloss(rose), 0.49)
    for i in range(19):
        a = T * i / 19
        ell(
            (47 * cos(a), 47 * sin(a), 117), (5, 6, 3), rng().choice([bark, wood, sand])
        )

    def pad(p, r, h, tilt):
        with at(p, rot=(0, tilt, 0)):

            def section(a, q, z, k):
                q = q * (0.97 + 0.05 * cos(a * 8))
                return (q * cos(a), q * 0.71 * sin(a), z)

            turned(
                O,
                [
                    (r * 0.46, 0),
                    (r * 0.74, h * 0.18),
                    (r * 0.94, h * 0.4),
                    (r, h * 0.57),
                    (r * 0.88, h * 0.81),
                    (r * 0.63, h * 0.93),
                    (r * 0.29, h),
                ],
                green,
                32,
                warp=section,
                shade=lambda a, q, z, k: mix(
                    "145442", "6fbd76", clamp01(0.3 + 0.35 * z / h + 0.28 * cos(a * 8))
                ),
            )
            for j in range(8):
                for k in range(3):
                    z = h * (0.29 + 0.224 * k + 0.065 * (j % 2))
                    a = T * j / 8
                    f = z / h
                    t = (
                        0.74 + 0.2 * (f - 0.18) / 0.22
                        if f < 0.4
                        else (
                            0.94 + 0.06 * (f - 0.4) / 0.17
                            if f < 0.57
                            else 1 - 0.12 * (f - 0.57) / 0.24
                        )
                    )
                    with at(section(a, r * t, z, k), rot=(0, 0, a)):
                        ell(O, (3.3, 3.2, 4.8), ivory)
                        for s in sides:
                            stick(O, (6.6, s * 1.4, s * 2.3), 0.89, lemon, 0.31, n=5)

    pad((0, 0, 110), 38, 110, -0.09)
    pad((15, 3, 142), 24, 65, 0.79)
    pad((-20, 0, 186), 23, 56, -0.68)
    for p, d in [((-55, 0, 231), 24), ((-34, -7, 225), 15)]:
        flowerhead(p, d, pink, gold, 9, rot=(-0.72, 0, 0))


def clockwork_mouse():
    edit(
        "Covered a small wind-up chassis with grey felt and a white belly. Set the eyes in their sockets and stitched pink patches inside the ears. The butterfly key turns above an articulated wheelset."
    )
    puck((0, 0, 38), 87, 98, 29, iron, 8)
    with part("Axle", (0, 0, 28)):
        stick((-74, 0, 28), (74, 0, 28), 7, gun)
        for s in sides:
            roller((s * 63, 0, 28), 28, 17, rubber, X, bronze)
    motion("Axle", "x")
    ell((0, 25, 77), (76, 97, 61), "a9eacbe", n=22, m=12)
    ell((0, -51, 59), (62, 68, 38), "Ff7e7d3", n=18)
    ell((0, -61, 80), (68, 66, 52), "a79889e", n=20, m=12)
    for s in sides:
        ell((55 * s, -49, 116), (34, 19, 38), "a8798ad", (0, s * 0.43, s * 0.23), n=14)
        ell((57 * s, -62, 116), (24, 9, 28), "Ff5b1b7", (0, s * 0.43, s * 0.23), n=14)
        for k in range(6):
            a = k * P / 6 + P * 0.136
            with at((57 * s, -62, 116), rot=(0, s * 0.43, s * 0.23)):
                stick(
                    (18 * cos(a), -5.6, 21 * sin(a)),
                    (18 * cos(a + 0.22), -5.6, 21 * sin(a + 0.22)),
                    1.5,
                    vanilla,
                    n=5,
                )
        peeper((31 * s, -115, 89), 10)
        for k in [-1, 0, 1]:
            curl(
                [
                    (12 * s, -118, 71),
                    (36 * s, -139, 66 + k * 14),
                    (75 * s, -143, 68 + 18 * k),
                ],
                1.61,
                ink,
                7,
                6,
            )
    ell((0, -127, 71), (14, 11, 12), gloss(choc))
    crescent((0, -121, 57), 8, choc, 1.7)
    curl([(0, 93, 62), (73, 169, 100), (148, 156, 45), (124, 66, 38)], 6, "Ff392ad")
    ell((124, 66, 38), 12, gloss(coral))
    twirl((0, 22, 140), 14, 13, bronze, Z)
    with part("Wind", (0, 22, 139)):
        key_handle((0, 22, 160), 28, light_gold)
    motion("Wind", "y")


def lucky_paw():
    edit(
        "Modelled a cream shop cat with calico patches, painted toes and a folded ear. The beckoning paw waves over a polished fortune coin. A little slit bell hangs from its red collar."
    )
    for s in sides:
        ell((s * 45, -21, 28), (36, 49, 28), gloss(vanilla), n=16)
        for j in [-1, 1]:
            curl(
                [
                    (s * 45 + j * 9, -69, 27),
                    (s * 45 + j * 7, -67, 34),
                    (s * 45 + j * 7, -63, 40),
                ],
                1.9,
                oak,
                6,
                6,
            )
    turned(
        O,
        [(45, 3), (59, 12), (72, 28), (80, 72), (74, 114), (53, 163), (41, 178)],
        gloss(vanilla),
        28,
        shade=lambda a, r, z, i: mix(
            vanilla, "da8b43", clamp01(sin(a + 0.4) * 2) * clamp01((127 - z) * 0.022)
        ),
    )
    for s in sides:
        with at((s * 51, 0, 225), rot=(0, 0.193 * s, 0)):
            lathe(
                O,
                [(25, -12), (25, 5), (19, 26), (6, 49)],
                gloss(choc if s > 0 else ivory),
                9,
            )
            poly([(-15, 11), (0, 41), (14, 11)], 17, 9, gloss(pink), F)
    ell((0, 0, 191), (84, 75, 70), gloss(vanilla), n=24, m=14, q=0.897)
    ell((52, 32, 217), (31, 24, 34), gloss(wood))
    for s in sides:
        crescent((s * 30, -70, 194), 12, choc, 3.6, True)
        ell((s * 45, -62, 177), (12, 6, 8), gloss(pink))
        for j in range(3):
            curl(
                [
                    (s * 24, -63, 159 + j * 8),
                    (s * 51, -72, 156 + j * 9),
                    (s * 70, -42, 157 + j * 12),
                ],
                2.2,
                choc,
                7,
            )
    ell((0, -76, 180), (8, 5, 6), gloss(rose))
    crescent((0, -74, 171), 7, choc, 2)
    ring((0, 0, 142), 65, 8, gloss(red), n=24)
    ell((-16, -73, 134), 15, honey_gold)
    tile((-16, -87, 130), 18, 3, 4, bronze, 1)
    with at((9, -74, 79), rot=(0, 0.36, 0), scale=(0.79, 1, 1)):
        twirl(O, 54, 17, honey_gold, F, 30, 4)
        ring((0, -7, 0), 44, 4, light_gold, F, n=24)
        tile((0, -8, 0), 21, 19, 4, bronze)
        for s in sides:
            for j in [-1, 1]:
                tile((0, -9, s * (24 + 5 * j)), 34, 6, 4, bronze)
    ell((59, -61, 95), (26, 34, 44), gloss(vanilla), (0, 0.22, 0))
    with part("Paw", (-58, -35, 99)):
        curl(
            [(-54, -27, 86), (-108, -40, 95), (-119, -52, 159), (-96, -59, 189)],
            22,
            gloss(vanilla),
            12,
            12,
        )
        ell((-97, -64, 191), (29, 29, 27), gloss(vanilla))
        for x in row(3, 14):
            ell((-97 + x, -88, 201), (6, 5, 8), pink)
        ell((-97, -93, 184), (13, 5, 9), pink)
    motion("Paw", "z", [-15, 4])
