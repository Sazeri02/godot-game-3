"""Tidal structures. Zero is the road surface. Water level is given per scene."""

from bores import *
from harbour import buoy, tied_bitt, pennant, wheelhouse
from rises import corrugation

sound_blue = "225475"
oar = "Bbc7336"
hull_red = "c5442d"


def sea_tyre(p, r=0.59, axis=X):
    with at(p, axes(axis), r):
        turned(
            O,
            [
                (0.566, -0.19),
                (0.79, -0.228),
                (0.948, -0.184),
                (1, -0.088),
                (1, 0.086),
                (0.949, 0.178),
                (0.812, 0.234),
                (0.54, 0.178),
                (0.509, 0.131),
                (0.514, -0.135),
            ],
            tire,
            20,
            closed=True,
        )
        ring((0, 0, 0.211), 0.763, 0.039, rubber, Z, n=20, k=5)
        for q in sides:
            tube(
                [
                    (0.379 * q, 0.376, 0.199),
                    (0.383 * q, 0.49, 0.282),
                    (0.386 * q, 0.948, 0.19),
                    (0.318 * q, 1.537, -0.372),
                ],
                0.041,
                "d2a767",
                n=7,
            )


def old_pile(p):
    with at(p):
        turned(
            O,
            [
                (0.188, -3.274),
                (0.209, -2.736),
                (0.196, -0.714),
                (0.218, -0.074),
                (0.191, 0.617),
            ],
            creosote,
            11,
        )
        for h in (0.083, 0.366):
            cyl((0, 0, h), 0.217, 0.056, gunmetal, n=11)
            for x, y in circle(5):
                cyl((0.224 * x, 0.224 * y, h), 0.024, 0.04, stainless, (x, y, 0), n=6)
        for k in range(3):
            ring((0, 0, 0.174 + 0.068 * k), 0.211, 0.037, "d0a364", n=16, k=6)
        cyl((0, 0, 0.561), 0.217, 0.188, "Bb8cfcc", n=11)
        cyl((0, 0, 0.649), 0.221, 0.095, sound_blue, n=11, r2=0.117)


def fish_landing():
    edit(
        "Re-spaced the pile heads for a clear delivery lane. Drove capped timber piles through doubled transoms, cross-braced them below the tide line, tied the fenders and added a side ladder with a life ring and rope rail."
    )
    width = 4.113
    r = Run(15, width=width).path("wood", single=True)
    plank_deck(r, 44, 4.843, oar)
    for s in sides:
        x = s * 2.322
        for j, y in enumerate(row(5, 3.561)):
            old_pile((x, y, 0))
            if s > 0:
                box((0, y, -0.455), (5.076, 0.364, 0.316), creosote, 0.013)
                if not j % 2:
                    beam((-2.329, y, -2.702), (2.214, y, -0.361), 0.188, timber, 0.019)
            if j:
                beam((x, y, -0.463), (x, y - 3.561, -2.177), 0.162, timber, 0.012)
                if s < 0:
                    tube(
                        [
                            (x, y - u * 3.561 / 14, 0.486 - 0.172 * sin(P * u / 14))
                            for u in range(15)
                        ],
                        0.033,
                        "dec79b",
                        n=7,
                    )
        for j, y in enumerate(row(4, 3.561)):
            if j == 1 and s > 0:
                continue
            with at((x, y, 0), (0, 0, P / 2 if s > 0 else -P / 2)):
                sea_tyre((0, -0.169, -0.83), 0.568, F)
                box((0, 0, -0.431), (0.556, 0.318, 0.599), creosote, 0.016)
                box((0, -0.036, -0.092), (0.659, 0.237, 0.153), gunmetal, 0.022)
        for y in (-5.818, 6.526):
            with at((s * 2.164, y, 0), rot=(0, 0, P / 2)):
                tied_bitt(O, 0.326)
    with at((2.363, -1.763, 0), rot=(0, 0, P / 2)):
        for s in sides:
            tube(
                [
                    (0.328 * s, 0.217, 0),
                    (0.328 * s, 0.167, 0.377),
                    (0.328 * s, 0.112, 0.488),
                    (0.328 * s, -0.006, 0.547),
                    (0.328 * s, -0.29, 0.538),
                    (0.328 * s, -0.382, 0.421),
                    (0.328 * s, -0.382, -2.511),
                ],
                0.057,
                stainless,
                n=9,
            )
        for z in row(8, 0.307):
            cyl((0, -0.382, -1.279 + z), 0.042, 0.682, stainless, X, n=9)
        socket("Ladder", (0, -0.381, 0.012))
    with at((2.296, -3.456, 0), rot=(0, 0, P / 2)):
        box((0, -0.032, 0.741), (0.107, 0.178, 1.324), rimwhite, 0.017)
        box((0, -0.162, 1.396), (0.941, 0.102, 0.148), sound_blue, 0.019)
        beam((0, -0.199, 1.389), (0, -0.362, 1.389), 0.083, gunmetal, 0.011)
        buoy((0, -0.347, 1.011), F, 0.43)
    note(waterline=-1.074)


