"""Ten apartment buildings. Use the actual balcony opening as a height
datum. Party walls omit windows. The slabs terminate behind the fascia."""

from freight import *

pine = "2f7261"
oyster = "f8e3bd"
roof_slate = "455061"


def slide_glass(x, w, h, c=creamery, driver=None, key=None):
    # Double-track sliding casement. Only the near half slides.
    def draw():
        for q in sides:
            box((q * w * 0.5, 0, h * 0.5), (0.104, 0.324, h + 0.071), c, 0.008)
            box((0, 0, h * 0.5 + q * h * 0.5), (w + 0.133, 0.329, 0.056), c, 0.005)
        for t in (0, 1):
            box((0, -0.063, 0.032 if not t else h - 0.032), (w, 0.303, 0.017), tin, 0)
        u = w * 0.5 - 0.157
        with at((w * 0.25 - 0.034, 0.078, h * 0.5)):
            frame_lite(w * 0.5 - 0.109, h - 0.13, c, 1, 2, 0.121, glass_col="G94bbbc")
        with at((-w * 0.25 + 0.036, -0.149, h * 0.5)):
            with part(driver) if driver else at():
                frame_lite(
                    w * 0.5 - 0.109, h - 0.13, c, 1, 2, 0.119, glass_col="G729ea4"
                )
                box(
                    (-w * 0.25 + 0.118, -0.087, -0.162),
                    (0.046, 0.112, 0.354),
                    brass,
                    0.009,
                )
        if driver:
            oblique(driver, X, [0, u], "slide")
            socket(key, (-w * 0.27, -0.261, 0.051))
            route_mark(
                key,
                w * 0.5 - 0.334,
                h - 0.214,
                "balcony",
                (-w * 0.26, 0, 0.105),
                driver,
                u,
                length=1.121,
            )

    return opening(x, w, 0.001, h, draw)


def bays(xs, c=creamery, w=1.389, b=0.874, h=1.633, row_index=0, k=2, shades=True):
    """Sashes without an extra plane of glass behind the wall."""
    result = []
    for j, x in enumerate(xs):
        shade = (j * 3 + source.model.seed + row_index) % 7
        glass_col = [
            "G95aeac",
            "G91aaad",
            "G708d95",
            "G90b8bf",
            "G80999c",
            "G628b9d",
            "G7499a1",
        ][shade]

        def draw(shade=shade, gl=glass_col, x=x):
            with at((0, 0, h * 0.5)):
                if k > 0:
                    frame_lite(w, h, c, k, 2, 0.146, glass_col=gl)
                else:
                    box(O, (w, 0.027, h), gl, 0)
                    for t in sides:
                        box((t * (w * 0.5 - 0.024), 0, 0), (0.087, 0.132, h), c, 0.004)
                        box(
                            (0, 0, t * (h * 0.5 - 0.035)),
                            (w + 0.066, 0.146, 0.122),
                            c,
                            0.005,
                        )
                if shades and shade in (1, 4, 5):
                    drop = h * {1: 0.221, 4: 0.562, 5: 0.353}[shade]
                    box(
                        (0, 0.076, (h - drop) * 0.5),
                        (w - 0.047, 0.026, drop),
                        "Fede9ce",
                        0,
                    )
                    box(
                        (0, 0.036, h * 0.5 - drop),
                        (w - 0.088, 0.038, 0.034),
                        sillstone,
                        0,
                    )
                box(
                    (0, -0.067, -h * 0.5),
                    (w + 0.246, 0.317, 0.092),
                    tone(c, 0.975),
                    0.009,
                )

        result.append(opening(x, w, b, h, draw))
    return result


def balcony_deck(p, width, depth, c, style="tube", deck=quartz, n=0):
    with at(p):
        box((0, -depth * 0.5, -0.086), (width, depth, 0.181), deck, 0.022)
        for t in sides:
            with at((t * (width * 0.5 - 0.047), -depth * 0.5, 0), rot=(0, 0, P * 0.5)):
                garden_rail(
                    depth - 0.091, 0.964, c, "tube" if style == "bar" else style
                )
            beam(
                (t * (width * 0.5 - 0.197), -0.082, -0.466),
                (t * (width * 0.5 - 0.197), -depth * 0.716, -0.107),
                0.103,
                tone(deck, 0.781),
                0.006,
            )
        with at((0, -depth + 0.043, 0)):
            garden_rail(width - 0.062, 0.964, c, style)
        if n == 1:
            little_flowers(
                (width * 0.176, -depth - 0.106, 0.716),
                min(1.699, width * 0.568),
                vermilion,
            )
        if n == 2:
            for j, t in enumerate([0.306, 0.182]):
                garden_pot(
                    (width * 0.5 - 0.441) - 0.598 * j,
                    -depth * 0.569,
                    0.006,
                    juniper if j == 0 else terracotta,
                    t,
                )


def letter_slots(p, n=3, c=tin):
    with at(p):
        box(O, (0.991, 0.138, n * 0.211 + 0.114), gun, 0.014)
        for x in [-0.226, 0.226]:
            for z in row(n, 0.21):
                box((x, -0.079, z), (0.433, 0.076, 0.194), c, 0.013)
                box((x, -0.126, z + 0.046), (0.347, 0.034, 0.034), coal, 0)
                box((x - 0.042, -0.118, z - 0.033), (0.203, 0.011, 0.066), quartz, 0)
                disk((x + 0.132, -0.117, z - 0.031), 0.024, 0.033, brass, n=7, b=0.002)


