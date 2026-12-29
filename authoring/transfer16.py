"""Vertical freight, two harbour cranes and long travel carriers."""

from dock16 import *
from kits.street import cross_symbol
from hazard_tools import teeth_wheel


def wheel(p, r, d, c, axis=Y):
    """Flanged rope sheave with five lightening recesses and a shaft key."""
    with at(p, axes(axis), (r, r, d)):
        lathe(
            O,
            [
                (0.341, -0.479),
                (0.847, -0.477),
                (0.875, -0.582),
                (1, -0.579),
                (1, -0.289),
                (0.886, -0.19),
                (0.884, 0.191),
                (1, 0.282),
                (1, 0.577),
                (0.877, 0.574),
                (0.849, 0.48),
                (0.341, 0.48),
            ],
            c,
            n=20,
        )
        cyl(O, 0.324, 1.229, BEAM, n=12)
        for s in sides:
            cyl((0, 0, 0.642 * s), 0.208, 0.137, HONEY, n=6)
            for x, y in circle(5):
                cyl((x * 0.593, y * 0.593, 0.488 * s), 0.115, 0.021, DARK, b=0, n=8)


def loft():
    edit(
        "Built the freight car in cast iron and rosewood, framed with fluted columns. Music shop monograms and brass piano keys identify the upper landing."
    )
    edit(
        "Drove the overhead drums, landing pointer and two running ropes from the car height. Park a flatbed at Rig and follow Loft for the second floor."
    )
    patina = "237265"
    oxide = "153e41"
    wall = "417f71"
    fern = "91bda0"
    mahogany = "B8d492e"
    solid((0, 0, 0.241), (3.582, 3.008, 0.482))
    packer((0, 0, 0), 3.727, 3.168, 0.497, GROUT, CURB)
    socket("Loft", (0, 1.428, DECK + 2.884))
    for s in sides:
        x = s * 1.612
        solid((x, 0, 3.068), (0.322, 2.967, 6.136))
        for t in sides:
            y = t * 1.297
            with at((x, y, 0)):
                press(
                    O,
                    [
                        (0, 0.542, 0.537, 0.058),
                        (0.249, 0.526, 0.517, 0.066),
                        (0.422, 0.462, 0.454, 0.064),
                        (0.668, 0.462, 0.454, 0.064),
                        (0.712, 0.501, 0.484, 0.046),
                    ],
                    CURB,
                    n=3,
                )
                lathe(
                    O,
                    [
                        (0.203, 0.704),
                        (0.227, 0.769),
                        (0.226, 0.834),
                        (0.18, 0.981),
                        (0.119, 1.086),
                        (0.119, 5.473),
                        (0.152, 5.51),
                        (0.157, 5.561),
                        (0.199, 5.662),
                        (0.219, 5.696),
                        (0.214, 5.878),
                    ],
                    patina,
                    16,
                )
                for u, v in circle(6):
                    cyl((0.117 * u, 0.117 * v, 3.282), 0.018, 4.225, oxide, n=6)
                for z, r in [
                    (0.848, 0.214),
                    (1.084, 0.137),
                    (5.427, 0.139),
                    (5.672, 0.198),
                ]:
                    cyl((0, 0, z), r, 0.069, HONEY, n=16)
                cyl((0, 0, 3.619), 0.172, 0.274, oxide, n=16)
                lens((0, 0.161 * t, 3.612), 0.113, GLOW, (0, t, 0), HONEY)
            curl(
                [
                    (x, y, 4.983),
                    (x, y, 5.543),
                    (x, 0.89 * t, 5.852),
                    (x, 0.203 * t, 5.929),
                ],
                0.057,
                patina,
                n=7,
            )
            arc(
                (x, y * 0.691, 5.586),
                0.165,
                0.027,
                HONEY,
                axis=X,
                n=16,
                start=0,
                end=T - 0.061,
                k=6,
            )
        girder((x, 0, 0.475), (x, 0, 6.05), 0.387, oxide)
        box((x, 0, 3.636), (0.311, 2.721, 0.193), patina, 0.022)
        box((x, 0, 5.883), (0.271, 2.931, 0.247), patina, 0.031)
        for z in [1.013, 3.782, 5.389]:
            box((x, 0, z), (0.397, 0.451, 0.122), HONEY, 0.028)
        # Vertical shaft guards with a central diamond and an empty landing gate at both levels.
        with face_plate((s * 1.693, 0, 0), (s, 0, 0)):
            for z in [1.849, 4.537]:
                for t in sides:
                    beam(
                        (1.183 * t, 0, z + 0.754),
                        (0.123 * t, 0, z - 0.739),
                        0.073,
                        patina,
                    )
                    beam(
                        (1.183 * t, 0, z - 0.739),
                        (0.123 * t, 0, z + 0.754),
                        0.073,
                        patina,
                    )
                    guide((0.658 * t, -0.018, z), F, 0.094, HONEY, 0.073)
    # Brass keys reference the piano without blocking the landings.
    for t in sides:
        with face_plate((0, 1.549 * t, 5.974), (0, t, 0)):
            for s in sides:
                for j in range(7):
                    u = s * (0.427 + j * 0.177)
                    box((u, 0, 0), (0.168, 0.09, 0.274), BUTTER, 0.011)
                    if j in (0, 1, 3, 4, 5):
                        box(
                            (u + s * 0.082, -0.069, 0.056),
                            (0.081, 0.069, 0.184),
                            DARK,
                            0.009,
                        )
    box((0, 0, 5.984), (3.81, 3.031, 0.343), oxide, 0.041)
    box((0, 0, 6.194), (3.958, 3.224, 0.161), patina, 0.036)
    box((0, 0, 6.303), (4.041, 3.249, 0.074), HONEY, 0.018)
    solid((0, 0, 6.066), (3.846, 3.011, 0.432))
    # Indicator dial is mechanically tied to the floor.
    p = (0, -1.703, 6.024)
    bezel(p, 0.421, F, HONEY, count=9, hand=False)
    with part("FloorHand", p):
        needle(p, 0.421, -1.671)
    motor("FloorHand", "z", [-192, 0], curve=-192)
    with at((0, 1.629, 6.029), (0, 0, P)):
        disk(O, 0.412, 0.157, HONEY)
        disk((0, -0.091, 0), 0.336, 0.041, oxide)
        text_tag((0, -0.124, 0), "L", 0.433, BUTTER)
    with part("Lift", (0, 0, 0.708)):
        box((0, 0, 0.671), (2.624, 2.864, 0.251), mahogany, 0.039)
        planks((0, 0, 0.804), (2.62, 2.866, 0.118), ASH, 11)
        solid((0, 0, 0.704), (2.621, 2.857, 0.318))
        socket("Cargo", (0, 0, DECK))
        for s, key in zip(sides, ("West", "East")):
            x = s * 1.252
            box((x, 0, 1.432), (0.152, 0.323, 1.219), patina, 0.037)
            socket(key, (x, 0, 1.976))
            ring((x, 0, 2.026), 0.108, 0.031, HONEY, Y, n=14, k=6)
            with at((x, 0, DECK), (0, 0, P / 2)):
                safety_rail(O, 2.569, 0.991, HONEY, 5)
            for z in [1.113, 1.718]:
                guide((1.348 * s, 0, z), Y, 0.13, oxide, 0.161)
            solid((x, 0, 1.423), (0.141, 2.642, 1.12))
            bump((0, 1.449 * s, 0.687), 2.528, 0.194, HONEY, (0, s, 0), 10)
    motor("Lift", "y", [0, 2.884], "slide")
    for s, key in zip(sides, ("West", "East")):
        wire((s * 1.252, 0, 6.061), (s * 1.252, 0, 1.976), key, 0.042, BEAM)
        # Route the two wire ropes to the first groove of a common winding shaft.
        y = 0.241
        box((1.439 * s, y, 6.483), (0.178, 0.514, 0.416), oxide, 0.03)
        guide((1.54 * s, y, 6.663), (s, 0, 0), 0.178, HONEY, 0.09)
        stick((1.252 * s, 0, 6.174), (1.252 * s, 0, 6.687), 0.039, BEAM)
    with part("BrakeShaft", (0, 0.241, 6.663)):
        cyl((0, 0.241, 6.663), 0.137, 3.121, BEAM, X)
        for s in sides:
            cyl((s * 0.94, 0.241, 6.663), 0.206, 0.818, EDGE, X)
            for x in [0.522, 1.314]:
                cyl((s * x, 0.241, 6.663), 0.283, 0.079, HONEY, X, n=22)
            for x in row(9, 0.079):
                ring((s * 0.933 + x, 0.241, 6.663), 0.225, 0.033, BEAM, X, n=16, k=5)
        cyl((0, 0.241, 6.663), 0.234, 0.762, patina, X)
        for u, v in circle(8):
            cyl((0, 0.241 + 0.224 * u, 6.663 + 0.224 * v), 0.023, 0.633, fern, X, n=6)
    motor("BrakeShaft", "x", curve=-degrees(2.884 / 0.241))
    keypad((1.609, -1.487, 1.524), oxide, True)
    lamp_box((1.626, -1.258, 6.344), 0.123, GLOW, oxide)


