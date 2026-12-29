"""Job-site freight. Surviving load counts and paint batches match the packing list."""

from fracture15 import *


def brick_fall():
    load = Original(
        273,
        "Band gave way",
        "Broke the turquoise strap over the right side of the pallet. Sixteen three-hole bricks have slid off the top course. The shipping label and the left band stay on the stack",
    )
    bricks = [234 + 48 * i + 6 * j for i in range(4) for j in range(4)]
    unpacked = [a + j for a in bricks for j in range(6)]
    with at((-0.333, 0.296, 0)):
        load.take(skip=[*unpacked, *range(440, 454)])
        for s in sides:
            # End the cut ribbon in a loose curl, just clear of the brick arris.
            pts = [
                (0.457, 0.628 * s, 0.109),
                (0.457, 0.657 * s, 0.177),
                (0.463, 0.669 * s, 0.498),
                (0.469, 0.653 * s, 0.801),
                (0.542, 0.698 * s, 0.824),
                (0.692, 0.798 * s, 0.643),
                (0.736, 0.917 * s, 0.582),
            ]
            surface(
                [[(x + u, y, z) for u in (-0.029, 0.029)] for x, y, z in pts],
                "F276f72",
                back="F35979b",
                thickness=0.0051,
            )
            for u in (-0.023, 0.023):
                tube([(x + u, y, z) for x, y, z in pts], 0.004, "F4ba6ae", n=5)
    positions = [
        (0.572, 0.666, 0.473),
        (0.583, 0.31, -0.137),
        (0.618, -0.047, 0.469),
        (0.376, -0.551, 0.927),
        (0.687, -0.457, 0.401),
        (0.904, 0.444, 0.368),
        (0.902, -0.078, 0.179),
        (1.228, 0.09, -0.481),
        (-0.133, -0.634, 0.286),
        (-0.457, -0.625, -0.518),
        (0.059, -0.924, 1.687),
        (0.807, -0.847, 0.769),
        (0.689, 0.138, -0.648),
        (0.891, 0.289, 1.114),
        (1.137, -0.674, -0.573),
        (0.782, 0.017, 0.213),
    ]
    for j, (k, (x, y, a)) in enumerate(zip(bricks, positions)):
        load.drop(
            "Tumbled" + str(j),
            (x, y),
            (0.064 * cos(j * 2), 1.534 if j in (1, 9, 14) else 0.074 * sin(j), a),
            pick=range(k, k + 6),
            support=["Tumbled" + str(i) for i in range(j)],
        )
    fragments(
        (0.323, -0.258, 0),
        0.887,
        0.863,
        24,
        ["ac4b2d", "c6653a", "d46946"],
        0.062,
        0.038,
        32,
    )


def coupler_split():
    pipe = Original(
        274,
        "Coupler broken through",
        "Sheared the flared socket off the chocked culvert, then split the socket into two crescents. Tension wire hooks out of both faces beside the exposed black gasket",
    )
    cut = plane((0.098, 1, 0.147), -0.694, "cfbda8")
    with at((-0.521, 0.413, 0)):
        pipe.take(pick=range(14))
        with part("Culvert", (0, 0.098, 0.747)):
            pipe.take(pick=range(14, 122), cut=cut)
            for x, z in [(-0.475, 0.293), (0.583, 0.425), (0.411, 1.213)]:
                y = cut[1] - 0.098 * x - 0.147 * z
                curl(
                    [
                        (x, y + 0.067, z),
                        (x, y - 0.118, z + 0.003),
                        (x + 0.071, y - 0.194, z - 0.063),
                    ],
                    0.012,
                    gun,
                    n=7,
                )
        role("Culvert", "settle")
    with part("Temporary"):
        pipe.take(pick=range(14, 122), cut=invert(cut))
    pipe.parts["Socket"] = source.model.parts.pop("Temporary")

    def split(name, xy, rot, s):
        # The second shear follows the socket's arc, never the pipe barrel.
        with loose(name, xy, rot, origin=(0, -0.93, 0.739), kind="roll"):
            q = plane((0.343, 0, 1), 0.731, "d8cbbb")
            pipe.take("Socket", cut=q if s > 0 else invert(q))

    split("Lip", (0.912, -0.871), (0.327, -0.473, 0.672), -1)
    split("Arch", (-0.169, -1.313), (-1.439, -0.021, 0.594), 1)
    fragments(
        (0.103, -0.936, 0),
        1.447,
        0.876,
        28,
        ["afa59b", "928e87", "cfbda8"],
        0.124,
        0.087,
        97,
    )


def logs_loose():
    logs = Original(
        277,
        "Log bale unstrapped",
        "Cut the wire bindings and rolled the top logs past the bolsters, leaving the marked end grain on each. The last trunk has a split across a branch knot and splinters at the shear",
    )
    with at((-0.694, 0.118, 0)):
        logs.take(pick=[*range(132), *range(222, 225), *range(234, 237)])
        for j in (0, 1):
            y = -0.939 + 1.882 * j
            for k in range(3):
                yy = y + 0.024 * k
                tube(
                    [
                        (-0.725, yy, 0.451),
                        (-0.653, yy, 0.166),
                        (-0.582, yy, 0.127),
                        (0.514, yy, 0.117),
                        (0.711, yy, 0.243),
                        (0.936, yy - 0.019, 0.079),
                        (1.176, yy - 0.271, 0.014),
                    ],
                    0.009,
                    gun,
                    n=6,
                )
    for j, (k, x, y, a) in enumerate(
        [
            (132, 0.271, -0.248, -0.059),
            (154, 0.884, 0.104, 0.095),
            (178, 1.412, 0.391, 0.198),
        ]
    ):
        logs.drop(
            "Timber" + str(j),
            (x, y),
            (0.006, -0.22 - 0.547 * j, a),
            pick=range(k, k + (24 if k == 154 else 22)),
            kind="roll",
        )
    cut = plane((0.417, 1, 0.264), 0.028, board("dfaa71"))
    logs.drop(
        "Sheared",
        (-1.664, -0.758),
        (0.074, 0.269, -0.279),
        pick=range(200, 222),
        cut=invert(cut),
        center=(0, -0.931, 1.178),
        kind="roll",
    )
    logs.drop(
        "Bole",
        (-1.759, 0.988),
        (0.018, -0.346, 0.241),
        pick=range(200, 222),
        cut=cut,
        center=(0, 0.613, 1.178),
        kind="roll",
    )
    fragments(
        (-1.811, -0.276, 0),
        0.625,
        0.418,
        15,
        [board("865130"), board(honey)],
        0.184,
        0.044,
        52,
    )


