################################################################################
## Initialisation
################################################################################

init offset = -1


################################################################################
## Styles de base
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"

style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)


################################################################################
## Écran des dialogues
################################################################################

screen say(who, what):
    # TV: le plateau (3), les bandeaux (5) et le sondage (6) restent sous le dialogue.
    # Hors diffusion, conserver la priorité historique du say screen.
    zorder (20 if renpy.get_screen("kd_news_broadcast") is not None else 0)

    if not kd_trial_say_active():
        use dialogue_punctuation_overlay(what)

    on "show" action [
        Function(start_dialogue_animation, what, who),
        Function(codex_discover_from_text, what),
    ]

    if kd_trial_say_active():
        # HUD fixe, indépendant du roulis et des secousses du plateau.
        $ kd_talker = getattr(store, "kd_trial_card_tag", None)
        $ kd_has_portrait = who is not None and kd_talker not in (None, "kami") and kd_talker in KD_FACE_BOX
        $ kd_talker_color = kd_char_color(kd_talker) if who is not None else "#6595ac"
        $ kd_text_x = 240 if kd_has_portrait else 84
        window:
            id "window"
            style "kd_trial_window"
            background Solid("#081523")
            xalign .5
            yalign 1.0
            xysize (1920, KDTS_DIALOGUE_HEIGHT)
            padding (0, 0)
            add Solid("#314b60", xysize=(1920, 2)) xpos 0 ypos 0
            add Solid(kd_talker_color, xysize=(120, 3)) xpos kd_text_x ypos 0
            if kd_has_portrait:
                add Solid("#243b4d", xysize=(144, 144)) xpos 48 ypos 34
                add kd_face(kd_talker, getattr(store, "kd_trial_exprs", {}).get(kd_talker, "neutre"), 132) xpos 54 ypos 40
                add Solid(kd_talker_color, xysize=(144, 3)) xpos 48 ypos 178
            if who is not None:
                text (who.upper() if isinstance(who, str) else who) id "who" style "kd_trial_who" xpos kd_text_x color kd_talker_color
            text what id "what" style "kd_trial_what":
                xpos kd_text_x
                ypos (74 if who is not None else 42)
                xsize (1800 - kd_text_x)
            add "gui/textbox_arrow.png" xpos 1800 ypos 230 at textbox_arrow_blink
    else:
        window:
            id "window"
            add Solid("#5cd3ff33", xsize=1920, ysize=2) xpos 0 ypos 0
            add Solid("#ffffff18", xsize=420, ysize=1) xpos 260 ypos 28
            add Solid("#5cd3ff55", xsize=4, ysize=120) xpos 194 ypos 80

            if who is not None:
                # Couleur signature du personnage qui parle (nom + liseré).
                $ kd_who_color = kd_name_color(who)
                window:
                    id "namebox"
                    style "namebox"
                    if kd_who_color:
                        text (who.upper() if isinstance(who, str) else who) id "who" color kd_who_color
                    else:
                        text (who.upper() if isinstance(who, str) else who) id "who"
                if kd_who_color:
                    add Solid(kd_who_color) xpos (gui.name_xpos + 60) ypos (gui.name_ypos + gui.namebox_height - 14) xsize (gui.namebox_width - 120) ysize 4

            text what id "what"
            add "gui/textbox_arrow.png" xpos 1760 yalign 0.9 at textbox_arrow_blink

        if not renpy.variant("small"):
            add SideImage() xalign 0.0 yalign 1.0


init python:
    config.character_id_prefixes.append('namebox')

transform textbox_arrow_blink:
    alpha 0.55
    linear 0.85 alpha 1.0
    linear 0.85 alpha 0.55
    repeat

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height
    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    color "#eef7ff"
    outlines [(1, "#050813cc", 0, 1)]
    xalign 0.5
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    color "#e8edf6"
    outlines [(1, "#050813cc", 0, 1)]
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    adjust_spacing False


################################################################################
## Écran de saisie
################################################################################

screen input(prompt):
    style_prefix "input"

    window:
        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


################################################################################
## Écran des choix
################################################################################

# =============================================================================
# Choix mineurs - interface decoupee, distincte des critical choices.
# Aucune texture externe : les formes sont dessinees a la resolution native.
# =============================================================================
# ============================================================================
# Choix mineurs : V5 / bulles libres + portrait sans doublon.
# Les critical choices sont totalement independants (critical_choice.rpy).
# ============================================================================
# Choix mineurs V6 : bulles de BD en SVG, sans fleches uniformes.
# Le critical_choice est defini ailleurs et reste intact.
# ============================================================================
default _minor_choice_original_sprite = None

