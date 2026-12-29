"""Delivery roads and crossings. Heights use the driving surface as datum."""

from roadway import *
from village import gable, hip, rail, light_window, door

GROUPS = []
group = group_into(GROUPS)


def earth(r, width=0.25, trail=0):
    r.base(
        dirt if trail != 1 else sand,
        soil if trail != 1 else honey,
        lip=0.493,
        mark=False,
    )
    if detail("Worn wheel ruts, exposed gravel clusters and small outside stones"):
        for s in sides:
            x = (r.width * 0.198) * s
            r.strip(
                x,
                0.477 if not trail else 0.369,
                0.008,
                0.019,
                "cf9159" if trail != 1 else "da965c",
            )
            r.strip(x + s * 0.152, 0.088, 0.013, 0.012, honey)
            for j in range(round(r.length * 0.727)):
                t = (j + 0.181 + rng().random() * 0.591) / round(r.length * 0.727)
                u = rng().uniform(-0.364, 0.401)
                rad = rng().uniform(0.046, 0.164)
                ell(
                    r.p(t, s * (r.width * 0.5 + 0.077 + u), -0.031),
                    (rad * 1.19, rad, 0.652 * rad),
                    rng().choice([sand, stone, honey, wood]),
                    (0, 0.049, t * 8),
                    n=7,
                    m=4,
                )


def chevron(p, s=1, h=0.994):
    with at(p, (0, 0, s * 0.251)):
        cyl((0, 0, h * 0.491), 0.053, h * 1.138, gun)
        box((0, 0, h), (0.641, 0.13, 0.603), gold)
        for j in sides:
            beam(
                (-0.207 * s, -0.081, h + j * 0.23), (0.183 * s, -0.081, h), 0.103, coal
            )


@group(
    "road",
    "asphalt_straight gravel_lane cobbled_lane muddy_track snow_lane sand_ruts timber_causeway rural_bend city_corner sweeping_turn hairpin gentle_chicane lane_change hill_climb summit_dip cambered_bend ridge_crest causeway_humps warning_strips cliff_shelf eroded_edge divided_highway expansion_plates storm_drain_lane hillside_switchback",
)
def roads(i, name):
    r = {
        7: Route(18, P / 4),
        8: Route(14.924, P / 2),
        9: Route(29.323, P / 6),
        10: Route(28.27433, P),
        11: Route(26, shift=7.5),
        12: Route(14, shift=-3.672),
        13: Route(18, height=4.2),
        14: Route(18, wave=-2.049),
        15: Route(24, -P / 2, bank=-0.18),
        16: Route(19, wave=2.941),
        17: Route(18, wave=0.5, sections=42, shape="ripples"),
        19: Route(17.814, -P / 4, height=3.275),
        20: Route(16, shift=3.123),
        21: Route(18, width=9.6),
        22: Route(11.34),
        23: Route(14.2),
        24: Route(36, angle=P, height=6.071),
    }.get(i, Route())
    r.mounts()
    if i in (1, 3, 5, 7, 10, 17, 19, 20, 24):
        earth(r, trail=1 if i == 5 else 0)
        if i == 3:
            for x, y, a, b in [
                (-1.25, 0.32, 0.927, 1.768),
                (0.985, 0.72, 1.27, 1.39),
                (-1.466, 0.832, 0.668, 0.543),
            ]:
                ell(r.p(y, x, -0.012), (a, b, 0.033), soil, n=14)
                ell(r.p(y, x, 0.001), (a * 0.814, b * 0.766, 0.034), "928172", n=12)
                for j in sides:
                    ell(
                        r.p(y + 0.016, x + 0.321 * a * j, 0.036),
                        (0.081, 0.197, 0.012),
                        sand,
                        n=7,
                    )
            for s in sides:
                for j in range(11):
                    box(
                        r.p((j + 0.546) / 11, s * 1.16, 0.021),
                        (0.454, 0.092, 0.029),
                        bark,
                        0.009,
                        (0, 0, s * 0.347),
                    )
        if i == 5:
            for s in sides:
                for k in range(4):
                    ell(
                        r.p(0.133 + 0.24 * k, 3.489 * s, -0.169),
                        (0.917, 1.141 + 0.306 * (k % 2), 0.432 + 0.144 * (k % 2)),
                        sand,
                        (0, 0, k * 0.281),
                        n=9,
                    )
            r.posts(2, orange)
        if i == 7:
            fence(r, -1, 7, 0.886, wood)
        if i in (10, 24):
            fence(r, -1, 12, 1.049, oak if i == 10 else bark, rope=i == 24)
            for j in range(3):
                with at(r.p(0.174 + j * 0.117, -3.692), (0, 0, -0.317 - j * 0.306)):
                    chevron(O)
            if i == 24:
                for j in range(13):
                    ell(
                        r.p((j + 0.5) / 13, 3.711, -0.017),
                        (0.716, 0.734, 0.592 + j % 3 * 0.326),
                        stone,
                        (0, 0, j * 0.134),
                        n=7,
                        m=5,
                        q=0.636,
                    )
        if i == 17:
            r.posts(6, red)
        if i == 19:
            for j in range(10):
                with at(r.p((j + 0.5) / 10, -4.871)):
                    ell(
                        (0, 0, 1.138),
                        (1.967, 1.874, 3.493 + j % 3 * 0.44),
                        [stone, gravel, "91766a"][j % 3],
                        (0.079, 0.191, j * 0.1),
                        n=8,
                        m=5,
                        q=0.611,
                    )
            fence(r, 1, 6, 0.774, bark)
        if i == 20:
            for j in range(8):
                t = (j + 0.536) / 8
                box(
                    r.p(t, 2.867, 0.068),
                    (0.414 + 0.197 * (j % 3), 1.163, 0.163),
                    soil,
                    0.055,
                    (0, 0.136, -0.237),
                )
                ell(r.p(t, 3.327, -0.157), (0.681, 0.746, 0.223), stone, n=8)
            fence(r, -1, 6, 0.706, wood, rope=True)
        return
    if i == 2:
        r.base("716965", stone, mark=False)
        for j in range(21):
            y = (j - 10) * 0.57
            n = 8 + j % 2
            for x in row(n, 6 / n):
                box(
                    (x, y, 0.019),
                    (6 / n - 0.014, 0.548, 0.067),
                    rng().choice([stone, gravel, "9e9187", "c1aca0"]),
                    0.032,
                )
        if detail("Cut-stone curb, drainage slots and alternating edge keys"):
            for s in sides:
                for y in row(8, 1.496):
                    box((s * 3.102, y, 0.064), (0.311, 1.477, 0.173), cream, 0.038)
                for j in row(5, 0.201):
                    box((s * 2.737, j + 2, 0.061), (0.286, 0.089, 0.022), iron)
        return
    if i == 4:
        r.base(snow, ice, mark=False)
        if detail("Snow poles, tire grooves, drift banks and frozen patches"):
            r.posts(3, red)
            for s in sides:
                r.strip(s * 1.126, 0.451, 0.009, 0.019, "bfdaeb")
                for j, y in enumerate(row(5, 2.39)):
                    ell(
                        (s * 3.33, y, -0.104),
                        (0.499, 1.241, 0.383 + 0.214 * (j % 3)),
                        white,
                        n=10,
                    )
            for x, y in [(1.424, 0.73), (-0.59, 0.091)]:
                ell(r.p(y, x, 0.001), (0.913, 0.992, 0.018), ice, n=9)
        return
    if i == 6:
        r.strip(0, r.width + 0.244, -0.149, 0.223, bark)
        planked(r, 27, honey)
        for s in sides:
            box((2.88 * s, 0, 0.024), (0.17, 12, 0.23), bark, 0.039)
        return
    if i == 21:
        r.base(tar, stone, mark=False)
        r.strip(0, 0.726, 0.222, 0.416, cream)
        if detail(
            "Raised center reservation, reflectors, two dashed dividers and side lines"
        ):
            for s in sides:
                r.line(s * 2.631, 0.106, white, 6)
                r.line(s * 4.626, 0.122, white)
                r.line(s * 0.636, 0.129, gold)
            for v in row(6, 2.951):
                box((0, v, 0.248), (0.413, 0.373, 0.094), gold)
        return
    r.base(
        tar if i not in (8, 13, 23) else paver,
        stone,
        mark="double" if i in (9, 13, 15) else "solid" if i in (11, 16) else True,
    )
    if i == 8:
        for s in sides:
            r.strip(s * 3.013, 0.337, 0.109, 0.261, ivory)
            r.strip(s * 3.681, 0.998, 0.091, 0.213, gray)
            for j in range(10):
                r.strip(
                    s * 3.663,
                    0.971,
                    0.096,
                    0.019,
                    gravel,
                    (j + 0.019) / 10,
                    (j + 0.987) / 10,
                )
    if i in (9, 11, 13, 14, 15, 16):
        r.posts(5, ivory, 1 if i in (11, 15) else 0)
    if i == 11:
        fence(r, -1, 8, 0.671, steel)
    if i == 12:
        for s in sides:
            r.strip(s * 3.119, 0.196, 0.374, 0.691, gray)
        for t in (0.11, 0.836):
            chevron(r.p(t, -3.126), -1)
    if i == 13:
        for s in sides:
            for j in range(3):
                r.strip(
                    s * 1.671,
                    1.428,
                    0.023,
                    0.036,
                    ivory,
                    0.726 + j * 0.037,
                    0.741 + j * 0.037,
                )
    if i == 14:
        for s in sides:
            fence(r, s, 7, 1.047, gun, True)
    if i == 15:
        for j in range(4):
            t = 0.082 + j * 0.177
            with at(r.p(t, 3.271), (0, 0, 1.023 * t)):
                chevron(O, -1, 1.442)
    if i == 16:
        for j in range(3):
            r.strip(0, 5.061, 0.017, 0.031, gold, 0.121 + j * 0.038, 0.134 + j * 0.038)
    if i == 18:
        for j in range(9):
            for s in sides:
                box(
                    (s * 1.514, (j - 4) * 0.494, 0.032),
                    (2.754, 0.123, 0.063),
                    gold if j % 3 == 0 else ivory,
                    0.028,
                )
    if i == 22:
        for j in row(4, 2.674):
            box((0, j, 0.021), (5.833, 0.591, 0.081), gun)
            for x in row(17, 0.332):
                box((x, j, 0.066), (0.181, 0.319, 0.051), steel, 0.016, (0, 0, 0.318))
            for s in sides:
                studs(
                    (-2.732, j + 0.236 * s, 0.067),
                    (2.732, j + 0.236 * s, 0.067),
                    7,
                    0.046,
                    Z,
                )
    if i == 23:
        for s in sides:
            r.strip(s * 2.871, 0.326, 0.036, 0.17, gun)
            for y in row(42, 0.331):
                box((s * 2.876, y, 0.04), (0.363, 0.103, 0.044), gray)
            r.strip(s * 3.239, 0.336, 0.177, 0.47, stone)
        for y in row(2, 8.221):
            cyl((1.582, y, 0.038), 0.531, 0.088, iron)
            for j in range(7):
                cyl(
                    (1.599, y, 0.092 - 0.003 * j),
                    0.047 + 0.067 * j,
                    0.044,
                    steel if j % 2 else gun,
                    n=12,
                )


