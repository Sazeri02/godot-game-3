"""Wear surfaces and positive stops for the ten road crossings."""

from common12 import *
from roadbed import tarmac, asphalt
from railstock12 import guard12, steps12, bell12, roof12, WindCab

FOG = "Nbaa99a"
DAMP = "N786e68"
BRIDGE = "236479"
AQUA = "208882"


def pad12(p, w, d, h, c=FOG, fixings=True):
    """Footing. The supplied point is the bottom of the concrete."""
    with at(p):
        press(
            O,
            [
                (0, w, d, 0.092),
                (h * 0.764, w, d, 0.088),
                (h, w - 0.084, d - 0.084, 0.078),
            ],
            c,
            n=3,
        )
        if fixings:
            for x in sides:
                for y in sides:
                    bolt(
                        (x * (w * 0.5 - 0.128), y * (d * 0.5 - 0.128), h + 0.015),
                        0.051,
                        Z,
                        LEAD,
                    )


def light12(p, r, c=STOP, axis=F):
    with face_plate(p, axis), at(scale=r):
        disk(O, 1.021, 0.728, IRON, b=0.086, n=22)
        lens((0, -0.458, 0), 0.928, c, F, SEAM)
        # Formed sheet visor arcs over the glass. Its underside is black.
        paths = []
        for j in range(17):
            a = (-0.123 + j * 1.246 / 16) * P
            paths.append(
                [
                    (u * cos(a), y, u * sin(a))
                    for u, y in [
                        (0.926, -0.157),
                        (0.942, -0.891),
                        (0.955, -1.09 - 0.244 * sin(a)),
                        (1.027, -1.126 - 0.242 * sin(a)),
                        (1.014, -0.714),
                        (1.021, -0.186),
                    ]
                ]
            )
        skin(paths, SEAM)
        for s in sides:
            cyl((s * 1.018, -0.26, 0), 0.102, 0.122, WORN, X, n=10)


def striped_bar(p, w, h, d, c=OCHRE, stripes_count=9, side=F, ink=IRON):
    with face_plate(p, side):
        box(O, (w, d, h), c, min(0.028, h * 0.153))
        stripes((0, -d * 0.5 - 0.0009, 0), w - 0.053, h - 0.047, ink, stripes_count)


def crossing_arm12():
    edit(
        "Replace the crossing light blanks with recessed lenses and curved visors. Fit a double-sided crossbuck, gearbox and bell. Pin the tapered arm through a clear bronze bush and carry three lamps with its tip."
    )
    x = -3.457
    pad12((x, 0, 0), 1.035, 1.271, 0.157)
    box((x, -0.061, 0.835), (0.713, 0.811, 1.442), LEAD, 0.076, k=2)
    flat_panel((x, -0.464, 0.751), 0.616, 1.017, 0.051, 0.087, IRON)
    flat_panel((x, -0.491, 0.723), 0.516, 0.774, 0.039, 0.037, WORN)
    ribs((x, -0.516, 0.964), 4, 0.064, 0.399, 0.037, LEAD)
    for s in sides:
        for z in [0.431, 1.043]:
            bolt((x + 0.211 * s, -0.519, z), 0.034, F, GILT)
        with face_plate((x + s * 0.353, -0.056, 0.737), (s, 0, 0)):
            striped_bar(O, 0.627, 0.287, 0.049, OCHRE, 4)
    # Crossbuck post, with an electric gong above the sign.
    turned(
        (x, 0.364, 0.123),
        [(0.194, 0), (0.184, 0.321), (0.124, 0.407), (0.105, 3.991), (0.084, 4.031)],
        LEAD,
        n=14,
    )
    for z in [1.579, 2.481, 3.553, 4.04]:
        cyl((x, 0.364, z), 0.142, 0.111, IRON, n=13)
    cyl((x, 0.364, 4.113), 0.257, 0.101, IRON, n=18)
    bell12((x, 0.364, 4.133), 0.219)
    cyl((x, 0.082, 2.541), 0.083, 1.328, IRON, X, n=10)
    disk((x, 0.219, 2.542), 0.114, 0.399, WORN, n=11)
    art = Print("fff1cf", 442, 118)
    for y in (25, 75):
        for j in (5, 95):
            art.rect(RED, j, y, 10, 50)
    art.text(ANVIL, "RAIL", 28, 75, 24, 27, 1.5)
    art.text(ANVIL, "ROAD", 72, 75, 26, 27, 1.5)
    for x0 in (17, 83):
        art.rect(RED, x0, 25, 5, 50)
    for i, s in enumerate(sides):
        name = ("West", "East")[i]
        light12((x + s * 0.465, 0.062, 2.54), 0.356)
        signal(name, (x + s * 0.465, -0.425, 2.557), "ff412b", 1.274, 2.234)
        with at((x, 0.147 - 0.122 * i, 3.476), rot=(0, s * 0.451, 0)):
            sign_face(
                O,
                2.247,
                0.277,
                LEAD,
                F,
                (0, i * 50, 100, 50),
                r=0.027,
                t=0.11,
                back=(0, i * 50, 100, 50),
            )
    disk((x, 0.234, 3.476), 0.101, 0.498, IRON, n=13)
    bolt((x, -0.037, 3.476), 0.062, F, GILT)
    # The moving collar is separated from the static drive casing.
    y = -0.788
    z = 1.321
    disk((x, -0.448, z), 0.309, 0.432, IRON, n=21)
    disk((x, -0.548, z), 0.086, 0.969, GILT, n=18)
    disk((x, -1.029, z), 0.147, 0.048, LEAD, n=18)
    bolt((x, -1.062, z), 0.084, F, PALE)
    with part("Arm", (x, y, z)):
        bearing12((x, y, z), 0.248, 0.201, OCHRE, Y, 0.37, n=21)
        # A pair of bronze jaws keeps the arm clear of the pivot.
        box((x - 0.529, y, z), (0.818, 0.177, 0.177), IRON, 0.024)
        box((x - 0.826, y, z), (0.612, 0.411, 0.446), LEAD, 0.062, k=2)
        for s in sides:
            bolt((x - 0.836 + 0.161 * s, y - 0.203, z), 0.062, F, PALE)
        with at((x, y, z), SIDE):
            press(
                O,
                [
                    (0.157, 0.141, 0.233, 0.022),
                    (0.335, 0.157, 0.206, 0.029),
                    (6.313, 0.108, 0.129, 0.017),
                    (6.383, 0.094, 0.12, 0.018),
                ],
                IVORY,
                n=3,
            )
            for i in range(8):
                u = 0.477 + i * 0.774
                press(
                    O,
                    [
                        (u, 0.167 - 0.006 * i, 0.213 - 0.009 * i, 0.021),
                        (u + 0.361, 0.166 - 0.006 * i, 0.211 - 0.009 * i, 0.024),
                    ],
                    RED,
                    n=3,
                )
        box((x + 0.298, y, z), (0.312, 0.179, 0.254), OCHRE, 0.028)
        bolt((x + 0.319, y - 0.091, z), 0.035, F, IRON)
        for j, u in enumerate([1.153, 3.466, 5.796]):
            porch_light((x + u, y, z + 0.097 - 0.019 * j), 0.091, STOP)
            signal("TipLamp" + str(j), (x + u, y, z + 0.271), "ff4924", 0.519, 1.23)
        socket("Tip", (x + 6.383, y, z))
    motion("Arm", "z", [0, 82])
    cycle("Arm", "gate")
    equipment()["blink"] = [["West", "TipLamp0", "TipLamp2"], ["East", "TipLamp1"]]
    checked("Arm")
    contact((x, 0.117, 1.476), (0.785, 0.948, 2.952))
    contact((x + 2.692, y, z), (7.382, 0.241, 0.206), "Arm")


