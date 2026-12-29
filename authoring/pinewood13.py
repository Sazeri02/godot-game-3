"""Cedar country. Built around a flume, the old weir and Pinewood Halt."""

from sights13 import *
from growth import rough_bark, cloud, axis_at, spread, shrub_rose, petal, leafy_pad
from conifers import spray, spire

miller = board("8e4c32")
douglas = "1f6450"
shinywater = "W55c2d0"
chalkwater = "Wbbecdf"
foamwhite = "ebfff1"
timberstone = "97887c"


def chop(p, r, length, grain="89452d"):
    with at(p):
        rough_bark(
            [
                (0, k * length, 0)
                for k in [-0.5, -0.469, -0.32, 0.143, 0.382, 0.48, 0.5]
            ],
            [r * x for x in [0.917, 1.015, 0.967, 0.947, 0.971, 0.949, 0.897]],
            grain,
            n=16,
            fluting=0.059,
        )
        for t in sides:
            with at((0, t * length * 0.5, 0), rot=(0, 0, P if t > 0 else 0), scale=r):
                disk(O, 0.817, 0.046, "eda762", n=18, b=0.007)
                disk((-0.053, -0.021, 0.067), 0.532, 0.022, "dd9852", n=16, b=0.005)
                path = []
                for j in range(46):
                    a = j * 0.373
                    path.append(
                        (
                            (0.021 + 0.0144 * j) * cos(a) - 0.046,
                            -0.032,
                            (0.022 + 0.015 * j) * sin(a) + 0.044,
                        )
                    )
                tube(path, 0.014, "b36130", n=5)
                for j, a in enumerate([0.224, 2.971, -1.219]):
                    with at(rot=(0, a, 0)):
                        poly(
                            [
                                (-0.041, 0.816),
                                (0.011, 0.521 + j * 0.071),
                                (0.027, 0.814),
                            ],
                            0.025,
                            0.022,
                            "825031",
                            F,
                        )
        for t in sides:
            ring((0, length * 0.312 * t, 0), r * 0.996, 0.033, steel, Y, n=16, k=6)


def foam(p, sx=1, sy=1, h=0.242):
    with at(p, scale=(sx, sy, h)):
        for j in range(9):
            a = j * 2.387
            ell(
                (0.722 * sin(a), 0.691 * cos(a), 0.233 * abs(cos(2 * a))),
                (0.321, 0.407, 0.641 + 0.342 * sin(1.267 * j)),
                stain(foamwhite, 0.053),
                n=7,
                m=4,
            )
        ell((0, 0, 0.202), (0.681, 0.837, 1), chalkwater, n=10, m=5)


def flume():
    edit(
        "Rebuilt the trough on framed bents, with a cut log bound in hoop iron. It slides along the true incline over turquoise water. A rack at the side accepts the full timber bundle. The eddies mark the start of the catch pool."
    )
    pitch = atan(0.459)
    base0 = 0.921
    dock = -2.483
    length = 10.106
    # Timber-framed pool and end-stop.
    box((0, -4.379, 0.373), (5.275, 4.392, 0.746), miller, 0.066)
    box((0, -4.374, 0.743), (4.884, 4.037, 0.346), shinywater, 0.079)
    base_box(5.241, 4.357, 0.918, 0, 0, -4.37)
    with at((0, -4.379, 0)):
        for j, d in four_sides(5.068, 4.187):
            if j == 2:
                continue
            box(
                (0, 0, 0.712),
                (d + (0.253 if j == 0 else 0.169), 0.209, 0.754),
                miller,
                0.019,
            )
            box((0, 0, 1.106), (d + 0.292, 0.324, 0.116), biscuit, 0.021)
            for x in row(4, (d - 0.292) / 3):
                box((x, -0.141, 0.555), (0.118, 0.136, 1.022), gun, 0.021)
                bolt((x, -0.218, 0.892), 0.045, F, chrome)
        for s in sides:
            box((s * 2.024, 2.107, 0.772), (1.263, 0.29, 0.718), miller, 0.039)
    socket("Splash", (0, dock, base0))
    for i in range(4):
        path = [
            (
                (0.861 + i * 0.348) * cos(a * P / 14),
                dock - 0.394 - (1.574 + i * 0.547) * sin(a * P / 14),
                0.919,
            )
            for a in range(15)
        ]
        tube(path, 0.022 + 0.008 * (i % 2), foamwhite, n=5)
    for t in sides:
        foam((t * 0.902, dock - 0.279, 0.974), 0.754, 0.613, 0.361)
        for k in [0, 1, 2]:
            path = bez(
                [
                    (t * 0.694, dock - 0.211, 0.94),
                    (t * (1.311 + k * 0.211), dock - 0.572, 1.338 + 0.164 * k),
                    (t * (1.551 + k * 0.176), dock - 1.291 + k * 0.247, 0.872),
                ],
                9,
            )
            tube(path, 0.041, chalkwater, n=6)
    for j in range(5):
        y = -1.892 + j * 2.122
        z = base0 + (y - dock) * tan(pitch) - 0.341
        for s in sides:
            x = s * 1.286
            box((x, y, 0.183), (0.733, 0.714, 0.366), timberstone, 0.048)
            box((x, y, z * 0.5), (0.284, 0.273, z), umberbeam, 0.024)
            box((x, y, 0.419), (0.364, 0.367, 0.201), gun, 0.016)
            if j:
                beam(
                    (x, y - 2.122, z - 0.971),
                    (x, y, 0.338),
                    (0.167, 0.181),
                    miller,
                    0.023,
                )
            base_box(0.539, 0.578, z + 0.037, 0, x, y)
        beam((-1.753, y, z), (1.753, y, z), (0.323, 0.231), miller, 0.031)
        if j and j != 1:
            for s in sides:
                beam(
                    (1.287 * s, y + 0.111, 0.368),
                    (-1.287 * s, y + 0.111, z - 0.119),
                    0.142,
                    miller,
                    0.018,
                )
    with at((0, dock, base0), rot=(pitch, 0, 0)):
        box((0, length * 0.5, -0.251), (3.049, length, 0.226), umberbeam, 0.034)
        box((0, length * 0.5, -0.073), (2.566, length, 0.147), shinywater, 0.024)
        for t in sides:
            x = t * 1.456
            for z in [-0.113, 0.158, 0.43]:
                box(
                    (x, length * 0.5, z),
                    (0.365, length + 0.022, 0.288),
                    stain(miller),
                    0.013,
                )
            box(
                (x, length * 0.5, 0.657), (0.437, length + 0.159, 0.186), biscuit, 0.032
            )
            for i in range(8):
                y = 0.398 + i * (length - 0.796) / 7
                box((x, y, 0.207), (0.465, 0.173, 1.111), gun, 0.026)
                disk((x + t * 0.231, y, 0.476), 0.069, 0.093, chrome, X, n=9)
            for j in range(4):
                x0 = t * (0.819 + 0.095 * j)
                y0 = 0.528 + j * 1.246
                p = [
                    (x0 + 0.017 * sin(k * 1.897), y0 + 0.747 * k, 0.006)
                    for k in range(8)
                ]
                tube(p, 0.017, foamwhite if j % 2 == 1 else chalkwater, n=5)
        p = (0, 5.442, 0.521)
        with part("ChuteLog", p):
            chop(p, 0.484, 3.125)
        oblique("ChuteLog", (0, -1, 0), [-2.798, 3.701], "slide")
        animate("ChuteLog", 0.092, start=0.4515, wave=3.2495)
    # Saplings are collected on a skid beside the launch steps, away from the chute.
    with at((2.996, 0.637, 0)):
        for s in sides:
            for t in sides:
                box(
                    (s * 0.699, t * 1.406, 0.384),
                    (0.193, 0.263, 0.768),
                    umberbeam,
                    0.023,
                )
            box((s * 0.687, 0, 0.713), (0.244, 3.659, 0.206), miller, 0.019)
        for y in row(10, 0.364):
            box((0, y, 0.843), (1.971, 0.354, 0.124), stain(biscuit), 0.019)
        dropoff("Skid", (0, 0, 0.905), 277)
        base_box(1.933, 3.611, 0.904)
    socket("Entry", (0, -7.112, 0))


