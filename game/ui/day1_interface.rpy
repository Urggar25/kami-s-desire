# Regroupement de modules d'une même fonctionnalité. Les noms publics sont conservés.

# --- day1_rules_guide ---
# Tutoriel Jour 1 - animations par textures PNG du pack fourni.
# Assets : game/images/ui/tutorial_conclave/guide_*.png
# Les boutons existants restent seuls interactifs ; les textures sont décoratives.
default day1_rules_stage = -1

transform conclave_guide_panel_arrive:
    alpha 0.0
    yoffset 18
    easeout 0.35 alpha 1.0 yoffset 0

transform conclave_guide_arrow_move:
    alpha 0.75
    xoffset -12
    easein 0.65 alpha 1.0 xoffset 5
    easeout 0.65 alpha 0.75 xoffset -12
    repeat

transform conclave_guide_focus_blink:
    alpha 0.45
    zoom 0.94
    easein 0.65 alpha 0.95 zoom 1.04
    easeout 0.65 alpha 0.45 zoom 0.94
    repeat

screen day1_rules_guided_reading():
    zorder 360
    modal False
    on "show" action SetVariable("day1_rules_stage", 0)

    # Les deux moyens ouvrent exactement la même tablette.
    if day1_rules_stage == 0:
        key "K_t" action [SetVariable("day1_rules_stage", 1), Show("tablet_home")]
    elif day1_rules_stage == 1 and not renpy.get_screen("tablet_home"):
        key "K_t" action Show("tablet_home")

    # Aucune reprise du dialogue avant la fermeture de la tablette.
    if day1_rules_stage == 3 and not renpy.get_screen("tablet_codex") and not renpy.get_screen("tablet_home"):
        timer 0.25 action Return()

    if day1_rules_stage in (0, 1, 2):
        # Panneau illustré : un seul visible à la fois.
        $ _step = day1_rules_stage + 1
        if preferences.language == "english":
            # Use text rather than the French baked into the guide artwork.
            fixed:
                xpos 30 ypos 798 xysize (654, 175)
                at conclave_guide_panel_arrive

                add Solid("#64D7EB") xysize (654, 175)
                add Solid("#0A202A") xpos 2 ypos 2 xysize (650, 171)
                add Solid("#64D7EB50") xpos 24 ypos 53 xysize (606, 1)

                vbox:
                    xpos 26 ypos 15
                    spacing 12
                    text "GUIDE  [_step] / 3" font "fonts/Barlow-SemiBold.ttf" size 23 color "#88E8F7"
                    if _step == 1:
                        text "Open your tablet." font "fonts/Barlow-SemiBold.ttf" size 30 color "#F5FCFF"
                        text "Select the tablet icon or press T." font "fonts/Barlow-Regular.ttf" size 23 color "#D9EBF3"
                    elif _step == 2:
                        text "Open the Codex." font "fonts/Barlow-SemiBold.ttf" size 30 color "#F5FCFF"
                    else:
                        text "Select Conclave Rules." font "fonts/Barlow-SemiBold.ttf" size 30 color "#F5FCFF"
        else:
            add "images/ui/tutorial_conclave/guide_step_%d.png" % _step:
                xpos 30 ypos 798 xysize (654, 175)
                at conclave_guide_panel_arrive

    if day1_rules_stage == 0:
        # Vrai bouton tablette du HUD (1920x1080) : ~1754, 157.
        add "images/ui/tutorial_conclave/guide_arrow.png":
            xpos 1560 ypos 85 xysize (160, 104)
            at conclave_guide_arrow_move
        add "images/ui/tutorial_conclave/guide_focus.png":
            xpos 1720 ypos 115 xysize (72, 80)
            at conclave_guide_focus_blink

    elif day1_rules_stage == 1 and renpy.get_screen("tablet_home"):
        # Icône CODEX : livre de la deuxième ligne de l'accueil tablette.
        add "images/ui/tutorial_conclave/guide_arrow.png":
            xpos 234 ypos 317 xysize (155, 100)
            at conclave_guide_arrow_move
        add "images/ui/tutorial_conclave/guide_focus.png":
            xpos 397 ypos 322 xysize (133, 139)
            at conclave_guide_focus_blink

    elif day1_rules_stage == 2 and renpy.get_screen("tablet_codex"):
        # Première carte de la colonne centrale (et non la colonne des PACKS).
        add "images/ui/tutorial_conclave/guide_arrow.png":
            xpos 525 ypos 248 xysize (151, 98)
            at conclave_guide_arrow_move
        add "images/ui/tutorial_conclave/guide_focus.png":
            xpos 678 ypos 253 xysize (150, 105)
            at conclave_guide_focus_blink


# --- day1_ui ---
# =============================================================
# DAY 1 — UI PROFESSIONNEL
# Palette cohérente avec day0_ui.rpy :
#   #06090D bg / #0D1520 surface / #1A2D3E bordure
#   #5CD3FF cyan / #3BCC82 vert / #F0A835 orange / #E03850 rouge
#   #D6E8F0 texte primaire / #7A98A8 texte secondaire
# =============================================================


# =============================================================
# INDICATEUR JOUR / PÉRIODE  (style Danganronpa — coin haut droit)
# =============================================================

default current_period = "Matin"
default day_counter_transition_active = False
default day_period_transition_active = False
default day_period_hud_last_period = None
default day_period_transition_from = ""
default day_period_transition_to = ""

# -------------------------------------------------------------
# OVERLAY JOUR / PÉRIODE  — HUD sci-fi animé (coin haut droit)
# Drop-in : utilise current_day (int) + current_period (str)
# Assets : images/hud/*.png
# -------------------------------------------------------------