def canary():
    edit(
        "Split Canary Court into cream pilasters and ochre bays. Gave the lobby a striped canvas valance, post boxes and a projecting fanlight. Carved out staggered balconies and made the first landing slider usable."
    )
    w, d, n = 10.736, 8.557, 4
    canary_c = "e8ab32"
    plinth(w, d)
    for j in range(n):
        z = floor0 + step * j
        if j == 0:
            face = [
                entry(-1.151, 1.413, c=juniper, number="8"),
                hatch(1.311, 1.37, 0.697, 1.641, "drape"),
            ]
            face += bays([-3.913, 3.883], w=1.801, h=1.741)
        else:
            xs = [-3.981, -1.343, 1.343, 3.981]
            active = [0, 3] if j != 2 else [1, 2]
            face = bays([x for q, x in enumerate(xs) if q not in active], row_index=j)
            for k in active:
                x = xs[k]
                driver = "Slider" if (j, k) == (1, 0) else None
                face.append(slide_glass(x, 1.957, 2.353, creamery, driver, "Landing"))
                balcony_deck(
                    (x, -d * 0.5, z),
                    2.448,
                    1.152,
                    juniper,
                    "bar",
                    creamery,
                    1 if (k + j) % 3 == 0 else 0,
                )
        side = bays([-2.714, 0, 2.714], w=1.494, row_index=j)
        back = bays([-3.971, -1.29, 1.29, 3.971], w=1.558, row_index=j + 2)
        level(
            w,
            d,
            z,
            step,
            canary_c,
            [face, side, back, side],
            creamery,
            "a58155" if not j else None,
        )
        slab(w, d, z + step, 0.122, creamery)
    top = floor0 + step * n
    for i, l in four_sides(w, d):
        if i in (0, 2):
            for x in [-2.662, 2.662]:
                box((x, -0.123, top * 0.5), (0.183, 0.212, top), oyster, 0.014)
        if i % 2:
            downspout(l * 0.5 - 0.282, -0.264, top, dy=-0.241)
        box((0, -0.134, top - 0.212), (l + 0.414, 0.276, 0.161), creamery, 0.014)
    flat_coping(w, d, top, creamery, 0.327)
    with at((0, -d * 0.5, 0)):
        pullout((-0.417, -0.073, 3.239), 4.132, 1.524, "d6592c", oyster, 11, 0.282)
        letter_slots((0.142, -0.159, 1.508), 4, juniper)
        garden_pot(-2.568, -0.693, 0, terracotta, 0.427)
        round_window(-1.148, 2.877, 0.125, creamery)
    with at((2.413, 1.636, top + 0.173)):
        box((0, 0, 1.112), (2.978, 3.101, 2.24), canary_c, 0.019)
        for t in sides:
            box((t * 1.054, -1.579, 1.121), (0.222, 0.18, 2.242), creamery, 0.021)
        box((0, -1.569, 1.057), (1.121, 0.113, 2.127), juniper, 0.018)
        flat_coping(3.12, 3.226, 2.283, creamery, 0.253, name="StairRoof")
    roof_air((-2.209, 1.778, top + 0.174), 1.041)


def garden_flats():
    edit(
        "Wrapped two projecting green verandas around a salmon-coloured garden block. Added slatted sun screens, pots, flowering sills and a rooftop pergola with a bench and planter boxes. The veranda door slides behind its fixed pane."
    )
    w, d = 9.647, 8.773
    c = "e9a27c"
    plinth(w, d)
    for j in range(3):
        z = floor0 + j * step
        face = (
            [
                entry(0.799, 1.438, c=juniper, number="41"),
                *bays([-2.084, 3.243], w=1.711, h=1.718),
            ]
            if not j
            else [
                slide_glass(
                    -1.533,
                    2.841,
                    2.467,
                    juniper,
                    "Veranda" if j == 1 else None,
                    "Gallery",
                ),
                hatch(1.363, 1.411, 0.716, 1.628, fg=juniper),
                hatch(3.363, 1.416, 0.749, 1.566, fg=juniper),
            ]
        )
        side = bays([-2.727, 0.227, 2.924], juniper, 1.413, row_index=j)
        rear = bays([-3.222, -0.221, 3.032], juniper, 1.652, row_index=2 * j)
        level(
            w,
            d,
            z,
            step,
            c,
            [face, side, rear, side],
            oyster,
            "a97663" if j == 0 else None,
        )
        slab(w, d, z + step, 0.167, juniper)
        if j:
            balcony_deck(
                (0.436, -d * 0.5, z),
                8.339,
                1.616,
                juniper,
                "cross",
                oyster,
                1 if j == 1 else 2,
            )
            for x in [-3.529, 1.937]:
                little_flowers(
                    (x + 0.359, -d * 0.5 - 1.761, z + 0.715),
                    1.163,
                    creamery,
                    ("d33d48", "e9ab32", "e46e36"),
                )
        for x in [-3.67, 4.413]:
            box(
                (x, -d * 0.5 - 1.493, z + 1.568),
                (0.171, 0.185, step + 0.079),
                juniper,
                0.011,
            )
            if not j:
                box(
                    (x, -d * 0.5 - 1.493, 0.31), (0.337, 0.332, 0.616), sillstone, 0.019
                )
            if j:
                for k in range(5):
                    box(
                        (x, -d * 0.5 - 0.231 - 0.245 * k, z + 1.572),
                        (0.071, 0.151, 3.129),
                        juniper,
                        0.008,
                        (0, 0, 0.371),
                    )
    top = floor0 + 3 * step
    flat_coping(w, d, top, oyster, 0.231)
    for q, l in four_sides(w, d):
        with at((0, 0, top + 0.311)):
            garden_rail(l, 0.822, juniper, "tube")
    with at((0, -d * 0.5, 0)):
        pullout((0.736, -0.174, 2.887), 2.461, 1.613, juniper, oyster, 7, 0.271)
        for x in [-1.148, 2.633]:
            garden_pot(x, -0.989, 0, terracotta, 0.467)
        box((0.336, -0.777, top), (8.687, 1.841, 0.177), juniper, 0.017)
    with at((-0.944, 0.661, top + 0.176)):
        for s in sides:
            for t in sides:
                box(
                    (2.571 * s, 1.696 * t, 1.177), (0.173, 0.173, 2.367), juniper, 0.011
                )
            box((0, 1.696 * s, 2.288), (5.937, 0.158, 0.226), juniper, 0.012)
        for x in row(12, 0.479):
            box(
                (x, 0, 2.467),
                (0.207, 4.166, 0.188),
                stain(pitchpine),
                0.013,
                (0, 0.171, 0),
            )
        for j in range(4):
            box((0, 1.217 + 0.142 * j, 0.431), (4.903, 0.131, 0.111), larch, 0.007)
        for u in (-2.109, 0, 2.109):
            box((u, 1.436, 0.213), (0.148, 0.661, 0.412), juniper, 0.013)
    for j, x in enumerate(row(6, 1.432)):
        garden_pot(
            x,
            -3.127,
            top + 0.179,
            terracotta if j % 2 else creamery,
            0.545 if j % 3 else 0.664,
        )


