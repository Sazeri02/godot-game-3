"""Hill observatory, survey lab and research cargo."""

from forms import *
from plant import baseplate, instrument, handwheel, flange
from joinery import walnut, beech
from wildlife import taper_curve
from fieldwork import skid
from volatile import regatta, midnight

marine = "214860"
linen = "efe1bf"
fireweed = "e75933"
tangerine = "f29937"
bay = "148484"
skyline = "J275769"
mintlamp = "Ab1f5ac"
optic = "J0c3345"
hot = "D8ce7fc"
alloy = "Hdae1dc"
nickel = "M937751"


def lens(p, r, axis=F, color=skyline):
    with at(p, axes(axis), r):
        turned(
            O,
            [
                (0.976, -0.345),
                (1, -0.241),
                (1, 0.113),
                (0.964, 0.161),
                (0.828, 0.154),
                (0.793, 0.114),
                (0.793, -0.139),
            ],
            iron,
            n=24,
        )
        ell((0, 0, -0.043), (0.826, 0.826, 0.146), color, n=28, m=12)
        ring((0, 0, 0.123), 0.854, 0.031, chrome, n=20, k=5)
        ell(
            (-0.249, 0.396, 0.082),
            (0.208, 0.087, 0.026),
            "J9bc9d6",
            rot=(0, 0, 0.325),
            n=10,
        )


def refractor():
    # Sliding hardwood tripod legs and a triangular spreader/tray.
    for k in range(3):
        with at(rot=(0, 0, 2.34 + k * T / 3)):
            for s in sides:
                beam(
                    (s * 0.061, 0.116, 1.208),
                    (s * 0.053, 0.436, 0.553),
                    (0.048, 0.06),
                    walnut,
                    0.008,
                )
            beam((0, 0.334, 0.776), (0, 0.674, 0.066), (0.067, 0.069), beech, 0.012)
            for z, r in [(0.594, 0.416), (0.781, 0.327), (1.16, 0.14)]:
                box((0, r, z), (0.181, 0.088, 0.066), brass, 0.011, (0.447, 0, 0))
                for s in sides:
                    bolt((s * 0.092, r, z), 0.021, X, iron)
            cyl((0, 0.667, 0.048), 0.061, 0.096, rubber, b=0.013, r2=0.047)
            stick((0, 0.368, 0.694), (0, 0.119, 0.606), 0.019, gun, n=8)
    cyl((0, 0, 0.612), 0.219, 0.041, marine, n=12)
    for j in range(3):
        t = j * T / 3
        cyl((0.145 * cos(t), 0.145 * sin(t), 0.657), 0.037, 0.062, iron)
        ring((0.145 * cos(t), 0.145 * sin(t), 0.689), 0.034, 0.005, brass, n=12, k=5)
    cyl((0, 0, 1.201), 0.186, 0.093, marine, n=24)
    cyl((0, 0, 1.234), 0.158, 0.066, brass, n=24)
    for s in sides:
        with at((s * 0.245, 0, 1.25), SIDE):
            poly(
                [
                    (-0.155, 0),
                    (-0.092, 0.403),
                    (-0.052, 0.468),
                    (0.061, 0.462),
                    (0.103, 0.373),
                    (0.135, 0.011),
                ],
                0,
                0.056,
                marine,
            )
        box((s * 0.154, 0, 1.246), (0.214, 0.263, 0.071), marine, 0.021)
        cyl((s * 0.244, 0, 1.65), 0.104, 0.073, nickel, X, n=24)
        cyl((s * 0.285, 0, 1.65), 0.084, 0.056, marine, X, n=22)
        handwheel((s * 0.335, 0, 1.65), 0.086, brass, X, k=5)
        cyl((s * 0.319, 0, 1.65), 0.019, 0.049, iron, X)
    with part("Tube", (0, 0, 1.65)), at((0, 0, 1.65), rot=(-0.462, 0, 0)):
        cyl(O, 0.151, 1.754, linen, Y, n=32)
        cyl(O, 0.172, 0.237, marine, Y, n=28)
        for s in sides:
            cyl((s * 0.183, 0, 0), 0.083, 0.047, brass, X, n=24)
            for v in [0.136, 0.667]:
                ring((0, s * v, 0), 0.154, 0.012, brass, Y, n=28, k=6)
        # Shadowed rings run inside the hood to the front element.
        with at((0, -0.79, 0), axes(F)):
            turned(
                O,
                [
                    (0.15, -0.033),
                    (0.189, -0.011),
                    (0.203, 0.022),
                    (0.207, 0.282),
                    (0.2, 0.304),
                    (0.186, 0.308),
                    (0.181, 0.288),
                    (0.177, 0.021),
                ],
                marine,
                n=32,
            )
            for z in [0, 0.046, 0.272, 0.3]:
                ring((0, 0, z), 0.201 if z else 0.188, 0.009, brass, n=28, k=6)
            lens((0, 0, 0.112), 0.185, Z)
        disk((0, 0.855, 0), 0.16, 0.13, brass)
        disk((0, 0.945, 0), 0.092, 0.115, marine)
        disk((0, 1.049, 0), 0.064, 0.145, chrome)
        disk((0, 1.134, 0), 0.068, 0.058, rubber)
        lens((0, 1.168, 0), 0.041, Y)
        for y in [0.199, 0.495]:
            box((0, y, 0.186), (0.045, 0.049, 0.085), brass, 0.006)
            ring((0, y, 0.229), 0.041, 0.009, brass, Y, n=12, k=6)
        disk((0, 0.359, 0.23), 0.041, 0.596, fireweed)
        lens((0, 0.042, 0.23), 0.049, F)
        disk((0, 0.693, 0.23), 0.028, 0.092, iron)
        socket("View", (0, 1.18, 0))
    motion("Tube", "x", [-17, 26])
    note(clearance=["Tube"])
    edit(
        "Set a brass-banded refractor in a two-sided altitude yoke on an adjustable hardwood tripod. Recessed its objective inside a deep hood and aligned a finder, focus tube and eyepiece marker"
    )


