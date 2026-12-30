## The catalogue photo studio. Instantiate as a child, install once, then
## show_id(number). The host feeds motion through tick and owns the UI.
## Pan is a drag in radians. Positive zoom pulls back logarithmically.
## Positive height moves the aim up by a fraction of the subject's height.
extends Node3D

const Assets := preload("res://play/assets.gd")
const Collection := preload("res://play/collection.gd")
const STUDIO_LAYER := 1 << 16
const VFOV := 34.0
const FIT := Vector2(.64,.68)

var exhibit: Collection
var camera: Camera3D
var _db: Assets
var _sweep: MeshInstance3D
var _paper: ShaderMaterial
var _key: DirectionalLight3D
var _fill: DirectionalLight3D
var _rim: DirectionalLight3D
var _angle := Vector2.ZERO
var _from := Vector2.ZERO
var _to := Vector2.ZERO
var _swing := 1.0
var _clock := 0.0
var _zoom := 0.0
var _height := 0.0
var _moved := false
var _aspect := 1.6
var _span := 1.0
var _quality := 1


## The horizon is a bend in a continuous roll of paper. The two side lamps
## illuminate the subject only. The key casts the one shadow on the roll.
const PAPER := """
shader_type spatial;
render_mode cull_disabled, diffuse_lambert, specular_disabled, ambient_light_disabled;
uniform vec2 width;
uniform float yaw;
varying vec3 point;

void vertex() {
    point = VERTEX;
}

void fragment() {
    float h = 1.0 - SCREEN_UV.y;
    vec3 floor_color = vec3(.689,.804,.857);
    vec3 glow = vec3(.829,.923,.953);
    vec3 sky = vec3(.34,.652,.875);
    float horizon = clamp(-point.z * .34 + point.y * .41, .0, 1.0);
    vec3 tint = mix(floor_color,glow,smoothstep(.0,.76,h + .18*horizon));
    tint = mix(tint,sky,smoothstep(.48,1.13,h) * (.45 + .55*horizon));
    vec2 center = SCREEN_UV - vec2(.42,.57);
    tint *= 1.017 - dot(center,center)*.27;
    vec2 p = mat2(vec2(cos(yaw),-sin(yaw)),vec2(sin(yaw),cos(yaw))) * point.xz;
    vec2 foot = p / width;
    float contact = exp(-1.73 * dot(foot,foot));
    float shade = exp(-.74 * dot(foot,foot));
    tint *= 1.0 - (.138 * contact + .092 * shade) * (1.0 - smoothstep(.0,.18,point.y));
    float dither = fract(52.982 * fract(dot(FRAGCOORD.xy,vec2(.06711056,.00583715))));
    tint += (dither - .5) / 420.0;
    if (!OUTPUT_IS_SRGB) {
        tint = pow(max(tint,vec3(.0)),vec3(2.2));
    }
    EMISSION = tint * .897;
    ALBEDO = tint;
    ROUGHNESS = 1.0;
}

void light() {
    DIFFUSE_LIGHT += vec3(.036 * ATTENUATION);
}
"""


func install(db: Assets, graphics: int) -> void:
    _db = db
    _quality = clampi(graphics, 0, 2)
    if is_instance_valid(camera):
        _key.shadow_enabled = _quality > 0
        _rim.visible = _quality > 0
        camera.current = true
        return
    name = "Gallery"
    camera = Camera3D.new()
    camera.name = "StudioCamera"
    camera.fov = VFOV
    camera.keep_aspect = Camera3D.KEEP_HEIGHT
    camera.environment = _world()
    add_child(camera)
    camera.current = true
    _paper = ShaderMaterial.new()
    var shader := Shader.new()
    shader.code = PAPER
    _paper.shader = shader
    _paper.set_shader_parameter("width", Vector2(.35,.4))
    _sweep = MeshInstance3D.new()
    _sweep.name = "Cyclorama"
    _sweep.mesh = _roll()
    _sweep.material_override = _paper
    _sweep.layers = STUDIO_LAYER
    _sweep.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    add_child(_sweep)
    _key = _lamp("Key", "ffe6bf", .524, .667)
    _key.light_cull_mask |= STUDIO_LAYER
    _key.shadow_enabled = _quality > 0
    _key.shadow_bias = .017
    _key.shadow_normal_bias = .67
    _key.shadow_blur = 2.4
    _key.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
    _fill = _lamp("Fill", "d6e6ff", .17, .175)
    _rim = _lamp("Edge", "fff2ce", .294, .93)
    _rim.visible = _quality > 0
    exhibit = Collection.new()
    exhibit.name = "Exhibit"
    add_child(exhibit)


func _world() -> Environment:
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("91cbe7")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color("e6f0fa")
    env.ambient_light_energy = .593
    env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
    env.tonemap_exposure = .952
    if _quality == 0:
        env.reflected_light_source = Environment.REFLECTION_SOURCE_DISABLED
        return env
    if DisplayServer.get_name()!="headless":
        RenderingServer.frame_pre_draw.connect(_light_booth,CONNECT_ONE_SHOT)
    return env

