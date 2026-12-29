"""Ski hill above the Sleeping Bear. Departure faces -Y toward the valley."""

from commons import *
from contextlib import nullcontext
from icefields import snowball, icicle

fir = "B7f4732"
alpine_blue = "M20709e"
glacier = "e8f5fc"
patrol = "Mc83427"
lemon = "Mefa525"
pinewood = "Bb8773c"


def ski_rack():
    edit(
        "Cut alpine skis with waisted edges and bent shovel tips, then matched each pair to a heel, toe piece, pole and basket. Set them in a timber comb with individual rubber stops. The orange pair pulls out together with both poles."
    )
    for s in sides:
        x = 1.299 * s
        box((x, 0, 0.076), (0.201, 1.031, 0.151), fir, 0.014)
        box((x, 0.125, 0.819), (0.136, 0.156, 1.486), pinewood, 0.013)
        blocker((x, 0.124, 0.816), (0.143, 0.145, 1.519))
        blocker((x, 0, 0.077), (0.206, 1.03, 0.154))
        beam((x, 0.416, 0.136), (x, 0.137, 0.647), 0.094, fir, 0.009)
        box((x, 0.125, 1.547), (0.151, 0.162, 0.061), alpine_blue, 0.011)
    for z, y, height in [(0.163, -0.152, 0.137), (1.281, 0.111, 0.167)]:
        box((0, y, z), (2.612, 0.246 if z < 1 else 0.155, height), fir, 0.012)
        blocker((0, y, z), (2.607, 0.245 if z < 1 else 0.153, height))
        for s in sides:
            disk((s * 1.297, y - 0.087, z), 0.023, 0.047, steel, n=7)
    for x in row(5, 0.597):
        cyl((x, -0.113, 1.279), 0.027, 0.344, steel, Y, n=9)
        disk((x, -0.244, 1.279), 0.039, 0.152, gun, n=9)
    for j, x in enumerate(row(4, 0.598)):
        c = [alpine_blue, lemon, patrol, lagoon][j]
        h = [2.031, 1.895, 2.116, 1.674][j]
        p = (x, -0.203, 0.2387)
        with part("Skis", p) if j == 1 else nullcontext():
            for s in sides:
                with at((x + 0.098 * s, p[1], p[2]), (-0.178, 0.013 * (-1) ** j, 0)):
                    sections = [
                        (0, 0.074, 0.009),
                        (0.047, 0.081, 0),
                        (0.452, 0.064, 0),
                        (0.81, 0.092, 0),
                        (0.932, 0.095, -0.015),
                        (0.967, 0.09, -0.051),
                        (0.993, 0.058, -0.091),
                        (1, 0.024, -0.108),
                    ]
                    skin(
                        [
                            [
                                (u * w, v * 0.019 + y, z * h)
                                for u, v in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
                            ]
                            for z, w, y in sections
                        ],
                        c,
                        flat=True,
                    )
                    for t in sides:
                        tube(
                            [(t * w, y - 0.006, z * h + 0.002) for z, w, y in sections],
                            0.0058,
                            steel,
                            n=4,
                        )
                    for k in range(3):
                        box(
                            (0, -0.019, h * (0.767 + k * 0.032)),
                            (0.169, 0.013, 0.026),
                            glacier,
                            0.003,
                            (0, 0.21 * s, 0),
                        )
                    for t in sides:
                        z = 0.433 * h + 0.161 * t
                        box((0, -0.035, z), (0.127, 0.054, 0.149), gun, 0.011)
                        box(
                            (0, -0.084, z - 0.017 * t),
                            (0.111, 0.077, 0.091),
                            glacier,
                            0.011,
                        )
                        box(
                            (0, -0.144, z + 0.039 * t),
                            (0.088, 0.082, 0.114),
                            alpine_blue,
                            0.014,
                        )
                        cyl((0, -0.116, z), 0.019, 0.13, brass, X, n=8)
                    box((0, -0.019, 0.211), (0.084, 0.012, 0.212), glacier, 0.005)
                    d = h * 0.687
                    pole = (s * 0.122, -0.043, d)
                    stick((s * 0.122, -0.043, 0.008), pole, 0.014, steel, n=7)
                    cyl(pole, 0.032, 0.249, gun, n=9)
                    ring((pole[0], pole[1], 0.165), 0.046, 0.011, gun, n=10, k=5)
                    cyl((pole[0], pole[1], 0.165), 0.051, 0.011, c, n=10)
                    tube(
                        [
                            pole,
                            (s * 0.174, -0.044, d + 0.031),
                            (s * 0.151, -0.079, d - 0.138),
                            (s * 0.122, -0.043, d - 0.079),
                        ],
                        0.011,
                        c,
                        n=5,
                    )
                    ring((s * 0.084, -0.033, 0.641), 0.062, 0.012, gun, X, n=9, k=5)
    socket("Rental", (-0.299, -0.203, 0.2387))
    note(rental="Skis")


def slalom():
    edit(
        "Pulled the red gate panel into a shallow curve between sprung poles. Painted a broad white chevron on each approach. Added independent ice screws, boot springs and packed snow at the bases. A turn marker floats on the racing line to the right."
    )
    a = Print("c62322", 512, 256)
    a.rect("ec5125", 47, 49, 93, 78)
    a.fill(bone, [(14, 35), (52, 35), (52, 12), (88, 50), (52, 88), (52, 65), (14, 65)])
    a.rect(bone, 4, 50, 2, 100)
    a.rect(bone, 96, 50, 2, 100)
    for s in sides:
        x = 0.839 * s
        cyl((x, 0, 0.169), 0.067, 0.318, gun, n=11)
        round_post((x, 0, 1.161), 0.056, 2.322)
        for z in row(6, 0.041):
            ring((x, 0, 0.177 + z), 0.061, 0.011, steel, n=10, k=5)
        cyl((x, 0, 1.324), 0.043, 2.065, patrol, n=11)
        cyl((x, 0, 0.602), 0.048, 0.543, lemon, n=11)
        ell((x, 0, 0.019), (0.279, 0.254, 0.077), glacier, n=11, m=6)
        ell((x, 0, 2.351), (0.049, 0.049, 0.043), bone, n=8, m=4)
        for z in [1.301, 2.087]:
            cyl((x, 0, z), 0.057, 0.117, alpine_blue, n=10)

    def edge(u, v):
        return (
            (u - 0.5) * 1.666,
            (0.159 + 0.033 * sin(v * 5 + u * 6.721)) * sin(u * P),
            1.242 + 0.914 * v - 0.122 * sin(u * P),
        )

    for t in sides:
        verts = []
        uv = []
        faces = []
        for j in range(5):
            for i in range(13):
                u = i / 12
                v = j / 4
                verts.append(V(edge(u, v)) + V((0, t * 0.007, 0)))
                uv.append((u, v))
                k = j * 13 + i
                if j and i:
                    loop = (k - 14, k - 13, k, k - 1)
                    faces.append(loop if t == -1 else loop[::-1])
        illustrated(verts, faces, uv)
    for j in [0, 1]:
        tube([edge(i / 12, j) for i in range(13)], 0.017, patrol, n=5)
    socket("Line", (2.906, 0, 0))
    note(keep_right=2.906)


