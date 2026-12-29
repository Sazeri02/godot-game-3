"""Equipment carried by the depot and its customers.

Nominal 36 mm vertical handle through a common origin. Keep clearance for
the fingers in both the baked outfits and the interchangeable versions.
"""

from milliner import *
from screenprint import plate, print_face, illustrated, round_rect, np


@contextmanager
def ticket(paper, w=256, h=256):
    """Reserve a page for all printed faces up to the next ticket. Some
    patterns are drawn before the corresponding geometry is constructed.
    """
    obj = source.model
    if not hasattr(obj, "pages"):
        obj.pages = []
    if hasattr(obj, "artwork"):
        del obj.artwork
    art = Print(paper, w, h)
    obj.pages.append((art, {k: len(p.v) for k, p in obj.parts.items()}))
    yield art


def bind_pages():
    """Pack artwork for a uniform, its bag and tools into one texture.
    Snap the remap to vertex ranges once the last prop has been made.
    """
    obj = source.model
    pages = getattr(obj, "pages", [])
    if len(pages) < 2:
        return
    width = max(a.w for a, f in pages)
    height = sum(a.h for a, f in pages) + 8 * (len(pages) - 1)
    pieces = []
    slots = []
    bottom = 0
    for j, (a, first) in enumerate(pages):
        left = 4 if j else 0
        right = 4 if j < len(pages) - 1 else 0
        pieces.append(
            np.pad(
                a.canvas,
                ((left * a.aa, right * a.aa), (0, (width - a.w) * a.aa), (0, 0)),
                mode="edge",
            )
        )
        slots.append((first, bottom + left, a.w, a.h))
        bottom += a.h + left + right
    assert bottom == height
    for k, p in obj.parts.items():
        for offset, uv in getattr(p, "mapping", {}).items():
            base, w, h = next(
                (base, w, h)
                for first, base, w, h in reversed(slots)
                if offset >= first.get(k, 0)
            )
            p.mapping[offset] = [
                (u * w / width, (base + v * h) / height) for u, v in uv
            ]
    obj.artwork.canvas = np.concatenate(pieces, 0)
    obj.artwork.w = width
    obj.artwork.h = height


def grip(c="R342f31", end=brass, high=0.111, low=-0.111, clip=False):
    assert low <= -0.088 and high >= 0.088
    turned(
        O,
        [
            (0.013, low),
            (0.018, low + 0.004),
            (0.0183, low + 0.013),
            (0.0183, high - 0.014),
            (0.018, high - 0.003),
            (0.015, high),
        ],
        c,
        n=14,
    )
    for z in (high - 0.012, low + 0.012):
        cyl((0, 0, z), 0.0213, 0.012, end, b=0.002, n=14)
    if clip:
        ring((0, 0, low - 0.017), 0.022, 0.0041, brass, Y, n=13, k=6)
        cyl((0, 0, low - 0.003), 0.009, 0.015, end, b=0.002, n=12)


def back_grip(c=gun, h=0.117):
    grip(c, "363545", h, -h)
    for s in sides:
        beam(
            (0, 0.011, h * s - 0.008 * s),
            (0, -0.128, h * s - 0.008 * s),
            (0.033, 0.031),
            c,
            0.004,
        )
        box((0, -0.122, h * s - 0.008 * s), (0.083, 0.016, 0.051), c, 0.007)


def docket():
    pine = "176073"
    ink0 = "30304a"
    orange0 = "d15129"
    back_grip("5f3b2c")
    with at((0, -0.141, 0.003)):
        box(O, (0.291, 0.025, 0.398), board("9b542e"), 0.011, k=2)
        for i, (p, c) in enumerate(
            [(-0.004, "d69548"), (0.008, "edc994"), (-0.002, "ffdf98")]
        ):
            box(
                (p, -0.0125 - 0.002 * i, 0.001 - i * 0.002),
                (0.261, 0.0033, 0.359),
                c,
                0.0011,
                rot=(0, 0.01 * (i - 1), 0),
            )
        with ticket("ffedca", 320, 448) as a:
            a.rect(pine, 50, 80, 94, 12, 1)
            a.text("fff7df", "ROUTE  08", 45, 80, 69, 7, 1.211)
            a.rect(orange0, 87, 80, 10, 11, 1)
            a.text("fff2d3", "B", 87, 80, 6, 6)
            for j, label in enumerate(
                ["MIETTE", "RANCH", "CHAPEL", "PIER  12", "DEPOT"]
            ):
                z = 67 - j * 11
                a.rect("daba93", 49, z - 5.5, 87, 0.41)
                a.rect(pine, 11, z, 8, 6, 1)
                a.rect("ffedca", 11, z, 6, 4.4, 0.4)
                if j < 2:
                    a.line("b52726", 1.463, (8, z + 1), (11, z - 2), (17, z + 3.5))
                a.text(
                    ink0,
                    label,
                    20 + len(label) * 2.737,
                    z,
                    len(label) * 5.474,
                    4.526,
                    1.137,
                )
                a.text(pine, "%02d" % (j + 1), 83, z, 11, 4.986, 1.197)
            a.line(ink0, 0.437, (6, 6), (66, 6))
            a.line(
                pine,
                0.917,
                (9, 7),
                (18, 14),
                (16, 9),
                (28, 14),
                (25, 9),
                (31, 12),
                (36, 8),
                (54, 11),
            )
            a.disk(orange0, 83, 10, 7.6, 5.6)
            a.text("fff5d9", "DD", 83, 10, 10, 4.1, 0.974)
        plate((0, -0.019, -0.003), 0.257, 0.352, 0.0034, 0.004, PARCHMENT, bevel=0.0007)
        for s in sides:
            box((s * 0.053, -0.007, 0.193), (0.022, 0.053, 0.019), gun, 0.004)
            stick(
                (s * 0.049, -0.031, 0.177),
                (s * 0.049, -0.037, 0.132),
                0.005,
                steel,
                n=8,
            )
            disk((s * 0.053, 0.012, 0.155), 0.012, 0.006, brass, n=12)
        cyl((0, -0.031, 0.182), 0.012, 0.148, gun, X, n=15, b=0.002)
        box((0, -0.023, 0.139), (0.132, 0.014, 0.022), gun, 0.004)
        flight_badge((0.008, 0.017, 0.027), 0.826, (0, 0, P), brass, NIGHT)
        # Carpenter's pencil with a leather keeper.
        with at((0.153, -0.001, 0.006), (0, -0.042, 0)):
            cyl(O, 0.008, 0.298, "f1b332", n=6, b=0)
            cyl((0, 0, -0.16), 0.002, 0.023, "eed49b", r2=0.008, n=6, b=0)
            cyl((0, 0, -0.174), 0.0008, 0.008, ink0, r2=0.002, n=7, b=0)
            cyl((0, 0, 0.141), 0.009, 0.018, steel, n=10)
            cyl((0, 0, 0.154), 0.008, 0.012, "c14b42", n=9)
            for s in sides:
                box((-0.009, 0, s * 0.056), (0.035, 0.022, 0.031), "5d3826", 0.005)


def manifest():
    docket()
    edit(
        "Write the five stops on the courier's delivery sheet and tick the first two. Fit a spring clip, a sharpened pencil in two leather loops and a rear grip that leaves the whole sheet visible."
    )


def field_set(c="304459", signal="9be6b9"):
    dark = "222435"
    edge = "172133"
    safety = "f26932"
    back_grip("R333243", 0.111)
    with at((0, -0.169, 0.021)):
        box(O, (0.152, 0.108, 0.291), c, 0.023, k=2)
        for s in sides:
            box((0, 0.001, 0.132 * s), (0.166, 0.117, 0.047), dark, 0.015, k=2)
            box((s * 0.069, 0, -0.03), (0.022, 0.119, 0.196), edge, 0.01)
            for i in range(3):
                box(
                    (0.082 * s, -0.001, -0.044 + i * 0.021),
                    (0.008, 0.087, 0.008),
                    slate,
                    0.002,
                )
        box((0.0, -0.052, 0.048), (0.128, 0.023, 0.118), dark, 0.011)
        with ticket(signal, 256, 128) as a:
            a.text(dark, "CH", 19, 48, 26, 44, 1.172)
            a.text(dark, "07", 60, 47, 38, 54, 1.19)
            for i in range(3):
                a.rect(dark, 83 + 5 * i, 28 + 7 * i, 3, 16 + 14 * i)
            a.line(dark, 3, (8, 12), (91, 12))
        plate((0, -0.065, 0.064), 0.106, 0.052, 0.009, 0.005, "88847a", bevel=0.002)
        for j in range(4):
            box(
                ((j - 1.5) * 0.029, -0.066, 0.012),
                (0.022, 0.012, 0.017),
                safety if j == 0 else "798599",
                0.004,
            )
        for i in range(6):
            box((0, -0.056, -0.021 - 0.0144 * i), (0.094, 0.01, 0.006), edge, 0.002)
        box((-0.08, -0.021, 0.061), (0.017, 0.042, 0.071), safety, 0.005)
        # Telescoping antenna has visible length both at rest and extended.
        x = 0.049
        cyl((x, 0, 0.175), 0.019, 0.059, dark, b=0.004, n=14)
        turned(
            (x, 0, 0),
            [
                (0.008, 0.2),
                (0.019, 0.198),
                (0.019, 0.222),
                (0.011, 0.224),
                (0.011, 0.296),
                (0.01, 0.299),
                (0.0075, 0.299),
            ],
            "R262434",
            n=14,
            closed=True,
        )
        for j in range(5):
            ring((x, 0, 0.168 + 0.01 * j), 0.0188, 0.0024, slate, Z, n=14, k=5)
        with limb("Aerial", (x, 0, 0.211), "y", [0, 0.073], "slide"):
            cyl((x, 0, 0.302), 0.006, 0.175, steel, n=10)
            cyl((x, 0, 0.391), 0.009, 0.037, dark, n=11, b=0.002)
        cyl((-0.039, 0, 0.156), 0.012, 0.011, steel, n=12)
        with limb("Channel", (-0.039, 0, 0.16), "y", [-78, 156]):
            cyl((-0.039, 0, 0.178), 0.023, 0.032, dark, b=0.004, n=14)
            box((-0.039, -0.009, 0.194), (0.005, 0.022, 0.005), safety, 0.0012)
        box((0, 0.054, -0.01), (0.104, 0.014, 0.157), dark, 0.008)
        for s in sides:
            disk((0.044 * s, 0.061, 0.051), 0.005, 0.004, steel, n=8)


