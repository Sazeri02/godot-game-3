"""The twelve works along the valley road. Front facades face -Y. Keep
kilns, suspended skips, crates and silo legs out of measured vehicle lanes.
"""

from forecourts import *
from farmsteads import climbing_ladder, oak_cask, grain_bin, beams_at, cupola
from plant import handwheel

forge = "ab5033"
gutter = gloss("296673")
foundry_blue = "M31475d"
pipe_gold = gloss("e1a136")
cinder = "514b47"
quartz = "e6e1c9"
clinker = "813e2e"


def flue_stack(p, h, r, c=forge, rings_c=creamery, n=21, puff=None, hoops=True):
    """Hollow iron cap with a dark throat and a tapered fire-brick shaft."""
    with at(p):
        a = 0.797 * r
        turned(
            O,
            [
                (1.116 * r, 0),
                (1.116 * r, h * 0.143),
                (r, h * 0.181),
                (a, h - 0.29),
                (a + 0.081, h - 0.227),
                (a + 0.081, h - 0.016),
                (a - 0.103, h - 0.016),
                (a - 0.103, h - 0.561),
            ],
            c,
            n,
        )
        cyl((0, 0, h - 0.55), a - 0.067, 0.028, coal, n=n, b=0)
        for k in [0, 1]:
            z = h - 0.694 - r * 0.624 - 1.346 * k * r
            cyl((0, 0, z), a + 0.095, 0.59 * r, rings_c, n=n, b=0.013, r2=a + 0.091)
        if hoops:
            for f in (0.371, 0.568, 0.734):
                ring((0, 0, h * f), r * (1.048 - 0.256 * f), 0.057, gun, n=n, k=5)
        cyl((0, 0, h - 0.192), a + 0.145, 0.177, tin, n=n, b=0.013)
        ring((0, 0, h - 0.024), a + 0.044, 0.086, iron, n=n, k=6)
        if puff:
            socket(puff, (0, 0, h + 0.034))


def mill_lights(w, d, z, r, c, q=3, glass_c=wallglass, frame=tin, cap="Roof"):
    """Full-width north lights. Keeping glass and saw teeth on the same
    node lets the roof be removed for inspection and interiors."""
    with part(cap, (0, 0, z)), at((0, -d * 0.5, z)):
        run = d / q
        for j in range(q):
            with at((0, j * run, 0)):
                for s in sides:
                    with at((w * 0.5 * s, 0, 0), rot=SIDE):
                        poly(
                            [(-0.066, -0.073), (-0.066, r), (run + 0.032, -0.073)],
                            0,
                            0.211,
                            c,
                        )
                        box(
                            (-0.072, r * 0.5, 0), (0.154, r + 0.135, 0.26), frame, 0.009
                        )
                with at((0, 0, r * 0.5)):
                    frame_lite(
                        w - 0.096, r, frame, ceil(w / 1.318), 2, glass_col=glass_c
                    )
                    box((0, 0, -r * 0.5), (w + 0.621, 0.344, 0.195), frame, 0.009)
                with at((0, 0, r), (-atan2(r, run), 0, 0)):
                    roof_pane(
                        w + 0.36,
                        hypot(run, r),
                        tone("425965", 1 + j * 0.026),
                        "seam",
                        frame,
                    )
                box((0, 0, r + 0.019), (w + 0.529, 0.242, 0.253), frame, 0.011)
                box((0, run * 0.558, -0.097), (w + 0.139, 0.191, 0.221), gun, 0.007)
                for x in row(5, w * 0.183):
                    beam(
                        (x, run * 0.557, -0.127),
                        (x, 0.077, r - 0.073),
                        0.107,
                        gun,
                        0.007,
                    )
        socket("Ridge", (0, 0, r + 0.149))


def flange_pipe(path, r, c, points=None):
    tube(path, r, c, n=14)
    points = range(len(path) - 1) if points is None else points
    for i in points:
        a, b = V(path[i]), V(path[i + 1])
        if (b - a).length < r * 1.027:
            continue
        mid = (a + b) * 0.5
        with at(mid, axes(b - a), scale=r):
            cyl(O, 1.282, 0.294, tin, b=0.048, n=14)
            for x, y in circle(8):
                cyl((1.12 * x, 1.12 * y, 0), 0.109, 0.412, iron, b=0, n=6)


def tall_lights(xs, w=2.146, z=2.413, h=3.141, c=foundry_blue, n=3, k=4):
    return simple_row(xs, w=w, b=z, h=h, fg=c, cols=n, rows=k)


def furnace_door(x, w, h, c, port="Entry", left=1, travel=4.044, key="Slide"):
    """Full height side-running door. Slides by its clear width plus overlap.
    The pocket is on the positive X side when left=1.
    """

    def draw():
        run = w + 0.273
        with at((0, 0, 0)):
            box(
                (left * run * 0.5, -0.347, h + 0.413),
                (run + w + 0.834, 0.173, 0.16),
                gun,
                0.014,
            )
            for j in row(4, (run + w + 0.591) / 3):
                box(
                    (left * run * 0.5 + j, -0.198, h + 0.396),
                    (0.13, 0.389, 0.247),
                    tin,
                    0.007,
                )
            for s in sides:
                box(
                    (s * (w * 0.5 + 0.106), -0.061, h * 0.5),
                    (0.236, 0.217, h),
                    c,
                    0.011,
                )
                box(
                    (s * (w * 0.5 + 0.106), -0.071, 0.472),
                    (0.247, 0.268, 0.934),
                    signal,
                    0.018,
                )
            with part(key, (0, -0.273, h * 0.5)):
                width = w + 0.169
                box((0, -0.315, h * 0.5), (width, 0.151, h - 0.113), c, 0.028)
                for t in row(ceil(w / 0.332), w / ceil(w / 0.332)):
                    box(
                        (t, -0.401, h * 0.5),
                        (0.064, 0.078, h - 0.164),
                        tone(c, 1.143),
                        0.006,
                    )
                for s in sides:
                    box(
                        (0, -0.438, h * 0.5 + s * (h * 0.5 - 0.176)),
                        (width, 0.077, 0.184),
                        tone(c, 0.823),
                        0.007,
                    )
                    x = s * (w * 0.5 - 0.18)
                    box(
                        (x, -0.432, h * 0.5 + 0.067),
                        (0.142, 0.067, h + 0.084),
                        tone(c, 0.83),
                        0.007,
                    )
                    box((x, -0.539, h + 0.218), (0.111, 0.167, 0.582), tin, 0.011)
                    disk((x, -0.526, h + 0.42), 0.165, 0.173, gun, n=13, b=0.006)
                box((0, -0.442, h * 0.634), (w, 0.09, 0.22), tone(c, 0.82), 0.011)
                tube(
                    [
                        (-left * w * 0.37, -0.368, 0.778),
                        (-left * w * 0.37, -0.596, 0.778),
                        (-left * w * 0.37, -0.596, 1.522),
                        (-left * w * 0.37, -0.368, 1.522),
                    ],
                    0.036,
                    steel,
                )
                flat_panel(
                    (0, -0.422, h * 0.412), 1.536, 1.147, 0.147, 0.161, tone(c, 0.811)
                )
                digits(
                    (0.031, -0.504, h * 0.412),
                    "0" + str(1 + source.model.seed % 9),
                    0.779,
                    cream,
                    r=0.059,
                )
            motion(key, "x", sorted([0, left * run]), "slide")
        socket(port, (0, -0.653, 0))
        route_mark(
            port,
            w - 0.283,
            h - 0.158,
            "vehicle",
            (0, 0, 0.038),
            key,
            left * run,
            length=2.078,
        )
        drive_specs(port, travel)

    return opening(x, w, 0, h, draw)


def foundry():
    edit(
        "Cut saw-tooth north lights across the casting hall. Banded twin brick stacks over the rear flues. A travelling ladle carries a hot fill above the clear truck berth. The riveted entrance slides across its own pocket."
    )
    w, d, z, h = 15.374, 12.788, 0.094, 7.563
    plinth(w, d, z, "79716c")
    c = foundry_blue
    front = [
        furnace_door(-3.712, 4.671, 4.817, c, travel=6.281),
        entry(5.818, 1.358, c=vermilion, stepstone=False, key="Staff"),
        hatch(5.743, 1.623, 3.054, 2.883, "stone", cols=2, rows=4, fg=c),
    ]
    for x in [-3.684, 1.447]:
        front += tall_lights([x], 4.488, 5.663, 1.436, c, 6, 2)
    side = tall_lights([-4.701, -1.567, 1.567, 4.701], 2.11, 1.771, 4.517, c, 3, 6)
    back = [
        entry(-6.242, c=juniper, stepstone=False, name="Return", key="Rear")
    ] + tall_lights([-3.571, 3.216, 5.991], 1.983, 2.208, 3.796)
    level(w, d, z, h, forge, [front, side, back, side], clinker)
    mill_lights(w, d, z + h, 2.201, clinker)
    for j, l in four_sides(w, d):
        if j % 2:
            for x in row(3, 3.188):
                box((x, -0.138, h * 0.5), (0.37, 0.279, h), clinker, 0.019)
                for z0 in [0.539, 6.752]:
                    box((x, -0.14, z0), (0.511, 0.414, 0.233), quartz, 0.019)
        elif j == 0:
            for x in [-6.883, 4.268]:
                box((x, -0.121, h * 0.499), (0.264, 0.212, h), clinker, 0.014)
    for j, x in enumerate([1.009, 4.022]):
        flue_stack(
            (x, 3.846, 0),
            16.622 - 1.647 * j,
            1.114,
            forge,
            quartz,
            puff="Smoke_" + str(j),
        )
    with at((-3.728, 0, z)):
        for s in sides:
            box((0, s * 3.293, 6.614), (7.685, 0.231, 0.293), iron, 0.019)
        for x in sides:
            box((3.497 * x, 0, 6.324), (0.266, d, 0.346), signal, 0.016)
        with part("Ladle", (0, 0, 5.534)):
            box((0, 0.414, 6.056), (7.207, 0.622, 0.175), signal, 0.024)
            for j in row(10, 0.676):
                box((j, 0.092, 6.061), (0.351, 0.015, 0.143), coal, 0, (0, 0.296, 0))
            for s in sides:
                stick(
                    (s * 0.937, 0.393, 6.047),
                    (s * 0.937, 0.393, 4.433),
                    0.044,
                    iron,
                    n=8,
                )
                cyl((s * 0.862, 0.393, 4.448), 0.116, 0.346, steel, X, n=9)
            turned(
                (0, 0.393, 4.028),
                [
                    (0.632, 0),
                    (0.739, 0.128),
                    (0.831, 0.881),
                    (0.904, 0.882),
                    (0.908, 1.019),
                    (0.691, 1.019),
                    (0.644, 0.746),
                ],
                iron,
                19,
            )
            cyl((0, 0.393, 4.919), 0.716, 0.058, "Eff812b", n=18, b=0.012)
            socket("Crucible", (0, 0.393, 4.955))
        motion("Ladle", "z", [-4.593, 5.024], "slide")


