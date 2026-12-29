"""Breaks in the road, slides and windblown freight."""

from common12 import *
from crossings12 import pad12, striped_bar, DAMP
from growth import rough_bark, petal, leaves, leafy_pad, cloud
from roadbed import ash, asphalt, cut_bank


def shale_rotor12():
    edit(
        "Break the rolling stone along slanted bedding planes with a bright seam of quartz. Fit its rolling support to the full irregular contour so each facet lands on the road during the tumble."
    )
    n = 17
    # Increasing stations along X, with the local contour in the YZ plane.
    # A single connected body prevents halo stones riding on the surface.
    heights = [
        (-1.169, 0.314),
        (-0.984, 0.776),
        (-0.551, 1.097),
        (-0.23, 1.237),
        (-0.148, 1.266),
        (0.276, 1.231),
        (0.679, 1.087),
        (1.012, 0.822),
        (1.269, 0.279),
    ]
    rows = []
    for i, (u, r) in enumerate(heights):
        path = []
        for j in range(n):
            a = T * (j + 0.194 * sin(i * 1.682 + j * 1.717)) / n
            v = r * (
                1
                + 0.088 * cos(4 * a + 0.434 * i)
                + 0.079 * sin(a * 3 + i * 0.378)
                + 0.041 * cos(6 * a - 0.523 * i)
            )
            if i == 4:
                last = V(rows[-1][j])
                p = last + V(
                    (
                        0.066 + 0.058 * cos(a + 0.118) ** 2,
                        0.025 * cos(a),
                        0.028 * sin(a),
                    )
                )
            else:
                p = V(
                    (
                        u + 0.21 * cos(a) + 0.094 * sin(2 * a + 0.6 * i),
                        v * cos(a) + 0.166 * u,
                        v * sin(a) - 0.143 * u,
                    )
                )
            path.append(p)
        rows.append(path)
    h = -min(p.z for row0 in rows for p in row0)
    with part("Roll", (0, 0, h)), at((0, 0, h)):
        for i, path in enumerate(rows[1:]):
            for j in range(n):
                a, b = rows[i][j - 1], rows[i][j]
                d, e = path[j - 1], path[j]
                c = (
                    "Q726f75",
                    "Q726f76",
                    "Q746d70",
                    "Qdac6a6",
                    "Q756968",
                    "Q817275",
                    "Q766771",
                    "Q716968",
                )[i]
                face = tone(c, 1 + 0.118 * sin(j * 5.271 + i * 1.437))
                facet([a, b, d, e], [(0, 1, 2)], face)
                facet([a, b, d, e], [(1, 3, 2)], tone(face, 1 + 0.107 * sin(j * 3.714)))
        for k in [0, -1]:
            row0 = rows[k][::-1] if k == 0 else rows[k]
            facet(row0, [tuple(range(n))], "Q847977")
        for j, (u, v, w) in enumerate(
            [(0.313, -0.783, 0.931), (0.561, -0.566, 0.919), (0.17, -0.886, 0.78)]
        ):
            chip12(
                (u, v, w),
                (0.251 - 0.041 * j, 0.262, 0.237),
                j + 1,
                "Qbd7343",
                5,
                rot=(0.471, 0.148, j * 0.874),
            )
        # Save the exact support profile. Phase changes are reversible.
        equipment()["stone"] = {
            "radius": h,
            "profile": sorted(
                set((round(p.y, 5), round(p.z - h, 5)) for p in source.model.active.v)
            ),
        }
    motion("Roll", "x")
    cycle("Roll", "roll", 1, 0, 180 / (P * 1.239))
    contact((0, 0, h), (2.472, 2.472, 2.472), "Roll", "sphere")


