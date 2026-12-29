"""The walk from Riverton tram stop to the bakery. Shared transit lettering,
route colours and station names carry across signs, shelters, maps and tickets."""

from streetscape import *
from waymarks import bone, bottle, vermilion, lake, asphalt
from lamplight import lamp_base, patina, hood
from signwriting import enamel

caramel = "Bbf7041"
municipal = "M235d5a"
line_red = "bc413b"


def promenade():
    edit(
        "Rolled the seat slats over the front rail and curved the back uprights away from the sitter. Sculpted cast arms return in a loop with a brass boss. Two sitting points are on the boards."
    )
    for s in sides:
        with at((0.823 * s, 0, 0)):
            for t in sides:
                foot = (0, t * 0.252, 0.032)
                box(foot, (0.104, 0.161, 0.064), municipal, 0.015)
                curl(
                    [
                        foot,
                        (0, t * 0.167, 0.131),
                        (0, t * 0.12, 0.254),
                        (0, t * 0.16, 0.406),
                    ],
                    0.041,
                    municipal,
                    k=6,
                    n=9,
                )
                for j in sides:
                    cyl((0, t * 0.252 + j * 0.048, 0.067), 0.016, 0.018, brass, n=6)
            tube(
                [
                    (0, -0.266, 0.369),
                    (0, -0.193, 0.417),
                    (0, 0.162, 0.41),
                    (0, 0.265, 0.456),
                    (0, 0.302, 0.734),
                    (0, 0.382, 1.031),
                ],
                0.037,
                municipal,
                n=9,
            )
            curl(
                [
                    (0, 0.311, 0.731),
                    (0, -0.131, 0.716),
                    (0, -0.389, 0.744),
                    (0, -0.292, 0.514),
                    (0, -0.031, 0.5),
                    (0, -0.109, 0.714),
                ],
                0.027,
                municipal,
                k=17,
                n=9,
            )
            box((0, 0.057, 0.729), (0.086, 0.361, 0.048), caramel, 0.02, (-0.024, 0, 0))
            cyl((0.03 * s, -0.204, 0.574), 0.038, 0.042, brass, X, n=10)
            stick((0, -0.216, 0.553), (0, -0.263, 0.384), 0.024, municipal)
            blocker((0, 0, 0.237), (0.078, 0.373, 0.423))
    for j in range(5):
        y = -0.212 + j * 0.101
        box(
            (0, y, 0.466 - 0.011 * j * (4 - j) / 4),
            (1.999, 0.093, 0.054),
            tone(caramel, [1.08, 1, 0.92, 0.96, 1.04][j]),
            0.01,
            (0.091 - 0.054 * j, 0, 0),
        )
    box(
        (0, -0.293, 0.416),
        (1.998, 0.085, 0.053),
        tone(caramel, 0.92),
        0.01,
        (0.849, 0, 0),
    )
    for j in range(4):
        z = 0.552 + 0.14 * j
        y = 0.218 + 0.026 * j + 0.004 * j * j
        a = -0.105 - 0.071 * j
        box(
            (0, y, z),
            (2.003, 0.057, 0.129),
            tone(caramel, [0.912, 1, 0.96, 1.035][j]),
            0.012,
            (a, 0, 0),
        )
        for s in sides:
            disk((s * 0.821, y - 0.03, z), 0.015, 0.012, brass, n=8)
    cyl((0, 0, 0.371), 0.031, 1.673, municipal, X, n=10)
    for s in sides:
        place_seat("SeatL" if s < 0 else "SeatR", (0.394 * s, -0.027, 0.484))
    blocker((0, -0.016, 0.452), (1.996, 0.515, 0.078))
    blocker((0, 0.258, 0.772), (1.991, 0.078, 0.544), (-0.211, 0, 0))


def garden_settle():
    edit(
        "Carved two open pier legs with a round haunch, a limestone edge and a row of short honey oak planks. A blue and ochre compass rosette marks the far ends of the seat."
    )
    c = "Qdfbc8e"
    for s in sides:
        with at((s * 0.778, 0, 0)):
            box((0, 0, 0.053), (0.373, 0.692, 0.106), c, 0.016)
            outline = [
                (-0.306, 0.061),
                (-0.253, 0.203),
                (-0.293, 0.321),
                (0.293, 0.321),
                (0.253, 0.203),
                (0.306, 0.061),
            ]
            with at(rot=SIDE):
                cutout(outline[::-1], [oval(0, 0.19, 0.136, 0.076, 16)], 0.25, c)
            box((0, 0, 0.312), (0.373, 0.664, 0.065), c, 0.015)
        with at((s * 1.058, 0, 0.531)):
            box(O, (0.218, 0.742, 0.224), c, 0.041)
            disk((0, -0.376, 0), 0.078, 0.019, "J204964", b=0.005, n=18)
            star((0, -0.39, 0), 0.07, brass, 0.014, 8, 0.41)
            disk((0, -0.4, 0), 0.023, 0.012, sky, n=9)
        blocker((s * 0.778, 0, 0.19), (0.336, 0.548, 0.379))
    box((0, 0, 0.371), (2.327, 0.708, 0.123), c, 0.024)
    for j, x in enumerate(row(11, 0.167)):
        box(
            (x, 0, 0.468),
            (0.151, 0.716, 0.081),
            tone(board(honey), [0.91, 0.81, 0.92, 0.98][j % 4]),
            0.014,
        )
        for s in sides:
            cyl((x, 0.264 * s, 0.508), 0.013, 0.008, brass, n=7, b=0)
    for s in sides:
        place_seat("SeatL" if s < 0 else "SeatR", (0.466 * s, -0.033, 0.5085))
    blocker((0, 0, 0.41), (2.327, 0.7, 0.196))


def route_board(a, line, hue):
    # Left half of the atlas. Vertical station list with interchange bubbles.
    a.rect(bone, 25, 50, 50, 100)
    a.rect(hue, 25, 89, 50, 22)
    a.text(bone, line, 24.8, 88.7, 38, 9.16, 2.08)
    a.line(hue, 2, (9, 12), (9, 71))
    for j, text in enumerate(["FERRY", "MILL", "MARKET", "ORCHARD", "HILL"]):
        y = 69 - 14 * j
        a.disk(asphalt, 9, y, 3.4)
        a.disk(bone if j != 2 else gold, 9, y, 2.32)
        a.text(asphalt, text, 15 + len(text) * 2.04, y, len(text) * 4.08, 5.33, 2.22)
    a.rect(hue, 25, 2.16, 47, 1.45)