def arch_ring(p, r, w, c, depth, n=13, axis=0):
    with at(p, (0, 0, axis)):
        for j in range(n):
            a = (j + 0.5) * P / n
            z = r + w * 0.503
            box(
                (z * cos(a), 0, z * sin(a)),
                (2 * z * tan(P / (2 * n)) * 0.967, depth, w),
                tone(c, [0.982, 1.078, 0.94, 1.019][j % 4]),
                0.023,
                (0, P / 2 - a, 0),
            )


def viaduct(length, width, bays, drop):
    span = length / bays
    r = span * 0.423
    z = -r - 0.816
    with at(rot=(0, 0, P / 2)):
        for x in row(bays, span):
            with at((x, 0, 0)):
                pts = [(-span * 0.5, -0.286), (span * 0.5, -0.286), (span * 0.5, z)]
                n = 14 if refined() else 5
                pts.extend(
                    [(r * cos(P * j / n), z + r * sin(P * j / n)) for j in range(n + 1)]
                )
                pts.append((-span * 0.5, z))
                poly(pts, 0, width, stone, F)
                if detail(
                    "Masonry voussoirs, flared pier bases and recessed stone spandrels"
                ):
                    for s in sides:
                        arch_ring(
                            (0, s * width * 0.5, z), r - 0.014, 0.417, cream, 0.227
                        )
                        box(
                            (0, s * (width * 0.5 + 0.026), -0.492),
                            (0.563, 0.247, 0.452),
                            ivory,
                        )
        for x in row(bays + 1, span):
            h = drop + z
            box((x, 0, z - h / 2), (0.159 * span, width + 0.078, h), stone, 0.069)
            box((x, 0, z - 0.136), (0.19 * span, width + 0.431, 0.301), cream)
            if detail("Flared bridge footings with side buttresses"):
                box((x, 0, -drop + 0.412), (0.236 * span, width + 0.747, 0.824), gray)
                for s in sides:
                    box(
                        (x, s * width * 0.5, z - h / 2), (0.116 * span, 0.65, h), gravel
                    )


def bridge_wall(r, h, c):
    for s in sides:
        x = s * (r.width * 0.5 + 0.107)
        r.strip(x, 0.447, h, 0.46 + h, c)
        n = ceil(r.length / 1.7)
        if detail("Coping blocks with end posts and stone expansion joints"):
            for j in range(n):
                r.strip(
                    x,
                    0.511,
                    h + 0.142,
                    0.156,
                    tone(c, 1.112),
                    (j + 0.014) / n,
                    (j + 0.986) / n,
                    1,
                )
            for t in (0.026, 0.974):
                box(r.p(t, x, h * 0.498), (0.671, 0.677, h + 0.722), tone(c, 0.891))
                box(r.p(t, x, h + 0.382), (0.824, 0.812, 0.199), cream)


def tower(p, w, h, c):
    with at(p):
        for s in sides:
            box((s * w * 0.5, 0, h * 0.363), (0.577, 0.659, 1.33 * h), c)
            box((s * w * 0.5, 0, -h * 0.271), (1.333, 1.431, h * 0.473), stone)
            if detail("Tower beacons, contrasting lower bands and cable saddles"):
                for z in row(3, 0.391):
                    box((s * w * 0.5, 0, h * 0.743 + z), (0.601, 0.688, 0.191), cream)
                cyl((s * w * 0.5, 0, h * 1.056), 0.189, 0.351, lamp)
        box((0, 0, h * 0.887), (w + 0.417, 0.637, 0.841), c)
        box((0, 0, -0.471), (w + 0.683, 1.122, 0.843), tone(c, 0.866))


@group(
    "bridges",
    "valley_arch pine_plank iron_truss rope_suspension covered_bridge icing_bridge concrete_span timber_slab canyon_viaduct cable_fan timber_trestle red_suspension",
)
def bridges(i, name):
    length = [25.2, 14, 24, 18, 15, 12, 30, 10, 35, 38, 24, 48][i]
    width = [6, 6, 6, 3.864, 5.336, 4.541, 6, 3.983, 6, 6, 6, 6][i]
    r = Route(length, width=width, wave=-0.714 if i == 3 else 0.779 if i == 5 else 0)
    r.mounts()
    if i in (1, 3, 4, 7, 10):
        planked(r, ceil(length / 0.486), oak if i != 3 else honey)
        bridge_beams(r, 0.482, bark)
    else:
        r.base(
            snow if i == 5 else dirt if i == 0 else tar,
            stone,
            0.381,
            mark=i not in (0, 5),
        )
    if i in (0, 8):
        viaduct(length, 6.231, 3 if i == 0 else 5, 6.931 if i == 0 else 12.463)
        bridge_wall(r, 0.659 if i == 0 else 0.987, stone if i == 0 else gravel)
        if i == 0:
            for s in sides:
                r.strip(s * 1.064, 0.537, 0.011, 0.024, "ce8b56")
                for y in row(3, 8.4):
                    box((s * 3.191, y, 0.706), (0.666, 0.643, 0.388), ivory)
    elif i == 1:
        fence(r, n=7, h=0.98, c=wood)
        for y in row(3, 5.64):
            box((0, y, -0.721), (6.814, 0.45, 0.378), wood)
            for s in sides:
                cyl((s * 2.563, y, -2.118), 0.263, 3.827, bark, n=10)
                beam((s * 2.598, y, -3.281), (-s * 2.586, y, -0.763), 0.239, wood)
                for k in range(3):
                    ring((s * 3.074, y, 0.419 + 0.063 * k), 0.148, 0.041, honey)
    elif i == 2:
        bridge_beams(r, 0.422, iron)
        for s in sides:
            x = 3.087 * s
            for z in (1.116, 5.637):
                box((x, 0, z), (0.291, 23.91, 0.306), navy)
            for j, y in enumerate(row(7, 3.864)):
                box((x, y, 2.871), (0.333, 0.361, 5.718), blue)
                if j < 6:
                    beam(
                        (x, y, 0 if j % 2 else 5.562),
                        (x, y + 3.864, 5.562 if j % 2 else 0),
                        0.257,
                        teal,
                    )
                if detail(
                    "Triangle gussets, rivets, top sway bars and capped end posts"
                ):
                    for z in (0.366, 5.477):
                        box((x, y, z), (0.43, 0.718, 0.687), navy)
                        for t in sides:
                            bolt((x + s * 0.213, y + 0.181 * t, z), 0.091, X)
                    if s == 1:
                        box((0, y, 5.626), (6.419, 0.292, 0.327), blue)
        for j in range(6):
            beam(
                (3.051, -11.592 + 3.864 * j, 5.744),
                (-3.051, -11.592 + 3.864 * (j + 1), 5.742),
                0.129,
                teal,
            )
    elif i == 3:
        fence(r, n=8, h=1.176, c=bark, rope=True)
        for s in sides:
            for t in sides:
                cyl((s * 2.078, t * 8.724, 0.768), 0.186, 3.738, bark)
                for z in row(4, 0.089):
                    ring((s * 2.079, t * 8.723, z + 2.219), 0.192, 0.051, honey)
            path = []
            for j in range(17):
                q = j / 16
                p = r.p(0.014 + q * 0.972, s * 2.036, 1.832 + 0.561 * (2 * q - 1) ** 2)
                path.append(p)
                if j % 2 == 1:
                    stick(p, r.p(0.014 + q * 0.972, s * 2.036, -0.146), 0.039, cream)
            tube(path, 0.077, honey)
    elif i == 4:
        gable((0, 0, 4.285), 5.877, 14.589, 1.874, red, wood, e=0.334)
        for s in sides:
            x = 2.844 * s
            for y in row(6, 2.883):
                box((x, y, 2.131), (0.242, 0.261, 4.447), bark)
                box((0, y, 4.244), (5.838, 0.182, 0.218), wood)
                beam((x, y, 3.124), (x * 0.571, y, 4.197), 0.176, honey)
            box((x, 0, 0.617), (0.17, 14.511, 1.281), red)
            for y in row(5, 2.883):
                for t in sides:
                    beam((x, y - 1.35 * t, 1.133), (x, y + 1.35 * t, 3.79), 0.163, wood)
            box((x, 0, 1.226), (0.336, 14.581, 0.171), cream)
            for t in sides:
                box((x, t * 7.213, 0.072), (0.632, 0.627, 0.696), stone)
    elif i == 5:
        for s in sides:
            x = s * 2.226
            for j in range(11):
                y = (j - 5) * 1.037
                beam((x, y, -0.651), (x, y, 0.178 + 0.24 * sin(0.21 * j)), 0.222, ice)
                ell(
                    r.p((j + 0.502) / 11, s * 2.341, 0.083),
                    (0.392, 0.736, 0.214),
                    white,
                )
            tube([r.p(j / 20, x, -0.591) for j in range(21)], 0.308, pane)
        fence(r, n=5, h=0.712, c=blue, plank=False)
    elif i == 6:
        bridge_beams(r, 0.682, gray)
        bridge_wall(r, 0.814, gray)
        for y in row(3, 10.014):
            support((0, y, 0), 6.172, -0.588, 6.089)
        for y in row(4, 9.934):
            box((0, y, 0.018), (5.946, 0.197, 0.072), gun)
    elif i == 7:
        for s in sides:
            box((s * 1.829, 0, 0.105), (0.264, length, 0.279), wood)
            for y in (-4.648, 4.648):
                cyl((s * 1.847, y, -0.213), 0.201, 2.166, bark)
                cyl((s * 1.847, y, 0.774), 0.221, 0.216, gold)
        for y in row(4, 3.129):
            box((0, y, -0.359), (4.33, 0.291, 0.334), bark)
    elif i in (9, 11):
        bridge_beams(r, 0.808, iron)
        fence(r, n=13, h=0.876, c=steel)
        if i == 9:
            tower((0, -3, 0), 6.73, 12.421, white)
            for s in sides:
                x = s * 3.341
                for t in sides:
                    for j in range(6):
                        y = -3 + t * (4.603 + j * (3.442 if t > 0 else 2.198))
                        stick((x, -3, 8.221 + j * 0.711), (x, y, 0.063), 0.053, teal)
        else:
            for t in sides:
                tower((0, 11.655 * t, 0), 6.826, 10.58, red)
            for s in sides:
                x = s * 3.34
                path = []
                for j in range(33):
                    y = 23.31 * (j / 16 - 1)
                    z = (
                        0.098 + 10.524 * ((23.31 - abs(y)) / 11.655) ** 2
                        if abs(y) > 11.655
                        else 2.641 + 7.981 * (y / 11.655) ** 2
                    )
                    path.append((x, y, z))
                    stick((x, y, -0.199), (x, y, z), 0.062, red, n=7)
                tube(path, 0.139, cherry)
    else:
        fence(r, n=12, h=0.911, c=oak, plank=False)
        for y in row(5, 5.579):
            for s in sides:
                beam((s * 3.061, y, -0.231), (s * 4.244, y, -8.419), 0.437, bark)
                beam((s * 2.857, y, -0.731), (-s * 3.841, y, -7.826), 0.261, wood)
            for z in (-0.635, -4.116, -7.921):
                box((0, y, z), (6.531 - z * 0.286, 0.329, 0.361), wood)
        for s in sides:
            box((s * 3.551, 0, -4.021), (0.289, 22.522, 0.371), bark)