def fallen12():
    edit(
        "Splay the oak roots around a torn clod of earth and split the trunk into unequal, ground-bearing branches. Set golden break faces inside the snapped stubs, then build an irregular crown with leaf sprays."
    )
    wood = "K714533"
    p = (-2.781, 0, 0.74)
    with part("FallenTrunk", p):
        rough_bark(
            [
                (-3.212, 0.142, 0.989),
                p,
                (-1.899, -0.02, 0.559),
                (-1.311, 0.028, 0.497),
                (-0.239, 0.113, 0.489),
                (1.21, 0.05, 0.672),
                (2.207, 0.033, 0.858),
                (3.176, -0.433, 0.971),
            ],
            [0.526, 0.518, 0.413, 0.363, 0.314, 0.281, 0.19, 0.085],
            wood,
            n=15,
        )
        # Ragged soil clod with six shrinking major roots and broken fibres.
        cloud(
            (-3.221, 0.171, 1.031),
            (0.626, 0.969, 1.086),
            "S715040",
            (0.224, 0.114, 0.097),
            order=12,
        )
        for j in range(9):
            a = T * j / 9 + 0.157
            y = 0.161 + 0.81 * cos(a)
            z = 1.082 + 0.839 * sin(a)
            k = (-3.172, y, z)
            tip = V(
                (
                    -4.374 + 0.241 * cos(1.883 * j),
                    y + 0.421 * cos(a),
                    max(0.063, z + 0.447 * sin(a + 0.675)),
                )
            )
            middle = V(k).lerp(tip, 0.514) + V(
                (-0.076, 0.237 * sin(1.361 * j), 0.162 * sin(j + 0.811))
            )
            rough_bark([p, k, middle, tip], [0.243, 0.157, 0.113, 0.051], wood, n=9)
            for s in sides:
                q = middle + V((-0.362, s * 0.259, 0.246 * cos(a)))
                q.z = max(q.z, 0.066)
                rough_bark([middle, q], [0.047, 0.013], wood, n=7)
            cyl(tip, 0.039, 0.031, OAK, tip - middle, n=8)
        # Old scars on the weathered top of the trunk.
        for i, (x, y, z) in enumerate(
            [(-1.313, 0.007, 0.661), (0.078, 0.071, 0.699), (0.781, -0.017, 0.697)]
        ):
            a = V((x, y, z))
            b = a + V((0.439, 0.34 * (-1) ** i, 0.479 + 0.139 * sin(i * 1.45)))
            rough_bark([a, b], [0.169, 0.106], wood, n=10)
            cyl(b, 0.084, 0.029, "Bdfab73", b - a, n=10)
            stick(b, b + V((0.097, 0.016, 0.103)), 0.039, OAK, 0.014, n=7)
        # Deliberately asymmetric main boughs.
        for i, (x, y, z, r) in enumerate(
            [
                (2.667, 1.224, 0.819, 0.79),
                (3.28, -1.214, 0.621, 0.78),
                (2.781, 0.118, 1.753, 0.74),
                (4.371, 0.429, 0.88, 0.968),
                (4.049, -0.874, 0.76, 0.702),
                (1.64, -0.966, 0.633, 0.686),
                (4.371, 0.026, 1.616, 0.596),
            ]
        ):
            c = [
                "U78943d",
                "U699333",
                "U8eab42",
                "U6b873b",
                "U78a44d",
                "U91ae44",
                "Ua8bb57",
            ][i]
            start = V((1.274, 0.072, 0.689) if i in [0, 2, 5] else (2.12, 0.034, 0.837))
            tip = V((x, y, z))
            elbow = start.lerp(tip, 0.578) + V((0.167, 0.074, 0.179 * (-1) ** i))
            rough_bark([start, elbow, tip], [0.167, 0.101, 0.052], wood, n=9)
            leafy_pad(
                tip, (r, r * 0.829, r * 0.797), c, groups=8, order=11, leafsize=0.271
            )
            for j in range(2):
                a = T * (0.211 * i + 0.438 * j)
                bud = tip + V(
                    (r * 0.753 * cos(a), r * 0.624 * sin(a), 0.252 * sin(1.2 * i + j))
                )
                cloud(bud, (0.46, 0.426, 0.369), tone(c, 1.07 - 0.134 * j), order=9)
        contact((-3.433, 0.063, 1.062), (1.428, 2.057, 2.001), "FallenTrunk")
        for x in [-2.16, -0.826, 0.454, 1.644, 2.756]:
            contact(
                (x, 0, 0.694 if x > 1 else 0.578), (1.501, 0.796, 0.707), "FallenTrunk"
            )
        contact((3.167, 0, 0.93), (3.064, 2.837, 1.673), "FallenTrunk")
    motion("FallenTrunk", "y", [-11, 11])
    cycle("FallenTrunk", "swing", 1, 0, 7)


def log_chute12():
    edit(
        "Raise the cedar stack on two inclined skids. Give the retaining fingers separate bronze pins, release the three trunks down a common grade and roll them out to a level landing."
    )
    slope = 0.172
    for i, s in enumerate(sides):
        x = 1.549 * s
        for y in [-0.951, 1.418]:
            h = 0.686 + slope * y
            pad12((x, y, 0), 0.581, 0.716, 0.157, DAMP, False)
            box((x, y, 0.5 * h), (0.286, 0.331, h), TEAK, 0.019)
        beam((x, -2.151, 0.315), (x, 2.053, 1.039), 0.191, TEAK, 0.022)
        beam((x, -2.119, 0.414), (x, 2.039, 1.128), 0.121, LEAD, 0.016)
        # Pivot on the outside of the load rails.
        key = "Stop" + str(i)
        p = (s * 1.776, -1.484, 0.174)
        spindle((s * 1.707, p[1], p[2]), 0.054, 0.603, IRON)
        box((x, -1.454, 0.341), (0.212, 0.228, 0.349), LEAD, 0.021)
        bolt((s * 2.021, p[1], p[2]), 0.092, X, GILT)
        with part(key, p):
            bearing12(p, 0.114, 0.169, OCHRE, X, 0.524)
            box((p[0], p[1], p[2] + 0.521), (0.123, 0.157, 0.882), TOOL12, 0.027)
            for z in [0.557, 0.979]:
                box((p[0], p[1], z), (0.138, 0.164, 0.148), IVORY, 0.016)
            contact((p[0], p[1], p[2] + 0.498), (0.121, 0.157, 0.936), key)
        motion(key, "x", [0, 102])
        cycle(key, "stopper")
        checked(key)
        contact((x, 0, 0.674), (0.239, 4.121, 0.249), rotate=(atan(slope), 0, 0))
    for j in range(3):
        y = -1.013 + j * 0.906
        z = 0.839 + slope * y + 0.384
        slide = "Advance" + str(j)
        fall = "Drop" + str(j)
        log = "Log" + str(j)
        p = (0, y, z)
        with part(slide, p), part(fall, p), part(log, p):
            cedar12(
                p,
                4.346 - 0.114 * cos(j * 1.224),
                0.351,
                j,
                ["K824630", "K93542f", "K704232"][j],
                axis=X,
                knot_span=0.561,
            )
            # One broad proxy follows the actual log.
            contact(p, (4.29, 0.656, 0.653), log)
        motion(slide, "z", [0, 4.323], "slide")
        motion(fall, "y", [0.348 - z, 0], "slide")
        motion(log, "x")
        linked(slide, **{log: 180 / (P * 0.351)})
        cycle(slide, "chute")
        equipment().setdefault("logs", {})[slide] = dict(
            lip=y + 2.119, slope=slope, drop=z - 0.394, vertical=fall
        )
    # One brace keeps the two rails tied together above the landing.
    box((0, 0.102, 0.589), (3.248, 0.168, 0.143), TEAK, 0.023)
    contact((0, 0.102, 0.589), (3.248, 0.168, 0.143))


