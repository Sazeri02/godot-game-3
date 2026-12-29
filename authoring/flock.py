"""The orchard mascots and herd. Full scale fits both Bluebell and the pasture."""

from pelt import *
from screenprint import illustrated
import numpy as np


def checked_pad():
    """Bias a down-filled cushion under the two cinch straps. The woven tile
    follows the six curved panels and folds around the same edge on every side.
    """
    sheet = Print("fffae8", 192, aa=1)
    y, x = np.indices((192, 192))
    a = (x + 24) % 96
    b = (y + 24) % 96
    colors = np.array([[246, 227, 196], [231, 127, 118], [192, 43, 56]])
    shade = colors[(a < 48).astype(int) + (b < 48).astype(int)]
    noise = np.random.default_rng(1021).normal(0, 4.7, x.shape)
    threads = (
        6.1 * np.sin(x * 1.51) + 7.5 * np.cos(y * 1.64) + 12.3 * np.sin((x + y) * 1.53)
    )
    sheet.canvas[:] = np.clip(shade + (noise + threads)[:, :, None], 0, 255)
    half = V((0.747, 0.794, 0.186))
    radius = 0.158

    def form(q):
        p = V([a * b for a, b in zip(half, q)])
        c = V([max(radius - v, min(v - radius, r)) for v, r in zip(half, p)])
        nor = (p - c).normalized()
        p = c + radius * nor
        a, b, d = q
        dip = exp(-(((abs(p.x) - 0.518) / 0.074) ** 2))
        p.z += (
            0.186
            + 0.018 * max(d, 0) * (1 - a * a) * (1 - b * b)
            - dip * 0.029 * max(d, 0)
            + 0.028 * dip * max(-d, 0)
        )
        p.y -= 0.015 * dip * b**5
        p.x += 0.012 * (1 - b * b) * (1 - d * d) * a
        return p, nor

    for side in sides:
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            verts = []
            coords = []
            norms = []
            faces = []
            counts = (22, 22, 8)
            nx, ny = counts[j], counts[k]
            for v in range(ny + 1):
                for u in range(nx + 1):
                    q = [side] * 3
                    q[j] = u * 2 / nx - 1
                    q[k] = v * 2 / ny - 1
                    p, nor = form(q)
                    verts.append(p)
                    norms.append(nor)
                    coords.append(
                        (
                            q[j] * (1.75 if j != 2 else 0.5),
                            q[k] * (1.75 if k != 2 else 0.5),
                        )
                    )
                    if u and v:
                        m = len(verts) - 1
                        f = (m - nx - 2, m - nx - 1, m, m - 1)
                        faces.append(f if side > 0 else f[::-1])
            obj = source.model.active
            if not hasattr(obj, "mapping"):
                obj.mapping = {}
            obj.mapping[len(obj.v)] = coords
            mesh(verts, faces, "Iffffff", norms)
    for s in sides:
        path = []
        for i in range(4):
            for j in range(22):
                v = j / 11 - 1
                p, nor = form([*((v, -1), (1, v), (-v, 1), (-1, -v))[i], 0.052 * s])
                path.append(p + 0.0006 * nor)
        tube(path, 0.0064, "f5ba98" if s > 0 else wine, 6, True)
    strap = "Ff99224"
    for side in sides:
        x0 = side * 0.518
        pts = []
        for j in range(4):
            for i in range(16):
                q = i / 8 - 1
                y, z = [(q, 1), (1, -q), (-q, -1), (-1, q)][j]
                p, nor = form((x0 / half.x, y, z))
                pts.append(p + nor * 0.014)
        # Loop the belt without duplicate end caps.
        rings = []
        for i, p in enumerate(pts):
            normal0 = (
                (pts[(i + 1) % len(pts)] - pts[i - 1])
                .normalized()
                .cross(V(X))
                .normalized()
            )
            rings.append(
                [
                    p + sgn * 0.055 * V(X) + 0.012 * d * normal0
                    for sgn, d in ((1, 1), (-1, 1), (-1, -1), (1, -1))
                ]
            )
        skin(rings, strap, cap=False, closed=True, flat=True)
        for s in sides:
            with at((x0, 0.794 * s, 0.175), (0, 0, 0 if s < 0 else P)):
                gasket((0, -0.022, 0), 0.155, 0.136, 0.026, 0.0175, gilt, n=3)
                stick((-0.078, -0.032, -0.005), (0.078, -0.032, -0.005), 0.013, brass)
                box(
                    (0, -0.033, -0.068),
                    (0.106, 0.023, 0.143),
                    strap,
                    0.009,
                    (0.031, 0, 0),
                )
                box((0, -0.046, -0.074), (0.091, 0.009, 0.018), "dc6c21", 0.003)
                disk((0, -0.045, -0.03), 0.011, 0.009, gilt, n=10)
        socket("Strap" + sign(side), (x0, -0.804, 0.181))


def sleeping_bear():
    from pods import skids

    skids(1.421, 1.483, "M386b6e")
    press(
        (0, 0, 0.209),
        [
            (-0.042, 1.394, 1.472, 0.129),
            (-0.018, 1.443, 1.497, 0.132),
            (0.032, 1.445, 1.493, 0.127),
            (0.046, 1.405, 1.457, 0.124),
        ],
        "F317879",
    )
    press(
        (0, 0, 0.26),
        [
            (-0.014, 1.444, 1.502, 0.127),
            (0.014, 1.479, 1.528, 0.132),
            (0.025, 1.445, 1.491, 0.14),
        ],
        "Fe4b268",
    )
    for s in sides:
        for t in sides:
            with at((0.52 * s, 0.75 * t, 0.216), (0, 0, 0 if t < 0 else P)):
                box(O, (0.129, 0.036, 0.125), brass, 0.016)
                disk((0, -0.018, 0), 0.029, 0.013, iron, n=10)
                disk((0, -0.024, 0), 0.018, 0.01, steel, n=7)
    socket("Pad")
    with at((0, 0, 0.284)):
        dozing()
    bounds_body((0, 0, 0.152), (1.419, 1.474, 0.303))


