"""Natural history collection. The same articulated skull mounts on the skeleton."""

from forms import *
from joinery import walnut, chestnut

fossil = "d7bc8d"
suture = "a67b51"
ridge = "e3ceaa"
bone = "ddc9a6"
tip = "f7ebc9"
museum = "Md09947"


def ccw(line):
    return (
        line
        if sum(a * d - b * c for (a, b), (c, d) in zip(line, line[1:] + line[:1])) > 0
        else line[::-1]
    )


def girth(y, z=1.24):
    stations = [
        (-1.8, 0.137),
        (-1.49, 0.274),
        (-1.11, 0.389),
        (-0.523, 0.451),
        (0.11, 0.514),
        (0.487, 0.716),
        (0.924, 0.779),
        (1.301, 0.708),
        (1.609, 0.491),
    ]
    for (a, u), (b, v) in zip(stations, stations[1:]):
        if a <= y < b:
            return u + (v - u) * (y - a) / (b - a) - 0.124 * (z - 1.274) ** 2
    return 0.487


def strut_loop(outline, holes, fn, c, thick=0.185):
    # Warped solid cutout, with a raised bevel around each skull opening.
    def soften(shape, f):
        return [
            (y + (u - y) * t, z + (v - z) * t)
            for (y, z), (u, v) in zip(shape, shape[1:] + shape[:1])
            for t in [f, 1 - f]
        ]

    outline = soften(outline, 0.142)
    holes = [soften(h, 0.211) for h in holes]
    model = source.model
    obj = model.active
    first = len(obj.v)
    with at(rot=SIDE):
        cutout(ccw(outline), [ccw(h) for h in holes], thick, c)
    inv = model.linear.inverted()
    for k in range(first, len(obj.v)):
        p = inv @ (obj.v[k] - model.offset)
        center = fn(p.y, p.z)
        contour = 0.018 * sin(17 * p.y + 3 * p.z) * cos(13 * p.z - 5 * p.y)
        obj.v[k] = model.world((center + p.x + contour, p.y, p.z))
        obj.c[k] = pigment(
            mix(
                c,
                "f5deb4",
                (0.27 + 0.189 * sin(p.y * 3 - p.z * 2) + 0.054 * sin(p.z * 11)),
            )
        )[1]
    for i, line in enumerate([outline] + holes):
        depth = thick * 0.296
        path = [(fn(y, z) + depth, y, z) for y, z in line]
        tube(
            path,
            [
                (
                    0.048 + 0.017 * sin(y * 13 - z * 11)
                    if i
                    else 0.063 + 0.013 * cos(y * 9 + z * 17)
                )
                for x, y, z in path
            ],
            c,
            8,
            True,
        )


def fang(p, r, h, lower=False):
    with at(p, rot=(0, 0, 0) if lower else (0, P, 0)):

        def shape(a, w, z, j):
            return w * cos(a) * 0.76, w * sin(a) + 0.118 * z * z / h, z

        turned(
            O,
            [
                (r * 0.74, -0.047),
                (r, 0.018),
                (r * 0.826, h * 0.342),
                (r * 0.542, h * 0.694),
                (r * 0.228, h * 0.91),
                (r * 0.081, h),
            ],
            tip,
            9,
            shape,
            lambda a, w, z, k: mix("b9884f", tip, [0, 0.391, 0.77, 0.92, 1, 0.87][k]),
        )


