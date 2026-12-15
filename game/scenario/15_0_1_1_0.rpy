init python:
    def j15_restore_kael_history():
        # Les téléportations roadmap recréent le store sans messages précédents.
        # Reconstruire uniquement une conversation qui a déjà eu lieu dans le récit.
        if store.messenger_threads.get("kael"):
            return
        history = [
            ("kael", "T'as entendu Kami ?"),
            ("noam", "Difficile de faire autrement."),
            ("kael", "Je maintiens pour 13h30. Observation."),
            ("kael", "Les archives du jour 8 devraient être accessibles pendant la synchronisation."),
            ("noam", "Tu vas pas au vote ?"),
            ("kael", "Non. Je vais essayer de retrouver ma photo."),
            ("noam", "J'ai pas encore décidé."),
            ("kael", "OK. Préviens-moi si tu changes d'avis."),
            ("kael", "Et les caches tiennent ?"),
            ("noam", "Le mien oui. Kami est ravie."),
            ("kael", "Hahaha. Je vais le dire à Elias."),
            ("kael", "Je suis déjà dans la salle d\u0027observation. C\u0027est quoi le bordel ? Il y a un problème ?"),
        ]
        store.messenger_threads["kael"] = [{"sender": sender, "text": message} for sender, message in history]
        store.messenger_thread_contacts["kael"] = "kael"

label _15_0_1_1_0_REVEIL_CHAMBRE:

    $ cafeteria_food_level = "medium"
    $ current_period = "Matin"
    $ current_day = 15
    $ noam_has_juliette_drawing = False
    $ kd_polish_reset()
    $ kd_set_sensory("fatigue")

    scene bg_cg012 at adaptive_fullscreen, kd_night_cg, kd_sensory_focus(3.0,1.2) with fade
    play music audio.music_sadness fadein 3.0 fadeout 0.6 volume 1.0 if_changed

    "Quand je me réveille, il fait encore sombre dans ma chambre. Je cherche ma tablette sous la couverture et manque de la faire tomber du lit."
    scene bg_chambre at adaptive_fullscreen with dissolve
    "8h03. Je tends le bras vers l'interrupteur et allume la lumière. Le cache qu'Elias m'a donné hier tient toujours devant la caméra."

    "J'ai dû m'endormir habillé. Le col de mon tee-shirt me gêne et j'ai une trace rouge sur le bras à force d'avoir dormi dessus."
    "Je me lève pour boire un peu d'eau. Il reste encore presque six heures avant le vote."

    $ kd_set_sensory()
    play sound "audio/sfx_announce.mp3"
    show screen kami_broadcast_ui
    pause .4
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve

    kami "Bonjour, mes chers représentants ! J’espère que vous avez tous passé une nuit suffisamment reposante pour prendre une décision capable de bouleverser quelques millions de vies."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Le vote du jour aura lieu à 14h précises et concernera l’ouverture totale des archives d’[codex_dialogue_link('archive', 'ARCHIVE')] aux citoyens des districts."
    kami "Oui, oui, je sais ce que vous pensez : enfin un peu de transparence dans ce monde merveilleux !"

    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.12)

    kami "Petit rappel pour ceux qui auraient miraculeusement oublié le Commandement V : toute information diffusée doit actuellement être validée par [codex_dialogue_link('archive', 'ARCHIVE')]."
    $ unlock_dossier_arg("p5_validation")
    kami "Si l’amendement passe, une immense partie des archives historiques, judiciaires et administratives deviendra accessible au public. Si vous échouez, le verrouillage actuel restera en place."

    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)

    kami "Évidemment, certaines personnes découvriront peut-être des choses qu’elles auraient préféré ne jamais savoir. Des mensonges, des décisions honteuses, quelques petits secrets de famille..."
    kami "Mais après tout, vous vouliez donner davantage de liberté aux gens, non ? Ce serait dommage de commencer à avoir peur de la vérité maintenant."

    scene bg_diffusion_amour at adaptive_fullscreen with Dissolve(.12)

    kami "Au fait, certains de nos représentants ont décidé de redécorer mes caméras. Noam ? Tu m'entends ?"
    $ bc_show("noam", "agace")
    noam agace "Malheureusement."
    $ bc_hide()
    pause .2
    kami "Ah, tu es réveillé ! Je distingue à peine le coin de ton lit avec ce machin devant l'objectif. Quelle délicate attention de la part de Kael et Elias."
    $ bc_show("noam", "fatigue")
    noam fatigue "T'as pas besoin de voir mon lit."
    $ bc_hide()
    kami "Non, mais j'entends encore très bien ce que tu dis. On se verra à quatorze heures ?"
    $ bc_show("noam", "agace")
    noam agace "On verra."
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)
    kami "Je prends ça pour un peut-être ! Bonne matinée à tous les autres, aussi."

    hide screen kami_broadcast_ui
    $ release_cam(t=0.0)
    scene bg_chambre at adaptive_fullscreen with dissolve

    "L'annonce se termine. Je regarde la caméra. J'ai un peu envie de lui dire autre chose, mais je ne tiens pas à ce que tout le Conclave en profite."
    "Ma tablette vibre sur le lit."

    play sound "audio/sfx_beep.mp3" volume .20
    call messenger_play("kael", "kael", [
        ("kael", "T'as entendu Kami ?"),
        ("noam", "Difficile de faire autrement."),
        ("kael", "Je maintiens pour 13h30. Observation."),
        ("kael", "Les archives du jour 8 devraient être accessibles pendant la synchronisation."),
        ("noam", "Tu vas pas au vote ?"),
        ("kael", "Non. Je vais essayer de retrouver ma photo."),
        ("noam", "J'ai pas encore décidé."),
        ("kael", "OK. Préviens-moi si tu changes d'avis."),
        ("kael", "Et les caches tiennent ?"),
        ("noam", "Le mien oui. Kami est ravie."),
        ("kael", "Hahaha. Je vais le dire à Elias."),
    ]) from _call_messenger_j15_kael_matin

    "Je laisse la tablette sur le bureau et vais prendre une douche. J'en ressors en me demandant si je vais vraiment avoir le courage de passer à la cafétéria."

    jump _15_0_1_1_0_RATIONS


