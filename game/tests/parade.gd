## Install every model on the shoulder of a delivery and cue its motion.
## This uses the workshop's runtime placement code. No gallery is opened.
extends "res://tests/route_book.gd"
const Parade:=preload("res://play/parade.gd")
const Journey:=preload("res://play/journey.gd")
const Profile:=preload("res://play/profile.gd")
var touched:={}
var actions:=0

func _init()->void:
    call_deferred("run")

func run()->void:
    library=Library.new()
    depot=Depot.new(library)
    board=Orders.new(library,depot)
    var book:=Book.new(library,board,depot,"")
    var args:=OS.get_cmdline_user_args()
    var first:=1 if args.size()<2 else maxi(1,int(args[1]))
    var stop:=1501 if args.size()<3 else mini(1501,int(args[2])+1)
    if "models" in args:
        await inventory_parade(book,first,stop)
        verify(touched.size()==stop-first,"coverage")
        if stop-first==1500:verify(actions>=990,"actions")
    else:await test_routes(book)
    print("Parade ",total," checks, ",touched.size()," roadside models, ",actions," actions, ",errors," errors.")
    quit(1 if errors else 0)

func inventory_parade(book:Book,first:int,stop:int)->void:
    book.open(0)
    book.edit("blank")
    for i in Book.CAP-1:book.edit("add",625)
    for start in range(first,stop,Book.CAP*2):
        book.sheet.items.clear()
        for id in range(start,mini(start+Book.CAP*2,stop)):
            var i:=id-start
            var row:=[i>>1,1 if i%2 else -1,id,1,0,0]
            book.sheet.items.append(row)
        book.layout(Depot.Factory)
        verify(book.blocked.is_empty(),"roadside safety")
        var display:=Parade.new()
        root.add_child(display)
        verify(display.install(book.road,2),"display")
        for i in book.sheet.road.size():
            var s:=book.site(i)
            var model:=display.next(s-5.)
            if not model:continue
            var points:=display.salute(s-5.,.15)
            verify(points.size()>=1 and points.size()<=2,"cue count")
            verify(not display.salute(s-5.,.15),"repeat")
        for piece:Dictionary in display.stands:
            var id:=int(piece.id)
            verify(piece.lit and piece.node.id==id and is_instance_valid(piece.node.model),"id "+str(id))
            if piece.node.action_label():
                actions+=1
                verify(piece.node._runs==1,"did not cue "+str(id))
            verify(piece.reach<piece.radius+.61,"motion limit "+str(id))
            verify(piece.node.global_transform.is_finite() and piece.node.scale.x>.0,"pose")
            touched[id]=true
        for t in [.21,.42,.83,1.1,1.68,2.38,3.4,4.81,7.96]:
            display.tick(0.,t,true)
            for piece:Dictionary in display.stands:
                verify(piece.node.model.global_transform.is_finite(),"motion "+str(piece.id))
        verify(display.hits==book.sheet.items.size(),"tally")
        display.free()
        library.trim()
        if start%144==1:print(touched.size()," models placed")
        await process_frame

func test_routes(book:Book)->void:
    var profile:=Profile.new(depot,"")
    var old_coins:=profile.coins
    for n in Book.COUNT:
        book.open(n)
        book.layout(profile.build)
        var trip:=Journey.new()
        root.add_child(trip)
        trip.ticket(profile,book.job,book.pack)
        for stage in 5:
            verify(trip.prepare(),"prepare "+str(stage))
        verify(trip.parade.stands.size()==book.sheet.items.size(),"placement")
        for item:Dictionary in trip.parade.stands:
            var ground:=trip.earth.elevation(item.origin)
            verify(absf(ground-item.origin.y)<.13,"tilted ground "+str(n)+" %d  %.3f"%[item.id,ground-item.origin.y])
        trip.skip()
        var sim:=trip.d
        var pilot:=Pilot.new()
        for i in 12000:
            if i%5==0:pilot.read(sim)
            var next:=trip.parade.next(sim.s)
            var signal_now:bool=not next.is_empty() and next.s-sim.s<18.
            trip.advance(1./60.,pilot.gas,pilot.brake,pilot.steer,
                    pilot.grip or (signal_now and trip.parade.quiet),
                    pilot.horn or (signal_now and not trip.parade.quiet))
            if i%9==0:trip.present(.15)
            if trip.phase!=Journey.DRIVING:break
        verify(trip.phase==Journey.PARK,"route "+str(n))
        verify(trip.parade.hits==book.sheet.items.size(),"horns "+str(n))
        verify(old_coins==profile.coins and not profile.scores and not profile.pace,"profile isolation")
        if trip.phase==Journey.PARK:
            trip.skip()
            trip.skip()
            verify(trip.phase==Journey.PAID and trip.earnings.cash==0,"receipt")
            verify(book.record(trip.d.time,trip.parade.hits),"record")
        print(book.job.title,"  ",trip.parade.hits," salutes, ",roundi(trip.d.time)," seconds.")
        trip.free()
        library.trim()
        await process_frame
