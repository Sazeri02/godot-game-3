"""Route mascots, livestock, wildlife and animal deliveries."""

from wildlife import *

GROUPS = []
group = group_into(GROUPS)


def gingham(p, w, d, h, b=0.14):
    """Quilt the curved pillow faces in local coordinates. Piping meets each edge."""
    with at(p):
        if not refined():
            box(O, (w, d, h), red)
            return
        half = (w / 2, d / 2, h / 2)
        counts = (16, 18, 4)

        def warp(q):
            v = V([half[j] * a for j, a in enumerate(q)])
            inner = V([max(b - half[j], min(half[j] - b, a)) for j, a in enumerate(v)])
            n = (v - inner).normalized()
            p = inner + b * n
            p.z += 0.021 * q[2] * (1 - q[0] ** 2) * (1 - q[1] ** 2)
            return p, n

        for axis in range(3):
            j, k = (axis + 1) % 3, (axis + 2) % 3
            for s in sides:
                for u in range(counts[j]):
                    for v in range(counts[k]):
                        pts = []
                        norms = []
                        for a, t in [(0, 0), (1, 0), (1, 1), (0, 1)]:
                            q = [s] * 3
                            q[j] = (u + a) * 2 / counts[j] - 1
                            q[k] = (v + t) * 2 / counts[k] - 1
                            pt, n = warp(q)
                            pts.append(pt)
                            norms.append(n)
                        col = (
                            (cherry, "ef9391", wool)[u % 2 + v % 2]
                            if detail(
                                "Woven two-color gingham wrapping every curved cushion face"
                            )
                            else red
                        )
                        mesh(
                            pts, [(0, 1, 2, 3) if s == 1 else (3, 2, 1, 0)], col, norms
                        )
        if detail("Pillow piping with stitched leather cargo straps"):
            pts = []
            for j in range(4):
                for u in range(16):
                    a = (u - 8) / 8
                    pts.append(warp([(a, -1), (1, a), (-a, 1), (-1, -a)][j] + (0,))[0])
            tube(pts, 0.012, wine, 6, True)
            for s in sides:
                x = 0.522 * s
                box((x, 0, 0.5 * h + 0.005), (0.09, d - 0.18, 0.025), orange)
                for t in sides:
                    with at((x, t * (d * 0.5 + 0.005), 0), (0, 0, 0 if t < 0 else P)):
                        box(O, (0.091, 0.038, h * 0.712), orange)
                        for v in sides:
                            for j in range(5):
                                u = P / 2 * (j + 0.5) / 5
                                box(
                                    (
                                        0,
                                        0.138 - 0.151 * cos(u),
                                        v * (h / 2 - 0.139 + 0.151 * sin(u)),
                                    ),
                                    (0.091, 0.029, 0.055),
                                    orange,
                                    0.009,
                                    (-v * u, 0, 0),
                                )
                            box(
                                (0.069 * v, -0.021, -0.011),
                                (0.032, 0.055, 0.171),
                                brass,
                            )
                            box(
                                (0, -0.023, -0.011 + 0.069 * v),
                                (0.141, 0.056, 0.029),
                                gilt,
                            )
                        box((0, -0.048, -0.008), (0.123, 0.022, 0.06), bark)


def snooze():
    # Sized for a rear-facing load in 0001. Keep shoulder motion separate from paws.
    gingham((0, 0, 0.197), 1.489, 1.599, 0.389)
    c = "935032"
    light = "ab6340"
    with part("Breathing", (0, 0.12, 0.372)):
        plush(
            (-0.053, 0.217, 0.743),
            (0.621, 0.631, 0.497),
            c,
            (-0.092, 0, 0),
            q=0.862,
            bottom=0.091,
            n=28,
        )
        plush(
            (0.023, -0.202, 0.704),
            (0.567, 0.528, 0.419),
            fur,
            (0.137, 0, 0),
            q=0.864,
            n=28,
        )
        ell((-0.214, 0.766, 0.799), 0.138, light, n=16)
        for t in sides:
            ell(
                (t * 0.437, 0.328, 0.576),
                (0.183, 0.294, 0.16),
                fur,
                (0, 0, 0.172 * t),
                n=18,
            )
        with head(
            (0.077, -0.489, 0.821), (-0.174, 0.206, 0.199), (0.045, -0.265, 0.726)
        ):
            plush(O, (0.393, 0.349, 0.323), light, q=0.866, bottom=0.141, n=32)
            ears((0, 0.008, 0.194), 0.246, 0.196, c, nut, 0.778, "round")
            plush(
                (0.005, -0.317, -0.063), (0.21, 0.118, 0.151), "edbc85", q=0.923, n=24
            )
            plush(
                (0.003, -0.428, -0.011),
                (0.097, 0.055, 0.066),
                choc,
                q=0.795,
                bottom=-0.21,
                n=18,
            )
            for t in sides:
                # Closed lashes follow the curvature of the temple.
                with at((t * 0.166, -0.312, 0.096), (0, 0, 0.424 * t)):
                    curl(
                        [
                            (-0.068, 0.009, 0.022),
                            (-0.053, -0.013, -0.039),
                            (0.038, -0.013, -0.043),
                            (0.067, 0.008, 0.014),
                        ],
                        0.011,
                        eye,
                        11,
                    )
            if detail("Closed smiling muzzle, brow arcs and soft ear centers"):
                curl(
                    [
                        (-0.071, -0.423, -0.098),
                        (-0.044, -0.437, -0.141),
                        (0.027, -0.433, -0.159),
                        (0.069, -0.416, -0.09),
                    ],
                    0.008,
                    truffle,
                )
                ell((-0.027, -0.479, 0.011), (0.028, 0.009, 0.012), nut, n=10)
                for t in sides:
                    with at((0.163 * t, -0.278, 0.169), (0, 0, 0.412 * t)):
                        ell(
                            (0, 0, 0), (0.054, 0.013, 0.013), c, (0, 0.135 * t, 0), n=12
                        )
    for t in sides:
        with part("Paw_L" if t < 0 else "Paw_R", (0.437 * t, -0.24, 0.681)):
            p = (0.247 * t + 0.024, -0.678, 0.522)
            limb(
                (0.409 * t, -0.278, 0.688),
                p,
                0.167,
                0.135,
                fur,
                (t * 0.246, -0.166, 0.054),
                18,
            )
            ell(p, (0.176, 0.162, 0.152), fur, (0, 0, -t * 0.291), n=18)
            if detail("Soft toes with short curved fur seams"):
                for dx in (-0.043, 0.049):
                    with at(p, (0, 0, -t * 0.187)):
                        curl(
                            [
                                (dx, -0.107, 0.097),
                                (dx, -0.166, 0.063),
                                (dx, -0.173, -0.011),
                                (dx, -0.124, -0.087),
                            ],
                            0.006,
                            nut,
                            9,
                            6,
                        )
    note(
        placement="Face the tailgate by turning 180 degrees around Godot Y on Mount_Deck.",
        fit="0001",
    )


@group("mascots", "buttercup_sheep sleeping_bear")
def mascots(i, name):
    if i == 0:
        feet(0.196, 0.337, 0.471, 0.069, soot, hoof, "cleft", 0.044)
        fuzzy((0, 0.043, 0.611), (0.356, 0.54, 0.362), wool, n=11, m=5)
        ell((0, 0.576, 0.642), (0.116, 0.161, 0.127), flax, (0.287, 0, 0))
        with head((0.017, -0.468, 0.778), (-0.095, -0.054, 0.351), (0, -0.297, 0.696)):
            plush(
                (0, -0.054, -0.026),
                (0.206, 0.201, 0.233),
                soot,
                q=0.913,
                bottom=0.146,
                n=20,
            )
            ears((0, 0, 0.083), 0.147, 0.264, soot, "87594d", 1.889, "petal", 0.172)
            plush(
                (0, -0.208, -0.102),
                (0.152, 0.137, 0.136),
                tone(soot, 1.229),
                q=0.836,
                n=20,
            )
            eyes((0, -0.224, 0.07), 0.065, 0.032, truffle, 2.171, 0.42)
            if detail("Curled cream forelock, nostrils and fine mouth crease"):
                hair((0, -0.053, 0.18), 0.15, flax, 4)
                for t in sides:
                    ell(
                        (0.054 * t, -0.334, -0.086),
                        (0.018, 0.011, 0.023),
                        truffle,
                        (0, t * 0.455, 0),
                    )
                smile((0.011, -0.329, -0.152), 0.039)
    else:
        snooze()


def horse_legs(high, coat, kind="horse"):
    """Sloping pastern, hock on a hind leg, forward fetlock on a foreleg."""
    for s in sides:
        for t in sides:
            key = ("Front" if t < 0 else "Back") + ("_L" if s < 0 else "_R")
            x = 0.247 * s
            y = 0.512 * t
            with part(key, (x, y, high)):
                with at((x, y, 0)):
                    knee = (0, -0.149 if t > 0 else -0.037, 0.806)
                    hock = (0, 0.149 if t > 0 else 0.003, 0.47)
                    limb(
                        (0, 0, high),
                        knee,
                        0.198 if t > 0 else 0.151,
                        0.11,
                        coat,
                        (0, 0.118 * t, 0),
                    )
                    limb(knee, hock, 0.11, 0.067, coat)
                    for a, b in [
                        (hock, (0, 0.04, 0.253)),
                        ((0, 0.04, 0.253), (0, -0.028, 0.126)),
                    ]:
                        capsule(a, b, 0.061, wool if a[2] < 0.3 else coat, 0.062, 10)
                    ell(
                        (0, -0.053, 0.099),
                        (0.091, 0.131, 0.092),
                        hoof,
                        (-0.24, 0, 0),
                        q=0.61,
                    )
                    if detail("Heel wall, coronet and lower pastern"):
                        cyl((0, -0.076, 0.033), 0.093, 0.042, truffle)
                        if kind == "zebra":
                            for j in range(3):
                                a = (j + 0.5) / 3
                                v = V(knee).lerp(V(hock), a)
                                cyl(
                                    v,
                                    0.117 - 0.041 * a,
                                    0.048,
                                    coal,
                                    V(hock) - V(knee),
                                    b=0.009,
                                    n=12,
                                )
                            cyl(
                                (0, 0.037, 0.326),
                                0.069,
                                0.042,
                                coal,
                                V(hock) - V((0, 0.04, 0.253)),
                                n=10,
                            )
                    socket("Foot_" + key, (0, -0.057, 0))


