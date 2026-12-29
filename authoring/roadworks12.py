"""Asphalt, utility covers and the two portable roadside rigs."""

from common12 import *
from crossings12 import pad12, striped_bar, plane12, DAMP
from machinery12 import belt_point12, TOOL, INDIGO
from roadbed import asphalt, cut_bank

HIGHWAY = "ec6922"
CAKE = "f9bd42"


def crawlers12():
    r = 0.321
    l = 1.747
    n = 20
    z = 0.356
    names = []
    circumference = 2 * l + T * r
    # One cleat driver moves matched shoes on both tracks.
    for j in range(n):
        d = (j + 0.241) * circumference / n
        p, a = belt_point12(d, l, r)
        p = V(p) + V((0, 0.487, z))
        key = "Tread%02d" % j
        with part(key, p), at(p, (a, 0, 0)):
            for s in sides:
                box((s * 0.818, 0, 0), (0.481, 0.214, 0.061), ANVIL, 0.011)
                box((s * 0.818, 0, 0.029), (0.421, 0.097, 0.021), LEAD, 0.008)
        names.append(key)
    driver = "Track0"
    ratios = {}
    for s in sides:
        x = 0.818 * s
        box((s * 0.515, 0.487, 0.481), (0.091, l + 0.153, 0.559), SEAM, 0.026)
        for y in (-0.174, 0.87):
            box((s * 0.481, y, 0.711), (0.171, 0.186, 0.227), IRON, 0.019)
        for j, u in enumerate(row(4, l / 3)):
            y = u + 0.487
            key = "Track" + str((s + 1) * 2 + j)
            p = (x, y, z)
            spindle((s * 0.657, y, z), 0.049, 0.394, IRON)
            with part(key, p):
                bearing12(p, 0.287, 0.423, SEAM, X, 0.19)
                spindle((x + s * 0.216, y, z), 0.197, 0.073, OCHRE)
                spindle((x + s * 0.261, y, z), 0.093, 0.047, LEAD)
                for a, b in circle(5):
                    bolt((x + s * 0.256, y + 0.143 * a, z + 0.143 * b), 0.025, X, IRON)
            motion(key, "x")
            if key != driver:
                ratios[key] = 1.0
        contact((x, 0.487, z), (0.447, 2.326, 0.667))
    equipment()["belt"] = dict(
        names=names,
        length=l,
        radius=r,
        tilt=0.0,
        center=godpos((0, 0.487, z)),
        phase=0.241,
        driver=driver,
    )
    linked(driver, **ratios)
    cycle(driver, "roll", 1, 0, 180 / (P * r))


