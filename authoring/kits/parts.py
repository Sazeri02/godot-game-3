"""Modular fittings for the garage. All labels match the physical attachment."""

from motors import *

GROUPS = []


def group(family, slugs):
    def reg(fn):
        GROUPS.append((family, slugs, fn))
        return fn

    return reg


@group(
    "wheels",
    "road_radial bakery_whitewall alpine_chain rally_spokes orchard_paddle hub_motor dune_balloon race_slick dual_freight log_spikes antique_cart dock_caster mine_steel run_flat river_paddle formula_fan beadlock_mud snow_drum moon_mesh halftrack_conversion",
)
def tires(i, name):
    r = [
        0.37,
        0.344,
        0.418,
        0.375,
        0.668,
        0.32,
        0.518,
        0.335,
        0.476,
        0.566,
        0.524,
        0.184,
        0.343,
        0.42,
        0.476,
        0.368,
        0.497,
        0.521,
        0.591,
        0.36,
    ][i]
    w = [
        0.233,
        0.193,
        0.256,
        0.241,
        0.402,
        0.203,
        0.595,
        0.348,
        0.28,
        0.388,
        0.119,
        0.13,
        0.135,
        0.311,
        0.38,
        0.236,
        0.376,
        0.473,
        0.477,
        0.522,
    ][i]
    socket("Axle", O)
    note(radius_m=r)
    if i == 19:
        tracks((0, 0, -0.39), 1.776, 0.43, 0.78, sky, 4)
        if detail("Forward idler adjuster and double axle plate"):
            for s in sides:
                box((s * 0.236, 0, 0), (0.064, 1.06, 0.156), navy)
                studs((s * 0.284, -0.387, 0), (s * 0.284, 0.387, 0), 4, 0.051, X)
        return
    if i == 10:
        ring(O, 0.478, 0.046, wood, X, 32)
        ring(O, 0.516, 0.023, iron, X, 32)
        cyl(O, 0.091, 0.169, bark, X)
        for j in range(12):
            a = T * j / 12
            stick(O, (0, 0.47 * sin(a), 0.47 * cos(a)), 0.03, oak, 0.018)
    elif i == 12:
        cyl(O, r, w, gun, X, 0.023, 24)
        cyl((-0.056, 0, 0), r * 1.129, 0.046, steel, X, 0.018, 32)
        cyl((0.069, 0, 0), r * 0.859, 0.066, iron, X, n=24)
    elif i == 18:
        for v in row(8, 0.061):
            ring((v, 0, 0), r - 0.021 - (v * 0.84) ** 2, 0.018, steel, X, 28)
        cyl(O, r * 0.416, w, ivory, X, n=24)
        for x, y in circle(12):
            stick(O, (0, x * r, y * r), 0.024, gun)
    else:
        kind = [
            "road",
            "classic",
            "chain",
            "sport",
            "farm",
            "slick",
            "sand",
            "race",
            "road",
            "mud",
            "",
            "slick",
            "",
            "trail",
            "lug",
            "turbine",
            "mud",
            "snow",
            "",
            "",
        ][i]
        color = [
            cream,
            red,
            gun,
            gilt,
            ivory,
            aqua,
            orange,
            indigo,
            steel,
            wood,
            oak,
            red,
            iron,
            navy,
            gold,
            coral,
            red,
            ice,
            steel,
            teal,
        ][i]
        wheel(
            r,
            w,
            color,
            kind,
            [5, 7, 8, 5, 9, 4, 6, 7, 10, 5, 6, 3, 8, 6, 8, 11, 6, 7, 9, 5][i],
        )
        if i == 8:
            with at((-0.337, 0, 0)):
                wheel(r, w, steel, kind, 10)
    if not detail(
        [
            "Chrome dust cap and rim vents",
            "Fender-matched white stripe and half moon hub",
            "Cross-linked snow tensioner",
            "Vented disc brake and red caliper",
            "Cleated field hub and cotter",
            "Fin-cooled electric axle casing",
            "Six deep sand scoops",
            "Knock-off center nut",
            "Full-length hub sleeve and lug ring",
            "Raised timber studs and skid guard",
            "Wood spoke brass ferrules",
            "Swivel yoke and through axle",
            "Tapered flange and rail bolts",
            "Sidewall plates and recessed guard",
            "Six extended paddles",
            "Fan cooling blades",
            "Outer bead retention ring with bolts",
            "Segmented ice cleats",
            "Radial wire cage",
        ][i]
    ):
        return
    x = 0.552 * w
    if i == 0:
        ell((x, 0, 0), (0.047, 0.08, 0.08), chrome)
        ring((x * 0.73, 0, 0), r * 0.523, 0.014, steel, X)
    if i == 1:
        ell((x * 0.89, 0, 0), (0.051, 0.152, 0.152), chrome, n=16)
        ring((x, 0, 0), r * 0.831, 0.014, cream, X)
    if i == 2:
        for a, b in circle(5):
            stick((x * 1.14, 0, 0), (x, a * r * 0.77, b * r * 0.77), 0.013, red)
        ring((x * 1.14, 0, 0), 0.053, 0.012, orange, X)
    if i == 3:
        cyl((x * 0.91, 0, 0), 0.171, 0.019, steel, X)
        for a, b in circle(16):
            bolt((x, 0.142 * a, 0.142 * b), 0.008, X, iron)
        box((x, 0.152, 0), (0.063, 0.074, 0.22), red, 0.027)
    if i in (4, 7, 8, 12):
        cyl(
            (w * 0.51, 0, 0),
            r * 0.209,
            w * 0.88,
            brass if i == 7 else steel,
            X,
            0.014,
            6 if i == 7 else 16,
        )
        for a, b in circle([8, 4, 10, 9][[4, 7, 8, 12].index(i)]):
            bolt((x + 0.01, r * 0.303 * a, r * 0.303 * b), r * 0.042, X, chrome)
        if i == 4:
            stick((w * 0.774, 0, -0.187), (w * 0.774, 0, 0.188), 0.018, iron)
        if i == 7:
            for j in range(3):
                with at(rot=(j * T / 3, 0, 0)):
                    box((w * 0.843, 0, 0.084), (0.039, 0.051, 0.097), brass)
    if i in (5, 15):
        cyl((x, 0, 0), r * 0.426, 0.066, iron if i == 5 else steel, X)
        for j in range(10 if i == 5 else 15):
            with at(rot=(T * j / (10 if i == 5 else 15), 0, 0)):
                box(
                    (x + 0.049, 0, 0.098),
                    (0.049, 0.021, 0.136),
                    aqua if i == 5 else gun,
                    0.008,
                    (0.304, 0, 0),
                )
    if i in (6, 9, 14, 17):
        k = {6: 6, 9: 16, 14: 8, 17: 12}[i]
        for j in range(k):
            with at(rot=(T * j / k, 0, 0)):
                if i == 9:
                    for s in sides:
                        cyl(
                            (w * 0.235 * s, 0, r + 0.046),
                            0.043,
                            0.114,
                            steel,
                            r2=0.009,
                            n=8,
                        )
                else:
                    box(
                        (0, 0, r + (0.082 if i == 14 else 0.029)),
                        (w * 1.1, 0.047, 0.221 if i == 14 else 0.098),
                        teal if i == 14 else steel if i == 17 else rubber,
                        0.011,
                        (
                            (0.32 if i != 17 else 0),
                            0,
                            (-1) ** j * (0.27 if i == 17 else 0),
                        ),
                    )
        if i == 9:
            cyl((x, 0, 0), r * 0.475, 0.06, gun, X)
    if i == 10:
        for a, b in circle(12):
            ell((0, 0.451 * a, 0.451 * b), (0.035, 0.029, 0.029), brass, n=8)
        ring((0.069, 0, 0), 0.082, 0.011, brass, X)
    if i == 11:
        for s in sides:
            beam((s * 0.094, 0, 0), (s * 0.094, 0.064, 0.263), (0.036, 0.088), chrome)
        cyl((0, 0.064, 0.264), 0.124, 0.059, steel)
        cyl((0, 0.064, 0.315), 0.048, 0.14, gun)
        cyl(O, 0.052, 0.247, iron, X)
        socket("Swivel", (0, 0.064, 0.385))
    if i == 13:
        for j in range(12):
            with at(rot=(T * j / 12, 0, 0)):
                box((x, 0, 0.292), (0.058, 0.099, 0.12), slate, 0.024)
        ring((x, 0, 0), 0.231, 0.027, gun, X)
    if i == 16:
        ring((x, 0, 0), 0.26, 0.036, red, X, 28)
        for a, b in circle(16):
            bolt((x + 0.037, 0.26 * a, 0.26 * b), 0.017, X)
    if i == 18:
        for j in range(18):
            with at(rot=(T * j / 18, 0, 0)):
                tube(
                    [
                        (0.239, 0, 0.222),
                        (0.224, 0, 0.535),
                        (0.071, 0, 0.588),
                        (-0.071, 0, 0.588),
                        (-0.224, 0, 0.535),
                        (-0.239, 0, 0.222),
                    ],
                    0.013,
                    chrome,
                    6,
                )


@group(
    "suspension",
    "coilover_standard heavy_springs rally_reservoir twin_dampers leaf_pack cantilever_spring air_bellows hydraulic_strut wishbone torsion_bar long_travel active_leveler",
)
def damper(i, name):
    h = [
        0.56,
        0.772,
        0.68,
        0.71,
        0.223,
        0.743,
        0.498,
        0.846,
        0.363,
        0.151,
        1.085,
        0.905,
    ][i]
    c = [red, gold, sky, orange, gun, green, aqua, blue, teal, slate, red, lilac][i]
    if i in (0, 1, 2, 3, 10):
        for x in ([-0.11, 0.11] if i == 3 else [0]):
            shock(
                (x, 0, 0),
                (x, 0, h),
                [0.069, 0.107, 0.082, 0.075, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.088][
                    i
                ],
                c,
                [5, 7, 6, 5, 6, 6, 6, 6, 6, 6, 10][i],
            )
    if i == 4:
        for j in range(5):
            d = 0.684 - j * 0.112
            for k in range(8):
                a = -d + k * 0.25 * d
                b = a + d * 0.25
                beam(
                    (a, 0, 0.446 * a * a - 0.034 * j),
                    (b, 0, 0.446 * b * b - 0.034 * j),
                    (0.132, 0.032),
                    gun,
                    0,
                )
        for s in sides:
            ring((s * 0.684, 0, 0.211), 0.045, 0.02, iron, Y)
    if i == 5:
        beam((-0.366, 0, 0.05), (0.138, 0, 0.653), 0.086, green)
        beam((0.138, 0, 0.653), (0.39, 0, 0.49), 0.066, green)
        shock((-0.326, 0, 0.109), (0.39, 0, 0.49), 0.071, orange, 6)
        for x, z in ((-0.366, 0.05), (0.138, 0.653), (0.39, 0.49)):
            disk((x, 0, z), 0.066, 0.133, iron)
    if i == 6:
        for z in row(3, 0.148):
            ell((0, 0, z + 0.249), (0.215, 0.215, 0.123), rubber, q=0.78, n=16)
        for z in (0.025, 0.484):
            cyl((0, 0, z), 0.202, 0.054, gun)
    if i in (7, 11):
        cyl((0, 0, h * 0.299), 0.114, h * 0.62, c)
        cyl((0, 0, h * 0.75), 0.059, h * 0.443, chrome)
        for z in (0, h):
            ring((0, 0, z), 0.068, 0.027, steel, Y)
    if i == 8:
        for s in sides:
            beam((s * 0.362, 0.16, 0), (0, -0.294, 0.194), (0.083, 0.092), c)
            cyl((s * 0.362, 0.16, 0), 0.075, 0.192, iron, X)
        cyl((0, -0.294, 0.194), 0.104, 0.148, gun)
        beam((-0.283, 0.078, 0.037), (0.283, 0.078, 0.037), 0.072, c)
    if i == 9:
        tube(
            [
                (-0.73, -0.289, 0.09),
                (-0.73, 0.119, 0.09),
                (-0.62, 0.223, 0.083),
                (0.62, 0.223, 0.083),
                (0.73, 0.119, 0.09),
                (0.73, -0.289, 0.09),
            ],
            0.042,
            steel,
        )
    if detail(
        [
            "Dust cover and castellated locknut",
            "Oversized yellow adjuster rings and steel eyes",
            "Fluid hose to external reservoir",
            "Upper and lower cross brace",
            "Leaf clamp and U bolts",
            "Bronze rocker pin bushings",
            "Pneumatic valve and flanges",
            "Paired hydraulic fittings",
            "Ball joint and crossmember rivets",
            "Split bushings with brackets",
            "Droop limiter strap and rebound collar",
            "Electronic actuator pod and flexible feed",
        ][i]
    ):
        if i in (0, 1, 10):
            for z in (
                [0.123, 0.157, 0.193]
                if i == 0
                else (
                    [0.19, 0.227, 0.547, 0.583]
                    if i == 1
                    else [0.237, 0.271, 0.306, 0.813]
                )
            ):
                cyl((0, 0, z), 0.139 if i == 1 else 0.091, 0.026, brass)
            if i == 10:
                tube(
                    [
                        (0.063, 0, 0.054),
                        (0.127, 0, 0.156),
                        (0.161, 0, 0.712),
                        (0.068, 0, 1.033),
                    ],
                    0.022,
                    rubber,
                )
            for z in (0, h):
                cyl((0, 0, z), 0.034, 0.102, gun, Y)
        if i in (2, 11):
            cyl((0.191, 0, 0.361), 0.058, 0.342, iron if i == 2 else brass)
            curl(
                [
                    (0.191, 0, 0.544),
                    (0.186, 0, 0.721),
                    (0.096, 0, 0.69),
                    (0.024, 0, 0.553),
                ],
                0.014,
                rubber,
            )
            box((0.13, 0, 0.329), (0.177, 0.064, 0.063), steel)
            if i == 11:
                box((-0.102, 0, 0.382), (0.163, 0.155, 0.321), iron)
        if i == 3:
            for z in (0, h):
                cyl((0, 0, z), 0.043, 0.371, gun, X)
        if i == 4:
            box((0, 0, -0.181), (0.283, 0.208, 0.052), steel)
            for s in sides:
                tube(
                    [
                        (s * 0.112, -0.093, -0.217),
                        (s * 0.112, -0.093, 0.061),
                        (s * 0.112, 0.093, 0.061),
                        (s * 0.112, 0.093, -0.217),
                    ],
                    0.012,
                    brass,
                )
        if i == 5:
            for x, z in ((-0.366, 0.05), (0.138, 0.653), (0.39, 0.49)):
                bolt((x, -0.077, z), 0.039, Y, brass)
        if i == 6:
            cyl((0.11, 0, 0.547), 0.036, 0.102, brass)
            for x, y in circle(6):
                bolt((0.167 * x, 0.167 * y, 0.518), 0.021, Z)
        if i == 7:
            for z in (0.07, 0.446):
                disk((0, -0.113, z), 0.036, 0.192, brass)
        if i == 8:
            ell((0, -0.294, 0.264), 0.068, chrome)
            studs((-0.213, 0.078, 0.082), (0.213, 0.078, 0.082), 4, 0.021, Z)
        if i == 9:
            for s in sides:
                cyl((s * 0.445, 0.223, 0.09), 0.083, 0.133, rubber, X)
                box((s * 0.445, 0.223, 0.023), (0.179, 0.239, 0.05), teal)
    socket("Chassis", (0, 0, h))
    socket("Link", O)


