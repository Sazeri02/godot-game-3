"""At the loading counter. Six districts and the valley post office."""

from dock16 import *
from icing import piped_rose, sugar, fondant, parfait, coralbud
from jubilee import ribbons
from kits.cargo import fruit, churn, goldfish
from kits.street import heart


def miette():
    edit(
        "Rebuilt Miette around a full-turn porcelain cake board. The sprung awning clears the bride, groom and tailgate in one lift."
    )
    edit(
        "Inlaid a radiating fanlight, wrapped the favour boxes, stretched striped canvas over bent ribs and lettered the counter."
    )
    deep = "195355"
    pea = "5bac95"
    hot = "c03360"
    marble = "Jfff0da"
    packer((0, 0.108, 0), 3.944, 2.436, 0.771, deep, HONEY)
    solid((0, 0.108, 0.386), (3.86, 2.32, 0.772))
    press(
        (0, 0.105, 0),
        [
            (0.705, 3.95, 2.424, 0.149),
            (0.733, 4.017, 2.482, 0.184),
            (0.769, 4.017, 2.482, 0.184),
            (0.78, 3.987, 2.452, 0.164),
        ],
        marble,
    )
    for s in sides:
        with face_plate((1.827 * s, 0.103, 0.408), (s, 0, 0)):
            flat_panel(O, 1.994, 0.397, 0.027, 0.089, pea)
            gasket((0, -0.017, 0), 1.876, 0.326, 0.071, 0.011, HONEY)
            heart((0, -0.034, 0), 0.143, parfait)
        with at((s * 1.474, -1.023, 0.409)):
            flat_panel(O, 0.555, 0.389, 0.057, 0.058, pea)
            for x in row(4, 0.103):
                box((x, -0.036, 0), (0.04, 0.02, 0.324), deep, 0.009)
    art = Print(deep, 480, 100)
    art.rect(HONEY, 50, 50, 98, 88, 5)
    art.rect(deep, 50, 50, 97, 80, 5)
    art.text(sugar, "MIETTE", 50, 50, 60, 54, 1.892, 0.12)
    for x in [11, 89]:
        art.fill(HONEY, [(x - 4, 50), (x, 32), (x + 4, 50), (x, 68)])
        art.disk(hot, x, 50, 1.1, 5.8)
    print_tag((0, -1.047, 0.411), 2.278, 0.482, HONEY, t=0.091, r=0.11)
    # Mirrored fanlights. The rear of the counter doubles as the street-facing facade.
    box((0, 1.202, 2.305), (3.913, 0.291, 3.162), parfait, 0.083, k=2)
    solid((0, 1.2, 2.305), (3.91, 0.312, 3.168))
    for side, y in [(-1, 1.041), (1, 1.35)]:
        with face_plate((0, y, 0), (0, side, 0)):
            r = 1.277
            h = 2.305
            arch = [(-r, 1.04), (r, 1.04)] + [
                (r * cos(i * P / 24), h + r * sin(i * P / 24)) for i in range(25)
            ]
            poly(arch, 0, 0.062, deep, F)
            poly(
                [(x * 0.94, h + (z - h) * 0.938) for x, z in arch],
                0.036,
                0.032,
                "205362",
                F,
            )
            arc((0, -0.065, h), 1.225, 0.031, HONEY, n=24)
            arc((0, -0.063, h), 0.391, 0.032, pea, n=14)
            for i in range(1, 8):
                a = i * P / 8
                stick(
                    (0.392 * cos(a), -0.061, h + 0.392 * sin(a)),
                    (1.207 * cos(a), -0.061, h + 1.207 * sin(a)),
                    0.022,
                    pea,
                    n=6,
                )
            for z in [1.093, h]:
                box((0, -0.066, z), (2.586, 0.093, 0.073), deep, 0.014)
                box((0, -0.117, z), (2.536, 0.018, 0.02), HONEY, 0.005)
            for x in row(3, 0.599):
                box((x, -0.067, 1.697), (0.052, 0.035, 1.16), pea)
            heart((0, -0.079, h + 0.157), 0.158, fondant)
            for s in sides:
                x = s * 1.656
                shank((x, -0.023, 0.777), 0.129, 2.975, deep, HONEY)
                lathe(
                    (x, -0.023, 3.586),
                    [(0.117, 0), (0.123, 0.109), (0.191, 0.176), (0.195, 0.228)],
                    pea,
                    14,
                )
                cyl((x, -0.023, 3.782), 0.208, 0.051, HONEY)
            if side > 0:
                print_tag((0, -0.065, 0.537), 2.14, 0.451, HONEY, 0.119, r=0.097)
                box((0, -0.083, 1.046), (2.862, 0.234, 0.091), sugar, 0.018)
    with part("Stand", (0, 0, 0.789)):
        socket("Cargo", (0, 0, DECK))
        lathe(
            O,
            [
                (0.781, 0.782),
                (0.884, 0.784),
                (0.915, 0.795),
                (0.927, 0.81),
                (0.921, 0.828),
                (0.886, 0.837),
            ],
            HONEY,
            40,
        )
        cyl((0, 0, 0.839), 0.899, 0.048, marble, b=0.016, n=40)
        for x, y in circle(20):
            ell(
                (x * 0.892, y * 0.892, 0.846), (0.016, 0.016, 0.011), coralbud, n=7, m=3
            )
        solid((0, 0, 0.82), (1.23, 1.23, 0.086))
    motor("Stand", "y")
    for s in sides:
        # Ribbon over lid, tucked under base. Keep a clear hand span around the board.
        for j in range(2 + (s == 1)):
            with at(
                (1.481 * s, 0.297, 0.78 + j * 0.199),
                (0, 0, s * [-0.078, 0.083, -0.076][j]),
            ):
                box(
                    (0, 0, 0.091),
                    (0.587, 0.543, 0.182),
                    [sugar, parfait, sugar][j],
                    0.019,
                )
                box(
                    (0, 0, 0.171),
                    (0.595, 0.555, 0.049),
                    [fondant, pea, coralbud][j],
                    0.013,
                )
                for x in sides:
                    box((0, x * 0.277, 0.098), (0.061, 0.012, 0.193), HONEY, 0.003)
                box((0, 0, 0.196), (0.061, 0.557, 0.004), HONEY, 0)
                if j == 1 + (s == 1):
                    ribbons((0, 0, 0.25), scale=0.54, tail=0)
        piped_rose(
            (1.469 * s, -0.724, 0.816),
            0.131,
            (0.296, 0.137 * s, s * 0.31),
            fondant if s == 1 else coralbud,
        )
    # Stretched fabric, each stripe follows the convex rib and curls under the hem.
    width = 4.342
    count = 13
    p = width / count
    path = bez(
        [(0, 1.356, 3.88), (0, 0.654, 4.229), (0, -0.954, 4.155), (0, -1.185, 3.87)], 13
    )
    for i, x in enumerate(row(count, p)):
        c = "Fe74e73" if i % 2 == 0 else "Fffe6ce"
        surface(
            [
                [(x + u * p * 0.5, y, z + 0.014 * (1 - u * u)) for u in (-1, 0, 1)]
                for _, y, z in path
            ],
            c,
            True,
            c,
            0.016,
        )
        hem = [(x - 0.499 * p, 3.876), (x + 0.499 * p, 3.876)] + [
            (x + 0.499 * p * cos(j * P / 10), 3.775 - 0.134 * sin(j * P / 10))
            for j in range(11)
        ]
        poly(hem, 1.182, 0.032, c, F)
        tube([(u, -1.198, z + 0.021) for u, z in hem[2:]], 0.009, HONEY, 5)
    for s in sides:
        tube([(s * width * 0.499, y, z - 0.027) for _, y, z in path], 0.031, HONEY, 7)
        beam((s * 1.656, 1.098, 3.763), (s * 1.656, -1.181, 3.818), 0.092, deep)
        curl(
            [
                (s * 1.656, 1.008, 3.041),
                (s * 1.656, 0.804, 3.554),
                (s * 1.656, 0.437, 3.808),
                (s * 1.656, -0.797, 3.841),
            ],
            0.037,
            HONEY,
        )
    box((0, 1.188, 3.841), (4.324, 0.336, 0.122), deep, 0.028)
    solid((0, 0.19, 3.916), (4.23, 2.52, 0.205))


