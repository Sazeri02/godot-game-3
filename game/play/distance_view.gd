## The valley outside the playable road. The seed controls the spacing of
## mountain passes, exposed rock faces, tree lines and high pastures.
extends Node3D

# Each palette runs from the shaded and sunlit faces of the rock, through
# the cornice, to the grass and to the firs. Haze is added after lighting.
const ALPS := ["37477e","8583a5","b5c4ee","fff9ff","36746a","bad464","13436a","567f70"]
const LARCH := ["454069","bc806b","e7acca","fff4d6","46605f","dec15b","233357","548269"]
const COAST := ["516685","e1ad8d","ccd8df","fff7e2","52877b","d0d769","14536a","66946a"]
const GLACIER := ["293663","8888ae","98b5ea","fffaff","647ead","eef9ff","183d5c","83adae"]
const MESA := ["803f55","e88752","dd7741","ffd385","924b4d","f3a658","643e47","99905c"]
const CAPITAL := ["4f5484","b18796","bcc5ed","ffe4db","3e756c","cbcc6f","334667","6a8767"]
const RIDGE := ["69385c","d56558","e57651","ffce83","8c4757","efa460","513a5c","91715f"]
const MOON := ["171936","343265","484e8a","95a7e5","1e2d4b","435b76","141938","253f65"]
const MIST := ["81a9e8","d6a8c0","a5c7e9","8bb4ed","efac84","c6afde","c787a2"]

var zone := 0
var origin := Vector3.ZERO
var rng := RandomNumberGenerator.new()
var _palette: Array[Color] = []
var _mist := Color.WHITE
var _light := Vector3.ZERO
var _mesa := false
var _wind := 0.0
var _land := FastNoiseLite.new()
var _scree := FastNoiseLite.new()
var _folds := FastNoiseLite.new()
var _pine := FastNoiseLite.new()
var _summits := PackedVector3Array()
var _grit := PackedFloat32Array()
var _trees := PackedVector3Array()
var _leaves := PackedColorArray()
var _branches := PackedInt32Array()
var _mat := StandardMaterial3D.new()

func setup(district: int, night: bool, seed_value: int, home: Vector3) -> void:
    name = "Snowline"
    zone = district
    origin = home
    rng.seed = seed_value
    _mesa = zone in [4, 6]
    var set_of_colors: Array = [ALPS, LARCH, COAST, GLACIER, MESA, CAPITAL, RIDGE][zone]
    if night:
        set_of_colors = MOON
    for hex: String in set_of_colors:
        _palette.append(Color(hex))
    _mist = Color("50548d") if night else Color(MIST[zone])
    _light = Vector3(-0.53, 0.64, 0.49).normalized()
    if zone in [1, 5, 6]:
        _light = Vector3(0.675, 0.564, 0.45).normalized()
    if night:
        _light = Vector3(-0.36, 0.51, -0.78).normalized()
    _noise(_land, 0.0094, seed_value, 3)
    _noise(_folds, 0.054, seed_value + 125, 3)
    _noise(_scree, 0.181, seed_value + 37, 2)
    _noise(_pine, 0.059, seed_value + 96, 2)
    _mat.vertex_color_use_as_albedo = true
    _mat.cull_mode = BaseMaterial3D.CULL_DISABLED
    _mat.disable_fog = true
    _mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    _wind = rng.randf_range(-0.36, 0.36)
    # A saddle before each peak. Neighbouring flanks share the same pass.
    var spires := 21 if _mesa else 19
    for i in spires:
        _summits.append(Vector3(rng.randf_range(0.225, 0.762),
                rng.randf_range(0.145, 0.204), rng.randf_range(0.073, 0.116)))
        _grit.append(rng.randf_range(-0.47, 0.47))
    _build(0, spires * 45, 16, 401.0, 162.0)
    _build(1, 489, 12, 256.0, 113.0)
    _build(2, 353, 11, 145.0, 91.0)
    if not _branches.is_empty():
        _model("TreeLine", _trees, _leaves, _branches)
        _trees.clear()
        _leaves.clear()
        _branches.clear()
    follow(origin)

func _noise(noise: FastNoiseLite, freq: float, seed_value: int, layers: int) -> void:
    noise.seed = seed_value
    noise.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
    noise.frequency = freq
    noise.fractal_type = FastNoiseLite.FRACTAL_FBM
    noise.fractal_octaves = layers

