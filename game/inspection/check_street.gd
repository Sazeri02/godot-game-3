## Check the catalogue poses, sign artwork, attached lights and physics shapes.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Street := preload("res://inspection/street.gd")
const Motion := preload("res://inspection/motion.gd")
var kit: Street
var library: Library
var world: Node3D
var props := {}
var errors := 0
var checks := 0
var casts := 0
var shapes := 0
var bulbs := 0
var signs := 0
var poses := 0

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

func test_lights(model: Node3D, row: Dictionary) -> void:
    if not row.has("bulbs"):
        return
    bulbs += row.bulbs.size()
    var states: Dictionary = row.get("states",{"On":["Lamp"]}).duplicate()
    states["Off"] = []
    for state: String in states:
        var n := 0
        var lit := kit.lights(model,state)
        for spec: Dictionary in row.bulbs:
            var expected: bool = spec.channel in states[state]
            n += int(expected)
            var socket := Street.marker(model,spec.anchor)
            var lamp := socket.get_node_or_null("StreetLight") as Light3D
            var ctx := "%s / %s / %s" % [model.name, state, spec.anchor]
            expect((lamp != null and lamp.visible) == expected, "Lighting " + ctx)
            var lens := model.find_child(spec.source,true,false) as MeshInstance3D
            var ok := false
            if lens:
                for slot in lens.mesh.get_surface_count():
                    var original := lens.mesh.surface_get_material(slot) as BaseMaterial3D
                    if original and original.emission_enabled:
                        var active := lens.get_active_material(slot) as BaseMaterial3D
                        ok = active.emission_enabled == expected
            expect(ok, "Lens " + ctx)
            if expected and lamp:
                expect(is_equal_approx(lamp.light_energy,float(spec.energy)), "Intensity "+ctx)
                if spec.has("aim"):
                    var to := Street.marker(model,spec.aim)
                    var axis := lamp.global_position.direction_to(to.global_position)
                    expect(axis.dot(-lamp.global_basis.z)>.9999, "Direction "+ctx)
        expect(lit==n, "Group " + str(model.name))
        expect(kit.lights(model,state,false)==n, "Unlit " + str(model.name))
        for lamp: Light3D in model.find_children("StreetLight","Light3D",true,false):
            expect(not lamp.visible,"Distant light")
    expect(kit.lights(model,"Invalid") == -1,"Invalid light state")
    expect(model.find_children("StreetLight","Light3D",true,false).size()==row.bulbs.size(), "Light count "+str(model.name))

func inspect(id: int) -> void:
    var model := kit.prop(id)
    if not model:
        expect(false,"Prop %d" % id)
        return
    props[id] = model
    world.add_child(model)
    var index := id-860
    model.position=Vector3((index%13)*39,0,floori(index/13.0)*39)
    var row := kit.record(model)
    var ctx := str(model.name)
    var count := kit.solid(model)
    expect(count==row.get("bounds",[]).size(),ctx+" shape count")
    expect(kit.solid(model)==0,ctx+" duplicate install")
    shapes += count
    for shape: CollisionShape3D in model.find_children("*","CollisionShape3D",true,false):
        expect(shape.shape != null and shape.transform.is_finite() and shape.basis.determinant()>.99999,ctx+" collider")
    if id<880:
        var printed := false
        for part: MeshInstance3D in model.find_children("*","MeshInstance3D",true,false):
            for i in part.mesh.get_surface_count():
                var mat := part.get_active_material(i) as BaseMaterial3D
                if mat and mat.albedo_texture and "print" in mat.resource_name.to_lower():
                    printed = mat.albedo_texture.get_width()>=256
        expect(printed and row.has("legend"),"Missing print "+ctx)
        signs+=int(printed)
    for k in row.get("motion",{}):
        var node := model.find_child(k,true,false) as Node3D
        var rest := node.transform
        var limits = row.motion[k].range
        if limits == null:
            limits=[0,360]
        var samples := [limits[0],limits[1],lerpf(float(limits[0]),float(limits[1]),.43)]
        for v in samples:
            expect(Motion.pose(model,row,k,v) and node.transform.is_finite(),ctx+" "+k)
            poses += 1
        Motion.reset(model)
        expect(node.transform.is_equal_approx(rest),ctx+" return "+k)
    if row.has("display_pose"):
        for control in row.display_pose:
            expect(Motion.pose(model,row,control,row.display_pose[control]),ctx+" pose")
    test_lights(model,row)
    for seat_index in row.get("seats",[]).size():
        var seat := kit.seat(model,seat_index)
        var details: Dictionary = row.seats[seat_index]
        expect(seat == Street.marker(model,details.anchor),ctx+" seat")
        expect(seat.basis.z.distance_to(Library.vector(details.forward))<.0001,ctx+" facing")
        if details.part!="Hull":
            expect(seat.get_parent().name==details.part,ctx+" moving seat")
    expect(kit.seat(model,-1)==null,ctx+" invalid seat")
    Motion.reset(model)

