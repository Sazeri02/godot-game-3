"""Civic stops. Clearance records combine public entrances and service bays.
Each site is measured in the unscaled vehicle catalogue.
"""

from science import *

station_red = "bc3329"
class_green = board("276c61")
civic_stone = "e5c99b"
cream_band = "fff1d1"


def civic_bell(p, r, name="Bell"):
    with at(p, scale=r):
        for t in sides:
            box((0.881 * t, 0, 0.186), (0.168, 0.617, 0.228), cedar, 0.017)
            with at((t * 0.811, 0, -0.079), rot=axes(X)):
                turned(
                    O,
                    [(0.108, -0.096), (0.221, -0.096), (0.217, 0.091), (0.111, 0.097)],
                    gun,
                    14,
                    closed=True,
                )
        with at((0, 0, -0.079)), part(name):
            cyl(O, 0.086, 1.866, steel, X, n=13)
            box((0, 0, -0.027), (1.337, 0.296, 0.311), chestnut, 0.017)
            turned(
                O,
                [
                    (0.224, -0.099),
                    (0.223, -0.226),
                    (0.357, -0.317),
                    (0.389, -0.544),
                    (0.451, -0.723),
                    (0.571, -0.872),
                    (0.631, -0.933),
                    (0.612, -1.031),
                    (0.544, -1.017),
                    (0.493, -0.891),
                    (0.364, -0.789),
                    (0.311, -0.512),
                    (0.154, -0.371),
                ],
                brass,
                23,
            )
            ring((0, 0, -0.856), 0.544, 0.036, gilt, Z, n=19, k=5)
            stick((0, 0, -0.291), (0, 0, -1.124), 0.058, gun, n=9)
            ell((0, 0, -1.094), 0.177, gun, n=12, m=7)
            socket("Clapper", (0, 0, -1.194))
        oblique(name, X, [-33, 33])


def bell_house(p, r=1, wall_c=insulator, cap=coast_red, name="Bell"):
    with at(p, scale=r):
        box((0, 0, 0.346), (2.967, 2.949, 0.766), wall_c, 0.027)
        box((0, 0, 0.772), (3.194, 3.173, 0.176), sillstone, 0.016)
        for a in sides:
            for b in sides:
                box((a * 1.214, b * 1.214, 1.998), (0.227, 0.226, 2.37), wall_c, 0.016)
                for k in [1.078, 2.882]:
                    box(
                        (a * 1.214, b * 1.214, k),
                        (0.351, 0.352, 0.231),
                        civic_stone,
                        0.011,
                    )
            box((a * 0.881, 0, 2.741), (0.174, 2.528, 0.226), cedar, 0.011)
        civic_bell((0, 0, 2.526), 1, name)
        hip_roof(
            2.636, 2.636, 3.318, 1.588, cap, 0.068, 0.271, wall_c, "metal", "BelfryCap"
        )
        ell((0, 0, 5.035), 0.189, gilt, n=13)
        cyl((0, 0, 5.262), 0.061, 0.456, brass, n=8)


def layby(p, lane, width, kind="Bus", height=4.081, normal=X):
    # Fixed road datum, independent of the building apron. +X along the curb.
    with at(p):
        box((0, 0, 0.027), (lane + 0.352, width + 0.624, 0.054), "786f69", 0.017)
        through_lane(kind, (0, 0, 0.054), width, height, lane, normal, 8.227)
        socket(kind + "Stop", (0, 0, 0.054))
        vehicle = {"Bus": 1166, "Ambulance": 1160}[kind]
        source.model.info.setdefault("stalls", {})[kind + "Stop"] = dict(
            default=vehicle,
            fits=[vehicle],
            lane=kind,
            yaw=90,
            approach=lane * 0.5 + 5.121,
        )
        for t in sides:
            for j in row(4, lane * 0.219):
                box(
                    (j, t * width * 0.53, 0.049),
                    (lane * 0.142, 0.102, 0.012),
                    saffron,
                    0,
                )
            box(
                (t * (lane * 0.5 - 0.209), 0, 0.049),
                (0.117, width + 0.317, 0.012),
                cream_band,
                0,
            )


