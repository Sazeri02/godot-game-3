## Shared outdoor staging. All cameras and lights are inspection aids.
extends Node3D

const Library := preload("res://inspection/library.gd")
const Street := preload("res://inspection/street.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Motion := preload("res://inspection/motion.gd")
const Routes := preload("res://inspection/routes.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Nature := preload("res://inspection/nature.gd")
const Meadow := preload("res://inspection/meadow.gdshader")
@export_range(0.0,1.0,.01) var pose := .57
@export var shadows := true
@export var at_night := false

var library: Library
var kit: Street
var routes: Routes
var forest: Nature
var frame: Array
var night := false
var ground := -.106
var rng := RandomNumberGenerator.new()
var planting := {}

func put(id: int,x: float,z: float,yaw := 0.0,y = null) -> Node3D:
    var item: Node3D
    if id>=860 and id<1020:
        item=kit.prop(id)
    elif id>=730 and id<860:
        if planting.has(id):
            item=planting[id].duplicate() as Node3D
        else:
            item=forest.plant(id)
            planting[id]=item
    else:
        item=library.instance(id)
    add_child(item)
    item.position = Vector3(x,ground if y==null else float(y),z)
    item.rotation_degrees.y=yaw
    var row := kit.record(item)
    if row.has("bulbs") and not row.has("states"):
        kit.lights(item,"On" if night else "Off",night)
    return item

func bank(ids: Array,x: float,z: float,w: float,d: float,n: int) -> void:
    for i in n:
        put(ids[rng.randi_range(0,ids.size()-1)],x+rng.randf_range(-w,w),z+rng.randf_range(-d,d),rng.randf_range(-180,180))

func street(id := 625, pickup := true, offset := 1.316, backward := true, cargo := 210) -> Node3D:
    var main := routes.segment(id)
    add_child(main)
    for side in ["In","Out"]:
        var last := main
        for i in 3:
            var piece := routes.segment(id)
            add_child(piece)
            routes.snap(last,piece,side,"Out" if side=="In" else "In")
            last=piece
        if side=="Out" and id in [625,626]:
            var slope := routes.segment(638)
            add_child(slope)
            routes.snap(last,slope)
    if pickup:
        var truck := routes.pickup(main,"Main",9.17-pose*6.35,cargo,offset,backward)
        if night and truck:
            Street.headlights(truck)
    return main

func verge() -> void:
    for s in [-1,1]:
        bank([746,751,731,735,745],s*17,-25,6,13,17)
        bank([766,763,776,791,765],s*6.68,-10,1.34,7.1,14)
        bank([790,791,792,775,777,782],s*4.15,-4,.37,11.89,52)
    put(485,-10.717,-13.219,57)
    put(487,11.591,-19.61,-53)
    put(497,6.429,-32.611,-12)
    bank([730,731,732,746,750],1.31,-57.451,26,8,38)
    put(826,-23.315,-61)
    put(820,9.315,-68)
    put(820,-6.43,-68)
    put(823,0,-34,0,-.21)

func illuminate(view: String, floor_height: float, args: PackedStringArray) -> void:
    var field := Architecture.slab(self, "Ground", Vector3(0,floor_height-.124,0), Vector3(251,.248,251), Color.WHITE)
    field.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var mat := ShaderMaterial.new()
    mat.shader = Meadow
    mat.set_shader_parameter("lo",Color(frame[3]))
    mat.set_shader_parameter("high",Color(frame[4]))
    mat.set_shader_parameter("wet", view in ["Gull","Minnow","Landing","LoonLake","Estuary","DeepSea","Millpond","IceShelf"])
    field.material_override=mat
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("b3dff7") if not night else Color("46558c")
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("e6edff") if not night else Color("a4a7dd")
    env.ambient_light_energy=.573 if not night else (.39 if view=="Kindling" else .22)
    env.tonemap_exposure=.874
    env.tonemap_mode=Environment.TONE_MAPPER_LINEAR
    env.fog_enabled=true
    env.fog_light_color=Color("b5e4f6") if not night else Color("343157")
    env.fog_density=.0042 if not night else .014
    env.fog_sky_affect=0.58
    world.environment=env
    add_child(world)
    var camera := Camera3D.new()
    camera.fov=frame[2]
    camera.near=.075
    camera.far=145
    add_child(camera)
    camera.position=frame[0]
    camera.look_at(frame[1])
    camera.current=true
    var sun := DirectionalLight3D.new()
    sun.light_color=Color("ffe9c9") if not night else Color("7ea8ee")
    sun.light_energy=.245 if not night else .071
    sun.shadow_enabled=shadows
    sun.shadow_bias=.027
    sun.shadow_normal_bias=.518
    sun.directional_shadow_max_distance=41.0
    add_child(sun)
    sun.position=Vector3(5.582,8.313,4.627) if view in ["Coffee","Collection","Bicycles"] else Vector3(-5.582,8.313,4.627)
    sun.look_at(Vector3.ZERO)
    var bounce := DirectionalLight3D.new()
    bounce.light_energy=.093 if not night else .025
    bounce.light_color=Color("fff5e4")
    add_child(bounce)
    bounce.position=Vector3(4.2,2.61,-2.419)
    bounce.look_at(Vector3.ZERO)
    backdrop(view,env,mat,sun,bounce)
    get_viewport().msaa_3d=Viewport.MSAA_4X
    if "--still" in args:
        var path := args[args.find("--still")+1]
        for i in 4:
            await RenderingServer.frame_post_draw
        get_tree().quit(get_viewport().get_texture().get_image().save_png(path))



## Let a collection change the air and ground while sharing camera setup.
func backdrop(_view: String, _env: Environment, _mat: ShaderMaterial, _sun: DirectionalLight3D, _bounce: DirectionalLight3D) -> void:
    pass