label _15_0_1_1_0_RATIONS:

    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_sadness fadein 3.0 fadeout 0.6 volume 1.0 if_changed

    "Vers dix heures, je suis de nouveau assis sur mon lit. J'ai passé une bonne partie de la matinée à relire mes notes sans réussir à me concentrer."

    stop music fadeout .25
    play sound "audio/sfx_knock.mp3" volume 0.9

    scene chambre2 at adaptive_fullscreen, kd_cg_frame(.43,.48,1.0,1.065,2.0) with dissolve
    "Trois coups légers frappent soudain à la porte et me font relever la tête."

    noam inquiet "Oui ? Qui est là ?"

    pause .8

    "Personne ne répond."

    noam inquiet "Je sais qu’il y a quelqu’un."

    pause .7
    play sound "audio/sfx_knock.mp3" volume 0.7

    "Deux nouveaux coups, plus faibles cette fois, puis le silence revient."

    noam peur "Vous pouvez répondre, au moins !"

    "J’attends encore quelques secondes, suffisamment longtemps pour comprendre que la personne derrière la porte n’a aucune intention de me parler."
    "Je me lève finalement et ouvre d’un coup."

    # La porte est ouverte : on voit le couloir, pas le bureau.
    play sound sfx_door volume 0.8
    scene couloir_dortoir at adaptive_fullscreen, kd_cg_frame(.5,.48,1.0,1.035,1.4) with dissolve

    "Il n’y a personne dans le couloir. À la place, un gros sac en toile repose contre le mur, rempli de conserves, de barres protéinées, de bouteilles d’eau et de rations emballées."
    "Il y en a beaucoup trop pour un seul repas. Probablement de quoi tenir plusieurs jours sans remettre les pieds à la cafétéria."

    noam hesitation "C’est quoi ce bordel...?"

    "Je jette un regard des deux côtés du couloir, mais celui ou celle qui a déposé le sac a déjà disparu."
    "Sur le dessus, une petite feuille pliée en deux dépasse entre deux paquets."

    play sound "audio/sfx_paper.mp3" volume .30
    "Je la prends."

    pause .2
    "\"Pour que tu puisses rester tranquille.\""

    "Je relis la phrase. Il n'y a pas de nom."

    scene chambre3 at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 1.7 fadeout 0.6 volume 0.55 if_changed
    "Je vérifie le verso. Rien. Je prends le sac et commence à sortir les provisions sur le bureau."
    "Il y a même une petite boîte de biscuits. Je ne sais pas qui a choisi ça, mais je ne vais pas aller frapper à onze portes pour lui demander."
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "J'en ouvre un paquet, puis je retourne près de la porte. Le couloir est toujours vide."
    noam fatigue "Merci, hein..."

    pause 0.7
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 2.0
    scene black with fade
    call show_custom_title("Quelques heures plus tard — 13h25")
    $ current_period = "Après-midi"
    scene bg_chambre at adaptive_fullscreen with fade

    "J'ai mangé deux barres et une bonne partie des biscuits. Le reste est toujours sur mon bureau. Quand je consulte l'heure, je réalise que Kael va bientôt m'attendre."
    "Je prends ma tablette et quitte la chambre. Je déciderai sur place."

    $ release_cam(t=0.0)
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_86
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ current_scene_active = "_15_0_1_1_0_ROUTE_CAFETERIA"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call CORRIDOR_NAVIGATION("dortoir") from _call_nav_j15_cafeteria
    jump _15_0_1_1_0_COULOIR