def snowgun():
    edit(
        "Opened the barrel of a towable snow cannon. A six-blade fan turns inside separate guards and sixteen brass atomisers follow the aiming head. The back carries a water coupling, shutoff wheel and a folded hose. A jet marker sits just ahead of the rim."
    )
    for s in sides:
        x = 0.746 * s
        with at((x, 0.297, 0.347), SIDE):
            turned(
                O,
                [
                    (0.198, -0.088),
                    (0.286, -0.093),
                    (0.343, -0.064),
                    (0.348, 0.061),
                    (0.29, 0.098),
                    (0.207, 0.087),
                    (0.179, 0.066),
                    (0.179, -0.07),
                ],
                rubber,
                n=19,
                closed=True,
            )
            cyl(O, 0.204, 0.159, alpine_blue, n=14)
            cyl((0, 0, s * 0.083), 0.111, 0.074, brass, n=12)
            for j in range(5):
                cyl(rad(j * T / 5, 0.076, s * 0.118), 0.019, 0.024, gun, n=6)
        round_post((x, 0.297, 0.347), 0.338, 0.171, X)
        cyl((s * 0.451, -0.578, 0.187), 0.047, 0.359, steel, n=9)
        cyl((s * 0.451, -0.578, 0.034), 0.114, 0.068, gun, n=12)
        box((s * 0.451, -0.578, 0.283), (0.126, 0.139, 0.266), alpine_blue, 0.012)
    cyl((0, 0.297, 0.347), 0.084, 1.528, gun, X, n=12)
    press(
        O,
        [
            (0.333, 1.291, 1.387, 0.127),
            (0.393, 1.307, 1.451, 0.179),
            (0.551, 1.307, 1.466, 0.188),
            (0.596, 1.232, 1.342, 0.167),
        ],
        alpine_blue,
        n=4,
    )
    blocker((0, 0, 0.471), (1.274, 1.402, 0.243))
    tube(
        [
            (-0.317, -0.626, 0.424),
            (-0.163, -0.928, 0.419),
            (0.169, -0.932, 0.419),
            (0.344, -0.606, 0.429),
        ],
        0.044,
        gun,
        n=9,
    )
    socket("Drawbar", (0, -0.932, 0.417))
    for x in [-0.278, -0.204, -0.131]:
        ring((x, 0.773, 0.416), 0.292, 0.044, gun, X, n=17, k=7)
    disk((0.328, 0.708, 0.452), 0.087, 0.271, brass, n=11)
    disk((0.328, 0.882, 0.452), 0.066, 0.117, steel, n=12)
    ring((0.328, 0.86, 0.452), 0.137, 0.021, patrol, Y, n=13, k=6)
    for a in range(3):
        stick(
            (0.328, 0.858, 0.452),
            (0.328 + 0.138 * cos(T * a / 3), 0.86, 0.452 + 0.138 * sin(T * a / 3)),
            0.017,
            patrol,
            n=7,
        )
    h = 1.78
    for s in sides:
        with at(scale=(s, 1, 1)):
            tube(
                [
                    (0.511, 0, 0.534),
                    (0.772, 0, 0.824),
                    (0.819, 0, 1.663),
                    (0.818, 0, h),
                ],
                0.071,
                alpine_blue,
                n=9,
            )
            box_span((0.688, 0, 0.592), (0.818, 0, h), 0.169)
            cyl((0.834, 0, h), 0.152, 0.173, "M293b46", X, n=14)
            cyl((0.917, 0, h), 0.087, 0.048, brass, X, n=6)
    with part("Nozzle", (0, 0, h)), at((0, 0, h)):
        with at(rot=axes(F)):
            turned(
                O,
                [
                    (0.547, -0.676),
                    (0.621, -0.676),
                    (0.665, -0.594),
                    (0.677, -0.28),
                    (0.724, 0.51),
                    (0.711, 0.631),
                    (0.618, 0.642),
                    (0.588, 0.557),
                    (0.561, 0.121),
                    (0.545, -0.557),
                ],
                lemon,
                n=28,
                closed=True,
            )
            for z, r in [(-0.515, 0.662), (0.377, 0.723), (0.542, 0.731)]:
                ring((0, 0, z), r, 0.026, "M293b46", n=26, k=6)
            ring((0, 0, 0.661), 0.664, 0.036, alpine_blue, n=28, k=7)
            for j in range(16):
                a = T * j / 16
                cyl(rad(a, 0.665, 0.719), 0.049, 0.164, brass, n=8, r2=0.037)
                cyl(rad(a, 0.665, 0.811), 0.021, 0.024, gun, n=6)
            for k in [-1, 1]:
                for r in [0.188, 0.382, 0.546]:
                    ring(
                        (0, 0, 0.481 if k == 1 else -0.667), r, 0.012, steel, n=22, k=5
                    )
                for j in range(4 if k == 1 else 7):
                    step = T * j / (4 if k == 1 else 7) + 0.28
                    z = 0.481 if k == 1 else -0.667
                    stick((0, 0, z), rad(step, 0.617, z), 0.016, "M293b46", n=6)
            cyl((0, 0, -0.419), 0.149, 0.582, "M293b46", n=14)
            cyl((0, 0, 0.516), 0.114, 0.076, alpine_blue, n=13)
            with part("Impeller", (0, 0, 0.198)):
                cyl((0, 0, 0.158), 0.136, 0.569, alpine_blue, n=17)
                for j in range(6):
                    a = j * T / 6
                    with at((0, 0, 0.174), (0, 0, a)):
                        with at(rot=(0.589, 0, 0)):
                            poly(
                                [
                                    (0.031, -0.047),
                                    (0.237, -0.114),
                                    (0.41, -0.111),
                                    (0.512, -0.04),
                                    (0.54, 0.043),
                                    (0.46, 0.163),
                                    (0.278, 0.084),
                                    (0.137, 0.051),
                                ],
                                0,
                                0.042,
                                glacier,
                            )
                ell((0, 0, 0.401), (0.139, 0.139, 0.057), lemon, n=13, m=5)
            socket("Jet", (0, 0, 0.834))
        for s in sides:
            cyl((s * 0.722, 0, 0), 0.084, 0.049, steel, X, n=14)
        round_post(O, 0.702, 1.322, Y)
    motion("Nozzle", "x", [-44, 0])
    motion("Impeller", "z")
    note(clearance=["Nozzle"], display_pose={"Nozzle": -21})


