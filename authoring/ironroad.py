"""Modular narrow river railway. Tread centres are 1.447 m apart.
Running surface is Z=0, positive local Y points into the route.
"""

from bores import *

rail_pitch = 0.7235
scale_brown = "886050"
railhead = "Ma9b3b3"


def rail(r, x, a=0, b=1, offset=0):
    n = 1 if not (r.angle or r.shift) else None
    side = [
        (-0.099, -0.157),
        (0.099, -0.157),
        (0.094, -0.133),
        (0.023, -0.11),
        (0.023, -0.047),
        (-0.023, -0.047),
        (-0.023, -0.11),
        (-0.094, -0.133),
    ]
    r.sweep([(x + dx, z + offset) for dx, z in side], scale_brown, a, b, n)
    head = [
        (-0.03, -0.058),
        (0.03, -0.058),
        (0.042, -0.04),
        (0.042, -0.01),
        (0.033, 0),
        (-0.033, 0),
        (-0.042, -0.01),
        (-0.042, -0.04),
    ]
    r.sweep([(x + dx, z + offset) for dx, z in head], railhead, a, b, n)


def sleeper(tie=True, coating=None, span=2.712, fixings=True):
    if tie:
        box(
            (0, 0, -0.267),
            (span, 0.249, 0.191),
            coating or fleck("B8f5339", 0.217),
            0.022,
        )
    if fixings:
        for s in sides:
            with at((s * rail_pitch, 0, 0)):
                box((0, 0, -0.161), (0.39, 0.211, 0.039), gunmetal, 0.006)
                for x in [-0.114, 0.114]:
                    box((x, 0, -0.127), (0.067, 0.1, 0.042), stainless, 0.006)
                    cyl((x, 0, -0.101), 0.031, 0.03, gunmetal, n=6)


def ballast(r, count=0, rock=True):
    r.sweep(
        [(-1.947, -0.644), (1.947, -0.644), (1.548, -0.307), (-1.548, -0.307)],
        "N726254",
        n=r.n if r.angle or r.shift else 1,
    )
    r.ribbon(
        [
            (-1.934, -0.629),
            (-1.558, -0.301),
            (-1.428, -0.283),
            (-0.59, -0.285),
            (0, -0.294),
            (0.716, -0.284),
            (1.428, -0.291),
            (1.558, -0.302),
            (1.936, -0.63),
        ],
        "Nac9683",
        shade=lambda t, x, z, i, j: fleck(
            "aa9a8b" if abs(x) > 0.87 else "998272", 0.125
        ),
    )
    if rock:
        for s in sides:
            for j in range(count or round(1.93 * r.length)):
                t = rng().uniform(0.02, 0.98)
                x = rng().uniform(1.364, 1.792)
                z = -0.321 - 0.842 * max(0, x - 1.548)
                with r.at(t, x * s, z):
                    soft_rock(
                        O,
                        (
                            rng().uniform(0.095, 0.184),
                            rng().uniform(0.084, 0.224),
                            rng().uniform(0.081, 0.167),
                        ),
                        rng().choice(["897f71", "c7ad92", "957c63", "80665a"]),
                    )
                    if not j % 9:
                        verge_grass((0.034, 0, 0.017), 0.838, "959445")


def track(
    length=12,
    angle=0,
    start="In",
    end="Out",
    name="Main",
    rock=False,
    road=False,
    finish=None,
    **opts
):
    r = Run(length, angle, width=3.114).path("steel", name, start, end, "rail", **opts)
    note(rail_spacing=rail_pitch * 2)
    ballast(r, rock=rock)
    n = round(length / 0.631)
    for k in range(n):
        t = (k + 0.5) / n
        with r.at(t):
            sleeper(coating=finish, fixings=not (road and abs(t - 0.5) * length < 3.43))
    for s in sides:
        rail(r, s * rail_pitch)
    return r


def line_track():
    edit(
        "Replaced flat runners with rolled rails, flared shoes, sleeper plates and square clamps below the wheel flanges. Set the rail crowns level with the tram wheels, broke up the ballast shoulders with slates and weeds."
    )
    r = track(rock=True)
    for s in sides:
        with r.at(0.518, 0.7235 * s, -0.082):
            box((0, 0, 0), (0.104, 0.573, 0.066), scale_brown, 0.005)
            for y in row(4, 0.135):
                cyl((0, y, 0), 0.021, 0.141, gunmetal, X, n=6)