def rex(skull_name="Jaw"):
    # Local axis +Y points to the occiput. Split maxilla, descending jugal,
    # keyhole orbit, open nares, antorbital and temporal fenestrae.
    roof = [
        (-1.674, 1.375),
        (-1.603, 1.559),
        (-1.321, 1.677),
        (-0.933, 1.709),
        (-0.328, 1.824),
        (0.083, 1.948),
        (0.266, 2.077),
        (0.382, 2.144),
        (0.574, 2.139),
        (0.772, 2.042),
        (0.994, 2.038),
        (1.189, 2.086),
        (1.383, 2.017),
        (1.527, 1.858),
    ]
    edge = [
        (-1.594, 1.092),
        (-1.367, 1.046),
        (-0.864, 1.089),
        (-0.465, 1.134),
        (-0.102, 1.156),
        (0.266, 1.201),
        (0.418, 1.275),
        (0.742, 1.239),
        (0.987, 1.273),
        (1.104, 1.152),
        (1.217, 1.102),
        (1.374, 1.186),
        (1.48, 1.408),
        (1.559, 1.756),
    ]
    holes = [
        [
            (-1.488, 1.389),
            (-1.434, 1.299),
            (-1.24, 1.284),
            (-1.004, 1.397),
            (-0.948, 1.545),
            (-1.246, 1.551),
            (-1.421, 1.482),
        ],
        [
            (-0.889, 1.342),
            (-0.704, 1.276),
            (-0.34, 1.292),
            (-0.052, 1.372),
            (0.063, 1.676),
            (-0.024, 1.749),
            (-0.258, 1.724),
            (-0.772, 1.546),
        ],
        [
            (0.253, 1.889),
            (0.276, 1.741),
            (0.487, 1.395),
            (0.586, 1.373),
            (0.703, 1.568),
            (0.801, 1.789),
            (0.721, 1.933),
            (0.522, 2.004),
            (0.386, 1.996),
        ],
        [
            (0.841, 1.533),
            (0.928, 1.423),
            (1.22, 1.354),
            (1.307, 1.529),
            (1.382, 1.804),
            (1.208, 1.892),
            (1.036, 1.854),
        ],
    ]
    for s in sides:
        with at(scale=(s, 1, 1)):
            strut_loop(edge + roof[::-1], holes, girth, fossil)
            # A sweep of brow ridges, short hornlets and pitted maxillary surfaces.
            brow = roof[5:10]
            tube(
                [(girth(y, z) + 0.049, y, z - 0.021) for y, z in brow],
                [0.064, 0.089, 0.109, 0.111, 0.056],
                ridge,
                10,
            )
            stick(
                (0.677, 0.522, 2.086), (0.791, 0.578, 2.226), 0.097, fossil, 0.019, n=8
            )
            for j, (y, z) in enumerate(
                [
                    (-1.521, 1.212),
                    (-1.382, 1.167),
                    (-1.186, 1.179),
                    (-0.978, 1.223),
                    (-0.587, 1.204),
                    (-0.347, 1.212),
                    (-0.144, 1.251),
                    (0.24, 1.281),
                ]
            ):
                ell(
                    (girth(y, z) + 0.089, y, z), (0.014, 0.032, 0.022), suture, n=7, m=4
                )
            for j in range(12):
                y = -1.501 + j * 0.142
                z = 1.063 + 0.082 * (y + 1.33)
                h = [
                    0.225,
                    0.26,
                    0.291,
                    0.249,
                    0.311,
                    0.342,
                    0.323,
                    0.267,
                    0.253,
                    0.22,
                    0.196,
                    0.154,
                ][j]
                fang((girth(y, z) + 0.02, y, z), 0.064 + 0.006 * sin(j * 3), h)
            # Cheek at the back of the jaw and the narrow temporal arch.
            tube(
                [
                    (0.634, 1.261, 1.144),
                    (0.736, 1.146, 1.238),
                    (0.811, 0.89, 1.301),
                    (0.785, 0.59, 1.318),
                    (0.684, 0.442, 1.292),
                ],
                [0.096, 0.119, 0.091, 0.064, 0.062],
                ridge,
                10,
            )
            stick((0.678, 0.628, 1.299), (0.169, 0.611, 1.449), 0.071, bone, 0.096, n=9)
            # Overlapping laminae thicken the base of the orbit and the bite ridge.
            curl(
                [
                    (0.724, 0.247, 1.947),
                    (0.658, 0.168, 1.776),
                    (0.689, 0.397, 1.417),
                    (0.803, 0.549, 1.305),
                ],
                0.068,
                fossil,
                k=12,
                n=8,
            )
            tube(
                [(girth(y, z) + 0.096, y, z + 0.034) for y, z in edge[:7]],
                [0.026, 0.036, 0.032, 0.04, 0.055, 0.041, 0.039],
                ridge,
                n=7,
            )
            # A plain pivot retainer overlaps the skull and rides just outside the jaw.
            tube(
                [
                    (0.713, 1.258, 1.219),
                    (0.809, 1.209, 1.204),
                    (0.859, 1.194, 1.157),
                    (0.868, 1.193, 0.981),
                ],
                [0.067, 0.061, 0.047, 0.042],
                bone,
                n=10,
            )
            disk((0.87, 1.193, 0.981), 0.086, 0.081, museum, X, n=12)
            bolt((0.914, 1.193, 0.981), 0.034, X, gun)
    # Nasals narrow at the eye and broaden into a low crested cranium.
    roof_rings = []
    for y, z in roof[::-1]:
        w = girth(y, z)
        h = 0.095 if y < 0.73 else 0.134
        roof_rings.append([(x * w, y, z - h * 0.799 + v * h) for x, v in circle(16)])
    skin(roof_rings, ridge)
    for y, w, h, z in [
        (-1.621, 0.291, 0.148, 1.208),
        (-1.509, 0.307, 0.114, 1.118),
        (1.334, 0.675, 0.272, 1.739),
        (0.977, 0.494, 0.149, 1.875),
    ]:
        ell((0, y, z), (w, 0.157, h), fossil, n=13, m=8, q=0.742)
    for x in [-0.091, 0.091]:
        fang((x, -1.588, 1.037), 0.071, 0.236)
    ell((0, 1.391, 1.421), (0.356, 0.191, 0.242), bone, n=14, m=9)
    for s in sides:
        stick(
            (0.18 * s, 1.411, 1.511),
            (0.649 * s, 1.273, 1.152),
            0.126,
            fossil,
            0.083,
            n=10,
        )
    ring((0, 1.551, 1.504), 0.178, 0.072, ridge, Y, n=14)
    # Dentaries are a little narrower and teeth interlock between the upper sockets.
    pivot = (0, 1.193, 0.981)
    with part(skull_name, pivot):

        def width(y, z):
            return girth(y, 1.093) - 0.059

        for s in sides:
            with at(scale=(s, 1, 1)):
                dentary = [
                    (-1.596, 0.463),
                    (-1.523, 0.261),
                    (-1.266, 0.243),
                    (-0.815, 0.289),
                    (-0.142, 0.357),
                    (0.497, 0.483),
                    (0.968, 0.661),
                    (1.312, 0.763),
                    (1.399, 0.936),
                    (1.213, 1.015),
                    (1.01, 0.956),
                    (0.827, 1.013),
                    (0.651, 0.998),
                    (0.431, 0.827),
                    (0.027, 0.664),
                    (-0.604, 0.589),
                    (-1.146, 0.558),
                    (-1.518, 0.555),
                ]
                hollow = [
                    (0.081, 0.548),
                    (0.457, 0.558),
                    (0.836, 0.739),
                    (0.807, 0.837),
                    (0.572, 0.813),
                    (0.291, 0.667),
                ]
                strut_loop(dentary, [hollow], width, "c8a775", 0.139)
                for j in range(12):
                    y = -1.42 + j * 0.142
                    z = 0.54 + 0.116 * max(0, y + 1.162)
                    fang(
                        (width(y, 1), y, z),
                        0.056,
                        0.202 + 0.041 * sin(j * 1.8) - 0.008 * j,
                        True,
                    )
                ell((0.624, 1.219, 0.956), (0.148, 0.144, 0.099), fossil, n=11, m=7)
                disk((0.764, 1.193, 0.981), 0.028, 0.092, gun, X, n=10)
        ell((0, -1.471, 0.391), (0.274, 0.159, 0.167), fossil, n=16, m=8, q=0.631)
        for x in [-0.054, 0.054]:
            fang((x, -1.524, 0.531), 0.05, 0.162, True)
    motion(skull_name, "x", [-1, 10])
    socket("Neck", (0, 1.546, 1.456))


