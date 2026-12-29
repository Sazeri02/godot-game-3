## Godot-side assembly checks. Use the same script with -- --packed after import.
extends SceneTree

const Library := preload("res://inspection/library.gd")
const Architecture := preload("res://inspection/architecture.gd")
const Passages := preload("res://inspection/passages.gd")
const Motion := preload("res://inspection/motion.gd")

var library := Library.new("--packed" in OS.get_cmdline_user_args())
var gates := Passages.new(library)
var kit := Architecture.new(library)
var errors := 0
var checks := 0
var openings := 0
var drives := 0
var spots := 0
var platforms := 0

func require(ok: bool, where: String) -> void:
    checks += 1
    if not ok:
        push_error(where)
        errors += 1

func spot(root: Node3D, key: String) -> Vector3:
    var at := root.find_child("Mount_" + key, true, false) as Node3D
    if not at:
        require(false, root.name + "/" + key)
        return Vector3.INF
    return Motion.position_in_asset(root, at)

func check_site(id: int) -> void:
    var record: Dictionary = library.assets[id]
    var site := gates.building(id)
    require(site != null, record.name)
    if not site:
        return
    if record.has("luminaire"):
        require(site.find_child("Filament", true, false) is Light3D, record.name + " light")
    for key in record.get("passages", {}):
        var path: Dictionary = record.passages[key]
        var label: String = record.name + "/" + key
        openings += 1
        for step in [0.0, 0.5, 1.0]:
            require(Passages.aperture(site, record, key, step), label)
        if path.has("drive_inside"):
            drives += 1
            var normal := Library.vector(path.normal)
            for reverse in [false, true]:
                if reverse and not path.get("reverse", true):
                    continue
                var truck := gates.cake_run(site, id, key, 1.0, reverse)
                require(truck != null, label + " loaded pickup")
                if truck:
                    var approach := Passages.driveway(record, key, 0, reverse)
                    var difference := approach.origin - truck.position
                    require(difference.distance_to(normal * (4.67 + float(path.drive_inside))) < 0.0001, label + " travel")
                    require(truck.basis.z.distance_to(normal if reverse else -normal) < 0.0001, label + " heading")
                    require(absf(truck.position.y - (float(path.point[1]) - 0.038 + Passages.FLOOR_GAP)) < 0.0001, label + " sill")
                    truck.free()
        require(Passages.aperture(site, record, key, 0), label + " close")
    require(not Passages.aperture(site, record, "Unknown"), "Reject unmarked passage")
    for key in record.get("stalls", {}):
        var s: Dictionary = record.stalls[key]
        for vehicle in s.fits:
            for reversed in [false, true]:
                var van := gates.park(site, id, key, int(vehicle), reversed)
                require(van != null, record.name + "/" + key)
                if van:
                    var delta := van.position - spot(site, key)
                    require(Vector2(delta.x, delta.z).length() < 0.0001 and absf(delta.y) < 0.015, "parking datum")
                    van.free()
        require(gates.park(site, id, key, 210) == null, "Unsupported vehicle")
        require(gates.park(site, id, key) != null, "Combined parking " + key)
        spots += 1
    for key in record.get("berths", {}):
        var b: Dictionary = record.berths[key]
        var lane := gates.berth(site, id, key, 0.75)
        require(not lane.is_empty(), record.name + "/" + key)
        if lane:
            platforms += 1
            var deck: Vector3 = spot(lane.truck, "Deck") + lane.truck.position
            var transfer := spot(site, b.stage)
            require(absf(deck.y - transfer.y - Passages.FLOOR_GAP) < 0.0001, "Dock level")
            var box: Dictionary = library.assets[int(b.cargo)]
            require(absf(lane.freight.position.y + float(box.minimum[1]) - transfer.y - 0.002) < 0.0001, "Load level")
            require(absf(lane.delta.length() - b.travel) < 0.0001, "Slide distance")
            require(lane.freight.position.distance_to(lane.start + lane.delta * 0.75) < 0.0001, "Staged fraction")
    for i in record.get("floors", []).size():
        require(Passages.floor_stop(site, record, i), "Lift to floor " + str(i))
        require(absf(spot(site, "CarFloor").y - spot(site, "Stop_" + str(i)).y) < 0.0001, "Floor height")
    for i in record.get("instruments", []).size():
        var device: Dictionary = record.instruments[i]
        for turn in range(0, 360, 15):
            for height in [22, 45, 68]:
                require(Passages.aim(site, record, i, turn, height), "Instrument pose")
                var pin := site.find_child(device.pitch, true, false) as Node3D
                var vector := (spot(site, device.target) - Motion.position_in_asset(site, pin)).normalized()
                var direction := Vector3.BACK.rotated(Vector3.RIGHT, deg_to_rad(-height)).rotated(Vector3.UP, deg_to_rad(turn))
                require(vector.distance_to(direction) < 0.0001, "Boresight " + str(turn) + " / " + str(height))
    if id == 570:
        var rig := gates.fishing_boat(site)
        require(rig != null, "Tow position")
        if rig:
            require(spot(rig, "Hitch").distance_to(spot(rig, "Tow")) < 0.0001, "Drawbar")
            require(spot(rig, "Load").distance_to(spot(rig, "Keel")) < 0.0001, "Trailer")
    if id == 587:
        var base := Library.vector(record.anchors.Raise)
        for j in range(41):
            var t := 1.0 - absf(j - 20) / 20.0
            var pickup := gates.chamber_lift(site, t)
            require(pickup != null, "Pickup in airlock")
            if pickup:
                var y := base.y + float(record.deploy[0].travel) * t + Passages.FLOOR_GAP
                require(absf(Motion.position_in_asset(site, pickup).y - y) < 0.0001, "Rising pickup")
        require(site.find_child("Mount_Raise", true, false).get_child_count() == 1, "Reuse the same load")
    site.free()

