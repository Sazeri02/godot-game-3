"""Buttercup Valley character studio. Metres. Angles are in radians.
Use the common shoulder, elbow, wrist, knee and ankle pivots on every performer.
"""

from wildlife import *
from kits.workshop import spanner, hammer
from kits.street import bouquet, cross_symbol, heart, letter

porcelain = "ffdbbf"
suntan = "e99a69"
apricot = "f8b185"
umberkin = "a95f40"
sepia = "784033"
mahogany = "643c34"
poppy = "e25945"
freckle = "a45744"
denim = "426183"
dungaree = "394967"
ocean = "1c6774"
sprucegreen = "365550"
heather = "9064a4"
charcoal = "343244"
saffron = "e3a532"
cider = "c56530"
russet = "a44330"
pecan = "694235"
coffee = "392837"
snowhair = "e8dace"
flaxen = "f8ba59"
sage = "76a480"


def cloth(p, profile, depth, c, n=20):
    with at(p, scale=(1, depth, 1)):
        lathe(O, profile, c, n=n)


def belt(p, w, h, depth, c):
    with at(p, scale=(1, depth, 1)):
        cyl(O, w, h, c, b=h * 0.21, n=20)


def tilted_lock(p, r, c, angle=0):
    ell(p, r, c, (0.133, angle, 0.034), n=14, q=0.815)


def hairstyle(style, c, covered=False):
    """Local head, 0.5 m across. Different fringes, buns and profiles."""
    if style == "bald":
        for t in sides:
            ell(
                (t * 0.211, 0.061, 0.042), (0.039, 0.129, 0.093), c, (0.277, 0, 0), n=14
            )
        return
    r = 0.211 if covered else 0.252
    ell((0, 0.038, 0.064), (0.257, 0.218, r), c, (0.147, 0, 0), n=20, q=0.81)
    for t in sides:
        ell(
            (0.214 * t, 0.03, 0.052),
            (0.044, 0.146, 0.106),
            c,
            (0.228, 0.11 * t, 0),
            n=12,
        )
    if style in ("bob", "twists", "long", "braid"):
        plush(
            (0, 0.117, -0.078),
            (0.278, 0.147, 0.256 if style != "long" else 0.318),
            c,
            (-0.191, 0, 0),
            n=18,
            q=0.723,
        )
        for t in sides:
            if style == "twists":
                for j in range(5):
                    ell(
                        (
                            t * (0.257 + 0.014 * sin(j * 2)),
                            0.008 + 0.09 * cos(j),
                            0.044 - 0.077 * j,
                        ),
                        (0.047, 0.066, 0.081),
                        tone(c, 0.99 + 0.111 * (j % 2)),
                        n=12,
                    )
            else:
                ell(
                    (t * 0.244, 0.015, -0.016),
                    (0.041, 0.146, 0.176),
                    c,
                    (-0.146, -t * 0.103, 0),
                    n=14,
                    q=0.69,
                )
    if style in ("braid", "bun", "side_tail", "puffs"):
        if style == "bun":
            ell((0, 0.184, 0.212), 0.152, c, n=18)
            ring((0, 0.201, 0.117), 0.124, 0.021, red)
        if style == "puffs":
            for t in sides:
                ell((0.247 * t, 0.117, 0.094), 0.151, c, n=16)
                for j in range(6):
                    ell(
                        (
                            t * (0.249 + 0.108 * cos(T * j / 6)),
                            0.134,
                            0.102 + 0.119 * sin(T * j / 6),
                        ),
                        0.073,
                        c,
                        n=10,
                    )
                ell(
                    (0.211 * t, 0.071, 0.149),
                    (0.052, 0.109, 0.105),
                    rose,
                    (0, -0.174 * t, 0),
                )
        if style == "side_tail":
            ring((0.195, 0.177, 0.092), 0.087, 0.019, blue, Y)
            taper_curve(
                [
                    (0.148, 0.132, 0.121),
                    (0.248, 0.212, 0.146),
                    (0.279, 0.286, 0.051),
                    (0.349, 0.315, -0.114),
                    (0.317, 0.263, -0.233),
                ],
                [0.067, 0.082, 0.112, 0.088, 0.009],
                c,
            )
        if style == "braid":
            for j in range(8):
                ell(
                    (
                        -0.234 - 0.057 * sin(0.538 * j) + 0.017 * (-1) ** j,
                        0.097 - j * 0.032,
                        0.082 - 0.066 * j,
                    ),
                    (0.064, 0.09, 0.071),
                    c,
                    (0, (-1) ** j * 0.283, 0.231),
                    n=12,
                )
            ell((-0.221, -0.146, -0.389), (0.047, 0.061, 0.066), c)
            ring((-0.231, -0.134, -0.348), 0.051, 0.016, teal)
    if style in ("curls", "puffs", "crop", "twists"):
        for j in range(7):
            x = (j - 3) * 0.066
            a = 0.513 * abs(x)
            ell(
                (x, -0.139 + 0.072 * abs(j - 3) / 3, 0.191 - a * 0.271),
                (0.072, 0.084, 0.061 + 0.029 * (j % 2)),
                tone(c, 1.041 - 0.038 * (j % 3)),
                n=12,
            )
        if not covered:
            for j, (a, b) in enumerate(circle(9)):
                ell(
                    (0.151 * a, 0.157 * b, 0.212),
                    0.09 + 0.011 * (j % 2),
                    tone(c, 0.982 + 0.067 * sin(j)),
                    n=12,
                )
            ell((0, 0, 0.257), (0.187, 0.17, 0.113), c, n=16)
    elif style == "spikes":
        for j in range(5):
            x = (j - 2) * 0.077
            taper_curve(
                [
                    (x, -0.056, 0.138),
                    (x - 0.033, -0.111, 0.234),
                    (x + 0.039, -0.166, 0.328 - 0.047 * (j % 3)),
                ],
                [0.093, 0.059, 0.009],
                c,
                n=12,
                steps=3,
            )
    elif style == "page":
        for j in range(5):
            tilted_lock(
                ((j - 2) * 0.077, -0.162 + 0.018 * abs(j - 2), 0.147),
                (0.066, 0.079, 0.077),
                c,
                0.17 * (j - 2),
            )
    elif style not in ("short", "buzz"):
        tilted_lock((-0.077, -0.146, 0.179), (0.17, 0.089, 0.092), c, -0.411)
        tilted_lock((0.138, -0.116, 0.171), (0.104, 0.082, 0.081), c, 0.632)
        if not covered and style == "quiff":
            tilted_lock((-0.021, -0.118, 0.253), (0.19, 0.119, 0.108), c, -0.283)


def browline(emotion, t):
    angry = emotion == "stern"
    raised = emotion in ("wow", "grin")
    return (
        0.079 + 0.017 * raised + 0.027 * (emotion == "wink" and t > 0),
        (-0.286 if angry else 0.227 if raised else -0.064) * t,
    )


