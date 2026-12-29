## Layered ridgelines around the valley. The skyline moves more slowly than
## the near landscape. Each delivery uses its own repeatable geology.
extends Node3D
const ALPINE := ["385d80","6385aa","7b96ac","9eb6c7","e0eff8","fffaf5"]
const SUNSET := ["544f77","896e88","a48495","ce9a90","ffdcc4","ffefd1"]
const RED := ["8d4953","bf6053","cd8265","f8a469","dd7549","ffd792"]
const DUSK := ["35305a","373465","424c7f","675995","7a72a0","9ba4ce"]
const FIR := ["155841","3c6c51","557f50","83a04c","846f4f","779738"]
const SEA := ["385979","56768a","799faa","96adad","b3c7bc","cedcd8"]
var patches := 0
var zone := 0
var origin := Vector3.ZERO
var scale_factor := .0
var rng := RandomNumberGenerator.new()
var base_hue: Array
var shoulder := FastNoiseLite.new()
var peaks := FastNoiseLite.new()
var rough := FastNoiseLite.new()
var strata := FastNoiseLite.new()
var palette: Array[Color] = []
var horizon: Node3D

func setup(district:int,night:bool,seed_value:int,home:Vector3) -> void:
    name="Snowline"
    zone=district
    origin=home
    rng.seed=seed_value
    var swatches: Array = DUSK if night else (RED if zone in [4,6] else (SUNSET if zone==1 else ALPINE))
    for hex:String in swatches: palette.append(Color(hex))
    _noise(peaks,.017,seed_value,4)
    _noise(shoulder,.0072,seed_value+96,3)
    _noise(rough,.13,seed_value+57,3)
    _noise(strata,.026,seed_value+125,4)
    for k in 3: _build(k,night)
    follow(origin)

func _noise(noise:FastNoiseLite,freq:float,s:int,n:int) -> void:
    noise.seed=s
    noise.noise_type=FastNoiseLite.TYPE_SIMPLEX_SMOOTH
    noise.frequency=freq
    noise.fractal_type=FastNoiseLite.FRACTAL_FBM
    noise.fractal_octaves=n

func _profile(point:Vector3,ring:int,j:int,divs:int,initial:float) -> float:
    var a := shoulder.get_noise_2d(point.x+ring*250.,point.z)
    var n := peaks.get_noise_2d(point.x,point.z)
    var surface := rough.get_noise_2d(point.x,point.z)
    var fraction := float(j)/divs
    var slope := smoothstep(.0,.88,fraction)
    var edge := smoothstep(.94,1.,fraction)
    var begin := float([45.,21.,9.][ring])
    var height := (initial+begin)*slope-begin-edge*(initial+begin)
    var uplift := (a*.67+n*.51+surface*.086)*initial*1.24*smoothstep(.0,.71,fraction)
    if zone in [4,6] and ring<2:
        var flat := minf(1.,.41+2.3*(n+.5*a+.072))
        height=(initial+begin)*slope-begin+initial*(flat*.52+.95*a+.061*surface)*slope
        if edge>.0: height = -begin
    else:
        height+=uplift*.71
    if zone==2 and ring==2: height-=12.
    return height

func _colour(point:Vector3,ring:int,night:bool,f:float) -> Color:
    var r := rough.get_noise_2d(point.z*1.2,point.x)
    var noise := strata.get_noise_2d(point.x,point.z)
    if ring==2:
        var near_col := Color(FIR[0]).lerp(Color(FIR[3]),clampf(.53+noise*.81+r*.37,.0,1.))
        if night: near_col = Color("304257")
        elif zone==3: near_col = Color("6c8dae").lerp(Color("eeeeee"),.52+r*.3+noise*.36)
        elif zone in [4,6]: near_col = Color("a54e4a").lerp(Color("e8ad6e"),.57+noise*.34+r*.23)
        elif zone==2: near_col = near_col.lerp(Color("7b9c73"),.53)
        return near_col
    var mist := clampf(.37+noise*.52+r*.34,0.,1.)
    var color := palette[0].lerp(palette[3],mist)
    if zone in [4,6]:
        var level := sin(point.y*.54+noise*.79)
        color=color.lerp(palette[5 if level<.0 else 4],smoothstep(.52,.87,absf(level))*.46)
    else:
        var limit := .62 if zone==3 else (.982 if zone==2 else .81)
        var snow := smoothstep(limit-.075,limit+.012,f+r*.167+noise*.199)
        color=color.lerp(palette[4].lerp(palette[5],mist),snow)
    if ring==1: color=color.lerp(palette[1],.19)
    return color

