"""Drop-on bodies for the garage rails. Parent load sockets to moving surfaces."""

from refit import *


def floorboards(w, l, z, k=8, c=honey, thickness=0.061):
    step = w / k
    for j, x in enumerate(row(k, step)):
        hue = tone(c, (1, 0.908, 1.06, 0.934, 1.019, 0.897, 1.041)[j % 7])
        box(
            (x, 0, z - thickness * 0.5), (step - 0.007, l, thickness), board(hue), 0.008
        )
        for t in sides:
            y = t * (l * 0.5 - 0.102)
            cyl((x, y, z - 0.001), 0.015, 0.005, gun, n=7, b=0.0008)
        if j % 3 != 2:
            # Routed grain and the little split near alternate end caps.
            t = -1 if j % 2 else 1
            y = t * (l * 0.5 - 0.173 - 0.034 * j)
            for k in (-1, 1):
                tube(
                    [
                        (x + 0.047, y + 0.093, z - 0.002),
                        (x + 0.045 + k * 0.013, y + 0.029, z - 0.001),
                        (x + 0.049 + k * 0.012, y - 0.033, z - 0.001),
                        (x + 0.046, y - 0.073, z - 0.002),
                    ],
                    0.0024,
                    tone(hue, 0.72),
                    n=4,
                )


def tie_loop(s, y, x, h, c=steel, label=""):
    with at((s * x, y, h), (0, 0, pi if s < 0 else 0)):
        box(O, (0.035, 0.152, 0.063), gun, 0.01)
        for v in (-0.06, 0.06):
            bolt((0.02, v, 0), 0.011, X)
        tube(
            [
                (0.017, -0.042, 0),
                (0.06, -0.045, 0.003),
                (0.071, -0.026, 0.002),
                (0.071, 0.026, 0.002),
                (0.06, 0.046, 0),
                (0.017, 0.041, 0),
            ],
            0.011,
            c,
            n=7,
        )
        if label:
            socket(label, (0.065, 0, 0))


def rails(w, l, style=gun, h=0.121, eye=True):
    for s in sides:
        # Primary longitudinal shoes go on the frame rails 860 mm apart.
        box((0.43 * s, 0, h * 0.5), (0.137, l - 0.033, h), iron, 0.014)
        box(
            ((w / 2 - 0.041) * s, 0, h * 0.5 + 0.01), (0.079, l, h - 0.02), style, 0.012
        )
        for t in sides:
            box(
                (s * 0.43, (l * 0.5 - 0.013) * t, h * 0.5),
                (0.105, 0.014, h - 0.031),
                ink,
                0.004,
            )
            if eye:
                tie_loop(
                    s,
                    t * l * 0.319,
                    w / 2,
                    h * 0.5 + 0.011,
                    steel,
                    "Tie_" + ("L" if s < 0 else "R") + ("F" if t < 0 else "B"),
                )
            x = s * (w / 2 - 0.018)
            box(
                (x, t * (l * 0.5 - 0.081), h * 0.54),
                (0.061, 0.159, h - 0.043),
                steel,
                0.007,
            )
            studs(
                (x + 0.034 * s, t * (l * 0.5 - 0.113), h * 0.54),
                (x + 0.034 * s, t * (l * 0.5 - 0.042), h * 0.54),
                2,
                0.012,
                X,
                gun,
            )
    for y in row(5, (l - 0.176) / 4):
        box((0, y, h - 0.036), (w - 0.066, 0.093, 0.072), gun, 0.012)


def pad(w, l, z, y=0, h=None):
    p = (0, y, z)
    socket("Load", p)
    socket("Deck", p)
    note(deck_m=[round(w, 4), round(l, 4)])
    if h:
        note(bay_height_m=round(h, 4))


def catches(s, x, y, z, handle=gold):
    with at((s * x, y, z), (0, 0, 0 if s > 0 else pi)):
        box(O, (0.036, 0.112, 0.205), gun, 0.015)
        for v in (-0.073, 0.072):
            bolt((0.021, 0, v), 0.012, X, steel)
        box((0.036, 0, 0.036), (0.044, 0.124, 0.038), steel)
        beam((0.044, 0, 0.028), (0.079, 0, -0.079), (0.028, 0.047), handle, 0.011)


def ribbed_gate(w, y, z, h, c, ribs=4):
    flat_panel((0, y, z + h * 0.5), w, h, 0.067, 0.039, c)
    for x in row(ribs, (w - 0.286) / (ribs - 1)):
        flat_panel(
            (x, y - 0.04, z + h * 0.5), 0.101, h - 0.128, 0.035, 0.037, tone(c, 0.856)
        )
        flat_panel(
            (x, y + 0.04, z + h * 0.5), 0.098, h - 0.115, 0.038, 0.036, tone(c, 1.11)
        )
    for v in (z + 0.023, z + h - 0.019):
        box((0, y, v), (w + 0.012, 0.108, 0.044), tone(c, 0.801), 0.011)