def trail_levels():
    edit(
        "Laid out three named runs at the fork with a circle, square or diamond as well as colour. Routed the face, painted the run names on both approaches and slipped a narrow cornice of snow over the top arm."
    )
    a = Print(bone, 768, 768)
    signs = [("PINE RUN", "2e8449", 1), ("QUARRY", "246ab3", -1), ("FANG", "202635", 1)]
    for j, (label, color, s) in enumerate(signs):
        y = (j + 0.5) * 100 / 3
        a.rect(color, 50, y, 99, 32.62, 2)
        a.rect(bone, 50, y, 96, 29.1, 2)
        a.rect(color, 50, y, 94.9, 27.8, 2)
        a.text(bone, label, 47, y, [45, 46, 36][j], 14.636, track=1.451, slant=0.049)
        a.rect(bone, 13, y, 13.8, 22, 1.3)
        if not j:
            a.disk(color, 13, y, 4.827, 6.088)
        if j == 1:
            a.rect(color, 13, y, 9.237, 11.653)
        if j == 2:
            a.fill(color, [(13, y - 6.817), (18.382, y), (13, y + 6.817), (7.618, y)])
        a.fill(
            bone,
            [
                (82 + s * u, y + v)
                for u, v in [
                    (-7, -2),
                    (1, -2),
                    (1, -8.21),
                    (8, 0),
                    (1, 8.21),
                    (1, 2),
                    (-7, 2),
                ]
            ],
        )
    box((0, 0, 1.627), (0.166, 0.191, 3.254), fir, 0.017)
    box((0, 0, 0.371), (0.211, 0.224, 0.742), gun, 0.012)
    blocker((0, 0, 1.63), (0.198, 0.209, 3.26))
    for j, (label, color, s) in enumerate(signs):
        z = 1.478 + j * 0.658
        x = s * 0.501
        box((x, 0, z), (2.169, 0.269, 0.593), pinewood, 0.032)
        blocker((x, 0, z), (2.17, 0.311, 0.603))
        # Reverse only the arrowhead on the back.
        for t in sides:
            with at((x, t * 0.151, z), (0, 0, 0 if t < 0 else P)):
                plate(
                    O,
                    2.066,
                    0.546,
                    0.042,
                    0.048,
                    brass,
                    region=(0, j * 100 / 3, 100, 100 / 3),
                    bevel=0.004,
                )
                if t == 1:
                    box((0.662, -0.024, 0), (0.442, 0.021, 0.421), color, 0.012)
                    poly(
                        [
                            (0.662 - s * u, v)
                            for u, v in [
                                (-0.161, -0.041),
                                (0.02, -0.041),
                                (0.02, -0.139),
                                (0.159, 0),
                                (0.02, 0.139),
                                (0.02, 0.041),
                                (-0.161, 0.041),
                            ]
                        ],
                        0.036,
                        0.01,
                        bone,
                        F,
                    )
                for u in sides:
                    disk((u * 0.99, -0.022, 0.0), 0.014, 0.016, steel, n=7)
        if j == 2:
            press(
                (x, 0, 0),
                [
                    (z + 0.281, 2.137, 0.323, 0.085),
                    (z + 0.334, 2.189, 0.361, 0.114),
                    (z + 0.397, 2.124, 0.299, 0.134),
                    (z + 0.436, 1.851, 0.159, 0.079),
                ],
                glacier,
                n=5,
            )
            for i in [0, 1, 2, 5, 6]:
                icicle(
                    (x - 0.884 + 0.287 * i, -0.151, z + 0.334),
                    0.029,
                    0.082 + 0.079 * abs(sin(i + 1)),
                )
        socket("Path" + str(j + 1), (x + s, 0, z))
    ell((0, 0, 3.263), (0.157, 0.161, 0.078), glacier, n=11, m=5)
    for j in range(6):
        ell(
            rad(j * T / 6, 0.237, 0.042),
            (0.253, 0.174, 0.092 + 0.081 * sin(j) ** 2),
            glacier,
            (0, 0, j * T / 6),
            n=8,
            m=5,
        )
    note(
        trails=[
            dict(name=name, side=s, grade=j + 1) for j, (name, c, s) in enumerate(signs)
        ]
    )