def field_radio():
    field_set()
    note(clearance=["Aerial", "Channel"])
    edit(
        "Add a four-key radio with a channel-seven display, a protected transmit switch and a ribbed speaker. Give the aerial and tuning dial their own stops."
    )


def rosebud(p, c, rot=None, r=0.063):
    """An unfurling spray rose, with the staggered petals of the cake."""
    with at(p, rot, r):
        oval_form((0, 0, -0.127), (0.731, 0.731, 0.51), tint(c, "a92945", 0.377), n=12)
        for j in range(8):
            outer = j < 5
            angle = T * j / 5 if outer else T * (j - 5) / 3 + 1.083
            with at(rot=(0, 0, angle), scale=1 if outer else 0.642):
                petals = []
                for k in range(7):
                    t = k / 6
                    a = (t - 0.5) * (1.648 if outer else 2.377)
                    arc = sin(t * P) ** 0.615
                    h = (
                        0.261
                        + arc * 0.351
                        + 0.127 * sin(a * 2.18)
                        + (0.0 if outer else 0.511)
                    )
                    w = 0.647 + 0.277 * arc
                    petals.append(
                        [
                            (b * cos(a), b * sin(a), z)
                            for b, z in [
                                (0.45, -0.276),
                                (w - 0.132, h - 0.153),
                                (w - 0.029, h),
                                (w + 0.042, h - 0.037),
                                (w - 0.047, h - 0.211),
                                (0.53, -0.26),
                            ]
                        ]
                    )
                skin(petals, tint(c, "ffe8d7", 0.054 * j))
        path = [
            (
                0.292 * (1 - u) * cos(6 * u),
                0.292 * (1 - u) * sin(6 * u),
                0.44 + 0.251 * u,
            )
            for u in (j / 10 for j in range(11))
        ]
        tube(
            path, [0.141 - 0.006 * j for j in range(11)], tint(c, "aa1243", 0.134), n=7
        )


def bouquet(c="f18491", sash="d94761"):
    from jubilee import ribbons

    grip(weave("637748"), weave("99b65a"), high=0.122, low=-0.117)
    stems = [
        (-0.077, 0.004, 0.242),
        (0.009, -0.079, 0.241),
        (0.091, -0.002, 0.233),
        (0.034, 0.058, 0.266),
        (-0.062, 0.074, 0.247),
        (-0.108, -0.067, 0.202),
        (0.119, 0.055, 0.206),
        (0.071, -0.096, 0.221),
    ]
    for j, p in enumerate(stems):
        u = V((p[0] * 0.16, p[1] * 0.16, 0.094))
        d = V(p) - u
        stick(u, p, 0.0082, "507b37", 0.006, n=8)
        stick(
            (-0.21 * p[0], -0.21 * p[1], -0.137 - 0.018 * (j % 3)),
            (-0.085 * p[0], -0.085 * p[1], -0.084),
            0.0058,
            "7c9d44",
            n=8,
        )
        if j in (0, 1, 3):
            rosebud(
                p,
                c if j == 0 else "f44e6b" if j == 1 else "ffb8a1",
                axes(d),
                0.076 if j == 0 else 0.084,
            )
        else:
            blossom(
                p,
                [0.061, 0.043, 0.064, 0.056, 0.052][j - 3 if j > 2 else 4],
                "fff2d8" if j % 2 == 0 else "ffae37",
                "ec862d",
                V(F).rotation_difference(d.normalized()).to_matrix(),
                7,
            )
    for j in range(11):
        a = T * j / 11
        with at(rot=(0, 0, a)):
            leaf_pin(
                (0.016, 0, 0.109),
                (0.163 + 0.048 * sin(2 * a), 0, 0.194 + 0.063 * cos(4 * a)),
                0.034,
                "45805a" if j % 2 else "699147",
            )
    # Fluted paper funnel with a hem, around the stems.
    turned(
        O,
        [
            (0.022, 0.089),
            (0.036, 0.102),
            (0.126, 0.173),
            (0.141, 0.19),
            (0.135, 0.191),
            (0.12, 0.177),
            (0.028, 0.108),
            (0.019, 0.099),
        ],
        "f7d7bd",
        40,
        closed=True,
        warp=lambda a, r, z, j: orbit(
            a, r + 0.071 * r * cos(10 * a), z + 0.013 * sin(5 * a) * r / 0.14, 1
        ),
    )
    ribbons(
        (-0.002, -0.047, 0.116), (-0.163, -0.049, 0), 0.212, weave(sash), tail=0.142
    )
    binding(weave(sash), 0.045, 0.097, 0.019, lean=0.005, length=1)


def wedding_posy():
    bouquet()
    edit(
        "Tie a fresh version of the cake roses with butter-yellow flowers and veined leaves. Separate the cut stems below the handle and gather the pleated paper into a bow."
    )


def crossing_sign():
    grip("R30323b", "f99129", high=0.144, low=-0.124, clip=True)
    cyl((0, 0, 0.213), 0.013, 0.168, steel, n=15)
    for j in range(3):
        cyl((0, 0, 0.158 + 0.031 * j), 0.0136, 0.017, "e05424", n=14)
    cyl((0, 0, 0.286), 0.025, 0.042, "d66723", n=18, b=0.004)
    cyl((0, 0, 0.318), 0.009, 0.032, gun, n=12)
    with limb("Turn", (0, 0, 0.305), "y", [0, 180]):
        turned(
            O,
            [
                (0.011, 0.308),
                (0.025, 0.308),
                (0.028, 0.339),
                (0.027, 0.374),
                (0.011, 0.374),
            ],
            "354153",
            n=16,
            closed=True,
        )
        outline = [
            (
                0.182 * cos(P / 8 + T * j / 8) / cos(P / 8),
                0.182 * sin(P / 8 + T * j / 8) / cos(P / 8),
            )
            for j in range(8)
        ]
        with ticket("fff4d9", 512, 256) as a:
            for s, col, label in [(0, "c82325", "STOP"), (1, "147357", "GO")]:
                x = 25 + 50 * s
                for r, t in [(0.937, col), (0.869, "fff3da"), (0.828, col)]:
                    a.fill(
                        t,
                        [
                            (x + 25 * px * r / 0.182, 50 + 50 * py * r / 0.182)
                            for px, py in outline
                        ],
                    )
                a.text(
                    "fff9e9",
                    label,
                    x,
                    50,
                    34 if not s else 26,
                    25 if not s else 37,
                    1.126,
                )
        plate(
            (0, 0, 0.526),
            0.364,
            0.364,
            0.028,
            0.019,
            steel,
            outline,
            (0, 0, 50, 100),
            back=(50, 0, 50, 100),
            bevel=0.006,
        )
        for z in [0.388, 0.667]:
            for s in sides:
                disk((0, 0.014 * s, z), 0.007, 0.005, steel, n=9, b=0.001)


def crossing_paddle():
    crossing_sign()
    note(clearance=["Turn"])
    edit(
        "Print opposing Stop and Go faces inside a reflective octagon. Capture the half-turn shaft inside its collar above a rubber grip and wrist loop."
    )


def race_flag():
    grip("4b2921", brass, 0.135, -0.114, clip=True)
    cyl((0, 0, 0.476), 0.013, 0.715, board("945022"), n=14, b=0.002)
    for z in [0.393, 0.817]:
        cyl((0, 0, z), 0.023, 0.018, brass, n=14, b=0.003)
    ell((0, 0, 0.846), 0.027, gilt, n=13)
    with limb("Pennant", (0, 0, 0.413), "y", [-38, 38]):
        turned(
            O,
            [(0.014, 0.404), (0.02, 0.404), (0.02, 0.806), (0.014, 0.806)],
            weave("d8d1b8"),
            n=16,
            closed=True,
        )

        def wave(t, v):
            return (
                0.019 + 0.538 * t,
                0.069 * sin(2.37 * P * t + 1.091 * v - 0.293) * sin(P * t / 2) ** 0.58,
                0.421
                + 0.373 * v
                - 0.053 * t * t
                + 0.018 * sin(2.81 * P * t - 0.227) * t,
            )

        rows = [[wave(j / 32, i / 10) for j in range(33)] for i in range(11)]
        with ticket("f9f2d9", 256, 160) as a:
            for i in range(5):
                for j in range(8):
                    if (j + i) % 2 == 0:
                        a.rect(
                            "222130", (j + 0.5) * 12.5, (i + 0.5) * 20, 12.507, 20.019
                        )
        obj = source.model.active
        start = len(obj.v)
        surface(rows, "Iffffff", back="Iffffff", thickness=0.002)
        obj.mapping = getattr(obj, "mapping", {})
        uv = [
            (0.004 + 0.992 * j / 32, 0.004 + 0.992 * i / 10)
            for i in range(11)
            for j in range(33)
        ]
        # The edge faces receive a separate woven hem.
        for block0, block1, _, _, tag in obj.shells:
            if block0 < start:
                continue
            if block1 - block0 == len(uv):
                obj.mapping[block0] = uv
            else:
                obj.mapping[block0] = [(0.188, 0.501)] * (block1 - block0)
        for row in [rows[0], rows[-1], [line[-1] for line in rows]]:
            tube(row, 0.0025, "ad7f42", n=6)
        for z in [0.437, 0.767]:
            turned(
                (0, 0, z),
                [
                    (0.017, -0.011),
                    (0.021, -0.011),
                    (0.023, -0.008),
                    (0.023, 0.008),
                    (0.021, 0.011),
                    (0.017, 0.011),
                ],
                brass,
                n=14,
                closed=True,
            )
            disk((0, -0.022, z), 0.008, 0.005, gun, n=9)


