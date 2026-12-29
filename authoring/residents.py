"""Assemble the rigid resident parts in the authored rest pose."""

from gestures import *


def resident(
    d,
    revision,
    hat=None,
    size=1.0,
    o=None,
    bag=None,
    right="",
    left="",
    tool=None,
    other=None,
    wearing=(),
):
    note(
        rig="articulated",
        distant_error=0.048,
        avatar_scale=size,
        head_euler_xyz=list(d.look),
        wearing=list(wearing),
    )
    o = o or Outfit()
    with at(scale=size), limb("Hips", (0, 0, 0.69), "y", [-39, 39]):
        trousers(d, o, size)
        with limb("Chest", (0, 0, 0.782), "y", [-29, 29]):
            jacket(d, o, bag)
            put_arm(d, o, 1, right, tool)
            put_arm(d, o, -1, left, other)
            if o.extra == "band":
                drum()
            if o.extra == "juggle":
                cascade(o)
            if o.extra == "orchard":
                aim = positions(1, o, "serve")[3]
                with part("Tray", (0, aim.y, aim.z)), at((0, aim.y, aim.z)):
                    fruit_tray(aim.x)
                note(paired_item="Tray")
            with resthead((0, -0.016, 1.473), (0, 0, 1.276), d.look):
                face(d, hat)
    # Keep the body and both boot contacts on their articulated joints. Character
    # dimensions and centres are rest-frame metres, exactly as in the GLB.
    foot = 0.052 + o.boot_lift * 0.5

    def box_at(key, p, extent):
        bounds_body(V(p) * size, V(extent) * size, key=key)

    box_at("Head", (0, -0.016, 1.48), (0.365, 0.341, 0.398))
    box_at("Chest", (0, -0.004, 1.006), (o.width * 1.736, 0.279 * o.depth, 0.321))
    box_at("Hips", (0, 0.013, 0.687), (o.seat * 1.706, 0.252, 0.217))
    for s in sides:
        key = sign(s)
        box_at(
            "Thigh" + key,
            (s * 0.107 * o.leg, -0.009, 0.507),
            (0.155 * o.leg, 0.159, 0.255),
        )
        box_at(
            "Shin" + key,
            (s * 0.113 * o.leg, -0.011, 0.249 + o.boot_lift * 0.5),
            (0.13, 0.127, 0.244 - o.boot_lift),
        )
        box_at(
            "Foot" + key,
            (s * 0.125 * o.leg, 0.021 + s * o.step - 0.047, foot),
            (0.141 * o.boot, 0.248 * o.boot, foot * 2),
        )
    edit(revision)
