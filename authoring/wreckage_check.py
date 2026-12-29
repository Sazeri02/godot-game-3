"""Inspect the 14 native Blender packs alongside their V4 impact pairs.
Run blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/wreckage_check.py.
"""

from collections import Counter, defaultdict
import json
from pathlib import Path
import struct
import sys

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import glb
from plan import ROOT
from stations import catalog


def textures(record):
    raw = (ROOT / record["file"]).read_bytes()
    size = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20 : 20 + size])
    data = {}
    for image in doc.get("images", ()):
        view = doc["bufferViews"][image["bufferView"]]
        start = 28 + size + view.get("byteOffset", 0)
        data[image["name"]] = raw[start : start + view["byteLength"]]
    return data


def exported(record):
    count, dims, flat, shape, _ = glb(ROOT / record["file"])
    assert not flat and count == record["triangles"]
    assert np.allclose(dims, record["size"], atol=0.00001)
    return shape


def engine(point):
    x, y, z = point
    return np.array([x, z, -y])


def native(root, record):
    ident = record["id"]
    assert int(root["asset_id"]) == ident
    assert root["family"] == record["family"] and root["asset_key"] == record["name"]
    assert root.name == f'{ident:04}_{record["name"]}'
    assert root.users_collection[0].name == root.name
    assert not root.parent and root.location.z == 0
    marks = set()
    points = []
    total = 0
    for child in root.children_recursive:
        assert child.name.startswith(f"{ident:04}_"), child.name
        assert child.scale[:] == (1, 1, 1)
        key = child.name[5:]
        local = root.matrix_world.inverted() @ child.matrix_world
        pivot = engine(local.translation)
        if key != "Hull":
            dest = (
                record["anchors"][key[6:]]
                if key.startswith("Mount_")
                else record["pivots"][key]
            )
            marks.add(key)
            assert np.allclose(pivot, dest, atol=0.00001), (ident, key, pivot, dest)
        if child.type == "EMPTY":
            assert key.startswith("Mount_"), child.name
            continue
        mesh = child.data
        assert mesh.color_attributes["Pigment"].domain == "POINT"
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        if mesh.uv_layers.get("Paint"):
            uv = np.empty((len(mesh.loops), 2), np.float32)
            mesh.uv_layers["Paint"].data.foreach_get("uv", uv.ravel())
            assert np.isfinite(uv).all()
        vertices = np.empty((len(mesh.vertices), 3), np.float32)
        mesh.vertices.foreach_get("co", vertices.ravel())
        points.append(vertices[:, [0, 2, 1]] * [1, 1, -1] + pivot)
    assert marks == set(record["pivots"]) | {"Mount_" + k for k in record["anchors"]}
    assert (
        total - record["culled"] + record.get("surface_delta", 0) == record["triangles"]
    )
    cloud = np.concatenate(points)
    # Layer separation can displace a painted surface by a small fraction
    # of a millimetre in the GLB. Check against authored bounds before packing.
    delta = max(
        abs(cloud.min(0) - record["minimum"]).max(),
        abs(cloud.max(0) - record["maximum"]).max(),
    )
    assert delta < 0.001, (ident, delta)
    return delta


def run():
    index = catalog()
    sources = defaultdict(list)
    roles = Counter()
    meshes = set()
    origins = set()
    prints = 0
    for ident in range(1390, 1480):
        r = index[ident]
        a = index[r["replaces"]]
        assert r["revision"] == a["revision"] == 4
        assert r["intact"] == a["name"]
        assert a["id"] not in origins
        origins.add(a["id"])
        assert set(r["pivots"]) == set(r["debris"])
        roles.update(r["debris"].values())
        sources[r["source"]].append(r)
        meshes.add(exported(r))
        before, after = textures(a), textures(r)
        if f'Print_{a["id"]:04}' in before:
            assert before[f'Print_{a["id"]:04}'] == after[f"Print_{ident:04}"], ident
            prints += 1
    assert len(meshes) == len(origins) == 90 and prints == 4
    assert len(roles) == 12 and roles["fin"] == roles["swim"] == 3
    deviation = 0
    loaded = 0
    for relative, items in sources.items():
        bpy.ops.wm.open_mainfile(
            filepath=str(ROOT / relative), load_ui=False, use_scripts=False
        )
        assert bpy.context.scene.unit_settings.system == "METRIC"
        roots = {
            int(ob["asset_id"]): ob
            for ob in bpy.context.scene.objects
            if "asset_id" in ob
        }
        assert set(roots) == {r["id"] for r in items}, relative
        for r in items:
            deviation = max(deviation, native(roots[r["id"]], r))
            for name, image in textures(r).items():
                assert bytes(bpy.data.images[name].packed_file.data) == image, (
                    r["id"],
                    name,
                )
            loaded += 1
    print(
        f"Verified {loaded} Blender models in {len(sources)} packs, {len(origins)} matched pairs,"
        f" {sum(roles.values())} channels, {prints} matching prints."
        f" Largest bounds deviation {deviation * 1000:.3f} mm."
    )


if __name__ == "__main__":
    run()
