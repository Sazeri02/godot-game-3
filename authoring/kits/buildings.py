"""Street-scale exteriors for seven delivery regions, plus bolt-on architecture."""

from village import *

GROUPS = []
group = group_into(GROUPS)


def attic(p, w, c, roundel=0):
    with at(p):
        if roundel:
            disk((0, -0.046, 0), w * 0.515, 0.101, pane)
            ring((0, -0.12, 0), w * 0.505, 0.076, c, Y)
            for s in range(2):
                box((0, -0.134, 0), (w, 0.107, 0.064), c, 0.011, (0, s * P * 0.5, 0))
        else:
            light_window(O, w, w * 1.146, c, lamp)


def timber(w, d, h, c=wood, floors=1):
    for s in sides:
        for t in sides:
            box(
                (s * (w * 0.5 - 0.104), t * (d * 0.5 - 0.086), h * 0.5),
                (0.347, 0.345, h),
                c,
            )
        box((0, s * d * 0.5, h - 0.17), (w + 0.16, 0.213, 0.211), c)
        box((s * w * 0.5, 0, h - 0.17), (0.207, d + 0.143, 0.21), c)
        if floors >= 2:
            box((0, s * d * 0.5, 3.271), (w + 0.1, 0.317, 0.197), c)


def tower(p, r, h, c, cap, trim=cream, n=8):
    with at(p):
        cyl((0, 0, h * 0.5), r, h, c, n=n, b=0.032)
        cyl((0, 0, h * 1.128), r * 1.214, h * 0.292, cap, n=n, r2=0.073)
        if detail("Turret cornice, copper finial, lancets and sill band"):
            for z in (h - 0.163, h - 2.067):
                cyl((0, 0, z), r * 1.037, 0.137, trim, n=n)
            ell((0, 0, h * 1.281), 0.151, gilt)
            for j in range(0, n, 2):
                with at(rot=(0, 0, (j + 0.5) * T / n)):
                    light_window(
                        (0, -r * cos(P / n), h - 1.122),
                        min(0.692, r * 0.472),
                        1.147,
                        trim,
                        pane,
                        cross=0,
                    )
                    if h > 6:
                        light_window(
                            (0, -r * cos(P / n), 2.035),
                            min(0.832, r * 0.534),
                            1.569,
                            trim,
                            pane,
                        )
            cyl((0, 0, 0.281), r * 1.063, 0.548, stone, n=n)
            cyl((0, 0, h * 0.441), r * 1.026, 0.16, trim, n=n)


def bays(p, w, h, c=wood, glasscolor=ice):
    with at(p):
        box((0, -0.461, h * 0.5), (w, 0.944, h), c)
        hip((0, -0.451, h), w + 0.021, 1.111, 0.591, bark)
        light_window(
            (0, -0.946, h * 0.568), w * 0.804, h * 0.597, ivory, glasscolor, cross=2
        )
        for s in sides:
            with at((s * w * 0.5, -0.441, h * 0.568), (0, 0, s * P / 2)):
                light_window(O, 0.618, h * 0.591, ivory, pane, cross=0)


def trellis(p, w, h):
    with at(p):
        for x in row(6, w / 6):
            box((x, 0, 0.5 * h), (0.069, 0.089, h), oak)
        for z in row(4, h / 4):
            box((0, -0.031, h * 0.5 + z), (w, 0.096, 0.082), wood)
        for j in range(12):
            x = (-0.418 + 0.834 * j / 11) * w
            z = h * (0.421 + 0.253 * sin(j * 0.533))
            ell((x, -0.136, z), (0.211, 0.193, 0.33), green if j % 2 else leaf, n=9)
            if detail("Honeysuckle blossoms and clambering vines"):
                ell((x, -0.283, z + 0.152), 0.102, pink if j % 3 else white, n=7)


def dormer(p, w=2.126, c=cream, cap=clay, high=1.594):
    with at(p):
        endwall(w, 1.911, 0, high, c, 0)
        gable((0, 0, high), w, 1.948, 0.879, cap, c, 0.206, courses=3)
        light_window((0, -0.964, high - 0.712), w * 0.613, 1.021, ivory, pane)


def woodshed(p, w=2.468):
    with at(p):
        for s in sides:
            box((s * w / 2, 0, 1.024), (0.181, 1.239, 2.047), bark)
        box((0, 0, 2.169), (w + 0.522, 1.732, 0.227), wood, 0.047, (0.241, 0, 0))
        for j in range(5):
            for x in row(7 - j % 2, w / 7):
                cyl(
                    (x, 0.03 * sin(x), 0.191 + j * 0.305),
                    0.174,
                    1.143,
                    wood if j % 2 else bark,
                    Y,
                    n=9,
                )
                if detail("Split log endgrain and support rafters"):
                    disk(
                        (x, 0.03 * sin(x) - 0.571, 0.191 + j * 0.305),
                        0.141,
                        0.026,
                        honey,
                        n=9,
                    )


@group(
    "homes",
    "buttercup_cottage geranium_chalet gabled_farmhouse round_tower_villa orchard_wing forester_house glass_gable double_hearth conservatory_house terrace_house hillside_manse honeycomb_hut wind_vane_house potsdam_villa rose_arbor_house stream_house whitewash_finca stone_grange old_post_house painted_lady",
)
def homes(i, name):
    # width, depth, floors, roof type, rise, plaster, tile, accent, entry as fraction of width
    w, d, f, cap, r, c, t, u, dx = [
        (6.8, 5.3, 1, 0, 2.62, cream, clay, green, -0.193),
        (8.9, 6.84, 2, 0, 2.971, ivory, bark, wood, 0),
        (9.6, 6.4, 1, 1, 3.45, white, red, teal, 0),
        (8.6, 7.6, 2, 2, 2.781, blush, indigo, wine, -0.084),
        (6.5, 7.7, 2, 0, 2.5, honey, green, pine, -0.211),
        (6.6, 6.6, 1, 0, 3.27, wood, slate, navy, 0),
        (6.3, 8, 2, 0, 3.628, sand, navy, teal, -0.246),
        (11.1, 6.9, 2, 1, 2.54, cream, clay, red, -0.265),
        (7.3, 6.8, 1, 2, 2.331, ivory, teal, green, -0.218),
        (8.6, 7.21, 2, 3, 0, white, ivory, cherry, 0.236),
        (9.6, 7.3, 2, 2, 2.541, peach, clay, bark, 0),
        (5.5, 5.7, 1, 2, 3.313, sand, oak, gold, 0.192),
        (6.21, 6.31, 2, 0, 2.913, "afd5d4", red, navy, 0),
        (8.48, 7.63, 2, 1, 3.842, ivory, slate, green, 0.24),
        (7.7, 6.07, 1, 0, 2.171, "f3c7aa", rose, wine, 0),
        (7.4, 8.9, 1, 1, 2.078, sky, navy, blue, -0.185),
        (10.5, 6.2, 1, 2, 1.867, white, clay, aqua, 0),
        (8.83, 7.14, 2, 0, 2.783, stone, gun, red, 0.261),
        (6.59, 7.1, 2, 1, 3.12, "e4845f", bark, green, 0),
        (7.89, 8.2, 2, 0, 3.76, "b9d4bc", teal, rose, -0.251),
    ][i]
    z = 1.821 if i == 15 else 0.082
    h = 3.261 * f
    y = -0.5 * d
    dx *= w
    endwall(w, d, z, h, c, 0.525 if i != 5 else 0.884)
    if cap == 0:
        gable((0, 0, z + h), w, d, r, t, c)
        if i != 6:
            attic((0, y, z + h + 0.814), 1.013, ivory, int(i in (0, 5, 12, 14, 17)))
    if cap == 1:
        with at((0, 0, z + h), (0, 0, P / 2)):
            gable(O, d, w, r, t, c)
    if cap == 2:
        hip((0, 0, z + h), w, d, r, t, 0.118 if i in (3, 11) else 0.394)
    if cap == 3:
        flat_top((0, 0, z + h), w, d, cream)
    if i not in (3, 7, 9, 11, 12, 15, 16, 19):
        chimney(
            (w * 0.289, 0.126 * d, z + h - 0.233),
            0.878,
            r + 0.447,
            stone if i % 2 else clay,
            n=1 + i % 2,
        )
    if i in (1, 4, 5, 6, 13, 17, 18):
        timber(w, d, h + z, bark, f)
    if i != 5:
        for j in range(f):
            side_windows(
                w, d, z + 1.646 + 3.261 * j, 2 if d < 7.2 else 3, 1.374, ivory, pane
            )
    door(
        (dx, y, z + 0.124),
        1.319,
        2.299,
        u,
        ivory,
        (
            "arch"
            if i in (0, 5, 11, 14, 17, 19)
            else "plank" if i in (1, 4, 18) else "lit"
        ),
    )
    for j in range(f):
        for x in row(
            3 if w < 9 or i in (2, 16) else 4,
            w / (3.223 if w < 9 or i in (2, 16) else 4.21),
        ):
            if (
                (abs(x - dx) < 1.68 and j == 0)
                or (i in (6, 7))
                or (i in (3, 8, 19) and x > 1)
                or (i in (0, 4, 5, 9, 11, 13, 15, 17) and abs(x) < 0.57 and not j)
            ):
                continue
            if i in (10, 13, 17) and x < -2 and j == 0:
                continue
            light_window(
                (x, y, z + 1.677 + j * 3.261),
                1.184 if w > 7 else 1.012,
                1.453,
                ivory,
                pane if i % 3 else lamp,
                u if i in (0, 2, 10, 16) else None,
                box_color=red if i in (0, 1, 4, 14) else None,
            )
    for s in sides:
        light_window((s * w * 0.22, -y, z + 1.593), 1.364, 1.384, ivory, pane)
    if i == 0:
        awning((dx, y, z + 2.697), 2.228, 0.893, green, 5)
        trellis((-w * 0.429, y - 0.165, z + 0.165), 0.848, 2.493)
    if i == 1:
        balcony((0, y, z + 3.284), w - 0.281, 1.238, wood)
        for x in row(3, 2.804):
            sill((x, y - 1.316, z + 4.219), 2.039, 7, bark, rose)
        porch((0, y, z), 3.218, 1.844, 2.549, wood, t)
        for s in sides:
            beam(
                (s * 3.193, y - 0.084, 6.76), (s * 1.394, y - 0.089, 8.141), 0.173, bark
            )
    if i == 2:
        for x in row(2, 5.517):
            dormer((x, -1.743, z + h + 0.253), 2.026, c, t)
        porch((0, y, z), 3.971, 1.654, 2.632, white, t, 1)
    if i == 3:
        tower((w * 0.438, y + 0.645, z), 1.917, 8.157, "efad96", indigo, n=12)
        balcony((-1.031, y, z + 3.248), 4.919, 0.911, ivory)
    if i == 4:
        with at((w / 2 + 1.76, -1.127, z)):
            endwall(3.87, 5.41, 0, 3.231, cream)
            gable((0, 0, 3.23), 4, 5.447, 1.612, green, cream)
            bays((0, -2.732, 0.397), 2.552, 2.3, wood)
        trellis((1.404, y - 0.174, z + 0.126), 2.35, 0.981)
    if i == 5:
        for s in sides:
            for j in range(9):
                cyl(
                    (s * w * 0.499, 0, z + 1.04 + j * 0.258),
                    0.152,
                    d + 0.441,
                    wood if j % 2 else oak,
                    Y,
                    n=9,
                )
        woodshed((w / 2 + 1.219, -2.121, z))
        for s in sides:
            timer_lamp((s * 1.207, y - 0.069, z + 2.316))
    if i == 6:
        poly(
            [(-2.549, z + h - 0.074), (2.549, z + h - 0.074), (0, z + h + 3.04)],
            -y + 0.042,
            0.111,
            pane,
            F,
        )
        for j in row(5, 0.815):
            beam(
                (j, y - 0.139, h),
                (j, y - 0.138, h + 3.147 - 1.13 * abs(j)),
                0.124,
                bark,
            )
        for j in range(2):
            light_window(
                (0.971, y - 0.082, z + 1.731 + 3.159 * j),
                3.422,
                2.468,
                wood,
                pane,
                cross=3,
            )
        balcony((0.912, y, z + 3.245), 4.12)
    if i == 7:
        for s in sides:
            if s > 0:
                door((-dx, y, z + 0.124), 1.319, 2.299, navy)
            chimney((s * w * 0.442, 0, h - 0.351), 1.091, 3.552, clay, 2)
            gable(
                (s * w * 0.262, y + 1.056, z + h - 0.09),
                w * 0.484,
                3.22,
                2.721,
                clay,
                cream,
            )
            for j in (1.709, 4.979):
                light_window(
                    (s * 1.281, y, j), 1.168, 1.368, ivory, pane, box_color=gold
                )
            attic((s * w * 0.262, y - 0.559, z + h + 0.931), 0.967, ivory, 1)
            awning((s * abs(dx), y, z + 2.773), 2.146, 1.196, navy if s > 0 else red, 5)
    if i == 8:
        with at((3.299, y + 0.92, z)):
            endwall(3.393, 3.943, 0, 0.596, stone, 0.21)
            box((0, 0, 1.559), (3.266, 3.866, 1.99), pane)
            gable((0, 0, 2.534), 3.259, 3.836, 0.824, teal, pane, e=0.162)
            for x in row(5, 0.799):
                box((x, -1.933, 1.554), (0.091, 0.118, 2.117), white)
            for v in row(6, 0.753):
                box((1.634, v, 1.551), (0.086, 0.096, 2.066), ivory)
            sill((0, -1.93, 0.686), 3.266, 9, green, pink)
    if i == 9:
        balcony((0, y, 3.284), w, 1.747, white)
        rail((0, y + 0.231, h + 0.186), w - 0.4, c=teal)
        for x in row(5, 1.839):
            pot((x, y + 0.623, h + 0.257), 0.293, 0.447)
        endwall(3.477, 2.94, h, 2.168, peach, 0)
        door((0, -1.479, h + 0.253), 1.091, 1.783, teal, white, "lit")
        for v in row(4, 0.429):
            box((1.751, v, h + 1.297), (0.039, 0.262, 0.531), pane)
        flat_top((0, 0, h + 2.198), 3.458, 3.084, cream)
    if i == 10:
        porch((0, y, z), 4.334, 2.167, 5.711, cream, t, 1)
        bays((-3.328, y, z + 0.081), 2.016, 2.621, clay)
        for s in sides:
            with at((s * (w * 0.5 + 1.176), 1, z)):
                endwall(2.71, 4.961, 0, 3.683, ivory)
                hip((0, 0, 3.713), 2.753, 5.221, 1.68, clay)
                light_window((0, -2.498, 1.63), 1.478, 1.851, u)
    if i == 11:
        for j in range(3):
            hip(
                (0, 0, z + h + 0.956 * j),
                w - 1.484 * j,
                d - 1.487 * j,
                1.62,
                oak if j % 2 else honey,
                0.118,
            )
        for s in sides:
            timer_lamp((dx + 0.954 * s, y - 0.019, 2.114))
        box((0, 0, 6.623), (0.137, 0.147, 0.623), bark)
        ell((0, 0, 6.981), 0.247, gilt)
    if i == 12:
        porch((0, y, 0), 2.644, 1.209, 2.484, white, red, 1)
        cyl((0, 0, 10.139), 0.043, 1.608, iron)
        ell((0, 0, 10.954), 0.129, gilt)
        poly(
            [
                (-0.837, 10.44),
                (-0.442, 10.761),
                (-0.441, 10.53),
                (0.493, 10.531),
                (0.737, 10.709),
                (0.735, 10.153),
                (0.49, 10.344),
                (-0.441, 10.348),
                (-0.441, 10.136),
            ],
            0,
            0.073,
            brass,
            F,
        )
    if i == 13:
        bays((-2.487, y, z), 2.612, 2.788, "d6c290")
        dormer((0.234, -2.136, z + h + 0.411), 3.821, cream, green, 2.126)
        balcony((0.044, y, z + 3.213), 4.112, 0.822, green)
    if i == 14:
        for s in sides:
            trellis((s * 1.637, y - 0.713, 0), 0.987, 2.649)
            box((s * 1.633, y - 0.689, 2.619), (0.204, 1.642, 0.192), wood)
        for j in row(8, 0.564):
            box((j, y - 0.903, 2.795), (0.149, 2.121, 0.143), oak)
            ell((j, y - 1.72, 2.798), (0.393, 0.278, 0.241), leaf)
            ell((j, y - 1.91, 2.822), 0.139, rose if j > 0 else red)
    if i == 15:
        box((0, 0, z - 0.109), (w + 0.923, d + 0.923, 0.278), wood)
        for s in sides:
            for yy in row(4, d / 3):
                cyl((s * w * 0.5, yy, 0.849), 0.172, 1.832, bark)
            beam((s * w * 0.5, y, 0.129), (-s * w * 0.5, y, z), 0.187, wood)
        box((0, y - 0.857, z - 0.119), (w + 0.431, 1.778, 0.258), wood)
        for s in sides:
            with at((s * (w * 0.5 + 0.13), y - 0.89, z), (0, 0, P / 2)):
                rail(O, 1.693, c=ivory)
            q = s * (w * 0.5 + 0.13)
            length = abs(q - dx) - 0.883
            rail((q - s * length * 0.5, y - 1.732, z), length, c=ivory)
            box((dx + s * 0.836, y - 1.713, z * 0.5), (0.162, 0.161, z), bark)
            beam(
                (dx + s * 0.766, y - 1.821, z + 0.884),
                (dx + s * 0.766, y - 4.476, 0.98),
                0.095,
                blue,
            )
            box((dx + s * 0.766, y - 4.427, 0.491), (0.114, 0.122, 0.978), ivory)
            beam(
                (dx + s * 0.638, y - 1.592, z - 0.19),
                (dx + s * 0.638, y - 4.344, 0.022),
                0.163,
                bark,
            )
        for j in range(9):
            box(
                (dx, y - 1.874 - j * 0.301, z - 0.229 - 0.181 * j),
                (1.792, 0.327, 0.126),
                oak,
            )
        socket("Street", (dx, y - 4.816, 0.014))
    if i == 16:
        with at((0, y - 0.913, 0)):
            box((0, 0, 2.969), (10.744, 2.381, 0.216), clay)
            for x in row(5, 2.484):
                cyl((x, -0.928, 1.418), 0.143, 2.899, white, n=8)
            for x in row(4, 2.484):
                arc((x, -0.924, 1.668), 1.237, 0.148, cream)
            for s in sides:
                pot((s * 1.344, -0.841, 0.021), 0.381, 0.733, teal)
    if i == 17:
        with at((-2.275, y, 0)):
            endwall(3.833, 3.323, 0, 4.382, cream, 0.556, gray)
            gable((0, 0, 4.382), 3.982, 3.412, 1.847, gun, cream)
            shutters((0, -1.671, 0.089), 2.891, 0, 3.512, c=red)
            attic((0, -1.699, 4.914), 0.66, bark, 1)
    if i == 18:
        porch((0, y, z), 5.719, 1.63, 2.873, pine, bark)
        dormer((0, -1.871, h + 0.25), 2.919, c, t, 1.81)
        box((1.679, y - 0.279, 1.131), (0.721, 0.444, 0.94), red, 0.121, k=2)
        box((1.678, y - 0.49, 1.352), (0.47, 0.069, 0.084), coal)
        for s in sides:
            timer_lamp((s, y - 0.238, 2.167))
    if i == 19:
        tower((2.741, y + 0.119, z), 1.524, h + 0.912, "d6a59f", teal, ivory, 8)
        porch((-0.941, y, z), 4.143, 1.762, 2.893, ivory, t, 1)
        for x in row(7, 0.497):
            ell((x, y - 0.413, h + 0.183 + 0.319 * (3 - abs(x / 0.497))), 0.147, ivory)
    building_socket((dx, y - 0.531, z + 0.047))


