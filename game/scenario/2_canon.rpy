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
    play music "music/main_menu.mp3" fadein 2.0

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

    play music "music/bgm_system_override.mp3" fadein 1.0

    kami "Bonjour, mes petits représentants ! Rendez-vous à neuf heures à la cafétéria. L'urne a quelque chose pour vous."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Vous pouvez encore espérer que ce soit votre proposition. Ou prier pour que ce ne soit pas la vôtre."
    kami "Allez, une heure pour vous préparer. Je n'attendrai personne."

    $ blink()
    hide screen kami_broadcast_ui
    stop music fadeout 1.0

    # Réveil réel
    scene bg_chambre at adaptive_fullscreen with Dissolve(.45)
    play day2_polish_ambience "audio/sfx_clim.mp3" loop volume .09 fadein .6
    play music "music/bgm_introspective_atmosphere.mp3" fadein 1.0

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
    play music "music/bgm_quiet_routine.mp3" fadein 1.0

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
    iris blase "Si c'est médical."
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
    play music "music/bgm_system_override.mp3" fadein 0.8

    kami "Aaaah, mes petits survivants du petit-déjeuner ! Vous avez des mines superbes. Enfin... pour des gens qui pensent tous à leur testament."
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Il est neuf heures ! Onze représentants à l'heure... Nous sommes presque au complet. Presque."
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Je pourrais attendre notre retardataire. Après tout, quel beau geste démocratique ! Mais non. Il n'avait qu'à se lever."

    scene bg_diffusion_fier at adaptive_fullscreen with dissolve
    kami "La petite urne a parlé ! Votre premier amendement est sorti. Et je dois dire... il a beaucoup de personnalité. Enfin, grammaticalement parlant."
    $ bc_show("ryn", "surpris", px=-70, py=-50, pz=0.85)
    ryn neutre "T'accouches, oui ?!"
    $ bc_hide()
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Quelle délicatesse ! Une seconde, je déplie ce chef-d'œuvre."
    stop music fadeout .45
    play sound sfx_tambour
    pause 0.8
    pause .25

    kami "Je cite : « ça serait bien qu'on réautorise le commerce comme avant. »"
    pause .65
    play music "music/bgm_system_override.mp3" fadein 1.0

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
    play music "music/bgm_system_override.mp3" fadein 1.2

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
    kami "Amusez-vous bien, mes petits législateurs. Et souriez : le monde vous écoute."

    hide screen kami_broadcast_ui
    stop music fadeout 1.0

    pause .35
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_calm_not_peace.mp3" fadein 0.8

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
    iris fatigue "Arrête-toi là, Elias. Si tu commences à avoir des palpitations cet après-midi, je te laisse te débrouiller."
    "Elias éloigne un peu sa tasse d'Iris et la garde entre ses mains."
    $ kd_direct.two_shot("ryn", "nyra", duration=.40)
    ryn colere "J'en ai rien à foutre des framboises, moi. Chez moi, ça fait des mois qu'on attend du matériel pour les pompes. Si on doit encore remplir les mêmes demandes après le vote, je vois pas ce que ça nous apportera."
    nyra raison "Quelles pièces vous manquent ? On pourrait demander demain si l'amendement couvre aussi le matériel."
    ryn reflechit "Des joints, des roulements... J'ai pas les références sur moi, je les répare pas."
    elias raison "Ça dépend des modèles, mais je connais des ateliers qui en fabriquent. Si tu retrouves les références, montre-les-moi, je pourrai te dire si on en a chez nous."
    nyra raison "Notez ça. Et Tomas, garde-nous la formulation exacte de la proposition, qu'on puisse la comparer à celle de demain."
    tomas raison "Je vous envoie une copie à tous. Ce sera plus simple que de se passer les tablettes."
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
    play sound "audio/sfx_beep.mp3" volume .45
    $ j2_vote_codex_unlocked = True
    think "Ma tablette vibre. « Nouveau dossier de vote ». Parfait. La conversation s'annonce encore plus légère."

    jump _2_CAFETERIA_POST_ANNONCE

