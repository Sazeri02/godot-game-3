"""The valley's plaster walls, casements, shutters and clay roofs.
Local coordinates face -Y. Openings are measured from the wall center plane.
"""

from forms import *
from joinery import chestnut, beech, walnut, inset_panel
from cottages import sprout, midnight

limewash = "ffe1a6"
trim = board("fff1d0")
larch = board("995132")
lagoon = board("237873")
cinnabar = "b4482b"
warmclay = "d86d43"
bluestone = "81818b"
sashglass = "G78b9d3"


def wall(w, z, h, holes, c=limewash, t=0.174):
    """Plaster core. The cut-outs are full openings, including from the inside."""
    prev = -w * 0.5

    def section(x1, x2, base, top):
        if x2 - x1 > 0.001 and top - base > 0.001:
            box(
                ((x1 + x2) * 0.5, 0, (base + top) * 0.5),
                (x2 - x1, t, top - base),
                c,
                0.002,
            )

    for mid, width, sill, rise in sorted(holes):
        left, right = mid - 0.5 * width, mid + 0.5 * width
        assert left >= prev - 0.001 and right <= w * 0.5 + 0.001
        assert sill >= z - 0.001 and sill + rise <= z + h + 0.001
        section(prev, left, z, z + h)
        section(left, right, z, sill)
        section(left, right, sill + rise, z + h)
        prev = right
    section(prev, w * 0.5, z, z + h)


def window_box(p, w, c=lagoon, buds=("ee5363", "f7b32e", "e9584e")):
    with at(p):
        box((0, 0, 0), (w, 0.278, 0.164), larch, 0.016)
        box((0, 0, 0.056), (w - 0.068, 0.242, 0.067), choc, 0.017)
        box((0, -0.142, 0.016), (w + 0.023, 0.043, 0.162), c, 0.011)
        for s in sides:
            box((s * 0.313 * w, 0.011, -0.093), (0.059, 0.351, 0.053), iron, 0.012)
            beam(
                (s * 0.313 * w, -0.089, -0.098),
                (s * 0.313 * w, 0.163, -0.21),
                0.047,
                iron,
                0.006,
            )
        for j, x in enumerate(row(7, w / 7.31)):
            h = 0.12 + 0.04 * cos(6 * j + 0.9)
            for k in (-1, 1):
                ell(
                    (x + 0.061 * k, -0.033 + 0.059 * k, h),
                    (0.119, 0.104, 0.084),
                    leaf if (j + k) % 3 else green,
                    n=8,
                    m=4,
                )
            a = (1.07, 0.163 * j, 0.279 * sin(j))
            flower((x, -0.049, h + 0.096), 0.088, buds[j % 3], ivory, 5, a)


def casement(spec, c=lagoon, shutters=True, flowers=False, curtain=True, light=False):
    x, w, z, h = spec
    with at((x, 0, z + 0.5 * h)):
        box(O, (w, 0.033, h), sashglass if not light else lamp, 0.003)
        for s in sides:
            box((s * (w * 0.5 - 0.03), 0, 0), (0.093, 0.212, h + 0.083), larch, 0.009)
            box((0, 0, s * (h * 0.5 - 0.033)), (w, 0.21, 0.083), trim, 0.009)
        box((0, -0.017, 0), (0.056, 0.091, h), trim, 0.006)
        for y in row(2, h * 0.32):
            box((0, -0.023, y), (w, 0.066, 0.049), trim, 0.005)
        box((0, -0.041, -h * 0.5), (w + 0.229, 0.378, 0.09), trim, 0.015)
        box((0, -0.044, h * 0.5 + 0.029), (w + 0.162, 0.259, 0.119), trim, 0.009)
        if curtain and not light:
            cyl((0, 0.161, h * 0.5 + 0.091), 0.014, w + 0.245, brass, X, n=9)
            for s in sides:
                disk(
                    (s * (w * 0.5 + 0.081), 0.123, h * 0.5 + 0.091), 0.023, 0.101, brass
                )
                pts = []
                for j in range(9):
                    t = j / 8
                    drop = sin(t * P) ** 2
                    inner = w * (0.147 + 0.207 * drop + 0.063 * cos(t * P))
                    pts.append(
                        [
                            (
                                s * (inner + (w * 0.568 - inner) * k / 8),
                                0.172 + 0.033 * cos(k * 2.673),
                                h * (t - 0.492) + 0.103 * t + 0.017 * sin(k),
                            )
                            for k in range(9)
                        ]
                    )
                surface(pts, "Fffdb9f", s < 0, back="Ff9e6bc", thickness=0.008)
                box(
                    (s * w * 0.465, 0.174, 0),
                    (0.244 * w, 0.086, 0.068),
                    "Fbd5633",
                    0.011,
                )
        if shutters:
            for s in sides:
                # Board-and-batten shutters with a cut lozenge above the middle brace.
                dw = w * 0.393
                with at(((0.5 * w + dw * 0.5 + 0.049) * s, -0.139, 0)):
                    with at(rot=(P / 2, 0, 0)):
                        a = 0.058 * w
                        cutout(
                            list(rim(dw, h, 0.024, 2)),
                            [
                                [
                                    (0, 0.204 * h - a * 1.46),
                                    (a, 0.204 * h),
                                    (0, 0.204 * h + a * 1.46),
                                    (-a, 0.204 * h),
                                ]
                            ],
                            0.066,
                            c,
                        )
                    for t in sides:
                        box(
                            (0, -0.042, t * h * 0.405),
                            (dw, 0.039, 0.089),
                            tone(c, 1.21),
                            0.011,
                        )
                        bolt((-s * dw * 0.339, -0.071, t * h * 0.405), 0.021, F, iron)
                        box(
                            (-s * dw * 0.489, 0.007, t * h * 0.405),
                            (0.112, 0.086, 0.049),
                            iron,
                            0.006,
                        )
                        box(
                            (t * dw * 0.236, -0.033, 0),
                            (0.007, 0.009, h - 0.024),
                            tone(c, 0.721),
                            0.002,
                        )
        if flowers:
            window_box((0, -0.217, -h * 0.5 - 0.122), w + 0.051, c)