func physics() -> void:
    for id in props:
        var model: Node3D = props[id]
        var row := kit.record(model)
        for bound: Dictionary in row.get("bounds",[]):
            var p := Library.vector(bound.origin)
            var start := p+Vector3.UP*(Library.vector(bound.size).length()+.11)
            expect(not ray(model,start,p).is_empty(), "Missed shape %d at %s" % [id,p])
        if row.has("opening"):
            var center := Street.marker(model,"Passage").position
            var limits: Array = row.opening
            for j in 11:
                for k in 8:
                    var p := center+Vector3(float(limits[0])*(j-5)/10, (k+1)*float(limits[1])/8,0)
                    expect(ray(model,p-Vector3.BACK*3,p+Vector3.BACK*3).is_empty(), "Blocked passage %d at %s" % [id,p])

func run() -> void:
    var args := OS.get_cmdline_user_args()
    library=Library.new("--packed" in args)
    kit=Street.new(library)
    world=Node3D.new()
    root.add_child(world)
    var end := int(args[args.find("--end")+1]) if "--end" in args else 1019
    for id in range(860,end+1):
        inspect(id)
    await physics_frame
    await physics_frame
    physics()
    if end>=1019:
        test_gala()
    if end>=1007:
        test_lab()
    if end>=999:
        test_rail()
    if end>=992:
        test_pump()
    if end>=989:
        test_campsite()
    if end>=979:
        test_hill()
    if end>=969:
        test_marina()
    if end>=959:
        await test_harvest()
    if end>=946:
        test_farm()
    if end>=930:
        test_park()
    if end>=915:
        await test_bays()
    if end>=893:
        test_wires()
    print("Street %d models | %d signs | %d lights | %d shapes | %d rays | %d poses | %d checks | %d errors" % [props.size(), signs, bulbs, shapes, casts, poses, checks, errors])
    world.queue_free()
    await process_frame
    quit(int(errors>0))


func test_wires() -> void:
    var a := Vector3(4.26,3.31,-1.568)
    var b := Vector3(-2.81,4.53,3.287)
    var c := kit.festoon(a,b)
    world.add_child(c)
    for j in 2:
        var pin := Street.marker(c,["Left","Right"][j])
        expect(pin.global_position.distance_to([a,b][j])<.0001,"Light string mount")
    c.free()
    expect(kit.festoon(a,a)==null,"Zero string")
    for one in range(890,893):
        for two in range(890,893):
            var m := kit.prop(one)
            var n := kit.prop(two)
            world.add_child(m)
            world.add_child(n)
            for angle in [0,.36,1.434,2.87]:
                m.position=a
                m.rotation.y=angle
                n.rotation.y=angle+2.9
                n.position=a+m.basis*Vector3(.71,1.28,-18.481)
                for k in kit.record(m).wire_rows.size():
                    for l in kit.record(n).wire_rows.size():
                        var span := kit.wires(m,n,k,l)
                        if (one==892)!=(two==892):
                            expect(span==null,"Mismatched crossarms")
                            continue
                        expect(span!=null,"Missing span")
                        if not span:
                            continue
                        world.add_child(span)
                        var pairs: Array = span.get_meta("pairs")
                        var size := 2 if one==892 else 4
                        expect(pairs.size()==size,"Cable count")
                        for i in 4:
                            var label := "Cable_%d" % i
                            var line := span.find_child(label,true,false) as Node3D
                            expect(line.visible==(i<size),"Unused lines")
                            if not line.visible:
                                continue
                            for j in 2:
                                var pin := Street.marker(span,label+["Start","End"][j])
                                var actual := pin.global_position
                                expect(actual.distance_to(pairs[i][j])<.0001, "Wire endpoint")
                                var pole := m if not j else n
                                var shortest := INF
                                for name in kit.record(pole).wire_rows[k if not j else l]:
                                    shortest=minf(shortest,actual.distance_to(Street.marker(pole,name).global_position))
                                expect(shortest<.0001,"Missed insulator")
                        span.free()
            m.free()
            n.free()