def dozing():
    checked_pad()
    note(transport={"1": dict(carrier="Deck", cargo="Pad", turn=180, stow=[])})
    fur = nap("8e452a")
    light = nap("a85931")
    toffee = nap("fac992")
    inside = nap("67382c")
    with limb("Breathing", (0, 0.161, 0.502), "y", [0, 0.024], "slide"):
        barrel(
            [
                (-0.55, 0.083, 0.063, 0.693, 0.085),
                (-0.487, 0.336, 0.24, 0.733, 0.056),
                (-0.342, 0.503, 0.379, 0.753, 0.009),
                (-0.179, 0.57, 0.429, 0.762, -0.017),
                (-0.018, 0.604, 0.486, 0.795, -0.026),
                (0.192, 0.611, 0.521, 0.832, -0.048),
                (0.369, 0.593, 0.508, 0.818, -0.053),
                (0.554, 0.531, 0.425, 0.791, -0.053),
                (0.688, 0.414, 0.311, 0.789, -0.048),
                (0.775, 0.251, 0.187, 0.749, -0.029),
                (0.809, 0.082, 0.073, 0.721, -0.016),
            ],
            fur,
            n=32,
            q=0.89,
            shade=lambda p, i, a: tint(
                fur, light, 0.36 + 0.438 * (-sin(a)) - 0.319 * p.y
            ),
            warp=lambda p, i, a: (p.x, p.y, max(p.z, 0.341 + 0.026 * abs(p.x))),
        )
        for s in sides:
            oval_form(
                (s * 0.437 - 0.052, 0.391, 0.553),
                (0.193, 0.305, 0.189),
                fur,
                (0.196, 0, 0.185 * s),
                n=18,
                q=0.934,
            )
        with limb("Tail", (-0.229, 0.709, 0.701), "x", [-18, 18]):
            oval_form(
                (-0.264, 0.746, 0.776),
                (0.153, 0.145, 0.141),
                light,
                n=16,
                warp=lambda v: (v.x * (1 + 0.115 * v.z), v.y + 0.26 * v.z, v.z),
            )
        with resthead(
            (0.086, -0.496, 0.814), (0.033, -0.295, 0.779), (-0.039, 0.21, 0.23), arc=6
        ):
            sections(
                [
                    (-0.309, 0.087, 0.107, -0.031),
                    (-0.278, 0.238, 0.215, -0.038),
                    (-0.207, 0.352, 0.289, -0.029),
                    (-0.104, 0.401, 0.33, -0.011),
                    (0.003, 0.404, 0.354),
                    (0.112, 0.378, 0.334, 0.011),
                    (0.196, 0.317, 0.285, 0.015),
                    (0.257, 0.231, 0.227, 0.02),
                    (0.299, 0.145, 0.148, 0.028),
                    (0.317, 0.061, 0.063, 0.031),
                ],
                light,
                32,
                q=0.968,
                shade=lambda p, i, a: tint(
                    light, fur, 0.117 - 0.811 * p.z + 0.227 * p.y
                ),
            )
            headface = probe()
            for s in sides:
                round_ear(
                    (s * 0.267, 0.013, 0.213),
                    (0.132, 0.146, 0.135),
                    light,
                    inside,
                    (-0.17, s * 0.384, 0.28 * s),
                    22,
                )
                stroke(
                    headface,
                    [
                        (0.113 * s, 0.092),
                        (0.13 * s, 0.028),
                        (0.207 * s, 0.013),
                        (0.247 * s, 0.072),
                    ],
                    0.0126,
                    "2a1a1c",
                    13,
                    8,
                    (0.394, 0.419),
                )
            k = len(hull("Head").f)
            with at((0.0, -0.314, -0.069), (0.082, 0, 0)):
                oval_form(
                    O,
                    (0.207, 0.127, 0.16),
                    toffee,
                    q=0.921,
                    n=28,
                    m=14,
                    warp=lambda v: (v.x * (1 - 0.147 * v.z), v.y, v.z),
                )
                chin = probe(first=k)
                stroke(
                    chin,
                    [
                        (-0.011, -0.03),
                        (-0.003, -0.087),
                        (-0.085, -0.103),
                        (-0.108, -0.048),
                    ],
                    0.0083,
                    "482624",
                    13,
                    7,
                    tips=(0.62, 0.16),
                )
                snout(
                    (0.006, -0.108, 0.038),
                    0.101,
                    0.076,
                    0.068,
                    "512c25",
                    (-0.133, 0.05, 0),
                )
    for s in sides:
        with limb("Paw" + sign(s), (0.414 * s, -0.24, 0.715), "x", [-3.8, 2.3]):
            with at(
                (0.249 * s + 0.033, -0.683, 0.499), (0.106, -s * 0.099, -0.417 * s)
            ):
                # Continuous elbow, wrist, pads and tapered toe knuckles.
                barrel(
                    [
                        (-0.204, 0.05, 0.055, 0.006),
                        (-0.193, 0.112, 0.106, 0.018),
                        (-0.157, 0.16, 0.133, 0.024),
                        (-0.104, 0.181, 0.156, 0.017),
                        (-0.021, 0.177, 0.163, 0.013),
                        (0.098, 0.175, 0.155, 0.01, 0.021 * s),
                        (0.22, 0.187, 0.175, 0.062, 0.064 * s),
                        (0.36, 0.205, 0.203, 0.142, 0.079 * s),
                        (0.497, 0.169, 0.175, 0.158, 0.056 * s),
                        (0.599, 0.057, 0.046, 0.16),
                    ],
                    fur,
                    n=24,
                    q=0.867,
                    shade=lambda p, i, a: tint(
                        fur, light, 0.49 - 0.476 * p.y + 0.246 * (-sin(a))
                    ),
                    warp=lambda p, i, a: (
                        p.x,
                        p.y
                        + 0.013
                        * (1 + 0.73 * cos(p.x * 59))
                        * exp(-(((p.y + 0.202) / 0.045) ** 2)),
                        p.z,
                    ),
                )
                face = probe()
                for dx in (-0.047, 0.052):
                    stroke(
                        face,
                        [
                            (dx * 0.78, 0.095),
                            (dx, 0.022),
                            (dx * 1.32, -0.066),
                            (dx * 1.36, -0.117),
                        ],
                        0.0069,
                        "6d3728",
                        11,
                        6,
                    )
    bounds_body((0, 0, 0.188), (1.483, 1.596, 0.376))
    bounds_body((0, 0.081, 0.813), (1.212, 1.405, 0.813), key="Breathing")
    note(
        placement="Turn 180 degrees at Mount_Deck on 0001 to face over the tailgate.",
        fit="0001",
        nocturnal=True,
    )
    edit(
        "Set a breathing chestnut bear across a compressed woven cushion. Reclined head, cupped ears, smile, scalloped paws and buckled webbing follow the bend of a padded, fork-ready ranger stretcher."
    )


