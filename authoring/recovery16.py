"""Road rescue, services and the final handoff at the Rosehill reception."""

from dock16 import *
from kits.street import mini_truck, heart
from kits.workshop import spanner, casters
from jubilee import ribbons, posy
from icing import sugar, parfait, fondant, coralbud, piped_rose
from coachwork import tin_wheel


def tow():
    edit(
        "Led a real helical winding off the lower drum, through four fairlead rollers to a hollow hook. The slip line telescopes to the pickup hitch at full scale."
    )
    edit(
        "Built a brake disc with a caliper, cooling fins, bolted rock plate and paired flashing guard lamps on the canyon side."
    )
    ochre = "db6421"
    safe = "d43526"
    shadow = "144956"
    turquoise = "197778"
    rope = "Fefb878"
    packer((0, 0.041, 0), 3.912, 2.286, 0.396, "N978474", GROUT)
    box((0, 0, 0.431), (3.533, 1.968, 0.147), shadow, 0.051)
    solid((0, 0.022, 0.23), (3.733, 2.188, 0.46))
    for s in sides:
        x = 0.958 * s
        with at((x, 0, 0), rot=(0, 0, P / 2)):
            poly(
                [
                    (-0.716, 0.488),
                    (0.716, 0.488),
                    (0.429, 1.356),
                    (0.332, 1.524),
                    (0.162, 1.613),
                    (-0.162, 1.613),
                    (-0.332, 1.524),
                    (-0.429, 1.356),
                ],
                0,
                0.216,
                ochre,
                F,
            )
            for t in sides:
                beam((0.756 * t, 0, 0.531), (0.297 * t, 0, 1.486), 0.083, BRIGHT, 0.011)
                bolt((0.684 * t, 0, 0.607), 0.074, Z, HONEY)
            bearing12((0, 0, 1.241), 0.287, 0.294, BEAM, Y, 0.541, n=18)
        solid((x, 0, 1.009), (0.263, 1.067, 1.143))
        for t in sides:
            box((1.592 * s, t * 0.823, 0.512), (0.311, 0.286, 0.071), BEAM, 0.014)
            bolt((1.592 * s, t * 0.824, 0.562), 0.092, Z, BRIGHT)
            ring((s * 1.384, 0.979 * t, 0.424), 0.101, 0.033, BRIGHT, X, n=14, k=6)
        # Quad fairlead leaves room to pivot the line from spool to tow ball.
        box((s * 0.883, -1.006, 0.752), (0.244, 0.343, 0.673), ochre, 0.051)
        cyl((s * 0.747, -1.153, 0.772), 0.108, 0.654, BEAM, n=14)
        cyl((s * 0.747, -1.153, 0.772), 0.127, 0.421, BRIGHT, n=14)
        shank((1.574 * s, 0.715, 0.481), 0.078, 1.726, BEAM, HONEY)
        flat_panel((s * 1.576, 0.739, 1.989), 0.317, 0.436, 0.187, 0.047, ochre)
        lens((s * 1.576, 0.62, 1.989), 0.128, GLOW, rim0=BEAM)
        porch_light((s * 1.576, 0.739, 2.207), 0.112, "Eff781d", True)
    for z in [0.486, 1.006]:
        cyl((0, -1.034, z), 0.091, 1.709, BRIGHT, X, n=14)
        for s in sides:
            bolt((s * 0.902, -1.034, z), 0.068, (s, 0, 0), BEAM)
    with part("Drum", (0, 0, 1.241)):
        cyl((0, 0, 1.241), 0.463, 1.644, EDGE, X, n=22)
        cyl((0, 0, 1.241), 0.155, 2.551, BEAM, X, n=14)
        for t in sides:
            cyl((t * 0.729, 0, 1.241), 0.648, 0.109, safe, X, 0.019, n=28)
            ring((t * 0.787, 0, 1.241), 0.61, 0.021, HONEY, X, n=28, k=6)
            for u, v in circle(8):
                bolt(
                    (t * 0.781, 0.543 * u, 1.241 + 0.543 * v), 0.035, (t, 0, 0), BRIGHT
                )
        coil12((0, 0, 1.241), 1.242, 0.495, rope, n=12, gauge=0.052, axis=X, steps=24)
        cyl((-1.168, 0, 1.241), 0.45, 0.089, EDGE, X, n=22)
        for u, v in circle(8):
            bolt((-1.215, 0.343 * u, 1.241 + 0.343 * v), 0.053, (-1, 0, 0), HONEY)
    motor("Drum", "x", curve=degrees(2.65 / 0.495))
    box((-1.184, -0.358, 1.219), (0.244, 0.218, 0.388), safe, 0.032)
    # Pump shaft and weather-sealed power unit sit clear of the rotating cheek.
    cyl((1.416, 0, 1.241), 0.338, 0.593, turquoise, X, b=0.087, n=22)
    for x in row(6, 0.071):
        cyl((1.401 + x, 0, 1.241), 0.387, 0.033, turquoise, X, n=20)
    with face_plate((1.704, 0, 1.243), X):
        disk(O, 0.237, 0.074, shadow)
        ribs((0, -0.042, 0), 5, 0.058, 0.294, 0.032, EDGE)
    box((1.403, 0, 0.719), (0.491, 0.597, 0.484), BEAM, 0.031)
    box((-1.367, -0.431, 0.771), (0.322, 0.352, 0.601), BEAM, 0.033)
    keypad((-1.373, -0.594, 0.996), ochre, True)
    bump((0, -1.147, 0.248), 1.729, 0.196, gold, k=8)
    plain_print("RECOVERY", shadow, BUTTER, ochre)
    print_tag((0, 1.196, 0.252), 1.328, 0.249, ochre, 0.051, Y)
    fixed = (0, -1.206, 0.679)
    cable = (0, -1.766, 0.463)
    tube(
        [(0, 0.016, 0.743), (0, -0.468, 0.731), (0, -0.973, 0.722), fixed],
        0.046,
        rope,
        n=9,
    )
    with part("WinchLine", fixed):
        stick(fixed, cable, 0.045, rope, n=9)
    with part("Hook", (0, -1.752, 0.47)):
        socket("Cable", cable)
        stick((0, -1.687, 0.49), (0, -1.84, 0.43), 0.087, EDGE, 0.073, n=12)
        for y in [-1.741, -1.783]:
            cyl((0, y, 0.461), 0.091, 0.019, HONEY, (0, -1, -0.366), n=12)
        # Turned eye lies around the tow ball. Separate the handle from the spring gate.
        p = (0, -1.942, 0.392)
        socket("HitchEye", p)
        arc(p, 0.089, 0.024, HONEY, -0.651, 4.379, Z, n=18, k=7)
        tube(
            [(-0.029, -2.024, 0.392), (0.019, -2.029, 0.39), (0.074, -1.996, 0.392)],
            0.015,
            BRIGHT,
            n=6,
        )
        stick((0, -1.855, 0.392), (0, -1.81, 0.443), 0.051, HONEY, 0.068, n=10)
    motor("Hook", "x", [-16, 24], curve=[(0, 0), (0.22, -13), (0.771, 13), (1, 0)])
    dock()["recovery"] = 2.65


