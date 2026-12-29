"""Special deliveries. Scale follows the working truck sockets and cargo envelope."""

from refit import *
from body_shop import pickup_fit, mesh_grid
from tackle import guide_plate, helical
from decks import pad, tie_loop, floorboards
from balance import cylinder_wall
from lifting import forged_hook
from haulage import safety_patch


def tether_balloon(p, r, c, tip, tilt=0):
    with at(p, (0, tilt, 0), r):
        lathe(
            O,
            [
                (0.054, -1.303),
                (0.189, -1.214),
                (0.581, -0.82),
                (0.843, -0.403),
                (0.944, -0.01),
                (0.937, 0.334),
                (0.816, 0.683),
                (0.599, 0.914),
                (0.314, 1.072),
                (0.116, 1.119),
            ],
            c,
            n=18,
        )
        cyl((0, 0, -1.333), 0.14, 0.1, tone(c, 0.795), n=8, r2=0.057)
        ring((0, 0, -1.286), 0.081, 0.041, sand, n=10, k=5)
        end = source.model.world((0, 0, -1.323))
        # A narrow highlight which follows the curvature of the latex.
        with at(rot=(0, 0, -0.49)):
            curl(
                [(0, -0.905, 0.441), (0, -0.816, 0.729), (0.03, -0.612, 0.919)],
                0.046,
                mix(c, white, 0.693),
                5,
                6,
            )
            ell((0, -0.946, 0.271), (0.042, 0.027, 0.052), mix(c, white, 0.714), n=8)
    stick(tip, end, 0.009, wood, n=5)


def bouquet():
    pickup_fit("Roof")
    guide_plate((0, 0, 0.019), (0.483, 0.355, 0.038), teal)
    cyl((0, 0, 0.049), 0.166, 0.05, brass, n=12)
    ring((0, 0, 0.191), 0.114, 0.029, iron, Y, 18, 6)
    bunch = [
        (-0.345, -0.313, 1.333, 0.306, "ef704e", -0.172),
        (0.357, -0.359, 1.391, 0.336, "3b9898", 0.131),
        (0.393, 0.324, 1.65, 0.334, "f5b935", 0.144),
        (-0.318, 0.369, 1.665, 0.332, "bf547a", -0.132),
        (-0.052, 0.004, 2.243, 0.41, "5089c1", 0.018),
    ]
    with part("Bunch", (0, 0, 0.314)):
        for j, (x, y, z, r, c, lean) in enumerate(bunch):
            t = (x * 0.103, y * 0.083, 0.385 + j * 0.003)
            tether_balloon((x, y, z), r, c, t, lean)
        cyl((0, 0, 0.38), 0.064, 0.068, navy, n=10)
        ring((0, 0, 0.37), 0.064, 0.014, gilt, n=12, k=6)
        for s in sides:
            tube(
                [
                    (0, -0.054, 0.388),
                    (s * 0.11, -0.115, 0.419),
                    (s * 0.101, -0.077, 0.451),
                    (s * 0.021, -0.065, 0.416),
                    (s * 0.092, -0.148, 0.322),
                    (s * 0.057, -0.164, 0.211),
                    (s * 0.158, -0.182, 0.186),
                ],
                0.019,
                red,
                n=7,
            )
        socket("Knot", (0, 0, 0.38))
    motion("Bunch", "x", [-23, 28])
    note(clearance=["Bunch"])
    source.model.info["install"]["sweep"] = ["Bunch"]
    edit(
        "Shaped five tapered balloons with individual knots and highlights on taut strings, tied by a red ribbon to a swaying roof ring"
    )


def booster():
    pickup_fit("Deck", (0, 0, -0.003))
    # Playful retro-futurist prop with a deeply recessed warm exhaust.
    guide_plate((0, 0, 0.033), (0.792, 1.238, 0.066), iron, 0.027)
    for s in sides:
        y = s * 0.434
        box((0, y, 0.186), (0.441, 0.097, 0.261), teal, 0.023)
        for x in (-0.294, 0.294):
            bolt((x, y, 0.081), 0.039, Z, gun)
    z = 0.521
    center = (0, 0, z)
    lathe(
        center,
        [
            (0.105, -0.602),
            (0.27, -0.526),
            (0.347, -0.326),
            (0.358, 0.154),
            (0.34, 0.419),
            (0.29, 0.523),
        ],
        ivory,
        24,
        Y,
    )
    lathe(
        center,
        [
            (0.048, -0.821),
            (0.152, -0.763),
            (0.244, -0.645),
            (0.302, -0.495),
            (0.325, -0.396),
            (0.284, -0.362),
        ],
        "df4939",
        24,
        Y,
    )
    for y, r in [(-0.4, 0.326), (0.229, 0.356), (0.419, 0.338)]:
        ring((0, y, z), r, 0.019, brass, Y, 24, 6)
    lathe(
        center,
        [
            (0.287, 0.491),
            (0.27, 0.53),
            (0.211, 0.62),
            (0.253, 0.791),
            (0.221, 0.805),
            (0.189, 0.774),
            (0.158, 0.627),
            (0.177, 0.59),
        ],
        gun,
        20,
        Y,
        True,
    )
    disk((0, 0.629, z), 0.159, 0.038, "Lff8631", b=0.012, n=16)
    ring((0, 0.783, z), 0.245, 0.023, steel, Y, 24, 6)
    for j in range(3):
        with at(center, (0, j * T / 3, 0)):
            with at(rot=SIDE):
                poly(
                    [
                        (-0.061, 0.343),
                        (0.121, 0.429),
                        (0.47, 0.584),
                        (0.608, 0.534),
                        (0.453, 0.284),
                        (0.147, 0.274),
                    ],
                    0,
                    0.073,
                    red,
                )
                poly(
                    [(0.32, 0.479), (0.47, 0.549), (0.564, 0.526), (0.457, 0.441)],
                    0.038,
                    0.012,
                    coral,
                )
            box((0, 0.22, 0.346), (0.124, 0.433, 0.058), cherry, 0.015)
            for s in sides:
                bolt((s * 0.044, 0.097, 0.376), 0.012, Z, gilt)
    for s in sides:
        x = 0.351 * s
        cyl((x, -0.131, 0.539), 0.119, 0.029, teal, X, n=18)
        cyl((x + 0.011 * s, -0.131, 0.539), 0.089, 0.036, navy, X, n=18)
        with at((x + s * 0.032, -0.131, 0.539), SIDE):
            stamp(
                O,
                [
                    (-0.047, -0.04),
                    (0.019, 0),
                    (-0.047, 0.04),
                    None,
                    (0.011, -0.04),
                    (0.066, 0),
                    (0.011, 0.04),
                ],
                cream,
                0.011,
                Z,
            )
    socket("Exhaust", (0, 0.809, z))
    edit(
        "Reproportioned the toy booster around a round nose, three swept fins and a hollow flare with an exhaust effect socket on a truck cradle"
    )


