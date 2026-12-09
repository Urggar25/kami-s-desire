# =============================================================================
# ECRAN DE FIN — KAMI'S DESIRES
# =============================================================================
# Écran réutilisable pour les fins scénarisées.
# Appel :
#     call screen kd_ending_reached("Nom de la fin", "ENDING 01 // JOUR 20")
# =============================================================================

transform kd_ending_title_in:
    alpha 0.0
    yoffset 24
    pause 0.18
    easeout 0.65 alpha 1.0 yoffset 0

transform kd_ending_meta_in:
    alpha 0.0
    pause 0.42
    easeout 0.55 alpha 1.0

transform kd_ending_button_in:
    alpha 0.0
    yoffset 12
    pause 0.78
    easeout 0.45 alpha 1.0 yoffset 0

transform kd_ending_scan:
    alpha 0.07
    yoffset -1080
    linear 7.0 yoffset 1080
    repeat


style kd_ending_menu_button is button:
    xsize 430
    ysize 62
    padding (24, 0, 24, 0)
    background Fixed(
        Solid("#140a0de8"),
        Solid("#7f2430", xsize=5),
        Solid("#ffffff0d", ysize=1),
        Solid("#c93a4d22", ysize=2, yalign=1.0),
    )
    hover_background Fixed(
        Solid("#261015f5"),
        Solid("#e35a6c", xsize=7),
        Solid("#e35a6c44", ysize=2),
        Solid("#e35a6c", ysize=3, yalign=1.0),
    )


style kd_ending_menu_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 23
    color "#b98f96"
    hover_color "#ffffff"
    kerning 2.0
    xalign 0.5
    yalign 0.5


screen kd_ending_reached(ending_name=None, ending_code=None, ending_label="ENDING", button_text=None, ending_id=None):

    $ entry = KD_ENDINGS.get(ending_id)
    if entry:
        $ ending_name = kd_ending_title(entry)
        $ ending_code = kd_ending_code(entry)
        if ending_id != "free_asphyxia":
            $ ending_label = kd_ending_ui("ending")

    modal True

    key "game_menu" action NullAction()

    add Solid("#020305")
    add Solid("#26080d88")

    add Transform(
        "gui/main_menu_kami/glyph_kami.png",
        size=(760, 760),
        matrixcolor=TintMatrix("#781a28")
    ):
        xalign 0.5
        yalign 0.47
        alpha 0.10

    add "gui/main_menu_kami/scanlines.png" at kd_ending_scan
    add "gui/main_menu_kami/vignette.png" alpha 0.82

    # Filets techniques / interface KAMI.CORE.
    add Solid("#d64b5d20", xsize=2) xpos 165
    add Solid("#d64b5d20", xsize=2) xpos 1755
    add Solid("#d64b5d22", ysize=2) ypos 128
    add Solid("#d64b5d22", ysize=2) ypos 902

    text "KAMI.CORE // CONCLUSION":
        font "fonts/Barlow-Light.ttf"
        size 18
        color "#7f4a52"
        kerning 4
        xpos 170
        ypos 82

    text ending_code:
        font "fonts/Rajdhani-SemiBold.ttf"
        size 19
        color "#8f5962"
        kerning 3
        xanchor 1.0
        xpos 1750
        ypos 82
        at kd_ending_meta_in

    vbox:
        xalign 0.5
        yalign 0.43
        spacing 16
        xmaximum 1420
        at kd_ending_title_in

        text ending_label:
            font "fonts/Rajdhani-SemiBold.ttf"
            size 28
            color "#d64b5d"
            kerning 9
            xalign 0.5
            textalign 0.5

        add Solid("#d64b5d88", xsize=840, ysize=2) xalign 0.5

        text ending_name:
            font "fonts/Rajdhani-SemiBold.ttf"
            size 78
            color "#f3e7e9"
            outlines [(2, "#120206cc", 0, 2)]
            kerning 2.5
            xalign 0.5
            textalign 0.5

        text _("Cette issue a été atteinte."):
            font "fonts/Barlow-Light.ttf"
            size 21
            color "#8d777b"
            kerning 1.5
            xalign 0.5
            textalign 0.5

    if entry:
        $ entries = kd_ending_catalog(entry["pack"])
        $ count = sum(1 for item in entries if kd_ending_known(item["id"]))
        text ("%02d / %02d" % (count, len(entries))) xalign .5 ypos 645 size 26 color "#b98f96" font "fonts/Rajdhani-SemiBold.ttf"
        hbox:
            xalign .5 ypos 715 spacing 18
            at kd_ending_button_in
            textbutton kd_ending_ui("archives") style "kd_ending_menu_button" action Show("kd_ending_archive_overlay", initial_pack=entry["pack"])
            textbutton kd_ending_ui("map") style "kd_ending_menu_button" action ShowMenu("roadmap_menu")
        hbox:
            xalign .5 ypos 805 spacing 18
            if button_text:
                textbutton (button_text if ending_id == "free_asphyxia" else kd_ending_ui("continue")) style "kd_ending_menu_button" action Return(True)
            textbutton kd_ending_ui("menu") style "kd_ending_menu_button" action MainMenu(confirm=False, save=False)
    else:
        textbutton (button_text or _("MENU PRINCIPAL")) style "kd_ending_menu_button" xalign .5 yalign .82 action Return(True)

    text "KAMI'S DESIRES":
        font "fonts/Rajdhani-SemiBold.ttf"
        size 112
        color "#d64b5d08"
        kerning 8
        xalign 0.5
        ypos 865

