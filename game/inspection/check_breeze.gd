## Pixel test in a real viewport, including software OpenGL on a virtual display.
## Three samples per species. Compare original, unbent and wind-posed silhouettes.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Nature := preload("res://inspection/nature.gd")

var kit: Nature
var studio: Node3D
var camera: Camera3D
var failures := 0
var tested := 0

func _init() -> void:
    call_deferred("run")

func grab() -> Image:
    for i in 2:
        await RenderingServer.frame_post_draw
    return root.get_texture().get_image()

func compare(id: int, normal: Image, still: Image, bent: Image) -> void:
    var pixels := 0
    var color_error := 0.0
    var change := 0
    var sky := normal.get_pixel(0,0)
    for j in normal.get_height():
        for i in normal.get_width():
            var a := normal.get_pixel(i,j)
            var b := still.get_pixel(i,j)
            var c := bent.get_pixel(i,j)
            if a != sky:
                pixels += 1
                color_error += absf(a.r-b.r)+absf(a.g-b.g)+absf(a.b-b.b)
            if absf(c.r-b.r)+absf(c.g-b.g)+absf(c.b-b.b) > 0.087:
                change += 1
    color_error /= 3.0 * maxi(1,pixels)
    print("Breeze %d, %d pixels, mean colour deviation %.4f, changed %d" % [id,pixels,color_error,change])
    tested += 1
    if pixels < 160 or color_error > .085 or change < 12:
        failures += 1
        push_error("Wind batch differs at rest or shows no deflection for %d" % id)

func sample(id: int) -> void:
    var row: Dictionary = kit.library.assets[id]
    var individual := kit.plant(id)
    var group := kit.batch(id,[Transform3D.IDENTITY],false,true,415)
    for item in group.find_children("*","MultiMeshInstance3D",true,false):
        item.multimesh.set_instance_custom_data(0, Color(.43,1,0,1))
    var centre := (Library.vector(row.maximum)+Library.vector(row.minimum))*.5
    var size := Library.vector(row.size)
    camera.size = maxf(size.y+.31*size.z,size.x)*1.18
    camera.position = centre + Vector3(.12,.267,1.0)*camera.size*2.
    camera.look_at(centre)
    studio.add_child(individual)
    var normal := await grab()
    individual.free()
    studio.add_child(group)
    var still := await grab()
    Nature.wind(group,Vector2(1,0),.827)
    var bent := await grab()
    compare(id,normal,still,bent)
    group.free()

func run() -> void:
    if DisplayServer.get_name()=="headless":
        push_error("A display or xvfb-run is needed to read pixels.")
        quit(2)
        return
    root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED
    root.size=Vector2i(320,216)
    studio=Node3D.new()
    root.add_child(studio)
    camera=Camera3D.new()
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    studio.add_child(camera)
    camera.current=true
    var world := WorldEnvironment.new()
    world.environment=Environment.new()
    world.environment.background_mode=Environment.BG_COLOR
    world.environment.background_color=Color("#a3b3d9")
    world.environment.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    world.environment.ambient_light_color=Color.WHITE
    world.environment.ambient_light_energy=.913
    studio.add_child(world)
    var sun := DirectionalLight3D.new()
    sun.rotation_degrees=Vector3(-47,-54,0)
    sun.light_energy=.16
    studio.add_child(sun)
    var flags := OS.get_cmdline_user_args()
    kit=Nature.new(Library.new("--raw" not in flags))
    for id in range(730,860):
        if not kit.library.assets[id].has("foliage"):
            continue
        if "--all" in flags or id in [730,737,746,775,790,843,857]:
            await sample(id)
    studio.free()
    print("Wind poses %d checked, %d problems" % [tested,failures])
    quit(int(failures!=0))

