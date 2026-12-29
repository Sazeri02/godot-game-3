"""Dimensions are in metres. Drive toward Blender −Y and reverse toward the loading surface.
Motion curves are in Godot coordinates. Every actuator is at 0 at the staging pose.
"""

from forms import *
from common12 import (
    face_plate,
    bearing12,
    rivets,
    lens,
    porch_light,
    ribs,
    glazing,
    sign_face,
    plain_print,
    coil12,
    ladder12,
    handwheel12,
    Print,
    plate,
    round_loop,
    round_rect,
    signal,
)
from hazard_tools import caution, girder, trellis, safety_rail, warning_lamp
from kits.logistics import keypad, wire, staging
from signwriting import enamel

DECK = 0.863
DARK = "263b43"
BEAM = "M38424a"
EDGE = "M6f8087"
BRIGHT = "Mcad3cb"
BRONZE = "Mc08038"
BUTTER = "fff0cb"
HONEY = "Meab65f"
TOMATO = "d94331"
HOT = "f48831"
WET = "177981"
GLOW = "Lfff0b2"
HIDE = "R302d33"
OAK = "Bb26939"
ASH = "Bd7934e"
CEDAR = "B793e2c"
SEAL = "B482e27"
ROCK = "N8d8781"
CURB = "Nbcafa0"
GROUT = "N57545a"

# Preserve the original markers and starter pickup reference. Three oversized
# items use a second parking marker for the correct length of transport.
JOBS = (
    ("Collect a tiered cake", 210, 3.604),
    ("Move a sleeping bear", 1021, 3.944),
    ("Fill an aquarium", 303, 3.626),
    ("Sort orchard baskets", 267, 3.895),
    ("Collect chilled milk", 263, 3.537),
    ("Lift a timber bundle", 277, 4.349),
    ("Sort outgoing parcels", 256, 4.296),
    ("Send a piano to a loft", 230, 4.14),
    ("Bring brick pallets to the apron", 273, 4.031),
    ("Sling cargo across the quay", 306, 3.844),
    ("Transfer a field generator between lanes", 288, 3.994),
    ("Receive an alpine ice sculpture", 337, 4.057),
    ("Lower the research magnet into a field lock", 314, 4.195),
    ("Weigh a truck and load", None, (0, 0, 0.253)),
    ("Recover a truck by the hitch", None, 4.38),
    ("Tip a disabled truck onto a recovery bed", None, (0, 0, 0.63)),
    ("Rinse road mud from the truck", None, 0.0),
    ("Swap a blown tire", None, (3.093, 0, 0)),
    ("Refuel beside the island", None, (3.303, -0.086, 0)),
    ("Call the tow dispatcher", None, (3.629, 0, 0)),
    ("Present the wedding cake", 210, 4.697),
)
HAUL = {1485: (12, 6.25), 1487: (6, 4.79), 1491: (6, 4.79)}


def dock():
    return source.model.info["dock"]


def prepare(ident):
    use, item, pos = JOBS[ident - 1480]
    staging(pos if isinstance(pos, tuple) else (0, -pos, 0), use, item, None)
    if ident in HAUL:
        vehicle, distance = HAUL[ident]
        socket("Rig", (0, -distance, 0))
    else:
        vehicle = 1
    note(dock=dict(vehicle=vehicle, boxes=[], moves={}))
    if item:
        dock()["lift"] = {1: 0.548, 6: 0.142, 12: 0.222}[vehicle]


def motor(key, axis, limits=None, op="rot", curve=None):
    """Set a rest-to-active profile. Curve positions are normalized."""
    motion(key, axis, limits, op)
    if curve is None:
        curve = 360 if limits is None else max(limits, key=abs)
    if isinstance(curve, (int, float)):
        curve = [(0, 0), (1, curve)]
    assert curve[0] == (0, 0) and curve[-1][0] == 1
    for i, (t, v) in enumerate(curve):
        if limits:
            assert limits[0] <= v <= limits[1], (key, v)
        if i:
            assert curve[i - 1][0] < t
    dock()["moves"][key] = curve


def solid(p, d):
    """Save a world-aligned proxy in rest space. Moves with the current part."""
    model = source.model
    x, y, z = model.world(p)
    a, b, c = (sum(abs(model.linear[i][j]) * d[j] for j in range(3)) for i in range(3))
    dock()["boxes"].append(
        dict(
            part=model.active.name,
            center=[round(x, 5), round(z, 5), round(-y, 5)],
            size=[round(a, 5), round(c, 5), round(b, 5)],
        )
    )


def review_dock(ident):
    data = source.model.info
    assert dock()["boxes"]
    assert set(data["motion"]) == set(dock()["moves"])
    parts = source.model.parts
    assert ("Mount_Cargo" in parts) == ("example_load" in data)
    assert "Mount_Approach" in parts
    if ident in (1493, 1495):
        assert parts["Mount_Vehicle"].pos == parts["Mount_VehicleSeat"].pos


def print_tag(p, w, h, c=HONEY, t=0.045, axis=F, r=0.045):
    with face_plate(p, axis):
        plate(O, w, h, t, min(r, h * 0.47), edge=c)


def text_tag(p, word, h, c=BUTTER, w=None, t=0.014):
    enamel(p, word, h, c, t, width=w, name=None)


