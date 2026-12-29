"""Comedy freight and pieces for the summer parade."""

from forms import *
from waterworks import bath_duck
from joinery import chestnut, rosewood, beech, walnut, cloth
from wildlife import taper_curve
from vault import jewel
from plant import instrument
from volatile import midnight
from fieldwork import skid

salt = "Fffedce"
scarlet = "Fd84c2e"
royalblue = "F284577"
plum = "F722251"
bronze = "Mca883b"
sunset = "Jf25f42"


def admiral():
    # Echo the tub duck, redrawn at parade scale so its edges hold up close.
    with at((0, 0, 0.336), scale=6.0):
        bath_duck(True)
    for s in sides:
        for j in range(3):
            h = 0.074 + 0.041 * (j % 2)
            t = 0.806 + 0.087 * j
            d = sqrt(1 - (h / 0.798) ** 2)
            ell(
                (s * 0.814 * d * sin(t), -0.588 - 0.847 * d * cos(t), 1.302 + h),
                (0.026, 0.022, 0.022),
                gloss("ef812b"),
                n=9,
            )
    # Rolled neckerchief with a reef knot and a pair of notched tails.
    tube(
        [
            (
                0.749 * cos(a),
                -0.502 + 0.765 * sin(a),
                0.903 + 0.138 * sin(a) + 0.036 * cos(a),
            )
            for a in [j * T / 36 for j in range(36)]
        ],
        0.092,
        scarlet,
        n=10,
        loop=True,
    )
    for s in sides:
        with at((0, -1.228, 0.741), (0.515, 0, s * 0.51)):
            strip(
                [
                    (0, 0, 0),
                    (0, -0.187, -0.041),
                    (0.033, -0.313, -0.156),
                    (0.03, -0.371, -0.301),
                ],
                0.155,
                0.036,
                scarlet,
            )
            box(
                (0.025, -0.357, -0.252),
                (0.154, 0.044, 0.049),
                salt,
                0.007,
                (1.22, 0, 0),
            )
    ell((0, -1.299, 0.778), (0.166, 0.128, 0.131), scarlet, n=17, q=0.772)
    # A tilted cap, stitched band, crown button and raised anchor.
    with at((0.111, -0.522, 1.927), rot=(0.146, 0.159, -0.217)):
        turned(
            O,
            [(0.434, -0.028), (0.506, 0.018), (0.486, 0.163), (0.459, 0.207)],
            royalblue,
            n=30,
        )
        for h in [0.056, 0.122]:
            ring((0, 0, h), 0.501 - 0.136 * (h - 0.05), 0.009, salt, n=29, k=5)
        turned(
            O,
            [
                (0.451, 0.156),
                (0.528, 0.191),
                (0.566, 0.264),
                (0.527, 0.332),
                (0.336, 0.398),
                (0.123, 0.419),
            ],
            salt,
            n=30,
            warp=lambda a, r, z, i: (r * cos(a), r * sin(a), z + 0.016 * sin(8 * a)),
        )
        cyl((0, 0, 0.431), 0.071, 0.071, royalblue, n=15)
        for i in range(7):
            a = T * i / 7
            tube(
                [
                    (r * cos(a), r * sin(a), h)
                    for r, h in [
                        (0.021, 0.421),
                        (0.332, 0.397),
                        (0.529, 0.332),
                        (0.563, 0.265),
                    ]
                ],
                0.006,
                "Fefce90",
                n=5,
            )
        disk((0, -0.529, 0.146), 0.145, 0.079, midnight, Y)
        ring((0, -0.574, 0.211), 0.029, 0.009, gilt, F, n=12, k=5)
        stick((0, -0.574, 0.195), (0, -0.574, 0.049), 0.012, gilt, n=7)
        stick((-0.056, -0.574, 0.164), (0.056, -0.574, 0.164), 0.009, gilt, n=7)
        curl(
            [(-0.094, -0.574, 0.098), (0, -0.574, -0.001), (0.094, -0.574, 0.098)],
            0.012,
            gilt,
            11,
            6,
        )
        for s in sides:
            strip(
                [
                    (0, 0.48, 0.077),
                    (0.043 * s, 0.559, 0.041),
                    (0.15 * s, 0.641, -0.068),
                    (0.173 * s, 0.706, -0.22),
                ],
                0.084,
                0.021,
                royalblue,
            )
    # A small inflation valve on the rump and a raised three-feather tail.
    for j in [-1, 0, 1]:
        with at((j * 0.179, 1.189, 0.91), (0.612, 0, -j * 0.314)):
            ell((0, 0.142, 0), (0.179, 0.388, 0.132), gloss("ffcc28"), n=16)
    disk((0, 1.504, 0.521), 0.071, 0.123, "d5922d", Y)
    disk((0, 1.575, 0.521), 0.052, 0.024, brass, Y, n=10)
    edit(
        "Recut the bathtub duck at parade scale with smoother cheeks and feathered wings. Added a sailor's cap, raised anchor, neckerchief knot, three tail feathers and a valve at the waterline"
    )


