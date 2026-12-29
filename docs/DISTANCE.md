# Distant models

![The same scene with standard imports and an extra distance level](gallery/distance.jpg)

The original GLBs remain the source of truth. Godot already generates automatic LODs on import. For a street full of display models, the optional generator produces a second smaller mesh for each rigid part. It preserves the node hierarchy, material slots, vertex colours, normals and UVs. Generate only the set you need. This uses additional storage, memory and scene nodes. Profile on your target hardware.

## Build

Run from the repository root with Node 22 or newer. Keep the build directory outside `game/`. Godot expects the generated models under `game/distance/`.

```sh
npm install --prefix .scratch --no-save --ignore-scripts meshoptimizer@1.3.0
NODE_PATH=.scratch/node_modules node authoring/distance.cjs --only 1,210,303,309,326,334,335
godot --headless --path game -s inspection/check_distance.gd
godot --headless --path game --import
godot --headless --path game -s inspection/check_distance.gd -- --packed
```

Use IDs or book keys from the JSON catalog, such as `--only vehicles,cargo`. Without a filter the tool processes all books. Defaults skip models below 6,000 triangles and request 10.5% of source triangles per large surface, subject to the error bound and a minimum target of 32 triangles. Small surfaces are retained. Tune `--minimum`, `--ratio` and `--tolerance` (default 0.0175) for the scene. The simplifier considers vertex colour and normal changes. Fine ornaments can disappear. The yucca, agave and rabbitbrush use a smaller default error of 0.01 to keep the flowers and pointed leaves. A record’s `distant_error` applies only when `--tolerance` is omitted. Rebuild matching variants whenever the full GLBs change. The generated files are ignored by Git.

## Use in Godot

```gdscript
const Library := preload("res://inspection/library.gd")
const Distance := preload("res://inspection/distance.gd")

func add_display(camera: Camera3D) -> void:
    var db := Library.new()
    var truck := db.instance(1)
    var entry: Dictionary = db.assets[1]
    var pixels := camera.get_viewport().get_visible_rect().size.y
    var switch_at := Distance.meters(entry, pixels, camera.fov)
    Distance.apply(truck, entry, switch_at)
    add_child(truck)
```

Use the same load mode for both models. Supply `false` to both `Library.new` and the fourth parameter of `Distance.apply` for runtime GLB decoding. Include the catalog JSON and any dynamically loaded assets in your export. Use a perspective camera with vertical field of view and assets at native scale for the formula above. Supply your own distance for other camera setups. The 94 px default estimates the longest dimension at the model center. Individual mesh centers govern the actual changeover. The switch is discrete and complementary. Try a smaller pixel target for very thin shapes, visible lettering and high-contrast ornaments.

Attach once at setup. With the Compatibility renderer, the distance copy follows the full mesh’s [colour conversion](COLOUR.md) when you use `DeliveryLibrary.instance`. Each extra mesh inherits the original joint, visibility and active materials. Call `Distance.sync(truck)` after changing material assignments, layers or shadow options. Use `Distance.remove(truck)` to clear the alternate meshes and restore ranges before changing the setup. A missing variant, unmatched mesh path, changed surface count or existing end range skips installation. The return value is the number of paired meshes.

## What the image measures

The upper row uses seven imported scenes with default mesh LOD in Godot 4.8 Compatibility. The lower row uses the same cameras and the additional level. Both rows show 1:1 crops. The counters are `Viewport.RENDER_INFO_PRIMITIVES_IN_FRAME` for the visible pass at a nominal 72 px per longest dimension. The same test at 160 px and 413 px used the original meshes. The headless check covers pairing, surface counts, bounds, switch ranges, material reuse and removal. These measurements do not predict GPU time or account for a whole level.