def bezel(p, r, axis=F, trim=BRONZE, face=BUTTER, count=13, hand=True):
    """Sweep dial, face recessed into the case. Insert needle at p."""
    with face_plate(p, axis), at(scale=r):
        lathe(
            O,
            [
                (0.84, -0.46),
                (0.975, -0.394),
                (1, -0.32),
                (1, 0.02),
                (0.94, 0.115),
                (0.857, 0.12),
                (0.819, 0.035),
                (0.838, -0.36),
            ],
            trim,
            24,
            F,
            closed=True,
        )
        disk((0, 0.265, 0), 0.913, 0.38, face, n=24)
        for i in range(count):
            a = (-0.6875 + i * 1.375 / (count - 1)) * P
            with at(rot=(0, a, 0)):
                box(
                    (0, 0.063, 0.687),
                    (0.051, 0.037, 0.118 if i % 3 else 0.21),
                    TOMATO if i >= count - 3 else DARK,
                    0,
                )
        arc((0, 0.065, 0), 0.786, 0.025, TOMATO, -0.595, 0.171, n=9, k=5)
        if hand:
            needle(O, 1)


def needle(p, r, angle=0.632):
    with at(p, (0, angle, 0), r):
        poly(
            [(-0.082, -0.162), (0.082, -0.162), (0.016, 0.702), (-0.016, 0.702)],
            0,
            0.054,
            TOMATO,
            F,
        )
        disk((0, -0.038, 0), 0.108, 0.12, DARK, n=12)
        disk((0, -0.105, 0), 0.058, 0.04, HONEY, n=8)


def packer(p, w, d, h, c, cap=EDGE):
    """Flanged equipment plinth with pads and a weather groove."""
    with at(p):
        press(
            O,
            [
                (0, w * 0.938, d * 0.938, 0.091),
                (0.06 * h, w * 0.981, d * 0.981, 0.1),
                (0.21 * h, w * 0.981, d * 0.981, 0.1),
                (0.22 * h, w * 0.925, d * 0.925, 0.088),
                (0.887 * h, w * 0.925, d * 0.925, 0.088),
                (0.91 * h, w, d, 0.12),
                (0.966 * h, w, d, 0.12),
                (h, w - 0.031, d - 0.031, 0.102),
            ],
            c,
        )
        flat_panel((0, 0, 0.86 * h), w * 0.965, d * 0.965, 0.064 * h, 0.084, cap, Z)


def shank(p, r, h, c, shoe=EDGE):
    with at(p):
        lathe(
            O,
            [
                (1.36 * r, 0),
                (1.36 * r, 0.46 * r),
                (1.195 * r, 0.54 * r),
                (1.09 * r, h * 0.216),
                (0.916 * r, h * 0.224),
                (0.855 * r, h),
            ],
            c,
            12,
        )
        cyl((0, 0, h * 0.216), r * 1.185, 0.32 * r, shoe, n=12)
        cyl((0, 0, h - r * 0.69), r, 0.272 * r, shoe, n=12)


def lamp_box(p, r, c=GLOW, base=DARK):
    with at(p, scale=r):
        lathe(O, [(1.0, 0), (1.0, 0.285), (0.75, 0.46), (0.697, 0.624)], base, 14)
        lathe(
            O,
            [
                (0.729, 0.47),
                (0.774, 0.53),
                (0.73, 1.27),
                (0.61, 1.47),
                (0.424, 1.568),
                (0.342, 1.59),
            ],
            c,
            14,
        )
        ring((0, 0, 0.622), 0.744, 0.075, HONEY, n=14, k=5)
        cyl((0, 0, 1.55), 0.567, 0.173, base, n=14)


def guide(p, axis, r, c, depth=0.089):
    with face_plate(p, axis):
        bearing12(O, r, depth, c, F, n=14)
        disk((0, -0.3 * depth, 0), 0.648 * r, depth, BEAM, n=14)
        bolt((0, -0.81 * depth, 0), 0.419 * r, c=BRIGHT)


def bump(p, w, h, c=HOT, axis=F, k=6):
    """High contrast chevrons with rubber end caps."""
    with face_plate(p, axis):
        flat_panel(O, w, h, 0.086, 0.21 * h, HIDE)
        pitch = (w - 0.21) / k
        for i, x in enumerate(row(k, pitch)):
            s = 1 if x <= 0 else -1
            poly(
                [
                    (x - 0.39 * pitch - s * 0.18 * pitch, -h * 0.392),
                    (x + 0.13 * pitch - s * 0.18 * pitch, -h * 0.392),
                    (x + 0.13 * pitch + s * 0.18 * pitch, h * 0.392),
                    (x - 0.39 * pitch + s * 0.18 * pitch, h * 0.392),
                ],
                0.046,
                0.007,
                c,
                F,
            )
        for s in sides:
            bolt(((w * 0.5 - 0.052) * s, -0.047, 0), min(0.028, 0.192 * h), c=BRIGHT)


def steps(p, h, d, n, c=HONEY):
    with at(p):
        for i in range(n):
            z = (i + 0.45) * h / n
            box((0, 0, z), (d, 0.076, 0.059), c, 0.015)
        for s in sides:
            box((s * d * 0.5, 0, h * 0.5), (0.065, 0.083, h), c, 0.018)
