## Headless smoke test for all F6 pairs. With a display, use
## -- --capture /absolute/folder --ids 1390,1406,1416,1431,1436,1443,1450,1459,1476
## to save stills as PNG files. Add --raw to read GLBs before editor import.
extends SceneTree

const View := preload("res://inspection/wreckage_view.gd")
const Scene := preload("res://inspection/wreckage_view.tscn")
var checks := 0
var errors := 0

func _initialize() -> void:
    _run.call_deferred()

func check(pass_test: bool, what) -> void:
    checks += 1
    if not pass_test:
        errors += 1
        printerr("Impact viewer ", what)

func _run() -> void:
    var args := OS.get_cmdline_user_args()
    var output := ""
    if "--capture" in args:
        output = args[args.find("--capture") + 1]
        if DisplayServer.get_name() == "headless":
            printerr("Use a display to capture frames")
            quit(1)
            return
    var ids: Array[int] = []
    if "--ids" in args:
        for id in args[args.find("--ids") + 1].split(","):
            ids.append(id.to_int())
    else:
        for id in range(View.FIRST, View.FIRST + View.COUNT):
            ids.append(id)
    var view := Scene.instantiate() as View
    view.moving = false
    view.damage_id = ids.front()
    root.add_child(view)
    for id in ids:
        if id != view.damage_id:
            view.visit(id)
        check(view.damage_id == id and view.row.id == id, [id, "id"])
        check(view.scene_before.is_inside_tree() and view.scene_after.is_inside_tree(), [id, "models"])
        check(view.camera.current and view.camera.global_transform.is_finite(), [id, "camera"])
        check((id in View.HIGHLIGHTS and view.dressed) == (not view.cast.is_empty()), [id, "story"])
        for before in [true, false]:
            view.swap(before)
            view.moving = false
            check(view.scene_before.visible == before and view.scene_after.visible != before, [id, "swap"])
            for t in [0.0, 0.23, 0.62, 0.93, 1.0, 1.64, 2.7 * view.pose]:
                view.elapsed = t
                view._pose()
                for actor in view.cast:
                    check(actor.is_inside_tree() and actor.global_transform.is_finite(), [id, "actor"])
        if not output.is_empty():
            if "--intact" in args:
                view.swap(true)
                view.moving = false
            view.label.visible = false
            for i in 3:
                await RenderingServer.frame_post_draw
            var file := output.path_join("%04d.png" % id)
            check(root.get_texture().get_image().save_png(file) == OK, [id, "PNG capture"])
            print(file)
        await process_frame
    view.free()
    print("Book 15 viewer  ", ids.size(), " pairs  ", checks, " checks  ", errors, " errors")
    quit(1 if errors else 0)
