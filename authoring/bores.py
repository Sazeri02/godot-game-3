"""Rock cuts, covered galleries and underpasses."""

from spans import *
from signwriting import enamel


def sconce(p, energy=1.22, reach=6.8, color="ffe4be"):
    names = source.model.info.setdefault("fixtures", {})
    k = "Lamp_" + str(len(names) + 1)
    socket(k, p)
    names[k] = dict(range=reach, energy=energy, color=color)


def trough(r, w=3.86, floor=0.217):
    for s in sides:
        r.strip(s * (3 + w) * 0.5, w - 3, floor, floor + 0.426, basin)
        r.strip(s * 3.114, 0.214, floor + 0.013, 0.277, kerbstone)
        n = ceil(r.length / 2.041)
        for j in range(n):
            with r.at((j + 0.5) / n, s * 3.028, 0.151):
                box(O, (0.064, 0.243, 0.09), gunmetal, 0.006)
                box((-s * 0.029, 0, 0.0), (0.016, 0.177, 0.064), reflector, 0.003)


def lamp_bar(p, color="Lffde9e", reach=7.65):
    with at(p):
        box((0, 0, 0.102), (1.128, 0.447, 0.219), gunmetal, 0.026)
        box((0, 0, 0.016), (0.971, 0.312, 0.118), color, 0.029)
        for x in sides:
            box((0.417 * x, 0, 0), (0.032, 0.363, 0.133), stainless, 0.009)
        sconce((0, 0, -0.204), 1.423, reach)


def tunnel_core(l, top, radius, h, c, stagger=False):
    # Keep a consistent throat radius regardless of the entrance ornament.
    outline = [
        (-5.381, -0.26),
        (-5.381, top),
        (5.381, top),
        (5.381, -0.26),
        (radius, -0.26),
    ]
    outline.extend(
        (radius * cos(a * P / 32), h + radius * sin(a * P / 32)) for a in range(33)
    )
    outline.append((-radius, -0.26))
    poly(outline, 0, l, c, F)
    if stagger:
        for s in sides:
            for z in (0.444, 2.271):
                box((s * 3.797, 0, z), (0.093, l - 0.012, 0.102), tone(c, 1.211), 0.011)
        for i, y in enumerate(row(ceil(l / 3.81), 3.486)):
            arc((0, y, h), radius - 0.025, 0.097, tone(c, 0.89), axis=F, n=32, k=6)
            for s in sides:
                box(
                    (s * (radius - 0.025), y, h * 0.5),
                    (0.142, 0.189, h),
                    tone(c, 0.87),
                    0.004,
                )


def arch_entrance(height, radius, old=True):
    keystones(radius - 0.044, height, 0.753, 0.372, limestone if old else "Ncbcabd", 21)
    for s in sides:
        x = s * (radius + 0.347)
        for j in range(5):
            box(
                (x, 0, height * (j + 0.5) / 5),
                (0.761, 0.382, height * 0.198),
                fleck(limestone if old else "Nbbb1a2"),
                0.012,
            )
        box((x, 0, 0.244), (0.944, 0.536, 0.644), shadowstone, 0.028)
        box((x, -0.027, height - 0.083), (0.936, 0.516, 0.197), limestone, 0.018)
        if old:
            x2 = s * (radius + 1.208)
            for j in range(12):
                box(
                    (x2, 0.009, (j + 0.5) * 0.641),
                    (0.619, 0.374 if j % 2 else 0.297, 0.629),
                    fleck(riverstone, 0.127),
                    0.021,
                )
            box((x2, 0, 0.627), (0.789, 0.62, 1.328), shadowstone, 0.042)
            box((x2, 0, 1.321), (0.914, 0.731, 0.223), limestone, 0.021)
            with at((x, -0.306, 1.627)):
                box((0, 0.079, 0.381), (0.15, 0.257, 0.683), gunmetal, 0.019)
                box((0, -0.187, 0.638), (0.093, 0.419, 0.088), gunmetal, 0.017)
                cyl((0, -0.354, 0.38), 0.154, 0.332, "Lffdf87", n=9)
                for h in (0.217, 0.54):
                    cyl((0, -0.354, h), 0.183, 0.066, gunmetal, n=9)
                cyl((0, -0.354, 0.615), 0.217, 0.113, gunmetal, n=9, r2=0.083)
                for a in sides:
                    stick(
                        (0.096 * a, -0.478, 0.217),
                        (0.096 * a, -0.478, 0.524),
                        0.018,
                        gunmetal,
                        n=5,
                    )
    if old:
        box((0, 0, 7.931), (11.46, 0.734, 0.378), limestone, 0.024)
        for s in sides:
            box((s * 5.061, 0, 8.103), (0.922, 0.941, 0.562), limestone, 0.032)