func test_bays() -> void:
    var model: Node3D=props[914]
    var boxes: Array = kit.record(model).lockers
    var w:=Vector3(.452,.313,.604)
    expect(kit.locker(model,0,true)==null,"Missing locker")
    expect(kit.locker(model,17,true)==null,"Missing locker")
    expect(kit.locker(model,3,true,Vector3(.7,.3,.18))==null,"Too wide")
    expect(kit.locker(model,5,true,Vector3(.2,.5,.2))==null,"Too tall")
    var probes := []
    for i in boxes.size():
        var slot := Street.marker(model,boxes[i].anchor)
        var sample := slot.position+Vector3.UP*.179
        probes.append(sample)
        expect(not ray(model,sample+Vector3.BACK*1.24,sample).is_empty(),"Door closed")
        expect(kit.locker(model,i+1,true,w)==slot,"Select locker")
    await physics_frame
    await physics_frame
    for i in boxes.size():
        var sample: Vector3=probes[i]
        expect(ray(model,sample+Vector3.BACK*1.24,sample).is_empty(),"Lobby clearance")
        expect(not ray(model,sample,sample-Vector3.UP*.216).is_empty(),"Shelf")
        kit.locker(model,i+1,false)
    await physics_frame
    await physics_frame
    for sample: Vector3 in probes:
        expect(not ray(model,sample+Vector3.BACK*1.24,sample).is_empty(),"Door reclosed")


func test_park() -> void:
    for id in [920,927]:
        var basin: Node3D=props[id]
        for setting: Array in [[false,true],[true,false],[true,true]]:
            expect(kit.water(basin,setting[0],setting[1]),"Basin")
            var pool := basin.find_child("Pool",true,false) as Node3D
            expect(pool.visible==setting[0],"Pool state")
            if id==920:
                var jets := basin.find_child("Jets",true,false) as Node3D
                expect(jets.visible==(setting[0] and setting[1]),"Jet state")
    var rack: Node3D=props[908]
    for angle: float in [0.0,1.428,3.747]:
        rack.rotation.y=angle
        for turn in [false,true]:
            var parked: Array[Node3D] = []
            for i in range(1,5):
                var bike := kit.park(rack,i,turn)
                expect(bike != null and kit.park(rack,i) == null,"Rack space %d"%i)
                if bike == null:
                    continue
                parked.append(bike)
                var axle := bike.find_child("FrontWheel",true,false) as Node3D
                var rear := bike.find_child("RearWheel",true,false) as Node3D
                var pin := Street.marker(rack,"Bike%d"%i).global_position
                var radius := float(kit.record(bike).wheel_radius)
                for phase in [0,43,171]:
                    Motion.pose(bike,kit.record(bike),"FrontWheel",phase)
                    Motion.pose(bike,kit.record(bike),"RearWheel",phase+76)
                    var point := axle.global_position-Vector3.UP*radius
                    expect(point.distance_to(pin)<.0001,"Front tyre in rack")
                    expect(absf(rack.to_local(rear.global_position).y-radius)<.0001,"Rear tyre on floor")
            for bike in parked:
                bike.free()
    rack.rotation=Vector3.ZERO
    expect(kit.park(rack,5)==null,"Invalid position")
    var well: Node3D=props[928]
    var spec:=kit.record(well)
    var drum:=well.find_child("Spindle",true,false) as Node3D
    var rope:=well.find_child("Rope",true,false) as Node3D
    var bucket:=well.find_child("Bucket",true,false) as Node3D
    var start:=bucket.position
    for i in range(31):
        var lift:=float(spec.motion.Bucket.range[1])/30.0*i
        expect(Motion.pose(well,spec,"Bucket",lift),"Winding")
        expect(bucket.position.distance_to(start+Vector3.UP*lift)<.0001,"Well bucket")
        expect(absf(rope.scale.y*float(spec.falls[0].length)+lift-float(spec.falls[0].length))<.0001,"Line")
        expect(drum.basis.is_equal_approx(Basis(Vector3.RIGHT,-lift/.159)),"Crank")
    Motion.reset(well)


