# Les Dévorés J16 — réfutations facultatives de la réunion de crise.
# Un échec n'interrompt pas l'histoire et ne désigne personne comme coupable.
screen devoures_j16_refutation_screen(kind, wrong_count):
    modal True
    zorder 245
    if kind == "elen":
        $ claim = _("ACCUSATION : Elen aurait mangé les réserves.")
        $ evidence = _("Quelle information permet de contester cette accusation ?")
        $ answers = (
            _("Elen dit qu'elle aime les fraises."),
            _("Kami prévoit des portions adaptées à l'appétit de chaque représentant."),
            _("Elen tient un carnet de menus."),
        )
    else:
        $ claim = _("CONCLUSION : quelqu'un a forcément volé des caisses.")
        $ evidence = _("Quelle information manque pour l'affirmer ?")
        $ answers = (
            _("Le lecteur enregistre les arrivées, mais pas tous les retraits."),
            _("Le ravitaillement est prévu pour le vingt-et-un."),
            _("Les caisses étaient rangées sur des palettes."),
        )
    add Solid("#02080FEF")
    add Transform("images/background/scene/sas2.png", fit="cover", xysize=(1920,1080)) alpha .13
    frame:
        xalign .5
        yalign .5
        xysize (1490,780)
        padding (44,35)
        background Solid("#0A2030")
        vbox:
            spacing 23
            text _("CONCLAVE // RÉFUTATION") size 45 color "#A6E5F4" font "fonts/Rajdhani-SemiBold.ttf"
            text claim size 30 color "#F5C47A" font "fonts/Barlow-Medium.ttf"
            text evidence size 27 color "#EAF3F8"
            for index, answer in enumerate(answers):
                textbutton answer:
                    style "kd_evolution_button"
                    xfill True
                    action Return(index)
            if wrong_count:
                text _("Ce raisonnement ne suffit pas à réfuter l'affirmation. Choisissez un fait vérifiable.") size 24 color "#E6BB73"
            textbutton _("Laisser le débat se poursuivre"):
                style "kd_evolution_button"
                xalign 1.0
                action Return(-1)
    key "K_ESCAPE" action Return(-1)

label devoures_j16_refute(kind):
    $ _dev16_refutation_errors = 0
    while _dev16_refutation_errors < 2:
        call screen devoures_j16_refutation_screen(kind, _dev16_refutation_errors)
        if _return == -1:
            return False
        if (kind == "elen" and _return == 1) or (kind == "vol" and _return == 0):
            play sound "audio/sfx_beep.mp3" volume .35
            return True
        $ _dev16_refutation_errors += 1
    return False
