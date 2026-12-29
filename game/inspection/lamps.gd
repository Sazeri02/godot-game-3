## Add the light at the modelled filament. Both aiming markers ride the lampshade.
class_name WorkshopLamps
extends RefCounted

const Motion := preload("res://inspection/motion.gd")

static func install(model: Node3D, record: Dictionary, lit := true) -> Light3D:
    if not record.has("luminaire"):
        return null
    var spec: Dictionary = record.luminaire
    var socket := model.find_child("Mount_Light", true, false) as Node3D
    if not socket:
        return null
    var light := socket.get_node_or_null("Filament") as Light3D
    if not light:
        if float(spec.cone) > 0:
            var aim := model.find_child("Mount_Aim", true, false) as Node3D
            if not aim:
                return null
            var spot := SpotLight3D.new()
            spot.spot_range = float(spec.range)
            spot.spot_angle = float(spec.cone)
            var local := Motion.transform_in_asset(model, socket).affine_inverse()
            var ray := (local * Motion.position_in_asset(model, aim)).normalized()
            var up := Vector3.RIGHT if absf(ray.y) > 0.95 else Vector3.UP
            spot.basis = Basis.looking_at(ray, up)
            light = spot
        else:
            var point := OmniLight3D.new()
            point.omni_range = float(spec.range)
            light = point
        light.name = "Filament"
        socket.add_child(light)
        light.light_color = Color.from_string(spec.color, Color.WHITE)
        light.light_energy = float(spec.energy)
    light.visible = lit
    var glass := model.find_child(spec.source, true, false) as MeshInstance3D
    if glass:
        for surface in glass.mesh.get_surface_count():
            var original := glass.mesh.surface_get_material(surface) as BaseMaterial3D
            if not original or not original.emission_enabled:
                continue
            if lit:
                glass.set_surface_override_material(surface, null)
            elif not glass.get_surface_override_material(surface):
                var unlit := original.duplicate() as BaseMaterial3D
                unlit.emission_enabled = false
                glass.set_surface_override_material(surface, unlit)
    return light
