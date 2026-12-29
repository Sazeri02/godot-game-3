"""Workshop salvage. The same nuts, castings and badges survive from the build bench."""

from fracture15 import *


def punctured_radial():
    tire = Original(
        25,
        "Flat on one sidewall",
        "Slumped the block tread and flared the sidewalls beside a bent roofing nail. The rim stays round, the axle socket stays at its centre and three tread blocks have torn free",
    )

    def flat(v):
        x, y, z = v
        compression = soften((-z - 0.157) / 0.198)
        return (
            x * (1 + 0.327 * compression),
            y * (1 + 0.139 * compression),
            max(-0.267 + 0.014 * z, z + 0.087 * compression),
        )

    with loose("Tire", (-0.025, 0.044), (0, 0, -0.981), kind="settle"):
        tire.take("Spin", range(77), skip=[33, 35, 38], bend=flat)
        tire.take("Spin", range(77, 105))
    z = -min(flat(v)[2] for v in tire.vertices("Spin", range(77)))
    socket("Axle", (-0.025, 0.044, z))
    for j, k in enumerate([33, 35, 38]):
        tire.drop(
            "Tread" + str(j),
            (-0.004 + 0.128 * j, -0.227 + 0.061 * sin(j * 4)),
            (1.462, 0.818, 0.175 + 1.511 * j),
            "Spin",
            [k],
            kind="bounce",
        )
    p = V((0.134, -0.297, 0.016))
    q = V((0.223, -0.364, 0.018))
    stick(p, V((0.082, -0.196, 0.053)), 0.008, gun, 0.002, n=6)
    stick(p, q, 0.008, gun, n=6)
    cyl(q, 0.018, 0.008, chrome, q - p, n=10)
    fragments(
        (0.069, -0.213, 0), 0.329, 0.284, 11, [rubber, "R353341"], 0.031, 0.016, 53
    )


def snapped_spokes():
    cart = Original(
        35,
        "Rim cracked and spindles missing",
        "Cut a chord through the iron tyre and wooden felloes. Broke three spokes at different lengths, scattered the stubs and left the ferrules on the hub",
    )
    cut = plane((0.058, 0.061, 1), -0.354, board("ecbb7d"))
    with loose("Rim", (-0.139, 0.227), (0, -1.432, -0.374), kind="settle"):
        cart.take("Spin", skip=[23, 25, 27], cut=cut)
        for j, k in enumerate([23, 25, 27]):
            line = plane((0, 0.17, 1), -0.137 - 0.053 * j, board(honey))
            cart.take("Spin", [k], cut=line)
    cart.drop(
        "Arc",
        (0.036, -0.36),
        (0, -1.557, 0.218),
        "Spin",
        range(13),
        center=(0, 0, -0.433),
        cut=invert(cut),
    )
    for j, k in enumerate([23, 25, 27]):
        cart.drop(
            "Spoke" + str(j),
            (0.464 + 0.05 * j, 0.263 - 0.182 * j),
            (0, -1.428, 0.337 - 0.642 * j),
            "Spin",
            [k],
            center=(0, 0.12 * (j - 1), -0.319),
            cut=plane((0, -0.17, -1), 0.137 + 0.053 * j, board(honey)),
        )
    fragments(
        (0.147, -0.201, 0),
        0.508,
        0.253,
        17,
        [board("cf8b4d"), board(honey)],
        0.05,
        0.019,
        17,
    )


