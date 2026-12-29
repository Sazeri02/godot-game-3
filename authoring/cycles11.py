"""Messenger scooter, sidecar and pedal traffic.

Steering rotates a complete fork about its bearing. Wheel, crank and
pedal have their own transforms and the mail case opens independently.
"""

from plant11 import *

SADDLE = "R723d32"
HANDLE = "R372937"


def aero_guard(p, r, w, c, start=0.361, end=2.844):
    with at(p):
        rows = []
        for j in range(17):
            a = start + (end - start) * j / 16

            def point(x, z):
                return (x * w, (r + z * w) * cos(a), (r + z * w) * sin(a))

            rows.append(
                [
                    point(x, z)
                    for x, z in [
                        (-0.54, 0.031),
                        (-0.552, 0.113),
                        (-0.354, 0.204),
                        (0, 0.24),
                        (0.354, 0.204),
                        (0.552, 0.113),
                        (0.54, 0.031),
                        (0.374, 0.083),
                        (0, 0.117),
                        (-0.374, 0.083),
                    ]
                ]
            )
        skin(rows, c)
        for j in (1, 5):
            tube([r[j] for r in rows], 0.029 * w, CHROME, n=6)


def spokes(key, p, r, w, rim, chunky=False, engine=False):
    # Knobs and tyre are fitted to the same rolling radius as the mesh.
    with revolver(key, p, "x", r), at(p):
        start = 0.092 if engine else 0.044
        count = 18 if engine else 14
        axle = 0.074 if engine else 0.044
        inner = r - w * 1.173
        outer = r - (0.102 * w if chunky else 0)
        lathe(
            O,
            [
                (outer - w * 0.983, -w * 0.245),
                (outer - w * 0.677, -w * 0.487),
                (outer - w * 0.247, -w * 0.501),
                (outer, -w * 0.226),
                (outer, w * 0.226),
                (outer - w * 0.247, w * 0.501),
                (outer - w * 0.677, w * 0.487),
                (outer - w * 0.983, w * 0.245),
            ],
            TREAD,
            32,
            X,
            False,
            True,
        )
        if chunky:
            for i in range(24):
                with at(rot=(T * i / 24, 0, 0)):
                    box(
                        (0, 0, sqrt(r * r - (w * 0.337) ** 2) - w * 0.139),
                        (w * 1.028, w * 0.674, w * 0.278),
                        "R433d40",
                        0,
                    )
        lathe(
            O,
            [
                (inner, -w * 0.257),
                (inner + 0.276 * w, -w * 0.35),
                (inner + 0.332 * w, -w * 0.234),
                (inner + 0.332 * w, 0.234 * w),
                (inner + 0.276 * w, w * 0.35),
                (inner, w * 0.257),
            ],
            rim,
            32,
            X,
            False,
            True,
        )
        cyl(O, start, axle * 2, iron if engine else CHROME, X, b=0.008, n=14)
        for side in sides:
            cyl(
                (side * (axle - 0.005), 0, 0),
                start * 0.718,
                0.014,
                NICKEL,
                X,
                b=0.003,
                n=11,
            )
        for i in range(count):
            s = 1 if i % 2 else -1
            with at(rot=(T * i / count, 0, 0)):
                for t in sides:
                    stick(
                        (t * (axle - 0.007), s * start * 0.571, start * 0.644),
                        (0, 0, inner + 0.005),
                        0.0056 if engine else 0.0034,
                        CHROME,
                        n=5,
                    )
        if not engine:
            box((0, 0.802 * r, 0), (0.014, 0.064, 0.023), AMBER, 0.006)


def grips(p, w=0.347, mirror=True):
    with at(p):
        tube(
            [
                (-w, 0.086, 0.073),
                (-0.166, 0.01, 0.042),
                (-0.112, 0, 0),
                (0.112, 0, 0),
                (0.166, 0.01, 0.042),
                (w, 0.086, 0.073),
            ],
            0.018,
            CHROME,
            n=9,
        )
        for t in sides:
            with at(scale=(t, 1, 1)):
                stick(
                    (w - 0.105, 0.037, 0.051),
                    (w + 0.021, 0.102, 0.077),
                    0.031,
                    HANDLE,
                    n=11,
                    bev=0.005,
                )
                tube(
                    [
                        (0.208, 0.03, 0.05),
                        (0.231, -0.056, 0.044),
                        (w + 0.011, 0.026, 0.062),
                    ],
                    0.01,
                    NICKEL,
                    n=8,
                )
                if mirror:
                    tube(
                        [
                            (0.204, 0.03, 0.047),
                            (0.203, -0.017, 0.178),
                            (0.296, -0.022, 0.24),
                        ],
                        0.012,
                        NICKEL,
                        n=8,
                    )
                    disk((0.308, -0.025, 0.243), 0.069, 0.043, CHROME, b=0.011, n=16)
                    disk((0.308, -0.003, 0.243), 0.058, 0.014, MIRROR, b=0.005, n=16)