def loop_curve():
    edit(
        "Gauged the whole 45 degree curve from the centre line, rotated sleepers to bisect the curvature and rolled a separate check rail along the inside shoulder. Fitted an outside curve marker."
    )
    r = track(15.708, P * 0.25, rock=True)
    r.strip(0.501, 0.063, -0.019, 0.167, stainless, 0.12, 0.88)
    for t, s in ((0.12, -1), (0.88, 1)):
        beam(
            r.grid(t, 0.501, -0.083),
            r.grid(t + 0.032 * s, 0.294, -0.103),
            (0.072, 0.156),
            stainless,
            0.007,
        )
    with r.at(0.61, -2.398, -0.47):
        box((0.307, 0, -0.047), (1.302, 0.52, 0.268), basin, 0.043)
        box((0, 0, 0.484), (0.126, 0.129, 1.228), chalk_line, 0.011)
        box((0, 0, 1.17), (0.49, 0.137, 0.356), gunmetal, 0.038)
        for s in sides:
            with at(rot=(0, 0, 0 if s == 1 else P)):
                enamel(
                    (0, -0.072, 1.17),
                    "20",
                    0.22,
                    chalk_line,
                    0.023,
                    width=0.342,
                    name=None,
                )


def parallel_lines():
    edit(
        "Connected the main line and a concrete-sleeper passing siding with a recessed drainage channel. The fouling marks sit clear of both train bodies. Each pair of end markers is independently usable."
    )
    track(16)
    with at((3.946, 0, 0)):
        track(16, start="SpurIn", end="SpurOut", name="Spur", finish="Nb09c82")
    x = 1.973
    box((x, 0, -0.561), (0.707, 15.999, 0.212), basin, 0.02)
    for s in sides:
        box((x + s * 0.23, 0, -0.396), (0.172, 15.997, 0.151), kerbstone, 0.013)
    for y in [-6.842, 6.842]:
        box((x, y, -0.114), (0.196, 0.157, 0.716), chalk_line, 0.016)
        box((x, y, 0.216), (0.218, 0.178, 0.157), red_paint, 0.022)
        for j in range(6):
            box(
                (x, y + 0.193 * j - 0.481, -0.324),
                (0.457, 0.078, 0.058),
                stainless,
                0.006,
            )
    for y in row(4, 2.911):
        with at((x, y, -0.461)):
            soft_rock(O, (0.16, 0.42, 0.105), "7c7e6d")


def turnout_line():
    edit(
        "Re-cut the diverging line around a common throat with long timbers, a low cast crossing and check rails. Its route follows the diverging centres into a separate snap point. The hand lever throws between stops in a pair of bored seats."
    )
    a = Run(16, width=3.114).path("steel", mode="rail")
    b = Run(16, shift=5.729, width=3.114)
    note(
        rail_spacing=rail_pitch * 2,
        turnout=dict(control="Lever", normal="Main", reverse="Diverge"),
    )

    # Spread the ballast as one bed up to the heel. Keep the void between the two exits.
    def edge(t):
        return b.p(t)[0] + 2.8645

    a.sweep(
        [(-1.943, -0.644), (1.945, -0.644), (1.542, -0.303), (-1.542, -0.303)],
        "N927f70",
        n=1,
    )
    with at((2.8645, 0, 0)):
        b.path("steel", "Diverge", "In", "Branch", "rail", skip=("In",))
        b.sweep(
            [(-1.946, -0.647), (1.946, -0.647), (1.543, -0.297), (-1.543, -0.297)],
            "N9d8875",
        )
    for j in range(26):
        t = (j + 0.5) / 26
        x = edge(t)
        with a.at(t):
            if x < 3.11:
                with at((x * 0.5, 0, 0)):
                    sleeper(span=2.712 + x, fixings=False)
            else:
                sleeper(fixings=False)
                with at((x, 0, 0)):
                    sleeper(fixings=False)
            for dx in (0, x) if x > 0.34 else (0,):
                for s in sides:
                    corner = dx + rail_pitch * s
                    box((corner, 0, -0.162), (0.467, 0.237, 0.044), gunmetal, 0.008)
                    cyl((corner + s * 0.172, 0, -0.136), 0.043, 0.05, stainless, n=6)
    rail(a, -rail_pitch)

    def crossing(r, x, t):
        # A recessed manganese insert leaves room for both sets of flanges.
        rail(r, x, 0 if r is a else 0.083, t - 0.024)
        rail(r, x, t - 0.024, t + 0.024, -0.052)
        rail(r, x, t + 0.024, 1)

    t = min(
        (i * 0.0001 for i in range(2000, 4001)),
        key=lambda t: abs(b.p(t, -rail_pitch)[0] + 2.8645 - rail_pitch),
    )
    u = 0.5 + b.p(t, -rail_pitch)[1] / 16
    crossing(a, rail_pitch, u)
    a.strip(-0.514, 0.073, -0.018, 0.165, stainless, u - 0.088, u + 0.096)
    with at((2.8645, 0, 0)):
        for sign in sides:
            rail(b, sign * rail_pitch, 0.032, 0.083, -0.0017)
        crossing(b, -rail_pitch, t)
        rail(b, rail_pitch, 0.083, 1)
        b.strip(0.514, 0.073, -0.018, 0.165, stainless, t - 0.086, t + 0.088)
    box((0.714, 16 * u - 8, -0.163), (0.82, 0.912, 0.151), gunmetal, 0.053)
    box((-1.446, -1.752, -0.229), (1.39, 0.508, 0.165), creosote, 0.012)
    with at((-1.818, -1.752, 0.257)):
        box((0, 0, -0.389), (0.718, 0.794, 0.249), iron_blue, 0.037)
        for s in sides:
            with at((0.187 * s, 0, 0), axes(X)):
                turned(
                    O,
                    [(0.169, -0.057), (0.169, 0.057), (0.074, 0.057), (0.074, -0.057)],
                    gunmetal,
                    16,
                    closed=True,
                )
                box((0.255, 0, 0), (0.248, 0.193, 0.103), iron_blue, 0.021)
        with part("Lever"):
            cyl(O, 0.065, 0.596, stainless, X)
            cyl(O, 0.128, 0.189, red_paint, X)
            with at(rot=(0.799, 0, 0)):
                stick(O, (0, 0, 0.904), 0.056, gunmetal, 0.039)
                cyl((0, 0, 0.788), 0.076, 0.303, red_paint, Z, 0.019, n=12)
                ell((0, 0, 0.964), 0.105, saffron_line, n=10)
        motion("Lever", "x", [-92, 0])
        note(clearance=["Lever"])


