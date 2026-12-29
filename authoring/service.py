"""Hoists and portable machines. Dimensions reference Bluebell and the 25 street wheel."""

from handtools import *
from haulage import safety_patch
from lifting import ram_between

butter = "ecad34"
old_gold = "b57419"
bay_blue = "356490"
brake = "M596372"
UNDER = 0.42482
PAD_X = 0.377
PAD_Y = 0.57


def fasten(p, r=0.028, axis=Z, c=steel):
    with at(p, axes(axis)):
        cyl(O, r * 1.37, r * 0.24, iron, n=10, b=0)
        cyl((0, 0, r * 0.302), r, r * 0.621, c, b=0.0019, n=6)


def control_box(p, angle=0):
    with at(p, (0, 0, angle)):
        box(O, (0.255, 0.179, 0.492), oil, 0.036)
        flat_panel((0, -0.091, 0), 0.223, 0.449, 0.023, 0.032, cream)
        disk((0, -0.109, -0.123), 0.076, 0.023, toolyellow, n=15)
        disk((0, -0.143, -0.123), 0.055, 0.066, shop_red, n=14)
        for i, (z, c) in enumerate(((0.037, green), (0.147, gun))):
            disk((0, -0.108, z), 0.047, 0.022, rubber, n=12)
            disk((0, -0.124, z), 0.039, 0.023, c, n=12)
            with at((0, -0.137, z), scale=(1, 1, 1 if i else -1)):
                poly(
                    [(-0.022, -0.009), (0, 0.019), (0.022, -0.009)], 0, 0.003, ivory, F
                )
        socket("Switch", (0, -0.173, -0.121))


def truck_pins(ground):
    socket("Vehicle", (0, 0, ground))
    socket("VehicleSeat", (0, 0, ground))


def sleeve(a, b, z, w, h, t, c):
    for s in sides:
        box(((a + b) * 0.5, s * (w - t) * 0.5, z), (b - a, t, h), c, 0.004)
        box(((a + b) * 0.5, 0, z + s * (h - t) * 0.5), (b - a, w - t, t), c, 0.003)


def pickup_arms(z0, s, t, drivers):
    x = s * 1.58
    y = t * 0.22
    suffix = ("L" if s < 0 else "R") + ("1" if t < 0 else "2")
    vec = V((s * PAD_X - x, t * PAD_Y - y, 0))
    dist = vec.length
    a = atan2(vec.y, vec.x)
    key = "Arm_" + suffix
    slide = "Reach_" + suffix
    z = z0 + 0.232
    p = (x, y, z)
    tip = V(p) + vec
    # The two nested slides retract together. At the short stop each shoe
    # fits between the rocker and the post before the arm swings away.
    with part(key, p), at(p, (0, 0, a)):
        cyl(O, 0.099, 0.141, old_gold, n=16)
        cyl((0, 0, 0.091), 0.067, 0.038, gun, n=14)
        fasten((0, 0, 0.111), 0.042)
        sleeve(0.016, 0.451, 0, 0.211, 0.148, 0.013, butter)
        sleeve(0.408, 0.454, 0, 0.218, 0.158, 0.01, oil)
        for i in range(3):
            box(
                (0.305 + i * 0.032, 0, 0.074),
                (0.017, 0.163, 0.004),
                old_gold,
                0.001,
                (0, 0, -0.21),
            )
        with part(slide, (0.406, 0, 0)):
            sleeve(0.377, 0.827, 0, 0.177, 0.114, 0.011, "d58f24")
            sleeve(0.791, 0.829, 0, 0.182, 0.119, 0.008, gun)
            with part("Nose_" + suffix, (dist, 0, 0)):
                box(
                    ((dist + 0.755) * 0.5, 0, 0),
                    (dist - 0.755, 0.146, 0.086),
                    steel,
                    0.007,
                )
                cyl((dist, 0, 0.004), 0.077, 0.101, butter, n=13)
                cyl((dist, 0, 0.085), 0.039, 0.099, steel, n=12)
                for j in range(4):
                    cyl((dist, 0, 0.057 + j * 0.0165), 0.043, 0.007, gun, b=0, n=10)
                lathe(
                    (dist, 0, 0),
                    [(0.04, 0.114), (0.107, 0.139), (0.11, 0.149), (0.11, 0.159)],
                    gun,
                    n=16,
                )
                cyl(
                    (dist, 0, (0.158 + UNDER - 0.232) / 2),
                    0.108,
                    UNDER - 0.232 - 0.158,
                    rubber,
                    n=16,
                )
                socket("Pad_" + suffix, (dist, 0, UNDER - 0.232))
    angle = -s * t * 63
    motion(key, "y", sorted([0, angle]))
    motion(slide, "x", [-0.258, 0], "slide")
    motion("Nose_" + suffix, "x", [-0.258, 0], "slide")
    for k in (slide, "Nose_" + suffix):
        ob = source.model.info["motion"][k]
        ob.update(axis_vector=[cos(a), 0, -sin(a)])
    drivers[slide] = {"Nose_" + suffix: 1}