def lift_cylinder(s, lower, upper):
    """A hollow sleeve and piston. Each end has a bored journal for the pin."""
    key = "Port" if s < 0 else "Starboard"
    a = V(upper)
    b = V(lower)
    l = (b - a).length
    with reopen("Ramp"):
        socket(key + "End", b)
        cyl((s * 3.394, b.y, b.z), 0.071, 0.538, stainless, X, n=12)
    cyl((s * 3.696, a.y, a.z), 0.071, 0.601, stainless, X, n=12)
    for prefix, p, vec in [("Tube", a, b - a), ("Rod", b, a - b)]:
        with part(key + prefix, p), at(p):
            with at(rot=axes(X)):
                turned(
                    O,
                    [
                        (0.196, -0.107),
                        (0.213, -0.052),
                        (0.213, 0.049),
                        (0.184, 0.107),
                        (0.078, 0.107),
                        (0.078, -0.107),
                    ],
                    gunmetal,
                    n=14,
                    closed=True,
                )
            with at(rot=axes(vec)):
                if prefix == "Rod":
                    cyl(
                        (0, 0, l * 0.283 + 0.135),
                        0.075,
                        l * 0.566,
                        chrome,
                        Z,
                        0.007,
                        n=14,
                    )
                    cyl((0, 0, 0.242), 0.1, 0.162, iron_blue, n=14)
                else:
                    z = l * 0.573
                    turned(
                        O,
                        [
                            (0.131, 0.124),
                            (0.148, 0.267),
                            (0.148, z - 0.242),
                            (0.169, z - 0.226),
                            (0.169, z - 0.156),
                            (0.147, z - 0.123),
                            (0.146, z),
                            (0.08, z),
                            (0.08, 0.124),
                        ],
                        saffron_line,
                        14,
                        closed=True,
                    )
                    for h in (0.317, z - 0.281, z - 0.047):
                        ring((0, 0, h), 0.142, 0.023, gunmetal, Z, n=14, k=5)
    source.model.info.setdefault("rams", []).append(
        dict(
            body=key + "Tube",
            rod=key + "Rod",
            end=key + "End",
            min_length=0.696 * l,
            max_length=1.119 * l,
        )
    )