def checkered_flag():
    race_flag()
    note(clearance=["Pennant"], turn_left=180)
    edit(
        "Drape an eight-by-five racing check into a loose wave, with a brass bound pivot sleeve, stitched edges and a wrist loop below the grip."
    )


def knurl(r, z, h, c, teeth=18):
    """Diamond cut, with smooth lands at either end of the control."""
    cyl((0, 0, z), r * 0.945, h * 1.09, c, n=teeth, b=h * 0.108)
    rows = []
    for k in range(3):
        row = []
        for j in range(2 * teeth):
            a = T * j / (2 * teeth)
            t = r * (1.022 if j % 2 else 0.916)
            row.append((t * cos(a), t * sin(a), z + (k - 1) * h * 0.409))
        rows.append(row)
    skin(rows, c, flat=True)


def rangefinder(body="872d26", edge="Mdec7a0"):
    dark = "24222e"
    seal = "R251f2b"
    blue0 = "J154473"
    back_grip("R312b33", 0.111)
    with at((0, -0.189, 0.018)):
        box(O, (0.353, 0.135, 0.205), seal, 0.024, k=2)
        # Bent leather on the two sides and face. Bottom and top covers
        # pinch the seam, leaving a thin black light seal just below each.
        press(
            O,
            [
                (-0.083, 0.352, 0.138, 0.036),
                (-0.079, 0.359, 0.144, 0.036),
                (0.049, 0.359, 0.144, 0.036),
                (0.053, 0.354, 0.137, 0.034),
            ],
            "R" + body,
            n=6,
        )
        for z, h in [(-0.099, 0.029), (0.087, 0.057)]:
            press(
                O,
                [
                    (z - h * 0.5, 0.349, 0.135, 0.035),
                    (z - h * 0.414, 0.36, 0.147, 0.035),
                    (z + h * 0.421, 0.36, 0.147, 0.035),
                    (z + h * 0.5, 0.351, 0.139, 0.035),
                ],
                edge,
                n=5,
            )
        for s in sides:
            with at((s * 0.181, 0, 0.034)):
                cyl(O, 0.012, 0.015, edge, X, n=10)
                ring((s * 0.014, 0, 0), 0.013, 0.0038, gilt, Y, n=14, k=6)
        with at((0.006, -0.069, -0.006), axes(F)):
            cyl((0, 0, 0.008), 0.093, 0.017, edge, n=24, b=0.003)
            cyl((0, 0, 0.027), 0.082, 0.037, dark, n=24, b=0.004)
            cyl((0, 0, 0.039), 0.081, 0.005, edge, n=24, b=0.001)
            cyl((0, 0, 0.064), 0.067, 0.067, dark, n=24, b=0.002)
            with limb("Focus", (0, 0, 0.073), "z", [-86, 95]):
                turned(
                    O,
                    [
                        (0.069, 0.05),
                        (0.077, 0.05),
                        (0.079, 0.053),
                        (0.079, 0.086),
                        (0.077, 0.089),
                        (0.069, 0.089),
                    ],
                    seal,
                    32,
                    closed=True,
                )
                for i in range(32):
                    with at(rot=(0, 0, T * i / 32)):
                        box(
                            (0.079, 0, 0.068),
                            (0.004, 0.007, 0.026),
                            edge if i == 8 else "R393341",
                            0.0012,
                        )
            turned(
                O,
                [
                    (0.053, 0.094),
                    (0.076, 0.094),
                    (0.081, 0.097),
                    (0.081, 0.11),
                    (0.076, 0.115),
                    (0.058, 0.114),
                    (0.053, 0.111),
                ],
                edge,
                n=32,
                closed=True,
            )
            cyl((0, 0, 0.104), 0.058, 0.013, dark, n=32, b=0.002)
            ell((0, 0, 0.109), (0.047, 0.047, 0.015), blue0, n=22, m=9)
            ell(
                (-0.018, 0.016, 0.122),
                (0.014, 0.007, 0.0025),
                "82d5df",
                rot=(0, 0, 0.63),
                n=12,
            )
            ell((0.021, -0.021, 0.119), (0.006, 0.0041, 0.002), "428fb8", n=10)
        for s in sides:
            with at((s * 0.117, 0, 0.125)):
                knurl(0.036, 0, 0.019, dark, 17)
                cyl((0, 0, 0.012), 0.031, 0.009, edge, n=20, b=0.0021)
                if s > 0:
                    cyl((0, 0, 0.022), 0.018, 0.017, "Jd43923", n=15, b=0.003)
                else:
                    box((0.013, 0, 0.018), (0.056, 0.011, 0.007), dark, 0.003)
        box((-0.006, 0, 0.128), (0.117, 0.113, 0.062), edge, 0.013, k=2)
        for s in sides:
            box((-0.006, 0.057 * s, 0.135), (0.081, 0.019, 0.041), dark, 0.006)
            box((-0.006, 0.065 * s, 0.135), (0.06, 0.009, 0.031), blue0, 0.004)
        box((-0.112, -0.073, 0.081), (0.044, 0.017, 0.029), dark, 0.005)
        box((-0.112, -0.081, 0.081), (0.034, 0.007, 0.021), "J247491", 0.003)
        for s in sides:
            disk((0.103 + s * 0.009, -0.074, 0.083), 0.0043, 0.006, gun, n=10)
        # Memo window and winding instructions on the back.
        box((0.103, 0.071, -0.014), (0.096, 0.012, 0.092), dark, 0.006)
        with ticket("edc357", 144, 128) as a:
            a.rect("942532", 50, 76, 100, 19)
            a.text("3e2231", "400", 50, 41, 81, 36, 1.178)
            a.line("96282c", 4, (4, 11), (96, 11))
        plate(
            (0.103, 0.078, -0.014),
            0.076,
            0.067,
            0.006,
            0.004,
            edge,
            rot=(P / 2, 0, P),
            bevel=0.001,
        )
        for i in range(6):
            box((-0.121 + i * 0.007, 0.073, -0.011), (0.003, 0.004, 0.088), seal, 0.001)
        disk((-0.121, -0.073, -0.014), 0.019, 0.006, edge, n=16)
        disk((-0.121, -0.077, -0.014), 0.015, 0.005, "bd2c29", n=16)


def press_camera():
    rangefinder()
    note(clearance=["Focus"])
    edit(
        "Shape a leather-wrapped rangefinder around a rear grip. Cut the focus sleeve free to turn around the blue meniscus and slip a 400 film reminder into the back."
    )


def bullhorn(c="efe6bf", accent="d33122", dark="2c2b38"):
    grip("R352d38", accent, high=0.136, low=-0.111)
    box((0, -0.001, 0.131), (0.046, 0.054, 0.075), dark, 0.011)
    box((0, -0.028, 0.116), (0.034, 0.019, 0.042), accent, 0.008, rot=(-0.227, 0, 0))
    with at((0, -0.011, 0.229), axes(F)):
        turned(
            O,
            [
                (0.042, -0.102),
                (0.062, -0.092),
                (0.083, -0.067),
                (0.085, 0.026),
                (0.076, 0.094),
            ],
            accent,
            n=24,
        )
        turned(O, [(0.043, -0.126), (0.054, -0.118), (0.057, -0.089)], dark, n=22)
        cyl((0, 0, -0.127), 0.037, 0.004, slate, n=21, b=0.0008)
        for i in range(-2, 3):
            box(
                (0, 0.011 * i, -0.13),
                (0.065 - 0.0055 * i * i, 0.006, 0.005),
                dark,
                0.002,
            )
        for j in range(3):
            ring((0, 0, -0.049 + 0.019 * j), 0.084, 0.004, "982126", n=21, k=6)
        for s in sides:
            cyl((0.084 * s, 0, 0.009), 0.029, 0.013, dark, X, n=13)
        turned(
            O,
            [
                (0.063, 0.079),
                (0.092, 0.066),
                (0.102, 0.081),
                (0.104, 0.108),
                (0.092, 0.116),
                (0.064, 0.119),
            ],
            accent,
            n=25,
        )
        # Flared horn with a separate lining and a soft, replaceable lip.
        profile = [
            (0.093, 0.103),
            (0.105, 0.142),
            (0.121, 0.189),
            (0.149, 0.253),
            (0.185, 0.319),
            (0.204, 0.35),
            (0.212, 0.373),
            (0.207, 0.382),
            (0.196, 0.381),
            (0.18, 0.343),
            (0.141, 0.269),
            (0.108, 0.195),
            (0.09, 0.143),
            (0.074, 0.104),
        ]
        turned(
            O,
            profile,
            c,
            n=32,
            closed=True,
            shade=lambda a, r, h, i: (
                tint(c, "b2653c", 0.62 * (0.385 - h) / 0.285) if i > 7 else c
            ),
        )
        turned(
            O,
            [
                (0.192, 0.355),
                (0.215, 0.348),
                (0.224, 0.357),
                (0.226, 0.377),
                (0.219, 0.393),
                (0.205, 0.396),
                (0.191, 0.389),
                (0.186, 0.38),
            ],
            "R" + accent,
            32,
            closed=True,
        )
        turned(
            O,
            [
                (0.048, 0.089),
                (0.068, 0.123),
                (0.055, 0.171),
                (0.04, 0.273),
                (0.037, 0.306),
                (0.03, 0.318),
            ],
            accent,
            n=22,
        )
        cyl((0, 0, 0.274), 0.043, 0.012, "f4cc8a", b=0.002, n=19)
        cyl((0, 0, 0.316), 0.031, 0.008, dark, b=0.002, n=20)
        for i in range(-1, 2):
            box(
                (0, 0.011 * i, 0.321),
                (0.048 - abs(i) * 0.007, 0.005, 0.004),
                "171a26",
                0.001,
            )
    for s in sides:
        with at((0.092 * s, -0.02, 0.229), axes(X)):
            cyl(O, 0.017, 0.008, steel, n=12, b=0.002)
            box(
                (0, 0.004, 0.004 * s),
                (0.019, 0.004, 0.003),
                gun,
                0.001,
                rot=(0, 0, 0.7),
            )
    # Braided sling from the hand strap lug behind the thumb to the base.
    path = (
        bez(
            [
                (0.0, 0.015, -0.106),
                (0.052, 0.044, -0.228),
                (0.12, 0.049, -0.168),
                (0.112, 0.018, -0.064),
            ],
            7,
        )
        + bez(
            [
                (0.112, 0.018, -0.064),
                (0.116, 0.031, 0.096),
                (0.147, 0.005, 0.115),
                (0.078, -0.007, 0.21),
            ],
            8,
        )[1:]
    )
    tube(path, 0.007, "R391f29", n=8)