def barn_door(p, w, h, c, trim=cream):
    with at(p):
        for s in sides:
            x = s * w * 0.251
            box((x, -0.114, 0.5 * h), (w * 0.49, 0.212, h), c)
            beam(
                (s * w * 0.459, -0.214, h * 0.058),
                (0, -0.214, h * 0.934),
                (0.161, 0.159),
                trim,
            )
            if detail("Individual barn door planks, rail, locking bar and lintel"):
                for t in sides:
                    box(
                        (x, -0.214, h * 0.5 + t * h * 0.473),
                        (w * 0.502, 0.104, 0.149),
                        trim,
                    )
                for j in row(6, w / 12):
                    box(
                        (x + j, -0.197, h * 0.503),
                        (w * 0.069, 0.059, h * 0.939),
                        tone(c, 1.032 + sin(j * 5) * 0.063),
                    )
                box((s * w * 0.468, -0.212, h * 0.5), (0.16, 0.148, h), trim)
                box((s * 0.141, -0.298, h * 0.387), (0.091, 0.127, 0.538), iron)
        box((0, -0.242, h * 0.5), (0.134, 0.151, h), trim)
        box((0, -0.134, h + 0.128), (w + 0.682, 0.216, 0.216), trim)


def silo(p, r=1.73, h=7.7, c=red, t=gun):
    with at(p):
        cyl((0, 0, h / 2), r, h, c, n=24)
        ell((0, 0, h), (r * 1.024, r * 1.024, 0.847 * r), t, n=20)
        for z in row(5, h * 0.224):
            cyl((0, 0, z + h / 2), r + 0.048, 0.121, steel, n=24)
        if detail("Grain hatch, ladder, stirrups and silo cap"):
            cyl((0, 0, 0.797 * r + h), 0.247 * r, 0.367, iron)
            box((0, -r, 0.89), (r * 0.81, 0.294, 1.699), bark)
            for s in sides:
                cyl(
                    (s * 0.287 + 0.484 * r, -r - 0.178, h * 0.55),
                    0.041,
                    h * 1.027,
                    steel,
                )
            for z in row(int(h / 0.464), 0.451):
                cyl((0.487 * r, -r - 0.191, z + h * 0.533), 0.033, 0.662, steel, X, n=7)
            for z in row(3, h * 0.311):
                box((0.51 * r, -r + 0.129, h * 0.511 + z), (0.694, 0.619, 0.093), iron)


def gambrel(p, w, d, c, t=slate):
    with at(p):
        pts = [
            (-0.5 * w, 0),
            (-0.309 * w, w * 0.265),
            (0, w * 0.371),
            (0.309 * w, w * 0.265),
            (0.5 * w, 0),
        ]
        poly(pts, 0, d, c, F)
        for (x, a), (y, b) in zip(pts, pts[1:]):
            with at(((x + y) / 2, 0, (a + b) / 2), (0, -atan2(b - a, y - x), 0)):
                length = hypot(y - x, b - a)
                box(O, (length + 0.181, d + 0.594, 0.204), t)
                if detail("Gambrel folds, roof seams and trim ends"):
                    for s in sides:
                        box(
                            (0, s * (d / 2 + 0.305), 0),
                            (length + 0.178, 0.189, 0.248),
                            white,
                        )
                    for j in row(3, length * 0.323):
                        box((j, 0, 0.114), (0.054, d + 0.589, 0.061), tone(t, 1.138))


def greenhouse(p, w, d, h=2.614, c=pine):
    with at(p):
        box((0, 0, 0.211), (w + 0.183, d + 0.228, 0.426), stone)
        r = 0.368 * w
        poly(
            [(-w / 2, 0.4), (-w / 2, h), (0, h + r), (w / 2, h), (w / 2, 0.4)],
            0,
            d,
            glass,
            F,
        )
        for y in row(7, d / 6):
            for s in sides:
                box((s * w * 0.5, y, h / 2), (0.093, 0.107, h), c)
                beam((s * w / 2, y, h), (0, y, h + r), 0.108, c)
        box((0, 0, h + r), (0.119, d + 0.281, 0.133), c)
        if detail("Roof glazing bars, sliding portals and two internal crop rows"):
            for s in sides:
                box((s * w / 2, 0, h), (0.149, d + 0.215, 0.143), c)
                for x in row(5, w / 4):
                    hh = h + r - 0.743 * abs(x)
                    box((x, s * d / 2, hh * 0.5), (0.088, 0.131, hh), c)
                box((s * w * 0.293, 0, 0.664), (0.762, d * 0.868, 0.612), wood)
                for y in row(7, d * 0.12):
                    ell(
                        (s * w * 0.297, y, 1.178),
                        (0.368, 0.284, 0.453),
                        leaf if y > 0 else green,
                        n=8,
                    )
                    ell((s * w * 0.304 + 0.217, y, 1.278), 0.139, red, n=7)
            door((0, -d * 0.5, 0.1), 1.154, 2.163, teal, ivory, "lit")


@group(
    "agriculture",
    "hayloft_barn dairy_shed tractor_bay lambing_stable granary_silo malting_oast orchard_press glasshouse poultry_coop milking_parlor corn_crib bee_house",
)
def farms(i, name):
    if i == 4:
        silo(O, 2.179, 9.213, red, steel)
        return
    if i == 7:
        greenhouse(O, 4.901, 9.277)
        return
    if i == 8:
        for s in sides:
            for t in sides:
                box((s * 1.219, t * 0.807, 0.437), (0.143, 0.153, 0.904), bark)
        endwall(2.814, 1.937, 0.752, 1.795, red, 0.186, wood)
        gable((0, 0, 2.551), 2.931, 2, 0.969, green, red, 0.187, ivory)
        door((-0.493, -0.981, 0.773), 0.691, 1.143, wood, cream, "arch", 0)
        light_window((0.681, -0.993, 1.882), 0.684, 0.696, white)
        if detail("Roost plank with ladder steps, vents and external nest box"):
            with at((-0.485, -1.941, 0.401), (0.389, 0, 0)):
                box(O, (0.738, 2.112, 0.103), wood)
                for y in row(7, 0.268):
                    box((0, y, 0.083), (0.699, 0.066, 0.064), honey)
            box((1.644, 0, 1.262), (0.798, 1.711, 0.752), cherry)
            box((1.731, 0, 1.679), (0.857, 1.891, 0.119), green, 0.021, (0, 0.319, 0))
            for j in row(3, 0.162):
                box(
                    (0, -1.029, 2.77 + j), (0.531 - abs(j) * 0.633, 0.089, 0.059), ivory
                )
        return
    if i in (2, 10):
        w, d = (10.551, 6.632) if i == 2 else (7.026, 4.889)
        h = 4.725 if i == 2 else 3.886
        for s in sides:
            for x in row(4, w / 3):
                box((x, s * d / 2, h / 2), (0.247, 0.267, h), bark)
                if detail("Roof knees, concrete shoes and slatted side walls"):
                    box((x, s * d / 2, 0.308), (0.411, 0.418, 0.617), gray)
                    beam(
                        (x, s * d / 2, h - 1.139),
                        (x, s * (d / 2 - 1.065), h),
                        0.187,
                        wood,
                    )
            for j in row(9, h / 9):
                box(
                    (s * w / 2, 0, j + h / 2),
                    (0.181, d, h * 0.083),
                    oak if i == 10 else red,
                )
        box((0, 0, 0.096), (w + 0.211, d + 0.214, 0.193), gray)
        if i == 2:
            box((0, d / 2, h * 0.497), (w, 0.171, h), red)
            with at((0, 0, h), (0, 0, P / 2)):
                gable(O, d, w, 1.457, gun, red)
            for xx in row(3, w / 3):
                timer_lamp((xx, -d / 2, h - 0.188))
        else:
            for z in row(8, 0.364):
                for t in sides:
                    box((0, t * d / 2, 2.187 + z), (w, 0.092, 0.21), wood)
            gable((0, 0, h), w, d, 2.041, teal, honey)
            for x in row(3, 2.01):
                ell((x, 0, 1.533), (1, 1.911, 1.23), gold, n=9)
        return
    w, d, h, c, t = {
        0: (9, 12.85, 5.3, red, navy),
        1: (7.781, 10.38, 4.329, ivory, green),
        3: (12.418, 6.91, 3.826, oak, bark),
        5: (6.9, 7.294, 5.941, clay, slate),
        6: (9.236, 6.741, 4.252, peach, red),
        9: (12.11, 7.777, 4.3, white, blue),
        11: (5.112, 4.233, 3.217, honey, green),
    }[i]
    y = -d / 2
    endwall(w, d, 0, h, c, 0.626, gray)
    timber(w, d, h, ivory if i == 0 else bark)
    if i in (0, 1):
        gambrel((0, 0, h), w, d, c, t)
    elif i in (3, 6, 9):
        with at((0, 0, h), (0, 0, P / 2)):
            gable(O, d, w, 2.12, t, c)
    else:
        gable((0, 0, h), w, d, 1.932, t, c)
    side_windows(w, d, h * 0.579, 4 if d > 9 else 2, 1.052, white, pane)
    if i in (0, 1, 5, 6):
        barn_door(
            (0, y, 0), w * 0.524, min(4.16, h * 0.769), cherry if i == 0 else wood
        )
        for s in sides:
            light_window((s * w * 0.39, y, 2.1), 1.134, 1.347, cream)
    if i == 0:
        barn_door((0, y, h - 0.219), 2.466, 2.158, cherry)
        box((0, y - 0.689, 7.567), (0.191, 2.369, 0.218), bark)
        cyl((0, y - 1.435, 7.382), 0.231, 0.131, iron, X)
        cupola((0, 0, 8.359), 1.751)
    if i == 1:
        silo((w * 0.5 + 1.501, 1.391, 0), 1.842, 7.531, teal, gun)
        awning((0, y, 3.869), w * 0.733, 0.991, green, 12)
        attic((0, y, h + 0.923), 1.317, bark, 1)
    if i == 3:
        for x in row(4, 2.948):
            box((x, y - 0.051, 1.541), (2.428, 0.139, 2.993), umber)
            barn_door((x, y, 0.128), 2.36, 1.421, wood)
            box((x, y - 0.133, 3.114), (2.66, 0.174, 0.181), honey)
            timer_lamp((x + 1.373, y - 0.082, 2.763))
        box(
            (0, y - 0.683, 3.565),
            (w + 0.644, 1.711, 0.133),
            green,
            0.047,
            (0.202, 0, 0),
        )
    if i == 5:
        p = (3.412, 1.681, 0)
        tower(p, 2.465, 7.25, clay, bark, n=12)
        with at(p):
            cyl((0, 0, 9.76), 0.429, 0.986, ivory)
            box((0, -0.419, 9.913), (0.481, 0.121, 0.433), iron)
            cyl((0, 0, 10.391), 0.617, 0.662, white, r2=0.126)
            box((0.611, 0, 10.291), (1.132, 0.081, 0.614), white)
    if i == 6:
        with at((2.771, y - 0.319, 2.996)):
            disk(O, 0.754, 0.162, wood)
            ell((0, -0.152, -0.076), (0.397, 0.146, 0.386), red)
            leafbud((0, -0.189, 0.228), 0.421, green, (0.518, -0.269, -1.012))
        for s in sides:
            with at((s * 3.551, y - 0.781, 0.512)):
                cyl(O, 0.496, 1.046, wood)
            for z in (0.246, 0.852):
                ring((s * 3.551, y - 0.784, z), 0.501, 0.036, gun)
    if i == 9:
        for x in row(3, 3.744):
            shutters((x, y, 0.018), 3.063, 0, 3.426, c=teal)
        for s in sides:
            with at((s * 2.77, 0, h + 1.611)):
                cyl((0, 0, 0.467), 0.746, 1.385, chrome)
                cyl((0, 0, 1.219), 1.014, 0.467, blue, r2=0.312)
    if i == 11:
        door((-1.391, y, 0.141), 1.109, 2.043, pine)
        for x in row(3, 1.05):
            for z in row(3, 0.712):
                box(
                    (x + 0.741, y - 0.137, 1.638 + z),
                    (0.902, 0.334, 0.572),
                    [cream, ivory, orange][round(z / 0.712) + 1],
                )
                box((x + 0.741, y - 0.321, 1.542 + z), (0.446, 0.088, 0.081), umber)
        for s in sides:
            disk((s * 0.832, y, 3.662), 0.316, 0.171, gold, n=6)
    building_socket((0 if i != 11 else -1.391, y - 0.619, 0.116))


def cupola(p, w, c=white):
    with at(p):
        endwall(w, w, 0, 1.628, c, 0)
        hip((0, 0, 1.621), w, w, 0.903, red, 0.012)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                for z in row(4, 0.186):
                    box((0, -w / 2, 0.962 + z), (w * 0.703, 0.133, 0.103), bark)
        cyl((0, 0, 2.853), 0.044, 0.811, brass)
        ell((0, 0, 3.279), 0.121, gilt)


