"""Road works. Keep openings open in both the render and the surface data."""

from wayside import *
from junctions import apron
from signwriting import enamel

amber = "ed8b26"
drainpipe = "32799b"


def caution_light(p, r=0.154):
    with at(p, scale=r):
        cyl((0, 0, 0.082), 0.974, 0.211, gunmetal, n=14)
        cyl((0, 0, 0.284), 0.837, 0.242, amber, n=14)
        turned(
            O,
            [
                (0.741, 0.391),
                (0.766, 0.614),
                (0.633, 1.663),
                (0.499, 1.847),
                (0.126, 1.917),
            ],
            "Lffad26",
            n=12,
        )
        for h in (0.541, 0.749, 1.021):
            ring((0, 0, h), 0.795 - h * 0.101, 0.053, "ffe194", n=14, k=6)
        for s in sides:
            bolt((0.779 * s, 0, 0.184), 0.136, Z)


def candy_board(p, w, c=red_paint):
    with at(p):
        box(O, (w, 0.097, 0.412), rimwhite, 0.014)
        for s in sides:
            with at(rot=(0, 0, P if s == 1 else 0)):
                for x in row(8, w / 8):
                    with at((x, -0.049, 0)):
                        poly(
                            [
                                (-0.202, -0.192),
                                (0.044, -0.192),
                                (0.202, 0.192),
                                (-0.044, 0.192),
                            ],
                            0,
                            0.011,
                            c,
                            F,
                        )
            for x in (-1.739, 1.739):
                bolt((x, 0.062 * s, 0), 0.049, Y, gunmetal)


def blockade():
    edit(
        "Rebuilt the road closure as two boxed A-frames with wide bolted feet and over-centre spreaders. Split each diagonal retroreflective stripe at the edges of the boards, then wired a ribbed amber beacon to each end."
    )
    with at(rot=(0, 0, -P / 2)):
        barrier(4.46, width=1.209, height=1.837)
    for s in sides:
        x = 1.739 * s
        with at((x, 0, 0)):
            box((0, 0, 0.093), (0.367, 1.309, 0.186), gunmetal, 0.038)
            for q in sides:
                beam(
                    (0, 0.49 * q, 0.111),
                    (0, 0, 1.729),
                    (0.193, 0.141),
                    fleck("Bae6635"),
                    0.014,
                )
                box((0, q * 0.493, 0.157), (0.279, 0.267, 0.172), red_paint, 0.022)
                bolt((0.121 * s, 0.47 * q, 0.132), 0.046, X)
            box((0, 0, 1.74), (0.233, 0.269, 0.243), saffron_line, 0.028)
            disk((0, 0, 1.652), 0.066, 0.294, gunmetal, X, n=8)
            with at((0.107 * s, 0, 0.628)):
                for q in sides:
                    beam((0, 0.369 * q, -0.06), (0, 0, 0.036), 0.057, stainless, 0.007)
                cyl((0, 0, 0.035), 0.067, 0.111, gunmetal, X, n=12)
            caution_light((0, 0, 1.861))
    for z in (0.611, 1.278):
        with at((0, -0.478 + (z - 0.611) * 0.301, z), rot=(-0.293, 0, 0)):
            candy_board(O, 4.446)


def edge_road(length, y):
    with at((0, y, 0)):
        r = Run(length)
        tarmac(r, divider="dash")