def stone_portal():
    edit(
        "Cut a continuous through-arch from the masonry, with splayed stone plinths and overhanging caps. Keyed the radial wedges into a central crown and hung bronze lanterns at each end."
    )
    r = Run(2.368).path()
    tarmac(r, divider=None)
    trough(r)
    tunnel_core(r.length, 7.998, 3.864, 2.676, "N98836d")
    for s in sides:
        with at((0, s * (r.length * 0.5 - 0.013), 0), rot=(0, 0, P if s > 0 else 0)):
            arch_entrance(2.676, 3.864)
            box((0, -0.284, 7.737), (3.137, 0.378, 0.771), shadowstone, 0.036)
            enamel(
                (0, -0.496, 7.738), "VALLEY", 0.358, rimwhite, width=2.462, name=None
            )
            for a in sides:
                with at((4.943 * a, -0.139, 0)):
                    poly(
                        [
                            (-0.61, -0.12),
                            (0.521, -0.12),
                            (0.521, 1.611),
                            (-0.368, 2.544),
                            (-0.61, 2.544),
                        ],
                        0,
                        0.713,
                        "Naa9174",
                        F,
                    )
    lamp_bar((0, 0, 6.389))


def high_pass():
    edit(
        "Hollowed a granite cut beneath sloping, fractured rock beds. Braced the vault with ring ribs, a reveal and pale coping. Linked the three recessed fixtures to measured lighting sockets."
    )
    r = Run(16.31).path()
    tarmac(r, divider="double")
    trough(r)
    tunnel_core(r.length, 7.639, 3.864, 2.676, "N837973", True)
    for s in sides:
        for j in range(6):
            with at((s * 5.248, (j - 2.5) * 2.643, 0.023)):
                h = 7.746 + 1.799 * sin(j * 0.612) + 0.681 * s * cos(j + 0.651)
                for k in range(3):
                    w = rng().uniform(2.253, 2.874)
                    schist(
                        (k * 0.067 * s, 0, k * h * 0.294),
                        (w, 3.256, h * 0.447),
                        rng().choice(["N8a8181", "N8b8074", "N928683", "N9b9187"]),
                        0.051 * k,
                        -0.094 * s,
                    )
                schist(
                    (-0.76 * s, 0, h * 0.916),
                    (3.417, 2.614, 1.058),
                    "Na19a87",
                    0.216,
                    -0.064 * s,
                )
        with at((0, s * (r.length * 0.5 - 0.037), 0), rot=(0, 0, P if s > 0 else 0)):
            arch_entrance(2.676, 3.864, False)
            box((0, 0, 7.619), (9.543, 0.661, 0.271), kerbstone, 0.017)
            for x in sides:
                for k in range(3):
                    box(
                        (x * 4.179, -0.187, 0.514 + 0.646 * k),
                        (0.201, 0.081, 0.291),
                        reflector,
                        0.01,
                    )
    for j in range(6):
        with at((0, (j - 2.5) * 2.617, 7.516)):
            schist(
                O,
                (8.014, 3.872, 1.421 + sin(j) * 0.361),
                fleck("N958a80"),
                0.121,
                0.159 * cos(j),
            )
    # A windward ledge grows over the cutting, with loose clasts below it.
    for j, y in enumerate((-4.432, 0.055, 5.155)):
        schist(
            (-1.372 + j * 0.42, y, 8.14),
            (6.418, 5.783, [1.727, 2.586, 2.144][j]),
            "N796e65",
            -0.33,
            0.172,
        )
        schist(
            (-2.676 + j * 0.618, y + 0.341, 9.198 + (j == 1) * 0.694),
            (4.256, 4.741, 0.779),
            turf,
            -0.38,
            0.25,
        )
        for k in range(4):
            with at(
                (-2.129 + j * 0.2 + k * 0.273, y + 0.199 * k, 9.386 + (j == 1) * 0.716)
            ):
                soft_rock(O, (0.622, 0.445, 0.674), fleck(fieldstone, 0.148))
    for y in (-5.262, 0, 5.262):
        lamp_bar((0, y, 6.392))


