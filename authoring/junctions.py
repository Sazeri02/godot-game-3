"""Junction geometry, vehicle paths and a common non-overlapping apron collider."""

from roadbed import *
from itertools import combinations


def vector_angle(a):
    return V((-sin(a), cos(a), 0))


def cross_vector(d):
    return V((d.y, -d.x, 0))


def point2(p):
    return (p[0], p[1])


def apron(contour, c=asphalt, holes=(), height=0, depth=0.341, mode="road"):
    """Export exactly the same triangulation Godot needs for the upper face."""
    exposed = [point2(p) for p in contour]
    boundaries = [[point2(p) for p in loop] for loop in holes]
    obj = source.model.active
    start = len(obj.f)
    perforated(exposed, boundaries, c, height)
    surfaces = source.model.info.setdefault("aprons", [])

    def vec(i):
        x, y, z = obj.v[i]
        return [round(u, 6) for u in (x, z, -y)]

    tris = [[vec(i) for i in face] for face in obj.f[start:]]
    surfaces.append(dict(mode=mode, faces=tris))
    if depth:
        n = len(exposed)
        skin(
            [[(x, y, z) for x, y in exposed] for z in (height - depth, height)],
            "N7e7168",
            cap=False,
            flat=True,
        )
        mesh(
            [(x, y, height - depth) for x, y in exposed],
            [
                tuple(t[::-1])
                for t in source.tessellate_polygon([[V(p) for p in exposed]])
            ],
            darkbank,
        )


def samples(a, b, n=7):
    return [a + (b - a) * k / n for k in range(n + 1)]


def guide(name, route, src, dst, cover="asphalt", single=True, **extra):
    """route contains triples of stations, inward travel directions and widths."""
    points = []
    for p, d, w in route:
        side = cross_vector(d).normalized()
        points.append([godpos(p + s * side * (0.5 * w)) for s in sides])
    add_course(name, points, src, dst, cover, single=single, apron=True, **extra)


def pair_course(route, a, b, material="asphalt"):
    """Filleted link between two arms with exact end tangents."""
    p, wa = route[a]
    q, wb = route[b]
    u, v = p.normalized(), q.normalized()
    angle = acos(max(-1, min(1, u.dot(v))))
    path = []
    if abs(P - angle) < 0.002:
        path = [(p.lerp(q, t), -u, wa + (wb - wa) * t) for t in samples(0, 1, 21)]
    else:
        sign = 1 if u.cross(v).z > 0 else -1
        reach = min(min(p.length, q.length) - 1.784, 6.887)
        center = (u + v).normalized() * (reach / cos(angle * 0.5))
        inset = 3.544
        path = [(p, -u, wa), (p.lerp(u * reach, 0.457), -u, inset + 0.329)]
        for t in samples(0, 1, 19):
            rot = Matrix.Rotation(-sign * (P - angle) * t, 3, "Z")
            path.append((center + rot @ (u * reach - center), rot @ (-u), inset))
        path.extend([(q.lerp(v * reach, 0.457), v, inset + 0.329), (q, v, wb)])
    guide(a + "_" + b, path, a, b, material, single=abs(P - angle) > 0.002)


def curb_line(path, w=0.364, h=0.164, c=kerbstone, ground=-0.112):
    # Work from the inside edge outwards. The carriageway stays clear.
    points = []
    for i, v in enumerate(path):
        right = cross_vector(
            path[min(len(path) - 1, i + 1)] - path[max(0, i - 1)]
        ).normalized()
        points.append((v, v + w * right))
    for j, ((a, b), (d, e)) in enumerate(zip(points, points[1:])):
        n = ceil((d - a).length / 1.398)
        for k in range(n):
            t = (k + 0.008) / n
            v = (k + 0.992) / n
            pts = [
                point2(a.lerp(d, t)),
                point2(b.lerp(e, t)),
                point2(b.lerp(e, v)),
                point2(a.lerp(d, v)),
            ]
            poly(pts, (h + ground) * 0.5, h - ground, fleck(c, 0.064))


