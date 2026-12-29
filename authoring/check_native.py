"""Verify saved Blender collections and attachment hierarchies against the distributed GLBs.
Run inside Blender with --python-exit-code 1. Pass one or more book keys or no arguments.
"""

import sys, json, bpy, struct
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plan import ROOT
from collections import defaultdict
from stations import catalog
from mathutils import Vector


def xyz(v):
    return Vector((v.x, v.z, -v.y))


def inspect(group, record):
    with (ROOT / record["file"]).open("rb") as f:
        magic, version, size, chunk, kind = struct.unpack("<4sIII4s", f.read(20))
        assert magic == b"glTF" and version == 2 and kind == b"JSON"
        nodes = json.loads(f.read(chunk))["nodes"]
    names = [obj["name"] for obj in nodes]
    slug = f'{record["id"]:04}_{record["name"]}'
    assert group.name == slug and names[0] == slug, slug
    objects = {o.name[5:] if o.parent else o.name: o for o in group.objects}
    assert len(objects) == len(group.objects) and set(objects) == set(names), (
        slug,
        set(objects) ^ set(names),
    )
    master = objects[slug]
    assert not master.parent and master.get("asset_id") == slug[:4], slug
    assert (
        master.get("asset_key") == record["name"]
        and master.get("family") == record["family"]
    )
    materials = set()
    meshes = 0
    faces = 0
    for k, g in enumerate(nodes):
        label = names[k]
        ob = objects[label]
        if k:
            assert (Vector(g["translation"]) - xyz(ob.location)).length <= 0.00001, (
                slug,
                label,
                "pivot",
            )
        for i in g.get("children", []):
            assert objects[names[i]].parent == ob, (slug, label, "parent", names[i])
        if "mesh" not in g:
            assert ob.type == "EMPTY", (slug, label, ob.type)
            continue
        assert ob.type == "MESH" and ob.data.vertices and ob.data.polygons, (
            slug,
            label,
        )
        m = ob.data
        pigment = m.color_attributes.get("Pigment")
        assert (
            pigment
            and pigment.domain == "POINT"
            and len(pigment.data) == len(m.vertices)
        ), (slug, label, "colour")
        meshes += 1
        m.calc_loop_triangles()
        faces += len(m.loop_triangles)
        for material in m.materials:
            assert material and material.use_nodes, (slug, label, "material")
            materials.add(material)
    count = 0
    for material in materials:
        for n in material.node_tree.nodes:
            if n.type == "TEX_IMAGE":
                assert n.image and n.image.packed_file, (
                    slug,
                    material.name,
                    "missing packed texture",
                )
                count += 1
    assert meshes > 0
    expected = faces - record.get("culled", 0) + record.get("surface_delta", 0)
    assert expected == record["triangles"], (slug, faces, expected, record["triangles"])
    return meshes, count


def run(selected):
    packs = defaultdict(list)
    for r in catalog().values():
        if not selected or r["book"] in selected:
            packs[r["source"]].append(r)
    assert packs, selected
    totals = [0, 0, 0]
    for src in sorted(packs):
        rows = packs[src]
        bpy.ops.wm.read_factory_settings(use_empty=True)
        expected = {f'{r["id"]:04}_{r["name"]}': r for r in rows}
        with bpy.data.libraries.load(str(ROOT / src), link=False) as (before, after):
            assert set(before.collections) == set(expected), (
                src,
                set(before.collections) ^ set(expected),
            )
            after.collections = list(expected)
        for group in after.collections:
            assert group, src
            meshes, imgs = inspect(group, expected[group.name])
            totals[0] += 1
            totals[1] += meshes
            totals[2] += imgs
        print("SOURCE", src, len(rows), flush=True)
    print(
        "Verified",
        len(packs),
        "files",
        totals[0],
        "collections",
        totals[1],
        "mesh objects",
        totals[2],
        "packed image references",
    )


if __name__ == "__main__":
    run(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