func test_farm() -> void:
    var gate: Node3D=props[941]
    var previous:=gate.rotation.y
    gate.rotation.y=1.143
    for side in [-1,1]:
        var last:=gate
        for angle in [0,-31,21.7,45,-35]:
            var left := Street.marker(last,"FenceR" if side==1 else "FenceL")
            var rail := kit.fence(last,side,angle,true)
            var target:=Street.marker(rail,"FenceL" if side==1 else "FenceR")
            expect(left.global_position.distance_to(target.global_position)<.0001,"Fence post")
            expect(rail.find_child("PostL" if side==1 else "PostR",true,false)==null,"Duplicate fence post")
            expect(kit.fence(last,side,angle,true)==null,"Duplicate bay")
            last=rail
    gate.rotation.y=previous
    var wagon: Node3D=props[944]
    var stack:=wagon.find_child("Bales",true,false) as Node3D
    expect(kit.stock(wagon) and not stack.visible,"Unload wagon")
    var record:=kit.record(wagon)
    for front: int in range(261,270):
        var rear:=530-front
        expect(kit.stock(wagon,front,rear),"Stock")
        for i in 2:
            var load_id:int=[front,rear][i]
            var pin:=Street.marker(wagon,["FrontLoad","RearLoad"][i])
            var body:=pin.get_node("FarmCargo") as Node3D
            var dim:Dictionary=library.assets[load_id]
            expect(absf(body.position.y+dim.minimum[1]-.0007)<.00005,"Wagon height")
            expect(maxf(dim.size[0],dim.size[2])<record.wagon.span[0],"Bay size")
    expect(not kit.stock(wagon,261,1),"Invalid crop")
    expect(not kit.stock(wagon,261,269,true),"Wagon already loaded")
    expect(kit.stock(wagon,0,0,true) and stack.visible,"Reload hay")
    var scales: Node3D=props[939]
    for i in range(-14,15,2):
        expect(Motion.pose(scales,kit.record(scales),"Yoke",i),"Yoke")
        for pan in ["PanL","PanR"]:
            var node:=scales.find_child(pan,true,false) as Node3D
            expect(node.global_basis.y.distance_to(Vector3.UP)<.00001,"Suspended weight")
    Motion.reset(scales)


func test_harvest() -> void:
    var basket:=Node3D.new()
    world.add_child(basket)
    basket.rotation.y=1.223
    basket.position=Vector3(6.4,1.28,1.591)
    for i in range(951,960):
        var model: Node3D=props[i]
        model.rotation.y=1.43
        var spec: Dictionary=kit.record(model).crop
        var peg:=Street.marker(model,"Harvest")
        var piece:=kit.pick(model,basket)
        expect(piece!=null and piece.global_position.distance_to(peg.global_position)<.00012,"Pick %d" % i)
        expect(not kit.pick(model,basket),"Already picked")
        piece.global_position += model.global_basis*Library.vector(spec.exit)*float(spec.release)
        expect(kit.restore(model) and piece.global_position.distance_to(peg.global_position)<.00012,"Return crop")
        expect(not kit.restore(model),"Already returned")
        model.rotation.y=0.0
    basket.queue_free()
    var model: Node3D=props[950]
    var spec: Dictionary=kit.record(model).unwind
    var hub:=model.find_child("Roll",true,false) as Node3D
    var strip:=model.find_child("Swath",true,false) as Node3D
    var other:=kit.prop(950,true)
    var cylinder:=model.get_node("StreetBody/RollBounds") as CollisionShape3D
    var cover:=model.get_node("StreetBody/SwathBounds") as CollisionShape3D
    for i in range(24,-1,-1):
        var distance:=float(spec.travel)*i/24.0
        expect(kit.unroll(model,distance),"Unroll")
        var radius:=hub.scale.y*float(spec.radius)
        expect(absf(PI*(spec.radius*spec.radius-radius*radius)-spec.thickness*distance)<.0001,"Area")
        expect(absf(hub.position.y-radius-spec.thickness)<.0001,"Roll height")
        expect(absf(hub.position.z-strip.position.z+strip.scale.z*spec.span)<.0001,"Seam")
        expect(absf((cylinder.shape as CylinderShape3D).radius-radius)<.0001 and cylinder.position.distance_to(hub.position)<.00001,"Hub radius")
        expect(absf((cover.shape as BoxShape3D).size.z-distance-spec.span)<.0001,"Straw length")
        expect(absf((other.get_node("StreetBody/RollBounds").shape as CylinderShape3D).radius-spec.radius)<.00001,"Shared radius")
        await physics_frame
        var hit:=ray(model,hub.position+Vector3.UP*1.1,hub.position)
        expect(not hit.is_empty() and absf(hit.position.y-hub.global_position.y-radius)<.003,"Laid bale ray")
    other.free()