def drop_side(w, l):
    m, n = w / 2, l / 2
    c = "5f9ec6"
    box((0, 0, 0.157), (w, l, 0.072), c, 0.019)
    floorboards(w - 0.102, l - 0.127, 0.231, 8, "bd8450", 0.043)
    ribbed_gate(w, -n + 0.051, 0.196, 0.718, c, 5)
    for s in sides:
        x = s * (m + 0.016)
        pivot = (x, 0, 0.239)
        y = 0.06
        key = "Wall_" + ("A" if s < 0 else "B")
        with part(key, pivot):
            with at((x, y, 0.249), (0, 0, s * pi * 0.5)):
                ribbed_gate(l - 0.206, 0, 0.026, 0.436, c, 6)
                for a in (-0.281, 0.28):
                    u = a * (l - 0.206)
                    cyl((u, 0, -0.01), 0.033, 0.216, steel, X, n=12)
                    box((u, 0.011, 0.069), (0.148, 0.071, 0.123), gun, 0.008)
                    for t in sides:
                        bolt((u + t * 0.048, 0.053, 0.097), 0.012, Y, steel)
            catches(s, m + 0.067, 0.612, 0.564)
            socket("Handle_" + key, (s * (m + 0.126), 0.612, 0.559))
        # Axis is outside the deck edge to avoid the sill.
        motion(key, "z", [-90, 0] if s > 0 else [0, 90])
        for a in (-0.281, 0.28):
            for t in sides:
                yy = 0.06 + s * (a * (l - 0.206) + t * 0.146)
                cyl((x, yy, 0.239), 0.032, 0.056, gun, Y, n=12)
                box((x - s * 0.012, yy, 0.191), (0.049, 0.056, 0.103), iron, 0.009)
    pad(w - 0.135, l - 0.19, 0.231, 0.04)
    note(clearance=["Wall_A", "Wall_B"])
    edit(
        "Moved the hinges beyond the blue sill, braced the headboard and attached the catches to independently folding corrugated sides"
    )


def orchard(w, l):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.194, 7, oak, 0.077)
    for s in sides:
        x = s * (m - 0.069)
        for y in row(3, n - 0.041):
            box((x, y, 0.482), (0.067, 0.076, 0.596), red, 0.014)
            box((x, y, 0.768), (0.082, 0.089, 0.048), steel)
            box((x, y, 0.244), (0.094, 0.139, 0.202), gun)
        for j, z in enumerate((0.293, 0.498, 0.692)):
            box(
                (s * (m - 0.013), 0, z),
                (0.056, l, 0.136),
                board([oak, wood, honey][j]),
                0.012,
            )
            for y in row(3, n - 0.041):
                bolt((s * (m + 0.018), y, z), 0.017, X, iron)
            if s > 0:
                box((0, -n - 0.027, z), (w, 0.059, 0.14), board([honey, oak, wood][j]))
        beam(
            (s * (m + 0.024), -n + 0.084, 0.253),
            (s * (m + 0.024), n - 0.089, 0.734),
            (0.027, 0.063),
            pine,
            0.009,
        )
        catches(s, m + 0.033, n - 0.036, 0.643)
        # Hand-painted fruit on a compact side label.
        with at(
            (s * (m + 0.07), -0.025, 0.511), SIDE @ mat((0, pi if s < 0 else 0, 0))
        ):
            flat_panel(O, 0.401, 0.309, 0.031, 0.036, "285345", Z)
            gasket((0, 0, 0.014), 0.354, 0.262, 0.031, 0.006, cream, Z, n=3, k=5)
            for j in [-1, 1]:
                ell(
                    (j * 0.037, -0.019, 0.02),
                    (0.059, 0.072, 0.016),
                    red,
                    (0, 0, -0.18 * j),
                    n=9,
                )
            stick((0, 0.019, 0.027), (0.017, 0.094, 0.028), 0.009, sand)
            ell((-0.023, 0.076, 0.026), (0.046, 0.022, 0.014), lime, (0, 0, -0.34), n=8)
    with part("Gate", (0, n + 0.074, 0.23)):
        for j, z in enumerate((0.293, 0.498, 0.692)):
            box(
                (0, n + 0.098, z),
                (w - 0.048, 0.059, 0.135),
                board([oak, honey, wood][j]),
                0.012,
            )
        for t in sides:
            x = t * (m - 0.199)
            box((x, n + 0.137, 0.473), (0.079, 0.029, 0.573), pine)
            cyl((x, n + 0.074, 0.23), 0.047, 0.169, gun, X, n=12)
            for z in (0.293, 0.498, 0.692):
                bolt((x, n + 0.153, z), 0.014, Y, steel)
    for t in sides:
        x = t * (m - 0.199)
        for s in sides:
            box((x + s * 0.121, n - 0.004, 0.157), (0.045, 0.125, 0.113), gun, 0.013)
            cyl((x + s * 0.121, n + 0.026, 0.173), 0.031, 0.047, steel, X, n=10)
    motion("Gate", "x", [-98, 0])
    pad(w - 0.263, l - 0.234, 0.194)
    note(clearance=["Gate"])
    edit(
        "Hinged the rear slats and replaced the plain red posts with steel shoes, tension braces, painted apple signs and dark nail heads"
    )


