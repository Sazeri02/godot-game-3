## A book of seven editable delivery routes. Only data is stored on disk.
## All indices and options are checked before looking up any models. Every edit
## goes back through Course so the map and the real drive use identical roads.
extends RefCounted

const Orders:=preload("res://play/dispatch.gd")
const Course:=preload("res://play/course.gd")
const Depot:=preload("res://play/depot.gd")
const Roadbook:=preload("res://play/roadbook.gd")
const Library:=preload("res://inspection/library.gd")

const SAVE:="user://route-book.json"
const VERSION:=1
const KEY:=7000
const COUNT:=7
const CAP:=18
const HISTORY:=48
const MAX_LENGTH:=24
const WEATHER:=["Daylight","Rain","After dark","Night rain"]
const SIZE:=["Small","Natural","Big"]
const GROUPS:=["Lanes","Bends","Slopes","Bridges","Crossings","Tunnels","Wildlife","Trouble"]
const TRAYS:=[
    [625,626,627,628,629,630,631,667,668,670,671],
    [634,-634,632,-632,633,-633,636,-636,637,-637,640,-640,635,-635],
    [638,-638,639,641,642,643,644,-644,645,647,648,649,-649,1238,1242,1269],
    [650,651,652,653,654,655,656,657,658,659,660,661,1254],
    [694,1216,1217,1219,"chain","posts","gate","tram"],
    [672,673,674,675,676,677,678,679],
    ["flock","goat","stag","gulls","pasture","den","tree","yeti"],
    ["log","bale","apple","donut","rock","dust","snow","fan","jet","cutter","market","crew"]
]
const TITLES:={
    625:"Blacktop",626:"Farm lane",627:"Old cobbles",628:"Deep mud",629:"Snow track",630:"Sand ruts",
    631:"Wooden road",667:"Lay-by",668:"Bus stop",670:"Passing bay",671:"Slip road",
    632:"Right bend",-632:"Left bend",633:"Sharp right",-633:"Sharp left",634:"Sweep right",-634:"Sweep left",
    635:"Hairpin right",-635:"Hairpin left",636:"S bends",-636:"Reverse S",637:"Side step",-637:"Other way",
    638:"Uphill",-638:"Downhill",639:"Hollow",640:"Bank left",-640:"Bank right",641:"Blind crest",
    642:"Washboards",643:"Rumble strip",644:"Cliff climb",-644:"Cliff descent",645:"Cracked edge",
    647:"Expansion gaps",648:"Gutter",649:"Climbing U",-649:"Downhill U",694:"Rail crossing",
    1216:"Drawbridge",1217:"Swing bridge",1219:"Lift bridge",
    "flock":"Flock of sheep","goat":"Goat crossing","stag":"Running stag","gulls":"Seagulls",
    "pasture":"Grazing cows","den":"Bear den","tree":"Giant tree","yeti":"Yeti pass",
    "chain":"Chain gate","posts":"Rising posts","gate":"Boom gate","tram":"Tram",
    "log":"Fallen trunk","bale":"Rolling hay","apple":"Fruit cart","donut":"Rolling donut",
    "rock":"Falling rock","dust":"Dust devil","snow":"Snowball","fan":"Wind machine",
    "jet":"Burst pipe","cutter":"Snowplough","market":"Market stall","crew":"Road crew"
}
const DOUBLE:=["metal","pasture","flock","comms","fan","gulls","log","fair","market","snow","apple","tram","goat","stag","rock"]
const PRESETS:=[
    ["Orchard parade",210,0,[634,"flock",-634,642,650,-632,632],[[0,-1,1008],[0,1,1010],[1,1,1012],[2,-1,1013],[3,1,1016],[4,-1,1015],[5,1,1017],[6,-1,1500]]],
    ["Picnic detour",1021,0,[631,632,657,"log",-632,638,"stag",651],[[0,-1,738],[1,1,922],[2,-1,925],[3,-1,986],[5,1,924],[6,1,923],[7,-1,928]]],
    ["Pier to pier",303,0,[627,634,1217,667,-634,"jet",673,659],[[0,1,868],[1,-1,571],[2,1,961],[3,1,573],[4,-1,968],[5,-1,969],[6,1,565],[7,1,1248]]],
    ["The snow post",263,1,[629,-634,676,634,"snow",1254,641,655],[[0,-1,866],[1,-1,978],[2,1,851],[3,1,854],[4,-1,1466],[5,1,844],[6,-1,1253],[7,1,758]]],
    ["Spare parts",314,0,[630,-632,675,632,"fan",658,647,634],[[0,-1,1226],[1,1,1494],[2,-1,1225],[3,1,999],[4,-1,97],[5,1,1232],[6,-1,1493],[7,1,180]]],
    ["Midnight fair",266,2,[668,"tram",632,677,-632,694,"donut",627],[[0,1,1255],[1,-1,1256],[2,-1,1257],[3,1,1258],[4,-1,929],[5,1,889],[6,1,1260],[7,-1,1015]]],
    ["The long way up",346,3,[638,-634,678,634,1219,"posts",641,-638],[[0,-1,181],[1,-1,183],[2,1,182],[3,-1,184],[4,-1,1264],[5,1,186],[6,1,1498],[7,1,1499]]]
]
var db:Library
var board:Orders
var depot:Depot
var source:String
var entries:Array=[]
var times:Array=[]
var scores:Array=[]
var slot:=0
var sheet:Dictionary
var scroll:=0
var cursor:=0
var side:=1
var tray:=1
var tab:=0
var message:=""
var blocked:=""
var before:Array=[]
var after:Array=[]
var job:Dictionary
var pack:Dictionary
var road:Course
var dirty:=false
var active:=false
var changed_best:=false
var stamps:=0