def weir():
    edit(
        "Gave each of the five sluices a full lift, independent threaded spindle, marked gauge and riveted steel face. The wet apron has stone piers, spillways and standing foam. A narrow service deck reaches the controls from the east ladder."
    )
    pitch = 2.773
    finish = "aa9e87"
    bottom = 0.707
    for j in range(6):
        x = (j - 2.5) * pitch
        with at((x, 0, 0)):
            # The apron buttresses break the water as it leaves each gate.
            sections(
                [
                    (0, 0.516, 2.419, -0.094),
                    (0.298, 0.551, 2.454, -0.084),
                    (0.481, 0.471, 2.347, -0.047),
                    (1.419, 0.438, 2.109, 0.1),
                    (3.772, 0.417, 1.341, 0.224),
                    (5.375, 0.397, 1.183, 0.254),
                ],
                finish,
                n=12,
                q=0.309,
                shade=lambda p, j, a: tone(finish, 0.786 + 0.243 * j / 5),
            )
            box((0, 0.238, 5.311), (0.922, 2.513, 0.295), sillstone, 0.038)
            for k in range(3):
                z = 0.498 + 1.451 * k
                y = -2.224 + 0.398 * (z - 0.482)
                box(
                    (0, y, z), (0.766, 0.177, 0.241), timberstone, 0.026, (-0.312, 0, 0)
                )
            box((0, -0.677, 5.497), (0.331, 0.431, 0.18), gun, 0.022)
            base_box(0.887, 3.842, 5.37, 0, 0, 0.057)
        if j == 5:
            break
        mid = x + pitch * 0.5
        name = f"Floodgate{j}"
        with at((mid, 0, 0)):
            box((0, 0.83, 0.304), (2.294, 2.847, 0.608), "78716e", 0.046)
            box((0, -1.313, 0.484), (2.341, 4.146, 0.447), shinywater, 0.077)
            base_box(2.173, 4.173, 0.707, 0, 0, -1.333)
            for s in sides:
                box((s * 0.961, -0.168, 2.814), (0.179, 0.382, 4.591), gun, 0.025)
                for i in range(10):
                    box(
                        (s * 0.961, -0.365, 0.994 + 0.353 * i),
                        (0.109, 0.054, 0.049),
                        gold if i % 3 else porcelain,
                        0.007,
                    )
            stem = (0, -0.164, 1.963)
            with part(name, stem):
                box(stem, (1.706, 0.186, 2.422), gloss("27778a"), 0.041)
                for k in range(5):
                    z = 0.966 + k * 0.474
                    box((0, -0.298, z), (1.721, 0.184, 0.132), gun, 0.016)
                    for s in sides:
                        disk((s * 0.719, -0.388, z), 0.046, 0.077, chrome, n=8, b=0.009)
                for s in sides:
                    beam(
                        (s * 0.703, -0.273, 2.873),
                        (0, -0.273, 1.947),
                        0.091,
                        "5eafbb",
                        0.009,
                    )
                cyl((0, -0.162, 4.528), 0.091, 2.884, chrome, n=11)
                for i in range(8):
                    cyl(
                        (0, -0.162, 5.232 + 0.089 * i), 0.114, 0.053, gun, n=10, b=0.008
                    )
                cyl((0, -0.162, 5.975), 0.136, 0.084, brass, n=9)
                base_box(1.689, 0.241, 2.41, 0.76, 0, -0.176, node=name)
            motion(name, "y", [0, 2.021], "slide")
            animate(name, 0.038 + 0.005 * j, start=1.0105, wave=0.961, phase=0.217 * j)
            # The footbridge is split over the rising threaded shaft.
            for x1 in [-0.629, 0.629]:
                box((x1, -0.211, 5.376), (0.899, 1.082, 0.218), biscuit, 0.019)
            ring((0, -0.162, 5.564), 0.267, 0.076, red, Z, n=16, k=5)
            for s in sides:
                box((s * 0.331, -0.162, 5.459), (0.144, 0.171, 0.342), gun, 0.014)
            if j != 3:
                foam((0, -2.953, bottom), 0.884, 0.391, 0.146 + 0.074 * (j % 2))
            for v in range(3):
                x1 = sin((v + j) * 2.391) * 0.776
                path = [
                    (x1 + 0.047 * sin(k * 1.848), -0.642 - k * 0.413, 0.711)
                    for k in range(7)
                ]
                tube(path, 0.031, chalkwater, n=5)
    for y in [0.728, 1.297]:
        box((0, y, 5.384), (14.612, 0.561, 0.251), biscuit, 0.024)
    for s in sides:
        with at((0, 0.398 + s * 1.158, 5.478)):
            for x in row(11, pitch / 2):
                cyl((x, 0, 0.487), 0.037, 1.112, iron, n=9)
            for z in [0.511, 1.012]:
                cyl((0, 0, z), 0.057, 14.179, gun, X, n=10)
    with at((7.731, 0.348, 0)):
        for s in sides:
            x = 0.039
            y = s * 0.313
            cyl((x, y, 3.117), 0.051, 6.232, gun, n=10)
            for z in [0.994, 3.527, 5.331]:
                beam((x, y, z), (-0.512, y, z), 0.074, gun, 0.011)
        for j in range(15):
            cyl((0, 0, 0.342 + j * 0.345), 0.037, 0.638, steel, Y, n=8)
        socket("Ladder", (0.531, 0, 0))
    # Two emergency floats and a measuring staff on the footbridge.
    for x in [-4.17, 4.17]:
        with at((x, -0.859, 5.946)):
            ring(O, 0.31, 0.093, red, F, n=20, k=7)
            for j in range(4):
                arc(O, 0.311, 0.097, porcelain, j * P / 2, j * P / 2 + 0.27, F, 4, 7)
    socket("Entry", (0, -4.052, 0))


