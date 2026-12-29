## Instantiate the complete inspection setups after editor import.
extends SceneTree

const Shots := preload("res://inspection/animal_view.gd")
const Stage := preload("res://inspection/animal_view.tscn")

func _init() -> void:
    call_deferred("verify")

func verify() -> void:
    var catalogue := {}
    var failures := []
    var frames := 0
    for title: String in Shots.SHOTS:
        var stage := Stage.instantiate() as Shots
        stage.view = title
        stage.demonstrate = false
        root.add_child(stage)
        if not stage.get_viewport().get_camera_3d() or stage.residents.is_empty():
            failures.append(title)
        for spec in stage.residents:
            var actor: Node3D = spec[0]
            var row: Dictionary = spec[1]
            catalogue[int(row.id)] = true
            for step in 17:
                stage.sample(spec,step/4.0)
                if not actor.global_transform.is_finite() or not actor.is_visible_in_tree():
                    failures.append([title,row.id,step])
                frames += 1
        stage.free()
        await process_frame
    for id in range(1020,1065):
        if not catalogue.has(id):
            failures.append(id)
    print("Wildlife studies ",Shots.SHOTS.size()," views | ",catalogue.size()," models | ",frames," animated poses | failures ",failures)
    quit(0 if failures.is_empty() else 1)