def shelter():
    edit(
        "Shaped the rain roof as a shallow arch with continuous ribs and a projecting drip edge. Three sitting points, banded glazing and an illustrated route board leave the entrance clear. The lamp is tucked under the canopy."
    )
    a = Print(bone, 512)
    route_board(a, "LINE 8", lake)
    a.rect(lake, 75, 50, 50, 100)
    a.text(bone, "BUS", 75, 91, 35, 10)
    a.text(bone, "8", 75, 68, 23, 25)
    a.rect("f4ae3a", 75, 24, 47, 15)
    a.text(asphalt, "RIVERTON", 75, 24, 43, 10, 1.34)
    a.rect(bone, 75, 42, 48, 12.06)
    a.text(lake, "QUAY", 75, 42, 44, 8.54, 2.19)
    for x in [-2.151, 2.151]:
        for y in [-0.892, 0.892]:
            box((x, y, 1.284), (0.126, 0.126, 2.568), municipal, 0.019)
            box((x, y, 0.088), (0.196, 0.195, 0.176), gun, 0.012)
        blocker((x, 0, 1.249), (0.118, 1.821, 2.498))
        box((x, 0, 1.445), (0.048, 1.703, 2.097), "G89c4c2", 0.008)
        for z, h in [(0.316, 0.278), (0.897, 0.051), (2.444, 0.121)]:
            box((x, 0, z), (0.104, 1.802, h), patina, 0.007)
        box((x, 0, 1.192), (0.059, 1.743, 0.052), gold, 0.006)
    for x in [-0.916, 0.93]:
        box((x, 0.892, 1.322), (0.092, 0.106, 2.536), patina, 0.011)
    for x, w in [(-1.54, 1.168), (0, 1.792), (1.538, 1.168)]:
        box((x, 0.892, 1.403), (w, 0.037, 2.051), "G86c1c4", 0.005)
    for z, h in [(0.305, 0.229), (0.92, 0.063), (2.383, 0.125)]:
        box((0, 0.892, z), (4.312, 0.104, h), patina, 0.01)
    box((0, 0.892, 1.192), (4.251, 0.049, 0.052), gold, 0.004)
    blocker((0, 0.892, 1.297), (4.31, 0.122, 2.423))
    # Roof keeps headroom under the central rib.
    for x in [-2.151, -0.916, 0.93, 2.151]:
        tube(
            [
                (x, 1.043 - 2.242 * i / 12, 2.471 + 0.229 * sin(P * i / 12))
                for i in range(13)
            ],
            0.057,
            municipal,
            n=7,
        )
    for j, x in enumerate(row(9, 0.526)):
        strip(
            [
                (x, 1.042 - 2.251 * i / 16, 2.554 + 0.233 * sin(P * i / 16))
                for i in range(17)
            ],
            0.525,
            0.061,
            tone("M328784", 0.99 + 0.03 * (j % 2)),
        )
    for y in [-1.19, 1.02]:
        box((0, y, 2.549), (4.783, 0.096, 0.141), municipal, 0.014)
    box((0, -0.962, 2.547), (4.432, 0.112, 0.173), municipal, 0.017)
    with part("Strip", (0, -0.916, 2.434)):
        box((0, -0.962, 2.448), (2.017, 0.081, 0.049), "Lffebbd", 0.014)
        bulb("Light", (0, -0.848, 2.412), "ffdb96", 1.912, 4.832, (0, 0.32, 0.1), 53)
    blocker((0, 0, 2.641), (4.71, 2.231, 0.254))
    for j in range(3):
        y = 0.179 + j * 0.196
        box(
            (0.5, y, 0.459),
            (2.858, 0.186, 0.054),
            tone(caramel, 0.92 + 0.041 * j),
            0.015,
        )
        box(
            (0.5, 0.692 + j * 0.019, 0.622 + 0.159 * j),
            (2.858, 0.051, 0.132),
            tone(caramel, 1 - 0.04 * j),
            0.012,
            (-0.119, 0, 0),
        )
        x = 0.5 + (j - 1) * 0.913
        place_seat(f"Seat{j+1}", (x, 0.334, 0.486))
    for x in [-0.567, 1.602]:
        box((x, 0.367, 0.236), (0.084, 0.386, 0.411), municipal, 0.012)
        box((x, 0.367, 0.023), (0.148, 0.437, 0.046), gun, 0.009)
        tube(
            [
                (x, 0.077, 0.407),
                (x, 0.717, 0.409),
                (x, 0.736, 0.603),
                (x, 0.779, 0.964),
            ],
            0.043,
            gun,
            n=7,
        )
        blocker((x, 0.361, 0.218), (0.089, 0.412, 0.43))
    blocker((0.5, 0.371, 0.453), (2.874, 0.562, 0.073))
    plate(
        (-1.534, 0.805, 1.438), 0.853, 1.687, 0.129, 0.047, gun, region=(0, 0, 50, 100)
    )
    plate(
        (-1.784, -1.251, 2.463), 0.786, 0.98, 0.111, 0.054, gun, region=(50, 50, 50, 50)
    )
    plate(
        (0.38, -1.239, 2.473), 2.192, 0.454, 0.117, 0.033, gun, region=(50, 15, 50, 18)
    )
    socket("Board", (-1.53, 0.73, 1.438))
    socket("Queue", (-1.261, -0.551, 0.003))
    note(service="8 / Quay")


def tram_post():
    edit(
        "Tied the request stop to the red tram line. The printed list follows Ferry, Mill, Market, Orchard and Hill. A two-sided tram pictogram and electric roof bow identify the route to both platforms."
    )
    a = Print(bone, 512)
    route_board(a, "TRAM 2", line_red)
    for x, y in [(75, 75)]:
        a.disk(line_red, x, y, 23.77, n=64)
        a.rect(bone, 75, 74, 25.1, 22, 4.5)
        a.rect(line_red, 75, 76.55, 20.3, 10.06, 2.12)
        a.rect(bone, 75, 76.34, 1.33, 11)
        a.line(bone, 1.6, (69, 85), (76, 89), (72, 91), (80, 91))
        for s in sides:
            a.disk(line_red, 75 + s * 7.4, 67, 2)
            a.line(bone, 2, (75 + s * 7, 64), (75 + s * 10.62, 58))
        a.rect(bone, 75, 60.73, 17, 1.216)
    a.rect(line_red, 75, 25, 50, 50)
    a.text(bone, "2", 75, 25, 34, 35)
    cyl((0, 0, 1.171), 0.077, 2.342, municipal, n=14)
    lathe(
        O,
        [
            (0.169, 0),
            (0.167, 0.054),
            (0.1, 0.132),
            (0.084, 0.471),
            (0.109, 0.542),
            (0.088, 0.553),
        ],
        gun,
        14,
    )
    for z in [0.724, 2.018]:
        cyl((0, 0, z), 0.089, 0.079, brass, n=12)
        box((0, -0.076, z), (0.711, 0.061, 0.067), gun, 0.008)
    plate(
        (0, -0.151, 1.401),
        0.839,
        1.661,
        0.099,
        0.047,
        municipal,
        region=(0, 0, 50, 100),
    )
    plate(
        (0, 0, 2.831),
        1.054,
        1.054,
        0.152,
        edge=municipal,
        loop=oval(0, 0, 0.527, n=36),
        region=(50, 50, 50, 50),
        back=(50, 50, 50, 50),
    )
    plate(
        (0, -0.046, 2.284),
        0.304,
        0.291,
        0.104,
        0.034,
        municipal,
        region=(50, 0, 50, 50),
    )
    round_post((0, 0, 1.189), 0.083, 2.378)
    round_post((0, 0, 2.831), 0.527, 0.152, Y)
    blocker((0, -0.151, 1.401), (0.839, 0.099, 1.661))
    socket("Board", (0, -0.202, 1.401))
    note(service="2 / Market")