def approach(angle, a, b, label, c=tar, paint=True, cross=False, width=6, offset=0):
    """An approach beginning a metres from the origin, going out to radius b."""
    with at(rot=(0, 0, angle)):
        with at((0, (a + b) / 2, offset)):
            r = Route(b - a, width=width)
            r.strip(0, width, 0, 0.334, c)
            for s in sides:
                r.strip(s * (width * 0.5 + 0.188), 0.377, -0.029, 0.331, gravel)
                if paint and detail("Lane approach lines, stop bar and crosswalk"):
                    r.line(s * (width / 2 - 0.213), 0.093, white)
            if paint:
                r.line(0, 0.133, gold, 0, 0.018, 0.394 if cross else 0.21, 1)
            if cross:
                for x in row(10, 0.534):
                    box(
                        (x, (a - b) * 0.5 + 0.918, 0.023),
                        (0.298, 1.367, 0.029),
                        ivory,
                        0.006,
                    )
                box((1.51, (a - b) * 0.5 + 1.944, 0.026), (2.331, 0.161, 0.042), white)
            socket(label, (0, (b - a) / 2, -offset))
            socket(label + "Axis", (0, (b - a) / 2 - 0.52, -offset))


def turn_hub(r, c, flowerbed=False):
    cyl((0, 0, -0.201), r, 0.394, c, n=40, b=0.039)
    if flowerbed:
        cyl((0, 0, 0.094), r * 0.425, 0.236, ivory, n=36)
        cyl((0, 0, 0.217), r * 0.392, 0.141, leaf, n=32)
        if detail("Curbed traffic island, low flowering border and ring markings"):
            for x, y in circle(21):
                ell(
                    (x * r * 0.329, y * r * 0.329, 0.391),
                    (0.396, 0.393, 0.269),
                    green,
                    n=8,
                )
                ell(
                    (x * r * 0.33, y * r * 0.331, 0.566),
                    0.134,
                    white if x > 0 else gold,
                    n=7,
                )
            for j in range(17):
                arc(
                    (0, 0, 0.01),
                    r * 0.671,
                    0.055,
                    white,
                    j * T / 17,
                    (j + 0.592) * T / 17,
                    Z,
                    n=5,
                    k=5,
                )


def crossing(cols=2):
    for s in sides:
        for j in row(12, 0.483):
            box((s * 4.059, j, 0.021), (1.391, 0.261, 0.036), white)


@group(
    "junctions",
    "village_crossing t_intersection roundabout country_fork diagonal_crossing loading_pullout bus_bay farm_turnoff passing_bay highway_exit",
)
def junction(i, name):
    note(ground=0)
    if i in (0, 1):
        box((0, 0, -0.169), (6.003, 6.003, 0.338), tar, 0.012)
        for j, a in enumerate((0, P / 2, P, 3 * P / 2)):
            if i == 1 and j == 1:
                continue
            approach(a, 3, 10, ["Out", "Left", "In", "Right"][j], cross=(i == 0))
        if i == 1:
            box((-3.16, 0, -0.117), (0.381, 6, 0.447), stone)
            box((-2.787, 0, 0.019), (0.111, 6, 0.036), ivory)
            box((0, 0, 0.021), (0.131, 6, 0.033), gold)
            box((1.591, 0, 0.032), (2.673, 0.163, 0.049), white)
        if detail("Radius curbs and corner studs"):
            for x in sides:
                for y in sides:
                    with at((x * 3.634, y * 3.634, 0)):
                        box(O, (1.286, 1.286, 0.264), stone, 0.112)
                        cyl((-0.358 * x, -0.358 * y, 0.466), 0.091, 0.694, gun)
                        cyl((-0.358 * x, -0.358 * y, 0.692), 0.112, 0.139, gold)
        return
    if i in (2, 3, 4):
        radius = 8.4 if i == 2 else 5.771
        turn_hub(radius, dirt if i == 3 else tar, flowerbed=i == 2)
        angles = {
            2: [0, P / 2, P, -P / 2],
            3: [P / 4, P, -P / 4],
            4: [0, P * 0.333, P, P * 1.333],
        }[i]
        for j, a in enumerate(angles):
            approach(
                a,
                radius - 1.12,
                radius + 5.98,
                "Arm_" + str(j),
                dirt if i == 3 else tar,
                i != 3,
                False,
                offset=0.012 + j * 0.003,
            )
        if i == 3 and detail(
            "Y-fork gravel fan, triangular island and split direction stakes"
        ):
            poly([(-0.935, 2.78), (0.935, 2.78), (0, 0.784)], 0.062, 0.121, gravel)
            for s in sides:
                with at((s * 1.324, 3.94, 0), (0, 0, s * 0.514)):
                    chevron(O, s)
                for j in range(8):
                    ell(
                        (s * (3.16 + 0.211 * j), -4.162 + j * 0.486, 0.021),
                        (0.188, 0.191, 0.128),
                        stone,
                        n=7,
                    )
        if i == 4 and detail(
            "Diagonal junction box, corner bollards and reflective signs"
        ):
            for s in sides:
                for t in sides:
                    beam(
                        (s * 2.748, 0, 0.032),
                        (0, t * 4.931, 0.032),
                        (0.103, 0.034),
                        lemon,
                    )
            for t in sides:
                box((t * 4.119, t * 2.164, 0.384), (0.269, 0.237, 0.777), red)
        return
    r = Route(22 if i in (5, 6, 9) else 18)
    r.mounts()
    r.base(dirt if i in (7, 8) else tar, gravel, mark=i not in (7, 8))
    if i in (5, 6, 8):
        a = 5.37 if i != 8 else 2.837
        b = 8.346 if i != 8 else 7.131
        d = 4.248 if i == 5 else 3.317
        poly(
            [(2.954, -b), (3 + d, -a), (3 + d, a), (2.954, b)],
            -0.157,
            0.331,
            gravel if i == 8 else paver,
        )
        box((3 + d, 0, -0.055), (0.374, a * 2, 0.464), gravel)
        if detail("Flared turnout, curb returns and markings for the bay"):
            for s in sides:
                beam((3.139, s * b, 0), (3 + d, a * s, 0), (0.381, 0.181), cream)
            if i == 5:
                for y in row(5, 2.637):
                    box((5.19, y, 0.029), (3.708, 0.129, 0.031), gold)
                for j in range(4):
                    socket("Slot_" + str(j), (5.821, (j - 1.5) * 2.617, 0.032))
            if i == 6:
                for y in row(11, 0.921):
                    box((5.216, y, 0.026), (0.281, 0.537, 0.036), gold)
                for y in row(2, 9.624):
                    box((4.669, y, 0.026), (2.963, 0.183, 0.037), white)
                for y in row(8, 1.29):
                    box((7.391, y, -0.036), (1.986, 1.271, 0.337), stone)
                socket("Stop", (5.114, 0, 0.022))
            if i == 8:
                for s in sides:
                    chevron((6.015, s * a, 0), -1)
                for y in row(7, 0.792):
                    ell((5.961, y, 0.047), (0.31, 0.247, 0.241), stone, n=7)
        return
    if i == 7:
        approach(-P / 2, 2.873, 10.261, "Turn", soil, False, False, 4.226, 0.009)
        if detail("Broken-up farm entrance ruts, split rails and cobbles"):
            for s in sides:
                r.strip(1.134 * s, 0.411, 0.009, 0.027, honey)
                for y in row(3, 2.334):
                    box((3.022, s * 5.819 + y, 0.626), (0.231, 0.251, 1.252), wood)
                for z in (0.447, 0.931):
                    box((3.114, 5.819 * s, z), (0.117, 5.103, 0.116), oak)
                for j in range(7):
                    ell(
                        (3.91 + j * 0.892, 2.161 * s, -0.048),
                        (0.148, 0.177, 0.143),
                        stone,
                        n=8,
                    )
    if i == 9:
        fork = Route(17, P * 0.343, width=3.674)
        with at((1.637, -5.182, 0.012)):
            fork.base(tar, gray, mark=False)
            fork.line(1.626, 0.101, white)
            fork.line(-1.626, 0.101, ivory, 5)
            socket("Exit", fork.p(1))
            socket("ExitAxis", fork.p(0.95))
            fork.posts(5, side=1)
        for j in range(5):
            box(
                (3.547 + 0.24 * j, 4.761 + j * 1.114, 0.034),
                (0.444 + 0.47 * j, 0.146, 0.034),
                white,
                0.009,
                (0, 0, 0.311),
            )