def spring_plate():
    pickup_fit("Deck", (0, 0, -0.002))
    guide_plate((0, 0, 0.042), (0.977, 0.816, 0.084), iron, 0.029)
    cyl((0, 0, 0.12), 0.361, 0.082, gun, n=20)
    cylinder_wall(0.144, 0.517, 0.084, 0.126, teal)
    cylinder_wall(0.485, 0.533, 0.077, 0.144, gun)
    with part("Coil", (0, 0, 0.154)):
        helical((0, 0, 0.559), 0.286, 0.038, 0.81, 6, "dc5037", Z, 19)
        ring((0, 0, 0.154), 0.286, 0.035, cherry, n=18, k=6)
        ring((0, 0, 0.964), 0.286, 0.035, cherry, n=18, k=6)
    with part("Launch", (0, 0, 0.974)):
        socket("CoilTop", (0, 0, 0.964))
        cyl((0, 0, 0.679), 0.071, 0.636, chrome)
        cyl((0, 0, 0.998), 0.356, 0.069, gun, n=18)
        flat_panel((0, 0, 1.062), 0.937, 0.812, 0.089, 0.091, gold, Z)
        flat_panel((0, 0, 1.108), 0.842, 0.728, 0.022, 0.071, "ab4d28", Z)
        for s in sides:
            for v in (-0.201, 0.201):
                with at((s * 0.186, v, 1.121), (0, 0, P * 0.5)):
                    stamp(
                        O,
                        [
                            (-0.076, -0.067),
                            (0.027, 0),
                            (-0.076, 0.067),
                            None,
                            (0.022, -0.067),
                            (0.125, 0),
                            (0.022, 0.067),
                        ],
                        ivory,
                        0.017,
                        Z,
                    )
        socket("Deck", (0, 0, 1.141))
    motion("Launch", "y", [-0.18, 0.134], "slide")
    note(clearance=["Launch"], tethers=[dict(part="Coil", end="CoilTop", length=0.81)])
    source.model.info["install"]["sweep"] = ["Launch"]
    edit(
        "Turned a concentric spring and guide with a sliding launch shoe, striped rubber pad and end socket that keeps the spring attached"
    )


def airfoils():
    pickup_fit("Roof")
    for x in (-0.171, 0.171):
        guide_plate((x, 0, 0.034), (0.122, 0.537, 0.068), gun)
    box((0, 0, 0.119), (0.659, 0.659, 0.108), teal, 0.051, k=2)
    box((0, -0.063, 0.181), (0.521, 0.378, 0.058), ivory, 0.026)
    for s in sides:
        key = "Fold_" + ("L" if s < 0 else "R")
        x = s * 0.381
        for y in (-0.222, 0.222):
            cyl((x, y, 0.151), 0.046, 0.097, iron, Y, n=12)
            beam((s * 0.272, y, 0.096), (x, y, 0.139), 0.078, gun)
        with part(key, (x, 0, 0.151)):
            profile = [
                (-0.504, 0.007),
                (-0.477, -0.039),
                (-0.316, -0.068),
                (0.061, -0.059),
                (0.51, -0.029),
                (0.516, -0.006),
                (0.161, 0.044),
                (-0.131, 0.084),
                (-0.344, 0.073),
                (-0.477, 0.047),
            ]
            stations = [
                (0.438, 0, 0.151, 0.69),
                (0.482, 0.009, 0.158, 0.696),
                (0.609, 0.021, 0.181, 0.686),
                (1.827, 0.28, 0.422, 0.442),
                (2.052, 0.322, 0.457, 0.39),
                (2.147, 0.348, 0.472, 0.28),
            ]
            with at(scale=(s, 1, 1)):
                shells = [
                    [(u, y + a * w, z + b * w) for a, b in profile]
                    for u, y, z, w in stations
                ]
                skin(shells, ivory)
                tube(
                    [(u, y - 0.484 * w, z + 0.012 * w) for u, y, z, w in stations],
                    0.025,
                    teal,
                    n=7,
                )
                tube(
                    [(u, y + 0.462 * w, z - 0.006 * w) for u, y, z, w in stations],
                    0.015,
                    wood,
                    n=6,
                )
                for y in (-0.222, 0.222):
                    for k in sides:
                        v = y + k * 0.077
                        cyl((0.381, v, 0.151), 0.041, 0.046, brass, Y, n=12)
                        box((0.433, v, 0.151), (0.121, 0.041, 0.041), gun)
                for q in (0.67, 0.91, 1.148, 1.387, 1.622, 1.831):
                    u = (q - 0.609) / 1.218
                    y = 0.021 + 0.259 * u
                    z = 0.181 + 0.241 * u
                    w = 0.686 - 0.244 * u
                    tube(
                        [(q, y + a * w, z + b * w) for a, b in profile],
                        0.011,
                        sand,
                        n=6,
                        loop=True,
                    )
                with at((2.119, 0, 0.458), SIDE):
                    poly(
                        [
                            (0.173, -0.011),
                            (0.502, -0.011),
                            (0.547, 0.193),
                            (0.503, 0.227),
                            (0.368, 0.212),
                        ],
                        0,
                        0.048,
                        red,
                    )
                    stamp(
                        (0.332, 0.052, 0.025),
                        [(0, 0), (0.149, 0), None, (0.049, 0.062), (0.151, 0.062)],
                        cream,
                        0.013,
                        Z,
                    )
                socket("Tip_" + key, (2.135, 0.492, 0.657))
        motion(key, "z", [-68, 0] if s < 0 else [0, 68])
    note(clearance=["Fold_L", "Fold_R"], fold_order=["Fold_L", "Fold_R"])
    source.model.info["install"]["sweep"] = ["Fold_L", "Fold_R"]
    edit(
        "Cut a cambered airfoil with tapered fabric ribs, swept tips, leading-edge trim and two folding roof hinges"
    )