def tip_tray(w, l):
    y = l * 0.5
    pin = 0.207
    z = pin + 0.136
    m = w * 0.5
    with part("Tilt", (0, y - 0.061, pin)):
        box((0, 0, z + 0.067), (w, l, 0.128), "d89023", 0.024)
        box((0, 0, z + 0.134), (w - 0.111, l - 0.093, 0.037), gun, 0.013)
        for s in sides:
            with at(((m - 0.063) * s, 0, z + 0.131), (0, 0.139 * s, 0)):
                box((0, 0, 0.379), (0.099, l, 0.784), gold, 0.022)
                for u in row(5, (l - 0.188) / 4):
                    box((s * 0.063, u, 0.389), (0.095, 0.118, 0.754), "cb661c", 0.019)
                box((0, 0, 0.761), (0.181, l, 0.078), orange, 0.018)
            cyl((s * 0.584, y - 0.061, pin), 0.058, 0.267, steel, X, n=12)
            box((s * 0.584, y - 0.061, pin + 0.083), (0.187, 0.128, 0.156), iron)
            box((s * 0.584, -0.123, z - 0.031), (0.141, l - 0.406, 0.121), gun)
        ribbed_gate(w, -y + 0.017, z + 0.117, 0.852, gold, 6)
        with part("Gate", (0, y + 0.049, z + 0.863)):
            ribbed_gate(w - 0.147, y + 0.049, z + 0.157, 0.699, orange, 5)
            for x in (-0.661, 0.661):
                cyl((x, y + 0.049, z + 0.863), 0.056, 0.22, steel, X)
        motion("Gate", "x", [0, 83])
        pad(w - 0.257, l - 0.149, z + 0.152)
        socket("Piston", (0, -y + 0.544, z + 0.019))
    for s in sides:
        for u in (-0.771, -0.036, 0.622):
            beam((s * 0.43, u, 0.097), (s * 0.548, u, 0.213), (0.097, 0.107), iron)
            box((s * 0.568, u, 0.226), (0.109, 0.14, 0.046), rubber)
        for k in (-1, 1):
            x = s * 0.584 + k * 0.178
            box((x, y - 0.062, 0.132), (0.071, 0.142, 0.154), iron)
            cyl((x, y - 0.061, pin), 0.061, 0.057, gun, X, n=12)
    # Twin-sleeve ram is stretched in the preview between a fixed shoe and the tray.
    with part("LiftRam", (0, -y + 0.544, 0.051)):
        cyl((0, -y + 0.544, 0.208), 0.051, 0.307, steel, n=12)
        cyl((0, -y + 0.544, 0.136), 0.069, 0.165, red, n=12)
    motion("Tilt", "x", [-44, 0])
    note(
        clearance=["Tilt"],
        tethers=[dict(part="LiftRam", end="Piston", length=z + 0.019 - 0.051)],
    )
    edit(
        "Separated the entire tipping skip and its top-hung gate, added orange flanges and a lifting ram that follows the underside during travel"
    )


def tall_stakes(w, l):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.191, 9, "b77d54", 0.076)
    for s in sides:
        x = s * (m - 0.063)
        for j, y in enumerate(row(5, (l - 0.184) / 4)):
            z = 1.501 - 0.079 * (j % 2)
            box((x, y, z * 0.5 + 0.096), (0.08, 0.093, z - 0.133), pine)
            box((x, y, z + 0.012), (0.082, 0.095, 0.041), gold)
            box((x, y, 0.299), (0.118, 0.146, 0.317), steel, 0.018)
            for h in (0.221, 0.377):
                bolt((s * (m + 0.008), y, h), 0.019, X, gun)
            socket("Post_" + ("L" if s < 0 else "R") + str(j), (x, y, z + 0.033))
        for k in sides:
            yy = k * (n - 0.079)
            beam(
                (s * (m - 0.003), yy, 1.389),
                (s * (m - 0.003), -0.009, 0.313),
                (0.06, 0.018),
                orange,
                0.005,
            )
            ring((x, yy, 1.386), 0.065, 0.013, gun, X, 12, 6)
        for z in (0.463, 0.806):
            box((x, 0, z), (0.058, l - 0.099, 0.075), "47775b")
        box((0, s * (n - 0.081), 0.24), (w - 0.087, 0.094, 0.124), gun)
    pad(w - 0.285, l - 0.282, 0.191)
    edit(
        "Cut a stepped line of timber stakes with pegged shoes, visible tie points and paired V braces over a real plank deck"
    )


