# J3 — réalisation locale, sans ressources supplémentaires.
init python:
    renpy.music.register_channel("day3_polish_ambience", mixer="sfx", loop=True)

transform day3_polish_wake:
    align (.5, .5)
    zoom 1.045
    blur 7
    yoffset 10
    ease 1.7 blur 0 yoffset 0 zoom 1.0

transform day3_polish_cg_in:
    align (.5, .5)
    zoom 1.025
    ease 2.5 zoom 1.065

transform day3_polish_cg_reveal:
    align (.5, .5)
    zoom 1.09
    ease .65 zoom 1.02

transform day3_polish_emotion:
    align (.5, .5)
    zoom 1.015
    ease 5.0 zoom 1.075

transform day3_polish_walk:
    align (.5, .5)
    zoom 1.035
    yoffset 0
    ease .6 yoffset -5
    ease .6 yoffset 0
    repeat

transform day3_polish_corner(direction=1):
    align (.5, .5)
    zoom 1.10
    xoffset (-28 * direction)
    rotate (-1.5 * direction)
    ease .38 xoffset (15 * direction) rotate (1.0 * direction)
    ease .45 xoffset 0 rotate 0 zoom 1.055

transform day3_polish_limen:
    align (.5, .5)
    zoom 1.025
    ease 8.0 zoom 1.065

transform day3_polish_sleep:
    align (.5, .5)
    zoom 1.045
    ease 3.0 zoom 1.0

init python:
    # Compatibilité chargement : d'anciennes sauvegardes peuvent désérialiser
    # une référence à store.build_arg pendant un reload Ren'Py.
    def build_arg(title):
        low = title.lower()

        if "ration" in low:
            icon = "⌬"
            desc = "Sécurité minimale contre la faim et le chaos."
        elif "orbite" in low or "dépress" in low:
            icon = "◉"
            desc = "Dépendance logistique et fragilité structurelle."
        elif "énoncé" in low or "precis" in low:
            icon = "⟡"
            desc = "Texte exact, conséquences juridiques immédiates."
        elif "appro" in low or "inégal" in low:
            icon = "⬢"
            desc = "Ruptures passées et files de pénurie."
        elif "échange" in low or "discret" in low:
            icon = "◌"
            desc = "Réseaux d'entraide clandestins déjà en place."
        elif "avant" in low:
            icon = "+"
            desc = "Mémoire d'un système ancien imparfait mais vivant."
        else:
            icon = "•"
            desc = "Argument."

        return {"title": title, "desc": desc, "icon": icon}

default j3_wakeup_trace_attempts = 0
default j3_corridor_trace_attempts = 0
default j3_codex_dot = False
default j45_vote_codex_active = False
default day3_cafeteria_route_kael_seen = False
default day3_cafeteria_route_julian_seen = False
# Empêche de créditer plusieurs fois la récompense de la réfutation de Julian.
default day3_julian_clash_rewarded = False
# TEMPORAIRE : imposer un NON au Jour 3 jusqu'à la fin de la route adoptée.
default day3_force_rejection_temporary = False
# Course des 3 virages : nombre de réussites + malus/bonus d'influence sur Tomas,
# appliqué au vote après la remise à zéro des adhésions (phase 1 du débat).
default day3_corridor_success = 0
default tomas_corridor_delta = 0

init 4 python:
    DAY3_VOTE_ARGUMENTS = {
        "monde_avant": {
            "title": "Le monde d'avant",
            "category": "Mémoire politique",
            "summary": "Julian présente l'avant-Kami comme une preuve que la circulation libre peut exister.",
            "origin": "Entendu auprès de Julian avant la cafétéria.",
            "card": "gui/day3/argument_card_world_before.png",
        },
        "enonce_precis": {
            "title": "L'énoncé précis",
            "category": "Texte du vote",
            "summary": "La formulation exacte devient décisive : elle engage plus qu'une simple autorisation d'échange.",
            "origin": "Déduit pendant la discussion à la cafétéria.",
            "card": "gui/day3/argument_card_exact_wording.png",
        },
        "echanges_discrets": {
            "title": "Échanges discrets déjà actifs",
            "category": "Réseaux informels",
            "summary": "Des échanges informels existent déjà. Les nier ne les fait pas disparaître.",
            "origin": "Observé dans la salle de stockage.",
            "card": "gui/day3/argument_card_exact_wording.png",
        },
    }

    def day3_vote_bootstrap():
        store.j2_vote_codex_unlocked = True
        if "DAY2_VOTE_ARGUMENTS" in globals():
            for _arg_id, _arg_data in DAY3_VOTE_ARGUMENTS.items():
                if _arg_id not in DAY2_VOTE_ARGUMENTS:
                    DAY2_VOTE_ARGUMENTS[_arg_id] = _arg_data

    def day3_vote_argument_drop(drags, drop, arg_id):
        if drop is not None and getattr(drop, "drag_name", "") == "day3_briefcase_drop":
            if day2_vote_add_argument(arg_id):
                store.j3_codex_dot = True
                return True
        renpy.restart_interaction()
        return False

screen day3_current_vote_codex(called=False):
    modal True
    zorder 200
    $ vote_codex_j45 = getattr(store, "j45_vote_codex_active", False)
    add Solid("#080d12")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1720
        ysize 960
        padding (28, 24)
        background Solid("#07151ef5")
        vbox:
            spacing 18
            hbox:
                xfill True
                vbox:
                    spacing 4
                    text "Codex" size 22 color "#3a9fca"
                    text "Prochain vote" size 48 color "#daeaf5" font "fonts/Rajdhani-SemiBold.ttf"
                textbutton "Retour":
                    xalign 1.0
                    yalign 0.5
                    xsize 150
                    background Solid("#1a2530")
                    hover_background Solid("#2d3a45")
                    text_color "#dff8ff"
                    action If(called, Return(), Hide("day3_current_vote_codex"))
            hbox:
                spacing 22
                frame:
                    xsize 500
                    yfill True
                    padding (22, 18)
                    background Solid("#0d2230")
                    vbox:
                        spacing 12
                        text "Vote en cours" size 30 color "#dff8ff" font "fonts/Rajdhani-SemiBold.ttf"
                        if vote_codex_j45:
                            text "Autoriser ou non les déplacements entre les districts." size 22 color "#dff8ff"
                            text "Moment prévu : Jour 6, 14h00" size 19 color "#9ed8ff"
                        else:
                            text "Ça serait bien qu'on réautorise le commerce comme avant." size 22 color "#dff8ff"
                            text "Moment prévu : Jour 3, 14h00" size 19 color "#9ed8ff"
                        text "Résumé neutre" size 21 color "#70c6e8"
                        if vote_codex_j45:
                            text "Le texte promet une circulation plus libre des personnes entre districts. Ses effets restent incertains selon les frontières, la sécurité et les capacités d'accueil." size 20 color "#b8d8e4"
                        else:
                            text "Le texte promet une circulation plus libre des biens. Ses effets restent incertains selon les districts, les procédures et les risques locaux." size 20 color "#b8d8e4"
                        null height 8
                        text "Arguments découverts" size 24 color "#dff8ff" font "fonts/Rajdhani-SemiBold.ttf"
                        for arg_id in dossier_prop_args("p1_vote_commerce"):
                            if arg_id in j2_vote_arguments:
                                $ arg = DAY2_VOTE_ARGUMENTS[arg_id]
                                frame:
                                    xfill True
                                    padding (12, 10)
                                    background Solid("#123044")
                                    vbox:
                                        spacing 3
                                        text kd_tr(arg["title"]) size 21 color "#ffffff" font "fonts/Rajdhani-SemiBold.ttf"
                                        text kd_tr(arg["summary"]) size 17 color "#b8d8e4"
                                        text kd_tr(arg["origin"]) size 15 color "#74a8ba"
                            else:
                                frame:
                                    xfill True
                                    padding (12, 12)
                                    background Solid("#111820")
                                    text "Argument non découvert" size 18 color "#526d79"
                fixed:
                    xfill True
                    yfill True
                    draggroup:
                        for cidx, col_data in enumerate(DAY2_VOTE_COLUMNS):
                            $ col_id = col_data[0]
                            $ col_label = col_data[1]
                            drag:
                                drag_name ("day2_vote_col_%s" % col_id)
                                draggable False
                                droppable True
                                xpos (20 + cidx * 340)
                                ypos 0
                                xsize 318
                                ysize 810
                                frame:
                                    xfill True
                                    yfill True
                                    padding (14, 14)
                                    background Solid("#0c1d29")
                                    vbox:
                                        spacing 8
                                        text kd_tr(col_label) xalign 0.5 size 28 color "#dff8ff" font "fonts/Rajdhani-SemiBold.ttf"
                                        text "Glisse les portraits ici." xalign 0.5 size 16 color "#6797aa"
                        for cid in DAY2_VOTE_CHARACTER_ORDER:
                            $ card_x, card_y = day2_vote_card_xy(cid)
                            $ cdata = DAY2_VOTE_CHARACTERS[cid]
                            drag:
                                drag_name ("day2_vote_char_%s" % cid)
                                xpos card_x
                                ypos card_y
                                xsize 142
                                ysize 116
                                draggable True
                                droppable False
                                dragged (lambda drags, drop, cid=cid: day2_vote_position_dragged(cid, drags, drop))
                                frame:
                                    xfill True
                                    yfill True
                                    padding (7, 7)
                                    background Solid("#182d3a")
                                    vbox:
                                        spacing 3
                                        add cdata["portrait"] xalign 0.5 xysize (62, 62)
                                        text "[cdata['name']]" xalign 0.5 size 17 color "#dff8ff"

screen day3_phone_vote_notice():
    modal True
    zorder 160
    add Solid("#02050bd9")
    fixed:
        xalign 0.5
        yalign 0.5
        xsize 560
        ysize 940
        add "gui/day3/phone_frame.png" xalign 0.5 yalign 0.5
        add kd_day3_phone_vote_art() xpos 65 ypos 82
        vbox:
            xpos 96
            ypos 168
            xsize 365
            spacing 18
            text "Dossier actif" size 25 color "#9ed8ff" font "fonts/Rajdhani-SemiBold.ttf"
            text "Ça serait bien qu'on réautorise le commerce comme avant." size 22 color "#dff8ff"
            text "Arguments rangés : [day2_vote_argument_count()] / [len(DAY2_VOTE_ARGUMENTS)]" size 20 color "#b8d8e4"
            text "Les positions restent modifiables dans le Codex." size 19 color "#74a8ba"
        hbox:
            xpos 112
            ypos 688
            spacing 28
            imagebutton:
                idle "gui/day3/phone_icon_vote.png"
                hover "gui/day3/phone_icon_vote.png"
                action Return("codex")
            imagebutton:
                idle "gui/day3/phone_icon_codex.png"
                hover "gui/day3/phone_icon_codex.png"
                action Return("codex")
        textbutton "Continuer":
            xpos 175
            ypos 802
            xsize 210
            background Solid("#123044")
            hover_background Solid("#1c526b")
            text_color "#dff8ff"
            action Return("continue")

screen day3_argument_briefcase(arg_id):
    $ arg = DAY3_VOTE_ARGUMENTS[arg_id] if arg_id in DAY3_VOTE_ARGUMENTS else DAY2_VOTE_ARGUMENTS[arg_id]
    use vote_argument_briefcase(arg_id, arg, "day3_argument_card", "day3_briefcase_drop", day3_vote_argument_drop)

label day3_play_wakeup_trace:
    call trace_qte_run(mg_id="trace_day3_wakeup", title="RÉVEIL — JOUR 3", path_type="curve_right", time_limit=7.0, wait_time=0.8, tolerance=60, max_errors=4, anchor_x=930, anchor_y=640, required=True) from _call_trace_qte_run_3
    return True