def luna():
    press(
        O,
        [
            (0.379, 0.773, 1.286, 0.094),
            (0.447, 0.906, 1.416, 0.134),
            (0.728, 0.916, 1.417, 0.09),
            (0.807, 0.843, 1.365, 0.081),
        ],
        linen,
    )
    box((0, 0, 0.486), (0.949, 1.426, 0.086), marine, 0.029)
    box((0, 0, 0.826), (0.927, 1.417, 0.07), nickel, 0.022)
    # Thin gold blankets on the service bays, wheel rockers and independent hubs.
    moving = []
    for s in sides:
        with at((0, 0, 0), scale=(s, 1, 1)):
            box((0.47, 0.076, 0.632), (0.074, 0.794, 0.229), brass, 0.038)
            for j in range(9):
                y = 0.074 + (j - 4) * 0.082
                tube(
                    [
                        (0.509, y - 0.033, 0.542),
                        (0.519, y + 0.043, 0.629),
                        (0.506, y, 0.721),
                    ],
                    0.009,
                    gilt,
                    n=5,
                )
            for a, b in [
                ((0.281, 0.39), (-0.195, 0.528)),
                ((-0.195, 0.528), (-0.639, 0.296)),
                ((0.226, 0.428), (0.013, 0.29)),
                ((0.226, 0.428), (0.637, 0.29)),
            ]:
                beam((0.557, *a), (0.557, *b), (0.097, 0.082), gun, 0.016)
            for y, z in [(0.226, 0.427), (-0.195, 0.53)]:
                cyl((0.523, y, z), 0.073, 0.209, iron, X)
                bolt((0.637, y, z), 0.035, X, brass)
            for j, y in enumerate(row(3, 0.637)):
                wheel = "Wheel_" + ("R" if s > 0 else "L") + str(j + 1)
                p = (0.769, y, 0.285)
                cyl((0.597, y, 0.285), 0.056, 0.114, gun, X)
                with part(wheel, p), at(p, SIDE):
                    turned(
                        O,
                        [
                            (0.123, -0.108),
                            (0.227, -0.109),
                            (0.266, -0.084),
                            (0.269, 0.076),
                            (0.248, 0.109),
                            (0.134, 0.109),
                        ],
                        tire,
                        28,
                        closed=True,
                    )
                    for k in range(18):
                        with at(rot=(0, 0, T * k / 18)):
                            for d in sides:
                                beam(
                                    (0.266, -0.03, 0),
                                    (0.266, 0.028, d * 0.087),
                                    (0.031, 0.022),
                                    rubber,
                                    0.004,
                                )
                    cyl(O, 0.167, 0.227, gun, n=20)
                    cyl((0, 0, 0.116), 0.127, 0.051, tangerine, n=18)
                    cyl((0, 0, 0.147), 0.067, 0.041, iron, n=8)
                    for x1, y1 in circle(6):
                        bolt((x1 * 0.099, y1 * 0.099, 0.142), 0.014, Z, chrome)
                moving.append(wheel)
                motion(wheel, "x")
            # Tilt the panel, cell matrix and frame in one space.
            with at((0.455, 0.137, 0.919), rot=(0, -0.288, 0)):
                box((0.358, 0, 0), (0.777, 0.903, 0.062), steel, 0.017)
                for x in row(4, 0.18):
                    for j, y in enumerate(row(5, 0.169)):
                        box(
                            (x + 0.358, y, 0.031),
                            (0.17, 0.159, 0.021),
                            "J24367b" if j % 2 else "J36428e",
                            0.011,
                        )
                        box((x + 0.358, y, 0.044), (0.005, 0.157, 0.006), ice, 0.001)
                for t in sides:
                    box((0.368, 0.335 * t, -0.047), (0.711, 0.054, 0.059), iron, 0.009)
                    box((0, 0.332 * t, -0.069), (0.093, 0.042, 0.135), brass, 0.009)
    box((0, -0.691, 0.636), (0.663, 0.089, 0.207), marine, 0.024)
    for s in sides:
        lens((s * 0.219, -0.736, 0.639), 0.077)
    tube(
        [
            (-0.337, -0.662, 0.474),
            (-0.356, -0.813, 0.438),
            (0.356, -0.813, 0.438),
            (0.337, -0.662, 0.474),
        ],
        0.032,
        alloy,
    )
    cyl((0, -0.451, 1.105), 0.047, 0.537, gun)
    for h in [0.934, 1.231]:
        cyl((0, -0.451, h), 0.098, 0.093, tangerine)
    with part("Survey", (0, -0.451, 1.378)):
        box((0, -0.456, 1.472), (0.599, 0.287, 0.19), linen, 0.044, k=2)
        box((0, -0.475, 1.57), (0.618, 0.343, 0.047), brass, 0.012)
        for s in sides:
            lens((s * 0.161, -0.636, 1.471), 0.114, F, optic)
            disk((s * 0.161, -0.573, 1.472), 0.11, 0.113, iron)
        socket("Stereo", (0, -0.634, 1.47))
    cyl((0, 0.422, 1.011), 0.056, 0.357, iron)
    with at((0, 0.422, 1.205), (0.459, 0.353, 0)):
        turned(
            O,
            [
                (0.045, -0.062),
                (0.213, 0.018),
                (0.288, 0.093),
                (0.29, 0.112),
                (0.266, 0.097),
                (0.198, 0.044),
                (0.034, -0.013),
            ],
            linen,
            n=24,
        )
        for x, y in circle(3):
            stick((x * 0.262, y * 0.262, 0.091), (0, 0, 0.25), 0.009, steel, n=6)
        cyl((0, 0, 0.244), 0.044, 0.073, chrome)
    motion("Survey", "y", [-76, 76])
    note(clearance=moving + ["Survey"])
    edit(
        "Mounted six turning chevron-tread wheels under a rocker chassis with insulated service panels. Set the solar cells into tilted frames, focused a tripod feed over the dish and gave the stereo camera its own pan axis"
    )