def parachute():
    # Horizontal braking canopy behind the rear hitch, with a real vent.
    pickup_fit("Hitch", (0, -0.135, 0.028))
    with at((0, 0.126, 0.078), (0, 0, 0)):
        flat_panel(O, 0.361, 0.271, 0.166, 0.066, "F9b542f")
        for x in (-0.131, 0.131):
            box((x, 0, 0), (0.046, 0.181, 0.237), board(bark), 0.015)
        box((0, 0.078, 0), (0.233, 0.043, 0.186), gun, 0.014)
    box((0, 0.004, 0.027), (0.112, 0.169, 0.081), iron)
    p = V((0, 0.386, 0.096))
    ring((0, 0.214, 0.082), 0.076, 0.019, gun, X, 16, 6)
    with part("Canopy", p):
        hub = V((0, 2.435, 1.32))
        axis = (hub - p).normalized()
        rot = axes(axis)
        with at(hub, rot):

            def panelpt(i, v, s):
                a = (i + s) * T / 12
                pull = sin(P * s)
                theta = 0.068 + v * 1.336
                r = 1.299 * sin(theta) * (1 + 0.033 * pull)
                z = 1.095 * cos(theta) + 0.092 * pull * sqrt(v)
                return (r * cos(a), r * sin(a), z)

            for j in range(12):
                strips = [
                    [panelpt(j, k / 8, q / 4) for q in range(5)] for k in range(9)
                ]
                points = [pt for span in strips for pt in span]
                fs = []
                for u in range(8):
                    for q in range(4):
                        k = u * 5 + q
                        fs.append((k, k + 5, k + 6, k + 1))
                c = "Fdd5131" if j % 2 == 0 else "Ff5d59d"
                mesh(points, fs, c)
                mesh(
                    [(x * 0.994, y * 0.994, z - 0.004) for x, y, z in points],
                    [f[::-1] for f in fs],
                    tone(c, 0.878),
                )
                tube([v[0] for v in strips], 0.011, ivory, n=5)
                tube(strips[-1], 0.018, red, n=6)
                ringpoint = panelpt(j, 1, 0)
                tube([tuple(rot.inverted() @ (p - hub)), ringpoint], 0.007, wood, n=5)
            ring((0, 0, 1.093), 0.088, 0.019, gun, Z, 18, 6)
            socket("Vent", (0, 0, 1.093))
        cyl(p, 0.052, 0.105, brass, axis, n=12)
    motion("Canopy", "x", [-8, 16])
    note(clearance=["Canopy"])
    source.model.info["install"]["sweep"] = ["Canopy"]
    edit(
        "Cut twelve fluted orange and cream gores around a central vent, ran suspension lines back to the hitch pack and set a pitch pivot"
    )


def experiment(i):
    if i < 5:
        [bouquet, booster, spring_plate, airfoils, parachute][i]()
    elif i < 10:
        [mag_clamp, pontoons, gyroscope, suction, robot_arm][i - 5]()
    else:
        [spin_deck, cushion, earth_anchor, fan_drive, ramp][i - 10]()


def horseshoe(p, r, t, b, c):
    # Parallel sweeps along a U. Rounded rectangular section with recessed end shoes.
    with at(p):
        sections = []
        for a in [j * P / 18 for j in range(19)]:
            sections.append(
                [
                    ((r + x) * cos(a), y, (r + x) * sin(a))
                    for x, y in rim(t, b, min(t, b) * 0.244, 3)
                ]
            )
        forms = [
            [(x, y, z - r * 0.799) for x, y, z in sections[0]],
            *sections,
            [(x, y, z - r * 0.799) for x, y, z in sections[-1]],
        ]
        skin(forms, c)
        for s in sides:
            box(
                (r * s, 0, -r * 0.795),
                (t * 1.035, b * 1.039, r * 0.253),
                gun,
                0.014,
                k=2,
            )
            box(
                (r * s, 0, -r * 0.986),
                (t * 0.952, b * 0.951, r * 0.167),
                chrome,
                0.012,
                k=2,
            )