def shuttle():
    edit(
        "Cut a rack to a 12-tooth pinion, matched four flanged wheels to the travel and landed the pallet clear of the working bumpers."
    )
    edit(
        "Set the brickworks initials and fork pockets into the carriage. Rebuilt the fenced end with a signal bridge and an accessible call pedestal."
    )
    blue = "225577"
    punch = "ee7729"
    edge = "367b98"
    rail_z = 0.322
    rr = 0.147
    for s in sides:
        x = s * 1.133
        solid((x, 1.832, 0.155), (0.412, 6.398, 0.31))
        box((x, 1.828, 0.083), (0.443, 6.394, 0.166), GROUT, 0.039)
        box((x, 1.828, 0.183), (0.265, 6.245, 0.065), EDGE, 0.011)
        box((x, 1.828, 0.247), (0.089, 6.202, 0.114), BEAM, 0.011)
        box((x, 1.828, 0.295), (0.174, 6.217, 0.054), BRIGHT, 0.007)
        for y in [-1.277, 4.875]:
            box((x, y, 0.272), (0.359, 0.168, 0.402), BEAM, 0.033)
            box((x, y, 0.442), (0.369, 0.181, 0.126), punch, 0.024)
        for j in range(9):
            y = -0.951 + 0.687 * j
            for t in sides:
                bolt((x + 0.161 * t, y, 0.176), 0.046, Z, EDGE)
            if s == -1:
                box((0, y, 0.067), (2.133, 0.154, 0.134), ROCK, 0.009)
        with at((s * 1.562, 3.362, 0), (0, 0, P * 0.5)):
            safety_rail(O, 3.193, 1.103, punch, n=4)
            for x in row(4, 1.064):
                box((x, 0, 0.122), (0.189, 0.182, 0.244), blue, 0.029)
            box((0, 0, 0.259), (3.179, 0.059, 0.153), BEAM, 0.003)
            solid((0, 0, 0.583), (3.354, 0.102, 1.166))
    # Set pitch against roller diameter rather than estimating a generic gear ratio.
    pitch = 0.128
    gear_r = 12 * pitch / T
    box((0, 1.801, 0.128), (0.324, 6.208, 0.136), BEAM, 0.018)
    for y in row(48, pitch):
        press(
            (0, 1.801 + y, 0),
            [(0.191, 0.273, 0.077, 0.009), (0.232, 0.249, 0.053, 0.008)],
            EDGE,
            n=1,
        )
    with part("Shuttle", (0, 0, 0.611)):
        socket("Cargo", (0, 0, DECK))
        solid((0, 0, 0.694), (2.814, 2.281, 0.338))
        box((0, 0, 0.707), (2.839, 2.275, 0.154), blue, 0.037)
        for t in sides:
            y = t * 0.811
            key = "RearAxle" if t > 0 else "FrontAxle"
            with part(key, (0, y, rail_z + rr)):
                cyl((0, y, rail_z + rr), 0.054, 2.678, BEAM, X)
                for s in sides:
                    x = s * 1.133
                    cyl((x, y, rail_z + rr), rr, 0.224, EDGE, X, 0.019, n=20)
                    cyl((0.991 * s, y, rail_z + rr), 0.187, 0.047, BEAM, X, n=20)
                    cyl((1.338 * s, y, rail_z + rr), 0.096, 0.083, punch, X, n=12)
                    bolt((1.379 * s, y, rail_z + rr), 0.051, (s, 0, 0), BRIGHT)
                    box((1.384 * s, y, 0.544), (0.013, 0.041, 0.034), BUTTER, 0.004)
            motor(key, "x", curve=-degrees(3.601 / rr))
            for s in sides:
                box((s * 1.28, y, 0.576), (0.09, 0.372, 0.19), blue, 0.023)
                box((s * 0.868, y, 0.551), (0.149, 0.266, 0.226), BEAM, 0.026)
        with part("Pinion", (0, 0, 0.21 + gear_r)):
            teeth_wheel((0, 0, 0.21 + gear_r), gear_r, 0.264, 12, EDGE, X)
            cyl((0, 0, 0.21 + gear_r), 0.097, 0.827, BEAM, X)
        motor("Pinion", "x", curve=-degrees(3.601 / gear_r))
        planks((0, 0, 0.804), (2.746, 2.265, 0.118), ASH, 10, False)
        for s in sides:
            box((s * 1.255, 0, 0.884), (0.119, 2.182, 0.092), punch, 0.016)
            box((s * 0.442, 0, 0.539), (0.238, 2.183, 0.237), blue, 0.034)
            with face_plate((0, 1.097 * s, 0.637), (0, s, 0)):
                flat_panel(O, 2.809, 0.31, 0.108, 0.051, blue)
                for t in sides:
                    box(
                        (t * 0.447, -0.066, 0.014), (0.429, 0.054, 0.177), BRIGHT, 0.013
                    )
                    box((t * 0.447, -0.096, 0.014), (0.357, 0.009, 0.118), HIDE, 0.012)
                    bump((1.044 * t, -0.073, 0.029), 0.664, 0.184, punch, k=4)
                text_tag((0, -0.067, 0), "B", 0.154, BUTTER)
    motor("Shuttle", "z", [-3.601, 0], "slide")
    p = (0, 5.136, 0.611)
    box(p, (3.293, 0.292, 1.222), blue, 0.061)
    solid(p, (3.267, 0.283, 1.222))
    bump((0, 4.985, 0.991), 2.93, 0.283, gold, k=14)
    for s in sides:
        lamp_box((s * 1.31, 5.106, 1.221), 0.157, "Eff8229")
        lens((s * 1.32, 5.273, 0.674), 0.103, "Xff4223", Y)
        for x in [1.113, 0.553]:
            disk((s * x, 4.947, 0.644), 0.105, 0.127, HIDE)
            ring((s * x, 4.898, 0.64), 0.09, 0.016, EDGE, Y, n=12, k=6)
    with face_plate((0, 5.297, 0.633), Y):
        plain_print("BRICKWORKS", blue, BUTTER, punch, h=41, text_w=79)
        print_tag(O, 2.073, 0.534, punch, 0.049)
    for h, c in [(0.153, BEAM), (1.038, blue)]:
        box((-1.594, 1.557, h * 0.5), (0.271, 0.337, h), c, 0.031)
    keypad((-1.594, 1.477, 1.146), punch, True)
    solid((-1.591, 1.558, 0.581), (0.296, 0.357, 1.162))