def rollback():
    edit(
        "Opened a clear two-track run to a folded ramp with a fixed toe. Retained Vehicle and added a VehicleSeat alias on the moving deck."
    )
    edit(
        "Seated the paired lift rams on a recessed frame. Coupled the front capstan to the bed, with punched guards, round lash points and striped guides."
    )
    navy = "1b4056"
    coast = "2b6282"
    flash = "ed8128"
    reflect = "fff2be"
    for s, key in zip(sides, ["NearRam", "FarRam"]):
        x = 1.258 * s
        box((x, 0, 0.143), (0.536, 5.614, 0.286), EDGE, 0.047)
        box((x, 0, 0.326), (0.394, 5.474, 0.094), BEAM, 0.019)
        solid((x, 0, 0.177), (0.476, 5.536, 0.354))
        for y in row(7, 0.833):
            bolt((x * 1.157, y, 0.297), 0.049, Z, BRIGHT)
        # Mobile upper shaft and a fixed lower cup share one actuator.
        p = (s * 0.93, -1.518, 0.166)
        wire(p, (s * 0.93, -1.518, 0.463), key, 0.087, BRIGHT)
        box((s * 0.931, -1.518, 0.111), (0.385, 0.572, 0.222), BEAM, 0.023)
        cyl((s * 0.93, -1.518, 0.271), 0.131, 0.263, flash, n=16)
        ring((s * 0.93, -1.518, 0.376), 0.124, 0.021, BEAM, n=16, k=6)
        for t in sides:
            box((x, 2.419 * t, 0.178), (0.654, 0.554, 0.355), navy, 0.037)
            guide((s * 1.586, 2.419 * t, 0.191), (s, 0, 0), 0.111, HONEY, 0.057)
        for y in row(4, 1.401):
            if s == -1:
                box((0, y, 0.118), (2.504, 0.193, 0.224), navy, 0.037)
    # Full-size ramp, the outer end pivots instead of cutting into the ground.
    with part("Tilt", (0, 4.212, 0.019)):
        socket("Vehicle", (0, 0, 0.63))
        socket("VehicleSeat", (0, 0, 0.63))
        box((0, 0, 0.512), (3.027, 5.818, 0.198), navy, 0.039)
        solid((0, 0, 0.521), (3.016, 5.805, 0.218))
        with at((0, 2.901, 0.413), (0, 0, P / 2)):
            poly(
                [(-0.033, 0), (1.311, -0.394), (1.311, -0.322), (-0.033, 0.214)],
                0,
                3.011,
                navy,
                F,
            )
        solid((0, 3.548, 0.267), (2.988, 1.444, 0.159))
        dock()["boxes"][-1]["angle"] = -21.72
        for s, key in zip(sides, ["NearRam", "FarRam"]):
            socket(key, (s * 0.93, -1.518, 0.463))
            x = 0.873 * s
            box((x, 0, 0.612), (0.781, 5.712, 0.031), EDGE, 0.01)
            for y in row(17, 0.324):
                box((x, y, 0.627), (0.718, 0.107, 0.006), HIDE, 0.003)
                box((x, y + 0.102, 0.626), (0.68, 0.034, 0.007), BEAM, 0.001)
            box((x, 3.521, 0.369), (0.775, 1.378, 0.027), EDGE, 0.006, (-0.381, 0, 0))
            for y in row(5, 0.237):
                box(
                    (x, 3.523 + y, 0.378 - 0.399 * y),
                    (0.714, 0.095, 0.017),
                    HIDE,
                    0.005,
                    (-0.381, 0, 0),
                )
            box((1.462 * s, 0, 0.656), (0.193, 5.789, 0.205), flash, 0.027)
            solid((1.462 * s, 0, 0.656), (0.191, 5.781, 0.196))
            for j, y in enumerate(row(8, 0.701)):
                box((1.462 * s, y, 0.661), (0.197, 0.271, 0.211), reflect, 0.018)
                if j % 2 == 1:
                    ring((1.566 * s, y, 0.682), 0.091, 0.024, BRIGHT, X, n=12, k=6)
            box((1.29 * s, -2.759, 1.113), (0.217, 0.247, 1.113), flash, 0.031)
            porch_light((1.29 * s, -2.762, 1.679), 0.122, "Eff8023")
            lens((1.285 * s, -2.882, 1.047), 0.082, "Xff4229")
            beam((1.305 * s, -2.738, 1.439), (1.453 * s, -2.117, 0.698), 0.113, coast)
        # Slotted headboard gives the driver sight of the cargo.
        for z in [0.718, 1.616]:
            box((0, -2.765, z), (2.865, 0.158, 0.166), flash, 0.031)
        for x in row(10, 0.234):
            box((x, -2.756, 1.147), (0.109, 0.084, 0.943), coast, 0.018)
        bump((0, -2.837, 1.297), 2.413, 0.254, gold, k=12)
        solid((0, -2.754, 1.156), (2.837, 0.169, 1.078))
        for s in sides:
            box((s * 0.526, -2.587, 0.847), (0.138, 0.342, 0.476), flash, 0.043)
        with part("Capstan", (0, -2.641, 0.918)):
            cyl((0, -2.641, 0.918), 0.128, 1.154, BEAM, X)
            for s in sides:
                cyl((s * 0.402, -2.641, 0.918), 0.204, 0.06, BRIGHT, X)
            coil12(
                (0, -2.641, 0.918),
                0.669,
                0.149,
                "Fefb879",
                n=10,
                gauge=0.032,
                axis=X,
                steps=16,
            )
    motor("Tilt", "x", [-5.9, 0])
    motor("Capstan", "x", [0, 663])