func test_marina() -> void:
    var quay: Node3D=props[969]
    var marker: Node3D=props[961]
    var tide: Node3D=props[966]
    var life: Node3D=props[967]
    var stand: Node3D=props[965]
    quay.rotation.y=1.312
    var gear:=kit.moor(quay,true)
    expect(gear.size()==5 and kit.moor(quay).is_empty(),"Mooring fittings")
    expect(Street.marker(gear.Rail,"Quay").global_position.distance_to(Street.marker(quay,"Rail").global_position)<.0005,"Quay rail datum")
    var hand:=Node3D.new()
    world.add_child(hand)
    hand.position=Vector3(-21,1,1)
    hand.rotation.y=-1.157
    var ring:=kit.life_ring(life,hand)
    expect(ring!=null and ring.get_parent()==hand and not kit.life_ring(life,hand),"Life ring")
    ring.position=Vector3.ZERO
    expect(kit.restore(life) and ring.get_parent()!=hand,"Restow")
    var gauge:=tide.find_child("Float",true,false) as Node3D
    var minnow:=stand.find_child("Dinghy",true,false) as Node3D
    var home:=minnow.transform
    for j in range(-15,16):
        var level:=j*.127
        expect(kit.tide(marker,level) and kit.tide(quay,level) and kit.tide(tide,level),"Tide")
        for m in [marker,quay]:
            expect(absf(Street.marker(m,"Waterline").global_position.y-level)<.0001,"Water")
        expect(absf(gauge.global_position.y-level)<.0001,"Float")
        for n in [1,2]:
            expect(absf(Street.marker(gear.Fishing,"Water"+str(n)).global_position.y-level)<.0001,"Rods")
        var dest:=Vector3(j*.13,level,3.261)
        var heading:=j*.214
        var boat:=kit.launch(stand,hand,dest,heading)
        expect(boat==minnow and not kit.launch(stand,hand,dest),"Launch")
        expect(Street.marker(boat,"Waterline").global_position.distance_to(hand.to_global(dest))<.00013,"Keel")
        var seat:=Motion.transform_in_asset(hand,Street.marker(boat,"Row"))
        var bow:=Motion.position_in_asset(hand,Street.marker(boat,"Bow"))
        var ahead:=Vector3.BACK.rotated(Vector3.UP,heading)
        expect(seat.basis.y.distance_to(Vector3.UP)<.0001 and seat.basis.z.distance_to(ahead)<.0001,"Heading")
        expect(absf(seat.origin.y-level-.268)<.0001 and (bow-dest).dot(ahead)>1.88,"Freeboard")
        expect(kit.restore(stand) and minnow.transform.is_equal_approx(home),"Restored dinghy")
    expect(not kit.tide(tide,1.98) and not kit.tide(tide,-2.0),"Tide range")
    for i in 81:
        expect(kit.litres(quay,i),"Litres")
    expect(not kit.litres(quay,-.1) and not kit.litres(quay,80.1),"Gauge limits")
    var pole: Node3D=props[968]
    var spec:=kit.record(pole)
    for i in [1,2]:
        var line:=pole.find_child("Line"+str(i),true,false) as Node3D
        var wheel:=pole.find_child("Reel"+str(i),true,false) as Node3D
        var still:=pole.find_child("Reel"+str(3-i),true,false) as Node3D
        var length:=float(spec.falls[i-1].length)
        for j in range(-13,16):
            var d:=float(j)*.062
            expect(Motion.pose(pole,spec,"Float"+str(i),d),"Rod motion")
            expect(absf(line.scale.y*length+d-length)<.0001,"Rod length")
            expect(wheel.basis.is_equal_approx(Basis(Vector3.RIGHT,-d/.071)) and still.basis.is_equal_approx(Basis.IDENTITY),"Reel")
        Motion.reset(pole)
    hand.queue_free()


