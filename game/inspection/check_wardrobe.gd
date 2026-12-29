## Validates all legal actor and gear combinations, including both hands.
extends SceneTree

const Wardrobe = preload("res://inspection/wardrobe.gd")
var used := 0
var issues := 0
var packed := false


func get_model(r: Dictionary) -> Node3D:
    var path: String = "res://" + r.file.trim_prefix("game/")
    if packed:
        return load(path).instantiate() as Node3D
    var doc := GLTFDocument.new()
    var state := GLTFState.new()
    if doc.append_from_file(path, state) != OK:
        push_error("Cannot open " + path)
        return null
    return doc.generate_scene(state) as Node3D


func check(ok: bool, context: String) -> void:
    if not ok:
        push_error(context)
        issues += 1


func _initialize() -> void:
    call_deferred("inspect")


func inspect() -> void:
    packed = "--packed" in OS.get_cmdline_user_args()
    var records: Array = JSON.parse_string(FileAccess.get_file_as_string("res://catalog/10_people.json"))
    var clothing := {}
    for r in records:
        if r.has("mount"):
            clothing[r.name] = get_model(r)
    check(clothing.size() == 35, "wrong number of accessories")
    for r in records:
        if not r.has("avatar_scale"):
            continue
        if "--draft" in OS.get_cmdline_user_args() and not r.has("grasp"):
            continue
        var actor := get_model(r)
        root.add_child(actor)
        # The check deliberately moves the root, then poses the upper body.
        actor.position = Vector3(2, 4, 5)
        actor.rotation.y = 0.48
        var chest := actor.find_child("Chest", true, false) as Node3D
        chest.rotation.x = 0.13
        for item in records:
            if not item.has("mount"):
                continue
            var slots := [item.mount]
            if item.has("alternative"):
                slots.append(item.alternative)
            for slot in slots:
                var prop := clothing[item.name].duplicate(0) as Node3D
                var label: String = r.name + " / " + item.name + " / " + slot
                var previous := {}
                var hand: Dictionary = r.get("grasp",{}).get(slot,{})
                for key in hand.get("turns",{}):
                    var joint := actor.find_child(key,true,false) as Node3D
                    previous[joint]=joint.transform
                var ok := Wardrobe.equip(actor, r, prop, item, slot)
                check(ok, label)
                if not ok:
                    prop.free()
                    continue
                var mount := actor.find_child("Mount_" + slot, true, false) as Node3D
                if slot=="Back" and r.has("shoulder_web"):
                    var straps:=prop.get_node_or_null("Webbing") as MeshInstance3D
                    check(straps!=null and straps.mesh.get_faces().size()==840,label+" straps")
                check(prop.global_position.is_equal_approx(mount.global_position), label)
                check(is_equal_approx(prop.global_basis.get_scale().x, float(r.avatar_scale)), label)
                if not hand.is_empty():
                    var p := Vector3(hand.goal[0],hand.goal[1],hand.goal[2])
                    var target := chest.to_global(p - Vector3(r.pivots.Chest[0],r.pivots.Chest[1],r.pivots.Chest[2]))
                    check(target.distance_to(prop.global_position)<.0001,label+" wrist drift")
                    var yaw := float(item.get("turn_left",0)) if slot=="Grip_L" else 0.0
                    var b := chest.global_basis * Basis(Vector3.UP,deg_to_rad(yaw))
                    check(b.get_rotation_quaternion().angle_to(prop.global_basis.orthonormalized().get_rotation_quaternion())<.002,label+" shaft tilt")
                var orig := actor.find_child(Wardrobe.SLOTS[slot], true, false) as Node3D
                if orig:
                    check(not orig.visible, label + " original still visible")
                Wardrobe.clear_slot(actor, slot)
                check(mount.get_child_count() == 0, label + " old item remains")
                if orig:
                    check(orig.visible, label + " original not restored")
                for key in previous:
                    check(key.transform.is_equal_approx(previous[key]),label+" pose not restored")
                used += 1
        actor.free()
    for obj in clothing.values():
        obj.free()
    if "--draft" in OS.get_cmdline_user_args():
        check(used >= 47 and used % 47 == 0, "incomplete draft")
    else:
        check(used == 2350, "incomplete fit test")
    print("WARDROBE ", used, " fits, ", issues, " errors")
    quit(0 if issues == 0 else 1)