def throne():
    porcelain = gloss("fffae7")
    # The lower flare follows the bowl back into its siphon.
    turned(
        (0, -0.067, 0),
        [
            (0.39, 0),
            (0.422, 0.054),
            (0.403, 0.126),
            (0.312, 0.173),
            (0.279, 0.371),
            (0.336, 0.544),
            (0.414, 0.606),
        ],
        porcelain,
        n=29,
        warp=lambda a, r, z, j: (r * cos(a), r * 1.257 * sin(a) + 0.108, z),
    )
    tube(
        [(0, 0.313, 0.268), (0, 0.561, 0.26), (0, 0.521, 0.597), (0, 0.306, 0.677)],
        0.151,
        porcelain,
        n=18,
    )
    with at((0, -0.175, 0), scale=(1, 1.27, 1)):
        turned(
            O,
            [
                (0.239, 0.416),
                (0.417, 0.541),
                (0.557, 0.684),
                (0.613, 0.936),
                (0.607, 0.996),
                (0.557, 1.031),
                (0.493, 0.996),
                (0.475, 0.915),
                (0.356, 0.758),
                (0.251, 0.667),
            ],
            porcelain,
            n=32,
        )
        cyl((0, 0, 0.762), 0.352, 0.052, "W5cbad4", n=28)
        turned(
            O,
            [
                (0.483, 1.038),
                (0.595, 1.039),
                (0.612, 1.074),
                (0.588, 1.127),
                (0.506, 1.146),
                (0.423, 1.121),
                (0.402, 1.092),
                (0.43, 1.046),
            ],
            plum,
            32,
            closed=True,
        )
        ring((0, 0, 1.091), 0.605, 0.017, brass, n=30, k=6)
    press(
        (0, 0.707, 0),
        [
            (0.451, 0.799, 0.359, 0.143),
            (0.638, 1.015, 0.475, 0.179),
            (1.551, 1.083, 0.521, 0.107),
            (1.621, 1.039, 0.487, 0.128),
        ],
        porcelain,
        n=5,
    )
    box((0, 0.696, 1.628), (1.144, 0.595, 0.091), brass, 0.038)
    flat_panel((0, 0.45, 1.363), 0.558, 0.268, 0.052, 0.058, plum)
    # A single ornamental flush lever, sceptre armrests and a coronet.
    disk((0.322, 0.42, 1.524), 0.075, 0.094, brass)
    beam((0.331, 0.367, 1.511), (0.518, 0.332, 1.431), (0.027, 0.041), brass, 0.008)
    ell((0.527, 0.323, 1.43), 0.046, "Jaf1540", n=13)
    for s in sides:
        taper_curve(
            [
                (s * 0.458, -0.248, 0.687),
                (s * 0.668, -0.219, 0.837),
                (s * 0.697, -0.304, 1.079),
                (s * 0.677, -0.409, 1.138),
            ],
            [0.066, 0.048, 0.047, 0.067],
            bronze,
        )
        beam((s * 0.468, 0.692, 0.976), (s * 0.68, 0.365, 1.188), 0.095, bronze, 0.013)
        box((s * 0.677, -0.006, 1.189), (0.133, 0.877, 0.089), brass, 0.034, k=2)
        box((s * 0.677, -0.021, 1.246), (0.152, 0.803, 0.093), plum, 0.04, k=2)
        ell((s * 0.679, -0.423, 1.18), 0.074, gilt)
    with at((0, 0.698, 1.645), scale=(1.56, 0.81, 1.0)):
        turned(
            O,
            [
                (0.306, 0.024),
                (0.321, 0.148),
                (0.323, 0.189),
                (0.279, 0.17),
                (0.265, 0.017),
            ],
            gilt,
            n=32,
            closed=True,
        )
        ell((0, 0, 0.162), (0.296, 0.301, 0.169), plum, n=19)
        for i in range(10):
            with at(rot=(0, 0, i * T / 10)):
                poly(
                    [(-0.106, 0.135), (0.106, 0.135), (0.013, 0.347)],
                    0.306,
                    0.026,
                    brass,
                    F,
                )
                ell((0, -0.31, 0.343), 0.029, gilt, n=10)
                jewel(
                    (0, -0.329, 0.106),
                    0.041,
                    "Jb21a38" if i % 2 else "J28728c",
                    (P / 2, 0, 0),
                )
    cyl((0, 0.699, 1.999), 0.029, 0.116, gilt)
    ell((0, 0.699, 2.081), 0.069, "Je42135", n=14)
    # Paper comes with the throne.
    tube(
        [
            (-0.458, 0.672, 0.791),
            (-0.747, 0.672, 0.791),
            (-0.803, 0.605, 0.79),
            (-0.803, 0.26, 0.79),
        ],
        0.024,
        brass,
        n=8,
    )
    cyl((-0.806, 0.42, 0.792), 0.163, 0.299, ivory, Y, n=21)
    disk((-0.806, 0.266, 0.792), 0.069, 0.028, walnut)
    strip(
        [
            (-0.927, 0.421, 0.867),
            (-0.969, 0.421, 0.752),
            (-0.971, 0.421, 0.579),
            (-0.945, 0.421, 0.486),
        ],
        0.277,
        0.013,
        white,
        Y,
    )
    edit(
        "Formed an open glazed bowl, trap, cistern and plum seat, then gave the royal flush a jewelled coronet, padded arms, sceptre lever and its own trailing roll of paper"
    )


def flying_hen():
    # Inflated panels with dimples along the heat seals.
    c = gloss("fff3d2")

    def inflate(t, a, offset=0):
        r = (0.998 - 0.083 * sin(t)) * cos(t) * (1 - 0.017 * cos(a * 12)) + offset
        return (r * cos(a), r * sin(a), 2.147 + 1.274 * sin(t))

    levels = [-1.525 + j * 3.05 / 18 for j in range(19)]
    skin([[inflate(t, i * T / 72) for i in range(72)] for t in levels], c)
    for k in range(12):
        a = T * k / 12
        tube([inflate(t, a, 0.002) for t in levels], 0.008, gloss("f5d69c"), n=5)
    cyl((0, 0, 0.882), 0.126, 0.134, sunset, n=16)
    # Basket of tomorrow's eggs, tied to four vinyl tabs.
    with at((0, 0, 0.032)):
        turned(
            O,
            [
                (0.261, -0.032),
                (0.32, 0.029),
                (0.346, 0.314),
                (0.371, 0.376),
                (0.32, 0.371),
                (0.31, 0.238),
            ],
            chestnut,
            n=20,
        )
        for z in row(8, 0.043):
            ring((0, 0, 0.196 + z), 0.342 + 0.079 * z, 0.024, beech, n=20, k=5)
        for k in range(7):
            a = k * T / 7
            ell(
                (0.219 * cos(a), 0.219 * sin(a), 0.349),
                (0.097, 0.091, 0.128),
                white,
                n=12,
                q=0.98,
            )
        ell((0, 0, 0.368), (0.108, 0.117, 0.136), cream, n=14)
    for s in sides:
        for t in sides:
            a = atan2(t, s)
            p = inflate(-0.766, a, 0.002)
            stick((0.245 * s, 0.245 * t, 0.287), p, 0.014, walnut, n=8)
            ell(p, (0.072, 0.062, 0.061), sunset, n=10)
            stick(
                (s * 0.196, t * 0.196, 0.036),
                (s * 0.251, t * 0.251, 0.407),
                0.022,
                chestnut,
                n=7,
            )
        ell(
            (s * 0.962, 0.068, 2.137),
            (0.21, 0.603, 0.493),
            gloss("fec865"),
            rot=(0.274, 0, 0),
            n=22,
        )
        for j in range(3):
            ell(
                (s * 1.092, 0.123 * j, 1.926 + 0.129 * j),
                (0.102, 0.352, 0.126),
                gloss("ffdf95"),
                rot=(0.334, 0, 0),
                n=14,
            )
        ell((s * 0.433, -0.867, 2.344), (0.12, 0.091, 0.168), eye, n=17)
        ell((s * 0.454, -0.946, 2.405), 0.036, white, n=12)
        ell(
            (s * 0.482, -0.86, 2.128),
            (0.167, 0.038, 0.071),
            gloss("ffada1"),
            rot=(0, 0, 0.501 * s),
            n=12,
        )
        ell(
            (s * 0.102, -0.996, 1.874),
            (0.137, 0.106, 0.247),
            sunset,
            rot=(0, 0.119 * s, 0),
            n=16,
        )
    for j in [-1, 0, 1]:
        ell(
            (0, j * 0.303, 3.437 - 0.071 * j * j),
            (0.159, 0.242, 0.329 - 0.06 * j * j),
            sunset,
            rot=(-0.216, 0, 0),
            n=17,
        )
        ell(
            (0.216 * j, 0.908, 2.543 - 0.059 * j * j),
            (0.236, 0.382, 0.226),
            gloss("ea6626"),
            rot=(0.818, 0, -j * 0.264),
            n=15,
        )
    press(
        (0, -1.007, 2.134),
        [
            (-0.026, 0.453, 0.309, 0.113),
            (0.03, 0.439, 0.359, 0.122),
            (0.163, 0.076, 0.069, 0.034),
            (0.18, 0.012, 0.011, 0.005),
        ],
        gloss("ffad2c"),
        (P / 2, 0, 0),
    )
    ell((0, -1.072, 2.056), (0.206, 0.197, 0.074), gloss("e47722"), n=15)
    edit(
        "Inflated a heat-seamed parade hen with lobed wings, a swept comb and tail. Tied each bridle to a welded tab and put a clutch of eggs in the wickerwork gondola"
    )


