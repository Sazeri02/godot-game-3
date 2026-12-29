## Press F6. Select a view and an opening or travel fraction on the scene root.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Passages := preload("res://inspection/passages.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Motion := preload("res://inspection/motion.gd")

@export_enum("Miette", "Creamery", "Fire station", "Chamber", "Boat shed", "Parcels", "Telescope", "Atrium", "Workshop", "Cottage", "Freight kit")
var view := "Miette"
@export_range(0.0, 1.0, 0.01) var travel := 0.72
@export var shadows := true

const SHOTS := {
    "Miette": [517, Vector3(-4.13,4.73,17.38), Vector3(0.713,2.749,4.1), 35.25],
    "Creamery": [546, Vector3(9.13,5.09,15.477), Vector3(1.75,2.7,6.59), 35],
    "Fire station": [590, Vector3(-11.76,6.422,27.8), Vector3(0.63,5.482,6.15), 44],
    "Chamber": [587, Vector3(10.327,7.89,25.397), Vector3(-0.121,3.72,9.248), 35],
    "Boat shed": [570, Vector3(11.141,6.827,24.473), Vector3(-0.6,3.384,10.776), 31.6],
    "Parcels": [547, Vector3(-13.45,9.891,26.88), Vector3(-0.5,3.76,8.1), 37],
    "Telescope": [583, Vector3(11.661,14.714,18.068), Vector3(0,8.072,0), 34],
    "Atrium": [564, Vector3(15.076,10.115,23.44), Vector3(0,9.886,3.55), 48],
    "Workshop": [530, Vector3(-9.11,4.313,18.77), Vector3(-1,2.99,3.418), 32],
    "Cottage": [0, Vector3(10.183,8.176,20.419), Vector3(0,4.899,1.975), 43.0],
    "Freight kit": [0, Vector3(8.419,7.756,15.77), Vector3(0,2.727,2.473), 38],
}

var library: Library
var passages: Passages

func arrange(id: int) -> Node3D:
    var kit := Architecture.new(library)
    if view == "Cottage":
        return kit.cottage(travel)
    if view == "Freight kit":
        var wall := kit.goods_room()
        if wall:
            passages.berth(wall.get_node("Landing"), 621, "Dock_1", travel)
        return wall
    var model := passages.building(id)
    if not model:
        return null
    var record: Dictionary = library.assets[id]
    match view:
        "Miette":
            Passages.aperture(model, record, "Entry", travel)
            var cake := passages.loaded(1, 210)
            model.add_child(cake)
            cake.position = Vector3(0.631, 0.0021, 6.478)
            cake.rotation_degrees.y = 77.0
            # Neighbours on the same street, with a clear kerb for the truck.
            for place in [[520, -9.47, -0.28], [522, 8.61, -1.07]]:
                var neighbour := passages.building(place[0])
                if neighbour:
                    neighbour.position = Vector3(place[1], 0, place[2])
                    model.add_child(neighbour)
            for i in range(-10, 11):
                var paving := Color("#a59882") if i % 2 == 0 else Color("#a3947d")
                Architecture.slab(model, "Paving", Vector3(1.241 * i, 0.044, 3.812), Vector3(1.235, 0.092, 1.38), paving)
                Architecture.slab(model, "Kerb", Vector3(1.241 * i, 0.047, 4.521), Vector3(1.232, 0.095, 0.093), Color("#a29c8e"))
        "Chamber":
            Motion.pose(model, record, "Latch", 175)
            passages.chamber_lift(model, travel)
        "Creamery", "Parcels":
            for lane in record.berths:
                passages.berth(model, id, lane, travel)
        "Boat shed":
            Passages.aperture(model, record, "Entry")
            var rig := passages.fishing_boat(model)
            if rig:
                rig.position.z += travel * 14.0
        "Fire station":
            for key in record.stalls:
                passages.park(model, id, key, 0, false, 11.35 * travel)
        "Telescope":
            Passages.aim(model, record, 0, -45.0 + 110.0 * travel, 24.0 + 44.0 * travel)
        "Atrium":
            Passages.floor_stop(model, record, roundi(travel * 4.0))
        "Workshop":
            passages.cake_run(model, id, "Service_0", travel, true)
            Passages.aperture(model, record, "Service_1", 1.0 - travel)
    return model

func _ready() -> void:
    var args := OS.get_cmdline_user_args()
    if args.size() and args[0] in SHOTS:
        view = args[0]
    if "--travel" in args:
        travel = clampf(args[args.find("--travel") + 1].to_float(), 0, 1)
    library = Library.new("--raw" not in args)
    passages = Passages.new(library)
    var shot: Array = SHOTS[view]
    var subject := arrange(shot[0])
    if not subject:
        push_error("Finish importing the GLBs before opening the building scene.")
        get_tree().quit(1)
        return
    add_child(subject)
    var ground := Color("#888984")
    if view == "Cottage" or view == "Miette":
        ground = Color("#8e7c65")
    var apron := Architecture.slab(self, "Apron", Vector3(0, -0.112, 0), Vector3(160, 0.22, 160), ground)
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
