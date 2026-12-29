"""Valley freight sheds, hangars and lockups.
The drive aisle and loading deck serve different purposes. Dock heights are
the vehicle's Deck datum. Stage names mark the centre-bottom of each load.
"""

from riverside import *

post_blue = gloss("245389")
ice = "a2ccce"
co_op = board("33764e")
old_indigo = board("344760")
rails_red = "983528"
deck_top = {
    1: 0.863,
    2: 0.823,
    3: 0.774,
    4: 0.852,
    5: 0.851,
    6: 0.863,
    14: 1.269347,
    18: 0.866736,
}
tail = {
    1: 2.3065,
    2: 1.936,
    3: 2.0815,
    4: 2.20862,
    5: 2.711,
    6: 2.79201,
    14: 3.435,
    18: 1.933,
}


def berth(
    x, y, level, i, carrier, cargo, width, ledge=2.246, paint=post_blue, safety=True
):
    port = "Dock_" + str(i)
    label = "Stage_" + str(i)
    car = "Berth_" + str(i)
    with at((x, y, 0)):
        low_dock((0, -0.021, 0), width, ledge, level, paint)
        if i == 1:
            socket("Entry", (0, -ledge, level))
        socket(label, (0, -ledge * 0.541, level))
        socket(car, (0, -ledge - tail[carrier] - 0.221, 0))
        source.model.info.setdefault("berths", {})[port] = dict(
            carrier=carrier, cargo=cargo, truck=car, stage=label, travel=ledge + 2.226
        )
        if safety:
            for s in sides:
                with at((s * (width * 0.5 - 0.219), -0.5 * ledge, level)):
                    for t in sides:
                        box(
                            (0, 0.393 * t * ledge, 0.451),
                            (0.102, 0.112, 0.933),
                            signal,
                            0.026,
                        )
                        box(
                            (0, 0.393 * t * ledge, 0.619),
                            (0.108, 0.12, 0.163),
                            gun,
                            0.007,
                        )
                    tube(
                        [
                            (0, -0.399 * ledge, 0.595),
                            (0, -0.399 * ledge, 0.897),
                            (0, -0.32 * ledge, 1.037),
                            (0, 0.32 * ledge, 1.037),
                            (0, 0.399 * ledge, 0.897),
                            (0, 0.399 * ledge, 0.595),
                        ],
                        0.062,
                        signal,
                        n=9,
                    )
    return port


def dry_dock(
    x,
    d,
    i,
    carrier,
    cargo,
    color,
    width=3.712,
    height=3.767,
    ledge=2.246,
    trim=creamery,
    n=13,
    sign=None,
):
    z = deck_top[carrier]
    k = berth(x, -d * 0.5, z, i, carrier, cargo, width + 0.713, ledge, color)
    with at((x, -d * 0.5, z)):
        for s in sides:
            box(
                (s * (width * 0.5 + 0.273), -0.152, height * 0.5),
                (0.197, 0.317, height),
                rubber,
                0.024,
            )
            box(
                (s * (width * 0.5 + 0.273), -0.308, height * 0.627),
                (0.136, 0.036, 0.551),
                trim,
                0.008,
            )
        with at(sign or O):
            flat_panel((0, -0.167, height + 0.662), 1.304, 0.691, 0.149, 0.076, color)
            digits((0.022, -0.257, height + 0.658), "0" + str(i), 0.454, trim, r=0.063)
            for x0 in [-0.597, 0.597]:
                bolt((x0, -0.232, height + 0.65), 0.046, F, tin)
    return sectional(x, width, height, color, i, port=k, band=trim, n=n, freight=True)


def stair_exit(x, y, z, c=post_blue, w=1.773, rot=0, name="Staff", driver="Door"):
    with at((x * cos(rot), y + x * sin(rot), 0), rot=(0, 0, rot)):
        box((0, -0.806, z * 0.5), (w, 1.611, z), basalt, 0.024)
        for t in sides:
            with at((t * (w * 0.5 - 0.067), -0.827, z), rot=(0, 0, P * 0.5)):
                garden_rail(1.48, 0.971, c, "tube")
        yard_steps((0, -1.628, 0), w, z, round(z / 0.163), z * 1.942, c, sillstone)
    return entry(x, 1.292, c=c, key=name, name=driver, stepstone=False)


def envelope(p, k=1, c=ivory):
    with at(p, scale=k):
        flat_panel(O, 1.601, 1.014, 0.138, 0.078, c)
        for s in sides:
            beam((s * 0.75, -0.069, 0.445), (0, -0.072, -0.094), 0.069, petrol, 0.008)
            beam(
                (s * 0.737, -0.069, -0.451),
                (s * 0.232, -0.069, 0.061),
                0.053,
                petrol,
                0.007,
            )


def mail_shelf(p, index):
    with at(p):
        for s in sides:
            for t in sides:
                box(
                    (s * 1.661, t * 0.441, 1.521),
                    (0.113, 0.142, 3.042),
                    post_blue,
                    0.012,
                )
        for j in range(4):
            z = 0.183 + 0.777 * j
            box((0, 0, z), (3.45, 0.923, 0.097), tin, 0.012)
            box((0, -0.467, z), (3.42, 0.053, 0.071), petrol, 0.007)
            for k, x in enumerate(row(4, 0.767)):
                if (7 * index + k + 2 * j) % 5 == 2:
                    continue
                with at(
                    (x, -0.092, z + 0.052), rot=(0, 0, rng().uniform(-0.157, 0.152))
                ):
                    size = rng().uniform(0.402, 0.718)
                    h = rng().uniform(0.308, 0.582)
                    box(
                        (0, 0, h * 0.5), (size, 0.646, h), stain("c99a62", 0.177), 0.026
                    )
                    box(
                        (0.031, 0, h * 0.5),
                        (0.079, 0.656, h + 0.004),
                        tone("f6c499", 0.932),
                        0.004,
                    )
                    box(
                        (size * 0.29, -0.325, h * 0.531),
                        (0.159, 0.009, 0.102),
                        quartz,
                        0,
                    )
        box((0, 0, 3.051), (3.518, 1.341, 0.148), post_blue, 0.017)
        box((0, -0.59, 2.971), (3.103, 0.14, 0.071), "Lffdf99", 0.009)


