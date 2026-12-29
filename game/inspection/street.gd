## Street dressing and inspection poses. Distances and heights in metres.
class_name DeliveryStreet
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Transfer := preload("res://inspection/transfer.gd")
const Routes := preload("res://inspection/routes.gd")
const Motion := preload("res://inspection/motion.gd")
var library: Library
var shapes := {}

func _init(source: Library) -> void:
    library = source

func record(model: Node3D) -> Dictionary:
    return library.assets.get(int(model.get_meta("street_id", 0)), {}) if model else {}

func prop(id: int, collision := false) -> Node3D:
    var entry: Dictionary = library.assets.get(id, {})
    if entry.get("book") != "street":
        return null
    var model := library.instance(id)
    if model:
        model.set_meta("street_id", id)
        if collision:
            solid(model)
        if entry.has("confetti"):
            burst(model,0.0)
        if entry.has("handle") and entry.has("water_parts"):
            water(model,false,false)
        if entry.has("states"):
            lights(model, entry.get("default_state","Stop"), false)
    return model

## Use node positions at rest, even if an artist has already posed the model.
static func _frame(model: Node3D, target: Node3D) -> Transform3D:
    var basis := Transform3D.IDENTITY
    while target != model and target:
        var rest: Transform3D = target.get_meta("library_rest", target.transform)
        basis = rest * basis
        target = target.get_parent() as Node3D
    return basis

static func marker(model: Node3D, label: String) -> Node3D:
    return model.find_child("Mount_"+label, true, false) as Node3D

func _shape(id: int, index: int, spec: Dictionary) -> Shape3D:
    var key := Vector2i(id, index)
    if shapes.has(key):
        return shapes[key]
    var size := Library.vector(spec.size)
    var result: Shape3D
    if spec.kind == "cylinder":
        var pole := CylinderShape3D.new()
        pole.radius = size.x * 0.5
        pole.height = size.y
        result = pole
    else:
        var box := BoxShape3D.new()
        box.size = size
        result = box
    result.margin = 0.001
    shapes[key] = result
    return result

## Install one static body per authored part. Set a joint pose before the next
## physics tick. For freely moving vehicles or dynamics, supply your own body.
func solid(model: Node3D) -> int:
    var row := record(model)
    var list: Array = row.get("bounds", [])
    if list.is_empty() or model.has_meta("street_solid"):
        return 0
    var count := 0
    for spec: Dictionary in list:
        var parent := model if spec.part == "Hull" or row.has("unwind") else model.find_child(spec.part,true,false) as Node3D
        if not parent:
            push_error("No street body parent %s" % spec.part)
            continue
        var body := parent.get_node_or_null("StreetBody") as StaticBody3D
        if not body:
            body = StaticBody3D.new()
            body.name = "StreetBody"
            parent.add_child(body)
        var shape := CollisionShape3D.new()
        shape.shape = _shape(int(row.id), count, spec)
        if row.has("unwind"):
            shape.name = spec.part+"Bounds"
            shape.shape = shape.shape.duplicate()
        var b: Array = spec.basis
        var basis := Basis(Library.vector(b[0]), Library.vector(b[1]), Library.vector(b[2])).orthonormalized()
        var frame := Transform3D(basis, Library.vector(spec.origin))
        shape.transform = _frame(model,parent).affine_inverse() * frame
        body.add_child(shape)
        count += 1
    model.set_meta("street_solid",count)
    if row.has("unwind"):
        unroll(model, model.get_meta("laid",0.0))
    return count

## No lamp material shared by two vehicles or two signs is edited.
static func _glass(model: Node3D, spec: Dictionary, on: bool, dark: bool) -> void:
    var glass := model.find_child(spec.source, true, false) as MeshInstance3D
    if not glass:
        return
    for slot in glass.mesh.get_surface_count():
        var material := glass.mesh.surface_get_material(slot) as BaseMaterial3D
        if not material or not material.emission_enabled:
            continue
        if not glass.has_meta("rest_%d" % slot):
            var previous := glass.get_surface_override_material(slot)
            glass.set_meta("rest_%d" % slot,[previous])
            var dimmed := glass.get_active_material(slot).duplicate() as BaseMaterial3D
            dimmed.emission_enabled = false
            dimmed.albedo_color = Color(.29,.28,.31) if dark else Color(.824,.831,.844)
            glass.set_meta("off_%d" % slot,dimmed)
        var rest: Array = glass.get_meta("rest_%d" % slot)
        var selected: Material = rest[0] if on else glass.get_meta("off_%d" % slot)
        glass.set_surface_override_material(slot, selected)