def trench_pit(a):
    for s in sides:
        edge_road(6 - a, s * (3 + a * 0.5))
        box((0, s * (a - 0.063), -0.891), (6.637, 0.144, 1.231), basin, 0.014)
        for x in row(6, 1.187):
            box((x, s * (a - 0.139), -0.811), (0.113, 0.101, 1.249), gunmetal, 0.007)
            bolt((x, s * (a - 0.202), -0.281), 0.039, Y, stainless)
        box((0, s * (a - 0.043), -0.126), (6.082, 0.114, 0.247), gunmetal, 0.007)
        for x in row(13, 0.452):
            box(
                (x, s * (a + 0.163), 0.004),
                (0.213, 0.202, 0.014),
                saffron_line,
                0.002,
                (0, 0, 0.257 * s),
            )
    box((0, 0, -1.521), (6.843, 2 * a, 0.198), darkbank, 0.021)
    for x in row(5, 1.397):
        box((x, 0, -1.276), (0.294, 2 * a - 0.193, 0.351), shadowstone, 0.031)
    for s in sides:
        y = s * 0.395 * a
        z = -0.953 if s < 0 else -0.836
        r = 0.244 if s < 0 else 0.19
        with at((0, y, z), SIDE):
            turned(
                O,
                [(r, -3.53), (r, 3.53), (r - 0.067, 3.53), (r - 0.067, -3.53)],
                drainpipe if s < 0 else saffron_line,
                16,
                closed=True,
            )
        for j, x in enumerate(row(5, 1.397)):
            with at((x, y, z), SIDE):
                turned(
                    O,
                    [
                        (r + 0.061, -0.107),
                        (r + 0.061, 0.107),
                        (r - 0.014, 0.107),
                        (r - 0.014, -0.107),
                    ],
                    stainless,
                    n=14,
                    closed=True,
                )
                for t in sides:
                    ring((0, 0, 0.071 * t), r + 0.054, 0.022, gunmetal, Z, n=14, k=5)
            box((x, y, -1.117), (0.246, 0.261, 0.264), iron_blue, 0.013)
        for x in [-3.291, 3.291]:
            box((x, s * (a - 0.104), -0.119), (0.214, 0.239, 0.456), basin, 0.011)
            tube(
                [
                    (x, s * (a - 0.119), 0.024),
                    (x, s * (a - 0.119), 0.853),
                    (x, s * (a - 0.192), 0.944),
                    (x, s * (a - 0.282), 0.983),
                    (x, 0, 0.983),
                ],
                0.041,
                saffron_line,
                n=9,
            )
            cyl((x, s * (a - 0.111), 0.671), 0.049, 0.172, ink)
    socket("Inspection", (0, 0, -1.421))


def inspection_gap():
    edit(
        "Removed the invisible drive surface over the open trench. Put narrow walking plates on retained angles at both sides and sleeved each exposed pipe through bolted brackets. Kept both approaches independently placeable."
    )
    a = 0.82
    trench_pit(a)
    r = Run(12)
    r.path(end=None, b=0.5 - a / 12, stopped=True)
    r.path(name="Far", start=None, a=0.5 + a / 12, stopped=True)
    note(gap=[0, 0, 0])
    for s in sides:
        x = s * 2.48
        box((x, 0, -0.013), (0.933, 2 * a + 0.456, 0.119), stainless, 0.014)
        for k in sides:
            box(
                (x + 0.456 * k, 0, 0.018),
                (0.071, 2 * a + 0.232, 0.093),
                iron_blue,
                0.009,
            )
            box(
                (x + 0.282 * k, 0, -0.081),
                (0.115, 2 * a - 0.185, 0.191),
                gunmetal,
                0.014,
            )
            for z in sides:
                bolt((x + 0.273 * k, z * (a + 0.11), 0.051), 0.053, Z)
        for y in row(10, 0.167):
            box((x, y, 0.044), (0.756, 0.061, 0.017), gunmetal, 0.003)
        corners = [
            godpos((x + 0.462 * k, a * q, 0.051))
            for k, q in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        ]
        source.model.info.setdefault("aprons", []).append(
            dict(
                mode="walk",
                faces=[[corners[j] for j in face] for face in [(0, 1, 2), (0, 2, 3)]],
            )
        )
        socket("Step_" + ("E" if s > 0 else "W"), (x, 0, 0.053))