def schoolhouse():
    edit(
        "Set a two-storey village school behind a marked bus stop. Built a swing bell over the slate entry portico, a working clock, coat racks, a play-yard door and long bands of classroom windows."
    )
    w, d = 17.918, 9.631
    base = 0.166
    h = 3.543
    wall_c = "e7ac64"
    plinth(w, d, base)
    xs = [-6.848, -3.911, 3.911, 6.848]
    face = [
        swing_pair(
            0,
            2.892,
            0,
            2.983,
            class_green,
            creamery,
            "Lobby",
            "Entry",
            True,
            2,
            kind="walk",
            depth=2.107,
        )
    ]
    face += bays(xs, class_green, 2.075, 0.791, 2.128)
    flank = bays([-2.868, 0, 2.868], class_green, 1.914, 0.786, 2.131)
    back = [
        entry(1.021, 1.321, key="Yard", name="Back", c=vermilion),
        *bays([-6.714, -3.882, 3.943, 6.691], class_green, 1.954, 0.811, 2.184),
    ]
    level(w, d, base, h, wall_c, [face, flank, back, flank], creamery, sockle="a17146")
    top = base + h
    slab(w + 0.252, d + 0.236, top, 0.207, cream_band)
    level(
        w,
        d,
        top,
        h,
        wall_c,
        [
            bays(xs, class_green, 2.064, 0.817, 2.131),
            flank,
            bays(list(row(6, 2.759)), class_green, 1.664, 0.813, 2.107),
            flank,
        ],
        cream_band,
    )
    with at((0, -d * 0.5, 0)):
        box((0, -1.057, 0.078), (5.239, 2.169, 0.156), basalt, 0.026)
        ridge_porch((0, 0.082, 0.151), 4.637, 2.181, 3.274, creamery, roof_slate, 1.347)
        box((0, -1.999, 3.439), (4.646, 0.269, 0.837), class_green, 0.037)
        enamel((0, -2.149, 3.428), "SCHOOL", 0.496, foam, width=3.562)
        with at((0, -0.142, 5.854)):
            mill_clock(O, 0.826)
        for t in sides:
            x = t * 2.427
            box((x, -0.084, 3.663), (0.284, 0.369, 7.064), creamery, 0.013)
            lantern_bracket((x, -0.266, 2.713), 1.431)
            with at((t * 5.412, -1.049, 0)):
                for u in sides:
                    box(
                        (u * 1.547, 0, 0.239), (0.162, 0.494, 0.474), class_green, 0.013
                    )
                for y in row(4, 0.151):
                    box((0, y, 0.504), (3.883, 0.143, 0.079), cedar_honey, 0.008)
                box((0, 0.303, 0.812), (3.861, 0.063, 0.416), class_green, 0.014)
                for u in sides:
                    box(
                        (u * 1.546, 0.291, 0.674),
                        (0.102, 0.109, 0.781),
                        class_green,
                        0.009,
                    )
    top += h
    hip_roof(w, d, top, 3.146, coast_red, 0.164, 0.554, creamery, "tile")
    bell_house((0, -0.662, top + 2.42), 0.944, cream_band, roof_slate)
    with at((0, d * 0.5, 0), rot=(0, 0, P)):
        with at((-3.526, -0.437, 0)):
            for t in sides:
                box((1.379 * t, 0, 0.829), (0.103, 0.137, 1.638), class_green, 0.009)
            box((0, 0, 1.515), (2.878, 0.127, 0.218), class_green, 0.011)
            for x in row(9, 0.293):
                tube(
                    [(x, 0, 1.527), (x, -0.144, 1.516), (x, -0.173, 1.633)],
                    0.026,
                    brass,
                    n=6,
                )
        pullout((1.021, -0.082, 2.997), 3.881, 1.469, class_green, foam, 9, 0.367)
        box((5.677, -0.429, 0.461), (3.218, 0.683, 0.922), class_green, 0.021)
        for i, x in enumerate(row(7, 0.422)):
            height = 0.162 + (i % 4) * 0.103
            box(
                (5.677 + x, -0.414, 0.921 + height * 0.5),
                (0.362, 0.411, height),
                stain(cedar_honey),
                0.008,
            )
            for t in sides:
                beam(
                    (5.677 + x, -0.396, height + 0.898),
                    (5.677 + x + t * 0.126, -0.402, height + 1.227),
                    0.063,
                    class_green,
                    0.007,
                )
            ell(
                (5.677 + x, -0.406, height + 1.263),
                0.164,
                (station_red, saffron, creamery)[i % 3],
                n=8,
                m=4,
            )
    layby((0, -d * 0.5 - 5.091, 0), 19.116, 4.34)
    with at((6.787, -d * 0.5 - 2.159, 0)):
        cyl((0, 0, 1.467), 0.073, 2.998, tin, n=12)
        disk((0, 0, 2.789), 0.632, 0.138, saffron, n=21)
        disk((0, -0.062, 2.789), 0.522, 0.079, class_green, n=21)
        enamel((0, -0.113, 2.792), "BUS", 0.291, foam, width=0.783, name="BusSign")


def station_crest(p, s=1):
    with at(p, scale=s):
        disk(O, 1.049, 0.204, creamery, n=25)
        disk((0, -0.114, 0), 0.932, 0.132, station_red, n=25)
        ring((0, -0.188, 0), 0.828, 0.051, brass, Y, n=26, k=7)
        for a in range(4):
            with at((0, -0.197, 0), rot=(0, P * 0.5 * a, 0)):
                poly(
                    [
                        (0, 0),
                        (-0.373, 0.582),
                        (-0.111, 0.717),
                        (0.115, 0.706),
                        (0.372, 0.58),
                    ],
                    0,
                    0.092,
                    creamery,
                    F,
                )
        disk((0, -0.246, 0), 0.352, 0.102, station_red, n=17)
        poly(
            [
                (-0.239, -0.061),
                (-0.078, 0.136),
                (0.007, 0.296),
                (0.133, 0.079),
                (0.243, -0.053),
                (0.126, -0.241),
                (-0.097, -0.261),
            ],
            0.316,
            0.055,
            signal,
            F,
        )


