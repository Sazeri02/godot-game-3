# Player vehicles

[Models and dimensions](books/01_vehicles.md) · [Revision comparisons](comparison/01_vehicles/README.md) · [Cargo fit guide](CARGO_FIT.md) · [Vehicle records](../game/catalog/01_vehicles.json)

Each GLB is a visual assembly. In Godot, +Z is the nose and +Y is up. Find named nodes below the instance root. Use the named pivots for an initial pose and keep the visual assembly under a separate physics root when integrating it into a game. For multiple copies of the same vehicle, look up nodes within each instance.

## Changing a wheel

Hide a wheel such as `Wheel_R2` on 0001 and leave its parent visible. The brake drum, six wheel studs, leaf springs and mudguard belong to the truck. The axle and the `Mount_Axle_R2` marker stay put. For a replacement, use the offsets and radii in the [wheel fit guide](WHEEL_FIT.md).

![Bluebell raised for service with the right rear wheel removed](gallery/wheel-change.jpg)

## Put the cake on the pickup

This example works from a Node3D after importing the project. `mount` accepts an unattached load and returns false if the catalog has no tested fit. It places the asset under the correct marker so it follows the vehicle. Use the same function with IDs 1 and 303 for the aquarium.

```gdscript
const Assets := preload("res://inspection/library.gd")
const Fit := preload("res://inspection/loadout.gd")
const Pose := preload("res://inspection/motion.gd")

func place_display() -> void:
    var library := Assets.new()
    var pickup := library.instance(1)
    var cake := library.instance(210)
    add_child(pickup)
    if not Fit.new().mount(pickup, 1, cake, library.assets[210]):
        cake.free()
        return
    Pose.pose(pickup, library.assets[1], "Tailgate", -65.0)
```

For the sleeping bear, parent 1021 to the pickup's `Mount_Deck` and rotate it 180 degrees around Y. This places the face toward the tailgate. The bear’s paws and head overhang the bed at shoulder height. The bear has its own mesh check because a rectangular box is a poor fit for this posture.

## Moving equipment

The [pose helper](../game/inspection/motion.gd) reads the motion ranges from each record. Use degrees for rotations and metres for slides. Call `Pose.reset(vehicle)` to restore the authored pose. A null rotation range means the part can spin continuously. The suggested ranges do not incorporate contact with other objects.

| Vehicle | Use |
|---|---|
| 0001–0007 | The wheels spin about local X. The front wheel of 0002 follows its steering yoke. Use the twin door pivots on 0005 and the two underfloor skids on 0006. |
| 0008 | The front tires use `Steer_L` and `Steer_R` as rolling pivots. Use the three `Mount_Implement` points or the drawbar to align an implement. |
| 0009 | Load the covered deck beneath the canopy with the gate open. |
| 0010–0011 | `Crane_Slew` rotates the base, `Crane_Boom` raises the arm and `Crane_Hook` changes the line length. Attach a suspended prop to `Mount_Crane_Lift`. The helper keeps the hook upright. The wrecker also has a tow cradle. The mobile crane has an extension and four individual outriggers. Raise the feet for travel. |
| 0012–0014 | Use the logging rig's top eyes to align straps. The sleeper has `Mount_FifthWheel` for a trailer. The freezer has two door pivots, handles on the leaves and a pair of condenser fans. |
| 0015–0019 | The amphibian's two screws spin inside the guards. The snowcat's blade raises independently. The buggy and steamer have rear gates. Use the electric van's `RollerDoor` with the pose helper to roll the ten slats into the headliner. |
| 0020 | `Mount_Pallet` is the top surface of the tines. `Mount_PalletRoot` is the lower origin of a loaded pallet. All 35 cargo skids and eight containers marked `fork_shoes` have been checked with 0020 and 0098. Attach to the second marker, then set `Lift` between 0 and 1.398 m. |
| 0021–0024 | The cart has an open rack with limited headroom. Use 0235 or 0346 with the tested yaw and setback. Lower the transporter's `Ramp_L` and `Ramp_R` to −110° before loading. Center an unscaled pickup on its deck for display. Parent cargo to the tipper's moving deck. Each `Jet_` node on the hover vehicle contains a rotor inside a fixed shroud. |

## Verification

The Blender scripts check the exported GLBs. The Godot tests also run on the imported scenes by appending `-- --packed` after an editor import.

```sh
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/sweep.py -- --ids "$(seq -s, 1 24)"
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/crossfit.py
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/tambours.py --
python authoring/loadout.py
godot --headless --path game -s inspection/check_motion.gd
godot --headless --path game -s inspection/check_loadout.gd
```

The sweep samples 19 poses of each selected member against the fixed body. These 24 vehicles have 135 tested members. The check looks for surface intersections and excludes moving pairs. The rolling door test checks all ten shutter slats against the housing and one another at 145 positions. The separate assembly checks include seven approach positions for each of 43 loads with each of two sets of forks, the showcased pickup deliveries and the empty pickup on the transporter. The Godot sequence test exercises linked hook, cylinder, shutter, lift and ramp motion. Tire contact, handling, suspension response and cargo behavior still require playtesting with the game's final physical bodies.