def conductor():
    edit(
        "The ticket machine has a face tilted toward its reader, a fare screen, two fare buttons, a payment slot and a collection recess. A printed ticket slides out through an open mouth."
    )
    a = Print(bone, 384, 384)
    a.rect(bottle, 50, 73, 100, 54)
    a.rect("dce9b6", 50, 70, 95, 34)
    a.text(bottle, "DAY PASS", 50, 78, 73.4, 11)
    a.text(bottle, "2.50", 50, 62, 32, 10)
    a.text(bone, "RIVERTON TRANSIT", 50, 94, 82, 6, 2.1)
    a.rect("ce5c32", 50, 7, 100, 9)
    a.text(bone, "HILL - QUAY", 50, 7, 73, 6)
    a.text(asphalt, "RIVERTON", 50, 32, 84, 11)
    a.text(asphalt, "2.50    DAY PASS", 50, 20, 87, 6)
    c = "Jd48b2e"
    # Recess/rear case. Paper stock is behind the front panel at rest.
    press(
        O,
        [
            (0, 0.792, 0.73, 0.079),
            (0.122, 0.792, 0.73, 0.079),
            (0.15, 0.737, 0.689, 0.059),
        ],
        iron,
        n=3,
    )
    box((0, 0.234, 1.021), (0.819, 0.245, 1.771), c, 0.041)
    for s in sides:
        box((s * 0.368, -0.09, 1.008), (0.098, 0.446, 1.728), c, 0.029)
    box((0, -0.074, 0.434), (0.671, 0.46, 0.592), c, 0.016)
    box((0, -0.077, 1.425), (0.661, 0.451, 0.914), c, 0.014)
    box((0, 0.097, 0.861), (0.682, 0.066, 0.298), ink, 0.011)
    for z, h in [(0.844, 0.181), (0.968, 0.038)]:
        flat_panel((0, -0.282, z), 0.679, h, 0.071, 0.011, gun, n=2)
    box((0, -0.176, 0.753), (0.643, 0.517, 0.024), iron, 0.007)
    flat_panel((0, -0.442, 0.772), 0.656, 0.061, 0.043, 0.014, steel)
    for x in sides:
        box((0.314 * x, -0.364, 0.804), (0.029, 0.166, 0.114), gun, 0.005)
    with part("Ticket", (0, -0.134, 0.941)):
        box((0, -0.185, 0.941), (0.229, 0.261, 0.005), bone, 0.001)
        print_face((0, -0.246, 0.944), 0.223, 0.13, region=(0, 0, 100, 42), axis=Z)
        socket("Tear", (0, -0.314, 0.945))
    flat_panel((0, -0.304, 1.443), 0.594, 0.772, 0.083, 0.061, "M1f4257")
    with at((0, -0.383, 1.629), (-0.141, 0, 0)):
        plate(O, 0.519, 0.291, 0.123, 0.024, iron, region=(0, 46, 100, 54))
    flat_panel((0.126, -0.351, 1.38), 0.202, 0.072, 0.048, 0.012, steel)
    flat_panel((0.126, -0.381, 1.38), 0.143, 0.021, 0.016, 0.006, rubber)
    for j in range(2):
        for k in range(3):
            flat_panel(
                (-0.178 + 0.068 * k, -0.355, 1.388 - j * 0.078),
                0.056,
                0.054,
                0.034,
                0.01,
                bone,
                n=2,
            )
    for x, c in zip([-0.146, 0.146], ["J26876d", "Jbb4537"]):
        flat_panel((x, -0.354, 1.17), 0.217, 0.092, 0.041, 0.031, c)
    plate((0, -0.311, 1.903), 0.814, 0.108, 0.079, 0.017, gun, region=(0, 88, 100, 12))
    box((0, -0.066, 1.991), (0.932, 0.89, 0.103), municipal, 0.029)
    with at((0, 0.359, 0.945), (0, 0, P)):
        flat_panel(O, 0.661, 1.369, 0.023, 0.05, "9d5b32")
        flat_panel((0, -0.011, 0), 0.633, 1.34, 0.019, 0.043, "dd9538")
        flat_panel((-0.202, -0.02, 0.022), 0.091, 0.219, 0.024, 0.027, gun)
        disk((-0.202, -0.032, -0.022), 0.021, 0.014, brass, n=9)
        for k in range(5):
            box((0, -0.019, 0.34 + 0.047 * k), (0.426, 0.021, 0.022), iron, 0.005)
            box(
                (0, -0.026, 0.35 + 0.047 * k),
                (0.456, 0.031, 0.015),
                copper,
                0.004,
                (-0.395, 0, 0),
            )
        for t in sides:
            cyl((0.306, -0.02, 0.447 * t), 0.022, 0.183, gun, n=9)
    motion("Ticket", "z", [0, 0.144], "slide")
    note(clearance=["Ticket"], display_pose={"Ticket": 0.135})
    blocker((0, 0, 0.974), (0.831, 0.653, 1.948))