label _15_0_1_1_0_COULOIR:

    $ current_scene_active = None
    $ corridor_current = "cafeteria"
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein 1.4 fadeout 0.6 volume 0.85 if_changed

    "J'entends Mara avant de tourner au bout du couloir. Elle parle assez fort pour que j'entende aussi Ryn lui répondre."
    mara agace "Mais il est où, Kael ? Il devait être là, non ?"
    ryn fatigue "Cherche pas, je sais déjà ce qu'il va nous sortir."
    tomas raison "Il reste une demi-heure. On n'est pas obligés de partir tous en même temps."
    iris inquiet "Noam ?"

    $ showGroup([
        ("noam", "fatigue"),
        ("mara", "agace"),
        ("iris", "inquiet"),
        ("lysa", "blase"),
        ("tomas", "raison"),
        ("ryn", "colere"),
        ("sael", "mefiant"),
    ], instant=True)
    $ kd_direct.begin("confrontation", auto=True)
    $ kd_direct.two_shot("mara", "noam", duration=.32)

    mara agace "T'écoutes aux portes, maintenant ? Tu peux venir nous parler, tu sais. Ça t'éviterait de passer tes journées à nous regarder de loin."
    noam agace "Je viens littéralement d'arriver. Tu veux que je vous prévienne chaque fois que je passe dans un couloir ?"
    mara colere "Je veux que tu viennes manger avec nous de temps en temps et que t'arrêtes de te barrer dès qu'on ouvre la bouche !"
    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    noam colere "Et pour entendre quoi ? Ryn qui demande à tout le monde si je suis malade ?"
    ryn colere "Hé, tu me lâches avec ça."
    noam colere "Non, justement ! T'avais qu'à venir me parler au lieu de poser tes questions derrière mon dos."
    iris inquiet "Attendez, on n'est pas obligés de recommencer là..."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael mefiant "Noam, si tu avais répondu hier, on aurait peut-être pu discuter."
    noam colere "DISCUTER ?!"
    with hpunch
    noam colere "Ton pote m'a plaqué contre un mur pendant que tu m'envoyais du sel dans la gueule ! Et c'est moi qui sais pas discuter ?!"
    ryn colere "Tu veux qu'on parle de mon ventre, peut-être ? J'essayais de savoir ce qui t'arrivait, moi."
    noam colere "En me plaquant contre un mur ? Me touche plus, Ryn. Je te préviens."
    $ kd_direct.shot("close", "mara", hold=0)
    mara surpris "Attends, quoi ? Elle t'a vraiment jeté du sel dessus ?"
    $ kd_direct.two_shot("iris", "sael", duration=.32)
    $ kd_listen("iris", "sael", "hesitate")
    iris colere "Sael, je t'avais demandé de le laisser tranquille !"
    sael determine "Ce n'est pas ce que tu crois."
    noam colere "Ah bah vas-y, explique-lui ! Je suis curieux d'entendre ta version."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas inquiet "Est-ce qu'on pourrait éviter de faire ça ici ? Il y a une caméra juste au-dessus de nous."
    mara agace "On s'en fout, Tomas, ça fait quinze jours qu'on passe à la télé !"
    $ kd_direct.shot("close", "lysa", hold=0)
    lysa blase "Mara, tu voulais qu'il vienne te parler. Il est là. Laisse-le au moins finir."
    mara colere "Mais je veux pas qu'il vienne nous hurler dessus !"
    noam agace "Alors me saute pas à la gorge dès que tu me vois."

    pause 0.5

    $ kd_direct.profile("debate")
    $ kd_direct.two_shot("iris", "noam", duration=.32)
    iris inquiet "Tu vas où, au fait ? Tu viens au Conclave ?"
    noam reflexion "J'allais vers l'Observation. Kael m'attend."
    $ kd_direct.two_shot("ryn", "noam", duration=.32)
    ryn colere "Bien sûr ! Il manquait plus que lui. Vous comptez encore nous planter tous les deux ?"
    noam colere "J'ai pas dit que je venais pas ! Et arrête de me parler comme si t'étais mon père."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas raison "On va avoir besoin de savoir si vous comptez voter, quand même. Si vous avez quelque chose à faire, vous pouvez peut-être le faire après."
    noam agace "J'ai essayé d'avoir des réponses après le dernier vote. Ça m'a bien réussi."
    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara colere "Tu nous as traités de traîtres, Noam. Arrête de faire comme si c'était nous qui avions commencé."
    noam colere "Et alors ?! Ça vous donne le droit de décider ce que je peux faire de mes journées ?"

    $ kd_direct.shot("wide", hold=0)
    "Nyra arrive du côté du dortoir, sa tablette ouverte."
    $ showGroup([("noam","agace"), ("mara","agace"), ("iris","inquiet"), ("lysa","blase"), ("sael","mefiant"), ("nyra","raison"), ("ryn","colere"), ("tomas","raison")], instant=True)
    $ kd_direct.begin("debate", auto=True)
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Ryn, arrête de crier. On vous entend de l'autre couloir."
    ryn agace "Demande-lui s'il compte voter, tiens."
    $ kd_direct.two_shot("nyra", "noam", duration=.32)
    nyra raison "Noam, tu connais le texte. Si tu veux t'abstenir, c'est ton droit. Mais viens le dire toi-même, au lieu de laisser les autres parler pour toi."
    noam agace "Je vous dois pas un compte rendu de ce que je fais avec Kael."
    nyra raison "Je ne t'en demande pas un. Je te demande de prendre une décision avant qu'on entre dans la salle."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris inquiet "Vous pourriez lui laisser cinq minutes, non ?"
    mara agace "Il a eu trois jours."

    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    play sound "audio/sfx_beep.mp3" volume .3
    stop music fadeout .6
    "Ma tablette vibre dans ma poche."
    call messenger_play("kael", "kael", [
        ("kael", "Je suis déjà dans la salle d'observation. C'est quoi le bordel ? Il y a un problème ?"),
    ], objective_text="Lire le message de Kael") from _call_messenger_j15_kael_couloir
    $ release_cam(t=0.0)
    $ kd_direct.begin("intimate", auto=True)
    $ kd_direct.shot("close", "noam", hold=0)
    "Je range ma tablette et relève la tête. Je pourrais suivre les autres et aller voter. Kael n'aurait qu'à m'attendre, ou à se débrouiller sans moi."

    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    jump _15_0_1_1_0_CHOIX_VOTE