transform minor_choice_enter(delay=0.0):
    alpha 0.0
    xoffset -75
    pause delay
    parallel:
        easeout 0.22 alpha 1.0
    parallel:
        easeout 0.30 xoffset 0

transform minor_choice_face_enter:
    alpha 0.0
    xoffset 100
    easeout 0.31 alpha 1.0 xoffset 0

transform minor_choice_face_idle:
    subpixel True
    yoffset 0
    ease 2.25 yoffset -3
    ease 2.25 yoffset 0
    repeat

transform minor_choice_hover(tilt=0.0):
    subpixel True
    rotate tilt
    rotate_pad False
    on idle:
        easeout 0.10 zoom 1.0 xoffset 0
    on hover:
        easeout 0.12 zoom 1.028 xoffset 15

init python:
    # Les textures SVG sont antialias et permettent des silhouettes vraiment
    # differenciees, contrairement aux anciennes fleches polygonales.
    MINOR_CHOICE_VARIANTS = ("slash", "ribbon", "fracture", "fold")
    MINOR_CHOICE_BASE_WIDTHS = (770, 950, 735, 880)
    MINOR_CHOICE_OFFSETS = (0, 58, 104, 30)
    MINOR_CHOICE_TILTS = (-2.2, 1.7, -1.5, 1.3)

    def minor_choice_width(index, caption):
        minimum = MINOR_CHOICE_BASE_WIDTHS[index % 4]
        estimated = len(caption) * 12 + 210
        return min(1000, max(minimum, estimated))

    def minor_choice_height(caption):
        return 146 if len(caption) > 72 else (128 if len(caption) > 48 else 116)

    def minor_choice_font_size(caption):
        return 27 if len(caption) > 70 else (30 if len(caption) > 44 else 36)

    def minor_choice_image(index, hovered, width, height):
        name = MINOR_CHOICE_VARIANTS[index % 4]
        state = "hover" if hovered else "idle"
        filename = "gui/choice_v6/%s_%s.svg" % (name, state)
        return Transform(filename, xsize=width, ysize=height, fit="fill")

    def minor_choice_face():
        expr = getattr(store, "minor_choice_noam_expression", "reflexion")
        if expr not in NOAM_EXPRESSIONS:
            expr = "reflexion"
        # La derniere expression et le clignement yeux_ferme sont conserves.
        sprite = Transform(
            Crop((130, 3, 345, 500), noam_expression(expr)),
            zoom=2.02)
        # Le SVG de masque rendait le portrait entierement invisible dans
        # Ren'Py 8.3.7. Laisser le sprite transparent natif : sa partie basse
        # sort de l'ecran, sans coupe visible ni AlphaMask fragile.
        return sprite

    def minor_choice_suspend_original():
        # Masquage temporaire, sans modifier char_state / group_members.
        if store._minor_choice_original_sprite is not None:
            return
        state = getattr(store, "char_state", {}).get("noam", {})
        layer = state.get("layer", "master")
        if not renpy.showing("noam", layer=layer):
            return
        attrs = renpy.get_attributes("noam", layer=layer) or ()
        expr = next((a for a in attrs if a in NOAM_EXPRESSIONS),
                    state.get("expr", "neutre"))
        if expr not in NOAM_EXPRESSIONS:
            expr = "neutre"
        zorders = dict(renpy.get_zorder_list(layer))
        store._minor_choice_original_sprite = (
            layer, expr,
            zorders.get("noam", state.get("zorder", 0)))
        renpy.hide("noam", layer=layer)

    def minor_choice_restore_original():
        saved = store._minor_choice_original_sprite
        if saved is None:
            return
        store._minor_choice_original_sprite = None
        layer, expr, zorder = saved
        if renpy.showing("noam", layer=layer):
            return
        # NE PAS reutiliser get_at_list : la liste capturee peut contenir
        # des transforms d'autofocus et un ancien placement de camera.
        # La source de verite est char_state, actualisee par showGroup.
        state = getattr(store, "char_state", {}).get("noam", {})
        x = state.get("x", getattr(store, "char_pos", {}).get("noam", 0.5))
        y = state.get("y", 1.0)
        expr = state.get("expr", expr)
        if expr not in NOAM_EXPRESSIONS:
            expr = "neutre"
        renpy.show("noam " + expr, tag="noam", layer=layer,
                   at_list=[char_group_place(x, y)], zorder=zorder)