func _init(library:Library,orders:Orders,fits:Depot,path:=SAVE)->void:
    db=library
    board=orders
    depot=fits
    source=path
    for n in COUNT:
        entries.append(sample(n))
        scores.append(0)
        times.append(.0)
    if source and not _read(source):
        if _read(source+".previous"):
            message="Restored your earlier routes."
        elif FileAccess.file_exists(source):
            message="Unreadable route book. Showing the original layouts."
    open(slot)

static func sample(i:int)->Dictionary:
    var sample_data:Array=PRESETS[i]
    var decorations:=[]
    for item:Array in sample_data[4]:
        decorations.append(item+[1,0,0])
    return {"title":sample_data[0],"cargo":sample_data[1],"zone":i,"weather":sample_data[2],
        "road":sample_data[3].duplicate(),"items":decorations}

## JSON treats whole numbers as floats, so explicitly reject decimals before
## converting. Do not accept arbitrary IDs as paths or named resources.
static func _whole(v,low:int,high:int)->bool:
    return (v is float or v is int) and is_finite(v) and v>=low and v<=high and v==int(v)

static func _title(value:String)->String:
    var output:=""
    for i in value.length():
        if value.unicode_at(i)>=32 and value.unicode_at(i)!=127:
            output+=value[i]
    return output.strip_edges().left(MAX_LENGTH)

static func allowed(v)->bool:
    if v is String or _whole(v,-1500,1500):
        var key=v if v is String else int(v)
        for row:Array in TRAYS:
            if key in row:return true
    return false

func sanitize(input)->Dictionary:
    if not input is Dictionary or not input.get("title") is String:return {}
    if not _whole(input.get("zone"),0,6) or not _whole(input.get("weather"),0,3):return {}
    if not _whole(input.get("cargo"),210,1027) or not board.all.has(1000+int(input.cargo)):return {}
    if not input.get("road") is Array or input.road.size()<1 or input.road.size()>CAP:return {}
    if not input.get("items") is Array or input.items.size()>input.road.size()*2:return {}
    var road_data:=[]
    for token in input.road:
        if not allowed(token):return {}
        road_data.append(token if token is String else int(token))
    var items:=[]
    for data in input.items:
        if not data is Array or data.size()!=6:return {}
        if not _whole(data[0],0,road_data.size()-1) or not _whole(data[1],-1,1) or data[1]==0:return {}
        if not _whole(data[2],1,1500) or not _whole(data[3],0,2) or not _whole(data[4],-12,12) or not _whole(data[5],0,2):return {}
        for other:Array in items:
            if other[0]==data[0] and other[1]==data[1]:return {}
        items.append([int(data[0]),int(data[1]),int(data[2]),int(data[3]),int(data[4]),int(data[5])])
    var title:=_title(input.title)
    if title.is_empty():return {}
    return {"title":title,"cargo":int(input.cargo),"zone":int(input.zone),"weather":int(input.weather),
        "road":road_data,"items":items}