def megaphone():
    bullhorn()
    edit(
        "Open up a flared ivory horn with a warm shaded interior, central return cone and rubber lip. Run a carry cord between the grille housing and trigger grip."
    )


def hand_light(color="d74619", baton=False):
    from luminaires import light_point

    grip(
        "R273446", brass if not baton else steel, high=0.144, low=-0.127, clip=not baton
    )
    dark = "22283b"
    for j in range(3):
        cyl((0, 0, -0.117 + 0.007 * j), 0.0198, 0.003, dark, b=0.0004, n=14)
    turned(
        O, [(0.017, 0.103), (0.029, 0.11), (0.029, 0.152), (0.022, 0.16)], dark, n=16
    )
    socket("Switch", (0, -0.029, 0.123))
    disk((0, -0.029, 0.123), 0.012, 0.009, steel, n=12)
    disk((0, -0.033, 0.123), 0.01, 0.008, color, n=11, b=0.002)
    if baton:
        cyl((0, 0, 0.154), 0.045, 0.016, steel, n=16)
        turned(
            O,
            [
                (0.046, 0.156),
                (0.051, 0.164),
                (0.052, 0.181),
                (0.049, 0.189),
                (0.041, 0.197),
            ],
            color,
            20,
        )
        with part("Bulb", (0, 0, 0.196)):
            turned(
                O,
                [
                    (0.04, 0.187),
                    (0.041, 0.211),
                    (0.034, 0.587),
                    (0.032, 0.601),
                    (0.025, 0.615),
                    (0.016, 0.621),
                    (0.009, 0.622),
                ],
                "Eff651d",
                20,
            )
            for i in range(3):
                cyl(
                    (0, 0, 0.258 + i * 0.113),
                    0.0419 - i * 0.00204,
                    0.041,
                    "Lfff2d7",
                    n=20,
                    b=0.003,
                )
            light_point((0, 0, 0.451), 1.834, 0.927, 0, "fc6436")
        cyl((0, 0, 0.594), 0.036, 0.014, color, n=19)
        cyl((0, 0, -0.124), 0.015, 0.014, dark, n=11)
        ring((0, 0, -0.139), 0.013, 0.004, steel, Y, n=12, k=5)
        strap = bez(
            [
                (-0.01, 0.0, -0.136),
                (-0.063, 0.031, -0.205),
                (-0.058, -0.01, -0.291),
                (0.001, -0.018, -0.28),
            ],
            10,
        )
        strap += bez(
            [
                (0.001, -0.018, -0.28),
                (0.05, -0.021, -0.269),
                (0.043, 0.011, -0.196),
                (0.009, 0.0, -0.139),
            ],
            9,
        )[1:]
        flute(strap, 0.0052, weave(dark), 0.0095, right=X, n=8, q=0.691)
        box((0, 0, -0.153), (0.047, 0.022, 0.016), color, 0.005)
    else:
        turned(
            O,
            [
                (0.029, 0.15),
                (0.053, 0.161),
                (0.082, 0.197),
                (0.082, 0.217),
                (0.063, 0.234),
            ],
            color,
            n=22,
        )
        for z in [0.204, 0.364]:
            cyl((0, 0, z), 0.09, 0.016, dark, n=22, b=0.004)
        with part("Bulb", (0, 0, 0.216)):
            turned(
                O,
                [(0.061, 0.217), (0.069, 0.228), (0.069, 0.333), (0.062, 0.357)],
                "Lffa827",
                n=22,
            )
            for i in range(6):
                ring((0, 0, 0.239 + i * 0.019), 0.069, 0.0049, "Eff8b18", Z, n=22, k=6)
            light_point((0, 0, 0.287), 2.843, 1.261, 0, "ffbd5e")
        for j in range(6):
            a = T * j / 6
            cyl((0.081 * cos(a), 0.081 * sin(a), 0.289), 0.0059, 0.159, steel, n=8)
        turned(
            O,
            [
                (0.084, 0.366),
                (0.087, 0.373),
                (0.074, 0.386),
                (0.042, 0.399),
                (0.023, 0.402),
            ],
            color,
            n=23,
        )
        ring((0, 0, 0.414), 0.021, 0.0052, dark, Y, n=17, k=6)
        ring((0, 0, 0.283), 0.082, 0.0049, gun, Z, n=24, k=6)


def handheld_beacon():
    hand_light()
    edit(
        "Put a ribbed amber lamp inside a six-post impact cage, cap it with a hanging eye and socket a warm point light in the lens."
    )


def marshal_baton():
    hand_light("e34c19", True)
    edit(
        "Give the marshal a tapered glowing wand with three milk-glass bands and a switchable orange point light. Sew a wrist strap beneath the steel ferrule."
    )


def local_map():
    """The delivery run from the bakery, across the river to the chapel."""
    grip(weave("297579"), brass, high=0.117, low=-0.109, clip=True)
    dark = "14354b"
    paper = "fff1c5"
    fern = "94b36e"
    margin = "e2b068"
    with ticket(paper, 512, 384) as a:
        for row0 in [
            (2, 2, 38, 31),
            (77, 38, 30, 28),
            (93, 65, 39, 22),
            (24, 68, 34, 29),
            (23, 26, 8, 14),
        ]:
            a.disk(fern, *row0)
        for j in range(8):
            for i in range(6):
                x = 9 + j * 11
                y = 10 + i * 13
                if (
                    0.12 < sin(i * 1.82 + j * 3.1) < 1
                    and abs(x - 50) > 0.09 * (y - 52) ** 2 / 10 + 16
                ):
                    a.rect("dab67f", x, y, 6, 7, 0.86)
        watercourse = [
            (39, -4),
            (50, 16),
            (49, 26),
            (38, 44),
            (40, 51),
            (60, 73),
            (56, 91),
            (64, 103),
        ]
        a.line("4298ad", 14, *watercourse)
        a.line("6dcad2", 12, *watercourse)
        for x, y in [(17, 16), (25, 75), (85, 68), (92, 56), (76, 27), (28, 66)]:
            a.line("276951", 1.17, (x, y), (x, y + 10))
            for j in range(2):
                h = y + 2 + j * 3
                a.fill(
                    "448059",
                    [(x - 3 + j * 0.5, h), (x, h + 6 - j * 0.6), (x + 3 - j * 0.5, h)],
                )
        for x, y, u, v in [(47, 22, 21, 5), (41, 39, 25, 5), (58, 69, 22, 6)]:
            a.rect(dark, x, y, u, v)
        route = [
            (-2, 39),
            (17, 39),
            (33, 39),
            (60, 39),
            (70, 57),
            (70, 69),
            (87, 82),
            (103, 82),
        ]
        for line in [
            [(7, 105), (8, 55), (31, 41), (24, 22), (30, -1)],
            [(82, -5), (93, 18), (96, 48), (71, 57), (30, 57)],
            [(95, 22), (28, 22), (3, 15)],
            [(28, 71), (70, 69), (98, 55)],
            route,
        ]:
            a.line(paper, 3.2, *line)
        a.line("c82e23", 1.81, *route[1:-1])
        for label, x, y, dx, dy in [
            ("MIETTE", 17, 39, 7.4, 10),
            ("CHAPEL", 87, 82, -10.5, 11),
        ]:
            a.disk("c82e23", x, y, 3.36, 4.48)
            a.disk(paper, x, y, 1.52, 2.028)
            a.rect("fff6cc", x + dx, y + dy, 29, 8, 1)
            a.text("8e362b", label, x + dx, y + dy, 25, 5.98, 1.07)
        a.rect(dark, 31, 92, 53, 14)
        a.text(paper, "RIVERTON", 31, 92, 46, 8.74, 1.099)
        a.disk("efe2ae", 89, 12, 7.6, 10)
        a.fill(dark, [(85, 7), (89, 20), (93, 7), (89, 10)])
        a.fill("cb2621", [(89, 20), (93, 7), (89, 10)])
    cyl((0, 0, 0.129), 0.025, 0.038, brass, n=14)
    box((0, 0, 0.153), (0.443, 0.022, 0.026), "ae6c33", 0.006)
    xs = [-0.2, -0.121, -0.043, 0.044, 0.122, 0.2]
    ys = [0.003, -0.016, 0.003, -0.016, 0.003, -0.016]
    # Pleated paper with raised rolls at both edges. Alternating ridges
    # stand clear of the crossbar and are printed in a single pass.
    for j in range(5):
        fraction = j / 5
        p = [
            (xs[l], ys[l], z)
            for l, z in [(j, 0.143), (j + 1, 0.143), (j + 1, 0.461), (j, 0.461)]
        ]
        backp = [(x, y + 0.0029, z) for x, y, z in p]
        illustrated(
            p,
            [(0, 1, 2, 3)],
            [
                (fraction, 0.002),
                (fraction + 0.2, 0.002),
                (fraction + 0.2, 0.998),
                (fraction, 0.998),
            ],
        )
        mesh(backp, [(3, 2, 1, 0)], paper if j % 2 else "e8d4a1")
        for i in [0, 2]:
            mesh([p[i], p[i + 1], backp[i + 1], backp[i]], [(3, 2, 1, 0)], margin)
    for s in sides:
        with at((0.207 * s, -0.004, 0.134)):
            cyl((0, 0, 0.168), 0.026, 0.336, "f0d399", n=18, b=0.001)
            for z in (0.001, 0.336):
                ring((0, 0, z), 0.019, 0.0023, margin, Z, n=16, k=5)
                cyl((0, 0, z), 0.009, 0.003, "926038", n=14)
            for z in (0.032, 0.302):
                cyl((0, 0, z), 0.029, 0.019, "307371", n=18, b=0.002)
                disk((0, -0.028, z), 0.006, 0.005, brass, n=9)
    socket("Route", (0, -0.022, 0.299))