TOOL12 = "d45a26"


def sculpt_route12(length, material, profile, c, nx, ny):
    """One terrain lattice feeds the artist's surface, suspension queries
    and game collision. Apron mode skips the generic flat ribbon.
    """
    r = Run(length, width=6)
    r.path(material, apron=True)
    cut_bank(r, cap=ash, depth=0.496)
    points = []
    colors = []
    heights = []
    faces = []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = 6 * i / nx - 3
            y = length * (j / ny - 0.5)
            h, col = profile(x, y)
            h = round(h, 5)
            heights.append(h)
            points.append((x, y, h))
            colors.append(pigment(col)[1])
            if i and j:
                v = len(points) - 1
                a = v - nx - 2
                faces.append((a, a + 1, v))
                faces.append((a, v, v - 1))
    first = len(source.model.active.v)
    mesh(points, faces, c)
    source.model.active.c[first:] = colors
    equipment()["road"] = dict(across=nx, along=ny, length=length, height=heights)
    contact((0, 0, -0.412), (6.032, length, 0.153))

    def floor(x, y):
        u = max(0, min(nx - 0.00001, nx * (x + 3) / 6))
        v = max(0, min(ny - 0.00001, ny * (y / length + 0.5)))
        i = int(u)
        j = int(v)
        u -= i
        v -= j
        a = i + (nx + 1) * j
        b = a + nx + 2
        return (
            (1 - max(u, v)) * heights[a]
            + min(u, v) * heights[b]
            + max(0, u - v) * heights[a + 1]
            + max(0, v - u) * heights[b - 1]
        )

    return r, floor


def potholes12():
    edit(
        "Sink four irregular potholes into the actual road profile. Break up the tarmac edge with loose aggregate and hairline cracks. Keep raised gravel away from the lane seams and use the same lattice for suspension and collision."
    )
    holes = [
        (-1.619, -2.546, 0.805, 0.62, 0.151, 1.76),
        (1.006, -0.856, 0.893, 0.622, 0.123, 2.149),
        (-0.832, 0.916, 0.781, 0.696, 0.166, 4.39),
        (1.678, 2.368, 0.704, 0.919, 0.148, 5.1),
    ]

    def profile(x, y):
        h = 0.0015
        col = asphalt
        for x0, y0, w, d, depth, k in holes:
            u, v = (x - x0) / w, (y - y0) / d
            a = atan2(v, u)
            q = hypot(u, v) * (
                1 + 0.127 * sin(a * 5 + k) + 0.083 * cos(a * 7 + 0.877 * k)
            )
            if q < 1.36:
                raised = exp(-(((q - 1.011) / 0.196) ** 2)) * 0.046
                depression = depth * min(1, max(0, (0.91 - q) / 0.466))
                h += raised - depression
                if q < 0.67:
                    col = "N967c6b"
                elif q < 0.909:
                    col = "N4f4948"
                elif q < 1.12:
                    col = "N393944"
        if abs(x) >= 2.999 or abs(y) >= 4.498:
            h = 0
        return h, tone(
            col, 1 + 0.043 * sin(56 * x + 49 * y) + 0.031 * sin(63 * x - 97 * y)
        )

    r, floor = sculpt_route12(9, "asphalt", profile, asphalt, 48, 72)
    for side in sides:
        r.painted(side * 2.759, 0.107, IVORY, z=0.007)
    for a, b in [(0.042, 0.231), (0.368, 0.456), (0.688, 0.772), (0.854, 0.966)]:
        r.painted(0, 0.108, AMBER, a=a, b=b)
    for n, (x, y, w, d, h, k) in enumerate(holes):
        for j in range(13):
            a = (j + 0.13 * sin(k * j)) * T / 13
            r = 0.928 + 0.101 * cos(3.736 * j)
            u = x + w * r * cos(a)
            v = y + d * r * sin(a)
            q = 0.107 + 0.049 * sin(j * 1.37)
            chip12(
                (u, v, floor(u, v) + q * 0.094),
                (q, 0.084, 0.057),
                k + j,
                ["Q454146", "Q797072", "Q575459"][j % 3],
                5,
                rot=(0.116, 0.159, a),
            )
        for m in range(5):
            a = k + 0.471 + m * 1.663
            path = []
            for j in range(9):
                t = a + 0.065 * sin(j * 3.826)
                r = 1.031 + j * 0.064
                v = y + d * r * sin(t)
                u = x + w * r * cos(t)
                if abs(u) < 2.568:
                    path.append((u, v, 0.003 + floor(u, v)))
            if len(path) > 1:
                tube(path, 0.012, SEAM, n=5)