def parcel_bot():
    bluebell = "2f90b8"
    enamel = gloss("ffeccc")
    # Two balanced tread boots. A charging socket sits on the rear belt.
    for s in sides:
        x = s * 0.18
        press(
            (x, -0.056, 0),
            [
                (0, 0.302, 0.407, 0.109),
                (0.028, 0.31, 0.461, 0.12),
                (0.082, 0.31, 0.464, 0.133),
            ],
            rubber,
            n=5,
        )
        press(
            (x, -0.056, 0),
            [
                (0.079, 0.312, 0.464, 0.121),
                (0.153, 0.319, 0.468, 0.132),
                (0.21, 0.284, 0.427, 0.13),
                (0.232, 0.238, 0.319, 0.104, 0.039),
            ],
            enamel,
            n=5,
        )
        for i in range(3):
            box(
                (s * 0.335, -0.126 + 0.074 * i, 0.126),
                (0.018, 0.031, 0.055),
                brass,
                0.007,
            )
        turned(
            (x, 0, 0),
            [
                (0.104, 0.198),
                (0.125, 0.244),
                (0.121, 0.29),
                (0.103, 0.313),
                (0.103, 0.406),
            ],
            iron,
            n=18,
        )
        for z in [0.301, 0.336, 0.368]:
            ring((x, 0, z), 0.102, 0.014, gun, n=14, k=6)
    press(
        O,
        [
            (0.353, 0.423, 0.361, 0.147),
            (0.39, 0.585, 0.422, 0.112),
            (0.476, 0.621, 0.473, 0.135),
            (0.797, 0.689, 0.498, 0.127),
            (0.86, 0.653, 0.481, 0.119),
            (0.9, 0.574, 0.39, 0.116),
        ],
        bluebell,
        n=6,
    )
    gasket((0, 0, 0.474), 0.621, 0.475, 0.135, 0.014, marine, Z)
    flat_panel((0, -0.241, 0.665), 0.461, 0.246, 0.052, 0.049, enamel)
    # A mail slot with a letter caught under the lip, and a fuel gauge.
    box((0, -0.27, 0.722), (0.359, 0.025, 0.041), ink, 0.012)
    box(
        (-0.048, -0.296, 0.748), (0.209, 0.022, 0.111), white, 0.006, (-0.383, 0.072, 0)
    )
    stamp(
        (-0.051, -0.309, 0.765),
        [(-0.093, 0.034), (0, -0.012), (0.098, 0.021)],
        red,
        0.006,
    )
    for j, x in enumerate(row(5, 0.063)):
        flat_panel(
            (x, -0.271, 0.611), 0.049, 0.046, 0.012, 0.011, mintlamp if j < 4 else gun
        )
    flat_panel((0, 0.241, 0.659), 0.355, 0.263, 0.035, 0.052, marine, Y)
    for z in row(4, 0.042):
        box((0, 0.267, 0.675 + z), (0.246, 0.024, 0.015), iron, 0.006)
    disk((0, 0.244, 0.49), 0.065, 0.055, brass)
    disk((0, 0.267, 0.49), 0.041, 0.023, iron)
    turned(
        O,
        [(0.136, 0.883), (0.165, 0.91), (0.139, 0.936), (0.119, 0.946), (0.115, 0.966)],
        iron,
    )
    moving = ["Head"]
    with part("Head", (0, 0, 0.968)):
        # Round receiver set, curved scan panel and deep blue postman's cap.
        press(
            O,
            [
                (0.968, 0.537, 0.373, 0.141),
                (0.993, 0.763, 0.539, 0.177),
                (1.076, 0.851, 0.628, 0.191),
                (1.37, 0.851, 0.625, 0.196),
                (1.444, 0.777, 0.579, 0.188),
                (1.482, 0.623, 0.444, 0.164),
            ],
            enamel,
            n=7,
        )
        press(
            (0, -0.312, 1.216),
            [
                (-0.073, 0.746, 0.419, 0.129),
                (-0.018, 0.767, 0.423, 0.132),
                (0.019, 0.728, 0.389, 0.11),
                (0.034, 0.636, 0.329, 0.1),
            ],
            marine,
            (P / 2, 0, 0),
            n=6,
        )
        flat_panel((0, -0.347, 1.216), 0.671, 0.349, 0.021, 0.106, "J182d3b", F, n=7)
        for s in sides:
            ell((s * 0.146, -0.362, 1.239), (0.048, 0.018, 0.079), hot, n=16)
            ell((s * 0.138, -0.379, 1.271), (0.016, 0.009, 0.016), white, n=9)
            flat_panel((s * 0.224, -0.36, 1.145), 0.066, 0.024, 0.012, 0.011, tangerine)
            cyl((s * 0.433, 0, 1.216), 0.128, 0.079, marine, X, n=22)
            cyl((s * 0.481, 0, 1.216), 0.097, 0.047, brass, X, n=20)
            bolt((s * 0.507, 0, 1.216), 0.061, X, linen)
        curl(
            [(-0.055, -0.365, 1.167), (0, -0.369, 1.106), (0.055, -0.365, 1.167)],
            0.011,
            mintlamp,
            9,
        )
        press(
            (-0.046, 0.012, 1.456),
            [
                (-0.028, 0.678, 0.518, 0.214),
                (0.023, 0.682, 0.53, 0.218),
                (0.112, 0.794, 0.598, 0.262),
                (0.149, 0.718, 0.553, 0.24),
                (0.172, 0.382, 0.315, 0.125),
            ],
            marine,
            n=7,
        )
        gasket((-0.046, 0, 1.497), 0.701, 0.528, 0.222, 0.011, brass, Z)
        ell(
            (-0.046, -0.256, 1.46),
            (0.336, 0.216, 0.03),
            bluebell,
            rot=(0.135, 0, 0),
            n=23,
            m=8,
        )
        flat_panel((-0.046, -0.285, 1.554), 0.141, 0.079, 0.036, 0.021, gilt)
        stamp(
            (-0.046, -0.304, 1.558),
            [(-0.061, 0.021), (0, -0.014), (0.061, 0.021)],
            marine,
            0.007,
        )
        stick((0.211, 0.117, 1.511), (0.311, 0.178, 1.731), 0.015, chrome, n=8)
        ell((0.311, 0.178, 1.731), 0.047, fireweed, n=13)
    motion("Head", "y", [-67, 67])
    for s in sides:
        key = "Arm_" + ("L" if s < 0 else "R")
        cyl((s * 0.365, 0, 0.763), 0.074, 0.128, iron, X)
        with part(key, (s * 0.427, 0, 0.763)), at((s * 0.498, 0, 0.763)):
            cyl(O, 0.108, 0.136, bluebell, X, b=0.034, n=18)
            cyl((s * 0.071, 0, 0), 0.067, 0.023, brass, X, n=14)
            tube(
                [(0, 0, 0), (0, 0, -0.174), (0, -0.043, -0.245), (0, -0.116, -0.293)],
                0.067,
                gun,
            )
            for z in [-0.102, -0.152, -0.198]:
                ring((0, 0, z), 0.065, 0.013, iron, n=13, k=6)
            with at((0, -0.134, -0.291), (-0.991, 0, 0)):
                cyl(O, 0.102, 0.156, enamel, b=0.029, n=18)
                cyl((0, 0, -0.079), 0.087, 0.044, bluebell, n=17)
                for t in sides:
                    taper_curve(
                        [
                            (t * 0.04, 0, -0.086),
                            (t * 0.094, 0, -0.149),
                            (t * 0.084, 0, -0.222),
                            (t * 0.047, 0, -0.253),
                        ],
                        [0.033, 0.037, 0.031, 0.02],
                        iron,
                        n=9,
                        steps=4,
                    )
                    ell((t * 0.047, 0, -0.253), 0.026, brass, n=9)
                socket("Grip_" + key[-1], (0, 0, -0.194))
        motion(key, "x", [-63, 31])
        moving.append(key)
    note(clearance=moving)
    edit(
        "Designed a post-office automaton around the valley courier colours. Added treaded boots, a letter slot and a peaked cap, plus an independently turning receiver head and two poseable arms with grip markers"
    )


