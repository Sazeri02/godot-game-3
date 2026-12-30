## File validation, shape safety, edit history, cargo, road and model coverage.
extends SceneTree
const Book:=preload("res://play/route_book.gd")
const Library:=preload("res://play/assets.gd")
const Pilot:=preload("res://tests/pilot.gd")
const Drive:=preload("res://play/drive.gd")
const Encounter:=preload("res://play/encounters.gd")
const Depot:=Book.Depot
const Orders:=Book.Orders
var total:=0
var errors:=0
var library:Library
var depot:Depot
var board:Orders

func verify(ok:bool,label:String)->void:
    total+=1
    if not ok:
        if errors<25:push_error(label)
        errors+=1

func pilot_route(book:Book,assist:int=1)->bool:
    var sim:=Drive.new(book.road,depot.tune(book.job,book.pack),assist)
    var pilot:=Pilot.new()
    for i in 12000:
        if i%5==0:pilot.read(sim)
        sim.tick(1./60.,pilot.gas,pilot.brake,pilot.steer,pilot.grip,pilot.horn)
        if sim.state in [Drive.ARRIVED,Drive.FAILED]:break
    if sim.state!=Drive.ARRIVED:
        print("Drive failure ",book.slot," ",sim.load_state.broken," at ",sim.s," / ",book.road.finish," ",book.road.road(sim.s).id)
    return sim.state==Drive.ARRIVED

func presets(book:Book)->void:
    for n in Book.COUNT:
        book.open(n)
        book.layout(Depot.Factory)
        print("Slot ",n+1,"   ",book.job.title,"  ",roundi(book.road.distance)," m   ",book.blocked)
        verify(book.blocked.is_empty(),"Layout %d"%n)
        verify(book.job.key>=7000 and book.job.pay==0,"isolation")
        verify(book.pack.truck>0 and depot.can_load(book.pack.carrier,book.job.cargo),"truck")
        verify(book.road.stamps.size()>=4,"stamps")
        verify(book.sanitize(book.sheet)==book.sheet,"entry")
        verify(pilot_route(book),"pilot "+str(n))
        for item:Dictionary in book.job.custom.places:
            verify(item.pivot.is_finite() and item.height>0. and absf(item.offset)-item.radius>3.4,"placement")

func history(book:Book)->void:
    book.open(0)
    verify(book.record(31.,1),"best")
    var prior:=book.sheet.duplicate(true)
    verify(book.edit("blank"),"blank")
    verify(book.times[0]==0. and book.scores[0]==0,"best reset")
    verify(not book.edit("remove"),"last piece")
    verify(book.edit("undo") and book.sheet==prior,"restore")
    verify(book.times[0]==31. and book.scores[0]==1,"best back")
    verify(book.edit("redo") and book.sheet.items.is_empty(),"redo")
    verify(book.edit("add",632) and book.cursor==1,"add")
    verify(book.edit("place",1206) and book.current()[2]==1206,"insert")
    verify(book.edit("move",-1) and book.current()[2]==1206 and book.cursor==0,"move with item")
    verify(book.edit("size",-1) and book.edit("rotate",1) and book.edit("setback",1),"turn")
    verify(book.edit("name","  Early bird ") and book.sheet.title=="Early bird","rename")
    verify(book.edit("clear") and book.sheet.items.is_empty(),"remove item")
    verify(book.edit("replace",634) and book.sheet.road[0]==634,"replace")
    verify(book.edit("remove") and book.sheet.road.size()==1,"delete")
    verify(book.edit("weather",-1) and book.sheet.weather==3,"weather")
    verify(book.edit("zone",-1) and book.sheet.zone==6,"district")
    for i in Book.CAP-1:verify(book.edit("add",625),"extend")
    verify(not book.edit("add",625) and book.sheet.road.size()==Book.CAP,"maximum")
    book.sheet.road=[633,633,633,633]
    book.layout(Depot.Factory)
    verify(book.blocked!="","intersection")
    verify(book.edit("reset"),"reset")
    verify(book.sheet==prior,"preset restored")

func files()->void:
    var path:="user://routes-check-%d.json"%OS.get_process_id()
    var book:=Book.new(library,board,depot,path)
    book.open(4)
    var origin:=book.sheet.duplicate(true)
    verify(book.save(),"save base")
    verify(book.edit("name","The Writer’s Road") and book.record(55.25,3),"write")
    var next:=Book.new(library,board,depot,path)
    verify(next.sheet==book.sheet and next.slot==4 and next.times[4]==55.25 and next.scores[4]==3,"round trip")
    var file:=FileAccess.open(path,FileAccess.WRITE)
    file.store_string('{"version":1,"routes":[]}')
    file.close()
    next=Book.new(library,board,depot,path)
    verify(next.slot==4 and next.sheet==origin and next.message!="","file recovery")
    for invalid in [null,[],{},"res://main.tscn",false,123,INF]:
        verify(not book.sanitize(invalid),"invalid document")
    for invalid in [["title"," "],["road",[]],["road",[625,null]],["road",["rock",632.1]],["items",[[99,-1,5,1,0,0]]],
            ["items",[[1,1,0,1,0,0]]],["items",[[1,-1,1,1,0,0],[1,-1,3,1,0,0]]],["cargo",1001],["zone",-1],["weather",4]]:
        var data:=origin.duplicate(true)
        data[invalid[0]]=invalid[1]
        verify(not book.sanitize(data),"invalid entry "+str(invalid))
    for suffix in ["",".previous",".new"]:
        if FileAccess.file_exists(path+suffix):DirAccess.remove_absolute(path+suffix)

func inventory(book:Book)->void:
    book.open(0)
    book.edit("blank")
    var count:=0
    for group:Array in Book.TRAYS:
        for token in group:
            book.edit("replace",token)
            book.layout(Depot.Factory)
            verify(book.blocked.is_empty(),book.label(token)+" failure "+book.blocked)
            verify(book.road.joins<.012 and book.road.distance>55. and book.road.stamps.size()>=3,"seams")
            verify(book.job.custom.sites.size()==1 and book.road.at(book.site(0)).is_finite(),"sites")
            var events:=Encounter.new(book.road)
            verify(events.run==book.road,"events")
            count+=1
    book.edit("replace",625)
    for item:Dictionary in board.extra:
        book.edit("cargo",item.cargo)
        book.layout(Depot.Factory)
        verify(book.blocked.is_empty() and depot.can_load(book.pack.carrier,item.cargo),"cargo "+str(item.cargo))
    book.edit("cargo",210)
    book.layout(Depot.Factory)
    for id in range(1,1501):
        var item:=Book.position_for([0,1,id,1,0,0],book.road,book.site(0))
        verify(item.id==id and item.pivot.is_finite() and item.radius<=2.51 and item.height<=6.71,"dimensions "+str(id))
        verify(book.edit("place",id) and book.current()[2]==id,"place "+str(id))
    print(count," road choices, ",board.extra.size()," loads, 1500 roadside selections.")

func _init()->void:
    library=Library.new()
    depot=Depot.new(library)
    board=Orders.new(library,depot)
    var book:=Book.new(library,board,depot,"")
    presets(book)
    history(book)
    files()
    inventory(book)
    print("Route book ",total," checks, ",errors," errors.")
    quit(1 if errors else 0)