def road_mill12():
    edit(
        "Set the planer on paired crawler tracks with moving cleats. Hinge the guard clear of the cab, distribute carbide picks in two spirals round the drum and mount a visible seat, steering console and beacon."
    )
    crawlers12()
    box((0, 0.476, 0.908), (2.156, 2.28, 0.337), HIGHWAY, 0.072)
    box((0, 1.019, 1.337), (1.992, 1.215, 0.746), OCHRE, 0.081, k=2)
    # Finned engine, curved exhaust and access steps.
    for i, s in enumerate(sides):
        with face_plate((0.992 * s, 0.982, 1.362), (s, 0, 0)):
            ribs(O, 6, 0.081, 0.906, 0.052, LEAD)
        with face_plate((s * 0.736, 1.629, 1.212), Y):
            lens(O, 0.117, STOP)
        with face_plate((s * 0.191, 1.631, 1.422), Y):
            with at(scale=(s, 1, 1)):
                flat_panel((0.036, 0, 0), 0.392, 0.304, 0.037, 0.041, LEAD)
        box((s * 1.056, 0.121, 1.142), (0.254, 0.319, 0.168), LEAD, 0.023)
        box((s * 1.063, -0.206, 1.124), (0.183, 0.403, 0.134), IRON, 0.021)
    tube(
        [
            (0.661, 0.734, 1.601),
            (0.661, 0.734, 2.401),
            (0.661, 0.771, 2.493),
            (0.661, 0.958, 2.557),
        ],
        0.074,
        IRON,
        n=12,
    )
    cyl((0.661, 0.734, 1.976), 0.124, 0.479, LEAD, n=16)
    ring((0.661, 0.734, 2.092), 0.124, 0.017, PALE, n=13, k=6)
    # Open operator station.
    x = -0.321
    box((x, 0.043, 1.208), (0.446, 0.398, 0.343), LEAD, 0.036)
    box((x, 0.044, 1.417), (0.604, 0.542, 0.133), SEAM, 0.067, k=2)
    box((x, 0.312, 1.647), (0.579, 0.163, 0.586), ANVIL, 0.064, (-0.209, 0, 0), k=2)
    box((x, -0.502, 1.447), (0.211, 0.183, 0.808), LEAD, 0.027, (-0.187, 0, 0))
    handwheel12((x, -0.404, 1.823), 0.217, axis=(0, 0.561, 0.828), c=SEAM)
    for s in sides:
        for t in sides:
            q = x + 0.57 * s
            y = -0.116 + t * 0.582
            cyl((q, y, 1.874), 0.036, 1.698, IRON, n=11)
            cyl((q, y, 1.103), 0.064, 0.176, LEAD, n=9)
        lens((x + 0.433 * s, -0.783, 2.682), 0.079, DAY)
    box((x, -0.139, 2.702), (1.436, 1.443, 0.156), CAKE, 0.062)
    porch_light((x, 0.117, 2.769), 0.136, CAUTION, True)
    signal("Top", (x, 0.117, 3.043), "ff8f41", 0.826, 2.148)
    # Fixed pivot at the nose carries the whole cutter carriage.
    opening = (0, -0.802, 0.823)
    for s in sides:
        x = s * 1.013
        beam((x, -0.412, 0.902), (x, -0.829, 0.834), 0.147, IRON, 0.014)
        spindle((s * 1.159, -0.802, 0.823), 0.064, 0.386, LEAD)
    with part("Lower", opening):
        for s in sides:
            x = s * 1.198
            bearing12((x, -0.802, 0.823), 0.156, 0.149, LEAD, X, 0.443)
            beam((x, -0.924, 0.809), (x, -1.651, 0.541), 0.157, IRON, 0.019)
            beam((x, -1.796, 0.549), (x, -1.703, 0.966), 0.147, TOOL, 0.012)
            bearing12((x, -1.761, 0.459), 0.171, 0.191, LEAD, X, 0.477)
        box((0, -1.769, 1.036), (2.711, 1.212, 0.153), HIGHWAY, 0.046)
        striped_bar((0, -2.369, 1.014), 2.629, 0.147, 0.081, OCHRE, 13)
        with part("Drum", (0, -1.761, 0.459)):
            spindle((0, -1.761, 0.459), 0.074, 2.729, IRON)
            spindle((0, -1.761, 0.459), 0.327, 2.147, LEAD)
            for i, x in enumerate(row(11, 0.191)):
                for j in range(8):
                    with at(
                        (x, -1.761, 0.459), rot=(j * T / 8 + 0.211 * abs(i - 5), 0, 0)
                    ):
                        box(
                            (0, 0, 0.352),
                            (0.122, 0.089, 0.104),
                            IRON,
                            0.012,
                            (0.224, 0, 0),
                        )
                        stick(
                            (0, -0.013, 0.396),
                            (0, -0.047, 0.45),
                            0.044,
                            PALE,
                            0.027,
                            n=7,
                        )
            contact((0, -1.761, 0.459), (2.141, 0.872, 0.871), "Drum")
        contact((0, -1.769, 1.036), (2.717, 1.224, 0.157), "Lower")
    motion("Lower", "x", [-29, 0])
    motion("Drum", "x")
    cycle("Lower", "gate", 1, 0, -29)
    cycle("Drum", "spin", 3.0)
    checked("Lower")
    contact((0, 0.488, 0.937), (2.141, 2.244, 0.422))
    contact((0, 0.979, 1.391), (1.937, 1.217, 0.619))
    contact((-0.321, -0.139, 2.703), (1.416, 1.393, 0.174))


