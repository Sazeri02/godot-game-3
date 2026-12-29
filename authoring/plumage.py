"""Feet, feathers and bills built on articulated, scale-specific birds."""

from pelt import *


def talons(w, h, c, webbed=False, hunter=False, toes=3):
    # Toe and ankle datum are separate so flexion can keep the sole flat.
    sections(
        [
            (0, w * 0.466, w * 0.577),
            (0.18 * h, 0.651 * w, 0.788 * w),
            (0.59 * h, 0.535 * w, 0.621 * w),
            (0.94 * h, 0.366 * w, 0.387 * w),
            (1.282 * h, 0.264 * w, 0.281 * w),
        ],
        c,
        10,
    )
    if webbed:
        with at((0, 0, 0), scale=(w, w, h)):
            outline = [
                (-0.964, -1.277),
                (-0.58, -1.36),
                (0, -1.57),
                (0.58, -1.36),
                (0.964, -1.277),
                (0.487, 0.033),
                (0.179, 0.209),
                (-0.163, 0.208),
                (-0.441, -0.027),
            ]
            poly(outline, 0.178, 0.252, tone(c, 0.946))
    # A macaw grips with two toes on each side of the branch.
    paired = toes == 2 and hunter
    for i in range(toes + (2 if paired else 1)):
        rear = i >= toes
        k = (
            ((i % 2) - 0.5) * 1.44
            if paired
            else ((i - (toes - 1) * 0.5) / (toes * 0.5 - 0.5) if not rear else 0)
        )
        x = w * k * (0.927 if webbed else 0.863)
        y = w * ((1.053 if hunter else 0.717) if rear else -1.489 + 0.318 * abs(k))
        with at(scale=(1, 1, 1)):
            ball = 0.267 if hunter else 0.218
            pts = [
                (x * t, y * t, h * (a + (0.075 if hunter else 0)))
                for t, a in [
                    (0.024, 0.46),
                    (0.324, 0.271),
                    (0.657, 0.249),
                    (0.876, 0.211),
                    (1, 0.267),
                ]
            ]
            radius = w * (0.212 if hunter else 0.147)
            flute(
                pts,
                [radius * v for v in (1.683, 1.222, 1, 0.891, 0.537)],
                c,
                [h * t for t in (0.431, 0.261, ball * 0.89, 0.192, 0.113)],
                right=X,
                n=8,
            )
            if not webbed:
                hook = 0.30 if hunter else 0.119
                end = (x * (1 + hook), y * (1 + hook), (0.069 if hunter else 0.035) * h)
                path = [pts[3], (x, y, 0.557 * h if hunter else 0.318 * h), end]
                lock(
                    path,
                    radius * 0.91,
                    "3b2c2c" if hunter else "f1c17a",
                    thick=0.883,
                    n=6,
                    steps=4,
                    root=0.875,
                )


def bird_legs(
    x,
    y,
    high,
    ankle,
    r,
    w,
    c,
    plume,
    travel,
    webbed=False,
    hunter=False,
    toes=3,
    offset=0,
    scale=0.217,
):
    for s in sides:
        name = "Leg" + sign(s)
        hip = V((x * s, y, high))
        knee = V(
            (
                x * s,
                y + (high - ankle) * scale + offset * 0.46,
                0.558 * high + 0.442 * ankle,
            )
        )
        lower = V((x * s, y + offset, ankle))
        joint = "Hock" + sign(s)
        foot = "Ankle" + sign(s)
        sole = "Foot" + sign(s)
        with limb(name, hip, "x", [-65, 65]):
            flute(
                [hip.lerp(knee, t) for t in (-0.18, 0.098, 0.421, 0.71, 0.942, 1.112)],
                [r * v for v in (1.813, 2.559, 2.033, 1.651, 1.186, 0.468)],
                plume,
                n=10,
                colors=[plume] * 4 + [c, c],
            )
            with limb(joint, knee, "x", [-84, 84]):
                flute(
                    [
                        knee.lerp(lower, t)
                        for t in (-0.131, -0.027, 0.117, 0.299, 0.721, 0.95, 1.11)
                    ],
                    [r * v for v in (0.569, 1.267, 1.01, 0.89, 0.82, 1.027, 0.702)],
                    c,
                    n=9,
                )
                if high > 0.161:
                    for t in (0.614, 0.716, 0.817):
                        ring(
                            knee.lerp(lower, t),
                            0.824 * r,
                            0.100 * r,
                            tone(c, 0.851),
                            axis=lower - knee,
                            n=9,
                            k=4,
                        )
                with limb(foot, lower, "x", [-68, 68]):
                    with at((s * x, lower.y, 0)):
                        talons(w, ankle, c, webbed, hunter, toes)
                        socket(sole)
        gait = source.model.info.setdefault("stride", {"travel": travel, "chains": []})
        gait["chains"].append(
            dict(
                hip=name, knee=joint, ankle=foot, sole=sole, phase=0.5 if s > 0 else 0.0
            )
        )


