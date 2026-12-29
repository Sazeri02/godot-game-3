## Measured model assemblies for art inspection or placing in a level.
## Call assemble(), then add the returned Node3D to a parent. Free it as one unit.
class_name WorkshopRooms
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Lamps := preload("res://inspection/lamps.gd")
const DATA := "res://inspection/data/workshop.json"

var library: Library
var layouts: Dictionary

func _init(loader: Library) -> void:
    library = loader
    layouts = JSON.parse_string(FileAccess.get_file_as_string(DATA))

func assemble(key: String, lit := true) -> Node3D:
    if not layouts.has(key):
        return null
    var root := Node3D.new()
    root.name = key
    var objects := {}
    var layout: Dictionary = layouts[key]
    for label in layout:
        var entry: Dictionary = layout[label]
        var id := int(entry.id)
        var model := library.instance(id)
        if not model:
            root.free()
            return null
        model.name = label
        model.set_meta("model_id", id)
        root.add_child(model)
        objects[label] = model
        var record: Dictionary = library.assets[id]
        model.position = Library.vector(entry.at)
        model.basis = Basis(Vector3.UP, deg_to_rad(entry.yaw)) * Basis(
            Vector3.BACK, deg_to_rad(entry.get("roll", 0.0)))
        for part in entry.get("hide", []):
            var node := model.find_child(part, true, false) as Node3D
            if not node:
                root.free()
                return null
            node.hide()
        for part in entry.get("pose", {}):
            if not Motion.pose(model, record, part, entry.pose[part]):
                root.free()
                return null
        if record.has("luminaire") and not Lamps.install(model, record, lit):
            root.free()
            return null
    # Children follow lift pads, a turntable or the load bar even before
    # entering the tree. Compute their relative transforms in room space.
    for label in layout:
        if not layout[label].has("follow"):
            continue
        var link: Array = layout[label].follow
        var host: Node3D = objects[link[0]]
        var child: Node3D = objects[label]
        var port := host.find_child("Mount_" + link[1], true, false) as Node3D
        if not port:
            root.free()
            return null
        var placement := Motion.transform_in_asset(root, port).affine_inverse() * child.transform
        root.remove_child(child)
        port.add_child(child)
        child.transform = placement
    return root

## Props may share a name with meshes in a different prop (for example, a tray).
static func item(room: Node3D, label: String) -> Node3D:
    for node in room.find_children(label, "Node3D", true, false):
        if node.has_meta("model_id"):
            return node as Node3D
    return null

static func mark_day(calendar: Node3D, record: Dictionary, day: int) -> bool:
    if not record.has("date_grid") or day < 1 or day > int(record.date_grid.count):
        return false
    var ring := calendar.find_child("Circle", true, false) as Node3D
    if not ring:
        return false
    var spec: Dictionary = record.date_grid
    var row := floori(float(day - 1) / spec.columns)
    var start := Library.vector(record.anchors.First)
    var shift := Vector3(spec.step[0] * ((day - 1) % int(spec.columns)), spec.step[1] * row, 0)
    ring.position = Motion.transform_in_asset(calendar, ring.get_parent()).affine_inverse() * (start + shift)
    return true

## Replace one low-detail card with its independent close-up and working parts.
func card(board: Node3D, slot: String, detail := true) -> Node3D:
    var board_record: Dictionary = library.assets[459]
    if not board_record.illustrations.has(slot):
        return null
    var face := board.find_child(slot, true, false) as Node3D
    var pin := board.find_child("Mount_" + slot, true, false) as Node3D
    if not face or not pin:
        return null
    var replacement := pin.get_node_or_null("Paper") as Node3D
    if not detail:
        if replacement:
            replacement.free()
        face.show()
        return face
    if replacement:
        return replacement
    var spec: Dictionary = board_record.illustrations[slot]
    var prop := library.instance(int(spec.id))
    if not prop:
        return null
    var turn := Basis(Vector3.BACK, deg_to_rad(spec.roll))
    var back := Library.vector(library.assets[int(spec.id)].anchors.Back)
    prop.name = "Paper"
    pin.add_child(prop)
    prop.transform = Transform3D(turn, -(turn * back))
    face.hide()
    return prop

## 0437 only. At 0 the pads carry the pickup at normal lift height.
## At 1 all four arms are retracted and folded, leaving a straight driving lane.
func park_arms(room: Node3D, fraction: float) -> bool:
    var lift := item(room, "Lift")
    var truck := item(room, "Pickup")
    if not lift or lift.get_meta("model_id") != 437 or not truck:
        return false
    var record: Dictionary = library.assets[437]
    var holder := lift.find_child("Mount_VehicleSeat", true, false) as Node3D
    if not holder:
        return false
    var q := clampf(fraction, 0.0, 1.0) * 3.0
    var h := float(record.service_lift.lift)
    var lower := float(record.service_lift.park) * minf(q, 1.0)
    if not Motion.pose(lift, record, "Carriage", lower):
        return false
    var floor_height := 0.0007
    if lower + h <= floor_height:
        if truck.get_parent() != room:
            truck.reparent(room, false)
        truck.transform = lift.transform.translated_local(Vector3.UP * floor_height)
    elif truck.get_parent() != holder:
        truck.reparent(holder, false)
        truck.transform = Transform3D.IDENTITY
    for key in record.motion:
        if key.begins_with("Reach_"):
            var depth := float(record.motion[key].range[0]) * clampf(q - 1, 0.0, 1.0)
            if not Motion.pose(lift, record, key, depth):
                return false
        if key.begins_with("Arm_"):
            var limits: Array = record.motion[key].range
            var yaw := float(limits[0] + limits[1]) * maxf(q - 2, 0.0)
            if not Motion.pose(lift, record, key, yaw):
                return false
    return true