def duplex():
    edit(
        "Cut a corner tower into the blue duplex. The two private entries face different streets. Added oval fanlights, roof dormers, cream window hoods, a fretwork balcony and two chimney pots."
    )
    w, d = 9.919, 8.806
    plinth(w, d)
    teal_c = "4a9095"
    oldblue = board("324d76")
    for k in range(2):
        z = floor0 + k * 3.347
        if k == 0:
            front = [
                entry(-3.224, 1.379, c=oldblue, number="36"),
                hatch(0.021, 2.197, 1.035, 1.536, "hood", fg=creamery, cols=3),
            ]
            side = [
                entry(
                    2.889, 1.372, c=vermilion, number="38", name="Corner", key="East"
                ),
                hatch(0.201, 1.839, 0.895, 1.827, "hood"),
            ]
        else:
            front = [
                hatch(-3.206, 1.412, 0.821, 1.836, "leaf", oldblue),
                slide_glass(0.016, 2.419, 2.428, oldblue, "Balcony", "Upper"),
            ]
            side = [
                hatch(2.78, 1.433, 0.861, 1.733, "leaf", oldblue),
                hatch(0.064, 1.957, 0.802, 1.804, "hood"),
            ]
            balcony((0.014, -d * 0.5, z - 0.047), 3.529, 1.332, oldblue, True, True)
        level(
            w,
            d,
            z,
            3.347,
            teal_c,
            [
                front,
                side,
                bays([-3.323, 0.117, 3.384], w=1.847, b=0.806, h=1.927, row_index=k),
                bays([-2.651, 0.217, 2.854], w=1.492, row_index=k + 3),
            ],
            creamery,
            "a0aaa0" if not k else None,
        )
        slab(w, d, z + 3.347, 0.189, creamery)
    z = floor0 + 6.694
    for j, l in four_sides(w, d):
        box((0, -0.128, z - 0.21), (l + 0.413, 0.234, 0.151), creamery, 0.011)
        if j in (0, 1):
            x = -3.224 if not j else 2.889
            with at((x, 0, 2.835), scale=(1.7, 1, 1)):
                round_window(0, 0, 0.212, oldblue)
    hip_roof(w, d, z, 2.118, roof_slate, 0.198, 0.451, creamery, "metal")
    for s in sides:
        with at((-0.973, d * 0.399 * s, 7.071), rot=(0, 0, (1 + s) * P * 0.5)):
            dormer_head(O, 2.056, 1.307, 0.694, 2.349, oyster, roof_slate, oldblue)
    turret(
        (3.762, -3.348, 0),
        2.112,
        7.996,
        oyster,
        "375788",
        3.049,
        creamery,
        8,
        2,
        (4, 5, 6),
        rim=0.324,
    )
    with at((3.762, -3.348, 11.485)):
        spire(O, 0.097, 0.812)
    coalstack((-3.156, 2.353, 7.281), 2.299, "ae5639", n=2)
    lantern_bracket((-1.983, -d * 0.5 - 0.056, 2.115), 0.688)
    with at((w * 0.5, 2.016, 0), rot=(0, 0, P * 0.5)):
        lantern_bracket((-0.151, -0.029, 2.153), 0.721)
    for t in sides:
        garden_pot(3.647 + t * 0.912, -5.778, 0, r=0.388)


def iron_flights(
    p,
    count,
    rise=step,
    run=3.114,
    width=1.343,
    col=iron,
    landing=1.686,
    per=9,
    access=True,
):
    """Switchback stairs. First flight climbs from right to left, then
    changes direction across the half landing. Record the path at tread
    centres for fit checks, in asset-local Godot coordinates."""
    steps = []
    half = 0.5 * run
    depth = width * 2 + 0.277
    at_x = half + landing * 0.5
    centers = [-depth + 0.5 * width + 0.073, -0.073 - 0.5 * width]

    def point(t):
        v = source.model.world(t)
        steps.append([round(q, 6) for q in (v.x, v.z, -v.y)])

    def landing_at(s, z):
        x = at_x * s
        box((x, -depth * 0.5, z - 0.103), (landing, depth, 0.170), col, 0.013)
        box(
            (x, -depth * 0.5, z - 0.013),
            (landing - 0.039, depth - 0.06, 0.026),
            tin,
            0.003,
        )
        for a in sides:
            y = -depth * 0.5 + (0.5 * depth - 0.049) * a
            if a == 1 and s > 0 and access:
                continue
            if a < 0 and z == 0:
                socket("StairFoot", (x, y - 0.137, z))
                route_mark(
                    "StairFoot", 0.941, 2.103, "walk", (x, y, z + 0.035), length=1.091
                )
                continue
            with at((x, y, z)):
                garden_rail(landing - 0.082, 1.041, col, "tube")
        with at((s * (half + landing - 0.041), -depth * 0.5, z), rot=(0, 0, P * 0.5)):
            garden_rail(depth - 0.147, 1.041, col, "tube")

    with at(p):
        top = count * rise
        landing_at(1, 0)
        point((at_x, centers[1], 0))
        point((at_x, centers[0], 0))
        for j in range(2 * count):
            s = -1 if not j % 2 else 1
            y = centers[j % 2]
            z = j * rise * 0.5
            pitch = run / per
            dy = 0.5 * rise / per
            for i in range(per):
                x = ((i + 0.5) * pitch - half) * s
                h = z + dy * (i + 1)
                box((x, y, h - 0.049), (pitch - 0.004, width, 0.097), tin, 0.006)
                box(
                    (x - s * (pitch * 0.5 - 0.026), y, h - 0.021),
                    (0.049, width + 0.017, 0.043),
                    saffron,
                    0.002,
                )
                point((x, y, h))
            for t in sides:
                ys = y + t * (width * 0.5 - 0.041)
                for k, b in [(-0.093, 0.142), (0.427, 0.044), (0.968, 0.079)]:
                    beam(
                        (-s * half, ys, z + k + 0.062),
                        (s * half, ys, z + k + 0.062 + rise * 0.5),
                        b,
                        col,
                        0.005,
                    )
                for u in (0, 0.333, 0.666, 1):
                    box(
                        ((u - 0.5) * run * s, ys, z + 0.5 * u * rise + 0.546),
                        (0.071, 0.073, 1.086),
                        col,
                        0.005,
                    )
            landing_at(s, z + 0.5 * rise)
            point((s * at_x, y, z + 0.5 * rise))
            point((s * at_x, centers[1 - j % 2], z + 0.5 * rise))
        with at((half, -depth + 0.073 + width * 0.5, top), rot=(0, 0, P * 0.5)):
            garden_rail(width, 1.041, col, "tube")
        for s in sides:
            for t in sides:
                x = s * (half + landing - 0.119)
                y = -depth * 0.5 + t * (depth * 0.5 - 0.156)
                h = top + 0.796 - (0.5 * rise if s < 0 else 0)
                box((x, y, h * 0.5), (0.132, 0.134, h + 0.239), col, 0.009)
                box((x, y, 0.037), (0.264, 0.266, 0.207), tin, 0.009)
        source.model.info.setdefault("stairs", []).append(
            dict(
                points=steps,
                width=width - 0.191,
                tread=run / per,
                riser=rise / (2 * per),
            )
        )


