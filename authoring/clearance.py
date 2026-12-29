"""Test selected drivable landmark silhouettes against a rectangular vehicle profile.
Run from Python with NumPy. The profile is extruded along Godot Z at X=0.
This is a conservative swept visual clearance test for straight, level approaches.
"""

from plan import ROOT
import json, struct
import numpy as np


def triangles(p, skip=(), offsets=None, include=None, opaque=False):
    """Decode GLB hierarchy in Godot space. Exclusions apply to subtrees.
    The exporter writes rest translations and bakes all other transforms.
    """
    data = p.read_bytes()
    n = struct.unpack_from("<I", data, 12)[0]
    m = json.loads(data[20 : 20 + n])

    def attr(i):
        a = m["accessors"][i]
        view = m["bufferViews"][a["bufferView"]]
        k = {"SCALAR": 1, "VEC3": 3}[a["type"]]
        return np.frombuffer(
            data,
            {5123: "<u2", 5125: "<u4", 5126: "<f4"}[a["componentType"]],
            k * a["count"],
            28 + n + view.get("byteOffset", 0) + a.get("byteOffset", 0),
        ).reshape(-1, k)

    def walk(i, start):
        node = m["nodes"][i]
        name = node.get("name", "")
        if name in skip:
            return
        origin = start + node.get("translation", [0, 0, 0])
        if offsets and name in offsets:
            origin = origin + np.asarray(offsets[name])
        if "mesh" in node and (not include or name in include):
            for prim in m["meshes"][node["mesh"]]["primitives"]:
                if (
                    opaque
                    and m["materials"][prim["material"]].get("alphaMode") == "BLEND"
                ):
                    continue
                p = attr(prim["attributes"]["POSITION"]) + origin
                yield p[attr(prim["indices"]).reshape(-1, 3)]
        for child in node.get("children", []):
            yield from walk(child, origin)

    parts = list(walk(0, np.zeros(3)))
    return np.concatenate(parts) if parts else np.empty((0, 3, 3))


def overlap(tri, w, low, h):
    # Separating axis test on the projection to XY. The two box normals first.
    q = tri[:, :, :2] - np.array([0, (low + h) * 0.5])
    b = np.array([w * 0.5, (h - low) * 0.5])
    hit = np.all((q.min(1) < b) & (q.max(1) > -b), 1)
    ids = np.where(hit)[0]
    t = q[ids]
    for j in range(3):
        v = t[:, (j + 1) % 3] - t[:, j]
        axis = v[:, ::-1] * [-1, 1]
        proj = (t * axis[:, None, :]).sum(2)
        border = np.abs(axis) @ b
        hit[ids] &= (proj.min(1) <= border) & (proj.max(1) >= -border)
    return tri[hit]


def check(ids=None, strict=True):
    pickup = json.loads((ROOT / "game/catalog/01_vehicles.json").read_text())[0]
    cake = json.loads((ROOT / "game/catalog/03_cargo.json").read_text())[0]
    h = max(pickup["maximum"][1], pickup["anchors"]["Deck"][1] + cake["size"][1])
    width = pickup["size"][0]
    if ids is None:
        ids = [1275, 1276, 1281, 1282, 1292, 1298, 1307, 1315]
    fails = []
    for i in ids:
        path = next((ROOT / "game/art").glob(f"*/*/{i:04}_*.glb"))
        tri = triangles(path)
        hits = overlap(tri, width + 0.22, 0.075, h + 0.15)
        print(
            path.stem,
            (
                "OK"
                if not len(hits)
                else f"{len(hits)} potential obstructions at {hits[:1].round(2)}"
            ),
        )
        if len(hits):
            fails.append(i)
    print(
        f"Test profile {width+.22:.3f} m wide and {h+.15:.3f} m high. Ground details below 0.075 m ignored."
    )
    if strict and fails:
        raise SystemExit("Obstructions in " + str(fails))


if __name__ == "__main__":
    check()