label _15_0_1_1_0_CHOIX_VOTE:

    $ roadmap_set_current("critical_choice_j15_vote")
    $ kd_ending_checkpoint("j15_archive_choice")

    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Participer au vote": {"label": "_15_0_1_1_0_PARTICIPER_VOTE"}, "Rejoindre Kael": {"label": "_15_0_1_1_0_ROUTE_KAEL"}}):
        "Qu'est-ce que je fais ?"
        "Participer au vote":
            jump _15_0_1_1_0_PARTICIPER_VOTE
        "Rejoindre Kael":
            jump _15_0_1_1_0_ROUTE_KAEL


label _15_0_1_1_0_PARTICIPER_VOTE:
    jump j15_vote_archive_begin


label _15_0_1_1_0_ROUTE_KAEL:
    $ roadmap_complete("critical_choice_j15_vote")
    $ roadmap_set_current("j15_kael_route")
    $ j15_archives_open = True

    $ kd_direct.begin("confrontation", auto=True)
    $ kd_direct.shot("close", "noam", hold=0)
    noam determine "Je vais retrouver Kael. Faites votre vote sans moi."
    $ kd_direct.shot("close", "mara", hold=0)
    mara colere "Putain, Noam..."
    noam colere "Et arrête de me regarder comme ça. Je sais très bien ce que je fais."
    $ kd_direct.two_shot("iris", "noam", duration=.32)
    iris inquiet "Noam, attends..."
    noam fatigue "Pas maintenant, Iris."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Très bien. Tomas, on y va."
    $ kd_direct.leave("nyra", fast=True)
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    "Elle repart sans attendre que Ryn ait fini de protester. Iris reste une seconde de plus, puis suit les autres."
    $ showGroup([("noam","fatigue",.32),("iris","inquiet",.68)], instant=True)
    $ kd_direct.begin("intimate", auto=True)
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    $ kd_direct.leave("iris", fast=True)
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    $ current_scene_active = "_15_0_1_1_0_ROUTE_OBSERVATION"
    $ kd_polish_reset()
    call CORRIDOR_NAVIGATION("cafeteria") from _call_nav_j15_observation
    $ current_scene_active = None
    jump _15_0_1_1_0_RENCONTRE_KAEL


# Montage subjectif : aucune réplique réelle ni progression des minijeux.
# Les fragments ne sont pas des indices consultables dans l'historique.
transform kd_j15_memory_blur(amount=62, shift=0, scale=1.17):
    subpixel True
    xalign 0.5 yalign 0.5
    blur amount
    zoom scale
    xoffset shift
    yoffset -12
    # Pulsation continue de la mise au point, sans retour à une image nette.
    linear 0.055 blur (amount + 20) xoffset (-shift) yoffset 18 zoom (scale + 0.045)
    linear 0.075 blur (amount - 6) xoffset (shift * 0.6) yoffset -15 zoom (scale + 0.015)
    repeat

transform kd_j15_memory_smile:
    xalign 0.5 yalign 0.5
    alpha 0.0
    zoom 0.94
    linear 0.055 alpha 0.85 zoom 1.06
    linear 0.105 alpha 0.36 zoom 1.15