def walk_up():
    edit(
        "Opened four doors onto a connected iron stair with street and half landings. Set each of 54 nosed treads to the floor rise and kept the return flights clear of the windows. Added a corbelled parapet and paired chimney stacks."
    )
    w, d = 13.486, 8.793
    plinth(w, d)
    x = -1.831
    a = x + 1.557 + 0.843
    for j in range(4):
        z = floor0 + step * j
        front = (
            [entry(4.371, 1.46, c=vermilion, number="69")]
            if not j
            else [hatch(4.369, 2.232, 0.76, 1.766, fg=oldwhite, cols=3)]
        )
        front += bays([-5.919, -2.595], w=1.102, b=1.071, h=1.374, row_index=j)
        front += [
            entry(
                a,
                1.238,
                c=juniper,
                stepstone=False,
                name="Landing_" + str(j),
                key="Flat_" + str(j),
                number=str(11 + j),
            )
        ]
        side = bays([-2.756, 0, 2.756], oldwhite, 1.361, 0.797, 1.839, j)
        back = bays(list(row(5, 2.523)), oldwhite, 1.571, 0.908, 1.621, j + 1)
        level(
            w,
            d,
            z,
            step,
            "a64431",
            [front, side, back, side],
            clinker,
            "785947" if not j else None,
        )
        slab(w, d, z + step, 0.144, clinker)
    top = floor0 + 4 * step
    iron_flights((x, -d * 0.5 - 0.117, floor0), 3)
    for q, l in four_sides(w, d):
        box((0, -0.116, top - 0.293), (l + 0.492, 0.362, 0.205), "ca754e", 0.015)
        for t in row(round(l / 0.433), l / round(l / 0.433)):
            box((t, -0.124, top - 0.516), (0.161, 0.149, 0.257), clinker, 0.011)
    flat_coping(w, d, top, sillstone, 0.54)
    for s in sides:
        coalstack((5.116 * s, 1.539, top + 0.121), 1.853, "b45137", n=3)
    roof_air((-0.404, -1.557, top + 0.157), 1.101)
    with at((4.371, -d * 0.5, 0)):
        letter_slots((-1.374, -0.126, 1.388), 5, tin)
        with at((0, 0.113, 2.983), (0.207, 0, 0), scale=(1, -1, 1)):
            roof_pane(2.697, 1.575, juniper, "seam", creamery)


def strip_window(x, w, b=0.858, h=1.709, c=marina, div=3, light=False):
    def draw():
        glass = (
            "Gf2d79d"
            if light
            else rng().choice(["G638797", "G7c9fb2", "G779399", "G7eadbe"])
        )
        box((0, 0, h * 0.5), (w, 0.024, h), glass, 0)
        for y in (0, h):
            box((0, 0, y), (w + 0.108, 0.194, 0.097), c, 0)
        for a in row(div + 1, w / div):
            box((a, 0, h * 0.5), (0.071, 0.132, h), c, 0)
        box((0, -0.027, h * 0.746), (w + 0.066, 0.103, 0.065), c, 0)

    return opening(x, w, b, h, draw)


def curve_balcony(p, width, depth, c, cap):
    with at(p):
        r = depth * 0.562
        center = width * 0.5 - r
        out = depth - r
        streamline(
            (0, -0.5 * depth + 0.114, -0.188),
            width + 0.221,
            depth + 0.276,
            r,
            0.221,
            cap,
        )
        path = [(-width * 0.5, 0)]
        for s in sides:
            for k in range(7):
                a = (P * 0.5) * (k if s == -1 else 6 - k) / 6
                path.append((s * (center + r * cos(a)), -out - r * sin(a)))
        path.append((width * 0.5, 0))
        for h in (0.153, 0.642, 1.033):
            tube([(x, y, h) for x, y in path], 0.036 if h < 1 else 0.061, c, n=6)
        for i, (x, y) in enumerate(path):
            if i in [0, 1, 4, 7, 8, 11, 14, 15]:
                cyl((x, y, 0.533), 0.052, 1.012, c, n=6, b=0)
        for x in row(4, 2 * center / 5):
            box((x, -depth, 0.535), (0.074, 0.064, 1.019), c, 0)


def sunshine():
    edit(
        "Rounded the balcony ends and stepped the roof back into a three-tier sunburst crown. Tall fins frame a central bank of blue glass. Added a working penthouse slider, a curved porte-cochère and a beacon socket on the radio mast."
    )
    w, d, n, h = 9.282, 8.927, 9, 3.284
    orange = gloss("e37b2c")
    shell = "ffe3b1"
    plinth(w, d)
    for j in range(n):
        z = floor0 + h * j
        front = [
            strip_window(
                t * 3.092, 1.876, 0.728, 1.814, marina, 2, j in (4, 7) and t < 0
            )
            for t in sides
        ]
        if j:
            front += [
                slide_glass(
                    0,
                    2.773,
                    2.443,
                    marina,
                    "Penthouse" if j == n - 1 else None,
                    "Terrace",
                )
            ]
            curve_balcony((0, -d * 0.5, z), 3.918, 1.481, quartz, orange)
        else:
            front += [entry(0, 1.768, c=marina, number="77")]
        side = [
            strip_window(x, 2.953, 0.763, 1.869, marina, 3) for x in [-2.042, 2.042]
        ]
        rear = [strip_window(s * 2.549, 2.231, 0.869, 1.71, marina, 3) for s in sides]
        rear += [strip_window(0, 1.116, 0.211, 2.762, marina, 1, j % 4 == 0)]
        level(w, d, z, h, shell, [front, side, rear, side])
        if j:
            slab(w + 0.281, d + 0.251, z, 0.194, creamery)
        for s in sides:
            box((s * w * 0.5, 0, z + 0.311), (0.271, d + 0.213, 0.317), orange, 0.009)
        if j in [3, 6]:
            for s in sides:
                garden_pot(1.358 * s, -d * 0.5 - 0.728, z + 0.036, post_blue, 0.315)
    top = floor0 + h * n
    for j, l in four_sides(w, d):
        for t in sides:
            box(
                (t * (l * 0.5 - 0.132), -0.046, top * 0.5),
                (0.441, 0.347, top),
                quartz,
                0.024,
            )
        for t in sides if j % 2 == 0 else [0]:
            x = t * (1.991 if j == 0 else 1.114)
            box((x, -0.152, top * 0.5), (0.176, 0.264, top + 0.134), orange, 0.011)
    with at((0, -d * 0.5, 0)):
        letter_slots((-1.412, -0.162, 1.534), 5, marina)
        streamline((0, -1.597, 2.806), 6.621, 3.731, 1.38, 0.274, orange)
        for s in sides:
            cyl((s * 2.449, -2.711, 1.436), 0.141, 2.872, marina, n=15)
            cyl((s * 2.449, -2.711, 0.367), 0.229, 0.734, creamery, n=15, b=0.032)
        gasket((0, -1.597, 2.914), 6.641, 3.731, 1.38, 0.043, quartz, Z, n=6, k=5)
    flat_coping(w, d, top, oyster, 0.336)
    with at((0, 0, top + 0.159)):
        for i, (width, depth, rise) in enumerate(
            [(7.86, 7.66, 1.028), (6.742, 6.133, 1.107), (4.664, 4.238, 0.541)]
        ):
            z = [0, 1.021, 2.103][i]
            streamline(
                (0, 0, z), width, depth, 0.782, rise, orange if i == 0 else shell
            )
            streamline(
                (0, 0, z + rise - 0.159),
                width + 0.206,
                depth + 0.173,
                0.682,
                0.178,
                marina,
            )
        with at((0, -3.687, 1.596)):
            disk(O, 1.168, 0.731, quartz, n=25)
            disk((0, -0.368, 0), 0.514, 0.126, signal, n=18)
            for u, v in circle(12):
                stick(
                    (u * 0.734, -0.393, v * 0.734),
                    (u * 0.941, -0.393, v * 0.941),
                    0.071,
                    orange,
                    n=7,
                )
        roof_radio((0, 0, 2.637), 3.681)
        cyl((0, 0, 6.322), 0.111, 0.193, "Ede3a31", b=0.023, n=10)
        socket("Beacon", (0, 0, 6.471))


