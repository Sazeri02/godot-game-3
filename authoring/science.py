"""High ground and the research park. Use local yoke coordinates for paired
altitude and azimuth controls. Antenna feeds point at the parabolic focus."""

from mountains import *

lab_blue = "305277"
insulator = "eee8d5"
space = "263646"
copper_trim = "c37037"
lab_orange = "dc5a29"
lab_window = "G436c8c"


def octagon_wall(r, z, h, n, trim, c, fn):
    # Tangent faces meet beneath the vertical expansion joints.
    width = 2 * r * tan(P / n)
    for j in range(n):
        with at((0, 0, z), rot=(0, 0, T * j / n)), at((0, -r, 0)):
            faces = fn(j, width)
            bond(width, h, faces, c)
            box((width * 0.5, -0.019, h * 0.5), (0.174, 0.236, h), trim, 0.012)


def azimuth_deck(radius, height, tint, rail=1.083):
    r = radius
    cyl((0, 0, height - 0.176), r, 0.317, tint, n=42, b=0.041)
    for v in (0.14, rail * 0.516, rail):
        ring(
            (0, 0, height + v),
            r - 0.079,
            0.049 if v < rail else 0.073,
            creamery,
            Z,
            n=48,
            k=6,
        )
    for j in range(30):
        with at(rot=(0, 0, T * j / 30)):
            cyl(
                (0, r - 0.079, height + rail * 0.46),
                0.053,
                rail * 1.077,
                tint,
                n=8,
                b=0,
            )
            if j % 2 == 0:
                beam(
                    (0, r - 1.706, height - 1.269),
                    (0, r - 0.221, height - 0.31),
                    0.185,
                    tint,
                    0.009,
                )


def observatory_house():
    edit(
        "Cut an open observing slot through a standing-seam dome. Built the long refractor on a bored fork with independent altitude and azimuth pivots. Set the drum on a radial reading room with a ring gallery and an arched public entrance."
    )
    r = 5.188
    base = 0.166
    h = 4.721
    cyl((0, 0, 0.083), r + 0.281, base, basalt, n=36)

    def wall_face(j, length):
        if j == 0:
            return [
                swing_pair(
                    0,
                    2.476,
                    0,
                    2.985,
                    lab_blue,
                    creamery,
                    "Lobby",
                    "Entry",
                    True,
                    2,
                    depth=1.987,
                    kind="walk",
                )
            ]
        if j == 6:
            return [entry(0, c=lab_blue, key="Rear", name="Back")]
        return [hatch(0, 1.608, 0.989, 2.338, "stone", lab_blue, lab_blue, 2, 3)]

    octagon_wall(r, base, h, 12, creamery, insulator, wall_face)
    for j in range(12):
        with at(rot=(0, 0, T * j / 12)), at((0, -r, 0)):
            if j == 0:
                stone_arch(2.723, 3.328, 0.92, sillstone)
                for t in sides:
                    lantern_bracket((1.579 * t, -0.136, 2.802), 1.41)
            elif j != 6:
                box(
                    (0, -0.073, 0.504),
                    (0.048 + 2 * r * tan(P / 12), 0.186, 0.314),
                    lab_blue,
                    0.019,
                )
    azimuth_deck(6.721, h + base, lab_blue)
    with at((0, 0, h + base)):
        cyl((0, 0, 0.629), 5.181, 1.287, lab_blue, n=48, b=0.063)
        for z in (0.114, 1.086):
            cyl((0, 0, z), 5.344, 0.199, space, n=48)
        for j in range(32):
            with at(rot=(0, 0, T * j / 32)):
                box((0, -5.171, 0.627), (0.72, 0.082, 0.419), steel, 0.026)
                for x in row(5, 0.117):
                    box((x, -5.226, 0.621), (0.069, 0.057, 0.327), lab_blue, 0.006)
        with at((0, 0, 1.648)), part("Dome"):
            R = 5.136
            C = 1.447

            def point(x, a, radius=R):
                y = sqrt(radius * radius - x * x)
                return (x, -y * cos(a), y * sin(a))

            cyl((0, 0, -0.176), 5.411, 0.319, lab_blue, n=52)
            ring((0, 0, -0.112), 5.396, 0.058, gilt, Z, n=56, k=7)
            for t in sides:
                with at(scale=(t, 1, 1)):
                    left = asin(C / R)
                    edge = [
                        R * sin(left + (P * 0.5 - left - 0.004) * k / 16)
                        for k in range(17)
                    ]
                    grid = [[point(x, P * j / 36) for j in range(37)] for x in edge]
                    surface(grid, insulator, reverse=True, back=smoke, thickness=0.062)
                    for x in edge[:15:3]:
                        tube(
                            [point(x, P * j / 36, R + 0.011) for j in range(37)],
                            0.083 if x > C else 0.147,
                            quartz if x > C else lab_blue,
                            n=8,
                        )
                    for a in (
                        0.189,
                        0.531,
                        0.862,
                        1.257,
                        1.657,
                        1.998,
                        2.326,
                        2.689,
                        2.998,
                    ):
                        tube(
                            [point(x, a, R + 0.009) for x in edge], 0.026, "a4adb1", n=5
                        )
                    for a in (0.164, 0.677, 1.146, 1.748, 2.452, 2.962):
                        ell(point(C + 0.173, a, R + 0.058), 0.077, gilt, n=8, m=4)
            start = 1.796
            path = [start + (P - start) * j / 16 for j in range(17)]
            shutter = [[point(x, a, R + 0.033) for x in row(11, C / 5)] for a in path]
            surface(shutter, "6f95ab", back=space, thickness=0.059)
            for row0 in shutter:
                tube(row0, 0.044, steel, n=6)
            for t in sides:
                with at((t * 1.241, 0, 1.066), rot=axes(X)):
                    turned(
                        O,
                        [
                            (0.194, -0.156),
                            (0.45, -0.156),
                            (0.454, 0.156),
                            (0.194, 0.156),
                        ],
                        brass,
                        22,
                        closed=True,
                    )
                    # Stem of the fork stays below the bore.
                box((t * 1.231, 0, 0.372), (0.274, 0.41, 0.87), lab_blue, 0.039)
            with part("Refractor", (0, 0, 1.066)), at(
                (0, 0, 1.066), rot=(-0.731, 0, 0)
            ):
                cyl(O, 0.131, 2.761, tin, X, n=15)
                with at(rot=axes(F)):
                    turned(
                        O,
                        [
                            (0.32, -0.681),
                            (0.658, -0.488),
                            (0.881, 0.152),
                            (0.801, 0.498),
                            (0.686, 0.722),
                            (0.624, 4.627),
                            (0.838, 4.767),
                            (0.867, 6.106),
                            (0.681, 6.128),
                            (0.658, 5.711),
                        ],
                        lab_blue,
                        26,
                    )
                    for v, r1 in [
                        (-0.327, 0.776),
                        (0.394, 0.839),
                        (0.736, 0.699),
                        (4.575, 0.657),
                        (4.891, 0.863),
                        (6.047, 0.907),
                    ]:
                        ring((0, 0, v), r1, 0.067, brass, Z, n=26, k=6)
                    cyl((0, 0, 5.747), 0.678, 0.114, gun, n=24)
                    ell((0, 0, 5.808), (0.621, 0.621, 0.143), gloss("27637b"), n=20)
                    ell((0.191, 0.198, 5.923), (0.159, 0.079, 0.028), ice, n=11)
                    socket("Objective", (0, 0, 6.14))
            motion("Refractor", "x", [-31, 22])
        motion("Dome", "y")
        note(
            instruments=[
                dict(
                    azimuth="Dome",
                    pitch="Refractor",
                    target="Objective",
                    up=degrees(0.731),
                )
            ]
        )