# Archives — collection de dossiers, séparée de la navigation narrative.
transform kd_archive_in:
    alpha 0.0
    yoffset 22
    easeout .32 alpha 1.0 yoffset 0

transform kd_archive_card_in(delay):
    alpha 0.0
    yoffset 16
    pause delay
    easeout .30 alpha 1.0 yoffset 0

transform kd_archive_detail_in:
    alpha 0.0
    xoffset 26
    easeout .28 alpha 1.0 xoffset 0

transform kd_archive_meter(fraction):
    xzoom 0.0
    xanchor 0.0
    easeout .48 xzoom fraction

transform kd_archive_art_in:
    alpha 0.0
    easeout .36 alpha 1.0

style kd_archive_button is button:
    padding (0, 0)
    background Solid("#0d1b2b")
    hover_background Solid("#213449")
    selected_background Solid("#20384a")
    selected_hover_background Solid("#2c4657")

style kd_archive_action is button:
    background Solid("#203e51")
    hover_background Solid("#355c72")
    insensitive_background Solid("#152332")
    padding (18, 12)
    yminimum 52

style kd_archive_action_text is button_text:
    font "fonts/Barlow-Medium.ttf"
    size 23
    color "#edf7fc"
    insensitive_color "#7a8a99"
    xalign .5
    yalign .5

screen kd_archive_card(entry, chosen, accent, click, index, available=True):
    $ known = bool(available and entry and kd_ending_known(entry["id"]))
    $ card_number = entry["number"] if entry else index+1
    button:
        style "kd_archive_button"
        xysize (344, 230)
        selected chosen
        sensitive available
        action click
        at kd_archive_card_in(min(.30,index*.025))
        fixed:
            xysize (344,230)
            clipping True
            if known:
                add Transform(kd_ending_art(entry),fit="cover",xysize=(336,152)) xpos 4 ypos 4 at kd_archive_art_in
                add Solid("#07111c80",xsize=336,ysize=45) xpos 4 ypos 4
            else:
                add Solid("#101d2c",xsize=336,ysize=152) xpos 4 ypos 4
                add Transform("gui/main_menu_kami/glyph_kami.png",fit="contain",xysize=(118,118),alpha=.12) xpos 117 ypos 18
                add Transform("gui/roadmap/icons/roadmap_icon_locked.png",fit="contain",xysize=(42,42),alpha=.78) xpos 155 ypos 56
            add Solid(accent if known or chosen else "#35465c",xsize=344,ysize=3) ypos 0
            text ("%s %02d" % (kd_ending_ui("ending"),card_number)) xpos 15 ypos 12 size 24 color (accent if known else "#9aaebe") font kd_ending_font(True)
            if known:
                add Solid(accent,xsize=10,ysize=10) xpos 316 ypos 19
            text (kd_ending_title(entry) if known else kd_ending_ui("sealed")) xpos 14 ypos 161 xmaximum 316 size 24 color ("#f0f7fb" if known else "#a5b4c6") font kd_ending_font()
            text (kd_ending_ui("found") if known else kd_ending_ui("unseen")) xpos 14 ypos 209 size 14 color (accent if known else "#8296aa") font kd_ending_font()
            if chosen:
                add Solid(accent,xsize=3,ysize=230)
                add Solid(accent,xsize=3,ysize=230) xpos 341

