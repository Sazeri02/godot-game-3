"""Soft seating, coin-op amusements and hi-fi for the lounge."""

from craft14 import *


def rally_beanbag():
    edit(
        "Resculpted a tyre chair with directional tread blocks, two recessed sidewall stripes and a valve stem. Tufted the crimson velvet cushions around their buttons and stitched the seams into the cover."
    )
    lathe(
        O,
        [
            (355, 0),
            (447, 9),
            (480, 35),
            (495, 78),
            (495, 252),
            (483, 289),
            (451, 320),
            (408, 332),
            (372, 313),
            (348, 277),
            (339, 181),
            (344, 67),
        ],
        rubber,
        56,
    )
    for r, z, c, t in [
        (434, 10, tire, 7),
        (455, 307, ivory, 9),
        (436, 323, ivory, 4),
        (481, 66, ink, 9),
        (481, 273, ink, 9),
    ]:
        ring((0, 0, z), r, t, c, n=56)
    for j in range(32):
        with at(rot=(0, 0, T * j / 32)):
            for s in sides:
                with at((0, -492, 163)):
                    poly(
                        [(-35, 114 * s), (13, 114 * s), (55, 8 * s), (4, 8 * s)],
                        3,
                        31,
                        tire,
                        F,
                    )
                    beam((-12, -19, 94 * s), (12, -19, 43 * s), 5, ink)
    with at(rot=(0, 0, 0.94)):
        stick((0, -403, 299), (0, -428, 344), 11, brass)
        twirl((0, -428, 345), 12, 22, iron, (0, -0.45, 1), 12)
    # Wrap the back pad with a smooth depression around each tuft. Front half
    # and rear half share a continuous black cherry piping seam.
    with at((0, 147, 481), rot=(-0.32, 0, -0.09)):

        def offset(x, z):
            return sum(
                29 * exp(-((x - a) ** 2 + (z - 67 + 0.00068 * a * a) ** 2) / 1740)
                for a in row(5, 114)
            )

        def surface_point(a, b):
            x = 406 * signedpow(cos(a) * sin(b), 0.72)
            y = 184 * signedpow(sin(a) * sin(b), 0.81)
            z = -289 * signedpow(cos(b), 0.74)
            y += offset(x, z) if y < 0 else 0
            return x, y, z

        skin(
            [
                [surface_point(a * T / 48, b * P / 32) for a in range(48)]
                for b in range(1, 32)
            ],
            "Fbb343e",
        )
        tube(
            [
                surface_point(a, b * P / 32)
                for a, interval in [(0, range(1, 32)), (P, range(31, 0, -1))]
                for b in interval
            ],
            7,
            "F77253c",
            n=6,
            loop=True,
        )
        for x in row(5, 114):
            z = 67 - 0.00068 * x * x
            b = acos(-signedpow(z / 289, 1 / 0.74))
            a = -acos(signedpow(x / 406, 1 / 0.72) / sin(b))
            q = surface_point(a, b)
            ell(q, (21, 18, 21), "F762739")
            curl([q, (x, -126, z - 65), (x, -115, z - 125)], 4, "F8e2830", 7, 5)
        with at((0, 177, 17), rot=(0, 0, P)):
            tile(O, 137, 62, 15, "F441e31", 7)
            lettering((0, -9, 0), "24", 72, 42, cream, 8, slant=0.105)

    def seat(a, r, z, k):
        x = r * cos(a)
        y = 0.95 * r * sin(a) - 59
        if z > 374:
            z -= sum(
                29 * exp(-((x - u) ** 2 + (y + 148) ** 2) / 2600) for u in row(5, 96)
            )
            z += sin(a * 9) * 4
        return x, y, z

    turned(
        O,
        [(261, 183), (328, 211), (358, 270), (362, 321), (352, 346), (316, 368)]
        + [(r, 412 - 41 * (r / 317) ** 2) for r in range(303, 0, -24)],
        "Fdf4843",
        56,
        warp=seat,
    )
    tube(
        [(362 * cos(a * T / 44), 344 * sin(a * T / 44) - 59, 319) for a in range(44)],
        6.5,
        "F8b3037",
        6,
        loop=True,
    )
    for x in row(5, 96):
        z = 398 - 41 * (hypot(x, -89) / 317) ** 2
        ell((x, -148, z), (19, 19, 12), "Fc23237")
        curl(
            [(x, -148, z), (x * 1.2, -182, 395), (x * 1.21, -238, 347)],
            4,
            "Fd13835",
            6,
            5,
        )