def receiver(p, scale=1, tilt=43, yaw=0, key="East", tint=lab_blue):
    """Solid folded parabolic reflector, feed phase centre at its focus.
    Local Z is the plane of the azimuth bearing. Both yoke cheeks are bored."""
    az = "Pan" + key
    pitch = "Dish" + key
    target = "Feed" + key
    with at(p, rot=(0, 0, radians(yaw)), scale=scale):
        turned(
            O,
            [
                (1.477, 0),
                (1.467, 0.222),
                (0.973, 0.582),
                (0.738, 1.897),
                (0.997, 2.264),
                (0.997, 2.427),
            ],
            insulator,
            24,
        )
        for j in range(8):
            with at(rot=(0, 0, P * j / 4)):
                beam((0, -1.366, 0.128), (0, -0.736, 1.71), (0.187, 0.191), tint, 0.012)
        cyl((0, 0, 2.328), 1.028, 0.246, space, n=24)
        with at((0, 0, 2.464)), part(az):
            turned(
                O, [(1.092, 0), (1.092, 0.166), (0.968, 0.25), (0.692, 0.561)], tint, 24
            )
            for t in sides:
                beam(
                    (t * 0.398, 0, 0.17),
                    (t * 1.019, 0, 1.359),
                    (0.344, 0.479),
                    tint,
                    0.033,
                )
                with at((t * 1.037, 0, 1.708), rot=axes(X)):
                    turned(
                        O,
                        [
                            (0.201, -0.208),
                            (0.422, -0.208),
                            (0.442, -0.164),
                            (0.442, 0.162),
                            (0.389, 0.208),
                            (0.201, 0.208),
                        ],
                        lab_orange,
                        18,
                        closed=True,
                    )
            with part(pitch, (0, 0, 1.708)), at(
                (0, 0, 1.708), rot=(-radians(tilt), 0, 0)
            ):
                cyl(O, 0.17, 2.636, steel, X, n=14)
                for t in sides:
                    cyl((t * 1.333, 0, 0), 0.266, 0.142, tint, X, n=14)
                with at(rot=axes(F)):
                    turned(
                        O,
                        [
                            (0.461, -0.521),
                            (0.527, -0.389),
                            (0.527, 0.319),
                            (0.742, 0.498),
                            (0.724, 0.685),
                        ],
                        tint,
                        20,
                    )
                    radius = 3.376
                    focus = 2.966

                    def sag(r):
                        return 0.713 + r * r / (4 * focus)

                    arc0 = [
                        (radius * j / 14, sag(radius * j / 14)) for j in range(1, 15)
                    ]
                    turned(
                        O, [(r, h - 0.093) for r, h in arc0] + arc0[::-1], creamery, 42
                    )
                    ring((0, 0, sag(radius) - 0.052), radius, 0.113, tint, Z, n=42, k=7)
                    for j in range(12):
                        with at(rot=(0, 0, T * j / 12)):
                            tube(
                                [
                                    (r, 0, sag(r) - 0.187)
                                    for r in [
                                        0.311,
                                        0.733,
                                        1.417,
                                        2.057,
                                        2.637,
                                        3.06,
                                        3.33,
                                    ]
                                ],
                                0.068,
                                tin,
                                n=7,
                            )
                            for r in (1.417, 2.637, 3.33):
                                stick(
                                    (r, 0, sag(r) - 0.191),
                                    (r, 0, sag(r) - 0.064),
                                    0.051,
                                    tin,
                                    n=6,
                                )
                            if j % 4 == 0:
                                stick(
                                    (radius * 0.809, 0, sag(radius * 0.809)),
                                    (0.072, 0, sag(0) + focus + 0.091),
                                    0.046,
                                    tint,
                                    n=8,
                                )
                    turned(
                        (0, 0, 0.713 + focus),
                        [
                            (0.237, -0.346),
                            (0.224, -0.159),
                            (0.329, 0.019),
                            (0.314, 0.201),
                            (0.199, 0.267),
                        ],
                        lab_orange,
                        16,
                    )
                    ring((0, 0, 0.658 + focus), 0.286, 0.042, brass, Z, n=16, k=6)
                    socket(target, (0, 0, 0.713 + focus))
            oblique(pitch, X, [tilt - 84, tilt - 17])
        motion(az, "y")
        source.model.info.setdefault("instruments", []).append(
            dict(azimuth=az, pitch=pitch, target=target, up=tilt, bearing=yaw)
        )


