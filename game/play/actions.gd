## Mouse, keyboard and gamepad all feed the same menu commands.
extends "res://play/browse.gd"
var postcard_path:=""
var search_input:LineEdit

func edit_search(enable:bool) -> void:
    typing=enable
    if not enable:
        if search_input:
            search_input.release_focus()
            search_input.hide()
        return
    if not search_input:
        search_input=LineEdit.new()
        search_input.placeholder_text="Search"
        search_input.max_length=36
        search_input.modulate.a=.0
        search_input.mouse_filter=Control.MOUSE_FILTER_IGNORE
        search_input.context_menu_enabled=false
        search_input.text_changed.connect(_search_for)
        search_input.text_submitted.connect(func(_t:String):edit_search(false))
        overlay.add_child(search_input)
    search_input.show()
    if ui.buttons.has("search"):
        var area:Rect2=ui.buttons.search
        search_input.position=area.position*ui.ui_scale
        search_input.size=area.size*ui.ui_scale
    search_input.text=query
    search_input.caret_column=query.length()
    search_input.grab_focus()

func _search_for(word:String) -> void:
    query=word
    refill()

func go_back() -> void:
    if capture_key:
        capture_key=""
        return
    if typing:
        edit_search(false)
        return
    if view in ["splash","packing"]:return
    mix.varied(&"back",-11.)
    match view:
        "garage","opening":confirm("quit")
        "jobs","collection","shelf","paid","crash":home()
        "studio":catalogue("collection",true)
        "album":
            home()
            ui.wants="album"
        "print":
            var old:=album.selected
            if album.favorites_only:
                var keep:=str(album.entries[old].name)
                album.scan(board,db,profile.photos,keep)
                old=clampi(album.selected if album.selected>=0 else old,0,maxi(0,album.entries.size()-1))
                album.first=old-old%album.PER_PAGE
            album.full=null
            album.selected=-1
            screen("album","enlarge."+str(old))
        "drive","loading":pause_game()
        "pause":resume()
        "photo":
            journey.toggle_photo()
            pop()
        "ticket":
            if ticket_from=="jobs":jobs()
            elif ticket_from=="freight":catalogue("freight",true)
            elif ticket_from=="studio":exhibit(showing)
            else:home()
        "freight":jobs()
        "shop","fleet":close_bench()
        "settings":
            profile.save()
            pop()
        "help","licenses","confirm":pop()
        "credits":
            mix.music(radio_last)
            pop()
        "error":quit_now()

func credits(ending:=false) -> void:
    if ending:home()
    radio_last=mix.song
    if ending:mix.music(Bank.SONGS.keys().back())
    popup("credits")

func toggle_photo() -> void:
    if view=="studio":
        shutter_release()
    elif view=="photo":
        go_back()
    elif journey and view in ["pause","crash","paid","drive","loading"]:
        journey.toggle_photo()
        if not journey.photo:return
        popup("photo","snap")
        mix.play(&"swipe",-9.)

func shutter_release() -> void:
    if shutter or DisplayServer.get_name()=="headless":return
    var directory:=album.directory
    if DirAccess.make_dir_recursive_absolute(directory)!=OK:
        deny("Couldn’t make a postcards folder.")
        return
    var name_hint:="model-%04d"%showing if view=="studio" else "job-%04d"%int(journey.job.key)
    var date:=Time.get_datetime_string_from_system().replace(":","-")
    var stem:=directory+name_hint+"-"+date
    var filename:=stem+".png"
    var number:=1
    while FileAccess.file_exists(filename):
        filename=stem+"-"+str(number)+".png"
        number+=1
    shutter=true
    ui.hide()
    await RenderingServer.frame_post_draw
    var picture:=get_viewport().get_texture().get_image()
    var saved:=picture.save_png(filename)
    ui.show()
    shutter=false
    if saved==OK:
        postcard_path=ProjectSettings.globalize_path(filename)
        mix.play(&"snap",-3.)
        ui.flash=1.
        ui.notice("Picture saved   •   Open the album in your garage",Paper.PINE,3.2)
    else:deny("Couldn’t save the picture.")