def two_post():
    edit(
        "Set four rubber pads to the pickup frame and bored out both telescoping stages on each arm. The arms retract and swing away on their own pins. Added limit switches, control station, guides and feet."
    )
    h = 0.692
    socket("Base")
    c = bay_blue
    for s in sides:
        with at(scale=(s, 1, 1)):
            box((1.91, 0, 0.035), (0.62, 0.867, 0.07), iron, 0.009)
            for x in (1.759, 2.136):
                for v in sides:
                    fasten((x, v * 0.357, 0.068), 0.035)
            box((1.953, 0, 1.859), (0.298, 0.437, 3.642), c, 0.033)
            box((1.842, 0, 3.697), (0.526, 0.528, 0.107), engine_blue, 0.022)
            box((1.855, 0, 3.736), (0.408, 0.359, 0.116), c, 0.022)
            box((1.779, 0, 1.867), (0.051, 0.375, 3.568), oil, 0.008)
            for v in sides:
                y = 0.211 * v
                box((1.807, y, 1.875), (0.216, 0.061, 3.553), c, 0.009)
                box((1.701, y, 1.877), (0.032, 0.051, 3.539), steel, 0.004)
                poly(
                    [
                        (1.76, 0.063),
                        (2.059, 0.063),
                        (2.047, 0.51),
                        (1.984, 0.527),
                        (1.837, 0.201),
                    ],
                    -v * 0.265,
                    0.055,
                    engine_blue,
                    F,
                )
                for i in range(3):
                    box(
                        (1.955, v * 0.221, 3.28 + 0.091 * i),
                        (0.227, 0.021, 0.043),
                        cream,
                        0.004,
                    )
                for z in (0.37, 3.42):
                    box((1.799, v * 0.252, z), (0.123, 0.035, 0.176), gun, 0.013)
                    fasten((1.8, v * 0.272, z), 0.023, (0, v, 0))
            tube(
                [
                    (1.998, 0.22, 3.54),
                    (1.998, 0.262, 3.51),
                    (1.998, 0.266, 0.409),
                    (1.947, 0.266, 0.23),
                ],
                0.017,
                rubber,
                n=7,
            )
            cyl((1.733, 0, 1.877), 0.041, 3.561, gun, n=10)
            with at((2.103, 0, 2.687), rot=(0, 0, P / 2)):
                flat_panel(O, 0.284, 0.411, 0.014, 0.039, cream)
                digits((0, -0.009, 0), "2", 0.231, bay_blue)
    control_box((1.946, -0.301, 1.431))
    tube(
        [
            (1.94, -0.274, 1.589),
            (1.941, -0.274, 1.812),
            (1.956, -0.249, 1.891),
            (1.956, -0.181, 1.919),
        ],
        0.022,
        rubber,
        n=7,
    )
    drivers = {}
    with part("Carriage", (0, 0, h)):
        truck_pins(h)
        for s in sides:
            with at(scale=(s, 1, 1)):
                box((1.611, 0, h + 0.692), (0.129, 0.558, 0.633), engine_blue, 0.011)
                for t in sides:
                    box(
                        (1.656, t * 0.211, h + 0.701), (0.049, 0.074, 0.623), gun, 0.008
                    )
                    for z in (h + 0.468, h + 0.925):
                        cyl((1.616, t * 0.211, z), 0.062, 0.131, iron, X, n=14)
                    box((1.583, t * 0.22, h + 0.3925), (0.178, 0.19, 0.046), gun, 0.006)
                box((1.572, 0, h + 0.705), (0.085, 0.587, 0.243), bay_blue, 0.012)
                box((1.521, 0, h + 0.711), (0.058, 0.604, 0.187), rubber, 0.018)
            for t in sides:
                pickup_arms(h, s, t, drivers)
    motion("Carriage", "y", [-0.774, 1.02], "slide")
    note(
        clearance=["Carriage"],
        drive_ratios=drivers,
        ground=0,
        service_lift={"truck": 1, "driver": "Carriage", "lift": h, "park": -0.774},
    )


