## In-engine regression plates for the live UI. Run with -- --qa prefix ...
extends SceneTree
const Game:=preload("res://play/game.gd")
var game:Game
var args:PackedStringArray
var prefix:=""
var shots:=0
var errors:=0

func _initialize() -> void:
    call_deferred("run")

func run() -> void:
    args=OS.get_cmdline_user_args()
    if not "--qa" in args:
        quit(2)
        return
    game=Game.new()
    root.add_child(game)
    if args.size()>1:prefix=args[1]
    var deadline:=120
    while game.view=="splash" and deadline>0:
        deadline-=1
        await process_frame
    await capture("title")
    game.home()
    await capture("home")
    game.jobs()
    await capture("board")
    game.activate_order(0,"jobs")
    await capture("ticket")
    game.popup("settings","back")
    await capture("settings")
    game.settings_tab=3
    await capture("keys")
    game.pop()
    game.popup("help","back")
    await capture("help")
    game.lesson=1
    await capture("lesson")
    game.pop()
    game.popup("credits","back")
    await capture("credits")
    game.pop()
    game.command("back")
    game.command("freight")
    await capture("freight")
    game.command("filter+1")
    await capture("four")
    game.command("job.2021")
    await capture("bear")
    game.home()
    game.command("fleet")
    await capture("fleet")
    game.command("shop")
    game.barn.power=1.
    game.command("preview.48")
    await capture("spring")
    game.command("part.paint")
    game.command("preview.3")
    await capture("paint")
    game.command("part.plaque")
    game.command("preview.165")
    await capture("blade")
    game.command("part.trailer")
    game.command("preview.86")
    game.barn.power=0.
    await capture("trailer")
    game.command("part.charm")
    game.command("preview.1370")
    await capture("charm")
    game.home()
    game.command("shelf")
    await capture("shelf")
    game.command("collection")
    await capture("catalog")
    game.command("show.1021")
    await capture("bear_studio")
    game.command("show.1277")
    await capture("site_studio")
    game.command("back")
    game.command("back")
    game.command("settings")
    game.command("tab.1")
    await capture("sound")
    game.command("tab.2")
    await capture("display")
    game.command("tab.3")
    game.command("bind.gas")
    await capture("assign")
    game.command("cancel")
    game.command("credits")
    game.command("licenses")
    await capture("license")
    game.command("back")
    game.command("back")
    game.command("quit")
    await capture("confirm")
    game.command("back")
    game.command("apply")
    print("Screens ",shots," / issues ",errors,". Index ",game.licenses.size()," pages.")
    game.mix.stop_all()
    game.free()
    await process_frame
    await process_frame
    quit(1 if errors else 0)

func capture(tag:String) -> void:
    if args.size()>2 and not tag in args:return
    if game.barn:game.barn.snap=true
    if game.barn:
        game.barn.arrival=1.2
        game.barn.service.age=1.2
    game.ui.veil=.0
    game.ui.age=1.2
    game._process(.016)
    if DisplayServer.get_name()!="headless":
        await RenderingServer.frame_post_draw
        var img:=root.get_texture().get_image()
        if prefix and img.save_png(prefix+"-"+tag+".png")!=OK:errors+=1
    else:
        await process_frame
    shots+=1
    print("Plate ",tag,": ",game.ui.buttons.size()," targets. ",game.view)
