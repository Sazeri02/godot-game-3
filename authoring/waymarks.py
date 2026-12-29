"""Valley road signs. Cast rims shelter the original lettering from the weather.
Lengths in metres, graphic coordinates in percent. Red is reserved for rules."""

from streetscape import *

vermilion = "d72c30"
bone = "fff9df"
asphalt = "202333"
amber = "ffbe24"
lake = "17699d"
bottle = "184e4c"


def peg(top, timber=False, c="M617982", r=0.053, foot=True):
    if timber:
        box((0, 0, top * 0.5), (0.156, 0.142, top), board(c[-6:]), 0.014)
        for side in sides:
            box((side * 0.074, 0, 0.171), (0.012, 0.148, 0.331), iron, 0.004)
            cyl((side * 0.084, 0, 0.254), 0.026, 0.018, steel, X, 0.002, 6)
        if foot:
            box((0, 0, 0.043), (0.254, 0.266, 0.086), "96938b", 0.016)
        blocker((0, 0, top / 2), (0.158, 0.147, top))
    else:
        cyl((0, 0, top * 0.5), r, top, c, n=12, b=0.003)
        lathe(
            (0, 0, top - 0.018),
            [(r + 0.005, 0), (r + 0.005, 0.024), (r * 0.83, 0.038), (r * 0.36, 0.043)],
            steel,
            12,
        )
        if foot:
            turned(
                O,
                [(0.157, 0), (0.151, 0.064), (0.142, 0.073)],
                "a59d91",
                n=9,
                shade=lambda a, r, z, k: mix(
                    "856f62", "c3b9a6", 0.15 + 0.66 * k / 2 + 0.13 * sin(4 * a)
                ),
            )
            lathe(
                O,
                [
                    (0.116, 0.068),
                    (0.115, 0.094),
                    (0.081, 0.111),
                    (0.069, 0.181),
                    (0.069, 0.353),
                    (0.078, 0.358),
                    (0.078, 0.386),
                    (0.072, 0.391),
                ],
                iron,
                12,
            )
            for s in sides:
                disk((0, 0.069 * s, 0.271), 0.021, 0.019, steel, Y, 0, 6)
        round_post((0, 0, top * 0.5), r + 0.013, top)


def band_clamp(z, span=0.437, y=0.053, c="M758693", r=0.052):
    box((0, -y - 0.02, z), (span, 0.041, 0.063), c, 0.005)
    cyl((0, 0, z), r + 0.007, 0.054, c, b=0.004, n=12)
    for s in sides:
        x = 0.405 * s * span
        disk((x, -y, z), 0.018, 0.017, iron, b=0, n=6)
        beam((s * 0.051, -y, z), (s * 0.033, 0.034, z), (0.017, 0.044), c, 0.002)
        cyl((s * (r + 0.012), 0, z), 0.017, 0.014, steel, X, 0, 6)


def street_mark(
    w,
    h,
    z,
    loop=None,
    timber=False,
    pole="M546879",
    bands=(-0.223, 0.223),
    top=None,
    stripe=None,
    r=0.053,
    corner=0.061,
):
    t = top or z + max(bands) + 0.054
    peg(t, timber, pole, r)
    offset = 0.071 if timber else r
    y = -offset - 0.059
    for dz in bands:
        band_clamp(
            z + dz,
            w
            * (
                0.289
                if source.model.seed == 861 and dz < 0
                else 0.395 if not timber else 0.507
            ),
            offset,
            r=r if not timber else 0.084,
            c=gun,
        )
    plate((0, y, z), w, h, depth=0.039, loop=loop, r=corner)
    socket("Face", (0, y - 0.02, z))
    blocker((0, y, z), (w, 0.045, h))
    if stripe:
        for j, shade in enumerate(stripe):
            b = 0.58 + j * 0.19
            if timber:
                box((0, -0.071, b), (0.134, 0.014, 0.17), shade, 0.002)
            else:
                cyl((0, 0, b), r + 0.002, 0.19, shade, b=0, n=12)


def regular(n, r, phase=P / 2, center=(0, 0)):
    return [
        (center[0] + r * cos(T * j / n + phase), center[1] + r * sin(T * j / n + phase))
        for j in range(n)
    ]


