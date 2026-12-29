"""Machine-yard hazards. Coils, shoes and rigid links are part of the assembly."""

from common12 import *
from crossings12 import pad12, light12, striped_bar, rope12, sheave12, DAMP
from railstock12 import guard12
from lifting import ram_between

ENAMEL = "207171"
TOOL = "df6b25"
OIL = "44464c"
INDIGO = "283f56"


def belt_point12(d, l, r):
    d = d % (2 * l + T * r)
    if d < l:
        return (0, d - l * 0.5, r), 0.0
    d -= l
    if d < P * r:
        a = d / r
        return (0, l * 0.5 + r * sin(a), r * cos(a)), -a
    d -= P * r
    if d < l:
        return (0, l * 0.5 - d, -r), -P
    a = (d - l) / r
    return (0, -l * 0.5 - r * sin(a), -r * cos(a)), -P - a


def conveyor12():
    edit(
        "Build a returning aggregate belt, with driven rollers and 26 independently seated rubber cleats. Cant the feed lips outward and give each side a bolted drive plate, a running light and an elevation mark."
    )
    h = 1.767
    tilt = 0.253
    length = 7.362
    r = 0.259
    for s in sides:
        x = s * 1.519
        for y in [-3.231, 0.0, 3.231]:
            high = h + y * tan(tilt)
            pad12((x, y, 0), 0.622, 0.684, 0.203, DAMP)
            box((x, y, high * 0.5), (0.163, 0.192, high), LEAD, 0.029)
            if y < 2:
                beam((x, y, 0.334), (x, y + 2.981, high + 0.427), 0.096, LEAD, 0.02)
            contact((x, y, high * 0.5), (0.219, 0.192, high))
    with at((0, 0, h), (tilt, 0, 0)):
        for i, s in enumerate(sides):
            x = s * 1.438
            y = s * length * 0.5
            box((x, 0, 0), (0.112, length - 0.211, 0.348), TOOL, 0.026)
            box((x, 0, 0.165), (0.153, length + 0.311, 0.061), OCHRE, 0.011)
            box(
                (s * 1.411, 0, 0.397),
                (0.142, length + 0.142, 0.529),
                OCHRE,
                0.029,
                (0, s * 0.172, 0),
            )
            for j, u in enumerate(row(5, 1.638)):
                box(
                    (x + s * 0.037, u, 0.242),
                    (0.181, 0.098, 0.705),
                    LEAD,
                    0.027,
                    (0, s * 0.112, 0),
                )
                bolt((s * 1.564, u, 0.397), 0.045, X, WORN)
                bolt((s * 1.538, u, 0.037), 0.042, X, GILT)
            with face_plate((s * 1.475, 0.732, 0.416), (s, 0, 0)):
                sign_face(O, 1.128, 0.378, IRON)
            porch_light((s * 1.408, 3.319, 0.644), 0.105, CAUTION, True)
            signal("Feed" + str(i), (s * 1.408, 3.319, 0.934), "ff9731", 0.939, 1.96)
            key = "FeedRoller" + str(i)
            # The belt descends around the end rollers; the tow bars
            # advance on the same arc as the roller tyre.
            with part(key, (0, y, 0)):
                spindle((0, y, 0), 0.216, 2.553, LEAD)
                spindle((0, y, 0), 0.065, 3.386, IRON)
                for t in sides:
                    spindle((1.649 * t, y, 0), 0.116, 0.094, PALE)
                    bolt((1.698 * t, y, 0), 0.074, X, IRON)
                    box((1.702 * t, y, 0.048), (0.013, 0.083, 0.017), OCHRE, 0.004)
            motion(key, "x")
            # Two through-bearing housings below the carried run.
            for t in sides:
                bearing12(
                    (s * 1.498, t * length * 0.5, 0), 0.157, 0.164, LEAD, X, 0.465
                )
        for s in sides:
            box((0, 0, s * 0.239), (2.493, length, 0.034), SEAM, 0.007)
            with at((0, s * length * 0.5, 0)):
                sections = [
                    [
                        (-1.246, s * radius * sin(a), radius * cos(a)),
                        (1.246, s * radius * sin(a), radius * cos(a)),
                    ]
                    for radius in [0.256]
                    for a in [j * P / 16 for j in range(17)]
                ]
                surface(sections, SEAM, reverse=s < 0, back=SEAM, thickness=0.029)
        socket("FeedIn", (0, -length * 0.5, 0.316))
        socket("FeedOut", (0, length * 0.5, 0.316))
        n = 26
        circumference = 2 * length + T * r
        cleats = []
        for j in range(n):
            d = (j + 0.29) * circumference / n
            p, rot = belt_point12(d, length, r)
            name = "Cleat%02d" % j
            cleats.append(name)
            with part(name, p), at(p, (rot, 0, 0)):
                box((0, 0, 0.021), (2.344, 0.089, 0.088), "R40454d", 0.017)
                for t in sides:
                    box((1.097 * t, 0, 0.066), (0.088, 0.072, 0.014), OCHRE, 0.003)
        contact((0, 0, 0), (2.783, length + 0.353, 0.517), rotate=(tilt, 0, 0))
        equipment()["belt"] = dict(
            names=cleats,
            length=length,
            radius=r,
            tilt=tilt,
            center=godpos(O),
            phase=0.29,
        )
    plain_print("UP", ANVIL, IVORY, AMBER, width=312, height=102, h=55, text_w=31)
    checked("FeedRoller0", "FeedRoller1")
    linked("FeedRoller0", FeedRoller1=1.0)
    cycle("FeedRoller0", "spin", -2)