# Fondu de sortie applique a TOUT le menu (voile, portrait et choix).
# Ren'Py conserve le displayable pendant l'animation de hide.
transform minor_choice_screen_fade:
    on show:
        alpha 1.0
    on hide:
        linear 0.30 alpha 0.0
    on replace:
        linear 0.30 alpha 0.0

screen choice(items):
    style_prefix "choice"
    modal True
    zorder 110

    on "show" action Function(minor_choice_suspend_original)
    on "hide" action Function(minor_choice_restore_original)
    on "replaced" action Function(minor_choice_restore_original)

    fixed:
        at minor_choice_screen_fade
        # Le Solid sans dimensions pouvait se retrouver avec une zone de rendu
        # nulle dans ce screen. Forcer une couche pleine resolution.
        # Le voile est dessine AVANT les reponses et le portrait de Noam.
        add Solid("#050913b8", xsize=1920, ysize=1080) xpos 0 ypos 0

        # Ombre de portrait localisee, sans la grande plaque polygonale noire.
        add "gui/choice_v6/portrait_shadow.svg" xpos 1218 ypos 229

        # Le portrait reste libre : meme cadrage que V5, sans cadre ni coupure.
        fixed:
            xpos 1285
            ypos 139
            xsize 635
            ysize 941
            at minor_choice_face_enter
            add minor_choice_face() xpos 0 ypos 0 at minor_choice_face_idle

        # Les options s'etagent sous le visage de l'interlocuteur.
        # Un defilement apparait naturellement pour les menus plus longs.
        $ minor_count = len(items)
        $ minor_visible = min(minor_count, 5)
        $ minor_top = {1: 687, 2: 595, 3: 502, 4: 395, 5: 290}[minor_visible]

        viewport:
            xpos 401
            ypos minor_top
            xsize 1160
            ysize min(145 * minor_count + 20, 778)
            mousewheel True
            draggable True
            vbox:
                spacing 7
                for idx, i in enumerate(items):
                    $ minor_width = minor_choice_width(idx, i.caption)
                    $ minor_height = minor_choice_height(i.caption)
                    fixed:
                        xsize 1130
                        ysize minor_height + 10
                        xoffset MINOR_CHOICE_OFFSETS[idx % 4]
                        at minor_choice_enter(0.07 + idx * 0.055)
                        textbutton i.caption:
                            action i.action
                            style "choice_button"
                            xsize minor_width
                            ysize minor_height
                            padding (47, 22, 130, 17)
                            background minor_choice_image(idx, False, minor_width, minor_height)
                            hover_background minor_choice_image(idx, True, minor_width, minor_height)
                            insensitive_background minor_choice_image(idx, False, minor_width, minor_height)
                            text_style "choice_button_text"
                            text_size minor_choice_font_size(i.caption)
                            at minor_choice_hover(MINOR_CHOICE_TILTS[idx % 4])

style choice_button is default:
    focus_mask True

style choice_button_text is default:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 36
    color "#f8fcff"
    hover_color "#07111a"
    insensitive_color "#99a9b7"
    outlines []
    text_align 0.0


################################################################################
## Menu rapide
################################################################################

default quick_menu = False
default quick_menu_open = False

# Échap ouvre désormais le panneau système dédié plutôt que la page de
# sauvegarde Ren'Py par défaut.
define _game_menu_screen = "system_menu"

label after_load:
    $ quick_menu = False
    $ quick_menu_open = False
    $ lock_nsfw_content()
    $ migrate_known_character_names_from_save()
    $ kd_ending_migrate()
    $ start_stat_xp_load_cooldown()
    return

init python:
    # Le menu rapide n'est plus un overlay du jeu. On retire aussi son nom
    # pour les anciennes sauvegardes ou sessions qui l'auraient déjà ajouté.
    if "quick_menu" in config.overlay_screens:
        config.overlay_screens.remove("quick_menu")

screen quick_menu():
    # Écran volontairement vide pour préserver la compatibilité des appels
    # historiques sans réafficher de contrôle pendant la partie.
    null

# Raccourci H disponible pendant le jeu, y compris dans les écrans
# d'exploration modaux. La priorité élevée évite que ces écrans
# interceptent le clavier avant le raccourci global.
screen history_hotkey():
    zorder 1000

    if (not main_menu
            and not renpy.get_screen("history")
            and not renpy.get_screen("system_menu")
            and not renpy.get_screen("input")):
        key "K_h" action ShowMenu("history")


init python:
    if "history_hotkey" not in config.overlay_screens:
        config.overlay_screens.append("history_hotkey")


################################################################################
## Navigation
################################################################################