def fire_hall():
    edit(
        "Sized three returning bay doors around the ladder engine and two rescue vehicles. Rebuilt the drying tower with blue louvres, double hose reels and an alarm bell. Ran the retreat lanes straight to measured parking stops."
    )
    w, d = 19.717, 13.584
    z = 0.067
    height = 7.823
    c = "ad503b"
    plinth(w, d, z)
    centers = row(3, 6.376)
    face = [
        sectional(
            x, 5.12, 5.855, station_red, i, 8.326, 19, 0.772, "Bay" + str(i + 1), foam
        )
        for i, x in enumerate(centers)
    ]
    side = simple_row(
        row(4, 3.086), "stone", space, 1.874, 2.171, 3.516, fg=foam, rows=4
    )
    tail = [
        entry(3.313, 1.427, c=lab_blue, key="Rear", name="Rear", stepstone=False),
        *tall_lights(centers, 3.884, 2.712, 2.931, foam, 4, 3),
    ]
    level(w, d, z, height, c, [face, [], tail, side], creamery, "963b2d")
    for j, l in four_sides(w, d):
        box((0, -0.103, height - 0.324), (l + 0.391, 0.259, 0.191), oyster, 0.011)
        if j == 0:
            for x in row(4, 6.376):
                box((x, -0.153, 3.596), (0.471, 0.423, 7.141), oyster, 0.028)
                box((x, -0.153, 0.646), (0.576, 0.486, 1.292), sillstone, 0.016)
                box((x, -0.153, 6.887), (0.698, 0.701, 0.338), sillstone, 0.019)
                with at((x, -0.441, 4.673)):
                    box(O, (0.343, 0.192, 0.453), gun, 0.023)
                    disk((0, -0.112, 0), 0.131, 0.149, "Efb2819", n=12)
        elif j == 2:
            with at((0, -0.209, 6.426)):
                enamel(
                    O,
                    "RESCUE",
                    0.698,
                    creamery,
                    depth=0.271,
                    width=6.089,
                    name="BackSign",
                )
    with at((0, -d * 0.5 - 0.488, 6.741)):
        box(O, (17.969, 0.219, 1.026), station_red, 0.063)
        enamel((0, -0.116, 0), "FIRE STATION", 0.715, creamery, width=10.959)
        for t in sides:
            station_crest((7.683 * t, -0.101, 0), 0.673)
    for i, x in enumerate(centers):
        socket("Stand" + str(i + 1), (x, 1.212, z))
        source.model.info.setdefault("stalls", {})["Stand" + str(i + 1)] = dict(
            default=[1170, 10, 1175][i],
            fits=[1170, 10, 1175],
            lane="Bay" + str(i + 1),
            yaw=0,
            approach=13.164,
        )
        for s in sides:
            box(
                (x + s * 1.958, 0.121, z + 0.005),
                (0.112, d - 0.692, 0.015),
                oldwhite,
                0.003,
            )
            box((x + s * 1.411, 0.138, 7.614), (0.137, 7.897, 0.328), tin, 0.011)
            box((x + s * 1.411, 0.138, 7.437), (0.109, 7.832, 0.091), "Lffdfaf", 0.011)
    flat_coping(w, d, z + height, lab_blue, 0.699, "676563")
    for t in sides:
        roof_air((t * 6.531, 3.207, z + height + 0.173), 1.375, tin)
        downspout(t * (w * 0.5 - 0.346), d * 0.5 + 0.208, height, 0.12 * t, -0.344)
    with at((12.142, -2.914, 0)):
        a, b = 4.646, 7.766
        h = 13.412
        plinth(a, b, z)

        def windows():
            return [hatch(0, 2.684, 5.017, 4.221, fg=foam, cols=3, rows=5)]

        face = [
            entry(0, 1.406, c=lab_blue, key="Office", stepstone=False, number="1")
        ] + windows()
        side = [hatch(x, 1.181, 5.166, 4.111, fg=foam, rows=6) for x in row(3, 2.288)]
        level(a, b, z, h, c, [face, side, windows(), []], creamery, "823e35")
        for i, l in four_sides(a, b):
            box((0, -0.085, 10.02), (l + 0.319, 0.267, 0.263), oyster, 0.017)
            for x in row(3 if i % 2 else 2, 2.116):
                if i == 0:
                    continue
                box((x, -0.083, 11.611), (1.71, 0.177, 2.32), lab_blue, 0.021)
                for k in range(7):
                    box(
                        (x, -0.226, 10.737 + k * 0.279),
                        (1.491, 0.167, 0.133),
                        space,
                        0.011,
                        (-0.394, 0, 0),
                    )
        with at((0, -b * 0.5 - 0.173, 0)):
            station_crest((0, 0, 3.698), 0.911)
            box((0, 0, 11.592), (3.347, 0.176, 2.536), lab_blue, 0.034)
            box((0, -0.982, 12.866), (3.386, 2.043, 0.176), foam, 0.01)
            for s in sides:
                box((1.103 * s, -1.192, 12.668), (0.162, 1.397, 0.381), cedar, 0.014)
            civic_bell((0, -1.581, 12.311), 1.224)
        with at((a * 0.5 + 0.11, 0.337, 0), rot=(0, 0, P * 0.5)):
            for t in sides:
                with at((1.632 * t, 0, 1.658)):
                    disk(O, 1.057, 0.341, gun, n=24)
                    for j in range(6):
                        ring(
                            (0, -0.234, 0),
                            0.236 + j * 0.143,
                            0.087,
                            "c87936",
                            Y,
                            n=21,
                            k=6,
                        )
                    disk((0, -0.238, 0), 0.159, 0.183, brass, n=16)
                    tube(
                        [
                            (0, -0.256, -0.949),
                            (0.829, -0.244, -0.814),
                            (0.976, -0.271, -1.292),
                        ],
                        0.084,
                        brass,
                        n=8,
                    )
        hip_roof(
            a,
            b,
            h + z + 0.275,
            2.514,
            "3f5063",
            0.116,
            0.408,
            creamery,
            "metal",
            "TowerRoof",
        )


