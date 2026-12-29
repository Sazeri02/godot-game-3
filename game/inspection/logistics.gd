## Book 16 • working stations. Distances in metres, carrier +Z is forward.
## The caller owns playback. All paths can be sought in either direction.
class_name DeliveryLogistics
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")
const Fit := preload("res://inspection/loadout.gd")
const Animals := preload("res://inspection/animals.gd")

const FIRST := 1480
const LAST := 1500
const GAP := .0009
const HOOK_PARK := Vector3(-.087, 0, 6.45)
const FORK_IN := 2.635
const FORK_TRAVEL := .31
const FORK_DOCK := .863 + GAP - .025448 - .0006
const FORK_UP := FORK_DOCK + .15
const COUPLER := "dock_berth"

var library: Library
var loader := Fit.new()
var wildlife: Animals
var _volumes := {}

func _init(db: Library) -> void:
    library = db
    wildlife = Animals.new(db)

func record(model: Node3D) -> Dictionary:
    if not model:
        return {}
    return library.assets.get(int(model.get_meta("station_id",0)),{})

static func _identity(raw: Node3D) -> int:
    if not raw:
        return 0
    # GLTFDocument and editor imports wrap the exported root. Names can
    # change during reparenting, so prefer the numeric Blender metadata.
    for node in [raw] + raw.get_children():
        var info: Dictionary = node.get_meta("extras",{})
        if info.has("asset_id"):
            return int(info.asset_id)
    return int(raw.get_meta("parked_id",0))

static func marker(model: Node3D, key: String) -> Node3D:
    return model.find_child("Mount_" + key,true,false) as Node3D if model else null

func station(id: int, collision := false) -> Node3D:
    if not library.assets.get(id,{}).has("dock"):
        return null
    return bind(library.instance(id),id,collision)

func bind(model: Node3D, id: int, collision := false) -> Node3D:
    if not model or not library.assets.get(id,{}).has("dock") or _identity(model) != id:
        return null
    model.set_meta("station_id",id)
    if collision:
        solid(model)
    return model

## Each static or moving part owns its shapes. Repeating solid is harmless.
func solid(model: Node3D) -> int:
    var row := record(model)
    if row.is_empty() or model.has_meta("dock_solid"):
        return 0
    var bodies := {}
    var count := 0
    for box: Dictionary in row.dock.boxes:
        var key := str(box.part)
        var fixed := key=="Hull"
        if not bodies.has(key):
            var host := model if fixed else model.find_child(key,true,false) as Node3D
            if not host:
                push_error("Missing dock body " + key)
                continue
            var body: StaticBody3D
            if fixed:
                body = StaticBody3D.new()
            else:
                var actuator := AnimatableBody3D.new()
                actuator.sync_to_physics = false
                body = actuator
            body.name = "DockBody"
            host.add_child(body)
            bodies[key] = body
        var size := Library.vector(box.size)
        if not _volumes.has(size):
            var shape := BoxShape3D.new()
            shape.margin = .001
            shape.size = size
            _volumes[size] = shape
        var shape := CollisionShape3D.new()
        shape.shape = _volumes[size]
        shape.position = Library.vector(box.center)
        if not fixed:
            shape.position -= Library.vector(row.pivots[key])
        shape.rotation_degrees.x = float(box.get("angle",0))
        if box.has("angle") and int(row.id)==1493:
            # The top plane crosses the level of the scale pan at the joint.
            shape.position.y = .135 - size.y*.5/cos(shape.rotation.x)
        bodies[key].add_child(shape)
        count += 1
    model.set_meta("dock_solid",count)
    return count

static func _curve(keys: Array, t: float) -> float:
    for i in range(1,keys.size()):
        var b: Array = keys[i]
        if t <= float(b[0]):
            var a: Array = keys[i-1]
            var k := smoothstep(float(a[0]),float(b[0]),t)
            return lerpf(float(a[1]),float(b[1]),k)
    return float(keys.back()[1])