def boom_gate(s):
    with at((s * 3.615, s * 3.57, -0.031), rot=(0, 0, 0 if s == 1 else P)):
        box((0.188, 0, -0.071), (1.461, 1.028, 0.549), basin, 0.059)
        box((-0.16, 0, 0.641), (0.514, 0.522, 0.971), saffron_line, 0.056)
        box((-0.16, 0, 0.244), (0.578, 0.594, 0.214), gunmetal, 0.048)
        for j in range(3):
            box((-0.421, 0, 0.596 + j * 0.109), (0.029, 0.327, 0.059), gunmetal, 0.008)
        with at((-0.16, 0, 1.257), axes(X)):
            turned(
                O,
                [
                    (0.273, -0.274),
                    (0.286, -0.23),
                    (0.286, 0.206),
                    (0.249, 0.274),
                    (0.084, 0.274),
                    (0.084, -0.274),
                ],
                gunmetal,
                18,
                closed=True,
            )
        with at((0.249, 0, 1.257)):
            key = "Boom_E" if s == 1 else "Boom_W"
            with part(key):
                cyl((-0.187, 0, 0), 0.073, 0.579, stainless, X)
                cyl(O, 0.204, 0.196, saffron_line, X, n=14)
                with at(rot=(-1.449, 0, 0)):
                    box((0, -1.603, 0), (0.147, 3.976, 0.173), chalk_line, 0.019)
                    box((0, 0.386, 0), (0.207, 0.577, 0.332), gunmetal, 0.042)
                    for y in row(6, 0.614):
                        box((0, y - 1.91, 0), (0.159, 0.297, 0.19), red_paint, 0.011)
                    for y in (-1.487, -3.417):
                        disk((0.082, y, 0), 0.068, 0.035, "Lff4730", X, n=10)
            motion(key, "x", [0, 83] if s == 1 else [-83, 0])
        with at((0.823, 0.198, 0), (0, 0, P * 0.5)):
            cyl((0, 0, 1.755), 0.086, 3.232, stainless)
            cyl((0, 0, 0.417), 0.14, 0.54, gunmetal)
            box((0, -0.028, 2.192), (1.021, 0.124, 0.13), gunmetal, 0.01)
            disk((0, -0.071, 3.143), 0.067, 0.271, stainless, n=8)
            for t in sides:
                x = t * 0.39
                disk((x, -0.127, 2.192), 0.323, 0.16, ink, n=16)
                disk((x, -0.224, 2.192), 0.233, 0.129, oxblood, n=18)
                disk((x, -0.294, 2.192), 0.178, 0.067, "Lec371f", n=16)
                box(
                    (x, -0.311, 2.407),
                    (0.38, 0.295, 0.079),
                    gunmetal,
                    0.018,
                    rot=(0.112, 0, 0),
                )
                with at((0, -0.098 - 0.046 * t, 3.143), (0, 0.65 * t, 0)):
                    box(O, (1.492, 0.073, 0.197), chalk_line, 0.018)
                    for f in sides:
                        box((f * 0.616, 0, 0), (0.235, 0.085, 0.211), red_paint, 0.01)