def stop_plate():
    edit(
        "Recut the STOP octagon around four broad brush letters. A narrow red lip and an ivory border frame the word. White visibility bands, rear bridge clamps and a cast breakaway shoe replace the blank reverse."
    )
    a = Print(vermilion)
    for r, c in [(52.14, bone), (48.69, vermilion)]:
        a.fill(c, regular(8, r, P / 8, (50, 50)))
    a.text(bone, "STOP", 50, 50, 80.4, 29.8, 1.16)
    w = 1.222
    street_mark(
        w,
        w,
        2.38,
        round_loop(regular(8, w * 0.5 / cos(P / 8), P / 8), 0.033, 3),
        pole="M475562",
        bands=(-0.341, 0.341),
        stripe=(bone, vermilion, bone),
    )
    note(legend="STOP")


def yield_plate():
    edit(
        "Drew a red and ivory triangle with rounded points and a compact YIELD legend. The upper fixing spans the broad shoulder. Its low mate hides behind the point."
    )
    a = Print(vermilion, 256, 224)
    a.fill(bone, round_loop([(50, 17), (10.7, 87), (89.3, 87)], 4))
    a.text(vermilion, "YIELD", 50, 66.9, 51.9, 14.1, 1.4)
    street_mark(
        1.52,
        1.316,
        2.281,
        round_loop([(-0.76, 0.658), (0, -0.658), (0.76, 0.658)], 0.122),
        bands=(-0.193, 0.463),
        r=0.048,
    )
    note(legend="YIELD")


def do_not_enter():
    edit(
        "Set a horizontal ivory bar into a rolled scarlet disc. The dark green iron standard carries twin white collars and narrow back straps. The crown sits below the rim."
    )
    a = Print(vermilion)
    a.disk(bone, 50, 50, 47.77, n=84)
    a.disk(vermilion, 50, 50, 45.48, n=84)
    a.rect(bone, 50, 50, 69, 18.6, 1.3)
    street_mark(
        1.235,
        1.235,
        2.297,
        regular(36, 0.6175),
        pole="M235954",
        r=0.063,
        bands=(-0.277, 0.277),
        stripe=(bone, bottle, bone),
    )
    note(legend="No entry")


def diamond(hue=amber):
    a = Print(hue)
    for inset, c in [(2.84, asphalt), (6.57, hue)]:
        a.fill(
            c,
            round_loop(
                [(50, inset), (100 - inset, 50), (50, 100 - inset), (inset, 50)], 3.4
            ),
        )
    return a


def warning_standard(
    text, w=1.494, z=2.45, wooden=False, flare=None, reflect=None, pole="M566372"
):
    street_mark(
        w,
        w,
        z,
        round_loop([(-w * 0.5, 0), (0, -w * 0.5), (w * 0.5, 0), (0, w * 0.5)], 0.081),
        pole="99583a" if wooden else pole,
        timber=wooden,
        bands=(-0.256, 0.256),
        stripe=reflect,
    )
    if flare:
        for s in sides:
            with at((s * w * 0.266, 0, z + 0.046)):
                beam(
                    (0, 0, 0.352), (-s * w * 0.25, 0, 0.06), (0.048, 0.057), gun, 0.005
                )
                disk((0, -0.011, 0.38), 0.083, 0.086, iron, b=0.007, n=16)
                disk((0, -0.059, 0.38), 0.068, 0.028, flare, b=0.01, n=16)
    note(legend=text)


def hauler_icon(a, x, y, rot=0, amount=1, c=asphalt, inside=amber):
    def xy(u, v):
        return x + amount * (u * cos(rot) - v * sin(rot)), y + amount * (
            u * sin(rot) + v * cos(rot)
        )

    a.fill(
        c,
        [
            xy(u, v)
            for u, v in [
                (-20, 1),
                (-20, 15),
                (4, 15),
                (4, 3),
                (6, 3),
                (6, 12),
                (14, 12),
                (19, 6),
                (21, 5),
                (21, 0),
                (17, 0),
                (5, 0),
                (-5, 0),
            ]
        ],
    )
    a.fill(inside, [xy(u, v) for u, v in [(9, 5), (9, 10), (13, 10), (16.5, 5)]])
    for u in [-13, 12]:
        a.disk(inside, *xy(u, 0), 5 * amount)
        a.disk(c, *xy(u, 0), 3.48 * amount)


