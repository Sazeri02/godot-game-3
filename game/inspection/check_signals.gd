## Sample the lens centres after the renderer's colour conversion and lighting.
## Run with a real display, a 16:10 viewport and the Compatibility renderer.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Street := preload("res://inspection/street.gd")
var errors := 0
var observations := 0

func _init() -> void:
    call_deferred("run")

func sample(rgb: Color, wanted: String) -> void:
    var ok := false
    match wanted:
        "Red": ok = rgb.r>.81 and rgb.g<.44 and rgb.b<.43
        "Amber": ok = rgb.r>.78 and rgb.g>.48 and rgb.b<.43
        "Green": ok = rgb.g>.79 and rgb.r<.45 and rgb.b<.81
        "Off": ok = maxf(rgb.r,maxf(rgb.g,rgb.b))<.44
    observations += 1
    if not ok:
        push_error("Expected %s got %s" % [wanted,rgb])
        errors += 1

func run() -> void:
    if DisplayServer.get_name()=="headless":
        push_error("This test requires a rendered viewport.")
        quit(1)
        return
    var args := OS.get_cmdline_user_args()
    var kit := Street.new(Library.new("--raw" not in args))
    var ground := Node3D.new()
    root.add_child(ground)
    var env := WorldEnvironment.new()
    env.environment=Environment.new()
    env.environment.background_mode=Environment.BG_COLOR
    env.environment.background_color=Color("9fc6d3")
    env.environment.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.environment.ambient_light_color=Color("d0e0f1")
    env.environment.ambient_light_energy=.543
    ground.add_child(env)
    var sun := DirectionalLight3D.new()
    sun.light_color=Color("fff1ca")
    sun.light_energy=.19
    sun.rotation_degrees=Vector3(-32,21,0)
    ground.add_child(sun)
    var camera := Camera3D.new()
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.size=1.941
    ground.add_child(camera)
    camera.current=true
    root.msaa_3d=Viewport.MSAA_4X
    for id in [884,885]:
        var actors: Array[Node3D] = []
        var y := 3.53 if id==884 else 5.432
        camera.position=Vector3(0,y,5.1)
        var expected := {}
        for j in 3:
            var signal_post := kit.prop(id)
            actors.append(signal_post)
            ground.add_child(signal_post)
            signal_post.position.x=(j-1)*1.029-(1.781 if id==885 else 0.0)
            var state: String = ["Stop","Wait","Go"][j]
            kit.lights(signal_post,state,false)
            for data in kit.record(signal_post).bulbs:
                if data.channel in ["Wait","Cross"] or data.anchor.begins_with("Far"):
                    continue
                var mount := Street.marker(signal_post,data.anchor)
                var point := camera.unproject_position(mount.global_position)
                expected[point] = data.channel if data.channel in kit.record(signal_post).states[state] else "Off"
        for i in 4:
            await RenderingServer.frame_post_draw
        var image := root.get_texture().get_image()
        for point: Vector2 in expected:
            var pixel := Vector2i(point*Vector2(image.get_size())/root.get_visible_rect().size)
            sample(image.get_pixelv(pixel),expected[point])
        if "--out" in args:
            image.save_png(args[args.find("--out")+1]+str(id)+".png")
        for actor in actors:
            actor.free()
    ground.free()
    print("Signals %d samples | %d errors" % [observations,errors])
    quit(int(errors>0 or observations!=18))