def frontdoor(spec, c=lagoon, key="Door", number="17", swing=(-92, 0), spindle=0.091):
    x, w, z, h = spec
    with at((x, 0, z)):
        for s in sides:
            box((s * (w * 0.5 + 0.042), 0, h * 0.5), (0.127, 0.237, h), trim, 0.007)
        box((0, 0, h + 0.052), (w + 0.233, 0.248, 0.128), trim, 0.011)
        box((0, -0.077, 0.014), (w + 0.046, 0.259, 0.027), larch, 0.003)
        # Outward-swinging leaf. The fanlight is glazed in the door.
        pin = (-w * 0.5 + 0.021, -0.149, 0.491 * h)
        for y in [0.37, h - 0.362]:
            box(
                (-w * 0.5 - 0.053, -0.134, y - 0.123),
                (0.164, 0.069, 0.063),
                iron,
                0.006,
            )
            cyl((pin[0], pin[1], y - 0.119), 0.027, 0.077, iron, n=10)
        with part(key, pin):
            dw = w - 0.078
            window = h * 0.262
            hz = h - window - 0.124
            box((0, -0.033, hz * 0.5 + 0.02), (dw, 0.085, hz - 0.036), c, 0.009)
            for s in sides:
                box(
                    (s * (dw * 0.5 - 0.073), -0.033, hz + window * 0.5 - 0.01),
                    (0.146, 0.085, window + 0.079),
                    c,
                    0.005,
                )
                inset_panel(
                    (s * 0.207 * dw, -0.083, hz * 0.439),
                    dw * 0.349,
                    hz * 0.643,
                    c,
                    tone(c, 0.812),
                    b=0.032,
                )
            box((0, -0.033, h - 0.086), (dw, 0.085, 0.131), c, 0.006)
            box(
                (0, -0.033, hz + window * 0.5),
                (dw - 0.259, 0.027, window + 0.01),
                sashglass,
                0.008,
            )
            box(
                (0, -0.053, hz + window * 0.5),
                (0.051, 0.06, window + 0.12),
                trim,
                0.006,
            )
            box((0, -0.059, hz + window * 0.5), (dw - 0.247, 0.044, 0.043), trim, 0.005)
            flat_panel((0, -0.082, hz * 0.853), 0.265, 0.094, 0.031, 0.018, brass)
            digits((0, -0.102, hz * 0.853), number, 0.071, walnut)
            for s in sides:
                disk((dw * 0.414, s * 0.091 - 0.039, 0.96), 0.044, spindle, brass)
                ell((dw * 0.414, s * 0.151 - 0.039, 0.96), 0.061, gilt)
            for y in [0.37, h - 0.362]:
                cyl((pin[0], pin[1], y), 0.029, 0.156, iron, n=12)
                beam((pin[0], pin[1], y), (-dw * 0.363, -0.088, y), 0.057, iron, 0.006)
                bolt((-dw * 0.389, -0.119, y), 0.021, F, brass)
            socket(key + "_Knob", (dw * 0.414, -0.191, 0.96))
        motion(key, "y", list(swing))
        socket(key + "_Sill", (0, -0.161, 0.029))