def booth(p, c, trim, scale=1):
    """Glazed one-seat operator capsule with an eyebrow visor and deck access."""
    with at(p, scale=scale):
        press(
            O,
            [
                (0, 1.452, 1.438, 0.084),
                (0.139, 1.452, 1.438, 0.102),
                (0.251, 1.291, 1.291, 0.102),
                (0.443, 1.291, 1.291, 0.113),
            ],
            trim,
        )
        press(
            O,
            [
                (0.312, 1.282, 1.282, 0.087),
                (0.602, 1.339, 1.37, 0.153, -0.051),
                (1.437, 1.339, 1.369, 0.152, -0.051),
                (1.483, 1.264, 1.306, 0.127, -0.058),
            ],
            c,
        )
        glazing(
            (0, -0.746, 1.023),
            1.197,
            0.806,
            trim,
            r=0.115,
            g="22526a",
            t=0.054,
            bar=True,
        )
        for s in sides:
            with face_plate((0.667 * s, -0.042, 0.971), (s, 0, 0)):
                glazing(O, 1.217, 0.824, trim, r=0.085, g="214e5e", t=0.06)
                box((0.122, -0.007, -0.436), (0.195, 0.058, 0.054), BRIGHT, 0.012)
                box((0.191, -0.069, 0.005), (0.06, 0.042, 0.733), trim, 0.013)
            lens((s * 0.481, -0.694, 0.481), 0.087, GLOW, rim0=BEAM)
        press(
            O,
            [
                (1.38, 1.547, 1.592, 0.194, -0.106),
                (1.511, 1.546, 1.592, 0.193, -0.106),
                (1.582, 1.336, 1.397, 0.153, -0.112),
            ],
            c,
        )
        box((0, -0.846, 1.419), (1.409, 0.136, 0.077), trim, 0.024)
        with face_plate((0, 0.64, 1), Y):
            glazing((0, 0, 0.075), 1.148, 0.569, trim, g="22526a")
            ribs((0, 0, -0.297), 3, 0.052, 0.86, 0.029, BEAM)