@group(
    "tunnels",
    "masonry_portal granite_tunnel concrete_portal mine_gallery alpine_shed service_underpass glass_tube vented_tunnel",
)
def tunnels(i, name):
    l = [2.368, 16.31, 4.632, 12.841, 15.621, 14.311, 12.71, 19][i]
    r = Route(l)
    r.base(tar if i != 3 else dirt, stone, mark=i not in (0, 3))
    r.mounts()
    if i in (0, 1, 2, 7):
        a = 3.864
        h = 2.676
        shell = stone if i in (0, 1) else gray
        n = 16 if refined() else 8
        outline = [(a * cos(P * j / n), h + a * sin(P * j / n)) for j in range(n + 1)]
        # The lower boundary of the rock mass traces the opening.
        poly(
            [(-5.699, h), (-5.699, 8.131), (5.699, 8.131), (5.699, h)] + outline,
            0,
            l,
            shell,
            F,
        )
        for s in sides:
            box((s * 4.779, 0, h * 0.488), (1.838, l, h * 1.024), shell)
            r.strip(s * 3.512, 0.593, 0.188, 0.428, stone)
            if i == 1:
                for j, y in enumerate(row(6, l / 6)):
                    ell(
                        (5.461 * s, y, 4.189),
                        (1.776, 1.938, 4.756 + j % 3 * 0.431),
                        gravel if j % 2 else "938583",
                        (0.034, s * 0.179, 0.219 * j),
                        n=8,
                        m=6,
                        q=0.562,
                    )
            if i == 7:
                for y in row(5, l / 5):
                    cyl((s * 1.066, y, 7.819), 1.286, 2.177, gun)
                    cyl((s * 1.066, y, 8.943), 1.412, 0.286, steel)
                    cyl((s * 1.066, y, 9.09), 1.166, 0.061, coal)
        if detail(
            "Stone archivolt, alternating corner quoins, lane reflectors and lamps"
        ):
            for t in sides:
                y = t * l * 0.5
                if i in (0, 1):
                    arch_ring(
                        (0, y, h),
                        a - 0.028,
                        0.934,
                        sand if i == 0 else cream,
                        0.424,
                        15,
                    )
                else:
                    arc((0, y, h), a + 0.209, 0.23, cream, n=19)
                for s in sides:
                    if i in (0, 1):
                        for j in range(4):
                            box(
                                (s * 4.321, y, h * (j + 0.5) / 4),
                                (0.941, 0.391, h * 0.247),
                                cream if j % 2 else stone,
                            )
                    else:
                        for j in range(7):
                            box(
                                (s * 4.124, y, 0.211 + j * 0.384),
                                (0.382, 0.349, 0.381),
                                coal if j % 2 else gold,
                            )
                    disk((s * 1.664, y * 1.005, 7.339), 0.288, 0.312, mint)
            for y in row(ceil(l / 3.71), 3.617):
                box((0, y, 6.489), (0.921, 0.573, 0.184), lamp)
    if i == 3:
        for y in row(6, l / 5 - 0.132):
            for s in sides:
                box((s * 3.698, y, 2.546), (0.414, 0.397, 5.171), wood)
                beam((s * 3.687, y, 3.744), (s * 2.351, y, 5.136), 0.304, oak)
            box((0, y, 5.167), (8.036, 0.487, 0.496), wood)
            if detail("Pit props, angle braces, iron bands and hanging work lights"):
                for s in sides:
                    for z in (0.591, 4.491):
                        box((s * 3.696, y, z), (0.459, 0.466, 0.198), iron)
                    ell((s * 3.65, y - 0.255, 2.963), (0.134, 0.142, 0.222), lamp)
        for x in row(15, 0.529):
            box((x, 0, 5.448), (0.491, l, 0.227), bark)
    if i in (4, 5):
        box((0, 0, 5.786), (9.488, l, 0.632), stone)
        for s in sides:
            if s < 0 or i == 5:
                box((s * 4.069, 0, 2.78), (0.679, l, 5.517), gray)
            else:
                for y in row(6, (l - 0.617) / 5):
                    box((s * 4.011, y, 2.763), (0.831, 0.677, 5.521), stone)
            if detail("Snow shelves, beam ends and wall lights"):
                for y in row(6, l / 6):
                    beam((s * 3.914, y, 4.484), (s * 2.776, y, 5.559), 0.301, cream)
                r.strip(s * 3.48, 0.442, 0.291, 0.494, stone)
        if i == 4:
            for x in row(4, 2.361):
                ell((x, 0, 6.286), (1.612, l * 0.518, 0.701), white, n=10, q=0.581)
        if i == 5:
            with at((0, 0, 6.163), (0, 0, P / 2)):
                upper = Route(9.381, width=6)
                upper.base(tar, gravel)
                upper.mounts("Upper")
                fence(upper, n=5, h=0.733, c=gun)
    if i == 6:
        for s in sides:
            box((s * 3.718, 0, 1.311), (0.296, l, 2.691), teal)
            for j in range(4):
                box((s * 3.531, (j - 1.5) * 3.156, 1.433), (0.219, 2.521, 0.193), lamp)
        for y in row(6, (l - 0.143) / 5):
            arc((0, y, 2.519), 3.722, 0.124, steel, n=16)
        for j in range(16):
            a = P * (j + 0.5) / 16
            box(
                (3.712 * cos(a), 0, 2.51 + 3.712 * sin(a)),
                (0.737, l, 0.034),
                glass,
                0.009,
                (0, P / 2 - a, 0),
            )
        if detail("Curved tube spines and blue glazed caulking"):
            for j in range(1, 8):
                a = P * j / 8
                cyl((3.715 * cos(a), 0, 2.51 + 3.715 * sin(a)), 0.061, l, aqua, Y, n=8)