def wash():
    edit(
        "Shaped the RAIN wash as a pair of enamel portals. Added an elevated manifold, forecourt lights, a soap reservoir and a metering pump."
    )
    edit(
        "The rinse carriage runs on two rails, carrying nineteen individually aimed spray points. Every jet has a socket for the Godot water effect."
    )
    navy = "164a62"
    bay = "1c8290"
    aqua = "46babe"
    soap = "88dbe6"
    pearl = "Jfbf6df"
    art = Print(navy, 480, 112)
    art.text(pearl, "RAIN", 50, 48, 52, 57, 1.911, 0.121)
    for x in [12, 88]:
        art.disk(soap, x, 36, 5, 18)
        art.fill(soap, [(x - 4.49, 44), (x, 86), (x + 4.49, 44)])
        art.disk(pearl, x - 1.94, 38, 0.867, 4.57)
    for t in sides:
        y = 2.813 * t
        with face_plate((0, y, 0), (0, t, 0)):
            flat_panel((0, 0, 3.802), 4.612, 0.711, 0.484, 0.296, bay)
            flat_panel((0, -0.041, 3.86), 4.668, 0.617, 0.486, 0.247, aqua)
            print_tag((0, -0.301, 3.819), 2.164, 0.524, pearl, 0.074, F, 0.126)
            for s in sides:
                lens((1.982 * s, -0.271, 3.807), 0.133, GLOW, rim0=navy)
                for j, r in enumerate([0.121, 0.168, 0.067]):
                    x = s * (1.224 + 0.228 * j)
                    z = 3.853 + 0.112 * sin(j * 3.811)
                    ring((x, -0.282, z), r, 0.024, pearl, Y, n=14, k=6)
                    disk((x - 0.014, -0.293, z + r * 0.427), r * 0.201, 0.017, sugar)
        solid((0, y, 3.828), (4.308, 0.447, 0.564))
        for s in sides:
            x = 1.955 * s
            press(
                (x, y, 0),
                [
                    (0.28, 0.511, 0.592, 0.091),
                    (0.922, 0.496, 0.577, 0.073),
                    (1.104, 0.393, 0.49, 0.079),
                    (3.424, 0.393, 0.49, 0.079),
                    (3.658, 0.454, 0.54, 0.133),
                ],
                bay,
            )
            box((x, y, 0.661), (0.548, 0.628, 0.79), navy, 0.045)
            for z in [1.086, 3.312]:
                box((x, y, z), (0.443, 0.556, 0.106), pearl, 0.047)
            with face_plate((x, y + t * 0.253, 2.246), (0, t, 0)):
                flat_panel(O, 0.236, 1.863, 0.04, 0.081, navy)
                for j, z in enumerate(row(7, 0.231)):
                    flat_panel(
                        (0, -0.026, z),
                        0.139,
                        0.117,
                        0.022,
                        0.045,
                        ["A6af0c5", "D74c6ff", GLOW][j % 3],
                    )
        x = 1.957 * t
        solid((x, 0, 1.808), (0.527, 6.049, 3.616))
        box((x, 0, 0.151), (0.627, 6.284, 0.302), navy, 0.058)
        for y in row(11, 0.531):
            box((x, y, 0.291), (0.57, 0.178, 0.053), aqua, 0.009)
        box((x, 0, 3.601), (0.426, 6.016, 0.356), bay, 0.054)
        box((x, 0, 3.793), (0.446, 5.793, 0.093), pearl, 0.024)
        cyl((1.593 * t, 0, 3.453), 0.073, 5.471, BRIGHT, Y, n=14)
        for y in [-2.574, 2.574]:
            box((1.741 * t, y, 3.489), (0.457, 0.142, 0.19), navy, 0.019)
    jets = []

    def nozzle(p, d):
        # The nozzle axis is a metadata vector in its socket's rest frame.
        with at(p, axes(d)):
            lathe(
                O,
                [
                    (0.072, 0),
                    (0.081, 0.037),
                    (0.081, 0.064),
                    (0.047, 0.098),
                    (0.043, 0.129),
                    (0.053, 0.152),
                ],
                HONEY,
                n=10,
            )
            cyl((0, 0, 0.161), 0.056, 0.044, navy, n=10)
            cyl((0, 0, 0.181), 0.029, 0.018, soap, n=9)
            key = f"Jet{len(jets):02}"
            socket(key, (0, 0, 0.187))
            jets.append(dict(slot=key, axis=[d[0], d[2], -d[1]]))

    with part("Rinse", (0, 0, 3.457)):
        for s in sides:
            x = s * 1.593
            bearing12((x, 0, 3.452), 0.143, 0.414, navy, Y, 0.566, n=16)
            box((x, 0, 3.279), (0.248, 0.343, 0.279), bay, 0.042)
            cyl((x, 0, 1.849), 0.079, 2.781, BRIGHT, Z)
            for z in [0.442, 3.173]:
                cyl((x, 0, z), 0.108, 0.193, bay, Z)
            for z in row(6, 0.436):
                nozzle((x - s * 0.054, 0, 1.741 + z), (-s, 0, -0.124))
        cyl((0, 0, 3.193), 0.099, 3.141, BRIGHT, X)
        for x in row(7, 0.434):
            nozzle((x, 0, 3.125), (-x * 0.096, 0, -1))
    dock()["jets"] = jets
    motor(
        "Rinse",
        "z",
        [-2.23, 2.23],
        "slide",
        [(0, 0), (0.25, 2.23), (0.75, -2.23), (1, 0)],
    )
    x = 2.692
    lathe(
        (x, 0.36, 0),
        [
            (0.412, 0),
            (0.473, 0.09),
            (0.481, 0.183),
            (0.481, 1.768),
            (0.411, 1.919),
            (0.197, 1.997),
        ],
        soap,
        n=24,
    )
    cyl((x, 0.36, 2.036), 0.221, 0.174, navy, n=14)
    for z in [0.229, 1.727]:
        ring((x, 0.36, z), 0.488, 0.041, bay, n=20, k=6)
    solid((x, 0.36, 1.009), (0.831, 0.824, 2.018))
    curl(
        [
            (x, 0.36, 2.101),
            (x, 0.361, 3.486),
            (2.478, 0.36, 3.44),
            (1.956, 0.36, 3.569),
        ],
        0.063,
        bay,
    )
    bezel((x, -0.148, 1.216), 0.21, F, navy)
    box((x, -0.137, 0.649), (0.191, 0.061, 0.472), bay, 0.043)
    box((x, -0.177, 0.603), (0.119, 0.027, 0.306), pearl, 0.031)
    keypad((-1.981, -3.151, 1.449), TOMATO, True)
    box((-1.981, -3.087, 1.313), (0.271, 0.232, 0.526), navy, 0.031)


