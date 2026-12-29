## Equip one of the 35 separate accessories on one of the 50 residents.
## Both scene roots may originate from an imported PackedScene or a GLTFDocument.
extends RefCounted

const SLOTS := {
    "Hat": "Headwear", "Back": "Backpack", "Grip_R": "Tool_R", "Grip_L": "Tool_L"
}
const FITTED := &"ddi_fitted_item"
const WAS_VISIBLE := &"ddi_original_visibility"


static func frame(values: Array) -> Basis:
    return Basis(Quaternion(float(values[0]),float(values[1]),float(values[2]),float(values[3])).normalized())


static func fit_basis(actor_record: Dictionary, slot: String, item_record: Dictionary = {}) -> Basis:
    var result := Basis.IDENTITY
    if slot == "Hat":
        # Convert the Blender XYZ pose to Godot coordinates. Rest rotations
        # are baked into the GLB vertices. The animated pivot stays untouched.
        var e: Array = actor_record.get("head_euler_xyz", [0, 0, 0])
        var blender := Basis.from_euler(Vector3(e[0], e[1], e[2]), EULER_ORDER_ZYX)
        var y_up := Basis(Vector3.RIGHT, -PI / 2.0)
        result = y_up * blender * y_up.transposed()
    elif actor_record.get("grasp", {}).has(slot):
        result = frame(actor_record.grasp[slot].basis)
        if slot == "Grip_L" and item_record.has("turn_left"):
            result = result * Basis(Vector3.UP, deg_to_rad(float(item_record.turn_left)))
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
    for original in socket.get_meta(&"ddi_hidden", []):
        if is_instance_valid(original) and original.has_meta(WAS_VISIBLE):
            original.visible = original.get_meta(WAS_VISIBLE)
            original.remove_meta(WAS_VISIBLE)
    if socket.has_meta(&"ddi_hidden"):
        socket.remove_meta(&"ddi_hidden")
    for entry in socket.get_meta(&"ddi_gesture", []):
        var joint: Node3D = entry[0]
        if is_instance_valid(joint):
            joint.transform = entry[1]
            if entry[2] != null:
                joint.set_meta(&"library_rest", entry[2])
            elif joint.has_meta(&"library_rest"):
                joint.remove_meta(&"library_rest")
    if socket.has_meta(&"ddi_gesture"):
        socket.remove_meta(&"ddi_gesture")
    if socket.has_meta(&"ddi_offhand"):
        var prop := socket.get_meta(&"ddi_offhand") as Node3D
        socket.remove_meta(&"ddi_offhand")
        if is_instance_valid(prop):
            var count:int=int(prop.get_meta(&"ddi_hands_busy",1))-1
            if count>0:
                prop.set_meta(&"ddi_hands_busy",count)
            else:
                prop.visible=bool(prop.get_meta(WAS_VISIBLE,true))
                prop.remove_meta(&"ddi_hands_busy")
                prop.remove_meta(WAS_VISIBLE)


## Move a wave, point or open palm into the same cylindrical grasp.
## Save the previous pose, including any joint already animated by Motion.
static func close_grip(actor: Node3D, socket: Node3D, grip: Dictionary) -> bool:
    var saved := []
    for key in grip.turns:
        var joint := actor.find_child(key, true, false) as Node3D
        if not joint:
            return false
        var rest = joint.get_meta(&"library_rest") if joint.has_meta(&"library_rest") else null
        saved.append([joint, joint.transform, rest, frame(grip.turns[key])])
    for entry in saved:
        var joint: Node3D = entry[0]
        joint.basis = entry[3]
        joint.set_meta(&"library_rest", joint.transform)
    socket.set_meta(&"ddi_gesture", saved)
    return true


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
    if actor_record.get("grasp",{}).has(slot):
        if not close_grip(actor, socket, actor_record.grasp[slot]):
            return false
    if slot.begins_with("Grip_") and actor_record.has("paired_item"):
        var prop := actor.find_child(actor_record.paired_item,true,false) as Node3D
        if prop:
            var count := int(prop.get_meta(&"ddi_hands_busy",0))
            if count==0:
                prop.set_meta(WAS_VISIBLE,prop.visible)
                prop.hide()
            socket.set_meta(&"ddi_offhand",prop)
            prop.set_meta(&"ddi_hands_busy",count+1)
    var hidden := []
    var covers := [SLOTS[slot]]
    if slot == "Back":
        covers.append_array(["Veil", "Sash", "Mantle"])
    if slot == "Hat":
        covers.append("Coiffure")
        if int(item_record.id) in [1122,1128]:
            covers.append_array(["Ears","SideLocks"])
        if int(item_record.id)==1122:
            covers.append("Spectacles")
    for key in covers:
        var original := actor.find_child(key, true, false) as Node3D
        if original:
            original.set_meta(WAS_VISIBLE, original.visible)
            original.hide()
            hidden.append(original)
    socket.set_meta(&"ddi_hidden", hidden)
    item.transform = Transform3D(fit_basis(actor_record, slot, item_record), Vector3.ZERO)
    if slot == "Back" and actor_record.has("shoulder_web"):
        fit_harness(item, actor_record.shoulder_web)
    socket.add_child(item)
    socket.set_meta(FITTED, item)
    return true


## The shoulder routes are sampled in Blender against each finished jacket.
## Build the two thin stitched straps in the pack's local (unscaled) frame.
## A resident already wearing a bag keeps their original tailored webbing.
static func fit_harness(item: Node3D, paths: Array) -> void:
    var tool := SurfaceTool.new()
    tool.begin(Mesh.PRIMITIVE_TRIANGLES)
    var stops := [-.019,-.015,-.013,.013,.015,.019]
    for route: Array in paths:
        var rows: Array = []
        for i in route.size():
            var a: Array = route[i]
            var u: Array = route[maxi(0,i-1)]
            var v: Array = route[mini(route.size()-1,i+1)]
            var axis := (Vector3(v[0],v[1],v[2])-Vector3(u[0],u[1],u[2])).normalized()
            var axis_x := Vector3.RIGHT.slide(axis).normalized()
            var normal := axis_x.cross(axis).normalized()
            var row := []
            for j in stops.size():
                row.append(Vector3(a[0],a[1],a[2]) + axis_x*stops[j]+normal*(.002 if j in [2,3] else 0.0))
            rows.append(row)
        for i in range(rows.size()-1):
            for j in range(stops.size()-1):
                var corners := [rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]]
                for k in [0,1,2,0,2,3]:
                    var pigment := Color("da9549") if j in [1,3] else Color("74442d") if j==2 else Color("4b2a1c")
                    tool.set_color(pigment.srgb_to_linear())
                    tool.add_vertex(corners[k])
    tool.generate_normals()
    var straps := MeshInstance3D.new()
    straps.name = "Webbing"
    straps.mesh = tool.commit()
    var leather := StandardMaterial3D.new()
    leather.cull_mode = BaseMaterial3D.CULL_DISABLED
    leather.roughness = .72
    leather.vertex_color_use_as_albedo = true
    straps.material_override = leather
    item.add_child(straps)