def cradle():
    edit(
        "Cut slots through the moving scissor rails. Four fixed-length yellow links follow their common shaft. Separate rubber pads hold the chassis above the split deck with the wheels clear."
    )
    length = 1.286
    gap = 0.748
    base = 0.126
    mid = base + gap / 2
    top = base + gap
    ground = top + 0.228 - UNDER
    bars = []
    socket("Base")
    box((0, 0, 0.018), (1.836, 1.638, 0.036), iron, 0.011)
    for s in sides:
        y = s * 0.763
        box((0, y, 0.07), (1.841, 0.101, 0.125), old_gold, 0.012)
        for x in (-0.741, 0.741):
            fasten((x, y, 0.133), 0.029)
        x = 0.731 * s
        box((x, 0, 0.047), (0.348, 1.423, 0.0294), gun, 0.004)
        for xx in (-0.161, 0.161):
            box((x + xx, 0, 0.083), (0.035, 1.403, 0.131), butter, 0.006)
        for y in row(5, 0.284):
            box((x - 0.161 * s, y, 0.151), (0.039, 0.084, 0.007), old_gold, 0.001)
        for t in sides:
            name = ("R" if s > 0 else "L") + ("Outer" if t > 0 else "Inner")
            key = "Bar_" + name
            u = s * (0.731 + 0.061 * t)
            sign = t
            width = sqrt(length**2 - gap**2)
            with part(key, (u, 0, mid)), at((u, 0, mid), (atan2(gap, width * t), 0, 0)):
                with at(rot=SIDE):
                    cutout(
                        list(rim(length + 0.111, 0.116, 0.055, 4)),
                        [oval(0, 0, 0.043, n=20)],
                        0.104,
                        butter if t > 0 else "d88d27",
                    )
                for v in sides:
                    pt = (0, v * length * 0.5, 0)
                    disk(pt, 0.064, 0.115, gun, X, n=22)
                    socket(("Foot_" if v < 0 else "Cap_") + key, pt)
                    for w in sides:
                        disk((w * 0.056, pt[1], 0), 0.033, 0.006, brass, X, n=10)
                        box(
                            (0.053 * w, 0.322 * v, 0),
                            (0.003, 0.351, 0.023),
                            old_gold,
                            0.001,
                        )
            bars.append(dict(key=key, sign=sign))
    with part("Pivot", (0, 0, mid)):
        cyl((0, 0, mid), 0.041, 1.791, steel, X, n=17)
        for s in sides:
            disk((s * 0.883, 0, mid), 0.073, 0.053, gun, X, n=16)
            fasten((s * 0.91, 0, mid), 0.045, (s, 0, 0))
    with part("Platform", (0, 0, top)):
        truck_pins(ground)
        for y in (-0.476, 0.476):
            box((0, y, top + 0.10), (1.924, 0.186, 0.0714), old_gold, 0.008)
        for s in sides:
            x = s * 0.731
            for t in sides:
                box(
                    (x + t * 0.161, 0, top + 0.031),
                    (0.033, 1.409, 0.148),
                    old_gold,
                    0.009,
                )
            box((s * 0.627, 0, top + 0.107), (0.727, 1.473, 0.0854), butter, 0.012)
            for y in row(3, 0.448):
                box((s * 0.732, y, top + 0.158), (0.441, 0.439, 0.034), rubber, 0.011)
                for shift in row(5, 0.081):
                    for v in sides:
                        box(
                            (s * 0.732 + v * 0.096, y + shift, top + 0.174),
                            (0.19, 0.018, 0.008),
                            tire,
                            0.0015,
                            (0, 0, 0.171 * v),
                        )
            for t in sides:
                px = s * PAD_X
                py = t * PAD_Y
                disk((px, py, top + 0.176), 0.104, 0.06, gun, Z, n=15)
                disk((px, py, top + 0.213), 0.101, 0.03, rubber, Z, n=15)
                socket(
                    "Pad_" + ("L" if s < 0 else "R") + ("1" if t < 0 else "2"),
                    (px, py, top + 0.228),
                )
            with at((s * 0.983, -0.27, top + 0.107), (0, 0, s * P / 2)):
                flat_panel(O, 0.287, 0.063, 0.022, 0.011, oil)
                for k in sides:
                    disk((0.093 * k, -0.013, 0), 0.011, 0.005, brass, n=7)
                for j in range(3):
                    box(
                        (0.041 * (j - 1), -0.014, 0),
                        (0.025, 0.007, 0.039),
                        cream,
                        0.001,
                        (0, 0.354, 0),
                    )
    motion("Platform", "y", [-0.441, 0.39], "slide")
    note(
        scissor=dict(
            driver="Platform",
            bars=bars,
            length=length,
            gap=gap,
            axle="Pivot",
            base=base,
        ),
        clearance=["Platform"],
        ground=0,
        service_lift={"truck": 1, "driver": "Platform", "lift": ground},
    )


def steel_roller(x, y, r=0.068, w=0.059):
    p = (x, y, r)
    cyl(p, r, w, tire, X, n=17, b=0.009)
    disk(p, r * 0.707, w + 0.014, gun, X, n=13)
    disk(p, r * 0.415, w + 0.019, brass, X, n=11)
    with at(p):
        for s in sides:
            with at(rot=SIDE):
                poly(
                    [
                        (-r * 0.391, -r * 0.23),
                        (r * 0.316, -r * 0.27),
                        (r * 0.557, r * 0.039),
                        (r * 0.368, r * 1.189),
                        (-r * 0.586, r * 1.189),
                    ],
                    (w / 2 + 0.013) * s,
                    0.016,
                    steel,
                )
            fasten((s * (w * 0.5 + 0.022), 0, 0), r * 0.3, (s, 0, 0))
        disk((0, 0, 1.092 * r), r * 0.91, 0.044, gun, Z, n=10)


def power_sling(p):
    # Engine 57 sits on both crosspieces with all four feet inside the stops.
    with part("Sling", p), at(p):
        socket("Engine")
        for y in [-0.247, 0.247]:
            box((0, y, -0.033), (0.989, 0.161, 0.064), gun, 0.01)
            for x in (-0.483, 0.483):
                cy = 0.017 if x > 0 else -0.017
                box((x, y, -0.011), (0.055, 0.164, 0.092), toolyellow, 0.011)
                stick((x, y, 0.01), (x, y, 0.896), 0.011, iron, n=7)
                for z in [0.061, 0.828]:
                    disk((x, y, z), 0.018, 0.067, steel, Z, n=9)
                fasten((x, y, 0.91), 0.021)
                stick((x, y, 0.917), (0, 0, 1.124), 0.013, steel, n=7)
            box((0, y, 0.885), (1.022, 0.084, 0.063), old_gold, 0.009)
            for x in sides:
                u = x * 0.18
                box((u, y, -0.012), (0.186, 0.144, 0.0236), rubber, 0.004)
        box((0, 0, 0.884), (0.111, 0.587, 0.063), toolyellow, 0.007)
        ring((0, 0, 1.156), 0.046, 0.015, gun, F, 16, 6)
        socket("Eye", (0, 0, 1.198))


