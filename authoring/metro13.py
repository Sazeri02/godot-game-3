"""Passenger rail and public landmarks in Riverton."""

from sights13 import *
from pinewood13 import bench13, rail13
from growth import petal, leaf_blade

mineral = "1e535b"
riverton = "295671"
riveriron = "223542"
rustred = "b65f49"
ticket = "f3b547"
butterstone = "f3d8a7"
sunset = "c44239"
glass_blue = "3c7390"
duskglass = "294866"
navy = "263e61"


def step13(w, n, rise, going, c="Nb9a08a"):
    for i in range(n):
        h = (n - i) * rise
        box(
            (0, -(i + 0.5) * going, h * 0.5),
            (w + i * 0.171, going - 0.004, h),
            stain(c, 0.036),
            0.017,
        )
        base_box(w + i * 0.171, going, h, 0, 0, -(i + 0.5) * going)


def lantern13(p, r, shade=riveriron):
    with at(p, scale=r):
        turned(
            O,
            [(0.57, 0), (0.83, 0.062), (0.86, 0.173), (0.744, 0.281), (0.722, 0.462)],
            shade,
            n=8,
        )
        cyl((0, 0, 1.346), 0.761, 1.923, "Effbb65", r2=0.916, n=8, b=0.028)
        for j in range(4):
            with at(rot=(0, 0, j * P / 2)):
                beam((0, 0.776, 0.357), (0, 0.928, 2.413), 0.111, shade)
        turned(
            O,
            [(0.972, 2.246), (1.127, 2.323), (1.102, 2.441), (0.239, 3.062)],
            shade,
            n=8,
        )
        ell((0, 0, 3.134), 0.211, brass, n=9)


def exchange_clock():
    edit(
        "Set four working dials above a built-in timetable and fluted wall lights. Each minute hand drives its hour wheel. The steep seamed copper roof carries a gilded tram finial. A level step is reserved for the watchmaker's delivery."
    )
    w = 4.917
    plinth(6.41, 6.41, 0.287, c=sillstone)
    plinth(5.833, 5.833, 0.513, c="Nb89978")
    base_box(6.533, 6.533, 0.511)
    with at((0, -3.249, 0)):
        box((0, 0, 0.167), (2.232, 1.463, 0.334), sillstone, 0.029)
        dropoff("Repair", (0, -0.212, 0.334), 235)
        base_box(2.21, 1.422, 0.333)
        socket("Entry", (0, -1.646, 0))
    box((0, 0, 8.024), (w, w, 15.119), mineral, 0.075)
    base_box(w + 0.236, w + 0.236, 15.421, 0.424)
    for z, d, h, c in [
        (0.566, 0.617, 0.264, butterstone),
        (1.072, 0.328, 0.708, corbel),
        (1.492, 0.446, 0.231, butterstone),
        (4.573, 0.321, 0.167, brass),
        (4.777, 0.997, 0.247, gesso),
        (4.934, 0.811, 0.19, corbel),
        (10.306, 0.329, 0.147, brass),
        (10.604, 0.716, 0.343, corbel),
        (10.846, 0.969, 0.206, gesso),
        (15.771, 0.763, 0.317, gesso),
        (15.952, 0.892, 0.141, brass),
    ]:
        box((0, 0, z), (w + d, w + d, h), c, 0.042)
    for j, l in four_sides(w, w):
        for x in [-2.281, 2.281]:
            arc_post((x, 0, 1.361), 0.176, 9.124, brass, corbel)
            arc_post((x, 0, 10.901), 0.208, 4.836, gesso, brass)
            for z in [5.662, 9.611]:
                beam((x, 0, z), (x, -0.553, z), 0.147, brass)
                if z < 6:
                    lantern13((x, -0.551, z), 0.237)
                else:
                    lantern13((x, -0.551, z), 0.167)
        box((0, -0.068, 3.056), (3.534, 0.149, 2.434), brass, 0.061)
        box((0, -0.166, 3.056), (3.368, 0.094, 2.271), "203940", 0.052)
        for i in range(5):
            z = 3.756 - i * 0.343
            for k, x in enumerate([-1.178, -0.175, 1.125]):
                box(
                    (x, -0.221, z),
                    ([0.414, 0.879 + 0.16 * sin(1.72 * i), 0.589][k], 0.047, 0.128),
                    ticket if k == 0 else gesso,
                    0.012,
                )
        for x in [-1.217, 0, 1.217]:
            with at((x, -0.004, 5.416)):
                fanlight(0.924, 4.644, 0.478, gesso, duskglass, 0.053, 1)
                for z in [1.119, 2.551, 3.677]:
                    box((0, -0.128, z), (0.961, 0.076, 0.056), brass, 0.007)
        clock13(
            (0, -0.11, 13.306), 1.967, brass, gloss("fff1ce"), "Dial" + str(j), midnight
        )
        for s in sides:
            for t in sides:
                disk(
                    (s * 1.649, -0.067, 13.311 + t * 1.718),
                    0.189,
                    0.143,
                    brass,
                    n=10,
                    b=0.017,
                )
                ell((s * 1.65, -0.167, 13.311 + t * 1.717), 0.131, "Effe6a4", n=9, m=5)
    hip_roof(
        5.291,
        5.291,
        16.227,
        3.566,
        "bb6943",
        flat=0.13,
        e=0.509,
        edge=riveriron,
        style="seam",
    )
    turned(
        (0, 0, 19.718),
        [
            (0.454, -0.142),
            (0.398, 0.083),
            (0.191, 0.226),
            (0.093, 0.561),
            (0.081, 1.404),
        ],
        brass,
        n=13,
    )
    # A miniature tram silhouette crowns the mast.
    box((0, 0, 20.776), (1.817, 0.273, 0.559), brass, 0.056)
    box((0, 0, 21.099), (1.991, 0.292, 0.127), brass, 0.028)
    for x in [-0.629, -0.215, 0.211, 0.621]:
        box((x, 0, 20.827), (0.296, 0.279, 0.248), mineral, 0.036)
    for s in sides:
        disk((s * 0.547, 0, 20.445), 0.143, 0.251, brass, n=10)
    ell((0, 0, 21.277), 0.184, gilt, n=11)


def station_wing(w, d, z, side):
    # Paired two-storey offices each side of the hall. Deep reveals under a long hip.
    for j, w0 in four_sides(w, d):
        if j == (3 if side == 1 else 1):
            continue
        count = 3 if j % 2 == 0 else 5
        dx = (w0 - 0.176) / count
        for x in row(count, dx):
            with at((x, -0.014, z + 0.892)):
                fanlight(dx * 0.727, 2.124, 0.311, butterstone, glass_blue, 0.041, 2)
            with at((x, -0.014, z + 4.383)):
                fanlight(
                    dx * 0.744, 3.826, dx * 0.343, butterstone, duskglass, 0.059, 2
                )
            for t in [-1, 1]:
                box(
                    (x + t * dx * 0.416, -0.045, z + 6.053),
                    (0.136, 0.181, 4.919),
                    tone(rustred, 1.127),
                    0.013,
                )
        box((0, -0.044, z + 3.481), (w0 + 0.137, 0.271, 0.337), butterstone, 0.044)
        box((0, -0.113, z + 3.694), (w0 + 0.127, 0.317, 0.119), corbel, 0.021)
        box((0, -0.074, z + 8.592), (w0 + 0.151, 0.297, 0.297), corbel, 0.033)
        box((0, -0.047, z + 0.367), (w0 + 0.132, 0.294, 0.799), "Nbb8f75", 0.029)
    box((0, 0, z + 4.527), (w, d, 9.056), rustred, 0.061)
    hip_roof(
        w - 0.153,
        d - 0.16,
        z + 9.27,
        2.179,
        patina,
        e=0.482,
        style="seam",
        edge=butterstone,
        name=None,
    )
    base_box(w, d, 9.27, z)