def clearance_panel(p):
    with at(p):
        box(O, (1.114, 0.293, 0.718), iron_blue, 0.047)
        box((0, -0.153, 0), (0.948, 0.056, 0.593), ink, 0.017)
        for s in sides:
            beam(
                (s * 0.268, -0.198, 0.067), (0, -0.198, -0.153), 0.088, "A69cf79", 0.007
            )
        box((0, -0.194, 0.011), (0.088, 0.069, 0.372), "A71d98a", 0.009)


def cast_port():
    edit(
        "Recessed a reinforced tunnel throat behind a stepped concrete arch. Built striped impact curbs, a green arrow over each lane, conduit bands and a ceiling light set back from the weather lip."
    )
    r = Run(4.632).path()
    tarmac(r, divider="single")
    trough(r)
    tunnel_core(r.length, 7.648, 3.864, 2.676, "Na4a094")
    for s in sides:
        with at((0, s * r.length * 0.5, 0), rot=(0, 0, P if s > 0 else 0)):
            arc((0, 0.033, 2.676), 4.112, 0.289, kerbstone, n=32, k=8)
            arc((0, -0.019, 2.676), 3.893, 0.104, iron_blue, n=32, k=6)
            box((0, 0.004, 7.741), (11.057, 0.642, 0.334), basin, 0.013)
            for x in sides:
                box((x * 4.114, 0.01, 1.331), (0.573, 0.524, 2.751), kerbstone, 0.019)
                box((x * 4.956, 0.024, 3.864), (0.418, 0.218, 7.632), basin, 0.012)
                for j in range(6):
                    with at((x * 4.114, -0.284, 0.354 + j * 0.387)):
                        box(O, (0.536, 0.069, 0.385), ink, 0.007)
                        poly(
                            [
                                (-0.266, -0.156),
                                (0.266, 0.022),
                                (0.266, 0.159),
                                (-0.266, -0.016),
                            ],
                            0.039,
                            0.021,
                            saffron_line,
                            F,
                        )
                clearance_panel((1.469 * x, -0.224, 6.851))
    for s in sides:
        box((s * 5.37, 0, 7.266), (0.366, r.length, 0.276), kerbstone, 0.023)
        for h in (0.917, 1.082, 1.246):
            cyl(
                (3.804 * s, 0, h),
                0.079,
                r.length - 0.024,
                "a35332" if h == 0.917 else stainless,
                Y,
                n=8,
            )
    for y in row(3, 1.446):
        box((0, y, 7.647), (9.891, 1.397, 0.049), fleck("Nb1ada0"), 0.006)
    for s in sides:
        for x in row(4, 2.603):
            box((x, s * 2.356, 7.941), (2.561, 0.677, 0.191), fleck(kerbstone), 0.012)
    lamp_bar((0, 0, 6.387), "Lfff5e5")