def mag_clamp():
    # Portable clamp seats under a crane by its lifting eye.
    horseshoe((0, 0, 0.294), 0.272, 0.206, 0.243, "c13433")
    for s in sides:
        x = s * 0.272
        for j in range(5):
            ring_at = 0.148 + 0.042 * j
            gasket((x, 0, ring_at), 0.226, 0.26, 0.053, 0.021, copper, Z, 3, 6)
        box((x, 0.137, 0.248), (0.075, 0.067, 0.221), iron, 0.013)
        box((x, -0.144, 0.263), (0.043, 0.029, 0.19), gun)
        bolt((x, -0.164, 0.241), 0.014, Y, brass)
        socket("Pole_" + str(s + 1), (x, 0, 0.002))
    box((0, 0, 0.665), (0.228, 0.307, 0.167), gun, 0.031)
    ring((0, 0, 0.797), 0.089, 0.022, steel, Y, 16, 7)
    socket("Hoist", (0, 0, 0.869))
    flat_panel((0, -0.157, 0.662), 0.198, 0.121, 0.021, 0.019, orange)
    poly(
        [
            (-0.011, 0.708),
            (-0.046, 0.648),
            (-0.014, 0.648),
            (-0.026, 0.611),
            (0.044, 0.67),
            (0.012, 0.67),
            (0.041, 0.708),
        ],
        0.171,
        0.008,
        ink,
        F,
    )
    tube(
        [
            (-0.274, 0.154, 0.186),
            (-0.292, 0.23, 0.16),
            (-0.348, 0.293, 0.205),
            (-0.352, 0.281, 0.372),
            (-0.231, 0.26, 0.601),
            (-0.129, 0.218, 0.665),
            (-0.046, 0.146, 0.688),
        ],
        0.021,
        tire,
        n=8,
    )
    tube(
        [
            (0.271, 0.145, 0.263),
            (0.28, 0.211, 0.331),
            (0.273, 0.259, 0.457),
            (0.194, 0.246, 0.584),
            (0.051, 0.164, 0.632),
        ],
        0.017,
        red,
        n=8,
    )
    with part("Switch", (0.112, 0.043, 0.706)):
        cyl((0.134, 0.043, 0.706), 0.044, 0.039, brass, X, n=10)
        stick((0.149, 0.043, 0.706), (0.149, -0.052, 0.795), 0.017, steel)
        ell((0.149, -0.052, 0.795), 0.033, green, n=10)
    motion("Switch", "x", [-64, 0])
    note(clearance=["Switch"])
    edit(
        "Recast the hanging clamp as a rounded horseshoe with paired iron faces, wound copper coils, lifting eye and power switch"
    )


def pontoons():
    pickup_fit("Step_R", (0.913, -0.409, 0.498))
    # A shallow sled bolted either side of the prop shaft.
    for s in sides:
        x = 1.423 * s
        z = 0.409
        with at((x, 0, z)):
            lathe(
                O,
                [
                    (0.068, -2.21),
                    (0.154, -2.157),
                    (0.256, -2.041),
                    (0.31, -1.926),
                    (0.343, -1.631),
                    (0.339, 1.682),
                    (0.307, 1.909),
                    (0.179, 2.057),
                    (0.106, 2.074),
                ],
                "Rda7931",
                n=22,
                axis=Y,
            )
            for y in (-1.681, -0.633, 0.528, 1.696):
                lathe(
                    (0, y, 0),
                    [(0.332, -0.091), (0.353, -0.068), (0.353, 0.068), (0.33, 0.091)],
                    iron,
                    22,
                    Y,
                    False,
                    True,
                )
                for t in sides:
                    ring((0, y + 0.071 * t, 0), 0.347, 0.012, steel, Y, 22, 5)
                box((0, y, 0.358), (0.221, 0.161, 0.043), gun, 0.013)
                for t in sides:
                    bolt((t * 0.079, y, 0.383), 0.019, Z, steel)
                ring((s * 0.214, y, 0.273), 0.056, 0.016, gun, Y, 12, 6)
            tube(
                [
                    (s * 0.216, -1.679, 0.272),
                    (s * 0.282, -1.13, 0.234),
                    (s * 0.216, -0.635, 0.27),
                    (s * 0.272, -0.066, 0.234),
                    (s * 0.216, 0.524, 0.27),
                    (s * 0.298, 1.112, 0.223),
                    (s * 0.216, 1.697, 0.27),
                ],
                0.017,
                sand,
                n=7,
            )
            for y in (-1.17, 1.103):
                with at((s * 0.301, y, 0.158), (0, 1.055 * s, 0)):
                    cyl(O, 0.084, 0.022, gun, n=12)
                    cyl((0, 0, 0.033), 0.047, 0.052, "R303243", n=8)
                    bolt((0, 0, 0.068), 0.033, Z, steel)
            disk((0, 2.079, 0), 0.106, 0.026, gun, n=12)
            bolt((0, 2.102, 0), 0.039, Y, brass)
            socket("Float_" + ("R" if s > 0 else "L"))
        for y in (-0.633, 0.528):
            with at((0, y, 0), axes(F)):
                poly(
                    [
                        (s * 0.303, 0.184),
                        (s * 0.303, 0.1),
                        (s * 1.126, 0.1),
                        (s * 1.244, 0.184),
                        (s * 1.214, 0.247),
                        (s * 1.094, 0.184),
                    ],
                    0,
                    0.146,
                    gun,
                )
            box((s * 0.394, y, 0.302), (0.073, 0.131, 0.237), iron)
            box((s * 0.394, y, 0.402), (0.132, 0.162, 0.041), gun)
            for u in (-0.044, 0.044):
                bolt((s * 0.434, y + u, 0.311), 0.017, X, brass)
            box((s * 1.195, y, 0.223), (0.127, 0.164, 0.105), iron, 0.019)
    note(waterline=0.409)
    edit(
        "Set two tapered flotation bags outside the real wheel arches and added removable sled brackets, valve caps, band seats and slack lifelines"
    )