def steer_at(p, limit=18):
    pose_set("steer", ["FrontFork"])
    return limb("FrontFork", p, "y", [-limit, limit])


def postbike():
    c = "da4864"
    stripe = "ffe7c4"
    a = -0.641
    b = 0.584
    r = 0.216
    top = (0, -0.503, 0.841)
    # The front fork ends either side of a stationary bearing.
    with steer_at(top):
        q = (0, a, r)
        with revolver("FrontWheel", q, "x", r), at(q):
            radial(r, 0.119, stripe, "white")
        aero_guard(q, r + 0.026, 0.179, c, 0.302, 2.946)
        for s in sides:
            x = s * 0.104
            stick((x, a, r), (x, -0.526, 0.789), 0.026, CHROME, n=10)
            stick((x, a, r), (x, -0.566, 0.521), 0.028, c, n=10, bev=0.011)
            cyl((x, a, r), 0.047, 0.057, NICKEL, X, b=0.012, n=12)
        box((0, -0.526, 0.784), (0.249, 0.102, 0.069), c, 0.021)
        cyl((0, -0.503, 0.811), 0.038, 0.052, CHROME, n=13, b=0.005)
        press(
            O,
            [
                (0.868, 0.194, 0.158, 0.061, -0.503),
                (0.933, 0.267, 0.233, 0.099, -0.536),
                (1.016, 0.267, 0.221, 0.094, -0.535),
                (1.097, 0.209, 0.168, 0.073, -0.541),
            ],
            c,
        )
        spot((0, -0.65, 0.994), 0.108)
        grips((0, -0.493, 0.969))
        disk((0, -0.424, 1.003), 0.062, 0.022, SEAL, b=0.008, n=14)
        disk((0, -0.411, 1.003), 0.049, 0.014, WHEAT, b=0.004, n=14)
    cyl((0, -0.503, 0.8525), 0.057, 0.0285, NICKEL, n=17, b=0.005)
    stick((0, -0.455, 0.852), (0, -0.294, 0.832), 0.014, c, n=11)
    press(
        O,
        [
            (0.191, 0.359, 0.611, 0.07, -0.032),
            (0.229, 0.478, 0.684, 0.061, -0.033),
            (0.31, 0.458, 0.573, 0.066, -0.009),
        ],
        c,
        n=3,
    )
    box((0, -0.017, 0.311), (0.419, 0.473, 0.044), SEAL, 0.021)
    for x in row(6, 0.066):
        box((x, -0.038, 0.333), (0.017, 0.345, 0.012), iron, 0.005)
    profiles = [
        (0.244, 0.423, 0.115, 0.044, -0.263),
        (0.296, 0.523, 0.128, 0.051, -0.269),
        (0.677, 0.526, 0.085, 0.041, -0.316),
        (0.799, 0.483, 0.081, 0.037, -0.302),
        (0.866, 0.378, 0.069, 0.032, -0.307),
    ]
    press(O, profiles, c, n=4)
    for s in sides:
        tube([(s * w * 0.492, y, z) for z, w, d, t, y in profiles], 0.009, CHROME)
    # Tail shell traps the back wheel between two pressed cheeks.
    q = (0, b, r)
    with revolver("RearWheel", q, "x", r), at(q):
        radial(r, 0.119, stripe, "white")
    aero_guard(q, r + 0.012, 0.171, c, 0.057, 2.953)
    press(
        O,
        [
            (0.269, 0.428, 0.196, 0.084, 0.215),
            (0.329, 0.487, 0.254, 0.115, 0.225),
            (0.462, 0.463, 0.322, 0.101, 0.294),
            (0.539, 0.506, 0.682, 0.139, 0.469),
            (0.675, 0.475, 0.706, 0.16, 0.486),
            (0.706, 0.342, 0.566, 0.121, 0.461),
        ],
        c,
        n=4,
    )
    for s in sides:
        with at(scale=(s, 1, 1)):
            stick((0.105, b, r), (0.105, 0.226, 0.293), 0.031, iron, n=10)
            cyl((0.108, b, r), 0.047, 0.062, NICKEL, X, b=0.007, n=12)
            press(
                O,
                [
                    (0.317, 0.083, 0.406, 0.041, 0.482, 0.144),
                    (0.376, 0.149, 0.619, 0.071, 0.493, 0.17),
                    (0.488, 0.19, 0.689, 0.093, 0.492, 0.173),
                    (0.542, 0.178, 0.671, 0.083, 0.483, 0.17),
                    (0.613, 0.075, 0.438, 0.036, 0.472, 0.142),
                ],
                c,
                n=4,
            )
            for j in range(4):
                box(
                    (0.265, 0.481 + j * 0.047, 0.512),
                    (0.016, 0.021, 0.094),
                    stripe,
                    0.007,
                    rot=(0.286, 0, 0),
                )
            tube(
                [(0.197, 0.309, 0.564), (0.223, 0.398, 0.689), (0.221, 0.749, 0.757)],
                0.018,
                CHROME,
            )
    stick(
        (0.16, 0.261, 0.232),
        (0.183, 0.809, 0.184),
        0.046,
        CHROME,
        0.064,
        n=12,
        bev=0.012,
    )
    disk((0.184, 0.808, 0.184), 0.034, 0.024, SEAL, n=12)
    box((0, 0.332, 0.724), (0.417, 0.536, 0.142), SADDLE, 0.063, k=3)
    gasket((0, 0.332, 0.734), 0.414, 0.536, 0.064, 0.009, stripe, Z)
    box((0, 0.848, 0.754), (0.562, 0.479, 0.078), IRON11, 0.026)
    taillight((0, 0.893, 0.656), w=0.181, h=0.069)
    # A real opening case with a rolled lip, space for letters and a clasp.
    with part("ParcelBox", (0, 0.848, 0.791)):
        box((0, 0.848, 0.836), (0.504, 0.407, 0.084), c, 0.034)
        for s in sides:
            box((s * 0.233, 0.848, 0.982), (0.043, 0.404, 0.287), c, 0.014)
            box((0, 0.848 + 0.183 * s, 0.982), (0.482, 0.039, 0.286), c, 0.013)
            with at((s * 0.256, 0.848, 0.975), rot=(0, 0, s * P / 2)):
                box(O, (0.243, 0.012, 0.147), stripe, 0.005)
                tube(
                    [
                        (-0.118, -0.006, 0.062),
                        (0, -0.009, -0.018),
                        (0.118, -0.006, 0.062),
                    ],
                    0.009,
                    "b93049",
                    n=6,
                )
        p = (0, 0.615, 1.139)
        with limb("ParcelLid", p, "x", [0, 101]):
            box((0, 0.848, 1.173), (0.551, 0.45, 0.091), stripe, 0.043, k=3)
            cyl(p, 0.023, 0.39, NICKEL, X, n=11, b=0.006)
            box((0, 1.072, 1.135), (0.064, 0.033, 0.104), brass, 0.009)
        socket("Letters", (0, 0.85, 0.872))
    pose_set("doors", ["ParcelLid"])
    note(axles=2, wheelbase=b - a, ground=0)
    bounds_body((0, 0.163, 0.477), (0.509, 1.749, 0.641))
    bounds_body((0, 0.848, 1.006), (0.534, 0.445, 0.426))
    edit(
        "Rake the scooter fork and chrome mirrors into one steering assembly. Fold the front shield back over the footboard, wrap the tail in cream pinstriping and hinge the postbox lid over a usable interior."
    )


