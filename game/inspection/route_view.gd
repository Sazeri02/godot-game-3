## Pick a shot in the inspector and press F6. The bridge and ferry views
## use measured joins. No mesh is scaled to fit its neighbours.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Routes := preload("res://inspection/routes.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Motion := preload("res://inspection/motion.gd")

@export_enum("Cakes", "Sunburst", "Junction", "Grade crossing", "Riverton", "Lark", "Underpass", "Detour", "Landing", "Signal")
var view := "Cakes"
@export_range(0.0, 1.0, 0.01) var travel := 0.68
@export var shadows := true

# Model, lens position, focus, vertical FOV, floor, floor tint
const SHOTS := {
    "Cakes": [632, Vector3(6.06,4.031,2.019), Vector3(0.52,1.263,-5.394), 29.8, -0.219, "85805d"],
    "Sunburst": [654, Vector3(-9.72,6.464,21.41), Vector3(-0.271,2.389,5.689), 34.1, -1.019, "518686"],
    "Junction": [664, Vector3(-16.31,13.52,20.301), Vector3(0.63,0.56,1.934), 42.8, -0.29, "898765"],
    "Grade crossing": [694, Vector3(13.631,6.343,11.21), Vector3(2.591,1.63,0.415), 32.9, -0.29, "878167"],
    "Riverton": [697, Vector3(-5.65,4.81,17.06), Vector3(2.543,2.042,3.891), 31.6, -0.35, "868361"],
    "Lark": [718, Vector3(-22.916,13.913,18.1), Vector3(0,1.48,1.353), 29.7, -0.964, "56898a"],
    "Underpass": [677, Vector3(12.321,8.357,18.823), Vector3(0.21,3.116,2.059), 34.5, -0.166, "848365"],
    "Detour": [625, Vector3(-8.452,4.413,-13.268), Vector3(-0.842,1.615,-4.984), 33.85, -0.25, "8f8769"],
    "Landing": [717, Vector3(-13.487,7.978,-12.824), Vector3(0,0.996,0.357), 29.9, -2.314, "56898a"],
    "Signal": [696, Vector3(5.946,5.387,12.139), Vector3(0,3.879,1.483), 43.5, -0.337, "868361"],
}

var library: Library
var kit: Routes

func extend(first: Node3D, id: int, exit := "Out", entry := "In", allow_step := false) -> Node3D:
    var piece := kit.segment(id, true)
    first.get_parent().add_child(piece)
    if not kit.snap(first, piece, exit, entry, allow_step):
        push_error("Could not connect %s to %d at %s" % [first.name, id, exit])
    return piece

func tram(model: Node3D, z: float) -> void:
    var cabin := library.instance(336)
    model.add_child(cabin)
    cabin.position = Vector3(0, 0.0004, z)

