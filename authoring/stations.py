"""Validate 21 stand-alone docking scenes and document their attachment points.
The static clearance test uses a separating axis triangle/box test. A flat
support surface may make contact. The station is tested in its rest pose.
"""

from plan import ROOT
from clearance import triangles
import numpy as np
import json


def hits(triangles, lo, hi):
    """Return triangles intersecting an axis aligned box with opposite corners lo, hi."""
    center = (lo + hi) * 0.5
    half = (hi - lo) * 0.5
    q = triangles - center
    ids = np.where(np.all((q.max(1) > -half) & (q.min(1) < half), 1))[0]
    if not len(ids):
        return triangles[ids]
    t = q[ids]
    edges = np.roll(t, -1, 1) - t
    axes = [np.cross(edges[:, 0], edges[:, 1])]
    for e in range(3):
        axes.extend(np.cross(edges[:, e], v) for v in np.eye(3))
    ok = np.ones(len(ids), dtype=bool)
    for a in axes:
        proj = (t * a[:, None]).sum(axis=2)
        radius = np.abs(a) @ half
        ok &= (proj.min(1) <= radius) & (proj.max(1) >= -radius)
    return triangles[ids[ok]]


def catalog():
    return {
        r["id"]: r
        for path in (ROOT / "game/catalog").glob("*.json")
        for r in json.loads(path.read_text())
    }


def verify():
    models = catalog()
    bad = []
    lines = [
        "# Loading and recovery stations",
        "",
        "The station is the parent. Place the truck and load as separate instances using the transforms of the two mounts below. Markers are exported as nested Node3D objects. Each example uses pickup [0001](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb).",
        "",
        "* **Mount_Approach** accepts the complete truck root, facing positive Z in Godot. Back up to a collection point or start at rest in the service bay.",
        "* **Mount_Cargo** accepts the named cargo root at its authored size. Parent the load here to follow the pallet or turntable. For a powered transfer use [the pose helper](MOVING_PARTS.md).",
        "* Stations **1493** and **1495** have a second vehicle marker named **Mount_Vehicle**. Use it in place of Approach to follow the moving scale or tilt bed.",
        "",
        "The rest-pose check in [stations.py](../authoring/stations.py) tests station triangles against a box around each mounted object. It allows floor contact and checks for support beneath the load. It does not sweep motion or guarantee a route for the truck. Oversize loads, including the piano and ice sculpture, require a suitable vehicle for transport.",
        "",
        "| Station | Example on platform | Use | Movable parts |",
        "|---|---|---|---|",
    ]

    def link(r):
        return f"[{r['id']:04} {r['name'].replace('_',' ')}](../{r['file']})"

    total = 0
    for number in range(1480, 1501):
        station = models[number]
        tri = triangles(ROOT / station["file"])
        pairs = [("Approach", models[station["vehicle"]])]
        if "example_load" in station:
            pairs.append(("Cargo", models[station["example_load"]]))
        for anchor, item in pairs:
            origin = np.asarray(station["anchors"][anchor])
            lo, hi = origin + np.array([item["minimum"], item["maximum"]])
            lo[1] += 0.006
            block = hits(tri, lo, hi)
            if len(block):
                bad.append((number, item["name"], len(block), block[0].round(3)))
            if anchor == "Cargo" or origin[1] > 0.031:
                top = lo.copy()
                top[1] += 0.001
                top[[0, 2]] = hi[[0, 2]]
                base = lo - np.array([0, 0.016, 0])
                if not len(hits(tri, base, top)):
                    bad.append((number, "platform height", origin))
            total += 1
        if len(pairs) == 2:
            vehicle = models[station["vehicle"]]
            example = pairs[1][1]
            p = np.array(station["anchors"]["Approach"])
            q = np.array(station["anchors"]["Cargo"])
            assert np.any(
                (p + vehicle["maximum"] < q + example["minimum"])
                | (q + example["maximum"] < p + vehicle["minimum"])
            ), number
        motions = ", ".join(station.get("motion", {})) or "—"
        lines.append(
            f"| {link(station)} | {link(pairs[1][1]) if len(pairs)==2 else '—'} | {station['station']} | {motions} |"
        )
    print("Static fits tested", total, "problems", len(bad))
    if bad:
        for failure in bad:
            print(*failure)
        raise SystemExit(1)
    (ROOT / "docs/STATIONS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    verify()
