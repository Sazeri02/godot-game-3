# Building routes

Open the [road catalog](books/06_routes.md) and its [Godot-space index](../game/catalog/06_routes.json) to find a piece. Visual models include the deck, edge and scenery. Supply a separate driving collider, ideally a smooth strip following the centerline. Small stones, tie heads and painted lanes are visual detail.

## Connecting pieces

* Distances use metres. The usual two-lane surface is 6 m across, plus shoulders. Single-track, alley, ramp and divided sections use different widths. Check the actual width before joining a narrow piece.
* The route's origin is the design datum. In particular the base of a bridge pier is well below the road. Use the connection markers instead of bounding-box centers.
* For a straight piece, the centerline runs from Blender −Y to +Y, or Godot +Z to −Z. Place an incoming vehicle facing down that centerline. Player vehicles face Godot +Z in their rest pose.
* The marker named `Mount_In` sits at the entry center. `Mount_InAxis` lies a short way **inside** the same end. The matching pair at the far end is `Mount_Out` and `Mount_OutAxis`. Curved connectors use a short chord as a tangent estimate. Compute headings in XZ for normal turns. A pitched segment may also change height.
* Align the next entrance with the previous exit, facing the interior axis vectors in opposite directions. Use the markers as positions. They carry no heading in their rotations. Look them up recursively, keeping their transforms in one coordinate system.
* The T-intersection and village crossing have named side arms. Other junctions use numbered arms or names such as `Turn` and `Exit`. The service underpass has separate `UpperIn` and `UpperOut` pairs. At the grade crossing, the ordinary pair follows the tracks and `RoadIn` / `RoadOut` follow the road. Lateral offsets on straights are deliberate.
* A marker such as `Lip`, `Passengers`, `Stop` or `Slot_0` indicates a usable location. It is separate from route continuity. The ferry apron markers and lip move with their parent parts. For damaged pieces check the gap before connecting a drivable path.

## Quick yaw snap in GDScript

Assume `first` and `next` are two separate Node3D instances already in a scene, with no inherited non-uniform scale. Set the second piece to its desired upright orientation first.

```gdscript
func marker(piece: Node3D, key: String) -> Vector3:
    var node := piece.find_child("Mount_" + key, true, false) as Node3D
    assert(node != null)
    return node.global_position

func snap(first: Node3D, next: Node3D, exit_key := "Out", entry_key := "In") -> void:
    var finish := marker(first, exit_key)
    var forward := finish - marker(first, exit_key + "Axis")
    var direction := marker(next, entry_key + "Axis") - marker(next, entry_key)
    forward.y = 0
    direction.y = 0
    next.global_rotate(Vector3.UP, direction.signed_angle_to(forward, Vector3.UP))
    next.global_position += finish - marker(next, entry_key)
```

Check the seam visually. Pillars, rails, curbs and side clearances can extend past an endpoint. Add supports or terrain around exposed edges. Use `authoring/roadway.py` to build custom lengths and exact end tangents.