def repair_cut():
    edit(
        "Opened two true pipe bores beneath a temporary steel crossing. Pulled a single lane down to the safe width and matched its collision apron to the centre plates. Deliberately left the two inspection slots uncovered."
    )
    a = 1.318
    trench_pit(a)
    w = 1.748
    r = Run(12, sections=48)

    def width(t):
        v = min(1, max(0, (abs((t - 0.5) * 12) - 1.564) / 3.61))
        return w + (3 - w) * v * v * (3 - 2 * v)

    r.path("steel", low=lambda t: -width(t), high=width, single=True)

    # The render is continuous outside the waisted crossing. Preserve
    # both rectangular approach slabs without filling the inspection slots.
    def collision(x, y, u, v, h):
        coords = [godpos(p) for p in [(x, y, h), (u, y, h), (u, v, h), (x, v, h)]]
        source.model.info.setdefault("aprons", []).append(
            dict(
                mode="road",
                faces=[[coords[j] for j in face] for face in [(0, 1, 2), (0, 2, 3)]],
            )
        )

    source.model.info["courses"]["Main"]["apron"] = True
    collision(-3, -6, 3, -a, 0)
    collision(-w, -a, w, a, 0.016)
    collision(-3, a, 3, 6, 0)
    for s in sides:
        for x in (0.433, 1.318):
            v = x * s
            box(
                (v, 0, -0.039),
                (0.879, 3.257, 0.133),
                gunmetal if v < 0 else riveted,
                0.017,
            )
            for t in sides:
                box((v + 0.293 * t, 0, -0.143), (0.118, 2.436, 0.222), iron_blue, 0.011)
                bolt((v + 0.289 * t, 1.521, 0.027), 0.042, Z)
                bolt((v + 0.289 * t, -1.521, 0.027), 0.042, Z)
            for j in row(11, 0.243):
                box((v, j, 0.031), (0.717, 0.069, 0.022), stainless, 0.006)
        box((s * 1.766, 0, 0.032), (0.079, 3.209, 0.073), saffron_line, 0.006)
        for q in sides:
            with at((s * 2.278, q * 1.873, 0)):
                box((0, 0, 0.071), (0.412, 0.415, 0.146), rubber, 0.023)
                cyl((0, 0, 0.495), 0.091, 0.944, amber, n=10)
                for z in (0.296, 0.676):
                    cyl((0, 0, z), 0.093, 0.171, rimwhite, n=10)
                caution_light((0, 0, 0.936), 0.133)
            box((s * 2.281, q * 1.319, -0.319), (0.396, 0.376, 0.338), iron_blue, 0.027)


class Hump(Run):
    def __init__(self, high, half, blend):
        super().__init__(12, sections=72)
        self.high, self.half, self.blend = high, half, blend

    def p(self, t, x=0, z=0):
        y = (t - 0.5) * 12
        u = min(1, max(0, (abs(y) - self.half) / self.blend))
        return x, y, z + self.high * (0.5 + 0.5 * cos(u * P))


