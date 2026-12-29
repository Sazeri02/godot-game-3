"""Kinematic set pieces for route artists. Motion suggestions use Godot local axes."""

from fleet import *
from roadway import *


def motion(pivot, axis, limits=None, op="rot"):
    import clay

    info = clay.model.info.setdefault("motion", {})
    if pivot not in clay.model.parts:
        raise KeyError(pivot)
    info[pivot] = dict(axis=axis, action=op, range=limits)


def rail_base(l, c, span, paired=True, deck=True):
    """Wheel contact sits at the datum, 1447 mm track centers."""
    note(ground=0, rail_spacing=1.447)
    r = 0.337
    box((0, 0, 0.708), (1.287, l - 0.442, 0.293), iron)
    if deck:
        box((0, 0, 0.948), (2.684, l, 0.279), c, 0.063)
    for t in sides:
        key = "Front" if t < 0 else "Rear"
        p = (0, t * span, 0.545)
        with part(key + "Bogie", p):
            box(p, (1.079, 2.014 if paired else 0.719, 0.409), iron)
            for j, u in enumerate([-0.614, 0.614] if paired else [0]):
                y = t * span + u
                with part(key + "Axle" + str(j), (0, y, r)):
                    cyl((0, y, r), 0.103, 1.78, gun, X)
                    for s in sides:
                        x = 0.7235 * s
                        cyl((x, y, r), r, 0.173, gun, X, 0.026, 18)
                        cyl((0.642 * s, y, r), r + 0.032, 0.049, iron, X, 0.013, 18)
                        cyl((0.81 * s, y, r), 0.232, 0.061, iron, X)
                for s in sides:
                    x = s * 0.994
                    box((x, y, 0.421), (0.271, 0.352, 0.359), gun, 0.054)
                    cyl((x + s * 0.131, y, 0.39), 0.097, 0.153, iron, X)
                    if detail(
                        "Rail bearing caps, buffer pads and three-quarter springs"
                    ):
                        bolt((x + s * 0.213, y, 0.389), 0.046, X)
                        for k in range(3):
                            cyl(
                                (x, y, 0.597 + 0.063 * k),
                                0.127,
                                0.048,
                                steel,
                                Z,
                                0.016,
                                10,
                            )
            for s in sides:
                box(
                    (s * 1.011, t * span, 0.617),
                    (0.167, 1.962 if paired else 0.737, 0.127),
                    iron,
                )
        y = t * l * 0.5
        box((0, y, 0.734), (2.629, 0.149, 0.393), c)
        for u in sides:
            disk((0.866 * u, y + t * 0.129, 0.751), 0.125, 0.271, gun)
            disk((0.866 * u, y + t * 0.246, 0.751), 0.216, 0.132, iron)
        disk((0, y + 0.206 * t, 0.774), 0.104, 0.504, iron)
        box((0, y + 0.389 * t, 0.774), (0.239, 0.204, 0.156), gun)
        socket(key + "Coupler", (0, y + 0.456 * t, 0.774))
        for s in sides:
            box((1.148 * s, y - t * 0.466, 0.687), (0.493, 0.738, 0.089), steel)


def caution(p, w, h=0.218, c=gold, k=6):
    box(p, (w, 0.138, h), c)
    with at(p):
        stripes((0, -0.071, 0), w * 0.948, h * 0.847, iron, k)
        with at((0, 0.071, 0), (0, 0, P)):
            stripes(O, w * 0.948, h * 0.847, iron, k)


def warning_lamp(p, c=orange, r=0.118):
    with at(p):
        cyl((0, 0, 0.16 * r), r * 1.293, r * 0.447, gun)
        cyl((0, 0, 1.073 * r), r, 1.657 * r, c, b=r * 0.325)
        if detail("Wire guard and beacon gasket"):
            ring((0, 0, 0.704 * r), r, 0.095 * r, chrome, n=12, k=5)
            cyl((0, 0, 1.874 * r), 0.617 * r, 0.173 * r, steel)


def girder(p, q, w, c=gun):
    with at(p, aim(V(q) - V(p))):
        l = (V(q) - V(p)).length
        box((0, 0, l * 0.5), (0.119 * w, 0.868 * w, l), c)
        for t in sides:
            box((0, t * 0.449 * w, l * 0.5), (0.807 * w, 0.121 * w, l), tone(c, 1.089))


