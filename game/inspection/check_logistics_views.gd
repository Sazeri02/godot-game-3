## Exercise each station in the interactive viewer. Optional --capture saves
## the displayed frame for each selected station in an existing directory.
extends SceneTree

const View := preload("res://inspection/logistics_view.gd")
const Scene := preload("res://inspection/logistics_view.tscn")

var checked := 0
var errors := 0

func _initialize() -> void:
    _run.call_deferred()

func _check(passed: bool,id: int,why: String) -> void:
    checked += 1
    if not passed:
        push_error("%04d %s" % [id,why])
        errors += 1

func _run() -> void:
    var args := OS.get_cmdline_user_args()
    var out := ""
    if "--capture" in args:
        if DisplayServer.get_name()=="headless":
            push_error("A display is required to save a frame.")
            quit(1)
            return
        out = args[args.find("--capture")+1]
    var ids: Array[int] = []
    if "--ids" in args:
        for key in args[args.find("--ids")+1].split(","):
            ids.append(key.to_int())
    else:
        for id in range(View.Bays.FIRST,View.Bays.LAST+1):
            ids.append(id)
    var view := Scene.instantiate() as View
    view.moving = false
    view.station_id = ids[0]
    root.add_child(view)
    for id in ids:
        if view.station_id!=id:
            view.visit(id)
        _check(int(view.row.id)==id and view.model.is_inside_tree(),id,"incorrect station")
        _check(view.camera!=null and view.camera.current,id,"camera")
        _check(view.row.has("example_load")==is_instance_valid(view.item),id,"cargo")
        _check(view.driver.actor.is_inside_tree(),id,"driver")
        _check(not view.cast.is_empty(),id,"crew")
        var a := view.vehicle.global_transform
        var b := view.item.global_transform if view.item else Transform3D.IDENTITY
        for phase in [.0,.185,.375,.43,.51,.661,.746,.831,.964,1.,view.home_phase]:
            view.elapsed = phase * View.PERIOD
            view._advance()
            for node: Node3D in [view.model,view.item,view.vehicle,view.camera]:
                if node:
                    _check(node.global_transform.is_finite(),id,"invalid transform")
            if view.item:
                var truck := view.vehicle.is_ancestor_of(view.item)
                if phase==.0:
                    _check(truck==(id==1500),id,"initial position")
                elif phase==.661:
                    _check(truck==(id!=1500),id,"handoff failed")
        _check(a.is_equal_approx(view.vehicle.global_transform),id,"parking changed")
        if view.item:
            _check(b.is_equal_approx(view.item.global_transform),id,"load changed")
        for actor in view.cast:
            _check(actor.is_inside_tree() and actor.global_transform.is_finite(),id,"crew transforms")
        for pet in view.fish:
            _check(pet!=null and pet.is_inside_tree(),id,"aquarium")
        for stream in view.jets:
            _check(stream.is_inside_tree() and stream.global_transform.is_finite(),id,"water")
        if not out.is_empty():
            view.label.visible = false
            for i in 2:
                await RenderingServer.frame_post_draw
            var file := out.path_join("%04d.png" % id)
            _check(root.get_texture().get_image().save_png(file)==OK,id,"save")
            print(file)
        await process_frame
    view.free()
    print("%d stations, %d checks, %d errors" % [ids.size(),checked,errors])
    quit(1 if errors else 0)
