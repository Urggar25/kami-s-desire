# Les Dévorés — J19 : la première possibilité de sortir du silence.
# Quatre temps : Iris, recherche Yanma, fouille exigée, doute sur Iris.
# La nourriture conservée est celle du partage de J18, pas un stock nouveau.
default _devoures_j19_iris_had_food = False
default devoures_j19_yanma_project = False
default devoures_j19_ryn_response = "refus"

label devoures_j19:
    $ current_day = 19
    $ day_id = 19
    $ roadmap_set_current("day_devoures_19")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    $ devoures_j19_yanma_project = False
    $ devoures_j19_ryn_response = "refus"
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(6.0,1.3) with dissolve
    $ _devoures_j19_iris_had_food = devoures_j18_iris_portions > 0
    if _devoures_j19_iris_had_food:
        "Sur le bureau, le sachet contient toujours les deux petites parts pour Iris. J'en sors une. J'ai déjà la bouche ouverte quand je la remets dedans."
        "Je ferme le sachet et je le prends par le coin."
        $ current_scene_active = "_DEV19_IRIS"
    else:
        "Je cherche mon verre à tâtons, puis j'allume la tablette. Iris n'a pas écrit."
        $ current_scene_active = "_DEV19_IRIS_SANS_REPAS"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures19_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures19_walk_iris
    $ current_scene_active = None
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play sound "audio/sfx_knock.mp3" volume .24
    "Je frappe. J'attends assez longtemps pour me demander si je devrais recommencer."
    iris fatigue "Entre... C'est ouvert."
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2)
    $ showGroup([("iris","fatigue",.32),("noam","inquiet",.69)], instant=True)
    "Elle essaie de se redresser sur un coude. Son bras cède un peu ; elle tire l'oreiller contre le mur et s'y appuie."
    $ kd_queue_character_motion("iris", "exhausted")
    iris fatigue "Laisse-moi... une seconde."
    if _devoures_j19_iris_had_food:
        noam neutre "J'ai gardé tes parts d'hier. Tomas a..."
        "Elle attrape le premier morceau et le mange avant que j'aie fini. Elle tient déjà le second. Elle s'arrête pour souffler, puis l'avale aussi."
        $ devoures_j18_iris_portions = 0
        iris fatigue "Attends. Tomas, quoi ?"
        noam raison "La deuxième part, c'était la sienne."
        "Elle regarde le papier vide. Elle replie un coin qu'elle vient d'aplatir."
        iris fatigue "Et lui, il a rien mangé ? Merde. Je lui écrirai."
        noam sourire "Je suis content que t'aies réussi à manger. J'arrêtais pas de me demander si ça passerait."
        "Elle essaie de poser le papier sur la chaise. Je lui rapproche la chaise plutôt que de le lui reprendre."
    else:
        noam inquiet "Ça va mieux ce matin ?"
        iris fatigue "Pas vraiment. Tu peux rapprocher la chaise ? J'arrive pas à atteindre l'eau."
        "Je rapproche la chaise. Elle prend la bouteille à deux mains et la repose sans boire."
    $ close_up("iris", t=.14)
    noam inquiet "T'as encore la tête qui tourne ?"
    iris fatigue "Quand je bouge, oui."
    noam raison "Hier tu m'as demandé de t'accompagner à l'infirmerie si ça recommençait."
    iris fatigue "Je sais. J'y vais pas."
    noam inquiet "Qu'est-ce qui a changé ? Je peux marcher avec toi. On s'arrête autant que tu veux."
    iris agace "Non, Noam. Laisse-moi ici."
    noam raison "Mais si on attend encore et que tu te sens plus mal, je..."
    iris colere "J'ai dit non. S'il te plaît."
    $ release_cam(t=.16)
    "Je m'étais déjà levé. Je me rassois, les mains à plat sur les genoux."
    noam fatigue "D'accord. On n'y va pas. Tu veux que je reste encore un peu ?"
    iris fatigue "Une minute. Tu peux laisser la bouteille là ?"
    noam neutre "Oui."
    "Elle s'allonge sans enlever sa main de la bouteille. J'attends que sa respiration se calme avant de sortir."
    $ hideGroup()
    stop music fadeout .9

    $ current_period = "Matin"
    $ scripted_room_current = "chambre"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures19_exit_iris
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Dans le couloir, je relis une ancienne demande d'assistance. « Reçue ». « En cours de traitement ». Les mêmes deux phrases sur toutes les lignes."
    "Je pourrais encore aller voir Nyra. Elle me dirait qu'elle relance Kami, et moi je lui demanderais de relancer une fois de plus."
    "J'ouvre une nouvelle demande et je tape le début du prénom d'Iris. Je ferme la page. Elias saura peut-être qui on peut joindre sans repasser par ce formulaire."
    $ current_scene_active = "_DEV19_MAINTENANCE"
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures19_walk_maintenance
    $ current_scene_active = None
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_daily_02, fadein=1.2)
    $ showGroup([("elias","fatigue",.18),("kael","reflexion",.49),("noam","neutre",.81)], instant=True)
    "Elias tient une plaque de contact par les bords. Kael libère un coin de l'établi quand il me voit."
    kael inquiet "T'étais chez Iris ?"
    if _devoures_j19_iris_had_food:
        noam fatigue "Elle a mangé les deux parts qu'on lui avait gardées. Mais elle arrive à peine à se redresser. Elle veut pas aller à l'infirmerie."
    else:
        noam fatigue "Elle arrivait même pas à prendre sa bouteille. Elle veut pas aller à l'infirmerie."
    noam raison "Je voudrais parler à quelqu'un qui puisse venir la voir. Pas envoyer encore un truc que Kami va marquer comme reçu."
    elias reflexion "T'as essayé le terminal de l'infirmerie ?"
    noam agace "C'est celui qu'elle a utilisé ! J'ai retrouvé ses demandes, pas une personne à appeler."
    "Elias pose la plaque sans la lâcher tout de suite."
    elias raison "Le terminal tout seul ira pas plus loin. Je peux tester les prises d'ici, mais tout ce qui sort passe par les relais de la station."
    noam reflexion "Et la radio au sas ?"
    elias raison "De ce que j'ai vu, elle reçoit les messages des navettes. Je peux pas te dire qu'elle a accès à un relais sur Terre."
    kael reflexion "Une navette a pas besoin de nous entendre parler pour savoir à quelle porte aller. Elle reçoit bien un signal quelque part."
    "Il tourne un boîtier vers lui. Elias récupère la vis qui allait tomber par le côté."
    noam inquiet "Ça nous aiderait à demander de l'aide ?"
    kael neutre "Pour une navette ? Pas avec ça. Attends, c'est pas à une navette que je pensais. J'ai vu des messages codés dans un vieux dossier... Il y avait une image, avec des points espacés."
    elias reflexion "Un dossier de quoi ?"
    kael reflexion "Des transmissions spatiales. Ça s'appelait les ondes Yanma. J'avais gardé le nom parce que j'avais jamais entendu personne en parler."
    $ close_up("kael", t=.16)
    kael raison "Tu transmettais un signal, pas une conversation. Si quelqu'un savait quoi écouter, il pouvait récupérer un message. Je me demande si le dossier montrait l'émetteur."
    noam inquiet "Un message, ça me suffit. Je veux pas raconter sa vie à quelqu'un. Je veux lui dire où elle est."
    $ release_cam(t=.16)
    $ kd_music_cue(audio.music_friendship_01, fadein=2.0, fadeout=.6)
    "Kael pousse son tabouret du pied pour se rapprocher de l'établi. Il prend une plaque, puis la repose presque aussitôt."
    kael raison "J'ai envie de voir à quoi ça ressemblait. Si j'arrive à retrouver le dossier, je peux te dire si ça ressemble à quelque chose qu'on a ici."
    elias raison "Commence par ça. Les boîtiers sont déjà ouverts, mais il manque des pièces dans deux d'entre eux. Et rien ne prouve qu'il y ait quelqu'un qui écoute encore ces signaux."
    kael neutre "Oui. Je te demande pas de me laisser les brancher."
    noam reflexion "Tu sais où chercher ?"
    kael raison "Tomas. Il connaît les vieux dossiers d'Archive mieux que moi. Je lui demanderai s'il a vu le même."
    elias reflexion "Pour chercher, oui. Mais relisez bien la règle avant de faire autre chose : « Il est interdit d'initier un contact vers l'extérieur par le biais des appareils de communication. » Un message codé, ça reste un message."
    noam raison "Je sais. On envoie rien aujourd'hui."
    kael neutre "Je vais voir Tomas. Si je retrouve la page, je te la montre avant qu'on touche à quoi que ce soit."
    "Il prend sa tablette et oublie le boîtier ouvert. Elias le ramène de son côté."
    noam fatigue "Dis-moi quand même si tu trouves rien. J'ai déjà assez de gens qui me laissent attendre."
    kael raison "D'accord."
    $ devoures_j19_yanma_project = True
    $ unlock_codex_page("ondes_yanma")
    $ hideGroup()
    stop music fadeout .7

    $ current_period = "Après-midi"
    "Je note « Yanma » avant de ranger ma tablette. J'ai de l'eau dans ma chambre ; je rentre sans passer par la cafétéria."
    $ current_scene_active = "_DEV19_DORTOIR"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_maintenance") from _call_devoures19_exit_maintenance
    call CORRIDOR_NAVIGATION("maintenance") from _call_devoures19_walk_dortoir
    $ current_scene_active = None
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_suspicion, fadein=1.2)
    "J'arrive devant les chambres. Ryn s'écarte pour me laisser passer, puis il me dit mon prénom."
    $ showGroup([("ryn","fatigue",.31),("noam","neutre",.70)], instant=True)
    ryn fatigue "Noam. T'as une minute ?"
    noam neutre "Si c'est pour la clé, il reste rien dans le bac."
    ryn reflexion "Je sais. C'est pour chez toi. Ça t'embête si je regarde ?"
    $ close_up("ryn", t=.14)
    noam surpris "Si tu regardes quoi ?"
    ryn raison "Ton tiroir. Là où t'avais mis le sac. On regarde tous les deux, je touche à rien si tu veux."
    "Je garde le badge serré dans la main. J'étais déjà en train de le tendre vers la porte."
    $ release_cam(t=.12)
    if devoures_j17_brought_food:
        noam colere "J'étais le seul à apporter mon sac. T'étais là quand Elen a noté ce que j'avais donné. Et tu viens me demander de fouiller chez moi ?"
    else:
        noam colere "Tu me demandes d'ouvrir ma chambre parce que tu crois qu'il y reste à manger ? Tu te rends compte de ce que tu dis ?"
    if devoures_j18_position == "boycott":
        ryn agace "Hier, tu m'as laissé demander à Tomas. Aujourd'hui dès que je te pose une question, c'est chez toi que ça devient interdit."
    elif devoures_j18_position == "liberte":
        ryn agace "Hier, tu disais qu'on avait pas à répondre aux autres. Ça tombe bien pour toi, aujourd'hui."
    else:
        ryn agace "Je veux juste voir un tiroir. C'est toi qui parles de fouiller partout."
    "Ryn avance d'un pas. Il regarde la porte au lieu de me regarder."
    $ showGroup([("ryn","agace",.43),("noam","inquiet",.70)], instant=False)
    noam colere "Recule. Je vais pas ouvrir avec toi collé à mon épaule."
    ryn fatigue "Je bouge pas. Regarde-moi. Je veux juste savoir s'il reste quelque chose. Je saurais même pas quoi faire si je trouvais un bout de pain."
    menu (screen="critical_choice", noam_expr="hesitation", cc_prompt=_("Comment répondre à Ryn ?"), cc_targets={_("Accepter que Ryn fouille la chambre"): {"label": "_devoures_j19_fouille_acceptee_indisponible"}, _("Exiger que toutes les chambres soient fouillées"): {"label": "_devoures_j19_fouille_collective_indisponible"}}):
        "Refuser que Ryn fouille la chambre":
            $ devoures_j19_ryn_response = "refus"
            noam colere "Non. Tu rentres pas chez moi. Et si je me répète, c'est parce que tu me laisses pas finir."
        "Accepter que Ryn fouille la chambre":
            pass
        "Exiger que toutes les chambres soient fouillées":
            pass
    $ kd_queue_character_motion("ryn", "anger")
    ryn colere "Tu pourrais juste me montrer que c'est vide !"
    "Plus loin, une porte s'ouvre."
    $ group_enter("mara", "agace", x=.14)
    mara agace "On vous entend dans les chambres. Ryn, pourquoi t'es collé à sa porte ?"
    noam colere "Il veut regarder dans mes tiroirs."
    mara surpris "Et après c'est chez moi ? T'as gardé mon papier d'hier pour me demander d'ouvrir aussi ?"
    ryn agace "Tu me ressors encore ça. Je t'ai pas dit que j'allais chez toi."
    mara colere "Alors tu passes chez qui ? T'as vu quoi à part un bout de papier par terre ?"
    ryn raison "Pourquoi ça te fout en rogne si je t'ai même pas demandé ?"
    mara agace "Parce que je suis dans la chambre d'à côté et qu'on t'entend jusqu'au fond !"
    noam agace "Au vote sur ARCHIVE, ça te plaisait pas que des gens puissent lire tes affaires sans te demander. Viens pas me dire que c'est différent parce que c'est mon tiroir."
    ryn colere "ARCHIVE, on parlait de dossiers. Là, putain, je parle de manger."
    noam colere "Moi aussi j'ai faim, Ryn. Bouge."
    "Ryn se décale juste assez pour me laisser passer. Je passe le badge devant le lecteur. Il ne me dit pas qu'il me croit."
    $ hideGroup()
    stop music fadeout .8

    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je reste dans ma chambre jusqu'au soir. Quand je ressors pour rendre la carafe, j'entends des voix au bout du couloir."
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_suspicion, fadein=1.15)
    sael fatigue "Iris a encore dit non."
    lysa neutre "À l'infirmerie ?"
    "Je m'arrête avant le coin du mur. Elles ne m'ont pas vu."
    $ showGroup([("sael","fatigue",.33),("lysa","neutre",.70)], instant=True)
    sael raison "Je lui ai proposé d'y aller avec elle. Elle a dit non avant même que j'aie fini. C'est la troisième fois que je lui demande."
    lysa raison "Elle a mal et elle a peur. C'est pas contre toi."
    if _devoures_j19_iris_had_food:
        sael inquiet "Hier, c'est moi qui ai dit qu'elle devrait manger plus. Ce matin j'ai demandé à Noam si elle avait fini les deux parts. Je sais même pas pourquoi j'avais besoin de savoir ça."
        lysa raison "Tomas lui a donné la sienne parce qu'il le voulait. Elle lui a rien demandé."
    else:
        sael inquiet "Je suis passée la voir et j'ai regardé sa table avant de la regarder elle. J'étais venue pour lui apporter de l'eau."
        lysa raison "Ça arrive à tout le monde depuis trois jours. Ça veut pas dire qu'elle te cache quelque chose."
    if _devoures_j19_iris_had_food:
        sael fatigue "On peut plus lui proposer de l'aide sans qu'elle se braque. Mais pour les deux parts, personne a eu besoin de lui demander deux fois."
        lysa blase "Elle avait faim, Sael. On a tous faim."
    else:
        sael fatigue "Depuis hier, dès qu'on parle de nourriture, on se demande ce qu'on pourra lui garder. Je me surprends à compter sa part avant la mienne."
        lysa blase "Ben oui. Elle tient à peine debout."
    $ close_up("sael", z=1.55, t=.12)
    sael inquiet "Et si elle faisait semblant d'aller aussi mal pour qu'on lui donne plus à manger ?"
    stop music
    scene black
    $ release_cam(t=0.0)
    call devoures_day_end(19) from _call_devoures19_day_end
    jump devoures_j20

# Le calcul de durée doit porter sur les répliques réellement communes
# après vérification des branches conditionnelles et des choix.
