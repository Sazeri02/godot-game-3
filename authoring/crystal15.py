"""Glass, ceramic and sculpture. Preserve the original decoration across each seam."""

from fracture15 import *
from furnishings15 import mirror_crack

ICE = ["H8fcfdb", "Tb4e3ea", "Hdbf5f8"]


def glass_chips(xy, w, d, n=21, r=0.065, seed=1, col=ICE):
    fragments((*xy, 0), w, d, n, col, r, r * 0.228, seed, spec=white)


def tangled_crystal():
    light = Original(
        246,
        "Bent chandelier arms",
        "Buckled the brass ribs independently, slumped the beaded swags and flattened the lower crystal drops against the floor. Five candle stubs and their loose wicks have fallen from the sockets",
    )
    bulbs = [32 + 76 * j for j in range(8)]
    missing = [bulbs[j] for j in (0, 2, 4, 5, 7)]

    def bend(v):
        x, y, z = v
        t = clamp((v.xy.length - 0.102) / 0.515)
        a = atan2(y, x)
        r = 0.219 * sin(a * 3 + 0.516) * t
        droop = 0.057 + 0.222 * (0.54 + 0.46 * sin(a * 2 + 0.141))
        h = z - t * min(z - 0.138, droop) + 0.12 * t * sin(a)
        q = 0.094 * soften((z - 1.125) / 0.363)
        return (
            x * cos(r) - y * sin(r) - q,
            x * sin(r) + y * cos(r) + q,
            max(0.143, h) + 0.037 * sin(17 * x + 7 * y) * t,
        )

    with loose("Fixture", (-0.066, 0.164), (0.148, 0.041, -0.194), kind="settle"):
        light.take("Chandelier", skip=[*missing, *[i + 1 for i in bulbs]], bend=bend)
        for i in set(bulbs) - set(missing):
            v = V(bend(light.center("Chandelier", [i]) + V((0, 0, 0.093))))
            stick(v, v + V((-0.005, 0, 0.028)), 0.008, ink, n=6)
    for j, (x, y, r) in enumerate(
        [
            (0.488, -0.592, 0.461),
            (-0.137, -0.811, 1.252),
            (-0.827, -0.323, 2.615),
            (0.173, -0.69, -0.457),
            (0.792, 0.05, 0.127),
        ]
    ):
        p = light.center("Chandelier", [missing[j]])
        with loose("Candle" + str(j), (x, y), (-1.58, 0.026, r), kind="roll", origin=p):
            light.take("Chandelier", [missing[j]])
            stick(p + V(Z) * 0.085, p + V(Z) * 0.13, 0.006, ink, n=6)
    glass_chips((0.024, -0.036), 1.111, 0.938, 37, 0.065, 72)
    crumbs((0, -0.145), 1.042, 0.821, ["Jd1eff3", "J8bc4dc", brass], 18, 0.023, 45)


def decanter_neck():
    vase = Original(
        247,
        "Snapped diamond-cut neck",
        "Matched each facet at a slanting shear below the gilded lip. The neck rolled into a fan of blue glass and the decanter has leaked across its foot",
    )
    cut = plane((0.216, -0.155, 1), 0.817, "H9fe3e9")
    with at((-0.348, 0.09, 0)):
        vase.take(cut=invert(cut))
    vase.drop(
        "Neck",
        (0.428, -0.194),
        (-1.309, 0.139, -1.983),
        center=(0, 0, 0.998),
        cut=cut,
        kind="roll",
    )
    pool("Water", (-0.127, -0.167), 0.711, 0.344, "W6ccadb", 0.021, 0.367, 92, 9, white)
    glass_chips(
        (0.103, -0.11),
        0.84,
        0.678,
        31,
        0.079,
        417,
        ["W408eb0", "Wd1f5f5", "J82c8dd", "H8fcfdb"],
    )