def time_standard():
    edit(
        "Drew matching clock dials with individual minute divisions. Moving the minute hand drives the hour hand at one twelfth the speed and turns the far hands the other way. Two small downlights pick out the pavement."
    )
    lamp_base(3.153)
    c = municipal
    a = Print(bone, 384)
    a.disk("dbae66", 50, 50, 49.8, n=96)
    a.disk(bone, 50, 50, 44.68, n=96)
    for k in range(60):
        u, v = cos(k * T / 60), sin(k * T / 60)
        r = 37.1 if k % 5 == 0 else 41.2
        a.line(
            bottle,
            1.67 if k % 5 == 0 else 0.54,
            (50 + u * r, 50 + v * r),
            (50 + 42.93 * u, 50 + 42.93 * v),
        )
    for k in range(12):
        v, u = cos(k * T / 12), sin(k * T / 12)
        a.text(
            bottle,
            str(k or 12),
            50 + u * 30.82,
            50 + v * 30.82,
            (6 if 0 < k < 10 else 11.1),
            8.33,
        )
    a.disk(line_red, 50, 50, 5.121)
    pivot = (0, 0, 3.864)
    with at(pivot):
        disk(O, 0.778, 0.29, c, b=0.045, n=36)
        for s in sides:
            with at(rot=(0, 0, 0 if s < 0 else P)):
                lathe(
                    O,
                    [
                        (0.668, 0.116),
                        (0.746, 0.119),
                        (0.756, 0.218),
                        (0.721, 0.251),
                        (0.691, 0.258),
                        (0.662, 0.226),
                    ],
                    brass,
                    n=40,
                    axis=F,
                    cap=False,
                    closed=True,
                )
                print_face((0, -0.147, 0), 1.391, 1.391, oval(0, 0, 0.6955, n=52))
                for j, k in enumerate(["Hour", "Minute"]):
                    depth = 0.169 + 0.034 * j
                    with part(k + ("Rear" if s > 0 else ""), (0, -depth, 0)):
                        with at(
                            (0, -depth, 0), (0, (P / 3 if j == 1 else -P * 0.303), 0)
                        ):
                            with at(rot=axes(F)):
                                cutout(
                                    [
                                        (-0.038, -0.061),
                                        (0.038, -0.061),
                                        (0.026, 0.319 + 0.169 * j),
                                        (0, 0.411 + 0.193 * j),
                                        (-0.026, 0.319 + 0.169 * j),
                                    ],
                                    [oval(0, 0, 0.016, n=12)],
                                    0.017,
                                    line_red if j else asphalt,
                                )
                disk((0, -0.181, 0), 0.011, 0.099, brass, n=10, b=0)
                disk((0, -0.227, 0), 0.038, 0.021, brass, n=14, b=0.003)
                disk((0, -0.248, 0), 0.686, 0.011, "Tddf6ff", n=40, b=0.003)
        for s in sides:
            with at(scale=(s, 1, 1)):
                curl(
                    [
                        (0.043, 0, -0.986),
                        (0.496, 0, -0.657),
                        (1.087, 0, -0.621),
                        (1.074, 0, -0.011),
                        (1.074, 0, -0.506),
                    ],
                    0.038,
                    municipal,
                    k=20,
                    n=9,
                )
                lathe(
                    (1.074, 0, -0.674),
                    [(0.243, 0), (0.237, 0.046), (0.137, 0.099), (0.082, 0.216)],
                    municipal,
                    n=16,
                )
                with part("LampR" if s > 0 else "LampL", (1.074, 0, -0.673)):
                    ell((1.074, 0, -0.681), (0.183, 0.183, 0.104), lamp, n=12, m=6)
                    bulb(
                        "LampR" if s > 0 else "LampL",
                        (1.074, 0, -0.738),
                        "ffda8e",
                        1.58,
                        5.67,
                        (1.22, 0, -3.369),
                        58,
                    )
        lathe(
            O,
            [
                (0.154, 0.751),
                (0.137, 0.812),
                (0.091, 0.857),
                (0.137, 0.926),
                (0.116, 1.027),
                (0.023, 1.145),
            ],
            brass,
            n=12,
        )
    round_post(pivot, 0.757, 0.414, Y)
    for k in ("Minute", "Hour", "MinuteRear", "HourRear"):
        motion(k, "z")
    note(
        clearance=["Minute", "Hour", "MinuteRear", "HourRear"],
        drive_ratios={
            "Minute": {"Hour": 1 / 12, "HourRear": -1 / 12, "MinuteRear": -1}
        },
    )