@group(
    "power",
    "inline_three inline_four diesel_six v8_blower flat_twin rotary_drive electric_axle hydrogen_stack steam_unit micro_turbine",
)
def power(i, name):
    c = [red, blue, green, orange, gold, sky, aqua, mint, copper, coral][i]
    socket("Cradle")
    socket("Output", (0, 0.4, 0.245))
    if i < 5:
        banks = [0] if i < 3 else [-1, 1]
        num = [3, 4, 6, 4, 1][i]
        l = num * 0.164 + 0.141
        box((0, 0, 0.242), (0.363, l, 0.349), gun, 0.063)
        box((0, 0, 0.068), (0.337, l * 0.88, 0.13), iron, 0.042)
        for s in banks:
            with at((0, 0, 0.297), (0, s * (0.631 if i == 3 else 1.349), 0)):
                for y in row(num, 0.164):
                    cyl((0, y, 0.114), 0.099, 0.251, steel, n=12)
                    stick((-0.078, y, 0.147), (-0.174, y, 0.269), 0.032, gun)
                box((0, 0, 0.276), (0.269, l - 0.028, 0.142), c, 0.044, k=2)
        for x, z, r in (
            (0, 0.218, 0.128),
            (0.141, 0.381, 0.062),
            (-0.153, 0.379, 0.067),
        ):
            disk((x, -l / 2 - 0.037, z), r, 0.084, rubber)
            disk((x, -l / 2 - 0.092, z), r * 0.64, 0.037, steel)
        if i == 3:
            box((0, 0, 0.603), (0.271, 0.386, 0.219), chrome)
            for x in row(3, 0.089):
                disk((x, -0.203, 0.653), 0.042, 0.061, red)
        if detail(
            [
                "Triple header to side pipe",
                "Timing belt, plug leads and oil cap",
                "Turbocharger and fuel rail",
                "Polished twin headers and butterfly intakes",
                "Air-cooled fin stacks and twin plugs",
            ][i]
        ):
            for s in banks:
                s = s or -1
                for y in row(num, 0.164):
                    if i == 4:
                        for x in row(5, 0.037):
                            cyl((s * (x + 0.147), y, 0.33), 0.129, 0.012, gun, X)
                    else:
                        x = s * (0.23 if i == 3 else 0.089)
                        curl(
                            [
                                (x, y, 0.461),
                                (x + s * 0.229, y, 0.396),
                                (x + s * 0.241, y, 0.148),
                                (s * 0.277, y, 0.137),
                            ],
                            0.027,
                            chrome,
                        )
                        bolt((x * 0.8, y, 0.66 if i != 3 else 0.566), 0.019, Z)
                cyl((s * 0.277, 0, 0.137), 0.046, l, chrome, Y)
            if i == 1:
                cyl((0, -0.241, 0.669), 0.049, 0.052, gold)
                tube(
                    [
                        (-0.192, -l / 2 - 0.076, 0.415),
                        (-0.11, -l / 2 - 0.076, 0.151),
                        (0.108, -l / 2 - 0.076, 0.124),
                        (0.19, -l / 2 - 0.076, 0.414),
                    ],
                    0.016,
                    rubber,
                    loop=True,
                )
            if i == 2:
                ring((0.213, -0.21, 0.56), 0.118, 0.051, steel, Y)
                cyl((0.135, 0, 0.496), 0.03, l, brass, Y)
        return
    box((0, 0, 0.055), (0.657, 0.732, 0.115), iron)
    if i in (5, 6, 9):
        axis = X if i == 6 else Y
        cyl((0, 0, 0.328), 0.244, 0.686, c, axis, 0.049, 24)
        cyl((0, 0, 0.328), 0.183, 0.759, gun, axis)
        cyl((0, 0, 0.328), 0.066, 0.912, chrome, axis)
        if i == 6:
            box((0, 0.121, 0.511), (0.347, 0.305, 0.207), teal)
        if i == 5:
            for j in range(3):
                a = T * j / 3
                disk(
                    (0.107 * sin(a), -0.402, 0.328 + 0.107 * cos(a)),
                    0.061,
                    0.108,
                    steel,
                )
        if i == 9:
            lathe(
                (0, 0.31, 0.328),
                [(0.217, 0), (0.139, 0.252), (0.102, 0.251), (0.168, 0.016)],
                gun,
                20,
                Y,
                False,
                True,
            )
    if i == 7:
        for y in row(14, 0.041):
            box((0, y, 0.299), (0.574, 0.038, 0.422), slate, 0.014)
        for s in sides:
            box((0, s * 0.323, 0.299), (0.614, 0.072, 0.457), c)
    if i == 8:
        for s in sides:
            cyl((s * 0.178, 0, 0.335), 0.149, 0.506, copper)
            cyl((s * 0.178, 0, 0.625), 0.044, 0.292, chrome)
            box((s * 0.178, 0, 0.799), (0.224, 0.133, 0.071), gun)
        ring((0, -0.329, 0.369), 0.282, 0.044, red, Y)
        disk((0, -0.329, 0.369), 0.064, 0.159, brass)
    if detail(
        [
            "Triangular rotor plate with studs",
            "Copper busbar and finned casing",
            "Manifold return and service valves",
            "Flywheel spokes and steam crossover",
            "Compressor fan with radial blades",
        ][i - 5]
    ):
        if i == 5:
            with at((0, -0.465, 0.328)):
                star(O, 0.154, brass, 0.031, 3, 0.71)
        if i == 6:
            for x in row(11, 0.044):
                ring((x, 0, 0.328), 0.238, 0.018, iron, X, 18, 5)
            tube(
                [
                    (-0.149, 0.144, 0.594),
                    (-0.149, 0.41, 0.653),
                    (0.197, 0.41, 0.653),
                    (0.197, 0.144, 0.594),
                ],
                0.021,
                copper,
            )
        if i == 7:
            for s in sides:
                stick(
                    (s * 0.184, -0.37, 0.402), (s * 0.184, 0.373, 0.402), 0.03, chrome
                )
                cyl((s * 0.184, -0.329, 0.577), 0.039, 0.16, brass)
        if i == 8:
            for x, y in circle(7):
                stick(
                    (0, -0.33, 0.369),
                    (0.264 * x, -0.33, 0.369 + 0.264 * y),
                    0.019,
                    brass,
                )
            tube(
                [
                    (-0.176, 0.099, 0.562),
                    (-0.176, 0.241, 0.639),
                    (0.176, 0.241, 0.639),
                    (0.176, 0.099, 0.562),
                ],
                0.024,
                chrome,
            )
        if i == 9:
            for j in range(10):
                with at((0, -0.393, 0.328), (0, j * T / 10, 0)):
                    ell((0, 0, 0.124), (0.024, 0.021, 0.083), steel, (0, 0.237, 0))
        for s in sides:
            studs((s * 0.257, -0.293, 0.111), (s * 0.257, 0.293, 0.111), 3, 0.022, Z)


def crate(p, d, c=wood, brace=True):
    w, l, h = d
    with at(p):
        box(O, d, c, 0.026)
        for s in sides:
            for t in sides:
                box(
                    (s * (w * 0.5 - 0.043), t * (l * 0.5 - 0.042), 0),
                    (0.109, 0.109, h + 0.05),
                    tone(c, 0.78),
                    0.011,
                )
                box(
                    (0, s * l * 0.5, t * (h * 0.5 - 0.043)),
                    (w, 0.079, 0.087),
                    tone(c, 1.14),
                )
                box(
                    (s * w * 0.5, 0, t * (h * 0.5 - 0.043)),
                    (0.084, l, 0.087),
                    tone(c, 1.14),
                )
            if brace:
                beam(
                    (-0.411 * w, s * (l * 0.5 + 0.025), -0.379 * h),
                    (0.411 * w, s * (l * 0.5 + 0.025), 0.379 * h),
                    0.074,
                    tone(c, 1.26),
                    0.01,
                )


def frame(w, l, z, c=gun):
    for s in sides:
        box((s * (w * 0.5 - 0.06), 0, z), (0.12, l, 0.128), c, 0.025)
    for y in row(4, (l - 0.126) / 3):
        box((0, y, z), (w, 0.121, 0.116), c, 0.022)


