"""Measured workshop layouts. All translations and vertical rotations are in Godot space."""

from pathlib import Path
from stations import catalog
from plan import ROOT
from math import radians, sin, cos
import json


def yaw(xyz, angle):
    x, y, z = xyz
    a = radians(angle)
    return [x * cos(a) + z * sin(a), y, -x * sin(a) + z * cos(a)]


def orient(xyz, angle, roll):
    x, y, z = xyz
    a = radians(roll)
    return yaw((x * cos(a) - y * sin(a), x * sin(a) + y * cos(a), z), angle)


def vec(*p):
    return [round(sum(a), 6) for a in zip(*p)]


def minus(v):
    return [-x for x in v]


class Layout:
    def __init__(self, items):
        self.items = items
        self.placed = {}

    def anchor(self, key, tag=""):
        obj = self.placed[key]
        value = self.items[obj["id"]]["anchors"][tag] if tag else [0, 0, 0]
        return vec(obj["at"], orient(value, obj["yaw"], obj.get("roll", 0)))

    def put(
        self,
        key,
        n,
        at=(0, 0, 0),
        angle=0,
        host="",
        target="",
        socket="",
        hide=(),
        pose=None,
        roll=0,
    ):
        assert key not in self.placed
        source = self.items[n]["anchors"][socket] if socket else [0, 0, 0]
        offset = self.anchor(host, target) if host else [0, 0, 0]
        pos = vec(offset, at, minus(orient(source, angle, roll)))
        data = dict(id=n, at=pos, yaw=angle)
        if host and target and self.placed[host]["id"] in (437, 438, 439, 441):
            data["follow"] = [host, target, socket]
        if roll:
            data.update(roll=roll)
        if hide:
            for k in hide:
                assert k in self.items[n]["pivots"], (n, k)
            data.update(hide=list(hide))
        if pose:
            for k, value in pose.items():
                limits = self.items[n]["motion"][k]["range"]
                assert not limits or limits[0] <= value <= limits[1]
            data.update(pose=pose)
        self.placed[key] = data
        return key


def high(items, truck=23):
    scene = Layout(items)
    for j, z in enumerate((-4.5, -1.5, 1.5, 4.5)):
        for sign, foot in [(-1, "Left"), (1, "Right")]:
            leg = foot + str(j + 1)
            sill = scene.put(
                "Plinth" + leg,
                399,
                (5.776 * sign, 0, z),
                90,
                hide=["PlateLeft", "PlateRight"],
            )
            col = scene.put("Post" + leg, 395, host=sill, target="Center")
        beam = scene.put(
            "Truss" + str(j + 1), 396, host=col, target="Seat", socket="Right"
        )
    scene.put(
        "Roof",
        391,
        at=(0, scene.anchor(beam, "Roof")[1] - items[391]["anchors"]["Skylight"][1], 0),
    )
    for side in (-1, 1):
        scene.put("Apron" + str(2 + side), 402, (0, 0, side * 3))
    if truck:
        scene.put("Truck", truck, (0, 0.0035, 0))
    return scene.placed


def base(items, roof=True, well=False):
    s = Layout(items)
    s.put("Barn", 390, hide=["PitCover"] if well else [])
    if well:
        s.put("Well", 400, host="Barn", target="Pit", socket="Rim")
    if roof:
        s.put("Roof", 391, host="Barn", target="Roof", hide=["Infill"])
        s.put("Glazing", 403, host="Roof", target="Skylight", socket="Seat")
    return s


def balcony(items):
    s = Layout(items)
    s.put("Platform", 397)
    s.put("Stairs", 398, host="Platform", target="Stair", socket="Top")
    return s.placed


