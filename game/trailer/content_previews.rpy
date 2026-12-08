# Regroupement de modules d'une même fonctionnalité. Les noms publics sont conservés.

# --- content_preview_hub ---
# Main-menu-only content preview selector.
screen content_preview_hub():
    tag menu
    modal True
    add gui.main_menu_background
    add Solid("#030C16DD")
    text "KAMI'S DESIRES":
        xpos 150 ypos 104 size 79 color "#E9F8FA"
        font "fonts/Rajdhani-SemiBold.ttf"
    text "CONTENT PREVIEWS":
        xpos 152 ypos 205 size 38 kerning 3 color "#82D6E5"
    text "APERÇUS DU CONTENU":
        xpos 152 ypos 259 size 22 color "#B1C9D0"

    frame:
        xpos 160 ypos 390 xsize 770 ysize 410
        background Solid("#0A1A28F5") padding (37, 28)
        vbox:
            spacing 18
            text "01  /  PHOTO MODE" size 46 color "#E7F5F9"
            text "Explore the scene. Capture the evidence." size 27 color "#AFCED5"
            text "Explorez la scène. Photographiez les indices." size 21 color "#91B4C0"
            null height 35
            textbutton "WATCH PREVIEW  /  VOIR L'APERÇU":
                text_size 29 text_color "#65D4E5" text_hover_color "#FFFFFF"
                action ShowMenu("content_preview")

    frame:
        xpos 982 ypos 390 xsize 770 ysize 410
        background Solid("#0A1A28F5") padding (37, 28)
        vbox:
            spacing 18
            text "02  /  CODED KNOCK" size 46 color "#E7F5F9"
            text "Remember the rhythm. Unlock the door." size 27 color "#AFCED5"
            text "Mémorisez le rythme. Ouvrez la porte." size 21 color "#91B4C0"
            null height 35
            textbutton "WATCH PREVIEW  /  VOIR L'APERÇU":
                text_size 29 text_color "#65D4E5" text_hover_color "#FFFFFF"
                action ShowMenu("content_preview_knock")

    textbutton "BACK TO MENU  /  RETOUR AU MENU":
        xpos 152 ypos 907
        text_size 25 text_color "#B5D8DE" text_hover_color "#FFFFFF"
        action ShowMenu("main_menu")
    key "K_ESCAPE" action ShowMenu("main_menu")


# --- content_preview_knock ---
# CONTENT PREVIEW — CODED KNOCK (30s, cinematic non-interactive demonstration).
# The real J25 game evaluates intervals: three rapid knocks, two slow knocks.
# This animation makes the press/release and the waiting intervals readable.
# No story or save variables are touched.

init python:
    # Relative timings of each demonstration. Each entry is a press (start, duration).
    # Long simulated holds emphasize the slower spacing between knocks,
    # while the actual minigame validates spacing rather than hold duration.
    _KD_KNOCK_BAD = ((0.85, 0.16), (1.16, 0.16), (1.48, 0.16),
                     (1.80, 0.16), (2.10, 0.16))
    _KD_KNOCK_GOOD = ((0.70, 0.15), (1.04, 0.15), (1.39, 0.15),
                      (2.49, 0.56), (3.66, 0.56))

    def kd_kp_beats(t, beats):
        return sum(1 for start, dur in beats if t >= start + dur)

    def kd_kp_pressed(t, beats):
        return any(start <= t < start + dur for start, dur in beats)

    def kd_kp_last(t, beats):
        previous = [(i, start, dur) for i, (start, dur) in enumerate(beats) if t >= start]
        return previous[-1] if previous else None

    def kd_kp_scene(t):
        if t < 3.4:
            return "intro", t
        if t < 7.5:
            return "learn", t - 3.4
        if t < 14.8:
            return "wrong", t - 7.5
        if t < 22.7:
            return "correct", t - 14.8
        if t < 26.3:
            return "warning", t - 22.7
        return "end", t - 26.3

transform kd_kp_reveal:
    alpha 0.0 yoffset 20
    ease 0.45 alpha 1.0 yoffset 0

transform kd_kp_pulse:
    alpha 0.45
    ease 0.42 alpha 0.95
    ease 0.42 alpha 0.45
    repeat