def engine_crane():
    edit(
        "Built a pinned folding hoist with a hydraulic barrel, sliding chromed ram, forged hook and level spreader sling. The crossbars fit the straight-three engine mounts."
    )
    col = shop_red
    for s in sides:
        x = 0.641 * s
        box((x, -0.16, 0.207), (0.134, 2.453, 0.121), col, 0.016)
        box((x, -1.385, 0.207), (0.111, 0.023, 0.096), iron, 0.008)
        for y in (-1.247, 0.216, 0.976):
            steel_roller(x, y)
        for y in (-1.081, 0.177, 0.938):
            fasten((x, y, 0.265), 0.025)
        beam((x, 0.423, 0.26), (0.056 * s, 0.833, 0.839), 0.083, col, 0.009)
        box((x, 0.756, 0.256), (0.172, 0.516, 0.131), ox_red, 0.012)
        box((x, 0.516, 0.258), (0.168, 0.067, 0.131), gun, 0.008)
        for v in sides:
            fasten((x, 0.756 + v * 0.163, 0.324), 0.029)
    box((0, 0.851, 0.283), (1.449, 0.225, 0.198), col, 0.017)
    box((0, 0.91, 1.191), (0.226, 0.212, 1.817), col, 0.022)
    box((0, 0.905, 0.431), (0.294, 0.296, 0.151), ox_red, 0.019)
    tube(
        [
            (-0.108, 0.993, 1.276),
            (-0.173, 1.19, 1.271),
            (-0.146, 1.216, 1.271),
            (0.146, 1.216, 1.271),
            (0.173, 1.19, 1.271),
            (0.108, 0.993, 1.276),
        ],
        0.022,
        gun,
        n=9,
    )
    cyl((0, 1.216, 1.271), 0.031, 0.241, rubber, X, n=11)
    with at((0, 1.019, 1.683), rot=(0, 0, P)):
        box(O, (0.194, 0.011, 0.164), toolyellow, 0.006)
        stripes((0, -0.007, 0), 0.168, 0.129, ink, 3)
    for s in sides:
        box((s * 0.122, 0.895, 2.163), (0.059, 0.246, 0.419), col, 0.024)
        disk((s * 0.155, 0.862, 2.243), 0.071, 0.037, gun, X, n=13)
        fasten((s * 0.174, 0.862, 2.243), 0.041, (s, 0, 0))
        box((s * 0.092, 0.756, 0.586), (0.033, 0.239, 0.159), ox_red, 0.012)
    foot = (0, 0.674, 0.597)
    joint = (0, 0.08, 2.148)
    p = (0, 0.862, 2.243)
    tip = (0, -1.02, 2.243)
    with part("Boom", p):
        box((0, 0.139, 2.243), (0.177, 1.639, 0.181), shop_red, 0.022)
        box((0, -0.772, 2.243), (0.123, 0.689, 0.124), gun, 0.014)
        box((0, -0.638, 2.243), (0.196, 0.112, 0.197), ox_red, 0.018)
        disk(p, 0.06, 0.184, brake, X, n=15)
        for s in sides:
            box((s * 0.089, 0.087, 2.133), (0.026, 0.149, 0.181), old_gold, 0.009)
            for y in (-0.74, -0.851, -0.96):
                disk((s * 0.063, y, 2.243), 0.017, 0.008, oil, X, n=10)
            with at((s * 0.089, -0.362, 2.243), rot=(0, 0, s * P / 2)):
                flat_panel(O, 0.352, 0.108, 0.011, 0.018, cream)
                digits((0, -0.008, 0), "500", 0.076, iron)
        fasten((0, -0.49, 2.338), 0.038)
        with part("Chain", tip):
            disk(tip, 0.043, 0.171, iron, X, n=13)
            chain_z = 2.178
            for i in range(4):
                with at((0, -1.02, chain_z - i * 0.044), (0, 0, P / 2 * (i % 2))):
                    gasket(O, 0.044, 0.079, 0.021, 0.009, gun, n=3, k=6)
            disk((0, -1.02, 1.994), 0.042, 0.082, old_gold, Z, n=13)
            arc((0, -1.02, 1.909), 0.055, 0.016, brass, P * 0.456, P * 2.185, X, 15, 7)
            stick((0, -1.013, 1.949), (0, -0.979, 1.908), 0.008, gun, n=6)
            socket("Hook", (0, -1.02, 1.865))
            power_sling((0, -1.02, 0.683))
    ram_between("Jack", foot, joint, "Boom", 0.059, ox_red)
    tube(
        [
            (0.049, 0.633, 0.639),
            (0.159, 0.58, 0.702),
            (0.206, 0.69, 0.766),
            (0.248, 0.969, 1.064),
        ],
        0.018,
        gun,
        n=9,
    )
    stick((0.228, 0.912, 0.998), (0.269, 1.068, 1.179), 0.028, rubber, n=11, bev=0.005)
    motion("Boom", "x", [-21, 15])
    note(counterturn={"Chain": "Boom"}, clearance=["Boom"], ground=0)
    socket("Base")


