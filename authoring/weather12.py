"""Moving water, ice rafts, alpine snow and rescue hardware."""

from common12 import *
from crossings12 import pad12, striped_bar, DAMP, FOG
from railstock12 import guard12
from growth import cloud, petal

FROST = "eef7f4"
SNOW = "Sfbfdfa"
SHALE = "bcdce5"
BLUEICE = "7abdd7"
OCEAN = "146d81"
WAVE = "W44b9dc"
FOAM = "d7faf9"
HAWSER = "Fac894c"


def lock12():
    edit(
        "Mount two lock leaves below a timber catwalk. Bolt the submerged braces, wrap the pintles in bronze knuckles and paint tide stripes on the piers. Separate the channel lights from the travelling leaf lamps."
    )
    for j, s in enumerate(sides):
        x = 3.879 * s
        pad12((x, 0, -2.881), 1.239, 1.817, 0.354, DAMP, False)
        press(
            (x, 0, 0),
            [
                (-2.624, 1.087, 1.631, 0.184),
                (1.946, 0.872, 1.243, 0.138),
                (2.541, 0.913, 1.287, 0.129),
            ],
            FOG,
            n=4,
        )
        box((x, 0, 2.49), (1.006, 1.497, 0.134), DAMP, 0.044)
        box((x, 0, 2.617), (1.07, 1.541, 0.167), FOG, 0.038)
        porch_light((x, 0, 2.679), 0.224, STOP if s < 0 else GO, True)
        signal(
            "Buoy" + str(j),
            (x, 0, 3.147),
            "ff6332" if s < 0 else "56ffc4",
            1.221,
            3.791,
        )
        for t in sides:
            for k in range(8):
                z = -0.963 + 0.312 * k
                y = t * (0.609 + 0.036 * (1.946 - z))
                a = 0.392 if k % 2 else 0.227
                box(
                    (x + s * (0.238 - 0.5 * a), y, z),
                    (a, 0.121, 0.091),
                    MIDNIGHT if k % 2 else IVORY,
                    0.011,
                )
            box((x + t * 0.374, 0, -0.467), (0.203, 1.628, 0.276), DAMP, 0.046)
        # Floating leaf edges sit just off the hinge pin.
        u = 2.981 * s
        p = (u, -0.376, 0)
        spindle(p, 0.109, 4.498, LEAD, Z)
        for v in [-2.197, 2.113]:
            box((s * 3.381, -0.376, v), (0.993, 0.351, 0.189), LEAD, 0.014)
            cyl((u, -0.376, v), 0.184, 0.229, GILT, n=16)
        key = "Sluice" + str(j)
        with part(key, p):
            for z in [-1.706, -0.615, 0.536, 1.591]:
                bearing12((u, -0.376, z), 0.179, 0.268, GILT, Z, 0.642)
                box((s * 1.491, -0.517, z), (2.719, 0.126, 0.166), LEAD, 0.019)
                rivets((s * 0.244, -0.591, z), (s * 2.71, -0.591, z), 8, 0.039, F, WORN)
            for i, v in enumerate(row(10, 0.273)):
                box(
                    (s * 1.456 + v, -0.346, -0.092),
                    (0.271, 0.27, 3.886),
                    ["B99512f", "Bb96a3c", "Ba76136", "B97512e"][i % 4],
                    0.015,
                )
            beam(
                (s * 0.217, -0.615, 1.559),
                (s * 2.711, -0.615, -1.816),
                0.127,
                IRON,
                0.014,
            )
            beam(
                (s * 0.221, -0.138, -1.819),
                (s * 2.661, -0.138, 1.689),
                0.162,
                TEAK,
                0.019,
            )
            box((s * 1.455, -0.348, 1.877), (2.797, 0.694, 0.164), OAK, 0.026)
            guard12(
                [(s * v, -0.101) for v in [0.136, 0.979, 1.824, 2.724]],
                1.928,
                0.653,
                LEAD,
                0.038,
            )
            porch_light((s * 0.227, -0.486, 1.942), 0.123, CAUTION)
            signal("Leaf" + str(j), (s * 0.21, -0.473, 2.281), "ffb962", 0.934, 2.117)
            contact((s * 1.469, -0.373, -0.026), (2.793, 0.387, 3.937), key)
        motion(key, "y", [-83, 0] if s < 0 else [0, 83])
        cycle(key, "gate", 1, 0, s * 83)
        checked(key)
        contact((x, 0, -0.067), (0.959, 1.36, 5.361))
    note(waterline=0)


def foam_splash(p, r, k):
    with at(p, scale=r):
        for j in range(2):
            a = k + j * 2.325
            arc(
                (0, 0, 0.032 + j * 0.018),
                0.943 - j * 0.315,
                0.037,
                FOAM,
                a,
                a + P * 1.041,
                Z,
                n=15,
                k=5,
            )
        for j in range(6):
            a = k + 1.437 * j
            point = (0.234 * cos(a), 0.234 * sin(a), 0.151 + 0.058 * sin(k + j))
            ell(point, (0.227, 0.19, 0.183), FOAM, n=8, m=5)


