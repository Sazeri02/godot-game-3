## Validate actual parent and rest transforms using all listed vehicle / load pairs.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Fit := preload("res://inspection/loadout.gd")
const Motion := preload("res://inspection/motion.gd")
var errors := 0
var checked := 0

func _initialize() -> void:
    var catalog := Library.new("--packed" in OS.get_cmdline_user_args())
    var index := Fit.new()
    var loads := {}
    for key in index.table:
        var id := int(key)
        var body := catalog.instance(id)
        var vehicle: Dictionary = catalog.assets[id]
        var reference := Library.vector(vehicle.anchors.Deck)
        for entry in index.table[key]:
            var code := int(entry)
            if not loads.has(code):
                loads[code] = catalog.instance(code)
            var payload := loads[code] as Node3D
            var meta: Dictionary = catalog.assets[code]
            var fit := index.lookup(id,code)
            if not index.mount(body,id,payload,meta):
                printerr("Cannot place ", id, " + ", code)
                errors += 1
                continue
            var pose := Motion.transform_in_asset(body,payload)
            var lo := Library.vector(meta.minimum)
            var hi := Library.vector(meta.maximum)
            var center := (hi + lo) / 2.0
            center.y = lo.y
            var target := reference + Vector3(0,0,float(fit[1]))
            if (pose * center).distance_to(target) > 0.0001 or absf(pose.basis.determinant()-1.0)>0.0001:
                printerr("Alignment ", id, " + ", code)
                errors += 1
            for x in [lo.x,hi.x]:
                for z in [lo.z,hi.z]:
                    var relative := pose * Vector3(x,lo.y,z) - reference
                    if absf(relative.x)*2.0 > float(vehicle.deck_m[0]) or absf(relative.z)*2.0 > float(vehicle.deck_m[1]):
                        printerr("Footprint ", id, " + ", code)
                        errors += 1
            checked += 1
            payload.get_parent().remove_child(payload)
        body.free()
    for root in loads.values():
        root.free()
    print("PLACED ", checked, " PAIRS | ", errors, " ERRORS")
    quit(0 if errors == 0 and checked > 0 else 1)

