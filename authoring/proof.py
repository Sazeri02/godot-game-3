"""Blender Cycles turntable stills from exported Godot files (not the source).
blender -b -t 3 -P authoring/proof.py -- --select '01*' --size 420
"""

import bpy, sys, argparse, math
from mathutils import Vector as V
from pathlib import Path
from math import sin, cos, radians

ROOT = Path(__file__).resolve().parents[1]


def studio():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = args.samples
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 1
    sc.cycles.transparent_max_bounces = 10
    sc.render.resolution_x = args.size
    sc.render.resolution_y = round(args.size * 0.83)
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.film_transparent = True
    sc.render.image_settings.color_mode = "RGBA"
    sc.world = bpy.data.worlds.new("Sky")
    sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.84, 0.89, 1, 1)
    bg.inputs[1].default_value = 0.74
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = 0.1
    for i, (p, power, color, angle) in enumerate(
        [
            ((-4, -4, 7), 3.4, (1, 0.86, 0.68), 0.31),
            ((4, -2, 2), 1.28, (0.71, 0.87, 1), 0.6),
            ((1, 4, 3), 3, (1, 0.87, 0.67), 0.55),
        ]
    ):
        light = bpy.data.lights.new("Sun", "SUN")
        light.energy = power
        light.angle = angle
        light.color = color
        ob = bpy.data.objects.new("Sun", light)
        sc.collection.objects.link(ob)
        ob.rotation_euler = (-V(p)).to_track_quat("-Z", "Y").to_euler()
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Ortho"))
    sc.collection.objects.link(cam)
    cam.data.type = "ORTHO"
    cam.data.clip_start = 0.0001
    cam.data.clip_end = 4000
    sc.camera = cam
    return sc, cam


def studio_render(sc):
    """Output a Cycles still. Optional path to the OIDN Python package
    for Blender distribution builds that lack the built-in denoiser.
    Operates on linear render buffers before applying the view transform.
    """
    import os

    external = os.getenv("DDI_DENOISE", "")
    if not external:
        bpy.ops.render.render(write_still=True)
        return
    import _cycles

    if getattr(_cycles, "with_openimagedenoise", False):
        sc.cycles.use_denoising = True
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
        bpy.ops.render.render(write_still=True)
        return
    import tempfile

    path = sc.render.filepath
    with tempfile.TemporaryDirectory() as tmp:
        # Blender does not provide direct access to floating-point pixels
        # from Render Result in background mode. Preserve scene-linear float.
        sc.render.filepath = os.path.join(tmp, "raw.exr")
        sc.render.image_settings.file_format = "OPEN_EXR"
        sc.render.image_settings.color_depth = "32"
        bpy.ops.render.render(write_still=True)
        render_buffer(sc, tmp, path, external)


def render_buffer(sc, tmp, path, external):
    import subprocess, os, numpy as np

    buffer = bpy.data.images.load(sc.render.filepath, check_existing=False)
    w, h = buffer.size
    rgba = np.empty((h, w, 4), np.float32)
    buffer.pixels.foreach_get(rgba.reshape(-1))
    raw = os.path.join(tmp, "linear.npy")
    np.save(raw, rgba)
    subprocess.run(
        [
            "python3",
            str(Path(__file__).with_name("denoise.py")),
            os.path.abspath(external),
            raw,
            "alpha" if sc.render.film_transparent else "opaque",
        ],
        check=True,
    )
    rgba = np.load(raw)
    sc.render.filepath = path
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_depth = "8"
    buffer.pixels.foreach_set(rgba.reshape(-1))
    buffer.update()
    buffer.save_render(path, scene=sc)
    bpy.data.images.remove(buffer)
    print("Denoised proof", path, flush=True)


def render(path, dst):
    sc, cam = studio()
    bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=False)
    objs = [ob for ob in sc.objects if ob.type == "MESH"]
    points = [ob.matrix_world @ v.co for ob in objs for v in ob.data.vertices]
    theta = radians(args.angle)
    if "vehicles/" in str(path) or "traffic/" in str(path):
        if args.angle == 34:
            theta = radians(48)
    # The decorated face of a backpack points away from the wearer.
    if path.parent.name == "packs":
        if args.angle == 34:
            theta = radians(147)
        elif args.angle == 143:
            theta = radians(-32)
    elev = radians(args.elevation if "06_routes/" not in str(path) else 47)
    q = V((sin(theta) * cos(elev), -cos(theta) * cos(elev), sin(elev))).to_track_quat(
        "Z", "Y"
    )
    cam.rotation_euler = q.to_euler()
    inv = q.inverted()
    ranges = [(min(a), max(a)) for a in zip(*(inv @ v for v in points))]
    center = q @ V([(a + b) * 0.5 for a, b in ranges])
    w, h, depth = [b - a for a, b in ranges]
    span = max(w, h / 0.83)
    cam.data.ortho_scale = span * 1.135
    cam.location = center + q @ V((0, 0, span * 2 + depth))
    sc.render.filepath = str(dst)
    studio_render(sc)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--select", default="*")
    p.add_argument("--only", default="")
    p.add_argument("--input", default="game/art")
    p.add_argument("--out", default=".scratch/stills")
    p.add_argument("--size", type=int, default=360)
    p.add_argument("--samples", type=int, default=7)
    p.add_argument("--angle", type=float, default=34)
    p.add_argument("--elevation", type=float, default=23)
    p.add_argument("--force", action="store_true")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    for path in sorted((ROOT / args.input).glob(args.select + "/*/*.glb")):
        if args.only and not any(x in path.stem for x in args.only.split(",")):
            continue
        dst = ROOT / args.out / (path.stem + ".png")
        if (
            dst.exists()
            and dst.stat().st_mtime > path.stat().st_mtime
            and not args.force
        ):
            continue
        dst.parent.mkdir(exist_ok=True, parents=True)
        render(path, dst)