@group(
    "beds",
    "pine_deck alloy_tray drop_side orchard_rack lift_dump stake_fence glass_carrier cattle_cage net_basket fuel_saddle slide_out awning_frame padded_cradle wheel_channels turntable_bed",
)
def beds(i, name):
    w = [
        1.73,
        1.846,
        1.746,
        1.61,
        2.05,
        1.917,
        1.744,
        2.211,
        1.695,
        1.788,
        1.716,
        1.798,
        1.696,
        2.081,
        1.834,
    ][i]
    l = [
        1.76,
        2.1,
        1.879,
        1.64,
        2.548,
        2.796,
        2.091,
        2.672,
        1.707,
        2.197,
        1.866,
        2.105,
        1.92,
        3.4,
        1.911,
    ][i]
    m = w / 2
    n = l / 2
    c = [
        wood,
        steel,
        sky,
        red,
        gold,
        green,
        teal,
        iron,
        orange,
        red,
        gun,
        blue,
        wine,
        steel,
        orange,
    ][i]
    frame(w, l, 0.07)
    socket("Chassis", (0, 0, 0.017))
    box((0, 0, 0.157), (w, l, 0.084), c, 0.018)
    socket("Load", (0, 0, 0.21))
    if i == 0:
        for x in row(8, 0.213):
            box((x, 0, 0.224), (0.209, l, 0.061), oak)
    if i == 1:
        for y in row(12, 0.164):
            box((0, y, 0.211), (w - 0.091, 0.041, 0.033), chrome)
    if i in (2, 3, 4, 5, 7, 8, 11, 13):
        for s in sides:
            x = s * (m - 0.051)
            if i in (2, 4):
                with part("Wall_" + ("A" if s < 0 else "B"), (x, 0, 0.204)):
                    box(
                        (x, 0, 0.408 if i == 2 else 0.562),
                        (0.084, l, 0.414 if i == 2 else 0.755),
                        c,
                        0.034,
                        (0, s * 0.157 if i == 4 else 0, 0),
                    )
            if i in (3, 5, 7, 8, 11):
                h = {3: 0.619, 5: 1.317, 7: 1.448, 8: 0.577, 11: 1.529}[i]
                for y in row(
                    {3: 3, 5: 5, 7: 11, 8: 8, 11: 2}[i],
                    (l - 0.125) / ({3: 2, 5: 4, 7: 10, 8: 7, 11: 1}[i]),
                ):
                    box((x, y, h * 0.5 + 0.185), (0.071, 0.079, h), c)
                for z in row({3: 3, 5: 1, 7: 4, 8: 3, 11: 1}[i], h * 0.283):
                    box(
                        (x, 0, (h * 0.47 if i in (3, 7, 8) else h) + 0.173 + z),
                        (0.08, l, 0.123 if i == 3 else 0.05),
                        wood if i == 3 else c,
                    )
                if i == 11:
                    box(
                        (x * 0.55, 0, 1.828),
                        (0.978, l + 0.164, 0.067),
                        blue,
                        0.025,
                        (0, 0.223 * s, 0),
                    )
            if i == 13:
                for u in sides:
                    box((s * 0.706 + u * 0.17, 0, 0.288), (0.041, l, 0.179), iron)
        if i in (2, 4):
            box((0, -n + 0.04, 0.541), (w, 0.095, 0.68), c)
        if i in (7, 11):
            box((0, 0, 1.624 if i == 7 else 1.89), (w, l, 0.08 if i == 7 else 0.06), c)
    if i in (6, 9, 12):
        for y in (-0.33 * l, 0.33 * l):
            if i == 6:
                for s in sides:
                    beam((s * 0.661, y, 0.211), (s * 0.041, y, 1.642), 0.111, c)
            else:
                arc(
                    (0, y, 0.869 if i == 9 else 0.947),
                    0.649 if i == 9 else 0.711,
                    0.116 if i == 9 else 0.152,
                    c,
                    P,
                    2 * P,
                    F,
                    18,
                    10,
                )
    if i == 10:
        with part("Drawer", (0, 0.326, 0.266)):
            box((0, 0.649, 0.246), (w - 0.137, l - 0.109, 0.086), chrome)
            for s in sides:
                box((s * 0.617, 0.781, 0.301), (0.082, l - 0.179, 0.064), gun)
    if i == 14:
        cyl((0, 0, 0.258), 0.759, 0.115, gun)
        with part("Platter", (0, 0, 0.281)):
            cyl((0, 0, 0.343), 0.899, 0.103, orange, n=32)
    if detail(
        [
            "Countersunk plank nails and end caps",
            "Flush corner loops and edge studs",
            "Two locking catches and tail hinge",
            "Timber gate with hasps",
            "Hydraulic tipping mounts and back plate",
            "Stake sleeves and cross straps",
            "Rubber-lined load bars and glazing stops",
            "Hinged barred end gate",
            "Woven diagonal mesh sides",
            "Twin barrel retaining hoops",
            "Handle and sprung latch",
            "Scalloped valance and support ridge",
            "Foam cushions and rear bolster",
            "Perforated ramps and stops",
            "Rotary pin ring and sector stops",
        ][i]
    ):
        for s in sides:
            x = s * (m - 0.037)
            if i == 0:
                studs(
                    (-0.743, s * (n - 0.104), 0.261),
                    (0.743, s * (n - 0.104), 0.261),
                    8,
                    0.013,
                    Z,
                )
                box((0, s * n, 0.211), (w + 0.025, 0.038, 0.114), steel)
            if i == 1:
                for t in sides:
                    ring((x * 0.96, t * (n - 0.09), 0.238), 0.053, 0.01, gun, Y)
                studs(
                    (x * 0.977, -n + 0.176, 0.197),
                    (x * 0.977, n - 0.176, 0.197),
                    8,
                    0.016,
                    Z,
                )
            if i == 2:
                box((x + s * 0.051, 0.719, 0.51), (0.069, 0.14, 0.196), chrome)
                cyl((s * 0.54, n, 0.222), 0.056, 0.436, gun, X)
            if i == 3:
                for j in range(3):
                    box((0, s * n, 0.306 + j * 0.194), (w, 0.079, 0.129), oak)
                box((x, n + 0.052, 0.59), (0.073, 0.076, 0.245), iron)
            if i == 4:
                for y in row(4, 0.657):
                    box(
                        (x, y, 0.531),
                        (0.146, 0.117, 0.749),
                        orange,
                        0.029,
                        (0, s * 0.157, 0),
                    )
                cyl((s * 0.681, n, 0.101), 0.091, 0.315, gun, X)
                if s == 1:
                    box((0, n, 0.449), (w, 0.084, 0.499), gold)
            if i == 5:
                for y in row(5, (l - 0.125) / 4):
                    box((x, y, 0.351), (0.119, 0.13, 0.247), steel)
                beam((x, -n, 0.312), (x, n, 1.421), 0.041, orange)
            if i == 6:
                box((s * 0.736, 0, 0.298), (0.107, l, 0.144), rubber)
                box((s * 0.348, 0, 1.052), (0.144, l, 0.126), rubber)
            if i == 7:
                for x0 in row(5, 0.198):
                    cyl((s * 0.524 + x0, n, 0.9), 0.027, 1.367, iron)
                box((0, s * n, 0.725), (w, 0.075, 0.087), red)
            if i == 8:
                for y in row(7, 0.224):
                    for t in sides:
                        stick(
                            (x, y - 0.095 * t, 0.211),
                            (x, y + 0.095 * t, 0.708),
                            0.012,
                            sand,
                        )
            if i == 9:
                arc((0, s * l * 0.33, 0.869), 0.651, 0.034, steel, 0, P)
            if i == 10:
                box((s * 0.317, n + 0.591, 0.322), (0.356, 0.054, 0.11), ink)
            if i == 11:
                for y in row(9, l / 9):
                    ell((x, y, 1.697), (0.032, l / 16, 0.135), ivory)
                box((0, s * n, 1.93), (0.123, 0.167, 0.125), white)
            if i == 12:
                ell((s * 0.689, 0, 0.409), (0.158, 0.816, 0.217), blush, q=0.66)
                box((0, s * (n - 0.101), 0.379), (w * 0.796, 0.181, 0.321), rose, 0.086)
            if i == 13:
                for y in row(13, 0.251):
                    box((s * 0.706, y, 0.224), (0.294, 0.057, 0.061), gun)
                box((s * 0.706, -n + 0.18, 0.335), (0.41, 0.185, 0.249), iron)
            if i == 14:
                box((s * 0.664, 0.639, 0.397), (0.116, 0.184, 0.229), gun)
        if i == 14:
            for a, b in circle(16):
                bolt((a * 0.772, b * 0.772, 0.395), 0.031, Z)


@group(
    "trailers",
    "garden_cart enclosed_box tilting_bed caravan horse_float sailboat_bunk logging_dolly tanker_trailer flat_rack refrigerated_pod double_axle_dump folding_camper cable_reel trailer_ski",
)
def trailer(i, name):
    w = [
        1.358,
        1.797,
        1.901,
        1.94,
        1.833,
        1.774,
        1.965,
        1.982,
        2.17,
        1.961,
        2.091,
        1.812,
        1.945,
        1.473,
    ][i]
    l = [
        1.329,
        2.376,
        3.45,
        3.395,
        2.953,
        3.582,
        2.14,
        3.734,
        4.58,
        2.763,
        2.969,
        2.081,
        2.366,
        2.592,
    ][i]
    m = w / 2
    n = l / 2
    c = [
        leaf,
        orange,
        cherry,
        ivory,
        blue,
        ice,
        red,
        chrome,
        navy,
        sky,
        gold,
        mint,
        gun,
        lilac,
    ][i]
    a = [0.14] if i in [0, 1, 3, 5, 11] else [-0.363, 0.623]
    if i == 13:
        for s in sides:
            box((s * 0.673, 0.02, 0.084), (0.231, 2.686, 0.085), wood)
            beam(
                (s * 0.673, -1.305, 0.084),
                (s * 0.673, -1.594, 0.339),
                (0.213, 0.074),
                oak,
            )
            for y in row(2, 1.413):
                beam((s * 0.67, y, 0.057), (s * 0.558, y, 0.616), 0.074, iron)
    else:
        running(w + 0.145, a, 0.302, 0.192, "road", ivory, 0)
    frame(w, l, 0.493)
    box((0, 0, 0.592), (w, l, 0.115), wood if i in (0, 6, 8) else c)
    for s in sides:
        beam((s * m * 0.877, -n + 0.171, 0.475), (0, -n - 0.958, 0.454), 0.086, gun)
        tail_light((s * (m - 0.159), n, 0.529))
        if i != 13:
            for y in a:
                with at((s * (m + 0.067), y, 0.302), scale=(s, 1, 1)):
                    arch(O, 0.302, 0.261, c, 0.04, P - 0.04)
    p = (0, -n - 1.029, 0.464)
    socket("Tow", p)
    box(p, (0.148, 0.32, 0.134), steel, 0.056)
    if i in (0, 4, 6, 10):
        h = [0.326, 1.747, 1.335, 0.907][[0, 4, 6, 10].index(i)]
        for s in sides:
            if i == 6:
                for y in row(2, l - 0.13):
                    box((s * m, y, 0.612 + h / 2), (0.144, 0.117, h), c)
            else:
                box((s * (m - 0.059), 0, 0.646 + h / 2), (0.131, l, h), c, 0.024)
                box(
                    (0, s * (n - 0.059), 0.646 + h / 2), (w - 0.115, 0.125, h), c, 0.025
                )
        if i == 4:
            box((0, 0, 2.36), (w + 0.061, l, 0.354), ivory, 0.154, k=2)
    elif i in (1, 3, 9, 11):
        h = [1.46, 1.827, 1.665, 0.58][[1, 3, 9, 11].index(i)]
        box((0, 0, 0.615 + h / 2), (w, l, h), c, 0.254 if i == 3 else 0.078, k=3)
        if i == 3:
            for s in sides:
                box((s * m, 0, 1.027), (0.036, l - 0.296, 0.316), mint)
                box((s * m, -0.763, 1.775), (0.092, 1.117, 0.663), teal, 0.045)
                box((s * m, n - 0.651, 1.467), (0.093, 0.768, 1.53), oak, 0.043)
        if i == 11:
            box((0, 0, 1.221), (w + 0.043, l + 0.043, 0.185), cream, 0.084)
        if i in (1, 9):
            box((0, n, 0.614 + h / 2), (w - 0.175, 0.105, h - 0.144), white, 0.027)
            cyl((0, n + 0.085, 0.614 + h / 2), 0.031, h - 0.15, steel)
    elif i in (2, 8):
        for x in row(9, w / 9):
            box((x, 0, 0.678), (w / 9 - 0.008, l, 0.08), honey if i == 8 else gun)
        if i == 2:
            for s in sides:
                box(
                    (s * 0.59, n + 0.468, 0.509),
                    (0.51, 1.138, 0.087),
                    steel,
                    0.018,
                    (-0.352, 0, 0),
                )
    elif i == 5:
        for s in sides:
            box(
                (s * 0.397, 0.125, 0.862),
                (0.159, l - 0.351, 0.274),
                teal,
                0.038,
                (0, s * 0.498, 0),
            )
        beam((0, -n - 0.167, 0.47), (0, -n + 0.142, 1.45), 0.121, sky)
    elif i == 7:
        cyl((0, 0, 1.467), 0.842, l - 0.396, chrome, Y, 0.236, 28)
        for s in sides:
            ring((0, s * 0.841, 1.467), 0.844, 0.057, iron, Y)
        cyl((0, 0, 2.299), 0.246, 0.198, orange)
    else:
        for s in sides:
            for t in sides:
                beam((s * 0.771, t * 0.914, 0.634), (s * 0.771, 0, 1.708), 0.128, gold)
            disk((0, s * 0.902, 1.097), 0.07, 1.676, iron, X)
        cyl((0, 0, 1.715), 0.087, 1.93, gun, X)
    if detail(
        [
            "Drop gate, handle and rib straps",
            "Corner channels and double door latches",
            "Traction steps and raised piston",
            "Port windows, hatch and LP tank",
            "Breathing slots and tack box",
            "Bow crank and roller stops",
            "Bunk grips and axle bolster",
            "Valve ladder and drain",
            "Edge lashing loops and twist locks",
            "Insulated vent fan cabinet",
            "Side ribs and tipping latch",
            "Scissor lid and storage pod",
            "Spool guides and keeper collars",
            "Upturned skids and snow rails",
        ][i]
    ):
        box((0, -n - 1.048, 0.56), (0.05, 0.165, 0.056), iron)
        for s in sides:
            if i == 0:
                for y in row(3, 0.522):
                    box((s * m, y, 0.823), (0.064, 0.094, 0.422), gun)
                box((s * 0.387, n, 0.869), (0.263, 0.127, 0.086), cream)
            if i == 1:
                for t in sides:
                    box(
                        (s * (m - 0.027), t * (n - 0.018), 1.328),
                        (0.098, 0.107, 1.571),
                        steel,
                    )
                box((s * 0.371, n + 0.079, 1.378), (0.497, 0.061, 0.082), gun)
            if i == 2:
                for y in row(6, 0.154):
                    box(
                        (s * 0.59, n + 0.477 + y, 0.534 - 0.356 * y),
                        (0.548, 0.075, 0.074),
                        gun,
                    )
                stick(
                    (s * 0.465, -n - 0.239, 0.503),
                    (s * 0.465, -n + 0.365, 0.693),
                    0.046,
                    chrome,
                )
            if i == 3:
                disk((s * (m + 0.053), n - 0.65, 1.863), 0.23, 0.087, teal, X)
                ring((s * (m + 0.076), n - 0.65, 1.863), 0.234, 0.03, chrome, X)
                cyl((s * 0.229, -n - 0.223, 0.796), 0.151, 0.518, red, b=0.08)
                box((s * 0.336, 0.073, 2.45), (0.503, 0.689, 0.121), steel)
            if i == 4:
                for y in row(5, 0.502):
                    box((s * m, y, 1.965), (0.049, 0.333, 0.184), navy)
                box((s * 0.273, -n - 0.233, 0.978), (0.487, 0.431, 0.693), wood)
            if i == 5:
                for y in row(4, 0.885):
                    disk((s * 0.709, y, 0.822), 0.119, 0.167, orange, X)
            if i == 6:
                for y in row(2, l - 0.13):
                    box((s * m, y, 1.744), (0.162, 0.163, 0.252), gun)
                box((0, s * 0.82, 0.736), (w + 0.108, 0.148, 0.181), ink)
            if i == 7:
                cyl((s * 0.283, n - 0.111, 1.625), 0.031, 1.796, gun)
                box((s * 0.74, 0, 1.952), (0.082, 1.883, 0.09), orange)
            if i == 8:
                for y in row(8, 0.591):
                    ring((s * m, y, 0.614), 0.083, 0.02, steel, X, 12, 6)
                box((s * m, n, 0.745), (0.155, 0.136, 0.171), orange)
            if i == 9:
                box((s * 0.331, -n - 0.118, 1.86), (0.67, 0.285, 0.655), white)
                disk((s * 0.331, -n - 0.271, 1.86), 0.25, 0.057, gun)
                for j in range(5):
                    box(
                        (s * 0.331, -n - 0.315, 1.663 + 0.098 * j),
                        (0.451, 0.035, 0.035),
                        steel,
                    )
            if i == 10:
                for y in row(5, 0.63):
                    box((s * m, y, 1.088), (0.107, 0.094, 0.936), orange)
                cyl((s * 0.654, n + 0.075, 0.567), 0.083, 0.317, steel, X)
            if i == 11:
                for t in sides:
                    beam(
                        (s * m, t * 0.824, 0.719),
                        (s * m, -t * 0.824, 1.181),
                        0.065,
                        gun,
                    )
                box((s * 0.257, -n - 0.227, 0.791), (0.469, 0.423, 0.397), bark, 0.041)
            if i == 12:
                cyl((s * 0.808, 0, 1.718), 0.186, 0.103, red, X)
                box((s * 0.785, 0.033, 0.773), (0.068, 1.895, 0.088), ink)
            if i == 13:
                tube(
                    [
                        (s * m, -n + 0.031, 0.613),
                        (s * m, -0.988, 1.045),
                        (s * m, 0.918, 1.045),
                        (s * m, n, 0.612),
                    ],
                    0.035,
                    chrome,
                )
        if i == 5:
            winch((0, -n + 0.173, 1.376), 0.342, 0.097)
        if i == 7:
            for z in row(7, 0.242):
                cyl((0, n - 0.118, 1.587 + z), 0.026, 0.611, steel, X)
            disk((0, n, 0.809), 0.148, 0.261, teal)
    socket("Deck", (0, 0, 0.72 if i in (2, 8) else 0.66))