def grand_central():
    edit(
        "Cut the concourse through a pair of brick wings and illuminated the iron fanlights at each end. Outward-opening leaves face the stair. The opposite entrance leads onto a full-length rear platform with a crown-height rail car berth."
    )
    h = 1.093
    d = 9.328
    w = 10.048
    wing = 5.314
    span = w + 2 * wing
    plinth(span, 12.663, h, c="Nb99471")
    base_box(span, 12.653, h)
    rail13((0, 8.477, 0.644), 21.447, P / 2, car=336)
    with at((0, -6.33, 0)):
        step13(7.117, 6, h / 6, 0.427)
    socket("Entry", (0, -9.489, 0))
    for s in sides:
        with at((s * (w + wing) / 2, -1.013, 0)):
            station_wing(wing, d, h, s)
        for j in range(2):
            p = (s * (4.323 + 4.931 * j), -6.148, h)
            arc_post(p, 0.141, 2.371, riveriron)
            lantern13((p[0], p[1], p[2] + 2.341), 0.283)
    with at((0, -1.013, h)):
        front = [
            swing_pair(
                0,
                3.757,
                0,
                2.899,
                mineral,
                butterstone,
                key="Hall",
                port="Tickets",
                glass_band=True,
                kind="pedestrian",
            )
        ]
        rear = [opening(0, 4.024, 0, 3.633)]
        level(w, d, 0, 10.301, "dcab78", [front, None, rear, None], cornice=butterstone)
        gable(
            w,
            d,
            10.341,
            3.062,
            butterstone,
            patina,
            rim=gesso,
            ends=lambda j: None,
            profile="seam",
            over=0.439,
        )
        for t in sides:
            with at((0, t * d / 2, 0), rot=(0, 0, P if t > 0 else 0)):
                with at((0, -0.113, 3.72)):
                    fanlight(8.937, 6.313, 4.116, riveriron, "427998", 0.113, 6)
                    stone = arch_points(9.27, 6.494, 4.241)
                    tube(
                        [(x, -0.103, z) for x, z in stone],
                        0.172,
                        butterstone,
                        n=8,
                        loop=True,
                    )
                    for i in [1, 2, 3, 4, 5]:
                        a = i * P / 6
                        beam(
                            (0, -0.184, 2.233),
                            (4.457 * cos(a), -0.184, 2.233 + 4.111 * sin(a)),
                            0.094,
                            butterstone,
                            0.012,
                        )
                    box((0, -0.156, 2.233), (8.861, 0.187, 0.113), butterstone, 0.013)
                clock13(
                    (0, -0.216, 10.981),
                    1.101,
                    brass,
                    porcelain,
                    "Time" if t < 0 else None,
                )
                for s in sides:
                    box(
                        (s * 4.731, -0.105, 5.105),
                        (0.513, 0.591, 10.179),
                        butterstone,
                        0.048,
                    )
                    box(
                        (s * 4.713, -0.132, 0.389), (0.819, 0.846, 0.848), corbel, 0.027
                    )
                    base_box(3.067, 0.332, 3.868, 0, s * 3.49, 0)
                    box(
                        (s * 3.424, -0.061, 1.735),
                        (1.864, 0.182, 1.716),
                        mineral,
                        0.053,
                    )
                    with at((s * 3.429, -0.184, 1.745)):
                        frame_lite(1.543, 1.497, butterstone, 2, 2, 0.141, duskglass)
        animate("Hall_A", 0.034, start=-42, wave=42)
        for s in sides:
            with at((s * 3.634, 0.231, 0), rot=(0, 0, -s * P / 2)):
                bench13(O, 3.397, mineral)
        with at((0, -4.771, 3.283)):
            pullout((0, -0.147, -0.307), 8.767, 1.896, mineral, porcelain, 19, 0.643)
            box((0, -2.046, -0.427), (8.878, 0.183, 0.239), brass, 0.017)
            for s in sides:
                beam(
                    (s * 4.273, -1.971, -0.374),
                    (s * 4.282, -0.018, -1.669),
                    0.107,
                    riveriron,
                    0.023,
                )
        for s in sides:
            with at((s * 5.838, 6.213, 0), rot=(0, 0, P)):
                bench13(O, 3.571, mineral)
        box((0, 7.034, 0.012), (span - 0.294, 0.177, 0.024), ticket, 0.003)
        socket("Platform", (0, 6.536, 0))
        for s in sides:
            box((s * 3.744, 0, 0.011), (0.154, d - 0.187, 0.022), ticket, 0.002)


def streamliner():
    """A one-car shuttle with two exposed running bogies straddling the same beam."""
    enamel_white = gloss("f9e5bb")
    sea = gloss("39a5a0")
    storm = gloss("294367")
    rim = gloss("eb6b45")
    with part("Shuttle", O):
        for t in sides:
            y = t * 1.877
            box((0, y, 0.189), (1.784, 0.741, 0.211), riveriron, 0.055)
            for s in sides:
                box((s * 0.759, y, -0.161), (0.398, 0.644, 0.659), gun, 0.042)
                cyl((s * 0.758, y, -0.163), 0.249, 0.411, "23323f", X, n=15, b=0.066)
                cyl((s * 0.927, y, -0.163), 0.161, 0.164, steel, X, n=14, b=0.016)
        # Three nested bodies let the livery wrap around the rounded ends.
        for d, w, h, z, c, b in [
            (6.491, 2.673, 1.212, 0.874, enamel_white, 0.312),
            (6.388, 2.629, 0.271, 0.513, rim, 0.088),
            (6.53, 2.746, 0.227, 1.477, sea, 0.092),
            (6.119, 2.571, 1.339, 2.121, storm, 0.251),
            (6.15, 2.661, 0.374, 2.887, sea, 0.137),
        ]:
            box((0, 0, z), (w, d, h), c, b, k=3)
        box((0, 0, 3.112), (1.728, 2.772, 0.177), enamel_white, 0.057)
        for j in range(5):
            box((0, j * 0.346 - 0.693, 3.218), (1.247, 0.169, 0.092), gun, 0.016)
        for s in sides:
            with at((s * 1.312, 0, 0), rot=(0, 0, P / 2 * s)):
                box((0, 0, 1.808), (1.511, 0.11, 2.368), sea, 0.064)
                for u in sides:
                    box(
                        (u * 0.357, -0.056, 1.827),
                        (0.591, 0.097, 2.192),
                        enamel_white,
                        0.044,
                    )
                    box((u * 0.356, -0.108, 2.197), (0.423, 0.041, 0.928), storm, 0.086)
                    box(
                        (u * 1.873, 0.019, 2.173),
                        (0.112, 0.079, 1.272),
                        enamel_white,
                        0.014,
                    )
                    box((u * 1.832, -0.048, 0.971), (1.834, 0.041, 0.278), sea, 0.063)
            with at((0, 3.169 * s, 0), rot=(0, 0, 0 if s == -1 else P)):
                for u in sides:
                    disk((u * 0.871, -0.02, 1.126), 0.196, 0.191, riveriron, n=14)
                    disk(
                        (u * 0.871, -0.114, 1.126),
                        0.147,
                        0.084,
                        "Effdd87" if s == -1 else "Ec63224",
                        n=14,
                    )
                box((0, -0.116, 1.039), (0.759, 0.106, 0.378), mineral, 0.071)
                box((0, 0.102, 2.122), (0.081, 0.097, 1.357), sea, 0.016)
                enamel((0, -0.143, 1.044), "4", 0.217, porcelain, name=None)
        base_box(2.714, 6.413, 2.889, 0.233, node="Shuttle")
        socket("Cabin", (0, -2.016, 1.897))
    motion("Shuttle", "z", [-5.71, 5.71], "slide")
    animate("Shuttle", 0.042, wave=5.71)