func open_album(favorites:=false) ->void:
    album.favorites_only=favorites
    album.scan(board,db,profile.photos)
    if view!="album":barn.goto(Room.BOOK)
    screen("album","enlarge.0" if album.entries else "back")
    if favorites and not album.favorites_only:
        ui.notice("Use the star on a postcard to keep a favourite.")
    mix.varied(&"page",-9.)

func open_print(index:int) -> void:
    if album.select(index):
        if view!="print":screen("print","keep")
        mix.varied(&"swipe",-10.)
        ui.toast=""

func return_to_subject() -> void:
    if album.selected<0:return
    var entry:Dictionary=album.entries[album.selected]
    if not entry.known:return
    if entry.model:
        catalogue("collection")
        exhibit(entry.id)
    else:activate_order(entry.id,"garage")

func adjust(key:String,delta:int) -> void:
    if not profile.prefs.has(key):return
    if key=="assist" and journey:
        if journey.training:profile.prefs.assist=journey.d.steering_assist
        journey.training=false
    var before=profile.prefs[key]
    if before is bool:profile.prefs[key]=not before
    if before is int:profile.prefs[key]=posmod(int(before)+delta,Paper.LABELS[key].size())
    if before is float:profile.prefs[key]=clampf(snappedf(float(before)+delta*.05,.05),.0,1.)
    _settings()
    profile.save()
    mix.varied(&"press",-10.)
    if key=="camera":ui.camera_time=1.45

func slider(tag:String,x:float,done:=false) -> void:
    if not ui.buttons.has(tag):return
    var area:Rect2=ui.buttons[tag].grow(-9.)
    var key:=tag.get_slice(".",1)
    profile.prefs[key]=clampf(snappedf((x-area.position.x)/area.size.x,.01),.0,1.)
    _settings()
    if done:
        profile.save()
        mix.varied(&"tick",-11.)

func center_camera() -> void:
    if view=="photo":
        journey.toggle_photo()
        journey.toggle_photo()
    elif gallery:gallery.center()
    elif barn:
        barn.yaw=.0
        barn.pitch=.0
        barn.distance=1.
    mix.varied(&"press",-12.)

func flip(tag:String,delta:int) -> void:
    match tag:
        "zone":change_district(zone+delta)
        "album_page":
            album.page_step(delta)
            ui.wants="enlarge."+str(album.first)
            if ui.via_keys:ui.focus_item(ui.wants)
            mix.varied(&"page",-9.)
        "postcard":
            if album.entries:open_print(posmod(album.selected+delta,album.entries.size()))
        "page":turn_page(delta)
        "lesson":lesson=posmod(lesson+delta,3)
        "license":license_page=posmod(license_page+delta,licenses.size())
        "filter":change_filter(delta)
        "tools":parts_page(delta)
        "exhibit":exhibit(matches[posmod(matches.find(showing)+delta,matches.size())])
        "tab":settings_tab=posmod(settings_tab+delta,4)
        "song":
            var list:=Bank.SONGS.keys()
            mix.music(list[posmod(list.find(mix.song)+delta,list.size())])
    if tag in ["lesson","license","tab","song"]:mix.varied(&"page",-9.)

func navigate_book(delta:int) -> void:
    var pages:={"jobs":"zone","help":"lesson","shelf":"page","collection":"page","freight":"page",
        "studio":"exhibit","shop":"tools","fleet":"tools","settings":"tab","credits":"song","licenses":"license",
        "album":"album_page","print":"postcard"}
    if view in pages:flip(pages[view],delta)

