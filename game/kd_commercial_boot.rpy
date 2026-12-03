# Présentation commerciale avant le menu principal.
# Le presplash natif est statique : aucune progression de chargement fictive.
# Tous les effets sont réalisés avec les textures et polices déjà distribuées.

transform kd_boot_reveal(delay=0.0):
    alpha 0.0
    yoffset 10
    pause delay
    ease 0.24 alpha 1.0 yoffset 0

transform kd_boot_studio_motion:
    xalign 0.5
    yalign 0.5
    zoom 1.0
    ease 1.2 zoom 1.025

transform kd_boot_orbit_motion:
    xalign 0.5
    yalign 0.5
    zoom 1.02
    ease 2.3 zoom 1.045

transform kd_boot_eye_reveal:
    alpha 0.0
    ease 0.45 alpha 0.20

transform kd_boot_branch_reveal(delay=0.0):
    alpha 0.0
    pause delay
    ease 0.32 alpha 1.0

init python:
    def kd_boot_font(display=False):
        if preferences.language == "chinese":
            return "fonts/SourceHanSansLite.ttf"
        return "fonts/Rajdhani-SemiBold.ttf" if display else "fonts/Barlow-Regular.ttf"

screen kd_commercial_boot():
    modal True
    zorder 290
    default stage = 0

    # Les trois repères du bas indiquent les cartons, PAS un pourcentage
    # de chargement. Les timers sont indépendants du redessin de l'écran.
    timer 1.2 action SetScreenVariable("stage", 1)
    timer 4.7 action [SetScreenVariable("stage", 2), Play("sound", "audio/sfx_beep.mp3")]
    timer 7.0 action Return("complete")

    add Solid("#040810")

    if stage == 0:
        # Le même visuel que le presplash natif : raccord immédiat.
        add Transform("images/background/cg/bg_studio.png", fit="cover", xysize=(1920, 1080)) at kd_boot_studio_motion
        add Solid("#040810CC") xpos 0 ypos 888 xysize (1920, 192)
        text _("PRÉSENTE"):
            font kd_boot_font(True)
            size 34
            color "#DDEDF4"
            xalign 0.5 ypos 925
            at kd_boot_reveal(0.08)

    elif stage == 1:
        add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) alpha 0.22
        add Solid("#050A14D9")
        add Solid("#79C8E4") xpos 905 ypos 305 xysize (110, 3) at kd_boot_reveal()
        vbox at kd_boot_reveal(0.04):
            xalign 0.5 ypos 348
            xsize 1540
            spacing 34
            text _("ŒUVRE DE FICTION"):
                font kd_boot_font(True)
                size 60
                color "#E7F5FC"
                text_align 0.5 xalign 0.5
            text _("Les personnages, lieux, organisations et événements de cette œuvre sont fictifs. Toute ressemblance avec des personnes ou des faits réels serait purement fortuite."):
                font kd_boot_font()
                size 37
                color "#D2DFE8"
                text_align 0.5 xalign 0.5
                xmaximum 1350
        text "INFINARA":
            font "fonts/Rajdhani-SemiBold.ttf"
            size 26 kerning 7
            color "#7895A6"
            xalign 0.5 ypos 785

    else:
        add Transform("gui/main_menu_kami/bg_orbit.png", fit="cover", xysize=(1920, 1080)) at kd_boot_orbit_motion
        add Solid("#040B14A8")
        add "gui/main_menu_kami/kami_eye.png":
            xalign 0.5 yalign 0.5
            at kd_boot_eye_reveal
        add "gui/main_menu_kami/scanlines.png" alpha 0.12
        add "gui/main_menu_kami/vignette.png" alpha 0.75
        vbox at kd_boot_reveal():
            xalign 0.5 ypos 208
            xsize 1640
            spacing 14
            text "KAMI'S DESIRES":
                font "fonts/Rajdhani-SemiBold.ttf"
                size 126 kerning 5
                color "#F1FAFF"
                outlines [(2, "#081624", 0, 0)]
                xalign 0.5
            add Solid("#74CFE9") xalign 0.5 xysize (180, 3)
            text _("UNE NARRATION EN CONSTANTE ÉVOLUTION"):
                font kd_boot_font(True)
                size 46
                color "#A7E4F6"
                text_align 0.5 xalign 0.5
            text _("Une première histoire gratuite. De nouvelles chronologies, scènes et fins au fil des mises à jour."):
                font kd_boot_font()
                size 31
                color "#E2EDF3"
                text_align 0.5 xalign 0.5
                xmaximum 1450

        # Arborescence abstraite sans noms ni éléments de scénario.
        fixed:
            xpos 460 ypos 660 xysize (1000, 190)
            add Solid("#77D3EF") xpos 0 ypos 94 xysize (1000, 2) at kd_boot_branch_reveal(0.12)
            for i in range(7):
                add Solid("#9EE9FC") xpos (i * 160 + 15) ypos 90 xysize (10, 10) at kd_boot_branch_reveal(0.12 + i * 0.07)
            for j in range(3):
                $ bx = 175 + j * 320
                $ by = 32 if j != 1 else 156
                add Solid("#46819A") xpos bx ypos min(95, by) xsize 2 ysize abs(95 - by) at kd_boot_branch_reveal(0.45 + j * 0.18)
                add Solid("#46819A") xpos bx ypos by xysize (145, 2) at kd_boot_branch_reveal(0.52 + j * 0.18)
                add Solid("#75A8BA") xpos (bx + 145) ypos (by - 3) xysize (8, 8) at kd_boot_branch_reveal(0.60 + j * 0.18)

    # Repères de séquence discrets, sans chiffres de chargement inventés.
    hbox:
        xalign 0.5 ypos 1015
        spacing 8
        for i in range(3):
            add Solid("#8CDDF4" if i <= stage else "#344B5B") xysize (44, 3)

    textbutton _("PASSER L’INTRODUCTION"):
        xpos 1870 ypos 1035
        xanchor 1.0 yanchor 1.0
        background Solid("#081522E0")
        hover_background Solid("#1B3546")
        padding (18, 12)
        text_font kd_boot_font(True)
        text_size 23
        text_color "#C2DCE8"
        text_hover_color "#FFFFFF"
        action Return("skip")

    # Clic, Entrée, Espace, Échap et bouton retour de la manette.
    key "dismiss" action Return("skip")
    key "game_menu" action Return("skip")
    key "K_ESCAPE" action Return("skip")