func test_hill() -> void:
    var chair: Node3D=props[976]
    var carriage:=chair.find_child("Carriage",true,false) as Node3D
    var start:=Vector3(-11.324,17.476,6.182)
    for j in range(-23,24,2):
        var target:=start+Vector3(16,20*tan(deg_to_rad(j)),12)
        for step in 6:
            var u:=float(step)*.2
            expect(kit.hang(chair,start,target,u),"Attach chairlift")
            expect(Street.marker(chair,"Cable").position.distance_to(carriage.position)<.0001,"Cable pivot")
            expect(Street.marker(chair,"Cable").global_position.distance_to(start.lerp(target,u))<.0001,"Cable position")
            expect(carriage.global_basis.z.distance_to((target-start).normalized())<.0001,"Grip slope")
            expect(kit.seat(chair,1).global_basis.y.distance_to(Vector3.UP)<.0001,"Chair attitude")
    expect(not kit.hang(chair,start,start,.5) and not kit.hang(chair,start,start+Vector3(1,2,0),.8),"Slope out of range")
    var hand:=Node3D.new()
    world.add_child(hand)
    for i in [970,974,977,979]:
        var model: Node3D=props[i]
        if i==977:
            expect(not kit.collect(model,hand),"Closed cabinet")
            Motion.pose(model,kit.record(model),"Door",-98)
        var item:=kit.collect(model,hand)
        expect(item and item.get_parent()==hand,"Lift ski gear")
        if item:
            item.position=Vector3.ONE
        expect(kit.restore(model),"Return ski gear")
        Motion.reset(model)
    hand.queue_free()
    var cannon: Node3D=props[972]
    for j in range(45):
        Motion.pose(cannon,kit.record(cannon),"Nozzle",-j)
        var jet:=Motion.transform_in_asset(cannon,Street.marker(cannon,"Jet"))
        expect(jet.basis.z.distance_to(Vector3.BACK.rotated(Vector3.RIGHT,deg_to_rad(-j)))<.0001,"Jet direction")
    Motion.reset(cannon)


func test_campsite() -> void:
    var tent: Node3D=props[980]
    var chair: Node3D=props[982]
    var grill: Node3D=props[983]
    var rack: Node3D=props[989]
    var bag: Node3D=props[986]
    var contents:=kit.furnish(tent,true,true)
    expect(contents.size()==2 and kit.furnish(tent).is_empty(),"Furnish once")
    for key in contents:
        expect(contents[key].global_position.distance_to(Street.marker(tent,key).global_position)<.0001,"Campsite layout")
    var home:=chair.transform
    var first:=chair.find_child("Fold",true,false) as Node3D
    var inner:=chair.find_child("Inner",true,false) as Node3D
    var back:=chair.find_child("Upright",true,false) as Node3D
    var front:=Street.marker(chair,"FrontRail")
    var cloth:=chair.find_child("Sling",true,false) as Node3D
    for i in range(25,-1,-1):
        expect(kit.fold(chair,i/25.0),"Collapse")
        expect(back.global_basis.is_equal_approx(Basis.IDENTITY),"Vertical")
        expect((cloth.to_global(Vector3.BACK*.614)).distance_to(front.global_position)<.00011,"Fabric seat")
        var foot1:=first.to_global(Vector3(0,-.258,.307))
        var foot2:=inner.to_global(Vector3(0,-.258,-.307))
        expect(absf(foot1.y-.041)<.0001 and absf(foot2.y-.041)<.0001,"Feet")
    expect(chair.transform.is_equal_approx(home),"Folding drift")
    var group:=Node3D.new()
    world.add_child(group)
    expect(kit.collect(grill,group)==null,"Lid closed")
    Motion.pose(grill,kit.record(grill),"Lid",-104)
    for stuff in [grill,bag]:
        expect(kit.collect(stuff,group)!=null and kit.restore(stuff),"Return to camp")
    Motion.reset(grill)
    for fire in [props[981],grill]:
        var ember:=fire.find_child(kit.record(fire).ember,true,false) as Node3D
        for on in [false,true,false]:
            expect(kit.lights(fire,"On" if on else "Off",on)==int(on) and ember.visible==on,"Campfire out")
    for i in range(-8,9):
        var place:=Vector3(0,i*.121,3.451)
        var heading:=i*.736
        var vessel:=kit.launch(rack,group,place,heading)
        expect(vessel!=null and Street.marker(vessel,"Waterline").global_position.distance_to(place)<.0001,"Launch canoe")
        expect(absf(Street.marker(vessel,"Row").global_position.y-place.y-.203)<.0001,"Canoe seat")
        expect((Street.marker(vessel,"Bow").global_position-place).dot(Vector3.BACK.rotated(Vector3.UP,heading))>2,"Canoe direction")
        expect(kit.restore(rack),"Stow canoe")
    group.queue_free()