def ranger():
    edit(
        "Raised the hand-hewn ridge and gable sign above the bear stretcher, cut the shingles in stepped courses and pinned the ridge with cedar rounds."
    )
    edit(
        "Laid turned toggles on a stitched sling. The brass call bell swings on its clevis beside the honey shelf."
    )
    moss = "174b45"
    fir = "267465"
    sap = "6c9775"
    cloth = "Fe39242"
    cuff = "Fa73e2a"
    socket("Cargo", (0, 0, DECK))
    # Splayed logwork on four fieldstones, notched crosspieces and rope bindings.
    for s in sides:
        x = s * 1.294
        for t in sides:
            y = t * 1.154
            press(
                (x, y, 0),
                [
                    (0, 0.485, 0.501, 0.064),
                    (0.113, 0.467, 0.469, 0.057),
                    (0.216, 0.356, 0.376, 0.081),
                ],
                "Q928372",
                n=2,
            )
            stick((x, y, 0.169), (s * 1.244, y, 3.178), 0.144, OAK, 0.109, n=11)
            for z in [0.556, 0.624, 0.692, 2.882, 2.938]:
                ring(
                    (s * (1.298 - 0.017 * z), y, z),
                    0.137 if z < 1 else 0.119,
                    0.032 if z < 1 else 0.026,
                    ASH,
                    n=12,
                    k=6,
                )
            beam((s * 1.248, y, 2.523), (s * 0.569, y, 3.697), 0.143, CEDAR, 0.019)
            solid((x, y, 1.433), (0.286, 0.279, 2.866))
            cyl((x, y, 0.294), 0.156, 0.159, SEAL, n=12)
        cyl((x, 0, 0.492), 0.136, 2.545, CEDAR, Y)
        for t in sides:
            y = t * 1.154
            beam((x, y, 1.348), (x, 0.52 * y, 0.623), 0.137, CEDAR, 0.013)
            beam((x, y, 2.612), (x, 0.526 * y, 3.119), 0.117, OAK, 0.012)
        cyl((x, 0, 1.404), 0.095, 2.511, OAK, Y)
        cyl((x, -1.26, 1.404), 0.082, 0.019, ASH, Y, n=12)
        # Suspended canvas sides, machined toggles and a strip of plaid ticking.
        for j, y in enumerate(row(5, 0.458)):
            a = s * (1.229 - 0.015 * (j % 2))
            strap = bez(
                [
                    (s * 0.964, y, 0.806),
                    (s * 1.134, y, 0.925),
                    (a, y, 1.356),
                    (a, y, 1.469),
                ],
                9,
            )
            strip(strap, 0.127, 0.031, "Ff7c88e", Y)
            stick((a, y - 0.114, 1.478), (a, y + 0.114, 1.478), 0.042, SEAL, n=8)
            ring((a, y, 1.474), 0.058, 0.017, cream, Y, n=8, k=5)
        if s < 0:
            beam((s * 1.301, 0, 0.684), (s * 1.612, 0, 0.873), 0.119, OAK)
    for t in sides:
        y = t * 1.151
        cyl((0, y, 0.538), 0.143, 3.092, CEDAR, X)
        for s in sides:
            cyl((s * 1.545, y, 0.538), 0.119, 0.026, ASH, X, n=10)
            ring((s * 1.563, y, 0.538), 0.082, 0.008, OAK, X, n=9, k=4)
    planks((0, 0, 0.693), (2.369, 2.629, 0.113), ASH, 8)
    press(
        O,
        [
            (0.735, 2.071, 2.336, 0.113),
            (0.772, 2.168, 2.432, 0.177),
            (0.828, 2.165, 2.432, 0.177),
            (0.857, 2.085, 2.379, 0.144),
            (0.863, 2.038, 2.35, 0.132),
        ],
        cloth,
    )
    solid((0, 0, 0.649), (2.48, 2.49, 0.428))
    for s in sides:
        x = s * 0.989
        cyl((x, 0, 0.914), 0.12, 2.392, cloth, Y, 0.053, n=12)
        for j, y in enumerate(row(6, 0.397)):
            cyl((x, y, 0.914), 0.125, 0.163 if j % 2 else 0.094, cuff, Y, 0.013, n=12)
            cyl((x, y - 0.063, 0.914), 0.126, 0.028, "Fffda89", Y, 0, 12)
    for y in [-1.191, 1.191]:
        for x in row(16, 0.113):
            box((x, y, 0.806), (0.066, 0.013, 0.017), cream, 0.002)
    # Deep eaves and staggered courses of split wood. Ridge pole knots show at both ends.
    for s in sides:
        cyl((1.281 * s, 0, 3.104), 0.128, 3.337, CEDAR, Y)
        for y in [-1.523, 1.523]:
            beam((0, y, 4.047), (1.894 * s, y, 2.691), 0.182, CEDAR, 0.027)
            beam((0, y, 4.075), (1.924 * s, y, 2.714), 0.113, ASH, 0.011)
            cyl((1.273 * s, 1.662 * copysign(1, y), 3.104), 0.102, 0.046, ASH, Y, n=12)
        # Separate shaved boards create uneven shadow lines at roof edges.
        with at((0, 0, 4.115), (0, s * 0.624, 0)):
            box((s * 1.13, 0, 0), (2.309, 3.194, 0.056), moss, 0.008)
            for j in range(5):
                for k, y in enumerate(row(9, 0.381)):
                    tint = tone(
                        fir,
                        [1, 0.925, 0.811, 0.978, 1.09][(j * 3 + k * 2 + int(s)) % 5],
                    )
                    l = 0.525 + 0.037 * sin(7 * j + 1.3 * k)
                    box(
                        (s * (0.253 + j * 0.455), y, 0.106),
                        (l, 0.374, 0.087),
                        board(tint),
                        0.017,
                        (0, -s * 0.149, 0),
                    )
    cyl((0, 0, 4.212), 0.138, 3.741, SEAL, Y, b=0.03, n=12)
    solid((0, 0, 3.807), (2.566, 3.067, 0.434))
    for s in sides:
        with face_plate((0, s * 1.574, 3.665), (0, s, 0)):
            # A burned paw over a carved, shield-shaped trail blaze.
            pts = [
                (-0.406, 0.171),
                (0, 0.365),
                (0.406, 0.171),
                (0.359, -0.202),
                (0, -0.406),
                (-0.359, -0.202),
            ]
            poly(pts, 0, 0.13, SEAL, F)
            poly([(0.88 * x, 0.88 * z) for x, z in pts], 0.071, 0.037, ASH, F)
            ell((0, -0.102, -0.081), (0.159, 0.025, 0.112), SEAL, n=11, m=5)
            for j, x in enumerate(row(4, 0.128)):
                ell(
                    (x, -0.099, 0.142 - 0.097 * (j in (0, 3))),
                    (0.051, 0.022, 0.069),
                    SEAL,
                    (0, x * 2, 0),
                    n=9,
                    m=5,
                )
            stick((0, 0, 0.288), (0, 0, 0.564), 0.055, OAK)
    box((-1.492, -0.331, 0.842), (0.603, 1.081, 0.114), OAK, 0.027)
    jar((-1.533, -0.553, 0.897), 0.184, 0.39, "e58926", TOMATO)
    jar((-1.52, -0.116, 0.897), 0.136, 0.325, "a85427", HONEY)
    # One bell at the entry, free to swing without striking the upright or low branch.
    pin = (1.311, -1.527, 2.906)
    disk(pin, 0.047, 0.249, BRONZE)
    stick((1.312, -1.531, 3.037), pin, 0.047, SEAL)
    with part("CallBell", pin):
        with at(pin):
            ring((0, -0.077, -0.069), 0.073, 0.021, HONEY, Y, n=12, k=6)
            lathe(
                (0, -0.077, -0.474),
                [
                    (0.181, 0),
                    (0.196, 0.033),
                    (0.137, 0.086),
                    (0.11, 0.258),
                    (0.071, 0.302),
                    (0.043, 0.316),
                ],
                HONEY,
                16,
            )
            ell((0, -0.077, -0.502), 0.065, BRONZE, n=10, m=5)
            ring((0, -0.077, -0.376), 0.138, 0.013, BRONZE, n=14, k=5)
    motor(
        "CallBell",
        "z",
        [-25, 25],
        curve=[(0, 0), (0.19, -23), (0.41, 23), (0.65, -16), (0.82, 11), (1, 0)],
    )


