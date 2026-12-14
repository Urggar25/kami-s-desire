default j11011_nyra_route_seen = False
default j11011_refutation_result = None

# Sortie lisible de Kael : déplacement latéral avant disparition.
transform j11_kael_depart:
    subpixel True
    xalign 0.56
    yalign 1.0
    alpha 1.0
    xoffset 0
    easein 0.52 xoffset 420 alpha 0.0

label _11_0_1_1_REVEIL_CHAMBRE:
    $ cafeteria_food_level = "low"
    $ current_period = "Matin"
    $ current_day = 11
    $ kd_polish_reset()
    $ kd_set_sensory("fatigue")
    $ j11011_nyra_route_seen = False
    $ noam_has_juliette_drawing = False
    scene black
    play music audio.music_friendship_02 fadein 3.0 fadeout 0.6 volume .7 if_changed
    play sound sfx_heartbeat volume .5

    iris fatigue "Noam ? Hé, tu m'entends ?"
    "Je sens quelque chose de froid sur mon front. J'arrive à ouvrir les yeux, mais j'ai encore du mal à parler."
    iris inquiet "Attends, ne te relève pas."

    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(7.0,1.8) with Fade(.45, .05, .75)
    $ showGroup([("noam", "faible", 0.28), ("iris", "fatigue", 0.72)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    stop sound fadeout 1.2
    noam faible "Iris... ? Qu'est-ce que tu fais là ?"
    iris fatigue "Je t'ai pas laissé dormir tout seul, après ce qui s'est passé hier. Tu te souviens de quelque chose ?"

    $ kd_direct.end()
    $ hideGroup()
    scene bg_cg031 at adaptive_fullscreen, kd_cg_frame(.50,.46,1.0,1.075,3.2) with dissolve
    $ unlock_gallery_image("bg_cg031")
    noam hesitation "On était au Conclave. Sael me parlait, je crois... Après, plus rien."
    iris neutre "Tu es tombé. Heureusement que Sael et Elias étaient juste à côté de toi, sinon tu te serais cogné la tête contre la table."
    noam inquiet "Ah merde. J'ai dormi ici toute la nuit ?"
    iris fatigue "Oui. Tu avais de la fièvre, tu transpirais comme pas possible. Sael est restée un moment avec toi et j'ai pris le relais pour le linge."
    "Elle essore le linge au-dessus du bol. De l'eau tombe sur la couverture."
    iris fatigue "Merde, attends."
    noam sourire "C'est pas grave, elle est déjà trempée."
    iris desaccord "Je l'ai changée cette nuit, justement ! Ne bouge pas, je vais te donner un verre."
    noam fatigue "Je peux m'asseoir ?"
    iris inquiet "Doucement. Prends appui sur moi, là... Oui, comme ça."
    show bg_cg031 at adaptive_fullscreen, kd_cg_frame(.49,.43,1.035,1.09,2.4), kd_sensory_focus(2.5,1.0)
    "Je me redresse, mais j'ai mal derrière les yeux. Je bois quelques gorgées."
    noam faible "Merci. T'as pu dormir un peu, au moins ?"
    iris gene "Oui, enfin... un peu. Je m'étais installée sur la chaise, mais Julian est venu trois fois demander de tes nouvelles. À la troisième, je l'ai engueulé."
    noam sourire "Trois fois ?"
    iris fatigue "Et Ryn est passé aussi. Il m'a demandé si t'étais mort, j'ai dit non et il est reparti. Au moins, lui, il m'a laissée tranquille."
    noam fatigue "Je leur dirai merci quand je pourrai sortir."
    iris determine "Pas maintenant. Bois déjà ton verre."
    stop music fadeout 1.1
    "Je repense au couloir de l'infirmerie. J'avais eu peur avant même de me sentir mal."
    iris inquiet "Qu'est-ce qu'il y a ? Tu as encore mal à la tête ?"
    noam hesitation "Non, c'est... J'essaie de me souvenir d'hier."
    iris neutre "Prends ton temps."

    menu:
        "Lui parler de ce qui s'est passé dans le couloir.":
            jump noam_parle_doppelganger_iris
        "Ne rien lui dire pour le moment.":
            jump noam_garde_secret

    # Durée : 2m15


label noam_parle_doppelganger_iris:
    $ unlock_succes("succes024")
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_friendship_02 fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    $ showGroup([("noam", "fatigue", 0.25), ("iris", "inquiet", 0.75)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    $ kd_listen("noam", "iris", "interest")
    noam hesitation "Avant la réunion, dans le couloir de l'infirmerie, j'ai cru voir quelqu'un. J'ai essayé de lui parler mais il a disparu. Je sais que ça paraît bizarre."
    iris inquiet "Sael m'a dit qu'elle t'avait trouvé là-bas. Tu lui en as parlé ?"
    noam reflexion "Non. J'étais persuadé qu'il y avait quelqu'un, alors j'ai posé des questions aux autres pendant la réunion. Maintenant je suis même plus sûr de ce que j'ai vu."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris neutre "Tu avais déjà de la fièvre à ce moment-là. Ça peut jouer, mais je vais pas te dire que tu as halluciné, j'en sais rien."
    noam fatigue "J'aimerais bien pouvoir vérifier."
    iris determine "D'accord, mais pas tant que tu peux à peine te lever. Et évite de redemander à tout le monde où ils étaient, hier ils comprenaient pas du tout ce que tu leur voulais."
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    noam culpabilite "Ouais. Je me suis un peu emporté."
    iris inquiet "Si tu revois quelque chose ou si tu as un vertige, tu viens me chercher. Même si tu penses que c'est rien."
    noam fatigue "Promis."
    iris desaccord "Je vais te chercher à manger. Tu restes ici, hein."
    $ kd_direct.leave("iris")
    $ kd_direct.end()
    $ hideGroup()
    jump _11_0_1_1_APRES_REVEIL

    # Durée : 1m05


label noam_garde_secret:
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.5 fadeout 0.6 volume 1.0 if_changed
    $ showGroup([("noam", "fatigue", 0.25), ("iris", "inquiet", 0.75)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "iris", "hesitate")
    noam hesitation "Rien, j'essayais de me rappeler comment je suis tombé."
    $ kd_direct.shot("reaction", "iris", hold=0)
    iris reflexion "Tu es sûr ?"
    "Je bois encore un peu. Je n'ai pas envie de lui raconter quelque chose dont je ne suis même pas certain."
    $ kd_direct.shot("medium", "noam", hold=0)
    iris fatigue "Bon, je vais pas insister. Tu as faim ?"
    noam fatigue "Un peu, je crois."
    iris neutre "Je vais chercher quelque chose à la cafétéria. Tu peux garder le verre près de toi, mais n'essaie pas de te lever pour le remplir."
    $ kd_direct.two_shot("noam", "iris", duration=.32)
    noam sourire "Tu me fais livrer le petit-déjeuner au lit ?"
    iris desaccord "N'en profite pas, c'est exceptionnel."
    "Elle s'arrête près de la porte."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris gene "Et si tu veux me parler de ce qui te tracasse, je serai là. Enfin, pas tout le temps, j'ai autre chose à faire aussi."
    noam sourire "D'accord. Merci."
    $ kd_direct.leave("iris")
    $ kd_direct.end()
    $ hideGroup()
    jump _11_0_1_1_APRES_REVEIL

    # Durée : 0m50


label _11_0_1_1_APRES_REVEIL:
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(3.0,1.5) with dissolve
    play music audio.music_anxiety fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    "Une fois seul, je pose les pieds au sol. La pièce tourne légèrement, alors je me rallonge."
    "Je remarque la place vide sur mon bureau, là où se trouvait le dessin de Juliette."
    think "Pas aujourd'hui. Il faut déjà que j'arrive à me lever."

    play sound "audio/sfx_door.mp3" volume .45
    julian colere "ATTENDS, PRENDS LA PORTE !"
    iris colere "JE PEUX PAS, TU M'AS MIS LE BOL DANS LES MAINS !"
    sael desaccord "Julian, arrête de reculer."
    "La porte s'ouvre enfin."
    $ showGroup([
        ("noam", "fatigue", 0.08), ("iris", "neutre", 0.26),
        ("sael", "neutre", 0.44), ("julian", "neutre", 0.64),
        ("nyra", "neutre", 0.86),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.shot("wide", hold=0)
    $ kd_direct.two_shot("julian", "iris", duration=.32)
    julian joie "Bonjour ! On t'a apporté à manger. Iris a insisté pour prendre un bol en plus alors qu'on avait déjà tout sur le plateau."
    iris colere "Il faut bien qu'il boive quelque chose ! Pose-le, là, sur le bureau."
    play sound "audio/sfx_metal_clank.mp3"
    "Le plateau heurte le bureau. Le pain manque de tomber."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Julian, écarte-toi. Sael doit pouvoir l'examiner avant qu'il mange."
    julian agace "Je voulais juste aider..."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    "Sael me prend le poignet et vérifie mon front."
    sael neutre "La fièvre a baissé. Tu te reposes aujourd'hui, et si tu as de nouveau des vertiges, tu me fais appeler."
    noam fatigue "D'accord. J'ai essayé de me lever tout à l'heure, c'était pas terrible."
    nyra raison "Alors tu ne recommences pas tout seul. Tiens, j'ai demandé du riz et du poulet à Goumi. Si tu n'arrives pas à finir, laisse le reste."
    $ kd_direct.two_shot("julian", "iris", duration=.32)
    julian neutre "Il y a aussi une compote, mais si tu n'as plus faim..."
    iris desaccord "T'en as déjà mangé une à la cafétéria !"
    $ kd_direct.shot("reaction", "julian", hold=0)
    julian surpris "Tu m'as vu ?"
    nyra neutre "Tout le monde t'a vu, Julian. Va en demander une autre si tu en veux."
    "Je commence à manger. Julian s'installe sur la chaise, à côté du bureau, et finit par me tendre la compote."
    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "noam", hold=0)
    noam neutre "Kael est venu aussi ? Iris me disait que vous étiez plusieurs à passer."
    iris inquiet "Il est passé cette nuit, il ne voulait pas te réveiller."
    julian neutre "Il a toujours pas retrouvé la photo de Léa. Je l'ai croisé ce matin, il avait l'air furieux."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra reflechit "Il réclame les enregistrements de sa chambre depuis hier. Je lui ai proposé de venir avec lui, mais Kami ne lui répondait pas."

    $ kd_direct.end()
    $ hideGroup()
    call show_custom_title("Une bonne heure plus tard") from _call_show_custom_title_2
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ showGroup([
        ("noam", "neutre", 0.08), ("iris", "neutre", 0.26),
        ("sael", "neutre", 0.44), ("julian", "neutre", 0.64),
        ("nyra", "neutre", 0.86),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("julian", "noam", duration=.32)
    julian joie "Bon, je peux débarrasser ? Tu as fini ?"
    noam neutre "Oui, merci. Ça fait du bien."
    $ kd_direct.shot("medium", "noam", hold=0)
    "Je me lève en gardant une main sur le lit."
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael inquiet "Attends. Tu as encore des vertiges ?"
    noam fatigue "Non, beaucoup moins. J'aimerais bien sortir cinq minutes, j'en ai marre de rester allongé."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "On va à la salle d'observation, il y fait plus frais. Mais tu ne pars pas seul. Sael, viens avec nous."
    sael neutre "Très bien. Si tu te sens mal, tu nous le dis tout de suite."
    noam neutre "Ça marche. Je vais prendre l'air à l'Observation, alors."
    $ kd_direct.end()
    $ hideGroup()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "On se met en route vers la salle d'observation. Julian veut emporter le plateau à la cafétéria au passage, mais Iris le lui prend des mains."
    iris fatigue "Donne, tu vas encore le faire tomber."
    julian agace "Il est vide !"
    play sound "audio/sfx_door.mp3" volume .32
    "On arrive devant la salle d'observation."

    "Une voix traverse la porte entrouverte de la salle d'observation."
    stop music fadeout 0.5
    play sound sfx_announce
    $ kd_set_sensory()
    scene bg_diffusion_professeur at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    play music kd_ost("music_anger", "music_suspicion") fadein 0.8 fadeout 0.6 volume 1.0 if_changed
    kami "Je te l'ai déjà expliqué, Kael. Je ne peux pas te donner ces images avant sept jours."
    $ bc_show("kael", "colere", reaction="anger")
    kael colere "Mais j'ai besoin de celles de ma chambre ! De la nuit où ma photo a disparu. Ça devrait prendre deux minutes de les chercher !"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.10)
    kami "Les enregistrements audio et vidéo des zones protégées par vos brouilleurs ne sont pas accessibles avant sept jours."
    $ bc_show("kael", "doute", reaction="hesitate")
    kael doute "Et si demain on vote contre les brouilleurs, ça change quelque chose ?"
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Non. Les enregistrements déjà protégés le resteront pendant ces sept jours. Je ne peux pas accélérer le délai."
    $ bc_hide()
    hide screen kami_broadcast_ui

    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation") from _call_MAYBE_PLAY_SCRIPTED_DOOR_42
    scene bg_observation at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 fadeout 0.6 volume 1.0 if_changed
    $ showGroup([
        ("noam", "fatigue", 0.05), ("iris", "inquiet", 0.22),
        ("sael", "neutre", 0.39), ("kael", "colere", 0.56),
        ("julian", "neutre", 0.73), ("nyra", "neutre", 0.90),
    ])
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("close", "kael", hold=0)
    $ kd_listen("kael", "iris", "hesitate")
    kael colere "Une semaine... Putain, il peut faire ce qu'il veut de cette photo en une semaine !"
    iris inquiet "Kael..."
    kael colere "Ah, vous êtes là. Vous avez entendu ?"
    julian neutre "La fin, oui."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Attends, Kael. Elle a dit que les zones protégées étaient concernées, pas toute la station. Kami, réponds-moi : le délai vient du brouilleur lui-même ?"

    $ kd_direct.end()
    $ hideGroup()
    play sound sfx_announce
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Oh, une question technique. Tu veux le manuel d'utilisation aussi ?"
    $ bc_show("nyra", "raison", reaction="interest")
    nyra raison "Non. Je veux savoir si les sept jours sont imposés par le brouilleur ou par toi. Réponds à la question."
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Par le brouilleur. Satisfaite ?"
    $ bc_show("nyra", "raison")
    nyra raison "Très bien. Kael, on va déjà regarder ce qu'on peut obtenir en dehors de sa zone."
    $ bc_hide()
    # Fin de la prise de parole de Nyra.
    hide screen kami_broadcast_ui

    scene bg_observation at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 0.8 fadeout 0.6 volume 1.0 if_changed
    $ showGroup([
        ("noam", "fatigue", 0.05), ("iris", "inquiet", 0.22),
        ("sael", "neutre", 0.39), ("kael", "triste", 0.56),
        ("julian", "neutre", 0.73), ("nyra", "raison", 0.90),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("sael", "kael", duration=.32)
    sael neutre "On va continuer à chercher la photo, Kael. Tu n'as pas besoin de le faire tout seul."
    kael triste "Je veux juste savoir qui est entré dans ma chambre. J'ai pas fermé l'œil à force d'y penser."
    $ kd_direct.two_shot("iris", "kael", duration=.32)
    iris inquiet "Tu as mangé ce matin ?"
    kael fatigue "Non, j'étais ici. Je mangerai plus tard."
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Va à la cafétéria. On n'obtiendra rien de plus de Kami pour l'instant. Si je trouve une autre solution, je te préviens."
    kael calme "D'accord. Si vous trouvez quelque chose, même si ça vous paraît insignifiant, dites-le-moi, s'il vous plaît."
    noam fatigue "Bien sûr."

    $ kd_direct.end()
    call play_stat_dialogue("j11") from _call_play_stat_dialogue_10

    window hide
    $ cam_reset(t=0.0)
    show kael calme at j11_kael_depart
    $ renpy.pause(0.54, hard=True)
    hide kael
    window auto
    $ showGroup([
        ("noam", "fatigue", 0.05), ("iris", "inquiet", 0.22),
        ("sael", "neutre", 0.39), ("julian", "neutre", 0.73),
        ("nyra", "raison", 0.90),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("medium", "iris", hold=0)
    "Kael quitte la salle."
    iris fatigue "J'espère qu'il va vraiment manger."
    $ kd_direct.shot("medium", "nyra", hold=0)
    $ kd_listen("nyra", "noam", "interest")
    nyra reflechit "Les caméras des couloirs devraient encore être accessibles. Les chambres seules sont protégées, si j'ai bien compris ce qu'elle vient de dire."
    $ kd_direct.shot("reaction", "noam", hold=0)
    noam reflexion "Les couloirs..."
    $ kd_direct.end()
    "Je m'appuie au mur. La salle tourne de nouveau."
    show bg_observation at adaptive_fullscreen, kd_sensory_focus(4.0,1.1)
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("sael", "noam", duration=.32)
    sael inquiet "Noam ? Assieds-toi."
    noam fatigue "Je vais retourner dans ma chambre. Je crois que j'en ai assez fait pour ce matin."
    nyra raison "Je te raccompagne."
    noam fatigue "Ça va, j'ai juste besoin de m'allonger. Je vous appelle si ça recommence."
    sael determine "Tu prends ton temps, surtout."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_set_sensory("fatigue")
    jump _11_0_1_2_CHAMBRE_INTROSPECTION

    # Durée : 4m00


label _11_0_1_2_CHAMBRE_INTROSPECTION:
    $ current_period = "Après-midi"
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_43
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(3.0,1.3) with dissolve
    stop music fadeout 1.0
    "Je ferme la porte et je m'allonge. Je reste un moment les yeux fermés, jusqu'à ce que le vertige passe."
    "Je repense à ce que Nyra disait au sujet des caméras."
    think "Les chambres sont protégées, mais pas les couloirs."
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.50,.46,1.0,1.065,1.8) with dissolve
    "Je regarde le brouilleur fixé au mur. Hier, j'étais devant l'infirmerie quand j'ai vu cette silhouette."
    noam reflexion "Attends... Il n'y a pas de brouilleur là-bas."

    scene bg_chambre at adaptive_fullscreen with dissolve
    call _11_0_1_2_MINIJEU_7JOURS from _call__11_0_1_2_MINIJEU_7JOURS
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ kd_set_sensory()

    play music audio.music_mystery_02 fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    "Si les caméras du couloir fonctionnaient, je devrais pouvoir savoir si quelqu'un était là."
    "Je regarde l'heure. Je suis resté allongé un bon moment et j'ai moins mal à la tête. Je me rassois, puis me lève doucement."
    noam fatigue "Je vais à l'Observation, je demande les images et je reviens."
    $ current_scene_active = "_11_0_1_1_ROUTE_OBSERVATION"
    $ free_time_active = False
    $ free_time_next_label = None
    $ exploration_libre_active = True
    $ exploration_libre_next_label = "_11_0_1_3_SALLE_COMMUNICATION"
    $ exploration_libre_seen_rooms = []
    $ exploration_libre_required_visits = 0
    $ exploration_libre_allowed_rooms = ["observation", "archive", "dortoir"]
    $ exploration_libre_title = _("Rejoindre la salle d'Observation")
    $ exploration_libre_destination_room = "observation"
    $ exploration_libre_last_room = None
    $ corridor_current = "dortoir"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ sync_character_links_from_persistent()
    jump START_EXPLORATION_LIBRE_MAP

    # Durée : 1m00 + mini-jeu/exploration


label _11_0_1_3_SALLE_COMMUNICATION:
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation") from _call_MAYBE_PLAY_SCRIPTED_DOOR_44
    scene bg_observation at adaptive_fullscreen, kd_cg_frame(.50,.64,1.0,1.04,1.8) with dissolve
    play music audio.music_mystery_01 fadein 2.0 fadeout 0.6 volume 1.0 if_changed
    "Je m'installe devant une console."
    noam fatigue "Kami ? Tu es là ?"
    pause 0.6

    play sound sfx_announce
    scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Noam ! Tu te sens mieux ? J'avais cru comprendre que tu étais censé rester au lit."
    $ bc_show("noam", "fatigue")
    noam fatigue "Ça va mieux. Je viens juste chercher un enregistrement."
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "Ah, la désobéissance civile ! Onze jours dans l'espace et la révolution commence par un malade qui refuse de faire la sieste."
    $ bc_show("noam", "reflexion")
    noam reflexion "Hier, dans le couloir de l'infirmerie, juste avant ton annonce. J'aimerais regarder les images."
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Les caméras des couloirs ne sont pas protégées par vos brouilleurs. Tu peux consulter les enregistrements disponibles."
    $ bc_show("noam", "neutre")
    noam neutre "D'accord. Tu peux m'ouvrir le catalogue ?"
    $ bc_hide()
    kami "Bien sûr ! Tu choisis le secteur, la caméra et le créneau horaire. Je te laisse chercher."
    # Le dernier interlocuteur a déjà été masqué.
    hide screen kami_broadcast_ui

    scene bg_observation at adaptive_fullscreen with dissolve
    # Continuité musicale : la recherche prolonge la diffusion.
    "La console se déverrouille. Des dizaines de secteurs et de créneaux apparaissent."
    play sound "audio/sfx_heartbeat.mp3" volume .24
    "Je lance la recherche. Mon cœur bat beaucoup trop vite pour un simple menu d'archives."
    stop sound fadeout .45
    call _11_0_1_3_MINIJEU_CAMERAS from _call__11_0_1_3_MINIJEU_CAMERAS

    # Durée : 1m00 + mini-jeu


label _11_0_1_1_CONFRONTATION_KAMI:
    scene bg_observation at adaptive_fullscreen with dissolve
    "Je sélectionne le dernier créneau. L'aperçu du couloir apparaît."
    stop music fadeout .18
    play sound "audio/sfx_glitch.mp3"
    with hpunch
    "DONNÉES SUPPRIMÉES — ACCÈS IMPOSSIBLE."
    $ investigation_add("videos_supprimees")
    "Je clique à nouveau sur la vidéo. Le même message s'affiche."
    noam colere "Non, c'est pas vrai... Kami !"

    play music audio.music_suspicion fadein 1.2 fadeout 0.6 volume 1.0 if_changed
    play sound sfx_announce
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Déjà ? Tu as trouvé ce que tu cherchais ?"
    $ bc_show("noam", "colere", reaction="anger")
    noam colere "Non, les images ont été supprimées. Regarde, c'est le seul créneau qui ne s'ouvre pas. C'est toi qui les as effacées ?"
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen with Dissolve(.10)
    kami "Non. La demande de suppression a été faite depuis un accès autorisé à bord du Conclave."
    $ bc_show("noam", "inquiet", reaction="shock")
    noam inquiet "Qui a demandé de les effacer ?"
    $ bc_hide()
    kami "Je ne peux pas te le dire."
    $ bc_show("noam", "desaccord")
    noam desaccord "Pourquoi ? Tu peux au moins me dire à quelle heure la demande a été faite, non ?"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.10)
    kami "Non, Noam."
    $ bc_show("noam", "colere", reaction="anger")
    noam colere "Attends, tu m'as laissé chercher pendant tout ce temps alors que tu savais que les images avaient disparu ?"
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.10)
    kami "Tu voulais consulter le catalogue. Je t'ai ouvert le catalogue."
    $ bc_show("noam", "colere", reaction="anger")
    noam colere "C'est pas ce que je te demande !"
    $ bc_hide()

    # Aucun portrait de diffusion ne doit subsister pendant le cut-in.
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "colere", .5)])
    call cutin("noam") from _call_kd_cutin_j11_noam
    call refutation_run("j11_kami_refus") from _call_refutation_j11_kami_refus
    $ j11011_refutation_result = _return
    if isinstance(j11011_refutation_result, (tuple, list)) and j11011_refutation_result[0] == "success":
        $ unlock_succes("succes027")
    $ hideGroup()
    $ cam_reset(t=0.0)
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Le règlement du Conclave m'interdit de dévoiler les manigances qui ont lieu à bord ou d'y prendre part. Même si je connais la réponse, je ne peux pas te la donner."
    $ bc_show("noam", "inquiet")
    noam inquiet "Donc quelqu'un peut effacer une vidéo et tu ne peux rien faire ?"
    $ bc_hide()
    scene bg_diffusion_zen at adaptive_fullscreen with Dissolve(.10)
    kami "Tu peux enquêter, poser des questions, chercher qui avait accès à ce secteur. Mais je ne le ferai pas à ta place."
    $ bc_show("noam", "desaccord")
    noam desaccord "Et si cette personne recommence ?"
    $ bc_hide()
    kami "Je ne peux pas te répondre là-dessus non plus."
    "Je repense à ceux qui sont venus dans ma chambre ce matin. Je n'ai aucune idée de qui aurait pu faire ça."
    $ bc_show("noam", "fatigue")
    noam fatigue "Très bien. Laisse tomber."
    $ bc_hide()
    stop music fadeout .45
    kami "Avant que tu partes, Noam... Si tu n'avais rien vu d'important, pourquoi quelqu'un aurait-il pris le risque d'effacer ce passage ?"
    pause .4
    hide screen kami_broadcast_ui

    scene bg_observation at adaptive_fullscreen with dissolve
    # Silence après la dernière question de Kami.
    think "Pourquoi elle me dit ça alors qu'elle refuse de m'en dire plus ?"
    "Je me lève et quitte la salle."
    jump _11_0_1_1_RETOUR_CHAMBRE

    # Durée : 2m35


label _11_0_1_1_RETOUR_CHAMBRE:
    $ current_period = "Soir"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_MAYBE_PLAY_SCRIPTED_DOOR_47
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 3.0 fadeout 0.6 volume 1.0 if_changed
    "J'entends Julian et Iris se disputer dans la salle commune. Je continue jusqu'au dortoir."
    "Au croisement, Lysa passe la tête par sa porte."
    $ showGroup([("noam", "fatigue", 0.25), ("lysa", "neutre", 0.75)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa neutre "Ah, Noam. Ça va mieux ? Je suis passée ce matin, mais Iris m'a dit de te laisser dormir."
    noam fatigue "Ouais, je suis un peu crevé. Merci d'être passée."
    lysa reflechit "Tu viens d'où ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam hesitation "De l'Observation. J'essayais de retrouver quelque chose, mais ça n'a rien donné."
    lysa neutre "Le dessin ?"
    noam fatigue "Entre autres. Je t'en parlerai peut-être demain, là j'ai juste envie de rentrer."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa neutre "Attends, j'ai récupéré des bouteilles d'eau à la cafétéria. Prends-en une, au cas où tu referais de la fièvre cette nuit."
    $ kd_direct.leave("lysa", fast=True)
    "Elle retourne dans sa chambre et revient avec une bouteille."
    $ kd_direct.enter("lysa", "neutre", .75, fast=True)
    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    noam sourire "Merci. Je vais la garder à côté de mon lit."
    "Je prends la bouteille."
    lysa sourire "Bonne nuit, Noam."
    noam neutre "Bonne nuit."
    $ kd_direct.leave("lysa")
    $ kd_direct.end()
    $ hideGroup()

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_48
    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_chambre at adaptive_fullscreen with fade
    play sound "audio/sfx_door.mp3" volume .25
    "Je verrouille la porte et je m'assieds devant le bureau."
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.51,.55,1.0,1.07,2.1) with dissolve
    "La photo de Léa, le dessin de Juliette, les batteries qu'Elias cherchait... et maintenant un enregistrement vidéo."
    "Je note sur ma tablette ce que Kami m'a dit : accès autorisé à bord, un seul segment supprimé, délai de sept jours pour les chambres."
    think "Je ne sais toujours pas qui a effacé la vidéo. Ça pourrait avoir un rapport avec ce que j'ai vu, mais j'en suis pas sûr."
    stop music fadeout .6
    "Des pas passent devant ma porte. Je m'arrête d'écrire."
    pause 0.8
    scene chambre2 at adaptive_fullscreen, kd_cg_frame(.45,.48,1.0,1.06,1.8) with dissolve
    "Ils continuent jusqu'au bout du couloir. Je me lève pour vérifier le verrou, puis je me couche."

    $ kd_polish_reset()
    scene black with fade
    stop sound fadeout .2
    call end_day("12", sleeping=True) from _call_end_day_2
    jump _12_0_1_1_REVEIL_CHAMBRE

    # Durée : 1m25
    # Total estimé : 12m55 + mini-jeux et exploration