def sorting_office():
    edit(
        "Cut three working shutter bays and matched each staging platform to the parcel van. Wrapped the mail hall in a clerestory, with a winged envelope over dispatch, an enclosed sorting loft and a separate staff stair on the alley."
    )
    w, d, h, z = 17.012, 11.746, 6.991, deck_top[5]
    plinth(w, d, z, "899098")
    face = [
        dry_dock(
            x,
            d,
            i,
            5,
            cargo,
            post_blue,
            3.847,
            3.636,
            trim=creamery,
            sign=(0, -1.881, 0.126),
        )
        for i, (x, cargo) in enumerate(zip(row(3, 5.463), [349, 267, 263]), 1)
    ]
    face += tall_lights([-5.441, 5.441], 4.409, 4.962, 1.231, post_blue, 5, 2)
    side = tall_lights(list(row(4, 2.758)), 2.126, 4.981, 1.221, post_blue, 2, 2)
    west = tall_lights([-3.57, -0.674, 2.227], 2.124, 1.305, 2.654, oldwhite, 3, 3)
    back = tall_lights([-3.631, 1.071, 5.756], 3.661, 2.771, 2.951, post_blue, 4, 3)
    back += [stair_exit(-6.996, d * 0.5, z, post_blue, 2.196, P)]
    level(
        w,
        d,
        z,
        h,
        ("e9dfca", "426794", "e4ded1", "426794"),
        [face, side + west, back, side + west],
        post_blue,
    )
    for j, l in four_sides(w, d):
        for z0 in [h + z - 0.431, h + z - 0.238]:
            box((0, -0.131, z0), (l + 0.394, 0.266, 0.123), petrol, 0.006)
        if j % 2 == 1:
            for x in row(3, 2.768):
                box(
                    (x - 0.676, -0.113, z + 2.348),
                    (0.251, 0.209, 4.736),
                    post_blue,
                    0.01,
                )
        if j == 0:
            for x in row(2, 5.463):
                box((x, -0.185, z + 2.316), (0.289, 0.354, 4.637), post_blue, 0.021)
                beam(
                    (x, -0.289, z + 3.682), (x, -1.477, z + 4.574), 0.136, petrol, 0.007
                )
            with at((0, -0.963, z + 4.711)):
                cutout(list(rim(w + 0.108, 2.063, 0.371, 4)), [], 0.193, post_blue)
                gasket(O, w + 0.123, 2.076, 0.364, 0.086, petrol, Z, k=6)
            with at((0, -0.073, z + 6.103)):
                disk(O, 1.306, 0.339, post_blue, n=25)
                ring((0, -0.142, 0), 1.26, 0.067, petrol, Y, n=24, k=7)
                envelope((0, -0.217, 0), 1.207)
                for s in sides:
                    for k in range(3):
                        length = 1.463 - 0.261 * k
                        box(
                            (s * (1.123 + length * 0.5), -0.107, 0.279 - 0.263 * k),
                            (length, 0.273, 0.19),
                            petrol,
                            0.037,
                        )
    flat_coping(w, d, z + h, post_blue, 0.318)
    with at((0, 1.331, z + h + 0.171)):
        u, v = 11.047, 5.773
        for j, l in four_sides(u, v):
            bond(
                l,
                1.826,
                tall_lights(
                    [0], l - 1.232, 0.374, 1.031, post_blue, round(l / 0.923), 2
                ),
                quartz,
            )
        flat_coping(u, v, 1.819, petrol, 0.191, name="Clerestory")
    for s in sides:
        roof_air((6.946 * s, 0.701, z + h + 0.169), 1.147)
        with at((s * 7.881, 0, z + h + 0.199), rot=(0, 0, s * P * 0.5)):
            garden_rail(d - 0.617, c=post_blue, style="pipe")
    for x in [-3.463, 1.556]:
        tube(
            [
                (x, d * 0.5 - 0.482, h + z - 0.684),
                (x, d * 0.5 + 0.322, h + z - 0.684),
                (x, d * 0.5 + 0.465, h + z - 0.961),
                (x, d * 0.5 + 0.465, 0.182),
            ],
            0.097,
            tin,
            n=10,
        )
    for i, x in enumerate(row(3, 5.463)):
        with at((x, 0.376, z)):
            for s in sides:
                box((1.581 * s, -2.523, 0.006), (0.093, 5.647, 0.012), quartz, 0)
            mail_shelf((0, 0.134, 0), i)
    canopy_light((0, -1.146, z + h - 1.131), 1.246, 9.876, 2.614, 10.126, "ffdfae")


def condenser_fan(p, key, col):
    from plant import twisted_vane

    with at(p):
        turned(
            O,
            [
                (1.432, 0),
                (1.417, 0.532),
                (1.474, 0.572),
                (1.471, 0.692),
                (1.29, 0.692),
                (1.281, 0.066),
            ],
            col,
            24,
        )
        cyl((0, 0, 0.114), 1.307, 0.137, gun, n=22, b=0.009)
        cyl((0, 0, 0.199), 0.263, 0.101, tin, n=14)
        with part(key, (0, 0, 0.42)):
            cyl((0, 0, 0.398), 0.298, 0.282, steel, n=16, b=0.037)
            cyl((0, 0, 0.552), 0.174, 0.123, petrol, n=11, b=0.018)
            for j in range(7):
                with at((0, 0, 0.411), rot=(0, 0, T * j / 7)):
                    twisted_vane(O, 0.213, 0.881, ice, 0.408, 0.761)
        motion(key, "y")
        for r in [0.441, 0.823, 1.205, 1.391]:
            ring((0, 0, 0.718), r, 0.029, iron, Z, n=24, k=5)
        for j in range(5):
            a, b = circle(10)[j]
            stick(
                (-a * 1.415, -b * 1.415, 0.721),
                (a * 1.415, b * 1.415, 0.721),
                0.024,
                tin,
                n=7,
            )