def spinner():
    for s in sides:
        for t in sides:
            cyl((s * 0.357, t * 0.293, 0.034), 0.06, 0.068, rubber)
    press(
        O,
        [
            (0.051, 0.854, 0.771, 0.107),
            (0.074, 0.984, 0.876, 0.124),
            (0.183, 0.984, 0.878, 0.13),
            (0.398, 0.981, 0.836, 0.133, 0.018),
            (0.443, 0.889, 0.796, 0.162, 0.027),
        ],
        linen,
        n=5,
    )
    gasket((0, 0, 0.139), 0.986, 0.879, 0.131, 0.011, marine, Z)
    for s in sides:
        instrument((s * 0.237, -0.412, 0.286), 0.111, 0.878 if s > 0 else 2.205)
        for j in range(5):
            box(
                (s * 0.488, -0.124 + 0.064 * j, 0.265),
                (0.012, 0.026, 0.121),
                marine,
                0.006,
                (0.225, 0, 0),
            )
    with at((0, -0.429, 0.329), (-0.111, 0, 0)):
        flat_panel(O, 0.209, 0.108, 0.023, 0.022, marine)
        digits((0, -0.014, 0), "1200", 0.058, mintlamp)
    for j, c in enumerate((fireweed, mint)):
        disk((-0.057 + 0.114 * j, -0.438, 0.208), 0.036, 0.041, c)
    cyl((0, 0.022, 0.458), 0.413, 0.081, marine, n=32, b=0.021)
    ring((0, 0.022, 0.5), 0.384, 0.016, iron, n=32)
    with part("Rotor", (0, 0.022, 0.512)), at((0, 0.022, 0)):
        cyl((0, 0, 0.542), 0.138, 0.086, gun, n=20)
        ring((0, 0, 0.603), 0.154, 0.022, steel, n=24)
        for j in range(8):
            with at(rot=(0, 0, j * T / 8)):
                beam((0, 0, 0.529), (0.204, 0, 0.614), (0.077, 0.044), iron, 0.01)
                with at((0.228, 0, 0.654), rot=(0, -0.321, 0)):
                    turned(
                        O,
                        [
                            (0.026, -0.117),
                            (0.068, -0.093),
                            (0.075, -0.065),
                            (0.072, 0.02),
                            (0.057, 0.022),
                            (0.056, -0.074),
                        ],
                        alloy,
                        n=16,
                    )
                    cyl((0, 0, 0.054), 0.055, 0.101, "b8dfe5", n=14)
                    cyl(
                        (0, 0, 0.124),
                        0.06,
                        0.042,
                        [cherry, gold, bay, regatta][j % 4],
                        n=16,
                    )
                    ring((0, 0, 0.094), 0.055, 0.005, linen, n=14, k=5)
        cyl((0, 0, 0.604), 0.116, 0.199, bay, n=16)
        bolt((0, 0, 0.711), 0.076, Z, alloy)
    with part("Guard", (0, 0.474, 0.51)), at((0, 0.022, 0)):
        ring((0, 0, 0.54), 0.386, 0.018, bay, n=32, k=6)
        turned(
            O,
            [
                (0.401, 0.534),
                (0.391, 0.739),
                (0.36, 0.814),
                (0.313, 0.861),
                (0.201, 0.882),
                (0.068, 0.886),
            ],
            "T9ad9e9",
            n=36,
            cap=False,
        )
        cyl((0, 0, 0.89), 0.089, 0.042, bay, n=18)
        ring((0, 0, 0.909), 0.052, 0.01, brass)
        box((0, 0.416, 0.541), (0.195, 0.113, 0.047), bay, 0.009)
        box((0, -0.397, 0.549), (0.151, 0.102, 0.048), marine, 0.013)
    for s in sides:
        box((s * 0.134, 0.449, 0.453), (0.067, 0.127, 0.103), iron, 0.014)
        cyl((s * 0.134, 0.474, 0.51), 0.042, 0.071, steel, X)
    motion("Rotor", "y")
    motion("Guard", "x", [-99, 0])
    note(clearance=["Rotor", "Guard"])
    edit(
        "Rebuilt the centrifuge around a real spinning rack with eight opposed colour-coded vials and a separate raised safety dome. Recessed twin dials and a four-digit readout in the enamel casting"
    )


def microscope():
    # Horseshoe base and open loop arm of a museum teaching instrument.
    path = [
        (0.334 * cos(0.68 + 4.923 * j / 28), 0.311 * sin(0.68 + 4.923 * j / 28), 0.088)
        for j in range(29)
    ]
    with at((0, 0.027, 0), (0, 0, P / 2)):
        strip(path, 0.163, 0.113, marine, Z)
        for x in (-0.307, 0.222):
            for t in sides:
                cyl((x, t * (0.098 if x < 0 else 0.205), 0.022), 0.051, 0.044, rubber)
        for t in sides:
            box((0.215, t * 0.232, 0.088), (0.197, 0.164, 0.152), marine, 0.031, k=2)
    box((0, 0.246, 0.143), (0.469, 0.19, 0.126), marine, 0.037)
    for t in sides:
        pts = [
            (t * 0.088, 0.22, 0.208),
            (t * 0.088, 0.367, 0.323),
            (t * 0.088, 0.433, 0.663),
            (t * 0.088, 0.362, 1.04),
            (t * 0.088, 0.188, 1.189),
            (t * 0.088, 0.018, 1.22),
        ]
        path = bez(pts, 21)
        strip(path, 0.077, 0.152, linen)
        tube([(t * 0.124, p.y, p.z) for p in path], 0.009, brass)
    cyl((0, 0.245, 0.226), 0.121, 0.367, gun, X)
    for s in sides:
        bolt((s * 0.204, 0.245, 0.226), 0.056, X, brass)
    box((0, 0.287, 0.758), (0.297, 0.138, 0.594), marine, 0.029)
    for x in sides:
        box((x * 0.088, 0.212, 0.699), (0.029, 0.02, 0.421), steel, 0.006)
        cyl((x * 0.149, 0.29, 0.821), 0.024, 0.127, chrome, X)
        cyl((x * 0.211, 0.29, 0.821), 0.109, 0.049, iron, X, n=24)
        for j in range(20):
            t = T * j / 20
            cyl(
                (x * 0.211, 0.29 + 0.108 * sin(t), 0.821 + 0.108 * cos(t)),
                0.009,
                0.041,
                gun,
                X,
                n=6,
            )
        bolt((x * 0.244, 0.29, 0.821), 0.043, X, brass)
    stick((0, 0.231, 0.167), (0, -0.117, 0.239), 0.033, steel)
    with at((0, -0.117, 0.249), (0.531, 0, 0)):
        cyl(O, 0.144, 0.041, gun, n=24)
        cyl((0, 0, 0.022), 0.123, 0.019, alloy, n=24)
    with part("Stage", (0, 0, 0.548)):
        with at((0, -0.054, 0.531)):
            cutout(
                list(rim(0.541, 0.477, 0.054)),
                [oval(0, -0.062, 0.068, n=20)],
                0.04,
                iron,
            )
        box((0, 0.156, 0.561), (0.389, 0.089, 0.086), iron, 0.018)
        for s in sides:
            box((s * 0.088, 0.194, 0.561), (0.021, 0.014, 0.124), brass, 0.002)
        flat_panel((0, -0.111, 0.566), 0.356, 0.147, 0.019, 0.016, "T72ceef", Z)
        for t in sides:
            box((t * 0.146, -0.108, 0.568), (0.069, 0.124, 0.019), ivory, 0.004)
            beam(
                (t * 0.188, 0.107, 0.572),
                (t * 0.146, -0.114, 0.587),
                (0.022, 0.012),
                chrome,
                0.003,
            )
            bolt((t * 0.18, 0.107, 0.587), 0.019, Z, brass)
        # A specimen pressed under a cover slip.
        for j in range(5):
            with at((0, -0.113, 0.576), rot=(0, 0, j * T / 5)):
                ell((0, 0.027, 0), (0.015, 0.03, 0.006), coral, n=9)
        cyl((0, -0.113, 0.581), 0.022, 0.008, gold, n=12)
        cyl((0, -0.113, 0.49), 0.083, 0.039, brass, n=20)
    disk((0, 0.117, 1.182), 0.105, 0.274, marine)
    cyl((0, -0.002, 1.181), 0.119, 0.446, marine, n=22)
    for z in [0.983, 1.302, 1.381]:
        ring((0, 0, z), 0.119, 0.013, brass, n=20)
    with part("Objectives", (0, 0, 0.952)):
        cyl((0, 0, 0.927), 0.171, 0.057, iron, n=24)
        ring((0, 0, 0.91), 0.167, 0.009, alloy, n=20)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                h = 0.718 + 0.044 * j
                turned(
                    (0, -0.114, 0),
                    [
                        (0.027, h),
                        (0.044, h + 0.019),
                        (0.045, 0.861),
                        (0.051, 0.874),
                        (0.049, 0.901),
                    ],
                    steel,
                    n=16,
                )
                ring(
                    (0, -0.114, h + 0.044),
                    0.045,
                    0.006,
                    [fireweed, regatta, brass, mint][j],
                    n=12,
                    k=5,
                )
                lens((0, -0.114, h), 0.026, (0, 0, -1))
    with at((0, 0, 1.354), (0.637, 0, 0)):
        cyl((0, 0, 0.11), 0.081, 0.26, gun, n=20)
        cyl((0, 0, 0.204), 0.091, 0.039, brass, n=20)
        cyl((0, 0, 0.26), 0.093, 0.069, rubber, n=20)
        lens((0, 0, 0.301), 0.062, Z)
    motion("Stage", "y", [-0.084, 0.083], "slide")
    motion("Objectives", "y")
    note(clearance=["Stage", "Objectives"])
    edit(
        "Rebuilt the instrument over a horseshoe base and tilted mirror. Matched the optical line through the open specimen stage to one of four rotating objectives and clipped a pressed flower under glass"
    )