transform navigation_in:
    alpha 0.0
    xoffset -25
    easeout 0.30 alpha 1.0 xoffset 0

transform system_menu_panel_in:
    alpha 0.0
    xoffset 45
    easeout 0.35 alpha 1.0 xoffset 0

transform system_menu_noam:
    xalign 0.235
    yalign 1.0
    zoom 1.12
    alpha 0.0
    xoffset -55
    easeout 0.42 alpha 1.0 xoffset 0
    block:
        ease 2.6 yoffset -6
        ease 2.6 yoffset 0
        repeat

transform system_menu_scan:
    alpha 0.10
    yoffset -1080
    linear 8.0 yoffset 1080
    repeat


style system_menu_button is button:
    xsize 700
    ysize 68
    padding (24, 0, 24, 0)
    background Fixed(
        Solid("#07131de8"),
        Solid("#17364a", xsize=5),
        Solid("#ffffff0d", ysize=1),
        Solid("#5cd3ff22", ysize=2, yalign=1.0),
    )
    hover_background Fixed(
        Solid("#0c2637f5"),
        Solid("#5cd3ff", xsize=7),
        Solid("#5cd3ff44", ysize=2),
        Solid("#5cd3ff", ysize=3, yalign=1.0),
    )
    selected_background Fixed(
        Solid("#0c2637f5"),
        Solid("#5cd3ff", xsize=7),
        Solid("#5cd3ff44", ysize=2),
        Solid("#5cd3ff", ysize=3, yalign=1.0),
    )

style system_menu_button_index is text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 19
    color "#3a7a90"
    hover_color "#8de7ff"
    selected_color "#8de7ff"
    kerning 2.0
    yalign 0.5

style system_menu_button_label is text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 31
    color "#a9c7d4"
    hover_color "#ffffff"
    selected_color "#ffffff"
    kerning 2.5
    yalign 0.5

style system_menu_resume is button:
    xsize 250
    ysize 54
    background Solid("#07131dcc")
    hover_background Solid("#0c3044f5")
    padding (18, 8, 18, 8)

style system_menu_resume_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 22
    color "#6e9aad"
    hover_color "#ffffff"
    kerning 1.5
    xalign 0.5
    yalign 0.5


