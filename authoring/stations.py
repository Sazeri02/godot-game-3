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
    lines = """# Loading and recovery stations

[All 21 assets](books/16_logistics.md) · [Before and after](comparison/16_logistics/README.md) · [Godot inspector](../game/inspection/logistics_view.tscn) · [Rig helpers](../game/inspection/logistics.gd)

![The cake artist waits for the courier at Miette](gallery/16-miette.jpg)

Open `game/project.godot`, then open `inspection/logistics_view.tscn` and press **F6**. Use **←** and **→** to change stations, **Space** to pause, **Tab** for the wider approach and **N** to toggle night. Drag to orbit and scroll to zoom. **F** tracks the load. At the brickworks and port, **T** swaps a forklift or crane for the pickup.

The thirteen suppliers and Rosehill each have a dedicated cargo mount. Seven service stations cover weighing, towing, winching, washing, repair, fuel and dispatch. [View the yards in Godot](gallery/16-collection.jpg) · [Freight and scales](gallery/16-freight.jpg) · [Recovery and the reception](gallery/16-recovery.jpg)

## Transfer an existing load

Use a single `DeliveryLogistics` instance per library. The station can be translated and rotated. Coordinates use metres in Godot with +Y up and +Z toward the truck's front. The helper preserves the load's scale and uses the same cargo and vehicle sockets as [the deck fitter](../game/inspection/loadout.gd).

```gdscript
var bays := DeliveryLogistics.new(DeliveryLibrary.new())
var counter := bays.station(1480, true)
add_child(counter)
var pickup := bays.stand(counter)
var cake := bays.stock(counter)

# Call once per frame with the desired fraction from zero to one.
bays.handoff(counter, pickup, fraction)
# After reaching one the pickup owns the original cake.
DeliveryLogistics.release(pickup, self)
```

* `stand(station, vehicle_id, existing_vehicle)` accepts an entire rig. Omit the last two arguments to instantiate the recommended truck. `park_transform(station, vehicle_id)` gives the equivalent local transform for a vehicle parented elsewhere. In that case keep both nodes in the scene tree and pass the vehicle ID to `handoff`.
* `stock(station)` creates one display load. `receive(station, existing_item)` moves an existing matching item directly to an empty mount. `collect(station, vehicle)` loads the vehicle immediately. Invalid IDs, occupied sockets and unsuitable cargo return null.
* `handoff(station, vehicle, t, false, vehicle_id)` runs the same path toward the platform. Both directions accept arbitrary seeks. The first call captures the resting pose of any item already on the truck. Park first, with the suspension and cargo at rest.
* `operate(station, t)` samples the station's own mechanisms. Use it while displaying the load. Return to zero before calling `handoff`, which controls clearance moves itself. `recover(station, truck, t)` moves an attached pickup with the weighbridge, winch or tilt bed.
* Passing `true` to `station` adds coarse static and moving collision bodies for the structure. Movable proxies follow their parent joints. This is a scripted transfer. Loads do not simulate gravity, hydraulics or fluid flow.

## Reference frames

`Mount_Approach` remains the original pickup berth. Timber, loft freight and the gondola use `Mount_Rig` for the long vehicle. The pallet shuttle also accepts forklift **0020** at Z **4.29**, facing −Z. The gantry accepts crane truck **0011** at **(−0.087, 0, 6.45)**. The recommended vehicles below are the defaults for the helper. The F6 scene also demonstrates both specialist vehicles.

`Mount_Cargo` follows the working platform. The helper places the loaded socket 0.9 mm above it. Unfasten the aquarium hose before crossing the counter and open both timber dogs before raising the logs. On the scale and tilt bed, `Mount_VehicleSeat` and the original `Mount_Vehicle` coincide and move together. The winch eye follows the truck hitch. All 19 rinse sockets travel with the overhead bar and have local spray directions in [the catalog](../game/catalog/16_logistics.json).

| Station | Vehicle | Load | Action | Working parts |
|---|---|---|---|---|""".splitlines()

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
        recommended = models[station["dock"]["vehicle"]]
        if "Rig" in station["anchors"]:
            if recommended["id"] == 1:
                raise ValueError(f"{number} redundant Rig marker")
            origin = np.asarray(station["anchors"]["Rig"])
            lo, hi = origin + np.array([recommended["minimum"], recommended["maximum"]])
            block = hits(tri, lo + np.array([0, 0.006, 0]), hi)
            if len(block):
                bad.append((number, "rig", len(block), block[0].round(3)))
            total += 1
        if number in (1493, 1495):
            assert station["anchors"]["VehicleSeat"] == station["anchors"]["Vehicle"]
        motions = ", ".join(station.get("motion", {})) or "—"
        lines.append(
            f"| {link(station)} | {link(recommended)} | {link(pairs[1][1]) if len(pairs)==2 else '—'} | {station['station']} | {motions} |"
        )
    print("Static fits tested", total, "problems", len(bad))
    if bad:
        for failure in bad:
            print(*failure)
        raise SystemExit(1)
    lines.extend("""
![The couple receives the same cake at Rosehill](gallery/16-rosehill.jpg)

## Recheck a change

The [review entry point](../authoring/review/logistics.py) uses shared [machinery](../authoring/dock16.py) and separate modules for [collection](../authoring/collect16.py), [transfer](../authoring/transfer16.py) and [recovery](../authoring/recovery16.py). Rebuild the related GLBs and catalog before checking them.

Run these commands from the repository root. The last two use imported resources. For standalone GLB checks, use `-- --raw` instead of `-- --packed`.

```sh
python authoring/stations.py
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/logistics_check.py
godot --headless --path game -s inspection/check_logistics.gd -- --packed
godot --headless --path game -s inspection/check_logistics_views.gd -- --packed
```

The [static test](../authoring/stations.py) checks 38 placements against triangles and looks for a supporting surface. The [Blender sweep](../authoring/logistics_check.py) samples the mechanisms and 16 transfer paths against the actual meshes. Sampling can miss contacts between steps. The [Godot checks](../game/inspection/check_logistics.gd) cover repeated and out-of-order seeks, cable endpoints, load identity, vehicle mounting, contact queries and release. The [viewer test](../game/inspection/check_logistics_views.gd) accepts `--capture <directory>` on a display and an optional `--ids 1480,1488,1490`.

![Forks entering the brick pallet at the end of the shuttle](gallery/16-brickworks.jpg)
""".splitlines())
    (ROOT / "docs/STATIONS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    verify()
