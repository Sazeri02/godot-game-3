"""Farms, quarry works and airport tractors, built to actual axle elevations."""

from works11 import *

FIELD = "388453"
HARVEST = "df4b34"
EARTH = "e99d22"
CITRUS = "eb7926"
CANARY = "ffcd42"
SCRAPE = "556370"


def field_axle(tag, track, y, r, w, col=CANARY, steer=False, surface="lug"):
    axle(
        tag,
        track,
        y,
        r,
        w,
        col,
        surface,
        steer,
        ["Wheel_" + tag + s for s in ("L", "R")],
    )
    bar = 0.5 * track - yaw_clearance(r, w)
    for s in sides:
        box((s * (bar - 0.047), y, r * 1.104), (0.101, 0.143, 0.53 * r), IRON11, 0.027)


def undercarriage(a, b, front, rear, color):
    # Profiles are track, station, radius and tread width.
    length = b - a
    y = (a + b) / 2
    x = min(0.5 * q[0] - yaw_clearance(q[2], q[3]) for q in (front, rear))
    h = min(front[2], rear[2])
    z = max(front[2], rear[2])
    box((0, y, (h + z) / 2), (x * 2, length, z - h + h * 0.706), iron, 0.068)
    for t in sides:
        box((x * t, y, z + 0.112), (0.039, length - 0.057, 0.086), color, 0.016)
    for whe in (front, rear):
        q = V((0, whe[1], whe[2]))
        cyl(q, 0.229 * h, whe[0] - 0.994 * whe[3] - 0.079, iron, X, b=0.014, n=12)
    bounds_body((0, y, h * 0.736), (front[0] + front[3], length, h * 1.416))
    note(
        axles=2,
        ground=0,
        wheelbase=round(rear[1] - front[1], 6),
        track=round(front[0], 6),
    )


def fender(p, r, d, c, start=0.216, end=2.864):
    # Local +X outboard, +Y back. Fold down the outer lip into a return.
    with at(p):
        rows = []
        for j in range(16):
            a = start + (end - start) * j / 15
            row0 = [
                (-0.54 * d, r),
                (-0.54 * d, r + 0.064),
                (0.377 * d, r + 0.068),
                (0.501 * d, r + 0.047),
                (0.541 * d, r + 0.014),
                (0.541 * d, r - 0.031),
                (0.471 * d, r - 0.047),
                (0.426 * d, r),
            ]
            rows.append([(x, q * cos(a), q * sin(a)) for x, q in row0])
        skin(rows, c)
        tube([r[2] for r in rows], 0.013, tint(c, BEAD, 0.451), n=6)


def stack_pipe(p, h=0.9):
    with at(p):
        turned(
            O,
            [
                (0.079, -0.061),
                (0.083, h * 0.191),
                (0.071, h * 0.269),
                (0.106, h * 0.311),
                (0.102, h * 0.627),
                (0.091, h * 0.671),
                (0.056, h * 0.719),
                (0.056, h * 0.919),
            ],
            iron,
            n=13,
        )
        for level in (0.312, 0.618):
            cyl((0, 0, h * level), 0.113, 0.052, NICKEL, b=0.006, n=12)
        tube(
            [
                (0, 0, h * 0.871),
                (0.014, 0, h * 0.949),
                (0.061, 0, h * 1.019),
                (0.136, 0, h * 1.076),
            ],
            0.061,
            IRON11,
            n=10,
        )


def operator(p, w, d, h, roof, glazed=True, braces=True):
    with at(p):
        x = w * 0.5
        y = d * 0.5
        box((0, 0, 0.058), (w, d, 0.141), iron, 0.033)
        # Lower console, padded seat and steering column.
        box((0, -y + 0.149, 0.259), (w - 0.166, 0.244, 0.412), BINNACLE, 0.063)
        s = min(h * 0.839, w * 1.148, d * 0.927)
        with at((0, y * 0.223, 0.372), scale=s):
            box((0, 0.029, -0.119), (0.442, 0.401, 0.289), SEAL, 0.059)
            bucket(O, "R252b37", "F39404c", 1.011)
        wheel_h = 0.638 if braces else 0.852
        pilot_wheel(
            (0, -y * 0.427, wheel_h), min(0.218, w * 0.214), SEAL, NICKEL, 2.187
        )
        stick((0, -y + 0.143, 0.284), (0, -y * 0.427, wheel_h), 0.044, iron, n=9)
        socket("Seat", (0, y * 0.223, 0.372 + 0.173 * s))
        for t in sides:
            with at(scale=(t, 1, 1)):
                tube(
                    [
                        (0.329, 0.01, 0.091),
                        (0.349, 0.017, 0.407),
                        (0.381, -0.109, 0.56),
                    ],
                    0.018,
                    CHROME,
                    n=7,
                )
                ell(
                    (0.381, -0.109, 0.56),
                    (0.033, 0.033, 0.042),
                    red if t > 0 else SUN,
                    n=10,
                    m=6,
                )
                if braces:
                    for q in sides:
                        beam(
                            (x - 0.054, q * (y - 0.077), 0.059),
                            (x - 0.097, q * (y - 0.116), h - 0.013),
                            0.093,
                            IRON11,
                            0.016,
                        )
                    box((x - 0.056, 0, 0.164), (0.076, d - 0.084, 0.167), iron, 0.026)
                    if glazed:
                        box(
                            (x - 0.079, 0, h * 0.535),
                            (0.017, d - 0.143, h - 0.206),
                            TINT,
                            0.005,
                            rot=(0, -0.031, 0),
                        )
                        box(
                            (x - 0.079, 0, 0.611),
                            (0.079, d - 0.137, 0.041),
                            IRON11,
                            0.009,
                        )
        if braces:
            if glazed:
                for q in sides:
                    box(
                        (0, q * (y - 0.095), h * 0.537),
                        (w - 0.114, 0.021, h - 0.206),
                        TINT,
                        0.007,
                        rot=(0.036 * q, 0, 0),
                    )
            press(
                (0, 0, h),
                [
                    (-0.056, w - 0.052, d - 0.082, 0.108),
                    (-0.012, w + 0.076, d + 0.093, 0.133),
                    (0.073, w + 0.067, d + 0.076, 0.134),
                    (0.116, w - 0.092, d - 0.101, 0.089),
                ],
                roof,
                n=3,
            )


def hitch(p):
    with at(p):
        box((0, -0.184, 0), (0.199, 0.428, 0.106), iron, 0.021)
        for s in sides:
            box((0, -0.029, s * 0.063), (0.263, 0.272, 0.051), NICKEL, 0.021)
        cyl(O, 0.045, 0.251, iron, b=0.009, n=10)
        socket("Hitch", (0, 0.014, 0.106))