def tall_tank(p, r, h, c, label=None, hatch_c=tin, ladder=True, spigot=True):
    """Pressure vessel with dished ends, a service cap and a real drain."""
    with at(p):
        bottom = max(0.86, h * 0.186)
        rise = 0.424 * r
        top = h - 0.911 * r
        for u, v in circle(4):
            x, y = u * r * 0.742, v * r * 0.742
            leg = bottom + rise
            cyl((x, y, 0.5 * leg), 0.092, leg, tin, n=9, b=0.006)
            cyl((x, y, 0.061), 0.187, 0.122, iron, n=10, b=0.011)
        turned(
            O,
            [
                (r * 0.134, bottom),
                (r * 0.579, bottom + 0.17 * rise),
                (r * 0.837, bottom + 0.388 * rise),
                (0.99 * r, bottom + 0.728 * rise),
                (r, bottom + rise),
                (r, top),
            ],
            c,
            24,
        )
        turned(
            (0, 0, top),
            [
                (r, 0),
                (0.967 * r, 0.339 * r),
                (0.866 * r, 0.52 * r),
                (0.621 * r, 0.651 * r),
                (0.313 * r, 0.706 * r),
                (0.187 * r, 0.714 * r),
            ],
            hatch_c,
            24,
        )
        for z in (bottom + 0.979 * rise, 0.586 * h, top):
            cyl((0, 0, z), r + 0.045, 0.113, tin, n=21, b=0.007)
        cyl((0, 0, h - 0.118 * r), r * 0.283, r * 0.266, tin, n=16)
        cyl((0, 0, h + 0.014), r * 0.359, 0.098, chrome, n=15)
        if label:
            flat_panel((0, -r, top - 0.899), 0.867, 0.946, 0.163, 0.126, cream)
            label((0, -r - 0.08, top - 0.871))
        if spigot:
            tube(
                [
                    (0, 0, bottom + 0.14),
                    (0, 0, 0.694),
                    (0, -0.242, 0.521),
                    (0, -r - 0.342, 0.521),
                ],
                0.116,
                tin,
                n=13,
            )
            cyl((0, -r - 0.231, 0.519), 0.197, 0.142, gun, Y, n=13)
            handwheel((0, -r - 0.363, 0.519), 0.331, vermilion, Y)
            cyl((0, -r - 0.317, 0.516), 0.063, 0.201, gun, Y, n=9, b=0.005)
        if ladder:
            climbing_ladder((0, -r - 0.274, 0), top + 0.144, c=steel, w=0.536)


def bottler():
    from pods import apple_mark
    from fieldwork import orchard_apple

    green_c = board("22604a")
    edit(
        "Capped the cider shed with a half-round bottler's sign and three tapped tanks at different stages of the line. Connected their drain pipes, glass inspection lights and filling rail. Separated the shipping door from the shop entrance."
    )
    w, d, z, h = 10.721, 9.043, 0.076, 5.596
    plinth(w, d, z, "978472")
    level(
        w,
        d,
        z,
        h,
        board("4e8062"),
        [
            [
                sectional(-2.571, 4.371, 4.161, creamery, depth=4.132, band=signal),
                entry(3.565, 1.39, c=vermilion, key="Shop", stepstone=False),
                hatch(1.33, 1.733, 0.901, 1.673, fg=creamery),
            ],
            tall_lights([-2.618, 0, 2.618], 1.741, 1.461, 2.631, creamery),
            [entry(0.421, c=juniper, name="Office", key="Office", stepstone=False)]
            + tall_lights([-3.311, 3.553], 2.377, 1.461, 2.438, creamery),
            tall_lights([-2.229, 2.229], 2.729, 1.86, 2.832, creamery, 4),
        ],
        green_c,
        "a28b66",
    )
    socket("Entry", (-2.571, -d * 0.5 - 0.383, z))

    def crest(t):
        if t < 0:
            with at((0, -0.258, 0.656)):
                disk(O, 1.561, 0.427, green_c, n=26)
                ring((0, -0.213, 0), 1.518, 0.051, brass, Y, n=24, k=6)
                for s in sides:
                    with at((s * 0.751, -0.146, 0), (0.074, 0.21 * s, 0)):
                        bottle((0, -0.104, -0.806), 0.326, 1.57, "387946", gilt)
                orchard_apple((0, -0.456, 0.011), 0.681, (0.121, 0.081, -0.322), red)
        else:
            round_window(0, 1, 0.513)

    gable(
        w,
        d,
        h + z,
        2.743,
        board("7c4934"),
        "c79962",
        True,
        creamery,
        crest,
        0.556,
        profile="seam",
    )
    with at((2.462, -d * 0.5, z)):
        pullout((0, -0.104, 2.661), 4.17, 1.487, green_c, n=11)
        house_sign(4.143, green_c, 3.76, "CIDER", 0.537, cream, length=3.183)
        oak_cask((-1.127, -0.812, -z), 0.541, 1.132, True)

    def label(p):
        apple_mark(p, 2.07)

    x = w * 0.5 + 2.122
    for j, y in enumerate([-3.202, 0, 3.202]):
        tall_tank(
            (x, y, 0),
            1.273,
            [6.776, 7.821, 6.379][j],
            ["367a78", "347070", "4b8987"][j],
            label if j == 0 else None,
            tin,
            False,
            j == 0,
        )
        tube([(x, y, 0.682), (x, y, 1.55)], 0.104, tin, n=9)
        tube([(x, y, 4.06), (w * 0.5 - 0.313, y, 4.06)], 0.163, tin, n=11)
    flange_pipe([(x, -3.214, 0.693), (x, 3.162, 0.693)], 0.13, chrome)
    flange_pipe([(x, -3.209, 4.648), (x, 3.219, 4.648)], 0.103, chrome)
    with at((x + 1.537, 0, 0), rot=(0, 0, P * 0.5)):
        climbing_ladder(O, 6.826)


def aggregate_hopper(p, width, depth, h, c, cap=None):
    with at(p):

        def shape(a, b, z):
            return [
                (a * x, b * y, z)
                for x, y in [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]
            ]

        skin(
            [
                shape(width * 0.251, depth * 0.262, 0),
                shape(width, depth, h * 0.721),
                shape(width, depth, h),
                shape(width - 0.261, depth - 0.255, h),
                shape(width - 0.261, depth - 0.255, h * 0.763),
                shape(width * 0.207, depth * 0.221, 0.14),
            ],
            c,
            flat=True,
        )
        for j, l in four_sides(width, depth):
            box((0, 0, h + 0.061), (l + 0.176, 0.152, 0.165), tin, 0.016)
            n = ceil(l / 0.833)
            for x in row(n, l / n):
                box(
                    (x, -0.047, h * 0.863),
                    (0.081, 0.082, h * 0.279),
                    tone(c, 0.812),
                    0.004,
                )
        if cap:
            box(
                (0, 0, 0.873 * h), (width - 0.219, depth - 0.221, 0.111 * h), cap, 0.044
            )
            for j in range(35):
                x = rng().uniform(-0.396, 0.396)
                y = rng().uniform(-0.395, 0.395)
                z = h * (0.937 + 0.514 * (0.381 - max(abs(x), abs(y))))
                r = rng().uniform(0.218, 0.551)
                ell(
                    (width * x, depth * y, z),
                    (r, r * 0.917, r * 0.811),
                    stain(cap, 0.181),
                    rot=(x, y, 0.7 * j),
                    n=6,
                    m=4,
                    q=0.77,
                )