def floor_jack():
    edit(
        "Gave the trolley jack a dropped nose between two cast cheeks, split pump handle, return springs and a counter-rotating rubber saddle that stays level through the lift."
    )
    h = 0.165
    a = (0, 0.127, h)
    seat = (0, -0.37, 0.275)
    p = (0, 0.382, 0.169)
    for s in sides:
        x = 0.136 * s
        with at(rot=SIDE):
            poly(
                [
                    (-0.482, 0.049),
                    (-0.471, 0.117),
                    (-0.28, 0.142),
                    (0.021, 0.213),
                    (0.109, 0.247),
                    (0.165, 0.247),
                    (0.266, 0.193),
                    (0.436, 0.19),
                    (0.457, 0.137),
                    (0.451, 0.061),
                    (0.342, 0.052),
                    (0.321, 0.038),
                    (-0.391, 0.038),
                ],
                x,
                0.037,
                shop_red,
            )
        for y, z in [(0.127, h), (0.382, 0.169)]:
            disk((x, y, z), 0.044, 0.054, gun, X, n=12)
            fasten((x + s * 0.029, y, z), 0.023, (s, 0, 0))
        disk((0.182 * s, -0.403, 0.068), 0.068, 0.052, gun, X, n=15)
        fasten((0.209 * s, -0.403, 0.068), 0.023, (s, 0, 0))
        disk((0.174 * s, 0.323, 0.056), 0.056, 0.059, tire, X, n=15)
        fasten((0.201 * s, 0.323, 0.056), 0.018, (s, 0, 0))
        with at((s * 0.156, -0.038, 0.112), rot=(0, 0, s * P / 2)):
            flat_panel(O, 0.219, 0.072, 0.009, 0.013, ox_red)
            for j in range(3):
                box(
                    (-0.047 + j * 0.049, -0.006, 0),
                    (0.023, 0.005, 0.047),
                    cream,
                    0.001,
                    (0, -0.349, 0),
                )
        stick((s * 0.099, 0.218, 0.071), (s * 0.099, 0.034, 0.061), 0.011, gun, n=8)
        with at((s * 0.099, 0.206, 0.071), axes((0, -0.184, -0.01))):
            thread(O, 0.013, 10, 0.016, steel, depth=0.003)
    cyl((0, -0.403, 0.068), 0.024, 0.366, iron, X, n=10)
    box((0, -0.243, 0.046), (0.277, 0.109, 0.026), ox_red, 0.005)
    box((0, 0.263, 0.097), (0.268, 0.133, 0.109), ox_red, 0.012)
    box((0, 0.377, 0.067), (0.292, 0.158, 0.048), shop_red, 0.01)
    disk((0, 0.239, 0.15), 0.031, 0.014, brass, Z, n=8)
    with part("Arm", a):
        beam(a, seat, (0.131, 0.089), shop_red, 0.01)
        disk(a, 0.056, 0.217, gun, X, n=13)
        disk(seat, 0.038, 0.154, steel, X, n=13)
        for t in sides:
            beam(
                (0.075 * t, -0.358, 0.255),
                (0.075 * t, 0.112, 0.156),
                (0.016, 0.051),
                ox_red,
                0.005,
            )
        with part("Saddle", seat), at(seat):
            lathe(
                O,
                [
                    (0.032, 0.009),
                    (0.037, 0.035),
                    (0.089, 0.048),
                    (0.09, 0.069),
                    (0.068, 0.072),
                ],
                gun,
                n=16,
            )
            cyl((0, 0, 0.074), 0.078, 0.016, rubber, n=14)
            for j in range(4):
                with at(rot=(0, 0, 0.5 * P * j)):
                    box((0, 0.068, 0.083), (0.045, 0.032, 0.014), rubber, 0.004)
            socket("Pad", (0, 0, 0.09))
    with part("Handle", p):
        disk(p, 0.04, 0.217, iron, X, n=12)
        with at(p, (-0.399, 0, 0)):
            cyl((0, 0, 0.097), 0.041, 0.191, gun, n=13)
            cyl((0, 0, 0.458), 0.024, 0.707, iron, n=12)
            cyl((0, 0, 0.469), 0.026, 0.039, shop_red, n=13)
            cyl((0, 0, 0.858), 0.033, 0.218, rubber, n=15)
            ring((0, 0, 0.762), 0.033, 0.004, shop_red, n=14, k=5)
            socket("Grip", (0, 0, 0.856))
    motion("Arm", "x", [-38, 16])
    motion("Handle", "x", [-47, 15])
    note(counterturn={"Saddle": "Arm"}, clearance=["Arm", "Handle"], ground=0)
    socket("Base")