def porcelain_fan():
    stack = Original(
        248,
        "Shattered stack",
        "Kept seven nested dishes, split three at the foot ring and let two slide sideways. The flowered top plate lies in two pieces with its petals still on the glaze",
    )
    with at((-0.422, 0.28, 0)):
        stack.take(["Plate_%02d" % i for i in range(1, 8)])
    stack.drop(
        "Slip", (0.529, 0.363), (0.019, 0.029, 0.107), "Plate_08", support="Hull"
    )
    stack.drop(
        "Slide", (0.582, 0.318), (0.026, 0.049, 0.104), "Plate_09", support="Slip"
    )
    pieces = [
        (10, (-0.018, -0.844), (-0.03, 0.064, -0.777), (0.105, 0.978, 0.183), -0.029),
        (10, (-0.812, -0.322), (0.052, 0.095, -0.329), (-0.105, -0.978, -0.183), 0.029),
        (11, (1.12, -0.04), (0.013, 0.053, -0.972), (0.958, -0.106, 0.241), 0.148),
        (11, (0.806, -0.758), (-0.036, 0.091, 0.841), (-0.958, 0.106, -0.241), -0.148),
        (12, (-0.154, -0.299), (0.036, 0.078, 0.152), (-0.279, -0.941, 0.214), 0.187),
        (12, (0.257, -0.559), (0.015, 0.049, 0.632), (0.279, 0.941, -0.214), -0.187),
        (13, (-0.201, -0.623), (0.008, 0.042, 0.051), (-0.361, 1, 0.191), 0.111),
        (13, (-0.219, -0.688), (-0.008, 0.023, 0.019), (0.361, -1, -0.191), -0.111),
    ]
    seen = ["Hull", "Slip", "Slide"]
    for j, (number, p, r, n, d) in enumerate(pieces):
        key = "Dish" + str(j + 1)
        stack.drop(
            key, p, r, "Plate_%02d" % number, cut=plane(n, d, "e0cdb2"), support=seen
        )
        seen.append(key)
    fragments(
        (0.092, -0.213, 0),
        1.379,
        1.122,
        32,
        ["Jfff9de", "J2d659a", ivory],
        0.068,
        0.017,
        12,
    )


def cracked_looking_glass():
    cheval = Original(
        249,
        "Frame and silvering failed",
        "Split one side of the cheval stand just above the lower collar. The pierced crest and brass beads survived the fall. Fine fractures radiate from a dark chip in the oval mirror",
    )
    cut = plane((-0.076, 0.34, 1), 0.487, board(honey))
    with at((-0.21, 0.48, 0)):
        cheval.take(skip=range(14, 22))
        cheval.take(pick=range(14, 22), cut=invert(cut))
    cheval.drop(
        "Post",
        (0.899, 0.457),
        (-1.555, 0.022, -0.419),
        pick=range(14, 22),
        center=(0.563, 0, 0.991),
        cut=cut,
        kind="roll",
    )
    with loose(
        "Glass",
        (0.007, -0.473),
        (-1.47, 0.003, -1.357),
        origin=(0, 0, 1.106),
        kind="settle",
    ):
        cheval.take("Mirror")
        with at((0, 0, 1.106), (-0.073, 0, 0), (0.54, 1, 1)):
            mirror_crack(-0.054, 0.774)
    glass_chips((0.11, -0.417), 1.086, 0.804, 21, 0.081, 198)
    fragments(
        (0.594, 0.135, 0),
        0.489,
        0.287,
        13,
        [board("84472e"), board(honey), brass],
        0.053,
        0.034,
        27,
    )