def cover12():
    edit(
        "Hinge the manhole cover on a spring barrel. Cast a double rim, diamond tread and two lifting pockets into the lid, stamp the town name in its centre and sink a brick-lined well below the road datum."
    )
    lathe(
        O,
        [
            (0.927, -0.129),
            (0.943, -0.044),
            (0.916, 0.013),
            (0.763, 0.039),
            (0.699, 0.037),
            (0.674, -0.037),
            (0.676, -0.726),
            (0.778, -0.731),
        ],
        IRON,
        n=32,
        closed=True,
    )
    for j in range(16):
        with at(rot=(0, 0, j * T / 16)):
            bolt((0.812, 0, 0.024), 0.039, Z, WORN)
    for k in range(3):
        for j in range(14):
            with at(rot=(0, 0, (j + 0.5 * (k % 2)) * T / 14)):
                box(
                    (0.674, 0, -0.611 + 0.173 * k),
                    (0.082, 0.296, 0.161),
                    ["B935540", "Bb26b46", "B743b31"][(j + k) % 3],
                    0.013,
                )
    cyl((0, 0, -0.729), 0.709, 0.047, SEAM, n=28)
    p = (0, 0.834, 0.149)
    spindle(p, 0.036, 0.947, GILT)
    for s in sides:
        box((s * 0.421, 0.829, 0.076), (0.084, 0.176, 0.211), LEAD, 0.011)
        coil12((s * 0.281, 0.834, 0.149), 0.166, 0.067, WORN, 4, 0.017, X)
    with part("Cover", p):
        bearing12(p, 0.082, 0.307, LEAD, X, 0.556)
        with at(p, (-0.408, 0, 0)):
            box((0, -0.134, 0), (0.221, 0.155, 0.067), LEAD, 0.011)
            with at((0, -0.831, 0)):
                turned(
                    O,
                    [
                        (0.582, -0.059),
                        (0.689, -0.053),
                        (0.714, -0.024),
                        (0.714, 0.046),
                        (0.656, 0.073),
                    ],
                    LEAD,
                    n=32,
                )
                ring((0, 0, 0.069), 0.639, 0.027, WORN, Z, n=26, k=6)
                for i, x in enumerate(row(9, 0.117)):
                    for j, y in enumerate(row(9, 0.12)):
                        if (
                            x * x + y * y > 0.327
                            or abs(y) < 0.132
                            or abs(y) > 0.372
                            and abs(x) < 0.113
                        ):
                            continue
                        box(
                            (x, y, 0.072),
                            (0.077, 0.036, 0.022),
                            IRON,
                            0.006,
                            (0, 0, 0.637 * (-1) ** (i + j)),
                        )
                for y in (-0.439, 0.439):
                    flat_panel((0, y, 0.071), 0.173, 0.136, 0.023, 0.056, SEAM, Z)
                    cyl((0, y, 0.086), 0.014, 0.141, WORN, Y, n=9)
                with at((0, 0, 0.069), rot=(-P / 2, 0, 0)):
                    sign_face(O, 1.014, 0.224, IRON, r=0.042)
                contact(
                    O, (1.391, 1.391, 0.107), "Cover", "cylinder", rotate=(-0.408, 0, 0)
                )
    plain_print(
        "RIVERTON", IRON, PALE[-6:], WORN[-6:], h=51, width=354, height=79, t=1.387
    )
    motion("Cover", "x", [-64, 23])
    cycle("Cover", "press", 1, 23, -64)
    checked("Cover")
    contact((0, 0, -0.582), (1.394, 1.394, 0.271), "Hull", "cylinder")