def relay_station():
    edit(
        "Turned two parabolic dishes, braced the rear ribs and located the receiver of each at its focus. Built independent elevation and pan bearings above the instrument room and a weather-sealed loading bay for calibration equipment."
    )
    w, d = 17.836, 10.506
    z = 0.084
    h = 5.867
    plinth(w, d, z)
    face = [
        entry(-7.143, 1.389, c=lab_orange, number="76", stepstone=False),
        strip_window(-2.606, 6.219, 1.196, 2.232, space, 6),
        sectional(
            4.517,
            5.763,
            4.223,
            lab_blue,
            depth=6.437,
            n=16,
            radius=0.659,
            port="EntryBay",
            band=signal,
        ),
    ]
    side = [strip_window(x, 2.934, 1.513, 2.144, space, 3) for x in (-2.572, 2.572)]
    back = [
        entry(-3.471, 1.542, c=lab_blue, key="Rear", name="RearDoor", stepstone=False),
        strip_window(4.167, 7.741, 1.267, 2.126, space, 8),
    ]
    level(w, d, z, h, insulator, [face, side, back, side], lab_blue, lab_blue)
    for j, l in four_sides(w, d):
        for x in row(2, l - 0.553):
            box((x, 0, h * 0.5), (0.392, 0.481, h), lab_blue, 0.032)
        box((0, 0, 5.541), (l + 0.312, 0.425, 0.272), lab_blue, 0.012)
        if j in [1, 3]:
            with at((0, -0.121, 4.581)):
                box(O, (8.976, 0.148, 0.898), lab_blue, 0.026)
                enamel(
                    (0, -0.111, 0),
                    "UPLINK",
                    0.643,
                    quartz,
                    width=4.791,
                    name="Name" + str(j),
                    depth=0.102,
                )
    flat_coping(w, d, z + h, lab_blue, 0.416, "88a3aa")
    with at((0, 0, z + h + 0.175)):
        receiver((-4.376, -0.878, 0), 1.097, 38, 18, "East", lab_blue)
        receiver((4.346, 0.891, 0), 0.884, 58, -17, "West", copper_c)
        with at((-7.711, 3.547, 0)):
            roof_air(O, 0.806)
        for j in range(2):
            t = -1 if j else 1
            tube(
                [
                    (t * 4.363, t * 0.887, 0.344),
                    (t * 2.713, t * 0.887, 0.193),
                    (t * 2.431, 2.997, 0.127),
                    (0, 3.623, 0.121),
                    (0, 3.877, -0.208),
                ],
                0.077,
                gun,
                n=8,
            )
    with at((-7.131, -d * 0.5, 0)):
        box((0, -0.536, 2.897), (2.633, 1.431, 0.176), lab_blue, 0.023)
        for t in sides:
            beam((0.959 * t, 0, 3.676), (0.959 * t, -1.101, 2.97), 0.063, steel, 0.009)
    with at((-2.611, -d * 0.5 - 0.144, 4.596)):
        enamel(O, "STATION", 0.537, lab_blue, width=4.319, depth=0.147)
        for k in range(3):
            arc(
                (-2.754, -0.026, -0.244),
                0.262 + 0.133 * k,
                0.034,
                lab_orange,
                0.039,
                P * 0.51,
                F,
                n=13,
                k=5,
            )