def apple12(p, r, k=0):
    c = ["bf3624", "da4735", "b53323", "9fa92f", "efae2b", "bad050"][k % 6]
    with at(p, rot=(0.621 * sin(k * 1.518), 0.617 * cos(k * 2.76), k * 0.746), scale=r):

        def bruise(a, r, z, i):
            f = 1 + 0.044 * sin(a * 5 + 0.153 * z)
            return (r * f * cos(a), r * f * sin(a), z + 0.044 * sin(5 * a) * abs(z))

        def skincolor(a, r, z, i):
            return tint(c, "f7ba53", 0.143 + 0.132 * sin(a + k) + 0.097 * z)

        turned(
            O,
            [
                (0.22, -0.757),
                (0.426, -0.884),
                (0.671, -0.772),
                (0.896, -0.39),
                (1, 0.184),
                (0.924, 0.594),
                (0.671, 0.846),
                (0.459, 0.936),
                (0.168, 0.747),
            ],
            c,
            n=11,
            warp=bruise,
            shade=skincolor,
        )
        stick((0, 0, 0.666), (0.184, 0.114, 1.246), 0.066, TEAK, 0.051, n=7)
        if k % 4 != 1:
            petal((0.094, 0.06, 0.939), (-0.856, 0.539, 1.284), 0.246, "U417637")


def apple_cart12():
    edit(
        "Tip a broken market handcart against one low axle. Splay the handles, open the end gate onto a spill of dimpled cider apples, then add a few loose fruits that roll beyond the main pile."
    )
    # Broken tongue down. The wheel axes remain horizontal and independent.
    r = 0.506
    tilt = 0.463
    with at((0, 0.498, r), rot=(tilt, 0, 0)):
        spindle(O, 0.055, 2.277, LEAD)
        for s in sides:
            x = 0.719 * s
            box((x, 0.316, 0.119), (0.123, 2.911, 0.161), TEAK, 0.021)
            box((x * 0.953, 1.957, 0.15), (0.112, 0.721, 0.133), OAK, 0.024)
            cyl((x * 0.95, 2.331, 0.15), 0.083, 0.333, TEAK, Y, n=10)
            box((x, 0, 0.04), (0.147, 0.241, 0.176), IRON, 0.031)
            for y in [-1.037, 0.044, 0.921]:
                box((x, y, 0.601), (0.111, 0.104, 0.861), TEAK, 0.019)
                for z in [0.464, 0.815]:
                    bolt((s * 0.814, y, z), 0.036, X, IRON)
            for j, z in enumerate([0.402, 0.637, 0.872]):
                box(
                    (x + 0.047 * s, -0.051, z),
                    (0.081, 2.151, 0.217),
                    ["Bc6783e", "Bbf693b", "Bd18344"][j],
                    0.011,
                )
            sign_face((s * 0.814, 0.0, 0.668), 1.279, 0.438, RED, (s, 0, 0))
            contact((x, -0.033, 0.534), (0.133, 2.193, 0.841), rotate=(tilt, 0, 0))
        for i, x in enumerate(row(8, 0.183)):
            box((x, -0.074, 0.283), (0.181, 2.276, 0.103), OAK, 0.011)
        contact((0, -0.08, 0.274), (1.577, 2.231, 0.116), rotate=(tilt, 0, 0))
        for z in [0.417, 0.651, 0.887]:
            box((0, 0.959, z), (1.51, 0.074, 0.212), OAK, 0.012)
        for i, x in enumerate(row(4, 0.282)):
            apple12((x, -1.013 + 0.136 * sin(i * 4.168), 0.464), 0.156, i)
    plain_print("CIDER", DARK_RED, IVORY, AMBER, width=248, height=86, h=51)
    for i, s in enumerate(sides):
        name = "Wheel" + str(i)
        p = (0.981 * s, 0.498, r)
        with part(name, p):
            with at(p, rot=SIDE):
                lathe(
                    O,
                    [
                        (0.392, -0.052),
                        (0.492, -0.053),
                        (r, -0.041),
                        (r, 0.052),
                        (0.481, 0.066),
                        (0.387, 0.064),
                    ],
                    IRON,
                    n=28,
                    closed=True,
                )
                bearing12(O, 0.456, 0.111, RED, Z, 0.814, n=24)
                bearing12(O, 0.116, 0.188, DARK_RED, Z, 0.526, n=14)
                for a, b in circle(11):
                    stick(
                        (a * 0.099, b * 0.099, 0),
                        (a * 0.391, b * 0.391, 0),
                        0.033,
                        OAK,
                        0.026,
                        n=8,
                    )
            contact(p, (0.109, 0.933, 0.943), name)
        bolt((1.123 * s, 0.498, r), 0.088, X, GILT)
        motion(name, "x")
        cycle(name, "spin", 0.43 * (i + 1))
        checked(name)
    for j in range(4):
        for i in range(6 - j % 2):
            x = (
                (i - 2.5) * 0.389
                + (0.221 if j % 2 else 0)
                + 0.043 * sin(j * 4.16 + i * 6.023)
            )
            y = -0.836 - 0.336 * j + 0.037 * cos(j * 2.4 + i * 1.872)
            k = j * 17 + i * 11
            r = 0.148 + 0.028 * sin(k * 2.61)
            apple12((x, y, 0.863 * r), r, k)
    for i, p in enumerate(
        [
            (-0.294, -1.014, 0.317),
            (0.184, -1.005, 0.324),
            (0.366, -1.316, 0.326),
            (-0.491, -1.331, 0.342),
        ]
    ):
        apple12(p, 0.156, i * 17)
    contact((0, -1.223, 0.154), (2.112, 1.223, 0.317))
    for i, (x, y) in enumerate([(-1.422, -0.842), (1.381, -1.496), (-0.11, -2.246)]):
        key = "Loose" + str(i)
        p = (x, y, 0.163)
        with part(key, p):
            apple12(p, 0.174, i * 2)
            contact(p, (0.321, 0.321, 0.321), key, "sphere")
        motion(key, "x", [0, 393])
        cycle(key, "fruit", 1, 0, 393, phase=i * 0.021)