def damper_failure():
    shock = Original(
        45,
        "Split shock and bowed spring",
        "Split the red coil through a turn and bowed the lower spring against its seat. The polished rod has pulled out of the oily damper. A seal, sleeve and small fasteners lie between the halves",
    )
    cut = plane((0.12, 0.053, 1), 0.289, steel)

    def wiggle(v):
        return v.x, v.y + 0.071 * soften((v.z - 0.162) / 0.127), v.z

    with loose("Strut", (-0.21, 0.041), (-1.548, 0.043, -1.691), origin=(0, 0, 0.121)):
        shock.take()
        shock.take("Spring0", cut=plane(-cut[0], -cut[1], None), bend=wiggle)
    with loose(
        "Piston", (0.275, -0.012), (-1.558, -0.206, -1.086), origin=(0, 0, 0.421)
    ):
        shock.take("Stroke", skip=[7])
        shock.take("Spring0", cut=cut)
    shock.drop(
        "Seal", (0.051, -0.177), (0.1, 0.076, 0.031), "Stroke", [7], kind="bounce"
    )
    pool(
        "Fluid",
        (0.084, -0.056),
        0.249,
        0.147,
        "J342536",
        0.009,
        -0.262,
        18,
        8,
        "J826a65",
    )
    screws((-0.008, -0.169), 0.116, 4)


def loose_leaf_pack():
    spring = Original(
        49,
        "Spring clamp off",
        "Unstacked all six leaves in order. The longest carries both sleeved eyes while both U-bolts, their nuts, centre bolt and saddle have fallen clear of the pack",
    )
    for i in range(6):
        parts = [0, 6, 7, 8, 14, 15, 16] if i == 0 else [i]
        spring.drop(
            "Leaf" + str(i),
            (-0.062 + 0.038 * i, 0.441 - 0.191 * i),
            (0.017, 0.075, i * 0.036 - 0.131),
            pick=parts,
            kind="settle",
        )
    for j, k in enumerate([11, 19]):
        spring.drop(
            "Clip" + str(j),
            (-0.647 + 0.157 * j, -0.388 - 0.192 * j),
            (0, -1.555, -0.071 + j * 0.591),
            pick=[k],
        )
        for m in range(2):
            spring.drop(
                "Nut%d%d" % (j, m),
                (-0.467 + 0.563 * j, -0.581 - 0.072 * m),
                (0.046, 0.174, 0.671 * m),
                pick=[k + 1 + m],
                kind="bounce",
            )
    for key, k, p in [
        ("KeeperL", 9, (-0.622, -0.139)),
        ("KeeperR", 17, (0.664, -0.239)),
        ("Clamp", 22, (0.539, -0.548)),
        ("Saddle", 23, (0.684, 0.026)),
    ]:
        spring.drop(key, p, (0.017, 0.047, -0.218), pick=[k] if k == 22 else [k, k + 1])


def oil_leak():
    engine = Original(
        60,
        "Oil pan breached",
        "Broke the right exhaust header away from the V8, warped the lower sump and let the drain plug and scored piston roll into a wide patch of oil. The pulleys remain on the belt",
    )

    def dent(v):
        t = soften((v.x + 0.125) / 0.239) * soften((0.168 - v.z) / 0.07)
        return v.x - 0.091 * t, v.y + 0.023 * t, v.z + 0.048 * t

    with loose("Block", (-0.191, 0.193), (0.038, 0.132, -0.132), kind="settle"):
        engine.take(skip=range(126, 132), bend=dent)
        engine.take(["OutputShaft", "Crank", "Dynamo", "Pump", "Blower"])
        for x, z in [(0, 0.252), (-0.171, 0.391), (0.162, 0.398), (0, 0.634)]:
            cyl((x, -0.439, z), 0.028, 0.212, steel, Y, n=12)
            ring(
                (x, -0.443, z),
                (0.105 if z == 0.252 else 0.058),
                0.019,
                gun,
                Y,
                n=17,
                k=6,
            )
        cyl((0, 0.381, 0.252), 0.036, 0.119, steel, Y, n=12)
        ring((0, -0.543, 0.634), 0.064, 0.014, gun, Y, n=15, k=6)
        for x in (-0.114, 0, 0.114):
            cyl((x, -0.274, 0.819), 0.014, 0.042, brass, Y, n=8)
        for y in (-0.206, -0.058, 0.09, 0.238):
            cyl((0.308, y, 0.426), 0.039, 0.056, gun, (1, 0, -0.8), n=14)
            cyl((0.333, y, 0.406), 0.027, 0.016, ink, (1, 0, -0.8), n=14)
    engine.drop("Exhaust", (0.593, 0.072), (0.089, 1.022, -0.476), pick=range(126, 132))
    with loose("Piston", (0.217, -0.509), (-1.148, 0.012, -1.137), kind="roll"):
        turned(
            O,
            [
                (0.071, 0),
                (0.079, 0.009),
                (0.079, 0.11),
                (0.074, 0.12),
                (0.064, 0.12),
                (0.061, 0.034),
            ],
            chrome,
            n=20,
        )
        for z in (0.017, 0.03, 0.043):
            ring((0, 0, z), 0.079, 0.005, gun, n=16, k=5)
        cyl((0, 0, 0.083), 0.017, 0.161, steel, X, n=12)
    pool(
        "Oil", (0.017, -0.286), 0.899, 0.455, "J342333", 0.021, 0.092, 68, 12, "J8c7682"
    )
    with loose("Drain", (-0.006, -0.741), (-1.532, -0.142, 0.721), kind="bounce"):
        cyl(O, 0.026, 0.026, steel, n=6)
        cyl((0, 0, 0.036), 0.015, 0.046, gun, n=10)
        for z in (0.024, 0.033, 0.042, 0.051):
            cyl((0, 0, z), 0.018, 0.004, chrome, n=8)
    screws((0.428, -0.456), 0.34)


