"""Assemble workshop studies directly from the Godot GLBs."""

from pathlib import Path
import sys, argparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import showroom as studio
from interiors import recipes
import bpy


def place(layout):
    result = {}
    for label, spec in layout.items():
        num = spec["id"]
        obj = studio.instance(num, studio.xyz(spec["at"]), spec["yaw"])
        if "roll" in spec:
            from math import radians

            obj.matrix_world = obj.matrix_world @ studio.M.Rotation(
                radians(spec["roll"]), 4, studio.V((0, -1, 0))
            )
            bpy.context.view_layer.update()
        result[label] = obj
        for piece in obj.children_recursive:
            if piece.name.split(".")[0] in spec.get("hide", []):
                for node in [piece, *piece.children_recursive]:
                    node.hide_render = True
        for part, amount in spec.get("pose", {}).items():
            studio.pose(num, part, amount)
            studio.linked(num, part, amount)
    return result


def photograph(args, props):
    """Window light and operating fixtures. Coordinates here are Blender Z up."""
    scene, cam = studio.scene, studio.cam
    V = studio.V
    for obj in list(scene.objects):
        if obj.type == "LIGHT":
            bpy.data.objects.remove(obj, do_unlink=True)

    def glow(
        where,
        power,
        color=(1, 0.68, 0.4),
        radius=0.22,
        typ="POINT",
        direction=(0, 0, -1),
    ):
        lamp = bpy.data.lights.new("Day shift", typ)
        lamp.color = color
        lamp.energy = power
        if typ == "SUN":
            lamp.angle = radius
        elif typ == "AREA":
            lamp.size = radius
        else:
            lamp.shadow_soft_size = radius
        bulb = bpy.data.objects.new("Day shift", lamp)
        scene.collection.objects.link(bulb)
        bulb.location = where
        bulb.rotation_euler = V(direction).to_track_quat("-Z", "Y").to_euler()
        return lamp

    scene.render.resolution_y = round(args.size * args.ratio)
    scene.render.film_transparent = False
    scene.cycles.max_bounces = 7
    scene.cycles.diffuse_bounces = 3
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (
        0.57,
        0.774,
        1,
        1,
    )
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 1.36
    scene.view_settings.exposure = 0.65
    glow((0, 0, 9), 7.9, (1, 0.785, 0.5), 0.052, "SUN", (1, -0.56, -0.56))
    # A broad sky source over the open end, plus indirect fill from the rafters.
    glow((0.25, -4.79, 3.5), 425, (0.71, 0.87, 1), 5.2, "AREA", (0, 1, -0.38))
    glow((0, 0.21, 3.81), 251, (1, 0.906, 0.778), 4.3, "AREA")
    for key in ("LampWest", "LampEast"):
        if key in props:
            p = props[key].matrix_world @ studio.xyz(
                studio.items[445]["anchors"]["Light"]
            )
            glow(p - V((0, 0, 0.025)), 65, (1, 0.659, 0.278), 0.204)
    cam.data.type = "PERSP"
    cam.data.lens = args.lens
    cam.location = V(args.eye)
    cam.rotation_euler = (
        (V(args.focus) - cam.location).to_track_quat("-Z", "Y").to_euler()
    )
    scene.render.filepath = str(studio.ROOT / args.out)
    studio.proof.studio_render(scene)


def render(args):
    studio.args = args
    studio.reset()
    layout = recipes(studio.items)[args.set]
    if args.skip:
        layout = {k: v for k, v in layout.items() if k not in args.skip.split(",")}
    props = place(layout)
    if args.eye:
        photograph(args, props)
    else:
        studio.draw()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--set", default="barn")
    p.add_argument("--draft")
    p.add_argument("--skip")
    p.add_argument("--eye", nargs=3, type=float)
    p.add_argument("--focus", nargs=3, type=float, default=(0, 0, 1.33))
    p.add_argument("--lens", type=float, default=28)
    p.add_argument("--pose", action="append", default=[])
    p.add_argument("--elevation", type=float, default=21)
    p.add_argument("--angle", type=float, default=25)
    p.add_argument("--ratio", type=float, default=0.708)
    p.add_argument("--size", type=int, default=1220)
    p.add_argument("--samples", type=int, default=23)
    p.add_argument("--transparent", action="store_true")
    p.add_argument("--out", default=".scratch/room.png")
    render(p.parse_args(sys.argv[sys.argv.index("--") + 1 :]))
