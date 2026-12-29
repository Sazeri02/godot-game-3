"""Full-triangle placement and load clearance on the wide rack.
Use --all to check all deliveries. Otherwise check the ten milestone loads.
"""

from pathlib import Path
import sys, json, math

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from crossfit import catalog, ROOT, triangles, tree


def check(data, ids):
    rack = data[90]
    tug = data[13]
    assert 13 in rack["tow_with"]
    hitch = np.array(tug["anchors"][rack["tow_class"]])
    pin = np.array(rack["anchors"]["Tow"])
    center = np.array(rack["anchors"]["Deck"])
    deck = tree(triangles(ROOT / rack["file"]))
    tractor = triangles(ROOT / tug["file"]) - hitch
    poses = []
    # Rotate the tractor, keeping the rack and cargo as the reference.
    for q in sorted([-14, 14, *range(-45, 46, 5)]):
        a = math.radians(q)
        m = np.array(
            [[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]
        )
        truck = tractor @ m + pin
        poses.append((q, tree(truck)))
    errors = []
    offsets = []
    for ident in ids:
        item = data[ident]
        lo = np.array(item["minimum"])
        hi = np.array(item["maximum"])
        ground = (lo + hi) * 0.5
        ground[1] = lo[1]
        w, d = rack["deck_m"]
        size = hi - lo
        margins = [(w - size[0]) * 0.5, (d - size[2]) * 0.5]
        assert min(margins) > 0.004, (ident, margins)
        # Every load can be mounted at offset zero on this particular rack.
        yaw = item.get("presentation_yaw", 0)
        assert yaw in (0, 180), (ident, yaw)
        shell = triangles(ROOT / item["file"]) - ground
        if yaw == 180:
            shell *= [-1, 1, -1]
        shell += center
        payload = tree(shell)
        hits = payload.overlap(deck)
        if hits:
            errors.append((ident, "rack", len(hits)))
        for angle, truck in poses:
            hits = payload.overlap(truck)
            if hits:
                errors.append((ident, angle, len(hits)))
        # On #386 the ends of both crossmembers sit over plank seams.
        # Include interior samples on the actual lower support faces.
        near = shell.reshape(-1, 3)
        near = near[near[:, 1] < center[1] + 0.0015]
        flat = shell[shell[:, :, 1].max(axis=1) < center[1] + 0.0015]
        if len(flat):
            mids = [flat[:, i] * 0.5 + flat[:, (i + 1) % 3] * 0.5 for i in range(3)]
            near = np.concatenate([near, flat.mean(axis=1), *mids])
        # Test near-ground vertices and samples on the lower faces for deck support.
        resting = near[[deck.find_nearest(p, 0.003)[0] is not None for p in near]]
        if not len(resting):
            errors.append((ident, "floating"))
            continue
        support = resting[:, [0, 2]]
        if not (np.all(support.min(0) < -0.01) and np.all(support.max(0) > 0.01)):
            offsets.append(
                (ident, np.round(support.min(0), 3), np.round(support.max(0), 3))
            )
            if ident >= 380:
                errors.append((ident, "uneven support"))
        print(
            ident,
            item["name"],
            "side/end margin mm",
            np.round(np.array(margins) * 1000, 2),
            "support extent",
            np.round(np.ptp(support, axis=0), 2),
        )
    print("Support offset from bounds center", offsets)
    print(
        "HAULAGE",
        len(ids),
        "rack checks",
        len(ids) * len(poses),
        "towing poses",
        len(errors),
        "contacts",
    )
    assert not errors, errors


if __name__ == "__main__":
    assets = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for r in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            r["file"] = str(folder / r["file"])
            assets[r["id"]] = r
    ids = range(210 if "--all" in sys.argv else 380, 390)
    if "--ids" in sys.argv:
        ids = [int(i) for i in sys.argv[sys.argv.index("--ids") + 1].split(",")]
    check(assets, ids)