label day3_play_corridor_trace:
    call trace_qte_run(mg_id="trace_day3_corridor", title="VIRAGE SERRÉ", path_type="arc", time_limit=5.0, wait_time=0.5, tolerance=58, max_errors=4, anchor_x=960, anchor_y=650, required=False) from _call_trace_qte_run_4
    if _return != "FAIL":
        "Je prends le virage sans ralentir."
        return True
    else:
        "Mon épaule tape contre le mur. Nyra ne ralentit même pas."
        return False

label day3_collect_vote_argument(arg_id):
    $ day3_vote_bootstrap()
    if day2_vote_add_argument(arg_id):
        $ j3_codex_dot = True
        $ chapter1_check_complete_dossier()
    return


# ============================================================================
# JOUR 3 — Canon (réécriture)
# Structure : réveil (froid) → cafétéria (douceur) → clash Julian (tension)
#            → transition (accalmie) → Conclave : débat 3 phases avec
#              2 cliffhangers → vote (unanimité réelle).
# ============================================================================

# Transforms d'ambiance du Jour 3.
init -1:
    # Secousse « course » appliquée au décor de couloir pendant que les persos courent.
    transform day3_run_shake:
        subpixel True
        block:
            linear 0.06 yoffset 6 xoffset -4
            linear 0.06 yoffset -5 xoffset 5
            linear 0.06 yoffset 4 xoffset -3
            linear 0.06 yoffset 0 xoffset 0
            repeat

label _3_CANON:

    $ day_id = 3
    $ current_day = 3
    $ noam_has_juliette_drawing = True
    $ day3_vote_bootstrap()
    $ current_period = "Matin"
    $ cafeteria_food_level = "medium"

    scene black
    play day3_polish_ambience "audio/sfx_clim.mp3" loop volume .12 fadein .45
    $ kd_music_cue(audio.music_daily_01, fadein=1.0, fadeout=0.6)

    pause 0.5

    think "Je me suis réveillé tout seul. Pas de hurlement de Kami, pas d'alarme. C'est presque suspect."
    think "Quatorze heures. Rien que d'y penser, j'ai l'estomac en vrac."
    scene bg_cg012 at adaptive_fullscreen, day3_polish_wake with Dissolve(.45)
    $ blink()
    play sound "audio/sfx_heartbeat.mp3" volume .20
    think "Un seul non. C'est tout ce qu'il faut pour que ça rate."
    think "Je regarde l'heure. Encore. Elle n'a pas bougé assez vite à mon goût."
    think "Je saisis ma tablette. J'aimerais bien que ce vote change quelque chose pour Juliette, mais je vais attendre de voir le texte avant de me décider."
    if j2_mara_aggression_seen:
        think "J'ai repensé au dîner une bonne partie de la nuit. Tomas avait tellement peur qu'il s'est même excusé de pas avoir fini son thé. J'espère qu'il viendra manger ce matin."

    stop day3_polish_ambience fadeout .25
    play sound sfx_announce volume .8
    pause .4

    # ── Diffusion du matin : Kami joueuse mais tranchante ──
    stop music fadeout 1.0
    scene bg_diffusion_taquin at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    # Pas de relance musicale : continuité ou silence.

    kami "Booooonjour, mes douze petites consciences ! Vous avez une mine à faire pâlir mes caméras."
    kami "Pas dormi ? Tant mieux ! Une décision historique mérite quelques cernes. C'est plus photogénique."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "AUJOURD'HUI... C'EST LE JOUR DU VOOOOOTE ! Oui ! Le premier ! J'ai préparé des effets sonores et tout !"
    kami "L'un de vous a griffonné une idée sur une feuille. Dans quelques heures, on saura si elle mérite de devenir une règle... ou du papier recyclé."

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Un seul « non » et pouf ! Plus d'amendement. Je sais, je me répète. Mais c'est tellement délicieux que je ne m'en lasse pas."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Soyez gentils les uns avec les autres, surtout ! De petits sourires, des encouragements, aucune menace... ou presque."
    kami "Conclave, quatorze heures. Douze sièges, douze têtes. J'aimerais beaucoup qu'il y ait autant de têtes en repartant."

    pause 0.3
    hide screen kami_broadcast_ui
    hide screen kami_overlay
    stop music fadeout .6

    pause 0.8
    scene bg_cg012 at adaptive_fullscreen with fade

    think "J'aimerais bien qu'on réussisse ce premier vote. Mais je ne veux pas voter pour une règle dont on ignore les conséquences."
    scene bg_chambre at adaptive_fullscreen with Dissolve(.35)
    $ kd_music_cue(audio.music_daily_01, fadein=1.0, fadeout=0.6)
    think "Je m'habille et vérifie que ma tablette est chargée."
    think "D'abord manger. Ensuite, il faudra voir ce que Kami a vraiment écrit."

    # Trajet jouable : chambre -> dortoir -> couloir -> cafétéria.
    # Kael et Julian peuvent être croisés, mais leurs dialogues restent optionnels.
    $ day3_cafeteria_route_kael_seen = False
    $ day3_cafeteria_route_julian_seen = False
    $ current_scene_active = "_3_ROUTE_CAFETERIA"
    $ corridor_current = "dortoir"
    $ room_scene_indices["chambre"] = 2
    stop music fadeout .6
    jump CHAMBRE_TP


label _3_OPT_KAEL_DIAL:
    call MAYBE_PLAY_SCRIPTED_DOOR("dortoir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_158
    scene bg_dortoir at adaptive_fullscreen with dissolve
    $ day3_cafeteria_route_kael_seen = True

    think "Kael est assis dans le dortoir. Il fait tourner sa tablette entre ses doigts sans jamais l'allumer. Il a cette tête qu'on fait devant une machine en panne."

    $ showGroup([
        ("noam", "neutre", 0.20),
        ("kael", "fatigue", 0.65),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "kael", duration=.40)
    $ kd_queue_character_motion("kael", "exhausted")
    kael fatigue "Ah... Noam. J'ai entendu des pas. J'espérais presque que ce soit un technicien."

    think "Il a l’air d’avoir très peu dormi."

    noam "Tu descends manger, ou tu as décidé de t'installer dans ce couloir ?"

    kael reflechit "Dans une minute. J'essaie de penser à autre chose qu'au vote. Tu vois comme ça marche bien."

    noam "C'est toujours le commerce qui te travaille ?"

    kael inquiet "J'en entends qui disent que ça ne changera rien. Et d'autres qui parlent déjà comme si tout était gagné."
    $ kd_direct.shot("medium", "kael", duration=.55, hold=3)
    kael inquiet "Sur Orbite, une livraison retardée peut tuer des gens. Et une livraison mal contrôlée aussi. Je suis censé être rassuré par quoi, exactement ?"

    kael mefiant "Nos cargaisons, on les attend pendant des semaines. Si ça change demain, je fais quoi ? Je croise les doigts ?"

    $ kd_direct.shot("close", "kael", duration=.55, hold=2)
    pause .35
    think "Kael serre sa tablette si fort que ses doigts blanchissent."

    # Déblocage optionnel de l'argument « Risque de dépressurisation » (sinon disponible au Jour 2).
    call day3_collect_vote_argument("orbite") from _call_day3_collect_vote_argument_orbite

    think "Kael baisse les yeux vers sa tablette sans l’allumer."

    noam "Donc... tu penses voter contre ?"

    kael surpris "Non ! Enfin... je suis plutôt pour. Sur le principe."
    kael doute "Sauf que... j'en sais rien. C'est bien ça, le problème."
    $ kd_direct.shot("medium", "kael", duration=.65, hold=3)
    kael culpabilite "Je t'ai raconté pour la cloison, hier. Les deux personnes... Enfin, tu sais."
    kael inquiet "Je veux plus avoir à choisir comme ça. Pas sur un coup de tête."
    kael inquiet "Et je déteste que les autres me regardent comme si j'avais toutes les réponses."

    noam "Ouais... Mais si on ne change rien, les pénuries restent. C'est ça qui me rend dingue."

    kael calme "Ouais... On verra quand on aura le bulletin devant nous."
    kael sourire "Merci d'être passé. Au moins, j'ai arrêté de fixer ma tablette pendant deux minutes."

    $ kd_direct.end()
    $ hideGroup()

    think "Je le laisse avec sa tablette. Ça m'étonnerait qu'il mange quoi que ce soit ce matin."

    pause 0.5
    jump DORTOIR_TP

label _3_OPT_JULIAN_DIAL:
    scene expression Image(corridor_background("cafeteria")) at adaptive_fullscreen with dissolve
    $ day3_cafeteria_route_julian_seen = True
    think "Julian tapote le distributeur. Il croit vraiment que ça va l'aider ?"

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("julian", "joie", 0.75),
    ])

    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("noam", "julian", duration=.40)
    julian joie "Noam ! Quelle journée ! On pourrait entrer dans l'histoire d'ici quelques heures !"
    noam sourire "T'as pris combien de cafés avant de dire bonjour ?"
    $ kd_queue_character_motion("julian", "laugh")
    julian rire "Un seul, mais il suffit de savoir se motiver. Tu devrais essayer devant un miroir."
    play sound "audio/sfx_drop.mp3" volume .35
    "La tasse de Julian déborde. Il la retire trop tard et se brûle les doigts."
    $ kd_queue_character_motion("julian", "shock")
    $ kd_direct.shot("reaction", "julian", duration=.2, hold=1)
    with hpunch
    julian colere "AÏE ! Cette machine a décidé de saboter mon discours !"
    noam sourire "Tu peux toujours lui expliquer ton programme. Peut-être qu'elle votera pour toi."
    julian sourire "Très spirituel. Mais imagine : des gens qui achètent et vendent sans supplier Kami de leur donner la permission. On peut y arriver."
    noam inquiet "À condition que tout le monde accepte aussi la disparition des rations. J'ai croisé Kael, il n'est pas tranquille."
    $ kd_direct.shot("medium", "julian", duration=.4, hold=2)
    julian reflexion "Je sais. C'est précisément pour ça qu'il faut parler aux indécis. Il faut les amener avec nous."
    noam calme "Les convaincre, pas les coincer dans un couloir jusqu'à ce qu'ils disent oui."
    julian sourire "Je sais faire la différence, Noam. Et crois-moi, je sais parler aux gens."
    noam reflechit "C'est justement ce qui m'inquiète."
    julian taquin "Tu t'inquiètes trop. Ça ne fait pas gagner des élections, tu sais."
    noam neutre "On n'est pas en campagne."
    julian sourire "Pas officiellement."
    $ kd_direct.shot("retreat", duration=.45, hold=0)
    $ kd_direct.end()
    think "Il part avant que je puisse répondre. Il a l'assurance de quelqu'un qui n'imagine pas une seule seconde être le problème."

    call day3_collect_vote_argument("monde_avant") from _call_day3_collect_vote_argument_monde_avant

    $ hideGroup()

    return

