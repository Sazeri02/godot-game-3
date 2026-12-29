"""Buttercup Valley Railway rolling stock. Coupler centres 774 mm above rail.
The two-piece wheel rim seats on a 1447 mm gauge centred over each rail.
"""

from common12 import *

pitch = 0.7235


def rim12(r, c=IRON, spokes=0):
    """Origin at rail centre, positive X points outward."""
    w = 0.157 if r > 0.3 else 0.12
    with at(rot=SIDE):
        # Chamfered steel tyre and a 25 mm inboard flange.
        lathe(
            O,
            [
                (0.784 * r, -0.085),
                (0.932 * r, -0.092),
                (r + 0.026, -0.092),
                (r + 0.026, -0.079),
                (r, -0.066),
                (r, 0.061),
                (r - 0.011, 0.076),
                (r - 0.031, 0.08),
                (0.753 * r, 0.076),
            ],
            WORN,
            n=32,
            closed=True,
        )
        if spokes:
            lathe(
                O,
                [
                    (r * 0.704, -0.052),
                    (r * 0.893, -0.048),
                    (r * 0.907, 0.072),
                    (r * 0.869, 0.09),
                    (r * 0.761, 0.089),
                    (r * 0.704, 0.066),
                ],
                c,
                n=24,
                closed=True,
            )
            for a, b in circle(spokes):
                stick(
                    (a * r * 0.171, b * r * 0.171, 0.02),
                    (a * r * 0.813, b * r * 0.813, 0.02),
                    r * 0.069,
                    c,
                    r * 0.052,
                    n=8,
                )
        else:
            lathe(
                O,
                [
                    (r * 0.851, -0.064),
                    (r * 0.85, 0.056),
                    (r * 0.62, 0.03),
                    (0.34 * r, 0.063),
                ],
                c,
                n=16,
            )
        cyl(O, 0.293 * r, 0.203, LEAD, b=0.014, n=14)


def twin_axle(key, y, r, c=IRON, spokes=0):
    with part(key, (0, y, r)):
        cyl(
            (0, y, r),
            0.067 if r > 0.3 else 0.041,
            1.931 if r > 0.3 else 1.809,
            LEAD,
            X,
            n=12,
        )
        for s in sides:
            with at((s * pitch, y, r), scale=(s, 1, 1)):
                rim12(r, c, spokes)
    motion(key, "x")


def truck12(side, span, paired, wheel_c, r=0.337, short=False):
    name = "Front" if side == -1 else "Rear"
    center = span * side
    axle_gap = 0.438 if short else 0.592
    arms = [-axle_gap, axle_gap] if paired else [0]
    length = 2 * axle_gap + 0.516 if paired else 0.65
    with part(name + "Bogie", (0, center, 0.791)):
        cyl((0, center, 0.723), 0.302, 0.146, LEAD, b=0.021, n=16)
        cyl((0, center, 0.822), 0.129, 0.126, IRON, b=0.014, n=16)
        if paired:
            box((0, center, 0.62), (1.992, 0.236, 0.153), IRON, 0.024)
        else:
            box((0, center, 0.62), (1.091, 0.236, 0.153), IRON, 0.024)
            for s in sides:
                box((0.751 * s, center, 0.76), (0.603, 0.202, 0.094), IRON, 0.019)
                box((1.004 * s, center, 0.685), (0.096, 0.143, 0.124), LEAD, 0.014)
        for s in sides:
            x = 1.004 * s
            box((x, center, 0.624), (0.187, length, 0.144), IRON, 0.039)
            if paired:
                for i in range(3):
                    z = 0.35 + 0.054 * i
                    yy = 0.256 + i * 0.101
                    beam(
                        (x, center - yy, z + 0.069), (x, center, z), 0.063, LEAD, 0.011
                    )
                    beam(
                        (x, center + yy, z + 0.069), (x, center, z), 0.063, LEAD, 0.011
                    )
                box((x, center, 0.49), (0.167, 0.12, 0.319), WORN, 0.027)
            for u in arms:
                y = center + u
                box((x, y, 0.545), (0.147, 0.308, 0.267), LEAD, 0.037)
                bearing12((x, y, r), 0.161, 0.178, IRON, axis=X, inner=0.548, n=14)
                cyl((x + s * 0.104, y, r), 0.113, 0.053, WORN, X, n=12)
                bolt((x + s * 0.138, y, r), 0.069, X, GILT)
        for j, u in enumerate(arms):
            twin_axle(name + "Axle" + str(j), center + u, r, wheel_c, 6 if short else 0)
    key = name + "Bogie"
    motion(key, "y", [-11, 11])
    return [name + "Axle" + str(i) for i in range(len(arms))]


def chassis(l, c, paired=True, steam=False, buffer=RED):
    note(rail_spacing=1.447)
    half = l / 2
    r = 0.301 if steam else 0.337
    span = half - (1.202 if steam else 1.564 if paired else 1.156)
    # Shallow girder between trucks. Keep the lower edge above the side frames.
    under = 1.048 if steam else 0.886
    deck = under + 0.194
    box((0, 0, (under + deck) / 2), (2.567, l - 0.146, deck - under), c, 0.046)
    if steam:
        box((0, 0, 1.02), (0.98, l - 0.244, 0.268), IRON, 0.047)
    else:
        box((0, 0, 0.8), (1.072, 2 * span - 1.952, 0.269), LEAD, 0.043)
        for s in sides:
            cyl((s * 0.706, 0.011, 0.712), 0.179, min(1.921, l * 0.217), LEAD, Y, n=12)
            for u in [-0.59, 0.59]:
                ring((s * 0.706, u, 0.712), 0.183, 0.024, IRON, Y, n=12, k=5)
    keys = []
    for s in sides:
        box(
            (1.267 * s, 0, under + 0.059),
            (0.076, l - 0.236, 0.135),
            tone(c, 0.769),
            0.017,
        )
        box(
            (1.287 * s, 0, deck - 0.074),
            (0.063, l - 0.286, 0.033),
            mix(c, IVORY, 0.51),
            0.006,
        )
        y = half * s
        box((0, y, 0.854), (2.626, 0.153, 0.428), buffer, 0.055, k=2)
        if steam:
            box((0, y, 1.116), (2.592, 0.203, 0.246), c, 0.027)
        for sig in sides:
            x = 0.813 * sig
            disk((x, y + s * 0.153, 0.779), 0.172, 0.231, LEAD, n=14)
            disk((x, y + s * 0.296, 0.779), 0.114, 0.174, WORN, n=14)
            disk((x, y + s * 0.379, 0.779), 0.214, 0.075, SEAM, b=0.019, n=16)
            for t in sides:
                bolt((x + 0.31 * t, y + s * 0.083, 0.833), 0.045, Y, WORN)
        disk((0, y + s * 0.223, 0.774), 0.104, 0.351, IRON, n=12)
        box((0, y + s * 0.375, 0.774), (0.242, 0.181, 0.143), IRON, 0.027)
        cyl((0, y + s * 0.37, 0.774), 0.047, 0.211, WORN, n=9)
        # Leave a small running gap between coupled pairs.
        socket(("Front" if s < 0 else "Rear") + "Coupler", (0, y + s * 0.477, 0.774))
        keys += truck12(s, span, paired, ANVIL, r, steam)
    linked(keys[0], **{k: 1.0 for k in keys[1:]})
    cycle(keys[0], "roll", 1, 0, 180 / (P * r))
    note(
        wheel_radius=r,
        rolling=dict(spin=keys[0], bogie=span, axles=keys),
        distant_error=0.031,
    )
    contact((0, 0, 0.688), (2.586, l, 0.977))
    return deck


