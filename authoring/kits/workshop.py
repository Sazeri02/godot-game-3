"""Garage environment. Modular bays use a 3 m horizontal grid and a 4 m eave."""

from props import *
from motors import wheel, shock, winch

GROUPS = []
group = group_into(GROUPS)


def sash(p, w, h, c=wood):
    with at(p):
        box(O, (w, 0.027, h), glass)
        for s in sides:
            box((s * w * 0.5, 0, 0), (0.114, 0.137, h + 0.149), c)
            box((0, 0, s * h * 0.5), (w + 0.103, 0.14, 0.114), c)
        box((0, 0, 0), (0.069, 0.106, h), c)
        box(O, (w, 0.109, 0.064), c)
        box((0, -0.089, -h * 0.5), (w + 0.278, 0.316, 0.084), oak)


def truss(p, w=11.69, peak=2.653, c=wood):
    with at(p):
        box(O, (w, 0.201, 0.208), c)
        for s in sides:
            beam((s * w * 0.5, 0, 0), (0, 0, peak), 0.199, c)
            beam((s * w * 0.368, 0, 0.039), (s * w * 0.117, 0, peak * 0.742), 0.131, c)
            beam((s * w * 0.135, 0, 0), (s * w * 0.135, 0, peak * 0.718), 0.124, c)
        box((0, 0, peak * 0.5), (0.161, 0.161, peak), bark)
        if detail("Dovetailed rafters, joint plates and dark king-post pegs"):
            for x in (-0.42 * w, 0, 0.42 * w):
                box((x, -0.103, 0), (0.398, 0.043, 0.258), iron)
                studs((x - 0.126, -0.143, 0), (x + 0.126, -0.143, 0), 3, 0.034, Y)


def barn():
    # North wall at +Y. Keep the camera side open for selecting upgrades.
    box((0, 0, -0.161), (12.49, 10.397, 0.324), stone, 0.079)
    for s in sides:
        for y in row(4, 3.259):
            box((s * 5.811, y, 2.111), (0.364, 0.354, 4.222), wood, 0.046)
            beam((s * 5.788, y, 3.115), (s * 4.592, y, 4.138), 0.232, oak)
        box((s * 5.811, 0, 4.188), (0.389, 10.129, 0.252), bark)
        box((s * 5.905, 0, 0.511), (0.276, 9.847, 1.031), gray)
        for y in row(3, 3.253):
            box((s * 5.936, y, 1.547), (0.168, 3.154, 1.078), oak, 0.017)
            box((s * 5.936, y, 3.784), (0.16, 3.144, 0.726), oak, 0.019)
            with at((s * 5.876, y, 2.749), (0, 0, -s * P / 2)):
                sash(O, 2.961, 1.354, bark)
        for j in range(12):
            x = s * (2.563 + j * 0.278)
            box(
                (x, 4.906, 2.022),
                (0.269, 0.194, 4.031),
                [oak, wood, "c57d4b"][j % 3],
                0.019,
            )
        box((s * 2.459, 4.872, 2.056), (0.226, 0.359, 4.075), bark)
        with part("Slide_" + ("A" if s < 0 else "B"), (s * 4.102, 4.621, 1.919)):
            if detail("Pull bars secured to the sliding leaves"):
                box((s * 2.976, 4.461, 1.42), (0.071, 0.172, 0.55), iron)
            box((s * 4.077, 4.62, 1.896), (2.389, 0.164, 3.776), bark)
            for z in (0.243, 1.881, 3.576):
                box((s * 4.077, 4.477, z), (2.391, 0.161, 0.166), honey)
            beam((s * 2.996, 4.475, 0.288), (s * 5.153, 4.475, 1.813), 0.144, oak)
            beam((s * 5.153, 4.475, 1.956), (s * 2.996, 4.475, 3.51), 0.144, oak)
    for y in row(4, 3.259):
        truss((0, y, 4.139))
    box((0, 0, 6.771), (0.278, 10.338, 0.267), wood)
    box((0, 4.513, 3.986), (11.412, 0.151, 0.112), gun)
    if detail(
        "Stone dado, yellow service lines, tie bolts, fascia, window aprons and door handles"
    ):
        for s in sides:
            for y in row(9, 1.076):
                for j in range(2):
                    box(
                        (s * 5.758, y, 0.234 + j * 0.463),
                        (0.196, 1.066, 0.457),
                        ["978a81", "a6988e", "8d817a"][rng().randrange(3)],
                        0.051,
                    )
            for y in row(4, 3.259):
                box((s * 5.806, y, 0.347), (0.441, 0.437, 0.661), gun, 0.039)
                bolt((s * 5.806, y - 0.239, 0.451), 0.061, Y)
            for t in sides:
                box((s * 1.856, t * 2.642, 0.009), (0.081, 1.371, 0.012), gold, 0)
                box((s * 1.188, t * 3.313, 0.011), (1.381, 0.087, 0.014), gold, 0)
        for x in row(9, 0.218):
            box((x, -3.631, 0.006), (0.128, 0.424, 0.018), gun, 0.007)
        poly([(-5.8, 4.224), (5.8, 4.224), (0, 6.778)], -4.941, 0.151, wood, F)
    for n, p in {
        "Bay": (0, 0, 0.01),
        "Workbench": (-4.677, 0.021, 0),
        "Dispatch": (4.091, 4.249, 1.935),
        "Light": (0, -0.061, 4.03),
        "Exit": (0, 4.866, 0),
    }.items():
        socket(n, p)
    note(ground=0)


@group(
    "shell",
    "buttercup_barn roof_pair service_wall window_module folding_door timber_post gable_truss mezzanine shop_stairs stone_sill inspection_pit rolling_shutter concrete_bay skylight entrance_canopy",
)
def shell(i, name):
    if i == 0:
        return barn()
    if i == 1:
        for s in sides:
            with at((s * 2.972, 0, 5.53), (0, s * 0.428, 0)):
                box(O, (6.919, 10.971, 0.164), clay)
                if detail("Overlapping roof courses and rolled side gutters"):
                    for x in row(13, 0.521):
                        box(
                            (x, 0, 0.104),
                            (0.51, 10.971, 0.101),
                            tone(clay, 0.99 + x * 0.014),
                            0.031,
                            (0, s * 0.065, 0),
                        )
                    cyl((s * 3.511, 0, -0.077), 0.114, 11.052, gun, Y)
        cyl((0, 0, 7.001), 0.197, 11.008, red, Y)
        note(ground=0)
    if i in (2, 3):
        for x in row(10, 0.298):
            for z, h in ([(2, 4)] if i == 2 else [(0.817, 1.633), (3.736, 0.528)]):
                box((x, 0, z), (0.286, 0.165, h), tone(oak, 1 + 0.044 * sin(x * 13)))
        if i == 3:
            sash((0, 0, 2.538), 2.876, 1.836)
        if detail("Plank straps, contrasting bottom blocks and square end posts"):
            box((0, -0.1, 3.882), (3, 0.149, 0.202), bark)
            for s in sides:
                box((s * 1.418, -0.096, 2), (0.16, 0.182, 4.004), wood)
            for x in row(5, 0.601):
                box((x, -0.094, 0.324), (0.599, 0.191, 0.638), stone, 0.056)
    if i == 4:
        for j, x in enumerate(row(4, 1.109)):
            with part("Leaf_" + str(j), (x - 0.553, 0, 0)):
                box((x, 0, 1.739), (1.104, 0.108, 3.448), red)
                box((x, -0.064, 2.483), (0.876, 0.047, 0.661), pane)
                if detail(
                    "Panel cross braces, hinge knuckles, rollers and window mullions"
                ):
                    beam(
                        (x - 0.466, -0.074, 0.224),
                        (x + 0.467, -0.074, 2.047),
                        0.118,
                        ivory,
                    )
                    box((x, -0.119, 2.495), (0.062, 0.058, 0.667), cream)
                    for z in row(3, 1.344):
                        cyl((x - 0.559, -0.063, z + 1.671), 0.064, 0.237, gun)
                    disk((x, -0.064, 3.531), 0.121, 0.103, gun)
    if i == 5:
        box((0, 0, 2), (0.312, 0.328, 4), wood, 0.028)
        for s in sides:
            beam((0, 0, 2.973), (s * 0.888, 0, 3.944), 0.203, oak)
        if detail("Riveted iron footing and upper shoulder bands"):
            box((0, 0, 0.371), (0.364, 0.383, 0.746), iron)
            for z in (0.261, 0.607, 2.829, 3.872):
                box((0, 0, z), (0.404, 0.427, 0.116), steel)
                bolt((0, -0.225, z), 0.037, Y)
    if i == 6:
        truss(O)
    if i == 7:
        planks((0, 0, 2.564), (4.11, 2.971, 0.159), oak, 11)
        for s in sides:
            for t in sides:
                box((s * 1.884, t * 1.324, 1.748), (0.165, 0.164, 3.496), wood)
        if detail("Kickboards and two-level mezzanine railings"):
            for z in (2.721, 3.061, 3.459):
                for s in sides:
                    box((s * 1.875, 0, z), (0.084, 2.683, 0.093), bark)
                box((0, 1.319, z), (3.743, 0.1, 0.106), wood)
    if i == 8:
        for j in range(12):
            box((0, (j - 5.5) * 0.257, 0.176 + j * 0.218), (1.243, 0.298, 0.103), oak)
        for s in sides:
            beam((s * 0.528, -1.497, 0.065), (s * 0.528, 1.454, 2.538), 0.147, wood)
        if detail("Handrails, balusters and lower landing"):
            for s in sides:
                for j in (0, 3, 6, 9, 11):
                    cyl(
                        (s * 0.577, (j - 5.5) * 0.257, 0.539 + j * 0.218),
                        0.047,
                        0.886,
                        teal,
                    )
                beam((s * 0.58, -1.491, 0.947), (s * 0.58, 1.496, 3.472), 0.081, teal)
            box((0, -1.717, 0.064), (1.333, 0.462, 0.128), bark)
    if i == 9:
        for j in range(3):
            for x in row(4, 0.743):
                box(
                    (x, 0, 0.16 + 0.312 * j),
                    (0.739, 0.447, 0.311),
                    rng().choice([stone, "9c8d84", "baaaa1"]),
                    0.048,
                )
        if detail("Individual coping stones, end caps and anchor plates"):
            for x in row(3, 0.996):
                box((x, 0, 0.985), (0.986, 0.531, 0.139), cream)
            for s in sides:
                box((s * 1.082, 0, 1.06), (0.271, 0.293, 0.035), gun)
    if i == 10:
        box((0, 0, -1.494), (1.872, 4.72, 0.14), gun)
        for s in sides:
            box((s * 0.878, 0, -0.735), (0.113, 4.714, 1.466), gray)
            box((0, s * 2.311, -0.736), (1.73, 0.101, 1.461), stone)
        if detail("Hazard lip, safety lighting and step ladder"):
            for s in sides:
                box((s * 0.893, 0, 0.024), (0.162, 4.71, 0.076), gold)
                for y in row(3, 1.428):
                    box((s * 0.816, y, -0.398), (0.112, 0.944, 0.062), lamp)
                cyl((s * 0.314, -2.198, -0.706), 0.033, 1.369, steel)
            for z in row(6, 0.237):
                cyl((0, -2.199, z - 0.716), 0.026, 0.661, steel, X)
        note(ground=0)
    if i == 11:
        for s in sides:
            box((s * 2.114, 0, 1.813), (0.176, 0.237, 3.628), iron)
        with part("Slats", (0, 0, 3.591)):
            for z in row(18, 0.19):
                box((0, 0, 1.824 + z), (4.161, 0.141, 0.179), sky)
        if detail("Roller enclosure, bottom seal and handle"):
            box((0, 0, 3.614), (4.398, 0.558, 0.416), navy, 0.081)
            box((0, 0, 0.096), (4.143, 0.188, 0.142), rubber)
            box((0, -0.148, 0.304), (0.534, 0.149, 0.082), iron)
    if i == 12:
        box((0, 0, -0.103), (4, 6, 0.21), gray, 0.041)
        if detail("Alignment strips, drain grille and expansion joints"):
            for s in sides:
                box((s * 1.718, 0, 0.007), (0.078, 5.364, 0.014), gold, 0)
                box((0, s * 2.653, 0.009), (3.499, 0.074, 0.011), gold, 0)
            for x in row(10, 0.113):
                box((x, -2.087, 0.008), (0.073, 0.439, 0.015), gun, 0)
        note(ground=0)
    if i == 13:
        for s in sides:
            with at((s * 0.596, 0, 0.318), (0, s * 0.41, 0)):
                box(O, (1.287, 2.753, 0.033), glass)
                for y in row(4, 0.891):
                    box((0, y, 0), (1.352, 0.082, 0.145), gun)
                if detail("Metal ridge, seals and vent latches"):
                    for t in sides:
                        box((t * 0.613, 0, 0), (0.113, 2.784, 0.11), steel)
                    box((0, -1.399, 0), (0.22, 0.136, 0.191), orange)
    if i == 14:
        for x in row(9, 0.382):
            box(
                (x, 0, 0),
                (0.388, 1.498, 0.084),
                red if x == 0 or round(x / 0.382) % 2 == 0 else ivory,
                0.031,
                (0.214, 0, 0),
            )
        if detail("Scalloped hem, brass trim and hanging braces"):
            for j, x in enumerate(row(9, 0.382)):
                ell(
                    (x, -0.71, -0.211),
                    (0.192, 0.054, 0.221),
                    red if j % 2 == 0 else ivory,
                )
            for s in sides:
                beam(
                    (s * 1.414, -0.616, -0.146),
                    (s * 1.414, 0.648, -0.941),
                    0.081,
                    brass,
                )
            cyl((0, -0.728, -0.154), 0.049, 3.556, gilt, X)


