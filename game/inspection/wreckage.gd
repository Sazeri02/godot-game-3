## Book 15. Swap an intact asset for its matched damaged scene.
## The caller owns placement, impact detection, timing and cleanup.
class_name DeliveryWreckage
extends RefCounted

const Library := preload("res://inspection/library.gd")
const DURATION := 1.0
const IDLE := ["swim", "fin", "peek", "jet"]
var library: Library
var pairs := {}

func _init(source: Library) -> void:
    library = source
    for id: int in source.assets:
        var row: Dictionary = source.assets[id]
        if row.has("debris") and row.has("replaces"):
            pairs[int(row.replaces)] = id

## IDs are stable across books. Zero means this item has no bespoke break.
func replacement(intact_id: int) -> int:
    return pairs.get(intact_id, 0)

func record(model: Node3D) -> Dictionary:
    if not model:
        return {}
    return library.assets.get(model.get_meta("wreckage_id", 0), {})

## Returns a detached Node3D in the authored rest pose. Place its root on
## the receiving surface, with +Y along the normal and +Z facing forward.
func spawn(intact_id: int) -> Node3D:
    var id := replacement(intact_id)
    if not id:
        return null
    var instance := library.instance(id)
    var model := bind(instance, id)
    if instance and not model:
        instance.free()
    return model

## For an existing instance, pass the DAMAGED id here. Store local node
## paths instead of references so duplicate() can be used to pool debris.
func bind(model: Node3D, id: int) -> Node3D:
    var row: Dictionary = library.assets.get(id, {})
    if not model or not row.has("debris"):
        return null
    if model.has_meta("wreckage_id"):
        return model if int(model.get_meta("wreckage_id")) == id else null
    var channels: Array[Dictionary] = []
    var count := 0
    var span := clampf(Library.vector(row.size).length() * 0.348, 0.37, 1.62)
    for key: String in row.debris:
        var part := model.find_child(key, true, false) as Node3D
        if not part:
            return null
        # Stagger loose pieces without consuming the game's random stream.
        var phase := fposmod(id * 0.321 + count * 0.618034, 1.0)
        var radial := Library.vector(row.pivots[key])
        var radius := 0.0
        var surface := 0.0
        if key.begins_with("Ball_"):
            # Cushions on the billiard table and slats inside the bowling
            # crate contain the balls left on the upper level.
            if id == 1415:
                radius = 0.041
                surface = 0.809 if radial.y > 0.75 else 0.0
            elif id == 1478:
                radius = 0.2019
                surface = 0.10 if radial.y > 0.25 else 0.0
                if surface > 0.0:
                    radial = Vector3.ZERO
                else:
                    # The tray's lip catches the rearward motion.
                    radial = radial.limit_length(0.55)
        radial.y = 0.0
        channels.append({
            "path": model.get_path_to(part),
            "rest": part.transform,
            "role": row.debris[key],
            "phase": phase,
            "travel": radial.limit_length(span * 1.25),
            "span": span,
            "radius": radius,
            "surface": surface,
            "door": key == "Ajar"
        })
        count += 1
    model.set_meta("wreckage_id", id)
    model.set_meta("wreckage_channels", channels)
    return model

func reset(model: Node3D) -> bool:
    if not model or not model.has_meta("wreckage_channels"):
        return false
    for channel: Dictionary in model.get_meta("wreckage_channels"):
        var part := model.get_node_or_null(channel.path) as Node3D
        if not part:
            return false
        part.transform = channel.rest
    return true

## Absolute seconds since landing. Deterministic when seeking or reversing.
## Pass animate_idle=false to settle every channel at DURATION.
func pose(model: Node3D, seconds: float, animate_idle := true) -> bool:
    if not model or not model.has_meta("wreckage_channels") or not is_finite(seconds):
        return false
    var t := maxf(0.0, seconds)
    for channel: Dictionary in model.get_meta("wreckage_channels"):
        var part := model.get_node_or_null(channel.path) as Node3D
        if not part:
            return false
        var rest: Transform3D = channel.rest
        if t >= DURATION and (not animate_idle or channel.role not in IDLE):
            part.transform = rest
        else:
            part.transform = _sample(channel, rest, t, animate_idle)
    return true