def gyroscope():
    pickup_fit("Deck", (0, 0, -0.001))
    guide_plate((0, 0, 0.038), (1.371, 0.66, 0.076), iron, 0.023)
    o = V((0, 0, 0.826))
    for s in sides:
        x = 0.615 * s
        with at((x, 0, 0), SIDE):
            poly(
                [
                    (-0.207, 0.069),
                    (-0.071, 0.874),
                    (0.045, 0.909),
                    (0.091, 0.847),
                    (0.226, 0.069),
                ],
                0,
                0.074,
                teal,
            )
            box((0, 0.148, 0), (0.318, 0.064, 0.176), navy)
        cyl((x, 0, 0.826), 0.122, 0.115, gun, X, n=16)
        bolt((s * 0.688, 0, 0.826), 0.062, X, brass)
    with part("Gimbal", o):
        with at(o):
            lathe(
                O,
                [
                    (0.459, -0.049),
                    (0.512, -0.049),
                    (0.534, -0.036),
                    (0.534, 0.036),
                    (0.512, 0.049),
                    (0.459, 0.049),
                ],
                "ce6831",
                32,
                Y,
                False,
                True,
            )
            ring((0, -0.051, 0), 0.492, 0.011, ivory, Y, 32, 5)
            for s in sides:
                cyl((s * 0.527, 0, 0), 0.046, 0.054, steel, X)
                cyl((0, 0, s * 0.493), 0.061, 0.142, gun)
                bolt((0, 0, s * 0.565), 0.036, Z, steel)
            with part("Inner", O):
                lathe(
                    O,
                    [
                        (0.31, -0.031),
                        (0.363, -0.031),
                        (0.389, -0.019),
                        (0.389, 0.021),
                        (0.367, 0.037),
                        (0.31, 0.037),
                    ],
                    gun,
                    28,
                    X,
                    False,
                    True,
                )
                for s in sides:
                    cyl((0, 0, s * 0.389), 0.033, 0.068, brass)
                    disk((0, s * 0.357, 0), 0.069, 0.121, brass)
                    bolt((0, s * 0.419, 0), 0.046, Y, gun)
                with part("Rotor", O):
                    disk(O, 0.071, 0.56, steel, n=14)
                    disk(O, 0.17, 0.138, teal, n=20)
                    for t in sides:
                        disk((0, t * 0.091, 0), 0.131, 0.049, brass, n=16)
                    ring(O, 0.239, 0.044, brass, Y, 24, 7)
                    for x, z in circle(5):
                        stick(
                            (x * 0.133, 0, z * 0.133),
                            (x * 0.223, 0, z * 0.223),
                            0.031,
                            teal,
                            0.021,
                        )
                    for t in sides:
                        disk((0, t * 0.23, 0), 0.083, 0.038, gun)
    motion("Gimbal", "x")
    motion("Inner", "y")
    motion("Rotor", "z")
    note(clearance=["Gimbal", "Inner", "Rotor"])
    source.model.info["install"]["sweep"] = ["Gimbal", "Inner"]
    edit(
        "Isolated two orthogonal gimbal axes around a brass rotor with separate spindle, bearing caps and tapered support cheeks"
    )


def suction():
    socket("Seal")
    lathe(
        O,
        [
            (0.283, 0.004),
            (0.303, 0.008),
            (0.315, 0.017),
            (0.284, 0.043),
            (0.249, 0.067),
            (0.198, 0.131),
            (0.119, 0.159),
            (0.082, 0.177),
        ],
        rubber,
        28,
    )
    ring((0, 0, 0.023), 0.301, 0.014, "R434653", Z, 26, 6)
    ring((0, 0, 0.111), 0.219, 0.015, "R373648", Z, 24, 6)
    cyl((0, 0, 0.189), 0.107, 0.089, teal, n=16)
    cyl((0, 0, 0.231), 0.122, 0.042, gun, n=16)
    for s in sides:
        box((0.076 * s, 0, 0.279), (0.041, 0.124, 0.126), teal, 0.012)
        bolt((0.107 * s, 0, 0.31), 0.03, X, steel)
    with part("Lever", (0, 0, 0.316)):
        cyl((0, 0, 0.316), 0.05, 0.101, gun, X, n=12)
        with at(rot=SIDE):
            poly(
                [
                    (-0.006, 0.352),
                    (0.243, 0.419),
                    (0.272, 0.359),
                    (0.219, 0.331),
                    (0.011, 0.293),
                ],
                0,
                0.081,
                orange,
            )
        box((0, 0.241, 0.394), (0.111, 0.161, 0.064), cherry, 0.023, (0.151, 0, 0))
        socket("Thumb", (0, 0.293, 0.423))
    motion("Lever", "x", [0, 65])
    tube(
        [
            (-0.05, 0, 0.184),
            (-0.159, 0, 0.191),
            (-0.236, -0.039, 0.218),
            (-0.263, -0.129, 0.213),
            (-0.238, -0.245, 0.159),
            (-0.137, -0.314, 0.145),
            (0.049, -0.336, 0.162),
        ],
        0.017,
        "256573",
    )
    for s in (-0.097, 0.053):
        cyl(
            (s, -0.336 if s > 0 else 0, 0.158 if s > 0 else 0.184),
            0.031,
            0.065,
            brass,
            X,
            n=8,
        )
    socket("Vacuum", (0.087, -0.336, 0.158))
    note(clearance=["Lever"])
    edit(
        "Rolled two sealing lips into the suction cup and seated the folding thumb lever above a vacuum hose with crimped connectors"
    )