def sidecar():
    from motors import shock

    c = "33567a"
    bone = "f4dcab"
    saddle = "Ra85031"
    yz = [(-0.808, 0.338), (0.775, 0.338), (0.304, 0.338)]
    a, b = yz[0][0], yz[1][0]
    r = 0.338
    top = (0, -0.535, 0.937)
    with steer_at(top, 16):
        p = (0, a, r)
        spokes("FrontWheel", p, r, 0.106, CHROME, engine=True)
        aero_guard(p, r + 0.017, 0.184, c, 0.249, 2.971)
        for s in sides:
            x = 0.122 * s
            stick((x, a, r), (x, -0.535, 0.897), 0.037, CHROME, n=12)
            stick((x, a, r), (x, -0.696, 0.545), 0.041, c, n=11)
            cyl((x, a, r), 0.053, 0.084, IRON11, X, b=0.009, n=13)
            cyl((x * 1.323, a, r), 0.034, 0.026, brass, X, b=0.004, n=6)
        box((0, -0.556, 0.887), (0.324, 0.132, 0.066), NICKEL, 0.023)
        box((0, -0.551, 1.007), (0.287, 0.151, 0.078), c, 0.028)
        ell((0, -0.789, 0.997), (0.149, 0.179, 0.144), c, n=16, m=10)
        spot((0, -0.927, 0.995), 0.143)
        grips((0, -0.535, 1.021), 0.389)
    cyl((0, -0.535, 0.944), 0.059, 0.045, IRON11, n=15, b=0.005)
    stick((0, -0.483, 0.943), (0, -0.281, 0.93), 0.021, NICKEL, n=11)
    p = (0, b, r)
    spokes("BackWheel", p, r, 0.118, CHROME, engine=True)
    aero_guard(p, r + 0.026, 0.222, c, 0.094, 2.925)
    for s in sides:
        x = 0.116 * s
        tube(
            [
                (x, -0.278, 0.847),
                (x, -0.339, 0.452),
                (x, -0.229, 0.295),
                (x, 0.161, 0.295),
                (x, 0.401, 0.733),
                (x, -0.278, 0.847),
            ],
            0.038,
            IRON11,
        )
        stick((x, 0.154, 0.336), (x, b, r), 0.039, c, n=10)
        cyl((x, b, r), 0.052, 0.073, NICKEL, X, b=0.007, n=12)
        shock((s * 0.14, 0.767, 0.344), (s * 0.174, 0.493, 0.776), 0.049, CHROME)
        # Two diagonally opposed finned cylinders.
        with at((0, s * 0.068, 0.411), rot=(-s * 0.489, 0, 0)):
            cyl((0, 0, 0.112), 0.113, 0.334, IRON11, n=11)
            for z in row(5, 0.033):
                cyl((0, 0, 0.169 + z), 0.148, 0.013, NICKEL, n=11, b=0.003)
            box((0, 0, 0.272), (0.262, 0.227, 0.088), iron, 0.033)
        tube(
            [
                (s * 0.097, -0.188, 0.621),
                (s * 0.177, -0.259, 0.577),
                (s * 0.192, -0.328, 0.461),
                (s * 0.192, -0.271, 0.289),
                (s * 0.192, -0.147, 0.212),
                (s * 0.192, 0.673, 0.234),
            ],
            0.036,
            CHROME,
            n=10,
        )
        stick(
            (s * 0.192, 0.253, 0.212),
            (s * 0.192, 1.006, 0.278),
            0.068,
            CHROME,
            0.077,
            n=15,
            bev=0.011,
        )
        disk((s * 0.192, 1.011, 0.278), 0.048, 0.027, SEAL, b=0.008, n=13)
        stick((s * 0.11, 0.279, 0.622), (s * 0.253, 0.338, 0.287), 0.03, c, n=8)
        stick((s * 0.11, -0.069, 0.374), (s * 0.239, -0.069, 0.374), 0.023, iron, n=9)
        cyl((s * 0.248, -0.069, 0.374), 0.038, 0.123, HANDLE, X, b=0.011, n=10)
    cyl((0, 0.031, 0.412), 0.169, 0.337, NICKEL, X, b=0.018, n=15)
    for s in sides:
        cyl((s * 0.177, 0.031, 0.412), 0.106, 0.037, IRON11, X, b=0.011, n=14)
        cyl((s * 0.192, 0.031, 0.412), 0.071, 0.031, CHROME, X, b=0.014, n=12)
    sections(
        [
            (-0.419, 0.071, 0.081, 0.881),
            (-0.359, 0.177, 0.151, 0.875),
            (-0.213, 0.202, 0.191, 0.846),
            (0.037, 0.149, 0.121, 0.836),
            (0.184, 0.079, 0.067, 0.832),
        ],
        c,
        n=18,
        q=0.814,
        axis=Y,
    )
    cyl((0, -0.199, 1.031), 0.057, 0.031, CHROME, n=13, b=0.007)
    for s in sides:
        ell((s * 0.188, -0.216, 0.886), (0.022, 0.118, 0.051), bone, n=12, m=7)
        tube(
            [
                (s * 0.141, 0.209, 0.751),
                (s * 0.181, 0.45, 0.803),
                (s * 0.153, 0.9, 0.809),
                (s * 0.126, 1.069, 0.731),
            ],
            0.023,
            CHROME,
        )
    for y, w, d in ((0.29, 0.422, 0.44), (0.771, 0.337, 0.477)):
        box((0, y, 0.886), (w, d, 0.142), saddle, 0.068, k=3)
        gasket((0, y, 0.871), w, d, 0.081, 0.009, bone, Z)
    box((0, 1.061, 0.73), (0.268, 0.079, 0.117), c, 0.019)
    taillight((0, 1.103, 0.747), w=0.151, h=0.076)
    # Boat-shaped chair on a separate strut and outrigger.
    p = (1.106, 0.304, r)
    spokes("SideWheel", p, r, 0.097, CHROME, engine=True)
    aero_guard(p, r + 0.026, 0.193, c, 0.136, 2.921)
    beam((0.187, -0.173, 0.369), (0.725, -0.231, 0.321), 0.101, IRON11, 0.013)
    beam((0.149, 0.33, 0.336), (1.022, 0.304, 0.338), 0.101, IRON11, 0.013)
    stick((0.139, 0.159, 0.684), (0.486, 0.21, 0.323), 0.037, CHROME, n=10)
    tube(
        [(0.973, 0.316, 0.315), (1.007, 0.291, 0.487), (1.023, 0.328, 0.731)],
        0.025,
        NICKEL,
    )
    with at((0.641, 0, 0)):
        sections(
            [
                (-0.652, 0.074, 0.056, 0.517),
                (-0.576, 0.176, 0.148, 0.504),
                (-0.419, 0.26, 0.211, 0.479),
                (-0.104, 0.317, 0.237, 0.459),
                (0.059, 0.316, 0.196, 0.413),
                (0.285, 0.316, 0.152, 0.386),
                (0.695, 0.305, 0.146, 0.419),
                (0.901, 0.24, 0.127, 0.495),
                (0.984, 0.142, 0.073, 0.552),
            ],
            c,
            axis=Y,
            n=21,
            q=0.682,
        )
        press(
            O,
            [
                (0.487, 0.551, 0.339, 0.091, 0.737),
                (0.604, 0.556, 0.308, 0.085, 0.771),
                (0.759, 0.489, 0.203, 0.076, 0.744),
            ],
            c,
            n=4,
        )
        box((0, 0.386, 0.562), (0.459, 0.406, 0.097), saddle, 0.048, k=2)
        box(
            (0, 0.626, 0.717),
            (0.467, 0.117, 0.446),
            saddle,
            0.054,
            rot=(-0.21, 0, 0),
            k=2,
        )
        for side in sides:
            tube(
                [
                    (side * 0.239, -0.285, 0.58),
                    (side * 0.297, -0.079, 0.681),
                    (side * 0.299, 0.385, 0.664),
                    (side * 0.274, 0.738, 0.729),
                ],
                0.032,
                c,
                n=9,
            )
            tube(
                [
                    (side * 0.244, -0.285, 0.592),
                    (side * 0.301, -0.079, 0.692),
                    (side * 0.303, 0.385, 0.675),
                    (side * 0.279, 0.738, 0.74),
                ],
                0.013,
                bone,
                n=8,
            )
            tube(
                [
                    (side * 0.297, 0.198, 0.664),
                    (side * 0.284, 0.217, 0.469),
                    (side * 0.243, 0.447, 0.453),
                    (side * 0.251, 0.653, 0.707),
                ],
                0.031,
                c,
                n=8,
            )
        box(
            (0, -0.102, 0.791),
            (0.48, 0.028, 0.317),
            "G77a8b3",
            0.011,
            rot=(-0.295, 0, 0),
        )
        tube(
            [
                (-0.247, -0.149, 0.627),
                (-0.247, -0.047, 0.946),
                (0.247, -0.047, 0.946),
                (0.247, -0.149, 0.627),
            ],
            0.018,
            CHROME,
        )
        spot((0, -0.665, 0.529), 0.086)
        taillight((0, 0.971, 0.575), w=0.163, h=0.072)
        socket("Pillion", (0, 0.347, 0.612))
    socket("Ride", (0, 0.31, 0.959))
    note(axles=3, wheelbase=b - a, ground=0)
    bounds_body((0, -0.012, 0.529), (0.519, 2.016, 0.819))
    bounds_body((0.724, 0.181, 0.481), (0.901, 1.572, 0.582))
    edit(
        "Form a blue canoe chair with a low wrap rail and angled windshield. Give the bike a finned twin, swept chrome silencers, paired sprung saddles and three separate spoked wheels."
    )


