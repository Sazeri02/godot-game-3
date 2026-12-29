"""Read exported rigid assemblies in Godot coordinates for Blender contact tests."""

from pathlib import Path
import sys, json, math, itertools

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import *
from mathutils import Matrix
from functools import lru_cache
from collections import Counter


def models():
    items = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for f in (folder / "game/catalog").glob("*.json"):
            if f.is_symlink():
                continue
            for rec in json.loads(f.read_text()):
                if (folder / rec["file"]).exists():
                    rec["file"] = str(folder / rec["file"])
                    items[rec["id"]] = rec
    return items


def rot(ang, axis="y"):
    return np.array(
        Matrix.Rotation(
            math.radians(ang), 3, axis.upper() if isinstance(axis, str) else axis
        )
    )


def moved(tris, point, R, offset=(0, 0, 0)):
    return (tris - point) @ R.T + point + offset


class Assembly:
    def __init__(self, entry):
        self.entry = entry
        self.path = ROOT / entry["file"]
        self.points = {k: np.array(p) for k, p in entry["pivots"].items()}
        self.anchors = {k: np.array(p) for k, p in entry["anchors"].items()}
        self.nodes = {}

    def geom(self, *parts, skip=()):
        key = tuple(parts), tuple(skip)
        if key not in self.nodes:
            self.nodes[key] = triangles(self.path, include=parts, skip=skip)
        return self.nodes[key]

    def transformed(self, part, value, source=None):
        spec = self.entry["motion"][part]
        axis = spec.get("axis_vector", spec["axis"])
        mesh = self.geom(part) if source is None else source
        if spec["action"] == "slide":
            unit = dict(x=(1, 0, 0), y=(0, 1, 0), z=(0, 0, 1)).get(spec["axis"])
            return mesh + np.array(spec.get("axis_vector", unit)) * value
        return moved(mesh, self.points[part], rot(value, axis))

    def transforms(self, pose, hide=()):
        """Resolve exported nodes in asset space, including nested slides and lift links."""
        from mathutils import Vector

        if not hasattr(self, "hierarchy"):
            import struct

            buf = self.path.read_bytes()
            self.hierarchy = json.loads(
                buf[20 : 20 + struct.unpack_from("<I", buf, 12)[0]]
            )["nodes"]
        record = self.entry
        values = {}

        def drive(k, q):
            values[k] = q
            for child, factor in record.get("drive_ratios", {}).get(k, {}).items():
                drive(child, q * factor)

        for k, q in pose.items():
            drive(k, q)
        for link in record.get("deploy", []):
            if link["driver"] in values:
                fraction = (values[link["driver"]] - link["start"]) / (
                    link["stop"] - link["start"]
                )
                values[link["part"]] = link["travel"] * max(0, min(fraction, 1))
        shifts = {}
        rotations = {}
        if (jack := record.get("pumpjack")) and "Crank" in values:
            pin = self.points["Crank"] + rot(values["Crank"], "z") @ np.array(
                [jack["radius"], 0, 0]
            )
            hub = self.points["WalkingBeam"]
            gap = pin - hub
            span = jack["span"]
            l = np.linalg.norm(gap)
            angle = (
                math.atan2(gap[1], gap[0])
                - math.acos((span**2 + l**2 - jack["arm"] ** 2) / (2 * l * span))
                + math.pi
            )
            upper = hub - rot(math.degrees(angle), "z")[:, 0] * span
            assert abs(np.linalg.norm(pin - upper) - jack["arm"]) < 0.00001
            start = self.points["Pitman"]
            ref = hub - np.array([span, 0.0, 0.0]) - start
            vec = upper - pin
            shifts["Pitman"] = Vector(pin - start)
            rotations["Pitman"] = Matrix.Rotation(
                math.atan2(vec[1], vec[0]) - math.atan2(ref[1], ref[0]), 4, "Z"
            )
            drive("WalkingBeam", math.degrees(angle))
            drive("PolishRod", angle * jack["head"])
        for k, q in values.items():
            spec = record["motion"][k]
            axis = spec.get(
                "axis_vector",
                {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}[spec["axis"]],
            )
            if spec["action"] == "slide":
                shifts[k] = Vector(axis) * q
            else:
                rotations[k] = Matrix.Rotation(math.radians(q), 4, Vector(axis))
        for follower, driver in record.get("counterturn", {}).items():
            if driver in rotations:
                rotations[follower] = rotations[driver].inverted()
        sc = record.get("scissor", {})
        if sc.get("driver") in values:
            q = values[sc["driver"]]
            a = math.asin((sc["gap"] + q) / sc["length"]) - math.asin(
                sc["gap"] / sc["length"]
            )
            shifts[sc["axle"]] = Vector((0, q / 2, 0))
            for bar in sc["bars"]:
                shifts[bar["key"]] = shifts[sc["axle"]]
                rotations[bar["key"]] = Matrix.Rotation(bar["sign"] * a, 4, "X")
        world = {}
        parents = {}

        def visit(i, base):
            node = self.hierarchy[i]
            k = node["name"]
            if k in hide:
                return
            parents[k] = base
            here = base
            if k in shifts:
                here = here @ Matrix.Translation(shifts[k])
            if k in rotations:
                p = Vector(self.points[k])
                here = (
                    here @ Matrix.Translation(p) @ rotations[k] @ Matrix.Translation(-p)
                )
            world[k] = here
            for child in node.get("children", []):
                visit(child, here)

        visit(0, Matrix.Identity(4))
        if sling := record.get("web_seat"):
            key = sling["node"]
            if key in world:
                rear = Vector(self.points[key])
                tip = Vector(self.anchors[sling["end"]])
                delta = world["Mount_" + sling["end"]] @ tip - world[key] @ rear
                stretch = Matrix.Diagonal((1, 1, delta.length / sling["depth"], 1))
                fold = Matrix.Translation(rear) @ stretch @ Matrix.Translation(-rear)
                world[key] = world[key] @ fold
                world["Mount_Seat"] = world[key]
        for span in record.get("falls", []):
            key = span["cable"]
            if key not in world:
                continue
            value = values.get(span["driver"], 0)
            k = 1 - value / span["length"]
            assert k > 0
            p = Vector(self.points[key])
            world[key] = (
                parents[key]
                @ Matrix.Translation(p)
                @ Matrix.Diagonal((1, k, 1, 1))
                @ Matrix.Translation(-p)
            )
        from tambours import guides, panel_transform

        for track in guides(record):
            driver = track["driver"]
            if driver not in values or driver not in world:
                continue
            # The slats follow a circular bend under the roof. Use the same
            # piecewise arc-length rule as LibraryMotion, in Godot coordinates.
            for node in self.hierarchy:
                if node["name"] != driver:
                    continue
                for child in node["children"]:
                    k = self.hierarchy[child]["name"]
                    if k not in world:
                        continue
                    p = self.points[k]
                    rotation, shift = panel_transform(
                        track, self.points[driver], p, values[driver]
                    )
                    world[k] = (
                        parents[driver]
                        @ Matrix.Translation(Vector(p + shift))
                        @ Matrix(rotation.tolist()).to_4x4()
                        @ Matrix.Translation(-Vector(p))
                    )
        for ram in record.get("rams", []):
            k = ram["body"]
            j = ram["rod"]
            if k not in world or j not in world:
                continue
            ref = parents[k]
            a, b = Vector(self.points[k]), Vector(self.points[j])
            e = (
                ref.inverted()
                @ world["Mount_" + ram["end"]]
                @ Vector(self.anchors[ram["end"]])
            )
            assert ram["min_length"] <= (e - a).length <= ram["max_length"]
            swing = (b - a).rotation_difference(e - a).to_matrix().to_4x4()
            world[k] = ref @ Matrix.Translation(a) @ swing @ Matrix.Translation(-a)
            world[j] = ref @ Matrix.Translation(e) @ swing @ Matrix.Translation(-b)
        return world

    def posed_parts(self, pose, hide=()):
        world = self.transforms(pose, hide)
        return {
            k: self.geom(k) @ np.asarray(world[k].to_3x3()).T
            + np.asarray(world[k].translation)
            for node in self.hierarchy
            if "mesh" in node and (k := node["name"]) in world
        }

    def posed(self, pose, hide=()):
        if not pose:
            return self.geom(skip=hide)
        return np.concatenate(list(self.posed_parts(pose, hide).values()))

    def values(self, part, n=61):
        bounds = self.entry["motion"][part]["range"]
        return np.linspace(*(bounds or (0, 360)), n, endpoint=bounds is not None)


class Clearances:
    def __init__(self):
        self.count = 0
        self.issues = Counter()
        self.examples = set()

    def pair(self, key, level, a, b, mesh=None):
        hits = a.overlap(b)
        if hits:
            self.issues[key] += 1
            if key not in self.examples:
                self.examples.add(key)
                print(
                    "First contact",
                    key,
                    level,
                    "triangles",
                    len(hits),
                    None if mesh is None else mesh[hits[0][1]].round(4),
                )
        self.count += 1

    def check(self, pose, movers, base=None, skip=()):
        roofs = {} if base is None else {"Hull": base}
        for key, geo in movers.items():
            item = tree(geo)
            for label, other in roofs.items():
                if (label, key) in skip or (key, label) in skip:
                    continue
                self.pair((label, key), pose, other, item, geo)
            roofs[key] = item

    def finish(self, message):
        print(message, self.count, "contact tests", dict(self.issues), flush=True)
        if self.issues:
            raise ValueError("Moving parts or supports intersect")