def skytrain():
    edit(
        "Built a monorail over a working through road. The single car shuttles along its guide beam between glazed platform canopies. An exposed transfer lift serves the left platform and a ticket pavilion guards the other."
    )
    z = 6.832
    deck = 3.358
    line = 19.173
    x0 = 3.464
    height = z - 0.667
    # The deck and cable cover are flush on top, the two small lips guide the bogies.
    box((0, 0, height - 0.569), (1.01, line, 1.138), "Na9b4b4", 0.052)
    box((0, 0, height - 0.061), (1.084, line, 0.122), gun, 0.018)
    socket("GuideIn", (0, -line / 2, height))
    socket("GuideOut", (0, line / 2, height))
    base_box(1.097, line, 1.141, height - 1.141)
    with at((0, 0, height)):
        streamliner()
    for s in sides:
        x = s * x0
        for t in sides:
            y = t * 5.633
            box((x, y, 0.287), (1.899, 2.054, 0.574), "N9a9e99", 0.077)
            box((x, y, 2.944), (1.223, 1.578, 5.814), "Nd5ceba", 0.082, k=2)
            box((x, y, 4.877), (1.467, 1.691, 0.293), patina, 0.043)
            for u in sides:
                beam(
                    (x, y, 4.816),
                    (x + u * 1.292, y, 6.417),
                    (0.559, 1.377),
                    "Na7aaa1",
                    0.043,
                )
            beam((x, y, 4.158), (s * 0.376, y, 5.116), (0.698, 0.839), "Nd0b89d", 0.039)
            base_box(1.889, 2.023, 5.971, 0, x, y)
        box((x, 0, z - 0.36), (deck, 16.842, 0.646), "Nf1dfbb", 0.062)
        box((x, 0, z - 0.056), (deck + 0.087, 16.926, 0.112), sillstone, 0.021)
        base_box(deck, 16.881, 0.665, z - 0.665, x)
        box((s * 1.934, 0, z + 0.014), (0.213, 16.702, 0.028), ticket, 0.003)
        for t in sides:
            with at((x, t * 8.362, z)):
                garden_rail(deck - 0.244, 1.117, riverton, "slats")
            with at((s * 4.969, t * 4.965, z), rot=(0, 0, P / 2)):
                garden_rail(6.771, 1.127, riverton, "slats")
            with at((s * 4.309, t * 4.689, z), rot=(0, 0, -s * P / 2)):
                bench13(O, 2.681, patina)
            for y in [3.092, 6.449]:
                beam(
                    (s * 4.844, t * y, z - 0.019),
                    (s * 4.538, t * y, z + 3.411),
                    0.171,
                    riverton,
                    0.027,
                )
                beam(
                    (s * 4.616, t * y, z + 2.336),
                    (s * 3.018, t * y, z + 3.342),
                    0.146,
                    ticket,
                    0.013,
                )
                box(
                    (s * 3.677, t * y, z + 3.351), (3.558, 0.192, 0.216), mineral, 0.021
                )

        # A translucent barrel over each platform keeps the shuttle visible.
        def canopy_pt(i, y):
            return (x + i * 0.514, y, z + 3.433 + 0.416 * cos(P * i / 7))

        for j in range(6):
            a = (j - 3) * 2.152
            b = a + 2.152
            surface(
                [[canopy_pt(i, y) for i in range(-3, 4)] for y in [a, b]],
                "G93d4dd",
                back="G93d4dd",
                thickness=0.042,
            )
            if j == 0:
                tube([canopy_pt(i, a) for i in range(-3, 4)], 0.09, mineral, n=8)
            tube([canopy_pt(i, b) for i in range(-3, 4)], 0.083, patina, n=8)
        for i in [-3, 0, 3]:
            beam(canopy_pt(i, -6.493), canopy_pt(i, 6.493), 0.111, mineral, 0.019)
        with at((s * 4.207, 0, 0)):
            for t in sides:
                box((0, t * 1.249, 4.623), (1.587, 0.273, 9.246), mineral, 0.032)
                box((0, t * 1.249, 8.147), (1.818, 0.419, 0.627), riverton, 0.061)
                with at((0, t * 1.438, 8.141), rot=(0, 0, 0 if t < 0 else P)):
                    enamel(
                        O,
                        "LIFT" if s < 0 else "LINE 4",
                        0.269,
                        porcelain,
                        width=1.416,
                        name=None,
                    )
            box((0, 0, 9.343), (1.814, 2.841, 0.289), mineral, 0.091)
            if s == 1:
                box((s * 0.689, 0, 4.664), (0.178, 2.348, 9.219), glass_blue, 0.027)
            if s == 1:
                box((0, 0, 3.576), (1.288, 2.284, 7.03), patina, 0.074)
                for j in range(5):
                    box((0, 0, 1.097 + j * 1.157), (1.543, 2.417, 0.139), gesso, 0.021)
                with at((0, -1.462, 1.653)):
                    frame_lite(1.379, 1.332, gesso, 2, 2, 0.139, duskglass)
                box((0, -1.561, 0.911), (1.748, 0.486, 0.161), butterstone, 0.031)
            else:
                # The outside cage runs past the lip of the platform.
                for t in sides:
                    box((-0.901, t * 0.839, 4.549), (0.199, 0.274, 9.09), patina, 0.016)
                    box(
                        (-0.721, t * 1.067, 4.541),
                        (0.431, 0.429, 9.069),
                        mineral,
                        0.016,
                    )
                with part("Lift", (-1.929, 0, 0)), at((-0.1, 0, 0)):
                    box((-1.831, 0, 0.184), (1.842, 2.024, 0.328), riverton, 0.056)
                    box((-1.831, 0, 1.296), (1.614, 1.884, 1.913), "G77bdd2", 0.054)
                    box((-1.832, 0, 2.346), (1.846, 2.019, 0.221), ticket, 0.046)
                    for u in sides:
                        for t in sides:
                            box(
                                (-1.826 + u * 0.767, t * 0.892, 1.246),
                                (0.129, 0.098, 2.079),
                                mineral,
                                0.027,
                            )
                    base_box(1.814, 1.991, 2.376, 0, -1.833, 0, "Lift")
                motion("Lift", "y", [0, z - 0.337], "slide")
                animate("Lift", 0.058, start=3.239, wave=3.239, phase=-0.25)
            base_box(1.587, 2.612, 9.179, 0)
    dropoff("Platform", (-2.571, 0, z), 352)
    crossing(10.277, 3.977, 3.781)


def bleacher(c):
    # A single folded sheet raised off the concrete riser.
    path = [
        (-0.357, 0.476),
        (-0.337, 0.543),
        (-0.163, 0.486),
        (0.131, 0.496),
        (0.243, 0.554),
        (0.291, 0.637),
        (0.391, 1.008),
        (0.411, 1.128),
        (0.462, 1.107),
        (0.378, 0.516),
        (0.288, 0.451),
        (0.137, 0.416),
        (-0.197, 0.411),
    ]
    with at(rot=SIDE):
        poly(path, 0, 0.841, c)
    box((0, 0.062, 0.259), (0.511, 0.331, 0.346), riveriron, 0.0)
    box((0, 0, 0.081), (0.593, 0.496, 0.138), navy, 0.016)