def plume(path, w, c, shade=None, right=X, thick=0.29, shaft=False, soft=True):
    line = bez(path, 6)
    radii = [
        w * k
        for k in (
            (0.229, 0.647, 0.896, 1, 0.892, 0.714, 0.267)
            if soft
            else (0.217, 0.621, 0.864, 1, 0.874, 0.563, 0.047)
        )
    ]
    flute(
        line,
        radii,
        c,
        [a * thick for a in radii],
        right,
        8,
        q=0.812,
        colors=[
            tone(c, 0.792),
            tone(c, 0.885),
            c,
            c,
            c,
            shade or tint(c, ivory, 0.069),
            shade or tint(c, ivory, 0.165),
        ],
    )
    if shaft:
        a0, b0 = V(line[0]), V(line[-1])
        d0 = (b0 - a0).cross(V(right)).normalized()
        flute(
            [p + d0 * thick * r * 0.975 for p, r in zip(line[:-1], radii[:-1])],
            [w * f for f in (0.037, 0.064, 0.081, 0.067, 0.062, 0.043)],
            mix(c, ivory, 0.346),
            n=5,
        )


def mantle(center, size, s, c, primary, secondary, flash=None, yaw=0.016):
    """Fold the quills from wrist to tail. The leading edge overlaps the chest."""
    w, l, h = size
    root = V(center) + V((0, -l * 0.48, h * 0.33))
    with limb("Wing" + sign(s), root, "y", [-23, 3] if s > 0 else [-3, 23]):
        with at(center, (0.18, 0, s * yaw), (w * s, l, h)):
            barrel(
                [
                    (-0.848, 0.198, 0.278, 0.054),
                    (-0.766, 0.677, 0.59, 0.018),
                    (-0.436, 0.96, 0.876, 0.0),
                    (-0.108, 1, 0.932, -0.042),
                    (0.198, 0.903, 0.823, 0.015),
                    (0.472, 0.736, 0.623, 0.078),
                    (0.723, 0.517, 0.452, 0.193),
                    (0.914, 0.07, 0.089, 0.277),
                ],
                c,
                n=12,
            )
            for j in range(5):
                z = 0.641 - 0.247 * j
                plume(
                    [
                        (0.667, -0.183, z * 0.714),
                        (0.959, 0.229, z),
                        (0.31, 0.81, z + 0.125),
                        (-0.168, 1.398 - 0.101 * j, 0.438 + 0.142 * z),
                    ],
                    0.202,
                    primary,
                    flash if j == 3 else primary,
                    right=Z,
                    thick=0.94,
                    soft=False,
                )
            for j in range(4):
                z = 0.559 - 0.291 * j
                plume(
                    [
                        (0.699, -0.469, z * 0.466),
                        (1.194, -0.052, z * 0.86),
                        (0.813, 0.384, z + 0.081),
                        (0.469, 0.678 - 0.054 * j, z + 0.182),
                    ],
                    0.196,
                    secondary,
                    flash if j in [1, 2] else secondary,
                    right=Z,
                    thick=0.81,
                )
            for j in range(3):
                z = 0.292 - 0.292 * j
                plume(
                    [
                        (0.783, -0.51, z * 0.841),
                        (1.052, -0.282, z),
                        (1, -0.046 + 0.084 * j, z - 0.083),
                    ],
                    0.179,
                    tint(c, ivory, 0.071 * (j + 1)),
                    right=Z,
                    thick=0.579,
                )