def night_post():
    edit(
        "Packed the snow courier with one shoulder higher. Fitted a felt hat, stick arms, a striped scarf with tassels, a carrot with a broken tip and a battered leather mailbag. One mitten presents a removable letter with a red wax seal."
    )
    wool = "Fc13424"
    fleece = "F245867"
    felt = "F203343"
    for p, r, c in [
        ((0, 0, 0.528), 0.694, "e5f5fe"),
        ((-0.043, -0.021, 1.263), 0.509, "edf9fc"),
        ((-0.076, -0.045, 1.971), 0.422, "f7fbff"),
    ]:
        # Flatten the bottom ball by hand where it meets the drift.
        k = len(source.model.active.v)
        snowball(p, r, c)
        for v in source.model.active.v[k:]:
            if v.z < 0.062:
                v.z = (v.z + r - p[2]) * 0.23
    for j in range(8):
        ell(
            rad(T * j / 8, 0.491, 0.055),
            (0.241, 0.183, 0.094 + abs(cos(j)) * 0.052),
            glacier,
            (0, 0, T * j / 8),
            n=9,
            m=5,
        )
    round_post((0, 0, 0.554), 0.617, 1.067)
    round_post((-0.047, 0, 1.696), 0.427, 1.188)
    with at((-0.076, -0.045, 1.971), (0.049, -0.104, 0.228)):
        for s in sides:
            ell(
                (s * 0.168, -0.382, 0.057),
                (0.047, 0.033, 0.057),
                gun,
                (0.019, 0.086 * s, 0.281 * s),
                n=9,
                m=5,
            )
            ell((s * 0.166 - 0.011, -0.409, 0.077), 0.013, bone, n=6, m=3)
            ell(
                (s * 0.255, -0.327, -0.044),
                (0.084, 0.019, 0.049),
                "f4ad8c",
                rot=(0, 0, 0.648 * s),
                n=9,
                m=4,
            )
        for j in range(-3, 4):
            x = 0.068 * j
            ell(
                (x, -0.388 + 0.00455 * j * j, -0.173 + 0.009 * j * j),
                0.023 + 0.004 * sin(j + 1),
                gun,
                n=7,
                m=4,
            )
        with at((0, -0.361, -0.007), (1.457, 0, 0.078)):
            turned(
                O,
                [(0.082, 0.029), (0.089, 0.074), (0.066, 0.166), (0.014, 0.392)],
                "f98516",
                n=9,
                warp=lambda a, r, z, j: rad(a, r, z) + V((0.03 * j * j / 9, 0, 0)),
            )
            ring((0.002, 0, 0.104), 0.079, 0.004, "b65d19", n=10, k=4)
            ring((0.009, 0, 0.183), 0.062, 0.004, "c86419", n=10, k=4)
        with at((0, 0, 0.287), (0.112, -0.176, -0.129)):
            turned(
                O,
                [
                    (0.371, -0.014),
                    (0.499, -0.001),
                    (0.494, 0.048),
                    (0.304, 0.062),
                    (0.276, 0.293),
                    (0.311, 0.484),
                    (0.295, 0.508),
                ],
                felt,
                n=22,
                warp=lambda a, r, z, j: rad(
                    a, r, z + (0.038 * cos(2 * a) if j < 3 else 0.014 * cos(a * 2))
                ),
            )
            turned(O, [(0.311, 0.064), (0.297, 0.168)], wool, n=22, cap=False)
            disk((0, -0.312, 0.116), 0.068, 0.039, brass, n=13)
            box((0, -0.337, 0.113), (0.087, 0.017, 0.054), bone, 0.004)
            for s in sides:
                beam((s * 0.039, -0.35, 0.14), (0, -0.35, 0.108), 0.009, "936537")
            ell((0.108, 0.036, 0.487), (0.212, 0.211, 0.061), glacier, n=11, m=5)
    around = [
        rad(T * j / 26, 0.371, 1.637 + 0.033 * sin(T * j / 26)) + V((-0.056, -0.031, 0))
        for j in range(26)
    ]
    tube(around, 0.104, wool, n=9, loop=True)
    for sign in sides:
        tube([v + V((0, 0, 0.056 * sign)) for v in around], 0.067, wool, n=8, loop=True)
    path = [
        (0.099, -0.444, 1.649),
        (0.188, -0.524, 1.469),
        (0.321, -0.476, 1.278),
        (0.563, -0.382, 1.202),
    ]
    path = list(map(V, path))
    points = bez(path, 13)
    strip(points, 0.186, 0.037, wool, right=(1, 0, 1))
    axis = (points[-1] - points[-2]).normalized()
    flat = (V((1, 0, 1)) - axis * axis.dot(V((1, 0, 1)))).normalized()
    for j in [8, 10]:
        strip(points[j : j + 2], 0.192, 0.041, bone, right=(1, 0, 1))
    for j in row(6, 0.031):
        p = points[-1] + flat * j
        tube(
            [p, p + axis * 0.061, p + axis * 0.105 + V((0, 0, -0.047))],
            0.012,
            wool,
            n=5,
        )
    for p in [
        (-0.129, -0.498, 1.419),
        (-0.115, -0.524, 1.238),
        (-0.101, -0.469, 1.046),
    ]:
        ell(p, 0.062, gun, n=8, m=4)
    for s in sides:
        p = V((s * 0.261, 0.0, 1.31))
        q = V((s * 0.735, -0.031, 1.358 - 0.049 * s))
        end = V((s * 1.071, -0.113, 1.744 if s > 0 else 1.677))
        tube([p, q, end], [0.068, 0.044, 0.031], board("724529"), n=8)
        stick(
            q + V((0, 0.0, 0.011)),
            q + V((s * 0.048, -0.012, 0.172)),
            0.034,
            board("915b31"),
            0.019,
            n=6,
        )
        with at(end, (0, s * 0.264, 0)):
            cyl((0, 0, -0.051), 0.103, 0.133, fleece, n=10)
            ring((0, 0, -0.04), 0.102, 0.012, glacier, n=11, k=5)
            ell((0, -0.014, 0.102), (0.128, 0.103, 0.164), wool, n=11, m=6)
            ell(
                (-s * 0.104, -0.056, 0.058),
                (0.059, 0.067, 0.093),
                wool,
                (0, -s * 0.374, 0),
                n=9,
                m=4,
            )
            if s > 0:
                with part("Letter", (0, -0.137, 0.199)), at(
                    (0.026, -0.137, 0.199), (0.0, 0.129, 0.0)
                ):
                    box(O, (0.448, 0.044, 0.297), bone, 0.009)
                    for t in sides:
                        beam(
                            (t * 0.211, -0.023, 0.136),
                            (0, -0.023, -0.028),
                            (0.009, 0.012),
                            "bb7b41",
                        )
                    disk((0, -0.027, -0.028), 0.052, 0.023, "b52b18", n=13)
                    disk((0, -0.042, -0.028), 0.027, 0.012, brass, n=8)
                socket("Post", (0.026, -0.137, 0.19))
    strap = [
        (-0.494, -0.362, 0.779),
        (-0.39, -0.465, 0.973),
        (-0.22, -0.528, 1.114),
        (0.009, -0.547, 1.286),
        (0.242, -0.394, 1.467),
        (0.357, -0.284, 1.511),
        (0.416, -0.123, 1.503),
        (0.41, 0.077, 1.491),
        (0.332, 0.267, 1.436),
        (0.177, 0.421, 1.374),
        (0.023, 0.488, 1.326),
        (-0.118, 0.495, 1.239),
        (-0.298, 0.431, 1.149),
        (-0.479, 0.327, 1.035),
        (-0.618, 0.164, 0.904),
        (-0.66, -0.039, 0.821),
        (-0.595, -0.292, 0.758),
    ]
    strip(strap, 0.107, 0.026, "925032", right=(0, 0, 1))
    with at((-0.491, -0.393, 0.778), (0.092, -0.21, -0.526)):
        box(O, (0.487, 0.226, 0.386), "8c3a21", 0.044)
        box((0, -0.099, 0.052), (0.494, 0.089, 0.227), "b45328", 0.031)
        box((0, -0.132, -0.024), (0.084, 0.044, 0.212), "62261a", 0.011)
        box((0, -0.157, -0.053), (0.111, 0.031, 0.077), brass, 0.009)
        disk((0, -0.171, -0.062), 0.016, 0.018, gun, n=7)
    note(letter="Letter")