def gantry12(w, h, d, c=OCHRE, legs=True):
    for s in sides:
        x = w * s
        pad12((x, 0, 0), 0.821, d, 0.269, DAMP, False)
        box((x, 0, 0.37), (0.621, d - 0.205, 0.247), IRON, 0.039)
        for t in sides:
            y = (d * 0.5 - 0.397) * t
            y1 = 0.476 * t
            # Bent supporting flange and adjustable feet.
            beam((x, y, 0.432), (x, y1, h + 0.077), (0.197, 0.242), c, 0.024)
            box((x, y, 0.534), (0.344, 0.393, 0.169), LEAD, 0.033)
            for a in sides:
                bolt((x + 0.138 * a, y, 0.621), 0.037, Z, GILT)
            box((x, y1, h), (0.352, 0.292, 0.563), tone(c, 0.738), 0.043)
        if legs:
            box((x, 0, h * 0.5), (0.149, d * 0.5, 0.152), c, 0.014)
            beam((x, 0, h * 0.514), (x, 0.568, h - 0.26), 0.077, LEAD, 0.011)
        porch_light((x, 0, h + 0.433), 0.128, CAUTION, True)
        signal("Warn" + str((s + 1) // 2), (x, 0, h + 0.701), "ff8c32", 0.916, 2.918)
        contact((x, 0, h * 0.5), (0.439, d * 0.639, h))
    # Box-section outer members with bolted centre plates.
    for t in sides:
        girder((-w - 0.217, t * 0.389, h), (w + 0.217, t * 0.389, h), 0.531, c)
        for s in sides:
            box((w * s, t * 0.538, h), (0.514, 0.137, 0.524), c, 0.018)
            rivets(
                (s * w - 0.134, t * 0.614, h),
                (s * w + 0.134, t * 0.614, h),
                2,
                0.052,
                Y,
                LEAD,
            )
    for s in sides:
        box((w * s, 0, h + 0.346), (0.741, 1.164, 0.214), LEAD, 0.027)
    contact((0, 0, h), (2 * w + 0.361, 1.044, 0.449))


def magnet12():
    edit(
        "Suspend the salvager from a four-wheel trolley on twin flanged rails. Hinge the cable bridle, rotate the marked lifting bell separately and bring the pickup socket exactly to its steel underside."
    )
    z = 5.864
    span = 4.966
    gantry12(span, z, 3.532, OCHRE, False)
    for s in sides:
        # Crossbars sit above the swaying bell even at its outer limit.
        box((s * span, 0, 4.49), (0.124, 1.389, 0.166), OCHRE, 0.019)
        for t in sides:
            striped_bar(
                (s * span, t * 1.639, 0.387), 0.554, 0.207, 0.121, OCHRE, 3, (0, t, 0)
            )
        with face_plate((s * span, 0, 5.879), (s, 0, 0)):
            box((0, -0.143, 0), (0.921, 0.144, 0.521), OCHRE, 0.032)
            ribs((0, -0.231, 0), 4, 0.092, 0.553, 0.049, LEAD)
    for x in row(11, 0.817):
        for s in sides:
            bolt((x, 0.596 * s, z + 0.243), 0.041, Y, IRON)
    with part("Trolley", (0, 0, z)):
        box((0, 0, z - 0.479), (1.284, 1.458, 0.287), TOOL, 0.049)
        for t in sides:
            box((0, t * 0.694, z - 0.16), (1.347, 0.136, 0.693), TOOL, 0.048)
            for s in sides:
                y = t * 0.617
                x = s * 0.453
                disk((x, y, z - 0.011), 0.174, 0.302, IRON, n=16)
                disk((x, t * 0.798, z - 0.011), 0.128, 0.091, PALE, n=14)
                bolt((x, t * 0.846, z - 0.011), 0.071, Y, IRON)
            box((0, t * 0.176, z - 0.661), (0.346, 0.106, 0.331), LEAD, 0.039)
        p = (0, 0, z - 0.807)
        disk(p, 0.049, 0.561, GILT, n=15)
        with part("Sway", p):
            bearing12(p, 0.138, 0.202, LEAD, Y, 0.399)
            # Elastic buffer and eye are separated from the rotating yoke.
            cyl((0, 0, z - 1.067), 0.074, 0.377, WORN, n=15)
            cyl((0, 0, z - 1.203), 0.158, 0.188, IRON, n=13)
            h = 2.413
            for t in sides:
                for s in sides:
                    a = (s * 0.074, t * 0.073, z - 1.231)
                    b = (s * 0.476, t * 0.353, h + 0.421)
                    stick(a, b, 0.028, ANVIL, n=8)
                    stick(V(a).lerp(V(b), 0.855), b, 0.051, LEAD, n=9)
            box((0, 0, h + 0.431), (1.056, 0.833, 0.131), LEAD, 0.038)
            cyl((0, 0, h + 0.31), 0.157, 0.148, PALE, n=14)
            with part("Magnet", (0, 0, h)):
                turned(
                    (0, 0, h),
                    [
                        (0.683, -0.459),
                        (0.841, -0.397),
                        (0.872, -0.279),
                        (0.762, 0.018),
                        (0.364, 0.176),
                        (0.301, 0.232),
                    ],
                    AMBER,
                    n=28,
                )
                cyl((0, 0, h - 0.425), 0.892, 0.129, IRON, n=28)
                cyl((0, 0, h - 0.487), 0.757, 0.048, WORN, n=28)
                ring((0, 0, h - 0.399), 0.876, 0.027, PALE, n=26, k=6)
                for j in range(14):
                    with at((0, 0, h), rot=(0, 0, j * T / 14)):
                        with at((0.827, 0, -0.142), (0, -0.341, 0)):
                            box(O, (0.04, 0.151, 0.302), ANVIL, 0.011, (-0.361, 0, 0))
                socket("Grab", (0, 0, h - 0.511))
                contact((0, 0, h - 0.166), (1.687, 1.687, 0.657), "Magnet", "cylinder")
        contact((0, 0, z - 0.301), (1.279, 1.417, 0.631), "Trolley")
    for t in sides:
        box((3.846 * t, t * 0.541, z), (1.351, 0.161, 0.441), LEAD, 0.027)
        sign_face((3.846 * t, t * 0.617, z), 1.286, 0.372, IRON, (0, t, 0))
    checked("Trolley")
    plain_print("LIFT 4T", ANVIL, IVORY, AMBER, width=347, height=91)
    motion("Trolley", "x", [-2.372, 2.372], "slide")
    motion("Sway", "z", [-36, 36])
    motion("Magnet", "y")
    cycle("Trolley", "swing")
    cycle("Sway", "swing", 2, phase=0.211)
    cycle("Magnet", "spin", 0.5)


def cutter_disc12(r, depth, phase, side, c):
    # Five hooked edges per cutter, ground to a narrower tip.
    pts = []
    for j in range(5):
        for v, rr in [
            (0, 0.674),
            (0.239, 0.709),
            (0.589, 0.957),
            (0.719, 1),
            (0.657, 0.804),
            (0.853, 0.681),
        ]:
            a = phase + (j + v) * T / 5
            pts.append((rr * r * cos(a), side * rr * r * sin(a)))
    if side < 0:
        pts.reverse()
    poly(pts, 0, depth, c, Z)
    cyl(O, r * 0.547, depth + 0.021, LEAD, n=17, b=0.014)
    for a, b in circle(4):
        for s in sides:
            bolt(
                (r * 0.443 * a, r * 0.443 * b, s * (depth * 0.5 + 0.009)),
                0.028,
                Z,
                PALE,
            )


def shear12():
    edit(
        "Open the shear throat all the way to a collection drawer. Stagger ten hooked cutters on parallel spindles and gear the rolls inwards. Add rolled feed chutes, guarded drives and a red stop switch."
    )
    pad12((0, 0, 0), 3.649, 3.269, 0.247, DAMP)
    press(
        O,
        [
            (0.168, 3.383, 2.822, 0.091),
            (0.272, 3.389, 2.841, 0.081),
            (0.539, 3.328, 2.798, 0.068),
        ],
        IRON,
        n=3,
    )
    # Bottom drawer has an open recess. The four corner members
    # rise independently so that the gap below the cutters reads clearly.
    press(
        O,
        [
            (0.474, 2.564, 2.379, 0.071),
            (1.156, 2.673, 2.445, 0.085),
            (1.201, 2.661, 2.436, 0.071),
            (1.214, 2.429, 2.194, 0.06),
            (0.643, 2.35, 2.156, 0.051),
        ],
        LEAD,
        n=3,
    )
    box((0, -1.184, 0.871), (2.416, 0.109, 0.518), INDIGO, 0.051)
    for x in (-0.641, 0.641):
        tube(
            [
                (x - 0.184, -1.227, 0.866),
                (x - 0.146, -1.34, 0.866),
                (x + 0.146, -1.34, 0.866),
                (x + 0.184, -1.227, 0.866),
            ],
            0.037,
            PALE,
            n=9,
        )
    z = 2.393
    for i, s in enumerate(sides):
        x = 1.391 * s
        for t in sides:
            box((x, t * 0.893, 1.181), (0.29, 0.294, 1.462), TOOL, 0.052)
            box((x, t * 0.893, 0.69), (0.309, 0.318, 0.292), LEAD, 0.047)
        box((x, 0, 1.713), (0.336, 2.468, 0.346), TOOL, 0.039)
        box((x, 0, 3.056), (0.346, 2.471, 0.459), TOOL, 0.051)
        for y in (-0.985, 0, 0.985):
            box((x, y, 2.362), (0.308, 0.493, 1.091), TOOL, 0.041)
        # Hollow brass journals fit in the gaps between the posts.
        for t in sides:
            y = t * 0.501
            bearing12((x + s * 0.078, y, z), 0.437, 0.532, TOOL, X, 0.23)
            bearing12((x + s * 0.256, y, z), 0.299, 0.287, LEAD, X, 0.343)
            for a, b in circle(6):
                bolt((s * 1.798, y + 0.213 * a, z + 0.213 * b), 0.043, X, WORN)
        with at((0, 1.216 * s, 3.359), rot=(-s * 0.441, 0, 0)):
            box(O, (3.198, 0.127, 0.881), TOOL, 0.041)
            cyl((0, 0, 0.418), 0.098, 3.212, OCHRE, X, n=11)
        striped_bar((0, s * 1.232, 1.738), 3.067, 0.329, 0.124, OCHRE, 11, (0, s, 0))
        box((x, 0, 3.393), (0.244, 2.652, 0.439), TOOL, 0.032)
        for t in sides:
            box((x, t * 0.866, 3.597), (0.291, 0.223, 0.144), LEAD, 0.018)
        key = "Roll" + str(i)
        y = s * 0.501
        with part(key, (0, y, z)):
            spindle((0, y, z), 0.089, 3.738, IRON)
            spindle((0, y, z), 0.202, 2.389, LEAD)
            for t in sides:
                bolt((t * 1.886, y, z), 0.077, X, GILT)
            with at((0, y, z), SIDE):
                for j in range(5):
                    u = (j - 2) * 0.463 + s * 0.116
                    with at((0, 0, u)):
                        cutter_disc12(
                            0.637, 0.184, j * 0.313, s, PALE if j % 2 == 0 else WORN
                        )
        motion(key, "x")
        checked(key)
        contact((0, y, z), (2.496, 1.109, 1.128), key)
        contact((x, 0, 1.914), (0.353, 2.464, 3.579))
    # Stop box outside the feed path.
    box((1.342, -1.307, 1.369), (0.379, 0.266, 0.477), AMBER, 0.051)
    lens((1.341, -1.431, 1.477), 0.102, GO)
    disk((1.341, -1.469, 1.282), 0.107, 0.149, RED, n=13)
    linked("Roll0", Roll1=-1.0)
    cycle("Roll0", "spin", -1.5)
    contact((0, 0, 0.744), (3.097, 2.587, 1.343))


def skip12():
    edit(
        "Hollow the ore skip into a real scoop with a rolled discharge lip. Pin the side cheeks to trestles, brace the load bed and put a five-spoke wheel on the trunnion. Keep Spill on the raised lip."
    )
    h = 2.381
    c = OCHRE
    for s in sides:
        x = 1.747 * s
        pad12((x, 0, 0), 0.719, 3.331, 0.318, DAMP, False)
        for t in sides:
            beam(
                (x, t * 1.206, 0.279),
                (x, t * 0.124, h - 0.211),
                (0.256, 0.296),
                IRON,
                0.022,
            )
            box((x, 1.199 * t, 0.354), (0.436, 0.44, 0.144), LEAD, 0.021)
            for a in sides:
                bolt((x + 0.159 * a, t * 1.199, 0.434), 0.047, Z, GILT)
        bearing12((x, 0, h), 0.342, 0.391, LEAD, X, 0.442, n=18)
        box((x, 0, h - 0.316), (0.311, 0.621, 0.214), LEAD, 0.024)
        with face_plate((s * 1.871, -0.092, 1.363), (s, 0, 0)):
            striped_bar(O, 1.163, 0.289, 0.117, OCHRE, 5)
        contact((x, 0, 1.211), (0.336, 1.711, 2.431))
    with part("Skip", (0, 0, h)):
        # The side plates are separate from the bent U-shaped trough.
        width = 2.471
        path = [
            (-1.344, 3.537),
            (-0.901, 1.636),
            (-0.751, 1.409),
            (-0.536, 1.337),
            (0.627, 1.337),
            (0.881, 1.469),
            (0.984, 1.631),
            (1.292, 3.463),
        ]
        strip([(0, y, z) for y, z in path], width, 0.128, c, X)
        for y, z in [(-1.36, 3.536), (1.288, 3.454)]:
            cyl((0, y, z), 0.107, 2.766, LEAD, X, n=14)
        for i, s in enumerate(sides):
            x = s * 1.239
            with at((x, 0, 0), SIDE):
                poly(path, 0, 0.154, TOOL)
            for t in sides:
                y = t * 1.197
                z = 3.397 - 0.053 * t
                beam(
                    (x + s * 0.097, y, z),
                    (s * 1.337, 0.659 * t, 1.444),
                    0.112,
                    RED,
                    0.014,
                )
            beam((s * 1.334, 0, h - 0.231), (s * 1.334, 0, 3.436), 0.122, RED, 0.014)
            spindle((s * 1.57, 0, h), 0.139, 1.051, IRON)
            spindle((s * 1.399, 0, h), 0.357, 0.192, LEAD)
            for y, z in [
                (-0.599, 1.611),
                (0.599, 1.611),
                (-1.11, 3.391),
                (1.061, 3.391),
            ]:
                bolt((s * 1.323, y, z), 0.057, X, WORN)
            spindle((s * 2.016, 0, h), 0.196, 0.105, GILT)
            bolt((s * 2.086, 0, h), 0.098, X, IRON)
        handwheel12((2.169, 0, h), 0.476, X, RED)
        # Reinforced underside and stamped quarry plate.
        for x in [-0.771, 0.771]:
            for a, b in zip(path, path[1:]):
                beam((x, a[0], a[1]), (x, b[0], b[1]), 0.176, TOOL, 0.022)
        with at((0, -1.205, 2.584), rot=(0.229, 0, 0)):
            sign_face(O, 1.092, 0.476, IRON)
        socket("Spill", (0, -1.398, 3.603))
        socket("Bin", (0, 0, 1.438))
        contact((0, 0, 1.447), (2.377, 1.628, 0.166), "Skip")
        for t in sides:
            contact(
                (0, t * 1.087, 2.429),
                (2.431, 0.166, 1.981),
                "Skip",
                rotate=(-t * 0.19, 0, 0),
            )
            contact((1.231 * t, 0, 2.393), (0.151, 1.92, 1.988), "Skip")
    plain_print("ORE", ANVIL, IVORY, c, width=256, height=109)
    motion("Skip", "x", [0, 116])
    cycle("Skip", "gate")
    checked("Skip")


def stamp12():
    edit(
        "Separate the stamping dies from the press bed and bridge. Slide plated rams in two bored cylinders, reinforce the red casting and give the operator a stop box and a safe, striped face to read the stroke."
    )
    h = 4.387
    c = "bf3326"
    pad12((0, 0, -0.044), 5.509, 3.489, 0.196, DAMP, False)
    # Split bridge leaves a straight channel for the two pistons.
    for s in sides:
        x = 2.223 * s
        box((x, 0, 0.446), (0.794, 3.222, 0.631), IRON, 0.078)
        for t in sides:
            beam(
                (x, t * 1.267, 0.544),
                (x, t * 0.716, h + 0.007),
                (0.341, 0.346),
                c,
                0.036,
            )
            box((x, t * 1.233, 0.849), (0.491, 0.517, 0.322), LEAD, 0.042)
            for u in sides:
                bolt((x + 0.163 * u, t * 1.269, 1.019), 0.059, Z, GILT)
            box((2.011 * s, t * 1.18, 1.296), (0.128, 0.203, 0.446), DARK_RED, 0.022)
        box((x, 0, 2.697), (0.276, 2.116, 0.239), c, 0.029)
        post = 0.946 * s
        bearing12((post, 0, 4.751), 0.483, 2.457, LEAD, Z, 0.556, n=20)
        for z in [3.572, 3.904, 4.928, 5.814]:
            bearing12((post, 0, z), 0.543, 0.116, c, Z, 0.51, n=18)
        cyl((post, 0, 5.968), 0.491, 0.147, LEAD, b=0.029, n=17)
        for u, v in circle(6):
            bolt((post + u * 0.357, v * 0.357, 6.049), 0.049, Z, PALE)
        tube(
            [
                (post, 0.383, 5.414),
                (post, 0.866, 5.414),
                (post, 0.985, 5.312),
                (post, 0.985, 4.454),
            ],
            0.063,
            ANVIL,
            n=8,
        )
        box((0, 0.794 * s, h), (5.166, 0.632, 0.791), c, 0.083, k=2)
        box((0, 0.797 * s, h + 0.451), (5.392, 0.689, 0.17), RED, 0.029)
        box((x, 0, h + 0.014), (0.461, 1.897, 0.826), c, 0.062)
        if s > 0:
            box((0, 0, h + 0.068), (0.588, 1.281, 0.683), DARK_RED, 0.043)
        sign_face((0, 1.108 * s, h), 1.427, 0.469, DARK_RED, (0, s, 0))
        porch_light((x, s * 0.815, h + 0.527), 0.161, STOP, True)
        signal(
            "Cut" + str((s + 1) // 2), (x, s * 0.815, h + 0.964), "ff4824", 1.23, 2.748
        )
        contact((x, 0, 2.689), (0.478, 2.143, 4.129))
    box((0, 0, 0.367), (4.031, 2.907, 0.405), LEAD, 0.067)
    for y in row(7, 0.361):
        box((0, y, 0.619), (3.72, 0.322, 0.132), WORN, 0.026)
    # Round stamping bolster and mating punch.
    cyl((0, 0, 0.708), 1.029, 0.114, IRON, n=24)
    bearing12((0, 0, 0.782), 0.885, 0.133, PALE, Z, 0.712, n=24)
    for t in sides:
        for s in sides:
            box((s * 1.451, t * 0.912, 0.737), (0.299, 0.29, 0.143), LEAD, 0.027)
            bolt((s * 1.438, t * 0.927, 0.813), 0.081, Z, PALE)
    with part("Stamp", (0, 0, 2.968)):
        box((0, 0, 2.653), (3.67, 2.329, 0.508), LEAD, 0.053, k=2)
        for s in sides:
            cyl((0.946 * s, 0, 2.876), 0.391, 0.211, LEAD, b=0.027, n=18)
            cyl((0.946 * s, 0, 4.056), 0.237, 2.322, PALE, n=18)
            striped_bar(
                (0, s * 1.167, 2.647), 3.494, 0.381, 0.061, OCHRE, 12, (0, s, 0)
            )
        turned(
            (0, 0, 2.169),
            [
                (0.552, 0),
                (0.594, 0.036),
                (0.599, 0.172),
                (0.817, 0.196),
                (0.869, 0.229),
                (0.864, 0.305),
            ],
            PALE,
            n=24,
        )
        contact((0, 0, 2.651), (3.644, 2.294, 0.512), "Stamp")
        contact((0, 0, 2.324), (1.311, 1.311, 0.304), "Stamp", "cylinder")
    motion("Stamp", "y", [-1.352, 0.487], "slide")
    cycle("Stamp", "press", 1, 0.487, -1.352)
    checked("Stamp")
    box((2.161, -1.219, 2.091), (0.548, 0.33, 0.81), OCHRE, 0.067)
    for z in (2.164, 2.36):
        lens((2.15, -1.381, z), 0.086, GO if z > 2.2 else CAUTION)
    disk((2.147, -1.437, 1.886), 0.154, 0.194, RED, n=16)
    plain_print("40 TON", DARK_RED, IVORY, IVORY, h=52, width=261, height=91)
    contact((0, 0, 0.387), (5.167, 3.132, 0.725))
    contact((0, 0, 4.43), (5.143, 2.16, 0.913))
    equipment()["blink"] = [["Cut0"], ["Cut1"]]


def waterwheel12():
    edit(
        "Open up the rim of the mill wheel. Cant sixteen individual buckets between two oak tyres, carry the spokes back to an iron hub and protect the pivot between stone trestles with greased bronze bearings."
    )
    h = 2.71
    for s in sides:
        x = 1.512 * s
        pad12((x, 0, -0.063), 0.736, 3.719, 0.354, DAMP, False)
        for t in sides:
            beam((x, t * 1.431, 0.254), (x, t * 0.134, h - 0.268), 0.203, TEAK, 0.026)
            box((x, t * 1.459, 0.369), (0.371, 0.411, 0.212), LEAD, 0.022)
        box((x, 0, 1.547), (0.151, 1.988, 0.163), TEAK, 0.017)
        box((x, 0, h - 0.262), (0.416, 1.113, 0.178), TEAK, 0.022)
        bearing12((x, 0, h), 0.279, 0.487, GILT, X, 0.571)
        for t in sides:
            bolt((s * 1.752, t * 0.111, h + 0.145), 0.031, X, IRON)
        contact((x, 0, 1.382), (0.352, 1.314, 2.626))
    with part("Runner", (0, 0, h)):
        spindle((0, 0, h), 0.142, 3.783, LEAD)
        spindle((0, 0, h), 0.339, 2.334, TEAK)
        for s in sides:
            spindle((s * 1.131, 0, h), 0.427, 0.196, IRON)
            spindle((s * 1.837, 0, h), 0.233, 0.097, LEAD)
            bolt((s * 1.902, 0, h), 0.119, X, COPPER)
            x = s * 0.897
            lathe(
                (x, 0, h),
                [
                    (1.863, -0.127),
                    (2.158, -0.127),
                    (2.188, -0.084),
                    (2.183, 0.087),
                    (2.157, 0.127),
                    (1.839, 0.127),
                    (1.81, 0.099),
                    (1.816, -0.093),
                ],
                TEAK,
                n=40,
                axis=X,
                closed=True,
            )
            ring((x + s * 0.121, 0, h), 2.085, 0.044, IRON, X, n=40, k=6)
            ring((x + s * 0.121, 0, h), 1.899, 0.033, COPPER, X, n=40, k=6)
            for i, (u, v) in enumerate(circle(8)):
                a = (x, 0.193 * u, h + 0.193 * v)
                b = (x, 1.908 * u, h + 1.908 * v)
                beam(a, b, 0.198, "B945332" if i % 2 else OAK, 0.024)
                bolt((s * 1.238, 0.317 * u, h + 0.317 * v), 0.049, X, GILT)
                p = (x, 1.277 * u, h + 1.277 * v)
                for d in sides:
                    q = (x, 1.776 * u - 0.454 * d * v, h + 1.776 * v + 0.454 * d * u)
                    beam(p, q, 0.104, TEAK, 0.014)
        for i in range(16):
            with at((0, 0, h), rot=(i * T / 16, 0, 0)):
                box(
                    (0, -0.167, 2.164),
                    (2.201, 0.138, 0.747),
                    ["Bbc713b", "Bad6231", "Bc07c47"][i % 3],
                    0.023,
                    (0.331, 0, 0),
                )
                box((0, -0.226, 2.497), (2.233, 0.144, 0.093), TEAK, 0.018)
                box((0, 0.051, 1.963), (1.858, 0.413, 0.093), TEAK, 0.016)
                for s in sides:
                    box(
                        (0.882 * s, -0.051, 2.302),
                        (0.134, 0.129, 0.246),
                        LEAD,
                        0.023,
                        (0.347, 0, 0),
                    )
                    bolt((1.034 * s, -0.058, 2.016), 0.061, X, PALE)
            contact(
                (
                    0,
                    -0.168 * cos(i * T / 16) - 2.235 * sin(i * T / 16),
                    h - 0.168 * sin(i * T / 16) + 2.235 * cos(i * T / 16),
                ),
                (2.181, 0.245, 0.591),
                "Runner",
                rotate=(i * T / 16, 0, 0),
            )
        contact((0, 0, h), (1.741, 0.686, 0.677), "Runner")
    motion("Runner", "x")
    cycle("Runner", "spin")
    checked("Runner")


def pipe12():
    edit(
        "Roll the pipe cradle on four steel tyres. Take the wheels to the stops by their running radius, support a hollow belled pipe on smaller geared rollers and turn an orange index ring on the front flange."
    )
    y = 1.497
    z = 0.396
    h = 1.955
    for s in sides:
        box((0, y * s, 0.057), (7.658, 0.301, 0.118), LEAD, 0.021)
        box((0, y * s, 0.162), (7.624, 0.169, 0.103), PALE, 0.019)
        for t in sides:
            x = 3.69 * t
            box((x, y * s, 0.57), (0.26, 0.418, 1.14), TOOL, 0.049)
            box((x, y * s, 0.703), (0.314, 0.266, 0.384), IRON, 0.036)
            porch_light((x, y * s, 1.132), 0.091, CAUTION)
            signal(
                "Trip" + str(s + 1) + str(t + 1),
                (x, y * s, 1.337),
                "ff901f",
                0.731,
                1.38,
            )
            contact((x, y * s, 0.548), (0.27, 0.401, 1.143))
        for x in row(9, 0.798):
            for u in sides:
                bolt((x, u * 0.119 + s * y, 0.119), 0.026, Z, GILT)
    with part("Dolly", (0, 0, 0)):
        box((0, 0, 0.661), (2.513, 3.863, 0.153), IRON, 0.039)
        for s in sides:
            for t in sides:
                p = (s * 0.908, t * y, z)
                name = "Wheel" + str(s + 1) + str(t + 1)
                box((s * 0.908, t * 1.318, 0.511), (0.184, 0.09, 0.274), LEAD, 0.016)
                disk((s * 0.908, t * 1.394, z), 0.049, 0.491, IRON, n=12)
                with part(name, p):
                    bearing12(p, 0.181, 0.231, WORN, Y, 0.316, n=18)
                    for a, b in circle(5):
                        bolt(
                            (p[0] + 0.131 * a, t * 1.616, z + 0.131 * b), 0.027, Y, IRON
                        )
                motion(name, "z")
                linked("Dolly", **{name: -180 / (P * 0.181)})
                k = "Support" + str(s + 1) + str(t + 1)
                p = (s * 0.809, t * 0.781, h - 0.811)
                box((s * 0.874, t * 0.781, 0.851), (0.319, 0.604, 0.297), OCHRE, 0.024)
                for u in sides:
                    box(
                        (p[0] + 0.023 * s, p[1] + u * 0.251, 1.062),
                        (0.124, 0.051, 0.204),
                        OCHRE,
                        0.013,
                    )
                disk(p, 0.038, 0.618, IRON, n=12)
                with part(k, p):
                    bearing12(p, 0.124, 0.427, LEAD, Y, 0.356, n=24)
                motion(k, "z")
                linked("Pipe", **{k: -1.022 / 0.124})
            with face_plate((s * 1.253, 0, 0.641), (s, 0, 0)):
                striped_bar(O, 3.591, 0.143, 0.058, OCHRE, 12)
        with part("Pipe", (0, 0, h)):
            # Rolled bead, cast socket, throat and the worn inner edge.
            lathe(
                (0, 0, h),
                [
                    (0.836, -2.454),
                    (1.081, -2.454),
                    (1.138, -2.401),
                    (1.133, -2.069),
                    (1.019, -1.851),
                    (1.02, 2.209),
                    (0.954, 2.354),
                    (0.912, 2.411),
                    (0.839, 2.414),
                    (0.781, 2.361),
                    (0.772, -1.938),
                    (0.826, -2.053),
                ],
                "Nbea28d",
                n=36,
                axis=Y,
                closed=True,
            )
            for v in [-1.533, 1.563]:
                lathe(
                    (0, v, h),
                    [(0.999, -0.086), (1.064, -0.067), (1.067, 0.067), (0.996, 0.09)],
                    LEAD,
                    n=28,
                    axis=Y,
                    closed=True,
                )
                for x, z0 in circle(10):
                    bolt((x * 1.07, v, h + z0 * 1.07), 0.039, (x, 0, z0), GILT)
            ring((0, -2.454, h), 1.004, 0.031, LACQUER, Y, n=30, k=6)
            for j in range(8):
                with at((0, -2.454, h), rot=(0.0, j * P / 4, 0.0)):
                    box((0, 0, 0.978), (0.071, 0.049, 0.148), LACQUER, 0.011)
            for i in range(10):
                a = i * T / 10
                contact(
                    (0.897 * cos(a), 0, h + 0.897 * sin(a)),
                    (0.198, 4.737, 0.548),
                    "Pipe",
                    rotate=(0, 0, a),
                )
        contact((0, 0, 0.616), (2.478, 3.786, 0.231), "Dolly")
    motion("Dolly", "x", [-2.176, 2.176], "slide")
    motion("Pipe", "z")
    cycle("Dolly", "swing")
    cycle("Pipe", "spin")
    checked("Dolly")


def mine_cage12():
    edit(
        "Give the mine cage a travelling threshold, hinged ramp, caged rear wall and live lead rope over a flanged head sheave. Fit the opposite shaft with a descending counterweight and line up the deck socket."
    )
    z = 7.462
    # Open shafts at both sides of the lift.
    for s in sides:
        x = 2.172 * s
        pad12((x, 0, -0.088), 1.211, 2.528, 0.218, DAMP, False)
        for t in sides:
            for u in sides:
                box(
                    (x + t * 0.439, 0.886 * u, z * 0.5),
                    (0.127, 0.152, z + 0.138),
                    IRON,
                    0.016,
                )
                box(
                    (x + t * 0.44, 0.887 * u, 0.283), (0.289, 0.258, 0.218), LEAD, 0.025
                )
            for j in range(6):
                a = 0.843 * (-1) ** j
                h = 0.311 + j * 1.161
                beam(
                    (x + t * 0.439, a, h),
                    (x + t * 0.439, -a, h + 1.161),
                    0.085,
                    LEAD,
                    0.01,
                )
                box((x + t * 0.439, 0, h), (0.097, 1.879, 0.123), LEAD, 0.016)
                box((x, 0.887 * t, h), (0.923, 0.142, 0.109), IRON, 0.013)
        for t in sides:
            box((x, t * 0.693, z + 0.019), (1.142, 0.679, 0.212), OCHRE, 0.021)
        porch_light((x, 0.559, z + 0.117), 0.137, CAUTION)
        signal(
            "Hoist" + str((s + 1) // 2), (x, 0.559, z + 0.481), "ff9345", 0.881, 2.484
        )
        contact((x, 0, z * 0.5), (1.007, 1.953, z))
    # The head wheel axle sits in bearings on either side of the cable plane.
    for s in sides:
        girder((-2.572, s * 0.321, z), (2.617, s * 0.321, z), 0.29, OCHRE)
        box((0.46, s * 0.321, z), (0.353, 0.194, 0.571), LEAD, 0.043)
        striped_bar((-0.731, s * 0.528, z), 1.832, 0.239, 0.159, OCHRE, 8, (0, s, 0))
    disk((0.461, 0, z), 0.055, 1.097, PALE, n=15)
    socket("Sheave", (0, 0, z))
    with part("HeadWheel", (0.461, 0, z)):
        sheave12((0.461, 0, z), 0.461, c=LEAD)
    motion("HeadWheel", "z")
    linked(
        "Cage",
        HeadWheel=-180 / (P * 0.461),
        ReturnWheel=-180 / (P * 0.461),
        Counterweight=-1.0,
    )
    p = (1.711, 0, z)
    with part("ReturnWheel", p):
        sheave12(p, 0.461, c=LEAD)
    motion("ReturnWheel", "z")
    disk(p, 0.055, 1.097, PALE, n=15)
    # The free rope runs over both sheaves before turning down the return shaft.
    tube(
        [
            (u - 0.461 * cos(i * P / 16), 0, z + 0.461 * sin(i * P / 16))
            for u, ns in ((0.461, range(9)), (1.711, range(8, 17)))
            for i in ns
        ],
        0.028,
        IRON,
        n=8,
    )
    with part("Cage", (0, 0, 0.271)):
        box((0, 0, 0.269), (3.171, 2.317, 0.231), LEAD, 0.042)
        for x in row(13, 0.237):
            box((x, 0, 0.347), (0.231, 2.222, 0.081), OAK, 0.008)
        for s in sides:
            for t in sides:
                x = s * 1.453
                box((x, t * 1.037, 1.949), (0.131, 0.125, 3.223), IRON, 0.012)
                beam((x, t * 1.033, 3.467), (0, 0, 3.721), 0.082, PALE, 0.011)
            # A fixed safety rail and expanded mesh screen on each side.
            for u in row(9, 0.201):
                box((1.447 * s, u, 1.426), (0.044, 0.044, 2.051), WORN, 0.006)
            for h in [0.477, 1.377, 2.426]:
                box((1.448 * s, 0, h), (0.102, 2.131, 0.093), OCHRE, 0.009)
            box((s * 1.529, 0, 3.481), (0.141, 2.186, 0.122), LEAD, 0.013)
            contact((1.448 * s, 0, 1.529), (0.147, 2.123, 2.292), "Cage")
        for x in row(13, 0.211):
            box((x, 1.044, 1.423), (0.052, 0.052, 2.078), WORN, 0.008)
        for h in [0.477, 1.377, 2.426]:
            box((0, 1.046, h), (2.856, 0.086, 0.11), OCHRE, 0.013)
        box((0, 0, 3.449), (3.197, 2.279, 0.124), TOOL, 0.047)
        cyl((0, 0, 3.638), 0.132, 0.144, LEAD, n=14)
        socket("Deck", (0, 0, 0.387))
        socket("Cable", (0, 0, 3.711))
        p = (0, -1.259, 0.439)
        spindle(p, 0.039, 2.929, IRON)
        for s in sides:
            box((s * 1.422, -1.165, 0.434), (0.163, 0.268, 0.103), IRON, 0.013)
        with part("Gate", p):
            bearing12(p, 0.093, 2.546, LEAD, X, 0.499)
            for x in row(11, 0.237):
                box((x, -1.259, 1.029), (0.083, 0.079, 1.064), WORN, 0.011)
            for z0 in [0.568, 1.585]:
                box((0, -1.256, z0), (2.549, 0.094, 0.122), LEAD, 0.01)
            striped_bar((0, -1.31, 1.551), 2.532, 0.139, 0.06, OCHRE, 10)
            contact((0, -1.272, 1.064), (2.522, 0.127, 1.139), "Gate")
        contact((0, 0, 0.268), (3.135, 2.31, 0.238), "Cage")
        contact((0, 0, 3.454), (3.154, 2.271, 0.101), "Cage")
        contact((0, 1.054, 1.449), (2.92, 0.131, 1.989), "Cage")
    motion("Cage", "y", [0, 3.168], "slide")
    motion("Gate", "x", [0, 90])
    with part("LiftCable", (0, 0, z)):
        cyl((0, 0, (3.711 + z) * 0.5), 0.028, z - 3.711, IRON, n=9)
    note(tethers=[dict(part="LiftCable", end="Cable", length=3.751)])
    with part("Counterweight", (2.172, 0, 6.194)):
        box((2.172, 0, 6.113), (0.429, 0.547, 0.891), LEAD, 0.057)
        box((2.172, 0, 6.372), (0.448, 0.564, 0.119), OCHRE, 0.021)
    motion("Counterweight", "y", [-3.168, 0], "slide")
    rope12("Return", (2.172, 0, z), 6.532, "Counterweight", 0.028)
    cycle("Cage", "gate")
    cycle("Gate", "unload")
    checked("Cage", "Counterweight")


def wash_fringe12(p, n, step, axis, degrees=0):
    """Petalled fabric bundles in alternating heights and a slow spiral."""
    with at(p, axes(axis)):
        length = n * step
        cyl((0, 0, 0), 0.184, length + 0.151, PALE, n=15)
        for j, z in enumerate(row(n, step)):
            hue = ("18608c", "3b9bc4", "49b7c8", "438ab5")[j % 4]
            turned(
                (0, 0, z),
                [
                    (0.387, -0.48 * step),
                    (0.435, -0.126 * step),
                    (0.394, 0.346 * step),
                    (0.314, 0.502 * step),
                ],
                hue,
                n=14,
            )
            for i in range(14):
                with at((0, 0, z), rot=(0, 0, i * T / 14 + j * 0.193 + degrees)):
                    # Thick overlapping cloth tongues with shaded folded tips.
                    shade = tone(hue, 1 + 0.149 * sin(i * 1.876 + j * 0.32))
                    rows = []
                    for x, v, u, w, h in [
                        (0.247, 0, 0.128, 0.105, 0.216),
                        (0.476, 0.107, 0.006, 0.122, 0.151),
                        (0.57 + 0.033 * sin(i + j), 0.168, -0.146, 0.102, 0.14),
                    ]:
                        rows.append(
                            [
                                (x, v + sy * w, u + sz * h * 0.563)
                                for sy, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
                            ]
                        )
                    skin(rows, shade, flat=True)


def wash12():
    edit(
        "Hang three independent soft brushes from a mint wash arch. Replace the solid cones with spiralling fabric bundles, flare the steel wash nozzles, and mark the entry lane with a soap-drop sign."
    )
    h = 4.825
    c = "329993"
    gantry12(3.199, h, 3.348, c)
    for s in sides:
        x = s * 2.013
        # Downpipes and couplings outside the brush envelope.
        tube(
            [
                (s * 2.807, -1.026, 0.44),
                (s * 2.789, -0.951, 3.999),
                (s * 2.747, -0.714, 4.328),
                (s * 2.681, 0, 4.673),
            ],
            0.057,
            PALE,
            n=9,
        )
        for z in [0.682, 1.51, 2.371, 3.148, 3.919]:
            stick(
                (s * 2.826, -1.001, z),
                (s * 2.547, -1.043, z - 0.176),
                0.092,
                LEAD,
                0.052,
                n=12,
            )
            cyl((s * 2.804, -0.965, z), 0.076, 0.156, TURQ, n=10)
        box((s * 2.952, -0.952, 0.716), (0.531, 0.484, 0.541), LEAD, 0.057)
        for u in [-0.948, 0.869]:
            tube([(s * 3.234, u, 2.138), (s * 2.796, -0.971, 2.124)], 0.055, PALE, n=9)
        # Brush spindles held from above, with a removable motor cap.
        box((x, 0, 4.639), (0.487, 1.034, 0.261), c, 0.055)
        cyl((x, 0, 3.999), 0.106, 1.204, LEAD, n=12)
        cyl((x, 0, 4.353), 0.241, 0.392, LEAD, n=15)
        ring((x, 0, 4.196), 0.231, 0.033, PALE, n=16, k=7)
        key = "Brush" + str((s + 1) // 2)
        with part(key, (x, 0, 1.878)):
            wash_fringe12((x, 0, 1.793), 8, 0.349, Z)
            for z in [0.31, 3.286]:
                cyl((x, 0, z), 0.269, 0.143, WORN, n=15)
                cyl((x, 0, z + 0.068), 0.251, 0.074, LEAD, n=14)
            bearing12((x, 0, 3.461), 0.156, 0.176, PALE, Z, 0.736)
            contact((x, 0, 1.814), (1.141, 1.141, 2.957), key, "cylinder")
        motion(key, "y")
        cycle(key, "spin", s * 1.47)
        # Separate rear roller on two short hangers.
        box((s * 2.369, 1.166, 4.337), (0.209, 0.393, 1.113), LEAD, 0.051)
        box((s * 2.372, 0.817, 4.819), (0.255, 1.011, 0.193), LEAD, 0.018)
        cyl((s * 2.353, 1.217, 3.841), 0.316, 0.407, c, X, n=15)
        bolt((s * 2.559, 1.217, 3.841), 0.184, X, IRON)
        with face_plate((0, 0.614 * s, 4.795), (0, s, 0)):
            sign_face(O, 3.119, 0.687, IVORY, r=0.187, t=0.167)
        striped_bar((3.21 * s, -1.576, 0.383), 0.611, 0.204, 0.112, OCHRE, 4)
    with part("TopBrush", (0, 1.217, 3.841)):
        wash_fringe12((0, 1.217, 3.841), 11, 0.349, X, 0.177)
        cyl((0, 1.217, 3.841), 0.136, 4.282, LEAD, X, n=17)
        contact((0, 1.217, 3.841), (4.029, 1.034, 1.066), "TopBrush")
    checked("Brush0", "Brush1", "TopBrush")
    motion("TopBrush", "x")
    cycle("TopBrush", "spin", 1.5)
    art = Print("116a87", 414, 91)
    art.text(IVORY, "WASH", 59, 50, 59, 56, 1.6, 0.143)
    art.fill(ICE, [(13, 49), (18, 89), (23, 49)])
    art.disk(ICE, 18, 39, 5.77, 24)
    art.disk(IVORY, 15.39, 37, 1.323, 5.669)


def ball12():
    from hazard_tools import trellis

    edit(
        "Offset the crane head to give the swinging weight room. Resolve the chain into alternating links, hinge it in a fork, brace the winch and fit a rain visor, amber beacon and safety glass on the cab."
    )
    # Broad fixed pedestal. The diagonally braced jib works to the left
    # of the cab so its view through the windscreen remains clear.
    pad12((0, 0, -0.091), 3.448, 3.569, 0.317, DAMP)
    box((0, 0, 0.319), (3.09, 3.113, 0.292), IRON, 0.068)
    cyl((0, 0, 0.507), 1.454, 0.219, LEAD, n=28)
    bearing12((0, 0, 0.619), 1.338, 0.123, OCHRE, Z, 0.847, n=24)
    for x, y in circle(16):
        bolt((1.412 * x, 1.412 * y, 0.614), 0.053, Z, WORN)
    contact((0, 0, 0.318), (3.334, 3.421, 0.622))
    with part("Slew", (0, 0, 0.743)):
        cyl((0, 0, 0.779), 1.367, 0.187, IRON, n=30)
        box((0, 0, 0.949), (2.878, 2.643, 0.224), OCHRE, 0.051)
        c = "d66a27"
        box((0.724, -0.197, 1.998), (1.256, 2.061, 1.936), c, 0.111, k=2)
        glazing((0.724, -1.216, 2.259), 1.078, 1.133, IVORY, 0.129, MIDNIGHT, 0.08)
        for x in (0.301, 1.132):
            lens((x, -1.22, 1.461), 0.123, DAY)
        signal("Cab", (0.727, -1.437, 1.538))
        for s in sides:
            glazing(
                (0.724 + s * 0.619, -0.21, 2.25),
                1.721,
                1.156,
                IRON,
                0.114,
                MIDNIGHT,
                axis=(s, 0, 0),
            )
            box((0.724 + s * 0.647, -0.274, 2.233), (0.092, 0.096, 1.162), c, 0.014)
        box((0.728, -0.211, 2.978), (1.431, 2.257, 0.163), OCHRE, 0.062, k=2)
        porch_light((0.729, 0.505, 3.041), 0.144, CAUTION, True)
        signal("Roof", (0.729, 0.505, 3.347), "ff984b")
        box((-0.631, 0.742, 1.438), (1.462, 0.937, 0.822), LEAD, 0.071)
        with face_plate((-0.644, 1.198, 1.433), Y):
            ribs(O, 6, 0.101, 1.195, 0.054, WORN)
        for s in sides:
            x = -0.704 + s * 0.493
            box((x, 0.703, 1.926), (0.161, 0.631, 0.596), TOOL, 0.024)
            spindle((x, 0.704, 2.162), 0.339, 0.181, RED)
            bolt((x + s * 0.113, 0.704, 2.162), 0.151, X, IRON)
        spindle((-0.704, 0.704, 2.162), 0.233, 0.987, IRON)
        for x in row(9, 0.079):
            ring((-0.704 + x, 0.704, 2.162), 0.247, 0.037, WORN, X, n=15, k=7)
        tip = (-0.704, -5.118, 5.988)
        trellis((-0.704, -0.544, 1.228), (-0.704, -4.657, 5.955), 0.791, OCHRE, 9, True)
        for s in sides:
            x = -0.704 + s * 0.396
            beam((x, -0.136, 1.084), (x, -0.716, 1.721), 0.209, TOOL, 0.024)
            spindle((x, -0.616, 1.453), 0.216, 0.164, IRON)
            beam((x, -4.227, 5.789), (x, -5.139, 6.038), 0.228, TOOL, 0.024)
            spindle((x, -5.118, 5.988), 0.249, 0.264, LEAD)
            bolt((x + s * 0.142, -5.118, 5.988), 0.124, X, GILT)
            stick((x, 0.591, 2.399), (x, -4.991, 6.177), 0.039, IRON, n=9)
        spindle(tip, 0.064, 0.977, PALE)
        with part("Pendulum", tip):
            bearing12(tip, 0.143, 0.374, LEAD, X, 0.484)
            cyl((-0.704, -5.118, 5.791), 0.084, 0.185, IRON, n=12)
            catenary12(
                (-0.704, -5.118, 5.741), (-0.704, -5.118, 2.369), 0.0, 14, 0.033, LEAD
            )
            ball = (-0.704, -5.118, 1.563)
            ell(ball, 0.887, ANVIL, n=24, m=14)
            ring(ball, 0.874, 0.046, AMBER, Z, n=24, k=7)
            cyl((-0.704, -5.118, 2.397), 0.242, 0.201, LEAD, n=16)
            ring((-0.704, -5.118, 2.456), 0.234, 0.032, WORN, Z, n=17, k=7)
            socket("Strike", ball)
            contact(ball, (1.784, 1.784, 1.784), "Pendulum", "sphere")
        contact((0, 0, 1.431), (2.777, 2.517, 1.178), "Slew")
        contact((0.724, -0.197, 2.248), (1.283, 2.117, 1.542), "Slew")
        contact(
            (-0.704, -2.631, 3.601), (0.814, 0.876, 6.224), "Slew", rotate=(0.726, 0, 0)
        )
    motion("Slew", "y")
    motion("Pendulum", "x", [-26, 61])
    source.model.info["motion"]["Pendulum"]["axis_vector"] = [-1, 0, 0]
    cycle("Slew", "spin", 0.35)
    cycle("Pendulum", "swing", 2)
    checked("Slew")