def route_map():
    local_map()
    edit(
        "Draw the river crossings, bakery and chapel on a pleated Riverton map. Keep the red run continuous across the folds and lash the rolled edges to a wooden crossbar."
    )


def wire_loop(c="b63725"):
    # Five balloon wires interleave at the nose. Offset each wire by its
    # own exact height so the loops do not all collapse into one lump.
    grip(gloss(c), brass, high=0.142, low=-0.121, clip=True)
    turned(
        O,
        [(0.017, 0.118), (0.026, 0.124), (0.025, 0.164), (0.019, 0.179)],
        chrome,
        n=18,
    )
    cyl((0, 0, 0.144), 0.0273, 0.011, NIGHT, n=16, b=0.001)
    for j in range(5):
        with at(rot=(0, 0, P * j / 5 + 0.186)):
            high = 0.473 + 0.0069 * j
            first = bez(
                [
                    (-0.012, 0, 0.166),
                    (-0.023, 0, 0.264),
                    (-0.123, 0, high),
                    (0.0, 0, high),
                ],
                14,
            )
            pts = first + [(-v.x, v.y, v.z) for v in reversed(first[:-1])]
            tube(pts, 0.00337, "Hcadbe3", n=7)
    # A tiny wheat inlay on the hand grip is clear above the fist.
    for j in range(3):
        for s in sides:
            ell(
                (s * 0.004, -0.018, 0.087 + j * 0.01),
                (0.0025, 0.0022, 0.0065),
                gilt,
                (0, 0.611 * s, 0),
                n=7,
            )
    stick((0, -0.018, 0.083), (0, -0.018, 0.106), 0.0016, gilt, n=6)


def baking_whisk():
    wire_loop()
    edit(
        "Bend five individual wires around a hollow balloon and stagger their top crossings. Fit a polished socket, wheat inlay and hanging eye to the lacquered handle."
    )


def tea_pot(col="158b91", lid="fff1cf", edge="1d3344"):
    grip("R2d2931", brass, high=0.137, low=-0.131)
    with at((0, -0.312, -0.039)):
        for s in sides:
            z = 0.156 if s > 0 else -0.073
            path = [
                (0, 0.313, z),
                (0, 0.269, z + 0.012 * s),
                (0, 0.219, z + 0.009 * s),
                (0, 0.184, z - 0.012 * s),
                (0, 0.151, z - 0.059 * s),
                (0, 0.137, z - 0.069 * s),
            ]
            flute(path, 0.017, edge, 0.012, n=10, q=0.637)
            stick(path[-2], path[-1], 0.023, brass, n=12)
        turns = [
            (0.109, -0.134),
            (0.134, -0.127),
            (0.163, -0.102),
            (0.178, -0.076),
            (0.185, -0.022),
            (0.18, 0.023),
            (0.168, 0.06),
            (0.139, 0.092),
            (0.111, 0.113),
            (0.107, 0.129),
            (0.098, 0.13),
            (0.097, 0.116),
            (0.101, 0.105),
            (0.147, 0.066),
            (0.166, 0.018),
            (0.169, -0.047),
            (0.146, -0.089),
            (0.126, -0.106),
            (0.089, -0.111),
        ]
        turned(
            O,
            turns,
            gloss(col),
            n=32,
            shade=lambda a, r, z, j: tint(
                gloss(col), edge, 0.721 if j >= 10 else 0.176 * max(0, -z / 0.148)
            ),
        )
        ring((0, 0, 0.124), 0.105, 0.0055, gloss(edge), Z, n=32, k=7)
        cyl((0, 0, -0.133), 0.131, 0.018, edge, b=0.006, n=30)
        for z, r, h in [(-0.043, 0.184, 0.003), (-0.061, 0.18, 0.0025)]:
            ring((0, 0, z), r, h, lid, Z, n=36, k=6)
        # A slip-trimmed, hollow pouring spout.
        rings = [
            (0.073, -0.131, -0.019, 1.33),
            (0.064, -0.189, 0.002, 1.024),
            (0.05, -0.227, 0.044, 0.68),
            (0.038, -0.25, 0.083, 0.536),
            (0.033, -0.272, 0.117, 0.638),
            (0.04, -0.288, 0.134, 0.671),
        ]

        def loop(r, y, z, a):
            return [
                (r * cos(b), y + r * sin(b) * cos(a), z + r * sin(b) * sin(a))
                for b in np.arange(18) * T / 18
            ]

        skin(
            [loop(*row) for row in rings]
            + [loop(r - 0.008, y, z, a) for r, y, z, a in reversed(rings)],
            gloss(col),
            closed=True,
        )
        tube(loop(*rings[-1]), 0.006, edge, n=7, loop=True)
        with at((0, -0.274, 0.116), (0.641, 0, 0)):
            cyl((0, 0, -0.008), 0.032, 0.007, edge, n=16, b=0.002)
        for s in sides:
            beam(
                (s * 0.049, 0.122, 0.075),
                (s * 0.049, 0.149, 0.149),
                (0.019, 0.019),
                brass,
                0.003,
            )
            cyl((s * 0.049, 0.15, 0.151), 0.014, 0.026, edge, X, b=0.002, n=12)
        cyl((0, 0.15, 0.151), 0.006, 0.141, steel, X, n=11, b=0.001)
        with part("Lid", (0, 0.15, 0.151)):
            oblique("Lid", X, [-88, 0])
            with at((0, 0.15, 0.151), axes(X)):
                turned(
                    O,
                    [
                        (0.0075, -0.031),
                        (0.015, -0.031),
                        (0.015, 0.031),
                        (0.0075, 0.031),
                    ],
                    brass,
                    n=13,
                    closed=True,
                )
            box((0, 0.108, 0.165), (0.051, 0.082, 0.012), brass, 0.003)
            turned(
                O,
                [
                    (0.092, 0.134),
                    (0.11, 0.134),
                    (0.115, 0.141),
                    (0.109, 0.15),
                    (0.077, 0.165),
                    (0.043, 0.172),
                    (0.018, 0.173),
                ],
                gloss(lid),
                n=28,
            )
            ring((0, 0, 0.145), 0.112, 0.0043, brass, Z, n=27, k=6)
            turned(
                O,
                [
                    (0.023, 0.169),
                    (0.027, 0.174),
                    (0.022, 0.181),
                    (0.021, 0.19),
                    (0.04, 0.208),
                    (0.038, 0.216),
                    (0.032, 0.22),
                ],
                gloss(edge),
                n=16,
            )
            cyl((0, 0, 0.22), 0.017, 0.006, brass, n=14)
            for x in [-0.008, 0.008]:
                disk((x, -0.075, 0.164), 0.004, 0.004, edge, Z, n=10, b=0.001)


def enamel_kettle():
    tea_pot()
    note(clearance=["Lid"])
    edit(
        "Reprofile the teal kettle with a rolled spout and hollow interior. Rivet a stay to each end of the rear handle and hinge the ivory lid beneath its turned knob."
    )


def wrench(c="296b7d"):
    """A short combination spanner sized for the mechanic's hand."""
    grip("R" + c, steel, 0.118, -0.123)
    beam((0, 0, -0.108), (0, 0, -0.178), (0.032, 0.017), chrome, 0.004)
    with at((0, 0, -0.221), axes(F)):
        cutout(
            oval(0, 0, 0.056, n=18),
            [
                [
                    (
                        (0.033 if j % 2 else 0.039) * cos(T * j / 24),
                        (0.033 if j % 2 else 0.039) * sin(T * j / 24),
                    )
                    for j in range(24)
                ]
            ],
            0.023,
            "Hbfced3",
        )
    box((0, 0, 0.172), (0.036, 0.017, 0.154), steel, 0.006)
    box((0, -0.009, 0.177), (0.016, 0.005, 0.099), gun, 0.002)
    with at((0, 0, 0.281), (0.0, -0.251, 0.0)):
        outline = [
            (-0.077, 0.013),
            (-0.057, 0.048),
            (-0.037, 0.062),
            (-0.036, -0.007),
            (0.001, -0.029),
            (0.036, -0.007),
            (0.037, 0.062),
            (0.064, 0.047),
            (0.078, 0.01),
            (0.071, -0.029),
            (0.043, -0.061),
            (0.0, -0.074),
            (-0.047, -0.058),
            (-0.071, -0.029),
        ]
        poly(round_loop(outline, 0.008, 3), 0, 0.028, "Hc4d1d5", F)
        disk((0, -0.013, -0.048), 0.012, 0.005, gun, n=9, b=0.001)