def canopy(p, r, c="729849", count=5):
    """Break a canopy into overlapping, unevenly lifted fans of foliage."""
    with at(p, scale=r):
        cloud(O, (1.066, 0.97, 0.734), c, crag=0.191)
        phase = spread(0, 6)
        for i in range(count):
            a = T * i / count + phase
            h = 0.062 + 0.216 * cos(a * 2.38)
            c1 = stain(c, 0.149)
            cloud(
                radial(a, 0.963, h),
                (0.871, 0.687, 0.571),
                c1,
                rot=(0, -0.147, a),
                order=10,
                crag=0.179,
                peak=0.21,
            )
            cloud(
                radial(a + 0.061, 1.422, h + 0.013),
                (0.583, 0.414, 0.324),
                stain(c1),
                rot=(0, -0.243, a),
                order=8,
                facets=4,
            )
            cloud(
                radial(a + 0.524, 0.736, h + 0.376),
                (0.582, 0.651, 0.514),
                tone(c, 1.087),
                order=8,
            )
        cloud((0.167, 0.093, 0.643), (0.891, 0.79, 0.642), tone(c, 1.125), order=10)


def bole(path, r, color="88462d", n=12):
    rough_bark(path, r, color, n=n)
    p0 = V(path[0])
    for i in range(6):
        a0 = i * T / 6 + spread(-0.181, 0.183)
        u = r[0] * spread(1.524, 2.128)
        if r[0] > 1 and p0.x * cos(a0) < 0:
            u = min(u, abs(p0.x) - 2.306)
        rough_bark(
            [
                p0 + radial(a0, 0.537 * r[0], 1.395 * r[0]),
                p0 + radial(a0, 0.866 * r[0], 0.49 * r[0]),
                p0 + radial(a0 + 0.111, u * 0.795, 0.167 * r[0]),
                p0 + radial(a0 + 0.179, u, 0.041 * r[0]),
            ],
            [t * r[0] for t in [0.361, 0.352, 0.152, 0.053]],
            stain(color),
            n=7,
        )
    post_box(p0, r[0], path[2][2] - path[0][2])


def ranger_hut():
    edit(
        "Forked three living trunks around the cedar cabin and let the walk project through the canopy. The front elevator has four independent rope spans and a tray that stays level all the way up to the veranda."
    )
    z = 5.667
    w = 9.683
    d = 6.497
    # A deck bolted to the trees with two pairs of knee braces below.
    for i, (x, y, h) in enumerate(
        [(-3.784, -1.726, 13.582), (3.998, 1.417, 14.471), (-3.341, 2.337, 12.197)]
    ):
        lean = 1 if x > 0 else -1
        path = [
            (x, y, 0.009),
            (x + lean * 0.087, y, 1.116),
            (x - 0.108 * lean, y + 0.053, z - 0.345),
            (x + 0.134 * lean, y, z + 3.201),
            (x + 0.286 * lean, y + 1.169, h),
        ]
        bole(path, [0.68, 0.497, 0.379, 0.267, 0.192])
        for j in range(3):
            a = j * T / 3 + 0.226 * i
            p = V(path[3]).lerp(V(path[4]), 0.416)
            q = V(path[-1]) + radial(a, 1.797 * cos(a * 0.519 + 1.372), -0.646)
            rough_bark(
                [p, p.lerp(q, 0.436) + radial(a, 0.281), q], [0.211, 0.169, 0.084], n=9
            )
            cloud(q, (1.784, 1.495, 1.226), stain("3e7539"), order=10)
        canopy(path[-1], 2.228, ["679842", "508d45", "527d34"][i], 5)
        beam(
            (x, y, z - 2.266), (x - lean * 2.21, y, z - 0.191), 0.249, pitchpine, 0.016
        )
        beam(
            (x, y, z - 2.185),
            (x, y - copysign(1.667, y), z - 0.289),
            0.271,
            umberbeam,
            0.023,
        )
    for x in row(7, 1.464):
        box((x, 0, z - 0.229), (0.161, d, 0.234), umberbeam, 0.011)
    for y in row(22, 0.295):
        box((0, y, z - 0.069), (w, 0.289, 0.138), stain(pitchpine), 0.007)
    for j, span in four_sides(w, d):
        with at((0, 0, z - 0.036)):
            if j == 0:
                for x, s in [(-3.37, 2.859), (0.138, 2.619), (4.635, 0.391)]:
                    with at((x, 0, 0)):
                        garden_rail(s, 1.058, biscuit, "cross")
            elif j == 2:
                with at((-1.179, 0, 0)):
                    garden_rail(span - 2.301, 0.967, biscuit, "cross")
                box((4.183, 0, 0.435), (1.299, 0.142, 0.861), miller, 0.023)
            else:
                garden_rail(span, 1.019, biscuit, "cross")
    base_box(w, d, 0.323, z - 0.323)
    with at((0.226, 0.551, z)):
        w0 = 5.136
        d0 = 3.872
        h0 = 2.887
        row0 = [hatch(0, 1.47, 0.929, 1.178, "shut", douglas)]
        level(
            w0,
            d0,
            0,
            h0,
            board("df965e"),
            [
                [
                    entry(
                        -1.334,
                        1.17,
                        h=2.219,
                        c=douglas,
                        key="Hut",
                        stepstone=False,
                        number="5",
                    ),
                    hatch(0.873, 1.821, 0.898, 1.224, "hood", juniper, pot=True),
                ],
                row0,
                [hatch(0.176, 2.398, 0.891, 1.34, "hood")],
                row0,
            ],
            beam_c=umberbeam,
            cornice=miller,
        )
        gable(
            w0,
            d0,
            h0,
            2.083,
            board("dd9560"),
            "22605e",
            over=0.472,
            rim=umberbeam,
            ends="struts",
            profile="seam",
        )
        box((0, 1.34, 0.433), (1.486, 0.831, 0.853), umberbeam, 0.031)
        box((0, 1.34, 0.88), (1.63, 0.997, 0.117), biscuit, 0.032)
        lantern_bracket((-0.349, -2.019, 2.242), 1.147)
        socket("Platform", (-0.543, -2.916, 0))
    # Ladder ends in the open bay by the door.
    for t in sides:
        beam(
            (-1.511 + t * 0.429, -4.862, 0.022),
            (-1.511 + t * 0.429, -3.169, z + 0.818),
            (0.138, 0.135),
            miller,
            0.008,
        )
    for i in range(17):
        h = 0.302 + 0.332 * i
        box(
            (-1.511, -4.862 + h * 1.693 / (z + 0.818), h),
            (1.063, 0.178, 0.108),
            biscuit,
            0.017,
        )
    socket("Entry", (-1.51, -5.716, 0))
    with at((2.934, -4.292, 0)):
        h = z + 2.246
        for t in sides:
            box((t * 1.233, 1.463, z + 0.938), (0.219, 0.217, 2.341), umberbeam, 0.037)
            beam(
                (t * 1.233, 1.519, z + 0.72),
                (t * 1.233, 0.532, h),
                0.167,
                miller,
                0.021,
            )
            box((t * 1.233, 0.351, h + 0.011), (0.227, 2.237, 0.228), miller, 0.036)
        lines = []
        length = h - 0.555
        for j, tx in enumerate([-1, 1]):
            for k, ty in enumerate([-1, 1]):
                name = f"Line{j}{k}"
                x = tx * 1.014
                y = ty * 0.728
                with at((x, y, h - 0.041)):
                    with part(name):
                        cyl(
                            (0, 0, -length * 0.5),
                            0.021,
                            length - 0.002,
                            "d6a062",
                            n=8,
                            b=0,
                        )
                lines.append(dict(cable=name, driver="Lift", length=round(length, 5)))
        for t in sides:
            box((0, t * 0.727, h + 0.07), (2.626, 0.187, 0.196), miller, 0.014)
        with part("Lift", (0, 0, 0.514)):
            for y in row(7, 0.243):
                box((0, y, 0.14), (2.228, 0.237, 0.116), stain(biscuit), 0.012)
            for t in sides:
                box((0, t * 0.732, 0.063), (2.241, 0.137, 0.108), gun, 0.012)
                for q in sides:
                    box(
                        (t * 1.014, q * 0.728, 0.317),
                        (0.176, 0.171, 0.374),
                        iron,
                        0.014,
                    )
            base_box(2.241, 1.71, 0.197, node="Lift")
            dropoff("Hoist", (0, 0, 0.198), 227)
        motion("Lift", "y", [0, z - 0.198], "slide")
        animate("Lift", 0.043, start=(z - 0.198) / 2, wave=(z - 0.198) / 2, phase=-0.25)
        note(falls=lines)