label _3_CAFETERIA_ARRIVE:
    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_159
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    think "Ça parle fort à une table, pas du tout à l'autre. On dirait que personne n'a dormi."
    think "J'avais envie d'un petit-déjeuner tranquille. Manifestement, ce n'est pas aujourd'hui."

    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.6)

    $ showGroup([
        ("noam", "neutre", 0.82),
        ("elen", "joie", 0.22),
        ("iris", "fatigue", 0.50),
    ])

    pause 0.3

    $ hideGroup()
    scene bg_cg013 at adaptive_fullscreen, day3_polish_cg_reveal with Dissolve(.3)
    $ unlock_gallery_image("bg_cg013")

    think "Il y a des noix partout dans le bol d'Elen. Iris penche la tête pour essayer de voir ce qu'il y a dessous."

    pause 0.3

    iris "C'est quoi, ce truc ? Tu as vidé les poubelles du distributeur dans ton bol ?"

    play sound "audio/sfx_exclamation.mp3" volume .25
    with hpunch
    elen "C'est. Mon. CHEF-D'ŒUVRE !"

    iris "Chaque fois que tu annonces un chef-d'œuvre, je m'attends à devoir appeler les secours."

    elen "Mais naaaan, ch'est des pâtes, des noix et une touche checrète !"
    "Elle parle la bouche pleine, incapable de s'en empêcher."

    iris "Une touche secrète. C'est comme ça qu'on finit à l'infirmerie avec une allergie incompréhensible."

    elen "Goumi a approuvé ! Il a même fait bip !"
    elen "Un robot qui fait bip, c'est forcément bon signe ! Enfin... presque."

    iris "Je te rappelle qu'il fait aussi bip quand il lave les tables."

    think "Elen goûte une bouchée et sourit immédiatement."

    elen "MMMMH ! C'est encore meilleur que dans ma tête !"

    iris "Elle a survécu à la première bouchée. Je suis presque déçue."

    elen "J'ai le droit d'être heureuse, moi ! Tu devrais essayer, ça change la vie !"

    iris "Je le serai quand tu auras fini de mâcher."

    think "Je prends du pain et du jus. J'ai pas envie de goûter le reste."

    scene bg_cg013_1 at adaptive_fullscreen, day3_polish_cg_in with Dissolve(.22)
    think "Elen me regarde avec de grands yeux suppliants, puis me montre son bol."

    elen "T'as vu ? Mon regard irrésistible ! Goumi n'a pas pu dire non !"

    iris "Tu as surtout appuyé six fois sur le bouton, non ?"

    elen "C'est parce que j'ai pratiqué ! Regarde, je peux le refaire !"

    scene bg_cg013 at adaptive_fullscreen, day3_polish_emotion with Dissolve(.3)
    stop music fadeout .7
    pause .55

    iris inquiet "Dis... tu n'as pas peur ? Même une toute petite seconde ?"

    elen triste "Bien sûr que j'ai peur ! J'ai peur depuis qu'on s'est réveillés ici."
    elen triste "Mais si je me mets à pleurer devant chaque assiette, je vais faire quoi pendant trente jours ?"
    elen content "Alors je mange. Et j'essaie de faire comme si tout allait bien. C'est idiot ?"

    iris surpris "...Non."
    pause .5

    elen taquin "Tu avais préparé un sermon, pas vrai ?"

    iris triste "Un tout petit."

    elen taquin "Vas-y ! Promis, je l'écoute entre deux bouchées."

    $ kd_queue_character_motion("iris", "sigh")
    iris fatigue "Non. Pour une fois, je vais te laisser tranquille."

    think "Elias arrive juste au moment où la conversation devient presque touchante. Il pose son plateau, cale sa tasse de café contre son assiette et regarde le bol."

    # On quitte le CG (où les persos sont déjà dessinés) et on regroupe TOUS les
    # locuteurs présents dans un seul showGroup, complété à chaque nouvelle arrivée.
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([
        ("elen", "joie"),
        ("iris", "taquin"),
        ("elias", "neutre"),
    ])

    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.6)
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "elias", duration=.40)
    elias sourire "Salut ! Euh... tu as perdu un pari, Elen ?"
    elen joie "C'est mon petit-déjeuner de championne ! Tu veux goûter ?"
    elias peur "Oh, non merci. Moi, je mise sur les protéines. J'ai un programme, tu comprends."
    "Il prend une longue gorgée de café avant de se pencher sur le bol d'Elen."
    $ kd_direct.two_shot("iris", "elias", duration=.40)
    iris taquin "Enfin un témoin ! Je commençais à croire que j'étais la seule à voir ce bol."
    elen desaccord "Vous êtes insupportables ! C'est VOUS qui ne savez pas manger !"
    elias sourire "Avec ça, tu auras faim dans une heure. Moi, j'ai pris des œufs et du poulet. Des vraies protéines !"
    elen surpris "DU POULET ?! À CETTE HEURE-CI ?! Mais tu es fou !"
    call kd_vn_reaction("elen", "surpris", "#ff9c55")
    iris taquin "Je ne pensais pas dire ça, mais... Elen a raison."
    elias colere "Quoi ?! Le poulet, c'est parfaitement normal ! Vous avez un problème avec les poulets ?!"
    elen sourire "Bon ! Vous êtes officiellement interdits de commenter mon assiette. Et le vote aussi. Juste cinq minutes !"
    $ kd_direct.shot("medium", "elias", duration=.4, hold=2)
    elias inquiet "J'aimerais bien. Mais j'ai l'impression d'avoir un compte à rebours dans le crâne. Vous avez décidé, vous ?"
    iris fatigue "Je lirai le texte. Hier, on a débattu pendant des heures d'une phrase écrite comme une liste de courses."
    elen inquiet "Mais à force de vouloir être sûrs de tout, on va rester coincés à attendre qu'une autre personne décide."
    noam calme "J'ai peur de ce qu'on risque de supprimer. Mais j'ai aussi peur de ce qui arrivera si on ne change jamais rien."
    elen joie "Voilà ! C'est exactement ce que je voulais dire ! Alors écoutez bien..."

    # Gros plan sur Elen via showGroup : le sprite reste suivi par le système
    # d'autofocus du jeu (caméra bgcam + master), sans "show" concurrent.
    # Les autres sortent du cadre, Elen passe au centre, puis la caméra
    # effectue son recadrage habituel dès sa réplique.
    $ kd_direct.end()
    $ showGroup([("elen", "joie", 0.5)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("medium", "elen", duration=.25, hold=1)
    play sound "audio/sfx_exclamation.mp3" volume .25
    elen joie "Moi, je voterai POUR !"
    $ kd_direct.end()

    pause 0.4

    think "Elle parle si fort que les voisins de table se retournent. Iris lui fait signe de baisser le ton, mais Elen continue de sourire."

    # Retour au plan collectif : showGroup replace Elen et les autres,
    # puis l'autofocus se recadre sur Iris à sa prochaine réplique.
    $ showGroup([
        ("elen", "joie"),
        ("iris", "reflechit"),
        ("elias", "sourire"),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elen", "iris", duration=.40)
    iris reflechit "Tu annonces ça comme si tu choisissais un dessert."

    elen inquiet "Tu crois que j'ai décidé ça pour rigoler ? J'y ai pensé toute la nuit."
    $ kd_direct.shot("medium", "elen", duration=.55, hold=3)
    elen triste "Je sais que des gens nous regardent, peut-être même ma famille. Si je reviens sans avoir rien tenté, je leur raconterai quoi ?"

    iris reflechit "..."

    elias sourire "Bon... dit comme ça, je comprends."

    $ kd_direct.end()
    think "Julian s’approche avec son café quand il entend Elen parler du vote."
    $ showGroup([
        ("elen", "joie"),
        ("iris", "hesitation"),
        ("elias", "neutre"),
        ("julian", "neutre"),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("julian", "elen", duration=.40)
    julian "On parle d'un vote favorable ? Je savais que je trouverais des gens raisonnables ici !"

    elen rire "Bienvenue au club ! Il nous manque une devise et des badges !"

    julian sourire "Évidemment que je suis pour ! Et Elen a déjà commencé à faire campagne à ma place. Je suis presque jaloux !"

    iris hesitation "Julian... tu n'es pas obligé d'en faire un spectacle."

    julian reflechit "Un spectacle ? Je dis juste ce que je vais voter ! Ça vous dérange, maintenant, qu'on soit francs ?"

    think "Plusieurs personnes aux tables voisines nous regardent maintenant. Elen n’a pas l’air de s’en rendre compte."

    elen taquin "Bon ! Qui d'autre est pour ? Je promets de ne pas noter les noms !"

    think "Julian lève la main très haut et vérifie du coin de l’œil si on le regarde."

    julian rire "POUR ! J'ai répondu assez fort pour ceux du fond ?"

    think "Tout le monde se tourne vers moi."

    $ kd_direct.shot("wide", duration=.35, hold=0)
    noam reflechit "Et tu ne veux même pas lire la version définitive ?"

    elen colere "Mais j'ai réfléchi ! Arrêtez de me regarder comme si j'avais choisi au hasard !"

    iris fatigue "Vous pouvez baisser d'un ton ? Kael vient littéralement de fuir la table."

    elias "Je penche pour. Mais si ça n'aide pas vraiment les gens à travailler et à obtenir ce qui manque, on aura voté pour quoi ?"

    $ kd_direct.end()
    think "Kael tente de passer avec son plateau. Elen lui barre la route en souriant."

    $ showGroup([
        ("elen", "joie"),
        ("iris", "fatigue"),
        ("elias", "neutre"),
        ("julian", "neutre"),
        ("kael", "neutre"),
    ])

    pause 0.4

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "kael", duration=.40)
    elen joie "Kael ! Toi aussi, tu viens dans notre club ?"

    kael "...Je ne sais pas. Je déciderai devant le bulletin."

    elen "Ah. Bon... tu peux quand même prendre un badge imaginaire."

    $ kd_direct.end()
    think "Kael s'éclipse sans demander son reste."
    $ showGroup([
        ("elen", "joie"),
        ("iris", "reflechit"),
        ("elias", "neutre"),
        ("julian", "neutre"),
    ])

    think "Mara arrive. Elle inspecte les plateaux, puis les visages. Toujours dans cet ordre."
    if j2_mara_aggression_seen:
        think "Elen s'interrompt en la voyant approcher. Je me décale pour lui laisser de la place, mais je garde ma chaise entre nous."

    $ showGroup([
        ("elen", "joie"),
        ("iris", "reflechit"),
        ("elias", "neutre"),
        ("julian", "neutre"),
        ("mara", "neutre"),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "elen", duration=.40)
    mara taquin "Oh, quelle belle petite cérémonie ! Vous comptez afficher vos votes sur vos vêtements aussi ? Kami doit adorer."

    elen joie "Oh non, elle nous a démasqués ! Tous mes plans de campagne sont fichus !"

    if j2_mara_aggression_seen:
        iris reflechit "Avant de repartir sur le vote, évite de t'en prendre aux gens qui ne sont pas d'accord avec toi. J'ai entendu parler de ce qui s'est passé avec Tomas."
        mara neutre "Je suis venue manger, Iris. Je vais pas recommencer à m'engueuler avec quelqu'un dès le petit-déjeuner."
    else:
        iris reflechit "Et toi, Mara ? Tu as déjà décidé de faire ton numéro contre tout le monde ?"
        mara taquin "C'est fou, ça. Je dis bonjour et vous m'attribuez déjà un bulletin."
    mara reflechit "Pour le commerce, j'aimerais juste voir ce qu'on va signer avant que vous sortiez les confettis."

    elen colere "C'est du commerce, pas un plan pour exterminer les bébés pingouins !"

    mara doute "T'as lu le texte définitif ? Non ? Alors pourquoi t'es si sûre ?"

    $ kd_direct.shot("medium", "mara", duration=.3, hold=2)
    mara colere "Je veux lire ce qu'on va VRAIMENT voter. Je demande la lune, peut-être ?"

    elen colere "Et si on attend d'être absolument sûrs, on ne fera rien ! Les gens ont besoin qu'on essaie !"

    $ kd_direct.shot("close", "mara", duration=.5, hold=2)
    mara triste "Et si ça tourne mal ? C'est pas nous qui allons manquer un repas demain."
    mara triste "Kami encore moins."

    noam reflechit "Attendez... On n'a toujours pas vu la version finale. Elle pourrait changer quoi, exactement ?"
    mara reflechit "Voilà. Je ne confierais déjà pas ma liste de courses à Kami. Alors la vie des gens..."
    elen inquiet "Je voulais juste qu'on se soutienne..."
    mara triste "Je sais. Mais si tu me demandes mon avis, faut aussi accepter qu'il te plaise pas."
    julian colere "Dire non sans raison, c'est condamner tout le monde à attendre !"
    iris desaccord "Et vous êtes repartis. C'était combien, déjà, les cinq minutes de paix ?"
    think "Mara ne sourit plus. Julian, lui, ne regarde même pas Elen."

    $ kd_direct.end()
    call day3_collect_vote_argument("enonce_precis") from _call_day3_collect_vote_argument_enonce_precis

    pause 0.3

    think "Mara m'a presque convaincu. Je vais éviter de le lui dire, elle serait insupportable."

    think "Elen repousse son bol vide, visiblement satisfaite."

    elen content "Bon ! Mon chef-d'œuvre est terminé ! Et je suis toujours vivante !"
    elen taquin "Maintenant, je vais parler aux autres ! Ça m'a l'air d'une meilleure idée que de me faire engueuler ici."

    iris "Bonne chance. Et évite de les coincer dans les toilettes."

    elen rire "Promis ! Je suis une professionnelle du charme !"

    hide elen with moveoutleft

    pause 0.4

    $ hideGroup()
    "Peu à peu, la cafétéria se vide. Bientôt, il ne reste qu'Iris et moi."

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("iris", "neutre", 0.60),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "iris", duration=.40)
    iris fatigue "Tu vois ? On avait demandé cinq minutes sans parler du vote..."
    iris fatigue "...On a tenu quoi ? Quinze secondes ?"

    $ kd_direct.end()
    "Puis elle sort à son tour."
    hide iris with moveoutleft

    think "On s'est disputés avant même d'avoir le texte définitif. Ça promet."

    stop music fadeout 0.8

    "Que faire en attendant ?"

    call START_FREE_TIME("_3_PAUSE_CHAMBRE") from _call_START_FREE_TIME_3_1


label _3_PAUSE_CHAMBRE:

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_161
    scene bg_chambre at adaptive_fullscreen with fade
    $ kd_music_cue(audio.music_daily_01, fadein=1.0, fadeout=0.6)

    $ current_period = "Après-midi"

    "Je suis remonté dans ma chambre pour souffler un peu."
    think "Il reste assez de temps pour respirer. Pas assez pour décider quoi que ce soit."
    think "Je me laisse tomber sur le lit. Deux minutes les yeux fermés, et je repars."

    stop music fadeout .3
    play sound sfx_knock volume .85
    with hpunch
    think "Trois coups à la porte. Je venais à peine de fermer les yeux."
    pause .18
    play sound sfx_knock volume .85
    with hpunch
    pause .18

    nyra "Noam ! Ouvre. Vite."

    think "Ce n'est pas une visite de courtoisie. Je me redresse d'un bond."

    call MAYBE_PLAY_SCRIPTED_DOOR("dortoir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_162
    scene bg_dortoir at adaptive_fullscreen with Dissolve(.18)

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("nyra", "neutre", 0.60),
    ])

    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("medium", "nyra", duration=.25, hold=2)
    nyra stress "Habille-toi, je t'explique en route. Julian retient Tomas dans la salle de repos et il refuse de le laisser tranquille."
    noam inquiet "Coincé comment ? Il l'a menacé ?"
    nyra colere "Il veut qu'il s'engage à voter pour et qu'il dise devant les caméras qu'il le soutient. Tomas lui a déjà demandé de le laisser réfléchir."
    $ kd_queue_character_motion("noam", "anger")
    $ kd_direct.two_shot("noam", "nyra", duration=.40)
    noam colere "Il s'en prend à Tomas ?! Il sait très bien que Tomas va pas lui rentrer dedans !"
    nyra stress "Tomas m'a écrit. Je veux qu'on le fasse sortir, et je préfère ne pas être seule avec Julian s'il s'énerve."
    noam determine "On y va. Je veux pas qu'il reste coincé avec lui."
    nyra neutre "Noam, écoute-moi. Si tu commences à l'insulter, on va perdre du temps. Laisse Tomas sortir d'abord."

    $ kd_direct.end()
    $ hideGroup()
    stop music fadeout 0.5
    $ kd_music_cue(kd_ost("music_anger", "music_suspicion"), fadein=1.0, fadeout=0.6)

    # Effet de course : le décor tremble tant qu'on court (secousse day3_run_shake).
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_163
    scene couloir_dortoir at adaptive_fullscreen, day3_polish_corner(1) with Dissolve(.2)
    play day3_polish_ambience "audio/sfx_run.mp3" loop volume .34 fadein .45

    think "Nyra a déjà pris de l'avance. Je la rattrape au virage."

    think "Nyra court déjà. J'essaie de pas me faire distancer."

    # Trois virages enchaînés : chaque réussite = du temps gagné, donc moins de
    # temps pour Julian d'user Tomas. Le total module l'influence sur Tomas.
    $ day3_corridor_success = 0

    call trace_qte_run(mg_id="trace_day3_corr1", title="VIRAGE 1/3", path_type="arc", time_limit=5.0, wait_time=0.4, tolerance=58, max_errors=4, anchor_x=960, anchor_y=650, required=False, show_results=False) from _call_day3_corr1
    if _return != "FAIL":
        $ day3_corridor_success += 1

    scene couloir_dortoir at adaptive_fullscreen, day3_polish_corner(-1) with Dissolve(.12)
    if _return == "FAIL":
        play sound "audio/sfx_thud.mp3" volume .35
        with hpunch
        pause .28
    else:
        play sound "audio/sfx_qte_hit.wav" volume .20
        pause .12
    call trace_qte_run(mg_id="trace_day3_corr2", title="VIRAGE 2/3", path_type="curve_right", time_limit=4.6, wait_time=0.3, tolerance=56, max_errors=4, anchor_x=960, anchor_y=650, required=False, show_results=False) from _call_day3_corr2
    if _return != "FAIL":
        $ day3_corridor_success += 1

    scene couloir_cafeteria at adaptive_fullscreen, day3_polish_corner(1) with Dissolve(.12)
    if _return == "FAIL":
        play sound "audio/sfx_thud.mp3" volume .35
        with hpunch
        pause .28
    else:
        play sound "audio/sfx_qte_hit.wav" volume .20
        pause .12
    call trace_qte_run(mg_id="trace_day3_corr3", title="VIRAGE 3/3", path_type="arc", time_limit=4.2, wait_time=0.25, tolerance=54, max_errors=4, anchor_x=960, anchor_y=650, required=False, show_results=False) from _call_day3_corr3
    if _return != "FAIL":
        $ day3_corridor_success += 1

    scene couloir_cafeteria at adaptive_fullscreen, day3_polish_corner(-1) with Dissolve(.12)
    if _return == "FAIL":
        play sound "audio/sfx_thud.mp3" volume .35
        with hpunch
        pause .28
    else:
        play sound "audio/sfx_qte_hit.wav" volume .20
        pause .12
    if day3_corridor_success == 3:
        $ unlock_succes("succes008")

    python:
        # Plus on arrive vite, plus Tomas est épargné par Julian (bonus au vote).
        if day3_corridor_success >= 3:
            store.tomas_corridor_delta = 2
        elif day3_corridor_success == 2:
            store.tomas_corridor_delta = 1
        elif day3_corridor_success == 1:
            store.tomas_corridor_delta = 0
        else:
            store.tomas_corridor_delta = -2

    stop day3_polish_ambience fadeout .4
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_164
    scene couloir_cafeteria at adaptive_fullscreen with fade
    think "La voix de Julian traverse la porte. Pour une fois, je souhaiterais qu'il ait réellement appris à faire des discours brefs."

    call MAYBE_PLAY_SCRIPTED_DOOR("repos", "bg_repos") from _call_MAYBE_PLAY_SCRIPTED_DOOR_165
    scene bg_repos at adaptive_fullscreen with Dissolve(.18)

    $ showGroup([
        ("noam", "neutre", 0.00),
        ("nyra", "neutre", 0.25),
        ("julian", "neutre", 0.55),
        ("tomas", "neutre", 0.85),
    ])

    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("julian", "tomas", duration=.40)
    if day3_corridor_success >= 2:
        think "On arrive juste au moment où Tomas essaie de mettre fin à la discussion. Sa voix est plus ferme que d'habitude. Ça ne suffit pas."
        tomas inquiet "Julian, je t'ai déjà répondu ! J'ai besoin de réfléchir. Tu peux me laisser passer ?"
        julian sourire "Justement, le vote est dans une heure ! Tu ne peux pas remettre ta décision à la dernière seconde et espérer qu'elle sera bonne !"
    else:
        think "Tomas serre sa tablette contre lui. Julian lui barre le passage avec l'assurance de quelqu'un qui croit rendre service."
        julian rire "Tomas, dis simplement que tu soutiens notre position, et on en termine ! Tu as une meilleure solution, peut-être ?"
        tomas peur "MAIS J'EN SAIS RIEN ! Je te le répète depuis dix minutes !"
    julian sourire "On va au Conclave ensemble, tu annonces que tu es pour, et tu verras : personne ne te posera plus la question."
    tomas inquiet "Mais c'est TOI qui dis que je suis pour !"
    $ kd_direct.shot("wide", duration=.3, hold=0)
    "Julian se retourne vers nous. Tomas en profite pour s'éloigner de lui."
    $ kd_direct.place("julian", x=.85)
    $ kd_direct.place("tomas", x=.48, depth=1)
    pause .35
    $ kd_direct.end(restore=False)

    hide screen kami_broadcast_ui
    call refutation_run("j3_julian")
    scene bg_repos at adaptive_fullscreen with Dissolve(.18)
    $ showGroup([
        ("noam", "colere", 0.02),
        ("nyra", "neutre", 0.25),
        ("tomas", "inquiet", 0.48),
        ("julian", "colere", 0.85),
    ])
    if _return[0] == "success":
        call play_noam_interupt
        if not day3_julian_clash_rewarded:
            $ player_kamyz += 20
            $ day3_julian_clash_rewarded = True
        julian hesitation "D'accord, personne ne m'a demandé de parler en son nom. Mais on doit bien prendre une décision !"
    else:
        tomas colere "Je t'ai dit d'arrêter, Julian. Ça suffit !"

    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "noam", duration=.22, hold=0)
    noam colere "Julian ! Il vient de te dire qu'il voulait partir. Tu as un problème avec le mot non ?"
    $ kd_direct.shot("reverse", "julian", duration=.22, hold=0)
    julian colere "Ah, Noam. Parfait. Nyra a recruté la police des bonnes intentions ?"
    $ kd_direct.shot("medium", "nyra", duration=.35, hold=2)
    nyra neutre "Julian, il t'a dit non. Tu peux défendre ton texte devant les douze tout à l'heure, tu n'as pas besoin de le coincer ici."
    julian reflexion "Je lui explique pourquoi son choix compte. Vous voulez interdire les discussions maintenant ?"
    tomas inquiet "Non ! Tu veux que je dise que je TE soutiens ! Tu n'as même pas demandé ce qui me faisait hésiter !"
    julian hesitation "C'est... ce n'est pas ce que je voulais dire."
    $ kd_direct.shot("field", "noam", duration=.2, hold=0)
    noam colere "On était derrière la porte. On t'a entendu lui dicter sa réponse !"
    $ kd_direct.shot("reverse", "julian", duration=.2, hold=0)
    julian colere "Et toi, tu fais quoi depuis ce matin ? Tu te promènes en espérant que l'unanimité va tomber du plafond ?!"
    noam colere "Tu l'écoutes, au moins ?! Il te dit non depuis tout à l'heure !"
    $ kd_direct.end()
    call cutin("julian") from _call_kd_cutin_3_julian
    julian colere "Tu crois que ça m'amuse ?! UN seul contre et trois jours d'efforts partent en fumée !"
    noam colere "Alors parle-lui du TEXTE ! Arrête de lui demander de sourire devant les caméras !"
    julian colere "Tu peux jouer les gentils parce que d'autres prennent le risque de défendre ce qu'ils croient juste !"
    stop music fadeout .12
    play sound "audio/sfx_thud.mp3" volume .28
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.fixed_close("tomas", duration=.12)
    tomas inquiet "MAIS VOUS ALLEZ VOUS TAIRE ?!"
    tomas colere "Je suis là ! Je suis pas une chaise qu'on déplace d'un camp à l'autre !"
    "Tomas nous regarde l'un après l'autre. Il tremble de colère."
    noam colere "Mais je suis venu parce que Julian te laissait pas..."
    tomas colere "ET TOI, TU FAIS QUOI LÀ ?! Tu réponds encore pour moi !"
    $ kd_direct.end()
    pause .6
    noam hesitation "..."
    noam culpabilite "Ouais. Merde. Pardon, Tomas."
    julian hesitation "Tomas, je ne voulais pas..."
    tomas inquiet "NON ! Vous m'écoutez pour une fois !"
    tomas inquiet "J'ai peut-être envie de voter pour, d'accord ? Mais maintenant, j'ai surtout envie de vous envoyer promener tous les deux !"
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("nyra", "tomas", duration=.40)
    nyra raison "Noam, regarde Tomas deux secondes. Il essaie de vous parler depuis tout à l'heure."
    nyra neutre "Julian, laisse-nous. S'il te plaît, ne m'oblige pas à aller chercher les autres."
    julian colere "Très bien. Mais si une seule hésitation nous fait perdre, rappelez-vous qui aura essayé de l'éviter."
    noam colere "Et rappelle-toi que les gens ont le droit de te dire non !"
    julian colere "Oui. On verra."

    $ kd_direct.shot("wide", duration=.25, hold=0)
    $ kd_direct.leave("julian", fast=True)
    $ kd_direct.end()
    play sound sfx_door volume .35

    stop music fadeout 0.6
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.6)

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "tomas", duration=.40)
    tomas hesitation "Je lui ai dit non à la discussion. Je sais pas pourquoi c'est plus difficile à comprendre qu'un non au vote."
    if j2_mara_aggression_seen:
        tomas inquiet "Hier soir avec Mara, j'ai cru qu'elle allait me frapper. Et aujourd'hui c'est Julian qui me coince dans un couloir. J'aimerais juste pouvoir réfléchir sans que quelqu'un me tombe dessus."
    noam triste "J'étais venu t'aider. J'ai juste crié plus fort que lui. Désolé."
    tomas hesitation "Je veux que les choses changent, moi aussi. Mais si on supprime les rations et que les gens n'ont plus rien, ça va être de ma faute ?"
    $ kd_direct.two_shot("nyra", "tomas", duration=.40)
    nyra neutre "Tomas, je ne vais pas te demander ce que tu comptes voter. Tu n'as rien à nous promettre, même après ce qu'on vient de faire."
    tomas inquiet "J'ai peur de me planter. Laissez-moi réfléchir, c'est tout."
    noam determine "Prends le temps qui reste. On se retrouvera au Conclave."
    tomas hoche_la_tete "D'accord. Mais arrêtez de vous engueuler à cause de moi."
    nyra sourire "Tu veux que je reste un peu ? Noam, je te rejoins au Conclave."
    think "Nyra reste auprès de Tomas. Je repars seul."
    think "J'ai envie de rattraper Julian pour lui dire ses quatre vérités. Après ce que Tomas vient de me dire, ce serait vraiment malin."
    $ kd_direct.end()
    $ hideGroup()

    call START_FREE_TIME("_3_TRANSITION_CONCLAVE") from _call_START_FREE_TIME_3_rewrite


label _3_TRANSITION_CONCLAVE:

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_166
    scene couloir_dortoir at adaptive_fullscreen, day3_polish_walk with Dissolve(.3)
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)

    think "Le groupe avance vers la salle du Conclave. Pas de grandes discussions, plus de plaisanteries. On dirait une classe qui rejoint une salle d'examen."

    $ showGroup([
        ("noam", "neutre", 0.50),
    ])

    think "Je repense à Tomas. Il voulait seulement qu'on lui laisse le choix."
    think "Je veux toujours que le texte passe. Je vais pas aller demander à Tomas de voter pour, moi aussi."

    $ showGroup([
        ("lysa", "neutre", 0.25),
        ("noam", "neutre", 0.50),
    ])

    "Lysa marche en retrait. Juste assez pour que ça se remarque."
    "Le groupe accélère quand le couloir se resserre. Elle, non. Elle traîne les pieds, exprès."

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.40)
    lysa triste "On marche vers une défaite avec un sérieux admirable."
    lysa triste "Et demain ? Rien n'aura bougé. On sera encore là à discuter dans trois jours."
    lysa blase "De toute façon, Kami peut nous couper les micros quand ça lui chante. Super pouvoir, hein ?"

    think "Lysa dit ça sans vraiment attendre de réponse. Elle paraît déjà convaincue qu’on va échouer."

    noam reflechit "On n'a pas encore voté, Lysa. Tu as déjà rédigé le communiqué de défaite ?"
    noam sourire "Attends au moins qu'on ait le droit de mettre nos bulletins dans l'urne."

    "Lysa fait une moue déconfite alors qu'on approche de la porte du Conclave."

    $ kd_direct.end()
    think "Sael ralentit à hauteur de Lysa. Elle la regarde un instant, puis lui barre doucement le passage."
    "Avant que Lysa puisse protester, Sael l'attire contre elle."

    $ hideGroup()
    scene bg_cg014 at adaptive_fullscreen, day3_polish_emotion with Dissolve(.45)
    stop music fadeout .8
    $ unlock_gallery_image("bg_cg014")

    pause .4
    sael "Bon. Viens là."
    lysa "Hé ! Tu fais quoi ?!"
    sael "Tu trembles. Et ça fait dix minutes que tu nous annonces la catastrophe."
    lysa "Je tremble pas. Et c'est une catastrophe parfaitement envisageable."
    sael "Lysa."
    lysa "Quoi ?"
    sael "Tu peux avoir peur. T'es pas obligée de nous le cacher derrière tes piques."
    "Lysa essaie de se dégager, mais sans grande conviction."
    lysa "Je vais finir par croire que tu m'apprécies. Très embarrassant pour nous deux."
    sael "Alors marche avec nous. Et arrête de regarder tes pieds."
    lysa "D'accord. Mais tu me devras un café. Un vrai, pas leur eau de vaisselle."
    sael sourire "Je t'en devrai deux si tu cesses de râler."
    lysa blase "Impossible. Tu me connais vraiment mal."

    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)
    call MAYBE_PLAY_SCRIPTED_DOOR("conclave", "bg_conclave") from _call_MAYBE_PLAY_SCRIPTED_DOOR_167
    scene bg_conclave at adaptive_fullscreen with dissolve

    think "La table circulaire nous attend. Je reconnais les sièges, les caméras, l'écran."
    think "Je découvre surtout que je déteste cette salle quand elle est pleine."

    play sound sfx_announce
    pause 1.0

    scene bg_diffusion_taquin at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    $ kd_music_cue(audio.music_kami, fadein=1.0, fadeout=0.6)

    kami "Douze représentants ! Douze sièges ! Pas un seul absent ! Vous voyez que vous êtes capables de vous entendre sur quelque chose : être à l'heure !"
    kami "J'aurais été tellement triste de devoir montrer une chaise vide au public. Quelle catastrophe pour la réalisation !"

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Ooooh ! Je vois que certains ont eu droit à un câlin avant de venir ! Ça me donne presque envie d'avoir des bras."
    kami "Cadreur imaginaire, gros plan sur ces petites âmes fragiles ! Oui, je fais aussi la réalisation. Je suis polyvalente."

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Installez-vous. Dans quelques instants, vous allez découvrir combien vous tenez vraiment les uns aux autres."

    hide screen kami_broadcast_ui

    scene bg_conclave at adaptive_fullscreen with fade
    pause 0.4

    stop music fadeout .35
    play sound "audio/sfx_metal_clank.mp3" volume .55
    "Les portes se referment. Un déclic net résonne derrière nous."

    play sound "audio/sfx_metal_open.mp3" volume .30
    pause .25
    think "Le verrou claque. Je vérifie la poignée par réflexe."
    think "Bloquée. Même si je voulais sortir, c'est trop tard."