@group(
    "guardrails",
    "timber_fence steel_barrier jersey_barrier cable_barrier drystone_parapet farm_gate snow_screen bridge_balustrade curve_guard crash_cushion",
)
def guardrails(i, name):
    r = Route(6, width=0)
    if i == 0:
        fence(r, side=1, n=4, h=1.026, c=wood)
        for j in range(3):
            beam(
                (0.101, -2.76 + 1.88 * j, 0.312),
                (0.101, -0.878 + 1.88 * j, 0.869),
                0.114,
                honey,
            )
    if i == 1:
        r.sweep(
            [
                (-0.138, 0.517),
                (-0.058, 0.491),
                (0.024, 0.648),
                (-0.039, 0.804),
                (0.047, 0.966),
                (-0.048, 1.026),
                (-0.163, 0.82),
                (-0.096, 0.658),
            ],
            steel,
        )
        for y in row(4, 1.881):
            box((0.084, y, 0.494), (0.149, 0.178, 0.973), gun)
            if detail("Corrugated guard plate, reflector buttons and mounting studs"):
                bolt((-0.131, y, 0.675), 0.044, X)
                box((-0.058, y, 1.063), (0.118, 0.293, 0.164), orange)
    if i == 2:
        r.sweep(
            [
                (-0.41, 0),
                (0.41, 0),
                (0.41, 0.184),
                (0.181, 0.527),
                (0.141, 1.231),
                (-0.141, 1.231),
                (-0.181, 0.527),
                (-0.41, 0.184),
            ],
            stone,
        )
        for y in row(2, 3.426):
            ring((0, y, 1.261), 0.116, 0.027, iron, Y)
            if detail("Fork pockets, cast-in eyelets and road markings"):
                for s in sides:
                    box((s * 0.411, y, 0.091), (0.044, 0.489, 0.164), gray)
        for s in sides:
            for j, y in enumerate(row(8, 0.747)):
                box(
                    (s * 0.164, y, 0.891), (0.04, 0.741, 0.298), white if j % 2 else red
                )
    if i == 3:
        for y in row(4, 1.917):
            cyl((0, y, 0.552), 0.092, 1.101, gun)
            if detail("Reflective caps, swaged cable ends and turnbuckles"):
                cyl((0, y, 1.119), 0.104, 0.144, gold)
                for z in row(3, 0.279):
                    cyl((0.081, y, 0.661 + z), 0.067, 0.316, iron, Y)
        for z in row(3, 0.279):
            cyl((0.083, 0, 0.662 + z), 0.032, 6, steel, Y)
    if i == 4:
        for j in range(3):
            for k, y in enumerate(row(j + 4, 6 / (j + 4))):
                box(
                    (0.029 * sin(k), y, 0.182 + j * 0.363),
                    (0.537, 6 / (j + 4) - 0.019, 0.361),
                    [stone, "968274", "b49780"][k % 3],
                    0.061,
                )
        if detail("Segmented saddle caps, lichen and toe stones"):
            for y in row(7, 6 / 7):
                box((0, y, 1.135), (0.643, 0.836, 0.17), gravel, 0.054)
            for j in range(7):
                ell(
                    (0.247, -2.534 + 0.774 * j, 0.198 + j % 3 * 0.359),
                    (0.061, 0.203, 0.121),
                    leaf,
                    n=7,
                )
    if i == 5:
        for s in sides:
            box((0, s * 2.935, 0.776), (0.289, 0.283, 1.552), bark)
            box((0, s * 2.939, 1.594), (0.363, 0.368, 0.126), cream)
        with part("LatchGate", (0, -2.789, 0.713)):
            for z in row(4, 0.288):
                box((0, 0, 0.787 + z), (0.084, 5.399, 0.152), green)
            for y in (-2.645, 0, 2.645):
                box((0, y, 0.771), (0.189, 0.141, 1.156), teal)
            for s in sides:
                beam((0.079, s * 2.614, 0.361), (0.081, 0, 1.182), 0.138, green)
            if detail("Pivot eyes, diagonal gussets and sprung catch"):
                for z in row(2, 0.74):
                    cyl((0, -2.789, 0.797 + z), 0.088, 0.316, iron)
                    box((0, -2.59, 0.797 + z), (0.228, 0.542, 0.094), gun)
                box((0, 2.731, 0.946), (0.101, 0.671, 0.122), gold)
    if i == 6:
        for j in range(3):
            box((0, (j - 1) * 2.904, 1.277), (0.192, 0.189, 2.554), iron)
            beam((0, (j - 1) * 2.9, 1.869), (0.925, (j - 1) * 2.9, 0.029), 0.095, gun)
        for z in row(8, 0.287):
            box((0, 0, z + 1.267), (0.184, 6, 0.176), orange, 0.024, (0, 0.432, 0))
        if detail("Warning discs, strut bases and snow depth markers"):
            for s in sides:
                box((0.43, s * 2.909, 0.082), (1.424, 0.313, 0.164), gun)
                disk((0, s * 2.933, 2.476), 0.202, 0.263, red, X)
                disk((0.023, s * 2.933, 2.476), 0.099, 0.256, white, X)
    if i == 7:
        for s in sides:
            box((0, s * 2.824, 0.622), (0.456, 0.337, 1.244), cream)
            ell((0, s * 2.824, 1.424), 0.208, sand)
        box((0, 0, 1.121), (0.358, 6, 0.172), cream)
        box((0, 0, 0.126), (0.373, 6, 0.248), stone)
        if detail("Turned balusters with foot and neck rings"):
            for y in row(9, 0.564):
                lathe(
                    (0, y, 0.219),
                    [
                        (0.156, 0),
                        (0.156, 0.131),
                        (0.094, 0.159),
                        (0.147, 0.294),
                        (0.134, 0.41),
                        (0.061, 0.662),
                        (0.103, 0.713),
                        (0.133, 0.816),
                    ],
                    ivory,
                    n=9,
                )
    if i == 8:
        r = Route(8.271, angle=P / 3, width=0.249)
        r.strip(0, 0.138, 1.022, 0.391, steel)
        r.strip(0, 0.101, 0.571, 0.234, gun)
        for j in range(6):
            t = (j + 0.028) / 5.056
            box(r.p(t, 0.043, 0.544), (0.171, 0.176, 1.146), iron)
            if detail("Curved edge reinforcement, road chevrons and embedded feet"):
                box(r.p(t, 0, 0.118), (0.513, 0.462, 0.203), gray)
                if j % 2:
                    with at(r.p(t), (0, 0, -P * t / 3 + P / 2)):
                        chevron(O, 1, 1.429)
    if i == 9:
        box((0, 0.094, 0.113), (1.673, 4.11, 0.224), gun)
        for j in range(6):
            y = -1.633 + 0.651 * j
            box(
                (0, y, 0.68),
                (1.561, 0.592, 1.058),
                gold if j % 2 else orange,
                0.117,
                k=2,
            )
            if detail("Concertina bands, bumper plate and black warning chevron"):
                box((0, y, 0.632), (1.594, 0.619, 0.177), coal)
                for s in sides:
                    disk((s * 0.812, y, 0.832), 0.066, 0.051, steel, X)
        for s in sides:
            beam((s * 0.71, -1.948, 1.137), (0, -1.948, 0.467), 0.194, coal)


def crossbuck(p, a=0):
    with at(p, (0, 0, a)):
        cyl((0, 0, 1.697), 0.101, 3.391, iron)
        for s in sides:
            box((0, 0, 3.187), (0.208, 0.174, 1.861), ivory, rot=(0, s * 1.091, 0))
            disk((s * 0.292, 0, 2.468), 0.316, 0.261, rubber)
            disk((s * 0.291, -0.156, 2.468), 0.198, 0.131, red)
            box((s * 0.291, -0.197, 2.659), (0.243, 0.313, 0.119), iron)
        disk((0, 0, 3.184), 0.136, 0.296, gold)


@group(
    "rail",
    "single_track curved_track passing_siding turnout grade_crossing buffer_stop signal_gantry rail_platform train_portal freight_scale",
)
def railway(i, name):
    r = (
        Route(15.708, angle=P / 4, width=3.114)
        if i == 1
        else Route(16 if i in (2, 3, 7) else 12, width=3.114)
    )
    rails(r)
    r.mounts()
    if i in (0, 1):
        for s in sides:
            for j in range(17):
                ell(
                    r.p((j + 0.5) / 17, s * 1.522, -0.402),
                    (0.197, 0.417, 0.169 + 0.076 * (j % 2)),
                    [gray, gravel, slate][j % 3],
                    n=7,
                    m=4,
                    q=0.771,
                )
    if i == 2:
        with at((3.946, 0, 0)):
            rails(r)
            r.mounts("Spur")
            for s in sides:
                box((s * 1.719, 0, -0.437), (0.41, 15.993, 0.184), stone)
        for y in row(4, 3.439):
            box((1.933, y, 0.219), (0.153, 0.221, 1.067), ivory)
            box((1.933, y, 0.626), (0.176, 0.244, 0.154), red)
    if i == 3:
        f = Route(16, shift=5.729, width=3.1)
        with at((2.8645, 0, -0.006)):
            rails(f)
            socket("Branch", f.p(1))
            socket("BranchAxis", f.p(0.942))
        with part("Lever", (-1.695, -1.752, 0.163)):
            beam((-1.695, -1.752, 0.164), (-1.689, -2.316, 0.794), 0.079, gun)
            ell((-1.687, -2.319, 0.801), 0.147, red)
        box((-1.696, -1.731, -0.161), (0.657, 0.641, 0.572), iron)
    if i == 4:
        with at((0, 0, -0.031), (0, 0, P / 2)):
            road = Route(16)
            road.base(tar, stone)
            road.mounts("Road")
        for s in sides:
            crossbuck((s * 3.481, s * 3.321, 0), s * P / 2)
            box((s * 1.491, 0, -0.07), (1.149, 6.591, 0.129), wood)
        box((0, 0, -0.067), (1.101, 6.517, 0.117), gray)
    if i == 5:
        for s in sides:
            beam((s * 0.711, 2.261, 0), (s * 0.711, 2.261, 1.041), 0.206, iron)
            beam((s * 0.711, 2.214, 0.947), (s * 0.711, 4.34, 0.017), 0.244, red)
            cyl((s * 0.711, 1.934, 0.911), 0.237, 0.441, rubber, Y)
        box((0, 2.239, 0.914), (2.226, 0.323, 0.519), red)
        for x in row(4, 0.52):
            box((x, 2.057, 0.931), (0.246, 0.049, 0.476), ivory, 0.012, (0, 0.253, 0))
    if i == 6:
        for s in sides:
            box((s * 3.036, 0, 3.381), (0.433, 0.511, 7.776), gun)
        box((0, 0, 6.241), (6.113, 0.781, 0.382), steel)
        for s in sides:
            beam((s * 3.121, 0, 4.791), (s * 1.668, 0, 6.287), 0.157, iron)
            box((s * 0.862, 0, 7.287), (0.669, 0.349, 1.944), iron, 0.142)
            for j in range(3):
                disk(
                    (s * 0.862, -0.276, 6.776 + j * 0.559),
                    0.221,
                    0.214,
                    [green, orange, red][j],
                )
        for z in row(12, 0.518):
            cyl((3.423, 0.017, 3.112 + z), 0.044, 0.817, steel, X)
        cyl((3.846, 0.016, 3.101), 0.039, 6.89, steel)
    if i == 7:
        box((4.219, 0, 0.183), (4.683, 16, 1.524), stone)
        box((2.422, 0, 0.959), (0.299, 15.991, 0.043), gold)
        for y in row(4, 4.368):
            box((4.513, y, 2.631), (0.222, 0.181, 3.567), teal)
            for s in sides:
                beam((4.511, y, 3.493), (4.361 + s * 1.471, y, 4.416), 0.112, gun)
        box((4.329, 0, 4.556), (4.224, 14.714, 0.231), green, 0.079, (0, 0.056, 0))
        for y in row(3, 4.141):
            box((4.689, y, 1.359), (0.671, 3.218, 0.733), wood)
        socket("Passengers", (2.883, 0, 0.965))
    if i == 8:
        for s in sides:
            box((s * 3.021, 1.61, 2.031), (1.449, 4.964, 5.076), bark)
            for y in row(3, 2.221):
                box((s * 2.257, 1.607 + y, 2.289), (0.274, 0.294, 5.047), iron)
        box((0, 1.61, 5.761), (7.477, 5.141, 2.413), stone)
        arch_ring((0, -0.936, 3.397), 2.246, 0.617, clay, 0.427)
        for s in sides:
            box((s * 2.574, -0.943, 1.641), (0.651, 0.494, 3.799), clay)
        box((0, -1.211, 6.292), (2.447, 0.236, 0.791), navy)
    if i == 9:
        box((0, 0, -0.239), (4.594, 10.397, 0.236), gun)
        for s in sides:
            box((s * 1.969, 0, -0.037), (0.641, 10.581, 0.309), gold)
            for y in row(12, 0.821):
                box(
                    (s * 1.966, y, 0.116),
                    (0.518, 0.351, 0.028),
                    ink,
                    0.011,
                    (0, 0, 0.197),
                )
        with at((3.067, 1.617, 0)):
            box((0, 0, 0.774), (0.472, 0.571, 1.517), teal)
            gauge((0, -0.419, 1.598), 0.577)


