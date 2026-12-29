"""Kickers, lifting plates and supported grades for changes in elevation."""

from spans import *
from harbour import pennant


class Takeoff(Run):
    """Parabolic surface, flat entry and increasing grade up to the launch edge."""

    def p(self, t, x=0, z=0):
        return x, self.length * (t - 0.5), z + self.height * t * t

    def tangent(self, t):
        return V((0, 1, 2 * t * self.height / self.length)).normalized()

    def take(self, material):
        self.path(material, single=True, launch=True, one_way=True)
        source.model.info["links"]["Out"]["launch"] = True
        return self


def stands(r, next_to, levels, finish=iron_blue):
    for s in sides:
        x = s * next_to
        box((x, 0, -0.346), (0.291, r.length - 0.061, 0.217), finish, 0.019)
        r.strip(x, 0.169, -0.148, 0.246, finish)
        for i, t in enumerate(levels):
            top = r.grid(t, x, -0.214)
            foot = V((x, top.y, -0.351))
            beam(foot, top, 0.183, finish, 0.012)
            if i:
                prev = r.grid(levels[i - 1], x, -0.213)
                beam(V((x, prev.y, -0.36)), top, 0.127, tone(finish, 1.277), 0.014)
                if top.z > 0.617:
                    for a in (top, foot):
                        box(a, (0.21, 0.288, 0.24), gunmetal, 0.009)
                        bolt(a + V((s * 0.114, 0, 0)), 0.048, X, stainless)
    box((0, r.grid(levels[-1]).y, -0.346), (2 * next_to, 0.192, 0.204), finish, 0.012)
    for t in levels:
        beam(r.grid(t, -3.128, -0.2), r.grid(t, 3.128, -0.2), 0.138, finish, 0.013)
    for s in sides:
        bottom = r.grid(levels[-1], 0.0, -0.191)
        beam(bottom, (next_to * s, bottom.y, -0.314), 0.116, stainless, 0.011)


def racing_ramp():
    edit(
        "Cut a parabolic takeoff with a level run-in. Marked an open launch end and its exact exit tangent. Triangulated the stance, picked out the sides in vermilion and embedded swept climb arrows into a warm enamel deck."
    )
    r = Takeoff(5.29, height=1.529, sections=24).take("painted_steel")
    r.strip(0, 6.322, 0, 0.199, "e39f2e")
    stands(r, 2.744, [0.047, 0.426, 0.71, 0.947])
    for s in sides:
        r.strip(3.117 * s, 0.207, 0.159, 0.48, red_paint)
        r.strip(s * 2.952, 0.244, -0.114, 0.203, gunmetal)
        r.painted(s * 2.612, 0.178, chalk_line)
        for j in range(9):
            t = (j + 0.251) / 9
            r.strip(s * 3.12, 0.209, 0.17, 0.122, rimwhite, t, t + 0.044)
        for t in [0.046, 0.433, 0.826]:
            catseye(r, t, 2.839 * s)
        for j in range(3):
            t = 0.108 + 0.23 * j
            # The two halves share an exact centre seam.
            for k in range(12):

                def blade(j, edge):
                    return r.grid(
                        t + 0.121 * (1 - j / 12) + 0.052 * edge,
                        1.669 * s * j / 12,
                        0.006,
                    )

                p = [blade(k, 0), blade(k + 1, 0), blade(k + 1, 1), blade(k, 1)]
                mesh(p, [(0, 1, 2, 3) if s == 1 else (3, 2, 1, 0)], gunmetal)
    r.strip(0, 6.023, 0.018, 0.19, stainless, 0.975, 1)
    for x in row(11, 0.532):
        bolt((x, r.length * 0.5 - 0.072, r.grid(0.987).z + 0.023), 0.032, Z, gunmetal)


def corrugation(r, x, w, rows=13, base=gunmetal, start=0.011, end=0.989):
    r.strip(x, w, 0.008, 0.08, base, start, end)
    step = (end - start) / rows
    for i in range(rows):
        a = start + (i + 0.21) * step
        r.strip(x, w - 0.058, 0.034, 0.046, stainless, a, a + step * 0.247, n=1)
        for s in sides:
            r.strip(
                x + s * (w * 0.5 - 0.127),
                0.077,
                0.015,
                0.036,
                iron_blue,
                a + step * 0.433,
                a + step * 0.654,
                n=1,
            )