def waterfront_steps():
    edit(
        "Stepped three sea-blue wings down to the harbour. Set back the lower roofs as outdoor rooms with sliding doors from the uphill apartments, planter rails, shade frames and a washing line. Gave all three addresses a separate front door."
    )
    widths = [6.986, 5.793, 5.271]
    xs = [-5.532, 0.858, 6.39]
    colors = ["74aeaf", "6dbac1", "9ccfd0"]
    d = 9.301
    for i, (w, x) in enumerate(zip(widths, xs)):
        n = [4, 3, 2][i]
        with at((x, 0, 0)):
            plinth(w, d, stepout=0.096)
            for j in range(n):
                z = floor0 + j * step
                if j == 0:
                    front = [
                        entry(
                            -1.159,
                            1.329,
                            c=marina if i == 0 else vermilion,
                            name="Door_" + str(i),
                            key="Entry" if not i else "Entry_" + str(i),
                            number=str(61 + i),
                        ),
                        hatch(1.069, 1.509, 0.792, 1.542, fg=creamery),
                    ]
                else:
                    front = [strip_window(0, w - 0.986, 0.797, 1.738, oldwhite, 5)]
                    if j == n - 1:
                        front = [slide_glass(0, 2.597, 2.368, creamery)]
                        balcony_deck(
                            (0, -d * 0.5, z),
                            w - 0.943,
                            1.144,
                            marina,
                            "tube",
                            oldwhite,
                            1,
                        )
                left = (
                    bays([-2.827, -0.105, 2.827], w=1.513, row_index=j)
                    if i == 0
                    else None
                )
                right = None
                if i == 2:
                    right = bays([-2.743, 0, 2.743], w=1.449, row_index=j)
                elif j == n - 1:
                    right = [
                        slide_glass(
                            -0.269,
                            2.837,
                            2.266,
                            creamery,
                            "Sun_" + str(i),
                            "RoofSide_" + str(i),
                        ),
                        *bays([-3.136, 2.839], w=1.336, row_index=i),
                    ]
                back = [
                    strip_window(t * w * 0.229, w * 0.314, 0.817, 1.668, oldwhite, 2)
                    for t in sides
                ]
                level(w, d, z, step, colors[i], [front, right, back, left])
                slab(w - 0.106, d + 0.211, z + step, 0.142, creamery)
            with at((-1.16, -d * 0.5, 0)):
                pullout(
                    (0, -0.084, 2.743),
                    2.541,
                    1.137,
                    ["df773d", "2e8195", "4a78b9"][i],
                    quartz,
                    7,
                    0.296,
                )
            top = floor0 + n * step
            if i:
                for k, l in four_sides(w, d):
                    if k != 3:
                        with at((0, 0, top)):
                            garden_rail(l - 0.193, 1.007, marina, "tube")
                for s in sides:
                    for a in (-1, 0, 1):
                        garden_pot(
                            0.746 * a,
                            s * 3.971,
                            top,
                            terracotta if a else oldwhite,
                            0.371,
                        )
                if i == 1:
                    for y in [-2.514, 2.514]:
                        cyl((1.811, y, 0.997 + top), 0.052, 2.129, marina, n=8)
                    with at((1.811, 0, 1.939 + top), rot=(0, 0, P * 0.5)):
                        laundry_span(5.028)
                else:
                    for s in sides:
                        for t in sides:
                            height = 3.071 + t * 0.158
                            box(
                                (1.734 * s, 3.224 * t, top + 0.5 * height),
                                (0.207, 0.181, height + 0.042),
                                creamery,
                                0.014,
                            )
                        beam(
                            (1.734 * s, -3.226, top + 2.881),
                            (1.734 * s, 3.296, top + 3.18),
                            0.128,
                            creamery,
                            0.013,
                        )
                    pullout(
                        (0, 3.382, top + 2.92),
                        3.966,
                        6.909,
                        marina,
                        creamery,
                        11,
                        0.318,
                    )
            else:
                flat_coping(w, d, top, creamery, 0.429)
                roof_air((0.691, 1.879, top + 0.167), 1.147)
                for s in sides:
                    box(
                        (-2.119, s * 2.891, top + 0.44),
                        (0.189, 0.182, 0.674),
                        marina,
                        0.021,
                    )
                box((-2.121, 0, top + 0.718), (0.742, 6.224, 0.204), marina, 0.019)


def laundry_span(w):
    def sag(x):
        return 0.269 * ((x / (w * 0.5)) ** 2 - 1)

    tube([(w * j / 18, 0, sag(w * j / 18)) for j in range(-9, 10)], 0.017, gun, n=6)
    for j, x in enumerate(row(5, w / 6)):
        col = ["Fd97f62", "Ff0e3b9", "F4b7997", "Ff2b845", "Ff9ebda"][j]
        h = [0.608, 0.991, 0.74, 0.617, 1.073][j]
        points = []
        for k in range(6):
            line = []
            for n in range(7):
                t = k / 5
                u = x + (n - 3) * w / 51
                line.append(
                    (
                        u + 0.037 * t * sin(n + j),
                        t * 0.177 + 0.043 * sin(1.661 * n + t),
                        sag(u) - h * t + 0.055 * t * cos(n * j),
                    )
                )
            points.append(line)
        surface(points, col, back=col, thickness=0.006)
        for q in sides:
            u = x + 0.043 * q * w
            box(
                (u, 0, sag(u) - 0.019),
                (0.041, 0.127, 0.152),
                pitchpine,
                0.007,
                (0, 0.066 * q, 0),
            )