@group(
    "ramps",
    "short_kicker flatbed_ramp ski_jump switch_ramp farm_excavation helical_climb alley_slope dock_leveler",
)
def ramp(i, name):
    length = [5.29, 4.266, 13.471, 9.641, 14.069, 51.51, 11.073, 3.876][i]
    width = [4.12, 3.081, 5.776, 3.751, 6.038, 6, 4.459, 3.343][i]
    h = [1.529, 0.889, 3.786, 2.676, 3.238, 7.119, -3.482, 0.512][i]
    r = Route(
        length,
        P * 1.51 if i == 5 else 0,
        shift=4.751 if i == 3 else 0,
        height=h,
        shape="linear" if i in (0, 1, 4, 7) else "smooth",
        sections=56 if i == 5 else 15,
    )
    r.mounts()
    r.base(
        [gold, gun, blue, sky, dirt, tar, paver, iron][i],
        stone,
        0.289,
        0.185,
        mark=(i in (3, 5, 6)),
    )
    if i == 5:
        bridge_wall(r, 0.621, gray)
        for j in range(9):
            t = 0.062 + j * 0.109
            p = r.p(t)
            with at(p, (0, 0, -r.angle * t)):
                support(O, 6.044, -0.298, p[2] + 2.7, gray)
        return
    if i == 3:
        r.posts(5, red)
        for y0 in (0.354, 0.722, 0.966):
            p = r.p(y0)
            with at(p, (0, 0, -atan2(6 * r.shift * y0 * (1 - y0), length))):
                support(O, width, -0.14, p[2] + 0.231, slate)
        return
    if i == 4:
        earthmark = [(r.p(t, 0)[1], r.p(t, 0)[2] - 0.1) for t in (0, 1)]
        with at(rot=(0, 0, P / 2)):
            poly(
                [(-length / 2, -0.479), (length / 2, -0.479)] + earthmark[::-1],
                0,
                width,
                soil,
                F,
            )
        if detail(
            "Excavated dirt wedge, twin ruts, gravel shoulders and marker stakes"
        ):
            r.posts(4, wood)
            for s in sides:
                r.strip(s * 1.26, 0.571, 0.016, 0.032, honey)
                for j in range(7):
                    x, y, z = r.p((j + 0.5) / 7, s * (width / 2 + 0.136))
                    ell(
                        (x, y, z * 0.44 - 0.431),
                        (0.913, 1.418, z * 0.616 + 0.374),
                        gravel,
                        n=7,
                        q=0.582,
                    )
        return
    if i == 6:
        for s in sides:
            r.strip(s * 2.19, 0.193, 0.186, 0.446, cream)
            x = 2.548 * s
            with at((x, 0, 0), (0, 0, P / 2)):
                poly(
                    [
                        (-length / 2, -3.851),
                        (length / 2, -3.851),
                        (length / 2, 0.373),
                        (-length / 2, 0.37),
                    ],
                    0,
                    0.483,
                    stone,
                    F,
                )
            for j in range(9):
                box((x, (j - 4) * 1.234, 0.423), (0.596, 1.217, 0.163), cream, 0.041)
        for j in range(7):
            r.strip(0, 3.858, 0.028, 0.041, gold, 0.399 + j * 0.061, 0.412 + j * 0.061)
        return
    for s in sides:
        x = s * width * 0.422
        beam(
            r.p(0.019, x, -0.279),
            r.p(0.966, x, -h - 0.233),
            0.217,
            gun if i != 2 else navy,
        )
        for j in range(1, 4):
            a = j / 4
            if i not in (1, 7):
                beam(
                    r.p(a, x, -0.212),
                    r.p(a, x, -r.p(a)[2] - 0.239),
                    0.159,
                    iron if i != 2 else navy,
                )
        if detail("Ramp framework, guidance markings, grip bars and landing edge"):
            r.strip(
                s * (width * 0.5 - 0.038), 0.157, 0.107, 0.267, white if i == 2 else red
            )
            if i in (1, 7):
                for k in range(13):
                    r.strip(
                        s * width * 0.265,
                        width * 0.21,
                        0.026,
                        0.054,
                        steel,
                        (k + 0.179) / 13,
                        (k + 0.469) / 13,
                    )
            elif i == 0:
                for k in range(3):
                    t = 0.21 + k * 0.23
                    beam(
                        r.p(t, s * 1.386, 0.061),
                        r.p(t + 0.124, 0, 0.062),
                        (0.269, 0.076),
                        coal,
                    )
            else:
                r.line(s * 1.97, 0.121, ivory)
                for j in range(5):
                    r.strip(
                        s * 1.12,
                        1.377,
                        0.024,
                        0.041,
                        lemon,
                        0.729 + 0.041 * j,
                        0.753 + 0.041 * j,
                    )
    if i == 7:
        with part("Lip", r.p(1)):
            box(r.p(1, 0, 0.028), (width, 0.741, 0.088), gold)
            for x in row(5, 0.562):
                box(
                    (x, length / 2, 0.074),
                    (0.181, 0.556, 0.037),
                    ink,
                    0.014,
                    (0, 0, 0.367),
                )
    if i == 1:
        for x in row(2, 2.396):
            cyl(r.p(0.933, x, -0.831), 0.227, 0.221, tire, X)
        box(r.p(0.961, 0, -0.422), (0.178, 0.171, 0.854), chrome)
    if i == 2:
        for y in (0.36, 0.63, 0.93):
            p = r.p(y)
            box((0, p[1], p[2] * 0.5 - 0.131), (5.768, 0.273, p[2]), navy)
        for s in sides:
            box(r.p(0.983, s * 2.736, 1.018), (0.133, 0.143, 2.074), white)