@group(
    "lifting",
    "pickup_jib knuckleboom pallet_forks tail_lift roof_davit bale_spear scissor_table gantry_hook bucket_loader log_grapple",
)
def lifters(i, name):
    if i == 0:
        hoist(O, 1.604, orange)
    if i == 1:
        cyl((0, 0, 0.096), 0.339, 0.191, gun)
        beam((0, 0, 0.153), (0, 0.37, 1.463), 0.216, orange)
        with part("Elbow", (0, 0.37, 1.463)):
            beam((0, 0.37, 1.463), (0, 1.855, 0.873), 0.172, gold)
            cyl((0, 0.37, 1.463), 0.159, 0.322, iron, X)
            winch((0, 1.852, 0.825), 0.312, 0.111)
    if i in (2, 3, 5):
        box((0, 0, 0.403), (1.53, 0.119, 0.396), gun)
        for s in sides:
            if i == 2:
                box((s * 0.431, 0, 0.495), (0.131, 0.127, 0.992), gold)
                box((s * 0.431, -0.677, 0.059), (0.157, 1.426, 0.074), steel)
            if i == 3:
                beam(
                    (s * 0.577, 0.027, 0.422), (s * 0.577, -0.516, 0.061), 0.088, orange
                )
                box((s * 0.417, -1.071, 0.046), (0.843, 1.231, 0.087), gun)
            if i == 5:
                stick(
                    (s * 0.507, 0, 0.373), (s * 0.507, -0.793, 0.373), 0.052, gun, 0.009
                )
        if i == 5:
            stick((0, 0, 0.517), (0, -1.48, 0.517), 0.069, red, 0.011)
    if i == 4:
        box((0, 0, 0.051), (0.523, 0.448, 0.11), teal)
        tube(
            [(0, 0, 0), (0, 0, 0.973), (0, -0.171, 1.086), (0, -1.254, 1.235)],
            0.078,
            gun,
        )
        stick((0, -1.254, 1.239), (0, -1.254, 0.486), 0.016, iron)
    if i == 6:
        for z in (0.064, 1.177):
            box((0, 0, z), (1.331, 1.918, 0.127), iron)
        for s in sides:
            for t in sides:
                beam(
                    (s * 0.548, t * 0.829, 0.114),
                    (s * 0.548, -t * 0.829, 1.157),
                    0.108,
                    gold,
                )
    if i == 7:
        for s in sides:
            box((s * 0.831, 0, 0.892), (0.116, 0.143, 1.787), red)
            box((s * 0.831, 0, 0.076), (0.266, 0.716, 0.135), gun)
        box((0, 0, 1.768), (1.897, 0.17, 0.162), red)
        cyl((0, 0, 1.551), 0.179, 0.284, iron, Y)
    if i in (8, 9):
        cyl((0, 0, 1.133), 0.138, 1.733, iron, X)
        if i == 8:
            box((0, 0, 0.735), (1.787, 0.162, 0.916), gold, 0.069)
            box((0, -0.473, 0.271), (1.787, 1.048, 0.131), gold)
            for s in sides:
                with at((s * 0.861, 0, 0), (0, 0, P / 2)):
                    poly([(-1, 0.302), (0, 0.237), (0, 1.136)], 0, 0.097, gold, F)
        else:
            for s in sides:
                with part("Claw_" + ("A" if s < 0 else "B"), (0, 0, 1.117)):
                    for x in row(3, 0.697):
                        arc(
                            (x, 0, 0.656),
                            0.56,
                            0.079,
                            orange,
                            0 if s == 1 else P,
                            P if s == 1 else T,
                            X,
                        )
    if detail(
        [
            "Radial bolt foot and mast reinforcement",
            "Elbow piston and tri-link shackle",
            "Fork latch and retaining cage",
            "Fold-out grip ribs and swivel joint",
            "Davit stay and safety hook",
            "Tine collars and reinforcing web",
            "Scissor pins and control box",
            "Twin chain lines and lifting hook",
            "Digging teeth and cheek wear strips",
            "Coupling head and hinge caps",
        ][i]
    ):
        if i == 0:
            for x, y in circle(8):
                bolt((x * 0.341, y * 0.341, 0.188), 0.025, Z)
            beam((0, 0.339, 0.17), (0, 0.061, 0.786), 0.105, gun)
        if i == 1:
            stick((0, 0.189, 1.035), (0, 1.406, 1.096), 0.046, chrome)
            ring((0, 1.827, 0.644), 0.087, 0.027, iron, Y)
        if i == 2:
            for x in row(8, 0.197):
                box((x, 0, 0.736), (0.046, 0.123, 0.606), iron)
            box((0, 0, 1.062), (1.526, 0.134, 0.074), steel)
        if i == 3:
            for y in row(8, 0.137):
                box((0, -1.061 + y, 0.102), (1.606, 0.045, 0.023), chrome)
            cyl((0, -0.506, 0.071), 0.079, 1.688, gun, X)
        if i == 4:
            stick((0, 0, 0.476), (0, -0.926, 1.197), 0.033, teal)
            arc((0.047, -1.254, 0.377), 0.119, 0.026, red, 0.5 * P, 2.07 * P)
        if i == 5:
            for x in (-0.507, 0, 0.507):
                disk((x, -0.075, 0.517 if x == 0 else 0.373), 0.109, 0.166, steel)
            beam((-0.657, 0, 0.563), (0.657, 0, 0.657), 0.096, red)
        if i == 6:
            cyl((0, 0, 0.636), 0.101, 1.397, gun, X)
            box((0.681, 0.219, 1.101), (0.196, 0.272, 0.19), teal)
            bolt((0.793, 0.216, 1.113), 0.053, X, red)
        if i == 7:
            for s in sides:
                stick((s * 0.103, 0, 1.492), (s * 0.103, 0, 0.753), 0.024, gun)
            box((0, 0, 0.714), (0.287, 0.107, 0.188), gold)
            arc((0.077, 0, 0.481), 0.149, 0.035, iron, 0.644 * P, T + 0.038)
        if i == 8:
            for x in row(7, 0.258):
                box((x, -1.061, 0.224), (0.119, 0.327, 0.087), gun, 0.014, (0.19, 0, 0))
            for s in sides:
                beam((s * 0.899, -0.971, 0.307), (s * 0.899, 0, 1.191), 0.087, orange)
        if i == 9:
            box((0, 0, 1.292), (0.647, 0.268, 0.198), gun)
            for s in sides:
                bolt((s * 0.893, 0, 1.133), 0.103, X)
    socket("Base")


@group(
    "rigging",
    "hand_crank hydraulic_drum electric_winch double_sheave fairlead corner_pulley capstan chain_block",
)
def rigging(i, name):
    if i <= 2:
        w = [0.304, 0.827, 0.593][i]
        winch((0, 0, 0.198), w, [0.092, 0.141, 0.117][i])
        if detail(
            [
                "Folded hand crank and winding grip",
                "Ram and paired oil connections",
                "Outboard motor, control box and cable outlet",
            ][i]
        ):
            if i == 0:
                beam((0.188, 0, 0.198), (0.25, 0, 0.382), 0.041, gun)
                cyl((0.327, 0, 0.386), 0.052, 0.168, wood, X)
            if i == 1:
                cyl((0.547, 0, 0.196), 0.153, 0.238, red, X)
                for s in sides:
                    tube(
                        [
                            (0.569, s * 0.071, 0.292),
                            (0.569, s * 0.071, 0.405),
                            (0.881, s * 0.071, 0.402),
                            (0.942, s * 0.071, 0.212),
                        ],
                        0.023,
                        iron,
                    )
            if i == 2:
                cyl((0.419, 0, 0.194), 0.116, 0.202, gun, X)
                box((0.33, 0, 0.338), (0.246, 0.183, 0.139), red)
                box((0, -0.193, 0.147), (0.289, 0.059, 0.117), steel)
                box((0, -0.223, 0.145), (0.239, 0.018, 0.049), ink)
    if i == 3:
        for s in sides:
            ring((0, s * 0.055, 0.228), 0.15, 0.037, gold, Y)
            disk((0, s * 0.055, 0.228), 0.146, 0.071, gun)
            box((0, s * 0.134, 0.294), (0.101, 0.049, 0.491), red)
        if detail("Keeper ring, axle and rope return"):
            ring((0, 0, 0.561), 0.089, 0.025, iron, X)
            disk((0, 0, 0.224), 0.064, 0.373, steel)
            arc((0, -0.056, 0.228), 0.188, 0.022, oak, P, T)
    if i == 4:
        for z in (0.049, 0.225):
            cyl((0, 0, z), 0.041, 0.524, chrome, X)
        for s in sides:
            box((s * 0.28, 0, 0.135), (0.059, 0.126, 0.273), iron)
        if detail("Vertical rollers with exposed axle bolts"):
            for s in sides:
                cyl((s * 0.218, -0.068, 0.138), 0.041, 0.263, steel)
                bolt((s * 0.218, -0.068, 0.271), 0.028, Z)
    if i == 5:
        cyl((0, 0, 0.077), 0.183, 0.119, gun)
        ring((0, 0, 0.084), 0.162, 0.044, orange)
        if detail("Corner bracket, grooved guide and pivot lock"):
            poly(
                [(-0.267, -0.239), (0.286, 0.254), (-0.267, 0.254)], 0.164, 0.061, gold
            )
            bolt((0, 0, 0.21), 0.061, Z)
            arc((0, 0, 0.079), 0.195, 0.021, wood, -P / 2, 0, Z)
    if i == 6:
        lathe(
            O,
            [
                (0.302, 0),
                (0.29, 0.076),
                (0.186, 0.147),
                (0.169, 0.334),
                (0.218, 0.394),
                (0.22, 0.439),
            ],
            gun,
            24,
        )
        if detail("Braided capstan coil and flange pins"):
            tube(
                [
                    (0.198 * cos(k * 0.314), 0.198 * sin(k * 0.314), 0.149 + k * 0.0031)
                    for k in range(61)
                ],
                0.029,
                sand,
                8,
            )
            for x, y in circle(6):
                bolt((x * 0.159, y * 0.159, 0.451), 0.033, Z)
    if i == 7:
        disk((0, 0, 0.418), 0.188, 0.153, orange)
        disk((0, -0.079, 0.418), 0.109, 0.063, iron)
        for j in range(8):
            ring((0, 0, 0.267 - j * 0.071), 0.053, 0.014, gun, X if j % 2 else Y, 10, 5)
        if detail("Forged hook and central chain block catch"):
            arc((0.047, 0, -0.379), 0.097, 0.024, steel, 0.714 * P, T + 0.437)
            ring((0, 0, 0.622), 0.095, 0.023, gun, Y)
            bolt((0, -0.121, 0.412), 0.048, Y)
    socket("Frame", O)