def tyre_cart():
    edit(
        "Matched the spare to Bluebell's 381 mm six-stud wheel and mounted the spindle in a balancer with a separate turn handle."
    )
    edit(
        "Cut a sliding tool tray above three closed drawers. A calibrated air hose, indexed socket set and hung spanners fill the portable tyre bay."
    )
    red = "c6342b"
    ridge = "8e2d2c"
    boardcol = "295a63"
    noir = "263243"
    casters(2.274, 1.026, 0.139, 0.139)
    flat_panel((0, 0, 0.322), 2.796, 1.362, 0.202, 0.097, red, Z)
    solid((0, 0, 0.283), (2.769, 1.307, 0.296))
    x = -0.576
    press(
        (x, 0, 0),
        [
            (0.411, 1.466, 1.176, 0.11),
            (0.49, 1.486, 1.211, 0.114),
            (1.124, 1.486, 1.211, 0.114),
            (1.206, 1.424, 1.145, 0.084),
        ],
        ridge,
    )
    solid((x, 0, 0.801), (1.469, 1.183, 0.865))
    flat_panel((x, 0, 1.209), 1.584, 1.316, 0.127, 0.067, ASH, Z)
    for j in range(4):
        z = 0.542 + j * 0.161
        if j == 3:
            with part("Tray", (x, -0.536, z)):
                tray = (x, -0.617, z)
                box(tray, (1.273, 0.064, 0.147), red, 0.01)
                flat_panel((x, -0.062, z - 0.057), 1.216, 1.071, 0.036, 0.032, noir, Z)
                for s in sides:
                    box((x + 0.599 * s, -0.071, z), (0.038, 1.054, 0.134), EDGE, 0.009)
                for k, u in enumerate(row(4, 0.261)):
                    with at((x + u, -0.443, z), (P * 0.5, 0, 0.137)):
                        spanner(0.035 + 0.005 * k, BRIGHT, k % 2 == 0)
                box((x, -0.669, z + 0.026), (0.896, 0.073, 0.031), BRIGHT, 0.011)
            motor(
                "Tray",
                "z",
                [0, 0.482],
                "slide",
                [(0, 0), (0.331, 0.482), (0.738, 0.482), (1, 0)],
            )
        else:
            box((x, -0.617, z), (1.273, 0.064, 0.147), red, 0.01)
            box((x, -0.669, z + 0.026), (0.896, 0.073, 0.031), BRIGHT, 0.01)
            flat_panel((x - 0.528, -0.656, z), 0.127, 0.064, 0.012, 0.014, BUTTER)
    flat_panel((x, 0.542, 1.772), 1.483, 1.157, 0.139, 0.062, boardcol)
    flat_panel((x, 0.544, 2.377), 1.567, 0.147, 0.331, 0.046, red)
    box((x, 0.377, 2.333), (1.267, 0.046, 0.043), GLOW, 0.007)
    # Hinged spanners and air dial live on a real steel backboard.
    for i in range(3):
        x0 = -1.081 + 0.178 * i
        with at((x0, 0.415, 1.907)):
            spanner(0.053 + 0.008 * i, BRIGHT, i == 2)
        disk((x0, 0.438, 2.087 + 0.027 * i), 0.033, 0.144, HONEY)
    p = (-0.224, 0.417, 1.93)
    bezel(p, 0.276, F, noir, hand=False)
    with part("Pressure", p):
        needle(p, 0.276, -1.176)
    motor("Pressure", "z", [-161, 0], curve=[(0, 0), (0.549, -161), (1, -137)])
    flat_panel((-0.804, -0.211, 1.33), 0.873, 0.328, 0.147, 0.032, noir, Z)
    for i, x0 in enumerate(row(6, 0.133)):
        with at((-0.804 + x0, -0.222, 1.396)):
            r = 0.041 + i * 0.003
            bearing12((0, 0, 0.057), r, 0.139, BRIGHT, Z, 0.481, 10)
            cyl((0, 0, 0.038), 0.563 * r, 0.073, noir, n=8)
    cyl((-0.099, -0.178, 1.378), 0.152, 0.209, BUTTER)
    cyl((-0.099, -0.178, 1.489), 0.158, 0.049, red)
    # Same sculpted V4 wheel and true centreline as Bluebell.
    p = (0.774, 0, 0.922)
    with part("Spindle", p):
        with at(p, (0, 0, -P / 2)):
            tin_wheel()
        socket("Spare", p)
        disk((0.774, -0.294, 0.922), 0.052, 0.336, BRIGHT)
        beam((0.774, -0.461, 0.922), (1.008, -0.461, 1.061), 0.064, HONEY, 0.01)
        disk((1.008, -0.529, 1.061), 0.057, 0.196, noir)
    motor("Spindle", "z", curve=720)
    box((0.774, 0.389, 0.949), (0.209, 0.248, 1.103), BEAM, 0.034)
    disk((0.774, 0.271, 0.922), 0.151, 0.212, red)
    disk((0.774, 0.143, 0.922), 0.069, 0.146, EDGE)
    for s in sides:
        beam(
            (0.774 + s * 0.399, 0.361, 0.421), (0.774, 0.357, 0.813), 0.093, EDGE, 0.015
        )
    for t in sides:
        box((-1.418, t * 0.413, 1.099), (0.238, 0.096, 0.091), EDGE, 0.016)
    cyl((-1.512, 0, 1.099), 0.047, 0.885, HIDE, Y)
    coil12((-1.422, 0, 0.752), 0.24, 0.289, noir, n=4, gauge=0.029, axis=X, steps=19)
    tube(
        bez(
            [
                (-1.498, 0, 0.461),
                (-1.561, -0.749, 0.389),
                (-1.416, -0.789, 0.877),
                (-1.229, -0.698, 1.147),
            ],
            13,
        ),
        0.024,
        noir,
        n=7,
    )
    with face_plate((-0.577, 0.643, 1.783), Y):
        plain_print("TYRES", boardcol, BUTTER, red)
        print_tag(O, 1.276, 0.476, red, 0.074)
        ribs((0, 0, -0.971), 4, 0.091, 0.942, 0.071, TOMATO)