def petal_panes():
    window = Original(
        250,
        "Broken leaded panels",
        "Dropped the stained sunburst and the arched molding as one panel. Two mountain peaks and three sky panes have pulled out of the lead web above the river",
    )
    missing = [54, 56, 58, 65, 66]
    with at((-0.092, 0.461, 0)):
        window.take(skip=[*range(19, 53), *missing, 59, 62, 70])
    window.drop(
        "RoseWindow", (-0.081, -0.167), (-1.574, 0.033, -2.779), pick=range(19, 53)
    )
    for j, (x, y, r) in enumerate(
        [
            (0.689, -0.634, 1.157),
            (-0.96, -0.179, -0.83),
            (-0.507, -0.912, -0.981),
            (0.774, 0.018, -0.314),
            (0.151, -0.97, 0.333),
        ]
    ):
        window.drop(
            "Pane" + str(j),
            (x, y),
            (-1.566, 0.015, r),
            pick=[missing[j]],
            support="RoseWindow",
        )
    glass_chips(
        (-0.11, -0.217),
        1.293,
        0.969,
        38,
        0.067,
        71,
        ["Wffbd4a", "Wef7149", "W395989", "W48518c", "Wea7761"],
    )


def crushed_pleats():
    lamp = Original(
        251,
        "Shade crushed",
        "Bent the brass harp away from the ceramic base, put a hard fold through the red pleats and turned out the light. The finial and pull chain now rest outside the shade",
    )

    def dent(v):
        x, y, z = v
        t = clamp((z - 0.951) / 0.623)
        q = soften((x + 0.069) / 0.441) * soften((0.286 - y) / 0.484)
        return (
            x - 0.171 * t - 0.228 * q,
            y * 0.698 + 0.127 * t + 0.116 * q,
            z - 0.155 * q - 0.114 * t,
        )

    with at((-0.458, 0.117, 0)):
        lamp.take(pick=range(10), paint={"Lfff4bb": "Jede8d4"})
    lamp.drop(
        "Pleats",
        (0.248, 0.048),
        (-1.219, -0.052, -2.297),
        pick=range(10, 22),
        skip=[16],
        bend=dent,
        kind="settle",
    )
    lamp.drop(
        "Finial", (0.317, -0.503), (-1.426, 0.311, -0.125), pick=[16], kind="bounce"
    )
    lamp.drop("Chain", (-0.232, -0.408), (-1.555, 0.031, -0.836), "Pull", kind="swing")
    screws((0.092, -0.507), 0.249, 4, brass)


def afternoon_tea():
    tea = Original(
        252,
        "Tray upset",
        "Slid the blue willow teapot over the lip of the tray, unseated its lid and spilled two cups. A third cup and the milk jug sit in the corner beside an empty saucer",
    )
    with at((-0.189, 0.274, 0)):
        tea.take(pick=[*range(9), 43, 44, 45])
        tea.take("Cup_3")
    tea.drop(
        "Pot",
        (0.665, 0.129),
        (-1.438, 0.111, 0.723),
        pick=range(9, 43),
        center=(-0.061, 0.136, 0.277),
    )
    tea.drop("Lid", (0.552, -0.458), (0.168, 0.127, 0.639), "Lid", kind="roll")
    tea.drop(
        "Dish4",
        (-0.524, 0.029),
        (0.001, 0, 0.017),
        "Cup_1",
        [0, 1],
        height=0.086,
        kind="settle",
    )
    cuppos = [(-0.516, -0.451, 0.729), (0.214, -0.467, -0.326)]
    for j, (x, y, r) in enumerate(cuppos):
        tea.drop(
            "Cup" + str(j),
            (x, y),
            (-1.54, 0.049, r),
            "Cup_" + str(j + 1),
            pick=range(2, 7),
            kind="roll",
        )
    cut = plane((-0.211, 1, 0.115), -0.252, "eddfc8")
    for j, (p, angle) in enumerate(
        [((-0.251, -0.344), 0.298), ((-0.095, -0.459), -0.436)]
    ):
        tea.drop(
            "Dish" + str(5 + j),
            p,
            (0.012, 0.051, angle),
            "Cup_2",
            [0, 1],
            cut=cut if j == 0 else invert(cut),
        )
    pool(
        "Brew",
        (-0.058, -0.531),
        0.716,
        0.261,
        "J873e20",
        0.012,
        -0.084,
        46,
        11,
        "Jd5924c",
    )
    fragments(
        (0.001, -0.521, 0), 0.637, 0.337, 17, ["Jfff6db", "J2d5798"], 0.048, 0.014, 56
    )