# Accent selon la période (fallback cyan)
init python:
    DAY_PERIOD_HUD_PNC_SCREENS = (
        "pnc_room",
        "pnc_chambre",
        "pnc_chambre_j8",
        "pnc_chambre_j12",
        "pnc_dortoir",
        "pnc_cafeteria",
        "pnc_archive",
        "pnc_conclave",
        "pnc_canon",
        "pnc_maintenance",
        "pnc_gymnase",
        "pnc_infirmerie",
        "pnc_livraison",
        "pnc_observation",
        "pnc_repos",
        "pnc_stockage",
        "day1_conclave_pnc",
        "day4_tray_pnc",
    )

    # Le HUD se trouve sur le layer overlay (zorder 240) : sans exclusion
    # explicite il passe DEVANT les menus et certains minijeux, malgré modal True.
    # Toute nouvelle interface plein écran / minijeu doit être ajoutée ici.
    DAY_PERIOD_HUD_BLOCKING_SCREENS = (
        # Tablette et sous-menus.
        "tablet_home", "tablet_stats", "tablet_profiles", "tablet_codex",
        "tablet_succes", "messenger_conversation", "vote_dossier",
        "investigation_dossier", "codex_menu", "story_map_menu",
        "roadmap_menu", "system_menu", "game_menu", "main_menu",
        "preferences", "save", "load", "history", "help",
        "file_slots", "about",
        # Débats, votes et minijeux.
        "refutation_screen", "rf_confirmation_tutorial", "rf_parasite_tutorial", "debat_phase1_opening", "tuto_debat_phase1",
        "noam_consent_screen", "vote_screen", "vote_phase3_choice_card",
        "vote_phase3_tally_screen", "vote_phase3_count_card",
        "objection_protocol", "critical_choice",
        "j3_persuasion_screen", "amend_board", "amend_input",
        "tuto_rangement", "rangement_game",
        "minijeu_halteres", "tuto_halteres",
        "camera_browser", "camera_feed_overlay", "camera_doppel_reveal",
        "fouille_bureau_game", "j601_fracture_screen",
        "j601_signal_instable_screen", "j701_investigation_intro",
        "j701_investigation_locations", "j701_investigation_pointclick",
        "j701_investigation_evidence", "j701_investigation_dossier",
        "j801_stabilisation_screen", "j901_hack_howto",
        "j901_hack_screen", "j901_hack_retry",
        "j901_signal_vivant_screen", "j901_signal_vivant_bilan",
        "j901_sv_howto", "j11012_7jours_mind_map",
        "px_howto", "px1_screen", "px2_screen", "px3_screen",
        "px3_reconstruction", "px_verdict", "j13_sept_differences_screen",
        "j25_veste_screen", "_j25_veste_screen",
        "_j25_photo_screen", "_j25_knock_screen",
        "j26_preuve_screen", "j26_photo_transfer",
        "j26_projector_preview", "trace_qte",
        "trace_qte_sequence_beat", "tuto_trace_qte",
        # Inspection et consultation de contenus (masquer aussi les boutons).
        "investigation_pa_room", "investigation_pa_confirm",
        "investigation_evidence_photo_preview", "j26_photo_saved_preview",
        "j26_photo_manual", "investigation_video",
        "investigation_image_inspection", "investigation_room_inspection",
        "conduit_exploration", "day1_rules_guided_reading",
        # Cadres d'aide, de résultat et de transition interactifs.
        "mk_tuto_chrome", "mk_fail_retry_screen", "mk_results_screen",
        "day4_cafeteria_tv_pnc",
    )

    def day_period_hud_is_pnc_active():
        for screen_name in DAY_PERIOD_HUD_PNC_SCREENS:
            if renpy.get_screen(screen_name):
                return True
        return False

    def day_period_hud_should_show():
        if getattr(store, "current_day", 0) <= 0:
            return False
        if getattr(store, "day_counter_transition_active", False):
            return False
        if getattr(store, "day_period_transition_active", False):
            return False
        if renpy.get_screen("critical_choice"):
            return False
        for screen_name in DAY_PERIOD_HUD_BLOCKING_SCREENS:
            if renpy.get_screen(screen_name):
                # The tutorial points to the real HUD tablet button during step 1.
                # Other blocking screens (including tablet_home) still hide the HUD.
                if screen_name == "day1_rules_guided_reading" and store.day1_rules_stage == 0:
                    continue
                return False
        return True

    def vote_dossier_available():
        # L'annonce officielle du premier vote est faite au J2 ; le
        # verrou est leve au moment de la notification dans _2_CANON.
        day = getattr(store, "current_day", 0)
        # Le drapeau J2 n'est pas forcément présent dans les anciennes sauvegardes.
        # Dès J3, le premier vote a été annoncé ; le dossier reste accessible.
        return bool(day >= 3 or (day == 2 and getattr(store, "j2_vote_codex_unlocked", False)))

    if "day_period_hud" not in config.overlay_screens:
        config.overlay_screens.append("day_period_hud")

    def _hud_accent(p):
        p = (p or "").lower()
        if "matin" in p:                       return "#F0A835"   # orange lever
        if "midi" in p or "après" in p or "apres" in p: return "#5CD3FF"  # cyan plein jour
        if "soir" in p:                         return "#E86A45"   # ambre couchant
        if "nuit" in p:                         return "#8C6BFF"   # violet nuit
        return "#5CD3FF"

    def _hud_period_step(p):
        p = (p or "").lower()
        if "nuit" in p:
            return 4
        if "soir" in p:
            return 3
        if "midi" in p or "après" in p or "apres" in p:
            return 2
        return 1

    def _day_period_hud_watch():
        """Anime automatiquement toute modification directe de current_period."""
        current = str(getattr(store, "current_period", "") or "")
        previous = getattr(store, "day_period_hud_last_period", None)

        if previous is None:
            store.day_period_hud_last_period = current
            return
        if current == previous:
            return

        # Pendant une transition de jour, on mémorise seulement l'état : les
        # deux animations occupent volontairement le même emplacement du HUD.
        if getattr(store, "current_day", 0) <= 0 or getattr(store, "day_counter_transition_active", False):
            store.day_period_hud_last_period = current
            return

        store.day_period_transition_from = previous
        store.day_period_transition_to = current
        store.day_period_hud_last_period = current
        store.day_period_transition_active = True
        renpy.show_screen(
            "day_period_transition",
            old_period=previous,
            new_period=current,
        )
        renpy.restart_interaction()

    def _day_period_transition_finish():
        store.day_period_transition_active = False
        renpy.hide_screen("day_period_transition")
        renpy.restart_interaction()

# --- Animations d'anneaux ---
transform hud_spin_cw(t=24.0, z=0.264):
    anchor (0.5, 0.5)
    zoom z
    rotate 0
    linear t rotate 360
    repeat

transform hud_spin_ccw(t=30.0, z=0.19):
    anchor (0.5, 0.5)
    zoom z
    rotate 360
    linear t rotate 0
    repeat

transform hud_scan(t=6.0, z=0.264):
    anchor (0.5, 0.5)
    zoom z
    rotate 0
    linear t rotate 360
    repeat

transform hud_static(z=0.287):
    anchor (0.5, 0.5)
    zoom z

transform hud_pulse(z0=0.322, z1=0.36):
    anchor (0.5, 0.5)
    zoom z0
    block:
        ease 1.7 zoom z1 alpha 1.0
        ease 1.7 zoom z0 alpha 0.72
        repeat

transform hud_sun_breathe(z0=0.273, z1=0.288):
    anchor (0.5, 0.5)
    zoom z0
    block:
        ease 1.9 zoom z1
        ease 1.9 zoom z0
        repeat

# --- Entrée / clignotement label ---
transform hud_appear:
    alpha 0.0
    xoffset 40
    easein 0.45 alpha 1.0 xoffset 0

transform hud_period_blink:
    alpha 0.55
    linear 1.0 alpha 1.0
    linear 1.0 alpha 0.55
    repeat

transform day_counter_panel_pulse:
    alpha 0.0
    xoffset 70
    easeout 0.25 alpha 1.0 xoffset 0
    pause 1.55
    easein 0.25 alpha 0.0 xoffset 45

transform day_counter_old_exit:
    alpha 1.0
    yoffset 0
    pause 0.28
    easein 0.34 alpha 0.0 yoffset -54

transform day_counter_new_enter:
    alpha 0.0
    yoffset 54
    pause 0.48
    easeout 0.40 alpha 1.0 yoffset 0
    pause 1.05
    easein 0.20 alpha 0.0

transform day_counter_scan:
    alpha 0.0
    xpos 10
    pause 0.15
    linear 0.12 alpha 0.85
    linear 1.25 xpos 410
    linear 0.18 alpha 0.0

transform day_period_panel_update:
    alpha 0.0
    xoffset 54
    easeout 0.24 alpha 1.0 xoffset 0
    pause 1.48
    easein 0.22 alpha 0.0 xoffset 32

