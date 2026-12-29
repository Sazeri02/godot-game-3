"""Reimport the GLBs and render 21 populated stations with their actual attachment nodes.

blender -b -t 3 -P authoring/dockproof.py -- --size 560 --samples 12
"""

import argparse, json, sys
from pathlib import Path
import bpy
from mathutils import Vector as V
from math import sin, cos, radians

sys.path.insert(0, str(Path(__file__).resolve().parent))
import proof
from plan import ROOT


def load(record):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(
        filepath=str(ROOT / record["file"]), import_pack_images=False
    )
    nodes = [x for x in bpy.data.objects if x not in before]
    return next(x for x in nodes if x.parent is None)


def proof_station(scene_id, args, records):
    station = records[scene_id]
    scene, cam = proof.studio()
    root = load(station)
    for key, field in [("Cargo", "example_load"), ("Approach", "vehicle")]:
        if field not in station or (
            args.load_only and key == "Approach" and "example_load" in station
        ):
            continue
        mount = next(n for n in root.children_recursive if n.name == "Mount_" + key)
        item = load(records[station[field]])
        item.parent = mount
    bpy.context.view_layer.update()
    elev = radians(20 if scene_id != 1495 else 13)
    theta = radians(
        {1480: 51, 1483: 64, 1489: -57, 1496: 31, 1497: -28, 1499: -35, 1500: 51}.get(
            scene_id, 44
        )
    )
    if args.load_only:
        theta = radians(18 if scene_id not in (1489, 1498) else 32)
    q = V((sin(theta) * cos(elev), -cos(theta) * cos(elev), sin(elev))).to_track_quat(
        "Z", "Y"
    )
    inv = q.inverted()
    projected = [
        inv @ (o.matrix_world @ v.co)
        for o in scene.objects
        if o.type == "MESH"
        for v in o.data.vertices
    ]
    ranges = [(min(axis), max(axis)) for axis in zip(*projected)]
    w, h, d = [b - a for a, b in ranges]
    center = q @ V([(a + b) / 2 for a, b in ranges])
    span = max(w, h / 0.83) * 1.117
    cam.rotation_euler = q.to_euler()
    cam.location = center + q @ V((0, 0, d + 2 * span))
    cam.data.ortho_scale = span
    bpy.ops.mesh.primitive_plane_add(size=span * 20, location=(0, 0, -0.003))
    mat = bpy.data.materials.new("Ground")
    mat.diffuse_color = (0.689, 0.647, 0.533, 1)
    bpy.context.object.data.materials.append(mat)
    out = ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(out / (Path(station["file"]).stem + ".png"))
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=9)
    parser.add_argument("--size", type=int, default=540)
    parser.add_argument("--only", default="")
    parser.add_argument("--out", default=".scratch/docks")
    parser.add_argument("--load-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    proof.args = args
    records = {
        r["id"]: r
        for path in (ROOT / "game/catalog").glob("*.json")
        for r in json.loads(path.read_text())
    }
    for i in range(1480, 1501):
        if not args.only or str(i) in args.only.split(","):
            proof_station(i, args, records)