def cable_snarl():
    spool = Original(
        287,
        "Reel flange broken",
        "Snapped off a chord of the stamped drum. The orange winding still follows its original helix and its free lead crosses back through a loose loop before the two copper contacts",
    )
    cut = plane((0, -0.662, 1), 1.036, board(honey))
    with at((-0.334, 0.328, 0)):
        spool.take()
        with part("Core", (0, 0, 0.837)):
            spool.take("Reel", pick=[*range(40), *range(79, 85)])
            spool.take("Reel", pick=range(40, 79), cut=invert(cut))
        role("Core", "settle")
    spool.drop(
        "Cheek",
        (0.932, -0.039),
        (0.127, -1.412, -0.519),
        "Reel",
        range(40, 79),
        center=(0.581, -0.123, 1.179),
        cut=cut,
    )
    points = [
        (0.165, 0.707, 0.458),
        (0.203, 0.829, 0.573),
        (0.527, 0.801, 0.751),
        (0.615, 0.304, 0.582),
        (0.532, -0.286, 0.391),
        (0.21, -0.602, 0.184),
        (-0.472, -0.673, 0.044),
    ]
    points.extend(
        [
            (
                -0.472 + 0.413 * cos(a),
                -1.086 + 0.413 * sin(a),
                0.044 + 0.086 * soften((a + 3.259) / -1.41),
            )
            for a in [1.327 - 0.144 * j for j in range(46)]
        ]
    )
    points.extend(
        [(0.116, -0.814, 0.128), (0.371, -0.926, 0.059), (0.644, -1.114, 0.043)]
    )
    tube(points, 0.041, "Rdd601c", n=8)
    p = V(points[-1])
    v = V((0.874, -0.483, 0))
    stick(p, p + v * 0.162, 0.053, rubber, n=12)
    for s in sides:
        u = p + v * 0.159 + V((0.484, 0.875, 0)) * 0.024 * s
        stick(u, u + v * 0.083, 0.012, "Mba6d43", n=8)
    fragments(
        (0.591, -0.186, 0),
        0.914,
        0.682,
        14,
        [board("b67538"), board("d49b59")],
        0.075,
        0.027,
        84,
    )


def paint_accident():
    tins = Original(
        309,
        "Paint tins fell open",
        "Matched all four paint numbers to the tints in the truck. Kept 27 upright and spilled 12, 08 and 32 over the pallet edges. Two loose steel lids retain wet rings in the corresponding colours",
    )
    with at((-0.171, 0.432, 0)):
        tins.take(pick=range(68))
        with part("Can2", (-0.271, 0.259, 0.423)):
            tins.take(pick=range(126, 155))
        role("Can2", "settle")
    loose_tins = [
        (
            0,
            68,
            98,
            84,
            (-0.285, -0.258, 0.414),
            (-0.656, -0.498),
            (1.339, -0.689, -0.138),
            "Jbe3835",
            (-0.672, -0.837),
        ),
        (
            1,
            98,
            126,
            112,
            (0.279, -0.247, 0.355),
            (0.061, -0.473),
            (1.409, 0.788, 0.38),
            "Jee9a19",
            (0.313, -0.839),
        ),
        (
            3,
            155,
            184,
            170,
            (0.276, 0.266, 0.426),
            (0.823, 0.169),
            (1.476, -0.419, 0.368),
            "J476cad",
            (0.993, -0.234),
        ),
    ]
    for j, k, end, paint, p, xy, rot, c, spill in loose_tins:
        name = "Can" + str(j)
        with loose(name, xy, rot, origin=p, kind="roll"):
            tins.take(pick=range(k, end), skip=[paint, paint + 1])
            v = tins.center("Hull", [paint])
            cyl((v.x, v.y, v.z - 0.034), 0.211, 0.028, c, n=24)
        verts = hull(name).v
        lip = min(verts[-48:], key=lambda v: v.z)
        x, y = spill
        curl([lip, (lip.x, lip.y, 0.079), (x, y, 0.034)], 0.033, c, n=7)
        pool(
            "Tint" + str(j),
            (x, y),
            0.464,
            0.292,
            c,
            0.016,
            0.257 * j,
            37 + j,
            8,
            mix(c, "ffffff", 0.212),
        )
    for name, x, y, c in [
        ("Lid", -0.248, -1.234, "Jbe3835"),
        ("Can4", 0.977, -0.771, "J476cad"),
    ]:
        with loose(name, (x, y), (0.097, -0.126, 0.183), kind="bounce"):
            cyl(O, 0.224, 0.022, chrome, n=26)
            ring((0, 0, 0.015), 0.216, 0.012, steel, n=26, k=5)
            ring((0, 0, 0.012), 0.181, 0.015, c, n=23, k=5)
            ell((0.106, -0.054, 0.012), (0.048, 0.041, 0.012), c, n=10, m=4)