def splintered_flatbed():
    deck = Original(
        67,
        "Three broken boards",
        "Broke three adjacent pine boards across staggered grain lines and buckled the near edge rail. Each torn end keeps the old paint, wood grain, bolts and matching splinters",
    )
    with at((0, 0.371, 0)):
        deck.take(skip=[*range(51, 64), 81])
        deck.take(
            pick=[81],
            bend=lambda v: (
                v.x,
                v.y - 0.074 * soften((0.391 - abs(v.x)) / 0.327),
                v.z - 0.059 * soften((0.439 - abs(v.x)) / 0.327),
            ),
        )
        for j, (lo, hi) in enumerate([(51, 54), (54, 59), (59, 64)]):
            x = -0.32 + 0.2135 * j
            slope = (0.691, -0.459, 0.352)[j]
            q = (0.048, 0.297, -0.233)[j]
            cut = plane((slope, 1, 0.196), q + slope * x + 0.031, board("f8c279"))
            deck.take(pick=range(lo, hi), cut=cut)
            for k in range(7):
                a = x - 0.089 + 0.0298 * k
                y = q + slope * (x - a)
                stick(
                    (a, y + 0.044, 0.16),
                    (
                        a + 0.01,
                        y - 0.056 - 0.069 * cos(2.47 * k + j) ** 2,
                        0.132 + 0.057 * cos(j * k),
                    ),
                    0.021,
                    board("dc9951"),
                    0.002,
                    n=5,
                )
    for j, (lo, hi) in enumerate([(51, 54), (54, 59), (59, 64)]):
        x = -0.32 + 0.2135 * j
        slope = (0.691, -0.459, 0.352)[j]
        q = (0.048, 0.297, -0.233)[j]
        cut = plane((slope, 1, 0.196), q + slope * x + 0.031, board("f8c279"))
        deck.drop(
            "Plank" + str(j + 2),
            (-0.889 + 0.737 * j, -0.921 - 0.188 * (j % 2)),
            (0.084, 0.082, (-0.89, -1.396, -0.447)[j]),
            pick=range(lo, hi),
            center=(x, (q - 0.87) * 0.5, 0.166),
            cut=invert(cut),
        )
    fragments(
        (-0.123, -0.651, 0),
        0.751,
        0.663,
        27,
        [board("c28d57"), board("d69b60")],
        0.122,
        0.026,
        98,
    )