def street_crossing():
    edit(
        "Let the wheels run through actual flangeways in a flush oak crossing. Set back stop bars, crossbucks and signal hoods. Linked both counterweighted booms so one control closes opposing lanes."
    )
    track(road=True)
    with at((0, 0, -0.031), rot=(0, 0, P / 2)):
        r = Run(16).path("asphalt", "Road", "RoadIn", "RoadOut")
        for a, b in ((0, 0.384), (0.616, 1)):
            r.strip(0, 6, 0, 0.361, asphalt, a, b, n=1)
            for s in sides:
                r.strip(s * 3.186, 0.378, -0.031, 0.337, basin, a, b, n=1)
                r.painted(s * 2.826, 0.097, chalk_line, a, b)
            r.painted(0, 0.111, saffron_line, a, b)
        for s in sides:
            box((1.424 * s, -4.746 * s, 0.004), (2.762, 0.261, 0.007), chalk_line)
    for a, b, n in [(-1.866, -0.797, 4), (-0.584, 0.584, 4), (0.797, 1.866, 4)]:
        step = (b - a) / n
        for j in range(n):
            x = a + (j + 0.5) * step
            box(
                (x, 0, -0.084),
                (step - 0.005, 6.452, 0.123),
                fleck("Ba97b51", 0.116),
                0.01,
            )
            for y in (-2.94, -1.42, 0.244, 1.42, 2.94):
                cyl((x, y, -0.024), 0.03, 0.019, stainless, n=6)
    for y in row(11, 0.572):
        box((0, y, -0.161), (1.142, 0.217, 0.067), creosote, 0.008)
    for s in sides:
        for y in row(11, 0.572):
            box((1.436 * s, y, -0.161), (1.252, 0.217, 0.067), creosote, 0.008)
        box((s * 0.774, 0, -0.074), (0.07, 6.447, 0.092), rubber, 0.004)
        box((s * 0.637, 0, -0.103), (0.127, 6.451, 0.094), rubber, 0.006)
        box((s * 0.555, 0, -0.033), (0.064, 6.492, 0.057), stainless, 0.005)
        boom_gate(s)
    note(
        drive_ratios={"Boom_E": {"Boom_W": -1}},
        crossing={"driver": "Boom_E", "shut": 83},
        clearance=["Boom_E", "Boom_W"],
    )


def end_bumpers():
    edit(
        "Added a timber stop beam on braced cast trestles, opposed sprung buffers at coupler height and a central red limit plate. Marked the track as a dead end and recorded the driveable distance from the entrance to the buffer face."
    )
    track(rock=True, stopped=True, limit=7.465)
    for s in sides:
        x = s * rail_pitch
        box((x, 3.184, 0.048), (0.292, 2.61, 0.166), gunmetal, 0.023)
        beam((x, 2.161, 0.044), (x, 2.297, 1.192), (0.198, 0.239), iron_blue, 0.021)
        beam((x, 4.361, 0.046), (x, 2.269, 1.049), (0.196, 0.247), iron_blue, 0.021)
        beam((x, 3.568, 0.038), (x, 2.239, 0.718), 0.097, gunmetal, 0.011)
        box((x, 2.291, 1.061), (0.393, 0.612, 0.451), red_paint, 0.032)
        disk((x, 1.926, 0.983), 0.213, 0.372, gunmetal)
        disk((x, 1.698, 0.983), 0.14, 0.33, stainless)
        for y in row(4, 0.079):
            ring((x, 1.724 + y, 0.983), 0.165, 0.032, gunmetal, Y, n=14, k=6)
        disk((x, 1.567, 0.983), 0.329, 0.152, iron_blue, b=0.032, n=16)
        disk((x, 1.508, 0.983), 0.175, 0.053, stainless, n=16)
    box((0, 2.182, 1.068), (2.786, 0.279, 0.502), "Bbc3523", 0.027)
    for x in row(6, 0.496):
        box((x, 2.033, 1.064), (0.206, 0.032, 0.415), chalk_line, 0.009, (0, 0.397, 0))
    box((0, 2.26, 1.482), (0.158, 0.159, 0.728), iron_blue, 0.017)
    disk((0, 2.161, 1.887), 0.321, 0.089, chalk_line, n=18)
    disk((0, 2.114, 1.887), 0.261, 0.036, red_paint, n=18)
    socket("Stop", (0, 1.465, 0))