def dinosaur():
    press(
        O,
        [
            (0, 1.548, 2.223, 0.161),
            (0.049, 1.603, 2.271, 0.139),
            (0.131, 1.592, 2.27, 0.141),
            (0.191, 1.524, 2.152, 0.142),
        ],
        walnut,
    )
    gasket((0, 0, 0.129), 1.598, 2.262, 0.141, 0.012, museum, Z)
    for y, h in [(-0.556, 2.18), (0.611, 1.929)]:
        lathe(
            (0, y, 0.181),
            [
                (0.138, 0),
                (0.163, 0.041),
                (0.092, 0.082),
                (0.044, 0.124),
                (0.044, h - 0.113),
            ],
            iron,
            14,
        )
        for z in [0.284, 1.289]:
            disk((0, y, z), 0.055, 0.052, museum, Z, n=12)
    stick((0, -0.556, 1.88), (0, 0.638, 1.88), 0.025, iron, n=10)
    for t in sides:
        disk((0.678 * t, -0.923, 0.193), 0.032, 0.021, brass, Z, n=10)
    with at((0, 0, 0.497)):
        rex()
    note(clearance=["Jaw"])
    edit(
        "Rebuilt a tyrannosaur skull around open nares, orbital and temporal arches, an irregular brow and paired jaw windows. Set staggered recurved teeth above a pivoting mandible and supported the cast on an inset walnut museum base"
    )