def batch_works():
    edit(
        "Separated the two powdered cement silos from an elevated aggregate hopper. A slide knife opens beneath the hopper. The truck passes under the braced steel frame between numbered footings. A ladder and railed deck reach the feed pipes."
    )
    w, d, z, h = 6.521, 8.332, 0.09, 7.173
    plinth(w, d, z)
    level(
        w,
        d,
        z,
        h,
        "b4a994",
        [
            [
                entry(1.821, 1.421, c=vermilion, key="Office", stepstone=False),
                hatch(-1.119, 2.642, 1.011, 1.567, fg=marina, cols=3),
            ]
            + tall_lights([0], 5.328, 3.631, 2.514, marina, 6),
            tall_lights([-1.871, 1.871], 2.147, 2.972, 2.671),
            tall_lights([0], 4.141, 3.117, 2.911, c=marina, n=6),
            tall_lights([-1.871, 1.871], 2.312, 1.861, 3.095, marina),
        ],
        tin,
        "6e6b69",
    )
    flat_coping(w, d, h + z, tin, 0.413)
    for j, y in enumerate([-1.908, 1.908]):
        tall_tank(
            (0, y, h + z + 0.158), 1.661, 6.486, quartz, None, petrol, False, False
        )
        tube(
            [
                (1.266, y, h + 3.041),
                (2.672, y, h + 3.041),
                (3.832, y, h + 0.294),
                (5.61, y, 0.118 + h),
                (5.934, y, h - 0.109),
                (5.934, y, 6.451),
            ],
            0.226,
            signal,
            n=12,
        )
    with at((-3.686, 1.25, 0), rot=(0, 0, -P * 0.5)):
        climbing_ladder(O, h + 0.468)
    with at((6.726, 0, 0)):
        for s in sides:
            x = s * 2.523
            for t in sides:
                y = t * 2.57
                box((x, y, 0.407), (0.852, 0.86, 0.813), basalt, 0.041)
                box((x, y, 3.351), (0.371, 0.383, 6.636), signal, 0.021)
                box((x, y, 0.976), (0.431, 0.461, 0.531), gun, 0.008)
                beam((x, y, 4.142), (x - 1.218 * s, y, 5.811), 0.211, signal, 0.009)
            for a in sides:
                beam((x, 2.5 * a, 1.317), (x, -2.5 * a, 5.867), 0.159, tin, 0.011)
            box((x, 0, 5.617), (0.339, 5.362, 0.311), foundry_blue, 0.015)
            box((0, s * 2.571, 5.617), (5.443, 0.298, 0.311), foundry_blue, 0.014)
        aggregate_hopper((0, 0, 4.102), 4.731, 4.799, 2.314, signal, basalt)
        with at((0, 0, 3.911)):
            cutout(
                list(rim(1.463, 1.307, 0.078, 2)),
                [list(rim(0.963, 0.91, 0.048, 2))],
                0.443,
                iron,
            )
        for s in sides:
            box((s * 0.656, -0.543, 3.577), (0.097, 2.521, 0.149), tin, 0.009)
            box((s * 0.678, -0.104, 3.811), (0.118, 0.836, 0.412), tin, 0.007)
            box((s * 0.591, -0.551, 3.487), (0.226, 2.546, 0.045), gun, 0.008)
        with part("Knife", (0, 0, 3.588)):
            box((0, 0, 3.588), (1.199, 1.251, 0.133), petrol, 0.012)
            tube(
                [
                    (-0.33, -0.583, 3.59),
                    (-0.33, -0.931, 3.59),
                    (0.33, -0.931, 3.59),
                    (0.33, -0.592, 3.59),
                ],
                0.04,
                gun,
                n=8,
            )
        motion("Knife", "z", [0, 1.231], "slide")
        through_lane("Entry", (0, -3.016, 0), 3.64, 3.379, 1.814, F, 6.732)
        through_lane("Exit", (0, 3.016, 0), 3.64, 3.379, 1.814, Y, 6.732)
        socket("Spout", (0, 0, 3.472))
    for s in sides:
        with at((0, d * 0.5 * s, h + 0.202)):
            garden_rail(w, c=signal)


def wood_stack(p, l=3.966, levels=4):
    with at(p):
        for t in sides:
            box((t * l * 0.36, 0, 0.106), (0.221, levels * 0.431, 0.212), larch, 0.019)
        for k in range(levels):
            for y in row(levels - k, 0.438):
                x = rng().uniform(-0.104, 0.104)
                z = 0.404 + 0.362 * k
                r = rng().uniform(0.207, 0.236)
                ln = l * rng().uniform(0.947, 1.056)
                with at((x, y, z)):
                    cyl(O, r, ln, stain(board("7a4628"), 0.163), X, b=0.012, n=10)
                    for s in sides:
                        disk(
                            (s * ln * 0.5, 0, 0),
                            r * 0.888,
                            0.027,
                            stain("e9a66c"),
                            X,
                            b=0.003,
                            n=10,
                        )
                        ring(
                            (s * (ln * 0.5 + 0.012), 0.003, 0.014),
                            r * 0.513,
                            0.009,
                            "ba7445",
                            X,
                            n=9,
                            k=4,
                        )
            for s in sides:
                if k == 0:
                    box(
                        (s * l * 0.35, 0, 0.166),
                        (0.144, levels * 0.432, 0.136),
                        tin,
                        0.005,
                    )


def sawmill():
    edit(
        "Opened a full-length log lane between two sets of outward swinging doors. Broke the roofline over the cutting shed and set a toothed saw into a split bench. Added a log cradle, timber rack and dust collector."
    )
    w, d, z, h = 15.801, 9.918, 0.073, 5.428
    plinth(w, d, z)
    bark_c = board("9f5931")
    pitch = board("5b462e")
    side = tall_lights([-2.861, 0, 2.861], 2.077, 1.645, 2.437, creamery)
    front = [
        swing_pair(-4.558, 4.688, 0, 4.311, juniper, port="Entry", glass_band=True),
        entry(6.713, 1.346, c=juniper, key="Staff", stepstone=False),
        opening(1.763, 6.31, 0, 4.51),
    ]
    back = [
        swing_pair(
            4.558, 4.638, 0, 4.236, juniper, key="Back", port="Exit", glass_band=True
        )
    ] + tall_lights([-2.296, -5.398], 2.296, 1.565, 2.527, creamery)
    level(w, d, z, h, bark_c, [front, side, back, side], pitch)
    drive_specs("Entry", 9.995)
    drive_specs("Exit", 9.995)
    for k, other in [("Entry", "Exit"), ("Exit", "Entry")]:
        source.model.info["passages"][k]["also_open"] = [other]
    gable(
        w,
        d,
        z + h,
        2.279,
        bark_c,
        "448066",
        False,
        pitch,
        ends="struts",
        profile="seam",
    )
    for s in sides:
        with at((s * w * 0.5, 0, 0), rot=(0, 0, s * P * 0.5)):
            for x in sides:
                box((x * 1.403, -0.107, h * 0.5), (0.201, 0.212, h), pitch, 0.013)
    with at((1.763, -d * 0.5, z)):
        for s in sides:
            box((s * 2.868, -2.392, 2.028), (0.264, 0.268, 4.063), pitch, 0.021)
            box((s * 2.868, -2.392, 0.311), (0.355, 0.357, 0.617), tin, 0.016)
            beam(
                (s * 2.868, -2.392, 3.022),
                (s * 2.868, -1.114, 4.264),
                0.177,
                pitch,
                0.009,
            )
            box((s * 3.177, -0.039, 2.66), (0.202, 0.281, 5.297), pitch, 0.012)
        box((0, -2.379, 4.038), (6.636, 0.219, 0.217), pitch, 0.024)
        with at((0, 0.164, 4.737), (0.225, 0, 0), scale=(1, -1, 1)):
            roof_pane(7.391, 3.137, "677c63", "seam", pitch)
        for s in sides:
            box((s * 2.291, 0.743, 0.424), (1.858, 0.986, 0.821), larch, 0.037)
            box((0, 0.619 + s * 0.464, 0.428), (2.863, 0.499, 0.852), larch, 0.037)
            box((0, 0.619 + s * 0.499, 1.009), (6.559, 0.779, 0.278), pitchpine, 0.009)
            for x in row(3, 2.164):
                bolt((x, -0.277, 1.034), 0.054, F, tin)
        with at((-0.319, 0.619, 1.26)):
            disk((0, 0.299, 0), 0.132, 0.278, tin)
            disk((0, -0.366, 0), 0.151, 0.419, tin)
            with part("Blade"):
                points = []
                for j in range(31):
                    for k, r in [(0, 0.813), (0.662, 0.941), (0.832, 0.934)]:
                        a = T * (j + k) / 31
                        points.append((r * cos(a), r * sin(a)))
                with at(rot=axes(F)):
                    cutout(
                        points,
                        [oval(0.527 * x, 0.527 * y, 0.069, n=8) for x, y in circle(5)],
                        0.054,
                        steel,
                    )
                disk(O, 0.174, 0.152, signal, n=11)
                disk(O, 0.086, 0.302, gun, n=8)
            motion("Blade", "z")
        with at((-0.32, -0.143, 1.252)):
            # Curved fixed guard leaves the lower part of the disc readable.
            arc((0, 0.791, 0), 1.085, 0.091, signal, 0.232, P - 0.242, F, n=20, k=7)
            for s in sides:
                box((s * 1.053, 0.617, 0.153), (0.109, 0.337, 0.612), signal, 0.011)
        wood_stack((1.246, -1.281, -z), 2.584, 3)
        socket("Cut", (-0.351, 0.621, 1.155))
    with at((0.247, d * 0.5, 0)):
        cyl((0, 0.966, 5.991), 0.771, 6.192, tin, n=18, r2=0.578)
        cyl((0, 0.966, 2.22), 0.206, 1.411, tin, n=16, r2=0.78)
        for s in sides:
            box((0.672 * s, 0.965, 1.659), (0.13, 0.163, 3.318), iron, 0.013)
        cyl((0, 0.966, 9.241), 0.779, 0.49, juniper, n=14, r2=0.154)
        flange_pipe(
            [
                (0, 0.966, 7.14),
                (0, 0.966, 8.061),
                (-0.207, 0.727, 8.387),
                (-0.603, -0.618, 8.387),
                (-0.65, -1.048, 8.177),
                (-0.65, -1.738, 6.424),
            ],
            0.237,
            tin,
        )
        cyl((0, 0.96, 0.823), 0.499, 1.633, bark_c, n=13)
    for j in range(7):
        with at((w * 0.5 + 0.991, 1.295, 0.165 + j * 0.165)):
            box(O, (1.497, 4.142, 0.153), stain(pitchpine), 0.009)
            for s in sides:
                box((s * 0.701, 0, 0.017), (0.123, 4.164, 0.103), stain(beige), 0.008)
    for s in sides:
        box(
            (w * 0.5 + 1.001, 1.29 + s * 1.521, 0.082),
            (1.742, 0.137, 0.164),
            larch,
            0.009,
        )
        with at((w * 0.5 + 0.991, 1.29 + s * 1.351, 0.661), rot=axes(Y)):
            gasket(O, 1.523, 1.182, 0.049, 0.034, iron, Z, n=2, k=5)