def mine_bore():
    edit(
        "Fitted an open mine gallery under a double skin of sawn lagging and planks. Set foot blocks under the props, placed shear plates over each knee and slung wired cage lamps between successive bents."
    )
    r = Run(12.841, sections=28).path("gravel")
    ribbon_earth(r, "Sbb8355", "S905333", verges=False)
    chippings(r, 47, 0.661)
    for i, x in enumerate(row(17, 0.484)):
        box((x, 0, 5.47), (0.48, r.length, 0.214), fleck(creosote, 0.137), 0.019)
    for x in sides:
        box((x * 3.724, 0, 5.639), (0.313, r.length, 0.196), timber, 0.019)
        box((x * 3.682, 0, 0.363), (0.325, r.length, 0.336), creosote, 0.025)
        for i in range(4):
            with at((x * 3.729, 0, 1.251 + i * 0.456)):
                box(O, (0.139, r.length, 0.42), fleck("B89502b", 0.162), 0.011)
    for j, y in enumerate(row(6, 2.427)):
        box((0, y, 5.137), (8.021, 0.512, 0.483), timber, 0.028)
        for s in sides:
            x = s * 3.561
            with at((x, y, 0)):
                box((0, 0, 2.56), (0.417, 0.437, 5.137), fleck("B98512e"), 0.023)
                box((0, 0, 0.316), (0.664, 0.63, 0.669), riverstone, 0.034)
                beam((0, 0, 3.696), (-1.268 * s, 0, 5.043), 0.291, timber, 0.015)
                for h in (0.664, 3.741, 4.784):
                    box((0, 0, h), (0.464, 0.478, 0.172), gunmetal, 0.014)
                    for q in sides:
                        bolt((0, 0.24 * q, h), 0.049, (0, q, 0))
                if j > 0 and s == (-1 if j % 2 else 1):
                    beam((0, 0, 4.643), (0, -2.42, 2.575), 0.163, creosote, 0.007)
        if j:
            y0 = y - 2.427
            tube(
                [
                    (0.919, y0 + 2.427 * q, 4.964 - 0.303 * sin(P * q))
                    for q in samples_12
                ],
                0.029,
                gunmetal,
                n=6,
            )
            with at((0.919, y - 1.213, 4.401)):
                cyl((0, 0, 0.216), 0.041, 0.167, gunmetal, n=7)
                cyl((0, 0, 0.109), 0.237, 0.136, "b55825", n=12, r2=0.114)
                cyl((0, 0, -0.079), 0.126, 0.284, "Lffbf63", n=9)
                for u, v in circle(6):
                    stick(
                        (0.151 * u, 0.151 * v, -0.239),
                        (0.151 * u, 0.151 * v, 0.077),
                        0.016,
                        gunmetal,
                        n=6,
                    )
                ring((0, 0, -0.227), 0.157, 0.022, gunmetal, n=11, k=5)
                sconce((0, 0, -0.306), 1.06, 6.13, "ffb260")
    for i in sides:
        verge(r, i, 1)
        with at((0, i * 6.134, 0), rot=(0, 0, P if i > 0 else 0)):
            box((0, -0.233, 5.125), (3.499, 0.161, 0.826), iron_blue, 0.019)
            enamel(
                (0, -0.331, 5.124), "COPPER", 0.473, "e3a85b", width=2.936, name=None
            )
            for j in sides:
                cyl((j * 1.584, -0.351, 5.138), 0.064, 0.089, stainless, Y, n=8)
    for y in row(4, 3.846):
        box((0, y, 5.601), (7.632, 0.187, 0.131), gunmetal, 0.012)
        for x in row(6, 1.349):
            cyl((x, y, 5.681), 0.045, 0.041, stainless, Z, n=6)


samples_12 = [j / 12 for j in range(13)]