def club_hammer(c="c6492e"):
    grip("R372d32", steel, 0.132, -0.118, clip=True)
    cyl((0, 0, 0.193), 0.019, 0.177, board("ce7934"), n=12)
    box((0, 0, 0.287), (0.213, 0.082, 0.089), gun, 0.017, k=2)
    for s in sides:
        cyl((s * 0.111, 0, 0.287), 0.052, 0.051, iron, X, b=0.006, n=11)
        cyl((s * 0.137, 0, 0.287), 0.048, 0.009, chrome, X, b=0.003, n=11)
    box((0, 0, 0.328), (0.048, 0.039, 0.018), board("b76128"), 0.007)
    box((0, 0, 0.238), (0.079, 0.041, 0.023), c, 0.005)


def express(paper="ffeacc", wax="b42f35", magic=False):
    """Folded envelope, with grip behind the bundle hidden in front view."""
    grip("7c4931", brass, 0.103, -0.103)
    with at((0, -0.121, 0)):
        for s in sides:
            box((0, 0.081, 0.092 * s), (0.034, 0.105, 0.015), "834329", 0.005)
        for j in range(3):
            box(
                (0.014 * sin(4 * j), 0.022 - 0.009 * j, 0.005 * (j - 1)),
                (0.331, 0.212 * 0.057, 0.223),
                tint(paper, "ce7841", 0.274 * (3 - j)),
                0.004,
                rot=(0, 0.055 * cos(3 * j), 0),
            )
        with ticket(paper, 288, 208) as a:
            for i in range(12):
                x = i * 9
                for y in [2, 98]:
                    a.line(
                        wax if i % 2 == 0 else "257895",
                        2.1,
                        (x - 1, y - 2),
                        (x + 1, y + 2),
                    )
            a.line("a46649", 0.51, (0, 3), (44, 54), (56, 54), (99, 3))
            a.fill("c7966a", [(0, 98), (99, 98), (51, 34), (46, 34)])
            a.fill("fff3db", [(0, 98), (99, 98), (51, 36), (46, 36)])
            a.text(wax, "INVITE" if magic else "EXPRESS", 50, 83, 32, 7, 1.321)
        plate((0, -0.004, 0), 0.33, 0.223, 0.011, 0.005, paper, bevel=0.0016)
        disk((0, -0.013, -0.014), 0.038, 0.012, wax, n=18, b=0.004)
        ring((0, -0.02, -0.014), 0.028, 0.0038, tint(wax, ivory, 0.251), F, n=16, k=6)
        if magic:
            poly(
                [
                    (
                        0.022 * cos(j * P / 5 + P / 2) * (0.42 if j % 2 else 1),
                        -0.014
                        + 0.022 * sin(j * P / 5 + P / 2) * (0.42 if j % 2 else 1),
                    )
                    for j in range(10)
                ],
                0.021,
                0.004,
                gilt,
                F,
            )
        else:
            box((0, -0.022, -0.014), (0.031, 0.005, 0.02), PARCHMENT, 0.002)
            tube(
                [
                    (-0.014, -0.025, -0.006),
                    (0, -0.025, -0.017),
                    (0.014, -0.025, -0.006),
                ],
                0.0015,
                wax,
                n=6,
            )


def bridal_veil():
    """A low circlet. Hair shows through its open crown. The comb at
    the nape carries two overlapping lengths of ruffled tulle.
    """
    pale = "fff6e4"
    with at((0, 0, 0.005), (0.163, 0.034, 0.055)):
        cord(0.218, 0, 0.013, weave("fff3da"), bias=0.002)
        cord(0.215, 0.014, 0.009, "ffdfbf", bias=0.003)
        for j in range(19):
            a = T * j / 19 + 0.177
            ell(orbit(a, 0.223, 0.014), 0.015, gloss("fff2ce"), n=9)
        for j in range(7):
            a = -P / 2 + 0.294 * (j - 2)
            p = orbit(a, 0.22, 0.007 + 0.012 * cos(j * 3))
            if j in (3, 4):
                rosebud(
                    p,
                    "ed7d89" if j == 3 else "fff5e5",
                    rot=(1.13, 0, a + P / 2),
                    r=0.049 if j == 4 else 0.042,
                )
            else:
                blossom(
                    p,
                    0.035,
                    pale if j % 2 == 0 else "f6a7a1",
                    "eca22a",
                    rot=(-0.292, 0, a + P / 2),
                    petals=7,
                )
            with at(p, (0, 0.11, a + P / 2)):
                leaf_pin((0, 0.011, 0.003), (0.047, -0.007, 0.052), 0.017, "409462")
    box((0, 0.198, 0.044), (0.157, 0.043, 0.05), "dfb068", 0.012)
    with part("Veil", (0, 0.203, 0.056)):
        for layer0 in [0, 1]:
            grids = []
            n = 42
            for k in range(12):
                t = k / 11
                span = 0.057 + (0.192 - 0.023 * layer0) * sin(t * P * 0.557) ** 0.731
                row = []
                for j in range(n + 1):
                    u = 2 * j / n - 1
                    flare = 0.011 * cos(7 * P * u + 0.329 * t) + 0.008 * sin(4 * P * u)
                    y = (
                        0.196
                        + 0.172 * sin(P * (t**0.757) * 0.615)
                        - u * u * 0.068 * t
                        + 0.041 * t * layer0
                        + t * flare
                    )
                    z = (
                        0.072
                        - t * (0.533 - 0.149 * layer0)
                        + 0.048 * t * u * u
                        + 0.021 * cos(7 * P * u) * t * t
                    )
                    row.append((span * u, y, z))
                grids.append(row)
            surface(
                grids,
                weave("fff3dd" if layer0 else "eedbd2"),
                back=weave("f2cebe"),
                thickness=0.003,
            )
            tube(grids[-1], 0.0064, weave("ea9697" if not layer0 else pale), n=6)
            for r in [0, -1]:
                tube([p[r] for p in grids], 0.0047, gloss(SAIL_J), n=6)
            for p in grids[-1][3::6]:
                ell((p[0], p[1] + 0.003, p[2]), 0.011, gloss("fff1cb"), n=9)


SAIL_J = "fff2d7"


def pie_stand():
    """Fresh lattice cherry tart on the patisserie's pedestal."""
    grip("f4dbb5", brass, 0.109, -0.106)
    cyl((0, 0, 0.106), 0.057, 0.035, gloss("fee3cc"), r2=0.132, n=32)
    cyl((0, 0, 0.127), 0.181, 0.017, gloss("fff2cc"), n=34, b=0.006)
    ring((0, 0, 0.132), 0.177, 0.0047, "d2756c", Z, n=35, k=6)
    turned(
        (0, 0, 0.136),
        [
            (0.071, 0),
            (0.119, 0.002),
            (0.156, 0.043),
            (0.163, 0.056),
            (0.151, 0.063),
            (0.136, 0.05),
            (0.121, 0.017),
        ],
        "b75e28",
        n=48,
        warp=lambda a, r, z, j: orbit(
            a, r + (0.004 if j in (2, 3, 4) else 0) * sin(16 * a), z, 1
        ),
    )
    cyl((0, 0, 0.181), 0.139, 0.022, gloss("ab2241"), n=31, b=0.007)
    for j in range(12):
        p = orbit(j * T / 12, 0.103, 0.191, 1)
        ell(p, (0.027, 0.024, 0.012), gloss("c32736" if j % 2 else "8a1c39"), n=9, m=5)
    with at((0, 0, 0.202), rot=(0, 0, 0.344)):
        for a in [0, P / 2]:
            with at(rot=(0, 0, a)):
                for j in range(-2, 3):
                    x = j * 0.046
                    y = sqrt(0.15**2 - x**2)
                    path = [
                        (
                            x,
                            y * t,
                            0.006 * (1 - t * t)
                            + 0.004 * sin(t * y * P / 0.046 + P * j + 2 * a + P / 2),
                        )
                        for t in np.linspace(-1, 1, 19)
                    ]
                    strip(path, 0.023, 0.009, "ffc66c" if j % 2 else "f3ac4a")
    turned(
        (0, 0, 0.21),
        [
            (0.133, -0.012),
            (0.161, -0.02),
            (0.164, -0.009),
            (0.161, 0.004),
            (0.152, 0.008),
            (0.134, 0.006),
        ],
        "e79741",
        n=64,
        closed=True,
        warp=lambda a, r, z, j: orbit(
            a, r + 0.004 * cos(16 * a), z + 0.004 * sin(16 * a), 1
        ),
    )
    for s in sides:
        p = (0.024 * s, 0, 0.238)
        ell(p, 0.027, gloss("ca252e"), n=11)
        brush(
            [p, (0.027 * s, 0.015, 0.29), (0.01, 0, 0.316)],
            0.0047,
            "497137",
            n=6,
            tips=(0.764, 0.656),
        )
    leaf_pin((0.009, 0.0, 0.304), (-0.047, -0.007, 0.313), 0.019, "468346")


def patisserie_kettle():
    with at(rot=(0, 0, 0.752)):
        tea_pot("bd3326", "ffe0a2", "242d43")