def tractor(i):
    mowing = i == 1186
    hybrid = i == 1188
    c = CITRUS if hybrid else "489343" if mowing else FIELD
    edge = IRON11 if hybrid else CANARY
    scale = 0.661 if mowing else 1.198 if hybrid else 1.097
    front = [q * scale for q in (1.468, -1.086, 0.403, 0.286)]
    rear = [q * scale for q in (1.497, 0.863, 0.641, 0.379)]
    field_axle("Front", *front, col=WHEAT if hybrid else CANARY, steer=True)
    field_axle("Rear", *rear, col=edge)
    undercarriage(-1.538 * scale, 1.343 * scale, front, rear, c)
    with at(scale=scale):
        # Cast bonnet with a pinstripe which wraps the front corners.
        press(
            (0, -0.856, 0),
            [
                (0.661, 0.701, 1.207, 0.084),
                (0.858, 0.798, 1.429, 0.171),
                (1.183, 0.861, 1.417, 0.201),
                (1.309, 0.828, 1.394, 0.177),
                (1.391, 0.68, 1.211, 0.169),
            ],
            c,
            n=4,
        )
        gasket((0, -0.853, 1.219), 0.853, 1.421, 0.192, 0.027, edge, Z, n=4, k=7)
        garnish_grille((0, -1.551, 1.034), 0.551, 0.373, NICKEL, 1, 8)
        pair_lights(0.281, -1.559, 1.223, 0.102, 0, iron)
        for side in sides:
            with at(scale=(side, 1, 1)):
                for j in range(6):
                    box(
                        (0.411, -1.178 + j * 0.092, 1.027),
                        (0.057, 0.041, 0.193),
                        BINNACLE,
                        0.012,
                        rot=(0.242, 0, 0),
                    )
                # Looped tubular supports run up to both fenders.
                fender((0.7485, 0.863, 0.641), 0.713, 0.453, edge, 0.271, 2.943)
                tube(
                    [
                        (0.322, 0.879, 0.679),
                        (0.476, 0.863, 0.706),
                        (0.471, 0.863, 1.358),
                        (0.641, 0.863, 1.391),
                    ],
                    0.054,
                    iron,
                    n=7,
                )
                box((0.748, 1.215, 1.316), (0.221, 0.162, 0.097), iron, 0.02)
                box((0.748, 1.298, 1.311), (0.162, 0.034, 0.061), BRAKE, 0.014)
                box((0.396, -0.108, 0.558), (0.36, 0.48, 0.071), IRON11, 0.017)
                for q in row(4, 0.099):
                    box((0.504, q - 0.103, 0.598), (0.116, 0.037, 0.028), NICKEL, 0.005)
        if mowing:
            operator((0, 0.393, 0.619), 0.91, 1.034, 1.096, c, False, False)
            press(
                (0, 1.623, 0.0),
                [
                    (0.426, 0.977, 0.623, 0.124),
                    (0.633, 1.07, 0.704, 0.107),
                    (1.167, 1.112, 0.709, 0.133),
                    (1.297, 1.157, 0.804, 0.143),
                ],
                "F363840",
            )
            box((0, 1.677, 1.346), (1.194, 0.842, 0.131), iron, 0.048)
            tube(
                [
                    (-0.201, 1.831, 1.356),
                    (-0.163, 1.836, 1.51),
                    (0.166, 1.836, 1.51),
                    (0.196, 1.836, 1.341),
                ],
                0.029,
                SEAL,
                n=8,
            )
            # The cutter is guarded by a cast skirt and a side chute.
            press(
                (0, -0.148, 0),
                [
                    (0.117, 1.667, 0.583, 0.181),
                    (0.281, 1.646, 0.583, 0.164),
                    (0.363, 1.267, 0.501, 0.196),
                ],
                CANARY,
            )
            box((0, -0.206, 0.319), (0.542, 0.41, 0.274), iron, 0.044)
            box(
                (0.843, -0.164, 0.221),
                (0.593, 0.496, 0.197),
                SEAL,
                0.037,
                rot=(0, 0.141, 0),
            )
            socket("Clippings", (0.007, 1.85, 1.375))
        else:
            operator((0, 0.356, 0.729), 0.991, 1.222, 1.519, c, glazed=hybrid)
            stack_pipe((-0.283, -0.649, 1.317), 0.866)
            cyl((0.28, -0.461, 1.493), 0.056, 0.484, iron, n=10)
            cyl((0.28, -0.461, 1.756), 0.096, 0.116, WALL, n=12, b=0.017)
            hitch((0, 1.617, 0.612))
            box((0, -1.527, 0.673), (0.837, 0.156, 0.274), iron, 0.024)
            if not hybrid:
                box((0, -1.745, 0.593), (0.768, 0.316, 0.218), SEAL, 0.036)
                for j in row(6, 0.131):
                    box((j, -1.751, 0.583), (0.094, 0.36, 0.324), iron, 0.014)
            else:
                box((0, 1.413, 0.738), (0.739, 0.344, 0.207), iron, 0.039)
                for s in sides:
                    beam(
                        (0.291 * s, 1.452, 0.758),
                        (0.994 * s, 1.831, 0.279),
                        0.124,
                        iron,
                        0.014,
                    )
                    box((0.994 * s, 1.831, 0.237), (0.384, 0.279, 0.114), NICKEL, 0.017)
    bounds_body(
        (0, -0.849 * scale, 1.038 * scale),
        (0.861 * scale, 1.403 * scale, 0.713 * scale),
    )
    if hybrid:
        loader_arms((0, -0.364, 1.713), (0, -2.615, 0.592), 0.759, 2.247, 0.98, CITRUS)
        with at((0, 1.856, 1.191), rot=(0, 0, P)):
            dig(O, 0.72, CITRUS)
        edit(
            "Pair the creek tractor’s articulated loader and rear digger. Pin the opposed buckets clear of the split rear wings, glazed operator cab and stabiliser feet."
        )
    elif mowing:
        edit(
            "Shorten the grass tractor and saddle it over a guarded cutting deck. Shape the rider seat, side chute and cloth collector behind the yellow rear wings."
        )
    else:
        edit(
            "Shape a green orchard nose around a ribbed cast grille. Keep the seat visible inside the roll frame and fit split-height lug tyres, pressed yellow guards, nose weights and a pinned drawbar."
        )


@contextmanager
def hinge(key, pivot, axis, limits):
    with part(key, pivot):
        oblique(key, axis, limits)
        yield