def shop_icon(p, i, s=1):
    with at(p, scale=s):
        if i == 0:
            for j in range(3):
                a = 0.874 - j * 0.201
                cyl((0, 0, 0.377 * j), a, 0.387, blush if j % 2 else cream)
                cyl((0, 0, 0.173 + 0.377 * j), a + 0.029, 0.109, white)
                for x, y in circle(8):
                    ell(
                        (x * a, y * a, 0.113 + 0.377 * j),
                        (0.107, 0.104, 0.138),
                        white,
                        n=7,
                    )
            for x in row(3, 0.243):
                ell((x, 0, 1.056), 0.132, cherry)
        if i == 1:
            cyl((0, 0, 0.041), 0.098, 1.551, honey, r2=0.631)
            for j in range(3):
                ring((0, 0, 0.541 + 0.129 * j), 0.556 + j * 0.044, 0.047, wood)
            for j in range(3):
                ell(
                    (cos(T * j / 3) * 0.374, sin(T * j / 3) * 0.374, 1.114),
                    0.47,
                    [pink, ivory, mint][j],
                )
            ell((0, 0, 1.634), 0.451, blush)
            ell((0, 0, 2.069), 0.136, red)
        if i == 2:
            disk(O, 1.131, 0.269, clay)
            disk((0, -0.15, 0), 1.026, 0.071, red)
            disk((0, -0.194, 0), 0.928, 0.081, lemon)
            for x, y in circle(7):
                disk((0.613 * x, -0.247, 0.613 * y), 0.154, 0.057, cherry)
            for j in row(3, 0.278):
                ell((j, -0.266, j * 0.37), (0.149, 0.039, 0.081), green, (0, 0.663, 0))
        if i == 3:
            flower(O, 1.191, white, gold, 9, (P / 2, 0, 0))
            for s in sides:
                leafbud((s * 0.107, 0, -0.69), 0.888, leaf, (0.121, 0, s * 1.221))
        if i == 4:
            ell((0, 0, 0.228), (0.856, 0.514, 0.677), ivory, q=0.689)
            arc((0.643, 0, 0.372), 0.469, 0.123, cream, -0.548 * P, 0.587 * P)
            ell((0, 0, -0.395), (1.282, 0.657, 0.166), teal)
            for j, x in enumerate(row(3, 0.393)):
                curl(
                    [
                        (x, 0, 0.863),
                        (x - 0.267, 0, 1.059),
                        (x + 0.279, 0, 1.29),
                        (x, 0, 1.617),
                    ],
                    0.073,
                    white,
                )
        if i == 5:
            for j in range(4):
                with at((0, 0, 0.361 * j), (0, 0, sin(j * 2.513) * 0.241)):
                    box(O, (1.971, 0.714, 0.327), [red, blue, green, gold][j])
                    box((0, -0.371, 0.012), (1.717, 0.104, 0.216), ivory)
        if i == 6:
            ell(O, (0.871, 0.293, 0.564), sky)
            poly([(0.583, 0), (1.391, 0.641), (1.391, -0.512)], 0, 0.208, blue, F)
            peeper((-0.482, -0.26, 0.091), 0.124)
            ell((0.173, -0.311, -0.046), (0.291, 0.074, 0.161), teal, (0, 0.511, 0))
        if i == 7:
            for s in sides:
                ring((s * 0.547, 0, -0.382), 0.314, 0.082, chrome, Y)
                poly(
                    [
                        (s * 0.484, -0.172),
                        (-s * 0.56, 1.422),
                        (-s * 0.617, 1.021),
                        (s * 0.287, -0.231),
                    ],
                    s * 0.067,
                    0.123,
                    steel,
                    F,
                )
            disk((0, -0.141, 0.438), 0.138, 0.128, gilt)
        if i == 8:
            ell((0, 0, 0.391), (1.223, 0.592, 0.851), red, q=0.779)
            for s in sides:
                ell((0.392 * s, 0.014, 0.999), (0.411, 0.329, 0.432), green)
            stick((0, 0, 0.965), (0, 0, 1.634), 0.089, bark)
            leafbud((0, 0, 1.321), 0.941, green, (0.587, 0.127, 1.566))
        if i == 9:
            box((0, 0, 0), (1.814, 0.872, 0.798), coral, 0.123, k=2)
            for s in sides:
                for t in sides:
                    disk((s * 0.604, t * 0.439, -0.325), 0.263, 0.143, iron)
            box((-0.461, 0, 0.63), (0.682, 0.844, 0.549), aqua, 0.126)
            cyl((0.564, 0, 0.652), 0.183, 0.482, gun)
            cyl((0.564, 0, 0.911), 0.263, 0.163, gold)


def diner_table(p, h=1.14):
    with at(p):
        cyl((0, 0, 0.084), 0.413, 0.155, gun)
        cyl((0, 0, h / 2), 0.066, h, iron)
        cyl((0, 0, h), 0.633, 0.127, ivory)
        for s in sides:
            cyl((0, s * 0.839, 0.503), 0.327, 0.141, teal)
            cyl((0, s * 0.839, 0.233), 0.059, 0.464, gun)
            cyl((0, s * 0.839, 0.061), 0.253, 0.112, iron)


@group(
    "shops",
    "tiered_patisserie sundae_kiosk slice_pizzeria florist_corner hillside_diner bookshop quay_fishmonger barber_shop fruit_grocer toy_emporium",
)
def shops(i, name):
    w, d, f, c, t, u = [
        (8.266, 6.412, 2, "f1a69a", cherry, pink),
        (4.603, 4.386, 1, ice, aqua, pink),
        (8.211, 8.861, 1, "ebaf68", red, green),
        (6.728, 6.919, 2, cream, green, rose),
        (11.263, 6.831, 1, mint, red, coral),
        (6.145, 7.661, 3, clay, slate, navy),
        (7.273, 5.672, 1, white, teal, blue),
        (4.792, 7.391, 2, cream, blue, red),
        (9.173, 7.223, 1, honey, green, green),
        (8.177, 7.449, 2, sky, wine, gold),
    ][i]
    y = -d / 2
    h = 3.373 * f + 0.821
    endwall(w, d, 0, h, c, 0.629, tone(c, 0.79))
    if i in (0, 2, 8):
        hip((0, 0, h), w, d, 2.127, t)
    elif i in (3, 5, 6):
        gable((0, 0, h), w, d, 2.431, t, c)
    else:
        flat_top((0, 0, h), w, d, ivory)
    for j in range(1, f):
        for x in row(3 if w > 6.5 else 2, w / (3.528 if w > 6.5 else 2.331)):
            light_window(
                (x, y, 2.424 + 3.389 * j),
                1.192,
                1.713,
                ivory,
                pane,
                cross=1,
                box_color=pink if i == 3 else None,
            )
        box((0, y, 4.203 + (j - 1) * 3.382), (w + 0.206, 0.396, 0.208), ivory)
    for j in range(f):
        side_windows(w, d, 2.211 + 3.381 * j, 2 if d < 7 else 3, 1.691, cream)
    dx = 0 if i in (0, 3, 5, 8, 9) else w * 0.299
    if i == 1:
        light_window((0, y, 2.073), 3.599, 1.879, cream, pane, cross=0)
        box((0, y - 0.289, 1.224), (4, 0.683, 0.211), pink)
        for j, x in enumerate(row(5, 0.642)):
            jar(
                (x, y - 0.315, 1.334), 0.189, 0.261, [white, blue, red, green, lilac][j]
            )
    else:
        door((dx, y, 0.156), 1.456, 2.617, u, ivory)
        if dx:
            light_window(
                (-w * 0.151, y, 1.73),
                w * 0.521,
                2.274,
                ivory,
                pane,
                cross=2 if w < 9 else 3,
            )
        else:
            for s in sides:
                light_window(
                    (w * 0.291 * s, y, 1.727), w * 0.319, 2.151, ivory, pane, cross=1
                )
    box((0, y - 0.166, 3.662), (w + 0.091, 0.401, 0.839), t, 0.053)
    for s in sides:
        box((s * w * 0.481, y - 0.171, 1.871), (0.284, 0.448, 3.725), u)
        if detail("Shopfront sign trim, corner capitals and entrance lights"):
            box((s * w * 0.482, y - 0.161, 3.178), (0.436, 0.551, 0.247), ivory)
            box((s * w * 0.479, y - 0.161, 0.314), (0.451, 0.574, 0.592), ivory)
            if i not in (1, 7):
                timer_lamp((s * (w * 0.5 - 0.201), y - 0.361, 2.86), brass)
    if i in (0, 1, 2, 3, 6, 8):
        awning(
            (0, y - 0.341, 3.473),
            w + 0.118,
            1.373 if i != 8 else 2.129,
            u,
            13 if w > 6 else 9,
        )
    if i in (1, 4, 9):
        box((0, -0.496, h + 0.316), (1.079, 1.026, 0.504), t)
        shop_icon((0, -0.493, h + 0.926), i, 1.294 if i != 1 else 1.044)
        if i == 4:
            for s in sides:
                diner_table((3.891 * s, y - 1.694, 0))
                box((0, 0, h - 0.421 + s * 0.231), (w + 0.149, d + 0.127, 0.139), red)
        if i == 9:
            for s in sides:
                tower(
                    (w * 0.433 * s, y + 0.462, 0.022),
                    1.151,
                    h + 0.271,
                    blue,
                    t,
                    ivory,
                    8,
                )
                star((1.618 * s, y - 0.437, 3.677), 0.344, lemon)
    else:
        size = [0.804, 1, 0.676, 0.641, 1, 0.743, 0.701, 0.611, 0.576, 1][i]
        box((0, y - 0.426, 3.959), (1.41, 0.426, 0.636), ivory)
        shop_icon((0, y - 0.792, 4.009), i, size)
    if i == 0:
        for s in sides:
            sill((s * 2.369, y - 0.109, 0.691), 2.303, 6, ivory, rose)
            disk((s * 2.474, y - 0.387, 3.78), 0.241, 0.064, cream)
        dormer((0, -1.398, h - 0.104), 2.607, cream, red)
    if i == 2:
        chimney((3.329, 1.614, h - 1.428), 0.946, 4.241, clay)
        for s in sides:
            for j in range(2):
                ell(
                    (-0.895 + 1.163 * s, y - 0.061, 1.181 + j * 0.044),
                    (0.427, 0.209, 0.204),
                    red,
                )
    if i == 3:
        for side in sides:
            for j in range(3):
                with at((side * (1.317 + j * 0.799), y - 0.716 - (j % 2) * 0.589, 0)):
                    pot(O, 0.343, 0.699, wood)
                    for k in range(3):
                        x = (k - 1) * 0.277
                        stick((0, 0, 0.592), (x, 0, 1.398 + x), 0.028, green)
                        flower(
                            (x, 0, 1.382 + x),
                            0.224,
                            [pink, red, lemon, sky][(j + k) % 4],
                            rot=(1.015, 0, 0.281),
                        )
    if i == 5:
        attic((0, y, h + 0.887), 0.911, ivory, 1)
        for s in sides:
            box((s * 1.784, y - 0.224, 0.683), (1.791, 0.334, 0.867), bark)
            for j, x in enumerate(row(8, 0.191)):
                box(
                    (s * 1.79 + x, y - 0.398, 1.331),
                    (0.156, 0.227, 0.486 + 0.11 * (j % 2)),
                    [red, navy, green, cream, wood][j % 5],
                )
        chimney((-1.64, 1.691, h - 1.177), 0.678, 4.789, clay, 3)
    if i == 6:
        for j, x in enumerate(row(2, 2.434)):
            case(
                (x - 1.013, y - 0.918, 0.392),
                (2.196, 1.183, 0.778),
                honey,
                False,
                False,
            )
            for t in row(3, 0.486):
                ell((x - 1.013 + t, y - 0.921, 0.779), (0.172, 0.487, 0.143), steel)
        attic((0, y, h + 1.135), 0.947, white, 1)
    if i == 7:
        for k in range(11):
            cyl(
                (w * 0.42, y - 0.64, 1.341 + k * 0.159),
                0.161,
                0.159,
                [white, red, white, navy][k % 4],
                b=0.001,
            )
        for z in (1.204, 3.084):
            ell((w * 0.42, y - 0.64, z), 0.216, chrome)
            cyl((w * 0.42, y - 0.346, z), 0.056, 0.635, iron, Y)
        box((0, 0, h + 0.491), (w * 0.719, d * 0.472, 0.701), navy)
    if i == 8:
        for s in sides:
            for j in range(2):
                x = (1.969 + j * 1.639) * s
                case((x, y - 0.819, 0.567), (1.572, 1.002, 1.12), oak, False, False)
                for k in row(5, 0.28):
                    for v in row(3, 0.299):
                        ell(
                            (x + k, y - 0.818 + v, 1.099),
                            0.158,
                            [orange, red, lemon, leaf][j + (s + 1)],
                            n=8,
                            m=4,
                        )
    building_socket((dx, y - 1.976, 0.114))


def pump(p, c=red, style=0):
    with at(p):
        box((0, 0, 0.813), (0.854, 0.659, 1.597), c, 0.114, k=2)
        box((0, 0, 1.477), (0.916, 0.736, 0.818), ivory, 0.118, k=2)
        box((0, -0.362, 1.497), (0.677, 0.047, 0.429), pane)
        if style:
            box((0, 0, 1.997), (0.984, 0.771, 0.251), c, 0.058)
            star((0, -0.421, 1.497), 0.183, lamp)
        else:
            disk((0, 0, 2.066), 0.327, 0.219, cream)
            star((0, -0.148, 2.056), 0.233, c)
            for rowx in row(3, 0.168):
                box((rowx, -0.39, 1.508), (0.111, 0.022, 0.196), lamp)
        if detail("Meter bezel, island bumpers, pump hose and pistol grip"):
            box((0, 0, 0.088), (0.996, 0.839, 0.179), gun)
            curl(
                [
                    (0.398, 0, 1.72),
                    (1.518, 0, -0.411),
                    (0.508, -0.262, -0.222),
                    (0.531, -0.26, 1.24),
                ],
                0.047,
                rubber,
            )
            box((0.552, -0.268, 1.207), (0.139, 0.187, 0.368), gun, 0.027, (0, 0.31, 0))
            box((0, 0, 0.479), (0.883, 0.679, 0.141), ivory)


def service_canopy(p, w, d, h, c=red):
    with at(p):
        box((0, 0, h), (w, d, 0.612), c, 0.164, k=2)
        box((0, 0, h - 0.141), (w + 0.064, d + 0.064, 0.122), cream)
        for x in row(2, w * 0.584):
            box((x, 0, h / 2), (0.424, 0.511, h), iron)
            box((x, 0, 0.489), (0.618, 0.696, 0.978), c)
            if detail("Under-canopy light strips, steel struts and post guards"):
                for s in sides:
                    beam((x, 0, h - 1.023), (x, s * d * 0.282, h - 0.301), 0.199, steel)
                    box((x, s * d * 0.277, h - 0.309), (w * 0.287, 0.221, 0.079), lamp)