def linkspan():
    edit(
        "Re-cut a six metre linkspan with a flat approach and toe. Paired the bridge with two hollow hydraulic cylinders and two short axle pins outside the driving surface. Moved the far end and lip markers onto the lifting deck so both follow the changing tide."
    )
    r = Run(9.638, height=-1.35)
    register_link("In", r.p(0), Y)
    with part("Ramp", r.p(0)):
        r.path("steel", skip=("In",), deck="Ramp")
        r.strip(0, 6.309, 0, 0.266, sound_blue)
        for x in row(4, 1.704):
            r.strip(x, 0.166, -0.197, 0.327, iron_blue)
            r.strip(x, 0.291, -0.476, 0.112, gunmetal)
        for s in sides:
            r.painted(s * 2.761, 0.151, saffron_line, z=0.009)
            corrugation(r, s * 1.373, 2.437, rows=32, base=gunmetal)
            r.strip(3.143 * s, 0.172, 0.285, 0.659, iron_blue)
            r.strip(3.132 * s, 0.181, 0.323, 0.106, saffron_line)
            for j in range(9):
                t = 0.03 + j * 0.109
                r.strip(3.132 * s, 0.188, 0.332, 0.108, gunmetal, t, t + 0.056)
            box((3.196 * s, 2.827, -0.974), (0.183, 0.37, 0.413), gunmetal, 0.027)
            disk((s * 3.194, 4.542, -1.577), 0.241, 0.241, gunmetal, X, n=14)
            # Stub axles seat in the side cheeks. Keep the centre deck flush.
            cyl((s * 3.581, -4.819, 0), 0.067, 1.129, stainless, X, n=16)
        socket("Lip", r.p(1))
    motion("Ramp", "x", [-4, 22])
    note(clearance=["Ramp"], waterline=-2.314)
    for s in sides:
        with at((s * 3.974, -4.363, 0)):
            box((0, 0, -1.483), (1.119, 1.681, 2.483), basin, 0.082)
            box((0, 0, -0.374), (0.887, 1.359, 0.206), gunmetal, 0.031)
            box((0, 0.124, 1.817), (0.488, 0.576, 4.342), sound_blue, 0.023)
            for j in range(3):
                box(
                    (0, 0.124, 0.642 + j * 1.438), (0.51, 0.592, 0.389), rimwhite, 0.016
                )
            box((0, 0.176, 3.842), (0.496, 0.787, 0.891), iron_blue, 0.047)
            box((0, 0.144, 4.306), (0.624, 0.933, 0.187), saffron_line, 0.031)
            cyl((0, 0.144, 4.468), 0.154, 0.172, "Lff8421", Z, 0.029, n=12)
            with at((0, -0.456, 0), axes(X)):
                turned(
                    O,
                    [
                        (0.222, -0.277),
                        (0.244, -0.194),
                        (0.244, 0.196),
                        (0.213, 0.277),
                        (0.084, 0.277),
                        (0.084, -0.277),
                    ],
                    gunmetal,
                    16,
                    closed=True,
                )
            box((0, -0.332, -0.198), (0.331, 0.447, 0.137), gunmetal, 0.014)
        lift_cylinder(s, (s * 3.484, 2.827, -0.971), (s * 3.484, -4.142, 3.773))


def ro_ro_leaf(index, s, heel):
    key = "Apron_" + str(index)
    y0 = s * heel
    pin = (0, y0, -0.05)
    with part(key, pin):
        register_link("Handoff_" + str(index), (0, (heel + 2.092) * s, 0), (0, -s, 0))
        cyl(pin, 0.057, 6.62, stainless, X, n=14)
        cyl(pin, 0.091, 5.985, iron_blue, X, n=14)
        with at((0, y0, 0), rot=(0, 0, 0 if s > 0 else P)):
            profile = [
                (0.043, -0.217),
                (1.842, -0.198),
                (2.092, -0.103),
                (2.092, -0.007),
                (0.043, -0.007),
            ]
            with at(rot=SIDE):
                poly(profile, 0, 6.133, iron_blue)
            for x in row(9, 0.69):
                box((x, 0.96, -0.213), (0.169, 1.781, 0.136), gunmetal, 0.011)
            for x in (-1.511, 1.511):
                for y in row(6, 0.317):
                    box((x, y + 1.05, -0.003), (2.458, 0.148, 0.064), stainless, 0.014)
            for k in sides:
                box(
                    (3.004 * k, 1.031, -0.066),
                    (0.116, 2.032, 0.253),
                    saffron_line,
                    0.012,
                )
                for j in range(4):
                    box(
                        (3.004 * k, 0.276 + j * 0.481, -0.054),
                        (0.121, 0.249, 0.251),
                        ink,
                        0.007,
                    )
    motion(key, "x", [0, 84] if s > 0 else [-84, 0])
    for d in sides:
        with at((d * 3.224, y0, -0.05), axes(X)):
            turned(
                O,
                [
                    (0.163, -0.105),
                    (0.183, -0.029),
                    (0.159, 0.107),
                    (0.071, 0.107),
                    (0.071, -0.105),
                ],
                sound_blue,
                16,
                closed=True,
            )
            box((0.181, -0.123 * s, 0), (0.149, 0.36, 0.172), sound_blue, 0.019)