def pedal_drive(p, rear, c):
    # Keep the chain on the stationary frame. The ring and cranks turn,
    # while the pedal platforms cancel their parent's rotation in Godot.
    ratio = 17 / 38
    with at(p):
        cyl(O, 0.049, 0.167, iron, X, n=14, b=0.009)
        with revolver("Crank", O):
            cyl((0.095, 0, 0), 0.038, 0.019, CHROME, X, n=14, b=0.004)
            ring((0.095, 0, 0), 0.081, 0.008, NICKEL, X, n=24, k=6)
            for a, b in circle(5):
                stick((0.095, 0, 0), (0.095, a * 0.082, b * 0.082), 0.008, NICKEL, n=6)
            for s in sides:
                x = s * 0.126
                k = "Pedal" + sign(s)
                y = s * 0.097
                z = s * 0.123
                cyl((s * 0.114, 0, 0), 0.021, 0.059, CHROME, X, b=0.004, n=10)
                beam((x, 0, 0), (x, y, z), (0.024, 0.027), NICKEL, 0.005)
                cyl((s * 0.144, y, z), 0.017, 0.053, NICKEL, X, n=10, b=0.004)
                with revolver(k, (x, y, z)):
                    box((s * 0.218, y, z), (0.093, 0.081, 0.027), SEAL, 0.009)
                    for t in sides:
                        box(
                            (s * 0.218, y + t * 0.041, z),
                            (0.074, 0.009, 0.016),
                            AMBER,
                            0.003,
                        )
        note(
            drive_ratios={"Crank": {"Pedal_L": -1, "Pedal_R": -1}},
            crank=round(ratio, 6),
        )
        pose_set("crank", ["Crank"])
    with at(rear):
        cyl((0.068, 0, 0), 0.032, 0.042, NICKEL, X, n=11, b=0.003)
        cyl((0.093, 0, 0), 0.044, 0.022, IRON11, X, n=14, b=0.004)
    for s in sides:
        stick(
            (0.104, p[1], p[2] + s * 0.094),
            (0.104, rear[1], rear[2] + s * 0.043),
            0.006,
            IRON11,
            n=6,
        )
    arc = [
        (0.104, p[1] - 0.094 * sin(i * P / 10), p[2] + 0.094 * cos(i * P / 10))
        for i in range(11)
    ]
    tube(arc, 0.006, IRON11, n=6)