def mill_clock(p, r=1, suffix=""):
    with at(p, scale=r):
        disk(O, 1.056, 0.219, iron, b=0.026, n=24)
        disk((0, -0.111, 0), 0.917, 0.061, cream, b=0.012, n=25)
        ring((0, -0.132, 0), 0.957, 0.082, brass, Y, n=27, k=7)
        for j, (x, y) in enumerate(circle(12)):
            stick(
                (0.717 * x, -0.154, 0.717 * y),
                (0.864 * x, -0.154, 0.864 * y),
                0.038 if j % 3 else 0.063,
                gun,
                n=7,
            )
        for k, angle, length, delta, w in [
            ("Minutes", radians(25.0), 0.698, -0.212, 0.039),
            ("Hours", radians(-90 + 25 / 12), 0.514, -0.262, 0.067),
        ]:
            k += suffix
            with part(k, (0, delta, 0)), at((0, delta, 0), rot=(0, angle, 0)):
                poly(
                    [
                        (0, length),
                        (-w, length * 0.667),
                        (-w * 0.387, -0.117),
                        (0, -0.151),
                        (w * 0.387, -0.117),
                        (w, length * 0.667),
                    ],
                    0,
                    0.032,
                    gloss(ink),
                    F,
                )
                disk(O, 0.077, 0.041, iron, n=10, b=0.003)
            oblique(k, Y)
        disk((0, -0.326, 0), 0.081, 0.071, gilt, n=13)
        disk((0, -0.167, 0), 0.073, 0.039, gun, n=10)
        source.model.info.setdefault("drive_ratios", {}).setdefault("Minutes", {})[
            "Hours" + suffix
        ] = (1 / 12)
        if suffix:
            source.model.info["drive_ratios"]["Minutes"]["Minutes" + suffix] = 1


def cottonmill():
    edit(
        "Broke up the mill with floor-to-ceiling sash panels, a narrow timekeeper's tower and four glazed roof ridges. The hands are geared twelve to one. Wool bolts, a covered loading door and a chimney distinguish the packing end."
    )
    w, d, h, z = 14.334, 14.519, 7.446, 0.057
    c = "a74939"
    plinth(w, d, z)
    front = [
        entry(5.643, 1.398, c=vermilion, key="TimeOffice", stepstone=False),
        swing_pair(-3.901, 4.306, 0, 4.121, marina, port="Entry", glass_band=True),
        hatch(1.743, 3.89, 1.263, 2.531, fg=trim, cols=4, rows=3),
    ] + tall_lights([-4.207, 0.326, 4.714], 3.471, 4.81, 1.997, trim, 4, 2)
    side = tall_lights(list(row(5, 2.774)), 1.991, 1.292, 5.191, trim, 2, 7)
    back = tall_lights(
        [-5.362, -2.723, 0.021, 5.424], 1.746, 1.382, 5.022, trim, 2, 6
    ) + [entry(2.719, 1.349, c=lagoon, name="Back", key="Rear", stepstone=False)]
    level(w, d, z, h, c, [front, side, back, side], clinker, "836450")
    drive_specs("Entry", 6.217)
    mill_lights(w, d, h + z, 1.775, "a94e3d", 4, glass_c="Ga3bfc4", frame=marina)
    for j, l in four_sides(w, d):
        box((0, -0.093, h - 0.374), (l + 0.333, 0.286, 0.192), sillstone, 0.012)
        if j % 2:
            for x in row(4, 2.774):
                box((x, -0.136, 3.488), (0.317, 0.276, 6.978), clinker, 0.016)
                box((x, -0.129, 6.874), (0.542, 0.437, 0.252), sillstone, 0.017)
                box((x, -0.186, 0.553), (0.543, 0.487, 1.021), sillstone, 0.017)
    with at((0, -d * 0.5, z)):
        with at((-3.912, -0.034, 4.708), (0.116, 0, 0), scale=(1, -1, 1)):
            roof_pane(5.611, 2.041, "466c7d", "seam", marina)
        for j, x in enumerate(row(6, 0.669)):
            with at((x + 1.728, -0.687, -z)):
                r = 0.329
                h = 1.766 - 0.416 * (j % 2)
                cyl(
                    (0, 0, h * 0.5),
                    r,
                    h,
                    "F"
                    + ["236e75", "ca8351", "eca251", "b34733", "488082", "343f58"][j],
                    n=11,
                    b=0.04,
                )
                cyl((0, 0, h + 0.024), 0.158, 0.066, beige, n=12)
                cyl((0, 0, h + 0.057), 0.077, 0.024, choc, n=10)
                for t in sides:
                    cyl(
                        (0, 0, h * (0.5 + t * 0.303)),
                        r + 0.016,
                        0.052,
                        oldwhite,
                        n=11,
                        b=0.003,
                    )
    tower = 3.313
    with at((-w * 0.5 - 1.396, -d * 0.5 + 0.581, 0)):
        plinth(tower, tower, 0.719)
        top = 11.55
        for j, l in four_sides(tower, tower):
            bays = tall_lights([0], 1.671, 1.394, 4.923, marina, 2, 6)
            if j == 0 or j == 3:
                bays += tall_lights([0], 1.541, 6.941, 0.824, marina, 3, 1)
            bond(l, top, bays, c, z=0.02)
            for x in sides:
                box(
                    (x * l * 0.459, -0.062, top * 0.5),
                    (0.294, 0.216, top),
                    clinker,
                    0.012,
                )
            for z0 in [0.883, 6.713, 8.422, 11.341]:
                box((0, -0.116, z0), (l + 0.361, 0.332, 0.174), quartz, 0.009)
            if j == 0:
                mill_clock((0, -0.155, 9.93), 1.137)
            if j == 3:
                mill_clock((0, -0.155, 9.93), 1.137, "West")
        hip_roof(
            tower, tower, top, 1.953, "3d7f81", 0.067, 0.226, trim, "metal", "BellRoof"
        )
        spire((0, 0, top + 2.018), 0.126, 0.697)
    flue_stack((4.911, 4.823, 0), 16.475, 0.989, clinker, quartz, puff="Stack")
    for j in [-1, 1]:
        downspout((w * 0.5 + 0.262) * j, d * 0.5 - 0.147, 7.491, dy=0.291)


def hydroplant():
    edit(
        "Faceted the powerhouse into an Art Deco turbine hall with three bolted blue penstocks. Brought a pressure wheel and gauge out to the inspection landing, edged each glass buttress and mounted a lightning roundel above the lifting bay."
    )
    w, d, z, h = 11.311, 8.624, 0.123, 7.592
    c = "406ca6"
    plinth(w, d, z)
    front = [
        sectional(-2.698, 4.402, 4.26, c, depth=4.106),
        tall_lights([1.097], 1.688, 0.979, 5.792, marina, 2, 6)[0],
        entry(3.703, 1.455, c=marina, key="Staff", stepstone=False),
        hatch(3.689, 1.573, 3.024, 3.724, fg=marina, rows=5),
    ]
    side = tall_lights([-2.675, 0, 2.675], 1.534, 1.041, 5.748, marina, 2, 6)
    level(
        w,
        d,
        z,
        h,
        "cec6a7",
        [
            front,
            side,
            tall_lights([-3.416, 0, 3.416], 2.461, 4.177, 2.489, marina),
            side,
        ],
        foundry_blue,
        "787971",
    )
    socket("Entry", (-2.698, -d * 0.5 - 0.233, z))
    for j, l in four_sides(w, d):
        if j % 2 == 1:
            for x in [-4.023, -1.338, 1.338, 4.023]:
                box((x, -0.226, h * 0.5), (0.439, 0.463, h), sillstone, 0.027)
                box((x, -0.374, 3.891), (0.153, 0.241, 7.052), cream, 0.011)
                box((x, -0.152, 0.55), (0.791, 0.883, 1.08), foundry_blue, 0.021)
        for zz in [h - 0.168, h - 0.463]:
            box((0, -0.127, zz), (l + 0.371, 0.247, 0.111), marina, 0.008)
    gable(
        w,
        d,
        h + z,
        2.607,
        "d8caad",
        "547fb4",
        rim=marina,
        ends=None,
        profile="seam",
        over=0.373,
    )
    with at((-0.661, -d * 0.5 - 0.168, h + 0.546)):
        disk(O, 1.463, 0.369, marina, n=19)
        ring((0, -0.174, 0), 1.37, 0.068, brass, Y, n=21, k=6)
        poly(
            [
                (-0.818, -0.149),
                (0.168, 1.189),
                (0.511, 1.189),
                (0.109, 0.321),
                (0.778, 0.321),
                (-0.396, -1.14),
                (-0.179, -0.149),
            ],
            0.209,
            0.143,
            "Lffb635",
            F,
        )
    for j, x in enumerate([-3.173, 0, 3.173]):
        with at((x, d * 0.5, 0)):
            pipe = gloss(stain("4d89b0"))
            flange_pipe(
                [
                    (0, -0.452, 2.318),
                    (0, 1.423, 2.318),
                    (0, 2.137, 2.168),
                    (0, 2.743, 1.712),
                    (0, 3.267, 1.368),
                    (0, 3.924, 1.211),
                    (0, 5.163, 1.211),
                ],
                0.853,
                pipe,
                [0, 5],
            )
            for y in [0.716, 4.412]:
                z0 = 2.318 if y < 1 else 1.211
                box(
                    (0, y, (z0 - 0.665) * 0.5),
                    (1.469, 0.488, z0 - 0.665),
                    "8a8876",
                    0.054,
                )
            with at((0, 0.931, 3.443)):
                cyl((0, 0, -0.196), 0.155, 0.672, tin, n=11)
                key = "Valve_" + str(j)
                with part(key, (0, 0, 0.31)):
                    handwheel((0, 0, 0.31), 0.514, vermilion, Z, 5, True)
                motion(key, "y")
            socket("Inlet_" + str(j), (0, 5.131, 1.211))
    with at((w * 0.5, -2.368, 0), (0, 0, P * 0.5)):
        box((0, -0.826, 0.423), (2.044, 1.476, 0.816), basalt, 0.031)
        box((0, -0.692, 1.51), (1.339, 0.773, 1.486), marina, 0.037)
        gauge((0, -1.083, 1.817), 0.294)
        for x in sides:
            tube(
                [
                    (0.433 * x, -1.026, 0.975),
                    (0.433 * x, -1.338, 0.975),
                    (0.733 * x, -1.341, 0.687),
                ],
                0.063,
                chrome,
                n=9,
            )
        with at((0, -1.495, 0.82)):
            garden_rail(1.981, c=signal)