transform day_period_old_exit:
    alpha 0.78
    xoffset 0
    pause 0.20
    easein 0.28 alpha 0.0 xoffset -70

transform day_period_new_enter:
    alpha 0.0
    xoffset 72
    pause 0.36
    easeout 0.34 alpha 1.0 xoffset 0
    pause 0.82
    easein 0.20 alpha 0.0

transform day_period_sweep:
    alpha 0.0
    xpos 12
    pause 0.12
    linear 0.10 alpha 0.88
    linear 1.12 xpos 414
    linear 0.16 alpha 0.0

screen day_counter_transition(old_day, new_day):
    zorder 980

    fixed at day_counter_panel_pulse:
        xalign 0.995
        yalign 0.028
        xysize (430, 150)

        add Solid("#03070CEF") xpos 0 ypos 0 xsize 430 ysize 150
        add Solid("#5CD3FF") xpos 0 ypos 0 xsize 430 ysize 3
        add Solid("#5CD3FF66") xpos 0 ypos 147 xsize 430 ysize 3
        add Solid("#5CD3FF88") xpos 0 ypos 0 xsize 3 ysize 150

        text _("JOUR"):
            xpos 28 ypos 24
            size 20 color "#5CD3FF"
            font "fonts/Rajdhani-SemiBold.ttf" kerning 6

        text "%03d" % old_day at day_counter_old_exit:
            xpos 92 ypos 28
            size 72 color "#7A98A8"
            font "fonts/day_font.ttf"
            outlines [(1, "#5CD3FF66", 0, 0)]

        text "%03d" % new_day at day_counter_new_enter:
            xpos 92 ypos 28
            size 72 color "#F4FBFF"
            font "fonts/day_font.ttf"
            outlines [(2, "#5CD3FFAA", 0, 0)]

        text _("MISE À JOUR DU CYCLE"):
            xpos 30 ypos 120
            size 18 color "#F0A835"
            font "fonts/Rajdhani-SemiBold.ttf" kerning 2

        add Solid("#BDEFFF") at day_counter_scan:
            ypos 5
            xsize 2 ysize 138


screen day_period_transition(old_period, new_period):
    zorder 981

    $ _old_acc = _hud_accent(old_period)
    $ _new_acc = _hud_accent(new_period)

    fixed at day_period_panel_update:
        xalign 0.995
        yalign 0.028
        xysize (430, 150)

        add Solid("#03070CF5") xpos 0 ypos 0 xsize 430 ysize 150
        add Solid(_new_acc) xpos 0 ypos 0 xsize 430 ysize 3
        add Solid(_new_acc + "66") xpos 0 ypos 147 xsize 430 ysize 3
        add Solid("#5CD3FF88") xpos 0 ypos 0 xsize 3 ysize 150

        text _("CYCLE HORAIRE"):
            xpos 28 ypos 18
            size 18 color "#7A98A8"
            font "fonts/Rajdhani-SemiBold.ttf" kerning 4

        text old_period.upper() at day_period_old_exit:
            xpos 30 ypos 51
            size 27 color _old_acc
            font "fonts/Rajdhani-SemiBold.ttf" kerning 2

        text new_period.upper() at day_period_new_enter:
            xpos 30 ypos 48
            size 32 color "#F4FBFF"
            font "fonts/Rajdhani-SemiBold.ttf" kerning 2
            outlines [(2, _new_acc + "AA", 0, 0)]

        text _("JOUR %03d") % current_day:
            xpos 30 ypos 112
            size 18 color _new_acc
            font "fonts/day_font.ttf" kerning 2

        fixed:
            xpos 300 ypos 8
            xysize (124, 124)
            add "images/hud/glow.png" at hud_pulse(0.23, 0.28) xpos 0.5 ypos 0.5
            add "images/hud/ring_ticks.png" at hud_spin_cw(8.0, 0.205) xpos 0.5 ypos 0.5
            add "images/hud/scan_arc.png" at hud_scan(2.0, 0.205) xpos 0.5 ypos 0.5
            add "images/hud/core_dot.png" at hud_static(0.43) xpos 0.5 ypos 0.5

        add Solid(_new_acc) at day_period_sweep:
            ypos 5
            xsize 2 ysize 138

    timer 2.05 action Function(_day_period_transition_finish)


screen day_period_hud():
    # Les PnC et couloirs sont modaux (zorder 200) : le HUD doit etre
    # au-dessus, sinon les boutons restent invisibles / inaccessibles.
    zorder 240
    timer 0.10 action Function(_day_period_hud_watch) repeat True

    if day_period_hud_should_show():
        use day_period_hud_content


screen day_period_hud_content():
    zorder 245

    $ _acc = _hud_accent(current_period)
    $ _period_step = _hud_period_step(current_period)

    key "K_t" action [If(day1_rules_stage == 0, SetVariable("day1_rules_stage", 1), NullAction()), Show("tablet_home")]

    # A strict two-column layout. The day number and the time label never
    # share horizontal space; quick actions live in a separate footer.
    fixed at hud_appear:
        xalign 0.992
        yalign 0.018
        xysize (330, 174)

        fixed:
            xysize (330, 118)
            add Solid("#030912F0") xsize 330 ysize 118
            add Solid("#0B2030A0") xpos 5 ypos 5 xsize 320 ysize 108
            add Solid("#5CD3FF") xsize 330 ysize 2
            add Solid("#5CD3FF44") ypos 116 xsize 330 ysize 2
            add Solid("#5CD3FF77") xsize 2 ysize 118
            add Solid("#5CD3FF") xsize 24 ysize 5
            add Solid("#5CD3FF") xpos 306 ypos 113 xsize 24 ysize 5

            # Number block: fixed width, no period text can intrude.
            text _("JOUR"):
                xpos 18 ypos 11
                size 13 color "#82DFFF"
                font "fonts/Rajdhani-SemiBold.ttf" kerning 3
            text "%03d" % current_day:
                xpos 17 ypos 37
                xsize 153
                size 43 color "#F1FBFF"
                font "fonts/day_font.ttf"
                outlines [(1, "#5CD3FF77", 0, 0)]

            add Solid("#5CD3FF44") xpos 176 ypos 18 xsize 1 ysize 80

            # Period block: starts beyond the entire day-number region.
            text current_period.upper():
                xpos 190 ypos 39
                xsize 128
                size 22 color _acc
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 1
            hbox:
                xpos 190 ypos 78
                spacing 6
                for _segment in range(1, 5):
                    add Solid(_acc if _segment <= _period_step else "#183446") xsize 25 ysize 4

        # Buttons have their own row and cannot intersect the day panel.
        hbox:
            xalign 1.0
            ypos 126
            spacing 6
            use day_period_hud_action_button("tablet", [If(day1_rules_stage == 0, SetVariable("day1_rules_stage", 1), NullAction()), Show("tablet_home")], True)
            use day_period_hud_action_button("vote", Show("vote_dossier", from_hud=True), vote_dossier_available())
            use day_period_hud_action_button("dossier", [Function(investigation_sync_legacy_save), Show("investigation_dossier", persistent_access=True)], investigation_story_available())
            use day_period_hud_action_button("menu", ShowMenu("system_menu"), True)