def garage(items, service=False):
    s = base(items, well=False)
    # Fit one solid tool panel between two window modules in the west elevation.
    s.placed["Barn"]["hide"] = ["WestWall"]
    for label, i, z in [
        ("ToolWall", 392, 0),
        ("FarWindow", 393, -3),
        ("NearWindow", 393, 3),
    ]:
        s.put(label, i, (-5.941, 0, z), 90)

    def floor(key, i, x, z, angle=0, **kw):
        return s.put(key, i, (x, 0.00032 - items[i]["minimum"][1], z), angle, **kw)

    def fixture(key, i, host, target, angle=0, at=(0, 0, 0), socket="", **kw):
        return s.put(key, i, at, angle, host, target, socket, **kw)

    if service:
        s.placed["Barn"]["pose"] = {"Slide_A": 2.455}
        floor("Lift", 438, 0, 0, 180)
        fixture("Pickup", 1, "Lift", "VehicleSeat", 180, hide=["Wheel_R2"])
        floor("Wheel", 25, -1.793, 1.594, 144)
    else:
        fixture("Pickup", 1, "Barn", "Bay", 180)
    for key in ("LampWest", "LampEast"):
        fixture(key, 445, "Barn", key, at=(0, -0.0003, 0), socket="Ceiling")
    fixture("Board", 459, "Barn", "Dispatch", at=(0, 0.058, -0.1374), socket="Wall")
    floor("Casings", 465, 3.188, -3.861, -13)
    floor("Box", 415, 4.092, -3.752, -15)
    floor("Plans", 416, 5.045, -3.606, 8)
    floor("Mat", 457, 3.841, -2.048, -4)
    floor("Bench", 405, -5.172, -0.091, 90)
    fixture("Pegboard", 406, "Bench", "Tools", 90, socket="Seat")
    fixture("Vise", 420, "Bench", "Vise", socket="Seat", pose={"Jaw": -0.048})
    fixture("Shelf", 409, "ToolWall", "Shelf", 90, at=(0.014, 0, 0), socket="Wall")
    fixture("Toolbox", 415, "Bench", "Box", 90, at=(0, 0.0001, 0))
    fixture("Towel", 479, "Bench", "Rag", 90, at=(0.022, 0.0004, 0.087), socket="Edge")
    fixture("Oil", 432, "Bench", "Top", 117, at=(0.207, 0.0002, -0.732))
    fixture("Mug", 482, "Bench", "Top", 90, at=(0.253, 0.0002, -0.397))
    fixture(
        "Tuner", 476, "Bench", "Top", 73, at=(0.08, 0.0003, -0.028), pose={"Tune": 37}
    )
    fixture("Drill", 427, "Bench", "Top", 92, at=(0.177, 0.0002, -1.063))
    floor("Stool", 451, -3.871, 0.443, -51, pose={"Rise": 0.06})
    floor("Chest", 407, -5.063, 2.215, 69)
    fixture("Bolts", 474, "Chest", "Tray", 85, at=(0, 0.00045, 0))
    floor("Unit", 413, 3.851, 1.699, -100)
    fixture("Tray", 473, "Unit", "Work", -106, at=(0.116, 0.00048, 0.319))
    fixture(
        "Battery",
        471,
        "Unit",
        "Work",
        -101,
        at=(-0.08, 0.00048, -0.409),
        pose={"Bail": 66},
    )
    floor("Rack", 408, 5.146, -0.167, -90)
    floor("Trolley", 412, 2.876, -0.309, -49)
    fixture("Oiler", 430, "Trolley", "Tray", -135, at=(-0.042, 0.00045, -0.044))
    floor("Lockers", 411, 5.361, 3.096, -90)
    floor("Broom", 484, 4.549, 3.319, -54)
    floor("Coffee", 456, -3.151, -3.83, 32)
    fixture("Flowers", 481, "Lockers", "Top", -118, at=(-0.01, 0, 0.289), socket="Seat")
    s.put("Ivy", 477, (-4.159, 3.9901, 1.498), 47, socket="Hang")
    s.put(
        "Clock",
        478,
        (-4.098, 2.316, -4.4189),
        socket="Wall",
        pose={"Pendulum": -7, "Minute": -108},
    )
    s.put("Cal", 483, (-3.083, 2.21, -4.4441), socket="Wall")
    s.put("Rope", 475, (-5.61, 2.387, 1.495), 90, socket="Wall")
    return s.placed


