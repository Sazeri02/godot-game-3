## Cycle the destination inspector exactly as the player would, including
## all fleet, receiver and actor attachments. Run with -- --raw to read GLB.
extends SceneTree

const View := preload("res://inspection/landmark_view.gd")
const Scene := preload("res://inspection/landmark_view.tscn")

var checked := 0
var errors := 0

func _initialize() -> void:
    _run.call_deferred()

func _check(passed: bool, id: int, reason: String) -> void:
    checked += 1
    if not passed:
        push_error("%04d %s" % [id, reason])
        errors += 1

func _run() -> void:
    var args := OS.get_cmdline_user_args()
    var destination := ""
    if "--capture" in args:
        if DisplayServer.get_name() == "headless":
            push_error("Use a display to capture frames")
            quit(1)
            return
        destination = args[args.find("--capture") + 1]
    var ids: Array[int] = []
    if "--ids" in args:
        for number in args[args.find("--ids") + 1].split(","):
            ids.append(number.to_int())
    else:
        for id in range(View.FIRST, View.FIRST + View.COUNT):
            ids.append(id)
    var view := Scene.instantiate() as View
    view.moving = false
    view.landmark = ids[0]
    root.add_child(view)
    for id in ids:
        if view.landmark != id:
            view.visit(id)
        _check(int(view.row.id) == id and view.model.is_inside_tree(), id, "not loaded")
        _check(view.camera != null and view.camera.current, id, "camera")
        var has_item := view.row.has("receive")
        _check(has_item == is_instance_valid(view.item), id, "item")
        if has_item:
            _check(view.item.get_parent().name == "Mount_" + str(view.row.receive.slot), id, "wrong berth")
        var has_vehicle := view.row.has("landmark_lane") or view.row.has("jump_course")
        _check(has_vehicle == is_instance_valid(view.vehicle), id, "vehicle")
        for t in [0.0, 4.52, 7.41, 8.36, 8.7, 9.62, 12.91, 13.0, View.PERIOD * view.pose]:
            view.elapsed = t
            view._advance()
            for node: Node3D in [view.model, view.item, view.vehicle, view.camera]:
                if node:
                    _check(node.global_transform.is_finite(), id, "invalid transform")
        for actor in view.cast:
            _check(actor.is_inside_tree() and actor.global_transform.is_finite(), id, "resident")
        if not destination.is_empty():
            view.label.visible = false
            for i in 2:
                await RenderingServer.frame_post_draw
            var file := destination.path_join("%04d.png" % id)
            _check(root.get_texture().get_image().save_png(file) == OK, id, "capture")
            print(file)
        await process_frame
    view.free()
    print("%d destinations, %d checks, %d errors" % [ids.size(), checked, errors])
    quit(1 if errors else 0)
