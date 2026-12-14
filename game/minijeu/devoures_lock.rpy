# Les Dévorés J17 — contrôle des repères du montage.
# Pictogrammes abstraits : l'épreuve est un jeu d'observation, pas un plan de fabrication.
init python:
    DEVOUR_LOCK_ROUNDS = (
        (("■", "●", "▲"), (("■", "▲", "●"), ("■", "●", "▲"), ("●", "■", "▲")), 1),
        (("▲", "■", "●", "■"), (("▲", "■", "●", "■"), ("▲", "●", "■", "■"), ("■", "▲", "■", "●")), 0),
        (("●", "▲", "▲", "■", "●"), (("●", "▲", "■", "▲", "●"), ("▲", "●", "▲", "■", "●"), ("●", "▲", "▲", "■", "●")), 2),
    )

screen devoures_lock_round(round_index, errors):
    modal True
    zorder 245
    $ reference, candidates, correct = DEVOUR_LOCK_ROUNDS[round_index]

    add Solid("#030910E8")
    add Transform("images/background/scene/maintenance1.png", fit="cover", xysize=(1920,1080)) alpha .13
    frame:
        xalign .5 yalign .5 xsize 1280
        padding (48, 36)
        background Solid("#0B2030")
        vbox:
            spacing 25
            hbox:
                xfill True
                text _("ATELIER // CONTRÔLE DU CADENAS") size 39 color "#93D9EE" font "fonts/Rajdhani-SemiBold.ttf"
                text ("%d / %d" % (round_index + 1, len(DEVOUR_LOCK_ROUNDS))) xalign 1.0 size 33 color "#A6CAD7" font "fonts/Rajdhani-SemiBold.ttf"
            bar value StaticValue(round_index, len(DEVOUR_LOCK_ROUNDS)) xsize 1184
            text _("Retrouvez les repères dans le même ordre que le modèle.") size 27 color "#EAF3F8"
            frame:
                xfill True background Solid("#061019") padding (32, 24)
                hbox:
                    xalign .5 spacing 22
                    for symbol in reference:
                        frame:
                            padding (25, 16) background Solid("#163549")
                            text symbol size 50 color "#A6ECF7" font "fonts/SourceHanSansLite.ttf"
            hbox:
                xalign .5 spacing 15
                for index, pattern in enumerate(candidates):
                    button:
                        xsize 382 ysize 150
                        background Solid("#15384D")
                        hover_background Solid("#28607A")
                        action Return(index)
                        vbox:
                            align (.5, .5) spacing 15
                            hbox:
                                xalign .5 spacing 9
                                for symbol in pattern:
                                    text symbol size 30 color "#E4F6F9" font "fonts/SourceHanSansLite.ttf"
                            text ("A" if index == 0 else "B" if index == 1 else "C") xalign .5 size 20 color "#9ACAD9"
            if errors:
                text _("Elias : « Regarde les repères, on ne force pas. »") size 25 color "#E6BB73"
            textbutton _("Laisser Elias terminer"):
                style "kd_evolution_button" xalign .5
                action Return(-1)
    key "K_ESCAPE" action Return(-1)

label devoures_lock_calibration:
    $ _devoures_lock_round = 0
    $ _devoures_lock_errors = 0
    while _devoures_lock_round < len(DEVOUR_LOCK_ROUNDS):
        call screen devoures_lock_round(_devoures_lock_round, _devoures_lock_errors)
        if _return == -1:
            return False
        elif _return == DEVOUR_LOCK_ROUNDS[_devoures_lock_round][2]:
            play sound "audio/sfx_beep.mp3" volume .40
            $ _devoures_lock_round += 1
            $ _devoures_lock_errors = 0
        else:
            $ _devoures_lock_errors += 1
    return True
