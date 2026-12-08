# Le résultat est enregistré avant l'ouverture de l'écran.
screen kd_route_vote_convergence(divergence=None):
    modal True
    zorder 230
    key "game_menu" action NullAction()
    add Solid("#030914E8")
    frame:
        xalign 0.5 yalign 0.5 xsize 1240
        background Solid("#102336")
        padding (52, 40)
        vbox:
            spacing 22
            text "KAMI.CORE // ARCHIVES" size 22 color "#80AFCA"
            text kd_evo("discovered") font "fonts/Rajdhani-SemiBold.ttf" size 43 color "#91DDF3" xalign 0.5
            if divergence in KD_EVOLUTION_DIVERGENCES:
                text kd_evo(divergence) size 30 color "#86DDB1" xalign 0.5
            fixed:
                xsize 1136 ysize 112
                add Solid("#80AFCA") xpos 567 ypos 2 xsize 2 ysize 32
                add Solid("#80AFCA") xpos 280 ypos 34 xsize 576 ysize 2
                add Solid("#658395") xpos 280 ypos 34 xsize 2 ysize 29
                add Solid("#88DDF3") xpos 854 ypos 34 xsize 2 ysize 29
                text kd_evo("upcoming") xpos 280 ypos 72 xanchor 0.5 size 24 color "#A8BAC7"
                text kd_evo("available") xpos 855 ypos 72 xanchor 0.5 size 24 color "#88DDF3"
            if divergence in KD_EVOLUTION_DIVERGENCES:
                text kd_evo("recorded") size 27 color "#E1EDF5" xmaximum 1136
            else:
                text kd_evo("unreleased") size 27 color "#E1EDF5"
            text kd_evo("redirect") size 25 color "#BCD5E4" xmaximum 1136
            textbutton kd_evo("proceed") style "kd_evolution_button" action Return() xalign 0.5
            textbutton kd_evo("menu") style "kd_evolution_button" action MainMenu(confirm=True) xalign 0.5