func _sample(c: Dictionary, home: Transform3D, t: float, animate_idle: bool) -> Transform3D:
    var phase: float = c.phase
    var u := clampf(t / (0.72 + phase * 0.28), 0.0, 1.0)
    var left := 1.0 - u
    var angle := phase * TAU
    var turn := 1.0 if phase < 0.5 else -1.0
    var idle := smoothstep(0.27, 0.87, t) if animate_idle else 0.0
    var travel: Vector3 = c.travel
    var offset := Vector3.ZERO
    match c.role:
        "stay":
            return home
        "hinge":
            # The treasure chest lid was baked open by 1.771 radians.
            var swing := 1.771 * (1.0 - smoothstep(0.0, 0.66, u))
            swing += 0.14 * sin(18.0 * u) * left * u
            return home.rotated_local(Vector3.RIGHT, swing)
        "swing":
            var start := 0.541 if c.door else 0.21 * turn
            return home.rotated_local(Vector3.UP, start * cos(7.8 * u) * left * left)
        "swim":
            offset = Vector3(0.017 * sin(2.7 * t + angle), 0.012 * sin(4.1 * t + angle), 0.0)
            return home.translated(offset * idle).rotated_local(Vector3.UP, idle * 0.11 * sin(3.2 * t + angle))
        "fin":
            return home.rotated_local(Vector3.UP, 0.29 * idle * sin(13.0 * t + angle))
        "peek":
            var rise := smoothstep(0.09, 0.76, u)
            var lift := -0.264 * (1.0 - rise) + 0.013 * idle * sin(4.1 * t)
            return home.translated(Vector3.UP * lift).rotated_local(Vector3.UP, -0.16 * (1.0 - rise) + 0.265 * idle * sin(2.3 * t))
        "jet":
            var surge := 0.045 + 0.955 * smoothstep(0.0, 0.52, u)
            surge += (sin(11.2 * t) + 0.6 * sin(21.5 * t)) * 0.021 * idle
            return home.scaled_local(Vector3(1, surge, 1))
        "flow":
            var width := 1.0 - 0.82 * left * left * left
            return home.scaled_local(Vector3(width, 1.0, width))
        "settle":
            # Heavier parts compress once. Keep stacked elements registered.
            offset.y = 0.065 * c.span * left * left * absf(cos(6.4 * u))
        "fall":
            offset = -0.155 * travel * left * left
            offset.y = 0.233 * c.span * maxf(0.0, 1.0 - 3.7 * u * u)
            offset.y += 0.032 * c.span * _hop(u, 0.52, 0.82)
            home = home.rotated_local(Vector3.UP, 0.23 * turn * left * left)
        "bounce":
            offset = -0.63 * travel * left * left
            var first := 0.34 * maxf(0.0, 1.0 - 4.34 * u * u)
            offset.y = c.span * (first + 0.14 * _hop(u, 0.48, 0.79) + 0.035 * _hop(u, 0.79, 0.963))
            home = home.rotated_local(Vector3.UP, 1.72 * turn * left * left)
        "roll":
            offset = -0.44 * travel * left * left
            offset.y = 0.09 * c.span * _hop(u, -0.17, 0.38)
            if c.radius > 0.0:
                var rolling := Vector3(offset.x, 0.0, offset.z)
                # A low-poly ball touches the ground at a different bevel
                # as it rolls. Ease onto the final resting facet.
                var clearance := maxf(0.0, c.radius + 0.0007 + c.surface - home.origin.y)
                offset.y += minf(clearance, rolling.length() * 0.25)
                if not rolling.is_zero_approx():
                    var axis := Vector3.UP.cross(rolling).normalized()
                    home = home.rotated_local(axis, rolling.length() / c.radius)
            else:
                home = home.rotated_local(Vector3.UP, 0.92 * turn * left * left)
    return home.translated(offset)

func _hop(t: float, start: float, finish: float) -> float:
    var v := clampf((t - start) / (finish - start), 0.0, 1.0)
    return 4.0 * v * (1.0 - v)