def shelf_fungi(p, s, a):
    with at(p, rot=(0, 0, a), scale=s):
        for i, (x, y, z, b) in enumerate(
            [
                (0.038, -0.199, -0.217, 0.821),
                (0.196, -0.033, 0.122, 1),
                (-0.222, 0.066, 0.412, 0.679),
            ]
        ):
            with at(
                (x, y - 0.151, z), rot=(0, 0.107 * sin(i * 2.35), i * 0.119), scale=b
            ):
                stick(
                    (0, -0.271, -0.029), (0, 0.676, -0.029), 0.042, "b25f32", 0.069, n=7
                )
                sections(
                    [
                        (-0.112, 0.237, 0.167),
                        (-0.068, 0.437, 0.321),
                        (0.0, 0.457, 0.33),
                        (0.039, 0.411, 0.319),
                        (0.106, 0.301, 0.207),
                        (0.119, 0.113, 0.142),
                    ],
                    "d76f42",
                    n=10,
                    shade=lambda p, k, a: [
                        "f9ddac",
                        "fff0cd",
                        "e59949",
                        "ce6236",
                        "a9442f",
                        "7f352b",
                    ][k],
                )


def elder_arch():
    edit(
        "Fitted the passage between two ancient trunks growing into one another above the lane. The sunlit crown leans east. Roots, shelves of fungus and the moss change from one side to the other. A brass route lantern swings above the road."
    )
    for s in sides:
        p = (s * 4.698, s * 0.216, 0.018)
        trunk = [
            p,
            (s * 4.859, s * 0.173, 1.003),
            (s * 4.513, 0, 4.362),
            (s * 3.786, s * 0.157, 6.996),
            (s * 2.231, s * 0.49, 8.628),
            (0.712 * s, s * 0.511, 10.372),
            (-1.382 * s, 1, 13.288),
        ]
        bole(trunk, [1.78, 1.551, 1.421, 1.536, 1.614, 1.25, 0.651], "753b2a", n=17)
        for j in range(4):
            a = j * T / 4 - 0.317 * s
            x = s * (3.647 + 0.204 * j)
            r = spread(2.539, 3.376)
            q = V((x + 0.917 * s, 0.0, 11.704 + 0.977 * j)) + radial(a, 1.925)
            root = V(trunk[3]).lerp(V(trunk[4]), 0.195 * j)
            rough_bark(
                [root, root.lerp(q, 0.448) + V((s * 0.794, 0.481, 0)), q],
                [0.728 - 0.071 * j, 0.511, 0.204],
                "8e4e35",
                n=10,
            )
            canopy(q, r * 0.687, ["5a8734", "829a37", "46863e", "839d33"][j], 4)
        for j in range(4):
            a = P / 2 * (j - 1) + 0.194 * s
            cloud(
                V(p) + radial(a, 1.539, 0.237),
                (0.998, 0.697, 0.452),
                stain("87a649"),
                rot=(0, 0.015, a),
                order=10,
            )
        shelf_fungi((4.447 * s, -1.147, 2.073 + 0.402 * s), 1.235, -0.498 * s)
        shelf_fungi((4.908 * s, 1.234, 1.718 - 0.487 * s), 0.959, P - 0.265 * s)
        # A tributary bends over the span, carrying the lamp hanger.
        path = [
            V(trunk[3]),
            V((s * 2.601, -0.177, 7.875)),
            V((s * 1.778, -0.313, 8.479)),
            V((0.0, -0.344, 8.823)),
        ]
        rough_bark(path, [0.764, 0.681, 0.644, 0.517], "824530", n=13)
        for i in range(4):
            v = path[1].lerp(path[3], 0.194 * i) + V((0, -0.483, 0.251))
            cloud(v, (0.842, 0.529, 0.421), "689337", order=8)
    canopy((1.053, 0.179, 14.706), 2.934, "76a141", 6)
    p = (0, -1.053, 7.206)
    stick((0, -0.566, 8.627), (0, -1.053, 7.277), 0.043, gun, n=7)
    with part("Lantern", p), at(p):
        ring((0, 0, -0.092), 0.119, 0.034, brass, F, n=13, k=6)
        turned(
            O,
            [(0.475, -0.464), (0.401, -0.417), (0.205, -0.311), (0.121, -0.218)],
            douglas,
            n=8,
        )
        cyl((0, 0, -0.813), 0.371, 0.744, lamp, n=8, b=0.088)
        for j in range(8):
            stick(
                radial(j * P / 4, 0.357, -1.162),
                radial(j * P / 4, 0.389, -0.427),
                0.035,
                iron,
                n=6,
            )
        cyl((0, 0, -1.196), 0.39, 0.136, douglas, n=8, b=0.051)
        ell((0, 0, -1.318), 0.113, brass, n=9)
    motion("Lantern", "x", [-18, 18])
    animate("Lantern", 0.27, wave=18)
    crossing(3.971, 4.114, 4.658)


def balsam(p, h, r, c):
    with at(p):
        rough_bark(
            [(0, 0, 0), (0, 0, 0.777), (0.074, 0.016, h * 0.79)],
            [r * 0.142, r * 0.113, r * 0.052],
            "914e34",
            n=11,
        )
        for i in range(4):
            width = r * (1 - 0.163 * i)
            z = (0.183 + 0.144 * i) * h
            spire(
                (0, 0, z - 0.074 * h),
                h * (0.353 - 0.032 * i),
                width,
                c,
                split=7,
                bend=0.024,
            )
            for j in range(7):
                a = T * j / 7 + 1.271 * i
                t = radial(
                    a, width * spread(0.976, 1.206), z - h * spread(0.001, 0.038)
                )
                spray(
                    (0, 0, z + 0.119 * h),
                    t,
                    width * 0.291,
                    0.067 * h,
                    stain(c),
                    knee=0.17,
                    style=2,
                )
        spire((0.065, 0.01, h * 0.62), h * 0.381, r * 0.588, tone(c, 1.08), split=6)
        post_box(O, r * 0.68, h * 0.6)


