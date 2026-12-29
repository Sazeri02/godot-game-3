"""Studio shots of assemblies from the shipping GLBs. No geometry substitutions."""

import bpy, sys, math, json, argparse
from pathlib import Path
from mathutils import Vector as V, Matrix as M

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "authoring"))
import proof
from stations import catalog


def reset():
    global scene, cam, items, data
    proof.args = args
    scene, cam = proof.studio()
    items = catalog()
    data = {}
    if args.draft:
        folder = ROOT / args.draft
        for path in (folder / "game/catalog").glob("*.json"):
            for row in json.loads(path.read_text()):
                if not path.is_symlink() and (folder / row["file"]).exists():
                    row["file"] = str(folder / row["file"])
                    items[row["id"]] = row


def xyz(v):
    return V((v[0], -v[2], v[1]))


def instance(i, pos=(0, 0, 0), turn=0):
    before = set(scene.objects)
    bpy.ops.import_scene.gltf(
        filepath=str(ROOT / items[i]["file"]), import_pack_images=False
    )
    objs = [o for o in scene.objects if o not in before]
    root = next(o for o in objs if o.parent is None)
    root.matrix_world = M.Translation(V(pos)) @ M.Rotation(math.radians(turn), 4, "Z")
    bpy.context.view_layer.update()
    data[i] = root
    return root


def anchor(parent, key):
    return data[parent].matrix_world @ xyz(items[parent]["anchors"][key])


def set_load(parent, i, yaw=0, offset=0):
    mount = items[i].get("transport", {}).get(str(parent))
    if mount:
        world = data[parent].matrix_world
        pos = anchor(parent, mount["carrier"]) - world.to_3x3() @ xyz(
            items[i]["anchors"][mount["cargo"]]
        )
        root = instance(i, pos, math.degrees(data[parent].rotation_euler.z))
        for key in mount["stow"]:
            piece = next(
                c for c in root.children_recursive if c.name.split(".")[0] == key
            )
            for obj in [piece, *piece.children_recursive]:
                obj.hide_render = True
        return root
    lo, hi = map(xyz, (items[i]["minimum"], items[i]["maximum"]))
    center = (lo + hi) * 0.5
    center.z = lo.z
    tops_path = ROOT / "game/inspection/data/deck_tops.json"
    rise = (
        json.loads(tops_path.read_text()).get(str(parent), {}).get(str(i), 0)
        if tops_path.exists()
        else 0.0
    )
    pos = data[parent].matrix_world @ (
        xyz(items[parent]["anchors"]["Deck"])
        + V((0, -offset, rise + 0.00005))
        - M.Rotation(math.radians(yaw), 3, "Z") @ center
    )
    return instance(i, pos, yaw + math.degrees(data[parent].rotation_euler.z))


def pose(i, key, value):
    rec = items[i]["motion"][key]
    obj = next(o for o in data[i].children_recursive if o.name.split(".")[0] == key)
    axis = {"x": (1, 0, 0), "y": (0, 0, 1), "z": (0, -1, 0)}[rec["axis"]]
    if "axis_vector" in rec:
        axis = xyz(rec["axis_vector"])
    if rec["range"] is not None:
        assert rec["range"][0] <= value <= rec["range"][1]
    if rec["action"] == "slide":
        if "studio_rest" not in obj:
            obj["studio_rest"] = list(obj.location)
        obj.location = V(obj["studio_rest"]) + V(axis) * value
    else:
        obj.rotation_mode = "QUATERNION"
        obj.rotation_quaternion = M.Rotation(
            math.radians(value), 3, axis
        ).to_quaternion()
    bpy.context.view_layer.update()