def road_fork(a, r, w, c, fast):
    q = (0, a, r)
    y = a + 0.121
    z = 2 * r + 0.106
    head = (0, y, z)
    cyl(head, 0.035, 0.083, c, n=13, b=0.006)
    with steer_at(head, 21):
        spokes("FrontWheel0", q, r, w, CHROME if not fast else IRON11, not fast)
        for s in sides:
            x = s * 0.078
            stick((x, a, r), (x, y, z - 0.067), 0.019, c if fast else NICKEL, n=10)
            cyl((x, a, r), 0.026, 0.062, IRON11, X, b=0.004, n=11)
            if not fast:
                stick((x, a, r), (x, y - 0.032, z - 0.184), 0.028, iron, n=10)
                stick(
                    (x, y - 0.037, z - 0.207),
                    (x, y - 0.029, z - 0.178),
                    0.032,
                    CITRUS,
                    n=10,
                )
        box((0, y, z - 0.068), (0.199, 0.051, 0.051), iron, 0.018)
        cyl((0, y, z + 0.078), 0.022, 0.071, CHROME, n=11, b=0.004)
        stick((0, y, z + 0.092), (0, y - 0.117, z + 0.107), 0.022, IRON11, n=10)
        with at((0, y - 0.117, z + 0.109)):
            if fast:
                stick((-0.232, 0, 0), (0.232, 0, 0), 0.017, IRON11, n=10)
                for s in sides:
                    x = s * 0.232
                    tube(
                        [
                            (x * 0.89, 0, 0),
                            (x, 0, 0),
                            (x, -0.053, -0.015),
                            (x, -0.079, -0.064),
                            (x, -0.071, -0.123),
                            (x, -0.035, -0.172),
                            (x, 0.086, -0.193),
                        ],
                        0.023,
                        HANDLE,
                        n=9,
                    )
                    tube(
                        [
                            (x, -0.058, -0.029),
                            (x, -0.079, 0.022),
                            (x, -0.106, 0.029),
                            (x, -0.126, -0.077),
                        ],
                        0.012,
                        NICKEL,
                        n=8,
                    )
                    tube(
                        [
                            (x * 0.466, 0, 0.003),
                            (x * 0.593, 0.013, -0.049),
                            (x * 0.468, 0.063, -0.118),
                            (x * 0.318, 0.11, -0.177),
                            (x * 0.318, 0.111, -0.229),
                        ],
                        0.005,
                        SEAL,
                        n=5,
                    )
            else:
                grips(O, 0.378, False)
                for s in sides:
                    tube(
                        [
                            (s * 0.238, 0.013, 0.042),
                            (s * 0.167, -0.062, -0.049),
                            (s * 0.051, -0.031, -0.118),
                            (s * 0.067, 0.101, -0.203),
                            (s * 0.076, 0.082, -0.291),
                        ],
                        0.006,
                        SEAL,
                        n=6,
                    )
                spot((0, -0.016, -0.04), 0.046)
    return (0, y + 0.03, z)