def riverside():
    edit(
        "Rebuilt the grandstand from folded seats, staggered risers, stepped aisles and wrought-iron roof trusses. A revolving double-sided lap board hangs above the standing gallery. The start gong fits on its own podium."
    )
    w = 19.746
    d = 9.353
    bottom = -3.417
    for s in sides:
        for k in range(7):
            y = bottom + 0.63 + k * 1.084
            z = 0.616 + k * 0.564
            x = s * 4.799
            base_box(8.027, 1.075, z + 0.744, 0, x, y)
            box((x, y, z * 0.5), (8.026, 1.081, z), "Nbd9b80", 0.013)
            box((x, y, z - 0.072), (8.071, 1.071, 0.157), sillstone, 0.009)
            for j in range(8):
                xx = x + (j - 3.5) * 0.986
                col = (
                    porcelain
                    if j + k // 2 in (2, 3, 7, 8)
                    else sunset if j + k // 2 in (1, 4, 6, 9) else riverton
                )
                with at((xx, y, z)):
                    bleacher(col)
        for j in range(3):
            x = s * (9.238 - j * 0.144)
            for u in [-1, 1]:
                y = 4.167 if u == 1 else -3.481
                if j == 0:
                    box((x, y, 0.324), (0.977, 0.967, 0.648), "Na59e9a", 0.037)
                    box((x, y, 4.326), (0.353, 0.436, 8.417), navy, 0.023)
                    base_box(0.918, 0.923, 8.5, 0, x, y)
                    beam(
                        (x, y, 6.548),
                        (x - 1.406 * s, y - 0.826 * u, 8.773),
                        0.181,
                        riverton,
                        0.021,
                    )
            if j == 2:
                beam(
                    (x, bottom + 0.361, 0.598),
                    (x, 4.154, 4.337),
                    0.189,
                    riverton,
                    0.014,
                )
                beam((x, bottom + 0.381, 1.813), (x, 4.168, 5.603), 0.113, brass, 0.013)
                for jx in range(8):
                    box(
                        (x, bottom + 0.432 + 1.021 * jx, 1.321 + 0.519 * jx),
                        (0.121, 0.132, 1.413),
                        riverton,
                        0.015,
                    )
        with at((s * 4.732, 4.127, 4.047)):
            garden_rail(8.894, 1.174, riverton, "cross")
    # Painted masonry at the back of each grandstand bank.
    for s in sides:
        with at((s * 4.799, 4.259, 0), rot=(0, 0, P)):
            box((0, 0.004, 1.78), (7.872, 0.075, 3.261), riverton, 0.031)
            for j, clr in enumerate([porcelain, sunset, riverton]):
                stripe = [(-3.977, 0.006)]
                for i in range(19):
                    x = -3.977 + i * 7.954 / 18
                    stripe.append((x, 1.311 - 0.259 * j + 0.176 * cos(1.581 * x)))
                stripe.append((3.977, 0.006))
                poly(stripe, 0.047 + 0.02 * j, 0.044, clr, F)
            enamel(
                (0, -0.029, 2.544),
                "RIVERSIDE" if s > 0 else "RACING",
                0.694,
                porcelain,
                width=5.751,
                slant=0.138,
                name=None,
            )
            for t in sides:
                star((t * 3.468, -0.033, 2.478), 0.289, gilt, depth=0.083)
    # Two standing strips ahead of the seating. The marked spots take festival spectators.
    box((0, -4.473, 0.151), (17.806, 2.281, 0.302), sillstone, 0.026)
    base_box(17.802, 2.284, 0.304, 0, 0, -4.473)
    for s in sides:
        for j in range(4):
            socket(
                ("StandL" if s < 0 else "StandR") + str(j),
                (s * (2.512 + j * 1.731), -4.491, 0.302),
            )
        with at((s * 5.118, -5.542, 0.309)):
            garden_rail(7.317, 0.877, navy, "rungs")
    for j in range(21):
        y = bottom - 0.116 + j * 0.371
        z = 0.497 + j * 0.197
        box((0, y, z * 0.5), (1.583, 0.366, z), stain("Naea48d", 0.045), 0.0)
        box((0, y - 0.172, z - 0.043), (1.598, 0.043, 0.079), ticket, 0.007)
        base_box(1.593, 0.372, z, 0, 0, y)
    # Trussed roof. Open slivers above the fascia admit side light to the seats.
    for x in row(5, 4.578):
        for i in range(7):
            a = -4.284 + i * 1.369
            beam((x, a, 8.26), (x, a + 1.369, 8.26), 0.109, navy)
            beam((x, a, 8.193), (x, a + 0.674, 8.838), 0.092, navy)
            beam((x, a + 0.674, 8.838), (x, a + 1.369, 8.193), 0.078, navy)
    for t in sides:
        y = 0.476 + t * 4.742
        box((0, y, 8.423), (19.377, 0.203, 0.482), riverton, 0.022)
        box((0, y, 8.747), (19.394, 0.273, 0.146), ticket, 0.019)
    box((0, 0.456, 8.953), (19.981, 10.044, 0.291), navy, 0.061)
    for j, y in enumerate(row(11, 0.903)):
        box((0, y + 0.456, 9.111), (19.962, 0.846, 0.084), "406786", 0.021)
    base_box(w, d, 1.016, 8.15, 0, 0.407)
    for s in sides:
        mast(
            (s * 9.393, -3.909, 9.121),
            2.437,
            "Fcf362e" if s == -1 else "F4f9eb2",
            1.428,
            0.132,
        )
    pin = (0, -5.034, 6.856)
    for s in sides:
        beam((s * 3.327, -4.218, 8.437), (s * 3.327, -5.034, 6.892), 0.162, navy)
        disk((s * 3.226, -5.034, 6.856), 0.147, 0.311, brass, X, n=11)
    with part("Score", pin), at(pin):
        box(O, (6.129, 0.301, 1.941), navy, 0.091)
        for i in range(2):
            with at(rot=(i * P, 0, 0)):
                for s in sides:
                    x = s * 2.267
                    disk(
                        (x, -0.178, 0),
                        0.711,
                        0.127,
                        sunset if s < 0 else patina,
                        n=16,
                        b=0.026,
                    )
                    star((x, -0.245, 0), 0.458, porcelain, depth=0.079)
                enamel(
                    (0, -0.147, 0),
                    "LAP 1" if i == 0 else "LAP 2",
                    0.731,
                    porcelain,
                    width=2.593,
                    name=None,
                )
    motion("Score", "x", [0, 180])
    animate("Score", 0.051, start=90, wave=90, phase=-0.25)
    source.model.info["site_cycle"]["Score"]["snap"] = 8
    with at((0, -5.177, 0.292)):
        box((0, 0, 0.128), (3.041, 0.857, 0.256), navy, 0.031)
        box((0, 0, 0.248), (2.879, 0.869, 0.102), porcelain, 0.019)
        dropoff("Gong", (0, 0, 0.299), 347)
    socket("Entry", (0, -6.413, 0))