def sandstone12(p, d, k, rot=None):
    """Scree blocks broken horizontally at two contrasting mineral beds."""
    with at(p, rot, d):
        n = 8
        rings = []
        for i, (z, f) in enumerate(
            [
                (-0.864, 0.592),
                (-0.532, 0.937),
                (0.136, 1.028),
                (0.244, 1.031),
                (0.827, 0.782),
                (1, 0.538),
            ]
        ):
            path = []
            for j in range(n):
                a = T * j / n + 0.137 * sin(k + j * 1.835)
                q = f * (1 + 0.175 * cos(j * 2.142 + k))
                h = z + 0.071 * sin(a * 2 + k) + 0.017 * cos(3 * a + i * 0.941)
                path.append((q * cos(a) + h * 0.127, q * sin(a) - h * 0.098, h))
            rings.append(path)
        base = ["Qb65e3c", "Qcc794c", "Qb76b4b", "Qb3522c"][k % 4]
        for i, ring0 in enumerate(rings[1:]):
            for j in range(n):
                c = tone(base, 1 + 0.154 * cos(k + j * 1.729))
                if i == 2:
                    c = tint(c, "Qf9bf7a", 0.705)
                facet(
                    [rings[i][j - 1], rings[i][j], ring0[j], ring0[j - 1]],
                    [(0, 1, 2, 3)],
                    c,
                )
        facet(rings[0][::-1], [tuple(range(n))], base)
        facet(rings[-1], [tuple(range(n))], tint(base, "Qffbc72", 0.327))


def rockfall12():
    edit(
        "Break the canyon collapse across warm sediment layers. Bury a bent direction sign under shale, scatter scree at the toe and stage three heavy blocks that land and settle in sequence."
    )
    # Bent warning post and a partially buried reverse-curve board.
    with at((2.124, -0.631, 0.081), rot=(0.097, -0.394, 0.131)):
        box((0, 0, 0.967), (0.13, 0.124, 2.081), LEAD, 0.021)
        with at((0, 0, 1.654), rot=(0, P / 4, 0)):
            flat_panel(O, 1.022, 1.022, 0.076, 0.102, ANVIL)
            flat_panel((0, -0.038, 0), 0.927, 0.927, 0.046, 0.088, OCHRE)
        with at((0, 0, 1.654)):
            poly(
                [
                    (-0.381, 0.0),
                    (-0.041, -0.279),
                    (-0.041, -0.104),
                    (0.359, -0.104),
                    (0.359, 0.111),
                    (-0.041, 0.111),
                    (-0.041, 0.266),
                ],
                0.076,
                0.035,
                ANVIL,
                F,
            )
    # Several joined ground ledges read as a landslide apron.
    for i, (x, y, z, r) in enumerate(
        [
            (-2.673, 0.241, 0.757, 1.117),
            (-1.961, 1.066, 0.842, 1.306),
            (-0.65, -0.162, 0.684, 1.113),
            (0.381, 0.758, 0.716, 1.173),
            (1.707, 0.564, 0.653, 0.966),
            (2.819, 0.148, 0.427, 0.717),
            (-1.707, -1.011, 0.426, 0.691),
            (0.91, -0.637, 0.337, 0.617),
        ]
    ):
        d = (r, r * 0.836, r * 0.917)
        sandstone12(
            (x, y, z), d, i, rot=(0.291 * sin(2 * i), 0.197 * cos(2.87 * i), i * 0.79)
        )
        contact((x, y, z), (r * 1.691, r * 1.427, r * 1.534))
    for j in range(36):
        x = 3.567 * sin(j * 1.791)
        y = -1.368 - 0.837 * cos(2.377 * j)
        r = 0.119 + 0.092 * (1 + sin(j * 2.664))
        chip12(
            (x, y, r * 0.319),
            (r * 1.392, r * 0.784, r * 0.579),
            j,
            ["Qdb844e", "Qa66142", "Qb35e34", "Qde915a"][j % 4],
            n=6,
            rot=(0.17, 0.131, j * 0.169),
        )
    for j, (x, y, z, r) in enumerate(
        [
            (-1.403, 0.373, 2.976, 1.167),
            (-2.928, -0.798, 2.259, 0.717),
            (0.571, -0.447, 2.312, 0.714),
        ]
    ):
        key = "Slide" + str(j)
        with part(key, (x, y, z)):
            sandstone12(
                (x, y, z),
                (1.148 * r, r, 0.896 * r),
                j + 8,
                rot=(0.184, 0.284 - j * 0.263, j + 0.963),
            )
            contact((x, y, z), (1.693 * r, 1.653 * r, 1.641 * r), key)
        motion(key, "y", [0, 3.871 - 0.451 * j], "slide")
        cycle(key, "drop", phase=0.057 * j)