def toast():
    # Form the shell as a return. The toast really travels down into the appliance.
    c = gloss("ee6751")
    alloy = "Hccd9d9"
    for s in sides:
        for q in sides:
            box((s * 0.608, q * 0.366, 0.065), (0.183, 0.159, 0.125), rubber, 0.031)
    press(
        O,
        [
            (0.104, 1.691, 1.208, 0.191),
            (0.146, 1.732, 1.256, 0.202),
            (0.224, 1.718, 1.238, 0.183),
        ],
        iron,
        n=6,
    )
    press(
        O,
        [
            (0.191, 1.613, 1.147, 0.157),
            (0.221, 1.704, 1.233, 0.218),
            (0.318, 1.712, 1.245, 0.22),
            (0.889, 1.68, 1.2, 0.229),
            (1.035, 1.589, 1.107, 0.238),
            (1.131, 1.423, 0.949, 0.191),
            (1.131, 1.299, 0.881, 0.153),
            (0.996, 1.413, 1.004, 0.153),
            (0.211, 1.442, 1.05, 0.125),
        ],
        c,
        n=6,
        closed=True,
    )
    gasket((0, 0, 0.252), 1.708, 1.231, 0.208, 0.019, alloy, Z, n=6)
    holes = [
        [(x, y + dy) for x, y in rim(1.055, 0.199, 0.066, 4)] for dy in [-0.204, 0.204]
    ]
    with at((0, 0, 1.136)):
        cutout(list(rim(1.427, 0.941, 0.177, 6)), holes, 0.034, alloy)
    for s in sides:
        y = s * 0.204
        gasket((0, y, 1.158), 1.126, 0.271, 0.059, 0.015, iron, Z, n=5, k=7)
        for t in sides:
            box((0, y + t * 0.127, 0.763), (1.097, 0.023, 0.728), iron, 0.012)

    def slice0(y, z, col):
        right = [
            (0, -0.391),
            (0.371, -0.391),
            (0.409, -0.353),
            (0.414, 0.146),
            (0.448, 0.183),
            (0.473, 0.245),
            (0.461, 0.34),
            (0.41, 0.394),
            (0.314, 0.416),
            (0.241, 0.411),
            (0.159, 0.448),
            (0.067, 0.465),
            (0, 0.463),
        ]
        outline = right + [(-x, h) for x, h in right[-2:0:-1]]
        with at((0, y, z)):
            poly(outline, 0, 0.129, col, F)
            for t in sides:
                poly(
                    [(x * 0.919, h * 0.912) for x, h in outline],
                    t * 0.064,
                    0.009,
                    "efb969",
                    F,
                )
                tube(
                    [(x, t * 0.054, h) for x, h in outline], 0.013, col, loop=True, n=6
                )
                for k in range(26):
                    xx = rng().uniform(-0.347, 0.347)
                    zz = rng().uniform(-0.201, 0.31)
                    disk(
                        (xx, t * 0.068, zz),
                        rng().uniform(0.005, 0.018),
                        0.004,
                        tone(honey, 0.979 + 0.149 * sin(k)),
                        n=7,
                        b=0,
                    )
            box((0, 0, -0.404), (0.947, 0.227, 0.027), gun, 0.009)

    for s, key in [(-1, "Toast_A"), (1, "Toast_B")]:
        h = 1.12 + 0.071 * s
        with part(key, (0, s * 0.204, h)):
            slice0(s * 0.204, h, wood if s < 0 else "915037")
        motion(key, "y", [-0.396, 0.19], "slide")
    box((0.873, 0, 0.674), (0.105, 0.196, 0.737), iron, 0.032)
    box((0.926, 0, 0.669), (0.023, 0.084, 0.651), ink, 0.009)
    with part("Lever", (0.941, 0, 0.782)):
        box((1.045, 0, 0.782), (0.212, 0.062, 0.045), steel, 0.013)
        box((1.154, 0, 0.782), (0.151, 0.314, 0.095), rubber, 0.032)
        box((1.154, 0, 0.811), (0.118, 0.301, 0.063), alloy, 0.022)
    motion("Lever", "y", [-0.396, 0.19], "slide")
    # A browning dial, button and pull-out crumb handle recall a 1950s kitchen.
    disk((0, -0.603, 0.621), 0.204, 0.082, alloy, n=28)
    disk((0, -0.654, 0.624), 0.162, 0.063, ivory, n=22)
    for i in range(7):
        with at((0, -0.611, 0.622), rot=(0, (i - 3) * 0.628, 0)):
            box((0, -0.012, 0.232), (0.021, 0.027, 0.054), ink, 0.005)
    with part("Browning", (0, -0.689, 0.622)):
        disk((0, -0.711, 0.622), 0.132, 0.047, midnight, n=24)
        box((0, -0.749, 0.622), (0.053, 0.044, 0.241), alloy, 0.013, (0, -0.618, 0))
    motion("Browning", "z", [-142, 71])
    for s in sides:
        disk((s * 0.471, -0.607, 0.508), 0.053, 0.04, brass, n=16)
    box((0, -0.639, 0.171), (0.792, 0.074, 0.066), alloy, 0.016)
    tube(
        [
            (-0.69, 0.52, 0.424),
            (-0.776, 0.759, 0.19),
            (-0.66, 0.949, 0.036),
            (0.029, 0.982, 0.036),
            (0.48, 0.767, 0.036),
            (0.705, 0.861, 0.036),
            (0.729, 1.062, 0.036),
        ],
        0.026,
        rubber,
        n=9,
    )
    box((0.729, 1.089, 0.056), (0.159, 0.166, 0.107), rubber, 0.026)
    for s in sides:
        cyl((0.729 + s * 0.044, 1.228, 0.053), 0.016, 0.118, brass, Y, n=8)
    note(
        clearance=["Toast_A", "Toast_B", "Browning", "Lever"],
        drive_ratios={"Lever": {"Toast_A": 1.0, "Toast_B": 1.0}},
    )
    edit(
        "Pressed a hollow enamel shell and pierced two chrome slots through its top. Toasted each slice to a different shade, tied the carriages to a shared lever and added a browning knob and trailing plug"
    )