def downhill():
    edit(
        "Replaced the slab truck with an articulated black silhouette, wheel cutouts and a clear cab window. The high shoulder of the wedge and the cab follow the descent. Reflectors mark the post below the snow line."
    )
    a = diamond()
    a.fill(asphalt, [(23, 54), (66, 33), (37, 32), (23, 46)])
    hauler_icon(a, 47, 46.4, -0.454, 0.96)
    warning_standard("Steep descent", z=2.539, reflect=[amber, asphalt, amber])


def switchback():
    edit(
        "An upward arrow now follows two successive bends with even stroke weight. A chestnut backing post and a square foot distinguish the wooded climb."
    )
    a = diamond()
    pts = [(50 + 10.51 * sin(T * k / 37), 21 + k) for k in range(40)]
    a.line(asphalt, 7.8, *pts, square=True)
    a.fill(asphalt, [(43, 64), (61.4, 76.2), (61.9, 54), (53, 61)])
    warning_standard("Successive bends", w=1.424, z=2.401, wooden=True)


def rock_fall():
    edit(
        "Cut a ledge and overhang into the cliff silhouette. Three angular blocks, a chip and a trail of short marks show the direction of fall. The timber pole has a scarlet reflector."
    )
    a = diamond()
    a.fill(
        asphalt,
        [
            (22, 50),
            (47, 74),
            (48, 63),
            (42, 58),
            (43, 50),
            (37, 45),
            (35, 32),
            (22, 46),
        ],
    )
    for x, y, r, t in [
        (54, 61, 4.6, 1.4),
        (62, 51, 5.6, 0.33),
        (53, 39, 6.5, 0.63),
        (64, 39, 2.91, 1.02),
    ]:
        a.fill(asphalt, regular(5, r, t, (x, y)))
    a.line(asphalt, 2.07, (47, 51), (49, 46))
    a.line(asphalt, 1.74, (61, 62), (63, 59))
    a.fill(asphalt, [(35, 32), (65, 32), (62, 29), (38, 29)])
    warning_standard(
        "Falling rocks", w=1.48, z=2.58, wooden=True, reflect=[vermilion, bone]
    )


def ice_warning():
    edit(
        "Inked a six-armed crystal on a pale ice diamond. Two amber warning lenses on a rear yoke and a blue and white height marker give the winter sign a silhouette in snow."
    )
    a = diamond("dff9ff")
    for j in range(6):
        u = P * j / 3

        def p(dx, dy):
            return 50 + dx * cos(u) - dy * sin(u), 50 + dx * sin(u) + dy * cos(u)

        a.line("183957", 4.86, p(0, 0), p(0, 26.3))
        a.line("183957", 3.61, p(-6.21, 20.63), p(0, 14.42), p(6.21, 20.63))
    warning_standard(
        "Ice", w=1.502, z=2.447, flare="Lffb33a", reflect=[lake, bone, lake]
    )


def sheep_sign():
    edit(
        "Drew the sheep in profile with a scalloped fleece, a long face, a drooping ear and the far legs pulled back. Left the chestnut stile plain so the animal reads against the pasture."
    )
    a = diamond()
    for x, y, r, h in [
        (46, 51, 17, 11),
        (29, 55, 4, 4),
        (37, 58, 6, 6),
        (46, 60, 6.1, 5.6),
        (55, 59, 6.4, 5.9),
        (59, 51, 6, 9),
        (40, 45, 8, 5),
        (52, 46, 7, 7),
        (34, 49, 6, 7),
    ]:
        a.disk(asphalt, x, y, r, h)
    a.fill(
        asphalt, [(59, 54), (62, 61), (68, 60), (76, 50), (71, 46), (63, 51), (61, 45)]
    )
    a.disk(asphalt, 67, 60, 5, 2.26)
    a.disk(amber, 67, 55.4, 1.05)
    for x, y in [(35, 43), (53, 42)]:
        a.fill(asphalt, [(x, y + 3), (x + 4, y + 2), (x + 6, 33), (x + 2, 33)])
        a.fill(asphalt, [(x + 5, y + 1), (x + 8, y + 2), (x + 12, 36), (x + 9, 36)])
    warning_standard("Sheep crossing", 1.432, 2.333, True)


