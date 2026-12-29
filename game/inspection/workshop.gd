## Assemble imported models on their named sockets. All placement is at native scale.
## Intended for inspecting art. There are no physics bodies or driving rules here.
class_name DeliveryWorkshop
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Motion := preload("res://inspection/motion.gd")

var library: Library
var fit: Dictionary

func _init(source: Library) -> void:
    library = source
    fit = JSON.parse_string(FileAccess.get_file_as_string("res://inspection/data/wheels.json"))

## The receiver is a live Node3D from the imported GLB. The new model is parented
## to the marker itself, so a moving carriage takes all its fittings with it.
func attach(receiver: Node3D, seat: String, id: int, plug: String, side := 1, delta := Vector3.ZERO) -> Node3D:
    if not receiver or not library.assets.has(id):
        return null
    var marker := receiver.find_child("Mount_" + seat, true, false) as Node3D
    var record: Dictionary = library.assets[id]
    if not marker or not record.anchors.has(plug):
        return null
    var model := library.instance(id)
    if not model:
        return null
    var turn := Basis(Vector3.UP, PI if side < 0 else 0.0)
    model.transform = Transform3D(turn, delta - turn * Library.vector(record.anchors[plug]))
    marker.add_child(model)
    return model

func couple(vehicle: Node3D, vehicle_id: int, trailer_id: int, degrees := 0.0) -> Node3D:
    if not library.assets.has(trailer_id) or not vehicle:
        return null
    var trailer: Dictionary = library.assets[trailer_id]
    if not trailer.has("tow_with") or not float(vehicle_id) in trailer.tow_with:
        return null
    var joint := attach(vehicle,trailer.tow_class,trailer_id,"Tow")
    if joint:
        joint.transform = joint.transform.rotated(Vector3.UP,deg_to_rad(clampf(degrees,-45.0,45.0)))
    return joint

func install(vehicle: Node3D, vehicle_id: int, accessory_id: int) -> Node3D:
    var spec: Dictionary = library.assets.get(accessory_id, {}).get("install", {})
    if not spec or int(spec.carrier) != vehicle_id:
        return null
    return attach(vehicle,spec.host,accessory_id,spec.plug)


func secure_milk(pickup: Node3D) -> Node3D:
    var b: Dictionary = library.assets[123]
    for key in b.anchor_set:
        if not pickup.find_child("Mount_"+key,true,false):
            return null
    return attach(pickup,b.anchor_set[0],123,b.anchor_set[0])

## Return references to the mounted pieces. Free only result.root to remove the build.
func build(wheel_id: int, power_id: int, bed_id: int, carry_rack := true) -> Dictionary:
    if not float(wheel_id) in fit.frame or power_id < 57 or power_id > 66 or bed_id < 67 or bed_id > 81:
        return {}
    var frame := library.instance(140)
    if not frame:
        return {}
    var spec: Dictionary = library.assets[140]
    var rim: Dictionary = library.assets[wheel_id]
    var body: Dictionary = library.assets[bed_id]
    var travel := -0.5 * (float(body.base_length)-float(spec.frame_body_length))
    if not Motion.pose(frame,spec,"Rear",travel):
        frame.free()
        return {}
    frame.position.y = float(rim.radius_m) - float(spec.anchors.Hub_L1[1])
    var lift := Vector3.UP * 0.0005
    var cab := attach(frame,"Cab",141,"Base",1,lift)
    var rack := attach(cab,"Roof",142,"Base",1,lift) if carry_rack else null
    var power := attach(frame,"Power",power_id,"Cradle",1,lift)
    var bed := attach(frame,"Body",bed_id,"Chassis",1,lift)
    var shocks := {}
    var tires := {}
    if not cab or not power or not bed or (carry_rack and not rack):
        frame.free()
        return {}
    for key in ["L1","R1","L2","R2"]:
        var side := -1 if key.begins_with("L") else 1
        var offset := Vector3.RIGHT * float(side) * (0.002-float(rim.minimum[0]))
        tires[key] = attach(frame,"Hub_"+key,wheel_id,"Axle",side,offset)
        shocks[key] = attach(frame,"Link_"+key,45,"Link",side)
        if not tires[key] or not shocks[key]:
            frame.free()
            return {}
    return {"root":frame, "bed":bed, "cab":cab, "rack":rack, "power":power, "tires":tires, "shocks":shocks}

func can_swap(vehicle_id: int, tire_id: int) -> bool:
    return fit.swaps.get(str(vehicle_id),{}).has(str(tire_id))

## Preserve the original wheel nodes and visibility. A replacement wheel's brake
## stays on its carrier, while its Spin node turns independently.
func swap(vehicle: Node3D, vehicle_id: int, tire_id: int) -> Node3D:
    if not vehicle or not can_swap(vehicle_id,tire_id):
        return null
    var record: Dictionary = library.assets[vehicle_id]
    var rim: Dictionary = library.assets[tire_id]
    var offsets: Array = fit.swaps[str(vehicle_id)][str(tire_id)]
    var wheels := Node3D.new()
    wheels.name = "ReplacementWheels"
    var factory := {}
    for key in record.pivots:
        if not key.begins_with("Wheel_"):
            continue
        var source := vehicle.find_child(key,true,false) as Node3D
        var tire := library.instance(tire_id)
        if not source or not tire:
            if tire: tire.free()
            wheels.free()
            return null
        var side := -1 if key.begins_with("Wheel_L") else 1
        var turn := Basis(Vector3.UP,PI if side < 0 else 0.0)
        var pivot := Library.vector(record.pivots[key]) + Vector3.RIGHT * side * float(offsets[0])
        tire.transform = Transform3D(turn,pivot-turn*Library.vector(rim.anchors.Axle))
        tire.name = "Rim_"+key.trim_prefix("Wheel_")
        wheels.add_child(tire)
        factory[key] = source
    if factory.is_empty():
        wheels.free()
        return null
    restore(vehicle)
    var states := {}
    for key in factory:
        states[key] = factory[key].visible
        factory[key].hide()
    vehicle.add_child(wheels)
    wheels.set_meta("restore",states)
    wheels.set_meta("rise",float(offsets[1]))
    vehicle.position += vehicle.basis.y * float(offsets[1])
    return wheels

func restore(vehicle: Node3D) -> void:
    var replacement := vehicle.get_node_or_null("ReplacementWheels") as Node3D
    if not replacement or not replacement.has_meta("restore"):
        return
    var states: Dictionary = replacement.get_meta("restore")
    for key in states:
        var wheel := vehicle.find_child(key,true,false) as Node3D
        if wheel: wheel.visible = states[key]
    vehicle.position -= vehicle.basis.y * float(replacement.get_meta("rise"))
    replacement.free()
