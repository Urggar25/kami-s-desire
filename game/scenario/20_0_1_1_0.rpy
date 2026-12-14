# =============================================================================
# JOUR 20 — Route 0_1_1
# Réécriture complète
# =============================================================================

default j20_iris_qte_success = False
default j20_knife_choice = None
default j20_kael_depart_choice = None


# Mise en scène spécifique à la révélation de Kael au J20.
# Le zoom est appliqué au sprite seul afin de garder la salle des Goumi lisible.
transform j20_kael_approach(z=1.0):
    # Le point d'ancrage est placé autour du visage de Kael.
    # Ainsi le visage reste dans le cadre pendant que le zoom
    # fait progressivement sortir le bas du corps par le bas.
    xpos 0.5
    xanchor 0.5
    ypos 0.27
    yanchor 0.17
    zoom z


label _20_0_1_1_0_REVEIL:

    $ cafeteria_food_level = "null"
    $ current_period = "Nuit"
    $ current_day = 20
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    # À compter du J20, la Mara visible dans cette route est son double.
    # Le sprite conserve les bras/expressions habituels, seul le corps change.
    $ mara_dg_body_locked = True
    $ noam_has_juliette_drawing = False
    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_light("night")

    $ unlock_gallery_image("bg_cg040")
    scene bg_cg040 at adaptive_fullscreen
    $ flashlight_on(pattern=0)
    play music kd_ost("music_panic", "music_fear") fadein 1 fadeout 0.6 volume 0.7 if_changed
    $ danger_on()

    "Je braque la lampe vers l'ouverture du conduit. Je ne vois rien d'autre que la grille entrouverte."

    noam peur "Qui est là ?" id j20_reveil_silence_noam

    "Je n'obtiens aucune réponse. Je jette un dernier regard à Mara. Il faut que j'aille chercher Iris."

    "Je recule, puis je cours."

    play sound "audio/sfx_duct_scrape.wav" volume .44
    scene bg_conduit_reseau at adaptive_fullscreen with vpunch
    $ flashlight_on(pattern=4)

    "Je remonte dans le réseau avec la lampe dans une main et le couteau dans l'autre. Mon épaule cogne contre la tôle. Je continue."
    think "Va chercher les autres."

    stop sound fadeout .3
    $ flashlight_off()
    $ kd_set_sensory("pain")
    scene bg_chambre at adaptive_fullscreen with dissolve

    "Je sors de la grille trop vite et tombe à genoux dans ma chambre."

    "Je regarde le couteau dans ma main."

    think "Pose-le."
    "Je me relève avec."

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_200
    play sound "audio/sfx_run.mp3" volume .48
    scene couloir_dortoir at adaptive_fullscreen with dissolve

    "Je traverse le dortoir. Une porte s'ouvre sur mon passage ; je ne m'arrête pas."

    stop sound fadeout .3
    scene couloir_cafeteria at adaptive_fullscreen with dissolve

    $ current_period = "Matin"
    $ kd_set_light()
    $ kd_set_sensory()
    $ cam_reset(t=0.0)
    scene bg_cafeteria at adaptive_fullscreen with vpunch

    stop music fadeout 0.5
    stop music fadeout 0.25

    "La porte frappe le mur."

    $ showGroup([
        ("noam", "desespoir", 0.05),
        ("lysa", "surpris", 0.18),
        ("ryn", "surpris", 0.31),
        ("tomas", "surpris", 0.44),
        ("elen", "surpris", 0.57),
        ("iris", "surpris", 0.70),
        ("kael", "surpris", 0.83),
        ("sael", "surpris", 0.96),
    ])

    $ cam_reset(t=0.0)
    call cutin("noam", expr="desespoir", color="#ff2e55") from _call_kd_cutin_20_noam
    noam desespoir "{shout}MARA EST MORTE !{/shout}"
    stop music fadeout .45

    "Une chaise racle violemment le sol. Ryn se lève et Elen lâche son gobelet sur la table."
    play sound "audio/sfx_thud.mp3" volume .28
    call reactions([("ryn", "surpris"), ("elen", "choque"), ("iris", "inquiet"), ("kael", "peur")]) from _call_kd_reactions_20_mara
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", hold=0)

    $ kd_direct.shot("reaction", "ryn", hold=0)
    ryn surpris "Quoi ?" id j20_cafeteria_ryn_quoi

    noam desespoir "Dans la salle des Goumi ! Je viens de la trouver sur la table de maintenance."

    $ kd_direct.shot("close", "elen", hold=0)
    elen peur "Non... Attends, tu parles bien de Mara ?"

    noam "Oui. Je l'ai appelée, je l'ai secouée, elle réagissait pas..."

    $ kd_direct.shot("close", "ryn", hold=0)
    ryn colere "Mais QU'EST-CE QUI S'EST PASSÉ ?! Qui lui a fait ça ?"

    with hpunch

    $ kd_direct.shot("reaction", "elen", hold=0)
    "Elen porte une main à sa bouche. Elle essaie de dire quelque chose, mais les larmes lui montent aux yeux avant qu'elle puisse terminer sa phrase."

    elen triste "Mais je lui ai parlé hier soir... Elle allait bien..."

    "Elle éclate en sanglots. Lysa se lève aussitôt et la prend par les épaules."

    $ kd_direct.two_shot("lysa", "elen", duration=.35)
    lysa triste "Elen, assieds-toi. On va aller voir ce qui s'est passé, d'accord ?"

    kael inquietude "Dans la salle des Goumi ? Mais comment elle aurait pu entrer là-dedans ?"

    iris inquiet "Noam, regarde-moi. Pourquoi t'as un couteau dans la main ?"

    "Je baisse les yeux. J'avais complètement oublié que je le tenais encore."

    $ kd_direct.shot("close", "noam", hold=0)
    noam inquiet "Je l'avais pris parce que j'entendais quelque chose dans les conduits. Je lui ai rien fait."

    ryn colere2 "Attends, t'as trouvé Mara morte et tu débarques ici avec un couteau ?!"

    sael raison "Ryn, laisse Iris lui parler."

    iris inquiet "Tu as vérifié son pouls ? Est-ce qu'elle respirait ?"

    noam desespoir "J'ai regardé aux deux poignets. Je sentais rien. Sa poitrine bougeait pas."

    "Tomas se lève à son tour, renversant presque sa chaise."

    tomas stress "Il faut qu'on y aille tout de suite ! Si elle est encore en vie, on peut peut-être..."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris determine "Je vais prendre ma trousse. Noam, montre-moi où elle est."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    play sound "audio/sfx_door.mp3" volume .2
    "Elen essaie de se lever à son tour, mais Lysa la retient. Des pas arrivent derrière moi."

    mara neutre "Où est qui ?"

    stop sound fadeout .3
    $ horror_audio_cut(duration=0.52, restore_volume=0.70)
    $ unlock_gallery_image("bg_cg044")
    $ hideGroup()
    scene bg_cg044 at adaptive_fullscreen with signal_stutter
    $ cam_move(fx=0.67, fy=0.44, z=1.13, t=5.5)

    "Je me retourne."
    $ doppelganger_reveal(screamer=False, duration=0.86, restore_volume=0.70, show_smile=False)

    "Mara est dans l'encadrement de la porte. Elle regarde tour à tour Elen, Ryn et le couteau que je tiens."

    mara mefiant "Qu'est-ce qui se passe ? Pourquoi Elen pleure ?"

    $ cam_reset(t=0.25)
    $ danger_off()
    scene bg_cafeteria at adaptive_fullscreen with memory_rip

    # Tous les représentants présents restent visibles pendant la confrontation.
    $ showGroup([
        ("noam", "desespoir", 0.04),
        ("lysa", "inquiet", 0.155),
        ("ryn", "colere", 0.27),
        ("tomas", "surpris", 0.385),
        ("elen", "triste", 0.50),
        ("iris", "inquiet", 0.615),
        ("kael", "inquietude", 0.73),
        ("sael", "mefiant", 0.845),
        ("mara", "mefiant", 0.96),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", hold=0)

    "Elen relève la tête. Elle reste bouche bée quelques secondes, puis quitte sa chaise et se précipite vers Mara."

    $ kd_direct.two_shot("elen", "mara", duration=.35)
    elen triste "Mara ! Putain, Mara..."

    "Elle la serre dans ses bras en continuant de pleurer. Mara garde les bras levés, complètement perdue."

    mara surpris "Mais qu'est-ce que t'as ?"

    $ kd_direct.shot("close", "noam", hold=0)
    noam peur "Ne la touche pas !"

    "Ma voix fait sursauter Elen. Ryn se tourne vers moi et frappe la table du plat de la main."

    $ kd_direct.two_shot("ryn", "noam", duration=.35)
    ryn colere2 "{shout}TU TE FOUS DE NOTRE GUEULE ?!{/shout}"

    with hpunch

    noam desespoir "Non ! Je viens de la voir, je te jure que—"

    $ kd_direct.shot("close", "ryn", hold=0)
    ryn colere2 "Regarde-la ! Elle est juste devant toi ! Tu trouves ça drôle de nous raconter des conneries pareilles ? Regarde Elen, bordel !"

    $ kd_direct.shot("reaction", "elen", hold=0)
    elen triste "Ryn..."

    noam inquiet "Mais il y avait quelqu'un sur la table, je l'ai touchée, c'était elle !"

    $ kd_direct.two_shot("mara", "elen", duration=.35)
    mara stress "Tu lui as dit que j'étais morte ?"

    "Elen recule un peu et s'essuie les joues. Je tente de lui expliquer, mais Ryn ne me laisse pas finir."

    $ kd_direct.two_shot("ryn", "noam", duration=.35)
    ryn colere "Tu veux quoi, Noam ? Qu'on panique tous avec toi ? Elle est vivante ! Arrête, c'est pas drôle !"

    noam desespoir "J'essaye pas de vous faire une blague ! Je sais pas comment elle peut être ici, mais je vous jure que..."

    $ kd_direct.shot("isolate", "noam", hold=0)
    "Je regarde les autres en espérant que quelqu'un me vienne en aide. Tomas baisse les yeux. Kael me fixe sans rien dire. Elen reste agrippée au bras de Mara."

    $ investigation_add("mara_vivante")

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa inquiet "Ryn, ça suffit. Laisse-le poser son couteau avant de lui hurler dessus."

    iris reflexion "Noam, écoute-moi. Tu dis que tu as vu quelqu'un qui avait le visage de Mara, et que tu as essayé de la réveiller. C'est bien ça ?"

    noam inquiet "Oui. Mais c'était pas juste quelqu'un qui lui ressemblait... J'ai pris son pouls. Elle était froide, Iris."

    mara colere "Eh bah désolée, mais moi je suis bien là ! J'ai passé la nuit dans ma chambre, et je viens juste d'arriver."

    "Je cherche quelque chose à lui répondre. Rien de ce que je pourrais dire n'expliquerait pourquoi elle est debout devant moi."

    sael raison "On peut vérifier la salle. Ça nous évitera de continuer à nous accuser sans savoir ce qui s'est passé."

    $ kd_direct.shot("close", "noam", hold=0)
    noam desespoir "Oui. Venez avec moi, je vous montrerai exactement où elle était."

    iris determine "D'abord, tu poses le couteau."

    "Je le pose lentement sur une table, manche tourné vers l'extérieur."

    iris reflexion "J'y vais. Kael, tu viens avec nous ?"

    kael inquietude "Oui. Je peux vous aider à retrouver le passage."

    ryn colere "Moi aussi. Je veux voir ce qu'il nous raconte depuis tout à l'heure."

    iris desaccord "Non. Il y a assez de monde dans ces conduits à trois. Reste ici avec Elen."

    $ kd_direct.two_shot("ryn", "mara", duration=.35)
    "Ryn serre les mâchoires, puis s'écarte. Elen ne lâche toujours pas Mara."

    mara stress "Et si y'a rien, Noam ?"

    "Je la regarde. J'aimerais pouvoir lui répondre, mais je n'arrive même plus à être certain de ce que je devrais lui dire."

    noam desespoir "Elle était là..."

    "Iris se tourne vers Kael pour lui parler. Je profite de ce moment pour reprendre le couteau sur la table et le glisser dans ma poche. Après ce que j'ai vu cette nuit, je n'arrive pas à me résoudre à repartir sans lui."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    jump _20_0_1_1_SALLE_GOUMI


label _20_0_1_1_SALLE_GOUMI:

    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    $ flashlight_on()

    # Vue subjective : les voix restent audibles, sans sprite debout.





    "Iris rampe derrière moi. Kael ferme la marche."

    iris inquiet "T'es sûr du chemin ?"

    noam determine "Oui. Encore deux bifurcations."

    kael inquietude "Tu étais venu jusque-là tout seul cette nuit ?"

    noam agace "Oui."

    kael doute "Avec ton couteau."

    noam colere "Je sais à quoi ça ressemble. J'entendais quelqu'un, personne me croyait... J'y suis allé."

    kael doute "D'accord."

    "Quelques minutes plus tard, je reconnais enfin la grille qui donne sur la salle."

    noam determine "C'est ici."

    "Je descends le premier sans attendre les autres."

    $ hideGroup()
    $ cam_reset(t=0.0)
    scene bg_salle_goumi_cachee at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "determine", 0.18),
        ("iris", "inquiet", 0.50),
        ("kael", "inquietude", 0.82),
    ])
    $ kd_direct.begin("horror", auto=False)
    $ kd_direct.shot("wide", hold=0)

    "Je saute dans la salle et braque la lampe vers la table."

    stop music fadeout .45
    pause 1.0

    noam panne "..."

    "{cps=10}Elle est vide.{/cps}"
    pause .45

    "Je regarde la table d'à côté. Puis le sol."

    noam peur "Non..."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris inquiet "Noam ?"

    noam peur "Elle était là."

    $ kd_direct.shot("close", "noam", hold=0)
    "Je m'approche de la table et passe ma main sur la surface métallique."

    noam colere "Là ! Sur le dos, la tête de ce côté !"

    kael inquietude "Il n'y a rien."

    noam colere "Merci, j'avais remarqué."

    "Je regarde sous la table, derrière les deux Goumi, puis dans les espaces de rangement ouverts sous l'établi."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris reflexion "Noam, arrête. Si quelqu'un a déplacé un corps, il l'a pas rangé dans un tiroir."

    noam colere "Donc tu admets que quelqu'un a pu le déplacer ?"

    iris agace "Je dis que fouiller au hasard sert à rien."

    noam desaccord "Vous pensez que j'ai tout inventé."

    iris inquiet "Je pense surtout que tu dors presque plus et que t'es terrifié. Ça veut pas dire que tu mens."

    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("close", "noam", hold=0)
    noam colere "Arrêtez tous avec ça ! J'étais fatigué, oui. Mais je l'ai touchée, putain ! J'ai pas inventé ça !"

    kael inquietude "Maintenant, elle est vide."

    $ kd_direct.shot("reaction", "kael", hold=0)
    "Je me retourne brutalement vers lui."

    noam colere "Tu veux dire quoi par là ?"

    kael doute "Qu'on est venus vérifier. Et qu'il n'y a personne."

    $ kd_direct.two_shot("noam", "kael", duration=.35)
    noam colere "Tu crois que je mens ?"

    kael doute "Je crois que tu l'as vue. Mais avec M16, ça ne prouve pas qu'elle était là."

    "Je ne réponds pas."

    noam desespoir "Je l'ai vue..."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    iris triste "Je sais."

    noam colere "Ne me parle pas comme si j'étais malade."

    iris inquiet "Alors arrête de nous parler comme si on était contre toi."

    "Je fais un pas vers elle, plus par frustration que par intention réelle. Le manche du couteau accroche le bord de ma poche ; il m'échappe avant que je puisse le retenir."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    play sound sfx_drop

    "Le couteau glisse sur le métal."

    "Je baisse les yeux."

    pause .25
    noam surpris "..." id j20_couteau_silence_noam

    iris peur "Ne le ramasse pas."

    noam desaccord "Je le ramasse, c'est tout."

    iris determine "Non. Tu le laisses par terre et on remonte."

    noam colere "Tu crois vraiment que je vais vous attaquer ?"

    iris determine "Là, je crois que tu réfléchis plus. Recule."

    noam colere "J'en ai marre qu'on décide de tout à ma place !"

    "Je me penche malgré elle."

    iris colere "Noam, ne fais pas ça."

    play sound "audio/sfx_metal_clank.mp3" volume .25
    "Je referme ma main sur le manche et me redresse."

    noam agace "Voilà. Maintenant on remonte."

    "Iris ne bouge pas."