def fuel():
    edit(
        "Curved a rolled-edge canopy over the pump island. Painted a two-sided globe, a double flash sign and the three-oil shelf under the forecourt lights."
    )
    edit(
        "Rolled a porcelain pump with a rotating meter hand, moulded trigger and return hose. Nozzle now follows the hose reel."
    )
    vermilion = "Jd6362b"
    bay = "1b5764"
    cream = "Jffe7bb"
    licorice = "233244"

    def flash(p, r, col):
        with at(p, scale=r):
            poly(
                [
                    (-0.518, -0.942),
                    (0.011, -0.105),
                    (-0.491, -0.105),
                    (0.026, 0.924),
                    (0.61, 0.924),
                    (0.197, 0.208),
                    (0.629, 0.208),
                ],
                0,
                0.103,
                col,
                F,
            )

    # Two bullnose ends and a raised back at the service apron.
    press(
        O,
        [
            (0, 2.627, 4.09, 1.047),
            (0.156, 2.725, 4.199, 1.118),
            (0.224, 2.721, 4.19, 1.116),
            (0.261, 2.613, 4.095, 1.038),
        ],
        CURB,
        n=7,
    )
    gasket((0, 0, 0.139), 2.719, 4.193, 1.116, 0.027, vermilion, Z, n=7)
    for y in [-1.624, 1.624]:
        x = 0.683
        shank((x, y, 0.26), 0.123, 0.874, vermilion, BRIGHT)
        cyl((x, y, 0.911), 0.121, 0.14, cream, n=14)
        ell((x, y, 1.124), (0.107, 0.107, 0.087), vermilion, n=12, m=5)
    solid((0, 0, 0.122), (2.486, 3.564, 0.244))
    p = (0.386, -0.481, 0)
    with at(p):
        press(
            O,
            [
                (0.26, 1.119, 0.921, 0.176),
                (0.335, 1.147, 0.946, 0.188),
                (0.416, 1.132, 0.937, 0.181),
                (0.478, 0.944, 0.721, 0.144),
            ],
            bay,
            n=6,
        )
        press(
            O,
            [
                (0.413, 1.031, 0.809, 0.17),
                (0.508, 0.973, 0.746, 0.149),
                (1.19, 0.899, 0.684, 0.139),
                (1.312, 1.063, 0.798, 0.153),
            ],
            vermilion,
            n=6,
        )
        solid((0, 0, 1.146), (0.944, 0.731, 1.781))
        press(
            O,
            [
                (1.288, 1.046, 0.802, 0.176),
                (1.399, 1.077, 0.804, 0.182),
                (1.977, 1.066, 0.793, 0.184),
                (2.117, 0.971, 0.731, 0.202),
                (2.188, 0.796, 0.541, 0.203),
            ],
            cream,
            n=6,
        )
        for z, w, d in [
            (0.534, 0.973, 0.746),
            (1.312, 1.043, 0.787),
            (1.392, 1.072, 0.802),
            (2.116, 0.966, 0.726),
        ]:
            gasket((0, 0, z), w, d, 0.169, 0.021, BRIGHT, Z)
        head = (0, -0.437, 1.776)
        bezel(head, 0.318, F, bay, cream, hand=False)
        with part("Meter", head):
            needle(head, 0.318, -1.841)
        motor(
            "Meter", "z", [-198, 0], curve=[(0, 0), (0.163, 0), (0.83, -198), (1, -198)]
        )
        for t in sides:
            with face_plate((0, t * 0.354, 0.834), (0, t, 0)):
                ribs((0, 0, -0.053), 4, 0.066, 0.504, 0.038, cream)
                flat_panel((0, -0.031, 0.224), 0.578, 0.134, 0.053, 0.017, bay)
                box((0, -0.058, 0.232), (0.359, 0.022, 0.03), licorice, 0.005)
            with face_plate((0, 0.403 * t, 1.727), (0, t, 0)):
                if t == 1:
                    flat_panel(O, 0.714, 0.409, 0.048, 0.073, bay)
                    text_tag((0, -0.036, 0), "94", 0.224, cream)
        cyl((0, 0, 2.244), 0.107, 0.257, bay)
        disk((0, 0, 2.511), 0.359, 0.197, vermilion, n=24)
        for s in sides:
            with face_plate((0, s * 0.117, 2.511), (0, s, 0)):
                disk(O, 0.309, 0.093, GLOW, n=24)
                ring((0, -0.035, 0), 0.306, 0.021, HONEY, Y, n=24, k=6)
                flash((0, -0.062, 0), 0.238, vermilion)
    p = (0.899, -0.459, 1.758)
    cyl(p, 0.217, 0.238, bay, X, n=18)
    with part("Hose", p):
        socket("Nozzle", (0.947, -0.84, 1.193))
        guide((1.028, -0.459, 1.749), X, 0.173, BRIGHT, 0.079)
        path = bez(
            [
                (1.049, -0.459, 1.758),
                (1.479, -0.461, 1.819),
                (1.503, -0.592, 0.41),
                (1.296, -0.797, 0.409),
            ],
            14,
        )
        path += bez(
            [(1.072, -1.018, 0.405), (0.954, -0.916, 0.637), (1.033, -0.893, 0.967)], 11
        )
        tube(path, 0.046, HIDE, n=9)
        cyl((1.033, -0.893, 0.918), 0.059, 0.111, BRIGHT)
        with at((0.972, -0.863, 1.125), (0, -0.371, 0)):
            box(O, (0.109, 0.149, 0.391), bay, 0.041, k=2)
            tube(
                [
                    (0.001, -0.042, -0.12),
                    (0.088, -0.125, -0.081),
                    (0.103, -0.124, 0.072),
                    (0.01, -0.041, 0.116),
                ],
                0.02,
                BRIGHT,
                n=7,
            )
            box(
                (0.039, -0.088, 0.021),
                (0.024, 0.036, 0.139),
                TOMATO,
                0.006,
                (0, 0.168, 0),
            )
        stick((0.91, -0.83, 1.29), (0.821, -0.741, 1.421), 0.034, BRIGHT, n=10)
    motor("Hose", "x", [-8, 12], curve=[(0, 0), (0.179, -8), (0.819, 12), (1, 0)])
    mast = (-0.743, 0.376, 0.261)
    shank(mast, 0.191, 3.209, bay, BRIGHT)
    solid((-0.743, 0.376, 1.858), (0.37, 0.361, 3.194))
    for s in sides:
        beam((-0.743, 0.376, 2.996), (0.974, 1.34 * s, 3.416), 0.107, bay)
        beam((-0.743, 0.376, 2.996), (-1.531, 1.34 * s, 3.416), 0.107, bay)
        box((0.211, 1.633 * s, 3.337), (2.662, 0.191, 0.089), GLOW, 0.041)
    # A polished flash wraps the rounded canopy, spanning the island without intruding into the vehicle box.
    press(
        (0.059, 0, 0),
        [
            (3.363, 3.458, 4.076, 0.616),
            (3.42, 3.781, 4.279, 0.644),
            (3.693, 3.788, 4.302, 0.627),
            (3.756, 3.452, 4.047, 0.608),
        ],
        vermilion,
        n=7,
    )
    flat_panel((0.058, 0, 3.738), 3.521, 4.073, 0.147, 0.572, cream, Z, n=7)
    gasket((0.059, 0, 3.509), 3.793, 4.298, 0.64, 0.031, cream, Z, n=7)
    solid((0.059, 0, 3.599), (3.671, 4.117, 0.354))
    art = Print(bay, 440, 101)
    art.text(cream, "BOLT", 50, 50, 54, 64, 1.783, 0.166)
    for x in [11, 89]:
        art.fill(
            "ffc93e",
            [
                (x - 4, 12),
                (x - 1, 44),
                (x - 5, 44),
                (x, 87),
                (x + 6, 87),
                (x + 1, 57),
                (x + 5, 57),
            ],
        )
    for s in sides:
        print_tag(
            (0.059, s * 2.153, 3.642), 2.013, 0.442, cream, 0.088, (0, s, 0), 0.164
        )
        print_tag(
            (0.059 + s * 1.889, 0, 3.642), 2.119, 0.463, cream, 0.073, (s, 0, 0), 0.174
        )
    for z in [0.332, 0.934]:
        box((-0.316, 1.321, z), (1.29, 0.578, 0.099), bay, 0.031)
    for s in sides:
        box((-0.316 + s * 0.588, 1.321, 0.651), (0.108, 0.552, 0.581), vermilion, 0.013)
    for i, x in enumerate(row(4, 0.258)):
        bottle(
            (x - 0.316, 1.373, 0.379),
            0.108,
            0.426,
            [gold, sky, green, vermilion][i],
            BRIGHT,
        )
    solid((-0.316, 1.321, 0.588), (1.247, 0.549, 0.776))