def brine_pan(p, r, h, main=False):
    # Insulated open brine vats. Warm water, hollow lips and pipework distinguish
    # these from the sealed vertical fermenters upriver.
    with at(p):
        cyl((0, 0, 0.218), r + 0.168, 0.436, "898679", n=23)
        turned(
            O,
            [
                (r, 0.386),
                (r, h - 0.148),
                (r + 0.071, h - 0.117),
                (r + 0.071, h),
                (r - 0.166, h),
                (r - 0.178, h - 0.386),
            ],
            "d1ded1",
            24,
        )
        cyl((0, 0, h - 0.344), r - 0.166, 0.045, "J75bcaf", n=24)
        for v in (0.227, 0.71, 0.949):
            cyl((0, 0, h * v), r + 0.061, 0.157, marina, n=24, b=0.011)
        for x, y in circle(12):
            box(
                (x * (r + 0.01), y * (r + 0.01), h * 0.502),
                (0.041, 0.091, h * 0.779),
                quartz,
                0,
                (0, 0, atan2(y, x)),
            )
        with at((r + 0.194, 0, 0), rot=(0, 0, P * 0.5)):
            tube(
                [
                    (0, 0.404, 0.688),
                    (0, -0.466, 0.688),
                    (0, -0.612, 0.812),
                    (0, -0.612, h + 0.201),
                    (0, -0.349, h + 0.349),
                    (0, 0.511, h + 0.349),
                    (0, 0.764, h + 0.141),
                    (0, 0.764, h - 0.164),
                ],
                0.114,
                tin,
                n=9,
            )
            for a in (0.823, h - 0.326):
                box((0, -0.211, a), (0.104, 0.947, 0.152), marina, 0.008)
            if main:
                y = -0.906
                with part("Brine", (0, y, 1.38)):
                    handwheel((0, y, 1.38), 0.419, petrol, F, 6, True)
                oblique("Brine", Y)
                cyl((0, -0.631, 1.38), 0.12, 0.276, iron, Y, n=11)
                socket("Spill", (0, 0.779, h - 0.189))


def saltworks():
    edit(
        "Opened up three graduated salt pans and joined the brine return over their rims. Added a control wheel, salt heaps in timber cribs, inset louvers at both ends and a long glazed drying roof."
    )
    w, d, h, z = 9.312, 12.641, 5.161, 0.074
    sea = "3c9292"
    plinth(w, d, z)
    front = [
        swing_pair(-1.714, 4.296, 0, 3.971, sea, port="Entry", glass_band=True),
        entry(3.359, 1.393, c=marina, key="Staff", stepstone=False),
        hatch(1.452, 1.131, 1.084, 1.414, fg=marina),
    ]
    back = [*tall_lights([-2.038, 2.038], 3.391, 2.164, 1.935, sea, 4, 2)]
    near = tall_lights([-3.946, 0, 3.946], 3.306, 2.415, 1.814, marina, 4, 2)
    far = tall_lights(list(row(5, 2.413)), 1.864, 1.526, 2.317, marina, 3, 3)
    level(w, d, z, h, "e1d9bf", [front, near, back, far], marina, "999c8c")
    gable(
        w,
        d,
        h + z,
        2.397,
        "ddd4bc",
        sea,
        True,
        marina,
        "slats",
        over=0.269,
        profile="rooflight",
    )
    drive_specs("Entry", 6.01)
    with at((2.552, -d * 0.5, 0)):
        house_sign(
            3.218, marina, 3.773, "SALT", 0.849, creamery, tracking=2.562, length=2.917
        )
        for s in sides:
            beam(
                (s * 1.391, -0.054, 2.697),
                (s * 1.391, -0.803, 3.064),
                0.135,
                marina,
                0.006,
            )
        with at((0, 0.092, 3.213), (0.167, 0, 0), scale=(1, -1, 1)):
            roof_pane(3.649, 1.221, sea, "seam", marina)
    for j, y in enumerate([-3.921, 0, 3.921]):
        h0 = 3.419 + j * 0.772
        brine_pan((6.897, y, 0), 1.682, h0, j == 0)
        tube(
            [
                (6.411, y, h0 - 0.196),
                (6.411, y, h0 + 0.423),
                (6.187, y, h0 + 0.61),
                (4.861, y, h0 + 0.61),
                (4.476, y, h0 + 0.312),
            ],
            0.119,
            tin,
            n=10,
        )
    with at((0, d * 0.5, 0)):
        for j, x in enumerate([-2.188, 2.188]):
            with at((x, 1.551, 0)):
                for s in sides:
                    for k in range(4):
                        box(
                            (s * 1.957, 0, 0.15 + 0.292 * k),
                            (0.129, 3.103, 0.271),
                            stain(larch),
                            0.013,
                        )
                    for y in row(3, 1.409):
                        box(
                            (s * 2.036, y, 0.652),
                            (0.185, 0.174, 1.301),
                            pitchpine,
                            0.009,
                        )
                seed = 1.78 + 0.552 * j
                lathe(
                    O,
                    [
                        (1.672, 0.033),
                        (1.657, 0.561),
                        (1.281, seed * 0.587),
                        (0.308, seed),
                        (0.017, seed + 0.072),
                    ],
                    quartz,
                    10,
                    flat=True,
                )
                for k in range(33):
                    u = rng().random()
                    a = rng().random() * T
                    r = rng().uniform(0.184, 0.481)
                    ell(
                        (
                            1.49 * u * cos(a),
                            1.449 * u * sin(a),
                            max(0.306, seed * (1 - 0.894 * u) + 0.014),
                        ),
                        (r * 1.28, r, r * 0.764),
                        stain("f7eadb", 0.057),
                        rot=(a, k, 0.143),
                        q=0.611,
                        n=6,
                        m=4,
                    )


