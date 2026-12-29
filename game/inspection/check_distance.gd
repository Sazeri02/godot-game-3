## Generate one or more distance meshes before running this opt-in test.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Distance := preload("res://inspection/distance.gd")

func _initialize() -> void:
    var db := Library.new("--packed" in OS.get_cmdline_user_args())
    var total := 0
    var paired := 0
    var problems := []
    var full := 0
    var reduced := 0
    for id in db.assets:
        var entry: Dictionary = db.assets[id]
        if not Distance.exists(entry,db.packed):
            continue
        total += 1
        var model := db.instance(id)
        if not model:
            problems.append(str(id)+" source")
            continue
        var meshes := model.find_children("*","MeshInstance3D",true,false)
        var range_m := Distance.meters(entry,1080.0,55.0)
        var n := Distance.apply(model,entry,range_m,db.packed)
        if n == 0 or n != meshes.size() or Distance.apply(model,entry,range_m,db.packed) != 0:
            problems.append(str(id)+" setup")
            model.free()
            continue
        paired += n
        for hi in meshes:
            var low := hi.get_node_or_null("Distant") as MeshInstance3D
            if not low or low.transform != Transform3D.IDENTITY or not is_equal_approx(hi.visibility_range_end,range_m) or not is_equal_approx(low.visibility_range_begin,range_m):
                problems.append(str(id)+" switch")
                continue
            if hi.mesh.has_meta("ddi_srgb") != low.mesh.has_meta("ddi_srgb"):
                problems.append(str(id)+" colour space")
            if low.custom_aabb != hi.get_aabb():
                problems.append(str(id)+" bounds")
            for i in hi.mesh.get_surface_count():
                if low.get_active_material(i) != hi.get_active_material(i):
                    problems.append(str(id)+" materials")
                var a: int = hi.mesh.surface_get_array_index_len(i)
                var b: int = low.mesh.surface_get_array_index_len(i)
                if b < 3 or b > a:
                    problems.append(str(id)+" triangles")
                full += a
                reduced += b
        Distance.remove(model)
        if model.find_children("*","MeshInstance3D",true,false).size()!=meshes.size() or model.has_meta(Distance.META):
            problems.append(str(id)+" cleanup")
        model.free()
    print("DISTANCE ",total," MODELS | ",paired," PARTS | ",int(full/3.0)," -> ",int(reduced/3.0)," TRIS | ",problems.size()," ERRORS")
    if not problems.is_empty():
        print(problems.slice(0,8))
    quit(0 if problems.is_empty() and total>0 and full>reduced else 1)
