## Model inspector utility. Apply a reversible local transform relative to rest.
## Use the manifest's motion dictionary. Degrees for rot, metres for slide.
class_name LibraryMotion
extends RefCounted

static func pose(model: Node3D, record: Dictionary, key: String, value: float) -> bool:
    var target := model.find_child(key, true, false) as Node3D
    if not target or not record.get("motion", {}).has(key):
        return false
    var entry: Dictionary = record.motion[key]
    var axis: Vector3 = {"x": Vector3.RIGHT, "y": Vector3.UP, "z": Vector3.BACK}[entry.axis]
    if entry.range != null:
        value = clampf(value, float(entry.range[0]), float(entry.range[1]))
    if not target.has_meta("library_rest"):
        target.set_meta("library_rest", target.transform)
    var rest: Transform3D = target.get_meta("library_rest")
    if entry.action == "rot":
        target.transform = rest.rotated_local(axis, deg_to_rad(value))
    elif entry.action == "slide":
        target.transform = rest.translated_local(axis * value)
    else:
        return false
    for tether in record.get("tethers", []):
        var link := model.find_child(tether.part, true, false) as Node3D
        var end := model.find_child("Mount_" + tether.end, true, false) as Node3D
        if not link or not end:
            return false
        if not link.has_meta("library_rest"):
            link.set_meta("library_rest", link.transform)
        var span: Vector3 = position_in_asset(model, end) - position_in_asset(model, link)
        link.scale.y = maxf(0.001, span.length() / float(tether.length))
    return true

static func position_in_asset(root: Node3D, node: Node3D) -> Vector3:
    var pos := Vector3.ZERO
    while node != root and node:
        pos = node.transform * pos
        node = node.get_parent() as Node3D
    return pos

static func reset(model: Node3D) -> void:
    for node in model.find_children("*", "Node3D", true, false):
        if node.has_meta("library_rest"):
            node.transform = node.get_meta("library_rest")