def race_rocker():
    edit(
        "Matched a channel-stitched blue bucket seat to bent walnut runners. Added crossed steel stays, padded armrests and a five-point headrest patch. The runners share a true circular contact arc."
    )
    # The radius doubles as an exact rolling contact for the inspector.
    radius = 1350
    note(rock_radius=radius * 0.001)
    for s in sides:
        with at((s * 261, 0, 0), SIDE):
            path = [
                (radius * sin(a / 64), radius * (1 - cos(a / 64)))
                for a in range(-26, 27)
            ]
            poly(path + [(x, z + 58) for x, z in reversed(path)], 0, 63, board(wood))
            for j in sides:
                tube(
                    [(x, z + 23, j * 31.5) for x, z in path[::3]], 3.8, board(bark), n=6
                )
                twirl((j * 529, 138, 0), 29, 63, board(wood), Z, n=12)
        for j in sides:
            y = 273 * j
            stick((s * 261, y, 61), (s * 211, y * 0.75, 338), 24, chrome)
            twirl((s * 261, y, 58), 23, 74, gun, X, 14)
            rivet((s * 300, y, 58), 11, (s, 0, 0), pewter)
            box((0, y, 57), (484, 39, 52), board(bark), 7)
        beam((s * 243, -215, 78), (-s * 207, 185, 286), 24, iron, 4)
    puck((0, -39, 322), 579, 639, 133, "F27456a", 96, 38, n=6)
    press(
        O,
        [
            (369, 440, 502, 79, -106),
            (410, 468, 511, 93, -111),
            (445, 379, 483, 65, -101),
            (458, 292, 442, 67, -83),
        ],
        "F539acd",
    )
    for j in sides:
        with at((208 * j, -74, 430), rot=(-0.04, 0.13 * j, 0)):
            puck(O, 118, 511, 129, "F316598", 57, 39, 6)
            gasket((0, 0, 19), 116, 508, 56, 4.4, ice, Z)
    with at((0, 171, 363), rot=(-0.188, 0, 0)):
        tile((0, 0, 336), 524, 710, 176, "F305377", 89, 48, 6)
        tile((0, -82, 318), 333, 510, 81, "F325f98", 62, 23)
        for z in row(7, 56):
            tile((0, -124, 326 + z), 294, 56, 68, "F68a9d7", 22, 16)
        for s in sides:
            with at((196 * s, -96, 332), rot=(0, 0, s * 0.13)):
                tile(O, 122, 581, 145, "F274571", 53, 34)
                gasket((0, -69, 0), 74, 533, 34, 4.6, ivory, F)
                tile((-39 * s, -78, 177), 33, 152, 23, steel, 9, 3)
                tile((-39 * s, -90, 177), 14, 129, 9, ink, 6)
                stick((0, 0, 275), (0, 0, 349), 15, pewter)
        tile((0, -44, 728), 425, 205, 218, "F204477", 70, 48, 7)
        gasket((0, -145, 728), 368, 145, 59, 4.1, ice, F)
        star((0, -154, 728), 69, vanilla, 9)
        tile((0, 92, 324), 233, 310, 19, gloss(navy), 33)
        grill((0, 102, 354), 162, 161, 7)
        pins((0, 101, 324), 174, 243, 7, pewter)
        with at((0, 105, 245), rot=(0, 0, P)):
            lettering(O, "RALLY", 157, 33, ivory, 6, slant=0.127)
    for s in sides:
        for y in [-214, 99]:
            stick((s * 247, y, 325), (s * 289, y, 556), 17, chrome)
            twirl((s * 283, y, 526), 23, 37, iron, Z)
        puck((s * 292, -51, 590), 111, 441, 117, "F285988", 52, 35, 5)
        gasket((s * 292, -51, 591), 109, 439, 52, 5, ice, Z)


def backplate(y, z, w, h, c=iron):
    """Service door, switch socket and cooling slots on coin-op cabinets."""
    with at((0, y, z), rot=(0, 0, P)):
        tile(O, w, h, 24, c, 24, 6)
        pins((0, -12, 0), w - 71, h - 62, 8, pewter)
        grill((0, -13, h * 0.18), w * 0.61, h * 0.27, 9)
        tile((0, -15, -h * 0.18), w * 0.44, h * 0.212, 14, gun, 12)
        tile((0, -25, -h * 0.18), w * 0.236, h * 0.104, 9, ink, 6)
        rivet((w * 0.33, -16, 0), 14, F, honey_gold)


def arcade_stars(p, span, rad, main=gold):
    with at(p):
        for j in [-1, 0, 1]:
            star(
                (span * 0.5 * j, 0, -abs(j) * rad * 0.13),
                rad * (1 - 0.25 * abs(j)),
                main,
                rad * 0.25,
            )