def wool_lock(p, d, c, rot=None, whorl=False):
    """Overlapping scallops. Lead locks have a curl folded into the outside."""
    with at(p, rot, d):
        oval_form(
            O,
            (1, 1, 1),
            c,
            q=0.929,
            n=11,
            m=6,
            warp=lambda v: v * (1 + 0.039 * sin(atan2(v.x, v.y) * 5) * cos(v.z * 4)),
            shade=lambda v: tint(c, "c5a183", 0.045 + 0.084 * max(0, -v.z)),
        )
        if whorl:
            face = probe(first=len(source.model.active.f) - 66)
            path = []
            for j in range(16):
                t = j * 0.382 - 0.71
                r = 0.115 + 0.51 * j / 15
                path.append(decal(face, r * cos(t), r * sin(t), 0.012))
            flute(
                path,
                [0.012 + 0.076 * sin(P * u / 15) ** 0.553 for u in range(16)],
                tint(c, "c4a788", 0.311),
                right=Y,
                n=5,
            )


def buttercup():
    bloom = nap("fff3d8")
    wool = nap("f9e8c3")
    dark = nap("493337")
    cheeks = nap("684642")
    stance(
        [
            (0.201, -0.307, 0.523, 0.071, 0.046, 0.062, -0.012, 0.176, 1.16),
            (0.199, 0.347, 0.557, 0.072, 0.049, 0.067, 0.029, 0.187, 1.31),
        ],
        0.199,
        dark,
        "372835",
        upper=dark,
    )
    barrel(
        [
            (-0.483, 0.099, 0.131, 0.644),
            (-0.411, 0.241, 0.258, 0.649),
            (-0.278, 0.297, 0.321, 0.672),
            (-0.088, 0.334, 0.316, 0.663),
            (0.132, 0.334, 0.304, 0.671),
            (0.333, 0.329, 0.327, 0.681),
            (0.465, 0.275, 0.267, 0.665),
            (0.547, 0.155, 0.164, 0.68),
            (0.569, 0.045, 0.053, 0.682),
        ],
        wool,
        q=0.823,
        n=20,
    )
    for row0, (y, w, h, count, scale) in enumerate(
        [
            (-0.348, 0.202, 0.207, 8, 0.141),
            (-0.181, 0.233, 0.224, 8, 0.155),
            (0.04, 0.264, 0.246, 9, 0.149),
            (0.248, 0.236, 0.237, 9, 0.165),
            (0.413, 0.176, 0.194, 7, 0.161),
        ]
    ):
        for i in range(count):
            t = (i + 0.34 * (row0 % 2)) * T / count
            p = (
                w * cos(t),
                y + spread(-0.039, 0.039),
                0.677 + h * sin(t) + spread(-0.021, 0.021),
            )
            r = scale * spread(0.872, 1.102)
            size = (0.919 * r, 1.06 * r, 0.924 * r)
            angle = (
                0,
                -0.19,
                atan2(sin(t) * 0.28 + (0.55 if y < 0.1 else -0.42), cos(t)) + P * 0.5,
            )
            wool_lock(
                p, size, vary(bloom, 0.038), angle, i % 4 == 0 and abs(cos(t)) > 0.59
            )
    with limb("Tail", (0, 0.479, 0.64), "x", [-27, 26]):
        wool_lock(
            (0, 0.573, 0.582), (0.106, 0.139, 0.152), bloom, (0.452, 0.17, P), True
        )
    with resthead(
        (0.006, -0.5, 0.751), (0, -0.289, 0.714), (0.061, 0.128, 0.259), arc=25
    ):
        sections(
            [
                (-0.245, 0.063, 0.076, -0.164),
                (-0.222, 0.142, 0.132, -0.152),
                (-0.159, 0.184, 0.177, -0.137),
                (-0.078, 0.185, 0.217, -0.094),
                (0.016, 0.197, 0.215, -0.033),
                (0.118, 0.201, 0.186, 0.006),
                (0.185, 0.15, 0.145, 0.011),
                (0.21, 0.066, 0.051, 0.011),
            ],
            dark,
            n=24,
            q=0.905,
            shade=lambda p, i, a: tint(dark, cheeks, -p.y * 3.14 - 0.273),
        )
        f = probe()
        for s in sides:
            with limb("Ear" + sign(s), (0.151 * s, 0.016, 0.083), "z", [-21, 21]):
                ear(
                    (s * 0.159, 0.026, 0.106),
                    (0.172, 1.895 * s, -0.051 * s),
                    (0.094, 0.066, 0.254),
                    dark,
                    "c37c64",
                    -0.53,
                    0.167 * s,
                    tip=0.167,
                    n=16,
                )
            ell(
                decal(f, 0.058 * s, -0.118, 0.0025),
                (0.016, 0.009, 0.023),
                "2d1d23",
                (-0.251, 0.338 * s, 0.127 * s),
                n=10,
            )
        stroke(
            f,
            [(0.002, -0.156), (0.025, -0.194), (0.073, -0.182), (0.094, -0.164)],
            0.006,
            "291c21",
            tips=(0.21, 0.36),
        )
        eyeset(
            f,
            0.081,
            0.054,
            0.066,
            iris="885223",
            sclera=0.441,
            gaze=(-0.113, -0.039),
            yaw=0.315,
            sink=0.099,
            h=1.135,
        )
        for i, (x, y, z, r) in enumerate(
            [
                (-0.123, -0.071, 0.168, 0.095),
                (-0.027, 0.024, 0.197, 0.117),
                (0.113, 0.006, 0.161, 0.101),
                (-0.059, -0.125, 0.178, 0.102),
                (0.091, -0.126, 0.191, 0.086),
                (0.019, -0.151, 0.13, 0.068),
            ]
        ):
            wool_lock(
                (x, y, z),
                (r, r * 0.919, r * 0.84),
                bloom,
                (0, 0.08 * i, 0.21 * i - 0.3),
                i in (3, 4),
            )
    bounds_body((0, 0.017, 0.667), (0.722, 1.083, 0.631))
    bounds_body((0.008, -0.53, 0.751), (0.38, 0.428, 0.449), key="Head")
    edit(
        "Fold loose ringlets around an uneven fleece and sweeping forelock. Set the tilted face between cupped ears with a sideways glance, split toes and an articulated walk."
    )


