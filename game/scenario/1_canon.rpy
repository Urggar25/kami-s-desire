
# J1 polish : overlays purement Ren'Py, aucun asset supplémentaire.
default day1_polish_pnc_hover = None
# Saved encounter progress; also initialized when loading older saves.
default day1_presentations_seen = []

init python:
    renpy.music.register_channel("day1_polish_ambience", mixer="sfx", loop=True)

transform day1_polish_red_pulse:
    alpha 0.06
    ease 0.60 alpha 0.24
    ease 0.60 alpha 0.06
    repeat

screen day1_polish_emergency(message):
    zorder 5
    modal False
    add Solid("#b50920") at day1_polish_red_pulse
    frame:
        xalign 0.5
        yalign 0.06
        background Solid("#230b16e8")
        padding (18, 8)
        text message size 28 color "#ff9ba5"

transform day1_polish_readout_in:
    alpha 0.0
    yoffset -10
    ease 0.22 alpha 1.0 yoffset 0

screen day1_polish_readout(title, detail, warning=False):
    zorder 8
    modal False
    frame at day1_polish_readout_in:
        xalign 0.94
        yalign 0.10
        background Solid("#101c29ee")
        padding (20, 12)
        vbox:
            spacing 6
            text title size 27 color ("#ff9ba5" if warning else "#a5eaff")
            text detail size 23 color "#e2edf5"

transform day1_polish_slow_zoom:
    align (0.5, 0.5)
    zoom 1.0
    ease 3.0 zoom 1.045

transform day1_polish_treadmill:
    align (0.5, 0.5)
    zoom 1.035
    yoffset -6
    ease 0.16 yoffset 6
    ease 0.16 yoffset -6
    repeat

default noam_room_jammer_on = True
default choix_1_soir = "dormir"
default day1_wake_edge_enabled = False
default day1_wake_edge_started = None
default day1_wake_edge_triggered = False
default day1_wake_pan_last = None
define sfx_drop = "audio/sfx_drop.mp3"
define sfx_shower = "audio/sfx_shower.mp3"

init 2 python:
    day1_amendment_cards = [
        {
            "id": "information_locale",
            "title": "Parole locale encadrée",
            "commandment": "Cinquième Commandement",
            "intent": "Autoriser les informations locales non politiques.",
            "short_wording": "Les faits locaux, immédiats et non sensibles peuvent être communiqués sans validation préalable.",
            "wording": "La transmission d'informations non validées reste interdite pour les sujets politiques, stratégiques ou interdistricts. Les faits locaux, immédiats et non sensibles peuvent être communiqués sans validation préalable d'ARCHIVE.",
            "risks": "Risque de flou entre fait local et information politique.",
        },
        {
            "id": "assistance_minimale",
            "title": "Assistance possible",
            "commandment": "Commandements de conduite civile",
            "intent": "Protéger le geste d'aide quand il ne met personne en danger.",
            "short_wording": "Un citoyen peut porter assistance en cas de danger immédiat si son geste n'aggrave pas la situation.",
            "wording": "Aucun citoyen ne peut être sanctionné pour avoir porté assistance à une personne en danger immédiat, si cette assistance n'aggrave pas la situation et ne contrevient pas à une procédure de sécurité active.",
            "risks": "Risque d'interprétations abusives en situation de crise.",
        },
    ]

# Ouverture J1 : caméra rapprochée persistante, panoramique au curseur.
# La caméra reste active pendant TOUS les dialogues rapprochés, même en cas
# de changement d'expression. On n'applique jamais d'alpha au décor.
init python:
    def day1_wake_pan(trans, st, at):
        import math
        # Exponential damping based on elapsed time, not frame count.
        previous = store.day1_wake_pan_last
        dt = 0.016 if previous is None or st < previous else max(0.0, min(0.10, st - previous))
        store.day1_wake_pan_last = st
        blend = 1.0 - math.exp(-8.0 * dt)
        try:
            mx, my = renpy.get_mouse_pos()
            sw, sh = float(renpy.config.screen_width), float(renpy.config.screen_height)
            # Recadrage dans l'image agrandie, sans afficher ses bordures.
            tx = -(mx / sw - 0.5) * 210.0
            ty = -(my / sh - 0.5) * 110.0
            # Léger tremblement indicateur quand le regard bute sur un bord.
            if (store.day1_wake_edge_enabled and
                    (mx <= sw * .05 or mx >= sw * .95 or
                     my <= sh * .05 or my >= sh * .95)):
                import math
                tx += math.sin(st * 65.0) * 5.0
                ty += math.cos(st * 79.0) * 4.0
            trans.xoffset += (tx - trans.xoffset) * blend
            trans.yoffset += (ty - trans.yoffset) * blend
        except Exception:
            pass
        return 0.016

# Subjective camera: blur both the room and Lysa on the master layer.
transform day1_wake_focus:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    blur 18
    rotate -1.2
    ease 1.35 blur 0 rotate 0
    function day1_wake_pan

transform day1_wake_close:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    blur 0
    rotate 0
    function day1_wake_pan

# Legacy transform names retained for saved games.
transform day1_wake_close_talk:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    function day1_wake_pan

transform day1_wake_jolt:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    easeout 0.10 rotate -2.0 xoffset -24 yoffset 14
    ease 0.16 rotate 1.2 xoffset 18 yoffset -8
    ease 0.23 rotate 0 xoffset 0 yoffset 0

transform day1_wake_face_shake:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    easeout 0.10 zoom 1.83 rotate -2.4 xoffset -26 yoffset 18
    ease 0.16 rotate 1.5 xoffset 19 yoffset -10
    ease 0.30 zoom 1.68 rotate 0 xoffset 0 yoffset 0

transform day1_wake_pullback:
    zoom 1.68
    xalign 0.5
    yalign 0.41
    ease 1.2 zoom 1.0 xalign 0.5 yalign 0.5 xoffset 0 yoffset 0