def cryostat():
    c = marine
    baseplate(1.316, 1.32)
    turned(
        O,
        [
            (0.499, 0.167),
            (0.604, 0.198),
            (0.614, 0.262),
            (0.569, 0.342),
            (0.531, 0.443),
            (0.509, 0.469),
        ],
        c,
        32,
    )
    for h, r, col in [
        (0.298, 0.596, regatta),
        (0.393, 0.557, steel),
        (0.446, 0.519, hot),
        (1.93, 0.538, hot),
        (2.018, 0.597, gun),
    ]:
        ring((0, 0, h), r, 0.014, col, n=32, k=6)
    # A cold specimen of an alpine poppy for the university herbarium.
    cyl((0, 0, 0.497), 0.306, 0.086, gun, n=24)
    for i in range(15):
        a = i * 2.4
        r = 0.208 * sqrt(i / 15)
        ell(
            (r * cos(a), r * sin(a), 0.555),
            (0.081, 0.077, 0.06),
            rng().choice([ice, "c4dfdf", white]),
            n=8,
            m=5,
        )

    def flower(p, w, z, a):
        taper_curve(
            [
                (0, 0, 0.546),
                (p * 0.6, 0.08, 0.878),
                (p + 0.049, 0, z - 0.244),
                (p, 0, z),
            ],
            [0.031, 0.029, 0.024, 0.022],
            pine,
        )
        for s in sides:
            lobe(
                (p * 0.7, 0.013, 0.859),
                (0.164, 0.367, 0.309),
                leaf if s > 0 else green,
                rot=(0.624, 0, s * 1.498 + 0.064 * a),
                curve=0.21,
                fold=0.121,
            )
        with at((p, 0, z), (0.897, 0, a), scale=w):
            for j in range(6):
                with at(rot=(0, 0, j * T / 6)):
                    ell(
                        (0, 0.468, 0.096),
                        (0.572, 0.546, 0.184),
                        fireweed if j % 2 else "ffae36",
                        n=14,
                        m=8,
                        rot=(0.387, 0.066, 0.121),
                    )
            ell((0, 0, 0.283), (0.297, 0.297, 0.161), choc, n=13)
            for u, v in circle(10):
                stick(
                    (u * 0.264, v * 0.264, 0.248),
                    (u * 0.361, v * 0.361, 0.491),
                    0.027,
                    brass,
                    n=6,
                )
                ell((u * 0.361, v * 0.361, 0.49), 0.069, lemon, n=7)

    flower(-0.091, 0.244, 1.504, -0.268)
    flower(0.176, 0.156, 1.122, 0.697)
    # Outer sight tube and frost guards.
    turned(O, [(0.501, 0.459), (0.502, 1.922)], "T7fcfee", n=38, cap=False)
    for s in sides:
        for t in sides:
            with at((s * 0.431, t * 0.303, 0), rot=(0, 0, -s * t * 0.94)):
                box((0, 0, 1.19), (0.102, 0.102, 1.538), c, 0.022)
                cyl((0, 0, 1.186), 0.069, 1.083, gun, n=12)
                for h in [0.553, 1.811]:
                    cyl((0, 0, h), 0.099, 0.19, steel, n=12)
        cyl((s * 0.172, 0.512, 1.166), 0.051, 1.479, alloy, n=14)
        for h in [0.718, 1.514]:
            tube(
                [
                    (s * 0.179, 0.51, h),
                    (s * 0.267, 0.561, h + 0.116),
                    (s * 0.438, 0.375, h + 0.156),
                    (s * 0.428, 0.295, h + 0.246),
                ],
                0.024,
                regatta,
            )
    turned(
        O,
        [
            (0.539, 1.901),
            (0.6, 1.954),
            (0.603, 2.081),
            (0.524, 2.151),
            (0.371, 2.163),
            (0.28, 2.205),
        ],
        c,
        32,
    )
    for j in range(12):
        with at(rot=(0, 0, j * T / 12)):
            box((0, 0.479, 2.108), (0.132, 0.186, 0.051), gun, 0.011, (0.456, 0, 0))
            bolt((0, 0.46, 2.136), 0.027, Z, brass)
    # Circulation impeller behind fixed grill bars.
    cyl((0, 0, 2.217), 0.252, 0.034, iron, n=26)
    cyl((0, 0, 2.234), 0.034, 0.009, alloy)
    with part("Impeller", (0, 0, 2.273)):
        cyl((0, 0, 2.271), 0.062, 0.062, steel)
        for k in range(6):
            with at(rot=(0, 0, T * k / 6)):
                ell(
                    (0.127, 0.028, 2.275),
                    (0.116, 0.046, 0.011),
                    bay,
                    rot=(0.416, 0, 0.291),
                    n=10,
                )
    for s in sides:
        box((s * 0.262, 0, 2.259), (0.032, 0.038, 0.141), gun, 0.005)
    for r in [0.105, 0.169, 0.224, 0.27]:
        ring((0, 0, 2.327), r, 0.009, gun, n=22, k=5)
    for i in range(3):
        box((0, 0, 2.328), (0.541, 0.014, 0.017), steel, 0.005, (0, 0, i * P / 3))
    for y, z in [(-0.549, 0.297), (-0.564, 2.025)]:
        box((0, y, z), (0.396, 0.125, 0.166), marine, 0.036, k=2)
        flat_panel((0, y - 0.067, z), 0.308, 0.112, 0.023, 0.021, iron)
    digits((0.037, -0.629, 0.3), "085", 0.084, hot)
    box((-0.101, -0.63, 0.304), (0.036, 0.007, 0.011), hot, 0.004)
    for i in range(3):
        box((0, -0.638, 2.025), (0.091, 0.011, 0.009), ice, 0.002, (0, i * P / 3, 0))
    motion("Impeller", "y")
    note(clearance=["Impeller"])
    edit(
        "Built a cold-storage sight tube around two alpine poppies in an ice bed. Plumbed return lines to four guards, added a below-zero readout and enclosed a six-vane impeller beneath a wire screen"
    )