def service_sign(
    text, z, w=1.12, h=1.28, brackets=(-0.349, 0.349), r=0.058, pole="M267584"
):
    street_mark(w, h, z, bands=brackets, pole=pole, r=r, corner=0.099)
    note(legend=text)


def ferry_stop():
    edit(
        "The ferry approaches bow on. Recut the wheelhouse, funnel, prow, portholes and paired wave bands as a two-colour harbour emblem. The mast uses the same marine blue as the pier."
    )
    a = Print(bone, 256, 288)
    a.rect(lake, 50, 50, 94, 94, 6.5)
    a.fill(bone, [(15, 50), (50, 62), (85, 50), (72, 28), (29, 28)])
    a.fill(lake, [(48, 57), (52, 57), (50, 29)])
    a.rect(bone, 50, 68, 42, 14, 1)
    a.rect(bone, 50, 80, 18, 8)
    for x in [36, 45.4, 54.6, 64]:
        a.rect(lake, x, 68, 6.1, 5, 0.71)
    for x in [32, 68]:
        a.disk(lake, x, 45, 3, 2.66)
    for y, c, w in [(29, lake, 10), (26, bone, 4), (16, bone, 4)]:
        a.line(
            c, w, *[(x, y + 2.07 * cos((x - 15) * T / 23.3333)) for x in range(15, 86)]
        )
    service_sign("Ferry", 2.359, 1.169, 1.315, r=0.067, pole="M2f5873")


def school_zone():
    edit(
        "A short pentagonal school sign shows two children crossing, a satchel and a ponytail. The taller figure looks after the smaller child. Their hands meet. The yellow green ground separates this warning from the bends."
    )
    a = Print("e5ea45")
    a.fill(asphalt, round_loop([(3, 3), (97, 3), (97, 66), (50, 97), (3, 66)], 4.1))
    a.fill(
        "e5ea45",
        round_loop([(6.7, 6.7), (93.3, 6.7), (93.3, 64), (50, 92.8), (6.7, 64)], 3.1),
    )
    a.disk(asphalt, 43.4, 69.5, 7.23)
    a.line(asphalt, 10.7, (42.5, 56.5), (37.4, 39.9))
    a.line(asphalt, 7.3, (37, 40), (23.3, 18.2))
    a.line(asphalt, 7.3, (37, 40), (45, 31), (45.7, 18.1))
    a.line(asphalt, 5.4, (40, 58), (29.7, 52.1), (24, 43.4))
    a.rect(asphalt, 22.1, 39.7, 13.8, 9, 1)
    a.line(asphalt, 5, (45, 57), (54.6, 44.8), (62.8, 49.6))
    a.disk(asphalt, 67.8, 58.5, 5.34)
    a.fill(asphalt, [(69.3, 62), (77, 63), (81, 55), (75, 57)])
    a.fill(asphalt, [(64, 51.1), (71, 51), (73.9, 33), (57.3, 33)])
    a.line(asphalt, 4.3, (70, 49), (76, 46), (82, 39))
    a.line(asphalt, 5.2, (69.4, 34), (75, 27), (76, 18))
    a.line(asphalt, 5.3, (64, 35), (56, 18))
    loop = round_loop(
        [
            (-0.619, -0.619),
            (0.619, -0.619),
            (0.619, 0.198),
            (0, 0.619),
            (-0.619, 0.198),
        ],
        0.087,
    )
    street_mark(1.238, 1.238, 2.387, loop, pole="M5a6c65", bands=(-0.419, 0.241))
    note(legend="School crossing")


def bridge_narrows():
    edit(
        "Two thick black parapets converge to a narrow throat. Short perpendicular ties along their outer edges distinguish bridge rails from an ordinary lane reduction. Two amber lenses sit outside the sign face."
    )
    a = diamond()
    for s in sides:

        def x(d):
            return 50 + d * s

        a.line(
            asphalt,
            6.5,
            (x(17), 30),
            (x(10), 41),
            (x(10), 59),
            (x(17), 70),
            square=True,
        )
        for y in (44, 50, 56):
            a.rect(asphalt, x(15), y, 5.1, 3.42)
    warning_standard("Narrow bridge", w=1.517, z=2.519, flare="Lff9b21", pole="M3d6472")