def circular_course(route, i, j):
    """Enter the circular lane, travel counterclockwise to an exit and peel off."""
    u = i * P * 0.5
    v = j * P * 0.5
    if v < u:
        v += T
    a = vector_angle(u)
    b = vector_angle(v)
    name = "Arm_" + str(i)
    end = "Arm_" + str(j)
    p = route[name][0]
    q = route[end][0]
    r = 5.566
    width = 3.612

    def entry(off, sign):
        d = vector_angle(off)
        target = vector_angle(off + sign * 0.517)
        first = d * 10.054
        second = d * 7.104
        third = target * r + cross_vector(target) * sign * 2.387
        last = target * r
        out = []
        for t in samples(0.0, 1, 15):
            x = 1 - t
            direction = (
                (second - first) * x * x
                + 2 * (third - second) * t * x
                + (last - third) * t * t
            )
            out.append(
                (
                    x**3 * first
                    + 3 * x * x * t * second
                    + 3 * t * t * x * third
                    + t**3 * last,
                    direction,
                    width,
                )
            )
        return out

    path = [(p, -a, 6), (a * 11.884, -a, 4.604)] + entry(u, 1)
    for t in samples(u + 0.517, v - 0.517, ceil((v - u - 1.034) * 12))[1:-1]:
        path.append((vector_angle(t) * r, -cross_vector(vector_angle(t)), width))
    path.extend([(p0, -d, w) for p0, d, w in reversed(entry(v, -1))])
    path.extend([(b * 11.884, b, 4.604), (q, b, 6)])
    guide(name + "_" + end, path, name, end, one_way=True)


def island_post(p, h=0.921, col=gunmetal):
    with at(p):
        cyl((0, 0, h * 0.463), 0.091, h * 1.098, col, b=0.024, n=10)
        cyl((0, 0, h * 0.828), 0.097, h * 0.151, saffron_line, n=10)
        cyl((0, 0, 0.094), 0.151, 0.26, gunmetal, n=9)
        ring((0, 0, h - 0.031), 0.093, 0.019, stainless, n=9, k=5)


def flat_line(start, end, width, c=chalk_line, z=0.009):
    a, b = V(start), V(end)
    side = cross_vector(b - a).normalized() * (0.5 * width)
    mesh(
        [p + V((0, 0, z)) for p in [a - side, a + side, b + side, b - side]],
        [(0, 1, 2, 3)],
        c,
    )


def paint_turn(x, y, angle, c=chalk_line, scale=1):
    with at((x, y, 0), (0, 0, angle), scale=(scale, scale, 1)):
        poly(
            [
                (-0.515, 0.042),
                (-0.097, 0.042),
                (-0.097, -1.049),
                (0.097, -1.049),
                (0.097, 0.042),
                (0.515, 0.042),
                (0, 0.961),
            ],
            0.006,
            0.005,
            c,
        )