func _mountain(theta: float, radius: float, height: float) -> Vector3:
    var size := _summits.size()
    var phase := fposmod(theta * size / TAU, float(size))
    var band := floori(phase)
    var spire := _summits[band]
    var next := _summits[(band+1) % size]
    var depth := 1.0 - height
    var x := phase - band
    var lean := _grit[band] * depth
    var basin := lerpf(spire.z, next.z, x)
    var flank := (spire.x - x) / spire.x if x < spire.x else (x - spire.x) / (1.0 - spire.x)
    var angle := theta + _wind + lean * 0.17
    var pt := Vector3(sin(angle), 0.0, cos(angle)) * radius
    var stone := _scree.get_noise_2d(pt.x, pt.z)
    var vein := _folds.get_noise_2d(theta * 395.0, radius * 0.36)
    var crag := _land.get_noise_2d(pt.x, pt.z)
    # Inclined spurs continue below the snowline. A sharp crest overhangs
    # their broad shoulders. Erosion cuts into the shaded side of each spur.
    var spur := absf(sin(x * 13.4 + _grit[band] * 7.0 + 0.71 * vein))
    var edge := lerpf(spire.y, basin, flank)
    var texture := 0.011 * stone + 0.017 * vein + 0.023 * crag
    var gully := smoothstep(0.0, 0.27, depth) * (0.027 * spur + 0.034 * absf(vein))
    if _mesa:
        edge = lerpf(basin, spire.y, smoothstep(0.245, 0.393, 1.0 - flank + crag*0.33))
        texture *= 0.36
        gully *= 0.37
    var elevation := float([1.0, 0.96, 0.72, 1.19, 0.94, 0.82, 0.91][zone])
    var summit := (edge + texture - gully) * 401.0 * elevation
    if _mesa:
        pt.y = summit - 15.0 * depth - 31.0 * smoothstep(0.085, 0.25, depth) - depth * depth * 62.0
    else:
        pt.y = summit - depth * 113.0
    return pt

func _foothill(theta: float, radius: float, height: float, ring: int) -> Vector3:
    var pt := Vector3(sin(theta), 0.0, cos(theta)) * radius
    var relief := _land.get_noise_2d(pt.x, pt.z + ring * 839.0)
    var ridge := _folds.get_noise_2d(pt.x * 0.54, pt.z * 0.54)
    var basin := _scree.get_noise_2d(pt.z, pt.x)
    var mile := 0.5 + 0.5 * sin(theta * (11 if ring == 1 else 9) + 4.0 * _wind + 2.1 * relief)
    var f := smoothstep(0.0, 1.04, height)
    var top := (17.8 + mile * 6.4 + 21.6 * relief + 9.4 * ridge + 2.4 * basin) if ring == 1 else (
        5.2 + 3.7 * mile + 9.4 * relief + 5.1 * ridge + 0.86 * basin)
    var bench := smoothstep(0.51, 0.671, height + 0.072 * ridge + 0.11 * relief)
    var lower := -20.0 if ring == 1 else -34.0
    var level := float([1., 1.12, 0.51, 1.16, 1.07, 0.88, 0.96][zone])
    pt.y = lerpf(lower, top * level, f) + (bench - f) * (13.0 if ring == 1 else 9.0)
    if zone == 2 and ring == 2:
        pt.y -= 7.4
    return pt

func _build(ring: int, count: int, rows: int, radius: float, span: float) -> void:
    var points := PackedVector3Array()
    var colors := PackedColorArray()
    var faces := PackedInt32Array()
    var size := count * (rows + 1)
    points.resize(size)
    colors.resize(size)
    faces.resize(rows * count * 6)
    var increment := TAU / count
    var slot := 0
    for j in rows + 1:
        var u := float(j) / rows
        var f := 1.0 - pow(1.0-u, 1.41) if ring == 0 else u
        var depth := span * (1.0-f)
        for k in count:
            var angle := increment * (k + rng.randf_range(-0.19, 0.19))
            var rad := radius - depth + rng.randf_range(-0.19,0.19) * span / rows
            var a := j*count + k
            if ring == 0:
                points[a] = _mountain(angle, rad, f)
            else:
                points[a] = _foothill(angle, rad, f, ring)
            if j < rows:
                var b := j*count + ((k+1) % count)
                faces[slot] = a
                faces[slot+1] = a + count
                faces[slot+2] = b
                faces[slot+3] = b
                faces[slot+4] = a + count
                faces[slot+5] = b + count
                slot += 6
    for j in rows + 1:
        for k in count:
            var a := j*count + k
            var b := j*count + ((k+1) % count)
            var left := points[j*count + ((k+count-1) % count)]
            var back := points[a-count] if j > 0 else points[a]
            var along := points[b] - left
            var inland := (points[a+count] if j < rows else points[a]) - back
            var n := inland.cross(along).normalized()
            var point := points[a]
            var sun := clampf(n.dot(_light), -0.43,1.0)
            var falloff := _scree.get_noise_2d(point.z,point.x)
            if ring == 0:
                colors[a] = _crags(point, sun, n.y, falloff)
            else:
                colors[a] = _grass(point, sun, n.y, falloff, ring)
                if point.y > -1.6 and j > 0 and n.y > 0.43:
                    _plant(point, points[b], n, sun, ring)
    _model(["HighPass", "HighPastures", "ValleySides"][ring], points, colors, faces)