def steel_detour():
    edit(
        "Gave the diversion paired eased transitions to a raised steel crown over a real undercut. Broke the deck into replaceable panels with sliding joints, reinforcement flanges and transverse orange markers."
    )
    r = Hump(0.28, 2.25, 1.91).path("steel")
    for s in sides:
        edge_road(1.826, s * 5.087)
        box((0, 4.004 * s, -0.14), (6.312, 0.338, 0.248), iron_blue, 0.011)
        for y in (1.942, 3.054):
            top = r.grid(0.5 + s * y / 12).z - 0.187
            box(
                (0, y * s, -0.183 + top * 0.5),
                (6.019, 0.246, 0.369 + top),
                gunmetal,
                0.014,
            )
    a, b = 1.826 / 12, 1 - 1.826 / 12
    r.strip(0, 6.125, 0, 0.163, "M535966", a, b)
    for x in row(6, 1.134):
        r.strip(x, 0.194, -0.136, 0.145, iron_blue, a, b)
    for s in sides:
        r.strip(3.134 * s, 0.167, 0.119, 0.442, iron_blue, a, b)
        r.strip(3.134 * s, 0.181, 0.141, 0.104, saffron_line, a, b)
        r.painted(2.852 * s, 0.116, chalk_line, a, b, z=0.008)
        for j in range(11):
            t = a + 0.016 + j * 0.061
            r.strip(3.134 * s, 0.192, 0.155, 0.119, ink, t, t + 0.028)
    for j in range(6):
        t = 0.3125 + j * 0.0625
        r.strip(0, 5.46, 0.014, 0.057, fleck("M73818c", 0.051), t, t + 0.061, n=1)
        for x in row(11, 0.466):
            r.strip(x, 0.063, 0.024, 0.055, stainless, t + 0.002, t + 0.059, n=1)
        for q in sides:
            with r.at(t + 0.029, 2.612 * q, 0.014):
                bolt(O, 0.064, Z, gunmetal)
    for j in (-0.19, 0.19):
        transverse(r, 0, 5.588, 0.5 + j - 0.022, 0.5 + j + 0.022, amber, z=0.019)
        for x in row(8, 0.683):
            transverse(
                r, x, 0.389, 0.5 + j - 0.008, 0.5 + j + 0.008, chalk_line, z=0.023
            )
    for j in range(4):
        for s in sides:
            t = 0.5 + s * (0.251 + j * 0.024)
            r.strip(0, 5.482, 0.019, 0.037, stainless, t, t + 0.006, n=1)


def road_break():
    edit(
        "Split the collapse into two separately placeable road approaches. Folded the asphalt down to unequal jagged edges and left a genuine gap between the driving surfaces. Exposed bent reinforcing rods, fractured concrete and broken paint."
    )
    for s in sides:
        r = Run(2.662, height=-0.838 if s < 0 else -1.127, sections=16)
        label = "In" if s < 0 else "Out"
        register_link(label, (0, s * 6, 0), (0, -s, 0))
        edge_road(2.336, s * (6 - 1.168))
        with at((0, 2.333 * s, 0), rot=(0, 0, P if s > 0 else 0)):
            r.strip(0, 6, 0, 0.116, asphalt)
            r.strip(0, 6.211, -0.112, 0.327, basin)
            for q in sides:
                r.painted(2.688 * q, 0.106)
                r.strip(q * 3.197, 0.347, -0.059, 0.341, ash)
            r.painted(0, 0.122, chalk_line, 0.164, 0.682)
            r.painted(0, 0.122, chalk_line, 0.912, 1)
            for i in range(3):
                overband(
                    r, 0.426 + i * 0.161, -1.896 + 1.867 * i, -0.244 + i * 0.392, 2.187
                )
            pts = [[godpos(r.grid(t, x)) for x in (-3, 3)] for t in r.marks()]
            rim = [-3.072] + list(row(15, 0.39)) + [3.072]
            tooth = [(x, r.length * 0.5 + rng().uniform(0.017, 0.418)) for x in rim]
            poly(
                [(-3.073, r.length * 0.5 - 0.017), (3.073, r.length * 0.5 - 0.017)]
                + tooth[::-1],
                r.height - 0.187,
                0.367,
                "N796f68",
            )
            for x, y in tooth[1:-1]:
                with at((x, y - 0.125, r.height - 0.152)):
                    schist(
                        O,
                        (
                            rng().uniform(0.281, 0.719),
                            rng().uniform(0.273, 0.601),
                            0.152,
                        ),
                        fleck("68646a"),
                        rng().uniform(-0.37, 0.422),
                        0.089,
                    )
            for i, x in enumerate(row(11, 0.561)):
                y = 1.414 + rng().uniform(0.013, 0.186)
                z = r.height - rng().uniform(0.163, 0.321)
                if i % 3 != 1:
                    soft_rock((x, y, z), (0.272, 0.309, 0.201), fleck("978774"))
                if i in (1, 4, 8 if s > 0 else 9):
                    continue
                u = x + rng().uniform(-0.231, 0.274)
                v = y + rng().uniform(0.384, 0.798)
                h = z - rng().uniform(0.133, 0.584)
                tube(
                    [
                        (x, 1.249, z),
                        (x, y, z - 0.009),
                        (u, y + 0.273, z - 0.093),
                        (u, v - 0.136, h),
                        (u + 0.084, v, h - 0.116),
                    ],
                    0.033,
                    "M854d3e",
                    n=7,
                )
                if not i % 2:
                    ring((u, y + 0.273, z - 0.093), 0.035, 0.011, "9d5b3d", Y, n=7, k=5)
            socket("Break_" + label, r.p(1))
        first = [godpos((-3, 6 * s, 0)), godpos((3, 6 * s, 0))]
        if s < 0:
            add_course("Main", [first] + pts, "In", None, "asphalt", stopped=True)
        else:
            add_course(
                "Far",
                [p[::-1] for p in pts[::-1]] + [first],
                None,
                "Out",
                "asphalt",
                stopped=True,
            )
    note(gap=[0, 0, 0])


