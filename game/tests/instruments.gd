## Render static instrument artwork for res://ui/gauges.gd.
## godot --path game -s res://tests/instruments.gd
extends SceneTree
const Faces:=preload("res://tests/faces.gd")

func _initialize() -> void:
    call_deferred("run")

func run() -> void:
    if DisplayServer.get_name()=="headless":
        push_error("Run this with a renderer to generate instruments.png")
        quit(1)
        return
    var atlas:=SubViewport.new()
    atlas.disable_3d=true
    atlas.transparent_bg=true
    atlas.size=Vector2i(586,320)*3
    atlas.render_target_update_mode=SubViewport.UPDATE_ONCE
    root.add_child(atlas)
    var page:=Faces.new()
    atlas.add_child(page)
    page.setup(atlas)
    await RenderingServer.frame_post_draw
    var pic:=atlas.get_texture().get_image()
    if pic.is_invisible():
        quit(1)
        return
    # Transparent viewport colours are premultiplied. Store straight alpha.
    var pix:=pic.get_data()
    for k in range(0,pix.size(),4):
        var alpha:=pix[k+3]
        if alpha==0 or alpha==255:continue
        for c in 3:
            pix[k+c]=mini(255,roundi(float(pix[k+c])*255./alpha))
    pic.set_data(pic.get_width(),pic.get_height(),false,Image.FORMAT_RGBA8,pix)
    pic.fix_alpha_edges()
    var code:=pic.save_png("res://lettering/instruments.png")
    print("Instruments ",pic.get_size()," ",error_string(code))
    quit(code)