def pony(kind):
    donkey = kind == "donkey"
    stripe = kind == "zebra"
    body = stone if donkey else white if stripe else fur
    mane = soot if donkey else ink if stripe else nut
    mark = cream if not stripe else soot
    with at(scale=0.823 if donkey else 0.943 if stripe else 1):
        horse_legs(1.153, body, kind)
        p = (0, 0.041, 1.159)
        r = (0.391, 0.849, 0.397)
        ell(p, r, body, n=24)
        limb(
            (0, -0.476, 1.216),
            (0, -0.787, 1.753),
            0.283,
            0.207,
            body,
            (0, -0.084, 0),
            18,
        )
        if stripe:
            for s in sides:
                for j in range(-4, 5):
                    a = j * 0.292
                    coat_patch(
                        p,
                        r,
                        (s * cos(a), sin(a), 0),
                        0.069 + 0.024 * cos(j),
                        1.247,
                        ink,
                        0.041,
                        j,
                    )
            for j in range(5):
                a = 0.17 + 0.161 * j
                cyl(
                    (0, -0.476 - 0.311 * a - 0.168 * a * (1 - a), 1.216 + 0.537 * a),
                    (0.301 - 0.079 * a),
                    0.052,
                    ink,
                    (0, -0.479 + 0.336 * a, 0.537),
                    b=0.009,
                    n=18,
                )
            tail_switch((0, 0.781, 1.239), 0.921, white, ink)
        else:
            with part("Tail", (0, 0.737, 1.29)):
                if donkey:
                    tube(
                        [
                            (0, 0.722, 1.263),
                            (0, 0.908, 1.141),
                            (0.149, 1.002, 0.729),
                            (0.139, 1.113, 0.412),
                        ],
                        [0.049, 0.04, 0.037, 0.038],
                        stone,
                    )
                    ell((0.126, 1.121, 0.394), (0.084, 0.112, 0.161), mane)
                else:
                    tube(
                        [
                            (0, 0.73, 1.274),
                            (0.077, 1.02, 1.151),
                            (0.142, 1.199, 0.774),
                            (0.114, 1.311, 0.331),
                        ],
                        [0.082, 0.167, 0.154, 0.047],
                        mane,
                        14,
                    )
                    if detail("Comb-cut tail locks and colored binding"):
                        for j in sides:
                            curl(
                                [
                                    (0.014, 0.857, 1.217),
                                    (0.141 * j, 1.068, 1.138),
                                    (0.114 + 0.171 * j, 1.273, 0.617),
                                    (0.153 + j * 0.079, 1.431, 0.383),
                                ],
                                0.048,
                                choc,
                            )
                        ring((0.067, 0.98, 1.168), 0.154, 0.03, red, Y)
        with head((0, -0.86, 1.787), (-0.072, -0.039, 0.284), (0, -0.71, 1.637)):
            plush((0, -0.04, 0.008), (0.253, 0.249, 0.236), body, n=18)
            plush((0, -0.204, -0.081), (0.19, 0.26, 0.192), body, (0.227, 0, 0), n=20)
            ears(
                (0, 0.039, 0.147),
                0.128,
                0.398 if donkey else 0.197,
                body,
                earpink,
                0.346 if donkey else 0.421,
                "petal",
            )
            animal_mouth((0, -0.391, -0.159), 0.194 if donkey else 0.211, mark, hoof)
            eyes((0, -0.187, 0.046), 0.168, 0.044, eye, 1.317)
            if detail("Forelock, center blaze and nostril markings"):
                if not stripe:
                    ell(
                        (0, -0.271, 0.019), (0.057, 0.136, 0.179), white, (-0.722, 0, 0)
                    )
                hair((0.024, -0.124, 0.221), 0.142, mane, 3)
                if donkey:
                    for t in sides:
                        ell(
                            (0.161 * t, -0.139, 0.142),
                            (0.071, 0.028, 0.016),
                            soot,
                            (0, 0.138 * t, 0),
                        )
        for j in range(7):
            a = j / 6
            ell(
                (0.019, -0.682 + a * 0.415, 1.873 - 0.358 * a),
                (0.109, 0.078, 0.203 if stripe else 0.164),
                mane,
                (0.29, 0, 0),
                n=10,
            )
        if detail("Crest strands and leather saddle pad"):
            if donkey:
                box((0, 0.103, 1.494), (0.662, 0.496, 0.134), teal, 0.064, k=2)
                for t in sides:
                    with at(
                        (0.479 * t, 0.101, 1.091), (0, -0.133 * t, 0), (0.741, 1.067, 1)
                    ):
                        basket(O, 0.246, 0.36, honey, False)
                        socket("Pannier_L" if t < 0 else "Pannier_R", (0, 0, 0.099))
                    for z in row(2, 0.243):
                        tube(
                            [
                                (0, z + 0.097, 1.578),
                                (0.287 * t, z + 0.097, 1.528),
                                (0.493 * t, z + 0.097, 1.399),
                            ],
                            0.032,
                            nut,
                        )
            if not stripe and not donkey:
                ell((0, 0.137, 1.517), (0.411, 0.317, 0.081), cherry, q=0.655)
                for t in sides:
                    ell(
                        (t * 0.359, 0.128, 1.306),
                        (0.071, 0.299, 0.169),
                        wine,
                        (0, t * -0.207, 0),
                    )
                    box((t * 0.414, 0.081, 1.216), (0.043, 0.071, 0.44), umber)
                    ring((t * 0.419, 0.083, 1.011), 0.088, 0.022, steel, X)
                socket("Saddle", (0, 0.148, 1.611))
            for t in sides:
                ell(
                    (0.076 * t, -0.559, 1.756),
                    (0.064, 0.166, 0.141),
                    mane,
                    (0.151, 0, t * 0.217),
                )


def duckling(goose=False):
    c = wool if goose else "bc743e"
    with at(scale=1.397 if goose else 1):
        bird_legs(0.077, 0.277, 0.026, orange)
        for s in sides:
            ell((s * 0.077, -0.043, 0.024), (0.079, 0.11, 0.023), gold, q=0.641)
        plush((0, 0.039, 0.243), (0.183, 0.27, 0.183), c, n=18)
        for t in sides:
            wing((0.153 * t, 0.021, 0.267), t, 0.231, c if goose else wood, wool)
        ell((0, 0.246, 0.339), (0.091, 0.169, 0.066), c, (0.376, 0, 0))
        h = 0.773 if goose else 0.502
        tube(
            [
                (0, -0.076, 0.31),
                (0, -0.135, 0.389),
                (0, -0.143, h - 0.135),
                (0, -0.111, h - 0.048),
            ],
            [0.116, 0.079, 0.065, 0.089],
            wool if goose else green,
            14,
        )
        with head((0, -0.129, h), (0.044, -0.127, 0.214)):
            plush(O, (0.13, 0.144, 0.123), c if goose else green, n=18)
            ell((0, -0.152, -0.037), (0.091, 0.135, 0.041), orange, q=0.721)
            eyes((0, -0.108, 0.014), 0.081, 0.023)
            if detail("Upper bill ridge, nostrils, white tail and lower lip"):
                ell((0, -0.181, -0.071), (0.086, 0.103, 0.022), honey, q=0.822)
                for s in sides:
                    ell((s * 0.031, -0.191, 0.003), (0.009, 0.013, 0.006), umber, n=8)
                if goose:
                    ell((0, -0.122, 0.019), (0.041, 0.053, 0.041), orange)
                else:
                    ell((0, -0.183, -0.028), (0.071, 0.089, 0.038), gold)


@group(
    "farmyard",
    "daisy_cow piglet hen mountain_goat chestnut_pony pack_donkey mallard goose garden_rabbit",
)
def farm(i, name):
    if i == 0:
        feet(0.313, 0.497, 0.921, 0.113, wool, hoof, "cleft", 0.032)
        p, r = (0, 0.028, 0.897), (0.468, 0.830, 0.461)
        ell(p, r, wool, n=32)
        for t in sides:
            coat_patch(p, r, (t, 0.634 * t, 0.187), 0.489, 0.867, soot, 0.217, t)
            coat_patch(p, r, (t, -0.773 * t, 0.481), 0.324, 0.418, soot, 0.19, t + 2)
        ell((0, 0.284, 0.538), (0.237, 0.274, 0.142), blush)
        tail_switch((0, 0.799, 1.041), 0.782, flax, soot)
        plush((0, -0.545, 1.064), (0.315, 0.342, 0.356), wool, (0.213, 0, 0))
        bell_collar((0, -0.665, 0.962), 0.319, 0.303)
        with head((0, -0.816, 1.174), (-0.078, 0.086, 0.349)):
            plush(O, (0.337, 0.293, 0.351), wool, q=0.825, n=20)
            ell((0.142, -0.221, 0.071), (0.157, 0.102, 0.171), soot)
            for s in sides:
                tube(
                    [
                        (0.192 * s, 0, 0.228),
                        (0.294 * s, 0, 0.334),
                        (0.321 * s, 0.081, 0.501),
                    ],
                    [0.088, 0.059, 0.009],
                    cream,
                )
            ears((0, -0.023, 0.176), 0.244, 0.343, soot, rose, 1.629)
            eyes((0, -0.283, 0.056), 0.148, 0.049, truffle, 1.501)
            animal_mouth((0, -0.262, -0.16), 0.307, blush, wine)
            if detail("Forelock, udder and ear tag"):
                hair((-0.033, -0.156, 0.297), 0.143, soot, 3)
                box(
                    (0.481, -0.092, 0.104),
                    (0.11, 0.038, 0.121),
                    gold,
                    0.017,
                    (0, -0.113, 0),
                )
        if detail("Pink udder teats and tail switch"):
            for s in sides:
                for t in sides:
                    ell(
                        (0.113 * s, 0.298 + 0.113 * t, 0.411),
                        (0.036, 0.036, 0.083),
                        rosy,
                        n=10,
                    )
    if i == 1:
        feet(0.138, 0.181, 0.248, 0.059, rosy, nut, "cleft")
        plush((0, 0.041, 0.302), (0.249, 0.341, 0.238), rosy, q=0.831, n=18)
        with head((0, -0.236, 0.382), (0.031, -0.103, 0.282)):
            plush(O, (0.226, 0.199, 0.209), pink, q=0.877, n=20)
            ears((0, 0, 0.129), 0.111, 0.147, pink, rose, 0.581, "point", 0.106)
            eyes((0, -0.171, 0.014), 0.117, 0.027)
            ell((0, -0.211, -0.049), (0.121, 0.056, 0.077), rosy, q=0.729)
            for t in sides:
                ell((t * 0.046, -0.263, -0.048), (0.018, 0.009, 0.027), wine)
            if detail("Cheeks, dimpled chin, freckles and corkscrew tail"):
                smile((0, -0.178, -0.121), 0.063, wine)
                for s in sides:
                    for x in row(3, 0.017):
                        ell(
                            ((0.152 + x) * s, -0.167 + x, -0.028 - 0.37 * abs(x)),
                            0.008,
                            rose,
                            n=7,
                        )
        with part("Tail", (0, 0.342, 0.386)):
            tube(
                [
                    (
                        0.041 * sin(j * 0.291),
                        0.317 + j * 0.003,
                        0.374 + 0.042 * cos(j * 0.291),
                    )
                    for j in range(38)
                ],
                0.014,
                pink,
            )
    if i == 2:
        bird_legs(0.064, 0.224, 0.018, gold)
        plush((0, 0.017, 0.266), (0.187, 0.227, 0.204), ginger, n=16)
        for s in sides:
            wing((0.146 * s, 0, 0.271), s, 0.204, fur, honey)
            for j in range(3):
                ell(
                    (s * 0.041, 0.191 + 0.049 * j, 0.463 - 0.051 * j),
                    (0.041, 0.077, 0.146),
                    soot if j < 2 else green,
                    (-0.244 - 0.41 * j, 0.076 * s, 0),
                )
        with head((0, -0.119, 0.481), (0.041, -0.059, 0.33)):
            plush(O, (0.138, 0.123, 0.153), honey)
            eyes((0, -0.101, 0.019), 0.071, 0.019)
            stick((0, -0.102, -0.011), (0, -0.215, -0.033), 0.058, gold, 0.004, n=7)
            if detail("Red comb, wattles and combed neck feathers"):
                for j in range(4):
                    ell(
                        (0, 0.042 * j - 0.074, 0.134 + 0.031 * sin(j)),
                        (0.037, 0.041, 0.063),
                        red,
                    )
                for s in sides:
                    ell((0.022 * s, -0.116, -0.085), (0.031, 0.03, 0.054), cherry)
    if i == 3:
        feet(0.146, 0.281, 0.534, 0.059, cream, hoof, "cleft", 0.071)
        plush((0, 0, 0.593), (0.249, 0.459, 0.236), flax, n=18)
        ell((0, 0.411, 0.711), (0.069, 0.17, 0.077), bark, (0.433, 0, 0))
        limb((0, -0.27, 0.681), (0, -0.396, 0.966), 0.173, 0.128, cream)
        bell_collar((0, -0.336, 0.811), 0.158, 0.163, teal)
        with head((0, -0.432, 0.972), (0.012, -0.134, 0.329)):
            plush(O, (0.209, 0.183, 0.206), flax, n=18)
            for t in sides:
                tube(
                    [
                        (0.092 * t, 0.012, 0.13),
                        (0.141 * t, 0.037, 0.317),
                        (0.179 * t, 0.166, 0.452),
                        (0.192 * t, 0.262, 0.469),
                    ],
                    [0.084, 0.071, 0.039, 0.009],
                    bark,
                )
            ears((0, 0, 0.068), 0.151, 0.222, honey, earpink, 1.335)
            eyes((0, -0.141, 0.039), 0.119, 0.033, soot, 1.244)
            animal_mouth((0, -0.169, -0.077), 0.144, cream)
            if detail("Ridged horns, forked beard and forehead tuft"):
                for t in sides:
                    ell(
                        (0.052 * t, -0.169, -0.213),
                        (0.057, 0.059, 0.153),
                        cream,
                        (0.157, -0.183 * t, 0),
                    )
                    for z in row(3, 0.063):
                        ring(
                            (0.129 * t + z * t * 0.276, 0.046 + 0.46 * z, 0.271 + z),
                            0.071 - 0.057 * z,
                            0.012,
                            wood,
                        )
                hair((0, -0.071, 0.178), 0.083, white)
    if i in (4, 5):
        pony("horse" if i == 4 else "donkey")
    if i in (6, 7):
        duckling(i == 7)
    if i == 8:
        plush((0, 0.051, 0.179), (0.151, 0.178, 0.175), stone, n=18)
        ell((0, 0.031, 0.23), (0.119, 0.169, 0.133), flax)
        ell((0, 0.218, 0.206), 0.069, wool)
        for s in sides:
            ell((s * 0.104, 0.078, 0.124), (0.081, 0.109, 0.138), stone)
            ell((s * 0.106, -0.023, 0.036), (0.06, 0.123, 0.036), flax)
            ell(
                (s * 0.073, -0.079, 0.138),
                (0.039, 0.058, 0.089),
                cream,
                (-0.326, 0.183 * s, 0),
            )
        with head((0, -0.071, 0.333), (-0.086, 0.133, 0.326)):
            plush(O, (0.14, 0.133, 0.133), stone, n=18)
            ears((0, 0, 0.087), 0.061, 0.221, stone, pink, 0.23, "petal", -0.141)
            eyes((0, -0.109, 0.011), 0.081, 0.018)
            for s in sides:
                ell((0.031 * s, -0.126, -0.031), (0.049, 0.029, 0.041), white)
            if detail("Blush nose, mouth seam and paired whiskers"):
                button((0, -0.161, -0.015), 0.023, rosy)
                seam((0, -0.16, -0.032), 0.021)
                for s in sides:
                    for j in range(2):
                        stick(
                            (s * 0.047, -0.156, -0.031),
                            (s * 0.143, -0.181, -0.049 + j * 0.027),
                            0.002,
                            cream,
                            0.001,
                            6,
                        )