def orbit_card():
    """The film and the lobby's three poster designs share one 512px sheet."""
    p = Print("212145", 512)
    yellow = "f9bf57"
    cream0 = "fff3bf"
    red = "df4b42"
    mint = "52b6ae"
    for x, y, r in [
        (9, 91, 1.2),
        (31, 92, 0.8),
        (58, 62, 0.7),
        (73, 85, 1.32),
        (61, 88, 1.82),
        (27, 61, 0.96),
        (90, 89, 0.84),
        (77, 58, 1.182),
        (34, 79, 0.731),
    ]:
        p.fill(
            cream0,
            [
                (x + r * w, y + r * h)
                for w, h in [
                    (-1.5, 0),
                    (-0.28, 0.31),
                    (0, 1.62),
                    (0.29, 0.28),
                    (1.51, 0),
                    (0.38, -0.24),
                    (0, -1.64),
                    (-0.37, -0.4),
                ]
            ],
        )
    # Polar world, rings, stars and a tiny courier trailed by its postal streamers.
    p.disk("bd404d", 18, 78, 9.7)
    p.disk(red, 19, 79, 8.467)
    p.line(yellow, 1.42, (4, 72), (30, 83))
    p.disk("7d87bc", 83, 70, 4.37)
    p.disk(mint, 69, -19, 84)
    p.disk("206989", 69, -21, 84)
    p.line("ee6d3f", 1.98, (5, 57), (51, 74))
    p.line(yellow, 1.43, (19, 65), (49, 77))
    p.fill(
        red,
        [
            (44, 75),
            (42, 83),
            (47, 84),
            (51, 82),
            (54, 75),
            (51, 70),
            (45, 67),
            (46, 73),
        ],
    )
    p.fill(
        cream0, round_loop([(44, 80), (54, 85), (66, 87), (57, 77), (48, 72)], 0.119)
    )
    p.fill(red, [(58, 86), (66, 87), (60, 81)])
    p.disk("162c44", 53, 80, 2.84)
    p.disk(mint, 53.1, 80.3, 1.72)
    p.disk(cream0, 52.6, 81.06, 0.683)
    for i, (word, col, body) in enumerate(
        [("LUNA", "aa3c56", yellow), ("MARS", "303455", red), ("HOME", "e5a64f", mint)]
    ):
        x = 16.6667 + 33.3333 * i
        p.rect(col, x, 25, 33.34, 50)
        p.disk(body, x - 1, 27, 10.122)
        if i == 0:
            p.disk(col, x - 4, 29, 8.419)
            p.disk(cream0, x - 4, 26, 1.559)
        if i == 1:
            p.line(yellow, 1.074, (x - 12, 23), (x + 11, 30))
            p.disk(cream0, x - 8, 32, 1.862)
        if i == 2:
            p.disk("224164", x + 6, 21, 4.162)
        p.fill(
            "132440",
            [
                (x - 17, 9),
                (x - 16, 21),
                (x - 7, 16),
                (x + 7, 18),
                (x + 16, 23),
                (x + 17, 9),
            ],
        )
        p.text(cream0, word, x, 42, 24, 5.18, slant=0.128)
        for j in range(3):
            p.rect(cream0, x, 6.8 - 1.326 * j, 22 - j * j * 1.699, 0.66)


def orbit_cinema():
    edit(
        "Hand-lettered a stepped marquee with a working double door and a rotating, banded Saturn above it. Three little space-travel posters share their print sheet with the picture inside. The walk-up counter reserves a slot for a replacement neon arrow."
    )
    orbit_card()
    w = 12.017
    d = 10.021
    rose = "be3f57"
    ribbon = "e76463"
    purple = "503266"
    frame = "2e2852"
    light = "Effce6d"
    plinth(w, d, 0.216, corbel)
    front = [
        swing_pair(
            0,
            3.533,
            0,
            2.756,
            purple,
            gesso,
            "Lobby",
            "Tickets",
            True,
            kind="pedestrian",
        )
    ]
    level(w, d, 0.216, 6.53, rose, [front, [], [], []], cornice=gesso)
    for j, len0 in four_sides(w, d):
        if j:
            base_box(len0, 0.179, 6.768, 0.021)
            box((0, -0.056, 0.496), (len0, 0.219, 0.824), frame, 0.043)
            if j == 2:
                for s in sides:
                    for n in range(4):
                        z = 2.373 + n * 0.676
                        box(
                            (s * 3.719, -0.071, z),
                            (3.446 - 0.684 * n, 0.146, 0.156),
                            ticket,
                            0.021,
                        )
                    for i in range(7):
                        box(
                            (s * 4.718, -0.066, 1.173 + i * 0.163),
                            (1.797, 0.164, 0.107),
                            frame,
                            0.024,
                        )
                disk((0, -0.111, 3.725), 1.886, 0.273, frame, n=21, b=0.051)
                ring((0, -0.214, 3.725), 1.667, 0.086, gilt, F, n=21, k=6)
                star((0, -0.241, 3.725), 1.412, ribbon, depth=0.119)
                star((0, -0.297, 3.725), 0.837, light, depth=0.063)
                continue
            for x in row(3, (len0 - 0.047) / 3):
                box((x, -0.107, 3.449), (2.762, 0.218, 4.136), purple, 0.077)
            for i, x in enumerate(row(3, (len0 - 0.047) / 3)):
                plate(
                    (x, -0.222, 3.454),
                    2.342,
                    3.551,
                    0.067,
                    0.052,
                    edge=brass,
                    region=((i if j == 1 else 2 - i) * 33.33333 + 1.2, 1.2, 30.9, 47.6),
                )
                box((x, -0.194, 5.492), (2.907, 0.424, 0.159), ticket, 0.037)
                box((x, -0.317, 5.381), (2.371, 0.142, 0.103), light, 0.021)
        else:
            for s in sides:
                x = s * 5.361
                box((x, -0.309, 3.476), (1.216, 0.966, 6.75), purple, 0.113)
                for u in sides:
                    box(
                        (x + u * 0.473, -0.794, 3.479),
                        (0.063, 0.086, 6.513),
                        light,
                        0.019,
                    )
                for i in range(3):
                    star((x, -0.861, 1.423 + i * 1.873), 0.434, gilt, depth=0.178)
                base_box(4.233, 0.342, 6.731, 0, s * 3.892)
                box((s * 3.429, -0.083, 1.573), (2.019, 0.239, 1.994), frame, 0.041)
                with at((s * 3.429, -0.228, 1.727)):
                    frame_lite(1.794, 1.524, ticket, 2, 1, 0.206, duskglass)
                box((s * 3.429, -0.417, 0.903), (2.334, 1.136, 0.206), ticket, 0.021)
            dropoff("Arrow", (3.431, -0.672, 1.006), 260)
            box((0, -0.946, 3.584), (10.293, 2.586, 0.591), rose, 0.131)
            box((0, -0.991, 3.808), (10.718, 2.736, 0.118), ticket, 0.051)
            box((0, -1.033, 3.396), (10.418, 2.619, 0.183), ticket, 0.057)
            for x in row(22, 0.45):
                ell((x, -2.283, 3.617), 0.083, light, n=8, m=5)
            for wid, h in [(8.842, 4.136), (8.217, 4.893), (7.387, 5.738)]:
                box((0, -0.777, h), (wid, 1.319, 1.411), ribbon, 0.161, k=2)
            box((0, -1.371, 5.152), (8.147, 0.666, 2.371), purple, 0.228, k=3)
            box((0, -1.729, 5.141), (7.794, 0.219, 2.091), frame, 0.149)
            enamel((0, -1.832, 5.182), "ORBIT", 1.115, light, track=2.38, width=6.178)
            for s in sides:
                for x in row(17, 0.428):
                    ell((x, -1.812, 5.141 + s * 0.874), 0.086, light, n=8, m=5)
    with at((0, -d * 0.5, 0)):
        step13(4.743, 1, 0.188, 0.794)
    with part("Roof", (0, 0, 6.875)):
        box((0, 0, 6.858), (w + 0.389, d + 0.368, 0.396), purple, 0.064)
        for j, length in four_sides(w + 0.088, d + 0.107):
            box((0, 0, 7.119), (length + 0.193, 0.392, 0.368), gesso, 0.049)
            box((0, -0.189, 7.116), (length, 0.062, 0.122), rose, 0.016)
        cyl((0, 0, 7.891), 1.932, 1.824, frame, r2=0.994, n=21, b=0.021)
        cyl((0, 0, 8.273), 1.482, 0.237, brass, n=22, b=0.029)
        cyl((0, 0, 8.833), 1.241, 0.077, riveriron, n=22, b=0.009)
        with part("Orbit", (0, 0, 11.939)), at((0, 0, 11.939)):
            with at(rot=(-0.177, -0.439, 0)):
                oval_form(
                    O,
                    (3.187, 3.187, 2.856),
                    gloss("e27957"),
                    n=29,
                    m=17,
                    shade=lambda q: mix(
                        gloss("d4464b"),
                        gloss("ffb866"),
                        0.489 + 0.37 * cos(17 * q.z) + 0.117 * sin(q.z * 41),
                    ),
                )
                for r, t, col in [
                    (4.096, 0.171, ticket),
                    (4.459, 0.169, gesso),
                    (4.941, 0.283, ribbon),
                    (5.238, 0.068, light),
                ]:
                    ring(O, r, t, col, n=46, k=8)
                for s in sides:
                    cyl((0, s * 4.052, 0), 0.061, 1.974, brass, Y, n=8)
                ell((4.463, 2.511, 0.218), 0.351, porcelain, n=11)
            cyl((0, 0, -2.733), 0.617, 0.656, frame, n=14)
    motion("Orbit", "y")
    animate("Orbit", 11.4)
    animate("Lobby_A", 0.063, start=-42, wave=42)
    # Two banks separated by a clear aisle face the interior screen.
    for s in sides:
        for j in range(3):
            y = -1.889 + j * 1.391
            for x in range(4):
                with at(
                    (s * (1.391 + x * 1.129), y, 0.216), rot=(0, 0, P), scale=0.878
                ):
                    bleacher(rose)
    plate(
        (0, 4.861, 3.476),
        9.017,
        4.449,
        0.167,
        0.142,
        edge=frame,
        region=(0.5, 50.3, 99, 49.3),
    )
    for s in sides:
        for i in range(5):
            cyl((s * (4.681 + 0.243 * i), 4.323, 3.414), 0.187, 6.433, "F863158", n=9)
    socket("Entry", (0, -7.286, 0))