def river_ferry():
    edit(
        "Reshaped an open-ended car ferry around a full-width driving lane. Gave the wheelhouse sloped windows, a boarding ladder and mast lights. Cut and bored both approach plates, moved the outer connection markers onto them and surveyed four real parking spots."
    )
    from junctions import standing

    heel = 8.6445
    strip_rows = []
    for j, s in enumerate(sides):
        ro_ro_leaf(j, s, heel)
        mark = ("In", "Out")[j]
        register_link(mark, (0, heel * s, 0), (0, -s, 0))
        source.model.info["links"][mark]["internal"] = True
    levels = [-10.7365, -9.6905] + list(row(15, heel / 7)) + [9.6905, 10.7365]
    for y in levels:
        strip_rows.append([godpos((x, y, 0)) for x in (-3, 3)])
    add_course(
        "Main",
        strip_rows,
        "Handoff_0",
        "Handoff_1",
        "steel",
        folds=[
            dict(driver="Apron_0", start=0, end=2),
            dict(driver="Apron_1", start=16, end=18),
        ],
    )
    note(waterline=-0.964, clearance=["Apron_0", "Apron_1"])
    press(
        O,
        [
            (-1.997, 7.459, 15.412, 1.17),
            (-1.838, 7.915, 16.059, 1.106),
            (-1.166, 8.616, 17.018, 0.939),
            (-0.918, 8.643, 17.036, 0.91),
        ],
        "ae402b",
        n=5,
    )
    press(
        O,
        [
            (-1.017, 8.624, 17.023, 0.921),
            (-0.713, 8.795, 17.146, 0.726),
            (-0.256, 8.81, 17.186, 0.466),
            (-0.129, 8.77, 17.108, 0.37),
        ],
        sound_blue,
        n=5,
    )
    press(
        O,
        [(-0.91, 8.733, 17.108, 0.873), (-0.817, 8.788, 17.139, 0.841)],
        rimwhite,
        n=5,
    )
    box((0, 0, -0.126), (8.88, 17.087, 0.252), "M717d84", 0.044)
    for s in sides:
        box((s * 3.085, 0, 0.009), (0.193, 16.919, 0.03), saffron_line, 0.007)
        for y in row(8, 2.122):
            box((s * 3.321, y, 0.141), (0.16, 1.986, 0.342), rimwhite, 0.027)
            for q in sides:
                cyl((s * 3.329, y + q * 0.78, 0.48), 0.043, 1.013, iron_blue, n=9)
                box(
                    (s * 3.334, y + q * 0.78, 0.968),
                    (0.129, 0.142, 0.178),
                    sound_blue,
                    0.021,
                )
        for z in (0.612, 1.005):
            cyl((s * 3.319, 0, z), 0.047, 16.49, sound_blue, Y, n=9)
        for y in row(5, 3.346):
            with at((4.414 * s, y, 0), rot=(0, 0, P * 0.5 * s)):
                sea_tyre((0, -0.139, -0.863), 0.617, F)
                box((0, 0, -0.061), (0.791, 0.089, 0.269), gunmetal, 0.016)
                box((0, -0.066, -0.19), (0.481, 0.133, 0.181), stainless, 0.014)
        for j, y in enumerate((-5.848, 0, 5.848)):
            box((1.563 * s, y, 0.006), (2.677, 0.111, 0.019), rimwhite, 0.003)
        for y in (-7.578, 7.578):
            with at((s * 3.872, y, 0), rot=(0, 0, P / 2)):
                tied_bitt(O, 0.512)
        for j in range(2):
            k = 2 * (s > 0) + j
            standing(
                "Car_" + str(k),
                (1.522 * s, -2.925 + 5.85 * j, 0.023),
                180,
                2.823,
                5.601,
                [1, 4, 3, 18][k],
            )
    for j in row(8, 1.993):
        box((0, j, 0.008), (0.123, 1.211, 0.018), rimwhite, 0.004)
    c = "fff0cf"
    # Narrow service trunk keeps the cabin outboard of the guide rails.
    box((3.922, 0, 1.061), (0.987, 3.284, 2.144), c, 0.063)
    box((3.921, 0, 2.057), (1.239, 3.742, 0.239), iron_blue, 0.021)
    for s in sides:
        for h in (0.631, 0.782, 0.933, 1.084):
            box((4.419, 0.967 * s, h), (0.092, 0.884, 0.107), sound_blue, 0.014)
        disk((4.428, 0.873 * s, 1.619), 0.338, 0.103, brass, X, n=20)
        disk((4.481, 0.873 * s, 1.619), 0.278, 0.041, "J233852", X, n=20)
        beam(
            (3.793, 1.244 * s, 1.333),
            (2.903, 1.496 * s, 2.258),
            0.153,
            sound_blue,
            0.012,
        )
    buoy((4.58, 0, 1.12), X, 0.457)
    box((4.483, 0, 1.052), (0.166, 0.363, 0.871), c, 0.017)
    wheelhouse((3.741, 0, 2.178), 1.959, 3.888, 2.146, c, sound_blue, hull_red)
    with at((3.732, 0, 4.438)):
        cyl((0, 0.143, 0.817), 0.077, 1.733, gunmetal, n=10)
        cyl((0, 0.143, 1.449), 0.061, 1.133, gunmetal, X, n=8)
        for s in sides:
            cyl(
                (0.503 * s, 0.143, 1.554),
                0.091,
                0.177,
                "Affd176" if s > 0 else "Lef4727",
                n=9,
            )
        pennant((0, 0.143, 1.246), 1.189, 0.581, "Fe34b35", -0.298)
        disk((0, 0.143, 1.735), 0.091, 0.151, "Lfff1bd", Z)
        for q in (-0.286, 0.286):
            with at((q, -1.261, -0.087), rot=(0, 0, 0.218)):
                cyl((0, 0, 0.372), 0.161, 0.93, sound_blue)
                cyl((0, 0, 0.676), 0.171, 0.17, hull_red)
                disk((0, 0, 0.842), 0.129, 0.012, ink, Z, n=12)
    with at((3.956, 2.142, 0)):
        for x in (-0.296, 0.296):
            cyl((x, 0, 1.233), 0.037, 2.441, stainless)
            for z in (0.241, 1.48, 2.051):
                cyl((x, -0.25, z), 0.041, 0.517, stainless, Y, n=9)
        for z in row(8, 0.279):
            cyl((0, 0, 1.264 + z), 0.032, 0.623, stainless, X, n=8)
    for s in sides:
        with at((3.763, s * 1.983, 2.652), rot=(0, 0, P if s > 0 else 0)):
            flat_panel(O, 1.726, 0.498, 0.099, 0.069, sound_blue)
            enamel(
                (0, -0.062, 0), "LARK", 0.296, rimwhite, 0.034, width=1.257, name=None
            )
        for y in (-5.841, 5.841):
            with at((3.309 * s, y, 0.843), rot=(0, 0, -s * 0.5 * P)):
                box((0, 0, 0.137), (0.641, 0.186, 0.114), iron_blue, 0.011)
                buoy((0, -0.111, 0.014), F, 0.341)