def antlers(moose):
    for s in sides:
        with at((s * 0.123, 0.016, 0.128), scale=(s, 1, 1)):
            if moose:
                tube(
                    [
                        (0, 0, 0.044),
                        (0.228, 0.081, 0.237),
                        (0.464, 0.141, 0.245),
                        (0.839, 0.291, 0.542),
                    ],
                    [0.054, 0.085, 0.126, 0.043],
                    wood,
                    11,
                )
                ell(
                    (0.582, 0.141, 0.392),
                    (0.36, 0.118, 0.202),
                    honey,
                    (0, -0.467, 0.161),
                    n=18,
                    q=0.667,
                )
                for j in range(5):
                    x = 0.361 + 0.124 * j
                    h = 0.398 + 0.061 * j
                    tube(
                        [
                            (x, 0.142, h - 0.099),
                            (x + 0.001, 0.118, h + 0.097),
                            (x + 0.018, 0.039, h + 0.237 - 0.122 * (j % 2)),
                        ],
                        [0.091, 0.069, 0.023],
                        honey,
                        n=10,
                    )
            else:
                tube(
                    [
                        (0, 0, 0),
                        (0.132, 0.036, 0.236),
                        (0.197, 0.164, 0.413),
                        (0.221, 0.296, 0.616),
                    ],
                    [0.051, 0.037, 0.026, 0.006],
                    nut,
                )
                tube(
                    [
                        (0.078, 0.014, 0.146),
                        (0.177, -0.098, 0.272),
                        (0.202, -0.172, 0.463),
                    ],
                    [0.035, 0.026, 0.008],
                    nut,
                )
                stick((0.196, 0.159, 0.421), (0.113, 0.131, 0.622), 0.029, nut, 0.007)
            if detail("Antler coronets, tine forks and pale tips"):
                ring((0.042, 0.018, 0.103), 0.052, 0.014, cream)
                if not moose:
                    stick(
                        (0.127, 0.048, 0.237), (0.357, 0.066, 0.437), 0.034, bark, 0.006
                    )


def stag(moose=False):
    c = nut if moose else fawn
    with at(scale=1.374 if moose else 1):
        feet(
            0.226,
            0.461,
            0.984,
            0.099 if moose else 0.069,
            fur if moose else fawn,
            hoof,
            "cleft",
            0.039,
            cream if not moose else None,
        )
        p, r = (0, 0.039, 1.056), (0.354, 0.744, 0.42 if moose else 0.307)
        ell(p, r, c, n=28)
        plush(
            (0, -0.474, 1.331),
            (0.274 if moose else 0.178, 0.236, 0.421),
            c,
            (0.46, 0, 0),
            n=18,
        )
        ell(
            (0, -0.614, 1.27),
            (0.122, 0.137, 0.33),
            fur if moose else flax,
            (0.403, 0, 0),
        )
        ell(
            (0, 0.687, 1.182),
            (0.11, 0.188, 0.089),
            fur if moose else white,
            (0.419, 0, 0),
        )
        if detail("Spotted flanks or shaggy mantle over the withers"):
            if moose:
                plush(
                    (0, -0.299, 1.31), (0.302, 0.431, 0.255), soot, (-0.29, 0, 0), n=18
                )
            else:
                for s in sides:
                    for j in range(13):
                        a = j * 0.179 - 1.044
                        coat_patch(
                            p,
                            r,
                            (s * cos(a), sin(a), 0.327 + 0.378 * (j % 2)),
                            0.048,
                            0.089,
                            ivory,
                            0.039,
                            s * j,
                        )
        with head((0, -0.709, 1.626), (-0.011, -0.091, 0.311), (0, -0.589, 1.515)):
            plush(O, (0.239, 0.219, 0.247), c, n=18)
            ears((0, 0.071, 0.083), 0.139, 0.323 if moose else 0.268, c, earpink, 1.153)
            antlers(moose)
            eyes(
                (0, -0.192 if moose else -0.17, 0.076 if moose else 0.032),
                0.141,
                0.037,
                truffle,
                1.441,
            )
            if moose:
                plush(
                    (0, -0.256, -0.092), (0.23, 0.274, 0.167), fur, (0.132, 0, 0), n=20
                )
                for s in sides:
                    ell((0.107 * s, -0.493, -0.131), (0.046, 0.043, 0.073), choc)
                if detail("Chin bell and moose beard"):
                    ell((0, -0.089, -0.339), (0.087, 0.109, 0.198), soot)
                    hair((0, -0.061, 0.214), 0.099, soot)
            else:
                plush((0, -0.217, -0.087), (0.149, 0.163, 0.119), cream, n=16)
                button((0, -0.368, -0.043), 0.071)
                seam((0, -0.377, -0.084), 0.069, depth=0.021)
                if detail("Pale brow marks and ear tips"):
                    for s in sides:
                        ell(
                            (s * 0.137, -0.157, 0.107),
                            (0.056, 0.02, 0.018),
                            ivory,
                            (0, s * 0.347, s * 0.472),
                        )


def woodland_mask(kind):
    fox = kind == "fox"
    wolf = kind == "wolf"
    rac = kind == "raccoon"
    badger = kind == "badger"
    pelt = {"fox": ginger, "wolf": "686978", "raccoon": "998a7f", "badger": "666473"}[
        kind
    ]
    with at(scale=1.539 if wolf else 0.927 if badger else 0.811 if rac else 1):
        h = 0.315 if badger or rac else 0.463
        feet(
            0.125,
            0.222,
            h,
            0.079 if wolf else 0.061,
            pelt,
            tone(pelt, 0.84) if wolf else soot,
            "paw",
            0.088,
            toes=True,
        )
        r = 0.193 if fox else 0.23
        plush(
            (0, 0.047, h + 0.036),
            (r, 0.416, r * 1.087),
            pelt,
            (0.008, 0, 0.012),
            q=0.816,
            n=22,
        )
        plush(
            (0, -0.196, h + 0.082),
            (r * 0.951, 0.197, 0.241),
            ivory if fox or wolf else tone(pelt, 1.096),
            n=18,
        )
        if rac:
            with part("Tail", (0, 0.347, h)):
                for j in range(8):
                    a = j / 7
                    ell(
                        (
                            0.29 * a,
                            0.367 + 0.577 * a - 0.068 * a * a,
                            h + 0.137 * a - 0.123 * sin(P * a),
                        ),
                        (0.104, 0.131, 0.11),
                        ink if j % 2 else stone,
                        (0.16 - 0.478 * cos(P * a), 0, -0.47),
                        n=14,
                    )
        elif badger:
            ell((0, 0.381, h), (0.106, 0.196, 0.097), coal, (-0.236, 0, 0))
        else:
            with part("Tail", (0, 0.322, h + 0.04)):
                if fox:
                    taper_curve(
                        [
                            (0, 0.327, 0.469),
                            (0.106, 0.539, 0.392),
                            (0.237, 0.731, 0.466),
                            (0.309, 0.842, 0.639),
                        ],
                        [0.076, 0.126, 0.174, 0.137],
                        ginger,
                        16,
                    )
                    taper_curve(
                        [
                            (0.283, 0.807, 0.569),
                            (0.314, 0.857, 0.652),
                            (0.321, 0.932, 0.767),
                            (0.268, 0.924, 0.927),
                        ],
                        [0.153, 0.139, 0.102, 0.006],
                        wool,
                        16,
                    )
                else:
                    tube(
                        [
                            (0, 0.31, h),
                            (0.103, 0.461, 0.387),
                            (0.142, 0.613, 0.222),
                            (0.239, 0.839, 0.196),
                        ],
                        [0.11, 0.166, 0.136, 0.053],
                        pelt,
                        14,
                    )
                    ell(
                        (0.211, 0.802, 0.193),
                        (0.091, 0.161, 0.073),
                        slate,
                        (0, 0, -0.367),
                    )
        with head(
            (0, -0.337, h + 0.223), (0.081, 0.063, 0.319), (0, -0.298, h + 0.114)
        ):
            plush(O, (0.26, 0.207, 0.219), pelt, n=22)
            if badger or rac:
                ears((0, 0.021, 0.119), 0.146, 0.141, ivory, soot, 0.822, "round")
                for t in sides:
                    if rac:
                        ell(
                            (0.129 * t, -0.161, -0.003),
                            (0.149, 0.056, 0.076),
                            ink,
                            (0, t * 0.291, t * 0.578),
                            n=16,
                            q=0.814,
                        )
                    else:
                        ell(
                            (0.124 * t, -0.133, 0.031),
                            (0.079, 0.064, 0.177),
                            soot,
                            (-0.479, 0.21 * t, t * 0.479),
                            n=18,
                        )
                if badger:
                    ell((0, -0.143, 0.064), (0.084, 0.089, 0.176), white, (-0.62, 0, 0))
            else:
                ears(
                    (0, 0.035, 0.103),
                    0.131,
                    0.237,
                    soot if fox else pelt,
                    earpink,
                    0.386,
                    "point",
                )
                for s in sides:
                    ell(
                        (s * 0.132, -0.145, -0.089),
                        (0.157, 0.103, 0.081),
                        ivory,
                        (0.064, -s * 0.232, 0.212 * s),
                    )
                    if detail("Whisker shelves, swept cheek fur and brows"):
                        tube(
                            [
                                (0.13 * s, -0.103, -0.094),
                                (0.221 * s, -0.116, -0.087),
                                (0.309 * s, -0.1, -0.06),
                            ],
                            [0.075, 0.066, 0.009],
                            ivory,
                        )
                        ell(
                            (0.144 * s, -0.163, 0.09),
                            (0.051, 0.019, 0.016),
                            soot if wolf else cream,
                            (0, 0.241 * s, 0.589 * s),
                        )
            eyes(
                (0, -0.216 if (badger or rac) else -0.194, 0.015),
                0.126,
                0.032,
                eye,
                1.25 if (badger or rac) else 0,
            )
            d = 0.189 if wolf else 0.117
            plush((0, -0.207, -0.069), (0.116, d, 0.085), flax, n=18)
            button((0, -0.205 - d, -0.047), 0.056)
            if detail("Mouth corners and black nose seam"):
                seam((0, -0.205 - d, -0.074), 0.043, depth=0.013)
                if rac:
                    for s in sides:
                        ell(
                            (s * 0.138, -0.164, 0.081),
                            (0.113, 0.029, 0.034),
                            white,
                            (0.271, s * 0.032, s * 0.518),
                        )


