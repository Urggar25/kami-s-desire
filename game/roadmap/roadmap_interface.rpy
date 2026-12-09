# Les possibles de Kami : la mascotte projette un fragment du graphe, pas une image figée.
transform kd_rm_slide(direction, serial):
    alpha 0.0
    yoffset (165 * direction)
    easeout .48 alpha 1.0 yoffset 0

transform kd_rm_reveal(delay):
    alpha 0.0
    yoffset 18
    pause delay
    easeout .26 alpha 1.0 yoffset 0

transform kd_rm_kami_idle:
    yoffset 0
    ease 1.9 yoffset -7
    ease 1.9 yoffset 0
    repeat

transform kd_rm_kami_react:
    yoffset 0
    easeout .12 yoffset -16
    easein .21 yoffset 0

transform kd_rm_beam:
    alpha .52
    ease 1.7 alpha .85
    ease 1.7 alpha .52
    repeat

transform kd_rm_detail_reveal:
    alpha 0.0
    xoffset 24
    easeout .28 alpha 1.0 xoffset 0

style kd_rm_card is button:
    padding (0, 0)
    background None
    hover_background Solid("#a4efff15")
    selected_background Solid("#c0f6ff1b")
    selected_hover_background Solid("#c0f6ff25")

style kd_rm_arrow is button:
    padding (0, 0)
    background Solid("#164352")
    hover_background Solid("#3b8192")

style kd_rm_arrow_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#e8ffff"
    size 35
    xalign .5
    yalign .5

style kd_rm_nav is button:
    background Solid("#122435")
    hover_background Solid("#294356")
    insensitive_background Solid("#101b27")
    padding (13, 7, 13, 7)
    ysize 48

style kd_rm_nav_text is button_text:
    font "fonts/Barlow-Medium.ttf"
    size 22
    color "#d5e9f1"
    hover_color "#ffffff"
    insensitive_color "#647786"
    xalign .5
    yalign .5