def casters(w, d, z=0.064, r=0.061):
    for s in sides:
        for t in sides:
            with at((s * w * 0.5, t * d * 0.5, z)):
                cyl(O, r, r * 0.77, rubber, X)
                cyl(O, r * 0.435, r * 0.941, steel, X)
                box((0, 0, r * 1.065), (r * 1.34, r * 0.866, r), gun)


def fronts(p, w, h, n, c):
    for z in row(n, h / n):
        with at((p[0], p[1], p[2] + z)):
            box(O, (w, 0.055, h / n - 0.013), c, 0.012)
            if detail("Inset drawer faces, chrome handles and index tabs"):
                box(
                    (w * 0.071, -0.038, 0),
                    (0.623 * w, 0.041, min(h / n * 0.311, 0.038)),
                    chrome,
                    0.01,
                )
                box(
                    (-w * 0.39, -0.029, 0),
                    (0.084 * w, 0.012, h / n * 0.252),
                    ivory,
                    0.003,
                )


def spanner(r=0.026, c=steel, ring_end=False):
    with at(scale=r):
        box((0, 0, 0), (0.719, 0.441, 6.339), c, 0.153)
        for s in sides:
            with at((0, 0, s * 3.33), (0, 0.227 if s > 0 else P + 0.227, 0)):
                if ring_end and s < 0:
                    ring(O, 0.761, 0.243, c, Y, n=12)
                else:
                    arc(O, 0.859, 0.288, c, 0.81 * P, 2.19 * P, F)
                    for t in sides:
                        box((t * 0.703, 0, 0.619), (0.519, 0.558, 0.766), c, 0.161)
        if detail("Jaw relief and stamped grip recess"):
            box((0, -0.213, 0), (0.342, 0.069, 3.958), gun, 0.033)
            box((0, -0.247, -1.238), (0.163, 0.025, 0.842), ivory)


def driver(p, h, c):
    with at(p, scale=h):
        cyl((0, 0, 0.294), 0.021, 0.556, chrome)
        box((0, 0, 0.027), (0.067, 0.021, 0.101), gun)
        cyl((0, 0, 0.79), 0.089, 0.414, c, b=0.039)
        cyl((0, 0, 0.591), 0.102, 0.061, coal)
        if detail("Handle flats and chrome collar"):
            for x, y in circle(6):
                cyl((0.081 * x, 0.081 * y, 0.807), 0.012, 0.242, tone(c, 0.76), n=7)
            cyl((0, 0, 0.537), 0.04, 0.047, steel)


def hammer(h=0.42):
    with at(scale=h):
        ell((0, 0, 0.44), (0.067, 0.059, 0.471), honey, q=0.491)
        box((0, 0, 0.881), (0.473, 0.188, 0.202), gun, 0.037)
        cyl((0.275, 0, 0.885), 0.129, 0.104, steel, X)
        if detail("Curved claw, wedge and rubberized handle"):
            for s in sides:
                tube(
                    [
                        (-0.189, 0.052 * s, 0.912),
                        (-0.291, 0.052 * s, 0.871),
                        (-0.379, 0.065 * s, 0.744),
                    ],
                    0.042,
                    iron,
                )
            ell((0, 0, 0.179), (0.086, 0.072, 0.209), red, q=0.551)
            box((0, 0, 0.987), (0.123, 0.111, 0.029), cream)


def vise(p):
    with at(p):
        cyl((0, 0, 0.024), 0.135, 0.05, gun)
        box((0, 0, 0.111), (0.262, 0.189, 0.129), navy, 0.042)
        cyl((0.088, 0, 0.121), 0.048, 0.428, steel, X)
        for s in sides:
            box((s * 0.092, 0, 0.18), (0.098, 0.184, 0.128), navy)
            box((s * 0.081, 0, 0.258), (0.096, 0.216, 0.04), gun)
        if detail("Milled jaw faces, anvil, threaded shaft and toggle"):
            box((-0.181, 0, 0.179), (0.162, 0.174, 0.041), steel)
            cyl((0.294, 0, 0.123), 0.015, 0.349, steel, (0, 0.327, 0.92))
            for s in sides:
                ell((0.296, 0.059 * s, 0.124 + 0.162 * s), 0.027, iron)
                for y in row(6, 0.031):
                    box((s * 0.082, y, 0.276), (0.068, 0.008, 0.006), steel)


