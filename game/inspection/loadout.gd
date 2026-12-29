## Match a load to the vehicle at full scale. No reparenting without a listed fit.
class_name Loadout
extends RefCounted

const Library := preload("res://inspection/library.gd")
var table: Dictionary
var tops: Dictionary

func _init() -> void:
    tops = JSON.parse_string(FileAccess.get_file_as_string("res://inspection/data/deck_tops.json"))
    table = JSON.parse_string(FileAccess.get_file_as_string("res://inspection/data/fit.json"))

func lookup(vehicle_id: int, cargo_id: int) -> Array:
    return table.get(str(vehicle_id), {}).get(str(cargo_id), [])

func surface_rise(vehicle_id: int, cargo_id: int) -> float:
    return float(tops.get(str(vehicle_id), {}).get(str(cargo_id), 0.0))

func mount(vehicle: Node3D, vehicle_id: int, cargo: Node3D, record: Dictionary) -> bool:
    if not vehicle or not cargo or cargo.get_parent():
        return false
    var bespoke: Dictionary = record.get("transport", {})
    if bespoke.has(str(vehicle_id)):
        var spec: Dictionary = bespoke[str(vehicle_id)]
        var fixture := vehicle.find_child("Mount_" + str(spec.carrier), true, false) as Node3D
        var anchor_node := cargo.find_child("Mount_" + str(spec.cargo), true, false) as Node3D
        if not fixture or not anchor_node:
            return false
        var turn := Basis(Vector3.UP, deg_to_rad(float(spec.get("turn",0.0))))
        cargo.transform = Transform3D(turn, -(turn * Library.vector(record.anchors[spec.cargo])))
        fixture.add_child(cargo)
        set_stowed(cargo, spec.stow, true)
        return true
    var slot := vehicle.find_child("Mount_Deck", true, false) as Node3D
    var fit := lookup(vehicle_id, int(record.id))
    if not slot or fit.is_empty():
        return false
    var lo := Library.vector(record.minimum)
    var hi := Library.vector(record.maximum)
    var center := (lo + hi) * 0.5
    center.y = lo.y
    var rotation := Basis(Vector3.UP, deg_to_rad(float(fit[0])))
    var anchor := Vector3(0, surface_rise(vehicle_id, int(record.id)), float(fit[1]))
    cargo.transform = Transform3D(rotation, anchor - rotation * center)
    slot.add_child(cargo)
    for spec in bespoke.values():
        set_stowed(cargo, spec.stow, false)
    return true

## Restore the same supports when this cargo is moved back to a regular deck.
static func set_stowed(cargo: Node3D, labels: Array, stowed: bool) -> void:
    for key in labels:
        var support := cargo.find_child(str(key), true, false) as Node3D
        if support:
            support.visible = not stowed