def cold_store():
    from haulage import snowflake

    edit(
        "Doubled the depth of the chilled receiving shelters to clear the reefer. Brought the insulated panel seams around the corners, routed three frost lines, and linked two guarded roof fans to the same control as a service pair."
    )
    w, d, z, h = 12.672, 13.119, deck_top[14], 6.533
    frost = gloss("267683")
    plinth(w, d, z, "909891")
    face = [
        dry_dock(
            x,
            d,
            i,
            14,
            cargo,
            frost,
            4.162,
            3.802,
            2.654,
            trim=quartz,
            sign=(0, -2.557, -0.272),
        )
        for i, (x, cargo) in enumerate([(-3.039, 263), (3.039, 267)], 1)
    ]
    rear = [stair_exit(-4.473, d * 0.5, z, frost, 2.218, P)]
    rear += tall_lights([0.988, 3.251], 1.746, 3.876, 1.421, frost, 2, 2)
    side = tall_lights(list(row(4, 3.162)), 2.43, 4.638, 1.147, frost, 3, 2)
    level(w, d, z, h, "cae4d9", [face, side, rear, side], frost)
    for j, l in four_sides(w, d):
        for dz in (0.169, h - 0.213, h - 0.384):
            if j % 2 == 0 and dz < 0.2:
                continue
            box((0, -0.147, z + dz), (l + 0.348, 0.197, 0.132), frost, 0.013)
        if j % 2:
            for x in row(16, l / 16):
                box((x, -0.103, z + 2.198), (0.069, 0.094, 4.199), ice, 0.003)
            for x in [-3.162, 0, 3.162]:
                box((x, -0.119, z + 3.186), (0.271, 0.244, h - 0.278), oldwhite, 0.03)
                box((x, -0.301, z * 0.53), (0.631, 0.576, z * 1.044), tin, 0.041)
    with at((0, -d * 0.5, z)):
        for x in [-3.039, 3.039]:
            with at((x, 0, 4.719), (0.129, 0, 0), scale=(1, -1, 1)):
                roof_pane(5.806, 2.733, ice, "seam", frost)
            for s in sides:
                beam(
                    (x + s * 2.583, 0, 3.776),
                    (x + s * 2.583, -1.993, 4.408),
                    0.153,
                    frost,
                    0.012,
                )
        with at((0, -0.204, h - 0.592)):
            disk(O, 1.376, 0.287, frost, n=24)
            ring((0, -0.134, 0), 1.252, 0.062, steel, Y, n=24, k=6)
            with at((0, -0.163, 0), rot=axes(F)):
                snowflake(O, 1.132, enamel_white)
    flat_coping(w, d, z + h, frost, 0.457)
    with at((1.681, 1.923, z + h + 0.173)):
        for s in sides:
            box((s * 1.246, 0, 0.178), (0.211, 7.031, 0.363), gun, 0.023)
        box((0, 0, 0.929), (3.458, 6.764, 1.331), creamery, 0.056)
        for s in sides:
            box((s * 1.677, 0, 0.956), (0.172, 6.322, 0.973), iron, 0.012)
            for t in row(6, 0.141):
                box(
                    (s * 1.795, 0, 0.954 + t),
                    (0.097, 6.181, 0.09),
                    steel,
                    0.015,
                    (0, 0.364, 0),
                )
            condenser_fan((0, s * 1.682, 1.563), "Fan" if s < 0 else "Second", frost)
        note(drive_ratios={"Fan": {"Second": -1}})
        for j, k in enumerate((-0.993, 0, 0.993)):
            tube(
                [
                    (k, 3.294, 0.84),
                    (k, 4.682, 0.84),
                    (k, 5.147, 0.631),
                    (k, 5.328, 0.244),
                    (k, 5.328, -4.967),
                    (k, 5.054, -5.303),
                    (k, 4.399, -5.303),
                ],
                0.138,
                steel,
                n=11,
            )
            for t in (-1.844, -4.176):
                cyl((k, 5.328, t), 0.197, 0.172, frost, n=12, b=0.018)
                box((k, 4.988, t), (0.122, 0.668, 0.121), iron, 0.009)
    with at((-4.332, d * 0.5 + 0.257, 0), rot=(0, 0, P)):
        climbing_ladder(O, z + h + 0.621)
    roof_air((-3.422, 2.763, z + h + 0.178), 1.412, ice)
    canopy_light((0, -1.732, z + 4.721), h - 4.717, 5, 2.414, 6.634, "defaff")


def boarded_gate(
    x, d, i, carrier, cargo, c, w=3.71, h=3.563, trim=creamery, windows=True
):
    z = deck_top[carrier]
    key = berth(x, -d * 0.5, z, i, carrier, cargo, w + 1.441, 2.551, c)
    with at((x, -d * 0.5, z)):
        flat_panel((0, -0.119, h + 0.528), 1.313, 0.626, 0.148, 0.072, c)
        digits((0, -0.207, h + 0.536), "0" + str(i), 0.438, trim)
    return swing_pair(
        x,
        w,
        0,
        h,
        c,
        trim,
        "DockGate_" + str(i),
        key,
        windows,
        3,
        depth=2.341,
        kind="freight",
    )


def cooperative():
    edit(
        "Rebuilt the cooperative around an open-sided produce stand. Wide plank doors serve seed and fruit pallets. Set a second roof above the ventilation strip, a green feed bin down the side and crates along the lean-to."
    )
    w, d, h, z = 12.486, 14.328, 5.276, deck_top[4]
    plinth(w, d, z, "907665")
    face = [
        boarded_gate(-2.987, d, 1, 4, 268, co_op),
        boarded_gate(2.987, d, 2, 4, 267, co_op),
    ]
    side = tall_lights(list(row(4, 3.418)), 2.741, 1.43, 2.563, creamery, 4, 3)
    side2 = tall_lights([-4.707, 4.707], 2.867, 1.273, 2.448, creamery, 4, 3)
    back = [stair_exit(0, d * 0.5, z, co_op, 2.184, P)] + tall_lights(
        [-3.553, 3.553], 3.731, 1.648, 2.532, creamery, 5, 3
    )
    level(w, d, z, h, board("bd8047"), [face, side2, back, side], firbeam, "85653e")
    for j, l in four_sides(w, d):
        if j % 2:
            for x in row(3, 3.419):
                box((x, -0.089, h * 0.5 + z), (0.213, 0.217, h), firbeam, 0.013)
        box((0, -0.116, h + z - 0.164), (l + 0.127, 0.212, 0.192), firbeam, 0.012)
    gable(
        w, d, h + z, 2.419, board("c27b46"), co_op, True, firbeam, None, 0.542, "seam"
    )
    with at((0, -d * 0.5 - 0.006, z)):
        house_sign(5.964, co_op, h + 0.619, "CO OP", 0.816, creamery, length=3.161)
        for s in sides:
            ear_of_wheat((s * 2.413, -0.283, h + 0.611), 0.538, 0.343 * s)
        for x in (-5.931, 0, 5.931):
            box((x, -2.421, 1.939), (0.238, 0.238, 5.501), firbeam, 0.017)
            box((x, -2.421, -0.317), (0.39, 0.384, 1.07), basalt, 0.021)
            beam((x, -2.421, 3.682), (x, -1.127, 4.619), 0.211, firbeam, 0.019)
        box((0, -2.421, 4.461), (12.129, 0.213, 0.289), firbeam, 0.017)
        with at((0, 0.126, 5.027), (0.171, 0, 0), scale=(1, -1, 1)):
            roof_pane(12.963, 3.068, co_op, "seam", creamery)
    with at((0, 0.727, 7.887)):
        u, v = 3.328, 7.891
        for j, l in four_sides(u, v):
            bond(l, 1.444, [], firbeam)
            for zz in row(4, 0.162):
                box(
                    (0, -0.122, 0.95 + zz),
                    (l - 0.291, 0.123, 0.158),
                    pitchpine,
                    0.011,
                    (0.387, 0, 0),
                )
        gable(
            u,
            v,
            1.368,
            1.116,
            board("cb8c57"),
            co_op,
            True,
            creamery,
            "struts",
            0.298,
            "seam",
            "Breather",
        )
    with at((-w * 0.5, 0, 0), rot=(0, 0, -P * 0.5)):
        for j, x in enumerate([-4.517, 0, 4.517]):
            box((x, -2.211, 1.843), (0.193, 0.193, 3.683), firbeam, 0.013)
            box((x, -2.219, 0.483), (0.38, 0.384, 0.965), basalt, 0.024)
            beam((x, -2.215, 2.807), (x, -1.011, 3.826), 0.177, firbeam, 0.009)
        box((0, -2.211, 3.478), (9.601, 0.233, 0.229), firbeam, 0.017)
        with at((0, 0.089, 4.296), (0.264, 0, 0), scale=(1, -1, 1)):
            roof_pane(10.389, 3.137, "c78342", "seam", firbeam)
        for s in sides:
            with at((2.259 * s, -1.889, 0)):
                for t in sides:
                    box((t * 1.483, 0, 0.469), (0.187, 1.035, 0.934), pitchpine, 0.017)
                box((0, 0, 0.917), (3.914, 1.229, 0.145), larch, 0.017)
                for j, x in enumerate(row(3, 1.227)):
                    garden_crate((x, 0, 0.989), j + (3 if s > 0 else 0))
    grain_bin((w * 0.5 + 2.759, 0, 0), 2.347, 7.271, co_op, steel)
    flange_pipe(
        [(1.316, 0, 9.119), (4.481, 0, 10.013), (8.977, 0, 9.886), (8.977, 0, 9.412)],
        0.166,
        tin,
    )
    for s in sides:
        beam((4.377, s * 1.632, 6.701), (4.519, 0, 9.932), 0.136, iron, 0.017)