func _build(ring:int,night:bool) -> void:
    var dist := float([236.,153.,42.][ring])
    var span := float([169.,128.,109.][ring])
    var high := float([49.,28.,10.][ring])
    var seg := int([335,248,203][ring])
    var count := int([17,14,10][ring])
    var map := PackedVector3Array()
    var hues := PackedColorArray()
    var face := PackedInt32Array()
    var normals := PackedVector3Array()
    var rise := .63 if zone in [2,5] else 1.
    if zone==3: rise=1.33
    high*=rise
    for j in count+1:
        var f := float(j)/count
        for k in seg:
            var theta := float(k)*TAU/seg+float(j%2)*PI/seg
            var angle := theta+rng.randf_range(-.26,.26)/seg
            var rad := dist+f*span+rng.randf_range(-.23,.23)*(span/count)
            var pt := Vector3(sin(angle),0.,cos(angle))*rad
            pt.y=_profile(pt,ring,j,count,high)
            map.append(pt)
            hues.append(_colour(pt,ring,night,pt.y/high))
            if j<count:
                var a := j*seg+k
                var b := j*seg+((k+1)%seg)
                face.append_array(PackedInt32Array([a,a+seg,b,b,a+seg,b+seg]))
    for j in count+1:
        for k in seg:
            var a := j*seg+k
            var dx := map[j*seg+((k+1)%seg)]-map[j*seg+((k+seg-1)%seg)]
            var dz := map[a+(seg if j<count else 0)]-map[a-(seg if j>0 else 0)]
            normals.append(dz.cross(dx).normalized())
    var arr := []
    arr.resize(Mesh.ARRAY_MAX)
    arr[Mesh.ARRAY_VERTEX]=map
    arr[Mesh.ARRAY_COLOR]=hues
    arr[Mesh.ARRAY_NORMAL]=normals
    arr[Mesh.ARRAY_INDEX]=face
    var mesh := ArrayMesh.new()
    mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arr)
    var paint := StandardMaterial3D.new()
    paint.vertex_color_use_as_albedo=true
    paint.roughness=.99
    paint.metallic_specular=.0
    paint.cull_mode=BaseMaterial3D.CULL_DISABLED
    paint.disable_fog=true
    paint.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
    # Bake the distant ridges' light direction and atmospheric falloff.
    var key := Vector3(-.52,.73,.46).normalized()
    var mist := Color("5c5a95") if night else Color("92b7e6")
    if not night and zone in [1,4,5,6]: mist=Color("e6bdb9")
    var light := 1. if not night else .65
    for n in hues.size():
        var a := normals[n]
        var tint := hues[n]
        var direct := maxf(.0,a.dot(key))
        var light_value := (.76+.37*direct)*light
        var surface := Color(tint.r*light_value,tint.g*light_value,tint.b*light_value)
        var air := float([.42,.31,.21][ring])+minf(.18,maxf(.0,1.-map[n].y/high)*.142)
        hues[n]=surface.lerp(mist,air)
    arr[Mesh.ARRAY_COLOR]=hues
    mesh.clear_surfaces()
    mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arr)
    var model := MeshInstance3D.new()
    model.name="Ridge%d"%ring
    model.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    model.mesh=mesh
    model.material_override=paint
    add_child(model)

func follow(point:Vector3) -> void:
    position=Vector3(point.x,origin.y-1.,point.z)