def crusher():
    edit(
        "Replaced the solid crusher house with a drive-under breaker frame. Geared two opposed drums behind front and rear flywheels. Added a guarded inlet, a screened discharge chute, and a windowed control booth with a separate staff door."
    )
    amber = "d58427"
    w = 7.66
    d = 6.22
    with at((0, 0, 0)):
        for j, l in four_sides(w, d):
            box((0, 0, 5.114), (l + 0.591, 0.387, 0.55), foundry_blue, 0.039)
            box((0, 0, 8.266), (l + 0.533, 0.461, 0.425), amber, 0.024)
            if j % 2:
                for s in sides:
                    beam(
                        (s * 2.995, 0, 1.489),
                        (-s * 2.995, 0, 4.881),
                        0.239,
                        foundry_blue,
                        0.022,
                    )
                for x in sides:
                    box(
                        (x * 2.106, 0, 6.728),
                        (0.266, 0.313, 3.117),
                        foundry_blue,
                        0.031,
                    )
                for z in row(8, 0.287):
                    box(
                        (0, 0, 6.719 + z),
                        (3.977, 0.217, 0.263),
                        steel,
                        0.014,
                        (0.361, 0, 0),
                    )
        for x in sides:
            for y in sides:
                a, b = x * w * 0.5, y * d * 0.5
                box((a, b, 0.566), (1.139, 1.131, 1.124), basalt, 0.067)
                box((a, b, 4.627), (0.457, 0.471, 7.423), amber, 0.028)
                box((a, b, 1.404), (0.543, 0.582, 0.557), coal, 0.029)
                box((a, b, 1.582), (0.558, 0.608, 0.19), quartz, 0.008)
                beam(
                    (a, b, 3.451), (a - 1.343 * x, b, 4.954), 0.296, foundry_blue, 0.017
                )
                box((a, b, 6.678), (0.318, 0.613, 2.566), iron, 0.021)
            box((x * 3.232, 0, 6.668), (0.913, 5.239, 2.476), "576b78", 0.083)
        # One crush roller behind each perforated wheel. Faces share Y-axis
        # bearings but spin in opposite directions, drawing the charge inward.
        for s in sides:
            key = "LeftRoll" if s == -1 else "RightRoll"
            with at((s * 1.382, 0, 6.742)):
                for b in sides:
                    with at((0, b * 2.418, 0), axes(Y)):
                        cutout(
                            [
                                (-0.536, -1.524),
                                (0.536, -1.524),
                                (0.536, 1.504),
                                (-0.536, 1.504),
                            ],
                            [oval(0, 0, 0.243, n=15)],
                            0.244,
                            gun,
                        )
                        cutout(
                            oval(0, 0, 0.417, n=13),
                            [oval(0, 0, 0.256, n=15)],
                            0.319,
                            steel,
                        )
                with part(key):
                    disk(O, 1.116, 4.493, iron, n=18)
                    for u, v in circle(12):
                        box(
                            (1.147 * u, 0, 1.147 * v),
                            (0.263, 4.391, 0.208),
                            steel,
                            0.019,
                            (0, -atan2(v, u), 0),
                        )
                    disk(O, 0.193, 5.687, tin, n=12)
                    for b in sides:
                        with at((0, b * 2.871, 0), axes(Y)):
                            cutout(
                                oval(0, 0, 1.237, n=24),
                                [
                                    oval(0.707 * u, 0.707 * v, 0.282, n=11)
                                    for u, v in circle(6)
                                ],
                                0.304,
                                amber,
                            )
                            ring((0, 0, b * 0.127), 1.195, 0.104, iron, n=24, k=7)
                            cyl(O, 0.347, 0.483, gun, n=13, b=0.032)
                            cyl((0, 0, b * 0.232), 0.176, 0.196, steel, n=6, b=0.016)
                oblique(key, Y)
        note(drive_ratios={"LeftRoll": {"RightRoll": -1}})
        for s in sides:
            box((0, 2.773 * s, 5.221), (6.927, 0.41, 0.289), iron, 0.012)
        aggregate_hopper((0, 0, 8.173), 8.521, 6.868, 3.262, amber, "786958")
        ell((0, 0, 11.014), (3.904, 3.107, 0.648), "766659", n=11, m=6, q=0.799)
        for t in range(18):
            u, v = rng().uniform(-0.84, 0.84), rng().uniform(-0.849, 0.849)
            r = rng().uniform(0.359, 0.733)
            ell(
                (3.794 * u, 2.938 * v, max(11.149, 11.562 - 0.492 * hypot(u, v))),
                (r, r * 0.677, r * 0.803),
                stain("736963", 0.228),
                rot=(v, t, u),
                n=6,
                m=4,
                q=0.702,
            )
        for s in sides:
            box((s * 1.141, 0, 8.598), (0.48, 4.81, 1.081), iron, 0.027)
        turned(
            (0, 0, 4.034),
            [
                (0.736, 0),
                (0.763, 0.184),
                (2.116, 0.894),
                (2.527, 1.291),
                (2.527, 1.347),
                (2.399, 1.347),
                (2.018, 0.926),
                (0.662, 0.178),
                (0.641, 0),
            ],
            tin,
            12,
            closed=True,
            cap=False,
        )
        for x in sides:
            for y in sides:
                beam(
                    (3.824 * x, 3.103 * y, 8.279),
                    (3.91 * x, 3.138 * y, 10.91),
                    0.212,
                    foundry_blue,
                    0.011,
                )
                beam(
                    (3.821 * x, 3.095 * y, 8.377),
                    (2.51 * x, 2.996 * y, 10.566),
                    0.163,
                    amber,
                    0.007,
                )
        socket("Outfeed", (0, 0, 4.034))
        for s in sides:
            box((0, s * 2.731, 5.182), (6.787, 0.973, 0.143), amber, 0.015)
        through_lane("Entry", (0, -3.119, 0), 4.803, 3.761, 2.773, F, 7.179)
        through_lane("Exit", (0, 3.119, 0), 4.803, 3.761, 2.773, Y, 7.179)
    with at((-6.851, -0.894, 0)):
        u, v, t = 3.967, 4.707, 4.241
        plinth(u, v, 0.166)
        side = tall_lights([0], 3.468, 1.327, 1.977, marina, 4, 2)
        level(
            u,
            v,
            0.166,
            t,
            quartz,
            [
                [
                    entry(0.836, 1.288, c=amber, key="Office"),
                    hatch(-0.921, 1.263, 1.167, 1.953, fg=marina),
                ],
                side,
                tall_lights([0], 2.756, 1.484, 1.799, marina, 3, 2),
                side,
            ],
            tin,
            "778077",
        )
        flat_coping(u, v, 4.407, marina, 0.229)
        roof_radio((-0.812, 1.19, 4.561), 2.457)
        roof_air((0.43, -0.64, 4.562), 0.891)
        tube(
            [
                (1.937, 0.814, 3.733),
                (2.974, 0.814, 3.733),
                (3.253, 0.814, 3.982),
                (3.253, 0.814, 5.034),
            ],
            0.084,
            gun,
            n=8,
        )


def ear_of_wheat(p, s=0.619, rot=0, c="e9ab3c"):
    with at(p, rot=(0, rot, 0), scale=s):
        stick((0, 0, -0.978), (0, 0, 0.794), 0.038, c, n=7)
        for t in sides:
            for j in range(4):
                ell(
                    (t * 0.18, 0, j * 0.243 - 0.379),
                    (0.106, 0.083, 0.248),
                    c,
                    (0, 0.701 * t, 0),
                    n=9,
                    m=6,
                )
        ell((0, 0, 0.781), (0.121, 0.091, 0.291), c, n=9, m=6)


def feedmill():
    edit(
        "Added a tall board-sided elevator with twin augers to separate ribbed grain bins. Set a gilded ear of wheat over a glass loading shed, a stack of stitched sacks by the office, and a caged ladder at the back."
    )
    w, d, z, h = 8.591, 9.733, 0.087, 5.292
    siding = board("b1392a")
    plinth(w, d, z)
    front = [
        swing_pair(
            -1.317, 4.088, 0, 4.177, siding, creamery, port="Entry", glass_band=True
        ),
        entry(2.764, 1.287, c=juniper, key="Office", stepstone=False),
    ]
    side = tall_lights([-3.063, 0, 3.063], 1.911, 2.243, 1.878, creamery, 3, 3)
    back = tall_lights([-2.77, 0, 2.77], 1.777, 1.742, 2.666, creamery, 2, 4)
    level(w, d, z, h, board("d6ab65"), [front, side, back, side], creamery, "736254")
    drive_specs("Entry", 5.277)
    gable(
        w,
        d,
        z + h,
        1.898,
        board("d6ab65"),
        siding,
        False,
        creamery,
        "struts",
        0.284,
        "seam",
    )
    with at((2.491, -d * 0.5, 3.884)):
        disk(O, 1.045, 0.269, juniper, n=22)
        ring((0, -0.157, 0), 0.971, 0.064, cream, Y, n=23, k=7)
        for t in (-1, 0, 1):
            ear_of_wheat(
                (t * 0.43, -0.154, -0.083 if t else 0.098),
                0.522 if t else 0.702,
                t * 0.498,
            )
    with at((-1.318, -d * 0.5, 4.749), (0.172, 0, 0), scale=(1, -1, 1)):
        roof_pane(5.727, 1.912, "357d73", "seam", creamery)
    with at((0.546, 0.692, 5.851)):
        u, v, h0 = 4.871, 4.132, 6.96
        for j, l in four_sides(u, v):
            bond(
                l,
                h0,
                tall_lights(
                    [0], l - 0.944, 4.628, 1.683, oldwhite, 5 if j % 2 == 0 else 4, 2
                ),
                siding,
            )
            for x in row(13, l / 13):
                box((x, -0.082, 2.123), (0.063, 0.07, 4.379), stain("922b21"), 0.006)
            for s in sides:
                box(
                    (s * (l * 0.5 - 0.047), -0.057, h0 * 0.5),
                    (0.237, 0.212, h0),
                    creamery,
                    0.017,
                )
            for z1 in (4.348, 6.733):
                box((0, -0.094, z1), (l + 0.267, 0.241, 0.159), creamery, 0.016)
            if j in (0, 2):
                with at((0, -0.067, 0)):
                    house_sign(
                        4.194,
                        creamery,
                        2.898,
                        "FEED",
                        1.066,
                        marina,
                        length=3.477,
                        name="Lettering" if j == 0 else "RearSign",
                    )
        gable(
            u,
            v,
            h0,
            1.313,
            siding,
            "a43926",
            True,
            creamery,
            "slats",
            0.338,
            "seam",
            "HoistRoof",
        )
        with at((0, v * 0.5 + 0.294, 0.652), rot=(0, 0, P)):
            climbing_ladder(O, 6.009)
    for j, y in enumerate([-2.247, 2.061]):
        x = 6.793
        h0 = 7.796 - 0.759 * j
        grain_bin((x, y, 0), 1.912, h0, stain("dad4bf"), tin, not j)
        y0 = 0.05 + j * 1.207
        box((3.086, y0, 9.674), (0.294, 0.903, 0.917), foundry_blue, 0.041)
        flange_pipe(
            [
                (3.144, y0, 9.671),
                (3.772, y0, 10.398),
                (x, y, h0 + 2.296),
                (x, y, h0 + 1.648),
            ],
            0.209,
            tin,
        )
        socket("Grain_" + str(j), (x, y, h0 + 1.813))
    with at((-w * 0.5, -1.171, 0), rot=(0, 0, -P * 0.5)):
        for x in sides:
            box((0.919 * x, -0.839, 0.084), (0.212, 1.227, 0.168), pitchpine, 0.013)
        box((0, -0.838, 0.172), (2.965, 1.462, 0.106), larch, 0.009)
        for j in range(4):
            for x in row(3 if j < 3 else 2, 0.962):
                with at(
                    (x, -0.836, 0.397 + 0.326 * j),
                    rot=(0, 0, rng().uniform(-0.128, 0.128)),
                ):
                    ell(O, (0.489, 0.693, 0.198), stain("Fcfa16d"), n=12, m=7, q=0.641)
                    ell((0, 0, 0), (0.154, 0.713, 0.199), juniper, n=12, m=6, q=0.681)


