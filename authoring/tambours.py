"""Run articulated covers along their return tracks on the exported GLBs."""

from pathlib import Path
import sys, math

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import *
from mathutils import Matrix


def panel_transform(shutter, pivot, point, travel):
    d = shutter.get("inward", 1)
    r = shutter["radius"]
    offset = shutter["turn"]
    shift = point[1] - pivot[1] + travel
    t = max(shift - offset, 0)
    alpha = min(t / r, math.pi / 2)
    depth = r * (1 - math.cos(alpha)) + max(0, t - alpha * r)
    dy = min(shift, offset) + r * math.sin(alpha) + pivot[1] - point[1]
    return np.array(Matrix.Rotation(d * alpha, 3, "X")), np.array([0, dy, d * depth])


def guides(entry):
    if entry.get("shutter"):
        yield entry["shutter"]
    yield from entry.get("shutters", [])


def check(entry, steps=144, spec=None):
    if spec is None:
        spec = entry["shutter"]
    path = ROOT / entry["file"]
    hull = tree(triangles(path, include={"Hull"}))
    panels = spec.get(
        "panels", [k for k in entry["pivots"] if k.startswith(("Panel_", "Slat_"))]
    )
    assert panels
    points = {k: np.array(entry["pivots"][k]) for k in panels}
    local = {k: triangles(path, include={k}) - p for k, p in points.items()}
    key = spec["driver"]
    pivot = entry["pivots"][key]
    counts = [0, 0]
    for travel in np.linspace(*entry["motion"][key]["range"], steps + 1):
        group = {}
        for k, p in points.items():
            rot, shift = panel_transform(spec, pivot, p, travel)
            tri = local[k] @ rot.T + shift + p
            mesh = tree(tri)
            for label, other in [("Hull", hull), *group.items()]:
                overlaps = mesh.overlap(other)
                if overlaps:
                    j = int(label != "Hull")
                    counts[j] += 1
                    if counts[j] <= 3:
                        print(
                            k,
                            label,
                            round(travel, 5),
                            len(overlaps),
                            tri[overlaps[0][0]].round(4),
                        )
            group[k] = mesh
    print(
        entry["name"],
        "poses",
        steps + 1,
        "panels",
        len(panels),
        "intersections case / panel",
        counts,
    )
    return sum(counts)


if __name__ == "__main__":
    items = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for f in (folder / "game/catalog").glob("*.json"):
            if f.is_symlink():
                continue
            for record in json.loads(f.read_text()):
                if (folder / record["file"]).exists():
                    record["file"] = str(folder / record["file"])
                    items[record["id"]] = record
    selected = (
        set(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
        if "--ids" in sys.argv
        else set(items)
    )
    checked = [
        check(entry, spec=spec)
        for k, entry in items.items()
        if k in selected
        for spec in guides(entry)
    ]
    assert checked and not sum(checked)