def sit_rodent(i):
    squirrel = i == 0
    c = ginger if squirrel else fur
    with at(scale=0.813 if squirrel else 1.197):
        plush((0, 0.016, 0.237), (0.19, 0.203, 0.229), c, (-0.288, 0, 0), n=18)
        ell((0, -0.087, 0.248), (0.149, 0.141, 0.191), cream, (-0.314, 0, 0))
        for s in sides:
            ell((0.154 * s, 0.014, 0.147), (0.091, 0.14, 0.141), c)
            ell((s * 0.166, -0.069, 0.051), (0.064, 0.13, 0.047), nut)
            limb(
                (s * 0.119, -0.097, 0.334), (s * 0.078, -0.257, 0.283), 0.057, 0.041, c
            )
        with head((0, -0.078, 0.468), (-0.074, 0.081, 0.146)):
            plush(O, (0.192, 0.164, 0.167), c, n=18)
            ears(
                (0, 0.039, 0.11),
                0.102,
                0.14 if squirrel else 0.082,
                c,
                earpink,
                0.371 if squirrel else 0.751,
                "point" if squirrel else "round",
            )
            eyes((0, -0.134, 0.017), 0.108, 0.03)
            for s in sides:
                ell((s * 0.068, -0.141, -0.056), (0.089, 0.057, 0.061), honey)
            button((0, -0.189, -0.028), 0.037)
            if detail("Incisors, freckles and rounded cheeks"):
                for s in sides:
                    box(
                        (s * 0.018, -0.192, -0.103),
                        (0.031, 0.026, 0.059 if not squirrel else 0.029),
                        white,
                        0.009,
                    )
                    for x in row(3, 0.018):
                        ell(
                            (s * (0.076 + x), -0.196, -0.047 + 0.015 * (x == 0)),
                            0.006,
                            bark,
                            n=7,
                        )
        with part("Tail", (0, 0.141, 0.118)):
            if squirrel:
                taper_curve(
                    [
                        (0, 0.136, 0.119),
                        (0.059, 0.371, 0.216),
                        (0.169, 0.504, 0.417),
                        (0.161, 0.47, 0.686),
                        (0.094, 0.298, 0.783),
                        (0.04, 0.189, 0.664),
                    ],
                    [0.061, 0.117, 0.151, 0.146, 0.091, 0.021],
                    ginger,
                    18,
                )
                if detail("Cream curl and nut cap"):
                    curl(
                        [
                            (0.134, 0.244, 0.131),
                            (0.232, 0.646, 0.378),
                            (0.233, 0.591, 0.943),
                            (0.031, 0.281, 0.829),
                        ],
                        0.043,
                        honey,
                    )
            else:
                ell(
                    (0, 0.337, 0.068),
                    (0.191, 0.351, 0.051),
                    nut,
                    (0.013, 0, 0),
                    n=18,
                    q=0.845,
                )
                if detail("Crosshatched paddle-tail scales"):
                    for t in sides:
                        for j in range(5):
                            y = 0.207 + j * 0.081
                            curl(
                                [
                                    (-0.121, y - 0.091 * t, 0.093),
                                    (0, y, 0.142),
                                    (0.121, y + 0.091 * t, 0.089),
                                ],
                                0.008,
                                bark,
                                6,
                            )
        if detail("Acorn or bitten branch held in the paws"):
            if squirrel:
                ell((0, -0.261, 0.266), (0.086, 0.081, 0.104), oak)
                ell((0, -0.262, 0.321), (0.091, 0.091, 0.051), nut)
                stick((0, -0.259, 0.36), (0.024, -0.26, 0.393), 0.013, bark)
            else:
                cyl((0, -0.27, 0.274), 0.061, 0.538, wood, X)
                for t in sides:
                    disk((t * 0.268, -0.27, 0.274), 0.046, 0.027, cream, X)


@group(
    "forest",
    "fallow_stag russet_fox striped_raccoon red_squirrel timber_wolf marsh_moose sett_badger hedgehog river_beaver",
)
def forest(i, name):
    if i in (0, 5):
        stag(i == 5)
    if i in (1, 2, 4, 6):
        woodland_mask({1: "fox", 2: "raccoon", 4: "wolf", 6: "badger"}[i])
    if i in (3, 8):
        sit_rodent(i == 8)
    if i == 7:
        feet(0.061, 0.081, 0.069, 0.025, fur, nut, "paw")
        plush((0, 0.026, 0.103), (0.126, 0.18, 0.107), cream, n=18)
        ell((0, 0.04, 0.139), (0.144, 0.169, 0.108), nut)
        for j in range(6):
            a = (j - 2.5) * 0.459
            for m in range(9):
                b = P * (m + 0.5) / 9
                p = (
                    0.108 * cos(a) * cos(b),
                    0.134 * sin(a) + 0.043,
                    0.133 + 0.083 * cos(a) * sin(b),
                )
                d = (
                    0.073 * cos(a) * cos(b),
                    0.052 + 0.065 * sin(a),
                    0.073 * cos(a) * sin(b),
                )
                stick(
                    p,
                    V(p) + V(d),
                    0.038,
                    tone(fur, 0.871 + 0.122 * ((j + m * 2) % 4)),
                    0.007,
                    n=7,
                )
        with head((0, -0.112, 0.123), (0.044, 0.082, 0.206)):
            plush(O, (0.103, 0.099, 0.083), sand, n=16)
            ears((0, 0.011, 0.03), 0.076, 0.048, fur, earpink, 0.844, "round")
            plush((0, -0.063, -0.023), (0.069, 0.089, 0.049), cream, point=-0.337)
            button((0, -0.148, -0.018), 0.027)
            eyes((0, -0.081, 0.013), 0.056, 0.017)
            if detail("Freckles and pink cheeks"):
                for s in sides:
                    ell(
                        (s * 0.068, -0.072, -0.018),
                        (0.024, 0.009, 0.013),
                        peach,
                        (0, 0, s * 0.665),
                    )


def elephant():
    skin = "9496ac"
    ell((0, 0.113, 1.472), (0.791, 1.113, 0.939), skin, n=24, q=0.858)
    for s in sides:
        for t in sides:
            p = (s * 0.452, 0.651 * t, 1.306)
            with part(("Rear" if t > 0 else "Front") + ("_L" if s < 0 else "_R"), p):
                with at((p[0], p[1], 0)):
                    limb((0, 0, 1.347), (0, 0.036, 0.316), 0.301, 0.259, skin)
                    cyl((0, 0.031, 0.223), 0.284, 0.321, skin, r2=0.231, b=0.054)
                    if detail("Cream nails and softly creased ankles"):
                        for j in range(3):
                            a = (j - 1) * 0.692
                            ell(
                                (0.246 * sin(a), 0.034 - 0.244 * cos(a), 0.111),
                                (0.098, 0.052, 0.081),
                                flax,
                                (0.117, 0, a),
                            )
                        ring((0, 0.03, 0.292), 0.238, 0.019, tone(skin, 0.937))
                    socket(
                        ("FootFront" if t < 0 else "FootRear")
                        + ("_L" if s < 0 else "_R"),
                        O,
                    )
    tail_switch((0, 1.134, 1.661), 1.141, skin, ink)
    with head((0, -0.907, 1.639), (-0.181, 0.061, 0.193), (0, -0.662, 1.521)):
        plush(O, (0.742, 0.618, 0.677), skin, n=26, bottom=-0.091)
        for s in sides:
            with part("Ear_L" if s < 0 else "Ear_R", (0.507 * s, 0, 0.164)):
                with at((0.826 * s, 0.017, 0.031), (0.038, s * 0.34, s * 0.426)):
                    plush(
                        O, (0.47, 0.166, 0.692), tone(skin, 0.951), n=22, bottom=-0.181
                    )
                    if detail("Folded blush ear panels and a rosy trunk tip"):
                        plush(
                            (0, -0.088, 0.048),
                            (0.393, 0.104, 0.537),
                            "c38d9a",
                            n=18,
                            bottom=-0.183,
                        )
            taper_curve(
                [
                    (s * 0.264, -0.468, -0.233),
                    (0.341 * s, -0.659, -0.414),
                    (0.371 * s, -0.946, -0.399),
                    (0.411 * s, -1.119, -0.177),
                ],
                [0.121, 0.089, 0.051, 0.006],
                ivory,
            )
        eyes((0, -0.498, 0.027), 0.416, 0.084, eye, 1.364)
        with part("Trunk", (0, -0.515, -0.113)):
            taper_curve(
                [
                    (0, -0.448, 0.039),
                    (0, -0.632, -0.206),
                    (0.021, -0.789, -0.536),
                    (0.026, -0.919, -0.951),
                    (0.231, -1.133, -1.149),
                    (0.481, -1.163, -1.042),
                    (0.535, -1.149, -0.891),
                ],
                [0.248, 0.241, 0.201, 0.152, 0.116, 0.109, 0.114],
                skin,
                20,
            )
            if detail("Tip twin nostrils and three short trunk wrinkles"):
                ell((0.531, -1.154, -0.889), (0.121, 0.129, 0.047), salmon)
                for j in sides:
                    ell((0.541 + 0.052 * j, -1.159, -0.846), (0.021, 0.036, 0.012), nut)
                for j in range(3):
                    curl(
                        [
                            (-0.099, -0.841 - j * 0.068, -0.291 - j * 0.184),
                            (0.031, -0.966 - j * 0.068, -0.311 - j * 0.184),
                            (0.14, -0.86 - j * 0.068, -0.304 - j * 0.184),
                        ],
                        0.012,
                        slate,
                    )