def loader_bucket(p, w, h, c):
    # Hollow mouth looks forward (-Y). Local X is the hinge pin.
    with at(p, scale=(w, 1, h)):
        path = [
            (-0.926, -0.411),
            (-0.171, -0.411),
            (-0.014, -0.267),
            (0.038, 0.134),
            (-0.096, 0.527),
            (-0.199, 0.563),
            (-0.273, 0.481),
            (-0.158, 0.147),
            (-0.159, -0.173),
            (-0.239, -0.302),
            (-0.819, -0.309),
        ]
        for t in sides:
            with at(scale=(t, 1, 1)):
                with at(rot=SIDE):
                    poly(
                        [
                            (-0.915, -0.384),
                            (-0.216, 0.551),
                            (-0.137, 0.523),
                            (0.017, 0.293),
                            (0.059, -0.297),
                            (-0.162, -0.408),
                        ],
                        0.486,
                        0.028,
                        c,
                    )
                    poly(
                        [(-0.641, -0.253), (-0.331, 0.194), (-0.196, -0.247)],
                        0.499,
                        0.022,
                        tint(c, white, 0.211),
                    )
        with at(rot=SIDE):
            poly(path, 0, 0.959, c)
        box((0, -0.872, -0.374), (0.996, 0.149, 0.114), NICKEL, 0.019)
        box((0, -0.191, 0.519), (0.991, 0.167, 0.083), c, 0.018)
        for x in row(7, 0.132):
            with at((x, -0.873, -0.378), SIDE):
                poly(
                    [
                        (-0.219, -0.067),
                        (0.071, -0.061),
                        (0.143, 0.036),
                        (-0.114, 0.021),
                    ],
                    0,
                    0.068,
                    IRON11,
                )


def loader_arms(joint, tip, half, w, h, c):
    a = V(joint)
    b = V(tip)
    lo, hi = [half - 0.12, half + 0.12]
    # Inner cheeks fixed to the bonnet, outside parallel lift arms and
    # a pinned scoop which can curl independently of arm elevation.
    for s in sides:
        with at(scale=(s, 1, 1)):
            x = half - 0.209
            cyl(a + V((x, 0, 0)), 0.147, 0.176, c, X, b=0.019, n=13)
            beam(
                a + V((x, 0, 0)),
                a + V((x - 0.217, 0.218, -0.644)),
                0.131,
                IRON11,
                0.023,
            )
    with hinge("Arms", a, X, [-38, 0]):
        m = a.lerp(b, 0.681 if h > 1.03 else 0.617) + V(
            (0, 0, 0.869 if h > 1.03 else 0.351)
        )
        for s in sides:
            with at(scale=(s, 1, 1)):
                v = V((half, 0, 0))
                cyl(a + v, 0.134, 0.24, iron, X, b=0.019, n=15)
                cyl(a + v + V((0.112, 0, 0)), 0.076, 0.066, NICKEL, X, b=0.012, n=12)
                beam(a + v, m + v, (0.174, 0.207), c, 0.019)
                beam(m + v, b + v, (0.151, 0.216), c, 0.024)
                cyl(m + v, 0.147, 0.171, c, X, b=0.016, n=13)
                cyl(b + v, 0.143, 0.161, iron, X, b=0.016, n=13)
                q = a + v + V((0, 0.021, -0.071))
                t = a.lerp(m, 0.814) + v + V((0, 0.047, -0.113))
                stick(q, q.lerp(t, 0.56), 0.057, iron, n=11)
                stick(q.lerp(t, 0.535), t, 0.032, CHROME, n=9)
                cyl(t, 0.062, 0.123, NICKEL, X, b=0.014, n=9)
        cyl(m.lerp(b, 0.586), 0.089, 2 * half, c, X, b=0.01, n=12)
        with hinge("Bucket", b, X, [-26, 5]):
            cylinder_p = b + V((0, -0.273, 0))
            loader_bucket(cylinder_p, w, h, c)
            cyl(b, 0.103, 2 * half - 0.164, CHROME, X, b=0.014, n=13)
            for s in sides:
                box(
                    b + V((s * (half - 0.196), -0.173, 0)),
                    (0.196, 0.41, 0.172),
                    c,
                    0.028,
                )
            bounds_body(
                cylinder_p + V((0, -0.426, 0.046)), (w, 1.066, h * 0.919), key="Bucket"
            )
            socket("Lip", b + V((0, -1.31, -0.381 * h)))
    pose_set("loader", ["Arms", "Bucket"])


def dig_bucket(c):
    # Back-curled scoop with a swept cutting lip and three forged teeth.
    points = [
        (-0.222, 0.0),
        (-0.39, -0.092),
        (-0.408, -0.238),
        (-0.231, -0.376),
        (0.187, -0.433),
        (0.569, -0.328),
        (0.543, -0.244),
        (0.173, -0.308),
        (-0.148, -0.263),
        (-0.278, -0.157),
        (-0.161, -0.066),
    ]
    with at(rot=SIDE):
        poly(points, 0, 0.533, IRON11)
        for s in sides:
            poly(
                [
                    (-0.284, 0.097),
                    (0.042, 0.117),
                    (0.216, -0.059),
                    (0.549, -0.279),
                    (0.359, -0.374),
                    (0.013, -0.419),
                    (-0.259, -0.376),
                    (-0.413, -0.189),
                ],
                s * 0.251,
                0.058,
                c,
            )
    for x in row(3, 0.189):
        with at((x, 0.541, -0.296), SIDE):
            poly(
                [
                    (-0.117, -0.041),
                    (0.219, -0.083),
                    (0.239, -0.032),
                    (0.038, 0.056),
                    (-0.137, 0.039),
                ],
                0,
                0.113,
                NICKEL,
            )


def dig(root, q, c):
    """Three nested hinges signalled in their own working frame."""
    with at(root, scale=q):
        a = V((0, 0, 0.237))
        b = V((0, -1.687, 1.717))
        m = V((0, -0.674, 1.381))
        h = V((0, -2.216, -0.719))
        box((0, 0, -0.241), (0.739, 0.413, 0.181), iron, 0.014)
        crane_jaws(a, 0.561, 0.434, 0.111, c)
        with hinge("DiggerBoom", a, X, [-24, 0]):
            sleeve(a, 0.561)
            for s in sides:
                v = V((s * 0.176, 0, 0))
                beam(a + v, m + v, (0.133, 0.227), c, 0.031)
                beam(m + v, b + v, (0.136, 0.238), c, 0.027)
                for p in (m, b):
                    cyl(p + v, 0.168, 0.139, c, X, b=0.016, n=14)
                    cyl(
                        p + v + V((s * 0.069, 0, 0)),
                        0.128,
                        0.083,
                        NICKEL,
                        X,
                        b=0.017,
                        n=13,
                    )
            beam(a + V((0, 0, 0.042)), m, (0.264, 0.151), c, 0.037)
            tube(
                [
                    (0, -0.012, 0.317),
                    (0, -0.431, 1.147),
                    (0, -0.736, 1.511),
                    (0, -1.485, 1.824),
                ],
                0.037,
                SEAL,
                n=8,
            )
            stick(
                m + V((0, 0, 0.0)),
                m.lerp(b, 0.447) + V((0, 0, 0.144)),
                0.091,
                iron,
                n=12,
            )
            stick(
                m.lerp(b, 0.411) + V((0, 0, 0.128)),
                b + V((0, 0.223, 0.091)),
                0.049,
                NICKEL,
                n=9,
            )
            with hinge("DiggerStick", b, X, [-29, 0]):
                sleeve(b, 0.214)
                beam(b, h, (0.176, 0.231), c, 0.024)
                j = b.lerp(h, 0.666)
                stick(
                    b + V((0, -0.072, 0.014)),
                    j + V((0, -0.211, 0.0)),
                    0.069,
                    iron,
                    n=10,
                )
                stick(j + V((0, -0.211, 0.0)), h, 0.04, CHROME, n=9)
                cyl(h, 0.139, 0.442, iron, X, b=0.017, n=13)
                with hinge("DiggerBucket", h, X, [-6, 44]), at(h):
                    dig_bucket(c)
                    socket("Teeth", (0, 0.601, -0.328))
                    bounds_body(
                        (0, 0.086, -0.212),
                        (0.546 * q, 0.974 * q, 0.477 * q),
                        key="DiggerBucket",
                    )
    pose_set("excavate", ["DiggerBoom", "DiggerStick", "DiggerBucket"])