def phone_box():
    edit(
        "Bowed the crown, set a phone sign over every approach and fitted a glazed lattice door with a pull and a brass kick plate. Inside are a coin phone, shelf, handset, cable and a light. The interior has a standing marker."
    )
    c = "b72c36"
    hi = "d5463c"
    dark = "782639"
    a = Print("ffefc4", 384, 96)
    a.text(dark, "TELEPHONE", 50, 50, 91, 66, 2.05)
    box((0, 0, 0.084), (1.438, 1.414, 0.168), dark, 0.031)
    box((0, 0, 0.169), (1.379, 1.377, 0.061), hi, 0.014)
    box((0, 0, 0.199), (1.125, 1.147, 0.029), gun, 0.009)
    blocker((0, 0, 0.107), (1.41, 1.382, 0.213))
    for x in sides:
        for y in sides:
            box((x * 0.609, y * 0.606, 1.354), (0.128, 0.122, 2.38), c, 0.015)
            box((x * 0.609, y * 0.606, 0.264), (0.153, 0.148, 0.143), dark, 0.011)

    def sash(w, h, t):
        box((0, 0, -h / 2 + 0.167), (w, t, 0.334), c, 0.012)
        flat_panel((0, -t / 2, -h / 2 + 0.169), w - 0.167, 0.191, 0.031, 0.017, hi)
        for s in sides:
            box((s * (w * 0.5 - 0.044), 0, 0.021), (0.088, t, h - 0.041), c, 0.006)
        box((0, 0, h / 2 - 0.061), (w, t, 0.122), c, 0.011)
        box((0, 0, 0.098), (w - 0.121, 0.016, h - 0.316), "G9dcde4", 0.002)
        for k in row(2, w * 0.317):
            box((k, 0, 0.089), (0.026, t * 0.52, h - 0.348), hi, 0.003)
        for j in range(5):
            box(
                (0, 0, -h * 0.5 + 0.369 + j * 0.319),
                (w - 0.123, t * 0.498, 0.033),
                hi,
                0.004,
            )
        blocker((0, 0, 0), (w, t, h))

    for j in range(4):
        with at(rot=(0, 0, j * P / 2)):
            if j:
                with at((0, -0.612, 1.354)):
                    sash(1.133, 2.315, 0.084)
            box((0, -0.619, 2.509), (1.377, 0.161, 0.091), dark, 0.012)
            box((0, -0.619, 2.669), (1.366, 0.132, 0.264), c, 0.009)
            plate((0, -0.693, 2.664), 1.164, 0.206, 0.027, 0.018, brass)
            box((0, -0.618, 2.806), (1.415, 0.181, 0.069), hi, 0.009)
    press(
        (0, 0, 2.791),
        [
            (0, 1.411, 1.403, 0.043),
            (0.096, 1.421, 1.418, 0.067),
            (0.149, 1.318, 1.313, 0.107),
            (0.226, 1.079, 1.075, 0.165),
            (0.274, 0.699, 0.696, 0.225),
            (0.297, 0.386, 0.39, 0.16),
        ],
        c,
        n=4,
    )
    blocker((0, 0, 2.742), (1.367, 1.377, 0.506))
    with part("Ceiling", (0, 0, 2.686)):
        cyl((0, 0, 2.706), 0.174, 0.169, lamp, b=0.034, n=14)
        bulb("Inside", (0, 0, 2.553), "ffe5b9", 0.713, 2.693)
    # An inset cabinet on the far wall leaves room to use the phone.
    box((0, 0.514, 1.518), (0.674, 0.219, 0.972), municipal, 0.046)
    flat_panel((0, 0.383, 1.597), 0.538, 0.641, 0.079, 0.059, iron)
    box((0.074, 0.331, 1.808), (0.262, 0.032, 0.133), mint, 0.01)
    for j, x in enumerate(row(3, 0.074)):
        for z in row(4, 0.077):
            box(
                (x + 0.075, 0.322, 1.483 + z),
                (0.062, 0.049, 0.046),
                ivory if z > -0.09 else brass,
                0.006,
            )
    box((0.074, 0.308, 1.682), (0.155, 0.082, 0.034), steel, 0.006)
    tube(
        [
            (-0.168, 0.28, 1.378),
            (-0.192, 0.255, 1.52),
            (-0.192, 0.255, 1.694),
            (-0.169, 0.286, 1.829),
        ],
        0.041,
        tire,
        n=9,
    )
    for z in (1.398, 1.822):
        disk((-0.172, 0.279, z), 0.077, 0.166, ink, n=12)
    curl(
        [
            (-0.171, 0.254, 1.391),
            (-0.416, 0.218, 0.693),
            (-0.355, 0.332, 0.61),
            (-0.266, 0.392, 1.206),
        ],
        0.011,
        rubber,
        18,
        6,
    )
    box((0, 0.397, 1.061), (0.895, 0.381, 0.055), board("8b5035"), 0.013)
    blocker((0, 0.406, 1.465), (0.782, 0.342, 0.924))
    for u in sides:
        for v in sides:
            z = 1.344 + u * 0.766 + v * 0.122
            box((-0.578, -0.704, z), (0.087, 0.148, 0.036), dark, 0.006)
            cyl((-0.538, -0.746, z), 0.021, 0.037, brass, n=10)
        cyl((-0.538, -0.746, 1.344 + u * 0.766), 0.009, 0.235, steel, n=9)
    with part("Door", (-0.538, -0.746, 1.344)), at((0, -0.697, 1.344)):
        sash(1.031, 2.191, 0.075)
        for j in sides:
            lathe(
                (-0.538, -0.049, j * 0.766),
                [(0.013, -0.097), (0.031, -0.097), (0.031, 0.097), (0.013, 0.097)],
                brass,
                n=10,
                cap=False,
                closed=True,
            )
            box((-0.481, -0.048, j * 0.766), (0.072, 0.042, 0.092), brass, 0.006)
        tube(
            [
                (0.441, -0.019, -0.193),
                (0.441, -0.139, -0.193),
                (0.441, -0.139, 0.136),
                (0.441, -0.019, 0.136),
            ],
            0.024,
            brass,
            n=8,
        )
        flat_panel((0, -0.059, -0.934), 0.835, 0.108, 0.026, 0.018, brass)
        socket("Handle", (0.441, -0.139, 0))
    socket("Stand", (0, -0.106, 0.214))
    socket("Approach", (0, -1.876, 0))
    motion("Door", "y", [-101, 0])
    note(clearance=["Door"], display_pose={"Door": -92})


def newsprint(a):
    for j, (name, headline, c) in enumerate(
        [
            ("POST", "CAKE RUN", line_red),
            ("HILL", "THE FALLS", bottle),
            ("ROAD", "NEW PASS", lake),
            ("GROW", "APPLES", orange),
        ]
    ):
        x = 12.5 + j * 25
        a.rect(c, x, 34.5, 25, 15)
        a.text(bone, name, x, 35, 20, 7.1, 1.05)
        a.text(asphalt, headline, x, 23.4, 20, 4.21)
        a.rect("84b9c2", x, 13.8, 20, 11.36)
        a.fill(
            bottle,
            [
                (x - 10, 13),
                (x - 3.7, 17),
                (x + 5, 11),
                (x + 10, 15),
                (x + 10, 8),
                (x - 10, 8),
            ],
        )
        if j == 0:
            for i in range(3):
                a.rect("ffebcc", x, 10 + i * 3, 12 - 2 * i, 3, 1.031)
                a.rect(line_red, x, 9 + i * 3, 12 - 2 * i, 0.974)
        elif j == 1:
            a.fill(
                ice, [(x - 3, 16), (x + 0.3, 16), (x + 2, 9), (x + 7, 8), (x - 5, 8)]
            )
        elif j == 2:
            a.line(asphalt, 2, (x - 3, 9), (x + 4, 12), (x - 3, 15))
        else:
            a.disk(red, x, 13.6, 4.216)
            a.line("613a21", 1.149, (x, 16), (x + 1, 19))
        for k in range(3):
            for s in sides:
                a.rect("6a5d53", x + s * 5.2, 6 - 1.25 * k, 9, 0.63)
    a.rect(bottle, 50, 59, 100, 35)
    a.text(bone, "NEWS", 50, 59, 78, 21, 3.41)
    a.rect(line_red, 50, 88, 100, 24)
    a.text(bone, "RIVERTON POST", 50, 87.74, 95, 15.86)