label _20_0_1_1_IRIS_CONFRONTATION:

    # Point de reprise de la roadmap : juste avant le choix qui sépare les routes.
    scene bg_salle_goumi_cachee at adaptive_fullscreen
    $ showGroup([
        ("noam", "inquiet", 0.22),
        ("iris", "determine", 0.52),
        ("kael", "inquietude", 0.82),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("iris", "noam", duration=.35)

    iris determine "Pose-le."

    "Je regarde Iris, puis le couteau."

    "Je pourrais simplement ouvrir la main."
    $ kd_direct.shot("reaction", "noam", hold=0)

    "Ça devrait être facile."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ kd_ending_checkpoint("j20_knife")
    # Une seule route jouable : poursuivre sans afficher de faux choix.
    if cc_option_status("_20_0_1_1_LACHER_COUTEAU", "doppelganger_routes") != "available" and cc_option_status("_20_0_1_1_GARDER_COUTEAU", None) == "available":
        $ j20_knife_choice = "keep"
        jump _20_0_1_1_GARDER_COUTEAU

    menu (screen="critical_choice", noam_expr="hesitation", cc_targets={"Lâcher le couteau":{"label":"_20_0_1_1_LACHER_COUTEAU","pack":"doppelganger_routes"},"Garder le couteau":{"label":"_20_0_1_1_GARDER_COUTEAU"}}):
        "Que faire du couteau ?"

        "Lâcher le couteau":
            $ j20_knife_choice = "drop"
            jump _20_0_1_1_LACHER_COUTEAU

        "Garder le couteau":
            $ j20_knife_choice = "keep"
            jump _20_0_1_1_GARDER_COUTEAU


label _20_0_1_1_GARDER_COUTEAU:
    $ j20_knife_choice = "keep"
    scene bg_salle_goumi_cachee at adaptive_fullscreen
    $ showGroup([
        ("noam", "colere", 0.22),
        ("iris", "colere", 0.52),
        ("kael", "inquietude", 0.82),
    ])
    $ danger_on()
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.two_shot("iris", "noam", duration=.35)

    noam colere "Non. Je le garde."

    iris colere "Noam..."

    noam colere "Je vais attaquer personne. Je veux juste pas rester désarmé pendant que quelqu'un se balade dans les murs."

    $ kd_direct.shot("close", "iris", hold=0)
    "Elle avance d'un pas."

    noam inquiet "Iris, reste où tu es."

    iris determine "Pose-le et je recule."

    noam colere "Arrête de me parler comme à un débile !"

    $ kd_direct.shot("medium", "noam", hold=0)
    "Je lève le bras, simplement pour lui faire signe de reculer."

    "Je n'ai pas le temps de terminer mon geste."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ flashlight_off()
    scene bg_salle_goumi_cachee at adaptive_fullscreen with vpunch

    "Iris attrape mon poignet, tourne sur elle-même et me fait perdre l'équilibre avec une facilité qui me laisse à peine le temps de comprendre ce qu'elle vient de faire."

    $ unlock_gallery_image("bg_cg052")
    scene bg_cg052 at adaptive_fullscreen with vpunch

    noam surpris "Qu'est-ce que—?!"

    $ j20_iris_qte_success = False
    python:
        j20_iris_trace_steps = [
            {"path_type": "curve_left", "time_limit": 1.20, "wait_time": 0.28, "tolerance": 30, "max_errors": 1, "anchor_x": 760, "anchor_y": 620, "start_radius": 70},
            {"path_type": "s_curve", "time_limit": 1.05, "wait_time": 0.24, "tolerance": 27, "max_errors": 1, "anchor_x": 1120, "anchor_y": 620, "start_radius": 66},
            {"path_type": "curve_right", "time_limit": 0.92, "wait_time": 0.20, "tolerance": 24, "max_errors": 1, "anchor_x": 820, "anchor_y": 620, "start_radius": 62},
            {"path_type": "arc", "time_limit": 0.80, "wait_time": 0.16, "tolerance": 22, "max_errors": 1, "anchor_x": 1020, "anchor_y": 650, "start_radius": 58},
        ]

    $ danger_off()
    $ cam_reset(t=0.0)
    $ kd_ending_checkpoint("j20_qte")
    call trace_qte_sequence(
        j20_iris_trace_steps,
        "bg_cg052",
        start_zoom=1.0,
        zoom_step=0.065,
        show_tutorial=False
    ) from _call_trace_qte_sequence_j20_iris
    $ j20_iris_trace_result = _return

    $ danger_on()
    if j20_iris_trace_result["success"]:
        jump _20_0_1_1_IRIS_QTE_REUSSITE

    jump _20_0_1_1_IRIS_QTE_ECHEC


label _20_0_1_1_LACHER_COUTEAU:
    if not kd_dlc_unlocked("doppelganger_routes"):
        call screen kd_dlc_locked_notice
        jump _20_0_1_1_IRIS_CONFRONTATION

    $ cam_reset(t=0.0)
    $ danger_off()

    "Je garde le manche serré une seconde de plus, puis j'ouvre la main."

    play sound sfx_drop
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("iris", "noam", duration=.35)
    stop music fadeout .45

    "Le couteau tombe entre nous et glisse sur le sol métallique."

    noam fatigue "Voilà."

    "Iris ne répond pas."

    "Elle regarde ma main vide."

    noam inquiet "Ça va ?"

    iris colere "Non."

    noam surpris "..."

    $ kd_direct.shot("close", "iris", hold=0)
    iris colere "Non, ça va pas, espèce d'abruti."

    noam inquiet "Iris..."

    "Elle s'approche."

    iris fatigue "Bouge pas."

    noam hesitation "Je bouge pas."

    $ kd_direct.two_shot("iris", "noam", duration=.35)
    "À la place, ses bras passent autour de moi."

    noam surpris "..."

    "Pendant une seconde, je reste complètement raide."

    "Iris serre plus fort."

    noam gene "Euh..."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris triste "Ferme-la deux secondes."

    "Alors je ferme la bouche."

    iris fatigue "J'ai cru que t'allais vraiment faire une connerie."

    noam inquiet "Je voulais pas te faire de mal."

    iris fatigue "Je sais."

    "Elle répond tout de suite."

    iris triste "C'est justement ça le pire."

    noam fatigue "..."

    iris triste "Je savais que tu voulais pas. Mais je savais plus ce que t'allais faire."

    "Je baisse les yeux."

    $ kd_direct.shot("reaction", "noam", hold=0)
    noam fatigue "Moi non plus."

    "Kael détourne la tête."

    noam fatigue "Désolé."

    iris fatigue "Ouais."

    noam hesitation "C'est tout ?"

    iris blase "Tu voulais quoi ? Un discours ?"

    "Un rire nerveux m'échappe."

    iris colere "T'as intérêt à pas me refaire un truc pareil."

    noam fatigue "Je vais essayer."

    iris colere "Non. Tu vas pas essayer."

    $ kd_direct.two_shot("noam", "iris", duration=.35)
    noam fatigue "D'accord. Je vais pas recommencer."

    "Elle finit par me lâcher et recule juste assez pour me regarder."

    iris inquiet "Et maintenant on remonte."

    "Je hoche la tête."

    "Mon regard tombe une dernière fois sur le couteau."

    $ kd_direct.shot("reaction", "kael", hold=0)
    "Il est resté au milieu de la salle."

    "Je pourrais le reprendre."

    "Je ne le fais pas."

    kael inquietude "On devrait y aller."

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    $ flashlight_on(pattern=2)

    "Iris avance devant. Kael ferme la marche. Personne ne parle."

    think "J'ai vu Mara sur cette table."

    think "Je l'ai vue."

    think "Mais Mara était dans la cafétéria. Vivante."

    think "M16."

    "Je serre les dents."

    think "Le corps était faux ? Le souvenir ? Ou Mara..."

    "Je bloque la pensée avant même de la terminer."

    iris inquiet "Noam ?"

    noam fatigue "Ça va."

    iris blase "Tu sais que t'es vraiment mauvais pour mentir ?"

    noam fatigue "Je réfléchis."

    iris blase "Justement."

    "Elle ralentit pour rester à ma hauteur."

    iris fatigue "T'es pas obligé de trouver une réponse maintenant."

    noam inquiet "Demain on part."

    iris fatigue "Je sais."

    noam inquiet "Si le corps était réel, demain c'est trop tard."

    "Iris ouvre la bouche, mais ne répond pas."

    "Cette fois, même elle n'a rien à me proposer."

    $ flashlight_off()
    $ cam_reset(t=0.0)
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(3.0,1.2) with dissolve
    $ flashlight_off()

    "Nous ressortons enfin du conduit dans ma chambre."

    "Je m'assois au bord du lit. Mes jambes tremblent encore."

    $ showGroup([
        ("noam", "fatigue", 0.22),
        ("iris", "inquiet", 0.52),
        ("kael", "doute", 0.82),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("iris", "noam", duration=.35)

    iris inquiet "Je vais prévenir les autres qu'on a rien trouvé."

    noam desaccord "Dis pas que j'ai inventé le reste."

    iris colere "J'ai pas dit ça."

    noam fatigue "Je sais."

    $ kd_direct.shot("medium", "iris", hold=0)
    iris fatigue "Je vais juste leur dire qu'il n'y avait plus de corps. C'est la seule chose qu'on sait."

    "Elle hésite une seconde avant de sortir."

    iris determine "Et tu restes ici."

    noam blase "Oui, maman."

    iris colere "Je suis sérieuse."

    noam fatigue "Moi aussi. Enfin... oui. Je reste là."

    $ kd_direct.leave("iris", fast=True)
    "Elle me lance encore un regard méfiant, puis ouvre la porte."

    iris reflexion "Kael ?"

    kael doute "J'arrive."

    stop sound fadeout .3
    "Iris sort."

    play sound sfx_door

    "Kael, lui, ne bouge pas tout de suite."

    noam fatigue "Tu peux y aller."

    kael doute "Ouais."

    $ kd_direct.two_shot("kael", "noam", duration=.35)
    "Il regarde la grille ouverte derrière nous."

    kael doute "Je voulais juste..."

    "Il s'arrête."

    noam reflexion "Quoi ?"

    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call play_stat_dialogue("j20") from _call_play_stat_dialogue_19
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("kael", "noam", duration=.35)

    kael doute "Non, rien."

    noam reflexion "Kael."

    "Il inspire doucement par le nez."

    kael inquietude "Je peux te poser une question ?"

    noam calme "Vas-y."

    kael doute "C'est un peu... enfin, c'est pas vraiment lié à tout ça."

    noam blase "Vu la journée, ça changera pas grand-chose."

    "Il esquisse un sourire, mais il disparaît presque aussitôt."

    kael inquietude "Si demain la navette arrive..."

    "Il marque une pause."

    kael doute "Et que quelqu'un resterait coincé ici..."

    "Ses yeux quittent les miens."

    kael doute "Tu monterais quand même dedans ?"

    noam surpris "..."

    noam reflexion "Pourquoi tu me demandes ça ?"

    kael inquietude "J'en sais rien."

    "Il passe une main derrière sa nuque."

    kael doute "Je pensais au départ. À demain. Et puis..."

    "Il s'interrompt encore."

    kael doute "Laisse tomber. C'était une question con."

    noam reflexion "Non."

    "Il relève les yeux."

    noam reflexion "C'est juste... précis."

    kael inquietude "Ouais."

    "Un silence passe."

    kael inquietude "Alors ?"

    $ kd_direct.end()
    $ cam_reset(t=0.0)
label _20_0_1_1_KAEL_QUESTION:

    # Second point de bifurcation majeur de la route "lâcher le couteau".
    # Le joueur choisit sans savoir ce que Kael cherche réellement à résoudre.
    $ j20_knife_choice = "drop"
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([
        ("noam", "reflexion", 0.30),
        ("kael", "doute", 0.70),
    ])
    $ cam_reset(t=0.0)
    $ kd_ending_checkpoint("j20_kael")
    menu (screen="critical_choice", noam_expr="reflexion", cc_targets={"Je monte dans la navette.":{"label":"_20_0_1_1_KAEL_PARTIR","pack":"doppelganger_routes"},"Je reste s'il y a encore une chance de le sortir.":{"label":"_20_0_1_1_KAEL_RESTER","pack":"doppelganger_routes"}}):
        "Si demain la navette arrive... mais que quelqu'un reste coincé ici ?"

        "Je monte dans la navette.":
            $ j20_kael_depart_choice = "leave"
            $ kd_direct.end()
            $ cam_reset(t=0.0)
            jump _20_0_1_1_KAEL_PARTIR

        "Je reste s'il y a encore une chance de le sortir.":
            $ j20_kael_depart_choice = "stay"
            $ kd_direct.end()
            $ cam_reset(t=0.0)
            jump _20_0_1_1_KAEL_RESTER


label _20_0_1_1_KAEL_PARTIR:
    if not kd_dlc_unlocked("doppelganger_routes"):
        call screen kd_dlc_locked_notice
        jump _20_0_1_1_IRIS_CONFRONTATION

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "kael", duration=.35)

    noam reflexion "Je monte."

    kael surpris "..."

    noam hesitation "Enfin... si j'ai vraiment aucun moyen de le sortir."

    kael doute "Même en sachant qu'il reste ici ?"

    noam reflexion "Rester avec lui ne changera rien. On sera juste deux à être coincés."

    "Il regarde le sol quelques secondes."

    kael inquietude "Ouais..."

    $ kd_direct.shot("reaction", "kael", hold=0)
    kael doute "Je vois."

    noam inquiet "T'avais quelqu'un en tête ?"

    kael surpris "Non."

    "La réponse sort un peu trop vite."

    kael doute "Non, personne. Je... je me demandais juste."

    noam reflexion "D'accord."

    "Il hoche la tête, comme s'il venait de prendre une décision qui n'a rien à voir avec moi."

    $ kd_direct.end()
    jump _20_0_1_1_LACHER_FIN_JOURNEE


label _20_0_1_1_KAEL_RESTER:
    if not kd_dlc_unlocked("doppelganger_routes"):
        call screen kd_dlc_locked_notice
        jump _20_0_1_1_IRIS_CONFRONTATION


    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "kael", duration=.35)
    noam reflexion "Je reste."

    kael surpris "Tu resterais ?"

    noam calme "S'il reste une chance de le sortir, oui."

    kael inquietude "Même si tu risques de rater la navette ?"

    noam hesitation "Je vais pas rester ici pour toujours juste pour faire le héros. Mais partir alors que je peux encore faire quelque chose ? Non."

    "Kael baisse légèrement les yeux."

    $ kd_direct.shot("close", "kael", hold=0)
    kael doute "Même si c'est pas... quelqu'un que tu connais vraiment ?"

    noam reflexion "Ça change quoi ?"

    kael doute "..."

    noam calme "S'il est coincé et que je peux l'aider, j'essaie. Si c'est impossible... c'est autre chose."

    "Kael reste silencieux longtemps."

    $ kd_direct.shot("reaction", "noam", hold=0)
    kael inquietude "D'accord."

    noam surpris "D'accord ?"

    kael doute "Ouais. C'est juste..."

    "Il cherche ses mots."

    kael doute "Je voulais savoir."

    noam inquiet "Tu me fais un peu flipper, là."

    kael sourire "Désolé."

    "Son sourire est petit. Presque gêné."

    "Mais son regard, lui, reste ailleurs."

    $ kd_direct.end()
    jump _20_0_1_1_LACHER_FIN_JOURNEE


label _20_0_1_1_LACHER_FIN_JOURNEE:

    $ current_period = "Soir"

    "Kael finit par rejoindre Iris dans le couloir."

    $ kd_direct.leave("kael", fast=True)
    play sound sfx_door

    $ hideGroup()

    "La porte se referme. Je reste assis sur le lit, les mains posées entre mes genoux."

    scene black with dissolve
    pause 0.6

    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.5 fadeout 0.6 volume 1.0 if_changed

    "Des heures plus tard, je n'ai toujours rien compris."
    think "Mara est vivante. J'ai vu son corps. Les deux ne peuvent pas être vrais."
    think "Sauf si M16 a encore touché à ma mémoire."

    noam fatigue "Putain."

    "Je me laisse tomber sur le dos. Demain, la navette doit arriver."
    "La question de Kael me revient."

    if j20_kael_depart_choice == "leave":
        think "Ça fera juste deux personnes coincées au lieu d'une."
    else:
        think "S'il reste une chance de le sortir..."

    think "Pourquoi il voulait savoir ça ?"

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ flashlight_off()
    $ danger_off()
    stop music fadeout 1.5

    call show_chapter_title("Fin du chapitre 6", "Chapitre 6 — Derrière les murs") from _call_show_chapter_title_22
    call end_day("21") from _call_j20_dropknife_end_day_21

    if j20_kael_depart_choice == "stay":
        jump _21_0_1_1_0_0_REVEIL

    jump _21_0_1_1_0_1_REVEIL


label _20_0_1_1_IRIS_QTE_ECHEC:
    if not kd_dlc_unlocked("doppelganger_routes"):
        call screen kd_dlc_qte_retry
        jump _20_0_1_1_GARDER_COUTEAU


    $ unlock_gallery_image("bg_cg047")
    $ cam_reset(t=0.0)
    scene bg_cg047 at adaptive_fullscreen with dissolve

    "Le couteau tombe. J'essaie de me dégager, mais Iris garde mon bras bloqué contre la table."

    iris colere "Arrête de bouger !"

    noam colere "Lâche-moi !"

    iris colere "Je te lâche dès que tu te calmes !"

    noam colere "Je suis calme !"

    kael inquietude "Non. Là, t'es pas calme."

    "Je force pour me relever. Iris change d'appui et me déséquilibre encore."
    "Son poing arrive sur le côté."

    show bg_cg047 at adaptive_fullscreen, kd_sensory_focus(5.0,1.2)
    play sound "audio/sfx_thud.mp3" volume 0.95
    call impact_fx("critical", direction="left") from _call_impact_fx_13

    "Un choc sec me frappe à la tempe."

    "Mes jambes se dérobent immédiatement."

    noam panne "..."

    "J'entends Iris m'appeler, puis Kael lui répondre quelque chose que je ne comprends déjà plus."

    "Tout devient noir avant même que je touche complètement le sol."

    $ cam_reset(t=0.0)
    $ flashlight_off()
    $ kd_polish_reset()
    scene black with dissolve
    $ danger_off()

    stop music fadeout 1.0

    pause 2.0

    jump _20_0_1_1_INFIRMERIE
    # Durée : 1m15


label _20_0_1_1_IRIS_QTE_REUSSITE:
    $ unlock_succes("succes043")
    $ kd_ending_checkpoint("replay_free_grille")

    $ j20_iris_qte_success = True

    "Je baisse l'épaule au moment où Iris verrouille mon bras. Sa prise glisse."
    "Elle revient aussitôt. J'évite son coude et récupère mon poignet."

    iris colere "Arrête de bouger !"

    noam colere "Arrête de m'attaquer !"

    "Elle tente encore de saisir mon bras. Je recule contre la table, le couteau toujours serré dans ma main."

    noam inquiet "Iris, stop !"

    iris colere "Alors lâche-le !"

    noam inquiet "Je vais le poser ! Arrête de me sauter dessus !"

    iris colere "Tu dis ça depuis tout à l'heure !"

    "Elle attrape mon avant-bras à deux mains."

    noam colere "Lâche-moi !"

    iris colere "Lâche le couteau !"

    "Je tire mon bras vers moi. Elle tire dans l'autre sens."

    "Pendant une seconde, personne ne gagne."

    kael inquietude "Ça suffit !"

    "Iris change brusquement d'appui."

    "Son pied accroche le bord de la table."

    iris surpris "Merde—"

    scene bg_salle_goumi_cachee at adaptive_fullscreen with vpunch
    play sound sfx_drop

    "Son poids part vers moi. Quelque chose s'arrête net."

    pause 0.6

    $ unlock_gallery_image("bg_cg053")
    scene bg_cg053 at adaptive_fullscreen, kd_cg_frame(0.5,0.47,1.0,1.08,2.5) with dissolve

    stop music fadeout .45
    "Iris ne bouge plus."

    noam panne "..."

    "Sa main est toujours refermée sur mon poignet."

    "Je baisse les yeux."

    "Le couteau est entre nous."

    "Une partie de la lame a disparu dans son ventre."

    noam peur "Iris..."

    "Elle baisse les yeux à son tour."

    iris panne "..."

    iris fatigue "T'es... sérieux... ?"

    noam desespoir "J'ai pas fait exprès. Putain, Iris, j'ai pas fait exprès !"

    "Je lâche immédiatement le manche."

    iris peur "Non !"

    "Sa voix me coupe."

    iris peur "Touche pas... laisse-le."

    noam peur "D'accord. Je touche pas."

    "Ses jambes commencent à lâcher."

    "Je la rattrape comme je peux et l'accompagne au sol."

    noam desespoir "Kael ! Va chercher Sael ! Maintenant !"

    "Aucune réponse."

    # La CG reste importante pour la blessure d'Iris, puis on revient
    # explicitement dans la salle pour isoler Kael à l'écran.
    $ cam_reset(t=0.0)
    scene bg_salle_goumi_cachee at adaptive_fullscreen with memory_rip
    $ hideGroup()
    hide iris
    hide noam
    hide kael

    $ renpy.music.set_volume(0.34, delay=1.0, channel="music")

    play music kd_ost("music_panic", "music_fear") fadein 1.4 fadeout 0.6 volume 0.48 if_changed
    show kael neutre at j20_kael_approach(0.96) with dissolve
    pause 1.0

    show kael doute at j20_kael_approach(1.02) with dissolve
    pause 1.0

    show kael calme at j20_kael_approach(1.08) with dissolve
    pause 1.0

    show kael sourire at j20_kael_approach(1.14) with dissolve

    noam colere "KAEL !"

    show kael sourire at j20_kael_approach(1.23) with Dissolve(0.25)

    "Il ne répond pas. Il me regarde seulement, parfaitement immobile, comme s'il attendait que je comprenne tout seul."

    noam colere "Mais bouge, putain !"

    show kael taquin at j20_kael_approach(1.34) with Dissolve(0.22)

    "Ses lèvres remontent un peu plus."

    noam panne "..."

    show kael joie at j20_kael_approach(1.46) with Dissolve(0.20)

    "Je connais le sourire de Kael."

    "Celui-là, non."

    noam inquiet "Kael... ?"

    show kael sourire at j20_kael_approach(1.60) with Dissolve(0.18)

    "Il fait un pas vers nous."

    noam colere "Qu'est-ce que tu fous ? Va chercher quelqu'un !"

    show kael taquin at j20_kael_approach(1.76) with Dissolve(0.16)

    "Encore un pas."

    iris fatigue "Kael..."

    show kael joie at j20_kael_approach(1.94) with Dissolve(0.14)

    "J'essaie de me relever sans lâcher Iris."

    noam inquiet "Reste où tu es."

    show kael sourire at j20_kael_approach(2.15) with Dissolve(0.12)

    "Son visage prend maintenant presque tout mon champ de vision."

    $ renpy.music.set_volume(0.08, delay=0.45, channel="music")
    pause 0.35

    show kael taquin at j20_kael_approach(2.38) with Dissolve(0.10)
    pause 0.55

    $ horror_audio_cut(duration=0.30, restore_volume=0.0)
    $ doppelganger_reveal(screamer=True, duration=0.88, restore_volume=0.0, show_smile=False)

    noam peur "..."

    noam peur "T'es pas Kael."

    hide kael
    scene bg_salle_goumi_cachee at adaptive_fullscreen with vpunch
    play sound "audio/sfx_thud.mp3" volume 0.95

    "Il se jette sur moi."

    "Je lève le bras par réflexe."

    play sound "audio/sfx_thud.mp3" volume 1.0
    call impact_fx("hard", direction="right") from _call_impact_fx_14

    "Il frappe mon poignet contre le bord de la table."

    play sound sfx_drop

    "Le couteau tombe quelque part au sol."

    noam colere "DÉGAGE !"
    call kd_vn_reaction("noam", "colere", "#ff9c55")

    play sound "audio/sfx_thud.mp3" volume 0.90
    call impact_fx("light", direction="left") from _call_impact_fx_15

    "Je lui donne un coup d'épaule et réussis à le repousser."

    "Iris essaie de se redresser derrière moi."

    iris colere "Espèce de..."

    "Kael pivote vers elle."

    noam peur "IRIS, NON !"

    scene bg_salle_goumi_cachee at adaptive_fullscreen with vpunch

    "Elle essaie de le frapper."

    "Son bras part trop lentement."

    play sound "audio/sfx_thud.mp3" volume 1.0
    call impact_fx("brutal", direction="right", blood="screen") from _call_impact_fx_16

    "Kael lui donne un coup sec au visage."

    play sound "audio/sfx_drop.mp3" volume 0.72

    "Iris retombe contre le sol."

    noam desespoir "IRIS !"

    "Je me jette sur lui."

    "Je n'arrive même pas jusqu'à son épaule."

    play sound "audio/sfx_thud.mp3" volume 1.0
    scene bg_salle_goumi_cachee at adaptive_fullscreen with dissolve
    call impact_fx("critical", direction="left") from _call_impact_fx_17

    "Quelque chose me frappe derrière la tête."

    play sound "audio/sfx_tinnitus.wav" volume 0.48

    "Je sens plus mes jambes."

    noam panne "..."

    "Je tombe."

    "La dernière chose que je vois, c'est Kael qui se penche vers moi."

    show kael sourire at j20_kael_approach(1.38) with creep_diss

    "Il sourit encore."

    pause 0.5

    $ cam_reset(t=0.0)
    scene black with suffocation_cut
    stop music fadeout 0.25
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")

    pause 1.5

    # L'édition gratuite se termine sans dévoiler le laboratoire ni l'origine
    # des doubles. Le joueur peut prolonger l'épilogue avec le pack installé.
    # Le noir se prolonge après la perte de conscience.
    stop sound fadeout .4
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    $ danger_off()
    pause 1.5

    "Dans le noir, un bruit métallique résonne tout près de moi."
    "Il y a quelqu'un d'autre dans cette pièce."
    "J'essaie de bouger, mais je n'y arrive plus."
    "Puis j'entends une voix."
    "Elle est bizarrement familière."
    "Et après ça, plus rien."

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ flashlight_off()
    $ danger_off()
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    $ roadmap_complete("ending_doppelganger_revelation")
    $ kd_ending_record("free_grille")
    call screen kd_ending_reached(ending_id="free_grille", button_text=("CONTINUER" if kd_dlc_unlocked("doppelganger_routes") else None))
    $ _ending_screen_closed = _return

    if kd_dlc_unlocked("doppelganger_routes"):
        call screen kd_dlc_extend_j20
        if _return:
            jump kd_dlc_la_peau_des_autres
    return


label _20_0_1_1_INFIRMERIE:

    $ current_period = "Après-midi"

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ kd_set_sensory("pain")
    scene bg_infirmerie at adaptive_fullscreen, kd_sensory_focus(7.0,1.5) with fade
    play music audio.music_anxiety fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je reviens à moi avec une douleur sourde sur le côté de la tête. Pendant quelques secondes, je reste complètement immobile, incapable de remettre les événements dans l'ordre."

    "Puis j'ouvre les yeux et reconnais le plafond de l'infirmerie."

    think "Iris."

    "Je tente de porter une main à ma tempe, mais mon bras ne bouge presque pas."

    noam inquiet "Qu'est-ce que..."

    "Une sangle maintient mon poignet au bord du lit. L'autre bras est attaché de la même manière, et mes chevilles le sont aussi."

    noam colere "Non, mais vous êtes sérieux ?!"

    play sound "audio/sfx_metal_creak.mp3" volume .2
    "Je tire une première fois dessus. Rien ne cède."

    noam colere "Hé ! Il y a quelqu'un ?!"

    "Aucune réponse."

    noam colere "Sael ?! Iris ?!"

    "Je recommence, plus fort."

    noam colere "Détachez-moi !"

    "J'attends. Personne n'ouvre."

    show bg_infirmerie at adaptive_fullscreen, kd_sensory_pain
    "Je me débats encore quelques secondes avant que la douleur dans ma tête m'oblige à arrêter."

    noam fatigue "Putain..."

    "Je reste allongé, essoufflé, à fixer le plafond."

    think "Le corps n'était plus là."

    "C'est la seule chose qui compte."

    think "Quelqu'un l'a déplacé."

    "Je ferme les yeux et revois la salle exactement comme cette nuit : la lampe qui passe sur les Goumi, la table, les cheveux de Mara, son visage."

    think "Je ne peux pas avoir inventé tout ça."

    "Mais plus les minutes passent, plus une autre idée revient malgré moi."

    think "M16."

    noam desaccord "Non..."

    "Je secoue légèrement la tête et le regrette immédiatement."

    think "Pas encore."

    "Je refuse de recommencer à douter de chacun de mes souvenirs dès que quelque chose ne colle pas."

    "Je tire de nouveau sur les sangles."

    noam colere "Quelqu'un peut venir, bordel ?!"

    "Toujours rien." id j20_infirmerie_toujours_rien

    $ cam_reset(t=0.0)
    $ kd_set_sensory()
    menu:
        "Rester immobile ou examiner la pièce ?"

        "Balayer l'infirmerie du regard":
            $ _j20_infirmerie_points = []
            jump _20_0_1_1_OBSERVER_INFIRMERIE

        "Garder des forces":
            think "Tirer au hasard ne fera que resserrer les sangles. Je dois attendre une occasion."
            jump _20_0_1_1_ATTENTE_INFIRMERIE


label _20_0_1_1_OBSERVER_INFIRMERIE:

    menu:
        "Que puis-je atteindre du regard ?"

        "Le moniteur" if "moniteur" not in _j20_infirmerie_points:
            $ _j20_infirmerie_points.append("moniteur")
            scene bg_infirmerie at adaptive_fullscreen, kd_cg_frame(.28,.42,1.0,1.07,1.5) with dissolve
            "Le moniteur derrière mon épaule affiche mon rythme cardiaque, mais une seconde courbe reste figée sous la mienne. Elle porte la même heure de réveil."
            think "Pourquoi il y a une seconde courbe ?"
            jump _20_0_1_1_OBSERVER_INFIRMERIE

        "Les sangles" if "sangles" not in _j20_infirmerie_points:
            $ _j20_infirmerie_points.append("sangles")
            scene bg_infirmerie at adaptive_fullscreen, kd_cg_frame(.50,.75,1.0,1.06,1.5) with dissolve
            "Je cesse de tirer et suis la sangle jusqu'au bord du lit. La boucle n'est pas médicale : quelqu'un l'a remplacée par une fermeture de caisse, serrée à la main."
            think "Ce n'est pas un protocole automatique. Quelqu'un a pris le temps de m'attacher."
            jump _20_0_1_1_OBSERVER_INFIRMERIE

        "La porte" if "porte" not in _j20_infirmerie_points:
            $ _j20_infirmerie_points.append("porte")
            scene bg_infirmerie at adaptive_fullscreen, kd_cg_frame(.77,.46,1.0,1.06,1.5) with dissolve
            play sound "audio/sfx_door.mp3" volume .12
            "Sous la porte, une ombre coupe brièvement la lumière du couloir. Elle s'arrête lorsque je retiens ma respiration, puis repart sans entrer."
            noam inquiet "Je sais que vous êtes là."
            "Je n'entends plus les pas."
            jump _20_0_1_1_OBSERVER_INFIRMERIE

        "Arrêter d'observer" if len(_j20_infirmerie_points) >= 1:
            if len(_j20_infirmerie_points) == 3:
                $ unlock_succes("succes044")
            jump _20_0_1_1_ATTENTE_INFIRMERIE


label _20_0_1_1_ATTENTE_INFIRMERIE:

    "J'appelle jusqu'à avoir la gorge sèche, puis je me tais."
    "Chaque fois que je ferme les yeux, je revois Mara sur la table."

    scene bg_infirmerie at adaptive_fullscreen with dissolve
    pause 1.2

    jump _20_0_1_1_LYSA_SAEL


label _20_0_1_1_LYSA_SAEL:

    $ current_period = "Soir"

    scene bg_infirmerie at adaptive_fullscreen with dissolve

    play sound sfx_door

    "La porte s'ouvre enfin."

    $ showGroup([("lysa", "blase", 0.32), ("sael", "neutre", 0.72)])




    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("lysa", "sael", duration=.35)

    lysa inquiet "Iris nous a dit que t'étais réveillé. On voulait entendre ta version avant que les autres décident de ce qu'on allait faire."

    noam colere "Alors détache-moi. Ça fait combien de temps que je suis là ?"

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa reflexion "Quelques heures. Iris nous a expliqué ce qui s'est passé dans la salle des Goumi."

    noam colere "Elle m'a frappé et vous m'avez attaché. Vous pourriez au moins commencer par me laisser m'asseoir."

    $ kd_direct.shot("close", "lysa", hold=0)
    "Lysa s'approche du lit et regarde les sangles à mes poignets. Elle hésite à y toucher, puis jette un coup d'œil à Sael."

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa fatigue "Je vais le dire sans me foutre de toi : t'as déconné. Tu débarques avec un couteau, Mara est devant toi, puis Iris te demande de laisser la lame au sol et tu la ramasses."

    noam desaccord "Je ne voulais attaquer personne."

    lysa fatigue "Je sais."

    noam surpris "Alors pourquoi je suis attaché ?"

    lysa fatigue "Parce qu'Iris savait pas ce que t'allais faire après. Moi non plus."

    noam colere "J'étais pas hors de contrôle. J'étais énervé parce que personne ne m'écoutait."
    noam fatigue "Bon. Vous voulez une explication ? Alors écoutez jusqu'au bout."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    call refutation_run("j20_defense")
    if _return[0] == "success":
        $ unlock_succes("succes045")
        call play_noam_interupt
        noam raison "Je peux vous montrer où j'ai trouvé le corps. C'est au moins un point qu'on peut vérifier."
    else:
        lysa fatigue "Je te crois quand tu dis avoir eu peur. Mais ça ne suffit pas à expliquer le couteau."

    scene bg_infirmerie at adaptive_fullscreen
    $ showGroup([("lysa","fatigue",.32),("sael","neutre",.72)])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("lysa", "sael", duration=.35)
    lysa fatigue "Je te crois quand tu dis que t'as vu Mara. Mais tu peux pas nous demander d'agir comme si elle était morte alors qu'elle est debout devant nous."

    noam colere "Je te demande pas de me croire sur parole ! Je veux juste que tu admettes qu'il y a quelque chose qui colle pas !"

    sael raison "Personne ne dit le contraire."

    "Je tourne la tête vers Sael, qui est restée près de la porte."

    noam agace "Alors détache-moi."

    sael neutre "Non." id j20_infirmerie_sael_non
    $ kd_direct.shot("medium", "sael", hold=0)

    noam colere "Pourquoi ?"

    sael neutre "Parce que tu viens de te réveiller, que tu cries et que tu tires encore sur les sangles."

    noam colere "Parce que je suis attaché !"

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa blase "C'est sûr qu'attaché comme ça, il va être très détendu."

    noam colere "Ça t'amuse ?!"

    lysa fatigue "Non. C'est justement pour ça que je plaisante."

    "Sa réponse me coupe une seconde."

    "Lysa détourne légèrement le regard avant de reprendre."

    lysa fatigue "Tu nous fais peur, Noam. Pas parce qu'on pense que tu vas nous planter dès qu'on te détache. Parce qu'on te regarde t'enfoncer depuis plusieurs jours et que tu refuses d'admettre que tu ne tiens plus debout."

    noam desespoir "Je tiens très bien debout. Enfin, quand Iris ne m'assomme pas."

    lysa taquin "Tu vois ? C'était presque drôle. Il reste de l'espoir."

    noam colere "Je suis sérieux."

    lysa fatigue "Moi aussi."

    "Je prends une longue inspiration. J'essaie de parler moins fort, mais ma colère revient dès que je repense à la table vide."

    noam reflexion "Écoutez. Cette nuit, Mara était sur la table. Quand je suis revenu, le corps avait disparu. Entre les deux, quelqu'un est entré."

    sael mefiant "Ou ton souvenir est faux."

    noam colere "Je savais que t'allais dire ça."

    $ kd_direct.shot("close", "sael", hold=0)
    sael raison "Parce que c'est possible."

    noam colere "C'est pratique. Depuis M16, tout ce qui vous arrange pas devient un faux souvenir."

    sael raison "J'ai pas dit ça. Je dis juste qu'on peut pas écarter l'idée parce qu'elle te fait peur."

    noam inquiet "Ce qui me fait peur, c'est que quelqu'un se balade dans les murs pendant qu'on discute."

    lysa reflexion "Et qui serait ce quelqu'un ?"

    noam agace "J'en sais rien."

    lysa blase "Voilà."

    noam colere "Non, justement ! C'est pas 'voilà' ! Le fait que je sache pas qui c'est ne veut pas dire qu'il n'existe pas."

    "Je tire brusquement sur les sangles, plus fort que je ne le voulais."

    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("medium", "sael", hold=0)
    sael mefiant "Noam."

    noam colere "Quelqu'un connaissait cette salle ! Il a déplacé le corps et demain il peut partir avec nous !"

    sael inquiet "Noam, arrête. Tu vas te faire mal."

    noam colere "ARRÊTEZ DE ME DIRE DE ME CALMER !"

    stop music fadeout .45
    $ kd_direct.shot("close", "sael", hold=0)
    play sound "audio/sfx_paper.mp3" volume .22
    "Sael ouvre immédiatement le petit meuble à côté du lit et en sort une seringue encore emballée."

    noam surpris "..." id j20_infirmerie_seringue_silence

    sael neutre "Noam, je veux pas te faire ça. Mais si tu continues à te débattre, je vais devoir te rendormir. Tu vas te blesser."

    noam inquiet "Tu plaisantes ?"

    sael neutre "Non."

    $ kd_direct.shot("reaction", "lysa", hold=0)
    lysa blase "Pour une fois, je te conseille vraiment de la croire."

    "Je regarde la seringue, puis Sael. Elle n'a même pas besoin de hausser le ton."

    "Je relâche lentement mes bras."

    $ kd_direct.two_shot("lysa", "sael", duration=.35)
    noam hesitation "D'accord... D'accord, je me calme."

    sael calme "Bien."

    "Elle garde tout de même la seringue à portée de main."







    "Je respire plus lentement. Cette fois, je fais réellement l'effort de ne pas crier."

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "sael", hold=0)
    noam raison "Je vous demande même plus de croire que Mara est morte. Juste... admettez qu'il y a quelqu'un ici qui en sait beaucoup plus que nous."

    "Lysa ne répond pas immédiatement."

    noam raison "Quelqu'un connaissait ces conduits avant nous. Si le corps était réel, il l'a déplacé pendant que j'étais parti."

    sael mefiant "Tu parles d'un traître."

    noam determine "Oui."



    noam determine "Il y a un traître parmi nous."

    $ kd_direct.shot("close", "lysa", hold=0)
    lysa reflexion "Tu as un nom ?"

    noam fatigue "Non."

    lysa reflexion "Un indice qui désigne quelqu'un ?"

    noam fatigue "Non."

    lysa fatigue "Tu vois bien le problème. Si on commence à regarder tout le monde comme un traître à moins de vingt-quatre heures du départ, on va finir par s'entretuer tout seuls."

    noam desaccord "Et si on ne fait rien, on peut partir avec cette personne demain."

    sael raison "Peut-être."

    $ kd_direct.shot("reaction", "lysa", hold=0)
    noam agace "Tu vois ? Même toi tu l'envisages."

    sael raison "J'envisage tout. Ça veut pas dire que je vais pointer quelqu'un du doigt sans la moindre preuve."

    "Je ferme les yeux. Elles comprennent rien. Ou alors elles comprennent très bien et elles veulent juste pas me suivre là-dedans."

    noam fatigue "Faites seulement attention. C'est tout ce que je vous demande."

    lysa fatigue "Ça, je peux le faire."

    "Sa réponse est moins moqueuse."

    lysa fatigue "Mais toi, tu restes ici. Plus de conduits, plus de chasse au cadavre et plus de couteau."

    $ kd_direct.two_shot("lysa", "sael", duration=.35)
    noam colere "Tu dis ça comme si c'était une habitude."

    lysa taquin "Une fois suffit largement."

    "Elle s'approche encore et remet correctement la couverture qui avait glissé pendant que je me débattais."

    noam surpris "..."

    lysa fatigue "Et avant que tu recommences : non, je ne te détache pas. J'ai envie de te retrouver vivant demain, même si tu fais absolument tout pour rendre ça compliqué."

    "Je la regarde sans savoir quoi répondre."

    noam inquiet "Lysa..."

    lysa blase "Quoi ?"

    noam inquiet "Si tu entends quelque chose cette nuit, derrière une grille ou dans un mur... ne va pas voir toute seule."

    "Elle me fixe quelques secondes, puis soupire."

    lysa sourire "D'accord."

    noam inquiet "Je suis sérieux."

    lysa sourire "Moi aussi. Si quelqu'un rampe derrière ma chambre, je réveille toute la station."

    sael neutre "Nous devrions y aller."

    $ kd_direct.shot("wide", hold=0)
    noam inquiet "Attendez."

    sael neutre "Quoi encore ?"

    noam inquiet "Vous allez vraiment me laisser ici ?"

    lysa blase "Oui."

    noam colere "Attaché ?"

    lysa blase "Tu progresses vite."

    noam colere "Lysa..."

    $ kd_direct.shot("close", "lysa", hold=0)
    lysa fatigue "Dors, Noam. Pour une fois, essaie juste de ne rien résoudre pendant quelques heures."

    "Sael ouvre la porte."

    noam inquiet "Et le traître ?"

    sael mefiant "S'il existe, il sera encore là quand tu te réveilleras."

    noam inquiet "C'est justement ce qui m'inquiète."

    "Elles échangent un regard, mais aucune ne répond."

    $ kd_direct.leave("lysa", fast=True)
    $ kd_direct.leave("sael", fast=True)
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()

    play sound sfx_door

    "La porte se referme derrière elles."

    jump _20_0_1_1_FIN


label _20_0_1_1_FIN:

    $ current_period = "Nuit"
    $ kd_set_light("night")

    scene bg_infirmerie at adaptive_fullscreen with dissolve
    play music audio.music_despair fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    "Je reste seul dans l'infirmerie, toujours attaché au lit."
    call KD_EXTRA_J20_ELEN from _call_kd_extra_j20_elen

    "Je fixe la porte après le départ de Lysa et Sael."
    think "Mara sur la table. Mara dans la cafétéria. Puis plus de corps."
    think "Quelqu'un a fait disparaître ce que j'ai vu."

    noam fatigue "..." id j20_fin_silence_noam

    show bg_infirmerie at adaptive_fullscreen, kd_cg_frame(.55,.42,1.0,1.045,2.2)
    "Je ferme les yeux, puis les rouvre presque aussitôt."

    "Demain, la navette arrivera. Si j'ai raison, le responsable pourra monter avec nous."

    "Je tire une dernière fois, doucement, sur la sangle de mon poignet."

    "Elle ne bouge pas."

    noam inquiet "Génial..."

    "Je regarde la grille d'aération, hors de portée depuis le lit."

    $ kd_polish_reset()
    $ cam_reset(t=0.0)
    $ flashlight_off()
    $ danger_off()
    stop music fadeout 2.0
    call show_chapter_title("Fin du chapitre 6", "Chapitre 6 — Derrière les murs") from _call_show_chapter_title_23
    call end_day("21") from _call_j20_end_day_21
    jump _21_0_1_1_0_REVEIL