def bottle_kiln(p, r, h, n):
    with at(p):
        # Two broad courses give way to stepped, progressively narrower shoulders.
        shoulder = 4.742
        turned(
            O,
            [
                (r + 0.112, 0),
                (r + 0.112, 0.382),
                (r, 0.429),
                (r, 3.388),
                (0.967 * r, 4.148),
                (0.858 * r, 4.745),
                (0.649 * r, 5.468),
                (0.495 * r, 5.907),
                (0.361 * r, 6.565),
                (0.293 * r, h - 0.276),
                (0.336 * r, h - 0.223),
                (0.336 * r, h),
                (0.216 * r, h),
                (0.232 * r, h - 0.593),
            ],
            forge,
            22,
        )
        cyl((0, 0, h - 0.56), 0.249 * r, 0.077, coal, n=21)
        for z, a in (
            (0.569, r),
            (2.793, r),
            (3.482, r),
            (4.411, r * 0.936),
            (5.334, r * 0.689),
            (6.381, r * 0.401),
            (h - 0.331, r * 0.297),
        ):
            cyl((0, 0, z), a + 0.066, 0.164, iron, n=21, b=0.015)
            for s in sides:
                box((s * 0.266, -a - 0.014, z), (0.104, 0.165, 0.216), tin, 0.018)
        with at((0, -r, 1.571)):
            disk((0, 0.034, 0), 0.866, 0.501, gun, n=21)
            disk((0, -0.219, 0), 0.679, 0.044, "Eee5523", n=22)
            disk((0, -0.242, -0.097), 0.513, 0.065, "Effae39", n=19)
            ring((0, -0.203, 0), 0.74, 0.087, tin, Y, n=20, k=7)
            for x, y in circle(11):
                bolt((0.953 * x, -0.088, 0.953 * y), 0.036, F, iron)
            with at((0, -0.12, 0), axes(F)):
                cutout(
                    oval(0, 0, 1.172, n=22), [oval(0, 0, 0.847, n=22)], 0.221, "c9895c"
                )
                for j in range(13):
                    with at(rot=(0, 0, T * j / 13)):
                        box((0, 1.02, 0.107), (0.023, 0.308, 0.022), clinker, 0)
            k = "Firebox_" + str(n)
            socket(k + "_Heat", (0, -0.359, 0))
            for t in sides:
                box((t * 0.865, -0.312, 0.897), (0.13, 0.173, 2.839), iron, 0.015)
                box((t * 0.866, -0.589, 0.923), (0.076, 0.087, 2.878), gun, 0.012)
                box((t * 0.866, -0.428, 2.351), (0.133, 0.552, 0.16), tin, 0.019)
            with part(k, (0, -0.436, 0)):
                box((0, -0.433, 0), (1.577, 0.164, 1.643), gun, 0.084)
                for z in row(5, 0.319):
                    box((0, -0.523, z), (1.553, 0.061, 0.088), tin, 0.013)
                tube(
                    [
                        (-0.339, -0.518, -0.141),
                        (-0.339, -0.772, -0.141),
                        (0.339, -0.772, -0.141),
                        (0.339, -0.518, -0.141),
                    ],
                    0.057,
                    brass,
                )
            motion(k, "y", [0, 1.687], "slide")
        socket("Stack_" + str(n), (0, 0, h + 0.092))


def glassworks():
    edit(
        "Built two hollow bottle kilns with sliding fire doors, glowing furnace mouths and iron bands. Lit the hearths, set jewel-coloured vessels along the workshop windows and stretched a long monitor roof over the annealing room."
    )
    w, d, h, z = 10.88, 9.707, 5.598, 0.089
    lavender = "4c6075"
    plinth(w, d, z)

    def stock(width):
        for i, x in enumerate(row(5, width / 5)):
            with at((x, 0, 0), scale=(0.224, 0.224, 0.308 + 0.061 * (i % 3))):
                c = ["C309883", "T4da4c7", "Rbd6046", "Mcb9966", "C247b77"][i]
                turned(
                    O,
                    [
                        (0.636, 0),
                        (0.721, 0.094),
                        (0.726, 0.382),
                        (0.941, 1.28),
                        (0.892, 1.983),
                        (0.58, 2.549),
                        (0.303, 2.79),
                        (0.307, 3.516),
                        (0.414, 3.53),
                        (0.414, 3.695),
                        (0.193, 3.695),
                        (0.202, 2.928),
                    ],
                    c,
                    17,
                )

    face = [
        sectional(-2.339, 4.893, 4.086, marina, port="Entry", depth=4.86),
        entry(4.286, 1.302, c=jade, key="Shop", stepstone=False),
        show_window(1.863, 2.627, marina, 0.81, 2.321, 2, stock),
    ]
    side = tall_lights(list(row(4, 2.266)), 1.577, 1.107, 3.557, marina, 2, 4)
    level(
        w,
        d,
        z,
        h,
        "d8a568",
        [
            face,
            side,
            tall_lights([-3.307, 0, 3.307], 2.379, 1.867, 2.641, marina),
            side,
        ],
        clinker,
        "8c6b58",
    )
    mill_lights(w, d, z + h, 1.59, "bc653d", 3, "G86b8ab", lavender)
    with at((2.678, -d * 0.5 - 0.034, 0)):
        house_sign(4.526, marina, 4.326, "GLASS", 0.822, creamery, length=3.947)
    for j, y in enumerate([-2.644, 2.009]):
        with at((w * 0.5 + 2.041, y, 0), rot=(0, 0, 0.577 + j * 0.641)):
            bottle_kiln(O, 1.942 - 0.133 * j, 10.681 - 1.189 * j, j)
    for y in (-2.446, 2.719):
        tube(
            [
                (w * 0.5 - 0.164, y, 4.44),
                (w * 0.5 + 0.748, y, 4.44),
                (w * 0.5 + 1.491, y, 2.988),
            ],
            0.592,
            tin,
            n=14,
        )


def canopy_light(p, cable=1.553, power=3.6, w=2.132, reach=5.9, color="ffcc8a"):
    from luminaires import light_point

    with at(p):
        for s in sides:
            cyl((s * 0.381 * w, 0, cable * 0.5), 0.036, cable, tin, n=7, b=0)
        box((0, 0, 0.063), (w + 0.148, 0.638, 0.126), gun, 0.037)
        for s in sides:
            box(
                (0, s * 0.303, -0.024),
                (w + 0.152, 0.099, 0.191),
                cinder,
                0.012,
                (-s * 0.275, 0, 0),
            )
        with part("Bulb", (0, 0, -0.067)):
            for s in sides:
                cyl((0, s * 0.127, -0.064), 0.059, w, "L" + color, X, b=0.013, n=9)
            light_point((0, 0, -0.182), reach, power, 73, color)


def brick_pallet(p, rows, c=forge):
    with at(p):
        for x in row(3, 0.617):
            box((x, 0, 0.086), (0.148, 1.143, 0.172), pitchpine, 0.013)
        box((0, 0, 0.192), (1.543, 1.203, 0.078), larch, 0.009)
        for j in range(rows):
            a, b = (3, 4) if not j % 2 else (6, 2)
            height = 0.342 + 0.223 * j
            for x in row(a, 1.436 / a):
                for y in row(b, 0.958 / b):
                    box(
                        (x, y, height),
                        (1.436 / a - 0.009, 0.958 / b - 0.006, 0.222),
                        stain(c, 0.142),
                        0.009,
                    )
        for t in sides:
            with at((0.426 * t, 0, 0.233 + rows * 0.112), rot=SIDE):
                gasket(O, 0.963, rows * 0.223, 0.027, 0.021, iron, Z, n=2, k=4)


def brickworks():
    edit(
        "Made an arched truck passage through the works. The brick kiln has four air controls, refractory courses on the arch and a stepped chimney group. Pallets outside show the alternating brick bond."
    )
    w, d, z, h = 14.81, 10.617, 0.081, 5.477
    plinth(w, d, z)

    def tunnel():
        stone_arch(4.714, 3.545, 1.052, "dc8951")

    front = [
        opening(0, 4.714, 0, 4.924, tunnel),
        entry(-4.862, 1.477, c=marina, key="Office", stepstone=False),
        hatch(-4.867, 2.879, 3.031, 1.215, fg=creamery, cols=4),
        hatch(4.884, 3.164, 2.463, 1.946, fg=creamery, cols=3, rows=3),
    ]
    rear = [opening(0, 4.714, 0, 4.924, tunnel)] + tall_lights(
        [-4.849, 4.849], 2.791, 1.647, 2.825, creamery, 3, 4
    )
    side = tall_lights(list(row(4, 2.509)), 1.716, 1.643, 2.746, creamery, 2, 3)
    level(w, d, z, h, "a54331", [front, [], rear, side], clinker, "905237")
    for s in sides:
        through_lane(
            "Entry" if s < 0 else "Exit",
            (0, s * d * 0.5, z),
            4.106,
            3.443,
            2.81,
            (0, s, 0),
            d + 1.031,
        )
    for j, l in four_sides(w, d):
        with at((0, -0.073, h - 0.436)):
            brickwork(l, 0.427, "de8252", 2, 0.174, 0.562, 0.004)
        n = 4 if j % 2 else 3
        for x in row(n + 1, (l - 0.105) / n):
            box((x, -0.103, h * 0.438), (0.387, 0.227, h * 0.879), clinker, 0.013)
            for a in (0.773, 4.609):
                box((x, -0.188, a), (0.529, 0.273, 0.202), "db8051", 0.014)
        if j == 1:
            for i, x in enumerate(row(4, (l - 0.105) / 4)):
                with at((x, -0.254, z)):
                    stone_arch(1.607, 1.836, 0.776, "dc8754")
                    box((0, 0.063, 0.905), (1.623, 0.204, 1.81), coal, 0.017)
                    disk((0, 0.071, 1.796), 0.798, 0.206, coal, n=20)
                    disk((0, -0.025, 1.793), 0.582, 0.08, "Eeb5924", n=19)
                    for y in row(6, 0.18):
                        box((y, -0.088, 1.788), (0.049, 0.054, 1.223), iron, 0.006)
                    box((0, -0.112, 0.786), (1.398, 0.188, 1.124), gun, 0.027)
                    for s in sides:
                        box(
                            (0, -0.217, 0.785 + 0.373 * s),
                            (1.512, 0.068, 0.103),
                            tin,
                            0.011,
                        )
                    tube(
                        [
                            (-0.235, -0.163, 0.802),
                            (-0.235, -0.363, 0.802),
                            (0.235, -0.363, 0.802),
                            (0.235, -0.163, 0.802),
                        ],
                        0.046,
                        steel,
                        n=8,
                    )
                    key = "Air_" + str(i)
                    with part(key, (0, -0.251, 3.747)):
                        handwheel((0, -0.251, 3.747), 0.354, gun, F, 4, True)
                    oblique(key, F)
                    disk((0, 0.014, 3.747), 0.091, 0.302, tin, b=0.011, n=9)
    box((0, 0, h - 0.142), (w, 0.317, 0.351), gun, 0.017)
    canopy_light((0, 0, h - 0.878), 0.749, 6.01, 2.102, 7.878)
    hip_roof(w, d, h + z, 2.398, "8d4937", 0.293, 0.393, clinker)
    for j, y in enumerate([-2.871, 0, 2.871]):
        flue_stack(
            (5.217, y, 0),
            11.944 + (1 - j % 2) * 1.108,
            0.989,
            "a2442f",
            "d47645",
            puff="Flue_" + str(j),
        )
    for i, x in enumerate([3.665, 5.238]):
        brick_pallet((x, -d * 0.5 - 0.842, 0), 5 + i * 2)
        brick_pallet((x, -d * 0.5 - 2.147, 0), 4 - i * 2, "d97c49")
    for s in sides:
        with at((s * 4.899, -d * 0.5 - 0.112, 4.593), (0.177, 0, 0), scale=(1, -1, 1)):
            roof_pane(4.371, 1.329, "426b68", "seam", marina)