def collar(center, radius, c=cherry, rot=None, tone_bell=gilt):
    """Inclined leather strap, riveted yoke and open flared cow bell."""
    with at(center, rot, radius):
        turned(
            O,
            [
                (0.942, -0.127),
                (1.003, -0.142),
                (1.032, -0.096),
                (1.032, 0.096),
                (0.998, 0.142),
                (0.933, 0.138),
            ],
            c,
            n=30,
            closed=True,
        )
        for z in (-0.091, 0.094):
            ring((0, 0, z), 1.032, 0.013, tone(c, 1.41), n=28, k=5)
        for a in (-1.14, -0.602, 0.008, 0.631, 1.078):
            for side in sides:
                with at(O, (0, 0, side * P / 2 + a)):
                    disk((0, -1.03, 0), 0.058, 0.033, gilt, n=8)
        box((0, -1.031, -0.12), (0.182, 0.101, 0.411), "8a472b")
        ring((0, -1.035, -0.267), 0.122, 0.036, brass, axis=X, n=14, k=7)
        with limb("Bell", (0, -1.039, -0.292), "z", [-31, 31]):
            with at((0, -1.069, -0.692)):
                profile = [
                    (0.228, -0.187),
                    (0.27, -0.183),
                    (0.274, -0.149),
                    (0.223, -0.103),
                    (0.178, 0.149),
                    (0.126, 0.252),
                    (0.072, 0.263),
                ]
                turned(O, profile, tone_bell, n=16, closed=False, cap=False)
                turned(
                    O,
                    [(0.059, 0.259), (0.135, 0.138), (0.192, -0.106), (0.228, -0.187)],
                    brass,
                    n=16,
                    cap=False,
                )
                cyl((0, 0, 0.251), 0.086, 0.032, tone_bell, n=12)
                ring((0, 0, 0.312), 0.088, 0.026, brass, axis=Y, k=5, n=12)
                ring((0, 0, -0.067), 0.222, 0.011, brass, k=5, n=16)
                cyl((0, 0, 0.016), 0.024, 0.459, brass, n=8)
                ell((0, 0, -0.2), 0.074, brass, n=9)


def dairy_nose(p, scale, c, nostril, rot=None, pig=False):
    """Rounded planar muzzle, rolled nostril edges, shaded wells."""
    with at(p, rot, scale):
        barrel(
            [
                (-1, 0.55, 0.512, 0),
                (-0.974, 0.813, 0.786),
                (-0.774, 0.953, 0.968),
                (-0.378, 1, 1),
                (0.279, 0.923, 0.898),
                (0.794, 0.533, 0.526),
            ],
            c,
            q=0.832,
            n=24,
            warp=lambda p, i, a: (
                p.x * (1 - 0.097 * p.z),
                p.y,
                p.z + 0.038 * cos(5 * p.x),
            ),
            shade=lambda p, i, a: tint(c, "b33b4f", 0.236 * max(0, -p.z)),
        )
        for s in sides:
            with at(
                (0.406 * s, -0.932, 0.094),
                (0.068, 0.192 * s, 0.064 * s),
                (0.165, 0.152, 0.357 if pig else 0.263),
            ):
                rings = []
                cols = []
                for r, y, col in [
                    (0.154, -0.886, nostril),
                    (0.667, -0.918, nostril),
                    (0.806, -1.189, tint(nostril, c, 0.307)),
                    (1, -1.12, tint(c, "ffe0b1", 0.085)),
                    (1.149, -0.53, c),
                    (1.06, 0.266, c),
                ]:
                    rings.append(
                        [
                            (r * cos(a), y, r * sin(a))
                            for a in [T * j / 12 for j in range(12)]
                        ]
                    )
                    cols.extend([pigment(col)[1]] * 12)
                obj = source.model.active
                start = len(obj.c)
                skin([r[::-1] for r in rings], c)
                obj.c[start:] = cols + cols[:12] + cols[-12:]