@group(
    "restraints",
    "ratchet_tie recoil_spool hook_chain bungee_pair clevis_pin anchor_eye load_binder rope_coil cam_buckle cargo_mesh wheel_chock clamp_foot",
)
def tie(i, name):
    if i in (0, 1, 7, 8):
        if i in (0, 1):
            cyl(O, 0.159, 0.086, orange, Y)
            disk(O, 0.047, 0.099, umber)
            for j in range(4):
                ring((0, -0.043, 0), 0.064 + j * 0.025, 0.004, coral, Y, 24, 5)
            box((0.236, 0, -0.152), (0.475, 0.086, 0.012), orange)
        if i == 7:
            for z in row(5, 0.034):
                ring((0, 0, z), 0.253, 0.019, sand, Z, 28, 7)
        if i == 8:
            box(O, (0.547, 0.073, 0.017), teal)
            box((-0.24, 0, 0.014), (0.213, 0.075, 0.023), teal)
        if detail(
            [
                "Ratchet handle, buckle frame and toothed drum",
                "Spring case and knurled feed",
                "",
                "",
                "",
                "",
                "",
                "Cross-wrap and trailing bight",
                "Hinged friction tab and stitching",
            ][i]
        ):
            if i == 0:
                with at((0.395, 0, -0.142)):
                    for s in sides:
                        box((0, s * 0.056, 0), (0.181, 0.017, 0.072), brass)
                    disk(O, 0.046, 0.141, steel)
                    box(
                        (0.011, 0, 0.059),
                        (0.159, 0.131, 0.021),
                        gilt,
                        0.009,
                        (0, -0.203, 0),
                    )
            if i == 1:
                for s in sides:
                    disk((0, s * 0.068, 0), 0.179, 0.047, iron)
                ring((0, -0.103, 0), 0.103, 0.014, orange, Y)
                box((0.368, 0, -0.146), (0.045, 0.127, 0.044), ink)
            if i == 7:
                for s in sides:
                    for a in row(3, 0.028):
                        ring((a, s * 0.252, 0), 0.091, 0.014, red, X)
                curl(
                    [
                        (0.251, 0, 0.048),
                        (0.362, 0.019, 0.019),
                        (0.441, -0.271, -0.04),
                        (0.62, -0.14, -0.048),
                    ],
                    0.019,
                    sand,
                )
            if i == 8:
                for s in sides:
                    box((0.073, s * 0.048, 0.025), (0.129, 0.018, 0.071), steel)
                    studs(
                        (-0.273, s * 0.026, 0.027),
                        (-0.158, s * 0.026, 0.027),
                        6,
                        0.004,
                        Z,
                        ivory,
                    )
                box(
                    (0.081, 0, 0.052),
                    (0.127, 0.079, 0.026),
                    brass,
                    0.009,
                    (0, 0.191, 0),
                )
    if i in (2, 3):
        if i == 2:
            for j in range(12):
                with at(((j - 5.5) * 0.079, 0, 0), scale=(1.49, 1, 1)):
                    ring(O, 0.036, 0.009, gun, Y if j % 2 else Z, 12, 6)
        else:
            for s in sides:
                curl(
                    [
                        (-0.45, 0, 0.081),
                        (-0.156, s * 0.08, -0.084),
                        (0.335, s * 0.164, -0.087),
                        (0.45, 0, 0.081),
                    ],
                    0.017,
                    red if s < 0 else orange,
                )
        if detail("Opposed steel terminal hooks with protective ends"):
            for s in sides:
                with at((s * 0.483, 0, 0.072 if i == 3 else 0), scale=(s, 1, 1)):
                    arc((0.046, 0, 0.046), 0.057, 0.013, chrome, -P / 2, P * 0.884)
                    stick(
                        (-0.023, 0, 0), (0.057, 0, 0), 0.021, rubber if i == 3 else gun
                    )
    if i == 4:
        arc(O, 0.091, 0.029, gun, 0, P)
        for s in sides:
            cyl((s * 0.091, 0, -0.069), 0.029, 0.14, gun)
            cyl((s * 0.091, 0, -0.147), 0.047, 0.067, gun, X)
        if detail("Threaded cotter with finger eye"):
            cyl((0, 0, -0.147), 0.019, 0.321, brass, X)
            ring((0.176, 0, -0.147), 0.031, 0.013, orange, Y)
    if i == 5:
        box(O, (0.239, 0.17, 0.044), gun)
        ring((0, 0, 0.079), 0.078, 0.018, chrome, Y)
        if detail("Four anchor screws and folded keeper plate"):
            for s in sides:
                studs(
                    (-0.091, s * 0.062, 0.025), (0.091, s * 0.062, 0.025), 2, 0.016, Z
                )
            box((0, 0, 0.034), (0.138, 0.074, 0.026), steel)
    if i == 6:
        cyl(O, 0.042, 0.439, red, X)
        cyl(O, 0.021, 0.751, chrome, X)
        if detail("Turnbuckle eyes, lever and rubber grip"):
            for s in sides:
                ring((s * 0.402, 0, 0), 0.052, 0.016, gun, Y)
            beam(O, (0.18, 0, 0.206), 0.032, red)
            capsule((0.18, 0, 0.206), (0.217, 0, 0.268), 0.022, rubber)
    if i == 9:
        for x in row(8, 0.189):
            stick((x, -0.657, 0), (x, 0.657, 0), 0.013, orange)
        for y in row(8, 0.189):
            stick((-0.657, y, 0.014), (0.657, y, 0.014), 0.013, orange)
        if detail("Corner anchors and reinforced perimeter"):
            for s in sides:
                for t in sides:
                    ring((s * 0.692, t * 0.687, 0), 0.058, 0.011, steel)
                box((s * 0.661, 0, 0), (0.048, 1.35, 0.04), iron)
                box((0, s * 0.661, 0), (1.35, 0.048, 0.04), iron)
    if i == 10:
        outline = [(-0.216, 0), (0.196, 0), (0.195, 0.244), (0.086, 0.244)]
        if refined():
            outline = [
                (-0.216, 0),
                (0.196, 0),
                (0.196, 0.223),
                (0.176, 0.244),
                (0.101, 0.244),
                (0.072, 0.227),
                (0.035, 0.148),
                (-0.027, 0.082),
                (-0.113, 0.043),
                (-0.198, 0.029),
            ]
        poly(outline, 0, 0.264, gold, F)
        if detail("Grip strips and molded handle"):
            for x in row(6, 0.064):
                box((x, 0, -0.013), (0.038, 0.276, 0.031), rubber)
            ring((0.209, 0, 0.136), 0.054, 0.019, iron, Y)
    if i == 11:
        box((0, 0, 0.212), (0.07, 0.075, 0.437), gun)
        for z in (0.028, 0.401):
            box((0.095, 0, z), (0.234, 0.091, 0.063), gun)
        if detail("Threaded pad, pressure screw and sliding cross pin"):
            cyl((0.161, 0, 0.308), 0.021, 0.45, steel)
            cyl((0.161, 0, 0.118), 0.066, 0.051, rubber)
            cyl((0.161, 0, 0.513), 0.013, 0.245, chrome, Y)
    socket("Tie")


@group(
    "structure",
    "square_rail c_section angle_stock slotted_rail telescopic_spar i_beam truss_span diagonal_brace tee_joint cross_joint elbow_joint pivot_plate hinge_pair swing_arm ladder_frame half_cage roof_basket tow_bar",
)
def structural(i, name):
    c = [
        teal,
        iron,
        steel,
        orange,
        blue,
        red,
        gold,
        navy,
        steel,
        teal,
        iron,
        gun,
        orange,
        red,
        gun,
        orange,
        gun,
        iron,
    ][i]
    if i in (0, 1, 2, 3, 4, 5):
        if i in (0, 3, 4):
            box(O, (1.417, 0.125, 0.122), c, 0.014)
        if i in (1, 2, 5):
            box((0, -0.06 if i != 5 else 0, 0), (1.54, 0.036, 0.18), c, 0.008)
            for s in ((-1,) if i == 2 else sides):
                box((0, 0, s * 0.089), (1.54, 0.156, 0.037), c, 0.009)
        if i == 4:
            box((0.969, 0, 0), (0.617, 0.091, 0.093), steel)
        if detail(
            [
                "Square end sockets and locking rivets",
                "Web bolt strip",
                "Gussets along angle flange",
                "Drilled slot insets",
                "Locking pin and sliding boot",
                "Flange stiffener ribs",
            ][i]
        ):
            for s in sides:
                if i == 0:
                    box((s * 0.71, 0, 0), (0.019, 0.082, 0.084), ink)
                    bolt((s * 0.623, 0, 0.068), 0.031, Z)
                if i == 2:
                    for x in row(2, 0.269):
                        with at((s * 0.518 + x, 0, 0), (0, 0, P / 2)):
                            poly(
                                [(-0.044, 0.064), (-0.044, -0.071), (0.074, -0.071)],
                                0,
                                0.029,
                                steel,
                                F,
                            )
                if i == 4:
                    box((s * 0.639, 0, 0), (0.077, 0.152, 0.151), gun)
            if i == 1:
                studs((-0.684, -0.086, 0), (0.684, -0.086, 0), 9, 0.026, Y)
            if i == 3:
                for x in row(9, 0.148):
                    box((x, -0.064, 0), (0.083, 0.013, 0.049), ink, 0.006)
            if i == 4:
                disk((0.636, 0, 0), 0.031, 0.24, brass)
            if i == 5:
                for x in row(5, 0.33):
                    box((x, 0, 0), (0.026, 0.138, 0.157), cherry)
    if i in (6, 7):
        box((0, 0, -0.143), (1.872, 0.087, 0.084), c)
        if i == 6:
            box((0, 0, 0.143), (1.872, 0.087, 0.084), c)
            for j in range(10):
                beam(
                    (-0.894 + j * 0.178, 0, 0.144 * (-1) ** j),
                    (-0.894 + (j + 1) * 0.178, 0, -0.144 * (-1) ** j),
                    0.044,
                    c,
                )
        else:
            beam((-0.894, 0, -0.143), (0.844, 0, 0.573), 0.069, c)
            beam((0.844, 0, -0.143), (0.844, 0, 0.573), 0.081, c)
        if detail("End fishplates and paired locking bolts"):
            for s in sides:
                box(
                    (s * 0.897, 0, 0 if i == 6 else -0.134),
                    (0.124, 0.108, 0.362 if i == 6 else 0.146),
                    gun,
                )
                studs(
                    (s * 0.897, -0.059, -0.152),
                    (s * 0.897, -0.059, 0.152 if i == 6 else -0.088),
                    2,
                    0.022,
                    Y,
                )
    if i in (8, 9, 10):
        box(
            (0.094 if i == 10 else 0, 0, 0),
            (0.314 if i == 10 else 0.502, 0.118, 0.121),
            c,
        )
        box(
            (0, 0, 0 if i == 9 else 0.133), (0.116, 0.112, 0.56 if i == 9 else 0.348), c
        )
        if detail("Gussetted center, through-pin and outer screw holes"):
            box((0, -0.072, 0.021), (0.171, 0.043, 0.182), steel)
            disk((0, -0.105, 0.021), 0.043, 0.044, iron)
            bolt((0.19, -0.071, 0), 0.021, Y)
            bolt((0, -0.073, 0.221), 0.022, Y)
            if i != 10:
                bolt((-0.19, -0.072, 0), 0.021, Y)
    if i == 11:
        box(O, (0.479, 0.47, 0.075), gun)
        cyl((0, 0, 0.062), 0.203, 0.097, red)
        if detail("Bearing peg and radial fastener array"):
            cyl((0, 0, 0.161), 0.055, 0.15, chrome)
            for x, y in circle(8):
                bolt((x * 0.149, y * 0.149, 0.119), 0.022, Z)
    if i == 12:
        for s in sides:
            box((s * 0.116, 0, 0), (0.207, 0.306, 0.034), c)
        cyl(O, 0.048, 0.359, steel, Y)
        if detail("Interleaved knuckles and countersunk flange screws"):
            for y in row(3, 0.104):
                cyl((0, y, 0), 0.064, 0.093, orange, Y)
            for s in sides:
                studs(
                    (s * 0.152, -0.112, 0.019), (s * 0.152, 0.112, 0.019), 3, 0.022, Z
                )
    if i == 13:
        beam(O, (0.683, 0, 0.079), 0.116, c)
        beam((0.683, 0, 0.079), (1.11, 0, 0.447), 0.109, c)
        if detail("Offset bearing eyes and support strut"):
            for p in (O, (1.11, 0, 0.447)):
                disk(p, 0.128, 0.217, iron)
            stick((0.26, 0, -0.053), (1.048, 0, 0.293), 0.032, steel)
    if i in (14, 15, 16):
        if i == 14:
            frame(1.342, 2.741, 0)
        if i == 15:
            for y in row(2, 1.114):
                tube(
                    [
                        (-0.694, y, 0),
                        (-0.637, y, 1.016),
                        (-0.577, y, 1.17),
                        (0.577, y, 1.17),
                        (0.637, y, 1.016),
                        (0.694, y, 0),
                    ],
                    0.053,
                    c,
                )
            for s in sides:
                stick((s * 0.548, -0.554, 1.17), (s * 0.548, 0.554, 1.17), 0.038, c)
        if i == 16:
            frame(1.498, 1.641, 0)
            for s in sides:
                box((s * 0.721, 0, 0.11), (0.049, 1.587, 0.277), iron)
                box((0, s * 0.783, 0.125), (1.482, 0.074, 0.271), iron)
        if detail(
            [
                "Center cross truss, bracket plates",
                "Occupant roll cage diagonal and feet",
                "Basket ribs, plinths and light bar",
            ][i - 14]
        ):
            for s in sides:
                if i == 14:
                    beam((s * 0.581, -0.441, 0), (-s * 0.581, 0.441, 0), 0.069, teal)
                    for t in sides:
                        box((s * 0.614, t * 1.119, 0.071), (0.165, 0.261, 0.056), steel)
                if i == 15:
                    beam((s * 0.67, 0.556, 0.072), (-s * 0.565, 0.556, 1.141), 0.064, c)
                    for t in sides:
                        box((s * 0.681, t * 0.557, 0), (0.23, 0.181, 0.084), iron)
                if i == 16:
                    for x in row(3, 0.208):
                        box((s * 0.327 + x, 0, 0), (0.061, 1.536, 0.053), slate)
                    for t in sides:
                        box((s * 0.569, t * 0.652, -0.103), (0.144, 0.114, 0.137), gun)
            if i == 16:
                box((0, -0.828, 0.176), (1.181, 0.093, 0.087), lamp)
    if i == 17:
        for s in sides:
            beam((s * 0.699, 0.486, 0), (0, -0.551, 0), 0.112, c)
        if detail("Forged ball, central brace and clevis ends"):
            box((0, 0.116, 0), (0.917, 0.098, 0.1), gun)
            ell((0, -0.573, 0), 0.091, chrome)
            for s in sides:
                ring((s * 0.725, 0.53, 0), 0.086, 0.029, steel)
    socket("Datum", O)