def bread_cart(a, r, w, c):
    # Cargo trikes steer around the kingpin behind the box. Both hubs
    # remain attached to that turntable through the whole lock range.
    y = -0.337
    z = 0.397
    cyl((0, y, z - 0.004), 0.051, 0.117, IRON11, n=12, b=0.007)
    with steer_at((0, y, z), 12):
        for s in sides:
            p = (s * 0.471, a, r)
            spokes("FrontWheel" + str(int(s > 0)), p, r, w, NICKEL)
            aero_guard(p, r + 0.017, 0.109, c, 0.088, 3.069)
            cyl((s * 0.392, a, r), 0.037, 0.063, IRON11, X, b=0.005, n=11)
            for side in sides:
                stick(
                    (s * 0.411, a, r),
                    (s * 0.426, a + 0.213 * side, r + 0.252),
                    0.012,
                    CHROME,
                    n=8,
                )
        box((0, a, r), (0.764, 0.098, 0.078), iron, 0.014)
        box((0, -0.773, 0.36), (0.767, 0.732, 0.104), c, 0.021)
        box((0, -0.495, 0.31), (0.226, 0.396, 0.047), iron, 0.013)
        stick((0, y, 0.456), (0, y, 0.953), 0.034, CHROME, n=12)
        stick((0, y, 0.619), (0, y, 0.917), 0.039, c, n=12)
        grips((0, y, 0.922), 0.361, False)
        tube(
            [(-0.331, -0.447, 0.829), (0, -0.34, 0.901), (0.331, -0.447, 0.829)],
            0.018,
            IRON11,
            n=8,
        )
        # Open slats, brass corner pins and three scored baguettes.
        with at((0, -0.784, 0.385)):
            box(O, (0.694, 0.691, 0.062), board("a56a43"), 0.018)
            for s in sides:
                for t in sides:
                    box(
                        (s * 0.316, t * 0.317, 0.239),
                        (0.042, 0.045, 0.486),
                        board("8d5638"),
                        0.008,
                    )
                for j in range(3):
                    level = 0.093 + 0.153 * j
                    box(
                        (s * 0.346, 0, level),
                        (0.031, 0.659, 0.127),
                        board("d5955a"),
                        0.006,
                    )
                    box(
                        (0, s * 0.339, level),
                        (0.728, 0.027, 0.126),
                        board("ebac65"),
                        0.008,
                    )
                    for t in sides:
                        disk(
                            (t * 0.322, s * 0.354, level),
                            0.013,
                            0.011,
                            brass,
                            n=7,
                            b=0.002,
                        )
                box(
                    (s * 0.348, 0, 0.466), (0.043, 0.667, 0.042), board("a66a37"), 0.011
                )
            for i, x in enumerate(row(3, 0.179)):
                with at(
                    (x, 0.021, (0.442, 0.481, 0.417)[i]),
                    rot=((0.352, 0.21, -0.432)[i], (i - 1) * 0.093, 0),
                ):
                    with at(rot=(-P / 2, 0, (2.8, 3.33, -0.892)[i])):
                        loaf((0.879, 0.948, 0.829)[i], 0.096)
            socket("Hamper", (0, 0, 0.035))
        spot((0, -1.122, 0.329), 0.056)
        bounds_body((0, -0.753, 0.524), (0.981, 0.759, 0.808), key="FrontFork")
    return (0, y, z)