screen system_menu():
    tag menu
    modal True

    default focused_item = 0
    $ system_details = (
        _("Créer une sauvegarde de votre progression actuelle."),
        _("Reprendre l'histoire depuis une sauvegarde existante."),
        _("Régler l'affichage, le texte, le son et les contrôles."),
        _("Voir les succès découverts et ceux encore verrouillés."),
        _("Parcourir les jours, embranchements et choix du récit."),
        _("Interrompre la partie et retourner au menu principal."),
        _("Fermer complètement Kami's Desires."),
    )

    key "game_menu" action Return()

    add gui.game_menu_background
    add Solid("#02070ce8")
    add Solid("#071c2a88", xsize=850)
    add Solid("#5cd3ff18", xsize=2) xpos 840
    add Solid("#5cd3ff12", ysize=2) ypos 116
    add "gui/main_menu_kami/scanlines.png" at system_menu_scan
    add "gui/main_menu_kami/vignette.png" alpha 0.68

    # Échos graphiques du menu de référence, adaptés à l'interface KAMI.CORE.
    text _("SYSTEM"):
        font "fonts/Rajdhani-SemiBold.ttf"
        size 190
        color "#5cd3ff0b"
        kerning 12
        xpos 705
        ypos -35
    text "NOAM // {}".format(kd_tr("Harmonie").upper()):
        font "fonts/Rajdhani-SemiBold.ttf"
        size 22
        color "#5cd3ff99"
        kerning 5
        xpos 72
        ypos 58
    text _("KAMI.CORE  /  INTERFACE LOCALE"):
        font "fonts/Barlow-Light.ttf"
        size 17
        color "#416e81"
        kerning 3
        xpos 72
        ypos 91

    add Transform("gui/main_menu_kami/glyph_kami.png", size=(510, 510), matrixcolor=TintMatrix("#1d7899")):
        xpos 155
        ypos 270
        alpha 0.08

    # L'expression dynamique de Noam cligne naturellement avec yeux_ferme.
    add "noam reflexion" at system_menu_noam

    frame:
        xpos 875
        ypos 112
        xsize 930
        ysize 850
        background Fixed(
            Solid("#050b12e8"),
            Solid("#5cd3ff55", xsize=2),
            Solid("#ffffff10", ysize=1),
            Solid("#5cd3ff22", ysize=2, yalign=1.0),
        )
        padding (70, 38, 70, 34)
        at system_menu_panel_in

        fixed:
            text _("MENU SYSTÈME"):
                font "fonts/Rajdhani-SemiBold.ttf"
                size 52
                color "#e6f7ff"
                kerning 6
                xpos 0
                ypos 0
            text _("PAUSE // ACCÈS LOCAL"):
                font "fonts/Barlow-Light.ttf"
                size 18
                color "#5cd3ff"
                kerning 4
                xpos 3
                ypos 58
            add Solid("#5cd3ff66") xpos 0 ypos 92 xsize 790 ysize 2

            vbox:
                xpos 45
                ypos 114
                spacing 8

                button:
                    style "system_menu_button"
                    selected focused_item == 0
                    hovered SetScreenVariable("focused_item", 0)
                    action ShowMenu("save")
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "01" style "system_menu_button_index"
                        text _("SAUVEGARDER") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 1
                    hovered SetScreenVariable("focused_item", 1)
                    action ShowMenu("load")
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "02" style "system_menu_button_index"
                        text _("CHARGER") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 2
                    hovered SetScreenVariable("focused_item", 2)
                    action ShowMenu("preferences")
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "03" style "system_menu_button_index"
                        text _("OPTIONS / PRÉFÉRENCES") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 3
                    hovered SetScreenVariable("focused_item", 3)
                    action ShowMenu("succes_menu")
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "04" style "system_menu_button_index"
                        text _("SUCCÈS") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 4
                    hovered SetScreenVariable("focused_item", 4)
                    action ShowMenu("roadmap_menu")
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "05" style "system_menu_button_index"
                        text _("ROADMAP") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 5
                    hovered SetScreenVariable("focused_item", 5)
                    action MainMenu(confirm=True)
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "06" style "system_menu_button_index"
                        text _("MENU PRINCIPAL") style "system_menu_button_label"

                button:
                    style "system_menu_button"
                    selected focused_item == 6
                    hovered SetScreenVariable("focused_item", 6)
                    action Quit(confirm=True)
                    hbox:
                        yalign 0.5
                        spacing 22
                        text "07" style "system_menu_button_index"
                        text _("QUITTER LE JEU") style "system_menu_button_label"

            text system_details[focused_item]:
                font "fonts/Barlow-Light.ttf"
                size 19
                color "#6f96a8"
                xpos 48
                ypos 738
                xmaximum 690

    textbutton _("REPRENDRE  ·  ÉCHAP"):
        style "system_menu_resume"
        xpos 72
        ypos 972
        action Return()

    text _("NAVIGATION  ↑ ↓   //   CONFIRMER  ENTRÉE"):
        font "fonts/Rajdhani-SemiBold.ttf"
        size 17
        color "#3f6c7e"
        kerning 2
        xpos 1465
        ypos 1018
        xanchor 1.0

screen navigation():

    vbox:
        style_prefix "navigation"
        at navigation_in

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Nouvelle partie") action Start()

        textbutton _("Sauvegarder") sensitive not main_menu action ShowMenu("save")
        textbutton _("Charger") action ShowMenu("load")
        textbutton _("Options / Préférences") action ShowMenu("preferences")
        textbutton _("Succès") action ShowMenu("succes_menu")
        textbutton _("Roadmap") action ShowMenu("roadmap_menu")

        if main_menu:
            textbutton _("Content Previews / Aperçus") action ShowMenu("content_preview_hub")

        if _in_replay:
            textbutton _("Fin de la rediffusion") action EndReplay(confirm=True)
        elif not main_menu:
            textbutton _("Menu principal") action MainMenu()

        if renpy.variant("pc"):
            textbutton _("Quitter le jeu") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"
    selected_color "#5cd3ff"
    size 30


################################################################################
## Menu principal
################################################################################

screen main_menu():
    tag menu

    add gui.main_menu_background

    frame:
        style "main_menu_frame"

    use navigation

    if gui.show_name:
        vbox:
            style "main_menu_vbox"
            text "[config.name!t]":
                style "main_menu_title"
            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True
    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


################################################################################
## Menu de jeu
################################################################################