def quay():
    edit(
        "Re-rigged the harbour derrick with a raised jib and an open spreader. The tote clears both the boom and the rear gate of the pickup."
    )
    edit(
        "Paired the counterweight and single-seat cab on a slew ring. Twin falls run over the head sheaves, with flanged rollers and a counted quay mark."
    )
    safety = "e98d26"
    signalred = "b64e23"
    enamel = "164b62"
    cream = "ffe3ad"
    x = 3.207
    packer((x, 0, 0), 3.062, 3.216, 0.444, CURB, ROCK)
    solid((x, 0, 0.222), (2.99, 3.144, 0.444))
    lathe(
        (x, 0, 0),
        [
            (1.238, 0.444),
            (1.373, 0.564),
            (1.344, 0.755),
            (1.238, 0.855),
            (1.238, 0.919),
            (1.105, 1.024),
            (1.109, 1.13),
        ],
        enamel,
        28,
    )
    solid((x, 0, 0.751), (2.091, 2.085, 0.634))
    for u, v in circle(14):
        bolt((x + 1.215 * u, 1.215 * v, 0.928), 0.068, Z, BRIGHT)
    ring((x, 0, 1.008), 1.146, 0.054, EDGE, n=32, k=6)
    with part("Slew", (x, 0, 1.136)):
        cyl((x, 0, 1.306), 1.179, 0.367, safety, n=32)
        ring((x, 0, 1.219), 1.178, 0.043, signalred, n=32, k=6)
        trellis((x, 0, 1.423), (x, 0, 6.273), 0.981, safety, 7, True)
        solid((x, 0, 3.764), (0.846, 0.879, 4.755))
        for z in [1.526, 3.436, 5.587, 6.184]:
            box((x, 0, z), (1.023, 1.024, 0.149), signalred, 0.019)
        trellis((x, 0, 3.258), (0.286, 0, 5.711), 0.659, safety, 6, True)
        # Stepped flyhead. The line exit is exactly over the deck centre.
        for s in sides:
            beam((0.849, s * 0.276, 5.423), (-0.26, s * 0.276, 5.531), 0.166, signalred)
            beam((0.372, s * 0.286, 5.907), (-0.219, s * 0.276, 5.57), 0.166, signalred)
            stick((x, 0.281 * s, 6.646), (-0.017, 0.281 * s, 5.829), 0.038, BEAM, n=7)
            stick(
                (x + 0.286, 0.257 * s, 6.302),
                (x + 1.254, 0.257 * s, 2.449),
                0.032,
                BEAM,
                n=7,
            )
            box((x + 1.227, 0.292 * s, 2.356), (0.191, 0.171, 0.261), BEAM, 0.017)
        with part("Sheave", (0, 0, 5.481)):
            wheel((0, 0, 5.481), 0.319, 0.469, BEAM)
            disk((0, 0, 5.481), 0.071, 0.904, HONEY)
        motor(
            "Sheave",
            "z",
            curve=[
                (0, 0),
                (0.324, -degrees(1.321 / 0.319)),
                (1, -degrees(1.321 / 0.319)),
            ],
        )
        for s in sides:
            wheel((x, 0.313 * s, 6.309), 0.343, 0.221, BEAM)
            guide((x, 0.59 * s, 6.311), (0, s, 0), 0.138, BRIGHT, 0.083)
        lamp_box((x, 0, 6.55), 0.149, "Xff5e35")
        # Counterbalance with cooling fins, serial and a service ladder.
        box((x + 0.968, 0.042, 1.874), (1.346, 1.63, 0.849), enamel, 0.127, k=2)
        for t in sides:
            with face_plate((x + 1.02, 0.827 * t, 1.861), (0, t, 0)):
                ribs(O, 5, 0.104, 0.891, 0.079, EDGE)
        with face_plate((x + 1.642, 0.042, 1.861), X):
            flat_panel(O, 1.204, 0.58, 0.074, 0.069, cream)
            text_tag((0, -0.052, 0), "Q 9", 0.373, enamel)
        with face_plate((x + 0.591, 0, 2.346), X):
            steps(O, 3.789, 0.527, 12, BRIGHT)
        booth((x, -1.19, 1.479), safety, enamel, 0.905)
        box((x, -1.326, 1.416), (1.518, 1.294, 0.17), BEAM, 0.037)
        beam((x, -0.365, 1.154), (x, -1.31, 1.352), (0.473, 0.191), BEAM)
        solid((x, -1.278, 2.218), (1.258, 1.239, 1.528))
        solid((x + 0.941, 0.037, 1.882), (1.292, 1.571, 0.843))
        with part("Basket", (0, 0, 0.753)):
            socket("Cargo", (0, 0, DECK))
            socket("Line", (0, 0, 3.721))
            box((0, 0, 0.71), (1.929, 1.749, 0.171), enamel, 0.022)
            planks((0, 0, 0.81), (1.843, 1.684, 0.106), ASH, 9)
            solid((0, 0, 0.745), (1.887, 1.693, 0.236))
            for u in sides:
                for s in sides:
                    a, b = 0.878 * s, 0.79 * u
                    stick((a, b, 0.678), (a, b, 2.978), 0.031, BEAM, n=7)
                    for z in [0.848, 2.785]:
                        cyl((a, b, z), 0.054, 0.147, HONEY, n=8)
                    stick((a, b, 2.95), (0.016 * s, 0.049 * u, 3.436), 0.029, EDGE, n=7)
                    ring(
                        (0.754 * s, 0.893 * u, 0.719),
                        0.076,
                        0.018,
                        BRIGHT,
                        Y,
                        n=12,
                        k=5,
                    )
                box((0, 0.786 * u, 2.918), (1.957, 0.141, 0.214), safety, 0.019)
                box((0.881 * u, 0, 2.918), (0.153, 1.568, 0.196), safety, 0.019)
                bump((0, 0.883 * u, 2.918), 1.618, 0.177, cream, (0, u, 0), 8)
            ring((0, 0, 3.439), 0.111, 0.034, HONEY, Y, n=16, k=6)
            press(
                (0, 0, 0),
                [
                    (3.505, 0.184, 0.216, 0.033),
                    (3.551, 0.251, 0.254, 0.052),
                    (3.695, 0.241, 0.229, 0.043),
                    (3.737, 0.123, 0.164, 0.046),
                ],
                BEAM,
            )
            for t in sides:
                disk((0, 0.126 * t, 3.609), 0.089, 0.03, safety)
        wire((0, 0, 5.481), (0, 0, 3.721), "Line", 0.049, BEAM)
    # Begin by moving away from the parked truck. The full joint range is available in the inspector.
    motor("Slew", "y", [-155, 155], curve=[(0, 0), (0.348, 0), (1, -124)])
    motor("Basket", "y", [-0.522, 1.321], "slide", [(0, 0), (0.324, 1.321), (1, 1.321)])