def river_slump():
    edit(
        "Cut one lane into the riverbank with a continuously changing usable width. Pulled exposed strata down from the broken edge, trimmed the remaining paint and turned both warning arrows toward the surviving route."
    )

    def edge(t):
        u = max(0, 1 - (abs(t - 0.488) / 0.364) ** 2)
        return 3 - 2.588 * u * u

    r = Run(12, sections=48).path("asphalt", high=edge, single=True)

    def rim(t):
        return [(-3, 0), (edge(t), 0)]

    r.ribbon(rim, asphalt)
    r.ribbon(lambda t: [(edge(t), 0), (edge(t) + 0.027, -0.157)], asphalt_dark)
    r.ribbon(
        lambda t: [
            (edge(t) + 0.027, -0.157),
            (edge(t) - 0.161, -0.391),
            (edge(t) + 0.133, -0.726),
            (edge(t) + 0.384, -1.309),
        ],
        loam,
        shade=lambda t, x, z, i, j: fleck(
            ["937357", "b68c59", "86614a", "674735"][j], 0.157
        ),
    )
    r.ribbon([(-3, -1.326), (-3, 0)], loam)
    r.ribbon(
        lambda t: [(-3, -1.326), (edge(t) + 0.384, -1.309)], darkbank, reverse=True
    )
    for s in sides:
        poly(
            [(-3, -1.316), (3.381, -1.312), (3, 0), (-3, 0)],
            6 * s - 0.016 * s,
            0.032,
            loam,
            F,
        )
    r.strip(-3.204, 0.416, -0.011, 0.415, ash)
    r.painted(-2.784, 0.112)
    for j in range(4):
        r.painted(0, 0.112, chalk_line, 0.043 + 0.256 * j, 0.163 + 0.256 * j)
    # Eroded soil, heavier outcrops at the two ends, loose fragments in the throat.
    for t, w, d, h in [
        (0.177, 0.994, 1.977, 0.668),
        (0.249, 0.673, 1.35, 0.723),
        (0.299, 1.818, 1.492, 0.588),
        (0.345, 0.471, 1.073, 0.398),
        (0.477, 1.174, 1.96, 0.739),
        (0.561, 0.982, 0.771, 0.461),
        (0.719, 1.324, 1.716, 0.857),
        (0.783, 1.122, 1.473, 0.608),
    ]:
        with r.at(t, edge(t) + 0.098, -0.936):
            schist(
                O,
                (w, d, h),
                fleck("836e5a", 0.184),
                rng().uniform(-0.718, 0.512),
                -0.276,
            )
            if h > 0.601:
                soft_rock(
                    (0.427, -0.372, -0.152),
                    (0.487, 0.453, 0.456),
                    fleck("98806a", 0.156),
                )
    for j in range(43):
        t = rng().uniform(0.194, 0.774)
        z = rng().uniform(-1.066, -0.871)
        with r.at(t, edge(t) + 0.32, z):
            sz = rng().uniform(0.083, 0.254)
            soft_rock(O, (sz, sz * 0.921, sz * 0.771), fleck("b18a6a", 0.271))
    for t in (0.253, 0.36, 0.423, 0.486, 0.51, 0.732):
        with r.at(t, edge(t) - 0.072, -0.143):
            schist(O, (0.515, 0.578, 0.126), fleck("57555a", 0.174), 0.556, -0.276)
    for t in (0.124, 0.833):
        chevron_board(
            r, t, 1, -1, at_x=2.311, top=1.312, turn=0.302 if t < 0.5 else -0.302
        )
        for i in range(4):
            soft_rock(
                r.grid(t + i * 0.029, 2.572, -0.307),
                (0.58, 0.498, 0.327),
                fleck("8d7056"),
            )
    rail_plate(r, -1, 0.094, 0.907, 0.734, 6)
    for t in [0.308, 0.493, 0.633]:
        overband(r, t, edge(t) - 0.659, -0.521, 1.274)
    note(gap=[2.162, 0, 0])