def dispatch():
    edit(
        "Built a roadside tow kiosk with rolled eaves, a fluted skirt, clock, service log and an illuminated two-sided radio sign."
    )
    edit(
        "Cut a dedicated receiver cradle. The handset now pulls clear of the keypad with its cord and a rotating beacon answers the call."
    )
    phone = "17767c"
    red = "c23f30"
    wall = "ffe7b9"
    noir = "1a3642"
    cornice = "8b3025"
    packer(O, 3.37, 3.108, 0.298, ROCK, GROUT)
    solid((0, 0, 0.149), (3.242, 2.976, 0.298))
    press(
        (0, 0.189, 0),
        [
            (0.281, 2.563, 2.291, 0.187),
            (0.422, 2.511, 2.227, 0.176),
            (1.491, 2.511, 2.227, 0.176),
            (1.676, 2.713, 2.439, 0.194),
        ],
        red,
        n=5,
    )
    solid((0, 0.183, 1.691), (2.502, 2.211, 2.786))
    for s in sides:
        for t in sides:
            x = 1.187 * s
            y = 0.184 + 1.032 * t
            box((x, y, 2.328), (0.162, 0.153, 1.481), wall, 0.037)
        with face_plate((1.246 * s, 0.186, 0), (s, 0, 0)):
            glazing((0, 0, 2.319), 2.014, 1.259, wall, 0.089, "215465", 0.071, bar=True)
            for j, x in enumerate(row(9, 0.218)):
                box((x, -0.011, 0.992), (0.137, 0.036, 0.918), cornice, 0.011)
            flat_panel((0, -0.077, 0.973), 1.382, 0.581, 0.086, 0.143, wall)
            text_tag((0, -0.136, 0.973), "24 H", 0.346, red)
        with face_plate((0, 0.183 + 1.088 * s, 0), (0, s, 0)):
            glazing((0, 0, 2.312), 2.328, 1.263, wall, 0.078, "174457", 0.072, bar=True)
            for x in [-0.596, 0.596]:
                box((x, -0.064, 2.331), (0.058, 0.069, 1.228), wall, 0.006)
            if s == 1:
                flat_panel((0, -0.076, 0.973), 1.915, 0.61, 0.077, 0.124, noir)
                text_tag((0, -0.131, 0.973), "GARAGE", 0.296, wall, 1.46)
    clockface((-0.556, -1.052, 2.349), 0.326, wall)
    box((0, -0.944, 1.639), (2.768, 0.737, 0.137), ASH, 0.044)
    for s in sides:
        beam((1.058 * s, -0.943, 1.171), (1.058 * s, -1.204, 1.601), 0.089, cornice)
    with at((0.453, -1.021, 1.744), (0, 0, -0.172)):
        box(O, (0.532, 0.399, 0.068), noir, 0.012)
        box((0.009, 0, 0.037), (0.489, 0.372, 0.017), white, 0.005)
        for y in row(5, 0.057):
            box((0, y, 0.048), (0.347, 0.012, 0.003), gray, 0)
        stick((0.078, -0.119, 0.053), (0.228, 0.062, 0.061), 0.016, red, n=7)
    # Lightbox and steel radio mast.
    with at((0, 0.163, 0)):
        flat_panel((0, 0, 3.018), 2.937, 2.611, 0.239, 0.137, wall, Z)
        press(
            O,
            [
                (3.116, 3.17, 2.857, 0.176),
                (3.251, 3.244, 2.943, 0.142),
                (3.284, 3.185, 2.838, 0.149),
                (3.717, 1.1, 0.683, 0.087),
                (3.766, 1.032, 0.614, 0.054),
            ],
            red,
        )
        for s in sides:
            for t in sides:
                beam(
                    (1.504 * s, 1.371 * t, 3.281),
                    (0.497 * s, 0.279 * t, 3.746),
                    0.085,
                    cornice,
                    0.019,
                )
            box((0, 1.32 * s, 3.157), (2.907, 0.108, 0.086), BRONZE, 0.017)
    art = Print(noir, 395, 133)
    art.rect(wall, 50, 50, 99, 95, 8)
    art.rect(noir, 50, 50, 97, 87, 7)
    art.text(wall, "TOW", 51, 51, 53, 51, 1.741)
    for x in [11, 89]:
        art.disk(red, x, 50, 5.9, 17.5)
        art.disk(wall, x, 50, 2.7, 7.9)
    for s in sides:
        print_tag(
            (0, 0.166 + 1.489 * s, 3.265), 1.972, 0.652, HONEY, 0.113, (0, s, 0), 0.109
        )
    p = (-0.895, 0.948, 3.321)
    with at(p):
        cyl((0, 0, 0.291), 0.126, 0.609, BRIGHT)
        cyl((0, 0, 0.87), 0.037, 1.689, BEAM)
        for i, z in enumerate(row(3, 0.152)):
            cyl((0, 0, 1.473 + z), 0.025, 0.917 - 0.166 * i, BRIGHT, X)
        lamp_box((0, 0, 1.679), 0.092, "Xff4732")
    with part("Beacon", (0, 0.174, 3.838)):
        lamp_box((0, 0.174, 3.749), 0.176, "Eff9431")
        lens((0, -0.004, 3.914), 0.079, GLOW, rim0=BEAM)
    motor("Beacon", "y", curve=1080)
    mini_truck((-0.525, -0.948, 0.933), 0.793, wall)
    with at((-0.592, -1.037, 1.016), (0, 0.684, 0)):
        spanner(0.046, phone, True)
    flat_panel((0.526, -1.012, 1.003), 0.803, 0.952, 0.237, 0.103, phone)
    for x in row(3, 0.129):
        for z in row(4, 0.116):
            box((0.648 + x, -1.144, 1.124 + z), (0.094, 0.063, 0.079), wall, 0.009)
    flat_panel((0.671, -1.144, 0.789), 0.316, 0.057, 0.069, 0.024, noir)
    p = (0.251, -1.193, 1.03)
    # Short extension cord: the lower end is attached to the handset, the other to a fixed molded cable guide.
    with part("Receiver", p):
        socket("Handset", p)
        socket("Cord", (0.251, -1.237, 0.758))
        with at(p):
            press(
                O,
                [
                    (-0.268, 0.139, 0.141, 0.046),
                    (-0.124, 0.104, 0.125, 0.051, -0.035),
                    (0.124, 0.104, 0.125, 0.051, -0.035),
                    (0.268, 0.139, 0.141, 0.046),
                ],
                noir,
            )
            for t in sides:
                disk((0, -0.052, t * 0.232), 0.122, 0.19, noir)
                disk((0, -0.149, t * 0.232), 0.086, 0.027, phone)
                ring((0, -0.162, t * 0.232), 0.081, 0.009, BRIGHT, Y, n=12, k=5)
    motor(
        "Receiver",
        "z",
        [0, 0.457],
        "slide",
        [(0, 0), (0.305, 0.457), (0.795, 0.457), (1, 0)],
    )
    wire((0.251, -1.237, 0.459), (0.251, -1.237, 0.758), "Cord", 0.019, HIDE)
    tube(
        bez(
            [
                (0.251, -1.237, 0.461),
                (0.312, -1.237, 0.307),
                (0.557, -1.237, 0.336),
                (0.559, -1.015, 0.632),
            ],
            13,
        ),
        0.021,
        HIDE,
        n=7,
    )
    coil12((0.559, -1.082, 0.665), 0.186, 0.063, HIDE, 5, 0.015, Z, 10)


