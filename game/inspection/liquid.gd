## Visual water pose for inspection. Has no timer and makes no gameplay assumptions.
## The X and Z inputs each range from -1 to 1. Combined height is bounded.
class_name DeliveryWater
extends RefCounted

const WATER := preload("res://inspection/liquid_surface.gdshader")

static func tilt(model: Node3D, record: Dictionary, request: Vector2) -> bool:
    if not record.has("liquid") or not request.is_finite():
        return false
    var spec: Dictionary = record.liquid
    var water := model.find_child(spec.node, true, false) as MeshInstance3D
    if water == null or water.mesh == null:
        return false
    var rise := float(spec.max_rise)
    var half := Vector2(spec.dimensions[0],spec.dimensions[1]) * 0.5
    var grade := request / maxf(1.0, absf(request.x) + absf(request.y)) * rise / half
    var nodes: Array[MeshInstance3D] = [water]
    if spec.has("crest"):
        var crest := water.find_child(spec.crest, true, false) as MeshInstance3D
        if not crest or crest.get_parent() != water:
            return false
        nodes.append(crest)
    for node in nodes:
        if not node.has_meta("liquid_materials"):
            var original: Array = []
            var layers: Array = spec.get("layer",[-0.25,-0.16])
            for i in node.mesh.get_surface_count():
                original.append(node.get_surface_override_material(i))
                var surface := node.get_active_material(i) as StandardMaterial3D
                if surface == null:
                    return false
                var mat := ShaderMaterial.new()
                mat.shader = WATER
                mat.set_shader_parameter("local_offset", Vector3.ZERO if node == water else node.position)
                mat.set_shader_parameter("opacity",surface.albedo_color.a)
                mat.set_shader_parameter("roughness",surface.roughness)
                mat.set_shader_parameter("layer",Vector2(layers[0],layers[1]))
                node.set_surface_override_material(i,mat)
            node.set_meta("liquid_materials",original)
            node.set_meta("liquid_margin",node.extra_cull_margin)
            node.extra_cull_margin += rise
        for i in node.mesh.get_surface_count():
            var mat := node.get_surface_override_material(i) as ShaderMaterial
            if mat == null:
                return false
            mat.set_shader_parameter("grade",grade)
    return true

static func reset(model: Node3D) -> void:
    for mesh in model.find_children("*","MeshInstance3D",true,false):
        if not mesh.has_meta("liquid_materials"):
            continue
        var materials: Array = mesh.get_meta("liquid_materials")
        for i in materials.size():
            mesh.set_surface_override_material(i,materials[i])
        mesh.extra_cull_margin = float(mesh.get_meta("liquid_margin"))
        mesh.remove_meta("liquid_materials")
        mesh.remove_meta("liquid_margin")