def pedal(hill):
    fast = hill == 1
    bread = hill == 2
    r = [0.361, 0.343, 0.302][hill]
    w = [0.068, 0.034, 0.05][hill]
    a = [-0.604, -0.571, -0.756][hill]
    b = [0.597, 0.565, 0.571][hill]
    c = ["ef7a22", "117e81", "cf3c33"][hill]
    top = bread_cart(a, r, w, c) if bread else road_fork(a, r, w, c, fast)
    rear = (0, b, r)
    seat = (0, 0.244, 1.024 if fast else 0.967)
    frame = (0, 0.201, 0.802 if fast else 0.726)
    crank = (0, 0.094, 0.331)
    spokes("RearWheel", rear, r, w, IRON11 if fast else NICKEL, not (fast or bread))
    if bread:
        aero_guard(rear, r + 0.024, 0.117, c, 0.127, 2.975)
        tube([(0, -0.336, 0.397), (0, -0.241, 0.367), crank], 0.036, c, n=10)
        tube(
            [(0, -0.327, 0.425), (0, -0.172, 0.459), (0, 0.113, 0.505)], 0.021, c, n=10
        )
        for s in sides:
            stick((s * 0.065, b, r), (s * 0.054, b + 0.251, 0.527), 0.01, CHROME, n=6)
    else:
        stick(top, frame, 0.024 if fast else 0.032, c, n=11)
        tube(
            [top, (0, top[1] + 0.046, top[2] - 0.015), crank],
            0.027 if fast else 0.033,
            c,
            n=11,
        )
        if fast:
            with at((0, 0.026, 0.549), rot=(-0.768, 0, 0)):
                lathe(
                    O,
                    [
                        (0.042, -0.109),
                        (0.048, -0.086),
                        (0.051, 0.052),
                        (0.028, 0.088),
                        (0.021, 0.116),
                    ],
                    "ffe6ac",
                    n=13,
                )
                cyl((0, 0, 0.088), 0.041, 0.029, "d34a32", n=12, b=0.005)
                cyl((0, 0, -0.021), 0.053, 0.031, "d34a32", n=12, b=0.006)
        else:
            stick((0, 0.115, 0.388), (0, -0.031, 0.612), 0.023, iron, n=10)
            stick((0, 0.114, 0.403), (0, 0.041, 0.512), 0.034, "ffb719", n=10)
            stick((0, -0.032, 0.607), (0, -0.072, 0.786), 0.027, iron, n=11)
    stick(crank, frame, 0.028, c, n=10)
    stick(frame, seat, 0.021, NICKEL, n=10)
    cyl(frame, 0.032, 0.043, IRON11, n=11, b=0.006)
    for s in sides:
        x = 0.067 * s
        for dest in ((x, crank[1], crank[2]), (0, frame[1], frame[2])):
            mid = (x, b - 0.303, r + 0.786 * (dest[2] - r))
            tube([(x, b, r), mid, dest], 0.015, c, n=8)
        cyl((x, b, r), 0.031, 0.032, c, X, b=0.005, n=12)
    with at(seat):
        sections(
            [
                (-0.184, 0.021, 0.022, 0.024),
                (-0.097, 0.036, 0.031, 0.019),
                (0.009, 0.083, 0.037, 0.026),
                (0.093, 0.101, 0.044, 0.036),
                (0.146, 0.071, 0.029, 0.044),
            ],
            SADDLE if bread else HANDLE,
            n=14,
            q=0.726,
            axis=Y,
        )
        tube([(0, -0.079, 0.018), (0, 0, -0.034), (0, 0.11, 0.019)], 0.013, NICKEL, n=8)
    taillight((0, 0.26, seat[2] - 0.117), w=0.079, h=0.053)
    socket("Ride", (0, 0.252, seat[2] + 0.065))
    pedal_drive(crank, rear, c)
    note(axles=2, wheelbase=b - a, ground=0)
    bounds_body(
        (0, 0.198 if bread else 0, 0.536), (0.289, 1.207 if bread else 1.593, 0.717)
    )
    edit(
        [
            "Build a sprung trail bike around a high riser bar, twin fork boots, routed brake cables and wide knobbly tyres. Counter-rotate both platform pedals around a geared crank.",
            "Tuck a striped bottle into the light triangular frame and curl the brake levers over the drops. Narrow polished rims and a long saddle leave the wheel silhouettes open in profile.",
            "Swing the whole bakery box around a kingpin behind the hinged axle. Run timber slats and brass pins around three hand-scored loaves, with each front wheel in its own close guard.",
        ][hill]
    )