def cart_axle_break():
    wagon = Original(
        82,
        "Right axle lost",
        "Kept the tailgate, tongue stand and left wheel on the tipped garden cart. The broken axle stub stays in the loose right hub. A plank and reflector have come away from the low side",
    )
    cut = plane((1, -0.177, 0.136), 0.651, steel)
    with loose("Cart", (-0.233, 0.341), (0.019, 0.228, -0.317), kind="settle"):
        wagon.take(skip=[31, 41, 68, 151])
        wagon.take(pick=[31], cut=invert(cut))
        wagon.take(["Wheel_L1", "Stand"])
        wagon.take("Gate", skip=[4, 5, 8, 9, 10])
        with at((0, -0.008, 0)):
            wagon.take("Gate", [4, 5, 8, 9, 10])
        cyl((0, -1.677, 0.495), 0.011, 0.039, gun, n=8)
        cyl((0, -1.849, 0.433), 0.026, 0.049, steel, Y, n=8)
        cyl((-0.723, 0.161, 0.259), 0.042, 0.136, gun, X, n=12)
        for x in (-0.414, 0.414):
            stick((x, 0.662, 0.635), (x, 0.742, 0.632), 0.027, gun, n=8)
    with loose(
        "LooseWheel",
        (1.114, -0.226),
        (0.277, -1.489, 0.395),
        origin=(0.833, 0.161, 0.259),
        kind="roll",
    ):
        wagon.take("Wheel_R1")
        wagon.take(pick=[31, 41], cut=cut)
        cyl((0.722, 0.161, 0.259), 0.042, 0.135, gun, X, n=12)
    wagon.drop("Slat", (0.747, -1.033), (0.025, -1.559, -0.761), pick=[151])
    wagon.drop(
        "Reflector",
        (0.912, 0.376),
        (1.504, 0.093, 0.652),
        pick=[68],
        paint={"Lef5436": "Jb63824"},
        kind="bounce",
    )
    screws((0.74, -0.496), 0.312, 7)
    fragments(
        (0.534, -0.87, 0),
        0.644,
        0.56,
        9,
        [board("759453"), board(honey)],
        0.083,
        0.021,
        47,
    )


def winch_overrun():
    winch = Original(
        108,
        "Wire rope birdnest",
        "Fed the red cable through its fairlead and wound a loose double loop beside the motor. The free end exposes five steel strands and a separate brass hook on the ground",
    )
    with at((-0.235, 0.292, 0)):
        winch.take()
        for x in (-0.331, 0.331):
            cyl((x, 0, 0.22), 0.079, 0.012, gold, X, n=12)
        with part("Winch", (0, 0, 0.22)):
            winch.take("Drum")
        role("Winch", "settle")
    pts = [
        (-0.107, 0.221, 0.126),
        (-0.115, 0.072, 0.159),
        (-0.105, -0.061, 0.104),
        (-0.079, -0.172, 0.051),
        (-0.021, -0.291, 0.037),
    ]
    for j in range(62):
        a = -2.704 + j * 0.204
        q = 0.272 - 0.052 * j / 62
        pts.append(
            (
                0.211 + cos(a) * q,
                -0.204 + sin(a) * q,
                0.025 + 0.009 * (1 + sin(a * 3)) + 0.051 * soften((j - 29) / 3),
            )
        )
    pts.extend(
        [
            (0.148, -0.411, 0.085),
            (0.376, -0.466, 0.067),
            (0.574, -0.33, 0.039),
            (0.676, -0.221, 0.029),
        ]
    )
    tube(pts, 0.022, "d84b32", n=8)
    for j, (y, z) in enumerate(circle(5)):
        tube(
            [
                pts[-1],
                (0.713, -0.166 + 0.026 * y, 0.036 + 0.019 * z),
                (0.782 - 0.032 * j, -0.105 + 0.061 * y, 0.056 + 0.044 * z),
            ],
            0.0048,
            chrome,
            n=5,
        )
    with loose("Hook", (-0.257, -0.271), (0.167, 0.077, -0.469), kind="bounce"):
        arc(O, 0.077, 0.022, brass, 0.17, 5.561, axis=Z)
        stick((0.071, 0.021, 0), (0.097, 0.11, 0), 0.022, brass, n=8)
        ring((0.096, 0.121, 0), 0.029, 0.011, steel, n=10, k=5)
        stick((0.049, -0.058, 0), (0.085, 0.066, 0), 0.006, gun, n=5)