def aquarium():
    edit(
        "Plumbed the filter return into the fill riser. Made a metered brass swan neck with a hollow rose, stepped couplers and a separate pressure needle."
    )
    edit(
        "Set a non-slip drain into the marine enamel housing. Turn the cock and the float drops before the tap swings clear of the tank."
    )
    marine = "144f64"
    enamel = "J258a91"
    kelp = "78ced1"
    shell = "Jfff0d4"
    tubing = "Mda9c58"
    socket("Cargo", (0, 0, DECK))
    press(
        O,
        [
            (0, 2.498, 1.66, 0.277),
            (0.064, 2.587, 1.77, 0.312),
            (0.136, 2.589, 1.77, 0.312),
            (0.191, 2.532, 1.722, 0.258),
            (0.58, 2.532, 1.722, 0.258),
            (0.669, 2.622, 1.818, 0.323),
            (0.696, 2.622, 1.818, 0.323),
        ],
        enamel,
        n=6,
    )
    flat_panel((0, 0, 0.669), 2.684, 1.874, 0.079, 0.311, marine, Z, n=6)
    flat_panel((0, 0, 0.765), 2.867, 1.959, 0.148, 0.276, shell, Z, n=7)
    solid((0, 0, 0.418), (2.564, 1.713, 0.836))
    flat_panel((0, 0, 0.847), 2.047, 1.613, 0.032, 0.096, HIDE, Z)
    for x in row(11, 0.156):
        box((x, 0, 0.861), (0.048, 1.403, 0.004), "R49444b", 0.002)
    solid((0, 0, 0.85), (1.98, 1.55, 0.026))
    for s in sides:
        flat_panel((0, s * 0.882, 0.389), 2.11, 0.422, 0.067, 0.205, marine)
        gasket((0, s * 0.918, 0.389), 2.047, 0.353, 0.172, 0.018, HONEY)
        # A shoal on the counter, water lines across the return grille.
        if s < 0:
            goldfish((-0.078, -0.928, 0.381), 0.214)
            for j, x in enumerate([0.236, 0.444, 0.61, 0.745]):
                disk(
                    (x, -0.919, 0.392 + 0.043 * sin(j * 4)),
                    0.029 + j * 0.01,
                    0.03,
                    kelp,
                )
            for j in range(2):
                box(
                    (-0.642, -0.921, 0.33 + j * 0.113),
                    (0.356 - 0.061 * j, 0.034, 0.023),
                    kelp,
                    0.01,
                )
        else:
            with face_plate((0, 0.941, 0.389), Y):
                ribs(O, 3, 0.085, 1.604, 0.053, BRIGHT)
        for y in [-0.552, 0.592]:
            box((s * 1.217, y, 0.871), (0.203, 0.297, 0.116), marine, 0.033, k=2)
        for z in (0.167, 0.608):
            gasket((0, 0, z), 2.549, 1.732, 0.253, 0.016, HONEY, Z, n=6)
    x = -1.685
    y = 0.174
    solid((x, y, 0.901), (0.797, 0.812, 1.8))
    lathe(
        (x, y, 0),
        [
            (0.398, 0),
            (0.47, 0.066),
            (0.465, 0.193),
            (0.382, 0.314),
            (0.382, 1.689),
            (0.434, 1.722),
            (0.415, 1.786),
            (0.302, 1.899),
            (0.206, 1.929),
        ],
        marine,
        24,
    )
    cyl((x, y, 0.962), 0.399, 1.348, enamel, n=24)
    for z in [0.233, 0.366, 1.011, 1.639, 1.707]:
        ring((x, y, z), 0.413, 0.027, BRIGHT, n=24, k=6)
    p = (x, -0.261, 1.332)
    bezel(p, 0.271, F, HONEY, hand=False)
    with part("Pressure", p):
        needle(p, 0.271, angle=-0.834)
    motor(
        "Pressure",
        "z",
        [-127, 0],
        curve=[(0, 0), (0.207, -127), (0.526, -71), (0.791, -6), (1, 0)],
    )
    # Sight tube and a painted float behind the graduated scale.
    flat_panel((x, -0.234, 0.676), 0.329, 0.729, 0.076, 0.057, DARK)
    cyl((x - 0.053, -0.303, 0.677), 0.064, 0.658, kelp, n=12)
    for z in [0.376, 0.961]:
        cyl((x - 0.053, -0.303, z), 0.083, 0.089, tubing, n=12)
    for j, z in enumerate(row(7, 0.079)):
        box(
            (x + 0.097, -0.272, 0.676 + z),
            (0.085 if j % 3 else 0.114, 0.016, 0.022),
            sugar,
            0.004,
        )
    p = (x - 0.053, -0.303, 0.888)
    with part("Float", p):
        cyl(p, 0.072, 0.064, "Jf56733", b=0.01, n=12)
    motor("Float", "y", [-0.409, 0], "slide", [(0, 0), (0.438, -0.409), (1, -0.409)])
    # Filter line routed outside the tank envelope, up to an isolating valve.
    path = bez(
        [
            (x, y, 1.882),
            (x, y, 2.454),
            (x, 1.142, 2.573),
            (-1.359, 1.213, 2.377),
            (-1.343, 1.213, 1.56),
        ],
        15,
    )
    path += bez(
        [
            (-1.343, 1.213, 1.189),
            (-1.343, 1.213, 0.618),
            (-1.18, 1.156, 0.535),
            (-0.76, 1.156, 0.535),
        ],
        8,
    )
    path += bez(
        [
            (0.824, 1.156, 0.535),
            (1.21, 1.156, 0.535),
            (1.165, 0.742, 0.617),
            (1.165, 0.742, 1.079),
        ],
        8,
    )
    tube(path, 0.087, tubing, n=11)
    for a, b, z in [(x, y, 1.934), (-1.343, 1.213, 1.374)]:
        cyl((a, b, z), 0.127, 0.143, BRIGHT, n=12)
    for x in [-0.721, 0.628]:
        cyl((x, 1.156, 0.535), 0.116, 0.131, marine, X)
        box((x, 1.0, 0.547), (0.114, 0.288, 0.137), marine)
    x, y = 1.165, 0.742
    lathe(
        (x, y, 0),
        [
            (0.171, 0.823),
            (0.216, 0.888),
            (0.216, 0.968),
            (0.135, 1.038),
            (0.124, 1.306),
            (0.178, 1.414),
            (0.173, 1.579),
            (0.104, 1.693),
            (0.104, 2.446),
            (0.151, 2.507),
            (0.153, 2.618),
        ],
        tubing,
        18,
    )
    for z in [1.075, 1.864, 2.387]:
        ring((x, y, z), 0.108, 0.024, BRIGHT, n=16, k=6)
    p = (x, 0.51, 1.496)
    disk((x, 0.534, 1.496), 0.111, 0.412, marine)
    with part("MainValve", p):
        disk((x, 0.366, 1.496), 0.049, 0.338, HONEY)
        handwheel12((x, 0.205, 1.496), 0.277, F, TOMATO)
    motor(
        "MainValve",
        "z",
        [-152, 152],
        curve=[(0, 0), (0.167, -150), (0.371, -150), (0.518, 0), (1, 0)],
    )
    p = (x, y, 2.618)
    with part("Tap", p):
        socket("Spout", (0, 0, 2.359))
        # Quarter bends, ferrules and a recessed, hollow outlet.
        span = hypot(x, y)
        with at(rot=(0, 0, atan2(y, x))):
            path = [(0, 0, 2.697)] + bez(
                [(0, 0, 2.795), (0, 0, 3.264), (0.17, 0, 3.44), (0.52, 0, 3.44)], 9
            )
            path += bez(
                [
                    (span - 0.489, 0, 3.44),
                    (span - 0.132, 0, 3.44),
                    (span, 0, 3.279),
                    (span, 0, 2.814),
                ],
                9,
            ) + [V((span, 0, 2.602))]
            tube(path, 0.104, tubing, n=14)
            for i in [0.483, 0.892]:
                cyl((i, 0, 3.44), 0.143, 0.161, marine, X)
                cyl((i - 0.041, 0, 3.44), 0.145, 0.024, HONEY, X)
        lathe(
            O,
            [
                (0.103, 2.36),
                (0.154, 2.36),
                (0.173, 2.392),
                (0.162, 2.538),
                (0.138, 2.569),
                (0.128, 2.726),
                (0.11, 2.754),
                (0.081, 2.741),
                (0.079, 2.593),
            ],
            marine,
            20,
            closed=True,
        )
        cyl((0, 0, 2.424), 0.122, 0.036, DARK)
        ring((0, 0, 2.388), 0.157, 0.021, HONEY, n=18, k=6)
        ring((0, 0, 2.688), 0.137, 0.021, BRIGHT, n=18, k=6)
        cyl((x, y, 2.655), 0.157, 0.086, BRIGHT, n=14)
    motor("Tap", "y", [-98, 0], curve=[(0, 0), (0.526, 0), (1, -98)])
    solid((x, y, 1.684), (0.234, 0.234, 1.68))