def water_main12():
    edit(
        "Burst the main from a real blind flange. Throw five pressure jets down separate parabolas, mark impact points with broken foam rings and carry animated beads from the broken jets into the puddle."
    )
    path = []
    for i in range(42):
        a = T * i / 42
        r = 1 + 0.099 * sin(4 * a + 0.56) + 0.074 * cos(7 * a - 0.776)
        path.append((2.558 * r * cos(a), 1.977 * r * sin(a)))
    poly(path, 0.008, 0.026, WAVE)
    for i in range(3):
        arc(
            (0.08, 0.067, 0.023),
            0.944 + 0.151 * i,
            0.023,
            FOAM,
            i * 1.783,
            i * 1.783 + 1.531,
            Z,
            n=13,
            k=6,
        )
    lathe(
        O,
        [
            (0.289, 0),
            (0.561, 0),
            (0.579, 0.083),
            (0.461, 0.123),
            (0.457, 0.297),
            (0.623, 0.323),
            (0.623, 0.427),
            (0.538, 0.464),
            (0.301, 0.478),
        ],
        LEAD,
        n=24,
        closed=True,
    )
    ring((0, 0, 0.169), 0.467, 0.038, TURQ, Z, n=21, k=6)
    ring((0, 0, 0.443), 0.387, 0.032, GILT, Z, n=19, k=5)
    for x, y in circle(10):
        bolt((x * 0.523, y * 0.523, 0.469), 0.062, Z, PALE)
    with part("Fountain", (0, 0, 0.376)):
        for i in range(8):
            a = T * i / 8 + 0.057
            r = 0.142 + 0.055 * sin(2.147 * i)
            ell(
                (0.276 * cos(a), 0.276 * sin(a), 0.537 + 0.071 * sin(i * 2)),
                (r, r, 0.273),
                FOAM,
                n=9,
            )
        jets = []
        for i in range(5):
            a = T * i / 5 + 0.273
            h = 1.947 + 0.647 * cos(2.783 * i)
            u = cos(a) * (1.751 + 0.181 * sin(i * 3.443))
            v = sin(a) * (1.524 + 0.167 * cos(4.417 * i))

            # Continuous jet ends and beaded continuation share the same curve.
            def curve(t):
                return (
                    u * t,
                    v * t,
                    0.38 * (1 - t) + 0.056 * t + (h - 0.218) * 4 * t * (1 - t),
                )

            path = [curve(0.682 * k / 18) for k in range(19)]
            radii = [0.137 + 0.032 * sin(i * 2.451) - 0.092 * k / 18 for k in range(19)]
            tube(path, radii, "W54c3db" if i % 2 else "6fbdda", n=12)
            tube(
                [(x + 0.016, y - 0.043, z + 0.034) for x, y, z in path[6:17]],
                0.022,
                "a1deef",
                n=6,
            )
            for j in range(4):
                t = 0.714 + j * 0.082
                p = curve(t)
                key = "Bead" + str(i) + "_" + str(j)
                with part(key, p):
                    ell(
                        p,
                        (0.056, 0.056, 0.095 + 0.033 * sin(i + j)),
                        WAVE,
                        rot=(0.283 * sin(a), -0.283 * cos(a), 0),
                        n=9,
                        m=5,
                    )
                jets.append(dict(key=key, h=h, u=u, v=v, t=t))
        equipment()["jets"] = jets
    for j in range(0, len(jets), 4):
        q = jets[j]
        foam_splash((q["u"], q["v"], 0.0), 0.281, j * 0.717)
    motion("Fountain", "y", [-7, 7])
    cycle("Fountain", "swing", 1)
    contact((0, 0, 0.239), (1.214, 1.214, 0.476), "Hull", "cylinder")


def stave12(p, d=0.773, h=1.08, c="B985634"):
    with at(p, scale=(d, d, h)):
        turned(
            O,
            [
                (0.417, -0.49),
                (0.469, -0.37),
                (0.501, -0.013),
                (0.474, 0.333),
                (0.418, 0.484),
            ],
            c,
            n=16,
        )
        cyl((0, 0, 0.478), 0.407, 0.031, OAK, n=16)
        for z, r in [(-0.411, 0.46), (-0.167, 0.486), (0.153, 0.486), (0.39, 0.456)]:
            ring((0, 0, z), r, 0.034, IRON, Z, n=16, k=6)
        for x, y in circle(12):
            tube(
                [
                    (r * x, r * y, z)
                    for z, r in [
                        (-0.471, 0.42),
                        (-0.371, 0.473),
                        (-0.013, 0.503),
                        (0.337, 0.479),
                        (0.47, 0.424),
                    ]
                ],
                0.011,
                TEAK,
                n=5,
            )
        ring((0, 0, 0.548), 0.127, 0.039, LEAD, Y, n=14, k=7)


def net12():
    edit(
        "Hang the net below its true waterline. Replace square bars with individually knotted diamond mesh, cork floats, a coiled hemp edge, weighted bottom rope and two banded timber buoys."
    )

    def pos(t, j):
        x = t * 5.333
        y = 0.341 * sin(6.741 * t) + 0.111 * sin(12.915 * t) + 0.122 * j * cos(8.42 * t)
        z = 0.033 + 0.044 * sin(14 * t) - j * (1.389 + 0.225 * cos(5 * t))
        return (x, y, z)

    with part("Net", (0, 0, 0)):
        for i, s in enumerate(sides):
            v = pos(s * 0.5, 0)
            stave12((s * 2.939, v[1], 0.046), 0.701, 1.21)
            for j in [0.023, 0.85]:
                stick(
                    pos(s * 0.5, j),
                    (s * 2.831, v[1], 0.147 - 0.53 * j),
                    0.044,
                    HAWSER,
                    n=9,
                )
            contact((s * 2.939, v[1], 0.044), (0.69, 0.69, 1.224), "Net", "cylinder")
        # Diagonal twine crossing at every other knot along the row.
        for i in range(17):
            u = i / 16 - 0.5
            for j in range(7):
                v = j / 7
                p = pos(u, v)
                for side in sides:
                    if 0 <= i + side <= 16 and (i + j) % 2 == 0:
                        stick(
                            p, pos((i + side) / 16 - 0.5, (j + 1) / 7), 0.013, PINE, n=6
                        )
                if (i + j) % 2 == 0:
                    ell(p, 0.026, LEAD, n=7, m=4)
            if i % 2 == 0:
                ell(pos(u, 0), (0.114, 0.139, 0.112), IVORY if i % 4 else LACQUER, n=10)
        for s in sides:
            tube([pos(s * 0.5, j / 7) for j in range(8)], 0.026, PINE, n=7)
        tube([pos(i / 32 - 0.5, 0) for i in range(33)], 0.034, HAWSER, n=8)
        tube([pos(i / 32 - 0.5, 1) for i in range(33)], 0.029, ANVIL, n=8)
        for i in range(8):
            t = (i + 0.5) / 8 - 0.5
            ell(pos(t, 1), (0.087, 0.077, 0.104), LEAD, n=9)
            contact(pos(t, 0.471), (0.726, 0.174, 1.525), "Net")
    motion("Net", "x", [-11, 11])
    cycle("Net", "swing")
    note(waterline=0)