def duct_plates():
    edit(
        "Bored the duct cover for two utility lines, lowered its run-up and marked the ends with insulated collars. The rubber slopes, recessed fixings and removable top all follow one low drive profile."
    )
    r = Hump(0.309, 0.422, 1.718).path("rubber")
    for s in sides:
        edge_road(3.851, s * (6 - 1.9255))
        t1, t2 = (0.321, 0.465) if s < 0 else (0.535, 0.679)
        r.strip(0, 6.492, 0.003, 0.207, rubber, t1, t2)
        r.strip(0, 6.153, 0.008, 0.063, "R3c3e47", t1 + 0.013, t2 - 0.011)
        for x in row(15, 0.401):
            r.strip(x, 0.078, 0.021, 0.092, gunmetal, t1 + 0.021, t2 - 0.021)
        for t in (t1 + 0.023, t2 - 0.032):
            transverse(r, 0, 6.33, t, t + 0.011, amber, 0.027)
        r.strip(0, 6.304, 0, 0.119, shadowstone, t1, t2)
        box((0, 1.154 * s, -0.183), (6.425, 1.899, 0.333), shadowstone, 0.019)
    with at(rot=SIDE):
        cutout(
            [(-0.44, -0.083), (0.44, -0.083), (0.44, 0.26), (-0.44, 0.26)],
            [oval(-0.218, 0.105, 0.138, n=16), oval(0.218, 0.105, 0.138, n=16)],
            6.457,
            gunmetal,
        )
    for s in sides:
        with at((0, 0.218 * s, 0.105), SIDE):
            turned(
                O,
                [(0.121, -3.646), (0.121, 3.646), (0.082, 3.646), (0.082, -3.646)],
                (red_paint if s < 0 else drainpipe),
                n=12,
                closed=True,
            )
            for t in sides:
                ring((0, 0, t * 3.478), 0.119, 0.029, stainless, n=12, k=5)
        for q in sides:
            disk((3 * q, 0.293 * s, 0.323), 0.068, 0.024, iron_blue, Z, n=8)
    box((0, 0, 0.275), (6.591, 0.861, 0.092), saffron_line, 0.018)
    for x in row(15, 0.384):
        box((x, 0, 0.318), (0.157, 0.778, 0.021), ink, 0.009, (0, 0, 0.221))