func _light_booth() -> void:
    var env:=camera.environment
    # A soft reflection gives the painted bodywork and metal rims a readable
    # edge even when the booth completely covers the camera's background.
    var dome := ProceduralSkyMaterial.new()
    dome.sky_top_color = Color("b7d3e8")
    dome.sky_horizon_color = Color("fff9ec")
    dome.ground_horizon_color = Color("e7e4d9")
    dome.ground_bottom_color = Color("5e8397")
    dome.sun_angle_max = 0
    env.sky = Sky.new()
    env.sky.radiance_size = Sky.RADIANCE_SIZE_32
    env.sky.process_mode = Sky.PROCESS_MODE_INCREMENTAL
    env.sky.sky_material = dome
    env.reflected_light_source = Environment.REFLECTION_SOURCE_SKY


func _lamp(title: String, shade: String, energy: float, specular: float) -> DirectionalLight3D:
    var light := DirectionalLight3D.new()
    light.name = title
    light.light_color = Color(shade)
    light.light_energy = energy
    light.light_specular = specular
    light.light_cull_mask = 1
    add_child(light)
    return light


static func _roll() -> ArrayMesh:
    var profile := PackedVector3Array([Vector3(0,0,12), Vector3(0,0,-1.2)])
    for i in range(1,33):
        var t := i * PI / 64
        profile.append(Vector3(0, 1.76 * (1 - cos(t)), -1.2 - 1.76 * sin(t)))
    profile.append(Vector3(0, 12, -2.96))
    var roll := SurfaceTool.new()
    roll.begin(Mesh.PRIMITIVE_TRIANGLES)
    var rim := Vector3.RIGHT * 27
    for i in profile.size() - 1:
        var a := profile[i]
        var b := profile[i+1]
        for point in [a-rim,b-rim,b+rim,a-rim,b+rim,a+rim]:
            roll.add_vertex(point)
    roll.generate_normals()
    return roll.commit()


func show_id(id: int) -> bool:
    if not exhibit or not exhibit.exhibit(_db,id):
        return false
    _clock = 0
    var size := exhibit.framing_bounds.size
    _span = maxf(.001, maxf(size.x, maxf(size.y, size.z)))
    _sweep.scale = Vector3.ONE * _span
    _sweep.position.y = -.00024 * _span
    var base := exhibit.bounds.size / _span
    var footprint := Vector2(maxf(.065,base.x * .57), maxf(.065,base.z * .57))
    _paper.set_shader_parameter("width", footprint)
    center()
    return true


func center() -> void:
    if not exhibit or not exhibit.model:
        return
    _moved = false
    _swing = 1.0
    _angle = exhibit.recommended_view() * PI / 180.0
    _zoom = 0
    _height = 0
    _frame()


func demo() -> void:
    if not exhibit or not exhibit.perform() or _moved:
        return
    # Keep a hand-set camera untouched. Ease towards hidden loading gear
    # on the first take while the latch or ramp begins moving.
    _from = _angle
    _to = exhibit.recommended_view(true) * PI / 180.0
    _swing = .0


func tick(dt: float, pan: Vector2 = Vector2.ZERO, zoom: float = .0, height := .0) -> void:
    if not exhibit or not exhibit.model:
        return
    if not is_finite(dt) or not pan.is_finite() or not is_finite(zoom) or not is_finite(height):
        return
    _clock += maxf(.0,dt)
    exhibit.sample(_clock)
    if pan != Vector2.ZERO or zoom != .0 or height != .0:
        _moved = true
        _swing = 1
        _angle.x = wrapf(_angle.x - pan.x, -PI, PI)
        _angle.y = clampf(_angle.y + pan.y, .035, 1.47)
        _zoom = clampf(_zoom + zoom, -1.52, .72)
        _height = clampf(_height + height, -.51, .59)
    elif _swing < 1:
        _swing = minf(1, _swing + dt / .651)
        _angle = _from.lerp(_to, smoothstep(.0,1.0,_swing))
    _frame()


func _frame() -> void:
    var viewport := get_viewport()
    if viewport:
        var pixels := viewport.get_visible_rect().size
        _aspect = maxf(.1, pixels.x / maxf(1.0,pixels.y))
    var box := exhibit.framing_bounds
    var up := Basis(Vector3.UP, _angle.x)
    var sight := up * Basis(Vector3.RIGHT, -_angle.y)
    var target := box.get_center()
    var v := tan(deg_to_rad(VFOV) * .5)
    var h := v * _aspect
    var reach := 0.0
    var near_corner := 0.0
    for i in 8:
        var local := (box.get_endpoint(i) - target) * sight
        near_corner = maxf(near_corner, local.z)
        reach = maxf(reach, local.z + maxf(absf(local.x)/(h*FIT.x), absf(local.y)/(v*FIT.y)))
    # Zoom from the closest corner so even the largest zoom cannot put the
    # lens inside the figure, wheel hub, doorway or glass souvenir.
    var distance := near_corner + (reach - near_corner) * exp(_zoom)
    target += Vector3.UP * (box.size.y * _height)
    target -= sight.y * (.018 * distance * v)
    camera.transform = Transform3D(sight, target + sight.z * distance)
    camera.near = maxf(.0002, (distance - near_corner) * .144)
    camera.far = distance + 14 * _span
    _sweep.basis = up.scaled(Vector3.ONE * _span)
    _paper.set_shader_parameter("yaw", _angle.x)
    _key.directional_shadow_max_distance = maxf(.1,distance + _span * 1.52)
    _key.basis = up * Basis.looking_at(Vector3(.756,-1,-.54).normalized())
    _fill.basis = up * Basis.looking_at(Vector3(-.846,-.32,-.74).normalized())
    _rim.basis = up * Basis.looking_at(Vector3(-.214,-.74,1).normalized())
