# Railways, crossings and moving hazards

[65 models](books/12_hazards.md) · [Before and after](comparison/12_hazards/README.md) · [Catalog](../game/catalog/12_hazards.json) · [Godot controls](../game/inspection/hazards.gd) · [Blender sources](../authoring/blends/12_hazards)

![Bluebell waits with the wedding cake as the Cinder Valley steam train passes](gallery/12-cinder-valley.jpg)

Open [hazards_view.tscn](../game/inspection/hazards_view.tscn) in Godot and press **F6**. The crossing lights flash before the train reaches the road. Watch the last car clear the crossing before the arm lifts.

**Left / Right** switch installations. **Space** pauses. **Comma / period** step back or forward. Drag with the left mouse button to orbit, scroll to zoom and press **R** to reset the camera. **N** switches between day and night. In the inspector, turn off **Demonstrate** and set **Pose** from 0 to 1 to open on a chosen frame. **Solid** adds contact shapes to the machinery.

## The 14 installations

The links open captures from Godot 4.8 Compatibility. The scenes include 62 mechanisms with 122 control tracks, a downed line with blinking lights (1243), and two sculpted road profiles for tyre contact (1238 and 1242). The camera controls, scenery and lighting belong to these inspection scenes.

| View | Models | What to inspect |
|---|---|---|
| [CinderValley](gallery/12-cinder-valley.jpg) | 1205, 1208–1211, 1213, 1215 | Piston rods, coupled freight train, crossing arm and warning lamps |
| [Riverton](gallery/12-riverton.jpg) | 1206, 1207, 1212, 1214 | Express, coaches, siding diesel and handcar |
| [LiftingTime](gallery/12-lifting-time.jpg) | 1219, 1247–1249 | Counterweights, searchlights, net, buoy and a dinghy on its line |
| [Harbour](gallery/12-harbour.jpg) | 1216, 1245, 1246, 1248 | Bascule, canal lock and burst water main |
| [Tides](gallery/12-tides.jpg) | 1217, 1221, 1222, 1248, 1249 | Swing span, flood shutter and retractable posts |
| [Customs](gallery/12-customs.jpg) | 1218, 1220, 1223, 1224 | Checkpoint, turntable, rocking bridge and chain gate |
| [SortingYard](gallery/12-sorting-yard.jpg) | 1225–1229 | Belt, overhead magnet, shear, tipper and press |
| [MillRun](gallery/12-mill-run.jpg) | 1230–1234 | Waterwheel, traveling pipe, mine cage, wash brushes and wrecking ball |
| [Scree](gallery/12-scree.jpg) | 1235–1238, 1240 | Stone, fallen oak, sliding logs, potholes and falling rock |
| [Windfall](gallery/12-windfall.jpg) | 1239, 1241–1244 | Apple spill, rolling bales, ruts, fallen line and dust devil |
| [Floe](gallery/12-floe.jpg) | 1250–1254 | Snow gate, cutter, rolling snowman, cornice and nine ice rafts |
| [Bonbon](gallery/12-bonbon.jpg) | 1255–1259 | Popcorn trajectories, rotating sweep, mallet, bumper and rolling doughnut |
| [PhysicsFair](gallery/12-physics-fair.jpg) | 1260–1264 | Launch pad, magnets, fan, flux ring and tracking mirror |
| [RoadCrew](gallery/12-road-crew.jpg) | 1265–1269 | Milling drum, manhole, flagger, kettle and four hinged trench plates |

To launch one view from the repository root, run the scene directly. Add `--raw` after the separator to load the GLBs without editor imports. Add `--night` for the lighting pass or `--still /absolute/path.png` to save a frame and quit.

```sh
godot --path game res://inspection/hazards_view.tscn -- LiftingTime --pose 0.57
```

## Wire up a delivery route

Attach the following script to a Node3D in a lit level. It opens the road for six seconds, raises the bridge to let boats through and then brings the deck back down. Update moving bodies in physics time before sampling them for suspension.