transform game_menu_content_in:
    alpha 0.0
    yoffset 18
    easeout 0.28 alpha 1.0 yoffset 0

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):
    style_prefix "game_menu"

    # Fond sombre unifié
    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    # Voile sombre par-dessus le fond
    add Solid("#080d12cc")
    add Solid("#5cd3ff22", ysize=2) ypos 118
    add Solid("#ffffff10", ysize=1) ypos 176
    text _("KAMI.CORE // ARCHIVES DU CONCLAVE"):
        style "game_menu_meta"
        xpos 74
        ypos 126

    frame:
        style "game_menu_outer_frame"

        hbox:

            # Colonne navigation
            frame:
                style "game_menu_navigation_frame"

                # Ligne verticale de séparation
                frame:
                    background Solid("#122030")
                    xsize 1
                    yfill True
                    xalign 1.0

            frame:
                style "game_menu_content_frame"
                at game_menu_content_in

                if scroll == "viewport":
                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True
                        vbox:
                            spacing spacing
                            transclude

                elif scroll == "vpgrid":
                    vpgrid:
                        cols 1
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True
                        spacing spacing
                        transclude

                else:
                    transclude

    use navigation

    textbutton _("Retour"):
        style "return_button"
        action If(main_menu, ShowMenu("main_menu"), Return())

    label title

    if main_menu:
        key "game_menu" action NullAction()


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar
style game_menu_label is gui_label
style game_menu_label_text is gui_label_text
style game_menu_meta is gui_text
style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180
    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size gui.title_text_size
    color "#daeaf5"
    yalign 0.5
    outlines [(2, "#03070dcc", 0, 1)]

style game_menu_meta:
    font "fonts/Barlow-Light.ttf"
    size 18
    color "#3a7a90"
    kerning 4.0

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


################################################################################
## À propos
################################################################################

