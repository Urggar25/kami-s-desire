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
            textbutton kd_ending_ui("branch") style "kd_ending_menu_button" sensitive kd_ending_has_checkpoint(entry["choice"]) action kd_ending_load_action(entry["choice"])
            textbutton kd_ending_ui("archives") style "kd_ending_menu_button" action Show("kd_ending_archive_overlay")
            textbutton kd_ending_ui("map") style "kd_ending_menu_button" action ShowMenu("roadmap_menu")
        hbox:
            xalign .5 ypos 805 spacing 18
            if button_text:
                textbutton kd_ending_ui("continue") style "kd_ending_menu_button" action Return(True)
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

# Le même contenu est utilisé dans le menu bonus et l'overlay de conclusion.
screen kd_ending_archive_body(back_action):
    default selected_id = None
    default pack_filter = "doppelganger_routes" if kd_dlc_unlocked("doppelganger_routes") else None
    default hint_open = False
    $ entries = kd_ending_catalog(pack_filter)
    $ count = sum(1 for entry in entries if kd_ending_known(entry["id"]))
    $ selected = KD_ENDINGS.get(selected_id)
    $ visited_checkpoints = [row for row in KD_ENDING_CHECKPOINTS if kd_ending_has_checkpoint(row[0]) and (pack_filter or row[0].startswith("j20_"))]
    add Solid("#05101c")
    add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920,1080), alpha=.16)
    add "gui/main_menu_kami/scanlines.png" alpha .14
    add Solid("#6ed7e8", xsize=6, ysize=74) xpos 72 ypos 44
    text "KAMI.CORE // ARCHIVES" xpos 94 ypos 42 size 20 color "#80b5c8" font "fonts/Barlow-Light.ttf"
    text kd_ending_ui("archives") xpos 94 ypos 69 size 48 color "#f2f8fc" font "fonts/Rajdhani-SemiBold.ttf"
    hbox:
        xpos 96 ypos 144 spacing 16
        textbutton kd_ending_ui("free") style "bonus_filter_button" xsize 240 selected pack_filter is None action [SetLocalVariable("pack_filter", None), SetLocalVariable("selected_id", None), SetLocalVariable("hint_open", False)]
        if kd_dlc_unlocked("doppelganger_routes"):
            textbutton kd_ending_ui("pack") style "bonus_filter_button" xsize 240 selected pack_filter == "doppelganger_routes" action [SetLocalVariable("pack_filter", "doppelganger_routes"), SetLocalVariable("selected_id", None), SetLocalVariable("hint_open", False)]
        else:
            text kd_ending_ui("dlc_locked") size 24 color "#718b9c" yalign .5
        textbutton kd_ending_ui("checkpoints") style "bonus_filter_button" xsize 300 action [SetLocalVariable("selected_id", None), SetLocalVariable("hint_open", False)]
    text ("%02d / %02d" % (count, len(entries))) xpos 1790 ypos 68 xanchor 1.0 size 44 color "#8ce1d2" font "fonts/Rajdhani-SemiBold.ttf"
    add Solid("#233d4b", xsize=510, ysize=5) xpos 1280 ypos 126
    if entries and count:
        add Solid("#82dac9", xsize=max(1, int(510*count/float(len(entries)))), ysize=5) xpos 1280 ypos 126
    if entries and count == len(entries):
        text kd_ending_ui("all") xpos 1790 ypos 140 xanchor 1.0 size 22 color "#8ce1d2"
    vpgrid:
        xpos 94 ypos 221 xysize (1134, 735)
        cols 3
        spacing 15
        draggable True
        mousewheel True
        scrollbars "vertical"
        for entry in entries:
            $ known = kd_ending_known(entry["id"])
            button:
                xysize (352, 166)
                padding (0, 0)
                background Solid("#122332" if known else "#0a1724")
                hover_background Solid("#213c4c")
                selected_background Solid("#28505c")
                selected selected_id == entry["id"]
                action [SetLocalVariable("selected_id", entry["id"]), SetLocalVariable("hint_open", False)]
                fixed:
                    if known:
                        add Transform(kd_ending_art(entry), fit="cover", xysize=(352, 166), alpha=.60)
                        add Solid("#07111dc9", xsize=352, ysize=64) ypos 102
                    else:
                        add Solid("#1e3442", xsize=2, ysize=166)
                        text "KAMI.CORE" size 26 color "#304958" align (.5,.42)
                    text (kd_ending_ui("free") if not entry["pack"] else "%s %02d" % (kd_ending_ui("ending"), entry["number"])) xpos 14 ypos 11 size 21 color ("#a5e5d9" if known else "#668696") font "fonts/Rajdhani-SemiBold.ttf"
                    text (kd_ending_title(entry) if known else kd_ending_ui("sealed")) xpos 14 ypos 113 xmaximum 324 size 25 color ("#f0f7fa" if known else "#7793a4") font "fonts/Rajdhani-SemiBold.ttf"
    frame:
        xpos 1260 ypos 221 xysize (565, 735)
        background Solid("#0d2030")
        padding (24, 24)
        vbox:
            spacing 18
            if selected and selected in entries:
                $ known = kd_ending_known(selected["id"])
                if known:
                    add Transform(kd_ending_art(selected), fit="cover", xysize=(517, 245))
                    text kd_ending_title(selected) size 40 color "#edf7fa" font "fonts/Rajdhani-SemiBold.ttf" xmaximum 517
                    text kd_ending_code(selected) size 23 color "#8ce1d2"
                    textbutton kd_ending_ui("replay") style "bonus_filter_button" xfill True sensitive kd_ending_has_checkpoint("replay_"+selected["id"]) action kd_ending_load_action("replay_"+selected["id"])
                    textbutton kd_ending_ui("branch") style "bonus_filter_button" xfill True sensitive kd_ending_has_checkpoint(selected["choice"]) action kd_ending_load_action(selected["choice"])
                    if not kd_ending_has_checkpoint("replay_"+selected["id"]) or not kd_ending_has_checkpoint(selected["choice"]):
                        text kd_ending_ui("no_save") size 23 color "#94aab6" xmaximum 517
                else:
                    text kd_ending_ui("sealed") size 38 color "#8aa9b9" font "fonts/Rajdhani-SemiBold.ttf"
                    textbutton kd_ending_ui("hide_hint" if hint_open else "hint") style "bonus_filter_button" action ToggleLocalVariable("hint_open")
                    if hint_open:
                        text kd_ending_hint(selected) size 25 color "#b3c9d4" xmaximum 517
                        if kd_ending_has_checkpoint(selected["choice"]):
                            textbutton kd_ending_ui("branch") style "bonus_filter_button" xfill True action kd_ending_load_action(selected["choice"])
            else:
                text kd_ending_ui("checkpoints") size 34 color "#8aa9b9" font "fonts/Rajdhani-SemiBold.ttf"
                if visited_checkpoints:
                    viewport:
                        xysize (510, 600)
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 8
                            for row in visited_checkpoints:
                                textbutton kd_ending_checkpoint_title(row[0]) style "bonus_filter_button" xsize 470 text_size 23 action kd_ending_load_action(row[0])
                else:
                    text kd_ending_ui("no_save") size 25 color "#adc6d4" xmaximum 517
    textbutton kd_ending_ui("back") style "bonus_footer_button" xpos 95 ypos 985 action back_action

screen kd_ending_archive():
    tag menu
    modal True
    zorder 199
    key "game_menu" action ShowMenu("bonus_content_menu")
    use kd_ending_archive_body(ShowMenu("bonus_content_menu"))

screen kd_ending_archive_overlay():
    modal True
    zorder 199
    key "game_menu" action Hide("kd_ending_archive_overlay")
    use kd_ending_archive_body(Hide("kd_ending_archive_overlay"))