def giraffe():
    c = "edb257"
    feet(0.265, 0.481, 1.539, 0.107, c, hoof, "cleft", 0.028, ivory)
    p, r = (0, 0.136, 1.742), (0.437, 0.817, 0.526)
    ell(p, r, c, n=26)
    tail_switch((0, 0.875, 1.81), 1.012, honey, soot)
    limb((0, -0.362, 1.973), (0, -0.978, 3.598), 0.323, 0.196, c, (0, 0.049, 0), 18)
    for s in sides:
        for j in range(6):
            a = (j - 2.5) * 0.45
            coat_patch(
                p,
                r,
                (s * cos(a), sin(a), 0.479 * (-1) ** j),
                0.217,
                0.349,
                wood,
                0.163,
                j,
            )
    for j in range(11):
        a = j / 10
        y = -0.353 - 0.613 * a
        z = 2.004 + a * 1.591
        ell(
            (0, y + 0.293 - 0.096 * a, z + 0.089),
            (0.094, 0.121, 0.124),
            nut,
            (0.232, 0, 0),
        )
        if detail("Reticulated neck patches and mane ridge"):
            for s in sides:
                ell(
                    ((0.299 - 0.105 * a) * s, y + 0.051 * (-1) ** j, z),
                    (0.041, 0.081 + 0.037 * (1 - a), 0.067),
                    wood,
                    (0.341, 0, 0.084 * (-1) ** j),
                    n=10,
                )
    with head((0, -1.093, 3.683), (-0.078, -0.071, 0.372), (0, -0.961, 3.592)):
        plush(O, (0.289, 0.344, 0.319), c, n=20)
        ears((0, 0.046, 0.137), 0.227, 0.262, c, earpink, 1.051)
        animal_mouth((0, -0.279, -0.131), 0.243, cream)
        eyes((0, -0.198, 0.033), 0.204, 0.057, truffle, 1.471)
        for s in sides:
            stick((s * 0.118, 0, 0.221), (s * 0.154, 0.018, 0.459), 0.047, honey)
            ell((s * 0.161, 0.018, 0.463), 0.072, nut)
        if detail("Eyelashes and topknot"):
            hair((0, -0.179, 0.266), 0.113, wood)
            for s in sides:
                for j in range(2):
                    stick(
                        (0.214 * s, -0.213, 0.101),
                        ((0.239 + j * 0.04) * s, -0.252, 0.161 - 0.019 * j),
                        0.011,
                        soot,
                        0.005,
                    )


def penguin():
    plush((0, 0, 0.339), (0.216, 0.209, 0.319), ink, n=22, bottom=0.097)
    plush((0, -0.103, 0.333), (0.183, 0.141, 0.271), white, n=22)
    for s in sides:
        with part("Flipper_L" if s < 0 else "Flipper_R", (s * 0.161, 0, 0.491)):
            ell(
                (s * 0.241, 0.018, 0.348),
                (0.057, 0.114, 0.216),
                coal,
                (0.186, -s * 0.419, 0),
                n=16,
            )
        ell(
            (s * 0.102, -0.052, 0.039),
            (0.091, 0.166, 0.047),
            gold,
            (0, 0, s * 0.188),
            n=14,
            q=0.81,
        )
    with head((0, -0.019, 0.637), (0.027, 0.072, 0.25)):
        ell(O, (0.187, 0.193, 0.178), ink, n=20)
        for s in sides:
            ell(
                (s * 0.069, -0.139, -0.024),
                (0.097, 0.064, 0.13),
                white,
                (0, s * 0.231, s * 0.198),
                n=16,
            )
        eyes((0, -0.192, 0.006), 0.081, 0.029)
        ell((0, -0.208, -0.043), (0.066, 0.074, 0.029), orange)
        if detail("Coral lower beak, blush and downy forelock"):
            for t in sides:
                ell(
                    (t * 0.113, -0.18, -0.047),
                    (0.038, 0.017, 0.019),
                    peach,
                    (0, 0, t * 0.421),
                )
            ell((0, -0.205, -0.061), (0.061, 0.059, 0.023), honey)
            for t in sides:
                ell(
                    (0.012 * t, 0.015, 0.163),
                    (0.023, 0.067, 0.062),
                    coal,
                    (-0.278, t * 0.346, 0),
                )


def panda():
    plush((0, 0.119, 0.426), (0.464, 0.424, 0.459), wool, n=24)
    ell((0, 0, 0.676), (0.427, 0.379, 0.237), ink, n=18)
    for t in sides:
        p = (t * 0.301, -0.29, 0.187)
        with part("Rear_L" if t < 0 else "Rear_R", (t * 0.3, 0.017, 0.296)):
            limb((t * 0.331, 0.068, 0.254), p, 0.193, 0.182, ink)
            ell(p, (0.179, 0.174, 0.21), ink, n=18)
            if detail("Rear paw pads with four toes"):
                ell((p[0], -0.447, 0.16), (0.097, 0.039, 0.079), nut)
                for x in row(4, 0.064):
                    ell(
                        (p[0] + x, -0.423, 0.259 - 0.22 * abs(x)),
                        (0.032, 0.029, 0.043),
                        nut,
                    )
        with part("Arm_L" if t < 0 else "Arm_R", (t * 0.386, 0.01, 0.728)):
            limb(
                (t * 0.376, 0, 0.691),
                (t * 0.16, -0.423, 0.547 + t * 0.042),
                0.143,
                0.118,
                coal,
                (t * 0.198, -0.241, -0.157),
                14,
            )
    with head((0.019, -0.053, 1.002), (-0.031, -0.073, 0.221)):
        plush(O, (0.474, 0.419, 0.408), wool, n=24)
        ears((0, 0, 0.256), 0.289, 0.22, ink, coal, 0.697, "round")
        for t in sides:
            ell(
                (t * 0.211, -0.353, 0.027),
                (0.128, 0.068, 0.169),
                ink,
                (0.143, -t * 0.542, t * 0.376),
                n=18,
            )
        eyes((0, -0.41, 0.061), 0.186, 0.039, eye, 1.343)
        plush((0, -0.389, -0.073), (0.174, 0.114, 0.117), white, n=18)
        button((0, -0.488, -0.04), 0.082)
        if detail("Smile and a half-eaten bamboo shoot"):
            seam((0, -0.498, -0.096), 0.077, depth=0.02)
    if detail("Jointed bamboo with fresh leaves"):
        with at((0, -0.473, 0.497), (0, -0.334, 0)):
            cyl(O, 0.043, 1.184, leaf, X)
            for x in row(5, 0.237):
                cyl((x, 0, 0), 0.049, 0.038, lime, X)
            for j in range(3):
                blade(
                    (0.461, 0, 0),
                    (0.219 + 0.082 * j, 0.057 - 0.098 * j, 0.211 - 0.143 * j),
                    0.046,
                    green,
                    bias=0.263,
                )


def kangaroo():
    plush((0, 0.066, 0.721), (0.282, 0.39, 0.518), fawn, (-0.269, 0, 0), n=20)
    plush((0, -0.216, 0.697), (0.238, 0.134, 0.344), cream, (-0.164, 0, 0), n=18)
    for t in sides:
        with part("Haunch_L" if t < 0 else "Haunch_R", (t * 0.211, 0.029, 0.639)):
            ell(
                (t * 0.202, -0.048, 0.489),
                (0.174, 0.236, 0.354),
                fawn,
                (-0.523, 0, -0.08 * t),
                n=16,
            )
            limb(
                (t * 0.217, -0.107, 0.327),
                (t * 0.219, 0.159, 0.117),
                0.101,
                0.066,
                fawn,
            )
            ell(
                (t * 0.207, -0.102, 0.066),
                (0.083, 0.333, 0.063),
                fur,
                (0, 0, t * 0.061),
                n=16,
                q=0.752,
            )
        with part("Arm_L" if t < 0 else "Arm_R", (t * 0.193, -0.068, 1.02)):
            limb(
                (t * 0.179, -0.062, 1.022),
                (t * 0.211, -0.211, 0.841),
                0.069,
                0.056,
                fawn,
            )
            limb(
                (t * 0.217, -0.219, 0.857),
                (t * 0.176, -0.389, 0.769),
                0.056,
                0.054,
                nut,
            )
    with part("Tail", (0, 0.291, 0.619)):
        taper_curve(
            [
                (0, 0.256, 0.611),
                (0, 0.487, 0.503),
                (0.073, 0.823, 0.131),
                (0.136, 1.233, 0.061),
                (0.163, 1.446, 0.097),
            ],
            [0.179, 0.148, 0.084, 0.053, 0.008],
            fawn,
        )
    limb((0, -0.129, 1.068), (0, -0.261, 1.341), 0.176, 0.111, fawn)
    with head((0, -0.271, 1.408), (-0.056, -0.036, 0.263)):
        plush(O, (0.207, 0.194, 0.181), fawn)
        ears((0, 0.043, 0.122), 0.106, 0.287, fawn, nut, 0.276, "petal")
        eyes((0, -0.15, 0.024), 0.124, 0.035)
        plush((0, -0.168, -0.063), (0.109, 0.154, 0.079), cream)
        button((0, -0.306, -0.039), 0.063)
    if detail("A joey peering out of a curved pouch"):
        plush((0, -0.294, 0.61), (0.169, 0.117, 0.157), honey)
        with at((0, -0.355, 0.746), scale=0.433):
            ell(O, (0.184, 0.196, 0.174), fawn, n=14)
            ears((0, 0, 0.126), 0.091, 0.211, fawn, earpink, 0.633)
            eyes((0, -0.169, 0.051), 0.084, 0.032)
            ell((0, -0.198, -0.019), 0.052, soot)