@group(
    "retaining",
    "sandstone_wall gabion crib_wall concrete_wall arch_wall snow_wall drainage_cut cliff_net",
)
def retaining(i, name):
    l = 6
    if i == 0:
        for k in range(5):
            for j, x in enumerate(row(5 + k % 2, l / (5 + k % 2))):
                box(
                    (x, 0.079 * k, 0.306 + 0.611 * k),
                    (l / (5 + k % 2) - 0.016, 0.883, 0.603),
                    [stone, gravel, sand][(j + 2 * k) % 3],
                    0.072,
                )
        if detail("Chamfered coping caps, weep holes and brick band"):
            for x in row(4, 1.496):
                box((x, 0.298, 3.108), (1.472, 1.217, 0.205), cream)
            for x in row(3, 2.023):
                disk((x, -0.367, 0.796), 0.102, 0.114, gun)
    if i == 1:
        box((0, 0, 1.011), (l, 0.759, 2.031), slate)
        for j in range(4):
            for x in row(12, 0.498):
                ell(
                    (x, -0.231, 0.249 + j * 0.495),
                    (0.274, 0.267, 0.275),
                    rng().choice([stone, gray, "84858b", "b29682"]),
                    (0, rng().random(), 0),
                    n=7,
                    m=4,
                    q=0.536,
                )
        if detail("Galvanized wire cage, divider battens and crimped top"):
            for x in row(23, l / 22):
                cyl((x, -0.519, 1.018), 0.021, 2.07, gun, n=6)
            for z in row(9, 0.251):
                cyl((0, -0.523, 1.025 + z), 0.019, 6.118, steel, X, n=6)
            for x in row(4, 2):
                box((x, 0, 1.028), (0.079, 1.062, 2.097), iron)
    if i == 2:
        box((0, 0.313, 1.521), (5.856, 0.971, 2.994), soil)
        for z in row(6, 0.481):
            box((0, -0.317, 1.514 + z), (6, 0.267, 0.356), oak)
        if detail("Interleaved timber keys, edge pins and loose stone fill"):
            for j, x in enumerate(row(4, 1.737)):
                box((x, -0.447, 1.488), (0.218, 0.298, 3.161), bark)
                for z in row(3, 1.106):
                    box((x, 0, z + 1.491), (0.313, 1.447, 0.266), wood)
                    bolt((x, -0.756, z + 1.491), 0.077, Y)
    if i == 3:
        for x in row(3, 2):
            box((x, 0, 1.873), (1.983, 0.639, 3.761), gray)
        for x in row(4, 1.937):
            with at((x, 0, 0), (0, 0, P / 2)):
                poly(
                    [(-1.117, 0), (0.117, 0), (0.095, 3.761), (-0.406, 3.761)],
                    0,
                    0.299,
                    stone,
                    F,
                )
        if detail("Relief joints, tie holes, notched plinth and edge trim"):
            box((0, 0, 3.754), (6, 0.829, 0.193), stone)
            box((0, -0.121, 0.152), (6, 1.688, 0.312), gravel)
            for x in row(3, 1.97):
                for z in row(4, 0.786):
                    disk((x, -0.329, z + 1.902), 0.051, 0.041, slate)
    if i == 4:
        box((0, 0, 2.283), (6, 0.864, 4.574), gravel)
        for x in row(2, 2.967):
            boundary = [(x - 1.17, 0.007), (x + 1.17, 0.007)]
            boundary.extend(
                (x + 1.17 * cos(j * P / 16), 2.823 + 1.17 * sin(j * P / 16))
                for j in range(17)
            )
            poly(boundary, 0.431, 0.124, gray, F)
            if detail("Paired blind arches, pilasters, belt course and keystones"):
                arch_ring((x, -0.509, 2.814), 1.176, 0.273, sand, 0.161, 11)
                box((x, -0.601, 4.186), (0.383, 0.253, 0.416), cream)
        for x in row(3, 2.771):
            box((x, -0.483, 1.391), (0.462, 0.311, 2.813), stone)
        box((0, 0, 4.526), (6, 0.987, 0.278), sand)
    if i == 5:
        box((0, 0.257, 1.831), (6, 1.682, 3.664), ice, 0.41, k=2)
        for x in row(5, 1.183):
            ell(
                (x, -0.188, 3.487),
                (0.827, 0.931, 0.619 + 0.368 * sin(2.961 * x)),
                white,
                n=9,
                q=0.64,
            )
            if detail("Fractured snow cap, blue fissures and clusters of icicles"):
                for j in range(3):
                    p = x + j * 0.271 - 0.299
                    stick(
                        (p, -0.861, 3.478),
                        (p, -0.872, 2.804 - 0.36 * j + 0.173 * x),
                        0.164,
                        ice,
                        0.022,
                        n=7,
                    )
                ell((x, -0.657, 0.286), (0.751, 0.751, 0.412), white, n=10)
    if i == 6:
        box((0, 0, 1.246), (6, 0.694, 2.487), stone)
        box((0, -0.834, 0.18), (6, 1.739, 0.337), gray)
        box((0, -1.644, 0.367), (6, 0.14, 0.379), stone)
        for x in row(3, 1.842):
            disk((x, -0.391, 1.095), 0.434, 0.369, gun)
            if detail("Bronze drain rims, inset grilles and water line"):
                ring((x, -0.586, 1.093), 0.396, 0.063, copper, Y)
                for t in row(5, 0.124):
                    box(
                        (x + t, -0.58, 1.093),
                        (0.05, 0.043, 0.709 - 2.132 * t * t),
                        steel,
                    )
        box((0, -0.942, 0.374), (5.981, 1.16, 0.074), water)
    if i == 7:
        for j, x in enumerate(row(5, 1.178)):
            ell(
                (x, 0.417, 2.581),
                (0.817, 0.951, 2.91 + 0.82 * sin(j * 2.313)),
                [stone, gravel, "a08271"][j % 3],
                (0, 0.139, 0),
                n=7,
                m=6,
                q=0.498,
            )
        for x in row(3, 2.899):
            cyl((x, -0.746, 2.557), 0.071, 5.111, gun)
        if detail("Diagonal rockfall net with anchors, eye bolts and steel cable hem"):
            for j in range(-17, 18):
                x = j * 0.471
                for s in sides:
                    # clipped diamonds in a six by five metre vertical frame
                    a = max(0, (-3 - x) / s if s > 0 else (3 - x) / s)
                    b = min(5, (3 - x) / s if s > 0 else (-3 - x) / s)
                    if b - a > 0.091:
                        stick(
                            (x + s * a, -0.783, a),
                            (x + s * b, -0.783, b),
                            0.016,
                            steel,
                            n=5,
                        )
            for z in (0, 5):
                cyl((0, -0.79, z), 0.054, 6, iron, X)
        for x in row(3, 2.899):
            for z in row(3, 2.31):
                bolt((x, -0.831, z + 2.49), 0.113, Y)


def mooring(p):
    with at(p):
        cyl((0, 0, 0.094), 0.284, 0.167, gun)
        cyl((0, 0, 0.347), 0.147, 0.422, iron)
        cyl((0, 0, 0.587), 0.229, 0.162, gun)
        if detail("Mooring lug bolts, tie drum and rope turns"):
            for x, y in circle(4):
                bolt((0.211 * x, 0.211 * y, 0.183), 0.043, Z)
            for z in row(3, 0.071):
                ring((0, 0, 0.35 + z), 0.162, 0.041, honey)


def pile(x, y, c=wood):
    cyl((x, y, -1.261), 0.209, 3.998, c)
    cyl((x, y, 0.744), 0.253, 0.138, cream)
    if detail("Whipping, cap bolts and iron ring"):
        for z in row(3, 0.067):
            ring((x, y, 0.492 + z), 0.211, 0.038, honey)
        ring((x, y - 0.218, 0.239), 0.116, 0.028, gun, Y)