screen content_preview_knock():
    tag menu
    modal True
    zorder 250
    default elapsed = 0.0
    timer 0.05 repeat True action SetScreenVariable("elapsed", elapsed + 0.05)
    key "K_ESCAPE" action ShowMenu("content_preview_hub")
    key "K_RETURN" action ShowMenu("content_preview_hub")
    if elapsed >= 30.0:
        timer 0.01 action ShowMenu("content_preview_hub")

    $ phase, local = kd_kp_scene(elapsed)
    $ bad_phase = phase == "wrong"
    $ good_phase = phase == "correct"
    $ demo = bad_phase or good_phase
    $ beats = _KD_KNOCK_BAD if bad_phase else _KD_KNOCK_GOOD
    $ playing = kd_kp_pressed(local, beats) if demo else False
    $ count = kd_kp_beats(local, beats) if demo else 0
    $ complete = bad_phase and local >= 3.3 or good_phase and local >= 4.5
    $ wrong = bad_phase and local >= 3.3
    $ passed = good_phase and local >= 4.5

    add Solid("#030A12")
    add Solid("#10202B") xpos 0 ypos 0 xsize 1920 ysize 1080
    add Solid("#070C15") xpos 0 ypos 0 xsize 1920 ysize 1080 alpha 0.55
    # Vertical seams and doorframe: abstract Conclave airlock, no J25 footage.
    add Solid("#172C39") xpos 336 ypos 0 xsize 8 ysize 1080
    add Solid("#223B45") xpos 1559 ypos 0 xsize 8 ysize 1080
    add Solid("#263E4A") xpos 482 ypos 125 xsize 960 ysize 748
    add Solid("#0B1724") xpos 493 ypos 136 xsize 938 ysize 726
    add Solid("#1B3944") xpos 525 ypos 167 xsize 874 ysize 668
    add Solid("#071522") xpos 535 ypos 177 xsize 854 ysize 648
    # Keypad/access panel.
    add Solid("#315063") xpos 1310 ypos 417 xsize 130 ysize 216
    add Solid("#04121B") xpos 1321 ypos 428 xsize 108 ysize 194
    add Solid("#59B9BD" if passed else ("#D96868" if wrong else "#294F61")) xpos 1342 ypos 462 xsize 66 ysize 10
    add Solid("#7CBABBAA") xpos 1340 ypos 530 xsize 70 ysize 2
    text "LOCK / 07" xpos 1346 ypos 567 size 15 color "#A5C4D0" font "fonts/Rajdhani-SemiBold.ttf"

    # Atmosphere and top-level production treatment.
    add Solid("#57BFD6") xpos 80 ypos 80 xsize 78 ysize 3
    text "KAMI.CORE  /  ACCESS PROTOCOL":
        xpos 80 ypos 104 size 23 kerning 3 color "#9FC8D5"
        font "fonts/Rajdhani-SemiBold.ttf"
    text "CONTENT PREVIEW  02/02":
        xpos 80 ypos 146 size 19 kerning 2 color "#75939F"

    if phase == "intro":
        add Solid("#020A13D8")
        text "A SECRET KNOCK.":
            xalign 0.5 ypos 312 size 94 color "#F3F8F8"
            font "fonts/Rajdhani-SemiBold.ttf" at kd_kp_reveal
        text "UN CODE FRAPPÉ À LA PORTE.":
            xalign 0.5 ypos 434 size 36 color "#9BCCD6" at kd_kp_reveal
        add Solid("#74C9D7") xpos 772 ypos 540 xsize 376 ysize 3
        text "REMEMBER THE PATTERN.":
            xalign 0.5 ypos 594 size 39 color "#E1F3F5"
        text "MÉMORISEZ LE RYTHME.":
            xalign 0.5 ypos 648 size 25 color "#A4BEC8"

    elif phase == "learn":
        text "EVERY BEAT MATTERS":
            xalign 0.5 ypos 236 size 56 color "#F0F7F8"
            font "fonts/Rajdhani-SemiBold.ttf"
        text "CHAQUE COUP COMPTE":
            xalign 0.5 ypos 300 size 29 color "#A9C5CE"
        for i in range(5):
            $ x = 660 + 150 * i
            add Solid("#315D68") xpos x ypos 427 xsize 92 ysize 92
            add Solid("#071522") xpos (x + 6) ypos 433 xsize 80 ysize 80
            text ("•" if i < 3 else "—"):
                xpos (x + 46) ypos 438 xanchor 0.5 size 57 color ("#77D3C0" if i < 3 else "#F6DBA3")
        text "3 QUICK BEATS                 2 SLOW BEATS":
            xalign 0.5 ypos 566 size 32 color "#E7F2F1"
        text "3 COUPS RAPIDES                 2 COUPS LENTS":
            xalign 0.5 ypos 615 size 23 color "#AFCCD1"
        text "LISTEN. WAIT. KNOCK.":
            xalign 0.5 ypos 733 size 32 color "#6CCBDD" at kd_kp_pulse
        text "ÉCOUTEZ. ATTENDEZ. FRAPPEZ.":
            xalign 0.5 ypos 779 size 20 color "#A2BFC7"

    elif demo:
        # Lights, a pulsing contact target, the on-screen cue and explicit beat history.
        add Solid("#020811BB") xpos 551 ypos 207 xsize 812 ysize 570
        add Solid("#071B27") xpos 666 ypos 300 xsize 588 ysize 338
        add Solid("#132C37") xpos 676 ypos 310 xsize 568 ysize 318
        text ("ATTEMPT 01 / ESSAI 01" if bad_phase else "ATTEMPT 02 / ESSAI 02"):
            xalign 0.5 ypos 224 size 26 color "#ABC9D1" kerning 3
        $ disk_color = "#A6E0D1" if playing else "#466671"
        add Solid(disk_color) xpos 864 ypos 336 xsize 192 ysize 192
        add Solid("#0C2731") xpos (875 if playing else 886) ypos (347 if playing else 358) xsize (170 if playing else 148) ysize (170 if playing else 148)
        text ("KNOCK!" if playing else "WAIT..."):
            xalign 0.5 ypos 398 size 44 color ("#C8FFF0" if playing else "#94B5C0")
            font "fonts/Rajdhani-SemiBold.ttf"
        text ("FRAPPEZ !" if playing else "ATTENDEZ..."):
            xalign 0.5 ypos 465 size 20 color "#A5CAD0"

        # Progress pattern: filled beat = performed. Long separation is highlighted.
        for i in range(5):
            $ bx = 690 + i * 132
            $ c = "#83E0C5" if i < count else ("#E9D9A4" if i == count else "#456571")
            add Solid(c) xpos bx ypos 588 xsize (81 if i < 3 else 102) ysize (9 if i < count else 4)
            text ("%02d" % (i + 1)):
                xpos (bx + 42) ypos 607 xanchor 0.5 size 17 color "#9DBAC3"
        if local >= 2.0 and bad_phase and not wrong:
            text "TOO FAST!" xalign 0.5 ypos 675 size 37 color "#F2B8AC"
            text "TROP RAPIDE !" xalign 0.5 ypos 720 size 23 color "#DBA19A"
        if wrong:
            add Solid("#A7353B55")
            text "ACCESS DENIED":
                xalign 0.5 ypos 725 size 66 color "#FF9898"
                font "fonts/Rajdhani-SemiBold.ttf"
            text "ACCÈS REFUSÉ":
                xalign 0.5 ypos 802 size 30 color "#E6B1B1"
        elif passed:
            add Solid("#40A78333")
            text "CODE ACCEPTED":
                xalign 0.5 ypos 725 size 66 color "#9BF3D9"
                font "fonts/Rajdhani-SemiBold.ttf"
            text "CODE ACCEPTÉ":
                xalign 0.5 ypos 802 size 30 color "#A7DCCE"
        else:
            text "WATCH THE PAUSES / OBSERVEZ LES PAUSES":
                xalign 0.5 ypos 724 size 25 color "#BCD2D7"

    elif phase == "warning":
        add Solid("#030912D7")
        text "DON'T FORGET THE CODE.":
            xalign 0.5 ypos 305 size 78 color "#F4F7F8"
            font "fonts/Rajdhani-SemiBold.ttf" at kd_kp_reveal
        text "N'OUBLIEZ PAS LE CODE.":
            xalign 0.5 ypos 422 size 35 color "#BAD1D7"
        add Solid("#E7BE86") xpos 710 ypos 533 xsize 500 ysize 3
        text "ONE WRONG BEAT CAN CHANGE EVERYTHING.":
            xalign 0.5 ypos 592 size 32 color "#EED8B6"
        text "UN SEUL MAUVAIS COUP PEUT TOUT CHANGER.":
            xalign 0.5 ypos 642 size 22 color "#BDAE9F"

    else:
        add Solid("#020711E5")
        text "KAMI'S DESIRES":
            xalign 0.5 ypos 327 size 107 color "#F1FBFE"
            font "fonts/Rajdhani-SemiBold.ttf" at kd_kp_reveal
        text "ITCH.IO FREE GAME":
            xalign 0.5 ypos 503 size 43 color "#77D3DF" kerning 4
        text "JEU GRATUIT SUR ITCH.IO":
            xalign 0.5 ypos 563 size 25 color "#ADCCD3"
        text "CODED KNOCK / CODE SECRET":
            xalign 0.5 ypos 717 size 29 color "#E9F0EF"

    # Playback progress / unambiguous close, consistent with photo preview.
    add Solid("#24404F") xpos 55 ypos 1020 xsize 1810 ysize 4
    add Solid("#7ACED4") xpos 55 ypos 1020 xsize int(1810 * min(elapsed / 30.0, 1.0)) ysize 4
    textbutton "CLOSE / FERMER":
        xpos 1580 ypos 45 padding (16, 8)
        background Solid("#05131BE8") hover_background Solid("#145061")
        text_size 21 text_color "#BFD4DC" text_hover_color "#FFFFFF"
        action ShowMenu("content_preview_hub")