def croc():
    c = "719342"
    plush((0, 0.016, 0.253), (0.357, 0.806, 0.226), c, n=22, q=0.812)
    with part("Tail", (0, 0.612, 0.197)):
        taper_curve(
            [
                (0, 0.524, 0.221),
                (0.051, 0.893, 0.199),
                (0.212, 1.376, 0.131),
                (0.447, 1.721, 0.088),
                (0.708, 1.929, 0.121),
            ],
            [0.252, 0.196, 0.135, 0.08, 0.016],
            c,
        )
        if detail("Tail scutes and spine guard"):
            for j in range(7):
                u = j / 7
                stick(
                    (0.034 + u * u * 0.421, 0.867 + 0.899 * u, 0.369 - 0.205 * u),
                    (0.034 + u * u * 0.441, 0.904 + 0.907 * u, 0.496 - 0.246 * u),
                    0.062,
                    fern,
                    0.011,
                    n=6,
                )
    for j in range(8):
        y = j * 0.165 - 0.534
        for s in sides:
            z = 0.445 - 0.177 * y * y
            cyl((0.129 * s, y, z), 0.079, 0.137, fern, n=5, r2=0.018)
    for s in sides:
        for t in sides:
            x = 0.241 * s
            y = 0.418 * t
            with part(
                ("Left" if s < 0 else "Right") + ("Front" if t < 0 else "Back"),
                (x, y, 0.27),
            ):
                limb((x, y, 0.27), (s * 0.462, y + 0.127, 0.159), 0.093, 0.078, leaf)
                limb(
                    (0.46 * s, y + 0.126, 0.154),
                    (s * 0.411, y - 0.015, 0.056),
                    0.078,
                    0.071,
                    c,
                )
                if detail("Splayed webbed toes and ivory claws"):
                    for j in (-1, 0, 1):
                        stick(
                            (s * 0.411, y, 0.068),
                            (s * 0.426 + j * 0.083, y - 0.173, 0.052),
                            0.053,
                            c,
                            0.014,
                            n=8,
                        )
    with head((0, -0.747, 0.283), (-0.033, 0.042, 0.189)):
        plush(O, (0.343, 0.399, 0.193), c, n=18)
        plush((0, -0.346, 0.029), (0.28, 0.419, 0.123), leaf, q=0.695, n=20)
        for t in sides:
            ell((t * 0.177, -0.076, 0.157), 0.112, c)
            ell((0.121 * t, -0.667, 0.127), (0.051, 0.059, 0.033), pine)
        eyes((0, -0.161, 0.194), 0.184, 0.038, truffle, 1.803)
        with part("Jaw", (0, -0.045, -0.072)):
            plush((0, -0.35, -0.117), (0.271, 0.411, 0.084), lime, q=0.665, n=18)
            if detail("Lower jaw teeth and tongue"):
                for t in sides:
                    for j in range(6):
                        cyl(
                            (
                                (0.27 - 0.008 * (j - 3) ** 2) * t,
                                -0.613 + j * 0.092,
                                -0.033,
                            ),
                            0.031,
                            0.113,
                            white,
                            n=8,
                            r2=0.004,
                        )
                ell((0, -0.476, -0.052), (0.201, 0.244, 0.037), rose)


def camelid(llama):
    big = not llama
    c = flax if llama else honey
    with at(scale=0.734 if llama else 1.214):
        feet(
            0.214, 0.391, 0.922, 0.091, c, soot, "cleft", 0.07, white if llama else nut
        )
        if llama:
            fuzzy((0, 0, 1.021), (0.362, 0.659, 0.384), wool, 11, 5)
            for j in range(4):
                ell(
                    (0, -0.386 - 0.051 * j, 1.241 + 0.139 * j),
                    (0.201 - 0.016 * j, 0.199, 0.227),
                    c,
                    n=14,
                )
        else:
            plush((0, 0.024, 1.053), (0.383, 0.866, 0.347), c, n=20)
            for t in sides:
                plush(
                    (0, t * 0.283 + 0.082, 1.348),
                    (0.326, 0.323, 0.347),
                    honey,
                    n=20,
                    bottom=0.286,
                )
                hair((0, t * 0.281 + 0.077, 1.643), 0.131, wood, 3)
            taper_curve(
                [
                    (0, -0.489, 1.138),
                    (0, -0.807, 1.137),
                    (0, -0.934, 1.276),
                    (0, -0.933, 1.536),
                    (0, -1.022, 1.708),
                ],
                [0.219, 0.183, 0.161, 0.14, 0.123],
                c,
            )
            tail_switch((0, 0.751, 1.131), 0.911, honey, nut)
        y = -0.586 if llama else -1.033
        with head((0, y, 1.799), (-0.068, -0.049, 0.267)):
            plush(O, (0.207, 0.184, 0.207), sand if llama else c, n=18)
            ears(
                (0, 0.018, 0.124),
                0.106,
                0.269 if llama else 0.132,
                c,
                earpink,
                0.284 if llama else 0.714,
            )
            eyes((0, -0.146, 0.043), 0.126, 0.035)
            plush(
                (0, -0.193, -0.074),
                (0.139, 0.131 if llama else 0.213, 0.106),
                cream,
                n=16,
            )
            if detail("Split lip, nose button, tasseled forelock and long lashes"):
                z = -0.307 if llama else -0.397
                button((0, z, -0.046), 0.051, soot if llama else wood)
                seam((0, z, -0.071), 0.055, depth=0.014)
                hair((0, -0.079, 0.154), 0.122, white if llama else wood)
                for t in sides:
                    ell(
                        (0.123 * t, -0.132, 0.086),
                        (0.045, 0.02, 0.008),
                        nut,
                        (-0.192, -0.093 * t, 0.634 * t),
                    )
        if llama and detail("Colored pom-pom garland and fleece tail"):
            for j, (a, b) in enumerate(circle(12)):
                ell(
                    (a * 0.244, -0.444 + 0.219 * b, 1.337 + 0.101 * b),
                    0.064,
                    [red, teal, gold][j % 3],
                )
            ell((0, 0.562, 1.193), (0.139, 0.174, 0.118), flax, (0.423, 0, 0))


def ostrich():
    bird_legs(0.171, 0.891, 0.062, salmon)
    plush((0, 0.086, 1.039), (0.421, 0.589, 0.417), soot, n=20)
    for s in sides:
        wing((s * 0.343, 0.042, 1.083), s, 0.539, coal, white)
        for j in range(3):
            ell(
                (0.107 * s, 0.521 + 0.092 * j, 1.297 - 0.093 * j),
                (0.129, 0.092, 0.273),
                wool,
                (-0.357 - 0.18 * j, 0.16 * s, 0),
            )
    taper_curve(
        [
            (0, -0.139, 1.109),
            (0, -0.326, 1.412),
            (0.081, -0.411, 1.72),
            (0.103, -0.433, 2.007),
            (0, -0.55, 2.251),
        ],
        [0.179, 0.127, 0.094, 0.074, 0.098],
        peach,
    )
    for a, b in circle(10):
        ell((a * 0.14, -0.291 + b * 0.157, 1.372 + 0.043 * b), 0.091, wool)
    with head((0, -0.583, 2.273), (0.047, -0.184, 0.202)):
        plush(O, (0.193, 0.199, 0.181), sand, n=18)
        eyes((0, -0.142, 0.046), 0.093, 0.043, truffle, 1.991)
        ell((0, -0.209, -0.039), (0.113, 0.156, 0.049), coral, q=0.856)
        if detail("Dark lashes, downy crown feathers and nostrils"):
            for j in range(3):
                ell(
                    ((j - 1) * 0.059, -0.019, 0.172),
                    (0.039, 0.079, 0.069),
                    nut,
                    (-0.667, (j - 1) * 0.429, 0),
                )
            for s in sides:
                ell((s * 0.052, -0.264, 0.001), 0.012, bark)
                for j in range(2):
                    stick(
                        (s * 0.111, -0.132, 0.103),
                        (0.157 * s, -0.177, 0.186 - 0.044 * j),
                        0.009,
                        ink,
                        0.004,
                    )


@group(
    "sanctuary",
    "elephant giraffe little_penguin panda kangaroo_and_joey crocodile zebra llama two_hump_camel ostrich",
)
def sanctuary(i, name):
    if i == 0:
        elephant()
    if i == 1:
        giraffe()
    if i == 2:
        penguin()
    if i == 3:
        panda()
    if i == 4:
        kangaroo()
    if i == 5:
        croc()
    if i == 6:
        pony("zebra")
    if i in (7, 8):
        camelid(i == 7)
    if i == 9:
        ostrich()


def swimmer(dolphin):
    c = "569fc1" if dolphin else "436084"
    note(ground=0)
    # Dorsum and ventrum share a keel strip and stations.
    stations = [
        (-1.111, 0.018, 0.029, -0.07),
        (-1.063, 0.132, 0.108, -0.034),
        (-0.939, 0.238, 0.217, 0.018),
        (-0.663, 0.309, 0.305, 0.044),
        (-0.39, 0.326, 0.339, 0.062),
        (0.005, 0.29, 0.307, 0.041),
        (0.42, 0.216, 0.219, -0.017),
        (0.773, 0.142, 0.151, -0.091),
        (1.042, 0.074, 0.087, -0.153),
        (1.219, 0.049, 0.061, -0.172),
    ]
    if not dolphin:
        stations[0] = (-1.209, 0.047, 0.038, -0.014)
    n = 20 if refined() else 12
    for upper in sides:
        vs = []
        fs = []
        m = 14 if upper > 0 else 9
        for j, (y, w, h, z) in enumerate(stations):
            for k in range(m + 1):
                a = (
                    -0.16 + (P + 0.32) * k / m
                    if upper > 0
                    else P + 0.16 + (P - 0.32) * k / m
                )
                vs.append((w * cos(a), y, z + h * sin(a)))
                i = len(vs) - 1
                if k and j:
                    fs.append((i - m - 2, i - 1, i, i - m - 1))
        mesh(vs, fs, c if upper > 0 else ivory)
    for y, w, h, z in [stations[0], stations[-1]]:
        ell((0, y, z), (w, 0.031, h), c)
    for t in sides:
        peeper((0.206 * t, -0.961, 0.069), 0.049)
        with part("Flipper_L" if t < 0 else "Flipper_R", (0.232 * t, -0.346, -0.053)):
            taper_curve(
                [
                    (0.21 * t, -0.39, -0.031),
                    (0.414 * t, -0.301, -0.113),
                    (0.656 * t, -0.129, -0.194),
                    (0.799 * t, 0.019, -0.233),
                ],
                [0.118, 0.122, 0.061, 0.008],
                c,
            )
        if not dolphin and detail("Five arched gill slits on each side"):
            for j in range(5):
                y = -0.746 + j * 0.074
                curl(
                    [
                        (0.291 * t, y, 0.128),
                        (0.318 * t, y + 0.032, 0.079),
                        (0.332 * t, y + 0.008, -0.01),
                    ],
                    0.012,
                    navy,
                )
    with at((0, 0.04, 0.217), scale=(0.267, 1, 1)):
        taper_curve(
            [(0, 0, 0), (0, 0.081, 0.176), (0, 0.171, 0.367), (0, 0.333, 0.551)],
            [0.241, 0.166, 0.083, 0.006],
            c,
        )
    with part("Flukes", (0, 0.869, -0.101)):
        for t in sides:
            if dolphin:
                with at((0, 1.082, -0.161), scale=(1, 1, 0.349)):
                    taper_curve(
                        [
                            O,
                            (0.201 * t, 0.097, -0.006),
                            (0.416 * t, 0.156, 0.071),
                            (0.546 * t, 0.314, 0.11),
                        ],
                        [0.14, 0.153, 0.093, 0.009],
                        c,
                    )
            else:
                with at((0, 1.153, -0.16), scale=(0.332, 1, 1)):
                    taper_curve(
                        [
                            O,
                            (0, 0.113, t * 0.156),
                            (0, 0.223, 0.338 * t),
                            (0, 0.391 + t * 0.067, t * 0.481),
                        ],
                        [0.132, 0.119, 0.068, 0.003],
                        c,
                    )
    if dolphin:
        plush((0, -1.176, -0.061), (0.139, 0.341, 0.087), sky, n=18)
        ell((0, -1.172, -0.099), (0.121, 0.331, 0.066), white)
        if detail("Smiling beak seam, blowhole and pale eye stripe"):
            for t in sides:
                curl(
                    [
                        (0.167 * t, -1.033, -0.041),
                        (0.146 * t, -1.227, -0.129),
                        (0.083 * t, -1.469, -0.094),
                        (0, -1.51, -0.093),
                    ],
                    0.009,
                    navy,
                )
            ell((0, -0.314, 0.398), (0.054, 0.027, 0.011), navy)
    else:
        ell((0, -0.966, -0.138), (0.164, 0.162, 0.077), wine)
        ell((0, -0.953, -0.186), (0.161, 0.149, 0.069), ivory)
        if detail("Ivory tooth row below the snout"):
            for x in row(7, 0.038):
                cyl(
                    (x, -1.121 + 3.433 * x * x, -0.127),
                    0.005,
                    0.072,
                    white,
                    n=6,
                    r2=0.027,
                )


