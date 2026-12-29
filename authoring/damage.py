"""Build and check the cross-reference for the 90 breakage scenes."""

import json
from plan import ROOT, book


def title(record):
    return (
        f"[{record['id']:04} {record['name'].replace('_', ' ')}](../{record['file']})"
    )


def run():
    index = {}
    for path in sorted((ROOT / "game/catalog").glob("*.json")):
        records = json.loads(path.read_text())
        for r in records:
            assert r["id"] not in index
            index[r["id"]] = r
    _, start, count, _ = book("wreckage")
    seen = set()
    gallery = {
        1390: [
            "15-topper.jpg",
            "The wedding cake toppers land in the icing, still upright",
        ],
        1406: ["15-special.jpg", "A beagle sniffs the first pizza to escape its box"],
        1416: ["15-shelf.jpg", "A librarian and a cat inspect the failed shelf"],
        1431: [
            "15-goldfish.jpg",
            "Three survivors swim below the chipped corner of the aquarium",
        ],
        1436: [
            "15-first-prize.jpg",
            "The prize pumpkin splits along a rib beside the blue ribbon",
        ],
        1443: [
            "15-wet-paint.jpg",
            "Three primary colours spill across the workshop floor",
        ],
        1450: [
            "15-cart.jpg",
            "A mechanic investigates the broken axle on the garden cart",
        ],
        1459: [
            "15-hydrant.jpg",
            "Water escapes from the exposed flange of a fire hydrant",
        ],
        1476: [
            "15-hatchling.jpg",
            "The hatchling climbs through the glowing edge of a purple shell",
        ],
    }
    lines = """# Breakage and spills

[Model directory](books/15_wreckage.md) · [Before and after V4](comparison/15_wreckage/README.md) · [Catalog](../game/catalog/15_wreckage.json)

Book 15 has 90 damaged scenes. Each one fits a specific V4 model from the cargo, parts or street books. In the catalog, `replaces` gives the intact ID, `damage` describes the result and `debris` assigns a motion to each pivot. The pictures below are Godot captures.

## Try the swap

Open [wreckage_view.tscn](../game/inspection/wreckage_view.tscn) and press F6. Left and right browse the 90 pairs. Up and down visit the nine scenes with scenery and residents. Space switches between the intact and damaged models. R replays the landing and P pauses. Tab switches between the set and the inspection bench. Drag to orbit, scroll to zoom, press Home to reset the camera and H to hide the caption.

## Place an impact

[DeliveryWreckage](../game/inspection/wreckage.gd) accepts a [DeliveryLibrary](../game/inspection/library.gd) instance. Create the helper with `Wreckage.new(library)`. The caller decides when to hide the intact asset and when to free or reuse the result.

```gdscript
const Wreckage := preload("res://inspection/wreckage.gd")

func land_cake(wrecks: Wreckage, world: Node3D, landing: Transform3D) -> Node3D:
    var wreck := wrecks.spawn(210)  # Intact wedding cake → 1390
    if wreck:
        world.add_child(wreck)
        wreck.global_transform = landing
        wrecks.pose(wreck, 0.0)
    return wreck
```

Use a surface transform for `landing` with +Y along the ground normal and +Z forward. Check the off-centre bounds in `minimum` and `maximum` to leave room for debris beside the vehicle. The tables list total width × depth in metres.

Call `pose(wreck, seconds_since_landing)` every frame. Scrubbing to an earlier time gives the same local transforms. The pieces settle within a second. The fish, spray and hatchling keep moving unless the third argument is `false`. Use `reset(wreck)` to return to the exact GLB pose. A pooled scene can call `bind(node, damaged_id)`. Unpaired assets return zero from `replacement` and null from `spawn`.

Tiny splinters share a mesh. The other pieces follow authored paths with no per-chip physics bodies. The aquarium keeps all three `Goldfish_*` pivots with their tails as children. The bowling case keeps all fourteen `Ball_*` names. The punctured radial still has `Mount_Axle`. Two legacy labels keep their original spelling. `Can4` in 1443 is the loose blue lid of the four-can V4 load. `Arch2` in 1467 now carries the fallen bell.

## Rebuild and check

[The review dispatcher](../authoring/review/wreckage.py) maps each family to a recipe module. [The cutting tools](../authoring/fracture15.py) reconstruct the intact V4 counterpart, select its original shells, preserve artwork UVs and close new cut faces. A change to an intact recipe can change its shell order. Rebuild the associated damage model and inspect both sides before publishing.

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/build.py -- wreckage
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/wreckage_check.py
python authoring/audit.py --only wreckage
python authoring/damage.py
godot --headless --path game -s inspection/check_wreckage.gd
godot --headless --path game -s inspection/check_wreckage_views.gd -- --raw
```

After Godot imports the project, use `-- --packed` for the first Godot check and omit `-- --raw` for the viewer check. The Blender check compares the native meshes, pivots, packed PNGs and runtime bounds. The Godot checks cover swaps, copied scenes, ground contact, time seeking and resetting.""".splitlines()
    gallery_index = iter(gallery.items())
    current = ""
    for i in range(start, start + count):
        r = index[i]
        a = index[r["replaces"]]
        assert a["name"] == r["intact"] and a["id"] not in seen and a["id"] < start
        assert a["book"] in ("parts", "cargo", "street") and r["damage"].strip()
        assert a["revision"] == r["revision"] == 4
        assert set(r["debris"]) == set(r["pivots"])
        seen.add(a["id"])
        for record in (r, a):
            assert (ROOT / record["file"]).is_file(), record
        assert abs(r["minimum"][1]) < 0.0001, (i, r["minimum"])
        for key, prefix, num in ((303, "Goldfish_", 3), (374, "Ball_", 14)):
            if key == a["id"]:
                groups = [
                    {p for p in m["pivots"] if p.startswith(prefix)} for m in (a, r)
                ]
                assert groups[0] == groups[1] and len(groups[0]) == num, groups
        if current != r["family"]:
            current = r["family"]
            example, (photo, caption) = next(gallery_index)
            assert index[example]["family"] == current
            assert (ROOT / "docs/gallery" / photo).is_file()
            lines += [
                "",
                f"## {current.replace('_',' ').title()}",
                "",
                f"![{example} {caption}](gallery/{photo})",
                "",
                "| Intact | After impact | Change | Footprint (m) |",
                "|---|---|---|---:|",
            ]
        w, h, d = r["size"]
        lines.append(f"| {title(a)} | {title(r)} | {r['damage']} | {w:.2f} × {d:.2f} |")
    (ROOT / "docs/DAMAGE.md").write_text("\n".join(lines) + "\n")
    print(
        f"{len(seen)} unique intact/damaged pairs. Verified floors, linked GLBs, 14 balls and 3 fish."
    )


if __name__ == "__main__":
    run()
