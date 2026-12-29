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
        rows.append(
            f"| {start:04}–{start+n-1:04} | [{label}]({guide}) | {len(data)} | {revised} | [GLB](game/art/{prefix}) · [Blender](authoring/blends/{prefix}) · [Index](game/catalog/{prefix}.json) |"
        )
    table = "\n".join(rows)
    readme = f"""# Don't Drop It! · 3D model library

**{total:,} individual models** across **{len(rows)} collections**. Each entry has a Godot-ready GLB, an editable Blender collection and a reproducible source recipe. The source library contains {len(files)} grouped Blender files. This repository contains the art and inspection tools for a stylized cargo delivery game.

![Player vehicle selection](docs/sheets/01_vehicles/01.jpg)

## Find an asset

Open a category to browse rendered plates with links to each model. **{reviewed:,} of {total:,}** have completed a second art and fit review after the initial release. The four-digit ID stays the same in Blender, the directory, the JSON metadata and the revision records.

| IDs | Visual catalog | Models | Reviewed | Files |
|---|---|---:|---:|---|
{table}

## Get started

* **Godot** — Open [game/project.godot](game/project.godot) in Godot 4. Wait for the initial import. Drag a GLB from `res://art` into a scene. For a single model in another project, copy just its GLB. Colors are embedded.
* **Blender** — Open a source file with Blender 4.3.2 or newer. Use the named collection for the asset. Set the collection's root empty location to zero after appending to remove the display spacing. The bundled mesh objects have material nodes for their **Pigment** color attribute.
* **Scale** — One unit is one metre. In Godot Y is up and a vehicle's nose aims along +Z. The pickup's `Mount_Deck` is at the load surface. Search recursively for mounts and hinges to avoid dependence on importer wrapper nodes.
* **Status** — Models are visual assets. Pivot nodes and attachment markers are provided where applicable. Physics tuning, collision design, character skinning, gameplay, vehicle control and animation clips belong to downstream integration.

## Assembly notes

* [Fit and pose the player vehicles](docs/VEHICLES.md)
* [Look up compatible cargo and deck sizes](docs/CARGO_FIT.md)
* [Fit clothing to the cast](docs/CHARACTERS.md)
* [Pose machinery and bridge spans](docs/MOVING_PARTS.md)
* [Match intact and broken props](docs/DAMAGE.md)
* [Place trucks and cargo at stations](docs/STATIONS.md)

## For artists and future agents

Read [the production guide](authoring/README.md) before changing an asset. Review each model’s [revision record](docs/revisions). Each model has an initial build and three refinement passes. Models marked as reviewed also have a V4 entry describing the later changes in shape, material or assembly. The ledger retains hashes and triangle counts for each step. Only final GLBs are distributed in the game project.

The library contains {count:,} triangles in aggregate. Stream only the assets used in a scene. Use Godot's mesh LOD and instancing for repeated world props.
"""
    (ROOT / "README.md").write_text(readme)


if __name__ == "__main__":
    update()