screen kd_ending_archive_body(back_action, initial_pack=None):
    default pack_filter = initial_pack
    default selected_id = None
    default generation = 0
    default detail_generation = 0
    default grid_scroll = ui.adjustment()
    $ collections = kd_ending_collections()
    $ collection = next((c for c in collections if c["id"]==pack_filter), collections[0])
    $ entries = collection["entries"]
    $ accent = collection["accent"]
    $ selected = next((e for e in entries if e["id"]==selected_id),None)
    $ total_known = sum(c["known"] for c in collections)
    $ total = sum(c["total"] for c in collections)

    add Solid("#07111f")
    add Transform("gui/main_menu_kami/bg_orbit.png",fit="cover",xysize=(1920,1080),alpha=.15)
    add "gui/main_menu_kami/vignette.png" alpha .40
    add Solid("#20384b",xsize=1800,ysize=2) xpos 60 ypos 136
    add Solid("#80deeb",xsize=6,ysize=76) xpos 60 ypos 36
    text "KAMI.CORE / 05" xpos 84 ypos 32 size 20 color "#88aabd" font kd_ending_font()
    text kd_ending_ui("archives") xpos 82 ypos 57 size 53 color "#eff7fa" font kd_ending_font(True)
    text ("%02d / %02d" % (total_known,total)) xpos 1850 ypos 34 xanchor 1.0 size 56 color "#eff7fa" font kd_ending_font(True)
    text kd_ending_ui("progress") xpos 1850 ypos 95 xanchor 1.0 size 20 color "#9db4c5" font kd_ending_font()

    # Each pack retains its own progress, including a non-installed catalogue entry.
    text kd_ending_ui("collections") xpos 60 ypos 163 size 23 color "#88aabd" font kd_ending_font(True)
    viewport:
        xpos 60 ypos 203 xysize (320,736)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            spacing 15
            for item in collections:
                $ active = item["id"]==collection["id"]
                button:
                    style "kd_archive_button"
                    xysize (302,154)
                    selected active
                    action [SetLocalVariable("pack_filter",item["id"]),SetLocalVariable("selected_id",None),SetLocalVariable("generation",generation+1),SetLocalVariable("detail_generation",detail_generation+1),Function(grid_scroll.change,0)]
                    fixed:
                        add Solid(item["accent"] if active else "#3b4e60",xsize=4,ysize=154)
                        text (kd_ending_ui("collection") if item["id"] is None else kd_ending_ui("expansion")) xpos 17 ypos 12 size 17 color item["accent"] font kd_ending_font()
                        text item["title"] xpos 17 ypos 35 xmaximum 267 size 29 color "#edf7fc" font kd_ending_font(True)
                        if item["installed"]:
                            text ("%02d / %02d" % (item["known"],item["total"])) xpos 17 ypos 91 size 29 color item["accent"] font kd_ending_font(True)
                            text ("%d%%" % item["percent"]) xpos 282 ypos 93 xanchor 1.0 size 23 color "#d2e3eb" font kd_ending_font()
                        else:
                            text ("%02d / %02d" % (item["known"],item["total"])) xpos 17 ypos 91 size 26 color "#a8b8c5" font kd_ending_font(True)
                            text kd_ending_ui("not_installed") xpos 282 ypos 99 xanchor 1.0 size 14 color "#9aaebe" font kd_ending_font()
                        add Solid("#304455",xsize=268,ysize=5) xpos 17 ypos 135
                        if item["total"] and item["known"]:
                            add Solid(item["accent"],xsize=max(1,int(268*item["known"]/float(item["total"]))),ysize=5) xpos 17 ypos 135

    for page index page in [generation]:
        fixed:
            xpos 405 ypos 156 xysize (1105,800)
            at kd_archive_in
            text collection["title"] xpos 0 ypos 0 size 40 color "#edf7fc" font kd_ending_font(True)
            text ("%02d / %02d   ·   %d%%" % (collection["known"],collection["total"],collection["percent"])) xpos 1080 ypos 8 xanchor 1.0 size 30 color accent font kd_ending_font(True)
            add Solid("#263c4f",xsize=1080,ysize=6) ypos 59
            if collection["total"] and collection["known"]:
                add Solid(accent,xsize=1080,ysize=6) ypos 59 at kd_archive_meter(collection["known"]/float(collection["total"]))
            if collection["total"] and collection["known"]==collection["total"]:
                text kd_ending_ui("all") xpos 1080 ypos 72 xanchor 1.0 size 19 color accent font kd_ending_font()
            elif not collection["installed"]:
                text kd_ending_ui("dlc_locked") ypos 72 size 22 color "#b1bdcb" font kd_ending_font()
            if collection["total"]:
                vpgrid:
                    xpos 0 ypos 114 xysize (1090,672)
                    cols 3
                    spacing 12
                    draggable True
                    mousewheel True
                    scrollbars "vertical"
                    yadjustment grid_scroll
                    if collection["installed"]:
                        for i,entry in enumerate(entries):
                            use kd_archive_card(entry,selected_id==entry["id"],accent,[SetLocalVariable("selected_id",entry["id"]),SetLocalVariable("detail_generation",detail_generation+1)],i)
                    else:
                        for i in range(collection["total"]):
                            use kd_archive_card(None,False,accent,NullAction(),i,False)
            else:
                text kd_ending_ui("no_collection") ypos 120 size 27 color "#a6bdca" font kd_ending_font()

    # Compact inspection pane; never disclose title, day or art of unseen endings.
    add Solid("#162639",xsize=350,ysize=784) xpos 1530 ypos 156
    for selection index selection in [detail_generation]:
        fixed:
            xpos 1547 ypos 174 xysize (316,746)
            at kd_archive_detail_in
            add Solid(accent,xsize=316,ysize=3)
            if selected and kd_ending_known(selected["id"]):
                add Transform(kd_ending_art(selected),fit="cover",xysize=(316,204)) ypos 19 at kd_archive_art_in
                text kd_ending_title(selected) ypos 242 xmaximum 316 size 36 color "#edf7fc" font kd_ending_font(True)
                text kd_ending_code(selected) ypos 362 size 22 color accent font kd_ending_font()
                text kd_ending_ui("found") ypos 410 size 20 color accent font kd_ending_font()
                if kd_ending_has_checkpoint("replay_"+selected["id"]):
                    textbutton kd_ending_ui("replay") ypos 485 xsize 316 style "kd_archive_action" text_font kd_ending_font() text_size 20 action kd_ending_load_action("replay_"+selected["id"])
                else:
                    text kd_ending_ui("replay_missing") ypos 485 size 21 color "#a5b6c4" font kd_ending_font() xmaximum 316
            elif selected:
                add Transform("gui/roadmap/icons/roadmap_icon_locked.png",fit="contain",xysize=(94,94),alpha=.65) xpos 111 ypos 125
                text kd_ending_ui("sealed") ypos 262 size 32 color "#b3c5d3" xmaximum 316 font kd_ending_font(True)
                text kd_ending_ui("locked_body") ypos 367 size 24 color "#a2b3c2" xmaximum 316 font kd_ending_font()
            else:
                add Transform("gui/main_menu_kami/glyph_kami.png",fit="contain",xysize=(166,166),alpha=.21) xpos 75 ypos 87
                text kd_ending_ui("collection") ypos 280 size 38 color accent font kd_ending_font(True)
                text kd_ending_ui("select") ypos 342 xmaximum 316 size 25 color "#b5c5d0" font kd_ending_font()

    add Solid("#20384b",xsize=1800,ysize=2) xpos 60 ypos 965
    textbutton ("‹  "+kd_ending_ui("back")) xpos 60 ypos 988 xsize 240 style "kd_archive_action" text_font kd_ending_font() action back_action
    text "KAMI'S DESIRES" xpos 1860 ypos 1004 xanchor 1.0 size 24 color "#728da1" font kd_ending_font(True)

screen kd_ending_archive(initial_pack=None):
    on "show" action Function(kd_ending_migrate)
    tag menu
    modal True
    zorder 199
    key "game_menu" action ShowMenu("bonus_content_menu")
    use kd_ending_archive_body(ShowMenu("bonus_content_menu"),initial_pack)

screen kd_ending_archive_overlay(initial_pack=None):
    on "show" action Function(kd_ending_migrate)
    modal True
    zorder 199
    key "game_menu" action Hide("kd_ending_archive_overlay")
    use kd_ending_archive_body(Hide("kd_ending_archive_overlay"),initial_pack)