def parcel_jackpot():
    edit(
        "Restored the three-reel parcel machine in striped scarlet enamel. The drums carry illustrated parcels, letters, cherries, coins and hearts, behind a deep brass escutcheon. A return tray catches the coins below."
    )
    rubber_feet(603, 424, 59, 49)
    tile((0, 0, 562), 764, 1059, 535, gloss(red), 85, 42, 6)
    tile((0, -7, 845), 807, 456, 573, gloss(wine), 61, 28)
    backplate(265, 448, 556, 693, gloss("863344"))
    # An atlas of symbols occupies the upper strip. No fonts are required.
    art = Print(vanilla, 800, 416, aa=2)
    for i in range(6):
        x = 100 * (i + 0.5) / 6
        art.rect("efc37e", x, 83, 14.6, 32, 2.6)
        art.rect("fff3cd", x, 83, 13.5, 30, 2.5)
        if i == 0:
            art.rect(wood, x, 82, 10, 18, 1)
            art.rect(honey, x, 84, 10, 16, 0.5)
            art.rect(red, x, 83, 2.6, 18)
            art.rect(red, x, 85, 10, 3.5)
            for s in sides:
                art.line(
                    cherry, 0.9, (x, 92), (x + s * 2, 96), (x + s * 4, 94), (x, 92)
                )
        if i == 1:
            art.rect(petrolblue, x, 82, 12, 15, 1.3)
            art.line(vanilla, 1.1, (x - 5, 87), (x, 81), (x + 5, 87))
            art.disk(coral, x, 81, 1.5, 3)
        if i == 2:
            for s in sides:
                art.line(pine, 0.82, (x, 94), (x + 1, 90), (x + s * 2.7, 80))
                art.disk(cherry, x + s * 2.7, 80, 3, 5.6)
                art.disk(blush, x + s * 2.7 - 1.2, 82, 1.1, 1.6)
        if i == 3:
            art.disk(orange, x, 82, 5.8, 11.6)
            art.disk(gold, x, 83, 5, 10)
            pinball_star(art, x, 83, 4.3, 8.5, vanilla)
        if i == 4:
            art.disk(red, x - 2.3, 86, 3.3, 6.5)
            art.disk(red, x + 2.3, 86, 3.3, 6.5)
            art.fill(red, [(x - 5.6, 86), (x + 5.6, 86), (x, 71)])
        if i == 5:
            art.text(pine, "7", x, 83, 10, 22, slant=0.19)
    art.rect("106875", 50, 32, 100, 64)
    art.text(vanilla, "PARCEL", 50, 44, 72, 15, arch=2)
    art.text(lemon, "JACKPOT", 50, 19, 84, 18)
    tile((0, -305, 851), 739, 353, 67, honey_gold, 49, 14)
    tile((0, -337, 851), 687, 301, 25, ink, 31, 6)
    for i, x in enumerate(row(3, 218)):
        p = (x, -278, 851)
        # Six tangent planes around a cylinder, one aligned to the pay line.
        name = "Drum" + str(i)
        with part(name, p):
            twirl(p, 149, 185, gloss(cream), X, n=6)
            for j in range(6):
                with at(p, rot=(T * j / 6, 0, 0)):
                    icon = (j + 2 * i) % 6
                    plate(
                        (0, -133, 0),
                        177,
                        149,
                        11,
                        7,
                        cream,
                        region=(icon * 100 / 6 + 0.14, 66, 16.4, 34),
                        bevel=1,
                    )
        motion(name, "x")
        gasket((x, -375, 851), 202, 258, 21, 10, pewter)
        for j in sides:
            tile((x, -360, 851 + 135 * j), 206, 24, 82, light_gold, 11)
    for x in row(4, 218):
        tile((x, -356, 851), 22, 274, 98, honey_gold, 8)
    puck((0, -313, 548), 773, 291, 96, gloss(gold), 46, 16)
    for x in row(3, 174):
        knob((x, -376, 605), 46, 42, gloss(red if x else teal), Z)
    tile((0, -278, 266), 515, 192, 67, iron, 17)
    tile((0, -308, 261), 459, 132, 23, ink, 13)
    puck((0, -344, 153), 589, 193, 47, pewter, 27, 8)
    gasket((0, -338, 177), 566, 157, 18, 12, chrome, Z)
    for j in range(6):
        x = -118 + 8 * j
        twirl((x, -379, 181 + 11 * j), 54, 12, honey_gold, Z, 20, 2)
        ring((x, -379, 186 + 11 * j), 45, 3, light_gold)
    twirl((401, -77, 615), 103, 124, ink, X, 24, 11)
    with part("Lever", (470, -77, 615)):
        twirl((462, -77, 615), 59, 53, pewter, X, 20, 5)
        stick((475, -77, 615), (488, -183, 1062), 23, chrome)
        twirl((488, -179, 1014), 31, 49, iron, Z)
        ell((488, -183, 1062), 72, gloss(red), n=20, m=12)
    motion("Lever", "x", [0, 68])
    tile((0, -98, 1201), 645, 319, 139, honey_gold, 118, 18)
    plate((0, -172, 1201), 555, 253, 34, 93, brass, region=(0, 0, 100, 64), bevel=7)
    for j in range(11):
        x = (j - 5) * 48
        z = 1338 - max(0, abs(x) - 176) ** 2 * 0.01
        ell((x, -171, z), 15, lamp)
    # Delivery van hood ornament
    with at((0, -119, 1386)):
        tile((-31, 0, 0), 142, 85, 64, ivory, 11, 4)
        tile((64, 0, -12), 58, 56, 64, cream, 10)
        tile((60, -33, -5), 34, 21, 8, teal)
        kiss((-27, -34, 0), 25, gloss(red))
        for s in sides:
            twirl((s * 53, -33, -38), 17, 25, iron, F, 14)


def record(p, r, c=cherry, axis=F):
    with at(p, rot=axes(axis), scale=r):
        twirl(O, 1, 0.049, gloss("191725"), Z, 48, 0.01)
        for k in range(6):
            ring((0, 0, 0.027), 0.43 + 0.088 * k, 0.0061, "H424050", n=40, k=5)
        twirl((0, 0, 0.028), 0.345, 0.014, gloss(c), Z, 30)
        ring((0, 0, 0.038), 0.299, 0.0075, vanilla, n=28, k=5)
        star((0, 0.163, 0.038), 0.113, cream, 0.013, axis=Z)
        rivet((0, 0, 0.044), 0.065, Z, pewter)