def floating_walk():
    edit(
        "Re-cut the four rafts as independently rolling decks on a continuous centre shaft. Fitted open bearings below the planks, held the drums in metal bands and returned a padded edge strip to each module."
    )
    pivots = ["Float_" + str(j) for j in range(4)]
    r = Run(12.692, width=5.282, sections=24).path("wood", single=True, modules=pivots)
    cyl((0, 0, -0.641), 0.063, 12.691, stainless, Y, n=16)
    for j, y in enumerate(row(4, 3.173)):
        key = pivots[j]
        with part(key, (0, y, -0.641)), at((0, y, 0)):
            for s in sides:
                with at((0, s * 1.33, -0.641), axes(Y)):
                    turned(
                        O,
                        [
                            (0.193, -0.128),
                            (0.193, 0.128),
                            (0.077, 0.128),
                            (0.077, -0.128),
                        ],
                        gunmetal,
                        n=12,
                        closed=True,
                    )
                box((0, s * 1.33, -0.389), (0.187, 0.233, 0.361), sound_blue, 0.016)
                box((0, s * 1.33, -0.203), (5.341, 0.179, 0.226), gunmetal, 0.013)
                with at((s * 1.862, 0, -0.779), axes(Y)):
                    turned(
                        O,
                        [
                            (0.394, -1.537),
                            (0.463, -1.522),
                            (0.521, -1.382),
                            (0.523, 1.383),
                            (0.479, 1.492),
                            (0.343, 1.544),
                        ],
                        "3082aa",
                        n=16,
                    )
                    for d in sides:
                        ring((0, 0, d * 1.366), 0.524, 0.039, iron_blue, n=16, k=5)
                        disk((0, 0, 1.522 * d), 0.259, 0.058, sound_blue, Z, n=12)
                        ring((0, 0, d * 0.894), 0.531, 0.062, stainless, n=16, k=5)
                        for q in sides:
                            box(
                                (q * 0.34, -0.406, d * 0.894),
                                (0.129, 0.316, 0.132),
                                gunmetal,
                                0.007,
                            )
                box((s * 2.814, 0, -0.111), (0.148, 3.112, 0.393), rubber, 0.041)
                box((s * 2.713, 0, -0.023), (0.138, 3.124, 0.327), sound_blue, 0.021)
                for t in sides:
                    box(
                        (s * 2.799, 1.229 * t, -0.083),
                        (0.194, 0.264, 0.381),
                        gold,
                        0.029,
                    )
            for q in sides:
                box((0, q * 1.524, -0.059), (5.396, 0.121, 0.151), stainless, 0.011)
                for x in row(6, 0.827):
                    box((x, q * 1.524, 0.014), (0.142, 0.116, 0.044), gunmetal, 0.006)
                    bolt((x, q * 1.524, 0.037), 0.031, Z, brass)
                for u in (-2.448, 2.448):
                    box((u, q * 1.034, -0.016), (0.152, 0.614, 0.066), rimwhite, 0.011)
            for k, v in enumerate(row(9, 0.349)):
                box((0, v, -0.075), (5.372, 0.338, 0.147), fleck("Bce9052"), 0.009)
                for s in sides:
                    bolt((s * 2.299, v, 0), 0.033, Z)
            for x in row(3, 1.759):
                box((x, 0, -0.163), (0.257, 3.132, 0.091), creosote, 0.009)
        motion(key, "z", [-3, 3])
    note(clearance=pivots, waterline=-0.739)