def bear_sign():
    cinnamon = "b66438"
    muzzle = "efbc7d"
    oval_form(
        (0, 0.015, 0),
        (1.376, 0.548, 1.119),
        cinnamon,
        q=0.823,
        n=19,
        m=10,
        shade=lambda a: tone(cinnamon, 1 + a.z * 0.164),
    )
    for s in sides:
        p = (s * 1.047, -0.018, 0.778)
        oval_form(p, (0.51, 0.248, 0.551), "88452d", (0, 0.107 * s, 0), n=12)
        oval_form((p[0], -0.191, p[2]), (0.338, 0.132, 0.343), muzzle, n=12)
        tube(
            [
                (
                    s * (0.416 + 0.137 * cos(a * P / 8)),
                    -0.535,
                    0.114 + 0.129 * sin(a * P / 8),
                )
                for a in range(9)
            ],
            0.041,
            "452733",
            n=7,
        )
        ell((s * 0.767, -0.437, -0.143), (0.183, 0.077, 0.083), "e89564", n=10, m=4)
    oval_form((0, -0.525, -0.353), (0.69, 0.284, 0.501), muzzle, n=16, m=8)
    sections(
        [
            (-0.367, 0.09, 0.05, -0.811),
            (-0.253, 0.244, 0.109, -0.819),
            (-0.144, 0.267, 0.119, -0.779),
            (-0.102, 0.151, 0.098, -0.754),
        ],
        "452631",
        n=12,
    )
    for s in sides:
        curl(
            [
                (0, -0.821, -0.343),
                (0, -0.822, -0.563),
                (s * 0.147, -0.812, -0.609),
                (s * 0.232, -0.789, -0.471),
            ],
            0.024,
            "673522",
            k=7,
            n=6,
        )
        for i in range(3):
            ell(
                (
                    s * (0.293 + 0.094 * i),
                    -0.779 + 0.018 * i,
                    -0.303 + 0.047 * sin(3 * i),
                ),
                0.024,
                "945633",
                n=6,
                m=4,
            )
    # One chipped ear with an iron butterfly repair.
    with at((0.996, -0.291, 1.039), rot=(0, 0.594, 0)):
        poly(
            [
                (-0.117, -0.062),
                (0, -0.026),
                (0.118, -0.065),
                (0.118, 0.066),
                (0, 0.022),
                (-0.117, 0.061),
            ],
            0,
            0.052,
            brass,
            F,
        )


def bear_sanctuary():
    edit(
        "Carved a cedar bear with inset ears and a bow-tie repair under the roof ridge. Planted asymmetric firs behind the timber posts. Both brass-framed kerosene lanterns move independently above a clear through lane."
    )
    for s in sides:
        x = s * 4.314
        with at((x, 0, 0)):
            sections(
                [
                    (0, 0.961, 1.133),
                    (0.17, 0.947, 1.162),
                    (0.364, 0.867, 1.062),
                    (1.119, 0.794, 0.998),
                    (1.217, 0.857, 1.019),
                ],
                timberstone,
                n=10,
                q=0.379,
            )
            box((0, 0, 0.232), (2.01, 2.378, 0.227), corbel, 0.042)
            box((0, 0, 1.301), (1.927, 2.281, 0.216), sillstone, 0.035)
            base_box(1.845, 2.249, 1.386)
            for t in sides:
                y = 0.603 * t
                rough_bark(
                    [(0, y, 1.338), (0, y, 1.582), (0, y, 5.436), (0, y, 6.103)],
                    [0.337, 0.354, 0.301, 0.296],
                    "87452c",
                    n=14,
                    fluting=0.066,
                )
                for z in [1.609, 5.291, 5.915]:
                    cyl((0, y, z), 0.366, 0.147, gun, n=12, b=0.019)
                    disk((0, y + t * 0.359, z), 0.071, 0.076, brass, n=9)
                beam((0, y, 4.513), (-s * 1.693, y, 6.049), 0.212, miller, 0.023)
            box((0, 0, 5.829), (0.52, 3.779, 0.372), umberbeam, 0.027)
            base_box(0.743, 1.842, 4.591, 1.387)
            p = (0, -1.761, 5.396)
            stick((0, -1.761, 5.816), (0, -1.761, 5.496), 0.045, gun, n=10)
            name = "Lantern" + ("E" if s > 0 else "W")
            with part(name, p), at(p):
                ring((0, 0, -0.044), 0.115, 0.027, iron, F, n=13, k=6)
                turned(
                    O,
                    [
                        (0.371, -0.346),
                        (0.377, -0.297),
                        (0.223, -0.224),
                        (0.099, -0.117),
                    ],
                    douglas,
                    n=8,
                )
                cyl((0, 0, -0.577), 0.261, 0.538, lamp, n=8, b=0.063)
                for j in range(4):
                    stick(
                        radial(j * P / 2 + 0.837, 0.238, -0.836),
                        radial(j * P / 2 + 0.837, 0.277, -0.311),
                        0.024,
                        brass,
                        n=7,
                    )
                cyl((0, 0, -0.853), 0.321, 0.143, douglas, n=8, b=0.043)
                ell((0, 0, -0.927), 0.094, brass, n=9)
            motion(name, "x", [-22, 22])
            animate(name, 0.268 + 0.024 * s, wave=21, phase=s * 0.124)
        balsam(
            (s * 6.461, 0.572, 0),
            5.941 + s * 0.718,
            1.579,
            "396942" if s == 1 else "658744",
        )
        balsam(
            (s * 6.767, -1.402, 0),
            3.877 - s * 0.831,
            0.964,
            "578451" if s == 1 else "427550",
        )
    for y in [-0.603, 0.603]:
        box((0, y, 6.129), (10.471, 0.387, 0.436), umberbeam, 0.044)
    gable(
        10.296,
        2.929,
        6.226,
        2.369,
        miller,
        "27614f",
        rim=miller,
        profile="seam",
        ends="struts",
        over=0.511,
    )
    with at((0, -1.794, 6.497), scale=1.129):
        bear_sign()
    base_box(10.286, 2.781, 0.378, 5.911)
    with at((0, 1.607, 6.531), rot=(0, 0, P)):
        box(O, (4.374, 0.232, 0.894), juniper, 0.071)
        enamel(
            (0, -0.121, 0.009), "BEAR TRAIL", 0.377, porcelain, track=1.833, width=3.971
        )
    crossing(3.241, 5.71, 4.646)