def gallery_ring(w, d, h, c, belt, edge):
    # Curtain wall and two deep cornices, all following the same rounded corners.
    def shell(w, d, z, t, c):
        loops = []
        for u, j in [(0.043, 0), (0, 0.052), (0, t - 0.052), (0.077, t)]:
            loops.append([(x, y, z + j) for x, y in rim(w - u, d - u, 0.872, n=6)])
        skin(loops, c)

    shell(w, d, 0, 0.877, c)
    shell(w - 0.523, d - 0.523, 0.816, h - 2.036, belt)
    shell(w + 0.039, d + 0.039, h - 1.282, 1.282, c)
    shell(w - 0.041, d - 0.031, 0.877, 0.141, edge)
    shell(w + 0.149, d + 0.149, h - 0.334, 0.134, edge)
    for i, length in four_sides(w - 0.462, d - 0.462):
        n = max(3, round((length - 1.56) / 1.562))
        for x in row(n + 1, (length - 1.617) / n):
            box((x, -0.011, h * 0.511), (0.123, 0.161, h - 1.056), edge, 0.027)


def museum():
    edit(
        "Stacked three canted galleries on a recessed glass lobby. Deep cornices follow the rounded corners all the way round. A vermilion ribbon loops through a second steel ring. The forecourt's revolving dais takes the great fossil skull."
    )
    w = 14.118
    d = 9.669
    # A shared podium projects past the right edge for travelling exhibits.
    with at((0.432, 0, 0)):
        plinth(16.66, 11.774, 0.641, c="Nbab0a2")
        base_box(16.771, 11.786, 0.639)
    with at((0, -5.882, 0)):
        step13(5.229, 4, 0.16, 0.388)
    with at((0, 0.712, 0.636)):
        gallery_ring(w - 0.217, d, 4.031, porcelain, "3f7685", navy)
        for j, len0 in four_sides(w - 0.29, d - 0.044):
            base_box(len0, 0.194, 3.889)
        with at((0, -d / 2 - 0.427, 0)):
            box((0, 0, 1.723), (3.457, 0.857, 3.477), navy, 0.066)
            for s in sides:
                with at((s * 0.739, -0.482, 1.461)):
                    frame_lite(1.492, 2.742, gesso, 2, 1, 0.116, "3b7f8d")
                    box((0, -0.073, -0.264), (1.362, 0.142, 0.111), brass, 0.008)
                    box(
                        (-0.526 * s, -0.198, -0.271),
                        (0.087, 0.206, 0.635),
                        ticket,
                        0.024,
                    )
            box((0, -0.478, 3.355), (4.443, 0.136, 0.93), vermilion, 0.073)
            enamel((0, -0.538, 3.347), "MUSEUM", 0.529, gesso, width=3.571)
            box((0, -0.157, 3.961), (5.627, 2.467, 0.174), porcelain, 0.016)
    # The load-bearing spine remains visible in the narrow spaces between the wings.
    cyl((0, 0.423, 6.437), 3.112, 12.342, riveriron, n=13, b=0.086)
    for i, (x, y, z, rx, ry, rz, w, d, c, edge) in enumerate(
        [
            (
                -0.362,
                0.361,
                3.967,
                0.058,
                0.124,
                -0.138,
                13.824,
                9.347,
                butterstone,
                rustred,
            ),
            (
                0.527,
                0.832,
                7.282,
                -0.097,
                -0.065,
                0.267,
                12.924,
                8.541,
                "3c9390",
                porcelain,
            ),
            (
                -0.428,
                0.637,
                10.827,
                0.074,
                0.177,
                -0.312,
                11.234,
                8.182,
                "eca13f",
                "e06e43",
            ),
        ]
    ):
        with at((x, y, z), rot=(rx, ry, rz)):
            gallery_ring(w, d, 4.034, c, "2a4666", edge)
            if i == 2:
                box((0, 0.136, 4.047), (6.391, 4.671, 0.393), navy, 0.071)
                for x1 in row(4, 1.467):
                    with at((x1, 0.136, 4.424), rot=(0, -0.248, 0)):
                        box(O, (1.536, 4.347, 0.234), glass_blue, 0.032)
                        for t in sides:
                            box(
                                (0, t * 2.171, 0.063),
                                (1.626, 0.095, 0.274),
                                gesso,
                                0.012,
                            )
                        for u in [-1, 0, 1]:
                            box((0, u, 0.097), (1.511, 0.066, 0.119), riveriron, 0.011)
        with at((x, y, z), rot=(0, 0, rz)):
            base_box(w, d, 3.976)
    for s in sides:
        x = 5.417 * s
        with at((x, -7.583 if s > 0 else -6.493, 0)):
            cyl((0, 0, 0.281), 2.469, 0.562, "Naba9a2", n=20, b=0.048)
            cyl((0, 0, 0.616), 2.342, 0.162, porcelain, n=20, b=0.041)
            post_box(O, 2.442, 0.697)
            if s < 0:
                with at((-0.201, -0.309, 2.824), rot=(0.414, 0.112, -0.536)):
                    ring(O, 1.995, 0.217, gloss("da452c"), F, n=30, k=10)
                with at((0.413, 0.172, 2.733), rot=(-0.211, 0.112, 0.734)):
                    ring(O, 1.843, 0.189, brass, F, n=26, k=8)
                box((0, 0, 0.971), (2.19, 1.941, 0.564), navy, 0.061)
            else:
                cyl((0, 0, 0.932), 1.973, 0.471, navy, n=22, b=0.042)
                with part("Exhibit", (0, 0, 1.174)):
                    cyl((0, 0, 1.257), 1.923, 0.158, vermilion, n=28, b=0.037)
                    dropoff("Fossil", (0, 0, 1.336), 334)
                motion("Exhibit", "y")
                animate("Exhibit", 12.21)
    socket("Entry", (0, -7.979, 0))