def dial_face(
    skin,
    hair,
    style="short",
    expression="smile",
    beard="",
    glasses="",
    covered=False,
    nose=0.033,
):
    plush(O, (0.248, 0.218, 0.254), skin, n=24, q=0.837, bottom=0.021)
    for s in sides:
        ell((s * 0.239, -0.006, -0.036), (0.056, 0.047, 0.074), skin, n=14)
        if detail("Cheek color, sculpted ear centers and natural brow line"):
            ell(
                (s * 0.261, -0.043, -0.036),
                (0.027, 0.018, 0.042),
                tone(skin, 0.903),
                n=10,
            )
            ell(
                (s * 0.155, -0.178, -0.062),
                (0.041, 0.013, 0.019),
                mix(skin, poppy, 0.37),
                (0, -0.039 * s, 0.687 * s),
                n=12,
            )
            z, a = browline(expression, s)
            ell(
                (0.11 * s, -0.197, z),
                (0.044, 0.011, 0.011 if beard == "" else 0.015),
                hair,
                (-0.158, a, 0.273 * s),
                n=10,
            )
        if expression in ("joy", "laugh") or (expression == "wink" and s < 0):
            with at((s * 0.106, -0.208, 0.013), (0, 0, s * 0.338)):
                arc(O, 0.028, 0.008, eye, 0.126, P - 0.126, F, n=8)
        else:
            peeper((s * 0.105, -0.202, 0.01), 0.025 if expression != "wow" else 0.033)
    plush(
        (0, -0.216, -0.034),
        (nose * 1.07, nose * 0.913, nose * 0.85),
        mix(skin, coral, 0.151),
        q=0.879,
        n=12,
    )
    if expression == "wow":
        ell((0, -0.204, -0.111), (0.035, 0.014, 0.041), choc)
    elif expression in ("laugh", "grin"):
        ell((0, -0.207, -0.105), (0.067, 0.013, 0.039), wine, q=0.771)
        ell((0, -0.217, -0.089), (0.056, 0.011, 0.014), white)
    elif expression == "stern":
        ell((0, -0.207, -0.103), (0.053, 0.011, 0.008), choc, (0, -0.183, 0))
    else:
        with at(
            (0.009 if expression == "wink" else 0, -0.203, -0.086),
            (0, -0.136 if expression == "wink" else 0, 0),
        ):
            smile(O, 0.058, choc)
    hairstyle(style, hair, covered)
    if beard in ("full", "round", "braided"):
        ell((0, -0.059, -0.177), (0.224, 0.161, 0.137), hair, n=18, q=0.751)
        for s in sides:
            ell(
                (s * 0.166, -0.114, -0.132),
                (0.067, 0.077, 0.126),
                hair,
                (0.142, -s * 0.467, 0.173 * s),
                n=14,
            )
        if beard == "full":
            plush((0, -0.142, -0.226), (0.177, 0.092, 0.104), hair, n=16)
        if beard == "braided":
            for t in sides:
                for j in range(4):
                    ell(
                        (t * 0.097 + (-1) ** j * 0.017, -0.176, -0.212 - 0.051 * j),
                        (0.047, 0.061, 0.064),
                        hair,
                        (-0.209, -t * 0.136, 0),
                    )
                ring((t * 0.099, -0.184, -0.332), 0.052, 0.012, brass)
    if beard in ("full", "round", "braided", "stache", "handlebar"):
        for t in sides:
            ell(
                (t * 0.051, -0.227, -0.083),
                (0.074, 0.041, 0.031),
                hair,
                (0.091, t * 0.219, t * 0.178),
                n=14,
            )
            if beard == "handlebar":
                taper_curve(
                    [
                        (0.071 * t, -0.217, -0.094),
                        (0.136 * t, -0.214, -0.103),
                        (0.161 * t, -0.21, -0.066),
                        (0.139 * t, -0.21, -0.036),
                    ],
                    [0.033, 0.021, 0.013, 0.004],
                    hair,
                    10,
                    3,
                )
    if beard == "chin":
        ell((0, -0.149, -0.191), (0.087, 0.06, 0.059), hair, n=14)
    if glasses:
        spectacle(glasses)
    socket("Hat", (0, 0.006, 0.164))
    socket("Face", (0, -0.246, 0.016))


def spectacle(kind):
    c = brass if kind == "round" else nut if kind == "square" else ink
    for t in sides:
        if kind == "sun":
            ell(
                (0.104 * t, -0.237, 0.002),
                (0.099, 0.031, 0.071),
                pane,
                (0, 0, 0.147 * t),
                n=16,
                q=0.714,
            )
            box((t * 0.089, -0.239, 0.061), (0.224, 0.039, 0.023), coal)
        elif kind in ("square", "visor"):
            with at((0.104 * t, -0.239, 0.011), (0, 0, t * 0.154)):
                box(O, (0.176, 0.014, 0.126), "Tceeffd", 0.006)
                for s in sides:
                    box((0, 0, 0.064 * s), (0.17, 0.017, 0.015), c)
                    box((s * 0.081, 0, 0), (0.012, 0.017, 0.127), c)
        else:
            ring((0.101 * t, -0.244, 0.011), 0.076, 0.011, c, Y, n=20)
            disk((0.101 * t, -0.244, 0.011), 0.075, 0.012, "Tceeffd")
        if detail("Nose bridge and over-ear spectacle arms"):
            stick((0.176 * t, -0.241, 0.037), (0.255 * t, 0.027, 0.011), 0.009, c)
    stick((-0.032, -0.244, 0.029), (0.032, -0.244, 0.029), 0.009, c)


def cap_brim(c, travel=0.211):
    ell((0, -travel, 0.012), (0.267, 0.179, 0.026), c, (-0.096, 0, 0), n=20, q=0.772)


def hat_shell(c):
    cloth(
        O,
        [
            (0.269, -0.016),
            (0.277, 0.037),
            (0.239, 0.117),
            (0.159, 0.168),
            (0.03, 0.207),
        ],
        0.919,
        c,
    )