def neighbors():
    edit(
        "Offset two walk-ups around a working delivery alley. The upper flats share drying lines with pinned washing. Added a lantern, private mail slots and separate entrances with shallow steps. Sized both eaves clear of the truck and cake."
    )
    d = 8.819
    heights = [4, 3]
    for s in sides:
        w = 6.499
        x = s * 5.3495
        n = heights[int(s > 0)]
        plaster_c = "be7566" if s < 0 else "cfb06c"
        trim_c = old_indigo if s < 0 else juniper
        offset = -0.673 * s
        with at((x, offset, 0)):
            plinth(w, d)
            for j in range(n):
                z = floor0 + j * step
                if j:
                    front = [
                        slide_glass(s * 1.336, 1.883, 2.274, trim_c),
                        hatch(-s * 1.096, 1.367, 0.814, 1.636, fg=creamery),
                    ]
                    balcony_deck(
                        (s * 1.336, -d * 0.5, z),
                        2.681,
                        0.977,
                        trim_c,
                        "bar",
                        creamery,
                        int(j == 2),
                    )
                else:
                    front = [
                        entry(
                            -s * 0.944,
                            1.387,
                            c=trim_c,
                            number="19" if s < 0 else "21",
                            name="Door" if s < 0 else "East",
                            key="Entry" if s < 0 else "NextDoor",
                        ),
                        hatch(s * 1.631, 1.614, 0.807, 1.675, "plain", fg=oldwhite),
                    ]
                    letter_slots((-s * 2.253, -d * 0.5 - 0.121, 1.412), n, trim_c)
                    lantern_bracket((0.216 * s, -d * 0.5 - 0.094, 2.212), 0.617)
                back = bays([-1.327, 1.327], w=1.409, row_index=j)
                left = bays([-2.824, 0, 2.824], w=1.46, row_index=j + 1)
                internal = [
                    strip_window(a, 1.796, 1.071, 1.36, trim_c, 2)
                    for a in [-2.447, 2.517]
                ]
                sides_pair = [left, internal] if s > 0 else [internal, left]
                level(
                    w,
                    d,
                    z,
                    step,
                    plaster_c,
                    [front, sides_pair[0], back, sides_pair[1]],
                    creamery,
                    "846a5e" if not j else None,
                )
                slab(w, d, z + step, 0.101, creamery)
            top = floor0 + n * step
            flat_coping(w, d, top, trim_c, 0.546, name="Roof" + str(n))
            for a in (-1, 1):
                box(
                    (0, -d * 0.5 - 0.093, top - 0.096 - 0.227 * a),
                    (w + 0.311, 0.267, 0.135),
                    oldwhite,
                    0.008,
                )
                downspout(a * 2.739, d * 0.5 + 0.239, top, dy=-0.247)
            with at((0.589 * s, 1.713, top + 0.164)):
                box((0, 0, 0.942), (2.513, 2.414, 1.916), plaster_c, 0.019)
                flat_coping(
                    2.544, 2.427, 1.927, creamery, 0.196, name="RoofStore" + str(n)
                )
                box((0, -1.199, 0.876), (1.237, 0.131, 1.761), trim_c, 0.017)
            roof_air((-1.08, -2.441, top + 0.171), 1.013)
    for k, y in enumerate([-0.962, 1.673]):
        with at((0, y, 5.336 + 3.147 * k)):
            laundry_span(4.233)
            for s in sides:
                box((2.079 * s, 0, 0), (0.172, 0.212, 0.321), iron, 0.009)
    through_lane("Alley", (0, -5.149, 0), 3.303, 4.013, 2.116, F, 11.415)
    through_lane("LaneExit", (0, 5.149, 0), 3.303, 4.013, 2.116, Y, 11.415)


def cistern(p, r=1.499, h=3.214, frame=gun):
    with at(p):
        box((0, 0, 1.512), (r * 2.074, r * 2.076, 0.173), frame, 0.017)
        for s in sides:
            for t in sides:
                box(
                    (s * 0.69 * r, t * 0.69 * r, 0.741),
                    (0.177, 0.181, 1.496),
                    frame,
                    0.009,
                )
                box(
                    (s * 0.69 * r, t * 0.69 * r, 0.106),
                    (0.294, 0.296, 0.193),
                    tin,
                    0.014,
                )
                beam(
                    (s * 0.677 * r, t * 0.692 * r, 0.261),
                    (s * 0.677 * r, -t * 0.692 * r, 1.442),
                    0.124,
                    frame,
                    0.009,
                )
        with at((0, 0, 1.587)):
            cyl((0, 0, h * 0.5), r, h, board("a65e35"), n=24, b=0.024)
            for a, b in circle(24):
                box(
                    (r * a, r * b, h * 0.5),
                    (0.041, 0.047, h - 0.042),
                    larch,
                    0,
                    (0, 0, atan2(b, a)),
                )
            for j in range(4):
                cyl(
                    (0, 0, 0.173 + j * (h - 0.341) / 3),
                    r + 0.046,
                    0.122,
                    tin,
                    n=26,
                    b=0.008,
                )
            cyl((0, 0, h + 0.42), r + 0.167, 0.891, frame, n=24, r2=0.119)
            cyl((0, 0, h + 0.929), 0.198, 0.261, tin, n=12, b=0.017)
            tube(
                [
                    (r - 0.207, 0, 0.733),
                    (r + 0.259, 0, 0.741),
                    (r + 0.371, 0, 0.507),
                    (r + 0.371, 0, -1.617),
                ],
                0.097,
                tin,
                n=11,
            )
        climbing_ladder((0, -r - 0.272, 0), 1.584 + h, c=frame, cage=True)
        socket("Tank", (0, 0, h + 2.693))