def ball(p, col, spin):
    # Roll the socket patch itself onto the sphere. Finger holes keep a real
    # rim, wall and shadowed bottom in every view, including in the .blend.
    c = gloss(col)
    r = 0.2019
    with at(p, rot=(1.014 + 0.041 * sin(spin), 0.298 * cos(spin), 0.511 * sin(spin))):
        a0 = -1.467
        a1 = 0.981
        n = 22
        o = source.model.active
        k = len(o.v)
        points = [
            (r * cos(t), r * sin(t))
            for t in [a0 + (a1 - a0) * i / 14 for i in range(15)]
        ]

        def tint(a, r, z, i):
            return mix(
                c, white, max(0, sin(a * 3 + z * 23 + 0.567 * sin(a * 4))) ** 6 * 0.26
            )

        turned(O, points, c, n, shade=tint, cap=False)
        # Cap the south pole with a small spherical fan.
        mesh(
            [(0, 0, -r)]
            + [
                (points[0][0] * x, points[0][0] * y, points[0][1]) for x, y in circle(n)
            ],
            [(0, (j + 1) % n + 1, j + 1) for j in range(n)],
            c,
        )
        w = points[-1][0]
        holes = [
            oval(x, y, a, n=10)
            for x, y, a in [
                (-0.046, 0.031, 0.021),
                (0.046, 0.031, 0.021),
                (0.003, -0.058, 0.026),
            ]
        ]
        first = len(o.v)
        perforated(oval(0, 0, w, n=n), holes, c)
        origin = source.model.world(O)
        inv = source.model.linear.inverted()
        for i in range(first, len(o.v)):
            q = inv @ (o.v[i] - origin)
            q.z = sqrt(r * r - q.x**2 - q.y**2)
            o.v[i] = source.model.world(q)
        for i in range(k, len(o.v)):
            o.n[i] = (o.v[i] - origin).normalized()
        for contour in holes:
            high = [(x, y, sqrt(r * r - x * x - y * y)) for x, y in contour]
            low = [(x, y, 0.126) for x, y in contour]
            skin([high, low], tone(c, 0.283), cap=False)
            mesh(low, [tuple(range(len(low)))], ink)
            tube([V(p) * 0.991 for p in high], 0.0018, tone(c, 1.062), n=4, loop=True)


def bowling():
    blue = board("2a637c")
    for s in sides:
        box((s * 0.517, 0, 0.026), (0.086, 1.318, 0.052), walnut, 0.012)
    planks((0, 0, 0.075), (1.33, 1.33, 0.05), beech, 8, False, 0.006)
    for s in sides:
        for i in range(2):
            z = 0.186 + i * 0.162
            box((0, s * 0.648, z), (1.337, 0.049, 0.148), blue, 0.012)
            box((s * 0.65, 0, z), (0.044, 1.236, 0.148), blue, 0.012)
        for t in sides:
            box((s * 0.652, t * 0.658, 0.254), (0.092, 0.082, 0.368), brass, 0.011)
            for z in [0.172, 0.364]:
                bolt((s * 0.65, t * 0.697, z), 0.017, Y, gun)
    flat_panel((0, -0.67, 0.266), 0.482, 0.259, 0.028, 0.032, ivory)
    # Three pins and a red ball on the end panel.
    for i in [-1, 0, 1]:
        h = 0.185 + 0.032 * (1 - abs(i))
        with at((i * 0.084, -0.69, h)):
            poly(
                [
                    (-0.029, 0),
                    (0.029, 0),
                    (0.035, 0.061),
                    (0.014, 0.108),
                    (0.026, 0.144),
                    (0.019, 0.162),
                    (-0.021, 0.162),
                    (-0.024, 0.143),
                    (-0.013, 0.092),
                    (-0.034, 0.049),
                ],
                0,
                0.013,
                midnight,
                F,
            )
            box((0, -0.007, 0.102), (0.033, 0.011, 0.017), cherry)
    disk((0.072, -0.705, 0.212), 0.055, 0.032, cherry, n=16)
    colors = ["2760a1", "ab3536", "0e8387", "7c3c8a", "e18f23"]
    for j in range(3):
        for a, x in enumerate(row(3 - j, 0.406)):
            for b, y in enumerate(row(3 - j, 0.406)):
                p = (x, y, 0.303 + j * 0.2845)
                key = "Ball_%d_%d_%d" % (j, int(100 * (x + 0.5)), int(100 * (y + 0.5)))
                with part(key, p):
                    ball(p, colors[(a * 3 + b + j * 2) % 5], a + 8 * b + j * 4)
    edit(
        "Packed a fourteen-ball pyramid in a slatted bowling club case. Cut three recessed sockets into the curved surface of every marbled ball and retained all fourteen individual release pivots"
    )