def tool_wall(items):
    s = Layout(items)
    s.put("Bench", 405, pose={"Drawer_02": 0.28})
    s.put("Pegboard", 406, host="Bench", target="Tools", socket="Seat")
    s.put(
        "Vise",
        420,
        host="Bench",
        target="Vise",
        angle=-90,
        socket="Seat",
        pose={"Jaw": -0.084},
    )
    s.put(
        "Chest",
        407,
        at=(1.994, 0, 0.175),
        angle=-18,
        pose={"Drawer_01": 0.256, "Drawer_02": 0.38},
    )
    return s.placed


def stores(items):
    s = Layout(items)
    s.put("Lockers", 411, (-1.691, 0, -0.515), 15, pose={"Door_1": -87})
    s.put(
        "Island", 413, (0, 0, 0.171), 0, pose={"Drawer_01": 0.308, "Drawer_05": 0.175}
    )
    s.put(
        "Kit",
        415,
        (0.173, 0.0005, 0.08),
        -7,
        host="Island",
        target="Work",
        pose={"Lid": -104},
    )
    s.put("Plans", 416, (0.851, 0, -1.052))
    s.put("Cart", 412, (1.459, 0, -0.274), -32)
    return s.placed


def wheel_change(items, ident=438, angle=0, rise=0):
    s = Layout(items)
    driver = items[ident]["service_lift"]["driver"]
    s.put("Lift", ident, angle=angle, pose={driver: rise} if rise else {})
    s.put(
        "Pickup",
        1,
        (0, rise, 0),
        angle,
        host="Lift",
        target="VehicleSeat",
        hide=["Wheel_R2"],
    )
    s.put(
        "Wheel",
        25,
        vec(yaw((1.757, 0, -1.457), angle), [0, -items[25]["minimum"][1], 0]),
        angle - 21,
    )
    return s.placed


def machines(items):
    s = Layout(items)
    s.put("Crane", 439, (-1.023, 0, 0.063), -33)
    s.put("Motor", 57, host="Crane", target="Engine", angle=-33)
    s.put("Changer", 441, (1.315, 0, -0.033), -21, pose={"Head": -0.023})
    s.put(
        "Wheel",
        25,
        host="Changer",
        target="WheelSeat",
        socket="Axle",
        angle=-21,
        roll=90,
    )
    s.put("Jack", 440, (1.484, 0, 1.322), -112, pose={"Arm": -12, "Handle": -37})
    return s.placed


def dispatch(items):
    s = Layout(items)
    s.put("Wall", 392, (0, 0, -0.7713))
    s.put("Desk", 453, pose={"Drawer_01": 0.312, "Drawer_02": 0.17})
    s.put("Ledger", 464, (0, 0.00055, 0.022), -6, host="Desk", target="Work")
    s.put("Chair", 452, (0, 0, -0.308), 173, host="Desk", target="Chair")
    s.put("Lamp", 446, host="Desk", target="Lamp", pose={"Swivel": -16, "Elbow": -24})
    s.put("Board", 459, (0, 2.405, -0.6442), socket="Wall")
    return s.placed


def recipes(items):
    return {
        "dispatch": dispatch(items),
        "service": machines(items),
        "wheel_change": wheel_change(items),
        "posts": wheel_change(items, 437, rise=0.728),
        "stores": stores(items),
        "tool_wall": tool_wall(items),
        "barn": garage(items),
        "repair": garage(items, True),
        "high_bay": high(items),
        "mezzanine": balcony(items),
    }


if __name__ == "__main__":
    output = ROOT / "game/inspection/data/workshop.json"
    book = recipes(catalog())
    output.write_text(json.dumps(book, indent=2) + "\n")
    print("Sets", [(k, len(v)) for k, v in book.items()])