## Operate an empty or stocked station. Drive ratios, cylinders and ropes
## follow the named nodes in Motion.pose. No accumulated animation delta.
func operate(model: Node3D, fraction: float) -> bool:
    var row := record(model)
    if row.is_empty() or not is_finite(fraction):
        return false
    var t := clampf(fraction,0.,1.)
    for key in row.dock.moves:
        if not Motion.pose(model,row,key,_curve(row.dock.moves[key],t)):
            return false
    if int(row.id) == 1494:
        _winch(model,null)
    return true

func can_park(model: Node3D, vehicle_id: int) -> bool:
    var row := record(model)
    if row.is_empty():
        return false
    return vehicle_id in [1,int(row.dock.vehicle)] or (int(row.id)==1488 and vehicle_id==20) or (int(row.id)==1490 and vehicle_id==11)

## Transform relative to a resting station. Use the inverse to place a
## station around an already parked truck. Bare models don't require a tree.
func park_transform(model: Node3D, vehicle_id := 0) -> Transform3D:
    var row := record(model)
    if row.is_empty():
        return Transform3D.IDENTITY
    if vehicle_id==0:
        vehicle_id = int(row.dock.vehicle)
    var p := Library.vector(row.anchors.Approach)
    if vehicle_id==20 and int(row.id)==1488:
        p.z = 4.29
    elif vehicle_id==11 and int(row.id)==1490:
        p = HOOK_PARK
    elif vehicle_id==int(row.dock.vehicle) and row.anchors.has("Rig"):
        p = Library.vector(row.anchors.Rig)
    return Transform3D(Basis(Vector3.UP,PI) if vehicle_id==20 else Basis.IDENTITY,p)

static func _put(node: Node3D, host: Node3D, pose: Transform3D) -> void:
    if node.get_parent()!=host:
        if node.get_parent():
            node.reparent(host,false)
        else:
            host.add_child(node)
    node.transform = pose

## The whole vehicle follows the tilt bed or scale. Pass a populated rig
## with an explicit vehicle_id, or omit both arguments for the default.
func stand(model: Node3D, vehicle_id := 0, existing_vehicle: Node3D = null) -> Node3D:
    var row := record(model)
    if row.is_empty():
        return null
    if not vehicle_id:
        vehicle_id = int(row.dock.vehicle)
    if not can_park(model,vehicle_id):
        return null
    var key := "Approach"
    if row.anchors.has("VehicleSeat"):
        key = "VehicleSeat"
    elif vehicle_id!=1 and row.anchors.has("Rig"):
        key = "Rig"
    var bay := marker(model,key)
    var current := _ref(model,"parked_vehicle")
    if not bay or (current and model.is_ancestor_of(current) and existing_vehicle!=current):
        return null
    if existing_vehicle:
        if existing_vehicle==model or existing_vehicle.is_ancestor_of(model):
            return null
        var found := _identity(existing_vehicle)
        if found and found!=vehicle_id:
            return null
    var vehicle := existing_vehicle if existing_vehicle else library.instance(vehicle_id)
    if not vehicle:
        return null
    vehicle.set_meta("parked_id",vehicle_id)
    model.set_meta("parked_vehicle",weakref(vehicle))
    var home := park_transform(model,vehicle_id)
    home.origin -= Library.vector(row.anchors[key])
    _put(vehicle,bay,home)
    if vehicle_id==20:
        Motion.pose(vehicle,library.assets[20],"Lift",FORK_TRAVEL)
    if vehicle_id==11:
        _set_hook(vehicle)
    return vehicle

static func release(vehicle: Node3D, world: Node3D) -> bool:
    if not vehicle or not world or world==vehicle or vehicle.is_ancestor_of(world):
        return false
    if not vehicle.is_inside_tree() or not world.is_inside_tree():
        return false
    vehicle.reparent(world,true)
    return true

static func _ref(host: Node3D, key: String) -> Node3D:
    if not host or not host.has_meta(key):
        return null
    return (host.get_meta(key) as WeakRef).get_ref() as Node3D

func _shelf_basis(row: Dictionary) -> Basis:
    var item := int(row.example_load)
    if item==1021:
        # Maple sleeps facing the honey shelf and turns toward the tailgate in transit.
        return Basis.IDENTITY
    var id := int(row.dock.vehicle)
    var bespoke: Dictionary = library.assets[item].get("transport",{}).get(str(id),{})
    var turn := float(bespoke.turn) if not bespoke.is_empty() else float(loader.lookup(id,item)[0])
    return Basis(Vector3.UP,deg_to_rad(turn))