def railhall():
    edit(
        "Built a four-bay brick transshipment hall with a sheltered railway side. Paired its loading doors to a long flatbed. Kept the rail apron clear of the train envelope and marked the ends and centres of two straight track modules."
    )
    w, d, z, h = 23.882, 13.063, deck_top[6], 6.996
    frame = "467574"
    plinth(w, d, z)
    centers = list(row(4, w / 4))
    face = [
        dry_dock(x, d, i, 6, item, old_indigo, 4.218, 3.861, 2.497, trim=sillstone)
        for i, (x, item) in enumerate(zip(centers, [290, 296, 299, 301]), 1)
    ]
    face += tall_lights(centers, 4.184, 5.149, 1.192, quartz, 5, 2)
    side = tall_lights(list(row(4, 3.056)), 2.162, 1.486, 3.837, quartz, 3, 5)
    rear = [
        opening(x, 4.159, 0, 4.849, lambda: stone_arch(4.161, 3.597, 0.923, "ce855d"))
        for x in centers
    ]
    level(w, d, z, h, "9f4939", [face, side, rear, side], clinker, "804b3a")
    # Pitched bays alternate short runs of brick with the shadow of a downpipe.
    for i, x in enumerate(centers):
        with at((x, 0, 0)):
            gable(
                w / 4,
                d,
                z + h,
                1.964,
                "a74938",
                stain("486067"),
                True,
                frame,
                "round",
                0.093 if i % 2 else 0.104,
                "seam",
                "Truss_" + str(i),
            )
            box((0, 0, z + h - 0.289), (0.282, d, 0.372), firbeam, 0.016)
        if i < 3:
            a = x + w / 8
            for s in sides:
                box(
                    (a, s * (d * 0.5 + 0.117), (z + h) * 0.5),
                    (0.492, 0.331, z + h),
                    clinker,
                    0.026,
                )
                box(
                    (a, s * (d * 0.5 + 0.204), 0.661),
                    (0.743, 0.578, 1.322),
                    sillstone,
                    0.021,
                )
            downspout(a, -d * 0.5 - 0.498, z + h, dy=-0.249)
    for j, l in four_sides(w, d):
        box((0, -0.086, z + h - 0.191), (l + 0.251, 0.334, 0.211), clinker, 0.014)
        if j % 2:
            for x in row(3, 3.056):
                box((x, -0.119, z + h * 0.391), (0.342, 0.273, 5.942), clinker, 0.019)
            with at((0, -0.069, z + 6.066)):
                house_sign(
                    8.263,
                    old_indigo,
                    0,
                    "FREIGHT",
                    0.754,
                    quartz,
                    length=5.984,
                    name="Lettering" if j == 1 else "East",
                )
    with at((0, d * 0.5, 0), rot=(0, 0, P)):
        box((0, -0.911, z * 0.5), (w + 0.101, 1.825, z), basalt, 0.019)
        box((0, -1.792, z - 0.178), (w + 0.166, 0.263, 0.303), cinder, 0.017)
        box((0, -1.599, z), (w, 0.14, 0.026), signal, 0.007)
        for j, x in enumerate(centers):
            socket("RailBay_" + str(j + 1), (x, -1.011, z))
            route_mark(
                "RailBay_" + str(j + 1),
                3.644,
                3.48,
                "freight",
                (x, 0, z + 0.038),
                length=2.99,
            )
        for x in row(5, w * 0.25):
            box((x, -0.227, 3.293), (0.237, 0.409, 4.928), frame, 0.011)
            beam((x, -0.318, 4.167), (x, -1.661, 5.826), 0.208, frame, 0.009)
            beam((x, -1.611, 5.806), (x, -5.988, 6.163), 0.236, frame, 0.014)
            beam((x, -0.107, 6.806), (x, -5.948, 6.171), 0.135, frame, 0.009)
        with at((0, 0.078, 6.827), (0.086, 0, 0), scale=(1, -1, 1)):
            roof_pane(
                w + 0.941,
                6.219,
                frame,
                "seam",
                old_indigo,
                seam_stop=0.023,
                flashing=0.016,
            )
        box((0, -5.963, 6.158), (w + 0.461, 0.319, 0.24), frame, 0.024)
        for s in sides:
            box((s * 6.023, -1.954, z * 0.5), (0.614, 0.241, 0.449), rubber, 0.018)
    line = d * 0.5 + 4.132
    with at((0, line, 0), rot=(0, 0, -P * 0.5)):
        for i, x in enumerate([-6, 6]):
            socket("Track_" + str(i + 1), (0, x, 0))
        for s, k in zip(sides, ["In", "Out"]):
            socket("Rail" + k, (0, s * 12, 0))
            socket("Rail" + k + "Axis", (0, s * 11.58, 0))
        route_mark("Train", 3.676, 5.387, "rail", (0, 0, -0.074), length=24)
    box((0, 1.639, z + h - 0.063), (w, 0.192, 0.291), frame, 0.012)
    canopy_light((0, 1.639, z + 5.318), 1.772, 7.177, 4.313, 9.292)