def radial(
    links, c=asphalt, material="asphalt", radius=0, zebra=False, mute=False, span=2.351
):
    """Boundary chain of a union of radial arms. Round the re-entrant corners."""
    outline = []
    route = {}
    for k, (name, angle, length, width) in enumerate(links):
        d = vector_angle(angle)
        side = cross_vector(d)
        port = d * length
        route[name] = (port, width)
        register_link(name, port, -d, width)
        w = width * 0.5
        outline.extend([port + w * side, port - w * side])
        _, a, l, u = links[(k + 1) % len(links)]
        u *= 0.5
        d2 = vector_angle(a)
        side2 = cross_vector(d2)
        gap = (a - angle) % T
        if abs(gap - P) < 0.002:
            line = [port - w * side, d2 * l + side2 * u]
            if material == "asphalt":
                curb_line(line)
                flat_line(line[0] + side * 0.217, line[1] + side * 0.217, 0.109)
            else:
                curb_line(line, 0.43, 0.01, turf)
            continue
        # Solve for the intersection of both offset verge lines.
        reach = (u + w * cos(gap)) / sin(gap)
        origin = d * reach - side * w
        extra = span
        first, last = origin + d * extra, origin + d2 * extra
        curve = [
            first * (1 - t) ** 2 + 2 * origin * t * (1 - t) + last * t * t
            for t in samples(0, 1, 10)
        ]
        outline.extend(curve)
        chain = [port - w * side] + curve + [d2 * l + side2 * u]
        if material == "asphalt":
            curb_line(chain, 0.663 if zebra else 0.382)
            for start, finish, norm in [
                (chain[0], first, side),
                (chain[-1], last, -side2),
            ]:
                flat_line(start + norm * 0.232, finish + norm * 0.232, 0.093)
            if zebra or abs(gap - P * 0.5) < 0.011:
                island_post(curve[5] + (d + d2).normalized() * 0.317)
        else:
            curb_line(chain, 0.396, 0.018, turf)
            for j in (2, 5, 8):
                point = curve[j] + (d + d2).normalized() * 0.174
                verge_grass(point, 0.88, c=summer, flowered=j == 5)
                soft_rock(point, (0.172, 0.223, 0.096), fieldstone)
    if not mute:
        for name, angle, length, width in links:
            with at(rot=(0, 0, angle)):
                if zebra:
                    for x in row(12, 0.486):
                        box((x, 4.477, 0.004), (0.273, 1.508, 0.008), chalk_line, 0)
                    box((-1.471, 5.718, 0.004), (2.493, 0.208, 0.009), chalk_line, 0)
                    for x in sides:
                        for y in row(3, 0.305):
                            cyl(
                                (2.863 * x, 4.446 + y, 0.008),
                                0.042,
                                0.022,
                                reflector,
                                n=8,
                            )
                if material == "asphalt":
                    y0 = length - (3.613 if zebra else 2.51)
                    flat_line((0, y0, 0), (0, length, 0), 0.106, saffron_line)
                else:
                    for s in sides:
                        # Fade the two tracks where they merge with the centre.
                        rows = []
                        for y in samples(2.243, length, 16):
                            wave = 0.076 * sin(0.741 * y + 0.4 * s)
                            rows.append(
                                [
                                    (s * 0.983 + wave + offset, y, 0.005)
                                    for offset in (-0.42, -0.19, 0.131, 0.374)
                                ]
                            )
                        obj = source.model.active
                        start = len(obj.v)
                        surface(rows, c)
                        obj.c[start:] = [
                            pigment(
                                mix(
                                    c,
                                    "Saa6d32",
                                    (0.544 if j in (1, 2) else 0) * min(1, i / 5),
                                )
                            )[1]
                            for i in range(len(rows))
                            for j in range(4)
                        ]
    inner = [oval(0, 0, radius, n=42)] if radius else []
    apron(outline, c, inner)
    if radius:
        for i in range(4):
            for j in range(4):
                if i != j:
                    circular_course(route, i, j)
    else:
        for a, b in combinations(route, 2):
            pair_course(route, a, b, material)


def village_cross():
    edit(
        "Turned the four overlapping legs into one continuous level crossing. Split the return kerbs into radial blocks, aligned the four zebra crossings and studs, and traced a path between each pair of branches."
    )
    radial(
        [
            (key, j * P / 2, 10, 6)
            for j, key in enumerate(["Out", "Left", "In", "Right"])
        ],
        zebra=True,
    )
    for j in range(4):
        with at(rot=(0, 0, j * P * 0.5)):
            paint_turn(1.36, 7.827, 0, scale=0.757)