def operations():
    edit(
        "Staggered the control room, lift core and narrow vehicle hangar. Tilted the control glazing outward under a slab visor and ran the antenna cables back to the equipment room. Built a revolving search array, a covered rear entrance and a rooftop work deck."
    )
    w, d, z = 13.921, 10.123, 0.09
    h = 5.514
    side = [strip_window(0.473, 7.017, 2.596, 1.823, space, 7)]
    front = [
        entry(-1.978, 1.389, c=lab_orange, number="17", stepstone=False),
        strip_window(-4.696, 3.211, 1.231, 1.668, lab_blue, 3),
        sectional(
            3.117, 5.696, 4.024, lab_blue, depth=6.027, band=signal, port="Garage"
        ),
    ]
    plinth(w, d, z)
    level(
        w,
        d,
        z,
        h,
        insulator,
        [front, side, [strip_window(-2.45, 6.86, 1.279, 2.168, space, 6)], side],
        lab_blue,
    )
    top = h + z
    for i, l in four_sides(w, d):
        box((0, -0.101, 4.876), (l + 0.43, 0.309, 0.137), lab_orange, 0.011)
        if i != 3:
            for x in row(2, l - 0.684):
                box((x, -0.121, 2.41), (0.187, 0.289, 4.788), lab_blue, 0.017)
    with at((-3.644, -d * 0.5, 0)):
        box((0, -0.671, 3.223), (6.311, 1.986, 0.344), lab_blue, 0.043)
        box((0, -0.204, 3.971), (5.779, 0.362, 0.962), lab_blue, 0.039)
        enamel((0, -0.396, 3.973), "CONTROL", 0.602, creamery, width=4.763)
        for t in sides:
            box((t * 2.641, -1.267, 1.573), (0.191, 0.188, 3.121), lab_orange, 0.017)
    slab(w + 0.773, d + 0.701, top, 0.352, space)
    a, b = 12.713, 8.821
    with at((1.002, -0.979, top)):
        streamline((0, 0, -0.072), a + 0.707, b + 0.681, 0.719, 0.962, lab_blue)
        streamline((0, 0, 0.829), a + 0.411, b + 0.381, 0.617, 0.391, creamery)
        for j, l in four_sides(a, b):
            with at((0, -0.223, 2.369), rot=(0.174, 0, 0)):
                frame_lite(
                    l + 0.674,
                    2.512,
                    space,
                    round(l / 1.337),
                    1,
                    0.227,
                    glass_col="G446a7e",
                )
            for s in sides:
                beam(
                    (s * (l * 0.5 + 0.086), -0.051, 1.113),
                    (s * (l * 0.5 + 0.464), -0.464, 3.667),
                    0.251,
                    creamery,
                    0.019,
                )
        streamline((0, 0, 3.437), a + 2.187, b + 2.187, 0.813, 0.536, creamery)
        streamline((0, 0, 3.571), a + 2.287, b + 2.287, 0.831, 0.153, lab_orange)
        socket("Console", (0, -2.89, 1.448))
        with at((2.019, 0.587, 3.936)):
            cyl((0, 0, 0.599), 0.629, 1.19, lab_blue, n=15)
            cyl((0, 0, 1.181), 0.393, 0.331, tin, n=16)
            with part("Radar", (0, 0, 1.36)):
                cyl((0, 0, 1.631), 0.248, 0.52, gun, n=12)
                box((0, 0, 2.316), (6.107, 0.479, 1.079), lab_blue, 0.126)
                for x in row(19, 0.298):
                    box((x, -0.254, 2.317), (0.252, 0.112, 0.719), insulator, 0.057)
                for s in sides:
                    beam(
                        (0, 0.063, 1.516),
                        (s * 2.623, 0.063, 2.131),
                        0.139,
                        lab_orange,
                        0.009,
                    )
                cyl((0, 0, 3.017), 0.114, 0.388, tin, n=10)
                ell((0, 0, 3.26), 0.171, "Eff4827", n=12)
            motion("Radar", "y")
        for t in sides:
            roof_air((-3.911, t * 1.652, 3.958), 1.034, tin)
    with at((-6.721, 4.379, 0)):
        w, d = 3.878, 4.627
        height = 11.557
        plinth(w, d, z)
        tower = [strip_window(0, 2.772, a0, 1.87, lab_blue, 3) for a0 in (2.822, 6.316)]
        level(
            w,
            d,
            z,
            height,
            lab_blue,
            [
                [hatch(0, 1.76, 9.706, 1.306, fg=creamery)],
                [],
                [entry(-0.324, c=lab_orange, stepstone=False, name="Rear", key="Rear")],
                tower,
            ],
            creamery,
        )
        flat_coping(w, d, height, creamery, 0.256, space, "ControlDeck")
        with at((0, 0, height + 0.176)):
            for t, l in four_sides(w, d):
                with at((0, 0, 0.19)):
                    garden_rail(l, 0.806, lab_blue, "tube")
            for j, x in enumerate(row(3, 1.022)):
                u = [3.631, 5.614, 4.811][j]
                cyl((x, 0, u * 0.5), 0.091, u, tin, n=10, r2=0.039)
                for m in range(3):
                    cyl((x, 0, 1.234 + m * 0.881), 0.124, 0.422, coast_red, n=9)
                ell((x, 0, u), 0.109, "Eff4b2a", n=10)
                tube(
                    [
                        (x, 0, 0.544),
                        (x, -0.362, 0.086),
                        (x, -1.314, 0.068),
                        (0.832, -1.641, 0.077),
                        (0.832, -1.696, -0.104),
                    ],
                    0.039,
                    gun,
                    n=7,
                )
        with at((0.221, d * 0.5, 2.87), rot=(0, 0, P)):
            ridge_porch(O, 2.978, 1.193, 0.152, lab_blue, lab_orange, 0.513, False)


def radome(p, r=2.616):
    # Rings on a staggered pentagonal grid form a faceted fabric shell.
    with at(p, scale=r):
        grid = []
        for k in range(7):
            phi = -0.542 + k * 0.321
            grid.append(
                [
                    (
                        cos(phi) * cos(j * T / 15 + 0.5 * (k % 2) * T / 15),
                        cos(phi) * sin(j * T / 15 + 0.5 * (k % 2) * T / 15),
                        sin(phi),
                    )
                    for j in range(15)
                ]
            )

        def cell(x, y, z):
            center = (V(x) + V(y) + V(z)) / 3
            inner = [p * 0.984 + center * 0.016 for p in map(V, (x, y, z))]
            skin(
                [[V(v) * 0.973 for v in (x, y, z)], inner],
                stain("f3f0dd", 0.092),
                flat=True,
            )

        for k, (first, last) in enumerate(zip(grid, grid[1:])):
            for j in range(15):
                a, b = first[j - 1], first[j]
                c, d = last[j - 1], last[j]
                if k % 2:
                    cell(a, b, d)
                    cell(a, d, c)
                else:
                    cell(a, b, c)
                    cell(b, d, c)
        for j in range(15):
            cell(grid[-1][j - 1], grid[-1][j], (0, 0, 1))
        ell(O, 0.953, insulator, n=30, m=14)
        cyl((0, 0, -0.729), 0.921, 0.627, lab_blue, n=20)
        for h in (-0.551, -0.929):
            cyl((0, 0, h), 0.954, 0.057, insulator, n=20)