def folded_bumper():
    bumper = Original(
        162,
        "Bent corner impact",
        "Rolled the outer chrome return back around the right overrider. One rubber strip and its screws are loose and the numbered 1954 plate lies face up below the beam",
    )

    @sectioned(0, [0.39, 0.49, 0.56, 0.65, 0.74, 0.82, 0.99])
    def fold(v):
        x, y, z = v
        t = soften((x - 0.36) / 0.776)
        return x - 0.264 * t, y + 0.467 * t, z + 0.111 * t

    with loose("Beam", (-0.049, 0.19), (-0.27, 0.071, -0.052), kind="settle"):
        bumper.take(skip=[18, 19, 20, *range(24, 33)], bend=fold)
        for j in range(5):
            z = -0.057 + 0.031 * j
            pts = [
                fold(V((x, -0.276 + 0.022 * sin(x * 8), z)))
                for x in (0.489, 0.571, 0.612)
            ]
            tube(pts, 0.0051, gun, n=5)
    bumper.drop("Strip", (0.637, -0.322), (-1.468, 0.124, -0.864), pick=[18, 19, 20])
    bumper.drop(
        "Number",
        (-0.052, -0.331),
        (-1.521, -0.018, -0.183),
        pick=range(24, 33),
        kind="bounce",
    )
    screws((0.463, -0.297), 0.212, 5)


def buckled_radiator():
    rad = Original(
        166,
        "Grille pushed in",
        "Dished the diamond mesh toward the motor and kinked the upper chrome frame. The enamel number eight badge hangs on a bent pin and a brace has fallen free",
    )

    @sectioned(
        0, [-0.448, -0.316, -0.221, -0.117, 0.001, 0.102, 0.21, 0.298, 0.417, 0.47]
    )
    def warp(v):
        x, y, z = v
        q = soften((0.502 - abs(x - 0.117)) / 0.518) * soften((z - 0.094) / 0.248)
        return (
            x - 0.092 * q * (z - 0.261),
            y + 0.236 * q,
            z - 0.181 * q * soften((z - 0.137) / 0.51),
        )

    with loose("Panel", (-0.013, 0.101), (-0.074, 0.031, 0.086), kind="settle"):
        rad.take(skip=[44, 45, 46, 47, 48, 49, 50], bend=warp)
        with at((0, 0.012, 0)):
            rad.take(pick=[44, 48])
        stick(
            warp(V((-0.097, -0.129, 0.462))), (-0.083, -0.211, 0.417), 0.013, steel, n=8
        )
        with at((-0.09, -0.02, -0.066), (0.045, 0.159, 0.082)):
            rad.take(pick=[49, 50])
        for z in (0.149, 0.608):
            cyl((0.442, -0.124, z), 0.013, 0.142, ink, F, n=8)
    rad.drop("Brace", (0.28, -0.312), (-1.428, 0.086, -1.636), pick=[45, 46, 47])
    screws((-0.117, -0.341), 0.308, 5)


