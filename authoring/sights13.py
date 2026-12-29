"""Construction details for large place-specific models.

The street lies on local -Y, Godot +Z. Arrival keeps room for a stationary
pickup on that side. Entry is a pedestrian stop or the start of a driving lane.
"""

from masonry import *
from signwriting import enamel
from screenprint import Print, plate, round_loop
from pelt import sections, oval_form, flute, lock

porcelain = "fff4d9"
gesso = "f7deba"
dune = "Ncd9766"
oxblood = board("973843")
moss = "U547533"
patina = "347e78"
midnight = "18334e"
corbel = "dcc5a7"
greyrock = "Q736e6a"
umberbeam = board("673628")
biscuit = board("c99561")
sleeperwood = board("74503a")


def world(p):
    v = source.model.world(p)
    return [round(k, 6) for k in [v.x, v.z, -v.y]]


def collider(p, d, node="Hull", yaw=0):
    """Low cost oriented approximation of major surfaces, metre units."""
    basis = source.model.linear
    forward = (basis @ V(F)).normalized()
    right = (basis @ V(X)).normalized()
    if abs(forward.z) > 0.0001 or abs(right.z) > 0.0001:
        raise ValueError("Level boxes only")
    angle = degrees(atan2(forward.x, -forward.y)) + yaw
    v = [float((basis @ V(v)).length) * m for v, m in zip([X, Y, Z], d)]
    item = dict(part=node, p=world(p), size=[round(v[i], 6) for i in (0, 2, 1)])
    if abs(angle) > 0.0001:
        item.update(yaw=round(angle, 5))
    source.model.info.setdefault("site_boxes", []).append(item)


def base_box(w, d, h, z=0, x=0, y=0, node="Hull"):
    collider((x, y, z + h * 0.5), (w, d, h), node)


def post_box(p, r, h, node="Hull"):
    collider((p[0], p[1], p[2] + h * 0.5), (r * 1.63, r * 1.63, h), node)


def crossing(half, width, height, x=0, z=0, key="Entry", driver="", angle=0):
    if "Mount_" + key not in source.model.parts:
        socket(key, (x, -half, z))
    socket("Exit", (x, half, z))
    route_mark(
        key,
        width,
        height,
        "vehicle",
        (x, 0, z + 0.038),
        driver=driver or None,
        opening=angle if driver else None,
        length=half * 2,
    )
    desc = source.model.info["passages"][key]
    desc.update(drive_inside=half + 2.7, reverse=True)
    note(landmark_lane=key)


def dropoff(key, p, cargo, heading=0):
    """Mark the supporting surface at the centre of a particular delivery."""
    if "Mount_" + key not in source.model.parts:
        socket(key, p)
    note(receive=dict(slot=key, default=cargo, yaw=heading))


def animate(key, speed, start=0, wave=0, phase=0):
    """Degrees or metres per second, or oscillation frequency if wave is given."""
    data = dict(speed=speed)
    if start:
        data.update(start=start)
    if wave:
        data.update(wave=wave)
    if phase:
        data.update(phase=phase)
    source.model.info.setdefault("site_cycle", {})[key] = data


def final_site(ident, family):
    m = source.model
    info = m.info
    info["ground"] = 0
    if not info.get("site_boxes"):
        raise ValueError(("No collider", ident))
    y = min(v.y for piece in m.parts.values() for v in piece.v)
    if "Mount_Entry" not in m.parts:
        socket("Entry", (0, y - 0.681, 0))
    entry = m.parts["Mount_Entry"].pos
    if "Mount_Arrival" not in m.parts:
        socket("Arrival", (entry.x, min(y, entry.y) - 3.103, 0))
    for k in info.get("motion", {}):
        if k not in info.get("linked_only", []):
            info.setdefault("clearance", []).append(k)
    if not info.get("clearance"):
        info.pop("clearance", None)
    note(district=family, distant_error=0.021)


def radial(a, r, z=0):
    return V((r * cos(a), r * sin(a), z))


def moulding(p, r, h, c, n=24):
    with at(p, scale=(r, r, h)):
        turned(
            O,
            [
                (0.909, 0),
                (1, 0.11),
                (0.986, 0.4),
                (0.934, 0.637),
                (0.918, 0.896),
                (0.966, 1),
            ],
            c,
            n,
        )


def arch_points(w, h, r, n=16):
    return [(-w / 2, 0), (w / 2, 0)] + [
        (w / 2 * cos(i * P / n), h - r + r * sin(i * P / n)) for i in range(n + 1)
    ]


def fanlight(w, h, r, c, glass0="385779", edge=0.071, n=2, glazed=True):
    with at((0, -0.053, 0)):
        path = arch_points(w, h, r)
        if glazed:
            poly(path, 0, 0.045, glass0, F)
        tube([(x, -0.028, z) for x, z in path], edge, c, n=7, loop=True)
        box((0, -0.057, 0.0), (w + 0.312, 0.24, 0.13), tone(c, 0.94), 0.012)
        bar = max(0.024, edge * 0.617)
        for x in row(n - 1, w / n):
            t = h - r + r * sqrt(1 - (2 * x / w) ** 2)
            box((x, -0.03, t * 0.5), (bar, 0.093, t), c, 0)
        for t in [0.464 * h, h - r]:
            box((0, -0.042, t), (w, 0.096, bar), c, 0)
        for s in sides:
            beam(
                (0, -0.049 + s * 0.006, h - r),
                (s * 0.346 * w, -0.049 + s * 0.006, h - r + 0.722 * r),
                (bar, 0.075),
                c,
            )