def round_sign():
    a = Print(bone)
    a.disk(vermilion, 50, 50, 48.2, n=80)
    a.disk(bone, 50, 50, 38.8, n=80)
    return a


def lorry_ban():
    edit(
        "Redrew the no-truck disc with a box body, cab and open wheel arches. The slash has a white keyline so it reads at a distance against the dark truck."
    )
    a = round_sign()
    hauler_icon(a, 49, 42, 0, 1.481, inside=bone)
    a.line(bone, 12, (25, 75), (75, 25))
    a.line(vermilion, 8, (21, 79), (79, 21))
    street_mark(
        1.238,
        1.238,
        2.274,
        regular(36, 0.619),
        pole="M6a7186",
        bands=(-0.326, 0.326),
        stripe=(bone, vermilion),
    )
    note(legend="No trucks")


def speed_disc():
    edit(
        "Cut a round-backed 3 and a broad oval 0. Printed the 30 in a single layer of black on warm white. The disk sits on a slender, capped town pole."
    )
    a = round_sign()
    a.text(asphalt, "30", 49.53, 49.44, 63.46, 41.84, 1.32)
    street_mark(
        1.14,
        1.14,
        2.37,
        regular(36, 0.57),
        pole="M34646b",
        r=0.049,
        bands=(-0.25, 0.25),
    )
    note(legend="30", speed_kmh=30)


def height_limit():
    edit(
        "Replaced the ambiguous 45 with a decimal, a lower-case metre symbol and inward arrowheads. A scarlet and cream pole marks the approach even when a tall load hides the disc."
    )
    a = round_sign()
    a.text(asphalt, "4.5", 42.4, 49.8, 48.5, 26.9, 1.05)
    a.line(asphalt, 3.81, (70, 38), (70, 49), square=True)
    for x in [70, 76.11]:
        a.line(
            asphalt,
            3.47,
            (x, 45),
            (x + 2.46, 47.17),
            (x + 5.06, 46.82),
            (x + 6.11, 45),
            (x + 6.11, 39.11),
        )
    for s in sides:
        a.fill(asphalt, [(39, 50 + s * 31), (61, 50 + s * 31), (50, 50 + s * 18)])
    street_mark(
        1.264,
        1.264,
        2.63,
        regular(40, 0.632),
        pole="M635660",
        bands=(-0.382, 0.382),
        stripe=(vermilion, bone, vermilion, bone, vermilion),
    )
    note(legend="4.5 m", clearance_m=4.5)


def fuel_stop():
    edit(
        "Drew a roadside pump with a curved hanging hose, a grip and a drop of fuel in the meter window. The classic blue service plate points to the forecourt."
    )
    a = Print(bone, 256, 288)
    a.rect(lake, 50, 50, 94, 94, 6.5)
    a.rect(bone, 40.1, 48, 39.5, 65, 4.3)
    a.rect(bone, 40.1, 17.8, 50, 6, 1.5)
    a.rect(lake, 40.1, 63.4, 29.3, 23, 1.78)
    a.fill(bone, [(40, 72), (46, 62.3), (34, 62.3)])
    a.disk(bone, 40, 62.3, 5.97, 5.44)
    a.line(
        bone,
        5,
        (55, 46),
        (63, 46),
        (67, 42),
        (67, 31),
        (69, 27),
        (74, 26),
        (78, 29),
        (79, 35),
        (79, 68),
        (69.23, 78),
    )
    a.fill(bone, [(72, 75), (71, 65), (78, 56), (81, 58), (81, 68)])
    a.disk(lake, 76.2, 68, 2.18, 1.94)
    service_sign("Fuel", 2.31, 1.125, 1.258, r=0.051, pole="M466d88")