def quarry_loader():
    front = (2.191, -1.348, 0.669, 0.483)
    rear = (2.191, 1.348, 0.669, 0.483)
    field_axle("Front", *front, col=EARTH, steer=True)
    field_axle("Rear", *rear, col=EARTH)
    undercarriage(-1.808, 2.081, front, rear, EARTH)
    # Tapered ballast and a raised engine cowl clear the rear tyres.
    press(
        (0, 1.369, 0),
        [
            (0.851, 1.437, 1.379, 0.137),
            (1.318, 1.483, 1.567, 0.161),
            (1.463, 2.212, 1.623, 0.173),
            (1.976, 2.143, 1.528, 0.139),
            (2.153, 1.932, 1.392, 0.211),
        ],
        EARTH,
    )
    box((0, -0.254, 1.119), (1.256, 1.779, 0.449), EARTH, 0.057)
    box((0, -0.631, 1.174), (1.117, 0.851, 0.193), BINNACLE, 0.034)
    operator((0, -0.101, 1.283), 1.363, 1.403, 1.793, EARTH)
    for s in sides:
        with at(scale=(s, 1, 1)):
            for i in range(4):
                box(
                    (1.067, 1.089 + 0.151 * i, 1.721),
                    (0.059, 0.077, 0.359),
                    BINNACLE,
                    0.027,
                    rot=(0.184, 0.071, 0),
                )
            fender((1.095, 1.348, 0.669), 0.692, 0.561, BEAD, 0.148, 2.725)
            box((0.91, 0.257, 0.964), (0.454, 0.386, 0.102), iron, 0.021)
            beam((0.916, 0.42, 0.896), (0.614, 0.203, 1.437), 0.054, iron, 0.009)
            flat_panel((0.824, 2.143, 1.652), 0.239, 0.153, 0.157, 0.044, BRAKE, Y)
    pair_lights(0.587, -1.037, 1.543, 0.118, 1, NICKEL)
    box((0, -0.831, 1.401), (1.178, 0.471, 0.387), EARTH, 0.041)
    stack_pipe((-0.571, 1.177, 2.066), 0.84)
    beacon((0.401, 0.291, 3.173), "Efa991e", 0.141)
    loader_arms((0, -0.228, 1.862), (0, -2.329, 0.624), 0.961, 2.698, 1.068, EARTH)
    bounds_body((0, 1.337, 1.334), (2.184, 1.537, 1.502))
    bounds_body((0, -0.102, 2.224), (1.34, 1.303, 1.813))
    edit(
        "Tuck the ballast above the rear tyres. Lift a hollow seven-tooth bucket on cranked loader arms with polished slides and a separate curl joint."
    )


def conveyor(q, c):
    """Bake the complete crawler, and keep one shoe pair as the master.

    In Godot the two pad nodes are replaced by one MultiMesh reproducing
    these longitudinal stations. The link path is tangent to two idlers.
    """
    half = 1.137 * q
    r = 0.358 * q
    base = 0.055 * q
    x = 0.844 * q
    width = 0.459 * q
    length = 4 * half + T * r
    n = 36
    pitch = length / n

    def frame_at(d):
        if d < 2 * half:
            return ((0, -half + d, base), 0)
        u = d - 2 * half
        if u < P * r:
            a = u / r
            return ((0, half + r * sin(a), base + r * (1 - cos(a))), a)
        u -= P * r
        if u < 2 * half:
            return ((0, half - u, base + 2 * r), P)
        a = (u - 2 * half) / r + P
        return ((0, -half + r * sin(a), base + r * (1 - cos(a))), a)

    for name, ids in [("TreadMaster", [0]), ("TreadRest", range(1, n))]:
        with part(name, frame_at(0)[0] if name == "TreadMaster" else O):
            for j in ids:
                p, a = frame_at(j * pitch)
                with at(p, rot=(a, 0, 0)):
                    for s in sides:
                        with at((s * x, 0, 0), SIDE):
                            u = 0.391 * pitch
                            poly(
                                [
                                    (-u, -0.045 * q),
                                    (u, -0.045 * q),
                                    (u, 0.022 * q),
                                    (0, 0.026 * q),
                                    (-u, 0.022 * q),
                                ],
                                0,
                                width,
                                IRON11,
                            )
                        box(
                            (s * x, 0, -0.042 * q),
                            (width * 0.941, 0.416 * pitch, 0.026 * q),
                            SEAL,
                            0.0,
                        )
    for s in sides:
        with at(scale=(s, 1, 1)):
            rows = []
            loops = (
                [0, 2 * half]
                + [2 * half + P * r * j / 36 for j in range(1, 37)]
                + [4 * half + P * r * (1 + j / 36) for j in range(36)]
            )
            for d in loops:
                p, a = frame_at(d)
                rows.append(
                    [
                        V(p) + mat((a, 0, 0)) @ V((x + k * width, 0, b * q))
                        for k, b in [
                            (-0.50, 0.027),
                            (-0.50, 0.071),
                            (0.50, 0.071),
                            (0.50, 0.027),
                        ]
                    ]
                )
            skin(rows, WALL, closed=True)
            box(
                (x - 0.117 * q, 0, r + base),
                (0.261 * q, 2 * half + 0.371 * q, 0.483 * q),
                SEAL,
                0.106 * q,
            )
    box(
        (0, 0, r + base),
        (x * 2 - 0.317 * q, 2 * half + 0.273 * q, 0.411 * q),
        IRON11,
        0.069 * q,
    )
    box((0, 0, 0.607 * q), (x * 1.326, 2 * half, 0.507 * q), IRON11, 0.029 * q)
    for j in range(5):
        y = half * (j * 0.5 - 1.0)
        p = (0, y, r + base)
        tag = "Idler" + str(j + 1)
        radius = (0.263 if j in (0, 4) else 0.23) * q
        with part(tag, p):
            motion(tag, "x")
            source.model.info.setdefault("idlers", {})[tag] = round(radius, 6)
            for s in sides:
                with at((s * x, y, r + base), scale=(s * q, q, q)):
                    cyl((0.105, 0, 0), radius / q, 0.181, IRON11, X, b=0.014, n=18)
                    cyl((0.193, 0, 0), radius / q - 0.042, 0.059, c, X, b=0.018, n=13)
                    cyl((0.219, 0, 0), 0.087, 0.046, NICKEL, X, b=0.011, n=13)
                    for a, b in circle(5):
                        cyl(
                            (0.226, a * 0.147, b * 0.147),
                            0.022,
                            0.018,
                            SEAL,
                            X,
                            n=7,
                            b=0.004,
                        )
    note(treads={"links": n, "half": half, "radius": r, "base": base}, ground=0)
    bounds_body((0, 0, 0.437 * q), (2.123 * q, 3 * q, 0.821 * q))


