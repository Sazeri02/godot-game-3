# The prize shelf

[All 65 models](books/14_keepsakes.md) · [Before and after](comparison/14_keepsakes/README.md) · [Blender packs](../authoring/blends/14_keepsakes) · [Catalogue](../game/catalog/14_keepsakes.json) · [Godot helper](../game/inspection/keepsakes.gd)

![The ten awards on the mechanic’s workbench](gallery/14-prizes.jpg)

Open [keepsakes_view.tscn](../game/inspection/keepsakes_view.tscn) in Godot 4.8 and press **F6**. **←** and **→** step through the 65 prizes. Press **Tab** to move between the room and a close view. Press **Space** to freeze the pose. Scroll to zoom, drag to turn the camera outside the cab and press **R** to reset the view. The root inspector lets you select a starting model and cab. The pictures in this guide are captures of the imported scenes in Godot’s Compatibility renderer.

```sh
godot --path game res://inspection/keepsakes_view.tscn -- 1335
godot --path game res://inspection/keepsakes_view.tscn -- 1370 --detail
godot --path game res://inspection/keepsakes_view.tscn -- 1389 --detail --still
```

## Choosing a spot

The catalogue uses metres, Y up and +Z toward the viewer. The `display` field tells you where to put each piece. `display_socket` names the point that meets the surface. In the GLB, the matching node starts with `Mount_`.

| Location | IDs | Socket | Measure from |
| --- | --- | --- | --- |
| Shelf or worktop | 1325–1340, 1342–1348, 1360–1369, 1388 | Base | Bottom of the feet or plinth |
| Wall | 1341, 1349–1359 | Hook | Rear face of the hanger |
| Dashboard | 1370–1372, 1377–1379 | Pad | Bottom of the pad |
| Vent | 1373 | Clip | Back of the clip |
| Rear-view mirror | 1374–1376 | Cord | Top of the eyelet |
| Floor | 1380–1387, 1389 | Base | Ground contact |

Use `row.minimum` and `row.maximum` to leave enough room for asymmetrical parts. Allow space around moving parts, too. The outer planet on 1348 sweeps a circle about the mast. The race rocker on 1381 travels along its runners. The two goldfish on 1389 move behind the glass. The lens on 1388 has a separate `Mount_Beam` pointing along local +X.

![The windmill, valley bell, ship model and the other district keepsakes](gallery/14-districts.jpg)

Each district has a pair of souvenirs. Check the `region` field on 1335–1348 and the `theme` on 1325–1334. The chalet clock belongs with the Frostpeak souvenirs and hangs on the wall. The cloud projector belongs to the lounge and sits on a worktop.

[Dispatch map](gallery/14-map.jpg) · [Desktop mechanisms](gallery/14-desks.jpg) · [The sleeping bear](gallery/14-sleep.jpg)

## Mounting and motion

Pass a transform in the parent’s local coordinates to `place`. The helper puts the named socket at that point and attaches the prize to the parent. If you need an unattached model, call `spawn(id)` instead.

```gdscript
extends Node3D

const Library := preload("res://inspection/library.gd")
const Keepsakes := preload("res://inspection/keepsakes.gd")

var db := Library.new()
var prizes := Keepsakes.new(db)
var clock: Node3D
var bear: Node3D
var seconds := 0.0

func _ready() -> void:
    var bench := db.instance(405)
    add_child(bench)
    var top := Library.vector(db.assets[405].anchors.Tools)
    top.z = 0.0
    prizes.place(bench, 1326, Transform3D(Basis.IDENTITY, top))
    var wall := db.instance(392)
    add_child(wall)
    wall.position.z = -0.63
    clock = prizes.place(wall, 1341, Transform3D(Basis.IDENTITY, Vector3(0, 2.3, 0.182)))
    var truck := db.instance(1)
    add_child(truck)
    truck.position.x = 4.2
    bear = prizes.fit_cab(truck, 1, 1370)

func _process(delta: float) -> void:
    seconds += delta
    prizes.animate(clock, seconds)
    prizes.animate(bear, seconds, sin(1.2 * seconds) * 0.5)
```

![Inside Bluebell with the bear, vent peas and mirror charm](gallery/14-dashboard.jpg)

`fit_cab` knows the cab used by Bluebell (0001), the orchard truck (0004), the long flatbed (0006) and the bog monster (0007). Use at most one Pad, one Clip and one Cord at a time. An incompatible cab or prize returns `null`. The optional third argument to `animate` is a signed road response from −1 to +1. Mirror charms swing around the eyelet. The dashboard compass, bear, penguin, ferry and flower have individual reactions.

| Detail | How to drive it |
| --- | --- |
| A single joint | Pass its catalogue name and a value in degrees or metres to `pose(model, name, value)`. |
| Race rocker, 1381 | Call `rock(model, degrees)` with an angle between −12 and +12. The feet roll by the arc travelled. |
| Parcel Jackpot, 1382 | Call `jackpot(model, elapsed, Vector3i(0, 0, 0))` continuously from 0 to 3 seconds. Each integer from 0 through 5 selects a panel on the matching reel. |
| Return to rest | Call `reset(model)`. The fitted socket stays in place. |

Use either the automatic sampler or your own controls on each frame. `animate` reads absolute seconds and sets every joint it controls. You can pause time or sample a frame again without accumulating offsets.

[Bobble bear](gallery/14-bear.jpg) · [Copper fox](gallery/14-fox.jpg) · [Lounge](gallery/14-lounge.jpg) · [Record player](gallery/14-vinyl.jpg)

![Coin machines in the garage](gallery/14-arcade.jpg)

![Goldfish under the coffee table](gallery/14-reef.jpg)

## Editing and checks

The [review recipe](../authoring/review/keepsakes.py) draws in millimetres and exports in metres. The six design files cover [awards](../authoring/awards14.py), [souvenirs](../authoring/souvenirs14.py), [wall pieces](../authoring/decals14.py), [desktop models](../authoring/mantel14.py), [cab accessories](../authoring/dash14.py) and [lounge furniture](../authoring/lounge14.py). [Shared shapes and artwork](../authoring/craft14.py) and the [revision records](revisions/14_keepsakes.jsonl) accompany them.

Run the geometry check from the repository root. The optional `--shells` pass looks for loose parts in the source. The floating wax in the lamp and the swimming fish have explicit exceptions. The Godot tests cover all 68 joints, socket placement, deterministic motion, reset, all 40 cab combinations and every camera setup.

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/keepsake_check.py -- --shells
godot --headless --path game -s inspection/check_keepsakes.gd
godot --headless --path game -s inspection/check_keepsakes.gd -- --packed
godot --headless --path game -s inspection/check_keepsake_views.gd
godot --headless --path game -s inspection/check_keepsake_views.gd -- --raw
```

Use a graphical session and an existing destination folder to capture the same angles with labels hidden.

```sh
godot --path game -s inspection/check_keepsake_views.gd -- --capture /tmp --ids 1326,1335,1370,1385,1389
```