def star_daisy(p, h, r, center, petals):
    with at(p):
        stem = V((0.153 * sin(h * 3), -0.173, h))
        stick(O, stem, 0.044, "437448", 0.026, n=7)
        for j in range(7):
            a = j * 2.398
            v = stem * (0.163 + j * 0.093)
            petal(
                v,
                v + radial(a, 0.613, 0.308),
                0.161,
                "U579448",
                radial(a, -1, 1),
                0.183,
            )
        with at(stem, rot=(1.311, 0.146 * sin(h), -0.234 * cos(3 * h))):
            ell(O, (r * 0.437, r * 0.437, r * 0.262), center, n=11, m=7)
            for j in range(13):
                a = T * j / 13
                petal(
                    radial(a, r * 0.202),
                    radial(a, r, r * 0.223 * sin(a * 3)),
                    r * 0.189,
                    stain(petals, 0.094),
                    Z,
                    0.213,
                    0.427,
                )


def palmetto13(p, h, r):
    with at(p):
        flute(
            [
                (0, 0, 0),
                (-0.173, 0.096, h * 0.313),
                (0.194, 0.103, h * 0.853),
                (0, 0, h),
            ],
            [0.184, 0.144, 0.118, 0.114],
            umberbeam,
            n=9,
        )
        for j in range(18):
            t = j / 18
            a = 2.397 * j
            target = radial(a, r * (1.037 - t * 0.689), h + r * (1.41 * t - 0.655))
            leaf_blade(
                (0, 0, h),
                target,
                r * (0.222 - 0.106 * t),
                stain("437941", 0.226),
                up=radial(a, -0.511, 0.913),
                camber=0.232,
                fold=0.37,
                n=5,
                twist=0.12 * cos(4 * a),
            )
        for j in range(4):
            ell(
                radial(j * P / 2, 0.127, h - 0.127),
                (0.183, 0.177, 0.246),
                "d38a42",
                n=8,
                m=5,
            )


def conservatory():
    edit(
        "Glazed a barrel-vaulted arcade between two iron palm houses. The high central span clears the delivery truck. Sculpted sunflowers, broad fronds and citrus-coloured blossoms frame the gates. A stone bench inside takes the cactus collection."
    )
    leafmetal = "235e57"
    lacquer = "2a795f"
    glass = "G71c7ad"
    x0 = 5.726
    w = 5.254
    d = 9.911
    for s in sides:
        x = s * x0
        with at((x, 0, 0)):
            plinth(w, d, 0.286, c="Nbc966e")
            base_box(w, d, 4.946)
            for j, l in four_sides(w, d):
                box((0, 0, 0.569), (l + 0.029, 0.182, 0.744), corbel, 0.018)
                box((0, 0, 0.939), (l + 0.132, 0.252, 0.126), leafmetal, 0.014)
                box((0, 0, 2.887), (l - 0.083, 0.053, 3.969), glass, 0.009)
                box((0, 0, 4.827), (l + 0.148, 0.207, 0.221), leafmetal, 0.019)
                n = round(l / 1.286)
                for q in row(n + 1, (l - 0.041) / n):
                    box((q, 0, 2.887), (0.103, 0.143, 3.781), lacquer, 0.012)
                if j % 2 == 0:
                    pts = [(-w * 0.5, 4.773), (w * 0.5, 4.773), (0, 6.931)]
                    poly(pts, 0, 0.054, glass, F)
                    for g in range(-2, 3):
                        beam(
                            (0, 0, 4.839),
                            (g * 0.737, 0, 6.926 - abs(g) * 0.593),
                            0.104,
                            leafmetal,
                            0.01,
                        )
                    disk((0, -0.07, 4.921), 0.384, 0.173, brass, n=13)
                    star(
                        (0, -0.189, 4.938),
                        0.331,
                        gesso,
                        depth=0.116,
                        points=7,
                        ratio=0.52,
                    )
            for u in sides:
                p = (u * (w / 2 + 0.117), 4.688)
                beam((p[0], -5.078, p[1]), (p[0], 5.078, p[1]), 0.159, leafmetal)
                pts = []
                for q in row(8, 1.44):
                    beam((p[0], q, p[1]), (0, q, 6.971), 0.142, leafmetal, 0.017)
                    pts.append([(p[0], q, p[1]), (0, q, 6.971)])
                surface(pts, glass, reverse=s > 0, back=glass, thickness=0.042)
            box((0, 0, 6.939), (0.263, 10.307, 0.219), leafmetal, 0.022)
            for y in [-3.762, 0.211, 3.442]:
                palmetto13((s * 0.843, y, 0.268), 3.742 + 0.273 * cos(y), 1.577)
            for j in range(7):
                y = -3.818 + j * 1.29
                if s == 1 and abs(j - 3) < 2:
                    continue
                with at((-1.061 * s, y, 0.258)):
                    cyl((0, 0, 0.441), 0.491, 0.881, terracotta, r2=0.619, n=9, b=0.018)
                    star_daisy(
                        (0, 0, 0.845),
                        1.688 + 0.579 * sin(j * 5),
                        0.722,
                        "a96a29",
                        "e86a3d",
                    )
            with at((0, -5.532, 0)):
                box((0, 0, 0.372), (4.811, 1.254, 0.744), patina, 0.041)
                box((0, 0, 0.757), (4.913, 1.279, 0.137), gesso, 0.029)
                box((0, 0, 0.824), (4.719, 1.124, 0.054), umberbeam, 0.024)
                for j, xx in enumerate(row(5, 0.926)):
                    star_daisy(
                        (xx, 0.163 * sin(j), 0.833),
                        1.239 + 0.866 * (0.976 + 0.648 * sin(3.717 * j)),
                        0.627,
                        "7b4327",
                        "f2bb2f",
                    )
                base_box(4.849, 1.265, 0.842)
            if s == 1:
                box((-1.034, 0.029, 0.597), (1.892, 2.341, 0.631), "N977963", 0.021)
                box((-1.034, 0, 0.942), (2.024, 2.358, 0.111), sillstone, 0.021)
                dropoff("Collection", (-1.034, 0, 0.9975), 324)
            else:
                mast((0.046, -4.641, 6.889), 2.034, "Ff9af32", 1.181)
    # Spanning ribs arch from one house to the other above the road.
    rows = []
    for j in range(8):
        y = -4.954 + j * 1.414
        profile = [
            (3.267 * cos(P * i / 20), y, 4.667 + 2.991 * sin(P * i / 20))
            for i in range(21)
        ]
        tube(profile, 0.112, leafmetal, n=8)
        rows.append(profile)
        if j in [0, 7]:
            box((0, y, 4.736), (6.571, 0.197, 0.244), leafmetal, 0.017)
            for k in range(1, 10):
                beam((0, y, 4.743), profile[2 * k], 0.086, leafmetal, 0.014)
            with at((0, y, 5.543), rot=(0, 0, 0 if j == 0 else P)):
                disk(O, 1.382, 0.437, leafmetal, n=27, b=0.037)
                clock13(
                    (0, -0.251, 0), 1.16, brass, gesso, "Blooms" if j == 0 else None
                )
    surface(rows, glass, back=glass, thickness=0.049)
    for i in [4, 10, 16]:
        beam(rows[0][i], rows[-1][i], 0.104, leafmetal, 0.013)
    base_box(6.466, 9.907, 0.326, 4.511)
    crossing(6.798, 5.693, 4.056)