def linked(i, key, q):
    """Apply the same curved shutter and sliding strut rules as inspection/motion.gd."""
    rec = items[i]
    for driven, ratio in rec.get("drive_ratios", {}).get(key, {}).items():
        pose(i, driven, q * ratio)
    nodes = {o.name.split(".")[0]: o for o in data[i].children_recursive}
    for link in rec.get("deploy", []):
        if link["driver"] == key:
            fraction = (q - link["start"]) / (link["stop"] - link["start"])
            pose(i, link["part"], link["travel"] * max(0, min(fraction, 1)))
    for fall in rec.get("falls", []):
        if fall["driver"] == key:
            nodes[fall["cable"]].scale.z = 1 - q / fall["length"]
    if rec.get("scissor", {}).get("driver") == key:
        spec = rec["scissor"]
        step = math.asin((spec["gap"] + q) / spec["length"]) - math.asin(
            spec["gap"] / spec["length"]
        )
        nodes[spec["axle"]].location.z += q * 0.5
        for bar in spec["bars"]:
            ob = nodes[bar["key"]]
            ob.location.z += q * 0.5
            ob.rotation_mode = "QUATERNION"
            ob.rotation_quaternion = M.Rotation(
                step * bar["sign"], 3, "X"
            ).to_quaternion()
        bpy.context.view_layer.update()
    for follower, driver in rec.get("counterturn", {}).items():
        block = nodes[follower]
        block.rotation_mode = "QUATERNION"
        block.rotation_quaternion = (
            nodes[driver].matrix_local.to_quaternion().inverted()
        )
        bpy.context.view_layer.update()
    from tambours import guides, panel_transform

    for spec in guides(rec):
        if spec["driver"] != key:
            continue
        pivot = rec["pivots"][key]
        for obj in nodes[key].children:
            pos = rec["pivots"][obj.name.split(".")[0]]
            rot, shift = panel_transform(spec, pivot, pos, q)
            obj.location = xyz(pos) - xyz(pivot) + xyz(shift) - V((0, 0, q))
            obj.rotation_mode = "QUATERNION"
            obj.rotation_quaternion = M(rot.tolist()).to_quaternion()
        bpy.context.view_layer.update()
    for spec in rec.get("rams", []):
        body = nodes[spec["body"]]
        rod = nodes[spec["rod"]]
        pin = nodes["Mount_" + spec["end"]]
        a = xyz(rec["pivots"][spec["body"]])
        b = xyz(rec["pivots"][spec["rod"]])
        tip = body.parent.matrix_world.inverted() @ pin.matrix_world.translation
        rot = (b - a).rotation_difference(tip - body.location)
        rod.location = tip
        for node in (body, rod):
            node.rotation_mode = "QUATERNION"
            node.rotation_quaternion = rot
        bpy.context.view_layer.update()


def draw():
    for i, root in data.items():
        if not items[i].get("berths") or "luminaire" not in items[i]:
            continue
        lamp = items[i]["luminaire"]
        light = bpy.data.lights.new("Receiving light", "SPOT")
        light.spot_size = math.radians(2 * lamp["cone"])
        light.spot_blend = 0.677
        light.energy = 82 * lamp["energy"]
        light.color = [
            (int(lamp["color"][j : j + 2], 16) / 255) ** 2.2 for j in (0, 2, 4)
        ]
        light.shadow_soft_size = 0.212
        node = bpy.data.objects.new("Receiving light", light)
        scene.collection.objects.link(node)
        node.location = anchor(i, "Light")
    for entry in args.pose:
        num, key, q = entry.split(",")
        pose(int(num), key, float(q))
        linked(int(num), key, float(q))
    t = math.radians(args.angle)
    h = math.radians(args.elevation)
    q = V(
        (math.sin(t) * math.cos(h), -math.cos(t) * math.cos(h), math.sin(h))
    ).to_track_quat("Z", "Y")
    inv = q.inverted()
    scene.render.resolution_y = round(args.size * args.ratio)
    cam.rotation_euler = q.to_euler()
    bpy.context.view_layer.update()
    pts = [
        inv @ (o.matrix_world @ v.co)
        for o in scene.objects
        if o.type == "MESH" and not o.hide_render
        for v in o.data.vertices
    ]
    ranges = [(min(a), max(a)) for a in zip(*pts)]
    center = q @ V([(a + b) * 0.5 for a, b in ranges])
    w, h, d = [b - a for a, b in ranges]
    span = max(w, h / args.ratio)
    if getattr(args, "crop", None):
        center = V(args.crop[:3])
        span = args.crop[3] / 1.143
    cam.data.ortho_scale = span * 1.143
    cam.location = center + q @ V((0, 0, span * 1.773 + d))
    if not args.transparent:
        scene.render.film_transparent = False
        bpy.ops.mesh.primitive_plane_add(size=span * 75, location=(0, 0, -0.002))
        base = bpy.data.materials.new("Paper")
        base.use_nodes = True
        surface = base.node_tree.nodes["Principled BSDF"]
        surface.inputs[0].default_value = (0.68, 0.599, 0.458, 1)
        surface.inputs["Roughness"].default_value = 0.87
        base.node_tree.nodes.get("Principled BSDF").inputs[
            "Specular IOR Level"
        ].default_value = 0.18
        bpy.context.object.data.materials.append(base)
    scene.cycles.use_denoising = False
    scene.render.filepath = str(ROOT / args.out)
    proof.studio_render(scene)