def loading_ramp():
    edit(
        "Matched the wheel strips to the pickup track. Joined the slow approach to the raised landing with eased ends, folded steel gussets and a braced underside. Added contrasting locating stripes visible when backing down."
    )
    r = Run(4.266, height=0.889).path("steel", single=True)
    r.strip(0, 6.027, 0, 0.154, iron_blue)
    for s in sides:
        corrugation(r, s * 0.897, 1.231)
        r.painted(s * 1.608, 0.127, saffron_line)
        r.strip(s * 3.041, 0.184, 0.138, 0.481, gunmetal)
        r.strip(s * 3.048, 0.119, 0.159, 0.089, saffron_line)
        for k in range(3):
            x = s * (1.882 + 0.37 * k)
            r.strip(x, 0.061, 0.011, 0.049, stainless)
        for x in (s * 1.291, s * 2.871):
            y0 = -r.length / 2
            profile = [(y0, -0.367), (-y0, -0.367)] + [
                (r.grid(t).y, r.grid(t).z - 0.094) for t in r.marks()[::-1]
            ]
            with at((x, 0, 0), rot=SIDE):
                poly(profile, 0, 0.126, iron_blue)
            box((x, 0, -0.34), (0.313, 4.254, 0.111), gunmetal, 0.017)
            for y in (1.589, 1.136, 0.706):
                disk((x + 0.065 * s, y, 0.081), 0.141, 0.036, gunmetal, X, n=12)
                disk((x + 0.076 * s, y, 0.081), 0.097, 0.042, ink, X, n=12)
    for y in row(4, 1.017):
        box((0, y, -0.311), (5.777, 0.148, 0.223), iron_blue, 0.013)
    socket("Landing", r.p(1))


def white_flight():
    edit(
        "Raised the lip 3.786 metres along a second, longer parabolic profile. Worked grooves into the snow and cut the launch edge between fluttering red flags. Braced the ski deck with deep stained stringers and crossed timber framing."
    )
    r = Takeoff(13.471, height=3.786, sections=44).take("packed_snow")
    r.strip(0, 6.535, -0.026, 0.173, "B8d5e43")
    ribbon_earth(r, "Seef8f9", "Sb4d9e3", True, verges=False, base=False)
    stands(r, 2.761, [0.046, 0.249, 0.421, 0.629, 0.803, 0.974], creosote)
    for s in sides:
        r.strip(3.088 * s, 0.241, 0.199, 0.515, "B934934")
        bank_drift(r, s, 0.249)
        for t in [0.148, 0.368, 0.563, 0.753, 0.963]:
            with at(r.grid(t, s * 3.149, 0)):
                cyl((0, 0, 0.821), 0.049, 1.932, saffron_line, n=9)
                for z in [1.113, 1.637]:
                    cyl((0, 0, z), 0.054, 0.226, gunmetal, n=8)
                pennant((0, 0, 1.746), 0.794, 0.48, "Fdc402a", -0.377 * s)
        r.painted(s * 2.418, 0.173, "448ca3", z=0.007)
        for i in range(3):
            t = 0.813 + 0.051 * i
            transverse(r, s * 1.317, 1.488, t, t + 0.014, red_paint, 0.007)
        for t in (0.193, 0.311, 0.417, 0.484, 0.596, 0.742, 0.849, 0.97):
            with r.at(t, s * 3.214, -0.119):
                box(O, (0.063, 0.223, 0.141), reflector, 0.019)


