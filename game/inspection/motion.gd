## Model inspector utility. Apply a reversible local transform relative to rest.
## Use the manifest's motion dictionary. Degrees for rot, metres for slide.
class_name LibraryMotion
extends RefCounted

static func direction(entry: Dictionary) -> Vector3:
    if entry.has("axis_vector"):
        var a: Array = entry.axis_vector
        return Vector3(a[0],a[1],a[2]).normalized()
    return {"x": Vector3.RIGHT, "y": Vector3.UP, "z": Vector3.BACK}[entry.axis]

static func shutters(record: Dictionary) -> Array:
    if record.has("shutter"):
        return [record.shutter]
    return record.get("shutters", [])

static func pose(model: Node3D, record: Dictionary, key: String, value: float) -> bool:
    var target := model.find_child(key, true, false) as Node3D
    if not target or not record.get("motion", {}).has(key):
        return false
    var entry: Dictionary = record.motion[key]
    var axis := direction(entry)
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
    # Positive belt drive. Each ratio is the radius of the driving
    # pulley divided by the radius of the driven pulley.
    if record.get("drive_ratios", {}).has(key):
        for driven in record.drive_ratios[key]:
            if not pose(model, record, driven, value * float(record.drive_ratios[key][driven])):
                return false
    for link: Dictionary in record.get("deploy", []):
        if link.driver == key:
            var fraction := clampf(inverse_lerp(float(link.start), float(link.stop), value), 0.0, 1.0)
            if not pose(model, record, link.part, fraction * float(link.travel)):
                return false
    for fall: Dictionary in record.get("falls", []):
        if fall.driver != key:
            continue
        var cable := model.find_child(fall.cable, true, false) as Node3D
        if not cable or float(fall.length) <= value:
            return false
        if not cable.has_meta("library_rest"):
            cable.set_meta("library_rest", cable.transform)
        var top: Transform3D = cable.get_meta("library_rest")
        # The rope is vertical, with a node at the upper tangent. Only
        # its free span changes. The sheave and hook remain rigid.
        var factor := 1.0 - value / float(fall.length)
        cable.transform = Transform3D(top.basis * Basis.from_scale(Vector3(1, factor, 1)), top.origin)
    if record.has("linkage") and record.linkage.driver == key:
        # Each crosshead slides in a vertical bore and the connecting rod
        # has fixed length. Find the intersection above the crank pin.
        for link in record.linkage.links:
            var pin := model.find_child("Mount_" + link.pin, true, false) as Node3D
            var ram := model.find_child(link.ram, true, false) as Node3D
            var rod := model.find_child(link.rod, true, false) as Node3D
            if not pin or not rod or not ram:
                return false
            for item in [ram, rod]:
                if not item.has_meta("library_rest"):
                    item.set_meta("library_rest",item.transform)
            var pos := position_in_asset(model, pin)
            var foot: Transform3D = rod.get_meta("library_rest")
            var head: Transform3D = ram.get_meta("library_rest")
            var lateral := head.origin - pos
            lateral.y = 0.0
            var length2 := float(link.length) * float(link.length)
            if length2 < lateral.length_squared():
                return false
            var delta := lateral + Vector3.UP * sqrt(length2 - lateral.length_squared())
            ram.position = pos + delta
            rod.transform = Transform3D(Basis(Quaternion(Vector3.UP, delta.normalized())) * foot.basis, pos)
    if record.has("scissor") and record.scissor.driver == key:
        var rig: Dictionary = record.scissor
        var gap := float(rig.gap)
        var length := float(rig.length)
        if gap + value < 0.0 or gap + value > length:
            return false
        var shift := asin((gap + value) / length) - asin(gap / length)
        var axle := model.find_child(rig.axle,true,false) as Node3D
        if not axle:
            return false
        if not axle.has_meta("library_rest"):
            axle.set_meta("library_rest",axle.transform)
        var home_pin: Transform3D = axle.get_meta("library_rest")
        axle.position = home_pin.origin + Vector3.UP * value * 0.5
        for bar in rig.bars:
            var member := model.find_child(bar.key,true,false) as Node3D
            if not member:
                return false
            if not member.has_meta("library_rest"):
                member.set_meta("library_rest",member.transform)
            var center: Transform3D = member.get_meta("library_rest")
            member.transform = center.rotated_local(Vector3.RIGHT,shift * float(bar.sign))
            member.position = center.origin + Vector3.UP * value * 0.5
    # Slatted door panels rise, follow a quarter-round return, then move
    # under the roof. The parent records total travel along that path.
    for track: Dictionary in shutters(record):
        if track.driver != key:
            continue
        var radius: float = track.radius
        var inward := float(track.get("inward", 1.0))
        var offset: float = track.turn
        for slat in target.get_children():
            if not slat.has_meta("library_rest"):
                slat.set_meta("library_rest", slat.transform)
            var slat_home: Transform3D = slat.get_meta("library_rest")
            var height := slat_home.origin.y + value
            var arc_travel := maxf(height - offset, 0.0)
            var turn := minf(arc_travel / radius, PI * 0.5)
            var depth := radius * (1.0 - cos(turn)) + maxf(arc_travel - turn * radius, 0.0)
            var y := minf(height, offset) + radius * sin(turn)
            slat.transform = Transform3D(Basis(Vector3.RIGHT, turn * inward) * slat_home.basis,
                Vector3(slat_home.origin.x, y - value, slat_home.origin.z + depth * inward))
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
    # Hydraulic barrels and chromed rods rotate together, while the rod
    # slides relative to the closed end of the barrel. Neither mesh stretches.
    for ram in record.get("rams", []):
        var barrel := model.find_child(ram.body, true, false) as Node3D
        var piston := model.find_child(ram.rod, true, false) as Node3D
        var pin := model.find_child("Mount_" + ram.end, true, false) as Node3D
        if not barrel or not piston or not pin:
            return false
        for member in [barrel,piston]:
            if not member.has_meta("library_rest"):
                member.set_meta("library_rest",member.transform)
        var bottom: Transform3D = barrel.get_meta("library_rest")
        var head: Transform3D = piston.get_meta("library_rest")
        var pin_pos := transform_in_asset(model,barrel.get_parent()).affine_inverse() * position_in_asset(model,pin)
        var old_vector := head.origin - bottom.origin
        var new_vector := pin_pos - bottom.origin
        if new_vector.length() < float(ram.min_length) or new_vector.length() > float(ram.max_length):
            return false
        var swing := Basis(Quaternion(old_vector.normalized(),new_vector.normalized()))
        barrel.transform = Transform3D(swing * bottom.basis,bottom.origin)
        piston.transform = Transform3D(swing * head.basis,pin_pos)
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