def alpine_gallery():
    edit(
        "Shed snow toward the open valley side of a pitched concrete gallery. Buttressed one wall and left the other open on chamfered columns. Set flush sockets for three lamps and added wind pockets and icicles at the eave."
    )
    r = Run(15.621).path()
    tarmac(r, "N6d6772", "double")
    trough(r, 3.982)
    box((-4.04, 0, 2.754), (0.621, r.length, 5.83), basin, 0.018)
    for j, y in enumerate(row(6, (r.length - 0.764) / 5)):
        box((3.916, y, 2.672), (0.719, 0.627, 5.403), kerbstone, 0.09)
        box((3.926, y, 0.421), (0.858, 0.756, 1.029), basin, 0.036)
        box((3.916, y, 4.979), (0.919, 0.747, 0.381), basin, 0.027)
        for s in sides:
            beam((s * 3.894, y, 3.986), (s * 2.617, y, 5.326), 0.342, kerbstone, 0.019)
        box((0, y, 5.234), (8.407, 0.458, 0.362), basin, 0.012)
        if j % 2 == 0:
            lamp_bar((0, y, 4.951))
        if j:
            with at((3.91, y - 0.5 * (r.length - 0.764) / 5, 0.652)):
                for k in range(2):
                    box((0, 0, 0.339 * k), (0.117, 2.558, 0.079), iron_blue, 0.009)
    with at((0, 0, 5.792), rot=(0, 0.081, 0)):
        box(O, (9.357, r.length, 0.467), basin, 0.017)
        for s in sides:
            box((s * 4.684, 0, -0.076), (0.127, r.length, 0.534), iron_blue, 0.013)
            for u in sides:
                box(
                    (0, u * (r.length / 2 - 0.11), -0.021),
                    (9.386, 0.212, 0.511),
                    kerbstone,
                    0.017,
                )
        # A single sheet of snow, with a varied cornice and smoothed crests.
        rows = []
        for i in range(21):
            y = r.length * (i / 20 - 0.5)
            line = []
            for j in range(13):
                x = 9.421 * (j / 12 - 0.5)
                h = (
                    0.533
                    + 0.084 * sin(i * 1.353 + j * 0.159)
                    + 0.11 * sin(x * 1.644 + y * 0.581)
                    + 0.215 * exp(-(((x - 3.711) / 1.087) ** 2))
                )
                line.append((x, y, h))
            rows.append(line)
        surface(rows, "Sf5faff")
        edge = (
            rows[0]
            + [q[-1] for q in rows[1:]]
            + rows[-1][-2::-1]
            + [q[0] for q in rows[-2:0:-1]]
        )
        skin(
            [
                [(x * 0.986, y * 0.986, 0.177) for x, y, z in edge],
                [(x * 1.006, y * 1.006, 0.31) for x, y, z in edge],
                edge,
            ],
            "Se0eef2",
            False,
        )
        for j in range(46):
            y = rng().uniform(-7.564, 7.564)
            h = rng().uniform(0.221, 0.789)
            cyl((4.741, y, 0.283 - h * 0.5), 0.006, h, "bde7ed", n=6, r2=0.082)
    for y in row(5, 3.017):
        x = -3.996
        h = 1.322 + 0.786 * cos(y * 0.873)
        schist((x, y, 6.114), (2.943, 4.273, h), "Sbad1df", 0.083, 0.321)
        for k in range(2):
            soft_rock(
                (x + 0.251 * k, y + 0.287 * k, 6.368),
                (0.912, 0.762, h * 0.84),
                "Sdde9ee",
            )
        with at((3.974, y, 5.123)):
            box(O, (0.768, 0.184, 0.322), "c34129", 0.021)