screen day_period_hud_action_button(icon, button_action, enabled=True):
    $ _icon_color = "#BCEFFF" if enabled else "#526978"

    button:
        xsize 58
        ysize 44
        padding (0, 0)
        sensitive enabled
        background Fixed(
            Solid("#030912E8"),
            Solid("#5CD3FF88", xsize=2),
            Solid("#5CD3FF", ysize=2),
            Solid("#5CD3FF33", ysize=2, yalign=1.0),
        )
        hover_background Fixed(
            Solid("#0A2638F2"),
            Solid("#5CD3FF", xsize=4),
            Solid("#8AE8FF", ysize=3),
            Solid("#5CD3FF77", ysize=2, yalign=1.0),
        )
        insensitive_background Fixed(
            Solid("#030912B8"),
            Solid("#263B49", xsize=2),
            Solid("#263B49", ysize=2),
        )
        action button_action

        fixed:
            xysize (58, 44)

            if icon == "tablet":
                add Solid(_icon_color) xpos 20 ypos 7 xsize 19 ysize 30
                add Solid("#07131E") xpos 22 ypos 10 xsize 15 ysize 22
                add Solid("#07131E") xpos 27 ypos 34 xsize 5 ysize 2
            elif icon == "vote":
                # Page avec coche : dossier de vote, distinct du dossier d'enquete.
                add Solid(_icon_color) xpos 16 ypos 8 xsize 27 ysize 30
                add Solid("#07131E") xpos 19 ypos 11 xsize 21 ysize 23
                add Solid(_icon_color) xpos 23 ypos 18 xsize 13 ysize 2
                add Solid(_icon_color) xpos 23 ypos 24 xsize 13 ysize 2
            elif icon == "dossier":
                add Solid(_icon_color) xpos 14 ypos 16 xsize 30 ysize 21
                add Solid(_icon_color) xpos 18 ypos 11 xsize 14 ysize 7
                add Solid("#07131E") xpos 17 ypos 19 xsize 24 ysize 14
            else:
                add Solid(_icon_color) xpos 14 ypos 12 xsize 30 ysize 3
                add Solid(_icon_color) xpos 14 ypos 21 xsize 30 ysize 3
                add Solid(_icon_color) xpos 14 ypos 30 xsize 30 ysize 3


# =============================================================
# TRANSFORMS ENTRÉE / SORTIE  PERSONNAGES
# =============================================================

transform char_enter_left(xp=0.22):
    xalign xp yalign 1.0
    xoffset -70 alpha 0.0
    linear 0.28 xoffset 0 alpha 1.0

transform char_enter_right(xp=0.78):
    xalign xp yalign 1.0
    xoffset 70 alpha 0.0
    linear 0.28 xoffset 0 alpha 1.0

transform char_enter_center(xp=0.50):
    xalign xp yalign 1.0
    yoffset 40 alpha 0.0
    linear 0.28 yoffset 0 alpha 1.0

transform char_exit_left(xp=0.22):
    xalign xp yalign 1.0
    linear 0.22 xoffset -70 alpha 0.0

transform char_exit_right(xp=0.78):
    xalign xp yalign 1.0
    linear 0.22 xoffset 70 alpha 0.0

transform char_exit_center(xp=0.50):
    xalign xp yalign 1.0
    linear 0.22 yoffset 40 alpha 0.0


# =============================================================
# TRANSFORMS LOCAUX DAY1
# =============================================================

transform d1_blink:
    alpha 0.3
    linear 0.6 alpha 0.9
    linear 0.6 alpha 0.3
    repeat

transform d1_blink_fast:
    alpha 0.15
    linear 0.2 alpha 1.0
    linear 0.2 alpha 0.15
    repeat

transform d1_pulse_cyan:
    alpha 0.0
    linear 0.5 alpha 0.5
    linear 0.5 alpha 0.0
    repeat

transform d1_scanline:
    ypos 0.0
    linear 2.5 ypos 1.0
    repeat

transform d1_appear:
    alpha 0.0
    yoffset 10
    linear 0.25 alpha 1.0 yoffset 0

transform d1_card_hover:
    zoom 1.0
    linear 0.12 zoom 1.02
    linear 0.12 zoom 1.0
    repeat

transform d1_stamp_in:
    alpha 0.0
    zoom 2.0
    rotate -8
    easein 0.18 alpha 1.0 zoom 1.0
    easeout 0.06 zoom 1.04
    easein 0.06 zoom 1.0

transform d1_glitch:
    xoffset 0
    linear 0.04 xoffset -6
    linear 0.03 xoffset 8
    linear 0.03 xoffset -4
    linear 0.04 xoffset 0

transform d1_warning_flash:
    alpha 0.0
    linear 0.12 alpha 1.0
    linear 0.12 alpha 0.0
    linear 0.12 alpha 1.0
    linear 0.12 alpha 0.0
    linear 0.12 alpha 1.0
    pause 1.0
    linear 0.25 alpha 0.0


# =============================================================
# WAKEUP OVERLAY
# =============================================================

transform d1_wakeup_breathe(alpha_min=0.20, alpha_max=0.34):
    alpha alpha_min
    ease 2.8 alpha alpha_max
    ease 2.8 alpha alpha_min
    repeat

transform d1_wakeup_scan:
    alpha 0.0
    yoffset -120
    linear 0.25 alpha 0.16
    linear 2.4 yoffset 1200
    linear 0.25 alpha 0.0
    pause 0.6
    repeat

transform d1_wakeup_focus:
    alpha 0.0
    easeout 0.7 alpha 1.0

transform d1_wakeup_flash:
    alpha 0.0
    pause 0.18
    linear 0.06 alpha 0.18
    linear 0.28 alpha 0.0

screen day1_wakeup_overlay(level="heavy"):
    zorder 80

    if level == "heavy":
        add Solid("#02050BD8") at d1_wakeup_focus
        add "gui/day1/wakeup_blur_overlay.png" alpha 0.20 xysize (1920, 1080)
        add "gui/day1/wakeup_noise.png" alpha 0.075 xysize (1920, 1080) at d1_wakeup_breathe(0.05, 0.10)
        add "gui/day1/wakeup_vignette.png" alpha 0.72 xysize (1920, 1080)
        add Solid("#5CD3FF") xpos 0 ypos 0 xsize 1920 ysize 72 at d1_wakeup_scan
        add Solid("#FFFFFF") xysize (1920, 1080) at d1_wakeup_flash
        add Solid("#00000072") xpos 0 ypos 0 xsize 1920 ysize 112
        add Solid("#0000008A") xpos 0 ypos 930 xsize 1920 ysize 150
    elif level == "soft":
        add Solid("#02050B60") at d1_wakeup_focus
        add "gui/day1/wakeup_noise.png" alpha 0.035 xysize (1920, 1080) at d1_wakeup_breathe(0.02, 0.045)
        add "gui/day1/wakeup_vignette.png" alpha 0.42 xysize (1920, 1080)
        add Solid("#00000070") xpos 0 ypos 950 xsize 1920 ysize 130


# =============================================================
# TABLET INTERACTION — refait professionnel thème terminal
# =============================================================

