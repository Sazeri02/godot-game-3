"""Riverton postal service and kerbside collection. All large doors and
hatches open away from the customer or hinge into the forecourt."""

from townscape import *
from waymarks import peg

carmine = "Mba342e"
postal = "M206287"


def envelope(a, x, y, w, h, paper=bone, edge=asphalt):
    a.rect(paper, x, y, w, h, min(w, h) * 0.096)
    a.line(
        edge,
        w * 0.049,
        (x - 0.422 * w, y + 0.36 * h),
        (x, y - 0.13 * h),
        (x + 0.422 * w, y + 0.36 * h),
    )


def rural_box():
    edit(
        "Formed a hollow rolled letterbox on a braced cedar post. The arched door folds down below the floor. The red collection flag rotates on a separate side boss. Added the rural route number and a marker inside for a letter."
    )
    a = Print(postal, 256, 128)
    a.text(bone, "24", 73, 51, 37, 56, 1.93)
    envelope(a, 26, 50, 36, 44)
    peg(1.078, True, "a6633b")
    beam((0, 0.051, 0.729), (0, 0.363, 1.068), 0.094, caramel, 0.01)
    box((0, 0.076, 1.113), (0.506, 0.933, 0.119), board("d99250"), 0.018)
    blocker((0, 0.076, 1.117), (0.49, 0.921, 0.12))

    def arch(r, base):
        return [(-r, base), (r, base)] + [
            (r * cos(P * i / 18), 1.47 + r * sin(P * i / 18)) for i in range(19)
        ]

    with at((0, 0.002, 0), axes(F)):
        cutout(arch(0.238, 1.168), [arch(0.214, 1.196)], 0.827, postal)
    poly(arch(0.232, 1.174), -0.405, 0.045, postal, F)
    for y in [-0.379, 0.351]:
        with at((0, y, 0), axes(F)):
            cutout(arch(0.247, 1.162), [arch(0.223, 1.186)], 0.034, "M57a1b0")
    socket("Mail", (0, -0.087, 1.196))
    for s in sides:
        blocker((s * 0.225, 0, 1.38), (0.033, 0.833, 0.399))
        plate(
            (s * 0.237, 0.088, 1.372),
            0.37,
            0.143,
            0.023,
            0.024,
            postal,
            rot=mat((P / 2, 0, s * P / 2)),
        )
        cyl((s * 0.193, -0.461, 1.132), 0.031, 0.071, gun, X, n=10)
        box((s * 0.193, -0.411, 1.12), (0.054, 0.099, 0.051), gun, 0.005)
    blocker((0, 0, 1.623), (0.394, 0.861, 0.144))
    blocker((0, 0.397, 1.421), (0.39, 0.04, 0.442))
    with part("Flap", (0, -0.461, 1.132)):
        poly(arch(0.234, 1.166), 0.461, 0.047, "M428aaf", F)
        cyl((0, -0.461, 1.132), 0.026, 0.309, brass, X, n=12)
        box((0, -0.46, 1.164), (0.227, 0.034, 0.066), postal, 0.005)
        plate(
            (0, -0.486, 1.409),
            0.227,
            0.13,
            0.02,
            0.011,
            postal,
            region=(0.4, 1, 49.6, 98),
        )
        tube(
            [
                (-0.094, -0.469, 1.592),
                (-0.092, -0.53, 1.592),
                (0.091, -0.53, 1.592),
                (0.094, -0.469, 1.592),
            ],
            0.018,
            iron,
            n=8,
        )
        blocker((0, -0.45, 1.421), (0.438, 0.048, 0.469))
        socket("Handle", (0, -0.529, 1.592))
    motion("Flap", "x", [0, 96])
    cyl((0.25, -0.205, 1.437), 0.056, 0.052, gun, X, n=14)
    with part("Flag", (0.298, -0.205, 1.437)):
        cyl((0.298, -0.205, 1.437), 0.064, 0.043, carmine, X, n=12)
        cyl((0.329, -0.205, 1.437), 0.03, 0.023, brass, X, n=8)
        box((0.295, -0.205, 1.687), (0.032, 0.049, 0.507), carmine, 0.009)
        flat_panel((0.295, -0.121, 1.864), 0.151, 0.219, 0.039, 0.017, carmine, X)
    motion("Flag", "x", [-90, 0])
    note(
        display_pose={"Flap": 94, "Flag": -90},
        clearance=["Flap", "Flag"],
        mail_size=[0.382, 0.252, 0.698],
    )