def wind_cup(p, r):
    with at(p, scale=r):
        turned(
            O,
            [(0.091, -0.005), (0.089, 0.069), (0.047, 0.104), (0.043, 1.269)],
            iron,
            n=12,
        )
        with part("Rotor", (0, 0, 1.28)):
            cyl((0, 0, 1.39), 0.091, 0.207, brass, n=12)
            for i in range(3):
                with at((0, 0, 1.414), rot=(0, 0, i * T / 3)):
                    stick(O, (0.644, 0, 0), 0.037, chrome, n=6)
                    turned(
                        (0.689, 0, 0),
                        [
                            (0.059, -0.239),
                            (0.143, -0.194),
                            (0.217, -0.108),
                            (0.251, -0.027),
                            (0.252, 0.032),
                            (0.22, 0.044),
                            (0.211, -0.047),
                            (0.147, -0.153),
                            (0.057, -0.192),
                        ],
                        fireweed,
                        n=12,
                        rot=(P / 2, 0, 0),
                    )
    motion("Rotor", "y")


def radiosonde():
    # Vertically stitched gores over the pear-shaped envelope.
    n = 96
    profile = [
        (0.078, 0.849),
        (0.123, 0.96),
        (0.241, 1.052),
        (0.481, 1.17),
        (0.711, 1.319),
        (0.921, 1.517),
        (1.024, 1.721),
        (1.064, 1.866),
        (1.078, 1.936),
        (1.082, 2),
        (1.08, 2.074),
        (1.045, 2.238),
        (0.94, 2.482),
        (0.786, 2.734),
        (0.579, 2.921),
        (0.419, 3.009),
        (0.205, 3.076),
        (0.053, 3.098),
    ]

    def loc(r, z, a, d=0):
        w = r * (0.992 + 0.014 * cos(16 * a)) + d
        return (w * cos(a), w * sin(a), z)

    cloth0 = "Ffff0d0"
    # Match the woven panel boundaries without duplicating the full envelope.
    for i in range(16):
        for j, (lo, hi) in enumerate([(0, 6), (6, 8), (8, 10), (10, len(profile) - 1)]):
            band = (
                cloth0 if i % 2 else "Feddbb6",
                "F277b8b",
                "Fe3562f",
                cloth0 if i % 2 else "Ff7e4be",
            )[j]
            if i % 4 == 0 and j == 3:
                band = "Ffbac35"
            points = [
                [loc(r, z, T * k / n) for k in range(6 * i, 6 * i + 7)]
                for r, z in profile[lo : hi + 1]
            ]
            surface(points, band)
    for j in range(8):
        a = T * (j + 0.5) / 8
        tube([loc(r, z, a, 0.001) for r, z in profile], 0.008, "Fce8340", n=5)
    cyl((0, 0, 3.096), 0.081, 0.052, fireweed, b=0.021, n=18)
    cyl((0, 0, 0.878), 0.114, 0.16, fireweed, n=20)
    cyl((0, 0, 0.771), 0.072, 0.097, iron, n=14)
    # A low metal cage supports the data logger, screen and wind cups.
    for s in sides:
        box((s * 0.28, 0, 0.038), (0.075, 0.528, 0.076), marine, 0.022)
        for t in sides:
            beam(
                (s * 0.28, t * 0.206, 0.052),
                (s * 0.28, t * 0.206, 0.408),
                0.037,
                marine,
                0.006,
            )
            box((s * 0.28, t * 0.206, 0.418), (0.071, 0.069, 0.068), gun, 0.021)
            a = atan2(t, s)
            tube(
                [
                    (s * 0.28, t * 0.206, 0.423),
                    loc(0.921, 1.517, a, 0.017),
                    loc(1.024, 1.721, a, 0.02),
                    loc(1.064, 1.866, a, 0.019),
                    loc(1.078, 1.936, a, 0.018),
                ],
                0.013,
                walnut,
                n=7,
            )
            with at(loc(1.079, 1.864, a, 0.009), rot=(0, 0, a + P / 2)):
                flat_panel(O, 0.089, 0.148, 0.028, 0.029, "F9d3828")
                bolt((0, -0.015, 0.012), 0.024, F, gilt)
    box((0, 0, 0.107), (0.598, 0.437, 0.084), steel, 0.023)
    box((0, 0, 0.27), (0.527, 0.401, 0.289), tangerine, 0.029, k=2)
    box((0, 0, 0.418), (0.605, 0.46, 0.038), linen, 0.016)
    flat_panel((-0.06, -0.21, 0.277), 0.278, 0.151, 0.025, 0.016, marine)
    digits((-0.06, -0.227, 0.275), "710", 0.087, mintlamp)
    for z, col in [(0.222, fireweed), (0.324, mintlamp)]:
        disk((0.171, -0.212, z), 0.031, 0.046, col)
    for j in range(5):
        box((0, 0.198, 0.178 + 0.04 * j), (0.317, 0.018, 0.021), marine, 0.006)
    wind_cup((0.174, 0, 0.431), 0.163)
    cyl((-0.154, 0.074, 0.54), 0.043, 0.211, gun, n=12)
    for z in row(4, 0.031):
        cyl((-0.154, 0.074, 0.581 + z), 0.075, 0.014, linen, n=12)
    socket("Lift", (0, 0, 3.123))
    note(clearance=["Rotor"])
    edit(
        "Sewed sixteen fabric gores over a pear-shaped weather balloon with a reinforced signal band. Terminated all four bridles at the radiosonde cage and mounted a spinning three-cup wind gauge beside the shielded sensor"
    )


