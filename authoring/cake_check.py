"""Check the two travel straps, the raised cream piping and the upright cake on 0001."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crossfit import ROOT, catalog, tree, triangles, np


def check(path, body):
    harness = triangles(path, include={"Harness"})
    stack = triangles(path, include={"Tier_1", "Tier_2", "Tier_3", "Topper"})
    a = tree(harness).overlap(tree(stack))
    if a:
        pts = np.array([harness[i].mean(0) for i, j in a])
        b = np.array([stack[j].mean(0) for i, j in a])
        print(
            "Stack contact",
            b.min(0).round(4),
            b.max(0).round(4),
            b[:: max(1, len(a) // 13)].round(4),
        )
        print("Strap contact", len(a), pts.min(0).round(4), pts.max(0).round(4))
    points = triangles(path)
    low, high = points.min((0, 1)), points.max((0, 1))
    print("Size", high - low, "Usable deck", body["deck_m"])
    center = (low + high) * 0.5
    center[1] = low[1]
    seated = (points - center) * [-1, 1, -1] + body["anchors"]["Deck"] + [0, 0.0005, 0]
    hits = tree(triangles(ROOT / body["file"])).overlap(tree(seated))
    print("Cake versus pickup", len(hits), "contacts")
    assert np.all((high - low)[[0, 2]] + 0.008 <= np.array(body["deck_m"]))
    assert not hits and not a


if __name__ == "__main__":
    items = catalog()
    base = ROOT / ".scratch/fitting" if "--draft" in sys.argv else ROOT
    check(base / items[210]["file"], items[1])


def cake_turns(data, path, index, samples=90):
    import math

    station = data[index]
    key = next(iter(station["motion"]))
    assert station["motion"][key]["axis"] == "y"
    fixed = tree(triangles(ROOT / station["file"], skip={key}))
    plate = triangles(ROOT / station["file"], include={key})
    load = triangles(path) + np.array(station["anchors"]["Cargo"]) + [0, 0.0003, 0]
    pivot = np.array(station["pivots"][key])
    seating = tree(plate).overlap(tree(load))
    if seating:
        print(
            "Plate contact",
            len(seating),
            [load[i].mean(0).round(4) for _, i in seating[:2]],
        )
    assert not seating
    collisions = []
    for n in range(samples):
        a = math.tau * n / samples
        rot = np.array(
            [[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]
        )
        posed = (load - pivot) @ rot.T + pivot
        contacts = fixed.overlap(tree(posed))
        if contacts:
            collisions.append(
                (n, len(contacts), posed[contacts[0][1]].mean(0).round(4))
            )
    print(
        "Cake turntable",
        index,
        samples,
        "poses",
        len(collisions),
        "contacts",
        collisions[:2],
    )
    assert not collisions


if __name__ == "__main__":
    for index in [1480, 1500]:
        cake_turns(items, base / items[210]["file"], index)