def bill(p, size, c, hook=0, broad=False):
    w, d, h = size
    with at(p, scale=size):
        if broad:
            profile = [
                (-1, 0.372, 0.148, 0.016),
                (-0.941, 0.789, 0.277, 0.052),
                (-0.767, 1, 0.363, 0.064),
                (-0.453, 0.947, 0.466, 0.115),
                (-0.249, 0.844, 0.667, 0.236),
                (0.036, 0.852, 0.856, 0.266),
                (0.117, 0.651, 0.69, 0.21),
            ]
        else:
            profile = [
                (-1, 0.063, 0.096, -hook),
                (-0.841, 0.382, 0.272, -0.333 * hook),
                (-0.499, 0.676, 0.478, 0.172),
                (-0.255, 0.869, 0.633, 0.186),
                (-0.092, 1, 0.76, 0.219),
                (0.172, 0.572, 0.607, 0.284),
            ]
        barrel(
            profile,
            c,
            n=14,
            q=0.853,
            warp=lambda p, i, a: (p.x, p.y, p.z if p.z > 0 else p.z * 0.586),
            shade=lambda p, i, a: tint(c, "f9df6b", 0.266 * max(p.z, 0)),
        )
        with at((0, 0, -0.268), (0.076, 0, 0), (0.947, 0.949, 0.621)):
            barrel(
                [(y, w, h, -0.42 * z) for y, w, h, z in profile],
                tone(c, 0.889),
                n=12,
                q=0.911,
            )
        f = probe()
        for s in sides:
            p, _ = f((s * 0.469, -0.264, 4), (0, 0, -1))
            if p:
                ell(p, (0.131, 0.075, 0.058), "8c4925", (-0.242, s * 0.461, 0), n=8)