def robot_arm():
    pickup_fit("Deck", (0, 0, -0.002))
    guide_plate((0, 0, 0.05), (0.73, 0.763, 0.1), gun, 0.029)
    cyl((0, 0, 0.142), 0.281, 0.083, iron)
    ring((0, 0, 0.153), 0.279, 0.016, steel)
    with part("Yaw", (0, 0, 0.204)):
        cyl((0, 0, 0.249), 0.27, 0.112, orange)
        for s in sides:
            x = s * 0.152
            with at((x, 0, 0), SIDE):
                poly(
                    [(-0.17, 0.244), (0.17, 0.244), (0.088, 0.47), (-0.098, 0.47)],
                    0,
                    0.057,
                    orange,
                )
                cyl((0, 0.423, 0), 0.122, 0.091, gun, n=14)
                bolt((0, 0.423, s * 0.053), 0.06, Z, brass)
        a, b, c, d = (
            (0, 0, 0.424),
            (0, -0.357, 1.211),
            (0, 0.613, 1.347),
            (0, 0.793, 1.139),
        )
        with part("Shoulder", a):
            beam(a, b, (0.181, 0.192), orange, 0.031)
            for s in sides:
                beam(
                    (s * 0.093, -0.057, 0.561),
                    (s * 0.093, -0.29, 1.09),
                    (0.012, 0.092),
                    gun,
                    0.007,
                )
            tube(
                [
                    (0, 0.103, 0.389),
                    (0, 0.108, 0.557),
                    (0, -0.151, 0.999),
                    (0, -0.211, 1.122),
                ],
                0.026,
                rubber,
            )
            cyl(b, 0.162, 0.383, gun, X)
            for s in sides:
                x = 0.175 * s
                cyl((x, b[1], b[2]), 0.129, 0.055, red, X)
                bolt((s * 0.217, b[1], b[2]), 0.063, X, steel)
            with part("Elbow", b):
                beam(b, c, (0.161, 0.187), orange, 0.024)
                tube(
                    [
                        (0, -0.356, 1.336),
                        (0, -0.248, 1.469),
                        (0, 0.449, 1.547),
                        (0, 0.568, 1.423),
                    ],
                    0.024,
                    rubber,
                )
                for s in sides:
                    box(
                        (s * 0.09, 0.173, 1.284),
                        (0.022, 0.47, 0.088),
                        iron,
                        0.011,
                        (0.14, 0, 0),
                    )
                    for j in range(3):
                        box(
                            (s * 0.102, 0.08 + 0.091 * j, 1.271 + 0.012 * j),
                            (0.009, 0.041, 0.06),
                            gold,
                            0.003,
                            (-0.084, 0, 0),
                        )
                cyl(c, 0.129, 0.289, gun, X, n=14)
                for s in sides:
                    bolt((s * 0.161, c[1], c[2]), 0.058, X, steel)
                with part("Wrist", c):
                    beam(c, d, 0.133, red, 0.014)
                    box(d, (0.422, 0.154, 0.145), gun, 0.023)
                    cyl((0, d[1], d[2] - 0.058), 0.049, 0.434, chrome, X, n=12)
                    for s in sides:
                        key = "Jaw_" + ("L" if s < 0 else "R")
                        with part(key, (s * 0.163, d[1], d[2])):
                            with at((s * 0.173, d[1], d[2]), scale=(s, 1, 1)):
                                poly(
                                    [
                                        (-0.041, -0.016),
                                        (0.039, -0.021),
                                        (0.056, -0.174),
                                        (0.007, -0.296),
                                        (-0.076, -0.298),
                                        (-0.026, -0.169),
                                    ],
                                    0,
                                    0.104,
                                    orange,
                                    F,
                                )
                                box(
                                    (-0.064, 0, -0.261),
                                    (0.038, 0.131, 0.109),
                                    rubber,
                                    0.012,
                                    (0, 0.387, 0),
                                )
                                bolt((0.013, 0.064, -0.109), 0.024, Y, steel)
                        motion(
                            key,
                            "x",
                            [-0.071, 0.01] if s > 0 else [-0.01, 0.071],
                            "slide",
                        )
                    socket("Grip", (0, d[1], d[2] - 0.245))
    for key, axis, limits in [
        ("Yaw", "y", [-39, 39]),
        ("Shoulder", "x", [-17, 7]),
        ("Elbow", "x", [-9, 37]),
        ("Wrist", "x", [-43, 22]),
    ]:
        motion(key, axis, limits)
    note(clearance=["Yaw", "Shoulder", "Elbow", "Wrist"])
    source.model.info["install"]["sweep"] = ["Yaw", "Shoulder", "Elbow", "Wrist"]
    edit(
        "Rebuilt the cargo arm with a slewing turret, nested shoulder, elbow and wrist and opposing padded fingers on a polished slide"
    )