@group(
    "water_crossings",
    "fishing_pier ferry_ramp cargo_ferry floating_pontoon quay_corner boat_launch",
)
def docks(i, name):
    w = [4.582, 6.723, 8.59, 5.768, 8, 5.917][i]
    length = [15, 9.638, 17.289, 12.692, 8, 14.481][i]
    r = Route(
        length,
        height=[0, -1.35, 0, 0, 0, -3.813][i],
        shape="linear",
        width=w,
        sections=1,
    )
    if i == 0:
        planked(r, 28, honey)
        bridge_beams(r)
        for s in sides:
            for y in row(5, 3.673):
                pile(s * 2.289, y)
            mooring((s * 1.846, 6.67, 0.004))
        for y in row(5, 3.642):
            box((0, y, -0.467), (4.951, 0.304, 0.336), bark)
        for y in row(4, 3.581):
            ring((2.388, y, -0.562), 0.444, 0.139, tire, X)
    if i == 1:
        with part("Ramp", (0, -length / 2, 0)):
            r.base(gun, iron, 0.417, mark=False)
            if detail(
                "Slip-resistant ribs, chain bridle, winch rollers and alignment bands"
            ):
                for x in (-2.92, 2.92):
                    r.strip(x, 0.166, 0.017, 0.046, gold)
                for k in range(22):
                    r.strip(
                        0,
                        w - 0.427,
                        0.041,
                        0.082,
                        steel,
                        (k + 0.277) / 22,
                        (k + 0.482) / 22,
                    )
                for s in sides:
                    r.strip(3.27 * s, 0.213, 0.271, 0.414, tire)
                    disk(r.p(1, s * 3.079, -0.191), 0.349, 0.241, rubber, X)
            socket("Lip", r.p(1))
        for s in sides:
            box((3.813 * s, -4.634, 0.617), (0.791, 0.691, 6.317), navy)
            disk((3.786 * s, -4.652, 3.481), 0.524, 0.386, gold, X)
            stick((3.501 * s, -4.241, 3.681), (3.262 * s, 3.971, -1.043), 0.037, iron)
            box((3.83 * s, -4.571, 2.474), (0.827, 0.793, 0.323), white)
    if i == 2:
        box((0, 0, -0.877), (w, length, 1.738), red, 0.721, k=3)
        box((0, 0, -0.491), (w + 0.146, length + 0.119, 0.826), navy, 0.334, k=2)
        box((0, 0, -0.078), (w, length, 0.162), gray)
        for s in sides:
            x = s * w * 0.464
            for y in row(6, 2.911):
                ring((s * w * 0.51, y, -0.762), 0.521, 0.142, tire, X)
            r.strip(x, 0.276, 0.691, 0.769, ivory)
            r.strip(s * 2.886, 0.145, 0.021, 0.056, gold)
            if detail(
                "Wheelhouse glazing, life preservers, waterline stripe and bollards"
            ):
                for t in sides:
                    mooring((s * 3.527, t * 7.681, 0.041))
                box((s * 4.362, 0, -0.284), (0.126, 16.732, 0.119), white)
        box((3.358, 0, 1.086), (1.357, 3.931, 2.187), ivory)
        box((2.714, 0, 3.263), (2.781, 4.139, 2.188), white)
        for j in row(2, 1.189):
            light_window((2.718 + j, -2.087, 3.395), 1.074, 1.388, navy, pane, cross=0)
        with at((4.099, 0, 3.318), (0, 0, P / 2)):
            light_window(O, 3.52, 1.474, navy, pane, cross=2)
        box((2.739, 0, 4.472), (3.183, 4.572, 0.211), red)
        cyl((3.771, 1.639, 5.577), 0.061, 2.432, gun)
        box((3.259, 1.651, 6.152), (1.142, 0.037, 0.769), lemon)
        for j in sides:
            with part("Apron_" + str((j + 1) // 2), (0, j * length * 0.5, 0)):
                box((0, j * (length * 0.5 + 1.034), -0.157), (6.416, 2.119, 0.254), gun)
                for x in row(11, 0.561):
                    box((x, j * 9.663, -0.017), (0.143, 1.993, 0.08), steel)
                socket(
                    "Handoff_" + str((j + 1) // 2), (0, j * (length * 0.5 + 2.092), 0)
                )
    if i == 3:
        for j, y in enumerate(row(4, 3.171)):
            with part("Float_" + str(j), (0, y, -0.641)):
                box((0, y, -0.133), (w, 3.091, 0.269), wood)
                for s in sides:
                    cyl((s * 1.927, y, -0.658), 0.544, 2.784, blue, Y)
                if detail(
                    "Pontoon retaining straps, padded bumpers and knuckle hinges"
                ):
                    for s in sides:
                        for t in sides:
                            ring(
                                (s * 1.928, y + t * 0.788, -0.644), 0.538, 0.049, gun, Y
                            )
                        box((s * 2.883, y, -0.092), (0.148, 2.992, 0.41), rubber)
                        cyl((s * 0.959, y + 1.553, -0.154), 0.14, 0.638, steel, X)
                    for t in row(6, 0.494):
                        box((0, y + t, 0.017), (5.72, 0.423, 0.033), honey)
    if i == 4:
        box((0, 0, -1.638), (8, 8, 3.241), stone)
        for j in range(2):
            with at(rot=(0, 0, P * 0.5 * j)):
                for z in row(4, 0.691):
                    for x in row(5, 1.564):
                        box(
                            (x, -4.053, z - 1.774),
                            (1.521, 0.176, 0.673),
                            stone if x > 0 else gray,
                        )
                if detail(
                    "Fender blocks, waterproof plinth, bollards and white pier edging"
                ):
                    for x in row(3, 2.427):
                        box((x, -4.271, -1.283), (0.389, 0.493, 2.589), bark)
                        ring((x, -4.512, -0.857), 0.51, 0.179, tire, Y)
                    mooring((-2.411, -3.137, 0.01))
                    box((0, -3.969, 0), (7.946, 0.507, 0.248), cream)
        with at((-2.879, 2.38, 0.681)):
            case(O, (1.683, 1.864, 1.391), oak)
    if i == 5:
        r.base(stone, gray, 0.62, mark=False)
        for s in sides:
            r.strip(s * 2.686, 0.328, 0.374, 0.516, stone)
            if detail("Wet tide marks, ramp grooves, channel strips and winch post"):
                r.strip(s * 1.157, 0.189, 0.027, 0.093, iron)
        if detail("Transverse wet traction grooves"):
            for j in range(26):
                r.strip(0, 4.886, 0.017, 0.056, gray, (j + 0.27) / 26, (j + 0.64) / 26)
        for s in sides:
            mooring((s * 2.639, -6.754, 0.303))
    r.mounts()


@group(
    "roadworks",
    "lane_barrier inspection_trench utility_cut detour_slab fallen_road washout duct_crossing portable_sign_board",
)
def works(i, name):
    note(ground=0)
    if i == 0:
        for s in sides:
            box((s * 1.738, 0, 0.897), (0.248, 0.246, 1.771), wood)
            box((s * 1.736, 0, 0.086), (0.324, 1.352, 0.159), bark)
            cyl((s * 1.736, 0, 1.892), 0.141, 0.287, orange)
        for z in (0.586, 1.303):
            box((0, -0.141, z), (4.462, 0.161, 0.431), ivory)
            if detail("Red stripe laminates, top lamps and hardware"):
                for x in row(8, 0.531):
                    box(
                        (x, -0.232, z), (0.246, 0.034, 0.411), red, 0.009, (0, 0.361, 0)
                    )
                for s in sides:
                    bolt((s * 1.738, -0.276, z), 0.049, Y)
        return
    if i == 7:
        box((0, 0, 0.204), (3.117, 1.308, 0.389), orange, 0.113)
        for s in sides:
            box((s * 0.973, 0, 1.378), (0.174, 0.161, 2.531), gun)
            cyl((s * 1.417, 0, 0.218), 0.317, 0.317, rubber, X)
        box((0, 0, 2.498), (4.147, 0.342, 2.436), coal)
        if detail(
            "Illuminated detour arrow, silver border, axle hubs and warning beacon"
        ):
            for x in row(10, 0.311):
                disk((x, -0.196, 2.526), 0.117, 0.071, lemon, n=8)
            for s in sides:
                for j in range(1, 4):
                    disk(
                        (1.433 - j * 0.293, -0.194, 2.526 + s * j * 0.278),
                        0.12,
                        0.067,
                        lemon,
                        n=8,
                    )
                box((0, -0.196, 2.499 + s * 1.168), (4.146, 0.079, 0.084), steel)
                cyl((s * 1.618, 0, 0.226), 0.159, 0.176, steel, X)
            cyl((0, 0, 3.842), 0.151, 0.279, orange)
        return
    r = Route(12)
    r.mounts()
    if i in (1, 2):
        a = 0.733 if i == 1 else 1.318
        for t in sides:
            with at((0, t * (3 + a * 0.5), 0)):
                Route(6 - a).base(tar, gravel)
        for s in sides:
            box((s * 2.496, 0, -0.032), (0.976, 2 * a + 0.278, 0.119), steel)
        box((0, 0, -1.399), (6.781, 2 * a, 0.318), soil)
        for s in sides:
            box((0, s * (a - 0.073), -0.772), (6.65, 0.148, 1.157), stone)
            if detail(
                "Exposed service pipes, trench walls, walkway plates and safety teeth"
            ):
                cyl(
                    (0, s * a * 0.537, -0.831),
                    a * 0.367,
                    6.893,
                    blue if s < 0 else gold,
                    X,
                )
                for x in row(5, 1.323):
                    cyl((x, s * a * 0.533, -0.832), a * 0.387, 0.139, steel, X)
        if i == 2:
            for j in range(6):
                box((0.424 + j * 0.341, 0, -0.099), (0.307, 3.183, 0.151), gun)
            box((-1.422, 0, -0.063), (1.943, 3.114, 0.093), gold)
        return
    if i == 4:
        for s in sides:
            with at((0, s * 4.531, 0)):
                Route(2.938).base(tar, gravel)
            with at((0, s * 1.981, -0.346), (s * 0.326, 0, s * 0.051)):
                box(O, (5.973, 2.334, 0.263), tar)
                for t in sides:
                    box((2.792 * t, 0, 0.134), (0.128, 2.194, 0.04), white)
                if detail(
                    "Sheared striped asphalt slabs, bent rebar and hanging chips"
                ):
                    for x in row(8, 0.741):
                        stick(
                            (x, -s * 0.938, -0.044),
                            (x + 0.28 * sin(x), -s * 1.866, -0.349 + 0.239 * cos(x)),
                            0.044,
                            iron,
                        )
                        ell((x, -s * 1.071, -0.041), (0.389, 0.368, 0.162), gray, n=7)
        return
    if i == 5:
        poly(
            [
                (-3.06, -6),
                (3.04, -6),
                (2.95, -3.63),
                (1.17, -2.019),
                (0.712, -0.47),
                (1.549, 1.663),
                (2.982, 2.871),
                (3.081, 6),
                (-3.078, 6),
            ],
            -0.23,
            0.448,
            tar,
        )
        if refined():
            box((-2.851, 0, 0.014), (0.107, 11.947, 0.027), white)
        if detail("Half-eroded lane, broken markings and revealed boulders"):
            for y in row(4, 3.114):
                box((0, y, 0.013), (0.146, 1.263, 0.037), cream)
            for j in range(13):
                y = -3 + 0.458 * j
                ell(
                    (0.669 + 0.271 * y * y, y, -0.417),
                    (0.563, 0.477, 0.467),
                    [stone, soil, gray][j % 3],
                    n=8,
                    q=0.712,
                )
            for y in (-3.62, 3.517):
                chevron((1.997, y, 0), -1)
        return
    r.base(tar, stone)
    if i == 3:
        box((0, 0, 0.138), (6.09, 4.73, 0.261), gun)
        for s in sides:
            box(
                (0, 2.616 * s, 0.08),
                (6.06, 0.729, 0.169),
                orange,
                0.027,
                (-s * 0.353, 0, 0),
            )
            for j in row(4, 1.256):
                box((j, s * 2.241, 0.263), (0.827, 0.209, 0.062), lemon)
        for x in row(11, 0.461):
            box((x, 0, 0.269), (0.071, 3.831, 0.04), steel)
    if i == 6:
        for s in sides:
            box(
                (0, 0.626 * s, 0.161),
                (6.228, 0.984, 0.157),
                rubber,
                0.043,
                (-0.204 * s, 0, 0),
            )
            cyl((0, s * 0.165, 0.144), 0.143, 6.932, red if s < 0 else blue, X)
        box((0, 0, 0.326), (6.337, 0.764, 0.102), gold)
        for x in row(12, 0.497):
            box((x, 0, 0.382), (0.221, 0.711, 0.028), tire, 0.013, (0, 0, 0.253))
