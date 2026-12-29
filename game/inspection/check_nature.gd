## godot4.8 --headless --path game -s inspection/check_nature.gd [-- --packed]
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Nature := preload("res://inspection/nature.gd")
const Motion := preload("res://inspection/motion.gd")
var kit: Nature
var library: Library
var world: Node3D
var basket: Node3D
var plants := {}
var errors := 0
var checks := 0
var casts := 0
var shapes := 0
var tests := 0
var joins := 0
var removals := 0
var batches := 0
var bends := 0

func _init() -> void:
    call_deferred("run")

func expect(ok: bool, message: String) -> void:
    checks += 1
    if not ok:
        if errors < 20:
            push_error(message)
        errors += 1

func ray(model: Node3D, start: Vector3, end: Vector3) -> Dictionary:
    casts += 1
    var params := PhysicsRayQueryParameters3D.create(model.to_global(start), model.to_global(end))
    params.hit_from_inside = true
    return model.get_world_3d().direct_space_state.intersect_ray(params)

func connect_pair(a: Node3D, b: Node3D, cliff: bool) -> void:
    var ctx := str(a.name) + " / " + str(b.name)
    expect(kit.join(a,b), ctx)
    joins += 1
    var first := kit.record(a)
    var second := kit.record(b)
    var p := a.to_global(Nature.point(first, "EdgeOut" if cliff else "RowEnd"))
    var q := b.to_global(Nature.point(second, "EdgeIn" if cliff else "RowStart"))
    expect(p.distance_to(q)<.0003, "Gap " + ctx)
    if cliff:
        var f := a.to_global(Nature.point(first,"EdgeOutAxis"))
        var g := b.to_global(Nature.point(second,"EdgeInAxis"))
        expect(f.distance_to(g)<.0003,"Direction " + ctx)

func test_install(model: Node3D) -> void:
    var row := kit.record(model)
    var ctx := str(model.name)
    var expected := 0
    for key in ["limbs","solids","spheres"]:
        expected += row.get(key,[]).size()
    expected += int(row.has("relief"))
    var body := kit.solid(model)
    if expected:
        expect(body != null and body.get_child_count() == expected, "Body " + ctx)
        expect(kit.solid(model)==body, "Idempotence " + ctx)
        for item: CollisionShape3D in body.get_children():
            expect(item.shape and item.transform.is_finite() and item.basis.determinant()>.999, "Shape " + ctx)
            shapes += 1
    else:
        expect(body == null,"Unexpected collision " + ctx)
    if row.has("spacing"):
        expect(absf(Nature.point(row,"RowStart").distance_to(Nature.point(row,"RowEnd")) - float(row.spacing))<.0001, "Width " + ctx)
        var other := kit.plant(int(row.id))
        world.add_child(other)
        connect_pair(model,other,false)
        other.free()
    if row.anchors.has("EdgeOut"):
        for n in [820,821]:
            var other := kit.plant(n)
            world.add_child(other)
            connect_pair(model,other,true)
            other.free()
    if row.anchors.has("Waterline"):
        var rest := model.transform
        expect(kit.waterline(model,3.319), "Water " + ctx)
        expect(absf((model.transform * Nature.point(row,"Waterline")).y-3.319)<.0001, "Datum " + ctx)
        model.transform = rest
    if row.has("road_seat"):
        var segment := kit.seat_road(model)
        expect(segment != null and kit.seat_road(model,true) == segment, "Seat " + ctx)
        var marker := "Shelf" if row.anchors.has("Shelf") else "Passage"
        for end in ["In","Out"]:
            var path := kit.routes.record(segment)
            var p := segment.transform * Nature.point(path,end)
            var q := Nature.point(row,marker+end)
            expect(p.distance_to(q)<.0001, "Road join " + ctx)
        segment.free()
    for key in ["snowball","harvest","seed"]:
        if not row.has(key):
            continue
        var object := model.find_child(row[key].node, true, false) as Node3D
        var pos := object.global_position
        var saved := object.transform
        var home := object.get_parent()
        expect(kit.take(model,basket) == object, "Release " + ctx)
        expect(object.get_parent() == basket and pos.distance_to(object.global_position)<.0002, "Jump " + ctx)
        expect(kit.take(model,basket) == null, "Duplicate " + ctx)
        object.position += Vector3.DOWN * 0.25
        expect(kit.restore(model) and object.transform.is_equal_approx(saved) and object.get_parent()==home and model.is_ancestor_of(object) and object.global_position.distance_to(pos)<.0002, "Reset " + ctx)
        removals += 1
    if row.has("tread"):
        var roll := model.find_child("Roll",true,false) as Node3D
        for i in range(361):
            expect(kit.roll(model,i), "Roll " + ctx)
            var low := INF
            for p in row.tread:
                low = minf(low, (roll.transform * Vector3(0,p[0],p[1])).y)
            expect(absf(low)<.00001, "Roll distance " + str(i))
        Motion.reset(model)