def hat(kind, c, accent=ivory):
    """All hats orient forward. The lower band is centered at the Hat socket."""
    if kind in ("cap", "peak", "trucker"):
        peak = kind == "peak"
        cap_brim(ink if peak else c)
        if peak:
            cloth(
                O,
                [
                    (0.261, 0.021),
                    (0.311, 0.106),
                    (0.341, 0.157),
                    (0.336, 0.176),
                    (0.221, 0.211),
                    (0.041, 0.22),
                ],
                0.909,
                white,
            )
            belt(O, 0.276, 0.091, 0.921, navy)
        else:
            hat_shell(c)
        if detail("Star badge, cap button, stitched band and visor edge"):
            belt((0, 0, 0.017), 0.271, 0.041, 0.927, accent)
            if not peak:
                ell((0, 0, 0.206), (0.034, 0.032, 0.02), accent)
            if kind == "trucker":
                box(
                    (0, -0.229, 0.098),
                    (0.229, 0.059, 0.132),
                    ivory,
                    0.021,
                    (-0.364, 0, 0),
                )
                for t in sides:
                    box(
                        (0.067 * t, -0.251, 0.099),
                        (0.037, 0.021, 0.109),
                        coral,
                        0.007,
                        (-0.299, 0.366, 0),
                    )
            else:
                disk(
                    (0, -0.276 if peak else -0.237, 0.094),
                    0.076,
                    0.046,
                    navy if peak else white,
                )
                star(
                    (0, -0.304 if peak else -0.265, 0.097),
                    0.061,
                    gilt if peak else accent if c == white else c,
                    0.018,
                )
    if kind in ("beanie", "earflap"):
        hat_shell(c)
        belt((0, 0, 0.039), 0.281, 0.097, 0.923, c)
        if kind == "earflap":
            for t in sides:
                ell(
                    (t * 0.251, -0.014, -0.072),
                    (0.046, 0.124, 0.141),
                    c,
                    (0.066, t * 0.033, 0.221 * t),
                    n=16,
                )
                tube(
                    [
                        (0.266 * t, 0, -0.139),
                        (0.292 * t, -0.028, -0.224),
                        (0.283 * t, -0.067, -0.294),
                    ],
                    0.014,
                    accent,
                )
                ell((0.282 * t, -0.067, -0.284), 0.032, accent)
        else:
            ell((0, 0, 0.235), 0.081, accent, n=16)
        if detail("Rib knit cuff and contrasting wool band"):
            for j, (a, b) in enumerate(circle(28)):
                ell(
                    (0.271 * a, 0.251 * b, 0.039),
                    (0.018, 0.021, 0.048),
                    tone(c, 1.118 if j % 2 else 0.991),
                    n=8,
                )
            belt((0, 0, 0.124), 0.246, 0.029, 0.914, accent)
    if kind in ("hardhat", "fire", "miner"):
        hat_shell(c)
        belt((0, -0.054, 0.003), 0.321, 0.048, 1.047, c)
        ell((0, 0.003, 0.112), (0.052, 0.221, 0.113), c, n=16, q=0.556)
        if detail("Reinforcing ridges, company decal and reflective band"):
            for t in sides:
                ell(
                    (t * 0.112, 0, 0.09),
                    (0.023, 0.177, 0.093),
                    c,
                    (0, t * 0.134, 0),
                    n=14,
                    q=0.674,
                )
            belt((0, 0, 0.051), 0.275, 0.033, 0.92, accent)
            if kind == "miner":
                disk((0, -0.238, 0.122), 0.103, 0.138, gun)
                disk((0, -0.308, 0.125), 0.083, 0.026, lamp)
            elif kind == "fire":
                poly(
                    [
                        (-0.104, 0.166),
                        (-0.08, 0.055),
                        (0, 0.017),
                        (0.083, 0.053),
                        (0.109, 0.167),
                        (0, 0.215),
                    ],
                    0.258,
                    0.034,
                    gold,
                    F,
                )
                star((0, -0.283, 0.125), 0.064, cherry, 0.021)
            else:
                cross_symbol((0, -0.256, 0.091), 0.054, blue)
    if kind in ("straw", "cowboy", "slouch", "silk", "wizard"):
        fed = kind in ("cowboy", "slouch")
        if fed:
            n = 36 if refined() else 12
            vs = []
            fs = []
            for j, sz in enumerate(
                [(0.242, -0.017), (0.482, -0.023), (0.482, 0.015), (0.241, 0.016)]
            ):
                r, z = sz
                for a, b in circle(n):
                    vs.append(
                        (r * a, r * 0.887 * b, z + 0.107 * a**4 * (r - 0.244) * 4.131)
                    )
                if j:
                    fs += band_faces((j - 1) * n, j * n, n)
            mesh(vs, fs, c)
            cloth(
                O,
                [
                    (0.252, 0),
                    (0.24, 0.084),
                    (0.233, 0.185),
                    (0.208, 0.224),
                    (0.157, 0.22),
                    (0.122, 0.162),
                ],
                0.91,
                c,
            )
        else:
            belt(O, 0.351 if kind == "silk" else 0.457, 0.043, 0.937, c)
            if kind == "wizard":
                taper_curve(
                    [
                        (0, 0, 0.025),
                        (-0.047, 0.037, 0.193),
                        (-0.102, 0.051, 0.417),
                        (-0.034, 0.084, 0.523),
                        (0.162, 0.097, 0.509),
                    ],
                    [0.257, 0.196, 0.111, 0.069, 0.009],
                    c,
                )
            elif kind == "silk":
                cloth(
                    O,
                    [(0.251, 0), (0.231, 0.195), (0.262, 0.344), (0.258, 0.361)],
                    0.918,
                    c,
                )
            else:
                cloth(
                    O,
                    [(0.26, 0.013), (0.254, 0.136), (0.204, 0.19), (0.096, 0.211)],
                    0.927,
                    honey,
                )
        if detail("Woven hatband, ribbon knot and trim"):
            belt(
                (0, 0, 0.071),
                0.275 if kind == "wizard" else 0.263,
                0.078,
                1 if kind == "wizard" else 0.939,
                accent,
            )
            if kind == "straw":
                for j in range(5):
                    ring((0, 0, 0.024), 0.264 + 0.036 * j, 0.009, honey, n=24, k=6)
                flower((0.203, -0.183, 0.092), 0.087, white, rot=(1.259, 0.119, 0.733))
            if kind == "cowboy":
                star((0, -0.256, 0.091), 0.083, brass, 0.021)
                for i in row(3, 0.049):
                    ell((0.232, -0.048 + i, 0.134), 0.013, ink, n=8)
            if kind == "wizard":
                star((-0.042, -0.162, 0.226), 0.096, gold, 0.02)
            if kind == "slouch":
                for s in sides:
                    bolt((0.102 * s, -0.223, 0.069), 0.026, F, brass)
                leafbud((0.213, -0.117, 0.096), 0.284, mint, (0.817, -0.119, 0))
            if kind == "silk":
                box(
                    (0.104, -0.214, 0.139),
                    (0.097, 0.027, 0.108),
                    white,
                    0.012,
                    (0.211, -0.169, 0.324),
                )
    if kind == "toque":
        belt((0, 0, 0.092), 0.269, 0.187, 0.904, white)
        for a, b in circle(7):
            ell(
                (0.207 * a, 0.188 * b, 0.239),
                (0.128, 0.119, 0.124),
                white,
                n=14,
                q=0.821,
            )
        ell((0, 0, 0.321), (0.237, 0.198, 0.118), white, n=16)
        if detail("Starched pleats and checkered sweatband"):
            for j, (a, b) in enumerate(circle(24)):
                cyl((0.264 * a, 0.241 * b, 0.112), 0.011, 0.128, wool, n=6)
            belt((0, 0, 0.03), 0.276, 0.031, 0.926, accent)
    if kind == "beret":
        belt(O, 0.251, 0.068, 0.928, ink)
        ell(
            (0.054, 0.008, 0.081),
            (0.34, 0.283, 0.13),
            c,
            (0.067, 0.249, 0),
            n=22,
            q=0.782,
        )
        if detail("Felt stem, enamel flower and piping"):
            cyl((0.009, 0.023, 0.214), 0.024, 0.077, c, (0.266, 0, 1))
            flower((0.174, -0.258, 0.051), 0.069, gold, rot=(1.337, 0, 0.422))
    if kind in ("pilot", "biker"):
        hat_shell(c)
        for t in sides:
            ell((0.243 * t, 0.009, -0.032), (0.058, 0.175, 0.154), c, n=16)
            cyl((0.285 * t, 0, -0.063), 0.084, 0.041, accent, X)
        if detail("Padded sides, brass rims and riding goggles"):
            belt((0, 0, 0.041), 0.28, 0.077, 0.925, nut)
            if kind == "biker":
                box((0, -0.216, 0.04), (0.481, 0.141, 0.221), pane, 0.063, k=2)
                box(
                    (-0.119, -0.291, 0.075),
                    (0.171, 0.013, 0.038),
                    sky,
                    0.006,
                    (0, -0.279, 0),
                )
            else:
                for t in sides:
                    with at((0.106 * t, -0.232, 0.048), (-0.207, 0, 0.196 * t)):
                        ring(O, 0.092, 0.021, brass, Y, n=18)
                        disk(O, 0.083, 0.046, pane)
                        ell(
                            (-0.026, -0.022, 0.019),
                            (0.037, 0.011, 0.018),
                            sky,
                            (0, -0.514, 0),
                            n=10,
                        )
    if kind == "crown":
        belt(O, 0.262, 0.129, 0.917, gold)
        for j, (a, b) in enumerate(circle(8)):
            with at((a * 0.244, b * 0.231, 0.042), (0, 0, j * T / 8 + P / 2)):
                poly([(-0.104, 0), (0.109, 0), (0, 0.191)], 0, 0.027, gold, F)
                ell((0, 0, 0.186), 0.032, gilt)
                if detail("Cut gems, raised settings and ermine rim"):
                    ell(
                        (0, -0.022, 0.047),
                        (0.041, 0.021, 0.053),
                        rose if j % 2 else teal,
                        n=10,
                    )
        if detail("Fur edging"):
            belt((0, 0, -0.04), 0.278, 0.051, 0.926, ivory)
    if kind == "rain":
        cloth(
            O,
            [
                (0.339, -0.079),
                (0.261, 0.081),
                (0.239, 0.144),
                (0.191, 0.184),
                (0.044, 0.188),
            ],
            0.999,
            c,
        )
        if detail("Sou’wester rain flap, sealed seam and snaps"):
            belt((0, 0, 0.054), 0.283, 0.037, 1.006, accent)
            for t in sides:
                bolt((0.256 * t, -0.133, 0.031), 0.019, F, brass)
            ell((0, 0.259, -0.127), (0.236, 0.076, 0.164), c, (-0.243, 0, 0), n=16)
    if kind == "veil":
        for a, b in circle(11):
            flower(
                (0.219 * a, 0.189 * b, 0.078),
                0.072,
                white if b > -0.5 else blush,
                rot=(0.736, 0, 0),
            )
        ell(
            (0, 0.225, -0.127),
            (0.309, 0.086, 0.387),
            wool,
            (-0.269, 0, 0),
            n=16,
            q=0.694,
        )
        if detail("Veil hem folds, tiny leaves and wreath stem"):
            with at((0, 0, 0.068), scale=(1, 0.894, 1)):
                ring(O, 0.248, 0.014, green)
            for x in row(5, 0.116):
                ell(
                    (x, 0.314, -0.334),
                    (0.087, 0.044, 0.277),
                    white,
                    (0.268, 0.167 * x, 0),
                    n=12,
                )