def barrel_roof(w, d, z, r, c, trim, daylight=wallglass, key="Roof", n=22, step=2.81):
    """A segmental bowstring vault with two continuous curved transoms."""

    def point(k, g=0):
        return ((w * 0.5 + g) * sin(k), r * cos(k))

    angles = [P * (j / n - 0.5) for j in range(n + 1)]

    def cross(y, offset=0):
        return [(x, y, h + offset) for x, h in (point(k) for k in angles)]

    with at((0, 0, z)), part(key, (0, 0, r)):
        for s in sides:
            with at((0, s * d * 0.5, 0)):
                profile = [point(a) for a in angles]
                poly(profile, 0, 0.139, daylight, F)
                box((0, 0, 0), (w + 0.299, 0.39, 0.292), trim, 0.022)
                for a in angles[2:-2:2]:
                    x, h = point(a)
                    box((x, 0, h * 0.5), (0.132, 0.201, h), trim, 0.009)
                for f in [0.366, 0.701]:
                    box((0, 0, r * f), (w * sqrt(1 - f**2), 0.241, 0.119), trim, 0.007)
                box((0, 0, 0), (w + 0.806, 0.817, 0.166), trim, 0.021)
                tube(cross(0), 0.148, trim, n=8)
        count = round(d / step)
        for j, a in enumerate(angles[:-1]):
            x, h = point(a)
            u, b = point(angles[j + 1])
            length = hypot(u - x, b - h)
            with at(((x + u) * 0.5, 0, (h + b) * 0.5), (0, -atan2(b - h, u - x), 0)):
                box(O, (length + 0.036, d + 0.811, 0.186), stain(c, 0.028), 0.013)
                box(
                    (-length * 0.5, 0, 0.113),
                    (0.062, d + 0.846, 0.099),
                    tone(c, 0.886),
                    0.004,
                )
        for i, y in enumerate(row(count + 1, d / count)):
            tube(cross(y, 0.108), 0.103, trim, n=6)
            if i in (0, count):
                continue
            tube(cross(y, -0.182), 0.136, trim, n=7)
            box((0, y, -0.219), (w, 0.189, 0.182), trim, 0.013)
            for j in range(-4, 5):
                x = (0.1 * j) * w
                top = r * sqrt(1 - (2 * x / w) ** 2)
                box((x, y, top * 0.5 - 0.182), (0.117, 0.116, top + 0.054), trim, 0.005)
                if j:
                    beam(
                        (x, y, top - 0.203),
                        (x - (1 if j > 0 else -1) * 0.1 * w, y, -0.199),
                        0.091,
                        trim,
                        0.004,
                    )
        socket("Crown", (0, 0, r + 0.177))


def folding_front(width, h, c):
    """Sliding doors on two tracks with a 2:1 cascading drive."""
    w = width / 4
    for s in sides:
        for j in (0, 1):
            x = s * (1.5 - j) * w
            y = -0.341 - j * 0.28
            k = ("West" if s < 0 else "East") + ("Inner" if j else "Outer")
            with at((x, y, 0)), part(k, (0, 0, h * 0.5)):
                u = w - 0.026
                for side in sides:
                    disk((side * 1.207, 0, 0.065), 0.062, 0.127, iron, b=0.008, n=11)
                    disk(
                        (side * 1.207, -0.057, 0.065), 0.026, 0.046, steel, b=0.005, n=9
                    )
                box((0, 0, 2.133), (u, 0.114, 4.181), c, 0.03)
                box((0, 0, h - 0.476), (u, 0.131, 0.834), c, 0.018)
                with at((0, 0, 4.243 + 0.5 * (h - 5.121))):
                    frame_lite(
                        u - 0.132, h - 5.121, gun, 3, 2, 0.135, glass_col="G8eafba"
                    )
                for a in row(8, u / 8):
                    box((a, -0.067, 2.101), (0.059, 0.054, 4.085), stain(c), 0.006)
                for sx in sides:
                    box(
                        (sx * (w * 0.5 - 0.086), -0.028, h * 0.498),
                        (0.129, 0.159, h - 0.088),
                        foundry_blue,
                        0.014,
                    )
                for z in [0.246, 0.57]:
                    box(
                        (0, -0.089, z),
                        (u, 0.083, 0.26),
                        signal if z < 0.4 else quartz,
                        0.008,
                    )
                for z in [4.177, h - 0.952]:
                    box((0, -0.081, z), (u, 0.081, 0.151), foundry_blue, 0.011)
                tube(
                    [
                        (s * 0.873, -0.061, 1.236),
                        (s * 0.873, -0.169, 1.236),
                        (s * 0.873, -0.169, 2.037),
                        (s * 0.873, -0.061, 2.037),
                    ],
                    0.043,
                    iron,
                )
            travel = (w + 0.178) * (1 + j)
            motion(k, "x", sorted([0, travel * s]), "slide")
    active = "WestOuter"
    travel = w + 0.178
    note(drive_ratios={active: {"WestInner": 2, "EastOuter": -1, "EastInner": -2}})
    box((0, -0.384, h + 0.147), (width * 1.611, 0.893, 0.281), foundry_blue, 0.019)
    for t in sides:
        y = -0.481 + t * 0.146
        box((0, y, -0.009), (width * 1.591, 0.127, 0.020), steel, 0.003)
    for j in row(6, 3.392):
        box((j, -0.287, h + 0.389), (0.236, 0.703, 0.334), tin, 0.013)
    socket("Entry", (0, -0.893, 0))
    route_mark(
        "Entry",
        width - 0.398,
        h - 0.214,
        "vehicle",
        (0, 0, 0.038),
        active,
        -travel,
        length=4.113,
    )
    drive_specs("Entry", 11.576)