def shelled(lobster):
    c = cherry if lobster else coral
    if lobster:
        for j in range(6):
            ell(
                (0, 0.127 + 0.082 * j, 0.143 - 0.009 * j),
                (0.176 - 0.011 * j, 0.106, 0.111 - 0.007 * j),
                tone(c, 0.899 + 0.033 * j),
                n=14,
            )
        with part("Tail", (0, 0.472, 0.09)):
            for j in range(-2, 3):
                ell(
                    (0.083 * j, 0.62 - 0.022 * abs(j), 0.061),
                    (0.067, 0.151, 0.036),
                    red,
                    (0, 0, -0.399 * j),
                )
    plush((0, 0, 0.197), (0.199 if lobster else 0.331, 0.245, 0.153), c, n=18)
    for t in sides:
        for j in range(4):
            u = (j - 1.5) * 0.111
            x = (0.376 if lobster else 0.498) - 0.273 * abs(u)
            y = u * 1.84 + (0.118 if lobster else 0.011)
            p = (0.117 * t, 0.036 + u, 0.169)
            limb(p, (x * t, y, 0.151), 0.046, 0.032, c, n=9)
            stick(
                (x * t, y, 0.153),
                ((x + 0.09) * t, y + 0.241 * u, 0.013),
                0.037,
                red,
                0.009,
                n=8,
            )
        stick((0.101 * t, -0.12, 0.294), (0.128 * t, -0.182, 0.426), 0.027, c)
        ell((0.128 * t, -0.174, 0.422), 0.063, wool, n=12)
        peeper((0.128 * t, -0.217, 0.437), 0.039)
        with part("Claw_L" if t < 0 else "Claw_R", (0.141 * t, -0.134, 0.177)):
            x = 0.391 * t if lobster else 0.461 * t
            y = -0.448 if lobster else -0.269
            h = 0.229 if lobster else 0.322
            limb((0.147 * t, -0.127, 0.19), (x, y, h), 0.069, 0.061, c, n=12)
            with at(
                (x, y, h), (0.288, 0, 0.132 * t), scale=(1, 1.263, 1) if lobster else 1
            ):
                ell(O, (0.127, 0.126, 0.147), c, n=14)
                taper_curve(
                    [
                        (0, -0.034, 0.038),
                        (0, -0.098, 0.113),
                        (0, -0.214, 0.127),
                        (0.011, -0.279, 0.057),
                    ],
                    [0.083, 0.072, 0.046, 0.007],
                    red,
                )
                with part("Pincer_L" if t < 0 else "Pincer_R", (0, -0.052, -0.062)):
                    taper_curve(
                        [
                            (0, -0.044, -0.041),
                            (0, -0.111, -0.087),
                            (0, -0.214, -0.071),
                            (0, -0.267, -0.041),
                        ],
                        [0.068, 0.066, 0.041, 0.004],
                        c,
                    )
            if detail("Claw spots, wrist joints and shell markings"):
                for k in range(3):
                    ell(
                        (x + 0.082 * t, y - 0.031 + k * 0.029, h + 0.079),
                        0.018,
                        cream,
                        n=7,
                    )
                ell(
                    ((0.147 * t + x) * 0.5, (-0.127 + y) * 0.5, (0.19 + h) * 0.5),
                    0.071,
                    red,
                )
        if lobster:
            curl(
                [
                    (0.093 * t, -0.188, 0.291),
                    (0.541 * t, -0.488, 0.55),
                    (0.218 * t, -0.714, 0.365),
                ],
                0.011,
                coral,
            )
    if detail("Smiling shell and highlights"):
        smile((0, -0.244, 0.211), 0.071, wine)
        for t in sides:
            ell(
                (0.118 * t, -0.21, 0.217),
                (0.039, 0.009, 0.027),
                peach,
                (0, 0, t * 0.457),
            )


@group(
    "coast",
    "comet_goldfish reef_shark octopus sea_turtle sand_crab lobster dolphin harbor_seal",
)
def coast(i, name):
    if i == 0:
        note(ground=0)
        plush(O, (0.107, 0.178, 0.111), orange, n=20, point=0.338)
        eyes((0, -0.119, 0.052), 0.08, 0.026, eye, 1.862)
        ring((0, -0.167, -0.028), 0.043, 0.019, coral, Y)
        disk((0, -0.169, -0.028), 0.044, 0.026, wine)
        for t in sides:
            ell(
                (0.104 * t, 0.019, -0.037),
                (0.021, 0.078, 0.033),
                gold,
                (0.221, 0, -t * 0.436),
            )
        for j in range(3):
            ell(
                (0, 0.041 + 0.032 * j, 0.117 - 0.016 * j),
                (0.012, 0.022, 0.069),
                gold,
                (-0.663 - 0.156 * j, 0, 0),
            )
        with part("Tail", (0, 0.111, 0)):
            for t in sides:
                ell(
                    (0, 0.21, 0.049 * t), (0.016, 0.114, 0.044), gold, (t * 0.503, 0, 0)
                )
                if detail("Rayed tail veins and gill marks"):
                    for j in range(3):
                        stick(
                            (0.011 * t, 0.141, 0.008 * t),
                            (0.013 * t, 0.287 - 0.021 * j, t * (0.071 + 0.018 * j)),
                            0.004,
                            orange,
                            0.001,
                            n=6,
                        )
                    curl(
                        [
                            (0.098 * t, -0.059, 0.039),
                            (0.129 * t, -0.079, 0.001),
                            (0.093 * t, -0.046, -0.067),
                        ],
                        0.006,
                        coral,
                    )
        if detail("Light reflecting scales"):
            for s in sides:
                for j in range(4):
                    ell(
                        (
                            0.101 * s - 0.002 * s * j,
                            0.004 + 0.022 * j,
                            0.014 + 0.014 * (j % 2),
                        ),
                        0.01,
                        lemon,
                        n=8,
                    )
    if i in (1, 6):
        swimmer(i == 6)
    if i == 2:
        c = "bc6089"
        plush((0, 0, 0.493), (0.343, 0.339, 0.362), c, bottom=-0.052, n=20)
        eyes((0, -0.287, 0.491), 0.15, 0.069, eye, 1.414)
        disk((0, -0.332, 0.368), 0.047, 0.031, wine)
        ring((0, -0.364, 0.367), 0.052, 0.021, pink, Y)
        for j in range(8):
            with at(O, (0, 0, T * j / 8)):
                with part("Arm_" + str(j + 1), (0.117, 0, 0.274)):
                    taper_curve(
                        [
                            (0.081, 0, 0.261),
                            (0.292, 0, 0.167),
                            (0.483, 0.036, 0.111),
                            (0.674, 0.112, 0.129),
                            (0.79, 0.121, 0.214 + 0.095 * (j % 2)),
                            (0.731, 0.085, 0.336 + 0.084 * (j % 2)),
                            (0.626, 0.047, 0.299 + 0.091 * (j % 2)),
                        ],
                        [0.119, 0.113, 0.092, 0.071, 0.054, 0.036, 0.009],
                        c,
                    )
                    if detail("Suckers along the inside of eight curved arms"):
                        for k in range(4):
                            ring(
                                (
                                    0.26 + 0.111 * k,
                                    -0.086 + 0.026 * k,
                                    0.136 - 0.024 * k,
                                ),
                                0.026,
                                0.011,
                                blush,
                                F,
                                n=9,
                                k=5,
                            )
        if detail("Head spots and brow tufts"):
            for j, (a, b) in enumerate(circle(9)):
                ell(
                    (a * 0.254, b * 0.254, 0.711 + 0.03 * sin(j)),
                    0.051 if j % 2 else 0.037,
                    pink,
                    n=10,
                )
    if i == 3:
        ell((0, 0, 0.233), (0.386, 0.478, 0.164), honey, n=20)
        ell((0, 0.047, 0.296), (0.397, 0.479, 0.273), pine, n=22)
        for s in sides:
            for t in sides:
                with part(
                    ("Front" if t < 0 else "Back") + ("_L" if s < 0 else "_R"),
                    (0.217 * s, 0.21 * t, 0.227),
                ):
                    ell(
                        (0.427 * s, 0.254 * t + 0.114, 0.139),
                        (0.304 if t < 0 else 0.201, 0.143, 0.059),
                        green,
                        (0.086, s * 0.31, t * s * 0.481),
                        n=16,
                    )
        with head((0, -0.462, 0.252), (0.081, 0.07, 0.169)):
            plush(O, (0.18, 0.226, 0.169), mint, n=18)
            eyes((0, -0.148, 0.03), 0.134, 0.037)
            smile((0, -0.212, -0.046), 0.088)
        if detail("Hexagonal shell scutes, amber edging and tail"):
            cyl((0, 0.052, 0.561), 0.146, 0.063, fern, n=6)
            for a, b in circle(6):
                cyl(
                    (0.245 * a, 0.05 + 0.291 * b, 0.498),
                    0.143,
                    0.063,
                    leaf,
                    (0.49 * a, 0.494 * b, 1),
                    n=6,
                )
            with at((0, 0.034, 0.257), scale=(0.811, 1, 1)):
                ring(O, 0.483, 0.028, sand)
            stick((0, 0.364, 0.221), (0, 0.624, 0.127), 0.082, green, 0.006)
    if i in (4, 5):
        shelled(i == 5)
    if i == 7:
        plush(
            (0, 0.093, 0.277),
            (0.339, 0.619, 0.249),
            "a19794",
            (-0.17, 0, 0),
            n=20,
            point=0.476,
        )
        plush((0, -0.289, 0.409), (0.289, 0.288, 0.41), stone, (-0.189, 0, 0), n=20)
        with head((0, -0.386, 0.688), (0.011, -0.139, 0.214)):
            plush(O, (0.28, 0.274, 0.259), stone, n=20)
            eyes((0, -0.234, 0.023), 0.15, 0.045)
            for t in sides:
                ell((0.064 * t, -0.241, -0.076), (0.117, 0.099, 0.101), flax)
            button((0, -0.338, -0.032), 0.072)
            if detail("Swept whiskers, freckles and lip seam"):
                for t in sides:
                    for j in range(4):
                        curl(
                            [
                                (0.123 * t, -0.329, -0.093 + 0.012 * j),
                                (0.233 * t, -0.383, -0.101 + 0.051 * j),
                                (0.367 * t, -0.327, -0.164 + 0.067 * j),
                            ],
                            0.004,
                            nut,
                            7,
                            5,
                        )
                seam((0, -0.339, -0.084), 0.058)
        for t in sides:
            with part("Fin_L" if t < 0 else "Fin_R", (0.227 * t, -0.216, 0.319)):
                ell(
                    (0.338 * t, -0.16, 0.17),
                    (0.132, 0.279, 0.068),
                    gray,
                    (0.123, 0.738 * t, 0.412 * t),
                    n=16,
                )
            ell(
                (t * 0.119, 0.718, 0.091),
                (0.113, 0.27, 0.064),
                slate,
                (-0.052, 0, -0.477 * t),
                n=16,
            )