screen roadmap_menu(focus_node_id=None, initial_zoom=None):
    tag menu
    modal True
    zorder 190

    default nav = kd_rm_open(focus_node_id, initial_zoom)
    default pan_x = ui.adjustment(range=max(1, int(nav["fragment"]["width"]*nav["zoom"])-1280), value=nav["x"])
    default pan_y = ui.adjustment(range=max(1, int(nav["fragment"]["height"]*nav["zoom"])-668), value=nav["y"])
    $ fragment = nav["fragment"]
    $ zoom = nav["zoom"]
    $ selected_node_id = nav["selected"]
    $ selected_node = roadmap_node(selected_node_id) if selected_node_id else None
    $ node_info = {key: kd_rm_node_info(key) for key in fragment["nodes"]}
    $ selected_info = node_info.get(selected_node_id)
    $ route_path = kd_rm_local_path(fragment, selected_node_id)
    $ discovered = sum(1 for info in node_info.values() if not info["hidden"])
    $ canvas_w = max(1280, int(fragment["width"]*zoom))
    $ canvas_h = max(668, int(fragment["height"]*zoom))
    $ offset_x = max(0, (canvas_w-int(fragment["width"]*zoom))//2)
    $ card_w = int(fragment["card_w"]*zoom)
    $ card_h = int(fragment["card_h"]*zoom)
    $ expression, kami_line = kd_rm_reaction(selected_info, nav.get("reaction_direction",0), selected_node_id)
    $ display_font = kd_rm_font(True)
    $ body_font = kd_rm_font()

    add Solid("#07111f")
    add Transform("gui/roadmap/backgrounds/roadmap_bg_hologram.png", alpha=.13, xysize=(1920,1080))
    add Solid("#101e32", xsize=1920, ysize=5) ypos 252
    add Solid("#0b1c2b", xsize=1328, ysize=746) xpos 28 ypos 254
    add Transform("gui/roadmap/hologram/orbit.svg", xysize=(1240,702)) xpos 72 ypos 270
    add Solid("#213c50", xsize=1328, ysize=2) xpos 28 ypos 254
    add Solid("#213c50", xsize=1328, ysize=2) xpos 28 ypos 998

    # Projection beneath the character. It is a cheap static vector plus alpha ATL.
    add Transform("gui/roadmap/hologram/projection.svg", xysize=(640,292)) xpos 356 ypos 87 at kd_rm_beam
    # The original in-game sprite is transparent; no character redraw or placeholder.
    fixed:
        xpos 392 ypos -64 xysize (620,414)
        at kd_rm_kami_idle
        for reaction_index index reaction_index in [nav.get("reaction", 0)]:
            fixed:
                xysize (620,414)
                at kd_rm_kami_react
                add Transform("images/background/kami_diffusion/"+expression+".png", fit="contain", xysize=(620,414))

    text "KAMI.CORE / 04" xpos 38 ypos 28 size 21 color "#7baebf" font body_font
    text kd_rm_text("title") xpos 38 ypos 58 xmaximum 460 size 42 color "#edf7fc" font display_font
    text ("%s %02d   /   J%02d — J%02d" % (kd_rm_text("scope"), len(nav["trail"])+1, fragment["start"], fragment["end"])) xpos 40 ypos 160 size 25 color "#9ee7f2" font display_font
    text ("%d / %d  %s" % (discovered,len(fragment["nodes"]),kd_rm_text("visited"))) xpos 40 ypos 196 size 21 color "#b1cbd9" font body_font
    add Solid("#293b4e",xsize=320,ysize=5) xpos 40 ypos 230
    if fragment["nodes"] and discovered:
        add Solid("#88e8f1",xsize=max(1,int(320*discovered/float(len(fragment["nodes"])))),ysize=5) xpos 40 ypos 230

    hbox:
        xpos 1372 ypos 22 spacing 8
        textbutton kd_rm_text("origin") style "kd_rm_nav" text_font body_font xsize 128 action Function(kd_rm_go,"day_0")
        textbutton kd_rm_text("current") style "kd_rm_nav" text_font body_font xsize 205 action Function(kd_rm_go_progress)
        textbutton "×" style "kd_rm_nav" xsize 52 action Return()
    frame:
        xpos 1230 ypos 82 xysize (650,128)
        background Solid("#172a3d")
        padding (22,16)
        for reaction_index index reaction_index in [nav.get("reaction",0)]:
            vbox:
                spacing 6
                at kd_rm_detail_reveal
                text "KAMI" size 23 color "#96edf6" font display_font
                text kami_line size 28 color "#edf7fc" font body_font xmaximum 606

    hbox:
        xpos 38 ypos 265 spacing 10
        textbutton ("‹ "+kd_rm_text("back")) style "kd_rm_nav" text_font body_font xsize 205 sensitive bool(nav["trail"]) action Function(kd_rm_back)
        textbutton (kd_rm_text("next")+" ›") style "kd_rm_nav" text_font body_font xsize 175 sensitive (bool(nav["forward"]) or selected_node_id in fragment["frontiers"] or len(fragment["frontiers"])==1) action Function(kd_rm_forward)
        null width 355
        textbutton "−" style "kd_rm_nav" xsize 48 sensitive zoom>0.88 action Function(kd_rm_zoom,zoom/1.12)
        textbutton ("%d %%" % int(zoom*100)) style "kd_rm_nav" xsize 90 action Function(kd_rm_zoom,kd_rm_fit(fragment))
        textbutton "+" style "kd_rm_nav" xsize 48 sensitive zoom<1.2 action Function(kd_rm_zoom,zoom*1.12)
        textbutton kd_rm_text("fit") style "kd_rm_nav" text_font body_font xsize 138 action Function(kd_rm_zoom,kd_rm_fit(fragment))

    # A scrollable fragment at a readable scale, never a miniature entire tree.
    viewport:
        xpos 39 ypos 326
        xysize (1280,668)
        draggable True
        mousewheel True
        scrollbars "both"
        xadjustment pan_x
        yadjustment pan_y
        for generation index generation in [nav["serial"]]:
            fixed:
                xysize (canvas_w,canvas_h)
                at kd_rm_slide(nav["direction"],nav["serial"])
                for day, by, bh in fragment["bands"]:
                    $ band_y = int(by*zoom)
                    $ band_h = max(1,int(bh*zoom))
                    add Solid("#99b9d109") xpos 0 ypos band_y xsize canvas_w ysize band_h
                    add Solid("#41637d66") xpos 0 ypos band_y xsize canvas_w ysize 1
                    text kd_rm_text("day") xpos 20 ypos (band_y+12) color "#a6c4d2" font display_font size 20
                    text ("%02d" % day) xpos 20 ypos (band_y+34) color "#d4edf5" font display_font size 40
                for source,target in fragment["edges"]:
                    $ sx,sy = fragment["positions"][source]
                    $ tx,ty = fragment["positions"][target]
                    $ sx = offset_x+int((sx+fragment["card_w"]/2)*zoom)
                    $ sy = int((sy+fragment["card_h"])*zoom)
                    $ tx = offset_x+int((tx+fragment["card_w"]/2)*zoom)
                    $ ty = int(ty*zoom)
                    $ mid = (sy+ty)//2
                    $ active = source in route_path and target in route_path
                    $ col = node_info[target]["color"] if active and not node_info[target]["hidden"] else "#476077"
                    $ thick = 4 if active else 2
                    add Solid(col) xpos sx ypos min(sy,mid) xsize thick ysize max(1,abs(mid-sy))
                    add Solid(col) xpos min(sx,tx) ypos mid xsize max(thick,abs(tx-sx)) ysize thick
                    add Solid(col) xpos tx ypos min(mid,ty) xsize thick ysize max(1,abs(ty-mid))
                    add Solid(col) xpos (tx-4) ypos (ty-4) xysize (8,8)
                for i,key in enumerate(fragment["nodes"]):
                    $ info = node_info[key]
                    $ nx,ny = fragment["positions"][key]
                    $ nx = offset_x+int(nx*zoom)
                    $ ny = int(ny*zoom)
                    $ state_icon = "gui/roadmap/icons/roadmap_icon_locked.png" if info["hidden"] else None
                    fixed:
                        xpos nx ypos ny xysize (card_w+44,card_h)
                        at kd_rm_reveal(min(.34,i*.035))
                        button:
                            style "kd_rm_card"
                            xysize (card_w,card_h)
                            selected selected_node_id==key
                            action Function(kd_rm_select,key)
                            fixed:
                                add Transform(kd_rm_skin(info),xysize=(card_w,card_h),alpha=(.66 if info["hidden"] else 1.0))
                                add Transform(kd_rm_icon(info),fit="contain",xysize=(int(42*zoom),int(42*zoom)),matrixcolor=TintMatrix(info["color"])) xpos int(15*zoom) ypos int(32*zoom)
                                text info["code"] xpos int(75*zoom) ypos int(9*zoom) color info["color"] font display_font size max(21,int(25*zoom))
                                text kd_rm_card_caption(info["title"]) xpos int(75*zoom) ypos int(39*zoom) xmaximum (card_w-int(93*zoom)) size max(20,int(23*zoom)) color ("#b2c1cd" if info["hidden"] else "#f0f7fc") font body_font
                                if info["hidden"]:
                                    add Transform(state_icon,xysize=(int(21*zoom),int(21*zoom))) xpos (card_w-int(33*zoom)) ypos int(9*zoom)
                                elif info["status"] in ("done","current"):
                                    text ("✓" if info["status"]=="done" else "●") xpos (card_w-int(33*zoom)) ypos int(5*zoom) color "#a4efcf" font "fonts/SourceHanSansLite.ttf" size 23
                                if selected_node_id==key:
                                    add Solid("#e8ffff",xsize=max(2,card_w-36),ysize=3) xpos 18 ypos 4
                        if key in fragment["frontiers"]:
                            textbutton "›":
                                style "kd_rm_arrow"
                                xpos (card_w+3) ypos (card_h//2-24)
                                xysize (40,48)
                                tooltip kd_rm_text("continue")
                                action Function(kd_rm_advance,key)

    # Keep the existing detailed action panel, including safe checkpoint loading.
    fixed:
        xpos 1372 ypos 254 xysize (512,746)
        for reaction_index index reaction_index in [nav.get("reaction",0)]:
            fixed:
                xysize (512,746)
                at kd_rm_detail_reveal
                use roadmap_node_details(selected_node)

    hbox:
        xpos 38 ypos 1015 spacing 22
        use roadmap_legend_item("#87e2ee", "Journées")
        use roadmap_legend_item("#f4cf85", "Débats")
        use roadmap_legend_item("#c8a9ff", "Choix")
        use roadmap_legend_item("#f48aa8", "Fins")
        use roadmap_legend_item("#8299b1", "Verrouillé")
    hbox:
        xpos 1302 ypos 1010 spacing 10
        textbutton kd_ending_ui("archives") style "kd_rm_nav" text_font body_font xsize 270 action ShowMenu("kd_ending_archive")
        textbutton kd_evo("register") style "kd_rm_nav" text_font body_font text_size 19 xsize 300 action Show("kd_evolution_register")
    if roadmap_dev_mode:
        textbutton kd_rm_text("debug") xpos 1050 ypos 1010 style "kd_rm_nav" text_font body_font text_size 18 xsize 230 action Function(roadmap_jump_to_node,"debug_conclave_map")

    key "game_menu" action Return()
    key "K_ESCAPE" action Return()
    key "K_LEFT" action Function(kd_rm_back)
    key "K_RIGHT" action Function(kd_rm_forward)