def tricolore():
    grip("dd9c47", "f8e9bb", high=0.112, low=-0.091)
    cyl((0, 0, -0.125), 0.006, 0.092, "c07e32", r2=0.0175, n=13, b=0.001)
    cone = [
        (0.017, 0.083),
        (0.022, 0.108),
        (0.05, 0.129),
        (0.095, 0.218),
        (0.098, 0.235),
        (0.081, 0.233),
    ]
    turned(O, cone, "c7792e", n=30)
    for s in sides:
        for j in range(13):
            path = []
            for k in range(8):
                t = k / 7
                angle = j * T / 13 + 0.83 * t * s
                path.append(orbit(angle, 0.045 + t * 0.052, 0.12 + 0.1 * t, 1))
            tube(path, 0.0037, "ecae50", n=5)
    ring((0, 0, 0.23), 0.096, 0.007, "edb55b", Z, n=28, k=7)
    for i, (p, r, c) in enumerate(
        [
            ((0.044, 0.009, 0.261), 0.088, "f5e6a1"),
            ((-0.046, -0.018, 0.253), 0.084, "9fc67b"),
            ((0.011, 0.005, 0.358), 0.098, "ed7887"),
        ]
    ):
        with at(p, rot=(i * 0.113, 0.192 * i, 0.17), scale=r):
            oval_form(
                O,
                (1.0, 1.0, 0.903),
                c,
                n=18,
                m=10,
                warp=lambda v: v
                * (
                    1
                    - 0.044
                    * cos(v.x * 9 + v.y * 6 + 0.132 * i)
                    * cos(v.z * 8 - v.y * 12)
                ),
                shade=lambda v: tint(c, "fff3c9", 0.204 * max(0, v.z + 0.7 * v.x)),
            )
            for j in range(7):
                a = j * T / 7
                oval_form(orbit(a, 0.769, -0.451, 1), (0.29, 0.25, 0.306), c, n=8, m=4)
    with at((-0.028, 0.002, 0.449)):
        ell(O, (0.032, 0.034, 0.031), gloss("b71728"), n=13)
        brush(
            [(0, 0, 0.017), (-0.01, 0.0, 0.062), (0.018, -0.009, 0.084)],
            0.004,
            "415327",
            tips=(0.893, 0.533),
        )
    with at((0.084, 0.009, 0.407), (0.072, 0.403, 0)):
        cyl(O, 0.015, 0.194, "e4a454", n=12, b=0.003)
        tube(
            [
                orbit(a, 0.014, -0.091 + 0.182 * a / (T * 3), 1)
                for a in np.arange(46) * T * 3 / 45
            ],
            0.004,
            "fff5c4",
            n=6,
        )
        cyl((0, 0, 0.096), 0.009, 0.003, "89432c", n=9)


def dinner_bell():
    grip("763b25", brass, 0.121, -0.109)
    turned(
        (0, 0, -0.098),
        [
            (0.019, 0.013),
            (0.032, 0.0),
            (0.054, -0.011),
            (0.079, -0.021),
            (0.091, -0.045),
            (0.096, -0.084),
            (0.106, -0.112),
            (0.129, -0.139),
            (0.147, -0.151),
            (0.149, -0.161),
            (0.142, -0.167),
            (0.128, -0.167),
            (0.12, -0.153),
            (0.096, -0.126),
            (0.084, -0.093),
            (0.081, -0.051),
            (0.068, -0.03),
            (0.022, -0.021),
        ],
        "Mdf9226",
        n=30,
        shade=lambda a, r, z, i: tint(
            "eeb044", "67371c", 0.68 * (i > 10) + 0.141 * cos(a * 2 + 0.21)
        ),
    )
    for z, r in [(-0.166, 0.094), (-0.191, 0.098), (-0.252, 0.148)]:
        ring((0, 0, z), r, 0.0058, gilt, Z, n=28, k=6)
    disk((0, -0.096, -0.191), 0.034, 0.009, gloss("313953"), n=18, b=0.003)
    poly(
        [
            (
                0.027 * cos(j * P / 5 + P / 2) * (0.39 if j % 2 else 1),
                -0.191 + 0.027 * sin(j * P / 5 + P / 2) * (0.39 if j % 2 else 1),
            )
            for j in range(10)
        ],
        0.101,
        0.005,
        gilt,
        F,
    )
    ell((0, 0, 0.126), (0.035, 0.035, 0.042), "683120", n=13)
    ring((0, 0, 0.164), 0.021, 0.0057, brass, Y, n=14, k=6)
    # Leave the pin joint open inside the bell. Avoid collision at both stops.
    for s in sides:
        box((s * 0.024, 0, -0.136), (0.011, 0.035, 0.049), gun, 0.003)
    cyl((0, 0, -0.146), 0.006, 0.061, brass, X, b=0.001, n=9)
    with limb("Clapper", (0, 0, -0.146), "x", [-37.6, 37.6]):
        with at((0, 0, -0.146), axes(X)):
            turned(
                O,
                [(0.008, -0.014), (0.015, -0.014), (0.015, 0.014), (0.008, 0.014)],
                gun,
                n=12,
                closed=True,
            )
        cyl((0, 0, -0.213), 0.007, 0.114, gun, n=10)
        ell((0, 0, -0.27), 0.024, gun, n=13)
        ring((0, 0, -0.269), 0.024, 0.0028, gilt, Z, n=16, k=5)


def orchard_apple(p, r, color, turn, lean):
    """A shallow dimple on each side of the stem and a turned-up leaf."""
    with at(p, (lean, -0.085, turn), r):
        turned(
            O,
            [
                (0.156, -0.714),
                (0.491, -0.87),
                (0.736, -0.652),
                (0.954, -0.272),
                (0.997, 0.225),
                (0.882, 0.579),
                (0.638, 0.783),
                (0.331, 0.749),
                (0.128, 0.618),
            ],
            color,
            n=16,
            warp=lambda a, r, z, j: orbit(
                a, r * (1 + 0.035 * sin(5 * a)), z + 0.046 * cos(5 * a) * abs(z), 1
            ),
            shade=lambda a, r, z, j: tint(
                color, "ffe16c", min(1, max(0, 0.171 + 0.153 * sin(a) + 0.109 * z))
            ),
        )
        stick((0, 0, 0.573), (0.084, 0.107, 1.042), 0.069, "552e24", 0.049, n=7)
        with at((0.072, 0.081, 0.915), (0.739, -0.15, 0)):
            leaf_pin(O, (0.629, 0.0, 0.123), 0.211, "376739")


def fruit_tray(total):
    """Twin grip centres are calculated from the two posed arms."""
    half = total - 0.092
    assert half > 0.161
    depth = 0.165
    for s in sides:
        with at((s * total, 0, 0)):
            grip("643225", brass, 0.11, -0.11)
            for z in [-0.096, 0.096]:
                beam((0, 0, z), (-s * 0.136, 0, z), (0.021, 0.024), brass, 0.005)
        box((s * half, 0, 0), (0.017, depth * 2, 0.232), board("ab5d2c"), 0.004)
        for j in range(3):
            box(
                (0, s * depth, -0.077 + 0.075 * j),
                (half * 2 + 0.023, 0.018, 0.069),
                board(["eaa861", "cc8045", "df8a44"][j]),
                0.005,
            )
            for t in sides:
                disk((t * half, 0.176 * s, -0.077 + 0.075 * j), 0.006, 0.005, gun, n=8)
        for t in sides:
            box(
                (s * (half - 0.011), t * (depth - 0.011), 0.0),
                (0.023, 0.023, 0.241),
                board("9f4f23"),
                0.004,
            )
    box((0, 0, -0.096), (2 * half, depth * 2, 0.024), board("b87544"), 0.006)
    with at((0, -0.177, -0.001)):
        flat_panel(O, 0.234, 0.117, 0.013, 0.022, "2e5544", n=4)
        with ticket("fff3c4", 192, 88) as a:
            a.text("194235", "PIPPIN", 50, 51, 86, 46, 1.38, arch=5)
            a.line("b23e23", 2, (24, 15), (76, 15))
        plate((0, -0.008, 0.001), 0.214, 0.095, 0.007, 0.013, "fff3c4", bevel=0.002)
    col = ["b42229", "77a52e", "d63121", "8ea632", "b81a28"]
    for i, y in enumerate((-0.087, 0.055)):
        for j in range(3):
            orchard_apple(
                ((j - 1) * 0.128, y, 0.117 + 0.007 * sin(3.438 * j + i)),
                0.073,
                col[(j + 3 * i) % 5],
                j * 2.56 + i * 0.627,
                0.212 * cos(3.871 * j),
            )
    for j in range(2):
        orchard_apple(
            (0.123 * (j - 0.5), -0.017, 0.204),
            0.072,
            col[1 if j else 0],
            j * 4.23 - 0.641,
            0.072,
        )


def returns():
    """A paper-wrapped stack of library books with one title visible."""
    back_grip("503527", 0.112)
    box((0, -0.151, 0), (0.277, 0.079, 0.316), board("bc773c"), 0.015)
    for j, (col, y) in enumerate([("284356", -0.193), ("93303b", -0.232)]):
        with at((0.0, y, -0.011), (0.0, 0.033 * j, 0)):
            box(O, (0.232, 0.039, 0.307), "ebd4a4", 0.008)
            box((-0.124, 0, 0.0), (0.034, 0.051, 0.318), col, 0.009)
            for s in sides:
                flat_panel((0, 0.021 * s, 0.0), 0.263, 0.319, 0.009, 0.012, col, n=3)
                box((-0.126, 0, 0.111 * s), (0.037, 0.054, 0.015), brass, 0.003)
    with ticket("78223a", 240, 288) as a:
        a.line("ffc353", 1.4, (6, 6), (6, 94), (93, 94), (93, 6), loop=True)
        a.text("fff3ce", "ALPINE", 50, 78, 71, 13, 1.174, arch=4)
        a.text("fff3ce", "TALES", 50, 57, 64, 17, 1.71)
        a.fill("e69347", [(12, 14), (42, 42), (56, 27), (65, 35), (86, 14)])
        a.fill("fff5de", [(33, 34), (42, 42), (51, 32), (45, 34), (41, 31), (37, 35)])
        a.disk("fff3c7", 69, 41, 4, 3)
    plate((0.016, -0.259, -0.009), 0.223, 0.305, 0.009, 0.009, "a63a37")
    for s in sides:
        box((s * 0.135, -0.201, -0.082), (0.004, 0.124, 0.029), weave("c49357"), 0.001)
        box((0.007, -0.201, s * 0.162), (0.011, 0.105, 0.02), weave("cab585"), 0.004)
    box((-0.013, -0.266, -0.081), (0.278, 0.01, 0.027), weave("c49157"), 0.003)
    disk((0, -0.274, -0.084), 0.028, 0.013, gilt, b=0.003, n=15)
    cyl((0, -0.28, -0.084), 0.018, 0.006, "b8232b", Y, n=12)