def pup():
    feet(0.13, 0.207, 0.294, 0.071, fawn, wool, "paw", 0.039, toes=1)
    plush((0, 0.019, 0.349), (0.201, 0.367, 0.179), fawn, n=18)
    plush((0, -0.176, 0.387), (0.166, 0.207, 0.236), wool, n=20)
    with part("Tail", (0, 0.324, 0.426)):
        taper_curve(
            [
                (0, 0.316, 0.423),
                (0.087, 0.459, 0.438),
                (0.166, 0.508, 0.603),
                (0.102, 0.477, 0.707),
                (0.039, 0.417, 0.684),
            ],
            [0.061, 0.059, 0.052, 0.048, 0.028],
            fur,
        )
        ell((0.04, 0.418, 0.688), 0.041, flax)
    bell_collar((0, -0.249, 0.491), 0.181, 0.187, blue)
    with head((0, -0.288, 0.604), (0.081, -0.097, 0.214)):
        plush(O, (0.242, 0.222, 0.224), fawn, n=20)
        ell((-0.116, -0.151, 0.047), (0.109, 0.071, 0.147), fur, (0.16, -0.423, -0.367))
        ell((0, -0.194, 0.018), (0.072, 0.061, 0.163), white, (-0.372, 0, 0))
        ears((0, 0.049, 0.166), 0.181, 0.194, nut, None, 2.639, "drop", 0.512)
        eyes((0, -0.206, 0.031), 0.113, 0.037)
        ell((0, -0.251, -0.066), (0.144, 0.106, 0.094), wool, n=18)
        button((0, -0.342, -0.029), 0.072)
        if detail("Panting mouth, pink tongue and brows"):
            ell((0, -0.302, -0.121), (0.091, 0.052, 0.061), soot, n=14)
            ell(
                (0, -0.333, -0.166), (0.048, 0.03, 0.067), coral, (0.252, 0, 0), q=0.732
            )
            for t in sides:
                ell(
                    (0.121 * t, -0.172, 0.109),
                    (0.051, 0.018, 0.017),
                    cream,
                    (0, -t * 0.151, t * 0.461),
                )


def cat():
    plush((0, 0.069, 0.201), (0.161, 0.201, 0.213), ginger, n=20)
    for t in sides:
        ell((0.106 * t, 0.113, 0.122), (0.081, 0.121, 0.121), wood)
        ell((0.109 * t, 0.041, 0.039), (0.061, 0.086, 0.039), wool)
        with part("Leg_L" if t < 0 else "Leg_R", (0.063 * t, -0.083, 0.263)):
            limb(
                (0.067 * t, -0.069, 0.251),
                (0.052 * t, -0.098, 0.047),
                0.061,
                0.039,
                honey,
            )
            ell((t * 0.053, -0.124, 0.041), (0.048, 0.072, 0.046), white)
    with part("Tail", (0, 0.171, 0.17)):
        taper_curve(
            [
                (0, 0.178, 0.169),
                (0.119, 0.353, 0.144),
                (0.233, 0.296, 0.077),
                (0.287, 0.09, 0.04),
                (0.222, -0.096, 0.047),
                (0.151, -0.164, 0.078),
            ],
            [0.056, 0.049, 0.047, 0.041, 0.046, 0.038],
            orange,
        )
        ell((0.151, -0.166, 0.072), (0.049, 0.053, 0.044), wool)
    with head((0, -0.049, 0.412), (0.019, 0.073, 0.264)):
        plush(O, (0.194, 0.168, 0.168), ginger, n=20)
        ears((0, 0.007, 0.093), 0.112, 0.144, ginger, earpink, 0.283, "point")
        for s in sides:
            ell((s * 0.041, -0.147, -0.051), (0.059, 0.042, 0.044), ivory, n=14)
            ell((0.096 * s, -0.14, 0.021), (0.037, 0.021, 0.037), lime, n=14)
            peeper((s * 0.095, -0.153, 0.022), 0.024)
        button((0, -0.187, -0.033), 0.024, rose)
        if detail("Tabby stripes, whiskers, mouth and pale ear tufts"):
            for j in range(-1, 2):
                ell(
                    (0.049 * j, -0.097, 0.113),
                    (0.019, 0.064, 0.053),
                    nut,
                    (0.687, j * 0.24, 0),
                )
            for s in sides:
                for j in range(3):
                    stick(
                        (s * 0.068, -0.18, -0.041 - 0.014 * j),
                        (0.212 * s, -0.203, -0.039 - 0.031 * j),
                        0.003,
                        ivory,
                        0.001,
                        6,
                    )
                ell(
                    (s * 0.124, -0.131, -0.052),
                    (0.039, 0.012, 0.016),
                    fur,
                    (0, s * 0.411, s * 0.81),
                )
            seam((0, -0.182, -0.046), 0.026, depth=-0.002)


def street_bird(pigeon=False, parrot=False):
    c = slate if pigeon else green if parrot else white
    w = 0.196 if pigeon else 0.322 if parrot else 0.289
    with at(scale=w):
        bird_legs(0.256, 0.763, 0.061, coral if pigeon else gold)
        plush((0, 0.271, 0.935), (0.491, 0.701, 0.511), c, (0.13, 0, 0), n=18)
        for t in sides:
            wing(
                (0.399 * t, 0.212, 1.023),
                t,
                0.734,
                steel if not parrot else gold,
                ink if not parrot else blue,
            )
            ell(
                (t * 0.094, 1.107, 1.051 if not parrot else 0.473),
                (0.197, 0.521 if not parrot else 1.092, 0.094),
                navy if parrot else coal,
                (-0.619 if parrot else 0.022, 0, 0),
            )
        if pigeon:
            ell((0, -0.167, 1.236), (0.359, 0.391, 0.357), teal)
        with head((0, -0.32, 1.489), (-0.036, 0.061, 0.347)):
            plush(O, (0.44, 0.386, 0.418), red if parrot else c, n=16)
            eyes((0, -0.284, 0.033), 0.262, 0.082, eye, 1.63 if parrot else 1.282)
            if parrot:
                taper_curve(
                    [
                        (0, -0.27, 0.024),
                        (0, -0.501, -0.036),
                        (0, -0.619, -0.207),
                        (0, -0.554, -0.372),
                    ],
                    [0.191, 0.17, 0.109, 0.014],
                    soot,
                )
                if detail("Crown crest and cheek spots"):
                    for j in range(3):
                        ell(
                            ((j - 1) * 0.137, 0.066, 0.382),
                            (0.094, 0.264, 0.137),
                            red if j == 0 else gold,
                            (0.379, 0.13 * j, 0),
                        )
                    for s in sides:
                        ell((s * 0.292, -0.235, -0.102), (0.136, 0.113, 0.157), wool)
            else:
                d = 0.673 if pigeon else 0.953
                stick(
                    (0, -0.289, -0.079),
                    (0, -d, -0.123),
                    0.144,
                    pink if pigeon else gold,
                    0.029,
                    n=9,
                )
                if detail("Beak tip, nostril and double wing stripe"):
                    ell(
                        (0, -0.434, -0.069),
                        (0.097, 0.091, 0.062),
                        ivory if pigeon else orange,
                    )
                    if not pigeon:
                        ell((0, -0.863, -0.121), (0.046, 0.093, 0.069), coral)
        if detail("Contrasting feather bars"):
            for s in sides:
                for y in (0.374, 0.523):
                    ell(
                        (s * 0.557, y, 1.013),
                        (0.034, 0.063, 0.267),
                        coal if pigeon else white,
                        (0.218, 0, 0),
                    )


@group(
    "town",
    "delivery_dog marmalade_cat pigeon herring_gull tawny_owl tropical_parrot cave_bat",
)
def neighborhood(i, name):
    if i == 0:
        pup()
    if i == 1:
        cat()
    if i in (2, 3, 5):
        street_bird(i == 2, i == 5)
    if i == 4:
        bird_legs(0.069, 0.125, 0.019, orange)
        plush((0, 0, 0.208), (0.161, 0.144, 0.179), fur, n=18)
        ell((0, -0.068, 0.216), (0.136, 0.099, 0.147), cream)
        for s in sides:
            wing((0.129 * s, 0.022, 0.216), s, 0.203, nut, wood)
        with head((0, -0.023, 0.383), (0.032, 0.116, 0.318)):
            plush(O, (0.179, 0.138, 0.152), wood, n=20)
            for s in sides:
                ell((s * 0.074, -0.111, 0.004), (0.097, 0.049, 0.107), ivory, n=16)
                disk((s * 0.073, -0.155, 0.008), 0.062, 0.034, gold)
                peeper((s * 0.072, -0.174, 0.012), 0.049)
            stick((0, -0.137, -0.029), (0, -0.196, -0.072), 0.034, orange, 0.004, n=6)
            if detail("Brow crests and curved facial disks"):
                for t in sides:
                    taper_curve(
                        [
                            (0.053 * t, 0, 0.099),
                            (0.119 * t, -0.028, 0.117),
                            (0.183 * t, -0.03, 0.171),
                        ],
                        [0.074, 0.043, 0.004],
                        nut,
                    )
        if detail("Speckled breast"):
            for x in row(3, 0.053):
                for z in row(2, 0.05):
                    ell((x, -0.155, z + 0.179), (0.014, 0.011, 0.022), oak, n=7)
    if i == 6:
        note(ground=0)
        plush(O, (0.066, 0.064, 0.121), nut, n=16)
        for t in sides:
            with part("Wing_L" if t < 0 else "Wing_R", (0.046 * t, 0, 0.02)):
                with at(O, (0, 0, 0.101 * t), (t, 1, 1)):
                    # Swept scalloped flight membrane in the XZ plane.
                    poly(
                        [
                            (0.039, 0.056),
                            (0.141, 0.139),
                            (0.281, 0.117),
                            (0.421, 0.035),
                            (0.372, 0.034),
                            (0.309, 0.009),
                            (0.274, -0.043),
                            (0.24, -0.032),
                            (0.191, -0.044),
                            (0.163, -0.096),
                            (0.094, -0.071),
                            (0.03, -0.112),
                        ],
                        0,
                        0.014,
                        purple,
                        F,
                    )
                    tube(
                        [
                            (0.037, 0, 0.011),
                            (0.14, 0, 0.143),
                            (0.274, 0, 0.119),
                            (0.418, 0, 0.036),
                        ],
                        [0.018, 0.013, 0.009, 0.004],
                        soot,
                    )
                    if detail("Radiating wing struts and thumb claws"):
                        for x, z in [(0.271, -0.039), (0.164, -0.089), (0.037, -0.111)]:
                            stick(
                                (0.142, -0.008, 0.139),
                                (x, -0.009, z),
                                0.008,
                                indigo,
                                0.004,
                                n=6,
                            )
                        stick(
                            (0.136, 0, 0.132), (0.126, -0.004, 0.171), 0.012, nut, 0.003
                        )
        with head((0, -0.036, 0.09), (0, -0.037, 0.263)):
            ell(O, (0.089, 0.077, 0.081), coal, n=18)
            ears((0, 0, 0.05), 0.053, 0.102, soot, pink, 0.473, "point")
            eyes((0, -0.066, 0.009), 0.042, 0.018)
            ell((0, -0.078, -0.019), (0.021, 0.014, 0.012), rose)
            if detail("Miniature fangs and smile"):
                smile((0, -0.071, -0.031), 0.028)
                for t in sides:
                    cyl((0.021 * t, -0.074, -0.043), 0.001, 0.019, white, r2=0.006, n=7)
