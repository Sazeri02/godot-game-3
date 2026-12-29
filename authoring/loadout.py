"""Conservative load checks at real scale. Use a vehicle's deck marker in its default pose.

Broad phase uses the usable deck rectangle. Narrow phase is a separating-axis
test against the full-resolution vehicle triangles. Restrict support to the
rectangle below the load. Do not rely on primitive center origins. Takes a few
seconds on a laptop. No mass, restraints, approach path or handling model.
"""

from stations import catalog, hits
from clearance import triangles
from plan import ROOT
from sheets import friendly
import json, numpy as np
from functools import lru_cache


@lru_cache(maxsize=None)
def bands(path, center, h):
    # Conservative profile. Every triangle contributes *all* of its vertices
    # to each band it touches. This preserves long shells crossing a boundary.
    nodes = triangles(ROOT / path) - center
    lows = nodes.min(axis=1)
    highs = nodes.max(axis=1)
    bounds = np.linspace(0.0, h, 21)
    boxes = []
    for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
        tag = (highs[:, 1] >= a) & (lows[:, 1] <= b)
        if not tag.any():
            continue
        lo = lows[tag].min(0)
        hi = highs[tag].max(0)
        lo[1] = a
        hi[1] = b
        boxes.append((lo, hi))
    return boxes