def factory_flats():
    edit(
        "Converted a four-storey brick shell to lofts. Opened full-height steel sash windows with recessed roller blinds, curved lintels and narrow French balconies on the street. Set a stave tank, cage ladder and cast-iron drains over the rear entrance."
    )
    w, d, h = 13.879, 11.382, 3.673
    plinth(w, d)
    c = "9b4834"
    frame = "334856"
    for j in range(4):
        z = floor0 + h * j
        front = []
        for k, x in enumerate(row(4, 3.376)):
            if j == 0 and k == 1:
                front.append(entry(x, 1.677, c=frame, number="12"))
            elif (j + k) % 2 == 1 and j:
                front.append(
                    slide_glass(
                        x,
                        2.346,
                        2.987,
                        frame,
                        "Juliet" if (j, k) == (1, 2) else None,
                        "Balcony",
                    )
                )
                balcony_deck((x, -d * 0.5, z), 2.615, 0.974, frame, "bar", clinker)
            else:
                front += bays([x], frame, 2.322, 0.513, 2.438, j, 4)
        side = bays(list(row(3, 3.633)), frame, 2.613, 0.598, 2.303, j, 4)
        back = [strip_window(x, 2.279, 0.922, 1.956, frame, 4) for x in row(4, 3.376)]
        if j == 0:
            back[0] = entry(
                back[0][0], 1.387, c=vermilion, name="Back", key="Rear", number="12"
            )
        level(
            w,
            d,
            z,
            h,
            c,
            [front, side, back, side],
            clinker,
            "6b5850" if not j else None,
        )
        slab(w, d, z + h, 0.145, basalt)
        for x in row(4, 3.376):
            with at((x, -d * 0.5 - 0.076, z + 3.071)):
                for k in range(9):
                    t = (k - 4) / 4
                    box(
                        (t * 1.173, 0, 0.159 * (1 - t * t)),
                        (0.29, 0.201, 0.241),
                        stain("c36c45"),
                        0.008,
                        (0, t * 0.244, 0),
                    )
        for q, l in four_sides(w, d):
            if q == 2:
                continue
            for x in row(2 if q else 3, 3.633 if q else 3.376):
                box((x, -0.083, z + h * 0.5), (0.321, 0.367, h), clinker, 0.008)
                box((x, -0.137, z + h - 0.096), (0.489, 0.434, 0.266), "bb6442", 0.014)
    with at((-1.688, -d * 0.5 - 0.076, 2.79)):
        box((0, -0.639, 0), (2.781, 1.627, 0.174), frame, 0.019)
        for s in sides:
            beam((1.157 * s, -1.357, 0), (1.157 * s, 0, 0.511), 0.039, tin, 0.004)
    top = floor0 + 4 * h
    flat_coping(w, d, top, clinker, 0.541)
    cistern((3.481, -1.634, top + 0.176))
    for s in sides:
        coalstack((-4.951, 3.697 * s, top + 0.149), 2.321, "9f4831", n=2)
        downspout(s * 3.33, d * 0.5 + 0.254, top, dy=-0.287)
    roof_air((0.873, 3.232, top + 0.171), 1.373)


def sky_homes():
    edit(
        "Separated two towers over a service street. Cut a passage through both third-storey walls into an enclosed steel and glass bridge. Marked both landings and both ends of the vehicle underpass and continued the rear stair lights down to ground level."
    )
    w, d, l = 7.562, 9.441, 6.599
    slate_c = board("265981")
    for s in sides:
        n = 5 if s < 0 else 6
        col = "f4d19d" if s < 0 else "538cb4"
        tr = slate_c if s < 0 else creamery
        with at((s * (w + l) * 0.5, 0, 0)):
            plinth(w, d)
            for j in range(n):
                z = floor0 + j * step
                windows = [
                    strip_window(s * u, 2.491, 0.801, 1.662, tr, 3)
                    for u in (-1.717, 1.717)
                ]
                if not j:
                    windows[0] = entry(
                        -s * 1.717,
                        1.453,
                        c=slate_c,
                        number=str(16 + s),
                        name="Door" if s < 0 else "Blue",
                        key="Entry" if s < 0 else "East",
                    )
                elif j in [1, 3]:
                    windows[1] = slide_glass(1.717 * s, 2.091, 2.412, tr)
                    balcony_deck(
                        (s * 1.717, -d * 0.5, z),
                        2.985,
                        0.978,
                        slate_c,
                        "tube",
                        creamery,
                        int(j == 1 and s < 0),
                    )
                rear = [
                    strip_window(0, 1.328, 0.183, 2.878, tr, 1),
                    *[
                        strip_window(t * 2.218, 1.873, 0.998, 1.487, tr, 2)
                        for t in sides
                    ],
                ]
                outer = [
                    strip_window(x, 2.849, 0.92, 1.668, tr) for x in (-2.233, 2.233)
                ]
                inner = [
                    strip_window(t * 3.199, 1.562, 0.826, 1.641, tr, 2) for t in sides
                ]
                if j == 2:
                    inner += [opening(0, 2.612, 0, 2.714)]
                else:
                    inner += bays([0], tr, 1.768, row_index=j)
                east, west = (inner, outer) if s < 0 else (outer, inner)
                level(w, d, z, step, col, [windows, east, rear, west], quartz)
                slab(w, d, z + step, 0.167, quartz)
            top = floor0 + n * step
            for x in (-0.933, 0.933):
                box((x, d * 0.5 + 0.133, top * 0.5), (0.264, 0.347, top), tr, 0.015)
            flat_coping(w, d, top, tr, 0.47, name="Roof_" + str(n))
            roof_air((0.414, 1.979, top + 0.171), 1.479, tin)
            if s > 0:
                roof_radio((1.751, -1.717, top + 0.153), 3.71)
            with at((-s * 1.717, -d * 0.5, 0)):
                box((0, -0.733, 2.791), (3.462, 1.711, 0.247), slate_c, 0.026)
                letter_slots((s * 1.406, -0.114, 1.394), 5, slate_c)
                for t in sides:
                    box(
                        (t * 1.473, -1.313, 1.408), (0.136, 0.136, 2.791), quartz, 0.007
                    )
    z = floor0 + 2 * step
    with at((0, 0, z)):
        box((0, 0, -0.176), (l + 0.367, 3.443, 0.352), slate_c, 0.023)
        for t in sides:
            box((0, 1.487 * t, 1.381), (l, 0.074, 2.773), "G84b4c6", 0)
            for h in [0.158, 0.906, 2.74]:
                box((0, t * 1.487, h), (l + 0.134, 0.268, 0.181), quartz, 0.014)
            for x in row(6, l / 5):
                box((x, t * 1.478, 1.413), (0.111, 0.243, 2.849), quartz, 0.007)
            for j, x in enumerate(row(5, l / 5)):
                k = (-1) ** j
                beam(
                    (x - 0.609, t * 1.598, 1.831 + 0.787 * k),
                    (x + 0.609, t * 1.598, 1.831 - 0.787 * k),
                    0.126,
                    slate_c,
                    0.009,
                )
            for side in sides:
                beam(
                    (side * l * 0.5, t * 1.228, -1.491),
                    (side * 1.558, t * 1.228, -0.131),
                    0.287,
                    slate_c,
                    0.016,
                )
            socket("Landing_" + ("East" if t > 0 else "West"), (t * l * 0.5, 0, 0))
        box((0, 0, 2.886), (l + 0.128, 3.447, 0.207), slate_c, 0.033)
        route_mark(
            "Bridge", 2.301, 2.39, "walk", (0, 0, 0.057), axis=X, length=l + 1.722
        )
    through_lane("Underpass", (0, -5.007, 0), 4.879, 4.632, 2.05, F, 10.671)
    through_lane("FarSide", (0, 5.007, 0), 4.879, 4.632, 2.05, Y, 10.671)