func _read(file:String)->bool:
    if not FileAccess.file_exists(file):return false
    var stream:=FileAccess.open(file,FileAccess.READ)
    if not stream or stream.get_length()>180000:return false
    var data=JSON.parse_string(stream.get_as_text())
    stream.close()
    if not data is Dictionary or data.get("version")!=VERSION or not _whole(data.get("slot"),0,COUNT-1):return false
    for k in ["routes","best","horns"]:
        if not data.get(k) is Array or data[k].size()!=COUNT:return false
    var roads:=[]
    for i in COUNT:
        var map:=sanitize(data.routes[i])
        if not map or not _whole(data.horns[i],0,map.items.size()):return false
        var t=data.best[i]
        if not (t is float or t is int) or not is_finite(t) or t<0. or t>1e7:return false
        roads.append(map)
    entries=roads
    for i in COUNT:
        times[i]=float(data.best[i])
        scores[i]=int(data.horns[i])
    slot=int(data.slot)
    return true

func save()->bool:
    dirty=true
    if source.is_empty():
        dirty=false
        return true
    var tmp:=source+".new"
    var out:=FileAccess.open(tmp,FileAccess.WRITE)
    if not out:return false
    var text:=JSON.stringify({"version":VERSION,"slot":slot,"routes":entries,"best":times,"horns":scores})
    out.store_string(text)
    out.flush()
    var ok:=out.get_error()==OK
    out.close()
    if not ok or FileAccess.get_file_as_string(tmp)!=text:return false
    var backup:=source+".previous"
    var prior:=FileAccess.file_exists(source)
    if prior:
        if FileAccess.file_exists(backup) and DirAccess.remove_absolute(backup)!=OK:return false
        if DirAccess.rename_absolute(source,backup)!=OK:return false
    if DirAccess.rename_absolute(tmp,source)!=OK:
        if prior:DirAccess.rename_absolute(backup,source)
        return false
    dirty=false
    return true

func open(n:int)->void:
    slot=posmod(n,COUNT)
    sheet=entries[slot]
    cursor=0
    side=1
    tray=1
    tab=0
    scroll=0
    before.clear()
    after.clear()
    blocked=""
    active=true

func label(token)->String:
    if TITLES.has(token):return TITLES[token]
    return board.label(absi(token)) if token is int else str(token).capitalize()

func prop(section:int,sign_x:int)->Array:
    for p:Array in sheet.items:
        if p[0]==section and p[1]==sign_x:return p
    return []

func current()->Array:
    return prop(cursor,side)

func cargo_label()->String:
    return board.label(sheet.cargo)

func choose(n:int)->void:
    cursor=clampi(n,0,sheet.road.size()-1)
    if current().is_empty() and not prop(cursor,-side).is_empty():side=-side

func _remember()->Array:
    return [sheet.duplicate(true),cursor,side,times[slot],scores[slot]]

func _history(undo:bool)->bool:
    var from:=before if undo else after
    if from.is_empty():return false
    var to:=after if undo else before
    to.append(_remember())
    var old:Array=from.pop_back()
    sheet=old[0]
    entries[slot]=sheet
    cursor=old[1]
    side=old[2]
    times[slot]=old[3]
    scores[slot]=old[4]
    return true