def spin_deck():
    pickup_fit("Deck", (0, 0, -0.002))
    cyl((0, 0, 0.042), 0.561, 0.084, iron, n=28)
    ring((0, 0, 0.056), 0.542, 0.029, gun, n=28, k=6)
    for a, b in circle(16):
        ell((a * 0.493, b * 0.493, 0.103), 0.037, steel, n=8)
    box((0, -0.565, 0.06), (0.135, 0.192, 0.099), gun)
    disk((0, -0.676, 0.059), 0.047, 0.086, brass, n=8)
    cyl((0, -0.68, 0.059), 0.021, 0.217, red, X, n=10)
    with part("Turn", (0, 0, 0.161)):
        cyl((0, 0, 0.166), 0.719, 0.041, teal, n=32)
        lathe(
            O,
            [
                (0.672, 0.144),
                (0.707, 0.124),
                (0.73, 0.134),
                (0.743, 0.158),
                (0.743, 0.211),
                (0.721, 0.239),
                (0.698, 0.239),
                (0.691, 0.206),
            ],
            teal,
            32,
            Z,
            False,
            True,
        )
        ring((0, 0, 0.221), 0.73, 0.011, cream, Z, 32, 6)
        # Cut straight planks against the radius instead of clipping a square floor.
        for j, x in enumerate(row(9, 0.151)):
            lo = x - 0.072
            hi = x + 0.072
            path = [(u, sqrt(0.693**2 - u * u)) for u in [lo, x, hi]]
            poly(
                path + [(u, -v) for u, v in reversed(path)],
                0.209,
                0.051,
                board(tone(honey, [0.97, 0.901, 1.061, 1.018][j % 4])),
            )
            for s in sides:
                y = s * (min(path[0][1], path[-1][1]) - 0.041)
                cyl((x, y, 0.233), 0.011, 0.004, gun, n=7)
        for j in range(8):
            with at(rot=(0, 0, j * P * 0.25)):
                box(
                    (0, -0.734, 0.189),
                    (0.043, 0.022, 0.052),
                    gold if j % 2 else cream,
                    0.003,
                )
                socket("Edge_" + str(j), (0, -0.706, 0.229))
        pad(0.942, 0.942, 0.235)
    motion("Turn", "y")
    note(clearance=["Turn"])
    edit(
        "Cut nine planks to a circular profile on roller bearings with a rotation index, positive brake and moving load center"
    )


def cushion():
    pickup_fit("Deck", (0, 0, -0.002))
    guide_plate((0, 0, 0.048), (1.282, 1.192, 0.096), iron)
    # Three connected bellows. Only the soft fabric deforms with the plate.
    with part("Bellows", (0, 0, 0.097)):
        for j in range(3):
            z = 0.097 + j * 0.19
            press(
                (0, 0, z),
                [
                    (0, 1.084, 0.957, 0.199),
                    (0.017, 1.188, 1.131, 0.219),
                    (0.055, 1.277, 1.219, 0.268),
                    (0.107, 1.296, 1.237, 0.273),
                    (0.149, 1.278, 1.224, 0.24),
                    (0.185, 1.196, 1.116, 0.211),
                    (0.194, 1.097, 0.992, 0.197),
                ],
                "F57adac" if j != 1 else "F469494",
            )
            gasket((0, 0, z + 0.097), 1.291, 1.233, 0.269, 0.013, teal, Z)
    with part("Press", (0, 0, 0.667)):
        socket("FabricTop", (0, 0, 0.667))
        flat_panel((0, 0, 0.686), 1.19, 1.063, 0.053, 0.177, tire, Z)
        for j, x in enumerate(row(7, 0.149)):
            box(
                (x, 0, 0.741),
                (0.145, 0.994, 0.087),
                "Ff5cc90" if j % 2 else "Fe9bd85",
                0.037,
                k=2,
            )
        for s in sides:
            for t in sides:
                box(
                    (s * 0.411, t * 0.488, 0.741),
                    (0.099, 0.084, 0.075),
                    "Fbb6e44",
                    0.019,
                )
        pad(1.002, 0.877, 0.785)
    with at((0.123, -0.596, 0.052)):
        tube(
            [
                (0, 0.011, 0),
                (0, -0.093, 0.02),
                (0.086, -0.115, 0.116),
                (0.191, -0.126, 0.125),
                (0.244, -0.154, 0.116),
            ],
            0.027,
            rubber,
        )
        with at((0.219, -0.151, 0.111), (0, 0.209, 0)):
            gauge(O, 0.113)
            disk((0.126, 0, 0), 0.037, 0.062, brass, n=8)
            socket("Air", (0.131, -0.044, 0))
    motion("Press", "y", [-0.294, 0.113], "slide")
    note(
        clearance=["Press"],
        tethers=[dict(part="Bellows", end="FabricTop", length=0.57)],
    )
    source.model.info["install"]["sweep"] = ["Press"]
    edit(
        "Sewed piped canvas bellows under a segmented cushion with a working compression stroke and external inflation gauge"
    )


def earth_anchor():
    # A screw-in off-road ground anchor, with a continuous flight and an open eye.
    socket("Ground")
    cyl((0, 0, 0.381), 0.047, 0.712, gun, n=12)
    cyl((0, 0, 0.058), 0.005, 0.116, steel, n=10, r2=0.053)
    shapes = []
    for j in range(65):
        a = j * T / 16
        r = 0.156 - 0.083 * max(0, 1 - j / 12)
        h = 0.077 + j / 64 * 0.539
        shapes.append(
            [
                (u * cos(a), u * sin(a), h + v)
                for u, v in ((0.038, -0.018), (0.041, 0.018), (r, 0.009), (r, -0.011))
            ]
        )
    skin(shapes, steel)
    cyl((0, 0, 0.742), 0.088, 0.199, orange, n=10)
    cyl((0, 0, 0.818), 0.059, 0.503, iron, X, n=12)
    for s in sides:
        cyl((s * 0.247, 0, 0.818), 0.053, 0.214, red, X, 0.016, n=12)
        for v in (-0.071, -0.046, 0.043, 0.068):
            ring((s * 0.247 + v, 0, 0.818), 0.052, 0.006, wine, X, 10, 5)
    ring((0, 0, 0.973), 0.116, 0.032, gun, Y, 16, 7)
    cylinder_wall(0.863, 0.93, 0.034, 0.068, brass)
    socket("Tow", (0, 0, 1.047))
    edit(
        "Replaced the ship anchor with a helical ground auger and visible tow eye, turned handgrips and a steel point"
    )