def gravity():
    # A suspended core in a helical copper field. The three ceramic posts sit outside the windings.
    turned(
        O,
        [
            (0.63, 0),
            (0.727, 0.069),
            (0.727, 0.181),
            (0.677, 0.243),
            (0.526, 0.247),
            (0.464, 0.271),
            (0.397, 0.288),
        ],
        marine,
        n=36,
    )
    for h in [0.101, 0.139, 1.584]:
        ring((0, 0, h), 0.729, 0.013, hot, n=36, k=6)
    for z in [0.255, 1.478]:
        for j in range(3):
            cyl((0, 0, z + 0.042 * j), 0.418 - 0.07 * j, 0.055, brass, n=24)
    turned(
        O,
        [
            (0.383, 1.47),
            (0.718, 1.512),
            (0.735, 1.548),
            (0.723, 1.611),
            (0.679, 1.658),
            (0.402, 1.66),
            (0.31, 1.717),
        ],
        marine,
        36,
    )
    ring((0, 0, 1.679), 0.375, 0.024, hot, n=28)
    for j in range(3):
        with at(rot=(0, 0, T * j / 3 + P / 2)):
            cyl((0.68, 0, 0.892), 0.059, 1.488, iron, n=14)
            for h in [0.267, 1.471]:
                cyl((0.675, 0, h), 0.082, 0.138, gun, n=14)
                for k in (-0.029, 0.029):
                    cyl((0.675, 0, h + k), 0.096, 0.029, linen, n=14)
            beam((0.611, 0, 0.161), (0.692, 0, 0.202), 0.093, gun, 0.011)
            cyl((0.63, 0, 1.651), 0.049, 0.071, iron, n=8)
        for k in range(3):
            with at(rot=(0, 0, T * j / 3 + k * 0.223 + P / 2 + 0.251)):
                box((0.559, 0, 1.659), (0.152, 0.049, 0.022), ink, 0.007)
    for i in range(2):
        path = []
        for k in range(99):
            t = k / 98
            a = T * 2.52 * t + i * P + 0.117
            r = 0.541 - 0.042 * sin(T * t)
            path.append((r * cos(a), r * sin(a), 0.245 + 1.275 * t))
        tube(path, 0.033, copper, n=10)
        for x, y, h in path[::98]:
            cyl((x, y, h), 0.056, 0.076, brass, n=10)
    with part("Core", (0, 0, 0.905)):
        ell((0, 0, 0.899), 0.222, hot, n=21, m=13)
        for j in range(5):
            with at((0, 0, 0.906), rot=(0, 0, j * T / 5)):
                turned(
                    (0.273, 0, 0),
                    [
                        (0.023, -0.229),
                        (0.066, -0.09),
                        (0.073, 0.054),
                        (0.051, 0.133),
                        (0.026, 0.198),
                    ],
                    iron,
                    n=10,
                    warp=lambda a, r, z, i: (cos(a) * r - z * z * 1.566, sin(a) * r, z),
                )
                for s in sides:
                    ell((0.227, 0, 0.177 * s), (0.054, 0.05, 0.047), brass, n=10)
                ell((0.348, 0, 0), (0.029, 0.027, 0.082), "D99cffe", n=10)
        ring((0, 0, 0.905), 0.375, 0.015, hot, n=28, k=6)
        ring((0, 0, 0.905), 0.389, 0.023, brass, (1, 0, 1), n=26, k=6)
    motion("Core", "y")
    note(clearance=["Core"])
    edit(
        "Threaded two independent copper windings around a rotating luminous core. Spaced the caged poles inside the coils and supported the upper shroud on separate ceramic standoffs"
    )


def quake():
    # A field seismometer with the trace drawn directly on the paper drum.
    varnish = board("a65530")
    for s in sides:
        for t in sides:
            cyl((s * 0.603, t * 0.284, 0.046), 0.066, 0.092, rubber)
    press(
        O,
        [
            (0.061, 1.387, 0.736, 0.062),
            (0.083, 1.432, 0.773, 0.079),
            (0.191, 1.432, 0.773, 0.081),
            (0.207, 1.401, 0.741, 0.074),
        ],
        varnish,
    )
    box((0, 0, 0.208), (1.389, 0.712, 0.037), marine, 0.016)
    for s in sides:
        box((s * 0.592, 0.11, 0.706), (0.102, 0.149, 0.997), marine, 0.021)
        for z in [0.266, 1.157]:
            box((s * 0.592, 0.11, z), (0.134, 0.174, 0.071), brass, 0.009)
        beam((s * 0.598, 0.287, 0.209), (s * 0.598, 0.151, 0.503), 0.067, iron, 0.009)
        box((s * 0.556, -0.182, 0.298), (0.063, 0.134, 0.186), gun, 0.018)
        cyl((s * 0.561, -0.182, 0.378), 0.067, 0.076, gun, X)
        cyl((s * 0.61, -0.182, 0.378), 0.047, 0.028, chrome, X)
        box((s * 0.611, -0.386, 0.137), (0.117, 0.022, 0.103), brass, 0.013)
        bolt((s * 0.616, -0.401, 0.137), 0.023, F, iron)
    box((0, 0.112, 1.205), (1.344, 0.195, 0.112), gun, 0.016)
    flat_panel((0, -0.383, 0.135), 0.841, 0.108, 0.031, 0.026, marine)
    for j, x in enumerate(row(3, 0.309)):
        disk((x, -0.411, 0.134), 0.043, 0.043, iron)
        box(
            (x, -0.433, 0.134),
            (0.009, 0.007, 0.057),
            ivory,
            0.003,
            (0, 0.31 - 0.584 * j, 0),
        )
    with part("Chart", (0, -0.182, 0.378)):
        cyl((0, -0.182, 0.378), 0.118, 1.017, linen, X, n=44, b=0.007)
        for s in sides:
            cyl((s * 0.497, -0.182, 0.378), 0.132, 0.049, brass, X, n=35)
        for x in row(19, 0.047):
            ring((x, -0.182, 0.378), 0.118, 0.0013, "e3c392", X, n=28, k=4)
        for j in range(3):
            path = []
            for k in range(110):
                x = k * 0.0083 - 0.45
                amp = 0.021 + 0.174 * exp(-(((x - 0.122 * j + 0.109) / 0.093) ** 2))
                a = (
                    0.197
                    + j * 0.873
                    + amp * (0.691 * sin(k * 2.411) + 0.877 * sin(k * 1.104))
                )
                path.append((x, -0.182 - 0.119 * cos(a), 0.378 + 0.119 * sin(a)))
            tube(path, 0.0036, [fireweed, marine, red][j], n=5)
    for j, x in enumerate(row(3, 0.317)):
        key = "Mass_" + str(j + 1)
        box((x, 0.111, 1.148), (0.122, 0.074, 0.084), brass, 0.009)
        with part(key, (x, 0.107, 1.102)):
            cyl((x, 0.107, 1.1), 0.0058, 0.027, brass, Y, n=12)
            cyl((x, 0.107, 1.0965), 0.003, 0.108, brass, X, n=8)
            for s in sides:
                stick(
                    (x + s * 0.052, 0.107, 1.097),
                    (x + s * 0.067, 0.107, 0.813),
                    0.009,
                    chrome,
                    n=6,
                )
            turned(
                (x, 0.107, 0),
                [
                    (0.047, 0.572),
                    (0.094, 0.584),
                    (0.104, 0.642),
                    (0.104, 0.809),
                    (0.066, 0.831),
                ],
                brass,
                n=18,
            )
            for z in [0.624, 0.772]:
                ring((x, 0.107, z), 0.104, 0.012, nickel, n=18, k=5)
            tube(
                [
                    (x, 0.112, 0.613),
                    (x, -0.079, 0.578),
                    (x, -0.178, 0.557),
                    (x, -0.181, 0.512),
                ],
                0.013,
                gun,
                n=6,
            )
            cyl((x, -0.18, 0.516), 0.006, 0.03, cherry, n=6)
        motion(key, "z", [-4.6, 4.6])
    motion("Chart", "x")
    note(clearance=["Chart", "Mass_1", "Mass_2", "Mass_3"])
    edit(
        "Turned the seismic array into a field recorder with three independently hung brass masses, fine styluses and a live-axis chart drum. Wound a gridded paper roll around the spindle and traced three distinct tremors"
    )


