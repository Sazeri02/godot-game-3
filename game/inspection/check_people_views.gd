## Exercise all inspection setups in Godot after editor import.
extends SceneTree

const Shots := preload("res://inspection/people_view.gd")
const Stage := preload("res://inspection/people_view.tscn")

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
        var actors:=stage.residents.duplicate()
        if stage.driver:
            actors.append(stage.driver.actor)
        if not stage.get_viewport().get_camera_3d() or actors.is_empty():
            failures.append(title)
        for step in 17:
            stage.sample(step/16.0)
            for actor: Node3D in actors:
                var row:=stage.cast.record(actor)
                catalogue[int(row.id)] = true
                if not actor.global_transform.is_finite() or not actor.is_visible_in_tree():
                    failures.append([title,row.id,step])
                frames += 1
        stage.free()
        await process_frame
    for id in range(1065,1115):
        if not catalogue.has(id):
            failures.append(id)
    print("Town portraits ",Shots.SHOTS.size()," views | ",catalogue.size()," models | ",frames," animated poses | failures ",failures)
    quit(0 if failures.is_empty() else 1)