def tire_changer():
    edit(
        "Sized a rotating rubber seat for the 25 street wheel. Four jaws, treadle bank, steel mast and drop head let an artist stage the machine loaded or empty."
    )
    c = bay_blue
    socket("Base")
    press(
        O,
        [
            (0, 0.82, 0.746, 0.077),
            (0.042, 0.839, 0.764, 0.067),
            (0.117, 0.838, 0.762, 0.066),
            (0.195, 0.744, 0.701, 0.038),
            (0.596, 0.744, 0.701, 0.039),
            (0.631, 0.803, 0.736, 0.057),
            (0.682, 0.804, 0.735, 0.051),
        ],
        c,
    )
    box((0, -0.24, 0.059), (0.762, 0.539, 0.101), oil, 0.014)
    for s in sides:
        x = s * 0.368
        with at((x, 0, 0.393), (0, 0, s * P / 2)):
            flat_panel(O, 0.556, 0.367, 0.019, 0.031, engine_blue)
            for j in range(4):
                box(
                    (0, -0.011, 0.013 + j * 0.051),
                    (0.341, 0.015, 0.024),
                    brake,
                    0.005,
                    (-0.3, 0, 0),
                )
        for y in [-0.42]:
            fasten((0.326 * s, y, 0.109), 0.023)
    for j, x in enumerate(row(3, 0.171)):
        disk((x, -0.355, 0.15), 0.043, 0.138, gun, X, n=12)
        a = (x, -0.355, 0.15)
        b = (x, -0.511, 0.197)
        key = "Pedal_" + str(j)
        with part(key, a):
            beam(a, b, 0.036, gun, 0.004)
            box(
                b,
                (0.123, 0.098, 0.033),
                shop_red if j == 1 else tire,
                0.009,
                (-0.293, 0, 0),
            )
            for y in row(3, 0.021):
                box(
                    (x, y - 0.506, 0.214 - y * 0.303), (0.101, 0.009, 0.008), oil, 0.002
                )
        motion(key, "x", [0, 22])
    cyl((0, 0, 0.697), 0.239, 0.071, oil, n=16)
    seat = 0.828
    with part("Turntable", (0, 0, 0.748)):
        lathe(
            O,
            [
                (0.101, 0.733),
                (0.32, 0.754),
                (0.357, 0.765),
                (0.357, 0.795),
                (0.309, 0.806),
            ],
            gun,
            n=26,
        )
        disk((0, 0, 0.815), 0.338, 0.026, rubber, Z, n=28)
        socket("WheelSeat", (0, 0, seat + 0.12453))
        for j in range(4):
            with at(rot=(0, 0, P * 0.25 + j * P * 0.5)):
                box((0.347, 0, 0.778), (0.177, 0.106, 0.084), steel, 0.012)
                box((0.416, 0, 0.824), (0.047, 0.121, 0.114), iron, 0.006)
                box((0.401, 0, 0.865), (0.026, 0.103, 0.046), toolyellow, 0.005)
                fasten((0.418, 0, 0.887), 0.019)
    motion("Turntable", "y")
    box((0, 0.515, 0.348), (0.262, 0.374, 0.369), engine_blue, 0.019)
    box((0, 0.571, 1.06), (0.174, 0.172, 1.419), c, 0.017)
    for s in sides:
        box((s * 0.088, 0.57, 0.963), (0.016, 0.106, 1.2), gun, 0.004)
    box((0, 0.569, 1.751), (0.224, 0.216, 0.064), iron, 0.012)
    box((0, 0.369, 1.636), (0.198, 0.528, 0.152), c, 0.019)
    with at((0, 0.024, 1.646)):
        cutout(
            list(rim(0.249, 0.197, 0.018, 3)),
            [oval(0, 0, 0.072, n=16)],
            0.233,
            engine_blue,
        )
        lathe(
            O,
            [
                (0.0539, -0.146),
                (0.089, -0.146),
                (0.089, -0.124),
                (0.07, -0.111),
                (0.07, 0.116),
                (0.089, 0.122),
                (0.089, 0.137),
                (0.0539, 0.137),
            ],
            iron,
            16,
            cap=False,
            closed=True,
        )
        with at((0, -0.099, 0)):
            stripes(O, 0.192, 0.056, toolyellow, 4)
    with part("Head", (0, 0.024, 1.35)):
        cyl((0, 0.024, 1.531), 0.052, 0.649, steel, n=14)
        cyl((0, 0.024, 1.227), 0.066, 0.081, iron, n=14)
        box((0.131, 0.024, 1.217), (0.259, 0.086, 0.05), gun, 0.009)
        box((0.251, 0.024, 1.192), (0.053, 0.061, 0.077), toolyellow, 0.009)
        cyl((0, 0.024, 1.863), 0.074, 0.072, shop_red, n=12)
        socket("Bead", (0.251, 0.024, 1.151))
    # A sleeve with a bore leaves the shaft free, including its full slide.
    motion("Head", "y", [-0.038, 0.202], "slide")
    gauge((-0.216, -0.356, 0.514), 0.101)
    socket("Air", (0.281, -0.36, 0.547))
    disk((0.281, -0.359, 0.547), 0.047, 0.058, brass, n=8)
    note(clearance=["Turntable", "Head"], ground=0)


def bench_motor(p, r, length, axis=X, col=engine_blue):
    with at(p, axes(axis), scale=r):
        l = length / r * 0.5
        lathe(O, [(0.72, -l), (0.91, -l + 0.12), (0.924, l - 0.12), (0.72, l)], col, 18)
        for j in range(10):
            with at(rot=(0, 0, T * j / 10)):
                box((0.927, 0, 0), (0.137, 0.113, 2 * l - 0.583), col, 0.034)
        for s in sides:
            cyl((0, 0, s * (l - 0.231)), 0.982, 0.105, gun, n=17)


