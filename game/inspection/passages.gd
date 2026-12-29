## Position full-scale vehicles and loads at measured openings.
## Inputs are in building-local coordinates. Free the building to release all props.
class_name DeliveryPassages
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Load := preload("res://inspection/loadout.gd")
const Motion := preload("res://inspection/motion.gd")
const Lamps := preload("res://inspection/lamps.gd")
const FLOOR_GAP := 0.0021

var library: Library
var workshop: Workshop
var loadout := Load.new()

func _init(source: Library) -> void:
    library = source
    workshop = Workshop.new(source)

func building(id: int, lit := true) -> Node3D:
    var record: Dictionary = library.assets.get(id, {})
    if record.get("book") != "buildings":
        return null
    var model := library.instance(id)
    if model and record.has("luminaire"):
        Lamps.install(model, record, lit)
    return model

## Set gate, opposing leaf, shutter panels and any required exit.
## A drive-through with no moving barrier is already open.
static func aperture(model: Node3D, record: Dictionary, lane: String, fraction := 1.0) -> bool:
    var paths: Dictionary = record.get("passages", {})
    if not model or not paths.has(lane):
        return false
    var keys := [lane]
    keys.append_array(paths[lane].get("also_open", []))
    for key in keys:
        var spec: Dictionary = paths.get(key, {})
        if spec.is_empty():
            return false
        if spec.has("driver"):
            var q := float(spec.open) * clampf(fraction, 0.0, 1.0)
            if not Motion.pose(model, record, spec.driver, q):
                return false
    return true

## Standard deck, or special supports such as a boat trailer.
func loaded(carrier: int, cargo: int) -> Node3D:
    var vehicle := library.instance(carrier)
    if not vehicle or cargo == 0:
        return vehicle
    var item := library.instance(cargo)
    if not item or not loadout.mount(vehicle, carrier, item, library.assets[cargo]):
        if item:
            item.free()
        vehicle.free()
        return null
    return vehicle

## Interpolate from a point 4.67 m outside the threshold to the verified
## inside endpoint. Forward motion follows the inward normal.
static func driveway(record: Dictionary, lane: String, fraction: float, reverse := false) -> Transform3D:
    var spec: Dictionary = record.get("passages", {}).get(lane, {})
    if not spec.has("drive_inside") or (reverse and not spec.get("reverse", true)):
        return Transform3D.IDENTITY
    var normal := Library.vector(spec.normal).normalized()
    var turn := Basis.looking_at(-normal if reverse else normal, Vector3.UP)
    var approach := lerpf(4.67, -float(spec.drive_inside), clampf(fraction, 0.0, 1.0))
    var at := Library.vector(spec.point) + normal * approach
    at.y += FLOOR_GAP - 0.038
    return Transform3D(turn, at)

func cake_run(model: Node3D, id: int, lane: String, fraction: float, reverse := false) -> Node3D:
    if not library.assets.has(id):
        return null
    var record: Dictionary = library.assets[id]
    var entry := driveway(record, lane, fraction, reverse)
    if entry == Transform3D.IDENTITY or not aperture(model, record, lane):
        return null
    var truck := loaded(1, 210)
    if truck:
        truck.transform = entry
        model.add_child(truck)
    return truck

## Civic parking. Only accept vehicle IDs checked against this bay.
func park(model: Node3D, id: int, spot: String, vehicle_id := 0, reverse := false, outside := 0.0) -> Node3D:
    var record: Dictionary = library.assets.get(id, {})
    var stall: Dictionary = record.get("stalls", {}).get(spot, {})
    if not model or stall.is_empty():
        return null
    if vehicle_id == 0:
        vehicle_id = int(stall.default)
    if not float(vehicle_id) in stall.fits or not aperture(model, record, stall.lane):
        return null
    var vehicle := library.instance(vehicle_id)
    if vehicle:
        var normal := Library.vector(record.passages[stall.lane].normal)
        var position := Library.vector(record.anchors[spot])
        position.y += FLOOR_GAP - minf(0, float(library.assets[vehicle_id].minimum[1]))
        vehicle.rotation_degrees.y = float(stall.yaw) + (180.0 if reverse else 0.0)
        vehicle.position = position + normal * clampf(outside, 0.0, float(stall.approach))
        model.add_child(vehicle)
    return vehicle

