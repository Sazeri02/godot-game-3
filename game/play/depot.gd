## One source of truth for the parts bench, the job board and the driving scene.
## IDs are permanent catalog IDs. A zero part means the factory component.
extends RefCounted

const Library := preload("res://inspection/library.gd")
const Workshop := preload("res://inspection/workshop.gd")
const Loadout := preload("res://inspection/loadout.gd")
const Orders := preload("res://play/dispatch.gd")
const Factory := {"truck":1, "bed":68, "engine":58, "tire":25, "rim":0, "plaque":0, "top":0, "charm":0, "spring":45, "strap":114, "assist":0, "trailer":0, "paint":0}
const TYPES := ["rim","spring","assist","strap","trailer","plaque","top","charm"]
const NAMES := {"rim":"Tyres","spring":"Springs","assist":"Tools","strap":"Tie-downs","plaque":"Hood","top":"Roof","charm":"Cab","bed":"Deck","engine":"Engine","tire":"Tyres","trailer":"Trailer","paint":"Paint"}
const PARTS := {
    "spring":[45,46,47,48,51,55,56], "strap":[114,117,122,120], "assist":[0,106,108,115,160,179],
    "top":[0,173,174,175,178,197,198,201,202,203,205,206,208,209],
    "plaque":[0,162,163,164,165,166,169,172,195,196,199,200,204,207],
    "charm":[0,1370,1371,1372,1373,1374,1375,1376,1377,1378,1379],
    "tire":[25,26,27,28,30,32,38,40], "engine":[57,58,59,60,61,62,63,64,65,66],
    "bed":[67,68,69,70,71,72,73,74,75,76,77,78,79,80,81],
    "trailer":[0,82,83,84,85,86,87,88,89,91,92,93,94,95,944]
}
const PRICE := {45:0,46:160,47:260,48:320,51:430,55:500,56:840,
    114:0,117:150,122:240,120:480,106:125,108:340,115:165,160:280,179:80}
const HINTS := {
    45:"A comfortable stock ride.",46:"Less roll, firmer landings.",47:"Softens ruts and rough road.",
    48:"Quicker settling after a bump.",51:"Cushions jumps and softens noise.",
    55:"Room for bigger drops and rough trails.",56:"Active levelling resists sideways sway.",
    114:"A strong strap with a little give.",117:"Absorbs shocks but stretches on bends.",
    122:"Settles a rolling load faster.",120:"Tighter hold, fewer damaged goods.",
    106:"One free roadside recovery.",108:"Two free roadside recoveries.",
    115:"Faster recovery of your steadying grip.",160:"More stability, slower starts.",
    179:"Shows the road behind when reversing.",
    25:"Good on dry roads.",26:"Quiet running for sensitive loads.",27:"Extra grip on snow.",
    28:"Fast steering on dirt.",30:"Quick starts on tarmac.",31:"Soft going in sand.",
    32:"Fast on smooth roads. Slippery when wet.",35:"Gentle turns on rough ground.",
    38:"Reduces damage on ruts.",39:"More grip in mud.",40:"Higher top speed.",
    41:"Keeps its grip in mud.",42:"Stays planted in snow.",43:"Stable on uneven ground.",
    57:"Lightweight, gentle starts.",58:"Balanced power.",59:"Pulls hard uphill.",
    60:"Fastest at full throttle.",61:"Smooth, quiet acceleration.",62:"Rapid starts.",
    63:"Silent at rest. Strong braking.",64:"Electric drive with a long reach.",
    65:"Heavy, steady and slow.",66:"Quickest off the line.",
    73:"Built to display upright panes.",76:"Fixed fuel vessel. For practice runs.",
    80:"Wheel guides for exhibition builds.",86:"The horse float carries six kinds of animal.",
    87:"Supports the hull of the fishing boat.",944:"Two cradle points for farm produce."
}
const SPEEDS := [0.,17.4,17.9,16.2,16.1,16.5,16.6,16.,12.,15.,13.,12.8,14.8,14.1,15.4,15.8,14.7,21.2,17.8,14.4,10.,14.5,14.8,13.5,20.]
var db: Library
var loads := Loadout.new()
var shop: Workshop

func _init(library: Library) -> void:
    db = library
    shop = Workshop.new(db)

func name_of(id: int) -> String:
    if id == 140: return "Workshop Special"
    if id == 0: return "Factory fit"
    return str(db.assets[id].name).capitalize() if db.assets.has(id) else "Unknown"

func categories(truck: int) -> Array:
    if truck == 140:
        return ["tire","spring","engine","bed","assist","strap"]
    var result := ["spring","assist","strap"]
    if str(truck) in shop.fit.swaps:
        result.push_front("rim")
    if truck == 1:
        result.append_array(["trailer","plaque","top","charm"])
    return result

func choices(truck: int, slot: String) -> Array:
    if slot == "rim":
        var rims := [0]
        for id in shop.fit.swaps.get(str(truck),{}):
            rims.append(int(id))
        return rims
    return PARTS.get(slot,[])

func price(id: int) -> int:
    if id == 0 or id in [1,25,45,58,68,114]: return 0
    if id >= 1325: return 0
    if id in PRICE: return PRICE[id]
    if id in Orders.STOCK:
        return 340 + (id%6) * 65 if id != 140 else 430
    if id < 45: return 110 + id%5 * 35
    if id < 67: return 185 + id%7 * 40
    if id < 82: return 125 + id%5 * 25
    if id < 96 or id == 944: return 195 + id%6 * 35
    return 60 + id%5 * 20

func suggest(cargo: int) -> int:
    if cargo in Orders.LIVESTOCK or cargo in [1021,325]: return 1
    if cargo == 1150: return 10
    if cargo in [230,337]: return 6
    if cargo == 277: return 12
    for id in [1,3,4,6,12,22,23,13]:
        if can_load(id,cargo):
            return id
    return 0