# ============================================================================
# DÉBAT — PHASE 1 : le texte réel (Fatal Assembly)
# ============================================================================

label _3_DEBAT1_PHASE1:
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_kd_trial_intro_3

    pause 0.4

    # Remise à zéro de l'adhésion des PNJ (base) avant que les phases 2/3 ne la modifient.
    $ debat_day3_reset_live_stats()
    # Report du résultat de la course : Tomas plus ou moins entamé par Julian.
    $ debat_day3_apply_influence({"tomas": tomas_corridor_delta})

    show screen kami_broadcast_ui

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Avant de vous chamailler, une formalité : peut-être faudrait-il savoir ce que vous allez voter."
    kami "Soyons rigoureux ! Voici le texte officiel. Le vrai, le beau, celui qui aura des conséquences."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Enfin, « officiel »... [codex_dialogue_link('archive', 'ARCHIVE')] l'a harmonisé avec les Commandements. Vous connaissez le principe : on prend votre idée et on lui met une cravate."
    kami "Votre petite phrase tenait sur un coin de nappe. La loi, elle, doit tenir debout devant le monde entier. Ça demande quelques mots de plus."

    $ bc_show("nyra", "stress", px=-70, py=-50, pz=0.85)
    nyra "Attends, Kami. Tu as seulement corrigé la rédaction ou tu as ajouté des dispositions ?"
    $ bc_hide()

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Oh, j'ai rendu votre idée applicable. C'est une toute petite différence. Enfin... tout dépend de ce que vous appelez petit."
    kami "Tout est là ! Des articles, des conséquences, de merveilleux petits mots dont vous découvrirez l'importance quand ce sera trop tard."

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "À vous de reconstituer le texte ! Oui, vous allez devoir LIRE. Je sais, quelle cruauté."
    kami "Et regardez bien les fins de phrase. Les catastrophes se cachent souvent dans un « en conséquence »."

    hide screen kami_broadcast_ui

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_queue_character_motion("ryn", "anger")
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "ryn", duration=.25, hold=1)
    ryn colere "C'EST QUOI CE PAVÉ ?! On a demandé le commerce, pas un concours de lecture !"

    $ trial_session_shot("medium", "tomas", duration=.4, hold=2)
    tomas inquiet "Attendez ! Si elle a ajouté une condition à la fin, on pourrait tout approuver sans s'en rendre compte. Il faut vérifier chaque phrase."

    $ trial_session_shot("medium", "nyra", duration=.4, hold=2)
    nyra raison "Tomas, vérifie les renvois. Si quelqu'un voit une condition qui n'était pas dans le texte d'hier, qu'il nous la lise. On va reprendre dans l'ordre."

    noam "Bon. Mettons les morceaux dans l'ordre. Je refuse de voter sur un texte qu'on ne comprend pas."

    # Wrapper complet : intro animée, tutoriel 1ère fois, retry avec malus, résultats avec rang
    $ kd_direct.end()
    $ hideGroup()
    hide screen kami_broadcast_ui
    $ trial_end()
    call debat_phase1_run(mg_id="fatal_assembly", title="FATAL ASSEMBLY", target=("Allow the transport, sale, and exchange of goods. The current system for the distribution of food is abolished." .split() if preferences.language == "english" else None)) from _call_debat_phase1_run

    $ phase1_ok = debat_phase1_last_result.get("success", False)
    $ phase1_time_left = debat_phase1_last_result.get("time_left", 0)
    $ phase1_kamyz_gain = debat_phase1_last_result.get("kamyz", 0)
    if phase1_ok:
        $ player_kamyz += phase1_kamyz_gain
        $ renpy.notify("+ %d Kamyz" % phase1_kamyz_gain)
        call screen noam_consent_screen

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "lysa", duration=.5, hold=2)
    lysa reflexion "Attendez... « Autoriser le transport, la vente et l'échange de marchandises. » Très bien. Mais la suite..."
    $ kd_queue_character_motion("lysa", "emphasis")
    stop music fadeout .2
    $ trial_session_shot("close", "lysa", duration=.4, hold=2)
    lysa colere "« En conséquence, le système de distribution de denrées est aboli. » Vous avez bien LU ce passage ?!"
    pause .55
    $ kd_direct.end()
    play sound "audio/sfx_thud.mp3" volume .25
    call reactions([("elen", "peur"), ("ryn", "colere"), ("tomas", "peur")]) from _call_kd_reactions_3_abolition
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.simultaneous(("elen", "ryn", "tomas"))
    elen peur "HEIN ?! Mais j'ai déjà dit à tout le monde que je voterais pour ! Je savais pas qu'on supprimait les bons !"
    ryn colere "VOUS ÊTES MALADES ?! À LIMEN, ON MANGE QUOI QUAND LES BONS DISPARAISSENT ? LE TEXTE ?!"
    tomas peur "Non... hier, il n'y avait pas ça. Je l'aurais remarqué ! J'ai relu la phrase au moins dix fois !"
    $ kd_direct.end()
    $ kd_direct.begin("confrontation", auto=False)
    $ trial_session_shot("medium", "iris", duration=.3, hold=1)
    iris colere "KAMI ! Tu t'es bien gardée de nous prévenir de cette petite conséquence, hein ?!"
    $ trial_session_shot("medium", "mara", duration=.3, hold=1)
    mara colere "Et voilà ! On m'a traitée de rabat-joie parce que je voulais LIRE ! C'était vraiment trop demander ?!"
    $ trial_session_shot("medium", "nyra", duration=.35, hold=2)
    nyra stress "Mara, attends ! Kami, cette disposition est définitive ? Réponds à ça avant qu'on continue."


    $ kd_direct.end()
    jump _3_DEBAT1_PHASE2