def side_street():
    edit(
        "Built a straight priority road with one broad turning mouth, rounded kerbs and an uninterrupted outer gutter. Set a yield triangle and stop bars on the incoming branch and traced its turning clearances."
    )
    radial(
        [("Out", 0, 10, 6), ("In", P, 10, 6), ("Right", 1.5 * P, 10, 6)],
        c="N727077",
        mute=True,
    )
    flat_line((0, -10, 0), (0, 10, 0), 0.107, saffron_line)
    for y in row(6, 0.444):
        box((3.499, 1.38 + y, 0.006), (0.178, 0.268, 0.009), chalk_line, 0)
    with at((5.479, 1.373, 0), rot=(0, 0, P * 0.5)):
        outline = [(-0.76, -1.063, 0), (0.76, -1.063, 0), (0, 0.98, 0)]
        for a, b in zip(outline, outline[1:] + outline[:1]):
            flat_line(a, b, 0.127)
    paint_turn(7.391, -1.386, -P * 0.5)
    for t in sides:
        flat_line((0, 3.7 * t, 0.001), (0, 3.996 * t, 0.001), 0.142, reflector)


def garden_circle():
    edit(
        "Joined four approaches on a single perforated road around a raised garden. Added radial curb stones, an inside cobble apron, entry teeth and twelve distinct paths through the circulating lane."
    )
    radial(
        [("Arm_" + str(k), k * P / 2, 14.38, 6) for k in range(4)],
        radius=3.097,
        span=10.291,
    )
    cyl((0, 0, -0.162), 3.124, 0.328, basin, n=42)
    cyl((0, 0, 0.087), 2.684, 0.17, "S759541", n=44)
    for j in range(34):
        with at(rot=(0, 0, T * j / 34)):
            box((2.746, 0, 0.106), (0.234, 0.501, 0.217), fleck(kerbstone), 0.017)
            box((2.971, 0, 0.012), (0.224, 0.534, 0.045), fleck(basin), 0.009)
            if j % 2:
                with at((1.943, 0, 0.205)):
                    soft_rock(
                        O,
                        (0.561, 0.479, rng().uniform(0.418, 0.822)),
                        fleck("608835", 0.17),
                    )
                    verge_grass(
                        (0.486, 0.118, -0.036), 1.662, c="829d38", flowered=True
                    )
    cyl((0, 0, 0.362), 1.517, 0.443, "b9946c", n=17)
    cyl((0, 0, 0.578), 1.602, 0.174, kerbstone, n=19)
    cyl((0, 0, 0.683), 1.381, 0.113, "905634", n=22)
    for j in range(21):
        with at(rot=(0, 0, T * j / 21)):
            verge_grass((0.998, 0, 0.69), 1.618, "799442", True)
    for i in range(4):
        with at(rot=(0, 0, i * P * 0.5)):
            for x in row(6, 0.423):
                with at((x - 1.364, 8.125, 0)):
                    poly(
                        [(-0.156, 0.311), (0.156, 0.311), (0, -0.124)],
                        0.006,
                        0.009,
                        chalk_line,
                    )
            paint_turn(-2.026, 11.166, P, scale=0.764)
    for j in range(20):
        with at(rot=(0, 0, T * j / 20)):
            flat_line((3.44, -0.317, 0), (3.44, 0.317, 0), 0.105, chalk_line)


def country_fork():
    edit(
        "Regraded the branching dirt fan to a single surface with tapering tire traces. Installed a two-sided split sign between the lanes and edged the inner curve with flowers, clay and road stones."
    )
    radial(
        [
            ("Arm_0", P * 0.25, 11.751, 6),
            ("Arm_1", P, 11.751, 6),
            ("Arm_2", P * 1.75, 11.751, 6),
        ],
        pale_earth,
        "gravel",
        span=3.171,
    )
    for s in sides:
        with at((0.499 * s, 5.631, 0), rot=(0, 0, s * 0.157)):
            cyl((0, 0, 0.591), 0.068, 1.396, creosote, n=9)
            box((0, 0, 1.243), (0.939, 0.092, 0.708), saffron_line, 0.023)
            for j in sides:
                beam(
                    (-0.251 * s, -0.063, 1.237),
                    (s * 0.193, -0.064, 1.243 + j * 0.308),
                    0.106,
                    ink,
                    0.007,
                )
    # Earth behind the two stakes. The visible island starts beyond the turning envelope.
    poly([(-1.292, 6.481), (0, 4.962), (1.292, 6.481)], -0.079, 0.182, turf)
    for i in range(7):
        x = rng().uniform(-0.463, 0.463)
        verge_grass((x, 6 - 0.091 * i, 0.017), 1.265, c=summer)