def bound_bale12(r, d, index):
    straw = ["Ocf8938", "Ode9c36", "Oda9743", "Oc97d29"][index % 4]
    with at(rot=SIDE, scale=(r, r, d)):
        turned(
            O,
            [
                (0.681, -0.506),
                (0.914, -0.493),
                (0.974, -0.462),
                (0.988, -0.351),
                (0.985, 0.324),
                (0.946, 0.457),
                (0.873, 0.49),
                (0.603, 0.506),
            ],
            straw,
            n=26,
            shade=lambda a, v, z, i: tone(
                straw, 1 + 0.072 * cos(a * 13 + z * 3) + 0.053 * sin(a * 5 + index)
            ),
        )
        for t in sides:
            lathe(
                (0, 0, t * 0.288),
                [(0.931, -0.041), (0.998, -0.039), (1, 0.041), (0.923, 0.044)],
                "Fe7d59c",
                n=24,
                closed=True,
            )
            spiral = []
            for i in range(89):
                a = i * 0.405 + index
                rho = 0.054 + i * 0.009
                spiral.append(
                    (rho * cos(a), rho * sin(a), t * (0.506 - 0.022 * rho * rho))
                )
            tube(spiral, 0.029, "Oefb75d", n=5)
            for j, (a, b) in enumerate(circle(15)):
                u = 0.566 + 0.177 * cos(j * 3.113 + index)
                stick(
                    (a * u, b * u, t * 0.49),
                    (a * u + 0.064 * b, b * u - 0.064 * a, t * 0.532),
                    0.014,
                    "Oe7af59",
                    0.008,
                    n=5,
                )
        for j in range(35):
            a = T * j / 35
            z = 0.219 * cos(j * 3.799)
            stick(
                (0.945 * cos(a), 0.945 * sin(a), z),
                (
                    0.991 * cos(a) - 0.094 * sin(a),
                    0.991 * sin(a) + 0.094 * cos(a),
                    z + 0.136,
                ),
                0.017,
                "Of4c46a",
                0.011,
                n=5,
            )


def bales12():
    edit(
        "Skew each bale on its own axis. Show compressed straw, overlapping cut spirals, loose stalks and canvas twine. Key each turn from the radius so the procession can roll across the lane."
    )
    placements = [
        (-2.184, -0.57, -0.378),
        (-0.824, 0.714, 0.326),
        (0.723, -0.423, -0.211),
        (2.094, 0.736, 0.432),
    ]
    for j, (x, y, a) in enumerate(placements):
        key = "Bale" + str(j)
        r = 0.657 + 0.021 * sin(1.743 * j)
        p = (x, y, r)
        with part(key, p), at(p, rot=(0, 0, a)):
            bound_bale12(r, 1.209, j)
        axis = [cos(a), 0, -sin(a)]
        contact(p, (r * 2, r * 2, 1.164), key, "cylinder", rotate=(0, a, P / 2))
        motion(key, "x")
        source.model.info["motion"][key]["axis_vector"] = axis
        cycle(key, "roll", 1, 0, 180 / (P * r))
    equipment()["roll_axis"] = "distance"


def ruts12():
    edit(
        "Cut real twin wheel paths into a continuous farm track. Compress the soil in crosswise ripples, kick the spoil into the banks and blend the ruts out to level road sockets."
    )

    def shape(x, y):
        offset = 0.054 * sin(y * 1.815) + 0.031 * cos(y * 2.465)
        lane = min(abs(abs(x - offset) - 0.811), abs(abs(x - offset) - 2.142))
        f = exp(-((lane / 0.258) ** 2))
        wash = sin(
            11.618 * y + 0.469 * x + 0.61 * sin(3 * y + x)
        ) * 0.078 + 0.018 * sin(22.58 * y - 0.234 * x)
        shoulder = 0.029 * cos(2.399 * x + 1.341 * y) + 0.016 * sin(
            9.32 * x - 0.576 * y
        )
        earth = (
            (1 - f) * shoulder
            + f * (wash - 0.082)
            + 0.051 * exp(-(((lane - 0.328) / 0.131) ** 2))
        )
        scale = min(1, max(0, (4 - abs(y)) / 0.744)) * min(
            1, max(0, (3 - abs(x)) / 0.344)
        )
        c = tint("Sbb8650", "S84502e", min(1, f * (0.717 - 3.921 * wash)))
        return earth * scale, tone(c, 1 + 0.062 * sin(x * 31.43 + y * 17.247))

    r, floor = sculpt_route12(8, "dirt", shape, "Sbd8047", 48, 96)
    for i in range(64):
        y = 3.731 * cos(i * 2.443)
        s = 1 if i % 2 else -1
        x = s * (2.732 + 0.124 * cos(i * 1.732)) if i % 3 else 0.137 * sin(i * 2.732)
        q = 0.032 + 0.031 * (sin(i * 1.418) + 1)
        chip12(
            (x, y, floor(x, y) + q * 0.135),
            (q, q * 0.861, 0.517 * q),
            i,
            "Q99714d" if i % 4 else "Q956743",
            n=5,
            rot=(0.178, 0.143, i * 0.115),
        )


