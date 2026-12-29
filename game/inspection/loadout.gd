## Match a load to the vehicle at full scale. No reparenting without a listed fit.
class_name Loadout
extends RefCounted

const Library := preload("res://inspection/library.gd")
var table: Dictionary

func _init() -> void:
    table = JSON.parse_string(FileAccess.get_file_as_string("res://inspection/data/fit.json"))

func lookup(vehicle_id: int, cargo_id: int) -> Array:
    return table.get(str(vehicle_id), {}).get(str(cargo_id), [])

func mount(vehicle: Node3D, vehicle_id: int, cargo: Node3D, record: Dictionary) -> bool:
    if not vehicle or not cargo or cargo.get_parent():
        return false
    var slot := vehicle.find_child("Mount_Deck", true, false) as Node3D
    var fit := lookup(vehicle_id, int(record.id))
    if not slot or fit.is_empty():
        return false
    var lo := Library.vector(record.minimum)
    var hi := Library.vector(record.maximum)
    var center := (lo + hi) * 0.5
    center.y = lo.y
    var rotation := Basis(Vector3.UP, deg_to_rad(float(fit[0])))
    var anchor := Vector3(0, 0, float(fit[1]))
    cargo.transform = Transform3D(rotation, anchor - rotation * center)
    slot.add_child(cargo)
    return true