def kiosk():
    edit(
        "Painted four individual covers, including the cake run on the front page of the Post. Turned the blank back of the stand into an open kiosk with a staff entrance, a high shelf, a till and a scalloped striped awning."
    )
    a = Print(bone, 512)
    newsprint(a)
    c = "M29695d"
    for s in sides:
        for t in sides:
            box((s * 1.357, t * 0.876, 1.405), (0.119, 0.147, 2.81), c, 0.015)
            box((s * 1.357, t * 0.876, 0.169), (0.167, 0.181, 0.338), patina, 0.015)
        box((s * 1.345, 0, 0.581), (0.148, 1.761, 1.102), c, 0.024)
        blocker((s * 1.345, 0, 1.376), (0.141, 1.808, 2.75))
        with at((s * 1.35, 0, 0), (0, 0, s * P / 2)):
            plate(
                (0, -0.082, 0.612),
                0.666,
                0.861,
                0.042,
                0.01,
                board("7a4732"),
                region=(0 if s < 0 else 50, 0, 25, 41.72),
            )
            box((0, 0, 2.666), (1.847, 0.126, 0.159), c, 0.011)
            for t in sides:
                beam((t * 0.879, 0, 2.031), (t * 0.423, 0, 2.653), 0.072, c, 0.005)
    for j in range(8):
        box(
            (-1.24 + j * 0.218, 0.877, 0.568),
            (0.209, 0.106, 0.936),
            tone(board("23685b"), 1 - 0.05 * (j % 2)),
            0.006,
        )
    for z in [0.097, 0.997]:
        box((-0.475, 0.886, z), (1.827, 0.134, 0.107), patina, 0.009)
    blocker((-0.487, 0.857, 0.52), (1.831, 0.13, 1.036))
    socket("Vendor", (0.109, 0.039, 0.003))
    socket("Entry", (0.899, 1.081, 0))
    box((0, -0.825, 0.548), (2.724, 0.233, 1.062), bottle, 0.023)
    box((0, -0.834, 1.115), (2.989, 0.587, 0.091), board("edb465"), 0.017)
    blocker((0, -0.932, 0.564), (2.872, 0.544, 1.121))
    for m in range(2):
        z = 0.191 + 0.416 * m
        box((0, -1.064, z), (2.758, 0.337, 0.049), board("bd7844"), 0.007)
        box((0, -1.217, z + 0.063), (2.762, 0.033, 0.092), board("eba360"), 0.009)
        for j, x in enumerate(row(8, 0.331)):
            k = (j * 3 + m) % 4
            with at((x, -1.041, z + 0.253), (-0.308, 0, 0.011 * sin(j))):
                plate(
                    O,
                    0.293,
                    0.449,
                    0.077,
                    0.006,
                    "eac9a1",
                    region=(k * 25 + 0.34, 0.43, 24.32, 40.42),
                )
    # A shallow standing seam cap and a light over the till.
    press(
        (0, 0, 2.708),
        [
            (0, 3.285, 2.381, 0.143),
            (0.114, 3.312, 2.412, 0.171),
            (0.16, 3.2, 2.37, 0.143),
            (0.49, 2.31, 1.32, 0.183),
            (0.641, 1.411, 0.215, 0.087),
        ],
        "M25716b",
        n=3,
    )
    for x in row(5, 0.643):
        beam((x, -1.164, 2.851), (x * 0.539, -0.109, 3.334), 0.038, "M499684", 0.005)
    box((0, 0, 3.331), (1.532, 0.254, 0.114), patina, 0.01)
    plate((0, -1.005, 2.546), 2.819, 0.336, 0.128, 0.023, c, region=(0, 76, 100, 24))
    plate(
        (0, 0.968, 2.452),
        2.631,
        0.441,
        0.084,
        0.018,
        c,
        region=(0, 42, 100, 34),
        rot=mat((P / 2, 0, P)),
    )
    for j, x in enumerate(row(13, 0.239)):
        shade = "Ffbe6b4" if j % 2 else "Fbe3b34"
        strip(
            [
                (x, -0.992, 2.398),
                (x, -1.46, 2.299),
                (x, -1.713, 2.117),
                (x, -1.732, 2.049),
            ],
            0.238,
            0.025,
            shade,
        )
        with at((x, -1.729, 2.047)):
            poly(
                [(-0.119, 0.033), (-0.119, -0.046)]
                + [
                    (0.119 * cos(t), -0.052 - 0.103 * sin(t))
                    for t in [P * (1 - i / 8) for i in range(9)]
                ]
                + [(0.119, 0.033)],
                0,
                0.022,
                shade,
                F,
            )
    for s in sides:
        beam((s * 1.337, -0.899, 1.692), (s * 1.337, -1.711, 2.049), 0.048, iron, 0.008)
    with part("Lamp", (0, -0.41, 2.656)):
        box((0, -0.414, 2.675), (1.456, 0.146, 0.099), lamp, 0.022)
        bulb("Till", (0, -0.417, 2.637), "ffe09e", 1.37, 3.751, (0, -0.862, 1.143), 59)
    box((0.971, -0.813, 1.306), (0.479, 0.369, 0.309), gun, 0.046)
    box((0.976, -0.813, 1.512), (0.423, 0.156, 0.164), municipal, 0.021)
    flat_panel((0.976, -0.899, 1.512), 0.347, 0.106, 0.026, 0.014, mint)
    for j in range(6):
        box(
            (-0.979, -0.811, 1.186 + 0.049 * j),
            (0.596, 0.402, 0.05),
            tone(bone, 1 - 0.037 * (j % 3)),
            0.007,
            (0, 0, 0.123 * cos(j)),
        )
    socket("Counter", (0, -0.824, 1.161))
    blocker((0, -0.016, 2.839), (3.219, 2.321, 0.507))


def cycle_stand():
    edit(
        "Changed the rack to four front wheel channels flanked by paired hoops with rubber contact pads. Each wheel centre has a docking marker. The open approach accepts the separate park bicycle."
    )
    for y in sides:
        box((0, 0.336 * y, 0.042), (3.731, 0.136, 0.084), "M526067", 0.012)
        for x in sides:
            box((x * 1.748, y * 0.336, 0.043), (0.131, 0.207, 0.083), iron, 0.01)
            for s in sides:
                cyl((x * 1.748, y * 0.336 + s * 0.072, 0.092), 0.016, 0.026, steel, n=6)
    for j, x in enumerate(row(4, 0.956)):
        for s in sides:
            with at((x + s * 0.099, 0, 0)):
                curve = bez(
                    [
                        (0, -0.338, 0.031),
                        (0, -0.29, 0.839),
                        (0, 0.306, 0.871),
                        (0, 0.331, 0.043),
                    ],
                    18,
                )
                tube(curve, 0.027, steel, n=8)
                tube(curve[5:14], 0.037, "R298284", n=8)
                for y in sides:
                    cyl((0, y * 0.331, 0.114), 0.054, 0.127, gun, n=10)
                blocker((0, 0.01, 0.313), (0.063, 0.559, 0.554))
        box((x, 0, 0.052), (0.158, 0.711, 0.053), gun, 0.01)
        socket("Bike%d" % (j + 1), (x, 0, 0.08))
    blocker((0, 0, 0.042), (3.721, 0.717, 0.082))