def boots(trouser, boot, waist, skin, pose, style="lace", shorts=False, accent=white):
    active = pose == "stride"
    for t in sides:
        side = "_L" if t < 0 else "_R"
        x = t * waist * 0.511
        y = 0.124 * t if active else 0.021 * t
        kneep = (x * 1.074, y * 0.5 - 0.044, 0.389)
        ankle = (1.16 * x, y, 0.136)
        pivot = (x, 0, 0.681)
        with part("Thigh" + side, pivot):
            seam = V(pivot).lerp(V(kneep), 0.539) if shorts else kneep
            limb(
                pivot,
                seam,
                0.103 if waist > 0.236 else 0.097,
                0.087,
                trouser,
                (t * 0.022, -0.006, 0),
                12,
            )
            if shorts:
                limb(seam, kneep, 0.079, 0.083, skin, n=12)
            if shorts:
                belt((x, -0.019, 0.508), 0.103, 0.062, 1, trouser)
            with part("Shin" + side, kneep):
                limb(
                    kneep,
                    ankle,
                    0.078,
                    0.069,
                    skin if shorts else trouser,
                    (t * 0.007, 0.032, 0),
                    12,
                )
                if shorts:
                    stick(ankle, V(ankle).lerp(V(kneep), 0.572), 0.079, white, 0.084)
                    stick(
                        V(ankle).lerp(V(kneep), 0.501),
                        V(ankle).lerp(V(kneep), 0.548),
                        0.087,
                        accent,
                    )
                elif style == "high":
                    stick(ankle, V(ankle).lerp(V(kneep), 0.709), 0.087, boot, 0.099)
                    stick(
                        V(ankle).lerp(V(kneep), 0.669),
                        V(ankle).lerp(V(kneep), 0.811),
                        0.101,
                        accent,
                        0.103,
                    )
                elif detail("Turned trouser cuffs and shaped heels"):
                    stick(
                        V(ankle).lerp(V(kneep), 0.18),
                        V(ankle).lerp(V(kneep), 0.351),
                        0.082,
                        tone(trouser, 1.126),
                        0.086,
                    )
                with part("Foot" + side, ankle):
                    with at(ankle, (0, 0, t * 0.147)):
                        c = cream if style == "trainer" else ink
                        ell(
                            (0, -0.049, -0.068),
                            (0.108, 0.161, 0.078),
                            boot,
                            n=16,
                            q=0.695,
                        )
                        ell((0, -0.049, -0.11), (0.111, 0.163, 0.029), c, q=0.489, n=16)
                        if detail("Toe welt, instep seam and treads"):
                            ell(
                                (0, -0.136, -0.056),
                                (0.103, 0.083, 0.049),
                                tone(boot, 1.131),
                                n=12,
                                q=0.729,
                            )
                            if style in ("trainer", "lace"):
                                for j in range(3):
                                    stick(
                                        (
                                            -0.051,
                                            -0.108 + 0.023 * j,
                                            -0.005 + 0.006 * j,
                                        ),
                                        (0.053, -0.104 + 0.023 * j, -0.005 + 0.006 * j),
                                        0.007,
                                        white if style == "trainer" else honey,
                                        n=6,
                                    )
                            if style == "skate":
                                for s in sides:
                                    cyl(
                                        (0, 0.051 * s - 0.042, -0.148),
                                        0.039,
                                        0.223,
                                        orange,
                                        X,
                                    )
                            if style == "formal":
                                box(
                                    (0, -0.089, -0.004),
                                    (0.099, 0.041, 0.015),
                                    brass,
                                    0.006,
                                )
                        socket("Sole" + side, (0, -0.031, -0.136))


def patch(p, w, h, base, mark=None):
    with at(p):
        box(O, (w, 0.015, h), base, 0.006)
        if detail("Top flap, copper snap or emblem"):
            if mark == "star":
                star((0, -0.012, 0), 0.421 * min(w, h), gold, 0.013)
            elif mark == "medic":
                cross_symbol((0, -0.011, 0), 0.423 * min(w, h), red)
            else:
                box(
                    (0, -0.009, 0.27 * h),
                    (w * 1.04, 0.017, h * 0.41),
                    tone(base, 1.137),
                )
                disk((0, -0.016, 0.119 * h), 0.011, 0.019, brass, n=8)