## Apply an action atomically. Restore the record holders on undo as well.
func edit(action:String,value=null)->bool:
    if action in ["undo","redo"]:return _history(action=="undo")
    var old:=_remember()
    var row:=current()
    var road_data:Array=sheet.road
    match action:
        "add","replace":
            if not allowed(value):return false
            if action=="add":
                if road_data.size()>=CAP:return false
                cursor+=1
                for p:Array in sheet.items:
                    if p[0]>=cursor:p[0]+=1
                road_data.insert(cursor,value)
            else:road_data[cursor]=value
        "remove":
            if road_data.size()<=1:return false
            road_data.remove_at(cursor)
            for i in range(sheet.items.size()-1,-1,-1):
                var p:Array=sheet.items[i]
                if p[0]==cursor:sheet.items.remove_at(i)
                elif p[0]>cursor:p[0]-=1
            choose(cursor)
        "move":
            if value not in [-1,1] or cursor+value<0 or cursor+value>=road_data.size():return false
            var other:=cursor+int(value)
            var part=road_data[cursor]
            road_data[cursor]=road_data[other]
            road_data[other]=part
            for obj:Array in sheet.items:
                if obj[0]==cursor:obj[0]=other
                elif obj[0]==other:obj[0]=cursor
            cursor=other
        "place":
            if not _whole(value,1,1500):return false
            if row:row[2]=int(value)
            else:sheet.items.append([cursor,side,int(value),1,0,0])
        "size","rotate","setback":
            if row.is_empty() or value not in [-1,1]:return false
            if action=="size":row[3]=posmod(row[3]+value,3)
            if action=="rotate":row[4]=posmod(row[4]+value+12,24)-12
            if action=="setback":row[5]=posmod(row[5]+value,3)
        "clear":
            if row.is_empty():return false
            sheet.items.erase(row)
        "name":
            if not value is String or not _title(value):return false
            sheet.title=_title(value)
        "zone","weather":
            if value not in [-1,1]:return false
            sheet[action]=posmod(sheet[action]+value,COUNT if action=="zone" else 4)
        "cargo":
            if not _whole(value,210,1027) or not board.all.has(1000+int(value)):return false
            sheet.cargo=int(value)
        "reset","blank":
            sheet=sample(slot)
            if action=="blank":
                sheet.title="Route %d"%(slot+1)
                sheet.road=[Roadbook.BASE[sheet.zone]]
                sheet.items=[]
            cursor=0
            side=1
        _:return false
    if old[0]==sheet:return false
    if action!="name":
        times[slot]=.0
        scores[slot]=0
    entries[slot]=sheet
    before.append(old)
    if before.size()>HISTORY:before.pop_front()
    after.clear()
    return true

## Four lengths of lead-in leave room for the depot. Each tool adds a
## straight verge followed by the chosen road. This leaves somewhere dry and
## level to put scenery even next to a drawbridge or a steep hill.
static func sequence(data:Dictionary)->Dictionary:
    var b:=int(Roadbook.BASE[data.zone])
    var seq:=[b,b,b,b]
    var loc:=[]
    var index:=seq.size()
    for token in data.road:
        loc.append(index)
        seq.append(b)
        seq.append(token)
        index+=1+(2 if token is String and (token in DOUBLE or token in Course.LANES) else 1)
    seq.append_array([b,b,b,b,b,b,b])
    return {"sequence":seq,"sites":loc,"places":[]}

func layout(saved:Dictionary)->void:
    var cargo:int=sheet.cargo
    var district:int=sheet.zone
    job=board.all[cargo+1000].duplicate(true)
    job.key=KEY+slot
    job.zone=district
    job.seed=3869+slot*731+district*2729
    job.title=sheet.title
    job.rain=bool(sheet.weather&1)
    job.night=bool(sheet.weather&2)
    job.frost=district==3
    job.song=&"iron" if cargo==314 else (&"lanterns" if job.night else Orders.SONGS[district])
    job.pay=0
    job.custom=sequence(sheet)
    job.custom.record=float(times[slot])
    job.custom.previous=int(scores[slot])
    job.custom.id=slot
    pack=depot.resolve(job,saved)
    road=Course.new(db,job,pack)
    blocked=_conflict()
    var placed:Array=job.custom.places
    var id:=0
    for option:Array in sheet.items:
        var index:=int(option[0])
        var s:=site(index)
        var item:=position_for(option,road,s)
        item.number=id
        id+=1
        placed.append(item)
    stamps=road.stamps.size()
    if not blocked:blocked=_layout_warning(placed)