# ============================================================================
# DÉBAT — PHASE 2 : le clash + CLIFFHANGER 1
# ============================================================================

label _3_DEBAT1_PHASE2:

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "mara", duration=.4, hold=2)
    mara surpris "Ah, super. On demande le commerce et elle nous vire les rations. C'est quoi le rapport, Kami ?"

    $ kd_queue_character_motion("noam", "shock")
    noam surpris "Tomas, compare avec le texte que tu as noté hier. Elle a ajouté ça, non ?"
    tomas inquiet "NON ! J'ai tout relu ! Il n'y avait pas ça !"
    $ trial_session_two_shot("nyra", "ryn", duration=.40)
    nyra reflechit "Regardez les districts concernés. Rien n'est prévu pour ceux qui n'ont pas de commerces capables de remplacer les rations."
    ryn colere "Donc à Limen, demain, tu retires les bons et tu dis aux gens de se débrouiller ?!"
    $ trial_session_shot("medium", "kael", duration=.4, hold=2)
    kael inquiet "Demain ? Mais les cargaisons sont déjà programmées ! On peut pas changer toute la chaîne en une nuit !"
    $ trial_session_shot("medium", "lysa", duration=.4, hold=2)
    lysa reflechit "Attendez... Je crois que je vois ce qu'elle essaie de faire."
    noam surpris "Quoi ?!"
    lysa blase "Tu veux vendre ? Alors il faut acheter. Pour acheter, il faut des revenus. Elle nous force à entrer dans son nouveau système."
    $ trial_session_two_shot("ryn", "lysa", duration=.40)
    ryn colere "Et ceux qui n'ont rien, ils font quoi en attendant ?!"
    lysa colere "Justement, Ryn ! C'est ça le problème !"
    nyra reflechit "Kael a raison. Il faudrait des mois pour organiser les livraisons et la distribution. Même en s'y mettant aujourd'hui, on ne sera pas prêts demain."
    $ trial_session_shot("medium", "sael", duration=.5, hold=2)
    sael triste "Des mois qu'on n'a pas. Et les gens, eux, devront manger dès demain."
    sael reflechit "Kami ! Qui a demandé la fin des rations ? Donne-nous un nom !"
    $ kd_direct.end()
    stop music fadeout .35
    pause .5
    "L'écran ne change pas."
    ryn colere "HÉ ! On te parle !"
    tomas inquiet "On ne peut pas vérifier qui a proposé quoi... C'est vraiment autorisé, ça ?"
    lysa blase "Apparemment, oui. Pratique, hein ?"
    noam inquiet "Alors on fait quoi ? On vote sur un texte qu'on n'a jamais demandé ?"

    # ── Mini-jeu buzzer (Objection Protocol) : influence l'adhésion des PNJ ──
    pause 0.4
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)
    show screen kami_broadcast_ui

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Oh là là ! Mon audimat s'endort ! Vous avez réussi à transformer une crise mondiale en réunion de copropriété !"
    kami "Bon, on va faire autrement. Vous allez vous écouter deux minutes, même si ça vous fait mal."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Noam ! Quand quelqu'un dit une bêtise, retrouve ce qui cloche et oppose-lui le bon argument. Et pas juste parce que sa tête ne te revient pas !"
    kami "Vous appelez ça la délibération. Moi, j'appelle ça une excellente émission."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "À vos arguments ! Et essayez de ne pas vous tuer avant le vote, ça compliquerait le dépouillement."