def low_floor(i, w, l):
    m, n = w * 0.5, l * 0.5
    if i == 0:
        floorboards(w - 0.023, l, 0.194, 8, "d69b60", 0.074)
        for s in sides:
            for t in sides:
                box(
                    (t * (m - 0.052), s * (n - 0.039), 0.149),
                    (0.102, 0.083, 0.085),
                    steel,
                    0.009,
                )
                bolt((t * (m - 0.056), s * (n - 0.046), 0.186), 0.021, Z, iron)
            box((0, s * n, 0.143), (w + 0.033, 0.04, 0.098), gun, 0.012)
            box((s * m, 0, 0.144), (0.044, l, 0.094), iron, 0.009)
            for y in row(3, l * 0.297):
                box((s * (m + 0.012), y, 0.156), (0.024, 0.131, 0.039), gold, 0.008)
        pad(w - 0.093, l - 0.159, 0.194)
        edit(
            "Inset pine planks with countersunk pegs, staggered grain, capped corners, wear rails and four functional deck eyes"
        )
    elif i == 1:
        flat_panel((0, 0, 0.142), w, l, 0.051, 0.065, gun, Z)
        flat_panel((0, 0, 0.171), w - 0.032, l - 0.052, 0.029, 0.064, steel, Z)
        for x in row(14, (w - 0.328) / 13):
            box((x, 0, 0.189), (0.082, l - 0.223, 0.012), chrome, 0.005)
        for s in sides:
            for t in sides:
                p = (s * (m - 0.088), t * (n - 0.105), 0.189)
                disk(p, 0.071, 0.007, iron, Z, n=12)
                with at(p):
                    tube(
                        [
                            (-0.041, -0.034, 0.008),
                            (-0.043, 0.025, 0.008),
                            (0, 0.043, 0.008),
                            (0.043, 0.025, 0.008),
                            (0.041, -0.034, 0.008),
                            (-0.041, -0.034, 0.008),
                        ],
                        0.009,
                        steel,
                        n=7,
                    )
                    cyl((0, -0.034, 0.01), 0.014, 0.052, gun, X, n=10)
                    socket("Recess" + str(s + 1) + str(t + 1), (0, 0, 0.011))
                box((s * (m - 0.036), t * 0.405, 0.196), (0.064, 0.546, 0.022), rubber)
            studs(
                (s * (m - 0.116), -0.691, 0.186),
                (s * (m - 0.116), 0.691, 0.186),
                6,
                0.012,
                Z,
                gun,
            )
        pad(w - 0.255, l - 0.225, 0.195)
        edit(
            "Pressed longitudinal antislip flutes, four recessed D rings and a rolled tray on darker side rub strips"
        )
    elif i == 2:
        drop_side(w, l)
    elif i == 3:
        orchard(w, l)
    elif i == 4:
        tip_tray(w, l)
    elif i == 5:
        tall_stakes(w, l)


def make_bed(i):
    w = [
        1.73,
        1.846,
        1.746,
        1.61,
        2.05,
        1.917,
        1.744,
        2.211,
        1.695,
        1.788,
        1.716,
        1.798,
        1.696,
        2.081,
        1.834,
    ][i]
    l = [
        1.76,
        2.1,
        1.879,
        1.64,
        2.548,
        2.796,
        2.091,
        2.672,
        1.707,
        2.197,
        1.866,
        2.105,
        1.92,
        3.4,
        1.911,
    ][i]
    socket("Chassis")
    note(rail_span=0.86, ground=0, base_length=l)
    rails(
        w,
        l,
        style=[
            gun,
            iron,
            "517892",
            pine,
            gun,
            pine,
            teal,
            gun,
            orange,
            cherry,
            gun,
            teal,
            wine,
            gun,
            iron,
        ][i],
    )
    if i < 6:
        low_floor(i, w, l)
    else:
        high_floor(i, w, l)


def glass_stand(w, l):
    m = w * 0.5
    box((0, 0, 0.153), (w, l, 0.066), teal, 0.017)
    for t in sides:
        y = t * l * 0.361
        for s in sides:
            x = 0.581 * s
            beam((x, y, 0.171), (0, y, 1.653), (0.102, 0.091), teal, 0.014)
            beam((x, y, 0.191), (s * 0.18, y, 0.681), (0.077, 0.066), gun, 0.014)
            for h in (0.279, 1.141):
                bolt((x * (1 - (h - 0.187) / 1.482), y + t * 0.055, h), 0.022, Y, steel)
        beam((-0.376, y, 0.705), (0.376, y, 0.705), 0.067, gun)
    box((0, 0, 1.626), (0.146, l - 0.084, 0.123), gun)
    for s in sides:
        with at((s * 0.604, 0, 0.231), (0, -s * 0.376, 0)):
            for h in (0.041, 0.767, 1.268):
                box((0, 0, h), (0.049, l, 0.112), rubber, 0.015)
                for t in sides:
                    box(
                        (0.041 * s, t * (l * 0.5 - 0.079), h),
                        (0.047, 0.121, 0.117),
                        tire,
                    )
            box((s * 0.126, 0, 0), (0.315, l, 0.063), iron)
            box((s * 0.136, 0, 0.038), (0.251, l, 0.022), rubber)
            for t in sides:
                y = t * l * 0.365
                box((s * 0.268, y, 0.096), (0.038, 0.118, 0.201), gold)
                bolt((s * 0.294, y, 0.091), 0.021, X, steel)
                # Compressible rubber button behind the orange pressure pad.
                cyl((s * 0.151, y, 1.071), 0.028, 0.349, steel, X, n=10)
                disk((s * 0.141, y, 1.071), 0.081, 0.038, tire, X, n=14)
                cyl((s * 0.323, y, 1.071), 0.041, 0.071, orange, X, n=9)
                stick(
                    (s * 0.325, y - 0.072, 1.071),
                    (s * 0.325, y + 0.072, 1.071),
                    0.013,
                    iron,
                    n=8,
                )
            socket("Pane_" + ("L" if s < 0 else "R"), (s * 0.093, 0, 0.049))
    socket("Load", (0, 0, 1.691))
    note(lean_deg=21.543, pane_height=1.51)
    edit(
        "Bedded the parallel glazing rails in rubber with canted shelves, stop blocks and four screw clamps. A separate socket locates glass against either face"
    )