def quay_elbow():
    edit(
        "Opened a left turn across the quay. Shared one flat apron between both paths so a physics wheel hits a single surface. Set mooring gear and hanging tyres only on the water side. Carved a wet lower course and inset the ladder."
    )
    from junctions import apron

    r = Run(8).path(apron=True)
    with at((0, -4, 0)):
        Run(2 * P, -P / 2, width=6, sections=20).path(
            "asphalt", "Quay", "In", "West", skip=("In",), single=True, apron=True
        )
    apron([(-4, -4), (4, -4), (4, 4), (-4, 4)], "Nbda995", depth=0.338)
    box((0, 0, -1.798), (7.802, 7.813, 3.183), shadowstone, 0.033)
    for j in range(4):
        with at(rot=(0, 0, P * 0.5 * j)):
            for k in range(5):
                count = 5 + k % 2
                step = 7.924 / count
                for x in row(count, step):
                    box(
                        (x, -3.921, -0.517 - k * 0.627),
                        (step - 0.017, 0.131, 0.611),
                        fleck("N9a8e7c" if k < 2 else "N65675f"),
                        0.013,
                    )
    from junctions import paint_turn, flat_line

    # Follow the turn with a worn ochre line rather than leaving the junction blank.
    for j in range(8):
        t = (j + 0.11) * P / 16
        p = (-4 + cos(t) * 3.996, -4 + sin(t) * 3.996, 0)
        q = (-4 + cos(t + 0.122) * 3.996, -4 + sin(t + 0.122) * 3.996, 0)
        flat_line(p, q, 0.119, "f9cc70")
    for x in (1.089, 2.714):
        flat_line((x, -3.916, 0), (x, 3.916, 0), 0.045, shadowstone, 0.004)
    paint_turn(1.859, 2.376, 0, rimwhite, 0.723)
    paint_turn(-2.68, 1.304, P * 0.5, rimwhite, 0.581)
    for p in ((2.181, -2.749), (-2.832, 2.624)):
        with at((*p, 0)):
            disk((0, 0, 0.004), 0.447, 0.026, gunmetal, Z, n=20)
            ring((0, 0, 0.018), 0.392, 0.02, stainless, Z, n=20, k=5)
            for x in row(6, 0.104):
                box(
                    (x, 0, 0.019),
                    (0.053, sqrt(0.333**2 - x * x) * 2, 0.038),
                    stainless,
                    0.007,
                )
    for y in (-3.544, 3.508):
        for x in row(6, 1.046):
            box((x, y, -0.002), (0.991, 0.119, 0.019), kerbstone, 0.006)
    # Bed the edge stones away from the two approaches.
    for y in row(8, 0.994):
        box((3.829, y, -0.038), (0.463, 0.986, 0.212), fleck(kerbstone), 0.02)
        if abs(y) > 1.331:
            bolt((3.894, y, 0.072), 0.036, Z)
    box((3.401, 0, 0.007), (0.103, 7.967, 0.014), saffron_line, 0.002)
    for y in row(10, 0.786):
        box((3.601, y, 0.012), (0.252, 0.374, 0.027), rimwhite, 0.006)
    for s in sides:
        with at((3.507, s * 3.18, 0.036), rot=(0, 0, P * 0.5)):
            tied_bitt(O, 0.536)
            for j in range(3):
                ring((0, 0, 0.17 + j * 0.057), 0.19, 0.033, "d69b59", n=12, k=6)
        for i in range(2):
            with at((4.11, (1.289 + 1.597 * i) * s, -0.109), rot=(0, 0, P / 2)):
                box((0, 0, -1.233), (0.362, 0.328, 2.532), creosote, 0.026)
                sea_tyre((0, -0.207, -0.847), 0.548, F)
                for z in (-0.161, -2.101):
                    box((0, 0, z), (0.419, 0.379, 0.14), gunmetal, 0.013)
                    disk((0, -0.194, z), 0.049, 0.059, stainless, n=7)
        tube(
            [
                (4.354, s * 0.299, -2.557),
                (4.354, s * 0.299, 0.391),
                (4.309, s * 0.299, 0.491),
                (4.221, s * 0.299, 0.531),
                (3.951, s * 0.299, 0.531),
                (3.854, s * 0.299, 0.414),
                (3.854, s * 0.299, 0.061),
            ],
            0.042,
            stainless,
            n=9,
        )
        for z in row(3, 0.896):
            cyl((4.151, 0.299 * s, -1.365 + z), 0.044, 0.472, gunmetal, X, n=9)
    for z in row(9, 0.302):
        cyl((4.354, 0, z - 1.114), 0.033, 0.621, stainless, Y, n=9)
    socket("Ladder", (4.314, 0, 0))
    note(waterline=-1.238)


