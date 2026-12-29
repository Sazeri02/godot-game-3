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


def forklift(items):
    fork = items[20]
    # Lift 0.6 mm clear of the blade flats to ignore intended support contacts.
    root = np.array(fork["anchors"]["PalletRoot"]) + [0, 0.0006, 0]
    forks = tree(triangles(ROOT / fork["file"]))
    for ident in (273, 276, 282, 285, 286):
        load = items[ident]
        src = triangles(ROOT / load["file"])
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


if __name__ == "__main__":
    data = catalog()
    forklift(data)
    assert not pair(data, 1, "Deck", 210)
    assert not pair(data, 1, "Deck", 303)
    assert not pair(data, 1, "Deck", 1021, 180)
    assert not pair(data, 22, "Deck", 1)
