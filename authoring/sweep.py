"""Reimport GLBs in Blender and sweep selected rigid nodes against the fixed hull.

This catches bodywork clipping a tire or a pivot fitted on the wrong side.
The test samples the requested poses. It tests triangle intersection, not
volumetric containment, moving-vs-moving contacts or simulation dynamics.
Run: blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/sweep.py -- --ids 1
"""

import bpy, sys, json, argparse, math
from pathlib import Path
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[1]


def points(node, ref):
    result = []
    faces = []
    for obj in [node, *node.children_recursive]:
        if obj.type != "MESH":
            continue
        mat = ref.matrix_world.inverted() @ obj.matrix_world
        start = len(result)
        result.extend(mat @ v.co for v in obj.data.vertices)
        faces.extend(
            tuple(i + start for i in tri.vertices) for tri in obj.data.polygons
        )
    return result, faces


def test(metadata, path, steps):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=False)
    root = next(obj for obj in bpy.context.scene.objects if not obj.parent)
    nodes = {node.name: node for node in root.children_recursive}
    base = BVHTree.FromPolygons(*points(nodes["Hull"], root), all_triangles=True)
    total = 0
    errors = []
    for name in metadata["clearance"]:
        node = nodes[name]
        spec = metadata["motion"][name]
        verts, faces = points(node, root)
        limits = spec["range"] or [0, 360]
        if spec["range"] is None:
            limits = [0, 360 * (steps - 1) / steps]
        pivot = (root.matrix_world.inverted() @ node.matrix_world).translation
        axis = {"x": (1, 0, 0), "y": (0, 0, 1), "z": (0, -1, 0)}[spec["axis"]]
        if "axis_vector" in spec:
            x, y, z = spec["axis_vector"]
            axis = (x, -z, y)
        for j in range(steps):
            angle = limits[0] + (limits[1] - limits[0]) * j / (steps - 1)
            if spec["action"] == "rot":
                rot = Matrix.Rotation(math.radians(angle), 3, axis)
                vs = [pivot + rot @ (v - pivot) for v in verts]
            else:
                vs = [v + Vector(axis) * angle for v in verts]
            hits = base.overlap(BVHTree.FromPolygons(vs, faces, all_triangles=True))
            if hits:
                errors.append((metadata["id"], name, round(angle, 3), len(hits)))
            total += 1
    return total, errors


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--ids", default="")
    p.add_argument("--steps", type=int, default=19)
    p.add_argument("--input", default=".")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    requested = {int(x) for x in args.ids.split(",") if x}
    found = set()
    checks = 0
    errors = []
    for file in sorted((ROOT / "game/catalog").glob("*.json")):
        for record in json.loads(file.read_text()):
            i = record["id"]
            if requested and i not in requested or not record.get("clearance"):
                continue
            found.add(i)
            num, problems = test(record, ROOT / args.input / record["file"], args.steps)
            checks += num
            errors += problems
    print(
        "Rigid clearance",
        len(found),
        "models",
        checks,
        "poses",
        len(errors),
        "failures",
    )
    if errors:
        raise ValueError(errors[:30])
    assert checks and requested <= found, requested - found