static func _make_light(model: Node3D, data: Dictionary, site: Node3D) -> Light3D:
    var lamp: Light3D
    if data.has("aim"):
        var target := marker(model, data.aim)
        var here := Motion.transform_in_asset(model, site)
        var ray := (here.affine_inverse() * Motion.position_in_asset(model, target)).normalized()
        var up := Vector3.RIGHT if absf(ray.y) > .95 else Vector3.UP
        var spot := SpotLight3D.new()
        spot.basis = Basis.looking_at(ray, up)
        spot.spot_range = float(data.reach)
        spot.spot_angle = float(data.cone)
        lamp = spot
    else:
        var point := OmniLight3D.new()
        point.omni_range = float(data.reach)
        lamp = point
    lamp.light_color = Color.from_string(data.color,Color.WHITE)
    lamp.light_energy = float(data.energy)
    lamp.name = "StreetLight"
    site.add_child(lamp)
    return lamp

## Traffic signals use Stop, Go, Wait and, on the pedestrian post, Hold.
## Pass false for cast_light to show only the active lens at a distance.
func lights(model: Node3D, state := "On", cast_light := true) -> int:
    var row := record(model)
    var channels: Array = []
    if not row.has("bulbs"):
        return -1
    if state != "Off":
        if row.has("states"):
            if state == "On":
                state = row.get("default_state","Stop")
            if not row.states.has(state):
                return -1
            channels = row.states[state]
        elif state == "On":
            channels = ["Lamp"]
        else:
            return -1
    var count := 0
    for data: Dictionary in row.bulbs:
        var on: bool = data.channel in channels
        _glass(model, data, on, row.has("states"))
        var mount := marker(model, data.anchor)
        var light := mount.get_node_or_null("StreetLight") as Light3D
        if on:
            count += 1
            if not light and cast_light:
                light = _make_light(model, data, mount)
        if light:
            light.visible = on and cast_light
    if row.has("ember"):
        var flame:=model.find_child(row.ember,true,false) as Node3D
        flame.visible = state!="Off"
    model.set_meta("light_state",state)
    return count


## Align an authored span to two points in the same parent frame. Local +X
## for string lights, local -Z for each wire. Preserve vertical drop as the
## endpoints spread. Straight vertical or collapsed spans are rejected.
static func _stretch(a: Vector3, b: Vector3, length: float, along_x := false):
    var segment := b-a
    if Vector2(segment.x,segment.z).length()<.01:
        return null
    var axis := segment.normalized()
    var basis := Basis.looking_at(axis,Vector3.UP)
    if along_x:
        basis = Basis(axis,basis.y,basis.x)
    var scale := Vector3.ONE
    scale.x = segment.length()/length if along_x else 1.0
    scale.z = 1.0 if along_x else segment.length()/length
    return Transform3D(basis * Basis.from_scale(scale),a)

func festoon(a: Vector3, b: Vector3) -> Node3D:
    var fit = _stretch(a,b,8.0,true)
    if fit == null:
        return null
    var group := prop(889)
    group.transform = fit as Transform3D
    group.position = (a+b)*.5
    return group