def color_signal(s):
    direction = "Up" if s == 1 else "Down"
    with at((0.761 * s, 0, 7.529), rot=(0, 0, 0 if s == 1 else P)):
        box((0, 0, -0.894), (0.306, 0.323, 0.708), iron_blue, 0.014)
        flat_panel((0, 0, 0), 0.844, 2.089, 0.36, 0.392, gunmetal)
        flat_panel((0, -0.16, 0), 0.873, 2.12, 0.068, 0.421, rimwhite)
        flat_panel((0, -0.201, 0), 0.808, 2.042, 0.076, 0.389, ink)
        for j, (aspect, c) in enumerate(
            [("Go", "A40d497"), ("Caution", "Lffb931"), ("Halt", "Lff3430")]
        ):
            with at((0, -0.247, 0.621 * j - 0.621)):
                disk(O, 0.26, 0.123, gunmetal, n=20)
                k = direction + "_" + aspect
                with part(k):
                    ell((0, -0.08, 0), (0.207, 0.089, 0.207), c, n=16, m=8)
                # arched sheet hoods, open at the bottom
                profile = [
                    (0.268 * cos(a * P / 16), 0.268 * sin(a * P / 16))
                    for a in range(-1, 18)
                ]
                profile += [
                    (0.236 * cos(a * P / 16), 0.236 * sin(a * P / 16))
                    for a in range(17, -2, -1)
                ]
                poly(profile, 0.19, 0.396, iron_blue, F)
        for h in (-0.611, 0.611):
            box((0, 0.14, h), (0.421, 0.25, 0.111), stainless, 0.01)
        box((0, 0.224, 0), (0.12, 0.119, 1.693), stainless, 0.013)


def signal_box():
    edit(
        "Built a double-faced lattice signal bridge with ladder stiles, a guarded catwalk and arched weather hoods. Split both sets of signal lenses into individually addressable meshes for changing the aspect from Godot."
    )
    track()
    for s in sides:
        x = 2.802 * s
        box((x, 0, -0.093), (0.955, 1.131, 0.883), basin, 0.069)
        for y in (-0.311, 0.311):
            box((x, y, 3.18), (0.238, 0.163, 5.873), iron_blue, 0.021)
            beam((x, y, 4.25), (s * 1.718, y, 5.848), 0.177, riveted, 0.018)
            box((x, y, 0.361), (0.501, 0.431, 0.117), gunmetal, 0.018)
        for j in range(7):
            w = (-1) ** j * 0.307
            beam(
                (x, w, 0.411 + j * 0.744),
                (x, -w, 1.156 + j * 0.744),
                0.099,
                stainless,
                0.008,
            )
        color_signal(s)
    for y in (-0.327, 0.327):
        for h in (5.641, 6.275):
            box((0, y, h), (6.11, 0.169, 0.157), iron_blue, 0.017)
        for j in range(12):
            h = (-1) ** j * 0.318
            beam(
                (-2.833 + j * 0.472, y, 5.961 - h),
                (-2.833 + (j + 1) * 0.472, y, 5.961 + h),
                0.096,
                riveted,
                0.009,
            )
        for x in row(6, 1.144):
            bolt((x, y * 1.224, 5.634), 0.048, F if y < 0 else Y, brass)
    box((0, 0, 6.383), (6.572, 1.252, 0.137), gunmetal, 0.013)
    for s in sides:
        x = 2.173 * s
        for u in row(3, 0.797):
            cyl((x + u, 0.557 * s, 6.883), 0.036, 0.986, saffron_line, n=8)
        for h in (6.861, 7.37):
            stick(
                (x - 0.811, 0.557 * s, h),
                (x + 0.811, 0.557 * s, h),
                0.042,
                saffron_line,
            )
    for t in sides:
        cyl((3.321, 0.288 * t, 3.637), 0.049, 7.271, iron_blue)
    for z in row(20, 0.346):
        cyl((3.319, 0, 3.589 + z), 0.037, 0.658, saffron_line, Y, n=8)
    for z in (0.247, 3.361, 5.724):
        for t in sides:
            box((3.075, 0.288 * t, z), (0.587, 0.088, 0.112), stainless, 0.009)
    note(signals={"Up": "Go", "Down": "Halt"})


def platform_bench(y):
    with at((5.443, y, 0.965)):
        for s in sides:
            with at((0, s * 0.856, 0)):
                for t in sides:
                    beam(
                        (t * 0.262, 0, 0), (t * 0.19, 0, 0.44), 0.081, iron_blue, 0.011
                    )
                box((0, 0, 0.393), (0.722, 0.106, 0.084), iron_blue, 0.014)
                beam((0.212, 0, 0.361), (0.344, 0, 0.996), 0.078, iron_blue, 0.009)
        for j in range(4):
            box(
                (j * 0.152 - 0.251, 0, 0.447),
                (0.139, 2.427, 0.076),
                fleck("Bbf7a42"),
                0.016,
            )
        for j in range(2):
            box(
                (0.226 + 0.047 * j, 0, 0.71 + 0.184 * j),
                (0.061, 2.434, 0.154),
                fleck("Bc07943"),
                0.017,
                (0, 0.21, 0),
            )