def bell_buoy12():
    edit(
        "Reshape the red bell buoy around its flotation line. Carry a hollow bronze bell on an open yoke with an independent clapper. Add riveted skirt bands, a lifting eye and a caged beacon."
    )
    c = "cb3324"
    turned(
        O,
        [
            (0.196, -0.931),
            (0.279, -0.904),
            (0.598, -0.633),
            (0.97, -0.236),
            (1.039, -0.087),
            (1.014, 0.169),
            (0.852, 0.484),
            (0.797, 0.593),
            (0.731, 0.613),
        ],
        c,
        n=30,
    )
    lathe(
        O,
        [(0.975, -0.167), (1.068, -0.128), (1.079, 0.089), (0.986, 0.184)],
        IVORY,
        n=30,
        closed=True,
    )
    ring((0, 0, 0.153), 1.027, 0.066, LEAD, Z, n=28, k=7)
    ring((0, 0, -0.92), 0.168, 0.043, LEAD, X, n=16, k=7)
    for x, y in circle(16):
        bolt((x * 1.074, y * 1.074, 0.026), 0.033, (x, y, 0), LEAD)
    # The two front legs follow the waterline. Rear legs stand
    # further aft to leave the full pendulum arc unobstructed.
    for s in sides:
        x = 0.546 * s
        for t in sides:
            beam((x, t * 0.469, 0.547), (s * 0.479, t * 0.237, 2.434), 0.091, c, 0.016)
            cyl((x, t * 0.469, 0.631), 0.094, 0.111, LEAD, n=12)
        box((s * 0.471, 0, 2.177), (0.109, 0.616, 0.171), IRON, 0.022)
    cyl((0, 0, 2.463), 0.643, 0.151, c, b=0.046, n=22)
    cyl((0, 0, 2.557), 0.536, 0.061, IVORY, n=24)
    porch_light((0, 0, 2.576), 0.247, STOP, True)
    signal("Warning", (0, 0, 3.109), "ff4539", 1.27, 4.091)
    p = (0, 0, 2.141)
    spindle(p, 0.034, 1.083, GILT)
    with part("Bell", p):
        bearing12(p, 0.092, 0.239, GILT, X, 0.442)
        cyl((0, 0, 2.009), 0.074, 0.15, GILT, n=15)
        turned(
            O,
            [
                (0.063, 1.974),
                (0.073, 1.887),
                (0.172, 1.824),
                (0.226, 1.517),
                (0.342, 1.393),
                (0.353, 1.343),
                (0.404, 1.325),
                (0.426, 1.381),
                (0.326, 1.532),
                (0.262, 1.854),
                (0.156, 1.937),
            ],
            GILT,
            n=22,
            closed=True,
        )
        ring((0, 0, 1.383), 0.41, 0.027, tone(GILT, 0.893), Z, n=21, k=7)
        with part("Clapper", (0, 0, 1.871)):
            cyl((0, 0, 1.556), 0.033, 0.669, LEAD, n=11)
            ell((0, 0, 1.239), 0.099, IRON, n=12)
    motion("Bell", "x", [-26, 26])
    motion("Clapper", "x", [-15, 15])
    linked("Bell", Clapper=-0.54)
    cycle("Bell", "swing")
    contact((0, 0, -0.081), (2.003, 2.003, 1.207), "Hull", "cylinder")
    contact((0, 0, 1.527), (1.191, 1.118, 1.962))
    checked("Bell")
    note(waterline=0)


def life_ring12(p, r, tilt=(0, 0, 0)):
    with at(p, tilt, r):
        ring(O, 0.811, 0.181, LACQUER, Z, n=32, k=9)
        ring(O, 1.052, 0.041, HAWSER, Z, n=30, k=5)
        for i in range(4):
            a = 0.5 * i * P
            arc(O, 0.813, 0.199, FROST, a - 0.197, a + 0.197, Z, n=5, k=9)
            with at((0, 0, 0), rot=(0, 0, a)):
                cyl((0.952, 0, 0), 0.069, 0.283, IVORY, X, n=9)


def rope_coil12(p, r, c=HAWSER):
    path = []
    for j in range(85):
        a = j * P / 8
        t = j / 84
        u = 0.937 - 0.411 * sin(t * P) + 0.054 * sin(3 * a - 0.435)
        path.append(
            V(p) + V((r * u * cos(a), r * u * sin(a), r * (0.586 * t + 0.073 * sin(a))))
        )
    tube(path, r * 0.076, c, n=6)