def vacuum():
    from plant import motor_block

    baseplate(1.696, 1.284)
    with at((-0.226, 0, 0)):
        turned(
            O,
            [
                (0.533, 0.171),
                (0.601, 0.209),
                (0.601, 0.311),
                (0.576, 0.331),
                (0.459, 0.342),
            ],
            marine,
            n=30,
        )
        ring((0, 0, 0.327), 0.546, 0.02, brass, n=36)
        for x, y in circle(12):
            bolt((x * 0.563, y * 0.563, 0.332), 0.024, Z, chrome)
        turned(
            O,
            [
                (0.526, 0.338),
                (0.516, 0.374),
                (0.518, 0.973),
                (0.502, 1.131),
                (0.415, 1.248),
                (0.301, 1.327),
                (0.137, 1.375),
                (0.09, 1.433),
            ],
            "T7fbccb",
            n=38,
            cap=False,
        )
        turned(
            O,
            [(0.144, 1.374), (0.135, 1.422), (0.067, 1.476), (0.052, 1.528)],
            brass,
            n=20,
        )
        handwheel((0, 0, 1.544), 0.131, fireweed, Z, k=4)
        for s in sides:
            # Thin safety bow reaches over the glass to the vacuum fitting.
            tube(
                [
                    (s * 0.561, 0.022, 0.279),
                    (s * 0.561, 0.022, 1.113),
                    (s * 0.511, 0.022, 1.274),
                    (s * 0.289, 0.022, 1.39),
                    (s * 0.083, 0.022, 1.413),
                ],
                0.027,
                gun,
            )
            cyl((s * 0.561, 0.022, 0.404), 0.044, 0.143, steel, n=12)
        cyl((0, 0, 0.419), 0.121, 0.164, brass, n=16)
        cyl((0, 0, 0.521), 0.027, 0.057, chrome, n=12)
        with part("Orrery", (0, 0, 0.559)):
            turned(O, [(0.071, 0.551), (0.079, 0.582), (0.031, 0.615)], brass, n=12)
            with at((0, 0, 0.828), (0.164, 0.488, 0)):
                # A ringed gas giant in a glass bell, with banded cloud belts.
                turned(
                    O,
                    [
                        (
                            0.249 * sin(0.088 + (P - 0.176) * i / 22),
                            -0.249 * cos(0.088 + (P - 0.176) * i / 22),
                        )
                        for i in range(23)
                    ],
                    peach,
                    n=27,
                    warp=lambda a, r, z, i: (
                        r * cos(a),
                        r * sin(a),
                        z + 0.011 * sin(3 * a + z * 7),
                    ),
                    shade=lambda a, r, z, i: mix(
                        ["dda172", "f3c383", "db7551", "fedfb0", "b5564b"][i % 5],
                        peach,
                        0.374 + 0.166 * sin(4 * a + z),
                    ),
                )
                for r, t, c in [
                    (0.295, 0.023, brass),
                    (0.348, 0.066, "e2b675"),
                    (0.397, 0.016, "e2a259"),
                ]:
                    turned(
                        O,
                        [
                            (r - 0.5 * t, -0.009),
                            (r + 0.5 * t, -0.009),
                            (r + t * 0.5, 0.01),
                            (r - 0.5 * t, 0.01),
                        ],
                        c,
                        n=35,
                        closed=True,
                    )
                cyl(O, 0.006, 0.802, brass, X, n=6)
                ell((0.192, -0.151, -0.044), (0.054, 0.047, 0.029), fireweed, n=10)
            tube(
                [
                    (0, 0, 0.572),
                    (-0.122, 0.061, 0.651),
                    (-0.21, 0.093, 0.819),
                    (-0.321, 0.077, 0.975),
                    (-0.306, 0.05, 1.121),
                ],
                0.009,
                brass,
                n=6,
            )
            ell((-0.306, 0.05, 1.121), 0.061, ice, n=13)
    with at((0.602, -0.015, 0.489)):
        box((0, 0, -0.281), (0.422, 0.834, 0.083), gun, 0.014)
        box((0, 0, -0.19), (0.212, 0.531, 0.246), iron, 0.021)
        motor_block(O, 0.22, 0.667, bay, rot=(P / 2, 0, 0), fins=11)
        box((0, 0.165, 0.221), (0.228, 0.222, 0.102), marine, 0.02)
        tube(
            [(0, 0.168, 0.253), (0, 0.158, 0.45), (0, 0.04, 0.551), (0, -0.148, 0.551)],
            0.039,
            brass,
        )
        instrument((0, -0.163, 0.554), 0.16, 0.972)
        tube(
            [
                (0, 0.28, 0),
                (0, 0.491, 0),
                (-0.198, 0.574, 0.018),
                (-0.692, 0.585, -0.184),
                (-0.734, 0.508, -0.221),
            ],
            0.033,
            brass,
        )
    motion("Orrery", "y")
    note(clearance=["Orrery"])
    edit(
        "Reshaped the vacuum vessel into a bell jar with a hand valve, twin guards and a side pump. Painted cloud bands around a turning scale planet with three separate equatorial rings and a small moon"
    )