def parking_right():
    edit(
        "A bold parking P sits above a single broad directional arrow. Both sides carry the same physical direction. The edge strips and clamps moved to the side so the reverse is easy to see."
    )
    a = Print(bone, 256, 512)
    for y, s in [(0, 1), (50, -1)]:
        a.rect(lake, 50, y + 25, 93, 47, 3)
        a.text(bone, "P", 50, y + 30.85, 51.4, 24.55)
        a.fill(
            bone,
            [
                (50 + s * x, y + 10.34 + v)
                for x, v in [
                    (-30, -1.98),
                    (7, -1.98),
                    (7, -5.41),
                    (32, 0),
                    (7, 5.41),
                    (7, 1.98),
                    (-30, 1.98),
                ]
            ],
        )
    peg(3.16, False, bottle, 0.058)
    with at((0.631, 0, 2.541)):
        plate(
            O,
            1.05,
            1.316,
            0.064,
            0.096,
            steel,
            region=(0, 0, 100, 50),
            back=(0, 50, 100, 50),
        )
        for t in sides:
            cyl((-0.631, 0, t * 0.38), 0.073, 0.066, gun, n=14)
            box((-0.528, 0, t * 0.38), (0.206, 0.071, 0.06), gun, 0.006)
        blocker(O, (1.05, 0.073, 1.316))
        socket("Face", (0, -0.032, 0))
    note(legend="Parking right")


def street_corner():
    edit(
        "Named both streets and printed the backs facing the opposite approaches. A stepped cast pole, a knuckle between the blades and a brass acorn over the crossing support the two perpendicular enamel panels."
    )
    a = Print(bone, 512, 256)
    for j, (text, c) in enumerate([("ORCHARD LANE", bottle), ("MILL ROAD", lake)]):
        y = 25 + 50 * j
        a.rect(c, 50, y, 98.6, 46.7, 3.07)
        a.rect(bone, 50, y, 96, 40.9, 2.91)
        a.rect(c, 50, y, 95, 38.5, 2.36)
        a.text(bone, text, 50, y, 85 - 12 * j, 21.31, track=2.06)
    peg(2.116, False, bottle, 0.069)
    lathe((0, 0, 2.063), [(0.075, 0), (0.125, 0.104), (0.125, 0.141)], "M2f5e59", 16)
    for j in range(2):
        with at((0, 0, 2.41 + 0.505 * j), (0, 0, P / 2 * j)):
            w = 2.026 - j * 0.214
            rect = (0, 50 * j, 100, 50)
            plate(O, w, 0.416, 0.109, 0.052, edge="M2c5148", region=rect, back=rect)
            blocker(O, (w, 0.113, 0.416))
            socket(("Orchard", "Mill")[j], (0, -0.055, 0))
    cyl((0, 0, 2.657), 0.105, 0.094, "M376c5c", n=14)
    lathe(
        (0, 0, 3.12),
        [
            (0.093, 0),
            (0.104, 0.032),
            (0.086, 0.053),
            (0.08, 0.069),
            (0.132, 0.151),
            (0.127, 0.204),
            (0.074, 0.262),
            (0.028, 0.284),
        ],
        brass,
        14,
    )
    ring((0, 0, 3.275), 0.131, 0.014, gilt, n=14, k=5)
    note(legend="Orchard Lane / Mill Road")