## Fit one matching pair of crossarms. Both poles must be siblings. Add the
## returned group beside them. Each cable starts in the head of an insulator.
func wires(start: Node3D, finish: Node3D, tier := 0, end_tier := -1) -> Node3D:
    if start == finish or not start or not finish or start.get_parent()!=finish.get_parent():
        return null
    var first: Array = record(start).get("wire_rows",[])
    var last: Array = record(finish).get("wire_rows",[])
    if end_tier<0:
        end_tier=tier
    if tier<0 or tier>=first.size() or end_tier>=last.size() or first[tier].size()!=last[end_tier].size():
        return null
    var side := (finish.position-start.position).cross(Vector3.UP).normalized()
    if side.length_squared()<.99:
        return null
    var from: Array[Vector3] = []
    var to: Array[Vector3] = []
    for key in first[tier]:
        from.append(start.transform * Library.vector(record(start).anchors[key]))
    for key in last[end_tier]:
        to.append(finish.transform * Library.vector(record(finish).anchors[key]))
    var order := func(x: Vector3,y: Vector3) -> bool: return side.dot(x) < side.dot(y)
    from.sort_custom(order)
    to.sort_custom(order)
    var group := prop(893)
    var data := record(group)
    var lines: Array = data.wires
    var pairs := []
    group.position=from[0]
    for j in lines.size():
        var line := group.find_child(lines[j],true,false) as Node3D
        if j>=from.size():
            line.visible = false
            continue
        var fit = _stretch(from[j]-group.position,to[j]-group.position,18.0)
        if fit == null:
            group.free()
            return null
        line.transform = fit
        pairs.append([from[j],to[j]])
    for i in [0,1]:
        var midpoint := Vector3.ZERO
        for pair: Array in pairs:
            midpoint += pair[i] as Vector3
        marker(group,data.span[i]).position = midpoint/float(pairs.size())-group.position
    group.set_meta("pairs",pairs)
    return group


## Spot beams follow the local forward axis of existing headlight mounts.
static func headlights(model: Node3D, on := true) -> int:
    var count := 0
    for key in ["Headlight_L","Headlight_R"]:
        var mount := marker(model,key)
        if not mount:
            continue
        var lamp := mount.get_node_or_null("LowBeam") as SpotLight3D
        if not lamp:
            lamp = SpotLight3D.new()
            lamp.name = "LowBeam"
            lamp.spot_range = 12.0
            lamp.spot_angle = 31
            lamp.spot_angle_attenuation = .68
            lamp.light_color = Color("ffdd97")
            lamp.light_energy = 4.6
            lamp.basis = Basis.looking_at(Vector3(0,-.204,1),Vector3.UP)
            mount.add_child(lamp)
        lamp.visible = on
        count += 1
    return count


## Parent a seated character with its origin on the cushion to the returned
## socket. +Z is the gaze direction, +Y is the normal at rest. The frame stays
## attached to a swing or a balance arm through a pose change.
func seat(model: Node3D, index: int) -> Node3D:
    var seats: Array = record(model).get("seats",[])
    if index<0 or index>=seats.size():
        return null
    var spec: Dictionary = seats[index]
    var socket := marker(model,spec.anchor)
    if socket == null:
        return null
    var direction := Library.vector(spec.forward).normalized()
    socket.basis = Basis.looking_at(direction,Vector3.UP,true)
    return socket

## Numbers follow the painted labels, starting at 01. Dimensions are full
## width, height and depth in metres. The test object slides along local Z.
func locker(model: Node3D, number: int, opened: bool, size := Vector3.ZERO) -> Node3D:
    var row := record(model)
    var bays: Array = row.get("lockers",[])
    if number<1 or number>bays.size() or not size.is_finite() or size != size.abs():
        return null
    var details: Dictionary = bays[number-1]
    var capacity := Library.vector(details.clear)
    if size.x > capacity.x or size.y > capacity.y or size.z > capacity.z:
        return null
    if not Motion.pose(model,row,details.control,-90.0 if opened else 0.0):
        return null
    return marker(model,details.anchor)


## Park a bicycle in a space on #908. Position is local to the rack, so the
## assembly can be copied or moved as a unit. The feet of the stand are lifted.
func park(rack: Node3D, space: int, reverse := false, collision := false) -> Node3D:
    if int(record(rack).get("id",0))!=908 or space < 1 or space > 4:
        return null
    var label := "Bicycle%d"%space
    if rack.has_node(label):
        return null
    var pin := marker(rack, "Bike%d"%space)
    var bike := prop(930,collision)
    if not bike:
        return null
    var spec := record(bike)
    var radius := float(spec.wheel_radius)
    var height := pin.position.y
    var pitch := -asin(height/float(spec.wheelbase))
    var frame := Basis(Vector3.UP,0.0 if reverse else PI) * Basis(Vector3.RIGHT,pitch)
    var wheel := Library.vector(spec.pivots.FrontWheel)
    bike.transform = Transform3D(frame,pin.position+Vector3.UP*radius-frame*wheel)
    bike.name = label
    rack.add_child(bike)
    return bike