def station_platform():
    edit(
        "Built a tiled riverside stop with turned columns, a folded copper canopy, a clock and slatted benches. Moved passenger access into a continuous clear lane beside the safety line. Cut the station names into separate replaceable signs."
    )
    track(16)
    box((4.237, 0, 0.111), (4.622, 16, 1.364), shadowstone, 0.034)
    for j, y in enumerate(row(16, 1)):
        box((4.276, y, 0.876), (4.466, 0.993, 0.178), fleck("Nc9b79e"), 0.009)
        box((2.046, y, 0.809), (0.374, 0.989, 0.313), fleck(kerbstone), 0.027)
        if j % 2 == 1:
            box((1.917, y - 0.499, 0.171), (0.147, 0.316, 0.996), limestone, 0.027)
            box((1.902, y - 0.499, 0.598), (0.242, 0.447, 0.166), kerbstone, 0.029)
    box((2.417, 0, 0.966), (0.136, 15.997, 0.014), saffron_line, 0.004)
    for y in row(40, 0.398):
        box((2.065, y, 0.969), (0.214, 0.268, 0.025), rimwhite, 0.009)
    bluegreen = "206464"
    greenlight = "3d8c84"
    for j, y in enumerate(row(4, 4.371)):
        with at((4.457, y, 0.951)):
            turned(
                O,
                [
                    (0.264, 0),
                    (0.27, 0.143),
                    (0.204, 0.211),
                    (0.157, 0.63),
                    (0.196, 0.681),
                    (0.169, 0.756),
                    (0.119, 0.787),
                    (0.088, 2.831),
                    (0.18, 2.956),
                    (0.192, 3.061),
                    (0.143, 3.132),
                    (0.161, 3.354),
                ],
                bluegreen,
                12,
            )
            for h in (0.716, 3.001):
                ring((0, 0, h), 0.18, 0.034, saffron_line, n=12, k=5)
            for s in sides:
                beam((0, 0, 2.503), (s * 1.427, 0, 3.344), 0.109, bluegreen, 0.012)
                ring((s * 0.742, 0, 3.145), 0.195, 0.036, greenlight, F, n=14, k=6)
                beam((0, 0, 3.381), (s * 2.206, 0, 3.207), 0.137, bluegreen, 0.011)
            if j in (0, 3):
                with at((-0.821, 0, 2.14), rot=(0, 0, P if j == 3 else 0)):
                    box((0, 0, 0.379), (1.887, 0.109, 0.112), bluegreen, 0.017)
                    clockface(O, 0.443, rimwhite)
                    disk((0, 0.063, 0), 0.394, 0.092, bluegreen, n=20)
            else:
                sconce((-0.92, 0, 2.911))
                box((-0.927, 0, 3.069), (0.788, 0.247, 0.142), "Lffd595", 0.019)
    for s in sides:
        with at((4.457, 0, 4.738), rot=(0, 0.203 * s, 0)):
            box((1.129 * s, 0, 0), (2.311, 14.936, 0.146), greenlight, 0.031)
            for y in row(22, 0.692):
                box((s * 1.137, y, 0.081), (2.274, 0.048, 0.059), bluegreen, 0.009)
        box((4.457 + 2.213 * s, 0, 4.214), (0.139, 15.001, 0.221), bluegreen, 0.013)
        box((4.457 + 2.211 * s, 0, 4.17), (0.164, 15.012, 0.067), rimwhite, 0.012)
    cyl((4.457, 0, 4.783), 0.128, 14.966, bluegreen, Y, n=12)
    for s in sides:
        with at((4.457, s * 7.448, 4.215), rot=(0, 0, P if s > 0 else 0)):
            poly(
                [
                    (-2.195, -0.066),
                    (2.195, -0.066),
                    (2.195, 0.026),
                    (0, 0.479),
                    (-2.195, 0.026),
                ],
                0,
                0.133,
                bluegreen,
                F,
            )
            flat_panel((0, -0.063, -0.163), 2.835, 0.52, 0.122, 0.099, iron_blue)
            enamel(
                (0, -0.133, -0.163),
                "RIVERTON",
                0.288,
                rimwhite,
                0.032,
                width=2.37,
                name="Station_" + ("A" if s > 0 else "B"),
            )
        platform_bench(4.4 * s)
        with at((6.36, 0, 1.458)):
            box((0, s * 3.974, 0), (0.089, 7.929, 0.076), bluegreen, 0.011)
            box((0, s * 3.974, 0.451), (0.117, 7.929, 0.106), bluegreen, 0.019)
            for y in range(8):
                box(
                    (0, s * (y + 0.293), -0.012),
                    (0.093, 0.094, 1.056),
                    bluegreen,
                    0.015,
                )
    platform_bench(0)
    socket("Passengers", (2.883, 0, 0.965))
    note(footway={"width": 1.47, "length": 15.947, "offset": [3.294, 0.965, 0]})


