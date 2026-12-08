# Interface KAMI.CORE : un seul fragment du graphe est instancié.
transform kd_rm_slide(direction, serial):
    alpha 0.0
    yoffset (48 * direction)
    easeout .27 alpha 1.0 yoffset 0

style kd_rm_card is button:
    padding (0, 0)
    background Solid("#0d2030")
    hover_background Solid("#1b394b")
    selected_background Solid("#193d4a")
    selected_hover_background Solid("#254e5a")

style kd_rm_arrow is button:
    padding (0, 0)
    background Solid("#133745")
    hover_background Solid("#2a6473")

style kd_rm_arrow_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#9ee7f2"
    hover_color "#ffffff"
    xalign .5
    yalign .5

screen roadmap_menu(focus_node_id=None, initial_zoom=None):
    tag menu
    modal True
    zorder 190

    default nav = kd_rm_open(focus_node_id, initial_zoom)
    default pan_x = ui.adjustment(range=max(1, int(nav["fragment"]["width"]*nav["zoom"])-1240), value=nav["x"])
    default pan_y = ui.adjustment(range=max(1, int(nav["fragment"]["height"]*nav["zoom"])-716), value=nav["y"])
    $ fragment = nav["fragment"]
    $ zoom = nav["zoom"]
    $ selected_node_id = nav["selected"]
    $ selected_node = roadmap_node(selected_node_id) if selected_node_id else None
    $ node_info = {key: kd_rm_node_info(key) for key in fragment["nodes"]}
    $ discovered = sum(1 for info in node_info.values() if not info["hidden"])
    $ canvas_w = max(1240, int(fragment["width"] * zoom))
    $ canvas_h = max(716, int(fragment["height"] * zoom))
    $ offset_x = max(0, (canvas_w - int(fragment["width"]*zoom))//2)
    $ card_w = int(fragment["card_w"]*zoom)
    $ card_h = int(fragment["card_h"]*zoom)
    $ anchor = fragment["anchor"]

    add "gui/roadmap/backgrounds/roadmap_bg_hologram.png"
    add Solid("#020711bb")
    add "gui/roadmap/backgrounds/roadmap_overlay_scan.png"

    key "game_menu" action Return()
    key "K_ESCAPE" action Return()
    key "K_LEFT" action Function(kd_rm_back)
    key "K_RIGHT" action Function(kd_rm_forward)

    frame:
        xpos 28 ypos 28 xysize (1864, 1024)
        padding (22, 18)
        background Frame("gui/roadmap/roadmap_panel_main.png", 18, 18)
        fixed:
            text "KAMI.CORE // 04" xpos 28 ypos 5 style "roadmap_meta_text" size 18
            text kd_rm_text("title") xpos 28 ypos 29 style "roadmap_title_text"
            text ("%s %02d   /   J%02d - J%02d" % (kd_rm_text("scope"), len(nav["trail"])+1, fragment["start"], fragment["end"])) xpos 30 ypos 92 style "roadmap_meta_text"
            text ("%s %d / %d" % (kd_rm_text("visited"), discovered, len(fragment["nodes"]))) xpos 780 ypos 92 style "roadmap_meta_text"
            add Solid("#1b3c4d", xsize=365, ysize=4) xpos 780 ypos 123
            if fragment["nodes"]:
                add Solid("#69d4e5", xsize=max(1, int(365*discovered/float(len(fragment["nodes"])))), ysize=4) xpos 780 ypos 123
            hbox:
                xpos 1210 ypos 15 spacing 8
                textbutton kd_rm_text("origin") style "roadmap_small_button" xsize 155 action Function(kd_rm_go, "day_0")
                textbutton kd_rm_text("current") style "roadmap_small_button" xsize 220 action Function(kd_rm_go_progress)
                textbutton kd_rm_text("close") style "roadmap_small_button" xsize 130 action Return()
            hbox:
                xpos 28 ypos 145 spacing 10
                textbutton ("‹  " + kd_rm_text("back")) style "roadmap_small_button" xsize 190 sensitive bool(nav["trail"]) action Function(kd_rm_back)
                textbutton (kd_rm_text("next") + "  ›") style "roadmap_small_button" xsize 175 sensitive (bool(nav["forward"]) or selected_node_id in fragment["frontiers"] or len(fragment["frontiers"]) == 1) action Function(kd_rm_forward)
                textbutton "−" style "roadmap_small_button" xsize 54 sensitive zoom > .62 action Function(kd_rm_zoom, zoom/1.12)
                textbutton ("%d %%" % int(zoom*100)) style "roadmap_small_button" xsize 90 action Function(kd_rm_zoom, kd_rm_fit(fragment))
                textbutton "+" style "roadmap_small_button" xsize 54 sensitive zoom < 1.2 action Function(kd_rm_zoom, zoom*1.12)
                textbutton kd_rm_text("fit") style "roadmap_small_button" xsize 122 action Function(kd_rm_zoom, kd_rm_fit(fragment))
                textbutton kd_ending_ui("archives") style "roadmap_small_button" xsize 225 action ShowMenu("kd_ending_archive")
                textbutton kd_evo("register") style "roadmap_small_button" xsize 190 action Show("kd_evolution_register")
            if roadmap_dev_mode:
                textbutton kd_rm_text("debug") xpos 1450 ypos 145 style "roadmap_small_button" xsize 250 action Function(roadmap_jump_to_node, "debug_conclave_map")

            hbox:
                xpos 28 ypos 216 spacing 20
                frame:
                    xysize (1280, 748)
                    padding (0, 0)
                    background Solid("#020812e8")
                    viewport:
                        xysize (1240, 716)
                        xpos 10 ypos 10
                        draggable True
                        mousewheel True
                        scrollbars "both"
                        xadjustment pan_x
                        yadjustment pan_y
                        for generation index generation in [nav["serial"]]:
                            fixed:
                                xysize (canvas_w, canvas_h)
                                at kd_rm_slide(nav["direction"], nav["serial"])
                                for day, by, bh in fragment["bands"]:
                                    $ band_y = int(by*zoom)
                                    $ band_h = max(1, int(bh*zoom))
                                    add Solid("#0a1a28" if day%2 else "#0c202e") xpos 0 ypos band_y xsize canvas_w ysize band_h
                                    add Solid("#285064") xpos 0 ypos band_y xsize canvas_w ysize 1
                                    add Solid("#4e9aae") xpos 0 ypos band_y xsize 4 ysize band_h
                                    text ("%s %02d" % (kd_rm_text("day"), day)) xpos 15 ypos (band_y+7) style "roadmap_meta_text" size max(16, int(20*zoom))
                                for source, target in fragment["edges"]:
                                    $ sx, sy = fragment["positions"][source]
                                    $ tx, ty = fragment["positions"][target]
                                    $ sx = offset_x + int((sx+fragment["card_w"]/2)*zoom)
                                    $ sy = int((sy+fragment["card_h"])*zoom)
                                    $ tx = offset_x + int((tx+fragment["card_w"]/2)*zoom)
                                    $ ty = int(ty*zoom)
                                    $ mid = (sy+ty)//2
                                    $ col = "#304855" if node_info[target]["hidden"] else node_info[target]["color"]
                                    add Solid(col) xpos sx ypos min(sy,mid) xsize 2 ysize max(1,abs(mid-sy))
                                    add Solid(col) xpos min(sx,tx) ypos mid xsize max(2,abs(tx-sx)) ysize 2
                                    add Solid(col) xpos tx ypos min(mid,ty) xsize 2 ysize max(1,abs(ty-mid))
                                for key in fragment["nodes"]:
                                    $ info = node_info[key]
                                    $ nx, ny = fragment["positions"][key]
                                    $ nx = offset_x + int(nx*zoom)
                                    $ ny = int(ny*zoom)
                                    button:
                                        style "kd_rm_card"
                                        xpos nx ypos ny xysize (card_w,card_h)
                                        selected selected_node_id == key
                                        action Function(kd_rm_select, key)
                                        fixed:
                                            clipping True
                                            add Solid(info["color"]) xpos 0 ypos 0 xsize max(3,int(4*zoom)) ysize card_h
                                            if selected_node_id == key:
                                                add Solid("#e7faff") xpos 0 ypos 0 xsize card_w ysize 2
                                            text info["code"] xpos int(12*zoom) ypos int(5*zoom) color info["color"] font "fonts/Rajdhani-SemiBold.ttf" size max(14,int(18*zoom))
                                            text info["title"] xpos int(12*zoom) ypos int(27*zoom) xmaximum (card_w-int(20*zoom)) size max(13,int(18*zoom)) color ("#79909e" if info["hidden"] else "#d7edf7") font "fonts/Barlow-Light.ttf"
                                    if key in fragment["frontiers"]:
                                        textbutton "›":
                                            style "kd_rm_arrow"
                                            xpos (nx+card_w+2) ypos (ny+int(14*zoom))
                                            xysize (max(23,int(28*zoom)),max(30,int(38*zoom)))
                                            text_size max(24,int(34*zoom))
                                            tooltip kd_rm_text("continue")
                                            action Function(kd_rm_advance, key)
                use roadmap_node_details(selected_node)
            if GetTooltip():
                text GetTooltip() xpos 30 ypos 188 style "roadmap_meta_text" size 18
            hbox:
                xpos 30 ypos 979 spacing 20
                use roadmap_legend_item("#79d6af", "Terminé")
                use roadmap_legend_item("#65d5e6", "En cours / disponible")
                use roadmap_legend_item("#c299ff", "Embranchement")
                use roadmap_legend_item("#ff7189", "Fin")
                use roadmap_legend_item("#536a79", "Verrouillé")
                text kd_rm_text("tip") style "roadmap_legend_text" size 16