def golden_hen():
    russet = "b75528"
    saffron = "e8933e"
    plum = "423339"
    bird_legs(0.071, 0.026, 0.234, 0.042, 0.015, 0.063, "e38e21", russet, 0.101)
    barrel(
        [
            (-0.285, 0.069, 0.077, 0.349),
            (-0.247, 0.139, 0.135, 0.322),
            (-0.136, 0.179, 0.182, 0.311),
            (0.002, 0.196, 0.196, 0.309),
            (0.106, 0.176, 0.178, 0.313),
            (0.19, 0.138, 0.133, 0.344),
            (0.263, 0.087, 0.059, 0.401),
            (0.292, 0.021, 0.021, 0.416),
        ],
        russet,
        n=20,
        shade=lambda p, i, a: tint(russet, saffron, 0.055 - 2.042 * p.y + 0.237 * p.z),
    )
    for s in sides:
        mantle(
            (s * 0.146, 0.033, 0.318),
            (0.064, 0.212, 0.129),
            s,
            "bf5f2c",
            "643334",
            "df8034",
            "ffcb75",
            0.021,
        )
    with limb("Tail", (0, 0.163, 0.376), "x", [-16, 18]):
        for j in range(7):
            k = (j - 3) / 3
            i = abs(k)
            path = [
                (0.05 * k, 0.118, 0.299),
                (0.078 * k, 0.198, 0.441),
                (0.122 * k, 0.237, 0.517),
                (0.101 * k, 0.333 + 0.067 * i, 0.611 - 0.143 * i),
            ]
            plume(
                path,
                0.061,
                "214943" if j % 3 == 0 else plum,
                "476259" if i > 0.65 else plum,
                right=(1, 0.49 * k, 0.045 * k),
                thick=0.474,
                shaft=True,
            )
        for s in sides:
            for j in range(3):
                plume(
                    [
                        (0.064 * s, 0.101, 0.33),
                        (0.119 * s, 0.232, 0.431),
                        (0.087 * s, 0.259 + j * 0.035, 0.522 - j * 0.049),
                    ],
                    0.039,
                    russet,
                    saffron,
                    right=Z,
                    thick=0.674,
                )
    sections(
        [
            (0.252, 0.073, 0.089, -0.119),
            (0.314, 0.141, 0.138, -0.121),
            (0.378, 0.156, 0.146, -0.129),
            (0.477, 0.123, 0.119, -0.158),
            (0.536, 0.102, 0.09, -0.155),
        ],
        saffron,
        18,
        shade=lambda p, i, a: tint(saffron, russet, 1 - (p.z - 0.202) * 3.138),
    )
    for j in range(13):
        t = j * T / 13
        plume(
            [
                (0, -0.149, 0.493),
                rad(t, 0.183, 0.374) + V((0, -0.127, 0)),
                rad(t, 0.159, 0.313 + 0.022 * (j % 2)) + V((0, -0.112, 0)),
            ],
            0.045,
            saffron,
            "d67a31",
            right=(-sin(t), cos(t), 0),
            thick=0.719,
            soft=False,
        )
    with resthead(
        (0, -0.17, 0.496), (0, -0.131, 0.411), (-0.037, 0.051, 0.161), arc=42
    ):
        sections(
            [
                (-0.108, 0.045, 0.052),
                (-0.086, 0.101, 0.091),
                (-0.049, 0.133, 0.115),
                (0.012, 0.136, 0.123),
                (0.067, 0.116, 0.107),
                (0.101, 0.074, 0.079),
                (0.117, 0.034, 0.027),
            ],
            "f3af57",
            n=22,
        )
        f = probe()
        eyeset(
            f,
            0.084,
            0.023,
            0.0251,
            iris="b66220",
            yaw=0.791,
            tilt=0.081,
            h=1.049,
            sclera=0,
        )
        for s in sides:
            oval_form(
                (0.029 * s, -0.116, -0.076),
                (0.029, 0.027, 0.052),
                cherry,
                (-0.168, -s * 0.038, 0),
                n=12,
                warp=lambda v: (v.x * (1 - 0.31 * v.z), v.y, v.z),
            )
            plume(
                [
                    (0.097 * s, 0.009, 0.007),
                    (0.157 * s, 0.028, -0.023),
                    (0.137 * s, 0.058, -0.04),
                ],
                0.032,
                "be4a2c",
                ivory,
                right=Z,
                thick=0.719,
            )
        bill((0, -0.112, -0.002), (0.057, 0.095, 0.049), "f39a16", 0.281)
        pts = []
        for j in range(40):
            u = j / 39
            pts.append(
                (
                    -0.018 * sin(3.814 * u),
                    -0.103 + 0.211 * u,
                    0.086 + 0.038 * sin(P * u) + 0.016 * abs(sin(P * 5 * u)) ** 0.57,
                )
            )
        flute(
            pts,
            [0.019 + 0.016 * sin(P * j / 39) for j in range(40)],
            "cb3835",
            ry=[0.024 + 0.025 * sin(P * j / 39) for j in range(40)],
            n=10,
        )
        for j in range(5):
            p0 = pts[4 + 8 * j]
            lock(
                [
                    p0,
                    V(p0) + V((0.009, 0.006, 0.038)),
                    V(p0) + V((0.011, 0.033, 0.078 + 0.017 * sin(j))),
                ],
                0.033,
                "df3831",
                thick=0.789,
                right=Y,
                n=8,
                steps=4,
                tip=0.337,
            )
    bounds_body((0, -0.015, 0.313), (0.339, 0.422, 0.339))
    bounds_body((0, -0.17, 0.492), (0.217, 0.204, 0.221), key="Head")
    edit(
        "Scallop a continuous crimson comb above a two-part beak. Tuck copper feathers over barred wing tips and tier the dark bottle-green tail. Give each toe a curved nail and a walking joint."
    )