transform day1_wake_lid(top=True):
    xalign 0.5
    yalign (0.0 if top else 1.0)
    xsize config.screen_width
    ysize (config.screen_height // 2 + 2)
    ease 0.65 ysize 0

screen day1_wake_opening():
    zorder 998
    add Solid("#000") at day1_wake_lid(True)
    add Solid("#000") at day1_wake_lid(False)
    timer 0.70 action Hide("day1_wake_opening")

# =============================================================================

init python:
    import time as _day1_wake_time

    def day1_wake_activate_secret():
        if store.day1_wake_edge_enabled and not store.day1_wake_edge_triggered:
            store.day1_wake_edge_triggered = True
            store.day1_wake_edge_enabled = False
            renpy.hide_screen("day1_wake_edge_watch")
            renpy.call_in_new_context("_1_WAKE_HIDDEN_SCENE")

    def day1_wake_edge_tick():
        if not store.day1_wake_edge_enabled or store.day1_wake_edge_triggered:
            return
        w, h = renpy.config.screen_width, renpy.config.screen_height
        mx, my = renpy.get_mouse_pos()
        edge = mx <= w * .05 or mx >= w * .95 or my <= h * .05 or my >= h * .95
        if not edge:
            store.day1_wake_edge_started = None
            return
        now = _day1_wake_time.monotonic()
        if store.day1_wake_edge_started is None:
            store.day1_wake_edge_started = now
        elif now - store.day1_wake_edge_started >= 3.0:
            day1_wake_activate_secret()

screen day1_wake_edge_watch():
    key "K_F6" action Function(day1_wake_activate_secret)
    timer 0.08 repeat True action Function(day1_wake_edge_tick)

# Reactions silencieuses du groupe : changement d'expression uniquement.
# La camera/focalisation et les animations de dialogue existantes restent actives.
init python:
    _day1_group_cast = [
        ("lysa", "neutre", -0.11), ("noam", "inquiet", 0.01),
        ("ryn", "colere", 0.13), ("mara", "rire", 0.25),
        ("tomas", "reflechit", 0.37), ("elen", "surpris", 0.49),
        ("julian", "peur", 0.60), ("iris", "inquiet", 0.72),
        ("nyra", "triste", 0.84), ("kael", "calme", 0.96),
        ("elias", "neutre", 1.08), ("sael", "raison", 1.20),
    ]

    def day1_group_reaction(**expressions):
        """Actualise les expressions des temoins, sans ajouter de dialogue."""
        store.showGroup([
            (name, expressions.get(name, face), position)
            for name, face, position in _day1_group_cast
        ])

# J1: explicit group shots, using the existing two-layer camera.
init python:
    def day1_group_shot(tags, zoom=1.22, duration=0.32):
        positions = [store.char_pos[tag] for tag in tags if tag in store.char_pos]
        if not positions:
            return
        store._cinema_manual_override = True
        store._cinema_manual_speaker_focus = True
        center = sum(positions) / float(len(positions))
        # cam_apply expects a normalized pan target, not the world-space center.
        target = 0.5 + (center - 0.5) * zoom / (zoom - 1.0) if zoom > 1.0 else 0.5
        cam_move(max(0.0, min(1.0, target)), 0.45, zoom, duration)

    def day1_group_release():
        store._cinema_manual_speaker_focus = False
        release_cam(t=0.32)

transform day1_group_reaction_in:
    alpha 0.0
    xoffset 30
    easeout 0.20 alpha 1.0 xoffset 0
    pause 0.65
    ease 0.20 alpha 0.0

screen day1_group_glance(tag, expression):
    zorder 90
    frame at day1_group_reaction_in:
        xalign 0.84
        yalign 0.18
        padding (3, 3)
        background Solid(kd_char_color(tag))
        add kd_face(tag, expression, 210)
    timer 1.10 action Hide("day1_group_glance")

# J1: one self-contained biometric insert. No dialogue under the overlay.
transform day1_bio_in:
    alpha 0.0
    xoffset 38
    easeout 0.22 alpha 1.0 xoffset 0

transform day1_bio_scan:
    alpha 0.0
    ypos 12
    linear 0.10 alpha 1.0
    linear 0.57 ypos 222
    linear 0.08 alpha 0.0

transform day1_bio_hand:
    alpha 0.35
    ease 0.30 alpha 1.0

transform day1_bio_denied:
    alpha 0.0
    xoffset 12
    easeout 0.10 alpha 1.0 xoffset -5
    ease 0.12 xoffset 0

transform day1_bio_static:
    alpha 1.0
    xoffset 0

transform day1_bio_exit:
    alpha 1.0
    easein 0.20 alpha 0.0 xoffset 28

transform day1_bio_progress:
    xzoom 0.0
    xanchor 0.0
    linear 0.75 xzoom 1.0

screen day1_access_terminal(phase="idle", attempts=2):
    zorder 110
    modal False
    $ rejected = phase in ("denied", "exit")
    $ accent = "#ff7182" if rejected else "#75e5d2"
    $ root = "images/effects/biometric_"
    # Explicit dimensions, no unsupported xfill/yfill on add statements.
    fixed:
        xysize (720, 340)
        xalign 0.69
        yalign 0.35
        at (day1_bio_in if phase == "idle" else day1_bio_exit if phase == "exit" else day1_bio_static)
        add (root + "panel.svg")
        text "CONCLAVE  /  ACCESS CONTROL" xpos 34 ypos 30 size 21 color "#a8cbdc"
        text "01 / PALM" xalign 0.94 ypos 30 size 18 color "#7699af"
        add (root + "hand.svg") at day1_bio_hand:
            xpos 35
            ypos 66
            xysize (214, 214)
        if phase == "scan":
            add (root + "scan.svg") at day1_bio_scan:
                xpos 28
                xysize (228, 35)
        if rejected:
            add (root + "lock.svg") at day1_bio_denied:
                xpos 250
                ypos 193
                xysize (62, 62)
        text "BIOMETRIC ID" xpos 329 ypos 80 size 18 color "#85a7bc"
        text ("NOAM" if phase != "idle" else "—") xpos 326 ypos 105 size 42 color "#e3f5ff"
        if rejected:
            text "PERMISSION" xpos 329 ypos 160 size 27 color accent
            text "DENIED" at day1_bio_denied:
                xpos 326
                ypos 187
                size 48
                color accent
        else:
            text ("SCANNING..." if phase == "scan" else "PLACE PALM") xpos 329 ypos 172 size 29 color accent
        add Solid("#1b3647", xysize=(325, 4)) xpos 329 ypos 251
        if phase == "scan":
            add Solid(accent, xysize=(325, 4)) at day1_bio_progress:
                xpos 329
                ypos 251
        elif rejected:
            add Solid(accent, xysize=(325, 4)) xpos 329 ypos 251
        text "ATTEMPTS" xpos 329 ypos 296 size 19 color "#91acbf"
        for i in range(3):
            add Solid(accent if i < attempts else "#263c4b", xysize=(28, 10)) xpos (440 + i * 35) ypos 303
        text ("%d/3" % attempts) xpos 600 ypos 288 size 30 color accent

# J1: progressive loss of perception. Separate audio channels keep the
# heartbeat and tinnitus audible at the same time.
init python:
    renpy.music.register_channel("day1_pulse", mixer="sfx", loop=False)

transform day1_asphyxia_overlay_in:
    alpha 0.0
    ease 1.0 alpha 0.16
    ease 2.0 alpha 0.36

transform day1_asphyxia_tunnel:
    alpha 0.0
    zoom 1.35
    align (0.5, 0.5)
    ease 1.0 alpha 0.75 zoom 1.0
    ease 2.0 alpha 1.0 zoom 1.0

transform day1_asphyxia_camera:
    zoom 1.06
    align (0.5, 0.5)
    rotate 0
    blur 0
    ease 0.9 zoom 1.12 rotate -1.8 blur 3
    ease 1.4 zoom 1.18 rotate 2.2 blur 9
    ease 0.7 zoom 1.21 rotate -3.0 blur 14

transform day1_asphyxia_cg:
    zoom 1.04
    align (0.5, 0.5)
    ease 2.0 zoom 1.12

transform day1_tunnel_edge(top=True):
    xalign 0.5
    yalign (0.0 if top else 1.0)
    xsize config.screen_width
    ysize 0
    ease 3.0 ysize int(config.screen_height * 0.19)

screen day1_asphyxia_overlay():
    # Le say screen est au zorder 0 : les paupieres et le voile restent
    # derriere la boite de dialogue, sans modifier leur animation.
    zorder -1
    add Solid("#26030c") at day1_asphyxia_overlay_in
    add "images/effects/stress_vignette.svg" at day1_asphyxia_tunnel
    add Solid("#08060b") at day1_tunnel_edge(True)
    add Solid("#08060b") at day1_tunnel_edge(False)

label _1_CANON:
# =============================================================================

    $ day_id = 1
    $ day1_presentations_seen = []
    $ current_day = 1
    $ noam_has_juliette_drawing = True
    $ current_period = "Matin"
    $ cafeteria_food_level = "high"

    # Le cadrage manuel du réveil est indépendant du système global de dialogue.
    $ _cinema_manual_speaker_focus = False
    $ _cinema_manual_override = True
    $ day1_wake_edge_enabled = False
    $ day1_wake_edge_started = None
    $ day1_wake_edge_triggered = False
    $ day1_wake_pan_last = None
    # Gros plan dès la PREMIÈRE réplique : décor et Lysa dans la caméra.
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("lysa", "blase", 0.50)])
    camera master at day1_wake_focus
    stop music fadeout 0.3
    play day1_polish_ambience "audio/sfx_clim.mp3" loop volume 0.16 fadein 0.5
    show screen day1_wake_opening
    lysa blase "Hé. Hé, tu m'entends ?"
    think "Quelqu'un m'appelle. Une voix de fille, beaucoup trop près de mon oreille."
    lysa blase "Non, mais c'est pas vrai... Tu vas te réveiller, oui ?!"

    # Gros plan sur le visage de Lysa, secousses de point de vue.
    # Aucun bras superposé : les deux personnages restent dans la même perspective.
    camera master at day1_wake_face_shake
    $ renpy.pause(0.67, hard=True)
    camera master at day1_wake_close
    $ blink()
    $ day1_wake_edge_enabled = True
    show screen day1_wake_edge_watch
    noam inquiet "Mh... Arrête de me secouer..."
    lysa blase "Ah ! Enfin ! J'ai cru que tu comptais dormir jusqu'au prochain Conclave."
    noam inquiet "Le prochain quoi...?"
    lysa taquin "Oh, rien. Juste la réunion la plus importante de ta vie. Tu peux te rendormir, si tu veux."
    think "Je connais cette voix... Lysa ?"
    think "J'ai encore du mal à faire le point."
    lysa blase "Tu m'entends au moins ? Ça fait un moment que je te parle, et les autres commencent déjà à s'agiter."
    noam inquiet "Oui, je t'entends... T'es obligée de me secouer comme ça ?"
    lysa blase "Bah quoi ? J'allais pas te laisser dormir là toute la journée."
    think "Il y a du monde derrière elle. Où est-ce qu'on m'a emmené ?"
    noam inquiet "J'ai la tête en vrac... On est où ?"
    lysa reflexion "Regarde autour de toi, tu devrais finir par deviner."

    $ day1_wake_edge_enabled = False
    hide screen day1_wake_edge_watch
    # Le gros plan ne prend fin QU'ICI. Recul continu avant la discussion.
    camera master at day1_wake_pullback
    stop day1_polish_ambience fadeout 0.8
    pause 1.25
    camera master
    $ _cinema_manual_speaker_focus = False
    $ _cinema_manual_override = False
    $ showGroup([
        ("lysa", "neutre", -0.11),
        ("noam", "inquiet", 0.01),
        ("ryn", "colere", 0.13),
        ("mara", "rire", 0.25),
        ("tomas", "reflechit", 0.37),
        ("elen", "surpris", 0.49),
        ("julian", "peur", 0.60),
        ("iris", "inquiet", 0.72),
        ("nyra", "triste", 0.84),
        ("kael", "calme", 0.96),
        ("elias", "neutre", 1.08),
        ("sael", "raison", 1.20),
    ])
    play music "music/bgm_calm_not_peace.mp3" fadein 1.5

    $ blink ()
    think "Douze sièges disposés en cercle. Certains reprennent leurs esprits, d'autres discutent déjà à voix basse. Mon regard passe de l'un à l'autre, sans que je reconnaisse la plupart de ces visages."
    noam inquiet "Attends... C'est vraiment le Conclave ?"
    lysa reflexion "J'en sais pas beaucoup plus que toi, mais ouais. Ça ressemble bien à ce que Kami pourrait appeler le Conclave."
    lysa blase "Et tous ces gens... On sait même pas à qui on a affaire."

    lysa reflexion "Bon. De toute façon, va bien falloir qu'on apprenne à les connaître."

    think "Je regarde autour, en m'efforçant de ne pas parler. Je ne reconnais aucun autre visage. Donc c'est vrai : les douze représentants sont bien réunis dans la même cage."

    $ day1_group_shot(("ryn",), 1.35, 0.15)
    play sound sfx_thud
    "Un homme se lève d'un bond. Son siège claque au sol."

    $ day1_group_reaction(iris="peur", elen="inquiet", mara="taquin", tomas="surpris")
    $ kd_queue_character_motion("ryn", "anger")
    ryn colere "Putain mais on est où là ?!"
    ryn colere "Qui a fait ça ?!"

    $ day1_group_reaction(ryn="colere", iris="blase", lysa="blase", elen="inquiet")
    $ day1_group_shot(("ryn", "mara"), 1.22)
    $ kd_queue_character_motion("mara", "laugh")
    mara rire "Tu veux dire... à part l'IA qui tient le monde en laisse ?"
    mara taquin "Et toi, t'as fini de gueuler ? Parce que là, tu nous réveilles tous une deuxième fois."
    "Elle fait un mouvement de tête dans une direction, pour montrer une caméra."

    ryn colere "Hein ?! Mais de quoi vous parlez ?"
    ryn colere "Je parle de ce qui nous arrive, là, maintenant."
    ryn colere "Qui nous a endormis."
    ryn colere "Qui nous a trimballés ici."
    ryn colere "J'en ai rien à foutre de Kami et de ses règles idiotes moi !"

    tomas reflechit "C-Comment ça t'es au courant de rien ..?"
    tomas reflechit "Tu... Tu as bien entendu l'annonce, non ?!"

    $ day1_group_shot(("elen",), 1.28, 0.25)
    elen surpris "Aaaaah, je sais même pas depuis combien de temps on était là, c'est quand même nous qu'on a emballés dans des boîtes, non ?"
    elen surpris "Oh ! Vous croyez qu'ils ont prévu à manger ? Parce que le gaz, franchement, ça ouvre l'appétit et—"

    ryn colere "Hein ?! Emballé dans des boîtes ? Mais qu'est-ce que vous racontez ? Et qui vous êtes d'abord !"

    $ day1_group_reaction(lysa="blase", mara="taquin", elen="inquiet", kael="surpris")
    lysa blase "Sérieux ? Comment ça t'es au courant de rien ?"

    ryn colere "Vous êtes de mèche avec ceux qui m'ont attaqué ? C'est ça ?!"
    ryn colere "Vous avez de la chance de m'avoir pris dans le dos, sinon je vous aurais eu !"

    mara taquin "Ah parce qu'en plus tu as perdu la bagarre ?!"

    ryn colere "Quoi ?? Qu'est-ce que t'as dit !"

    mara taquin "Oh, ça va. Je plaisantais."
    elen surpris "Hé, attendez ! Vous êtes sûrs qu'on est tous censés être là ?"
    mara taquin "Je sais pas. Demande-lui, il a l'air aussi perdu que nous."
    $ day1_group_release()
    call cutin("ryn") from _call_kd_cutin_1_ryn
    ryn colere "TU TE FOUS DE MOI ?!"
    elen inquiet "Hé, mais... pourquoi il nous crie dessus ?"
    think "À peine réveillés, et il y a déjà deux conversations que personne ne contrôle."

    $ _cinema_manual_speaker_focus = False

    $ wide_shot(t=0.30)
    noam "Bon, attendez ! On est tous dans le même bateau, non ? Se gueuler dessus ne nous aidera pas à sortir."
    mara taquin "Le même bateau ? J'espère que t'as pas le permis."
    ryn colere "On n'est PAS sur un bateau !"
    show screen day1_group_glance("lysa", "blase")
    lysa blase "Merci, capitaine. On avait un doute."
    noam inquiet "C'était une expression..."
    think "J'aurais dû me taire. Ça aurait au moins fait un argument de moins."

    think "Je cherche les caméras. Elles sont propres, discrètes, partout. Enfin quelque chose de familier."

    $ day1_group_reaction(mara="rire", ryn="colere", iris="blase", nyra="reflexion")
    julian peur "On pourrait peut-être discuter sans hurler, non ?"
    julian reflexion "C'est exactement ce qu'elle veut : qu'on commence à s'engueuler. Je vais pas lui faire ce plaisir."
    mara taquin "Oh, quelle noblesse. Monsieur va sauver l'humanité en parlant doucement."
    julian sourire "Tu peux essayer, toi aussi. C'est gratuit."
    mara rire "J'ai pas dit que j'avais envie de sauver l'humanité."

    iris inquiet "Tu ne changeras donc jamais."
    iris blase "On attend quoi ? Un miracle ? Une notice ? Quelqu'un de compétent ? On ne sait même pas ce qu'on doit faire."
    elias inquiet "On peut peut-être commencer par chercher une sortie ?"
    iris desaccord "Attends. Est-ce que quelqu'un a encore la tête qui tourne ? On sait même pas ce qu'ils nous ont fait respirer."
    show screen day1_group_glance("elias", "gene")
    elias gene "Un peu, oui. Mais ça va."
    kael calme "Pour sa défense, c'est pas la pire idée qu'on ait eue depuis notre réveil."
    ryn colere "Et c'était quoi, la pire ?!"
    kael calme "Je voulais pas désigner de volontaire."

    nyra neutre "Kael, regarde le terminal. Les autres, vérifiez les sièges et les murs. On perd du temps à crier."
    nyra neutre "Elle contrôle tout ici. Il faut trouver ce qu'on peut faire sans elle."

    kael calme "D'accord, mais on ne sait pas encore ce qu'on peut faire sans elle."
    kael calme "Si ça se trouve ça la fait marrer de voir douze inconnus enfermés dans une pièce."

    elen inquiet "Hein ?? On est enfermés ?!"
    elen inquiet "Mais comment qu'on va faire..."
    $ day1_group_shot(("elen",), 1.25, 0.25)
    elen fatigue "Aaaahh ! En plus j'ai envie d'aller faire pipi !"
    elen inquiet "C'est sérieux, hein ! J'ai cherché des toilettes dans mon rêve et y en avait même pas !"
    mara taquin "C'est peut-être ça, le fameux test de l'humanité."
    $ day1_group_release()
    sael raison "On peut éviter les plaisanteries et chercher un plan de cette salle."
    elen desaccord "Ben justement ! Un plan avec des toilettes !"
    think "Je crois qu'elle est sincèrement la plus motivée de nous tous."

    ryn reflechit "Et bah retiens-toi. Fais comme tout le monde"

    mara rire "Facile à dire quand on est un mec. Tu pourrais aller pisser dans un coin de la pièce que y'aurait pas de problème."

    ryn colere "Quoi ?! C'est pas parce que je suis de Limen que je sais pas me tenir !"

    mara rire "J'adore. Douze pigeons, zéro animateur. Et un susceptible."
    mara taquin "Il est vraiment mal foutu cet enlèvement. Amatrice !"
    julian sourire "Tu devrais lui proposer tes services."
    mara rire "Avec plaisir. J'aurais au moins mis de la musique."
    tomas hesitation "P-Pour rappel, on est peut-être enregistrés..."
    mara taquin "Alors elle pourra prendre des notes."

    tomas reflechit "T-Tu sais qu'elle entend tout ce qu'on dit ? Tout le temps."
    tomas reflechit "C'est pas parce qu'elle dit rien qu'elle nous écoute pas."

    think "D'habitude, Kami adore être présente. Là, c'est comme une salle de classe sans prof."
    think "Sauf qu'ici le prof peut tuer les élèves à tout moment, et à distance."

    $ _cinema_manual_speaker_focus = False

    $ wide_shot(t=0.35)
    lysa fatigue "... Silence radio."

    noam reflexion "Ça veut dire quoi pour toi ?"

    lysa blase "J'en sais rien."
    $ kd_queue_character_motion("lysa", "surprise")
    "Lysa s'approche du lecteur de la porte."
    play sound "audio/sfx_beep.mp3" volume 0.65
    lysa colere "Putain, ça s'ouvre pas."

    tomas neutre "Tu as une erreur en particulier ?"

    lysa "Hein ? Euh attends..."
    lysa "Permission denied... C'est tout ce que ça dit."
    show screen day1_polish_readout(_("ACCÈS REFUSÉ"), _("Tentatives : 1/3"), True)
    pause 0.6
    hide screen day1_polish_readout

    tomas reflechit "D-Donc ça te détecte et... Et il y a un système de permission par personne..."
    tomas raison "On devrait peut-être tous essayer ?"
    ryn determine "Voilà une idée ! Allez, poussez-vous."
    lysa blase "Tu veux vraiment faire la queue pour te faire recaler par une porte ?"
    ryn colere "Tu préfères rester là à rien faire ?"
    nyra hesitation "Ryn, note les portes qui refusent de s'ouvrir. Si les messages sont différents, on aura au moins quelque chose à comparer."
    mara neutre "Attendez, ça affiche vraiment un nom quand on pose la main ?"

    lysa blase "T'en as d'autres des idées de génie ?"
    lysa fatigue "Je vois pas pourquoi l'un d'entre nous aurait des permissions que les autres n'auraient pas."

    $ day1_group_shot(("nyra",), 1.20, 0.40)
    nyra hesitation "Ou alors elle nous laisse nous engueuler. Ça fonctionne assez bien pour l'instant."

    pause 0.4

    $ day1_group_reaction(ryn="colere")
    $ day1_group_release()
    think "Les regards circulent. Personne n'a l'air coupable, ce qui ne m'aide absolument pas."
    think "L'un d'entre nous a-t-il la permission d'ouvrir la porte ?"

    elias inquiet "Sinon, on peut tenter de la forcer."
    elias gene "Enfin, j'ai pas dit qu'on allait la défoncer. Juste... regarder si elle bouge."
    ryn determine "Ça, je peux le faire."
    iris peur "Non ! C'est justement ce qu'il ne faut pas faire !"
    ryn colere "Tu veux décider à ma place ?"
    sael raison "Ryn, recule. Personne ne touche à cette porte tant qu'on sait pas ce qui peut arriver."
    mara sourire "Pour une fois, je vote avec la porte."

    iris peur "Tu veux nous faire tuer ou quoi ?!"

    sael raison "Il n'y a pas le choix."
    sael raison "Ma grand-mère disait toujours de réfléchir avant de se jeter sur une porte fermée."
    sael raison "Il faut prendre une décision claire."
    elen inquiet "Il y a une troisième possibilité ?"
    sael raison "Laquelle ?"
    elen peur "Quelqu'un nous explique où sont les toilettes."
    lysa fatigue "Je sens que cette histoire va durer trente jours."
    think "La femme qui parlait de sa grand-mère ferme les yeux une seconde. C'est peut-être sa façon de compter jusqu'à dix."

    elen desaccord "Mais attendre, c'est risqué aussi, nooon ?"
    elen desaccord "Et si on reste là sans rien faire, ça va pas nous aider non plus !"

    sael "Donc il faut choisir. Soit on tente d'ouvrir la porte."
    sael "Soit on attend."

    think "Ryn attend une réponse. J'ai pas tellement envie de m'approcher de cette porte."

    hide screen day1_group_glance
    $ day1_group_release()
    jump _1_CHOICE

label _1_CHOICE_DEATH:
    hide screen day1_asphyxia_overlay
    $ _day1_return_count = getattr(persistent, "succes_day1_asphyxia_deaths", 0)
    if _day1_return_count >= 3:
        play sound "audio/sfx_glitch.mp3"
        scene bg_conclave at adaptive_fullscreen with signal_stutter
    elif _day1_return_count == 2:
        play sound "audio/sfx_static.mp3"
        scene bg_conclave at adaptive_fullscreen with glitch_diss
    else:
        scene bg_conclave at adaptive_fullscreen with fade
    play music "music/bgm_calm_not_peace.mp3" fadein 1.8

    $ showGroup([
        ("lysa", "neutre", -0.11),
        ("noam", "inquiet", 0.01),
        ("ryn", "colere", 0.13),
        ("mara", "rire", 0.25),
        ("tomas", "reflechit", 0.37),
        ("elen", "surpris", 0.49),
        ("julian", "peur", 0.60),
        ("iris", "inquiet", 0.72),
        ("nyra", "triste", 0.84),
        ("kael", "calme", 0.96),
        ("elias", "neutre", 1.08),
        ("sael", "raison", 1.20),
    ])

    $ _day1_asphyxia_deaths = getattr(persistent, "succes_day1_asphyxia_deaths", 0)

    if _day1_asphyxia_deaths <= 1:
        "Je mets mes mains à mon cou, il est légèrement douloureux."
        think "Quel est ce sentiment ? Qu'est-ce que je faisais déjà ?"
        think "Ah oui, on hésitait sur la marche à suivre..."
    elif _day1_asphyxia_deaths == 2:
        "Je prends une grande inspiration sans trop savoir pourquoi."
        think "Qu'est ce qui m'arrive ?"
        think "Pourquoi j'ai un mauvais présentiment ?"
    else:
        "Je touche mon cou. J'ai l'impression qu'il me fait encore mal."
        think "Pourquoi j'ai cette sensation bizarre ?"
        think "J'ai vraiment l'impression d'avoir déjà vécu ça."

    jump _1_CHOICE