def excavator():
    c = "41a7a2"
    conveyor(0.961, c)
    p = (0, 0.142, 0.894)
    turntable(p, 0.572, c)
    with limb("Slew", p, "y", [-154, 154]):
        rotor_stand(p, 0.567, c, 0.223)
        press(
            (0, 0.091, 0.0),
            [
                (1.046, 1.839, 2.297, 0.164),
                (1.096, 2.066, 2.493, 0.218),
                (1.286, 2.098, 2.504, 0.221),
                (1.359, 1.897, 2.364, 0.226),
            ],
            c,
        )
        operator((-0.393, -0.129, 1.307), 1.169, 1.483, 1.696, c, True)
        press(
            (0.0, 0.941, 0),
            [
                (1.218, 2.018, 0.912, 0.216),
                (1.399, 2.034, 0.937, 0.211),
                (1.907, 1.97, 0.927, 0.187),
                (2.064, 1.844, 0.717, 0.189),
            ],
            c,
        )
        for s in sides:
            taillight((s * 0.718, 1.379, 1.595), w=0.224, h=0.131)
        for y in row(6, 0.107):
            box(
                (0.996, 0.911 + y, 1.686),
                (0.071, 0.049, 0.329),
                BINNACLE,
                0.011,
                rot=(0.233, 0, 0),
            )
        for y in row(5, 0.109):
            box((0.364, 0.929 + y, 2.061), (0.761, 0.049, 0.039), BINNACLE, 0.01)
        stack_pipe((-0.782, 0.887, 1.982), 0.524)
        beacon((-0.063, 0.201, 3.087), "Eff923d", 0.117)
        box((0.636, -0.361, 1.459), (0.716, 1.273, 0.479), c, 0.073)
        bounds_body((0, 0.123, 1.433), (2.044, 2.431, 0.738), key="Slew")
        bounds_body((-0.393, -0.129, 2.156), (1.157, 1.421, 1.812), key="Slew")
        dig((0.613, -0.924, 1.591), 1.173, c)
    pose_set("excavate", ["Slew"])
    # Counterweight blade sits ahead of the stationary track.
    for x in sides:
        beam((0.323 * x, -1.008, 0.527), (0.494 * x, -1.716, 0.241), 0.103, iron, 0.014)
    box((0, -1.686, 0.217), (2.052, 0.144, 0.328), c, 0.036, rot=(-0.173, 0, 0))
    box((0, -1.741, 0.099), (2.107, 0.141, 0.098), NICKEL, 0.019)
    edit(
        "Offset the glass cab beside a cantilevered dipper and a curved rear ballast pack. Open the bucket at the teeth and separate each joint from the moving idlers and crawler shoes."
    )


def dozer():
    q = 1.227
    c = EARTH
    conveyor(q, c)
    box((0, 0.049, 1.189), (2.774, 3.319, 0.309), c, 0.074)
    press(
        (0, -1.003, 0),
        [
            (1.224, 1.617, 1.775, 0.124),
            (1.453, 1.77, 1.813, 0.169),
            (2.148, 1.657, 1.683, 0.181),
            (2.221, 1.508, 1.536, 0.16),
        ],
        c,
    )
    operator((0, 0.747, 1.313), 1.944, 1.801, 2.024, BINNACLE)
    stack_pipe((-0.613, -0.639, 2.063), 0.953)
    cyl((0.548, -0.581, 2.398), 0.089, 0.471, iron, b=0.023, n=12)
    cyl((0.548, -0.581, 2.611), 0.161, 0.112, IRON11, n=12)
    garnish_grille((0, -1.888, 1.737), 1.124, 0.487, NICKEL, 1, 11)
    pair_lights(0.627, -1.847, 2.014, 0.114, 0, iron)
    for s in sides:
        with at(scale=(s, 1, 1)):
            box((1.403, 0.171, 0.913), (0.097, 0.373, 0.478), iron, 0.022)
            cyl((1.423, 0.171, 0.711), 0.153, 0.162, c, X, b=0.011, n=14)
            for j in range(6):
                box(
                    (0.862, -1.439 + j * 0.14, 1.714),
                    (0.067, 0.044, 0.327),
                    BINNACLE,
                    0.013,
                    rot=(0.251, 0, 0),
                )
            taillight((0.991, 1.691, 1.189), w=0.219, h=0.121)
    p = (0, 0.171, 0.711)
    with limb("Blade", p, "x", [-18, 0]):
        for s in sides:
            x = 1.596 * s
            cyl((x, 0.171, 0.711), 0.156, 0.181, iron, X, b=0.011, n=15)
            cyl((x + 0.083 * s, 0.171, 0.711), 0.089, 0.044, NICKEL, X, b=0.011, n=11)
            beam((x, 0.171, 0.711), (x, -2.311, 0.461), 0.169, c, 0.027)
            stick((x, -1.186, 0.552), (x, -1.78, 0.886), 0.084, iron, n=11)
            stick((x, -1.729, 0.858), (x, -2.362, 1.146), 0.053, CHROME, n=11)
            with at((s * 1.782, -2.338, 0.0), SIDE):
                poly(
                    [(-0.578, 0.143), (-0.331, 1.291), (0.131, 1.047), (0.147, 0.061)],
                    0,
                    0.147,
                    c,
                )
        edge = [
            (-0.691, 0.043),
            (-0.119, 0.061),
            (0.077, 0.364),
            (0.028, 0.864),
            (-0.109, 1.271),
            (-0.321, 1.326),
            (-0.219, 0.931),
            (-0.146, 0.426),
            (-0.311, 0.217),
        ]
        with at((0, -2.286, 0), SIDE):
            poly(edge, 0, 3.566, c)
        box((0, -2.928, 0.091), (3.646, 0.184, 0.141), NICKEL, 0.019)
        box((0, -2.523, 1.311), (3.754, 0.231, 0.118), c, 0.027)
        for x in row(11, 0.317):
            cyl((x, -3.015, 0.094), 0.036, 0.041, IRON11, Y, n=6, b=0.004)
        for s in sides:
            if s < 0:
                hazard_band((0.0, -2.641, 1.276), 1.627, 0.127, cols=(SEAL, SUN))
        bounds_body((0, -2.523, 0.697), (3.667, 0.744, 1.278), key="Blade")
    pose_set("plow", ["Blade"])
    bounds_body((0, 0.127, 1.414), (2.734, 3.449, 0.394))
    bounds_body((0, 0.744, 2.321), (1.878, 1.711, 2.087))
    bounds_body((0, -0.985, 1.732), (1.714, 1.614, 0.953))
    edit(
        "Brace a rolled, bolted cutting blade on paired lift struts that pass outside both tracks. Give the cab a dark safety frame and the engine a louvred cowl with separate intake and exhaust."
    )