def straddle():
    edit(
        "Fitted the rail gantry with a cantilevered cab, keeper flanges, a service ladder and lettered end stops."
    )
    edit(
        "Separated the hoist from the cross travel. The generator rises on twin ropes between the girders, then indexes into the adjacent lane."
    )
    paint = "d94635"
    rubine = "953528"
    golden = "f6a137"
    shadow = "263a53"
    sea = "236d77"
    art = Print(paint, 464, 69)
    art.line(BUTTER, 2, (0.7, 6), (0.7, 94), (99.3, 94), (99.3, 6), (0.7, 6))
    art.text(BUTTER, "PORT  12", 50, 50, 63, 58, 1.768)
    for s in sides:
        x = 4.319 * s
        solid((x, 0, 2.582), (0.49, 2.137, 5.164))
        for t in sides:
            y = t * 1.319
            box((x, y, 0.055), (0.786, 1.846, 0.11), shadow, 0.029)
            box((x, y, 0.16), (0.169, 1.736, 0.1), BRIGHT, 0.012)
            cyl((x, y, 0.434), 0.241, 0.264, BEAM, X, 0.021, n=18)
            guide((x + s * 0.148, y, 0.434), (s, 0, 0), 0.154, rubine, 0.077)
            flat_panel((x, y, 0.659), 0.506, 0.846, 0.295, 0.139, paint, Z)
            box((x, y, 0.798), (0.542, 0.897, 0.114), BUTTER, 0.019)
            beam((x, y, 0.826), (x, 0.647 * t, 5.219), (0.326, 0.268), paint, 0.028)
            for z in [1.022, 2.839, 3.007, 4.794]:
                box(
                    (x, t * (1.445 - 0.154 * z), z),
                    (0.368, 0.396, 0.122),
                    BUTTER,
                    0.013,
                )
            beam((x, 0.716 * t, 4.869), (x - s * 0.951, 0.66 * t, 5.092), 0.154, rubine)
            if s == -1:
                box((0, 0.643 * t, 5.19), (9.678, 0.403, 0.412), paint, 0.028)
                box((0, 0.643 * t, 5.429), (9.68, 0.462, 0.103), shadow, 0.021)
                box((0, 0.641 * t, 4.971), (9.659, 0.452, 0.079), rubine, 0.011)
                print_tag((0, 0.863 * t, 5.191), 2.91, 0.356, BUTTER, 0.048, (0, t, 0))
                solid((0, 0.643 * t, 5.195), (9.667, 0.387, 0.468))
            for i in range(3):
                box(
                    ((3.301 + 0.354 * i) * s, 0.853 * t, 5.187),
                    (0.162, 0.02, 0.351),
                    BUTTER,
                    0.009,
                    (0, 0.281 * s, 0),
                )
            box((s * 4.681, 0.638 * t, 5.511), (0.192, 0.526, 0.369), BEAM, 0.039)
            bump((x, 0.889 * t, 5.186), 0.619, 0.234, golden, (0, t, 0), 4)
        box((x, 0, 0.749), (0.441, 3.466, 0.281), shadow, 0.027)
        for z, w in [(2.478, 2.229), (5.414, 1.784)]:
            box((x, 0, z), (0.246, w, 0.173), paint, 0.012)
        lamp_box((x, 0, 5.487), 0.156, "Xff4942")
        with face_plate((x, 1.752, 0.737), Y):
            lens(O, 0.109, "Xff4942")
    with face_plate((-4.536, 0, 0.874), (-1, 0, 0)):
        steps(O, 4.467, 0.613, 15, HONEY)
    booth((4.262, -1.495, 3.171), paint, shadow, 1.049)
    box((4.271, -1.526, 3.086), (1.689, 1.771, 0.209), shadow, 0.037)
    for s in sides:
        beam(
            (4.262 + s * 0.681, -1.426, 3.076),
            (4.262 + s * 0.728, -0.725, 5.142),
            0.098,
            shadow,
        )
    solid((4.273, -1.434, 3.893), (1.582, 1.577, 1.732))
    with part("Traveler", (0, 0, 5.493)):
        box((0, 0, 5.613), (2.284, 1.814, 0.187), golden, 0.048)
        box((0, 0, 5.851), (1.137, 1.14, 0.554), sea, 0.106, k=2)
        for s in sides:
            with face_plate((0, 0.572 * s, 5.934), (0, s, 0)):
                ribs(O, 3, 0.063, 0.714, 0.044, BRIGHT)
            p = (0.732 * s, 0, 5.653)
            with part("TrolleyA" if s < 0 else "TrolleyB", p):
                cyl(p, 0.081, 2.181, BEAM, Y)
                for t in sides:
                    wheel((0.732 * s, 0.691 * t, 5.653), 0.186, 0.168, shadow)
            motor(
                "TrolleyA" if s < 0 else "TrolleyB",
                "z",
                curve=[(0, 0), (0.51, 0), (1, degrees(2.298 / 0.186))],
            )
            box((0.951 * s, 0, 5.495), (0.239, 0.221, 0.224), BEAM, 0.031)
        lamp_box((0, 0, 6.114), 0.168, "Eff8942")
        with part("Cradle", (0, 0, 0.776)):
            socket("Cargo", (0, 0, DECK))
            box((0, 0, 0.672), (2.254, 1.712, 0.206), sea, 0.034)
            flat_panel((0, 0, 0.805), 2.187, 1.687, 0.116, 0.152, EDGE, Z)
            solid((0, 0, 0.738), (2.229, 1.699, 0.25))
            for s, key in zip(sides, ["Port", "Starboard"]):
                x = s * 0.951
                box((x, 0, 1.882), (0.164, 0.187, 2.394), golden, 0.021)
                solid((x, 0, 1.884), (0.161, 0.188, 2.372))
                socket(key, (x, 0, 3.122))
                for t in sides:
                    beam((x, t * 0.726, 0.726), (x, 0, 1.503), 0.106, golden)
                    guide((x, t * 0.092, 2.931), (0, t, 0), 0.104, BRIGHT, 0.061)
                bump((0, 0.244 * s, 3.039), 1.843, 0.214, golden, (0, s, 0), 10)
                for y in [-0.686, 0.686]:
                    box((x, y, 0.834), (0.184, 0.189, 0.156), shadow, 0.013)
            box((0, 0, 3.039), (2.293, 0.461, 0.227), golden, 0.029)
        for s, key in zip(sides, ["Port", "Starboard"]):
            wire((s * 0.951, 0, 5.419), (s * 0.951, 0, 3.122), key, 0.041, BEAM)
    motor("Traveler", "x", [-2.298, 2.298], "slide", [(0, 0), (0.51, 0), (1, -2.298)])
    motor("Cradle", "y", [-0.53, 1.696], "slide", [(0, 0), (0.476, 1.696), (1, 1.696)])


