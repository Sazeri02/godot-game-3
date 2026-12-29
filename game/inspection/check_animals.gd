## Verify the actual imported foot and attachment nodes, including tilted heads.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Animals := preload("res://inspection/animals.gd")
const Motion := preload("res://inspection/motion.gd")
const Passages := preload("res://inspection/passages.gd")
var library: Library
var animals: Animals
var checks := 0
var errors := 0
var count := 0
var stances := 0
var swings := 0
var flights := 0
var eyes := 0
var tracks := 0
var rays := 0
var solids := 0
var herd := []

func _init() -> void:
    call_deferred("run")

func expect(ok: bool, message: String) -> void:
    checks += 1
    if not ok:
        if errors<18:
            push_error(message)
        errors += 1

func check_stride(model: Node3D, row: Dictionary) -> void:
    var travel := float(row.stride.travel)
    var axis := Animals.stride_axis(row)
    var last := {}
    var steps := range(-24,122)
    # Reverse without resetting the chains. A planted sole must stay put
    # even while retracing the path through the cycle boundary.
    steps.append_array(range(120,-25,-1))
    for i: int in steps:
        var distance := (i/96.0)*travel
        if not animals.walk(model,distance):
            expect(false,"%s walk %.4f" % [row.name,distance])
            return
        for chain in row.stride.chains:
            var marker := Animals.marker(model,chain.sole)
            var t := Motion.transform_in_asset(model,marker)
            var phase := fposmod(distance/travel+float(chain.phase),1.0)
            var base := Library.vector(row.anchors[chain.sole])
            var delta := t.origin-base
            var msg := "%s %s %.4f" % [row.name,chain.sole,distance]
            expect(absf(delta.dot(Vector3.UP.cross(axis)))<.00002 and t.basis.y.distance_to(Vector3.UP)<.00002, "Foot roll "+msg)
            expect(t.origin.y>=-.00003 and absf(delta.dot(axis))<travel*.358, "Foot bounds "+msg)
            if phase<=.56:
                expect(absf(t.origin.y)<.00003,"Foot height "+msg)
                if last.has(chain.hip):
                    expect(absf(t.origin.dot(axis)+distance-float(last[chain.hip]))<.00002,"Foot slide "+msg)
                last[chain.hip] = t.origin.dot(axis)+distance
                stances += 1
            else:
                if phase>.71 and phase<.84:
                    expect(t.origin.y>.132*travel,"Low swing "+msg)
                last.erase(chain.hip)
                swings += 1
    Motion.reset(model)
    for chain in row.stride.chains:
        var sole := Animals.marker(model,chain.sole)
        expect(Motion.position_in_asset(model,sole).distance_to(Library.vector(row.anchors[chain.sole]))<.00002,"Stride reset "+row.name)

func check_blink(model: Node3D, row: Dictionary) -> void:
    for key: String in row.get("blinks",{}):
        var pair := model.find_child(key,true,false) as Node3D
        var initial := pair.transform
        var n := Library.vector(row.blinks[key]).normalized()
        for u: float in [0,.5,1,.85,.2,0]:
            expect(animals.blink(model,u,key),"Missing eyes "+row.name)
            expect(pair.position.distance_to(initial.origin)<.00001 and absf((pair.basis*n).length()-(1-.924*u))<.0001,"Lid hinge "+row.name)
        expect(pair.transform.is_equal_approx(initial),"Blink reset "+row.name)
        eyes += 1

func check_delivery() -> void:
    var passages := Passages.new(library)
    var truck := passages.loaded(1,1021)
    expect(is_instance_valid(truck),"Missing bear shipment")
    if not truck:
        return
    var site := Animals.marker(truck,"Deck")
    var bear := animals.bind(site.get_child(0),1021)
    var pad := Animals.marker(bear,"Pad")
    expect(Motion.position_in_asset(truck,pad).distance_to(Library.vector(library.assets[1].anchors.Deck)) < .0001,"Bear seat")
    var head := bear.find_child("Head",true,false) as Node3D
    var home := Motion.position_in_asset(bear,head)
    var initial := pad.transform
    for i in 129:
        expect(animals.sleep_cycle(bear,i/64.0),"Breath")
        var here := Motion.position_in_asset(bear,head)
        expect(pad.transform.is_equal_approx(initial) and here.z>0,"Cushion")
        if i%64==32:
            expect(absf(here.y-home.y-.024)<.0001,"Chest lift")
        if i%64==0:
            expect(here.distance_to(home)<.00001,"Cycle")
    Motion.reset(bear)
    expect(bear.basis.z.dot(Vector3.FORWARD)>.9999,"Face rear")
    truck.free()