func command(tag:String) -> void:
    if closed or shutter or not tag or view in ["splash","packing"]:return
    if typing and tag!="search":edit_search(false)
    if tag.ends_with("+1") or tag.ends_with("-1"):
        flip(tag.left(-2),1 if tag.ends_with("+1") else -1)
        return
    var value:=tag.get_slice(".",1)
    var id:=int(value)
    match tag.get_slice(".",0):
        "start":
            home()
            mix.play(&"ready",-8.)
        "back","cancel","apply":go_back()
        "quit":confirm("quit")
        "home":
            if view=="error":quit_now()
            else:home()
        "jobs":
            if view=="paid":zone=clampi(int(journey.job.zone),0,6)
            jobs()
        "go","ticket":activate_order(order_id,"garage",tag=="go")
        "job":activate_order(id,view)
        "region":change_district(id)
        "random":draw_order()
        "freight","collection","shelf":catalogue(tag)
        "search":edit_search(true)
        "clear":
            query=""
            refill()
        "cleared":
            new_only=not new_only
            refill()
            mix.varied(&"page",-9.)
        "switch":
            loan=not loan
            _order()
            _show_ticket()
        "drive":start_route()
        "modify","shop":bench()
        "fleet","cab":bench(true)
        "part":bench(false,value)
        "preview":preview(id)
        "preview_part":fit()
        "fit":fit()
        "show":exhibit(id)
        "surprise":
            if matches:exhibit(matches.pick_random())
            else:deny("Try a different filter.")
        "take":activate_order(showing+1000,"studio")
        "demo":
            gallery.demo()
            mix.varied(&"latch",-12.)
        "plus","minus":orbit(Vector2.ZERO,-.14 if tag=="plus" else .14)
        "center":center_camera()
        "prize":prize(id)
        "settings":
            popup("settings","tab."+str(settings_tab))
            mix.varied(&"card",-8.)
        "help":
            lesson=0
            popup("help","lesson+1")
            mix.varied(&"page",-8.)
        "tab":
            settings_tab=id
            mix.varied(&"page",-8.)
        "opt","more","less","slider":adjust(value, -1 if tag.begins_with("less") else 1)
        "bind":
            capture_key=value
            ui.wants="cancel"
            mix.varied(&"press",-10.)
        "defaults":
            bindings.reset()
            ui.notice("Original keys restored")
        "credits":credits()
        "licenses":
            license_page=0
            popup("licenses","license+1")
        "photo":toggle_photo()
        "album":open_album()
        "enlarge":open_print(id)
        "favorites":open_album(not album.favorites_only)
        "keep":
            if album.selected<0:return
            var kept:=album.pin()
            profile.save()
            mix.varied(&"latch" if kept else &"back",-10.)
        "subject":return_to_subject()
        "folder":
            var folder:=ProjectSettings.globalize_path(album.directory)
            if qa:return
            if DirAccess.make_dir_recursive_absolute(folder)!=OK or OS.shell_show_in_file_manager(folder,false)!=OK:
                ui.notice("Saved in "+folder,Paper.SEA,6.)
        "snap":shutter_release()
        "hide":
            ui.toast=""
            hide_ui=true
            Input.set_mouse_mode(Input.MOUSE_MODE_HIDDEN)
        "pause":pause_game()
        "view":adjust("camera",1)
        "resume":resume()
        "leave":confirm("home")
        "skip":
            if view=="pause":resume()
            journey.skip()
        "retry":
            if view=="pause":confirm("retry")
            else:start_route()
        "rescue":rescue()
        "guidance":
            if view!="crash" or journey.phase!=Journey.RECOVER:return
            stack.clear()
            mix.paused=false
            journey.guided_recovery()
            bindings.stop()
            ui.notice("Training for this delivery",Paper.SEA)
        "confirm":
            match confirm_for:
                "home":home()
                "quit":quit_now()
                "retry":start_route()
        "next":
            var last:=int(journey.job.key)
            if last==55:credits(true)
            elif last>=1000:
                catalogue("freight",ticket_from=="freight")
            else:activate_order(profile.selected,"jobs")
        _:push_warning("Unhandled menu action "+tag)