def clock13(p, r, frame=patina, base=porcelain, mechanism=None, light="244054"):
    with at(p, scale=r):
        disk(O, 1.044, 0.212, frame, n=36, b=0.038)
        disk((0, -0.107, 0), 0.891, 0.064, base, n=32, b=0.01)
        ring((0, -0.125, 0), 0.913, 0.041, brass, F, n=36, k=7)
        for j in range(12):
            with at(rot=(0, j * T / 12, 0)):
                box(
                    (0, -0.148, 0.743),
                    (
                        0.078 if j % 3 == 0 else 0.046,
                        0.027,
                        0.189 if j % 3 == 0 else 0.114,
                    ),
                    light,
                    0.003,
                )
        for i, (length, angle) in enumerate([(0.561, -1.024), (0.742, 1.146)]):
            name = (
                mechanism + ("Hour" if i == 0 else "Minute")
                if mechanism is not None
                else None
            )
            origin = (0, -0.193 - i * 0.059, 0)

            def hand():
                with at(origin, (0, angle, 0)):
                    poly(
                        [
                            (-0.048, -0.161),
                            (0.048, -0.161),
                            (0.037, length * 0.651),
                            (0.096, length * 0.741),
                            (0, length),
                            (-0.096, length * 0.741),
                            (-0.037, length * 0.651),
                        ],
                        0,
                        0.038,
                        light,
                        F,
                    )
                    disk(
                        (0, 0, 0),
                        0.118,
                        0.056 if r > 1.4 else 0.049,
                        light,
                        n=13,
                        b=0.007,
                    )
                    if i == 1:
                        disk((0, -0.024, 0), 0.077, 0.034, gilt, n=12)

            if name:
                with part(name, origin):
                    hand()
                oblique(name, (0, 1, 0))
            else:
                hand()
        if mechanism is not None:
            source.model.info.setdefault("drive_ratios", {})[mechanism + "Minute"] = {
                mechanism + "Hour": 1 / 12
            }
            animate(mechanism + "Minute", 6.0)
        disk((0, -0.14, 0), 0.161, 0.043 if r > 1.4 else 0.038, frame, n=14)


def mast(p, h, col, scale=1, lean=0.0):
    with at(p):
        cyl((0, 0, h * 0.5), 0.046 * scale, h, brass, n=10, b=0.006)
        ell((0, 0, h), 0.102 * scale, gilt, n=11)
        q = []
        for a in [0, 1]:
            curve = []
            for j in range(15):
                t = j / 14
                curve.append(
                    (
                        scale * (0.013 + 1.628 * t),
                        scale * 0.094 * sin(t * 6.971),
                        h
                        - scale
                        * (
                            0.115
                            + 0.79 * (1 - t * 0.774) * a
                            + 0.118 * sin(6.7 * t)
                            + t * lean
                        ),
                    )
                )
            q.append(curve)
        surface(q, col, back=col, thickness=0.022)


def copper_hat(p, r, h, c, n=18):
    with at(p):
        prof = [
            (r * 0.956, -0.089),
            (r, 0.0),
            (r * 0.991, 0.107),
            (r * 0.933, 0.162),
            (r * 0.713, h * 0.234),
            (r * 0.165, h * 0.764),
            (r * 0.054, h),
        ]
        turned(
            O,
            prof,
            c,
            n=n,
            shade=lambda a, R, z, j: tone(
                c, 0.914 + 0.107 * (j >= 2) + 0.04 * sin(6 * a)
            ),
        )
        for a in [T * j / n for j in range(0, n, 2)]:
            tube(
                [radial(a, R + 0.013, z) for R, z in prof[2:]],
                0.031,
                tone(c, 1.207),
                n=6,
            )
        ell((0, 0, h + 0.041), 0.147, brass, n=11)


def arc_post(p, r, h, c, cap=porcelain):
    with at(p):
        turned(
            O,
            [
                (r * 1.31, 0.0),
                (r * 1.42, 0.063),
                (r * 1.411, 0.162),
                (r * 1.079, 0.251),
                (r, 0.361),
                (0.879 * r, h - 0.316),
                (r * 1.131, h - 0.178),
                (r * 1.342, h - 0.078),
                (r * 1.335, h + 0.018),
            ],
            c,
            n=12,
        )
        cyl((0, 0, h - 0.256), r * 1.156, 0.09, cap, n=14, b=0.007)


def bell_bushings(p, r):
    """Fit the city bell's bronze shaft collars to the larger bell scales."""
    with at(p, scale=r):
        for s in sides:
            with at((s * 0.914, 0, -0.079), rot=axes(X)):
                turned(
                    O,
                    [(0.092, -0.029), (0.154, -0.029), (0.151, 0.006), (0.093, 0.006)],
                    brass,
                    13,
                    closed=True,
                    cap=False,
                )