def rainbow_fry(p, heading, r):
    with at(p, rot=(0, 0.106, heading), scale=r):
        bands = [
            (-0.532, 0.029, 0.061),
            (-0.489, 0.101, 0.116),
            (-0.348, 0.145, 0.163),
            (-0.119, 0.148, 0.183),
            (0.221, 0.083, 0.101),
            (0.347, 0.041, 0.063),
            (0.473, 0.021, 0.053),
        ]

        def scale_color(v, j, a):
            if v.z > 0.055:
                return "398276"
            if v.z < -0.044:
                return "ffdfad"
            return "fd815b"

        sections(bands, "eb9e78", n=14, q=0.91, axis=Y, shade=scale_color)
        with at(rot=(0, 0, P * 0.5)):
            poly(
                [
                    (0.362, -0.04),
                    (0.658, -0.168),
                    (0.592, 0.01),
                    (0.669, 0.189),
                    (0.345, 0.066),
                ],
                0,
                0.046,
                "dc6a42",
                F,
            )
            poly(
                [(-0.179, 0.112), (0.017, 0.292), (0.049, 0.116)], 0, 0.058, "365950", F
            )
        for t in sides:
            ell((t * 0.136, -0.356, 0.056), 0.039, midnight, n=8, m=4)
            ell(
                (t * 0.126, -0.045, 0.011),
                (0.083, 0.145, 0.029),
                "eb9272",
                rot=(0.224, t * 0.495, -0.274 * t),
                n=7,
                m=4,
            )
        for j in range(4):
            ell(
                (0.077 * cos(j * 2.396), -0.239 + j * 0.109, 0.151 - 0.021 * j),
                0.025,
                midnight,
                n=6,
                m=3,
            )


def hatchery():
    edit(
        "Set the trout below the surface of three glazed raceways. Each school follows its own feed channel. Modelled forked tails, a rainbow flank stripe, bell-mouth pipes, the head weir and a railed catwalk beside the service house."
    )
    width = 10.368
    length = 7.721
    gap = 3.421
    z = 0.97
    with at((0, 3.822, 0)):
        plinth(width, 2.711, 0.228, timberstone)
        level(
            width,
            2.711,
            0.228,
            3.273,
            board("d58659"),
            [
                [],
                [hatch(0.098, 1.229, 0.988, 1.351, "hood", juniper)],
                [
                    entry(0, 1.318, c=juniper, key="Works"),
                    hatch(-2.91, 1.964, 0.967, 1.383, "hood"),
                    hatch(2.91, 1.964, 0.967, 1.383, "hood"),
                ],
                [hatch(0, 1.324, 1.086, 1.329, "hood", juniper)],
            ],
            beam_c=umberbeam,
            cornice=biscuit,
        )
        gable(
            width,
            2.711,
            3.501,
            1.957,
            board("e7a873"),
            "287469",
            profile="seam",
            over=0.513,
            ends=lambda t: None,
        )
        base_box(width, 2.733, 3.415)
        box((0, -1.459, 4.108), (4.523, 0.214, 0.578), juniper, 0.061)
        enamel((0, -1.591, 4.111), "TROUT", 0.423, porcelain, track=3.018, width=2.216)
        for s in sides:
            with at((s * 1.682, -1.583, 4.109), rot=(0, 0, 0)):
                ell(O, (0.317, 0.057, 0.127), cream, n=10)
                poly([(0.237, 0), (0.464, -0.183), (0.464, 0.178)], 0, 0.054, cream, F)
                disk((-0.174, -0.056, 0.037), 0.029, 0.038, midnight, n=8)
    # A continuous watertight floor is visible under all three pools.
    box((0, -1.274, 0.099), (width, length, 0.198), timberstone, 0.043)
    base_box(width, length, 1.371, 0, 0, -1.274)
    for x in row(4, gap):
        box((x, -1.274, 0.664), (0.231, length, 1.314), "bc9b79", 0.031)
        box((x, -1.274, 1.337), (0.354, length + 0.116, 0.104), biscuit, 0.017)
    for j, x in enumerate(row(3, gap)):
        with at((x, 0, 0)):
            box((0, -1.309, 0.649), (3.224, 7.431, 0.846), shinywater, 0.077)
            box((0, -5.079, 0.779), (3.344, 0.157, 1.146), "G77b2c1", 0.007)
            box((0, -5.093, 1.335), (3.421, 0.169, 0.119), miller, 0.014)
            pipe = (0, 2.391, 2.317)
            disk(pipe, 0.527, 0.293, gun, n=14, b=0.046)
            disk((0, 2.028, 2.317), 0.387, 0.564, steel, n=14, b=0.033)
            disk((0, 1.791, 2.317), 0.447, 0.184, gun, n=14, b=0.023)
            disk((0, 1.687, 2.317), 0.351, 0.099, midnight, n=14, b=0.021)
            for k in range(6):
                a = k * T / 6
                disk(
                    (0.459 * cos(a), 2.214, 2.317 + 0.459 * sin(a)),
                    0.052,
                    0.081,
                    brass,
                    n=7,
                )
            p = bez(
                [
                    (0, 1.658, 2.209),
                    (0.0, 1.001, 2.217),
                    (0.021, 0.737, 1.879),
                    (0.016, 0.626, 1.032),
                ],
                10,
            )
            flute(
                p,
                [0.253 + 0.067 * sin(k * 0.647) for k in range(11)],
                shinywater,
                ry=0.212,
                n=10,
            )
            foam((0, 0.613, 1.046), 0.569, 0.37, 0.166)
            current = f"School{j}"
            with part(current, (0, -2, 0.593)):
                for i in range(5):
                    x0 = (i - 2) * 0.535
                    y = -1.829 + 0.918 * sin(i * 2.856 + j * 1.841)
                    rainbow_fry(
                        (x0, y, 0.659 + 0.112 * sin(i * 0.934 - j)),
                        (i % 2) * P + sin(i * 3.111 + j) * 0.214,
                        spread(0.682, 0.911),
                    )
            motion(current, "z", [-1.122, 1.122], "slide")
            animate(current, 0.124 + 0.017 * j, wave=1.099, phase=0.292 * j)
            for i in range(11):
                ell(
                    (spread(-1.412, 1.423), spread(-4.712, 1.641), 0.187),
                    (spread(0.117, 0.231), 0.131, 0.059),
                    stain(sillstone),
                    n=7,
                    m=4,
                )
            for s in sides:
                path = [
                    (s * (1.18 + 0.093 * sin(i * 1.913)), -4.447 + i * 0.722, 1.072)
                    for i in range(8)
                ]
                tube(path, 0.012, foamwhite, n=6)
    for y in [-4.411, -3.897]:
        box((0, y, 1.426), (width + 0.224, 0.476, 0.142), biscuit, 0.022)
    with at((0, -4.632, 1.473)):
        garden_rail(width, 0.869, gun, "mid")
    socket("Entry", (0, -5.903, 0))


def fan_block(r, theta, depth, h, c, n=6):
    # A mitred sector, oriented down the aisle at -Y.
    def ringpoint(n0, R):
        a = theta * (n0 / n - 0.5)
        return (R * sin(a), -R * cos(a))

    points = [ringpoint(i, r + depth * 0.5) for i in range(n + 1)]
    points.extend(ringpoint(i, r - depth * 0.5) for i in range(n, -1, -1))
    poly(points, h * 0.5, h, c)


