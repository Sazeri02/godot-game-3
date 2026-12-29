"""Assembly metadata for street props. Every bound is in the model's rest space.
Keep the rigid part name so a collider or light can follow its parent."""

from screenprint import *
from growth import rad, world_point, vary


def godot(v):
    return [round(a, 6) for a in (v.x, v.z, -v.y)]


def group_record(field, value):
    source.model.info.setdefault(field, []).append(value)


def blocker(p, d, rot=None, shape="box"):
    m = source.model
    mat3 = m.linear @ mat(rot)
    dims = [mat3.col[i].length * d[i] for i in range(3)]
    ax = [mat3.col[i].normalized() for i in range(3)]
    assert all(abs(ax[i].dot(ax[i - 1])) < 0.0001 for i in range(3))
    if mat3.determinant() < 0:
        ax[0] = -ax[0]
    group_record(
        "bounds",
        dict(
            kind=shape,
            part=m.active.name,
            origin=world_point(p),
            basis=[godot(ax[0]), godot(ax[2]), godot(-ax[1])],
            size=[round(dims[i], 6) for i in (0, 2, 1)],
        ),
    )


def round_post(p, r, h, axis=Z):
    blocker(p, (2 * r, 2 * r, h), axes(axis), "cylinder")


def bar_bound(a, b, r):
    a, b = V(a), V(b)
    round_post((a + b) * 0.5, r, (b - a).length, b - a)


def box_span(a, b, w, depth=None, rot=None):
    a, b = V(a), V(b)
    blocker((a + b) * 0.5, (w, depth or w, (b - a).length), rot or aim(b - a))


def place_seat(key, p, yaw=0):
    # Face forward unless the bench is turned in its own frame.
    socket(key, p)
    group_record(
        "seats",
        dict(
            anchor=key,
            forward=godot((source.model.linear @ mat((0, 0, yaw)) @ V(F)).normalized()),
            part=source.model.active.name,
        ),
    )


def bulb(key, p, hue, power, reach, aim_at=None, cone=49, channel="Lamp"):
    socket(key, p)
    value = dict(
        source=source.model.active.name,
        anchor=key,
        color=hue[-6:],
        energy=power,
        reach=reach,
        channel=channel,
    )
    if aim_at is not None:
        socket(key + "Aim", aim_at)
        value.update(aim=key + "Aim", cone=cone)
    group_record("bulbs", value)