def pavement_cafe():
    edit(
        "Set a patisserie table for two. Bentwood chairs have a continuous outer back hoop, a fan brace and woven round seats. The tabletop has an inset check pattern, coffee in footed cups, saucers and a strawberry tart to share."
    )
    a = Print("fff2d5", 128)
    for i in range(14):
        for j in range(14):
            a.rect(
                ["fff0d2", "efad8e", "bd4937"][i % 2 + j % 2],
                (i + 0.5) * 100 / 14,
                (j + 0.5) * 100 / 14,
                7.2,
                7.2,
            )
    c = "B93502c"
    for k, s in enumerate(sides):
        with at((s * 0.803, 0.039 * s, 0), (0, 0, -s * 1.573 + 0.109)):
            for t in sides:
                for q in sides:
                    stick(
                        (t * 0.176, 0.173 * q, 0.002),
                        (t * 0.131, 0.125 * q, 0.431),
                        0.017,
                        c,
                        0.026,
                        n=8,
                    )
                tube(
                    [
                        (t * 0.139, 0.119, 0.377),
                        (t * 0.169, 0.178, 0.57),
                        (t * 0.19, 0.238, 0.879),
                    ],
                    0.024,
                    c,
                )
            tube(
                [
                    (
                        0.19 * cos(i * P / 14),
                        0.237 + 0.036 * sin(i * P / 14),
                        0.872 + 0.174 * sin(i * P / 14),
                    )
                    for i in range(15)
                ],
                0.024,
                c,
            )
            curl(
                [
                    (-0.091, 0.158, 0.461),
                    (-0.077, 0.224, 0.696),
                    (-0.241, 0.251, 0.892),
                    (0, 0.256, 0.961),
                    (0.241, 0.251, 0.892),
                    (0.077, 0.224, 0.696),
                    (0.091, 0.158, 0.461),
                ],
                0.014,
                c,
                16,
                7,
            )
            ring((0, 0, 0.169), 0.221, 0.014, c, k=6)
            cyl((0, 0, 0.429), 0.239, 0.062, c, n=20, b=0.012)
            cyl((0, 0, 0.465), 0.214, 0.037, "Ff9c872", n=20, b=0.015)
            place_seat("SeatL" if k == 0 else "SeatR", (0, 0, 0.4835))
            round_post((0, 0, 0.239), 0.233, 0.477)
            blocker((0, 0.212, 0.74), (0.414, 0.071, 0.523), (-0.197, 0, 0))
    turned(
        O,
        [
            (0.305, 0),
            (0.347, 0.023),
            (0.325, 0.054),
            (0.167, 0.091),
            (0.076, 0.163),
            (0.057, 0.594),
            (0.085, 0.698),
            (0.197, 0.719),
            (0.212, 0.752),
        ],
        municipal,
    )
    ring((0, 0, 0.169), 0.071, 0.012, brass)
    cyl((0, 0, 0.777), 0.518, 0.074, bone, n=32, b=0.019)
    ring((0, 0, 0.784), 0.513, 0.009, brass, n=32, k=6)
    print_face((0, 0, 0.8146), 0.944, 0.944, oval(0, 0, 0.472, n=32), axis=Z)
    round_post((0, 0, 0.382), 0.109, 0.764)
    round_post((0, 0, 0.78), 0.515, 0.073)
    for i, x in enumerate([-0.321, 0.322, 0.015]):
        with at((x, [-0.069, 0.04, 0.016][i], 0.815), (0, 0, [3.84, -0.69, 0.091][i])):
            turned(
                O,
                [
                    (0.063, 0),
                    (0.128, 0.01),
                    (0.133, 0.023),
                    (0.128, 0.028),
                    (0.083, 0.019),
                    (0.053, 0.017),
                ],
                gloss(bone),
                16,
            )
            if i < 2:
                turned(
                    O,
                    [
                        (0.044, 0.016),
                        (0.049, 0.034),
                        (0.071, 0.077),
                        (0.076, 0.142),
                        (0.069, 0.144),
                        (0.064, 0.129),
                    ],
                    gloss(bone),
                    16,
                )
                cyl((0, 0, 0.13), 0.067, 0.006, "652e1e", n=16, b=0)
                ring((0, 0, 0.09), 0.072, 0.006, municipal, n=16, k=6)
                curl(
                    [
                        (0.063, 0, 0.062),
                        (0.152, 0, 0.037),
                        (0.154, 0, 0.154),
                        (0.071, 0, 0.122),
                    ],
                    0.011,
                    bone,
                    k=10,
                    n=7,
                )
            else:
                cyl((0, 0, 0.039), 0.081, 0.043, honey, r2=0.096, n=14)
                cyl((0, 0, 0.063), 0.087, 0.031, gloss(bone), n=14)
                for j in range(6):
                    pos = rad(T * j / 6, 0.049, 0.09)
                    ell(pos, (0.035, 0.031, 0.027), gloss("bc3029"), n=8, m=4)
                ell((0, 0, 0.103), 0.027, mint, n=7, m=4)
    socket("Table", (0, -0.252, 0.815))