def firefly():
    edit(
        "Cut two banks of cedar seats around the delivery stage. A paired set of sliding curtains frames the grand piano landing mark. Added matching footlights, speaker cones, light strings and open aisle steps so the stage still reads from above."
    )
    pinegreen = "155455"
    theatre = "b53049"
    h = 0.588
    r = 3.947
    cyl((0, 0, h * 0.404), r, h * 0.808, umberbeam, n=36, b=0.078)
    cyl((0, 0, 0.516), r + 0.025, 0.144, biscuit, n=36, b=0.021)
    ring((0, 0, 0.407), r, 0.051, brass, n=36, k=6)
    post_box(O, r, h)
    with at(rot=(0, 0, P / 4)):
        post_box(O, r, h)
    dropoff("Stage", (0, 0.119, h), 230)
    for j in range(3):
        z = 0.481 - 0.159 * j
        box((0, -r - j * 0.367, z * 0.5), (2.27 + 0.296 * j, 0.547, z), miller, 0.042)
        box((0, -r - j * 0.367, z), (2.292 + 0.296 * j, 0.568, 0.089), biscuit, 0.021)
    for i in range(3):
        rad = 5.819 + i * 1.224
        base0 = 0.195 + 0.389 * i
        for s in sides:
            for j in range(5):
                a = s * (0.227 - 0.019 * i + j * 0.231)
                with at(rot=(0, 0, a)):
                    fan_block(rad, 0.229, 1.208, base0, "a97954")
                    with at((0, 0, base0)):
                        fan_block(rad + 0.13, 0.216, 0.638, 0.302, miller)
                    with at((0, 0, base0 + 0.298)):
                        fan_block(rad + 0.13, 0.221, 0.717, 0.117, biscuit)
                    with at((0, 0, base0 + 0.125)):
                        fan_block(rad + 0.439, 0.213, 0.119, 0.736, umberbeam)
                    base_box(rad * 0.222, 1.117, base0 + 0.436, 0, 0, -rad)
        width = 2 * rad * (0.105 - 0.019 * i)
        for k in range(2):
            z = 0.192 + 0.391 * i - k * 0.19
            if z > 0.059:
                box(
                    (0, -rad + 0.339 * k + 0.083, z * 0.5),
                    (width + 0.081, 0.599, z),
                    stain(corbel),
                    0.035,
                )
    for s in sides:
        x = s * 3.109
        arc_post((x, 1.938, h - 0.124), 0.164, 5.303, patina, brass)
        ell((x, 1.938, 5.888), 0.241, gilt, n=12)
        post_box((x, 1.938, h - 0.081), 0.179, 5.393)
        with at((s * 3.16, -1.294, 0.521), rot=(0, 0, -s * 0.432)):
            box((0, 0, 0.871), (0.785, 0.699, 1.681), midnight, 0.079)
            box((0, -0.344, 0.884), (0.654, 0.045, 1.491), iron, 0.041)
            for i, (z0, R) in enumerate([(0.604, 0.271), (1.276, 0.176)]):
                disk((0, -0.382, z0), R, 0.079, "2b2432", n=16, b=0.024)
                ring((0, -0.438, z0), R * 0.814, 0.025, gun, F, n=16, k=6)
                disk((0, -0.431, z0), R * 0.421, 0.081, brass, n=14, b=0.029)
        for j in range(4):
            a = s * (0.45 + j * 0.201)
            with at((r * 0.897 * sin(a), -r * 0.897 * cos(a), 0.577), rot=(0, 0, a)):
                cyl((0, 0, 0.049), 0.148, 0.144, gun, n=12)
                ell((0, 0, 0.121), (0.143, 0.138, 0.106), lamp, n=10, m=5)
    box((0, 2.196, 2.576), (6.176, 0.223, 4.138), pinegreen, 0.082)
    for z in [0.733, 4.574]:
        box((0, 2.114, z), (6.166, 0.347, 0.148), brass, 0.028)
    base_box(6.234, 0.261, 4.173, 0.544, 0, 2.173)
    star((0, 2.021, 3.018), 1.118, cream, depth=0.139)
    star((0, 1.926, 3.017), 0.921, gold, depth=0.099)
    for j in range(8):
        x = (-1 if j % 2 else 1) * (1.133 + 0.328 * (j // 2))
        star(
            (x, 2.048, 2.075 + 2.037 * abs(sin(0.843 * j))),
            0.119 + 0.062 * (j % 2),
            gilt,
            depth=0.094,
            points=4,
        )
    # One direct control translates the two velvet folds in opposite directions.
    box((0, 1.781, 4.784), (6.414, 0.417, 0.193), gun, 0.019)
    for s, key in [(-1, "DrapeW"), (1, "DrapeE")]:
        p = (s * 2.413, 1.711, 4.631)
        with part(key, p):
            rows = []
            for j in range(8):
                t = j / 7
                a = []
                for k in range(29):
                    u = k / 28
                    x = s * (1.713 + u * 1.058 + 0.269 * sin(t * P))
                    y = 1.684 + 0.118 * cos(u * 7 * P + 0.692 * t)
                    z = 4.589 - 3.731 * t - 0.125 * (t**5) * sin(u * P * 3) ** 2
                    a.append((x, y, z))
                rows.append(a)
            surface(rows, "F873549", back="Fc33345", thickness=0.062)
            tube(rows[-1], 0.027, gold, n=6)
            tube([q[0] for q in rows], 0.032, gold, n=6)
            tube(rows[4], 0.057, brass, n=7)
            for k in range(3):
                box(
                    (s * (1.762 + 0.463 * k), 1.643, 4.57),
                    (0.063, 0.108, 0.214),
                    brass,
                    0.013,
                )
        motion(key, "x", [-1.567, 0] if s == 1 else [0, 1.567], "slide")
    note(drive_ratios={"DrapeW": {"DrapeE": -1}})
    animate("DrapeW", 0.031, start=0.766, wave=0.766, phase=-0.25)
    path = [
        (3.104 * cos(k * P / 32), 1.893, 5.671 - 0.625 * sin(k * P / 32) ** 2)
        for k in range(33)
    ]
    tube(path, 0.037, "b66527", n=7)
    for j, p in enumerate(path[2:-2:2]):
        with at(p):
            cyl((0, 0, -0.094), 0.041, 0.199, iron, n=8)
            ell(
                (0, 0, -0.249),
                (0.117, 0.117, 0.152),
                ["Lffbc57", "Lffa86e", "Lfff4b5"][j % 3],
                n=9,
            )
    socket("Entry", (0, -9.789, 0))


def bench13(p, w=1.997, color=miller):
    with at(p):
        for t in sides:
            x = t * w * 0.394
            beam((x, -0.291, 0.056), (x, 0.217, 0.525), 0.087, gun)
            beam((x, 0.25, 0.059), (x, -0.271, 0.516), 0.087, gun)
            beam((x, 0.151, 0.418), (x, 0.326, 1.133), 0.086, gun)
            box((x, 0, 0.043), (0.122, 0.622, 0.069), iron, 0.013)
        for y in row(4, 0.152):
            box((0, y, 0.513), (w, 0.141, 0.082), stain(color), 0.012)
        for z in [0.713, 0.873, 1.036]:
            box(
                (0, 0.237 * z - 0.004, z),
                (w, 0.094, 0.126),
                stain(color),
                0.014,
                (-0.195, 0, 0),
            )


def rail13(p, length, yaw=0, slot="Stop", car=1204):
    """A #0690-compatible straight. The right-hand axis follows the rails."""
    from ironroad import track

    with at(p, rot=(0, 0, yaw)):
        track(length=length, rock=False)
        dropoff(slot, O, car, degrees(yaw))
    note(rail_stop=slot)
    return length


def pinewood_halt():
    edit(
        "Ran the railway through the front platform at the valley rail gauge. Left the road arrival behind the booking office. The clock has two driven hands. The doors, timber colonnade and passenger benches leave room for the tram."
    )
    h = 1.043
    w = 16.028
    d = 7.743
    # Align the rail heads to the car, ballast below and flagstone edge above.
    rail13((0, -5.912, 0.644), 16, -P / 2)
    plinth(w, d, h, timberstone, stepout=0.011)
    base_box(w, d, h)
    with at((0, 0.472, h)):
        bay = [hatch(0, 1.584, 0.859, 1.679, "hood", juniper)]
        side = [
            entry(
                0,
                1.485,
                c=juniper,
                key="Ticket",
                name="Door",
                stepstone=False,
                number="3",
            ),
            hatch(-2.364, 2.056, 0.844, 1.61, "hood", juniper),
            hatch(2.364, 2.056, 0.844, 1.61, "hood", juniper),
        ]
        rear = [
            entry(
                0,
                1.545,
                c=juniper,
                key="Booking",
                name="DoorRear",
                stepstone=False,
                number="3",
            ),
            hatch(-2.346, 1.937, 0.843, 1.616, "hood", juniper),
            hatch(2.346, 1.937, 0.843, 1.616, "hood", juniper),
        ]
        level(
            9.179,
            3.973,
            0,
            3.447,
            "edc891",
            [side, bay, rear, bay],
            beam_c=umberbeam,
            cornice=douglas,
        )
        gable(
            9.179,
            3.973,
            3.447,
            2.494,
            board("d2925c"),
            "1d635a",
            rim=oldwhite,
            profile="seam",
            over=0.633,
            ends="slats",
            front=False,
        )
        coalstack((3.431, 0.763, 5.017), 1.919, "ae5842")
        base_box(9.171, 3.971, 3.451)
        for s in sides:
            with at((s * 1.776, 0.751, 0), rot=(0, 0, P / 2 * s)):
                bench13(O, 2.075, biscuit)
            with at((s * 5.819, 0.48, 0), rot=(0, 0, P / 2 * s)):
                bench13(O, 2.532, juniper)
    with at((0, -1.419, h)):
        for t in sides:
            for x in [3.603, 6.712]:
                arc_post((t * x, -1.683, 0), 0.109, 2.802, juniper, biscuit)
                beam(
                    (t * x, -1.683, 2.103),
                    (t * x, -0.914, 2.759),
                    0.146,
                    oldwhite,
                    0.01,
                )
                post_box((t * x, -1.683, 0), 0.126, 2.804)
        box((0, -1.65, 2.799), (14.338, 0.274, 0.224), juniper, 0.024)
        with at((0, -0.978, 2.996), rot=(0.128, 0, 0)):
            box(O, (14.582, 2.353, 0.128), douglas, 0.033)
            for x in row(21, 0.695):
                box((x, 0, 0.089), (0.052, 2.397, 0.073), patina, 0.017)
            box((0, -1.151, -0.062), (14.762, 0.119, 0.187), oldwhite, 0.014)
        disk((0, -1.979, 2.795), 0.124, 0.591, gun, n=12)
        clock13((0, -2.27, 2.796), 0.556, patina, porcelain, "Platform")
        for s in sides:
            box((s * 5.116, -1.802, 2.706), (2.613, 0.171, 0.522), juniper, 0.028)
            with at((s * 5.116, -1.897, 2.693)):
                enamel(
                    O, "PINEWOOD", 0.243, porcelain, track=1.659, width=2.293, name=None
                )
        for x in row(19, 0.834):
            box((x, -2.341, 0.011), (0.811, 0.205, 0.022), cream, 0.005)
    # Painted stripe along the safe side of the platform, two packed cases
    # and a departure list where the passengers come off the road.
    for j, span in four_sides(w, d):
        n = round(span / 0.917)
        for i, x in enumerate(row(n, span / n)):
            if j == 2 and abs(x) < 1.51:
                continue
            box(
                (x, -0.013, 0.664),
                (span / n - 0.011, 0.089, 0.562),
                stain("ad8370", 0.107),
                0.016,
            )
        box((0, -0.042, 0.998), (span + 0.028, 0.109, 0.104), sillstone, 0.014)
    box((0, -3.433, h + 0.009), (15.832, 0.116, 0.018), gold, 0.002)
    with at((3.897, 2.529, h + 1.598), rot=(0, 0, P)):
        box(O, (1.162, 0.172, 1.649), juniper, 0.044)
        box((0, -0.092, 0), (0.985, 0.042, 1.479), porcelain, 0.011)
        for i in range(5):
            box(
                (-0.124, -0.118, -0.579 + i * 0.227),
                (0.586, 0.021, 0.049),
                patina,
                0.003,
            )
            box(
                (0.297, -0.126, -0.586 + i * 0.227),
                (0.189, 0.025, 0.076),
                cherry,
                0.004,
            )
        enamel((0, -0.131, 0.571), "HALT", 0.183, patina, width=0.738)
    for x, y, color, a in [
        (5.409, -1.933, vermilion, 0.224),
        (6.473, -1.826, umberbeam, -0.143),
    ]:
        with at((x, y, h), rot=(0, 0, a)):
            box((0, 0, 0.346), (0.912, 0.489, 0.699), color, 0.083)
            for s in sides:
                box((s * 0.337, 0, 0.349), (0.083, 0.511, 0.713), sillstone, 0.029)
            tube(
                [
                    (-0.134, 0, 0.647),
                    (-0.124, 0, 0.802),
                    (0.124, 0, 0.802),
                    (0.134, 0, 0.647),
                ],
                0.032,
                iron,
                n=8,
            )
    # Roadside steps, including the gap behind the station shell.
    for i in range(6):
        z = h * (1 - i / 6)
        box(
            (0, 3.903 + i * 0.323, z * 0.5),
            (2.519 + 0.096 * i, 0.411, z),
            sillstone,
            0.015,
        )
        base_box(2.494 + 0.096 * i, 0.388, z, 0, 0, 3.903 + i * 0.323)
    socket("Entry", (0, 6.341, 0))
    socket("Arrival", (0, 9.256, 0))
    note(arrival_yaw=180)