def road12(l, w=6.0, surface="asphalt", course=None, wood=False):
    """Sill height zero, In at the near end. Keep both links with the quay."""
    r = Run(l, width=w)
    r.path(surface, deck="Span", **(course or {}))
    return r


def plank_truss12(u, v, x, z, d, n, c=BRIDGE, both=False):
    # Build a web of alternating diagonal flats below a horizontal chord.
    box((x, (u + v) * 0.5, z), (0.173, v - u, 0.119), c, 0.013)
    box((x, (u + v) * 0.5, z - d), (0.221, v - u, 0.127), c, 0.014)
    for j in range(n + 1):
        a = u + (v - u) * j / n
        box((x, a, z - d * 0.5), (0.117, 0.101, d), c, 0.012)
        if j < n:
            b = u + (v - u) * (j + 1) / n
            q, r = (z, z - d) if (j % 2 == 0) else (z - d, z)
            beam((x, a, q), (x, b, r), 0.083, c, 0.009)
            if both:
                beam((x, a, r), (x, b, q), 0.067, c, 0.008)


def steel_span12(r, c, end_margin=0.287, deck=True, depth=0.544, steps=8, lamps=True):
    l = r.length
    if deck:
        tarmac(r, base=False)
        box((0, 0, -0.112), (6.137, l - 0.008, 0.207), IRON, 0.034)
    # Rolled steel web. The centre of each section is left open under the road.
    for i, y in enumerate(row(steps + 1, (l - 0.477) / steps)):
        girder((-3.072, y, -0.244), (3.072, y, -0.244), 0.216, LEAD)
    for s in sides:
        u = -l / 2 + end_margin
        x = 3.136 * s
        plank_truss12(-l / 2 + 0.17, l / 2 - 0.17, s * 2.893, -0.23, depth, steps, c)
        box((s * 3.031, 0, -0.079), (0.222, l - 0.172, 0.369), c, 0.037)
        ys = row(steps + 1, (l - 2 * end_margin) / steps)
        for i, y in enumerate(ys):
            box((x, y, 0.522), (0.144, 0.132, 1.086), c, 0.017)
            box((x, y, 0.14), (0.204, 0.216, 0.301), tone(c, 0.863), 0.019)
            box((x, y, 0.913), (0.158, 0.149, 0.059), IVORY, 0.011)
            for z in [0.059, 0.192]:
                bolt((s * 3.248, y, z), 0.041, X, PALE)
            if lamps and i in (0, steps):
                porch_light((x, y, 1.049), 0.097, CAUTION)
                signal(
                    "Rail_" + str(i) + ("_E" if s > 0 else "_W"),
                    (x, y, 1.253),
                    "ff9841",
                    0.881,
                    2.714,
                )
        disk((x, 0.0, 1.031), 0.077, l - 2 * end_margin + 0.147, c, n=11)
        for z in (0.41, 0.722):
            disk((x, 0, z), 0.038, l - 2 * end_margin + 0.079, PALE, n=9)
        contact((s * 3.115, 0, 0.535), (0.197, l - 0.281, 1.127), "Span")
    contact((0, 0, -0.318), (6.116, l - 0.109, 0.449), "Span")


