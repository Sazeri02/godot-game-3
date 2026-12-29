"""Sweep the secondary joints in the resident GLBs. Windows and eyewear
use rigid pivots. The drum test measures each mallet's distance to the batter
head at the bottom of its stroke. All quantities are in Godot metres.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from people_check import *


def fittings(r, chk):
    a = Assembly(r)
    for key in r.get("motion", {}):
        if "_" in key or key in ("Hips", "Chest", "Head", "CaseLid", "Guitar"):
            continue
        base = tree(a.geom(skip=(key,)))
        found = []
        for value in a.values(key, 29):
            part = a.transformed(key, value)
            if not len(part):
                raise ValueError((r["name"], key))
            active = (r["id"], key)
            before = chk.issues[active]
            chk.pair(active, round(float(value), 3), base, tree(part), part)
            if chk.issues[active] > before:
                found.append(round(float(value), 2))
        if found:
            print(
                "Occupied", r["id"], key, len(found), min(found), max(found), flush=True
            )
    if r.get("paired_item") == "Tray":
        core = tree(a.geom(skip=("Tray",)))
        chk.pair((r["id"], "Tray"), 0, core, tree(a.geom("Tray")), a.geom("Tray"))


def strikes(r, chk):
    a = Assembly(r)
    skin0 = a.geom("Snare")
    fixed = tree(skin0)
    for s in ["_R", "_L"]:
        tip = a.geom("Tool" + s)
        for v in np.linspace(-28, r["drumstroke"], 37):
            model = a.transforms({"Hand" + s: float(v)})
            tm = model["Tool" + s]
            stroke = tip @ np.asarray(tm.to_3x3()).T + np.asarray(tm.translation)
            chk.pair("Snare" + s, round(float(v), 3), fixed, tree(stroke), stroke)
        p = stroke.reshape(-1, 3)
        low = p[p[:, 1].argmin()]
        dist = fixed.find_nearest(Vector(low))[3]
        print("Batter", s, "gap", round(dist * 1000, 3), "mm", flush=True)
        if dist > 0.0015:
            raise ValueError("Missed beat")


if __name__ == "__main__":
    batch = models()
    chk = Clearances()
    subset = (
        {int(i) for i in sys.argv[sys.argv.index("--ids") + 1].split(",")}
        if "--ids" in sys.argv
        else None
    )
    for i in range(1065, 1150):
        if subset and i not in subset:
            continue
        r = batch[i]
        if r.get("revision") != 4:
            continue
        fittings(r, chk)
        if r.get("drumstroke"):
            strikes(r, chk)
    chk.finish("Resident actions")