def dinghy12():
    edit(
        "Plank an open hull with a rising stem and square transom. Tip the gunwale below the waterline, loose one oar, hitch a separate bobbing lifering to the bow and leave a line of foam in its wake."
    )
    angle = (0.159, 0.327, 0.519)
    with part("Dinghy", (0, 0, 0)), at((0, 0, -0.409), rot=angle):
        # Stations along the keel. The bow has a tight radius and the
        # timber lapstrakes overlap with each successive strake.
        outline = [
            (-1.958, 0.067, 0.21, 0.989),
            (-1.749, 0.298, 0.154, 0.908),
            (-1.324, 0.583, 0.093, 0.819),
            (-0.736, 0.764, 0.024, 0.749),
            (0.0, 0.819, 0.01, 0.711),
            (0.663, 0.763, 0.036, 0.688),
            (1.296, 0.669, 0.077, 0.691),
            (1.697, 0.571, 0.127, 0.711),
        ]
        path = [(0, y, k) for y, w, k, h in outline]
        tube(path, 0.079, TEAK, n=9)

        def point(s, row, t, offset=0):
            y, w, k, h = row
            f = 0.136 + 0.864 * (t**0.634)
            return (s * (w * f + offset), y, k + (h - k) * t)

        for s in sides:
            for i in range(4):
                rows = []
                for station in outline:
                    u = i / 4.0
                    v = (i + 1) / 4.0
                    section = [
                        point(s, station, u, -0.013),
                        point(s, station, u, 0.022),
                        point(s, station, v, 0.04),
                        point(s, station, v, -0.029),
                    ]
                    rows.append(section if s < 0 else section[::-1])
                skin(rows, ["144b63", "16566c", OCEAN, "22888b"][i])
            rows = [point(s, row, 1.0) for row in outline]
            tube(rows, 0.053, IVORY, n=10)
            tube([point(s, row, 0.943, 0.04) for row in outline], 0.017, RED, n=6)
            for station in outline[2:-1]:
                frame = [
                    point(s, station, t, -0.033)
                    for t in [0.0, 0.161, 0.347, 0.554, 0.835, 0.977]
                ]
                tube(frame, 0.032, TEAK, n=7)
        box((0, 1.714, 0.472), (1.163, 0.097, 0.537), TEAK, 0.047, k=2)
        cyl((0, 1.701, 0.713), 0.054, 1.152, IVORY, X, n=10)
        stick((0, -1.943, 0.204), (0, -1.994, 1.021), 0.083, IVORY, 0.064, n=10)
        for x in row(4, 0.171):
            box((x, 0.048, 0.199), (0.169, 2.837, 0.063), TEAK, 0.016)
        for i, (w, y) in enumerate([(1.013, -1.111), (1.362, 0.053), (1.203, 0.994)]):
            box((0, y, 0.549), (w, 0.287, 0.078), OAK, 0.018)
            for s in sides:
                bolt((s * (w * 0.5 - 0.113), y, 0.593), 0.027, Z, GILT)
        rope_coil12((-0.16, 1.014, 0.601), 0.213)
        a = V((-0.421, -1.204, 0.641))
        b = V((0.603, 1.433, 0.777))
        stick(a, b, 0.047, OAK, n=11)
        stick(a, a.lerp(b, 0.086), 0.056, TEAK, n=11)
        with at(b, (0.044, 0, -0.374)):
            poly(
                [
                    (-0.036, -0.348),
                    (0.046, -0.34),
                    (0.126, -0.121),
                    (0.131, 0.316),
                    (-0.123, 0.31),
                    (-0.134, -0.113),
                ],
                0,
                0.058,
                OAK,
            )
            box((0, 0.213, 0.0), (0.269, 0.066, 0.069), RED, 0.009)
        for i, (w, y) in enumerate(
            [(0.631, -1.456), (1.289, -0.723), (1.459, 0.116), (1.171, 1.169)]
        ):
            contact(
                (0, y, 0.443),
                (w, 0.906, 0.613),
                "Dinghy",
                rotate=(angle[0], angle[2], -angle[1]),
            )
        socket("Painter", (0, -1.961, 0.911))
    with part("Lifering", (2.055, -0.539, 0.03)):
        life_ring12((2.055, -0.539, 0.031), 0.433, (0.058, 0.036, -0.271))
        contact((2.055, -0.539, 0.031), (0.726, 0.726, 0.172), "Lifering", "cylinder")
        socket("RingEye", (2.055, -0.875, 0.032))
    # A slack line follows the waterline to the float.
    a = source.model.parts["Mount_Painter"].pos
    b = source.model.parts["Mount_RingEye"].pos
    with part("FloatLine", a):
        tube(
            [
                a,
                a.lerp(b, 0.146) + V((0.054, 0.011, -0.046)),
                a.lerp(b, 0.378) + V((0.072, 0.054, -0.079)),
                a.lerp(b, 0.704) + V((0.111, -0.047, -0.042)),
                b,
            ],
            0.023,
            HAWSER,
            n=7,
        )
    equipment()["line"] = dict(key="FloatLine", start="Painter", end="RingEye")
    for i in range(4):
        a = 2.514 + 0.134 * i
        arc(
            (0.118, -0.384, 0.013),
            1.951 + i * 0.118,
            0.018,
            FOAM,
            a,
            a + 1.011 - 0.104 * i,
            Z,
            n=15,
            k=6,
        )
    motion("Dinghy", "x", [-4, 4])
    motion("Lifering", "y", [-0.033, 0.041], "slide")
    cycle("Dinghy", "swing")
    cycle("Lifering", "swing", 1.681)
    note(waterline=0)