label day3_before_objection_protocol_minigame:
    hide screen kami_broadcast_ui
    $ trial_end()
    call refutation_run("j3_assemblee")
    scene bg_conclave at adaptive_fullscreen with Dissolve(.2)
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])
    if _return[0] == "success":
        call play_noam_interupt
        noam determine "Attendez. Le texte ouvre des échanges. Il ne garantit pas que ceux qui n'ont rien pourront acheter quoi que ce soit."
        lysa raison "Voilà. C'est exactement ce qui me gêne."
        $ debat_day3_apply_influence({"lysa": 1, "mara": 1, "tomas": 1})
    else:
        mara agace "On crie, on s'interrompt, et on n'a toujours aucune réponse sur la transition."
        $ debat_day3_apply_influence({"mara": -1, "tomas": -1})
    $ debat_phase2_vote_summary = debat_day3_compute_votes()

    # ── CLIFFHANGER 1 : Kami rend la conséquence humaine, en direct ──
    stop music fadeout 0.6
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=0.6)

    $ trial_session_group([
        ("noam", "neutre", 0.30),
        ("ryn", "colere", 0.62),
    ])

    ryn colere "Putain, on y passe la journée ! Les gens attendent, eux !"

    think "Ryn a raison sur une chose : on n’a pas beaucoup de temps et on ne sait toujours pas si Kami accepterait de changer une ligne."

    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with vpunch
    kami "« Ils attendent. » Oh, Ryn. Quelle jolie transition."
    kami "Justement. J'ai pensé que vous débattiez un peu trop dans le vide."
    kami "Alors regardez. En direct. Ce n'est pas une rediffusion."

    stop music fadeout .35
    hide screen kami_broadcast_ui
    play sound "audio/sfx_static.mp3" volume .22
    scene bg_cg034 at adaptive_fullscreen, day3_polish_limen with Dissolve(.2)
    show screen kd_j3_limen_feed(False)

    "Les écrans du Conclave basculent sur un plan de Limen. Une file devant un centre de distribution. Des gens qui poussent. Des cartons vides."
    hide screen kd_j3_limen_feed

    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Vos districts vous écoutent depuis ce matin. Ils savent qu'aujourd'hui, vous touchez aux rations."
    kami "Alors certains ont commencé à faire des réserves. À se battre pour un carton. Par anticipation."

    $ bc_show("ryn", "inquiet", px=-70, py=-50, pz=0.85)
    ryn "Ce sont… ce sont des gens de chez moi."
    $ bc_hide()

    hide screen kami_broadcast_ui
    scene bg_cg034 at adaptive_fullscreen, day3_polish_limen with Dissolve(.3)
    show screen kd_j3_limen_feed(True)
    kami "Douze mille trois cent quarante et un."
    kami "C'est le nombre de foyers de Limen sans ration complète à cette heure précise. Le chiffre monte pendant que vous hésitez."
    hide screen kd_j3_limen_feed

    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Alors dépêchez-vous de décider. Ils comptent sur vous."
    kami "Enfin… sur l'un de vous. Il en suffit d'un pour tout faire capoter, souvenez-vous."

    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "triste", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ trial_session_shot("medium", "ryn", duration=.55, hold=2)
    ryn triste "Elle nous met le couteau sous la gorge avec des vrais visages."
    pause .5
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)

    $ trial_session_two_shot("elen", "ryn", duration=.40)
    elen inquiet "Mais… du coup, c'est pire de ne rien faire, non ? Ils souffrent déjà."

    $ kd_queue_character_motion("mara", "emphasis")
    $ trial_session_shot("medium", "mara", duration=.4, hold=2)
    mara colere "Ou alors c'est exactement ce qu'elle veut qu'on pense. Paniquer, voter vite, se planter."

    $ trial_session_shot("medium", "noam", duration=.4, hold=2)
    noam inquiet "Je sais qu’ils ont faim, mais si on supprime les bons maintenant, ils risquent d’avoir encore moins à manger. On peut pas décider juste parce qu’elle nous fait peur."

    $ kd_direct.end()
    jump _3_DEBAT1_PHASE3