# Durée : 4m38 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_CAFETERIA_POST_ANNONCE:



    "Les tablettes des autres se mettent à sonner à leur tour."
    think "J'ouvre le dossier de vote reçu à l'instant. Pour l'instant, il reprend surtout la courte proposition que Kami vient de nous lire."
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("elias", "kael", duration=.40)
    elias inquiet "Merde ! Ma tablette... Elle est restée dans ma chambre. Kael, je peux voir la tienne ?"
    kael reflechit "Y a presque rien. Juste la proposition, sans les précisions. Un devoir rendu sans les annexes."
    $ kd_direct.shot("medium", "julian", duration=.4, hold=2)
    julian sourire "Justement ! On pourrait profiter du déjeuner pour comparer nos idées. Une discussion structurée, chacun son tour..."
    elias taquin "Attends, tu veux vraiment qu'on lève la main pour parler ?"
    julian sourire "Je parlais d'une méthode, Elias. Pas de te renvoyer à l'école."
    elen joie "Moi j'ai une idée ! On vote pour savoir qui commence !"
    iris blase "Oh non. Un vote pour organiser un débat sur un vote. On y est."
    $ kd_direct.two_shot("tomas", "mara", duration=.40)
    tomas inquiet "Techniquement, il faudrait d'abord définir si ce vote préparatoire est soumis à l'unanimité..."
    mara taquin "Tomas, si tu termines cette phrase, je vote contre toi personnellement."
    tomas inquiet "Mais je... non, d'accord. J'arrête."

    $ kd_queue_character_motion("julian", "sigh")

    $ kd_direct.two_shot("lysa", "julian", duration=.40)


    "Julian se sert un verre d'eau pendant que les conversations reprennent, beaucoup moins sérieusement qu'avant."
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
    sael reflechit "On s'est longtemps débrouillés seuls. Depuis la fermeture des passages, les bandes armées ne viennent plus jusqu'à nous. Ça, au moins, on ne peut pas le nier."
    $ kd_direct.end()
    stop music fadeout .45
    play sound "audio/sfx_creak.mp3" volume .35
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("field", "ryn", duration=.20, hold=0)
    ryn colere "Ah ouais ? Chez nous, il y a des gens qui meurent en essayant de franchir ces foutues frontières. Tu veux qu'on les remercie, aussi ?"
    $ kd_direct.shot("reverse", "sael", duration=.20, hold=0)
    sael mefiant "Je n'ai pas dit que la fermeture était juste pour tout le monde. J'ai dit que les attaques avaient cessé chez nous. Ce n'est pas la même chose."
    $ kd_queue_character_motion("ryn", "anger")
    $ kd_direct.shot("field", "ryn", duration=.18, hold=0)
    with hpunch
    ryn colere "C'est pratique, de pouvoir parler de paix quand on est du bon côté de la barrière !"
    $ kd_direct.shot("reverse", "sael", duration=.18, hold=0)
    sael colere "Et tu crois que je ne sais pas ce que c'est, de perdre des gens ?"
    ryn colere "Alors ne me parle pas comme si cette frontière nous avait tous sauvés !"
    $ kd_direct.shot("reaction", "elen", duration=.22, hold=0)
    $ kd_queue_character_motion("elen", "surprise")
    elen peur "Hé... On peut se calmer ?"
    sael mefiant "Je ne t'ai pas demandé d'être d'accord. Je te demande d'écouter."
    $ kd_direct.end()
    think "Personne n'élève plus la voix. Le silence n'a rien réglé."
    pause .65
    play music "music/bgm_calm_not_peace.mp3" fadein 1.8
    play sound "audio/sfx_creak.mp3" volume .35
    "Ryn repousse légèrement sa chaise. Je crois qu'il va partir, mais il reprend sa tasse et reste assis."
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("reaction", "elias", duration=.4, hold=2)
    elias reflechit "Et moi je parlais de boulons, il y a cinq minutes... J'ai l'air malin."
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


    think "Je quitte la cafétéria. Je vais garder les arguments dans mon dossier de vote. Je pourrai aussi y noter mes propres hypothèses sur les positions des autres, sans prétendre savoir ce qu'ils voteront."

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

    play music "music/bgm_quiet_routine.mp3" fadein 1.0

    think "Kael connaît les installations orbitales mieux que moi. Je vais essayer de le trouver en salle d'observation."
    think "Je peux aussi passer par les dortoirs, la cafétéria ou le couloir de l'infirmerie si je veux écouter les autres avant de le rejoindre."
    menu:
        "Consulter le dossier de vote":
            call screen day2_current_vote_codex
        "Partir à la rencontre des autres":
            pass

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
    mara mefiant "Franchement, toi, tu comptes vraiment voter et rentrer gentiment te coucher ?"
    sael mefiant "Oui. Si je n'ai aucune raison de rester debout."
    mara sourire "Oh, putain. C'est presque mignon."
    sael neutre "Qu'est-ce qui t'amuse ?"
    mara taquin "Tu vas vraiment voter et aller dormir comme si on savait ce qu'elle préparait ?"
    sael mefiant "Non. Je vais voter avant de décider que tout est perdu."
    noam taquin "Je peux me mettre entre vous ou je risque d'y rester ?"
    mara taquin "T'inquiète, Noam. Pour le moment, elle me fait juste la morale."
    sael raison "Je préférerais que tu me dises ce que tu ferais, toi."
    $ kd_direct.shot("reaction", "mara", duration=.4, hold=2)
    pause .3
    "Mara ouvre la bouche pour répondre, puis se ravise."
    mara mefiant "Je suis pas sûre qu'elle nous aurait donné une urne si ça pouvait vraiment lui poser problème."
    $ kd_direct.shot("medium", "sael", duration=.4, hold=2)
    sael mefiant "Je me pose la même question. Mais je vais quand même voter."
    mara stress "..."
    mara taquin "Bon. J'vais voir si Elias a une meilleure théorie du complot. Avec des boulons, si possible."
    sael neutre "Essaie de ne pas lui faire peur."
    mara sourire "Promis rien du tout."

    $ kd_direct.end()
    $ hideGroup()
    return