func test_body(model: Node3D) -> void:
    var row := kit.record(model)
    var ctx := str(model.name)
    for step in row.get("steps",[]):
        var center := Nature.point(row,step[0])
        for i in 24:
            var a := TAU*i/24.0
            var p := center+Vector3(cos(a),0,sin(a))*float(step[1])
            var hit := ray(model,p+Vector3.UP*.08,p+Vector3.DOWN*.08)
            expect(not hit.is_empty() and model.to_local(hit.position).distance_to(p)<.003 and hit.normal.y > .999,"Landing %s %s %d %s" % [ctx,step[0],i,str(hit.get("normal"))])
            tests += 1
    if row.has("bore_radius"):
        var a := Nature.point(row,"TunnelIn")
        var b := Nature.point(row,"TunnelOut")
        for k in 48:
            var t := TAU*k/48.0
            var d := Vector3(0,cos(t),sin(t))
            for r in [0.34, 0.81, 1.0]:
                var v := d * float(row.bore_radius) * float(r)
                var hit := ray(model,a+v-Vector3.RIGHT,b+v+Vector3.RIGHT)
                expect(hit.is_empty(), "Blocked log " + str(k))
            var center := (a+b)*.5
            expect(not ray(model,center,center+d*1.54).is_empty(),"Missing log lining " + str(k))
    if row.has("relief"):
        var body := kit.solid(model)
        var mesh := body.get_child(0).shape as ConcavePolygonShape3D
        var v := mesh.get_faces()
        var n := int(row.relief.width)
        expect(v.size() == (n-1)*(int(row.relief.vertices.size()/n)-1)*6, "Coverage "+ctx)
        for i in range(0,v.size(),21):
            var mid := (v[i]+v[i+1]+v[i+2])/3.0
            var normal := (v[i+2]-v[i]).cross(v[i+1]-v[i]).normalized()
            var hit := ray(model,mid+normal*.003,mid-normal*.003)
            expect(not hit.is_empty() and model.to_local(hit.position).distance_to(mid)<.0008, "Ground %s %d" % [ctx,i/3])
    if row.has("road_seat") or int(row.id) in [771,829]:
        var key := "Shelf" if int(row.id)==822 else ("Park" if int(row.id)==829 else "Passage")
        var start := Nature.point(row,key)
        var basis := Basis(Vector3.UP, deg_to_rad(float(row.get("road_seat",[0,0])[1])))
        var back := -2.11 if int(row.id)==829 else -6.0
        for i in range(-6,7):
            for j in range(9):
                var p := start + basis * Vector3(i*.172,.157+.351*j,0)
                var hit := ray(model, p+basis.z*7.1, p+basis.z*back)
                expect(hit.is_empty(), "Blocked approach %s %d %d" % [ctx,i,j])

func test_batch(model: Node3D) -> void:
    var row := kit.record(model)
    var poses := [Transform3D.IDENTITY, Transform3D(Basis(Vector3.UP,.371),Vector3(18.0,0,-9.341))]
    var batch := kit.batch(int(row.id), poses, true, true, 603)
    if not batch:
        expect(false,"No batch " + str(row.id))
        return
    batches += 1
    var multiple := batch.find_children("*","MultiMeshInstance3D",true,false)
    expect(multiple.size() == model.find_children("*","MeshInstance3D",true,false).size(), "Mesh count " + str(row.id))
    var body := batch.get_node_or_null("Terrain") as StaticBody3D
    var original := kit.solid(model)
    expect((original == null) == (body == null), "Batch body " + str(row.id))
    if body and original:
        expect(body.get_child_count() == 2*original.get_child_count() and body.get_child(0).shape == original.get_child(0).shape, "Shared collision " + str(row.id))
    for item in multiple:
        var mm := item.multimesh as MultiMesh
        expect(mm.instance_count==2 and mm.use_custom_data == row.has("foliage"),"Layout " + str(row.id))
        if DisplayServer.get_name()!="headless":
            var mesh := model.find_child(item.name,true,false) as MeshInstance3D
            var wanted: Transform3D = poses[1]*Motion.transform_in_asset(model,mesh)
            expect(mm.get_instance_transform(1).is_equal_approx(wanted), "Batch transform " + str(row.id))
    var fields := Nature.wind(batch,Vector2(1.1,-.391),.79)
    expect((fields>0)==row.has("foliage"),"Bend materials " + str(row.id))
    bends += int(fields>0)
    batch.free()

func run() -> void:
    library = Library.new("--packed" in OS.get_cmdline_user_args())
    kit = Nature.new(library)
    world = Node3D.new()
    root.add_child(world)
    basket = Node3D.new()
    world.add_child(basket)
    basket.rotation.y = -1.307
    basket.position = Vector3(13.561,2.169,-20.947)
    for id in range(730,860):
        var model := kit.plant(id,true)
        expect(model!=null, "Load " + str(id))
        if model:
            world.add_child(model)
            model.position = Vector3((id%11-5)*45,5.193,(floori((id-730)/11.0)-5)*45)
            model.rotation.y = .781*id
            plants[id]=model
            test_install(model)
            test_batch(model)
    expect(kit.plant(626)==null,"Reject road")
    expect(not kit.join(plants[820],plants[793]),"Cliff cannot join wheat")
    await physics_frame
    await physics_frame
    for id in plants:
        test_body(plants[id])
    print("Nature %d models, %d shapes, %d joins, %d detachments, %d batches, %d bendable, %d rays, %d on landings, %d checks, %d errors" % [plants.size(),shapes,joins,removals,batches,bends,casts,tests,checks,errors])
    world.free()
    quit(int(errors!=0))