def fallen_power12():
    edit(
        "Break the storm pole at its splintered foot. Fit a braced crossarm, glazed green insulators, three slack wire runs, a warning bolt on the timber and separate arc mounts at the severed ends."
    )
    wood = "K864934"
    a = V((-2.711, 0.354, 0.118))
    b = V((2.473, 0.179, 0.554))
    rough_bark(
        [a, a.lerp(b, 0.372), a.lerp(b, 0.67), b],
        [0.174, 0.154, 0.157, 0.142],
        wood,
        n=14,
    )
    for j in range(9):
        k = j * 2.418
        p = a + V((0.102, 0.118 * cos(k), 0.123 * sin(k)))
        end = V(
            (
                -2.952 - 0.194 * sin(j * 2.881),
                0.353 + 0.231 * cos(k),
                0.239 + 0.201 * sin(k),
            )
        )
        stick(p, end, 0.063, OAK if j % 2 else TEAK, 0.009, n=7)
    with at((-0.429, 0.286, 0.309), rot=(0, -0.086, -0.033)):
        for u in (-1.346, 1.449):
            cyl((u, 0, 0), 0.176, 0.112, LEAD, X, n=15)
            bolt((u, 0, 0.173), 0.052, Z, GILT)
        # A little danger plaque bolted directly to the fallen pole.
        with at((0, 0, 0.163)):
            poly([(-0.309, -0.157), (0.309, -0.157), (0, 0.321)], 0, 0.039, IRON)
            poly([(-0.259, -0.129), (0.259, -0.129), (0, 0.27)], 0.02, 0.029, AMBER)
            poly(
                [
                    (-0.031, -0.086),
                    (0.044, 0.026),
                    (-0.015, 0.026),
                    (0.057, 0.158),
                    (-0.044, 0.158),
                    (-0.096, -0.018),
                    (-0.02, -0.018),
                ],
                0.034,
                0.018,
                IRON,
            )
    # Two snapped cross braces contact the ground under the arm.
    head = 2.179
    box((head, 0.196, 0.732), (0.234, 3.101, 0.213), TEAK, 0.025)
    for s in sides:
        beam(
            (1.371, 0.216, 0.614),
            (head - 0.01, 0.217 + s * 1.201, 0.752),
            0.076,
            LEAD,
            0.011,
        )
        box((head, 0.213 + s * 1.269, 0.668), (0.281, 0.167, 0.118), IRON, 0.021)
        beam(
            (head, 0.213 + s * 1.269, 0.668),
            (head + 0.412, 0.213 + s * 1.367, 0.049),
            0.109,
            TEAK,
            0.018,
        )
        bolt((head - 0.13, 0.213 + s * 1.269, 0.727), 0.051, X, GILT)
    # Three glazed porcelain bells and differently bent cable ends.
    ends = [(-0.268, -1.514, 0.049), (0.946, -1.891, 0.059), (-1.449, 1.332, 0.048)]
    for i, y in enumerate([-0.918, 0.19, 1.333]):
        spindle((head, y, 0.993), 0.055, 0.486, LEAD, Z)
        for j in range(3):
            turned(
                (head, y, 0.826 + j * 0.116),
                [
                    (0.066, 0),
                    (0.162, 0.021),
                    (0.163, 0.048),
                    (0.139, 0.074),
                    (0.091, 0.089),
                    (0.087, 0.141),
                ],
                "J6caca4",
                n=15,
            )
        turned(
            (head, y, 1.197),
            [
                (0.076, 0),
                (0.117, 0.021),
                (0.117, 0.064),
                (0.067, 0.076),
                (0.069, 0.131),
                (0.121, 0.152),
                (0.113, 0.188),
            ],
            "Jb8d4ba",
            n=13,
        )
        a0 = (head, y, 1.294)
        p = ends[i]
        k = -1 if i < 2 else 1
        y1 = y + k * 0.412
        y2 = y1 + k * (0.146 + 0.49 * (i == 1))
        rope = [
            a0,
            (2.492, y1, 1.261),
            (2.887, y2, 0.858),
            (2.971, y2 + 0.157 * k, 0.331),
            (2.767, y2 + 0.237 * k, 0.094),
            (2.372, y2 + 0.271 * k, 0.037),
            (1.946, y2 + 0.179 * k, 0.041),
        ]
        if i == 1:
            rope.extend([(1.551, -1.471, 0.034), (1.312, -1.72, 0.034)])
        if i == 0:
            rope.extend([(0.723, -1.636, 0.034), (0.29, -1.624, 0.049)])
        if i == 2:
            rope.extend([(0.922, 2.074, 0.03), (-0.981, 1.665, 0.032)])
        rope.append(p)
        tube(rope, 0.024, ANVIL, n=8)
        q = V(p) + (V(p) - V(rope[-2])).normalized() * 0.129
        stick(p, q, 0.023, COPPER, n=8)
        signal("Flash" + str(i), (q.x, q.y, 0.112), "76c4ff", 2.381, 1.527)
    equipment()["blink"] = [["Flash0", "Flash2"], ["Flash1"]]
    contact((-0.069, 0.263, 0.311), (5.241, 0.331, 0.327), rotate=(0, 0, 0.083))
    contact((head, 0.18, 0.848), (0.431, 3.122, 0.531))