@group(
    "containers",
    "open_skip insulated_bin tool_locker round_tank livestock_pod produce_bin canvas_tub secure_safe folding_box tip_hopper",
)
def containers(i, name):
    w = [1.41, 1.19, 1.44, 1.234, 1.451, 1.21, 1.318, 1.274, 1.208, 1.481][i]
    l = [1.617, 1.39, 0.686, 1.661, 1.59, 1.339, 1.172, 1.341, 1.207, 1.588][i]
    h = [0.79, 0.884, 0.724, 0.923, 1.287, 0.849, 0.761, 1.109, 0.617, 0.977][i]
    c = [orange, ice, teal, sky, cream, wood, green, slate, gold, red][i]
    box((0, 0, 0.068), (w, l, 0.136), gun)
    socket("Base")
    if i in (0, 5, 6, 8, 9):
        for s in sides:
            a = 0.147 if i in (0, 9) else 0
            box(
                (s * (w * 0.5 - 0.058), 0, h * 0.5 + 0.111),
                (0.096, l, h),
                c,
                0.027,
                (0, s * a, 0),
            )
            box(
                (0, s * (l * 0.5 - 0.051), h * 0.5 + 0.106),
                (w - 0.058, 0.096, h),
                c,
                0.026,
                (-s * a, 0, 0),
            )
            if i == 5:
                for z in row(4, 0.197):
                    box((s * w * 0.5, 0, z + 0.516), (0.041, l, 0.151), honey)
        socket("Interior", (0, 0, 0.144))
    elif i == 3:
        cyl((0, 0, 0.737), 0.612, l, c, Y, 0.131, 24)
        for s in sides:
            ring((0, s * 0.42, 0.726), 0.612, 0.048, iron, Y)
        cyl((0, 0, 1.36), 0.154, 0.09, navy)
    elif i == 4:
        for s in sides:
            for y in row(9, 0.179):
                cyl((s * 0.694, y, 0.747), 0.029, h, steel)
            for x in row(7, 0.189):
                cyl((x, s * 0.762, 0.748), 0.029, h, steel)
        box((0, 0, 1.421), (w, l, 0.119), c)
    else:
        box((0, 0, h * 0.5 + 0.122), (w, l, h), c, 0.078, k=2)
        if i == 2:
            for z in row(3, 0.214):
                box((0, -l / 2, 0.484 + z), (1.369, 0.066, 0.196), sky)
        if i == 7:
            box((0, -l * 0.51, 0.699), (1.12, 0.157, 0.959), gun)
            ring((0, -0.797, 0.727), 0.239, 0.032, chrome, Y)
        if i == 1:
            with part("Cover", (0, l * 0.5, h + 0.089)):
                box((0, 0, h + 0.171), (w + 0.053, l + 0.058, 0.179), white, 0.055)
    if detail(
        [
            "Skip lifting lugs and wear plates",
            "Folding handles, catch and ice seal",
            "Drawer pulls and lock plate",
            "Tank level sight and filler neck",
            "Door frame and sliding bar lock",
            "Ventilated corner battens and foot pads",
            "Rolled rim with textile patches",
            "Three spoke combination wheel and hinges",
            "Offset folding joints and catches",
            "Bottom door pivots and hazard marks",
        ][i]
    ):
        for s in sides:
            if i == 0:
                disk((s * 0.723, 0, 0.698), 0.116, 0.166, gun, X)
                box(
                    (s * 0.693, 0, 0.461),
                    (0.102, 0.161, 0.791),
                    iron,
                    0.019,
                    (0, s * 0.151, 0),
                )
            if i == 1:
                box((s * w * 0.5, 0, 0.841), (0.081, 0.346, 0.119), teal)
                box((s * 0.366, -l * 0.5, 0.991), (0.119, 0.071, 0.283), navy)
                box((0, s * l * 0.5, 0.989), (w, 0.043, 0.04), teal)
            if i == 2:
                for z in row(3, 0.214):
                    box((s * 0.339, -0.394, 0.481 + z), (0.408, 0.051, 0.049), chrome)
            if i == 3:
                box((s * 0.589, 0, 0.816), (0.054, 0.091, 0.619), white)
                for z in row(5, 0.09):
                    box((s * 0.62, 0, 0.815 + z), (0.02, 0.084, 0.031), teal)
            if i == 4:
                box((s * 0.551, -0.786, 0.751), (0.062, 0.085, 1.216), wood)
                box((0, s * 0.792, 0.773), (1.42, 0.116, 0.089), bark)
            if i == 5:
                for t in sides:
                    box((s * 0.565, t * 0.624, 0.476), (0.132, 0.138, 1.009), bark)
                    box((s * 0.565, t * 0.624, -0.039), (0.146, 0.144, 0.079), iron)
            if i == 6:
                for t in sides:
                    box((s * 0.652, t * 0.485, 0.482), (0.065, 0.146, 0.716), sand)
                cyl((s * 0.624, 0, 0.873), 0.067, l, leaf, Y)
                cyl((0, s * 0.551, 0.873), 0.067, w, leaf, X)
            if i == 7:
                cyl((-0.549, -0.794, 0.703 + s * 0.289), 0.067, 0.215, steel)
            if i == 8:
                cyl((s * 0.588, 0, 0.398), 0.049, l, gun, Y)
                box((s * 0.387, -0.616, 0.599), (0.08, 0.083, 0.144), iron)
            if i == 9:
                cyl((s * 0.527, -0.746, 0.21), 0.104, 0.287, gun, X)
                stripes((0, s * (l * 0.5 + 0.042), 0.783), 1.141, 0.172, ink, 7)
        if i == 2:
            disk((0, -0.398, 0.724), 0.051, 0.091, brass)
        if i == 3:
            cyl((0, 0, 1.447), 0.11, 0.115, gun)
        if i == 7:
            for x, y in circle(3):
                stick(
                    (0, -0.794, 0.727),
                    (0.24 * x, -0.794, 0.727 + 0.24 * y),
                    0.024,
                    chrome,
                )
            disk((0, -0.804, 0.727), 0.087, 0.105, brass)


@group(
    "stabilizers",
    "screw_jack hydraulic_foot flip_down_leg wheelie_bar retractable_outboard flywheel ballast_box self_leveling_ring",
)
def stabs(i, name):
    if i in (0, 1, 2, 4):
        box((0, 0, 0.054), (0.434, 0.371, 0.101), iron, 0.046)
        if i == 0:
            cyl((0, 0, 0.398), 0.052, 0.611, steel)
            for j in range(18):
                ring((0, 0, 0.203 + j * 0.024), 0.054, 0.011, gun, n=12, k=5)
            cyl((0, 0, 0.769), 0.087, 0.282, red)
        if i == 1:
            cyl((0, 0, 0.361), 0.061, 0.568, chrome)
            cyl((0, 0, 0.814), 0.132, 0.677, gold)
            box((0.147, 0, 1.001), (0.326, 0.246, 0.231), gun)
        if i == 2:
            with part("Hinge", (0, 0.307, 0.741)):
                beam(O, (0, 0.307, 0.741), 0.149, teal)
                cyl((0, 0.309, 0.739), 0.118, 0.405, gun, X)
        if i == 4:
            cyl((0, 0, 0.414), 0.106, 0.679, steel)
            box((0.552, 0, 0.711), (1.297, 0.212, 0.248), gold)
            box((1.276, 0, 0.711), (0.756, 0.246, 0.267), iron)
        if detail(
            [
                "Crank and circular base nut",
                "Fluid port and ram position collars",
                "Fold lock and cheek plates",
                "",
                "Telescopic warning markings and bracket",
            ][i]
        ):
            if i == 0:
                cyl((0, 0, 0.874), 0.023, 0.459, iron, X)
                cyl((0.206, 0, 0.874), 0.043, 0.077, wood, X)
                cyl((0, 0, 0.139), 0.092, 0.071, gun, n=6)
            if i == 1:
                disk((0, -0.137, 0.951), 0.057, 0.14, brass)
                for z in (0.496, 1.134):
                    ring((0, 0, z), 0.138, 0.027, gun)
            if i == 2:
                for s in sides:
                    box((s * 0.137, 0.269, 0.739), (0.047, 0.207, 0.319), red)
                cyl((0, 0.202, 0.576), 0.039, 0.417, steel, X)
            if i == 4:
                stripes((0.383, -0.108, 0.713), 0.829, 0.164, ink)
                box((1.63, 0, 0.744), (0.142, 0.311, 0.401), gun)
    elif i == 3:
        for s in sides:
            beam((s * 0.334, -0.651, 0.624), (s * 0.171, 0.42, 0.133), 0.081, iron)
            cyl((s * 0.183, 0.431, 0.137), 0.142, 0.097, rubber, X)
        if detail("Twin axle and triangulation braces"):
            cyl((0, 0.43, 0.137), 0.044, 0.498, chrome, X)
            for s in sides:
                beam((s * 0.331, -0.651, 0.624), (-s * 0.218, 0.058, 0.32), 0.049, gun)
    elif i == 5:
        ring(O, 0.46, 0.074, gun, Y, 32)
        disk(O, 0.121, 0.226, steel)
        for x, y in circle(6):
            beam(O, (x * 0.456, 0, y * 0.456), 0.059, red)
        if detail("Balanced mass blocks and keyed hub"):
            for x, y in circle(6):
                disk((x * 0.388, 0, y * 0.388), 0.083, 0.176, brass)
            box((0, -0.124, 0), (0.071, 0.05, 0.058), iron)
    elif i == 6:
        for z in (0.082, 0.237, 0.392):
            box((0, 0, z), (1.209, 0.546, 0.147), iron, 0.042)
        if detail("Lifting points and retaining rails"):
            for s in sides:
                box((s * 0.417, 0, 0.246), (0.106, 0.596, 0.521), red)
                ring((s * 0.41, 0, 0.549), 0.069, 0.021, steel, Y)
    else:
        ring(O, 0.747, 0.063, gun, Z, 32)
        with part("Roll", O), at(rot=(0, 0.211, 0)):
            ring(O, 0.606, 0.059, orange, Z, 28)
            cyl(O, 0.05, 1.402, steel, Y)
            with part("Pitch", O), at(rot=(0.264, 0, 0)):
                cyl(O, 0.483, 0.116, teal)
        if detail("Cross pins and inset platform ring"):
            for s in sides:
                cyl((s * 0.588, 0, -s * 0.109), 0.049, 0.341, chrome, X)
            ring((0, 0, 0.076), 0.334, 0.027, cream)
    socket("Chassis")


@group(
    "armor",
    "vintage_bumper rally_bar bull_guard plow_blade radiator_mesh side_rails cabin_guard skid_plate rock_sliders rear_step",
)
def armor(i, name):
    if i in (0, 1, 2, 4, 6):
        h = [0.243, 0.526, 0.729, 0, 0.633, 0, 1.185][i]
        box((0, 0, 0.118), (1.958, 0.183, 0.208), chrome if i == 0 else gun, 0.079, k=2)
        if i in (1, 2, 4, 6):
            tube(
                [
                    (-0.784, 0, 0.14),
                    (-0.733, 0, h),
                    (-0.631, 0, h + 0.117),
                    (0.631, 0, h + 0.117),
                    (0.733, 0, h),
                    (0.784, 0, 0.141),
                ],
                0.056,
                iron,
            )
        if i in (4, 6):
            for x in row(13, 0.101):
                cyl((x, 0, h * 0.55 + 0.122), 0.019, h, steel)
        if detail(
            [
                "Chrome guards and molded buffers",
                "Rally driving lights",
                "Brush hoops, central brace and skid bars",
                "",
                "Horizontal grille slats and shield",
                "",
                "Cab brace cross and high marker",
            ][i]
        ):
            for s in sides:
                if i == 0:
                    box(
                        (s * 0.636, -0.034, 0.119), (0.135, 0.231, 0.357), chrome, 0.051
                    )
                    box(
                        (s * 0.636, -0.155, 0.119), (0.092, 0.091, 0.264), rubber, 0.037
                    )
                if i == 1:
                    for x in row(2, 0.251):
                        disk((s * 0.289 + x, -0.043, 0.338), 0.128, 0.131, ink)
                        disk((s * 0.289 + x, -0.118, 0.338), 0.103, 0.042, lamp)
                if i == 2:
                    tube(
                        [
                            (s * 0.507, 0, 0.191),
                            (s * 0.508, -0.034, 0.596),
                            (s * 1.031, 0, 0.547),
                            (s * 1.067, 0, 0.178),
                        ],
                        0.043,
                        steel,
                    )
                    beam((s * 0.31, 0, 0.117), (s * 0.426, -0.098, 0.753), 0.051, red)
                if i == 6:
                    beam(
                        (s * 0.614, -0.042, 0.164),
                        (-s * 0.57, -0.042, 1.224),
                        0.046,
                        steel,
                    )
                    box((s * 0.42, 0, 1.416), (0.32, 0.113, 0.093), orange)
            if i == 4:
                for z in row(4, 0.108):
                    box((0, -0.032, 0.483 + z), (1.399, 0.053, 0.024), gun)
                star((0, -0.068, 0.448), 0.119, brass)
            if i == 2:
                box((0, -0.107, 0.436), (1.448, 0.066, 0.081), red)
    if i == 3:
        for s in sides:
            box(
                (s * 0.569, -0.151, 0.433),
                (1.229, 0.163, 0.834),
                orange,
                0.041,
                (0.073, 0, s * 0.259),
            )
        if detail("Segmented plow toe and leading edge bolts"):
            for s in sides:
                with at((s * 0.573, -0.219, 0.073), (0, 0, s * 0.259)):
                    box(O, (1.215, 0.101, 0.137), steel)
                    studs((-0.527, -0.055, 0), (0.527, -0.055, 0), 6, 0.026, Y)
    if i in (5, 8):
        for s in sides:
            if i == 5:
                for z in row(3, 0.197):
                    cyl((s * 0.904, 0, z + 0.231), 0.034, 2.1, chrome, Y)
            else:
                tube(
                    [
                        (s * 0.738, -1.279, 0.096),
                        (s * 0.958, -0.962, 0.071),
                        (s * 0.964, 0.961, 0.071),
                        (s * 0.738, 1.257, 0.106),
                    ],
                    0.075,
                    gun,
                )
        if detail("Reinforced rail posts and chassis tabs"):
            for s in sides:
                for y in row(3, 0.917):
                    if i == 5:
                        box((s * 0.926, y, 0.223), (0.063, 0.082, 0.566), iron)
                    box((s * 0.81, y, 0.061), (0.325, 0.12, 0.083), steel)
    if i == 7:
        box(O, (1.193, 1.231, 0.082), gun)
        box((0, -0.765, 0.106), (1.197, 0.453, 0.081), steel, 0.026, (-0.553, 0, 0))
        if detail("Oil drain hatch and flanking wear skids"):
            for s in sides:
                box((s * 0.451, 0, -0.069), (0.093, 1.029, 0.068), iron)
            cyl((0, 0, 0.041), 0.163, 0.034, ink)
    if i == 9:
        box(O, (1.794, 0.363, 0.128), steel)
        if detail("Understep supports and tread plate"):
            box((0, 0, 0.073), (1.719, 0.294, 0.037), rubber)
            for s in sides:
                beam(
                    (s * 0.559, -0.141, -0.049), (s * 0.559, 0.197, -0.252), 0.093, gun
                )
            for x in row(14, 0.113):
                box((x, 0, 0.099), (0.043, 0.282, 0.022), slate)
    socket("Frame")


