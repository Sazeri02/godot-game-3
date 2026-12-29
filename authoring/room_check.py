"""Verify placements using exported triangles in world metres in Blender."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *
from interiors import garage, recipes


def placed(items, spec):
    a = Assembly(items[spec["id"]])
    mesh = a.posed(spec.get("pose", {}), spec.get("hide", []))
    return mesh @ (rot(spec["yaw"]) @ rot(spec.get("roll", 0), "z")).T + spec["at"]


def furnish(items, service=True):
    scene = garage(items, service)
    frame = ("Barn", "ToolWall", "FarWindow", "NearWindow", "Roof", "Glazing")
    c = Clearances()
    world = {key: placed(items, obj) for key, obj in scene.items()}
    structure = np.concatenate([world[k] for k in frame])
    furniture = {k: m for k, m in world.items() if k not in frame}
    c.check("Repair" if service else "Arrival", furniture, tree(structure))
    c.finish("Furnished bay, fixtures and furniture")


def mechanisms(items):
    c = Clearances()
    radiator = Assembly(items[469])
    fan = Assembly(items[472])
    p = radiator.anchors["Fan"] - fan.anchors["Seat"]
    core = tree(radiator.geom())
    for a in fan.values("Blades", 37):
        c.check(a, {"Fan": fan.posed({"Blades": a}) + p}, core)
    owner = Assembly(items[473])
    loads = {name: owner.geom(name) for name in owner.entry["motion"]}
    c.check("Springs", loads, tree(owner.geom("Hull")))
    for i in (465, 466, 467, 474, 484):
        a = Assembly(items[i])
        parts = a.posed_parts({})
        c.check(i, parts)
    for t in (451, 456):
        a = Assembly(items[t])
        if t == 456:
            cup = tree(a.geom("Demitasse"))
            for q in a.values("Filter", 43):
                c.check(q, {"Filter": a.transformed("Filter", q)}, cup)
        else:
            base = tree(a.geom("Hull"))
            for q in a.values("Rise", 34):
                c.check(
                    q,
                    {
                        "Stool": a.posed(
                            {"Rise": q, "Seat": q * 1984, "Lever": -13}, hide=["Hull"]
                        )
                    },
                    base,
                )
    c.finish("Bench spares and nested poses")


if __name__ == "__main__":
    items = models()
    if "--parts" in sys.argv:
        mechanisms(items)
    elif "--arrival" in sys.argv:
        furnish(items, False)
    else:
        furnish(items)
