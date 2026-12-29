## Test GLTFDocument or imported PackedScenes. Check moving mounts, hoses,
## collision placement, off-tree placement and seekable continuous transfers.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Bays := preload("res://inspection/logistics.gd")
const Motion := preload("res://inspection/motion.gd")
const Fit := preload("res://inspection/loadout.gd")
var db: Library
var bays: Bays
var errors := 0
var count := 0
var paths := 0
var casts := 0

func _init() -> void:
    run.call_deferred()

func check(ok: bool, reason: String) -> void:
    count += 1
    if not ok:
        if errors<40:
            push_error(reason)
        errors += 1

func contacts(station: Node3D, row: Dictionary) -> void:
    var bodies := station.find_children("DockBody","StaticBody3D",true,false)
    var locations: Array[Vector3] = []
    for body in bodies:
        for shape: CollisionShape3D in body.get_children():
            locations.append(Motion.position_in_asset(station,shape))
    check(locations.size()==row.dock.boxes.size(),str(row.id)+" collision count")
    await physics_frame
    await physics_frame
    for point in locations:
        var query := PhysicsPointQueryParameters3D.new()
        query.position = station.to_global(point)
        casts += 1
        var actual := station.get_world_3d().direct_space_state.intersect_point(query)
        check(not actual.is_empty(),str(row.id)+" missing collision at "+str(point))

func controls(station: Node3D, row: Dictionary) -> void:
    var label := str(row.id)
    check(not bays.operate(station,NAN),label+" accepted NaN")
    for key: String in row.motion:
        var node := station.find_child(key,true,false) as Node3D
        check(node!=null,label+" missing "+key)
        if not node:
            continue
        var limits: Array = row.motion[key].range if row.motion[key].range!=null else [-68.,84.]
        var home := node.transform
        for amount in limits:
            check(Motion.pose(station,row,key,amount),label+" limit "+key)
            check(node.transform.is_finite(),label+" bad pose "+key)
        Motion.reset(station)
        check(node.transform.is_equal_approx(home),label+" drift "+key)
    for t in [1.,.19,.4,.97,.01,.38,.83,0.]:
        check(bays.operate(station,t),label+" operate")
        for tether: Dictionary in row.get("tethers",[]):
            var cable := station.find_child(tether.part,true,false)
            var tip := Bays.marker(station,tether.end)
            var length := float(tether.length)
            var sign_y := signf(float(row.anchors[tether.end][1])-float(row.pivots[tether.part][1]))
            var end := Motion.transform_in_asset(station,cable)*(Vector3.UP*length*sign_y)
            check(end.distance_to(Motion.position_in_asset(station,tip))<.0002,label+" loose "+str(tether.part))
        if row.dock.has("jets"):
            check(row.dock.jets.size()==19,label+" nozzle count")
            var bar := station.find_child("Rinse",true,false) as Node3D
            var flow := Motion.position_in_asset(station,bar).z
            for nozzle: Dictionary in row.dock.jets:
                var jet := Bays.marker(station,nozzle.slot)
                check(jet!=null and bar.is_ancestor_of(jet) and absf(Motion.position_in_asset(station,jet).z-flow)<.0001,label+" jet")
                check(Library.vector(nozzle.axis).length()>.99,label+" jet aim")

