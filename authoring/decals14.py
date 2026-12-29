"""Garage walls, banners and illuminated signs. Every hanger has a wall-facing bearing surface."""

from craft14 import *


def hanger(y, z, w=96, by=0, spacing=0):
    """A keyhole plate and rubber stand-offs. The mounting depth is set after assembly."""
    socket("Hook", (0, y, z))
    with at((0, y, z), rot=(0, 0, P), scale=w / 96):
        tile(O, 96, 58, 9, gun, 12, 2.8)
        tile((0, -5, -3), 15, 27, 4, ebony, 7)
        twirl((0, -6, -13), 11, 4, ebony, F, 16)
        for s in sides:
            rivet((35 * s, -6, 0), 6, F, pewter)
    if by:
        for s in sides:
            twirl((s * spacing, y, by), w * 0.139, w * 0.157, rubber, Y, 14, 2.3)
            rivet((s * spacing, y + w * 0.06, by), w * 0.05, Y, gun)


def strike(p, w, h, d, c):
    with at(p, scale=(w, 1, h)):
        poly(
            [
                (-0.21, 0.5),
                (0.42, 0.5),
                (0.094, 0.115),
                (0.5, 0.115),
                (-0.2, -0.5),
                (-0.052, -0.026),
                (-0.5, -0.026),
            ],
            0,
            d,
            c,
            F,
        )