def marble_chips():
    hero = Original(
        253,
        "Display sculpture split",
        "Split the portrait at the neck, keeping the sculpted moustache, cap and sculptor’s date intact. Two fresh stone faces meet at the same angle and leave a small fan of chips below",
    )
    cut = plane((0.059, 0.181, 1), 0.818, "f3e5c9")
    with at((-0.341, 0.14, 0)):
        hero.take(cut=invert(cut))
    hero.drop(
        "Marble",
        (0.515, -0.226),
        (-0.287, 0.937, 0.041),
        center=(0, 0, 1.103),
        cut=cut,
        kind="roll",
    )
    fragments(
        (0.177, -0.293, 0),
        0.906,
        0.552,
        34,
        ["ddccb1", "eadbbe", "c4ae8b", "f3e5c9"],
        0.088,
        0.063,
        17,
    )
    crumbs((0.061, -0.347), 0.812, 0.447, ["eadbbe", "c4ae8b"], 21, 0.032, 46)


def fallen_amphora():
    jar = Original(
        255,
        "Broken redware handles",
        "Snapped the neck at an angle above the painted frieze and separated both black handles at the original slip joints. Ochre clay shows at the rim of each broken piece",
    )
    cut = plane((0.114, -0.093, 1), 0.939, "e5a36e")
    with at((-0.41, 0.128, 0)):
        jar.take(skip=[7, 10], cut=invert(cut))
    jar.drop(
        "Neck",
        (0.414, 0.147),
        (-1.092, 0.092, 0.847),
        center=(0, 0, 1.12),
        skip=[7, 10],
        cut=cut,
        kind="roll",
    )
    for j, (x, y, r) in enumerate([(-0.214, -0.604, 0.433), (0.571, -0.529, -0.432)]):
        jar.drop(
            "Handle" + str(j),
            (x, y),
            (-1.522, 0.116, r),
            pick=[7 + j * 3],
            kind="bounce",
        )
    fragments(
        (0.05, -0.198, 0),
        1.148,
        0.691,
        26,
        ["e5a36e", "Jbc5526", "J36202a"],
        0.095,
        0.053,
        45,
    )


def filament_box():
    lamps = Original(
        256,
        "Crunched load of bulbs",
        "Broke open the upper crate slat and tipped the front row of lamps from their cardboard cells. Two bulbs keep their glass and the other two expose a bent filament over the screw cap",
    )
    cut = plane((1, 0.276, -0.467), -0.253, board(honey))
    dark = {"Lfea728": "c07835"}
    with at((-0.12, 0.267, 0)):
        lamps.take(
            skip=[
                14,
                21,
                32,
                34,
                *range(91, 99),
                *range(100, 108),
                *range(109, 117),
                *range(118, 126),
            ],
            paint=dark,
        )
        lamps.take(pick=[14], cut=invert(cut))
    lamps.drop(
        "Slat",
        (0.671, -0.369),
        (-1.547, -0.077, -0.179),
        pick=[14, 21, 32, 34],
        center=(0.299, -0.487, 0.26),
        cut=cut,
    )
    positions = [
        (-0.764, -0.388, -0.327),
        (-0.286, -0.621, -0.782),
        (0.031, -0.389, -0.213),
        (0.477, -0.728, 1.238),
    ]
    for j, (x, y, a) in enumerate(positions):
        k = 91 + j * 9

        def bend(v):
            t = soften((v.z - 0.378) / 0.153)
            return v.x - 0.054 * t, v.y + 0.013 * t, v.z - 0.032 * t

        cracked = j in (0, 2)
        lamps.drop(
            "Bulb" + str(j),
            (x, y),
            (-1.426 if not cracked else -1.687, 0.167, a),
            pick=range(k, k + 8),
            skip=[k + 2, k + 7] if cracked else [],
            paint=dark,
            bend=bend if cracked else None,
            kind="roll",
        )
    glass_chips(
        (0.028, -0.369), 0.979, 0.528, 34, 0.047, 93, ["Tfffbd6", "Hfef5cf", "Hc7eaf7"]
    )
    fragments(
        (0.684, -0.315, 0),
        0.524,
        0.349,
        9,
        [board("aa693a"), board(honey)],
        0.077,
        0.025,
        32,
    )