def bascule12():
    edit(
        "Swing the harbour leaf about the road sill. Step the sea piers, hollow the side beams and mount the counterweights outboard so they clear the approach while the span rises. End lamps move with the deck."
    )
    l = 12
    r = road12(l)
    p = (0, -6, 0)
    for s in sides:
        x = 4.687 * s
        # Tapered piers stand outside the sweep of the counterweight.
        pad12((x, -5.917, -3.991), 1.287, 1.831, 0.291, DAMP, False)
        press(
            (x, -5.951, 0),
            [
                (-3.803, 1.097, 1.511, 0.103),
                (-0.634, 0.82, 1.248, 0.089),
                (-0.316, 0.953, 1.289, 0.071),
            ],
            FOG,
        )
        box((x, -6, -0.326), (1.071, 1.443, 0.22), DAMP, 0.048)
        box((x, -6, -0.181), (0.731, 0.863, 0.246), LEAD, 0.032)
        spindle((s * 4.661, -6, 0), 0.427, 0.716, BRIDGE)
        spindle((s * 4.138, -6, 0), 0.164, 1.552, LEAD)
        spindle((s * 3.344, -6, 0), 0.278, 0.089, ANVIL)
        bolt((s * 5.021, -6, 0), 0.149, X, GILT)
        for t in sides:
            box(
                (s * 4.683, -5.971 + t * 0.664, -0.947),
                (0.357, 0.143, 0.746),
                LEAD,
                0.063,
            )
        signal("Sill" + str((s + 1) // 2), (x, -6, 0.883), "ff542e", 1.544, 3.611)
        porch_light((x, -6, 0.403), 0.176, STOP, True)
        contact((x, -5.917, -1.893), (1.007, 1.337, 4.41))
    with part("Span", p):
        steel_span12(r, AQUA, end_margin=0.361, depth=0.661)
        for s in sides:
            x = s * 3.689
            bearing12((x, -6, 0), 0.419, 0.558, AQUA, X, 0.416, n=24)
            # Hinged fork reaches forward into the side truss.
            beam((x, -5.792, -0.241), (s * 2.924, -4.181, -0.657), 0.302, AQUA, 0.033)
            beam((x, -5.792, -0.242), (s * 3.023, -5.213, -0.323), 0.212, BRIDGE, 0.021)
            beam((x, -6.202, -0.253), (x, -7.423, -1.148), 0.314, AQUA, 0.028)
            box((x, -7.342, -1.307), (0.661, 1.278, 1.041), LEAD, 0.074, k=2)
            for y in (-7.719, -6.943):
                box((x, y, -1.313), (0.709, 0.119, 1.057), IRON, 0.023)
            with face_plate((s * 4.023, -7.353, -1.313), (s, 0, 0)):
                striped_bar(O, 0.586, 0.409, 0.033, OCHRE, 3)
            contact((x, -7.342, -1.307), (0.693, 1.282, 1.051), "Span")
    checked("Span")
    motion("Span", "x", [0, 62])
    cycle("Span", "gate")
    equipment()["blink"] = [["Sill0"], ["Sill1"]]


def plane12(points, key="Hull"):
    """Extra collision polygons for curved margins. Rest coordinates."""
    equipment().setdefault("planes", {}).setdefault(key, []).append(
        [godpos(p) for p in points]
    )


def ledge12(edges, inner, c=IRON):
    # Close each end of a rotating deck with a concave, fixed approach.
    for s in sides:
        points = [(x, s * y, 0) for x, y in edges]
        for a, b in zip(points, points[1:]):
            p = [a, b, (b[0], s * inner, 0), (a[0], s * inner, 0)]
            if s < 0:
                p = p[::-1]
            plane12(p)
            poly([(x, y) for x, y, z in p], -0.158, 0.317, c, Z)
        tube([(x, y, 0.0) for x, y, z in points], 0.035, AMBER, n=8)


def swing12():
    edit(
        "Form the canal span to a real turning circle. Fit stationary lips in the approaches, a slewing bearing, lower Warren trusses, four deck lamps and an uninterrupted ring of support rollers."
    )
    length = 14.0
    radius = 6.839
    road12(length, course={"apron": True})
    edge = [(x, sqrt(radius**2 - x * x)) for x in row(25, 0.25)]
    ledge12([(x, y + 0.096) for x, y in edge], 7, LEAD)
    pad12((0, 0, -3.12), 3.747, 3.747, 0.294, DAMP, False)
    turned(
        (0, 0, -2.886),
        [
            (1.836, 0),
            (1.84, 0.186),
            (1.446, 0.316),
            (1.384, 1.121),
            (1.757, 1.221),
            (1.757, 1.328),
        ],
        FOG,
        n=32,
    )
    cyl((0, 0, -1.514), 1.794, 0.197, LEAD, n=30)
    for x, y in circle(14):
        axis = (x, y, 0)
        spindle((1.421 * x, 1.421 * y, -1.291), 0.129, 0.339, GILT, axis)
        spindle((1.561 * x, 1.561 * y, -1.291), 0.074, 0.193, IRON, axis)
    # Contoured deck and independent sill plates. Painted edges stay
    # within the circular cut even with the bridge at right angles.
    with part("Span", (0, 0, -1.129)):
        outline = [(x, -y) for x, y in edge] + edge[::-1]
        poly(outline, -0.106, 0.212, asphalt)
        for (x, y), (v, w) in zip(edge, edge[1:]):
            plane12([(x, -y, 0), (v, -w, 0), (v, w, 0), (x, y, 0)], "Span")
        path = Run(11.961)
        steel_span12(path, RED, deck=False, depth=0.717)
        for s in sides:
            box((s * 2.714, 0, 0.006), (0.106, 12.344, 0.011), IVORY, 0.003)
            tube([(x, s * y, 0) for x, y in edge], 0.028, IVORY, n=8)
        for y in row(5, 2.683):
            box((0, y, 0.006), (0.111, 1.622, 0.011), IVORY, 0.003)
        for x in row(3, 1.333):
            girder((x, -3.089, -0.716), (x, 3.089, -0.716), 0.589, DARK_RED)
        cyl((0, 0, -0.976), 1.729, 0.368, DARK_RED, n=30)
        cyl((0, 0, -1.087), 1.794, 0.112, RED, n=32)
        for x, y in circle(16):
            bolt((1.777 * x, 1.777 * y, -1.088), 0.051, (x, y, 0), WORN)
    motion("Span", "y", [-90, 90])
    cycle("Span", "gate", 1, 0, 90)
    checked("Span")
    contact((0, 0, -2.267), (3.463, 3.463, 1.64), "Hull", "cylinder")


def teeter12():
    edit(
        "Rebuild the wooden seesaw around a single full-width pin. Support the boards on two oak rails, cap both ends in iron, and give the moving bearing a pointer against a fixed yellow tilt scale."
    )
    w = 4.091
    r = road12(9, w, "timber")
    h = -0.458
    for s in sides:
        x = s * 2.414
        pad12((x, 0, -1.896), 0.626, 2.033, 0.215, DAMP, False)
        for u in sides:
            beam((x, 0, h), (x, u * 0.787, -1.701), 0.187, TEAK, 0.02)
            box((x, u * 0.761, -1.632), (0.367, 0.371, 0.171), IRON, 0.024)
            bolt((s * 2.598, u * 0.764, -1.607), 0.059, X, GILT)
        box((x, 0, -1.248), (0.161, 1.154, 0.127), TEAK, 0.018)
        cyl((x, 0, h), 0.242, 0.325, LEAD, X, n=18)
        arc((s * 2.231, 0, h), 0.574, 0.097, OCHRE, -P * 0.155, P * 0.155, X, n=16, k=7)
        for i in range(5):
            a = (i - 2) * 0.173
            tube(
                [
                    (s * 2.231, 0.47 * sin(a), h - 0.47 * cos(a)),
                    (s * 2.231, 0.638 * sin(a), h - 0.638 * cos(a)),
                ],
                0.017,
                IRON,
                n=7,
            )
        for t in sides:
            stick(
                (x, t * 0.294, -0.937),
                (2.231 * s, t * 0.281, -0.958),
                0.059,
                LEAD,
                n=10,
            )
        contact((x, 0, -1.11), (0.357, 1.031, 1.293))
    spindle((0, 0, h), 0.106, 5.279, GILT)
    for s in sides:
        bolt((s * 2.662, 0, h), 0.132, X, IRON)
    with part("Span", (0, 0, h)):
        for s in sides:
            bearing12((s * 1.84, 0, h), 0.222, 0.493, IRON, X, 0.51)
            box((s * 1.736, 0, -0.214), (0.229, 8.791, 0.242), TEAK, 0.023)
            box((s * 0.781, 0, -0.211), (0.161, 8.823, 0.151), TEAK, 0.019)
            for y in [-3.514, -2.127, 2.127, 3.514]:
                box((0, y, -0.276), (3.592, 0.167, 0.119), OAK, 0.016)
            with at((s * 2.081, 0, h), SIDE):
                poly(
                    [
                        (-0.087, -0.121),
                        (-0.044, -0.438),
                        (-0.079, -0.453),
                        (0, -0.597),
                        (0.079, -0.453),
                        (0.043, -0.438),
                        (0.087, -0.121),
                    ],
                    0,
                    0.058,
                    RED,
                )
            for y in [-4.427, 4.427]:
                bolt((s * 1.748, y, 0.001), 0.047, Z, WORN)
        palette = ["Bc77a3f", "Bbc6734", "Bdf9655", "Bce844a", "Bd69756"]
        for i, y in enumerate(row(23, 9 / 23)):
            c = palette[(i * 3 + i // 3) % 5]
            box((0, y, -0.084), (w + 0.071, 0.391, 0.168), c, 0.016)
            for s in sides:
                bolt((s * 1.736, y, -0.002), 0.035, Z, IRON)
        for s in sides:
            for j, y in enumerate(row(9, 0.941)):
                box(
                    (s * 1.997, y, 0.031),
                    (0.186, 0.786, 0.104),
                    RED if j % 2 == 0 else IVORY,
                    0.021,
                )
                for u in (-0.276, 0.276):
                    bolt((s * 1.994, y + u, 0.086), 0.031, Z, ANVIL)
            box((0, 4.419 * s, -0.078), (w + 0.095, 0.15, 0.162), LEAD, 0.021)
            contact((s * 1.997, 0, 0.052), (0.182, 8.372, 0.077), "Span")
        contact((0, 0, -0.156), (w, 8.922, 0.238), "Span")
    motion("Span", "x", [-13, 13])
    cycle("Span", "swing")
    checked("Span")


def tower12(x, y, high, c):
    pad12((x, y, -3.801), 1.619, 1.812, 0.311, DAMP, False)
    press(
        (x, y, 0),
        [
            (-3.566, 1.433, 1.498, 0.097),
            (-0.744, 1.238, 1.303, 0.087),
            (-0.623, 1.387, 1.437, 0.091),
            (-0.367, 1.387, 1.437, 0.091),
        ],
        FOG,
    )
    box((x, y, -0.296), (1.229, 1.393, 0.211), LEAD, 0.037)
    count = 6
    step = (high + 0.227) / count
    for t in sides:
        u = x + t * 0.478
        for d in sides:
            v = y + d * 0.526
            box((u, v, high * 0.5), (0.143, 0.161, high + 0.514), c, 0.024)
            box((u, v, 0.054), (0.188, 0.222, 0.769), WORN, 0.019)
        for i in range(count):
            z = i * step - 0.17
            a = (-1) ** i
            if i != count - 1 or abs(u) > abs(x):
                beam(
                    (u, y + 0.511 * a, z), (u, y - 0.511 * a, z + step), 0.091, c, 0.012
                )
            beam(
                (x + 0.461 * a, y + t * 0.541, z),
                (x - 0.461 * a, y + t * 0.541, z + step),
                0.077,
                BRIDGE,
                0.011,
            )
            if i % 2 == 0:
                box((x, y + t * 0.525, z), (1.007, 0.108, 0.101), c, 0.015)
    box((x, y, high + 0.156), (1.351, 1.517, 0.229), LEAD, 0.034)
    box((x, y, high + 0.273), (1.462, 1.633, 0.096), PALE, 0.019)
    porch_light((x, y, high + 0.314), 0.187, STOP, True)
    contact((x, y, (high - 3.62) * 0.5), (1.235, 1.311, high + 4.113))


def rope12(name, top, base, driver, r=0.032, c=IRON):
    x, y, z = top
    length = z - base
    with part(name, top):
        cyl((x, y, z - length * 0.5), r, length, c, n=9)
    hook = source.model.parts[driver].pos
    if abs(hook.x - x) + abs(hook.y - y) < 0.0001:
        source.model.info.setdefault("falls", []).append(
            dict(driver=driver, cable=name, length=length, offset=base - hook.z)
        )
    else:
        # Shafts feed the two edges of the gate or bridge. Terminate each
        # rope at its own eye so the length follows that anchor in Godot.
        end = name + "Eye"
        with reopen(driver):
            socket(end, (x, y, base))
        source.model.info.setdefault("tethers", []).append(
            dict(part=name, end=end, length=length)
        )


def sheave12(center, r, c=OCHRE, axis=Y):
    with at(center, axes(axis), r):
        lathe(
            O,
            [
                (0.685, -0.161),
                (1.042, -0.16),
                (1.065, -0.113),
                (0.913, -0.084),
                (0.913, 0.084),
                (1.065, 0.113),
                (1.042, 0.16),
                (0.685, 0.161),
            ],
            c,
            n=25,
            closed=True,
        )
        bearing12(O, 0.248, 0.433, c, Z, 0.632)
        for a, b in circle(7):
            stick(
                (0.193 * a, 0.193 * b, 0),
                (0.726 * a, 0.726 * b, 0),
                0.07,
                c,
                0.052,
                n=8,
            )


def lift_bridge12():
    edit(
        "Reeve all four bridge corners over spoked sheaves into travelling counterweights. Shorten and lengthen the rope runs with the deck and hang two independently aimable searchlights from the overhead girders."
    )
    r = road12(12)
    high = 7.966
    wheel = 7.374
    with part("Span", (0, 0, -0.243)):
        steel_span12(r, BRIDGE, end_margin=0.213, steps=9, depth=0.481, lamps=False)
        for s in sides:
            for t in sides:
                box((s * 3.189, t * 5.188, -0.133), (0.759, 0.347, 0.213), LEAD, 0.034)
                spindle((s * 3.46, t * 5.188, 0.052), 0.103, 0.375, AMBER, Z)
    motion("Span", "y", [0, 4.917], "slide")
    cycle("Span", "gate")
    # One shaft at each end carries two independent brake drums.
    for j, t in enumerate(sides):
        y = 5.188 * t
        for v in [-0.304, 0.304]:
            girder((-4.426, y + v, wheel), (4.426, y + v, wheel), 0.445, BRIDGE)
        with face_plate((0, y, wheel), (0, t, 0)):
            striped_bar((0, -0.519, -0.083), 5.928, 0.259, 0.191, OCHRE, 17)
        # Housed lamp rotates about the trunnion pins.
        p = (t * 2.239, y, 6.521)
        for s in sides:
            box((p[0] + s * 0.421, y, 6.933), (0.073, 0.186, 0.648), LEAD, 0.021)
            bearing12((p[0] + s * 0.421, y, 6.521), 0.112, 0.084, LEAD, X, 0.547)
            box((p[0] + s * 0.421, y, 7.232), (0.124, 0.722, 0.136), LEAD, 0.023)
        key = "Search" + str(j)
        with part(key, p):
            spindle(p, 0.055, 1.013, GILT, X)
            with face_plate(p, (0, t, 0)), at(rot=(0.43, 0, 0)):
                disk(O, 0.323, 0.633, OCHRE, b=0.073, n=20)
                lens((0, -0.326, 0), 0.349, DAY)
                for v in [0.089, 0.191]:
                    ring((0, v, 0), 0.321, 0.031, IRON, Y, n=16, k=6)
                signal("Beam" + str(j), (0, -0.679, 0), "ffd886", 3.29, 6.555)
        motion(key, "x", [-37, 37])
        cycle(key, "swing", 1.825, phase=0.512 * j)
        for i, s in enumerate(sides):
            label = str(2 * j + i)
            x = 4.422 * s
            tower12(x, y, high, BRIDGE)
            signal("Top" + label, (x, y, high + 0.828), "ff593a", 1.122, 3.446)
            # Sheave tangent points sit on the lift shoe and suspended ingot.
            p = (3.941 * s, y, wheel)
            disk(p, 0.071, 0.748, LEAD, n=14)
            ring_key = "Wheel" + label
            with part(ring_key, p):
                sheave12(p, 0.481)
            motion(ring_key, "z")
            rope12("Lift" + label, (s * 3.46, y, wheel), 0.213, "Span")
            tube(
                [
                    (s * (3.941 - 0.481 * cos(a)), y, wheel + 0.481 * sin(a))
                    for a in [k * P / 18 for k in range(19)]
                ],
                0.032,
                ANVIL,
                n=8,
            )
            key = "Weight" + label
            point = (x, y, 5.989)
            with part(key, point):
                box(point, (0.536, 0.642, 1.333), LEAD, 0.072)
                for z in [5.569, 6.411]:
                    box((x, y, z), (0.559, 0.671, 0.13), AMBER, 0.014)
                cyl((x, y, 6.663), 0.129, 0.168, IRON, n=13)
            motion(key, "y", [-4.917, 0], "slide")
            rope12("Return" + label, (x, y, wheel), 6.681, key)
            linked("Span", **{key: -1.0, ring_key: -s * 180 / (P * 0.481)})
    equipment()["blink"] = [["Top0", "Top3"], ["Top1", "Top2"]]
    checked("Span", *[f"Weight{j}" for j in range(4)])


def disc12():
    edit(
        "Inset the turntable between two crescent sills. Leave a continuous expansion gap, draw long lane arrows and curb checks, and recess indicator lights and a drive ring below the road plane."
    )
    road12(10.721, course={"apron": True})
    radius = 5.014
    edge = [(x, sqrt(radius * radius - x * x) + 0.102) for x in row(25, 0.25)]
    ledge12(edge, 5.3605, "N988575")
    turned(
        O,
        [(5.128, -1.013), (5.311, -0.961), (5.324, -0.592), (5.133, -0.551)],
        FOG,
        n=64,
    )
    bearing12((0, 0, -0.56), 5.045, 0.124, IRON, Z, 0.886, n=64)
    for s in sides:
        for j in range(-4, 5):
            a = j * 0.179
            x = s * 5.218 * cos(a)
            y = 5.218 * sin(a)
            cyl((x, y, -0.447), 0.061, 0.269, LEAD, n=10)
            porch_light((x, y, -0.327), 0.077, CAUTION if j % 2 == 0 else STOP)
            if j == 0:
                signal(
                    "WheelEdge" + str((s + 1) // 2),
                    (x, y, 0.055),
                    "ff9330",
                    1.129,
                    3.221,
                )
    with part("Span", (0, 0, -0.264)):
        turned(
            O,
            [
                (4.671, -0.492),
                (4.889, -0.46),
                (5.009, -0.366),
                (radius, -0.034),
                (4.992, 0.0),
            ],
            asphalt,
            n=72,
        )
        lathe(
            O,
            [(4.831, -0.407), (5.029, -0.341), (5.033, -0.121), (5.007, -0.091)],
            IRON,
            n=64,
            closed=True,
        )
        for i in range(36):
            with at(rot=(0, 0, i * T / 36)):
                box((5.014, 0, -0.238), (0.064, 0.387, 0.166), OCHRE, 0.014)
                if i % 3 == 1:
                    bolt((5.031, 0.331, -0.224), 0.064, X, LEAD)
        for a in range(72):
            a1 = a * T / 72
            a2 = (a + 1) * T / 72
            p = (4.992 * cos(a1), 4.992 * sin(a1), 0)
            q = (4.992 * cos(a2), 4.992 * sin(a2), 0)
            plane12([O, p, q], "Span")
        # Pigmented chevrons set into the circular road.
        lathe(
            O,
            [(4.823, -0.012), (4.906, -0.009), (4.906, 0.012), (4.823, 0.012)],
            OCHRE,
            n=72,
            closed=True,
        )
        for s in sides:
            box((s * 2.796, 0, 0.001), (0.105, 7.814, 0.016), IVORY, 0.004)
            for y in [1.101, 3.41]:
                box((0, s * y, 0.0), (0.123, 1.669, 0.019), AMBER, 0.004)
            with at((s * 1.407, s * 1.063, 0), rot=(0, 0, P if s < 0 else 0)):
                poly(
                    [
                        (-0.187, -1.023),
                        (0.187, -1.023),
                        (0.187, 0.272),
                        (0.564, 0.272),
                        (0, 1.191),
                        (-0.564, 0.272),
                        (-0.187, 0.272),
                    ],
                    0.003,
                    0.012,
                    IVORY,
                    Z,
                )
            for j in range(-3, 4):
                a = j * 0.201 + (P if s < 0 else 0)
                with at((0, 0, 0.0), rot=(0, 0, a)):
                    poly(
                        [
                            (4.091, -0.216),
                            (4.727, -0.079),
                            (4.727, 0.16),
                            (4.091, 0.021),
                        ],
                        0.003,
                        0.017,
                        OCHRE,
                        Z,
                    )
    motion("Span", "y")
    cycle("Span", "spin")
    checked("Span")
    contact((0, 0, -0.331), (9.984, 9.984, 0.257), "Span", "cylinder")


def shutter12():
    edit(
        "Turn the flood door into an operating sluice. Rib both faces, seal the foot, stencil a water mark on the gate, fit graduated gauges to the piers and take up the lift ropes as it opens."
    )
    c = "317c89"
    l = 6.319
    cap = 7.389
    for s in sides:
        x = 3.673 * s
        pad12((x, 0, -0.429), 1.231, 1.537, 0.419, DAMP, False)
        box((x, 0, 3.673), (0.878, 1.163, 7.407), FOG, 0.081)
        box((x, 0, cap - 1.377), (0.939, 1.223, 0.148), DAMP, 0.034)
        box((x, 0, cap), (0.979, 1.206, 0.281), DAMP, 0.038)
        for t in sides:
            # The steel cap plates bound the moving shoe with a clear slot.
            box((s * 3.195, t * 0.323, 3.443), (0.254, 0.148, 7.182), LEAD, 0.028)
            for z in (0.84, 3.723, 5.916):
                box((s * 3.175, t * 0.331, z), (0.254, 0.194, 0.212), WORN, 0.021)
                bolt((s * 3.175, t * 0.436, z), 0.061, Y, GILT)
            porch_light((x, t * 0.328, cap + 0.137), 0.157, STOP, True)
            with face_plate((s * 3.719, t * 0.576, 2.411), (0, t, 0)):
                flat_panel(O, 0.408, 4.414, 0.059, 0.034, IVORY)
                for j in range(21):
                    z = -2.0 + j * 0.198
                    a = 0.214 if j % 5 == 0 else 0.112
                    box(
                        (0.175 - a * 0.5, -0.032, z),
                        (a, 0.015, 0.033),
                        RED if j >= 15 else MIDNIGHT,
                        0.003,
                    )
                    if j % 5 == 0:
                        digits((-0.093, -0.034, z), str(j // 5), 0.213, MIDNIGHT)
        signal(
            "Beacon" + str((s + 1) // 2),
            (x, -0.322, cap + 0.472),
            "ff462a",
            0.996,
            2.864,
        )
        contact((x, 0, 3.692), (0.941, 1.188, 7.529))
        # Four separate drum cheeks carry the wound and free rope ends.
        x = s * 2.617
        for t in sides:
            box((x + t * 0.306, 0, cap + 0.136), (0.101, 0.683, 0.559), LEAD, 0.022)
        spindle((x, 0, cap + 0.16), 0.066, 0.831, GILT)
        name = "Drum" + str((s + 1) // 2)
        with part(name, (x, 0, cap + 0.16)):
            bearing12((x, 0, cap + 0.16), 0.268, 0.492, IRON, X, 0.281, 20)
            for t in sides:
                bearing12(
                    (x + t * 0.221, 0, cap + 0.16), 0.341, 0.048, OCHRE, X, 0.224, 20
                )
            for dx in [-0.173, -0.087, 0.0, 0.087, 0.173]:
                ring((x + dx, 0, cap + 0.16), 0.272, 0.028, WORN, X, n=19, k=6)
        motion(name, "x")
        linked("Shutter", **{name: -180 / (P * 0.272)})
    for y in [-0.533, 0.533]:
        girder((-3.797, y, cap - 0.194), (3.797, y, cap - 0.194), 0.377, IRON)
        for s in sides:
            beam((s * 3.589, y, 6.281), (s * 2.813, y, cap - 0.179), 0.161, LEAD, 0.017)
        striped_bar((0, y - 0.066, cap - 0.212), 4.811, 0.201, 0.093, OCHRE, 16)
    with part("Shutter", (0, 0, 3.129)):
        box((0, 0, 1.488), (l, 0.158, 2.861), BRIDGE, 0.061)
        box((0, 0, 0.072), (l, 0.268, 0.144), SEAM, 0.014)
        for t in sides:
            for i, z in enumerate(row(8, 0.33)):
                box(
                    (0, t * 0.082, z + 1.502),
                    (l, 0.106, 0.305),
                    c if i % 2 == 0 else "387783",
                    0.034,
                )
            for x in row(4, 1.817):
                box((x, 0.143 * t, 1.508), (0.123, 0.171, 2.81), PALE, 0.019)
                rivets((x, t * 0.232, 0.341), (x, t * 0.232, 2.729), 6, 0.038, Y, LEAD)
            striped_bar(
                (0, 0.121 * t, 2.937), 6.233, 0.191, 0.131, OCHRE, 15, (0, t, 0)
            )
            sign_face(
                (0, 0.153 * t, 1.558), 1.379, 1.178, IRON, (0, t, 0), r=0.126, t=0.109
            )
            box((t * 2.617, -0.124, 3.024), (0.189, 0.423, 0.143), WORN, 0.023)
            bolt((t * 2.617, -0.28, 3.099), 0.063, Z, GILT)
        contact((0, 0, 1.497), (6.272, 0.423, 2.994), "Shutter")
    for s in sides:
        rope12(
            "Hoist" + str((s + 1) // 2),
            (s * 2.617, -0.272, cap + 0.16),
            3.043,
            "Shutter",
        )
    motion("Shutter", "y", [0, 3.841], "slide")
    cycle("Shutter", "gate")
    checked("Shutter", "Drum0", "Drum1")
    equipment()["blink"] = [["Beacon0"], ["Beacon1"]]
    art = Print(IVORY, 238, 210)
    art.rect(MIDNIGHT, 50, 50, 95, 94, 5)
    art.fill(OCHRE, [(9, 13), (50, 89), (91, 13)])
    art.fill(MIDNIGHT, [(16, 19), (50, 78), (84, 19)])
    for y in [25, 36]:
        art.line(IVORY, 4, *[(31 + 3 * j, y + 2.69 * cos(0.96 * j)) for j in range(14)])
    art.fill(ICE, [(43, 55), (50, 69), (57, 55)])
    art.disk(ICE, 50, 53, 7.11, 6.357)


def bollards12():
    edit(
        "Bore five stainless sleeves through the concrete trench. Recess the cap lights, catch rings and hold-down bolts. The tops finish level with the street."
    )
    for i, x in enumerate(row(5, 1.277)):
        # A negative height well at each station, with an actual through bore.
        with at((x, 0, -0.237)):
            outline = list(rim(1.274, 1.024, 0.057))
            hole = [(0.398 * u, 0.398 * v) for u, v in circle(24)]
            cutout(outline, [hole], 0.412, LEAD)
        lathe(
            (x, 0, 0),
            [
                (0.389, -1.517),
                (0.39, -0.079),
                (0.43, -0.058),
                (0.458, -0.037),
                (0.454, -0.007),
                (0.361, 0.0),
                (0.329, -0.01),
                (0.324, -1.517),
            ],
            WORN,
            n=24,
            closed=True,
        )
        for a, b in circle(8):
            bolt((x + 0.411 * a, 0.411 * b, -0.008), 0.037, Z, IRON)
        key = "Post" + str(i)
        with part(key, (x, 0, 0)):
            turned(
                (x, 0, 0),
                [
                    (0.285, -0.212),
                    (0.301, -0.167),
                    (0.285, 0.009),
                    (0.273, 0.259),
                    (0.269, 0.945),
                    (0.243, 1.04),
                ],
                PALE,
                n=24,
            )
            for z in [0.49, 0.813]:
                lathe(
                    (x, 0, z),
                    [(0.255, -0.071), (0.279, -0.063), (0.279, 0.067), (0.254, 0.07)],
                    RED,
                    n=22,
                    closed=True,
                )
            lathe(
                (x, 0, 0),
                [
                    (0.244, 0.908),
                    (0.29, 0.951),
                    (0.287, 1.057),
                    (0.248, 1.091),
                    (0.173, 1.091),
                    (0.176, 0.944),
                ],
                IRON,
                n=24,
                closed=True,
            )
            cyl((x, 0, 1.044), 0.186, 0.074, CAUTION, n=20)
            for a, b in circle(6):
                bolt((x + 0.228 * a, 0.228 * b, 1.092), 0.017, Z, PALE)
            signal("Light" + str(i), (x, 0, 1.226), "ff992a", 0.799, 1.976)
        motion(key, "y", [-1.091, 0], "slide")
        cycle(key, "gate", 1, 0, -1.091, 0.023 * i)
        contact((x, 0, 0.438), (0.579, 0.579, 1.297), key, "cylinder")
        checked(key)
    equipment()["blink"] = [["Light0", "Light2", "Light4"], ["Light1", "Light3"]]


def checkpoint12():
    edit(
        "Space two chevron gates on proper uprights with a clear swing and stop discs. Set a shutter, a ticket window, change tray, rooftop beacons and a blue customs sign into the inspection booth."
    )
    c = "eed5aa"
    red = "ce3c2e"
    y = -0.248
    x0 = -1.147
    x1 = 3.546
    # A single compact booth with its own outside ticket tray.
    x = -2.852
    pad12((x, 0, -0.116), 2.591, 3.414, 0.289, DAMP, False)
    box((x, 0, 1.471), (2.266, 2.881, 2.669), c, 0.124, k=2)
    box((x, 0, 0.353), (2.293, 2.904, 0.214), LEAD, 0.024)
    box((x, 0, 1.143), (2.327, 2.936, 0.129), red, 0.027)
    for s in sides:
        axis = (0, s, 0)
        glazing((x, s * 1.434, 1.987), 1.877, 1.171, IVORY, 0.127, WindCab, axis=axis)
        for u in [-0.301, 0.301]:
            box((x + u, s * 1.503, 1.993), (0.056, 0.057, 1.069), IVORY, 0.009)
        sign_face((x, s * 1.449, 0.751), 1.752, 0.449, navy12, axis)
        for t in sides:
            box((x + t * 1.063, s * 1.401, 1.916), (0.149, 0.164, 1.451), red, 0.029)
        light12((x + s * 0.907, s * 1.427, 2.621), 0.126, DAY, axis)
    box((x, 0, 2.797), (2.516, 3.186, 0.231), red, 0.069, k=2)
    box((x, 0, 2.906), (2.382, 3.107, 0.146), red, 0.052)
    angled = [(x - 0.584, 0.887), (x + 0.562, -0.879)]
    for i, (u, v) in enumerate(angled):
        porch_light((u, v, 2.965), 0.144, CAUTION if i else GO, True)
    flat_panel((x - 0.018, 0, 2.98), 1.098, 1.048, 0.068, 0.086, LEAD, Z)
    for u in row(6, 0.138):
        box((x + u, 0, 3.026), (0.071, 0.851, 0.049), WORN, 0.011)
    with face_plate((x - 1.129, 0, 1.415), LEFT):
        flat_panel(O, 1.149, 2.439, 0.054, 0.113, LEAD)
        glazing((0, -0.037, 0.527), 0.888, 1.033, IVORY)
        ribs((0, -0.024, -0.777), 4, 0.104, 0.769, 0.067, WORN)
        disk((0.382, -0.061, -0.086), 0.09, 0.116, GILT, n=13)
    with face_plate((x + 1.121, 0, 1.896), X):
        glazing(O, 2.446, 1.28, IVORY, 0.089)
        for u in (-0.344, 0.344):
            box((u, -0.064, 0), (0.041, 0.072, 1.179), IVORY, 0.014)
        for u in (-0.824, 0.824):
            ribs((u, -0.073, 0.209), 5, 0.141, 0.751, 0.111, WORN)
        flat_panel((0, -0.058, -0.431), 0.529, 0.239, 0.033, 0.087, SEAM)
        box((0, -0.153, -0.583), (0.629, 0.373, 0.071), LEAD, 0.021)
    for i, (x, s, key) in enumerate([(x0, 1, "GateWest"), (x1, -1, "GateEast")]):
        box((x, y, 0.124), (0.371, 0.379, 0.259), IRON, 0.034)
        cyl((x, y, 0.824), 0.097, 1.577, LEAD, n=14)
        cyl((x, y, 1.531), 0.155, 0.128, LEAD, n=14)
        porch_light((x, y, 1.579), 0.116, STOP)
        signal("Stop" + str(i), (x, y, 1.869), "ff321f", 1.077, 1.93)
        with part(key, (x, y, 0.716)):
            for z in (0.366, 1.311):
                bearing12((x, y, z), 0.164, 0.177, red, Z, 0.616)
                box((x + 1.207 * s, y, z), (2.139, 0.151, 0.109), LEAD, 0.016)
            box((x + 2.211 * s, y, 0.849), (0.117, 0.149, 0.969), red, 0.016)
            for j in range(8):
                box(
                    (x + s * (0.303 + 0.253 * j), y, 0.834),
                    (0.226, 0.091, 0.899),
                    red if j % 2 == 0 else IVORY,
                    0.023,
                )
            for t in sides:
                with face_plate((x + 1.826 * s, y + 0.043 * t, 0.842), (0, t, 0)):
                    disk(O, 0.31, 0.068, IVORY, n=28)
                    disk((0, -0.036, 0), 0.276, 0.032, red, n=24)
                    flat_panel((0, -0.057, 0), 0.439, 0.119, 0.027, 0.021, IVORY)
            contact((x + s * 1.207, y, 0.839), (2.139, 0.157, 1.033), key)
        motion(key, "y", [0, 90] if i == 0 else [-90, 0])
        cycle(key, "gate", 1, 0, s * 90)
        checked(key)
        contact((x, y, 0.781), (0.226, 0.228, 1.556))
    contact((-2.852, 0, 1.439), (2.285, 2.902, 2.878))
    plain_print("CUSTOMS", navy12, IVORY, IVORY, width=362, height=95, h=49)
    equipment()["blink"] = [["Stop0"], ["Stop1"]]


navy12 = "194564"


def chain_gate12():
    edit(
        "Forged links now alternate round a sagging span. Fit a pivot sleeve at the fixed end, a clear latch at the other and a hanging enamel stop disc supported by two separate links."
    )
    a = 2.785
    h = 1.521
    for s in sides:
        x = 3.121 * s
        pad12((x, 0, -0.097), 0.883, 1.054, 0.337, DAMP, False)
        pad12((x, 0, 0.229), 0.792, 0.939, 0.144, FOG, True)
        ballast_stripes((x, 0, 0.357), 0.214, 1.391, OCHRE)
        cyl((x, 0, 0.443), 0.274, 0.177, LEAD, n=16)
        porch_light((x, 0, 1.781), 0.139, CAUTION)
        signal("Cap" + str((s + 1) // 2), (x, 0, 2.092), "ff9b4d", 0.754, 1.703)
        contact((x, 0, 0.938), (0.498, 0.499, 1.883), "Hull", "cylinder")
    for z in (h - 0.152, h + 0.152):
        box((2.948, 0, z), (0.438, 0.193, 0.101), IRON, 0.023)
    spindle((a, 0, h), 0.066, 0.477, GILT, Z)
    box((-2.924, 0, h - 0.158), (0.403, 0.183, 0.078), IRON, 0.013)
    box((-a, 0.091, h), (0.112, 0.061, 0.332), LEAD, 0.016)
    socket("Latch", (-a, 0, h))
    with part("Chain", (a, 0, h)):
        bearing12((a, 0, h), 0.111, 0.161, WORN, Z, 0.646)
        stick((a - 0.084, 0, h), (a - 0.193, 0, h), 0.049, IRON, n=10)
        catenary12(
            (-a + 0.188, 0, h), (a - 0.176, 0, h), 0.689, count=27, rod=0.0215, c=LEAD
        )
        box((-a + 0.071, 0, h), (0.287, 0.103, 0.091), WORN, 0.031)
        bolt((-a + 0.089, -0.051, h), 0.045, F, GILT)
        socket("Catch", (-a, 0, h))
        for s in sides:
            with at((0.211 * s, 0, 0.768), (P * 0.5, 0, 0)):
                gasket(O, 0.106, 0.252, 0.05, 0.022, IRON, Z, n=4, k=7)
        # Red circle with vitreous cream inlay on both sides.
        disk((0, 0, 0.446), 0.423, 0.068, ANVIL, n=28)
        for t in sides:
            with face_plate((0, 0.035 * t, 0.446), (0, t, 0)):
                disk(O, 0.391, 0.037, IVORY, n=28)
                disk((0, -0.026, 0), 0.358, 0.037, RED, n=28)
                flat_panel((0, -0.055, 0), 0.538, 0.133, 0.034, 0.026, IVORY)
        for j, x in enumerate(row(7, 0.769)):
            z = h - 0.689 * (1 - (x / 2.633) ** 2)
            contact((x, 0, z), (0.76, 0.143, 0.341), "Chain")
        contact((0, 0, 0.446), (0.751, 0.176, 0.769), "Chain")
    motion("Chain", "y", [0, 87])
    cycle("Chain", "gate")
    checked("Chain")