def pantile_roof(w, d, drop, c=cinnabar, n=8, m=16):
    """The local ridge runs along X. Origin is the timber ridge center."""
    span = hypot(d * 0.5, drop)
    slope = atan2(drop, d * 0.5)
    width = w / m
    pitch = span / n
    for s in sides:
        with at(rot=(-s * slope, 0, 0), scale=(1, s, 1)):
            box((0, 0.5 * span, 0), (w, span, 0.103), larch, 0.012)
            box((0, span - 0.053, -0.042), (w + 0.108, 0.117, 0.224), trim, 0.013)
            for t in sides:
                box(
                    (t * w * 0.5, 0.5 * span, -0.043),
                    (0.111, span + 0.118, 0.219),
                    trim,
                    0.013,
                )
                for y in row(n, pitch):
                    bolt(
                        (t * (w * 0.5 + 0.052), 0.5 * span + y, -0.064), 0.019, X, iron
                    )
            for j in range(n):
                # Return both ends. A roll sits over each pan's left lap.
                y = pitch * (j + 0.455)
                for k, x in enumerate(row(m, width)):
                    tint = tone(c, rng().uniform(0.874, 1.16))
                    with at((x, y, 0.101), rot=(0.096, 0, 0)):
                        box(
                            (0, 0, -0.011),
                            (width, 0.989 * pitch * 1.079, 0.067),
                            tint,
                            0.011,
                        )
                        with at((-0.401 * width, 0, 0.003), rot=(P / 2, 0, 0)):
                            cross = [
                                (-0.054, 0),
                                (-0.046, 0.04),
                                (0, 0.061),
                                (0.044, 0.042),
                                (0.061, 0),
                            ]
                            poly(cross, 0, pitch * 1.041, tone(tint, 1.102), Z)
    for x in row(m, width):
        with at((x, 0, 0.133), rot=SIDE):
            poly(
                [
                    (-0.164, -0.066),
                    (-0.123, 0.031),
                    (-0.079, 0.099),
                    (0, 0.115),
                    (0.086, 0.097),
                    (0.141, 0.037),
                    (0.167, -0.063),
                ],
                0,
                width - 0.005,
                tone(c, 1.143),
            )
    beam((-w * 0.5, 0, -0.057), (w * 0.5, 0, -0.057), 0.208, walnut, 0.016)


def lantern_bracket(p, scale=1):
    with at(p, scale=scale):
        disk(O, 0.102, 0.086, iron)
        tube(
            [(0, 0, 0), (0, -0.166, 0.044), (0, -0.283, 0.014), (0, -0.293, -0.077)],
            0.032,
            iron,
            n=7,
        )
        cyl((0, -0.291, -0.119), 0.161, 0.113, iron, r2=0.056, n=6)
        cyl((0, -0.291, -0.293), 0.097, 0.243, lamp, r2=0.141, n=6)
        cyl((0, -0.291, -0.434), 0.109, 0.052, iron, n=6)
        for x, y in circle(6):
            stick(
                (x * 0.097, -0.291 + y * 0.097, -0.419),
                (x * 0.142, -0.291 + y * 0.142, -0.171),
                0.009,
                iron,
                n=6,
            )
        ell((0, -0.291, -0.483), 0.042, brass, n=8)