def reception():
    from growth import shrub_rose

    edit(
        "Bent an oval parquet stage around a porcelain cake stand. The skirt hangs in gathered folds and the candles sit beyond the pickup path."
    )
    edit(
        "Wove the Rosehill rose colours through paired brass arches with silk swags, an open heart and festoon bulbs. The cake turns under the garland at full scale."
    )
    gold = "Me1a755"
    milk = "Jfff1da"
    silk = "Fef8196"
    cotton = "Fffe6cd"
    leaf = "4d7941"
    stem = "30583c"
    moss = "789451"
    # Oval parquet is cut plank by plank to fit inside an inlaid bronze border.
    with at(scale=(1.315, 1, 1)):
        lathe(
            O,
            [(1.944, 0), (2.041, 0.063), (2.09, 0.106), (2.09, 0.166), (2.031, 0.209)],
            OAK,
            n=48,
        )
        ring((0, 0, 0.183), 2.078, 0.029, gold, n=48, k=6)
        for i, y in enumerate(row(17, 0.227)):
            points = []
            for t in sides:
                for j in range(5):
                    yy = y + t * (j * 0.054 - 0.108)
                    points.append((t * sqrt(1.966**2 - yy**2), yy))
            poly(points, 0.221, 0.025, tone(ASH, [0.962, 1.051, 0.989, 1.019][i % 4]))
        ring((0, 0, 0.233), 1.973, 0.023, milk, n=48, k=6)
    solid((0, 0, 0.116), (4.169, 2.896, 0.232))
    lathe(
        O,
        [
            (0.675, 0.233),
            (0.698, 0.269),
            (0.69, 0.311),
            (0.511, 0.367),
            (0.386, 0.5),
            (0.38, 0.586),
            (0.542, 0.684),
            (0.798, 0.733),
        ],
        milk,
        n=32,
    )
    ring((0, 0, 0.302), 0.692, 0.021, gold, n=36, k=6)
    ring((0, 0, 0.503), 0.391, 0.019, gold, n=28, k=6)
    with part("Dais", (0, 0, 0.796)):
        socket("Cargo", (0, 0, DECK))
        lathe(
            O,
            [(0.761, 0.692), (0.968, 0.724), (0.979, 0.804), (0.958, 0.837)],
            gold,
            n=40,
        )
        cyl((0, 0, 0.839), 0.951, 0.048, milk, b=0.018, n=40)
        solid((0, 0, 0.788), (1.365, 1.365, 0.15))
        rows = []
        for i in range(101):
            a = i * T / 100
            d = sin(10 * a)
            rows.append(
                [
                    (
                        (0.949 + v * 0.063 + 0.026 * cos(30 * a)) * cos(a),
                        (0.949 + v * 0.063 + 0.026 * cos(30 * a)) * sin(a),
                        0.786 - v * (0.102 + 0.131 * abs(d)),
                    )
                    for v in (0, 0.32, 0.63, 1)
                ]
            )
        surface(rows, cotton, back="Fefbfaa", thickness=0.008)
        tube([a[-1] for a in rows[:-1]], 0.021, silk, n=6, loop=True)
        for x, y in circle(10):
            ell((x * 0.993, y * 0.993, 0.733), 0.047, gold, n=8, m=4)
    motor("Dais", "y", curve=360)
    r = 1.903
    z0 = 2.939
    dy = 0.945
    for s in sides:
        x = s * r
        with at((x, 0, z0), (0, 0, P * 0.5)):
            arc(O, dy, 0.077, milk, n=22)
            arc(O, dy + 0.099, 0.034, gold, n=22)
        for t in sides:
            y = t * dy
            solid((x, y, 1.661), (0.209, 0.214, 2.853))
            lathe(
                (x, y, 0),
                [
                    (0.251, 0.228),
                    (0.276, 0.26),
                    (0.257, 0.33),
                    (0.189, 0.701),
                    (0.209, 0.809),
                    (0.118, 0.873),
                    (0.092, 2.69),
                    (0.163, 2.851),
                    (0.174, 2.937),
                    (0.162, 3.058),
                ],
                milk,
                n=14,
            )
            for z, a in [
                (0.342, 0.259),
                (0.821, 0.211),
                (2.739, 0.133),
                (2.978, 0.179),
            ]:
                ring((x, y, z), a, 0.025, gold, n=14, k=6)
            with face_plate((x, y + 0.127 * t, 2.679), (0, t, 0)):
                ribbons(O, scale=0.887, swatch=silk, tail=1.195)
                piped_rose((0, -0.124, 0.037), 0.145, (P * 0.5, 0.128, 0), fondant)
            # Four wax lantern clusters outside the drive and a scattering of petals.
            for j, (u, v, h) in enumerate(
                [(-0.392, 0.289, 0.599), (-0.217, 0.403, 0.439), (-0.492, 0.089, 0.326)]
            ):
                with at((x + u * s, y + t * v, 0.232)):
                    cyl((0, 0, 0.041), 0.112, 0.082, gold, n=12)
                    cyl((0, 0, 0.061 + h * 0.5), 0.079, h, sugar, n=12)
                    ell(
                        (0, 0, h + 0.139),
                        (0.041, 0.033, 0.096),
                        GLOW,
                        (0, 0.127 * s, 0),
                        n=8,
                        m=5,
                    )
        # Garland crosses the side arches with a string of bulbs and fairlead knots.
        path = bez(
            [(x, -dy, 3.039), (x, -0.511, 2.687), (x, 0.621, 2.687), (x, dy, 3.039)], 14
        )
        tube(path, 0.019, stem, n=6)
        for v in path[2:-1:2]:
            ell(v + V((0, 0, -0.041)), (0.052, 0.052, 0.098), GLOW, n=8, m=4)
    for t in sides:
        y = t * dy
        arc((0, y, z0), r, 0.097, milk, n=32)
        arc((0, y, z0), r + 0.123, 0.036, gold, n=32)
        for i in range(2):
            # Two gathered silk panels meet at the keystone and drape to the posts.
            rows = []
            for j in range(19):
                u = j / 18
                a = (u + i) * P * 0.5
                c = sin(P * u)
                x = r * cos(a)
                z = z0 + r * sin(a) - 0.342 * c
                rows.append(
                    [
                        (
                            x,
                            y + t * (0.067 + 0.122 * c + 0.037 * cos(v * 4 * P)),
                            z - v * (0.056 + 0.163 * c),
                        )
                        for v in [k / 6 for k in range(7)]
                    ]
                )
            surface(rows, silk, back="Fde5b78", thickness=0.006)
            tube([a[-1] for a in rows], 0.018, gold, n=6)
            if t < 0:
                for j in (3, 6, 9, 12, 15):
                    p = V(rows[j][0])
                    shrub_rose(
                        p, F, 0.139, [sugar, coralbud, parfait][j // 3 % 3], levels=2
                    )
                    for q in sides:
                        lobe(
                            p,
                            (0.061, 0.28, 0.135),
                            leaf if q == 1 else moss,
                            (0.357, -1.231, q * 1.384),
                            n=3,
                        )
        for j in range(11):
            a = (j + 1) * P / 12
            stick(
                (r * cos(a), y, z0 + r * sin(a)),
                ((r + 0.123) * cos(a), y, z0 + (r + 0.123) * sin(a)),
                0.021,
                gold,
                n=6,
            )
        # Open wire heart outlined by two continuous gold ribbons.
        with face_plate((0, y + 0.124 * t, 4.811), (0, t, 0)):
            for s in sides:
                path = bez(
                    [
                        (0, 0, 0.153),
                        (0.049 * s, 0, 0.401),
                        (0.421 * s, 0, 0.359),
                        (0.441 * s, 0, 0.153),
                        (0.37 * s, 0, -0.027),
                        (0, 0, -0.356),
                    ],
                    17,
                )
                tube(path, 0.063, coralbud, n=8)
                tube([(x, -0.057, z) for x, _, z in path], 0.018, gold, n=6)
            ribbons((0, -0.012, -0.34), scale=0.627, swatch=silk)
    for a, b in [(0, 4.848), (-1.765, 3.657), (1.765, 3.657)]:
        cyl((a, 0, b), 0.061, 2.029, gold, Y, n=12)
    for j in range(29):
        a = j * 2.398
        r = 1.044 + 0.751 * abs(sin(2.781 * j))
        ell(
            (1.261 * r * cos(a), r * sin(a), 0.241),
            (0.067, 0.045, 0.012),
            [fondant, sugar, coralbud][j % 3],
            (0, 0, a * 2.461),
            n=7,
            m=3,
        )


STATIONS = [tow, rollback, wash, tyre_cart, fuel, dispatch, reception]
