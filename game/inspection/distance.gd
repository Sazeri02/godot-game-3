## Optional extra distance level. Generate with authoring/distance.cjs.
## Works on an instance, including children of articulated parts.
class_name DeliveryDistance
extends RefCounted

const Pigment := preload("res://inspection/pigment.gd")
static var pigment := Pigment.new()
const FOLDER := "res://distance/"
const META := &"delivery_distance"

static func path_for(record: Dictionary) -> String:
    return FOLDER + str(record.file).get_file()

static func exists(record: Dictionary, packed := true) -> bool:
    var path := path_for(record)
    return ResourceLoader.exists(path, "PackedScene") if packed else FileAccess.file_exists(path)

## For a perspective camera with KEEP_HEIGHT. Assumes unit-scale assets.
static func meters(record: Dictionary, height_px: float, fov_degrees: float, target_px := 94.0) -> float:
    if height_px <= 0 or target_px <= 0 or fov_degrees <= 0 or fov_degrees >= 180:
        return 0
    var length := float(record.size.max())
    return length * height_px / (2.0 * target_px * tan(deg_to_rad(fov_degrees * 0.5)))

static func _load_variant(path: String, packed: bool) -> Node3D:
    if packed:
        var scene := load(path) as PackedScene
        return scene.instantiate() if scene else null
    var doc := GLTFDocument.new()
    var state := GLTFState.new()
    if doc.append_from_file(path, state) != OK:
        return null
    return doc.generate_scene(state) as Node3D

## Returns number of paired meshes, or zero on missing / stale / already-installed.
static func apply(model: Node3D, record: Dictionary, distance_m: float, packed := true) -> int:
    if not model or model.has_meta(META) or not is_finite(distance_m) or distance_m <= 0:
        return 0
    if not exists(record, packed):
        return 0
    var variant := _load_variant(path_for(record), packed)
    if not variant:
        return 0
    # Validate all matches before touching the supplied model. This permits
    # accessories already attached under a truck, as well as renamed roots.
    var pending := []
    for low in variant.find_children("*","MeshInstance3D",true,false):
        var hi := model.get_node_or_null(variant.get_path_to(low)) as MeshInstance3D
        if not hi or not hi.mesh or not low.mesh or hi.mesh.get_surface_count() != low.mesh.get_surface_count():
            variant.free()
            return 0
        if hi.visibility_range_end > 0 or hi.visibility_range_begin >= distance_m:
            variant.free()
            return 0
        # Follow the source instance's display path, including when the caller
        # explicitly disables colour matching on a Compatibility display.
        var mesh: Mesh = low.mesh
        if hi.mesh.has_meta("ddi_srgb") and mesh is ArrayMesh:
            mesh = pigment.display_copy(mesh)
        pending.append([hi,mesh,hi.visibility_range_end_margin])
    variant.free()
    if pending.is_empty():
        return 0
    for pair in pending:
        var hi: MeshInstance3D = pair[0]
        var low := MeshInstance3D.new()
        low.name = "Distant"
        low.mesh = pair[1]
        pair[1] = low
        hi.add_child(low)
        # Identical range centers on both sides of the boundary. Use a hard
        # switch to prevent overlap of glass with its own low-detail copy.
        hi.visibility_range_end_margin = 0.0
        hi.visibility_range_end = distance_m
        low.visibility_range_begin_margin = 0.0
        low.visibility_range_begin = distance_m
    model.set_meta(META, pending)
    sync(model)
    return pending.size()

## Repeat when replacing materials or changing layers after setup. Animation,
## visibility and edits to existing resource parameters already propagate.
static func sync(model: Node3D) -> void:
    for pair in model.get_meta(META, []):
        var hi: MeshInstance3D = pair[0]
        var low: MeshInstance3D = pair[1]
        if not is_instance_valid(hi) or not is_instance_valid(low):
            continue
        low.layers = hi.layers
        low.cast_shadow = hi.cast_shadow
        low.material_overlay = hi.material_overlay
        low.extra_cull_margin = hi.extra_cull_margin
        low.custom_aabb = hi.get_aabb() if hi.custom_aabb == AABB() else hi.custom_aabb
        for i in hi.mesh.get_surface_count():
            low.set_surface_override_material(i, hi.get_active_material(i))

static func remove(model: Node3D) -> void:
    if not model.has_meta(META):
        return
    for pair in model.get_meta(META):
        if is_instance_valid(pair[0]):
            pair[0].visibility_range_end = 0.0
            pair[0].visibility_range_end_margin = pair[2]
        if is_instance_valid(pair[1]):
            pair[1].free()
    model.remove_meta(META)