## Set the basin and jets independently. When dry, the fountain exposes its
## fixed tiled floor. No mesh or surface is changed on a neighboring instance.
func water(model: Node3D, filled := true, running := true) -> bool:
    var parts: Array = record(model).get("water_parts",[])
    if parts.is_empty():
        return false
    for key: String in parts:
        var layer := model.find_child(key,true,false) as Node3D
        if not layer:
            return false
        layer.visible = filled and (key!="Jets" or running)
    return true


## Add a bay to either end of the ranch entrance or a previous bay.
## A positive side extends to the model's right. Rotate around the post.
func fence(host: Node3D, side := 1, angle := 0.0, collision := false) -> Node3D:
    if not record(host).has("fence_span") or side not in [-1,1]:
        return null
    var here := "FenceR" if side==1 else "FenceL"
    var there := "FenceL" if side==1 else "FenceR"
    var origin := marker(host,here)
    if host.has_node("Span"+here):
        return null
    var bay := prop(946,collision)
    var join := marker(bay,there)
    var b := Basis(Vector3.UP,deg_to_rad(clampf(angle,-45.0,45.0)))
    bay.transform=Transform3D(b,origin.position-b*join.position)
    bay.name="Span"+here
    var post := bay.find_child("PostL" if side==1 else "PostR",true,false) as Node3D
    # Drop its collider as well as its mesh. Keep the socket for re-alignment.
    post.free()
    host.add_child(bay)
    return bay

## Use on a street prop or the result of DeliveryWorkshop.couple(..., 944).
## Default stock is part of the original GLB. Change it only after validating
## the replacement. The two farm loads occupy distinct mounts at full scale.
func stock(wagon: Node3D, front := 0, rear := 0, hay := false) -> bool:
    if not wagon or not marker(wagon,"FrontLoad") or not marker(wagon,"RearLoad"):
        return false
    var spec: Dictionary=library.assets[944].wagon
    if hay and (front or rear):
        return false
    for id in [front,rear]:
        if id and not float(id) in spec.loads:
            return false
    var stack := wagon.find_child(spec.stock,true,false) as Node3D
    if not stack:
        return false
    var loads: Array[Node3D]=[]
    for id in [front,rear]:
        if not id:
            loads.append(null)
            continue
        var load_item := library.instance(id)
        if not load_item:
            for item in loads:
                if item:
                    item.free()
            return false
        var row: Dictionary = library.assets[id]
        var center := (Library.vector(row.minimum)+Library.vector(row.maximum))*.5
        center.y = row.minimum[1]
        load_item.position=Vector3.UP*.0007-center
        load_item.name="FarmCargo"
        loads.append(load_item)
    stack.visible=hay
    for body: StaticBody3D in stack.find_children("StreetBody","StaticBody3D",true,false):
        body.collision_layer=1 if hay else 0
    for i in 2:
        var socket := marker(wagon,[spec.near,spec.far][i])
        var old := socket.get_node_or_null("FarmCargo")
        if old:
            old.free()
        if loads[i]:
            socket.add_child(loads[i])
    return true


## Move the selected piece to a hand or basket without popping. The crop
## record supplies a direction in model space and a release distance in metres.
func pick(model: Node3D, container: Node3D) -> Node3D:
    var row := record(model)
    if not row.has("crop"):
        return null
    return Transfer.take(model,row.crop.node,container)

func restore(model: Node3D) -> bool:
    if not Transfer.restore(model):
        return false
    if record(model).has("launch"):
        marker(model,record(model).launch.thwart).basis=Basis.IDENTITY
    return true