static func _travel(item: Node3D, data: Dictionary, secured: bool) -> void:
    if data.get("travel_part")=="Harness":
        Fit.set_stowed(item,["Harness"],not secured)

## A stocked station owns a single instance. Animal rigs use their original
## sleep controls. No load is scaled or duplicated during a return trip.
func stock(model: Node3D, existing_item: Node3D = null) -> Node3D:
    var row := record(model)
    if not row.has("example_load"):
        return null
    var slot := marker(model,"Cargo")
    if not slot or slot.get_child_count()>0:
        return null
    var id := int(row.example_load)
    if existing_item and (_identity(existing_item)!=id or existing_item.is_ancestor_of(model)):
        return null
    var item := existing_item
    if not item:
        item = wildlife.animal(id) if id==1021 else library.instance(id)
    if not item:
        return null
    var data: Dictionary = library.assets[id]
    for info: Dictionary in data.get("transport",{}).values():
        Fit.set_stowed(item,info.stow,false)
    _travel(item,data,false)
    _put(item,slot,Transform3D(_shelf_basis(row),Vector3.UP*GAP))
    return item

func receive(model: Node3D, existing_item: Node3D) -> Node3D:
    if not existing_item:
        return null
    return stock(model,existing_item)

func collect(model: Node3D, vehicle: Node3D, vehicle_id := 0) -> Node3D:
    return handoff(model,vehicle,1.,true,vehicle_id)

static func _rack(vehicle: Node3D, id: int) -> Node3D:
    var label := "PalletRoot" if id==20 else ("Crane_Lift" if id==11 else "Deck")
    return marker(vehicle,label)

func _set_hook(vehicle: Node3D) -> void:
    var row: Dictionary = library.assets[11]
    Motion.pose(vehicle,row,"Crane_Extension",-1.12)
    Motion.pose(vehicle,row,"Crane_Boom",24.)
    Motion.pose(vehicle,row,"Crane_Hook",-.49)

static func _cable(parent: Node3D, a: Vector3, b: Vector3, radius: float) -> void:
    var wire := MeshInstance3D.new()
    var cylinder := CylinderMesh.new()
    cylinder.radial_segments = 8
    cylinder.rings = 1
    cylinder.height = a.distance_to(b)
    cylinder.top_radius = radius
    cylinder.bottom_radius = radius
    var mat := StandardMaterial3D.new()
    mat.albedo_color = Color("ed8c34")
    cylinder.material = mat
    wire.mesh = cylinder
    wire.position = .5*(a+b)
    wire.basis = Basis(Quaternion(Vector3.UP,a.direction_to(b)))
    parent.add_child(wire)

func _sling(vehicle: Node3D, socket: Node3D, data: Dictionary) -> Node3D:
    _set_hook(vehicle)
    if socket.get_child_count():
        return socket.get_child(0) as Node3D
    var cradle := Node3D.new()
    cradle.name = "Sling"
    socket.add_child(cradle)
    cradle.basis = Motion.transform_in_asset(vehicle,socket).basis.inverse()
    var x := float(data.size[0])*.525
    var z := float(data.size[2])*.36
    for end in [-z,z]:
        for s in [-x,x]:
            _cable(cradle,Vector3.ZERO,Vector3(s,-.41,end),.023)
            _cable(cradle,Vector3(s,-.41,end),Vector3(s,-.41-float(data.size[1]),end),.026)
        _cable(cradle,Vector3(-x,-.41-float(data.size[1]),end),Vector3(x,-.41-float(data.size[1]),end),.025)
    return cradle