def orchard():
    edit(
        "Linked both rollers to a moving cleat. The hinged stop withdraws before the basket crosses the grade board."
    )
    edit(
        "Joined the orchard belt to a slatted windfall bin. Turned one ripe apple over a two-sided painted sign and fixed a checkered flag to the stop."
    )
    verd = "246542"
    clover = "438756"
    chip = "ffe6ad"
    y0, y1 = -0.979, 2.889
    socket("PackIn", (0, -0.94032, 0.8545))
    socket("PackOut", (0, 2.85032, 0.8545))
    for j, y in enumerate((y0, y1)):
        p = (0, y, 0.5965)
        with part("PackRoller" + str(j), p):
            cyl(p, 0.241, 1.86, HIDE, X, 0.022, n=24)
            cyl(p, 0.074, 2.359, BEAM, X, n=12)
            for s in sides:
                cyl((s * 0.87, y, 0.5965), 0.242, 0.074, HONEY, X, n=24)
                cyl((s * 1.171, y, 0.5965), 0.095, 0.021, BRIGHT, X, n=8)
                box((s * 1.184, y, 0.5965), (0.011, 0.132, 0.026), TOMATO, 0.003)
        motor(
            "PackRoller" + str(j),
            "x",
            curve=[(0, 0), (0.35, 0), (1, -degrees(2.156 / 0.241))],
        )
    for t in sides:
        x = 1.018 * t
        box((x, 0.955, 0.587), (0.166, 4.318, 0.284), verd, 0.037)
        box((x, 0.955, 0.863), (0.118, 4.237, 0.205), ASH, 0.022)
        box((x, 0.955, 0.969), (0.13, 4.278, 0.055), OAK, 0.013)
        for y in (y0, y1):
            bearing12(
                (1.108 * t, y, 0.5965), 0.131, 0.095, clover, X, inner=0.593, n=14
            )
        for y in [-0.882, 0.936, 2.753]:
            press(
                (x, y, 0),
                [
                    (0, 0.352, 0.363, 0.054),
                    (0.112, 0.347, 0.359, 0.056),
                    (0.142, 0.191, 0.223, 0.036),
                    (0.852, 0.191, 0.223, 0.036),
                ],
                CEDAR,
                n=2,
            )
            box((x, y, 0.827), (0.212, 0.213, 0.166), verd, 0.023)
            bolt((1.129 * t, y, 0.823), 0.051, (t, 0, 0), HONEY)
        x = 1.045 * t
        box((x, 1.541, 1.667), (0.172, 0.179, 2.416), OAK, 0.017)
        beam((x, 1.545, 1.516), (x, 2.291, 0.808), 0.121, CEDAR)
        for z in [0.715, 1.944, 2.062]:
            box((x, 1.541, z), (0.193, 0.194, 0.066), verd, 0.009)
        solid((x, 1.541, 1.802), (0.168, 0.181, 2.07))
    # Segmented tread and a padded transverse shoe. Movement matches roller circumference.
    for z in [0.387, 0.799]:
        box((0, 0.955, z), (1.846, 3.87, 0.068), HIDE, 0.014)
    for y in row(18, 0.214):
        box((0, 0.955 + y, 0.841), (1.79, 0.172, 0.02), tone(tire, 0.899), 0.005)
    with part("Grader", (0, 0.015, 0.855)):
        socket("Cargo", (0, 0.015, DECK))
        flat_panel((0, 0.015, 0.857), 1.654, 1.503, 0.012, 0.068, "R485353", Z)
        for x in [-0.812, 0.812]:
            box((x, 0.015, 0.868), (0.033, 1.402, 0.038), HONEY, 0.006)
    motor("Grader", "z", [-2.156, 0], "slide", [(0, 0), (0.35, 0), (1, -2.156)])
    solid((0, 0.955, 0.615), (2.089, 4.243, 0.489))
    # Gate motor through pinned pillow block, blade travels on the near side of the posts.
    p = (1.045, 1.291, 1.25)
    bearing12((1.045, 1.433, 1.25), 0.193, 0.188, verd, Y, 0.534, n=14)
    with part("Stop", p):
        disk((1.045, 1.337, 1.25), 0.096, 0.489, BEAM, n=14)
        box((0.108, 1.242, 1.25), (1.96, 0.126, 0.171), TOMATO, 0.019)
        for s in sides:
            for x in row(6, 0.314):
                box(
                    (0.085 + x, 1.242 + s * 0.063, 1.25),
                    (0.125, 0.011, 0.164),
                    chip,
                    0.005,
                    (0, 0.181, 0),
                )
        disk((1.045, 1.153, 1.25), 0.136, 0.118, BEAM)
        bolt((1.045, 1.091, 1.25), 0.069, c=HONEY)
    motor("Stop", "z", [-88, 0], curve=[(0, 0), (0.35, -88), (1, -88)])
    # Apple shaped top plate and leaves. Keep both faces visible to approaching drivers.
    art = Print(chip, 420, 95)
    for k, txt in enumerate(["PICK", "PACK"]):
        art.text(verd, txt, 19 + k * 62, 51, 26, 45, 1.873)
        art.line(clover, 2.1, (6 + 62 * k, 18), (32 + 62 * k, 18))
    flat_panel((0, 1.548, 2.462), 2.83, 0.707, 0.257, 0.104, verd)
    for t in sides:
        print_tag(
            (0, 1.552 + t * 0.142, 2.462), 2.693, 0.549, ASH, 0.061, (0, t, 0), r=0.068
        )
        with at((0, 1.552 + t * 0.201, 2.566), scale=(1, 0.412, 1)):
            fruit(O, 0.423, "Jcb3030")
            leafbud((-0.069, 0, 0.427), 0.394, verd, (0.077, 0, -1.078))
    solid((0, 1.553, 2.474), (2.76, 0.274, 0.638))
    keypad((1.169, -0.527, 0.989), verd)
    box((1.172, -0.532, 0.644), (0.281, 0.368, 0.391), BRIGHT, 0.043)
    with face_plate((1.32, -0.532, 0.665), X):
        ribs(O, 3, 0.067, 0.21, 0.047, BEAM)
    with at((-1.626, 0.992, 0)):
        for s in sides:
            for t in sides:
                box((s * 0.391, t * 0.765, 0.506), (0.134, 0.119, 1.012), CEDAR, 0.011)
            for i, z in enumerate([0.179, 0.39, 0.604, 0.938]):
                box(
                    (s * 0.437, 0, z),
                    (0.072, 1.644, 0.17),
                    OAK if i % 2 else ASH,
                    0.011,
                )
                box(
                    (0, s * 0.844, z), (0.964, 0.084, 0.17), ASH if i % 2 else OAK, 0.01
                )
        planks((0, 0, 0.821), (0.804, 1.588, 0.083), ASH, n=4)
        for j, y in enumerate(row(5, 0.302)):
            for k, x in enumerate(row(2, 0.329)):
                fruit(
                    (x + 0.029 * cos(j), y, 0.998 + 0.027 * cos(j * 3 + k)),
                    0.147,
                    [TOMATO, "86aa3c", red, "e9b835"][(j + k * 2) % 4],
                    (j + k) % 2,
                )
        solid((0, 0, 0.479), (0.956, 1.736, 0.958))