screen about():
    tag menu

    use game_menu(_("À propos"), scroll="viewport"):
        style_prefix "about"

        vbox:
            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            text kd_evo("about_intro")
            text kd_evo("about_body")
            null height 18
            text _("ŒUVRE DE FICTION")
            text _("Les personnages, lieux, organisations et événements de cette œuvre sont fictifs. Toute ressemblance avec des personnes ou des faits réels serait purement fortuite.")
            textbutton kd_evo("about") style "kd_evolution_button" action Show("kd_evolution_information")
            null height 20

            text _("Conçu avec {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#daeaf5"

style about_text:
    font "fonts/Barlow-Light.ttf"
    color "#8aacbc"


################################################################################
## Sauvegarde et chargement
################################################################################

screen save():
    tag menu
    use file_slots(_("Sauvegarde"))

screen load():
    tag menu
    use file_slots(_("Charger"))

screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Sauvegardes automatiques"), quick=_("Sauvegardes rapides"))

    use game_menu(title):

        fixed:
            order_reverse True

            button:
                style "page_label"
                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                yalign 0.5
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A %d %B %Y, %H:%M"), empty=_("emplacement vide")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            vbox:
                style_prefix "page"
                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5
                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Uploader Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Télécharger Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text
style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    font "fonts/Barlow-Light.ttf"
    color "#8aacbc"
    textalign 0.5
    layout "subtitle"
    hover_color "#a8d8ea"

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"

style slot_button:
    properties gui.button_properties("slot_button")
    background Fixed(
        Solid("#0a1a2add"),
        Solid("#5cd3ff22", xsize=3),
        Solid("#ffffff10", ysize=1),
    )
    hover_background Fixed(
        Solid("#0d2535ee"),
        Solid("#5cd3ff", xsize=4),
        Solid("#5cd3ff66", ysize=2),
    )

style slot_button_text:
    properties gui.text_properties("slot_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#2a5a7a"
    hover_color "#8aacbc"


################################################################################
## Préférences
################################################################################

screen preferences():
    tag menu

    use game_menu(_("Préférences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):
                    vbox:
                        style_prefix "radio"
                        label _("Affichage")
                        textbutton _("Fenêtre")     action Preference("display", "window")
                        textbutton _("Plein écran") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Avance rapide")
                    textbutton _("Texte non lu")    action Preference("skip", "toggle")
                    textbutton _("Après les choix") action Preference("after choices", "toggle")
                    textbutton _("Transitions")     action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "check"
                    label _("Accessibilité")
                    textbutton _("Animations de dialogue") action ToggleField(persistent, "dialogue_animations")
                    textbutton _("Caméra libre (souris)") action ToggleField(persistent, "cinema_mouse_follow")

                vbox:
                    style_prefix "radio"
                    label _("Langue")
                    # Les sigles restent lisibles avec les polices latines
                    # comme avec la police chinoise allégée.
                    textbutton "FR"  text_font "fonts/Barlow-Light.ttf" action Language(None)
                    textbutton "EN"  text_font "fonts/Barlow-Light.ttf" action Language("english")
                    textbutton "ZH"  text_font "fonts/Barlow-Light.ttf" action Language("chinese")
                    textbutton "PT"  text_font "fonts/Barlow-Light.ttf" action Language("portuguese")

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:
                    label _("Vitesse du texte")
                    bar value Preference("text speed")

                    label _("Avance automatique")
                    bar value Preference("auto-forward time")

                vbox:
                    if config.has_music:
                        label _("Volume de la musique")
                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:
                        label _("Volume des sons")
                        hbox:
                            bar value Preference("sound volume")
                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)

                    if config.has_voice:
                        label _("Volume des voix")
                        hbox:
                            bar value Preference("voice volume")
                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing
                        textbutton _("Couper tous les sons"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox
style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox
style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox
style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox
style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#3a9fca"
    size 30

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"
    background Solid("#07111c55")
    hover_background Solid("#0d253599")

style radio_button_text:
    properties gui.text_properties("radio_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"
    selected_color "#5cd3ff"

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"
    background Solid("#07111c55")
    hover_background Solid("#0d253599")

style check_button_text:
    properties gui.text_properties("check_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"
    selected_color "#5cd3ff"

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15
    background Solid("#07111c55")
    hover_background Solid("#0d253599")

style slider_button_text:
    properties gui.text_properties("slider_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"

style slider_vbox:
    xsize 675

style slider_label_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#3a9fca"
    size 28
    yalign 1.0


################################################################################
## Historique
################################################################################

screen history():
    tag menu
    predict False

    use game_menu(_("Historique"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):
        style_prefix "history"

        for h in _history_list:
            window:
                has fixed:
                    yfit True

                if h.who:
                    label h.who:
                        style "history_name"
                        substitute False
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("L'historique des dialogues est vide.")


define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

style history_window is empty
style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text
style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#5cd3ff"
    size 32

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")
    font "fonts/Barlow-Light.ttf"
    color "#6a9aaa"

style history_label:
    xfill True

style history_label_text:
    xalign 0.5
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#2a5a7a"


################################################################################
## Aide
################################################################################

screen help():
    tag menu
    default device = "keyboard"

    use game_menu(_("Aide"), scroll="viewport"):
        style_prefix "help"

        vbox:
            spacing 23

            hbox:
                textbutton _("Clavier") action SetScreenVariable("device", "keyboard")
                textbutton _("Souris")  action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Manette") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():
    hbox:
        label _("Entrée")
        text _("Avance dans les dialogues et active l'interface.")
    hbox:
        label _("Espace")
        text _("Avance dans les dialogues sans effectuer de choix.")
    hbox:
        label _("Flèches directionnelles")
        text _("Permet de se déplacer dans l'interface.")
    hbox:
        label _("Echap.")
        text _("Ouvre le menu du jeu.")
    hbox:
        label _("Ctrl")
        text _("Fait défiler les dialogues tant que la touche est pressée.")
    hbox:
        label _("Tab")
        text _("Active ou désactive les «sauts des dialogues».")
    hbox:
        label _("Page Haut")
        text _("Retourne au précédent dialogue.")
    hbox:
        label _("Page Bas")
        text _("Avance jusqu'au prochain dialogue.")
    hbox:
        label "H"
        text _("Cache l'interface utilisateur.")
    hbox:
        label "S"
        text _("Prend une capture d'écran.")
    hbox:
        label "V"
        text _("Active la {a=https://www.renpy.org/l/voicing}{size=24}vocalisation automatique{/size}{/a}.")
    hbox:
        label "Shift+A"
        text _("Ouvre le menu d'accessibilité.")


screen mouse_help():
    hbox:
        label _("Bouton gauche")
        text _("Avance dans les dialogues et active l'interface.")
    hbox:
        label _("Bouton central")
        text _("Cache l'interface utilisateur.")
    hbox:
        label _("Bouton droit")
        text _("Ouvre le menu du jeu.")
    hbox:
        label _("Molette vers le haut")
        text _("Retourne au précédent dialogue.")
    hbox:
        label _("Molette vers le bas")
        text _("Avance jusqu'au prochain dialogue.")


screen gamepad_help():
    hbox:
        label _("Stick gauche\nD-pad")
        text _("Déplace le curseur dans les PnC, l'exploration, les menus et les mini-jeux.")
    hbox:
        label _("A/Bouton du bas")
        text _("Clique, maintient ou glisse avec le curseur.")
    hbox:
        label _("X/Bouton gauche")
        text _("Effectue un clic secondaire quand une interface l'utilise.")
    hbox:
        label _("R1")
        text _("Accélère le déplacement du curseur.")
    hbox:
        label _("Gâchettes")
        text _("Fait défiler les listes et panneaux.")
    hbox:
        label _("A/Bouton du bas")
        text _("Avance dans les dialogues et active l'interface.")
    hbox:
        label _("D-pad")
        text _("Navigue aussi dans les interfaces Ren'Py classiques.")
    hbox:
        label _("Start, Guide, B/Bouton droit")
        text _("Ouvre le menu du jeu.")
    hbox:
        label _("Y/Bouton du haut")
        text _("Cache l'interface utilisateur.")
    textbutton _("Calibrage") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0
    font "fonts/Rajdhani-SemiBold.ttf"
    color "#3a9fca"

style help_text:
    font "fonts/Barlow-Light.ttf"
    color "#8aacbc"


################################################################################
## Confirmation
################################################################################

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        background Solid("#080d12f0")

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Oui") action yes_action
                textbutton _("Non") action no_action

    key "game_menu" action NullAction()


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame(["gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    font "fonts/Barlow-Light.ttf"
    color "#8aacbc"

style confirm_button:
    properties gui.button_properties("confirm_button")
    background Solid("#0a1a2a")
    hover_background Solid("#0d2535")

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#daeaf5"
    selected_color "#5cd3ff"


################################################################################
## Indicateur d'avance rapide
################################################################################

screen skip_indicator():
    zorder 100
    style_prefix "skip"

    frame:
        hbox:
            spacing 9
            text _("Avance rapide")
            text ">" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text ">" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text ">" at delayed_blink(0.4, 1.0) style "skip_triangle"


transform delayed_blink(delay, cycle):
    alpha .5
    pause delay
    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size
    font "fonts/Barlow-Light.ttf"
    color "#2a6a8a"

style skip_triangle:
    font "DejaVuSans.ttf"
    color "#3a9fca"


################################################################################
## Notification système
################################################################################

screen notify(message):
    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        hbox:
            spacing 12
            yalign 0.5
            add Solid("#5cd3ff", xsize=5, ysize=34)
            text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        xoffset 22
        easeout .25 alpha 1.0 xoffset 0
    on hide:
        easein .35 alpha 0.0 xoffset 22


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos
    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")
    font "fonts/Barlow-Light.ttf"
    color "#8aacbc"


################################################################################
## Gain d'argument
################################################################################

# Alias pour les sauvegardes qui contiennent encore cet écran.
screen argument_unlock(argument_name):
    timer .01 action Hide("argument_unlock")


################################################################################
## Mode NVL
################################################################################

screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        if gui.nvl_height:
            vpgrid:
                cols 1
                yinitial 1.0
                use nvl_dialogue(dialogue)
        else:
            use nvl_dialogue(dialogue)

        for i in items:
            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):
    for d in dialogue:
        window:
            id d.window_id
            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:
                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default
style nvl_label is say_label
style nvl_dialogue is say_dialogue
style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True
    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")
    font "fonts/Barlow-Light.ttf"
    idle_color "#3a7a90"
    hover_color "#a8d8ea"


################################################################################
## Bulles de dialogue
################################################################################

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "bubble_namebox"
                text who:
                    id "who"

        text what:
            id "what"

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#5cd3ff"
    font "fonts/Rajdhani-SemiBold.ttf"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#c8dde8"
    font "fonts/Barlow-Light.ttf"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },
    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },
    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },
    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },
    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left"  : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left"     : (0, 22, 0, 0),
    "top_right"    : (0, 22, 0, 0),
    "thought"      : (0, 0, 0, 0),
}


################################################################################
## Variantes mobiles
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675


style window:
    variant "small"
    background "gui/phone/textbox.png"

style choice_panel:
    variant "small"
    xsize 1760
    yalign 0.5
    padding (60, 34, 60, 40)

style choice_vbox:
    variant "small"
    spacing 14

style choice_header:
    variant "small"
    size 32

style choice_button:
    variant "small"
    xsize 1640
    yminimum 84
    padding (40, 16, 40, 16)

style choice_button_text:
    variant "small"
    size 42

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900

transform memory_fade(duration_in=1.5, hold=2.2, duration_out=1.5):
    xalign 0.5
    yalign 0.5
    fit "cover"

    alpha 0.0
    zoom 1.035
    matrixcolor SaturationMatrix(0.0)

    parallel:
        ease duration_in alpha 1.0
        pause hold
        ease duration_out alpha 0.0

    parallel:
        ease (duration_in + hold + duration_out) zoom 1.0