screen day1_tablet_interaction():
    modal True
    zorder 100

    # Fond sombre
    add Solid("#020609EE")

    # Grille déco
    add Solid("#5CD3FF08") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.25)
    add Solid("#5CD3FF08") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.50)
    add Solid("#5CD3FF08") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.75)
    add Solid("#5CD3FF08") xpos 0 ypos 0 xsize 1 ysize 1080 at Transform(xpos=0.33)
    add Solid("#5CD3FF08") xpos 0 ypos 0 xsize 1 ysize 1080 at Transform(xpos=0.67)

    # Panel principal
    frame at d1_appear:
        xalign 0.5
        yalign 0.5
        xsize 780
        ysize 500
        background Frame(Solid("#0D1520F5"), 0, 0)
        padding (0, 0)

        fixed:
            xsize 780
            ysize 500

            # Barre top
            add Solid("#5CD3FF") xpos 0 ypos 0 xsize 780 ysize 2

            # Bande titre
            add Solid("#0A111C") xpos 0 ypos 0 xsize 780 ysize 52

            # Ligne déco verticale gauche
            add Solid("#5CD3FF44") xpos 0 ypos 0 xsize 2 ysize 500

            # Header
            text _("INTERFACE PUPITRE — CONCLAVE"):
                xpos 22 ypos 14
                size 16
                color "#5CD3FF"
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 3

            # Statut badge
            text _("SESSION : EN ATTENTE  ▸  VERROUILLÉ") at d1_blink:
                xpos 580 ypos 16
                size 11
                color "#E03850"
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 1

            # Séparateur
            add Solid("#1A2D3E") xpos 0 ypos 52 xsize 780 ysize 1

            # Corps — infos terminal
            vbox:
                xpos 22 ypos 72
                spacing 16

                # Ligne utilisateur
                hbox:
                    spacing 14
                    text _("UTILISATEUR"):
                        size 13
                        color "#7A98A8"
                        font "fonts/Rajdhani-SemiBold.ttf"
                    text "NOAM":
                        size 13
                        color "#D6E8F0"
                        font "fonts/Rajdhani-SemiBold.ttf"

                # Ligne statut
                hbox:
                    spacing 14
                    text _("STATUT"):
                        size 13
                        color "#7A98A8"
                        font "fonts/Rajdhani-SemiBold.ttf"
                    text _("REPRÉSENTANT — CONCLAVE JOUR 1"):
                        size 13
                        color "#F0A835"
                        font "fonts/Rajdhani-SemiBold.ttf"

                # Séparateur
                add Solid("#1A2D3E") xsize 730 ysize 1

                # Bloc accès
                frame:
                    xsize 736
                    background Frame(Solid("#0A111C"), 0, 0)
                    padding (16, 14)
                    vbox:
                        spacing 10
                        text _("ACCÈS TABLETTE"):
                            size 12
                            color "#7A98A8"
                            font "fonts/Rajdhani-SemiBold.ttf"
                            kerning 2

                        text _("▸  AMENDEMENTS  —  VERROUILLÉ JUSQU'AU DÉPÔT"):
                            size 14
                            color "#E03850"
                            font "fonts/Rajdhani-SemiBold.ttf"

                        text _("▸  CODEX  —  ACCÈS PARTIEL"):
                            size 14
                            color "#F0A835"
                            font "fonts/Rajdhani-SemiBold.ttf"

                        text _("▸  COMMUNICATIONS  —  BLOQUÉES"):
                            size 14
                            color "#E03850"
                            font "fonts/Rajdhani-SemiBold.ttf"

                # Avertissement
                frame:
                    xsize 736
                    background Frame(Solid("#200808"), 0, 0)
                    padding (14, 10)
                    hbox:
                        spacing 12
                        text "!" at d1_blink_fast:
                            size 20
                            color "#E03850"
                        text _("INTERACTION ENREGISTRÉE — KAMI MONITORING ACTIF"):
                            size 13
                            color "#E0385099"
                            font "fonts/Rajdhani-SemiBold.ttf"

            # Bouton retrait
            frame:
                xalign 0.5
                ypos 418
                background Frame(Solid("#0A111C"), 0, 0)
                padding (0, 0)
                button:
                    xsize 260
                    ysize 46
                    background Frame(Solid("#1A2D3E"), 0, 0)
                    hover_background Frame(Solid("#5CD3FF22"), 0, 0)
                    action Return(True)

                    fixed:
                        xsize 260
                        ysize 46
                        add Solid("#5CD3FF") xpos 0 ypos 0 xsize 260 ysize 1
                        add Solid("#5CD3FF") xpos 0 ypos 45 xsize 260 ysize 1
                        text _("RETIRER LA MAIN"):
                            xalign 0.5 yalign 0.5
                            size 14
                            color "#5CD3FF"
                            font "fonts/Rajdhani-SemiBold.ttf"
                            kerning 2

            # Scanline animée
            add Solid("#5CD3FF04") xpos 0 ypos 0 xsize 780 ysize 3 at d1_scanline


# =============================================================
# CODEX UNLOCK PANEL
# =============================================================

screen day1_codex_unlock_panel(entry_title):
    zorder 120

    frame at d1_appear:
        xalign 0.5
        ypos 68
        background Frame(Solid("#0D1520F0"), 0, 0)
        padding (0, 0)

        fixed:
            xsize 600
            ysize 52

            add Solid("#3BCC82") xpos 0 ypos 0 xsize 600 ysize 2
            add Solid("#3BCC8233") xpos 0 ypos 2 xsize 600 ysize 50

            text _("✦  CODEX  —  NOUVELLE ENTRÉE  :"):
                xpos 16 ypos 8
                size 12
                color "#3BCC82"
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 2

            text kd_tr(entry_title):
                xpos 16 ypos 28
                size 16
                color "#D6E8F0"
                font "fonts/Rajdhani-SemiBold.ttf"


# =============================================================
# AMENDMENT TIMER — synchronisé avec système day0
# =============================================================

# Timer J1 : lecture MM:SS, jauge fluide, alerte progressive.
# La source de temps reste le timer day0 du scénario (31 -> 20 -> 4 min).
# Aucun nouveau compteur ni modification de la logique du vote.
transform day1_timer_alert_pulse:
    alpha 1.0
    block:
        ease 0.50 alpha 0.42
        ease 0.50 alpha 1.0
        repeat

transform day1_timer_enter:
    alpha 0.0
    xoffset -12
    easeout 0.35 alpha 1.0 xoffset 0

transform day1_timer_live_glint:
    alpha 0.15
    block:
        ease 1.7 alpha 0.85
        ease 1.7 alpha 0.15
        repeat

# Chaque changement de minute : ancien nombre vers le haut,
# nouvelle minute par le bas. Les secondes ne bougent pas.
transform day1_minute_roll_out:
    yoffset 0
    alpha 1.0
    parallel:
        easeout 0.42 yoffset -56
    parallel:
        easeout 0.30 alpha 0.0

transform day1_minute_roll_in:
    yoffset 56
    alpha 0.0
    parallel:
        easeout 0.42 yoffset 0
    parallel:
        easeout 0.22 alpha 1.0

# J1 owns its countdown; it no longer depends on the removed J0 UI.
# Keep the legacy public names for existing scenario calls and saves.
default day0_timer_active = False
default day1_timer_deadline = None
default day1_timer_seconds = 1860.0