def farmhouse():
    # The house rides on four transverse lifting beams with accessible ends.
    base = 0.474
    for y in [-2.726, -1.471, 0.632, 2.629]:
        box((0, y, 0.117), (5.886, 0.237, 0.234), walnut, 0.017)
        for t in sides:
            box((2.782 * t, y, 0.119), (0.199, 0.252, 0.226), gun, 0.018)
            bolt((2.799 * t, y - 0.127, 0.121), 0.046, F, steel)
            ring((2.964 * t, y, 0.12), 0.082, 0.019, brass, X, n=12, k=5)
    for x in row(7, 0.857):
        box((x, -0.082, 0.309), (0.139, 6.191, 0.166), larch, 0.012)
    planks((0, -0.08, base - 0.048), (5.556, 6.232, 0.096), beech, 23, True, 0.004)
    for s in sides:
        box((s * 2.727, -0.07, 0.346), (0.133, 6.235, 0.251), chestnut, 0.013)
        box((0, 3.09 * s - 0.076, 0.343), (5.482, 0.122, 0.25), chestnut, 0.011)
    # Wall, casements and shutters share clear opening dimensions.
    opening = (0, 1.124, base, 2.119)
    lights = [(1.766 * s, 0.928, 1.434, 1.113) for s in sides]
    with at((0, -1.794, 0)):
        wall(5.54, base, 2.951, [opening, *lights])
        for spec in lights:
            casement(spec, lagoon)
        frontdoor(opening, number="17")
        lantern_bracket((0.843, -0.11, 2.418), 0.693)
        box((-0.801, -0.174, 1.559), (0.31, 0.182, 0.383), board("d04430"), 0.036)
        box((-0.801, -0.176, 1.771), (0.381, 0.23, 0.079), larch, 0.021)
        box((-0.801, -0.264, 1.636), (0.229, 0.029, 0.044), iron, 0.006)
        flat_panel((-0.801, -0.271, 1.497), 0.193, 0.094, 0.018, 0.014, ivory)
    with at((0, 2.945, 0), rot=(0, 0, P)):
        rear = [(-1.378, 1.156, 1.465, 1.037), (1.296, 1.102, 1.678, 0.954)]
        wall(5.541, base, 2.951, rear)
        for k, spec in enumerate(rear):
            casement(spec, lagoon, flowers=(k == 0))
    for s in sides:
        with at((s * 2.676, 0.576, 0), rot=(0, 0, P * 0.5 * s)):
            side = [(-1.047, 0.979, 1.271, 1.274), (1.022, 1.011, 1.271, 1.274)]
            wall(4.614, base, 2.896, side)
            for i, spec in enumerate(side):
                casement(spec, lagoon, flowers=(s == 1 or i == 1))
            # End gable. A slatted round vent and a timber collar below the ridge.
            poly([(-2.462, 3.298), (2.454, 3.298), (0, 4.947)], 0, 0.174, limewash, F)
            box((0, -0.023, 3.361), (4.872, 0.239, 0.146), chestnut, 0.013)
            disk((0, -0.071, 4.045), 0.343, 0.113, midnight)
            ring((0, -0.157, 4.045), 0.346, 0.058, trim, F, n=22, k=7)
            for j in range(-2, 3):
                box(
                    (0, -0.162, 4.045 + j * 0.104),
                    (0.631 - 0.052 * j * j, 0.089, 0.042),
                    lagoon,
                    0.009,
                    (-0.264, 0, 0),
                )
            for t in sides:
                beam(
                    (t * 2.094, -0.114, 3.421),
                    (t * 0.343, -0.114, 4.615),
                    (0.127, 0.104),
                    larch,
                    0.01,
                )
                box((t * 1.032, -0.091, 3.76), (0.121, 0.129, 0.707), larch, 0.009)
                # Knee braces under the roof overhang.
                box((t * 2.051, -0.182, 3.33), (0.133, 0.526, 0.118), walnut, 0.012)
                beam(
                    (t * 2.051, -0.076, 3.019),
                    (t * 2.051, -0.406, 3.319),
                    0.094,
                    chestnut,
                    0.011,
                )
        for y in (-1.77, 2.914):
            box((s * 2.682, y, 1.939), (0.221, 0.22, 2.946), trim, 0.017)
    box((0, 0.579, 3.39), (5.546, 0.154, 0.19), walnut, 0.019)
    # Small veranda on the outgoing road, overhang shallow enough to clear the eaves.
    for x in [-2.513, -0.763, 0.763, 2.513]:
        box((x, -3.038, 1.567), (0.136, 0.137, 2.23), trim, 0.013)
        box((x, -3.038, 0.763), (0.176, 0.176, 0.572), lagoon, 0.013)
        for z, h in [(1.041, 0.095), (2.454, 0.125)]:
            box((x, -3.038, z), (0.209, 0.193, h), larch, 0.012)
        beam((x, -3.037, 2.056), (x, -2.528, 2.663), 0.077, larch, 0.01)
    for s in sides:
        for z in [0.603, 1.292]:
            box((s * 1.639, -3.038, z), (1.768, 0.103, 0.105), trim, 0.011)
            box((s * 2.514, -2.421, z), (0.11, 1.194, 0.113), trim, 0.009)
        for u in row(8, 0.186):
            box((s * 1.639 + u, -3.033, 0.963), (0.094, 0.064, 0.666), lagoon, 0.009)
        for v in row(5, 0.204):
            box((s * 2.514, -2.453 + v, 0.966), (0.072, 0.093, 0.672), lagoon, 0.009)
        for t in sides:
            beam(
                (s * 1.628 + t * 0.861, -3.04, 2.121),
                (s * 1.628 + t * 0.364, -3.04, 2.582),
                0.078,
                trim,
                0.009,
            )
        sprout((s * 1.951, -2.51, 0.478), 0.23, "e8583c" if s > 0 else "fac438")
    box((0, -3.012, 2.665), (5.632, 0.159, 0.113), chestnut, 0.016)
    with at((0, -2.536, 2.813), rot=(0.199, 0, 0)):
        box(O, (5.943, 1.615, 0.111), board("985036"), 0.011)
        box((0, -0.783, -0.047), (5.978, 0.126, 0.203), trim, 0.014)
        for j, x in enumerate(row(19, 0.311)):
            box(
                (x, 0, 0.068),
                (0.316, 1.638, 0.041),
                tone("b74b35", 1 + 0.051 * cos(j * 15)),
                0.006,
            )
            box((x + 0.14, 0, 0.102), (0.034, 1.636, 0.051), cinnabar, 0.006)
    for k in range(3):
        y = -3.226 - 0.201 * k
        h = base * (3 - k) / 3
        box((0, y, 0.5 * h), (1.463, 0.209, h), walnut, 0.018)
        box((0, y, h - 0.027), (1.493, 0.254, 0.057), beech, 0.011)
    # A small, unloaded room. Chimney aligned to the hearth on the back wall.
    with at((0, 1.219, 0)):
        box((0, 1.084, 0.56), (1.281, 0.868, 0.167), bluestone, 0.029)
        for s in sides:
            box(
                (s * 0.428, 1.131, 1.075), (0.229, 0.633, 0.911), board("804329"), 0.025
            )
        box((0, 1.397, 1.123), (0.739, 0.074, 1.083), iron, 0.009)
        box((0, 1.194, 1.52), (1.136, 0.694, 0.306), clay, 0.016)
        box((0, 1.149, 1.708), (1.294, 0.869, 0.136), walnut, 0.018)
        box((0, 1.24, 2.582), (0.819, 0.651, 1.696), stone, 0.033)
    # Roof group can be removed as a whole to furnish or inspect the room.
    with part("Roof", (0, 0.576, 3.361)):
        with at((0, 0.576, 4.989)):
            pantile_roof(6.093, 5.482, 1.801, n=8, m=18)
        for t in sides:
            box((0, 0.576 + t * 2.397, 3.294), (6.062, 0.169, 0.213), larch, 0.012)
            for x in row(8, 0.814):
                beam(
                    (x, 0.576, 4.908),
                    (x, 0.576 + t * 2.713, 3.113),
                    (0.133, 0.105),
                    walnut,
                    0.012,
                )
        # Tapered rendered stack, exposed bricks and two clay pots.
        with at((0, 2.461, 0)):
            box((0, 0, 4.304), (0.804, 0.684, 1.949), clay, 0.018)
            for i in range(-9, 4):
                for s in sides:
                    for x in [-0.207, 0.207]:
                        box(
                            (x, 0.333 * s, 4.822 + 0.144 * i),
                            (0.393, 0.064, 0.127),
                            tone("c46a48", 0.94 + 0.111 * sin(i * 3 + s + x)),
                            0.008,
                        )
                    box(
                        (0.402 * s, 0, 4.822 + 0.144 * i),
                        (0.06, 0.611, 0.129),
                        warmclay,
                        0.008,
                    )
            with at((0, 0, 3.984), rot=(-0.581, 0, 0)):
                box((0, 0, 0), (1.004, 0.984, 0.113), gun, 0.012)
            box((0, 0, 5.371), (0.937, 0.79, 0.156), stone, 0.022)
            for x in [-0.214, 0.214]:
                turned(
                    (x, 0, 5.402),
                    [
                        (0.169, 0),
                        (0.123, 0.241),
                        (0.151, 0.255),
                        (0.152, 0.334),
                        (0.092, 0.334),
                        (0.096, 0.179),
                    ],
                    clay,
                    n=16,
                    closed=True,
                )
    socket("Room", (0, 0.551, base))
    socket("Porch", (0, -2.417, base))
    note(clearance=["Door"], room_floor=base)
    focus(
        "Roof",
        "Hide the roof and chimney together for a top view of the unfurnished room.",
    )
    edit(
        "Framed a complete plaster farmhouse on four lifting beams. Cut eight glazed casements with shutters, curtains and flower boxes and set a working door beside the postbox. Fitted a tiled gable roof, chimney pots, cross-braced veranda and transport steps"
    )