def trellis(p, q, w, c, n=6, both=False):
    with at(p, aim(V(q) - V(p))):
        l = (V(q) - V(p)).length
        for t in sides:
            for u in sides:
                box(
                    (t * w * 0.437, u * w * 0.437, l * 0.5),
                    (0.132 * w, 0.132 * w, l),
                    c,
                )
            for j in range(n):
                d = w * 0.429 * (-1) ** j
                beam(
                    (t * w * 0.424, d, l * j / n),
                    (t * w * 0.424, -d, l * (j + 1) / n),
                    w * 0.083,
                    c,
                )
                if both:
                    beam(
                        (d, t * w * 0.427, l * j / n),
                        (-d, t * w * 0.427, l * (j + 1) / n),
                        w * 0.083,
                        c,
                    )


def block_foot(x, y, base, height, w=0.928, col=stone):
    box((x, y, base + height * 0.5), (w, w, height), col, 0.046)
    for z in (0.106, height - 0.121):
        box((x, y, base + z), (w * 1.122, w * 1.121, 0.226), tone(col, 0.803))


def bearing(p, r, d, c=gun, axis=X):
    cyl(p, r, d, c, axis, 0.057 * r)
    for t in sides:
        mid = V(p) + t * d * 0.514 * V(axis)
        cyl(mid, r * 0.643, d * 0.084, steel, axis)
        if detail("Split bearing covers with lock nuts"):
            bolt(mid + V(axis) * t * d * 0.063, r * 0.292, axis, iron)


def conveyor(p, width, length, tilt=0, label="Feed", color=orange):
    with at(p, (tilt, 0, 0)):
        for j, t in enumerate(sides):
            key = label + "Roller" + str(j)
            with part(key, (0, t * length * 0.5, 0)):
                cyl((0, t * length * 0.5, 0), 0.215, width, gun, X, n=18)
                bearing((0, t * length * 0.5, 0), 0.119, width + 0.539, iron)
            motion(key, "x")
            x = t * (width * 0.5 + 0.089)
            box((x, 0, 0), (0.145, length + 0.41, 0.317), color)
            if detail("Self-cleaning slats, bearing ends and motor belt guards"):
                studs(
                    (x + t * 0.076, -length * 0.44, 0.003),
                    (x + t * 0.076, length * 0.44, 0.003),
                    6,
                    0.043,
                    X,
                    steel,
                )
        for t in sides:
            box((0, 0, t * 0.197), (width, length, 0.057), rubber)
        for u in row(
            max(3, round(length / 0.421)), length / max(3, round(length / 0.421))
        ):
            box((0, u, 0.242), (width - 0.076, 0.068, 0.049), gun)
        socket(label + "In", (0, -length * 0.49, 0.258))
        socket(label + "Out", (0, length * 0.49, 0.258))


def gantry(w, h, d=2.176, c=mustard):
    for t in sides:
        x = t * (w * 0.5 + 0.463)
        box((x, 0, 0.242), (0.966, d + 0.448, 0.476), gun)
        for s in sides:
            y = s * (d * 0.49 - 0.192)
            beam((x, y, 0.297), (x, s * 0.289, h - 0.163), 0.332, c)
        box((x, 0, h * 0.48), (0.275, 1.283, 0.242), c)
        box((x, 0, 0.641), (0.751, d * 0.967, 0.489), iron)
        if detail("Gantry stabilizers, stepped foundation and diagonal hazard stripes"):
            for v in row(3, 0.281):
                box(
                    (x + 0.037 * t, v, 0.642),
                    (0.752, 0.156, 0.459),
                    gold,
                    0,
                    (-0.211, 0, 0),
                )
            warning_lamp((x, 0, h + 0.342), red, 0.143)
    girder((-w * 0.5 - 1.062, 0, h), (w * 0.5 + 1.062, 0, h), 0.753, c)


def safety_rail(p, l, h=1.076, c=orange, n=5):
    with at(p):
        for x in row(n, l / (n - 1)):
            cyl((x, 0, h * 0.501), 0.046, h, c)
        for z in (h * 0.497, h * 0.978):
            cyl((0, 0, z), 0.055, l + 0.147, c, X)


def teeth_wheel(p, r, depth, n, c=gun, axis=X):
    with at(p, axes(axis), scale=(r, r, depth)):
        cyl(O, 0.899, 1, c, n=2 * n)
        for j in range(n):
            with at(rot=(0, 0, j * T / n)):
                box((0.891, 0, 0), (0.203, 2.823 / n, 0.911), c, 0.037)
        for t in sides:
            cyl((0, 0, t * 0.493), 0.721, 0.067, iron)
            cyl((0, 0, t * 0.521), 0.269, 0.117, steel)
            for x, y in circle(5):
                bolt((x * 0.516, y * 0.516, t * 0.546), 0.071, Z, gun)