def shift_ramp():
    edit(
        "Swept a bank of box beams through the rising offset. Turned the paired brackets to the tangent and kept the columns plumb. Marked the inside of each tight bend with high kerbs and flush triangular reflectors."
    )
    r = Run(9.641, shift=4.751, height=2.676, sections=36).path("asphalt", single=True)
    tarmac(r, "N597685", divider=None)
    for x in row(3, 2.39):
        r.strip(x, 0.364, -0.286, 0.318, iron_blue)
        r.strip(x, 0.566, -0.553, 0.102, riveted)
    for t in [0.095, 0.543, 0.931]:
        with at(r.grid(t), rot=(0, 0, -r.heading(t))):
            box((0, 0, -0.743), (6.231, 0.476, 0.362), gunmetal, 0.021)
            z = r.grid(t).z + 1.833
            for s in sides:
                x = 1.828 * s
                box((x, 0, -0.829 - z * 0.5), (0.542, 0.551, z + 0.073), basin, 0.026)
                box((x, 0, -0.673 - z), (0.993, 0.936, 0.352), kerbstone, 0.042)
                for q in sides:
                    beam(
                        (x, 0, -1.53),
                        (x + q * 0.924, 0, -0.763),
                        0.204,
                        stainless,
                        0.019,
                    )
    for s in sides:
        r.strip(3.147 * s, 0.29, 0.147, 0.441, basin)
        r.strip(s * 3.114, 0.2, 0.436, 0.323, red_paint)
        r.strip(s * 3.114, 0.244, 0.469, 0.089, rimwhite)
        for i in range(9):
            a = 0.031 + 0.109 * i
            r.strip(s * 3.117, 0.269, 0.49, 0.153, warmer, a, a + 0.05)
            catseye(r, a, 2.772 * s)
        for t in (0.163, 0.264, 0.365):
            with r.at(t if s == -1 else 1 - t, s * 3.141, 0.37):
                box((0, 0, 0.186), (0.141, 0.121, 0.383), gunmetal, 0.016)
                box(
                    (0, 0, 0.481),
                    (0.298, 0.154, 0.284),
                    saffron_line,
                    0.051,
                    (0, 0, 0.526 * s),
                )
                for y in sides:
                    disk((0, 0.074 * y, 0.481), 0.077, 0.071, rimwhite, Y, n=9)
    for u in (0.227, 0.296, 0.365, 0.648, 0.718, 0.788):
        transverse(r, 0, 0.761, u, u + 0.016, "ffcf54", 0.006)


def spoil_bank():
    edit(
        "Built the farm incline out of graded fill. Layered a fresh cut under the bed, exposed rough stones at the toe and added spattered wheel grooves, leaning survey pegs and low rope on the upper edge."
    )
    r = Run(14.069, height=3.238, sections=34).path("soil", single=True)
    ribbon_earth(r, "Sc58c57", "S946039", base=False)

    def cross(t, s):
        z = r.grid(t).z
        return [
            (3.11 * s, -0.041),
            (3.389 * s, -0.113),
            (s * (3.572 + 0.201 * z), -0.303 - z * 0.511),
            (s * (3.63 + 0.329 * z), -0.526 - z),
        ]

    for s in sides:
        r.ribbon(
            lambda t: cross(t, s),
            loam,
            reverse=s < 0,
            shade=lambda t, x, z, i, j: fleck(
                (pale_earth, loam, "9a6744", "734d37")[j], 0.137
            ),
        )
        r.strip(3.037 * s, 0.349, -0.019, 0.167, loam)
        for j in range(19):
            t = (j + 0.46) / 19
            x, y, z = r.grid(t, s * (3.54 + r.grid(t).z * 0.264))
            soft_rock(
                (x, y, -0.392),
                (
                    0.664,
                    rng().uniform(0.431, 0.897),
                    rng().uniform(0.34, 0.761) + 0.096 * z,
                ),
                fleck("946543", 0.232),
            )
            if j % 4 == 1:
                verge_grass((x + s * 0.45, y, -0.398), 1.62, summer)
            with at(r.grid(t, 2.74 * s, -0.014)):
                soft_rock((0, 0, -0.032), (0.16, 0.216, 0.071), fleck("a8724b", 0.145))
        points = []
        for j in range(6):
            t = 0.071 + j * 0.168
            p = r.grid(t, s * 3.077, -0.036)
            ang = s * rng().uniform(-0.13, 0.114)
            with at(p, rot=(0, ang, 0)):
                box((0, 0, 0.387), (0.106, 0.11, 1.052), timber, 0.014)
                box((0, 0, 0.852), (0.126, 0.127, 0.176), red_paint, 0.011)
                cyl((0, 0, 0.679), 0.097, 0.062, "e2b674", n=9)
            points.append(p + V((sin(ang) * 0.679, 0, 0.679 * cos(ang))))
        for a, b in zip(points, points[1:]):
            tube(
                [
                    a.lerp(b, j / 10) - V((0, 0, 0.133 * sin(j * P / 10)))
                    for j in range(11)
                ],
                0.018,
                "ca924c",
                n=6,
            )
    for t in (0, 1):
        z = r.grid(t).z
        contour = cross(t, -1)[::-1] + [(-3, 0), (3, 0)] + cross(t, 1)
        with at((0, r.grid(t).y, z)):
            poly(contour, 0.016 if t else -0.016, 0.032, darkbank, F)
    r.ribbon(
        lambda t: [
            (x, -0.526 - r.grid(t).z)
            for x in [-3.63 - 0.329 * r.grid(t).z, 3.63 + 0.329 * r.grid(t).z]
        ],
        darkbank,
        reverse=True,
    )
    chippings(r, 61, 0.262, "a1704b", True)