screen kd_j15_memory_montage():
    modal True
    zorder 950
    default tick = 0

    # 56 ticks de 80 ms : 4,48 secondes nominales.
    timer 0.08 repeat True action If(tick >= 55, Return(), SetScreenVariable("tick", tick + 1))
    key "dismiss" action NullAction()
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "skip" action NullAction()
    key "fast_skip" action NullAction()
    key "game_menu" action NullAction()
    key "hide_windows" action NullAction()

    add Solid("#04060a")
    if tick < 45:
        # Plans de 80 à 160 ms ; aucun flash blanc ni retour à pleine luminosité.
        # Les deux fragments spéciaux sont volontairement très brefs.
        if 27 <= tick < 29:
            fixed:
                xysize (1920, 1080)
                at kd_j15_memory_blur(42, 18, 1.12)
                add Solid("#030407")
                add "images/effects/doppelganger_eyes.svg" at kd_j15_memory_smile
                add "images/effects/doppelganger_smile.svg" at kd_j15_memory_smile
            add Solid("#020408") alpha 0.57
        elif 35 <= tick < 37:
            fixed:
                xysize (1920, 1080)
                at kd_j15_memory_blur(78, -42, 1.20)
                add "bg_cg033":
                    xysize (1920, 1080)
                    fit "cover"
            add Solid("#030509") alpha 0.77
        elif 29 <= tick < 33:
            # Une très courte interruption, comme une perte de perception.
            add Solid("#04060a")
        else:
            $ phase = tick % 4
            $ shot = (tick // 2) % 4
            $ bg = ("bg_observation", "bg_chambre", "bg_cg041", "bg_observation")[shot]
            fixed:
                xysize (1920, 1080)
                at kd_j15_memory_blur((62, 82, 69, 92)[phase], (36, -48, 25, -32)[phase], 1.19)
                add bg:
                    xysize (1920, 1080)
                    fit "cover"
                if shot == 0 or shot == 3:
                    add ("kael " + ("neutre", "reflechit", "inquietude", "colere")[phase]):
                        xalign 0.68 yalign 1.0
                    add ("noam " + ("neutre", "hesitation", "inquiet", "colere")[phase]):
                        xalign 0.30 yalign 1.0
                frame:
                    xpos 95 ypos 825 xsize 1730 ysize 225
                    background Solid("#0b111de8")
                    add Solid("#68849c") xpos 20 ypos 12 xsize 190 ysize 5
                    add Solid("#9aabbc") xpos 24 ypos 50 xsize (1050 + phase * 105) ysize 17
                    add Solid("#8195a9") xpos 24 ypos 90 xsize (730 + phase * 125) ysize 14
                    add Solid("#52687c") xpos 24 ypos 133 xsize (440 + phase * 100) ysize 11
            # Obscurité constante : seules des formes restent perceptibles.
            add Solid("#030509") alpha (0.70 + 0.025 * phase)
    else:
        add Solid("#000000")


label _15_0_1_1_0_RENCONTRE_KAEL:

    # L'animation de porte a déjà été jouée par CORRIDOR_NAVIGATION.
    # Le dernier souvenir de Noam est le franchissement du seuil.
    $ current_period = "Après-midi"
    $ renpy.block_rollback()
    $ kd_direct.end()
    $ kd_polish_reset()
    window hide
    stop music fadeout 0.0
    stop sound fadeout 0.0
    scene black
    play sound "audio/sfx_heartbeat.mp3" loop volume 0.85
    call screen kd_j15_memory_montage
    stop sound fadeout 0.0
    scene black
    $ investigation_forget_j15()
    $ current_period = "Soir"
    $ renpy.block_rollback()
    call end_day("16") from _call_end_day_j15_memory
    $ renpy.block_rollback()
    jump _16_0_1_1_0_REVEIL_CHAMBRE


# Ancien après-midi : conservé pour le travail de réminiscence, hors route normale.
label _15_0_1_1_0_SOUVENIR_ARCHIVE:

    $ current_period = "Après-midi"

    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation") from _call_MAYBE_PLAY_SCRIPTED_DOOR_87
    scene bg_observation at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 2.5 fadeout 0.6 volume 1.0 if_changed

    "Il n’y a personne d’autre que Kael dans la salle d’observation. Je referme la porte derrière moi."

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("kael", "neutre", 0.60),
    ])

    "Kael est assis devant une console, avec deux tasses de café à côté du clavier. Il en pousse une vers moi."
    kael sourire "T'en as pas pris, ce matin ?"
    noam fatigue "J'ai pas quitté ma chambre. Merci."
    "Je bois une gorgée et manque de la recracher."
    noam agace "Putain, c'est froid."
    kael calme "Oui. Je l'ai pris à midi. Je savais pas à quelle heure t'allais venir."
    noam fatigue "T'aurais pu me prévenir avant que je boive."
    kael sourire "Je pensais pas que ça te dérangerait autant."
    "Je pousse la tasse un peu plus loin. Kael fait de la place sur le terminal en déplaçant son propre matériel."
    kael fatigue "Au fait, je vous ai entendus depuis la salle. Même avec la porte fermée. Ça va ?"
    noam agace "Mara m'a engueulé, Ryn aussi. J'ai même pas eu le temps de passer devant la cafétéria."
    kael fatigue "J'ai croisé Ryn hier. Il m'a demandé si j'étais content d'avoir fait perdre les brouilleurs à tout le monde."
    noam colere "Il me casse les couilles. Je lui ai rien demandé, moi."
    kael calme "Ouais, enfin, moi je lui ai quand même fait perdre son brouilleur."
    noam fatigue "C'est pas toi tout seul. Il y a eu un vote."
    kael triste "Il a retenu que moi. Bref, assieds-toi, tu vas me faire mal au cou."
    "Je tire la chaise d'à côté. Le pied accroche un câble et Kael le dégage d'un geste."
    kael reflechit "Pour ton dessin, tu l'avais encore le matin du septième jour ?"
    noam reflexion "Ouais. Le soir, il avait disparu. Pourquoi ?"
    kael calme "Bah, t'as probablement subi la même chose que moi. Autant regarder les deux chambres pendant qu'on a accès aux fichiers."
    noam hesitation "Tu peux ouvrir les deux ?"
    kael reflechit "On verra. Pour la tienne, il me faudra ton accès. Je veux d'abord retrouver ma photo."
    noam reflexion "Vas-y. Je suis pas pressé."
    "Il essaie de retrouver la bonne date. Je reprends ma tasse par habitude, puis la repose sans boire."
    kael fatigue "Je l'avais regardée avant de me coucher. Je la laissais sous mon oreiller, tu sais. J'avais peur de la perdre en la trimballant partout."
    noam inquiet "Tu l'avais jamais montrée à personne d'autre ?"
    kael calme "Si, mais je l'ai pas laissée traîner. Attends, laisse-moi retrouver l'heure."

    call play_stat_dialogue("j15") from _call_play_stat_dialogue_14

    kael reflechit "Je suis rentré vers 19h30. La photo était encore là."
    "Il affiche les ouvertures de porte et fait défiler la liste."
    kael reflechit "Attends, c'est pas le bon jour. Voilà."
    noam reflexion "Il y a écrit aucune ouverture après 19h28."
    kael calme "Ouais. C'est ça qui me fait chier. La photo a pas pu sortir toute seule de ma chambre."
    "On attend que la vidéo se charge. Kael remue sa souris, puis ouvre un autre onglet par erreur."
    noam fatigue "T'as cliqué sur quoi ?"
    kael fatigue "Rien, deux secondes. Ce terminal rame depuis tout à l'heure."
    "Une image apparaît enfin. Je reconnais les meubles de sa chambre, puis le compteur avance jusqu'à 21h17. Quelque chose bouge au bord de l'écran."
    noam surpris "Attends, reviens un peu en arrière."
    kael reflechit "Ouais, j'ai vu."

    stop music fadeout 0.8
    pause 0.7

    jump _15_0_1_1_0_VIDEO_KAEL