func _crags(point: Vector3, sun: float, slope: float, grit: float) -> Color:
    var veins := _folds.get_noise_2d(point.x, point.z)
    var light := smoothstep(-0.057, 0.81, sun + 0.195 * grit)
    var slate := _palette[0].lerp(_palette[1], light)
    var ice := _palette[2].lerp(_palette[3], light)
    var high := point.y / 73.0
    var line := float([0.65,0.65,0.82,0.37,0.0,0.67,0.0][zone])
    var amount := smoothstep(line-0.031, line+0.022,
        high + 0.102 * grit + 0.123 * veins + 0.235 * (slope - 0.64))
    if _mesa:
        var band := sin(point.y * 0.59 + 0.79 * veins)
        amount = smoothstep(0.44,0.77,absf(band)) * 0.51
    var surface := slate.lerp(ice, amount)
    var air := 0.13 + 0.31 * clampf(1.0-high,0.0,1.0)
    return surface.lerp(_mist, air)

func _grass(point: Vector3, sun: float, slope: float, grit: float, ring: int) -> Color:
    var meadow := _pine.get_noise_2d(point.x, point.z)
    var direct := smoothstep(-0.04, 0.87, sun + 0.097*grit)
    var color := _palette[4].lerp(_palette[5], direct * (0.82 + meadow * 0.43))
    var woods := _palette[6].lerp(_palette[7],direct)
    var cover := 1.0 - smoothstep(-0.22, 0.28, meadow)
    if zone == 3: cover *= 0.42
    var face := smoothstep(0.38,0.94,1.0-slope+0.22*grit)
    var stone := _palette[0].lerp(_palette[1], direct)
    var air := 0.32 if ring == 1 else 0.18
    air += 0.21 * (1.0 - clampf(point.y / (25.0 if ring == 1 else 10.0), 0.0, 1.0))
    return color.lerp(woods,cover*.83).lerp(stone, face).lerp(_mist,air)

func _plant(a: Vector3, b: Vector3, normal: Vector3, sun: float, ring: int) -> void:
    var value := _pine.get_noise_2d(a.x,a.z)
    if _mesa or value > 0.05 or rng.randf() < 0.39:
        return
    var light := smoothstep(-0.11,0.89, sun)
    var air := 0.36 if ring == 1 else 0.22
    var sunlit := _palette[7].lerp(_mist, air)
    var shaded := _palette[6].lerp(_mist, air)
    var count := rng.randi_range(2,5)
    for i in count:
        var where := a.lerp(b, rng.randf())
        var side := Vector3(where.z,0.0,-where.x).normalized()
        var back := side.cross(Vector3.UP)
        where -= back * (0.24 + rng.randf() * 0.49)
        where.y -= 0.34
        var height := rng.randf_range(1.41,4.02) * (1.17 if ring == 1 else 0.79)
        if zone == 2: height *= 0.68
        var width := height * rng.randf_range(0.163,0.259)
        var top := Vector3.UP * height
        var lean := side * rng.randf_range(-0.19,0.19)
        var k := _trees.size()
        var leaf := shaded.lerp(sunlit, light * 0.53 + rng.randf() * 0.22)
        var dim := shaded.lerp(leaf, 0.44)
        var rim := sunlit.lerp(leaf,0.34)
        if zone == 3:
            rim = rim.lerp(_palette[3], light * 0.61)
        _trees.append(where + top + lean)
        _trees.append(where + top * 0.22 - side * width)
        _trees.append(where)
        _trees.append(where + top * 0.22 + side * width)
        _trees.append(where + top * 0.29)
        _leaves.append(rim)
        _leaves.append(dim)
        _leaves.append(shaded)
        _leaves.append(rim)
        _leaves.append(leaf)
        _branches.append_array(PackedInt32Array([k,k+1,k+4, k+1,k+2,k+4, k+4,k+2,k+3, k+4,k+3,k]))

func _model(title: String, points: PackedVector3Array, shades: PackedColorArray, faces: PackedInt32Array) -> void:
    var arr := []
    arr.resize(Mesh.ARRAY_MAX)
    arr[Mesh.ARRAY_VERTEX] = points
    arr[Mesh.ARRAY_COLOR] = shades
    arr[Mesh.ARRAY_INDEX] = faces
    var mesh := ArrayMesh.new()
    mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arr)
    var model := MeshInstance3D.new()
    model.name = title
    model.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    model.mesh = mesh
    model.material_override = _mat
    add_child(model)

func follow(point: Vector3) -> void:
    position = Vector3(point.x,origin.y-1.,point.z)