def racer():
    edit(
        "Steam-bent the runners into return loops and shod them with steel. Added two mortised frames, a slatted varnished seat with copper screwheads and a braided rope around a turned grip. Separate seat marks support a passenger behind the driver."
    )
    for s in sides:
        x = 0.39 * s
        line = [
            V((x, y, z))
            for y, z in [
                (1.132, 0.092),
                (1.028, 0.053),
                (-0.826, 0.053),
                (-0.988, 0.091),
                (-1.103, 0.187),
                (-1.159, 0.311),
                (-1.173, 0.432),
                (-1.128, 0.541),
                (-1.032, 0.629),
                (-0.906, 0.669),
                (-0.799, 0.657),
                (-0.703, 0.592),
                (-0.656, 0.498),
            ]
        ]
        strip(line, 0.079, 0.082, pinewood)
        strip(
            [v - V((0, 0, 0.041)) for v in line[:3]]
            + [
                (x, -1.016, 0.051),
                (x, -1.144, 0.161),
                (x, -1.207, 0.294),
                (x, -1.219, 0.423),
            ],
            0.072,
            0.023,
            steel,
        )
        blocker((x, 0.073, 0.069), (0.079, 2.022, 0.138))
        for y in [-0.568, 0.743]:
            box((x, y, 0.286), (0.079, 0.116, 0.451), fir, 0.013)
            box((x, y, 0.144), (0.086, 0.14, 0.081), patrol, 0.011)
            cyl((x, y, 0.158), 0.024, 0.101, brass, X, n=8)
            blocker((x, y, 0.254), (0.084, 0.121, 0.438))
            stick((x, y, 0.111), (x - s * 0.206, y, 0.443), 0.016, steel, n=7)
        for z in [0.381, 0.633]:
            cyl(
                (s * 0.413, -1.164 if z < 0.5 else -1.032, z),
                0.024,
                0.071,
                brass,
                X,
                n=7,
            )
        box_span((x, -1.074, 0.083), (x, -1.074, 0.608), 0.113, 0.172)
    for y in [-0.568, 0.743]:
        box((0, y, 0.427), (0.916, 0.148, 0.106), pinewood, 0.018)
    cyl((0, -1.023, 0.608), 0.039, 0.866, fir, X, n=12)
    for j, x in enumerate(row(7, 0.127)):
        c = patrol if j not in [1, 5] else board("ecb968")
        box((x, 0.136, 0.503), (0.116, 1.84, 0.062), c, 0.011)
        for y in [-0.568, 0.743]:
            cyl((x, y, 0.533), 0.014, 0.007, brass, n=7)
    blocker((0, 0.136, 0.486), (0.876, 1.846, 0.099))
    for i, y in enumerate([-0.373, 0.448]):
        place_seat("Seat" + str(i + 1), (0, y, 0.534))
    for s in sides:
        x = 0.252 * s
        ring((x, -1.015, 0.607), 0.056, 0.019, "e99d3c", X, n=11, k=6)
        curl(
            [
                (x, -1.063, 0.608),
                (x, -1.556, 0.356),
                (0.172 * s, -1.476, 0.088),
                (0.178 * s, -1.884, 0.039),
            ],
            0.019,
            "e99d3c",
            n=7,
        )
        ring((s * 0.178, -1.891, 0.044), 0.028, 0.012, "e99d3c", X, n=9, k=5)
    cyl((0, -1.896, 0.041), 0.035, 0.443, fir, X, n=10)
    for s in sides:
        cyl((s * 0.216, -1.896, 0.041), 0.041, 0.049, patrol, X, n=10)
    socket("Pull", (0, -1.896, 0.041))
    socket("Deck", (0, 0.136, 0.534))
    note(sled=dict(width=0.848, length=1.815, rail=0.78))


