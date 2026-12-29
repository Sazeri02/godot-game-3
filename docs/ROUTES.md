# Building routes

[105 models](books/06_routes.md) · [Before and after](comparison/06_routes/README.md) · [Catalog data](../game/catalog/06_routes.json) · [Godot helper](../game/inspection/routes.gd)

![A loaded pickup at Sunburst Bridge](gallery/sunburst.jpg)

Open [route_view.tscn](../game/inspection/route_view.tscn) after importing the GLBs. Select the root, choose a **View** and a **Travel** value, then press **F6**. The ten static setups include the wedding delivery, a covered bridge, a roundabout, a level crossing, Riverton station, the Lark, an underpass, a towable sign, the ferry ramp and a railway signal.

## Connect a bend

The following script works on a Node3D in this project. Both road sections are siblings. Setting the second argument of `segment` to true builds a separate driving surface.

```gdscript
extends Node3D

var library := DeliveryLibrary.new()
var routes := DeliveryRoutes.new(library)

func _ready() -> void:
    var bend := routes.segment(632, true)
    var lane := routes.segment(626, true)
    add_child(bend)
    add_child(lane)
    if routes.snap(bend, lane):
        routes.pickup(bend, "Main", 6.4, 210, 0.0, true)
```

![Cake delivery on gravel](gallery/road-bend.jpg)

* Godot uses metres, Y up. The nose of an unposed vehicle faces +Z. A straight road runs from +Z to −Z. Use the connectors to position each segment, particularly at bridges where the origin is above the base of the piers.
* Each `links` entry specifies a mode, width and **inward** tangent. A marker like `Mount_OutAxis` sits 0.625 m inside the asset from `Mount_Out`. `snap` opposes the two tangents and coincides their origins at full scale. Either add both segments to the same parent first or leave both detached. The first segment must be upright. A mismatched road width needs explicit permission to leave a step. Lay a transition or shoulder there.
* Use the names in the catalog. The divided highway has separate left and right lanes. The service underpass has `UpperIn` and `UpperOut`. A junction may have `Turn`, `Exit` or numbered arms. The grade crossing's `In` and `Out` continue the railway. `RoadIn` and `RoadOut` cross it.
* Six locations cannot be used as ordinary joins. These are the buffer stop exit, two jump lips, the submerged boat launch exit and the two internal hinges of the ferry. A raised deck or moving connector must be returned to its rest pose for joining.

## Place a vehicle

The 85 road and rail assets have 121 named paths in `courses`. Each station in a path's `strip` contains the two edge positions in local Godot coordinates. The centerline can turn, bank and climb. The strip records surface type separately from geometry. Respect `one_way`, `single`, `launch`, `stopped`, `limit` and missing endpoints when choosing a path.

```gdscript
var path: Dictionary = routes.record(bend).courses.Main
var middle := DeliveryRoutes.length(path) * 0.5
var frame := routes.sample(bend, "Main", middle, 0.0)
var van := library.instance(4)
bend.add_child(van)
van.transform = frame
```

`sample` takes distance in metres along the centerline. A positive offset moves toward the second edge. Its local +Z points along the path. Use `pickup` to span both Bluebell axles on crests. For a marked bay, `routes.park(model, "Slot_0", 210)` chooses the verified vehicle and mounts the cargo. Omitting the cargo gives an empty vehicle. Route 0668 has a longer `Stop` for bus 1166.

## What collides

The optional static body covers driveable road surfaces and selected barriers. Junctions use a single triangulated apron across overlapping turn paths. Gaps remain open at the inspection trench, fallen road and washout. Walking plates cross only the sides of the inspection trench. The railway uses its own track path, with a road collider only at the grade crossing. The two lanes on 0646 leave an open median. Standalone barriers use box sections, with separate pieces above the two openings in 0712.

Deck plates, floating units, the gate, the crash cushion and crossing arms use independent shapes. Call `routes.pose` to update an inspection pose together with its shape. The helper is for scene layout and static poses. For real-time movement choose physics bodies appropriate to the controller and update them on physics ticks. Provide separate scenery and overhead blockers where required. Surface strips intentionally smooth over bolts, reflector studs, stones, narrow board joints and warning ribs. No tire grip or suspension settings are implied.

## River ferry

![The Lark with four vehicles, ramp and cargo](gallery/lark.jpg)

```gdscript
var ferry := routes.segment(718, true)
var ramp := routes.segment(717, true)
add_child(ferry)
add_child(ramp)
if routes.snap(ferry, ramp, "Handoff_1", "Out"):
    for key in routes.record(ferry).laybys:
        routes.park(ferry, key, 210 if key == "Car_0" else 0)
    routes.pose(ferry, "Apron_0", -84.0)
```

Use the outer `Handoff_0` and `Handoff_1` points with the ferry flat, and the ramp's `Out` to meet either one. Keep the docked apron down. The ramp's `In` meets the shore. Its two cylinders follow **Ramp** from −4° to 22°. The ramp and ferry each include a `waterline` relative to the root. They align in this joined setup. For the separate floating pontoon, roll each `Float_0` through `Float_3` independently by at most 3°.

## Rail, signals and roadworks

| Riverton in Blender | Riverton in Godot |
|---|---|
| ![Tram at Riverton platform](gallery/riverton.jpg) | ![In-engine view of the platform](gallery/riverton-godot.jpg) |

* The wheel lines are 1.447 m apart, measured center to center. The reference rail head is Y = 0. Place the unposed tram 0336 on straight track at Y = 0.0004 m. The turnout has `Main` and `Diverge` paths. On the buffer stop respect the 7.465 m limit and leave room for the leading overhang. Articulate long wheelsets to the track on bends.
* On 0694, `routes.pose(crossing, "Boom_E", 83.0)` closes both arms. On 0696, `routes.aspect(signal, "Up", "Caution")` changes one head. The other choices are `Go`, `Halt` and the opposite direction `Down`. The station and tunnels have filament sockets. Pass false as the third argument of `segment` for unlit fixtures.
* The towable board 0729 fits the pickup's ball hitch. Use `DeliveryWorkshop.new(library).couple(truck, 1, 729, 22.0)` to attach it, then `LibraryMotion.pose(board, library.assets[729], "Arrow", 180.0)` to reverse the arrow.

## Recheck after a change

Run from the repository root. Blender checks the exported geometry itself. The road test measures clearance against the pickup body and load, excluding its tires. The railway test examines treads, axle paths and carriage envelopes separately. The Godot test checks actual connector markers, placement, lamps, switches and physics queries, including the moving deck poses.

```sh
for test in road_check rail_check route_motion freight_check crossfit
do
    blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/$test.py -- || exit 1
done
godot4.8 --headless --path game -s inspection/check_routes.gd
godot4.8 --headless --path game --import
godot4.8 --headless --path game -s inspection/check_routes.gd -- --packed
```