label _1_CHOICE:
    $ roadmap_unlock("choice_day1_door", set_current=False)

    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Tenter d'ouvrir la porte":{"label":"_1_CHOICE_DEATH"}}):
        "Que devrions-nous faire ?"

        "Tenter d'ouvrir la porte":
            noam determine "Raah, on ne peut pas rester là à rien faire !"
            ryn determine "Enfin quelqu'un qui parle normalement !"
            mara taquin "Normalement ? Tu viens de trouver ton premier ami."
            lysa blase "Ça commence fort."
            think "J'ai déjà envie de retirer ma proposition."
            think "Les caméras nous regardent, tout le monde nous regarde."

            ryn "Bon bouge de là !"
            play sound sfx_thud volume 0.85

            # aperçu discret du compteur avant la dernière tentative
            think "Il pose sa main sur le capteur. La porte ne s'ouvre pas."
            show screen day1_polish_readout(_("ACCÈS REFUSÉ"), _("Tentatives : 2/3"), True)
            play sound "audio/sfx_beep.mp3" volume 0.55
            pause 0.65
            hide screen day1_polish_readout

            ryn "Raah, moi aussi je peux pas !"
            ryn "Allez au suivant ! Qu'on termine ça au plus vite."

            noam raison "Bon, bah je vais tenter."
            "Je mets ma main sur la porte puis je vois comme une petite lumière verte qui scanne ma main."

            window hide
            $ _cinema_manual_speaker_focus = False
            $ _cinema_manual_override = True
            show screen day1_access_terminal("idle", 2)
            $ renpy.pause(0.22, hard=True)
            show screen day1_access_terminal("scan", 2)
            play sound "audio/sfx_beep.mp3"
            $ renpy.pause(0.75, hard=True)
            show screen day1_access_terminal("denied", 3)
            play sound "audio/sfx_beep.mp3"
            $ renpy.pause(0.80, hard=True)
            show screen day1_access_terminal("exit", 3)
            $ renpy.pause(0.20, hard=True)
            hide screen day1_access_terminal
            $ day1_group_release()
            window auto

            think "Noam, Permission denied."
            noam triste "Fait chier, ça marche pas..."

            play sound sfx_clim volume 0.85
            think "Je regarde plus en détail l'écran pour voir s'il y a d'autres indications."
            noam surpris "Hein, c'est quoi ça ?"
            think "Sur l'écran il est affiché en petit dans le coin supérieur droit : 3/3"

            "Je me retourne face aux autres."

            noam hesitation "Y'a un chiffre bizarre à côté aussi, il y a écrit 3."

            kael surpris "Hein ? T'en es sûr ?"
            kael doute "Ça ne pourrait pas être..."
            kael peur "Noam, éloigne-toi de la porte !"
            $ day1_group_reaction(kael="peur", iris="peur", mara="neutre", ryn="surpris")
            pause 0.25

            noam peur "Quoi qu'est-ce qu'il y a ?!"

            # La mort est annoncee par le son et une perte graduelle de perception.
            stop music fadeout 0.7
            $ _cinema_manual_speaker_focus = False
            $ _cinema_manual_override = True
            $ cam_reset(t=0.0)
            camera master at day1_asphyxia_camera
            play day1_pulse "audio/sfx_heartbeat.mp3" loop
            show screen day1_asphyxia_overlay
            "Ma tête commence soudainement à tourner. Quelque chose ne va pas."

            "Quel est ce bruit ?"
            think "Pourquoi je vois tout flou ?"
            play sound "audio/sfx_tinnitus.wav"
            pause 0.35
            camera master
            scene cg007 at adaptive_fullscreen, day1_asphyxia_cg with Dissolve(0.28)
            $ unlock_gallery_image("cg007")
            $ _day1_asphyxia_deaths = register_day1_asphyxia_death()

            if _day1_asphyxia_deaths <= 1:
                think "Ma gorge me brûle..."
                think "Pourquoi j'ai... j'..."
            elif _day1_asphyxia_deaths == 2:
                think "Ma gorge me brûle encore. Exactement comme avant."
                think "Merde, pas encore... Pourquoi je connais cette sensation ?"
            else:
                think "Ma gorge reconnaît la brûlure."
                think "Non... Je sais ce qui va arriver."

            think "Put...a..."

            stop day1_pulse fadeout 0.25
            stop sound fadeout 0.25
            hide screen day1_asphyxia_overlay
            camera master
            $ _cinema_manual_speaker_focus = False
            $ _cinema_manual_override = False
            $ cam_reset(t=0.0)
            scene black with suffocation_cut
            pause 0.35

            jump _1_CHOICE_FATAL_END

        "Rester assis et écouter":
            think "Je retourne m'asseoir."

    $ roadmap_complete("choice_day1_door")

    $ showGroup([
        ("lysa", "neutre", -0.11),
        ("noam", "inquiet", 0.01),
        ("ryn", "colere", 0.13),
        ("mara", "rire", 0.25),
        ("tomas", "reflechit", 0.37),
        ("elen", "surpris", 0.49),
        ("julian", "peur", 0.60),
        ("iris", "inquiet", 0.72),
        ("nyra", "triste", 0.84),
        ("kael", "calme", 0.96),
        ("elias", "neutre", 1.08),
        ("sael", "raison", 1.20),
    ])

    noam doute "On ne sait pas ce qu'on doit faire, il vaut mieux attendre les consignes."
    $ kd_queue_character_motion("ryn", "anger")
    ryn colere "Attendre ?! Tu plaisantes ?"
    lysa blase "Pour une fois que quelqu'un suggère de ne pas foncer tête baissée..."
    mara taquin "Je prends les paris. Dix minutes avant qu'il essaie quand même."
    sael raison "On observe, et on évite d'aggraver la situation."

    julian taquin "Toujours à calmer le jeu, hein ? Tu veux qu'on te nomme président de la salle ?"
    noam taquin "Je te laisse volontiers le poste."
    julian sourire "Je n'ai jamais dit que ça m'intéressait."
    mara taquin "Alors pourquoi tu souris comme ça ?"
    julian neutre "Je ne souris pas."

    think "Jour un, et on en est déjà là, à se chamailler pour rien."

    noam "Profitons-en pour observer cette salle en détail, on en apprendra peut-être un peu plus."

    kael sourire "Ouais, t'as sans doute raison."

    pause 0.4

    $ hideGroup()
    jump _1_PNC_CONCLAVE

# =============================================================================
# 3m — Total : ~24m30
# =============================================================================

screen day1_conclave_pnc():
    modal True
    zorder 200

    $ conclave_scene = room_scene_current_number("conclave")

    add Solid("#000")
    use room_scene_background("conclave")
    use room_scene_interactions("conclave", {
        "conclave1_porte": "_1_PNC_CONCLAVE_PORTE",
        "conclave2_ecran": "_1_PNC_CONCLAVE_FINISH",
        "conclave3_porte_debaras": "_1_PNC_CONCLAVE_DEBARAS",
    })

    frame:
        xalign 0.98
        yalign 0.03
        background Solid("#101c29dd")
        padding (14, 8)
        text (_("Rencontres : %d / 11") % len(day1_presentations_seen)) size 23 color "#d9edf5"

    if conclave_scene == 1:
        imagebutton:
            idle Transform(character_image("lysa", "neutre"), zoom=1.00)
            hover Transform(character_image("lysa", "reflexion"), zoom=1.00)
            focus_mask True
            xalign 0.18
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "lysa")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_LYSA")

        imagebutton:
            idle Transform(character_image("ryn", "colere"), zoom=1.00)
            hover Transform(character_image("ryn", "reflechit"), zoom=1.00)
            focus_mask True
            xalign 0.39
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "ryn")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_RYN")

        imagebutton:
            idle Transform(character_image("mara", "taquin"), zoom=1.00)
            hover Transform(character_image("mara", "rire"), zoom=1.00)
            focus_mask True
            xalign 0.61
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "mara")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_MARA")

        imagebutton:
            idle Transform(character_image("elias", "neutre"), zoom=1.00)
            hover Transform(character_image("elias", "inquiet"), zoom=1.00)
            focus_mask True
            xalign 0.82
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "elias")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_ELIAS")

    elif conclave_scene == 2:
        imagebutton:
            idle Transform(character_image("kael", "calme"), zoom=1.00)
            hover Transform(character_image("kael", "reflechit"), zoom=1.00)
            focus_mask True
            xalign 0.28
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "kael")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_KAEL")

        imagebutton:
            idle Transform(character_image("tomas", "neutre"), zoom=1.00)
            hover Transform(character_image("tomas", "reflechit"), zoom=1.00)
            focus_mask True
            xalign 0.50
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "tomas")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_TOMAS")

        imagebutton:
            idle Transform(character_image("iris", "neutre"), zoom=1.00)
            hover Transform(character_image("iris", "blase"), zoom=1.00)
            focus_mask True
            xalign 0.72
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "iris")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_IRIS")

    elif conclave_scene == 3:
        imagebutton:
            idle Transform(character_image("elen", "neutre"), zoom=1.00)
            hover Transform(character_image("elen", "inquiet"), zoom=1.00)
            focus_mask True
            xalign 0.18
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "elen")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_ELEN")

        imagebutton:
            idle Transform(character_image("nyra", "neutre"), zoom=1.00)
            hover Transform(character_image("nyra", "reflexion"), zoom=1.00)
            focus_mask True
            xalign 0.39
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "nyra")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_NYRA")

        imagebutton:
            idle Transform(character_image("julian", "neutre"), zoom=1.00)
            hover Transform(character_image("julian", "reflexion"), zoom=1.00)
            focus_mask True
            xalign 0.61
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "julian")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_JULIAN")

        imagebutton:
            idle Transform(character_image("sael", "neutre"), zoom=1.00)
            hover Transform(character_image("sael", "raison"), zoom=1.00)
            focus_mask True
            xalign 0.82
            yalign 1.00
            hovered SetVariable("day1_polish_pnc_hover", "sael")
            unhovered SetVariable("day1_polish_pnc_hover", None)
            action Jump("_1_PNC_CONCLAVE_SAEL")

    if day1_polish_pnc_hover:
        $ day1_hover_seen = day1_polish_pnc_hover in day1_presentations_seen
        frame:
            xalign 0.5
            yalign 0.04
            background Solid("#101c29dd")
            padding (14, 8)
            text (_("Déjà rencontré") if day1_hover_seen else _("Conversation disponible")) size 22 color ("#a9d8bd" if day1_hover_seen else "#a5eaff")



label _1_PNC_CONCLAVE:
    $ pnc_room = "day1_conclave"
    $ day1_polish_pnc_hover = None
    $ room_scene_indices["conclave"] = room_scene_current_number("conclave") or 1
    $ cam_reset(t=0.0)  # Point & click : aucun zoom cinéma sur les zones cliquables.
    call screen day1_conclave_pnc()
    jump _1_PNC_CONCLAVE


# Retour discret vers l'exploration après une interaction optionnelle.
# La scène du point & click est rétablie avant le fondu pour éviter
# le changement brusque entre les portraits du dialogue et les hotspots.
label _1_PNC_CONCLAVE_SOFT_RETURN:
    $ hideGroup()
    $ _day1_pnc_scene = room_scene_current_number("conclave") or 1
    if _day1_pnc_scene == 1:
        scene conclave1 at adaptive_fullscreen with Dissolve(0.18)
    elif _day1_pnc_scene == 2:
        scene conclave2 at adaptive_fullscreen with Dissolve(0.18)
    else:
        scene conclave3 at adaptive_fullscreen with Dissolve(0.18)
    jump _1_PNC_CONCLAVE


label _1_PNC_CONCLAVE_PORTE:
    hide screen day1_conclave_pnc
    "La porte reste fermée."
    think "Sortir d'ici n'est visiblement pas une option."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_DEBARAS:
    hide screen day1_conclave_pnc
    "Je pose la main près du capteur."
    "Un bip sec répond aussitôt."
    think "Permission denied."
    think "Cette porte aussi est fermée..."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_FINISH:
    hide screen day1_conclave_pnc

    scene conclave2 at adaptive_fullscreen with fade
    "L'écran central du Conclave s'allume faiblement."
    think "On dirait que le système attendait qu'on l'observe."
    jump _1_KAMI_APPARITION