@group(
    "electrical",
    "fog_pair light_bar work_beacon searchlight toolbox_battery alternator solar_wing backup_camera",
)
def electrical(i, name):
    if i in (0, 1, 2, 3, 7):
        if i == 0:
            for s in sides:
                disk((s * 0.147, 0, 0.134), 0.129, 0.171, iron)
        if i == 1:
            box(O, (1.323, 0.159, 0.159), gun, 0.057)
        if i == 2:
            cyl((0, 0, 0.044), 0.157, 0.089, iron)
            cyl((0, 0, 0.179), 0.123, 0.241, orange, b=0.05)
        if i == 3:
            cyl((0, 0, 0.062), 0.21, 0.12, gun)
            with part("Gimbal", (0, 0, 0.331)):
                cyl((0, 0, 0.368), 0.227, 0.497, gold, Y, 0.061, 20, 0.159)
                disk((0, -0.25, 0.366), 0.197, 0.047, lamp)
        if i == 7:
            box(O, (0.183, 0.116, 0.108), ink, 0.034)
            disk((0, -0.062, 0), 0.043, 0.053, teal)
        if detail(
            [
                "Amber lenses with protective bars",
                "Segmented headlight array",
                "Safety cage and rotating lens band",
                "Gimbal yoke and aiming handles",
                "",
                "",
                "",
                "Lens, side bolts and bracket",
            ][i]
        ):
            if i == 0:
                for s in sides:
                    disk((s * 0.147, -0.093, 0.134), 0.104, 0.047, lemon)
                    for x in row(3, 0.061):
                        cyl((s * 0.147 + x, -0.12, 0.132), 0.008, 0.197, gun)
            if i == 1:
                for x in row(12, 0.104):
                    box((x, -0.082, 0), (0.089, 0.052, 0.102), lamp)
            if i == 2:
                for x, y in circle(6):
                    stick(
                        (0.149 * x, 0.149 * y, 0.072),
                        (0.106 * x, 0.106 * y, 0.319),
                        0.009,
                        steel,
                    )
                ring((0, 0, 0.309), 0.109, 0.014, gun)
                ring((0, 0, 0.143), 0.132, 0.019, lamp)
            if i == 3:
                for s in sides:
                    box((s * 0.234, 0, 0.234), (0.051, 0.118, 0.401), gun)
                    disk((s * 0.214, 0, 0.385), 0.069, 0.152, iron, X)
                    ring((s * 0.239, 0.182, 0.361), 0.079, 0.011, chrome, X)
            if i == 7:
                disk((0, -0.092, 0), 0.03, 0.018, eye)
                box((0, 0, -0.085), (0.191, 0.096, 0.036), steel)
                for s in sides:
                    bolt((s * 0.09, 0, 0), 0.022, X)
    if i == 4:
        box((0, 0, 0.133), (0.499, 0.344, 0.257), iron)
        box((0, 0, 0.268), (0.508, 0.363, 0.062), red)
        if detail("Cell caps, terminal boots and carry bail"):
            for x in row(6, 0.059):
                cyl((x, -0.082, 0.303), 0.022, 0.027, ink)
            for s in sides:
                cyl((s * 0.176, 0.082, 0.322), 0.036, 0.074, chrome)
            tube(
                [
                    (-0.134, 0, 0.293),
                    (-0.112, 0, 0.441),
                    (0.112, 0, 0.441),
                    (0.134, 0, 0.293),
                ],
                0.019,
                gun,
            )
    if i == 5:
        disk(O, 0.16, 0.308, steel)
        disk((0, -0.17, 0), 0.082, 0.119, gun)
        if detail("Cooling slots and ribbed pulley"):
            for x, y in circle(10):
                disk((x * 0.117, -0.154, y * 0.117), 0.026, 0.021, iron)
            for y in row(3, 0.03):
                ring((0, -0.191 + y, 0), 0.082, 0.009, chrome, Y)
    if i == 6:
        box(O, (1.434, 1.031, 0.066), chrome)
        if detail("Photovoltaic cells, hinged box and cable"):
            for x in row(6, 0.232):
                for y in row(4, 0.25):
                    box((x, y, 0.039), (0.223, 0.241, 0.021), indigo)
            box((0.217, 0.411, -0.061), (0.334, 0.194, 0.086), ink)
            curl(
                [(0.223, 0.459, -0.086), (0.46, 0.657, -0.259), (0.465, 0.313, -0.177)],
                0.016,
                rubber,
            )
    socket("Bracket")


@group(
    "experimental",
    "helium_cluster rocket_assist launch_spring fold_wing brake_chute mag_clamp pontoon_pair gyro_gimbal suction_pad cargo_arm spin_deck air_cushion ground_anchor pusher_prop deploy_ramp",
)
def experiments(i, name):
    socket("Frame")
    if i == 0:
        box(O, (0.591, 0.473, 0.19), gold)
        for j, (x, y, z, c) in enumerate(
            [
                (-0.35, -0.304, 1.744, coral),
                (0.398, -0.291, 1.681, teal),
                (0.466, 0.337, 2.062, lemon),
                (-0.438, 0.32, 2.123, blue),
                (0, 0, 2.622, pink),
            ]
        ):
            ell((x, y, z), (0.396, 0.393, 0.494), c, n=20)
            stick((x * 0.32, y * 0.32, 0), (x, y, z - 0.422), 0.014, sand)
            if detail("Balloon knots, highlights and safety rail"):
                cyl((x, y, z - 0.486), 0.059, 0.111, tone(c, 0.8), r2=0.024)
                ell(
                    (x - 0.157, y - 0.322, z + 0.192),
                    (0.071, 0.039, 0.105),
                    mix(c, white, 0.68),
                    (-0.356, 0, 0.319),
                )
        if detail("Balloon knots, highlights and safety rail"):
            ring((0, 0, 0.106), 0.251, 0.026, gun)
    if i == 1:
        cyl(O, 0.292, 1.149, white, Y, n=24)
        lathe(
            (0, -0.549, 0),
            [(0.031, -0.523), (0.161, -0.383), (0.254, -0.181), (0.293, 0)],
            red,
            24,
            Y,
        )
        lathe(
            (0, 0.516, 0),
            [
                (0.272, 0),
                (0.168, 0.148),
                (0.265, 0.427),
                (0.196, 0.417),
                (0.136, 0.104),
            ],
            gun,
            24,
            Y,
            False,
            True,
        )
        if detail("Swept fins, hazard ring and burner bell"):
            for j in range(4):
                with at(rot=(0, j * P / 2, 0)):
                    beam((0, 0.181, 0.225), (0, 0.69, 0.501), (0.077, 0.244), red)
            ring((0, 0.214, 0), 0.284, 0.047, orange, Y)
            disk((0, 0.839, 0), 0.161, 0.03, lamp)
    if i == 2:
        for z in (0, 1.229):
            box((0, 0, z), (1.1, 1.1, 0.148), gold, 0.072, k=2)
        tube(
            [
                (
                    0.388 * cos(j * T / 14),
                    0.388 * sin(j * T / 14),
                    0.071 + 1.12 * j / 70,
                )
                for j in range(71)
            ],
            0.062,
            red,
        )
        if detail("Compression guide, bumper corners and center star"):
            cyl((0, 0, 0.344), 0.145, 0.571, gun)
            cyl((0, 0, 0.863), 0.091, 0.604, chrome)
            star((0, 0, 1.315), 0.363, ivory, axis=Z)
            for s in sides:
                for t in sides:
                    cyl((s * 0.432, t * 0.432, 1.314), 0.078, 0.028, rubber)
    if i == 3:
        box(O, (0.979, 0.632, 0.222), steel)
        for s in sides:
            with part("Wing_" + ("L" if s < 0 else "R"), (s * 0.469, 0, 0)), at(
                (s * 0.419, 0, 0), (0, -s * 0.156, 0), scale=(s, 1, 1)
            ):
                poly(
                    [
                        (0, -0.63),
                        (2.49, 0.403),
                        (2.637, 0.724),
                        (2.551, 0.946),
                        (0, 0.536),
                    ],
                    0,
                    0.119,
                    cream,
                )
                cyl(O, 0.103, 1.194, gun, Y)
                if detail("Outer ailerons, joint rivets and winglets"):
                    beam((0.661, 0.666, 0), (2.525, 0.997, 0), 0.111, sky)
                    box(
                        (2.51, 0.679, 0.162),
                        (0.079, 0.554, 0.444),
                        red,
                        0.035,
                        (0.13, 0.26, 0),
                    )
                    for x in row(4, 0.286):
                        bolt((x + 1.267, 0.304, 0.066), 0.021, Z)
    if i == 4:
        box(O, (0.638, 0.439, 0.292), iron)
        lathe(
            (0, 0, 2.747),
            [
                (1.261, 0),
                (1.128, 0.447),
                (0.855, 0.741),
                (0.412, 0.891),
                (0.085, 0.936),
            ],
            coral,
            24,
            cap=False,
        )
        if detail("Canopy shrouds, patterned radial seams and vent ring"):
            for x, y in circle(12):
                tube(
                    [
                        (0.207 * x, 0.207 * y, 0.12),
                        (1.263 * x, 1.263 * y, 2.75),
                        (1.128 * x, 1.128 * y, 3.191),
                        (0.855 * x, 0.855 * y, 3.49),
                        (0.412 * x, 0.412 * y, 3.645),
                        (0.079 * x, 0.079 * y, 3.685),
                    ],
                    0.018,
                    white,
                )
            ring((0, 0, 3.687), 0.091, 0.037, cream)
    if i == 5:
        arc((0, 0, 0.479), 0.351, 0.139, red, 0, P, F, 20, 12)
        for s in sides:
            cyl((s * 0.351, 0, 0.288), 0.14, 0.441, red)
        if detail("Steel contact shoes, insulated clamp and lead"):
            for s in sides:
                cyl((s * 0.351, 0, 0.074), 0.146, 0.146, steel)
            box((0, 0, 0.808), (0.318, 0.304, 0.202), iron)
            curl(
                [
                    (0, 0, 0.871),
                    (0, 0.444, 1.29),
                    (0.667, 0.392, 0.84),
                    (0.644, 0.058, 0.378),
                ],
                0.032,
                ink,
            )
    if i == 6:
        for s in sides:
            capsule((s * 0.99, -1.158, 0), (s * 0.99, 1.158, 0), 0.304, orange, n=20)
            box((0, s * 0.811, 0.261), (2.274, 0.181, 0.106), steel)
        if detail("Tube bindings, nose grabs and air valves"):
            for s in sides:
                for y in row(3, 0.967):
                    ring((s * 0.99, y, 0), 0.303, 0.043, iron, Y)
                ring((s * 0.99, -1.468, 0), 0.092, 0.023, gun, X)
                cyl((s * 0.99, 0.516, 0.316), 0.039, 0.069, red)
    if i == 7:
        for j, axis in enumerate([X, Y, Z]):
            with part("Rotor_" + str(j + 1)):
                ring(O, 0.612 - j * 0.127, 0.054, [gun, gold, teal][j], axis, 32)
        ell(O, 0.181, chrome)
        if detail("Bearing pins, axis cores and pedestal"):
            for a in (X, Y, Z):
                cyl(O, 0.034, 1.014, gun, a)
            cyl((0, 0, -0.652), 0.317, 0.118, iron)
            for s in sides:
                cyl((0, 0.603 * s, 0), 0.069, 0.147, chrome, Y)
    if i == 8:
        lathe(
            O,
            [
                (0.474, 0),
                (0.478, 0.068),
                (0.353, 0.119),
                (0.172, 0.235),
                (0.137, 0.286),
            ],
            rubber,
        )
        cyl((0, 0, 0.366), 0.098, 0.194, red)
        if detail("Vacuum release lever, concentric seals and hose"):
            for z in (0.071, 0.114):
                ring((0, 0, z), 0.59 - 2.361 * z, 0.022, iron)
            beam((0, 0, 0.439), (0.418, 0, 0.622), 0.072, gold)
            curl(
                [
                    (-0.084, 0, 0.384),
                    (-0.325, 0, 0.666),
                    (-0.639, 0, 0.566),
                    (-0.648, 0, 0.114),
                ],
                0.028,
                teal,
            )
    if i == 9:
        cyl((0, 0, 0.154), 0.324, 0.318, gun)
        pts = [(0, 0, 0.281), (-0.354, 0, 1.16), (0.559, 0, 1.566), (0.847, 0, 1.123)]
        for j in range(3):
            with part("Segment_" + str(j + 1), pts[j]):
                beam(pts[j], pts[j + 1], 0.214, orange, 0.051)
                disk(pts[j], 0.153, 0.311, gun)
                if detail("Swivel covers, spring jaws and actuator hose"):
                    disk(V(pts[j]) + V((0, -0.164, 0)), 0.091, 0.046, steel)
        if detail("Swivel covers, spring jaws and actuator hose"):
            for s in sides:
                tube(
                    [
                        (0.847, 0, 1.132),
                        (0.847 + s * 0.246, 0, 0.949),
                        (0.847 + s * 0.177, 0, 0.747),
                    ],
                    0.057,
                    iron,
                )
            curl(
                [
                    (0, 0.116, 0.103),
                    (-1, 0.19, 1.497),
                    (0.127, 0.173, 1.698),
                    (0.57, 0.137, 1.582),
                ],
                0.037,
                rubber,
            )
    if i == 10:
        cyl((0, 0, 0.131), 0.698, 0.265, iron, n=32)
        with part("Carousel", (0, 0, 0.269)):
            cyl((0, 0, 0.32), 0.954, 0.149, teal, n=36)
            if detail("Turntable gear teeth and radial retaining bars"):
                for j in range(18):
                    with at(rot=(0, 0, T * j / 18)):
                        box((0.693, 0, 0.157), (0.121, 0.113, 0.159), steel)
                for j in range(6):
                    with at(rot=(0, 0, T * j / 6)):
                        box((0.601, 0, 0.414), (0.603, 0.052, 0.043), ivory)
    if i == 11:
        for z in (0.175, 0.459):
            ell((0, 0, z), (0.818, 0.674, 0.192), aqua, q=0.55, n=20)
        if detail("Reinforced fabric seams, inflator valve and top panel"):
            for z in (0.19, 0.469):
                ell((0, 0, z), (0.835, 0.689, 0.028), teal, q=0.57, n=20)
            box((0, 0, 0.641), (1.14, 0.936, 0.061), cream)
            disk((0, -0.674, 0.471), 0.084, 0.125, gun)
    if i == 12:
        cyl((0, 0, 0.567), 0.069, 1.151, gun)
        arc((0, 0, 0.659), 0.514, 0.073, gun, P + 0.352, T - 0.352)
        ring((0, 0, 1.199), 0.134, 0.043, gun, Y)
        if detail("Ground flukes, flared tip and swivel bar"):
            for s in sides:
                with at((s * 0.469, 0, 0.481), scale=(s, 1, 1)):
                    poly(
                        [(-0.183, -0.047), (0.094, 0.164), (0.131, -0.124)],
                        0,
                        0.191,
                        steel,
                        F,
                    )
            cyl((0, 0, 0.846), 0.053, 0.677, steel, X)
            cyl((0, 0, -0.054), 0.012, 0.285, iron, r2=0.097)
    if i == 13:
        ring(O, 0.776, 0.047, orange, Y, 40)
        with part("Fan", O):
            disk(O, 0.149, 0.316, gun)
            for j in range(5):
                with at(rot=(0, T * j / 5, 0)):
                    ell((0, 0, 0.409), (0.133, 0.049, 0.336), steel, (0, 0.165, 0.356))
        if detail("Protective mesh, tripod and motor cap"):
            for x, y in circle(8):
                stick((0, 0.134, 0), (0.774 * x, 0, 0.774 * y), 0.021, iron)
            for u in (0.311, 0.598):
                ring((0, 0.122, 0), u, 0.014, gun, Y, 24, 6)
            for s in sides:
                beam((s * 0.411, 0, -0.838), (0, 0.181, 0), 0.069, gun)
            ell((0, -0.173, 0), 0.119, red)
    if i == 14:
        box((0, 0, 0.119), (1.691, 1.775, 0.214), iron)
        with part("Section", (0, 0.859, 0.104)):
            box((0, 1.581, -0.156), (1.594, 1.597, 0.102), gold, 0.029, (-0.273, 0, 0))
        if detail("Anti-slip rails, end rollers and pivot pins"):
            for y in row(8, 0.192):
                box((0, 1.558 + y, -0.091 - 0.283 * y), (1.503, 0.047, 0.033), gun)
            for s in sides:
                disk((s * 0.639, 2.374, -0.379), 0.139, 0.29, rubber, X)
            cyl((0, 0.861, 0.078), 0.071, 1.86, chrome, X)