label _15_0_1_1_0_VIDEO_KAEL:

    scene bg_observation at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("kael", "neutre", 0.60),
    ])

    "Kael ramène la vidéo au début de la séquence. À 21h17, la porte de sa chambre s'ouvre."
    tuto "Utilise la timeline, le ralenti et l'avance image par image. Inspecte directement les zones importantes."
    $ succes_ch5_rewinds = 0
    call investigation_video_run("kael_photo", "bg_chambre", False) from _call_investigation_video_kael

    pause 0.8
    play music audio.music_suspicion fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    kael surpris "Attends, attends. Reviens au moment où il rentre."
    noam inquiet "Là ?"
    kael inquietude "Regarde comment il marche. Regarde bien ses pieds. Je marche pas du tout comme ça !"
    "Il se lève et fait quelques pas devant la console."
    kael inquietude "Tu vois ? Moi, je pose le pied comme ça."
    noam hesitation "Kael..."
    kael colere "Quoi ? Regarde, putain !"
    noam inquiet "Bah si. C'est comme ça que tu marches. Même quand tu viens à la cafétéria, tu fais ce truc avec ton épaule."
    "Kael revient s'asseoir sans répondre. Il relance la séquence et ralentit au moment où l'homme se penche vers son lit."
    kael inquietude "Non, non, touche pas à ça..."
    "Il soulève l'oreiller, récupère la photo de Léa et la tient devant lui pendant un moment avant de la ranger dans sa veste."
    kael colere "TOUCHE PAS À ÇA !"
    with vpunch
    call kd_vn_reaction("kael", "inquietude", "#ff9c55")
    noam inquiet "Kael ! C'est la vidéo..."
    kael fatigue "Je sais ! Laisse-moi regarder !"

    pause 1.0
    "Le personnage sort de la chambre. Kael laisse la vidéo continuer sur le lit vide."
    kael inquietude "Il a fait quoi, là ? Il est resté à la regarder... Pourquoi il fait ça ?"
    noam hesitation "Je sais pas."
    kael colere "Putain, je cherche cette photo depuis une semaine ! J'ai retourné toute ma chambre, j'ai demandé à Elias, j'ai même regardé dans la poubelle de la cafétéria !"
    kael triste "Et c'est moi qui la prends ?"
    "Il ramène la vidéo au passage de la porte."
    kael reflechit "Peut-être que quelqu'un s'est déguisé en moi. Il a pris les mêmes fringues, il a... je sais pas, il a fait un truc avec ses cheveux."
    noam inquiet "Mais enfin, Kael, on est pas dans un jeu vidéo. Un déguisement, même bien fait, tu verrais forcément une différence."
    kael inquietude "Tu peux agrandir son visage ?"
    noam hesitation "Je peux essayer."
    "J'agrandis l'image. Je n'arrive pas à distinguer un seul détail qui me permette de dire que ce n'est pas lui."
    kael colere "C'est bon, arrête !"
    "Il repousse ma main du terminal."
    kael fatigue "Désolé. Je... Je veux voir si le fichier a été modifié."

    jump _15_0_1_1_0_ARCHIVES_CROISEES


label _15_0_1_1_0_ARCHIVES_CROISEES:

    scene bg_observation at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "hesitation", 0.30),
        ("kael", "inquietude", 0.60),
    ])

    "Kael ouvre les contrôles du fichier. Je le laisse faire pendant quelques minutes, mais il revient trois fois à la même page."
    noam inquiet "Tu veux que je tienne quelque chose ?"
    kael fatigue "Non. Il y a rien."
    noam reflexion "Rien comment ?"
    kael reflechit "La source est la bonne. L'heure aussi. Il n'y a pas de retouche enregistrée."
    noam inquiet "Et dans les couloirs ?"
    kael colere "J'ai regardé ! On voit pas cette partie de l'entrée. Attends, pardon, c'est pas contre toi."
    "Il ouvre à nouveau l'image. On distingue la photo dans les mains de l'homme, mais Kael détourne la tête avant même que la séquence reprenne."
    kael triste "Je vais retourner dans ma chambre."
    noam inquiet "Maintenant ?"
    kael fatigue "Ouais. J'ai regardé sous l'oreiller cinquante fois depuis le jour huit. Je vais peut-être regarder une cinquante et unième fois, j'en sais rien."
    noam hesitation "Je viens avec toi ?"
    kael calme "Non, reste. Regarde ton dessin, tant que le terminal est ouvert. Il devrait pas te demander mon code."
    "Il prend sa tasse, puis la repose presque aussitôt."
    kael triste "Si tu vois un truc bizarre, appelle-moi."
    noam raison "Ouais."
    hide kael with dissolve
    stop music fadeout 2.0
    "Il sort. L'image est toujours en pause."

    jump _15_0_1_1_0_CHAMBRE_NOAM_VIDEO