def detour_wagon():
    from towing import axle, fender, ball_cup, trailer_lamps, BALL

    edit(
        "Turned a static sign into a towable two-wheel trailer for Bluebell. Modelled a bored turntable, reversible banks of recessed arrow lamps, a solar charger and a safety chain. Both wheels and the full panel turn independently."
    )
    wheels = []
    axle(0, 0.184, 0.296, 0.919, 0.191, amber, wheels)
    for s in sides:
        fender(0.919, 0.184, 0.296, amber, s)
        box((s * 0.718, 0.17, 0.462), (0.108, 1.674, 0.142), gunmetal, 0.016)
        for t in sides:
            box(
                (s * 0.809, 0.184 + t * 0.371, 0.33),
                (0.258, 0.093, 0.096),
                gunmetal,
                0.009,
            )
        beam(
            (s * 0.716, -0.612, 0.476),
            (s * 0.053, -1.628, BALL + 0.051),
            (0.095, 0.116),
            amber,
            0.011,
        )
        box((s * 0.68, 0.214, 0.682), (0.097, 1.239, 0.291), amber, 0.02)
        for j in range(5):
            box(
                (s * 0.728, j * 0.081 + 0.226, 0.667),
                (0.026, 0.042, 0.158),
                gunmetal,
                0.005,
                (-0.227, 0, 0),
            )
    box((0, -1.317, BALL + 0.054), (0.149, 0.83, 0.094), iron_blue, 0.011)
    ball_cup(0.791, amber)
    box((0, -1.979, BALL + 0.073), (0.052, 0.087, 0.017), stainless, 0.006)
    cyl((0, -1.803, BALL + 0.095), 0.027, 0.034, gunmetal, Z, n=8)
    box((0, 0.155, 0.487), (1.541, 1.74, 0.159), iron_blue, 0.018)
    box((0, 0.211, 0.682), (1.336, 1.227, 0.359), amber, 0.024)
    box((0, 0.221, 0.876), (1.406, 1.25, 0.071), gunmetal, 0.011)
    trailer_lamps(1.397, 1.021, 0.464)
    with at((0, 0.184, 0)):
        cyl((0, 0, 0.99), 0.229, 0.231, gunmetal, n=12)
        cyl((0, 0, 1.158), 0.138, 0.21, stainless, n=12)
        turned(
            O,
            [
                (0.192, 1.17),
                (0.203, 1.201),
                (0.199, 1.316),
                (0.096, 1.316),
                (0.096, 1.17),
            ],
            gunmetal,
            16,
            closed=True,
        )
        with part("Arrow", (0, 0, 1.206)):
            cyl((0, 0, 1.346), 0.082, 0.158, stainless, n=14)
            box((0, 0, 1.481), (1.398, 0.267, 0.158), amber, 0.011)
            for s in sides:
                beam((0, 0, 1.399), (s * 0.844, 0, 1.661), 0.121, gunmetal, 0.011)
            flat_panel((0, 0, 2.582), 3.817, 2.121, 0.212, 0.156, iron_blue)
            for s in sides:
                with at((0, -0.107 * s, 2.582), rot=(0, 0, 0 if s == 1 else P)):
                    flat_panel(O, 3.705, 2.013, 0.041, 0.127, ink)
                    for x, z in [(j, 0) for j in row(11, 0.291)] + [
                        (1.393 - j * 0.252, t * 0.258 * j)
                        for j in range(1, 4)
                        for t in sides
                    ]:
                        with at((s * x, 0, z)):
                            disk((0, -0.046, 0), 0.134, 0.086, gunmetal, n=12)
                            disk((0, -0.096, 0), 0.107, 0.047, "Lffaf25", n=12)
                            box((0, -0.093, 0.111), (0.193, 0.139, 0.044), coal, 0.009)
                    for x in (-1.702, 1.702):
                        for z in (-0.841, 0.841):
                            bolt((x, -0.023, z), 0.039, F)
            caution_light((-1.483, 0, 3.634), 0.189)
            caution_light((1.483, 0, 3.634), 0.189)
            for x in (-0.869, 0.869):
                box((x, 0, 3.721), (0.089, 0.193, 0.196), amber, 0.008)
            with at((0, 0, 3.861), rot=(0.143, 0, 0)):
                box(O, (2.11, 0.941, 0.117), stainless, 0.022)
                for x in row(6, 0.333):
                    for y in (-0.217, 0.217):
                        box((x, y, 0.06), (0.321, 0.421, 0.027), "J294162", 0.009)
                        for v in (-0.107, 0.096):
                            box((x, y + v, 0.078), (0.306, 0.009, 0.006), "749bb6")
    motion("Arrow", "y")
    note(clearance=wheels + ["Arrow"], wheel_radius=0.296)