def livestock(w, l):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.202, 10, "926041", 0.085)
    for s in sides:
        x = s * (m - 0.058)
        for y in row(4, (l - 0.129) / 3):
            box((x, y, 0.953), (0.08, 0.082, 1.559), pine)
            box((x, y, 0.276), (0.089, 0.108, 0.177), gun)
        for j, z in enumerate((0.327, 0.583, 0.872, 1.169, 1.476)):
            box(
                (x, 0, z),
                (0.074, l, 0.234 if j < 2 else 0.067),
                board(oak) if j < 2 else "4e766a",
                0.014,
            )
            for y in row(4, (l - 0.148) / 3):
                bolt((s * (m - 0.014), y, z), 0.017, X, steel)
        for y in row(11, l / 11):
            cyl((x, y, 1.152), 0.018, 0.943, gun, n=8)
        box((x, 0, 1.64), (0.105, l, 0.108), pine)
        # Field repair plate on the right kick board.
        if s > 0:
            box(
                (m - 0.011, 0.543, 0.474),
                (0.021, 0.169, 0.41),
                gun,
                0.011,
                (0.253, 0, 0),
            )
            studs(
                (m + 0.002, 0.496, 0.666), (m + 0.002, 0.589, 0.282), 3, 0.016, X, steel
            )
    box((0, -n + 0.049, 0.462), (w - 0.115, 0.061, 0.537), board(oak))
    for x in row(9, (w - 0.268) / 8):
        cyl((x, -n + 0.039, 1.166), 0.018, 0.921, gun, n=8)
    for z in (0.223, 0.716, 1.156, 1.608):
        box((0, -n + 0.049, z), (w - 0.136, 0.089, 0.078), pine)
    # Curved canvas roof stretched between three bows.
    profile = [
        (x, 1.711 - 0.11 * (x / m) ** 2 + 0.077) for x in row(13, (w + 0.136) / 12)
    ]
    poly(
        profile + [(x, z - 0.047) for x, z in reversed(profile)], 0, l + 0.101, cream, F
    )
    for y in row(4, (l - 0.094) / 3):
        tube([(x, y, z - 0.059) for x, z in profile], 0.031, gun)
    for s in sides:
        key = "Gate_" + ("R" if s > 0 else "L")
        x = s * (m - 0.021)
        pivot = (x, n + 0.064, 0.918)
        with part(key, pivot):
            mid = s * (m * 0.5 - 0.013)
            y = n + 0.093
            box((mid, y, 0.459), (m - 0.073, 0.063, 0.487), board(wood))
            for z in (0.239, 0.735, 1.097, 1.543):
                box((mid, y, z), (m - 0.048, 0.073, 0.061), pine)
            for u in row(6, (m - 0.179) / 5):
                cyl((mid + u, y, 1.128), 0.019, 0.831, gun, n=8)
            for u in (s * 0.041, x):
                box((u, y, 0.885), (0.045, 0.081, 1.365), pine)
            beam(
                (s * (m - 0.079), y + 0.041, 0.278),
                (s * 0.07, y + 0.041, 1.428),
                (0.042, 0.033),
                pine,
            )
            for z in (0.396, 1.409):
                cyl((x, n + 0.064, z), 0.047, 0.112, gun, n=12)
            box((s * 0.102, n + 0.142, 0.841), (0.179, 0.058, 0.094), steel)
            box((s * 0.104, n + 0.186, 0.841), (0.133, 0.042, 0.042), gold)
        motion(key, "y", [-101, 0] if s > 0 else [0, 101])
        for z in (0.497, 1.308):
            box((s * (m - 0.062), n - 0.018, z), (0.129, 0.091, 0.063), iron, 0.009)
    pad(w - 0.283, l - 0.241, 0.202, 0, 1.389)
    note(clearance=["Gate_L", "Gate_R"])
    edit(
        "Split the rear into two swinging gates, closed the cab end, and added timber kick boards, a repair strap and a bowed cream sun cover"
    )