def rock_bore():
    edit(
        "Rebuilt the sealed rail tunnel as a through-vault high enough for the brake van. Set twin redbrick arch rings over dressed imposts, cut soot into the lining and added paired stepped wing walls under a grass cap."
    )
    track(rock=True)
    h = 3.461
    rad = 2.402
    c = "N9f5844"
    with at((0, 1.61, 0)):
        contour = [
            (-3.938, -0.445),
            (-3.938, 7.168),
            (3.938, 7.168),
            (3.938, -0.445),
            (rad, -0.445),
        ]
        contour.extend(
            (rad * cos(a * P / 26), h + rad * sin(a * P / 26)) for a in range(27)
        )
        contour.append((-rad, -0.445))
        poly(contour, 0, 5.064, "N774738", F)
        for q in sides:
            with at((0, 2.514 * q, 0), rot=(0, 0, P if q > 0 else 0)):
                for i in range(10):
                    for s in sides:
                        box(
                            (s * 3.199, 0.017, 0.35 * i + 0.177),
                            (1.467, 0.118, 0.34),
                            fleck(c, 0.142),
                            0.008,
                        )
                keystones(rad - 0.029, h, 0.453, 0.48, limestone, 21)
                keystones(rad + 0.426, h, 0.294, 0.291, c, 27)
                for s in sides:
                    x = s * 2.609
                    box((x, 0, 0.194), (0.69, 0.62, 0.839), riverstone, 0.026)
                    for j in range(6):
                        box(
                            (x, 0, j * 0.465 + 0.826),
                            (0.487 if j % 2 else 0.61, 0.461, 0.457),
                            fleck(limestone),
                            0.012,
                        )
                    box((x, 0, h - 0.052), (0.66, 0.582, 0.293), limestone, 0.022)
                    with at((s * 3.449, -0.015, 0), (0, 0, 0.342 * s)):
                        for j in range(3):
                            top = 4.206 - j * 1.19
                            box(
                                (0, -j * 0.59, top * 0.5 - 0.192),
                                (0.727, 0.639, top + 0.324),
                                fleck(c),
                                0.019,
                            )
                            box(
                                (0, -j * 0.59, top),
                                (0.873, 0.681, 0.191),
                                limestone,
                                0.024,
                            )
                    box(
                        (s * 3.447, -0.01, 5.629),
                        (0.742, 0.362, 3.006),
                        fleck(c),
                        0.022,
                    )
                    for z in [4.464, 6.766]:
                        box(
                            (s * 3.448, -0.086, z),
                            (0.776, 0.397, 0.244),
                            limestone,
                            0.013,
                        )
                    box(
                        (s * 2.669, -0.279, 1.932),
                        (0.289, 0.132, 0.474),
                        gunmetal,
                        0.013,
                    )
                    for z in (1.827, 2.019):
                        box(
                            (s * 2.669, -0.361, z),
                            (0.221, 0.062, 0.072),
                            reflector,
                            0.01,
                        )
                box((0, 0, 7.071), (8.23, 0.711, 0.261), limestone, 0.022)
                flat_panel((0, -0.16, 6.559), 2.683, 0.564, 0.289, 0.081, iron_blue)
                enamel(
                    (0, -0.317, 6.558),
                    "CINDER",
                    0.336,
                    rimwhite,
                    0.043,
                    width=2.144,
                    name=None,
                )
        for i in range(3):
            y = (i - 1) * 1.489
            arc((0, y, h), rad, 0.139, "N563f39", axis=F, n=25, k=6)
            for s in sides:
                box((s * rad, y, 1.64), (0.247, 0.294, 3.81), "N604233", 0.013)
                if i == 1:
                    box((s * 2.293, 0, 0.389), (0.167, 4.983, 0.178), gunmetal, 0.016)
        # A continuous slumped bank runs into the cutting behind the portal.
        field = Run(4.731, sections=12)

        def shoulder(x, y):
            return 7.062 + (
                0.37
                + 0.781 * cos(x * 0.377)
                + 0.241 * sin(1.527 * x + 0.345 * y)
                + 0.08 * cos(3.353 * y + x)
            ) * (1 - (y / 2.486) ** 4)

        def turfline(t):
            return [(x, shoulder(x, 4.731 * (t - 0.5))) for x in row(17, 0.461)]

        field.ribbon(
            turfline,
            "S8da942",
            shade=lambda t, x, z, i, j: fleck(
                "91a647" if z < 7.581 else "9fb751", 0.097
            ),
        )
        for t in (0, 1):
            z = 4.731 * (t - 0.5)
            with at((0, z, 0)):
                poly(
                    [(-3.689, 6.963), (3.689, 6.963)] + turfline(t)[::-1],
                    0,
                    0.046,
                    darkbank,
                    F,
                )
        for s in sides:
            field.ribbon(
                lambda t: [
                    (s * 3.688, 7.004),
                    (s * 3.688, shoulder(s * 3.688, 4.731 * (t - 0.5))),
                ],
                "S846b47",
                reverse=s == 1,
            )
            for q in [-1.395, 0.127, 1.672]:
                box((s * 3.932, q, 3.114), (0.264, 0.621, 7.166), fleck(c), 0.022)
                box((s * 3.952, q, 6.746), (0.399, 0.77, 0.217), limestone, 0.023)
            for h in [0.468, 5.07]:
                box((s * 3.966, 0, h), (0.249, 4.891, 0.197), riverstone, 0.019)
            for j in range(13):
                x, y = rng().uniform(1.025, 3.42) * s, rng().uniform(-1.9, 1.894)
                z = shoulder(x, y) - 0.092
                with at((x, y, z)):
                    if j % 3:
                        verge_grass(O, 1.36, summer, j % 5 == 1)
                    else:
                        soft_rock((0, 0, -0.064), (0.669, 0.46, 0.468), fleck("888572"))
        lamp_bar((0, 0, 5.551))