def high_top():
    # Widths, sole rocker and top line along a left last.
    stations = [
        (-1.253, 0.026, 0.085, 0.369, -0.084),
        (-1.213, 0.243, 0.062, 0.427, -0.085),
        (-1.134, 0.387, 0.028, 0.517, -0.081),
        (-0.98, 0.497, 0, 0.565, -0.059),
        (-0.79, 0.549, 0, 0.574, -0.038),
        (-0.609, 0.567, 0, 0.569, -0.016),
        (-0.408, 0.564, 0, 0.592, 0.001),
        (-0.237, 0.54, 0, 0.719, 0.014),
        (-0.109, 0.527, 0, 0.838, 0.019),
        (0.002, 0.51, 0, 0.963, 0.024),
        (0.084, 0.498, 0, 1.103, 0.027),
        (0.159, 0.492, 0, 1.253, 0.027),
        (0.23, 0.481, 0, 1.349, 0.035),
        (0.341, 0.469, 0, 1.316, 0.039),
        (0.543, 0.454, 0, 1.261, 0.032),
        (0.77, 0.461, 0, 1.212, 0.031),
        (0.93, 0.436, 0.008, 1.194, 0.029),
        (1.057, 0.32, 0.021, 1.227, 0.018),
        (1.14, 0.145, 0.043, 1.247, 0),
        (1.153, 0.021, 0.05, 1.249, 0),
    ]
    red0 = cloth("c63b2a")
    rust = cloth("963435")
    canvas = cloth("ffedca")
    rubber0 = "Rffefca"

    def pattern(i, u):
        y, w, h, z, x = stations[i]
        f = abs(u)
        return V(
            (x + w * 0.945 * u, y, 0.207 + h + (z - h - 0.207) * (1 - f**3.48) ** 0.356)
        )

    # Segmented outsole, a black foxing stripe and individual herringbone lugs.
    def perimeter(z, k):
        pts = []
        for s in sides[::-1]:
            for y, w, h, _, x in (stations if s > 0 else stations[::-1]):
                pts.append((x + s * k * w, y, h + z))
        return pts

    skin(
        [
            perimeter(z, k)
            for z, k in [
                (0.04, 0.947),
                (0.068, 1.006),
                (0.123, 1.012),
                (0.191, 1.007),
                (0.218, 0.996),
                (0.234, 0.942),
            ]
        ],
        rubber0,
    )
    tube(perimeter(0.138, 1.01), 0.016, midnight, n=6, loop=True)
    for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 16, 17]:
        y, w, h, z, x = stations[i]
        for s in sides:
            with at((x + s * w * 0.404, y, h + 0.038), rot=(0, 0, s * 0.16)):
                box(
                    O,
                    (w * 0.793, min(0.081, 0.059 + 0.042 * abs(y)), 0.076),
                    rubber,
                    0.013,
                )
    # Curved toe box and one continuous canvas vamp.
    us = [
        -1,
        -0.986,
        -0.908,
        -0.744,
        -0.521,
        -0.233,
        0,
        0.233,
        0.521,
        0.744,
        0.908,
        0.986,
        1,
    ]

    def panel(a, b, columns, c):
        rows = [[pattern(i, u) for u in columns] for i in range(a, b + 1)]
        surface(rows, c, back=tone(c, 0.8), thickness=0.012)

    panel(0, 5, us, rubber0)
    panel(5, 12, us, red0)
    panel(12, 17, us[:4], red0)
    panel(12, 17, us[-4:], red0)
    panel(17, 19, us, red0)
    for i, col in [(0, rubber0), (19, red0)]:
        # Seal the two end sections above the foxing.
        pts = [pattern(i, u) for u in us]
        poly([(x, z) for x, y, z in pts], -pts[0].y, 0.009, col, F)
    for i in [5, 6]:
        tube([pattern(i, u) for u in us], 0.019, rubber0 if i == 5 else canvas, n=7)
    # Stitch the curved top line to a padded collar, then drop the lining to the insole.
    edge = [pattern(12, u) for u in us[3:-3]]
    edge += [pattern(i, 0.744) for i in range(13, 17)]
    edge += [pattern(17, u) for u in us[3:-3][::-1]]
    edge += [pattern(i, -0.744) for i in range(16, 12, -1)]
    angles = [atan2((v.y - 0.624) / 0.446, (v.x - 0.033) / 0.343) for v in edge]

    def ankle(r, v, z):
        return [
            (0.033 + r * cos(a), 0.624 + v * sin(a), z - 0.054 * sin(a)) for a in angles
        ]

    skin(
        [
            edge,
            ankle(0.386, 0.468, 1.301),
            ankle(0.406, 0.488, 1.328),
            ankle(0.384, 0.448, 1.394),
            ankle(0.326, 0.399, 1.407),
            ankle(0.284, 0.357, 1.364),
        ],
        red0,
        cap=False,
    )
    skin(
        [
            ankle(0.284, 0.357, 1.364),
            ankle(0.279, 0.361, 1.255),
            ankle(0.306, 0.392, 0.96),
            ankle(0.314, 0.393, 0.369),
        ],
        ink,
        cap=False,
    )
    mesh(ankle(0.314, 0.393, 0.369), [tuple(range(len(edge)))], rust)
    tube(ankle(0.391, 0.465, 1.371), 0.013, canvas, n=6, loop=True)
    strip(
        [
            (0, 1.114, 1.076),
            (0, 1.164, 1.407),
            (0, 1.126, 1.476),
            (0, 1.071, 1.404),
            (0, 1.019, 1.267),
        ],
        0.094,
        0.022,
        midnight,
    )
    rows = [
        [pattern(i, u) + V((0, -0.023, 0.019)) for u in [-0.51, -0.37, 0, 0.37, 0.51]]
        for i in range(5, 13)
    ]
    surface(rows, rust, back=red0, thickness=0.023)
    rings = {}
    for s in sides:

        def pt(j):
            return pattern(j, 0.61 * s)

        for direction in [1, -1]:
            line = []
            for j in range(5, 13):
                line.append(
                    pattern(j, (0.612 + 0.112 * direction) * s) + V((0, -0.019, 0.022))
                )
            tube(line, 0.014, canvas, n=7)
        for j in range(6, 12):
            a, b = pt(j - 1), pt(j + 1)
            normal = (b - a).cross(pattern(j, -0.413) - pattern(j, 0.413)).normalized()
            if normal.z < 0:
                normal = -normal
            p = pt(j) + 0.027 * normal
            rings[s, j] = p
            disk(p, 0.053, 0.024, brass, normal, n=12)
            ring(p + 0.011 * normal, 0.042, 0.011, chrome, normal, n=14, k=6)
        for j in range(7, 19):
            p = pattern(j, s * 0.958)
            if j < 18:
                stick(p, pattern(j + 1, s * 0.958), 0.009, canvas, n=5)
        # Star patch, applied to the side of the boot.
        with at((0.035 + s * 0.427, 0.659, 0.816), SIDE):
            disk(O, 0.207, 0.053, canvas, Z, n=24)
            ring((0, 0, s * 0.029), 0.172, 0.011, midnight, n=20, k=6)
            star((0, 0, 0.036 * s), 0.141, midnight, 0.021, axis=Z)
            for j in range(3):
                stick(
                    (-0.111, -0.241 - 0.063 * j, 0),
                    (-0.529 + 0.093 * j, -0.264 - 0.052 * j, 0.022 * s),
                    0.024,
                    canvas,
                    n=7,
                )
    for j in range(6, 11):
        for s in sides:
            a = rings[s, j]
            b = rings[-s, j + 1]
            h = (pattern(j, 0) + pattern(j + 1, 0)) * 0.5
            m = h + V((0, -0.051 - s * 0.023, 0.064 + s * 0.018))
            tube(
                [
                    a,
                    a.lerp(m, 0.41) + V((0, -0.016, 0.021)),
                    m,
                    b.lerp(m, 0.41) + V((0, -0.016, 0.021)),
                    b,
                ],
                0.021,
                canvas,
                n=8,
            )
    for s in sides:
        p = rings[s, 11]
        tube(
            [
                p,
                (0.028, 0.082, 1.343),
                (0.169 * s, 0.022, 1.419),
                (0.334 * s, -0.069, 1.393),
                (0.269 * s, -0.117, 1.331),
                (0.039, 0.082, 1.327),
                (0.207 * s, 0.063, 1.218),
                (0.343 * s, 0.056, 1.153),
            ],
            0.026,
            canvas,
            n=8,
        )
    ell((0.034, 0.075, 1.341), (0.063, 0.05, 0.051), canvas, n=12)
    edit(
        "Drew a left high-top around a curved last. Rolled the toe into a striped rubber sole with chevron lugs, then threaded five pairs of crossed laces through brass eyelets below a padded collar, bow and pull loop"
    )