def compressor():
    edit(
        "Turned the tank with dished ends and a rolled weld, added a wheeled saddle, cooling fins, brass shutoff, dial, copper return and a coiled hose with its own coupler."
    )
    socket("Base")
    c = gloss(shop_red)
    line = "f08f31"
    center = (0, 0, 0.328)
    lathe(
        center,
        [
            (0.038, -0.493),
            (0.081, -0.49),
            (0.151, -0.465),
            (0.193, -0.426),
            (0.222, -0.371),
            (0.226, -0.328),
            (0.226, 0.328),
            (0.222, 0.371),
            (0.193, 0.426),
            (0.151, 0.465),
            (0.081, 0.49),
            (0.038, 0.493),
        ],
        c,
        24,
        X,
    )
    for s in sides:
        ring((s * 0.338, 0, 0.328), 0.226, 0.0059, ox_red, X, 24, 5)
        box((0.296 * s, 0, 0.134), (0.106, 0.361, 0.114), iron, 0.012)
        box((0.194 * s, 0, 0.534), (0.065, 0.257, 0.086), gun, 0.009)
        disk((-0.333, 0.211 * s, 0.116), 0.116, 0.076, tire, Y, n=18)
        disk((-0.333, 0.248 * s, 0.116), 0.073, 0.018, steel, Y, n=15)
        fasten((-0.333, 0.258 * s, 0.116), 0.036, (0, s, 0))
        cyl((0.334, 0.143 * s, 0.054), 0.048, 0.108, oil, n=13)
        tube(
            [
                (0.316, 0.124 * s, 0.514),
                (0.399, 0.151 * s, 0.568),
                (0.515, 0.151 * s, 0.713),
                (0.539, 0.116 * s, 0.726),
                (0.539, 0, 0.726),
            ],
            0.019,
            gun,
            n=9,
        )
    cyl((0.539, 0, 0.726), 0.031, 0.238, rubber, Y, n=13)
    cyl((-0.333, 0, 0.116), 0.031, 0.467, iron, Y, n=11)
    box((0, 0, 0.575), (0.554, 0.368, 0.043), ox_red, 0.011)
    bench_motor((0.1, 0, 0.699), 0.112, 0.297, X, "2f435b")
    disk((0.249, 0, 0.699), 0.091, 0.031, iron, X, n=14)
    for y in row(4, 0.033):
        box((0.267, y, 0.699), (0.009, 0.017, 0.109), gun, 0.002)
    box((-0.142, 0, 0.657), (0.217, 0.23, 0.153), brake, 0.023)
    with at((-0.15, 0, 0.709), (0.293, 0, 0)):
        cyl((0, 0, 0.073), 0.078, 0.164, oil, n=16)
        for j in range(5):
            disk((0, 0, 0.024 * j + 0.041), 0.102, 0.012, steel, Z, n=16)
        box((0, 0, 0.166), (0.183, 0.172, 0.039), gun, 0.014)
        for s in sides:
            fasten((0.054 * s, 0, 0.186), 0.017)
        cyl((-0.129, 0, 0.137), 0.068, 0.113, iron, X, n=15)
    tube(
        [
            (-0.159, -0.115, 0.86),
            (-0.189, -0.144, 0.866),
            (-0.307, -0.152, 0.812),
            (-0.352, -0.094, 0.708),
            (-0.354, 0, 0.541),
        ],
        0.015,
        copper,
        n=8,
    )
    disk((-0.354, 0, 0.546), 0.039, 0.066, brass, Z, n=8)
    tube(
        [
            (0.309, -0.099, 0.512),
            (0.312, -0.219, 0.507),
            (0.316, -0.292, 0.474),
            (0.316, -0.292, 0.379),
        ],
        0.018,
        brass,
    )
    gauge((0.315, -0.288, 0.497), 0.094)
    cyl((0.316, -0.292, 0.366), 0.03, 0.066, brass, n=8)
    with part("Tap", (0.316, -0.292, 0.329)):
        cyl((0.316, -0.292, 0.318), 0.021, 0.029, oil, n=8)
        box((0.316, -0.292, 0.309), (0.103, 0.025, 0.027), shop_red, 0.008)
    motion("Tap", "y", [0, 90])
    path = [(0.316, -0.292, 0.373), (0.249, -0.305, 0.366), (0.208, -0.305, 0.396)]
    for j in range(86):
        a = T * j / 14
        path.append(
            (0.189 - j * 0.0026, -0.303 - 0.092 * sin(a), 0.313 + 0.092 * cos(a))
        )
    path += [(-0.061, -0.345, 0.406), (-0.122, -0.341, 0.343), (-0.134, -0.299, 0.306)]
    tube(path, 0.013, line, n=7)
    cyl((-0.139, -0.282, 0.325), 0.028, 0.12, brass, Y, n=9)
    socket("Air", (-0.139, -0.341, 0.325))
    flat_panel((-0.198, -0.222, 0.364), 0.22, 0.097, 0.034, 0.015, cream)
    digits((-0.199, -0.24, 0.364), "50", 0.063, ox_red)
    note(clearance=["Tap"], ground=0)