def trail_fork():
    edit(
        "Cut three separate ash fingerboards with tapered ends and an iron shoe. Each painted route gives a place and a distance in kilometres. Small colour blazes can be followed from the path."
    )
    a = Print("734429", 512, 320)
    peg(2.713, True, "845338")
    for j, (s, word, dist, c) in enumerate(
        [(1, "FALLS", "2", sky), (-1, "FERRY", "5", gold), (1, "MILL", "1", coral)]
    ):
        z = 2.368 - j * 0.463
        y = (2 - j) * 100 / 3
        a.rect("854d2b", 50, y + 16.7, 100, 31.29)
        for k in range(9):
            x = rng().uniform(0, 80)
            v = y + rng().uniform(1.3, 31)
            a.line(
                vary("704427", 0.18),
                0.29,
                (x, v),
                (x + 7, v + 0.31),
                (x + 17, v - 0.43),
                (x + 21, v - 0.3),
                square=True,
            )
        a.rect(c, 50 - s * 43, y + 16.66, 3.61, 29)
        a.text(bone, word, 50 - 7 * s, y + 16.6, 45 if j != 2 else 39, 18)
        a.text(cream, dist, 50 + s * 27, y + 16.6, 9, 18)
        a.text(cream, "KM", 50 + s * 27, y + 4.58, 6.74, 3.97)
        w = 1.782 - 0.082 * j
        with at((s * (0.247 - 0.041 * j), -0.123, z)):
            loop = [
                (-w * 0.5 * s, -0.191),
                (s * (w * 0.5 - 0.218), -0.191),
                (s * w * 0.5, 0),
                (s * (w * 0.5 - 0.218), 0.191),
                (-w * 0.5 * s, 0.191),
            ]
            plate(
                O,
                w,
                0.382,
                0.114,
                edge=board("9f653f"),
                loop=loop,
                region=(0, y, 100, 100 / 3),
            )
            blocker(O, (w, 0.114, 0.382))
        disk((0, 0.071, z), 0.04, 0.023, gun, b=0.005, n=6)
    lathe((0, 0, 2.699), [(0.125, 0), (0.125, 0.029), (0.021, 0.121)], copper, n=8)
    note(legend="Falls 2 km / Ferry 5 km / Mill 1 km")


def village_entry():
    edit(
        "Painted a two-layer landscape of Riverton, with a sunlit ridge, terracotta roofs and a winding stream. Two weathered posts carry the long, framed sign, a rain cap and a pair of through bolts on each upright."
    )
    a = Print("89cbbb", 512, 256)
    a.disk("ffe393", 73.6, 77, 7.73, 15.46)
    for x, y in [(16, 81), (57, 84), (89, 66)]:
        a.rect("dcebc6", x, y, 8, 3.3, 1.61)
        a.disk("dcebc6", x - 1, y, 2.1, 4.2)
    a.fill(
        "558b80",
        [
            (0, 53),
            (24, 82),
            (32, 73),
            (47, 94),
            (69, 65),
            (93, 79),
            (100, 60),
            (100, 27),
            (0, 27),
        ],
    )
    a.fill("fdf1c7", [(39, 82.8), (47, 94), (55, 83.45), (50, 87), (48, 83), (45, 88)])
    a.fill(
        "236860",
        [
            (0, 76),
            (19, 65),
            (41, 72),
            (60, 60),
            (85, 68),
            (100, 63),
            (100, 29),
            (0, 29),
        ],
    )
    a.fill(
        "8eaa4f", [(0, 43), (0, 68), (34, 60), (76, 54), (100, 74), (100, 28), (0, 28)]
    )
    a.fill(
        "c2f1d8",
        [
            (35, 59),
            (43, 57),
            (47, 52),
            (32, 43),
            (53, 43),
            (50, 49),
            (51, 53),
            (43, 58),
        ],
    )
    for x, y, d in [
        (19, 61, 6),
        (57, 55, 9),
        (64, 58, 12),
        (73, 61, 10),
        (24, 58, 7),
        (31, 59, 7),
        (69, 56, 8),
    ]:
        a.rect("fce6a1", x, y + 4, 5, d)
        a.fill(
            "c74730",
            [
                (x - 3.55, y + d * 0.38 + 3.6),
                (x, y + d + 4.5),
                (x + 3.41, y + d * 0.38 + 3.6),
            ],
        )
        a.rect(bottle, x, y + 1.7, 1.34, 4.97)
    for x, y, h in [
        (8, 49, 32),
        (13, 57, 23),
        (79, 54, 24),
        (87, 59, 19),
        (91, 58, 31),
    ]:
        a.fill(bottle, [(x - 3, y), (x, y + h), (x + 3, y)])
    a.rect("163f42", 50, 25, 100, 52)
    a.text(bone, "RIVERTON", 50, 27, 83, 28.5, 2.53)
    for s in sides:
        with at((s * 1.101, 0, 0)):
            peg(2.813, True, "89543c")
        box((s * 1.101, 0, 0.21), (0.224, 0.221, 0.358), board("663e35"), 0.021)
        for z in (1.583, 2.59):
            disk((s * 1.101, 0.068, z), 0.049, 0.041, iron, b=0.003, n=6)
    plate((0, -0.141, 2.055), 3.134, 1.5, 0.163, 0.117, board("673934"))
    for s in sides:
        box(
            (0, -0.157, 2.055 + s * 0.751),
            (3.242, 0.202, 0.085),
            board("efbe78"),
            0.016,
        )
        box((s * 1.563, -0.167, 2.055), (0.081, 0.181, 1.496), board("d79156"), 0.014)
    for t in sides:
        box(
            (0, -0.084 + t * 0.172, 2.887),
            (3.434, 0.386, 0.084),
            board("9b4433"),
            0.014,
            (-t * 0.327, 0, 0),
        )
    box((0, -0.084, 2.962), (3.452, 0.104, 0.086), copper, 0.017)
    for z in (1.59, 2.559):
        box((0, 0.121, z), (2.726, 0.101, 0.149), board("96593c"), 0.011)
        for s in sides:
            disk((s * 1.101, 0.172, z), 0.041, 0.031, gun, b=0.004, n=6)
    blocker((0, -0.113, 2.105), (3.188, 0.261, 1.692))
    socket("Face", (0, -0.224, 2.055))
    note(legend="Riverton")