def buckaroo():
    # Inflated landing mat in 16 separately sewn red and ochre panels.
    turned(
        O,
        [
            (1.038, 0),
            (1.17, 0.028),
            (1.22, 0.092),
            (1.224, 0.241),
            (1.159, 0.313),
            (0.995, 0.343),
            (0.712, 0.246),
            (0.348, 0.239),
        ],
        scarlet,
        64,
        warp=lambda a, r, z, i: (
            r * cos(a),
            r * sin(a),
            z - 0.017 * cos(16 * a) * min(1, z * 6),
        ),
        shade=lambda a, r, z, i: mix(
            scarlet, "ffcc69", 0.84 * max(0, sin(a * 8)) ** 0.2
        ),
    )
    for r, z in [(1.212, 0.236), (0.734, 0.243)]:
        ring((0, 0, z), r, 0.022, cloth("f7d896"), n=44, k=6)
    turned(
        O,
        [
            (0.317, 0.227),
            (0.361, 0.266),
            (0.319, 0.363),
            (0.214, 0.488),
            (0.197, 0.506),
        ],
        gun,
        n=24,
    )
    for j in range(5):
        cyl((0, 0, 0.339 + j * 0.026), 0.349 - j * 0.025, 0.022, iron, n=20)
    for a in range(8):
        with at(rot=(0, 0, a * P / 4)):
            bolt((0.357, 0, 0.249), 0.034, Z, brass)
    with part("Turntable", (0, 0, 0.511)):
        # The drive points up between two cheek plates.
        cyl((0, 0, 0.571), 0.215, 0.125, midnight, n=24)
        ring((0, 0, 0.566), 0.211, 0.022, bronze)
        for s in sides:
            box((s * 0.181, 0.016, 0.729), (0.071, 0.175, 0.236), gun, 0.018)
            cyl((s * 0.187, 0, 0.836), 0.101, 0.076, gun, X)
            bolt((s * 0.229, 0, 0.836), 0.062, X, brass)
        with part("Bull", (0, 0, 0.838)):
            saddle = "F563039"
            hide = "Fb2562a"
            cyl((0, 0, 0.851), 0.118, 0.283, iron, X)
            cyl((0, 0, 0.934), 0.113, 0.263, iron)
            with at((0, 0, 0.119)):
                ell((0, 0.025, 1.289), (0.461, 0.772, 0.391), hide, n=26, m=17, q=0.87)
                for s in sides:
                    ell(
                        (s * 0.345, -0.218, 1.297),
                        (0.172, 0.368, 0.326),
                        cloth("8d421f"),
                        n=15,
                    )
                    for y in [-0.199, 0.317]:
                        with at((s * 0.451, y, 1.222), rot=(0, 0.511 * s, 0)):
                            ell(O, (0.106, 0.137, 0.193), saddle, n=14, q=0.813)
                            ring(
                                (0, 0, -0.137), 0.099, 0.021, cloth("d58f41"), n=13, k=5
                            )
                with at((0, -0.694, 1.463), rot=(0.071, 0.117, 0.028)):
                    ell(O, (0.481, 0.422, 0.459), cloth("823b26"), n=24, m=16, q=0.864)
                    ell(
                        (0, -0.35, -0.126),
                        (0.361, 0.205, 0.228),
                        cloth("e2966a"),
                        n=22,
                        m=14,
                        q=0.861,
                    )
                    ring((0, -0.554, -0.224), 0.092, 0.017, gilt, F, n=19)
                    for s in sides:
                        ell(
                            (s * 0.144, -0.533, -0.116),
                            (0.052, 0.028, 0.037),
                            choc,
                            n=11,
                        )
                        ell(
                            (s * 0.203, -0.365, 0.069),
                            (0.091, 0.052, 0.116),
                            ivory,
                            n=14,
                        )
                        ell(
                            (s * 0.194, -0.409, 0.074), (0.062, 0.034, 0.083), eye, n=14
                        )
                        ell((s * 0.18, -0.442, 0.103), 0.018, white, n=10)
                        taper_curve(
                            [
                                (s * 0.109, -0.414, 0.131),
                                (s * 0.231, -0.388, 0.185),
                                (s * 0.344, -0.298, 0.217),
                            ],
                            [0.038, 0.054, 0.018],
                            choc,
                            n=9,
                        )
                        ell(
                            (s * 0.48, 0.042, 0.011),
                            (0.181, 0.084, 0.086),
                            saddle,
                            rot=(0, 0.328 * s, 0),
                            n=12,
                        )
                        taper_curve(
                            [
                                (s * 0.343, 0, 0.194),
                                (s * 0.563, 0, 0.137),
                                (s * 0.744, -0.068, 0.211),
                                (s * 0.848, -0.149, 0.438),
                                (s * 0.851, -0.247, 0.547),
                            ],
                            [0.139, 0.117, 0.091, 0.044, 0.004],
                            ivory,
                            n=15,
                            steps=6,
                        )
                        ring((s * 0.473, 0, 0.156), 0.162, 0.021, brass, X, n=16, k=5)
                    for j in [-1, 0, 1]:
                        taper_curve(
                            [
                                (j * 0.123, -0.101, 0.376),
                                (j * 0.113, -0.22, 0.371),
                                (j * 0.088 - 0.038, -0.31, 0.291),
                            ],
                            [0.093, 0.084, 0.016],
                            choc,
                            n=10,
                        )
                # Sewn saddle and safety handhold.
                with at((0, 0.174, 1.621)):
                    for s in sides:
                        strip(
                            [
                                (s * 0.047, 0, 0),
                                (s * 0.298, 0, -0.06),
                                (s * 0.474, 0, -0.214),
                                (s * 0.496, 0, -0.366),
                            ],
                            0.42,
                            0.053,
                            cloth("dd9e48"),
                            Y,
                        )
                        star((s * 0.521, 0, -0.282), 0.105, ivory, 0.033, 5, axis=X)
                        strap0 = [
                            (s * 0.323, 0, -0.007),
                            (s * 0.524, 0, -0.114),
                            (s * 0.563, 0, -0.412),
                        ]
                        strip(strap0, 0.063, 0.026, saddle, Y)
                        ring((s * 0.563, 0, -0.466), 0.081, 0.014, gun, X, n=13, k=6)
                    press(
                        O,
                        [
                            (-0.071, 0.764, 0.598, 0.216),
                            (0.063, 0.752, 0.568, 0.202),
                            (0.117, 0.569, 0.474, 0.137),
                        ],
                        saddle,
                        n=6,
                    )
                    ell((0, 0.212, 0.107), (0.341, 0.111, 0.126), saddle, n=15)
                    arc((0, -0.321, 0.088), 0.165, 0.032, brass, axis=F, n=15)
                    box((0, -0.283, 0.049), (0.392, 0.131, 0.139), saddle, 0.036)
                    socket("Seat", (0, -0.034, 0.119))
                taper_curve(
                    [
                        (0, 0.686, 1.368),
                        (0.161, 0.811, 1.302),
                        (0.239, 0.874, 1.079),
                        (0.127, 0.949, 1.004),
                    ],
                    [0.032, 0.027, 0.027, 0.021],
                    choc,
                    n=9,
                )
                ell((0.114, 0.957, 1.005), (0.072, 0.045, 0.103), saddle, n=11)
    motion("Turntable", "y")
    motion("Bull", "x", [-19, 19])
    note(clearance=["Turntable"])
    edit(
        "Mounted a saddle, stirrups and curved handhold on a two-axis rodeo ride. Cut tapered horns, stitched muzzle, a brass ring and uneven brows into its head. Added a seat marker and a channelled landing mat"
    )