def assemble_frame(spec):
    wheel, power, bed = map(int, spec.split(","))
    frame = instance(140)

    def mount(base, mark, num, mount_key, side=1, offset=(0, 0, 0.0005)):
        root = data[base]
        slot = next(
            obj
            for obj in root.children_recursive
            if obj.name.startswith("Mount_" + mark)
            and obj.name.split(".")[0] == "Mount_" + mark
        )
        cog = xyz(items[num]["anchors"][mount_key])
        rot = M.Rotation(0 if side > 0 else math.pi, 3, "Z")
        return instance(
            num,
            slot.matrix_world.translation - rot @ cog + V(offset),
            0 if side > 0 else 180,
        )

    travel = (items[bed]["base_length"] - items[140]["frame_body_length"]) * 0.5
    rear = next(ob for ob in frame.children_recursive if ob.name == "Rear")
    rear.location.y += travel
    frame.location.z = items[wheel]["radius_m"] - items[140]["anchors"]["Hub_L1"][1]
    bpy.context.view_layer.update()
    mount(140, "Cab", 141, "Base")
    mount(141, "Roof", 142, "Base")
    mount(140, "Power", power, "Cradle")
    mount(140, "Body", bed, "Chassis")
    for s, k in ((-1, "L"), (1, "R")):
        for j in ("1", "2"):
            mount(140, "Link_" + k + j, 45, "Link", s, (0, 0, 0))
            mount(
                140,
                "Hub_" + k + j,
                wheel,
                "Axle",
                s,
                (s * (0.002 - items[wheel]["minimum"][0]), 0, 0),
            )
    if args.load:
        set_load(bed, args.load, args.yaw, args.shift)


def assembly():
    reset()
    parent = args.vehicle
    if args.frame:
        assemble_frame(args.frame)
        draw()
        return
    if args.lineup:
        # Objects at true size on a common plane.
        for spec in args.lineup:
            num, x, y, angle, *up = spec.split(",")
            instance(
                int(num), (float(x), float(y), float(up[0]) if up else 0), float(angle)
            )
        if args.load:
            set_load(args.vehicle, args.load, args.yaw, args.shift)
        draw()
        return
    instance(parent)
    for num in args.install:
        spec = items[num]["install"]
        assert parent == spec["carrier"]
        instance(
            num, anchor(parent, spec["host"]) - xyz(items[num]["anchors"][spec["plug"]])
        )
    if args.trailer:
        tow = args.trailer
        trailer = items[tow]
        pin = xyz(trailer["anchors"]["Tow"])
        pos = (
            anchor(parent, trailer["tow_class"])
            - M.Rotation(math.radians(args.turn), 3, "Z") @ pin
        )
        instance(tow, pos, args.turn)
        parent = tow
    if args.load:
        set_load(parent, args.load, args.yaw, args.shift)
    if args.net:
        net = items[123]
        assert net["carrier"] == parent
        k = net["anchor_set"][0]
        instance(123, anchor(parent, k) - xyz(net["anchors"][k]))
    draw()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--vehicle", type=int, default=13)
    p.add_argument("--trailer", type=int)
    p.add_argument("--load", type=int)
    p.add_argument("--draft")
    p.add_argument("--turn", type=float, default=0)
    p.add_argument("--shift", type=float, default=0)
    p.add_argument("--yaw", type=float, default=0)
    p.add_argument("--elevation", type=float, default=18)
    p.add_argument("--angle", type=float, default=52)
    p.add_argument("--ratio", type=float, default=0.59)
    p.add_argument("--size", type=int, default=1400)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--frame", help="Wheel,engine,bed assembly on 0140")
    p.add_argument(
        "--install",
        action="append",
        type=int,
        default=[],
        help="Fit a truck accessory to the parent model",
    )
    p.add_argument("--net", action="store_true")
    p.add_argument("--transparent", action="store_true")
    p.add_argument(
        "--pose",
        action="append",
        default=[],
        help="ID,part,degrees or metres. Supports independent joints, tracked shutters and telescopic rams.",
    )
    p.add_argument("--lineup", action="append", help="ID,x,y,yaw[,z] in Blender space.")
    p.add_argument(
        "--crop", type=float, nargs=4, help="World X Y Z and field width in metres."
    )
    p.add_argument("--out", default=".scratch/assembly.png")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    assembly()