func load_path(station: Node3D, row: Dictionary, vehicle_id: int) -> void:
    var label := "%d / %d" % [row.id,vehicle_id]
    var vehicle := bays.stand(station,vehicle_id)
    check(vehicle!=null,label+" failed parking")
    check(bays.stand(station,vehicle_id)==null,label+" duplicate vehicle")
    if not vehicle:
        return
    var parked := Motion.transform_in_asset(station,vehicle)
    check(parked.is_equal_approx(bays.park_transform(station,vehicle_id)),label+" parking transform")
    var wrong := db.instance(211)
    vehicle.add_child(wrong)
    check(bays.receive(station,wrong)==null and wrong.get_parent()==vehicle,label+" accepted wrong item")
    wrong.free()
    var item := bays.stock(station)
    check(item!=null and bays.stock(station)==null,label+" missing or duplicate stock")
    if not item:
        vehicle.free()
        return
    var shelf := Bays.marker(station,"Cargo")
    var rack := Bays._rack(vehicle,vehicle_id)
    var stored := item.global_transform
    var strap := item.find_child("Harness",true,false) as Node3D
    if strap:
        check(not strap.visible,label+" harness left on shelf")
    check(bays.handoff(station,vehicle,INF)==null,label+" infinite value")
    var observed: Dictionary = {}
    var prev := stored
    for j in range(81):
        var t := j/80.
        check(bays.handoff(station,vehicle,t)==item,label+" changed instance at "+str(t))
        check(item.global_transform.is_finite(),label+" finite transform")
        check(absf(item.global_basis.determinant()-1.)<.0001,label+" size change")
        check(prev.origin.distance_to(item.global_position)<.297,label+" jump at "+str(t))
        observed[j] = item.global_transform
        prev = item.global_transform
    check(rack.is_ancestor_of(item),label+" wrong vehicle mount")
    if strap:
        check(strap.visible,label+" loose harness")
    if vehicle_id not in [11,20]:
        var control := db.instance(vehicle_id)
        var twin := db.instance(int(row.example_load))
        check(Fit.new().mount(control,vehicle_id,twin,db.assets[int(row.example_load)]),label+" fit")
        check(Motion.transform_in_asset(vehicle,item).is_equal_approx(Motion.transform_in_asset(control,twin)),label+" deck datum")
        control.free()
    elif vehicle_id==20:
        check(is_equal_approx(item.position.y,.0006),label+" fork support")
        check(is_equal_approx(Motion.position_in_asset(vehicle,item).y,.336048),label+" travel height")
    else:
        check(absf(Motion.position_in_asset(vehicle,item).y-1.268081)<.0003,label+" crane clearance")
    for j in [78,34,22,61,41,54,7,0]:
        check(bays.handoff(station,vehicle,1.-j/80.,false)==item,label+" reverse")
        check(item.global_transform.origin.distance_to(observed[j].origin)<=.0001,label+" seek at "+str(j))
    check(item.get_parent()==shelf and item.global_transform.is_equal_approx(stored),label+" receipt")
    check(bays.collect(station,vehicle)==item and rack.is_ancestor_of(item),label+" one-step load")
    check(bays.receive(station,item)==item and item.get_parent()==shelf,label+" one-step receipt")
    var end := vehicle.global_transform
    check(Bays.release(vehicle,root3d) and end.is_equal_approx(vehicle.global_transform),label+" release")
    item.free()
    vehicle.free()
    paths += 1

var root3d: Node3D

func service(station: Node3D, row: Dictionary) -> void:
    var vehicle := bays.stand(station)
    var id := int(row.id)
    check(vehicle!=null,str(id)+" service missing")
    check(bays.stock(station)==null,str(id)+" accepted cargo")
    if id in [1493,1495]:
        var seat := Bays.marker(station,"VehicleSeat")
        var legacy := Bays.marker(station,"Vehicle")
        for i in 21:
            check(bays.recover(station,vehicle,i/20.),str(id)+" moving seat")
            check(vehicle.global_transform.is_equal_approx(seat.global_transform),str(id)+" detached truck")
            check(seat.global_transform.is_equal_approx(legacy.global_transform),str(id)+" vehicle alias")
        var y := Motion.position_in_asset(station,vehicle).y
        check((y>1. if id==1495 else absf(y-.201)<.00001),str(id)+" lift")
    elif id==1494:
        var a := Bays.marker(station,"HitchEye")
        var b := Bays.marker(vehicle,"Hitch")
        var line := station.find_child("WinchLine",true,false)
        for i in [0,1,11,15,19,2,20]:
            check(bays.recover(station,vehicle,i/20.),"winch")
            check(a.global_position.distance_to(b.global_position)<.0001,"hook slipped")
            var tip: Vector3 = line.global_transform * line.get_meta("free_end")
            check(tip.distance_to(Bays.marker(station,"Cable").global_position)<.0001,"winch line detached")
        check(vehicle.position.is_zero_approx(),"truck not recovered")
    elif id==1499:
        var phone := Bays.marker(station,"Handset")
        var p := phone.global_position
        check(bays.operate(station,.52) and phone.global_position.distance_to(p)>.411,"receiver stayed in cradle")
    elif id==1497:
        var tool := station.find_child("Tray",true,false) as Node3D
        var p := tool.position
        check(bays.operate(station,.55) and tool.position.distance_to(p)>.458,"tray stayed shut")

func run() -> void:
    db = Library.new("--packed" in OS.get_cmdline_user_args())
    bays = Bays.new(db)
    root3d = Node3D.new()
    root.add_child(root3d)
    check(bays.station(1479)==null,"non-station loaded")
    for id in range(Bays.FIRST,Bays.LAST+1):
        var station := bays.station(id,true)
        check(station!=null,str(id)+" model")
        if not station:
            continue
        var row := bays.record(station)
        check(int(row.revision)==4 and int(row.id)==id,str(id)+" revision")
        check(bays.solid(station)==0,str(id)+" duplicate shapes")
        station.transform = Transform3D(Basis(Vector3.UP,.713),Vector3(-17.,.677,23.11))
        root3d.add_child(station)
        await contacts(station,row)
        controls(station,row)
        if row.has("example_load"):
            load_path(station,row,int(row.dock.vehicle))
            if id==1488: load_path(station,row,20)
            if id==1490: load_path(station,row,11)
        else:
            service(station,row)
        station.free()
    check(paths==16,"path count")
    root3d.free()
    print("Logistics • 21 stations, %d paths, %d physics queries, %d checks, %d errors" % [paths,casts,count,errors])
    quit(1 if errors else 0)