def wind_band12(turns, phase, height, k, c):
    # The two tapered hems loft a thin, folded sand ribbon. Its plan
    # centre drifts off the vertical, forcing a hooked silhouette.
    rows = []
    for i in range(51):
        u = i / 50
        t = height + u * (1 - height)
        z = 0.067 + 3.576 * t
        a = phase + T * turns * u
        r = 0.236 + t**1.137 * 1.241 + 0.114 * sin(a * 1.227 + k)
        x = 0.38 * sin(t * 4.889)
        y = 0.167 * sin(t * 3.313 + 0.571)
        w = 0.009 + (0.082 + 0.075 * t) * sin(u * P) ** 0.571
        row0 = []
        for dr, dz in [
            (-0.102, -0.776),
            (0.292, -0.881),
            (0.513, 0.028),
            (0.373, 0.918),
            (-0.018, 0.673),
        ]:
            span = r + dr * w + 0.048 * dz
            row0.append((x + span * cos(a), y + span * sin(a), z + dz * w))
        rows.append(row0)
    skin([u[::-1] for u in rows], c)


def devil12():
    edit(
        "Trace a crooked wind funnel with lofted, tapered sand ribbons. Counterturn a broken outer band of leaves and loose paper and catch a tattered hat and a local news sheet in the updraft."
    )
    with part("Vortex", (0, 0, 1.481)):
        for i in range(3):
            wind_band12(
                [1.773, 1.422, 1.683][i],
                i * T / 3,
                [0.016, 0.137, 0.027][i],
                i,
                ["Sae7043", "Sd69b5a", "Se2bc75"][i],
            )

        # Translucent wind veil behind the three ribs.
        def gust(p, i, a):
            t = p.z / 3.718
            p.x += 0.38 * sin(t * 4.889)
            p.y += 0.167 * sin(t * 3.313 + 0.571)
            return p

        sections(
            [
                (0.019, 0.093, 0.073),
                (0.253, 0.172, 0.194),
                (0.859, 0.304, 0.271),
                (1.332, 0.433, 0.446),
                (1.954, 0.63, 0.541),
                (2.497, 0.744, 0.775),
                (3.127, 0.967, 0.913),
                (3.49, 1.101, 1.05),
            ],
            "Gdbb77b",
            n=18,
            warp=gust,
        )
        for j in range(34):
            a = j * 2.37
            z = 0.046 + 0.103 * j
            r = 0.438 + 0.344 * z
            x = 0.329 * sin(z * 1.349) + r * cos(a)
            y = 0.141 * sin(z * 0.933 + 0.57) + r * sin(a)
            d = V((-0.154 * sin(a), 0.154 * cos(a), 0.084))
            p = V((x, y, z))
            if j % 4:
                petal(
                    p,
                    p + d,
                    0.046,
                    ["U638751", "Ube7939", "U9b7734"][j % 3],
                    normal=(cos(a), sin(a), 0),
                )
            else:
                with at(p, rot=(a * 0.334, 0.233, a)):
                    box(O, (0.189, 0.113, 0.014), IVORY, 0.005)
        with at((0.983, -1.095, 2.463), rot=(0.266, 0.391, 0.534)):
            sign_face(
                O, 0.701, 0.526, IVORY, F, r=0.012, t=0.019, back=(0, 0, 100, 100)
            )
        for j in range(3):
            r = 0.449 + 0.377 * j
            contact(
                (0, 0, 0.579 + j * 1.16), (2 * r, 2 * r, 1.178), "Vortex", "cylinder"
            )
    with part("Gust", (0, 0, 0.911)):
        wind_band12(0.684, 1.647, 0.596, 4, "Secc790")
        wind_band12(0.781, 1.98, 0.126, 7, "Sba905a")
        with at((-1.191, -0.554, 1.712), (0.316, -0.677, -0.598)):
            turned(
                O,
                [
                    (0.191, -0.046),
                    (0.388, -0.051),
                    (0.412, -0.013),
                    (0.376, 0.007),
                    (0.251, 0.019),
                    (0.211, 0.196),
                    (0.178, 0.266),
                    (0.094, 0.282),
                ],
                "Ocf9457",
                n=17,
            )
            ring((0, 0, 0.104), 0.229, 0.037, RED, Z, n=15, k=5)
    motion("Vortex", "y")
    motion("Gust", "y")
    cycle("Vortex", "spin", 1.239)
    cycle("Gust", "spin", -0.651)
    art = Print("f1deae", 228, 174)
    art.text(ANVIL, "POST", 50, 82, 86, 18, 1.59)
    for i in range(5):
        art.rect(LEAD, 27, 16 + 11 * i, 39, 5)
    art.rect(ANVIL, 73, 35, 38, 51)
    art.fill("f1deae", [(56, 23), (69, 41), (76, 29), (83, 46), (89, 23)])
    art.disk(OCHRE, 61, 51, 4.17, 5.361)