init python:
    def day0_timer_init(m=0, s=0):
        day0_timer_set(max(0.0, float(m) * 60.0 + float(s)))

    def day0_timer_set(seconds):
        store.day1_timer_seconds = max(0.0, float(seconds))
        store.day1_timer_deadline = renpy.get_game_runtime() + store.day1_timer_seconds
        store.day0_timer_active = True

    def day0_timer_remaining():
        if not store.day0_timer_active:
            return 0.0
        # Compatibility with saves created before the J1 timer was restored.
        if store.day1_timer_deadline is None:
            return max(0.0, store.day1_timer_seconds)
        return max(0.0, min(store.day1_timer_seconds,
                           store.day1_timer_deadline - renpy.get_game_runtime()))

screen day1_amendment_timer():
    zorder 70

    # Le tick ne modifie pas le temps, il surveille le changement de minute.
    default _tick = 0
    default _minute_last = -1
    default _minute_prev = -1
    default _minute_change_tick = -99

    $ _remaining = max(0.0, float(day0_timer_remaining()))
    $ _seconds = int(_remaining + 0.999)
    $ _minute_now = _seconds // 60
    $ _minute_text = "{:02d}".format(_minute_now)
    $ _roll_active = (_minute_prev >= 0 and _minute_prev == _minute_last + 1 and _tick - _minute_change_tick < 6)
    timer 0.10 repeat True action [
        SetScreenVariable("_tick", _tick + 1),
        If(_minute_now != _minute_last, [
            SetScreenVariable("_minute_prev", _minute_last),
            SetScreenVariable("_minute_last", _minute_now),
            SetScreenVariable("_minute_change_tick", _tick + 1)
        ], NullAction())
    ]
    $ _progress = max(0.0, min(1.0, _remaining / 1860.0))
    $ _bar_width = max(0, min(344, int(_progress * 344)))
    $ _closed = (day0_timer_active and _remaining <= 0)
    $ _critical = (_remaining <= 60 and not _closed)
    $ _warning = (_remaining <= 300 and not _closed)
    $ _accent = "#F25C73" if (_critical or _closed) else ("#F2B55D" if _warning else "#5CD3FF")
    $ _clock_color = _accent if _critical else "#F1FAFF"
    $ _status = "URGENT" if _critical else ("Bientôt clos" if _warning else "En cours")

    fixed at day1_timer_enter:
        xpos 34
        ypos 26
        xsize 388
        ysize 114

        # Boitier principal : contraste suffisant sans empiler des etiquettes.
        add Solid("#06111BEF") xpos 0 ypos 0 xsize 388 ysize 114
        add Solid("#163040") xpos 1 ypos 1 xsize 386 ysize 112
        add Solid("#091927") xpos 3 ypos 3 xsize 382 ysize 108

        # Angle lumineux et filet superieur; distinct du HUD de jour.
        add Solid(_accent) xpos 0 ypos 0 xsize 4 ysize 114
        add Solid(_accent) xpos 0 ypos 0 xsize 46 ysize 2
        add Solid(_accent) xpos 354 ypos 0 xsize 34 ysize 2
        add Solid(_accent + "35") xpos 5 ypos 2 xsize 378 ysize 1

        text _("FERMETURE DE L'URNE"):
            xpos 20 ypos 11
            font "fonts/Rajdhani-SemiBold.ttf"
            size 17
            kerning 2
            color "#B9D9E7"

        if _closed:
            text _("DÉPÔT CLOS") at day1_timer_alert_pulse:
                xpos 18 ypos 31
                font "fonts/Rajdhani-SemiBold.ttf"
                size 48
                bold True
                color "#F25C73"
        else:
            # Fenetre de deux chiffres : l'ancienne minute glisse vers le haut.
            fixed:
                xpos 16 ypos 29
                xsize 82 ysize 64
                clipping True

                if _roll_active:
                    text "{:02d}".format(_minute_prev) at day1_minute_roll_out:
                        xpos 0 ypos 0
                        xsize 82
                        text_align 0.5
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size 62
                        bold True
                        color _clock_color
                    text "{:02d}".format(_minute_last) at day1_minute_roll_in:
                        xpos 0 ypos 0
                        xsize 82
                        text_align 0.5
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size 62
                        bold True
                        color _clock_color
                else:
                    text _minute_text:
                        xpos 0 ypos 0
                        xsize 82
                        text_align 0.5
                        font "fonts/Rajdhani-SemiBold.ttf"
                        size 62
                        bold True
                        color _clock_color

            # Trois colonnes fixes : MM | : | SS, sur la même ligne de base.
            # Cela supprime le trou variable dû à la largeur des glyphes.
            text ":":
                xpos 98 ypos 29
                xsize 21
                text_align 0.5
                font "fonts/Rajdhani-SemiBold.ttf"
                size 62
                bold True
                color _clock_color

            text "{:02d}".format(_seconds % 60):
                xpos 121 ypos 29
                xsize 82
                text_align 0.5
                font "fonts/Rajdhani-SemiBold.ttf"
                size 62
                bold True
                color _clock_color

        # Statut compact : une seule information complementaire.
        if not _closed:
            text _status:
                xpos 253 ypos 58
                font "fonts/Rajdhani-SemiBold.ttf"
                size 17
                bold _critical
                color _accent

        # Jauge continue. Le marqueur suit la valeur reelle du compte a rebours.
        add Solid("#1A3543") xpos 20 ypos 95 xsize 344 ysize 7
        if _bar_width > 0:
            add Solid(_accent + "50") xpos 20 ypos 93 xsize _bar_width ysize 11
            add Solid(_accent) xpos 20 ypos 95 xsize _bar_width ysize 7
            add Solid("#EAFBFF") at day1_timer_live_glint:
                xpos (20 + max(0, _bar_width - 3)) ypos 93 xsize 3 ysize 11

        if _critical:
            add Solid(_accent) at day1_timer_alert_pulse:
                xpos 370 ypos 18 xsize 5 ysize 5


# =============================================================
# TUTORIEL — MINIJEU AMENDEMENT
# =============================================================