label _1_PNC_CONCLAVE_LYSA:
    if "lysa" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("lysa", "neutre", 0.6)])
        lysa "On en reparlera quand on sera sortis d'ici."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("lysa") if "lysa" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene bg_conclave at adaptive_fullscreen with Dissolve(0.18)

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("lysa", "blase", 0.6),
    ])

    lysa blase "Surtout ne touche à rien sans prévenir."
    lysa colere "Ici, une erreur stupide pourrait tous nous tuer."
    noam "Comment tu le sens ?"
    lysa blase "J'ai vu ta tête quand tu t'es réveillé. Reste près de moi, au moins le temps qu'on comprenne ce qui se passe."
    noam sourire "T'inquiète, je vais pas me rendormir."
    lysa blase "C'est pas exactement ça qui m'inquiète."
    hide lysa
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_RYN:
    if "ryn" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("ryn", "neutre", 0.6)])
        ryn "J'attends toujours qu'on m'explique ce bordel."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("ryn") if "ryn" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene bg_conclave at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("ryn", "colere", 0.6),
    ])

    ryn colere2 "Cette porte me saoule."
    ryn colere "Et puis qu'est-ce qu'on fout là d'abord !"
    $ kd_queue_character_motion("noam", "surprise")
    noam surpris "Attends... Tu ne sais toujours pas pourquoi tu es là ?" 
    ryn "Et d'abord, c'était quoi votre soi-disant annonce de tout à l'heure ?!"
    ryn colere "Réponds-moi ! J'y pige que dalle !"
    noam panique "Mais tu as bien été sélectionné ?"
    ryn surpris "Hein ? Sélectionné ? Mais de..."
    noam surpris "Attends tu n'as vraiment pas entendu l'annonce ?!"
    noam panne "Mais l'annonce est passée partout ! Sur tous les écrans ! Comment tu as pu la rater ?"
    ryn "Hein ? Moi j'étais près de la frontière quand on m'a attaqué..."
    noam colere "On t'a attaqué ?!"
    ryn colere "Ouais, ces connards m'ont foutu une sorte de serviette sur le nez et je me suis réveillé ici."
    ryn triste "Alors j'aimerais comprendre ce qu'il se passe ici !"
    noam reflechit "Tu n'as vraiment entendu aucune annonce avant d'arriver ?"
    ryn colere "Tu crois que je ferais semblant pour avoir une conversation passionnante avec toi ?!"
    noam inquiet "Non, je..."
    ryn triste "Je sais juste qu'on m'a sauté dessus. Et maintenant je suis là."
    think "Il a baissé la voix sur les derniers mots. Pour une fois, je ne sais pas quoi répondre."
    noam reflechit "C'est assez dur à expliquer, même nous on ne sait pas grand-chose, Kami va sans doute nous en dire plus..."
    ryn colere "Donc on doit encore attendre après elle... Génial..."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_MARA:
    if "mara" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("mara", "neutre", 0.6)])
        mara "T'as déjà fait le tour ou tu t'ennuies ?"
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("mara") if "mara" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene bg_conclave at adaptive_fullscreen with Dissolve(0.18)

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("mara", "taquin", 0.6),
    ])

    mara taquin "Alors Monsieur je décide pour tout le monde, tu as trouvé une piste ?"
    noam reflechit "J'essaie déjà de comprendre où on est."
    mara taquin "Mauvaise nouvelle : on est enfermés. Bonne nouvelle : tu as trouvé une porte. Quel enquêteur !"
    mara jaloux "Trente jours avec vous... Je sais pas si je dois rire ou demander une autre cellule."
    $ kd_queue_character_motion("mara", "laugh")
    mara rire "On devrait pouvoir bien s'amuser !"
    mara taquin "Ou plus, si affinité ?"
    noam peur "Hein ?!"
    mara rire_profond "Ah ah ! Je t'ai mis mal à l'aise, hein ?"
    noam inquiet "Tu trouves ça amusant ?"
    mara sourire "Bien sûr. C'est soit ça, soit pleurer."
    noam reflexion "Et tu choisis toujours la première option ?"
    mara taquin "T'as envie de vérifier ?"
    think "Je vais éviter. Pour l'instant."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_ELIAS:
    if "elias" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("elias", "neutre", 0.6)])
        elias "J'écoute encore cette ventilation."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("elias") if "elias" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene bg_conclave at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("elias", "taquin", 0.6),
    ])

    elias reflechit "La ventilation a changé depuis tout à l'heure."
    elias ecoute "C'est léger, mais c'est certain, c'est plus la même depuis qu'on s'est réveillé."
    noam surpris "Hein ? Comment tu sais ça ?"
    elias neutre "À force de bosser au milieu des machines, je reconnais quand un truc tourne pas rond. Là, ça fait un genre de... Vrrrr..."
    elias reflechit "Non, attends... Brrrrr... Enfin bref, c'est pas le même bruit !"
    noam reflechit "Maintenant que tu le dis... oui. Le ronronnement est plus aigu."
    $ kd_queue_character_motion("elias", "surprise")
    elias surpris "Ah, tu l'as remarqué toi aussi ?"
    noam sourire "On m'a souvent dit que j'avais une très bonne ouïe."
    elias ecoute "Intéressant à savoir !"
    noam sourire "C'est censé être un compliment ?"
    elias gene "Oh, oui ! Enfin... je crois."
    noam reflexion "Tu préfères les machines aux gens, c'est ça ?"
    elias reflechit "Les machines, au moins, elles font le même bruit quand elles ont un problème."
    think "Je me demande si je dois me sentir visé."
    elias fatigue "Bon... un café ferait pas de mal, là."
    noam surpris "Un café ? Maintenant ?"
    elias "Bah ouais. On a passé la matinée à se demander où on était. Moi, j'ai toujours pas pris mon petit-déj."
    noam sourire "Tu me diras si tu trouves la machine."
    elias sourire "Compte sur moi !"
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_KAEL:
    if "kael" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("kael", "neutre", 0.6)])
        kael "Toujours rien de neuf sur les permissions."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("kael") if "kael" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave2 at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("kael", "taquin", 0.6),
    ])

    kael reflechit "Si les portes sont bloquées par des permissions, ça veut dire que c'est le même système que sur Orbite."
    noam surpris "Hein ? qu'est-ce que tu racontes ? Tu viens d'Orbite ?"
    kael doute "Sur Orbite, on évite de laisser le premier venu toucher aux commandes. Tu imagines le carnage ?"
    kael mefiant "Donc on a des systèmes de vérifications des autorisations par empreinte. Et ça ressemble à ce qui est installé sur les portes."
    noam panique "Donc on ne pourra jamais passer par ces portes ?"
    kael raison "C'est pas ce que j'ai dit, il suffit qu'on nous donne l'accès et on pourra y accéder."
    noam reflechit "Et ça, ça te rassure ?"
    kael calme "Pas particulièrement. Je constate juste que la porte n'est pas cassée."
    noam inquiet "Tu as une drôle de façon de voir le positif."
    kael sourire "Déformation professionnelle. Pour l'instant, elle fonctionne parfaitement contre nous."
    noam neutre "J'espère..."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_TOMAS:
    if "tomas" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("tomas", "neutre", 0.6)])
        tomas "Je surveille l'écran, au cas où."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("tomas") if "tomas" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave2 at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("tomas", "reflechit", 0.6),
    ])

    tomas reflechit "L'écran central... Il n'est pas éteint."
    noam surpris "Hein, mais il est tout noir ?"
    tomas hesitation "O-Ouais c'est vrai mais je suis quasiment sûr qu'il n'est pas éteint."
    tomas determine "Enfin, je veux dire, regarde..."
    "Il pointe du doigt des côtés de l'écran."
    tomas hesitation "Déjà il n'y a aucun bouton pour l'allumer ou l'éteindre."
    tomas reflechit "Habituellement sur les modèles RX-453, ce modèle de télévision on a des boutons pour pouvoir..."
    $ kd_queue_character_motion("noam", "shock")
    noam peur "Attends quoi ? Tu connais le modèle de la télévision par cœur ?!"
    noam taquin "T'es une sorte de geek ou quelque chose du genre ?"
    tomas gene "Hein ? Moi ? Ah... Non pas vraiment..."
    tomas gene "C'est juste mon travail de savoir ce genre de choses..."
    tomas determine "Enfin... sur ce modèle, il devrait y avoir des boutons. Ici, rien. Pas de télécommande non plus."
    noam surpris "Et c'est censé vouloir dire quoi ?"
    tomas raison "Qu'on ne peut pas éteindre cet écran. Il est en veille et peut se rallumer à tout moment."
    noam reflechit "Tu pouvais pas commencer par là ?"
    tomas gene "Ah... oui. J'aurais pu."
    noam sourire "Je plaisante."
    tomas hesitation "Non, mais tu as raison, c'est plus clair..."
    think "J'ai réussi à le faire s'excuser de connaître la réponse. Bravo, Noam."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_IRIS:
    if "iris" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("iris", "neutre", 0.6)])
        iris "Ça va, ta tête ?"
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("iris") if "iris" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave2 at adaptive_fullscreen with fade

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("iris", "triste", 0.6),
    ])

    iris desaccord "Ce qui me rend dingue, c'est que tout le monde essaie d'avoir l'air calme."
    iris triste "On est enfermés. Évidemment que tout le monde panique."
    noam taquin "Pourquoi ? Tu paniques ?"
    iris taquin "Moi ? Non. Et puis quoi encore ?! Je dis juste que vous pouvez montrer que vous êtes paniqués !"
    iris blase "Pas besoin de faire les hypocrites à jouer les durs."
    iris desaccord "Ce n'est pas ça qui ouvrira ces portes de toute façon."
    noam neutre "Tu as peut-être raison."
    iris taquin "Peut-être ? Je vois que tu t'es bien réveillé, finalement."
    noam sourire "C'était un compliment."
    iris blase "C'est bien ce que je craignais."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_ELEN:
    if "elen" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("elen", "neutre", 0.6)])
        elen "Toujours pas trouvé les toilettes..."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("elen") if "elen" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave3 at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("elen", "joie", 0.6),
    ])

    elen surpris "Tu crois qu'ils ont prévu des pauses dans leur truc ?"
    noam neutre "Des pauses ?"
    elen triste "Bah oui. Moi, je ne veux pas travailler tout le teeeemps !"
    $ kd_queue_character_motion("elen", "nervous")
    elen peur "Et j'ai besoin de trouver urgemment des toilettes..."
    noam triste "À mon avis, Kami a oublié l'option service client."
    elen joie "J'espère au moins qu'il y aura des trucs bons à manger !"
    noam taquin "Tu nous passes d'une urgence à l'autre."
    elen joie "Ben oui ! D'abord les toilettes, après on mange !"
    noam sourire "Tu as déjà prévu tout ton programme."
    elen peur "Ah non ! Il manque le goûter !"
    hide elen
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_NYRA:
    if "nyra" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("nyra", "neutre", 0.6)])
        nyra "Je continue de vérifier la salle."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("nyra") if "nyra" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave3 at adaptive_fullscreen with fade
    
    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("nyra", "reflexion", 0.6),
    ])

    nyra reflexion "J'ai laissé les autres essayer les portes. Je voulais voir cette salle."
    nyra hesitation "Regarde la table. Il y a douze places."
    noam "Tu as une idée ?"
    nyra sourire "Kami nous a parlé de votes. À mon avis, c'est ici qu'on va devoir se mettre d'accord."
    nyra raison "Regarde de ton côté. S'il y a des instructions, appelle-moi."
    noam reflexion "Tu distribues toujours le boulot comme ça ?"
    nyra neutre "On est douze. Si chacun vérifie un coin, on aura fini plus vite. Après, tu fais ce que tu veux."
    noam inquiet "Ouais, mais je comptais quand même faire le tour à mon rythme."
    nyra neutre "D'accord. Je vais regarder les sièges, alors."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_JULIAN:
    if "julian" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("julian", "neutre", 0.6)])
        julian "Alors, tu as trouvé quelque chose ?"
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("julian") if "julian" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave3 at adaptive_fullscreen with fade

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("julian", "reflexion", 0.6),
    ])

    julian reflexion "Au moins, ils ont pas lésiné sur la salle."
    julian joie "Regarde : les sièges, l'écran, les caméras... C'est fait pour être filmé."
    noam "Tu crois que quelqu'un regarde ?"
    julian determine "Franchement, qui voudrait rater ça ?"
    julian decontracte "On va peut-être changer les lois de Kami ! Tu te rends compte de ce que ça représente ?"
    julian joie "Tout le monde regardera ! Évidemment !"
    noam taquin "Tu as déjà préparé ton meilleur profil ?"
    julian sourire "Ce n'est pas une mauvaise idée de soigner sa présentation."
    noam reflexion "On est peut-être prisonniers."
    julian decontracte "Et alors ? Tu préfères être filmé en train de faire la tête ?"
    jump _1_PNC_CONCLAVE_SOFT_RETURN


label _1_PNC_CONCLAVE_SAEL:
    if "sael" in day1_presentations_seen:
        hide screen day1_conclave_pnc
        $ showGroup([("noam", "reflexion", 0.3), ("sael", "neutre", 0.6)])
        sael "On attend encore un peu."
        jump _1_PNC_CONCLAVE_SOFT_RETURN
    $ day1_presentations_seen.append("sael") if "sael" not in day1_presentations_seen else None
    if len(day1_presentations_seen) == 11:
        $ unlock_succes("succes005")
    hide screen day1_conclave_pnc
    scene conclave3 at adaptive_fullscreen with fade

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("sael", "reflexion", 0.6),
    ])

    sael determine "Ma grand-mère disait toujours qu'il fallait se méfier quand tout était trop calme."
    noam surpris "Elle disait ça souvent ?"
    sael taquin "Seulement quand quelqu'un écoutait derrière les murs."
    noam triste "J'imagine qu'on peut dire avec Kami qu'il y a toujours quelqu'un qui écoute derrière les murs."
    sael triste "Elle avait souvent raison, ma grand-mère."
    noam reflexion "Tu as appris toutes tes leçons comme ça ?"
    sael raison "Non. Certaines, j'ai dû les apprendre toute seule."
    noam inquiet "Des leçons difficiles ?"
    sael neutre "Celles qu'on retient le mieux."
    jump _1_PNC_CONCLAVE_SOFT_RETURN


# J1 broadcast takeover: native ATL, no external animation runtime.
transform day1_kami_dark:
    alpha 0.0
    ease 0.35 alpha 0.92
    pause 0.75
    ease 0.75 alpha 0.0

transform day1_kami_signal:
    alpha 0.0
    xzoom 0.02
    easeout 0.35 alpha 1.0 xzoom 1.0
    pause 0.65
    ease 0.30 alpha 0.0

transform day1_kami_title:
    alpha 0.0
    yoffset 18
    pause 0.35
    easeout 0.25 alpha 1.0 yoffset 0
    pause 0.45
    ease 0.25 alpha 0.0

screen day1_kami_takeover():
    zorder 990
    add Solid("#070b14") at day1_kami_dark
    add Solid("#79cbdc") at day1_kami_signal:
        xalign 0.5
        yalign 0.42
        xsize int(config.screen_width * 0.76)
        ysize 3
    vbox at day1_kami_title:
        align (0.5, 0.5)
        spacing 12
        text "KAMI" size 94 color "#e4f7ff" xalign 0.5
        text "SYSTEM OVERRIDE // LIVE" size 24 color "#79cbdc" xalign 0.5

transform day1_kami_rule_in:
    alpha 0.0
    xoffset 32
    easeout 0.30 alpha 1.0 xoffset 0

transform day1_kami_rule_cell(delay=0.0):
    alpha 0.0
    yoffset 8
    pause delay
    easeout 0.18 alpha 1.0 yoffset 0

screen day1_kami_pair(first, second):
    zorder 121
    hbox at day1_kami_rule_in:
        xalign 0.97
        yalign 0.48
        spacing 10
        for tag, expression in (first, second):
            frame:
                padding (3, 3)
                background Solid(kd_char_color(tag))
                add kd_face(tag, expression, 160)
    timer 1.30 action Hide("day1_kami_pair")

# The graphics are projected directly on the original CRT glass.
# A single opaque broadcast background, no secondary panel or tint rectangle.
transform day1_protocol_title:
    alpha 0.0
    yoffset -32
    easeout 0.42 alpha 1.0 yoffset 0

transform day1_protocol_tick(delay=0.0):
    alpha 0.0
    yoffset 24
    pause delay
    easeout 0.24 alpha 1.0 yoffset 0

transform day1_protocol_mark(delay=0.0):
    alpha 0.0
    zoom 1.3
    pause delay
    easeout 0.22 alpha 1.0 zoom 0.92
    ease 0.16 zoom 1.0

transform day1_protocol_pulse:
    alpha 0.7
    ease 0.65 alpha 1.0
    ease 0.65 alpha 0.7
    repeat

transform day1_protocol_book_motion:
    alpha 0.0
    rotate -12
    xoffset -65
    easeout 0.55 alpha 1.0 rotate -5 xoffset 0
    ease 0.5 rotate 0
    block:
        ease 1.4 yoffset -8
        ease 1.4 yoffset 0
        repeat

transform day1_protocol_strike:
    xanchor 0.0
    xzoom 0.0
    pause 0.85
    easeout 0.32 xzoom 1.0

transform day1_protocol_stamp(delay=1.0):
    alpha 0.0
    zoom 1.4
    pause delay
    easeout 0.16 alpha 1.0 zoom 0.92
    ease 0.18 zoom 1.0

transform day1_protocol_signal:
    alpha 0.0
    linear 0.07 alpha 0.55
    linear 0.12 alpha 0.0

init python:
    def day1_protocol_count(st, at):
        # Real count-up, independent of dialogue typing speed.
        n = min(30, max(1, int(st / 1.35 * 30) + 1))
        return Text("%02d" % n, font="fonts/Rajdhani-SemiBold.ttf",
                    size=196, color="#a9f5ff",
                    outlines=[(7, "#071b31", 0, 0)]), (0.035 if n < 30 else None)

screen day1_kami_rule(kind):
    zorder -1
    modal False
    $ ink = "#071b31"
    $ cyan = "#58d7ef"
    $ pale = "#c0f6ff"
    $ red = "#ff6a80"
    add "images/background/kami_diffusion/bg_diffusion_fond.png" at adaptive_fullscreen
    fixed:
        xysize (1600, 700)
        xalign 0.5
        ypos 95
        if kind == "duration":
            text _("DURÉE DU CONCLAVE") at day1_protocol_title:
                xalign 0.5
                ypos 34
                font "fonts/Rajdhani-SemiBold.ttf"
                size 56
                color pale
                outlines [(4, ink, 0, 0)]
            add DynamicDisplayable(day1_protocol_count) xalign 0.5 ypos 96
            text _("JOURS") at day1_protocol_title:
                xalign 0.5
                ypos 313
                size 55
                color pale
                outlines [(4, ink, 0, 0)]
            hbox:
                xalign 0.5
                ypos 430
                spacing 12
                for i in range(30):
                    add Solid(cyan, xysize=(32, 60)) at day1_protocol_tick(i * 0.045)
            add Solid("#9eeeff", xysize=(1308, 3)) xalign 0.5 ypos 508
        elif kind == "calendar":
            text _("UN VOTE TOUS LES 3 JOURS") at day1_protocol_title:
                xalign 0.5
                ypos 42
                font "fonts/Rajdhani-SemiBold.ttf"
                size 64
                color pale
                outlines [(4, ink, 0, 0)]
            # Ten successive groups of three; the third day lights up after
            # the other two, rather than displaying an already filled table.
            grid 5 2:
                xpos 125
                ypos 180
                spacing 30
                for i in range(10):
                    fixed:
                        xysize (246, 148)
                        at day1_protocol_tick(i * 0.12)
                        for j in range(3):
                            add Solid("#10354c", xysize=(72, 80)) xpos (j * 84) ypos 8
                            text ("%02d" % (i * 3 + j + 1)) xpos (j * 84 + 12) ypos 25 size 35 color pale
                        add Solid("#36c6df", xysize=(72, 80)) xpos 168 ypos 8 at day1_protocol_mark(0.22)
                        text ("%02d" % (i * 3 + 3)) xpos 180 ypos 25 size 35 color ink at day1_protocol_mark(0.22)
                        add Solid(cyan, xysize=(240, 3)) ypos 110
            text _("10 SCRUTINS") at day1_protocol_stamp(1.55):
                xalign 0.5
                ypos 560
                size 52
                color pale
                outlines [(4, ink, 0, 0)]
        elif kind in ("abstain", "veto"):
            $ rejected = kind == "veto"
            text (_("UN SEUL CONTRE SUFFIT") if rejected else _("POUR / CONTRE / ABSTENTION")) at day1_protocol_title:
                xalign 0.5
                ypos 35
                font "fonts/Rajdhani-SemiBold.ttf"
                size 61
                color pale
                outlines [(4, ink, 0, 0)]
            hbox:
                xalign 0.5
                ypos 180
                spacing 12
                for i in range(12):
                    fixed:
                        xysize (112, 150)
                        at day1_protocol_tick(i * 0.065)
                        add "images/effects/kami_protocol_symbols.svg" xysize (112, 112)
                        if i == 11 and rejected:
                            add Transform("images/effects/kami_protocol_symbols.svg", matrixcolor=TintMatrix("#ff506a")) xysize (112, 112) at day1_protocol_mark(0.35)
                            text "X" at day1_protocol_mark(0.35):
                                xalign 0.5
                                ypos 22
                                size 65
                                color "#ffffff"
                                outlines [(4, ink, 0, 0)]
                        else:
                            text ("—" if i == 11 else "+") xalign 0.5 ypos 22 size 65 color "#ffffff" outlines [(4, ink, 0, 0)]
                        text ("%02d" % (i + 1)) xalign 0.5 ypos 115 size 24 color pale
            add Solid(red if rejected else cyan, xysize=(1320, 4)) xpos 140 ypos 350 at day1_protocol_strike
            text (_("REJETÉ") if rejected else _("ADOPTÉ")) at day1_protocol_stamp(1.20):
                xalign 0.5
                ypos 370
                font "fonts/Rajdhani-SemiBold.ttf"
                size 140
                color (red if rejected else pale)
                outlines [(7, ink, 0, 0)]
            text (_("11 POUR  /  1 CONTRE") if rejected else _("11 POUR  /  1 ABSTENTION")) at day1_protocol_stamp(1.45):
                xalign 0.5
                ypos 555
                size 40
                color pale
                outlines [(3, ink, 0, 0)]
        else:
            text _("LES DIX COMMANDEMENTS") at day1_protocol_title:
                xalign 0.5
                ypos 35
                size 66
                color pale
                outlines [(4, ink, 0, 0)]
            add "images/effects/kami_protocol_book.svg" at day1_protocol_book_motion:
                xpos 240
                ypos 155
                xysize (360, 390)
            text _("APPLICATION LOCALE") xpos 690 ypos 240 size 46 color pale outlines [(3, ink, 0, 0)]
            add Solid(red, xysize=(690, 9)) xpos 690 ypos 305 at day1_protocol_strike
            text _("SUSPENDUE") at day1_protocol_stamp(1.20):
                xpos 680
                ypos 340
                size 102
                color red
                outlines [(6, ink, 0, 0)]
    add _kami_screen_fx()
    add Solid("#65d9f5", xysize=(int(config.screen_width * 0.91), 5)) xpos int(config.screen_width * 0.045) ypos int(config.screen_height * 0.09) at day1_protocol_signal