def dairy():
    edit(
        "Formed the tank to match the Buttercup creamery. A raised rolled rim opens onto a real filling throat and an agitator paddle turns in the vat."
    )
    edit(
        "Fitted independent wash and draw-off hoses, a calibration tube, can cradles and a cobalt tile dado under the milk drop seal."
    )
    cobalt = "J23619a"
    bisque = "Jfcf3d7"
    marine = "194b70"
    skyblue = "J61acc6"
    socket("Cargo", (0, 0, DECK))
    packer((0, 0.103, 0), 3.468, 2.147, 0.747, cobalt, marine)
    flat_panel((0, 0.143, 0.796), 3.531, 2.251, 0.134, 0.181, bisque, Z)
    solid((0, 0.103, 0.43), (3.383, 2.089, 0.86))
    for s in sides:
        x = s * 1.633
        box((x, 0.183, 1.012), (0.112, 1.972, 0.312), bisque, 0.053, k=2)
        cyl((x, 0.183, 1.183), 0.081, 2.049, cobalt, Y, b=0.044)
        for y in row(4, 0.416):
            cyl((s * 1.134, y, 0.866), 0.053, 0.516, BRIGHT, X)
        with face_plate((1.62 * s, 0.124, 0.451), (s, 0, 0)):
            flat_panel(O, 1.68, 0.399, 0.039, 0.084, bisque)
            for j, x in enumerate(row(8, 0.194)):
                for k in [0, 1]:
                    box(
                        (x, -0.032, 0.098 - 0.196 * k),
                        (0.184, 0.039, 0.177),
                        skyblue if (j + k) % 2 else bisque,
                        0.012,
                    )
    for k in [0, 1]:
        for j, x in enumerate(row(15, 0.204)):
            box(
                (x, -0.907, 0.289 + 0.201 * k),
                (0.195, 0.064, 0.19),
                skyblue if (j + k) % 2 else bisque,
                0.012,
            )
    for x in row(2, 2.046):
        box((x, -0.946, 0.724), (0.152, 0.126, 0.153), marine, 0.016)
    with at((0, 1.72, 0)):
        for s in sides:
            box((s * 0.556, 0, 0.166), (0.332, 1.021, 0.332), marine, 0.054)
        solid((0, 0, 1.691), (1.68, 1.722, 2.92))
        turned(
            O,
            [
                (0.814, 0.188),
                (0.918, 0.296),
                (0.914, 2.659),
                (0.901, 2.788),
                (0.804, 2.996),
                (0.541, 3.224),
                (0.432, 3.326),
                (0.432, 3.394),
                (0.369, 3.395),
                (0.369, 3.136),
                (0.498, 3.084),
                (0.773, 2.787),
                (0.799, 2.671),
                (0.799, 0.36),
            ],
            bisque,
            n=32,
            closed=True,
            shade=lambda a, r, z, i: tone(
                bisque, 0.712 if i >= 8 else 0.961 + 0.053 * sin(z)
            ),
        )
        for z, r, t, c in [
            (0.298, 0.927, 0.061, cobalt),
            (0.499, 0.922, 0.033, skyblue),
            (2.834, 0.886, 0.047, cobalt),
            (2.754, 0.916, 0.023, skyblue),
            (3.366, 0.458, 0.045, cobalt),
        ]:
            ring((0, 0, z), r, t, c, n=32, k=8)
        cyl((0, 0, 2.75), 0.794, 0.116, white, n=30)
        with part("Paddle", (0, 0, 2.893)):
            cyl((0, 0, 2.922), 0.047, 0.342, BRIGHT, n=12)
            box((0, 0, 2.811), (0.613, 0.089, 0.122), cobalt, 0.021, (0, 0, 0.216))
            cyl((0, 0, 3.091), 0.083, 0.059, EDGE)
        motor("Paddle", "y", curve=-1320)
        for s in sides:
            with face_plate((0, 0.921 * s, 2.112), (0, s, 0)):
                disk(O, 0.493, 0.203, cobalt, n=24)
                ring((0, -0.103, 0), 0.441, 0.021, skyblue, Y, n=24, k=6)
                lathe(
                    (0, -0.111, -0.268),
                    [
                        (0.087, 0),
                        (0.164, 0.037),
                        (0.202, 0.106),
                        (0.194, 0.203),
                        (0.072, 0.383),
                        (0.013, 0.529),
                    ],
                    sugar,
                    n=18,
                )
                for z in [0.592, 0.653]:
                    box((0, 0.009, z), (0.641, 0.061, 0.028), skyblue)
                for z in [-0.609, -0.694]:
                    box((0, 0.009, z), (0.711, 0.061, 0.028), skyblue)
        with face_plate((0, 0.952, 0.941), Y):
            flat_panel(O, 0.984, 0.446, 0.174, 0.123, cobalt)
            text_tag((0, -0.104, 0), "DAIRY", 0.212, sugar, 0.797)
        with at(rot=(0, 0, -0.807)):
            cyl((0, -0.935, 1.886), 0.068, 1.591, marine)
            cyl((0, -0.95, 1.824), 0.056, 1.164, skyblue)
            for z in [1.084, 2.649]:
                cyl((0, -0.934, z), 0.094, 0.131, BRIGHT)
            for i, z in enumerate(row(12, 0.113)):
                box(
                    (0.113, -0.926, 1.853 + z),
                    (0.074 + 0.055 * (i % 3 == 0), 0.064, 0.023),
                    marine,
                )
        with at(rot=(0, 0, 0.862)):
            bezel((0, -1.028, 2.399), 0.191, F, marine)
        for s in sides:
            with face_plate((0.927 * s, 0, 2.456), (s, 0, 0)):
                ring(O, 0.143, 0.029, BRIGHT, Y, n=14, k=6)
                disk((0, 0, 0.139), 0.068, 0.148, cobalt)
    p = (0, 2.152, 3.414)
    cyl(p, 0.066, 0.577, BRIGHT, X)
    with part("Hatch", p):
        lathe(
            (0, 1.72, 3.414),
            [
                (0.381, 0.002),
                (0.454, 0.003),
                (0.486, 0.024),
                (0.484, 0.079),
                (0.433, 0.127),
                (0.291, 0.139),
            ],
            cobalt,
            n=28,
        )
        ring((0, 1.72, 3.533), 0.418, 0.017, BRIGHT, n=28, k=6)
        arc((0, 1.72, 3.543), 0.136, 0.037, bisque)
        for s in sides:
            cyl((s * 0.189, 2.152, 3.414), 0.087, 0.076, cobalt, X)
    motor("Hatch", "x", [-90, 0])
    churn((-1.163, 0.391, 0.918))
    # Bent double-hose union to wash head and an independent drain at the near rail.
    p = (1.028, 1.711, 1.804)
    cyl((0.914, 1.711, 1.804), 0.141, 0.336, BRIGHT, X)
    tube(
        bez([p, (1.521, 1.711, 1.804), (1.426, 0.854, 1.626), (1.32, 0.82, 1.903)], 12)
        + bez(
            [(1.291, 0.651, 2.248), (1.26, -0.061, 2.678), (1.226, -0.307, 1.351)], 11
        ),
        0.062,
        marine,
        n=9,
    )
    cyl((1.225, -0.307, 1.287), 0.089, 0.204, BRIGHT)
    cyl((1.227, -0.307, 1.146), 0.054, 0.125, HONEY)
    stick((1.546, -0.307, 1.161), (1.227, -0.307, 1.16), 0.04, marine)
    tube(
        bez(
            [
                (0, 0.851, 1.186),
                (0, 0.606, 1.186),
                (0, 0.694, 1.091),
                (0, 0.694, 0.978),
            ],
            8,
        ),
        0.056,
        BRIGHT,
    )
    handwheel12((0.132, 0.697, 1.164), 0.085, X, TOMATO)
    stick((0, 0.697, 1.164), (0.132, 0.697, 1.164), 0.026, marine)