func physics() -> void:
    await physics_frame
    await physics_frame
    for model: Node3D in herd:
        var row := animals.record(model)
        for box: Dictionary in row.bodies:
            var center := model.to_global(Library.vector(box.p))
            var up := Vector3.UP*(float(box.size[1])*.5+.023)
            var query := PhysicsRayQueryParameters3D.create(center+up,center-up)
            query.hit_from_inside=true
            var result := model.get_world_3d().direct_space_state.intersect_ray(query)
            expect(not result.is_empty() and model.is_ancestor_of(result.collider),"Miss "+row.name)
            rays += 1

func run() -> void:
    var args := OS.get_cmdline_user_args()
    library = Library.new("--packed" in args)
    animals = Animals.new(library)
    for id in range(1020,1065):
        if not library.assets.has(id):
            continue
        var model := animals.animal(id,true)
        expect(is_instance_valid(model), "Could not instance %s" % id)
        if not model:
            continue
        var row := animals.record(model)
        model.position = Vector3(count*9,0,.66)
        model.rotation.y = id*.371
        root.add_child(model)
        herd.append(model)
        var n := int(model.get_meta("animal_bounds",0))
        expect(n>0 and n==row.get("bodies",[]).size() and animals.solid(model)==0,"Contact proxies "+row.name)
        solids += n
        expect(row.has("motion") and not row.motion.is_empty(),"Poses "+row.name)
        if row.has("stride"):
            check_stride(model,row)
        if row.has("flight"):
            check_flight(model,row)
        check_blink(model,row)
        check_cycle(model,row)
        if row.has("hop"):
            check_hop(model,row)
        check_fittings(model,row)
        count += 1
    if library.assets.has(1021):
        check_delivery()
    if library.assets.has(1050):
        check_aquarium()
    await physics()
    if "--draft" not in args:
        expect(count==45,"Incomplete catalogue")
    expect(count>0 and solids>=count,"Empty herd")
    print("Wildlife ",count," models | ",solids," shapes | ",rays," rays | ",stances," planted steps | ",swings," lifts | ",eyes," blinking sets | ",tracks," gesture tracks | ",flights," wing poses | ",checks," checks | ",errors," errors")
    for model in herd:
        model.free()
    quit(0 if errors==0 else 1)


func check_fittings(model: Node3D, row: Dictionary) -> void:
    for vehicle in row.get("transport",{}):
        var scene := library.instance(int(vehicle))
        var animal := animals.carry(scene,int(vehicle),int(row.id))
        var s: Dictionary = row.transport[vehicle]
        expect(animal!=null,"Animal carrier "+row.name)
        if animal:
            var source := Animals.marker(animal,s.cargo)
            var seat := Animals.marker(scene,s.carrier)
            expect(Motion.position_in_asset(scene,source).distance_to(Motion.position_in_asset(scene,seat))<.000015,"Carrier marker "+row.name)
            if int(vehicle)==86:
                for u in 35:
                    expect(Motion.pose(scene,library.assets[86],"Ramp",-106.5*u/34.0),"Ramp pose "+row.name)
                    expect(Motion.position_in_asset(scene,source).distance_to(Motion.position_in_asset(scene,seat))<.000015,"Seat moved with ramp "+row.name)
        scene.free()
    if row.has("waterline"):
        var y0 := model.position.y
        expect(animals.waterline(model,1.624),"Set waterline "+row.name)
        expect(absf(model.position.y+float(row.waterline)-1.624)<.00001,"Depth "+row.name)
        for key in row.get("paddle",[]):
            expect(not model.find_child(key,true,false).visible,"Paddling "+row.name)
        expect(animals.waterline(model,y0,false) and is_equal_approx(y0,model.position.y),"Shore "+row.name)
    for name in row.get("removable",[]):
        var box := Node3D.new()
        root.add_child(box)
        box.position=Vector3(-1.36,2.1,3.911)
        box.rotation_degrees.y=167
        var piece := model.find_child(name,true,false) as Node3D
        var rest := piece.global_transform
        var host := piece.get_parent()
        var item := animals.pick(model,name,box)
        expect(item==piece and piece.get_parent()==box,"Take "+name)
        if item:
            var rise := float(row.motion[name].range[1])
            expect(item.global_position.distance_to(rest.origin+Vector3.UP*rise)<.0001,"Lift "+name)
            item.position=Vector3.ZERO
            expect(animals.restore(model) and piece.get_parent()==host and piece.global_transform.is_equal_approx(rest),"Return "+name)
        box.free()


