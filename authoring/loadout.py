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


def tests(vehicle, loads):
    deck = np.array(vehicle["anchors"]["Deck"])
    pad = np.array(vehicle["deck_m"])
    tri = triangles(ROOT / vehicle["file"]) - deck
    # Reuse corner extents of the fixed triangles while checking many payloads.
    high = tri[tri[:, :, 1].max(1) > 0.004]
    high_lo, high_hi = high.min(1), high.max(1)
    floor = tri[(tri[:, :, 1].max(1) >= -0.006) & (tri[:, :, 1].min(1) <= 0.001)]
    floor_lo, floor_hi = floor.min(1), floor.max(1)
    height = vehicle.get("bay_height_m", vehicle.get("deck_clearance", 999.0))

    def ok(size, offset):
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
        if len(
            hits(
                high[np.all((high_hi > low) & (high_lo < highcorner), 1)],
                low,
                highcorner,
            )
        ):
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
        return True

    result = {}
    for rec in loads:
        w, h, d = rec["size"]
        for offset in (0.0, -0.074, -0.145, 0.102):
            for yaw, size in [(0, (w, h, d)), (90, (d, h, w))]:
                if ok(size, offset):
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
    for i in vehicle_ids:
        combinations = tests(items[i], loads)
        results[i] = combinations
        print(i, items[i]["name"], len(combinations), "loads")
    folder = ROOT / "game/inspection/data"
    folder.mkdir(exist_ok=True, parents=True)
    values = {str(i): {str(k): v for k, v in row.items()} for i, row in results.items()}
    (folder / "fit.json").write_text(json.dumps(values, separators=(",", ":")) + "\n")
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
        "Use [fit.json](../game/inspection/data/fit.json) to drive an asset picker. It maps a carrier ID to load IDs and pairs of values `[yaw_degrees, offset_z_metres]` relative to the deck. Rotate around Godot Y after centering the footprint. Both ID keys are decimal strings without leading zeros. Use [loadout.gd](../game/inspection/loadout.gd) to place the asset at its tested location. A raised dot after the ID means a 90° turn. An asterisk marks a small fore or aft shift.",
        "",
        "The [check](../authoring/loadout.py) allows a 4 mm margin at each edge of the declared footprint. It checks an upright rectangular box around the load against the model’s triangles, looks for support in both halves and allows 4 mm for surface details. This is conservative. Curved shapes sometimes fit even when their boxes would clip. Overhangs, open doors and manually offset loads require separate checks. Test the actual loading path, weight, tie-downs and center of mass for each job.",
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
                f"{i:04}" + ("·" if yaw[0] else "") + ("∗" if yaw[1] else "")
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