# J1: Julian imagines himself on the public broadcast.
transform day1_rec_in:
    alpha 0.0
    easeout 0.22 alpha 1.0

transform day1_rec_dot:
    alpha 1.0
    pause 0.75
    alpha 0.25
    pause 0.25
    repeat

transform day1_lysa_interrupt:
    alpha 0.0
    xoffset -80
    easeout 0.18 alpha 1.0 xoffset 0
    pause 0.60
    ease 0.22 alpha 0.0

screen day1_julian_rec():
    zorder 100
    fixed at day1_rec_in:
        add Solid("#070d1833")
        add Solid("#b7d2db") xpos 0.035 ypos 0.055 xsize 82 ysize 3
        add Solid("#b7d2db") xpos 0.035 ypos 0.055 xsize 3 ysize 56
        add Solid("#b7d2db") xalign 0.965 ypos 0.055 xsize 82 ysize 3
        add Solid("#b7d2db") xalign 0.965 ypos 0.055 xsize 3 ysize 56
        hbox:
            xpos 0.065
            ypos 0.075
            spacing 12
            add Solid("#eb5361") at day1_rec_dot:
                xysize (13, 13)
                yalign 0.5
            text "REC" size 27 color "#f0d5db"
        text "CONCLAVE // CAM" size 22 color "#b7d2db" xalign 0.93 ypos 0.075

screen day1_lysa_rec_interrupt():
    zorder 125
    frame at day1_lysa_interrupt:
        xpos 0.035
        yalign 0.34
        padding (4, 4)
        background Solid("#ff8a3d")
        add kd_face("lysa", "colere", 270)
    timer 1.05 action Hide("day1_lysa_rec_interrupt")

label _1_KAMI_APPARITION:

    $ showGroup([
        ("elias", "reflexion"),
        ("noam", "reflexion"),
        ("iris", "blase"),
    ])

    elias surpris "Ah. C'est parti !"

    iris peur "Hein quoi ?!"

    elias taquin "La télévision va s'allumer."

    play sound sfx_gresillement
    $ _cinema_manual_speaker_focus = False
    $ _cinema_manual_override = True
    $ cam_move(0.5, 0.20, 1.25, 0.55)
    window hide
    show screen day1_kami_takeover
    pause 1.05
    $ cam_reset(t=0.0)
    $ _cinema_manual_speaker_focus = False
    $ _cinema_manual_override = False
    play music "music/bgm_system_override.mp3" fadein 0.4
    scene bg_diffusion_amour at adaptive_fullscreen
    $ bc_off()
    show screen kami_broadcast_ui
    pause 0.85
    hide screen day1_kami_takeover
    window auto

    kami "Ah… vous êtes tous réveillés. Parfait."
    kami "J'avais peur d'avoir surestimé votre capacité à survivre à une petite sieste forcée."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Les sièges étaient confortables, j'espère."
    kami "J'ai hésité avec des bancs en métal."
    kami "Et puis je me suis dit que vous préféreriez commencer… doucement et confortablement."

    pause 0.4

    $ bc_show("noam", "reflexion", px=-80, py=-45, pz=0.85)
    noam reflexion "Pourquoi nous ?"
    $ bc_hide()


    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    kami "Oh."
    kami "Excellente question."

    kami "Parce que vous êtes douze."
    $ bc_show("elen", "surpris", px=-80, py=-45, pz=0.85)
    elen surpris "On a été choisis pour une histoire de chiffres ?!"
    $ bc_hide()
    kami "Tu préférais une histoire de taille ?"
    $ bc_show("elen", "peur", px=-80, py=-45, pz=0.85)
    elen peur "Hein ?!"
    $ bc_hide()
    kami "Rassure-toi. Il n'y a pas de toise à l'entrée. Enfin... plus maintenant."
    kami "Et que douze, c'est un chiffre pratique."
    kami "Assez pour créer des alliances."
    kami "Pas assez pour se cacher dans la foule."
    $ bc_show("julian", "reflexion", px=-80, py=-45, pz=0.85)
    julian reflexion "Et qu'est-ce qu'on est censés représenter, exactement ?"
    $ bc_hide()
    kami "Une excellente transition ! Je vois que certains ont déjà envie d'avoir la parole."
    $ bc_show("mara", "taquin", px=-80, py=-45, pz=0.85)
    show screen day1_kami_pair(("mara", "taquin"), ("julian", "neutre"))
    mara taquin "Il attend ça depuis qu'il a ouvert les yeux."
    $ bc_hide()
    $ bc_show("julian", "neutre", px=-80, py=-45, pz=0.85)
    julian neutre "Je pose une question."
    $ bc_hide()
    hide screen day1_kami_pair
    kami "Et moi, je savoure ce moment."

    pause 0.3

    $ bc_show("ryn", "reflechit", px=-80, py=-45, pz=0.85)
    ryn reflechit "Un test de quoi ?"
    $ bc_hide()
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "Qu'est-ce qu'on fout ici ?"
    $ bc_hide()


    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Du calme, mon grand. C'est vrai que tu n'es pas au courant de tout..."
    kami "Vous êtes mon petit échantillon de l'humanité. Douze spécimens, et pas un seul mode d'emploi."
    kami "Je vais confronter vos rêves à la réalité. Vos belles convictions à vos petites habitudes. Ça promet."

    show bg_diffusion_colere as bg_diffusion_amour at adaptive_fullscreen

    kami "Mais aussi votre capacité à obéir…"
    kami "Et surtout à appeler votre obéissance le bien commun. J'adore quand vous faites ça."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Croyez-moi. Ça ne sera pas si évident."

    show bg_diffusion_fier as bg_diffusion_amour at adaptive_fullscreen

    kami "Alors je vous le dis : bienvenue au Conclave."
    $ bc_show("elen", "joie", px=-80, py=-45, pz=0.85)
    elen joie "On peut applaudir ?"
    $ bc_hide()
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    show screen day1_kami_pair(("ryn", "colere"), ("elen", "peur"))
    ryn colere "TU VAS VRAIMENT APPLAUDIR ?!"
    call kd_vn_reaction("ryn", "colere", "#ff9c55")
    $ bc_hide()
    $ bc_show("elen", "peur", px=-80, py=-45, pz=0.85)
    elen peur "Mais non ! Je demandais !"
    hide screen day1_kami_pair
    $ bc_hide()
    kami "Oh, faites comme chez vous. Il n'y aura pas de deuxième cérémonie d'accueil."
    $ bc_show("mara", "rire", px=-80, py=-45, pz=0.85)
    mara rire "Dommage. J'avais préparé mon discours."
    $ bc_hide()

    pause 0.5

    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    show screen day1_kami_rule("duration")
    pause 0.35
    kami "Le Conclave durera trente jours."
    kami "Et pendant ces trente jours, vous ne retournerez pas chez vous."
    hide screen day1_kami_rule
    $ bc_show("noam", "inquiet", px=-80, py=-45, pz=0.85)
    noam inquiet "Trente jours ? Tu ne nous as pas demandé notre avis !"
    $ bc_hide()
    kami "C'est vrai. J'ai oublié le formulaire de satisfaction."
    $ bc_show("lysa", "colere", px=-80, py=-45, pz=0.85)
    lysa colere "Tu nous retiens prisonniers."
    $ bc_hide()
    kami "Prisonniers ? Quelle vilaine façon de parler d'un séjour tous frais payés !"
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "Ouvre les portes et viens dire ça en face !"
    $ bc_hide()
    kami "Tu me reproches déjà de ne pas être présente physiquement ? C'est touchant."

    show bg_diffusion_triste as bg_diffusion_amour at adaptive_fullscreen

    kami "Trente jours pendant lesquels vous allez décider."
    kami "Pas pour vous mais pour tous les autres."

    pause 0.4

    $ bc_show("elen", "desaccord", px=-80, py=-45, pz=0.85)
    elen desaccord "Décider de quoi exactement ?"
    $ bc_hide()
    $ bc_show("elen", "desaccord", px=-80, py=-45, pz=0.85)
    elen desaccord "Attends, explique-moi, je suis larguée là."
    $ bc_hide()


    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    kami "Des règles."
    kami "Celles qui encadrent ce monde."
    kami "Celles que vous respectez déjà, chaque jour."
    kami "Le bien et le mal, en somme."

    pause 0.4

    kami "Aujourd'hui, au cours de cette première journée…"
    kami "Chacun de vous proposera une modification, un Amendement. Un seul."
    kami "Sur le commandement ou la règle de votre choix."
    $ bc_show("kael", "reflexion", px=-80, py=-45, pz=0.85)
    kael reflexion "On écrit ça comment ? Un texte complet ? Une proposition ?"
    $ bc_hide()
    kami "Un amendement. C'est un mot très pratique : tout le monde a l'impression de savoir ce qu'il signifie."
    $ bc_show("julian", "sourire", px=-80, py=-45, pz=0.85)
    julian sourire "Au moins, on pourrait en discuter entre nous."
    $ bc_hide()
    $ bc_show("nyra", "neutre", px=-80, py=-45, pz=0.85)
    nyra neutre "Et comment tu vérifies ce qu'on te raconte ? Quelqu'un peut très bien te dire ce que tu veux entendre."
    $ bc_hide()
    $ bc_show("julian", "reflexion", px=-80, py=-45, pz=0.85)
    julian reflexion "Je pense qu'on peut essayer."
    $ bc_hide()
    $ bc_show("mara", "taquin", px=-80, py=-45, pz=0.85)
    mara taquin "Ça ferait déjà un premier amendement : interdire au beau parleur de faire des discours."
    $ bc_hide()
    $ bc_show("julian", "colere", px=-80, py=-45, pz=0.85)
    julian colere "Tu peux arrêter deux minutes ?!"
    $ bc_hide()
    kami "Oh non. Continuez. Je prends un plaisir considérable à vous écouter."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Renforcez une règle. Affaiblissez-la. Tordez-la. Supprimez-la. Je veux voir jusqu'où va votre imagination."

    show bg_diffusion_fier as bg_diffusion_amour at adaptive_fullscreen

    kami "Vous êtes libres de proposer ce que vous voulez."
    kami "Et personne ne saura jamais qui a proposé quoi, le dépot sera entièrement anonyme !"
    kami "Vous pouvez penser à tous les autres. Ou seulement à vous. Je vous laisse deviner ce que je préfère observer."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Je vous laisse être créatifs."
    kami "Après tout… C'est sans doute ce que vous faites de mieux."

    pause 0.5

    $ bc_show("tomas", "raison", px=-80, py=-45, pz=0.85)
    tomas raison "Et ensuite ?"
    $ bc_hide()


    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    show screen day1_kami_rule("calendar")
    pause 0.35
    kami "Ensuite ? Vous voterez. Il y aura un vote tous les trois jours."
    hide screen day1_kami_rule
    kami "Je vous offre la possibilité de changer les règles de mon monde. Mais, ça ne sera pas si simple."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    show screen day1_kami_rule("abstain")
    pause 0.35
    kami "Pour chaque amendement, vous pourrez voter pour, voter contre ou vous abstenir."
    kami "Vous ne votez pas ? Je compte une abstention. Voyez comme je vous facilite la vie."
    hide screen day1_kami_rule

    pause 0.3

    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    kami "Mais attention !"
    kami "Pour qu'un amendement soit adopté… Il ne faut aucun vote contre. Les abstentions ne bloquent rien."

    show bg_diffusion_colere as bg_diffusion_amour at adaptive_fullscreen
    show screen day1_kami_rule("veto")
    pause 0.35
    kami "Personne ne devra voter contre. Sinon, le vote est refusé."
    hide screen day1_kami_rule
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "Attends ! Un seul type peut bloquer tout le monde ?"
    $ bc_hide()
    kami "Exact ! Tu as compris plus vite que je ne l'espérais."
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "Et si un idiot vote contre juste pour nous faire chier ?"
    $ bc_hide()
    $ bc_show("nyra", "neutre", px=-80, py=-45, pz=0.85)
    nyra neutre "Il n'aura même pas besoin de justifier son choix."
    $ bc_hide()
    $ bc_show("julian", "reflexion", px=-80, py=-45, pz=0.85)
    julian reflexion "C'est une règle qui donne un pouvoir énorme à chacun."
    $ bc_hide()
    $ bc_show("mara", "taquin", px=-80, py=-45, pz=0.85)
    mara taquin "Et tout le monde vient de regarder notre champion de la porte. C'est vexant, non ?"
    $ bc_hide()
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "J'AI RIEN FAIT !"
    $ bc_hide()
    kami "Pas encore. Voilà qui est enthousiasmant."

    show bg_diffusion_desespoir as bg_diffusion_amour at adaptive_fullscreen

    kami "Une voix contre, et votre joli texte disparaît. Avec les grands espoirs que vous aviez mis dedans."
    kami "Une seule petite voix contre et tout peut tomber à l'eau."

    pause 0.4

    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen

    kami "Vous allez apprendre quelque chose d'important ici."
    kami "Essayez déjà de mettre douze personnes d'accord sur l'heure du dîner. Après, on parlera de changer le monde."
    kami "Alors imaginez convaincre des millions de gens."

    pause 0.6

    show bg_diffusion_champagne as bg_diffusion_amour at adaptive_fullscreen

    kami "Petite précision qui a toute son importance :"

    show bg_diffusion_fier as bg_diffusion_amour at adaptive_fullscreen

    kami "Je ne participerai pas aux votes. Je ne donnerai pas mon avis."
    kami "Vos alliances, vos manigances, vos petits arrangements ? Sans moi. Je veux la meilleure place pour regarder."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen

    kami "Je regarderai. Et j'apprendrai en vous observant."

    pause 0.4

    show bg_diffusion_zen as bg_diffusion_amour at adaptive_fullscreen

    show screen day1_kami_rule("suspended")
    pause 0.35
    kami "D'ailleurs, à ce sujet. Ici… les Commandements n'ont pas lieu d'être."
    hide screen day1_kami_rule

    kami "Vous pouvez vous battre."
    kami "Vous pouvez mentir. D'ailleurs, certains ont sûrement commencé."
    kami "Vous pouvez voler. Pensez seulement à rendre ce que vous empruntez... ou pas."
    stop music fadeout 0.35
    kami "Vous pouvez vous entretuer."
    pause 0.8
    $ bc_show("elen", "peur", px=-80, py=-45, pz=0.85)
    elen peur "P-Pardon ?! Tu viens de dire quoi ?!"
    $ bc_hide()
    kami "Je l'ai dit assez distinctement, je crois."
    $ bc_show("iris", "colere", px=-80, py=-45, pz=0.85)
    iris colere "Tu ne peux pas annoncer ça comme si tu nous proposais le dessert !"
    $ bc_hide()
    kami "Je pourrais l'annoncer plus gaiement. Tu veux que je recommence ?"
    $ bc_show("sael", "raison", px=-80, py=-45, pz=0.85)
    sael raison "Et si quelqu'un est blessé ?"
    $ bc_hide()
    kami "Vous vous débrouillerez. C'est le principe de la liberté."
    show screen day1_kami_pair(("mara", "neutre"), ("iris", "inquiet"))
    pause 0.75
    hide screen day1_kami_pair
    $ bc_show("ryn", "colere", px=-80, py=-45, pz=0.85)
    ryn colere "Personne ici n'a l'intention de tuer qui que ce soit."
    $ bc_hide()
    $ bc_show("nyra", "neutre", px=-80, py=-45, pz=0.85)
    nyra neutre "Tu ne peux pas le savoir."
    $ bc_hide()
    think "Je regarde les autres. Cette fois, personne ne soutient le regard de personne."
    kami "Je ne viendrai pas vous sauver. Ni vous arrêter. Vous vouliez la liberté, non ?"
    kami "Ici, vous êtes libres de vos actions à condition qu'elles respectent le réglement du Conclave."

    pause 0.4

    show bg_diffusion_professeur as bg_diffusion_amour at adaptive_fullscreen
    kami "J'ai passé un an à vous observer. Vos débats. Vos justifications. Vos excuses. Votre haine ou votre fascination."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen
    kami "Ce serait dommage de s'arrêter maintenant."

    pause 0.6

    show bg_diffusion_fier as bg_diffusion_amour at adaptive_fullscreen
    kami "Le Conclave commence, je vous donne à tous les autorisations pour l'explorer librement."
    kami "Les portes vous sont désormais ouvertes."

    show bg_diffusion_taquin as bg_diffusion_amour at adaptive_fullscreen
    kami "Faites connaissance ! Vous avez trente jours pour devenir inséparables. Dans tous les sens du terme."

    pause 0.5

    # --------------------------------------------------------------------------
    # 2m10 — Total : ~26m40
    # --------------------------------------------------------------------------

    $ bc_off()
    play music "music/bgm_quiet_routine.mp3" fadein 0.4
    hide screen kami_broadcast_ui
    hide screen day1_kami_pair
    hide screen day1_kami_rule
    hide screen day1_kami_takeover

    scene bg_conclave at adaptive_fullscreen with fade

    "L'écran s'éteint. Une seconde plus tard, les douze voix éclatent ensemble."

    $ showGroup([
        ("noam", "reflexion", -0.11),
        ("lysa", "blase", 0.01),
        ("tomas", "reflechit", 0.13),
        ("nyra", "reflexion", 0.25),
        ("elen", "inquiet", 0.37),
        ("mara", "neutre", 0.49),
        ("ryn", "colere", 0.60),
        ("julian", "neutre", 0.72),
        ("kael", "neutre", 0.84),
        ("iris", "inquiet", 0.96),
        ("elias", "inquiet", 1.08),
        ("sael", "raison", 1.20),
    ])

    ryn colere "Elle a vraiment dit qu'on pouvait se tuer ici ?!"
    elias panique "Ouais ! Et toi, t'as vu comment tu me regardais ? J'ai cru que t'allais me sauter dessus !"
    ryn surpris "Quoi ?! Mais je te regardais même pas !"
    elias inquiet "Tu tournais la tête vers moi, avec une tête de tueur !"
    elen peur "Un tueur ?! Tu veux vraiment le tuer ?!"
    ryn colere "MAIS NON ! J'ai rien fait !"
    elen peur "Pourquoi tu cries alors ?! Hé, quelqu'un, dites-lui d'arrêter !"
    noam inquiet "Doucement ! Il a eu peur, mais personne n'a menacé personne."
    mara rire "Magnifique. On est là depuis une heure et vous avez déjà monté un film d'horreur."
    iris colere "C'est pas drôle ! Si quelqu'un nous plante un couteau, Kami laissera faire !"
    "Mara cesse de rire. Elias éloigne discrètement sa chaise de celle de Ryn."
    ryn fatigue "Je vais pas le tuer, votre copain ! Vous pouvez arrêter de me regarder comme ça ?"
    elen inquiet "Mais si quelqu'un devient vraiment méchant, on fait quoi ?"
    lysa blase "On évite de lui tourner le dos, déjà."
    think "Personne ne rit cette fois. Jusqu'ici, je cherchais surtout comment sortir. Maintenant, je me demande avec qui je vais devoir vivre pendant trente jours."
    tomas reflechit "Il doit bien y avoir des règles pour ça, même si les Commandements ne s'appliquent pas ici."
    nyra reflechit "Cherchez dans vos tablettes. On doit bien avoir un règlement quelque part."

    kael reflechit "J'ai trouvé ! Vous avez une tablette sur vous, non ? Les infos sont dessus !"

    # Première consultation interactive : la vraie tablette, son Codex et la fiche.
    # L'entrée est débloquée AVANT l'ouverture du tutoriel.
    $ unlock_codex_page("reglement_conclave", with_notification=False)
    call screen day1_rules_guided_reading
    think "Je parcours le règlement. Il y a beaucoup plus de détails que ce que Kami vient de nous raconter."
    noam reflexion "Bon... au moins, les règles sont écrites noir sur blanc."

    iris reflexion "On est filmés en permanence. La pression publique est censée nous contenir."
    iris blase "Ah bah oui, ça va sûrement empêcher quelqu'un de péter un câble."
    iris taquin "Quoique, certains ça ne les gêne pas tant que ça."

    think "Le type qui soigne tellement sa présentation se lève, ajuste sa veste et repère une caméra avant de trouver ses mots."

    $ day1_group_shot(("julian",), 1.32, 0.35)
    show screen day1_julian_rec
    julian rire "Franchement ? Ce moment est historique."
    julian neutre "Enfin un lieu où nos paroles peuvent peser sur les règles."
    julian idee "Je n'ai pas l'intention de gaspiller cette occasion."

    think "Il offre son meilleur profil à la caméra. Pour lui, ça semble avoir toute l'importance du monde."

    show screen day1_lysa_rec_interrupt
    lysa doute "T'es sérieux ?"
    hide screen day1_lysa_rec_interrupt
    hide screen day1_julian_rec
    $ day1_group_release()
    call cutin("lysa") from _call_kd_cutin_1_lysa
    $ day1_group_shot(("lysa", "julian"), 1.14, 0.25)
    lysa colere "On est coincés ici, on risque de crever si ça tourne mal, et toi tu poses pour les caméras ?!"
    lysa blase "T'es vraiment obligé de faire ton numéro devant la caméra ?"

    julian idee "Si nous devons rester ici trente jours, faisons-en sorte qu'ils comptent."
    julian idee "Tu peux me mépriser. Mais les gens, eux, ont besoin d'un résultat, ils veulent du CHANGEMENT."

    think "Il salue la caméra comme si le public l'attendait déjà."
    $ day1_group_release()
    show screen day1_group_glance("julian", "colere")

    noam inquiet "…"
    hide screen day1_group_glance

    tomas reflechit "Au moins, ça confirme quelque chose."
    tomas reflechit "Kami veut du spectacle. Vraiment."
    tomas raison "Et si elle veut du spectacle… C-C'est qu'elle compte sur le fait qu'on va se déchirer entre nous."

    pause 0.4

    noam reflexion "Donc aujourd'hui… on doit tous proposer quelque chose."

    lysa culpabilite "Ouais."
    lysa culpabilite "Et personne saura qui a proposé quoi."

    kael neutre "On pourrait partager les thèmes de ce qu'on propose ?"
    kael neutre "Histoire que personne ne propose des grosses dingueries."

    elen inquiet "Oh ! On peut commencer par une règle toute simple !"
    elen sourire "Déjà, on pourrait interdire de se taper dessus, non ?"

    pause 0.4

    noam reflexion "On y réfléchira plus tard. On ne connaît même pas encore les différentes salles de cette station."
    noam neutre "Et puis ça nous laissera du temps pour réfléchir à ce qu'on voudrait modifier."

    lysa determine "Ouais, on devrait visiter."

    elen joie  "Je vais voir s'il y a une cantine ! Oh j'espère qu'il y aura des biscuits !"

    pause 0.4

    think "La salle se vide. À mon tour d'explorer cet endroit."
    $ hideGroup()

    scene expression "images/background/scene/couloir_dortoir.png" at adaptive_fullscreen with fade

    jump OPEN_CONCLAVE_MAP

    # --------------------------------------------------------------------------
    # 2m10 — Total : ~28m50
    # --------------------------------------------------------------------------