def pillar():
    edit(
        "Cut a recessed posting slot into the curved cast body, lined it with a drip hood and set a gilded lip under the crown. Printed a local collection timetable above the brass lock."
    )
    a = Print(bone, 256, 384)
    a.rect(carmine, 50, 83, 100, 34)
    a.text(bone, "POST", 50, 84, 82, 17, 2.11)
    a.text(asphalt, "PICKUP", 50, 58.1, 77, 9.63, 2.22)
    a.text(asphalt, "MON - FRI", 50, 44, 82, 7.65)
    a.text(carmine, "9 AM", 50, 30.8, 59, 10.44)
    a.text(carmine, "4 PM", 50, 15.1, 57, 10.44)
    a.rect(asphalt, 50, 5, 87, 1.58)
    turned(
        O,
        [
            (0.408, 0),
            (0.433, 0.034),
            (0.432, 0.137),
            (0.411, 0.161),
            (0.411, 0.278),
            (0.368, 0.318),
        ],
        gun,
        n=28,
    )
    turned(
        O,
        [(0.366, 0.261), (0.381, 0.323), (0.368, 0.993), (0.36, 1.039), (0.332, 1.055)],
        carmine,
        n=32,
    )
    turned(
        O,
        [
            (0.354, 1.178),
            (0.378, 1.209),
            (0.381, 1.343),
            (0.418, 1.381),
            (0.461, 1.393),
            (0.46, 1.44),
            (0.406, 1.478),
            (0.358, 1.573),
            (0.176, 1.629),
            (0.079, 1.639),
        ],
        carmine,
        n=32,
    )
    arcpts = lambda r: [
        (r * sin(a), -r * cos(a))
        for a in [0.69 + (T - 1.38) * j / 29 for j in range(30)]
    ]
    poly(arcpts(0.367) + arcpts(0.329)[::-1], 1.102, 0.182, carmine)
    cyl((0, 0, 1.115), 0.276, 0.149, "281c1e", n=28)
    ring((0, 0, 1.363), 0.403, 0.015, brass, n=32)
    ring((0, 0, 0.326), 0.378, 0.012, brass, n=32, k=6)
    turned(
        (0, 0, 1.625),
        [(0.077, 0), (0.083, 0.029), (0.056, 0.038), (0.057, 0.074), (0.037, 0.1)],
        brass,
        n=16,
    )
    plate((0, -0.375, 0.755), 0.321, 0.448, 0.078, 0.018, brass)
    for s in sides:
        box((s * 0.248, -0.317, 1.121), (0.046, 0.241, 0.192), carmine, 0.014)
        for t in sides:
            box(
                (s * 0.249, -0.284, 0.691 + 0.237 * t),
                (0.039, 0.05, 0.112),
                brass,
                0.009,
            )
    box((0, -0.365, 1.227), (0.573, 0.247, 0.064), carmine, 0.023, rot=(0.189, 0, 0))
    box((0, -0.349, 1.045), (0.531, 0.184, 0.041), gun, 0.012)
    disk((0, -0.374, 0.432), 0.06, 0.045, brass, n=14)
    flat_panel((0, -0.399, 0.433), 0.019, 0.052, 0.009, 0.009, asphalt)
    socket("Slot", (0, -0.448, 1.12))
    round_post((0, 0, 0.782), 0.394, 1.564)