func check_kit() -> void:
    for i in range(595, 625):
        var rec: Dictionary = library.assets[i]
        var k: Dictionary = rec.kit
        var p := Node3D.new()
        var goal := Vector3(2.113, -0.07, 1.128)
        var piece := kit.place(p, i, goal, "Item")
        require(piece != null and (piece.position + spot(piece, "Base")).distance_to(goal) < 0.0001, rec.name + " base")
        p.free()
        if k.kind == "wall":
            var panel := kit.facade(i, 0, 1)
            require(panel != null, rec.name + " reveal")
            if panel:
                var jamb := panel.get_node("RightJamb") as MeshInstance3D
                require(absf(jamb.position.x - jamb.mesh.size.x * 0.5 - float(k.opening[0]) * 0.5) < 0.0001, "Opening width")
                panel.free()
        for id in k.get("doors", []):
            var front := kit.facade(int(id), i, 1.0)
            require(front != null, rec.name + " landing")
            if front:
                for part in ["Insert", "Landing"]:
                    var node := front.get_node(part) as Node3D
                    require((node.position + spot(node, "Base")).length() < 0.0001, "Door datum")
                front.free()
        for roof in k.get("hosts", {}):
            var unit := kit.roof(int(roof), [i])
            require(unit != null, "Roof " + roof)
            if unit:
                var mount := unit.find_child("Mount_" + k.hosts[roof], true, false) as Node3D
                var plug := mount.get_child(0).find_child("Mount_Base", true, false) as Node3D
                require(Motion.position_in_asset(unit, plug).distance_to(Motion.position_in_asset(unit, mount)) < 0.0001, "Roof seat")
                unit.free()
    require(kit.facade(612, 615) == null, "Reject a garage on a balcony")
    require(kit.roof(596, [602, 603]) == null, "Reject a double crown")
    var room := kit.cottage()
    require(room != null, "Cottage")
    if room:
        room.free()

func _initialize() -> void:
    for i in range(485, 625):
        check_site(i)
    check_kit()
    print(openings, " passages | ", drives, " driveways | ", spots, " parking bays | ", platforms, " loading berths")
    print(checks, " GODOT BUILDING CHECKS | ", errors, " FAILURES")
    quit(1 if errors else 0)