def air_hangar():
    edit(
        "Replaced the sealed corrugated box with an open floor under bowstring trusses. Four rigid door leaves stack along two tracks at different speeds. A wing-and-propeller roundel sits above the clear opening."
    )
    w, d, h, z = 20.574, 21.839, 7.238, 0.071
    fog = "afbec0"
    plinth(w, d, z)
    front = [
        opening(0, 12.144, 0, 6.631, lambda: folding_front(12.144, 6.631, "407895"))
    ]
    north = tall_lights(list(row(5, 3.981)), 3.019, 3.947, 2.026, marina, 4, 2)
    east = north + [entry(-8.297, 1.389, c=marina, key="Crew", stepstone=False)]
    back = [
        swing_pair(
            0, 4.712, 0, 4.163, marina, key="RearGate", port="Exit", glass_band=True
        )
    ] + tall_lights([-7.079, -4.341, 4.341, 7.079], 2.231, 3.112, 2.719, marina)
    level(w, d, z, h, fog, [front, east, back, north], marina)
    drive_specs("Exit", 10.671)
    for j, l in four_sides(w, d):
        if j % 2:
            for x in row(4, 3.981):
                box((x, -0.093, h * 0.508), (0.237, 0.339, h), marina, 0.017)
                box((x, -0.169, 0.691), (0.632, 0.589, 1.381), basalt, 0.037)
            for zz, c in [(2.813, signal), (3.145, marina)]:
                box((0, -0.147, zz), (l + 0.288, 0.176, 0.289), c, 0.008)
        if j == 0:
            for t in sides:
                x = t * 9.984
                box((x, -0.462, 3.419), (0.261, 0.829, 6.868), marina, 0.021)
                for q in row(9, 0.703):
                    box(
                        (x, -0.871, 3.319 + q),
                        (0.279, 0.051, 0.253),
                        signal,
                        0.006,
                        (0, 0.238, 0),
                    )
                cyl((x, -0.463, 7.399), 0.172, 0.343, "Eef5429", b=0.071, n=14)
                socket("Beacon_" + str(t + 1), (x, -0.463, 7.534))
    barrel_roof(w, d, z + h, 4.419, "99b1b3", marina)
    with at((0, -d * 0.5 - 0.33, 9.239)):
        for s in sides:
            for j in range(3):
                u = 2.544 - j * 0.463
                box(
                    (s * (0.918 + u * 0.5), 0, 0.492 - 0.375 * j),
                    (u, 0.471, 0.276),
                    enamel_white,
                    0.051,
                )
        disk(O, 1.469, 0.482, marina, n=24)
        ring((0, -0.244, 0), 1.304, 0.069, quartz, Y, n=24, k=7)
        for j in range(3):
            with at((0, -0.268, 0), rot=(0, T * j / 3, 0)):
                ell(
                    (0, 0, 0.716),
                    (0.147, 0.099, 0.472),
                    quartz,
                    (0, -0.162, 0),
                    n=11,
                    m=5,
                )
        disk((0, -0.297, 0), 0.266, 0.306, signal, n=14)
    for x in sides:
        box((x * 2.082, 0, z + 0.0004), (0.084, d - 0.426, 0.0008), quartz, 0)
    for y in row(8, 2.493):
        box((0, y, z + 0.0004), (0.142, 1.329, 0.0008), saffron, 0)
    canopy_light((0, 0, z + h - 1.294), 1.194, 8.792, 4.846, 10.761)


def casting(p, c):
    with at(p):
        with at(rot=axes(F)):
            cutout(
                list(rim(0.158, 0.154, 0.014, 2)),
                [oval(0, 0, 0.039, 0.048, n=10)],
                0.187,
                c,
            )
        box((0, 0, 0), (0.119, 0.014, 0.127), coal, 0)


def corrugated(w, h, c):
    # Fold the wall as one press rather than a row of boxes.
    n = round(w / 0.317)
    face = []
    for x in row(n, w / n):
        for k, y in [
            (-0.5, 0),
            (-0.337, 0),
            (-0.21, -0.063),
            (0.21, -0.063),
            (0.337, 0),
        ]:
            face.append((x + w / n * k, y))
    face.append((w * 0.5, 0))
    poly(face + [(x, y + 0.042) for x, y in reversed(face)], h * 0.5, h, c)


def container_room(x, i, c):
    w = 2.438
    length = 6.058
    h = 2.591
    key = "Unit_" + str(i)
    with at((x, 0, 0)):
        box((0, 0, 0.079), (w - 0.077, length, 0.158), tone(c, 0.738), 0.018)
        for a in row(8, 0.282):
            box((a, 0, 0.169), (0.279, length - 0.146, 0.022), stain(larch), 0)
        box((0, 0, h - 0.067), (w, length, 0.121), c, 0.011)
        for t in sides:
            with at((t * (w * 0.5 - 0.084), 0, 0.144), rot=(0, 0, t * P * 0.5)):
                corrugated(length - 0.249, h - 0.266, c)
                for a in [0, h - 0.327]:
                    box((0, 0, a), (length, 0.14, 0.127), tone(c, 0.866), 0.014)
                with at((2.177, -0.063, 1.927)):
                    box((0, 0, 0), (0.541, 0.082, 0.289), gun, 0.018)
                    for k in row(4, 0.062):
                        box(
                            (0, -0.059, k),
                            (0.49, 0.051, 0.047),
                            tin,
                            0.004,
                            (0.266, 0, 0),
                        )
            for s in sides:
                a = t * (w * 0.5 - 0.069)
                b = s * (length * 0.5 - 0.103)
                box((a, b, h * 0.5), (0.133, 0.178, h - 0.271), tone(c, 0.711), 0.009)
                for z in [0.082, h - 0.081]:
                    casting((a, b, z), tin)
        with at((0, length * 0.5 - 0.08, 0.087), rot=(0, 0, P)):
            corrugated(w - 0.249, h - 0.186, c)
        with at((0, -length * 0.5, 0.18)):
            for s in sides:
                leaf = key + ("_A" if s < 0 else "_B")
                pin = (s * 1.071, -0.121, 1.1)
                for z in (0.271, 1.109, 1.958):
                    cyl((pin[0], pin[1], z - 0.085), 0.044, 0.143, gun, n=8)
                    box(
                        (s * 1.154, -0.053, z - 0.086),
                        (0.107, 0.17, 0.102),
                        steel,
                        0.007,
                    )
                with part(leaf, pin), at((s * 0.539, -0.017, 1.138)):
                    box(O, (1.042, 0.092, 2.218), c, 0.018)
                    for z in row(6, 0.323):
                        box(
                            (0, -0.053, z), (0.921, 0.047, 0.211), tone(c, 0.857), 0.021
                        )
                    for z in (0.271, 1.109, 1.958):
                        box(
                            (s * 0.414, -0.103, z - 1.053),
                            (0.294, 0.112, 0.124),
                            tin,
                            0.009,
                        )
                    for t in sides:
                        a = t * 0.293
                        cyl((a, -0.124, 0), 0.031, 2.199, steel, n=9, b=0.007)
                        for z in (-0.922, -0.193, 0.597, 0.921):
                            box((a, -0.099, z), (0.103, 0.124, 0.073), gun, 0.009)
                        beam(
                            (a, -0.157, -0.356),
                            (a - t * 0.221, -0.188, -0.31),
                            0.064,
                            steel,
                            0.007,
                        )
                    if s > 0:
                        box((0, -0.079, 0.36), (0.401, 0.046, 0.319), creamery, 0.017)
                        digits((0, -0.112, 0.361), str(14 + i), 0.221, gun)
                    else:
                        box(
                            (0, -0.071, -0.73),
                            (0.295, 0.063, 0.308),
                            signal,
                            0.019,
                            (0, P * 0.25, 0),
                        )
                        box((0, -0.116, -0.697), (0.049, 0.034, 0.146), coal, 0.008)
                        disk((0, -0.114, -0.837), 0.032, 0.03, coal, n=9)
                motion(leaf, "y", [-92, 0] if s < 0 else [0, 92])
            source.model.info.setdefault("drive_ratios", {})[key + "_A"] = {
                key + "_B": -1
            }
            socket(key, (0, -0.298, 0))
            socket("Floor_" + str(i), (0, 3.011, 0))
            route_mark(
                key,
                1.746,
                2.139,
                "freight",
                (0, 0, 0.019),
                key + "_A",
                -92,
                length=2.887,
            )