def tests(vehicle, loads, tops=None):
    deck = np.array(vehicle["anchors"]["Deck"])
    pad = np.array(vehicle["deck_m"])
    tri = triangles(ROOT / vehicle["file"]) - deck
    # Reuse corner extents of the fixed triangles while checking many payloads.
    high = tri[tri[:, :, 1].max(1) > 0.004]
    high_lo, high_hi = high.min(1), high.max(1)
    floor = tri[(tri[:, :, 1].max(1) >= -0.006) & (tri[:, :, 1].min(1) <= 0.001)]
    floor_lo, floor_hi = floor.min(1), floor.max(1)
    height = vehicle.get("bay_height_m", vehicle.get("deck_clearance", 999.0))

    def clash(low, highcorner):
        nearby = high[np.all((high_hi > low) & (high_lo < highcorner), 1)]
        return len(nearby) > 0 and len(hits(nearby, low, highcorner)) > 0

    trim = tri[(tri[:, :, 1].max(1) > 0.00005) & (tri[:, :, 1].max(1) <= 0.00401)]
    trim_lo, trim_hi = trim.min(1), trim.max(1)

    def ok(size, offset, precise=None):
        w, h, d = size
        if (
            w + 0.008 > pad[0]
            or d + 0.008 + 2 * abs(offset) > pad[1]
            or h + 0.008 > height
        ):
            return False
        # 3 mm witness gap allows for ordinary glTF float rounding.
        low = np.array([-w / 2 - 0.003, 0.004, -d / 2 - 0.003])
        highcorner = np.array([w / 2 + 0.003, h + 0.003, d / 2 + 0.003])
        low[2] += offset
        highcorner[2] += offset
        # Low nail heads and straps under the footprint affect where the load
        # actually seats. Keep the tabulated offset for the Godot assembly.
        samples = trim_hi[
            np.all(
                (trim_hi[:, [0, 2]] > low[[0, 2]])
                & (trim_lo[:, [0, 2]] < highcorner[[0, 2]]),
                1,
            )
        ]
        lift = round(max(samples[:, 1], default=0.0), 6)
        highcorner[1] += lift
        if clash(low, highcorner):
            if not precise:
                return False
            r, yaw = precise
            center = (np.array(r["minimum"]) + r["maximum"]) * 0.5
            center[1] = r["minimum"][1]
            rot = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
            rot = np.linalg.matrix_power(rot, yaw // 90)
            for a, b in bands(r["file"], tuple(center), h):
                corners = np.array([rot @ a, rot @ b]) + [0, lift, offset]
                lower = corners.min(0) - 0.003
                lower[1] = max(lower[1], 0.004)
                if clash(lower, corners.max(0) + 0.003):
                    return False
        # Require material at deck height in both fore and aft halves.
        # Racks have widely spaced bolsters, so very short loads may not bridge them.
        for direction in [-1, 1]:
            a, b = sorted([direction * 0.485 * d, direction * 0.035 * d])
            if not len(
                hits(
                    floor[
                        (floor_hi[:, 2] > a + offset) & (floor_lo[:, 2] < b + offset)
                    ],
                    np.array([-w / 2, -0.006, a + offset]),
                    np.array([w / 2, 0.003, b + offset]),
                )
            ):
                return False
        if lift and tops is not None:
            tops[str(rec["id"])] = lift
        return True

    result = {}
    for rec in loads:
        w, h, d = rec["size"]
        preferred = rec.get("presentation_yaw", 0)
        assert preferred in (0, 180)
        for offset in (0.0, -0.074, -0.145, 0.102):
            for yaw, size in [(preferred, (w, h, d)), (90, (d, h, w))]:
                if ok(size, offset):
                    result[rec["id"]] = [yaw, offset]
                    break
            if rec["id"] in result:
                break
        if rec["id"] in result:
            continue
        # Only use a tighter vertical envelope for loads with no whole-box fit.
        # Keep the full footprint margin and test both directions.
        for offset in (0.0, -0.074, -0.145, 0.102):
            for yaw in [preferred, 180 - preferred, 90, 270]:
                size = (w, h, d) if yaw % 180 == 0 else (d, h, w)
                if ok(size, offset, (rec, yaw)):
                    result[rec["id"]] = [yaw, offset]
                    break
            if rec["id"] in result:
                break
    return result


def main():
    items = catalog()
    vehicle_ids = [
        i
        for i in range(1, 96)
        if "deck_m" in items[i] and "Deck" in items[i]["anchors"]
    ]
    loads = [items[i] for i in range(210, 390)]
    results = {}
    levels = {}
    for i in vehicle_ids:
        tops = {}
        combinations = tests(items[i], loads, tops)
        if tops:
            levels[str(i)] = tops
        results[i] = combinations
        print(i, items[i]["name"], len(combinations), "loads")
    folder = ROOT / "game/inspection/data"
    folder.mkdir(exist_ok=True, parents=True)
    values = {str(i): {str(k): v for k, v in row.items()} for i, row in results.items()}
    (folder / "fit.json").write_text(json.dumps(values, separators=(",", ":")) + "\n")
    (folder / "deck_tops.json").write_text(
        json.dumps(levels, separators=(",", ":")) + "\n"
    )
    count = sum(len(q) for q in results.values())
    by_load = {
        r["id"]: [(i, row[r["id"]]) for i, row in results.items() if r["id"] in row]
        for r in loads
    }
    missing = [k for k, row in by_load.items() if not row]
    print(
        "Checked",
        len(vehicle_ids) * len(loads),
        "carrier/load pairs.",
        count,
        "fits.",
        len(missing),
        "exceptions.",
        missing,
    )
    for k in (210, 303):
        print(items[k]["name"], by_load[k])
    lines = [
        "# Cargo fit guide",
        "",
        f"Checked {len(vehicle_ids)} vehicles, beds and trailers against all {len(loads)} loads. The table lists {count:,} combinations that pass at full size in the closed, parked pose.",
        "",
        "Use [fit.json](../game/inspection/data/fit.json) to drive an asset picker. It maps a carrier ID to load IDs and pairs of values `[yaw_degrees, offset_z_metres]` relative to the deck. Rotate around Godot Y after centering the footprint. Add the small Y adjustment for raised fasteners from [deck_tops.json](../game/inspection/data/deck_tops.json), or zero if the pair is missing. The Godot helper already applies it. Both ID keys are decimal strings without leading zeros. Use [loadout.gd](../game/inspection/loadout.gd) to place the asset at its tested location. A raised dot means 90° and a double dot means 270°. The symbol ↻ marks a 180° turn, which faces details like the wedding figures toward a rear camera. An asterisk marks a small fore or aft shift.",
        "",
        "The [check](../authoring/loadout.py) requires 4 mm at the edges of the declared footprint, deck material in both halves and 4 mm for small surface details. It tests a full box against the carrier’s triangles. If that fails it can divide the load into twenty stacked boxes and check each at its own height. On 0021 this clears the rear edge of the roof while keeping the cello stand on the tray. Check the assembled triangles with [deck_check.py](../authoring/deck_check.py). Overhangs, open doors and manually offset loads require separate checks. Test the actual loading path, weight, tie-downs and center of mass for each job.",
        "",
        "## Decks",
        "",
        "| ID | Carrier | Usable width × length | Loads |",
        "|---|---|---|---:|",
    ]
    for i in vehicle_ids:
        r = items[i]
        lines.append(
            f"| {i:04} | [{friendly(r['name'])}](../{r['file']}) | "
            + " × ".join(f"{v:.3f}" for v in r["deck_m"])
            + f" m | {len(results[i])} |"
        )
    lines += [
        "",
        "## Loads",
        "",
        "All numbers on the right are vehicle, bed or trailer IDs. Lowboy 0090 handles unusually large loads.",
        "",
        "| ID | Load | Compatible carriers |",
        "|---|---|---|",
    ]
    for r in loads:
        label = (
            ", ".join(
                f"{i:04}"
                + ({0: "", 90: "·", 180: "↻", 270: "··"}[yaw[0]])
                + ("∗" if yaw[1] else "")
                for i, yaw in by_load[r["id"]]
            )
            or "Check manually"
        )
        lines.append(
            f"| {r['id']:04} | [{friendly(r['name'])}](../{r['file']}) | {label} |"
        )
    (ROOT / "docs/CARGO_FIT.md").write_text("\n".join(lines) + "\n")
    assert (
        210 in results[1]
        and 303 in results[1]
        and all(results.values())
        and not missing
    )


if __name__ == "__main__":
    main()