def lumber():
    edit(
        "Detailed a four-roller bed in rough-sawn pine with cast saddles. Cut a true 2.4 m rule in the apron and carried the mill mark onto the out-riggers."
    )
    edit(
        "Fold the opposed serrated dogs away from a full timber bundle before transferring to the logging rig. Park the long truck at Rig."
    )
    smoke = "M363c41"
    inkwood = "B59372b"
    sage = "1a716c"
    tealsteel = "M538c89"
    clamp = "e35522"
    socket("Cargo", (0, 0, DECK))
    solid((0, 0, 0.401), (2.879, 3.404, 0.802))
    for s in sides:
        x = 0.802 * s
        for y in row(3, 1.389):
            press(
                (s * 1.141, y, 0),
                [
                    (0, 0.926, 0.572, 0.065),
                    (0.137, 0.897, 0.561, 0.067),
                    (0.204, 0.794, 0.473, 0.056),
                ],
                ROCK,
                n=2,
            )
            box((x, y, 0.212), (0.437, 0.394, 0.119), inkwood, 0.017)
        for t in sides:
            # Separate cheeks brace each upright. Toe and end grain in the round.
            y = t * 0.993
            box((1.252 * s, y, 0.334), (0.484, 0.679, 0.293), OAK, 0.029)
            beam((0.871 * s, y, 0.354), (1.189 * s, y, 1.814), 0.194, ASH, 0.014)
            beam((1.47 * s, y, 0.412), (1.023 * s, y, 1.242), 0.144, CEDAR, 0.016)
            with at((1.162 * s, y, 1.669), (0, 0.213 * s, 0)):
                box(O, (0.224, 0.243, 0.291), sage, 0.018)
                box((0, 0, 0.149), (0.186, 0.201, 0.022), ASH, 0.007)
                for i in [-1, 1]:
                    bolt((0, i * 0.124, 0.038), 0.047, (0, i, 0), BRIGHT)
            with face_plate((s * 1.535, y, 0.433), (s, 0, 0)):
                box(O, (0.481, 0.119, 0.208), smoke, 0.015)
                for x0 in [-0.177, 0.177]:
                    bolt((x0, -0.067, 0), 0.038, c=HONEY)
                for k in range(3):
                    poly(
                        [
                            (-0.112, 0.019 * k - 0.028),
                            (0.0, 0.019 * k + 0.059),
                            (0.112, 0.019 * k - 0.028),
                            (0.057, 0.019 * k - 0.028),
                            (0.0, 0.019 * k + 0.008),
                            (-0.057, 0.019 * k - 0.028),
                        ],
                        0.061,
                        0.006,
                        HONEY,
                        F,
                    )
            solid((s * 1.05, y, 1.174), (0.284, 0.198, 1.012))
        box((x, 0, 0.329), (0.312, 3.557, 0.272), inkwood, 0.023)
        box((s * 1.346, 0, 0.244), (0.273, 3.396, 0.193), OAK, 0.019)
        for t in sides:
            box((s * 1.353, 1.501 * t, 0.356), (0.378, 0.317, 0.338), CEDAR, 0.019)
        key = "DogLeft" if s < 0 else "DogRight"
        p = (s * 0.921, 0, 0.612)
        for t in sides:
            box((s * 0.928, 0.238 * t, 0.484), (0.294, 0.158, 0.297), sage, 0.019)
            bearing12(
                (s * 0.921, 0.233 * t, 0.612), 0.149, 0.138, tealsteel, Y, 0.571, n=14
            )
        with part(key, p):
            cyl(p, 0.081, 0.668, smoke, Y)
            for t in sides:
                bolt((s * 0.921, t * 0.334, 0.612), 0.065, (0, t, 0), BRIGHT)
            cyl(p, 0.137, 0.302, clamp, Y)
            beam(p, (s * 1.032, 0, 1.286), (0.141, 0.16), clamp, 0.026)
            box((0.949 * s, 0, 1.304), (0.263, 0.236, 0.119), smoke, 0.014)
            for y in row(4, 0.052):
                stick(
                    (0.829 * s, y, 1.309),
                    (0.775 * s, y, 1.309),
                    0.026,
                    BRIGHT,
                    0.006,
                    n=6,
                )
            solid((s * 1.0, 0, 0.96), (0.17, 0.16, 0.728))
        motor(key, "z", [-56, 0] if s > 0 else [0, 56])
    for j, y in enumerate(row(4, 0.951)):
        box((0, y, 0.488), (3.201, 0.238, 0.209), OAK, 0.019)
        with part("Roll" + str(j), (0, y, 0.721)):
            cyl((0, y, 0.721), 0.142, 1.644, EDGE, X, 0.013, n=18)
            cyl((0, y, 0.721), 0.077, 1.999, smoke, X, n=12)
            for s in sides:
                cyl((s * 0.967, y, 0.721), 0.097, 0.069, HONEY, X, n=8)
                box((s * 1.004, y, 0.721), (0.009, 0.133, 0.024), clamp, 0.003)
                cyl((s * 0.714, y, 0.721), 0.141, 0.047, smoke, X, b=0.005, n=18)
                bolt((1.009 * s, y, 0.721), 0.037, (s, 0, 0), smoke)
        motor("Roll" + str(j), "x", curve=[(0, 0), (0.529, 0), (1, 420)])
        for s in sides:
            box((0.86 * s, y, 0.608), (0.148, 0.359, 0.147), sage, 0.018)
            bearing12((0.881 * s, y, 0.721), 0.167, 0.119, sage, X, 0.493, n=18)
    # Mill rule. Alternating 5 and 10 cm graduations, numbers at the full metre marks.
    box((0, -1.689, 0.49), (3.209, 0.175, 0.249), CEDAR, 0.021)
    art = Print(BUTTER, 704, 68)
    for i in range(49):
        u = 50 + (i - 24) * 1.926
        h = 42 if i % 2 == 0 else 19
        art.rect(inkwood, u, 71 if i % 2 == 0 else 82.5, 0.49, h)
        if i % 4 == 0:
            art.text(
                TOMATO if i == 24 else inkwood,
                str(abs(i - 24) * 5),
                u,
                27,
                3.5 if i != 24 else 1.43,
                24,
                1.54,
            )
    print_tag((0, -1.804, 0.473), 2.596, 0.209, BRONZE, 0.049, r=0.021)
    for s in sides:
        bolt((s * 1.441, -1.779, 0.486), 0.066, c=BRIGHT)
    bump((0, 1.577, 0.476), 1.392, 0.161, HONEY, Y, 8)


