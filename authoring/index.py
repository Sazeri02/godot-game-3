"""Refresh the top-level guide from the completed asset books."""

from plan import ROOT, BOOKS, book
import json


def update():
    rows = []
    total = 0
    files = set()
    count = 0
    reviewed = 0
    for key, n, label in BOOKS:
        prefix, start, _, _ = book(key)
        guide = f"docs/books/{prefix}.md"
        if not (ROOT / guide).exists():
            continue
        data = json.loads((ROOT / "game/catalog" / f"{prefix}.json").read_text())
        files.update(r["source"] for r in data)
        total += len(data)
        revised = sum(r.get("revision") == 4 for r in data)
        reviewed += revised
        count += sum(r["triangles"] for r in data)
        pair = f"[{revised}](docs/comparison/{prefix}/README.md)" if revised else "0"
        rows.append(
            f"| {start:04}–{start+n-1:04} | [{label}]({guide}) | {len(data)} | {pair} | [GLB](game/art/{prefix}) · [Blender](authoring/blends/{prefix}) · [Index](game/catalog/{prefix}.json) |"
        )
    table = "\n".join(rows)
    readme = f"""# Don't Drop It!

Drive a wedding cake up a mountain in a pickup truck. Keep the couple on top, beat the clock and try to collect the stamps along the way. Then take a sleeping bear through a forest or drive a giant magnet down a busy street.

**[Download for Windows x64](https://codeload.github.com/Sazeri02/godot-game-3/zip/refs/heads/windows-playtest)** · [Watch 55 seconds of gameplay](https://raw.githubusercontent.com/Sazeri02/godot-game-3/main/docs/play/Dont-Drop-It-Gameplay.mp4) · [Controls and play guide](docs/PLAY.md) · [Build and test](docs/DEVELOPMENT.md)

[![The wedding cake delivery in Godot](docs/play/cake.jpg)](https://raw.githubusercontent.com/Sazeri02/godot-game-3/main/docs/play/Dont-Drop-It-Gameplay.mp4)

## Play the game

**Windows** — Choose **Extract All** on the [playtest ZIP](https://codeload.github.com/Sazeri02/godot-game-3/zip/refs/heads/windows-playtest). Open the extracted folder. Run **Assemble.cmd** once, wait for **Ready**, then open **DontDropIt.exe**. Keep the PCK beside it. The [download branch](https://github.com/Sazeri02/godot-game-3/tree/windows-playtest) contains the unsigned build, a plain-text Windows command file to join the pieces and checksums for the two game files. No extra software is needed.

**Godot 4.8** — Import [game/project.godot](game/project.godot) from this branch. Wait for the import to finish and press **F5**. The editor runs the game directly. [Export instructions](docs/DEVELOPMENT.md#package-a-desktop-build) cover Linux, Windows and macOS.

Press **Enter** twice to start your first job. Drive with **WASD** or the **arrow keys**. Tap **Space** to steady the load. In the garage, choose **Job board** to see the story deliveries or **Freight board** to try any cargo immediately.

| | |
|:---:|:---:|
| ![Buying springs for the Bluebell](docs/play/lift.jpg) | ![A bear rides through the woods](docs/play/bear.jpg) |
| Fit parts and tune the suspension | Bring Maple home without waking her |
| ![Driving the aquarium through Port Limone](docs/play/docks.jpg) | ![A horseshoe magnet collects metal](docs/play/magnet.jpg) |
| Keep water in the aquarium | Collect tools and dodge heavy scrap |

- **56 campaign jobs** in seven districts, from Buttercup Valley to Rocket Ridge.
- **187 freight jobs** with live animals, fragile glass, heavy machinery and more.
- **24 vehicles and a custom chassis**, with trailers, suspension, restraints, paint and accessories.
- **65 keepsakes**, an 18-subject photo safari, a postcard album and the full model gallery.
- **10 original music tracks** and 121 effects and ambience cues. See the [audio guide](docs/AUDIO.md).

## 3D model library

**{total:,} individual models** across **{len(rows)} collections**. Each entry has a Godot-ready GLB, an editable Blender collection and a reproducible source recipe. The source library contains {len(files)} grouped Blender files.

[Vehicle builds](docs/GARAGE.md) · [Workshop scenes](docs/WORKSHOP.md) · [Buildings](docs/BUILDINGS.md) · [Roads and railways](docs/ROUTES.md) · [Nature](docs/NATURE.md) · [Street props](docs/STREET.md) · [Wildlife](docs/ANIMALS.md) · [Residents](docs/CHARACTERS.md) · [Traffic](docs/TRAFFIC.md) · [Machinery](docs/HAZARDS.md) · [Landmarks](docs/LANDMARKS.md) · [Keepsakes](docs/KEEPSAKES.md) · [Damage](docs/DAMAGE.md) · [Stations](docs/STATIONS.md) · [Sound and music](docs/AUDIO.md) · [Delivery gallery](docs/CARGO.md) · [Fit by carrier](docs/CARGO_FIT.md) · [Distance meshes](docs/DISTANCE.md) · [Blender workflow](authoring/README.md)

## Find an asset

Open a category for renders and file links. Select a number under **Reviewed** to compare the original and revised models from two angles. **{reviewed:,} of {total:,}** have completed a second art and fit review after the initial release. The four-digit ID stays the same in Blender, the directory, the JSON metadata and the revision records.

| IDs | Visual catalog | Models | Reviewed | Files |
|---|---|---:|---:|---|
{table}

## Use the models

* **Godot** — Open [game/project.godot](game/project.godot) in Godot 4.8. Wait for the initial import. Drag a GLB from `res://art` into a scene. For a single model in another project, copy just its GLB. Colors are embedded. In the Compatibility renderer use [the library loader](game/inspection/library.gd) for [correct vertex colors](docs/COLOUR.md).
* **Blender** — Open a source file with Blender 4.3.2 or newer. Use the named collection for the asset. Set the collection's root empty location to zero after appending to remove the display spacing. The bundled mesh objects have material nodes for their **Pigment** color attribute.
* **Scale** — One unit is one metre. In Godot Y is up and a vehicle's nose aims along +Z. The pickup's `Mount_Deck` is at the load surface. Search recursively for mounts and hinges to avoid dependence on importer wrapper nodes.
* **Status** — The inspection tools provide moving parts, assembly markers and optional road, barrier and terrain collision shapes. Residents walk and gesture, wildlife moves and the courier can steer all 24 vehicles. Working traffic, moving bridges and receiving docks have their own test scenes.

## Assembly notes

* [Fit and pose the player vehicles](docs/VEHICLES.md)
* [Assemble a truck or install accessories](docs/GARAGE.md)
* [Fit the workshop, service lifts and lighting](docs/WORKSHOP.md)
* [Place the building kit, test doors and stage deliveries](docs/BUILDINGS.md)
* [Connect roads and rails, stage crossings and pose the ferry](docs/ROUTES.md)
* [Grow the orchard and align roads, waterlines and rock shelves](docs/NATURE.md)
* [Stage the market, farm, docks, campsites and wedding](docs/STREET.md)
* [Pose wildlife, lift animal cargo and populate the aquarium](docs/ANIMALS.md)
* [Check wheel swaps against actual fender clearance](docs/WHEEL_FIT.md)
* [Pose the 180 deliveries and view complete assemblies](docs/CARGO.md)
* [Look up compatible cargo and deck sizes](docs/CARGO_FIT.md)
* [Pose residents, fit clothing and seat the driver](docs/CHARACTERS.md)
* [Drive the traffic fleet and operate its equipment](docs/TRAFFIC.md)
* [Install crossings, moving spans and obstacles](docs/HAZARDS.md)
* [Stage arrivals and transfer freight to landmarks](docs/LANDMARKS.md)
* [Install cab ornaments, place awards and operate arcade machines](docs/KEEPSAKES.md)
* [Match intact and broken props](docs/DAMAGE.md)
* [Place trucks and cargo at stations](docs/STATIONS.md)

## For artists and future agents

Read [the production guide](authoring/README.md) before changing an asset. Review each model’s [revision record](docs/revisions). Each model has an initial build and three refinement passes. Each model also has a V4 entry describing the later changes in shape, material or assembly. The ledger retains hashes and triangle counts for each step. Only final GLBs are distributed in the game project.

The library contains {count:,} triangles in aggregate. Stream only the assets used in a scene. Use Godot's mesh LOD and instancing for repeated world props. See [distance meshes](docs/DISTANCE.md) for a lighter second set that keeps the part hierarchy.
"""
    (ROOT / "README.md").write_text(readme)


if __name__ == "__main__":
    update()