def light_bar_out():
    bar = Original(
        173,
        "Shattered lens bar",
        "Snapped the extruded casing through a vacant reflector. Darkened the remaining lenses, exposed the red and black leads at both ends and scattered amber glass by the loose foot",
    )
    cut = plane((1, 0.232, -0.227), 0.146, gun)
    dark = {"Lffa145": "Jec9c45", "Lfff8ce": "Jffe6ad"}
    with loose(
        "Housing",
        (-0.196, 0.106),
        (-0.387, 0.171, 0.083),
        origin=(-0.189, 0, 0.153),
        kind="settle",
    ):
        bar.take(pick=range(6))
        cyl((-0.578, 0, 0.161), 0.029, 0.092, steel, X, n=12)
        bar.take("Tilt", cut=invert(cut), skip=[23, 24, 25], paint=dark)
        for j, c in enumerate([red, ink]):
            z = 0.145 + 0.043 * j
            curl(
                [(0.157, 0, z), (0.251, -0.026, z + 0.016), (0.314, -0.099, z - 0.047)],
                0.011,
                c,
                n=6,
            )
            stick(
                (0.309, -0.096, z - 0.045),
                (0.337, -0.106, z - 0.048),
                0.005,
                "Mba6d43",
                n=6,
            )
    with loose(
        "Lens", (0.432, -0.093), (-0.986, 0.115, -0.367), origin=(0.365, 0, 0.149)
    ):
        bar.take(pick=range(6, 12))
        cyl((0.578, 0, 0.161), 0.029, 0.092, steel, X, n=12)
        bar.take("Tilt", cut=cut, skip=[23, 24, 25, 33, 34], paint=dark)
        for j, c in enumerate([red, ink]):
            z = 0.146 + 0.041 * j
            curl(
                [
                    (0.216, -0.009, z),
                    (0.161, 0.008, z - 0.013),
                    (0.131, 0.018, z - 0.056),
                ],
                0.01,
                c,
                n=6,
            )
    bar.drop(
        "Reflector", (0.044, -0.208), (-1.56, 0.098, 0.098), "Tilt", [23], kind="bounce"
    )
    fragments(
        (0.287, -0.182, 0),
        0.448,
        0.202,
        25,
        ["Jec9c45", "Hffe6ad", "Hf3d396"],
        0.028,
        0.009,
        64,
        spec=white,
    )


def prop_strike():
    prop = Original(
        193,
        "Damaged propeller",
        "Pressed both orange hoops inward at the strike point. Sheared two blade tips across the painted stripe, bent the guard stays and pulled the front bearing cap off the rotor",
    )

    def strike(v):
        x, y, z = v
        q = soften((x + 0.182) / 0.618) * soften((z - 0.988) / 0.504)
        return x - 0.079 * q, y + 0.123 * q, z - 0.242 * q

    with at((-0.036, 0.26, 0)):
        prop.take(pick=range(13))
        with part("Hoop", (0, 0, 0.866)):
            prop.take(pick=range(13, 52), bend=strike)
        role("Hoop", "settle")
        prop.take("Rotor", skip=[1, 2, 3, 4, 11])
        cyl((0, 0, 0.866), 0.066, 0.371, gun, Y, n=16)
        for j, (n, d) in enumerate(
            [((-0.326, 0.224, 1), 1.157), ((1, 0.014, -0.149), 0.168)]
        ):
            k = 1 + j * 2
            prop.take("Rotor", [k, k + 1], cut=invert(plane(n, d, "d9bd91")))
    for j, (n, d, p, rot) in enumerate(
        [
            ((-0.326, 0.224, 1), 1.157, (-0.348, -0.524), (1.33, 0.053, -1.132)),
            ((1, 0.014, -0.149), 0.168, (0.344, -0.442), (1.579, 0.066, 0.316)),
        ]
    ):
        k = 1 + j * 2
        prop.drop(
            "Blade" + str(j), p, rot, "Rotor", [k, k + 1], cut=plane(n, d, "d9bd91")
        )
    prop.drop(
        "Cap", (0.754, -0.154), (-1.448, 0.192, -0.378), "Rotor", [11], kind="roll"
    )
    fragments(
        (0.15, -0.342, 0),
        0.946,
        0.484,
        24,
        [ivory, red, board(honey)],
        0.046,
        0.016,
        32,
    )
    screws((0.039, -0.471), 0.282, 4)
