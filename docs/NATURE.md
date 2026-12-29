# Planting a delivery route

![Bluebell leaving the canyon under the sandstone gate](gallery/canyon-in-godot.jpg)

Run [nature_view.tscn](../game/inspection/nature_view.tscn) with F6 in Godot. Select Orchard, Garden, Granite, Canyon, Shelf, Cave, Reeds, Snow, Basalt or Underwater on the root. Travel sets the position on the driving studies. Wind sets the bend on the planting studies. Run again after changing values. These are stationary arrangements of the catalogue models with inspection lighting, background planes and water. The captures here use Godot 4.8 Compatibility.

[All 130 models](books/07_nature.md) · [Before and after](comparison/07_nature/README.md) · [Placement data](../game/catalog/07_nature.json) · [Routes](ROUTES.md) · [Optional distance levels](DISTANCE.md)

## A road through an arch

```gdscript
extends Node3D
const Library := preload("res://inspection/library.gd")
const Nature := preload("res://inspection/nature.gd")

var forest := Nature.new(Library.new())

func _ready() -> void:
    var arch := forest.plant(825, true)
    add_child(arch)
    var lane := forest.seat_road(arch, true)
    forest.routes.pickup(lane, "Main", 6.0, 210)
```

The units are metres. Leave the root on the ground. Many roots and stones extend below it so a small change in slope still looks planted. The shelf and the two big stone arches accept a road as a child. Its height, yaw and centre line come from the catalogue. To extend the road, add a sibling to the lane under the same parent and use `forest.routes.snap(lane, next)`. For a working example see `span` in [nature_view.gd](../game/inspection/nature_view.gd).

| ID | How to place it |
| --- | --- |
| 0771 rose arch | Centre a single vehicle under Passage. Allow 2.82 m across and 3.106 m up. Keep a clear approach for the cake topper. |
| 0822 mountain shelf | Seat road 0626 along the rock ledge. Turn the whole ledge to orient the road. |
| 0823 granite arch | Seat road 0626 through the opening. |
| 0825 canyon gate | Seat road 0630 between the two pillars. |
| 0829 cliff cave | Mouth and Park mark the entrance and a stopping point inside. |
| 0838 hollow trunk | TunnelIn and TunnelOut mark the small passage through the wood. |

![The mountain shelf with its dirt road attached](gallery/shelf-in-godot.jpg)

## Repeating edges and landings

`forest.join(first, next)` sets the transform of the second sibling. For 0820 meadow edge and 0821 alpine corner it aligns the outgoing and incoming tangents. For a hedge, bank, thicket, lavender row, verge, wheat, hay, ruts, gravel, snowbank or icicles, repeat the same ID. The centres of the join markers account for the overlap between neighbouring leaves and blades of grass. See RowStart and RowEnd in the catalogue. Hang 0851 by Eave.

Pass `true` as the second argument to `plant` for a static body, or call `forest.solid(model)` later. Across 82 models the helper makes 788 shapes from trunk segments, rocks, spheres and relief surfaces. It leaves the other 48 decorative models clear. Keep physics instances at native scale. Bark ridges, sprays of leaves, small stones and flowers are visual detail. Check your own vehicle envelope if you add wider cargo or change the road.

Step_01 and following markers give the centre of 32 landing areas on 0806, 0816, 0824, 0826, 0832, 0850, 0852 and 0854. Use `model.find_child("Mount_Step_01", true, false).global_position` for a placed model. For 0794, 0795, 0806, 0828, 0850, 0852, 0854, 0855, 0856 and 0858, call `forest.waterline(model, height)`. Height is relative to the parent. Seat kelp and coral by their Bed anchors on the bottom.

![River stones and flowering lilies at the water surface](gallery/pond-in-godot.jpg)
![A kelp bed with branching coral](gallery/kelp-in-godot.jpg)

## Reusable parts

![Orchard fruit and a lane through the sunflowers](gallery/orchard-in-godot.jpg)

For the apple, pear, lemon and orange trees 0737–0740, dandelion 0785 and snow heap 0853, call `var piece := forest.take(model, basket)` while both nodes are in the tree. This reparents one visible piece and preserves its world transform. Move it into the basket or animate the lift yourself. `forest.restore(model)` returns it to the exact rest pose. Keep both nodes alive for this round trip. The rest of the crop stays on the plant.

Use `forest.roll(model, degrees)` for 0845. The pivot rises and falls with the measured outline of the tumbleweed. Move the root separately along your ground. This is a pose control.

![Snowball pile beside the road and a frozen waterfall](gallery/snow-in-godot.jpg)

## Fields and wind

For a distant orchard or a large patch of grass, draw a group with one MultiMesh per source mesh. The transforms are local to the returned group. Use individual models for anything you want to pick, join or move separately. Keep batches local to a patch for culling.

```gdscript
func plant_row() -> void:
    var positions := []
    for i in 12:
        positions.append(Transform3D(Basis.IDENTITY, Vector3(i * 3.0, 0, 0)))
    var lavender := forest.batch(765, positions, false, true, 17)
    add_child(lavender)
    Nature.wind(lavender, Vector2(0.56, -0.2), 1.7)
```

Arguments after the transforms enable static collision, optional bending, and a seed for variation. The 70 entries with a `foliage` record bend from their authored base to their tip. The horizontal vector sets direction and strength. The last value is phase in radians. Supply phase externally for changing wind. A zero vector straightens the patch. Collision stays at rest. The [wind shader](../game/inspection/breeze.gdshader) and [ground shader](../game/inspection/meadow.gdshader) belong to the Godot examples. The regular GLBs work independently.

![Delivery of the wedding cake through the rose arch](gallery/wedding-in-godot.jpg)

## Checks from the repository root

```sh
blender -b --factory-startup --python-exit-code 1 -P authoring/botany_check.py
godot --headless --path game -s inspection/check_nature.gd
godot --headless --path game --import
godot --headless --path game -s inspection/check_nature.gd -- --packed
godot --rendering-method gl_compatibility --resolution 320x216 --path game -s inspection/check_breeze.gd -- --all
```

The last test needs a display. It compares single plants and batches at rest and after bending using rendered pixels. The geometry check samples the release paths, the rolling contact, relief faces and a loaded pickup under the rock and flower arches. The Godot check includes physics rays at each landing and exercises the assembly helpers.