def weather_station():
    edit(
        "Set the jointed radome behind a louvred instrument roof. Let the windsock and the three hollow cups spin separately. Added a shielded thermometer box, a rain gauge, a pitched translucent canopy and a rear service ladder."
    )
    w, d, z, h = 11.081, 8.037, 0.166, 4.236
    sky = "448da6"
    plinth(w, d, z)
    face = [
        entry(-2.76, 1.424, c=lab_orange, number="58"),
        strip_window(1.831, 5.872, 1.066, 2.109, creamery, 5),
    ]
    side = [strip_window(t * 1.941, 2.713, 1.032, 2.114, creamery, 2) for t in sides]
    back = [
        entry(-2.872, c=creamery, key="Rear", name="Rear"),
        hatch(-0.366, 1.568, 1.214, 1.606, fg=creamery),
    ]
    level(w, d, z, h, sky, [face, side, back, side], creamery, lab_blue)
    top = z + h
    flat_coping(w, d, top, insulator, 0.329, "79878e")
    with at((-2.781, -d * 0.5, 0)):
        with at((0, 0.118, 3.319), (0.201, 0, 0), scale=(1, -1, 1)):
            box((0, 0.923, 0), (3.677, 1.884, 0.091), "G669fa1", 0.014)
            for x in row(5, 0.904):
                box((x, 0.921, 0), (0.131, 1.923, 0.133), creamery, 0.011)
            box((0, 1.862, 0), (3.833, 0.139, 0.162), creamery, 0.012)
        for s in sides:
            box((s * 1.539, -1.589, 1.471), (0.137, 0.147, 2.977), creamery, 0.014)
    with at((2.58, 0.926, top + 0.175)):
        radome((0, 0, 2.798), 2.704)
    with at((-3.976, -2.531, top + 0.175)):
        cyl((0, 0, 2.478), 0.136, 4.998, tin, n=11, r2=0.061)
        for t, u in circle(3):
            stick((0, 0, 2.466), (1.333 * t, 1.333 * u, 0.003), 0.044, gun, n=8)
        for v in (0.876, 2.223, 3.771):
            cyl((0, 0, v), 0.141, 0.296, lab_orange, n=10)
        with at((0, 0, 5.078)), part("Anemometer"):
            cyl(O, 0.157, 0.191, gun, n=14)
            for i in range(3):
                with at(rot=(0, 0, T * i / 3)):
                    stick(O, (1.079, 0, 0), 0.053, tin, n=8)
                    turned(
                        (1.132, 0, 0),
                        [
                            (0.06, -0.299),
                            (0.178, -0.244),
                            (0.287, -0.119),
                            (0.314, 0.066),
                            (0.276, 0.069),
                            (0.23, -0.104),
                            (0.101, -0.203),
                        ],
                        lab_orange,
                        16,
                        rot=axes(F),
                    )
        motion("Anemometer", "y")
    with at((-3.421, 1.761, top + 0.175)):
        cyl((0, 0, 1.563), 0.071, 3.146, gun, n=12)
        with at((0, 0, 3.153)), part("Windsock"):
            stick(O, (0, 0, 0.226), 0.108, tin, n=10)
            with at((0.087, 0, 0.598), rot=(0, 0.227, 0)):
                ring(O, 0.407, 0.042, tin, X, n=17, k=5)
                for i in range(6):
                    turned(
                        O,
                        [
                            (0.426 - i * 0.031, i * 0.441),
                            (0.395 - i * 0.031, (i + 1) * 0.441),
                        ],
                        "Fe5522d" if i % 2 == 0 else "Ff7f0ca",
                        16,
                        rot=axes(X),
                        cap=False,
                    )
        motion("Windsock", "y")
    with at((-2.194, 1.46, top + 0.174)):
        roof_air(O, 0.704, tin)
    with at((3.241, -d * 0.5 - 1.106, 0)):
        for s in sides:
            for t in sides:
                box((s * 0.726, t * 0.434, 0.668), (0.097, 0.099, 1.341), tin, 0.008)
        box((0, 0, 1.793), (1.559, 1.065, 1.149), lab_blue, 0.014)
        for j in range(8):
            b = 1.297 + 0.137 * j
            for t in sides:
                box(
                    (0, t * 0.572, b),
                    (1.672, 0.109, 0.081),
                    quartz,
                    0,
                    (-t * 0.476, 0, 0),
                )
                box(
                    (t * 0.827, 0, b),
                    (0.111, 1.122, 0.081),
                    quartz,
                    0,
                    (0, t * 0.476, 0),
                )
        for b in (1.176, 2.33, 2.436):
            box((0, 0, b), (1.927, 1.334, 0.106), creamery, 0.019)
        socket("Read", (0, -0.668, 1.679))
    with at((1.539, -d * 0.5 - 1.191, 0)):
        cyl((0, 0, 0.603), 0.111, 1.213, tin, n=12)
        turned(
            (0, 0, 1.128),
            [
                (0.191, 0),
                (0.192, 0.446),
                (0.404, 0.668),
                (0.374, 0.733),
                (0.338, 0.688),
                (0.102, 0.483),
            ],
            tin,
            16,
        )
    with at((-4.417, d * 0.5 + 0.473, 0)):
        climbing_ladder(O, top + 1.074, c=steel, cage=False)
        for s in sides:
            for b in (0.476, 3.566, top + 0.233):
                box((s * 0.291, -0.244, b), (0.083, 0.553, 0.079), tin, 0.006)