def medic_sign(p, r=1.133):
    with at(p, scale=r):
        disk(O, 0.948, 0.317, creamery, n=30)
        disk((0, -0.163, 0), 0.842, 0.147, "2a8270", n=28)
        box((0, -0.266, 0), (0.416, 0.091, 1.378), creamery, 0.047)
        box((0, -0.267, 0), (1.388, 0.089, 0.411), creamery, 0.053)


def clinic():
    edit(
        "Slid the ward wing past a rounded entrance canopy. The ambulance bay crosses the entire front, with the public doors and seating on the raised curb. Fitted a pharmacy roundel and paired condenser fans with separately turning blades."
    )
    w, d = 16.168, 10.168
    z = 0.168
    h = 4.388
    cel = "398a80"
    wall = "fcf4d9"
    plinth(w, d, z)
    face = [
        slide_glass(-1.111, 4.107, 3.116, cel, "Reception", "Entry"),
        strip_window(-5.693, 3.994, 0.849, 2.503, space, 4),
        strip_window(4.589, 5.448, 0.861, 2.519, space, 5),
    ]
    side = [strip_window(x, 3.578, 1.104, 2.249, cel, 3) for x in (-2.467, 2.467)]
    back = [
        swing_pair(
            3.964,
            3.451,
            0,
            3.168,
            cel,
            key="Service",
            port="Rear",
            glass_band=True,
            depth=2.141,
            kind="cart",
        ),
        strip_window(-2.904, 7.816, 1.027, 2.277, cel, 8),
    ]
    level(w, d, z, h, wall, [face, side, back, side], cel, cel)
    with at((0, -d * 0.5, 0)):
        source.model.info["passages"]["Entry"]["kind"] = "walk"
        box((0, -1.328, z * 0.5), (w + 0.714, 2.707, z), sillstone, 0.042)
        layby((0, -5.221, 0), 18.761, 4.371, "Ambulance", 4.002)
        streamline((-0.813, -3.824, 4.234), 12.831, 9.248, 1.492, 0.464, cel)
        streamline((-0.813, -3.823, 4.329), 12.892, 9.311, 1.493, 0.117, creamery)
        for x in (-5.491, 3.833):
            with at((x, -8.054, 0)):
                cyl((0, 0, 2.163), 0.187, 4.304, creamery, n=15)
                cyl((0, 0, 0.397), 0.278, 0.792, cel, n=13)
                cyl((0, 0, 3.961), 0.261, 0.591, cel, n=13, r2=0.518)
            for j in (-5.4, -2.456):
                box((x, j, 4.208), (0.277, 1.92, 0.112), tin, 0.014)
                box((x, j, 4.166), (0.213, 1.642, 0.062), lamp, 0.013)
        for u in [-5.487, 4.681]:
            for t in sides:
                box((u + t * 1.171, -0.798, 0.382), (0.194, 0.609, 0.472), cel, 0.03)
            for x in row(4, 0.784):
                with at((u + x, -0.78, 0.689)):
                    box(O, (0.756, 0.797, 0.124), gloss("668489"), 0.048)
                    box(
                        (0, 0.342, 0.301),
                        (0.759, 0.131, 0.737),
                        gloss("668489"),
                        0.056,
                        (-0.126, 0, 0),
                    )
        box((-0.813, -8.289, 5.038), (7.716, 0.358, 1.129), cel, 0.05)
        enamel(
            (-0.796, -8.488, 5.083), "CLINIC", 0.741, quartz, width=5.721, depth=0.106
        )
        medic_sign((-5.317, -8.099, 5.094), 1.114)
    top = h + z
    slab(w + 0.576, d + 0.542, top, 0.231, wall)
    with at((1.665, 1.066, top)):
        a, b = 12.657, 7.851
        level(
            a,
            b,
            0,
            3.733,
            wall,
            [
                bays(list(row(4, 3.017)), cel, 2.391, 0.807, 1.862),
                bays(list(row(3, 2.378)), cel, 1.721, 0.797, 1.924),
                bays(list(row(5, 2.314)), cel, 1.669, 0.817, 1.912),
                bays([-2.31, 1.54], cel, 2.533, 0.849, 1.898),
            ],
            cel,
            cel,
        )
        flat_coping(a, b, 3.733, cel, 0.413, "839197")
        for i, t in enumerate(sides):
            with at((3.817 * t, 0, 3.904)):
                box((0, 0, 0.533), (3.363, 3.194, 1.068), creamery, 0.042)
                for j, l in four_sides(3.363, 3.194):
                    box((0, 0, 0.512), (l - 0.527, 0.084, 0.768), space, 0.018)
                    for k in row(6, 0.111):
                        box(
                            (0, -0.047, 0.536 + k),
                            (l - 0.668, 0.134, 0.066),
                            tin,
                            0.003,
                            (-0.266, 0, 0),
                        )
                cyl((0, 0, 1.086), 1.284, 0.134, space, n=24)
                ring((0, 0, 1.181), 1.267, 0.078, tin, Z, n=30, k=7)
                with at((0, 0, 1.372)), part("Fan" + str(i)):
                    cyl(O, 0.228, 0.362, tin, n=14)
                    for j in range(5):
                        with at(rot=(0, 0, T * j / 5)):
                            poly(
                                [
                                    (-0.046, 0.127),
                                    (0.117, 0.156),
                                    (0.511, 0.841),
                                    (0.324, 1.021),
                                    (0.026, 1.132),
                                    (-0.143, 0.986),
                                ],
                                0,
                                0.076,
                                creamery,
                                Z,
                            )
                motion("Fan" + str(i), "y")
                for u in (0.426, 0.812, 1.136):
                    ring((0, 0, 1.636), u, 0.026, gun, Z, n=20, k=5)
                for j in range(8):
                    with at(rot=(0, 0, T * j / 8)):
                        tube(
                            [(0, 0, 1.641), (1.191, 0, 1.641), (1.274, 0, 1.194)],
                            0.024,
                            gun,
                            n=6,
                        )
    with at((-6.486, 2.016, top)):
        streamline((0, 0, 1.681), 2.888, 5.853, 0.874, 2.146, cel)
        streamline(O, 2.986, 5.888, 0.889, 1.891, wall)
        streamline((0, 0, 3.713), 3.168, 6.069, 0.921, 0.363, creamery)
        medic_sign((0, -2.947, 2.53), 1.229)