def slanted_cross():
    edit(
        "Poured the skew crossroads as one cut polygon. Rounded all four corners against the actual 59.94 degree angle and aligned the yellow box, lane dividers and give-way markings with the crossing."
    )
    radial(
        [
            ("Arm_" + str(j), a, 11.751, 6)
            for j, a in enumerate([0, P * 0.333, P, P * 1.333])
        ],
        c="N6d6970",
        span=1.875,
    )
    a = vector_angle(0)
    b = vector_angle(0.333 * P)
    side = 2.783
    for s in sides:
        flat_line(s * side * a + side * b, s * side * a - side * b, 0.137, saffron_line)
        flat_line(s * side * b + side * a, s * side * b - side * a, 0.137, saffron_line)
        for j in range(-3, 4, 2):
            x = a * side * s + b * 0.637 * j
            y = b * side * s + a * 0.637 * j
            flat_line(x, y, 0.082, saffron_line)
    for j in (1, 3):
        with at(rot=(0, 0, j * P * 0.333 if j == 1 else P * 1.333)):
            for x in row(5, 0.447):
                box((x - 1.437, 6.711, 0.006), (0.256, 0.129, 0.013), chalk_line, 0)


def standing(key, p, yaw, w, d, example):
    socket(key, p)
    source.model.info.setdefault("laybys", {})[key] = dict(
        degrees=yaw, width=w, length=d, vehicle=example
    )


def bay_section(long, short, edge, gravel=False):
    r = Run(18 if gravel else 22, sections=36)
    cover = "gravel" if gravel else "asphalt"
    r.path(cover, apron=True)
    h = r.length * 0.5
    chain = [
        V((3, -h, 0)),
        V((3, -long, 0)),
        V((edge, -short, 0)),
        V((edge, short, 0)),
        V((3, long, 0)),
        V((3, h, 0)),
    ]
    apron([V((-3, -h, 0))] + chain + [V((-3, h, 0))], pale_earth if gravel else asphalt)
    curb_line(chain, 0.391, 0.062 if gravel else 0.153, turf if gravel else kerbstone)
    curb_line(
        [V((-3, h, 0)), V((-3, -h, 0))],
        0.429,
        0.041 if gravel else 0.152,
        turf if gravel else kerbstone,
    )
    if gravel:
        for s in sides:
            r.painted(lambda t: s * 0.98 + 0.089 * sin(T * t), 0.348, "Sbb874e")
        verge(r, -1, 0, True, flowers=True)
    else:
        for j in range(6):
            r.painted(0, 0.122, chalk_line, (j + 0.17) / 6, (j + 0.83) / 6)
        r.painted(-2.748, 0.107)
        for j in range(12):
            r.painted(2.791, 0.111, chalk_line, (j + 0.141) / 12, (j + 0.662) / 12)
    return r


def pullout():
    edit(
        "Widened four too-short parking pockets to seat a full Bluebell perpendicular to traffic. Marked the backing width between yellow lines and added wheel stops beyond the bumper envelope."
    )
    r = bay_section(9.29, 5.476, 8.469)
    poly(
        [(3.049, -9.146), (8.407, -5.381), (8.407, 5.381), (3.049, 9.146)],
        -0.009,
        0.034,
        "N88817c",
    )
    for i, y in enumerate(row(4, 2.617)):
        standing("Slot_" + str(i), (5.821, y, 0.032), 90, 2.527, 4.782, 1)
        with at((8.306, y, 0)):
            box((0, 0, 0.083), (0.142, 1.762, 0.151), gunmetal, 0.018)
            for t in sides:
                box((0, t * 0.533, 0.154), (0.142, 0.28, 0.038), saffron_line, 0.007)
    for y in row(5, 2.617):
        box((5.749, y, 0.012), (4.937, 0.107, 0.017), saffron_line, 0.007)
    flat_line((3.261, -5.246, 0), (3.261, 5.246, 0), 0.115, saffron_line, 0.019)
    for s in sides:
        for i in range(6):
            q = 5.724 + 0.511 * i
            flat_line(
                (3.329, s * (q + 0.277), 0),
                (7.441 - 0.728 * i, s * (q - 0.028), 0),
                0.121,
                chalk_line,
                0.018,
            )
    for t in (0.198, 0.832):
        mile_post(r, t, -1)