def gondola():
    edit(
        "Suspended three scalloped seats from a forked bow. The padded restraint and three ski rests pivot as one, with hinge stops beyond both seats. Machined the clamp to sit over a cable with two support rollers."
    )
    frame = "M2d4250"
    for x in [-1.336, -0.451, 0.451, 1.336]:
        pipe = [
            (x, -0.486, 0.77),
            (x, -0.463, 0.674),
            (x, 0.233, 0.654),
            (x, 0.326, 0.736),
            (x, 0.392, 1.471),
        ]
        tube(pipe, 0.043, frame, n=8)
    for y in [-0.368, 0.26]:
        cyl((0, y, 0.628), 0.062, 2.914, frame, X, n=12)
    for z in [0.881, 1.289]:
        cyl((0, 0.36, z), 0.037, 2.696, steel, X, n=10)
    for y in [-0.298, 0.244]:
        box((0, y, 0.69), (2.68, 0.126, 0.088), frame, 0.011)
    for j, x in enumerate(row(3, 0.887)):
        name = "Seat" + str(j + 1)
        box((x, -0.079, 0.802), (0.872, 0.803, 0.177), "F225272", 0.076, k=2)
        box((x, -0.079, 0.869), (0.851, 0.779, 0.113), "F388bb6", 0.046, k=2)
        with at((x, 0.217, 1.236), (-0.134, 0, 0)):
            box(O, (0.869, 0.154, 0.641), "F285372", 0.061, k=2)
            box((0, -0.054, 0.005), (0.826, 0.109, 0.559), "F388bb6", 0.051, k=2)
            for delta in [-0.182, 0.182]:
                box((delta, -0.108, 0.006), (0.014, 0.012, 0.446), "F9ed2e3", 0.005)
            box((0, -0.091, 0.257), (0.737, 0.051, 0.082), "Ff3d27c", 0.022)
        place_seat(name, (x, -0.126, 0.9255))
    blocker((0, -0.084, 0.816), (2.67, 0.809, 0.22))
    blocker((0, 0.239, 1.233), (2.657, 0.21, 0.62), (-0.134, 0, 0))
    socket("Cable", (0, 0, 3.908))
    for s in sides:
        p = (1.568 * s, 0.392, 1.356)
        arch = [
            (s * 1.391, 0.27, 0.633),
            (s * 1.589, 0.359, 0.781),
            (s * 1.596, 0.403, 1.434),
            (s * 1.495, 0.541, 1.731),
            (s * 0.769, 0.344, 2.194),
            (s * 0.438, 0.306, 2.317),
            (s * 0.037, 0.271, 2.347),
        ]
        tube(arch, 0.064, frame, n=10)
        for a, b in zip(arch[1:], arch[2:]):
            bar_bound(a, b, 0.069)
        cyl(p, 0.116, 0.13, frame, X, n=12)
        cyl((1.663 * s, 0.392, 1.356), 0.071, 0.066, brass, X, n=6)
    p = V((0, 0.392, 1.356))
    with part("SafetyBar", p):
        tube(
            [
                (-1.441, 0.392, 1.356),
                (-1.441, -0.628, 1.277),
                (-1.39, -0.73, 1.261),
                (1.39, -0.73, 1.261),
                (1.441, -0.628, 1.277),
                (1.441, 0.392, 1.356),
            ],
            0.042,
            lemon,
            n=9,
        )
        for s in sides:
            cyl((1.44 * s, 0.392, 1.356), 0.087, 0.122, lemon, X, n=12)
        for x in row(3, 0.887):
            cyl((x, -0.73, 1.261), 0.068, 0.693, gun, X, n=12)
            tube(
                [(x, -0.73, 1.259), (x, -0.887, 0.437), (x, -1.053, 0.137)],
                0.031,
                frame,
                n=8,
            )
            box((x, -1.052, 0.119), (0.692, 0.169, 0.052), gun, 0.022)
            for s in sides:
                box((x + 0.276 * s, -1.052, 0.135), (0.081, 0.173, 0.047), lemon, 0.009)
            box_span((x, -0.73, 1.263), (x, -1.053, 0.154), 0.055, 0.13)
        round_post((0, -0.73, 1.261), 0.067, 2.811, X)
    motion("SafetyBar", "x", [-73, 0])
    note(display_pose={"SafetyBar": -71}, cable_radius=0.048)
    tube(
        [
            (0, 0.286, 2.278),
            (0, 0.13, 2.887),
            (0, 0.123, 3.466),
            (0.304, 0.02, 3.677),
            (0.311, 0, 3.946),
        ],
        0.077,
        frame,
        n=11,
    )
    box((0, 0.26, 2.339), (0.537, 0.191, 0.126), lemon, 0.036)
    cyl((0.297, 0, 3.908), 0.092, 0.136, frame, X, n=12)
    with part("Carriage", (0, 0, 3.908)), at(rot=(0, 0, P / 2)):
        disk((0, -0.188, 3.908), 0.069, 0.079, lemon, n=12)
        box((0, -0.119, 3.903), (0.777, 0.083, 0.146), frame, 0.023)
        for x in [-0.255, 0.255]:
            for y in [-0.086, 0.081]:
                disk((x, y, 4.048), 0.126, 0.025, frame, n=14)
            disk((x, 0, 4.048), 0.0934, 0.159, gun, n=14)
            disk((x, -0.13, 4.048), 0.037, 0.119, brass, n=8)
    socket("Hanger", (0, 0.211, 2.396))
    motion("Carriage", "x", [-23, 23])
    note(clearance=["SafetyBar", "Carriage"])