def bodice(w, c, accent, style, pants, skin):
    """Tailor closed sections from belt to shoulders with curved garment seams."""
    d = 0.745
    long = style in (
        "coat",
        "tunic",
        "apron",
        "frock",
        "puffer",
        "dress",
        "gown",
        "lab",
        "slicker",
        "formal",
    )
    y = w * d
    bottom = 0.542 if long else 0.676
    skirt = style in ("gown", "dress", "frock")
    if skirt:
        lim = 0.189 if style == "gown" else 0.477
        base_w = 0.448 if style == "gown" else 0.32
        base_c = accent if style == "frock" else c
        cloth(
            O,
            [
                (base_w - 0.021, lim),
                (base_w, lim + 0.044),
                (0.88 * base_w, 0.603),
                (0.208, 0.787),
            ],
            0.892,
            base_c,
        )
        if detail("Swing skirt hem and contrast waist sash"):
            belt((0, 0, lim + 0.062), base_w, 0.038, 0.894, accent)
            belt((0, 0, 0.787), 0.216, 0.064, 0.922, accent)
    cyl((0, 0, 1.254), 0.108, 0.216, skin, n=16)
    hem = max(1.125 * w, w + 0.036) if long else w * 1.043
    cloth(
        O,
        [
            (hem - 0.009 if long else w * 0.89, bottom),
            (hem, bottom + 0.029),
            (hem if long else w * 1.029, 0.739),
            (w * 1.022, 0.818),
            (w * 0.978, 1.081),
            (w * 1.024, 1.136),
            (w * 0.879, 1.206),
            (0.117, 1.258),
        ],
        d,
        c,
        n=24,
    )
    if style in ("coveralls", "dungarees"):
        bib = pants
        belt((0, 0, 0.757), w * 1.066, 0.169, 0.771, bib)
        box((0, -y - 0.007, 0.929), (1.312 * w, 0.047, 0.242), bib, 0.021)
        for t in sides:
            tube(
                [
                    (0.121 * t, -y - 0.025, 1.016),
                    (0.143 * t, -0.139, 1.174),
                    (0.11 * t, 0, 1.233),
                    (0.129 * t, 0.121, 1.162),
                    (0.102 * t, y, 0.796),
                ],
                0.033,
                bib,
                n=8,
            )
            if detail("Overall toggles, bib pockets and knee patches"):
                bolt((t * 0.117, -y - 0.062, 1.032), 0.023, F, brass)
        patch((0, -y - 0.032, 0.932), 0.139, 0.089, tone(bib, 1.113))
    elif style == "apron":
        for t in sides:
            beam(
                (t * 0.127, -y - 0.018, 1.084),
                (0.095 * t, -0.064, 1.249),
                (0.054, 0.044),
                accent,
            )
        box((0, -y - 0.013, 0.824), (w * 1.691, 0.052, 0.573), accent, 0.024, k=2)
        if detail("Bound apron hem, ties and utensil pocket"):
            belt((0, 0, 0.802), 1.036 * w, 0.059, 0.796, accent)
            patch((0.038, -y - 0.057, 0.774), 0.188, 0.132, tone(accent, 0.861))
            for t in sides:
                ell(
                    (t * 0.071, y + 0.017, 0.799),
                    (0.081, 0.041, 0.056),
                    accent,
                    (0, -0.344 * t, 0),
                )
    elif style in ("puffer", "parka"):
        for j in range(5):
            belt(
                (0, 0, 0.74 + 0.092 * j),
                1.051 * w,
                0.111,
                0.769,
                tone(c, 1 - 0.023 * (j % 2)),
            )
        ell((0, 0.125, 1.17), (0.261, 0.153, 0.161), accent, q=0.771, n=18)
        belt((0, 0, 1.217), 0.203, 0.104, 0.919, accent)
        if detail("Parka zip and pocket zippers"):
            box((0, -y - 0.026, 0.958), (0.024, 0.031, 0.502), accent)
            box((0, -y - 0.036, 1.122), (0.037, 0.018, 0.058), brass)
            for t in sides:
                box(
                    (t * 0.134, -0.156, 0.794),
                    (0.034, 0.051, 0.121),
                    tone(c, 0.814),
                    0.016,
                    (0, t * 0.432, t * 0.411),
                )
    elif style in ("formal", "tux", "lab", "vest"):
        # Soft lapels on top of a triangular shirt insert.
        poly([(-0.131, 1.211), (0, 0.863), (0.131, 1.211)], y + 0.008, 0.042, white, F)
        for t in sides:
            poly(
                [
                    (t * 0.106, 1.224),
                    (t * 0.192, 1.123),
                    (t * 0.137, 1.118),
                    (t * 0.166, 1.06),
                    (0, 0.886),
                ],
                y + 0.031,
                0.036,
                accent,
                F,
            )
        if detail("Tailored jacket fronts, brass buttons and waist pockets"):
            for t in sides:
                box(
                    (0.153 * t, -y + 0.02, 0.771),
                    (0.129, 0.039, 0.028),
                    accent,
                    0.009,
                    (0, 0.046 * t, 0.55 * t),
                )
            for z in (0.766, 0.838, 0.91):
                disk((0.018, -y - 0.029, z), 0.016, 0.014, brass, n=10)
    elif style in ("coat", "uniform", "slicker", "tunic"):
        belt((0, 0, 1.225), 0.157, 0.077, 0.919, accent)
        belt((0, 0, 0.802), w * 1.107, 0.066, d + 0.01, accent)
        if detail("Double row of buttons, lapel label and brass buckle"):
            for z in row(4, 0.082):
                for t in sides:
                    disk((0.056 * t, -y * 0.998, 0.991 + z), 0.016, 0.026, brass, n=10)
            for t in sides:
                box(
                    (t * 0.163, 0, 1.207),
                    (0.163, 0.09, 0.041),
                    accent,
                    0.017,
                    (0, 0.161 * t, 0),
                )
            box((0, -y - 0.026, 0.802), (0.096, 0.022, 0.084), brass)
    elif style in ("tee", "jersey", "marine"):
        belt((0, 0, 1.24), 0.143, 0.041, 0.914, accent)
        if style == "marine":
            for j in range(5):
                belt(
                    (0, 0, 0.761 + 0.081 * j),
                    w * (1.051 - j * 0.011),
                    0.046,
                    0.758,
                    accent,
                )
        if detail("Ribbed hem and sewn chest badge"):
            belt((0, 0, 0.709), 1.044 * w, 0.06, 0.763, accent)
            if style != "marine":
                patch((w * 0.402, -y * 0.934, 1.047), 0.115, 0.104, accent, "star")
    else:
        belt((0, 0, 0.732), w * 1.081, 0.092, d + 0.021, accent)
        if detail("Seam, placket, brass snaps and shoulder piping"):
            box((0, -y, 0.959), (0.017, 0.024, 0.437), tone(c, 0.818))
            for z in row(4, 0.086):
                bolt((0, -y - 0.013, 0.994 + z), 0.012, F, brass)
            for t in sides:
                poly(
                    [(t * 0.017, 1.221), (t * 0.111, 1.246), (t * 0.136, 1.115)],
                    y - 0.017,
                    0.054,
                    accent,
                    F,
                )


def neckpiece(kind, w, c):
    if kind == "bow":
        for t in sides:
            ell(
                (0.059 * t, -0.196, 1.181),
                (0.057, 0.029, 0.043),
                c,
                (0, -t * 0.132, t * 0.134),
                q=0.674,
            )
        ell((0, -0.209, 1.183), 0.033, tone(c, 0.893))
    if kind in ("scarf", "kerchief"):
        belt((0, -0.008, 1.242), 0.217, 0.118, 0.921, c)
        if kind == "kerchief":
            poly([(-0.164, 1.23), (0.15, 1.24), (0.032, 1.049)], 0.194, 0.033, c, F)
            ell((0.091, -0.187, 1.213), 0.053, c)
        else:
            box(
                (0.13, -0.194, 1.074),
                (0.113, 0.067, 0.374),
                c,
                0.029,
                (-0.027, -0.207, 0.167),
            )
            if detail("Knotted scarf tassels and weave stripes"):
                for x in row(5, 0.02):
                    cyl((0.172 + x, -0.193, 0.882), 0.008, 0.062, c)
                for z in (0.92, 0.973):
                    box(
                        (0.16 - (z - 0.92) * 0.215, -0.229, z),
                        (0.113, 0.019, 0.023),
                        ivory,
                        0.007,
                        (-0.027, -0.207, 0.167),
                    )
    if kind == "tie":
        poly(
            [
                (-0.02, 1.191),
                (-0.051, 0.969),
                (0, 0.918),
                (0.053, 0.969),
                (0.02, 1.191),
            ],
            w * 0.745 + 0.044,
            0.034,
            c,
            F,
        )
        box((0, -0.204, 1.186), (0.074, 0.058, 0.061), c, 0.013)
    if kind == "medal":
        for t in sides:
            beam(
                (t * 0.113, -0.086, 1.239), (0, -w * 0.77, 1.006), (0.026, 0.021), blue
            )
        disk((0, -w * 0.81, 0.993), 0.071, 0.023, brass)
        star((0, -w * 0.81 - 0.02, 0.991), 0.054, gold, 0.018)


HANDHELD = "clipboard radio posy signal_paddle race_flag lens megaphone hand_lamp map_roll whisk kettle baton".split()