label _15_0_1_1_0_CHAMBRE_NOAM_VIDEO:

    scene bg_observation at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je reste seul devant les écrans après son départ. La vidéo de sa chambre est toujours ouverte et son visage figé me regarde depuis le moniteur."

    "Je laisse passer quelques secondes avant de fermer la vidéo. J'aurais préféré ne pas avoir à regarder la mienne tout de suite."

    "Je ferme son archive et entre mon propre code d’accès."

    think "Jour sept. Je l'avais encore le matin, mais plus quand je suis rentré le soir."

    "Je parcours les images de l'après-midi, pendant que j'étais avec Tomas au canon. Le flux de surveillance apparaît à l'écran avec sa teinte bleutée habituelle."

    "À 14 h 52, la porte s’ouvre."

    tuto "La seconde archive utilise les mêmes commandes. Cette fois, ne suppose rien : vérifie chaque geste."
    call investigation_video_run("noam_room", "bg_cg041", True) from _call_investigation_video_noam

    $ unlock_gallery_image("bg_cg041")
    stop music fadeout 0.15
    play sound "audio/sfx_static.mp3" volume 0.45
    scene bg_cg041 at adaptive_fullscreen with signal_stutter
    $ cam_move(fx=0.57, fy=0.42, z=1.13, t=6.0)

    "Kael entre."

    noam surpris "... Kael ?"

    "Je me penche vers l’écran. Il ne regarde presque pas autour de lui ; il va directement vers le bureau, repère le dessin de Juliette accroché au mur et le retire d’un coup sec."
    "Avant de partir, il jette un coup d'œil en direction de mon lit, puis replie le dessin et ressort."

    "Je reste devant l'écran. Je voudrais rembobiner, mais je n'arrive même pas à bouger la main."

    noam hesitation "Non... attends."

    "Je relance la séquence. Puis encore une fois, plus lentement."

    "Je finis par arrêter la vidéo sur son visage, juste avant qu'il se tourne vers mon lit."

    $ cam_reset(t=0.25)
    scene bg_observation at adaptive_fullscreen with memory_rip

    noam reflexion "C’est lui."

    "Je me rends compte que j’ai toujours le doigt sur le bouton de la souris. Je le retire et me redresse."

    think "Il vient de passer une heure à me dire qu’il ne comprend pas comment il peut apparaître sur une vidéo."
    think "Et pendant tout ce temps, il savait peut-être très bien qu’il était venu dans ma chambre."

    noam colere "Putain..."

    "Je repense à sa façon de me demander de lui faire confiance, à sa photo disparue, à sa peur de passer pour un menteur."

    think "Et s’il m’a raconté tout ça pour me faire regarder ailleurs ?"
    think "Non. Attends. Je ne sais pas encore."

    "Je force la vidéo à revenir sur son visage et cherche quelque chose qui prouverait que ce n’est pas lui. Une coupure, un artefact, n’importe quoi."

    "Je ne trouve rien."

    noam colere "Kael..."

    "Cette fois, je me lève."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_92
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    "Le couloir est presque désert ; le vote doit encore être en cours. Au bout du passage, j’aperçois Kael qui revient vers les dortoirs."

    noam colere "Kael !"

    $ showGroup([
        ("noam", "hesitation", 0.30),
        ("kael", "inquietude", 0.60),
    ])

    "Il se retourne, surpris par mon ton."

    kael surpris "Noam ?"

    "Je le rejoins et m'arrête devant lui. J'ai les poings serrés. Si j'ouvre la bouche tout de suite, je vais lui hurler dessus."

    noam colere "Je viens de regarder les archives de ma chambre."

    "Son visage se ferme légèrement."

    noam colere "Jour sept, à quatorze heures cinquante-deux. J'étais au canon avec Tomas. Tu entres dans ma chambre, tu prends le dessin de Juliette et tu repars."

    kael inquietude "Quoi ?"

    noam colere "Ne me réponds pas 'quoi'. Je t’ai vu."
    kael "Noam, je te jure que—"
    noam colere "Tu viens avec moi."

    "Je lui attrape le bras et l’entraîne vers la salle d’observation. Il résiste juste assez pour me faire comprendre qu’il n’apprécie pas le geste, mais il me suit."

    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation") from _call_MAYBE_PLAY_SCRIPTED_DOOR_93
    scene bg_observation at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "colere", 0.30),
        ("kael", "surpris", 0.60),
    ])

    "Je relance immédiatement la séquence et pointe l’écran."

    noam colere "Regarde."

    "Kael entre dans ma chambre, arrache le dessin de Juliette et repart."

    noam colere "Dis-moi que je vois mal. Dis-moi que c’est pas toi, que le fichier est faux, que n’importe quoi explique ça."
    noam colere "Mais ne me demande pas juste de te croire encore sans rien me donner."

    "Kael fixe l’écran sans répondre. Son visage perd progressivement toute couleur."

    kael triste "... Je ne me souviens pas de ça."

    noam colere "Évidemment."
    kael inquietude "Noam, écoute-moi."
    noam colere "Je t’ai écouté pendant une heure !"
    noam colere "Je t'ai aidé à vérifier ta vidéo ! Et là, je te vois entrer chez moi et prendre le dessin. Tu veux que je pense quoi ?"

    kael fatigue "Je ne savais pas."
    noam colere "Comment je suis censé savoir si c’est vrai ?"

    "Ma voix monte malgré moi. Kael ne répond pas tout de suite, ce qui ne fait qu’alimenter ma colère."

    noam colere "C’était le dessin de ma petite sœur, Kael. Tu sais exactement ce que ça représente, puisque tu viens de passer la journée à chercher une photo de la tienne !"

    "Il baisse les yeux une seconde."

    kael triste "Je sais."

    noam colere "Alors explique-moi."

    jump _15_0_1_1_0_CONFRONTATION_KAEL