def daisy():
    milk = nap("fff6e2")
    dark = nap("413338")
    caramel = nap("9c664f")
    paper = Print("fff6e6", 512, 304, aa=2)
    patch = "403438"
    paper.fill(
        patch,
        round_loop(
            [
                (-13, 8),
                (5, 17),
                (12, 32),
                (11, 49),
                (23, 57),
                (39, 48),
                (41, 66),
                (33, 91),
                (38, 111),
                (-13, 111),
            ],
            7,
        ),
    )
    paper.fill(
        patch,
        round_loop(
            [
                (55, 112),
                (61, 92),
                (51, 74),
                (52, 64),
                (66, 58),
                (70, 32),
                (82, 22),
                (99, 50),
                (110, 48),
                (112, 119),
            ],
            8,
        ),
    )
    paper.fill(
        patch,
        round_loop(
            [(39, -9), (38, 26), (45, 34), (53, 26), (58, 11), (75, 6), (73, -14)], 6
        ),
    )
    paper.disk(patch, 88, 11, 5, 8)

    def hides(p, i, a):
        u = (p.y + 0.817) / 1.721
        v = (p.z - 0.311) / 1.155
        q = 0.67 + 2.34 * p.y
        return (
            0.031
            + u * 0.901
            + 0.027 * sin(q * 15 + p.z * 16)
            + 0.092 * p.x
            + 0.014 * sin(q * 6 - p.z * 21),
            0.093 + 0.778 * v + 0.038 * cos(p.x * 8 + p.y * 17),
        )

    barrel(
        [
            (-0.761, 0.091, 0.122, 0.99),
            (-0.721, 0.226, 0.257, 0.982),
            (-0.633, 0.327, 0.359, 0.959),
            (-0.473, 0.412, 0.434, 0.931),
            (-0.253, 0.433, 0.441, 0.921),
            (0.011, 0.446, 0.481, 0.893),
            (0.254, 0.451, 0.469, 0.876),
            (0.474, 0.462, 0.461, 0.911),
            (0.622, 0.411, 0.41, 0.943),
            (0.754, 0.301, 0.33, 0.927),
            (0.844, 0.118, 0.152, 0.932),
            (0.861, 0.052, 0.075, 0.931),
        ],
        "Iffffff",
        n=28,
        q=0.916,
        paint=hides,
    )
    stance(
        [
            (0.258, -0.472, 0.861, 0.116, 0.077, 0.103, -0.022, 0.143, 1.203, milk),
            (0.287, 0.526, 0.902, 0.124, 0.077, 0.105, 0.035, 0.161, 1.292, dark),
        ],
        0.362,
        milk,
        "3b2d37",
    )
    oval_form((0, 0.318, 0.507), (0.226, 0.249, 0.171), "efa998", q=0.892, n=14)
    for s in sides:
        for t in sides:
            flute(
                [
                    (0.103 * s, 0.306 + t * 0.103, 0.428),
                    (0.113 * s, 0.306 + t * 0.111, 0.391),
                    (0.137 * s, 0.302 + t * 0.129, 0.319),
                    (0.135 * s, 0.296 + t * 0.131, 0.296),
                ],
                [0.042, 0.04, 0.024, 0.016],
                "df8e85",
                n=8,
            )
    with limb("Tail", (0.0, 0.745, 1.141), "z", [-32, 23]):
        flute(
            [
                (0.0, 0.714, 1.171),
                (0.0, 0.837, 1.128),
                (0.021, 0.917, 0.901),
                (0.093, 0.963, 0.659),
                (0.16, 0.984, 0.498),
            ],
            [0.071, 0.052, 0.039, 0.026, 0.024],
            milk,
        )
        for i in range(4):
            lock(
                [
                    (0.141, 0.975, 0.547),
                    (0.161, 0.966, 0.401),
                    (0.175 + i * 0.032, 0.967, 0.266),
                    (0.124 + 0.062 * i, 1.042, 0.232 + 0.026 * sin(i)),
                ],
                0.055,
                dark,
                thick=1,
                right=Y,
                steps=6,
            )
    flute(
        [(0, -0.376, 0.88), (0, -0.523, 1.043), (0, -0.633, 1.144), (0, -0.739, 1.178)],
        [0.325, 0.334, 0.303, 0.215],
        milk,
        n=20,
    )
    collar((0, -0.618, 1.127), 0.328, "c5453d", (0.526, 0, 0))
    with resthead(
        (0, -0.879, 1.203), (0, -0.657, 1.191), (0.076, -0.083, 0.203), arc=23
    ):
        sections(
            [
                (-0.36, 0.109, 0.099, -0.141),
                (-0.314, 0.215, 0.19, -0.138),
                (-0.222, 0.259, 0.246, -0.111),
                (-0.111, 0.286, 0.262, -0.051),
                (0.038, 0.329, 0.281, -0.008),
                (0.136, 0.344, 0.274, 0.002),
                (0.237, 0.301, 0.228, 0.011),
                (0.285, 0.226, 0.185, 0.024),
                (0.318, 0.111, 0.108, 0.039),
            ],
            milk,
            n=32,
            q=0.862,
            shade=lambda p, i, a: (
                dark
                if p.x > 0.058 - 0.25 * p.z and p.y < 0.13 and p.z > -0.11 - 0.166 * p.x
                else milk
            ),
        )
        f = probe()
        for s in sides:
            with at(scale=(s, 1, 1)):
                flute(
                    [
                        (0.191, 0.034, 0.192),
                        (0.25, 0.036, 0.288),
                        (0.307, 0.048, 0.356),
                        (0.346, 0.068, 0.447),
                        (0.361, 0.056, 0.512),
                    ],
                    [0.097, 0.089, 0.068, 0.042, 0.007],
                    "efcb87",
                    n=14,
                    colors=["c59a62", "dbac64", "f4d399", "ffe8b6", "fff5da"],
                )
                with limb("Ear" + sign(s), (0.262, 0.005, 0.137), "z", [-23, 23]):
                    ear(
                        (0.25, 0.011, 0.122),
                        (0.14, 1.461, 0.105),
                        (0.115, 0.085, 0.327),
                        dark,
                        "e79083",
                        -1.04,
                        0.053,
                        n=16,
                    )
                    if s > 0:
                        with at((0.472, -0.079, 0.063), (0, -0.152, 0.039)):
                            poly(
                                [
                                    (-0.058, -0.058),
                                    (0.058, -0.058),
                                    (0.058, 0.034),
                                    (0.026, 0.073),
                                    (-0.026, 0.073),
                                    (-0.058, 0.034),
                                ],
                                0,
                                0.018,
                                gold,
                                F,
                            )
                            disk((0, -0.011, 0.046), 0.014, 0.013, brass, n=9)
                            digits((0, -0.011, -0.018), 22, 0.048, "623d35")
        eyeset(
            f,
            0.166,
            0.058,
            0.059,
            sclera=0.181,
            yaw=0.326,
            h=1.169,
            iris="63351c",
            gaze=(-0.067, -0.031),
            lash=0.126,
            edge="382627",
        )
        stroke(f, [(-0.091, -0.299), (0.004, -0.344), (0.097, -0.308)], 0.009, "7f3c3b")
        dairy_nose(
            (0.0, -0.276, -0.178),
            (0.31, 0.173, 0.155),
            "f4ae9d",
            "9e5251",
            (0.171, 0, 0),
        )
        for i in range(5):
            x = (i - 2) * 0.064
            lock(
                [
                    (x - 0.034, 0.032, 0.277),
                    (x - 0.012, -0.165, 0.421),
                    (x + 0.048, -0.246, 0.264),
                    (x + 0.045, -0.249, 0.134 + 0.013 * i + 0.037 * abs(i - 2)),
                ],
                0.041 + sin(i * 0.937) * 0.024,
                dark,
                thick=0.581,
                right=X,
            )
    bounds_body((0, 0.047, 0.905), (0.842, 1.485, 0.879))
    bounds_body((0, -0.946, 1.163), (0.571, 0.623, 0.601), key="Head")
    edit(
        "Lay asymmetric Holstein patches over the flank and eye. Flare the nostrils, turn the horns, cut the hoof clefts and suspend a clapper bell and numbered ear tag."
    )