# --- content_preview_photo ---
# 30-second in-engine content preview; no story flags or J25 spoilers.
# Uses existing CGs, never bg_cg040 or the real J25 photo screen.
init python:
    import math

    # Each pan prioritizes the upper part of the CG (characters' faces),
    # instead of drifting toward torsos or empty corners of the scene.
    # Normalized coordinates refer to the original 1920x1080 CG.
    _KD_CP_SHOTS = (
        ("bg_cg006", (0.47, 0.36), (0.53, 0.29)),
        ("bg_cg014", (0.47, 0.32), (0.43, 0.26)),
        ("bg_cg025", (0.51, 0.34), (0.56, 0.29)),
    )

    def kd_cp_state(seconds):
        # 0-4 title; 4-20 camera demonstration (three pans + photos);
        # 20-26 photo contact-sheet; 26-30 end card.
        if seconds < 4.0:
            return -1, 0.0
        if seconds < 20.0:
            span = (seconds - 4.0) / 5.333333333
            return min(2, int(span)), span % 1.0
        return 3, 0.0

    def kd_cp_ease(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3.0 - 2.0 * t)

    def kd_cp_camera(shot, local):
        # Camera pans vertically and horizontally at 2.2x zoom.
        first, second = shot[1], shot[2]
        t = kd_cp_ease(max(0.0, min(1.0, (local - 0.08) / 0.67)))
        return (first[0] + (second[0] - first[0]) * t,
                first[1] + (second[1] - first[1]) * t)

    def kd_cp_cursor(local):
        # A simulated cursor follows the pans, then lands on shutter.
        t = kd_cp_ease(max(0.0, min(1.0, (local - 0.08) / 0.65)))
        if local > 0.63:
            u = kd_cp_ease((local - 0.63) / 0.12)
            return (960 + (1670 - 960) * u, 520 + (925 - 520) * u)
        return (600 + 600 * t, 700 - 470 * t)

    def kd_cp_projection(center, zoom=2.2):
        # Integer pixel offsets for Transform at 1920x1080.
        # Clamp to avoid exposing the outside of the background.
        mx = 0.5 / zoom
        cx = max(mx, min(1.0 - mx, center[0]))
        cy = max(mx, min(1.0 - mx, center[1]))
        return (int(960 - cx * 1920 * zoom),
                int(540 - cy * 1080 * zoom))