def lift_shaft(p, h, n, c):
    # A rigid glass car between runner bars. Scale only the straight
    # hoisting cable above the car. The sill is flush with each stop.
    zmax = h * (n - 1)
    top = zmax + 4.171
    with at(p):
        for t in sides:
            box((1.502 * t, -1.346, top * 0.5), (0.159, 2.712, top), "G7fbfc2", 0.003)
            box((1.371 * t, -1.416, top * 0.5), (0.122, 0.203, top), chrome, 0.008)
            for y in (-2.691, -0.164):
                box((1.538 * t, y, top * 0.5), (0.244, 0.247, top), c, 0.017)
        for j in range(n):
            z = h * j
            socket("Stop_" + str(j), (0, 0, z))
            for s in sides:
                box((1.541 * s, -1.389, z + 0.306), (0.301, 2.738, 0.211), c, 0.016)
                box((s * 1.322, -0.144, z + 1.316), (0.164, 0.232, 2.712), tin, 0.012)
            box((0, -0.158, z + 2.599), (2.664, 0.219, 0.184), c, 0.017)
            box((0, -0.058, z + 1.183), (2.396, 0.119, 2.387), "657579", 0.009)
            for t in sides:
                box((t * 0.54, -0.142, z + 1.166), (1.044, 0.098, 2.316), tin, 0.011)
            box((0, -2.673, z - 0.096), (3.146, 0.218, 0.188), c, 0.013)
        box((0, -1.282, top), (3.665, 3.324, 0.277), quartz, 0.026)
        with part("Cab", (0, -1.401, 0)):
            box((0, -1.409, -0.071), (2.434, 2.277, 0.142), signal, 0.043)
            box((0, -1.411, 2.449), (2.453, 2.277, 0.166), signal, 0.037)
            box((0, -2.437, 0.344), (2.343, 0.127, 0.69), saffron, 0.02)
            box((0, -2.471, 1.471), (2.313, 0.074, 1.816), "G91bfca", 0.002)
            for s in sides:
                for y in (-2.46, -0.433):
                    box((s * 1.147, y, 1.228), (0.136, 0.146, 2.477), signal, 0.014)
                box((s * 1.136, -1.436, 1.203), (0.061, 2.148, 2.337), "G87bfc8", 0)
                box((s * 1.118, -1.379, 1.089), (0.084, 2.143, 0.074), chrome, 0.004)
            box((0, -2.504, 0.728), (2.303, 0.084, 0.112), chrome, 0.009)
            cyl((0, -1.401, 2.599), 0.183, 0.226, iron, n=10, b=0.013)
            socket("CarFloor", (0, -1.417, 0))
        motion("Cab", "y", [0, zmax], "slide")
        length = top - 0.166 - 2.639
        with part("Cable", (0, -1.401, top - 0.166)):
            cyl((0, -1.401, top - 0.166 - length * 0.5), 0.044, length, tin, n=9, b=0)
        cyl((0, -1.401, top - 0.093), 0.193, 0.139, gun, n=11, b=0.013)
        note(
            falls=[dict(driver="Cab", cable="Cable", length=length, offset=2.639)],
            floors=[k * h for k in range(n)],
        )


def atrium():
    edit(
        "Split the facade around a glazed lift shaft. Built a yellow observation car with a cable that shortens as it climbs and five measured stops. Set a glazed winter garden, planters and a sunshade around the head house."
    )
    n, w, d, h = 5, 14.749, 9.728, 3.336
    sea = "357668"
    shell = "a8c590"
    plinth(w, d)
    for j in range(n):
        z = floor0 + j * h
        face = [
            strip_window(q * 4.599, 4.007, 0.846, 1.868, creamery, 4) for q in sides
        ]
        if not j:
            face = [
                entry(-4.526, 1.643, c=sea, number="50"),
                hatch(4.317, 3.676, 0.724, 1.771, fg=creamery, cols=4),
            ]
        if j in (1, 3):
            face[1] = slide_glass(4.599, 3.374, 2.496, creamery)
            balcony_deck((4.599, -d * 0.5, z), 4.812, 1.479, sea, "tube", quartz, 2)
        side = [
            strip_window(x, 2.014, 0.869, 1.783, sea, 2) for x in (-3.063, 0, 3.063)
        ]
        back = [strip_window(x, 2.368, 1.073, 1.416, creamery) for x in row(4, 3.487)]
        level(w, d, z, h, shell, [face, side, back, side], quartz)
        slab(w, d, z + h, 0.219, quartz)
    top = floor0 + n * h
    lift_shaft((0, -d * 0.5, floor0), h, n, sea)
    box((0, -d * 0.5 - 1.428, 0.008), (3.429, 2.965, 0.016), basalt, 0.009)
    with at((-4.526, -d * 0.5, 0)):
        streamline((0, -0.626, 2.863), 4.538, 1.617, 0.453, 0.241, sea)
        for s in sides:
            garden_pot((1.572 * s), -0.715, 0, terracotta, 0.504)
    flat_coping(w, d, top, sea, 0.418)
    with at((0, 0.594, top + 0.174)):
        u, v = 9.741, 5.726
        for j, l in four_sides(u, v):
            bond(
                l,
                1.561,
                [strip_window(0, l - 0.313, 0.112, 1.317, sea, round(l / 0.758))],
                quartz,
            )
        with at((0, 0, 1.562), rot=(0, 0, P * 0.5)):
            glass_roof(v, u, 1.877, sea, name="Atrium")
        for j, x in enumerate(row(6, 1.39)):
            garden_pot(x, -1.877, 0, pitchpine, 0.594)
    for s in sides:
        downspout(6.897 * s, d * 0.5 + 0.224, top, -0.117, -0.241)