def site_axle12(width, y, r, deck, c):
    rim = 0.141 if r > 0.34 else 0.128
    x0 = 0.5 * width
    # Keep both tread bands and the hub inside the mudguard.
    spindle((0, y, r), 0.047, width + 0.144, IRON)
    for i, s in enumerate(sides):
        x = x0 * s
        p = (x, y, r)
        name = ["Wheel_L1", "Wheel_R1"][i]
        with part(name, p), at(p, SIDE, scale=(1, 1, s)):
            turned(
                O,
                [
                    (0.14, -rim + 0.018),
                    (0.72 * r, -rim + 0.016),
                    (0.941 * r, -rim + 0.031),
                    (r, -rim + 0.062),
                    (r, rim - 0.066),
                    (0.91 * r, rim - 0.03),
                    (0.69 * r, rim - 0.023),
                    (0.141, rim),
                ],
                "R222830",
                n=24,
                closed=True,
            )
            lathe(
                O,
                [
                    (0.053, -0.092),
                    (0.641 * r, -0.098),
                    (0.659 * r, 0.106),
                    (0.623 * r, 0.127),
                    (0.313 * r, 0.094),
                    (0.057, 0.131),
                ],
                WORN,
                n=18,
                closed=True,
            )
            for u, v in circle(5):
                bolt((u * 0.123, v * 0.123, 0.117), 0.022, Z, IRON)
                cyl((u * 0.165, v * 0.165, 0.122), 0.034, 0.029, ANVIL, n=10)
            bearing12((0, 0, 0.132), 0.083, 0.063, c, Z, 0.657)
        # Static axle pin to chassis.
        box((s * (x0 - 0.284), y, deck - 0.175), (0.181, 0.292, 0.371), IRON, 0.029)
        # Rolled individual mudguards follow the wheel curve.
        with at(p, rot=SIDE):
            rings = []
            for j in range(17):
                a = P * (0.097 + 0.809 * j / 16)
                rings.append(
                    [
                        (cos(a) * u, sin(a) * u, v)
                        for u, v in [
                            (r + 0.052, -rim - 0.046),
                            (r + 0.052, rim + 0.046),
                            (r + 0.098, rim + 0.046),
                            (r + 0.098, -rim - 0.046),
                        ]
                    ]
                )
            skin(rings, c)
        for t in sides:
            box(
                (s * (x0 - 0.169), y + t * 0.249, deck),
                (0.218, 0.079, 0.077),
                LEAD,
                0.014,
            )
        motion(name, "x")
        checked(name)
    linked("Wheel_L1", Wheel_R1=1.0)
    note(wheel_radius=r)
    cycle("Wheel_L1", "roll", 1, 0, 180 / (P * r))


def tow12(w, yend=1.977):
    for s in sides:
        beam(
            (0, yend - 0.131, 0.587), (w * 0.411 * s, 0.546, 0.644), 0.116, WORN, 0.014
        )
        tube(
            [
                (s * 0.327, yend - 0.561, 0.597),
                (s * 0.259, yend - 0.376, 0.337),
                (0.05 * s, yend - 0.204, 0.556),
            ],
            0.021,
            IRON,
            n=6,
        )
    box((0, yend - 0.145, 0.581), (0.174, 0.391, 0.103), LEAD, 0.024)
    bearing12((0, yend, 0.587), 0.124, 0.128, WORN, Z, 0.546)
    box((0, yend - 0.113, 0.659), (0.082, 0.156, 0.049), IRON, 0.009)
    socket("Hitch", (0, yend, 0.587))


def trailer12():
    edit(
        "Hang the arrow board on a central turntable with clearance to swivel above the trailer. Wire two banks of arrow lamps, mount paired corner beacons, bow the wheel guards and add a coupler and safety chains."
    )
    site_axle12(1.942, 0.128, 0.351, 0.697, HIGHWAY)
    tow12(1.654)
    box((0, 0.022, 0.641), (1.579, 1.651, 0.211), OCHRE, 0.049)
    flat_panel((0, 0.027, 0.742), 1.519, 1.591, 0.084, 0.109, LEAD, Z)
    for s in sides:
        x = s * 0.669
        spindle((x, -0.614, 0.367), 0.052, 0.732, WORN, Z)
        box((x, -0.614, 0.034), (0.231, 0.193, 0.068), IRON, 0.011)
        box((x, -0.709, 0.698), (0.147, 0.311, 0.144), LEAD, 0.021)
        lens((s * 0.524, -0.799, 0.632), 0.093, STOP)
        beam((s * 0.672, 0.286, 0.739), (s * 0.096, 0.106, 1.359), 0.101, IRON, 0.014)
    # Battery and controller mounted below the swivel.
    box((0, -0.326, 0.951), (0.689, 0.486, 0.352), INDIGO, 0.049)
    ribs((0, -0.571, 0.946), 3, 0.066, 0.527, 0.039, LEAD)
    spindle((0, 0.093, 1.109), 0.089, 0.712, LEAD, Z)
    bearing12((0, 0.093, 1.372), 0.161, 0.172, GILT, Z, 0.636)
    with part("Sign", (0, 0.093, 2.293)):
        cyl((0, 0.093, 1.551), 0.174, 0.151, IRON, n=15)
        box((0, 0.093, 2.331), (2.708, 0.289, 1.529), LEAD, 0.093, k=2)
        flat_panel((0, -0.068, 2.331), 2.611, 1.437, 0.11, 0.106, ANVIL)
        gasket((0, -0.133, 2.331), 2.592, 1.406, 0.103, 0.019, WORN)
        with at((0, -0.126, 2.333)):
            poly(
                [
                    (-1.017, 0),
                    (-0.294, -0.591),
                    (-0.294, -0.224),
                    (0.869, -0.224),
                    (0.869, 0.224),
                    (-0.294, 0.224),
                    (-0.294, 0.591),
                ],
                0.013,
                0.031,
                OCHRE,
                F,
            )
            for x in row(9, 0.182):
                for z in row(2, 0.21):
                    lens((x, -0.034, z), 0.067, CAUTION, F, IRON)
            for s in sides:
                for j in range(4):
                    lens(
                        (-0.779 + 0.146 * j, -0.034, s * (0.137 + 0.114 * j)),
                        0.066,
                        CAUTION,
                    )
        for i, s in enumerate(sides):
            x = s * 1.126
            for j in (-0.475, 0.0, 0.475):
                lens((x, -0.138, 2.332 + j), 0.111, DAY)
            porch_light((x, 0.091, 3.083), 0.128, CAUTION, True)
            signal("Arrow" + str(i), (x, 0.091, 3.424), "ff961f", 1.029, 2.523)
            box((s * 1.014, 0.241, 2.337), (0.118, 0.121, 1.298), WORN, 0.017)
            beam(
                (s * 0.052, 0.238, 1.715), (s * 1.071, 0.238, 2.893), 0.083, WORN, 0.016
            )
        box((0, 0.278, 2.163), (0.49, 0.218, 0.519), INDIGO, 0.028)
        sign_face((0, 0.392, 2.161), 0.414, 0.211, LEAD, Y)
        contact((0, 0.097, 2.344), (2.699, 0.301, 1.516), "Sign")
    plain_print("23", INDIGO, IVORY, FROST12, width=157, height=77)
    motion("Sign", "y", [-57, 57])
    cycle("Sign", "swing")
    checked("Sign")
    equipment()["blink"] = [["Arrow0"], ["Arrow1"]]
    contact((0, 0.031, 0.561), (2.127, 1.521, 0.481))
    contact((0, 0.031, 1.131), (0.319, 0.313, 0.681))