def lockups():
    edit(
        "Sized three steel lockups around standard twenty-foot container dimensions. Formed their corrugated sides, low plywood floors, locking bars and corner castings. Each bay opens independently and has an internal staging origin."
    )
    for j, c in enumerate([old_indigo, "307c74", "a83c28"]):
        container_room((j - 1) * 2.926, j + 1, c)
    for x in row(4, 2.37):
        box((x, 0, 3.179), (0.151, 6.389, 0.187), gun, 0.017, (0.088, 0, 0))
        for t in sides:
            box(
                (x, t * 2.892, 2.82 + t * 0.141),
                (0.158, 0.176, 0.625 + t * 0.382),
                gun,
                0.017,
            )
    with at((0, 3.461, 3.612), (0.088, 0, 0), scale=(1, -1, 1)):
        roof_pane(9.221, 7.852, steel, "seam", foundry_blue)
    box((0, -3.609, 3.041), (9.042, 0.087, 0.298), foundry_blue, 0.018)
    for t in sides:
        box((0, 2.952 * t, 2.704), (8.824, 0.199, 0.233), iron, 0.017)
        box((0, -3.629, 3.041 + t * 0.151), (9.021, 0.097, 0.082), signal, 0.009)
    with at((0, -3.432, 3.551)):
        box(O, (5.082, 0.162, 1.081), old_indigo, 0.041)
        enamel((0, -0.112, 0), "STORAGE", 0.623, quartz, width=4.333)
        for s in sides:
            box((1.867 * s, 0.079, 0.041), (0.122, 0.148, 1.017), tin, 0.014)


def goods_hoist(p, span=8.819):
    """Cast pulley over a free fall. The hook rises in metres and
    the rope shortens around its upper datum by the same amount."""
    with at(p):
        r = 0.5182
        for t in sides:
            box((0, 0.068 + t * 0.326, 0), (0.236, 0.211, 1.669), gun, 0.023)
            box((0, 0.064 + t * 0.299, 0.866), (0.477, 0.244, 0.136), brass, 0.011)
            disk((0, 0.064 + t * 0.313, 0), 0.224, 0.163, tin, n=12)
            box((0, 0.061 + t * 0.299, -0.671), (0.363, 0.251, 0.149), tin, 0.019)
        # Align the local centre of the wheel to the middle of its cheek pair.
        with at((0, 0.067, 0)):
            with part("Pulley"):
                with at(rot=axes(F)):
                    cutout(
                        oval(0, 0, 0.43, n=24),
                        [oval(0.264 * u, 0.264 * v, 0.089, n=10) for u, v in circle(5)],
                        0.113,
                        "71432c",
                    )
                ring(O, 0.439, 0.052, brass, Y, n=24, k=7)
                disk(O, 0.131, 0.327, tin, n=12, b=0.018)
            motion("Pulley", "z")
            with at((0, 0, 0)):
                arc(O, r, 0.022, hemp_tan, 0.0052, P, F, n=26, k=7)
                stick((-r, 0, 0), (-r, 0, -0.711), 0.022, hemp_tan, n=8)
                tube(
                    [
                        (-r, 0, -0.711),
                        (-r, 0.047, -0.866),
                        (-r, 0.236, -0.963),
                        (-r, 2.838, -0.963),
                    ],
                    0.022,
                    hemp_tan,
                    n=8,
                )
            with part("Fall", (r, 0, 0)):
                cyl((r, 0, -span * 0.5), 0.022, span - 0.0012, hemp_tan, n=9, b=0)
            with at((r, 0, -span)), part("Hook"):
                cyl((0, 0, -0.077), 0.094, 0.181, gun, n=14)
                cyl((0, 0, -0.074), 0.109, 0.088, brass, n=11)
                stick((0, 0, -0.143), (0, 0, -0.303), 0.041, steel)
                arc((0.124, 0, -0.301), 0.124, 0.038, steel, P, T + 0.662, F, n=16, k=8)
                socket("Sling", (0.124, 0, -0.388))
            motion("Hook", "y", [0, span - 1.13], "slide")
            note(falls=[dict(driver="Hook", cable="Fall", length=span, radius=r)])
            source.model.info.setdefault("drive_ratios", {})["Hook"] = {
                "Pulley": 180 / P / r
            }


hemp_tan = "ca9660"


def antique_store():
    edit(
        "Rebuilt the brick auction warehouse with full attic glazing, paired street docks and a high loft door. Gave the hoist a pierced pulley, a shortening fall and a movable sling marker on a forged hook."
    )
    w, d, z, h = 13.414, 14.552, deck_top[1], 9.524
    plinth(w, d, z)
    face = [
        boarded_gate(-3.174, d, 1, 1, 340, juniper, 4.014, 3.757),
        boarded_gate(3.174, d, 2, 1, 317, juniper, 4.014, 3.757),
    ]
    face += tall_lights([-4.114, 4.114], 2.913, 5.455, 2.916, creamery, 3, 4)
    face += [
        swing_pair(
            0,
            2.648,
            5.078,
            3.409,
            juniper,
            creamery,
            "Loft",
            "Gallery",
            True,
            2,
            None,
            1.78,
            "loft",
        )
    ]
    side = []
    for z0 in [1.589, 5.594]:
        side += tall_lights(list(row(4, 3.41)), 2.319, z0, 2.617, juniper, 3, 3)
    back = (
        [stair_exit(-0.317, d * 0.5, z, juniper, 2.259, P)]
        + tall_lights([-4.372, 4.372], 2.426, 1.346, 2.61, creamery, 2, 3)
        + tall_lights([-3.949, 0, 3.949], 2.891, 5.758, 2.659, creamery, 3, 3)
    )
    level(w, d, z, h, "a2513d", [face, side, back, side], clinker, "82472e")
    slab(w - 0.201, d - 0.213, z + 5.078, 0.238, larch)
    for j, l in four_sides(w, d):
        for z0 in [5.526, 5.696, 10.098]:
            box((0, -0.128, z0), (l + 0.422, 0.291, 0.144), sillstone, 0.009)
        if j % 2:
            for x in row(3, 3.41):
                box((x, -0.089, 5.145), (0.429, 0.275, 10.265), clinker, 0.014)
            with at((0, -0.13, 0)):
                house_sign(
                    9.696,
                    juniper,
                    5.642,
                    "ANTIQUES",
                    0.779,
                    creamery,
                    length=6.881,
                    name="Auction" + str(j),
                )
            for z0 in [2.223, 6.226]:
                for x in row(4, 3.41):
                    box((x, -0.166, z0), (2.716, 0.416, 0.168), sillstone, 0.011)
                    for s in sides:
                        box(
                            (x + s * 0.972, -0.13, z0 - 0.172),
                            (0.221, 0.303, 0.236),
                            clinker,
                            0.009,
                        )
    gable(w, d, h + z, 4.068, "a2513d", "434758", True, firbeam, None, 0.433, "slate")
    with at((0, -d * 0.5, 0)):
        for s in sides:
            with at((s * 2.571, -0.036, 11.401)):
                round_window(0, 0, 0.649, sillstone)
            beam(
                (s * 1.859, -0.208, 9.383),
                (s * 0.138, -2.621, 12.529),
                0.184,
                firbeam,
                0.014,
            )
            box((s * 0.622, -2.587, 12.658), (0.157, 0.633, 0.453), firbeam, 0.017)
        box((0, -1.291, 12.734), (0.687, 4.067, 0.322), firbeam, 0.019)
        box((0, -1.184, 12.923), (0.742, 4.35, 0.102), tin, 0.011)
        goods_hoist((0, -2.702, 11.784))
    for s in sides:
        for y in [-4.14, 3.639]:
            with at((w * 0.311 * s, y, 11.394), rot=(0, 0, P * 0.5 * s)):
                dormer_head(
                    O, 2.381, 1.334, 0.656, 2.099, "b47e4e", "485470", firbeam, 3
                )