def test_chamber():
    from plant import flange

    edit(
        "Bored a real test hall through the pressure shell, lined the interior with flanged ribs and fitted an insulated circular hatch on two outer knuckles. The handwheel turns with the door. Recessed the gasket above a delayed hydraulic entry platform. Two receiver tanks flank the shell."
    )
    z = 3.891
    depth = 12.724
    floor = 1.517
    blue = "396b8b"
    with at((0, 0, z)):
        turned(
            O,
            [
                (3.226, -depth * 0.5),
                (3.58, -depth * 0.5),
                (3.633, -6.119),
                (3.612, 6.117),
                (3.571, depth * 0.5),
                (3.231, depth * 0.5),
            ],
            steel,
            48,
            rot=axes(Y),
            closed=True,
        )
        for y in row(7, 2.027):
            ring((0, y, 0), 3.643, 0.117, blue, Y, n=48, k=6)
            ring((0, y, 0), 3.213, 0.063, space, Y, n=48, k=6)
            if abs(y) < 5:
                for t in sides:
                    box(
                        (t * 1.643, y, 0.0 + 2.737),
                        (0.176, 1.704, 0.134),
                        "Ld7f8ff",
                        0.028,
                        (0, t * 0.609, 0),
                    )
        disk((0, 6.388, 0), 3.53, 0.371, blue, n=48)
        disk((0, 6.618, 0), 2.974, 0.158, steel, n=48, b=0.053)
        for s in sides:
            with at((s * 2.27, 6.72, 0)):
                for k in row(8, 0.309):
                    box((0, 0, k), (0.896, 0.113, 0.193), space, 0.019)
        with at((0, -depth * 0.5, 0)):
            turned(
                O,
                [
                    (3.146, -0.138),
                    (3.826, -0.136),
                    (3.863, -0.044),
                    (3.86, 0.264),
                    (3.791, 0.312),
                    (3.141, 0.312),
                ],
                blue,
                48,
                rot=axes(F),
                closed=True,
            )
            ring((0, -0.274, 0), 3.226, 0.069, gun, Y, n=48, k=7)
            for v, w in circle(36):
                if v < -0.822:
                    continue
                bolt((v * 3.636, -0.331, w * 3.636), 0.09, F, chrome)
            x = -3.917
            for t in sides:
                box(
                    (-3.567, -0.167, 1.509 * t - 0.493),
                    (0.971, 0.393, 0.284),
                    blue,
                    0.053,
                )
                box((x, -0.748, 1.509 * t - 0.498), (0.312, 1.342, 0.257), blue, 0.026)
                cyl((x, -1.297, 1.509 * t - 0.491), 0.251, 0.337, tin, n=14)
            with part("Airlock", (x, -1.297, 0)):
                for t in sides:
                    cyl((x, -1.297, 1.509 * t), 0.224, 0.527, brass, n=16)
                    box((-2.684, -1.347, 1.509 * t), (2.522, 0.282, 0.337), blue, 0.041)
                disk((0, -0.779, 0), 3.451, 0.714, insulator, n=48, b=0.093)
                disk((0, -0.417, 0), 2.938, 0.057, tin, n=46, b=0.011)
                ring((0, -0.418, 0), 3.094, 0.048, gun, Y, n=48, k=6)
                for u in range(8):
                    with at(rot=(0, 0.25 * P * u, 0)):
                        box((0, -0.369, 1.894), (0.154, 0.057, 1.996), steel, 0.011)
                disk((0, -0.358, 0), 0.986, 0.076, steel, n=28)
                for v, w in circle(10):
                    bolt((v * 0.787, -0.322, w * 0.787), 0.058, Y, gun)
                for t in sides:
                    disk((t * 1.316, -0.356, 1.415), 0.541, 0.092, gun, n=23)
                    disk((t * 1.316, -0.304, 1.415), 0.43, 0.052, gloss("215676"), n=22)
                    ring((t * 1.316, -0.281, 1.415), 0.428, 0.049, brass, Y, n=21, k=6)
                for v, w in circle(20):
                    with at((v * 3.308, -0.978, w * 3.308), rot=(0, -atan2(w, v), 0)):
                        box((0, 0, 0), (0.323, 0.411, 0.223), gun, 0.03)
                ring((0, -1.093, 0), 3.251, 0.139, blue, Y, n=48, k=8)
                disk((0, -1.152, 0), 2.816, 0.171, blue, n=40, b=0.042)
                disk((0, -1.236, 0), 2.564, 0.071, lab_blue, n=40)
                with at((0, -1.291, 0)):
                    for t in sides:
                        with at((t * 1.316, 0, 1.415)):
                            flange(O, 0.641, tin, F, 8, 0.68)
                            disk((0, -0.053, 0), 0.452, 0.107, wallglass, n=18)
                            disk((0, -0.014, 0), 0.462, 0.054, gun, n=18)
                    cyl(O, 0.221, 0.827, chrome, Y, n=15)
                    with part("Latch", (0, -0.866, 0)):
                        disk((0, -0.612, 0), 0.148, 0.377, brass, n=15)
                        handwheel((0, -0.866, 0), 1.044, lab_orange, F, 6, True)
                        socket("Grip", (1.036, -0.899, 0))
                    motion("Latch", "z", [0, 180])
                    for s in sides:
                        box(
                            (s * 1.429, 0, -1.302),
                            (0.949, 0.096, 0.217),
                            creamery,
                            0.018,
                        )
            motion("Airlock", "y", [-99, 0])
    box((0, 0, floor * 0.5), (4.889, depth + 0.439, floor), blue, 0.046)
    box((0, -0.073, floor - 0.068), (4.612, depth + 0.502, 0.136), smoke, 0.012)
    for t in sides:
        box((t * 2.037, 0, floor - 0.02), (0.117, depth + 0.389, 0.043), signal, 0)
        for y in (-4.817, 0, 4.813):
            box((2.426 * t, y, 0.511), (2.269, 0.906, 1.022), blue, 0.041)
            beam(
                (3.219 * t, y, 0.236), (2.608 * t, y, 2.276), (0.539, 0.484), tin, 0.025
            )
    with at((0, -depth * 0.5 - 0.337, floor)):
        socket("Entry", O)
        route_mark(
            "Entry",
            3.659,
            4.667,
            "vehicle",
            (0, 0, 0.038),
            "Airlock",
            -99,
            length=2.712,
        )
        drive_specs("Entry", 6.516)
    # A vehicle can be raised only after the circular plate clears its lane.
    # Lift pistons run in pits. Their parts below the road are intentional.
    stage = -depth * 0.5 - 0.363 - 4.054
    with at((0, stage, 0)):
        with part("Platform", (0, 0, 0.213)):
            box((0, 0, 0.119), (3.943, 8.108, 0.184), blue, 0.018)
            box((0, 0, 0.193), (3.827, 8.064, 0.04), smoke, 0.009)
            for t in sides:
                box((t * 1.726, 0, 0.194), (0.111, 8.029, 0.038), signal, 0.004)
                for j in range(24):
                    box(
                        (t * 1.971, -3.859 + j * 0.331, 0.126),
                        (0.028, 0.165, 0.162),
                        signal if j % 2 else coal,
                        0.004,
                    )
                for s in sides:
                    cyl((t * 1.429, s * 3.126, -0.761), 0.178, 1.663, chrome, n=16)
                    cyl((t * 1.429, s * 3.126, -0.045), 0.323, 0.203, tin, n=14)
            socket("Raise", (0, 0, 0.213))
        for t in sides:
            for s in sides:
                with at((t * 1.429, s * 3.126, 0)):
                    turned(
                        O,
                        [
                            (0.194, -2.141),
                            (0.309, -2.141),
                            (0.308, -0.189),
                            (0.386, -0.179),
                            (0.397, -0.159),
                            (0.209, -0.157),
                        ],
                        tin,
                        16,
                        closed=True,
                    )
        box((0, -4.211, 0.087), (3.784, 0.299, 0.174), basalt, 0.011)
        box((0, -4.527, 0.046), (3.784, 0.336, 0.092), basalt, 0.011)
        motion("Platform", "y", [0, floor - 0.213], "slide")
        note(
            deploy=[
                dict(
                    driver="Airlock",
                    part="Platform",
                    start=-83,
                    stop=-99,
                    travel=floor - 0.213,
                )
            ]
        )

    for t in sides:
        with at((t * 5.047, 0.376, 0)):
            cyl((0, 0, 0.236), 1.361, 0.472, blue, n=22)
            turned(
                O,
                [
                    (0.649, 0.329),
                    (0.997, 0.499),
                    (1.161, 0.932),
                    (1.183, 5.919),
                    (1.147, 6.309),
                    (0.811, 6.616),
                    (0.394, 6.684),
                ],
                insulator,
                23,
            )
            for b in (0.776, 5.714, 6.244):
                cyl((0, 0, b), 1.216, 0.246, lab_orange, n=24)
            for s in sides:
                tube(
                    [
                        (0, 0.339 * s, 6.461),
                        (0, 0.337 * s, 7.951),
                        (-0.487 * t, 0.337 * s, 8.388),
                        (-3.846 * t, 0.337 * s, 8.388),
                        (-4.048 * t, 0.337 * s, 8.136),
                        (-4.048 * t, 0.337 * s, 7.076),
                    ],
                    0.138,
                    tin,
                    n=10,
                )
                flange((0, 0.337 * s, 6.896), 0.278, gun, Z, 6)
                flange((-4.048 * t, 0.337 * s, 7.624), 0.268, gun, Z, 6)
            for b in (1.386, 4.349):
                box((-1.348 * t, 0, b), (0.753, 0.481, 0.424), lab_blue, 0.071)
            box((0, -1.183, 2.461), (1.024, 0.322, 1.379), blue, 0.029)
            disk((0, -1.41, 2.729), 0.383, 0.241, creamery, n=21)
            stick((0, -1.541, 2.729), (0.182, -1.541, 2.963), 0.026, signal, n=7)


