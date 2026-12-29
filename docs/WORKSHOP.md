# Buttercup Barn

![The repair layout in Godot 4.8, with the rear wheel on the floor](gallery/godot-bay.jpg)

Open [workshop_view.tscn](../game/inspection/workshop_view.tscn) in Godot 4 after the assets import. Pick **Repair**, **Bench**, **Arrival**, **Dispatch**, **Service**, **Stores**, **Posts** or **High bay** on the scene root and press **F6**. The inspection scene loads the same GLBs as the [catalog](books/04_workshop.md). For the earlier and revised versions side by side, see the [two-angle comparisons](comparison/04_workshop/README.md).

## Place a complete set

[rooms.gd](../game/inspection/rooms.gd) reads [workshop.json](../game/inspection/data/workshop.json). Each placement gives a model ID, a position in metres, yaw, optional roll and the parts to hide or pose. The pickup and other machine loads follow the moving socket named in `follow`. Use `Rooms.item()` to find the whole prop by label. A part inside another prop can have the same name.

```gdscript
const Library := preload("res://inspection/library.gd")
const Rooms := preload("res://inspection/rooms.gd")
const Motion := preload("res://inspection/motion.gd")

func _ready() -> void:
    var models := Library.new()
    var bay := Rooms.new(models).assemble("repair")
    add_child(bay)
    var lift := Rooms.item(bay, "Lift")
    Motion.pose(lift, models.assets[438], "Platform", 0.20)
    Rooms.mark_day(Rooms.item(bay, "Cal"), models.assets[483], 18)
```

| Set | What is included |
| --- | --- |
| `barn` | The parked pickup, workbench, lights, noticeboard, shelves, service trolley and stores. The two sliding doors are open. |
| `repair` | A closed bay, lift, pickup with its right rear wheel removed and the separate wheel on the floor. |
| `wheel_change` and `posts` | The two lifts without surrounding walls. Use these to inspect the underside and pad positions. |
| `high_bay` | An open truck shed with raised trusses and the quarry tipper. |
| `mezzanine` | Landing and stairs. Snap 0398 Top to 0397 Stair. The walking surface is 2.56 m above the floor. |
| `tool_wall` | Fitted vise, pegboard and chest with open drawers. |
| `stores` | Lockers, cabinet, open case, rolled plans and cart. |
| `service` | Loaded engine crane, tire changer with wheel and trolley jack. |
| `dispatch` | Desk, chair, task light, open route book and illustrated job board. |

## Doors, roof and floor

![Timber frame with the roof removed](gallery/barn-frame.jpg)

* 0390 carries both side walls. Hide `WestWall` or `EastWall` before fitting the 3 m replacement panels. The furnished bay uses 0392 behind the tools and 0393 on either side.
* Place 0391 at the barn origin. Hide its `Infill` and snap 0403 Seat to 0391 Skylight to open the lantern. Hide `PitCover` in 0390 or 0402 before inserting 0400 Rim at Pit. The pit extends below the floor. Cut the level terrain to suit.
* Drive `Slide_A` from 0 to 2.455 m to close the pair on 0390. The other leaf follows. Separate door options include 0394 with four hinged panels, driven by `Leaf_0` down to −86°, and 0401 with rising and turning slats, driven by `Slats` up to 3.6 m.
* The straight passage through the open frame clears 0001–0021 and 0024 with 60 mm each side and 50 mm above. The pickup carrying 0210 is 2.897 m high. Check overhang on new loads and turns separately. Use the raised shed for 0022 and 0023.

![The raised bay fitted to a quarry truck](gallery/quarry-bay.jpg)

## Service equipment

![The same pickup and lift rendered inside the timber frame in Blender](gallery/day-shift.jpg)

![Wheeled crane cradling the motor, wheel changer and shop jack](gallery/service.jpg)

Both lifts use `Mount_VehicleSeat` for the **0001** root. The pad clearances on that chassis are about 0.18 mm. Other chassis need their own pad checks. Pose the indicated driver using [motion.gd](../game/inspection/motion.gd). It applies distances relative to rest in metres and rotations in degrees.

* **0437** uses `Carriage`. For drive-through, lower to ground contact, detach the pickup and leave it standing on its tires. Continue to −0.774 m, retract the four `Reach_*` joints to −0.258 m, then open each `Arm_*` to the signed 63° end of its range. Reverse the steps to capture the truck. In the supplied `posts` layout call `Rooms.new(models).park_arms(bay, fraction)` with a fraction between 0 and 1 to preview the full sequence from normal height. This places the truck on the floor and detaches it at tire contact. The nested slides follow automatically. Do not carry the pickup below floor height.
* **0438** uses `Platform` from −0.441 to 0.390 m. The axle and four rigid links track its height.
* **0439** holds 0057 at `Mount_Engine`. Driving `Boom` extends the ram and keeps the sling level.
* **0441** seats 0025 Axle at WheelSeat, rolled +90° about Godot Z. The wheel follows `Turntable`. The bead tool and three pedals are independent.
* Snap 0472 Seat to 0469 Fan before rotating `Blades` on the radiator.

![Vise, hand tools, drawer interiors and enamelled steel chest](gallery/workbench.jpg)

On 0405 fit 0406 Seat to Tools and 0420 Seat to Vise with a −90° turn relative to the bench. The vise jaw turns its lead screw. The adjustable wrench, pipe wrench and C-clamp have their own driven screws. The [storage study](gallery/workshop-storage.jpg) shows the raised case lid, sliding drawers and locker interiors.

## Bringing the room to life

![The cards, job list and route ledger](gallery/dispatch-wall.jpg)

* Install 0445–0450 with [lamps.gd](../game/inspection/lamps.gd). Pass the instance, catalog record and an on/off flag. Both the beam and the emissive surface switch on that instance. The desk light follows its moving shade. Disable lights on distant copies if needed.
* On 0459, use `Rooms.new(models).card(board, "Bear")` to swap the bear illustration for the separate close-up card. Pass `false` as the third argument to restore it. When placing 0460–0463 manually, hide the matching card and align Back to its slot with the roll specified in `illustrations`. The markers are Goldfish, Bear, Magnet and List. Each line on the loose checklist has an independent tick.
* On 0478, drive `Minute` to move `Hour` at one twelfth the rate. On 0483, call `Rooms.mark_day()` with a June date from 1 to 30.

## Repeat the checks

The assembly files are visual references. Moving meshes follow the supplied transforms. They have no force simulation, safety interlocks or mechanical load limits. The contact tests check sampled poses against exported surfaces. They do not simulate impacts.

```sh
python authoring/interiors.py
godot --headless --path game --import
godot --headless --path game -s inspection/check_rooms.gd -- --packed
godot --headless --path game -s inspection/check_motion.gd -- --packed
blender -b --factory-startup --python-exit-code 1 -P authoring/barn_check.py --
blender -b --factory-startup --python-exit-code 1 -P authoring/service_check.py --
blender -b --factory-startup --python-exit-code 1 -P authoring/room_check.py --
blender -b --factory-startup --python-exit-code 1 -P authoring/room_check.py -- --arrival
blender -b --factory-startup --python-exit-code 1 -P authoring/room_check.py -- --parts
blender -b --factory-startup --python-exit-code 1 -P authoring/tambours.py --
```

To reproduce the Blender interior study, run the following from the repository root.

```sh
blender -b --factory-startup -P authoring/rooms.py -- --set repair --eye -4.379 -4.071 1.966 --focus .16 -.071 1.303 --lens 24.52 --ratio .652 --size 1350 --samples 32 --out repair.png
```