def rescue_cache():
    edit(
        "Cut a full-height loading opening into a snow-braced hut. Added a ski rack under the eaves, rescue pennant, two-way aerial, split shutters and a separate rear boot room door. Kept the door swing outside the tire path."
    )
    w, d, h, z = 6.927, 10.154, 4.978, 0.061
    pine_c = board("8c4b2e")
    plinth(w, d, z)
    face = [
        swing_pair(0, 4.368, 0, 3.843, petrol, creamery, port="Dock_1", glass_band=True)
    ]
    side = tall_lights([-3.417, 0, 3.417], 1.388, 2.037, 1.758, oldwhite, 2, 2)
    west = simple_row([-2.561, 1.992], "shut", vermilion, 1.577, 1.339, 1.763)
    back = [
        entry(1.547, 1.498, c=petrol, key="Staff", stepstone=False),
        hatch(-1.296, 2.146, 1.153, 1.746, fg=oldwhite, cols=3),
    ]
    level(w, d, z, h, pine_c, [face, side, back, west], firbeam, "927662")
    drive_specs("Dock_1", 5.935)
    socket("Entry", (0, -d * 0.5 - 0.492, z))
    for j, l in four_sides(w, d):
        if j % 2:
            for x in row(2 if j == 1 else 1, 3.416):
                box((x, -0.137, z + h * 0.5), (0.208, 0.243, h), firbeam, 0.013)
                beam((x, -0.159, 3.389), (x, -0.622, 4.438), 0.123, firbeam, 0.008)
        box((0, -0.068, h - 0.181), (l + 0.339, 0.293, 0.336), firbeam, 0.026)
    gable(w, d, h + z, 3.464, pine_c, "ebeee3", True, firbeam, "struts", 0.612, "seam")
    with at((0, -d * 0.5, 0)):
        with at((0, 0.034, 4.684), (0.158, 0, 0), scale=(1, -1, 1)):
            roof_pane(5.914, 2.018, "eaece2", "seam", firbeam)
        for s in sides:
            beam(
                (s * 2.671, -0.102, 3.241),
                (s * 2.671, -1.546, 4.341),
                0.177,
                firbeam,
                0.013,
            )
        with at((0, -0.186, 6.002)):
            flat_panel(O, 1.948, 1.656, 0.262, 0.231, petrol)
            for j in range(3):
                box(
                    (0, -0.156, 0),
                    (0.276, 0.091, 1.293),
                    quartz,
                    0.012,
                    (0, j * P / 3, 0),
                )
            disk((0, -0.214, 0), 0.161, 0.091, post_blue, n=10)
        for s in sides:
            box((s * 2.794, -0.123, 1.071), (0.267, 0.252, 2.002), iron, 0.016)
            for k in range(3):
                box(
                    (s * 2.794, -0.133, 0.566 + 0.459 * k),
                    (0.284, 0.257, 0.212),
                    signal,
                    0.009,
                )
    with at((w * 0.5, 1.377, 0), rot=(0, 0, P * 0.5)):
        for v in (0.544, 1.403):
            box((0, -0.233, v), (2.931, 0.294, 0.104), firbeam, 0.011)
            for x in row(7, 0.443):
                box((x, -0.447, v), (0.064, 0.367, 0.169), larch, 0.007)
        box((0, -0.354, 0.199), (2.874, 0.623, 0.209), firbeam, 0.017)
        for j, x in enumerate(row(6, 0.443)):
            h0 = 2.003 + j % 3 * 0.097
            ski = [petrol, signal, marina][j // 2]
            with at((x, -0.491, 0.292)):
                box((0, 0, h0 * 0.5), (0.194, 0.058, h0), ski, 0.023)
                tube(
                    [
                        (0, 0, h0 - 0.044),
                        (0, -0.009, h0 + 0.084),
                        (0, -0.059, h0 + 0.194),
                        (0, -0.116, h0 + 0.279),
                    ],
                    0.071,
                    ski,
                    n=9,
                )
                for k in range(2):
                    box(
                        (0, -0.041, 1.601 + k * 0.137),
                        (0.191, 0.044, 0.066),
                        quartz,
                        0.004,
                        (0, 0.212, 0),
                    )
                    box(
                        (0, -0.072, 0.673 + k * 0.267),
                        (0.209, 0.114, 0.137),
                        gun,
                        0.021,
                    )
        with at((-4.516, -0.547, 0)):
            cyl((0, 0, 3.823), 0.083, 7.636, tin, n=12, b=0.01)
            for t in [1.651, 3.679]:
                box((0, 0.237, t), (0.146, 0.483, 0.169), iron, 0.017)
            with at((0, 0, 6.113), rot=axes(F)):
                poly([(0, 0), (1.891, 0.356), (0, 0.752)], 0, 0.071, signal)
            cyl((0, 0, 7.661), 0.142, 0.273, "Eff6426", b=0.051, n=12)
            socket("Beacon", (0, 0, 7.821))
    with at((-1.741, 3.516, 0)):
        box((0, 0, 7.448), (0.421, 0.498, 1.995), basalt, 0.019)
        box((0, 0, 8.33), (1.626, 1.638, 0.136), tin, 0.031)
        for s in sides:
            beam((s * 0.172, 0.03, 7.816), (s * 0.721, 0.03, 8.316), 0.099, iron, 0.008)
        roof_radio((0, 0, 8.368), 2.393)
        socket("Radio", (0, 0, 10.72))