def doric_column(p, h=5.044, r=0.482, c=cream_band):
    with at(p):
        box((0, 0, 0.162), (2.946 * r, 2.946 * r, 0.324), sillstone, 0.031)
        profile = [
            (1.399 * r, 0.304),
            (1.373 * r, 0.419),
            (1.163 * r, 0.484),
            (1.116 * r, 0.64),
            (r, 0.703),
            (r, h * 0.35),
            (0.811 * r, h - 0.742),
            (1.034 * r, h - 0.65),
            (1.283 * r, h - 0.488),
            (1.337 * r, h - 0.362),
        ]
        turned(O, profile, c, 22)
        for j in range(10):
            with at(rot=(0, 0, j * T / 10)):
                stick((0, r, 0.723), (0, r * 0.999, h * 0.351), r * 0.081, c, n=6)
                stick(
                    (0, r * 0.999, h * 0.351),
                    (0, r * 0.812, h - 0.694),
                    r * 0.081,
                    c,
                    n=6,
                )
        box((0, 0, h - 0.189), (r * 2.733, r * 2.733, 0.383), c, 0.014)


def stair_course(p, width, count, rise=0.158, tread=0.423, c=sillstone, n=5):
    path = []
    with at(p):
        for j in range(count):
            y = -(count - j - 0.5) * tread
            h = (j + 1) * rise
            point = source.model.world((0, y, h))
            path.append([round(q, 6) for q in (point.x, point.z, -point.y)])
            box(
                (0, y, h * 0.5 - 0.029),
                (width, tread + 0.003, h - 0.058),
                tone(c, 0.795),
                0.009,
            )
            for x in row(n, width / n):
                box(
                    (x, y - 0.018, h - 0.047),
                    (width / n - 0.004, tread + 0.031, 0.094),
                    stain(c, 0.077),
                    0.008,
                )
        for s in sides:
            hand = 0.442 * width * s
            for v in [0, 1 / 3, 2 / 3, 1]:
                y = -tread * ((count - 1) * (1 - v) + 0.5)
                h = rise * ((count - 1) * v + 1)
                cyl((hand, y, h + 0.438), 0.044, 1.016, gun, n=9)
                cyl((hand, y, h + 0.035), 0.088, 0.097, tin, n=10)
            for t in (0.428, 0.941):
                beam(
                    (hand, -tread * (count - 0.5), rise + t),
                    (hand, -0.5 * tread, rise * count + t),
                    0.085,
                    gun,
                    0.01,
                )
    source.model.info.setdefault("stairs", []).append(
        dict(points=path, width=width * 0.84, tread=tread, riser=rise)
    )