func test_pump() -> void:
    var jack: Node3D=props[992]
    var row:=kit.record(jack)
    var crank:=jack.find_child("Crank",true,false) as Node3D
    var beam:=jack.find_child("WalkingBeam",true,false) as Node3D
    var bar:=jack.find_child("Pitman",true,false) as Node3D
    var wire:=jack.find_child("Bridle",true,false) as Node3D
    var rod:=jack.find_child("PolishRod",true,false) as Node3D
    var top:=beam.position+Vector3.LEFT*float(row.pumpjack.span)-bar.position
    var start:=bar.transform
    for degrees in range(-360,361,3):
        expect(Motion.pose(jack,row,"Crank",degrees),"Pump crank")
        var high:=beam.transform*(Vector3.LEFT*float(row.pumpjack.span))
        var low:=crank.transform*(Vector3.RIGHT*float(row.pumpjack.radius))
        expect((bar.transform*top).distance_to(high)<.00002,"Pump upper pin")
        expect(bar.position.distance_to(low)<.00002,"Pump lower pin")
        expect((wire.transform*(Vector3.DOWN*1.507)).distance_to(rod.position+Vector3.UP*.053)<.00002,"Polish rod")
    Motion.reset(jack)
    expect(bar.transform.is_equal_approx(start),"Pump reset")
    var hand:=Node3D.new()
    world.add_child(hand)
    for id in [991,993]:
        if props.has(id):
            expect(kit.collect(props[id],hand)!=null and kit.restore(props[id]),"Collect field sample")
    hand.queue_free()


func test_rail() -> void:
    var roads:=Street.Routes.new(library)
    var cart:=kit.prop(991)
    var contact:=0
    for id in range(690,700):
        var track:=roads.segment(id)
        world.add_child(track)
        track.add_child(cart)
        var row:=roads.record(track)
        for key in row.courses:
            var course: Dictionary=row.courses[key]
            if course.mode!="rail":
                expect(not kit.roll_cart(cart,roads,key,2.0),"Rail mode")
                continue
            var length:=minf(Street.Routes.length(course),float(course.get("limit",INF)))
            expect(not kit.roll_cart(cart,roads,key,-.1),"Cart end stop")
            for j in 29:
                var travel:=lerpf(.7,length-.7,j/28.0)
                expect(kit.roll_cart(cart,roads,key,travel),"Cart path %d" % id)
                for i in 2:
                    var axle:=cart.find_child("Axle_"+str(i+1),true,false) as Node3D
                    var target:=roads.sample(track,key,travel+(.687 if i==0 else -.687))
                    var p:=cart.transform*axle.position
                    expect(p.distance_to(target.origin+target.basis.y*.2514)<.004,"Axle above track %d" % id)
                    expect(axle.basis.y.distance_to(Vector3.UP.rotated(Vector3.RIGHT,travel/.251))<.0001,"Axle rotation")
                    contact+=1
        track.remove_child(cart)
        track.queue_free()
    cart.free()
    print("Mine cart axle positions ",contact)
    var grid: Node3D=props[997]
    for i in 27:
        for j in 41:
            var p:=Vector3((i-13)*.209,0,(j-20)*.061)
            var hit:=ray(grid,p+.31*Vector3.UP,p+.61*Vector3.DOWN)
            expect(not hit.is_empty() and absf(grid.to_local(hit.position).y)<.0001,"Smooth cattle grid")
    var sluice: Node3D=props[999]
    var group:=Node3D.new()
    world.add_child(group)
    expect(kit.wash(sluice,true) and not kit.collect(sluice,group),"Open head gate")
    expect(kit.wash(sluice,false) and kit.collect(sluice,group)!=null,"Remove catch")
    expect(not kit.wash(sluice,true) and kit.restore(sluice) and kit.wash(sluice,true),"Catch restored")
    group.queue_free()