def milk_bottle(p, h=3):
    with at(p, scale=h / 3):
        lathe(
            O,
            [
                (0.633, 0),
                (0.729, 0.067),
                (0.767, 0.212),
                (0.767, 1.754),
                (0.744, 1.904),
                (0.669, 2.074),
                (0.535, 2.243),
                (0.391, 2.466),
                (0.363, 2.588),
                (0.363, 2.834),
                (0.421, 2.862),
                (0.401, 2.933),
            ],
            gloss("fff9db"),
            25,
        )
        cyl((0, 0, 2.944), 0.427, 0.118, petrol, n=24, b=0.031)
        for x, y in circle(24):
            cyl((0.422 * x, 0.422 * y, 2.943), 0.018, 0.096, petrol, n=5, b=0)
        disk((0, -0.737, 1.208), 0.519, 0.199, marina, b=0.029, n=21)
        ring((0, -0.838, 1.208), 0.452, 0.025, cream, F, n=21, k=5)
        with at((0, -0.851, 1.191)):
            poly(
                [
                    (-0.225, -0.121),
                    (-0.178, -0.228),
                    (0, -0.296),
                    (0.157, -0.244),
                    (0.245, -0.112),
                    (0.217, 0.04),
                    (0.006, 0.36),
                    (-0.184, 0.094),
                ],
                0,
                0.044,
                ivory,
                F,
            )


def low_dock(p, w, d, z=0.863, face=marina):
    with at(p):
        box((0, -d * 0.5, z * 0.435), (w - 0.164, d - 0.068, z * 0.87), "a7a496", 0.041)
        box((0, -d * 0.5, z - 0.109), (w, d, 0.218), tin, 0.017)
        box((0, -d + 0.011, z - 0.132), (w - 0.032, 0.133, 0.128), face, 0.006)
        for s in sides:
            x = (w * 0.5 - 0.297) * s
            box((x, -d + 0.061, z - 0.297), (0.283, 0.39, 0.576), rubber, 0.046)
            for t in sides:
                bolt((x, -d - 0.137, z - 0.304 + t * 0.177), 0.037, F, tin)


def creamery_works():
    edit(
        "Gave the creamery a streamlined milk bar frontage with a return-can ledge exactly at pickup height, blue glazed tile courses, a covered receiving hatch, a raised bottle and two jacketed cooling vats."
    )
    w, d, z, h = 12.081, 9.276, 0.073, 5.537
    c = gloss("30799d")
    plinth(w, d, z)

    def receiver():
        a = 3.711
        b = 2.059
        with at((0, -0.043, 0)):
            box((0, -0.041, b + 0.075), (a + 0.268, 0.313, 0.178), c, 0.013)
            for s in sides:
                box(
                    (s * (a * 0.5 + 0.076), -0.019, b * 0.5),
                    (0.181, 0.352, b),
                    c,
                    0.009,
                )
                box(
                    (s * (a * 0.5 + 0.062), 0.309, b * 0.5 + 0.831),
                    (0.152, 0.601, b + 1.739),
                    tin,
                    0.012,
                )
            with at((0, 0.339, 0)), part("Counter", (0, 0.104, b * 0.5)):
                box((0, 0.113, b * 0.5), (a - 0.143, 0.105, b - 0.068), c, 0.026)
                for u in row(7, 0.254):
                    box(
                        (0, 0.035, b * 0.5 + u),
                        (a - 0.204, 0.065, 0.076),
                        enamel_white if u < -0.592 else gloss("438db1"),
                        0.008,
                    )
                tube(
                    [
                        (-0.223, 0.027, 0.26),
                        (-0.223, -0.068, 0.26),
                        (0.223, -0.068, 0.26),
                        (0.223, 0.027, 0.26),
                    ],
                    0.034,
                    tin,
                    n=8,
                )
            motion("Counter", "y", [0, 1.753], "slide")
            socket("Receiving", (0, -0.249, 0))
            route_mark(
                "Receiving",
                3.214,
                1.619,
                "freight",
                (0, 0, 0.034),
                "Counter",
                1.753,
                length=2.391,
            )

    x = 1.826
    face = [
        sectional(-3.436, 3.856, 4.151, c, port="Entry", depth=4.579),
        opening(x, 3.711, 0.863 - z, 2.059, receiver),
        entry(4.881, 1.248, c=c, key="Office", stepstone=False),
    ]
    side = tall_lights([-3.283, -1.147, 1.147, 3.283], 1.412, 1.487, 2.519, c, 2, 3)
    back = tall_lights(list(row(4, 2.873)), 2.194, 1.894, 2.275, c, 3, 2)
    level(w, d, z, h, "f3edd6", [face, side, back, side], creamery)
    flat_coping(w, d, z + h, c, 0.243)
    for j, l in four_sides(w, d):
        for z0 in [5.109, 5.297, 5.485]:
            box((0, -0.114, z0), (l + 0.426, 0.249, 0.107), c, 0.009)
        if j:
            for u in [0, 1, 2]:
                box(
                    (0, -0.128, 0.263 + 0.227 * u),
                    (l + 0.414, 0.181, 0.217),
                    c if u != 1 else enamel_white,
                    0.009,
                )
    with at((x, -d * 0.5, 0)):
        low_dock((0, -0.032, 0), 4.199, 1.553, face=c)
        # Continuous receiving table behind the aperture, including a lip
        # at the sill so the pallet has support on both sides of the wall.
        box((0, 1.762, 0.795), (3.561, 3.607, 0.136), steel, 0.013)
        for u in sides:
            for y0 in [0.647, 3.282]:
                box((u * 1.488, y0, 0.401), (0.107, 0.109, 0.661), c, 0.009)
            box((u * 1.488, 1.964, 0.277), (0.079, 2.721, 0.092), tin, 0.008)
        canopy_light((0, 1.612, 2.913), 2.689, 3.211, 2.602, 4.962, "ffe7b5")
        for u in sides:
            for j in range(3):
                with at((u * 1.391, 1.546 + j * 0.799, 0.863)):
                    turned(
                        O,
                        [
                            (0.216, 0),
                            (0.242, 0.039),
                            (0.242, 0.416),
                            (0.157, 0.56),
                            (0.157, 0.697),
                            (0.212, 0.718),
                            (0.212, 0.743),
                        ],
                        steel,
                        15,
                    )
                    cyl((0, 0, 0.728), 0.231, 0.067, c, n=14, b=0.019)
                    ring((0, 0, 0.102), 0.236, 0.018, iron, n=14, k=5)
        socket("Cans", (0, -0.831, 0.863))
        socket("Park", (0, -4.034, 0))
        note(
            berths={
                "Receiving": dict(
                    carrier=1, cargo=263, truck="Park", stage="Cans", travel=3.31
                )
            }
        )
        with at((0, -0.992, 3.313)):
            with at(rot=axes(Z)):
                cutout(list(rim(4.923, 2.237, 0.572, 5)), [], 0.236, c)
            gasket((0, 0, 0.003), 4.931, 2.241, 0.572, 0.037, chrome, Z, n=5)
        for t in sides:
            beam(
                (t * 2.018, -0.109, 2.44), (t * 2.018, -1.579, 3.263), 0.116, tin, 0.011
            )
        with at((0, -0.021, 0)):
            house_sign(5.119, c, 4.375, "DAIRY", 0.853, creamery, length=4.432)
    with at((-w * 0.5 + 0.931, -d * 0.5 + 1.101, 5.729)):
        cyl(O, 1.367, 0.414, c, n=24, b=0.032)
        milk_bottle((0, 0, 0.177), 3.751)
    for j, y in enumerate([-1.932, 1.846]):
        tall_tank(
            (w * 0.5 + 2.121, y, 0),
            1.434,
            6.623,
            quartz,
            None,
            gloss("88b8cf"),
            False,
            j == 0,
        )
        tube(
            [
                (w * 0.5 - 0.193, y, 4.751),
                (w * 0.5 + 0.833, y, 4.751),
                (w * 0.5 + 1.379, y, 5.326),
            ],
            0.136,
            steel,
        )
    roof_air((3.757, 2.728, 5.784), 1.371)
    roof_air((0.823, 2.728, 5.784), 1.371)
