## Select a camera on the scene root and press F6 to see the assembled GLBs.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Rooms := preload("res://inspection/rooms.gd")

@export_enum("Repair", "Bench", "Arrival", "Dispatch", "Service", "Stores", "Posts", "High bay")
var view := "Repair"
@export var lights := true
@export var shadows := true

const SHOTS := {
    "Repair": ["repair", Vector3(-4.379,1.966,4.071),Vector3(0.16,1.303,0.071),51],
    "Bench": ["repair", Vector3(-2.02,1.84,1.53),Vector3(-5.11,1.295,-0.189),46],
    "Arrival": ["barn", Vector3(3.26,1.92,5.11),Vector3(-1.44,1.62,-1.05),49],
    "Dispatch": ["dispatch", Vector3(1.16,1.975,3.035),Vector3(0,1.666,0),54],
    "Service": ["service", Vector3(3.84,2.77,5.646),Vector3(-0.3,1.19,0.16),34],
    "Stores": ["stores", Vector3(2.543,2.659,5.499),Vector3(0,0.924,0.041),34],
    "Posts": ["posts", Vector3(5,2.581,6.605),Vector3(0,1.77,0.029),32],
    "High bay": ["high_bay", Vector3(14.15,7.495,17.26),Vector3(0,3.5,0),33],
}

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if not args.is_empty() and args[0] in SHOTS:
        view = args[0]
    var shot: Array = SHOTS[view]
    var loader := Library.new()
    var room := Rooms.new(loader).assemble(shot[0], lights)
    if not room:
        push_error("Unable to assemble the workshop. Finish importing the GLBs first.")
        return
    add_child(room)
    var sky := WorldEnvironment.new()
    var env := Environment.new()
    var indoors: bool = shot[0] in ["repair", "barn"]
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("#d6edf7") if indoors else Color("#efddc5")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color("#e5edff")
    env.ambient_light_energy = 0.71
    env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
    sky.environment = env
    add_child(sky)
    var camera := Camera3D.new()
    camera.fov = shot[3]
    camera.near = 0.045
    camera.far = 65
    add_child(camera)
    camera.position = shot[1]
    camera.look_at(shot[2])
    camera.current = true
    var sun := DirectionalLight3D.new()
    sun.light_energy = 1.36
    sun.light_color = Color("#ffe4bd")
    sun.shadow_enabled = shadows
    sun.directional_shadow_max_distance = 35
    add_child(sun)
    sun.position = Vector3(-5.08,3.4,2.46) if indoors else Vector3(-2.8,4.5,3.66)
    sun.look_at(Vector3.ZERO)
    var bounce := DirectionalLight3D.new()
    bounce.light_energy = 0.78
    bounce.light_color = Color("#fff0e1")
    add_child(bounce)
    bounce.position = Vector3(-4.1,2.75,3.2) if indoors else Vector3(1,2,-3)
    bounce.look_at(Vector3.ZERO)
    get_viewport().msaa_3d = Viewport.MSAA_4X
    if args.size() >= 3 and args[1] == "--still":
        for i in 4:
            await RenderingServer.frame_post_draw
        var code := get_viewport().get_texture().get_image().save_png(args[2])
        get_tree().quit(code)
