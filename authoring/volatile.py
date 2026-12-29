"""Town fair freight, salvage, glassware and oddball special handling."""

from forms import *
from fieldwork import skid, beech, chestnut, walnut
from plant import baseplate, instrument, saffron, petrol, kiln, jade, putty, handwheel
from icing import web

vermilion = "d7352c"
midnight = "193958"
regatta = "197c9f"
bunting = "fbbd38"


def carnival_motif(p, r, c):
    with at(p, scale=r):
        star(O, 0.284, c, 0.048, points=6, ratio=0.39)
        for t in range(11):
            with at(rot=(0, t * T / 11, 0)):
                stick(
                    (0, 0, 0.383),
                    (0.015, 0, 0.72 + 0.121 * (t % 2)),
                    0.051,
                    c,
                    0.017,
                    n=5,
                )
                ell((0.019, 0, 0.862 + 0.091 * (t % 2)), 0.052, c, n=6, m=4)


def rockets():
    # Re-used fruit box, turned on its end to make the painted front board.
    w, d = 1.31, 0.922
    planks((0, 0, 0.028), (w, d, 0.056), board("a25235"), 6)
    for s in sides:
        for t in sides:
            box(
                (0.593 * s, 0.392 * t, 0.261),
                (0.079, 0.084, 0.519),
                board(beech),
                0.008,
            )
        for j, z in enumerate([0.12, 0.285, 0.451]):
            box(
                (0, 0.446 * s, z),
                (w, 0.047, 0.151),
                board([midnight, regatta, midnight][j]),
                0.009,
            )
            box(
                (s * 0.64, 0, z),
                (0.044, 0.866, 0.151),
                board(["aa4532", "bd533a", "973c2e"][j]),
                0.008,
            )
        for t in sides:
            box((0.59 * s, 0.473 * t, 0.27), (0.066, 0.014, 0.516), brass, 0.004)
            for z in [0.079, 0.461]:
                bolt((0.59 * s, 0.485 * t, z), 0.016, Y)
        with at((0, 0.471 * s, 0.276), rot=(0, 0, P if s > 0 else 0)):
            flat_panel(O, 0.696, 0.413, 0.014, 0.059, cream)
            flat_panel((0, -0.009, 0), 0.634, 0.371, 0.013, 0.048, vermilion)
            carnival_motif((0, -0.018, 0), 0.163, ivory)
            for t in sides:
                for j in range(2):
                    star(
                        (t * (0.198 + j * 0.071), -0.018, 0.013 - 0.031 * j),
                        0.043 - 0.017 * j,
                        bunting,
                        0.011,
                    )
    for x in [-0.195, 0.195]:
        box((x, 0, 0.239), (0.026, 0.86, 0.392), board("be8346"), 0.004)
    box((0, 0, 0.242), (1.282, 0.028, 0.39), board("be8346"), 0.004)
    for j, (c, h, cap) in enumerate(
        [
            (regatta, 1.278, vermilion),
            (vermilion, 1.136, bunting),
            (bunting, 1.37, vermilion),
            (vermilion, 1.414, regatta),
            (midnight, 1.607, vermilion),
            (regatta, 1.258, bunting),
        ]
    ):
        x, y = (j % 3 - 1) * 0.369, (j // 3 - 0.5) * 0.382
        with at((x, y, 0.053), rot=(0, 0, 0.21 * sin(j * 2))):
            r = 0.137 if j % 2 else 0.144
            cyl((0, 0, 0.165), 0.034, 0.33, board(beech), n=9)
            turned(
                O,
                [(r * 0.78, 0.208), (r, 0.223), (r, h - 0.306), (r * 0.92, h - 0.287)],
                c,
                24,
            )
            for z0, b in [(0.39, 0.052), (0.445, 0.015), (h - 0.361, 0.024)]:
                cyl((0, 0, z0), r + 0.003, b, cream, n=24)
            # Stripes are laid around the barrel of the printed paper jacket.
            for i in range(3):
                a = i * T / 3
                strip(
                    [
                        (
                            (r + 0.002) * cos(a + q),
                            (r + 0.002) * sin(a + q),
                            0.51 + (h - 0.932) * q / 3.629,
                        )
                        for q in [k * 0.18145 for k in range(21)]
                    ],
                    0.043,
                    0.006,
                    ivory,
                    right=Z,
                )
            lathe(
                O,
                [
                    (0.153, h - 0.316),
                    (0.173, h - 0.294),
                    (0.168, h - 0.273),
                    (0.024, h - 0.014),
                    (0.012, h),
                ],
                gloss(cap),
                24,
            )
            ring((0, 0, h - 0.287), 0.171, 0.009, cream, k=5)
    edit(
        "Built a painted fairground crate with six divided cells and a gilt fireburst. Wound contrasting paper spirals under nested, rounded cones and staggered their heights so the bundle reads from behind the truck"
    )


def snap(p, t):
    with at(p, rot=(0, t, 0)):
        box(O, (0.149, 0.038, 0.178), rubber, 0.01)
        for s in sides:
            box((s * 0.067, -0.011, 0), (0.019, 0.062, 0.159), brass, 0.008)
            cyl((0, -0.026, s * 0.065), 0.017, 0.169, gilt, X, n=12)
            bolt((s * 0.084, -0.026, -0.065), 0.014, X, chrome)
        cyl((0, -0.031, -0.012), 0.021, 0.104, steel, X, n=12)
        strip(
            [(0, -0.049, -0.016), (0, -0.048, -0.058), (0, -0.04, -0.125)],
            0.085,
            0.011,
            web,
        )


def magnet():
    # Round both corners of the painted casting along the entire U bend.
    rad = 0.482
    height = 0.839
    rows = []
    path = [(P, 1.34 - height), (P, 0.411), (P, 0.297), (P, 0.155)]
    path += [(P + k * P / 40, 0) for k in range(41)]
    path += [(T, e) for e in [0.155, 0.297, 0.411, 1.34 - height]]
    for a, h in path:
        rows.append(
            [
                ((rad + x) * cos(a), y, height + (rad + x) * sin(a) + h)
                for x, y in rim(0.482, 0.426, 0.082, 7)
            ]
        )
    skin(rows, gloss("d62825"))
    # A bowed timber saddle takes the curved weight.
    planks((0, 0, 0.067), (1.506, 0.895, 0.134), board("bf824a"), 5, False, 0.006)
    for s in sides:
        with at(scale=(s, 1, 1)):
            profile = [(0.06, 0.118), (0.614, 0.118), (0.591, 0.391)] + [
                (0.723 * sin(a), height - 0.723 * cos(a))
                for a in [0.883 - 0.082 * k for k in range(10)]
            ]
            poly(profile, 0, 0.554, board(walnut), F)
            for y in [-0.288, 0.288]:
                bolt((0.49, y, 0.228), 0.028, Y, gun)
            x = 0.482
            press(
                (x, 0, 1.302),
                [
                    (0, 0.481, 0.421, 0.082),
                    (0.013, 0.494, 0.438, 0.081),
                    (0.034, 0.497, 0.444, 0.085),
                    (0.347, 0.497, 0.444, 0.082),
                    (0.371, 0.476, 0.421, 0.072),
                    (0.382, 0.436, 0.39, 0.063),
                ],
                "Hc7ced3",
                n=7,
            )
            gasket((x, 0, 1.337), 0.491, 0.431, 0.08, 0.009, steel, Z)
            socket("Strap_R" if s > 0 else "Strap_L", (0.183, 0, 0.681))
            socket("Pole_R" if s > 0 else "Pole_L", (x, 0, 1.685))
    with part("Harness"):
        for s in sides:
            with at(scale=(s, 1, 1)):
                # The inside edge of this strap follows the compound rounding of the casting.
                strip_path = [
                    (0.529, -0.413, 0.076),
                    (0.452, -0.356, 0.229),
                    (0.294, -0.254, 0.5),
                    (0.254, -0.232, 0.594),
                    (0.236, -0.221, 0.631),
                    (0.18, -0.21, 0.68),
                    (0.18, -0.194, 0.68),
                    (0.18, -0.171, 0.68),
                    (0.18, -0.145, 0.68),
                    (0.18, -0.131, 0.68),
                ]
                strap = strip_path + [(x, -y, z) for x, y, z in strip_path[::-1]]

                # Keep the exit tangent continuous into the buckle.
                def tie(pt, dx, dz):
                    if abs(pt[1]) >= 0.216:
                        x, y, z = pt
                        return (
                            x + dx * 0.806 + dz * 0.51,
                            y + copysign(dz, y),
                            z + dx * 0.601 + dz * 0.13,
                        )
                    y = pt[1]
                    a = asin(0.18 / 0.241) + dx / 0.241
                    fillet = 0.082 - sqrt(
                        max(0, 0.082**2 - max(0, abs(y) - 0.131) ** 2)
                    )
                    radius = 0.233 + fillet - dz
                    return (radius * sin(a), y, height - radius * cos(a))

                section = [((i - 3) * 0.018, 0.007) for i in range(7)]
                section += [(x, -0.007) for x, y in section[::-1]]
                skin(
                    [[tie(p, dx, dz) for dx, dz in section] for p in strap],
                    web,
                    flat=True,
                )
                for dx in [-0.046, 0.046]:
                    tube([tie(p, dx, 0.008) for p in strap], 0.0035, bunting, n=5)
                snap((0.379, -0.322, 0.354), -0.51)
                for t in sides:
                    box((0.529, t * 0.425, 0.091), (0.148, 0.076, 0.091), gun, 0.009)
                    for dx in [-0.048, 0.048]:
                        bolt((0.529 + dx, t * 0.465, 0.091), 0.011, Y)
    with part("Skillet", (-0.472, -0.221, 1.501)):
        with at((-0.472, -0.22, 1.501), rot=(P / 2, 0, 0)):
            with at(rot=(0, 0, 0.831)):
                lathe(
                    O,
                    [
                        (0.124, 0),
                        (0.156, 0.006),
                        (0.172, 0.031),
                        (0.193, 0.088),
                        (0.187, 0.099),
                        (0.17, 0.094),
                        (0.148, 0.035),
                        (0.127, 0.023),
                    ],
                    iron,
                    28,
                )
                ring((0, 0, 0.095), 0.183, 0.009, steel, k=6)
                box((0.211, 0, 0.061), (0.131, 0.066, 0.025), iron, 0.011)
                flat_panel((0.358, 0, 0.072), 0.263, 0.068, 0.037, 0.032, rubber, Z)
                disk((0.447, 0, 0.091), 0.017, 0.009, gun, Z, n=8)
                for y in [-0.019, 0.019]:
                    disk((0.163, y, 0.051), 0.01, 0.024, steel, X, n=8)
    with part("Spoon", (0.511, -0.222, 1.48)):
        with at((0.511, -0.235, 1.48), rot=(0, 0.193, 0)):
            ell(O, (0.073, 0.036, 0.099), "Hdee6ed", n=15)
            tube(
                [
                    (0, -0.009, -0.08),
                    (0, 0.01, -0.155),
                    (0, 0.006, -0.309),
                    (-0.01, 0.001, -0.431),
                ],
                [0.018, 0.011, 0.015, 0.023],
                chrome,
                10,
            )
            ell((-0.009, 0.003, -0.416), (0.027, 0.018, 0.069), chrome, n=10)
    for key in ["Skillet", "Spoon"]:
        focus(key, "Lift from the steel pole for the clean display version.")
    note(presentation_yaw=180, load="magnetic", fits="0001", travel_part="Harness")
    edit(
        "Bent a continuous, bevelled enamel horseshoe between brushed pole shoes. Cut curved timber cheeks for the saddle, led twin ratchets across the inside bend and stuck a loose pan and spoon to the poles"
    )


def bottles():
    # A low rack, broad enough to take the same fork pitch as the workshop.
    baseplate(1.364, 0.749, petrol)
    for s in sides:
        x = s * 0.637
        box((x, 0, 0.749), (0.056, 0.638, 1.151), petrol, 0.013)
        for z in [0.292, 0.959]:
            for t in sides:
                box((0, 0.199 * t, z), (1.301, 0.043, 0.098), petrol, 0.008)
                bolt((x, 0.226 * t, z), 0.019, Y, brass)
        with at((x, 0, 1.394), rot=SIDE):
            loop = list(rim(0.634, 0.157, 0.045))
            cutout(loop, [list(rim(0.334, 0.073, 0.035))], 0.055, saffron)
        for y in [-0.278, 0.278]:
            box((x, y, 0.76), (0.069, 0.059, 1.152), petrol, 0.009)
    for j, x in enumerate(row(4, 0.301)):
        c = [jade, vermilion, "396da2", jade][j]
        with at((x, 0, 0.173)):
            lathe(
                O,
                [
                    (0.112, 0),
                    (0.133, 0.019),
                    (0.139, 0.075),
                    (0.137, 1.057),
                    (0.127, 1.131),
                    (0.101, 1.175),
                    (0.049, 1.222),
                ],
                gloss(c),
                20,
            )
            for z in [0.04, 0.888]:
                cyl((0, 0, z), 0.142, 0.038, rubber, n=20)
            lathe(
                O,
                [(0.136, 1.081), (0.129, 1.136), (0.104, 1.181), (0.05, 1.223)],
                [ivory, gold, ivory, ivory][j],
                20,
            )
            disk((0, 0, 1.225), 0.063, 0.042, gun, Z, n=12)
            cyl((0, 0, 1.294), 0.03, 0.101, brass, n=10)
            cyl((0, 0, 1.297), 0.029, 0.127, brass, Y, n=10)
            disk((0, 0, 1.348), 0.056, 0.027, cherry, Z, n=10)
            bolt((0, 0, 1.361), 0.012, Z, steel)
            for t in sides:
                tube(
                    [
                        (0.105 * t, 0, 1.157),
                        (0.117 * t, 0, 1.349),
                        (0.084 * t, 0, 1.403),
                        (0, 0, 1.421),
                    ],
                    0.018,
                    iron,
                    9,
                )
            cyl((0, 0, 0.605), 0.139, 0.155, cream, n=20)
            digits((0, -0.139, 0.605), "0" + str(j + 1), 0.071, midnight)
            for t in sides:
                for z in [0.112, 0.787]:
                    box((0, 0.158 * t, z), (0.121, 0.055, 0.077), rubber, 0.007)
    for y in [-0.158, 0.158]:
        for x in [-0.571, -0.15, 0.15, 0.571]:
            box((x, y, 0.575), (0.051, 0.048, 0.641), gun, 0.008)
    edit(
        "Folded pierced lifting ears over a forkable rack with padded rails. Colour-coded the shoulders of four numbered bottles and curled dark guards over each brass stop and red handwheel"
    )


def skull(p, scale=1):
    with at(p, scale=scale):
        flat_panel(O, 0.356, 0.356, 0.024, 0.022, midnight)
        for t in sides:
            stick((-0.116, 0, t * 0.093), (0.116, 0, -t * 0.093), 0.015, ivory, n=7)
            for s in sides:
                for shift in [-0.009, 0.009]:
                    ell((s * 0.124, -0.003, -0.101 * t * s + shift), 0.018, ivory, n=7)
        ell((0, -0.009, 0.017), (0.082, 0.035, 0.082), white, n=15, m=10, q=0.77)
        for s in sides:
            ell(
                (s * 0.036, -0.044, 0.016),
                (0.023, 0.009, 0.026),
                midnight,
                (0, 0.276 * s, 0),
                n=10,
            )
        poly(
            [(-0.013, -0.027), (0, -0.004), (0.013, -0.027)], 0.046, 0.009, midnight, F
        )
        for k in [-1, 0, 1]:
            box((0.025 * k, -0.032, -0.059), (0.02, 0.014, 0.047), white, 0.006)


def hot_drum():
    # A punched lid with one bung and a pool of phosphorescent goo.
    lathe(
        O,
        [
            (0.396, 0.019),
            (0.436, 0.033),
            (0.452, 0.082),
            (0.448, 1.178),
            (0.413, 1.206),
        ],
        "e8a90f",
        32,
    )
    for h in [0.035, 0.371, 0.843, 1.194]:
        lathe(
            (0, 0, h),
            [
                (0.423, -0.033),
                (0.461, -0.033),
                (0.474, -0.021),
                (0.474, 0.019),
                (0.463, 0.032),
                (0.425, 0.032),
            ],
            iron,
            32,
            closed=True,
        )
    for h in [0.425, 0.788]:
        lathe(
            (0, 0, h),
            [(0.446, -0.011), (0.457, -0.011), (0.457, 0.011), (0.446, 0.011)],
            ivory,
            32,
        )
    for s in sides:
        with at((0, s * 0.451, 0.608), rot=(0, 0, P if s > 0 else 0)):
            skull(O, 0.893)
            for x in [-0.124, 0.124]:
                for z in [-0.124, 0.124]:
                    disk((x, -0.01, z), 0.009, 0.012, steel, n=7)
    lathe(
        O,
        [
            (0.041, 1.202),
            (0.441, 1.202),
            (0.454, 1.226),
            (0.443, 1.242),
            (0.406, 1.244),
            (0.389, 1.222),
            (0.054, 1.218),
        ],
        gun,
        36,
    )
    disk((-0.231, 0.157, 1.24), 0.091, 0.051, brass, Z, n=8)
    disk((-0.231, 0.157, 1.264), 0.067, 0.021, iron, Z, n=12)
    box((-0.231, 0.157, 1.278), (0.094, 0.026, 0.023), steel, 0.005)
    syrup = "Aa3eb21"
    with at(rot=(0, 0, -0.797)):
        turned(
            (0.221, 0, 1.221),
            [(0.171, 0), (0.195, 0.015), (0.177, 0.041), (0.104, 0.061)],
            syrup,
            24,
            lambda a, r, z, j: (r * cos(a), r * sin(a) * 1.325, z + 0.009 * sin(3 * a)),
        )
        for j, (a, z, r) in enumerate(
            [
                (-0.563, 0.994, 0.035),
                (-0.252, 0.885, 0.068),
                (-0.066, 0.772, 0.032),
                (0.249, 0.621, 0.063),
                (0.502, 1.06, 0.023),
            ]
        ):
            with at(rot=(0, 0, a)):
                tube(
                    [
                        (0.266, 0, 1.247),
                        (0.378, 0, 1.254),
                        (0.416, 0, 1.258),
                        (0.45, 0, 1.249),
                        (0.468, 0, 1.213),
                        (0.454, 0, 1.121),
                        (0.449, 0, z),
                    ],
                    [r * 0.87, r, r, r, r * 0.93, r * 0.79, r * 0.55],
                    syrup,
                    n=10,
                )
                ell((0.454, 0, z), (r * 0.704, r * 0.811, r * 1.021), syrup, n=12)
        for j in range(9):
            q = j * 2.39
            ell(
                (0.201 + 0.117 * cos(q), 0.103 * sin(q), 1.258 + 0.01 * cos(q)),
                0.032 + 0.02 * (0.5 + 0.5 * cos(4 * q)),
                gloss("d6fa49"),
                n=9,
            )
        disk((0.249, 0, 1.262), 0.087, 0.053, iron, Z, n=9)
        ring((0.249, 0, 1.293), 0.078, 0.013, brass, k=6)
        ell((0.249, 0, 1.289), (0.076, 0.073, 0.064), syrup, n=12)
    edit(
        "Rolled four return beads into an amber salvage drum, riveted a crossbones plate on each face and broke the crust of luminous foam at a missing bung so it spills down one shoulder"
    )


def charge_pack():
    baseplate(1.444, 0.914, iron)
    for s in sides:
        x = 0.671 * s
        with at((x, 0, 0.688), SIDE):
            cutout(
                list(rim(0.801, 1.036, 0.038)),
                [[(a, b + 0.421) for a, b in rim(0.361, 0.092, 0.03)]],
                0.053,
                gun,
            )
        for z in [0.244, 0.874]:
            for y in [-0.372, 0.372]:
                box((0, y, z), (1.375, 0.054, 0.098), gun, 0.011)
                bolt((x, y + copysign(0.033, y), z), 0.022, Y)
    for j, x in enumerate(row(4, 0.307)):
        with at((x, 0, 0.175)):
            box((0, 0, 0.339), (0.296, 0.679, 0.69), "214762", 0.034, k=2)
            press(
                O,
                [
                    (0.582, 0.296, 0.673, 0.037),
                    (0.605, 0.304, 0.694, 0.032),
                    (0.635, 0.301, 0.695, 0.031),
                ],
                midnight,
            )
            box((0, 0, 0.698), (0.303, 0.696, 0.076), rubber, 0.018)
            sgn = (-1) ** j
            for s in sides:
                y = 0.253 * s
                cyl((0, y, 0.753), 0.061, 0.073, vermilion if sgn == s else coal, n=14)
                lathe(
                    (0, y, 0.776),
                    [(0.049, 0), (0.046, 0.046), (0.029, 0.074)],
                    brass,
                    10,
                )
                for k in [-1, 1]:
                    box(
                        (0.083 * k, 0.118 * s, 0.736),
                        (0.016, 0.079, 0.011),
                        steel,
                        0.002,
                    )
            for i, y in enumerate([-0.111, 0, 0.111]):
                cyl((0, y, 0.751), 0.04, 0.038, gun, n=10)
                box((0, y, 0.778), (0.067, 0.017, 0.022), ivory, 0.004)
            for y in [-0.34, 0.34]:
                flat_panel((0, y, 0.389), 0.223, 0.194, 0.012, 0.015, cream)
                with at((0, y * 1.023, 0.389), rot=(0, 0, P if y > 0 else 0)):
                    digits((0, -0.002, 0.033), str(48 + 6 * j), 0.079, midnight)
                    for k in range(3):
                        box(
                            (0, -0.002, -0.024 - 0.018 * k),
                            (0.074 + 0.023 * k, 0.004, 0.006),
                            petrol,
                            0.001,
                        )
    for j in range(3):
        s = (-1) ** j
        with at((-0.307 + 0.307 * j, -0.253 * s, 0.999)):
            tube(
                [
                    (-0.153, 0, 0),
                    (-0.148, 0, 0.066),
                    (-0.111, 0, 0.111),
                    (-0.063, 0, 0.127),
                    (0.063, 0, 0.127),
                    (0.111, 0, 0.111),
                    (0.148, 0, 0.066),
                    (0.153, 0, 0),
                ],
                0.029,
                red if j == 1 else rubber,
                n=9,
            )
            for t in sides:
                cyl((t * 0.153, 0, 0.011), 0.037, 0.038, copper, n=10)
    for t in sides:
        with at((t * 0.46, 0.253, 1.007), scale=(t, 1, 1)):
            tube(
                [
                    (0, 0, 0),
                    (0, 0, 0.081),
                    (0.027, 0.044, 0.119),
                    (0.083, 0.16, 0.117),
                    (0.093, 0.176, 0.053),
                    (0.094, 0.177, -0.228),
                    (0.096, 0.147, -0.269),
                    (0.101, 0.13, -0.28),
                ],
                0.026,
                cherry if t < 0 else rubber,
                n=9,
            )
            disk((0.101, 0.131, -0.28), 0.048, 0.062, brass, n=10)
    box((0, -0.408, 0.559), (0.408, 0.034, 0.561), midnight, 0.015)
    with at((0, -0.431, 0.559), rot=(0, P / 4, 0)):
        flat_panel(O, 0.326, 0.326, 0.017, 0.023, gold)
    poly(
        [
            (0, 0.729),
            (-0.113, 0.533),
            (-0.013, 0.549),
            (-0.051, 0.416),
            (0.103, 0.587),
            (0.008, 0.574),
            (0.061, 0.729),
        ],
        0.443,
        0.013,
        ink,
        F,
    )
    edit(
        "Dropped four cells into a steel lifting basket. Reversed alternating terminals so the jumper loops meet, cut the grips through both sides and set a raised lightning bolt on the front cross brace"
    )


def saw_set():
    # Drop-in rotisserie axle cradled just above the sides of a shallow box.
    box((0, 0, 0.043), (1.329, 1.016, 0.086), board(chestnut), 0.014)
    for s in sides:
        for t in sides:
            box(
                (s * 0.589, 0.424 * t, 0.242),
                (0.087, 0.068, 0.427),
                board(beech),
                0.006,
            )
        for j in range(3):
            z = 0.132 + 0.117 * j
            box(
                (0, 0.486 * s, z),
                (1.329, 0.051, 0.109),
                board(["c4874e", "bd7343", "cd8b4e"][j]),
                0.007,
            )
            box((0.64 * s, 0, z), (0.051, 0.957, 0.11), board(chestnut), 0.007)
        for t in sides:
            box((0.577 * s, 0.517 * t, 0.219), (0.061, 0.017, 0.437), iron, 0.004)
            for z in [0.058, 0.376]:
                bolt((s * 0.577, t * 0.531, z), 0.013, Y, steel)
        with at((0, s * 0.479, 0.668), axes(F)):
            shape = [
                (-0.196, -0.58),
                (0.196, -0.58),
                (0.118, 0.014),
                (0.083, 0.097),
                (-0.083, 0.097),
                (-0.118, 0.014),
            ]
            cutout(shape, [oval(0, 0, 0.051, n=18)], 0.052, petrol)
            ring(O, 0.054, 0.009, brass, Z, k=6)
    # Spinning disks are on one mandrel with one fitted stop.
    shaft = (0, 0, 0.668)
    with part("Blade_set", shaft), at(shaft, axes(F)):
        cyl(O, 0.041, 1.128, gun, Z, n=14)
        for s in sides:
            cyl((0, 0, s * 0.539), 0.074, 0.044, brass, n=8)
            disk((0, 0, s * 0.562), 0.041, 0.01, steel, Z, n=12)
        for j, z in enumerate(row(5, 0.17)):
            with at((0, 0, z), rot=(0, 0, j * 0.056)):
                r = 0.552 - 0.015 * j
                outline = []
                for i in range(32):
                    a = i * T / 32
                    for t, w in [(0, 0.898), (0.11, 1), (0.176, 0.996), (0.149, 0.906)]:
                        outline.append((r * w * cos(a + t), r * w * sin(a + t)))
                cutout(
                    outline,
                    [
                        oval(r * 0.614 * x, r * 0.614 * y, 0.05, n=11)
                        for x, y in circle(5)
                    ],
                    0.025,
                    "M95a7b4",
                )
                for t in sides:
                    disk((0, 0, 0.024 * t), r * 0.264, 0.038, jade, Z, n=16)
                    disk((0, 0, 0.047 * t), 0.076, 0.019, chrome, Z, n=10)
                    ring((0, 0, 0.015 * t), r * 0.777, 0.005, gun, Z, n=32, k=4)
    motion("Blade_set", "z")
    note(clearance=["Blade_set"])
    edit(
        "Cut thirty-two forward teeth and five open cooling holes into each of five graduated disks. Sleeved the set on a free spindle between two pierced cheek plates and bound the box corners in iron"
    )


def ember(p, r, i):
    # Clinker splits in cooling layers. Muted ash at the crown, heat at the foot.
    with at(
        p, rot=(0.42 * sin(i), 0.39 * cos(i), i * 1.427), scale=(1.09 * r, r, 0.861 * r)
    ):
        hues = ["ff4821", "ab2a14", "561b27", "3e2a38", "423541", "796264"]
        shape = [
            (0.561, -0.77),
            (0.831, -0.541),
            (1, -0.091),
            (0.896, 0.544),
            (0.556, 0.858),
        ]
        rows = []
        for k, (w, z) in enumerate(shape):
            rows.append(
                [
                    (
                        x * w * rng().uniform(0.84, 1.187),
                        y * w * rng().uniform(0.8, 1.084),
                        z + rng().uniform(-0.096, 0.096),
                    )
                    for x, y in circle(7)
                ]
            )
        a = source.model.active
        k = len(a.v)
        skin(rows, ink, flat=True)

        def ash(p):
            t = (source.model.linear.inverted() @ (p - source.model.offset)).z
            k = max(0, min(5, int((t + 0.88) * 3)))
            return tone(
                [*hues[0:1], *hues[:5]][k] if i % 6 == 0 else hues[k],
                0.9 + 0.13 * sin(6 * p.x + 5 * p.y),
            )

        grade(k, ash)
        if i % 4:
            # Trace a seam over two polygon edges, broad at the glowing foot.
            j = i % 7
            near = (j + 1) % 7
            seams = [rows[0][j], rows[1][j], rows[2][j], rows[2][near], rows[3][near]]
            if i % 3 == 1:
                seams.extend([rows[4][near], rows[4][j]])
            tube(seams, [0.057 - 0.005 * k for k in range(len(seams))], "Efc4b17", 5)


def brazier():
    for i in range(3):
        with at(rot=(0, 0, i * T / 3 + P / 2)):
            box((0.443, 0, 0.279), (0.083, 0.135, 0.542), iron, 0.021, (0, -0.234, 0))
            ell((0.502, 0, 0.041), (0.086, 0.093, 0.041), brass, n=12, m=6)
            bolt((0.437, 0, 0.273), 0.025, X, copper)
    lathe(
        O,
        [
            (0.29, 0.133),
            (0.411, 0.201),
            (0.434, 0.275),
            (0.493, 0.566),
            (0.498, 0.733),
            (0.453, 0.776),
            (0.391, 0.368),
        ],
        iron,
        32,
    )
    lathe(
        O,
        [
            (0.446, 0.292),
            (0.451, 0.34),
            (0.519, 0.585),
            (0.527, 0.732),
            (0.551, 0.785),
            (0.546, 0.812),
            (0.518, 0.821),
            (0.492, 0.803),
            (0.486, 0.721),
            (0.431, 0.334),
        ],
        "M623730",
        32,
        closed=True,
    )
    for z, r in [(0.322, 0.458), (0.709, 0.527), (0.787, 0.557)]:
        ring((0, 0, z), r, 0.022, brass, n=32, k=6)
    for i in range(22):
        with at(rot=(0, 0, i * T / 22)):
            with at((0.497, 0, 0.506), rot=SIDE):
                with at(rot=(-0.232, 0, 0)):
                    flat_panel(O, 0.083, 0.231, 0.017, 0.041, ink, Z)
                    flat_panel((0, 0, 0.008), 0.051, 0.197, 0.012, 0.025, "Efe5d12", Z)
                    flat_panel(
                        (0, 0.017, 0.014), 0.024, 0.117, 0.007, 0.012, "Lffbd44", Z
                    )
    for s in sides:
        with at((s * 0.525, 0, 0.694), rot=SIDE):
            for j in sides:
                cyl((j * 0.106, 0, 0), 0.048, 0.141, gun, Z, n=12)
                bolt((j * 0.106, 0, 0.074), 0.023, Z, gilt)
            tube(
                [
                    (-0.11, 0, 0.056),
                    (-0.164, -0.017, 0.062),
                    (-0.199, -0.059, 0.089),
                    (-0.169, -0.174, 0.122),
                    (-0.116, -0.222, 0.14),
                    (0.116, -0.222, 0.14),
                    (0.169, -0.174, 0.122),
                    (0.199, -0.059, 0.089),
                    (0.164, -0.017, 0.062),
                    (0.11, 0, 0.056),
                ],
                0.024,
                brass,
                n=9,
            )
    turned(
        O,
        [
            (0.419, 0.591),
            (0.474, 0.738),
            (0.413, 0.792),
            (0.289, 0.804),
            (0.171, 0.867),
        ],
        "Efd5221",
        26,
    )
    k = 1
    for n, r, z, w in [
        (12, 0.369, 0.789, 0.126),
        (8, 0.223, 0.877, 0.115),
        (3, 0.084, 0.941, 0.11),
    ]:
        for i in range(n):
            t = T * i / n + z * 19
            ember((r * cos(t), r * sin(t), z + 0.021 * sin(i * 2.33)), w, k)
            k += 1
    socket("Embers", (0, 0, 1.027))
    edit(
        "Drew faceted clinker from bright cores through purple crust to cold ash, banked above a tripod brazier. Panelled the bell in copper between rope rims and recessed twenty-two hot louvers"
    )


def fair_wheel():
    for x in [-0.422, 0.422]:
        box((x, 0, 0.056), (0.189, 0.827, 0.112), board(chestnut), 0.018)
    for y in [-0.317, 0.191]:
        box((0, y, 0.164), (1.172, 0.149, 0.114), board(beech), 0.009)
        for x in [-0.421, 0.421]:
            bolt((x, y, 0.226), 0.029, Z, gun)
    box((0, 0.183, 0.749), (0.141, 0.138, 1.061), board("a75531"), 0.015)
    for s in sides:
        beam((s * 0.437, 0.19, 0.215), (0, 0.193, 0.69), 0.082, board(beech))
    lathe(
        (0, 0.092, 1.077),
        [(0.042, -0.066), (0.119, -0.066), (0.123, 0.056), (0.042, 0.056)],
        brass,
        22,
        Y,
        closed=True,
    )
    p = (0, -0.131, 1.077)
    with part("Wheel", p), at(p, axes(F)):
        cyl((0, 0, -0.083), 0.034, 0.299, steel, Z, n=16)
        lathe(
            O,
            [
                (0.611, -0.052),
                (0.656, -0.052),
                (0.671, -0.04),
                (0.671, 0.047),
                (0.651, 0.061),
                (0.611, 0.061),
                (0.599, 0.042),
                (0.599, -0.037),
            ],
            board("b84c25"),
            44,
            closed=True,
        )
        ring(O, 0.446, 0.02, regatta, n=36, k=7)
        for s in sides:
            ring((0, 0, s * 0.056), 0.637, 0.014, cream, n=48, k=5)
        for i in range(8):
            with at(rot=(0, 0, T * i / 8)):
                # Bent spokes taper into each painted streamer.
                points = bez(
                    [
                        (0.11, 0, 0),
                        (0.27, -0.013, 0),
                        (0.29, -0.176, 0),
                        (0.471, -0.137, 0),
                        (0.626, 0, 0),
                    ],
                    13,
                )
                strip(points, 0.071, 0.033, gold, right=Z)
                bulb = [regatta, vermilion][i % 2]
                disk((0.64, 0, 0.06), 0.04, 0.029, brass, Z, n=10)
                bolt((0.64, 0, 0.076), 0.02, Z, gun)
                with at((0.71, 0, 0), rot=(0, 0.1, 0.217)):
                    cylinder = 0.058
                    cyl(O, cylinder, 0.37, bulb, Y, n=14)
                    for t in [-0.131, -0.101, 0.121]:
                        cyl((0, t, 0), 0.06, 0.017, cream, Y, n=12)
                    cyl((0, 0.218, 0), 0.068, 0.087, gilt, Y, n=12, r2=0.012)
                    disk((0, -0.176, 0), 0.062, 0.023, gun, n=12)
                    for k in [-0.039, 0, 0.039]:
                        strip(
                            [
                                (k, -0.182, 0),
                                (k - 0.016, -0.23, 0.016),
                                (k + 0.021, -0.281, 0.025),
                            ],
                            0.025,
                            0.009,
                            cream if not k else gold,
                        )
        lathe(
            O,
            [
                (0.04, -0.064),
                (0.147, -0.064),
                (0.182, -0.052),
                (0.179, 0.049),
                (0.137, 0.059),
                (0.042, 0.055),
            ],
            midnight,
            24,
            closed=True,
        )
        for s in sides:
            star((0, 0, s * 0.061), 0.247, gilt, 0.017, points=8, ratio=0.536, axis=Z)
            disk((0, 0, s * 0.078), 0.127, 0.043, vermilion, Z, n=20)
            disk((0, 0, s * 0.111), 0.065, 0.031, brass, Z, n=12)
            bolt((0, 0, s * 0.131), 0.024, Z, chrome)
    motion("Wheel", "z")
    note(clearance=["Wheel"])
    edit(
        "Bent eight sunburst spokes into a painted Catherine wheel with alternating pennants, paper tails and an enamel hub. Braced the timber plinth behind the rim and pivoted the whole wheel on a real shaft"
    )


def glassware():
    # The tray carries three different silhouettes against a common rack.
    box((0, 0, 0.039), (1.421, 0.514, 0.078), board(beech), 0.011)
    for s in sides:
        with at((s * 0.686, 0, 0.488), rot=SIDE):
            cutout(
                list(rim(0.497, 0.926, 0.048)),
                [
                    [(x, y + 0.348) for x, y in rim(0.267, 0.088, 0.043)],
                    [(x, y - 0.071) for x, y in rim(0.279, 0.496, 0.058)],
                ],
                0.047,
                board(chestnut),
            )
            for y in [-0.176, 0.176]:
                bolt((y, 0.173, s * 0.027), 0.018, Z, brass)
        box((0, s * 0.242, 0.127), (1.367, 0.032, 0.162), board("b36e42"), 0.008)
    with at((0, 0, 0.659)):
        cutout(
            list(rim(1.352, 0.444, 0.028)),
            [oval(x, 0, 0.111) for x in [-0.438, 0, 0.438]],
            0.052,
            board("bf7745"),
        )
    for i, (x, c, h, outline, liquid) in enumerate(
        [
            (
                -0.438,
                "W0d9ea8",
                0.954,
                [
                    (0.167, 0),
                    (0.188, 0.034),
                    (0.184, 0.096),
                    (0.061, 0.454),
                    (0.056, 0.662),
                ],
                [(0.162, 0.025), (0.17, 0.071), (0.111, 0.261)],
            ),
            (
                0,
                "Wbd3374",
                1.117,
                [
                    (0.101, 0),
                    (0.166, 0.048),
                    (0.203, 0.131),
                    (0.208, 0.219),
                    (0.166, 0.334),
                    (0.087, 0.404),
                    (0.071, 0.452),
                ],
                [
                    (0.093, 0.021),
                    (0.146, 0.065),
                    (0.186, 0.139),
                    (0.188, 0.209),
                    (0.164, 0.272),
                ],
            ),
            (
                0.438,
                "W8ab735",
                0.929,
                [
                    (0.138, 0),
                    (0.16, 0.016),
                    (0.163, 0.051),
                    (0.162, 0.347),
                    (0.141, 0.381),
                    (0.07, 0.415),
                    (0.059, 0.445),
                ],
                [(0.132, 0.028), (0.143, 0.054), (0.14, 0.19)],
            ),
        ]
    ):
        with at((x, 0, 0.075)):
            r = outline[-1][0]
            turned(
                O,
                outline
                + [
                    (r, h - 0.023),
                    (r + 0.012, h - 0.021),
                    (r + 0.013, h),
                    (0.88 * r, h + 0.01),
                    (0.77 * r, h - 0.068),
                ],
                "Gc5edf5",
                22,
            )
            turned(O, liquid, c, 22)
            for j in range(5):
                a = j * 2.41
                v = liquid[-1][-1]
                ell(
                    (0.072 * cos(a), 0.075 * sin(a), v * (0.398 + 0.121 * j)),
                    0.014 + 0.005 * sin(a),
                    gloss(["79dedd", "fe7d9c", "d0ee61"][i]),
                    n=7,
                )
            # Soft grommet, white calibration and shaped cork.
            lathe(
                O,
                [
                    (r, 0.531),
                    (0.122, 0.551),
                    (0.123, 0.604),
                    (0.086, 0.625),
                    (r, 0.616),
                ],
                rubber,
                18,
                closed=True,
            )
            lathe(
                O,
                [(r * 0.793, h - 0.059), (r * 0.96, h + 0.047), (r * 0.82, h + 0.074)],
                board("be7640"),
                14,
            )
            for j in range(5):
                box(
                    (0, -r, h - 0.219 + j * 0.03),
                    (0.052 if j % 2 == 0 else 0.028, 0.009, 0.008),
                    white,
                    0.002,
                )
            disk((0, -0.266, 0.05), 0.043, 0.017, brass, n=12)
            digits((0, -0.277, 0.049), str(i + 1), 0.05, midnight)
    edit(
        "Seated a conical flask, round belly and reagent bottle in bored hardwood braces. Matched cork and grommet to each neck, floated bubbles inside separate doses and laid measuring ticks above the clamp"
    )


def relay():
    # Nested trunnions. Every moving pin ends inside a hollow sleeve.
    datum = (0, 0, 0.907)
    shell = "Me3aa39"
    arc_light = "D8cfbff"
    box((0, 0, 0.071), (1.451, 0.911, 0.142), midnight, 0.048, k=2)
    for x in [-0.613, 0.613]:
        for y in [-0.341, 0.341]:
            cyl((x, y, 0.148), 0.052, 0.025, brass, n=12)
            bolt((x, y, 0.168), 0.025, Z, gun)
    for s in sides:
        with at((0.638 * s, 0, 0.127), SIDE):
            cutout(
                [(-0.358, 0), (0.358, 0), (0.084, 0.729), (-0.084, 0.729)],
                [oval(0, 0.192, 0.157, 0.082, 14)],
                0.097,
                gun,
            )
            with at((0, 0.78, 0)):
                lathe(
                    O,
                    [
                        (0.032, -0.052),
                        (0.11, -0.052),
                        (0.127, -0.029),
                        (0.117, 0.029),
                        (0.087, 0.061),
                        (0.032, 0.061),
                    ],
                    brass,
                    20,
                    closed=True,
                )
                disk((0, 0, s * 0.075), 0.066, 0.041, midnight, Z, n=12)
                bolt((0, 0, s * 0.093), 0.026, Z, chrome)
    plate = (0, -0.166, 0.156)
    with at(plate):
        box(O, (0.408, 0.252, 0.035), steel, 0.013)
        for s in sides:
            box((0.133 * s, 0, 0.027), (0.079, 0.156, 0.024), iron, 0.016)
        for i in range(6):
            box(
                (0, (i - 2.5) * 0.029, 0.021),
                (0.114, 0.014, 0.014),
                arc_light if i < 4 else slate,
                0.003,
            )
    with at(datum, rot=(0.339, 0, 0)):
        with part("Gimbal"):
            oblique("Gimbal", X)
            lathe(
                O,
                [
                    (0.48, -0.044),
                    (0.52, -0.048),
                    (0.539, -0.033),
                    (0.539, 0.033),
                    (0.519, 0.048),
                    (0.48, 0.044),
                ],
                petrol,
                44,
                F,
                closed=True,
            )
            for t in sides:
                ring((0, 0.041 * t, 0), 0.511, 0.011, gilt, Y, n=44, k=5)
                cyl((t * 0.581, 0, 0), 0.025, 0.123, steel, X, n=12)
                lathe(
                    (0, 0, 0.461 * t),
                    [(0.025, -0.025), (0.056, -0.025), (0.056, 0.025), (0.025, 0.025)],
                    brass,
                    18,
                    closed=True,
                )
            for j in range(4):
                with at(rot=(0, j * P / 2 + 0.503, 0)):
                    arc(O, 0.535, 0.015, arc_light, 0.016, 0.587, F, n=12, k=6)
                    box((0.492, 0, 0), (0.062, 0.127, 0.069), gun, 0.009)
            with at(rot=(0, 0, -1.081)):
                with part("Rotor"):
                    oblique("Rotor", Z)
                    lathe(
                        O,
                        [
                            (0.335, -0.038),
                            (0.368, -0.045),
                            (0.393, -0.023),
                            (0.393, 0.023),
                            (0.368, 0.045),
                            (0.335, 0.038),
                        ],
                        shell,
                        36,
                        F,
                        closed=True,
                    )
                    for s in sides:
                        cyl((0, 0, s * 0.419), 0.019, 0.086, steel, Z, n=10)
                        lathe(
                            (0.319 * s, 0, 0),
                            [
                                (0.025, -0.03),
                                (0.063, -0.03),
                                (0.063, 0.03),
                                (0.025, 0.03),
                            ],
                            iron,
                            16,
                            X,
                            closed=True,
                        )
                        ring((0, s * 0.042, 0), 0.365, 0.01, chrome, Y, n=36, k=6)
                    for j in range(4):
                        with at(rot=(0, P / 4 + j * P / 2, 0)):
                            cyl((0, 0, 0.379), 0.066, 0.064, copper, n=12)
                            cyl((0, 0, 0.413), 0.049, 0.026, arc_light, n=12)
                    with part("Heart"), at(rot=(0.718, 0, 0)):
                        oblique("Heart", X)
                        ell(O, 0.204, arc_light, n=26, m=15)
                        for s in sides:
                            cyl((s * 0.264, 0, 0), 0.018, 0.126, chrome, X, n=10)
                            lathe(
                                (s * 0.189, 0, 0),
                                [
                                    (0.051, -0.028),
                                    (0.124, -0.028),
                                    (0.119, 0.028),
                                    (0.052, 0.028),
                                ],
                                midnight,
                                16,
                                X,
                            )
                            disk((0.223 * s, 0, 0), 0.071, 0.037, brass, X, n=12)
                        for j in range(5):
                            with at(rot=(T * j / 5, 0, 0)):
                                arc(
                                    O, 0.219, 0.021, midnight, 0.385, P - 0.385, F, n=15
                                )
                                lathe(
                                    (0, 0, 0.213),
                                    [
                                        (0.07, -0.021),
                                        (0.06, 0.039),
                                        (0.049, 0.041),
                                        (0.042, 0.027),
                                    ],
                                    gun,
                                    12,
                                )
                                disk((0, 0, 0.246), 0.043, 0.017, "Vff75fa", Z, n=12)
    note(clearance=["Gimbal", "Rotor", "Heart"])
    edit(
        "Suspended a five-ribbed ion core on three nested gimbal axes with independent trunnions. Bored the brass sleeves, pierced the A-frames and separated the cyan glow from violet indicators"
    )


def whistler():
    lathe(
        O,
        [
            (0.405, 0),
            (0.505, 0.025),
            (0.552, 0.103),
            (0.593, 0.256),
            (0.608, 0.398),
            (0.567, 0.517),
            (0.481, 0.614),
            (0.34, 0.711),
            (0.272, 0.816),
            (0.281, 0.843),
        ],
        "Mc27038",
        36,
    )
    for r, z in [(0.468, 0.018), (0.591, 0.244), (0.281, 0.794)]:
        ring((0, 0, z), r, 0.016, brass, n=32, k=6)
    lathe(
        O,
        [
            (0.303, 0.811),
            (0.344, 0.828),
            (0.347, 0.856),
            (0.314, 0.877),
            (0.28, 0.895),
            (0.239, 0.951),
            (0.173, 0.973),
        ],
        gun,
        28,
    )
    for j in range(9):
        a = j * T / 9
        bolt((0.317 * cos(a), 0.317 * sin(a), 0.875), 0.014, Z, brass)
    with at((0, -0.577, 0.471), rot=(-0.332, 0, 0)):
        disk(O, 0.162, 0.127, copper)
        instrument((0, -0.072, 0), 0.148, 0.643)
    tube(
        [
            (-0.511, 0, 0.46),
            (-0.617, 0, 0.553),
            (-0.677, 0, 0.716),
            (-0.712, 0, 0.79),
            (-0.781, 0, 0.853),
            (-0.866, 0, 0.876),
        ],
        [0.155, 0.129, 0.079, 0.076, 0.073, 0.075],
        copper,
        14,
    )
    whistle = (-0.886, 0, 0.884)
    with at(whistle, rot=(0, -1.253, 0)):
        lathe(
            O,
            [
                (0.075, -0.021),
                (0.092, -0.013),
                (0.094, 0.026),
                (0.092, 0.101),
                (0.067, 0.114),
                (0.052, 0.106),
                (0.05, 0.036),
            ],
            brass,
            18,
        )
        disk((0, 0, 0.045), 0.047, 0.021, ink, Z)
        socket("Vent", (0, 0, 0.125))
    tube(
        [
            (0.476, 0, 0.21),
            (0.671, 0, 0.236),
            (0.807, 0, 0.368),
            (0.851, 0, 0.549),
            (0.801, 0, 0.685),
            (0.686, 0, 0.752),
            (0.521, 0, 0.721),
            (0.369, 0, 0.639),
        ],
        0.044,
        brass,
        12,
    )
    tube(
        [
            (0.739, 0, 0.304),
            (0.811, 0, 0.37),
            (0.853, 0, 0.55),
            (0.802, 0, 0.688),
            (0.73, 0, 0.738),
        ],
        0.061,
        board(walnut),
        10,
    )
    # A relief valve with a hollow guide, a turned wood knob and bright stem.
    lathe(
        (0, 0, 0.966),
        [
            (0.046, -0.011),
            (0.079, -0.011),
            (0.096, 0.01),
            (0.068, 0.094),
            (0.046, 0.106),
        ],
        brass,
        16,
        closed=True,
    )
    with part("Valve", (0, 0, 1.123)):
        cyl((0, 0, 1.093), 0.027, 0.237, steel, n=12)
        handwheel((0, 0, 1.223), 0.214, vermilion, Z, 4, True)
    motion("Valve", "y")
    note(clearance=["Valve"])
    edit(
        "Spun a copper steam chest with a swept gooseneck and a dark, open whistle. Banded the lid around a separate relief wheel, wrapped the grip in turned wood and angled the pressure dial toward the camera"
    )


def nopal_pad(p, w, h, lean, c, t, flowered=False):
    # Prickly pear areoles follow the taper and crown of each pad.
    with at(p, rot=(0.052 * t, lean, 0.161 * t), scale=(w, w * 0.477, h)):
        profile = [
            (0.183, -0.043),
            (0.302, 0.047),
            (0.435, 0.223),
            (0.521, 0.534),
            (0.531, 0.671),
            (0.477, 0.794),
            (0.331, 0.932),
            (0.18, 0.994),
            (0.08, 1.01),
        ]
        turned(
            O,
            profile,
            c,
            16,
            None,
            lambda a, r, z, k: mix(
                c, "c7db42", min(0.45, max(0, 0.331 * z + 0.079 * cos(4 * a)))
            ),
        )
        for j in range(2, len(profile) - 1):
            r, z = profile[j]
            for i in range(7):
                a = i * T / 7 + (0.41 if j % 2 else 0)
                x, y = cos(a), sin(a)
                q = V((r * x, r * y, z))
                ell(q, (0.036, 0.051, 0.018), "fbcd66", n=5, m=3)
                stick(q, q + V((x * 0.077, y * 0.226, 0.039)), 0.016, ivory, 0.002, n=5)
                if j % 3 == 0 and y < 0.5:
                    stick(
                        q,
                        q + V((x * 0.133, y * 0.122, -0.04)),
                        0.013,
                        cream,
                        0.002,
                        n=4,
                    )
    tip = V(p) + mat((0.052 * t, lean, 0.161 * t)) @ V((0, 0, h))
    if flowered:
        with at(tip, rot=(0, lean, 0.41 * t)):
            for j in range(8):
                with at(rot=(0, 0, j * P / 4)):
                    ell(
                        (0.05, 0, 0.038),
                        (0.062, 0.036, 0.025),
                        rose if j % 3 else pink,
                        (0, -0.491, 0),
                        n=8,
                        m=5,
                    )
                    ell(
                        (0.026, 0, 0.053),
                        (0.047, 0.031, 0.021),
                        coral,
                        (0, -0.881, 0),
                        n=7,
                        m=5,
                    )
            ell((0, 0, 0.091), (0.037, 0.037, 0.027), gold, n=10, m=5)
    return tip


def desert_pot():
    lathe(
        O,
        [
            (0.294, 0),
            (0.341, 0.017),
            (0.359, 0.056),
            (0.477, 0.439),
            (0.502, 0.475),
            (0.507, 0.568),
            (0.493, 0.591),
            (0.443, 0.591),
            (0.434, 0.531),
            (0.37, 0.19),
        ],
        clay,
        28,
    )
    for z, r in [(0.067, 0.359), (0.427, 0.477), (0.483, 0.505), (0.573, 0.505)]:
        ring((0, 0, z), r, 0.012, gloss("f8dab2"), n=32, k=5)
    lathe(
        O,
        [(0.393, 0.202), (0.405, 0.201), (0.452, 0.362), (0.436, 0.361)],
        gloss(teal),
        32,
        closed=True,
    )
    for j in range(18):
        with at(rot=(0, 0, j * T / 18)):
            with at((0.427, 0, 0.277), rot=(0, -0.29, 0)):
                box(O, (0.012, 0.084, 0.084), ivory, 0.004, (P / 4, 0, 0))
                disk((0.008, 0, 0), 0.021, 0.014, vermilion, X, n=8)
    turned(O, [(0.403, 0.323), (0.436, 0.526), (0.281, 0.548)], "6b3d26", 22)
    for i in range(24):
        t = i * 2.399
        r = 0.164 + 0.242 * sqrt((i + 1) / 25)
        ell(
            (r * cos(t), r * sin(t), 0.54 - 0.017 * r),
            (0.035, 0.021, 0.017),
            [sand, bark, stone, wood][i % 4],
            (0, 0.411 * sin(t), t),
            n=7,
            m=4,
        )
    joint = nopal_pad((-0.063, 0, 0.515), 0.508, 0.745, -0.069, leaf, 0)
    nopal_pad(joint, 0.351, 0.542, 0.193, green, 1.37, True)
    nopal_pad((-0.235, 0, 0.927), 0.329, 0.54, -0.783, "468e55", -0.548, True)
    q = nopal_pad((0.211, 0.076, 0.506), 0.416, 0.692, 0.299, pine, 0.37)
    nopal_pad(q, 0.269, 0.393, 0.485, "699a42", -0.321, True)
    nopal_pad((0.338, 0.041, 0.856), 0.213, 0.314, 1.119, green, 1.124, False)
    ell((-0.26, 0.015, 1.199), (0.066, 0.078, 0.122), vermilion, (0, -0.349, 0), n=10)
    flower((-0.301, 0.012, 1.318), 0.064, blush, gold)
    edit(
        "Grew six flattened prickly pear pads from a broad root pair. Distributed staggered spine clusters on their surfaces, added fruit and three full blossoms and centred a glazed turquoise frieze on the tapered clay pot"
    )
