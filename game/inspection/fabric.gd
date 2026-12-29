## Static pose for a circular bed. The center marker follows the deformed fabric.
## Only the selected instance is affected. No changes to the source mesh or springs.
class_name DeliveryFabric
extends RefCounted

const FLEX := preload("res://inspection/cloth_flex.gdshader")

static func press(model: Node3D, record: Dictionary, pressure: float) -> bool:
    if not record.has("deflection") or not is_finite(pressure):
        return false
    var spec: Dictionary = record.deflection
    var mat := model.find_child(spec.node, true, false) as MeshInstance3D
    if not mat or not mat.mesh or mat.mesh.get_surface_count() != 1:
        return false
    var center := mat.get_node_or_null("Mount_Center") as Node3D
    if not center:
        return false
    var travel := float(spec.stroke)
    var drop := travel * clampf(pressure, 0.0, 1.0)
    if not mat.has_meta("fabric_rest"):
        var cloth := mat.get_active_material(0) as StandardMaterial3D
        if not cloth or not cloth.albedo_texture:
            return false
        var setup := {
            "surface": mat.get_surface_override_material(0),
            "margin": mat.extra_cull_margin,
            "pos": center.position
        }
        mat.set_meta("fabric_rest", setup)
        var surface := ShaderMaterial.new()
        surface.shader = FLEX
        surface.set_shader_parameter("weave", cloth.albedo_texture)
        surface.set_shader_parameter("roughness", cloth.roughness)
        surface.set_shader_parameter("falloff", Vector2(0.436, 0.784) * float(spec.radius) / 0.85)
        mat.set_surface_override_material(0, surface)
        mat.extra_cull_margin += travel
    var active := mat.get_surface_override_material(0) as ShaderMaterial
    if not active or active.shader != FLEX:
        return false
    var rest: Dictionary = mat.get_meta("fabric_rest")
    center.position = rest.pos + Vector3.DOWN * drop
    active.set_shader_parameter("drop", drop)
    return true

static func reset(model: Node3D) -> void:
    for node in model.find_children("*", "MeshInstance3D", true, false):
        if not node.has_meta("fabric_rest"):
            continue
        var rest: Dictionary = node.get_meta("fabric_rest")
        node.set_surface_override_material(0, rest.surface)
        node.extra_cull_margin = rest.margin
        node.get_node("Mount_Center").position = rest.pos
        node.remove_meta("fabric_rest")