def slip_stone():
    edit(
        "Cut drainage ribs across a tidal slip. The concrete darkens below the tide line. Inset paired trailer guides, a mooring cleat and a hand winch in bushed seats, then marked the submersion point and open water edge."
    )
    r = Run(14.481, height=-3.813, sections=52).path("concrete", single=True, slip=True)
    source.model.info["links"]["Out"]["launch"] = True
    r.strip(0, 6.688, -0.029, 0.574, shadowstone)
    r.ribbon(
        [(x, 0) for x in row(13, 0.5)],
        "Nafa99e",
        shade=lambda t, x, z, i, j: fleck(
            mix(
                "bdb8a8", "5b716f", min(1, max(0, (t - 0.457) * 5 + 0.084 * sin(4 * x)))
            ),
            0.044,
        ),
    )
    for j in range(32):
        t = (j + 0.414) / 32
        r.strip(
            0,
            5.869,
            0.029,
            0.058,
            fleck("Naea699" if t < 0.544 else "N597973", 0.047),
            t,
            t + 0.01,
            n=1,
        )
    for s in sides:
        x = 3.097 * s
        r.strip(x, 0.25, 0.243, 0.691, basin)
        r.strip(x, 0.267, 0.273, 0.114, kerbstone)
        r.strip(s * 1.283, 0.122, 0.043, 0.112, stainless)
        for j in range(6):
            t = 0.054 + j * 0.146
            r.strip(x, 0.276, 0.279, 0.119, "f5bc38", t, t + 0.062)
        for j in range(6):
            t = 0.598 + 0.061 * j + 0.021 * sin(j * 6.15 + s)
            with r.at(t, s * 3.316, -0.323):
                schist(
                    O,
                    (
                        rng().uniform(0.521, 1.134),
                        rng().uniform(0.714, 1.731),
                        rng().uniform(0.148, 0.471),
                    ),
                    fleck("696d5a", 0.217),
                    0.015 * j,
                    0.14 * s,
                )
                for q in range(2):
                    soft_rock(
                        (0.316 * s, 0.193 * q, -0.126),
                        (0.303, 0.259, 0.247),
                        fleck("6b785e", 0.224),
                    )
    with at(r.grid(0.093, -3.185, 0.253)):
        tied_bitt(O, 0.571)
    p = r.grid(0.157, 3.286, 0.216)
    with at(p):
        box((0.114, 0, -0.068), (0.838, 0.984, 0.244), gunmetal, 0.034)
        for s in sides:
            box((s * 0.327, 0, 0.244), (0.08, 0.436, 0.517), saffron_line, 0.029)
            with at((s * 0.327, 0, 0.617), axes(X)):
                turned(
                    O,
                    [(0.174, -0.054), (0.182, 0.054), (0.071, 0.054), (0.071, -0.054)],
                    gunmetal,
                    14,
                    closed=True,
                )
        with part("Reel", (0, 0, 0.617)), at((0, 0, 0.617)):
            cyl(O, 0.056, 0.922, stainless, X, n=12)
            cyl(O, 0.162, 0.398, sound_blue, X)
            for s in sides:
                cyl((s * 0.211, 0, 0), 0.247, 0.049, hull_red, X, 0.013, n=16)
            for x in row(8, 0.048):
                ring((x, 0, 0), 0.178, 0.03, "d79c55", X, n=16, k=6)
            box((0.466, 0, 0.121), (0.067, 0.089, 0.351), gunmetal, 0.011)
            cyl((0.579, 0, 0.288), 0.057, 0.253, creosote, X, n=9)
    motion("Reel", "x")
    socket("Tide", r.grid(0.574))
    note(waterline=godpos(r.grid(0.574))[1], clearance=["Reel"])
