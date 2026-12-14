# J2 — passe éditoriale : personnages, préparation du vote et rythme. Aucun nouvel asset.
init python:
    renpy.music.register_channel("day2_polish_ambience", mixer="sfx", loop=True)

transform day2_polish_wake:
    align (0.5, 0.5)
    zoom 1.075
    xoffset -14
    blur 10
    ease 1.0 xoffset 8 blur 2
    ease 1.3 zoom 1.0 xoffset 0 blur 0

transform day2_polish_earth:
    align (0.5, 0.5)
    zoom 1.0
    ease 4.0 zoom 1.045

transform day2_polish_shower:
    align (0.5, 0.5)
    zoom 1.025
    ease 4.0 zoom 1.06

transform day2_polish_bed:
    align (0.5, 0.5)
    zoom 1.025
    ease 3.0 zoom 1.0

transform day2_polish_evening:
    matrixcolor BrightnessMatrix(-0.045)

default day2_route_gym_mara_tomas_seen = False
default day2_route_gym_elen_sael_seen = False
default day2_route_dinner_lysa_seen = False

label _2_CANON:

    $ unlock_codex_page("propositions_amendement", with_notification=False)

    $ day_id = 2
    $ current_day = 2
    $ noam_has_juliette_drawing = True
    $ j2_vote_discovered_this_run = []
    $ j2_mara_aggression_seen = False
    $ current_period = "Matin"
    $ cafeteria_food_level = "high"

    scene black
    play day2_polish_ambience "audio/sfx_clim.mp3" loop volume .12 fadein .6
    $ kd_music_cue(audio.music_daily_01, fadein=1.0, fadeout=0.6)

    pause 0.6

    think "J'ai dormi trois heures. Quatre, si je compte les moments où je fixais le plafond les yeux fermés."
    think "J'ai proposé un amendement hier. L'idée me paraissait brillante sur le papier. Maintenant, j'aimerais surtout récupérer ce papier."
    # Cover natif avant l'ATL : aucune matrice de mise à l'échelle du Render
    # ne peut être perdue lors du flou ou du zoom de réveil.
    scene expression kd_native_cover_image("images/background/cg/bg_cg012.png") as bg_cg012 at day2_polish_wake with Dissolve(.45)
    $ unlock_gallery_image("bg_cg012")
    $ blink()
    think "Je tends le bras vers l'horloge. Si elle indique encore six heures, je retourne sous la couette. Démocratie ou pas."

    play sound sfx_announce volume .8
    with hpunch
    stop day2_polish_ambience fadeout .45

    pause .35

    # Diffusion de Kami
    stop music fadeout 1.0
    scene bg_diffusion_taquin at adaptive_fullscreen with fade
    show screen kami_broadcast_ui

    # Pas de relance musicale : continuité ou silence.

    kami "Debout ! À neuf heures, je veux tout le monde à la cafétéria. Vous vous souvenez de votre petite urne ? Eh bien, on va enfin pouvoir s'en servir !"
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Vous pouvez encore espérer que ce soit votre proposition. Ou prier pour que ce ne soit pas la vôtre."
    kami "Allez, une heure pour vous préparer. Je n'attendrai personne."

    $ blink()
    hide screen kami_broadcast_ui
    stop music fadeout 1.0

    # Réveil réel
    scene bg_chambre at adaptive_fullscreen with Dissolve(.45)
    play day2_polish_ambience "audio/sfx_clim.mp3" loop volume .09 fadein .6
    $ kd_music_cue(audio.music_sadness, fadein=1.0, fadeout=0.6)

    think "Juliette serait déjà debout. Elle se moquerait sûrement de mes cheveux avant de me demander ce qu'on mange."
    think "Est-ce qu'elle a vu l'annonce ? Est-ce qu'elle me regarde maintenant ?"
    think "Je pourrais lui expliquer que tout va bien. Il suffirait de pouvoir l'appeler."
    think "Mais je n'en ai pas le droit."
    think "Je récupère le dessin de Juliette et le pose contre l'horloge. Elle m'avait fait les bras beaucoup trop longs. J'avais essayé de lui expliquer les proportions, elle avait rajouté un troisième bras."
    think "Je le remets bien à plat. Si je le laisse près du lit, je risque encore de m'asseoir dessus."
    think "Bon. J'ai une heure. Je vais déjà essayer de trouver quelque chose de chaud à boire."

    stop day2_polish_ambience fadeout .45
    stop music fadeout 1.0
    pause 0.6

    # Trajet jouable : chambre -> dortoir -> couloir -> cafétéria.
    $ day2_cafeteria_route_nyra_seen = False
    $ day2_cafeteria_route_tomas_seen = False
    $ current_scene_active = "_2_ROUTE_CAFETERIA"
    $ corridor_current = "dortoir"
    $ room_scene_indices["chambre"] = 2
    jump CHAMBRE_TP