def bounce():
    # Tension springs run to webbing loops sewn under a padded surround.
    for i in range(4):
        with at(rot=(0, 0, i * P / 2)):
            tube(
                [
                    (0.983, -0.436, 0.506),
                    (0.983, -0.436, 0.096),
                    (0.996, -0.396, 0.048),
                    (0.996, 0.395, 0.048),
                    (0.983, 0.436, 0.096),
                    (0.983, 0.436, 0.506),
                ],
                0.034,
                chrome,
            )
            for s in sides:
                cyl((0.996, s * 0.301, 0.049), 0.049, 0.137, rubber, Y)
                cyl((0.984, s * 0.436, 0.411), 0.051, 0.151, steel)
                cyl((0.984, s * 0.436, 0.506), 0.066, 0.071, gun)
    ring((0, 0, 0.514), 1.061, 0.041, gun, n=52)
    for k in range(28):
        with at(rot=(0, 0, T * k / 28)):
            box((0.846, 0, 0.52), (0.093, 0.078, 0.012), cloth("ebe8d2"), 0.004)
            ring((0.895, 0, 0.517), 0.033, 0.007, chrome, n=10, k=4)
            path = [(0.917, 0, 0.518)]
            for j in range(41):
                a = T * j / 8
                path.append(
                    (0.924 + 0.00245 * j, 0.016 * cos(a), 0.518 + 0.016 * sin(a))
                )
            path.append((1.058, 0, 0.518))
            tube(path, 0.005, steel, n=4)
    turned(
        O,
        [
            (1.004, 0.493),
            (1.036, 0.454),
            (1.16, 0.454),
            (1.211, 0.482),
            (1.216, 0.549),
            (1.163, 0.61),
            (1.068, 0.616),
            (1.014, 0.58),
        ],
        cloth("367dae"),
        n=64,
        closed=True,
        shade=lambda a, r, z, j: mix(
            cloth("276a9b"), "74dae2", 0.173 + 0.338 * sin(8 * a) ** 2
        ),
    )
    for j in range(16):
        with at(rot=(0, 0, j * T / 16)):
            strip(
                [
                    (0.996, 0, 0.533),
                    (1.031, 0, 0.596),
                    (1.12, 0, 0.617),
                    (1.174, 0, 0.608),
                    (1.219, 0, 0.546),
                    (1.215, 0, 0.497),
                ],
                0.044,
                0.014,
                midnight if j % 4 else gold,
                Y,
            )
    with part("Mat", (0, 0, 0.508)):
        rings = [0.043, 0.161, 0.264, 0.328, 0.436, 0.554, 0.641, 0.712, 0.784, 0.851]
        turned(
            O,
            [(r, 0.518 - 0.03 * (1 - (r / 0.85) ** 2)) for r in rings],
            cloth("263556"),
            n=40,
            cap=False,
        )
        # Clockwise meridian order faces the underside. Add the upper skin.
        turned(
            O,
            [(r, 0.525 - 0.03 * (1 - (r / 0.85) ** 2)) for r in rings[::-1]],
            cloth("213251"),
            n=40,
            cap=False,
        )
        cyl((0, 0, 0.493), 0.059, 0.006, cloth("213251"), n=20)
        ring((0, 0, 0.521), 0.838, 0.014, cloth("f3ac33"), n=42, k=6)
        ring((0, 0, 0.502), 0.421, 0.012, cloth("d4e8da"), n=32, k=5)
        star((0, 0, 0.502), 0.344, cloth("f5bb35"), 0.016, 5, 0.458, Z)
        star((0, 0, 0.51), 0.178, cloth("bc522f"), 0.007, 5, 0.458, Z)
        socket("Center", (0, 0, 0.515))
    note(deflection=dict(node="Mat", radius=0.85, stroke=0.277))
    edit(
        "Sewed a double-skinned mat onto 28 individual coil springs and webbing eyes. Formed a proper tubular underframe with rubber sleeves, a quilted safety rim and a star over the deflection center"
    )