screen day1_tuto_amendment():
    modal True
    zorder 110

    add Solid("#000000CC")

    frame at d1_appear:
        xalign 0.5
        yalign 0.5
        xsize 820
        background Frame(Solid("#0D1520F8"), 0, 0)
        padding (0, 0)

        fixed:
            xsize 820
            ysize 460

            add Solid("#F0A835") xpos 0 ypos 0 xsize 820 ysize 2
            add Solid("#0A111C") xpos 0 ypos 0 xsize 820 ysize 52
            add Solid("#F0A83522") xpos 0 ypos 2 xsize 820 ysize 50

            text _("TUTORIEL — PROPOSITION D'AMENDEMENT"):
                xpos 22 ypos 14
                size 16
                color "#F0A835"
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 2

            add Solid("#1A2D3E") xpos 0 ypos 52 xsize 820 ysize 1

            vbox:
                xpos 22 ypos 70
                spacing 18

                text _("Comment proposer un amendement :"):
                    size 20
                    color "#D6E8F0"
                    font "fonts/Rajdhani-SemiBold.ttf"

                text _("① Lisez attentivement les deux propositions de modification de Commandement."):
                    size 15
                    color "#7A98A8"

                text _("② Sélectionnez la proposition qui vous semble la plus juste ou la plus utile."):
                    size 15
                    color "#7A98A8"

                text _("③ La formulation officielle sera automatiquement retenue."):
                    size 15
                    color "#7A98A8"

                text _("④ Une fois validé, l'amendement est anonymement déposé dans l'urne — sans retour possible."):
                    size 15
                    color "#F0A83599"

                add Solid("#1A2D3E") xsize 776 ysize 1

                text _("⚠  Ce choix est définitif. Il engage Noam pour l'ensemble du Conclave."):
                    size 14
                    color "#E03850"
                    font "fonts/Rajdhani-SemiBold.ttf"

            # Bouton
            button:
                xalign 0.5
                ypos 396
                xsize 280
                ysize 46
                background Frame(Solid("#1A2D3E"), 0, 0)
                hover_background Frame(Solid("#F0A83533"), 0, 0)
                action Hide("day1_tuto_amendment")

                fixed:
                    xsize 280
                    ysize 46
                    add Solid("#F0A835") xpos 0 ypos 0 xsize 280 ysize 1
                    text _("COMPRIS — CONTINUER"):
                        xalign 0.5 yalign 0.5
                        size 14
                        color "#F0A835"
                        font "fonts/Rajdhani-SemiBold.ttf"
                        kerning 2


# =============================================================
# MINIJEU AMENDEMENT — TERMINAL CONSTITUTIONNEL
# Interface en deux phases :
#   PHASE A — Analyse des deux propositions (cartes expandables)
#   PHASE B — Validation + stamp dramatique
# =============================================================

transform d1_card_select_glow:
    alpha 0.0
    linear 0.18 alpha 1.0

transform d1_card_deselect:
    alpha 1.0
    linear 0.18 alpha 0.85

transform d1_validate_pulse:
    zoom 1.0
    linear 0.3 zoom 1.02
    linear 0.3 zoom 1.0
    repeat

screen day1_amendment_form():
    modal True
    zorder 100

    default selected = noam_amendement_choix if noam_amendement_choix else "information_locale"
    default phase = "select"  # "select" | "confirm"
    default hovered = None

    add Solid("#020609F5")

    # Grille déco
    add Solid("#5CD3FF06") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.20)
    add Solid("#5CD3FF06") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.50)
    add Solid("#5CD3FF06") xpos 0 ypos 0 xsize 1920 ysize 1 at Transform(ypos=0.80)

    # === PHASE SELECT ===
    if phase == "select":

        # Header
        frame at d1_appear:
            xalign 0.5
            ypos 30
            xsize 1200
            background Frame(Solid("#0D1520"), 0, 0)
            padding (0, 0)

            fixed:
                xsize 1200
                ysize 58

                add Solid("#5CD3FF") xpos 0 ypos 0 xsize 1200 ysize 2
                add Solid("#0A111C") xpos 0 ypos 0 xsize 1200 ysize 58

                text _("TERMINAL CONSTITUTIONNEL — PROPOSITION D'AMENDEMENT"):
                    xpos 22 ypos 10
                    size 17
                    color "#5CD3FF"
                    font "fonts/Rajdhani-SemiBold.ttf"
                    kerning 3

                text _("REPRÉSENTANT : NOAM  ▸  STATUT : BROUILLON  ▸  ANONYMAT : GARANTI"):
                    xpos 22 ypos 34
                    size 11
                    color "#7A98A8"
                    font "fonts/Rajdhani-SemiBold.ttf"
                    kerning 1

        # Cartes
        hbox:
            xalign 0.5
            ypos 108
            spacing 24

            for card in day1_amendment_cards:
                $ cid = card["id"]
                $ is_sel = (selected == cid)
                $ is_hov = (hovered == cid)

                button:
                    xsize 572
                    ysize 500
                    background Frame(Solid("#0D1B28" if is_sel else "#08111A"), 0, 0)
                    hover_background Frame(Solid("#0D1B28"), 0, 0)
                    action [SetScreenVariable("selected", cid)]
                    hovered SetScreenVariable("hovered", cid)
                    unhovered SetScreenVariable("hovered", None)

                    fixed:
                        xsize 572
                        ysize 500

                        # Bordure top colorée
                        add Solid("#5CD3FF" if is_sel else "#1A2D3E") xpos 0 ypos 0 xsize 572 ysize 2

                        # Indicateur sélection gauche
                        add Solid("#5CD3FF" if is_sel else "#1A2D3E22") xpos 0 ypos 0 xsize 4 ysize 500

                        # Badge sélectionné
                        if is_sel:
                            frame at d1_stamp_in:
                                xpos 504 ypos 10
                                background Frame(Solid("#5CD3FF22"), 0, 0)
                                padding (8, 4)
                                text _("SÉLECTIONNÉ"):
                                    size 10
                                    color "#5CD3FF"
                                    font "fonts/Rajdhani-SemiBold.ttf"
                                    kerning 2

                        vbox:
                            xpos 20 ypos 18
                            xsize 532
                            spacing 14

                            # Titre
                            text card["title"]:
                                size 22
                                color ("#D6E8F0" if is_sel else "#7A98A8")
                                font "fonts/Rajdhani-SemiBold.ttf"

                            # Commandement
                            text card["commandment"]:
                                size 12
                                color ("#5CD3FF" if is_sel else "#3A5A6A")
                                font "fonts/Rajdhani-SemiBold.ttf"
                                kerning 2

                            add Solid("#1A2D3E") xsize 530 ysize 1

                            # Intention
                            frame:
                                xsize 530
                                background Frame(Solid("#060E18"), 0, 0)
                                padding (12, 10)
                                vbox:
                                    spacing 4
                                    text _("INTENTION"):
                                        size 11
                                        color "#F0A835"
                                        font "fonts/Rajdhani-SemiBold.ttf"
                                        kerning 2
                                    text card["intent"]:
                                        size 14
                                        color "#C8DDE8"

                            # Formulation courte
                            frame:
                                xsize 530
                                background Frame(Solid("#060E18"), 0, 0)
                                padding (12, 10)
                                vbox:
                                    spacing 4
                                    text _("FORMULATION"):
                                        size 11
                                        color "#3BCC82"
                                        font "fonts/Rajdhani-SemiBold.ttf"
                                        kerning 2
                                    text card["short_wording"]:
                                        size 13
                                        color "#B8D4C8"

                            # Risques
                            frame:
                                xsize 530
                                background Frame(Solid("#1A0808"), 0, 0)
                                padding (12, 10)
                                vbox:
                                    spacing 4
                                    text _("RISQUE IDENTIFIÉ"):
                                        size 11
                                        color "#E03850"
                                        font "fonts/Rajdhani-SemiBold.ttf"
                                        kerning 2
                                    text card["risks"]:
                                        size 13
                                        color "#D89898"

        # Formulation officielle retenue
        $ selected_card = [c for c in day1_amendment_cards if c["id"] == selected][0]

        frame at d1_appear:
            xalign 0.5
            ypos 622
            xsize 1168
            background Frame(Solid("#0A111C"), 0, 0)
            padding (0, 0)

            fixed:
                xsize 1168
                ysize 68

                add Solid("#5CD3FF22") xpos 0 ypos 0 xsize 1168 ysize 68
                add Solid("#5CD3FF") xpos 0 ypos 0 xsize 1168 ysize 1

                text _("FORMULATION OFFICIELLE RETENUE :"):
                    xpos 16 ypos 8
                    size 11
                    color "#5CD3FF"
                    font "fonts/Rajdhani-SemiBold.ttf"
                    kerning 2

                text selected_card["wording"]:
                    xpos 16 ypos 28
                    size 13
                    color "#D6E8F0"
                    xmaximum 1136

        # Bouton valider
        button at d1_validate_pulse:
            xalign 0.5
            ypos 704
            xsize 380
            ysize 56
            background Frame(Solid("#0A2A18"), 0, 0)
            hover_background Frame(Solid("#3BCC8233"), 0, 0)
            action [SetScreenVariable("phase", "confirm")]

            fixed:
                xsize 380
                ysize 56
                add Solid("#3BCC82") xpos 0 ypos 0 xsize 380 ysize 2
                add Solid("#3BCC82") xpos 0 ypos 54 xsize 380 ysize 2
                text _("VALIDER LA PROPOSITION"):
                    xalign 0.5 yalign 0.5
                    size 17
                    color "#3BCC82"
                    font "fonts/Rajdhani-SemiBold.ttf"
                    kerning 2

    # === PHASE CONFIRM ===
    elif phase == "confirm":

        $ selected_card = [c for c in day1_amendment_cards if c["id"] == selected][0]

        # Fond dramatique
        add Solid("#010408F8")

        frame at d1_appear:
            xalign 0.5
            yalign 0.5
            xsize 780
            background Frame(Solid("#0D1520"), 0, 0)
            padding (0, 0)

            fixed:
                xsize 780
                ysize 480

                add Solid("#3BCC82") xpos 0 ypos 0 xsize 780 ysize 2
                add Solid("#0A111C") xpos 0 ypos 0 xsize 780 ysize 56

                text _("CONFIRMATION — DÉPÔT DÉFINITIF"):
                    xpos 22 ypos 16
                    size 17
                    color "#3BCC82"
                    font "fonts/Rajdhani-SemiBold.ttf"
                    kerning 2

                add Solid("#1A2D3E") xpos 0 ypos 56 xsize 780 ysize 1

                vbox:
                    xpos 22 ypos 74
                    xsize 736
                    spacing 16

                    text selected_card["title"]:
                        size 26
                        color "#D6E8F0"
                        font "fonts/Rajdhani-SemiBold.ttf"

                    text selected_card["commandment"]:
                        size 13
                        color "#5CD3FF"
                        font "fonts/Rajdhani-SemiBold.ttf"
                        kerning 2

                    add Solid("#1A2D3E") xsize 736 ysize 1

                    frame:
                        xsize 736
                        background Frame(Solid("#060E18"), 0, 0)
                        padding (14, 12)
                        text selected_card["wording"]:
                            size 14
                            color "#C8DDE8"

                    frame:
                        xsize 736
                        background Frame(Solid("#1A0808"), 0, 0)
                        padding (14, 10)
                        hbox:
                            spacing 10
                            text "!" at d1_blink_fast:
                                size 18
                                color "#E03850"
                            text _("Ce dépôt est IRRÉVERSIBLE. L'amendement sera traité de façon anonyme."):
                                size 13
                                color "#E0385099"
                                font "fonts/Rajdhani-SemiBold.ttf"

                # Boutons
                hbox:
                    xalign 0.5
                    ypos 412
                    spacing 20

                    button:
                        xsize 200
                        ysize 46
                        background Frame(Solid("#1A1008"), 0, 0)
                        hover_background Frame(Solid("#F0A83522"), 0, 0)
                        action SetScreenVariable("phase", "select")
                        fixed:
                            xsize 200
                            ysize 46
                            add Solid("#F0A835") xpos 0 ypos 0 xsize 200 ysize 1
                            text _("← MODIFIER"):
                                xalign 0.5 yalign 0.5
                                size 14
                                color "#F0A835"
                                font "fonts/Rajdhani-SemiBold.ttf"

                    button:
                        xsize 280
                        ysize 46
                        background Frame(Solid("#0A2A18"), 0, 0)
                        hover_background Frame(Solid("#3BCC8233"), 0, 0)
                        action Return(selected)
                        fixed:
                            xsize 280
                            ysize 46
                            add Solid("#3BCC82") xpos 0 ypos 0 xsize 280 ysize 1
                            add Solid("#3BCC82") xpos 0 ypos 45 xsize 280 ysize 1
                            text _("DÉPOSER DANS L'URNE →"):
                                xalign 0.5 yalign 0.5
                                size 14
                                color "#3BCC82"
                                font "fonts/Rajdhani-SemiBold.ttf"
                                kerning 1