def mallard():
    bronze = "974624"
    plume_green = "176450"
    silver = "cbc5ab"
    bird_legs(
        0.086, 0.033, 0.239, 0.04, 0.016, 0.079, "eb892b", silver, 0.112, webbed=True
    )
    barrel(
        [
            (-0.271, 0.066, 0.06, 0.313),
            (-0.251, 0.118, 0.094, 0.309),
            (-0.19, 0.16, 0.159, 0.273),
            (-0.091, 0.183, 0.166, 0.255),
            (0.04, 0.181, 0.155, 0.246),
            (0.184, 0.145, 0.128, 0.249),
            (0.26, 0.091, 0.077, 0.257),
            (0.317, 0.062, 0.032, 0.286),
        ],
        silver,
        22,
        shade=lambda p, i, a: tint(
            "e7ddc1" if p.z < 0.23 else "ada48b", bronze, (-p.y - 0.027) * 12.11
        ),
    )
    sections(
        [
            (0.29, 0.063, 0.075, -0.146),
            (0.333, 0.095, 0.103, -0.149),
            (0.377, 0.101, 0.108, -0.163),
            (0.402, 0.092, 0.099, -0.168),
            (0.443, 0.088, 0.094, -0.174),
            (0.488, 0.081, 0.083, -0.184),
        ],
        bronze,
        18,
        shade=lambda p, i, a: bronze if i < 3 else plume_green,
    )
    cyl((0, -0.167, 0.401), 0.106, 0.032, white, n=22, b=0.004, r2=0.104)
    for s in sides:
        mantle(
            (s * 0.13, 0.066, 0.284),
            (0.072, 0.231, 0.101),
            s,
            "937958",
            "463934",
            "485679",
            "587fba",
            0.109,
        )
        plume(
            [
                (0.183 * s, 0.029, 0.322),
                (0.195 * s, 0.145, 0.313),
                (0.089 * s, 0.256, 0.273),
            ],
            0.017,
            "fff0d6",
            right=Z,
            thick=0.463,
        )
    with limb("Tail", (0, 0.211, 0.263), "x", [-21, 24]):
        for j in range(5):
            x = 0.036 * (j - 2)
            plume(
                [
                    (x, 0.172, 0.243),
                    (x, 0.27, 0.24),
                    (x, 0.37 - 0.011 * abs(j - 2), 0.312),
                ],
                0.037,
                "383136" if j in (1, 2, 3) else ivory,
                thick=0.448,
            )
        brush(
            [
                (0, 0.263, 0.304),
                (0, 0.354, 0.351),
                (0, 0.292, 0.419),
                (0, 0.251, 0.343),
            ],
            0.017,
            "214439",
            n=9,
            k=11,
        )
    with resthead(
        (0, -0.196, 0.527), (0, -0.185, 0.406), (-0.026, 0.039, 0.381), arc=51
    ):
        sections(
            [
                (-0.124, 0.054, 0.078),
                (-0.091, 0.117, 0.123),
                (-0.046, 0.146, 0.144),
                (0.019, 0.151, 0.149),
                (0.084, 0.122, 0.129, 0.013),
                (0.119, 0.075, 0.094, 0.021),
                (0.135, 0.03, 0.039, 0.02),
            ],
            plume_green,
            n=22,
            shade=lambda p, i, a: tint(
                "12393e", "1f9377", 0.917 * exp(-(((p.z - 0.015) / 0.086) ** 2))
            ),
        )
        f = probe()
        eyeset(f, 0.095, 0.026, 0.0278, sclera=0, yaw=0.724, iris="a67028", lash=0.085)
        bill((0, -0.119, -0.026), (0.1, 0.168, 0.052), "ffb229", broad=True)
    note(waterline=0.221, paddle=["Leg_L", "Leg_R"])
    bounds_body((0, 0.012, 0.253), (0.348, 0.481, 0.256))
    bounds_body((0, -0.209, 0.517), (0.256, 0.287, 0.238), key="Head")
    edit(
        "Shade the green head through a petrol-blue crown. Curl the drake feather above a layered tail and set a cobalt panel into the folded wing. Add webbed toes and a swimming datum."
    )