def drift12(p, w, d, h, phase=0, c=SNOW):
    """A horizontal drift with a soft windward lip and a scalloped lee."""

    def roll(q, i, a):
        q.z += h * (0.14 * cos(q.x * 4.103 + phase) + 0.081 * sin(q.y * 7.039 + q.x))
        return q

    with at(p):
        sections(
            [
                (-0.516 * h, w * 0.467, d * 0.449),
                (0.07 * h, w * 0.517, d * 0.492),
                (0.553 * h, w * 0.497, d * 0.413),
                (0.846 * h, w * 0.453, d * 0.337),
                (0.937 * h, w * 0.383, d * 0.207),
            ],
            c,
            n=24,
            q=0.498,
            warp=roll,
            shade=lambda p, i, a: tint(c, "b7d8e6", 0.36 if i < 2 else 0.023 * i),
        )


def avalanche12():
    edit(
        "Bridge two hazard-striped piers with a top-hung avalanche screen. Tie a second steel net behind the pine slats, load fresh windblown snow on their ledges and fold the whole screen clear of the lane."
    )
    h = 3.788
    y = -0.339
    for i, s in enumerate(sides):
        x = 3.313 * s
        pad12((x, 0.024, -0.094), 0.794, 1.228, 0.356, DAMP, False)
        box((x, 0.024, 2.059), (0.432, 0.632, 3.891), IRON, 0.051)
        for z in row(5, 0.731):
            box((x, 0.024, 2.117 + z), (0.454, 0.642, 0.371), LACQUER, 0.027)
        for t in sides:
            beam((x, t * 0.433, 0.239), (x, t * 0.141, 1.289), 0.146, LEAD, 0.021)
            bolt((s * 3.539, t * 0.236, 2.288), 0.051, X, GILT)
        box((x, -0.103, h), (0.478, 0.841, 0.466), LEAD, 0.042)
        spindle((s * 3.018, y, h), 0.066, 1.167, WORN)
        bolt((s * 3.629, y, h), 0.123, X, GILT)
        box((x, -0.034, 4.064), (0.607, 0.838, 0.174), LEAD, 0.027)
        porch_light((x, -0.034, 4.139), 0.157, STOP, True)
        signal("Alert" + str(i), (x, -0.034, 4.621), "ff4539", 1.348, 3.513)
        contact((x, 0.012, 2.097), (0.447, 0.663, 4.143))
    with part("SnowNet", (0, y, h)):
        bearing12((0, y, h), 0.159, 5.986, LEAD, X, 0.449)
        for x in row(7, 0.941):
            box((x, y, 1.973), (0.136, 0.169, 3.372), IRON, 0.014)
            bolt((x, y - 0.154, 3.424), 0.047, F, PALE)
        for j, z in enumerate(row(7, 0.441)):
            z += 1.991
            box(
                (0, y - 0.081, z),
                (5.917, 0.128, 0.242),
                ["Bd68a4e", "Bb16a38", "Bc07a41"][j % 3],
                0.027,
            )
            for s in sides:
                bolt((s * 2.821, y - 0.152, z), 0.041, F, PALE)
            if j % 2:
                drift12(
                    (1.183 * (-1) ** (j // 2), y - 0.112, z + 0.147),
                    2.716,
                    0.282,
                    0.089,
                    phase=0.713 * j,
                )
        for i in range(6):
            x = -2.823 + 0.941 * i
            for j in range(3):
                z = 0.419 + j * 1.051
                for u in sides:
                    stick(
                        (x + 0.471 + u * 0.456, y + 0.096, z),
                        (x + 0.471 - u * 0.456, y + 0.096, z + 1.054),
                        0.016,
                        LEAD,
                        n=7,
                    )
        for s in sides:
            beam(
                (0, y - 0.177, 0.44), (s * 2.817, y - 0.177, 3.452), 0.103, WORN, 0.011
            )
            striped_bar((s * 1.131, y - 0.197, 2.431), 1.588, 0.374, 0.124, OCHRE, 5)
        sign_face((0, y - 0.266, 2.439), 1.492, 0.488, IRON, r=0.062, t=0.088)
        drift12((0, y, 4.004), 5.586, 0.537, 0.214)
        contact((0, y - 0.071, 2.094), (5.877, 0.316, 3.457), "SnowNet")
    plain_print("CLOSED", RED, FROST, FROST, width=302, height=98)
    motion("SnowNet", "x", [-80, 0])
    cycle("SnowNet", "gate", 1, 0, -80)
    checked("SnowNet")
    equipment()["blink"] = [["Alert0"], ["Alert1"]]


def cutter12():
    edit(
        "Carve out the snow intake, sweep seven bent vanes into its spiral housing and show the bore of the discharge chute. Turn the outlet independently of the impeller and fit both side skids."
    )
    h = 1.259
    y = -0.597
    c = "eb6a1b"
    # Sealed backplate and the lip of the intake volute.
    box((0, 0.096, 1.218), (3.106, 0.673, 2.247), c, 0.164, k=2)
    disk((0, -0.223, h), 1.062, 0.187, IRON, n=30)
    spindle((0, y, h), 0.099, 0.714, PALE, Y)
    bolt((0, -0.959, h), 0.142, F, GILT)
    lathe(
        (0, 0, h),
        [
            (0.979, 0.267),
            (1.116, 0.267),
            (1.122, 0.719),
            (1.144, 0.759),
            (1.158, 0.816),
            (1.085, 0.901),
            (1.033, 0.893),
            (0.99, 0.788),
        ],
        LEAD,
        n=32,
        axis=F,
        closed=True,
    )
    ring((0, -0.813, h), 1.131, 0.041, AMBER, F, n=32, k=7)
    for i, s in enumerate(sides):
        x = 1.324 * s
        box((x, -0.392, 1.166), (0.379, 0.632, 2.126), OCHRE, 0.073)
        box((x, -0.707, 0.497), (0.449, 0.511, 0.908), IRON, 0.058)
        box((x, -0.269, 0.119), (0.559, 1.517, 0.188), LEAD, 0.051)
        with face_plate((x, -0.694, 1.54), F):
            ribs(O, 5, 0.091, 0.232, 0.056, IRON)
        lens((x, -0.714, 2.011), 0.157, DAY, axis=F)
        porch_light((x, -0.381, 2.234), 0.099, CAUTION, True)
        signal("Beam" + str(i), (x, -0.942, 2.049), "ffcc80", 1.343, 2.921)
        with face_plate((s * 0.721, 0.417, 1.235), Y):
            ribs(O, 9, 0.139, 0.946, 0.083, LEAD)
            striped_bar((0, -0.034, -0.835), 1.03, 0.174, 0.073, OCHRE, 4)
    with part("Cutter", (0, y, h)):
        bearing12((0, y, h), 0.274, 0.438, c, Y, 0.401, n=24)
        for j in range(7):
            with at((0, y, h), rot=(0, j * T / 7, 0)):
                rows = []
                for i in range(8):
                    u = i / 7
                    x = 0.181 + 0.664 * u
                    z = -0.038 + 0.308 * u * u
                    rows.append(
                        [
                            (x, y0, z + dz)
                            for y0, dz in [
                                (-0.163, -0.043),
                                (0.174, -0.042),
                                (0.18, 0.046),
                                (-0.139, 0.044),
                            ]
                        ]
                    )
                skin(rows, c, flat=True)
                box(
                    (0.826, 0.012, 0.269),
                    (0.162, 0.356, 0.098),
                    PALE,
                    0.015,
                    (0.0, -0.637, 0),
                )
                for t in sides:
                    bolt((0.796, t * 0.132, 0.323), 0.024, Z, IRON)
        bearing12((0, -0.844, h), 0.221, 0.069, LEAD, Y, 0.476, n=15)
        contact(
            (0, y, h), (1.914, 1.914, 0.461), "Cutter", "cylinder", rotate=(P / 2, 0, 0)
        )
    # Offset chute with bent tube and a flared lip.
    cyl((0, -0.004, 2.392), 0.369, 0.244, IRON, n=18)
    cyl((0, -0.004, 2.489), 0.217, 0.071, LEAD, n=18)
    with part("Chute", (0, -0.004, 2.547)):
        rows = []
        for i in range(12):
            a = i * P / 22
            x = 0.559 * (1 - cos(a))
            z = 2.531 + 0.611 * sin(a)
            rows.append(
                [
                    (x + 0.271 * p * cos(a), q * 0.269, z - 0.271 * p * sin(a))
                    for p, q in circle(17)
                ]
            )
        skin(rows, c)
        lathe(
            (0, 0, 3.142),
            [
                (0.236, 0.459),
                (0.291, 0.503),
                (0.326, 0.931),
                (0.383, 1.212),
                (0.412, 1.269),
                (0.328, 1.334),
                (0.287, 1.178),
                (0.221, 0.911),
            ],
            c,
            n=20,
            axis=X,
            closed=True,
        )
        bearing12((1.292, 0, 3.142), 0.424, 0.124, LEAD, X, 0.826)
        cyl((0.857, 0, 3.142), 0.244, 0.036, SEAM, X, n=19)
    motion("Cutter", "z")
    cycle("Cutter", "spin", 3)
    motion("Chute", "y", [-71, 71])
    cycle("Chute", "swing")
    contact((0, 0.061, 1.168), (3.117, 0.804, 2.278))
    checked("Cutter", "Chute")


def snowball12():
    edit(
        "Tumble a surprised snowman through a lumpy snowball. Set coal buttons, a carrot with growth nicks, a striped wool scarf with a split tail, branch mittens and a small knitted cap. Measure the roll profile including the nose."
    )
    center = (0, 0, 1.439)
    with part("Snowball", center), at(center):
        oval_form(
            O,
            (1.474, 1.399, 1.431),
            FROST,
            q=0.962,
            n=24,
            m=16,
            warp=lambda p: p
            * (1 + 0.027 * cos(p.z * 4.812 + p.x * 3.141) * sin(p.y * 5.377)),
            shade=lambda p: tint(FROST, SHALE, 0.238 * (1 - p.z)),
        )
        for j in range(26):
            u = (j + 1) / 27 * 2 - 1
            a = j * 2.422
            f = sqrt(1 - u * u)
            if sin(a) < -0.383:
                continue
            r = 0.153 + 0.087 * cos(j * 2.413)
            ell((1.433 * f * cos(a), 1.36 * f * sin(a), 1.408 * u), r, FROST, n=9)
        # The face emerges at an angle to the axis of roll.
        with at((0.0, -0.933, 0.39), rot=(-0.299, 0.179, 0.023)):
            ell(O, (0.903, 0.741, 0.81), SNOW, n=19)
            for s in sides:
                ell((s * 0.303, -0.671, 0.149), (0.093, 0.069, 0.123), ANVIL, n=11)
                ell((s * 0.299 - 0.023, -0.728, 0.199), 0.03, FROST, n=8)
            with at((0.0, -0.722, -0.008), rot=(0.16, 0.0, 0.217)):
                turned(
                    O,
                    [
                        (0.13, -0.06),
                        (0.148, 0.039),
                        (0.129, 0.135),
                        (0.086, 0.317),
                        (0.047, 0.481),
                        (0.014, 0.611),
                    ],
                    LACQUER,
                    n=12,
                    rot=axes(F),
                )
                for y, r in [(-0.131, 0.129), (-0.287, 0.098)]:
                    ring((0, y, 0), r, 0.011, "d15021", Y, n=12, k=5)
            ell((0.0, -0.674, -0.302), (0.146, 0.064, 0.144), SEAM, n=11)
            with at((0, -0.083, 0.549), rot=(0.212, -0.143, 0.207)):
                turned(
                    O,
                    [
                        (0.627, -0.078),
                        (0.718, 0.019),
                        (0.681, 0.121),
                        (0.566, 0.314),
                        (0.391, 0.449),
                        (0.173, 0.526),
                    ],
                    "F1a7283",
                    n=20,
                )
                ring((0, 0, 0.064), 0.681, 0.114, "F196478", Z, n=20, k=7)
                for a, b in circle(18):
                    ell(
                        (a * 0.666, b * 0.666, 0.074),
                        (0.098, 0.098, 0.113),
                        "F288597",
                        n=8,
                        m=5,
                    )
                ell((0.017, 0, 0.542), 0.157, SNOW, n=12)
            ring((0, 0, -0.469), 0.76, 0.163, RED, Z, n=22, k=9)
        for s in sides:
            ell((s * 1.237, -0.431, 0.149), (0.364, 0.314, 0.294), FROST, n=11)
            stick(
                (s * 1.37, -0.48, 0.143),
                (s * 1.707, -0.613, 0.396),
                0.059,
                TEAK,
                0.047,
                n=8,
            )
            with at((s * 1.733, -0.616, 0.441), rot=(0.167, -s * 0.313, 0)):
                ell(O, (0.175, 0.143, 0.269), "Fbc302d", n=13)
                ell(
                    (-s * 0.164, -0.016, -0.017), (0.116, 0.092, 0.149), "Fcf3832", n=10
                )
                ring((0, 0, -0.161), 0.151, 0.051, IVORY, n=13, k=6)
        path = [
            (0.481, -1.252, -0.157),
            (0.783, -1.157, -0.207),
            (1.241, -0.969, -0.321),
            (1.593, -0.737, -0.586),
            (1.767, -0.381, -0.556),
            (1.938, -0.229, -0.386),
        ]
        strip(path, 0.251, 0.069, "Fce3327", Z)
        ell((0.732, -1.193, -0.201), (0.191, 0.193, 0.168), "Fbd342a", q=0.776, n=11)
        for j in [0.371, 0.677]:
            a, b = V(path[-2]), V(path[-1])
            strip([a.lerp(b, j - 0.055), a.lerp(b, j + 0.055)], 0.259, 0.079, IVORY, Z)
        tip = V(path[-1])
        tangent = (tip - V(path[-2])).normalized()
        along = tangent.cross(V(Z)).normalized().cross(tangent)
        for z in row(6, 0.042):
            root = tip + along * z - tangent * 0.011
            stick(root, root + V((0.123, 0.086, 0.071)), 0.012, RED, n=7)
        for z in [-0.316, -0.659, -0.972]:
            ell((0, -sqrt(1.425**2 - z * z) + 0.023, z), 0.107, ANVIL, n=10)
        contact(O, (2.823, 2.823, 2.823), "Snowball", "sphere")
    points = source.model.parts["Snowball"].v
    support = []
    for j in range(96):
        a = T * j / 96
        q = min(points, key=lambda p: sin(a) * p.y + cos(a) * p.z)
        support.append((round(q.y, 5), round(q.z - center[2], 5)))
    equipment()["stone"] = dict(radius=center[2], profile=sorted(set(support)))
    motion("Snowball", "x")
    cycle("Snowball", "roll", 1, 0, 180 / (P * 1.469))


def cornice12():
    edit(
        "Undercut the wind slab, expose cold blue ice below the break and taper each icicle separately. Break the front lip free along a single horizontal seam so it can collapse across the lane."
    )
    # Fixed shoulder. Its front edge retreats underneath the snow cap.
    path = [
        (-0.143, 1.326),
        (0.331, 0.161),
        (0.436, -0.206),
        (1.777, -0.207),
        (1.896, 1.371),
        (1.173, 1.786),
        (0.313, 1.679),
    ]
    with at((0, 0, 0), rot=SIDE):
        poly(path, 0, 7.476, SHALE)
    drift12((0, 0.783, 1.547), 7.896, 2.124, 0.527, phase=0.309)
    for i, x in enumerate(row(11, 0.709)):
        q = 0.116 * cos(i * 1.721)
        chip12((x, 0.656, 1.302), (0.576, 0.722, 0.562 + q), i, "Q9dbdca", n=6)
        cloud((x, 1.194, 1.76), (0.546, 0.537, 0.353 + q), SNOW, order=9)
    for i, x in enumerate(row(13, 0.579)):
        chip12(
            (x, 1.701, 0.429 + 0.122 * cos(i * 2.517)),
            (0.507, 0.543, 1.073 + 0.143 * sin(i * 2.791)),
            i,
            "Q95aab7" if i % 2 else "Qa5b6be",
            n=6,
        )
        chip12(
            (x, 0.796, 0.389),
            (0.409, 0.447, 0.632),
            i,
            "Q8ba7b4",
            n=5,
            rot=(0.157, -0.072, 0.22 * i),
        )
    p = (0, -0.376, 1.272)
    with part("Lip", p):
        # A hard inner seam and a rounded, mottled outer rim.
        path = [
            (-0.393, 1.328),
            (-0.39, 1.908),
            (-1.148, 1.862),
            (-1.616, 1.608),
            (-1.547, 1.337),
            (-1.211, 1.237),
        ]
        with at(rot=SIDE):
            poly(path, 0, 7.736, BLUEICE)
        for j, x in enumerate(row(14, 0.552)):
            q = 0.068 * cos(j * 1.717)
            y = -1.269 + q
            cloud((x, y, 1.744 + q), (0.591, 0.753 + q, 0.483), "Sf8fbfc", order=12)
            # Each pendant has a fluted shaft under a blue collar.
            for i in range(2):
                u = 0.316 + 0.249 * cos(j * 7.721 + 4.1 * i)
                h = (0.722 + 0.593 * u) * (1.03 if i else 1.217)
                v = y - 0.426 + i * 0.271
                xx = x + 0.178 * (1 if i else -1)
                with at((xx, v, 1.467), rot=(0.078, 0.097 * sin(i + j), 0.567 * j)):
                    turned(
                        O,
                        [
                            (0.013, -h),
                            (0.046, -0.681 * h),
                            (0.079, -0.492 * h),
                            (0.082, -0.291 * h),
                            (0.128, -0.197 * h),
                            (0.143, 0.051),
                        ],
                        "97cfea" if j % 3 else "73add8",
                        n=9,
                    )
                    cyl((0, 0, -0.264 * h), 0.073, 0.614 * h, "b1e4ef", n=8, r2=0.11)
        for x in row(5, 1.464):
            contact((x, -1.219, 1.606), (1.557, 1.362, 0.807), "Lip")
    motion("Lip", "x", [0, 74])
    cycle("Lip", "drop", 1, 0, 74)
    contact((0, 0.906, 0.829), (7.586, 2.012, 2.035))
    checked("Lip")


def floe12():
    edit(
        "Float nine bevel-edged blue ice plates on separate hinges. Keep the seams clear at opposing tilt limits, fracture the edges and catch broken highlights in the score lines. Map each course interval to its own plate."
    )
    l = 9.41
    step = l / 9
    register_link("In", (0, -l * 0.5, 0), Y)
    register_link("Out", (0, l * 0.5, 0), F)
    path = [[godpos((x, -l / 2 + j * step, 0)) for x in [-3, 3]] for j in range(10)]
    add_course(
        "Main", path, "In", "Out", "ice", modules=["Floater" + str(j) for j in range(9)]
    )
    # Backing water is visible only through the slits and tilted margins.
    box((0, 0, -0.422), (6.63, 9.409, 0.126), WAVE, 0.051)
    for j in range(9):
        key = "Floater" + str(j)
        y = (j - 4) * step
        c = ["a9d8e3", "b7dce6", "92cee3", "c0e2e6"][j % 4]
        with part(key, (0, y, 0)):
            press(
                (0, y, 0),
                [
                    (-0.196, 6.113, 0.863, 0.051),
                    (-0.107, 6.236, 0.966, 0.066),
                    (-0.017, 6.342, 1.013, 0.041),
                    (0.0, 6.329, 1.011, 0.038),
                ],
                c,
                n=3,
            )
            press(
                (0, y, 0),
                [
                    (-0.079, 6.296, 0.987, 0.061),
                    (-0.034, 6.351, 1.017, 0.033),
                    (-0.011, 6.369, 1.024, 0.024),
                ],
                "Gdaf6fd",
                n=3,
            )
            # Zigzags with narrow secondary rays and short white reflections.
            s = (-1) ** j
            x = s * (2.807 - 0.233 * sin(j * 3.13))
            line = [
                (x, y - 0.487, 0.006),
                (0.723 * x, y - 0.066, 0.007),
                (0.524 * x, y - 0.153, 0.007),
                (0.393 * x, y + 0.037, 0.008),
                (0.097 * x, y + 0.196, 0.007),
                (-0.063 * x, y + 0.458, 0.007),
            ]
            tube(line, [0.023, 0.02, 0.014, 0.013, 0.011, 0.005], WIND, n=6)
            tube(
                [line[2], (0.422 * x, y - 0.203, 0.006), (0.253 * x, y - 0.433, 0.007)],
                [0.015, 0.01, 0.006],
                BLUEICE,
                n=6,
            )
            tube([(u, v + 0.032, w - 0.003) for u, v, w in line], 0.014, FOAM, n=6)
            for t in sides:
                for i in range(2):
                    box(
                        (t * 1.828 - 0.125 * t * i, y + 0.211 * t - 0.075 * i, 0.001),
                        (0.648 - 0.212 * i, 0.027, 0.013),
                        FROST,
                        0.004,
                        (0, 0, 0.307),
                    )
                # Keep the ice margin flat at the hinge. Each snow bank
                # leaves room for its neighbor to tilt in either direction.
                drift12((t * 3.163, y, 0.092), 0.705, 0.66, 0.236, phase=j * 0.275)
                for i in range(2):
                    u = 3.003 + 0.287 * i
                    chip12(
                        (t * u, y + 0.137 * cos(j * 2.874 + i), 0.068),
                        (0.189, 0.169, 0.141),
                        j + 3 * i,
                        "Qd1e9ef",
                        n=5,
                    )
                contact((t * 3.163, y, 0.123), (0.493, 0.686, 0.289), key)
            contact((0, y, -0.144), (6.129, 0.861, 0.089), key)
        motion(key, "x", [-13, 13])
        cycle(key, "swing", 1, phase=0.107 * j)
        checked(key)