def balance_relief(p, scale=1):
    with at(p, scale=scale):
        disk(O, 1.279, 0.243, lab_blue, n=28)
        ring((0, -0.151, 0), 1.213, 0.081, brass, Y, n=28, k=7)
        box((0, -0.202, -0.079), (0.096, 0.114, 1.558), brass, 0.023)
        disk((0, -0.284, 0.467), 0.157, 0.064, gilt, n=12)
        box((0, -0.229, -0.856), (0.793, 0.119, 0.139), brass, 0.024)
        for t in sides:
            beam((0, -0.205, 0.466), (t * 0.748, -0.205, 0.297), 0.103, gilt, 0.011)
            for j in sides:
                stick(
                    (t * 0.703, -0.195, 0.349),
                    (t * 0.703 + j * 0.261, -0.195, -0.308),
                    0.024,
                    gilt,
                    n=7,
                )
            with at((t * 0.703, -0.206, -0.311)):
                turned(
                    O,
                    [
                        (0.081, -0.189),
                        (0.226, -0.091),
                        (0.318, 0),
                        (0.266, 0.017),
                        (0.223, -0.049),
                        (0.081, -0.121),
                    ],
                    gilt,
                    12,
                )


def court():
    edit(
        "Laid out a six-column portico with fluted shafts, a pediment and the scales of justice in relief. The measured court stair meets the raised lobby. A separate long ramp reaches the side door from the street."
    )
    w, d = 17.21, 13.255
    z = 1.264
    h = 6.322
    ash = "c8aa7e"
    plinth(w, d, z, "b29673")
    face = [
        swing_pair(
            0,
            3.496,
            0,
            4.226,
            lab_blue,
            creamery,
            "Lobby",
            "Entry",
            True,
            2,
            depth=2.193,
            kind="walk",
        )
    ]
    face += tall_lights([-5.996, 5.996], 2.827, 1.143, 3.826, lab_blue, 3, 4)
    side = tall_lights(row(4, 3.187), 1.921, 1.141, 4.042, lab_blue, 2, 5)
    right = [
        entry(4.726, 1.541, c=lab_blue, key="Side", stepstone=False),
        *tall_lights([-4.733, -1.592, 1.626], 1.826, 1.156, 4.036, lab_blue, 2, 5),
    ]
    tail = tall_lights(row(5, 3.277), 2.025, 1.124, 4.049, lab_blue, 2, 5)
    level(
        w,
        d,
        z,
        h,
        ash,
        [face, right, tail, side],
        cream_band,
        sockle="c29d72",
        cornice=cream_band,
    )
    for j, l in four_sides(w, d):
        box((0, -0.106, z + h - 0.764), (l + 0.419, 0.319, 0.241), sillstone, 0.014)
        if j in (1, 2, 3):
            for x in row(4 if j == 1 else 5, l / 5.331):
                if j == 1 and x > 3:
                    continue
                box((x, -0.076, z + h - 0.396), (0.278, 0.191, 0.394), creamery, 0.014)
    with at((0, -d * 0.5, 0)):
        with at((0, -1.738, 0)):
            plinth(w, 3.083, z, "d8c19c")
        for x in [-7.561, -5.052, -2.576, 2.576, 5.052, 7.561]:
            doric_column((x, -2.522, z), h - 0.811, 0.424)
        box((0, -1.603, z + h - 0.408), (w + 0.498, 3.501, 0.814), civic_stone, 0.031)
        box((0, -1.634, z + h - 0.029), (w + 0.89, 3.664, 0.154), sillstone, 0.021)
        enamel(
            (0, -3.39, z + h - 0.426),
            "COURT HOUSE",
            0.521,
            lab_blue,
            depth=0.144,
            width=9.021,
        )
        for t in sides:
            lantern_bracket((t * 2.667, -0.089, z + 3.518), 1.766)
        stair_course((0, -3.377, 0), 13.088, 8)
    with at((0, -1.671, 0)):
        gable(
            w,
            d + 3.342,
            z + h,
            3.861,
            civic_stone,
            "526277",
            True,
            cream_band,
            None,
            0.634,
            "seam",
        )
    with at((0, -d * 0.5 - 3.51, z + h + 1.449)):
        balance_relief(O, 1.026)
        for s in sides:
            for k in range(6):
                with at(((2.226 + k * 0.549) * s, 0, -0.644)):
                    box(O, (0.266, 0.246, 0.288), creamery, 0.017)
    with at((w * 0.5, 4.726, 0), rot=(0, 0, P * 0.5)):
        box((0, -1.112, z * 0.5), (2.714, 2.421, z), sillstone, 0.024)
        run = 15.487
        g = atan(z / run)
        with at((-1.302, -1.27, z), rot=(0, -g, 0)):
            box(
                (-hypot(z, run) * 0.5, 0, -0.125),
                (hypot(z, run), 1.974, 0.25),
                sillstone,
                0.026,
            )
            for t in sides:
                for k in range(10):
                    box(
                        (-1.723 * k, 0.921 * t, 0.469),
                        (0.089, 0.121, 0.988),
                        gun,
                        0.013,
                    )
                box((-7.767, 0.921 * t, 0.93), (15.629, 0.117, 0.101), gun, 0.011)
        for j in range(1, 6):
            height = z * (1 - j / 6) - 0.205
            if height > 0.093:
                box(
                    (-1.302 - run * j / 6, -1.267, 0.5 * height),
                    (0.319, 1.469, height),
                    basalt,
                    0.023,
                )
        with at((0, -2.229, z)):
            garden_rail(2.667, 0.923, gun)
        with at((1.293, -1.282, z), rot=(0, 0, P * 0.5)):
            garden_rail(1.841, 0.913, gun)
        socket("Ramp", (-1.302 - run, -1.27, 0))
        socket("RampTop", (-1.302, -1.27, z))
        note(ramps=[dict(foot="Ramp", head="RampTop", width=1.64)])