def goose():
    c = "fff8ea"
    gray = "ded9c8"
    feet = "ed7922"
    bird_legs(
        0.113,
        0.056,
        0.413,
        0.059,
        0.023,
        0.104,
        feet,
        c,
        0.201,
        webbed=True,
        scale=0.193,
    )
    barrel(
        [
            (-0.381, 0.047, 0.071, 0.561),
            (-0.334, 0.153, 0.166, 0.516),
            (-0.221, 0.223, 0.228, 0.482),
            (-0.041, 0.273, 0.237, 0.452),
            (0.146, 0.26, 0.213, 0.447),
            (0.311, 0.196, 0.178, 0.468),
            (0.465, 0.082, 0.078, 0.543),
            (0.508, 0.038, 0.024, 0.6),
        ],
        c,
        n=24,
        q=0.914,
        shade=lambda p, i, a: tint(c, "e7c6a1", 0.169 + 0.158 * max(0, sin(a))),
    )
    flute(
        [
            (0, -0.19, 0.456),
            (0, -0.256, 0.552),
            (0, -0.343, 0.651),
            (0, -0.371, 0.754),
            (0, -0.374, 0.858),
            (0, -0.332, 0.979),
            (0, -0.326, 1.069),
            (0, -0.349, 1.141),
        ],
        [0.164, 0.154, 0.127, 0.109, 0.098, 0.099, 0.109, 0.099],
        c,
        n=18,
        colors=[gray, "f5f0dc", c, c, c, c, c, gray],
    )
    for s in sides:
        mantle(
            (s * 0.199, 0.076, 0.483),
            (0.085, 0.316, 0.179),
            s,
            c,
            gray,
            "f2eddf",
            "fff9ee",
            0.066,
        )
        for j in range(3):
            plume(
                [
                    (0.231 * s, -0.043, 0.5),
                    (0.311 * s, 0.079, 0.563),
                    (0.247 * s, 0.271, 0.615 - 0.045 * j),
                ],
                0.036,
                gray,
                c,
                right=Z,
                thick=0.644,
            )
    with limb("Tail", (0, 0.336, 0.51), "x", [-18, 28]):
        for j in range(5):
            x = 0.054 * (j - 2)
            plume(
                [
                    (x, 0.27, 0.464),
                    (x, 0.472, 0.542),
                    (x, 0.557 - 0.014 * abs(j - 2), 0.697 - 0.043 * abs(j - 2)),
                ],
                0.061,
                gray,
                c,
                thick=0.672,
            )
    with resthead(
        (0, -0.361, 1.119), (0, -0.337, 1.029), (0.103, 0.116, -0.218), arc=63
    ):
        oval_form(
            O,
            (0.152, 0.169, 0.157),
            c,
            n=22,
            q=0.947,
            warp=lambda p: (p.x * (1 - 0.093 * p.z), p.y + 0.122 * p.z, p.z),
        )
        f = probe()
        eyeset(f, 0.114, 0.037, 0.0236, iris="527180", h=1.178, yaw=0.883, lash=0.135)
        for s in sides:
            stroke(
                f,
                [(s * 0.081, 0.069), (s * 0.126, 0.091), (s * 0.131, 0.067)],
                0.005,
                "ba8f5d",
            )
        bill((0, -0.138, -0.024), (0.099, 0.179, 0.072), "ed8a23", broad=True)
        oval_form((0, -0.14, 0.029), (0.054, 0.047, 0.04), orange, n=10)
    note(waterline=0.394, paddle=["Leg_L", "Leg_R"])
    bounds_body((0, 0.034, 0.459), (0.503, 0.693, 0.369))
    bounds_body((0, -0.341, 0.802), (0.181, 0.193, 0.463))
    bounds_body((0, -0.393, 1.119), (0.26, 0.351, 0.258), key="Head")
    edit(
        "Turn a tall S-shaped neck over a deep keel and broad webbed feet. Layer warm ivory coverts, upturned tail quills and a split orange bill on a tracking head."
    )