def alpine():
    edit(
        "Rolled a vermilion rescue car with a genuine 2.5 m cargo opening. A scalloped ice cornice, a white cross and the summit crest read from below."
    )
    edit(
        "Set the running wheels astride two parallel cables. The tandem bogies and both cable grips move with the suspended statue."
    )
    snow = "fff8eb"
    redcoat = "Jc93334"
    larch = "17534c"
    balsam = "276764"
    storm = "517387"
    socket("CableLeft", (-5.406, 0, 6.621))
    socket("CableRight", (5.406, 0, 6.621))
    cable = 0.969
    art = Print(redcoat, 368, 113)
    art.fill(snow, [(4, 16), (22, 89), (44, 16)])
    art.fill(redcoat, [(14, 16), (20, 42), (28, 32), (30, 51), (43, 16)])
    art.text(snow, "ICE", 71, 61, 45, 53)
    art.rect(snow, 71, 21, 46, 7)
    for s in sides:
        x = 3.797 * s
        solid((x, 0, 0.434), (1.523, 2.069, 0.868))
        packer((x, 0, 0), 1.588, 2.113, 0.788, ROCK, "Qd2b692")
        solid((x, 0, 3.369), (0.388, 1.113, 5.539))
        for t in sides:
            y = t * 0.708
            beam((x, y, 0.623), (x, t * 0.288, 5.941), 0.361, larch, 0.043)
            beam((x, t * 0.317, 4.366), (x, t * 1.261, 5.93), 0.18, balsam, 0.014)
            box((x, y, 0.953), (0.502, 0.453, 0.469), balsam, 0.034)
            box((x, y, 1.241), (0.488, 0.426, 0.128), snow, 0.017)
            with face_plate((x, y + t * 0.239, 0.946), (0, t, 0)):
                bolt(O, 0.072, c=HONEY)
            wheel((x, cable * t, 6.197), 0.433, 0.313, storm)
            disk((x, cable * t, 6.197), 0.101, 0.534, balsam)
            bolt((x, 1.246 * t, 6.197), 0.088, (0, t, 0), BRIGHT)
            # Separate bearing brackets and return strand, visible from the loading lane.
            beam((x, t * 1.274, 5.814), (x, t * 1.183, 6.217), 0.154, larch)
        box((x, 0, 5.852), (0.611, 2.836, 0.201), balsam, 0.032)
        box((x, 0, 5.976), (0.651, 2.863, 0.085), snow, 0.016)
        box((x, 0, 3.581), (0.364, 1.301, 0.169), balsam, 0.012)
        box((x, 0, 2.109), (0.364, 1.58, 0.173), balsam, 0.012)
        cyl((0, cable * s, 6.621), 0.043, 10.812, BEAM, X, n=9)
        cyl((0, cable * s, 5.747), 0.026, 10.812, EDGE, X, n=8)
    with part("Gondola", (0, 0, 6.62)):
        socket("Cargo", (0, 0, DECK))
        press(
            O,
            [
                (0.426, 2.466, 2.515, 0.25),
                (0.491, 2.738, 2.796, 0.274),
                (0.636, 2.889, 2.945, 0.253),
                (0.812, 2.918, 2.962, 0.208),
            ],
            balsam,
            n=5,
        )
        planks((0, 0, 0.801), (2.711, 2.763, 0.124), ASH, 10)
        solid((0, 0, 0.673), (2.748, 2.774, 0.38))
        for s in sides:
            x = s * 1.346
            with face_plate((x, 0, 0), (s, 0, 0)):
                flat_panel((0, 0, 1.197), 2.742, 0.894, 0.171, 0.122, redcoat)
                print_tag((0, -0.102, 1.212), 1.586, 0.526, snow, 0.039)
                box((0, 0, 1.627), (2.653, 0.193, 0.119), snow, 0.037, k=2)
                for t in sides:
                    giz = t * 1.094
                    box(
                        (giz, -0.088, 1.182),
                        (0.112, 0.032, 0.461),
                        snow,
                        0.013,
                        (0, 0.257, 0),
                    )
            solid((x, 0, 1.214), (0.149, 2.644, 0.81))
            for u in sides:
                beam(
                    (x, 1.247 * u, 0.763),
                    (x * 0.798, 1.166 * u, 3.648),
                    0.129,
                    balsam,
                    0.022,
                )
                beam(
                    (x * 0.798, 1.166 * u, 3.648),
                    (0, 0.969 * u, 4.87),
                    0.139,
                    BRIGHT,
                    0.016,
                )
            # Drop link aligns with the balance truck between the paired grooved rollers.
            box((0, 0.969 * s, 5.707), (0.182, 0.153, 1.962), balsam, 0.021)
            box((0, 0.969 * s, 6.454), (1.413, 0.211, 0.196), larch, 0.041)
            for u in sides:
                y = 0.969 * s
                p = (u * 0.451, y, 6.832)
                k = ("Valley" if s > 0 else "Peak") + ("A" if u > 0 else "B")
                with part(k, p):
                    wheel(p, 0.192, 0.324, redcoat)
                motor(
                    k,
                    "z",
                    curve=[
                        (0, 0),
                        (0.337, degrees(1.481 / 0.192)),
                        (1, -degrees(1.481 / 0.192)),
                    ],
                )
                box(
                    (u * 0.451, y + 0.189 * s, 6.64),
                    (0.119, 0.065, 0.452),
                    balsam,
                    0.013,
                )
                bolt((u * 0.451, y + 0.238 * s, 6.832), 0.065, (0, s, 0), HONEY)
        box((0, 0, 4.829), (0.197, 2.209, 0.208), balsam, 0.025)
        box((0, 1.288, 1.203), (2.615, 0.131, 0.796), redcoat, 0.027)
        with face_plate((0, 1.365, 1.218), Y):
            print_tag(O, 1.621, 0.541, snow)
        disk((0, -1.454, 0.634), 0.185, 0.082, snow, n=18)
        cross_symbol((0, -1.509, 0.623), 0.134, redcoat)
        for s in sides:
            lens((0.961 * s, -1.438, 0.681), 0.092, GLOW, rim0=balsam)
        # Snow mantle sits over a nested folded steel rim. Rounded icicles vary in length.
        press(
            O,
            [
                (3.547, 2.375, 2.687, 0.161),
                (3.625, 2.491, 2.779, 0.211),
                (3.714, 2.453, 2.708, 0.21),
            ],
            redcoat,
            n=4,
        )
        press(
            O,
            [
                (3.683, 2.463, 2.762, 0.192),
                (3.775, 2.504, 2.806, 0.194),
                (3.861, 2.299, 2.62, 0.263),
                (3.886, 1.971, 2.211, 0.294),
            ],
            snow,
        )
        solid((0, 0, 3.659), (2.396, 2.696, 0.224))
        for j, x in enumerate(row(10, 0.209)):
            ell(
                (x, -1.373, 3.734),
                (0.153, 0.08, 0.089 + 0.036 * sin(j * 0.887)),
                snow,
                n=10,
                m=5,
            )
            if j % 3 == 1:
                stick(
                    (x, -1.398, 3.732),
                    (x - 0.004, -1.418, 3.513 + 0.046 * cos(j * 1.21)),
                    0.043,
                    snow,
                    0.007,
                    n=6,
                )
    motor(
        "Gondola", "x", [-1.481, 1.481], "slide", [(0, 0), (0.337, -1.481), (1, 1.481)]
    )