def brass_crown():
    edit(
        "Staggered three banks of cobalt windows under a crown of folded brass. The entrance is lit from below by a ribbed canopy. At the right an open hotel lift raises a chandelier, paying in both cables as it climbs."
    )
    gold0 = "cf8841"
    bright = gloss("eab44e")
    plaster0 = "eed5a5"
    panel = "203553"
    plinth(10.912, 10.714, 0.362, c="N9b887c")
    with at((0, -5.357, 0)):
        step13(4.992, 2, 0.179, 0.431)
    # Bay spacing stays constant as the floor plate draws in towards the spire.
    for j, (w, d, z, h, n) in enumerate(
        [
            (10.681, 10.418, 0.359, 19.336, 6),
            (8.384, 8.732, 19.631, 5.555, 2),
            (5.918, 6.167, 25.179, 5.773, 2),
        ]
    ):
        box((0, 0, z + h * 0.5), (w, d, h), panel, 0.123)
        base_box(w, d, h, z)
        for k, l in four_sides(w, d):
            div = (7, 5, 3)[j]
            dx = (l - 0.577) / div
            hz = (h - 0.492) / n
            for i, x in enumerate(row(div, dx)):
                for q in range(n):
                    if k == 0 and j == 0 and abs(x) < 2.143 and q == 0:
                        continue
                    y = -0.04
                    tone0 = mix(
                        "2b5671",
                        "385e86",
                        0.553 + 0.441 * sin(i * 6.691 + q * 1.617 + k),
                    )
                    box(
                        (x, y, z + 0.212 + hz * (q + 0.51)),
                        (dx - 0.249, 0.192, hz - 0.444),
                        tone0,
                        0,
                    )
                    box(
                        (x, -0.139, z + 0.064 + hz * (q + 0.767)),
                        (dx - 0.223, 0.069, 0.091),
                        panel,
                        0,
                    )
                    box(
                        (x, -0.064, z + 0.351 + hz * q),
                        (dx - 0.042, 0.214, 0.118),
                        brass,
                        0,
                    )
            for i, x in enumerate(row(div + 1, dx)):
                if j == 0 and k == 0 and abs(x) < 1.162:
                    bottom = z + 3.351
                else:
                    bottom = z
                tip = z + h - 0.397
                box(
                    (x, -0.121, (bottom + tip) / 2),
                    (0.262, 0.354, tip - bottom),
                    plaster0,
                    0.019,
                )
                box(
                    (x, -0.288, (bottom + tip) / 2),
                    (0.091, 0.065, tip - bottom - 0.13),
                    brass,
                    0.006,
                )
                box((x, -0.139, tip), (0.421, 0.412, 0.784), gold0, 0.041)
            box((0, -0.113, z + h - 0.097), (l + 0.449, 0.371, 0.289), brass, 0.016)
            box((0, -0.074, z + h - 0.417), (l + 0.317, 0.286, 0.327), corbel, 0.023)
            if j > 0:
                for s in sides:
                    box(
                        (s * (l / 2 - 0.611), -0.692, z - 0.217),
                        (1.296, 1.126, 0.961),
                        brass,
                        0.063,
                    )
                    box(
                        (s * (l / 2 - 0.611), -0.679, z + 0.321),
                        (1.039, 0.933, 0.316),
                        plaster0,
                        0.029,
                    )
            if j == 2:
                for x in row(5, 1.021):
                    top = 4.711 - 1.323 * abs(x)
                    with at((x, -0.091, z + h)):
                        poly(
                            [
                                (-0.543, -0.168),
                                (-0.547, top * 0.598),
                                (0, top),
                                (0.546, top * 0.598),
                                (0.536, -0.147),
                            ],
                            0,
                            0.384,
                            bright,
                            F,
                        )
                        poly(
                            [
                                (-0.278, -0.097),
                                (-0.271, top * 0.523),
                                (0, top * 0.766),
                                (0.271, top * 0.521),
                                (0.277, -0.097),
                            ],
                            0.204,
                            0.109,
                            brass,
                            F,
                        )
    # Brass sunburst, statuary urns, canopy and street-level glazing.
    with at((0, -5.247, 0.349)):
        box((0, -0.03, 1.736), (4.052, 0.469, 3.442), brass, 0.087)
        for x in row(4, 0.924):
            with at((x, -0.317, 1.397)):
                frame_lite(0.962, 2.772, brass, 1, 2, 0.112, glass_blue)
        box((0, -0.843, 3.077), (5.362, 2.831, 0.349), midnight, 0.087)
        box((0, -2.122, 3.279), (4.941, 0.247, 0.464), navy, 0.029)
        for i in range(3):
            box(
                (0, -2.204, 3.137 + i * 0.159),
                (5.271 - i * 0.146, 0.372, 0.128),
                bright,
                0.029,
            )
        for s in sides:
            arc_post((s * 2.394, -1.832, -0.334), 0.134, 3.391, brass)
            lantern13((s * 2.394, -1.832, 3.181), 0.196)
        with at((0, -0.314, 4.901)):
            disk(O, 1.178, 0.331, brass, F, n=18)
            disk((0, -0.147, 0), 1.058, 0.167, navy, F, n=19)
            poly(
                [
                    (-0.714, -0.311),
                    (-0.851, 0.537),
                    (-0.284, 0.056),
                    (0, 0.734),
                    (0.254, 0.061),
                    (0.823, 0.541),
                    (0.686, -0.311),
                ],
                0.236,
                0.126,
                bright,
                F,
            )
            box((0, -0.25, -0.499), (1.489, 0.154, 0.156), bright, 0.029)
    hip_roof(
        5.411,
        5.612,
        30.885,
        3.397,
        "bb6841",
        flat=0.069,
        e=0.071,
        edge=gold0,
        style="seam",
        name=None,
    )
    cyl((0, 0, 34.871), 0.151, 4.452, brass, n=13, r2=0.064)
    ell((0, 0, 37.072), 0.234, "Efe5b33", n=12)
    # The car travels inside a pair of I-beam guide rails. Cable ends follow
    # the car roof at one metre of take-up per metre of ascent.
    x = 7.378
    h = 25.561
    with at((x, 0, 0)):
        for s in sides:
            box((-1.604, s * 1.623, h * 0.5), (0.277, 0.297, h), navy, 0.032)
            box((1.458, s * 1.629, h * 0.5), (0.266, 0.277, h), navy, 0.024)
            for i in range(7):
                z = 1.214 + i * 3.921
                beam((-4.141, s * 1.626, z), (1.542, s * 1.626, z), 0.18, gold0, 0.021)
        box((0, 0, h + 0.2565), (3.501, 3.857, 0.513), brass, 0.057)
        box((0, 0, h + 0.641), (2.679, 3.146, 0.467), navy, 0.034)
        ropes = []
        for s, key in [(-1, "LineA"), (1, "LineB")]:
            with part(key, (s * 0.793, 0, h)):
                length = h - 2.978
                cyl(
                    (s * 0.793, 0, h - 0.5 * length),
                    0.047,
                    length - 0.019,
                    gun,
                    n=10,
                    b=0,
                )
            ropes.append(dict(driver="Lift", cable=key, length=length))
        with part("Lift", O):
            for s in sides:
                box((s * 1.327, 0, 1.561), (0.186, 2.775, 2.747), riveriron, 0.019)
                for y in [-1.29, 1.29]:
                    box((s * 1.389, y, 1.514), (0.156, 0.181, 2.897), bright, 0.028)
                for j in range(6):
                    box(
                        (s * 1.402, 0, 0.413 + j * 0.287),
                        (0.089, 2.361, 0.134),
                        brass,
                        0.021,
                    )
            box((0, 0, 0.166), (2.862, 2.911, 0.294), navy, 0.049)
            box((0, 0, 0.337), (2.581, 2.911, 0.126), plaster0, 0.021)
            box((0, 0, 2.867), (2.869, 2.886, 0.222), brass, 0.029)
            box((0, 1.357, 1.617), (2.761, 0.19, 2.559), panel, 0.017)
            base_box(2.891, 2.911, 0.398, 0.019, node="Lift")
            dropoff("Crystal", (0, 0, 0.4), 246)
        motion("Lift", "y", [0, 22.363], "slide")
        note(falls=ropes)
        animate("Lift", 0.033, start=11.12, wave=11.12, phase=-0.25)
    socket("Entry", (0, -7.731, 0))