def piglet():
    c = "f69f88"
    light = "ffb69c"
    freckle = "b94852"
    blush0 = "f58885"
    barrel(
        [
            (-0.239, 0.035, 0.032, 0.368),
            (-0.155, 0.168, 0.154, 0.342),
            (-0.052, 0.226, 0.216, 0.317),
            (0.1, 0.254, 0.235, 0.324),
            (0.217, 0.249, 0.217, 0.332),
            (0.314, 0.201, 0.189, 0.323),
            (0.352, 0.127, 0.123, 0.339),
            (0.368, 0.081, 0.069, 0.361),
        ],
        c,
        n=20,
        shade=lambda p, i, a: tint(c, light, p.z * 1.47),
    )
    stance(
        [
            (0.128, -0.102, 0.284, 0.049, 0.039, 0.048, 0, 0.164, 1.086),
            (0.136, 0.213, 0.286, 0.051, 0.042, 0.052, 0.016, 0.186, 1.116),
        ],
        0.113,
        c,
        "754244",
    )
    with limb("Tail", (0.0, 0.332, 0.381), "z", [-23, 24]):
        p = [(0.003, 0.303, 0.351)]
        for j in range(28):
            t = j * 0.321
            p.append(
                (
                    (0.058 - 0.0007 * j) * sin(t),
                    0.348 + 0.0038 * j,
                    0.428 - (0.049 - 0.0007 * j) * cos(t),
                )
            )
        p.extend(
            [(-0.028, 0.462, 0.488), (-0.061, 0.479, 0.481), (-0.066, 0.476, 0.463)]
        )
        flute(p, [0.021 - 0.00024 * j for j in range(len(p))], blush0, n=9)
    with resthead(
        (0, -0.233, 0.371), (0, -0.164, 0.342), (-0.046, 0.098, 0.207), arc=24
    ):
        sections(
            [
                (-0.192, 0.043, 0.037, -0.082),
                (-0.169, 0.129, 0.11, -0.058),
                (-0.115, 0.208, 0.18, -0.025),
                (-0.039, 0.239, 0.206, -0.017),
                (0.041, 0.231, 0.192, -0.006),
                (0.127, 0.193, 0.16),
                (0.174, 0.145, 0.125, 0.019),
                (0.208, 0.047, 0.037, 0.02),
            ],
            light,
            24,
            q=0.926,
            shade=lambda p, i, a: tint(
                light,
                "ee847c",
                0.82
                * exp(
                    -(((p.z + 0.049) / 0.059) ** 2) - (abs(p.x) - 0.172) ** 2 / 0.0025
                ),
            ),
        )
        f = probe()
        for s in sides:
            with limb("Ear" + sign(s), (0.127 * s, 0.024, 0.127), "z", [-27, 27]):
                ear(
                    (0.117 * s, 0.034, 0.111),
                    (-0.111, 0.536 * s, -0.09 * s),
                    (0.091, 0.047, 0.194),
                    c,
                    "ca595c",
                    -2.127 if s > 0 else -1.36,
                    0.071 * s,
                    n=14,
                )
            for dx, dz in [(0.152, -0.055), (0.168, -0.025), (0.185, -0.053)]:
                ell(decal(f, s * dx, dz), 0.0068, freckle, n=7)
        stroke(
            f,
            [(-0.081, -0.123), (-0.042, -0.152), (0.036, -0.162), (0.079, -0.118)],
            0.0059,
            "752839",
            tips=(0.271, 0.39),
        )
        eyeset(
            f,
            0.117,
            0.028,
            0.0318,
            iris="77312b",
            h=1.228,
            sclera=0.085,
            yaw=0.39,
            tilt=0.157,
        )
        dairy_nose(
            (0, -0.223, -0.035),
            (0.122, 0.074, 0.081),
            blush0,
            "9e3a51",
            (-0.137, 0, 0),
            True,
        )
    bounds_body((0, 0.085, 0.316), (0.443, 0.525, 0.432))
    bounds_body((0.013, -0.271, 0.351), (0.412, 0.336, 0.369), key="Head")
    edit(
        "Put the weight in the ham and cheeks, fold one ear into the light and draw a continuous corkscrew tail. Shape a dimpled smile below a recessed double snout."
    )