# Durée : 1m07 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_CAFETERIA_ANNONCE_KAMI:

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_145
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.6)

    pause 0.4

    think "J'entends la cafétéria avant d'en voir les tables. Une voix proteste. Une autre soupire. Parfait, ils sont réveillés."
    play sound sfx_door

    think "Je prends un plateau, trouve une place et tente l'exploit de manger sans me faire remarquer."


    $ showGroup([
        ("elias", "neutre", -0.11),
        ("noam", "reflexion", 0.13),
        ("iris", "colere", 0.49),
        ("tomas", "neutre", 0.60),
        ("elen", "joie", 0.72),
        ("nyra", "taquin", 0.96),
        ("ryn", "neutre", 1.08),
        ("sael", "mefiant", 1.20),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("tomas", "iris", duration=.40)
    tomas hesitation "Iris ? Tu peux regarder un truc ?"
    iris blase "Ça dépend. Tu comptes me demander ça à chaque petit-déjeuner ?"
    tomas inquiet "Non, c'est... l'emballage de la brioche."
    iris blase "Tomas."
    tomas raison "Il y a une flèche, mais quand je tire dans ce sens, ça se referme."
    elen joie "Oh ! Donne ! Je connais ces trucs."
    $ kd_direct.two_shot("elen", "tomas", duration=.40)
    "Elen tire sur un coin. Le sachet se déforme, mais ne s'ouvre pas."
    elen inquiet "Ah."
    elias sourire "Fais voir. Faut tirer sur la soudure."
    elen desaccord "Non ! Attends, j'y suis presque."
    ryn fatigue "Vous pouvez pas le déchirer ?"
    tomas inquiet "Si, mais j'en ai déjà mis partout hier."
    noam sourire "Tiens, prends ma brioche. J'ai pas encore touché."
    tomas surpris "Oh. Merci !"
    elen desaccord "Non, non, laissez-moi finir !"
    $ kd_queue_character_motion("elen", "surprise")
    play sound "audio/sfx_paper.mp3" volume .4
    with hpunch
    "Le sachet cède. La brioche atterrit sur le plateau de Sael."
    pause .35
    $ kd_direct.two_shot("elen", "sael", duration=.40)
    elen peur "Pardon !"
    sael neutre "Tu peux la reprendre."
    elen inquiet "Mais elle a touché ta purée..."
    sael sourire "Ça ne me dérange pas."
    tomas hesitation "En fait, je préfère garder celle de Noam."
    iris fatigue "Donnez-la-moi, cette brioche."
    noam sourire "Je pensais pas qu'il fallait être cinq pour prendre le petit-déjeuner."
    $ kd_direct.end()

    play sound sfx_door
    $ showGroup([
        ("elias", "neutre", -0.11),
        ("mara", "neutre", 0.01),
        ("noam", "reflexion", 0.13),
        ("lysa", "blase", 0.25),
        ("iris", "colere", 0.49),
        ("tomas", "neutre", 0.60),
        ("elen", "content", 0.72),
        ("kael", "neutre", 0.84),
        ("nyra", "raison", 0.96),
        ("ryn", "reflechit", 1.08),
        ("sael", "desaccord", 1.20),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "lysa", duration=.40)
    mara neutre "Pourquoi il y a de la brioche dans la purée ?"
    lysa blase "J'arrive. Demande à Elen."
    elen inquiet "C'est réglé !"
    kael fatigue "Quelqu'un a vu Julian ?"
    $ kd_direct.shot("medium", "nyra", duration=.40)
    nyra raison "Il manque que lui. On ne va pas attendre à sa place. Mangez."
    think "Tomas me tend la moitié de sa brioche. Je la prends juste avant que les écrans s'allument."
    $ kd_direct.end()
    play sound sfx_announce

    pause .65

    stop music fadeout 0.8

    scene bg_diffusion_taquin at adaptive_fullscreen with fade
    show screen kami_broadcast_ui
    $ kd_music_cue(audio.music_kami, fadein=1.0, fadeout=0.6)

    kami "Ah, vous êtes là ! J'ai failli attendre. Quoiqu'en vous regardant manger, je me demande si je ne devrais pas revenir dans une heure."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Il est neuf heures ! Onze représentants à l'heure... Nous sommes presque au complet. Presque."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Je pourrais attendre notre retardataire. Après tout, quel beau geste démocratique ! Mais non. Il n'avait qu'à se lever."

    scene bg_diffusion_fier at adaptive_fullscreen with dissolve
    kami "J'ai tiré au sort votre premier amendement. Je vais vous le lire tel quel. Non, sérieusement, je tiens à ce que vous appréciiez chaque mot."
    $ bc_show("ryn", "surpris", px=-70, py=-50, pz=0.85)
    ryn neutre "T'accouches, oui ?!"
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Oh, pardon ! Monsieur est pressé ? Dans ce cas, je vais prendre tout mon temps."
    stop music fadeout .45
    play sound sfx_tambour
    pause 0.8
    pause .25

    kami "Je cite : « ça serait bien qu'on réautorise le commerce comme avant. »"
    pause .65
    $ kd_music_cue(audio.music_kami, fadein=1.0, fadeout=0.6)

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Alors. Je ne vais pas vous demander lequel d'entre vous a écrit ça. L'anonymat, c'est sacré ! Mais je recommande vivement un dictionnaire à l'auteur."
    kami "Réautoriser le commerce, donc. Une phrase minuscule pour une pagaille potentiellement gigantesque !"

    pause 0.8

    $ bc_show("sael", "surpris", px=-70, py=-50, pz=0.85)
    sael triste "Le commerce... Comme avant ? Avant quoi, exactement ?"

    $ bc_hide()
    $ bc_show("nyra", "joie", px=-70, py=-50, pz=0.85)
    nyra raison "Tomas, note le texte mot pour mot. Je veux pouvoir le comparer à celui qu'elle nous fera voter."

    $ bc_hide()
    $ bc_show("iris", "triste", px=-70, py=-50, pz=0.85)
    iris colere "Pour une fois, je m'attendais à pire. Le problème, c'est qu'on n'a toujours aucune idée de ce qu'on vote."
    $ bc_hide()

    pause 0.6


    stop music fadeout .2
    with hpunch
    kami "JE PEUX TERMINER MA PHRASE, OU VOUS AVEZ DÉJÀ OUVERT VOTRE PROPRE PARLEMENT ?!"
    think "Le silence s'abat sur la salle. Même le bruit des couverts s'arrête. C'est impressionnant, tout ce qu'on peut obtenir en hurlant depuis un écran."
    pause 0.4
    $ kd_music_cue(audio.music_kami, fadein=1.0, fadeout=0.6)

    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Vote demain, quatorze heures ! Oui, c'est court. Vous avez perdu une journée à vous réveiller et à vous demander où étaient les toilettes."
    kami "Et n'oubliez pas : un seul vote contre suffit à tout envoyer à la poubelle. Les abstentions, elles, ne bloquent rien."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Discutez ! Convainquez ! Pleurez ! Faites-vous de nouveaux amis ou perdez les anciens. Je prends tout !"

    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    kami "Moi, je vais devoir mettre ça en français correct. Je refuse d'inscrire « ça serait bien » dans mes merveilleux Commandements."
    $ bc_show("nyra", "raison", px=-70, py=-50, pz=0.85)
    nyra raison "Et si votre reformulation change le sens du texte ?"
    $ bc_hide()
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Dans ce cas, ma chère, je vous conseille de bien lire avant de voter."

    scene bg_diffusion_champagne at adaptive_fullscreen with dissolve
    kami "Bon, je vous laisse vous débrouiller. Et souvenez-vous : il suffit qu'un seul d'entre vous dise non. Ça devrait être amusant à regarder !"

    hide screen kami_broadcast_ui
    stop music fadeout 1.0

    pause .35
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)

    $ showGroup([
        ("elias", "neutre", -0.11),
        ("mara", "neutre", 0.01),
        ("noam", "reflexion", 0.13),
        ("lysa", "blase", 0.25),
        ("iris", "colere", 0.49),
        ("tomas", "inquiet", 0.60),
        ("elen", "inquiet", 0.72),
        ("kael", "neutre", 0.84),
        ("nyra", "raison", 0.96),
        ("ryn", "determine", 1.08),
        ("sael", "mefiant", 1.20),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "iris", duration=.40)
    elen joie "Mais alors, on pourrait acheter des fraises chez nous ! Vous savez qu'il y en a dans la liste de Goumi ? J'ai regardé hier soir, ils ont même des framboises. Attendez, je vais lui demander !"
    iris blase "Prends au moins le temps de finir ton petit-déjeuner. Il va pas partir avec les fraises pendant que tu manges."
    "Elen emporte son bol vide jusqu'au comptoir. Elias en revient avec une tasse fumante."
    $ kd_direct.two_shot("noam", "elias", duration=.40)
    noam surpris "C'est ton troisième café depuis que je suis arrivé. T'en as bu aussi avant que je descende ?"
    elias sourire "Un seul. Enfin, j'en avais pris un autre mais j'ai renversé la moitié en essayant d'ouvrir la porte de ma chambre. Celui-là compte pas vraiment."
    iris fatigue "Tu vas finir par boire directement à la cafetière. Laisse-en un peu pour les autres, au moins."
    "Elias éloigne un peu sa tasse d'Iris et la garde entre ses mains."
    $ kd_direct.two_shot("ryn", "nyra", duration=.40)
    ryn colere "Attends, si on rétablit le commerce, ça veut dire qu'on pourra enfin avoir plus à bouffer à Limen ? Parce que chez nous, une ration, on la partage souvent à deux. Y a des familles qui la partagent à trois, et je te parle pas de petits morceaux de brioche."
    elias ecoute "À trois ? Mais vous recevez pas une ration chacun normalement ?"
    ryn determine "Normalement, ouais. Sauf que quand il en manque, tu vas pas laisser ton voisin crever parce que son nom est pas sur la liste. Alors tu partages la tienne. J'aimerais bien qu'on commence par régler ça avant de se demander si on va pouvoir acheter des framboises."
    nyra raison "Si vous pouvez commander plus de nourriture, encore faut-il que quelqu'un accepte de vous la vendre. On ne sait même pas avec quoi on paiera."
    ryn reflechit "Bah qu'on me laisse au moins essayer ! Là, on nous dit combien on peut avoir et on se démerde avec ce qui arrive. Si je veux acheter de quoi faire manger dix personnes de plus, je peux même pas."
    "Elias regarde son plateau. Il finit par repousser sa tasse pour faire de la place à Tomas, qui essaie de récupérer sa tablette."
    $ kd_direct.shot("wide", duration=.45, hold=0)
    $ kd_direct.end()
    "Elen revient du comptoir en tenant un bol à deux mains. Il est plein de fraises."
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("medium", "elen", duration=.40, hold=2)
    elen joie "ILS EN AVAIENT VRAIMENT ! Et j'ai même pas eu besoin de donner mon nom ! J'ai commencé à expliquer à Goumi pourquoi j'en voulais et il m'a juste demandé quelle quantité je souhaitais."
    elen content "Je savais pas quoi lui dire, alors j'ai demandé un bol. Regardez la taille de celle-là !"
    "Elle en choisit une, retire la queue et la mange avant de s'asseoir."
    elen joie "Mmh ! Oh là là... Chez moi, ma mère en demande pour mon anniversaire. Des fois on en a, des fois non. Et quand on en a, j'essaie de les faire durer tout le goûter."
    tomas raison "Elles sont vraiment belles. Tu as vu s'il y avait d'autres fruits au comptoir ? J'ai pas encore consulté toute la liste."
    elen content "Il faut que tu regardes ! Tiens, goûte celle-ci. Elle est un peu abîmée en dessous mais je viens de vérifier, elle est bonne."
    "Tomas accepte la fraise. Elen trie le reste pour répartir les plus mûres entre les personnes à côté d'elle."
    lysa blase "Tu sais que t'as le droit de les garder pour toi ? T'es pas obligée de nous distribuer ton bol."
    elen joie "Mais je peux en redemander ! C'est ça qui est génial !"
    "Elle garde le bol près d'elle et se remet à manger, les jambes agitées sous la table."
    $ kd_direct.end()

    play sound sfx_door
    "La porte s'ouvre brusquement. Julian entre sans attendre la fin de la discussion."
    $ showGroup([
        ("elias", "rire", -0.11),
        ("mara", "fatigue", 0.01),
        ("noam", "reflexion", 0.13),
        ("lysa", "blase", 0.25),
        ("julian", "taquin", 0.37),
        ("iris", "colere", 0.49),
        ("tomas", "inquiet", 0.60),
        ("elen", "content", 0.72),
        ("kael", "neutre", 0.84),
        ("nyra", "taquin", 0.96),
        ("ryn", "reflechit", 1.08),
        ("sael", "mefiant", 1.20),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("medium", "julian", duration=.4, hold=2)
    julian rire "Bonjour, mes chers collègues ! Je vois que le débat a eu la courtoisie de commencer sans moi."
    $ kd_direct.two_shot("julian", "iris", duration=.40)
    iris colere "Tu es en retard. Et ton entrée ne te donne pas droit à une deuxième séance d'ouverture."
    julian sourire "Laisse-moi deviner. Un projet de réouverture du commerce ?"
    elen surpris "Oh ! T'es devin ?!"
    julian taquin "J'avais de bonnes raisons de m'y intéresser."
    $ kd_direct.shot("reaction", "elias", duration=.4, hold=2)
    elias taquin "Ou alors t'as juste entendu Kami depuis le couloir."
    julian panne "Elias, laisse-moi finir !"
    noam taquin "T'as surtout raté le moment où elle nous a dit qu'elle pouvait réécrire le texte."
    julian surpris "Elle a dit ça ?"
    noam raison "Demande à Tomas."

    $ kd_direct.shot("wide", duration=.35, hold=0)
    $ kd_direct.end()
    $ j2_vote_codex_unlocked = False

    jump _2_CAFETERIA_POST_ANNONCE

# Durée : 4m38 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_CAFETERIA_POST_ANNONCE:



    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("julian", "noam", duration=.40)
    julian sourire "Bon, puisqu'on a jusqu'à demain, j'aimerais savoir qui est contre. Inutile de passer la journée à convaincre des gens qui sont déjà d'accord."
    elen joie "Moi je suis pour ! Enfin, si on peut acheter des fraises, hein. Si on doit donner nos bons en échange, je suis moins sûre."
    mara mefiant "Bah voilà, t'es pas pour, alors. Personne sait ce qu'on va nous retirer."
    elias ecoute "Attendez, on va aussi pouvoir vendre des trucs ? J'ai une quantité assez ridicule de vieilles pièces chez moi. Si je pouvais m'en débarrasser sans devoir déclarer chacune d'elles..."
    iris blase "Tu vas les vendre à qui, tes vieilles merdes ?"
    elias sourire "À des gens qui savent à quoi elles servent !"
    lysa blase "Super. On a trouvé le premier commerçant de la station."
    julian panne "Je vous ai demandé qui était contre, pas ce que vous comptiez mettre dans votre boutique."
    kael neutre "Elias, t'as du sucre de ton côté ?"
    elias raison "Ouais, attends... Ah non, ça c'est du sel."
    julian desaccord "Mais vous m'écoutez, au moins ?!"
    noam taquin "Moi je veux bien répondre, mais j'aimerais savoir ce que ça change pour les bons. J'en ai besoin chez moi."
    tomas raison "On pourrait garder les deux, non ? Rien dans la proposition ne dit qu'il faut supprimer les bons."
    mara neutre "Rien ne dit qu'on les garde non plus. C'est ça le problème."
    "Julian regarde tour à tour Elias, qui fouille les sachets sur la table, et Elen, qui tente de lui faire goûter une fraise."
    $ kd_queue_character_motion("julian", "sigh")
    julian panne "Bon. Mangez. On verra plus tard."
    "Tomas pose ses couverts sur son plateau et commence à se lever. Sael baisse les yeux vers son assiette."
    $ kd_direct.two_shot("sael", "tomas", duration=.40)
    sael mefiant "Attends un peu. Tu vas débarrasser ça ? Il reste la moitié de ton repas, Tomas. T'as à peine touché aux légumes."
    tomas hesitation "Ah... Oui. En fait je pensais que j'aurais plus faim, vu que j'ai pas beaucoup mangé hier. Mais j'arrive plus à rien avaler. Je mange pas énormément d'habitude."
    sael colere "Dans ce cas, pourquoi tu demandes une assiette pleine ? Tu pouvais très bien en prendre la moitié et retourner en chercher si t'avais encore faim. C'est pas comme si on allait manquer de quoi que ce soit ici !"
    "Tomas reste debout avec son plateau. Il regarde le contenu de son assiette, puis le comptoir."
    tomas inquiet "Je pourrais peut-être demander à Goumi de le garder pour ce soir... Enfin, je sais pas s'il peut conserver les restes de nos assiettes."
    iris raison "S'il a plus faim, il va pas se forcer. Et on va pas non plus lui faire manger des restes qui ont traîné sur la table toute la matinée."
    sael mefiant "Mais c'est AVANT de prendre son repas qu'il faut y penser ! Je te demande pas de le gaver. Ça m'énerve de voir autant de nourriture partir à la poubelle alors qu'il suffisait de dire qu'on en voulait moins."
    elias ecoute "Je peux lui prendre son pain, il est encore entier. J'ai pas assez mangé de toute façon."
    "Tomas lui tend le pain, puis se rassoit. Il reprend sa fourchette sans regarder Sael."
    tomas hesitation "Je vais essayer de finir les légumes. Désolé, je pensais vraiment que je mangerais plus."
    sael fatigue "Ne te rends pas malade. Fais juste attention la prochaine fois."
    "Elen rapproche son bol de fraises de Sael, qui en prend une après avoir terminé sa bouchée."
    $ kd_direct.two_shot("elen", "sael", duration=.40)
    elen surpris "Vous en cultivez beaucoup chez toi ? J'aimerais trop avoir des fraisiers, mais chez moi on a même pas assez de place pour en mettre sur le rebord de la fenêtre. Vous faites comment quand vous avez besoin de quelque chose qui pousse pas chez vous ? Du troc ?"
    sael neutre "On produit ce qu'on peut. On partage ce qui manque. Ce n'est pas toujours facile, mais personne n'a besoin de faire une offre pour mériter son repas."
    elen joie "C'est comme une immense colocation ! Avec des champs !"
    sael sourire "On appelle ça un village, oui. Au pied du mont Kensen."
    $ kd_direct.two_shot("ryn", "sael", duration=.40)
    ryn reflechit "Kensen ? Je connais ce nom. Tu viens vraiment de là-bas ?"
    sael neutre "J'y ai grandi. Aujourd'hui, j'en suis responsable."
    elen surpris "Attends... c'est toi la cheffe ?! Mais tu travailles dans les champs !"
    sael sourire "La terre ne se cultive pas depuis une chaise. Et les autres n'auraient aucune raison de m'écouter si je ne faisais rien."
    noam surpris "Et les passages fermés, ça a changé quoi pour vous ?"
    sael reflechit "Avant, on devait monter la garde jusque dans les champs. On a encore des problèmes, évidemment, mais au moins on ne se fait plus attaquer. Grâce à la divine Kami, nos enfants peuvent rentrer seuls le soir."
    $ kd_direct.end()
    stop music
    pause .3
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "ryn", duration=.20, hold=0)
    $ kd_queue_character_motion("ryn", "anger")
    with hpunch
    ryn colere "GRÂCE À QUI ?!"
    $ kd_direct.shot("reverse", "sael", duration=.22, hold=0)
    sael mefiant "À Kami. Je sais très bien ce que tu penses d'elle, mais les gens qui descendaient nous piller ne viennent plus depuis qu'elle a fermé les passages."
    ryn colere "Mais c'est elle qui nous enferme là-dedans ! J'ai connu des gens qui auraient donné n'importe quoi pour pouvoir partir. Ils voulaient juste vivre ailleurs, trouver un endroit où leurs gamins auraient assez à manger. Tu sais ce qu'elle leur a fait ?!"
    sael colere "Je suis de Limen, Ryn. Je le sais. Et je n'ai pas passé toutes ces années à travailler pour mon village pour qu'on me dise maintenant que la seule solution, c'est de le quitter."
    ryn colere "Toi, t'as envie d'y rester ! Très bien, reste ! Mais pourquoi tu devrais avoir le droit de décider à la place de ceux qui veulent partir ?"
    sael mefiant "Je n'ai jamais demandé à ce qu'on tue ceux qui essaient de partir. Je te parle de ce qu'on a réussi à construire chez nous. Tu ne peux pas me demander de faire comme si ça n'existait pas."
    $ kd_direct.shot("reaction", "elen", duration=.22, hold=0)
    elen peur "Ryn... S'il te plaît."
    ryn determine "Qu'elle nous laisse choisir, alors. C'est tout ce que je demande."
    $ kd_direct.end()
    think "Personne n'élève plus la voix. Le silence n'a rien réglé."
    pause .65
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.6)
    play sound "audio/sfx_creak.mp3" volume .35
    "Ryn repousse légèrement sa chaise. Je crois qu'il va partir, mais il reprend sa tasse et reste assis."
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("reaction", "elias", duration=.4, hold=2)
    elias reflechit "Euh... Kael, le sucre. Je l'ai retrouvé."
    mara neutre "Voilà pourquoi je me méfie des propositions qui tiennent sur une serviette. Chacun entend ce qui l'arrange."
    $ kd_direct.shot("medium", "nyra", duration=.4, hold=2)
    nyra neutre "Quand Kami nous donnera le texte, on reprend la liste des problèmes qu'on vient de soulever. Si le texte n'en règle aucun, on le dit."
    iris fatigue "Je vais réchauffer mon repas."
    elen content "Moi, j'aimerais bien visiter ton village ! Enfin... quand on aura le droit de quitter cette boîte."
    sael sourire "Si tu veux."
    $ kd_direct.shot("wide", duration=.55, hold=0)
    "Elen demande à Sael si elle pourra lui montrer des photos du village un jour. Ryn vide sa tasse, pose son plateau et quitte la table sans un mot."
    "Sael suit son départ des yeux. Elle ne le rappelle pas."
    $ unlock_codex_page("commerce_monnaie", with_notification=False)

    $ kd_direct.end()
    play sound "audio/sfx_creak.mp3" volume .25
    $ hideGroup()

    think "Je termine mon repas. Personne n'a repris la place de Ryn."
    think "En voyant Elen finir ses fraises, je repense à Juliette. Elle avait préparé mon bento avec ce qu'il nous restait avant mon départ. Je lui avais promis de lui rapporter la boîte vide."
    think "Si le commerce reprend, on pourra peut-être choisir ce qu'on achète au lieu de faire avec les bons que je rapporte de l'Administration. Je pourrais lui prendre des fruits, du matériel pour dessiner... Enfin, si je gagne assez pour ça."
    think "Et si les bons disparaissent ? Maman ne travaille plus. Je sais même pas combien je toucherais avec un salaire. Il faudrait vraiment qu'on sache ce que Kami compte changer."

    stop music fadeout 0.8
    pause 0.6


    think "Je quitte la cafétéria. J'aurais bien aimé poser quelques questions à Ryn, mais je crois que c'est vraiment pas le moment."

    call START_FREE_TIME("_2_APRES_MIDI") from _call_START_FREE_TIME

# Durée : 3m15 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI:

    $ current_period = "Après-midi"
    $ day2_sync_argument_titles()
    $ day2_observation_route_mara_seen = False
    $ day2_observation_route_lysa_seen = False
    $ day2_observation_route_elen_seen = False
    $ day2_observation_route_sael_seen = False
    $ current_scene_active = "_2_ROUTE_OBSERVATION"
    $ corridor_current = "dortoir"

    $ kd_music_cue(audio.music_daily_02, fadein=1.0, fadeout=0.6)

    think "Kael connaît les installations orbitales mieux que moi. Je vais essayer de le trouver en salle d'observation."
    think "Je peux aussi passer par les dortoirs, la cafétéria ou le couloir de l'infirmerie si je veux écouter les autres avant de le rejoindre."

    jump OPEN_CONCLAVE_MAP

# Durée : 0m16 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI_MARA_SAEL:

    $ day2_observation_route_mara_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen with dissolve

    $ showGroup([
        ("mara", "neutre", 0.15),
        ("noam", "reflexion", 0.50),
        ("sael", "mefiant", 0.65),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "sael", duration=.40)
    "Mara tire sur la poignée de sa porte. Sael attend derrière elle, une pile de serviettes dans les bras."
    mara agace "Mais ouvre-toi, putain... Ah, c'est toi. Tu peux me tenir ça deux secondes ?"
    sael neutre "Si tu prends les serviettes, oui."
    "Elles échangent ce qu'elles ont dans les mains. Mara passe sa tablette devant le lecteur. La porte s'ouvre."
    mara fatigue "Ah bah voilà ! J'essayais avec celle de la cafétéria. J'ai dû prendre la mauvaise en débarrassant."
    noam surpris "Attends, tu as pris la tablette de quelqu'un d'autre ?"
    mara taquin "Non, le plateau de Goumi. Enfin, le truc avec lequel on commande à manger. Ils auraient pu faire des couleurs différentes, ces cons."
    sael sourire "Tu devrais surtout regarder ce que tu emportes. Tiens, reprends ça, je dois déposer le linge."
    mara neutre "Laisse, file-moi la moitié. Je vais dans cette direction de toute façon."
    sael neutre "Merci. Tu peux poser les petites serviettes à côté du lavabo."
    mara sourire "Et si j'en garde une ? Les miennes sont minuscules. J'arrive même pas à m'enrouler dedans."
    sael sourire "Demande à Goumi. Tu peux lui rapporter son appareil en même temps."
    $ kd_direct.end()
    $ hideGroup()
    return

# Durée : 0m47 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI_LYSA_ELIAS:

    $ day2_observation_route_lysa_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen with dissolve

    think "Elias est assis par terre, devant la porte de sa chambre. Lysa lui tend sa tablette."
    $ showGroup([
        ("elias", "reflechit", 0.18),
        ("lysa", "blase", 0.76),
    ])
    $ kd_direct.begin("casual")
    $ kd_direct.two_shot("elias", "lysa")
    lysa blase "Tu fais défiler depuis cinq minutes. C'est dans la liste ou pas ?"
    elias ecoute "Attends, j'avais vu des batteries rechargeables hier. Ah, voilà ! C'est pour quoi, exactement ?"
    lysa neutre "Une lampe. J'en ai une chez moi qui s'éteint au bout de dix minutes. Je voulais voir si la station avait des modèles qu'on trouve pas à Harmonie."
    elias raison "Celle-là, je la connais ! On en a plein dans les ateliers. Ça coûte presque rien à fabriquer."
    lysa surpris "Sérieusement ? On en a demandé pour toute une salle de l'Archive, ça fait des mois qu'on attend."
    "Je m'arrête près d'eux. Elias me montre la référence sur l'écran."
    $ kd_direct.end()
    $ showGroup([("elias", "neutre", .08), ("noam", "reflexion", .50), ("lysa", "blase", .92)])
    $ kd_direct.begin("casual")
    noam raison "Ça serait déjà bien si tu pouvais en commander directement après le vote."
    lysa reflexion "Ouais, si on a de quoi les payer. Parce que si la moitié des gens se jettent dessus et que le prix monte, je suis pas certaine que mon service pourra suivre. On a déjà du mal à obtenir du matériel neuf."
    elias raison "Je peux te noter les modèles moins chers, si tu veux. Y en a qui sont moches mais qui tiennent des années."
    lysa sourire "Je m'en fous qu'ils soient moches, Elias. Fais-moi la liste."
    elias sourire "Ah ! Ça, je peux faire. Tu veux aussi des lampes entières ?"
    lysa neutre "Non, commence par les batteries. Je te connais, je vais me retrouver avec un catalogue de soixante pages."
    "Il lui rend sa tablette après avoir noté deux références. Elle vérifie qu'elle a bien enregistré la note avant de partir."
    $ kd_direct.end()
    call day2_collect_vote_argument("approvisionnement") from _call_day2_collect_vote_argument_approvisionnement

    think "Je garde en tête ce que Lysa vient de me dire. Il ne suffira pas forcément de pouvoir acheter quelque chose pour y avoir accès."

    $ hideGroup()
    return

# Durée : 1m20 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI_ELEN:

    $ day2_observation_route_elen_seen = True
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("elen", "content", 0.68),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "noam", duration=.40)
    "Elen a disposé trois petits bols sur la table. Elle consulte la liste des aliments sur sa tablette, puis déplace l'un des bols pour me faire de la place."
    elen content "Ah, Noam ! Tu peux goûter ça ? J'ai demandé trois petits morceaux de fruits différents, comme ça je suis sûre de pas en laisser. La mangue est super bonne, mais j'arrive pas à décider si j'aime la papaye."
    noam sourire "J'ai déjà mangé, mais je veux bien un morceau. Tu comptes essayer toute la liste avant de rentrer chez toi ?"
    elen joie "J'ai commencé à noter ceux que j'aime bien. Comme ça, si jamais on peut en acheter après le vote, je saurai quoi demander à ma mère. Elle voulait goûter de la mangue depuis longtemps."
    "Elle me montre une note sur sa tablette. Les fraises occupent la première ligne, suivies de plusieurs points d'exclamation."
    elen inquiet "Chez nous, pour un aliment qui est pas dans les bons habituels, il faut faire une demande de dérogation. Même si tu sais qu'il y en a en stock ! Ma mère s'y prend super longtemps à l'avance. Et c'est pareil pour des trucs tout bêtes, comme un tournevis."
    elen desaccord "On te demande à quoi il va servir, combien de temps tu vas le garder, qui va s'en servir... Une fois, on avait besoin de réparer une lampe et on a fini par emprunter l'outil d'un voisin plutôt que d'attendre la réponse."
    noam raison "C'est surtout ça que j'aimerais voir changer demain. Si le commerce permet de se procurer ces choses directement, ça nous éviterait pas mal de démarches. Reste à savoir ce que Kami entend par commerce."
    "Je prends le morceau de papaye qu'Elen me tend. Elle attend que je le mâche."
    noam reflexion "C'est... particulier. Je préfère la mangue."
    elen content "Ah, merci ! Je commençais à me demander si j'avais pas pris un mauvais morceau. Bon, je vais noter que j'aime pas trop."
    "Elle termine le fruit qui lui reste avant de ranger sa tablette."
    $ unlock_codex_page("derogations_administratives", with_notification=False)

    $ kd_direct.end()
    call day2_collect_vote_argument("derogations_complexes") from _call_day2_collect_vote_argument_derogations_complexes

    $ hideGroup()
    jump CAFETERIA_TP

# Durée : 0m52 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI_SAEL:

    $ day2_observation_route_sael_seen = True
    scene expression Image(corridor_background("infirmerie")) at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "neutre", 0.30),
        ("sael", "raison", 0.68),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "sael", duration=.40)
    "Sael transporte une caisse de linge vers l'infirmerie. Je lui tends les bras."
    noam sourire "Je peux t'aider ?"
    sael neutre "Si tu as envie de les utiliser, oui."
    $ kd_queue_character_motion("noam", "recoil")
    with vpunch
    "Elle me confie la caisse. Elle pèse beaucoup plus lourd que prévu."
    noam inquiet "Et chez toi, c'est comme ça que tu recrutes les gens ?"
    sael sourire "Chez moi, personne n'attend qu'on lui promette un salaire pour porter une caisse."
    noam reflexion "Même depuis qu'il n'y a plus vraiment de commerce ?"
    sael raison "On fait ce qu'on peut avec ce qu'on a. Celui qui répare les machines mange. Celui qui travaille aux champs aussi."
    noam inquiet "Et celui qui peut pas travailler ?"
    $ kd_direct.shot("medium", "sael", duration=.4, hold=2)
    pause .3
    "Sael s'arrête. Je manque de lui rentrer dedans."
    sael mefiant "Tu crois qu'on le laisse mourir de faim ?"
    noam surpris "Non ! J'ai juste demandé."
    sael raison "On s'occupe de lui. C'est la première chose qu'on apprend aux enfants."
    noam taquin "Ça et comment porter des caisses de dix tonnes ?"
    sael sourire "Ça vient beaucoup plus tard."
    "Elle me reprend la caisse sans me demander mon avis."
    $ kd_direct.shot("medium", "sael", duration=.55, hold=3)
    sael mefiant "Ce qui m'inquiète, c'est qu'ici on puisse décider qu'un travail vaut plus qu'un autre parce qu'il rapporte davantage."
    noam reflexion "Donc tu voterais contre le commerce ?"
    sael neutre "J'ai pas dit ça. Mais je ne laisserai pas quelqu'un nous expliquer depuis cette station que nos vies valent moins parce qu'on n'a pas de monnaie."
    noam inquiet "D'accord. C'est plus clair."
    sael sourire "Bien. Maintenant, ouvre la porte."

    $ kd_direct.end()
    call day2_collect_vote_argument("valeur_travail") from _call_day2_collect_vote_argument_valeur_travail

    $ hideGroup()
    return

# Durée : 1m06 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_SALLE_OBSERVATION:
    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation") from _call_MAYBE_PLAY_SCRIPTED_DOOR_148
    scene bg_observation at adaptive_fullscreen, day2_polish_earth with Dissolve(.45)
    play day2_polish_ambience "audio/sfx_clim.mp3" loop volume .10 fadein .6
    window hide
    pause .75
    window auto

    think "Je vois la Terre derrière la vitre. Kael, lui, a les yeux sur les consoles."

    $ showGroup([
        ("noam", "neutre", 0.13),
        ("kael", "neutre", 0.84),
    ])

    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("noam", "kael", duration=.40)
    noam neutre "Tu as reconnu la station ? Ou tu viens ici pour être tranquille ?"
    kael neutre "Je reconnais les équipements. Pas la station. Et crois-moi, ça fait une sacrée différence."
    noam raison "Ça doit quand même te rassurer, non ?"
    $ kd_direct.shot("medium", "kael", duration=.5, hold=3)
    kael doute "Pas tellement. Construire un endroit pareil sans qu'aucune équipe d'Orbite n'en entende parler... c'est loin d'être rassurant."
    noam inquiet "Tu crois que Kami savait d'avance ce qu'on allait écrire ?"
    kael reflechit "Les textes ? Je sais pas. Mais nos réactions... On est peut-être moins originaux qu'on l'imagine."
    noam taquin "Merci. J'étais venu pour me détendre."
    kael calme "Désolé. C'est mon problème : quand je ne comprends pas une machine, je suppose d'abord qu'elle cache quelque chose."

    pause .45
    noam inquiet "Demain, quatorze heures. On aura jamais le temps de tout vérifier."
    $ kd_queue_character_motion("kael", "exhausted")
    kael fatigue "Même avec un mois, on pourrait pas."
    noam reflexion "T'es contre le texte ?"
    kael calme "J'en sais rien. Pour les pièces, actuellement, on fait une demande. On reçoit un bon et on attend la prochaine livraison autorisée."
    kael reflechit "Si on peut enfin commander directement, ça nous aidera. Mais prends les outils qu'on utilise sur les coques, par exemple. Aujourd'hui, on vérifie qui les reçoit et à quoi ils doivent servir. Si n'importe qui peut acheter ce matériel, on ne pourra plus forcément contrôler ce qu'il en fait."
    noam surpris "Tu veux dire que quelqu'un pourrait en profiter pour saboter une installation ?"
    $ kd_direct.shot("medium", "kael", duration=.65, hold=3)
    kael triste "Oui. Et même si quelqu'un utilise du matériel interdit sans faire de dégâts, il y a un autre problème. Sur Orbite, si Kami décide de le sanctionner, le tir peut traverser la coque."
    if kd_direction_active:
        $ kd_direct.shot("reaction", "noam", duration=.35, hold=1)
    else:
        $ close_up("noam")
    noam peur "Elle ferait ça ? Avec des gens derrière ?"
    stop music fadeout .45
    $ kd_direct.shot("close", "kael", duration=.65, hold=2)
    kael fatigue "Elle l'a déjà fait."
    pause .65
    "Il tourne le dos à la vitre."
    noam inquiet "Kael..."
    $ kd_direct.shot("medium", "kael", duration=.65, hold=3)
    kael triste "Une fois, on a dû fermer une cloison. Il restait deux personnes de l'autre côté."
    $ kd_queue_character_motion("noam", "shock")
    noam peur "Vous avez pu les sortir ?"
    kael triste "Non."
    pause .85
    "Il se remet à examiner les consoles. Je le laisse faire, mais la question me brûle encore les lèvres."
    noam hesitation "T'as dû appuyer sur le bouton ?"
    $ kd_direct.shot("close", "kael", duration=.55, hold=2)
    kael fatigue "J'étais avec ceux qui l'ont fait."
    noam triste "Désolé. Je..."
    $ kd_direct.shot("medium", "kael", duration=.55, hold=3)
    kael mefiant "Fais juste attention quand tu parleras de commerce demain. Une cargaison, c'est pas seulement des marchandises, pour nous."
    $ kd_direct.shot("retreat", duration=.85, hold=0)
    $ kd_direct.end()
    "Je regarde la Terre derrière la vitre. Cette fois, je n'ai pas envie de poser une autre question."

    pause .65
    call day2_collect_vote_argument("rationnement") from _call_day2_collect_vote_argument_rationnement
    call day2_collect_vote_argument("orbite") from _call_day2_collect_vote_argument_orbite
    kael fatigue "Je dois aller vérifier les relevés des consoles. À plus tard."
    $ hideGroup()
    scene bg_observation at adaptive_fullscreen, day2_polish_earth with Dissolve(.45)
    window hide
    pause 1.0
    window auto
    $ kd_music_cue(audio.music_daily_02, fadein=1.0, fadeout=0.6)
    think "Je n'avais pas pensé à ce qui se passerait si quelqu'un profitait du commerce pour enfreindre un Commandement à bord d'un module. Kael a de bonnes raisons de s'en inquiéter."
    think "Au détour du couloir, j'entends Elias compter, puis Iris lui aboyer dessus. Pour une fois, une dispute serait presque rassurante."

    stop day2_polish_ambience fadeout .45
    # Laisser le joueur rejoindre le gymnase à son rythme.
    $ day2_route_gym_mara_tomas_seen = False
    $ day2_route_gym_elen_sael_seen = False
    $ current_scene_active = "_2_ROUTE_GYMNASE"
    $ corridor_current = "cafeteria"
    jump OPEN_CONCLAVE_MAP

# Durée : 2m00 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_ROUTE_GYMNASE_MARA_TOMAS:
    $ day2_route_gym_mara_tomas_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen with dissolve
    $ showGroup([
        ("mara", "neutre", 0.20),
        ("tomas", "reflechit", 0.66),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("mara", "tomas", duration=.40)
    mara neutre "Bon, et toi ? T'as réussi à dormir dans ta chambre de ministre ?"
    tomas reflechit "Pas vraiment. Je me suis surtout demandé pourquoi la mienne ne ressemblait pas du tout à celle d'Elias."
    mara taquin "Ah ouais ? T'es allé faire le tour des chambres ? Petit curieux !"
    tomas inquiet "Non ! Il m'a montré la sienne hier. Et puis j'ai aperçu celle d'Elen quand elle a laissé sa porte ouverte."
    $ kd_direct.shot("medium", "tomas", duration=.45, hold=2)
    tomas raison "Les superficies, les meubles, même les couleurs... Il n'y en a pas deux pareilles. C'est étrange pour une station conçue pour nous accueillir tous en même temps."
    $ kd_queue_character_motion("mara", "laugh")
    mara rire "Moi, j'ai un lit immense. Si Kami veut acheter mon vote avec ça, elle s'y prend plutôt bien."
    $ kd_direct.shot("close", "tomas", duration=.5, hold=2)
    tomas raison "Je me demande si les aménagements correspondent aux préférences de chacun. Mais comment aurait-elle pu les connaître ?"
    mara taquin "Tomas, je te demandais si t'avais bien dormi. Pas de rédiger une thèse sur les oreillers."
    tomas hesitation "Ah. Non. J'ai mal dormi."
    mara rire "Bah voilà ! Au pire, si tu dors mal, j'ai largement la place pour quelqu'un d'autre dans mon lit. Enfin, à condition que tu ronfles pas."
    $ kd_direct.shot("reaction", "tomas", duration=.30, hold=0)
    $ kd_queue_character_motion("tomas", "embarrassed")
    $ showP("tomas", "gene", x=.66)
    pause .6
    "Tomas rougit et baisse les yeux. Mara éclate de rire avant de reprendre son chemin. Il lui emboîte le pas sans répondre."
    $ kd_direct.end()
    $ hideGroup()
    return

# Durée : 0m52 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_ROUTE_GYMNASE_ELEN_SAEL:
    $ day2_route_gym_elen_sael_seen = True
    scene expression Image(corridor_background("infirmerie")) at adaptive_fullscreen with dissolve
    $ showGroup([
        ("elen", "joie", 0.24),
        ("sael", "neutre", 0.73),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elen", "sael", duration=.40)
    elen joie "Attends, Sael ! Et le village, il est grand ? Vous êtes combien ?"
    sael neutre "Assez pour que tout le monde se connaisse. Pas assez pour qu'on puisse se cacher longtemps."
    $ kd_queue_character_motion("elen", "lean_forward")
    elen surpris "Oh ! Et vous avez des fêtes ? Des marchés ? Des animaux ?!"
    $ kd_queue_character_motion("sael", "sigh")
    sael fatigue "Des fêtes, oui. Des animaux, aussi. Les marchés, moins."
    elen content "Et tu vis dans une maison ? Elle ressemble à quoi ? Il y a des fleurs ?"
    sael mefiant "Elen... Tu comptes me poser toutes les questions du monde aujourd'hui ?"
    elen inquiet "Désolée ! C'est juste que j'arrive pas à imaginer ton village. Tu parles toujours de la terre et des montagnes..."
    $ kd_direct.shot("medium", "sael", duration=.55, hold=3)
    sael reflechit "Les maisons sont serrées contre la pente. Le matin, quand le brouillard descend, on ne voit parfois même plus le champ d'à côté."
    elen joie "C'est magnifique ! Et quand il neige ?!"
    sael fatigue "Quand il neige, on a froid."
    elen surpris "Oui, mais... beaucoup ?!"
    sael mefiant "Énormément."
    elen joie "Et vous faites des bonshommes de neige ?"
    sael fatigue "On essaie surtout de dégager les chemins."
    elen content "Ah ! Et les enfants, ils t'appellent comment ? Cheffe ? Madame Sael ?"
    sael mefiant "Ils m'appellent Sael. Comme toi. Maintenant, je dois vraiment aller à l'infirmerie."
    elen joie "D'accord ! Juste une dernière question : vous avez des chiens ?"
    sael fatigue "Oui."
    elen surpris "Combien ?!"
    $ kd_direct.shot("reaction", "sael", duration=.2, hold=1)
    $ kd_queue_character_motion("elen", "surprise")
    sael desaccord "ELEN !"
    elen inquiet "D'accord, d'accord ! Je te laisse tranquille !"
    think "Sael accélère le pas. Elen tient exactement trois secondes avant de lui emboîter le pas."
    elen content "Mais ils ont des noms, au moins ?"
    $ kd_direct.end()
    $ hideGroup()
    return

# Durée : 1m10 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_GYMNASE:

    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.6)
    call MAYBE_PLAY_SCRIPTED_DOOR("gymnase", "bg_gymnase") from _call_MAYBE_PLAY_SCRIPTED_DOOR_150
    scene bg_gymnase at adaptive_fullscreen with dissolve

    play sound "audio/sfx_metal_clank.mp3" volume .45
    think "Le gymnase sent le métal et la sueur. Elias compte les répétitions d'Iris, qui a l'air de ne plus du tout l'écouter."

    $ showGroup([
        ("iris", "determine", 0.49),
        ("elias", "neutre", -0.11),
    ])

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("iris", "elias", duration=.40)
    iris determine "Encore ! Tant que ça brûle, au moins mon cerveau arrête de me refaire la journée."

    elias ecoute "Doucement ! Respire ! Tes muscles n'ont rien fait pour mériter ça."

    think "Je m'approche."
    $ kd_direct.end()
    $ showGroup([
        ("elias", "neutre", -0.11),
        ("noam", "hesitation", 0.13),
        ("iris", "determine", 0.49),
    ])


    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("noam", "iris", duration=.40)
    noam hesitation "Je dérange une séance de torture ou je peux entrer ?"

    iris taquin "Tu dérangeras quand tu te seras blessé en essayant de nous impressionner. Pour l'instant, entre."

    elias ecoute "Oh ! Tu tombes très bien, justement."
    elias joie "Tu veux essayer ? Allez, je te montre ! Promis, je commence facile."

    noam surpris "Attends, j'ai dit ça, moi ?"

    iris determine "Alors arrête de nous regarder comme une attraction touristique et choisis un banc."

    $ kd_direct.shot("medium", "elias", duration=.4, hold=2)
    elias joie "Celui-là ! Assieds-toi. On va commencer avec quelque chose de simple. Enfin... simple pour commencer."

    $ kd_direct.shot("subjective", duration=.45, hold=3)
    play sound "audio/sfx_metal_creak.mp3" volume .35
    think "Le métal est froid sous mon dos."

    elias raison "Stop ! Si tu cambres comme ça, demain tu me demanderas de réparer ta colonne vertébrale. Respire et pousse doucement."

    iris taquin "Du développé couché pour sa première séance ? Excellent. Elias, t'es sûr que tu veux pas directement lui faire soulever le gymnase ?"

    noam inquiet "J'ai encore rien fait et mes bras veulent déjà rentrer se coucher."

    elias ecoute "Concentre-toi sur la barre. Et surtout, ne la lâche pas. Je tiens à garder mes doigts."

    play sound "audio/sfx_breath.mp3" volume .4
    $ kd_queue_character_motion("noam", "recoil")
    with vpunch
    think "Je pousse. La barre monte de quelques centimètres."

    elias ecoute "Moins vite ! Pas besoin de battre un record. On essaie juste de survivre à une série."

    play sound "audio/sfx_metal_clank.mp3" volume .3
    think "Je recommence. Mes bras tremblent déjà."

    $ kd_direct.shot("reaction", "iris", duration=.4, hold=2)
    iris fatigue "Voilà."

    elias ecoute "Allez ! Encore deux répétitions, et je te laisse respirer. Je suis là si tu flanches."
    $ kd_queue_character_motion("noam", "recoil")
    noam inquiet "Tu m'avais promis une initiation ! Pas une tentative de meurtre !"
    iris raison "Attends, tes poignets. Mets-les comme ça. Non, un peu plus droit."
    noam inquiet "Ah... c'est mieux."
    iris raison "Et si t'as mal, tu le dis. Pas besoin de nous prouver quoi que ce soit."

    noam reflexion "Un... deux... Je refuse de me faire humilier par un morceau de fer !"

    $ kd_direct.end()
    stop sound fadeout .15
    $ mg_skip_scene_pick = True
    call minijeu_halteres from _call_minijeu_halteres

    play sound "audio/sfx_metal_clank.mp3" volume .45
    pause .3
    think "Je repose la barre. Il me faut quelques secondes pour retrouver l'existence de mes bras... et de mes poumons."
    $ mg_skip_scene_pick = False

    pause 0.6

    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elias", "noam", duration=.40)
    # Réactions uniquement : les résultats et les récompenses du minijeu restent inchangés.
    if mg_was_success and mg_final_score >= 40:
        $ kd_queue_character_motion("elias", "surprise")
        elias joie "Ah ouais, Noam ! Je pensais pas que t'en ferais autant."
        $ kd_direct.shot("reaction", "iris", duration=.35, hold=2)
        iris surpris "Attends, t'en avais déjà fait avant ?"
        noam sourire "Pas avec quelqu'un qui me crie dessus toutes les dix secondes."
        iris sourire "Bon, c'était pas mal. Mais repose-toi avant de vouloir recommencer."
        elias joie "Tu reviens quand tu veux !"
    elif mg_was_success:
        elias sourire "Ça va, t'as tenu ! La prochaine fois, essaie de garder le même rythme jusqu'au bout."
        $ kd_direct.shot("medium", "iris", duration=.4, hold=2)
        iris reflexion "Et respire, surtout. Je t'ai vu bloquer ta respiration."
        noam inquiet "J'essayais déjà de pas lâcher la barre..."
        elias raison "C'est normal. On reprendra plus doucement la prochaine fois."
    else:
        $ kd_direct.shot("medium", "elias", duration=.4, hold=2)
        elias inquiet "Attends, attends, je la prends. Relâche tes mains."
        play sound "audio/sfx_metal_clank.mp3" volume .35
        $ kd_direct.shot("reaction", "iris", duration=.35, hold=2)
        iris inquiet "Noam, t'as mal quelque part ? Aux épaules, au dos ?"
        noam inquiet "Non, c'est juste que mes bras tremblent."
        iris reflexion "D'accord. Assieds-toi un peu et bois. On va pas continuer comme ça."
        elias gene "Désolé, j'aurais dû te faire commencer avec moins de poids."
        noam neutre "Ça va, Elias. On réessaiera une autre fois."

    $ kd_direct.shot("medium", "iris", duration=.55, hold=3)
    iris determine "Ou tu viens ici simplement parce que tu as envie de casser quelque chose et qu'on préfère te laisser une barre."
    iris taquin "La fonte ne te demande pas comment tu te sens. C'est son principal avantage."

    pause 0.4

    $ kd_direct.two_shot("noam", "elias", duration=.40)
    noam neutre "J'ai des bras en coton. On peut les échanger contre des neufs ?"
    if mg_was_success:
        elias joie "Demain, tu vas découvrir des muscles dont tu ignorais l'existence !"
        iris sourire "Et pas de plainte ce soir. Tu es entré de ton plein gré."
        noam sourire "Tu m'as déjà condamné aux haltères avant que j'aie dit oui !"
        elias rire "Regarde le positif : tu peux toujours marcher !"
    else:
        elias gene "Tu veux que je te rapporte une bouteille ?"
        iris raison "Oui, fais ça. Et toi, Noam, laisse les haltères tranquilles pour aujourd'hui."
        noam sourire "D'accord. Mais plus de sport aujourd'hui."
        elias sourire "Promis."
    noam taquin "On en reparle quand j'essaierai de porter ma fourchette."

    $ kd_direct.shot("retreat", duration=.5, hold=0)
    $ kd_direct.end()
    $ hideGroup()

    think "Je remercie Elias avant de partir. Iris a déjà recommencé une série."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir_infirmerie", "couloir_infirmerie") from _call_MAYBE_PLAY_SCRIPTED_DOOR_151
    scene couloir_infirmerie at adaptive_fullscreen with dissolve
    think "Je commence à avoir faim. Je vais rejoindre les autres à la cafétéria."

    $ day2_route_dinner_lysa_seen = False
    $ current_scene_active = "_2_ROUTE_CAFETERIA_SOIR"
    $ corridor_current = "infirmerie"
    jump OPEN_CONCLAVE_MAP

# Durée : 3m12 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_ROUTE_CAFETERIA_SOIR_LYSA:
    $ day2_route_dinner_lysa_seen = True
    scene expression Image(corridor_background("cafeteria")) at adaptive_fullscreen with dissolve
    $ showGroup([
        ("lysa", "neutre", 0.72),
        ("noam", "inquiet", 0.28),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.40)
    lysa neutre "Tu vas manger ?"
    noam sourire "Ouais. Je sors du gymnase."
    lysa reflexion "Avec Iris ?"
    noam surpris "Et Elias. Pourquoi ?"
    lysa blase "Elle m'a proposé d'y aller aussi. Enfin, elle m'a dit que si je continuais à rester assise, j'allais finir par fusionner avec le canapé."
    noam sourire "Ça ressemble bien à Iris."
    lysa neutre "Je vais peut-être y aller demain. Mais lui répète pas ça."
    noam sourire "Promis."
    lysa taquin "Et si elle demande, c'était mon idée."
    $ kd_direct.end()
    $ hideGroup()
    return

# Durée : 0m19 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_CAFETERIA_SOIR:
    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_152
    scene bg_cafeteria at adaptive_fullscreen, day2_polish_evening with Dissolve(.4)

    $ current_period = "Soir"

    $ showGroup([
        ("noam", "neutre", 0.10),
        ("kael", "neutre", 0.28),
        ("tomas", "neutre", 0.46),
        ("elen", "content", 0.70),
        ("nyra", "neutre", 0.90),
    ])
    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.6)
    $ kd_direct.begin("casual", auto=False)
    think "Je retrouve Kael, Tomas, Elen et Nyra à une table. Kael me fait de la place à côté de lui."
    elen joie "Noam, viens ! Kael était en train de nous expliquer comment ils mangent dans l'espace. Apparemment, on peut perdre son repas juste en lâchant son plateau au mauvais endroit."
    $ kd_direct.two_shot("elen", "kael", duration=.40)
    kael calme "Pas dans les modules où on a la gravité artificielle. Mais dans certaines zones techniques, il faut fixer tout ce qu'on utilise. Une fois, j'ai ouvert un placard sans vérifier ce qu'il y avait dedans. J'ai passé la moitié de ma pause à récupérer des sachets de thé."
    nyra sourire "J'ai déjà vu un technicien en retrouver un dans sa combinaison deux jours plus tard. Il était persuadé qu'on lui avait fait une blague."
    tomas raison "Ça devait être des sachets individuels, alors. Ceux qu'on trouve chez moi sont conditionnés ensemble dans une sorte de boîte... Il y en a un au jasmin que j'aime bien, mais j'en trouve presque jamais."
    elen content "Je vais voir si Goumi en a !"
    kael sourire "T'es pas obligée de te lever chaque fois que quelqu'un parle de nourriture, tu sais."
    "Elen est déjà partie. Je profite de sa chaise libre pour y poser ma tablette."
    $ kd_direct.end()
    play sound sfx_door
    $ showGroup([
        ("noam", "neutre", 0.06),
        ("kael", "neutre", 0.21),
        ("tomas", "neutre", 0.39),
        ("mara", "neutre", 0.55),
        ("nyra", "neutre", 0.92),
    ])
    $ kd_direct.begin("casual", auto=False)
    mara fatigue "Vous avez fini de monopoliser cette table ? J'ai essayé de manger toute seule hier, je me suis fait chier comme un rat mort."
    nyra neutre "Il y a une chaise à côté de Tomas. Elen est partie chercher du thé, elle va revenir."
    "Mara s'assoit. Tomas rapproche son plateau pour lui laisser de la place."
    mara taquin "Fais pas cette tête, je vais pas te piquer ta bouffe. Par contre, si quelqu'un veut du pain, j'en ai pris deux morceaux de trop."
    tomas raison "Je veux bien un petit bout. Enfin... un tout petit."
    "Mara lui coupe un morceau. Elen revient avec deux tasses qu'elle pose devant Tomas."
    $ kd_direct.end()
    $ showGroup([
        ("noam", "neutre", 0.06),
        ("kael", "neutre", 0.21),
        ("tomas", "neutre", 0.39),
        ("mara", "neutre", 0.55),
        ("elen", "content", 0.70),
        ("nyra", "neutre", 0.92),
    ])
    $ kd_direct.begin("casual", auto=False)
    elen content "Ils ont pas de jasmin en sachets, mais Goumi m'a proposé du thé vert et un mélange aux fleurs. J'ai pris les deux parce que je savais pas lequel tu préférais."
    tomas sourire "Merci beaucoup ! Tu sais, si on pouvait en acheter normalement chez nous, j'irais sûrement de temps en temps en chercher pour mes collègues. Ça changerait un peu de ce qu'on boit tous les jours."
    mara neutre "Vous vous voyez déjà faire vos courses ? On sait même pas si on aura de quoi payer. Chez moi, y a des gens qui tiennent le mois uniquement parce que Kami leur garantit de quoi manger. Je vois pas qui va leur donner de l'argent si ça s'arrête."
    tomas reflechit "Mais on peut autoriser les échanges sans supprimer les bons, non ? Je dis pas que c'est ce qu'elle va écrire, mais rien ne nous oblige à revenir exactement au système d'avant. Il y a sûrement des choses qu'on pourrait garder."
    nyra raison "C'est une des questions à poser demain. Pour le moment, on n'a ni les dispositions sur les bons ni celles sur les prix."
    mara mefiant "Ouais, bah moi je vais pas voter pour du vide en me disant qu'on réglera les problèmes plus tard. Un truc comme ça, tu le rates, c'est pas nous qui allons faire la queue le lendemain pour nourrir nos gosses."
    "Kael me demande de lui passer le pain. Elen se penche au-dessus de la table pour renifler la tasse que Tomas n'a pas encore touchée."
    elen surpris "Oh, ça sent le savon ! Tomas, t'es sûr que c'est le bon ?"
    tomas raison "C'est le mélange aux fleurs. Tu peux prendre l'autre si tu veux, j'ai pas encore bu dedans."
    "Elen choisit finalement la tasse de thé vert. Tomas remue son thé quelques secondes, puis se tourne vers Mara."
    tomas hesitation "Il y a quand même des gens pour qui les bons ne suffisent pas aujourd'hui. Ryn nous a expliqué ce matin qu'ils partageaient parfois une ration à trois. Ils auraient peut-être envie d'essayer autre chose, même si... enfin, même si ça comporte des risques."
    mara neutre "Je te parle de gens que je connais. Pas des pompes. Des familles qui ont rien de côté, qui peuvent pas aller se chercher un autre boulot parce qu'on leur dit que maintenant, faut gagner plus."
    tomas raison "Je comprends, mais tu pars du principe que ces gens-là préféreraient garder le système actuel. C'est surtout ça qui me gêne. Tu leur as pas demandé, et moi non plus d'ailleurs. Peut-être qu'ils préféreraient pouvoir se débrouiller autrement."
    $ kd_direct.two_shot("mara", "tomas", duration=.40)
    mara mefiant "Attends. T'es en train de m'expliquer que je connais pas les gens avec qui je vis ? Ça fait depuis ce matin que je t'écoute parler de ce qui serait mieux pour tout le monde. Tu sais au moins comment ils vivent, chez moi ?"
    tomas inquiet "Non, évidemment. Mais tu peux les connaître très bien et ne pas être d'accord avec eux sur ce sujet. Je voulais pas dire que tu les représentais mal."
    mara colere "Bah c'est exactement ce que t'es en train de dire ! Tu me connais depuis hier et tu vas déjà m'expliquer comment je dois représenter les miens ?"
    nyra raison "Mara, il ne remet pas en cause ta place ici. Et Tomas, arrête un instant. Vous n'avez pas le texte et vous êtes en train de vous disputer sur des conséquences que personne ne connaît."
    "Mara reprend sa fourchette, mais ne mange pas. Tomas pose sa tasse devant lui."
    tomas inquiet "Désolé. J'aurais pas dû le formuler comme ça. Mais... je suis toujours plutôt pour l'idée, et j'aimerais pouvoir le dire sans que tu te mettes en colère chaque fois que je ne suis pas d'accord avec toi."
    $ kd_direct.end()
    stop music fadeout .15
    play sound "audio/sfx_creak.mp3" volume .75
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "mara", duration=.20, hold=0)
    $ kd_queue_character_motion("mara", "anger")
    mara colere "PUTAIN, MAIS TU VAS ARRÊTER ?!"
    $ kd_direct.end()
    $ showGroup([
        ("noam", "inquiet", 0.06),
        ("kael", "neutre", 0.21),
        ("tomas", "peur", 0.47),
        ("mara", "colere", 0.58),
        ("elen", "peur", 0.76),
        ("nyra", "raison", 0.94),
    ])
    with hpunch
    "Mara se lève d'un coup et attrape Tomas par le col de son tee-shirt. Il se cogne contre le bord de la table en se redressant."
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("wide", duration=.15, hold=0)
    "Plus personne ne parle. Kael a cessé de mâcher. Nyra pose lentement sa tasse et Elen fixe la caméra au-dessus de la porte."
    pause .8
    $ kd_direct.shot("reaction", "elen", duration=.30, hold=0)
    elen peur "{size=-5}Mara... Lâche-le tant qu'elle ne t'a pas vue.{/size}"
    "Mara ne bouge plus. Ses yeux remontent vers la caméra. Elle devient livide."
    $ kd_direct.shot("close", "mara", duration=.40, hold=0)
    mara peur "..."
    "Elle lâche brusquement le col de Tomas. Lui aussi regarde la caméra, sans même remettre son tee-shirt en place."
    pause 1.2
    $ kd_direct.shot("wide", duration=.35, hold=0)
    "J'attends le bruit. L'annonce. N'importe quoi. Je n'ose même plus regarder Mara."
    pause 1.5
    elen peur "{size=-5}Pourquoi... pourquoi elle dit rien ?{/size}"
    $ kd_direct.shot("medium", "nyra", duration=.45, hold=0)
    nyra raison "Ici, les Commandements ne s'appliquent pas."
    pause 1.0
    $ kd_direct.end()
    $ j2_mara_aggression_seen = True
    $ hideGroup()
    jump _2_CHAMBRE_SOIR

label _2_CHAMBRE_SOIR:
    # Label conservé pour les anciens trajets et sauvegardes. Plus de scène
    # de douche ni de coucher : la journée s'achève sur l'incident.
    $ current_scene_active = None
    $ pnc_room = None
    stop music fadeout .5
    stop day2_polish_ambience fadeout .3
    scene black with Dissolve(.7)
    call end_day("3", sleeping=False) from _call_end_day_23
    jump _3_CANON

default j2_mara_aggression_seen = False
default j2_wakeup_trace_attempts = 0
default j2_vote_codex_unlocked = False
default j2_vote_arguments = []
# Journal local : ne modifie pas les arguments globaux ni les récompenses.
default j2_vote_discovered_this_run = []
default day2_observation_route_mara_seen = False
default day2_observation_route_lysa_seen = False
default day2_observation_route_elen_seen = False
default day2_observation_route_sael_seen = False
default j2_vote_positions = {
    "lysa": "unknown",
    "elias": "unknown",
    "kael": "unknown",
    "mara": "unknown",
    "julian": "unknown",
    "iris": "unknown",
    "elen": "unknown",
    "ryn": "unknown",
    "sael": "unknown",
    "tomas": "unknown",
    "nyra": "unknown",
}

init 3 python:
    DAY2_VOTE_COLUMNS = [
        ("for", "POUR"),
        ("unknown", "INCONNU"),
        ("against", "CONTRE"),
    ]

    DAY2_VOTE_ARGUMENTS = {
        "approvisionnement": {
            "title": "Inégalités entre les districts",
            "category": "Risque économique",
            "summary": "Les districts n'affrontent ni les mêmes pénuries ni les mêmes chances d'accéder aux biens.",
            "origin": "Entendu lors d'un échange avec Lysa et Elias.",
        },
        "rationnement": {
            "title": "Bons de rationnement",
            "category": "Organisation quotidienne",
            "summary": "Les demandes officielles et les bons structurent déjà l'accès aux biens essentiels.",
            "origin": "Relevé dans la discussion avec Kael.",
        },
        "orbite": {
            "title": "Risque de dépressurisation",
            "category": "Sécurité",
            "summary": "Sur Orbite, une sanction qui perce une coque peut condamner tout un module.",
            "origin": "Décrit par Kael en salle d'observation.",
        },
        "derogations_complexes": {
            "title": "Dérogations trop complexes",
            "category": "Accès administratif",
            "summary": "Sur Terre, obtenir certains aliments ou objets hors des bons habituels exige une demande de dérogation.",
            "origin": "Découvert en parlant avec Elen à la cafétéria.",
        },
        "valeur_travail": {
            "title": "Valeur du travail",
            "category": "Organisation collective",
            "summary": "L'entraide protège chacun, mais elle repose sur la contribution de tous ceux qui peuvent travailler.",
            "origin": "Expliqué par Sael à partir de la vie de son village.",
        },
    }

    DAY2_ARGUMENT_TITLE_ALIASES = {
        "Difficulté d'approvisionnement": "Inégalités entre les districts",
        "Faiblesse d'Orbite": "Risque de dépressurisation",
    }

    DAY2_VOTE_CHARACTER_ORDER = ["lysa", "elias", "kael", "mara", "julian", "iris", "elen", "ryn", "sael", "tomas", "nyra"]
    DAY2_VOTE_CHARACTERS = {
        "lysa": {"name": "Lysa", "portrait": "images/character/lysa/portrait.png"},
        "elias": {"name": "Elias", "portrait": "images/character/elias/portrait.png"},
        "kael": {"name": "Kael", "portrait": "images/character/kael/portrait.png"},
        "mara": {"name": "Mara", "portrait": "images/character/mara/portrait.png"},
        "julian": {"name": "Julian", "portrait": "images/character/julian/portrait.png"},
        "iris": {"name": "Iris", "portrait": "images/character/iris/portrait.png"},
        "elen": {"name": "Elen", "portrait": "images/character/elen/portrait.png"},
        "ryn": {"name": "Ryn", "portrait": "images/character/ryn/portrait.png"},
        "sael": {"name": "Sael", "portrait": "images/character/sael/portrait.png"},
        "tomas": {"name": "Tomas", "portrait": "images/character/tomas/portrait.png"},
        "nyra": {"name": "Nyra", "portrait": "images/character/nyra/portrait.png"},
    }

    def day2_vote_argument_count():
        day2_sync_argument_titles()
        return sum(1 for arg_id in DAY2_VOTE_ARGUMENTS if arg_id in store.j2_vote_arguments)

    def day2_sync_argument_titles():
        changed = False
        if persistent.unlocked_arguments is None:
            persistent.unlocked_arguments = []
            changed = True
        if persistent.unlocked_vote_argument_ids is None:
            persistent.unlocked_vote_argument_ids = []
            changed = True
        if persistent.unlocked_dossier_args is None:
            persistent.unlocked_dossier_args = []
            changed = True
        for old_title, new_title in DAY2_ARGUMENT_TITLE_ALIASES.items():
            if old_title in store.arguments:
                store.arguments.remove(old_title)
                if new_title not in store.arguments:
                    store.arguments.append(new_title)
            if old_title in persistent.unlocked_arguments:
                persistent.unlocked_arguments.remove(old_title)
                if new_title not in persistent.unlocked_arguments:
                    persistent.unlocked_arguments.append(new_title)
                changed = True

        for arg_id in persistent.unlocked_vote_argument_ids:
            if arg_id in DAY2_VOTE_ARGUMENTS and arg_id not in store.j2_vote_arguments:
                store.j2_vote_arguments.append(arg_id)
                changed = True

        for arg_id in persistent.unlocked_dossier_args:
            if arg_id in DAY2_VOTE_ARGUMENTS and arg_id not in store.j2_vote_arguments:
                store.j2_vote_arguments.append(arg_id)
                changed = True

        # Compatibilité des sauvegardes ayant débloqué le titre avant l'ID.
        for arg_id, arg_data in DAY2_VOTE_ARGUMENTS.items():
            if arg_data["title"] in store.arguments or arg_data["title"] in persistent.unlocked_arguments:
                if arg_id not in store.j2_vote_arguments:
                    store.j2_vote_arguments.append(arg_id)
                if arg_id not in persistent.unlocked_dossier_args:
                    persistent.unlocked_dossier_args.append(arg_id)
                    changed = True
        for arg_id in getattr(store, "j2_vote_arguments", []):
            if arg_id in DAY2_VOTE_ARGUMENTS:
                title = DAY2_VOTE_ARGUMENTS[arg_id]["title"]
                if title not in store.arguments:
                    store.arguments.append(title)
                if title not in persistent.unlocked_arguments:
                    persistent.unlocked_arguments.append(title)
                    changed = True
                if arg_id not in persistent.unlocked_vote_argument_ids:
                    persistent.unlocked_vote_argument_ids.append(arg_id)
                    changed = True
                if arg_id not in persistent.unlocked_dossier_args:
                    persistent.unlocked_dossier_args.append(arg_id)
                    changed = True
                    if hasattr(store, "dossier_unlocked_args"):
                        store.dossier_unlocked_args[arg_id] = True
        if changed:
            renpy.save_persistent()

    def day2_vote_add_argument(arg_id):
        if arg_id not in DAY2_VOTE_ARGUMENTS:
            return False
        if getattr(store, "current_day", 0) == 2 and arg_id not in store.j2_vote_discovered_this_run:
            store.j2_vote_discovered_this_run.append(arg_id)
        day2_sync_argument_titles()
        title = DAY2_VOTE_ARGUMENTS[arg_id]["title"]
        if title not in store.arguments:
            store.arguments.append(title)
        # Persistance globale (conservée entre parties/sauvegardes).
        if persistent.unlocked_arguments is None:
            persistent.unlocked_arguments = []
        if persistent.unlocked_vote_argument_ids is None:
            persistent.unlocked_vote_argument_ids = []
        if persistent.unlocked_dossier_args is None:
            persistent.unlocked_dossier_args = []
        if title not in persistent.unlocked_arguments:
            persistent.unlocked_arguments.append(title)
        if arg_id not in persistent.unlocked_vote_argument_ids:
            persistent.unlocked_vote_argument_ids.append(arg_id)
        if arg_id not in persistent.unlocked_dossier_args:
            persistent.unlocked_dossier_args.append(arg_id)
        if arg_id not in store.j2_vote_arguments:
            store.j2_vote_arguments.append(arg_id)
        # Le dossier est l'unique point de notification et de déblocage visuel.
        unlock_dossier_arg(arg_id)
        renpy.save_persistent()
        chapter1_check_complete_dossier()
        renpy.restart_interaction()
        return True

    def day2_vote_position_dragged(char_id, drags, drop):
        if drop is None:
            renpy.restart_interaction()
            return
        target = getattr(drop, "drag_name", "")
        if target.startswith("day2_vote_col_"):
            store.j2_vote_positions[char_id] = target.replace("day2_vote_col_", "")
        renpy.restart_interaction()

    def day2_vote_card_xy(char_id):
        col = store.j2_vote_positions.get(char_id, "unknown")
        col_index = {"for": 0, "unknown": 1, "against": 2}.get(col, 1)
        items = [cid for cid in DAY2_VOTE_CHARACTER_ORDER if store.j2_vote_positions.get(cid, "unknown") == col]
        idx = items.index(char_id) if char_id in items else 0
        return (31 + col_index * 340 + (idx % 2) * 154, 90 + (idx // 2) * 118)

    def day2_argument_drop(drags, drop, arg_id):
        if drop is not None and getattr(drop, "drag_name", "") == "day2_briefcase_drop":
            return bool(day2_vote_add_argument(arg_id))
        # L'échec du dépôt replace la carte au départ et garde l'écran ouvert.
        renpy.restart_interaction()
        return False


# Compatibilité : les anciens écrans de dépôt ne sont plus des interactions.
screen vote_argument_briefcase(arg_id, argument_data, card_drag_name, drop_drag_name, drop_handler):
    timer .01 action [Function(day2_vote_add_argument, arg_id), Return(True)]

screen day2_argument_deposit_success(arg):
    timer .01 action Return(True)

screen day2_quick_vote_notes():
    pass

screen day2_current_vote_codex():
    tag menu
    modal True
    zorder 200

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
                    text _("Prochain vote") size 48 color "#daeaf5" font "fonts/Rajdhani-SemiBold.ttf"
                textbutton _("Retour"):
                    xalign 1.0
                    yalign 0.5
                    xsize 150
                    background Solid("#1a2530")
                    hover_background Solid("#2d3a45")
                    text_color "#dff8ff"
                    action Return()

            hbox:
                spacing 22

                frame:
                    xsize 480
                    yfill True
                    padding (22, 18)
                    background Solid("#0d2230")
                    viewport:
                        xfill True
                        yfill True
                        mousewheel True
                        scrollbars "vertical"
                        vbox:
                            spacing 12
                            text _("Vote en cours") size 30 color "#dff8ff" font "fonts/Rajdhani-SemiBold.ttf"
                            text _("Ça serait bien qu'on réautorise le commerce comme avant.") size 22 color "#dff8ff"
                            text _("Moment prévu : Jour 3, 14h00") size 19 color "#9ed8ff"
                            text _("Résumé neutre") size 21 color "#70c6e8"
                            text _("Le texte promet une circulation plus libre des biens. Ses effets restent incertains selon les districts, les procédures et les risques locaux.") size 20 color "#b8d8e4"
                            null height 8
                            text _("Arguments disponibles") size 24 color "#dff8ff" font "fonts/Rajdhani-SemiBold.ttf"
                            text _("Retrouvés durant cette partie : [len(j2_vote_discovered_this_run)] / 5") size 17 color "#9ed8ff"
                            for arg_id in ["approvisionnement", "rationnement", "orbite", "derogations_complexes", "valeur_travail"]:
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
                                            if arg_id in j2_vote_discovered_this_run:
                                                text kd_tr(arg["origin"]) size 15 color "#74a8ba"
                                            else:
                                                text _("Déjà débloqué") size 15 color "#74a8ba"
                                else:
                                    frame:
                                        xfill True
                                        padding (12, 12)
                                        background Solid("#111820")
                                        text _("Argument non découvert") size 18 color "#526d79"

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
                                        text _("Glisse les portraits. Ce sont tes hypothèses.") xalign 0.5 size 16 color "#6797aa"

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

screen day2_argument_briefcase(arg_id):
    $ arg = DAY2_VOTE_ARGUMENTS[arg_id]
    use vote_argument_briefcase(arg_id, arg, "day2_argument_card", "day2_briefcase_drop", day2_argument_drop)

label day2_play_wakeup_trace:
    call trace_qte_run(mg_id="trace_day2_wakeup", title=_("RÉVEIL — JOUR 2"), path_type="curve_right", time_limit=6.0, wait_time=1.2, tolerance=55, max_errors=4, anchor_x=960, anchor_y=620, required=True) from _call_trace_qte_run_2
    return True

label day2_collect_vote_argument(arg_id):
    $ day2_vote_add_argument(arg_id)
    return