@group(
    "service",
    "valley_filling_station highway_services fast_charge_station transmission_shop tire_service wash_tunnel ranger_motor_pool tow_yard_office",
)
def service(i, name):
    if i in (0, 1, 2):
        w = [6.757, 13.316, 10.174][i]
        d = 5.872
        c = [red, orange, green][i]
        if i != 2:
            with at((0, 3.83, 0)):
                endwall(w, d, 0, 3.797, ivory, 0.689, c)
                if i == 0:
                    hip((0, 0, 3.821), w, d, 1.747, red)
                    chimney((2.42, 1.251, 3.583), 0.637, 1.976, stone)
                else:
                    flat_top((0, 0, 3.812), w, d, c)
                    box((0, -d / 2, 3.322), (w + 0.302, 0.611, 0.598), navy)
                    shutters((4.017, -d / 2, 0), 3.917, 0, 2.975, c=orange)
                door((-0.896, -d / 2, 0.068), 1.383, 2.53, c)
                for x in row(2, w * 0.316):
                    if i == 0 and x < 0:
                        continue
                    light_window(
                        (
                            x - 0.131 if i == 0 else (-4.012 if x < 0 else 1.009),
                            -d / 2 - 0.009,
                            1.716,
                        ),
                        2.307 if i == 0 else (3.263 if x < 0 else 1.491),
                        1.823,
                        c,
                        pane,
                        cross=2,
                    )
                side_windows(w, d, 1.901, 2)
        y = -3.675 if i < 2 else 0
        service_canopy((0, y, 0), w + 1.943, 3.89 + i * 0.591, 4.521, c)
        box((0, y, 0.133), (w + 1.391, 1.533, 0.24), stone, 0.111)
        for j, x in enumerate(row(2 + i, w / (2 + i))):
            if i < 2:
                pump((x, y - 0.377, 0.243), c, i)
            else:
                with at((x, y - 0.346, 0.22)):
                    box((0, 0, 1.125), (0.863, 0.511, 2.232), white, 0.139, k=2)
                    box((0, -0.239, 1.551), (0.687, 0.118, 0.861), teal)
                    poly(
                        [
                            (-0.08, 1.872),
                            (-0.249, 1.486),
                            (-0.04, 1.486),
                            (-0.146, 1.197),
                            (0.223, 1.608),
                            (0.014, 1.608),
                            (0.139, 1.872),
                        ],
                        0.314,
                        0.044,
                        lemon,
                        F,
                    )
                    curl(
                        [
                            (0.398, 0, 1.77),
                            (0.879, -0.414, -0.478),
                            (1.339, -0.753, 0.328),
                            (0.41, -0.251, 1.169),
                        ],
                        0.049,
                        rubber,
                    )
        if i == 2:
            for x in row(8, 1.416):
                for v in row(2, 2.419):
                    box(
                        (x, v, 5.213 + v * 0.177),
                        (1.332, 2.337, 0.104),
                        navy,
                        0.013,
                        (0.171, 0, 0),
                    )
                box((x, 0, 4.969), (0.138, 0.139, 0.521), gun)
        building_socket((0, y - 1.664, 0.015))
        return
    if i == 5:
        box((0, 0, -0.066), (5.09, 11.6, 0.161), gun)
        for s in sides:
            box((s * 2.462, 0, 2.224), (0.188, 11.537, 4.481), aqua)
            box((s * 2.551, 0, 2.586), (0.103, 9.011, 2.039), pane)
            for y in row(6, 1.711):
                box((s * 2.641, y, 2.553), (0.133, 0.093, 2.143), ice)
            x = s * 1.733
            with part("Brush_" + str((s + 1) // 2), (x, -3.92, 2.067)):
                cyl((x, -3.921, 2.181), 0.183, 4.281, iron)
                for j in range(10):
                    cyl(
                        (x, -3.914, 0.497 + 0.373 * j),
                        0.511,
                        0.372,
                        blue if j % 2 else sky,
                    )
        box((0, 0, 4.487), (5.393, 12.121, 0.543), blue)
        if detail(
            "Overhead spinning brush, jet arches, entrance lamps and bubble sign"
        ):
            with part("Roller", (0, -1.303, 3.531)):
                for j, x in enumerate(row(11, 0.353)):
                    cyl((x, -1.303, 3.531), 0.673, 0.357, sky if j % 2 else white, X)
            for s in sides:
                disk((s * 2.341, -6.063, 4.521), 0.166, 0.141, lamp)
            for j, x in enumerate(row(5, 0.477)):
                disk(
                    (x, -6.041, 4.679 + 0.224 * sin(j * 1.996)),
                    0.182 + j * 0.052,
                    0.191,
                    ice,
                )
            for yy in row(3, 2.716):
                box((0, yy, 4.221), (4.799, 0.16, 0.104), steel)
        socket("Entry", (0, -5.916, 0))
        socket("Exit", (0, 5.916, 0))
        note(ground=0)
        return
    n = [1, 1, 1, 2, 1, 1, 3, 1][i]
    w = n * 4.513 + 4.631
    d = 8.267
    endwall(w, d, 0, 5.132, cream if i != 6 else wood, 0.911, slate)
    if i == 6:
        with at((0, 0, 5.182), (0, 0, P / 2)):
            gable(O, d, w, 2.618, green, honey)
        timber(w, d, 5.13)
    else:
        flat_top((0, 0, 5.118), w, d, clay if i != 4 else tire)
    for j in range(n):
        x = -w / 2 + 2.41 + 4.514 * j
        shutters(
            (x, -d / 2, 0.098),
            3.846,
            0,
            4.181,
            c=[red, red, red, teal, orange, blue, pine, red][i],
        )
        socket("Service_" + str(j), (x, -d / 2 - 0.332, 0.074))
    side_windows(w, d, 2.933, 3, 1.599, ivory, pane)
    door((w / 2 - 3.018, -d / 2, 0.127), 1.338, 2.49, teal)
    light_window((w / 2 - 1.172, -d / 2, 1.793), 1.214, 1.421, cream)
    if i == 3:
        with at((w / 2 - 2.27, -d / 2 - 0.183, 4.322)):
            disk(O, 0.781, 0.248, gun, n=12)
            disk((0, -0.153, 0), 0.379, 0.128, ivory, n=10)
            for j in range(10):
                a = T * j / 10
                box(
                    (0.778 * sin(a), 0, 0.778 * cos(a)),
                    (0.27, 0.233, 0.24),
                    gun,
                    0.023,
                    (0, a, 0),
                )
        for x in row(3, 3.615):
            box((x, 0, 5.766), (1.916, 5.052, 0.181), pane, 0.036, (0, 0.314, 0))
            for y0 in row(2, 3.978):
                box((x, y0, 5.479), (0.218, 0.194, 0.619), iron)
    if i == 4:
        ring((0, -1.231, 6.424), 1.404, 0.477, rubber, Y, 32, 12)
        ring((0, -1.528, 6.424), 1.249, 0.171, ivory, Y)
        for j in range(24):
            a = j * T / 24
            box(
                (1.806 * sin(a), -1.228, 6.424 + 1.806 * cos(a)),
                (0.256, 0.729, 0.155),
                tire,
                0.036,
                (0.054, a, 0),
            )
        for j in range(4):
            ring((3.733, -4.703, 0.168 + j * 0.283), 0.489, 0.151, tire)
    if i == 6:
        for x in row(3, 4.48):
            timer_lamp((x - 2.133, -d / 2 - 0.316, 4.771))
        for x in row(2, 5.738):
            cupola((x, 0, 7.534), 1.446, wood)
    if i == 7:
        with at((1.803, -1.011, 5.147)):
            endwall(5.834, 5.852, 0, 2.629, clay, 0.273, cream)
            light_window((0, -2.928, 1.328), 4.792, 1.481, ivory, pane, cross=3)
            flat_top((0, 0, 2.631), 5.881, 5.892, cream)
            cyl((1.454, 0, 4.376), 0.033, 3.697, gun)
            for z in row(4, 0.371):
                cyl((1.454, 0, 5.418 + z), 0.029, 1.051, steel, X)
        arc((1.771, -4.331, 3.741), 0.397, 0.097, gold, P * 0.46, 1.957 * P)
        cyl((1.803, -4.334, 4.643), 0.086, 1.111, brass)
    building_socket((w / 2 - 3.018, -d / 2 - 0.723, 0.067))


def stack(p, r, h, c=clay):
    with at(p):
        cyl((0, 0, h * 0.5), r, h, c, r2=r * 0.693, n=16)
        box((0, 0, h * 0.081), (2.144 * r, 2.144 * r, 0.163 * h), tone(c, 0.791))
        if detail(
            "Chimney collar, courses of warning paint, ash recess and foundation cap"
        ):
            for j in range(3):
                cyl(
                    (0, 0, h * (0.741 + j * 0.099)),
                    r * (0.794 - 0.027 * j),
                    0.053 * h,
                    ivory,
                )
            cyl((0, 0, h), r * 0.778, 0.211, gun)
            cyl((0, 0, h + 0.114), r * 0.633, 0.033, coal)
            cyl((0, 0, h * 0.161), r * 1.33, 0.322, stone, n=8)


def tank(p, r, h, c=sky, cap=chrome, legs=0):
    with at(p):
        cyl((0, 0, legs + h * 0.5), r, h, c, b=0.124, n=24)
        cyl((0, 0, legs + h + 0.312), r + 0.092, 0.738, cap, n=24, r2=r * 0.241)
        if legs:
            for x, y in circle(6):
                cyl((0.82 * x * r, 0.82 * y * r, legs / 2), 0.108, legs, iron)
            cyl((0, 0, legs - 0.411), 0.316, 1.113, c, r2=r * 0.861)
        if detail("Tank straps, inspection lid, drain pipe, placard and valve wheel"):
            for z in (0.057, 0.796, 0.971):
                cyl((0, 0, legs + h * z), r + 0.047, 0.109, gun, n=24)
            cyl((0, 0, legs + h + 0.741), 0.305 * r, 0.171, steel)
            tube(
                [
                    (0, -r * 0.911, legs + 0.927),
                    (0, -r - 0.488, legs + 0.917),
                    (0, -r - 0.462, 0.417),
                    (0, -r - 0.939, 0.427),
                ],
                0.094,
                gun,
            )
            ring((0, -r - 0.538, legs + 0.674), 0.201, 0.043, red, Y)
            box((0, -r, legs + h * 0.616), (0.872 * r, 0.101, 0.763), ivory)
            star((0, -r - 0.061, legs + h * 0.615), 0.317, orange)


def sawtooth(w, d, h, n, c, t):
    for y in row(n, d / n):
        k = d / n
        with at((0, y, h), (0, 0, P / 2)):
            poly([(-k / 2, 0), (-k / 2, 1.91), (k / 2, 0)], 0, w, c, F)
            box(
                (0, 0, 1.018),
                (hypot(1.921, k) + 0.273, w + 0.379, 0.197),
                t,
                0.032,
                (0, atan2(1.91, k), 0),
            )
        if detail("Clerestory glazing and exposed rafters"):
            for x in row(5, w / 5):
                box(
                    (x, y - k * 0.5 - 0.042, h + 0.915), (w * 0.191, 0.139, 1.519), pane
                )
                box((x, y - k * 0.5 - 0.123, h + 0.931), (0.081, 0.143, 1.581), steel)


def crate_bay(p, w, h, c=teal, awning_depth=1.68, trim=gun):
    with at(p):
        shutters(O, w, 0, h, c=c)
        box(
            (0, -awning_depth * 0.433, h + 0.534),
            (w + 0.944, awning_depth, 0.184),
            trim,
            0.041,
            (0.078, 0, 0),
        )
        if detail("Door markers, dock pads, yellow lane markings and stop light"):
            for s in sides:
                box(
                    (s * (w * 0.5 - 0.298), -0.313, 0.19), (0.434, 0.522, 0.377), rubber
                )
                box(
                    (s * (w * 0.5 + 0.177), -0.212, h * 0.773),
                    (0.209, 0.29, 0.658),
                    iron,
                )
                for t in sides:
                    disk(
                        (s * (w * 0.5 + 0.184), -0.362, h * 0.783 + t * 0.158),
                        0.082,
                        0.061,
                        lamp if t > 0 else green,
                    )
                box((s * w * 0.461, -0.796, 0.026), (0.064, 1.043, 0.049), gold)


def pipes(p, d, n, r, c=gun):
    with at(p):
        for j in range(n):
            z = r * 2.491 * j
            tube(
                [
                    (-d * 0.5 + 0.71, 0.267, z - 1.762),
                    (-d * 0.5, -0.154, z - 0.254),
                    (-d * 0.5 + 0.354, -0.251, z),
                    (d * 0.5 - 0.291, -0.251, z),
                    (d * 0.5, -0.251, z - 0.351),
                    (d * 0.5, 0.176, z - 1.642),
                ],
                r,
                c,
            )
            if detail("Pipe unions, hangers and flanges"):
                for x in row(3, d * 0.337):
                    cyl((x, -0.251, z), r * 1.276, 0.134, steel, X)


@group(
    "industry",
    "foundry cider_bottler concrete_works timber_mill textile_mill hydro_house salt_refinery quarry_breaker feed_mill glass_kiln brickworks dairy_creamery",
)
def industry(i, name):
    w, d, h, c, t = [
        (14.6, 12.34, 6.91, clay, slate),
        (9.234, 8.891, 5.537, green, cream),
        (8.751, 7.623, 6.772, gray, red),
        (16.13, 8.156, 4.94, wood, green),
        (14.42, 16.27, 6.18, red, gray),
        (11.46, 7.965, 7.7, stone, blue),
        (9.6, 11.7, 5.2, white, teal),
        (7.636, 8, 9.637, "998578", orange),
        (8.962, 7.973, 8.237, honey, red),
        (13.6, 10.6, 5.84, "c77c56", slate),
        (12.77, 9.7, 5.112, cherry, clay),
        (11.4, 8.27, 6.2, ivory, blue),
    ][i]
    y = -d / 2
    endwall(w, d, 0, h, c, 0.819, gray)
    if i in (0, 4, 9):
        sawtooth(w, d, h, [3, 4, 3][(0, 4, 9).index(i)], c, t)
    elif i in (1, 5, 8, 11):
        gable((0, 0, h), w, d, w * 0.291, t, c)
    elif i in (3, 6, 10):
        with at((0, 0, h), (0, 0, P / 2)):
            gable(O, d, w, 1.821, t, c)
    else:
        flat_top((0, 0, h), w, d, t)
    side_windows(w, d, h * 0.61, min(5, round(d / 3)), h * 0.368, cream, pane)
    for yy in row(4, d / 3 + 0.01):
        for s in sides:
            box((s * w * 0.5, yy, h * 0.5), (0.319, 0.429, h + 0.044), tone(c, 0.811))
    dx = -w * 0.217
    crate_bay((dx, y, 0.124), 4.67 if w > 10 else 3.585, min(4.926, h - 0.964), t)
    door((w * 0.34, y, 0.094), 1.331, 2.384, t, ivory, "lit")
    if i not in (2, 3, 7, 9):
        light_window(
            (w * 0.173, y, h * 0.707),
            w * 0.409,
            min(2.404, h * 0.293),
            cream,
            pane,
            cross=3,
        )
    if i == 0:
        for x in row(2, 3.71):
            stack((x + 3.441, 2.724, 0), 1.399, 15.724, clay)
        pipes((2.781, y, 3.086), 6.73, 2, 0.136, gun)
        for s in sides:
            timer_lamp((-3.251 + 3.401 * s, y - 0.119, 4.918))
    if i == 1:
        box((0, y - 0.212, 5.791), (5.961, 0.92, 0.232), wood)
        for j in (0, 1):
            tank(
                (5.901 + j * 2.569, -1.259, 0),
                1.191,
                4.89 + j * 0.616,
                teal,
                green,
                1.168,
            )
        for x in row(3, 2.031):
            with at((x, y - 0.344, 6.643)):
                bottle((0, 0, -0.872), 0.463, 1.843, green, brass)
    if i == 2:
        for x in row(2, 3.762):
            tank((x, 0, 5.941), 1.722, 5.827, cream, red, 1.771)
        for j in row(2, 0.449):
            beam((0, 0, 9.321 + j), (7.706, 0, 1.038 + j), (0.383, 1.779), iron)
        for q in (0.248, 0.661, 0.91):
            box(
                (q * 7.706, 0, 0.5 * (9.323 - 8.27 * q)),
                (0.368, 1.878, 9.333 - 8.27 * q),
                orange,
            )
        box((4.452, -2.704, 4.767), (1.824, 3.617, 2.183), red)
        light_window((4.467, -4.534, 4.909), 1.569, 1.034, ivory, ice)
    if i == 3:
        for x in row(2, 2.184):
            woodshed((x + 2.012, y - 0.806, 0.051), 2.072)
        with at((1.997, y - 0.296, 3.221)):
            disk(O, 1.046, 0.169, chrome, n=24)
            for j in range(16):
                a = j * T / 16
                box(
                    (1.031 * cos(a), 0, 1.031 * sin(a)),
                    (0.204, 0.138, 0.183),
                    steel,
                    0.017,
                    (0, -a + 0.361, 0),
                )
            disk((0, -0.093, 0), 0.209, 0.109, gun)
        stack((-5.992, 3.618, 0), 0.822, 9.761, gun)
    if i == 4:
        with at((-w * 0.481, y + 0.691, 0)):
            endwall(3.343, 4.119, 0, 11.197, clay, 0.946)
            hip((0, 0, 11.129), 3.431, 4.226, 2.721, teal, 0.04)
            clockface((0, -2.086, 9.337), 1.071)
            for j in range(2):
                light_window((0, -2.067, 3.087 + 3.331 * j), 1.451, 2.551, cream, pane)
        stack((-3.144, 5.666, 0), 1.155, 15.156)
        for j in row(3, 1.483):
            box((j + 2.242, y - 0.154, 1.598), (1.124, 0.454, 1.621), tone(c, 0.832))
    if i == 5:
        for j in row(3, 2.077):
            tube(
                [(j, w * 0.197, 4.411), (j, w * 0.421, 3.133), (j, w * 0.696, 0.514)],
                0.891,
                blue,
                n=14,
            )
        for s in sides:
            box((w * 0.454 * s, y, 3.869), (0.524, 0.577, 7.773), gray)
        disk((0, y - 0.137, h + 1.207), 1.083, 0.181, blue)
        poly(
            [
                (0.312, h + 2.024),
                (-0.626, h + 1.062),
                (-0.161, h + 1.062),
                (-0.311, h + 0.442),
                (0.614, h + 1.431),
                (0.171, h + 1.431),
            ],
            -y + 0.287,
            0.056,
            lemon,
            F,
        )
    if i == 6:
        for j in range(3):
            tank((6.467, 3.891 - j * 3.571, 0), 1.577, 5.76 - j * 0.716, ice, teal)
        pipes((1.201, y, 2.297), 4.341, 3, 0.116, steel)
        for s in sides:
            box((s * 3.068, 0, 6.899), (1.519, 2.795, 0.347), teal)
    if i == 7:
        for s in sides:
            for t0 in sides:
                box((s * 3.741, t0 * 3.89, 4.768), (0.383, 0.392, 9.573), iron)
            for k in range(2):
                beam(
                    (s * 3.672, 3.833, 4.728 * k + 0.114),
                    (s * 3.672, -3.892, 4.728 * (k + 1)),
                    0.321,
                    gold,
                )
        cyl((0, 0, 11.199), 1.854, 3.344, orange, n=8, r2=4.771)
        cyl((0, 0, 12.717), 4.843, 0.321, iron, n=8)
        cyl((0, 0, 12.887), 4.368, 0.094, coal, n=8)
        light_window((0, y, 7.974), 5.912, 1.751, steel, pane, cross=4)
        pipes((2.738, y, 6.311), 1.248, 3, 0.082, brass)
    if i == 8:
        silo((5.758, 1.492, 0), 2.104, 10.221, ivory, red)
        box((-0.273, 0.773, 10.974), (4.591, 4.634, 5.451), wood)
        gable((-0.273, 0.773, 13.652), 4.738, 4.689, 1.707, red, wood)
        light_window((-0.273, -1.551, 12.328), 3.372, 1.724, ivory, pane, cross=3)
        box((3.817, 1.211, 11.371), (4.642, 1.654, 1.644), red)
        rail((3.717, 0.38, 11.998), 4.719, 0.746, gun)
    if i == 9:
        for j in row(2, 3.411):
            with at((j + 1.875, y - 1.296, 0)):
                cyl((0, 0, 2.436), 1.497, 4.847, clay, r2=1.218)
                cyl((0, 0, 5.844), 1.293, 2.179, bark, r2=0.534)
                cyl((0, 0, 7.963), 0.575, 2.177, clay, r2=0.417)
                box((0, -1.43, 1.619), (1.151, 0.184, 1.608), iron)
                disk((0, -1.527, 2.292), 0.572, 0.193, iron)
                disk((0, -1.627, 1.931), 0.431, 0.104, lamp)
                for z in row(3, 1.147):
                    ring((0, 0, z + 3.119), 1.519 - (z + 3.119) * 0.06, 0.062, gun)
    if i == 10:
        for x in row(3, 2.286):
            stack((x + 2.287, 2.793, 0), 1.019, 11.453 - 0.451 * abs(x), red)
        for j in range(5):
            for x in row(4, 1.032):
                box(
                    (x + 0.947, y - 0.901, 0.272 + 0.468 * j),
                    (0.963, 1.629, 0.419),
                    [clay, cherry, red][j % 3],
                )
        for z in row(2, 1.981):
            box((0.914, y - 0.942, 1.368 + z), (4.331, 1.698, 0.114), wood)
    if i == 11:
        tank((6.893, 0, 0), 1.457, 7.131, white, sky)
        for s in sides:
            for j in range(2):
                box(
                    (s * 4.696, y - 0.134, 3.438 + j * 0.561),
                    (1.492, 0.271, 0.243),
                    blue,
                )
        disk((0, y - 0.169, h + 1.347), 1.169, 0.221, blue)
        with at((0, y - 0.283, h + 0.426)):
            bottle(O, 0.383, 1.687, white, red)
    building_socket((dx, y - 1.221, 0.147))


def exhaust(p, w, d, h, c=gray):
    with at(p):
        box((0, 0, h * 0.503), (w, d, h), c)
        if detail("Cooling fan recess, rotor, front vents and condenser feet"):
            cyl((0, 0, h), 0.421 * min(w, d), 0.041, iron)
            for j in range(5):
                with at((0, 0, h + 0.043), (0, 0, j * T / 5)):
                    ell(
                        (0.211 * min(w, d), 0, 0),
                        (0.192 * min(w, d), 0.063 * min(w, d), 0.047),
                        steel,
                        n=8,
                    )
            for z in row(4, h * 0.188):
                box((0, -d / 2, z + h * 0.5), (w * 0.767, 0.103, 0.079), gun)


@group(
    "warehouses",
    "postal_depot dockside_cold_store farmers_cooperative rail_freight_hall air_cargo_hangar container_lockup antiques_warehouse mountain_cache",
)
def warehouses(i, name):
    n = [3, 2, 2, 4, 1, 3, 2, 1][i]
    w = [17.3, 12.65, 11.14, 21.48, 18.68, 8.36, 12.72, 5.447][i]
    d = [10.8, 12.4, 16.2, 13.6, 21.421, 6.21, 12.54, 8.462][i]
    h = [6.73, 6.838, 7.019, 7.691, 8.981, 3.712, 8.827, 5.739][i]
    c = [blue, ice, honey, clay, steel, teal, "c17c61", wood][i]
    t = [navy, teal, green, bark, iron, orange, slate, "e8f1ff"][i]
    y = -d / 2
    if i == 5:
        for j, x in enumerate(row(3, 2.693)):
            with at((x, 0, 0)):
                box((0, 0, 1.508), (2.614, d, 2.929), [sky, green, red][j])
                for s in sides:
                    box(
                        (s * 0.629, y, 1.472),
                        (1.203, 0.119, 2.712),
                        [blue, teal, cherry][j],
                    )
                    cyl((s * 0.437, y - 0.151, 1.491), 0.049, 2.669, steel)
                    if detail(
                        "Container bars, locking levers, stacked corner fittings and corrugated sides"
                    ):
                        for z in (0.224, 2.811):
                            box((s * 1.214, y - 0.038, z), (0.239, 0.216, 0.251), iron)
                            box((s * 0.439, y - 0.161, z), (0.189, 0.198, 0.114), gun)
                        box((s * 0.573, y - 0.236, 1.232), (0.377, 0.128, 0.084), brass)
                        for v in row(11, 0.526):
                            box(
                                (s * 1.311, v, 1.504),
                                (0.105, 0.147, 2.619),
                                tone([sky, green, red][j], 0.866),
                            )
        box((0, 0, 3.145), (8.472, 6.662, 0.284), gun)
        box((0, y - 0.182, 3.552), (3.147, 0.249, 0.757), cream)
        for x in row(3, 0.91):
            disk((x, y - 0.321, 3.567), 0.226, 0.082, t, n=6)
        return
    z = 0 if i in (4, 7) else 1.045
    endwall(w, d, 0, h + z, c, z + 0.07 if z else 0.549, gray)
    if z:
        box((0, y - 0.742, z * 0.5), (w + 0.688, 1.723, z), gray, 0.055)
    if i in (0, 1):
        flat_top((0, 0, h + z), w, d, t)
    if i in (2, 6, 7):
        gable((0, 0, h + z), w, d, w * 0.343, t, c)
    if i == 3:
        for x in row(3, w / 3):
            gable((x, 0, h + z), w / 3, d, 2.281, t, clay, 0.201)
            attic((x, y, h + z + 0.81), 1.082, ivory, 1)
    if i == 4:
        ell((0, 0, h - 0.073), (w * 0.511, d / 2, 3.577), c, q=0.492)
        for v in row(9, d / 8):
            tube(
                [
                    (cos(j * P / 12) * w * 0.51, v, h + 3.683 * sin(j * P / 12))
                    for j in range(13)
                ],
                0.158,
                t,
            )
        for s in sides:
            box((s * w * 0.461, y - 0.061, 4.423), (0.821, 0.516, 8.836), gold)
        shutters((0, y, 0), 15.622, 0, 8.611, 16, navy)
    else:
        for j, x in enumerate(row(n, w / n)):
            crate_bay(
                (x, y, z),
                w / n * 0.706,
                4.318 if i != 7 else 3.642,
                blue if i == 7 else t,
                2.318 if i == 3 else 1.82,
                t,
            )
            socket("Dock_" + str(j + 1), (x, y - 1.092, z + 0.082))
            if z and detail(
                "Bay identifiers, corner bumper strips and dock edge striping"
            ):
                box((x, y - 1.612, z - 0.116), (w / n - 0.159, 0.061, 0.193), gold)
                for p in row(j + 1, 0.326):
                    box((x + p, y - 0.248, z + 5.415), (0.176, 0.111, 0.368), ivory)
        for s in sides:
            for j in row(5, d / 4):
                box((s * w * 0.5, j, h * 0.51 + z), (0.296, 0.294, h), tone(c, 0.81))
    side_windows(w, d, z + h * 0.739, 4 if d > 12 else 3, 1.761, cream, pane)
    if i == 0:
        box((0, y - 0.199, h + 0.319), (w + 0.393, 0.725, 1.223), red)
        box((0, y - 0.624, h + 0.398), (2.168, 0.187, 1.267), ivory)
        for s in sides:
            beam(
                (s * 1.014, y - 0.724, h + 0.916), (0, y - 0.747, h + 0.137), 0.116, red
            )
        for x in row(4, w * 0.242):
            exhaust((x, 1.814, h + z + 0.149), 1.766, 1.884, 1.004)
    if i == 1:
        for j in range(3):
            exhaust(
                (3.061, 0.761 + 3.023 * (j - 1), h + z + 0.223),
                3.433,
                2.51,
                1.643,
                white,
            )
        pipes((0, y, h + 0.071), 9.694, 2, 0.152, steel)
        for j in range(3):
            a = j * P / 3
            beam(
                (-cos(a), y - 0.661, h - 0.076 - sin(a)),
                (cos(a), y - 0.661, h - 0.076 + sin(a)),
                0.222,
                white,
            )
    if i == 2:
        silo((6.899, 1.321, 0), 1.56, 7.681, green, steel)
        attic((0, y, z + h + 1.35), 1.593, wood, 1)
        for s in sides:
            beam(
                (s * 4.781, y - 0.07, h + z + 0.324),
                (0, y - 0.067, z + h + 3.621),
                0.195,
                wood,
            )
    if i == 3:
        for x in row(5, w * 0.248):
            box((x, y - 0.741, z + 2.721), (0.211, 0.222, 5.411), iron)
            timer_lamp((x, y - 1.016, z + 3.109), brass)
        box((0, 0, h + z + 0.181), (w * 0.211, d, 0.142), clay)
    if i == 4:
        for x in row(7, 2.465):
            light_window((x, y - 0.098, h + 1.153), 1.95, 1.013, gun, pane, cross=0)
    if i == 6:
        for x in row(5, 2.367):
            light_window((x, y, h - 0.068), 1.145, 1.621, cream)
        door((0, y, h + z + 0.112), 1.711, 2.364, green, ivory, "plank", 0)
        box((0, y - 1.061, h + z + 2.893), (0.331, 2.371, 0.256), wood)
        with part("Pulley", (0, y - 1.971, 12.531)):
            cyl((0, y - 1.976, 12.521), 0.39, 0.221, iron, X)
            cyl((0, y - 1.976, 10.811), 0.047, 3.731, gun)
            arc((0, y - 1.976, 8.743), 0.266, 0.074, gilt, 0.433 * P, 2 * P)
    if i == 7:
        timber(w, d, h, bark)
        for s in sides:
            timer_lamp((s * 2.299, y - 0.24, 4.259))
        box((0, y - 0.126, h + 0.491), (1.751, 0.274, 0.731), red)
        for t0 in (0, P / 2):
            box((0, y - 0.292, h + 0.469), (0.579, 0.091, 0.181), white, rot=(0, t0, 0))
    building_socket((-0.5 * w + w / (2 * n), y - 1.721, z))


def city_window(p, w, h, c, glaze, div=1):
    """Slim frames for high count windows on blocks."""
    with at(p):
        box((0, -0.041, 0), (w + 0.18, 0.17, h + 0.22), c, 0.024)
        box((0, -0.138, 0), (w, 0.074, h), glaze, 0.014)
        if detail("Facade mullions, window ledge and transom shadows"):
            box((0, -0.121, -h * 0.501), (w + 0.239, 0.252, 0.112), tone(c, 0.863))
            if div:
                box((0, -0.176, 0), (0.082, 0.043, h), c, 0.003)


def flats(p, w, d, n, columns, c, u, bal=0, mask=0):
    with at(p):
        h = 3.052 * n + 0.32
        y = -d / 2
        endwall(w, d, 0, h, c, 0.631, tone(c, 0.794))
        flat_top((0, 0, h), w, d, u)
        for k in range(n):
            z = 1.676 + 3.052 * k
            if k and bal in (2, 3):
                box((0, 0, z - 1.412), (w + 0.267, d + 0.267, 0.271), u)
            for j, x in enumerate(row(columns, w / columns)):
                entry = j == (columns - 1) // 2 and not k
                isbal = k > 0 and (
                    (bal == 1 and (j + k) % 3 == 0)
                    or (bal == 2 and j == columns - 1)
                    or (bal == 3 and k % 2)
                )
                if entry:
                    door((x, y, 0.076), 1.74, 2.475, u, white)
                    box((x, y - 0.459, 2.833), (w / columns * 0.931, 1.272, 0.177), u)
                else:
                    city_window(
                        (x, y, z - 0.27 * isbal),
                        w / columns * 0.563,
                        1.706 + 0.489 * isbal,
                        cream,
                        pane if (j + 3 * k + mask) % 7 else lamp,
                    )
                if isbal:
                    balcony((x, y, z - 1.319), w / columns - 0.336, 0.947, u)
                if (k + j) % 2 == 0:
                    box((x, d / 2 + 0.034, z), (w / columns * 0.47, 0.14, 1.551), pane)
            for s in sides:
                with at((s * w / 2, 0, z), (0, 0, s * P / 2)):
                    for x in row(2, d * 0.451):
                        city_window(
                            (x, 0, 0), min(1.815, d * 0.271), 1.613, white, pane, 0
                        )
        if mask % 2:
            box(
                (-0.173 * w, 1.084, h + 1.354),
                (0.351 * w, 2.671, 2.741),
                tone(c, 0.761),
            )
            flat_top((-0.173 * w, 1.084, h + 2.708), 0.351 * w, 2.761, u)
            door((-0.172 * w, -0.288, h + 0.336), 1.241, 2.117, u, cream, "plain")
        else:
            exhaust((0.237 * w, 0.207 * d, h + 0.215), 1.946, 2.193, 1.043)


@group(
    "apartments",
    "canary_court garden_flats corner_duplex railway_walkup sunshine_tower waterfront_steps twin_tenements brick_lofts skybridge_homes atrium_residence",
)
def apartments(i, name):
    w, d, n, m, c, u, b = [
        (10.83, 7.666, 4, 4, gold, white, 1),
        (8.76, 8.226, 3, 3, peach, green, 3),
        (7.55, 7.872, 2, 3, aqua, navy, 2),
        (12.53, 6.67, 4, 4, clay, wood, 0),
        (8.682, 8.214, 8, 3, cream, orange, 2),
        (11.276, 8.78, 3, 4, ice, teal, 2),
        (7.468, 7.662, 4, 3, stone, ivory, 0),
        (12.84, 10.83, 3, 4, "bb6b50", iron, 1),
        (7.392, 7.844, 5, 3, "e1dbc9", navy, 0),
        (13.946, 8.344, 5, 4, mint, green, 0),
    ][i]
    flats(O, w, d, n, m, c, u, b, i)
    y = -d * 0.5
    h = 3.052 * n + 0.32
    if i == 0:
        for s in sides:
            box((s * w * 0.461, y - 0.162, h * 0.521), (0.284, 0.611, h + 0.633), white)
            disk((s * w * 0.462, y - 0.479, h + 0.256), 0.287, 0.095, brass)
        awning((-w * 0.125, y - 0.236, 2.933), 3.173, 1.573, orange)
    if i == 1:
        for j, x in enumerate(row(4, 1.986)):
            pot((x, -1.911, h + 0.187), 0.611, 0.914, clay)
            ell(
                (x, -1.921, h + 1.667),
                (0.729, 0.646, 0.953 + 0.423 * (j % 2)),
                green if j % 2 else leaf,
            )
        rail((0, y + 0.387, h + 0.173), w - 0.571, c=green)
    if i == 2:
        with at((w * 0.5, y + 0.685, 0)):
            tower(O, 2.315, h + 0.614, ivory, navy, cream, 10)
        hip((0, 0, h), w, d, 1.938, navy)
    if i == 3:
        for k in range(3):
            z = 3.051 * k + 0.329
            box((2.231, y - 0.782, z + 2.844), (5.387, 1.684, 0.151), gun)
            for j in range(10):
                box(
                    (0.379 + 0.396 * j, y - 1.219, z + 0.317 * j),
                    (0.442, 0.869, 0.102),
                    gun,
                )
            beam(
                (0.313, y - 1.73, z + 0.887), (4.161, y - 1.73, z + 3.843), 0.082, iron
            )
            for j in (0, 4, 9):
                box(
                    (0.379 + 0.396 * j, y - 1.729, z + 0.447 + 0.317 * j),
                    (0.074, 0.074, 0.919),
                    iron,
                )
            for s in sides:
                box(
                    (2.218 + s * 2.582, y - 1.466, z + 1.443),
                    (0.122, 0.142, 3.071),
                    iron,
                )
    if i == 4:
        for k in range(3):
            with at((0, 0, h + 1.121 * k)):
                q = 1 - k * 0.241
                box((0, 0, 0.573), (w * q, d * q, 1.117), orange if k == 1 else ivory)
                box((0, -d * q / 2, 0.664), (w * q * 0.876, 0.118, 0.512), pane)
        cyl((0, 0, h + 5.561), 0.106, 4.663, steel)
        ell((0, 0, h + 7.904), 0.192, red)
    if i == 5:
        for k in range(2):
            x = w * 0.5 + 1.75 + k * 3.512
            flats(
                (x, 0.391 * k + 0.563, 0),
                3.537,
                d - 1.146 - k * 0.537,
                2 - k,
                1,
                white,
                teal,
                0,
                0,
            )
            rail((x, -2.588, (2 - k) * 3.052 + 0.577), 3.14, c=teal)
    if i in (6, 8):
        x = w + (1.06 if i == 6 else 5.797)
        flats(
            (x, 1, 0),
            w,
            d,
            3 if i == 6 else 6,
            3,
            cream if i == 6 else sky,
            u,
            1 if i == 6 else 0,
        )
        if i == 6:
            tube(
                [
                    (w * 0.251, -2.611, h + 0.224),
                    (w * 0.788, -2.249, h - 1.521),
                    (x, -2.192, h - 2.887),
                ],
                0.039,
                rubber,
            )
            for j in range(6):
                box(
                    (w * 0.332 + j * 0.926, -2.529 + j * 0.062, h - 0.604 - j * 0.426),
                    (0.774, 0.097, 0.842),
                    [red, white, blue][j % 3],
                )
        else:
            box((x / 2, 0, 10.713), (6.212, 3.088, 2.984), navy)
            for j in row(4, 1.319):
                city_window((x / 2 + j, -1.554, 10.817), 1.022, 1.962, white, pane, 0)
            for s in sides:
                beam(
                    (w * 0.5, -1.41 * s, 6.829), (x / 2, -1.414 * s, 9.297), 0.378, iron
                )
    if i == 7:
        for s in sides:
            chimney((s * w * 0.414, 0.081, h - 0.361), 1.019, 4.252, clay, 2)
            for xx in row(3, 4.364):
                box((xx, s * d * 0.504, h * 0.5), (0.426, 0.382, h), cherry)
        tank((0.841, 1.411, h + 0.211), 1.532, 2.517, oak, gun, 1.281)
    if i == 9:
        box((0, y - 0.566, h * 0.503), (3.576, 1.626, h + 0.461), pane)
        for x in row(4, 1.126):
            box((x, y - 1.396, h * 0.504), (0.099, 0.132, h + 0.542), chrome)
        for j in range(5):
            box((0, y - 1.368, 3.061 * j + 0.1), (3.691, 0.199, 0.127), chrome)
        box((0, y - 1.103, h + 0.258), (4.64, 2.531, 0.261), green)
        door((0, y - 1.433, 0.12), 1.959, 2.527, green, cream)
        for s in sides:
            box((w * 0.475 * s, y - 0.068, h * 0.52), (0.681, 0.673, h + 0.656), green)
    building_socket(
        (0 if i == 9 else -w * 0.5 / m if not m % 2 else 0, y - 1.736, 0.096)
    )


def ocean_door(w, d, h, c, roof=clay):
    endwall(w, d, 0, h, white, 0.383, c)
    hip((0, 0, h), w, d, 1.421, roof, 0.313)
    side_windows(w, d, h * 0.529, 2, 1.148, ivory, pane, c)
    door((0, -d * 0.5, 0.171), 1.322, 2.133, c, cream, "arch")
    for s in sides:
        light_window((s * w * 0.317, -d * 0.5, h * 0.502), 1.041, 1.244, cream, pane, c)


def marina_rail(p, w, h=1):
    with at(p):
        for x in row(4, w / 3):
            cyl((x, 0, 0.5 * h), 0.086, h, white)
            cyl((x, 0, h), 0.114, 0.176, blue)
        for j in row(3, w / 3):
            curl(
                [
                    (j - w / 6, 0, h * 0.821),
                    (j, 0, h * 0.217),
                    (j + w / 6, 0, h * 0.821),
                ],
                0.041,
                honey,
            )


def lifering(p, r):
    with at(p, scale=r):
        ring(O, 0.81, 0.214, red, Y)
        if detail("Life ring canvas wraps and knotted keeper rope"):
            for j in range(4):
                arc(
                    O, 0.811, 0.232, white, j * P / 2 - 0.189, j * P / 2 + 0.189, F, n=5
                )
            ring(O, 1.061, 0.047, honey, Y)


@group(
    "waterfront",
    "fishermans_shack pilot_house harbor_customs sun_bleached_villa beach_cabana boat_shed surf_school pier_hotel lighthouse_keeper net_loft",
)
def coastal(i, name):
    if i == 0:
        box((0, 0, 1.488), (7.391, 7.87, 0.289), wood)
        for s in sides:
            for v in row(4, 2.35):
                cyl((s * 3.431, v, 0.913), 0.168, 2.026, bark)
            beam((s * 3.313, -3.478, 0.069), (-s * 3.313, -3.478, 1.429), 0.133, oak)
        with at((0, 0.681, 1.621)):
            endwall(5.858, 5.579, 0, 3.14, teal, 0.511, oak)
            gable((0, 0, 3.134), 5.966, 5.649, 2.087, gun, teal)
            door((-1.064, -2.814, 0.154), 1.247, 2.194, honey, ivory, "plank")
            light_window((1.315, -2.814, 1.583), 1.527, 1.38)
            side_windows(5.858, 5.579, 1.622, 2)
            lifering((0.041, -3.02, 3.617), 0.449)
        for s in sides:
            marina_rail((s * 2.216, -3.942, 1.587), 2.689)
            with at((s * 3.57, -0.157, 1.585), (0, 0, P / 2)):
                marina_rail(O, 7.392)
        building_socket((0, -3.721, 1.625))
        return
    if i == 1:
        endwall(4.9, 4.641, 0, 4.411, white, 0.636, blue)
        door((0, -2.341, 0.146), 1.332, 2.448, navy)
        side_windows(4.897, 4.658, 2.025, 1)
        box((0, 0, 4.341), (7.133, 6.951, 0.271), teal)
        endwall(5.494, 5.442, 4.479, 2.727, pane, 0.674, white)
        hip((0, 0, 7.26), 6.01, 6.037, 1.439, red, 0.138)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                for x in row(5, 1.351):
                    box((x, -2.743, 6.142), (0.12, 0.129, 2.302), cream)
                rail((0, -3.331, 4.472), 6.658, 0.881, blue, 9)
        cyl((0, 0, 9.142), 0.079, 3.23, gun)
        box((0.549, 0, 10.327), (1.179, 0.087, 0.634), gold)
        lifering((1.656, -2.466, 2.015), 0.567)
        building_socket((0, -2.996, 0.091))
        return
    if i == 2:
        flats(O, 11.697, 7.497, 2, 4, cream, teal)
        porch((-1.415, -3.826, 0.087), 5.882, 2.01, 3.119, white, teal)
        box((3.171, -3.911, 3.228), (3.662, 0.349, 1.613), navy)
        with at((3.195, -4.132, 3.129)):
            ring((0, 0, 0.542), 0.177, 0.051, white, Y)
            cyl(O, 0.067, 1.078, white)
            arc((0, 0, -0.083), 0.516, 0.061, white, P, 2 * P)
        tower((4.937, 0.959, 0), 2.262, 8.24, peach, red, ivory, 8)
        building_socket((-1.419, -6.229, 0.033))
        return
    if i == 3:
        ocean_door(8.866, 6.691, 3.442, blue)
        with at((1.116, 0.57, 3.429)):
            endwall(5.37, 4.915, 0, 3.433, white, 0)
            flat_top((0, 0, 3.451), 5.37, 4.92, ivory)
            balcony((0, -2.44, 0.263), 5.179, 1.099, teal)
            door((0, -2.474, 0.357), 1.481, 2.331, teal, cream, "arch")
            side_windows(5.391, 4.918, 1.94, 1, 1.47, white, pane, teal)
        chimney((-3.291, 1.826, 3.133), 0.797, 2.821, cream)
        awning((0, -3.491, 2.773), 3.167, 1.419, blue)
        building_socket((0, -3.998, 0.134))
        return
    if i == 4:
        box((0, 0, 0.174), (3.242, 4.84, 0.311), wood)
        for j, x in enumerate(row(12, 0.242)):
            box((x, -1.381, 1.674), (0.242, 0.142, 2.753), ice if j % 2 else sky)
        box((0, 0.17, 1.683), (2.899, 3.044, 2.681), ice)
        gable((0, 0.168, 3.056), 2.973, 3.271, 1.21, coral, sky, 0.268, white)
        door((0, -1.457, 0.377), 1.391, 2.177, blue, cream, "plank")
        lifering((0, -1.667, 3.462), 0.32)
        box((0, -2.662, 0.092), (1.797, 0.546, 0.174), oak)
        building_socket((0, -2.261, 0.339))
        return
    if i == 5:
        w, d, h = 8.937, 14.365, 6.681
        for s in sides:
            box((s * w / 2, 0, h * 0.5), (0.278, d, h), blue)
            box((s * w / 2, 0, 0.591), (0.421, d, 1.18), stone)
            box((s * w * 0.421, -d / 2, h * 0.5), (1.444, 0.344, h), blue)
            box((s * w * 0.321, -d / 2, h * 0.5), (0.227, 0.519, h), white)
            for x in row(4, 4.259):
                box((s * 4.422, x, h * 0.5), (0.418, 0.231, h), cream)
        box((0, 7.096, h * 0.5), (w, 0.177, h), teal)
        gable((0, 0, h), w + 0.371, d, 3.078, red, blue)
        box((0, -d / 2, h - 0.444), (w, 0.377, 0.861), blue)
        attic((0, -d / 2, h + 0.918), 1.211, cream, 1)
        side_windows(9.214, d, 3.952, 4, 1.441)
        for s in sides:
            beam((s * 1.679, -8.131, 0), (s * 1.679, 6.996, 0.497), 0.224, gun)
        lifering((3.778, -7.468, 2.114), 0.566)
        building_socket((0, -7.26, 0))
        return
    if i == 6:
        ocean_door(8.361, 5.538, 3.901, teal, orange)
        awning((0, -2.791, 3.231), 8.539, 1.991, coral)
        for j, x in enumerate(row(4, 0.621)):
            with at((x + 2.484, -3.458, 1.388), (0, 0.166, 0)):
                ell(O, (0.318, 0.113, 1.492), [red, sky, gold, green][j])
                ell((0, -0.111, 0), (0.034, 0.02, 1.26), ivory)
                box((0, -0.061, -0.68), (0.539, 0.137, 0.291), white)
        lifering((-1.929, -2.83, 1.321), 0.521)
        building_socket((0, -4.226, 0.161))
        return
    if i == 7:
        flats(O, 14.696, 8.128, 4, 4, peach, white, 2)
        hip((0, 0, 12.587), 14.764, 8.282, 2.73, clay, 0.493)
        awning((-2.186, -4.207, 3.175), 6.769, 1.852, teal)
        for v in row(5, 1.031):
            star((v - 2.213, -4.319, 4.008), 0.39, gilt)
        for s in sides:
            box((s * 7.151, -4.062, 6.197), (0.434, 0.792, 12.651), ivory)
        building_socket((-1.814, -6.109, 0.069))
        return
    if i == 8:
        ocean_door(7.65, 5.87, 3.542, red, slate)
        with at((3.527, 0.472, 0)):
            cyl((0, 0, 3.431), 2.003, 6.914, white, r2=1.546)
            for j in range(2):
                cyl(
                    (0, 0, 2.138 + j * 2.717),
                    1.923 - j * 0.181,
                    1.333,
                    red,
                    r2=1.842 - j * 0.181,
                )
            cyl((0, 0, 6.779), 1.867, 0.278, gun)
            cyl((0, 0, 7.798), 1.278, 1.892, lamp, n=8)
            cyl((0, 0, 8.881), 1.691, 0.927, red, r2=0.422)
            for x, y in circle(8):
                cyl((x * 1.284, y * 1.284, 7.673), 0.077, 1.974, gun)
            ring((0, 0, 7.251), 1.746, 0.051, gun)
            for x, y in circle(10):
                cyl((x * 1.756, y * 1.756, 6.948), 0.036, 0.674, iron)
        chimney((-2.41, 0.739, 3.264), 0.694, 2.976, clay)
        building_socket((0, -3.576, 0.091))
        return
    endwall(7.22, 8.86, 0, 5.98, "648d9c", 0.483)
    gable((0, 0, 5.946), 7.287, 8.919, 2.31, bark, wood)
    barn_door((0, -4.456, 0), 4.229, 3.478, teal)
    balcony((0, -4.409, 3.917), 5.791, 1.237, wood)
    door((0, -4.422, 4.051), 1.413, 2.211, teal)
    side_windows(7.231, 8.868, 3.69, 3)
    for x in row(7, 0.661):
        ell((x, -5.661, 4.711), (0.203, 0.158, 0.221), orange if x == 0 else white)
    building_socket((0, -5.042, 0.114))


def logwalls(w, d, h):
    endwall(w, d, 0, h, wood, 0.618, gray)
    for j in range(round((h - 0.61) / 0.341)):
        z = 0.767 + j * 0.341
        for s in sides:
            q = wood if j % 3 else oak
            cyl((0, s * d / 2, z), 0.193, w + 0.654, q, X, n=9)
            cyl((s * w / 2, 0, z + 0.089), 0.194, d + 0.638, tone(q, 0.918), Y, n=9)
            if detail("Round log ends with lighter sapwood and projecting log courses"):
                for t in sides:
                    disk(
                        (s * w / 2, t * (d / 2 + 0.321), z + 0.089),
                        0.141,
                        0.027,
                        honey,
                        n=9,
                    )


@group(
    "cabins",
    "sleepy_bear_lodge ski_hut timber_watch lookout_a_frame trail_shelter cider_retreat snowbound_chalet river_sauna",
)
def lodges(i, name):
    w, d, h, t = [
        (6.236, 5.641, 3.08, bark),
        (7.852, 5.939, 3.36, white),
        (5.811, 5.472, 3.197, green),
        (7.629, 7.896, 2.643, teal),
        (4.821, 4.316, 3.257, red),
        (7.279, 6.79, 4.278, clay),
        (9.421, 7.521, 5.868, ice),
        (4.615, 5.141, 3.049, green),
    ][i]
    y = -d / 2
    if i == 3:
        poly([(-w / 2, 0), (0, 8.611), (w / 2, 0)], 0, d, wood, F)
        gable(O, w, d, 8.611, t, None, 0.293, oak, 12)
        box((0, y - 0.119, 2.919), (4.716, 0.171, 0.228), cream)
        poly([(-2.181, 3.141), (0, 7.876), (2.181, 3.141)], -y + 0.061, 0.129, pane, F)
        for x in row(3, 0.973):
            box(
                (x, y - 0.133, 5.457 - abs(x)),
                (0.081, 0.086, 4.666 - 2.14 * abs(x)),
                wood,
            )
        door((0, y, 0.071), 1.438, 2.325, orange, cream, "plank")
        chimney((1.928, 2.192, 2.226), 0.796, 4.919, stone)
        building_socket((0, y - 0.433, 0.042))
        return
    z = 4.314 if i == 2 else 0.063
    if i == 2:
        for s in sides:
            for t0 in sides:
                box((s * 2.73, t0 * 2.424, z * 0.5), (0.336, 0.336, z), bark)
                beam(
                    (s * 2.731, t0 * 2.42, 0.284),
                    (-s * 2.731, t0 * 2.42, z - 0.117),
                    0.201,
                    wood,
                )
        box((0, 0, z - 0.109), (7.1, 7.231, 0.231), wood)
        for j in range(18):
            box(
                (-0.711, -3.832 - 0.244 * j, z - 0.194 - j * 0.229),
                (1.792, 0.317, 0.114),
                oak,
            )
        for s in sides:
            beam(
                (-0.71 + s * 0.653, -3.385, z - 0.203),
                (-0.71 + s * 0.653, -8.096, 0.061),
                0.18,
                wood,
            )
        for s in sides:
            with at((s * 3.416, 0, z), (0, 0, P / 2)):
                rail(O, 7.042, 0.888, bark)
    with at((0, 0, z)):
        logwalls(w, d, h)
        gable(
            (0, 0, h),
            w + 0.394,
            d + 0.397,
            w * [0.447, 0.438, 0.304, 0.4, 0.344, 0.352, 0.368, 0.43][i],
            t,
            oak,
            e=0.506,
            trim=bark,
        )
        x = [-1.083, 0, -0.961, 0, 0.631, 0, 0, -0.951][i]
        door(
            (x, y - 0.182, 0.168),
            1.338,
            2.172,
            wood if i == 0 else red if i in (1, 4) else bark,
            cream if i != 0 else honey,
            "arch" if i in (0, 7) else "plank",
        )
        for xx in (
            [-w * 0.29, w * 0.29] if x == 0 else [w * 0.23 if x < 0 else -w * 0.234]
        ):
            light_window(
                (xx, y - 0.219, 1.721),
                1.29,
                1.224,
                bark,
                lamp,
                box_color=red if i == 0 else None,
            )
        for s in sides:
            with at((s * (w / 2 + 0.192), 0, 1.765), (0, 0, s * P / 2)):
                for xx in row(2, d * 0.436):
                    light_window((xx, 0, 0), 1.231, 1.283, bark, lamp)
        if i != 4:
            attic((0, y - 0.196, h + 0.841), 1.19, bark, int(i == 7))
        if i != 2:
            chimney((w * 0.314, 0.937, h - 0.492), 0.929, w * 0.379 + 0.362, stone)
        timer_lamp((x - 1.054, y - 0.221, 2.215))
        if i in (0, 5):
            woodshed((w / 2 + 1.156, y + 0.756, 0.011))
        if i == 0:
            for j in range(3):
                box(
                    (x, y - 0.25 - j * 0.269, 0.149 - 0.059 * j),
                    (1.974 + j * 0.274, 0.396, 0.131),
                    stone,
                )
            for s in sides:
                beam(
                    (s * 2.672, y - 0.338, h + 0.173),
                    (s * 0.614, y - 0.299, h + 2.161),
                    0.156,
                    bark,
                )
        if i in (1, 6):
            porch((0, y - 0.216, 0.017), w * 0.869, 1.736, 2.784, bark, white)
            for s in sides:
                box((0, s * d * 0.22, 0.193), (w + 0.876, 1.924, 0.419), white, 0.193)
                for j in row(9, d / 9):
                    stick(
                        (s * (w / 2 + 0.621), j, h - 0.351),
                        (s * (w / 2 + 0.639), j, h - 0.728 - 0.216 * sin(3 * j)),
                        0.098,
                        ice,
                        0.016,
                        n=7,
                    )
        if i == 5:
            porch((0, y - 0.291, 0.007), 3.918, 1.742, 2.592, wood, t, 1)
        if i == 6:
            balcony((0, y - 0.197, 3.147), w - 0.876, 1.529, wood)
            for xx in row(3, 2.876):
                light_window((xx, y - 0.225, 4.621), 1.693, 1.537, cream, lamp)
        if i == 4:
            for s in sides:
                box((-1.163 + s * 0.829, y - 0.819, 0.417), (0.144, 0.372, 0.847), wood)
            box((-1.164, y - 0.844, 0.917), (2.019, 0.793, 0.141), oak)
        if i == 7:
            with at((1.938, y - 1.579, 0)):
                cyl((0, 0, 0.558), 1.208, 1.117, oak)
                cyl((0, 0, 1.116), 1.083, 0.041, water)
                for j in (0.327, 0.868, 1.114):
                    ring((0, 0, j), 1.209, 0.04, iron)
    building_socket((x, y - 0.751, z + 0.116))


def dish(p, r, c=white, tilt=0.656):
    with at(p):
        cyl((0, 0, r * 0.59), r * 0.151, r * 1.229, steel)
        cyl((0, 0, r * 0.13), r * 0.391, r * 0.262, iron)
        with at((0, 0, r * 1.257), (tilt, 0, 0), r):
            lathe(
                O,
                [
                    (0.061, -0.18),
                    (0.257, -0.116),
                    (0.594, 0.012),
                    (1, 0.284),
                    (0.982, 0.34),
                    (0.619, 0.102),
                    (0.272, -0.028),
                    (0.051, -0.052),
                ],
                c,
                n=24,
            )
            if detail("Reflector rim, three-point receiving feed and focus horn"):
                ring((0, 0, 0.311), 0.971, 0.052, teal)
                for x, y in circle(3):
                    stick((0.943 * x, 0.943 * y, 0.316), (0, 0, 0.836), 0.026, iron)
                cyl((0, 0, 0.799), 0.109, 0.234, red, r2=0.142)


def labpod(p, w, d, h, c=white, glasscolor=pane):
    with at(p):
        box((0, 0, h * 0.5), (w, d, h), c, 0.821, k=3)
        box(
            (0, 0, h * 0.589), (w + 0.057, d + 0.069, h * 0.316), glasscolor, 0.372, k=3
        )
        for x in row(5, w * 0.218):
            box((x, -d * 0.5, h * 0.586), (0.192, 0.277, h * 0.341), steel)
        if detail(
            "Observation band, lower safety rail, corner access panels and roof vents"
        ):
            box((0, 0, h * 0.272), (w + 0.125, d + 0.123, 0.171), teal, 0.079)
            for s in sides:
                box(
                    (s * w * 0.292, -d * 0.5, h * 0.174),
                    (w * 0.154, 0.113, h * 0.104),
                    fog,
                )
            exhaust((-0.197 * w, 0.131 * d, h - 0.012), w * 0.22, d * 0.196, 0.637)


@group(
    "research",
    "observatory satellite_station launch_control weather_laboratory vacuum_chamber specimen_archive",
)
def research(i, name):
    if i == 0:
        cyl((0, 0, 2.588), 5.688, 5.173, ivory, n=24)
        for z in (0.434, 4.688, 5.279):
            cyl((0, 0, z), 5.871, 0.512, navy, n=24)
        with part("Dome", (0, 0, 5.378)):
            lathe(
                (0, 0, 5.393),
                [
                    (5.273 * cos(j * 1.557 / 9), 5.273 * sin(j * 1.557 / 9))
                    for j in range(10)
                ],
                white,
                n=32,
            )
            for x in row(2, 1.616):
                tube(
                    [
                        (x, -5.258 * cos(j * 0.122), 5.397 + 5.251 * sin(j * 0.122))
                        for j in range(20)
                    ],
                    0.143,
                    navy,
                )
            tube(
                [
                    (0, -4.719 * cos(j * 0.124), 5.381 + 4.712 * sin(j * 0.124))
                    for j in range(17)
                ],
                0.655,
                gun,
                n=14,
            )
            with part("Barrel", (0, 0, 5.362)):
                v = V((0, -0.828, 0.569))
                for a, r, h, c in [
                    (5.481, 0.798, 4.338, navy),
                    (7.771, 0.946, 1.309, white),
                    (8.461, 0.764, 0.211, gun),
                    (8.594, 0.661, 0.081, aqua),
                ]:
                    cyl(V((0, 0, 5.362)) + v * a, r, h, c, v)
        for j in range(1, 12):
            with at(rot=(0, 0, j * P / 6)):
                light_window((0, -5.677, 2.741), 1.357, 1.976, white, pane)
        door((0, -5.71, 0.187), 1.817, 2.791, navy)
        building_socket((0, -6.359, 0.042))
    elif i == 1:
        endwall(12.817, 9.174, 0, 3.883, navy, 0.647, white)
        flat_top((0, 0, 3.91), 12.79, 9.147)
        for x in row(2, 6.459):
            with part("Antenna_" + ("L" if x < 0 else "R"), (x, 0, 4.093)):
                dish(
                    (x, 0, 4.093),
                    2.616 if x < 0 else 3.483,
                    white,
                    0.588 if x < 0 else 0.817,
                )
        shutters((2.311, -4.634, 0.127), 4.74, 0, 3.371, c=teal)
        for x in row(2, 2.619):
            light_window((x - 3.192, -4.621, 2.157), 2.242, 1.472, ivory, ice)
        side_windows(12.824, 9.189, 2.334, 3)
        building_socket((2.317, -5.325, 0.113))
    elif i == 2:
        labpod(O, 15.357, 8.101, 5.867)
        labpod((2.127, 0, 5.743), 12.616, 8.834, 4.334, ice)
        box((-4.83, 1, 7.795), (4.107, 5.421, 8.601), gray)
        for j in range(3):
            with at((-5.718 + 0.954 * j, 1.074, 12.117)):
                cyl((0, 0, 2.106 - j * 0.314), 0.092, 4.201 - j * 0.628, iron)
                ell((0, 0, 4.191 - j * 0.628), 0.172, red)
        door((-2.039, -4.177, 0.136), 2.039, 2.871, orange)
        shutters((3.341, -4.147, 0.117), 4.523, 0, 3.877, c=navy)
        dish((3.691, -0.244, 10.012), 1.997)
        building_socket((3.347, -4.887, 0.042))
    elif i == 3:
        endwall(8.063, 8.242, 0, 4.107, blue, 0.861)
        flat_top((0, 0, 4.146), 8.102, 8.251, ice)
        door((0, -4.181, 0.111), 1.532, 2.561, orange)
        for s in sides:
            city_window((s * 2.291, -4.128, 2.174), 2.228, 1.521, cream, pane)
        with at((-0.942, 0.283, 4.302)):
            cyl((0, 0, 0.566), 2.631, 1.133, teal, n=12)
            ell((0, 0, 2.432), 2.885, white, n=12, m=8)
            for a, b in circle(12):
                stick(
                    (2.497 * a, 2.497 * b, 0.817),
                    (2.897 * a, 2.897 * b, 2.412),
                    0.052,
                    fog,
                )
            for z in (1.299, 2.44, 3.574):
                ring((0, 0, z), 2.89 if z == 2.44 else 2.647, 0.044, fog, n=12)
        cyl((3.479, 0.073, 8.633), 0.059, 9.021, gun)
        for x, y in circle(3):
            stick((3.479, 0.073, 12.824), (3.479 + x, 0.074 + y, 12.827), 0.047, steel)
            ell((3.479 + x, 0.074 + y, 12.874), 0.201, red)
        building_socket((0, -4.789, 0.106))
    elif i == 4:
        labpod(O, 8.731, 12.05, 6.891, steel, gun)
        for r, y, c in [
            (3.311, -6.022, navy),
            (2.744, -6.233, iron),
            (2.107, -6.572, sky),
            (1.872, -6.793, pane),
        ]:
            disk((0, y, 3.431), r, 0.521, c, n=24)
        for x, y in circle(14):
            bolt((x * 2.97, -6.373, 3.431 + y * 2.97), 0.17, Y)
        for s in sides:
            tank((s * 5.033, 0.419, 0), 1.481, 6.733, cream, red)
            tube(
                [
                    (s * 5.097, 1, 7.147),
                    (s * 5.099, 1, 8.731),
                    (s * 1.611, 1, 8.731),
                    (s * 1.613, 1, 6.229),
                ],
                0.198,
                gun,
            )
        building_socket((0, -7.374, 0))
    else:
        labpod((0, 0, 0), 11.447, 8.516, 3.953)
        for s in sides:
            cyl((s * 3.684, 0.061, 6.987), 2.441, 6.281, ice, b=0.641)
            for z in (4.726, 8.706, 9.71):
                cyl((s * 3.684, 0.061, z), 2.533, 0.496, teal)
            for a, b in circle(9):
                cyl(
                    (s * 3.684 + a * 2.427, 0.061 + b * 2.427, 6.862),
                    0.092,
                    4.657,
                    steel,
                )
        box((0, 0.084, 7.093), (3.544, 3.043, 2.638), gun)
        shutters((0, -4.309, 0.084), 4.359, 0, 3.126, c=white)
        building_socket((0, -5.072, 0.063))


@group(
    "civic",
    "village_school fire_station town_clinic courthouse post_office public_library",
)
def civic(i, name):
    if i == 1:
        endwall(14.738, 10.728, 0, 6.072, red, 0.733, clay)
        flat_top((0, 0, 6.122), 14.797, 10.761, cream)
        for j, x in enumerate(row(3, 4.607)):
            shutters((x, -5.388, 0.11), 3.873, 0, 4.751, c=cherry)
            for t in row(j + 1, 0.261):
                box((x + t, -5.492, 5.591), (0.154, 0.148, 0.478), ivory)
            socket("Bay_" + str(j), (x, -6.102, 0.095))
        with at((6.903, 1.911, 0)):
            endwall(4.656, 5.739, 0, 11.836, cherry, 0.981)
            hip((0, 0, 11.966), 4.671, 5.778, 2.667, gun, 0.101)
            for z in row(3, 3.261):
                light_window((0, -2.887, 6.632 + z), 2.338, 1.944, ivory, pane)
            side_windows(4.667, 5.743, 7.169, 1, 4.49)
        for j in row(2, 11.016):
            cyl((j, 0, 6.658), 0.413, 0.72, lamp)
        building_socket((0, -6.314, 0.104))
        return
    w = [12.227, 0, 14.845, 15.339, 10.964, 13.483][i]
    d = [8.723, 0, 8.193, 10.611, 8.644, 11.989][i]
    h = [6.668, 0, 6.116, 8.471, 5.86, 8.937][i]
    c = [honey, red, white, ivory, clay, "c98265"][i]
    t = [red, red, teal, "9a8373", navy, teal][i]
    y = -d / 2
    endwall(w, d, 0, h, c, 0.771, stone)
    if i == 2:
        flat_top((0, 0, h), w, d, t)
    elif i == 3:
        with at((0, 0, h), (0, 0, P / 2)):
            gable((0, 0, 0), d, w, 2.537, t, cream)
    else:
        hip((0, 0, h), w, d, 2.361, t)
    side_windows(w, d, h * 0.543, 3, h * 0.463, cream, pane)
    door((0, y, 0.227), 2.116, 2.894, t, ivory, "arch" if i == 5 else "lit")
    for s in sides:
        for x in row(2, w * 0.19):
            xx = s * w * 0.31 + x
            if i == 5:
                light_window((xx, y, h * 0.429), w * 0.129, 4.81, ivory, pane, cross=2)
                disk((xx, y - 0.054, h * 0.429 + 2.364), w * 0.066, 0.133, pane)
                arc((xx, y - 0.143, h * 0.429 + 2.364), w * 0.066, 0.092, ivory)
            else:
                for k in range(2):
                    city_window(
                        (xx, y, h * (0.296 + 0.449 * k)),
                        0.142 * w,
                        0.266 * h,
                        cream,
                        pane,
                    )
    if i == 0:
        porch((0, y, 0), 4.186, 1.668, 4.987, cream, t, 1)
        cupola((0, 0, h + 1.852), 2.682, cream)
        clockface((0, y - 0.151, 4.236), 0.839)
        cyl((-4.83, y - 2.516, 3.854), 0.07, 7.709, chrome)
        box((-4.124, y - 2.516, 7.157), (1.511, 0.077, 0.984), blue)
        star((-4.139, y - 2.561, 7.189), 0.347, white)
    if i == 2:
        box((0, y - 0.124, 4.629), (2.508, 0.522, 2.581), teal)
        for a in (0, P / 2):
            box((0, y - 0.42, 4.621), (0.541, 0.121, 1.874), white, 0.043, (0, a, 0))
        service_canopy((0, y - 2.334, 0), 6.334, 4.444, 3.353, teal)
        for s in sides:
            exhaust((s * 4.614, 0.461, h + 0.197), 3.548, 3.097, 1.787)
    if i == 3:
        for k in range(4):
            box(
                (0, y - 1.493, 0.097 + 0.165 * k),
                (13.143 - k * 0.619, 5.38 - 0.501 * k, 0.181),
                stone,
            )
        for x in row(6, 2.168):
            cyl((x, y - 2.706, 4.126), 0.343, 7.059, white, n=12, r2=0.277)
            for z in (0.711, 7.614):
                box((x, y - 2.706, z), (0.942, 0.524, 0.451), cream)
        gable((0, y - 0.959, 7.73), 12.169, 4.729, 2.677, t, cream)
        disk((0, y - 3.343, 8.691), 0.832, 0.191, gilt)
        door((0, y - 0.165, 0.723), 2.636, 4.464, wood, cream, "plank")
    if i == 4:
        awning((0, y, 3.583), w + 0.224, 1.342, red, 15)
        box((0, y - 0.187, 4.773), (2.618, 0.494, 1.393), navy)
        for s in sides:
            beam((s * 1.266, y - 0.436, 5.356), (0, y - 0.447, 4.563), 0.156, white)
        for x in row(2, 7.814):
            box((x, y - 0.641, 0.813), (0.821, 0.856, 1.647), red, 0.271, k=2)
        for x in row(2, 7.814):
            box((x, y - 1.052, 1.198), (0.461, 0.078, 0.161), coal)
    if i == 5:
        with at((0, y - 0.19, 0)):
            endwall(4.412, 3.477, 0, 8.233, "ae604c", 0.472)
            gable((0, 0, 8.219), 4.947, 3.541, 1.949, teal, cream)
            door((0, -1.749, 0.241), 2.197, 2.951, wood, cream, "arch")
            attic((0, -1.759, 6.053), 2.23, cream, 1)
            shop_icon((0, -2.133, 4.292), 5, 0.659)
        for s in sides:
            chimney((s * w * 0.381, 0.657, h - 1.117), 0.917, 3.699, clay, 2)
    building_socket((0, y - (4.62 if i in (2, 3) else 2.44), 0.132))


@group(
    "architectural_kit",
    "tile_gable slate_hip factory_roof roof_vent dormer_pair brick_chimney chimney_flue bell_cupola exhaust_unit tv_aerial",
)
def top_module(i, name):
    if i == 0:
        gable(O, 6, 6, 2.391, clay, None, 0.331)
        for s in sides:
            cyl((s * 3.281, 0, -0.246), 0.144, 6.823, copper, Y)
    if i == 1:
        hip(O, 7, 5, 2.484, slate, 0.379)
        for s in sides:
            ring((s * 1.283, 0, 2.467), 0.164, 0.071, brass, Y)
    if i == 2:
        box((0, 0, 0), (8, 8, 0.131), gray)
        sawtooth(8, 8, 0, 2, wood, gun)
    if i == 3:
        cyl(O, 0.776, 0.312, gun)
        cyl((0, 0, 0.686), 0.481, 1.361, steel)
        cyl((0, 0, 1.444), 0.812, 0.616, green, r2=0.121)
        if detail("Screened louvers, rain lip and galvanized base"):
            for z in row(5, 0.131):
                cyl((0, 0, 0.812 + z), 0.566, 0.044, gun)
            for x, y in circle(6):
                bolt((0.654 * x, 0.654 * y, 0.168), 0.061, Z)
            ring((0, 0, 1.113), 0.807, 0.071, brass)
    if i == 4:
        for x in row(2, 2.477):
            dormer((x, 0, 0), 2.162, ivory, teal)
        box((0, -1.063, 0.241), (4.927, 0.42, 0.168), wood)
        sill((0, -1.121, 0.479), 4.251, 9, bark, red)
    if i == 5:
        chimney(O, 1.197, 2.817, clay, 3)
        if detail("Staggered corner bricks and offset lead boot"):
            for j in range(8):
                box(
                    (0.409 - j % 2 * 0.069, -0.474, 0.273 + j * 0.231),
                    (0.382 + j % 2 * 0.134, 0.051, 0.17),
                    red,
                )
                box(
                    (0.611, -0.247 + j % 2 * 0.036, 0.273 + j * 0.231),
                    (0.079, 0.396 + j % 2 * 0.071, 0.172),
                    tone(clay, 0.847),
                )
            box((0, 0, 0.086), (1.611, 1.373, 0.114), gun)
    if i == 6:
        tube(
            [(0, 0.832, 0.173), (0, 0.176, 0.171), (0, 0, 0.423), (0, 0, 2.721)],
            0.179,
            iron,
        )
        if detail("Pipe clamps, access cap and cowl"):
            for z in row(3, 0.878):
                cyl((0, 0, 1.525 + z), 0.218, 0.112, steel)
            cyl((0, 0, 2.831), 0.341, 0.336, iron, r2=0.092)
            disk((0, -0.194, 0.221), 0.149, 0.106, steel)
    if i == 7:
        hip((0, 0, 2.281), 2.43, 2.448, 1.223, red, 0.231)
        for s in sides:
            for t in sides:
                box((s * 1.146, t * 1.154, 1.131), (0.197, 0.213, 2.277), white)
        box((0, 0, 0.117), (2.491, 2.481, 0.247), wood)
        box((0, 0, 2.146), (2.43, 0.202, 0.229), bark)
        with part("Bell", (0, 0, 2.131)):
            cyl((0, 0, 1.66), 0.061, 0.949, iron)
            lathe(
                O,
                [
                    (0.871, 0.597),
                    (0.573, 0.796),
                    (0.423, 1.563),
                    (0.231, 1.761),
                    (0.09, 1.776),
                ],
                brass,
            )
            ell((0, 0, 0.568), 0.188, iron)
            ring((0, 0, 0.621), 0.83, 0.08, gilt)
    if i == 8:
        exhaust(O, 2.862, 2.271, 1.339)
        pipes((0, 1.551, 1.113), 1.884, 2, 0.148, copper)
        box((1.056, 1.337, 0.749), (0.742, 0.681, 1.428), gray)
    if i == 9:
        cyl((0, 0, 1.477), 0.041, 2.953, gun)
        cyl((0, 0, 2.781), 0.041, 2.731, steel, Y)
        if detail("Folded dipole, tapered director array and roof plate"):
            for j in range(8):
                cyl((0, -1.268 + 0.361 * j, 2.796), 0.026, 1.058 + 0.183 * j, steel, X)
            box((0, 0, 0.087), (0.472, 0.463, 0.182), iron)
            for s in sides:
                beam((0, 0, 0.62), (s * 0.431, 0, 0.072), 0.068, steel)


@group(
    "entry_kit",
    "double_swing_door arched_entry bay_window shuttered_window porthole_window canvas_awning shopfront garage_shutter marquee french_doors",
)
def front_module(i, name):
    if i == 0:
        for s in sides:
            with part("Panel_" + str((s + 1) // 2), (s * 1.237, 0, 0)):
                box((s * 0.618, 0, 1.337), (1.216, 0.131, 2.678), green)
                light_window((s * 0.614, -0.071, 1.799), 0.921, 1.309, cream, glass)
                box((s * 0.197, -0.154, 0.843), (0.081, 0.151, 0.479), gilt)
        box((0, 0, 2.711), (2.976, 0.276, 0.211), pine)
    if i == 1:
        door(O, 1.331, 2.131, bark, sand, "arch")
        for j in range(11):
            a = (j + 0.5) * P / 11
            box(
                (1.011 * cos(a), 0, 2.171 + 1.011 * sin(a)),
                (0.289, 0.384, 0.436),
                stone if j % 2 else cream,
                0.029,
                (0, P / 2 - a, 0),
            )
        for s in sides:
            for z in row(5, 0.431):
                box((1.014 * s, 0, z + 1.081), (0.438, 0.381, 0.421), stone, 0.033)
    if i == 2:
        bays(O, 3.117, 2.443, teal)
        for s in sides:
            timer_lamp((s * 1.338, -1.033, 1.982))
    if i == 3:
        light_window(O, 1.731, 1.657, ivory, glass, green, 1, pink)
    if i == 4:
        attic(O, 1.542, bark, 1)
        for a, b in circle(10):
            bolt((a * 0.762, -0.201, b * 0.762), 0.047, Y, brass)
        if detail("Sealed rim and hinge tab"):
            ring(O, 0.939, 0.112, brass, Y)
            box((0.931, -0.086, 0), (0.274, 0.171, 0.411), copper)
    if i == 5:
        awning(O, 4.267, 1.834, red, 11)
        tube(
            [
                (-1.976, 0, 0.079),
                (-1.974, -1.788, -0.442),
                (1.974, -1.788, -0.442),
                (1.977, 0, 0.079),
            ],
            0.047,
            gun,
        )
    if i == 6:
        box((0, 0, 3.271), (6, 0.417, 0.642), wine)
        for s in sides:
            light_window((s * 1.954, 0, 1.566), 1.697, 2.369, bark, glass)
            box((s * 1.936, -0.084, 0.228), (2.063, 0.249, 0.447), wine)
            timer_lamp((s * 2.922, 0, 2.661))
        door(O, 1.681, 2.843, red, cream)
    if i == 7:
        shutters(O, 4.38, 0, 3.91, c=orange)
        box((2.931, 0, 1.738), (0.371, 0.246, 0.692), gun)
        for s in sides:
            disk(
                (2.929, -0.149, 1.729 + s * 0.146),
                0.113,
                0.067,
                green if s > 0 else red,
            )
    if i == 8:
        box((0, -0.646, 0), (5.741, 1.458, 0.822), red, 0.138)
        box((0, -1.389, 0), (5.457, 0.107, 0.552), ivory)
        if detail("Theater bulbs, central star and suspension cables"):
            for s in sides:
                for x in row(19, 0.292):
                    ell((x, -1.389, s * 0.346), 0.071, lamp, n=7)
                stick((s * 2.267, -1.233, 0.331), (s * 2.267, 0, 1.661), 0.044, gun)
            star((0, -1.438, 0), 0.314, gold)
    if i == 9:
        for s in sides:
            with part("Glazed_" + str((s + 1) // 2), (s * 1.067, 0, 0)):
                light_window((s * 0.533, 0, 1.327), 1.014, 2.547, cream, glass, cross=1)
                for z in row(3, 0.61):
                    box((s * 0.536, -0.11, z + 1.327), (1.038, 0.088, 0.073), ivory)
                box((s * 0.174, -0.227, 1.109), (0.214, 0.078, 0.071), brass)


@group(
    "exterior_kit",
    "flower_balcony iron_gallery covered_porch timber_stair stone_steps fire_escape loading_dock corner_quoin wall_trellis flower_box",
)
def exterior(i, name):
    if i == 0:
        balcony(O, 4.842, 1.43, oak)
        for x in row(3, 1.562):
            sill((x, -1.641, 0.941), 1.319, 5, green, pink)
    if i == 1:
        balcony(O, 6.294, 1.176, iron)
        for x in row(8, 0.769):
            ring((x, -1.212, 0.622), 0.301, 0.039, brass, Y)
    if i == 2:
        porch(O, 4.864, 2.672, 2.786, white, red, 1)
        for s in sides:
            timer_lamp((s * 2.289, -2.708, 2.166), teal)
    if i == 3:
        for j in range(14):
            box((0, -1.857 + 0.284 * j, 0.241 + j * 0.215), (1.711, 0.332, 0.133), oak)
        for s in sides:
            beam((s * 0.677, -2.037, 0.022), (s * 0.677, 1.982, 3.014), 0.179, wood)
            if detail("Sawtooth wooden tread lips, rail uprights and caps"):
                beam((s * 0.772, -1.908, 1.158), (s * 0.772, 1.896, 4.039), 0.102, bark)
                for j in (0, 4, 9, 13):
                    box(
                        (s * 0.774, -1.857 + 0.284 * j, 0.691 + 0.215 * j),
                        (0.101, 0.104, 1.054),
                        wood,
                    )
    if i == 4:
        for j in range(6):
            k = 2.421 - j * 0.367
            box((0, 1.227 - k * 0.5, 0.109 + j * 0.206), (3.246, k, 0.218), stone)
            if detail("Bullnose edges and dressed flanking stones"):
                box((0, 1.212 - k, 0.159 + j * 0.206), (3.246, 0.119, 0.127), cream)
                for s in sides:
                    box(
                        (s * 1.777, 1.392 - k, 0.388 + j * 0.14),
                        (0.362, 0.376, 0.773 + 0.138 * j),
                        gray,
                    )
    if i == 5:
        balcony((0, 0, 3.076), 5.143, 1.951, iron)
        for j in range(13):
            box(
                (-2.281 + 0.338 * j, -1.336, 0.179 + j * 0.23),
                (0.374, 1.147, 0.134),
                gun,
            )
        for s in sides:
            beam(
                (-2.345, -1.341 + s * 0.483, 0.086),
                (2.099, -1.341 + s * 0.483, 3.034),
                0.12,
                iron,
            )
            beam(
                (-2.341, -1.332 + s * 0.524, 1.113),
                (2.118, -1.332 + s * 0.524, 4.151),
                0.083,
                iron,
            )
            for k in row(5, 0.991):
                box(
                    (k - 0.132, -1.338 + s * 0.534, 2.134 + k * 0.673),
                    (0.083, 0.073, 1.07),
                    gun,
                )
    if i == 6:
        box((0, 0, 0.576), (5.741, 2.812, 1.152), gray)
        for s in sides:
            box((s * 1.734, -1.451, 0.891), (0.459, 0.313, 0.633), tire)
        if detail(
            "Caution stripe, tread plate, wheel guides, bollards and rebound pads"
        ):
            for x in row(14, 0.371):
                box(
                    (x, -1.421, 1.041),
                    (0.171, 0.027, 0.164),
                    gold,
                    0.009,
                    (0, 0.412, 0),
                )
            box((0, -0.469, 1.158), (2.384, 1.714, 0.074), gun)
            for s in sides:
                box((s * 1.136, -0.468, 1.207), (0.072, 1.71, 0.049), gold)
                cyl((s * 2.548, -1.246, 1.558), 0.123, 0.891, orange)
    if i == 7:
        for j in range(10):
            box(
                (0, 0, 0.184 + j * 0.371),
                (0.484 + 0.289 * (j % 2), 0.496 + 0.281 * ((j + 1) % 2), 0.366),
                stone if j % 2 else cream,
                0.037,
            )
        if detail("Capstone, projecting plinth and anchor dogs"):
            for z in (0.107, 3.759):
                box((0, 0, z), (0.926, 0.941, 0.216), ivory)
            for z in row(3, 0.742):
                bolt((0.059, -0.401, z + 1.669), 0.069, F, gun)
    if i == 8:
        trellis(O, 2.331, 3.141)
        for s in sides:
            box((s * 1.19, 0, 1.614), (0.127, 0.131, 3.228), wood)
    if i == 9:
        sill(O, 2.113, 8, teal, coral)
        for x in row(3, 0.819):
            beam((x, 0, -0.647), (x, -0.316, -0.227), 0.112, gun)