def spiral_viaduct():
    edit(
        "Continuous helical climb on swept concrete girders. Eased the ends and split the guard wall into alternating pours, then gave each outer turn its own marker. Turned the heads and bearings along the curve and levelled every footing."
    )
    r = Run(51.51, P * 1.51, height=7.119, sections=116).path()
    tarmac(r, "N676274", "double")
    for x in row(4, 1.879):
        r.strip(x, 0.473, -0.29, 0.579, shadowstone)
        r.strip(x, 0.636, -0.799, 0.197, basin)
    for t in [0.044 + j * 0.114 for j in range(9)]:
        with at(r.grid(t), rot=(0, 0, -r.heading(t))):
            concrete_head(0, drop=3.113 + r.grid(t).z, columns=1)
            for s in sides:
                box((2.874 * s, 0, -0.837), (0.61, 0.919, 0.208), riverstone, 0.018)
                beam((s * 0.283, 0, -2.613), (s * 2.411, 0, -1.28), 0.36, basin, 0.038)
    for s in sides:
        new_jersey(r, 3.247 * s, basin, length=2.822, high=0.816, inked=s < 0)
        r.strip(3.236 * s, 0.441, -0.061, 0.316, shadowstone)
        for j in range(17):
            t = (j + 0.448) / 17
            catseye(r, t, s * 2.652)
            if j % 2 and s < 0:
                chevron_board(r, t, s, 1, at_x=-3.197, top=1.523, turn=0.397)
    for t in [0.208, 0.411, 0.618, 0.821]:
        transverse(r, 0, 5.977, t - 0.002, t + 0.002, gunmetal, 0.009)
        transverse(r, 0, 5.953, t - 0.00056, t + 0.00056, stainless, 0.015)


def brick_cut():
    edit(
        "Opened the narrow trench back to a six metre carriageway. Set graded gutters and grated drains at the foot of the slope. Stepped the retaining brick courses under a level coping and lit the side niches from their own wall sockets."
    )
    from bores import sconce

    r = Run(11.073, height=-3.482, sections=38).path("asphalt")
    tarmac(r, "N726d6c", divider=None)
    for s in sides:
        x = 3.618 * s
        r.strip(3.095 * s, 0.167, 0.072, 0.227, shadowstone)
        r.strip(3.233 * s, 0.289, 0.133, 0.361, limestone)
        box((x, 0, -1.735), (0.489, 11.073, 4.654), "N98503c", 0.031)
        for j in range(13):
            z = 0.471 - 0.321 * j
            n = 9 + j % 2
            span = r.length / n
            for y in row(n, span):
                if r.grid((y + span * 0.5) / r.length + 0.5).z > z + 0.168:
                    continue
                box(
                    (3.382 * s, y, z),
                    (0.117, span - 0.014, 0.31),
                    fleck("Nba6849", 0.144),
                    0.012,
                )
        for j, y in enumerate(row(11, 1.005)):
            box((x, y, 0.677), (0.781, 0.994, 0.198), fleck(limestone), 0.022)
            if not j % 3:
                box((x, y, -1.607), (0.668, 0.367, 4.562), riverstone, 0.018)
                box((x, y, 0.479), (0.731, 0.514, 0.177), limestone, 0.021)
        for z in (0.771, 1.122):
            box((x, 0, z), (0.089, 11.047, 0.079), spruce, 0.01)
        for y in row(8, 1.536):
            box((x, y, 0.946), (0.1, 0.139, 0.491), spruce, 0.011)
        for y in (2.19, 4.514):
            with at((3.289 * s, y, -0.693), rot=(0, 0, -P * 0.5 * s)):
                flat_panel(O, 0.48, 0.787, 0.184, 0.133, iron_blue)
                flat_panel((0, -0.114, 0.012), 0.353, 0.551, 0.121, 0.123, "Lffcd81")
                for h in (-0.121, 0.121):
                    box((0, -0.188, h), (0.428, 0.047, 0.046), gunmetal, 0.007)
                for q in sides:
                    box((q * 0.2, -0.104, 0), (0.059, 0.21, 0.487), gunmetal, 0.011)
                box((0, -0.067, 0.377), (0.542, 0.318, 0.109), gunmetal, 0.023)
                sconce((0, -0.337, -0.076), 0.97, 4.49)
        for t in (0.192, 0.253, 0.312, 0.696, 0.756):
            transverse(r, s * 1.449, 1.943, t, t + 0.018, saffron_line, 0.006)
        for t in (0.891, 0.954):
            r.strip(s * 2.431, 0.558, 0.007, 0.054, gunmetal, t, t + 0.032)
            for j in range(7):
                r.strip(
                    s * 2.431,
                    0.514,
                    0.019,
                    0.036,
                    stainless,
                    t + 0.002 + 0.0043 * j,
                    t + 0.004 + 0.0043 * j,
                )
    for t in (0.134, 0.431, 0.861):
        r.painted(0, 0.118, chalk_line, t, t + 0.095)