def field_lock():
    edit(
        "Wound twin helical coils onto ceramic bobbins, jacketed the high-voltage leads and machined a keyed isolation disc with a ring of glass windows."
    )
    edit(
        "Added an interlock sequence. Both polarity shoes retract before rotation and close only once the magnet is square to the jaws."
    )
    cold = "246aa0"
    hot = "c73136"
    flux = "307286"
    shadow = "282b49"
    frame = "3b3c62"
    lamp = "D79e8ea"
    lathe(
        O,
        [
            (1.632, 0),
            (1.704, 0.073),
            (1.705, 0.413),
            (1.661, 0.502),
            (1.587, 0.576),
            (1.202, 0.576),
        ],
        frame,
        n=32,
    )
    ring((0, 0, 0.531), 1.619, 0.033, EDGE, n=32, k=6)
    ring((0, 0, 0.124), 1.71, 0.025, HIDE, n=32, k=6)
    solid((0, 0, 0.282), (2.484, 2.433, 0.564))
    cyl((0, 0, 0.58), 1.31, 0.089, shadow, n=32)
    for i in range(8):
        with at(rot=(0, 0, T * (i + 0.5) / 8)):
            box((0, 1.691, 0.309), (0.48, 0.071, 0.226), shadow, 0.037)
            for x in [-0.151, -0.051, 0.048, 0.148]:
                box(
                    (x, 1.731, 0.308), (0.034, 0.021, 0.139), lamp, 0.006, (0, 0.201, 0)
                )
            bolt((0, 1.423, 0.58), 0.041, Z, BRIGHT)
    with part("Lock", (0, 0, 0.683)):
        socket("Cargo", (0, 0, DECK))
        lathe(
            O,
            [
                (1.159, 0.606),
                (1.247, 0.692),
                (1.247, 0.782),
                (1.194, 0.811),
                (0.992, 0.811),
                (0.971, 0.835),
                (0.918, 0.863),
            ],
            flux,
            n=36,
        )
        ring((0, 0, 0.743), 1.247, 0.023, lamp, n=36, k=6)
        for i in range(12):
            with at(rot=(0, 0, i * T / 12)):
                flat_panel((0, -1.095, 0.817), 0.174, 0.079, 0.013, 0.024, lamp, Z, n=2)
                box((0, -1.254, 0.746), (0.136, 0.061, 0.091), shadow, 0.011)
        solid((0, 0, 0.745), (1.664, 1.6, 0.236))
    motor("Lock", "y", curve=[(0, 0), (0.218, 0), (0.812, 360), (1, 360)])
    for s, key in zip(sides, ["North", "South"]):
        x = s * 1.878
        c = hot if s < 0 else cold
        with at((x, 0, 0)):
            packer(O, 1.156, 1.486, 0.797, shadow, EDGE)
            solid((0, 0, 1.488), (0.989, 1.046, 2.976))
            lathe(
                O,
                [
                    (0.48, 0.748),
                    (0.59, 0.817),
                    (0.59, 0.951),
                    (0.473, 1.034),
                    (0.473, 2.507),
                    (0.601, 2.586),
                    (0.601, 2.707),
                    (0.492, 2.768),
                ],
                c,
                n=20,
            )
            cyl((0, 0, 1.748), 0.497, 1.513, "M985033", n=24)
            coil12((0, 0, 1.764), 1.383, 0.512, "Me2a048", 9, 0.061, steps=19)
            for z in [0.856, 2.693]:
                ring((0, 0, z), 0.597, 0.029, BRIGHT, n=22, k=6)
            flat_panel((0, 0, 2.808), 0.827, 1.409, 0.312, 0.196, c, Z)
            disk((0, -0.702, 2.812), 0.19, 0.092, BUTTER)
            box((0, -0.761, 2.812), (0.217, 0.034, 0.052), c, 0.007)
            if s < 0:
                box((0, -0.763, 2.812), (0.052, 0.034, 0.217), c, 0.007)
            porch_light((0, 0, 2.967), 0.109, "Xff4337" if s < 0 else lamp)
            for i, x0 in enumerate(row(3, 0.194)):
                lens(
                    (x0, -0.707, 0.458),
                    0.081,
                    [lamp, "Eff9834", "Xff4342"][i],
                    rim0=BEAM,
                )
            with face_plate((0.537 * s, 0, 0.466), (s, 0, 0)):
                ribs(O, 4, 0.088, 0.944, 0.053, EDGE)
            # Twin insulated return lines with moulded strain relief fittings.
            for j in [-1, 1]:
                path = bez(
                    [
                        (0.136 * j, 0.677, 2.784),
                        (0.143 * j, 1.487, 2.751),
                        (-0.186 * s + 0.143 * j, 1.299, 1.861),
                        (-0.264 * s + 0.143 * j, 1.495, 0.568),
                        (-0.661 * s + 0.143 * j, 1.293, 0.391),
                        (-0.937 * s + 0.143 * j, 1.123, 0.417),
                    ],
                    18,
                )
                tube(path, 0.082, HIDE, n=8)
                disk((0.136 * j, 0.744, 2.786), 0.119, 0.158, EDGE)
        with part(key, (s * 1.192, 0, 1.678)):
            cyl((s * 1.338, 0, 1.678), 0.22, 0.632, EDGE, X)
            cyl((s * 1.217, 0, 1.678), 0.255, 0.153, BRIGHT, X)
            flat_panel((s * 1.097, 0, 1.678), 1.366, 0.868, 0.184, 0.132, c, X)
            flat_panel((s * 0.965, 0, 1.678), 1.284, 0.784, 0.086, 0.093, BUTTER, X)
            solid((s * 1.071, 0, 1.678), (0.29, 0.864, 1.314))
            for z in [1.343, 1.679, 2.016]:
                box((s * 0.92, 0, z), (0.026, 0.612, 0.107), lamp, 0.013)
        motor(
            key,
            "x",
            [-0.105, 0.19] if s > 0 else [-0.19, 0.105],
            "slide",
            [(0, 0), (0.19, 0.19 * s), (0.818, 0.19 * s), (1, -0.105 * s)],
        )
    keypad((0, -1.666, 0.367), cold, True)
    bump((0, 1.693, 0.321), 0.613, 0.177, gold, Y, k=4)