## Specify laid length in metres. Return to the initial state with unroll(model,0).
## Conservation of cross-sectional area sets the radius, while integrating
## the rolling speed gives a rotation that matches the moving point of contact.
func unroll(model: Node3D, distance: float) -> bool:
    var row := record(model)
    if not row.has("unwind") or not is_finite(distance):
        return false
    var plan: Dictionary = row.unwind
    var radius := float(plan.radius)
    var span := float(plan.span)
    distance = clampf(distance,0.0,float(plan.travel))
    var r := sqrt(radius*radius - float(plan.thickness)*distance/PI)
    if not Motion.pose(model,row,"Roll",rad_to_deg(-2.0*distance/(r+radius))):
        return false
    var hub := model.find_child("Roll",true,false) as Node3D
    var strip := model.find_child("Swath",true,false) as Node3D
    if not strip.has_meta("library_rest"):
        strip.set_meta("library_rest",strip.transform)
    hub.position += Vector3(0,r-radius,-distance)
    hub.scale = Vector3(1,r/radius,r/radius)
    strip.scale = Vector3(1,1,(span+distance)/span)
    model.set_meta("laid",distance)
    # Keep the physics nodes in metres under a rigid parent. The two
    # resources are private to this bale, even on repeated instances.
    if model.has_meta("street_solid"):
        var roll := model.get_node("StreetBody/RollBounds") as CollisionShape3D
        var swath := model.get_node("StreetBody/SwathBounds") as CollisionShape3D
        roll.position = hub.position
        (roll.shape as CylinderShape3D).radius = r
        swath.position.z = strip.position.z - (span+distance)*.5
        (swath.shape as BoxShape3D).size.z = span + distance
    return true


## Place a floating prop or update a fixed gauge. Heights are in parent space.
func tide(model: Node3D, level: float) -> bool:
    var row:=record(model)
    if not is_finite(level):
        return false
    if row.has("afloat"):
        var waterline:=marker(model,row.afloat)
        if not waterline:
            return false
        model.position.y += level - (model.transform * Motion.position_in_asset(model,waterline)).y
        return true
    if row.has("tide") and absf(model.basis.y.y)>.001:
        var limits: Array=row.motion[row.tide].range
        var height: float=(level-(model.transform*marker(model,"Datum").position).y)/model.basis.y.y
        if height<float(limits[0])-.0001 or height>float(limits[1])+.0001:
            return false
        return Motion.pose(model,row,row.tide,height)
    return false

## All three axes of the destination are in the receiving parent's space.
## Positive heading turns the bow from +Z toward +X. Radians.
func launch(stand: Node3D, river: Node3D, destination: Vector3, heading := 0.0) -> Node3D:
    var row:=record(stand)
    if not row.has("launch") or not destination.is_finite() or not is_finite(heading):
        return null
    var boat:=Transfer.take(stand,row.launch.node,river)
    if not boat:
        return null
    var righting := Basis.IDENTITY if row.launch.get("upright",false) else Basis(Vector3.BACK,PI)
    boat.basis = Basis(Vector3.UP,heading) * righting
    boat.position = destination - boat.basis * Motion.position_in_asset(boat,marker(boat,row.launch.anchor))
    # The GLB stores the overturned hull in rest space. Counter-rotate
    # the sitting frame to give a rider upright local axes after launch.
    marker(boat,row.launch.thwart).basis = righting
    return boat

func life_ring(station: Node3D, hand: Node3D) -> Node3D:
    var row:=record(station)
    if not row.has("throw_ring"):
        return null
    return Transfer.take(station,row.throw_ring,hand)


## Optional fittings for the floating fuel pontoon. Keep their own motion
## controls. Only install once so a single pier can't acquire duplicate props.
func moor(pier: Node3D, collision := false) -> Dictionary:
    if record(pier).get("id")!=969 or pier.has_meta("fitted"):
        return {}
    var fittings := {}
    var ids := {"Rail":962,"RailR":962,"Rescue":967,"Fishing":968,"Bitts":960}
    for name in ids:
        var fitting := prop(ids[name],collision)
        var mount := marker(pier,name)
        mount.add_child(fitting)
        if ids[name]==962:
            fitting.scale = Vector3.ONE*float(record(pier).rail_scale)
            fitting.position = -(fitting.basis * marker(fitting,"Quay").position) + Vector3.BACK*.00044
        else:
            fitting.position = Vector3.UP*.00047
        fittings[name]=fitting
    pier.set_meta("fitted",true)
    var rods: Node3D=fittings.Fishing
    var water:=marker(pier,"Waterline")
    for i in [1,2]:
        var mark:=marker(rods,"Water"+str(i))
        var height:=water.position.y-Motion.position_in_asset(pier,mark).y
        Motion.pose(rods,record(rods),"Float"+str(i),height)
    return fittings