def post_pillar(p, idx=0):
    with at(p):
        turned(
            O,
            [
                (0.481, 0),
                (0.481, 0.143),
                (0.408, 0.215),
                (0.389, 1.441),
                (0.464, 1.487),
                (0.442, 1.546),
                (0.266, 1.597),
                (0.053, 1.617),
            ],
            station_red,
            19,
        )
        cyl((0, 0, 0.198), 0.443, 0.379, space, n=18, b=0.053)
        for b in (1.369, 1.42):
            ring((0, 0, b), 0.403, 0.026, gun, Z, n=20, k=6)
        box((0, -0.395, 1.217), (0.621, 0.089, 0.201), space, 0.022)
        box((0, -0.439, 1.339), (0.726, 0.167, 0.089), station_red, 0.011)
        box((0, -0.383, 0.829), (0.376, 0.089, 0.429), creamery, 0.014)
        for b in row(4, 0.064):
            box((0, -0.43, b + 0.831), (0.239, 0.028, 0.017), space, 0.005)
        socket("Letter" + str(idx), (0, -0.464, 1.21))


def postal_branch():
    edit(
        "Set a mail drop and hand-painted envelope above two public windows. The paired sorting doors stay independent of the parcel counter. Made the lean-to deep enough for the three-wheel mail truck, with a striped ramp and its own parking stop."
    )
    w, d = 10.488, 9.069
    z = 0.113
    c = "d79767"
    plinth(w, d, z)
    face = [
        swing_pair(
            0,
            2.422,
            0,
            2.867,
            post_blue,
            creamery,
            "Door",
            "Entry",
            True,
            2,
            depth=1.839,
            kind="walk",
        )
    ]
    face += bays([-3.116, 3.116], post_blue, 2.448, 0.936, 1.798, k=3)
    side = bays([-2.643, 0, 2.643], post_blue, 1.837, 1.175, 1.784)
    back = [
        entry(-2.144, 1.372, c=station_red, name="Rear", key="Rear", stepstone=False),
        hatch(1.597, 4.419, 1.189, 1.426, cols=5, fg=post_blue),
    ]
    level(w, d, z, 4.429, c, [face, [], back, side], creamery, post_blue)
    upper = z + 4.429
    slab(w + 0.12, d + 0.141, upper, 0.169, oyster)
    level(
        w,
        d,
        upper,
        3.243,
        "f0c98d",
        [
            bays([-3.517, 3.517], post_blue, 1.627, 0.639, 1.797),
            simple_row([-2.442, 0.14, 2.424], "shut", post_blue, 1.034, 0.998, 1.489),
            bays([-3.417, -1.147, 1.147, 3.417], post_blue, 1.516, 0.831, 1.581),
            bays([-2.714, 0, 2.714], post_blue, 1.482, 0.794, 1.692),
        ],
        creamery,
    )
    hip_roof(w, d, upper + 3.243, 2.861, lab_blue, 0.153, 0.453, creamery, "metal")
    with at((0, -d * 0.5, 0)):
        pullout((0, -0.069, 3.065), 9.893, 1.467, station_red, foam, 17, 0.41)
        box((0, -0.108, 4.032), (7.392, 0.216, 0.811), post_blue, 0.039)
        enamel((0, -0.228, 4.041), "POST OFFICE", 0.514, creamery, width=6.311)
        box((0, -0.111, upper + 1.536), (4.169, 0.22, 2.619), post_blue, 0.135)
        with at((0, -0.315, upper + 1.536)):
            envelope(O, 2.042)
        for i, t in enumerate(sides):
            post_pillar((3.639 * t, -1.533, 0), i)
    with at((7.991, 0.997, 0)):
        a, b = 5.686, 6.594
        plinth(a, b, z)
        level(
            a,
            b,
            z,
            4.721,
            post_blue,
            [
                [
                    swing_pair(
                        0,
                        4.061,
                        0,
                        3.533,
                        station_red,
                        creamery,
                        "Sort",
                        "Dispatch",
                        True,
                        2,
                    )
                ],
                [hatch(0, 4.441, 1.214, 1.733, cols=6)],
                [hatch(0, 3.41, 1.299, 1.717, cols=4)],
                [],
            ],
            oyster,
        )
        drive_specs("Dispatch", 3.312)
        flat_coping(a, b, 4.832, oyster, 0.347, roof_slate, "PostalRoof")
        socket("PostVan", (0, 0.272, z))
        note(
            stalls={
                "PostVan": dict(
                    default=2, fits=[2], lane="Dispatch", yaw=0, approach=8.746
                )
            }
        )
        for s in sides:
            box((1.509 * s, 0, z + 0.011), (0.127, b - 0.422, 0.022), quartz, 0.002)
            for j in range(4):
                box(
                    (s * (a * 0.5 - 0.308), -b * 0.5 - 0.14, 0.231 + j * 0.227),
                    (0.294, 0.127, 0.103),
                    station_red,
                    0.004,
                    (0, s * 0.276, 0),
                )
        envelope((0, -b * 0.5 - 0.167, 4.224), 0.834)
    with at((-4.061, 4.397, 0)):
        downspout(0.065, 0.276, 7.712, -0.058, -0.312)