FROST12 = "93aab7"


def kettle12():
    edit(
        "Restore the tar boiler as a towable machine. Put the hot oil below a hinged filler lid, turn a red handwheel on the draw-off tap and run a clamped hose down into a glossy, irregular spill."
    )
    site_axle12(1.801, 0.211, 0.322, 0.623, OCHRE)
    tow12(1.447)
    box((0, 0.082, 0.648), (1.463, 1.756, 0.272), IRON, 0.044)
    for s in sides:
        box((s * 0.651, -0.632, 0.319), (0.088, 0.076, 0.627), LEAD, 0.016)
        box((s * 0.651, -0.632, 0.031), (0.201, 0.194, 0.061), WORN, 0.017)
        lens((s * 0.541, -0.796, 0.662), 0.113, STOP)
    # Enamel jacket and hollow filler lip.
    with at((0, 0.13, 0)):
        lathe(
            O,
            [
                (0.516, 0.713),
                (0.696, 0.801),
                (0.729, 0.931),
                (0.717, 1.569),
                (0.657, 1.696),
                (0.528, 1.739),
                (0.472, 1.824),
                (0.436, 1.824),
                (0.423, 1.634),
            ],
            OCHRE,
            n=28,
            closed=True,
        )
        for z in (0.944, 1.589):
            ring((0, 0, z), 0.728, 0.041, IRON, Z, n=26, k=7)
        cyl((0, 0, 1.683), 0.513, 0.027, "J342e34", n=24)
        lathe(
            O,
            [(0.436, 1.801), (0.536, 1.813), (0.542, 1.858), (0.433, 1.869)],
            LEAD,
            n=24,
            closed=True,
        )
        for j in range(10):
            a = T * j / 10
            bolt(
                (0.715 * cos(a), 0.715 * sin(a), 1.541), 0.03, (cos(a), sin(a), 0), PALE
            )
    # Pivot opens away from the flue. A short handle clears the burner controls.
    p = (0, -0.454, 1.939)
    spindle(p, 0.037, 0.559, GILT)
    for s in sides:
        box((s * 0.212, -0.461, 1.786), (0.079, 0.144, 0.357), LEAD, 0.017)
    with part("Lid", p):
        bearing12(p, 0.078, 0.208, IRON, X, 0.527)
        box((0, -0.38, 1.923), (0.157, 0.074, 0.061), IRON, 0.011)
        turned(
            (0, 0.13, 1.894),
            [
                (0.423, 0.0),
                (0.497, 0.028),
                (0.489, 0.093),
                (0.39, 0.141),
                (0.161, 0.166),
            ],
            LEAD,
            n=24,
        )
        tube(
            [
                (-0.148, 0.13, 2.043),
                (-0.131, 0.13, 2.171),
                (0.131, 0.13, 2.171),
                (0.148, 0.13, 2.043),
            ],
            0.033,
            IRON,
            n=8,
        )
    motion("Lid", "x", [0, 93])
    cycle("Lid", "gate")
    checked("Lid")
    # Angled chromium flue and rain cap.
    tube(
        [
            (-0.455, 0.588, 1.459),
            (-0.581, 0.735, 1.643),
            (-0.626, 0.791, 1.799),
            (-0.626, 0.791, 2.506),
        ],
        0.098,
        LEAD,
        n=14,
    )
    cyl((-0.626, 0.791, 2.052), 0.134, 0.439, IRON, n=14)
    turned(
        (-0.626, 0.791, 2.445),
        [(0.091, 0), (0.143, 0.054), (0.127, 0.167), (0.236, 0.209), (0.077, 0.261)],
        IRON,
        n=16,
    )
    # Valve, pressure gauge and reinforced draw-off hose.
    disk((0, -0.596, 1.179), 0.147, 0.387, LEAD, n=16)
    disk((0, -0.767, 1.179), 0.067, 0.224, GILT, n=14)
    with part("Valve", (0, -0.938, 1.179)):
        handwheel12((0, -0.938, 1.179), 0.231, F, RED)
    motion("Valve", "z", [-180, 0])
    cycle("Valve", "gate", 1, 0, -180)
    checked("Valve")
    disk((0.286, -0.567, 1.441), 0.151, 0.196, IRON, n=16)
    disk((0.286, -0.666, 1.441), 0.124, 0.027, IVORY, n=15)
    stick((0.286, -0.689, 1.441), (0.351, -0.689, 1.501), 0.012, RED, n=6)
    tube(
        [
            (0.0, -0.711, 1.127),
            (0.013, -0.768, 0.906),
            (0.173, -1.103, 0.819),
            (0.342, -1.347, 0.552),
            (0.388, -1.429, 0.172),
        ],
        0.089,
        ANVIL,
        n=11,
    )
    cyl((0.388, -1.429, 0.207), 0.118, 0.132, WORN, n=12)
    cyl((0.387, -1.426, 0.119), 0.074, 0.132, "J352e35", n=12)
    socket("Drip", (0.388, -1.429, 0.141))
    path = []
    for i in range(33):
        a = i * T / 33
        r = 1 + 0.171 * sin(a * 4 + 0.271) + 0.093 * cos(a * 7)
        path.append((0.35 + 1.267 * r * cos(a), -1.437 + 0.628 * r * sin(a)))
    poly(path, 0.026, 0.057, "J312937")
    for j in range(3):
        arc(
            (0.376, -1.423, 0.056),
            0.173 + j * 0.143,
            0.009,
            "J756468",
            1.513 * j,
            0.821 + 1.513 * j,
            Z,
            n=7,
            k=5,
        )
    contact((0, 0.133, 1.261), (1.421, 1.422, 1.207), "Hull", "cylinder")
    contact((0, 0.056, 0.541), (1.896, 1.701, 0.469))