func can_load(carrier: int, cargo: int) -> bool:
    if cargo == 0: return true
    if not db.assets.has(cargo): return false
    if cargo == 1021: return carrier == 1
    if cargo in Orders.LIVESTOCK: return carrier == 86
    if cargo == 1150: return carrier == 10
    if carrier == 20: return db.assets[cargo].get("fork_shoes",false)
    if carrier == 11: return cargo in [288,317,343,345,354]
    if carrier == 8 or carrier == 944: return cargo in range(261,270)
    if carrier == 13: return not loads.lookup(90,cargo).is_empty()
    if str(carrier) in db.assets[cargo].get("transport",{}): return true
    return not loads.lookup(carrier,cargo).is_empty()

## Keep the saved build intact when the selected job needs a loaner or trailer.
func resolve(job: Dictionary, current: Dictionary, force_loan := false) -> Dictionary:
    var wanted := int(job.cargo)
    var cab := int(current.truck)
    var bed := int(current.bed) if cab == 140 else cab
    var trailer := int(current.trailer) if cab == 1 else 0
    if job.get("event","") in ["hook","tow","forks","grain"] and cab != int(job.vehicle):
        force_loan = true
    if job.get("event","") == "glass" and cab != 140:
        force_loan = true
    if cab == 1 and wanted in Orders.TRAILERS:
        trailer = Orders.TRAILERS[wanted]
    if trailer != 0 and not can_load(trailer,wanted):
        trailer = 0
    var carrier := trailer if trailer else bed
    var fit := can_load(carrier,wanted)
    var loan := force_loan or not fit
    if loan:
        cab = int(job.vehicle)
        trailer = int(job.get("trailer",0))
        carrier = trailer if trailer else (68 if cab == 140 else cab)
        if not can_load(carrier, wanted):
            cab = suggest(wanted)
            carrier = cab
            trailer = 0
    if cab == 8: trailer = 944
    if cab == 13: trailer = 90
    var settings: Dictionary = current.duplicate()
    settings.truck = cab
    settings.trailer = trailer
    settings.carrier = trailer if trailer else carrier
    settings.loan = loan
    if cab == 140:
        settings.bed = carrier
    if cab != 1:
        settings.plaque = 0
        settings.top = 0
        settings.charm = 0
    if trailer or not shop.can_swap(cab, int(settings.rim)):
        settings.rim = 0
    if cab != int(current.truck): settings.paint = 0
    return settings

func tune(job: Dictionary, setup: Dictionary) -> Dictionary:
    var car := int(setup.truck)
    var wheel := int(setup.tire) if car == 140 else int(setup.rim)
    var motor := int(setup.engine) if car == 140 else 0
    var spring := int(setup.spring)
    var strap := int(setup.strap)
    var assist := int(setup.assist)
    var tow := int(setup.get("trailer",0))
    var cart: Dictionary = db.assets[car]
    var measure := Vector3.ZERO if job.cargo == 0 else Library.vector(db.assets[job.cargo].size)
    var width := maxf(float(cart.size[0]),float(db.assets[tow].size[0]) if tow else 0)
    var tall := maxf(0.,measure.y - 1.)
    var vmax := float(SPEEDS[car]) if car < 25 else float([15.6,17.4,16.3,22.4,16.3,18.9,17.8,19.4,14.8,21.6][motor-57])
    var stability := {46:1.21,47:1.05,48:1.11,51:1.11,55:1.12,56:1.42}.get(spring,1.) as float
    var cushion := {46:1.07,47:.74,48:.9,51:.68,55:.54,56:.72}.get(spring,1.) as float
    stability *= {117:.98,122:1.1,120:1.21}.get(strap,1.)
    if assist == 160: stability *= 1.21
    if wheel == 38 or strap == 117: cushion *= .82
    if car in [7,16,17,24]: cushion *= .6
    if car == 20: vmax *= .91
    if tow and tow != 90: vmax *= .94
    if wheel in [32,40]: vmax *= 1.11
    var acceleration := (5.9 if car in [2,3,7,17,18,21,24] or motor in [60,62,63,66] or wheel == 30 else 4.7)
    if car in [8,10,11,12,13,14,19,20,22,23] or motor == 65: acceleration = 3.93
    if assist == 160: acceleration *= .85
    var capacity := maxf(.7, width / 2.4)
    var balance := clampf(stability * capacity / (capacity + .114*tall),.74,1.75)
    var grip := 1.0
    if job.zone == 3 and (wheel in [27,42] or car == 16): grip = 1.5
    if job.zone == 4 and (wheel in [28,31,41] or car == 17): grip = 1.27
    if job.zone in [0,1] and (wheel in [28,39,41] or car in [4,7,8,12]): grip = 1.2
    if wheel == 32 and job.rain: grip = .76
    return {"speed":vmax, "accel":acceleration,"brakes":8.7 if motor == 63 else 7.44,
        "width":width,"height":maxf(float(cart.size[1]),measure.y+1.1),"long":float(cart.size[2]),
        "balance":balance,"cushion":cushion,"grip":grip,"recoveries":2 if assist == 108 else int(assist == 106),
        "damping":1.22 if spring == 48 or strap == 122 else 1.,
        "quiet":.74 if wheel == 26 or motor in [61,63,64] or spring == 51 or car in [18,24] else 1.,
        "torque":.78 if motor == 59 or car in [8,12,13,23] else 1.,
        "rewind":1.35 if assist == 115 else 1., "articulated":tow != 0 or car == 10,
        "heavy":tow == 90 or width >= 3.5, "cold":.58 if car == 14 else 1.}