## Cache only weak links, never retaining a station through an item moved
## elsewhere. A rig already prepared by the game keeps its exact attachment.
func _berth(model: Node3D, vehicle: Node3D, id: int, row: Dictionary) -> Dictionary:
    var slot := marker(model,"Cargo")
    var rack := _rack(vehicle,id)
    if not slot or not rack:
        return {}
    var data: Dictionary = library.assets[int(row.example_load)]
    var host := rack
    if id==11:
        host = _sling(vehicle,rack,data)
    var staged := slot.get_child(0) as Node3D if slot.get_child_count() else null
    var riding: Node3D = null
    for child: Node3D in host.get_children():
        var which := _identity(child)
        if which == 0:
            continue
        if which != int(data.id) or riding:
            return {}
        riding = child
    if riding and staged:
        return {}
    var link: Dictionary = model.get_meta(COUPLER,{})
    if not link.is_empty():
        var saved := _ref(model,"dock_item")
        var match_rig := _ref(model,"dock_carrier")==vehicle
        if match_rig and saved and saved.get_parent() in [host,model,slot] and (not staged or saved==staged) and (not riding or saved==riding):
            return link
    var item := riding if riding else staged
    if not item:
        return {}
    var home := Transform3D.IDENTITY
    if riding:
        home = riding.transform
    elif id==20:
        home.origin.y = .0006
    elif id==11:
        home.origin.y = -.41-float(data.size[1])-float(data.minimum[1])
    else:
        # Delegate fit and Pad selection to the same deck fitter as the
        # campaign. A temporary empty node records its pose without swapping
        # an instantiated animal or touching the live cargo.
        var locator := Node3D.new()
        for spec: Dictionary in data.get("transport",{}).values():
            if not locator.find_child("Mount_"+str(spec.cargo),true,false):
                var anchor := Node3D.new()
                anchor.name = "Mount_"+str(spec.cargo)
                locator.add_child(anchor)
        var ok := loader.mount(vehicle,id,locator,data)
        if ok:
            home = locator.transform
            host = locator.get_parent() as Node3D
        locator.free()
        if not ok:
            return {}
    link = {"home":home,"rack":weakref(host)}
    model.set_meta(COUPLER,link)
    model.set_meta("dock_item",weakref(item))
    model.set_meta("dock_carrier",weakref(vehicle))
    return link

static func _local(model: Node3D, node: Node3D) -> Transform3D:
    if model.is_ancestor_of(node):
        return Motion.transform_in_asset(model,node)
    return model.global_transform.affine_inverse()*node.global_transform

## Drive into brick forks without passing through the mast. The shoe feeds
## the pallet forward on the apron before the carriage rises and withdraws.
func _fork(model: Node3D, vehicle: Node3D, t: float) -> void:
    var park := park_transform(model,20)
    var step := smoothstep(.17,.431,t)-smoothstep(.554,.827,t)
    var distance := (park.origin.z-FORK_IN)*step
    park.origin.z -= distance
    if model.is_ancestor_of(vehicle):
        vehicle.transform = Motion.transform_in_asset(model,vehicle.get_parent()).affine_inverse()*park
    else:
        vehicle.global_transform = model.global_transform*park
    var lift := lerpf(FORK_TRAVEL,FORK_DOCK,smoothstep(0.,.161,t))
    lift += (FORK_UP-FORK_DOCK)*smoothstep(.455,.55,t)
    lift -= (FORK_UP-FORK_TRAVEL)*smoothstep(.828,1.,t)
    Motion.pose(vehicle,library.assets[20],"Lift",lift)
    for key in ["Wheel_L1","Wheel_R1","Wheel_L2","Wheel_R2"]:
        Motion.pose(vehicle,library.assets[20],key,rad_to_deg(distance/.308448))