def cliff_goat():
    milk = nap("fff4d2")
    warm = nap("deb383")
    coffee = nap("714630")
    stance(
        [
            (0.141, -0.252, 0.569, 0.072, 0.039, 0.052, -0.016, 0.191, 1.04),
            (0.152, 0.298, 0.583, 0.078, 0.042, 0.056, 0.028, 0.209, 1.289),
        ],
        0.262,
        warm,
        "39232a",
        upper=milk,
    )
    barrel(
        [
            (-0.381, 0.057, 0.133, 0.655),
            (-0.29, 0.166, 0.204, 0.653),
            (-0.217, 0.195, 0.235, 0.634),
            (-0.041, 0.216, 0.224, 0.603),
            (0.088, 0.207, 0.203, 0.604),
            (0.201, 0.217, 0.236, 0.614),
            (0.333, 0.216, 0.233, 0.643),
            (0.427, 0.154, 0.17, 0.647),
            (0.463, 0.074, 0.096, 0.671),
        ],
        milk,
        n=20,
        q=0.88,
        shade=lambda p, i, a: tint(
            milk, warm, 0.153 - 0.229 * sin(a) + 0.631 * (p.z < 0.489)
        ),
    )
    with limb("Tail", (0, 0.414, 0.711), "x", [-31, 15]):
        lock(
            [
                (0, 0.374, 0.693),
                (-0.003, 0.498, 0.724),
                (0.0, 0.546, 0.893),
                (0.015, 0.517, 0.922),
            ],
            0.087,
            milk,
            thick=0.874,
        )
        lock(
            [(0.02, 0.456, 0.701), (0.018, 0.558, 0.791), (0.026, 0.543, 0.879)],
            0.046,
            warm,
            thick=0.804,
        )
    flute(
        [
            (0, -0.191, 0.583),
            (0, -0.265, 0.713),
            (0, -0.322, 0.822),
            (0, -0.406, 0.948),
        ],
        [0.202, 0.19, 0.168, 0.113],
        milk,
        n=20,
    )
    for s in sides:
        for i in range(6):
            lock(
                [
                    (0.119 * s, -0.252 + 0.118 * i, 0.69),
                    (0.212 * s, -0.206 + 0.115 * i, 0.559),
                    (0.157 * s, -0.16 + 0.103 * i, 0.426 - 0.024 * (i % 2)),
                ],
                0.083,
                milk,
                thick=0.475,
                steps=5,
                right=Y,
            )
    collar((0, -0.337, 0.813), 0.182, "2e9786", (0.367, 0, 0))
    with resthead(
        (0, -0.463, 1.028), (0, -0.386, 0.925), (0.096, -0.131, 0.263), arc=27
    ):
        sections(
            [
                (-0.228, 0.049, 0.069, -0.159),
                (-0.193, 0.112, 0.137, -0.133),
                (-0.128, 0.127, 0.17, -0.112),
                (-0.031, 0.164, 0.189, -0.039),
                (0.059, 0.181, 0.158, -0.004),
                (0.133, 0.155, 0.145, 0.018),
                (0.201, 0.095, 0.081, 0.017),
            ],
            milk,
            n=22,
            shade=lambda p, i, a: tint(
                milk,
                warm,
                0.51 * exp(-((abs(p.x) - 0.124) ** 2 + (p.z - 0.081) ** 2) / 0.0031),
            ),
        )
        f = probe()
        for s in sides:
            with at(scale=(s, 1, 1)):
                with limb("Ear" + sign(s), (0.108, 0.046, 0.055), "z", [-17, 19]):
                    ear(
                        (0.112, 0.036, 0.044),
                        (-0.292, 1.164, 0.195),
                        (0.084, 0.049, 0.23),
                        warm,
                        "c8735e",
                        -0.782,
                        -0.237,
                        n=14,
                    )
                path = bez(
                    [
                        (0.087, 0.027, 0.106),
                        (0.149, 0.008, 0.334),
                        (0.231, 0.142, 0.457),
                        (0.179, 0.349, 0.516),
                    ],
                    22,
                )
                flute(
                    path,
                    [
                        0.068 * (1 - u / 23) ** 0.869 * (1 + 0.089 * (u % 2))
                        for u in range(23)
                    ],
                    coffee,
                    n=12,
                    colors=[
                        tint("73442b", "34303a", 0.81 * (u / 22) ** 0.686)
                        for u in range(23)
                    ],
                )
                for j in (4, 6, 8, 10, 12, 14, 16):
                    ring(
                        path[j],
                        0.073 * (1 - j / 23) ** 0.869,
                        0.0061,
                        tint("ca9055", "714932", j / 19),
                        axis=path[j + 1] - path[j - 1],
                        n=12,
                        k=5,
                    )
                stroke(
                    f, [(0.074, 0.088), (0.11, 0.113), (0.148, 0.087)], 0.0128, "86522d"
                )
        eyeset(f, 0.118, 0.029, 0.0315, iris="a57325", yaw=0.826, h=0.931, sclera=0.057)
        oval_form(
            (0.0, -0.217, -0.116), (0.114, 0.087, 0.092), nap("e8b87f"), q=0.863, n=16
        )
        snout((0.0, -0.293, -0.092), 0.07, 0.038, 0.029, "654033")
        chin = probe()
        stroke(
            chin,
            [(-0.052, -0.139), (-0.019, -0.174), (0.047, -0.171), (0.068, -0.136)],
            0.0061,
            "572e2c",
        )
        for j in range(3):
            lock(
                [
                    (-0.053 + j * 0.047, -0.011, 0.131),
                    (-0.043 + j * 0.041, -0.121, 0.244),
                    (-0.013 + j * 0.059, -0.152, 0.192),
                    (-0.003 + j * 0.047, -0.158, 0.123),
                ],
                0.056,
                milk,
                thick=0.688,
            )
        with limb("Beard", (0, -0.184, -0.17), "x", [-19, 15]):
            for j in range(5):
                x = (j - 2) * 0.023
                lock(
                    [
                        (x, -0.162, -0.15),
                        (x * 1.36, -0.191, -0.225),
                        (x, -0.177, -0.29),
                        (x * 0.672, -0.183, -0.387 + 0.043 * abs(j - 2)),
                    ],
                    0.037,
                    tint(warm, milk, 0.563 + j * 0.075),
                    thick=1.074,
                )
    bounds_body((0, 0.021, 0.625), (0.397, 0.761, 0.403))
    bounds_body((0, -0.542, 0.984), (0.307, 0.338, 0.322), key="Head")
    edit(
        "Sweep ridged horns back over the poll, taper the cheek tufts and split the beard into swinging locks. Pair a sea-green bell strap with dark split climbing hooves."
    )