def cache_hut():
    edit(
        "Turned the box into a green trail aid cabinet with a hinged door, brass handle and two shelves. Stocked it with bandage rolls, emergency blankets, bottles, a torch and a removable grab bag under the eaves. Added roof snow and the first thaw along one corner."
    )
    case = "M1d7464"
    for s in sides:
        x = 0.572 * s
        box((x, 0.083, 0.417), (0.144, 0.212, 0.834), fir, 0.012)
        box((x, 0.083, 0.092), (0.229, 0.279, 0.184), gun, 0.016)
        blocker((x, 0.08, 0.411), (0.175, 0.228, 0.822))
        box((x, 0, 1.417), (0.077, 0.557, 1.312), patrol, 0.009)
        blocker((x, 0, 1.417), (0.078, 0.557, 1.311))
    for z in [0.79, 2.047]:
        box((0, 0, z), (1.274, 0.624, 0.079), fir, 0.009)
        blocker((0, 0, z), (1.269, 0.617, 0.079))
    box((0, 0.253, 1.43), (1.122, 0.058, 1.216), pinewood, 0.007)
    for z in [1.263, 1.635]:
        box((0, 0, z), (1.101, 0.503, 0.047), pinewood, 0.007)
    blocker((0, 0.221, 1.423), (1.069, 0.059, 1.23))
    for j, x in enumerate(row(4, 0.223)):
        if j > 1:
            with at((x, 0, 1.659)):
                turned(
                    O,
                    [(0.087, 0), (0.089, 0.193), (0.041, 0.234), (0.037, 0.274)],
                    "863624" if j == 2 else "287977",
                    n=10,
                )
                cyl((0, 0, 0.273), 0.053, 0.064, bone, n=10)
                cyl((0, 0, 0.096), 0.091, 0.094, bone, n=10)
        else:
            for y in row(2, 0.187):
                for k in range(2):
                    turned(
                        (x, y, 1.658 + 0.1407 * k),
                        [
                            (0.051, 0),
                            (0.085, 0.011),
                            (0.087, 0.128),
                            (0.078, 0.14),
                            (0.026, 0.141),
                            (0.025, 0.033),
                        ],
                        "Fffefcc",
                        n=11,
                    )
                    ring((x, y, 1.739 + 0.1407 * k), 0.084, 0.01, patrol, n=12, k=5)
    for i, x in enumerate(row(3, 0.299)):
        with at((x, 0, 1.423)):
            disk(O, 0.135, 0.361, "Fec9531" if i else "F3e6ca0", n=14)
            ring((0, -0.179, 0), 0.087, 0.012, glacier, Y, n=11, k=5)
            ring((0, -0.181, 0), 0.041, 0.011, glacier, Y, n=10, k=5)
            for s in sides:
                ring((0, 0.109 * s, 0), 0.132, 0.012, gun, Y, n=13, k=5)
    bag = (-0.083, -0.01, 0.983)
    with part("Pack", bag), at(bag):
        box(O, (0.647, 0.376, 0.302), "Fce3923", 0.048, k=2)
        tube(
            [
                (-0.133, 0, 0.129),
                (-0.133, 0, 0.209),
                (0.133, 0, 0.209),
                (0.133, 0, 0.129),
            ],
            0.019,
            gun,
            n=7,
        )
        for x in [-0.232, 0.232]:
            box((x, -0.18, 0), (0.057, 0.047, 0.293), "F3a3a34", 0.007)
        for s in [0, 1]:
            box(
                (0, -0.189, 0),
                (0.156, 0.029, 0.054) if s else (0.054, 0.021, 0.156),
                bone,
                0.005,
            )
    cyl((0.373, 0, 0.979), 0.067, 0.309, gun, n=12)
    cyl((0.373, 0, 1.129), 0.097, 0.123, lemon, n=12, r2=0.076)
    # Painted identification is readable through drifting snow.
    a = Print("186259", 512, 512)
    a.rect("f7f0d5", 50, 50, 94, 94, 4)
    a.rect("207965", 50, 50, 90, 90, 3)
    a.rect(bone, 50, 61, 17, 49)
    a.rect(bone, 50, 61, 51, 16)
    a.text(bone, "FIRST AID", 50, 21, 76, 10)
    hinge = (-0.596, -0.367, 1.421)
    for z in [0.978, 1.846]:
        box((-0.594, -0.307, z), (0.068, 0.114, 0.091), gun, 0.009)
        cyl((-0.596, -0.367, z), 0.031, 0.103, brass, n=9)
    with part("Door", hinge):
        plate((0.002, -0.359, 1.419), 1.071, 1.109, 0.086, 0.027, case)
        for z in [1.087, 1.737]:
            cyl((-0.596, -0.367, z), 0.036, 0.113, gun, n=10)
            box((-0.529, -0.37, z), (0.138, 0.038, 0.06), brass, 0.006)
        tube(
            [
                (0.46, -0.381, 1.306),
                (0.46, -0.481, 1.334),
                (0.46, -0.481, 1.543),
                (0.46, -0.381, 1.562),
            ],
            0.022,
            brass,
            n=8,
        )
        blocker((0, -0.361, 1.419), (1.07, 0.09, 1.113))
    motion("Door", "y", [-108, 0])
    note(clearance=["Door"], display_pose={"Door": -99}, cabinet="Pack")
    for s in sides:
        with at((0.383 * s, 0, 2.258), (0, 0.397 * s, 0)):
            box(O, (0.891, 0.987, 0.106), fir, 0.012)
            box((0, 0, 0.131), (0.947, 1.029, 0.19), glacier, 0.087, k=2)
            for j in range(3):
                icicle(
                    (s * 0.397, 0.278 * j - 0.311, 0.053),
                    0.031,
                    0.111 + 0.143 * abs(sin(j)),
                )
    poly([(-0.64, 2.071), (0.64, 2.071), (0, 2.376)], 0, 0.718, board("a55d31"), F)
    blocker((0, 0, 2.241), (1.473, 0.902, 0.379))