def pillar_drill():
    edit(
        "Recast the base around a clamped steel column and cut three through slots in the work table. The handwheel feeds a retractable keyed chuck and twisted bit."
    )
    ocean = "387778"
    socket("Seat")
    press(
        (0, 0.031, 0),
        [
            (0, 0.412, 0.598, 0.043),
            (0.046, 0.408, 0.58, 0.054),
            (0.072, 0.376, 0.52, 0.051),
        ],
        ocean,
    )
    flat_panel((0, -0.084, 0.071), 0.299, 0.237, 0.014, 0.036, iron, Z)
    for x in row(3, 0.074):
        box((x, -0.083, 0.079), (0.016, 0.187, 0.005), gun, 0.002)
    disk((0, 0.167, 0.091), 0.102, 0.079, pine, Z, n=14)
    cyl((0, 0.167, 0.501), 0.056, 0.849, steel, n=17)
    for z in row(14, 0.029):
        box((0, 0.223, 0.443 + z), (0.036, 0.009, 0.011), gun, 0.002)
    disk((0, 0.167, 0.347), 0.089, 0.107, ocean, Z, n=16)
    box((0, 0.071, 0.359), (0.147, 0.24, 0.069), ocean, 0.012)
    with at((0, -0.103, 0.394)):
        cutout(
            list(rim(0.379, 0.316, 0.027)),
            [
                [(x + a, b) for a, b in rim(0.023, 0.231, 0.011, 3)]
                for x in [-0.094, 0, 0.094]
            ],
            0.038,
            gun,
        )
        socket("Table", (0, 0, 0.019))
    box((0, 0.057, 0.864), (0.217, 0.468, 0.121), ocean, 0.022)
    bench_motor((0, 0.314, 0.782), 0.09, 0.269, Z, oil)
    box((0, 0.07, 0.954), (0.311, 0.752, 0.103), ocean, 0.031, k=2)
    box((0, 0.071, 0.944), (0.317, 0.755, 0.017), pine, 0.006)
    flat_panel((0, -0.309, 0.961), 0.201, 0.064, 0.021, 0.013, cream)
    digits((0, -0.321, 0.961), "12", 0.044, ocean)
    lathe(
        (0, -0.138, 0.771),
        [(0.055, -0.057), (0.083, -0.057), (0.083, 0.057), (0.055, 0.057)],
        gun,
        16,
        cap=False,
        closed=True,
    )
    # The hollow sleeve ends just above the follower's upper stop.
    with part("Quill", (0, -0.138, 0.709)):
        cyl((0, -0.138, 0.697), 0.051, 0.132, steel, n=15)
        with part("Chuck", (0, -0.138, 0.618)):
            lathe(
                (0, -0.138, 0.56),
                [(0.017, 0), (0.05, 0.032), (0.052, 0.064), (0.036, 0.073)],
                oil,
                16,
            )
            for x, y in circle(11):
                cyl((x * 0.051, -0.138 + y * 0.051, 0.606), 0.004, 0.027, gun, n=6)
            cyl((0, -0.138, 0.523), 0.009, 0.083, gun, n=8)
            for a in (0, P):
                tube(
                    [
                        (
                            0.009 * cos(0.523 * j + a),
                            -0.138 + 0.009 * sin(0.523 * j + a),
                            0.481 + j * 0.00346,
                        )
                        for j in range(19)
                    ],
                    0.0039,
                    steel,
                    n=5,
                )
            socket("Tip", (0, -0.138, 0.479))
    disk((0.135, -0.033, 0.834), 0.049, 0.061, gun, X, n=13)
    hub = (0.188, -0.033, 0.834)
    with part("Lever", hub), at(hub, rot=SIDE):
        cyl(O, 0.044, 0.044, brake, n=14)
        for j in range(3):
            with at(rot=(0, 0, 0.312 + j * T / 3)):
                stick((0, 0, 0.012), (0.177, 0, 0.042), 0.011, steel, n=9)
                ell((0.177, 0, 0.042), (0.031, 0.022, 0.022), shop_red, n=10)
    motion("Chuck", "y")
    motion("Lever", "x", [0, 98])
    motion("Quill", "y", [-0.062, 0], "slide")
    note(
        drive_ratios={"Lever": {"Quill": -0.062 / 98}},
        clearance=["Quill", "Lever"],
        ground=0,
    )
    socket("Power", (0, 0.321, 0.858))


def grinder():
    edit(
        "Wrapped split guards around a coarse and a fine wheel, leaving real working arcs over the tool rests. Added flip-up eye shields and a coupled double-ended drive."
    )
    socket("Seat")
    col = engine_blue
    press(
        O,
        [
            (0, 0.345, 0.283, 0.026),
            (0.039, 0.356, 0.293, 0.031),
            (0.062, 0.286, 0.242, 0.019),
            (0.153, 0.23, 0.165, 0.026),
        ],
        col,
    )
    for s in sides:
        for t in sides:
            fasten((0.146 * s, 0.117 * t, 0.043), 0.014)
    flat_panel((0, -0.117, 0.085), 0.089, 0.058, 0.022, 0.011, iron)
    box((0, -0.132, 0.085), (0.057, 0.019, 0.04), shop_red, 0.005, (0.21, 0, 0))
    z = 0.217
    bench_motor((0, 0, z), 0.114, 0.333, X, col)
    for s in sides:
        suffix = "L" if s < 0 else "R"
        key = "Disc_" + suffix
        x = 0.266 * s
        with at((x, 0, z), rot=SIDE):
            # Leave the front sector unobstructed for grinding.
            aa = [-2.56 + j * 4.632 / 24 for j in range(25)]
            outline = [(0.174 * cos(a), 0.174 * sin(a)) for a in aa] + [
                (0.145 * cos(a), 0.145 * sin(a)) for a in aa[::-1]
            ]
            poly(outline, 0, 0.144, col)
            poly(outline, s * 0.073, 0.011, brake)
            disk((0, 0, -0.072 * s), 0.151, 0.015, col, Z, n=21)
            disk((0, 0, -0.089 * s), 0.067, 0.045, gun, Z, n=14)
            with part(key, O):
                cyl(O, 0.134, 0.084, "9fa6ae" if s > 0 else "79737e", Z, n=23, b=0.007)
                for t in sides:
                    disk((0, 0, t * 0.044), 0.067, 0.014, gun, Z, n=16)
                    fasten((0, 0, t * 0.051), 0.031 if s == t else 0.012, (0, 0, t))
        box((x, -0.184, 0.193), (0.148, 0.082, 0.018), gun, 0.004)
        box((x - 0.069 * s, -0.132, 0.162), (0.022, 0.138, 0.069), col, 0.006)
        beam(
            (x - 0.102 * s, -0.11, 0.292),
            (x - 0.102 * s, -0.161, 0.416),
            0.027,
            brake,
            0.005,
        )
        pivot = (x, -0.161, 0.413)
        disk((x - 0.104 * s, -0.161, 0.413), 0.027, 0.032, brass, X, n=10)
        with part("Guard_" + suffix, pivot), at(pivot, rot=(-0.217, 0, 0)):
            box((0, 0, -0.071), (0.157, 0.009, 0.144), glass, 0.004)
            box(O, (0.174, 0.031, 0.026), brake, 0.004)
        motion(key, "x")
        motion("Guard_" + suffix, "x", [-93, 0])
    note(
        clearance=["Disc_L", "Disc_R", "Guard_L", "Guard_R"],
        drive_ratios={"Disc_L": {"Disc_R": 1}},
        ground=0,
    )