func test_lab() -> void:
    var site: Node3D=props[1000]
    var panel:=site.find_child("Collector",true,false) as Node3D
    var normal:=Vector3.UP.rotated(Vector3.RIGHT,deg_to_rad(24))
    for yaw in [0,17,64,257]:
        site.rotation_degrees.y=yaw
        for t in [0,11,55,72,78]:
            for j in 13:
                var sun:=Vector3.UP.rotated(Vector3.RIGHT,deg_to_rad(t)).rotated(Vector3.UP,j*TAU/13)
                expect(kit.aim_sun(site,sun*3.845),"Sun vector")
                expect((panel.global_basis*normal).distance_to(sun)<.00002,"Panel normal")
    expect(not kit.aim_sun(site,Vector3.DOWN) and not kit.aim_sun(site,Vector3.ZERO),"Sun below horizon")
    expect(kit.aim_sun(site,Vector3.LEFT) and absf((panel.global_basis*normal).y-sin(deg_to_rad(12)))<.00002,"Tilt limit")
    var shower: Node3D=props[1004]
    var jets:=shower.find_child("Jets",true,false) as Node3D
    for on in [true,false]:
        expect(kit.rinse(shower,on) and jets.visible==on,"Shower")
    for state in ["Safe","Key","Test","Safe"]:
        expect(kit.console(props[1002],state),"Control panel")
    var hand:=Node3D.new()
    world.add_child(hand)
    for id in [1003,1005]:
        expect(kit.collect(props[id],hand)!=null and kit.restore(props[id]),"Station removable")
    hand.queue_free()
    var portal: Node3D=props[1007]
    for step in 46:
        var lift:=3.036*step/45.0
        expect(Motion.pose(portal,kit.record(portal),"ReaderWest",lift),"Scan motion")
        for part in ["ReaderWest","ReaderEast"]:
            var node:=portal.find_child(part,true,false) as Node3D
            expect(absf(node.position.y-1.033-lift)<.00001,"Scan sync")


func test_gala() -> void:
    var flags: Node3D=props[1011]
    var start:=Street.marker(flags,"Left").position
    var end:=Street.marker(flags,"Right").position
    var bulbs_node:=kit.festoon(start,end)
    flags.add_child(bulbs_node)
    var booth: Node3D=props[1013]
    var confetti: Node3D=props[1018]
    var kite: Node3D=props[1017]
    for j in range(36,-1,-1):
        var u:=j/36.0
        expect(kit.curtain(booth,u),"Booth curtain")
        for k in range(1,6):
            var node:=booth.find_child("Fold"+str(k),true,false) as Node3D
            expect(absf(node.position.x-(-.839+.213*k-.191*k*u))<.00001,"Fold travel")
        expect(kit.burst(confetti,u),"Confetti spread")
        for spray in kit.record(confetti).confetti:
            var piece:=confetti.find_child(spray.source,true,false) as Node3D
            var socket:=Street.marker(confetti,spray.origin)
            expect(piece.position.distance_to(socket.position)<.0001,"Paper left the tube")
            expect(piece.visible==(u>0),"Confetti visibility")
        var p:=Vector3(u*7,4+u*3,-2)
        var roll:=Basis(Vector3.BACK,TAU*u)*Basis(Vector3.RIGHT,-.7)
        expect(kit.place_kite(kite,p,roll),"Kite placement")
        expect((kite.transform*Street.marker(kite,"Tow").position).distance_to(p)<.0001,"Bridle")
    var hand:=Node3D.new()
    world.add_child(hand)
    for i in [1009,1013]:
        expect(kit.collect(props[i],hand)!=null and kit.restore(props[i]),"Return bouquet or print")
    hand.queue_free()