def lockers():
    edit(
        "Built sixteen labelled compartments around the scan terminal. Housings, floor markers, face latches and pivots are independent. Differing shelf pitches fit cartons from envelopes to tall parcels. Every locker has a real cavity."
    )
    a = Print(bone, 512, 512)
    a.rect(postal, 50, 92, 100, 16)
    a.text(bone, "RIVERTON PARCELS", 50, 92, 95, 9.83, 2.1)
    for j in range(16):
        x, y = 12.5 + (j % 4) * 25, 73.5 - (j // 4) * 21
        a.rect(postal, x, y, 24.1, 20.34, 2.1)
        a.text(bone, "%02d" % (j + 1), x, y, 17, 11.66, 1.92)
    c = "M163d55"
    w = 0.668
    box((0, 0.391, 1.186), (3.411, 0.077, 2.091), c, 0.018)
    box((0, 0, 0.087), (3.322, 0.769, 0.174), gun, 0.023)
    box((0, -0.018, 2.176), (3.477, 0.962, 0.103), c, 0.021)
    plate((0, -0.402, 2.309), 3.359, 0.181, 0.164, 0.024, c, region=(0, 84, 100, 16))
    blocker((0, 0.388, 1.15), (3.354, 0.071, 2.003))
    blocker((0, 0, 0.087), (3.318, 0.781, 0.174))
    blocker((0, 0, 2.254), (3.439, 0.902, 0.231))
    count = 0
    bins = []
    for x in row(6, w):
        box((x, 0, 1.158), (0.059, 0.798, 2.078), c, 0.009)
        blocker((x, 0, 1.149), (0.061, 0.808, 2.016))
    for j, x in enumerate(row(5, w)):
        if j == 2:
            box((x, 0, 1.156), (0.622, 0.836, 2.021), "Me47a33", 0.023)
            blocker((x, 0, 1.145), (0.614, 0.852, 2.014))
            flat_panel((0, -0.431, 1.526), 0.542, 0.751, 0.102, 0.086, gun)
            flat_panel((0, -0.485, 1.649), 0.445, 0.367, 0.024, 0.027, "193244")
            # Check mark, barcode reader and key pad
            tube(
                [
                    (-0.109, -0.502, 1.637),
                    (-0.021, -0.502, 1.581),
                    (0.102, -0.502, 1.716),
                ],
                0.021,
                mint,
                n=6,
            )
            for u in row(3, 0.062):
                for v in row(3, 0.058):
                    box(
                        (u - 0.117, -0.489, 1.313 + v),
                        (0.046, 0.021, 0.038),
                        ivory,
                        0.005,
                    )
            flat_panel((0.121, -0.484, 1.329), 0.172, 0.123, 0.029, 0.02, ink)
            box((0.122, -0.5, 1.339), (0.127, 0.009, 0.016), vermilion, 0.004)
            box((0, -0.438, 1.024), (0.469, 0.166, 0.069), c, 0.012)
            socket("Scan", (0.122, -0.522, 1.341))
            for h in [0.391, 0.462, 0.533]:
                box((0, -0.424, h), (0.419, 0.036, 0.041), c, 0.007)
            continue
        n = [3, 5, 0, 4, 4][j]
        gap = 1.942 / n
        for k in range(n):
            count += 1
            base = 0.173 + k * gap
            z = base + gap / 2
            box((x, 0, base), (0.63, 0.793, 0.031), gun, 0.005)
            blocker((x, 0, base), (0.614, 0.794, 0.031))
            door = "Door%02d" % count
            floor = "Bay%02d" % count
            socket(floor, (x, -0.01, base + 0.0155))
            pivot = (x - 0.307, -0.477, z)
            for s in sides:
                box((x - 0.307, -0.4, z + s * 0.107), (0.032, 0.019, 0.034), gun, 0.004)
            with part(door, pivot):
                shade = ["M66adb4", "M367fa3", "M337197", "M52a1a9"][
                    (j // 2 + k // 3 + j) % 4
                ]
                box((x, -0.444, z), (0.641, 0.061, gap - 0.017), shade, 0.011)
                cyl(pivot, 0.018, 0.173, gun, n=8)
                i = count - 1
                plate(
                    (x + 0.173, -0.478, z + 0.018),
                    0.138,
                    0.111,
                    0.018,
                    0.012,
                    c,
                    region=(0.7 + (i % 4) * 25, 1 + (3 - i // 4) * 21, 23.6, 19),
                )
                box((x + 0.277, -0.479, z + 0.006), (0.037, 0.038, 0.151), c, 0.007)
                box((x + 0.28, -0.502, z + 0.019), (0.026, 0.016, 0.045), mint, 0.003)
                blocker((x, -0.444, z), (0.638, 0.074, gap - 0.018))
            motion(door, "y", [-90, 0])
            bins.append(
                dict(
                    control=door,
                    anchor=floor,
                    clear=[0.467, round(gap - 0.042, 4), 0.692],
                )
            )
    note(
        clearance=[r["control"] for r in bins],
        lockers=bins,
        display_pose={"Door02": -88, "Door10": -84, "Door15": -67},
    )


def gazette():
    edit(
        "Gave the paper dispenser a glazed drop front, a separate stack and coin slots. The protected front page matches the Riverton Post edition at the kiosk. A recessed base leaves foot room."
    )
    a = Print(bone, 512)
    newsprint(a)
    c = "M286b9f"
    press(
        O,
        [
            (0, 0.744, 0.562, 0.056),
            (0.072, 0.744, 0.562, 0.068),
            (0.118, 0.562, 0.424, 0.049),
            (0.587, 0.541, 0.424, 0.041),
            (0.664, 0.811, 0.576, 0.078),
        ],
        c,
    )
    blocker((0, 0, 0.342), (0.621, 0.507, 0.683))
    for s in sides:
        box((s * 0.392, 0, 1.074), (0.089, 0.628, 0.893), postal, 0.016)
    box((0, 0.261, 1.091), (0.761, 0.123, 0.876), postal, 0.017)
    box((0, 0.023, 0.691), (0.804, 0.56, 0.112), c, 0.012)
    box((0, 0.017, 1.444), (0.845, 0.674, 0.184), c, 0.016)
    box((0, 0, 1.556), (0.916, 0.734, 0.081), postal, 0.016)
    plate(
        (-0.161, -0.334, 1.452),
        0.443,
        0.095,
        0.045,
        0.014,
        postal,
        region=(0, 42, 100, 34),
    )
    flat_panel((0.253, -0.353, 1.449), 0.214, 0.176, 0.088, 0.021, gun)
    disk((0.301, -0.41, 1.451), 0.051, 0.042, steel, n=12)
    box((0.302, -0.435, 1.453), (0.013, 0.014, 0.079), ink, 0.004)
    for x in [0.179, 0.219]:
        box((x, -0.401, 1.449), (0.017, 0.016, 0.098), ink, 0.003)
    for i in range(8):
        box(
            (0, -0.032, 0.768 + i * 0.041),
            (0.593, 0.449, 0.042),
            tone(bone, 1 - 0.043 * (i % 3)),
            0.005,
            (0, 0, 0.016 * sin(i)),
        )
    socket("Paper", (0, -0.043, 1.076))
    blocker((0, 0, 1.097), (0.848, 0.627, 0.882))
    with part("Window", (0, -0.381, 0.733)):
        for s in sides:
            box((s * 0.326, -0.357, 1.029), (0.072, 0.071, 0.617), c, 0.011)
            box((0, -0.358, 1.026 + s * 0.275), (0.661, 0.102, 0.073), c, 0.009)
        box((0, -0.355, 1.025), (0.599, 0.021, 0.517), "Gabe9f3", 0.013)
        plate(
            (0, -0.331, 1.027),
            0.342,
            0.484,
            0.018,
            0.008,
            bone,
            region=(0, 0, 25, 41.66),
        )
        for x in [-0.154, 0.154]:
            stick((x, -0.388, 1.298), (x, -0.506, 1.298), 0.015, gun, n=8)
        cyl((0, -0.499, 1.298), 0.021, 0.358, steel, X, n=10)
        blocker((0, -0.36, 1.028), (0.722, 0.073, 0.611))
    motion("Window", "x", [0, 78])
    note(clearance=["Window"], display_pose={"Window": 61})


def litter_urn():
    edit(
        "Tucked a deep dark liner into a flared cage of oak staves with cast shoes. The rain hood sits on twin curved arms and leaves a real opening below the brim."
    )
    turned(
        O,
        [
            (0.265, 0),
            (0.313, 0.017),
            (0.312, 0.094),
            (0.26, 0.131),
            (0.26, 0.247),
            (0.332, 0.936),
            (0.282, 0.932),
            (0.199, 0.246),
        ],
        iron,
        n=20,
    )
    for j in range(17):
        with at(O, (0, 0, T * j / 17)):
            box(
                (0, -0.294, 0.526),
                (0.087, 0.055, 0.868),
                tone(board("b46a3d"), 1 + 0.115 * cos(3 * j)),
                0.009,
                (0.096, 0, 0),
            )
            for z in [0.179, 0.846]:
                disk(
                    (0, -(0.321 + 0.096 * (z - 0.526)), z),
                    0.011,
                    0.012,
                    brass,
                    n=7,
                    b=0,
                )
    for z, r in [(0.126, 0.311), (0.917, 0.387)]:
        turned(
            (0, 0, z),
            [
                (r, -0.054),
                (r + 0.006, 0.012),
                (r, 0.054),
                (r - 0.063, 0.055),
                (r - 0.069, -0.039),
            ],
            municipal,
            n=22,
            closed=True,
        )
    for s in sides:
        tube(
            [
                (s * 0.319, 0, 0.943),
                (s * 0.356, 0, 1.041),
                (s * 0.345, 0, 1.181),
                (s * 0.283, 0, 1.299),
            ],
            0.039,
            municipal,
        )
    turned(
        (0, 0, 1.259),
        [
            (0.326, 0.022),
            (0.434, -0.029),
            (0.442, 0.031),
            (0.397, 0.067),
            (0.198, 0.129),
            (0.069, 0.139),
        ],
        municipal,
        n=24,
    )
    cyl((0, 0, 1.404), 0.055, 0.028, brass, n=12)
    socket("Mouth", (0, 0, 0.973))
    round_post((0, 0, 0.484), 0.347, 0.968)
    round_post((0, 0, 1.308), 0.423, 0.142)


def collection(skip):
    edit(
        "Opened the steel skip and formed deep fork pockets out of bent plate on both sides. The ribbed lid has two lifting points and a free hinge. Four independent tyres sit on offset steel yokes."
        if skip
        else "Pressed a hollow tapered tub, nested hand grip and inset handle bar. Moved the axle outside the liner and cut away the base for two independently rolling wheels. The hinged lid now lifts clear of the rim."
    )
    w, d, h, c, shade = (
        (2.29, 1.391, 1.306, "M3179a2", "M1e3f5c")
        if skip
        else (0.694, 0.744, 1.075, "338467", "1b5143")
    )
    y0 = 0 if skip else -0.051
    z0 = 0.291 if skip else 0.131
    press(
        O,
        [
            (z0, w - 0.118, d - 0.217, 0.096, y0),
            (z0 + 0.054, w - 0.077, d - 0.179, 0.086, y0),
            (h - 0.127, w, d, 0.046),
            (h - 0.069, w + 0.065, d + 0.067, 0.061),
            (h - 0.021, w + 0.061, d + 0.064, 0.048),
            (h - 0.022, w - 0.059, d - 0.06, 0.057),
            (h - 0.122, w - 0.061, d - 0.065, 0.056),
            (z0 + 0.066, w - 0.153, d - 0.266, 0.073, y0),
        ],
        c,
    )
    for s in sides:
        blocker(
            (s * (w / 2 - 0.032), 0, (h + z0) / 2), (0.073, d - 0.058, h - z0 - 0.06)
        )
        blocker(
            (0, s * (d / 2 - 0.047), (h + z0) / 2), (w - 0.062, 0.079, h - z0 - 0.055)
        )
    blocker((0, y0, z0 + 0.034), (w - 0.126, d - 0.219, 0.066))
    socket("Inside", (0, 0, z0 + 0.066))
    radius = 0.111 if skip else 0.14
    hinges = []
    for s in sides:
        if skip:
            with at((s * (w / 2 + 0.107), -0.023, 0.851)):
                with at(O, axes(F)):
                    cutout(
                        round_rect(0, 0, 0.278, 0.265, 0.023),
                        [round_rect(0, 0, 0.206, 0.179, 0.012)],
                        0.897,
                        gun,
                    )
                for t in sides:
                    box((s * 0.123, 0.381 * t, 0), (0.051, 0.112, 0.312), iron, 0.01)
                socket("ForkL" if s < 0 else "ForkR", (0, -0.45, 0))
            for x in [-0.81, -0.298, 0.298, 0.81]:
                beam(
                    (x, s * (d / 2 - 0.081), z0 + 0.036),
                    (x, s * (d / 2 + 0.013), h - 0.096),
                    0.079,
                    tone(c, 0.87),
                    0.01,
                )
        else:
            cyl((s * 0.206, -0.251, 0.078), 0.042, 0.156, shade, n=10)
            bar_bound((s * 0.206, -0.251, 0), (s * 0.206, -0.251, 0.167), 0.038)
            beam(
                (s * 0.172, -0.356, 0.184),
                (s * 0.172, -0.379, h - 0.09),
                0.041,
                shade,
                0.007,
            )
        for t in (sides if skip else [1]):
            point = (
                s * (0.967 if skip else 0.371),
                t * (0.453 if skip else 0.241),
                radius,
            )
            name = "Wheel%s%s" % ("L" if s < 0 else "R", "F" if t < 0 else "B")
            if skip:
                with at(point):
                    box((0, -0.037, 0.158), (0.166, 0.191, 0.064), gun, 0.011)
                    for x in [-0.073, 0.073]:
                        beam((x, -0.059, 0.149), (x, 0, -0.001), 0.032, gun, 0.005)
                        cyl((x, 0, 0), 0.034, 0.026, gun, X, n=8)
                bar_bound((point[0], point[1], 0), (point[0], point[1], 0.312), 0.091)
            else:
                cyl((s * 0.292, 0.241, 0.14), 0.038, 0.047, gun, X, n=10)
                round_post(point, 0.139, 0.104, X)
            with part(name, point), at(point):
                wid = 0.09 if skip else 0.102
                cyl(O, radius, wid, rubber, X, b=0.014, n=16)
                for u in sides:
                    cyl(
                        (wid * 0.475 * u, 0, 0),
                        radius * 0.619,
                        0.013,
                        steel if skip else gun,
                        X,
                        n=10,
                        b=0.004,
                    )
                if not skip:
                    cyl((0.057 * s, 0, 0), 0.045, 0.027, shade, X, n=12)
            motion(name, "x")
            hinges.append(name)
        box(
            (w * 0.411 * s, d * 0.5 + 0.038, h - 0.078),
            (0.069, 0.128, 0.088),
            shade,
            0.013,
        )
    if not skip:
        cyl((0, 0.241, 0.14), 0.034, 0.589, gun, X, n=12)
    h += 0.024
    d2 = d / 2
    pivot = (0, d2 + 0.101, h)
    for s in sides:
        px = s * (w * 0.5 + 0.081)
        box(
            (s * w * 0.5, d2 + 0.069, h - 0.088),
            (0.198, 0.146, 0.083),
            tone(c, 0.87),
            0.016,
        )
        box((px, d2 + 0.103, h - 0.048), (0.046, 0.065, 0.147), shade, 0.009)
        cyl((px, d2 + 0.101, h), 0.056, 0.058, shade, X, n=10)
    with part("Lid", pivot):
        box((0, -0.014, h), (w + 0.096, d + 0.171, 0.073), shade, 0.024)
        cyl(pivot, 0.04, w + 0.099, gun, X, n=14)
        for x in row(7 if skip else 3, w / (8 if skip else 4)):
            press(
                (x, -0.023, h + 0.029),
                [(0, 0.098, d, 0.043), (0.052, 0.063, d - 0.196, 0.026)],
                tone(shade, 1.124),
                n=2,
            )
        for x in ([-0.641, 0.641] if skip else [0]):
            tube(
                [
                    (x - 0.119, -d2 - 0.06, h),
                    (x - 0.108, -d2 - 0.161, h - 0.013),
                    (x + 0.108, -d2 - 0.161, h - 0.013),
                    (x + 0.119, -d2 - 0.06, h),
                ],
                0.023,
                iron if skip else shade,
                n=8,
            )
        blocker((0, 0, h + 0.006), (w + 0.085, d + 0.153, 0.078))
        socket("Grip", (0 if not skip else -0.641, -d2 - 0.161, h))
    motion("Lid", "x", [-113, 0])
    note(clearance=["Lid"] + hinges, display_pose={"Lid": -79})


def wheelie():
    collection(False)


def recycle_point():
    edit(
        "Redrew the sorting symbols for glass, paper and cans and paired each with lettering. Changed the openings to match the contents, with a flat paper slot, bottle neck and smaller can hole. The tops and insides are hollow."
    )
    a = Print(bone, 512, 256)
    box((0, 0, 0.062), (3.076, 1.025, 0.124), gun, 0.035)
    blocker((0, 0, 0.062), (3.071, 1.02, 0.124))
    for j, (x, c, word) in enumerate(
        [(-0.979, "24785c", "GLASS"), (0, "247194", "PAPER"), (0.979, "bf5428", "CANS")]
    ):
        t = (j + 0.5) * 100 / 3
        a.rect(c, t, 50, 33.33, 100)
        a.text(bone, word, t, 16, 28.1, 13.11, 1.21)
        if j == 0:
            a.rect(bone, t, 50, 12, 37, 3.97)
            a.rect(bone, t, 72, 5, 28)
            a.rect(bone, t, 85, 6, 5, 1.08)
            a.rect(c, t, 49, 8, 14)
        elif j == 1:
            a.rect(bone, t, 60, 18, 48, 1.9)
            for i in range(3):
                a.rect(c, t, 49 + 8 * i, 13, 3)
            a.rect(c, t, 75, 13, 6)
            a.line(bone, 2, (t - 12, 70), (t - 12, 29), (t + 6, 29))
        else:
            a.rect(bone, t, 58, 16, 39, 4.26)
            for k in [-1, 1]:
                a.rect(bone, t, 58 + 24 * k, 15, 4.16, 1.99)
            a.line(c, 2.39, (t - 4, 48), (t + 4, 68))
        with at((x, 0, 0.12)):
            press(
                O,
                [
                    (0, 0.792, 0.77, 0.127),
                    (0.05, 0.864, 0.863, 0.119),
                    (0.747, 0.869, 0.86, 0.113),
                    (0.794, 0.882, 0.864, 0.121),
                    (0.791, 0.783, 0.766, 0.108),
                    (0.073, 0.766, 0.752, 0.107),
                ],
                c,
            )
            press(
                O,
                [
                    (0.753, 0.918, 0.913, 0.114),
                    (0.828, 0.919, 0.906, 0.137),
                    (0.971, 0.791, 0.792, 0.123),
                    (0.964, 0.641, 0.641, 0.138),
                    (0.84, 0.778, 0.777, 0.072),
                    (0.753, 0.764, 0.765, 0.105),
                ],
                bone,
                closed=True,
            )
            mouth = [
                oval(0, 0, 0.186, n=20),
                round_rect(0, 0, 0.591, 0.114, 0.046, 4),
                oval(0, 0, 0.134, n=16),
            ][j]
            with at((0, 0, 0.983)):
                cutout(round_rect(0, 0, 0.783, 0.785, 0.117), [mouth], 0.036, bone)
            tube(
                [(u, v, 1.001) for u, v in mouth], 0.019, tone(c, 0.721), n=6, loop=True
            )
            plate(
                (0, -0.435, 0.429),
                0.467,
                0.551,
                0.03,
                0.066,
                bone,
                region=(j * 100 / 3 + 0.5, 0, 32.3, 100),
            )
            socket(word.title(), (0, 0, 1.008))
            blocker((0, 0, 0.49), (0.858, 0.851, 0.981))


def rubbish_skip():
    collection(True)
