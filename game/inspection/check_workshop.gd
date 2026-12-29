## Verify all supported garage combinations using real instantiated art.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Shop := preload("res://inspection/workshop.gd")
const Motion := preload("res://inspection/motion.gd")

class Bench extends "res://inspection/library.gd":
    var cache := {}

    func instance(id: int) -> Node3D:
        if not cache.has(id):
            cache[id] = super.instance(id)
        if cache[id] == null:
            return null
        return cache[id].duplicate(0) as Node3D

    func dispose() -> void:
        for source in cache.values():
            if source: source.free()

var bench: Bench
var shop: Shop
var failures := 0
var frames := 0
var fittings := 0
var steering := 0
var swaps := 0

func require(ok: bool, what: String) -> void:
    if not ok:
        if failures < 15:
            printerr(what)
        failures += 1

func location(root: Node3D, part: Node3D, anchor: String) -> Vector3:
    var mark := part.find_child("Mount_"+anchor,true,false) as Node3D
    if not mark:
        require(false,"No marker "+anchor)
        return Vector3.INF
    return Motion.position_in_asset(root,mark)

func expect(root: Node3D, part: Node3D, anchor: String, point: Vector3) -> void:
    var actual := location(root,part,anchor)
    require(actual.distance_to(point)<0.0001,"Fitting "+str(part.name)+" "+anchor+" "+str(actual)+" vs "+str(point))
    fittings += 1

func show_frame(w: int, e: int, b: int) -> void:
    var build := shop.build(w,e,b)
    if build.is_empty():
        require(false,"Build failed %d + %d + %d" % [w,e,b])
        return
    var root: Node3D = build.root
    var frame: Dictionary = bench.assets[140]
    var meta: Dictionary = bench.assets[b]
    var travel := (float(meta.base_length)-float(frame.frame_body_length))*0.5
    expect(root,build.cab,"Base",Library.vector(frame.anchors.Cab)+Vector3.UP*0.0005)
    expect(root,build.power,"Cradle",Library.vector(frame.anchors.Power)+Vector3.UP*0.0005)
    expect(root,build.rack,"Base",location(root,build.cab,"Roof")+Vector3.UP*0.0005)
    expect(root,build.bed,"Chassis",Library.vector(frame.anchors.Body)+Vector3(0,0.0005,-travel))
    for suffix in build.tires:
        var sign_x := -1.0 if suffix.begins_with("L") else 1.0
        var rear := Vector3.FORWARD*travel if suffix.ends_with("2") else Vector3.ZERO
        var point := Library.vector(frame.anchors["Hub_"+suffix]) + rear
        point.x += sign_x*(0.002-float(bench.assets[w].minimum[0]))
        var tire: Node3D = build.tires[suffix]
        expect(root,tire,"Axle",point)
        require(absf(point.y+root.position.y-float(bench.assets[w].radius_m))<0.0001,"Wheel contact height")
        require(tire.basis.x.x*sign_x>0.9999,"Wheel handedness")
        require(Motion.pose(tire,bench.assets[w],"Spin",91.0*sign_x),"Spin")
        expect(root,tire,"Axle",point)
        var shock: Node3D = build.shocks[suffix]
        expect(root,shock,"Chassis",Library.vector(frame.anchors["Upper_"+suffix])+rear)
        expect(root,shock,"Link",Library.vector(frame.anchors["Link_"+suffix])+rear)
    frames += 1
    root.free()

func check_factory() -> void:
    for label in shop.fit.swaps:
        var id := int(label)
        var body := bench.instance(id)
        var home := body.transform
        for num in shop.fit.swaps[label]:
            var wheel := int(num)
            var set_node := shop.swap(body,id,wheel)
            require(set_node != null,"Swap failed "+label+" with "+num)
            if not set_node: continue
            var delta: Array = shop.fit.swaps[label][num]
            for tire in set_node.get_children():
                var key := "Wheel_"+str(tire.name).trim_prefix("Rim_")
                var sign_x := -1.0 if key.begins_with("Wheel_L") else 1.0
                var old := body.find_child(key,true,false) as Node3D
                var point := Library.vector(bench.assets[id].pivots[key])
                point.x += sign_x*float(delta[0])
                expect(body,tire,"Axle",point)
                require(absf(point.y+body.position.y-float(bench.assets[wheel].radius_m))<0.002,"Ride height")
                require(old and not old.visible,"Factory wheel still visible")
            swaps += 1
        shop.restore(body)
        require(not body.has_node("ReplacementWheels") and body.transform.is_equal_approx(home),"Factory restore "+label)
        body.free()

func check_trailers() -> void:
    for i in range(82,96):
        for key in bench.assets[i].tow_with:
            var vehicle := bench.instance(int(key))
            var point := Library.vector(bench.assets[int(key)].anchors[bench.assets[i].tow_class])
            for angle in range(-45,46,5):
                var trailer := shop.couple(vehicle,int(key),i,angle)
                require(trailer != null,"Hitch "+str(i))
                if not trailer: continue
                expect(vehicle,trailer,"Tow",point)
                require(absf(Motion.transform_in_asset(vehicle,trailer).origin.y)<0.0001,"Floating trailer")
                steering += 1
                trailer.free()
            vehicle.free()

func _initialize() -> void:
    bench = Bench.new("--packed" in OS.get_cmdline_user_args())
    shop = Shop.new(bench)
    for wheel in shop.fit.frame:
        for engine in range(57,67):
            for bed in range(67,82):
                show_frame(int(wheel),engine,bed)
    check_factory()
    check_trailers()
    check_parts()
    var pickup := bench.instance(1)
    var net := shop.secure_milk(pickup)
    require(net != null,"Net mount")
    if net:
        for anchor in bench.assets[123].anchor_set:
            expect(pickup,net,anchor,Library.vector(bench.assets[1].anchors[anchor]))
    pickup.free()
    require(frames==1200 and swaps>0 and steering>=266,"Missing coverage")
    bench.dispose()
    print("ASSEMBLED ",frames," CONFIGURATIONS | ",fittings," CONNECTIONS | ",swaps," WHEEL SETS | ",steering," TOW POSES | ",failures," FAILURES")
    quit(0 if failures==0 else 1)


func check_parts() -> void:
    var modules := 0
    for id in bench.assets:
        var item: Dictionary = bench.assets[id]
        if not item.has("install"):
            continue
        var spec: Dictionary = item.install
        var vehicle := bench.instance(int(spec.carrier))
        var fitting := shop.install(vehicle,int(spec.carrier),id)
        require(fitting != null,"Installation "+item.name)
        if fitting:
            expect(vehicle,fitting,spec.plug,Library.vector(bench.assets[int(spec.carrier)].anchors[spec.host]))
            modules += 1
        vehicle.free()
    require(modules>=16,"Check mounted accessories")
    print("MOUNTED ",modules," ACCESSORIES")