def combine():
    c = HARVEST
    front = (2.317, -1.122, 0.792, 0.493)
    rear = (2.043, 1.692, 0.514, 0.362)
    field_axle("Front", *front, col=BEAD)
    field_axle("Rear", *rear, col=c, steer=True)
    undercarriage(-1.812, 2.243, front, rear, c)
    box((0, -0.971, 1.274), (1.46, 1.534, 0.846), c, 0.113)
    box((0, 1.079, 1.147), (1.941, 2.678, 0.227), c, 0.069)
    press(
        (0, 1.013, 0),
        [
            (1.066, 1.991, 2.681, 0.136, 0.17),
            (1.319, 2.166, 2.806, 0.206, 0.11),
            (1.52, 2.327, 3.074, 0.176, 0.01),
            (2.523, 2.26, 2.931, 0.211),
            (2.752, 2.202, 2.841, 0.182),
        ],
        c,
    )
    box((0, -1.329, 1.696), (2.159, 1.653, 0.158), c, 0.049)
    operator((0, -1.325, 1.774), 1.913, 1.517, 1.691, HARVEST)
    pair_lights(0.721, -2.139, 1.699, 0.113, 1, NICKEL)
    # Chaff intake and folded lips around the open grain bin.
    with at((0, 0.883, 2.726)):
        press(
            O,
            [
                (-0.051, 1.848, 1.677, 0.12),
                (0.168, 1.893, 1.869, 0.094),
                (0.531, 2.127, 2.114, 0.126),
                (0.679, 2.173, 2.173, 0.123),
            ],
            "a92e2d",
        )
        gasket((0, 0, 0.679), 2.141, 2.169, 0.128, 0.076, BEAD, Z, n=3, k=7)
        flat_panel((0, 0, 0.697), 2.019, 2.004, 0.071, 0.116, board("61352b"), Z)
        for i in range(6):
            box(
                (0, -0.767 + i * 0.307, 0.733),
                (1.921, 0.121, 0.034),
                board("b56e39"),
                0.011,
            )
    for s in sides:
        with at(scale=(s, 1, 1)):
            box((1.13, 1.144, 2.241), (0.061, 2.621, 0.149), WHEAT, 0.026)
            box((1.118, 1.069, 2.383), (0.074, 2.664, 0.052), BEAD, 0.012)
            for y in row(7, 0.119):
                box(
                    (1.161, 1.644 + y, 1.826),
                    (0.059, 0.052, 0.439),
                    BINNACLE,
                    0.021,
                    rot=(0.237, 0, 0.03),
                )
            taillight((0.813, 2.529, 1.462), w=0.241, h=0.161)
    access_rail((1.472, 0.074, 0.538), (1.228, 0.068, 2.906), 0.334, 9, iron)
    for z in (1.318, 2.097):
        beam((1.371, 0.071, z), (1.007, 0.074, z), 0.058, iron, 0.012)
    beacon((0.587, -1.148, 3.553), "Efcad33", 0.119)
    # The discharge auger starts folded along the left side.
    p = (-1.457, 0.367, 2.657)
    box((-1.219, 0.367, 2.434), (0.618, 0.443, 0.399), c, 0.047)
    cyl((p[0], p[1], p[2] - 0.106), 0.236, 0.212, IRON11, n=14, b=0.021)
    with limb("Auger", p, "y", [0, 93]), at(p):
        cyl((0, 0, 0.113), 0.196, 0.224, WHEAT, n=15, b=0.024)
        tube(
            [
                (0, 0, 0.116),
                (0, 0.058, 0.59),
                (-0.084, 0.271, 0.773),
                (-0.182, 2.492, 0.936),
                (-0.219, 2.677, 0.866),
                (-0.241, 2.817, 0.657),
            ],
            0.149,
            WHEAT,
            n=13,
        )
        ring((0, 0.013, 0.372), 0.154, 0.022, NICKEL, Z, n=17, k=6)
        tube(
            [(-0.216, 2.702, 0.826), (-0.24, 2.843, 0.651), (-0.25, 2.848, 0.463)],
            0.182,
            SEAL,
            n=13,
        )
        socket("Grain", (-0.25, 2.848, 0.463))
    # A narrow link lifts the wide platform between the front tyres.
    p = (0, -2.016, 0.942)
    for s in sides:
        with at(scale=(s, 1, 1)):
            beam((0.647, -1.353, 1.283), (0.649, -2.011, 0.944), 0.123, IRON11, 0.021)
            cyl((0.659, p[1], p[2]), 0.124, 0.176, NICKEL, X, b=0.012, n=14)
    with limb("Header", p, "x", [-19, 0]):
        cyl(p, 0.116, 1.139, iron, X, n=13, b=0.017)
        for t in sides:
            beam(
                (0.476 * t, -2.016, 0.943), (0.51 * t, -2.331, 0.425), 0.141, iron, 0.02
            )
        box((0, -2.866, 0.252), (4.699, 1.34, 0.154), c, 0.047)
        box((0, -2.263, 0.602), (4.714, 0.194, 0.793), c, 0.062)
        for x in row(19, 0.231):
            with at((x, -3.497, 0.193), SIDE):
                poly(
                    [
                        (-0.256, -0.019),
                        (0.083, -0.036),
                        (0.086, 0.047),
                        (-0.116, 0.056),
                    ],
                    0,
                    0.113,
                    IRON11,
                )
        for s in sides:
            with at(scale=(s, 1, 1)):
                with at(rot=SIDE):
                    poly(
                        [
                            (-3.814, 0.069),
                            (-3.219, 0.491),
                            (-2.141, 0.688),
                            (-2.133, 0.243),
                        ],
                        2.248,
                        0.194,
                        c,
                    )
                beam(
                    (2.251, -2.213, 0.714),
                    (2.251, -2.991, 1.028),
                    0.137,
                    HARVEST,
                    0.019,
                )
                cyl((2.252, -2.991, 1.028), 0.153, 0.187, NICKEL, X, b=0.029, n=13)
        with part("Reel", (0, -2.991, 1.028)), at((0, -2.991, 1.028)):
            motion("Reel", "x")
            cyl(O, 0.063, 4.314, IRON11, X, b=0.009, n=17)
            for a, b in circle(5):
                r = 0.475
                cyl((0, a * r, b * r), 0.035, 4.183, iron, X, b=0.009, n=11)
                for x in row(4, 1.324):
                    stick((x, 0, 0), (x, a * r, b * r), 0.029, iron, n=7)
                for x in row(13, 0.319):
                    stick(
                        (x, a * r, b * r), (x, a * 0.608, b * 0.608), 0.013, NICKEL, n=6
                    )
        bounds_body((0, -2.879, 0.517), (4.703, 1.316, 0.764), key="Header")
    pose_set("reel", ["Reel"])
    pose_set("harvest", ["Header", "Auger"])
    bounds_body((0, 0.867, 2.236), (2.273, 3.237, 2.22))
    bounds_body((0, -1.318, 2.596), (1.944, 1.551, 1.802))
    edit(
        "Turn a five-bat reel clear of nineteen separate cutter guards. Raise the whole header, swing the discharge auger out to a named grain spout and steer on the smaller rear pair."
    )