def cargo_net(w, l):
    m, n = w / 2, l / 2
    box((0, 0, 0.15), (w, l, 0.065), gun)
    box((0, 0, 0.182), (w - 0.073, l - 0.062, 0.034), tire)
    for s in sides:
        for t in sides:
            x, y = s * (m - 0.055), t * (n - 0.053)
            cyl((x, y, 0.543), 0.037, 0.739, iron, n=10)
            cyl((x, y, 0.893), 0.052, 0.067, orange, n=10)
            box((x, y, 0.26), (0.105, 0.106, 0.193), gun)
        for j in (0, 1):
            with at(
                (s * (m - 0.055), 0, 0) if j == 0 else (0, s * (n - 0.053), 0),
                (0, 0, j * pi * 0.5),
            ):
                half = (n - 0.053) if not j else m - 0.055
                for z in (0.227, 0.866):
                    cyl((0, 0, z), 0.023, 2 * half, gun, Y, n=10)
                for h in (0.261, 0.834):
                    tube(
                        [
                            (0, a, h - 0.047 * (1 - (a / half) ** 2))
                            for a in row(11, half / 5)
                        ],
                        0.019,
                        orange,
                    )
                # Alternating over/under lashings make real openings.
                for k in range(9):
                    u = -half + 2 * k * half / 9
                    v = -half + 2 * (k + 1) * half / 9
                    for t in sides:
                        pts = []
                        for r in range(7):
                            y = (v + u) / 2.0 + t * (v - u) * (-0.5 + r / 6)
                            z = 0.261 + 0.573 * r / 6 - 0.047 * (1 - (y / half) ** 2)
                            pts.append((t * 0.009 * (-1) ** r, y, z))
                        tube(pts, 0.01, "f1a24d" if t > 0 else "bf602c", n=5)
                for a in (-0.5, 0, 0.5):
                    y = a * 2 * half * 0.742
                    h = 0.049 * (1 - (y / half) ** 2)
                    beam(
                        (0, y, 0.204), (0.026, y, 0.867), (0.014, 0.037), orange, 0.004
                    )
                    box((0.023, y, 0.614 - h), (0.034, 0.066, 0.054), steel)
    pad(w - 0.214, l - 0.215, 0.199)
    edit(
        "Replaced the rigid picket sides with open, sagging webbing woven around corner posts, a rubber mat and short buckled straps"
    )


def saddle(w, l, plush=False):
    m, n = w * 0.5, l * 0.5
    color = wine if plush else "b64231"
    box((0, 0, 0.147), (w, l, 0.067), color)
    if plush:
        # Flat landing surface between the four independent bolsters.
        z = 0.319
        flat_panel((0, 0, 0.243), w - 0.106, l - 0.127, 0.155, 0.135, "a64459", Z)
        for s in sides:
            x = s * (m - 0.146)
            for j, y in enumerate(row(3, (l - 0.442) / 3)):
                p = (x, y, 0.425)
                ell(
                    p,
                    (0.147, 0.247, 0.244),
                    ["f1b8af", "edaba3", "de8884"][j],
                    (0, s * 0.166, 0),
                    12,
                    8,
                    0.58,
                )
                with at(p, (0, s * 0.166, 0)):
                    gasket((0, 0, 0), 0.295, 0.474, 0.131, 0.008, cream, Z, n=4, k=5)
                bolt((x + s * 0.149, y, 0.425), 0.024, X, rose)
            y = s * (n - 0.122)
            ell((0, y, 0.462), (0.794, 0.123, 0.279), rose, n=18, m=10, q=0.46)
            for x in row(5, 0.267):
                cyl((x, y + s * 0.119, 0.461), 0.026, 0.021, blush, Y, n=8)
            for t in sides:
                tube(
                    [
                        (t * 0.733, y, 0.325),
                        (t * 0.754, y, 0.649),
                        (t * 0.662, y, 0.773),
                        (t * 0.536, y, 0.777),
                    ],
                    0.068,
                    color,
                    n=9,
                )
                ell((t * 0.543, y, 0.775), (0.077, 0.088, 0.094), blush, n=10)
        pad(w - 0.626, l - 0.504, z + 0.002)
        edit(
            "Replaced the rigid curved cradle with a level landing cushion, separate stitched side bolsters, buttoned end rolls and wrapped corner ears"
        )
        return
    z = 0.893
    radius = 0.598
    for t in sides:
        y = t * l * 0.311
        for s in sides:
            beam((s * 0.763, y, 0.167), (s * 0.567, y, 0.72), (0.128, 0.122), gun)
            box((s * 0.69, y, 0.213), (0.273, 0.197, 0.089), iron)
            bolt((s * 0.732, y, 0.271), 0.023, Z, steel)
            box((s * 0.654, y, 0.842), (0.14, 0.207, 0.153), color, 0.031)
            for t0 in sides:
                cyl((s * 0.662, y + t0 * 0.101, 0.97), 0.041, 0.034, gun, Y, n=12)
                box((s * 0.662, y + t0 * 0.101, 0.911), (0.059, 0.034, 0.129), gun)
            catches(s, 0.735, y, 0.841)
        # Split each retaining band from its rubber seat.
        for r, c in ((0.676, color), (0.618, rubber)):
            arc((0, y, z), r, 0.051 if c == color else 0.018, c, pi, 2 * pi, F, 20, 8)
        with part("Bar_" + ("F" if t < 0 else "B"), (-0.662, y, z + 0.077)):
            arc((0, y, z + 0.087), 0.652, 0.031, steel, 0, pi, F, 20, 7)
            arc((0, y, z + 0.087), 0.623, 0.014, tire, 0, pi, F, 20, 6)
            for s in sides:
                disk((s * 0.662, y, z + 0.077), 0.043, 0.153, gun, Y, n=12)
        motion("Bar_" + ("F" if t < 0 else "B"), "z", [0, 93])
    socket("Load", (0, 0, z + 0.002))
    note(cylinder_clear_radius=radius, clearance=["Bar_F", "Bar_B"])
    edit(
        "Mounted a pair of hinged straps above rubber-lined tank saddles on braced outriggers. Marked the barrel centreline and usable radius"
    )