def scale():
    edit(
        "Recessed the moving tyre tracks into a calibrated scale pan between two tapered approach plates. Fitted four independent compression stops beneath it."
    )
    edit(
        "Linked the travel to a large cast dial. An raised kilogram legend and ticket printer sit outboard of the mirrors."
    )
    leaf = "J236653"
    sea = "2d796a"
    shade = "21363e"
    stone = "Na69484"
    pearl = "fff0c8"
    for s in sides:
        x = s * 1.738
        box((x, 0, 0.081), (0.449, 6.171, 0.162), stone, 0.043)
        solid((x, 0, 0.204), (0.43, 6.169, 0.408))
        for y in row(3, 2.516):
            cyl((x, y, 0.269), 0.149, 0.252, BEAM)
            cyl((x, y, 0.382), 0.163, 0.091, HONEY)
        for y in [-2.573, 2.573]:
            cyl((s * 1.234, y, 0.032), 0.133, 0.064, BEAM)
            coil12((s * 1.234, y, 0.068), 0.077, 0.101, HONEY, 3, 0.012, steps=8)
        box((x, 0, 0.446), (0.243, 6.042, 0.189), HOT, 0.032)
        for y in row(7, 0.871):
            box((x, y, 0.448), (0.25, 0.454, 0.193), pearl, 0.025)
        with at((0, s * 2.956, 0), (0, 0, 0 if s > 0 else P)):
            with at(rot=(0, 0, P * 0.5)):
                poly(
                    [(0, 0), (1.354, 0), (1.354, 0.017), (0, 0.253)], 0, 2.966, BEAM, F
                )
            # Sloping contact split into plates for the model and a single wedge for the driver.
            for x in [-0.865, 0.865]:
                box(
                    (x, 0.674, 0.128),
                    (0.791, 1.357, 0.017),
                    EDGE,
                    0.006,
                    (-0.173, 0, 0),
                )
                for y in row(5, 0.235):
                    box(
                        (x, 0.67 + y, 0.141 - y * 0.174),
                        (0.71, 0.07, 0.011),
                        HIDE,
                        0.005,
                        (-0.173, 0, 0),
                    )
            for x in [-1.406, 1.406]:
                box(
                    (x, 0.674, 0.137),
                    (0.067, 1.344, 0.013),
                    gold,
                    0.006,
                    (-0.173, 0, 0),
                )
            solid((0, 0.672, 0.106), (2.923, 1.359, 0.208))
            dock()["boxes"][-1]["angle"] = -9.885 * s
    with part("Pan", (0, 0, 0.18)):
        socket("Vehicle", (0, 0, 0.253))
        socket("VehicleSeat", (0, 0, 0.253))
        box((0, 0, 0.165), (2.958, 5.844, 0.114), EDGE, 0.021)
        solid((0, 0, 0.181), (2.958, 5.844, 0.144))
        for s in sides:
            x = s * 0.863
            box((x, 0, 0.233), (0.834, 5.784, 0.038), BEAM, 0.011)
            for y in row(15, 0.377):
                box((x, y, 0.251), (0.748, 0.084, 0.004), HIDE, 0)
            for y in [-2.49, 2.49]:
                box((s * 1.368, y, 0.233), (0.075, 0.636, 0.023), gold, 0.006)
        for y in row(6, 0.97):
            flat_panel((0, y, 0.223), 0.514, 0.851, 0.018, 0.067, BEAM, Z)
            for x in [-0.192, 0.192]:
                bolt((x, y, 0.235), 0.026, Z, BRIGHT)
    motor("Pan", "y", [-0.052, 0], "slide")
    # Rest pointer sits at the white zero sector. The last three ticks indicate overload.
    p = (-2.318, 0.504, 2.149)
    packer((-2.38, 0.798, 0), 1.489, 1.204, 0.238, ROCK, stone)
    shank((-2.318, 0.729, 0.219), 0.147, 1.83, leaf, HONEY)
    solid((-2.319, 0.712, 1.408), (0.334, 0.371, 2.664))
    bezel(p, 0.683, F, leaf, pearl, count=19, hand=False)
    with part("Needle", p):
        needle(p, 0.683, -2.152)
    motor("Needle", "z", [-198, 91], curve=-198)
    with at(p):
        text_tag((0, 0.036, -0.196), "KG", 0.091, shade)
        with face_plate((0, 0.318, 0), Y):
            disk(O, 0.593, 0.088, sea, n=24)
            ring((0, -0.049, 0), 0.507, 0.021, HONEY, Y, n=22, k=6)
            text_tag((0, -0.056, 0), "WEIGH", 0.164, pearl, 0.824)
    keypad((-2.318, 0.512, 1.284), leaf, True)
    for s in sides:
        x = s * 1.736
        box((x, -2.721, 0.732), (0.149, 0.138, 0.483), shade, 0.023)
        lamp_box((x, -2.721, 0.959), 0.109, "Eff8824")
        with face_plate((x, -2.879, 0.521), F):
            flat_panel(O, 0.31, 0.303, 0.053, 0.051, shade)
            lens((0, -0.037, 0), 0.105, "A57efa0")
        lens((x, 3.032, 0.451), 0.085, "Xff6241", Y)


STATIONS = [loft, shuttle, quay, straddle, alpine, field_lock, scale]