def dock_flap():
    edit(
        "Recessed a working hinged lip into the top of a ribbed dock leveler. The axle turns in bored side bearings. Marked the opening in the surface data so the level editor can drop the raised plate from collision."
    )
    r = Run(3.876, height=0.512, sections=26).path(
        "steel", single=True, lid=dict(driver="Lip", seam=0.82)
    )
    # Include the exact hinge break in the physics strip.
    course = source.model.info["courses"]["Main"]
    course["strip"] = [
        [godpos(r.grid(t, x)) for x in (-3, 3)]
        for t in r.marks(0, 0.82) + r.marks(0.82, 1)[1:]
    ]
    course["lid"]["seam_station"] = len(r.marks(0, 0.82)) - 1
    r.strip(0, 6.139, 0, 0.184, iron_blue, 0, 0.82)
    r.strip(0, 6.057, -0.231, 0.109, gunmetal, 0.783, 1)
    for x in row(5, 1.397):
        r.strip(x, 0.109, -0.126, 0.12, stainless, 0, 0.82)
        box((x, 0, -0.287), (0.214, 3.847, 0.142), gunmetal, 0.013)
        for j in (0.45, 0.732, 0.914):
            top = r.grid(j, x, -0.172 if j < 0.8 else -0.277)
            beam((x, top.y, -0.286), top, 0.128, iron_blue, 0.013)
    for s in sides:
        corrugation(r, s * 0.874, 1.391, rows=10, end=0.807)
        r.strip(s * 2.948, 0.149, 0.164, 0.529, gunmetal)
        r.strip(s * 2.948, 0.158, 0.189, 0.11, red_paint)
        r.strip(s * 2.767, 0.33, 0.009, 0.291, iron_blue, 0.782, 1)
        for t in (0.042, 0.238, 0.434, 0.63, 0.826):
            r.strip(s * 2.948, 0.169, 0.196, 0.104, rimwhite, t, t + 0.094)
        for j in range(3):
            r.strip(
                s * (1.859 + 0.319 * j), 0.084, 0.013, 0.031, stainless, 0.012, 0.803
            )
        with at((2.561 * s, 1.938, 0.485), axes(X)):
            turned(
                O,
                [(0.109, -0.067), (0.109, 0.067), (0.043, 0.067), (0.043, -0.067)],
                stainless,
                n=16,
                closed=True,
            )
        box((2.571 * s, 1.859, 0.348), (0.184, 0.19, 0.118), gunmetal, 0.011)
    with part("Lip", (0, 1.938, 0.485)), at((0, 1.938, 0.485)):
        cyl(O, 0.032, 5.177, stainless, X, n=14)
        cyl(O, 0.052, 4.94, gunmetal, X, n=14)
        with at(rot=(0.063, 0, 0)):
            box((0, -0.337, -0.013), (4.924, 0.668, 0.091), saffron_line, 0.017)
            for x in row(11, 0.42):
                box(
                    (x, -0.358, 0.034), (0.184, 0.576, 0.018), ink, 0.005, (0, 0, 0.339)
                )
            for x in row(7, 0.746):
                box((x, -0.291, -0.064), (0.09, 0.516, 0.062), gunmetal, 0.007)
    motion("Lip", "x", [-87, 0])
    note(clearance=["Lip"])