## Transfer from station to vehicle. For receipt pass false, where 0 is on
## the truck and 1 is on the platform. Calling in any order seeks exactly.
func handoff(model: Node3D, vehicle: Node3D, fraction: float, to_truck := true, vehicle_id := 0) -> Node3D:
    var row := record(model)
    if not vehicle or not row.has("example_load") or not is_finite(fraction):
        return null
    if not model.is_ancestor_of(vehicle) and (not vehicle.is_inside_tree() or not model.is_inside_tree()):
        return null
    var id := vehicle_id if vehicle_id else _identity(vehicle)
    if id==0:
        id = int(vehicle.get_meta("parked_id",0))
    if id != int(row.dock.vehicle) and not (id==20 and int(row.id)==1488) and not (id==11 and int(row.id)==1490):
        return null
    var berth := _berth(model,vehicle,id,row)
    if berth.is_empty():
        return null
    var rack := (berth.rack as WeakRef).get_ref() as Node3D
    var item := _ref(model,"dock_item")
    var slot := marker(model,"Cargo")
    var t := clampf(fraction if to_truck else 1.-fraction,0.,1.)
    # Fold the nozzle clear and unlock the sawmill before the first lift.
    var wait := .273 if int(row.id) in [1482,1485] else .0
    if not operate(model,smoothstep(0.,wait,t) if wait>0 else .0):
        return null
    if id==20:
        _fork(model,vehicle,t)
    if id==11:
        var drop := smoothstep(.393,.709,t) - smoothstep(.739,.989,t)
        Motion.pose(vehicle,library.assets[11],"Crane_Hook",-.49-drop*.154)
        for child in rack.get_children():
            if child is MeshInstance3D:
                child.visible = t>=.645
    var home: Transform3D = berth.home
    var datum := Transform3D(_shelf_basis(row),Vector3.UP*GAP)
    var end := _local(model,rack)*home
    var start := Motion.transform_in_asset(model,slot)*datum
    var u := clampf(inverse_lerp(wait,1.,t),0.,1.)
    var ride := false
    var here := start
    if id==20:
        here.origin.z += (FORK_IN-2.286)*smoothstep(0.,.163,t)
        here.basis = start.basis.slerp(end.basis,smoothstep(0.,.163,t))
        ride = t>=.441
    elif id==11:
        here.origin = start.origin.lerp(end.origin,smoothstep(.13,.711,t))
        here.origin.y = lerpf(start.origin.y,end.origin.y,smoothstep(0.,.127,t))
        ride = t>=.712
    else:
        var high := maxf(start.origin.y,end.origin.y)+float(row.dock.lift)
        var cross := smoothstep(.232,.769,u)
        here.origin = start.origin.lerp(end.origin,cross)
        here.basis = start.basis.slerp(end.basis,cross)
        here.origin.y = lerpf(start.origin.y,high,smoothstep(.0,.232,u))
        here.origin.y = lerpf(here.origin.y,end.origin.y,smoothstep(.769,1.,u))
        ride = u>=1.
    if ride:
        _put(item,rack,home)
    elif u<=0.:
        _put(item,slot,datum)
    else:
        _put(item,model,here)
    _travel(item,library.assets[int(row.example_load)],t>.02)
    return item

## Point and stretch only the line, preserving the forged eye. The hook's
## authored local offset at Mount_HitchEye is measured after any swing.
func _winch(model: Node3D, vehicle: Node3D) -> void:
    var hook := model.find_child("Hook",true,false) as Node3D
    var line := model.find_child("WinchLine",true,false) as Node3D
    var ball := marker(vehicle,"Hitch")
    var eye := marker(model,"HitchEye")
    if not line.has_meta("library_rest"):
        line.set_meta("library_rest",line.transform)
        line.set_meta("free_end",Library.vector(record(model).anchors.Cable)-line.position)
    if ball:
        hook.position += _local(model,ball).origin-_local(model,eye).origin
    var a: Vector3 = line.get_meta("free_end")
    var b := _local(model,marker(model,"Cable")).origin-line.position
    var length := b.length()/a.length()
    var axial := Basis(Quaternion(Vector3.UP,a.normalized()))
    line.basis = Basis(Quaternion(a.normalized(),b.normalized())) * axial * Basis.from_scale(Vector3(1.,length,1.)) * axial.inverse()

func recover(model: Node3D, vehicle: Node3D, fraction: float) -> bool:
    var row := record(model)
    if not vehicle or not row.has("id") or int(row.id) not in [1493,1494,1495] or not is_finite(fraction):
        return false
    if not model.is_ancestor_of(vehicle):
        return false
    var t := clampf(fraction,0.,1.)
    if not operate(model,t):
        return false
    if int(row.id)==1494:
        if not marker(vehicle,"Hitch") or vehicle.get_parent()!=marker(model,"Approach"):
            return false
        vehicle.position = Vector3.BACK * float(row.dock.recovery) * (1.-smoothstep(0.,1.,t))
        _winch(model,vehicle)
        for key in ["Wheel_L1","Wheel_R1","Wheel_L2","Wheel_R2"]:
            Motion.pose(vehicle,library.assets[1],key,rad_to_deg(vehicle.position.z/.38))
    return true