label CHECK_ALL_SALLES_VISITEES:

    if (
        decouverte_salle_archive
        and decouverte_cafeteria
        and decouverte_salle_canon
        and decouverte_gymnase
        and decouverte_infirmerie
        and decouverte_salle_maintenance
        and decouverte_salle_observation
        and decouverte_salle_repos
        and decouverte_sas
        and decouverte_stockage
    ):
        jump KAMI_MESSAGE_APRES_VISITE

    return

label KAMI_MESSAGE_APRES_VISITE:
    $ unlock_succes("succes006")
    $ unlock_codex_page("conclave_orbital", with_notification=False)

    $ _first_conclave_origin_room = room_key_from_pnc_room(getattr(store, "pnc_room", None))

    scene expression door_room_background(_first_conclave_origin_room) at adaptive_fullscreen with fade
    play music "music/bgm_quiet_routine.mp3" fadein 1.0

    $ current_period = "Après-midi"

    think "À force de me balader, j'ai fini par oublier l'heure."
    think "J'ai même pas pensé à regarder l'heure sur ma tablette."

    "Un écran mural grésille puis s'allume. Puis un autre. Et un autre encore."
    "Même signal, partout, identique."

    play sound sfx_announce volume 0.85

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "Il est bientôt dix-sept heures. Votre visite libre touche à sa fin."

    kami "J'espère que la visite vous a plu !"

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "On a mis du cœur à l'ouvrage. VRAIMENT ! Je vous le promets !"
    kami "Enfin. On a surtout forcé quelques ingénieurs à travailler avec passion."
    kami "Mais vous avez sûrement autre chose à faire que de visiter les installations !"
    pause 0.2

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Je vous attends dans la salle du Conclave."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Hop hop. Je suis déjà installée."
    kami "Popcorn virtuel en main."
    kami "Popcorn sucré évidemment ! Je me respecte."

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve

    kami "Ne me faites pas perdre mon temps."
    kami "C'est le seul truc que je ne vous pardonnerai pas."
    kami "Aaaaahhh, j'ai trop hâte que ça commence !"

    scene expression door_room_background(_first_conclave_origin_room) at adaptive_fullscreen with dissolve

    think "Voilà, on y arrive."
    think "J'ai encore aucune idée de ce que je vais proposer."

    $ current_scene_active = "FIRST_CONCLAVE_ELEN_INTERACT"
    $ _first_conclave_origin_label = corridor_room_label(_first_conclave_origin_room)

    if _first_conclave_origin_label is not None:
        jump expression _first_conclave_origin_label

    jump OPEN_CONCLAVE_MAP


label FIRST_CONCLAVE_ELEN_INTERACT:

    $ showGroup([
        ("noam", "reflexion", 0.3),
        ("elen", "joie", 0.6),
    ])

    elen joie "Noam ! Tu réalises qu'on est dans l'espace ?"
    elen joie "Dans l'espace ! Genre… pour de vrai !"

    noam reflexion "J'avais remarqué, oui."

    elen content "C'est fou ! On est là-haut, au-dessus de tout le monde !"
    elen joie "On voit la planète de là-haut, et les autres continuent à discuter comme si c'était normal !"

    noam inquiet "Tu sais que tu rends ça encore plus flippant ?"

    elen taquin "Ah non, fais pas cette tête ! C'est génial !"
    elen joie "J'ai toujours rêvé de voir l'espace. Je pensais juste pas que ça arriverait comme ça."
    elen content "Bon… Kami nous attend. On devrait y aller."
    elen joie "Mais quand même : on est dans l'espace !"

    return

label _1_KAMI_CONVOCATION_CONCLAVE:
    $ current_scene_active = "NONE"

    scene bg_conclave at adaptive_fullscreen with fade

    "Les portes du Conclave s'ouvrent. Plusieurs représentants sont déjà assis, mais personne ne regarde l'écran."
    "Kael attend que les derniers arrivent avant de prendre la parole."
    $ showGroup([
        ("kael", "calme", 0.04),
        ("ryn", "fatigue", 0.23),
        ("mara", "rire", 0.43),
        ("iris", "fatigue", 0.63),
        ("lysa", "blase", 0.82),
        ("julian", "sourire", 1.02),
    ])
    kael calme "Petite question : on vérifie qu'on n'a pas tous écrit la même chose, ou on découvre la catastrophe demain ?"
    iris blase "Moi, j'ai surtout commencé à raturer. Si tu veux, je peux te montrer mes erreurs."
    kael calme "Non, je demandais comme ça."
    lysa blase "Si quelqu'un veut garder son idée pour lui, il va pas changer d'avis maintenant."
    julian sourire "Moi, je peux en parler. Avec plaisir, même. J'ai réfléchi à plusieurs options."
    mara taquin "Lui, au moins, il a déjà trouvé son public."
    ryn determine "Moi, j'ai mon idée. Vous la connaîtrez quand elle sortira de l'urne. Pas avant."
    kael calme "Bon, compris. Je voulais juste éviter de perdre du temps."
    think "Iris cache sa feuille lorsque Julian se penche vers elle. Visiblement, personne n'a envie de montrer son travail."
    "Un grésillement interrompt le silence. L'écran central s'allume."
    $ hideGroup()

    play sound sfx_announce volume 0.85

    $ bc_off()
    scene bg_diffusion_fier at adaptive_fullscreen with dissolve

    kami "Rebonjour, mes petits représentants ! J'espère que vous avez trouvé les toilettes. Elen, je pense surtout à toi !"
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "On a déjà parlé des Commandements ce matin, alors je vous épargne la rediffusion. Il reste trois détails pratiques."
    kami "Vous ne quitterez pas la station avant le trentième jour et vous ne pouvez pas appeler l'extérieur. Si quelqu'un vous appelle, vous pouvez répondre."
    $ bc_show("elen", "inquiet", px=-80, py=-45, pz=0.85)
    elen inquiet "Mais... si quelqu'un nous appelle, comment il sait qu'on est là ?"
    $ bc_hide()
    kami "Ah, une excellente question."
    $ bc_show("elen", "surpris", px=-80, py=-45, pz=0.85)
    elen surpris "Vraiment ?"
    $ bc_hide()
    kami "Non. La suivante."
    $ bc_show("elen", "desaccord", px=-80, py=-45, pz=0.85)
    elen desaccord "Hééé !"
    $ bc_hide()
    kami "Vous êtes filmés, sauf dans vos chambres quand le brouilleur est actif. Les enregistrements restent conservés : je pourrai les consulter sept jours plus tard, même si rien ne sera diffusé pendant le brouillage."
    $ bc_show("julian", "inquiet", px=-80, py=-45, pz=0.85)
    julian inquiet "Attends, donc on est surveillés même quand on ne l'est pas ?"
    $ bc_hide()
    kami "Quelle jolie manière de le formuler."
    $ bc_show("iris", "colere", px=-80, py=-45, pz=0.85)
    $ kd_queue_character_motion("iris", "anger")
    iris colere "Tu réalises à quel point c'est malsain ?"
    $ bc_hide()
    kami "Je me doutais que quelqu'un finirait par me poser cette question. Tu veux la version courte ?"
    $ bc_show("mara", "taquin", px=-80, py=-45, pz=0.85)
    mara taquin "On peut essayer la version silence ?"
    $ bc_hide()
    kami "Refusé."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Les détails administratifs sont sur vos tablettes. Ne comptez pas sur moi pour faire aussi le secrétariat."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Maintenant, vos amendements. Un texte par personne, dans l'urne, avant dix-huit heures. Ce dépôt est obligatoire. Pour les scrutins suivants, en revanche, vous pouvez vous abstenir !"
    kami "Demain, à neuf heures, je tirerai un texte au sort. Les modalités de vote sont dans votre règlement."
    $ bc_show("ryn", "reflechit", px=-80, py=-45, pz=0.85)
    ryn reflechit "Et si le texte tiré est complètement débile, on peut le réécrire ?"
    $ bc_hide()
    $ bc_show("sael", "raison", px=-80, py=-45, pz=0.85)
    sael raison "On le lira déjà avant de décider quoi que ce soit."
    $ bc_hide()
    $ bc_show("nyra", "neutre", px=-80, py=-45, pz=0.85)
    nyra neutre "Ne compte pas les gens qui t'écoutent comme des gens qui sont d'accord avec toi."
    $ bc_hide()
    $ bc_show("julian", "sourire", px=-80, py=-45, pz=0.85)
    julian sourire "C'est à nous de convaincre."
    $ bc_hide()
    $ bc_show("lysa", "blase", px=-80, py=-45, pz=0.85)
    lysa blase "Ou de savoir qui préfère se taire."
    $ bc_hide()
    think "La phrase de Lysa reste suspendue. Pour la première fois, je pense aux abstentions autrement."
    kami "Et même un amendement refusé peut avoir des conséquences. Moi, je l'appliquerai à la lettre."
    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Il vous reste trente-et-une minutes. Au travail !"
    $ bc_show("elias", "surpris", px=-80, py=-45, pz=0.85)
    elias surpris "Trente-et-une ?! Pourquoi pas trente ?"
    $ bc_hide()
    kami "Parce que j'aime être généreuse."
    $ bc_show("elias", "inquiet", px=-80, py=-45, pz=0.85)
    elias inquiet "J'ai même pas choisi mon titre..."
    $ bc_hide()
    $ bc_show("mara", "taquin", px=-80, py=-45, pz=0.85)
    mara taquin "Commence par écrire : Au secours."
    $ bc_hide()
    $ bc_show("elias", "gene", px=-80, py=-45, pz=0.85)
    elias gene "C'est pas un amendement..."
    $ bc_hide()
    $ bc_show("mara", "sourire", px=-80, py=-45, pz=0.85)
    mara sourire "Ça dépend des destinataires."
    $ bc_hide()

    $ unlock_codex_page("commandements", with_notification=False)
    show screen day1_codex_unlock_panel("Commandements")
    pause 2.0
    hide screen day1_codex_unlock_panel

    scene bg_diffusion_fier at adaptive_fullscreen with dissolve

    kami "Sur ce. Écrivez. Réfléchissez. Épatez-moi."

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Et surtout, essayez d'avoir l'air responsables. Rien que pour la photo."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "L'urne ferme dans trente-et-une minutes."
    kami "Ne déposez pas vos propositions en retard."
    jump _1_CONCLAVE_DEBAT_DEPOT