def specimen_store():
    edit(
        "Set two insulated storage drums over a receiving bay with a working overhead door. Walkways join the drums at transfer height. Glazed panels reveal the specimen racks and a shuttle traverses the enclosed bridge between them."
    )
    w, d, h, z = 15.849, 8.583, 5.391, 0.076
    white_c = "dce7d3"
    sea = "2e8e92"
    plinth(w, d, z)
    face = [
        strip_window(-4.443, 4.609, 1.237, 1.971, space, 4),
        entry(-0.658, 1.46, c=sea, stepstone=False),
        sectional(
            4.057, 5.513, 4.012, sea, n=15, radius=0.548, depth=5.596, port="Receipt"
        ),
    ]
    side = [hatch(x, 2.311, 1.307, 2.026, fg=sea, cols=3) for x in row(3, 2.619)]
    back = [
        entry(4.718, 1.37, c=sea, stepstone=False, name="Exit", key="Rear"),
        strip_window(-1.871, 7.156, 1.566, 1.742, space, 6),
    ]
    level(w, d, z, h, white_c, [face, side, back, side], sea, "65959c")
    with at((-4.388, -d * 0.5 - 0.14, 0.01)):
        box((0, 0, 4.128), (6.227, 0.243, 1.057), sea, 0.044)
        enamel((0, -0.153, 4.113), "ARCHIVE", 0.669, creamery, width=4.661, depth=0.109)
        for x in row(4, 1.155):
            with at((x, 0.693, 0.079)):
                box((0, 0, 0.584), (0.801, 0.713, 1.177), gun, 0.012)
                for j in range(2):
                    box((0, 0, 1.241 + j * 0.849), (1.123, 0.881, 0.086), steel, 0.011)
                    for t in sides:
                        cyl(
                            (t * 0.265, 0, 1.662 + j * 0.849),
                            0.199,
                            0.673,
                            "G5cc7be",
                            n=11,
                        )
                        cyl(
                            (t * 0.265, 0, 2.007 + j * 0.849),
                            0.221,
                            0.116,
                            lab_orange,
                            n=11,
                        )
                        ell(
                            (t * 0.265, 0, 1.667 + j * 0.849),
                            (0.108, 0.116, 0.282),
                            rng().choice(["ed9853", "71b447", "d1683a"]),
                            n=8,
                            m=5,
                        )
    top = h + z
    flat_coping(w, d, top, sea, 0.339, steel)
    with at((0, 0, top + 0.173)):
        for s in sides:
            with at((4.642 * s, 0, 0)):
                turned(
                    O,
                    [
                        (2.852, 0),
                        (2.913, 0.354),
                        (2.913, 0.753),
                        (2.782, 0.883),
                        (2.781, 4.943),
                        (2.916, 5.266),
                        (2.844, 5.646),
                        (2.032, 6.033),
                        (0.55, 6.128),
                    ],
                    white_c,
                    32,
                )
                for h0 in [0.367, 0.966, 4.862, 5.447]:
                    ring((0, 0, h0), 2.883, 0.154, sea, Z, n=32, k=7)
                cyl((0, 0, 6.138), 1.329, 0.32, tin, n=24)
                cyl((0, 0, 6.256), 1.043, 0.344, sea, n=24)
                for j in range(16):
                    with at(rot=(0, 0, T * j / 16)):
                        if j == (4 if s < 0 else 12):
                            continue
                        box(
                            (0, -2.744, 2.945), (0.834, 0.129, 3.556), lab_window, 0.058
                        )
                        box((0.478, -2.744, 2.963), (0.099, 0.159, 3.882), sea, 0.011)
                        for v in (1.754, 3.411):
                            box((0, -2.831, v), (0.868, 0.042, 0.083), steel, 0.011)
                for t in (-1, 1):
                    tube(
                        [
                            (0, t * 2.941, 0.393),
                            (0, 3.117 * t, 1.333),
                            (0, t * 3.102, 4.987),
                            (0, 2.895 * t, 5.236),
                        ],
                        0.067,
                        tin,
                        n=7,
                    )
                with at((0.131, -2.913, 3.328)):
                    disk(O, 0.546, 0.363, sea, n=19)
                    enamel(
                        (0, -0.182, 0),
                        "A" if s < 0 else "B",
                        0.689,
                        creamery,
                        width=0.487,
                        name="Tag" + str(s),
                    )
        for v in (1.709, 3.928):
            box((0, 0, v), (4.814, 2.364, 0.315), sea, 0.043)
            box((0, 0, v + 0.002), (4.688, 2.465, 0.164), creamery, 0.022)
        for t in sides:
            box((0, 1.056 * t, 2.813), (4.312, 0.052, 2.006), "T9fd7cf", 0.014)
            for x in row(5, 1.037):
                box((x, 1.072 * t, 2.814), (0.095, 0.092, 2.134), sea, 0.009)
            box((0, t * 0.444, 1.943), (4.641, 0.126, 0.147), gun, 0.011)
        with part("Shuttle", (-1.059, 0, 2.079)), at((-1.059, 0, 2.079)):
            box(O, (1.082, 1.329, 0.112), tin, 0.013)
            turned(
                O,
                [
                    (0.404, 0.016),
                    (0.501, 0.121),
                    (0.501, 0.294),
                    (0.457, 0.343),
                    (0.457, 1.238),
                    (0.492, 1.27),
                    (0.491, 1.428),
                    (0.382, 1.511),
                ],
                signal,
                16,
            )
            for b in [0.369, 1.096]:
                cyl((0, 0, b), 0.474, 0.173, creamery, n=16)
            socket("Specimen", (0, 0, 0.753))
        motion("Shuttle", "x", [0, 2.118], "slide")
    for t in sides:
        downspout(7.358 * t, d * 0.5 + 0.211, top, 0, -0.264)