def carried(kind, c, accent):
    """Handheld origin is the center of the grip. A tool's working end faces up."""
    if kind == "clipboard":
        with at((0, -0.062, 0.131), (-0.111, 0, -0.073)):
            box(O, (0.279, 0.037, 0.391), wood)
            box((0, -0.023, 0), (0.241, 0.018, 0.329), ivory)
            if detail("Spring clamp, tally rows and checked boxes"):
                box((0, -0.031, 0.154), (0.166, 0.032, 0.069), steel)
                for j, z in enumerate(row(5, 0.049)):
                    box(
                        (0.021, -0.033, z),
                        (0.126 + 0.013 * (j % 3), 0.009, 0.009),
                        slate,
                    )
                    box(
                        (-0.091, -0.037, z),
                        (0.029, 0.007, 0.029),
                        green if j < 3 else gray,
                    )
    if kind == "radio":
        box((0, 0, 0.054), (0.127, 0.087, 0.269), gun, 0.027, k=2)
        cyl((0.039, 0, 0.269), 0.013, 0.216, rubber, r2=0.009)
        if detail("Push-to-talk button, tuning wheel and speaker vents"):
            box((-0.063, 0, 0.106), (0.019, 0.051, 0.078), orange)
            cyl((-0.029, 0, 0.187), 0.023, 0.054, ink)
            box((0, -0.047, 0.126), (0.102, 0.017, 0.062), mint)
            for y in row(5, 0.013):
                box((0, -0.044, 0.04 + y), (0.077, 0.018, 0.008), ink)
    if kind == "posy":
        cyl(O, 0.027, 0.312, green)
        cyl((0, 0, 0.147), 0.076, 0.174, ivory, r2=0.179)
        if detail("Tied paper wrap and two layers of blooms"):
            ring((0, 0, 0.113), 0.118, 0.016, c)
            bouquet((0, 0, 0.247), 0.187)
            for a, b in circle(5):
                flower((0.107 * a, 0.127 * b, 0.288), 0.087, c if a < 0.41 else accent)
    if kind == "signal_paddle":
        cyl((0, 0, 0.099), 0.025, 0.528, gun)
        disk((0, 0, 0.421), 0.213, 0.071, white, n=8)
        disk((0, -0.031, 0.421), 0.187, 0.034, c, n=8)
        if detail("Two-sided stop and go signal, handle and rim fasteners"):
            for j, x in enumerate(row(4, 0.071)):
                letter((x, -0.051, 0.421), 0.071, "STOP"[j])
            disk((0, 0.036, 0.422), 0.182, 0.021, green, n=8)
            box((0, -0.006, 0.112), (0.067, 0.068, 0.113), gold)
    if kind == "race_flag":
        cyl((0, 0, 0.276), 0.016, 0.911, bark)
        for j in range(6):
            with at(
                (0.06 + j * 0.083, 0.063 * sin(j * 0.893), 0.523),
                (0, 0, 0.568 * cos(j * 0.893)),
            ):
                for k in range(4):
                    box(
                        (0, 0, (k - 1.5) * 0.084),
                        (0.101, 0.022, 0.085),
                        white if (j + k) % 2 else c,
                        0.005,
                    )
        if detail("Brass cap and leather wrist strap"):
            ell((0, 0, 0.73), 0.031, brass)
            ring((0, 0, -0.169), 0.073, 0.014, nut, Y)
            cyl(O, 0.026, 0.239, nut)
    if kind == "lens":
        box((-0.111, -0.057, 0.036), (0.372, 0.157, 0.229), ink, 0.031)
        disk((-0.141, -0.157, 0.042), 0.103, 0.138, gun)
        disk((-0.139, -0.239, 0.043), 0.092, 0.073, pane)
        if detail("Barrel focus ring, glass reflection, flash and shutter"):
            ring((-0.14, -0.269, 0.044), 0.089, 0.014, steel, Y)
            ell((-0.171, -0.277, 0.089), (0.028, 0.008, 0.019), sky)
            box((-0.139, -0.039, 0.174), (0.133, 0.109, 0.061), steel)
            box((-0.143, -0.106, 0.174), (0.114, 0.032, 0.039), white)
            cyl((-0.032, -0.046, 0.149), 0.029, 0.041, coral)
    if kind == "megaphone":
        box((0, 0, 0.029), (0.067, 0.081, 0.232), c, 0.024)
        cyl((0, -0.093, 0.194), 0.071, 0.473, white, F, n=18, r2=0.189)
        disk((0, -0.323, 0.194), 0.162, 0.032, c)
        if detail("Rolled rim, trigger and voice coil"):
            ring((0, -0.337, 0.194), 0.187, 0.023, c, Y)
            disk((0, -0.368, 0.194), 0.052, 0.123, ivory)
            box((0, -0.044, 0.069), (0.029, 0.038, 0.079), ink)
    if kind == "hand_lamp":
        cyl(O, 0.041, 0.293, gun)
        cyl((0, 0, 0.166), 0.046, 0.106, c, r2=0.093)
        cyl((0, 0, 0.251), 0.091, 0.107, lamp)
        if detail("Guard bars, thumb switch and rubber end cap"):
            cyl((0, 0, 0.32), 0.099, 0.061, c, r2=0.071)
            for x, y in circle(5):
                cyl((x * 0.093, y * 0.093, 0.272), 0.009, 0.157, steel, n=6)
            disk((0, -0.038, 0.086), 0.024, 0.019, red)
            cyl((0, 0, -0.129), 0.052, 0.069, tire)
    if kind == "map_roll":
        cyl((0, 0, 0.044), 0.049, 0.571, ivory, n=14)
        cyl((0, 0, 0.107), 0.053, 0.056, c, n=14)
        if detail("Folded map key, seal and spiral end papers"):
            for j in range(2):
                ring((0, 0, 0.331), 0.024 + j * 0.016, 0.004, honey, n=12, k=5)
            disk((0, -0.054, 0.121), 0.034, 0.027, red)
            star((0, -0.072, 0.122), 0.027, gold, 0.009)
            box((0.078, 0, 0.197), (0.092, 0.017, 0.192), cream)
    if kind == "whisk":
        cyl(O, 0.027, 0.247, wood)
        cyl((0, 0, 0.089), 0.034, 0.077, gun)
        for j in range(5):
            with at((0, 0, 0.114), (0, 0, j * P / 5)):
                for t in sides:
                    curl(
                        [
                            (0, 0, 0),
                            (0.011 * t, 0, 0.073),
                            (0.129 * t, 0, 0.251),
                            (0, 0, 0.266),
                        ],
                        0.007,
                        chrome,
                    )
        if detail("Riveted end cap, collar seal and hanging eye"):
            ring((0, 0, -0.142), 0.027, 0.008, iron, Y)
            cyl((0, 0, 0.126), 0.037, 0.021, c)
            disk((0, -0.031, 0.079), 0.009, 0.013, brass)
    if kind == "kettle":
        arc((0, 0, -0.124), 0.139, 0.021, iron)
        plush((0, 0, -0.232), (0.183, 0.179, 0.131), c, n=18)
        tube(
            [(0, -0.113, -0.241), (0, -0.241, -0.222), (0, -0.293, -0.142)],
            [0.069, 0.039, 0.057],
            c,
            12,
        )
        if detail("Enamel lid, bakelite knob, base and whistle"):
            cyl((0, 0, -0.114), 0.117, 0.039, ivory)
            ell((0, 0, -0.089), 0.031, bark)
            cyl((0, 0, -0.347), 0.121, 0.041, iron)
            cyl((0, -0.291, -0.134), 0.059, 0.021, gun)
    if kind == "baton":
        cyl(O, 0.026, 0.243, coal)
        cyl((0, 0, 0.274), 0.043, 0.398, orange, r2=0.029)
        if detail("Luminous rods, collar, switch and lanyard"):
            for j in range(3):
                cyl((0, 0, 0.179 + 0.113 * j), 0.042 - 0.003 * j, 0.054, lamp)
            cyl((0, 0, 0.091), 0.051, 0.038, iron)
            ring((0, 0, -0.177), 0.068, 0.011, ink, Y)
    if kind == "spanner":
        spanner(0.053, steel, True)
    if kind == "hammer":
        with at((0, 0, -0.108)):
            hammer(0.477)
    if kind == "treat":
        cyl((0, 0, 0.052), 0.054, 0.271, honey, r2=0.103)
        for j in range(3):
            ell(
                (0.042 * sin(j * 4), 0, 0.216 + 0.083 * j),
                0.111 - j * 0.01,
                [white, rose, peach][j],
            )
    if kind == "parcel":
        box((0, -0.12, 0.103), (0.257, 0.188, 0.244), oak)
        strap((0, -0.12, 0.103), (0.041, 0.188, 0.238), red)
        box((0.061, -0.218, 0.162), (0.071, 0.018, 0.082), ivory)
    if kind == "letter":
        box((0, -0.058, 0.089), (0.291, 0.021, 0.188), ivory, 0.01)
        poly([(-0.143, 0.177), (0.143, 0.177), (0, 0.068)], 0.074, 0.016, cream, F)
        disk((0, -0.092, 0.074), 0.026, 0.016, red)
    if kind == "fish":
        ell((0, 0, -0.218), (0.092, 0.076, 0.212), sky, n=14)
        for t in sides:
            ell((t * 0.054, 0, -0.033), (0.04, 0.029, 0.094), navy, (0, t * 0.481, 0))
            peeper((0.049 * t, -0.054, -0.326), 0.017)
    if kind == "bell":
        cyl(O, 0.024, 0.261, bark)
        cyl((0, 0, -0.164), 0.143, 0.174, brass, r2=0.053)
        ell((0, 0, -0.26), 0.041, iron)
    if kind == "pie":
        cyl((0, 0, 0.034), 0.159, 0.082, wood, r2=0.203)
        ell((0, 0, 0.091), (0.2, 0.203, 0.049), gold)
        for y in row(4, 0.081):
            box((0, y, 0.132), (0.339 - y * y * 4, 0.021, 0.021), cream)