def snowglobe_thaw():
    globe = Original(
        258,
        "Leaking dome",
        "Opened a sloping break in the dome over the little delivery van. One snow-covered spruce came loose and the snow has washed out into the runnel around the red base",
    )
    cut = plane((0.251, -0.487, 1), 0.658, None)
    with at((-0.258, 0.11, 0)):
        globe.take(skip=[18, *range(49, 55)])
        globe.take(pick=[18], cut=invert(cut))
        axis = V(cut[0]).normalized()
        # The shear passes almost exactly through the sphere's equator.
        center = V((0, 0, 0.657))
        d = (cut[1] - center.dot(cut[0])) / cut[0].length
        ring(
            center + axis * d, sqrt(0.55**2 - d * d), 0.006, "Wb9ebf4", axis, n=48, k=5
        )
    globe.drop("Spruce", (0.424, -0.417), (-1.54, 0.367, -1.043), pick=range(49, 55))
    pool("Melt", (0.106, -0.319), 0.799, 0.316, "W73d5e2", 0.021, 0.179, 6, 9, white)
    glass_chips((0.132, -0.181), 0.844, 0.497, 22, 0.105, 9)
    crumbs((0.14, -0.267), 0.793, 0.439, white, 68, 0.017, 378)


def aquarium_leak():
    tank = Original(
        303,
        "Tank front chipped, water retained below break",
        "Broke the top right corner out of the front pane and drew a branching crack to the waterline. The three fish and their tails still move under the lower water surface with the orange harness in place",
    )
    cut = plane((0.635, 0, 1), 1.315, "Wc9faff")
    tank.take(skip=[23, *range(65, 73), *range(131, 139)])
    tank.take(pick=[23], cut=invert(cut))
    tank.take("Harness")

    def level(v):
        return v.x, v.y, 0.158 + 0.667 * (v.z - 0.158)

    tank.take("Slosh", bend=level)
    for path in [
        [
            (0.284, 1.132),
            (0.104, 1.058),
            (0.135, 0.962),
            (-0.127, 0.919),
            (-0.211, 0.739),
        ],
        [(0.135, 0.962), (0.218, 0.942), (0.28, 0.829)],
        [(0.51, 0.989), (0.405, 0.941), (0.404, 0.866), (0.335, 0.833)],
        [(0.405, 0.941), (0.318, 0.924), (0.279, 0.903)],
    ]:
        hairline([(x, -0.409, z) for x, z in path], "347189", 0.005)
    for j, (x, y, z) in enumerate(
        [(-0.315, -0.111, 0.546), (-0.061, -0.134, 0.445), (0.313, -0.107, 0.547)]
    ):
        name = "Goldfish_" + str(j + 1)
        tail = "Tail_" + str(j + 1)
        p = tank.parts[name].pos
        with at(V((x, y, z)) - p), part(name, p):
            tank.take(name)
            with part(tail, tank.parts[tail].pos):
                tank.take(tail)
        role(name, "swim")
        role(tail, "fin")
    tank.drop(
        "Pane",
        (0.521, -0.607),
        (-1.549, 0.005, -0.695),
        pick=[23],
        center=(0.49, -0.4, 1.084),
        cut=cut,
    )
    pool("Spill", (0.066, -0.566), 0.854, 0.331, "W53c5d8", 0.022, 0.166, 4, 8, white)
    glass_chips((0.259, -0.507), 0.774, 0.473, 14, 0.089, 17)