def high_floor(i, w, l):
    if i == 6:
        glass_stand(w, l)
    elif i == 7:
        livestock(w, l)
    elif i == 8:
        cargo_net(w, l)
    elif i in (9, 12):
        saddle(w, l, i == 12)
    elif i == 10:
        slide_tray(w, l)
    elif i == 11:
        awning(w, l)
    elif i == 13:
        wheel_ramps(w, l)
    elif i == 14:
        lazy_susan(w, l)


def slide_tray(w, l):
    m, n = w * 0.5, l * 0.5
    box((0, 0, 0.147), (w, l, 0.058), iron)
    for s in sides:
        x = s * (m - 0.057)
        box((x, 0, 0.216), (0.093, l, 0.138), gun)
        box((x - s * 0.018, 0, 0.286), (0.045, l, 0.033), steel)
        for j, y in enumerate(row(6, (l - 0.097) / 5)):
            cyl((s * (m - 0.142), y, 0.203), 0.025, 0.123, steel, X, n=12)
            disk((s * m, y, 0.213), 0.018, 0.019, iron, X, n=8)
        box((x, n - 0.03, 0.254), (0.111, 0.08, 0.068), orange)
    with part("Drawer", (0, 0, 0.231)):
        box((0, 0.041, 0.271), (w - 0.239, l - 0.102, 0.079), steel, 0.016)
        box((0, 0.042, 0.323), (w - 0.301, l - 0.162, 0.037), tire, 0.008)
        for x in row(10, (w - 0.391) / 9):
            box((x, 0.042, 0.341), (0.046, l - 0.249, 0.013), rubber, 0.006)
        for s in sides:
            x = s * (m - 0.151)
            box((x, 0.041, 0.331), (0.067, l - 0.089, 0.161), chrome)
            box((x, 0.043, 0.413), (0.079, l - 0.119, 0.023), iron)
        box((0, -n + 0.104, 0.354), (w - 0.292, 0.043, 0.152), iron)
        box((0, n + 0.016, 0.298), (w - 0.232, 0.087, 0.128), orange)
        flat_panel((0, n + 0.064, 0.29), 0.585, 0.097, 0.014, 0.044, gun, Y)
        tube(
            [
                (-0.214, n + 0.068, 0.296),
                (-0.207, n + 0.131, 0.296),
                (0.207, n + 0.131, 0.296),
                (0.214, n + 0.068, 0.296),
            ],
            0.021,
            steel,
            n=10,
        )
        cyl((0, n + 0.131, 0.296), 0.029, 0.324, ink, X, n=12)
        socket("Pull", (0, n + 0.133, 0.296))
        pad(w - 0.404, l - 0.243, 0.3475, 0.041)
    motion("Drawer", "z", [-1.079, 0], "slide")
    note(clearance=["Drawer"])
    edit(
        "Set the empty drawer on twelve rollers. The rubber insert, grab handle, raised lips and load point travel together through 1.079 metres"
    )


def awning(w, l):
    m, n = w * 0.5, l * 0.5
    floorboards(w, l, 0.19, 9, "c69062", 0.071)
    for s in sides:
        x = s * (m - 0.069)
        for t in sides:
            y = t * (n - 0.066)
            cyl((x, y, 0.987), 0.037, 1.638, teal, n=10)
            cyl((x, y, 0.264), 0.054, 0.264, gun, n=10)
            for z in (0.386, 1.561, 1.719):
                cyl((x, y, z), 0.05, 0.074, brass, n=10)
            beam((x, y, 1.393), (x, y - 0.321 * t, 1.723), 0.033, gun)
            beam((x, y, 1.393), (x - s * 0.333, y, 1.779), 0.033, gun)
            beam((s * (m + 0.063), y, 1.717), (0, y, 2.048), 0.044, gun)
        cyl((x, 0, 1.742), 0.034, l + 0.112, teal, Y, n=10)
    cyl((0, 0, 2.026), 0.043, l + 0.377, gun, Y, n=12)
    for t in sides:
        ell((0, t * (n + 0.188), 2.026), 0.061, brass, n=10)
    # Slight belly in the fabric between peak and eave.
    width = (l + 0.246) / 11
    for j, y in enumerate(row(11, width)):
        c = "f8dfbd" if j % 2 else "337c8d"
        profile = [
            (u, 2.077 - 0.312 * abs(u) - 0.071 * sin(abs(u) * pi))
            for u in row(15, 0.998 / 7)
        ]
        poly(
            profile + [(x, z - 0.04) for x, z in reversed(profile)],
            -y,
            width + 0.001,
            c,
            F,
        )
        for s in sides:
            with at((s * 0.976, y, 1.746), SIDE):
                flap = [(-width * 0.5, 0.017), (width * 0.5, 0.017)] + [
                    (cos(a) * 0.499 * width, -0.114 - 0.097 * sin(a))
                    for a in [k * P / 10 for k in range(11)]
                ]
                poly(flap, 0, 0.031, c, Z)
                tube(
                    [
                        (cos(a) * 0.499 * width, -0.112 - 0.098 * sin(a), 0.013 * s)
                        for a in [k * P / 8 for k in range(9)]
                    ],
                    0.008,
                    "e9cba3",
                    n=5,
                )
    pad(w - 0.262, l - 0.223, 0.19, 0, 1.239)
    edit(
        "Stretched a softly bowed two-colour striped canopy over a brass-collared folding frame, with scalloped valances and pale edge piping"
    )