def tower_chair(c, tag):
    # Stackable cafe chairs. The outside rests catch the next set of feet.
    dark = tone(c, 0.79)
    press(
        O,
        [
            (0.386, 0.591, 0.503, 0.091),
            (0.403, 0.651, 0.542, 0.092),
            (0.435, 0.675, 0.546, 0.098),
            (0.461, 0.646, 0.534, 0.102),
            (0.464, 0.499, 0.414, 0.091),
        ],
        c,
        n=4,
    )
    for s in sides:
        for t in sides:
            bottom = (s * 0.414, t * 0.322, 0.019)
            stick(bottom, (s * 0.289, t * 0.211, 0.418), 0.018, chrome, n=10)
            ell(
                (s * 0.415, t * 0.323, 0.022),
                (0.027, 0.027, 0.022),
                rubber,
                n=9,
                m=5,
                q=0.76,
            )
            tube(
                [
                    (s * 0.345, t * 0.263, 0.245),
                    (s * 0.36, t * 0.304, 0.235),
                    (s * 0.412, t * 0.324, 0.241),
                ],
                0.014,
                gun,
                n=6,
            )
            disk((s * 0.414, t * 0.322, 0.255), 0.038, 0.024, dark, Z, n=10)
        stick((s * 0.289, -0.216, 0.399), (s * 0.289, 0.214, 0.399), 0.022, gun, n=9)
        tube(
            [
                (s * 0.268, 0.226, 0.402),
                (s * 0.268, 0.243, 0.494),
                (s * 0.262, 0.365, 0.824),
                (s * 0.261, 0.423, 0.945),
            ],
            0.021,
            steel,
        )
        for h in [0.825, 0.899]:
            bolt((s * 0.261, 0.362 + 0.423 * (h - 0.825), h), 0.016, F, brass)
    with at((0, 0.425, 0.862), rot=(-0.379, 0, 0)):
        # Pressed hand hold, softened edges and a steel return brace.
        flat_panel((0, 0, -0.046), 0.598, 0.107, 0.061, 0.03, c)
        flat_panel((0, 0.001, 0.075), 0.612, 0.064, 0.061, 0.026, c)
        for s in sides:
            flat_panel((s * 0.221, 0, 0.023), 0.174, 0.071, 0.059, 0.022, c)
        flat_panel((0, -0.034, -0.046), 0.084, 0.059, 0.014, 0.013, ivory)
        digits((0, -0.043, -0.046), str(tag), 0.042, ink)


def tower_stack():
    colors = [
        "1b697a",
        "dd5735",
        "dfa337",
        "7fbcba",
        "fff3cf",
        "227e87",
        "de5c38",
        "f9a332",
        "22727e",
    ]
    members = []
    for j, c in enumerate(colors):
        key = "Chair_%02d" % (j + 1)
        p = (0.002 * sin(j), -0.004 * j, 0.268 * j)
        with part(key, p), at(p, rot=(0, 0, 0.009 * sin(1.72 * j))):
            tower_chair(c, j + 1)
        members.append(key)
    note(unstack=members[::-1])
    edit(
        "Bent nine tubular stack chairs to a shared taper. Splayed the rear rails around the next seat and caught the feet on steel rests. Separated the chairs at their floor pivots, numbered the backrests and recorded a top-down release order"
    )


def paper_cannon():
    # Supporting split carriage, low rear foot and a pair of independent wheels.
    for s in sides:
        box(
            (s * 0.442, 0.327, 0.288),
            (0.108, 1.224, 0.119),
            midnight,
            0.026,
            (-0.252, 0, 0),
        )
        beam((s * 0.459, -0.211, 0.422), (s * 0.463, 0, 0.861), 0.083, bronze, 0.012)
        beam((s * 0.446, 0.534, 0.201), (s * 0.462, 0, 0.861), 0.078, rosewood, 0.009)
        box((s * 0.446, 0.833, 0.108), (0.113, 0.153, 0.211), midnight, 0.022)
        box((s * 0.446, 0.834, 0.043), (0.165, 0.196, 0.086), gun, 0.013)
        cyl((s * 0.455, 0, 0.871), 0.108, 0.089, brass, X, n=18)
        bolt((s * 0.511, 0, 0.871), 0.053, X, chrome)
        key = "Wheel_" + ("R" if s > 0 else "L")
        p = (s * 0.61, -0.244, 0.418)
        with part(key, p), at(p, SIDE):
            turned(
                O,
                [
                    (0.335, -0.064),
                    (0.407, -0.064),
                    (0.418, -0.043),
                    (0.418, 0.043),
                    (0.4, 0.066),
                    (0.335, 0.066),
                ],
                rubber,
                n=28,
                closed=True,
            )
            turned(
                O,
                [(0.308, -0.073), (0.349, -0.069), (0.36, 0.066), (0.298, 0.077)],
                gloss("f9ae2b"),
                n=28,
                closed=True,
            )
            for i in range(10):
                a = T * i / 10
                stick(O, (0.33 * cos(a), 0.33 * sin(a), 0), 0.032, sunset, 0.021, n=8)
            cyl(O, 0.114, 0.147, bronze, n=18)
            cyl((0, 0, s * 0.081), 0.082, 0.023, midnight, n=17)
            star((0, 0, s * 0.094), 0.069, ivory, 0.024, axis=Z)
        motion(key, "x")
    cyl((0, -0.244, 0.418), 0.063, 1.069, gun, X)
    box((0, 0.833, 0.077), (0.926, 0.141, 0.101), midnight, 0.022)
    # Local +Z points through the open mouth of the cannon.
    with part("Tube", (0, 0, 0.871)), at((0, 0, 0.871), rot=(P / 2 - 0.601, 0, 0)):
        cyl(O, 0.074, 0.817, bronze, X)
        turned(
            O,
            [
                (0.089, -0.743),
                (0.211, -0.69),
                (0.292, -0.546),
                (0.318, -0.233),
                (0.396, 0.675),
                (0.426, 0.764),
                (0.431, 0.839),
                (0.365, 0.84),
                (0.331, 0.814),
                (0.318, 0.411),
            ],
            sunset,
            n=32,
        )
        for z, r in [
            (-0.51, 0.307),
            (-0.459, 0.314),
            (0.168, 0.363),
            (0.719, 0.421),
            (0.826, 0.438),
        ]:
            ring((0, 0, z), r, 0.029, gilt, n=32)
        cyl((0, 0, 0.579), 0.332, 0.033, ink, n=24)
        for i in range(10):
            with at(rot=(0, 0, i * T / 10)):
                with at((0, -0.371, 0.417), rot=(0.082, 0, 0)):
                    star(O, 0.103, white, 0.031, axis=F)
            with at(rot=(0, 0, i * T / 10)):
                phase = i * 0.47
                path = [
                    (
                        0.193 + 0.085 * cos(t * 7 + phase),
                        0.048 * sin(t * 7),
                        0.58 + t * (0.21 + 0.076 * sin(5 * i)),
                    )
                    for t in [k / 10 for k in range(11)]
                ]
                strip(path, 0.047, 0.018, [gold, lime, sky, rose][i % 4], Y)
        tube(
            [
                (0, 0, -0.713),
                (0, 0, -0.811),
                (0.048, 0.088, -0.89),
                (0.141, 0.149, -0.933),
            ],
            0.015,
            choc,
        )
        ell((0.141, 0.149, -0.933), 0.039, "Efc851a")
        socket("Confetti", (0, 0, 0.853))
    motion("Tube", "x", [-16, 13])
    note(clearance=["Tube", "Wheel_R", "Wheel_L"])
    edit(
        "Opened a flared party cannon over a load of curled paper ribbons. Added trunnions for the elevation pivot, star hubs on free spoked wheels, a fuse and a marker just outside the muzzle"
    )