## Truck and a separate staged copy of the same load. The handoff starts
## on the platform. It never slides a load through the closed tailgate.
func berth(model: Node3D, id: int, lane: String, fraction := 0.0) -> Dictionary:
    var record: Dictionary = library.assets.get(id, {})
    var spec: Dictionary = record.get("berths", {}).get(lane, {})
    if spec.is_empty() or not aperture(model, record, lane):
        return {}
    var truck := loaded(int(spec.carrier), int(spec.cargo))
    if not truck:
        return {}
    var freight := library.instance(int(spec.cargo))
    if not freight:
        truck.free()
        return {}
    model.add_child(truck)
    model.add_child(freight)
    truck.position = Library.vector(record.anchors[spec.truck]) + Vector3.UP * FLOOR_GAP
    var payload: Dictionary = library.assets[int(spec.cargo)]
    var lo := Library.vector(payload.minimum)
    var base := (lo + Library.vector(payload.maximum)) * 0.5
    base.y = lo.y
    var start := Library.vector(record.anchors[spec.stage]) - base + Vector3.UP * 0.002
    var path := -Library.vector(record.passages[lane].normal) * float(spec.travel)
    freight.position = start + path * clampf(fraction, 0.0, 1.0)
    return {"truck": truck, "freight": freight, "start": start, "delta": path}

func fishing_boat(shed: Node3D) -> Node3D:
    if not shed or not shed.find_child("Mount_TowPosition", true, false):
        return null
    var pickup := library.instance(1)
    if not pickup:
        return null
    var trailer := workshop.couple(pickup, 1, 87)
    var boat := library.instance(325)
    if not trailer or not boat or not loadout.mount(trailer, 87, boat, library.assets[325]):
        if boat:
            boat.free()
        pickup.free()
        return null
    pickup.position = Library.vector(library.assets[570].anchors.TowPosition) + Vector3.UP * FLOOR_GAP
    shed.add_child(pickup)
    return pickup

func chamber_lift(chamber: Node3D, fraction: float) -> Node3D:
    var record: Dictionary = library.assets[587]
    var link: Dictionary = record.deploy[0]
    var pad := chamber.find_child("Mount_Raise", true, false) as Node3D if chamber else null
    if not pad:
        return null
    var q := lerpf(float(link.start), float(link.stop), clampf(fraction, 0.0, 1.0))
    if not Motion.pose(chamber, record, link.driver, q):
        return null
    var truck := pad.get_node_or_null("Pickup") as Node3D
    if not truck:
        truck = loaded(1, 210)
        if truck:
            truck.name = "Pickup"
            truck.position = Vector3.UP * FLOOR_GAP
            pad.add_child(truck)
    return truck

static func floor_stop(model: Node3D, record: Dictionary, floor_index: int) -> bool:
    if not model or floor_index < 0 or floor_index >= record.get("floors", []).size():
        return false
    return Motion.pose(model, record, "Cab", float(record.floors[floor_index]))

## Both angles in degrees. Zero bearing is local +Z. East is local +X.
## The mechanical pitch limits are respected by LibraryMotion.pose.
static func aim(model: Node3D, record: Dictionary, index: int, bearing: float, elevation: float) -> bool:
    if not model or index < 0 or index >= record.get("instruments", []).size():
        return false
    var spec: Dictionary = record.instruments[index]
    var pan := bearing - float(spec.get("bearing", 0.0))
    var tilt := float(spec.up) - elevation
    return Motion.pose(model, record, spec.azimuth, pan) and Motion.pose(model, record, spec.pitch, tilt)