func litres(pier: Node3D, amount: float) -> bool:
    var row:=record(pier)
    if not row.has("gauge_litres") or not is_finite(amount) or amount<0 or amount>row.gauge_litres:
        return false
    var scale_range: Array=row.motion.Needle.range
    return Motion.pose(pier,row,"Needle",lerpf(float(scale_range[1]),float(scale_range[0]),amount/float(row.gauge_litres)))


## The aid bag can only leave through the opened door. For the return,
## open the door again before calling restore().
func collect(model: Node3D, hand: Node3D) -> Node3D:
    var row:=record(model)
    for kind in ["rental","letter","tube","cabinet","pillow","supper","tip","core","pan","hood_node","specimen","flowers","photo"]:
        if row.has(kind):
            if kind=="pan" and model.find_child("Jets",true,false).visible:
                return null
            if kind=="cabinet":
                var door:=model.find_child("Door",true,false) as Node3D
                if door.rotation_degrees.y > -98.0+.001:
                    return null
            if kind=="supper":
                var lid:=model.find_child("Lid",true,false) as Node3D
                if atan2(lid.basis.y.z,lid.basis.y.y)>deg_to_rad(-98):
                    return null
            return Transfer.take(model,row[kind],hand)
    return null

## Attach the grip to a straight segment in parent space and keep the seats
## horizontal. Repeating this operation never accumulates rotation or error.
func hang(model: Node3D, a: Vector3, b: Vector3, fraction: float) -> bool:
    var row:=record(model)
    if not row.has("cable_radius") or not a.is_finite() or not b.is_finite() or not is_finite(fraction):
        return false
    var delta:=b-a
    var horizontal:=Vector2(delta.x,delta.z).length()
    var pitch:=-rad_to_deg(atan2(delta.y,horizontal))
    var limits: Array=row.motion.Carriage.range
    if horizontal<.01 or pitch<limits[0]-.0001 or pitch>limits[1]+.0001:
        return false
    model.basis=Basis(Vector3.UP,atan2(delta.x,delta.z))
    model.position=a.lerp(b,clampf(fraction,0,1))-model.basis*marker(model,"Cable").position
    return Motion.pose(model,row,"Carriage",pitch)


## Keep both lower bars on the ground as the stool narrows. Use a fraction
## between zero (sitting) and one (packed). Fold back to zero before seating.
func fold(chair: Node3D, amount: float) -> bool:
    var row:=record(chair)
    if not row.has("web_seat") or not is_finite(amount):
        return false
    var q:=float(row.motion.Fold.range[1])*clampf(amount,0,1)
    if not Motion.pose(chair,row,"Fold",q):
        return false
    var angle:=deg_to_rad(q)
    var lift: float=.5*row.web_seat.depth*sin(angle)+row.web_seat.rise*(cos(angle)-1.0)
    chair.position+=chair.basis.y*(lift-float(chair.get_meta("fold_lift",0.0)))
    chair.set_meta("fold_lift",lift)
    return true

func furnish(tent: Node3D, light := true, collision := false) -> Dictionary:
    var row:=record(tent)
    if not row.has("camp") or tent.has_meta("furnished"):
        return {}
    var furniture: Dictionary={}
    for key in row.camp:
        var item:=prop(row.camp[key],collision)
        marker(tent,key).add_child(item)
        furniture[key]=item
    tent.set_meta("furnished",true)
    lights(furniture.Lamp,"On" if light else "Off",light)
    return furniture