def rabbit():
    taupe = nap("ba9176")
    white0 = nap("fff5d8")
    sections(
        [
            (0.02, 0.073, 0.093, 0.084),
            (0.043, 0.122, 0.156, 0.083),
            (0.109, 0.146, 0.178, 0.069),
            (0.184, 0.131, 0.163, 0.035),
            (0.248, 0.121, 0.121, -0.003),
            (0.3, 0.096, 0.099, -0.061),
            (0.337, 0.058, 0.074, -0.065),
        ],
        taupe,
        20,
        shade=lambda p, i, a: tint(taupe, white0, -p.y * 8 - 0.16),
    )
    with limb("Tail", (0, 0.169, 0.131), "x", [-32, 28]):
        wool_lock((0, 0.251, 0.137), (0.074, 0.081, 0.088), white0, (0, 0, P))
    for s in sides:
        oval_form(
            (0.095 * s, 0.055, 0.12),
            (0.092, 0.13, 0.101),
            taupe,
            (0.471, 0, 0.02 * s),
            q=0.852,
            n=16,
        )
        with at((s * 0.122, -0.026, 0.0), (0, 0, 0.17 * s), (0.061, 0.109, 0.048)):
            sections(
                [
                    (0, 0.791, 0.856, -0.128),
                    (0.337, 1, 1.147, -0.086),
                    (0.672, 0.881, 0.993, -0.061),
                    (1.26, 0.616, 0.78, 0.036),
                    (1.48, 0.411, 0.426, 0.151),
                ],
                white0,
                n=14,
            )
            socket("Heel" + sign(s))
        with limb("Paw" + sign(s), (0.094 * s, -0.04, 0.23), "x", [-46, 12]):
            flute(
                [
                    (0.089 * s, -0.032, 0.241),
                    (0.105 * s, -0.093, 0.202),
                    (0.081 * s, -0.135, 0.141),
                    (0.064 * s, -0.151, 0.111),
                    (0.054 * s, -0.156, 0.086),
                ],
                [0.031, 0.049, 0.043, 0.041, 0.019],
                taupe,
                n=12,
                colors=[taupe, taupe, white0, white0, white0],
            )
    with resthead(
        (0, -0.104, 0.348), (0, -0.065, 0.286), (-0.069, -0.052, 0.238), arc=41
    ):
        oval_form(
            O,
            (0.174, 0.157, 0.154),
            taupe,
            q=0.916,
            n=24,
            warp=lambda v: (v.x * (1 - 0.179 * v.z), v.y + 0.081 * v.z, v.z),
            shade=lambda v: tint(taupe, white0, 0.186 - 1.419 * v.z),
        )
        f = probe()
        eyeset(f, 0.107, 0.018, 0.032, yaw=0.79, sclera=0.0, iris="683a25", lash=0.073)
        for s in sides:
            with limb("Ear" + sign(s), (0.072 * s, 0.012, 0.101), "z", [-24, 24]):
                ear(
                    (0.071 * s, 0.013, 0.091),
                    (-0.111 * s, 0.251 if s > 0 else -0.55, 0.146 * s),
                    (0.076, 0.06, 0.277 if s > 0 else 0.244),
                    taupe,
                    "ec9185",
                    -1.831 if s > 0 else 0.841,
                    0.117 * s,
                    n=18,
                    tip=0.251,
                )
            oval_form(
                (s * 0.039, -0.126, -0.056),
                (0.066, 0.056, 0.051),
                white0,
                n=14,
                q=0.917,
            )
            for j in range(3):
                brush(
                    [
                        (0.064 * s, -0.157, -0.049),
                        (0.139 * s, -0.224, -0.026 - j * 0.014),
                        (0.211 * s, -0.157, -0.009 - 0.047 * j),
                    ],
                    0.00184,
                    "735347",
                    n=5,
                    k=6,
                )
        snout((0, -0.182, -0.029), 0.032, 0.021, 0.016, "d47272")
        stroke(
            probe(),
            [(-0.001, -0.037), (0.001, -0.057), (0.03, -0.073)],
            0.0026,
            "583633",
        )
        for j in range(2):
            lock(
                [
                    (-0.011, 0.022, 0.122),
                    (0.042 * j, -0.04, 0.192),
                    (0.053 - 0.076 * j, -0.047, 0.145),
                ],
                0.023,
                nap("c9936a"),
                thick=0.911,
                n=8,
                steps=4,
            )
    bounds_body((0, 0.044, 0.144), (0.262, 0.307, 0.285))
    bounds_body((0, -0.119, 0.338), (0.317, 0.28, 0.276), key="Head")
    edit(
        "Sit a sandy rabbit on folded haunches with cream toes. Give one ear a pronounced flop and add a twitching tail, swept whiskers and separately posing front paws."
    )