screen content_preview():
    tag menu
    modal True
    zorder 250
    default elapsed = 0.0
    timer 0.05 repeat True action SetScreenVariable("elapsed", elapsed + 0.05)
    key "K_ESCAPE" action ShowMenu("content_preview_hub")
    key "K_RETURN" action ShowMenu("content_preview_hub")
    if elapsed >= 30.0:
        timer 0.01 action ShowMenu("content_preview_hub")

    add Solid("#050A12")
    $ phase, local = kd_cp_state(elapsed)

    if phase == -1:
        text "KAMI'S DESIRES":
            align (0.5, 0.38) size 94 color "#E8F8FF"
            font "fonts/Rajdhani-SemiBold.ttf"
            at kd_cp_fade
        text "CONTENT PREVIEW  /  PHOTO MODE":
            align (0.5, 0.54) size 31 color "#6BD8ED" kerning 4
        text "APERÇU DU CONTENU  /  MODE PHOTO":
            align (0.5, 0.59) size 20 color "#A0B6C3" kerning 2

    elif phase < 3:
        $ shot = _KD_CP_SHOTS[phase]
        $ center = kd_cp_camera(shot, local)
        $ offset = kd_cp_projection(center)
        add Transform(shot[0], zoom=2.2, xpos=offset[0], ypos=offset[1],
                      xanchor=0.0, yanchor=0.0)
        add Solid("#03101D33")

        # Framing overlay.
        for x, y, sx, sy in ((125, 130, 1, 1), (1795, 130, -1, 1),
                              (125, 850, 1, -1), (1795, 850, -1, -1)):
            add Solid("#E3F5F7CC") xpos (x if sx > 0 else x - 76) ypos y xsize 76 ysize 3
            add Solid("#E3F5F7CC") xpos x ypos (y if sy > 0 else y - 76) xsize 3 ysize 76
        add Solid("#DEEEF9AA") xpos 938 ypos 540 xsize 44 ysize 2
        add Solid("#DEEEF9AA") xpos 960 ypos 519 xsize 2 ysize 44

        frame:
            xpos 55 ypos 35 padding (20, 12) background Solid("#06101AE8")
            vbox:
                spacing 3
                text "PHOTO MODE  ·  EXPLORE THE IMAGE" size 27 color "#E2F8FF"
                text "MODE PHOTO  ·  EXPLOREZ L'IMAGE" size 17 color "#9FBBC9"
        frame:
            xpos 55 ypos 920 padding (20, 12) background Solid("#06101AE8")
            vbox:
                spacing 4
                text "MOVE YOUR CURSOR TO REFRAME" size 26 color "#E8F7FB"
                text "DÉPLACEZ LE CURSEUR POUR RECADRER" size 18 color "#A9C2CF"

        # Simulated mouse pointer, not the player's real mouse.
        $ mx, my = kd_cp_cursor(local)
        add Text("◆", size=34, color="#FFFFFF",
                 outlines=[(2, "#10232E", 0, 0)]) xpos int(mx) ypos int(my)

        frame:
            xpos 1605 ypos 894 padding (18, 12)
            background Solid("#07202BDC")
            text "●  SNAP / PHOTO" size 23 color "#D7F5FA"

        if 0.77 < local < 0.80:
            add Solid("#FFFFFFDD")
        if local >= 0.81:
            frame at kd_cp_photo_pop:
                align (0.5, 0.5)
                xsize 745 ysize 465
                padding (13, 13)
                background Solid("#F4F0E5")
                vbox:
                    spacing 9
                    add Transform(shot[0], xysize=(719, 404))
                    text "PHOTO CAPTURED / PHOTO PRISE":
                        xalign 0.5 size 20 color "#21333C"

    elif elapsed < 26.0:
        text "YOUR EVIDENCE. YOUR PERSPECTIVE.":
            align (0.5, 0.13) size 46 color "#EDF9FF"
        text "VOS PREUVES. VOTRE POINT DE VUE.":
            align (0.5, 0.19) size 23 color "#9DC5D5"
        for i, shot in enumerate(_KD_CP_SHOTS):
            frame at kd_cp_gallery_in(i * 0.3):
                xpos (130 + i * 565) ypos (302 + (35 if i == 1 else 0))
                xsize 525 ysize 346 padding (12, 12)
                background Solid("#EAE8DE")
                vbox:
                    spacing 13
                    add Transform(shot[0], xysize=(501, 282))
                    text ("CAPTURE %02d" % (i + 1)):
                        xalign 0.5 size 21 color "#293C47"
        text "THREE FRAMES. COUNTLESS QUESTIONS.":
            align (0.5, 0.79) size 32 color "#C9DFE6"
        text "TROIS CLICHÉS. D'INNOMBRABLES QUESTIONS.":
            align (0.5, 0.84) size 19 color "#91ABBA"
    else:
        text "KAMI'S DESIRES":
            align (0.5, 0.35) size 102 color "#F0FCFF"
            font "fonts/Rajdhani-SemiBold.ttf"
            at kd_cp_fade
        text "ITCH.IO FREE GAME":
            align (0.5, 0.52) size 38 kerning 4 color "#77D7ED"
        text "JEU GRATUIT SUR ITCH.IO":
            align (0.5, 0.58) size 23 color "#B9D3DC"
        text "CONTENT PREVIEW  •  PHOTO MODE":
            align (0.5, 0.70) size 24 color "#E0E9EF"

    # Escape works throughout, including opening and closing cards.
    textbutton "✕  CLOSE / FERMER":
        xpos 1590 ypos 34 padding (14, 9)
        background Solid("#05131BAA") hover_background Solid("#124056DD")
        text_size 20 text_color "#BBD3DC" text_hover_color "#FFFFFF"
        action ShowMenu("content_preview_hub")

transform kd_cp_fade:
    alpha 0.0
    ease 0.65 alpha 1.0

transform kd_cp_photo_pop:
    alpha 0.0 zoom 1.07 rotate -2
    ease 0.24 alpha 1.0 zoom 1.0

transform kd_cp_gallery_in(delay=0):
    alpha 0.0 yoffset 40
    pause delay
    ease 0.5 alpha 1.0 yoffset 0