def post():
    edit(
        "Built an airmail carousel with string-tied packets and separated address labels, raised envelope seal and two-sided postmark."
    )
    edit(
        "Recessed the scanner pair into winged stanchions. A carriage reads the parcel under the arch while the four positions index."
    )
    postblue = "1c4972"
    lapis = "J2e6799"
    rib = "74a8c2"
    striped = "cf3d3b"
    malt = "ecba73"
    cotton = "F804321"
    with at((0, 0.216, 0)):
        lathe(
            O,
            [
                (1.447, 0),
                (1.536, 0.067),
                (1.536, 0.16),
                (1.469, 0.222),
                (1.469, 0.551),
                (1.672, 0.602),
                (1.728, 0.644),
                (1.727, 0.711),
                (1.66, 0.752),
            ],
            postblue,
            n=48,
        )
        for z, r in [(0.176, 1.534), (0.608, 1.667), (0.689, 1.717)]:
            ring((0, 0, z), r, 0.029, BRIGHT, n=48, k=6)
        for i in range(16):
            a = i * T / 16
            with at(rot=(0, 0, a)):
                box((0, -1.466, 0.377), (0.358, 0.042, 0.222), lapis, 0.021)
                for s in sides:
                    bolt((s * 0.141, -1.487, 0.377), 0.026, c=HONEY)
        with part("Sorter", (0, 0, 0.768)):
            socket("Cargo", (0, -0.686, DECK))
            cyl((0, 0, 0.806), 1.704, 0.114, "236d79", n=48, b=0.028)
            for i in range(24):
                with at(rot=(0, 0, i * T / 24)):
                    box(
                        (0, -1.598, 0.864),
                        (0.226, 0.072, 0.008),
                        gold if i % 6 == 0 else BUTTER,
                        0.003,
                    )
                    if i % 6 == 0:
                        poly(
                            [(-0.087, -1.48), (0, -1.551), (0.087, -1.48)],
                            0.865,
                            0.006,
                            gold,
                        )
            for j, (x, y, w, d, h) in enumerate(
                [
                    (-1.096, 0.433, 0.544, 0.46, 0.412),
                    (-0.442, 1.024, 0.496, 0.413, 0.484),
                    (0.316, 0.983, 0.786, 0.444, 0.397),
                    (0.971, 0.646, 0.479, 0.489, 0.729),
                ]
            ):
                with at((x, y, 0.863 + h * 0.5), (0, 0, 0.117 * j - 0.215)):
                    paper = [BUTTER, malt, "b86a3c", cream][j]
                    box(O, (w, d, h), paper, 0.019)
                    box(
                        (0, 0, 0.377 * h),
                        (w + 0.011, d + 0.013, 0.087),
                        tone(paper, 0.926),
                        0.012,
                    )
                    box(O, (w + 0.018, 0.024, h + 0.009), cotton, 0.004)
                    box(O, (0.037, d + 0.022, h + 0.021), cotton, 0.005)
                    with at(
                        (-0.226 * w, -0.241 * d, h * 0.5 + 0.007), (0, 0, 0.036 * j)
                    ):
                        box(O, (0.166, 0.115, 0.014), white, 0.004)
                        for z in row(3, 0.028):
                            box((-0.021, z, 0.008), (0.074, 0.008, 0.003), postblue, 0)
                        box((0.052, 0.013, 0.008), (0.041, 0.051, 0.003), striped, 0)
                    ribbons((0, 0, h * 0.5 + 0.035), scale=0.301, swatch=cotton, tail=0)
        motor(
            "Sorter", "y", curve=[(0, 0), (0.29, 0), (0.61, 90), (0.73, 90), (1, 180)]
        )
        solid((0, 0, 0.427), (2.418, 2.42, 0.854))
    for s in sides:
        x = 1.951 * s
        packer((x, 0.082, 0), 0.536, 0.736, 0.201, postblue, rib)
        box((x, 0.082, 1.517), (0.364, 0.479, 2.801), lapis, 0.044, k=2)
        solid((x, 0.082, 1.495), (0.378, 0.524, 2.944))
        flat_panel((x, -0.17, 1.831), 0.249, 0.871, 0.084, 0.095, postblue)
        for j, z in enumerate(row(3, 0.211)):
            lens(
                (x, -0.225, 1.831 + z),
                0.084,
                ["A76f6af", GLOW, "Xff4931"][j],
                rim0=DARK,
            )
        for y in [-0.166, 0.329]:
            for i in range(3):
                box(
                    (x, y, 0.511 + i * 0.193),
                    (0.303, 0.041, 0.101),
                    [sugar, striped, sugar][i],
                    0.011,
                    (0, -0.248, 0),
                )
        for u in [-1, 1]:
            with face_plate((x + 0.194 * u, 0.088, 1.778), (u, 0, 0)):
                flat_panel(O, 0.315, 0.651, 0.056, 0.086, postblue)
                if u == s:
                    ribs((0, -0.036, 0), 7, 0.073, 0.212, 0.043, rib)
                else:
                    flat_panel((0, -0.033, 0), 0.169, 0.523, 0.023, 0.065, "Xff392e")
    keypad((1.951, -0.231, 1.091), striped, True)
    # Gull-wing crest, enamel air-mail stripes and a carriage with a bank of lenses.
    flat_panel((0, 0.082, 2.94), 4.364, 0.644, 0.573, 0.151, postblue)
    flat_panel((0, 0.079, 2.957), 4.338, 0.53, 0.619, 0.131, lapis)
    box((0, 0.082, 2.539), (3.54, 0.221, 0.157), BRIGHT, 0.044)
    solid((0, 0.086, 2.952), (4.307, 0.616, 0.583))
    for t in sides:
        with face_plate((0, 0.08 + t * 0.397, 2.954), (0, t, 0)):
            for s in sides:
                for j in range(5):
                    box(
                        (s * (0.891 + 0.245 * j), 0.081, 0),
                        (0.136, 0.042, 0.376),
                        striped if j % 2 else sugar,
                        0.009,
                        (0, 0.247, 0),
                    )
            flat_panel(O, 1.392, 0.829, 0.151, 0.068, sugar)
            for u in sides:
                beam(
                    (0.627 * u, -0.084, 0.331),
                    (0, -0.084, -0.123),
                    0.058,
                    striped,
                    0.007,
                )
                beam(
                    (0.623 * u, -0.081, -0.364),
                    (0.207 * u, -0.081, 0.003),
                    0.022,
                    "d4ada5",
                    0.004,
                )
            disk((0, -0.105, -0.092), 0.092, 0.042, HONEY)
            for j in range(3):
                box(
                    (0, -0.097, -0.22 - 0.038 * j),
                    (0.366 - 0.043 * j, 0.029, 0.011),
                    postblue,
                    0.003,
                )
    with part("Reader", (-0.741, 0.082, 2.489)):
        flat_panel((-0.741, 0.082, 2.462), 0.353, 0.241, 0.363, 0.047, postblue)
        for y in row(3, 0.086):
            cyl((-0.741, 0.082 + y, 2.332), 0.037, 0.069, "Xff3829", Z, n=8)
        lens((-0.741, -0.107, 2.448), 0.074, GLOW)
    motor(
        "Reader", "x", [0, 1.482], "slide", [(0, 0), (0.153, 1.482), (0.29, 0), (1, 0)]
    )


STATIONS = [miette, ranger, aquarium, orchard, dairy, lumber, post]