def wheel_ramps(w, l):
    n = l * 0.5
    box((0, 0, 0.139), (w, l, 0.05), gun)
    for s in sides:
        x = s * 0.706
        for t in sides:
            box((x + t * 0.187, 0, 0.239), (0.045, l, 0.157), iron)
            box((x + t * 0.187, 0, 0.314), (0.061, l, 0.016), steel)
            for y in row(7, (l - 0.229) / 6):
                bolt((x + t * 0.213, y, 0.249), 0.014, X, steel)
        for y in row(20, (l - 0.16) / 19):
            box((x, y, 0.204), (0.341, 0.082, 0.052), steel, 0.011)
            box((x, y, 0.231), (0.273, 0.027, 0.011), tire, 0.005)
        with at((x, -n + 0.151, 0.232), SIDE):
            poly(
                [(-0.128, 0.003), (0.142, 0.003), (-0.067, 0.229), (-0.128, 0.229)],
                0,
                0.351,
                gold,
            )
            for y in (-0.06, 0.04):
                box(
                    (y, 0.142 - y, 0),
                    (0.031, 0.023, 0.354),
                    ink,
                    0.005,
                    (0, 0, -pi * 0.25),
                )
        key = "Ramp_" + ("L" if s < 0 else "R")
        pivot = (x, n + 0.053, 0.207)
        with part(key, pivot):
            cyl(pivot, 0.042, 0.286, gun, X, n=12)
            with at(pivot):
                for u in (-0.129, 0.129):
                    box((u, 0.442, 0), (0.046, 0.89, 0.06), steel)
                for v in row(6, 0.142):
                    box((0, 0.442 + v, 0.031), (0.305, 0.091, 0.021), iron)
                box((0, 0.887, 0), (0.325, 0.077, 0.074), orange)
                socket("Toe_" + key, (0, 0.924, -0.037))
        for t in sides:
            cyl((x + t * 0.183, n + 0.038, 0.207), 0.047, 0.046, iron, X, n=12)
        motion(key, "x", [-10, 88])
        socket("Lane_" + ("L" if s < 0 else "R"), (x, 0, 0.2365))
    socket("Load", (0, 0, 0.2365))
    note(clearance=["Ramp_L", "Ramp_R"], track=1.412, max_tire_width=0.299)
    edit(
        "Rebuilt two open tread channels with bevelled chocks and individual folding entry ramps at a 1.412 metre track"
    )


def lazy_susan(w, l):
    m, n = w * 0.5, l * 0.5
    box((0, 0, 0.158), (w, l, 0.071), iron)
    cyl((0, 0, 0.236), 0.714, 0.082, gun, n=32)
    ring((0, 0, 0.289), 0.612, 0.056, steel, Z, 28, 7)
    for s in sides:
        for t in sides:
            box((s * (m - 0.117), t * (n - 0.124), 0.263), (0.147, 0.174, 0.179), gold)
            bolt((s * (m - 0.117), t * (n - 0.124), 0.355), 0.04, Z, iron)
    with part("Platter", (0, 0, 0.346)):
        lathe(
            (0, 0, 0.41),
            [
                (0.766, -0.059),
                (0.854, -0.053),
                (0.876, -0.037),
                (0.876, 0.019),
                (0.853, 0.047),
                (0.792, 0.055),
            ],
            "db7321",
            36,
        )
        cyl((0, 0, 0.461), 0.721, 0.023, rubber, n=32)
        for j in range(24):
            with at(rot=(0, 0, j * T / 24)):
                box(
                    (0, -0.863, 0.393),
                    (0.088, 0.038, 0.052),
                    cream if j % 3 else ink,
                    0.009,
                )
                if j % 3 == 0:
                    bolt((0, 0.794, 0.467), 0.025, Z, gun)
                if j % 6 == 0:
                    poly(
                        [(-0.082, -0.582), (0.082, -0.582), (0, -0.678)],
                        0.472,
                        0.004,
                        gold,
                    )
        pad(0.999, 0.999, 0.4725)
        socket("Center", (0, 0, 0.473))
    motion("Platter", "y")
    note(clearance=["Platter"], disc_radius=0.711)
    edit(
        "Shifted the stops outside the slew, attached the index marks to the platter and inset an antislip rubber disc over a circular bearing"
    )