def mackerel():
    grip("5e4231", brass, 0.112, -0.102)
    cyl((0, 0, -0.106), 0.012, 0.043, gun, n=11)
    landed_fish()


def landed_fish():
    from tidepool import sail

    cyl((0, 0, -0.156), 0.006, 0.087, gun, Y, n=10)
    for s in sides:
        cyl((0, 0.032 * s, -0.156), 0.015, 0.01, brass, Y, n=12)
        beam((0, 0, -0.12), (0, s * 0.029, -0.144), (0.009, 0.012), brass, 0.003)
    # The hollow eye rides on the pin. Two brass hangers pass each
    # side of the fins to capture the narrow part of the tail.
    with part("Catch", (0, 0, -0.156)), at((0, 0, -0.156)):
        oblique("Catch", Y, [-18, 18])
        turned(
            O,
            [(0.0075, -0.018), (0.013, -0.018), (0.013, 0.018), (0.0075, 0.018)],
            gun,
            n=14,
            rot=axes(Y),
            closed=True,
        )
        for s in sides:
            tube(
                [
                    (0, 0.013 * s, -0.011),
                    (0, 0.019 * s, -0.026),
                    (0, 0.025 * s, -0.101),
                    (0, 0.015 * s, -0.138),
                ],
                0.0051,
                brass,
                n=8,
            )
        with at((0, 0, -0.14)):
            catch_body(sail)


def catch_body(sail):
    sea = "256b7b"
    silver = "ceebda"
    body = [
        (-0.428, 0.015, 0.018, 0.0, -0.029),
        (-0.408, 0.042, 0.036, 0.0, -0.018),
        (-0.36, 0.065, 0.06, 0.0, -0.007),
        (-0.32, 0.072, 0.068, 0, 0.0),
        (-0.243, 0.079, 0.07, 0, 0.006),
        (-0.159, 0.063, 0.054, 0, 0.006),
        (-0.088, 0.036, 0.034, 0, 0.0),
        (-0.023, 0.019, 0.022, 0, 0),
        (0.014, 0.021, 0.018),
    ]
    sections(
        body,
        "M387284",
        n=22,
        shade=lambda p, i, a: tint(silver, sea, 0.49 + 0.816 * cos(a)),
    )
    dark = "215365"
    for j in range(5):
        z = -0.294 + 0.044 * j
        w = 0.072 - 0.006 * j
        brush(
            [
                (0.021, -w * 0.701, z),
                (0.057, -w * 0.724, z + 0.006),
                (0.083 - 0.009 * j, -0.007, z + 0.031),
            ],
            0.0091,
            dark,
            n=6,
        )
        brush(
            [
                (0.021, w * 0.701, z),
                (0.057, w * 0.724, z + 0.006),
                (0.083 - 0.009 * j, 0.007, z + 0.031),
            ],
            0.0091,
            dark,
            n=6,
        )
    for s in sides:
        with at(scale=(1, s, 1)):
            disk((0.0, 0.053, -0.362), 0.022, 0.009, "fcb852", n=14, b=0.003)
            disk((0.0, 0.059, -0.362), 0.017, 0.006, "J24243b", n=13)
            ell((-0.006, 0.064, -0.365), 0.004, SAIL_J, n=9, m=5)
            sail(
                [
                    (-0.021, 0.059, -0.288),
                    (-0.044, 0.096, -0.263),
                    (-0.094, 0.086, -0.211),
                ],
                [
                    (-0.018, 0.057, -0.251),
                    (-0.031, 0.088, -0.236),
                    (-0.088, 0.084, -0.207),
                ],
                "71adae",
                dark,
                0.005,
                rays=3,
                vein="7dbdb6",
                n=9,
            )
    for t in sides:
        with at(scale=(t, 1, 1)):
            sail(
                [(0.013, 0.0, 0.018), (0.019, 0, 0.073), (0.071, 0.0, 0.117)],
                [(0.011, 0.0, 0.032), (0.049, 0.0, 0.066), (0.077, 0.0, 0.108)],
                "6cb9af",
                dark,
                0.006,
                rays=3,
                vein="8cc2b1",
                n=8,
            )
    sail(
        [(0.064, 0, -0.301), (0.131, 0, -0.249), (0.112, 0, -0.178)],
        [(0.064, 0.0, -0.217), (0.048, 0, -0.18), (0.096, 0, -0.171)],
        "4f9c9b",
        dark,
        0.006,
        rays=4,
        vein="90bba1",
        n=10,
    )
    cyl(O, 0.027, 0.023, brass, n=12, b=0.003)


def snare_stick():
    grip("87502e", brass, 0.106, -0.11)
    turned(
        O,
        [
            (0.018, 0.082),
            (0.019, 0.108),
            (0.012, 0.137),
            (0.009, 0.247),
            (0.012, 0.288),
        ],
        "c6873d",
        n=12,
    )
    cyl((0, 0, 0.265), 0.014, 0.023, brass, n=11, b=0.003)
    ell((0, 0, 0.305), 0.033, "f5e8cf", n=14, m=8)
    ring((0, 0, 0.305), 0.032, 0.0026, "d8bd9a", Z, n=13, k=5)


def drum():
    with part("Snare", (0, -0.455, 0.797)), at((0, -0.455, 0.797)):
        # Wooden staves, two skins, fourteen separate tension lugs and
        # contrasting diagonal rope. Both beaters strike the head inside the rim.
        maroon = "9c2933"
        gold = "Mecae38"
        cyl(O, 0.202, 0.214, maroon, n=28, b=0.004)
        for s in sides:
            cyl((0, 0, s * 0.11), 0.206, 0.016, SAIL_J, n=30, b=0.003)
            turned(
                O,
                [
                    (0.198, s * 0.081),
                    (0.219, s * 0.081),
                    (0.22, s * 0.122),
                    (0.215, s * 0.127),
                    (0.2, s * 0.126),
                    (0.199, s * 0.118),
                ][::s],
                gold,
                n=28,
                closed=True,
            )
            cyl((0, 0, s * 0.088), 0.221, 0.009, "e59327", n=30, b=0.002)
            ring((0, 0, 0.103 * s), 0.219, 0.004, "fde984", Z, n=28, k=6)
        points = []
        for j in range(14):
            t = T * j / 14
            z = 0.091 * (-1 if j % 2 else 1)
            with at(rot=(0, 0, t)):
                cyl((0.218, 0, z), 0.016, 0.053, "ffe9af", n=10, b=0.003)
                cyl((0.218, 0, z * 1.271), 0.011, 0.027, brass, n=6, b=0.002)
            points.append((0.218 * cos(t), 0.218 * sin(t), z))
        tube(points, 0.008, "fff0b9", n=6, loop=True)
        for s in sides:
            strip(
                [
                    (0.122 * s, 0.167, 0.07),
                    (0.126 * s, 0.225, 0.193),
                    (0.142 * s, 0.32, 0.3),
                    (0.148 * s, 0.373, 0.371),
                    (0.144 * s, 0.469, 0.382),
                ],
                0.042,
                0.016,
                "edd4a3",
            )
            box((0.122 * s, 0.183, 0.087), (0.053, 0.034, 0.058), "Mbc7522", 0.008)
            beam(
                (0.139 * s, 0.16, -0.041),
                (0.091 * s, 0.312, -0.036),
                (0.04, 0.022),
                "Mbc7522",
                0.005,
            )
        disk((0, -0.207, 0.0), 0.052, 0.02, "263d52", n=22, b=0.004)
        star((0, -0.222, 0), 0.046, gold, 0.017)
        socket("Batter", (0, 0, 0.118))
    note(drumstroke=4.36)


def cascade(o):
    from gestures import positions, twist

    ls, _, _, left = positions(-1, o, "toss")
    rs, _, _, right = positions(1, o, "show")
    left += V((0.041, -0.018, 0.123))
    right += V((-0.036, -0.019, 0.122))
    rotations = [0.563, -0.498]
    dwell = 0.181
    lift = V((0, 0, 1.074))
    targets = [left, right]
    origins = [ls, rs]

    def arc(t):
        i = int(t)
        u = t - i
        split = min(u / dwell, 1)
        v = max(0, (u - dwell) / (1 - dwell))
        theta = rotations[i] * split * split * (3 - 2 * split)
        start = origins[i] + twist(theta) @ (targets[i] - origins[i])
        return start.lerp(targets[1 - i], v) + lift * 4 * v * (1 - v)

    data = {
        "palms": [world_point(t) for t in targets],
        "turns": rotations,
        "dwell": dwell,
        "lift": world_point(lift),
    }
    with part("Cascade"):
        for i, c in enumerate(["d43a35", "35b5b4", "ffb425"]):
            p = arc(i * 2 / 3)
            with part("Ball" + str(i), p), at(p, rot=(0.2 + i, 0.711 + 0.392 * i, 0)):
                oval_form(O, (0.074, 0.074, 0.074), gloss(c), n=18, m=10)
                for t in [-0.019, 0.019]:
                    ring((0, 0, t), 0.0715, 0.004, "fff1ce", Z, n=18, k=6)
                for s in sides:
                    disk((0, 0, 0.069 * s), 0.029, 0.017, brass, Z, n=14, b=0.004)
                    star((0, 0, 0.079 * s), 0.024, c, 0.008, axis=Z)
    note(paired_item="Cascade", cascade=data)