def roller():
    c = CITRUS
    r = 0.697
    for index, s in enumerate(sides):
        k = "Roller_" + str(index)
        p = (0, s * 1.372, r)
        with revolver(k, p, "x", r):
            lathe(
                p,
                [
                    (0.526, -0.994),
                    (0.651, -0.974),
                    (0.694, -0.919),
                    (r, -0.847),
                    (r, 0.847),
                    (0.694, 0.919),
                    (0.651, 0.974),
                    (0.526, 0.994),
                ],
                "M778491",
                32,
                X,
            )
            for side in sides:
                with at(p, scale=(side, 1, 1)):
                    cyl((0.982, 0, 0), 0.551, 0.057, IRON11, X, b=0.016, n=21)
                    cyl((1.017, 0, 0), 0.477, 0.061, "484d58", X, b=0.013, n=18)
                    cyl((1.049, 0, 0), 0.336, 0.059, c, X, b=0.014, n=17)
                    for a, b in circle(6):
                        cyl(
                            (1.078, a * 0.258, b * 0.258),
                            0.026,
                            0.022,
                            CHROME,
                            X,
                            b=0.006,
                            n=6,
                        )
        with at(p, rot=(0, 0, 0 if s < 0 else P)):
            for side in sides:
                with at(scale=(side, 1, 1)):
                    cyl((1.169, 0, 0), 0.193, 0.178, iron, X, b=0.021, n=15)
                    cyl((1.262, 0, 0), 0.092, 0.061, CHROME, X, b=0.016, n=13)
                    beam((1.18, 0.01, 0), (1.136, 0.99, 0.017), 0.146, c, 0.027)
                    beam(
                        (1.139, 0.16, 0.002),
                        (1.142, 0.687, 0.797),
                        0.084,
                        NICKEL,
                        0.019,
                    )
                    beam(
                        (1.152, 0.69, 0.754), (0.786, 1.179, 0.617), 0.091, iron, 0.014
                    )
                    beam((1.173, 0, 0.021), (1.128, -0.396, 0.602), 0.117, c, 0.022)
                    box((1.078, -0.427, 0.622), (0.217, 0.149, 0.103), iron, 0.021)
            cyl((0, -0.437, 0.644), 0.048, 2.221, CHROME, X, b=0.011, n=16)
            box(
                (0, -0.481, 0.621),
                (1.893, 0.066, 0.072),
                SEAL,
                0.011,
                rot=(-0.304, 0, 0),
            )
    box((0, 0, 0.803), (2.282, 1.168, 0.688), iron, 0.081)
    box((0, 0, 1.181), (2.274, 1.218, 0.296), c, 0.066)
    box((0, 0.037, 1.39), (1.859, 1.611, 0.156), c, 0.029)
    press(
        (0, -1.114, 0),
        [
            (1.417, 1.837, 1.249, 0.112),
            (1.637, 1.853, 1.248, 0.147),
            (1.744, 1.635, 1.117, 0.126),
        ],
        c,
    )
    operator((0, 0.494, 1.411), 1.447, 1.244, 1.821, c, False)
    for s in sides:
        taillight((s * 0.814, 0.893, 1.33), w=0.171, h=0.103)
        for i in range(4):
            box(
                (s * 0.912, -1.258 + i * 0.087, 1.566),
                (0.051, 0.039, 0.173),
                IRON11,
                0.007,
                rot=(0.251, 0, 0),
            )
    note(wheel_radius=r, axles=2, ground=0, wheelbase=2.744)
    bounds_body((0, 0, 0.717), (2.323, 3.879, 1.389))
    bounds_body((0, 0.413, 2.292), (1.457, 1.377, 1.832))
    edit(
        "Turn two machined drums with recessed bolted hubs. Bridge them on orange trailing arms and fit a separate scraper across each open steel surface below the driver canopy."
    )


def tug():
    c = "f6dea9"
    v = Coach(
        1187,
        1.769,
        3.04,
        0.309,
        2.248,
        c,
        c,
        0.652,
        0.679,
        0.243,
        c,
        0.11,
        1.054,
        1.22,
        0.166,
        "work",
    )
    skirt(v)
    for s in sides:
        with at((0, 0.037 + s * 0.959, 0)):
            press(
                O,
                [
                    (0.652, 1.724, 1.054, 0.118),
                    (0.745, 1.804, 1.101, 0.131),
                    (1.046, 1.775, 1.063, 0.147),
                    (1.114, 1.661, 0.964, 0.137),
                ],
                c,
                n=4,
            )
            box((0, s * 0.514, 0.499), (1.944, 0.234, 0.289), SEAL, 0.061)
            for t in sides:
                flat_panel(
                    (t * 0.887, 0.059, 0.952), 0.077, 0.357, 0.043, 0.038, IRON11, X
                )
                for i in range(4):
                    box(
                        (t * 0.896, -0.252 + 0.059 * i, 0.842),
                        (0.029, 0.034, 0.113),
                        NICKEL,
                        0.009,
                    )
        box((s * 0.813, 0, 0.669), (0.319, 0.749, 0.098), c, 0.026)
        for y in row(4, 0.159):
            box((s * 0.906, y, 0.719), (0.108, 0.088, 0.023), NICKEL, 0.011)
    operator((0, 0.041, 0.853), 1.329, 1.121, 1.394, c, False)
    pair_lights(0.668, -1.462, 0.893, 0.106, 0, IRON11)
    hazard_band((0, -1.472, 0.876), 1.022, 0.237, cols=("c43d2b", "fff4d7"))
    for s in sides:
        taillight((s * 0.659, 1.521, 0.848), w=0.246, h=0.129)
    p = (0, 1.817, 0.512)
    box((0, 1.598, 0.483), (0.27, 0.327, 0.127), iron, 0.026)
    with at(p):
        for s in sides:
            lathe(
                (0, 0, s * 0.064),
                [
                    (0.052, -0.032),
                    (0.142, -0.032),
                    (0.164, -0.017),
                    (0.164, 0.017),
                    (0.142, 0.032),
                    (0.052, 0.032),
                ],
                NICKEL,
                15,
                Z,
                False,
                True,
            )
        with limb("TowPin", O, "y", [0, 0.208], "slide"):
            cyl((0, 0, 0.022), 0.05, 0.421, "be332e", n=15, b=0.011)
            tube(
                [
                    (-0.014, 0, 0.183),
                    (-0.101, 0, 0.259),
                    (-0.067, 0, 0.348),
                    (0.073, 0, 0.351),
                    (0.101, 0, 0.262),
                    (0.019, 0, 0.183),
                ],
                0.021,
                "d34a36",
                n=8,
            )
        socket("Drawbar", O)
    pose_set("pin", ["TowPin"])
    bounds_body((0, 0, 0.754), (1.836, 3.129, 0.681))
    bounds_body((0, 0.049, 1.627), (1.297, 1.124, 1.342))
    edit(
        "Round the tow tractor into twin low aprons with recessed running boards. Raise a red loop pin clear of the drawbar clevis and mark both ends for reversing."
    )