BAGS = (
    "satchel trail_pack air_rig medkit jetpack chute flower_basket guitar_case".split()
)


def pack(kind, c, accent):
    """Back origin clips into a rail behind the shoulder blades."""
    if kind in ("satchel", "trail_pack", "medkit", "chute"):
        h = {"satchel": 0.274, "trail_pack": 0.547, "medkit": 0.376, "chute": 0.596}[
            kind
        ]
        w = 0.492 if kind == "satchel" else 0.421
        z = 0.213 - h * 0.5 if kind != "satchel" else -0.169
        with at((0, 0.112, z)):
            box(O, (w, 0.257, h), c, 0.071, k=2)
            arc((0, 0.008, h * 0.5 - 0.012), 0.068, 0.016, accent)
            if kind == "satchel":
                box((0, 0.098, 0.061), (0.494, 0.099, 0.161), accent, 0.037, k=2)
                if detail("Stamped brass closures and folded leather strap"):
                    for s in sides:
                        box((s * 0.134, 0.153, 0.002), (0.051, 0.023, 0.198), nut)
                        box((s * 0.134, 0.167, -0.033), (0.069, 0.027, 0.066), brass)
                    tube(
                        [
                            (-0.193, 0, 0),
                            (-0.238, 0, 0.206),
                            (-0.136, 0, 0.326),
                            (0.123, 0, 0.36),
                            (0.236, 0, 0.283),
                            (0.201, 0, 0.009),
                        ],
                        0.021,
                        bark,
                    )
            if kind == "trail_pack":
                cyl((0, 0.023, h / 2 + 0.024), 0.112, 0.563, accent, X)
                box(
                    (0, 0.139, -0.066),
                    (0.317, 0.119, 0.227),
                    tone(c, 1.131),
                    0.044,
                    k=2,
                )
                if detail("Bedroll straps, utility pockets and attached bottle"):
                    for s in sides:
                        ring((s * 0.153, 0.022, h / 2 + 0.018), 0.113, 0.019, wood, X)
                        box((s * 0.137, 0.132, 0.119), (0.049, 0.066, 0.257), nut)
                        box((s * 0.138, 0.169, 0.082), (0.061, 0.026, 0.084), brass)
                    bottle((0.242, 0.036, -0.229), 0.074, 0.309, teal, steel, False)
            if kind == "medkit":
                box((0, 0.122, 0.016), (0.26, 0.058, 0.262), white, 0.026)
                cross_symbol((0, 0.166, 0.012), 0.12, red)
                if detail("Reflector bands, zipped sides and red pull tab"):
                    for s in sides:
                        box((0.166 * s, 0.113, 0), (0.031, 0.041, 0.282), gold)
                        box((s * 0.211, 0.003, -0.017), (0.019, 0.071, 0.207), white)
                    box((0, 0.117, -0.167), (0.259, 0.037, 0.025), ink)
            if kind == "chute":
                for t in sides:
                    beam(
                        (-0.167, 0.128, 0.245 * t),
                        (0.174, 0.134, -0.233 * t),
                        0.049,
                        ivory,
                    )
                if detail("Retaining pin, ripcord, webbing and lift flaps"):
                    disk((0, 0.171, 0), 0.051, 0.056, gun)
                    for t in sides:
                        box((0.108 * t, 0, 0.314), (0.076, 0.155, 0.143), accent, 0.032)
                    ring((0.231, 0.024, 0.081), 0.071, 0.016, red, Y)
            if detail("Reinforced back pads and attachment hooks"):
                for s in sides:
                    box((s * 0.117, -0.131, 0), (0.077, 0.046, h * 0.804), charcoal)
        if kind == "satchel":
            for t in sides:
                box((t * 0.111, 0.025, 0.033), (0.041, 0.037, 0.193), nut)
    if kind in ("air_rig", "jetpack"):
        box((0, 0.041, -0.023), (0.381, 0.133, 0.499), ink)
        for s in sides:
            p = (0.161 * s, 0.142, 0.038)
            if kind == "air_rig":
                capsule(
                    (s * 0.147, 0.146, -0.236),
                    (0.147 * s, 0.145, 0.219),
                    0.112,
                    c,
                    n=16,
                )
                if detail("Cylinder bands, brass regulators and hose loop"):
                    for z in (-0.151, 0.091):
                        cyl((0.147 * s, 0.146, z), 0.116, 0.051, gun)
                    cyl((0.147 * s, 0.145, 0.323), 0.054, 0.087, brass)
                    curl(
                        [
                            (0.149 * s, 0.149, 0.36),
                            (0.379 * s, 0.158, 0.4),
                            (0.386 * s, 0.13, -0.194),
                            (0.201 * s, 0.101, -0.192),
                        ],
                        0.019,
                        tire,
                    )
            else:
                lathe(
                    p,
                    [
                        (0.141, -0.417),
                        (0.081, -0.279),
                        (0.121, -0.234),
                        (0.124, 0.192),
                        (0.067, 0.289),
                        (0.023, 0.309),
                    ],
                    steel,
                    n=16,
                )
                if detail("Nozzle ribs, cooling rings and flame warning triangles"):
                    for k in range(3):
                        ring((p[0], p[1], -0.328 + k * 0.036), 0.113, 0.019, iron)
                    cyl(p, 0.127, 0.229, c)
                    star(
                        (p[0], 0.267, 0.046), 0.071, ivory, 0.024, points=3, ratio=0.53
                    )
                box(
                    (0.322 * s, 0.141, -0.109),
                    (0.187, 0.063, 0.239),
                    c,
                    0.024,
                    (0, -0.43 * s, 0),
                )
    if kind == "flower_basket":
        basket((0, 0.169, -0.346), 0.239, 0.422, honey, False)
        if detail("Garden flowers, rambling leaves and braided handle"):
            for j, (a, b) in enumerate(circle(7)):
                p = (0.197 * a, 0.168 + 0.193 * b, 0.262 + 0.079 * sin(j * 2.574))
                stick((0.169 * a, 0.165 + 0.163 * b, -0.054), p, 0.012, green)
                flower(p, 0.11, [rose, lilac, gold, white][j % 4], rot=(-0.91, 0, -a))
                blade(
                    (0.17 * a, 0.164 + 0.167 * b, 0.014),
                    (0.128 * a, 0.152 * b, 0.247),
                    0.073,
                    fern,
                )
            arc((0, 0.062, -0.042), 0.17, 0.019, oak)
    if kind == "guitar_case":
        with at((0, 0.127, 0), (0, 0.176, 0)):
            ell((0, 0, -0.192), (0.241, 0.126, 0.261), soot, n=16, q=0.697)
            ell((0, 0, 0.076), (0.172, 0.116, 0.179), nut, n=16, q=0.699)
            box((0, 0, 0.356), (0.194, 0.202, 0.589), nut, 0.053, k=2)
            if detail("Monogram patch, handle and brass case latches"):
                for z in (-0.258, 0.057, 0.419):
                    box(
                        (0.177 if z < 0.11 else 0.097, 0, z),
                        (0.036, 0.099, 0.072),
                        brass,
                    )
                star((0, 0.132, -0.171), 0.117, gold, 0.027)
                arc((-0.174, 0, 0.004), 0.099, 0.017, wood, P * 0.5, 1.5 * P, F)
    socket("BackPin", O)