label _3_DEBAT1_PHASE3:

    # Réinjecte les arguments débloqués globalement avant d'afficher les choix.
    $ restore_unlocked_arguments()
    $ day2_sync_argument_titles()

    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=0.6)

    pause 0.6

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("wide", duration=.4, hold=0)
    noam inquiet "On peut se calmer deux secondes ? Je n'arrive même plus à entendre ce qu'on dit !"

    $ kd_queue_character_motion("julian", "anger")
    julian colere "Entre deux cris ?! Ça fait un an que les gens manquent de tout ! Tu veux leur demander d'attendre encore combien de temps ?"

    $ kd_queue_character_motion("ryn", "anger")
    $ kd_direct.end()
    $ kd_direct.begin("confrontation", auto=False)
    $ trial_session_shot("field", "ryn", duration=.20, hold=0)
    ryn colere "Et ton grand projet, c'est quoi ?! On sacrifie Limen pour que Nexus se paie des nouveaux jouets ?!"

    $ trial_session_shot("reverse", "julian", duration=.20, hold=0)
    julian surpris "Tu crois que tous ceux de Nexus roulent sur l'or ?! J'en viens, figure-toi !"

    $ trial_session_shot("field", "ryn", duration=.18, hold=0)
    ryn "...C'est pas ce que j'ai dit ! Enfin, si, mais c'est pas le problème !"

    $ kd_direct.end()
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "mara", duration=.4, hold=2)
    mara taquin "Économise ta salive, Ryn. On n'a même pas encore le droit de cocher une case."

    elen inquiet "Je veux pouvoir acheter ce dont j'ai besoin. Mais si on supprime les bons, il faut au moins que tout le monde puisse payer de quoi manger."

    # (combinaison « lysa raison » ajoutée dans images.rpy)
    lysa raison "Alors il faut une garantie sur les revenus dès le premier jour. Pas une promesse pour dans trois mois."
    elen surpris "Oui ! C'est ça qu'il faut lui demander !"
    $ trial_session_shot("medium", "tomas", duration=.4, hold=2)
    tomas hesitation "Lysa a pas complètement tort... Mais hier, j'ai regardé les chiffres à la Forge. On produit parfois quatre fois moins qu'avant."
    ryn colere "Tu veux dire que les gens travaillent quatre fois moins ?!"
    tomas inquiet "Non ! Enfin... pas exactement ! On manque de pièces, de commandes, de tout !"
    nyra reflechit "Il y a aussi des gens qui produisent moins parce qu'ils n'ont aucun intérêt à faire davantage. Ne mettez pas tout sur le compte des pénuries."
    mara taquin "Fantastique. Même nos problèmes ont des problèmes."

    $ kd_direct.end()
    # Cadrage de Kami : moins clownesque, plus prédatrice.
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with vpunch
    kami "ENFIN ! Vous avez commencé à vous battre avec des arguments plutôt qu'avec des meubles. Je suis fière de vous !"
    kami "Je vous rappelle que ce petit monstre est né de VOTRE imagination. Moi, je n'ai fait que lui donner des dents."
    kami "Continuez ! La peur vous rend tellement éloquents. Et puis je trouve que la rougeur vous va très bien."

    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "elias", duration=.4, hold=2)
    elias colere "Hier, Ryn m'a parlé de ses pompes. Si le texte passe, je veux savoir si je pourrai lui envoyer des pièces directement."
    iris reflechit "Et si ton atelier doit les payer avant d'avoir reçu quoi que ce soit ?"
    elias inquiet "Bah... justement. Il faut qu'on sache comment ça va marcher."
    $ trial_session_shot("medium", "sael", duration=.4, hold=2)
    sael reflechit "Et chez moi, tout le monde n'aura pas un contrat de travail dès demain. Que deviennent ceux qui ne peuvent pas travailler ?"
    $ trial_session_two_shot("lysa", "elias", duration=.40)
    lysa raison "Il faut qu'on sache qui paie, quand, et comment on mange en attendant."
    elias inquiet "Oui. Ça, je peux pas vous répondre."
    $ trial_session_shot("medium", "noam", duration=.4, hold=2)
    noam inquiet "Kami ! Tu comptes les payer quand, les gens ? Parce que s'ils doivent attendre leur premier salaire pour manger..."
    $ kd_direct.end()

    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Oh ! Une question pratique ! Mes petits représentants découvrent l'économie ! Je suis si émue."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    show screen kd_j3_contracts(1)
    kami "Si le texte passe, je proposerai des contrats rémunérés. Des tâches, des objectifs, un salaire. Comme dans vos vieux souvenirs d'avant moi, mais avec moins de paperasse inutile."
    show screen kd_j3_contracts(2)
    kami "Vous produisez, récoltez, transportez, réparez. Je vous paie. Vous achetez. Facile, non ?"

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Vous serez libres de travailler. Ou de ne pas travailler. Attention : la liberté de ne rien gagner est incluse dans l'offre."
    stop music fadeout .3
    play sound "audio/sfx_audio_drop.wav" volume .22
    show screen kd_j3_contracts(3)
    kami "Et ceux qui refuseront de travailler ? Eh bien... il faudra se débrouiller. Les rations ne seront plus là pour attendre les retardataires. Motivant !"
    hide screen kd_j3_contracts

    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])

    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])

    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "elen", duration=.4, hold=2)
    elen inquiet "Mais... ceux qui peuvent pas travailler ? Ils mangent quoi ?"
    julian reflexion "On ne peut pas rester avec les bons pour toujours ! Au moins, les gens pourront gagner leur vie !"
    $ trial_session_two_shot("ryn", "julian", duration=.40)
    ryn colere "Ah ouais ? Et les vieux, ils vont faire quoi ?! Tu les envoies travailler ?!"
    julian colere "Mais j'ai JAMAIS dit ça !"
    ryn colere "Alors réponds !"
    elias reflechit "Il y aura peut-être des petits travaux... enfin, si on peut encore travailler..."
    mara taquin "Merci, Elias. Tu viens d'inventer le travail pour ceux qui ne peuvent pas travailler."
    elias colere "Je cherche une solution, moi !"
    $ trial_session_shot("medium", "sael", duration=.4, hold=2)
    sael determine "Chez nous, quand quelqu'un n'a plus la force, on l'aide. On va pas le laisser crever au bord du champ !"
    lysa blase "Et si Kami met tous ses contrats à Nexus, vous faites quoi ? Vous payez le trajet avec des cailloux ?"
    julian colere "Vous pouvez me laisser finir au lieu de me faire dire n'importe quoi ?!"
    $ trial_session_shot("medium", "mara", duration=.3, hold=2)
    mara colere "JULIAN ! C'est Kami qui choisit les contrats ! Tu le comprends ? Elle enlève les rations et elle décide qui aura un salaire !"
    $ trial_session_shot("medium", "tomas", duration=.45, hold=2)
    tomas inquiet "E-Et le salaire... Il tombe quand ? Si quelqu'un commence demain, il mange demain aussi ?"
    nyra raison "Tomas, garde cette question. Kami, donne-nous une date pour les premiers contrats et dis-nous qui organise les livraisons. On ne peut pas décider sans ça."
    $ kd_direct.end()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    if kd_trial_live():
        $ trial_kami("taquin")
    else:
        scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Contrats disponibles dès l'entrée en vigueur ! Pour l'approvisionnement, vous découvrirez les joies de l'organisation humaine. Après tout, vous vouliez reprendre les choses en main !"
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])
    $ kd_direct.begin("debate", auto=False)
    $ trial_session_shot("medium", "iris", duration=.4, hold=2)
    iris colere "Ah bah voilà ! Elle choisit qui travaille et nous laisse nous débrouiller avec le reste !"
    $ trial_session_shot("medium", "kael", duration=.4, hold=2)
    kael inquiet "Sur Orbite, on peut pas se permettre de rater une livraison. Pas une seule."
    noam inquiet "Mais on voulait autoriser les échanges ! Quand est-ce qu'on a demandé de retirer la nourriture aux gens ?!"
    sael neutre "Nous devrons choisir quand même. Mais personne ne devra prétendre qu'il n'avait pas compris les risques."

    $ kd_direct.end()
    # ── Mini-jeu « Entretiens individuels » : un représentant à la fois ──
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_colere at adaptive_fullscreen with vpunch
    kami "Pause ! Pause, pause, PAUSE ! Vous parlez tous en même temps. Mes micros saturent, et mes spectateurs aussi."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Je vous accorde une suspension de séance. Allez chuchoter, supplier, marchander. Un pupitre à la fois."
    kami "Petite règle, parce que j'adore les règles : une seule conversation par personne. On ne harcèle pas les indécis. Enfin... pas deux fois."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Noam, mon chéri, toi qui adores parler aux gens... C'est ton moment. Ne me déçois pas."

    hide screen kami_broadcast_ui
    play sound "audio/trailer/trl_impact_deep.wav"
    stop music fadeout .45
    $ trial_end()
    call j3_persuasion_run from _call_j3_persuasion_run
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=0.6)

    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_colere at adaptive_fullscreen with vpunch
    kami "FIN DE LA RÉCRÉ ! Tout le monde à son pupitre !"

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Ceux qui ont changé d'avis, gardez-le pour vous. Ceux qui n'ont pas bougé... gardez-le aussi. J'adore les surprises."

    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("kael", "calme", -0.11),
        ("iris", "fatigue", 0.02),
        ("sael", "determine", 0.15),
        ("elen", "inquiet", 0.28),
        ("julian", "sourire", 0.41),
        ("mara", "neutre", 0.54),
        ("ryn", "reflechit", 0.67),
        ("nyra", "triste", 0.80),
        ("tomas", "hesitation", 0.93),
        ("lysa", "reflexion", 1.06),
        ("elias", "reflechit", 1.19),
    ])
    pause 0.3

    $ kd_direct.begin("intimate", auto=False)
    $ trial_session_shot("medium", "noam", duration=.4, hold=2)
    noam inquiet "On peut discuter encore des heures. On saura pas tout. Il va quand même falloir voter."
    nyra neutre "On a assez parlé pour savoir où chacun se situe. Relisez le texte si vous en avez besoin, mais je ne veux plus entendre quelqu'un réclamer une promesse de vote."

    # ── CLIFFHANGER 2 : le dernier indécis, avant le vote ──
    $ kd_direct.end()
    think "Je cherche Kael du regard. Chaque mot du débat semble l'avoir un peu plus éloigné d'une réponse."

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([
        ("ryn", "reflechit", 0.32),
        ("kael", "inquiet", 0.68),
    ])

    noam "Ryn... Kael... Vous avez réussi à vous décider ?"

    ryn triste "...Moi, je sais ce que je dois faire. Que ça me plaise ou non. Demain, je devrai regarder les gens de Limen en face."

    think "Reste Kael. Il m'avait dit qu'il déciderait devant le bulletin. Le bulletin n'est plus très loin."

    $ kd_direct.begin("intimate", auto=False)
    stop music fadeout 1.2
    $ kd_direct.fixed_close("kael", duration=.55)
    kael inquiet "Je…"

    kael triste "Sur Orbite, une erreur peut tuer des gens. Si une livraison saute, qu'est-ce qu'on fait ?"
    kael peur "J'en sais rien. C'est ça qui m'emmerde."

    noam inquiet "Kael, on peut te laisser une minute. Personne ne va te forcer à..."

    $ kd_direct.focus("kael")
    think "Il ouvre la bouche."
    pause .55
    $ kd_direct.end()

    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_colere at adaptive_fullscreen with vpunch
    kami "STOOOOOP !"
    kami "Non, non, NON ! Ne gâchez pas le suspense en lui faisant prononcer son choix avant le bulletin !"
    kami "Une main qui tremble au moment de voter... c'est de l'or pour l'audience ! Ne me privez pas de ça."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Gardez votre courage, vos regrets et vos petites lâchetés pour le secret de l'urne. C'est beaucoup plus élégant."
    kami "Une seule voix contre, et tout tombe. Je vous le répète une dernière fois, parce que je vous aime."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Alors... PLACE AU VOTE ! Pour, contre, abstention : il est temps de voir ce que vous valez quand plus personne ne vous entend."
    kami "J'ai tellement hâte de compter. Et ne vous inquiétez pas : je sais compter jusqu'à douze."

    # TEMPORAIRE : la route adoptée n'est pas encore complètement jouable.
    $ day3_force_rejection_temporary = True
    hide screen kami_broadcast_ui
    $ hideGroup()
    $ trial_end()
    jump vote_phase3_final

# ============================================================================
# ISSUES DU VOTE
# ============================================================================