def forecourt_clock():
    edit(
        "Stepped a cherry-red service station case with three swept wings, split brass bezel, embossed lightning finial and an access hatch. Printed minute marks and fitted three independent clock hands."
    )
    twirl((0, 0, 0), 191, 82, gloss(cherry), F, 48, 14)
    twirl((0, -44, 0), 176, 27, pewter, F, 48, 8)
    ring((0, -50, 0), 176, 5, white, F, 48)
    twirl((0, -57, 0), 165, 16, vanilla, F, 48, 5)
    art = Print(vanilla, 400)
    art.disk("d9b274", 50, 50, 48.6)
    art.disk(vanilla, 50, 50, 47.8)
    for j in range(60):
        a = j * T / 60
        art.line(
            ink,
            1.91 if j % 5 == 0 else 0.57,
            *[
                (50 + r * sin(a), 50 + r * cos(a))
                for r in (46, 41.5 if j % 5 == 0 else 44.5)
            ]
        )
        if not j % 5:
            art.text(
                ink,
                str(j // 5 if j else 12),
                50 + 34.5 * sin(a),
                50 + 34.5 * cos(a),
                8 if j < 46 and j else 13,
                10,
            )
    art.text(cherry, "VOLT", 50, 66, 22, 6.8, slant=0.16)
    art.text(ink, "SERVICE", 50, 32, 30, 5.6, track=2.1)
    art.rect(cherry, 50, 27, 18, 1)
    print_face((0, -65.4, 0), 321, 321, oval(0, 0, 160, n=44))
    ring((0, -66, 0), 162, 5, honey_gold, F, n=48)
    for i, (name, a, h, w, c) in enumerate(
        [
            ("Hour", -0.98, 94, 17, ebony),
            ("Minute", 0.807, 122, 10, ebony),
            ("Second", 0.45, 145, 3.9, red),
        ]
    ):
        with part(name, O):
            with at((0, -73 - i * 7, 0), rot=(0, a, 0)):
                poly(
                    [
                        (-w * 0.48, -19),
                        (w * 0.48, -19),
                        (w * 0.4, h * 0.78),
                        (0, h),
                        (-w * 0.4, h * 0.78),
                    ],
                    0,
                    5,
                    c,
                    F,
                )
                if i == 2:
                    stick(O, (0, 0, -47), 2.8, gloss(red))
                    ring((0, 0, -54), 9, 3, gloss(red), F, 14)
        motion(name, "z")
    hinge_rotor((0, -81, 0), 16, 42, copper)
    twirl((0, 41, 0), 102, 11, gloss(wine), Y, 40, 4)
    for i in range(7):
        x = (i - 3) * 18
        tile((x, 47, -17), 10, 88 - abs(x) * 0.53, 6, iron, 4)
    for s in sides:
        with at(scale=(s, 1, 1)):
            for j, c in enumerate([red, vanilla, red]):
                with at((143, -3, 35 - 49 * j), rot=(0, -0.067, 0)):
                    w = 237 - j * 29
                    poly(
                        round_loop(
                            [(0, 23), (w, 23), (w - 13, -1), (w - 44, -20), (0, -20)], 6
                        ),
                        0,
                        29,
                        gloss(c),
                        F,
                    )
                    tile(((w + 4) * 0.5, -15, 4), w - 60, 6, 5, bright, 3)
                    rivet((w - 29, 16, 7), 6, Y, bronze)
            rivet((78, 48, 25), 6, Y, honey_gold)
    ell((0, 0, 189), (67, 25, 16), pewter)
    strike((0, 0, 242), 64, 101, 17, light_gold)
    hanger(43, 129, 73, -125, 71)


def piston_hat_rack():
    edit(
        "Bevelled five stained planks and bolted on two steel straps. The four salvage pistons use forked connecting rods, enamel caps, polished wrist pins and twin compression rings."
    )
    for i, x in enumerate(row(5, 212)):
        tile(
            (x, 0, 0), 211, 235, 50, board(["a9623e", "b4693e", "bb7543"][i % 3]), 8, 6
        )
        for k in sides:
            rivet((x, -26, k * 86), 6, F, iron)
            rivet((x, 26, k * 86), 6, Y, iron)
    for s in sides:
        for y in [-1, 1]:
            tile((s * 482, y * 28, 0), 45, 246, 13, iron, 6)
            for k in sides:
                rivet((s * 482, y * 35, 87 * k), 9, (0, y, 0), pewter)
    hanger(29, 65, 115, -76, 300)
    for i, x in enumerate(row(4, 228)):
        c = [red, aqua, gold, coral][i]
        with at((x, -31, -7)):
            twirl(O, 72, 22, iron, F, 32, 6)
            twirl((0, -12, 0), 59, 10, gun, F, 28, 3)
            ring((0, -16, 0), 58, 2, pewter, F, 28)
            for s in sides:
                bolt((45 * s, -19, 0), 9, F, light_gold)
            with at((0, -16, 0), rot=(1.118, 0, 0)):
                twirl((0, 0, 18), 31, 39, steel, X, 16, 5)
                twirl((0, 0, 18), 14, 60, iron, X)
                for s in sides:
                    box((s * 13, 0, 65), (13, 39, 87), pewter, 4)
                    beam((0, 0, 86), (s * 24, 0, 114), 17, pewter, 3)
                    twirl((s * 23, 0, 116), 18, 14, steel, X, 18)
                box((0, 0, 68), (33, 13, 77), steel, 4)
                lathe(
                    O,
                    [(37, 103), (49, 109), (52, 116), (52, 184), (45, 190)],
                    gloss(c),
                    28,
                )
                for z in [151, 166]:
                    ring((0, 0, z), 52, 3.9, iron, n=26)
                twirl((0, 0, 189), 41, 6, chrome, Z, 24, 2)
                twirl((0, 0, 192), 30, 3, gun, Z)
                rivet((0, 0, 195), 13, Z, light_gold)
                twirl((0, 0, 126), 13, 108, iron, X, 16)
                for s in sides:
                    twirl((s * 53, 0, 126), 8, 3, pewter, X)
        lettering((x, -27, -89), str(i + 1), 19, 21, cream, 4)


def hill_climb_pennant():
    edit(
        "Sewed a tapered pennant below the turned rail and hanging cord. Twin snowy switchbacks rise through the red mountain patch. Added a three-star header, woven bindings and gold fringe."
    )
    socket("Hook", (0, 0, 910))
    twirl((0, 0, 714), 23, 624, board(wood), X, 26)
    for s in sides:
        twirl((300 * s, 0, 714), 28, 29, bronze, X, 22)
        ell((321 * s, 0, 714), 34, honey_gold)
        stick((284 * s, 0, 721), (0, 15, 910), 8, "Fedd4ab")
        ring((286 * s, 0, 714), 28, 6, ivory, X)
    ring((0, 18, 910), 19, 6, honey_gold, F)
    # Keep the heavy stitched perimeter proud of both the felt and the artwork.
    shape = [(-248, 695), (-248, 180), (0, -18), (248, 180), (248, 695)]
    poly(shape, 0, 13, "F223762", F)
    for i in range(5):
        twirl((i * 102 - 204, 0, 713), 27, 92, "F30537e", X, 18)
    art = Print("ba3435", 416, 576, aa=2)
    art.fill(
        "e59650",
        [(9, 38), (9, 56), (26, 61), (42, 73), (60, 61), (76, 57), (90, 52), (92, 38)],
    )
    art.disk("ffdc67", 72, 62, 8, 6)
    art.fill("ead1ad", [(7, 36), (11, 43), (42, 72), (59, 55), (68, 60), (93, 36)])
    art.fill("ffefd0", [(8, 38), (42, 72), (58, 55), (68, 60), (91, 38)])
    art.fill(
        "5990af", [(16, 38), (31, 52), (34, 50), (43, 65), (40, 51), (48, 55), (64, 37)]
    )
    art.fill(
        "284463",
        [
            (10, 35),
            (29, 47),
            (36, 45),
            (43, 53),
            (52, 42),
            (62, 49),
            (68, 54),
            (71, 49),
            (83, 43),
            (92, 35),
        ],
    )
    art.fill(
        "183733",
        [(8, 31), (8, 35), (18, 44), (35, 36), (59, 35), (85, 43), (92, 35), (92, 31)],
    )
    for x in [15, 24, 29, 74, 80, 87]:
        art.fill("183733", [(x - 5, 36), (x, 43 + x % 6), (x + 5, 36)])
    art.line(
        "ffcd68", 1.25, (54, 43), (57, 42), (49, 40.5), (57, 38), (42, 36), (61, 34)
    )
    art.text(vanilla, "HILL CLIMB", 50, 76, 84, 8, arch=1.5)
    art.text(vanilla, "FROSTPEAK", 50, 22, 58, 6, track=1.5)
    art.fill(light_gold, [(27, 16), (50, 6), (73, 16), (50, 9)])
    plate(
        (0, -11, 342),
        439,
        622,
        12,
        10,
        "F9a3131",
        loop=[(-219, 311), (-219, -148), (0, -309), (219, -148), (219, 311)],
        bevel=2,
    )
    for i in range(3):
        star(((i - 1) * 96, -20, 593), 37 + i % 2 * 6, gold, 10)
    for s in sides:
        for y in [-1, 1]:
            tube(
                [(0, 7 * y, 9), (231 * s, 7 * y, 191), (231 * s, 7 * y, 698)],
                3.2,
                cream,
                n=7,
            )
        for j in range(16):
            x = (j + 0.5) * s * 15.35
            z = 0.79 * abs(x) - 15
            stick((x, -1, z + 6), (x, -3, z - 21), 4, honey_gold, 5.7, n=7)
    with at((0, 8, 404), rot=(0, 0, P)):
        tile(O, 152, 43, 6, "Fdfc494", 4)
        lettering((0, -4, 0), "VALLEY", 124, 23, navy, 3)


def express_enamel():
    edit(
        "Pressed a speed-line oval with orange and cream pinstripes. The relief post van carries the heart stamp, an enamel window, small lamps and inset red hubs under the EXPRESS lettering."
    )
    with at(scale=(1.846, 1, 1)):
        twirl(O, 282, 51, gloss(orange), F, 56, 13)
        twirl((0, -25, 0), 260, 13, gloss(cream), F, 56, 5)
        twirl((0, -32, 0), 238, 14, gloss("117381"), F, 56, 5)
        ring((0, -36, 0), 239, 5, honey_gold, F, 56)
    for s in sides:
        rivet((454 * s, -37, 0), 16, F, iron)
    for j in range(3):
        tile((-223 - j * 8, -42, 23 - 35 * j), 224 - j * 19, 19, 11, gloss(gold), 8)
    with at((38, -54, -16)):
        tile((-65, 0, 0), 317, 194, 38, gloss(ivory), 27, 8)
        kiss((-73, -21, 1), 67, gloss(red))
        poly(
            [(86, 62), (176, 62), (212, -16), (245, -34), (245, -101), (85, -101)],
            0,
            35,
            gloss(cream),
            F,
        )
        poly([(107, 47), (161, 47), (188, -8), (107, -8)], 19, 11, gloss(petrolblue), F)
        tile((126, -19, -26), 36, 7, 9, honey_gold, 3)
        tile((243, -20, -68), 16, 25, 9, lamp, 6)
        tile((-216, -20, -61), 14, 31, 8, "Xf86d4c", 4)
        tile((9, -19, -89), 488, 19, 17, gloss("ffe1ac"), 7)
        for s in sides:
            twirl((s * 156, -26, -94), 52, 29, gloss(petrolblue), F, 26)
            twirl((s * 156, -40, -94), 43, 12, gloss(vanilla))
            twirl((s * 156, -47, -94), 29, 11, gloss(coral))
            twirl((s * 156, -53, -94), 13, 7, light_gold)
    lettering((0, -46, 136), "EXPRESS", 388, 59, ivory, 15, slant=0.17)
    for x in [-182, 183]:
        flare((x, -42, -159), 14, 22, vanilla)
    hanger(28, 185, 136, -155, 238)
    with at((0, 26, -9), rot=(0, 0, P)):
        tile(O, 184, 67, 7, gloss("d94b1c"), 11)
        lettering((0, -4, 0), "POST", 114, 33, cream, 4)


def twin_peak_rally_plate():
    edit(
        "Repressed the winning number in dark enamel over a cream Twin Peaks plate. Cut real mounting slots, rolled the red bead and lined up two stacks of chequered blocks at the sides."
    )
    holes = [round_rect(x, 0, 19, 42, 8, 3) for x in row(2, 512)]
    with at(rot=axes(F)):
        cutout(round_rect(0, 0, 560, 269, 22), holes, 19, gloss(ivory))
    gasket((0, -10, 0), 537, 244, 19, 6, gloss(cherry))
    lettering((0, -14, -5), "24", 218, 141, gloss(ink), 19, slant=0.121)
    lettering((0, -11, 92), "TWIN PEAKS", 247, 25, red, 8, slant=0.13)
    lettering((0, -11, -95), "RALLY", 131, 19, ink, 7)
    for s in sides:
        for j in range(3):
            for k in range(5):
                if (j + k) % 2 == 0:
                    tile(
                        (s * (155 + 32 * j), -12, (k - 2) * 32),
                        32,
                        32,
                        9,
                        gloss(ink),
                        2,
                    )
        for j in sides:
            rivet((247 * s, -13, 93 * j), 10, F, gun)
            bolt((247 * s, 9, 93 * j), 12, Y, gun)
        for z in [-95, 92]:
            tile((s * 178, -11, z), 66, 5, 5, gloss(red), 2)
    hanger(11, 59, 76, -64, 184)


def solstice_wreath():
    edit(
        "Bound two garlands of folded holly onto a willow hoop and set in red berry clusters. Finished the lower join with double loops of velvet ribbon, forked tails and two open bells."
    )
    ring(O, 193, 32, pine, F, n=36)
    for r, c in [(158, bark), (186, wood), (211, bark)]:
        ring((0, 19, 0), r, 11, board(c), F, 36)

    def holly(p, rot, c, shade):
        with at(p, rot):
            rings = []
            # Serrated veins with a tucked central fold.
            for i, (w, z) in enumerate(
                [
                    (2, 0),
                    (29, 21),
                    (20, 22),
                    (23, 41),
                    (39, 51),
                    (27, 51.8),
                    (20, 68),
                    (26, 85),
                    (14, 81),
                    (2, 105),
                ]
            ):
                y = -10 * sin(P * z / 105) - z * 0.06
                rings.append(
                    [
                        (w, y, z),
                        (w * 0.42, y - 5, z),
                        (0, y - 10, z),
                        (-w * 0.42, y - 5, z),
                        (-w, y, z),
                        (-w * 0.42, y - 2, z),
                        (0, y - 6, z),
                        (w * 0.42, y - 2, z),
                    ]
                )
            skin(rings, c)
            tube(
                [
                    (0, -10 * sin(P * z / 105) - z * 0.06 - 11, z)
                    for z in [0, 26, 52, 77, 104]
                ],
                1.7,
                shade,
                n=5,
            )

    for i in range(18):
        with at(rot=(0, i * T / 18, 0)):
            holly(
                (0, -15, 176),
                (0.21, 1.1, 0.26),
                ["145d46", "2f7755", "448f60"][i % 3],
                mint,
            )
            holly(
                (-12, -32, 185),
                (0.086, 1.926, -0.198),
                [pine, green, "4f935f"][i % 3],
                lime,
            )
            if i % 2 == 1:
                for x, z in [(-15, 191), (5, 170), (17, 200)]:
                    stick((0, -6, 189), (x, -49, z), 3, bark, n=6)
                    ell(
                        (x, -54, z),
                        19,
                        gloss(rng().choice([cherry, red, "be3242"])),
                        n=10,
                    )
                    ell((x, -73, z), 3, wine, n=6, m=3)
    for s in sides:
        with at((s * 124, -45, 166), rot=(0.48, s * 0.44, 0)):
            ring((0, 0, 27), 14, 4, light_gold, F, 14)
            lathe(
                O,
                [
                    (32, -26),
                    (35, -21),
                    (27, -16),
                    (23, -10),
                    (20, 10),
                    (11, 20),
                    (4, 22),
                    (5, 15),
                    (16, 9),
                    (19, -11),
                    (28, -23),
                ],
                honey_gold,
                18,
                closed=True,
            )
            stick((0, 0, 17), (0, 0, -21), 3, bronze)
            ell((0, 0, -21), 11, honey_gold)
        with at((0, -64, -186), scale=(s, 1, 1)):
            for h, c in [(0, "F8c2335"), (-11, "Fce3743")]:
                q = [
                    (0, h, 5),
                    (36, h + 8, 31),
                    (76, h + 6, 34),
                    (98, h - 5, 23),
                    (76, h - 18, 2),
                    (37, h - 18, -1),
                    (0, h, -4),
                ]
                strip(q, 46, 6, c, Z)
            poly(
                [(0, 0), (116, -144), (71, -134), (54, -171), (-16, -6)],
                8,
                11,
                "Fcf3140",
                F,
            )
            tube([(0, -14, -4), (55, -14, -151)], 2, light_gold, n=5)
    tile((0, -92, -185), 58, 65, 62, "Fbd2433", 22, 11)
    hanger(29, 188, 90)


def ember_neon():
    edit(
        "Bent a hot red and amber flame into two continuous glass tubes around a shaped black tray. Added ceramic clips, insulated terminals and the power cable leading back to the ventilated transformer."
    )
    path = round_loop(
        [
            (-157, -255),
            (-245, -152),
            (-290, -44),
            (-232, 164),
            (-197, 34),
            (-110, -14),
            (-54, 81),
            (-103, 319),
            (-39, 443),
            (46, 288),
            (195, 162),
            (219, 16),
            (277, 126),
            (291, -90),
            (224, -237),
            (115, -286),
            (-31, -306),
        ],
        29,
        4,
    )
    inner = round_loop(
        [
            (-55, -212),
            (-111, -126),
            (-39, -79),
            (32, 111),
            (112, -86),
            (94, -174),
            (31, -205),
        ],
        33,
        5,
    )
    poly(path, 0, 29, iron, F)
    poly([(x * 0.96, z * 0.96) for x, z in path], 15, 7, ebony, F)

    def glass_run(line, col, thick, loop):
        pts = [(x, -43, z) for x, z in line]
        tube(pts, thick, col, n=10, loop=loop)
        if not loop:
            for p in [pts[0], pts[-1]]:
                stick((p[0], -18, p[2]), p, thick * 1.13, ebony)
                ell(p, thick * 1.06, col)
        # Porcelain stand-offs clamp the tube in place.
        for i, (x, y, z) in enumerate(pts):
            if i % 9 == 2:
                stick((x, -1, z), (x, -41, z), 8.7, pewter)
                twirl((x, -15, z), 16, 13, ivory, F, 12)

    glass_run(path, "Lff4026", 12.1, True)
    glass_run(inner, "Lffba3a", 11, False)
    for p in (inner[0], inner[-1]):
        x, z = p
        curl([(x, 0, z), (x, 28, z + 17), (x, 22, -265), (x, 16, -311)], 5, rubber)
    tile((0, 0, -323), 332, 78, 71, gloss(coal), 18, 7)
    pins((0, -37, -323), 286, 43, 5, pewter)
    lettering((0, -39, -320), "EMBER", 227, 36, "Eff622c", 9, slant=0.12)
    for i, x in enumerate(row(13, 18)):
        tile((x, 36, -313), 7, 48, 5, iron, 3)
    curl(
        [(-117, 0, -354), (-94, -11, -501), (82, 4, -505), (120, 0, -354)], 8, ink, n=10
    )
    for s in sides:
        twirl((s * 117, 0, -365), 15, 22, iron, Z, 12)
    # The bracket has to bridge the depth of the wiring behind the tray.
    tile((0, 21, 93), 189, 92, 43, gun, 11)
    hanger(42, 93, 115)


def volt_atlas():
    edit(
        "Raked three ivory wings behind the enamel rosette. Debossed their feather channels, fitted paired brass studs and stamped a raised yellow lightning bolt between two porcelain stars."
    )
    twirl(O, 298, 52, iron, F, 48, 11)
    for s in sides:
        with at(scale=(s, 1, 1)):
            for i in range(3):
                x = 575 + 144 * i
                z = -125 + i * 107
                poly(
                    round_loop(
                        [(144, z - 8), (x - 73, z + 18), (x, z + 104), (143, z + 78)],
                        14,
                    ),
                    6,
                    42,
                    gloss(cream),
                    F,
                )
                poly(
                    round_loop(
                        [
                            (187, z + 11),
                            (x - 91, z + 32),
                            (x - 63, z + 69),
                            (199, z + 53),
                        ],
                        8,
                    ),
                    29,
                    11,
                    gloss(ivory),
                    F,
                )
                beam((221, -35, z + 22), (x - 130, -35, z + 39), 7, honey_gold)
                for px, pz in [(x - 86, z + 49), (325, z + 34)]:
                    rivet((px, -34, pz), 14, c=honey_gold)
                    bolt((px, 15, pz), 16, Y, bronze)
    twirl((0, -38, 0), 279, 49, honey_gold, F, 48, 11)
    twirl((0, -64, 0), 247, 28, gloss("295881"), F, 48, 8)
    twirl((0, -77, 0), 194, 21, gloss("3190ba"), F, 40, 7)
    ring((0, -80, 0), 244, 7.5, bright, F, 48)
    for s in sides:
        star((162 * s, -89, 0), 52, gloss(white), 18)
        flare((184 * s, -86, 62 * s), 13, 24, white)
    strike((0, -91, 0), 212, 333, 28, gloss(lemon))
    lettering((0, -84, 207), "VOLT", 135, 32, white, 14, bow=4)
    lettering((0, -84, -219), "ATLAS", 144, 35, white, 15, bow=13)
    hanger(28, 198, 144, -175, 129)
    twirl((0, 27, 0), 125, 13, gun, Y, 28, 5)
    for s in sides:
        rivet((93 * s, 33, 0), 9, Y, honey_gold)


def dispatch_key_board():
    edit(
        "Rebuilt the dispatch board with four enamel numbers in brass ticket frames. Three differently cut keys hang from their posts with coloured ID fobs. Bay two is out on a run."
    )
    tile(O, 702, 312, 43, board(wood), 22, 8)
    tile((0, -27, 78), 636, 118, 22, gloss(pine), 9)
    puck((0, -34, 167), 778, 128, 31, board(bark), 18, 4)
    for x in row(2, 666):
        with at((x, -33, 104), SIDE):
            poly([(-49, 46), (14, 46), (14, -41)], 0, 32, board(bark))
        tile((x, -18, -23), 26, 221, 27, board(bark), 6)
    # Three keys have separate pivots, with the middle vacancy deliberate.
    for i, x in enumerate(row(4, 151)):
        c = [coral, sky, lemon, lilac][i]
        tile((x, -37, 78), 126, 70, 16, honey_gold, 9, 3)
        tile((x, -46, 78), 98, 56, 9, vanilla, 7)
        lettering((x, -51, 78), str(i + 1), 26, 36, choc, 7)
        for s in sides:
            rivet((x + s * 56, -46, 78), 3.7)
        twirl((x, -33, -44), 36, 25, bronze, F, 24, 4)
        twirl((x, -42, -44), 28, 12, gloss(c))
        twirl((x, -71, -44), 11, 71, pewter)
        twirl((x, -101, -44), 21, 12, honey_gold, F, 20, 3)
        rivet((x, -109, -44), 8)
        if i == 1:
            continue
        with part("Key" + str(i + 1), (x, -71, -44)):
            with at((x, -70, -62), rot=(0, 0.121 * i - 0.18, 0)):
                metal = brass if i != 2 else pewter
                ring(O, 33, 6.1, chrome, F, 24)
                with at((12, 0, -128)):
                    ring((0, 0, 71), 26, 8, metal, F, 22)
                    stick((0, 0, 43), (0, 0, -64), 8, metal)
                    twirl((0, 0, 23), 15, 11, metal, Z)
                    for j in range(3):
                        w = 18 + (j + i) % 3 * 7
                        tile((w * 0.5, 0, -13 - j * 19), w + 8, 15, 13, metal, 2)
                with at((-31, -12, -45), rot=(0, 0.153, 0)):
                    tile((0, 0, -22), 47, 72, 10, gloss(c), 8)
                    twirl((0, -5, 5), 8, 9, bronze)
                    ring((0, 0, 11), 11, 4, bronze, Y, 14)
                    lettering((0, -6, -25), str(i + 1), 20, 26, ink, 4)
        motion("Key" + str(i + 1), "z", [-8, 8])
    hanger(24, 84, 112, -83, 278)


def picture_frame(w, h, c, bg):
    tile(O, w, h, 39, board(c), 16, 5)
    tile((0, -18, 0), w - 51, h - 51, 21, light_gold, 9)
    tile((0, -29, 0), w - 72, h - 72, 13, bg, 7)
    gasket((0, -23, 0), w - 48, h - 48, 10, 5, bronze)
    tile((0, 20, 0), w - 41, h - 41, 7, board(tone(c, 0.94)), 7)
    for x in row(3, w * 0.378):
        for s in sides:
            tile((x, 27, s * (h / 2 - 26)), 15, 35, 8, gun)
            rivet((x, 31, s * (h / 2 - 21)), 4, Y, honey_gold)
    hanger(29, h * 0.36, 125, -h * 0.36, w * 0.33)


def endurance_medals():
    edit(
        "Set a podium of cast medals into a lined walnut case. Hung each rank on its own folded ribbon, striped with cream and pinned to a brass rail above a relief laurel."
    )
    picture_frame(791, 596, bark, "F373668")
    for i, x in enumerate(row(3, 216)):
        c = [teal, cherry, sky][i]
        metal = [copper, light_gold, pewter][i]
        z = 164 + (i % 2) * 38
        with at((x, -51, z)):
            tile(O, 171, 26, 34, honey_gold, 8)
            for s in sides:
                rivet((s * 72, -17, 0), 8, F, bronze)
                path = [(s * 46, -6, 0), (s * 57, -2, -108), (s * 8, -23, -193)]
                strip(path, 44, 9, "F" + c)
                for j in sides:
                    strip(
                        [(u + j * 13, v - 4.7, w) for u, v, w in path], 4, 2, "Ffff1d5"
                    )
            ring((0, -24, -209), 24, 7, metal, F, 18)
            with at((0, -37, -308)):
                twirl(O, 93, 29, metal, F, 36, 9)
                ring((0, -16, 0), 81, 5, metal, F, 36)
                twirl((0, -16, 0), 62, 8, gloss(tone(c, 0.76)), F, 28, 3)
                lettering((0, -24, -6), str([3, 1, 2][i]), 48, 67, metal, 13)
                star((0, -23, 42), 12, vanilla, 6)
                for s in sides:
                    for k in range(7):
                        with at(rot=(0, s * (0.395 + 0.25 * k), 0)):
                            ell((0, -17, -72), (7, 3, 13), metal, (0, s * 0.9, 0), n=8)
    lettering((0, -37, 233), "ENDURANCE", 345, 32, cream, 7, track=2)


def atlas_print():
    """An illustrated route diagram for six stops on the way to Rocket Ridge."""
    art = Print("ffeec9", 864, 544, aa=2)
    for i in range(8):
        art.line("ecdcb2", 0.19, (0, i * 12.5), (100, i * 12.5))
        art.line("ecdcb2", 0.19, (i * 12.5, 0), (i * 12.5, 100))
    for k, (x, y, r, h, c) in enumerate(
        [
            (19, 20, 17, 14, "c1d68b"),
            (21, 55, 16, 12, "94c194"),
            (43, 72, 16, 14, "cedada"),
            (61, 69, 18, 18, "abcc9c"),
            (72, 25, 18, 18, "f1c284"),
            (89, 60, 14, 15, "dec6b1"),
        ]
    ):
        art.fill(
            c,
            [
                (
                    x + r * cos(a) * (1 + 0.09 * sin(a * 5 + k)),
                    y + h * sin(a) * (1 + 0.103 * cos(a * 3 + k)),
                )
                for a in [i * T / 27 for i in range(27)]
            ],
        )
    river = [
        (-6, 69),
        (14, 69),
        (28, 64),
        (34, 57),
        (42, 34),
        (56, 21),
        (85, 14),
        (105, 17),
    ]
    art.line("6cbed2", 7, *river)
    art.line("94d3d5", 5.5, *river)
    for i in range(32):
        x = (23.43 * i) % 100
        y = (83.63 * i) % 100
        if y > 92 or i % 2:
            continue
        art.line("388ba5", 0.23, (x, y), (x + 2, y))
    for x, y in [
        (9, 12),
        (6, 17),
        (21, 46),
        (25, 59),
        (31, 53),
        (55, 81),
        (58, 84),
        (70, 59),
        (15, 28),
    ]:
        art.fill("437258", [(x - 2, y), (x, y + 6), (x + 2, y)])
        art.rect(bark, x, y, 0.8, 2)
    for x, y in [(31, 72), (36, 74), (49, 80), (52, 77), (78, 30), (74, 33)]:
        art.fill(
            tone(navy, 1.1) if x < 60 else wood, [(x - 4, y), (x, y + 7), (x + 4, y)]
        )
        art.fill(white, [(x - 2, y + 3.5), (x, y + 7), (x + 2, y + 3.5)])
    roads = [
        [(17, 4), (33, 20), (40, 33), (48, 54), (52, 70), (72, 87), (80, 100)],
        [(0, 37), (24, 37), (47, 47), (70, 45), (81, 34), (99, 32)],
        [(4, 52), (28, 48), (37, 35), (48, 26), (72, 45), (99, 74)],
    ]
    for path in roads:
        art.line(wood, 1.15, *path)
        art.line(vanilla, 0.82, *path)
    art.rect(petrolblue, 15, 89, 28, 18, 1)
    art.text(white, "DELIVERY", 15, 92, 23, 5, 1.25)
    art.text(cream, "ROUTES", 15, 85, 24, 6)
    for x, y, word in [
        (17, 13, "BUTTERCUP"),
        (22, 43, "PINEWOOD"),
        (41, 86, "FROSTPEAK"),
        (60, 73, "RIVERTON"),
        (71, 18, "DUSTBOWL"),
        (87, 64, "ROCKET RIDGE"),
        (47, 7, "PORT CLEMENTINE"),
    ]:
        art.rect("fff7e9", x, y, len(word) * 1.45 + 3, 4.6, 1.5)
        art.text(ink, word, x, y, len(word) * 1.45, 2.7)
    return art


def drivers_pin_map():
    edit(
        "Drew the seven districts, the river and the road junctions on a folding route sheet pinned to cork. Six red pins carry the driver's actual string line. A yellow note marks the collection time."
    )
    picture_frame(1267, 828, bark, board(sand))
    art = atlas_print()
    plate((0, -38, 0), 1104, 680, 7, 3, vanilla, bevel=1)
    pins((0, -43, 0), 1067, 646, 9, gun)
    for x in row(3, 284):
        box((x, -42, 0), (3, 2, 680), "dbcdad")
    path = [
        (-427, -85, -168),
        (-322, -85, 53),
        (-99, -85, 185),
        (102, -85, 92),
        (228, -85, -125),
        (428, -85, 32),
    ]
    for a, b in zip(path, path[1:]):
        stick(a, b, 5.8, wine)
    for x, y, z in path:
        twirl((x, -65, z), 6, 63, iron, F, 10)
        ell((x, -108, z), 27, gloss(red))
    with at((421, -57, 222), rot=(0, -0.14, 0)):
        tile(O, 186, 163, 10, lemon)
        for i, word in enumerate(["PICK UP", "AT 8"]):
            lettering(
                (0, -6, 21 - 44 * i), word, 140 - 22 * i, 31, choc, 5, slant=-0.15
            )
        twirl((0, 0, 62), 8, 40, iron, F, 10)
        twirl((0, -17, 62), 18, 16, gloss(teal), F, 18, 3)