def upper_lane():
    edit(
        "Separated the two road levels by 6.163 metres. Gave the upper lane its own connection pair, full collision strip, bearing pads, girder seats and barriers. Recessed the lamps between the lower cross beams."
    )
    r = Run(14.311).path()
    tarmac(r)
    trough(r, 3.875)
    for s in sides:
        box((s * 4.037, 0, 2.63), (0.718, r.length, 5.513), basin, 0.026)
        for j, y in enumerate(row(9, 1.579)):
            with at((s * 4.053, y, 0)):
                box((0, 0, 2.463), (0.771, 1.564, 5.113), fleck("Nacaa9a"), 0.013)
                box((0, 0, 1.811), (0.813, 1.562, 0.232), "487781", 0.008)
                box((0, 0, 0.876), (0.834, 1.568, 0.423), "316275", 0.011)
        box((4.166 * s, 0, 5.246), (1.124, r.length, 0.299), kerbstone, 0.029)
        for y in row(6, 2.631):
            beam((4.077 * s, y, 4.284), (3.192 * s, y, 5.522), 0.307, basin, 0.019)
            box((4.022 * s, y, 5.437), (0.801, 0.879, 0.169), gunmetal, 0.011)
    box((0, 0, 5.674), (9.351, r.length, 0.361), kerbstone, 0.012)
    for j, y in enumerate(row(6, 2.631)):
        box((0, y, 5.381), (8.971, 0.336, 0.267), basin, 0.017)
    for y in (-5.262, 0, 5.262):
        box((0, y, 5.439), (0.594, 0.295, 0.212), stainless, 0.009)
        lamp_bar((0, y, 5.158))
    for t in sides:
        y = 5.347 * t
        for x in row(8, 1.161):
            box((x, y, 6.158), (1.134, 3.279, 0.055), fleck("Nacaa98"), 0.016)
        for x in (-3.825, 3.825):
            with at((x, y, 6.212)):
                box(O, (0.561, 1.098, 0.069), gunmetal, 0.013)
                for u in row(7, 0.141):
                    box((0, u, 0.033), (0.485, 0.051, 0.027), stainless, 0.007)
        with at((0, t * 6.949, 6.19), rot=(0, 0, P * 0.5)):
            cable_rail(
                Run(9.28, width=0), 1 if t < 0 else -1, h=0.636, count=6, dist=0.046
            )
    with at((0, 0, 6.163), rot=(0, 0, P * 0.5)):
        upper = Run(9.381).path("asphalt", "Upper", "UpperIn", "UpperOut")
        tarmac(upper, divider="double", base=False)
        box((0, 0, -0.161), (14.311, 9.381, 0.309), "Na29884", 0.011)
        for s in sides:
            new_jersey(upper, 3.316 * s)


def glass_bore():
    edit(
        "Segmented a transparent pressure tube between bowed ribs. Ran the side lights and safety stripe down the lower shell and bolted each half hoop through the deck. Gave the curved glazing a continuous inner and outer face."
    )
    r = Run(12.71).path()
    tarmac(r, asphalt_dark, "dash")
    trough(r, 3.652)
    for s in sides:
        box((s * 3.662, 0, 1.276), (0.319, r.length, 2.609), "346877", 0.019)
        for z in (0.581, 2.374):
            box((s * 3.649, 0, z), (0.39, r.length, 0.14), "9cbbbd", 0.013)
        for y in row(5, 2.5):
            box((s * 3.485, y, 1.681), (0.148, 2.132, 0.319), gunmetal, 0.014)
            box((s * 3.417, y, 1.681), (0.081, 1.954, 0.204), "Da1efff", 0.024)
        box((s * 3.468, 0, 0.921), (0.139, r.length, 0.079), "dfab48", 0.007)
        for y in (-3.752, 3.752):
            sconce((3.218 * s, y, 1.73), 1.17, 5.416, "99ddff")
    arc_radius = 3.663
    for j in range(7):
        angle = P * j / 6
        h = 2.512 + sin(angle) * arc_radius
        x = cos(angle) * arc_radius
        cyl((x, 0, h), 0.074, r.length, stainless, Y, n=8)
        if j < 6:
            section = [
                (cos(angle + P * k / 36) * rad, 2.512 + sin(angle + P * k / 36) * rad)
                for rad, seq in [
                    (arc_radius + 0.012, range(7)),
                    (arc_radius - 0.022, range(6, -1, -1)),
                ]
                for k in seq
            ]
            r.sweep(section, "G8bcddb", 0, 1, 1)
    for i, y in enumerate(row(6, (r.length - 0.284) / 5)):
        arc((0, y, 2.512), arc_radius, 0.137, "4d8998", 0, n=32, k=8)
        arc((0, y, 2.512), arc_radius + 0.122, 0.053, stainless, n=32, k=5)
        for s in sides:
            x = s * 3.681
            with at((x, y, 0)):
                box((0, 0, 1.154), (0.616, 0.218, 2.753), "5c9099", 0.021)
                box((0, 0, 0.277), (0.786, 0.336, 0.713), iron_blue, 0.014)
                for h in (0.214, 0.438, 2.402):
                    cyl(
                        (s * (0.427 if h < 1 else 0.337), 0, h),
                        0.073,
                        0.089,
                        stainless,
                        X,
                        n=6,
                    )
        box((0, y, -0.388), (7.807, 0.286, 0.267), iron_blue, 0.01)