def driveline():
    r = 0.504
    drive = {}
    for s in sides:
        group = str((s + 1) // 2)
        for i, y in enumerate(row(3, 1.114)):
            key = "Driver_" + group + "_" + str(i)
            p = (s * pitch, y, r)
            with part(key, p):
                with at(p, scale=(s, 1, 1)):
                    rim12(r, RED, 10)
                    if s < 0:
                        cyl((-0.671, 0, 0), 0.09, 1.342, LEAD, X, n=14)
                    cyl((0.128, 0, 0), 0.1, 0.161, RED, X, n=16)
                    cyl((0.216, 0, 0), 0.07, 0.043, GILT, X, n=12)
                    # Quarter the cranks on the two sides. Each rod is
                    # driven from its middle web and counter-rotated there.
                    pin = (0.247, 0.289 if s < 0 else 0.0, 0.289 if s > 0 else 0.0)
                    cyl((0.157, pin[1], pin[2]), 0.08, 0.214, RED, X, n=14)
                    cyl((0.282, pin[1], pin[2]), 0.0547, 0.115, WORN, X, n=12)
                    cyl((0.359, pin[1], pin[2]), 0.076, 0.054, IRON, X, n=12)
                    bolt((0.388, pin[1], pin[2]), 0.042, X, GILT)
                absolute = (s * 1.02, y + pin[1], r + pin[2])
                socket("Pin_" + group + "_" + str(i), absolute)
                if i == 1:
                    rod = "Link_" + group
                    with part(rod, absolute):
                        for j in [-1, 0, 1]:
                            q = (absolute[0], absolute[1] + 1.114 * j, absolute[2])
                            bearing12(q, 0.093, 0.041, WORN, axis=X, inner=0.603, n=16)
                            socket("Eye_" + group + "_" + str(j + 1), q)
                            if j != 0:
                                y0 = absolute[1] + j * 0.557
                                box(
                                    (absolute[0], y0, absolute[2]),
                                    (0.044, 0.988, 0.092),
                                    PALE,
                                    0.018,
                                )
                                box(
                                    (absolute[0] + s * 0.021, y0, absolute[2]),
                                    (0.011, 0.799, 0.037),
                                    IRON,
                                    0.005,
                                )
                    level(rod, key)
            motion(key, "x")
            drive[key] = 0.301 / r
    linked("FrontAxle0", **drive)
    for s in sides:
        for y in row(3, 1.114):
            bearing12((s * 0.433, y, r), 0.158, 0.228, IRON, X, 0.67)
            box((s * 0.433, y, 0.799), (0.201, 0.178, 0.39), IRON, 0.017)
        box((0.433 * s, 0, 0.779), (0.147, 3.418, 0.112), LEAD, 0.023)


def lamp_stand(p, r, c=GILT):
    with at(p, scale=r):
        cyl((0, 0, -1.049), 0.341, 0.78, IRON, n=10)
        box((0, 0, -1.384), (1.977, 0.947, 0.175), IRON, 0.056)
        disk(O, 1, 1.27, c, n=20, b=0.123)
        lens((0, -0.721, 0), 0.847, DAY, F, IRON)
        cyl((0, 0, 1.019), 0.256, 0.185, c, n=10)


def roof12(p, w, l, h, c=IRON, rib_count=0):
    """Rolled roof sheet, with a quarter-round rain lip."""
    with at(p):
        rows = []
        for y, f in [
            (-l * 0.5, 0.979),
            (-l * 0.5 + 0.043, 1),
            (l * 0.5 - 0.043, 1),
            (l * 0.5, 0.979),
        ]:
            rows.append(
                [
                    (w * 0.5 * f * cos(a), y, h * (0.236 + sin(a)))
                    for a in [0] + [j * P / 16 for j in range(1, 17)]
                ]
                + [(-w * 0.486 * f, y, 0.0), (w * 0.486 * f, y, 0.0)]
            )
        skin([r[::-1] for r in rows], c)
        for s in sides:
            disk((w * 0.494 * s, 0, 0.053), 0.044, l - 0.025, c, n=10)
        if rib_count:
            for y in row(rib_count, (l - 0.341) / (rib_count - 1)):
                tube(
                    [
                        (0.496 * w * cos(j * P / 16), y, h * (0.251 + sin(j * P / 16)))
                        for j in range(17)
                    ],
                    0.024,
                    WORN,
                    n=6,
                )


def bell12(p, r):
    with at(p, scale=r):
        turned(
            O,
            [
                (0.74, 0),
                (0.98, 0.04),
                (1, 0.16),
                (0.719, 0.294),
                (0.536, 0.542),
                (0.441, 1.011),
                (0.287, 1.217),
                (0.136, 1.248),
            ],
            GILT,
            22,
        )
        ell(O, 0.25, LEAD, n=11)
        ring((0, 0, 0.39), 0.636, 0.044, brass, Z, n=18, k=6)


def stovepipe(x, y, z, h=0.871):
    cyl((x, y, z + 0.336 * h), 0.115, h * 0.819, IRON, n=14)
    ring((x, y, z + 0.14 * h), 0.122, 0.031, LEAD, Z, n=14, k=6)
    turned(
        (x, y, z + 0.707 * h),
        [
            (0.141, 0.0),
            (0.166, 0.047),
            (0.141, 0.168),
            (0.245, 0.213),
            (0.208, 0.248),
            (0.049, 0.276),
        ],
        ANVIL,
        18,
    )


def steps12(s, y, w=0.59, c=LEAD):
    for t in sides:
        box((s * 1.287, y + t * w * 0.437, 0.812), (0.046, 0.054, 0.501), c, 0.009)
    for j in range(2):
        box((s * 1.341, y, 0.583 + 0.209 * j), (0.169, w, 0.042), c, 0.01)
    for t in sides:
        path = [
            (s * 1.191, y + t * w * 0.51, 1.293),
            (s * 1.329, y + t * w * 0.51, 1.333),
            (s * 1.329, y + t * w * 0.51, 2.306),
            (s * 1.191, y + t * w * 0.51, 2.389),
        ]
        tube(path, 0.029, GILT, n=7)


def steam12():
    edit(
        "Replace the extra train wheels with two pony trucks and six working drivers. Quarter the outside cranks, carry the coupling rods on offset pins and roll them with the wheelsets. Shape a flared stack, an arched cab, a brass whistle and a numbered smokebox for Cinder Valley."
    )
    length = 7.851
    bottom = chassis(length, RED, steam=True)
    driveline()
    front = -length / 2
    # Longitudinal boiler over a three-wheelbase saddle, copper lagging rings
    # and an inset hinged smoke chest, carried clear of the moving rods.
    h = 2.303
    with at((0, -1.237, h)):
        lathe(
            O,
            [
                (0.711, -2.475),
                (0.887, -2.398),
                (0.956, -2.149),
                (0.956, 1.831),
                (0.896, 2.66),
            ],
            PINE,
            n=32,
            axis=Y,
        )
        for v in [-1.511, -0.428, 0.641, 1.691]:
            lathe(
                (0, v, 0),
                [(0.924, -0.049), (0.979, -0.039), (0.981, 0.04), (0.926, 0.044)],
                GILT,
                n=32,
                axis=Y,
                closed=True,
            )
    with at((0, front + 0.194, h)):
        lathe(
            O,
            [
                (0.789, -0.217),
                (0.954, -0.139),
                (0.981, 0.011),
                (0.992, 0.683),
                (0.963, 0.766),
            ],
            IRON,
            n=32,
            axis=Y,
        )
        disk((0, -0.213, 0), 0.839, 0.142, LEAD, b=0.041, n=32)
        ring((0, -0.271, 0), 0.771, 0.044, PALE, F, n=28, k=6)
        lathe(
            O,
            [(0.771, 0.239), (0.708, 0.289), (0.562, 0.363), (0.286, 0.407)],
            ANVIL,
            n=30,
            axis=F,
        )
        for a, b in circle(12):
            bolt((a * 0.872, -0.195, b * 0.872), 0.038, F, WORN)
        for z in [-0.246, 0.246]:
            box((0.562, -0.327, z), (0.661, 0.081, 0.082), LEAD, 0.017)
            cyl((0.848, -0.322, z), 0.061, 0.183, GILT, b=0.009, n=11)
        disk((0, -0.409, 0), 0.303, 0.099, GILT, n=24)
        disk((0, -0.469, 0), 0.251, 0.063, DARK_RED, n=24)
        digits((0, -0.506, 0), "7", 0.285, IVORY)
    for s in sides:
        x = 1.02 * s
        box((x, -1.09, 1.62), (0.455, 4.481, 0.822), PINE, 0.126, k=2)
        box((s * 1.229, -1.123, 1.363), (0.049, 4.303, 0.077), GILT, 0.009)
        box((s * 1.249, -1.107, 1.842), (0.022, 4.216, 0.036), GILT, 0.007)
        for y in [-2.866, -0.984, 0.798]:
            cyl((x, y, 2.034), 0.048, 0.22, GILT, n=10)
        tube(
            [
                (s * 0.878, front + 0.407, 1.969),
                (x, front + 0.703, 2.176),
                (x, 0.878, 2.176),
                (x, 1.218, 2.531),
            ],
            0.039,
            brass,
            n=8,
        )
        tube(
            [
                (x, front + 0.283, 1.221),
                (s * 1.188, front + 0.313, 1.721),
                (s * 1.176, front + 0.557, 1.971),
                (s * 0.781, front + 0.654, 2.026),
            ],
            0.055,
            copper,
            n=8,
        )
        lens((s * 1.038, front + 0.013, 1.347), 0.146, DAY)
        # Cylinder ends stand clear of the leading bogie.
        disk((s * 1.13, -2.23, 1.197), 0.278, 0.84, LEAD, n=20)
        for t in sides:
            disk((s * 1.13, -2.23 + 0.414 * t, 1.197), 0.279, 0.051, GILT, n=20)
        for j in [-1, 1]:
            bolt((s * 1.13 + 0.177 * j, -2.699, 1.197), 0.028, F, IRON)
    # Bell and lamps have fixed holders. Stack has a dark inner funnel.
    with at((0, front + 1.281, 3.064)):
        turned(
            O,
            [
                (0.414, -0.063),
                (0.481, 0.096),
                (0.454, 0.161),
                (0.332, 0.213),
                (0.263, 0.415),
                (0.252, 0.696),
                (0.437, 1.036),
                (0.499, 1.101),
                (0.493, 1.209),
                (0.383, 1.218),
                (0.278, 0.903),
                (0.196, 0.668),
                (0.209, 0.046),
            ],
            ANVIL,
            n=26,
        )
        for r, z in [(0.447, 0.157), (0.471, 1.1), (0.487, 1.193)]:
            ring((0, 0, z), r, 0.036, GILT, n=24, k=6)
    lamp_stand((0, front + 0.248, 3.521), 0.242)
    signal("Headlight", (0, front - 0.128, 3.529))
    for x in [-0.272, 0.272]:
        cyl((x, -1.387, 3.382), 0.033, 0.509, GILT, n=10)
    cyl((0, -1.387, 3.618), 0.045, 0.614, LEAD, X, n=12)
    bell12((0, -1.387, 3.342), 0.211)
    turned(
        (0, -0.232, 3.06),
        [
            (0.366, 0),
            (0.491, 0.196),
            (0.489, 0.247),
            (0.393, 0.283),
            (0.387, 0.636),
            (0.323, 0.718),
            (0.185, 0.797),
        ],
        PINE,
        n=22,
    )
    ring((0, -0.232, 3.64), 0.388, 0.047, GILT, Z, n=21, k=7)
    for i, x in enumerate((0.446, 0.684)):
        cyl((x, 0.574, 3.134), 0.087, 0.856 - 0.221 * i, GILT, n=12)
        ring((x, 0.574, 3.042), 0.087, 0.031, brass, n=12, k=5)
        cyl((x, 0.574, 3.581 - 0.113 * i), 0.135, 0.081, GILT, n=12)
    # Offset rear coal bunker with broken top contour.
    y = 2.204
    box((0, y, 2.456), (2.448, 2.384, 2.529), PINE, 0.108, k=2)
    roof12((0, y, 3.664), 2.727, 2.767, 0.323)
    for s in sides:
        for t in sides:
            glazing(
                (0.694 * s, y + t * 1.174, 3.03),
                0.857,
                1.011,
                g=WindCab,
                r=0.239,
                axis=(0, t, 0),
            )
        glazing(
            (1.212 * s, y - 0.159, 2.937),
            1.563,
            1.166,
            GILT,
            0.224,
            WindCab,
            axis=(s, 0, 0),
        )
        steps12(s, y + 0.634, 0.677)
        box((s * 1.243, y, 2.149), (0.054, 2.323, 0.076), GILT, 0.011)
        sidebox(s, 1.24, y - 0.216, 1.703, 1.326, 0.529, DARK_RED)
    plain_print("CINDER", DARK_RED, IVORY, width=296, height=82)
    for s in sides:
        sign_face((1.276 * s, y - 0.216, 1.703), 1.177, 0.407, DARK_RED, (s, 0, 0))
    box((0, 3.572, 1.61), (2.212, 0.636, 0.881), PINE, 0.071)
    for i, x in enumerate(row(11, 0.175)):
        ell(
            (x, 3.581, 2.008 + 0.052 * cos(3 * i)),
            (0.19, 0.258, 0.167),
            tone(ANVIL, 1 + 0.061 * sin(i * 2.783)),
            n=7,
            m=5,
        )
    for s in sides:
        lens((s * 1.078, 3.875, 1.31), 0.127, STOP, Y)
    contact((0, -1.283, 2.224), (2.19, 5.392, 2.084))
    contact((0, 2.269, 2.419), (2.53, 2.935, 2.862))
    contact((0, front + 1.28, 3.617), (0.718, 0.742, 1.294))
    checked("FrontAxle0", "RearAxle0")


WindCab = "23505a"


def guard12(points, z, h, c=IVORY, bar=0.029):
    path = [(x, y, z + h) for x, y in points]
    for x, y in points:
        cyl((x, y, z + h * 0.5), bar, h, c, b=0.0, n=9)
        cyl((x, y, z + 0.055), bar * 1.87, 0.159, LEAD, b=0.008, n=9)
    tube(path, bar * 1.135, c, n=8)
    for x, y, u in path:
        ell((x, y, u), bar * 1.171, c, n=8, m=4)
    tube([(x, y, z + h * 0.432) for x, y in points], bar * 0.714, c, n=7)


def motor_fan12(p, name, r=0.57):
    with at(p):
        cyl((0, 0, -0.031), r, 0.067, SEAM, n=28)
        bearing12((0, 0, 0.089), r, 0.212, LEAD, Z, 0.931, n=28)
        with part(name, (0, 0, 0.088)):
            for i in range(7):
                with at(rot=(0, 0, i * T / 7)):
                    with at((0.469 * r, 0, 0.09), rot=(0.278, 0, 0)):
                        poly(
                            [
                                (r * x, r * y)
                                for x, y in [
                                    (-0.419, -0.014),
                                    (-0.121, -0.13),
                                    (0.318, -0.157),
                                    (0.409, -0.013),
                                    (0.369, 0.168),
                                    (-0.171, 0.12),
                                ]
                            ],
                            0,
                            0.022,
                            WORN,
                        )
            cyl((0, 0, 0.083), r * 0.286, 0.142, IRON, n=14)
            cyl((0, 0, 0.151), r * 0.134, 0.03, GILT, n=12)
        motion(name, "y")
        cycle(name, "spin", 4)
        for i in range(3):
            ring((0, 0, 0.194), r * (0.322 + 0.199 * i), 0.012, IRON, n=24, k=5)
        for a in [0, P / 3, 2 * P / 3]:
            cyl((0, 0, 0.195), 0.019, 1.972 * r, LEAD, (cos(a), sin(a), 0), n=6)
        checked(name)


def diesel12():
    edit(
        "Give the Pinewood shunter a narrow hood and a walkable perimeter. Cut back the ends for steps, lay a continuous rail, separate the caged fan and carry the orange-black pilot stripes through to the rear."
    )
    l = 9.634
    d = chassis(l, AMBER, buffer=ANVIL)
    # Low radiator and alternating access doors on the long hood.
    gold = "f8ad27"
    cab = "e16a24"
    press(
        O,
        [
            (1.049, 1.656, 5.793, 0.108, -1.451),
            (2.691, 1.648, 5.744, 0.149, -1.451),
            (2.846, 1.488, 5.628, 0.226, -1.432),
            (2.883, 1.312, 5.392, 0.239, -1.423),
        ],
        gold,
    )
    ribs((0, -4.326, 1.85), 9, 0.122, 1.193, 0.084, LEAD)
    gasket((0, -4.337, 1.861), 1.334, 1.232, 0.125, 0.042, IVORY)
    motor_fan12((0, -3.238, 2.885), "CoolingFan")
    # Curved air cleaner, twin blackened exhausts.
    turned(
        (0, -1.388, 2.802),
        [
            (0.222, 0),
            (0.217, 0.265),
            (0.263, 0.295),
            (0.262, 0.461),
            (0.18, 0.542),
            (0.09, 0.568),
        ],
        LEAD,
        n=16,
    )
    for x in [-0.378, 0.378]:
        lathe(
            (x, 0.517, 2.819),
            [
                (0.079, 0.025),
                (0.169, 0.026),
                (0.163, 0.123),
                (0.112, 0.162),
                (0.119, 0.433),
                (0.138, 0.458),
                (0.132, 0.683),
                (0.087, 0.738),
            ],
            ANVIL,
            n=14,
            closed=True,
        )
        ring((x, 0.517, 3.152), 0.122, 0.015, WORN, n=14, k=5)
    for s in sides:
        lens((s * 0.573, -4.339, 2.619), 0.148, DAY, F, IRON)
        with face_plate((s * 0.822, -1.441, 1.832), (s, 0, 0)):
            for j, x in enumerate(row(6, 0.873)):
                flat_panel(
                    (x, 0, 0),
                    0.814,
                    1.266,
                    0.03,
                    0.043,
                    tint(gold, RED, [0.053, 0.03, 0][j % 3]),
                )
                if j in (0, 1, 4, 5):
                    ribs((x, -0.016, 0.167), 7, 0.099, 0.66, 0.048, gold)
                else:
                    gasket((x, -0.014, 0), 0.746, 1.167, 0.049, 0.015, OCHRE)
                box((x + 0.218, -0.024, -0.376), (0.186, 0.044, 0.048), LEAD, 0.008)
            box((0, -0.031, -0.537), (5.436, 0.035, 0.133), RED, 0.011)
        points = [
            (s * 1.178, y) for y in [1.176, 0.168, -0.937, -2.119, -3.272, -4.526]
        ]
        points.append((s * 0.624, -4.526))
        guard12(points, d, 0.905, ANVIL, 0.034)
    signal("TwinLamps", (0, -4.537, 2.668))
    # Offset cab and low rear power cubicle.
    box((0, 2.497, 2.446), (2.421, 2.43, 2.826), cab, 0.124, k=3)
    box((0, 4.001, 1.791), (1.803, 1.215, 1.457), gold, 0.119, k=2)
    with face_plate((0, 4.605, 1.983), Y):
        ribs(O, 6, 0.124, 1.248, 0.064, gold)
    for s in sides:
        for end in sides:
            glazing(
                (s * 0.724, 2.497 + end * 1.208, 3.282),
                0.835,
                0.874,
                IVORY,
                axis=(0, end, 0),
                g=WindCab,
            )
        axis = (s, 0, 0)
        with face_plate((s * 1.206, 2.497, 2.491), axis):
            for x in [-0.47, 0.47]:
                glazing((x, 0, 0.698), 0.906, 1.046, IRON, r=0.074)
            box((0, 0, 0.115), (2.286, 0.042, 0.115), gold, 0.016)
            gasket((0.483 * s, -0.034, -0.097), 0.854, 2.409, 0.061, 0.019, RED)
            box((0.201 * s, -0.035, -0.093), (0.242, 0.094, 0.064), PALE, 0.013)
            sign_face((-0.466 * s, -0.022, -0.466), 0.876, 0.349, IRON)
        steps12(s, 2.962, 0.949)
        guard12(
            [(1.151 * s, 3.74), (1.151 * s, 4.68), (0.537 * s, 4.68)],
            1.065,
            0.798,
            ANVIL,
        )
        lens((0.676 * s, 4.594, 1.433), 0.176, STOP, Y)
        with face_plate((0, l * 0.5 * s, 0.854), (0, s, 0)):
            stripes((0, -0.078, 0.118), 2.396, 0.155, OCHRE, 10)
    plain_print("PINE", IRON, IVORY, edge=gold, h=49, width=240, height=96)
    roof12((0, 2.497, 3.824), 2.707, 2.723, 0.177, LEAD)
    porch_light((0.761, 1.681, 4.004), 0.147, CAUTION, True)
    signal("CabLamp", (0.748, 1.689, 4.249), "ff8452")
    contact((0, -1.451, 1.964), (1.644, 5.772, 1.772))
    contact((0, 2.496, 2.561), (2.434, 2.605, 2.945))
    contact((0, 4.129, 1.84), (1.807, 1.132, 1.392))
    checked("FrontAxle0", "RearAxle0")


def express12():
    edit(
        "Sweep the express cab windscreen back over a stepped prow. Set flush doors into the blue belt, give each window its own gasket and add a bellows coupling and a raised letterboard for Riverton."
    )
    l = 10.445
    body = "ffebc5"
    navy = "1f5075"
    sea = "1889ab"
    d = chassis(l, navy, buffer=navy)
    # Front radii relax into smaller corners at the roofline. All sections
    # above the nose share a 0.6:1 rake to align glass, wipers and route box.
    rows = []
    for z, y, w, r in [
        (1.014, -4.957, 2.448, 0.324),
        (1.168, -5.157, 2.576, 0.423),
        (1.609, -5.16, 2.686, 0.476),
        (1.819, -5.112, 2.69, 0.447),
        (2.146, -4.936, 2.69, 0.391),
        (3.481, -4.135, 2.69, 0.354),
        (3.684, -3.948, 2.497, 0.348),
        (3.802, -3.798, 1.989, 0.331),
        (3.847, -3.631, 1.087, 0.301),
    ]:
        rear = 5.057 - max(z - 3.602, 0) * 0.716
        rows.append((z, w, rear - y, r, (rear + y) * 0.5))
    press(O, rows, body, n=8)
    # Pilot. Wraparound glass in its own inclined coordinates.
    with at((0, -4.536, 2.813), rot=(-0.54042, 0, 0)):
        flat_panel(O, 2.063, 1.393, 0.096, 0.191, navy)
        for s in sides:
            glazing((0.497 * s, -0.043, 0.036), 0.971, 1.169, ANVIL, 0.124, WIND, 0.038)
            stick(
                (0.247 * s, -0.098, -0.536),
                (0.655 * s, -0.118, -0.164),
                0.016,
                IRON,
                n=7,
            )
            stick(
                (0.42 * s, -0.12, -0.232), (0.915 * s, -0.12, -0.119), 0.023, LEAD, n=8
            )
            disk((0.247 * s, -0.101, -0.536), 0.051, 0.055, IRON, n=10)
    flat_panel((0, -5.157, 1.443), 1.793, 0.379, 0.083, 0.171, navy)
    for s in sides:
        lens((0.717 * s, -5.201, 1.473), 0.179, DAY)
        lens((0.441 * s, -5.213, 1.439), 0.114, STOP)
    signal("RunningLight", (0, -5.498, 1.568))
    with at((0, -5.085, 1.894), (-0.48, 0, 0)):
        for s in sides:
            with at((0, 0, 0), scale=(s, 1, 1)):
                poly(
                    [(0.024, 0.055), (0.748, 0.111), (0.745, 0.037), (0.143, -0.064)],
                    0.018,
                    0.064,
                    RED,
                    F,
                )
                poly(
                    [
                        (0.119, -0.087),
                        (0.497, -0.021),
                        (0.468, -0.084),
                        (0.123, -0.147),
                    ],
                    0.017,
                    0.069,
                    RED,
                    F,
                )
        disk((0, -0.047, 0), 0.161, 0.07, navy, n=20)
        disk((0, -0.091, 0), 0.113, 0.037, AMBER, n=18)
    plain_print("RIVERTON", navy, body, edge=body, width=384, height=86, t=1.355)
    for s in sides:
        with face_plate((s * 1.344, 0, 0), (s, 0, 0)), at(scale=(s, 1, 1)):
            poly(
                [
                    (-4.762, 1.551),
                    (-3.611, 1.941),
                    (4.674, 1.941),
                    (4.674, 2.131),
                    (-3.664, 2.131),
                ],
                0.0,
                0.032,
                navy,
                F,
            )
            flat_panel((0.501, -0.012, 2.834), 8.423, 1.139, 0.036, 0.139, navy)
            flat_panel((0.472, -0.013, 1.761), 8.365, 0.129, 0.04, 0.045, RED)
            flat_panel((0.472, -0.013, 1.599), 8.363, 0.063, 0.037, 0.025, sea)
            for x in row(5, 0.987):
                glazing(
                    (x + 0.733, -0.029, 2.854),
                    0.949,
                    0.951,
                    navy,
                    0.108,
                    WIND,
                    0.057,
                    bar=True,
                )
            glazing((-3.262, -0.028, 2.873), 0.763, 0.964, navy, 0.139, WIND, 0.051)
            for x in [-2.264, 3.847]:
                flat_panel((x, -0.035, 2.226), 1.034, 2.363, 0.069, 0.109, ANVIL)
                for i in sides:
                    u = x + 0.234 * i
                    flat_panel((u, -0.069, 2.209), 0.448, 2.244, 0.046, 0.057, sea)
                    glazing(
                        (u, -0.085, 2.747), 0.393, 0.96, body, 0.061, WindCab, 0.036
                    )
                    flat_panel((u, -0.099, 1.296), 0.264, 0.065, 0.038, 0.023, IVORY)
                box((x, -0.017, 1.093), (0.966, 0.143, 0.101), LEAD, 0.017)
            ribs((-3.118, -0.003, 1.374), 4, 0.079, 0.545, 0.041, navy)
        sign_face((1.347 * s, 0.744, 2.021), 1.368, 0.325, navy, (s, 0, 0))
        lens((s * 0.922, 5.066, 1.622), 0.164, STOP, Y)
        glazing((s * 0.907, 5.044, 2.787), 0.387, 0.81, navy, axis=Y)
    # Hollow black inter-car bellows and recessed glazed service door.
    with face_plate((0, 5.056, 2.203), Y):
        flat_panel(O, 1.164, 2.147, 0.064, 0.138, LEAD)
        glazing((0, -0.037, 0.433), 0.839, 0.83, PALE)
        for j in range(5):
            gasket((0, -0.042 - 0.108 * j, 0), 1.227, 2.169, 0.137, 0.081, SEAM, k=8)
        gasket((0, -0.504, 0), 1.219, 2.161, 0.141, 0.077, IRON, k=8)
    for y in (-1.105, 2.813):
        box((0, y, 3.898), (1.414, 1.487, 0.199), PALE, 0.073, k=2)
        for x in (-0.318, 0.318):
            cyl((x, y, 4.009), 0.299, 0.055, IRON, n=16)
            for r in (0.095, 0.174, 0.241):
                ring((x, y, 4.031), r, 0.017, WORN, Z, n=16, k=5)
            cyl((x, y, 4.029), 0.023, 0.559, WORN, Y, n=8)
    contact((0, 0.708, 2.395), (2.643, 8.915, 2.683))
    contact((0, -4.141, 1.707), (2.41, 1.917, 1.331))
    contact((0, -4.019, 2.831), (2.429, 0.893, 1.119))
    checked("FrontAxle0", "RearAxle0")


def stock_car12():
    edit(
        "Let light through the stock car. Put slatted sliding gates on running guides, open a clear sill onto a hay-strewn floor and fit the roof trusses, feed troughs and a milk-cooperative mark."
    )
    l = 7.33
    d = chassis(l, DARK_RED, paired=False)
    pine = ["Ba44d32", "Bb25a33", "Bc7683b", "B954329"]
    wood = "Bac4e32"
    steel = "M393742"
    for x in row(10, 0.231):
        box((x, 0, 1.092), (0.228, 7.143, 0.064), TEAK, 0.011)
    for s in sides:
        y = s * 3.49
        for i, z in enumerate(row(11, 0.211)):
            if i < 7:
                box((0, y, z + 2.275), (2.434, 0.091, 0.213), pine[i % 4], 0.012)
            else:
                box((0, y, z + 2.275), (2.434, 0.095, 0.144), pine[(i + 1) % 4], 0.014)
        for t in (-1, 0, 1):
            box((t * 1.145, y + s * 0.058, 2.299), (0.129, 0.103, 2.488), steel, 0.016)
        for t in sides:
            beam(
                (t * 1.103, y + s * 0.054, 1.182),
                (0, y + s * 0.054, 2.541),
                0.102,
                steel,
                0.014,
            )
        # A trough at each short end. The middle bay remains clear.
        box((0, s * 3.095, 1.273), (2.173, 0.59, 0.317), TEAK, 0.038)
        for j, x in enumerate(row(8, 0.251)):
            oval_form(
                (x, s * 3.098, 1.41),
                (0.192, 0.273, 0.099 + 0.029 * sin(j * 2.413)),
                ["b59544", "d5ac4f", "bb8c46"][j % 3],
                q=0.811,
                n=8,
                m=5,
            )
        for t in sides:
            box((0, s * 3.095 + t * 0.31, 1.422), (2.176, 0.055, 0.307), OAK, 0.009)
        for x in row(6, 0.404):
            beam((x, s * 3.387, 1.578), (x, s * 2.775, 1.573), 0.039, TEAK, 0.006)
        for t in sides:
            for i, z in enumerate(row(11, 0.211)):
                y = t * 2.268
                box(
                    (s * 1.162, y, z + 2.273),
                    (0.097, 2.445, 0.153 if i > 5 else 0.214),
                    pine[(i + 1 + t) % 4],
                    0.012,
                )
            for y in (1.067, 2.191, 3.447):
                box((s * 1.223, t * y, 2.299), (0.102, 0.111, 2.494), steel, 0.013)
                rivets(
                    (s * 1.271, t * y, 1.214),
                    (s * 1.271, t * y, 3.199),
                    4,
                    0.022,
                    X,
                    WORN,
                )
            for a, b in ((1.087, 2.172), (2.21, 3.427)):
                if t == s and a > 2:
                    continue
                beam(
                    (s * 1.236, t * a, 1.159),
                    (s * 1.236, t * b, 2.285),
                    0.068,
                    steel,
                    0.008,
                )
        # Top and bottom bars span the door aperture.
        box((s * 1.224, 0, 3.463), (0.133, 7.151, 0.171), steel, 0.019)
        box((s * 1.321, 0, 3.384), (0.148, 6.836, 0.06), GILT, 0.017)
        box((s * 1.327, 0, 1.077), (0.171, 6.384, 0.064), IRON, 0.013)
        with face_plate((s * 1.223, s * 2.815, 1.903), (s, 0, 0)):
            sign_face(O, 1.09, 0.357, pine[0])
        # Offset from angle iron and notches at the stops.
        key = "Slider" + str((s + 1) // 2)
        x = s * 1.359
        with part(key, (x, 0, 2.236)):
            for i, z in enumerate(row(10, 0.227)):
                box(
                    (x, 0, 2.249 + z),
                    (0.088, 2.027, 0.145 if i > 5 else 0.221),
                    pine[(i + 2) % 4],
                    0.01,
                )
            for z in (1.154, 3.288):
                box((x + s * 0.058, 0, z), (0.081, 2.048, 0.049), DARK_RED, 0.01)
            for t in sides:
                box(
                    (x + s * 0.049, t * 0.968, 2.236), (0.094, 0.135, 2.196), RED, 0.014
                )
                box((x + t * 0.042, 0, 2.434), (0.061, 2.044, 0.089), steel, 0.009)
                for z in (1.232, 3.203):
                    bolt((x + s * 0.104, t * 0.968, z), 0.048, X, GILT)
            beam(
                (s * 1.409, -0.941, 1.218), (s * 1.409, 0.946, 3.141), 0.103, OAK, 0.013
            )
            tube(
                [
                    (s * 1.424, -0.945, 1.812),
                    (s * 1.51, -0.945, 1.841),
                    (s * 1.51, -0.945, 2.168),
                    (s * 1.424, -0.945, 2.21),
                ],
                0.033,
                GILT,
                n=8,
            )
        motion(key, "z", [-2.09, 2.09], "slide")
        cycle(key, "swing", 1, 0, s * 2.09)
        checked(key)
        contact((x, 0, 2.235), (0.143, 2.051, 2.195), key)
        contact((0, s * 2.31, 2.221), (2.511, 2.506, 2.444))
    for y in [-2.776, 0, 2.776]:
        box((0, y, 3.447), (2.441, 0.121, 0.135), LEAD, 0.026)
    roof12((0, 0, 3.49), 2.773, 7.318, 0.281, IRON, 6)
    plain_print("DAIRY", DARK_RED, IVORY, IVORY, width=266, height=86)
    contact((0, 0, 3.572), (2.706, 7.17, 0.429))
    checked("FrontAxle0", "RearAxle0")


def hopper12():
    edit(
        "Form a sloped steel bin around a faceted heap of ballast. Add channel ribs under a rolled lip, a geared brake wheel, small discharge doors, and a quarry stencil tucked between the braces."
    )
    l = 6.578
    steel = "M536872"
    rib = "M828c94"
    d = chassis(l, steel, paired=False, buffer=LEAD)
    press(
        O,
        [
            (1.026, 1.544, 4.616, 0.086),
            (2.913, 2.726, 6.042, 0.068),
            (3.038, 2.732, 6.057, 0.07),
            (3.036, 2.523, 5.865, 0.067),
            (1.079, 1.471, 4.532, 0.048),
        ],
        steel,
        n=2,
        closed=True,
    )
    press(
        O,
        [
            (2.941, 2.771, 6.141, 0.074),
            (2.963, 2.841, 6.172, 0.092),
            (3.047, 2.845, 6.176, 0.095),
            (3.079, 2.773, 6.128, 0.081),
            (3.076, 2.504, 5.846, 0.049),
            (3.023, 2.514, 5.841, 0.043),
        ],
        rib,
        n=3,
        closed=True,
    )
    for s in sides:
        for i, y in enumerate(row(6, 1.182)):
            a = (s * 0.782, y * 0.746, 1.079)
            b = (s * 1.377, y, 2.967)
            beam(a, b, 0.103, rib, 0.011)
            bolt((s * 0.814, y * 0.746, 1.124), 0.049, X, IRON)
            if i in (0, 5):
                beam(
                    (s * 1.169, y * 1.026, 1.023),
                    (s * 1.217, y * 0.946, 2.562),
                    0.12,
                    LEAD,
                    0.019,
                )
        for t in sides:
            beam(
                (t * 0.551, s * 2.308, 1.079),
                (t * 0.984, s * 3.018, 2.967),
                0.091,
                LEAD,
                0.014,
            )
            # Outer chute plates and hand catches.
            pos = (s * 0.971, t * 1.165, 1.551)
            with face_plate(pos, (s, 0, 0)), at(rot=(0.303, 0, 0)):
                flat_panel(O, 0.811, 0.779, 0.11, 0.065, IRON)
                flat_panel((0, -0.059, 0), 0.676, 0.631, 0.071, 0.062, rib)
                for u in sides:
                    cyl((u * 0.222, -0.112, 0.295), 0.062, 0.215, GILT, X, n=10)
                tube(
                    [
                        (-0.184, -0.08, -0.166),
                        (-0.158, -0.151, -0.166),
                        (0.158, -0.151, -0.166),
                        (0.183, -0.088, -0.166),
                    ],
                    0.03,
                    ANVIL,
                    n=8,
                )
        with face_plate((1.199 * s, 0.0, 2.348), (s, 0, 0)), at(rot=(0.303, 0, 0)):
            sign_face(O, 0.964, 0.527, steel)
        with face_plate((1.199 * s, s * 2.348, 2.358), (s, 0, 0)), at(
            rot=(0.303, 0, 0)
        ):
            digits((0, -0.009, 0), "54", 0.321, IVORY)
        box((s * 0.99, 0, 1.137), (0.294, 3.717, 0.163), IRON, 0.019)
    # Brake shaft passes through an end-frame bearing.
    y = -3.229
    box((-0.326, -2.991, 1.532), (0.122, 0.113, 0.931), steel, 0.018)
    disk((-0.326, -2.892, 1.904), 0.072, 0.493, WORN, n=10)
    with part("BrakeWheel", (-0.326, y, 1.904)):
        handwheel12((-0.326, y, 1.904), 0.358, F, OCHRE)
    motion("BrakeWheel", "z", [0, 540])
    cycle("BrakeWheel")
    checked("BrakeWheel")
    # Graded chippings. Underfill reaches up to each exposed rock.
    box((0, 0, 2.721), (2.233, 5.435, 0.311), "Q756c6a", 0.085)
    for i, x in enumerate(row(7, 0.296)):
        for j, y in enumerate(row(17, 0.306)):
            k = i * 31 + j * 7
            z = 2.832 + 0.247 * cos(1.537 * x) * cos(0.569 * y) + 0.055 * sin(k * 0.913)
            c = ("Q726c72", "Q716879", "Q938586", "Q9b8d87", "Q726a65")[k % 5]
            chip12(
                (x + 0.053 * cos(k), y + 0.056 * sin(k), z),
                (
                    0.23 + 0.039 * cos(k * 1.63),
                    0.281 + 0.041 * sin(k * 1.781),
                    0.26 + 0.05 * cos(k * 0.541),
                ),
                k,
                c,
                n=5,
                rot=(0.204 * cos(k), 0.376 * sin(k), k * 0.771),
            )
    art = Print(steel[-6:], 224, 126)
    art.fill(IVORY, [(6, 11), (38, 91), (58, 45), (73, 76), (95, 11)])
    art.fill(
        steel[-6:],
        [
            (26, 44),
            (41, 74),
            (57, 25),
            (74, 57),
            (86, 26),
            (75, 36),
            (56, 11),
            (38, 51),
        ],
    )
    contact((0, 0, 1.683), (2.046, 5.067, 1.355))
    contact((0, 0, 2.633), (2.739, 5.937, 0.923))
    checked("FrontAxle0", "RearAxle0")


def tank_car12():
    edit(
        "Round the ends of the refinery tank, strap it into two curved saddles and give it an enamel oil drop. Hinge a real filler cover away from the walkway and cage, and carry the outlet handwheel below."
    )
    l = 8.783
    c = "315879"
    d = chassis(l, c, buffer=LEAD)
    z = 2.304
    r = 1.148
    # Soft-rolled pressure vessel, with a cream belt at barrel level.
    profile = [
        (-4.125, 0.138),
        (-4.089, 0.414),
        (-4.01, 0.666),
        (-3.881, 0.898),
        (-3.718, 1.033),
        (-3.512, 1.126),
        (-3.311, r),
    ]
    body = profile + [(-y, w) for y, w in profile[::-1]]
    barrel([(y, w, w, z) for y, w in body], c, n=36, q=1.0)
    for s in sides:
        for y in [1.225, 3.138]:
            lathe(
                (0, y * s, z),
                [
                    (1.12, -0.071),
                    (1.157, -0.064),
                    (1.163, -0.051),
                    (1.163, 0.051),
                    (1.157, 0.064),
                    (1.12, 0.071),
                ],
                PALE,
                34,
                axis=Y,
                closed=True,
            )
        # Steel saddles touch along a 112 degree arc.
        y = s * 2.361
        with at((0, y, z)):
            path = [
                (1.172 * sin(a), 0, -1.172 * cos(a))
                for a in [-0.987 + 1.974 * i / 18 for i in range(19)]
            ]
            strip(path, 0.567, 0.148, IRON, Y)
            poly(
                [
                    (-0.998, -1.267),
                    (0.998, -1.267),
                    (0.982, -0.681),
                    (0.071, -1.162),
                    (-0.073, -1.162),
                    (-0.982, -0.681),
                ],
                0,
                0.455,
                LEAD,
                F,
            )
            box((0, 0, -1.208), (2.171, 0.808, 0.124), LEAD, 0.027)
        # Bypass the middle ladders with the refinery emblem on both ends.
        with face_plate((s * 1.142, 0, z), (s, 0, 0)):
            box(O, (6.717, 0.064, 0.193), IVORY, 0.031)
            sign_face((-2.186, -0.058, 0), 1.269, 0.906, c, r=0.212, t=0.098)
            flat_panel((2.238, -0.057, -0.452), 0.918, 0.368, 0.177, 0.067, IVORY)
            digits((2.238, -0.152, -0.452), "805", 0.214, navy12)
        ladder12((s * 1.261, 0.0, 2.339), 0.534, 2.521, 9, axis=(s, 0, 0))
        for t in sides:
            x = t * 0.278
            tube(
                [
                    (s * 1.259, x, 3.509),
                    (s * 1.26, x, 4.096),
                    (s * 1.178, x, 4.173),
                    (s * 0.959, x, 4.173),
                    (s * 0.931, x, 3.459),
                ],
                0.034,
                PALE,
                n=9,
            )
            cyl((s * 0.327, t * 0.908, 3.411), 0.069, 0.223, LEAD, n=10)
        # Crosswalk runs across the top and meets both ladders.
        box((s * 0.951, 0.0, 3.348), (0.627, 1.101, 0.115), IRON, 0.029)
        for gj in row(5, 0.204):
            box((s * 0.946, gj, 3.408), (0.612, 0.102, 0.027), WORN, 0.011)
        box((0, s * 0.837, 3.475), (1.842, 0.545, 0.084), IRON, 0.019)
        guard12(
            [(x, s * 1.031) for x in (-0.789, 0.017, 0.789)], 3.496, 0.615, WORN, 0.03
        )
    # Hinged lid. Barrel ends stop below the lip, leaving the filler bore open.
    lathe(
        (0, 0, 3.321),
        [
            (0.344, 0.017),
            (0.502, 0.032),
            (0.496, 0.373),
            (0.526, 0.395),
            (0.521, 0.457),
            (0.36, 0.461),
        ],
        LEAD,
        n=22,
        closed=True,
    )
    cyl((0, 0, 3.488), 0.376, 0.027, SEAM, n=20)
    pivot = (0, 0.646, 3.843)
    spindle(pivot, 0.055, 0.527, GILT)
    for x in (-0.193, 0.193):
        box((x, 0.537, 3.729), (0.087, 0.306, 0.088), LEAD, 0.015)
        box((x, 0.643, 3.797), (0.078, 0.095, 0.158), LEAD, 0.016)
    with part("Filler", pivot):
        bearing12(pivot, 0.081, 0.21, IRON, X, 0.731)
        box((0, 0.522, 3.86), (0.189, 0.126, 0.07), RED, 0.018)
        turned(
            (0, 0, 3.805),
            [
                (0.509, 0.0),
                (0.531, 0.026),
                (0.521, 0.069),
                (0.452, 0.111),
                (0.226, 0.154),
            ],
            LACQUER,
            24,
        )
        tube(
            [
                (-0.186, 0, 3.929),
                (-0.141, 0, 4.041),
                (0.141, 0, 4.041),
                (0.186, 0, 3.929),
            ],
            0.038,
            ANVIL,
            n=8,
        )
    motion("Filler", "x", [-91, 0])
    cycle("Filler", "swing", 1, 0, -91)
    # Relief handwheel on the rear endplate.
    disk((0.012, 4.182, z), 0.113, 0.377, LEAD, n=12)
    handwheel12((0.012, 4.408, z), 0.267, Y, OCHRE)
    # Inset warning label contains no external fonts or artwork.
    art = Print(c, 240, 176)
    art.rect(IVORY, 50, 50, 97, 95, 19)
    art.fill(OCHRE, [(20, 41), (35, 62), (49, 91), (66, 62), (80, 40)])
    art.disk(OCHRE, 50, 41, 30, 31)
    art.fill(c, [(33, 40), (49, 77), (67, 39)])
    art.disk(c, 50, 39, 17, 22)
    art.line(IVORY, 3, (39, 32), (41, 27), (46, 24))
    contact((0, 0, z), (2.197, 7.161, 1.86))
    contact((0, 0, z), (1.261, 8.051, 2.178))
    contact((0, 0, 3.643), (1.921, 2.098, 0.489))
    checked("FrontAxle0", "RearAxle0", "Filler")


navy12 = "194564"


def timber12():
    edit(
        "Stack three ranks of irregular cedar. Cut growth rings into the end grain, notch the stanchion sockets and run two plated tension straps all the way down to ratchets on the frame."
    )
    l = 8.174
    d = chassis(l, TEAK, buffer=DARK_RED)
    for x in row(8, 0.307):
        box((x, 0, 1.109), (0.302, 7.889, 0.085), OAK, 0.013)
    for y in row(4, 2.215):
        box((0, y, 1.231), (2.489, 0.203, 0.178), TEAK, 0.025)
        for s in sides:
            box((1.183 * s, y, 2.214), (0.129, 0.171, 2.323), IRON, 0.02)
            box((1.181 * s, y, 3.172), (0.141, 0.186, 0.256), OCHRE, 0.009)
            box((s * 1.179, y, 1.176), (0.233, 0.276, 0.409), LEAD, 0.034)
            bolt((s * 1.297, y, 1.178), 0.062, X, PALE)
    k = 0
    for i in range(3):
        for x in row(3 - i, 0.707):
            cedar12(
                (x, 0.082 * sin(4.731 * k + 0.176), 1.658 + 0.613 * i),
                7.551 + 0.254 * cos(5.221 * k + 0.357),
                0.358,
                k,
                ["K603a2e", "K784534", "K674332", "K914938", "K774337", "K854637"][k],
            )
            k += 1
    for y in [-2.029, 2.029]:
        path = [
            (1.261, y, 1.071),
            (1.049, y, 1.848),
            (0.329, y, 3.072),
            (0.242, y, 3.168),
            (0.13, y, 3.23),
            (0, y, 3.266),
        ]
        webbing([(-x, q, z) for x, q, z in path] + path[-2::-1], 0.155, LACQUER)
        for s in sides:
            box((s * 1.226, y, 1.205), (0.173, 0.261, 0.329), IRON, 0.032)
            cyl((s * 1.279, y, 1.206), 0.071, 0.289, GILT, Y, n=12)
            stick((s * 1.306, y, 1.186), (s * 1.364, y, 1.541), 0.042, WORN, n=10)
            bolt((s * 1.381, y, 1.542), 0.057, X, RED)
    contact((0, 0, 1.641), (2.347, 7.737, 1.113))
    contact((0, 0, 2.368), (1.515, 7.657, 0.739))
    contact((0, 0, 2.879), (0.672, 7.519, 0.683))
    checked("FrontAxle0", "RearAxle0")


def gangway12(y, s, c):
    with face_plate((0, y, 2.182), (0, s, 0)):
        flat_panel(O, 1.047, 2.074, 0.066, 0.154, c)
        glazing((0, -0.042, 0.308), 0.867, 1.076, LEAD, r=0.095, g=WindCab)
        for i in range(4):
            gasket(
                (0, -0.022 - 0.124 * i, 0), 1.176, 2.156, 0.127, 0.078, SEAM, n=3, k=7
            )
        gasket((0, -0.461, 0), 1.197, 2.181, 0.125, 0.079, LEAD, n=3, k=7)
        box((0, -0.28, -1.048), (1.153, 0.536, 0.065), PALE, 0.014)


def alpine12():
    edit(
        "Build a panoramic alpine coach around a glazed clerestory. Use a twin belt-line and separate green and honey panels, then add vestibule treads, etched mountain badges and paired bellows to meet the express."
    )
    l = 10.863
    green = "0a5446"
    light = "f4ce7d"
    yellow = "c87832"
    d = chassis(l, green, buffer=PINE)
    # Recessed vestibules at both ends.
    box((0, 0, 2.232), (2.549, 8.467, 2.337), green, 0.081, k=2)
    box((0, 0, 2.32), (2.568, 8.491, 0.13), GILT, 0.031)
    box((0, 0, 2.879), (2.535, 8.415, 1.052), light, 0.067)
    for s in sides:
        box((0, s * 4.649, 2.232), (2.444, 1.142, 2.339), green, 0.084, k=2)
        gangway12(s * 5.214, s, TEAK)
        for t in sides:
            axis = (t, 0, 0)
            glazing(
                (t * 0.893, s * 5.207, 2.686),
                0.398,
                0.771,
                IVORY,
                0.084,
                axis=(0, s, 0),
            )
            lens((t * 0.924, s * 5.196, 1.626), 0.126, STOP, (0, s, 0))
            y = s * 4.676
            # Recessed door with a proper jamb and moulded foot rail.
            with face_plate((t * 1.207, y, 2.194), axis):
                flat_panel(O, 0.974, 2.326, 0.056, 0.071, yellow)
                gasket((0, -0.026, 0), 0.938, 2.242, 0.062, 0.029, TEAK)
                glazing((0, -0.024, 0.524), 0.763, 1.038, GILT, 0.096)
                for x in (-0.18, 0.18):
                    flat_panel(
                        (x, -0.035, -0.631), 0.301, 0.671, 0.046, 0.063, "a7592a"
                    )
                    flat_panel((x, -0.059, -0.631), 0.217, 0.584, 0.026, 0.048, yellow)
                disk((0.299, -0.051, -0.096), 0.067, 0.072, IRON, n=13)
                cyl((0.21, -0.095, -0.096), 0.027, 0.217, GILT, X, n=9)
            steps12(t, y, 0.883)
            box((t * 1.222, s * 4.103, 2.376), (0.162, 0.143, 2.011), green, 0.037)
        with face_plate((s * 1.263, 0, 2.674), (s, 0, 0)):
            box((0, -0.018, -0.542), (8.303, 0.039, 0.101), light, 0.014)
            box((0, -0.016, -1.423), (8.253, 0.039, 0.088), GILT, 0.017)
            box((0, -0.018, 0.67), (8.29, 0.051, 0.077), IVORY, 0.012)
            for i, x in enumerate(row(8, 0.999)):
                glazing(
                    (x, -0.018, 0.167),
                    0.941,
                    0.921,
                    green,
                    0.088,
                    ["215469", "30596a", "265265"][i % 3],
                    bar=True,
                )
                if i not in [3, 4]:
                    gasket(
                        (x, -0.011, -0.964), 0.908, 0.597, 0.068, 0.019, PINE, n=2, k=6
                    )
                if i in [1, 6]:
                    for a, b in circle(6):
                        ell(
                            (x + a * 0.109, -0.039, -0.949 + b * 0.109),
                            (0.047, 0.033, 0.047),
                            IVORY,
                            n=7,
                            m=4,
                        )
                    disk((x, -0.05, -0.949), 0.073, 0.065, OCHRE, n=12)
            sign_face((0, -0.026, -0.957), 2.048, 0.568, GILT, r=0.125, t=0.088)
    art = plain_print(
        "ALPINE", green, IVORY, light, h=49, text_w=69, width=316, height=88, t=1.832
    )
    for x in (9, 91):
        art.disk(light, x, 50, 2.2, 8)
    roof12((0, 0, 3.361), 2.766, 10.666, 0.209, IRON, 0)
    box((0, 0, 3.693), (1.413, 8.357, 0.413), green, 0.099)
    for s in sides:
        for y in row(8, 1.01):
            with face_plate((s * 0.705, y, 3.727), (s, 0, 0)):
                flat_panel(O, 0.884, 0.228, 0.046, 0.069, light)
                flat_panel((0, -0.028, 0), 0.808, 0.144, 0.019, 0.048, WIND)
    roof12((0, 0, 3.85), 1.573, 8.583, 0.154, LEAD, 7)
    contact((0, 0, 2.274), (2.576, 10.444, 2.497))
    contact((0, 0, 3.677), (1.49, 8.361, 0.676))
    checked("FrontAxle0", "RearAxle0")


def caboose12():
    edit(
        "Pull the caboose sides back from open balconies. Add a lookout with a curved visor, exterior ladder, spoked brake and stovepipe, and swing a caged red lantern from the rear overhang."
    )
    l = 6.433
    d = chassis(l, RED, paired=False, buffer=DARK_RED)
    box((0, 0, 2.233), (2.362, 4.876, 2.329), DARK_RED, 0.071)
    for s in sides:
        y = s * 2.433
        axis = (0, s, 0)
        for t in sides:
            x = t * 1.198
            box((x, s * 2.391, 2.263), (0.173, 0.135, 2.437), DARK_RED, 0.023)
        for j, x in enumerate(row(13, 0.175)):
            box(
                (x, y, 2.253),
                (0.174, 0.053, 2.336),
                [RED, "b32c1e", "b92e24", "ae281c"][j % 4],
                0.007,
            )
        with face_plate((0, y, 2.168), axis):
            flat_panel((0, -0.029, 0), 0.974, 2.262, 0.092, 0.052, TEAK)
            flat_panel((0, -0.076, 0), 0.853, 2.149, 0.061, 0.044, OAK)
            glazing((0, -0.098, 0.465), 0.69, 0.927, IVORY, 0.039, g=WindCab)
            disk((0.332, -0.109, -0.183), 0.064, 0.071, GILT, n=12)
            for x in [-0.19, 0.19]:
                gasket((x, -0.106, -0.621), 0.32, 0.699, 0.024, 0.012, TEAK)
        guard12(
            [(x, s * 3.156) for x in (-1.19, -0.367, 0.367, 1.19)],
            1.046,
            0.868,
            LEAD,
            0.035,
        )
        box((0, s * 2.788, 1.063), (2.43, 0.609, 0.086), TEAK, 0.012)
        for t in sides:
            steps12(t, s * 2.807, 0.556)
            for u in sides:
                cyl((t * 1.19, s * 2.807 + u * 0.2836, 1.174), 0.035, 0.288, LEAD, n=8)
        with face_plate((s * 1.18, 0, 2.281), (s, 0, 0)):
            for i, z in enumerate(row(12, 0.196)):
                box(
                    (0, -0.014, z),
                    (4.741, 0.061, 0.193),
                    ["b23723", "bc3521", "c63a26", "b62e19"][i % 4],
                    0.013,
                )
            for x in row(4, 1.149):
                box((x, -0.054, 0), (0.101, 0.099, 2.341), DARK_RED, 0.013)
            for x in row(3, 1.153):
                glazing((x, -0.069, 0.32), 0.86, 0.987, IVORY, 0.077, WindCab, bar=True)
                box((x, -0.089, -0.188), (0.978, 0.159, 0.08), IVORY, 0.018)
            sign_face((0, -0.064, -0.72), 1.046, 0.472, DARK_RED)
        ladder12((0.931 * s, y + s * 0.21, 2.523), 0.424, 2.737, 11, axis=axis)
    roof12((0, 0, 3.388), 2.711, 5.312, 0.232, IRON)
    # Forward stove chimney clear of the central lookout cupola.
    stovepipe(-0.689, -1.781, 3.517, 0.938)
    box((0, 0.51, 4.022), (2.156, 1.702, 1.018), RED, 0.077, k=2)
    for s in sides:
        for t in sides:
            glazing(
                (s * 0.476, 0.51 + t * 0.837, 4.121),
                0.842,
                0.577,
                IVORY,
                0.061,
                axis=(0, t, 0),
            )
            glazing(
                (s * 1.07, 0.51 + t * 0.349, 4.121),
                0.664,
                0.577,
                IVORY,
                0.061,
                axis=(s, 0, 0),
            )
        lens((s * 0.908, 1.351, 3.851), 0.102, STOP, Y)
    roof12((0, 0.51, 4.484), 2.452, 1.922, 0.226, LEAD)
    # Hand brake tucked into the leading platform.
    cyl((0.711, -2.783, 1.567), 0.042, 1.116, LEAD, n=11)
    handwheel12((0.711, -2.783, 2.132), 0.247, Z, AMBER)
    # Hanging red tail lamp to the left of the rear door.
    p = (-0.758, 2.719, 3.177)
    tube([(-0.758, 2.34, 3.177), (-0.758, 2.735, 3.177)], 0.031, IRON, n=9)
    disk((-0.758, 2.715, 3.177), 0.056, 0.081, GILT, n=14)
    disk((-0.758, 2.78, 3.177), 0.074, 0.027, LEAD, n=14)
    with part("Lantern", p):
        ring(p, 0.084, 0.018, GILT, Y, n=13, k=6)
        with at(p):
            cyl((0, 0, -0.426), 0.112, 0.383, STOP, n=14)
            for z in (-0.582, -0.252):
                cyl((0, 0, z), 0.157, 0.087, LEAD, n=14)
            for x, y in circle(5):
                cyl((x * 0.136, y * 0.136, -0.421), 0.012, 0.359, GILT, n=7)
            turned(
                (0, 0, -0.224),
                [(0.156, 0), (0.137, 0.034), (0.07, 0.083), (0.062, 0.141)],
                IRON,
                n=15,
            )
            signal("Tail", (0, 0.214, -0.391), "ff3424", 0.803, 2.11)
    motion("Lantern", "z", [-18, 18])
    cycle("Lantern", "swing", 2)
    checked("Lantern")
    plain_print("BRAKE", DARK_RED, IVORY, GILT, width=226, height=108, t=1.13)
    contact((0, 0, 2.322), (2.522, 5.115, 2.544))
    contact((0, 0.502, 4.073), (2.302, 1.779, 1.064))
    checked("FrontAxle0", "RearAxle0")


def handcar12():
    from lifting import ram_between

    edit(
        "Reframe the handcar at rail gauge with spoked wheels. Open the underframe, set the beam between bearing cheeks, turn two pairs of wooden grips and keep a pressure rod attached through every pump stroke."
    )
    r = 0.211
    for s, name in zip(sides, ("FrontAxle", "BackAxle")):
        y = s * 0.721
        twin_axle(name, y, r, RED, 7)
        box((s * 0.524, 0, 0.379), (0.116, 2.161, 0.171), TEAK, 0.014)
        box((0, s * 1.064, 0.408), (1.53, 0.147, 0.128), DARK_RED, 0.016)
        box((0, s * 0.394, 0.385), (1.107, 0.064, 0.12), IRON, 0.017)
        for t in sides:
            bearing12((t * 0.519, y, r), 0.115, 0.142, IRON, X, 0.426, n=13)
            box((t * 0.532, y, 0.341), (0.151, 0.191, 0.103), LEAD, 0.012)
            with reopen(name):
                spindle((t * 0.868, y, r), 0.061, 0.089, IRON)
                bolt((t * 0.914, y, r), 0.047, X, GILT)
    for j, y in enumerate(row(14, 0.164)):
        box(
            (0, y, 0.501),
            (1.667, 0.161, 0.089),
            ["Bbf743d", "Bda9157", "Bcc824c"][j % 3],
            0.012,
        )
        for s in sides:
            bolt((s * 0.601, y, 0.548), 0.02, Z, WORN)
    # Raised triangular fulcrum on two brass-bushed bearings.
    z = 1.311
    for s in sides:
        x = 0.196 * s
        for t in sides:
            box((x, t * 0.323, 0.572), (0.196, 0.239, 0.059), LEAD, 0.019)
            beam(
                (x, t * 0.337, 0.586),
                (x, t * 0.036, 1.256),
                (0.073, 0.083),
                PINE,
                0.017,
            )
            for u in sides:
                bolt((x + 0.063 * u, t * 0.388, 0.605), 0.019, Z, PALE)
        bearing12((x, 0, z), 0.108, 0.12, PINE, X, 0.475)
    spindle((0, 0, z), 0.047, 0.562, GILT)
    for s in sides:
        spindle((s * 0.269, 0, z), 0.079, 0.033, IRON)
    with part("Pump", (0, 0, z)):
        bearing12((0, 0, z), 0.135, 0.218, RED, X, 0.404)
        for s in sides:
            beam((0, 0.079 * s, z), (0.0, 1.037 * s, z), (0.113, 0.118), RED, 0.024)
            spindle((0, 1.033 * s, z), 0.048, 1.329, LEAD)
            for t in sides:
                with at((t * 0.531, 1.033 * s, z), rot=SIDE, scale=(1, 1, t)):
                    turned(
                        O,
                        [
                            (0.054, -0.188),
                            (0.078, -0.176),
                            (0.074, -0.126),
                            (0.069, 0.087),
                            (0.078, 0.148),
                            (0.076, 0.178),
                            (0.041, 0.194),
                        ],
                        OAK,
                        n=14,
                    )
                    cyl((0, 0, -0.162), 0.081, 0.031, GILT, n=12)
                    bolt((0, 0, 0.195), 0.035, Z, IRON)
    motion("Pump", "x", [-27, 14])
    cycle("Pump", "swing", 1.5)
    ram_between("Pump", (0, -0.369, 0.644), (0, -0.296, 1.279), "Pump", 0.052, RED)
    box((0, -0.372, 0.561), (0.236, 0.178, 0.032), LEAD, 0.009)
    for s in sides:
        bearing12((s * 0.085, -0.369, 0.644), 0.041, 0.025, IRON, X, 0.738, n=14)
        box((s * 0.085, -0.369, 0.591), (0.024, 0.067, 0.043), IRON, 0.005)
    linked("FrontAxle", BackAxle=1.0)
    cycle("FrontAxle", "roll", 1, 0, 180 / (P * r))
    note(
        rail_spacing=1.447,
        wheel_radius=r,
        rolling=dict(spin="FrontAxle", bogie=0.721, axles=["FrontAxle", "BackAxle"]),
    )
    contact((0, 0, 0.342), (1.677, 2.238, 0.412))
    contact((0, 0, 1.311), (0.139, 2.071, 0.114), "Pump")
    for s in sides:
        contact((0, s * 1.033, z), (1.401, 0.117, 0.124), "Pump")
    contact((0, 0, 0.897), (0.424, 0.414, 0.675))
    checked("FrontAxle", "BackAxle")