label _3_VOTE_POUR:

    $ current_period = "Soir"
    
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    stop music fadeout 1.0
    $ kd_music_cue(kd_ost("music_hope", "music_friendship_01"), fadein=1.0, fadeout=0.6)

    pause 1.2

    play sound "audio/sfx_victory.mp3" volume .5
    $ interject("ADOPTÉ", color="#5DFF9A")

    show screen kami_broadcast_ui
    $ trial_end()
    scene bg_diffusion_taquin at adaptive_fullscreen with vpunch
    kami "VEEEEERT !"
    kami "ADOPTÉ ! Aucun vote contre ! Vous avez réussi à vous mettre d'accord ! Je... je crois que je vais pleurer. Enfin, si j'avais des glandes lacrymales."
    kami "Dès l'application du texte : adieu les bons de rationnement, adieu la distribution gratuite. Vous avez coupé un lien qui vous attachait depuis longtemps."
    kami "Le transport, le stockage, la vente et l'échange de marchandises sont autorisés. Félicitations, vous venez de rendre au monde une chose qu'il avait oubliée."

    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Bravo, mes petits révolutionnaires ! Vous avez demandé la liberté. Et moi, je vous l'offre."
    kami "En revanche... vous êtes-vous demandé pourquoi certains avaient peur de lâcher la laisse ?"
    kami "Désormais, vous marcherez sans filet. Oh, comme j'ai hâte de voir qui saura tenir debout !"

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    hide screen kami_broadcast_ui

    think "Vert."
    think "Elen pousse un cri. Julian bondit de son siège. Pendant une seconde, j'ai presque envie de les rejoindre."
    think "Puis je remarque que Kael n'a pas bougé."

    $ trial_session_group([
        ("julian", "sourire", 0.15),
        ("ryn", "jaloux", 0.38),
        ("elen", "joie", 0.61),
        ("mara", "rire_profond", 0.84),
    ])

    $ kd_direct.begin("comedy", auto=False)
    $ trial_session_two_shot("julian", "elen", duration=.40)
    julian joie "ON A RÉUSSI ! VOUS VOUS RENDEZ COMPTE ?! C'est notre premier amendement !"
    elen joie "OUAAAAAIS ! Personne a dit non ! C'est pareil que tout le monde oui, hein ?"
    $ kd_queue_character_motion("julian", "laugh")
    julian rire "Elen, viens là ! Ryn ! Vous avez vu ? On a réussi !"
    $ trial_session_shot("medium", "ryn", duration=.4, hold=2)
    ryn jaloux "Me touche pas."
    julian surpris "Oh, allez ! Même toi, tu peux être content cinq minutes !"
    ryn inquiet "Content ? Chez moi, y en a qui vont se retrouver sans rien à bouffer demain."
    mara taquin "Doucement, monsieur le vainqueur. La fête, c'est toi qui paies ?"
    julian colere "On vient de changer le monde et tu trouves encore moyen de te moquer ?!"
    mara rire_profond "Je me moque pas ! Je demande si on a encore des bons pour les petits fours."
    elen inquiet "Hé... Ryn ? Tu crois vraiment que ça va être aussi dur ?"
    ryn inquiet "J'en sais rien. C'est ça le pire."
    $ trial_session_shot("wide", duration=.45, hold=0)
    noam inquiet "Julian... laisse-le. On pourra fêter ça quand on saura ce qui se passe dehors."
    julian hesitation "Vous êtes incroyables. On a gagné, et j'ai l'impression d'être le seul à avoir le droit d'être heureux."
    mara taquin "T'as le droit d'être content. Arrête juste d'aller le faire chier avec ça."
    $ kd_direct.end()

    $ trial_session_group([
        ("elen", "joie", 0.30),
        ("kael", "mefiant", 0.70),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ trial_session_shot("medium", "kael", duration=.55, hold=3)
    stop music fadeout .8
    kael mefiant "Il faut que les livraisons continuent. Même une seule cargaison perdue..."
    kael triste "Non. Ça va aller. Il le faut."

    $ kd_direct.end()
    think "Julian sourit aux caméras. Elen cherche quelqu'un à serrer dans ses bras. Ryn détourne le regard."
    think "Kael murmure quelque chose à Nyra. Elle ne lui répond pas."
    think "C'est passé. Pourquoi j'arrive pas à me réjouir comme Elen ?"


    $ hideGroup()

    think "Il est dix-sept heures dix. Julian parle déjà de la prochaine réforme. Ryn passe devant lui sans un mot."
    think "Derrière moi, Julian essaie encore de faire trinquer quelqu'un. Je n'entends personne accepter."

    $ kd_music_cue(audio.music_sadness, fadein=1.0, fadeout=0.6)
    $ trial_end()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_184
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    think "Dans le couloir, les voix de la fête se perdent derrière moi. Je n'arrive pas à décider si je devrais être fier ou inquiet."

    call MAYBE_PLAY_SCRIPTED_DOOR("dortoir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_185
    scene bg_dortoir at adaptive_fullscreen with dissolve
    think "Il y a deux jours, je croyais que la difficulté serait de nous mettre d'accord."
    think "Aujourd'hui, je me demande si nous nous sommes réellement entendus sur les conséquences."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_186
    scene bg_chambre at adaptive_fullscreen with dissolve
    scene bg_cg012 at adaptive_fullscreen, day3_polish_sleep with Dissolve(.55)
    think "Je tombe sur le lit. Demain, le monde sera différent."
    think "Et s'il y a des gens qui se retrouvent sans rien, je pourrai pas dire que j'y avais pas pensé."

    $ phase3_over = True
    $ vote1 = "OUI"
    $ kami_grant_chapter_1_ending_reward("vote_oui")

    stop music fadeout 1.2
    window hide
    scene black with Dissolve(.75)
    pause .6
    call show_chapter_title("Fin du chapitre 1", "Chapitre 1 — Le poids d’une voix") from _call_show_chapter_title
    window auto

    pause 3.0

    # La suite du vote adopte n'est pas encore developpee.
    # Conserver la scene et le succes de ce vote, puis annoncer explicitement
    # le retour a la chronologie jouable (vote refuse) pour eviter un cul-de-sac.
    call screen kd_route_vote_convergence("j03_trade")
    $ vote1 = "NON"
    call end_day("4", sleeping=True) from _call_end_day_3

    jump _4_0_REVEIL_CHAMBRE

label _3_VOTE_CONTRE:

    $ current_period = "Soir"

    call MAYBE_PLAY_SCRIPTED_DOOR("conclave", "bg_conclave") from _call_MAYBE_PLAY_SCRIPTED_DOOR_187
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    stop music fadeout 1.0
    pause .65

    play sound "audio/sfx_vote_contre.wav" volume .55
    $ interject("REJETÉ", color="#FF4D6D")

    show screen kami_broadcast_ui
    $ trial_end()
    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "ROOOOOUGE !"
    kami "REJETÉ ! Un seul vote contre ! Une toute petite voix a suffi pour anéantir votre belle unanimité."
    kami "Les bons restent en place. La distribution gratuite continue. Le commerce reste interdit. Rien ne change... pour le moment."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Alors, la prochaine fois que vous vous plaindrez d'un bon de rationnement, pensez à ce joli instant."
    kami "Vous aviez la possibilité de tout bouleverser. Quelqu'un ici a dit non. Qui ? Mais voyons... le secret du vote, c'est sacré !"

    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    kami "Félicitations, mes petites souris prudentes ! Vous avez préféré garder vos habitudes. Je suis presque attendrie."
    kami "C'est beaucoup moins amusant pour moi, évidemment. Mais rassurez-vous : nous avons encore de nombreux votes pour nous détester."

    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(KDTS_RING[:12])
    hide screen kami_broadcast_ui

    think "Rouge."
    think "L'écran s'éteint. Pas de cris, pas d'applaudissements. Rien."
    pause .65
    play sound "audio/sfx_creak.mp3" volume .55
    with hpunch
    think "Puis Julian repousse sa chaise si violemment que tout le monde sursaute."

    $ trial_session_group([
        ("julian", "colere", 0.02),
        ("ryn", "fatigue", 0.26),
        ("mara", "colere", 0.50),
        ("elen", "triste", 0.74),
        ("kael", "doute", 0.90),
        ("nyra", "raison", 1.14),
    ])

    $ kd_direct.begin("confrontation", auto=False)
    $ trial_session_shot("medium", "julian", duration=.22, hold=1)
    $ kd_music_cue(kd_ost("music_anger", "music_suspicion"), fadein=1.0, fadeout=0.6)
    $ kd_queue_character_motion("julian", "shock")
    julian colere "NON ! On avait une chance ! Une vraie chance de changer quelque chose !"

    $ kd_queue_character_motion("ryn", "exhausted")
    $ trial_session_shot("medium", "ryn", duration=.4, hold=2)
    ryn fatigue "On pouvait aussi condamner des gens à crever sans rations. C'est pas si simple."

    mara colere "Fantastique. On garde les pénuries, les formulaires et les files d'attente. On a sauvé notre petite routine !"

    $ trial_session_shot("close", "elen", duration=.55, hold=3)
    elen triste "Je... j'étais sûre qu'on y arriverait. Même juste pour une fois."
    elen triste "Je l'avais presque promis aux gens qui nous regardent..."

    $ trial_session_shot("medium", "kael", duration=.4, hold=2)
    kael doute "Je suis soulagé pour les livraisons. Enfin... non, pas vraiment. Les pénuries sont toujours là."

    $ trial_session_shot("medium", "nyra", duration=.4, hold=2)
    nyra raison "Julian, arrête. Tu n'as aucune idée de qui a voté non. Si tu veux qu'on puisse encore discuter demain, laisse les autres tranquilles."

    play sound "audio/sfx_metal_clank.mp3" volume .55
    with vpunch
    think "Julian frappe brusquement la table. Elen sursaute et Tomas lui demande de se calmer, mais il ne l’écoute pas."

    $ trial_session_shot("field", "julian", duration=.20, hold=0)
    julian colere "Et ça, c'est censé être une décision responsable ?! On n'a même pas essayé !"
    julian colere "On va continuer à rationner des miettes pendant que les gens manquent de tout ! On avait une ouverture, et quelqu'un l'a refermée !"

    $ trial_session_shot("reverse", "ryn", duration=.20, hold=0)
    ryn colere "C'est la règle ! Tu voulais convaincre tout le monde. Tu n'as pas réussi !"
    ryn colere "Et celui qui a dit non avait peut-être des raisons ! Tu sais ce que Limen risquait de perdre ?!"

    $ trial_session_shot("field", "julian", duration=.18, hold=0)
    julian colere "ET TU SAIS CE QU'ON RISQUE EN CONTINUANT COMME AVANT ?!"

    $ trial_session_shot("reverse", "ryn", duration=.18, hold=0)
    ryn colere "BAISSE D'UN TON, OU JE VAIS TE FAIRE ASSEOIR !"
    mara colere "Pendant ce temps, ceux qui ont les moyens de contourner les règles continueront à se débrouiller. Quelle surprise."
    noam colere "Julian, arrête ! On ne peut pas refaire le scrutin en hurlant plus fort que les autres !"
    $ trial_session_shot("medium", "nyra", duration=.5, hold=3)
    nyra neutre "La séance est terminée. Je vous propose qu'on rentre chacun de notre côté. Si vous avez encore quelque chose à régler, faites-le quand vous serez calmés."

    $ trial_session_shot("wide", duration=.5, hold=0)
    $ kd_direct.end()
    think "Julian examine les visages un à un. Personne ne soutient son regard longtemps."

    think "Je me lève sans dire au revoir. Les voix continuent derrière moi. Pour une fois, je n'ai plus envie d'essayer de les réunir."

    $ hideGroup()

    stop music fadeout 1.2
    $ trial_end()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_189
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    think "Le couloir est vide. J'entends encore Julian crier derrière la porte."
    call MAYBE_PLAY_SCRIPTED_DOOR("dortoir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_190
    scene bg_dortoir at adaptive_fullscreen with dissolve
    play day3_polish_ambience "audio/sfx_clim.mp3" loop volume .09 fadein .45
    think "Je traverse le dortoir. La porte de chaque chambre me paraît être une bonne raison de ne parler à personne."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_191
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop day3_polish_ambience fadeout .4
    scene bg_cg012 at adaptive_fullscreen, day3_polish_sleep with Dissolve(.55)
    $ kd_music_cue(audio.music_sadness, fadein=1.0, fadeout=0.6)
    think "Je m'effondre sur le lit, encore habillé. Je n'ai même pas la force de poser ma tablette."
    think "La voix de Julian me revient. Puis celle de Tomas dans la salle de repos."
    think "J'ai encore la voix de Tomas dans les oreilles. Et celle de Julian, juste après."
    think "Dans trois jours, on recommence. Je n'ai aucune envie de revoir leurs têtes autour de cette table."

    $ phase3_over = True
    $ vote1 = "NON"
    $ kami_grant_chapter_1_ending_reward("vote_non")

    stop music fadeout 1.2
    window hide
    scene black with Dissolve(.75)
    pause .6
    call show_chapter_title("Fin du chapitre 1", "Chapitre 1 — Le poids d’une voix") from _call_show_chapter_title_1
    window auto

    pause 3.0

    call end_day("4", sleeping=True) from _call_end_day_24

    jump _4_0_REVEIL_CHAMBRE

# Total jour 3 : 17m
# Total J0-J3 : 1h25