func arrange(id: int) -> Node3D:
    var stage := Node3D.new()
    var model := kit.segment(id, true)
    if not model:
        stage.free()
        return null
    stage.add_child(model)
    match view:
        "Cakes":
            extend(model, 625)
            extend(model, 625, "In", "Out")
            kit.pickup(model, "Main", 3.56 + travel * 3.015, 210, 0.0, true)
        "Sunburst":
            var approach := extend(model, 625, "In", "Out", true)
            extend(model, 627, "Out", "In", true)
            for s in [-1.0, 1.0]:
                Architecture.slab(stage, "Bank", Vector3(0, -0.821, 20.79 * s), Vector3(80, 1.135, 26.25), Color("#849762"))
            kit.pickup(approach, "Main", 11.95 - travel * 3.39, 210, 0.0, true)
        "Junction":
            for i in 4:
                extend(model, 625, "Arm_%d" % i)
            for key in ["Arm_0_Arm_2", "Arm_1_Arm_3", "Arm_2_Arm_0", "Arm_3_Arm_1"]:
                var course: Dictionary = kit.record(model).courses[key]
                var frame := kit.sample(model, key, Routes.length(course) * lerpf(0.39, 0.62, travel))
                var car := kit.loads.loaded(1, 210) if key == "Arm_3_Arm_1" else library.instance([3, 4, 18][int(key[4])])
                model.add_child(car)
                car.transform = frame.translated(Vector3.UP * 0.0021)
        "Grade crossing":
            kit.pose(model, "Boom_E", travel * 83.0)
            tram(model, -0.373)
            kit.pickup(model, "Road", 1.493, 210, 1.319)
            extend(model, 625, "RoadIn")
            extend(model, 625, "RoadOut")
            extend(model, 690)
            extend(model, 690, "In")
        "Riverton":
            extend(model, 690, "In")
            extend(model, 690)
            tram(model, -1.445 + travel * 6.396)
        "Signal":
            tram(model, -5.789 + travel * 6.11)
            kit.aspect(model, "Up", "Halt" if travel < 0.4 else ("Caution" if travel < 0.7 else "Go"))
            extend(model, 690, "In")
            extend(model, 690)
        "Lark":
            extend(model, 717, "Handoff_1", "Out")
            for key in kit.record(model).laybys:
                kit.park(model, key, 210 if key == "Car_0" else 0)
            kit.pose(model, "Apron_0", travel * -84.0)
        "Underpass":
            extend(model, 625, "UpperIn")
            extend(model, 625, "UpperOut")
            extend(model, 625, "In")
            extend(model, 625)
            kit.pickup(model, "Main", 9.94 - 7.08 * travel, 210, -1.285, true)
            kit.pickup(model, "Upper", 2.245 + travel * 4.69, 303)
        "Detour":
            extend(model, 625, "In")
            extend(model, 725)
            var truck := kit.pickup(model, "Main", 8.154, 0, -1.024, true)
            var board := Workshop.new(library).couple(truck, 1, 729, -9.0)
            Motion.pose(board, library.assets[729], "Arrow", 180 if travel > 0.5 else 0)
        "Landing":
            extend(model, 625, "In", "Out")
            kit.pose(model, "Ramp", lerpf(-4.0, 22.0, travel))
    return stage

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and args[0] in SHOTS:
        view = args[0]
    if "--travel" in args:
        travel = clampf(args[args.find("--travel") + 1].to_float(), 0, 1)
    library = Library.new("--raw" not in args)
    kit = Routes.new(library)
    var shot: Array = SHOTS[view]
    var subject := arrange(shot[0])
    if not subject:
        push_error("Finish importing the GLBs before opening the route scene.")
        get_tree().quit(1)
        return
    add_child(subject)
    var apron := Architecture.slab(self, "Apron", Vector3(0, float(shot[4])-0.11, 0), Vector3(160, 0.22, 160), Color(shot[5]))
    apron.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("#d8f0ff")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color("#e6ecff")
    env.ambient_light_energy = 0.596
    env.tonemap_exposure = 0.862
    env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
    world.environment = env
    add_child(world)
    var camera := Camera3D.new()
    camera.fov = shot[3]
    camera.near = 0.10
    camera.far = 120.0
    add_child(camera)
    camera.position = shot[1]
    camera.look_at(shot[2])
    camera.current = true
    var sun := DirectionalLight3D.new()
    sun.light_color = Color("#ffedcf")
    sun.light_energy = 0.225
    sun.shadow_enabled = shadows
    sun.shadow_bias = 0.043
    sun.shadow_normal_bias = 1.05
    sun.directional_shadow_max_distance = 48.0
    add_child(sun)
    sun.position = Vector3(-5.4, 5.91, 8.51)
    sun.look_at(Vector3.ZERO)
    var bounce := DirectionalLight3D.new()
    bounce.light_energy = 0.105
    bounce.light_color = Color("#fff1e4")
    add_child(bounce)
    bounce.position = Vector3(2.7, 2.5, -1.4)
    bounce.look_at(Vector3.ZERO)
    get_viewport().msaa_3d = Viewport.MSAA_4X
    if "--still" in args:
        var path := args[args.find("--still") + 1]
        for i in 4:
            await RenderingServer.frame_post_draw
        get_tree().quit(get_viewport().get_texture().get_image().save_png(path))
