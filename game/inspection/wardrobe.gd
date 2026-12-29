## Equip one of the 35 separate accessories on one of the 50 residents.
## Both scene roots may originate from an imported PackedScene or a GLTFDocument.
extends RefCounted

const SLOTS := {
    "Hat": "Headwear", "Back": "Backpack", "Grip_R": "Tool_R", "Grip_L": "Tool_L"
}
const FITTED := &"ddi_fitted_item"
const WAS_VISIBLE := &"ddi_original_visibility"


static func fit_basis(actor_record: Dictionary, slot: String) -> Basis:
    var result := Basis.IDENTITY
    if slot == "Hat":
        # Convert the Blender XYZ pose to Godot coordinates. Rest rotations
        # are baked into the GLB vertices. The animated pivot stays untouched.
        var e: Array = actor_record.get("head_euler_xyz", [0, 0, 0])
        var blender := Basis.from_euler(Vector3(e[0], e[1], e[2]), EULER_ORDER_ZYX)
        var y_up := Basis(Vector3.RIGHT, -PI / 2.0)
        result = y_up * blender * y_up.transposed()
    var size := float(actor_record.get("avatar_scale", 1.0))
    return result.scaled(Vector3.ONE * size)


static func clear_slot(actor: Node3D, slot: String) -> void:
    if not SLOTS.has(slot):
        return
    var socket := actor.find_child("Mount_" + slot, true, false) as Node3D
    if socket == null:
        return
    if socket.has_meta(FITTED):
        var prior = socket.get_meta(FITTED)
        socket.remove_meta(FITTED)
        if is_instance_valid(prior) and prior.get_parent() == socket:
            socket.remove_child(prior)
            prior.queue_free()
    var original := actor.find_child(SLOTS[slot], true, false) as Node3D
    if original != null and original.has_meta(WAS_VISIBLE):
        original.visible = original.get_meta(WAS_VISIBLE)
        original.remove_meta(WAS_VISIBLE)


## Takes ownership of an unparented item on success. clear_slot frees the item.
## Pass "Grip_L" for the opposite hand. Never attach a scene to itself.
static func equip(actor: Node3D, actor_record: Dictionary, item: Node3D,
        item_record: Dictionary, override_slot: String = "") -> bool:
    if actor == null or item == null or actor == item or item.get_parent() != null:
        return false
    if not actor_record.has("avatar_scale") or not item_record.has("mount"):
        return false
    var slot: String = item_record.mount if override_slot.is_empty() else override_slot
    if not SLOTS.has(slot) or slot not in [item_record.mount, item_record.get("alternative", "")]:
        return false
    var socket := actor.find_child("Mount_" + slot, true, false) as Node3D
    if socket == null:
        return false
    clear_slot(actor, slot)
    var original := actor.find_child(SLOTS[slot], true, false) as Node3D
    if original != null:
        original.set_meta(WAS_VISIBLE, original.visible)
        original.hide()
    item.transform = Transform3D(fit_basis(actor_record, slot), Vector3.ZERO)
    socket.add_child(item)
    socket.set_meta(FITTED, item)
    return true