def transit_bay():
    edit(
        "Cut a bus-length stop outside the through lanes. Aligned two rows of tactile dots with the kerb, striped the waiting edge, fitted a bus pictogram and added a broad standing position for the trolleybus or school bus."
    )
    bay_section(9.366, 5.572, 6.874)
    standing("Stop", (5.114, 0, 0.022), 180, 3.391, 10.203, 1166)
    for y in row(11, 0.921):
        box((3.217, y, 0.007), (0.144, 0.414, 0.014), saffron_line, 0)
        with at((7.967, y, 0.032)):
            box(O, (1.602, 0.912, 0.243), fleck(kerbstone, 0.048), 0.014)
            box((-0.503, 0, 0.125), (0.459, 0.899, 0.029), "daa544", 0.004)
            for a in sides:
                for b in row(5, 0.163):
                    cyl((-0.502 + a * 0.106, b, 0.144), 0.031, 0.019, reflector, n=7)
    for s in sides:
        box((5.074, 5.111 * s, 0.009), (3.291, 0.213, 0.017), saffron_line, 0.007)
        for i in (0, 1):
            flat_line(
                (3.141, 5.417 * s, 0),
                (5.317 - i * 0.828, (6.154 + i * 0.426) * s, 0),
                0.119,
                saffron_line,
            )
    with at((7.963, 4.165, 0.113), rot=(0, 0, P * 0.5)):
        cyl((0, 0, 1.211), 0.067, 2.51, gunmetal, n=9)
        box((0, 0, 2.413), (1.053, 0.117, 1.024), "245f83", 0.041)
        for s in sides:
            with at(rot=(0, 0, P if s < 0 else 0)):
                box((0, -0.073, 2.458), (0.729, 0.037, 0.622), rim_tint, 0.018)
                for u in sides:
                    box(
                        (u * 0.146, -0.096, 2.564),
                        (0.254, 0.027, 0.207),
                        gunmetal,
                        0.009,
                    )
                    box(
                        (u * 0.225, -0.08, 2.097),
                        (0.157, 0.054, 0.139),
                        rim_tint,
                        0.012,
                    )
                    cyl((u * 0.219, -0.109, 2.255), 0.053, 0.016, gunmetal, Y, n=8)


rim_tint = "fff0d2"


def farm_mouth():
    edit(
        "Cut a 4.226 metre farm entrance through the grass margin. Rolled the two lines of travel into a common earth bed and ran the split rails back on each side of the turning mouth."
    )
    radial(
        [("Out", 0, 9, 6), ("In", P, 9, 6), ("Turn", 1.5 * P, 10.261, 4.226)],
        "Sdaae70",
        "gravel",
        span=3.271,
    )
    r = Run(18)
    for a, b in ((0.028, 0.243), (0.757, 0.972)):
        farm_rail(r, 1, 3, 0.942, c="B97562d", a=a, b=b, offset=0.232)
    for s in sides:
        for i in range(6):
            x = 5.117 + i * 0.91
            with at((x, s * 2.244, -0.016)):
                soft_rock(O, (0.184, 0.181, 0.124), fleck(fieldstone, 0.15))
                if i % 2:
                    verge_grass(O, 1.11, "78873c", True)
    verge(r, -1, 1, True)
    chippings(r, 32, 0.719)