```gdscript
extends Node3D

const Library := preload("res://inspection/library.gd")
const Hazards := preload("res://inspection/hazards.gd")
var library := Library.new()
var kit := Hazards.new(library)
var bridge: Node3D
var elapsed := 0.0

func _ready() -> void:
    bridge = kit.apparatus(1219, true, true)
    add_child(bridge)

func _physics_process(delta: float) -> void:
    elapsed += delta
    var t := fposmod(elapsed, 15.0)
    var lift := smoothstep(6.0, 8.5, t) - smoothstep(12.5, 15.0, t)
    kit.passage(bridge, 1.0 - lift)
    kit.pose(bridge, "Search0", 25.0 * sin(elapsed))
    kit.pose(bridge, "Search1", -25.0 * sin(elapsed))
```

* `apparatus(id, solid, lit)` loads a fresh instance. The defaults are visual only, with working lamps. For a GLB already in the scene, use `bind(node, id, solid, lit)` once. `record(node)` retrieves its catalog row.
* `passage(model, fraction)` controls the barriers 1215, 1221–1224 and 1250, bridges 1216, 1217 and 1219, and boat lock 1245. A value of 1 clears the path, 0 obstructs it. The lock controls the water channel. Allow lead time for the vehicle and its load to clear the moving parts. Keep the pickup at local X = 1.1995 m for the checked lane through checkpoint 1223.
* `pose(model, key, value)` accepts a name from `row.motion` and a value in degrees or metres. The script clamps travel and applies linked movements. `reset(model)` restores local part transforms. `lights(model, false)` switches the fixtures off.
* `cycle(model, turns, distance_m)` plays the inspection motion. Both inputs are absolute. Advance turns with a clock and supply the signed distance traveled along local +Z for wheeled or rolling models. Omitting distance makes the drive wheel turn with the demonstration clock. Passing 0 keeps it still. Your game moves the root. To override one actuator while a cycle runs, call `pose` or `passage` after `cycle`.
* `couple(lead, next, gap)` aligns the couplers of siblings 1205–1213 on straight, level track. Set gap to 0 for contact. Move the lead vehicle, then call this down the train in order. Use the same signed travel distance for all axle drives. Use track 0690 for a straight section. On curves, position each vehicle along the track and steer its bogies separately.

### Decks, obstacles and effects

For 1216–1220, 1238, 1242, 1254 and 1269, call `kit.sample(model, metres, lateral_x)` after posing. The distance runs from In at +Z towards Out at −Z. The returned transform is local to the model. Its Y axis is the support normal and its Z axis points along the route. Use `model.global_transform * kit.sample(model, metres, lateral_x)` for a world frame. Sample each tyre at its own position on the ruts, potholes and broken ice. Check passage state before entering a raised or rotated span.

With `solid = true`, each moving pivot owns an AnimatableBody3D on layer 1. Look up `hazard_id` and `part` on the collider. Boxes, spheres and cylinders approximate solid contact. The drive surfaces use triangle meshes. Leave terrain openings below trenches, drains and moving platforms. Keep another road surface out from beneath the sampled deck. See [the road crew example](../game/inspection/hazards_view.gd) for a recessed manhole.

The GLBs contain rigid parts and named markers. The companion scripts and catalog supply the movements and contacts. The demonstrations rewind spills and reset loose objects so a designer can replay them. Trigger one-shot events, gameplay impulses, timers and damage in level code. Mist, sparks, smoke and loose popcorn are visual effects. No fluid or cloth simulation is required.

## Reproduce the checks

Run from the repository root. The first pair reads raw GLBs. After an editor import, the second pair uses imported PackedScenes.

```sh
godot --headless --path game -s inspection/check_hazards.gd
godot --headless --path game -s inspection/check_hazard_views.gd -- --raw
godot --headless --path game -s inspection/check_hazards.gd -- --packed
godot --headless --path game -s inspection/check_hazard_views.gd
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/hazards_check.py
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/rail_check.py
```

The Godot tests exercise resets and time seeks, couplers, moving collision shapes, road measurements, passage rays, scene changes and installed machinery contacts. The Blender checks sample rigid-part clearances, steam rod centers, coupling combinations, rail contact, adjacent ice angles and the envelope of pickup 0001 with wedding cake 0210. These are sampled checks. Retest custom loads, timing and placements in their actual levels.

The [recipe table](../authoring/review/hazards.py) maps each ID to the authoring modules. Edit its source recipe to preserve the same named controls across rebuilds.