def limb_pose(t, pose, w):
    k = w + 0.013

    def a(x, y, z):
        return (t * (k + x), y, z)

    if pose == "wave":
        return a(0.196, -0.028, 1.037), a(0.26, -0.093, 1.341)
    if pose == "waist":
        return a(0.17, 0.014, 0.946), a(0.006, -0.133, 0.833)
    if pose == "hold":
        return a(0.108, -0.053, 0.908), a(0.14, -0.331, 0.982)
    if pose == "high":
        return a(0.158, -0.091, 1.015), a(0.188, -0.293, 1.214)
    if pose == "point":
        return a(0.241, -0.114, 1.082), a(0.438, -0.281, 1.142)
    if pose == "show":
        return a(0.127, -0.047, 0.885), a(0.22, -0.285, 0.911)
    if pose == "cheer":
        return a(0.171, -0.016, 1.286), a(0.223, -0.086, 1.539)
    if pose == "stride":
        return a(0.076, 0.076 * t, 0.891), a(0.103, 0.203 * t - 0.067, 0.691)
    if pose == "touch":
        return a(0.117, -0.083, 0.907), a(-0.074, -0.25, 1.027)
    if pose == "front":
        return a(0.068, -0.174, 0.969), a(-0.029, -0.388, 1.075)
    if pose == "rest":
        return a(0.063, 0.047, 0.873), a(0.101, 0.108, 0.627)
    return a(0.051, -0.011, 0.88), a(0.071, -0.119, 0.638)


def arm(t, w, pose, c, accent, skin, mitten, sleeve, held):
    side = "_L" if t < 0 else "_R"
    shoulder = (t * (w - 0.018), 0, 1.131)
    a, b = limb_pose(t, pose, w)
    elbow = V(a)
    wrist = elbow.lerp(V(b), 0.809)
    direct = wrist - elbow
    with part("Shoulder" + side, shoulder):
        limb(shoulder, elbow, 0.107, 0.073, c, (t * 0.024, 0.011, 0), 12)
        if detail("Tailored sleeve seams and cuff piping"):
            stick(
                V(shoulder).lerp(elbow, 0.529),
                V(shoulder).lerp(elbow, 0.631),
                0.094,
                accent,
                0.092,
                n=12,
            )
        with part("Elbow" + side, a):
            lower = skin if sleeve in ("rolled", "short") else c
            limb(elbow, wrist, 0.071, 0.062, lower, n=12)
            if sleeve == "rolled":
                stick(
                    elbow.lerp(wrist, 0.016),
                    elbow.lerp(wrist, 0.318),
                    0.083,
                    accent,
                    0.08,
                    n=12,
                )
            if sleeve == "short":
                stick(V(shoulder).lerp(elbow, 0.851), elbow, 0.081, accent, 0.079, n=12)
            if sleeve == "long":
                stick(elbow.lerp(wrist, 0.801), wrist, 0.077, accent, 0.073, n=12)
            with part("Hand" + side, wrist):
                m = mitten or skin
                with at(b, aim(direct)):
                    ell(O, (0.073, 0.073, 0.095), m, q=0.786, n=14)
                # Place the thumb on the inside of the palm.
                if detail("Thumb pads, mitten seams or finger divisions"):
                    ell(
                        V(b) + V((-0.047 * t, -0.039, 0.032)),
                        (0.037, 0.041, 0.053),
                        m,
                        (0.282, 0.361 * t, 0),
                        n=10,
                    )
                    if pose == "point":
                        capsule(
                            b,
                            (b[0] + t * 0.106, b[1] - 0.077, b[2] + 0.031),
                            0.026,
                            m,
                            0.021,
                            n=10,
                        )
                socket("Grip" + side, b)
                if held:
                    with part("Tool" + side, b):
                        with at(b):
                            carried(
                                held,
                                (
                                    ink
                                    if held == "race_flag"
                                    else red if held == "signal_paddle" else accent
                                ),
                                c,
                            )


def citizen(
    *,
    skin=apricot,
    hair=pecan,
    cut="sweep",
    mood="smile",
    facial="",
    specs="",
    look=(0.01, -0.025, 0.167),
    nose=0.034,
    hat_type="",
    hat_color=None,
    hat_band=None,
    scale=1,
    w=0.221,
    jacket=teal,
    trim=gold,
    pants=denim,
    coat="shirt",
    sleeve="long",
    shorts=False,
    shoes=nut,
    sole="lace",
    collar="",
    tie=red,
    gloves=None,
    bag="",
    tool="",
    other="",
    right="",
    left="",
    walk=False,
    insignia="",
    custom=None
):
    note(
        rig="articulated",
        avatar_scale=scale,
        head_euler_xyz=list(look),
        wearing=[v for v in (hat_type, tool, other, bag) if v],
    )
    with at(scale=scale):
        with part("Hips", (0, 0, 0.69)):
            ell((0, 0, 0.667), (0.965 * w, 0.735 * w, 0.139), pants, n=16, q=0.714)
            socket("Belt", (0, -0.833 * w, 0.727))
            boots(
                pants, shoes, w, skin, "stride" if walk else "stand", sole, shorts, trim
            )
            with part("Chest", (0, 0, 0.791)):
                bodice(w, jacket, trim, coat, pants, skin)
                if collar:
                    neckpiece(collar, w, tie)
                if insignia:
                    with at((-0.109, -w * 0.711, 1.023), (0, 0, -0.451)):
                        patch(O, 0.117, 0.115, ivory, insignia)
                if custom:
                    custom(w, jacket, trim)
                socket("Back", (0, w * 0.718, 0.972))
                if bag:
                    with part("Backpack", (0, w * 0.718, 0.972)):
                        with at((0, w * 0.718, 0.972)):
                            pack(bag, trim, jacket)
                for t in sides:
                    held = tool if t > 0 else other
                    position = (right if t > 0 else left) or (
                        "hold" if held else "stride" if walk else "down"
                    )
                    arm(t, w, position, jacket, trim, skin, gloves, sleeve, held)
                with part("Head", (0, 0, 1.272)):
                    with at((0, -0.016, 1.473), look):
                        dial_face(
                            skin, hair, cut, mood, facial, specs, bool(hat_type), nose
                        )
                        if hat_type:
                            with part("Headwear", (0, 0.006, 0.164)):
                                with at((0, 0.006, 0.164)):
                                    hat(hat_type, hat_color or jacket, hat_band or trim)