# =============================================================
# TUTORIEL TRACE QTE (jour 1)
# =============================================================

screen day1_tuto_trace():
    modal True
    zorder 110

    add Solid("#000000CC")

    frame at d1_appear:
        xalign 0.5
        yalign 0.5
        xsize 780
        background Frame(Solid("#0D1520F8"), 0, 0)
        padding (0, 0)

        fixed:
            xsize 780
            ysize 380

            add Solid("#5CD3FF") xpos 0 ypos 0 xsize 780 ysize 2
            add Solid("#0A111C") xpos 0 ypos 0 xsize 780 ysize 52

            text _("TUTORIEL — SYNCHRONISATION MOTRICE"):
                xpos 22 ypos 14
                size 16
                color "#5CD3FF"
                font "fonts/Rajdhani-SemiBold.ttf"
                kerning 2

            add Solid("#1A2D3E") xpos 0 ypos 52 xsize 780 ysize 1

            vbox:
                xpos 22 ypos 72
                spacing 16

                text _("Comment répondre à un QTE de trace :"):
                    size 19
                    color "#D6E8F0"
                    font "fonts/Rajdhani-SemiBold.ttf"

                text _("① Une courbe ou un chemin s'affiche à l'écran."):
                    size 14
                    color "#7A98A8"

                text _("② Suivez ce tracé avec votre souris le plus précisément possible."):
                    size 14
                    color "#7A98A8"

                text _("③ Restez dans la tolérance indiquée (zone colorée) pour valider."):
                    size 14
                    color "#7A98A8"

                text _("④ Trop d'erreurs = échec. Restez concentré et allez à un rythme régulier."):
                    size 14
                    color "#7A98A8"

                add Solid("#1A2D3E") xsize 736 ysize 1

                text _("Ce QTE simule la perte de contrôle moteur de Noam au réveil."):
                    size 13
                    color "#5CD3FF88"
                    font "fonts/Rajdhani-SemiBold.ttf"

            button:
                xalign 0.5
                ypos 322
                xsize 280
                ysize 44
                background Frame(Solid("#1A2D3E"), 0, 0)
                hover_background Frame(Solid("#5CD3FF22"), 0, 0)
                action Hide("day1_tuto_trace")

                fixed:
                    xsize 280
                    ysize 44
                    add Solid("#5CD3FF") xpos 0 ypos 0 xsize 280 ysize 1
                    text _("COMPRIS — LANCER LE QTE"):
                        xalign 0.5 yalign 0.5
                        size 14
                        color "#5CD3FF"
                        font "fonts/Rajdhani-SemiBold.ttf"
                        kerning 2