@group(
    "trim",
    "sheep_badge star_cap streamer_flag enamel_visor sunflowers_pipe rubber_duck_hood triple_horn rabbit_ears road_crown silver_wings tassel_pair camp_bell rally_plaque pinwheel wind_sock",
)
def trim(i, name):
    socket("Base")
    if i == 0:
        ell(O, (0.19, 0.144, 0.179), ivory)
        ell((0, -0.112, 0), (0.123, 0.098, 0.132), bark)
        if detail("Fleece curls, bright eyes and floppy ears"):
            for a, b in circle(8):
                ell((a * 0.153, -0.045, b * 0.137), 0.069, white)
            for s in sides:
                peeper((s * 0.048, -0.196, 0.027), 0.023)
                ell(
                    (s * 0.166, -0.129, 0.021),
                    (0.088, 0.056, 0.046),
                    umber,
                    (0, s * 0.399, 0),
                )
    if i == 1:
        disk(O, 0.203, 0.074, navy)
        if detail("Double struck gilt star and enamel rim"):
            ring((0, -0.036, 0), 0.193, 0.017, brass, Y)
            star((0, -0.045, 0), 0.156, gilt)
    if i == 2:
        cyl((0, 0, 0.421), 0.019, 0.869, chrome)
        poly(
            [(0, 0.539), (0.334, 0.474), (0.641, 0.543), (0.306, 0.766), (0, 0.751)],
            0,
            0.019,
            red,
            F,
        )
        if detail("Ribbon tails and gold ferrule"):
            for s in sides:
                curl(
                    [
                        (0, 0, 0.748),
                        (0.146, s * 0.11, 0.791),
                        (0.637, s * 0.289, 0.561),
                        (0.831, s * 0.177, 0.737),
                    ],
                    0.017,
                    cream,
                )
            ell((0, 0, 0.869), 0.043, gilt)
    if i == 3:
        box(O, (1.55, 0.439, 0.062), sky, 0.029, (0.213, 0, 0))
        if detail("Chrome edge roll and swivel brackets"):
            cyl((0, -0.212, -0.048), 0.036, 1.558, chrome, X)
            for s in sides:
                box((s * 0.711, 0.144, -0.067), (0.08, 0.14, 0.202), iron)
    if i == 4:
        cyl((0, 0, 0.153), 0.072, 0.309, teal, r2=0.112)
        for j in range(3):
            with at((0.179 * (j - 1), 0, 0.547 + 0.153 * (j % 2))):
                stick((0.179 * (1 - j), 0, -0.23 - 0.153 * (j % 2)), O, 0.013, green)
                disk(O, 0.071, 0.055, bark)
                for x, y in circle(8):
                    ell((x * 0.095, 0, y * 0.095), 0.041, gold)
                if detail("Flower seeds and paired leaves"):
                    for x, y in circle(6):
                        ell((x * 0.041, -0.031, y * 0.041), 0.009, sand, n=8)
                    ell((0.056, 0, -0.161), (0.102, 0.031, 0.046), leaf, (0, -0.51, 0))
    if i == 5:
        ell((0, 0, 0.078), (0.124, 0.166, 0.093), gold)
        ell((0, -0.099, 0.195), 0.096, lemon)
        ell((0, -0.184, 0.189), (0.074, 0.079, 0.033), orange)
        if detail("Bead eyes and tucked wing tips"):
            for s in sides:
                peeper((s * 0.061, -0.158, 0.222), 0.016)
                ell((s * 0.094, 0.017, 0.103), (0.041, 0.112, 0.061), lemon)
    if i == 6:
        for j in range(3):
            lathe(
                ((j - 1) * 0.178, 0, 0),
                [
                    (0.102, -0.386 - j * 0.078),
                    (0.055, -0.271),
                    (0.029, 0),
                    (0.029, 0.038),
                ],
                brass,
                16,
                Y,
            )
            if detail("Open black bells and horn manifold"):
                disk(((j - 1) * 0.178, -0.386 - j * 0.078, 0), 0.089, 0.006, ink)
        cyl(O, 0.049, 0.463, gilt, X)
    if i == 7:
        for s in sides:
            ell((s * 0.113, 0, 0.266), (0.092, 0.071, 0.266), white, (0, s * 0.192, 0))
            if detail("Soft pink inner ear pads and bases"):
                ell(
                    (s * 0.118, -0.049, 0.288),
                    (0.058, 0.03, 0.205),
                    pink,
                    (0, s * 0.192, 0),
                )
                cyl((s * 0.069, 0, 0.034), 0.091, 0.053, steel)
    if i == 8:
        cyl((0, 0, 0.072), 0.223, 0.133, brass)
        for j in range(7):
            with at(rot=(0, 0, j * T / 7)):
                cyl((0, -0.172, 0.211), 0.094, 0.187, gold, n=7, r2=0.009)
                if detail("Pearl tips, cabochons and red velvet lining"):
                    ell((0, -0.173, 0.311), 0.032, gilt)
                    ell((0, -0.226, 0.078), 0.037, rose)
        if detail("Pearl tips, cabochons and red velvet lining"):
            ell((0, 0, 0.169), (0.169, 0.169, 0.097), red)
    if i == 9:
        disk(O, 0.101, 0.093, gold)
        for s in sides:
            for j in range(3):
                ell(
                    (s * (0.211 - j * 0.033), 0, 0.088 - j * 0.067),
                    (0.209 - j * 0.028, 0.036, 0.057),
                    chrome,
                    (0, -s * 0.293, 0),
                )
        if detail("Inset guard medallion and laurel star"):
            disk((0, -0.048, 0), 0.084, 0.033, teal)
            star((0, -0.076, 0), 0.071, white)
    if i == 10:
        for s in sides:
            stick(O, (s * 0.094, 0, -0.199), 0.009, wood)
            ell((s * 0.094, 0, -0.219), 0.057, red)
            if detail("Individual tassel cords and brass ties"):
                for x, y in circle(10):
                    stick(
                        (s * 0.094, 0, -0.232),
                        (s * 0.094 + x * 0.072, y * 0.072, -0.373),
                        0.013,
                        coral,
                    )
                ring((s * 0.094, 0, -0.261), 0.038, 0.012, gilt)
    if i == 11:
        lathe(
            O,
            [
                (0.156, 0.01),
                (0.166, 0.036),
                (0.124, 0.079),
                (0.097, 0.218),
                (0.057, 0.242),
            ],
            brass,
        )
        if detail("Bell clapper, ring and raised lip"):
            ring((0, 0, 0.269), 0.046, 0.016, gilt, Y)
            ell((0, 0, -0.027), 0.055, iron)
            ring((0, 0, 0.026), 0.164, 0.013, gilt)
    if i == 12:
        box(O, (0.491, 0.049, 0.197), ivory, 0.024)
        if detail("Checkered tiles and round number backing"):
            for j in range(7):
                for k in range(2):
                    box(
                        ((j - 3) * 0.064, -0.027, (k - 0.5) * 0.073),
                        (0.066, 0.014, 0.073),
                        ink if (j + k) % 2 else white,
                        0,
                    )
            disk((0, -0.037, 0), 0.09, 0.029, red)
    if i == 13:
        cyl((0, 0, 0.273), 0.013, 0.551, wood)
        for j in range(5):
            with at((0, -0.041, 0.507), (0, T * j / 5, 0)):
                poly(
                    [(0, 0), (0.113, 0.172), (-0.031, 0.227)],
                    0,
                    0.022,
                    [red, sky, lemon, teal, lilac][j],
                    F,
                )
        if detail("Head pin and polished center dome"):
            disk((0, -0.034, 0.507), 0.039, 0.139, chrome)
            ell((0, -0.108, 0.507), 0.041, brass)
    if i == 14:
        cyl((0, 0, 0.499), 0.023, 1.012, iron)
        for j in range(5):
            cyl(
                (0.141 + j * 0.168, 0, 1.008),
                0.184 - j * 0.026,
                0.168,
                red if j % 2 == 0 else white,
                X,
                0,
                16,
                0.158 - j * 0.026,
            )
        if detail("Mouth opening, support hoop and trailing ribbons"):
            cyl((0.051, 0, 1.008), 0.161, 0.018, ink, X)
            ring((0.053, 0, 1.008), 0.184, 0.011, steel, X)
            for s in sides:
                curl(
                    [
                        (0.876, 0, 1.021),
                        (0.959, 0.038 * s, 1.083),
                        (1.107, s * 0.099, 0.977),
                    ],
                    0.011,
                    orange,
                )