def exhaust_well(x, y, z, key, c="34737b"):
    with at((x, y, z)):
        turned(
            O,
            [
                (1.265, -0.338),
                (1.422, -0.338),
                (1.435, 0.031),
                (1.361, 0.651),
                (1.151, 0.651),
                (1.151, -0.217),
                (1.265, -0.269),
            ],
            c,
            n=24,
            closed=True,
        )
        for h, r in [(0.046, 1.439), (0.604, 1.379)]:
            ring((0, 0, h), r, 0.054, stainless, n=24, k=5)
        for j in range(3):
            with at(rot=(0, 0, T * j / 3)):
                box((0, 0.633, -0.284), (0.149, 1.263, 0.116), gunmetal, 0.006)
        cyl((0, 0, -0.217), 0.233, 0.442, gunmetal, n=12)
        with part(key, (0, 0, 0.198)):
            cyl((0, 0, 0.171), 0.281, 0.317, stainless, n=12)
            cyl((0, 0, 0.346), 0.201, 0.122, saffron_line, n=12)
            for k in range(5):
                with at(rot=(0, 0, T * k / 5)):
                    with at((0, 0, 0.194), (0.283, 0, 0)):
                        poly(
                            [
                                (0.221, -0.079),
                                (0.47, -0.193),
                                (0.946, -0.103),
                                (1.086, 0.139),
                                (0.983, 0.342),
                                (0.457, 0.191),
                                (0.209, 0.084),
                            ],
                            0,
                            0.061,
                            "M98aaa3",
                        )
        motion(key, "y")
        for j in range(7):
            offset = (j - 3) * 0.289
            span = sqrt(1.195**2 - offset * offset)
            stick((-span, offset, 0.508), (span, offset, 0.508), 0.026, gunmetal, n=6)


def fan_tunnel():
    edit(
        "Bored six real ventilation shafts through the roof. Seated pitched rotors below the finger guards with independent spin pivots, placed the wall conduits below the shoulder braces and lit the gap between the fans."
    )
    r = Run(19).path()
    tarmac(r, asphalt_dark, "double")
    trough(r, 3.796)
    for s in sides:
        box((s * 4.264, 0, 2.832), (1.129, r.length, 6.021), "N868a86", 0.026)
        with at((s * 3.699, 0, 5.824), rot=(0, 0, 0)):
            poly([(0, 0), (-s * 1.21, 0), (0, -1.142)], 0, r.length, basin, F)
        for y in row(7, 2.916):
            box((s * 4.229, y, 2.59), (1.38, 0.426, 5.444), kerbstone, 0.026)
        for z, c in [(1.38, "b55531"), (1.749, iron_blue), (1.984, iron_blue)]:
            cyl((3.557 * s, 0, z), 0.089, 18.91, c, Y, n=9)
        for t in sides:
            with at((s * 4.123, t * 9.399, 0)):
                for j in range(6):
                    box(
                        (0, 0, 0.316 + j * 0.537),
                        (0.793, 0.346, 0.531),
                        saffron_line if j % 2 else gunmetal,
                        0.011,
                    )
    z = 6.316
    wells = [(x, y) for y in (-5.653, 0, 5.653) for x in (-1.771, 1.771)]
    with at((0, 0, z - 0.228)):
        cutout(
            [(-4.954, -9.5), (4.954, -9.5), (4.954, 9.5), (-4.954, 9.5)],
            [oval(x, y, 1.261, n=24) for x, y in wells],
            0.497,
            kerbstone,
        )
    for j, (x, y) in enumerate(wells):
        exhaust_well(x, y, z, "Fan_" + str(j + 1))
    note(clearance=["Fan_" + str(k + 1) for k in range(6)])
    for y in row(4, 5.629):
        box((0, y, 5.782), (8.713, 0.415, 0.286), gunmetal, 0.017)
        lamp_bar((0, y, 5.491), "Lfff6dd")
