# Direction audiovisuelle propre aux Dévorés.
init python:
    renpy.music.register_channel("devoures_ambience", mixer="sfx", loop=True)

image bg_devoures_stockage = DynamicDisplayable(automatic_scene_image_dynamic, "images/background/scene/devoures_stockage.png")
image bg_devoures_cafeteria_locked = DynamicDisplayable(automatic_scene_image_dynamic, "images/background/scene/devoures_cafeteria_locked.png")
image bg_devoures_cafeteria_table = DynamicDisplayable(automatic_scene_image_dynamic, "images/background/scene/cafeteria1.png")
image bg_cg078 = "images/background/cg/bg_cg078.png"
image bg_cg079 = "images/background/cg/bg_cg079.png"
image bg_cg080 = "images/background/cg/bg_cg080.png"

screen devoures_delivery_terminal():
    modal True
    zorder 245
    default panel = None
    default first_panel = None
    default calendar_seen = False
    default reception_seen = False

    add Solid("#02080E")
    add Transform("images/background/scene/sas2.png", fit="cover", xysize=(1920,1080)) alpha .13
    frame:
        xalign .5
        yalign .5
        xysize (1536,868)
        padding (38,30)
        background Solid("#091822F4")
        vbox:
            spacing 22
            text _("SAS // JOURNAL DE RAVITAILLEMENT") font "fonts/Rajdhani-SemiBold.ttf" size 46 color "#C2F3FF"
            text _("TERMINAL LOCAL • JOUR 21") font "fonts/Barlow-Medium.ttf" size 24 color "#80AFC0"
            add Solid("#234C60") xysize (1460,2)
            hbox:
                spacing 26
                vbox:
                    xsize 390
                    spacing 18
                    textbutton _("CALENDRIER"):
                        style "kd_evolution_button"
                        xfill True
                        action [SetScreenVariable("panel","calendar"), SetScreenVariable("calendar_seen",True), SetScreenVariable("first_panel",first_panel or "calendar")]
                    textbutton _("RÉCEPTIONS"):
                        style "kd_evolution_button"
                        xfill True
                        action [SetScreenVariable("panel","reception"), SetScreenVariable("reception_seen",True), SetScreenVariable("first_panel",first_panel or "reception")]
                    if calendar_seen and reception_seen:
                        text _("2 / 2 registres consultés") size 26 color "#8EBBCC"
                frame:
                    xysize (1044,550)
                    padding (34,30)
                    background Solid("#102A37")
                    vbox:
                        spacing 17
                        if panel == "calendar":
                            text _("RAVITAILLEMENT // LOT 07") font "fonts/Rajdhani-SemiBold.ttf" size 34 color "#A6E5F4"
                            text _("Prévision initiale") size 28 color "#9DBAC4"
                            text _("{s}JOUR 21{/s}") size 48 color "#82949D"
                            text _("CRÉNEAU MODIFIÉ") size 30 color "#F5C47A"
                            text _("JOUR 20") font "fonts/Rajdhani-SemiBold.ttf" size 62 color "#F5C47A"
                            text _("Révision validée : jour 18") size 28 color "#D5E4E9"
                            text _("Référence inchangée : LOT 07") size 28 color "#D5E4E9"
                        elif panel == "reception":
                            text _("DERNIÈRE RÉCEPTION // LOT 07") font "fonts/Rajdhani-SemiBold.ttf" size 34 color "#A6E5F4"
                            text _("RÉCEPTION CONFIRMÉE") size 30 color "#9CE3C5"
                            text _("JOUR 20  •  22:14") font "fonts/Rajdhani-SemiBold.ttf" size 58 color "#F5C47A"
                            text _("Colis en attente au sas") size 28 color "#D5E4E9"
                            text "0" font "fonts/Rajdhani-SemiBold.ttf" size 66 color "#D5E4E9"
                            text _("Identité du retrait : non renseignée") size 28 color "#9DBAC4"
                        else:
                            text _("Sélectionner un registre.") size 34 color "#9DBAC4"
            textbutton _("RELEVER L'ANOMALIE"):
                style "kd_evolution_button"
                xalign 1.0
                sensitive calendar_seen and reception_seen
                action Return(first_panel)
    key "K_ESCAPE" action NullAction()
