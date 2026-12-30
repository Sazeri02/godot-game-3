## The scenery camera is local. It only knows sites a player has reached,
## never reads pixels or the gallery and never needs a network connection.
extends RefCounted

const FEE:=60
const BONUS:=300
const PER_PAGE:=6
const MARKERS:={
    1028:[0,"Under the high falls"],
    1029:[1,"Past the little stone wall"],
    1039:[8,"Between two streams"],
    1043:[9,"Where the trail bends"],
    1035:[11,"Before the crossing"],
    1114:[14,"A lantern in the trees"],
    1056:[16,"Beside the first span"],
    1053:[16,"Below the waterfall"],
    1057:[17,"By the second crossing"],
    1052:[17,"Look for eight arms"],
    1055:[18,"After the harbour bridge"],
    1197:[22,"Under the suspension cables"],
    1042:[24,"At the first stream"],
    1040:[35,"Past the first bend"],
    1045:[35,"In the canyon river"],
    1046:[35,"Across from the rocks"],
    1041:[35,"Above the thorn trees"],
    1051:[1213,"Follow the dorsal fin"],
}
const TITLES:=["In the woods","By the sea","Off the beaten track"]
const RADIUS:=24.
var page:=0
var nearby:Array[Dictionary]=[]
var choice:=-1
var seen:Dictionary={}

func reset()->void:
    choice=-1
    nearby.clear()

func open_notes()->void:
    for id:int in MARKERS:
        if not seen.has(id):
            page=floori(MARKERS.keys().find(id)/float(PER_PAGE))
            return

func collect(id:int,file:String)->int:
    if not MARKERS.has(id) or seen.has(id) or not file.begins_with("job-"):return 0
    seen[id]=file
    return FEE+(BONUS if seen.size()==MARKERS.size() else 0)

func restore(prints:Variant)->void:
    seen.clear()
    if not prints is Dictionary:return
    for id in prints:
        if id is int and id in MARKERS and prints[id] is String:
            var file:=str(prints[id])
            if file==file.get_file() and file.begins_with("job-") and file.ends_with("-s%04d.png"%id):
                seen[id]=file

func closest(entries:Array[Dictionary],station:float,missing_only:=true)->int:
    var distance:=RADIUS
    var candidate:=0
    for entry in entries:
        if not MARKERS.has(entry.id) or (missing_only and seen.has(entry.id)):continue
        var d:=absf(station-entry.s)
        if d>=distance:continue
        distance=d
        candidate=entry.id
    return candidate

func find_nearby(entries:Array[Dictionary],station:float)->void:
    reset()
    var ids:=[]
    for entry in entries:
        if entry.id in ids or not MARKERS.has(entry.id):continue
        if absf(station-entry.s)>=RADIUS:continue
        ids.append(entry.id)
        nearby.append(entry)
    nearby.sort_custom(func(a,b):
        if seen.has(a.id)!=seen.has(b.id):return not seen.has(a.id)
        return absf(station-a.s)<absf(station-b.s))

static func _center(entry:Dictionary)->Vector3:
    var aim:Vector3=entry.node.position
    var rise:=float(entry.size.y)*.49
    if entry.water:
        # The painted waterline is above the swimmer's origin. Aim midway
        # between the crest and the top of the visible silhouette.
        rise=lerpf(float(entry.line),float(entry.size.y),.42)
        if entry.id in [1051,1056]:rise=.047
    return aim+Vector3.UP*rise

static func aim_at(entry:Dictionary,camera,route)->void:
    var center:=_center(entry)
    var direction:Vector3=entry.node.basis.z.normalized()
    var face:Vector3=route.at(entry.s-4.7)-center
    face.y=.0
    var width:=maxf(entry.size.y*.94,maxf(entry.size.z,entry.size.x)*.87)
    var height:=.34
    if entry.water:
        # Keep the eye on this side of the bridge and clear of both banks.
        var left:Vector3=entry.forward
        if direction.dot(left)<0.:left=-left
        var away:Vector3=entry.across*float(entry.side)
        var reach:=clampf((entry.node.position-entry.point).dot(away)+float(entry.radius)*.32,.0,2.)
        face=(left*.83+direction*.62+away*(.62-.31*reach)).normalized()
        if face.dot(away)<-.12:
            face=left*.91-away*.12
        height=.56
        if entry.id in [1051,1056]:
            # A high three-quarter view across the shore reveals the tail
            # and both flippers. Keep clear of the approach parapet.
            height=1.43
            face=direction.cross(Vector3.UP).normalized()
            if face.dot(away)<0.:face=-face
            face=(face+direction*.335).normalized()
    else:
        face=face.normalized()
        face=(face*.76+direction.normalized()*.44).normalized()
    var offset:=face.normalized()+Vector3.UP*height
    var range_m:=maxf(1.55,width*(2.25 if not entry.water else 1.96))
    var eye:=center+offset.normalized()*range_m
    if entry.water:
        eye.y=maxf(eye.y,entry.point.y+.69)
    camera.swivel(center,eye)
    camera.orbit(Vector2.ZERO,.0)

func subject()->int:
    if choice<0 or choice>=nearby.size():return 0
    return int(nearby[choice].id)

func framed(camera,terrain)->int:
    if subject()==0:return 0
    var card:Dictionary=nearby[choice]
    var p:=_center(card)
    if camera.is_position_behind(p):return 0
    var size:=camera.get_viewport().get_visible_rect().size as Vector2
    var uv:Vector2=camera.unproject_position(p)/size
    if not Rect2(.081,.112,.838,.776).has_point(uv):return 0
    var v:=maxf(card.size.y,maxf(card.size.z,card.size.x))
    var distance:=p.distance_to(camera.position)
    if distance<v*.439 or distance>maxf(5.8*v,6.5):return 0
    for i in range(1,10):
        var sample:=p.lerp(camera.position,float(i)/9.)
        if terrain.elevation(sample)>=sample.y or (card.water and sample.y<card.point.y-.01):return 0
    return card.id
