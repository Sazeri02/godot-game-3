## Verify raw and editor-imported instances do not share pose state.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Water := preload("res://inspection/liquid.gd")

func _initialize() -> void:
    var db := Library.new("--packed" in OS.get_cmdline_user_args())
    var n := 0
    var poses := 0
    var problems := []
    for id in db.assets:
        var entry: Dictionary = db.assets[id]
        if not entry.has("liquid"):
            continue
        n += 1
        var a := db.instance(id)
        var b := db.instance(id)
        var spec: Dictionary = entry.liquid
        var mesh := a.find_child(spec.node, true, false) as MeshInstance3D
        var other := b.find_child(spec.node, true, false) as MeshInstance3D
        var old := mesh.get_active_material(0)
        var half := Vector2(spec.dimensions[0],spec.dimensions[1])*0.5
        var max_rise := float(spec.max_rise)
        for x in range(-2,3):
            for y in range(-2,3):
                poses += 1
                if not Water.tilt(a,entry,Vector2(x,y)):
                    problems.append(str(id)+" setup")
                    continue
                if other.has_meta("liquid_materials") or other.get_surface_override_material(0):
                    problems.append(str(id)+" shared materials")
                var all: Array[MeshInstance3D] = [mesh]
                if spec.has("crest"):
                    all.append(a.find_child(spec.crest,true,false))
                for part in all:
                    for i in part.mesh.get_surface_count():
                        var mat := part.get_surface_override_material(i) as ShaderMaterial
                        if not mat or mat.shader != Water.WATER:
                            problems.append(str(id)+" missing shader")
                            continue
                        var grade: Vector2 = mat.get_shader_parameter("grade")
                        var rise := absf(grade.x*half.x)+absf(grade.y*half.y)
                        if rise > max_rise+0.00001 or (x*x+y*y>0 and rise<0.0001):
                            problems.append(str(id)+" unbounded rise")
        Water.reset(a)
        if mesh.get_active_material(0) != old:
            problems.append(str(id)+" reset")
        a.free()
        b.free()
    print("WATER ",n," MODELS | ",poses," POSES | ",problems.size()," ERRORS")
    if not problems.is_empty():
        print(problems.slice(0,5))
    quit(0 if problems.is_empty() and n>0 else 1)