def weigh_house():
    edit(
        "Inset a flanged weighbridge into a cast pit. Built paired service plates with lifting slots and a hooded dial, separate needle and zero marker. Added a reference socket for centring a rail wagon over the scale."
    )
    track(rock=False, finish="B694231")
    socket("Measure")
    box((0, 0, -0.421), (4.536, 10.766, 0.464), shadowstone, 0.026)
    for s in sides:
        p = s * 1.939
        box((p, 0, -0.172), (0.761, 10.684, 0.277), gunmetal, 0.015)
        box((p + s * 0.322, 0, 0.063), (0.117, 10.682, 0.243), saffron_line, 0.013)
        for y in row(12, 0.866):
            with at((p - 0.072 * s, y, -0.006)):
                box(O, (0.633, 0.858, 0.077), stainless, 0.012)
                for q in sides:
                    with at((0.202 * q, 0.243 * q, 0)):
                        box((0, 0, 0.038), (0.064, 0.184, 0.026), ink, 0.01)
                        box((0, 0, 0.049), (0.089, 0.031, 0.018), gunmetal, 0.006)
                box((s * 0.415, 0, 0.176), (0.129, 0.426, 0.044), ink, 0.007)
        for j in range(4):
            with at((p, (-1.5 + j) * 2.812, -0.126)):
                box((0, 0, 0), (0.837, 0.279, 0.248), iron_blue, 0.015)
                for x in [-0.21, -0.088]:
                    bolt((x, 0, 0.164), 0.036, Z)
    with at((3.02, 1.117, 0)):
        box((0, 0, -0.22), (1.668, 1.666, 0.733), kerbstone, 0.057)
        turned(
            O,
            [
                (0.329, 0.116),
                (0.317, 0.276),
                (0.283, 0.308),
                (0.2, 0.374),
                (0.187, 1.183),
                (0.262, 1.297),
            ],
            "286966",
            16,
        )
        with at((0, -0.051, 1.67)):
            disk(O, 0.696, 0.456, "286966", Y, 0.048, n=32)
            disk((0, -0.222, 0), 0.61, 0.087, rimwhite, Y, n=32)
            ring((0, -0.232, 0), 0.623, 0.068, brass, Y, n=32, k=8)
            for j in range(25):
                a = (j - 12) * P / 16
                with at(rot=(0, a, 0)):
                    box(
                        (0, -0.27, 0.484),
                        (
                            0.034 if not j % 4 else 0.018,
                            0.016,
                            0.141 if not j % 4 else 0.073,
                        ),
                        ink if j < 20 else red_paint,
                        0.003,
                    )
            enamel(
                (0, -0.27, -0.24),
                "TONS",
                0.106,
                gunmetal,
                0.018,
                width=0.411,
                name=None,
            )
            with part("Pointer", (0, -0.307, 0)), at((0, -0.307, 0), (0, -2.35619, 0)):
                poly(
                    [
                        (-0.027, -0.166),
                        (0.027, -0.166),
                        (0.012, 0.511),
                        (-0.012, 0.511),
                    ],
                    0,
                    0.023,
                    red_paint,
                    F,
                )
                disk(O, 0.067, 0.079, brass, Y, n=12)
            motion("Pointer", "z", [-270, 0])
            note(clearance=["Pointer"])
            box(
                (0, -0.014, 0.681),
                (1.191, 0.827, 0.109),
                iron_blue,
                0.023,
                (0.049, 0, 0),
            )
            box((0, 0.197, 0), (0.438, 0.213, 0.819), gunmetal, 0.023)