# Durée : 0m47 (lecture indicative à 200 mots/min ; hors déplacements, menus et minijeux).

label _2_APRES_MIDI_LYSA_ELIAS:

    $ day2_observation_route_lysa_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen with dissolve

    think "Lysa est adossée au mur, Elias face à elle."

    $ showGroup([
        ("elias", "neutre", -0.11),
        ("lysa", "triste", 0.25),
    ])

    $ kd_direct.begin("casual")
    $ kd_direct.place("elias", x=0.20)
    $ kd_direct.place("lysa", x=0.75)
    $ kd_direct.two_shot("elias", "lysa")
    elias ecoute "T'étais bizarrement silencieuse ce matin. Hier, tu arrivais à me répondre avant même que je finisse une phrase."
    lysa blase "J'ai écouté. Expérience nouvelle. Je recommande une fois par trimestre."
    elias sourire "T'as dû être très malade."
    lysa neutre "Merci, docteur. Ton diagnostic me touche."
    think "Je les rejoins. Lysa me laisse une place près du mur."
    $ kd_direct.end()
    $ showGroup([
        ("elias", "neutre", -0.11),
        ("noam", "inquiet", 0.13),
        ("lysa", "triste", 0.25),
    ])
    $ kd_direct.begin("comedy")
    $ kd_direct.place("elias", x=0.12, depth=1)
    $ kd_direct.place("noam", x=0.50, scale=0.94)
    $ kd_direct.place("lysa", x=0.88, depth=1)
    noam taquin "Vous avez fini de vous disputer ?"
    lysa blase "On n'a pas commencé. Elias a encore toutes ses dents."
    elias sourire "Je préfère qu'on garde cette méthode."
    noam inquiet "Lysa, t'as presque rien dit pendant le repas."
    lysa blase "J'essayais de voir combien de temps tu mettrais à le remarquer."
    noam inquiet "D'accord. Mauvaise question."
    elias ecoute "Elle m'a demandé combien de temps il fallait pour recevoir une pièce à Harmonie."
    $ kd_direct.interrupt("lysa")
    $ kd_direct.react("elias", "surprise")
    lysa blase "ELIAS."
    $ kd_queue_character_motion("elias", "embarrassed")
    elias gene "Quoi ? C'était pas un secret, si ?"
    lysa blase "Non. Laisse tomber."
    noam reflexion "Tu penses qu'on passera encore en dernier si tout se vend ?"
    $ kd_direct.profile("intimate")
    $ kd_direct.shot("medium", "lysa", duration=0.55)
    lysa reflexion "On n'a pas de quoi payer le premier prix. Et on a déjà des pénuries. Tu vois le calcul."
    noam inquiet "Ouais."
    elias reflechit "Je pensais surtout aux pièces détachées. Mais si vous pouvez même pas en acheter..."
    lysa taquin "Félicitations, tu viens de découvrir une économie."
    $ kd_queue_character_motion("elias", "laugh")
    elias rire "Je peux la redécouvrir demain avec des schémas si ça t'arrange."
    "Lysa a un petit sourire. Elle essaie aussitôt de le cacher."
    noam raison "Tu le diras pendant le débat ?"
    lysa blase "Évidemment. Mais je vais essayer de pas commencer par « vous êtes tous des idiots »."
    elias sourire "Ça te laisse pas beaucoup d'options."
    noam taquin "On va les noter avant qu'elle change d'avis."
    "Elias sort déjà sa tablette. Lysa soupire, mais elle ne lui demande pas de la ranger."

    $ kd_direct.end()
    call day2_collect_vote_argument("approvisionnement") from _call_day2_collect_vote_argument_approvisionnement

    think "Je note l'inquiétude de Lysa dans mon dossier de vote."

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
    kael reflechit "Si on peut enfin commander directement, ça nous aidera. Mais si ça multiplie les rotations et les équipages sans changer les règles de sanction, on augmente aussi le nombre de gens exposés."
    noam surpris "Exposés à quoi ?"
    $ kd_direct.shot("medium", "kael", duration=.65, hold=3)
    kael triste "Sur Orbite, si Kami décide de sanctionner quelqu'un, le tir peut traverser la coque."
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
    play music "music/bgm_quiet_routine.mp3" fadein 2.0
    think "J'ajoute ces deux points au dossier. Kael n'a pas dit qu'il voterait contre. Je ferais mieux de ne pas confondre son inquiétude avec une intention de vote."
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
    mara rire "Bah voilà ! C'était pas si compliqué !"
    think "Ils reprennent leur chemin sans m'avoir remarqué. Tomas a déjà recommencé à parler du mobilier."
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

    play music "music/bgm_calm_not_peace.mp3" fadein 1.0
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
        iris raison "Oui, fais ça. Et Noam, si t'as encore mal demain, tu passes me voir à l'infirmerie."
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
    lysa blase "Elle m'a proposé d'y aller aussi. Enfin, elle m'a dit que si je continuais à rester assise, j'allais finir par lui créer du travail."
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
    play music "music/bgm_quiet_routine.mp3" fadein .8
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
    tomas hesitation "Il y a quand même des gens pour qui les bons ne suffisent pas aujourd'hui. On l'a entendu ce matin avec les pièces des pompes. Ils auraient peut-être envie d'essayer autre chose, même si... enfin, même si ça comporte des risques."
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
        ("tomas", "inquiet", 0.47),
        ("mara", "colere", 0.58),
        ("elen", "peur", 0.76),
        ("nyra", "raison", 0.94),
    ])
    with hpunch
    "Mara se lève d'un coup et attrape Tomas par le col de son tee-shirt. Il se cogne contre le bord de la table en se redressant."
    $ kd_direct.begin("confrontation", auto=False)
    $ kd_direct.shot("reverse", "tomas", duration=.25, hold=0)
    tomas inquiet "Mara, lâche-moi ! Tu me fais mal !"
    "Je repousse ma chaise. Kael est déjà debout, à côté de Tomas."
    noam inquiet "Hé, arrête ! Il t'a rien fait !"
    kael mefiant "Mara. Lâche son tee-shirt."
    elen peur "Mais qu'est-ce que tu fais ?!"
    "Mara regarde Kael, puis ouvre la main. Tomas s'écarte et tire sur le col déformé de son tee-shirt."
    $ kd_direct.shot("medium", "nyra", duration=.35, hold=0)
    nyra raison "Éloigne-toi de lui. Va t'asseoir ailleurs, ou rentre dans ta chambre."
    mara fatigue "Putain..."
    "Elle prend son plateau et quitte la table sans regarder Tomas."
    $ kd_direct.end()
    $ showGroup([
        ("noam", "inquiet", 0.10),
        ("kael", "neutre", 0.28),
        ("tomas", "inquiet", 0.46),
        ("elen", "peur", 0.70),
        ("nyra", "neutre", 0.90),
    ])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("kael", "tomas", duration=.40)
    kael calme "Ça va ? Tu veux que j'aille chercher Iris ?"
    tomas inquiet "Non, ça va. C'est juste... Je préfère rentrer, si ça vous dérange pas. Merci pour le thé, Elen. Désolé, je l'ai même pas fini."
    "Tomas récupère sa tablette. Kael l'accompagne jusqu'à la porte."
    $ kd_direct.end()
    $ showGroup([
        ("noam", "inquiet", 0.20),
        ("elen", "peur", 0.50),
        ("nyra", "neutre", 0.80),
    ])
    pause .7
    "Elen ne touche plus à sa tasse. Elle regarde l'écran de la cafétéria."
    elen inquiet "Elle a rien eu... Vous avez vu ? Kami lui a rien fait."
    "Je lève les yeux vers l'écran. Il est toujours éteint."
    pause 1.0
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