def fan_drive():
    pickup_fit("Deck", (0, 0, -0.003))
    guide_plate((0, 0, 0.038), (1.244, 0.865, 0.076), gun, 0.024)
    for s in sides:
        x = s * 0.533
        for t in sides:
            stick((x, 0.339 * t, 0.078), (s * 0.492, 0.106 * t, 0.446), 0.043, gun)
        with at((x, 0, 0), SIDE):
            poly(
                [(-0.14, 0.063), (0.14, 0.063), (0.073, 0.392), (-0.075, 0.391)],
                0,
                0.071,
                teal,
            )
            bolt((0, 0.229, s * 0.041), 0.029, Z, steel)
    p = V((0, 0, 0.866))
    for y in (-0.193, 0.192):
        ring((0, y, p.z), 0.673, 0.041, orange, Y, 34, 7)
    for j in range(10):
        with at(p, (0, j * T / 10, 0)):
            stick((0, -0.198, 0.671), (0, 0.199, 0.671), 0.019, iron)
            stick((0, -0.199, 0.672), (0, -0.224, 0.121), 0.016, gun)
            if j % 2 == 0:
                stick((0, 0.199, 0.675), (0, 0.203, 0.077), 0.016, steel, n=7)
    for j in range(3):
        ring((0, -0.211, p.z), 0.251 + j * 0.137, 0.011, gun, Y, 24, 5)
        ring((0, 0.194, p.z), 0.236 + j * 0.147, 0.009, gun, Y, 24, 5)
    disk((0, -0.221, p.z), 0.162, 0.194, teal, b=0.029, n=18)
    disk((0, 0.205, p.z), 0.092, 0.058, gun, n=14)
    for i in range(3):
        ring((0, -0.213 + i * 0.036, p.z), 0.16, 0.009, steel, Y, n=16, k=6)
    bolt((0, -0.329, p.z), 0.056, Y, brass)
    with part("Rotor", p):
        disk(p, 0.126, 0.199, iron, n=16)
        for j in range(5):
            with at(p, (0, j * T / 5, 0)):
                # Pitch twists toward the root. Sections use consistent winding.
                section = []
                for z, x, ang, w in [
                    (0.083, 0, 0.56, 0.044),
                    (0.254, 0.035, 0.42, 0.082),
                    (0.491, 0.087, 0.233, 0.094),
                    (0.563, 0.093, 0.191, 0.073),
                    (0.599, 0.108, 0.156, 0.033),
                ]:
                    section.append(
                        [
                            (
                                x + w * u * cos(ang) - 0.018 * v * sin(ang),
                                0.016 * v * cos(ang) + w * u * sin(ang),
                                z,
                            )
                            for u, v in circle(8)
                        ]
                    )
                skin(section, ivory)
                tube(
                    [
                        (x + 0.082 * cos(a), 0.082 * sin(a), z)
                        for z, x, a in [
                            (0.283, 0.042, 0.415),
                            (0.489, 0.086, 0.234),
                            (0.529, 0.089, 0.203),
                        ]
                    ],
                    0.008,
                    red,
                )
    motion("Rotor", "z")
    note(clearance=["Rotor"])
    socket("Wake", (0, 0.24, 0.866))
    edit(
        "Twisted the five fan blades through cambered sections, isolated the rotor behind two guards and built a trussed load bed mount"
    )


def ramp():
    # Bolt to the open flatbed. The tip rolls on the road in the deployed pose.
    pickup_fit("Deck", (0, -1.413, 0), carrier=6)
    flat_panel((0, -0.353, 0.023), 1.299, 0.547, 0.042, 0.049, gun, Z)
    for x in row(9, 0.143):
        box((x, -0.361, 0.047), (0.086, 0.412, 0.019), iron, 0.007)
    for s in sides:
        for y in (-0.539, -0.103):
            bolt((s * 0.578, y, 0.049), 0.023, Z, steel)
        box((s * 0.647, -0.123, 0.048), (0.083, 0.268, 0.078), iron)
        cyl((s * 0.647, 0, 0.069), 0.051, 0.081, gun, X, n=12)
        bolt((s * 0.693, 0, 0.069), 0.031, X, brass)
    h = 0.069
    length = 2.403
    roll = 0.082
    angle = -asin((0.863 + h - roll - 0.003) / length)
    with part("Ramp", (0, 0, h)):
        with at((0, 0, h), (angle, 0, 0)):
            for s in sides:
                x = 0.54 * s
                cyl((x, 0, 0), 0.061, 0.118, steel, X, n=14)
                box((x, length * 0.499, 0), (0.104, length, 0.103), "c66a31", 0.013)
                for y in (0.406, 1.333, 2.132):
                    box((x + 0.053 * s, y, 0), (0.014, 0.287, 0.048), cream, 0.005)
                cyl((x, length, 0), roll, 0.147, rubber, X, n=14)
                cyl((x, length, 0), 0.051, 0.159, steel, X, n=12)
                bolt((x + 0.091 * s, length, 0), 0.024, X, gun)
                socket("Toe_" + ("L" if s < 0 else "R"), (x, length, 0))
                box((s * 0.258, 1.21, 0.001), (0.483, 2.249, 0.047), gun, 0.011)
            for j in range(14):
                y = 0.163 + j * 0.159
                box((0, y, 0.041), (1.052, 0.052, 0.034), steel, 0.007)
                for s in sides:
                    bolt((s * 0.511, y, 0.061), 0.014, Z, iron)
            safety_patch((0, 2.338, 0.002), 1.017, 0.071, gold, ink, 8)
    motion("Ramp", "x", [0, round(90 - degrees(angle), 5)])
    note(clearance=["Ramp"], toe_radius=roll)
    source.model.info["install"]["sweep"] = ["Ramp"]
    edit(
        "Lengthened a folding ramp to reach the road from truck 0006 with side rollers, return hinge and transverse anti-slip treads"
    )