def cafe_board():
    edit(
        "Replaced the generic strokes with a two-sided chalk menu for Miette. Drew a slice of layer cake in section with cherries, sponge, cream and a berry filling. Restrained the folding legs with hinged brass stays."
    )
    c = "Bac602e"
    chalk = "f5f1ce"
    a = Print("234444", 384, 512)
    a.text("ffbb73", "MIETTE", 50, 86, 86, 9.49, 1.63, 0.084, 2.14)
    a.text(chalk, "BAKERY", 50, 76.04, 46, 4.66, 3.21)
    for s in sides:
        a.line("ffd170", 1.11, (50 + 27 * s, 76), (50 + 43 * s, 76))
        a.line(chalk, 1.52, (50 + 36 * s, 50.66), (50 + 43 * s, 53.05))
        a.line(chalk, 1.52, (50 + 36 * s, 46.37), (50 + 41 * s, 45.12))
    a.fill("e95955", [(19, 36), (76, 35), (81, 60), (18, 58)])
    for y in [38, 48]:
        a.fill("f0ba6c", [(19, y), (77, y - 1), (78, y + 4.6), (18, y + 4.6)])
    for y in [37, 47, 57]:
        a.line(chalk, 2.21, (19, y), (76 + (0.25 * (y - 37)), y - 1))
    a.fill(chalk, [(17, 56), (21, 63), (44, 66), (81, 56)])
    for x in [30, 40]:
        a.disk("ec5b4d", x, 65, 5.54, 4.36)
        a.line("c1db84", 1.11, (x, 68), (37, 73))
    a.line("96d2c3", 1.61, (10, 33), (33, 31.64), (66, 31.64), (90, 33))
    a.text(chalk, "CAKE", 34, 22.69, 52, 8.94, 1.36, 0.08)
    a.text("ffc96b", "4", 83, 22.69, 11, 8.94)
    a.text(chalk, "COFFEE", 38, 9.17, 61, 7.72, 1.35, 0.092)
    a.text("ffc96b", "2", 83, 9.17, 11, 7.72)
    for s in sides:
        with at((0, 0.018 * s, 1.129), (-0.291 if s < 0 else 0.291, 0, 0)):
            for x in [-0.369, 0.369]:
                box((x, 0, -0.541), (0.074, 0.059, 1.259), c, 0.009)
            for z in [-0.067, -1.006]:
                box((0, 0, z), (0.693, 0.052, 0.084), c, 0.009)
            plate(
                (0, 0, -0.536),
                0.669,
                0.873,
                0.048,
                0.012,
                municipal,
                rot=mat((P / 2, 0, P if s > 0 else 0)),
            )
            blocker((0, 0, -0.549), (0.81, 0.066, 1.22))
        with at((s * 0.416, 0, 0.528)):
            for j in sides:
                beam((0, j * 0.211, 0), (0, 0, -0.089), 0.026, brass, 0.004)
                cyl((0, j * 0.199, -0.008), 0.022, 0.043, brass, X, n=8)
            cyl((0, 0, -0.089), 0.023, 0.041, iron, X, n=10)
        cyl((s * 0.365, 0, 1.131), 0.039, 0.136, brass, X, n=12)
    note(legend="Miette Bakery / cake 4 / coffee 2")


def town_map():
    edit(
        "Drew a river-valley transit map with both lines, a central Market interchange and the same stops printed on the shelter and tram post. Both approaches see the map upright. A rolled canopy covers a reader’s light."
    )
    a = Print("faf1cc", 768, 512)
    a.rect(bottle, 50, 91, 100, 18)
    a.text(bone, "RIVERTON", 26.4, 91.03, 46, 10, 2.131)
    a.text(bone, "BUS", 63, 91, 12, 6.16)
    a.text(bone, "TRAM", 85, 91, 14, 6.16)
    for x, hue, label in [(73, lake, "8"), (95, line_red, "2")]:
        a.disk(hue, x, 91, 3.613, 5.71)
        a.text(bone, label, x, 91, 3.34, 6.79)
    for x, y, w in [(18, 63, 11), (76, 29, 12), (92, 41, 6), (50, 73, 13), (30, 11, 8)]:
        a.rect("b5d2a1", x, y, w * 1.73, w, 4)
        for j in range(-1, 2):
            u = x + w * j * 0.421
            a.fill(
                "578d63", [(u - 1.89, y - 2.36), (u + 1.89, y - 2.36), (u, y + 3.42)]
            )
    a.line(
        "8bced7",
        8.32,
        (-5, 23),
        (14, 22),
        (22, 30),
        (35, 30),
        (58, 53),
        (69, 53),
        (99, 21),
        (105, 21),
    )
    a.line(
        "fdf6df",
        0.681,
        (0, 23),
        (14, 22),
        (22, 30),
        (35, 30),
        (58, 53),
        (69, 53),
        (99, 21),
    )
    stops = [(12, 29), (32, 48), (50, 43), (70, 63), (89, 68)]
    for dye, path in [
        (
            lake,
            [
                (6, 12),
                stops[0],
                (12, 41),
                (20, 48),
                stops[1],
                (44, 48),
                stops[2],
                (62, 43),
                (70, 51),
                stops[3],
                (84, 63),
                stops[4],
                (95, 77),
            ],
        ),
        (
            line_red,
            [
                (5, 41),
                stops[0],
                (23, 29),
                (32, 38),
                stops[1],
                (32, 66),
                (38, 72),
                (50, 72),
                stops[2],
                (50, 19),
                (55, 14),
                (64, 14),
                (70, 20),
                stops[3],
                (70, 76),
                (81, 76),
                stops[4],
                (95, 60),
            ],
        ),
    ]:
        a.line(bone, 4.2, *path)
        a.line(dye, 2.48, *path)
    for (x, y), text, u, v in zip(
        stops,
        ["FERRY", "MILL", "MARKET", "ORCHARD", "HILL"],
        [21, 23, 40.7, 60.1, 88.9],
        [15, 58, 35, 56, 56],
    ):
        a.disk(asphalt, x, y, 2.39, 3.52)
        a.disk("ffba4f" if text == "MARKET" else bone, x, y, 1.55, 2.21)
        w = 2.3 * len(text)
        a.rect("faf1cc", u, v, w + 2, 7.5, 1.43)
        a.text(asphalt, text, u, v, w, 4.56, 1.73)
    a.rect("dfb779", 50, 2.46, 97, 1.72)
    for x in [-1.322, 1.322]:
        cyl((x, 0, 0.071), 0.196, 0.142, municipal, n=16)
        turned(
            (x, 0, 0),
            [
                (0.143, 0.119),
                (0.123, 0.206),
                (0.123, 0.551),
                (0.091, 0.609),
                (0.085, 2.379),
                (0.114, 2.482),
            ],
            municipal,
            n=16,
        )
        for z in [0.24, 0.651, 2.389]:
            cyl((x, 0, z), 0.104 if z != 0.24 else 0.13, 0.039, brass, n=16)
        round_post((x, 0, 1.237), 0.107, 2.472)
    for z in [0.691, 2.348]:
        box((0, 0, z), (2.71, 0.168, 0.105), patina, 0.021)
    plate((0, 0, 1.523), 2.53, 1.605, 0.103, 0.03, patina, back=(0, 0, 100, 100))
    blocker((0, 0, 1.502), (2.578, 0.143, 1.69))
    press(
        (0, 0, 2.381),
        [
            (0, 3.046, 0.751, 0.102),
            (0.069, 3.041, 0.75, 0.091),
            (0.181, 2.82, 0.243, 0.094),
        ],
        municipal,
    )
    for k, s in enumerate(sides):
        with part("MapLight%d" % k, (0, s * 0.211, 2.371)):
            box((0, s * 0.211, 2.369), (1.194, 0.093, 0.055), lamp, 0.02)
            bulb(
                "Read%d" % k,
                (0, s * 0.244, 2.339),
                "ffe2ac",
                0.981,
                1.852,
                (0, s * 0.079, 1.541),
                62,
            )
    note(legend="Riverton / bus 8 / tram 2")
