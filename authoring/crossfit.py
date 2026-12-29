"""Test glTF silhouette intersections at shared assembly markers with Blender BVH.

Run in Blender with --python-exit-code 1 and -P authoring/crossfit.py.
Uses Godot XYZ positions read from the shipping glTF buffers.
"""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stations import catalog
from clearance import triangles
from plan import ROOT
from mathutils.bvhtree import BVHTree
import numpy as np


def tree(tri):
    return BVHTree.FromPolygons(
        tri.reshape(-1, 3).tolist(),
        np.arange(tri.size // 3, dtype=int).reshape(-1, 3).tolist(),
        all_triangles=True,
    )


def forklift(items, model=20):
    fork = items[model]
    # Lift 0.6 mm clear of the blade flats to ignore intended support contacts.
    root = np.array(fork["anchors"]["PalletRoot"]) + [0, 0.0006, 0]
    forks = tree(triangles(ROOT / fork["file"]))
    for ident in (
        *sorted(
            {273, 276, 282, 285, 286}.union(
                i for i, d in items.items() if d.get("fork_shoes")
            )
        ),
    ):
        load = items[ident]
        src = triangles(ROOT / load["file"])
        # Long road barriers are picked up across the travel axis.
        if items[ident].get("fork_axis") == "x":
            src = src[:, :, [2, 1, 0]] * [-1, 1, 1]
        src += root
        ok = True
        for offset in (1.518, 1.14, 0.788, 0.441, 0.229, 0.082, 0):
            mesh = src + [0, 0, offset]
            hits = forks.overlap(tree(mesh))
            if hits:
                ok = False
                print(
                    "Contact",
                    ident,
                    "entry",
                    offset,
                    len(hits),
                    mesh[hits[0][1]].round(3).tolist(),
                )
                break
        print("Forks", ident, ok)
        assert ok, ident


def pair(items, carrier, marker, load, turn=0, correction=(0, 0.0006, 0)):
    import math

    a = math.radians(turn)
    r = np.array(
        [[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]
    )
    first = items[carrier]
    second = items[load]
    anchor = np.array(first["anchors"][marker])
    deck = triangles(ROOT / first["file"])
    payload = triangles(ROOT / second["file"]) @ r.T + anchor + correction
    hits = tree(deck).overlap(tree(payload))
    print(first["name"], marker, second["name"], len(hits), "contacts")
    if hits:
        print(np.array([payload[i] for _, i in hits[:1]]).round(3))
    return len(hits)


def net_check(data):
    straps = data[123]
    carrier = data[straps["carrier"]]
    load = data[straps["restraint_load"]]
    deck = np.array(carrier["anchors"]["Deck"])
    base = (np.array(load["minimum"]) + np.array(load["maximum"])) * 0.5
    base[1] = load["minimum"][1]
    cargo = triangles(ROOT / load["file"]) - base + deck
    shifts = [
        np.array(carrier["anchors"][k]) - np.array(straps["anchors"][k])
        for k in straps["anchor_set"]
    ]
    assert np.max(np.abs(np.diff(shifts, axis=0))) < 0.0001, "Bridle anchor pitch"
    net = triangles(ROOT / straps["file"]) + shifts[0]
    tr = tree(net)
    errors = []
    for label, other in (("milk", cargo), ("body", triangles(ROOT / carrier["file"]))):
        hits = tr.overlap(tree(other))
        if hits:
            q = np.array([net[i].mean(0) for i, j in hits])
            print(
                label, len(hits), "contact bounds", q.min(0).round(3), q.max(0).round(3)
            )
            errors.append(label)
    if load.get("restraint") == 123:
        gaps = []
        for k in sorted(load["pivots"]):
            if not k.startswith("Lid_"):
                continue
            verts = (
                triangles(ROOT / load["file"], include={k}).reshape(-1, 3) - base + deck
            )
            peak = verts[:, 1].max()
            pts = verts[verts[:, 1] >= peak - 0.006]
            gap = min(tr.find_nearest(p)[3] for p in pts)
            gaps.append(round(gap * 1000, 2))
        print("Grip to net clearance, mm", gaps)
        assert len(gaps) == 6 and min(gaps) > 0.4 and max(gaps) < 9, gaps
    print("Four hooks", shifts[0], "intersections", errors)
    assert not errors, errors


if __name__ == "__main__":
    data = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for row in json.loads((folder / "game/catalog/02_parts.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    if "--cargo-draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--cargo-draft") + 1]
        for row in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    if "--route-draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--route-draft") + 1]
        for row in json.loads((folder / "game/catalog/06_routes.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    net_check(data)
    forklift(data, 98)
    forklift(data)
    assert not pair(data, 1, "Deck", 210)
    assert not pair(data, 1, "Deck", 210, 180)
    assert not pair(data, 1, "Deck", 303)
    assert not pair(data, 1, "Deck", 303, 180)
    assert not pair(data, 1, "Deck", 314, 180)
    assert not pair(data, 6, "Deck", 246)
    assert not pair(data, 1, "Deck", 1021, 180)
    assert not pair(data, 22, "Deck", 1)