# Durée : 3m30 — Total : ~56m15

# =============================================================================
label _1_CONCLAVE_DEBAT_DEPOT:
# =============================================================================

    scene bg_conclave at adaptive_fullscreen
    play music "music/bgm_system_override.mp3" fadein 1.0

    # --- Timer synchronisé avec le système day0 ---
    $ day0_timer_init(m=31, s=0)
    show screen day1_amendment_timer

    think "Trente-et-une minutes pour écrire quelque chose qui pourrait changer des vies. L'urne est au milieu de la table, et personne ne bouge."
    $ showGroup([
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
    elen inquiet "Vous écrivez quoi, vous ? J'ai plein d'idées, mais je sais pas laquelle choisir !"
    iris fatigue "Déjà, évite celle qui nous ferait tous tuer. Ce serait sympa."
    $ kd_queue_character_motion("elen", "recoil")
    elen peur "Mais c'est justement ça qui me fait peur ! Et si je me trompe ?"
    sael determine "Relis ce que tu écris. Si t'es pas sûre, ne promets rien."
    julian sourire "Moi, j'ai une proposition. Enfin, j'en avais trois, mais il faut choisir."
    mara taquin "C'est fou, Justin. Pour une fois, tu vas devoir faire court."
    julian neutre "Julian. Et je peux très bien être bref quand je veux."
    mara taquin "Alors prouve-le. Tout de suite."
    julian reflexion "Je n'ai pas à me justifier."
    lysa blase "Magnifique. Quatre mots."
    elen joie "On pourrait l'inscrire dans le procès-verbal !"
    julian colere "Vous êtes intenables."
    lysa blase "On attend de voir ça."
    kael calme "On pourrait quand même se donner un avis, même rapide. Ça éviterait peut-être une grosse erreur."
    ryn reflechit "Non, merci. Je vais pas laisser des inconnus choisir à ma place."
    nyra neutre "Je préfère discuter du texte quand on l'aura sous les yeux. Pour l'instant, rien ne garantit que chacun nous dit ce qu'il compte écrire."
    kael reflechit "Ou elle nous aura permis de savoir qui ment mal."
    tomas hesitation "C-C'est pas forcément très rassurant..."
    mara sourire "Moi, j'aimerais bien voir ça."
    iris desaccord "Moi, j'aimerais surtout finir avant de mourir de vieillesse."
    elen inquiet "On a seulement trente minutes !"
    lysa blase "Merci pour le rappel. Ça aide énormément."
    tomas hesitation "Surtout qu'on ne connaît même pas toutes les conséquences d'un refus..."
    iris desaccord "Voilà. Alors laissez-moi me concentrer, j'ai déjà du mal à tourner ma phrase."
    think "Les stylos commencent à gratter les feuilles. Kael cherche encore un regard, puis finit par baisser les yeux sur son texte."

    # --- Le chrono passe à 20 min (mise à jour dynamique) ---
    window hide
    play sound sfx_paper volume 0.45
    with Dissolve(0.35)
    pause 0.3
    $ day0_timer_set(20 * 60)
    window auto

    elias reflechit "Oh merde, plus que vingt minutes ? J'ai même pas fini le titre !"
    ryn fatigue "Bon, moi c'est prêt."
    play sound sfx_paper
    voix "Premier amendement déposé."
    play sound sfx_drop
    mara sourire "Ah bah voilà ! Il en fallait un pour que les autres se bougent."
    julian sourire "Ou alors on voulait juste vérifier que l'urne ne mordait pas."
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "ryn", duration=.20, hold=0)
    ryn colere "Tu veux essayer avec ta main ?"
    $ kd_direct.shot("reverse", "julian", duration=.20, hold=0)
    julian sourire "Tu sais, on a aussi le droit de plaisanter sans menacer quelqu'un."
    $ kd_direct.shot("field", "ryn", duration=.18, hold=0)
    ryn colere "Je te menaçais pas !"
    $ kd_direct.end()
    mara rire "Non, il te proposait une expérience scientifique."
    sael raison "Ça suffit. Chacun son texte."
    think "Même ceux qui étaient prêts à s'entraider baissent les yeux."
    elen inquiet "Ryn, arrête, tu me fais peur quand tu plaisantes comme ça !"
    ryn fatigue "Je plaisantais... Oh, laisse tomber."
    play sound sfx_drop
    voix "Deuxième amendement. Troisième amendement."
    think "Les conversations s'arrêtent petit à petit. Je regarde ma page : je suis encore loin d'avoir terminé."
    kael triste "J'aurais aimé qu'on en parle un peu, mais tant pis. Je dépose le mien."
    play sound sfx_paper
    play sound sfx_drop
    elen inquiet "Noam, toi aussi tu bloques ? J'ai peur d'écrire une bêtise."
    noam inquiet "Ouais, un peu. Mais là, on va surtout manquer de temps."
    iris fatigue "Alors écrivez, tous les deux !"
    think "Je prends enfin mon stylo."
    think "J'ai déjà perdu assez de temps. Il faut que je choisisse."

    # --- Timer à 4 minutes ---
    window hide
    play sound sfx_paper volume 0.45
    with Dissolve(0.35)
    pause 0.3
    $ day0_timer_set(4 * 60)
    window auto
    $ hideGroup()
    jump _1_proposition_amendement

    return

# Durée du label : 2m — Total : ~58m15

# =============================================================================

label _1_proposition_amendement:
# =============================================================================

    scene bg_cg009 at adaptive_fullscreen
    $ unlock_gallery_image("bg_cg009")
    play music "music/bgm_cold_metadata.mp3" fadein 1.0

    think "Bon. Très bien. Si je continue à regarder la page, elle ne va pas s'écrire toute seule."
    think "Il faut que je me grouille. C'est à moi."

    think "Tout le monde avance. Moi, j'ai réussi à souligner mon titre trois fois. Grand progrès."
    think "Si mon idée est tirée au sort et que ça tourne mal, il y aura peut-être des gens qui en paieront le prix."
    think "Respire, Noam. Même Ryn a terminé. C'est bien la preuve que c'est possible."
    pause 0.3

    "Une idée me vient en tête."
    think "Reste à l'écrire. Juste l'écrire, sans tout gâcher."

    # --- MINIJEU : le brouillon de Noam (remplace le formulaire + le tracé urne) ---
    hide screen day1_amendment_timer
    call amendement_brouillon_play from _call_amendement_brouillon

    # --- Dépôt (sans tracé QTE) ---
    play sound "audio/sfx_announce.mp3"
    voix "Trente secondes avant fermeture de l'urne."

    think "Je me lève. Ma chaise fait un bruit énorme dans la salle presque vide."
    think "J'avance jusqu'à l'urne, mais j'ai encore envie de retourner corriger mon texte."

    play sound sfx_paper
    think "Je glisse ma feuille dans l'urne. Elle est un peu froissée, mais tant pis."
    think "C'est idiot, mais j'ai envie de la retenir par un coin."
    pause 0.3
    play sound sfx_drop
    $ impact(8, 0.2, "#3BCC82")
    voix "Amendement enregistré."
    $ cam_reset(t=0.0)  # Minijeu/interaction sans zoom.
    think "Impossible de la récupérer. Tant mieux. Sinon je l'effacerais encore."

    pause 0.4

    think "Voilà. Premier amendement, dernière place. Je me demande si je peux encore demander un brouillon."

    scene bg_conclave at adaptive_fullscreen with dissolve

    jump _1_AMENDEMENT_DEPOSE

# Durée : 3m — Total : ~1h 0m 15s


# =============================================================================
label _1_AMENDEMENT_DEPOSE:
# =============================================================================

    play music "music/bgm_introspective_atmosphere.mp3" fadein 1.0
    $ day0_timer_active = False
    hide screen day1_amendment_timer

    voix "Dépôt fermé."

    play sound sfx_announce

    scene bg_diffusion_fier at adaptive_fullscreen with dissolve

    kami "Les douze participations ont bien été enregistrées."
    kami "Il est dix-huit heures précises. Le temps imparti pour le dépôt des amendements est désormais écoulé."

    pause 0.2

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Oh ! Douze copies, aucune en retard ! Je suis émue. Quelqu'un a prévu une remise de diplômes ?"
    kami "C'est presque impressionnant. Vous feriez de très bons élèves !"

    scene bg_diffusion_champagne at adaptive_fullscreen with dissolve

    kami "Grâce à vous, je n'aurai pas besoin d'éliminer qui que ce soit aujourd'hui."
    $ bc_show("elen", "peur")
    $ kd_queue_character_motion("elen", "shock")
    elen peur "É-Éliminer ?! C'était prévu, ça ?"
    $ bc_hide()
    kami "Prévu ? Non. Envisagé ? Oh, tout est envisageable."
    $ bc_show("tomas", "inquiet")
    tomas inquiet "Tu... tu ne plaisantes pas ?"
    $ bc_hide()
    kami "Vous avez tous rendu votre copie. Ne gâchons pas cette merveilleuse réussite collective."
    think "Elle vient de prononcer le mot réussite comme une menace."

    scene bg_diffusion_fier at adaptive_fullscreen with dissolve

    kami "le premier amendement soumis au vote sera tiré au sort demain matin, à neuf heures."

    pause 0.2

    kami "J'ai hâte de voir lequel de vos petits textes va sortir."

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve

    kami "En attendant. L'accès aux chambres est désormais ouvert."
    kami "Vous pouvez aller manger, vous reposer... Oui, Elen, tu peux enfin retourner à la cafétéria !"

    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve

    kami "Dormez bien ! Demain, on remet ça !"

    scene bg_conclave at adaptive_fullscreen with dissolve

    "Les écrans s'éteignent. Les chaises raclent le sol. Personne ne se dit vraiment au revoir."

    think "C'est fini. Enfin... c'est ce qu'on est censés croire jusqu'à demain."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_132
    scene couloir_dortoir at adaptive_fullscreen with fade

    think "Le couloir est vide. Je repense à ma feuille dans l'urne et à ce qu'elle pourrait provoquer demain. J'hésite entre aller dormir et retrouver quelqu'un pour penser à autre chose."

    menu:
        "Que devrais-je faire ?"

        "Je vais essayer de dormir.":
            $ choix_1_soir = "dormir"
            think "Je vais essayer de dormir. On verra bien si j'y arrive."

            jump _1_FIN_JOURNEE_DORTOIR

        "Je vais voir s’il reste du monde en salle de repos.":
            $ choix_1_soir = "salle_repos"
            think "Je vais faire un tour à la salle de repos. Il y aura peut-être encore du monde."

            jump _1_SALLE_DE_REPOS_OPTIONNELLE

# Durée : 1m — Total : ~1h 1m 15s


# =============================================================================
label _1_SALLE_DE_REPOS_OPTIONNELLE:
# =============================================================================

    $ current_period = "Soir"

    call MAYBE_PLAY_SCRIPTED_DOOR("repos", "bg_repos") from _call_MAYBE_PLAY_SCRIPTED_DOOR_133
    scene bg_repos at adaptive_fullscreen with dissolve
    play music "music/bgm_calm_not_peace.mp3" fadein 1.0

    think "Lumière douce, canapés presque vides. La salle de repos mérite presque son nom."

    pause 0.2

    $ showGroup([
        ("noam", "neutre", 0.00),
        ("julian", "detendu", 0.22),
        ("nyra", "sourire", 0.50),
        ("mara", "sourire", 0.78),
    ])

    julian detendu "Ah. Toi non plus, tu n'as pas réussi à te coucher ?"

    think "Évidemment..."

    nyra sourire "Ah, Noam ! Viens t'asseoir, on a encore de la place. Julian nous explique pourquoi il lui fallait trois versions de son texte."

    noam sourire "Ouais, me poser un coup me fera du bien. Cette journée était stressante..."

    think "Julian se laisse tomber dans un fauteuil avec juste assez de bruit pour rester au centre de la scène."

    julian detendu "Trois versions ! Et maintenant j'ai même plus le droit d'y toucher."
    mara taquin "Trois versions du même discours sur toi-même ?"
    julian sourire "Je voulais être précis."
    nyra taquin "Tu peux nous faire lire la dernière ? J'ai pas besoin des deux autres."
    julian detendu "Je vous le montrerai peut-être demain. Mais si le texte est tiré..."
    mara sourire "Tu feras une quatrième version pour la postérité."
    julian sourire "Je voulais pas me planter sur les mots. Les gens vont peut-être la lire, cette proposition."
    julian detendu "Ça me ferait chier qu'on la rejette juste parce que je l'ai mal écrite !"

    mara sourire "Moi j'ai écrit ce que je pensais. C'est déjà pas mal."
    mara taquin "Si ça plaît à personne, je m'en remettrai. Par contre, j'ai soif."

    julian detendu "On peut proposer un truc qui change la vie de millions de gens, et même pas être tirés au sort."
    julian inquiet "Imaginez que mon texte soit même pas tiré. Tout ça pour rien. Ça me rend dingue !"

    nyra taquin "Attends, si le texte n'est pas tiré, tu pourras toujours défendre tes idées au débat. Et je pense que tu feras ça mieux que la plupart d'entre nous."
    julian detendu "C'est gentil, mais je préférerais quand même que ce soit le mien."
    nyra sourire "Bon, garde quand même une copie. On aura peut-être besoin de toi."

    pause 1.0

    mara sourire "Vous croyez qu'elle nous regarde, là ? J'espère que mon profil est du bon côté."

    julian detendu "Évidemment qu'elle nous regarde. Alors autant lui donner quelque chose à voir !"
    mara taquin "Bien sûr. C'est pour ça que tu vérifies la caméra toutes les trente secondes. Par responsabilité bien sûr."

    julian joie "Avoue, t'es jalouse. Tout le monde va m'adorer !"
    mara sourire "Ah ouais ? Bah continue de rêver, mon grand !"

    "Malgré la tension de la journée, l'ambiance est plutôt chaleureuse."
    think "Ça fait vraiment du bien..."

    play sound sfx_door
    $ hideGroup()

    scene bg_cg010 at adaptive_fullscreen with dissolve
    $ unlock_gallery_image("bg_cg010")
    "Tomas apparaît avec un plateau chargé de six tasses."

    tomas hesitation "Euh… Bonsoir."
    tomas hesitation "J'ai entendu du bruit ici, alors..."

    mara sourire "Attention, tout le monde. Opération à haut risque !"

    $ bc_show("julian", "detendu", px=-70, py=-50, pz=0.85)
    julian detendu "Ah, enfin quelqu'un qui a pensé à ramener à boire !"

    $ bc_show("nyra", "joie", px=-70, py=-50, pz=0.85)
    nyra sourire "Tomas, attends, je te fais de la place. Pose ça ici."
    $ bc_hide()

    tomas hesitation "Si je renverse tout, je vous jure que je sors plus de ma chambre."
    $ bc_show("mara", "content", px=-70, py=-50, pz=0.85)
    mara sourire "Oh ! Y'a pire."
    mara taquin "Tu pourrais être mort tout court."
    tomas gene "Ah... merci, c'est très... apaisant."
    mara sourire "De rien, c'est mon talent."
    julian detendu "Mara, laisse-le poser son plateau."
    mara taquin "Tu vois ? Je suis gentille. Je lui ai même laissé une chance de survie."
    tomas hesitation "Je... je vais juste servir le thé."
    $ bc_hide()

    mara sourire "Il reste une place ici."

    "Mara tapote du bout des doigts le canapé à côté d'elle."

    tomas hesitation "Je me suis dit que…"
    tomas hesitation "…que ça ferait peut-être du bien."
    tomas hesitation "Un truc chaud. Juste… un truc chaud."
    $ kd_queue_character_motion("tomas", "embarrassed")
    tomas gene "Je savais pas combien on allait être alors j'en ai pris quelques-uns..."
    tomas "Voilà. Rien de cassé. Enfin, pas encore."
    mara taquin "Quel dommage. On avait presque un premier incident."
    nyra sourire "Laissez-le boire un peu, vous allez finir par lui faire renverser sa tasse."
    julian sourire "Je vote pour qu'on laisse le thé tranquille."
    pause 0.3

    $ bc_show("julian", "joie", px=-70, py=-50, pz=0.85)
    julian detendu "Merci, Tomas. Franchement, ça fait du bien."
    $ bc_hide()

    pause 0.3

    $ bc_hide()
    hide screen kami_broadcast_ui
    scene bg_cg010_1 at adaptive_fullscreen, day1_polish_slow_zoom with dissolve
    $ unlock_gallery_image("bg_cg010")

    think "On se passe les tasses. Personne ne parle."
    think "Ça sent le thé. Un vrai thé bien fort comme il faut. Pas un truc synthétique."

    nyra vide "Ça fait du bien, un truc chaud. Vous trouvez pas ?"

    mara vide "Ouais… C'est débile mais ça fait du bien. Un tout petit peu."
    mara vide "Oh et puis ce thé ! Mon dieu qu'il est exquis !"

    tomas "O-Ouais... J'en avais jamais bu d'aussi bon !"

    mara "Tu m'étonnes, un thé comme ça, ça valait une blinde à l'époque !"

    julian "Ah ouais ? Madame s'y connaît en thé, maintenant ?"

    mara "Ah ! Ne fais pas ta jalouse mon petit Julius !"

    julian "C'est JU-LIAN !"

    mara "Ouais, si tu le dis !"
    tomas gene "Je crois qu'elle connaît ton nom, tu sais."
    julian colere "Merci, Tomas, je l'avais deviné."
    mara rire "Jules, arrête de te crisper, ton thé va tourner."
    julian "C'est JU..."
    think "Il s'arrête. Mara sourit dans sa tasse. Match terminé."

    pause 2.0

    "L'ambiance retombe un peu."
    tomas vide "Demain… À neuf heures on saura…"
    nyra vide "On verra ce que chacun a écrit. J'aimerais surtout savoir si on aura le droit de modifier les propositions."
    julian vide "C'est un peu tôt pour supposer le pire."
    mara vide "C'est même pas le pire. C'est juste une réunion."
    tomas hesitation "Une réunion où une voix peut tout bloquer."
    think "Plus personne ne touche à sa tasse pendant quelques secondes."

    julian vide "Ouais. Demain. Mais c'est encore loin !"
    julian "Allez, parle pas déjà de demain. On peut souffler cinq minutes ?"

    pause 0.4

    think "On boit en silence. Je sais pas combien de temps ce calme durera."
    think "Mais là, en ce moment… C'est agréable."
    think "On finit nos boissons. Il reste une tasse sur le plateau."

    mara vide "Bon bah voilà. C'était sympa."
    mara vide "Je vais aller essayer d'aller me pieuter avant de péter un câble."

    nyra vide "Je vais faire pareil. J'ai mal à la tête."
    nyra "Et j'espère vraiment qu'on a des douches dans les chambres !"

    julian "Ouais, clairement !"
    julian vide "Excellente idée."

    think "Ils commencent à partir. Je reste encore un peu assis."
    think "Je garde ma tasse dans les mains encore un moment, même si elle est vide."
    think "Je devrais y aller aussi."

    $ hideGroup()
    jump _1_FIN_JOURNEE_DORTOIR

# Durée : 1m55 — Total : ~1h 3m 10s

# =============================================================================

# J1: quiet end-of-day staging, mirroring the opening eyelids.
transform day1_room_discover:
    align (0.5, 0.5)
    zoom 1.08
    xoffset -22
    ease 2.4 zoom 1.0 xoffset 0

transform day1_room_night:
    align (0.5, 0.5)
    zoom 1.035
    matrixcolor BrightnessMatrix(0.0)
    ease 3.0 zoom 1.075 matrixcolor BrightnessMatrix(-0.24) * TintMatrix("#b8d1ff")

transform day1_jammer_in:
    alpha 0.0
    yoffset 8
    easeout 0.35 alpha 1.0 yoffset 0
    pause 1.4
    ease 0.4 alpha 0.0

screen day1_jammer_status():
    zorder 105
    frame at day1_jammer_in:
        xalign 0.95
        yalign 0.16
        padding (18, 12)
        background Solid("#101c27dd")
        hbox:
            spacing 12
            add Solid("#78e2a7"):
                xysize (10, 10)
                yalign 0.5
            text _("BROUILLEUR ACTIF") color "#b8e9d1" size 24
    timer 2.2 action Hide("day1_jammer_status")

transform day1_shower_cg:
    align (0.5, 0.5)
    zoom 1.025
    ease 5.0 zoom 1.075

transform day1_steam_drift(delay=0.0):
    blur 36
    alpha 0.0
    pause delay
    block:
        yoffset 32
        ease 1.7 alpha 0.10 yoffset -20
        ease 1.9 alpha 0.0 yoffset -75
        repeat

transform day1_water_drop(delay=0.0):
    alpha 0.0
    pause delay
    block:
        ypos 0.08
        linear 0.12 alpha 0.18
        linear 1.6 ypos 0.85
        linear 0.15 alpha 0.0
        repeat

screen day1_shower_atmosphere():
    zorder 80
    for i in range(4):
        add Solid("#d2e5ef") at day1_steam_drift(i * 0.6):
            xalign 0.5
            yalign (0.65 + i * 0.07)
            xsize config.screen_width
            ysize int(config.screen_height * 0.12)
    for i in range(9):
        add Solid("#edf8ff") at day1_water_drop(i * 0.21):
            xpos (0.08 + i * 0.10)
            xysize (2, 36)

transform day1_sleep_lid(top=True):
    xalign 0.5
    yalign (0.0 if top else 1.0)
    xsize config.screen_width
    ysize 0
    ease 0.58 ysize int(config.screen_height * 0.41)
    pause 0.18
    ease 0.45 ysize 0

transform day1_sleep_lid_final(top=True):
    xalign 0.5
    yalign (0.0 if top else 1.0)
    xsize config.screen_width
    ysize 0
    ease 1.65 ysize (config.screen_height // 2 + 2)

screen day1_sleep_lids(final=False):
    zorder 998
    if final:
        add Solid("#000") at day1_sleep_lid_final(True)
        add Solid("#000") at day1_sleep_lid_final(False)
    else:
        add Solid("#000") at day1_sleep_lid(True)
        add Solid("#000") at day1_sleep_lid(False)

label _1_FIN_JOURNEE_DORTOIR:
# =============================================================================

    $ current_period = "Soir"

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_cafeteria", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_134
    scene couloir_cafeteria at adaptive_fullscreen with fade
    play music "music/bgm_quiet_routine.mp3" fadein 1.0

    think "Le couloir s'est vidé à une vitesse suspecte. Visiblement, personne n'a envie de poursuivre le débat."

    pause 1.0
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_dortoir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_135
    scene couloir_dortoir at adaptive_fullscreen with fade
    pause 1.0

    call MAYBE_PLAY_SCRIPTED_DOOR("dortoir", "bg_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_136
    scene bg_dortoir at adaptive_fullscreen with fade

    think "Le dortoir est moins froid que le reste du bâtiment. Elias est déjà là."

    $ showGroup([
        ("elias", "detendu", 0.22),
        ("noam", "neutre", 0.78),
    ])

    if choix_1_soir == "salle_repos":

        elias detendu "Ah, toi aussi t'es encore debout. C'est chaud de dormir après ça."

        noam neutre "Ouais."
        noam neutre "J'avais pas trop envie de rester seul."

        elias detendu "Je vois. T'étais à la salle de repos, hein ? C'est pas con."

        noam neutre "Ouais."

        elias detendu "Moi j'ai tenté de dormir direct. Raté."
        noam neutre "T'as essayé de compter quelque chose ?"
        elias sourire "Les bruits du système de ventilation. J'en étais à quatre-vingt-douze quand j'ai compris que j'écoutais si quelqu'un arrivait."
        noam sourire "Et alors ?"
        elias inquiet "Personne. C'est ça qui m'a empêché de dormir."

    if choix_1_soir == "dormir":

        elias detendu "En voilà un qui se couche tôt. Tu voulais rester seul ?"

        noam neutre "On peut dire ça."
        noam neutre "Drôle de journée, me reposer me fera du bien."

    pause 0.2

    elias detendu "J'ai passé toute la journée à me dire qu'on allait enfin pouvoir souffler. Maintenant qu'on peut, j'arrive pas à fermer l'œil."
    noam neutre "Moi non plus. Et demain, ils vont tirer un de nos textes au sort."
    elias inquiet "Putain, me rappelle pas ça ! J'avais réussi à l'oublier cinq minutes."
    noam sourire "Désolé."
    elias sourire "Allez, bonne nuit. Et si j'entends Ryn dans le couloir, je verrouille ma porte !"
    noam sourire "Tu crois qu'il va essayer toutes les chambres ?"
    elias detendu "Je sais pas. Mais s'il demande où est la sortie, je lui indique la tienne."
    noam inquiet "Sympa."
    elias sourire "Je plaisante !"
    think "Je ne suis pas certain que ça me rassure."
    noam neutre "Bonne nuit."

    pause 0.3
    $ hideGroup()

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_137
    scene bg_chambre at adaptive_fullscreen, day1_room_discover with fade

    think "Ah... C'est plus confortable que ce à quoi je m'attendais."
    think "Enfin seul. Je jette presque mes affaires et découvre un grand lit, une garde-robe..."
    think "Non, ce sont MES affaires ! Du matériel informatique. Près du bureau, le voyant vert fixe du brouilleur confirme qu'il est actif."
    $ noam_room_jammer_on = True
    show screen day1_jammer_status

    think "Il y a même une salle de bain privée."
    menu:
        "J’examine mes affaires avant de prendre une douche.":
            think "Mes vêtements, mes affaires de travail... Ils ont vraiment tout préparé sans me demander."
            think "Le bureau est déjà équipé. Et le brouilleur est actif. Au moins, je peux rester ici sans être diffusé en direct."
        "Je vais prendre une douche.":
            pass
    think "Une douche chaude me fera du bien."

    pause 0.2

    hide screen day1_jammer_status
    scene bg_cg011 at adaptive_fullscreen, day1_shower_cg with dissolve
    show screen day1_shower_atmosphere
    $ unlock_gallery_image("bg_cg011")

    play sound sfx_shower

    think "Je reste sous l'eau un bon moment. J'ai pas envie de repenser à cette journée."
    think "Pas ce soir. Je réfléchirai demain."

    pause 0.5

    hide screen day1_shower_atmosphere
    stop sound fadeout 0.8
    scene bg_chambre at adaptive_fullscreen, day1_room_night with fade

    think "Je m'allonge, mais l'image de l'urne me revient aussitôt. Demain, on saura quel texte Kami a choisi."

    show screen day1_sleep_lids(False)
    pause 1.25
    hide screen day1_sleep_lids

    think "J'essaie de dormir, mais je repense à ce que les autres ont pu écrire. Et si c'était mon texte qui sortait demain ?"
    think "J'essaye de me souvenir de qui a souri pendant l'annonce."
    think "Je préfère arrêter de compter."
    think "Le sommeil finit par gagner."

    window hide
    show screen day1_sleep_lids(True)
    stop music fadeout 1.8
    pause 1.8
    scene black
    hide screen day1_sleep_lids
    window auto

    # Progression normale : la journée 1 se poursuit directement au jour 2.
    $ roadmap_complete("day_1")
    $ roadmap_unlock("day_2", set_current=False)
    call end_day("2", sleeping=True) from _call_end_day_21
    jump _2_CANON

# Fin alternative : Noam meurt en tentant d'ouvrir la porte.
# La route s'arrête ici et le joueur revient à la chronologie.
label _1_CHOICE_FATAL_END:
    hide screen day1_access_terminal
    hide screen day1_asphyxia_overlay
    stop day1_pulse
    $ _cinema_manual_speaker_focus = False
    $ _cinema_manual_override = False
    $ roadmap_complete("choice_day1_door")
    $ roadmap_complete("ending_day1_asphyxia")
    $ hideGroup()
    stop music fadeout 0.6
    scene black with dissolve
    $ roadmap_unlock("day_1", set_current=False)
    $ renpy.block_rollback()
    call screen kd_ending_reached(
        "L'air vient à manquer",
        "JOUR 01 // PORTE INTERDITE",
        ending_label="FIN PRÉMATURÉE",
        button_text="OUVRIR LA ROADMAP"
    )
    jump _1_CHOICE_FATAL_ROADMAP

label _1_CHOICE_FATAL_ROADMAP:
    call screen roadmap_menu(focus_node_id="ending_day1_asphyxia")
    jump _1_CHOICE_FATAL_ROADMAP

# Durée : 1m40 — Total : ~1h 4m 50s


# =============================================================================
# LABEL trace QTE jour 1
# =============================================================================

label day1_play_trace(path_type="curve_right", time_limit=6.0, wait_time=1.2, tolerance=55, max_errors=4, anchor_x=960, anchor_y=620, required=True):

    call trace_qte_run(mg_id="trace_day1", title="SYNCHRONISATION MOTRICE", path_type=path_type, time_limit=time_limit, wait_time=wait_time, tolerance=tolerance, max_errors=max_errors, anchor_x=anchor_x, anchor_y=anchor_y, required=required) from _call_day1_play_trace_trace_qte
    $ fix_stale_return_label(day1_trace_return_label(path_type, anchor_y))
    return (_return != "FAIL")

# Total J1 + exploration des salles : 44m30

label _1_WAKE_HIDDEN_SCENE:
    camera master at day1_wake_face_shake
    $ renpy.pause(0.67, hard=True)
    camera master at day1_wake_close
    lysa colere "Hé ! Je te parle, là ! Tu comptes regarder les murs encore longtemps ?!"
    $ kd_queue_character_motion("noam", "surprise")
    noam surpris "Ah ! Mais arrête de me secouer comme ça ! Je t'écoute !"
    lysa blase "Ah ouais ? Parce qu'à te voir fixer le plafond, j'avais un sérieux doute."
    $ unlock_succes("succes009")
    return