def moon_diner_jukebox():
    edit(
        "Veneered a round-top Moon Diner jukebox in warm walnut. Bent the three lit arches to follow a spinning record, built a star grille in front of the speaker and lettered the selector cards."
    )
    rubber_feet(865, 444, 43, 52)
    puck((0, 0, 87), 1197, 706, 124, gloss(pine), 61, 21)
    gasket((0, 0, 92), 1193, 702, 61, 11, light_gold, Z)
    tile((0, 0, 538), 1124, 899, 591, board(wood), 68, 29, 6)
    twirl((0, 0, 961), 562, 582, board(wood), F, 50, 26)
    backplate(293, 553, 792, 713, board(bark))
    with at((0, 302, 1153), rot=(0, 0, P)):
        tile(O, 521, 160, 39, board(bark), 18, 5)
        grill((0, -21, 0), 392, 136, 7)
    twirl((0, -297, 960), 515, 43, gloss("182e4d"), F, 44, 8)
    for r, c in [(528, "f4af30"), (443, "Lffcc72"), (360, "c82b42")]:
        arc((0, -342, 960), r, 39, c, 0, P, F, 30, 12)
        for s in sides:
            twirl((s * r, -342, 554), 39, 814, c, Z, n=16)
    for s in sides:
        for z in [214, 653, 966]:
            tile((s * 447, -347, z), 249, 38, 104, pewter, 16, 6)
            for h in sides:
                rivet((s * 447 + h * 84, -401, z), 7, c=bronze)
    with part("Record", (0, -333, 968)):
        record((0, -330, 968), 307, red)
    motion("Record", "z")
    # Sound grille and two-way diamond lattice.
    tile((0, -330, 423), 618, 529, 134, gloss(pine), 39, 14)
    tile((0, -392, 423), 539, 465, 29, ink, 36, 9)
    twirl((0, -405, 420), 215, 19, tire, F, 40, 6)
    ring((0, -416, 420), 195, 14, iron, F, n=36)
    twirl((0, -417, 420), 84, 23, ink, F, 24)
    for s in sides:
        for j in range(-4, 5):
            u = j * 97
            a = max(-238, -207 - u)
            b = min(238, 207 - u)
            stick((s * a, -426, 423 + a + u), (s * b, -426, 423 + b + u), 8, honey_gold)
    star((0, -447, 426), 164, light_gold, 34)
    star((0, -465, 426), 123, gloss(gold), 18)
    tile((0, -378, 777), 924, 236, 179, gloss(teal), 74, 21)
    gasket((0, -460, 777), 878, 194, 61, 9, pewter)
    art = Print("1b3950", 720, 152, aa=2)
    art.text(vanilla, "MOON DINER", 50, 79, 66, 34, slant=0.16)
    for j in range(10):
        x = 9.5 + j * 9
        art.rect("f0cf93", x, 25, 8.5, 43, 1.4)
        art.text(ink, "AB"[j // 5] + str(j % 5 + 1), x, 25, 5.8, 26)
    for j in [7, 13, 87, 93]:
        pinball_star(art, j, 77, 2.9, 14, lemon)
    plate((0, -470, 816), 735, 113, 23, 19, honey_gold, bevel=4)
    for i, x in enumerate(row(10, 66)):
        tile((x, -477, 730), 55, 53, 58, gloss(red if i % 3 == 0 else ivory), 8, 6)
    for s in sides:
        rivet((s * 407, -467, 791), 16, F, bright)


def soda_bottle(p, r, h, c, flavour, rot=0):
    with at(p, rot=(0, 0, rot), scale=(r, r, h)):
        profile = [
            (0.65, 0),
            (0.88, 0.011),
            (1, 0.055),
            (1, 0.46),
            (0.978, 0.59),
            (0.88, 0.641),
            (0.54, 0.732),
            (0.4, 0.806),
            (0.44, 0.95),
            (0.36, 0.965),
        ]
        turned(
            O,
            profile,
            gloss(c),
            14,
            shade=lambda a, r, z, i: mix(c, vanilla, 0.175 * clamp01(sin(3 * a - 0.4))),
        )
        lathe(
            O,
            [(0.4, 0.92), (0.51, 0.94), (0.51, 0.986), (0.44, 1)],
            pewter,
            14,
            flat=True,
        )
        twirl((0, 0, 0.336), 1.016, 0.339, ivory, Z, 16)
        for z in [0.205, 0.45]:
            twirl((0, 0, z), 1.027, 0.03, c, Z, 16)
        ell((0, -1, 0.332), (0.432, 0.11, 0.075), flavour)
        ell((0.173, -1, 0.408), (0.237, 0.073, 0.024), pine)


def orchard_soda():
    edit(
        "Rounded an enamel drinks cabinet around a lit orange grove panel. Stocked the chilled window with three fruit sodas in capped bottles. Finished the machine with guards, a coin front and a self-closing collection door."
    )
    rubber_feet(760, 641, 69, 59)
    puck((0, 0, 146), 970, 822, 169, gun, 97, 29)
    puck((0, 0, 924), 985, 849, 1723, gloss(mint), 131, 67, n=8)
    tile((0, -425, 918), 901, 1563, 79, gloss(ivory), 71, 12, 6)
    gasket((0, -465, 918), 846, 1501, 59, 10, honey_gold)
    art = Print("166258", 686, 245, aa=2)
    art.text(ivory, "ORCHARD", 50, 72, 81, 32, slant=0.12)
    art.text("ffe270", "SODA", 50, 31, 32, 26, track=2.4)
    for j in [14, 24, 76, 86]:
        art.disk("ef7524", j, 30, 4.81, 13)
        art.disk("ffa337", j + 0.45, 31, 4.1, 11)
        art.line(white, 0.72, (j - 1, 38), (j - 2.6, 34))
        art.fill("9bca4b", [(j, 43), (j + 2.4, 50), (j + 4.6, 46)])
    plate((0, -478, 1486), 755, 271, 36, 44, teal, bevel=7)
    tile((-94, -465, 903), 555, 797, 118, gloss("135259"), 28, 8)
    tile((-94, -523, 903), 530, 751, 18, ink, 19)
    for k in range(3):
        z = 556 + k * 242
        puck((-94, -559, z), 544, 141, 33, chrome, 15, 4)
        for i, x in enumerate(row(5, 102)):
            t = (i + k * 2) % 3
            soda_bottle(
                (x - 96, -568, z + 19),
                41,
                209,
                ["e06a2c", "51ab9a", "cf5060"][t],
                [orange, lime, rose][t],
                rng().uniform(-0.4, 0.4),
            )
        tile((-94, -627, z + 74), 550, 19, 23, steel, 6)
    tile((-94, -629, 904), 547, 747, 11, "T8ddcf1", 15)
    gasket((-94, -628, 902), 559, 770, 22, 14, gloss(teal))
    for s in sides:
        box((-95 + s * 275, -570, 904), (25, 121, 794), gloss(teal))
    cash_slot((293, -480, 1148), 144, 197, 44)
    for i, c in enumerate([red, orange, green]):
        knob((294, -483, 925 - i * 115), 44, 32, gloss(c))
    lettering((297, -471, 589), "5", 63, 92, teal, 14)
    tile((0, -479, 327), 673, 201, 76, iron, 38, 18)
    tile((0, -516, 327), 587, 137, 19, ink, 21, 6)
    with part("Door", (0, -528, 384)):
        tile((0, -527, 332), 574, 109, 14, pewter, 19, 4)
        lettering((0, -537, 328), "PUSH", 191, 47, ink, 9)
    motion("Door", "x", [0, 39])
    puck((0, -530, 233), 636, 123, 34, chrome, 16, 5)
    for s in sides:
        with at((490 * s, 0, 0), rot=(0, 0, s * P / 2)):
            tile((0, 0, 331), 414, 177, 21, gloss(teal), 16)
            grill((0, -11, 331), 362, 141, 6)
            twirl((0, 0, 1134), 204, 19, gloss(ivory), F, 40)
            ring((0, -11, 1134), 176, 7, gloss(tone(mint, 0.84)), F, 40)
            twirl((0, -17, 1117), 117, 21, gloss(orange), F, 29)
            ell((46, -33, 1234), (74, 12, 29), gloss(green), (0, -0.48, 0))
            crescent((-39, -29, 1176), 26, white, 8, True)
    backplate(426, 636, 616, 843, gloss("4f8984"))
    for z in (1251, 1333):
        tile((0, 427, z), 469, 31, 35, iron, 12)


def arcade_side(profile, x, depth, c, trim):
    with at((x, 0, 0), SIDE):
        poly(profile, 0, depth, c)
        tube([(y, z, 0) for y, z in profile], depth * 0.59, trim, n=9, loop=True)


def pixel_pass():
    edit(
        "Rebuilt the purple upright around an angled CRT, a ball-top stick, real buttons and a coin return. Hand-pixelled a mountain courier chasing stars above the skyline. Carried the lightning badge onto both cheeks."
    )
    rubber_feet(700, 656, 75, 42)
    shape = round_loop(
        [
            (-448, 39),
            (-321, 793),
            (-552, 873),
            (-532, 1059),
            (-347, 1097),
            (-201, 1406),
            (-339, 1541),
            (-312, 1790),
            (437, 1849),
            (456, 38),
        ],
        81,
        5,
    )
    for s in sides:
        arcade_side(shape, s * 403, 59, gloss("62457d"), gloss(lilac))
    tile((0, 102, 765), 798, 1427, 667, gloss("352741"), 26, 12)
    tile((0, 38, 1599), 807, 419, 741, gloss(indigo), 16)
    with at((0, -373, 435), rot=(-0.158, 0, 0)):
        tile(O, 787, 797, 83, gloss("382353"), 12)
        tile((0, -44, -267), 735, 195, 26, iron, 16)
        cash_slot((0, -42, 86), 293, 354, 64)
    for s in sides:
        with at((s * 427, 0, 807), rot=(0, 0, s * P / 2)):
            twirl(O, 226, 21, gloss(navy), F, 35, 5)
            ring((0, -11, 0), 208, 11, gloss(rose), F, n=36)
            poly(
                [
                    (-25, 171),
                    (106, 171),
                    (17, 35),
                    (111, 35),
                    (-63, -164),
                    (-24, -34),
                    (-106, -34),
                ],
                16,
                25,
                gloss(lemon),
                F,
            )
            for x in row(3, 368):
                if x:
                    star((x * 0.71, -4, 0), 29, ivory, 16)
            for i in range(2):
                tile((201 + i * 56, 0, -416), 28, 306, 21, iron, 8)
    art = Print("29244e", 520, 624, aa=2)
    art.rect("163c69", 50, 88, 100, 24)
    art.text("ffc955", "PIXEL PASS", 50, 89, 88, 11, slant=0.11)
    for x in row(5, 10):
        pinball_star(art, x + 50, 80, 2.3, 1.7, vanilla)
    # Draw the pixel illustration on a coarse grid. Nearest-integer edges
    # keep the silhouette sharp at Godot's mip distances.
    for i in range(35):
        x = 1.5 + i * 2.8
        art.rect("49497b", x, 7, 2.84, 8 + i % 4 * 3)
        art.rect("99628e", x, 2, 2.84, 6 + i % 5 * 3)
        art.rect("fcb354", x, 2 + i % 6, 1, 1)
    for x in [19, 28, 38, 81]:
        pinball_star(art, x, rng().uniform(18, 61), 4.5, 3.2, "fff392")
    for j in range(60):
        art.rect(ice, rng().uniform(3, 97), rng().uniform(7, 67), 0.41, 0.38)
    art.text(white, "P1 003400", 25, 69, 42, 3.7)
    art.text(lemon, "X3", 90, 69, 10, 3.7)
    sprite = [
        ".....W.....",
        "....WWW....",
        "....RWR....",
        "...RRWRR...",
        "...RWWWR...",
        "...RWBRW...",
        "..RRBBBRR..",
        "..RRWWWRR..",
        ".WRWWWWWRW.",
        ".RWWWWWWWR.",
        "RRW.WWW.WRR",
        "R...YYY...R",
        "...YYOYY...",
        "....YOY....",
        ".....O.....",
    ]
    for i, line in enumerate(sprite):
        for j, ch in enumerate(line):
            if ch != ".":
                art.rect(
                    {"W": white, "Y": lemon, "O": orange, "R": red, "B": sky}[ch],
                    50 + (j - 5) * 2.35,
                    56 - i * 2.43,
                    2.4,
                    2.49,
                )
    with at((0, -269, 1304), rot=(-0.29, 0, 0)):
        tile(O, 767, 546, 139, ebony, 26, 18)
        tile((0, -54, 0), 644, 445, 79, iron, 51, 17)
        plate((0, -91, 0), 599, 395, 33, 41, ebony, region=(0, 0, 100, 74), bevel=7)
        tile((0, -108, 0), 613, 414, 11, "Tbddeef", 46)
    tile((0, -324, 1668), 823, 226, 147, gloss(teal), 31, 7)
    plate(
        (0, -396, 1668), 778, 187, 24, 17, honey_gold, region=(0, 77, 100, 23), bevel=4
    )
    puck((0, -362, 976), 806, 371, 182, gloss(rose), 34, 12)
    tile((0, -541, 957), 691, 79, 46, gloss("892c54"), 21, 9)
    lettering((0, -566, 957), "START", 159, 37, vanilla, 12)
    twirl((-212, -422, 1066), 63, 20, iron, Z, 22, 6)
    with part("Stick", (-212, -422, 1071)):
        stick((-212, -422, 1068), (-212, -422, 1196), 14, chrome)
        ell((-212, -422, 1196), 48, gloss(red), n=20, m=12)
    motion("Stick", "z", [-19, 19])
    for i, c in enumerate([red, gold, aqua]):
        knob((69 + 89 * i, -474 + 12 * i, 1079), 34, 29, gloss(c), Z)
    backplate(433, 643, 530, 733, gloss("473969"))
    tile((0, 451, 1512), 581, 251, 55, iron, 12)
    grill((0, 479, 1512), 488, 211, 8)


def alley_toss():
    edit(
        "Built a maple alley with an inclined target bank, genuine scoring holes, numbered collars and a star header. Four blue balls sit in a routed return trough under the front red rail."
    )
    for s in sides:
        for j in sides:
            stick((319 * s, 816 * j, 23), (286 * s, 797 * j, 573), 49, board(bark), 42)
            twirl((s * 319, 816 * j, 24), 49, 48, rubber, Z, 16, 5)
        beam((s * 288, -826, 408), (s * 288, 861, 408), 66, board(wood), 9)
    puck((0, 0, 585), 843, 2310, 187, gloss("c73f3c"), 26, 11)
    for j in range(7):
        puck(
            ((j - 3) * 106, 0, 678),
            105.5,
            2217,
            36,
            board(sand if j % 2 else honey),
            4,
            2,
        )
    for s in sides:
        box((s * 394, 0, 705), (54, 2302, 197), board(cream), 14)
        box((s * 363, 0, 723), (9, 2011, 17), gloss(teal), 3)
        for j in range(7):
            rivet((s * 394, -934 + j * 318, 804), 9, Z, bronze)
    tile((0, 1062, 1058), 833, 998, 168, gloss(red), 37, 16)
    twirl((0, 1054, 1492), 245, 151, gloss(red), F, 28, 16)
    backplate(1144, 1023, 603, 582, gloss("a0353d"))
    twirl((0, 964, 1492), 201, 36, honey_gold, F, 28, 5)
    twirl((0, 942, 1492), 182, 23, gloss("262e46"), F, 28, 4)
    star((0, 917, 1567), 90, gloss(lemon), 29)
    tile((0, 929, 1427), 463, 123, 22, gloss("292941"), 22)
    lettering((0, 909, 1427), "01500", 352, 73, "Yffcb5a", 25)
    for s in sides:
        for j in range(5):
            knob((s * 352, 976, 947 + j * 117), 29, 32, lamp)
    with at((0, 681, 1017), rot=(0.92, 0, 0)):
        rings = [
            (-211, 253, 62, "90"),
            (211, 253, 62, "90"),
            (0, 169, 73, "50"),
            (0, 23, 66, "30"),
            (0, -139, 73, "10"),
        ]
        with at(rot=axes(Z)):
            cutout(
                round_rect(0, 0, 720, 784, 87),
                [oval(x, y, r - 6, n=24) for x, y, r, _ in rings],
                63,
                gloss(pine),
            )
        for x, y, r, num in rings:
            lathe(
                (x, y, 0),
                [(r - 8, 27), (r + 6, 27), (r + 6, 83), (r - 5, 86)],
                vanilla,
                24,
                closed=True,
            )
            twirl((x, y, -37), r, 17, ink, Z, 24)
            ring((x, y, 84), r, 6, gloss(gold), n=24)
            with at((x, y, -26), rot=(-P / 2, 0, 0)):
                lettering(O, num, r * 0.94, r * 0.48, ivory, 6)
        arc((0, 22, 55), 293, 22, gloss(cream), P, T, Z, 24)
        for s in sides:
            beam((293 * s, 28, 57), (293 * s, 146, 57), 42, cream)
            beam((296 * s, 43, 54), (295 * s, 41, 0), 42, wood)
    strip([(0, -747, 696), (0, -1091, 704), (0, -1099, 798)], 718, 24, board(wood))
    for x in row(4, 122):
        ell((x, -1027, 766), 51, gloss(blue), n=19, m=11)
    # Launch markers and a raised cork lip where the deck meets the bank.
    for j, x in enumerate(row(3, 141)):
        z = 13 if j == 1 else 9
        with at((x, 64 + z * 29, 697)):
            poly([(-45, -67), (0, 29), (45, -67), (0, -34)], 0, 4, gloss(cherry))
    tile((0, -1152, 617), 584, 131, 44, gloss(teal), 16)
    lettering((0, -1175, 617), "ALLEY TOSS", 481, 67, cream, 16, slant=0.124)


def vinyl_console():
    edit(
        "Built a mid-century record cabinet with splayed feet, woven twin speakers and a counterbalanced brass arm. The grooved disc and star-lined lid pivot independently above the lacquered control deck."
    )
    for s in sides:
        for j in sides:
            q = (445 * s, 238 * j, 10)
            stick(q, (397 * s, 207 * j, 291), 31, board(bark), 46, n=12)
            twirl(q, 32, 20, honey_gold, Z, 12)
    puck((0, 0, 443), 1084, 668, 361, board(wood), 40, 24)
    puck((0, 0, 615), 1077, 670, 43, board(bark), 29, 9)
    gasket((0, 0, 281), 1069, 654, 32, 7, honey_gold, Z)
    for s in sides:
        x = s * 259
        tile((x, -332, 438), 486, 271, 53, board(sand), 26, 12)
        tile((x, -359, 437), 451, 235, 17, "F654235", 19)
        for j in range(7):
            tile((x + (j - 3) * 59, -370, 437), 28, 247, 22, board(wood), 12)
        for j in sides:
            rivet((x + j * 212, -371, 435), 7)
    backplate(332, 439, 579, 222, board(bark))
    twirl((-117, -5, 637), 254, 27, iron, Z, 40, 5)
    with part("Deck", (-117, -5, 662)):
        twirl((-117, -5, 659), 279, 25, pewter, Z, 40, 5)
        record((-117, -5, 677), 267, red, Z)
    motion("Deck", "y")
    twirl((271, 177, 652), 61, 41, bronze, Z, 22, 4)
    with part("Arm", (271, 177, 721)):
        twirl((271, 177, 702), 47, 103, chrome, Z, 20, 3)
        twirl((271, 177, 757), 41, 23, honey_gold, Z, 20, 6)
        tube([(271, 224, 734), (271, -91, 734), (92, -150, 730)], 14, light_gold, n=10)
        with at((95, -150, 720), rot=(0, 0, 0.33)):
            puck(O, 76, 48, 41, ivory, 11)
            puck((0, 0, -19), 33, 29, 16, iron, 6)
        twirl((271, 225, 731), 34, 46, gun, Y, 22, 3)
    motion("Arm", "y", [-8, 44])
    with part("Cover", (0, 303, 635)):
        with at((0, 303, 635), rot=(-0.129, 0, 0)):
            tile((0, 0, 324), 1096, 656, 53, board(oak), 27, 12)
            tile((0, -21, 331), 989, 558, 29, gloss(mint), 14)
            gasket((0, -35, 331), 942, 511, 14, 6, honey_gold)
            twirl((0, -38, 354), 194, 21, gloss(navy), F, 32, 4)
            ring((0, -49, 354), 179, 5, light_gold, F, n=40)
            star((0, -52, 379), 125, vanilla, 17)
            lettering((0, -54, 241), "HIGH FIDELITY", 220, 21, vanilla, 9)
            for s in sides:
                for i in range(3):
                    tile(
                        (s * 299, -38, 349 + i * 36),
                        185 - i * 28,
                        11,
                        12,
                        gloss(ivory),
                        4,
                    )
                rivet((s * 471, 26, 568), 9, Y, honey_gold)
    motion("Cover", "x", [-25, 25])
    for s in sides:
        twirl((s * 414, 303, 637), 33, 134, brass, X, 20, 5)
    for i in range(2):
        x = 378 + i * 71
        puck((x, 11, 637), 26, 242, 13, iron, 9)
        puck((x, 41 - 58 * i, 648), 47, 34, 26, pewter, 7)
    twirl((424, -212, 646), 49, 23, pewter, Z, 24)
    twirl((424, -212, 678), 42, 55, iron, Z, 24, 6)
    box((424, -239, 706), (7, 27, 5), ivory)


def cloud_projector():
    edit(
        "Pierced both take-up reels and exposed the film path, sprockets and gate. Added knurled focusing rings, a blue condenser, carry handle and a service hatch behind the mint casing. Beam exits along local X."
    )
    darkwood(669, 418, 84, wood)
    lettering((0, -204, 46), "CLOUD", 214, 19, choc, 3)
    tile((-31, 0, 258), 523, 363, 335, gloss(mint), 39, 19)
    tile((-31, -168, 258), 438, 301, 41, gloss("74bb93"), 34, 13)
    pins((-31, -189, 258), 394, 251, 7, gun)
    grill((-138, -191, 234), 143, 169, 8, pine)
    twirl((69, -199, 264), 69, 54, gloss(ivory), F, 26, 8)
    twirl((69, -233, 264), 29, 38, gun, F, 18, 4)
    rivet((69, -248, 264), 14, c=pewter)
    backplate(167, 239, 373, 218, gloss(pine))
    for y in row(3, 74):
        tile((-292, y, 256), 33, 131, 27, iron, 7)
    # The lens barrel points along X. Its outer glass is the projection origin.
    twirl((275, 0, 282), 116, 159, gun, X, 28, 9)
    twirl((404, 0, 282), 87, 191, pewter, X, 28, 9)
    for j, x in enumerate(row(4, 24)):
        ring((406 + x, 0, 282), 88, 5, iron, X, n=26)
    twirl((506, 0, 282), 109, 47, iron, X, 32, 8)
    twirl((531, 0, 282), 83, 14, "H2c7091", X, 32, 6)
    twirl((536, 0, 282), 54, 9, gloss(petrolblue), X, 28, 4)
    socket("Beam", (541, 0, 282))
    for s in sides:
        x = 235 * s
        beam((-30, 24, 381), (x, 96, 629), 59, iron, 11)
        twirl((x, 21, 629), 32, 199, gun, Y, 20)
        twirl((x, -63, 629), 53, 33, bronze, Y, 22, 5)
        name = "Spool" + ("0" if s < 0 else "1")
        with part(name, (x, 0, 629)):
            twirl((x, 0, 629), 178, 86, ebony, Y, 38)
            for j in sides:
                with at((x, 54 * j, 629), rot=axes(F)):
                    openings = [
                        oval(126 * sin(i * T / 6), 126 * cos(i * T / 6), 57, n=16)
                        for i in range(6)
                    ]
                    cutout(oval(0, 0, 213, n=40), openings, 21, pewter)
                    ring((0, 0, -j * 11), 198, 6, chrome, Z, n=36)
                    twirl(O, 67, 33, honey_gold, Z, 20)
            twirl((x, -88, 629), 33, 16, light_gold, F, 16)
            rivet((x, -99, 629), 14)
        motion(name, "z")
    strip([(-235, 0, 809), (235, 0, 809)], 54, 8, board(bark), Y)
    for j in sides:
        twirl((j * 79, -115, 434), 35, 143, iron, F, 16)
        twirl((j * 79, -192, 434), 26, 15, honey_gold, F, 16)
        strip(
            [
                (j * 235, -18, 454),
                (j * 184, -88, 425),
                (j * 79, -157, 462),
                (j * 38, -162, 425),
                (j * 38, -164, 354),
            ],
            26,
            5,
            bark,
            Y,
        )
    tile((0, -168, 372), 124, 78, 66, gun, 12, 4)
    for x in [-36, 36]:
        rivet((x, -203, 367), 9, F, honey_gold)
    tube(
        [(-172, 98, 429), (-172, 98, 474), (96, 98, 474), (96, 98, 426)], 12, iron, n=10
    )
    twirl((-41, 98, 474), 18, 206, board(bark), X, 16, 5)


def reef_table():
    edit(
        "Inset a salt-water aquarium into a teak coffee table with brass stanchions and a beveled glass top. Twin fancy goldfish pass a branching coral, planted gravel, a small ceramic arch and the rear filter head."
    )
    puck((0, 0, 56), 1228, 724, 112, board(wood), 69, 19, 6)
    gasket((0, 0, 65), 1226, 721, 65, 8, light_gold, Z)
    puck((0, 0, 117), 1153, 630, 53, sand, 29, 6)
    for s in sides:
        for j in sides:
            x = s * 558
            y = j * 289
            twirl((x, y, 257), 35, 327, honey_gold, Z, 16)
            for z in [129, 383]:
                twirl((x, y, z), 53, 43, bronze, Z, 16, 6)
        box((s * 578, 0, 249), (8, 647, 278), "T83d4e1", 3)
        box((0, s * 323, 249), (1153, 8, 278), "T9bddf4", 3)
    # A single waterline avoids doubling up multiple transparent skins.
    puck((0, 0, 358), 1142, 623, 11, "T53bbce", 17, 3)
    gasket((0, 0, 402), 1203, 694, 52, 34, gloss(teal), Z, k=10)
    puck((0, 0, 448), 1328, 781, 44, "T80cded", 53, 13, n=6)
    gasket((0, 0, 449), 1319, 773, 49, 8, "Gbdecfc", Z)
    for i in range(47):
        a = T * i / 47
        ell(
            (493 * cos(a), 238 * sin(a), 139 + 6 * sin(a * 7)),
            (48, 36, 29),
            rng().choice([cream, stone, slate, honey, "e6b27c", "e29b79"]),
            n=8,
        )
    for s in sides:
        with at((389 * s, 118, 147), rot=(0, 0, s * 0.53)):
            for j in range(4):
                x = 21 * j - 28
                path = bez(
                    [
                        (x * 0.2, 0, -17),
                        (x * 1.4, -9, 58),
                        (x * 0.4, -18, 91),
                        (x * 2, 0, 122 + 32 * cos(j * 4)),
                    ],
                    7,
                )
                tube(path, [15, 13, 11, 9, 8, 6, 5, 3], gloss(coral), n=7)
                for i in [2, 4]:
                    u, v, w = path[i]
                    stick(path[i], (u - 27, v, w + 22), 7, gloss("e95548"), 3, n=7)
        for y in [-155, 57]:
            for j in [-1, 1]:
                lobe(
                    (s * 471, y, 132),
                    (55, 118, 28),
                    leaf if j > 0 else green,
                    rot=(1.11, j * 0.43, j * 0.6),
                )
    arc((-27, 81, 136), 103, 22, clay, 0, P, F, 20)
    for i in range(7):
        a = i * P / 6
        with at((-27 + 103 * cos(a), 81, 136 + 103 * sin(a)), rot=(0, P * 0.5 - a, 0)):
            box((0, 0, 0), (47, 68, 43), "a66140", 3)
    tile((264, 301, 294), 151, 104, 41, iron, 13, 5)
    grill((264, 278, 294), 108, 73, 8, teal)
    for s in sides:
        key = "Comet" if s > 0 else "Tango"
        with part(key, (s * 216, -118, 241)):
            with at(
                (s * 216, -118, 241 + s * 12), rot=(0, 0.079 * s, 0 if s > 0 else P)
            ):
                comet(O, 1.92 if s > 0 else 1.65, "f36d26" if s > 0 else "ff9740")
        motion(key, "x", [-0.048, 0.048], "slide")
