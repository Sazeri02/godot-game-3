## Reference assembly for the 30 architecture modules. The receiving wall
## is generated at the same dimensions used by authoring/kit_check.py.
## All children are metre-scale. Place the parent at the opening, not the sill.
class_name DeliveryArchitecture
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Lamps := preload("res://inspection/lamps.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Passages := preload("res://inspection/passages.gd")
const THICKNESS := 0.174
const HEIGHT := 6.48
const WIDTH := 8.0

var library: Library
var workshop: Workshop

func _init(source: Library) -> void:
    library = source
    workshop = Workshop.new(source)

static func slab(parent: Node3D, label: String, centre: Vector3, extent: Vector3, tint: Color) -> MeshInstance3D:
    var part := MeshInstance3D.new()
    var piece := BoxMesh.new()
    var paint := StandardMaterial3D.new()
    paint.albedo_color = tint
    paint.roughness = 0.94
    paint.metallic_specular = 0.0
    piece.size = extent
    piece.material = paint
    part.mesh = piece
    part.position = centre
    part.name = label
    parent.add_child(part)
    return part

## A mounting point is the position of Mount_Base in the parent's coordinates.
func place(parent: Node3D, id: int, at: Vector3, label: String, lit := true) -> Node3D:
    var rec: Dictionary = library.assets.get(id, {})
    if not parent or not rec.has("kit") or parent.get_node_or_null(label):
        return null
    var model := library.instance(id)
    if model:
        model.name = label
        model.position = at - Library.vector(rec.anchors.Base)
        parent.add_child(model)
        if rec.has("luminaire"):
            Lamps.install(model, rec, lit)
    return model

## The root of the panel is at the centre of the bottom of the opening.
## At sill height y, the bottom of the wall extends to -y.
func facade(id: int, landing := 0, aperture := 0.0, tint := Color("f1cf93")) -> Node3D:
    var kit: Dictionary = library.assets.get(id, {}).get("kit", {})
    if kit.get("kind") != "wall":
        return null
    if landing and not float(id) in library.assets.get(landing, {}).get("kit", {}).get("doors", []):
        return null
    var group := Node3D.new()
    group.name = "Facade"
    var w := float(kit.opening[0])
    var h := float(kit.opening[1])
    var sill := float(kit.get("sill", 0.0))
    var side := (WIDTH - w) * 0.5
    var top := HEIGHT - h - sill
    for s in [-1, 1]:
        var p := Vector3(s * (w + side) * 0.5, HEIGHT * 0.5 - sill, 0)
        slab(group, "LeftJamb" if s < 0 else "RightJamb", p, Vector3(side, HEIGHT, THICKNESS), tint)
    if sill > 0:
        slab(group, "Below", Vector3.DOWN * sill * 0.5, Vector3(w, sill, THICKNESS), tint)
    if top > 0:
        slab(group, "Lintel", Vector3.UP * (h + top * 0.5), Vector3(w, top, THICKNESS), tint)
    var opening := place(group, id, Vector3.ZERO, "Insert")
    if not opening or (landing and not place(group, landing, Vector3.ZERO, "Landing")):
        group.free()
        return null
    var record: Dictionary = library.assets[id]
    for lane in record.get("passages", {}):
        if not Passages.aperture(opening, record, lane, aperture):
            group.free()
            return null
    return group

## A particular roof seat can carry one fitting. Invalid combinations fail
## before building, including two components fighting over the crown.
func roof(id: int, fittings: Array) -> Node3D:
    if library.assets.get(id, {}).get("kit", {}).get("kind") != "roof":
        return null
    var occupied := {}
    for n in fittings:
        var seats: Dictionary = library.assets.get(n, {}).get("kit", {}).get("hosts", {})
        if not seats.has(str(id)) or occupied.has(seats[str(id)]):
            return null
        occupied[seats[str(id)]] = int(n)
    var top := library.instance(id)
    if not top:
        return null
    for seat in occupied:
        var item := workshop.attach(top, seat, occupied[seat], "Base")
        if not item:
            top.free()
            return null
    return top

## A five-sided sample room with a fitted entrance, side windows and roof.
## All legs of the porch sit on the same ground as the foundation.
func cottage(open := 1.0) -> Node3D:
    var room := Node3D.new()
    room.name = "Cottage"
    var front := facade(606, 617, open)
    var crown := roof(595, [599, 600, 601])
    if not front or not crown:
        if front:
            front.free()
        if crown:
            crown.free()
        room.free()
        return null
    var lift := float(library.assets[617].anchors.Base[1])
    var up := Vector3.UP * lift
    front.position = up + Vector3.BACK * WIDTH * 0.5
    room.add_child(front)
    crown.position = up + Vector3.UP * HEIGHT
    room.add_child(crown)
    for side in [-1, 1]:
        var bay := facade(608)
        if not bay:
            room.free()
            return null
        bay.name = "East" if side > 0 else "West"
        bay.rotation.y = side * PI * 0.5
        bay.position = up + Vector3(side * WIDTH * 0.5, library.assets[608].kit.sill, 0)
        room.add_child(bay)
    slab(room, "Back", up + Vector3(0, HEIGHT * 0.5, -WIDTH * 0.5), Vector3(WIDTH, HEIGHT, THICKNESS), Color("f1cf93"))
    slab(room, "Base", up * 0.5, Vector3(WIDTH + 0.23, lift, WIDTH + 0.23), Color("887d70"))
    for side in [-1, 1]:
        var at := up + Vector3(side * WIDTH * 0.5, 0, WIDTH * 0.5)
        var corner := place(room, 622, at, "QuoinL" if side < 0 else "QuoinR")
        if not corner:
            room.free()
            return null
        corner.rotation.y = 0.5 * PI if side > 0 else 0.0
        var high := workshop.attach(corner, "Top", 622, "Base")
        if not high:
            room.free()
            return null
    return room

## Add a closed rear wall, work lamps and storage behind the rolling shutter.
## A 7.8 m interior accommodates the full depth of the overhead return.
func goods_room() -> Node3D:
    var root := facade(612, 621, 1.0, Color("a8b2a8"))
    if not root:
        return null
    var floor_height := float(library.assets[621].anchors.Base[1])
    root.position.y = floor_height
    var blue := Color("344e62")
    var tin := Color("889697")
    var chalk := Color("b6c2b8")
    slab(root, "Floor", Vector3(0, -floor_height * 0.5, -3.998), Vector3(8, floor_height, 8.01), Color("#565e63"))
    slab(root, "Rear", Vector3(0, 3.24, -7.91), Vector3(8, 6.48, 0.174), chalk)
    slab(root, "Coping", Vector3(0, 6.581, -3.951), Vector3(8.36, 0.235, 8.46), blue)
    var ochre := Color("#e59e36")
    slab(root, "Kick", Vector3(0, 0.31, -7.799), Vector3(7.641, 0.62, 0.059), blue)
    slab(root, "Stripe", Vector3(0, 1.118, -7.814), Vector3(7.64, 0.122, 0.026), ochre)
    for i in range(-5, 6):
        slab(root, "Panel", Vector3(i * 0.707, 5.679, 0.129), Vector3(0.686, 1.089, 0.168), blue)
    slab(root, "Rail", Vector3(0, 5.114, 0.209), Vector3(7.5, 0.086, 0.153), ochre)
    for sign_x in [-1, 1]:
        var s := float(sign_x)
        slab(root, "Paint", Vector3(s * 1.65, 0.001, -3.053), Vector3(0.088, 0.004, 5.964), ochre)
        slab(root, "Belt", Vector3(s * 3.801, 0.31, -4.077), Vector3(0.056, 0.62, 7.473), blue)
        slab(root, "Stripe", Vector3(s * 3.821, 1.118, -3.97), Vector3(0.026, 0.122, 7.715), ochre)
        for j in range(5):
            slab(root, "Rib", Vector3(s * 3.984, 3.098, -1.228 - j * 1.487), Vector3(0.159, 6.196, 0.129), blue)
        slab(root, "End", Vector3(3.913 * s, 3.24, -3.953), Vector3(0.174, 6.48, 7.835), tin)
        slab(root, "Post", Vector3(3.817 * s, 3.244, 0.118), Vector3(0.312, 6.488, 0.223), blue)
        var lamp := library.instance(449)
        lamp.position = Vector3(s * 3.787, 3.989, 0.222)
        root.add_child(lamp)
        Lamps.install(lamp, library.assets[449])
    var list := [
        [411, -2.843, -7.447], [411, -1.318, -7.447], [412, -2.332, -5.311],
        [465, 2.756, -6.772], [465, 1.791, -6.832], [473, 0.519, -6.29],
    ]
    for spec in list:
        var prop := library.instance(spec[0])
        prop.position = Vector3(spec[1], 0.001, spec[2])
        root.add_child(prop)
    var ceiling := library.instance(447)
    ceiling.position = Vector3(0, 6.462 - 0.5095, -6.799)
    root.add_child(ceiling)
    Lamps.install(ceiling, library.assets[447])
    return root