def trench12():
    edit(
        "Dig the trench below the driving surface and continue the asphalt to both links. Brace four independently hinged steel covers, with recessed lift slots revealing the service ducts and a bright warning strip along both edges."
    )
    length = 6.119
    half = length * 0.5
    pitch = 1.359
    end = pitch * 2
    x0, x1 = -0.588, 2.166
    r = Run(length)
    r.path("asphalt", apron=True)
    cut_bank(r, depth=0.71)

    def asphalt_lip(a, b, c, d):
        plane12([(a, c, 0), (b, c, 0), (b, d, 0), (a, d, 0)])
        box(
            ((a + b) * 0.5, (c + d) * 0.5, -0.082),
            (b - a, d - c, 0.164),
            asphalt,
            0.007,
        )

    asphalt_lip(-3, x0 - 0.068, -half + 0.001, half - 0.001)
    asphalt_lip(x1 + 0.006, 3, -half + 0.001, half - 0.001)
    asphalt_lip(x0 - 0.067, x1 + 0.005, end, half - 0.001)
    asphalt_lip(x0 - 0.067, x1 + 0.005, -half + 0.001, -end)
    for s in sides:
        box((s * 2.766, 0, 0.002), (0.097, length - 0.021, 0.007), IVORY, 0.001)
        box((0.789, s * (end + 0.154), -0.328), (2.858, 0.284, 0.633), "N845444", 0.017)
    for x in (x0 - 0.177, x1 + 0.124):
        box((x, 0, -0.337), (0.16, 2 * end, 0.621), "N96634c", 0.016)
        box((x, 0, -0.094), (0.207, 2 * end, 0.108), LEAD, 0.013)
        for i, y in enumerate(row(4, pitch)):
            box((x, y, 0.006), (0.106, 0.738, 0.017), OCHRE, 0.005)
            for t in sides:
                bolt((x, y + 0.502 * t, 0.014), 0.036, Z, WORN)
    box((0.789, 0, -0.619), (2.894, 2 * end, 0.171), "N794f3e", 0.009)
    for k, c in enumerate((HIGHWAY, HIGHWAY, AZURE, AZURE)):
        x0p = 0.772 + (0.483 * (k - 1.5))
        cyl((x0p, 0, -0.366), 0.149, length - 0.118, c, Y, n=16)
        for y in row(5, 1.183):
            cyl((x0p, y, -0.366), 0.178, 0.116, IRON, Y, n=16)
            for t in sides:
                cyl((x0p, y + t * 0.039, -0.366), 0.18, 0.024, WORN, Y, n=16)
    for y in row(5, 1.183):
        box((0.789, y, -0.548), (2.779, 0.211, 0.061), LEAD, 0.007)
    contact((0.785, 0, -0.391), (2.801, 2 * end, 0.364))
    equipment()["split"] = dict(left=x0, right=x1, step=pitch)
    for j, y in enumerate(row(4, pitch)):
        key = "Plate" + str(j)
        p = (x0, y, 0)
        spindle(p, 0.026, pitch - 0.032, LEAD, Y)
        for t in sides:
            v = y + t * 0.473
            box((x0 - 0.061, v, -0.038), (0.141, 0.079, 0.109), IRON, 0.018)
            spindle((x0, v, 0), 0.048, 0.084, IRON, Y)
        with part(key, p):
            a, b = x0 + 0.073, x1 - 0.021
            m = (a + b) * 0.5
            w = b - a
            d = pitch - 0.037
            # Make two actual openings at the lifted edge.
            box(((a + b - 0.382) * 0.5, y, -0.05), (w - 0.382, d, 0.1), LEAD, 0.016)
            box((b - 0.09, y, -0.05), (0.177, d, 0.1), LEAD, 0.014)
            box((b - 0.282, y, -0.05), (0.211, 0.426, 0.099), IRON, 0.009)
            for t in sides:
                box(
                    (b - 0.282, y + 0.588 * t, -0.05),
                    (0.211, 0.146, 0.099),
                    IRON,
                    0.009,
                )
                v = y + t * 0.334
                bearing12((x0, v, 0), 0.053, 0.136, LEAD, Y, 0.586)
                box((x0 + 0.132, v, -0.026), (0.194, 0.113, 0.053), WORN, 0.008)
                for x in (a + 0.223, b - 0.488):
                    bolt((x, y + t * 0.51, 0.003), 0.061, Z, WORN)
            for x in (a + 0.321, b - 0.094):
                box((x, y, 0.006), (0.107, d - 0.021, 0.014), OCHRE, 0.002)
            for u in row(8, 0.197):
                for k, v in enumerate(row(4, 0.252)):
                    box(
                        (m + u - 0.039, y + v, 0.005),
                        (0.116, 0.046, 0.013),
                        WORN,
                        0.004,
                        (0, 0, 0.558 * (-1) ** k),
                    )
            plane12(
                [
                    (x0, y - pitch * 0.5, 0),
                    (x1, y - pitch * 0.5, 0),
                    (x1, y + pitch * 0.5, 0),
                    (x0, y + pitch * 0.5, 0),
                ],
                key,
            )
            contact((m, y, -0.058), (w, d, 0.071), key)
        motion(key, "z", [0, 18])
        cycle(key, "swing", 1, phase=0.091 * j)
        checked(key)