func check_cycle(model: Node3D, row: Dictionary) -> void:
    if not row.has("rhythm"):
        return
    var rest := {}
    for key: String in row.rhythm:
        rest[key] = model.find_child(key,true,false).transform
        tracks += 1
    var start := {}
    var moved := {}
    for i in range(65):
        expect(animals.cycle(model,i/64.0),"Cycle "+row.name)
        for key: String in row.rhythm:
            var node := model.find_child(key,true,false) as Node3D
            if i==0:
                start[key]=node.transform
            elif i==64:
                expect(node.transform.is_equal_approx(start[key]) and moved.has(key), "Seam "+row.name+" "+key)
            elif not node.transform.is_equal_approx(start[key]):
                moved[key]=true
    Motion.reset(model)
    for key: String in row.rhythm:
        expect(model.find_child(key,true,false).transform.is_equal_approx(rest[key]),"Gesture reset "+row.name+" "+key)


func check_hop(model: Node3D, row: Dictionary) -> void:
    var start := model.transform
    var journey := float(row.hop.travel)
    for i in 97:
        var u := i/96.0
        expect(animals.hop(model,u,start),"Hop "+row.name)
        var local := Transform3D(start.basis.inverse()*model.basis,start.basis.inverse()*(model.position-start.origin))
        expect(absf(local.origin.x)<.00002 and absf(local.origin.z-u*journey)<.00002,"Travel "+row.name)
        if i==48:
            expect(absf(local.origin.y-float(row.hop.height))<.00002,"Hop height "+row.name)
        for key in ["Toe_L","Toe_R"]:
            var toe := Animals.marker(model,key)
            var dy := (local*Motion.position_in_asset(model,toe)).y
            expect(dy>=-.00002,"Hop under floor "+key)
            if i in [0,96]:
                expect(absf(dy)<.00002,"Missed touchdown "+key)
    expect(animals.hop(model,1.0,start,false) and model.transform.is_equal_approx(start),"Reset hop")
    model.transform=start
    Motion.reset(model)


func check_aquarium() -> void:
    var a := library.instance(303)
    var b := library.instance(303)
    var residents := []
    a.position=Vector3(-2.82,1.38,3.116)
    a.rotation=Vector3(-.02,1.16,.046)
    for slot in [0,4]:
        expect(not animals.stock(a,slot),"Missing slot")
    for j in range(1,4):
        var host:=a.find_child("Goldfish_%d" % j,true,false) as Node3D
        var other:=b.find_child("Goldfish_%d" % j,true,false) as Node3D
        var comet:=animals.stock(a,j)
        expect(comet!=null and animals.stock(a,j)==null and not host.visible and other.visible,"Swap")
        if not comet:
            continue
        residents.append(comet)
        for t in range(57):
            var phase:=t/56.0
            expect(animals.tank_pose(comet,1.5+14.5*sin(TAU*phase),phase*2),"Tank pose")
            expect(comet.position.distance_to(Motion.position_in_asset(a,host))<.00001,"Swim centre")
    for j in residents.size():
        expect(animals.unstock(residents[j]),"Remove comet")
        expect(a.find_child("Goldfish_%d" % (j+1),true,false).visible, "Original swimmer")
    a.free()
    b.free()


func check_flight(model: Node3D,row: Dictionary) -> void:
    var right:=Animals.marker(model,"Wingtip_R")
    var left:=Animals.marker(model,"Wingtip_L")
    var first:=Motion.position_in_asset(model,right)
    var reach:=0.0
    var high:=0.0
    var low:=0.0
    for i in 193:
        var extension:=clampf(minf(i,192-i)/48.0,0,1)
        expect(animals.flight(model,extension,i/32.0),"Flight "+row.name)
        var r:=Motion.position_in_asset(model,right)
        var l:=Motion.position_in_asset(model,left)
        expect(r.x>0 and r.distance_to(l*Vector3(-1,1,1))<.00003,"Wing symmetry "+row.name)
        if extension>.999:
            reach=maxf(reach,r.x)
            high=maxf(high,r.y-first.y)
            low=minf(low,r.y-first.y)
            for side in ["_L","_R"]:
                var foot := Animals.marker(model,"Foot"+side)
                expect(Motion.position_in_asset(model,foot).y>row.size[1]*.021, "Foot tuck "+row.name)
        flights += 1
    expect(reach>float(row.size[0]) and high-low>reach*.564,"Fan arc "+row.name)
    expect(first.distance_to(Motion.position_in_asset(model,right))<.00001,"Refold "+row.name)
    Motion.reset(model)