def reading_room():
    edit(
        "Set reading windows between brick piers along two floors. Glazed the central reading room with a half-round skylight, set bookcases behind the glass, put a return slot beside the door and hung a gilded open book from the lintel."
    )
    w, d = 14.939, 11.621
    h = 4.117
    wall_c = "b26746"
    z = 0.167
    trim_c = board("2d6062")
    plinth(w, d, z)
    face = [
        swing_pair(
            0,
            3.031,
            0,
            3.172,
            trim_c,
            cream_band,
            "Study",
            "Entry",
            True,
            2,
            depth=2.081,
            kind="walk",
        )
    ]
    face += bays([-5.571, -3.419, 3.419, 5.571], trim_c, 1.635, 0.684, 2.731, k=2)
    side = tall_lights(list(row(4, 2.662)), 1.822, 0.779, 2.691, trim_c, 2, 4)
    back = [
        entry(-4.357, 1.389, c=trim_c, name="Rear", key="Staff"),
        hatch(0.968, 5.174, 1.078, 2.303, cols=5, fg=trim_c),
    ]
    level(w, d, z, h, wall_c, [face, side, back, side], sillstone, sockle="d0ab83")
    top = z + h
    slab(w + 0.423, d + 0.44, top, 0.327, sillstone)
    level(
        w,
        d,
        top,
        3.933,
        wall_c,
        [
            bays([-5.571, -3.419, 3.419, 5.571], trim_c, 1.688, 0.548, 2.734),
            side,
            tall_lights(row(5, 2.726), 1.73, 0.819, 2.713, trim_c, 2, 3),
            side,
        ],
        sillstone,
    )
    for j, l in four_sides(w, d):
        for x in ([-4.495, 4.495] if j == 0 else row(5, 2.662)):
            if j == 2:
                continue
            box((x, 0, 4.019), (0.361, 0.425, 8.041), "9d5038", 0.029)
            for b in (0.483, 4.016, 7.944):
                box((x, -0.051, b), (0.547, 0.531, 0.252), sillstone, 0.015)
    with at((0, -d * 0.5, 0)):
        box((0, -0.137, 5.701), (4.536, 0.316, 2.998), sillstone, 0.04)
        box((0, -0.297, 5.764), (4.248, 0.142, 2.716), trim_c, 0.037)
        open_spread((0, -0.497, 5.794), 1.496)
        box((0, -0.326, 3.829), (7.116, 0.541, 0.846), trim_c, 0.043)
        enamel((0, -0.614, 3.823), "LIBRARY", 0.609, oyster, width=5.031)
        for x in (-2.068, 2.068):
            doric_column((x, -0.526, z), 3.36, 0.262, sillstone)
            lantern_bracket((x, -0.837, 2.827), 1.221)
        for x in (-4.497, 4.497):
            with at((x, 0.636, z)):
                box((0, 0.331, 1.564), (3.949, 0.146, 3.074), cedar, 0.017)
                box((0, 0.061, 0.271), (3.956, 0.529, 0.532), drift, 0.018)
                for j in range(3):
                    box(
                        (0, 0, 0.529 + j * 0.797),
                        (3.961, 0.551, 0.091),
                        chestnut,
                        0.013,
                    )
                    with at((0, 0, 0.574 + j * 0.797)):
                        paperbacks(3.871, 0.412, 0.657)
        with at((5.464, -0.781, 0)):
            box((0, 0, 0.071), (1.739, 1.099, 0.143), sillstone, 0.018)
            box((0, 0, 0.737), (1.444, 0.866, 1.357), trim_c, 0.079)
            box((0, -0.444, 1.079), (1.191, 0.069, 0.218), space, 0.02)
            box((0, -0.472, 1.256), (1.367, 0.214, 0.111), brass, 0.022)
            socket("Return", (0, -0.512, 1.073))
    top += 3.933
    for s in sides:
        with at((s * 5.368, 0, top)):
            flat_coping(4.268, d, 0, cream_band, 0.518, roof_slate, "Wing" + str(s))
            coalstack((0, 3.55, 0.139), 1.979, wall_c, n=2)
    with at((0, 0, top)):
        barrel_roof(
            6.928,
            d + 0.42,
            0,
            2.763,
            "T86b4bf",
            trim_c,
            daylight="T7eadbe",
            key="ReadingLight",
            step=1.386,
        )