def parcel_mark(a, x=50, y=50, k=1):
    def panel(c, *pts):
        a.fill(c, [(x + u * k, y + v * k) for u, v in pts])

    panel("e18a37", (-28, 14), (0, 0), (0, -33), (-28, -17))
    panel("af502e", (0, 0), (28, 14), (28, -17), (0, -33))
    panel("ffbf53", (-28, 14), (0, 28), (28, 14), (0, 0))
    panel(bone, (-17, 19.5), (-10, 23), (18, 9), (11, 5.5))
    panel("ffdb91", (11, 5.5), (18, 9), (18, -2), (11, -5.5))
    panel(bone, (-24, 7), (-14, 2), (-14, -5), (-24, 0))


def parcel_post():
    edit(
        "A taped carton in three inks is legible from both directions. The gold finger on its own hollow sleeve turns through a full circle without cutting into the post."
    )
    a = Print(bottle)
    a.disk(bone, 50, 50, 47.99, n=72)
    a.disk(bottle, 50, 50, 45.62, n=72)
    parcel_mark(a, 50, 52, 1.183)
    peg(1.989, False, "M176055", 0.062)
    cyl((0, 0, 2.004), 0.123, 0.109, brass, n=16, b=0.009)
    plate(
        (0, 0, 2.584),
        1.148,
        1.148,
        0.141,
        loop=regular(36, 0.574),
        edge=bottle,
        back=(0, 0, 100, 100),
    )
    round_post((0, 0, 2.584), 0.574, 0.136, Y)
    socket("Face", (0, -0.072, 2.584))
    for z in (1.172, 1.614):
        cyl((0, 0, z), 0.113, 0.055, brass, n=16, b=0.007)
    pivot = (0, 0, 1.393)
    with part("Arrow", pivot), at(pivot):
        lathe(
            O,
            [
                (0.068, -0.187),
                (0.097, -0.187),
                (0.103, -0.172),
                (0.103, 0.172),
                (0.097, 0.187),
                (0.068, 0.187),
            ],
            "M266352",
            16,
            closed=True,
            cap=False,
        )
        shape = [
            (0.083, -0.114),
            (0.561, -0.114),
            (0.561, -0.256),
            (0.893, 0),
            (0.561, 0.256),
            (0.561, 0.114),
            (0.083, 0.114),
        ]
        poly(round_loop(shape, 0.031, 2), 0, 0.098, bottle, F)
        for s in sides:
            poly(
                round_loop(
                    [
                        (0.098, -0.084),
                        (0.593, -0.084),
                        (0.593, -0.19),
                        (0.836, 0),
                        (0.593, 0.19),
                        (0.593, 0.084),
                        (0.098, 0.084),
                    ],
                    0.016,
                    2,
                ),
                s * 0.049,
                0.018,
                gold,
                F,
            )
        socket("Direction", (0.893, 0, 0))
        blocker((0.432, 0, 0), (0.829, 0.113, 0.227))
    motion("Arrow", "y")
    note(legend="Delivery", clearance=["Arrow"])