def snow_fence():
    edit(
        "Leaned the louvres back on four steel shoes and real diagonal braces. Added buried anchors, a run of windblown snow with icicles, boundary pennants and a printed avalanche panel. Ends are clear for another five-and-a-half metre bay."
    )
    angle = -0.211
    for x in row(4, 1.696):
        for y in [-0.174, 1.691]:
            box((x, y, 0.099), (0.284, 0.387, 0.198), gun, 0.022)
            for s in sides:
                cyl((x + 0.097 * s, y, 0.191), 0.026, 0.054, steel, n=7)
        a = (x, -0.17, 0.06)
        b = (x, 0.448, 2.943)
        c = (x, 1.692, 0.132)
        d = (x, 0.357, 2.514)
        beam(a, b, 0.134, alpine_blue, 0.011)
        box_span(a, b, 0.134)
        beam(c, d, 0.123, gun, 0.011)
        box_span(c, d, 0.121)
        stick((x, -0.11, 0.344), (x, 1.511, 0.32), 0.029, steel, n=8)
        for s in [0, 1]:
            cyl((x, 0.373, 2.43 + 0.091 * s), 0.047, 0.23, brass, X, n=8)
    with at((0, -0.274, 0), (angle, 0, 0)):
        for j in range(7):
            z = 0.43 + 0.393 * j
            box((0, 0, z), (5.472, 0.127, 0.261), board(vary("9f5431", 0.176)), 0.016)
            blocker((0, 0, z), (5.471, 0.131, 0.267))
            for x in row(4, 1.696):
                box((x, -0.064, z), (0.109, 0.033, 0.206), gun, 0.007)
                for s in sides:
                    disk((x, -0.09, z + s * 0.059), 0.023, 0.039, steel, n=7)
        spans = []
        for i in range(27):
            x = (i - 13) * 0.213
            v = 0.193 - 0.11 * abs(i / 13 - 1) ** 7 + 0.046 * cos(2.371 * x)
            spans.append(
                [
                    (x, y, 2.911 + k * v)
                    for y, k in [
                        (0.118, -0.081),
                        (0.176, 0.4),
                        (0.127, 0.87),
                        (-0.104, 1.01),
                        (-0.221, 0.57),
                        (-0.23, -0.07),
                        (-0.18, -0.318),
                        (-0.118, -0.207),
                        (-0.089, -0.064),
                    ]
                ]
            )
        skin(spans, "eaf3ff")
        for i in range(15):
            icicle(
                (spread(-2.613, 2.602), -0.168, 2.947),
                spread(0.017, 0.038),
                spread(0.119, 0.354),
            )
        a = Print("ffb635", 256, 256)
        a.line("2e2630", 5, (50, 95), (95, 51), (50, 5), (5, 51), loop=True)
        a.fill("2e2630", [(20, 46), (46, 76), (63, 55), (68, 61), (79, 46)])
        for x, y, r in [
            (37, 38, 4),
            (53, 42, 3),
            (47, 31, 5),
            (61, 32, 3),
            (58, 23, 2),
        ]:
            a.disk(gun, x, y, r)
        box((-1.694, -0.069, 1.61), (0.196, 0.029, 0.243), gun, 0.008)
        plate(
            (-1.694, -0.103, 1.61),
            0.744,
            0.744,
            0.052,
            edge=gun,
            loop=[(0, 0.39), (-0.39, 0), (0, -0.39), (0.39, 0)],
        )
    for s in sides:
        x = s * 2.537
        cyl((x, 0.431, 3.114), 0.025, 0.74, gun, n=7)
        poly([(x, 3.133), (x, 3.464), (x - s * 0.471, 3.351)], -0.426, 0.034, patrol, F)
        socket("NextL" if s < 0 else "NextR", (s * 2.792, 0, 0))


def return_tubes():
    edit(
        "Wrapped three snow tubes around a return post. Each tube has a welded black sliding surface, a band of colour, double handles, reinforcement patches and valve. Staggered the straps so the yellow top ring can lift free."
    )
    press(
        O,
        [
            (0, 1.326, 1.326, 0.284),
            (0.084, 1.326, 1.326, 0.276),
            (0.137, 1.163, 1.163, 0.248),
        ],
        fir,
        n=4,
    )
    blocker((0, 0, 0.067), (1.221, 1.221, 0.132))
    cyl((0, 0, 0.969), 0.106, 1.752, pinewood, n=14)
    round_post((0, 0, 0.937), 0.109, 1.844)
    cyl((0, 0, 1.78), 0.127, 0.083, patrol, n=14)
    cyl((0, 0, 1.836), 0.119, 0.051, lemon, n=14)
    ell((0, 0, 1.862), (0.143, 0.141, 0.079), glacier, n=12, m=6)
    for j, c in enumerate([lagoon, patrol, lemon]):
        p = (0, 0, 0.345 + 0.4158 * j)
        with part("Tube", p) if j == 2 else nullcontext(), at(
            p, (0, 0, [-0.742, 0.494, -0.241][j])
        ):
            profile = [
                (0.317, -0.104),
                (0.397, -0.171),
                (0.536, -0.206),
                (0.691, -0.17),
                (0.787, -0.093),
                (0.813, 0),
                (0.791, 0.082),
                (0.691, 0.173),
                (0.547, 0.209),
                (0.415, 0.174),
                (0.304, 0.107),
                (0.281, 0.018),
            ]
            turned(
                O,
                profile,
                c,
                n=40,
                closed=True,
                shade=lambda a, r, z, k: (
                    gun
                    if k < 4
                    else (
                        bone
                        if int(round(a * 20 / P)) % 10 in (2, 3, 4)
                        else tone(c, 0.911 + 0.19 * z + 0.049 * cos(8 * a))
                    )
                ),
            )
            ring((0, 0, -0.087), 0.793, 0.016, gun, n=32, k=5)
            ring((0, 0, 0.01), 0.813, 0.014, tone(c, 0.61), n=32, k=5)
            for s in sides:
                # Put both handles on the shoulder, outside the contact patch.
                with at((s * 0.774, 0, 0.122), (0, 0.923 * s, 0)):
                    box(O, (0.171, 0.397, 0.026), gun, 0.01)
                    tube(
                        [
                            (0, -0.143, 0),
                            (0, -0.114, 0.097),
                            (0, 0.114, 0.097),
                            (0, 0.143, 0),
                        ],
                        0.029,
                        gun,
                        n=7,
                    )
                    cyl((0, 0, 0.097), 0.037, 0.183, "F263749", Y, n=9)
                    for y in sides:
                        cyl((0, y * 0.172, 0.014), 0.019, 0.018, steel, n=8)
            with at((0.467, -0.653, 0.026), axes((0.51, -0.861, 0.116))):
                cyl(O, 0.048, 0.044, gun, n=9)
                cyl((0, 0, 0.033), 0.026, 0.046, brass, n=8)
            if j == 2:
                socket("Grab", (0.847, 0, 0.168))
            else:
                round_post(O, 0.801, 0.407)
    note(tube="Tube")