def claw_grab(p):
    with at(p):
        # Two jaws pass in parallel planes. They can close fully without
        # colliding with one another or snagging the suspension cable.
        box((0, 0, -0.088), (0.491, 0.166, 0.173), EARTH, 0.024)
        for s in sides:
            u = (s * 0.166, s * 0.129, -0.151)
            cyl((s * 0.166, 0, -0.151), 0.063, 0.167, IRON11, Y, b=0.009, n=12)
            key = "Claw" + sign(s)
            with hinge(key, u, Y, [-26, 0] if s > 0 else [0, 26]), at(
                u, scale=(s, 1, 1)
            ):
                cyl(O, 0.083, 0.088, NICKEL, Y, b=0.007, n=12)
                poly(
                    [
                        (-0.042, 0.046),
                        (0.064, 0.06),
                        (0.237, -0.077),
                        (0.291, -0.239),
                        (0.266, -0.37),
                        (0.158, -0.477),
                        (-0.179, -0.568),
                        (-0.111, -0.477),
                        (0.072, -0.391),
                        (0.139, -0.263),
                        (0.137, -0.141),
                    ],
                    0,
                    0.084,
                    IRON11,
                    F,
                )
                cyl((0, 0.047 * s, 0), 0.039, 0.036, brass, Y, n=9, b=0.006)
        socket("Grapple_Lift", (0, 0, -0.483))


def forwarder():
    c = "2c734e"
    ys = (-2.296, -1.118, 1.218, 2.401)
    r = 0.518
    track = 2.084
    w = 0.347
    for j, y in enumerate(ys):
        field_axle("ABCD"[j], track, y, r, w, CITRUS, j == 0)
    undercarriage(-2.941, 2.958, (track, ys[0], r, w), (track, ys[-1], r, w), c)
    note(axles=4)
    box((0, 0.097, 0.859), (1.289, 5.602, 0.409), iron, 0.031)
    box((0, 0.06, 1.081), (1.716, 5.911, 0.081), iron, 0.023)
    press(
        (0, -1.911, 0),
        [
            (1.103, 2.057, 2.203, 0.124),
            (1.251, 2.083, 2.276, 0.117),
            (1.599, 2.046, 2.252, 0.139),
        ],
        c,
    )
    operator((0, -1.816, 1.57), 1.856, 1.673, 1.827, c)
    pair_lights(0.781, -3.047, 1.383, 0.113, 0, CHROME)
    garnish_grille((0, -3.041, 1.336), 0.986, 0.287, NICKEL, 0, 5)
    # Forwarder bunks are open and ready to accept long loads.
    for q in row(3, 1.079):
        y = 1.658 + q
        box((0, y, 1.171), (2.246, 0.181, 0.171), c, 0.022)
        for s in sides:
            beam((s * 0.973, y, 1.17), (s * 1.217, y, 2.411), 0.123, CITRUS, 0.016)
            box((s * 1.208, y, 2.398), (0.178, 0.183, 0.169), CANARY, 0.016)
            cyl((s * 1.112, y, 1.163), 0.071, 0.059, NICKEL, X, n=13, b=0.011)
    for s in sides:
        taillight((s * 0.679, 3.02, 0.991), w=0.216, h=0.133)
        box((s * 0.692, 2.958, 1.018), (0.283, 0.083, 0.171), IRON11, 0.017)
        box((s * 0.843, 0.021, 0.883), (0.416, 0.688, 0.276), iron, 0.031)
        for j in range(3):
            box(
                (s * 1.03, -0.226 + 0.21 * j, 0.871),
                (0.042, 0.144, 0.069),
                NICKEL,
                0.009,
            )
    z = 1.304
    y = -0.226
    p = (0, y, z)
    turntable(p, 0.447, c)
    with limb("Grapple_Slew", p, "y", [-11, 11]):
        rotor_stand(p, 0.447, c, 0.294)
        base = V((0, y, 2.132))
        tip = V((0, 2.012, 3.194))
        crane_jaws(base, 0.407, 0.701, 0.101, CITRUS)
        with limb("Grapple_Boom", base, "x", [0, 19]):
            sleeve(base, 0.407)
            beam(base, tip, (0.303, 0.321), CITRUS, 0.032)
            beam(base.lerp(tip, 0.606), tip, (0.333, 0.361), EARTH, 0.019)
            cyl(tip, 0.294, 0.469, IRON11, X, b=0.018, n=17)
            for s in sides:
                t = V((s * 0.163, 0, 0.026))
                tube([base + t, base.lerp(tip, 0.617) + t, tip + t], 0.023, iron, n=8)
                cyl(tip + V((s * 0.236, 0, 0)), 0.077, 0.029, CHROME, X, b=0.006, n=11)
            with part("Grapple_Head", tip):
                start = tip + V((0, 0, -0.295))
                length = 0.522
                end = start + V((0, 0, -length))
                with part("Grapple_Line", start):
                    stick(start, end, 0.021, IRON11, n=8)
                with limb("Grapple_Hook", end, "y", [-0.249, 0.177], "slide"):
                    claw_grab(end)
    note(
        counterturn={"Grapple_Head": "Grapple_Boom"},
        falls=[dict(cable="Grapple_Line", driver="Grapple_Hook", length=length)],
    )
    pose_set(
        "grab", ["Grapple_Boom", "Grapple_Slew", "Grapple_Hook", "Claw_L", "Claw_R"]
    )
    socket("Bunk", (0, 1.663, 1.259))
    bounds_body((0, -1.868, 2.159), (2.063, 2.229, 2.307))
    for s in sides:
        bounds_body((s * 1.096, 1.672, 1.753), (0.179, 2.331, 1.376))
    edit(
        "Carry three sets of orange bunks on four paired axles. Separate the boom, vertical tackle and the two staggered grapple jaws so they close around the log without clashing."
    )