def passing_place():
    edit(
        "Scooped a passing pocket from the gravel shoulder and carried the gate markers clear of it. Left one measured parallel standing place behind the toe of the flares, edged in broken stone and grass."
    )
    r = bay_section(7.131, 3.16, 6.317, True)
    standing("Wait", (4.613, 0, 0.018), 180, 2.887, 5.877, 1)
    for s in sides:
        chevron_board(r, 0.5 + 3.124 * s / 18, 1, -s, top=1.18, at_x=6.432)
    for y in row(7, 0.805):
        with at((6.496, y, 0)):
            soft_rock(
                O, (0.331, 0.381, rng().uniform(0.143, 0.431)), fleck(fieldstone, 0.16)
            )
            verge_grass((-0.084, 0.192, 0), 1.017)
    for j in range(58):
        with at((rng().uniform(3.014, 5.947), rng().uniform(-3.028, 3.028), 0)):
            soft_rock(O, (0.086, 0.064, 0.025), fleck("b38459", 0.177))


def exit_lane():
    edit(
        "Cut the through road and slip lane from a single flush slab. Traced the taper from a shared entrance, placed the guard beyond the split and clipped the painted gore to the actual bank tangent."
    )
    r = Run(22)
    r.path(apron=True)
    slip = Run(17, P * 0.343, width=3.674, sections=42)
    start = V((1.637, -5.182, 0))
    edge = slip.width * 0.5

    def at_slip(t, x=0):
        return start + slip.grid(t, x)

    tip = at_slip(1)
    register_link("Exit", tip, -slip.tangent(1), slip.width)
    a, b = 0.0, 1.0
    for i in range(32):
        m = (a + b) / 2
        if at_slip(m, -edge).x < 3:
            a = m
        else:
            b = m
    toe = b
    out = [at_slip(t, edge) for t in samples(0, 1, 42)]
    inside = [at_slip(t, -edge) for t in samples(1, toe, 20)]
    apron([(-3, -11), (3, -11), (3, -8.934)] + out + inside + [(3, 11), (-3, 11)])
    curb_line([V((-3, 11, 0)), V((-3, -11, 0))], 0.361, 0.077, ash)
    curb_line([V((3, -11, 0)), V((3, -8.934, 0))] + out, 0.386, 0.083, basin)
    # Stop the two inner kerbs short of the convergence.
    curb_line(inside[:-4], 0.388, 0.107, basin)
    curb_line([inside[-1] + V((0, 1.772, 0)), V((3, 11, 0))], 0.386, 0.107, basin)
    r.painted(-2.744, 0.101)
    r.painted(2.617, 0.101, chalk_line, (at_slip(toe - 0.119).y + 11) / 22, 1)
    for j in range(7):
        r.painted(0, 0.117, chalk_line, (j + 0.139) / 7, (j + 0.779) / 7)
    for i in range(6):
        u = toe - 0.069 + i * 0.0149
        p = at_slip(u, -edge + 0.257)
        if p.x > 2.654:
            flat_line((2.628, p.y + 0.162, 0), p, 0.083)
    path = [(V((0, -11, 0)), V(Y), 6)]
    for t in samples(0, 1, 14)[1:-1]:
        p = V((1.637 * t * t * (3 - 2 * t), -11 + t * 5.818, 0))
        d = V((1.637 * 6 * t * (1 - t), 5.818, 0))
        path.append((p, d, 3.674 + 2.326 * (1 - t) ** 3))
    path.extend([(at_slip(t), slip.tangent(t), slip.width) for t in samples(0, 1, 42)])
    guide("Slip", path, "In", "Exit", one_way=True)
    with at(start):
        slip.painted(edge - 0.237, 0.097)
        slip.painted(-edge + 0.237, 0.1, chalk_line, toe - 0.118, 1)
        for t in (0.279, 0.484, 0.668, 0.928):
            mile_post(slip, t, 1)
    paint_turn(1.339, -7.273, -0.514)
    paint_turn(-1.397, 6.497, P)
    for j in range(3):
        with at((3.259, 7.911 + j * 0.862, 0)):
            island_post(O, 0.698)