## Place the cart on its parent track. Distances are measured along the rail
## centre line from the course entrance. Both axles follow the chord.
func roll_cart(cart: Node3D, routes: Routes, key: String, distance: float) -> bool:
    var row:=record(cart)
    if not row.has("rail_spacing") or not is_finite(distance):
        return false
    var track:=cart.get_parent() as Node3D
    var path: Dictionary=routes.record(track).get("courses",{}).get(key,{})
    if path.get("mode")!="rail":
        return false
    var front:=float(row.pivots.Axle_1[2])
    var rear:=-float(row.pivots.Axle_2[2])
    var span:=minf(Routes.length(path),float(path.get("limit",INF)))
    if distance<rear or distance>span-front:
        return false
    var nose:=routes.sample(track,key,distance+front)
    var end:=routes.sample(track,key,distance-rear)
    var up:=(nose.basis.y+end.basis.y).normalized()
    var axis:=nose.origin-end.origin
    cart.transform=Transform3D(Basis.looking_at(-axis.normalized(),up),end.origin.lerp(nose.origin,rear/(rear+front))+.0004*up)
    var angle:=rad_to_deg(distance/float(row.wheel_radius))
    return Motion.pose(cart,row,"Axle_1",angle) and Motion.pose(cart,row,"Axle_2",angle)

func wash(model: Node3D, active: bool) -> bool:
    var row:=record(model)
    if not row.has("pan") or (active and not model.find_child(row.pan,true,false)):
        return false
    return Motion.pose(model,row,"Gate",float(row.motion.Gate.range[1]) if active else 0.0) and water(model,true,active)


## The sun direction is a world-space vector pointing towards the sun.
## The stops limit elevation to 12 ... 90 degrees above the horizon.
func aim_sun(model: Node3D, direction: Vector3) -> bool:
    var row:=record(model)
    if not row.has("panel_tilt") or not direction.is_finite() or direction.length_squared()<1e-12:
        return false
    var v:=(model.global_basis.orthonormalized().inverse()*direction).normalized()
    if v.y<0:
        return false
    var heading:=atan2(v.x,v.z)
    var tilt:=acos(clampf(v.y,0,1))
    return Motion.pose(model,row,"Heading",rad_to_deg(heading)) and Motion.pose(model,row,"Collector",rad_to_deg(tilt)-float(row.panel_tilt))

func rinse(model: Node3D, on: bool) -> bool:
    var row:=record(model)
    if row.get("handle")!="Pull":
        return false
    return Motion.pose(model,row,"Pull",float(row.motion.Pull.range[0]) if on else 0.0) and water(model,on,on)

## Select an inspection pose of the guarded console.
func console(model: Node3D, state: String) -> bool:
    var row:=record(model)
    if int(row.get("id",0))!=1002 or not row.states.has(state):
        return false
    Motion.pose(model,row,"Cover",0.0 if state=="Safe" else -112.0)
    Motion.pose(model,row,"Key",0.0 if state=="Safe" else 87.0)
    Motion.pose(model,row,"Button",-.031 if state=="Test" else 0.0)
    return lights(model,state)==1


## Each spray is a separate mesh. Amount is the fraction of an inspection
## pose, with zero for an idle rack and one for the full paper spread.
func burst(model: Node3D, amount: float) -> bool:
    var row:=record(model)
    if not row.has("confetti") or not is_finite(amount):
        return false
    var fraction:=clampf(amount,0,1)
    for tube in row.confetti:
        var spray:=model.find_child(tube.source,true,false) as Node3D
        if not spray:
            return false
        spray.visible=fraction>0
        spray.scale=Vector3.ONE*(fraction if fraction>0 else 1.0)
    return true

## Anchor to the bridle, even when the kite has a roll or bank.
## The target is in parent space. The caller may supply their own string.
func place_kite(model: Node3D, target: Vector3, rotation: Basis) -> bool:
    if int(record(model).get("id",0))!=1017 or not target.is_finite() or not rotation.is_finite() or rotation.determinant()<.00001:
        return false
    var point:=marker(model,"Tow")
    if not point:
        return false
    model.basis=rotation.orthonormalized()
    model.position=target-model.basis*point.position
    return true

func curtain(model: Node3D, opened: float) -> bool:
    var row:=record(model)
    if not row.has("photo") or not is_finite(opened):
        return false
    var slide:=float(row.motion.Fold5.range[0])
    return Motion.pose(model,row,"Fold5",slide*clampf(opened,0,1))