label _15_0_1_1_0_CONFRONTATION_KAEL:

    $ current_period = "Soir"

    play music audio.music_anxiety fadein 1.0 fadeout 0.5 volume 1.0 if_changed

    $ showGroup([
        ("noam", "colere", 0.30),
        ("kael", "inquietude", 0.60),
    ])

    noam colere "Je veux juste une réponse claire. Est-ce que tu es entré dans ma chambre cette nuit-là ?"

    kael inquietude "Je ne m’en souviens pas."

    noam colere "C’est pas une réponse !"
    kael fatigue "C’est la seule que j’ai."

    noam colere "Alors où est mon dessin ?"
    kael "Je ne sais pas."
    noam colere "Et ta photo ?"
    kael fatigue "Je ne sais pas non plus."

    think "Je revois les images sur ma tablette. Je ne peux pas le laisser s'en sortir avec trois « je ne sais pas »."
    call refutation_run("j15_kael")
    $ succes_ch5_kael_j15 = (_return[0] == "success")
    if succes_ch5_kael_j15:
        $ unlock_succes("succes034")
        call play_noam_interupt
        noam determine "Kael, j'ai vu la vidéo. Je ne dis pas que je comprends ce qui s'est passé. Mais arrête de faire comme si elle n'existait pas."
    else:
        kael fatigue "Je ne peux pas t'expliquer ce dont je ne me souviens pas."
    "Je fais un pas vers lui. Kael recule légèrement, puis son expression change."
    "Pas brutalement. C’est presque imperceptible : ses épaules se détendent, sa respiration ralentit et quelque chose disparaît de son regard."
    $ horror_audio_cut(duration=0.42, restore_volume=0.78)
    $ horror_music_slow(fadeout=0.25, fadein=0.55)
    $ cam_move(fx=0.60, fy=0.43, z=1.20, t=0.70)

    noam hesitation "... Kael ?"

    "Il relève les yeux vers moi avec un calme qui n’a rien à voir avec celui de quelques secondes plus tôt."
    $ danger_on()

    kael sourire "Noam... lâche un peu prise. Là, tu vas juste te faire du mal."

    "Je fronce les sourcils. Sa voix ressemble à celle de Kael, mais sa manière de poser les mots me donne immédiatement envie de reculer."

    noam inquiet "Qu’est-ce qui te prend ?"

    kael taquin "Rien. Au contraire, je crois qu’il est temps que tu comprennes enfin ce qui se passe."

    noam peur "De quoi tu parles ?"

    "Il sourit un peu plus. Ce n’est pas un sourire que je lui ai déjà vu."
    $ doppelganger_reveal(screamer=False, duration=0.92, restore_volume=0.78)
    # Aucune preuve persistante : Noam perd le souvenir de cette scène.

    kael sourire "Viens avec moi. Je vais tout t’expliquer."

    noam peur "Kael, arrête."

    play sound "audio/sfx_glitch.mp3" volume 1.0
    $ impact(intensity=14, duration=0.35, color="#5cd3ff")
    $ cam_reset(t=0.0)

    scene black with glitch_diss

    "Je n’ai pas le temps de comprendre ce qui vient de changer."

    pause 2.0

    scene bg_laboratoire at adaptive_fullscreen with flash_white
    $ shake(10, 0.25)
    pause 0.2

    scene black with dissolve

    "Une lumière blanche. Une pièce que je ne reconnais pas."

    $ unlock_gallery_image("bg_cg033")
    scene bg_cg033 at adaptive_fullscreen with flash_red
    $ shake(14, 0.30)
    pause 0.2

    scene black with dissolve
    $ danger_off()

    "Puis plus rien."

    $ roadmap_complete("j15_kael_route")
    call end_day("16") from _call_end_day_16
    jump _16_0_1_1_0_REVEIL_CHAMBRE
