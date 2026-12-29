## Exercise the F6 viewer. Optional --capture output contains viewport pixels only.
extends SceneTree

const View := preload("res://inspection/keepsakes_view.gd")
const Scene := preload("res://inspection/keepsakes_view.tscn")

var checked := 0
var errors := 0


func _initialize() -> void:
    _run.call_deferred()


func check(ok: bool, why: String) -> void:
    checked += 1
    if not ok:
        errors += 1
        push_error(why)


func _run() -> void:
    var args := OS.get_cmdline_user_args()
    var destination := ""
    if "--capture" in args:
        if DisplayServer.get_name() == "headless":
            push_error("A rendering display is required to capture frames")
            quit(1)
            return
        destination = args[args.find("--capture")+1]
    var ids: Array[int] = []
    if "--ids" in args:
        for id in args[args.find("--ids")+1].split(","):
            ids.append(int(id))
    else:
        for id in range(View.FIRST, View.FIRST + View.COUNT):
            ids.append(id)
    var view := Scene.instantiate() as View
    view.moving = false
    view.selection = ids[0]
    root.add_child(view)
    for id in ids:
        if view.selection != id:
            view.visit(id)
        var label := "Prize " + str(id)
        check(view.model and view.model.is_inside_tree(), label + " missing from tree")
        check(int(view.prizes.record(view.model).id) == id, label + " wrong selection")
        check(view.display.has(view.model), label + " motion")
        for t in [0.0,.761,1.4,3.18,6.91,.324]:
            view.show_time(t)
            for model in view.display:
                check(model.global_transform.is_finite(), label + " invalid placement")
        var row := view.prizes.record(view.model)
        var local_center := (view.db.vector(row.minimum) + view.db.vector(row.maximum)) * .5
        for close in [false, true]:
            view.close_up = close
            view._set_view()
            check(view.camera.current, label + " camera")
            check(view.camera.is_position_in_frustum(view.model.to_global(local_center)), label + " off-screen " + ("detail" if close else "room"))
            if not destination.is_empty() and (not "--wide" in args or not close) and (not "--close" in args or close):
                view.label.visible = false
                for i in 2:
                    await RenderingServer.frame_post_draw
                var file := destination.path_join("%04d%s.jpg" % [id, "-detail" if close else ""])
                check(root.get_texture().get_image().save_jpg(file, .96) == OK, label + " capture")
                print(file)
        await process_frame
    view.free()
    print("%d prize views | %d checks | %d errors" % [ids.size(), checked, errors])
    quit(1 if errors else 0)
