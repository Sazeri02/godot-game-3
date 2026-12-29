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
    # Slatted door panels rise, follow a quarter-round return, then move
    # under the roof. The parent records total travel along that path.
    if record.has("shutter") and record.shutter.driver == key:
        var radius: float = record.shutter.radius
        var offset: float = record.shutter.turn
        for slat in target.get_children():
            if not slat.has_meta("library_rest"):
                slat.set_meta("library_rest", slat.transform)
            var slat_home: Transform3D = slat.get_meta("library_rest")
            var height := slat_home.origin.y + value
            var arc_travel := maxf(height - offset, 0.0)
            var turn := minf(arc_travel / radius, PI * 0.5)
            var depth := radius * (1.0 - cos(turn)) + maxf(arc_travel - turn * radius, 0.0)
            var y := minf(height, offset) + radius * sin(turn)
            slat.transform = Transform3D(Basis(Vector3.RIGHT, turn) * slat_home.basis,
                Vector3(slat_home.origin.x, y - value, slat_home.origin.z + depth))
    # Counter-rotate the sheave block locally, before aiming the cable.
    # A horizontal base slew leaves this up direction unchanged.
    for follower in record.get("counterturn", {}):
        var block := model.find_child(follower, true, false) as Node3D
        var boom := model.find_child(record.counterturn[follower], true, false) as Node3D
        if not block or not boom:
            return false
        if not block.has_meta("library_rest"):
            block.set_meta("library_rest", block.transform)
        var boom_home: Transform3D = boom.get_meta("library_rest", boom.transform)
        var block_home: Transform3D = block.get_meta("library_rest")
        block.basis = boom.basis.inverse() * boom_home.basis * block_home.basis
    for tether in record.get("tethers", []):
        var link := model.find_child(tether.part, true, false) as Node3D
        var end := model.find_child("Mount_" + tether.end, true, false) as Node3D
        if not link or not end:
            return false
        if not link.has_meta("library_rest"):
            link.set_meta("library_rest", link.transform)
        # Aim in the link parent's local frame, including when a crane has slewed.
        var home: Transform3D = link.get_meta("library_rest")
        var tip := transform_in_asset(model, link.get_parent()).affine_inverse() * position_in_asset(model, end)
        var span: Vector3 = tip - home.origin
        if span.length_squared() < 0.00000001:
            return false
        var direction := signf(float(record.anchors[tether.end][1]) - float(record.pivots[tether.part][1]))
        var swing := Basis(Quaternion(Vector3.UP * direction, span.normalized()))
        var stretch := Basis.from_scale(Vector3(1, span.length() / float(tether.length), 1))
        link.transform = Transform3D(swing * home.basis * stretch, home.origin)
    return true

static func position_in_asset(root: Node3D, node: Node3D) -> Vector3:
    return transform_in_asset(root, node).origin

static func transform_in_asset(root: Node3D, node: Node3D) -> Transform3D:
    var result := Transform3D.IDENTITY
    while node != root and node:
        result = node.transform * result
        node = node.get_parent() as Node3D
    return result

static func reset(model: Node3D) -> void:
    for node in model.find_children("*", "Node3D", true, false):
        if node.has_meta("library_rest"):
            node.transform = node.get_meta("library_rest")

