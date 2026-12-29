extends SceneTree

const Library := preload("res://inspection/library.gd")
const Fabric := preload("res://inspection/fabric.gd")

func _initialize() -> void:
    var db := Library.new("--packed" in OS.get_cmdline_user_args())
    var issues: Array[String] = []
    var count := 0
    var poses := 0
    for id in db.assets:
        var record: Dictionary = db.assets[id]
        if not record.has("deflection"):
            continue
        count += 1
        var spec: Dictionary = record.deflection
        var first := db.instance(id)
        var second := db.instance(id)
        var mat := first.find_child(spec.node, true, false) as MeshInstance3D
        var other := second.find_child(spec.node, true, false) as MeshInstance3D
        var center := mat.get_node("Mount_Center") as Node3D
        var other_center := other.get_node("Mount_Center") as Node3D
        var old := mat.get_active_material(0)
        var flag := mat.extra_cull_margin
        var base := center.position
        for j in range(-2, 43):
            poses += 1
            var q := float(j) / 40.0
            var h := clampf(q, 0.0, 1.0) * float(spec.stroke)
            if not Fabric.press(first, record, q):
                issues.append("could not apply pose")
                break
            var surface := mat.get_active_material(0) as ShaderMaterial
            if not surface or not is_equal_approx(surface.get_shader_parameter("drop"), h):
                issues.append("shader range")
            if not (center.position + Vector3.UP * h).is_equal_approx(base):
                issues.append("center height")
            if mat.extra_cull_margin < h - 0.00001:
                issues.append("frustum margin")
            if other.get_surface_override_material(0) or not other_center.position.is_equal_approx(base):
                issues.append("pose leaked")
        Fabric.reset(first)
        if mat.get_active_material(0) != old or mat.extra_cull_margin != flag or center.position != base:
            issues.append("reset")
        first.free()
        second.free()
    print("FABRIC ", count, " MODELS | ", poses, " POSES | ", issues.size(), " ERRORS")
    if issues:
        print(issues.slice(0, 3))
    quit(0 if count > 0 and issues.is_empty() else 1)