@group(
    "storage",
    "mechanic_bench pegboard rolling_tool_chest tire_tree oil_shelf parts_sorter steel_lockers work_cart drawer_island wall_cabinet travel_toolbox blueprint_barrel",
)
def storage(i, name):
    if i == 0:
        box((0, 0, 0.914), (2.688, 0.842, 0.105), clay, 0.028)
        box((0, 0, 0.973), (2.644, 0.809, 0.045), oak, 0.013)
        for x in (-1.203, 0.982):
            box((x, 0, 0.449), (0.241 if x < 0 else 0.574, 0.751, 0.899), cherry)
        box((-0.238, 0, 0.742), (1.719, 0.741, 0.264), red)
        box((-0.201, 0, 0.138), (1.906, 0.699, 0.086), wood)
        for x in (-0.711, 0.16):
            fronts((x, -0.369, 0.746), 0.818, 0.227, 1, red)
        fronts((0.982, -0.374, 0.492), 0.546, 0.767, 4, red)
        if detail(
            "Iron corner straps, slatted toe shelf, right-hand cabinet trim and sockets"
        ):
            for s in sides:
                box((s * 1.272, 0, 0.073), (0.122, 0.784, 0.114), bark)
                for t in sides:
                    bolt((s * 1.183, t * 0.336, 0.999), 0.021, Z)
            for y in row(5, 0.139):
                box((-0.198, y, 0.187), (1.761, 0.127, 0.034), honey)
            socket("Vise", (-0.981, -0.211, 0.995))
            socket("Tools", (0, 0.337, 1))
    if i == 1:
        box(O, (2.531, 0.092, 1.172), oak)
        for s in sides:
            box((s * 1.237, -0.037, 0), (0.094, 0.146, 1.238), bark)
            box((0, -0.037, s * 0.581), (2.519, 0.141, 0.084), wood)
        if detail(
            "Fitted peg holes, a graduated wrench set, tool pegs, screwdrivers and tape"
        ):
            for x in row(23, 0.101):
                for z in row(10, 0.104):
                    disk((x, -0.047, z), 0.014, 0.008, umber, n=7, b=0)
            for j in range(5):
                x = -0.938 + j * 0.218
                with at((x, -0.098, 0.018 + j * 0.034)):
                    spanner(0.076 - j * 0.009, chrome, j % 2)
                cyl((x, -0.087, 0.261 + j * 0.003), 0.014, 0.088, iron, Y)
            box((0.446, -0.095, 0.006), (0.809, 0.131, 0.064), wood)
            for j in range(4):
                driver(
                    (0.167 + j * 0.181, -0.103, -0.297),
                    0.677 - j * 0.021,
                    [red, red, cherry, cherry][j],
                )
            with at((0.999, -0.109, 0.036)):
                hammer(0.646)
            ring((-0.056, -0.118, -0.341), 0.096, 0.041, gold, Y)
    if i == 2:
        casters(0.685, 0.379)
        box((0, 0, 0.537), (0.868, 0.537, 0.783), cherry, 0.044)
        fronts((0, -0.263, 0.538), 0.771, 0.713, 6, red)
        box((0, 0, 0.932), (0.88, 0.544, 0.041), rubber)
        if detail("Lift rail, lock and mechanic badge"):
            tube(
                [
                    (0.416, -0.181, 0.854),
                    (0.54, -0.181, 0.854),
                    (0.54, 0.182, 0.854),
                    (0.416, 0.182, 0.854),
                ],
                0.019,
                steel,
            )
            disk((0.369, -0.264, 0.914), 0.022, 0.026, gilt)
            with at((0.441, 0, 0.539), (0, 0, P / 2)):
                star((0, 0, 0), 0.132, ivory)
    if i == 3:
        for s in sides:
            beam((s * 1.007, 0, 0), (s * 1.007, 0, 1.847), 0.077, navy)
            for z in (0.152, 1.066):
                box((s * 1.002, 0, z), (0.087, 0.618, 0.078), iron)
                for t in sides:
                    beam(
                        (s * 0.982, t * 0.261, z),
                        (-s * 0.982, t * 0.261, z),
                        0.054,
                        steel,
                    )
        for j, x in enumerate(row(5, 0.376)):
            with at((x, 0, 0.497), scale=1):
                wheel(0.4, 0.298, ivory if j == 3 else gun, "road", detail=0)
        if detail("A second size of spare, brace bars and steel feet"):
            for s in sides:
                box((s * 1.003, 0, 0.059), (0.28, 0.879, 0.101), gun)
            for x in row(3, 0.527):
                with at((x, 0, 1.431)):
                    wheel(0.421, 0.388, red, "mud", detail=0)
    if i == 4:
        box((0, 0, 0), (1.912, 0.371, 0.076), oak)
        for s in sides:
            beam((s * 0.702, 0.146, -0.441), (s * 0.702, -0.111, -0.017), 0.055, bark)
        if detail("Oil tins with ribbed lids, stamped brackets and rag"):
            for j, x in enumerate(row(7, 0.252)):
                jar(
                    (x, 0, 0.038),
                    0.091 + 0.012 * (j % 2),
                    0.24 + 0.083 * (j % 3),
                    [red, green, orange, iron][j % 4],
                    steel,
                )
            box((0.671, -0.112, 0.054), (0.249, 0.228, 0.046), cream)
            box((0.672, -0.197, -0.059), (0.247, 0.044, 0.211), cream)
    if i == 5:
        box(O, (1.148, 0.389, 0.747), iron)
        for j in range(4):
            for k, x in enumerate(row(5, 0.218)):
                with at((x, -0.22, (j - 1.5) * 0.176)):
                    box(
                        O,
                        (0.197, 0.19, 0.157),
                        [sky, blue, aqua, teal][(j + k // 3) % 4],
                    )
                    if detail(
                        "Folded label sleeves, protruding pull lips and dark bin openings"
                    ):
                        box((0, -0.053, 0.079), (0.169, 0.067, 0.012), navy)
                        box((0, -0.099, -0.013), (0.127, 0.013, 0.052), ivory)
                        box((0, -0.105, 0.051), (0.171, 0.041, 0.018), steel)
    if i == 6:
        box((0, 0, 0.968), (1.392, 0.553, 1.931), pine, 0.039)
        for j, x in enumerate(row(3, 0.447)):
            with part("Door_" + str(j), (x - 0.215, -0.291, 0.994)):
                box((x, -0.291, 0.994), (0.432, 0.058, 1.794), green)
                if detail("Stamped ventilation gills, brass key locks and nameplates"):
                    for z in (0.344, 1.64):
                        for k in row(3, 0.058):
                            box((x, -0.324, z + k), (0.283, 0.024, 0.024), pine)
                    box((x, -0.328, 1.449), (0.203, 0.019, 0.074), ivory)
                    box((x + 0.136, -0.355, 1.014), (0.039, 0.091, 0.186), steel)
                    disk((x + 0.136, -0.401, 0.861), 0.028, 0.017, brass)
    if i == 7:
        casters(0.884, 0.475, 0.072, 0.072)
        for s in sides:
            for t in sides:
                cyl((s * 0.463, t * 0.249, 0.531), 0.022, 0.771, chrome)
        for z in (0.179, 0.503, 0.841):
            box((0, 0, z), (0.974, 0.563, 0.063), teal)
            if detail("Raised tray walls, rubber mats and curved push handle"):
                box((0, 0, z + 0.036), (0.877, 0.484, 0.017), rubber)
                for t in sides:
                    box((0, t * 0.261, z + 0.052), (0.883, 0.034, 0.082), aqua)
        tube(
            [
                (0.451, -0.25, 0.824),
                (0.585, -0.25, 0.969),
                (0.601, 0.25, 0.969),
                (0.451, 0.25, 0.824),
            ],
            0.026,
            gun,
        )
    if i == 8:
        box((0, 0, 0.409), (1.42, 1.047, 0.801), wood)
        planks((0, 0, 0.865), (1.532, 1.163, 0.112), honey, 9, False)
        for s in sides:
            with at(rot=(0, 0, (s + 1) * P / 2)):
                for x in row(2, 0.696):
                    fronts((x, -0.526, 0.415), 0.672, 0.691, 3, oak)
                if detail("Apron dog holes and cast iron boot guards"):
                    for x in row(9, 0.165):
                        cyl((x, -0.455, 0.921), 0.021, 0.006, bark)
                    box((0, -0.516, 0.049), (1.46, 0.089, 0.079), iron)
    if i == 9:
        box((0, 0, 0), (1.219, 0.396, 0.706), navy)
        for s in sides:
            with part("Door_" + str((s + 1) // 2), (s * 0.59, -0.211, 0)):
                box((s * 0.299, -0.218, 0), (0.586, 0.054, 0.664), sky)
                if detail("Milk glass insets, knobs and two hinge blocks"):
                    box((s * 0.299, -0.242, 0.048), (0.417, 0.027, 0.393), ice)
                    ell((s * 0.084, -0.293, -0.228), 0.046, gilt)
                    for z in (-0.219, 0.219):
                        cyl((s * 0.59, -0.216, z), 0.026, 0.114, steel)
    if i == 10:
        box((0, 0, 0.125), (0.582, 0.283, 0.233), pine, 0.034, k=2)
        with part("Lid", (0, 0.137, 0.238)):
            box((0, 0, 0.274), (0.591, 0.302, 0.08), green, 0.021)
            tube(
                [
                    (-0.09, 0, 0.308),
                    (-0.087, 0, 0.369),
                    (0.088, 0, 0.369),
                    (0.091, 0, 0.308),
                ],
                0.016,
                bark,
            )
        if detail("Chrome buckles, edge mouldings and clasp"):
            for s in sides:
                box((s * 0.163, -0.155, 0.23), (0.064, 0.031, 0.103), steel)
                box((s * 0.163, -0.177, 0.221), (0.047, 0.022, 0.042), brass)
                box((s * 0.282, 0, 0.049), (0.028, 0.288, 0.043), gun)
    if i == 11:
        lathe(
            O,
            [
                (0.299, 0),
                (0.354, 0.443),
                (0.314, 0.843),
                (0.283, 0.843),
                (0.297, 0.569),
            ],
            oak,
            n=18,
            cap=False,
            flat=True,
        )
        for z, r in [(0.084, 0.312), (0.671, 0.343), (0.818, 0.319)]:
            cyl((0, 0, z), r + 0.016, 0.066, gun)
        if detail("Rolled route maps, brass pins and lid seams"):
            for j in range(4):
                with at(
                    ((j % 2 - 0.5) * 0.246, (j // 2 - 0.5) * 0.239, 0.804),
                    (0.151 * (j - 1), 0.41 * (j % 2 - 0.5), 0),
                ):
                    h = 0.542 + 0.08 * j
                    cyl((0, 0, 0.132), 0.096, h, ivory if j != 1 else blue)
                    disk(
                        (0, 0, 0.133 + h * 0.5),
                        0.069,
                        0.007,
                        wood if j != 1 else navy,
                        Z,
                    )
                    ring((0, 0, 0.127 + h * 0.5), 0.056, 0.009, cream)
                    box((0, -0.095, 0.141), (0.032, 0.006, h * 0.887), gray)


@group(
    "tools",
    "open_spanner claw_hammer screwdriver bench_vise adjustable_wrench socket_ratchet combination_pliers pipe_wrench hacksaw mallet cordless_drill tape_measure torque_wrench blowtorch caulk_gun grease_oiler extension_reel welding_mask spirit_level clamp",
)
def tools(i, name):
    if i == 0:
        spanner(0.042)
    if i == 1:
        hammer()
    if i == 2:
        driver(O, 0.273, red)
    if i == 3:
        vise(O)
    if i in (4, 7):
        box((0, 0, 0.119), (0.046, 0.029, 0.234), red if i == 7 else gun, 0.012)
        box((0, 0, 0.245), (0.079, 0.041, 0.049), iron)
        if i == 4:
            poly(
                [
                    (-0.033, 0.217),
                    (-0.055, 0.235),
                    (-0.076, 0.295),
                    (-0.075, 0.352),
                    (-0.059, 0.359),
                    (-0.028, 0.322),
                    (-0.026, 0.284),
                    (0.05, 0.284),
                    (0.048, 0.259),
                    (0.014, 0.223),
                ],
                0,
                0.036,
                steel,
                F,
            )
            poly(
                [
                    (0.011, 0.276),
                    (0.012, 0.341),
                    (0.023, 0.341),
                    (0.065, 0.299),
                    (0.057, 0.266),
                ],
                0,
                0.039,
                gun,
                F,
            )
            box((-0.015, -0.019, 0.257), (0.083, 0.014, 0.036), iron)
        else:
            box((-0.034, 0, 0.281), (0.025, 0.031, 0.136), steel)
            box((0.004, 0, 0.354), (0.104, 0.045, 0.041), iron)
            box((0.018, 0, 0.279), (0.066, 0.048, 0.038), red)
        if detail("Knurled adjustment wheel, handle relief and serrated cutting faces"):
            box((0, -0.017, 0.114), (0.023, 0.005, 0.154), cherry if i == 7 else steel)
            if i == 4:
                for x in row(7, 0.005):
                    cyl((x - 0.014, -0.019, 0.255), 0.016, 0.004, gilt, X)
            else:
                for z in row(6, 0.005):
                    cyl((-0.027, 0, 0.247 + z), 0.032, 0.004, gun)
                for x in row(6, 0.009):
                    box(
                        (0.016 + x, 0, 0.334),
                        (0.006, 0.034, 0.014),
                        steel,
                        0.001,
                        (0, 0.4, 0),
                    )
    if i in (5, 12):
        r = 0.019 if i == 5 else 0.027
        h = 0.241 if i == 5 else 0.519
        cyl((0, 0, h * 0.489), r * 0.657, h, chrome)
        disk((0, 0, h), r * 1.88, r * 1.571, steel)
        cyl(
            (0, 0, 0.095 if i == 12 else 0.064),
            r * 1.183,
            h * 0.444,
            teal if i == 5 else tire,
        )
        if detail("Square drive, direction selector and calibrated handle grip"):
            box((0, 0.022, h), (0.029, 0.034, 0.029), iron)
            disk((0, -0.015, h), r * 1.167, 0.018, gun)
            box(
                (0.011, -0.026, h + 0.004),
                (0.032, 0.013, 0.009),
                red,
                0.003,
                (0, -0.218, 0),
            )
            for z in row(6, 0.012):
                ring((0, 0, 0.066 + z), r * 1.17, 0.0025, gun)
            if i == 12:
                cyl((0, 0, 0.219), 0.031, 0.047, steel)
                for j in range(7):
                    box(
                        (0, -0.018, 0.252 + j * 0.009),
                        (0.019 - j % 2 * 0.007, 0.004, 0.003),
                        ink,
                    )
    if i == 6:
        for s in sides:
            with part("Arm_" + str((s + 1) // 2), (0, 0, 0.154)):
                stick((s * 0.059, 0, 0), (0, 0, 0.157), 0.012, steel, 0.018)
                box(
                    (-s * 0.012, 0, 0.192),
                    (0.022, 0.025, 0.074),
                    gun,
                    0.004,
                    (0, 0.143 * s, 0),
                )
                if detail("Insulated arm boots, pivot rivet and central cutter"):
                    capsule(
                        (s * 0.058, 0, 0.006), (s * 0.022, 0, 0.111), 0.022, red, 0.018
                    )
                    ell((-0.021 * s, 0, 0.183), (0.012, 0.016, 0.017), steel)
        disk((0, 0, 0.153), 0.029, 0.041, chrome)
        disk((0, -0.019, 0.154), 0.015, 0.01, gun)
    if i == 8:
        tube(
            [
                (-0.212, 0, 0),
                (-0.203, 0, 0.097),
                (-0.157, 0, 0.129),
                (0.167, 0, 0.129),
                (0.221, 0, 0.062),
                (0.221, 0, 0),
            ],
            0.014,
            teal,
        )
        box((0, 0, 0.011), (0.422, 0.006, 0.019), steel)
        if detail("Tension adjuster, raked sawtooth blade and ergonomic handle"):
            box((0.239, 0, 0.031), (0.056, 0.043, 0.147), gold, 0.021, (0, -0.207, 0))
            cyl((-0.232, 0, 0.017), 0.014, 0.062, gun, X)
            for x in row(29, 0.013):
                box((x, 0, 0), (0.009, 0.006, 0.009), gun, 0.001, (0, 0.774, 0))
    if i == 9:
        cyl((0, 0, 0.178), 0.023, 0.346, oak)
        cyl((0, 0, 0.373), 0.072, 0.234, rubber, X, b=0.019)
        if detail("Banding and contrasting non-marking face"):
            for x in (-0.073, 0.073):
                cyl((x, 0, 0.373), 0.078, 0.013, iron, X)
            cyl((0.115, 0, 0.373), 0.069, 0.031, cream, X)
            ring((0, 0, 0.039), 0.025, 0.006, red)
    if i == 10:
        box((0, 0, 0.038), (0.129, 0.099, 0.074), tire, 0.018)
        box((0.013, 0, 0.136), (0.077, 0.076, 0.153), gold, 0.022, (0, -0.137, 0))
        box((0, 0, 0.227), (0.223, 0.102, 0.112), gold, 0.043, k=2)
        cyl((-0.134, 0, 0.233), 0.047, 0.067, iron, X, r2=0.051)
        cyl((-0.204, 0, 0.233), 0.009, 0.101, steel, X)
        if detail(
            "Keyless chuck, driver controls, battery foot, vent slots and belt clip"
        ):
            cyl((-0.175, 0, 0.233), 0.034, 0.031, gun, X)
            for x in row(4, 0.014):
                box(
                    (x + 0.057, -0.051, 0.235),
                    (0.006, 0.007, 0.041),
                    ink,
                    0.002,
                    (0, 0.263, 0),
                )
            box((-0.033, 0, 0.153), (0.037, 0.061, 0.039), rubber)
            box((0, 0, 0.061), (0.131, 0.103, 0.014), orange)
            box((0, -0.049, 0.033), (0.036, 0.016, 0.021), red)
            disk((-0.017, -0.047, 0.221), 0.024, 0.01, ivory)
    if i == 11:
        box((0.101, 0, 0.054), (0.118, 0.067, 0.113), gold, 0.029, k=2)
        disk((0.105, -0.024, 0.057), 0.044, 0.028, iron)
        box((-0.069, 0, 0.008), (0.249, 0.027, 0.004), lemon)
        if detail("Metric notches, end hook, lock switch and medallion"):
            for j in range(23):
                box(
                    (-0.185 + 0.01 * j, -0.006, 0.011),
                    (0.0016, 0.006 + 0.009 * (j % 5 == 0), 0.002),
                    coal,
                    0,
                )
            box((-0.193, 0, 0.001), (0.005, 0.03, 0.02), gun)
            box((0.059, 0, 0.102), (0.041, 0.039, 0.018), red)
            disk((0.105, -0.039, 0.057), 0.028, 0.008, cream)
            star((0.105, -0.044, 0.057), 0.018, orange)
    if i == 13:
        cyl((0, 0, 0.089), 0.067, 0.177, blue, b=0.019)
        cyl((0, 0, 0.194), 0.033, 0.062, steel)
        tube([(0, 0, 0.217), (0, 0, 0.256), (-0.089, 0, 0.278)], 0.015, brass)
        cyl((-0.119, 0, 0.287), 0.027, 0.083, gun, (-1, 0, 0.283))
        if detail("Gas control tap, collar, stamped bottom ring and flame badge"):
            ring((0, 0, 0.012), 0.062, 0.009, iron)
            ring((0, 0, 0.173), 0.051, 0.009, chrome)
            cyl((0.032, 0, 0.242), 0.013, 0.056, copper, X)
            cyl((0.061, 0, 0.242), 0.031, 0.026, red, X)
            poly([(-0.032, 0.061), (0.026, 0.061), (0, 0.129)], 0.067, 0.005, gold, F)
    if i == 14:
        cyl((-0.051, 0, 0.142), 0.038, 0.251, white, X)
        box((-0.035, 0, 0.111), (0.288, 0.053, 0.027), red)
        stick((-0.175, 0, 0.141), (-0.261, 0, 0.141), 0.023, cream, 0.005)
        box((0.113, 0, 0.074), (0.034, 0.049, 0.147), red, 0.012, (0, -0.184, 0))
        if detail("Trigger linkage, plunger rod and tube wrap"):
            cyl((0.156, 0, 0.142), 0.008, 0.178, gun, X)
            box((0.239, 0, 0.161), (0.014, 0.014, 0.048), gun)
            box((0.074, 0, 0.061), (0.017, 0.023, 0.099), coal, 0.006, (0, 0.158, 0))
            for x in (-0.143, -0.113, 0.066):
                cyl((x, 0, 0.142), 0.041, 0.016, orange, X)
    if i == 15:
        cyl((0, 0, 0.057), 0.079, 0.115, red, r2=0.047, b=0.008)
        cyl((0, 0, 0.124), 0.042, 0.029, gun)
        stick((-0.016, 0, 0.132), (-0.164, 0, 0.289), 0.013, steel, 0.004)
        if detail("Oil trigger, bent carry handle and fill band"):
            tube(
                [
                    (0.036, 0, 0.126),
                    (0.104, 0, 0.129),
                    (0.116, 0, 0.074),
                    (0.062, 0, 0.054),
                ],
                0.009,
                cherry,
            )
            beam((0, 0, 0.127), (0.091, 0, 0.169), 0.014, brass)
            ring((0, 0, 0.018), 0.072, 0.005, cream)
    if i == 16:
        for s in sides:
            cyl((0, s * 0.113, 0.214), 0.191, 0.023, teal, Y)
            tube(
                [
                    (-0.131, s * 0.149, 0.012),
                    (0.126, s * 0.149, 0.012),
                    (0, s * 0.149, 0.214),
                ],
                0.016,
                gun,
            )
            cyl((0, s * 0.137, 0.213), 0.046, 0.061, iron, Y)
        cyl((0, 0, 0.213), 0.128, 0.206, coal, Y)
        if detail("Individual turns, breaker switch, plug outlets and foldaway handle"):
            for y in row(9, 0.021):
                ring((0, y, 0.213), 0.138, 0.011, orange, Y)
            for x in row(2, 0.182):
                disk((x, -0.134, 0.235), 0.041, 0.026, ivory)
                for t in sides:
                    disk((x + 0.013 * t, -0.149, 0.235), 0.006, 0.005, iron)
            box((0, -0.143, 0.123), (0.036, 0.031, 0.034), red)
            tube(
                [
                    (-0.086, 0, 0.213),
                    (-0.074, 0, 0.445),
                    (0.092, 0, 0.445),
                    (0.131, 0, 0.211),
                ],
                0.014,
                gun,
            )
    if i == 17:
        ell((0, 0, 0.167), (0.173, 0.132, 0.202), iron, q=0.68)
        box((0, -0.121, 0.208), (0.247, 0.066, 0.143), coal, 0.028)
        box((0, -0.158, 0.211), (0.203, 0.021, 0.092), pine)
        if detail("Filter glints, side ratchets, chin shield and top shield lip"):
            for s in sides:
                disk((s * 0.174, 0, 0.192), 0.049, 0.036, gold, X)
                box(
                    (s * 0.061, -0.173, 0.21),
                    (0.012, 0.006, 0.079),
                    aqua,
                    0.002,
                    (0, 0.343, 0),
                )
            box((0, -0.164, 0.277), (0.249, 0.043, 0.026), iron)
            box((0, -0.096, 0.049), (0.223, 0.119, 0.124), gun, 0.04, (0.228, 0, 0))
    if i == 18:
        box(O, (0.724, 0.045, 0.073), gold)
        for s in sides:
            box((s * 0.359, 0, 0), (0.042, 0.048, 0.078), rubber)
        if detail("Horizontal and plumb vials, bubbles and graduations"):
            for x in (-0.254, 0, 0.254):
                with at((x, -0.026, 0), (0, 0 if not x else P * 0.5, 0)):
                    box(O, (0.076, 0.017, 0.044), coal)
                    cyl((0, -0.009, 0), 0.013, 0.057, lime, X)
                    ell((0, -0.018, 0), (0.01, 0.008, 0.01), white)
                    for s in sides:
                        cyl((s * 0.014, -0.009, 0), 0.014, 0.003, iron, X)
    if i == 19:
        arc((0.019, 0, 0.151), 0.093, 0.022, red, 0.5 * P, 1.5 * P)
        for z in (0.058, 0.242):
            box((0.042, 0, z), (0.091, 0.046, 0.057), cherry)
        cyl((0.054, 0, 0.084), 0.014, 0.199, gun)
        if detail("Thrust pad, screw thread and sliding crossbar"):
            cyl((0.054, 0, 0.182), 0.033, 0.019, steel)
            cyl((0.043, 0, 0.007), 0.007, 0.122, steel, X)
            for z in row(8, 0.009):
                ring((0.054, 0, 0.127 + z), 0.014, 0.003, chrome)


@group(
    "machines",
    "two_post_lift scissor_table engine_crane floor_jack tire_changer air_compressor drill_press bench_grinder",
)
def machines(i, name):
    if i == 0:
        for s in sides:
            x = s * 1.696
            box((x, 0, 0.082), (0.664, 0.928, 0.152), gun)
            box((x, 0, 1.842), (0.369, 0.479, 3.585), blue, 0.035)
            box((x - s * 0.186, 0, 1.712), (0.066, 0.276, 3.383), iron)
        with part("Carriage", (0, 0, 0.436)):
            for s in sides:
                box((s * 1.617, 0, 0.506), (0.476, 0.531, 0.581), navy, 0.036)
                for t in sides:
                    p = (s * 0.794, t * 1.103, 0.291)
                    beam((s * 1.543, t * 0.224, 0.307), p, 0.18, gold)
                    cyl(p, 0.13, 0.209, gun)
                    cyl((p[0], p[1], 0.416), 0.143, 0.049, rubber)
            socket("Vehicle", (0, 0, 0.441))
        if detail("Column guards, stops, switch pod, anchor bolts and caution bands"):
            for s in sides:
                for z in (0.842, 0.967, 1.092):
                    box((s * 1.699, 0, z), (0.381, 0.486, 0.054), gold)
                for t in sides:
                    studs(
                        (s * 1.479, t * 0.354, 0.158),
                        (s * 1.919, t * 0.354, 0.158),
                        3,
                        0.037,
                        Z,
                    )
            box((1.698, -0.283, 1.423), (0.274, 0.18, 0.386), iron)
            for z, c in [(1.313, red), (1.503, mint)]:
                disk((1.693, -0.394, z), 0.059, 0.069, c)
    if i == 1:
        box((0, 0, 0.079), (2.234, 3.692, 0.141), gun)
        for s in sides:
            for t in sides:
                x = s * 0.872 + 0.078 * t
                beam((x, -1.444 * t, 0.185), (x, 1.444 * t, 1.058), 0.153, orange)
        with part("Platform", (0, 0, 1.142)):
            box((0, 0, 1.144), (2.374, 3.841, 0.189), red)
            for s in sides:
                box((s * 0.823, 0, 1.248), (0.499, 3.821, 0.047), tire)
            socket("Vehicle", (0, 0, 1.263))
            if detail("Edge stripes, approach plates, side pivot discs and ram"):
                for y in row(12, 0.304):
                    box((-1.116, y, 1.243), (0.116, 0.194, 0.018), lemon)
                for s in sides:
                    box(
                        (s * 0.823, -2.211, 1.192),
                        (0.531, 0.648, 0.088),
                        iron,
                        0.019,
                        (0.21, 0, 0),
                    )
        cyl((0, 0, 0.614), 0.113, 2.164, steel, X)
        stick((0, -1.456, 0.082), (0, 0, 0.609), 0.124, navy)
    if i == 2:
        for s in sides:
            beam((s * 0.347, 0.64, 0.094), (s * 0.551, -0.924, 0.094), 0.117, red)
            beam((s * 0.388, 0.27, 0.11), (0, 0.599, 0.85), 0.068, red)
            for y in (-0.902, 0.601):
                disk((s * (0.554 if y < 0 else 0.361), y, 0.06), 0.067, 0.069, iron, X)
        box((0, 0.609, 0.138), (0.894, 0.113, 0.141), cherry)
        box((0, 0.608, 0.898), (0.141, 0.163, 1.557), cherry)
        with part("Boom", (0, 0.614, 1.601)):
            beam((0, 0.663, 1.611), (0, -0.688, 2.141), 0.127, red)
            beam((0, -0.688, 2.141), (0, -1.074, 2.289), 0.084, iron)
            stick((0, -1.07, 2.274), (0, -1.07, 1.96), 0.023, steel)
            arc((0, -1.07, 1.899), 0.072, 0.021, gilt, 0.431 * P, 1.91 * P)
            socket("Engine", (0, -1.07, 1.864))
        if detail("Chromed piston, link plates, anchor pin and inspection stripe"):
            stick((0, 0.61, 0.481), (0, -0.19, 1.919), 0.049, chrome)
            stick((0, 0.61, 0.48), (0, 0.122, 1.341), 0.081, gun)
            cyl((0, 0.607, 1.595), 0.063, 0.227, steel, X)
            for y in row(3, 0.081):
                box(
                    (0, y - 0.466, 2.061 - y * 0.36),
                    (0.131, 0.051, 0.137),
                    ivory,
                    0.003,
                    (-0.371, 0, 0),
                )
    if i == 3:
        box((0, 0, 0.071), (0.294, 0.766, 0.079), red)
        for s in sides:
            for y in (-0.273, 0.227):
                cyl((s * 0.147, y, 0.055), 0.053, 0.047, tire, X)
        with part("Arm", (0, 0.186, 0.101)):
            beam((0, 0.211, 0.093), (0, -0.247, 0.241), 0.112, cherry)
            cyl((0, -0.254, 0.264), 0.084, 0.063, gun)
        with part("Handle", (0, 0.325, 0.069)):
            stick((0, 0.281, 0.068), (0, 0.849, 0.892), 0.024, iron)
        if detail("Foam grip, side braces, saddle pad and gold hinge pin"):
            stick((0, 0.714, 0.697), (0, 0.849, 0.892), 0.032, rubber)
            for s in sides:
                beam((s * 0.108, 0.299, 0.096), (s * 0.107, 0.19, 0.181), 0.041, red)
            cyl((0, 0.203, 0.129), 0.038, 0.237, brass, X)
    if i == 4:
        box((0, 0, 0.371), (0.836, 0.759, 0.718), blue, 0.063)
        box((0, 0.398, 0.959), (0.177, 0.197, 1.64), navy)
        box((0, 0.081, 1.657), (0.112, 0.788, 0.137), iron)
        cyl((0, -0.171, 1.317), 0.049, 0.698, steel)
        with part("Turntable", (0, 0, 0.762)):
            cyl((0, 0, 0.766), 0.444, 0.082, gun)
            for a, b in circle(4):
                box((a * 0.291, b * 0.291, 0.869), (0.126, 0.126, 0.136), chrome)
        if detail("Bead arm, motor pedals, dial and safety pad"):
            for x in row(3, 0.215):
                box(
                    (x, -0.452, 0.124),
                    (0.107, 0.247, 0.044),
                    iron,
                    0.012,
                    (0.378, 0, 0),
                )
            gauge((-0.217, -0.404, 0.519), 0.117)
            box((0, -0.193, 0.998), (0.206, 0.11, 0.067), gold)
            cyl((0, -0.173, 1.684), 0.081, 0.149, red)
    if i == 5:
        cyl((0, 0, 0.313), 0.241, 0.91, coral, X, b=0.106, n=24)
        for s in sides:
            cyl((s * 0.309, 0, 0.09), 0.105, 0.476, tire, Y)
            cyl((s * 0.31, 0, 0.09), 0.058, 0.494, steel, Y)
        box((-0.041, 0, 0.648), (0.482, 0.323, 0.227), gun, 0.039)
        cyl((-0.108, 0, 0.766), 0.102, 0.221, steel)
        if detail(
            "Finned motor casing, intake, tow bar, pressure dial and coiled air line"
        ):
            for z in row(5, 0.034):
                cyl((-0.108, 0, 0.788 + z), 0.118, 0.022, iron)
            tube([(0.229, 0, 0.502), (0.448, 0, 0.596), (0.524, 0, 0.759)], 0.023, gun)
            cyl((0.524, 0, 0.76), 0.034, 0.302, tire, Y)
            gauge((0.11, -0.164, 0.733), 0.084)
            for x in row(4, 0.034):
                ring((0.126 + x, -0.211, 0.344), 0.129, 0.016, gold, X)
            box((-0.184, -0.232, 0.321), (0.272, 0.029, 0.107), ivory)
    if i == 6:
        box((0, 0, 0.034), (0.448, 0.616, 0.063), teal)
        cyl((0, 0.19, 0.432), 0.042, 0.844, steel)
        box((0, 0, 0.836), (0.283, 0.674, 0.187), green, 0.059, k=2)
        box((0, -0.073, 0.284), (0.404, 0.449, 0.068), gun)
        with part("Chuck", (0, -0.209, 0.737)):
            cyl((0, -0.209, 0.694), 0.061, 0.135, gun)
            cyl((0, -0.209, 0.523), 0.014, 0.209, chrome)
        if detail("Three-spoke feed wheel, fence track and slotted bed"):
            for x, y in circle(3):
                stick(
                    (0.162, -0.129, 0.811),
                    (0.163, -0.121 + 0.203 * x, 0.811 + 0.203 * y),
                    0.013,
                    chrome,
                )
                ell((0.166, -0.121 + 0.203 * x, 0.811 + 0.203 * y), 0.038, red)
            for x in row(4, 0.079):
                box((x, -0.079, 0.319), (0.016, 0.283, 0.011), ink)
            cyl((0, 0.194, 0.617), 0.106, 0.243, iron)
    if i == 7:
        box((0, 0, 0.041), (0.357, 0.261, 0.082), navy)
        cyl((0, 0, 0.173), 0.125, 0.441, blue, X)
        for s in sides:
            with part("Disc_" + ("L" if s < 0 else "R"), (s * 0.261, 0, 0.183)):
                cyl((s * 0.269, 0, 0.184), 0.157, 0.07, gray if s < 0 else stone, X)
                cyl((s * 0.269, 0, 0.183), 0.063, 0.091, gun, X)
            if detail("Spark guards, tool rests, spindle nuts and starter switch"):
                box((s * 0.267, -0.188, 0.137), (0.152, 0.102, 0.024), iron)
                box(
                    (s * 0.268, -0.164, 0.299),
                    (0.177, 0.012, 0.162),
                    glass,
                    0.004,
                    (0.159, 0, 0),
                )
                bolt((s * 0.318, 0, 0.185), 0.03, X)
        box((0, -0.131, 0.113), (0.067, 0.043, 0.062), red)


@group(
    "lighting",
    "barn_pendant work_lamp strip_light miners_lantern wall_sconce inspection_light",
)
def lighting(i, name):
    if i == 0:
        cyl((0, 0, 0.671), 0.014, 0.913, coal)
        lathe(
            O,
            [
                (0.341, 0),
                (0.339, 0.053),
                (0.191, 0.123),
                (0.132, 0.214),
                (0.097, 0.224),
                (0.089, 0.301),
            ],
            green,
            24,
        )
        ell((0, 0, -0.021), (0.129, 0.129, 0.108), lamp)
        if detail("Rolled brass shade, porcelain socket and ceiling cup"):
            ring((0, 0, 0.017), 0.339, 0.016, brass)
            cyl((0, 0, 0.307), 0.077, 0.068, gun)
            cyl((0, 0, 1.122), 0.135, 0.059, iron)
            ring((0, 0, 0.39), 0.061, 0.014, steel, Y)
    if i == 1:
        cyl((0, 0, 0.021), 0.152, 0.043, red)
        path = [(0, 0, 0.036), (-0.187, 0.056, 0.283), (0.011, 0, 0.531)]
        tube(path, 0.022, steel)
        with at((0.051, -0.014, 0.497), (0.143, -0.893, 0)):
            cyl(O, 0.127, 0.166, red, r2=0.051)
            ell((0, 0, -0.07), 0.059, lamp)
        if detail("Spring hinge, arm pivots and base switch"):
            for p in path:
                disk(p, 0.046, 0.083, gun)
            shock((-0.023, 0.03, 0.094), (-0.151, 0.031, 0.192), 0.018, teal)
            cyl((0.075, 0, 0.05), 0.025, 0.023, coal)
    if i == 2:
        box((0, 0, 0), (1.338, 0.241, 0.069), iron)
        for s in sides:
            cyl((0, 0.061 * s, -0.059), 0.034, 1.243, white, X)
            if detail("End caps, stems, starters and protective cage"):
                box((s * 0.617, 0, -0.057), (0.073, 0.217, 0.081), ivory)
                cyl((s * 0.455, 0, 0.194), 0.011, 0.361, steel)
        for x in row(6, 0.193):
            cyl((x, 0, -0.096), 0.006, 0.227, gun, Y)
    if i == 3:
        cyl((0, 0, 0.067), 0.141, 0.134, red, r2=0.091)
        cyl((0, 0, 0.231), 0.101, 0.218, lamp, b=0.031)
        cyl((0, 0, 0.374), 0.143, 0.091, red, r2=0.071)
        if detail("Hanger wire, glass cage, vent holes and wick dial"):
            arc((0, 0, 0.352), 0.155, 0.008, gun)
            for x, y in circle(6):
                cyl((x * 0.112, y * 0.112, 0.233), 0.009, 0.233, gun)
                cyl((x * 0.055, y * 0.055, 0.416), 0.012, 0.013, ink)
            disk((0, -0.137, 0.063), 0.034, 0.039, gilt)
    if i == 4:
        disk((0, 0, 0.087), 0.139, 0.074, iron)
        tube(
            [
                (0, -0.034, 0.087),
                (0, -0.121, 0.228),
                (0, -0.326, 0.228),
                (0, -0.326, 0.148),
            ],
            0.023,
            brass,
        )
        cyl((0, -0.326, 0.118), 0.158, 0.109, teal, r2=0.058)
        ell((0, -0.326, 0.016), 0.089, lamp)
        if detail("Tassel switch, rim and decorative bracket"):
            ring((0, -0.326, 0.063), 0.156, 0.012, gun)
            cyl((-0.103, -0.324, 0.019), 0.005, 0.241, brass)
            ell((-0.103, -0.324, -0.101), 0.019, copper)
            for s in sides:
                bolt((s * 0.088, -0.047, 0.098), 0.017, Y)
    if i == 5:
        cyl((0, 0, 0.112), 0.048, 0.221, rubber)
        cyl((0, 0, 0.357), 0.061, 0.252, lamp)
        if detail("Hook, protective wire cage and side toggle"):
            for a, b in circle(7):
                cyl((a * 0.071, b * 0.071, 0.356), 0.006, 0.279, iron)
            for z in (0.223, 0.496):
                cyl((0, 0, z), 0.077, 0.041, orange)
            arc((0, 0, 0.589), 0.073, 0.009, gun, -0.5 * P, 1.114 * P)
            box((0, -0.049, 0.144), (0.028, 0.017, 0.037), red)


@group(
    "furniture",
    "rolling_stool oak_chair parts_desk lounge_sofa enamel_sink coffee_stand rug_with_chevrons change_bench",
)
def furniture(i, name):
    if i == 0:
        for a, b in circle(5):
            stick((0, 0, 0.144), (0.246 * a, 0.246 * b, 0.078), 0.029, gun)
            ell((0.245 * a, 0.245 * b, 0.044), 0.044, rubber)
        cyl((0, 0, 0.271), 0.045, 0.339, steel)
        cyl((0, 0, 0.466), 0.213, 0.103, red, b=0.039, n=24)
        if detail("Stitched seat edge, release lever and foot ring"):
            ring((0, 0, 0.461), 0.209, 0.009, cream)
            ring((0, 0, 0.129), 0.151, 0.015, steel)
            stick((0, 0, 0.358), (0.217, 0.052, 0.356), 0.012, iron)
            ell((0.217, 0.052, 0.356), 0.028, ink)
    if i == 1:
        legs_table(O, 0.513, 0.517, 0.479)
        for s in sides:
            box((s * 0.218, 0.214, 0.691), (0.057, 0.057, 0.616), wood)
        box((0, 0.214, 0.919), (0.45, 0.057, 0.158), oak)
        if detail("Curved back, maple spindles and cross rails"):
            for x in row(4, 0.084):
                cyl((x, 0.214, 0.651), 0.019, 0.397, honey)
            for y in row(2, 0.364):
                cyl((0, y, 0.213), 0.024, 0.424, bark, X)
    if i == 2:
        legs_table(O, 1.633, 0.747, 0.839, pine, honey)
        box((0.421, 0, 0.479), (0.544, 0.613, 0.582), green)
        fronts((0.42, -0.307, 0.481), 0.51, 0.516, 3, teal)
        if detail("Rolling pencil, enamel blotter and letter cubbies"):
            box((-0.221, 0, 0.851), (0.662, 0.412, 0.018), green)
            cyl((-0.302, 0.161, 0.875), 0.011, 0.236, gold, X)
            box((0.476, 0.196, 0.989), (0.484, 0.292, 0.307), oak)
            for z in row(3, 0.091):
                box((0.476, 0.046, 0.989 + z), (0.427, 0.033, 0.059), bark)
    if i == 3:
        tapered_legs(1.369, 0.517, 0.197, 0.055)
        box((0, 0, 0.267), (1.723, 0.819, 0.282), wine, 0.119, k=2)
        box(
            (0, 0.277, 0.637), (1.642, 0.297, 0.728), cherry, 0.119, (-0.159, 0, 0), k=2
        )
        for s in sides:
            box((s * 0.784, -0.052, 0.449), (0.228, 0.781, 0.443), red, 0.098, k=2)
            box((s * 0.343, -0.083, 0.459), (0.672, 0.647, 0.197), coral, 0.081, k=2)
            if detail("Back buttons, segmented arm rolls and piping"):
                for x in (0.154, 0.458):
                    ell((x * s, 0.119, 0.766), (0.038, 0.027, 0.039), wine)
                cyl((s * 0.78, -0.056, 0.652), 0.117, 0.761, cherry, Y, b=0.061)
                box((s * 0.348, -0.406, 0.46), (0.616, 0.019, 0.021), peach)
    if i == 4:
        for s in sides:
            box((s * 0.411, 0, 0.382), (0.079, 0.493, 0.761), green)
        box((0, 0, 0.728), (0.946, 0.623, 0.237), ivory, 0.064, k=2)
        box((0, -0.043, 0.842), (0.727, 0.411, 0.029), fog, 0.013)
        box((0, 0.286, 0.94), (0.928, 0.071, 0.391), white)
        if detail("Spout, cross taps, drain basket and visible P trap"):
            tube(
                [
                    (0, 0.196, 0.86),
                    (0, 0.196, 1.11),
                    (0, 0.141, 1.17),
                    (0, -0.043, 1.166),
                    (0, -0.076, 1.083),
                ],
                0.024,
                chrome,
            )
            for s in sides:
                cyl((s * 0.179, 0.18, 0.91), 0.028, 0.124, chrome)
                cyl((s * 0.179, 0.18, 0.979), 0.018, 0.132, blue if s < 0 else red, X)
                box((0, s * 0.259, 0.851), (0.951, 0.061, 0.073), white)
            cyl((0, 0, 0.864), 0.062, 0.021, steel)
            tube(
                [
                    (0, 0, 0.668),
                    (0, 0, 0.321),
                    (0, 0.045, 0.269),
                    (0, 0.15, 0.27),
                    (0, 0.191, 0.386),
                    (0, 0.311, 0.386),
                ],
                0.044,
                gun,
            )
    if i == 5:
        legs_table(O, 0.917, 0.602, 0.832, iron, oak)
        box((-0.126, 0.019, 1.04), (0.443, 0.462, 0.412), red, 0.059)
        box((-0.127, -0.199, 1.019), (0.396, 0.079, 0.231), gun)
        if detail("Steam tube, dial, cup and sugar bowl with serving spoon"):
            gauge((-0.129, -0.227, 1.193), 0.061)
            disk((0.013, -0.228, 1.19), 0.037, 0.039, mint)
            box((-0.126, -0.221, 0.894), (0.398, 0.211, 0.046), iron)
            cyl((-0.141, -0.267, 0.959), 0.068, 0.104, white)
            arc((-0.072, -0.257, 0.962), 0.036, 0.009, white, -0.55 * P, 0.54 * P)
            tube(
                [
                    (-0.024, -0.219, 1.111),
                    (0.036, -0.257, 1.056),
                    (0.066, -0.296, 1.011),
                ],
                0.009,
                steel,
            )
            jar((0.286, -0.079, 0.836), 0.111, 0.196, cream, green)
    if i == 6:
        box((0, 0, 0.013), (1.861, 1.293, 0.026), red)
        for y in row(2, 1.031):
            box((0, y, 0.027), (1.833, 0.07, 0.011), cream)
        if detail("Stepped woven diamonds and separate tassels"):
            for x in row(3, 0.552):
                for s in sides:
                    for t in sides:
                        beam(
                            (x + s * 0.244, 0, 0.037),
                            (x, t * 0.334, 0.037),
                            (0.073, 0.017),
                            honey if s == t else ivory,
                            roll=0,
                        )
                box((x, 0, 0.039), (0.143, 0.143, 0.011), wine, rot=(0, 0, P / 4))
            for y in row(21, 0.056):
                for s in sides:
                    cyl((s * 0.971, y, 0.012), 0.012, 0.113, ivory, X, n=6)
    if i == 7:
        for s in sides:
            box((s * 0.682, 0, 0.221), (0.104, 0.422, 0.448), teal)
            box((s * 0.684, 0.186, 1.159), (0.091, 0.092, 1.681), teal)
        planks((0, 0, 0.471), (1.662, 0.484, 0.083), oak, 4, False)
        box((0, 0.184, 1.714), (1.669, 0.089, 0.191), wood)
        if detail("Bent coat hooks, wire shoe shelf and small cubby"):
            for x in row(5, 0.322):
                tube(
                    [
                        (x, 0.141, 1.737),
                        (x, 0.091, 1.641),
                        (x, 0.013, 1.641),
                        (x, -0.031, 1.71),
                    ],
                    0.019,
                    brass,
                )
                ell((x, -0.031, 1.71), 0.026, gilt)
            for y in row(5, 0.083):
                cyl((0, y, 0.171), 0.017, 1.321, gun, X)
            box((0, 0.069, 1.963), (1.621, 0.398, 0.059), oak)


def card(p, i, w=0.83, tilt=0):
    """Small reliefs correspond to the three pinned jobs in the garage concept."""
    with at(p, (0, tilt, 0), w):
        box(O, (1, 0.046, 0.796), ivory)
        box((0, -0.026, 0.037), (0.885, 0.018, 0.588), [teal, leaf, sky][i])
        if i == 0:
            ell((-0.041, -0.044, 0.035), (0.217, 0.043, 0.129), orange)
            for s in sides:
                ell(
                    (0.161, -0.05, 0.035 + s * 0.068),
                    (0.133, 0.031, 0.059),
                    gold,
                    (0, -s * 0.551, 0),
                )
            disk((-0.148, -0.092, 0.071), 0.031, 0.016, eye)
            if detail("Goldfish bubbles and water weeds"):
                for j in range(3):
                    ring(
                        (-0.314 + j * 0.025, -0.058, 0.147 + j * 0.063),
                        0.02,
                        0.008,
                        ice,
                        Y,
                        n=10,
                    )
                    ell(
                        (0.243 + j * 0.051, -0.057, -0.164),
                        (0.023, 0.018, 0.074 + 0.016 * j),
                        lime,
                        (0, 0.222 * j - 0.131, 0),
                    )
        if i == 1:
            ell((0.088, -0.064, -0.076), (0.282, 0.052, 0.182), wood)
            ell((-0.138, -0.1, -0.057), (0.179, 0.061, 0.158), bark)
            for s in sides:
                disk((-0.138 + s * 0.121, -0.099, 0.065), 0.049, 0.047, wood)
            if detail("Closed eyes, cream muzzle, pines and dozing marks"):
                ell((-0.147, -0.156, -0.117), (0.094, 0.022, 0.063), sand)
                ell((-0.153, -0.179, -0.099), (0.035, 0.011, 0.017), eye)
                for s in sides:
                    arc(
                        (-0.139 + s * 0.079, -0.164, -0.038),
                        0.027,
                        0.008,
                        ink,
                        P,
                        2 * P,
                    )
                for j in range(2):
                    x = 0.114 * j + 0.127
                    z = 0.159 + j * 0.061
                    tube(
                        [
                            (x, -0.056, z),
                            (x + 0.065, -0.056, z),
                            (x, -0.056, z - 0.073),
                            (x + 0.065, -0.056, z - 0.073),
                        ],
                        0.009,
                        white,
                    )
                poly(
                    [(-0.41, 0.033), (-0.28, 0.033), (-0.34, 0.248)],
                    0.039,
                    0.017,
                    pine,
                    F,
                )
        if i == 2:
            with at((0, -0.096, 0.083), (0, 0.622, 0)):
                arc(O, 0.129, 0.064, red)
                for s in sides:
                    cyl((s * 0.129, 0, -0.073), 0.065, 0.163, red)
                    cyl((s * 0.129, 0, -0.192), 0.065, 0.087, chrome)
            if detail("Attraction sparks and loose hex nut"):
                for j in range(3):
                    a = 0.691 * j - 0.458
                    stick(
                        (0.212 * cos(a), -0.083, 0.119 + 0.212 * sin(a)),
                        (0.315 * cos(a), -0.082, 0.119 + 0.315 * sin(a)),
                        0.018,
                        lemon,
                    )
                ring((-0.278, -0.064, -0.173), 0.044, 0.023, iron, Y, 6)
        if detail("Push pin with enamel head"):
            disk((0, -0.057, 0.341), 0.032, 0.094, gun)
            ell((0, -0.104, 0.341), 0.052, [red, blue, gold][i])


@group("dispatch", "job_board goldfish_job bear_job magnet_job checklist route_ledger")
def dispatch(i, name):
    if i == 0:
        box(O, (2.782, 0.116, 1.958), "bc7745", 0.037)
        for s in sides:
            box((s * 1.361, -0.059, 0), (0.139, 0.191, 2.046), wood)
            box((0, -0.058, s * 0.964), (2.842, 0.191, 0.14), oak)
        if detail("Three illustrated miniature job cards, task list and chalk ledge"):
            card((-0.696, -0.079, 0.378), 0, 1.08, -0.104)
            card((0.604, -0.079, 0.381), 1, 1.094, 0.078)
            card((-0.322, -0.081, -0.428), 2, 0.976, 0.079)
            with at((0.776, -0.088, -0.466), (0, 0.106, 0), 0.794):
                dispatch(4, "")
            box((0, -0.186, -0.976), (2.846, 0.263, 0.067), wood)
            for s in sides:
                for t in sides:
                    bolt((s * 1.346, -0.158, t * 0.958), 0.036, Y)
    elif i < 4:
        card(O, i - 1)
    if i == 4:
        box(O, (0.654, 0.033, 0.832), cream)
        for z in row(4, 0.16):
            box((0.048, -0.023, z), (0.331, 0.011, 0.023), bark)
            box((-0.214, -0.027, z), (0.089, 0.019, 0.093), wood)
            box((-0.214, -0.035, z), (0.062, 0.009, 0.064), white)
        if detail("Ink ticks, heading and brass tack"):
            for z in (0.083, 0.242):
                tube(
                    [
                        (-0.244, -0.044, z),
                        (-0.21, -0.044, z - 0.028),
                        (-0.158, -0.044, z + 0.052),
                    ],
                    0.011,
                    green,
                )
            box((0.011, -0.019, 0.336), (0.349, 0.012, 0.034), cherry)
            ell((0, -0.043, 0.39), 0.041, red)
    if i == 5:
        for s in sides:
            with at((s * 0.134, 0, 0.019), (0, -s * 0.149, 0)):
                box((0, 0, 0), (0.282, 0.36, 0.044), wine)
                box((0, 0, 0.031), (0.264, 0.331, 0.029), ivory)
                if detail("Route traces, stop markers, red bookmark and page rules"):
                    if s < 0:
                        xy = [
                            (-0.091, -0.104),
                            (0.038, -0.046),
                            (-0.023, 0.073),
                            (0.094, 0.122),
                        ]
                        tube([(x, y, 0.048) for x, y in xy], 0.006, red)
                        for x, y in xy:
                            cyl((x, y, 0.052), 0.013, 0.013, gold)
                    else:
                        for y in row(9, 0.032):
                            box((0, y, 0.05), (0.199, 0.006, 0.006), sky)
                        box((-0.071, -0.061, 0.055), (0.023, 0.351, 0.009), cherry)


@group(
    "spares",
    "tire_stack gasket_set loose_pistons alternator radiator_core brake_disc old_battery clutch_fan coil_bin bolt_tray",
)
def spares(i, name):
    if i == 0:
        for j in range(3):
            with at((0.027 * j, -0.031 * j, 0.12 + 0.242 * j), (0, 0, 0.126 * j)):
                lathe(
                    O,
                    [
                        (0.21, -0.113),
                        (0.319, -0.113),
                        (0.372, -0.06),
                        (0.372, 0.06),
                        (0.321, 0.116),
                        (0.211, 0.116),
                    ],
                    rubber,
                    n=24,
                    closed=True,
                    cap=False,
                )
                if detail("Raised sidewall stripe and slanted tread blocks"):
                    for a in range(24):
                        with at(rot=(0, 0, a * P / 12)):
                            box(
                                (0.366, 0, 0),
                                (0.024, 0.061, 0.143),
                                tire,
                                0.008,
                                (0.27, 0, 0),
                            )
                    for s in sides:
                        ring((0, 0, s * 0.112), 0.253, 0.006, slate, n=24)
    if i == 1:
        for x in row(4, 0.116):
            ring((x, 0, 0.011), 0.058, 0.009, gun)
            for s in sides:
                box((x, s * 0.069, 0.011), (0.125, 0.018, 0.016), gun)
            if detail("Oilways, cylinder seals and fastener seats"):
                ring((x, 0, 0.015), 0.046, 0.006, copper)
                for s in sides:
                    ring((x + 0.04, s * 0.084, 0.013), 0.013, 0.006, steel, n=10)
    if i == 2:
        for j in range(3):
            with at((0.144 * j - 0.15, 0, 0.011), (0, 0, 0.23 * j - 0.23)):
                cyl((0, 0, 0.088), 0.058, 0.101, steel)
                beam((0, 0, 0.064), (0, -0.184, 0.036), (0.029, 0.033), gun)
                ring((0, -0.187, 0.034), 0.037, 0.012, iron)
                if detail("Compression rings, small end pins and machined crown"):
                    for z in row(3, 0.012):
                        cyl((0, 0, 0.106 + z), 0.061, 0.005, gun)
                    cyl((0, 0, 0.137), 0.048, 0.006, gray)
                    cyl((0, 0, 0.064), 0.016, 0.137, chrome, X)
    if i == 3:
        disk(O, 0.137, 0.192, gun)
        disk((0, -0.137, 0), 0.053, 0.098, steel)
        if detail("Fan vents, copper windings, pulley flanges and mounts"):
            ring((0, -0.091, 0), 0.106, 0.014, copper, Y)
            for x, y in circle(12):
                beam(
                    (x * 0.068, -0.101, y * 0.068),
                    (x * 0.134, -0.099, y * 0.135),
                    0.021,
                    steel,
                )
            for s in sides:
                ring((s * 0.141, 0, -0.077), 0.033, 0.014, iron, Y)
                disk((0, -0.145 + s * 0.022, 0), 0.074, 0.009, iron)
    if i == 4:
        box(O, (0.751, 0.089, 0.544), iron)
        for s in sides:
            box((s * 0.372, 0, 0), (0.073, 0.114, 0.568), gun)
        if detail("Copper fins, angled upper hose, overflow neck and end fittings"):
            for x in row(29, 0.022):
                box((x, -0.047, 0), (0.012, 0.022, 0.494), copper)
            for z in row(6, 0.087):
                box((0, -0.058, z), (0.687, 0.018, 0.014), gun)
            tube(
                [(-0.349, 0, 0.204), (-0.498, 0, 0.23), (-0.528, -0.133, 0.252)],
                0.039,
                rubber,
            )
            cyl((0.377, 0, 0.302), 0.027, 0.083, gun)
            cyl((0.377, 0, 0.342), 0.051, 0.022, brass)
    if i == 5:
        cyl(O, 0.189, 0.044, steel)
        cyl((0, 0, 0.037), 0.091, 0.059, gun)
        if detail("Slotted rotors, lug studs and calliper shoe"):
            for a, b in circle(5):
                cyl((a * 0.058, b * 0.058, 0.074), 0.011, 0.026, chrome)
            for a, b in circle(18):
                cyl((a * 0.159, b * 0.159, 0.023), 0.006, 0.004, gray)
            box((0.139, 0, 0.042), (0.104, 0.182, 0.082), red, 0.032, k=2)
            ring((0, 0, 0.069), 0.03, 0.009, iron)
    if i == 6:
        box((0, 0, 0.109), (0.363, 0.21, 0.211), tire)
        box((0, 0, 0.206), (0.383, 0.225, 0.048), slate)
        if detail("Red and black terminals, vent caps, handle and lightning symbol"):
            for s in sides:
                cyl((s * 0.137, -0.068, 0.239), 0.024, 0.046, red if s > 0 else iron)
                cyl((s * 0.137, -0.067, 0.264), 0.016, 0.016, chrome)
            tube(
                [
                    (-0.137, 0, 0.231),
                    (-0.124, 0, 0.298),
                    (0.124, 0, 0.298),
                    (0.136, 0, 0.231),
                ],
                0.011,
                coal,
            )
            for j in row(6, 0.043):
                cyl((j, 0.061, 0.233), 0.013, 0.011, ivory)
            poly(
                [
                    (0.034, 0.178),
                    (-0.036, 0.1),
                    (-0.014, 0.099),
                    (-0.036, 0.039),
                    (0.028, 0.123),
                    (0.007, 0.122),
                ],
                0.108,
                0.009,
                gold,
                F,
            )
    if i == 7:
        disk(O, 0.078, 0.114, iron)
        propeller((0, -0.038, 0), 0.283, 7, cream)
        if detail("Blade tips, viscous clutch, bronze bush and bolts"):
            ring(O, 0.279, 0.011, gun, Y)
            disk((0, -0.074, 0), 0.042, 0.034, brass)
            for a, b in circle(6):
                bolt((a * 0.059, -0.071, b * 0.059), 0.009, Y)
    if i == 8:
        case((0, 0, 0.122), (0.713, 0.536, 0.246), honey, False, False)
        for j, x in enumerate(row(3, 0.217)):
            for y in row(2, 0.244):
                shock(
                    (x, y, 0.037),
                    (x, y, 0.361 + 0.086 * (j % 2) + y * 0.231),
                    0.083,
                    red if j == 0 else gold if y < 0 else blue,
                )
        if detail("Number plates, paper tag and oak partitions"):
            for x in row(2, 0.214):
                box((x, 0, 0.161), (0.022, 0.491, 0.299), wood)
            box((0, -0.269, 0.129), (0.228, 0.019, 0.141), ivory)
            ring((0, -0.286, 0.125), 0.046, 0.009, navy, Y)
    if i == 9:
        box((0, 0, 0.013), (0.413, 0.222, 0.022), teal)
        for x in row(5, 0.097):
            box((x, 0, 0.037), (0.013, 0.217, 0.074), aqua)
        for s in sides:
            box((0, s * 0.103, 0.043), (0.409, 0.013, 0.077), teal)
        if detail("Graded fasteners, dark recesses and end labels"):
            for j, x in enumerate(row(4, 0.098)):
                for y in row(3, 0.067):
                    if j % 2:
                        cyl((x, y, 0.034), 0.032, 0.021, steel, n=6)
                        cyl((x, y, 0.043), 0.016, 0.006, gun)
                    else:
                        with at((x, y, 0.041), (0, 0, rng().uniform(-0.2, 0.2))):
                            cyl((0, 0, 0), 0.013, 0.068, brass, X)
                            bolt((-0.023, 0, 0), 0.021, X)


@group(
    "finishing",
    "rope_coil shop_radio hanging_vine mountain_clock grease_rag safety_poster daisies_in_pot enamel_mug wall_calendar broom_and_pan",
)
def decor(i, name):
    if i == 0:
        with at(scale=(0.818, 1, 1.46)):
            for j in range(6):
                ring(
                    (0, 0.013 * j, 0),
                    0.123 + 0.007 * j,
                    0.023,
                    honey if j % 2 else oak,
                    Y,
                )
        if detail("Binding, hook, free length and bound end"):
            for z in row(3, 0.036):
                ring((-0.124, 0.022, z), 0.063, 0.016, wood)
            tube(
                [
                    (0.008, 0.064, 0.19),
                    (0.093, 0.051, 0.143),
                    (0.171, 0.028, -0.146),
                    (0.118, 0.04, -0.332),
                    (0.131, 0.018, -0.487),
                ],
                0.024,
                honey,
            )
            cyl((0.132, 0.017, -0.476), 0.027, 0.071, bark)
            tube(
                [(0, 0.177, 0.154), (0, -0.038, 0.154), (0, -0.061, 0.219)], 0.016, gun
            )
    if i == 1:
        box(O, (0.462, 0.166, 0.263), teal, 0.039, k=2)
        disk((-0.082, -0.083, 0), 0.109, 0.029, cream)
        box((0.118, -0.084, 0.047), (0.157, 0.031, 0.094), ivory)
        if detail("Speaker grille, tuning pointer, carry loop, knobs and aerial"):
            for z in row(7, 0.022):
                box((-0.082, -0.104, z), (0.173 - 9 * z * z, 0.017, 0.008), wood)
            for x in row(2, 0.081):
                disk((0.117 + x, -0.103, -0.052), 0.031, 0.044, gold)
            box((0.104, -0.103, 0.046), (0.007, 0.007, 0.071), red)
            tube(
                [
                    (-0.147, 0, 0.127),
                    (-0.136, 0, 0.21),
                    (0.116, 0, 0.21),
                    (0.124, 0, 0.127),
                ],
                0.012,
                bark,
            )
            stick((0.172, 0.026, 0.106), (0.327, 0.029, 0.528), 0.008, chrome, 0.004)
            ell((0.327, 0.029, 0.528), 0.013, red)
    if i == 2:
        pot(O, 0.151, 0.173, green)
        for j in range(6):
            a = T * j / 6
            u = cos(a)
            v = sin(a)
            h = 0.24 + 0.074 * (j % 3)
            path = [
                (0, 0, 0.163),
                (0.171 * u, 0.174 * v, 0.229),
                (0.229 * u, 0.239 * v, 0.131),
                (0.228 * u, 0.261 * v, -h),
            ]
            curl(path, 0.009, pine)
            if detail("Cascade of folded waxy leaves and pot rope"):
                for k, p in enumerate(bez(path, 9)[2:]):
                    leafbud(
                        p,
                        0.127 - 0.009 * k,
                        leaf if (j + k) % 3 else lime,
                        (
                            -0.753 + (k % 3) * 0.371,
                            0,
                            a - P / 2 + (k % 2 - 0.5) * 1.755,
                        ),
                    )
                if j % 2:
                    stick((0.124 * u, 0.124 * v, 0.096), (0, 0, 0.621), 0.006, honey)
    if i == 3:
        disk(O, 0.321, 0.098, wood)
        clockface((0, -0.059, 0), 0.28)
        if detail("Cuckoo eaves, brass pendulum, pinecone weights and stylized pine"):
            for s in sides:
                beam((s * 0.399, 0, 0.159), (0, 0, 0.462), (0.099, 0.061), bark)
                cyl((s * 0.129, 0, -0.428), 0.008, 0.359, brass)
                ell((s * 0.129, 0, -0.62), (0.041, 0.039, 0.106), wood)
            with part("Pendulum", (0, 0, 0)):
                cyl((0, 0, -0.318), 0.014, 0.624, gilt)
                disk((0, 0, -0.617), 0.081, 0.054, brass)
            star((0, -0.051, 0.345), 0.042, gold)
    if i == 4:
        box((0, 0, 0), (0.362, 0.273, 0.034), ivory, 0.016)
        box((0, -0.143, -0.153), (0.363, 0.049, 0.331), ivory, 0.018)
        if detail("Rolled hem, draped ridges, red border and oil stains"):
            for z in (-0.257, -0.289):
                box((0, -0.171, z), (0.356, 0.014, 0.014), red)
            for x in row(6, 0.056):
                ell(
                    (x, -0.161, -0.148),
                    (0.027, 0.016, 0.152),
                    cream if x > 0 else ivory,
                )
            ell((-0.073, -0.174, -0.117), (0.036, 0.008, 0.042), stone)
            ell((-0.043, -0.172, -0.151), (0.026, 0.009, 0.019), stone)
    if i == 5:
        box(O, (0.648, 0.038, 0.846), ivory)
        poly([(-0.246, -0.103), (0.246, -0.103), (0, 0.329)], 0.022, 0.021, gold, F)
        if detail("Pictographic warnings, header, pins and hazard bars"):
            box((0, -0.037, 0.099), (0.047, 0.021, 0.169), ink)
            disk((0, -0.039, -0.034), 0.024, 0.021, ink)
            for t in row(3, 0.05):
                box((0, -0.024, -0.263 + t), (0.392 + 0.911 * t, 0.019, 0.017), cherry)
            for s in sides:
                for t in sides:
                    disk((s * 0.273, -0.027, t * 0.355), 0.018, 0.02, gun)
    if i == 6:
        pot(O, 0.168, 0.241)
        for j in range(9):
            a = j * 2.399
            r = (j + 1) ** 0.5 * 0.082
            p = (r * cos(a), r * sin(a), 0.631 - r * 0.689 + 0.067 * sin(4 * j))
            stick((0, 0, 0.226), p, 0.007, green)
            flower(p, 0.078, white if j != 3 else gold, rot=(0.467, -0.444 * cos(a), a))
            if detail("Rim stripe, individual leaf pairs and clay feet"):
                leafbud((p[0] * 0.41, p[1] * 0.41, 0.347), 0.151, leaf, (0.342, 0, a))
                leafbud(
                    (p[0] * 0.6, p[1] * 0.6, 0.396), 0.094, lime, (0.359, 0, a + 2.154)
                )
        ring((0, 0, 0.192), 0.159, 0.009, cream)
    if i == 7:
        lathe(
            O,
            [
                (0.044, 0),
                (0.059, 0.011),
                (0.059, 0.109),
                (0.054, 0.113),
                (0.048, 0.022),
            ],
            cream,
        )
        arc((0.062, 0, 0.063), 0.034, 0.009, cream, -P * 0.51, P * 0.541)
        if detail("Blue lip, star transfer and coffee surface with foam"):
            ring((0, 0, 0.111), 0.056, 0.004, navy)
            star((0, -0.059, 0.059), 0.031, blue)
            cyl((0, 0, 0.091), 0.052, 0.005, umber)
            ring((0.003, 0, 0.095), 0.027, 0.002, honey)
    if i == 8:
        box(O, (0.613, 0.038, 0.767), wood)
        box((0, -0.029, -0.112), (0.588, 0.034, 0.489), ivory)
        box((0, -0.036, 0.233), (0.584, 0.036, 0.218), sky)
        if detail(
            "Wire binding, Alpine landscape, tear-off leaves and circled delivery date"
        ):
            for x in row(7, 0.076):
                ring((x, -0.026, 0.364), 0.049, 0.006, gun, X)
                for z in row(5, 0.083):
                    box(
                        (x, -0.046, z - 0.107),
                        (0.062, 0.016, 0.069),
                        cream if x < 0.201 else blush,
                    )
            for x in row(3, 0.179):
                poly(
                    [(x - 0.11, 0.132), (x, 0.31), (x + 0.114, 0.132)],
                    0.059,
                    0.012,
                    pine if x == 0 else navy,
                    F,
                )
            disk((0.141, -0.069, 0.284), 0.041, 0.01, gold)
            ring((0.076, -0.062, -0.106), 0.042, 0.008, red, Y)
    if i == 9:
        cyl((0, 0, 0.827), 0.022, 1.37, wood)
        box((0, 0, 0.133), (0.371, 0.094, 0.079), red)
        box((0.283, -0.113, 0.017), (0.276, 0.326, 0.025), teal)
        cyl((0.281, 0, 0.21), 0.021, 0.356, teal)
        if detail("Flared bristle tufts, ferrule, hanging loop and raised pan edges"):
            for x in row(17, 0.021):
                stick(
                    (x * 1.111, 0, 0.008),
                    (x, 0, 0.121),
                    0.022,
                    honey if x > 0 else sand,
                    0.018,
                    n=6,
                )
            for s in sides:
                box((0.283 + s * 0.129, -0.094, 0.053), (0.021, 0.278, 0.069), aqua)
            cyl((0, 0, 0.196), 0.031, 0.079, gun)
            ring((0, 0, 1.542), 0.042, 0.009, gun, Y)