func site(i:int)->float:
    return float(road.stretches[job.custom.sites[i]].x)

func part_id(i:int)->int:
    return road.ids[job.custom.sites[i]+1]

func replacement(i:int)->String:
    var token=sheet.road[i]
    if token is int and absi(token)!=part_id(i):
        return "Fitted for the truck    •    "+board.label(part_id(i))
    return ""

func _conflict()->String:
    if road.joins>.012:return "Road seam. Try another piece."
    # Spatial hash of the centreline with a short local arc excluded. Reject
    # crossings even at different heights. Terrain has one height per vertex.
    var buckets:={}
    var radius:=11.6*road.span
    for j in ceili(road.total/2.1)+1:
        var s:=minf(j*2.1,road.total)
        var p:=road.at(s)
        var pos:=Vector2(p.x,p.z)
        var key:=Vector2i((pos/radius).floor())
        for a in range(-1,2):
            for b in range(-1,2):
                var near=key+Vector2i(a,b)
                if not buckets.has(near):continue
                for sample_point:Vector3 in buckets[near]:
                    if s-sample_point.z<radius*1.7:continue
                    if pos.distance_squared_to(Vector2(sample_point.x,sample_point.y))<radius*radius:
                        return "Roads cross. Change a bend near %d m."%roundi(s-road.start)
        if not buckets.has(key):buckets[key]=[]
        buckets[key].append(Vector3(pos.x,pos.y,s))
    return ""

func _layout_warning(placed:Array)->String:
    for i in placed.size():
        var a:Dictionary=placed[i]
        var p:Vector3=a.pivot.origin
        var r:=float(a.radius)
        for j in i:
            var earlier:Dictionary=placed[j]
            var offset:Vector3=p-earlier.pivot.origin
            if Vector2(offset.x,offset.z).length()<r+earlier.radius+.15:
                return "Scenery overlaps. Move item %d."%(a.index+1)
        # Check the verge against non-local stretches, including the approach
        # to a tight bend. Never let a large model cover a second lane.
        for point:Vector3 in road.knots_for_map():
            var d:=Vector2(point.x-p.x,point.z-p.z)
            if d.length_squared()<pow(r+road.span*3.18,2):
                return "Scenery on the road. Move item %d."%(a.index+1)
    return ""

static func position_for(data:Array,r:Course,s:float)->Dictionary:
    var side_x:=int(data[1])
    var id:=int(data[2])
    var dimensions:=Library.vector(r.db.assets[id].size)
    var width:=maxf(.001,Vector2(dimensions.x,dimensions.z).length())
    var high:=maxf(.001,dimensions.y)
    # Tiny parts read as display models. Buildings fit on a scenic platform.
    var natural:=minf(clampf(1.,1.62/maxf(width,high),5.0/width),6.7/high)
    var zoom:float=[.69,1.,1.46][data[3]]
    var uniform:=natural*zoom
    var radius:=maxf(.72,width*.5*uniform)
    var offset:float=side_x*(r.span*3.57+radius+1.37+int(data[5])*1.69)
    var origin:=r.at(s,offset)
    origin.y=r.at(s).y-.096
    var face:=r.at(s)-origin
    face.y=.0
    var basis:=Basis.looking_at(-face.normalized())*Basis(Vector3.UP,float(data[4])*PI/12.)
    var ref:=Transform3D(basis.scaled(Vector3.ONE*uniform),origin)
    return {"index":int(data[0]),"side":side_x,"id":id,"s":s,"radius":radius,"pivot":ref,
        "height":high*uniform,"offset":offset,"position":origin,"number":0}

func record(seconds:float,hits:int)->bool:
    if seconds<=.0 or not is_finite(seconds) or hits<0 or hits>sheet.items.size():return false
    changed_best=times[slot]==.0 or seconds<times[slot]
    if changed_best:times[slot]=seconds
    scores[slot]=maxi(scores[slot],hits)
    return save()
