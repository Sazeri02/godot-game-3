# Moving obstacles and loading equipment

[Visual index](books/12_hazards.md) · [Model and pivot data](../game/catalog/12_hazards.json) · [Godot helper](../game/inspection/motion.gd)

Use these pieces in level blockouts and art tests. Motion values are suggested local travel relative to the authored rest pose. Choose movement timing, collisions, physical response and stop positions for the actual scene. Some shafts, cables and ornaments are static and do not simulate a linkage.

## Try a mechanism in Godot

Pass the instantiated GLB root and the associated dictionary from the JSON array. The example opens the harbor bridge by 35 degrees about its existing pivot. `reset` restores a previously posed model. The helper works in local space, so the parent can be rotated and moved.

```gdscript
const Motion := preload("res://inspection/motion.gd")

func check_bridge(root: Node3D) -> void:
    var rows: Array = JSON.parse_string(FileAccess.get_file_as_string(
        "res://catalog/12_hazards.json"))
    for row in rows:
        if int(row.id) == 1216:
            Motion.pose(root, row, "Span", 35.0)
            return
```

Names in `motion` refer to exact descendant names, discoverable with `find_child(name, true, false)`. Search beneath one instance. Name matches across instances are expected. An empty range (`null`) permits continuous rotation. `rot` uses degrees about the named Godot axis. `slide` uses metres along that axis. For cables, the launch spring and the recovery bed hydraulic rods, the helper points the mesh at its moving attachment and adjusts its local Y scale to reach it. The parent can turn with a crane or move on a carriage.

| Models | Placement and articulation |
|---|---|
| 1205–1214 | Align the root with the top of the 1.447 m center-to-center rails on [0690](../game/art/06_routes/rail/0690_single_track.glb). Couple a car's `Mount_FrontCoupler` to the previous car's `Mount_RearCoupler`. The handcar has a pump handle instead. |
| 1215–1224 | Use the ordinary route connector pair for 1216–1220 while the deck is at rest. Animate `Span` and keep any collider and attachments under that moving node. Pair the level crossing arm with a road approach to 0694. |
| 1225–1234 | Feed and discharge sockets on the conveyor are at the working surface. The scrap magnet has separate trolley and sway pivots. The lift cage has its own deck and cable. |
| 1235–1244 | The cart spill is an assembled obstacle. Rolling rocks and logs have separate motion nodes. Use a clear corridor for the dust devil. |
| 1245–1254 | Place the lock, net, bell buoy and dinghy at water height. Submerged geometry is intentional. The nine ice pieces can be posed separately. |
| 1255–1264 | Use the cannon muzzle marker, launcher deck and fan outlet for placement. Leave clearance around the rotating sweep and mallet. |
| 1265–1269 | The mill has an arm and drum. The cover, arrow board and each road plate rotate on their own pivots. |

See [the station guide](STATIONS.md) for the loading points on models 1480 to 1500. Run `python authoring/stations.py` to check dimensions against the actual GLBs. To render the stationary assemblies, run `blender -b -t 3 --factory-startup --python-exit-code 1 -P authoring/dockproof.py -- --samples 16`. Images go to `.scratch/docks`.

Run `godot --headless --path game -s inspection/check_motion.gd` to test the raw files, or append `-- --packed` after editor import. This exercises travel limits, finite transforms, rest poses, track spacing metadata, coupler height and road datums. It does not simulate contact.


## Garage mechanisms

Each [part](../game/catalog/02_parts.json) keeps its local zero pose. Supply the root of the specific part to `Motion.pose` even when the part belongs to a truck assembly.

| Model | Control | Linked motion |
|---|---|---|
| 0045 | Stroke | A spring between two eyes follows the sliding body. The spring changes length along its local axis. |
| 0057–0061 | Crank | The drive ratios rotate the other pulleys and drive shaft. The blower on 0060 also turns. Belt surfaces are stationary. |
| 0065 | Crank | The two pins are half a turn apart. Each rod maintains its length while its crosshead stays centered in the bore. |
| 0096–0097 | Crane_Boom | The hydraulic cylinders aim between their pins. The rods slide out of the barrels and the hook blocks stay upright. |
| 0102 | Table | The central axle rises by half the table travel while the crossing arms rotate about it. |
| 0152 | Front, Back, Left, Right | Fold each wall fully in order. Reverse the order when erecting the box. |
| 0178, 0183 | Panel_L then Panel_R, Fold_L then Fold_R | Fold one wing completely before beginning the second. |

The helper uses `drive_ratios`, `linkage`, `rams`, `counterturn`, `scissor`, `tethers` and `shutter` only where present. Pose the driver last if also manipulating a driven part. Manually rotating nodes outside the helper skips the linked updates. See [the assembly guide](GARAGE.md) for test commands.


## Cargo mechanisms

[View cargo and examples](CARGO.md) · [Cargo records](../game/catalog/03_cargo.json)

Use the `axis_vector` unit direction when present. It replaces the ordinary principal axis. For example, the bowl on 0292 turns about its own inclined spindle even when the tipping frame is rotated. The helper reads axes in the part's local rest space. A driven value is the driver’s displacement multiplied by the recorded factor. The input and output can have different units.

| Model | Drive this control | Result |
|---|---|---|
| 0230 | Lid | A two-piece stay keeps the lid attachment connected. |
| 0245 | Tambour | Ten slats move up and then around the return. |
| 0269 | Follower | The spindle turns one full rotation for every 37 mm of lift. |
| 0290, 0291 | Saddle, Quill | The corresponding handwheel follows the carriage. |
| 0292 | Tip | The handwheel rotates with the drum frame. `Bowl` spins separately. |
| 0369 | Minutes | The hour hand turns at one twelfth speed. |
| 0373 | Lever | Both slices slide the same distance as the lever. |
| 0388 | Travel | The car makes a full turn during 1.381 m of travel across the track. |

The water and cloth shaders use [DeliveryWater](../game/inspection/liquid.gd) and [DeliveryFabric](../game/inspection/fabric.gd). Each has its own reset function. They override the material on a selected instance. Other copies continue to share the original material.

