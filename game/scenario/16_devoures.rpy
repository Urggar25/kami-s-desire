default devoures_j16_versus = None

init python:
    # VERSUS J16 : Noam contre Ryn sur l'origine du manque de nourriture.
    # Arguments limités aux faits établis : relevé du quatorze, lecteur
    # d'étiquettes (Elias), réponse de Goumi, fouille de Nyra.
    # Timeline des propos (temps de jeu, avant pace=1.7) :
    #   0-5 montagnes | 5-8.5 Noam | 8.5-13.5 tout reçu | 13.5-18.5 sas
    #   18.5-22 Noam | 22-27 en douce | 27-32 deux jours
    # Les arguments chevauchent plusieurs propos : certains sont des
    # pièges s'ils sont lancés trop tôt (ex. « moitié pleine » dès 0,9 s).
    versus_register(
        "devoures_j16_ryn",
        opponent="ryn",
        win_x=1700,
        pace=1.7,
        title=_("CONCLAVE // LE STOCK DISPARU"),
        instruction=_("Le bon argument, au bon moment, sur la bonne contradiction."),
        script=[
            dict(expr="colere", time=5.0,
                 text=_("J'ai mangé ici tous les jours ! Y'avait des [[montagnes de caisses]], je les ai vues !"),
                 answer="lecteur", hit_expr="surpris",
                 reply=_("Des caisses, oui. T'en as ouvert combien pour voir si elles étaient pleines ?")),
            dict(who="noam", expr="determine", time=3.5,
                 text=_("Ryn, avant d'accuser quelqu'un, on regarde ce qu'on a vraiment reçu.")),
            dict(expr="agace", time=5.0,
                 text=_("Nyra a coché la réception du quatorze. [[Tout est arrivé]], c'est écrit !"),
                 answer="moitie", hit_expr="reflechit",
                 reply=_("Le relevé dit « reçue ». Il dit pas « pleine ». Elias vient de nous l'expliquer.")),
            dict(expr="raison", time=5.0,
                 text=_("Ou alors y'a encore des trucs [[qui traînent dans le sas]]. Elle a pas tout fouillé."),
                 answer="fouille", hit_expr="desaccord",
                 reply=_("Elle y a passé la nuit, Ryn. Même les caisses du fond.")),
            dict(who="noam", expr="raison", time=3.5,
                 text=_("On cherche ce qui s'est passé. Pas un nom à crier.")),
            dict(expr="colere", time=5.0,
                 text=_("C'est pareil ! [[Quelqu'un s'est servi en douce]], c'est tout !"),
                 answer="goumi", hit_expr="surpris",
                 reply=_("Goumi l'a dit : ce qu'on a reçu a été distribué. Ça ressemble pas à un cambriolage.")),
            dict(expr="agace", time=5.0,
                 text=_("Des montagnes de bouffe disparaissent pas [[en deux jours]] sans qu'on les vole !"),
                 answer="quantite", hit_expr="desaccord",
                 reply=_("On sait même pas s'il y avait des montagnes. On a compté des caisses, Ryn. Pas de la nourriture.")),
        ],
        arguments=[
            dict(id="lecteur", label=_("Le lecteur compte les caisses, pas leur contenu"), at=0.3, life=6.0),
            dict(id="sel", label=_("Lysa n'a plus trouvé de sel"), at=0.6, life=4.0),
            dict(id="moitie", label=_("Une caisse à moitié pleine est quand même « reçue »"), at=0.9, life=13.0),
            dict(id="menus", label=_("Les menus prédictifs d'Elen"), at=4.8, life=5.0),
            dict(id="fouille", label=_("Nyra a fouillé toute la nuit, caisses du fond comprises"), at=6.5, life=13.0),
            dict(id="livraison", label=_("La prochaine livraison est le vingt-et-un"), at=10.0, life=6.0),
            dict(id="goumi", label=_("Goumi : toute la nourriture reçue a été délivrée"), at=14.2, life=14.0),
            dict(id="elias", label=_("Elias a vu quelqu'un sortir avec des paquets"), at=16.3, life=6.0),
            dict(id="quantite", label=_("Personne ne sait combien on a vraiment reçu"), at=19.8, life=13.0),
            dict(id="sac", label=_("Le sac devant ma porte"), at=22.5, life=6.0),
        ],
    )


label devoures_j16:
    $ current_day = 16
    $ day_id = 16
    $ roadmap_set_current("day_devoures_16")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_reported_provisions = False
    $ devoures_requisition_choice = "cacher"
    $ devoures_public_stock = 0
    $ devoures_j16_refutations = 0
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_daily_01 fadein 1.0 if_changed
    play sound "audio/sfx_knock.mp3"
    "On frappe pendant que je tâtonne derrière la tablette pour couper le réveil. Je trouve le bouton au troisième coup."
    noam fatigue "Deux secondes !"
    "Je traverse la chambre en me frottant les yeux. Elle frappe encore quand je déverrouille."
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures16_lysa_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("noam","fatigue",.32),("lysa","neutre",.68)], instant=True)
    lysa blase "Hey Noam, désolée de te déranger de bon matin... Je... Je voulais te parler un peu."
    noam fatigue "Hein ? Il se passe quelque chose d'important ?"
    lysa neutre "Non, pas vraiment... Je me rends juste compte qu'on s'est peut-être un peu mal comporté avec toi..."
    lysa reflechit "Tout le monde ne te le dira peut-être pas, mais c'était débile de te mettre de côté ces derniers jours."
    lysa gene "Et même si on attendait autre chose du vote d'hier... C'était bien de te revoir prendre vraiment part aux débats."
    noam sourire "Ouais... Sans que ça ne parte trop en couille tu veux dire."
    noam triste "Je n'ai vraiment pas eu le meilleur des comportements. C'est peut-être normal de m'en avoir voulu quand j'ai pété un câble l'autre coup."
    lysa reflechit "Tu étais fatigué aussi, ça peut expliquer beaucoup de choses."
    lysa gene "Enfin... J'étais venue pour te dire ça et te présenter mes excuses..."
    noam sourire "T'en fais pas, c'est déjà oublié. Et tu n'es pas celle qui m'a le plus mis à l'écart."
    noam rire "Au moins toi tu m'as pas mis de sel en pleine gueule ! Raah ils vont me le payer un jour ces deux-là !"
    lysa rire "Au moins rassure toi, ils ne pourront pas recommencer. J’en ai cherché hier, y en avait plus."
    noam surpris "Ouf... J'espère ne jamais devoir revivre ça !"
    play sound "audio/sfx_beep.mp3"
    "Un petit bruit sec ressort de la tablette posée sur mon bureau."
    lysa taquin "Ah... Un de tes admirateurs veut te parler..."
    lysa sourire "Je ferais mieux de te laisser."
    noam rire "Un admirateur ? N'abuse pas non plus... J'espère surtout que c'est pas un nouveau problème qui s'ajoute aux autres..."
    think "D'ailleurs Kael ne m'a pas encore dit s'il a trouvé quelque chose hier..."
    lysa reflechit "Ceci dit, j'aimerais bien savoir si on a des admirateurs par chez nous..."
    "Lysa disparaît rapidement derrière la porte, sa petite phrase flottant dans l'air."

    $ hideGroup()
    call messenger_play("nyra", "nyra", [
        ("nyra", _("Salut Noam, je t'attends directement au stockage. Je suis déjà sur place.")),
        ("nyra", _("Ne passe pas à la cafétéria. Il n'y a plus rien pour le petit-déjeuner de toute façon.")),
        ("noam", _("Euh... Laisse moi le temps de m'habiller.")),
        ("nyra", _("Si tu veux mais fais vite. Et viens seul.")),
        ("noam", _("Ok tkt.")),
    ], objective_text=_("Lire le message sur la tablette")) from _call_devoures16_message
    "J'enfile rapidement mon tee-shirt puis embarque ma tablette. Je retombe sur le sac qu'on m'a laissé devant la porte hier."
    if j15_vote_shared_provisions:
        "Il ne reste plus grand chose, assez pour une portion ou deux. On a mangé une bonne partie de ce qui restait avec Iris hier."
    else:
        "Il y a encore de quoi faire quelques portions dedans."
    think "Qui a bien pu déposer ce sac... Pourquoi ne pas me l'avoir dit ?"
    
    noam sourire "Bon, au moins je ne suis peut-être plus autant pestiféré qu'avant !"
    $ current_scene_active = "_DEV16_STOCKAGE"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures16_exit_room
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures16_to_stockage
    $ current_scene_active = None

    scene bg_devoures_stockage at adaptive_fullscreen with dissolve
    play devoures_ambience "audio/sfx_clim.mp3" loop volume .10 fadein .5
    $ showGroup([("nyra","raison",.28),("noam","fatigue",.71)], instant=True)
    "Nyra a ouvert toutes les caisses. Elle essaie de faire tenir une étiquette sur l'étagère en appuyant dessus avec son pouce."
    nyra raison "Ferme derrière toi. Tire jusqu'au bout, sinon elle reste entrouverte."
    "Je tire une deuxième fois. Quand je me retourne, l'étiquette est par terre."
    noam fatigue "Je la ramasse ?"
    nyra fatigue "Laisse, je l'ai déjà remise trois fois."
    nyra raison "T'as mangé quoi, hier soir ?"
    noam surpris "Ah. Euh bonjour déjà. Drôle de façon pour débuter la discussion..."
    noam reflexion "J'étais avec Iris. Je ne suis pas allé à la cafétéria. Pourquoi y'a un problème avec ça ?"
    nyra raison "Ouais, je sais déjà que tu n'es pas allé à la cafétéria."
    noam peur "Hein ?! Tu me pistes ?"
    nyra taquin "Pourquoi ? Tu as peur de ce que je pourrais découvrir ?"
    nyra raison "Plus sérieusement, je voulais savoir ce que tu avais mangé ?"
    noam inquiet "J'ai juste grignoté dans ma chambre, j'étais avec Iris et on a discuté."
    "Nyra repose l'étiquette là où elle était."
    nyra reflexion "Ah ? Vous avez mangé ensemble donc ? Mais ça ne répond pas à ma question."
    nyra fatigue "Qu'est-ce que vous avez mangé ?"
    noam colere "C'était des sortes de petits sandwichs, mais je ne vois pas pourquoi ça t'intéresse !"
    nyra reflexion "Des sandwich ? Il y avait quoi dedans ?!"
    noam colere "Mais bordel, tu vas m'expliquer ce qu'il se passe !!"
    nyra surpris "..."
    nyra colere "Il se passe qu'il n'y a plus rien à manger et que j'essaie de comprendre pourquoi."
    noam surpris "Hein ? Comment ça il n'y a plus rien ? C'est impossible, on devrait encore en avoir pour plusieurs jours !"
    nyra raison "C'est ce que j'essaye de comprendre. Alors réponds-moi ! Où as-tu trouvé de quoi faire ces sandwich ?"
    think "C'est quoi ce foutoir encore..."
    noam reflexion "Pour tout te dire, c'est pas moi qui les ait faits."
    noam triste "Je... Quelqu'un les a mis dans un sac devant la porte de ma chambre avant de toquer puis de s'en aller."
    noam colere "Je n'ai même pas vu qui c'était ! Y'avait pas de nom, rien du tout."
    nyra reflexion "Pourquoi quelqu'un aurait fait ça ? C'est pas logique..."
    stop music fadeout .4
    pause .35
    nyra raison "En attendant on a un sacré problème car il n'y a plus rien du tout à manger."
    noam inquiet "Sérieux ?! Le vingt-et-un, c'est encore dans cinq jours. On n'a rien à manger pendant tout ce temps ?"
    nyra raison "Je sais encore compter jusqu'au vingt-et-un..."
    noam agace "Je te demandais pas de compter, Nyra. J'essaie de comprendre ce qu'on va faire."
    nyra fatigue "Pardon. J'ai quasi pas dormi. J'ai passé toute la nuit à fouiller ici à la recherche de quoi que ce soit."
    nyra colere "Le problème c'est qu'il n'y a pas le moindre gramme de truc comestible ici."
    $ kd_music_cue(audio.music_mystery_01, fadein=1.6)
    "Elle me donne sa tablette. Juste au-dessus de la prochaine livraison, il y a celle du quatorze. La réception est cochée."
    nyra raison "On a bien réceptionné la dernière commande. Il y avait tout."
    nyra reflexion "Je ne comprends pas comment il peut déjà nous manquer de la nourriture, ça ne date que de deux jours !"
    noam reflechit "Et on est bien sûr d'avoir tout reçu ? Il n'y a pas d'erreurs ou de bac qui manque ?"
    nyra triste "Ouais, tout a bien été reçu. C'est un système robotisé qui compte chaque ressource une fois arrivé sur place..."
    nyra raison "Donc ce système ne peut pas se tromper sur les quantités."
    nyra triste "Je ne vois qu'une seule conclusion dans cette affaire..."
    think "Il doit bien y avoir une explication logique !"
    nyra colere "Il y a un voleur parmi nous !"
    nyra reflexion "Mais ton histoire de sac n'est pas très claire non plus..."
    nyra raison "Attends. Ton sac, tu l'as encore ?"
    menu:
        "Dire à Nyra que les paquets sont encore dans ta chambre.":
            $ devoures_reported_provisions = True
            noam inquiet "Il est dans mon tiroir. Il reste sans doute l'équivalent de [devoures_provisions] portions. Tu veux que j'aille les chercher, ou tu voulais juste savoir ?"
            nyra raison "Laisse-les chez toi pour l'instant. Je le note."
            noam reflexion "Tu notes mon nom ? J'ai pas trop envie que les autres l'apprennent en voyant une liste."
            nyra fatigue "Non, pas pour leur montrer. Je veux surtout entendre ce que chacun sait."
        "Ne pas préciser ce que tu as gardé.":
            noam hesitation "Je l'ai encore. Je préfère pas que tu dises ça aux autres. Je sais même pas qui l'a mis devant ma porte et j'ai pas envie de devoir leur expliquer pourquoi je l'ai gardé."
            nyra raison "D'accord. Je te demande pas de me le donner."
            noam inquiet "Tu vas leur demander la même chose ? Ce qu'ils gardent chez eux ?"
            nyra raison "Oui. Et s'ils veulent me le demander aussi, qu'ils le fassent."
    "Je remets le couvercle sur la caisse. Il est de travers. J'essaie encore une fois, dans l'autre sens."
    noam raison "Tu veux qu'on refasse le tour tous les deux ? Je sais que t'as déjà regardé. Mais j'arrête pas de me dire qu'il y a un endroit où on n'a pas pensé à chercher."
    nyra fatigue "Moi aussi. C'est pour ça que je suis encore là alors qu'Elen m'a dit de rentrer me coucher."
    nyra raison "T'inquiète, je préfère continuer à fouiller toute seule. On va devoir discuter sérieusement cet après-midi."
    $ hideGroup()
    stop music fadeout .6
    stop devoures_ambience fadeout .4
    $ current_period = "Après-midi"
    $ current_scene_active = "_DEV16_CONCLAVE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures16_exit_stockage
    call CORRIDOR_NAVIGATION("sas") from _call_devoures16_to_conclave
    $ current_scene_active = None

    scene bg_conclave at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein .8 if_changed
    $ trial_session_resume(KDTS_RING[:12])
    $ trial_session_group([("nyra","raison"),("mara","agace"),("ryn","neutre"),("elen","inquiet"),("tomas","reflexion"),("sael","neutre"),("julian","neutre"),("elias","neutre"),("lysa","blase"),("kael","neutre"),("iris","neutre"),("noam","fatigue")], instant=True)
    "Iris me fait signe au bout de la table. Je tire la chaise à côté d'elle ; le pied accroche la sienne. Mara commence à parler sans attendre que je l'aie dégagée."
    mara agace "Bon sérieusement, qu'est-ce qu'il se passe, Nyra ? Tu ne peux pas nous convoquer comme ça comme si de rien n'étais."
    nyra raison "Oui. Deux secondes, Mara."
    julian determine "Juste avant, puisque nous sommes tous là, j'aimerais revenir sur le résultat d'hier. Je n'ai pas eu l'occasion de terminer..."
    nyra colere "On a bien plus urgent que ce vote, Julian."
    nyra triste "De toute façon, on ne pourra pas revenir en arrière. Il faut faire avec ce résultat. Qu'il te plaise ou non."
    lysa blase "Ouais surtout que tu saoules à nous spammer de messages comme hier !"
    julian agace "Ah ! Donc tu les as lus !"
    ryn raison "Moi, j'en ai pas reçu et je veux pas que ça change. Vas-y, Nyra."
    nyra raison "Vous l'avez sans doute vu ce matin mais il ne reste plus rien à manger. Elen..."
    elen triste "Nyra, je te le jure ! J'ai tout fait pour me retenir !"
    elen triste "Mon ventre ne faisait que de gargouiller en plus c'était trop trop dur, alors si j'ai encore trop mangé je suis vraiment..."
    nyra raison "Arrête de pleurer, Elen. Qu'est-ce que tu as mangé en dernier ?"
    elen reflechit "Euh c'était une soupe de pomme de terre avec des morceaux de poireaux dedans il me semble !"
    ryn triste "Beurk, qui mange ça sérieux ...?"
    elen surpris "Mais c'est vraiment trop bon, tu devrais essayer, en plus les poireaux ça rend aimable !"
    tomas reflechit "Mais non Elen, les poireaux sont des Amaryllidacées, ça n'a rien à voir avec le caractère."
    tomas reflechit "Et puis on dit que ce sont les carottes qui..."
    "Tomas se perd dans des explications à rallonge qui n'interesse pas grand monde..."
    mara agace "C'était pour ça que tu te baladais toujours avec ta cuillère en main ? Pour manger de la soupe ?"
    elen inquiet "Oui, mais c'était après ! Avant ça, je savais très bien que je l'avais. Pourquoi, Nyra ? J'ai laissé trainé ma cuillère ? C'est tout moi ça..."
    noam agace "Nyra, montre-leur ce que tu m'as montré. On va pas lui demander de raconter tout ce qu'elle a fait hier."
    "Nyra garde les yeux sur le relevé. Elle finit par poser sa tablette."
    nyra neutre "Il n'y a plus rien à manger au stockage."
    pause .45
    elen surpris "Même les caisses du fond ? Quand on a regardé dans la cuisine tu m'as dit que tu verrais après pour celles du fond."
    nyra raison "Je suis allée voir. Il n'y a rien dedans non plus."
    ryn colere "Mais on est le seize ! Ce qu'on a reçu le quatorze, c'était pour tenir pour plusieurs jours. T'es sûre que t'as cherché là où la livraison est arrivée ? Quelqu'un a peut-être laissé des trucs dans le sas."
    elen inquiet "Comment qu'on va faire ?! j'avais déjà préparé tous mes menus prédictifs pour le reste de la semaine !"
    mara agace "On s'en fout du menu, là."
    julian determine "Soit, il faut donc poser les questions aux bonnes personnes !"
    julian reflechit "Goumi, qu'est-il arrivé à nos denrées ? Cette diminution est pour le moins inquiétante."
    julian agace "Est-ce qu'il nous reste de quoi manger, oui ou non ?"
    goumi "Aucune provision alimentaire publique n'est disponible dans le stockage du Conclave."
    julian surpris "Et qu'elle en est la raison ?"
    pause .45
    goumi "Toute la nourriture réceptionnée il y a quelques jours a été délivré."
    nyra raison "Et toute la réception a bien été réceptionnée. Elias, tu as pu découvrir des choses à ce sujet ?"
    elias reflexion "Il y avait le bon nombre de caisses, oui. Le lecteur compte les étiquettes quand elles passent et donc le nombre de caisses."
    noam surpris "Attends. Ce matin tu m'as dit que le système pouvait pas se tromper sur les quantités, Nyra."
    nyra raison "Il peut pas rater une caisse qui passe devant lui. Enfin, c'est pas ce que tu viens de dire, Elias ?"
    elias raison "C'est pas la même chose. Si la caisse arrive à moitié pleine, elle est quand même notée comme « reçue »."
    "Nyra rouvre le relevé. Elle relit la ligne alors qu'Elias vient juste de la lui montrer."
    nyra fatigue "D'accord. Je me suis avancée ce matin. Je pensais qu'on savait au moins combien on avait réellement reçu."
    ryn colere "Vous rigolez ? J'ai mangé ici tous les jours. Elle était là, la bouffe ! Y'en avait des montagnes entière ! Quelqu'un a dévalisé le stock, c'est tout."
    
    noam determine "Attends, Ryn. T'as vu des caisses. Ça veut pas dire que t'as vu ce qu'il y avait dedans."
    ryn colere "Ah ouais ? Vas-y, explique-moi alors. Je t'écoute."
    $ kd_music_cue(audio.music_refutation, fadein=.18, fadeout=.25)
    call versus_run("devoures_j16_ryn") from _call_devoures16_versus_ryn
    stop music fadeout .45
    $ devoures_j16_versus = _return[0] == "success"
    if devoures_j16_versus:
        ryn agace "... Ok. Mais elle est passée où, alors, la bouffe ? Elle s'est pas évaporée."
        nyra raison "C'est exactement ce que je veux savoir. Sans commencer par un nom."
    else:
        ryn colere "Tu vois ? T'as rien à me répondre. Quelqu'un s'est servi, point."
        noam hesitation "J'ai jamais dit que personne s'était servi. Je dis juste qu'on sait pas combien on avait."
        mara agace "Laisse tomber, Noam. Il a déjà choisi sa version."

    ryn raison "J'aimerais surtout savoir qui va manger ce soir et qui va me dire qu'il faut encore attendre."
    "Elias ramène sa tablette contre lui. Nyra lui fait signe d'attendre avant qu'il la range."
    lysa blase "Donc en résumé, il n'y a plus aucune nourriture dans la salle de stockage et plus rien dans les réserves de Goumi ?"
    lysa neutre "Pourtant les réserves de Goumi ne sont pas libre d'accès, il faut lui demander avant de prendre des choses, non ?"
    julian determine "Certainement, je ne vois pas comment Goumi pourrait ignorer des choses de cet acabit !"
    julian reflechit "Peut-être même que c'est une sanction de la part de Kami. Elle n'a peut-être pas aimé vos echecs successifs..."
    elen triste "Hein, c'est vrai ça ? On a plus rien à manger parce qu'on est punis ?!"
    ryn raison "Elen. Tu m'as pas répondu, tout à l'heure. T'as commencé à manquer de trucs quand tu préparais à manger, ou seulement ce matin ?"
    elen surpris "Je t'ai pas répondu ? Mais tu m'as pas demandé, je crois."
    ryn agace "Je te le demande, là. C'est toi qui commande le plus souvent à manger. T'as bien dû voir qu'il y avait des problèmes de stock."
    elen inquiet "Mais j'ai pas tout mangé ! Je te le promets !"
    mara agace "Ryn, fous lui la paix deux secondes ? Elle te le dirait si elle se rappelait de quelque chose d'important."
    ryn raison "C'est pas ce que je... Enfin tu t'en mettais pas un peu de côté quand tu goûtais ?"
    elen inquiet "Mettre de côté ?! Mais quelle idée ! Il faut manger quand c'est chaud, la nourriture réchauffée c'est pas bon du tout !"
    "Elle rattrape son carnet qui commençait à glisser de ses genoux."
    tomas reflechit "Mais il faut savoir que ces problèmes de stock ne sont pas nouveau."
    elias surpris "Pourquoi ? Qu'est-ce que tu veux dire par là ?"
    tomas reflechit "Avant la dernière livraison, les stocks étaient particulièrement bas. En théorie ce n'est pas sensé arriver."
    tomas hoche_la_tete "En réalité, les quantités à livrer sont prévues pour la consommation de l'équivalent de quinze personnes."
    mara colere "De quinze personnes ? Mais on est que douze, ça ne colle pas !"
    kael reflechit "Tomas a raison. Une sorte d'algorithme a prédit notre consommation personnelle pour estimer ce qu'il fallait livrer."
    kael sourire "C'est aussi un système qu'on utilise pour nos livraisons sur Orbite. Je ne suis pas surpris de voir que le Conclave l'utilise aussi."
    noam reflechit "Comment tu pourrais expliquer cet écart alors, Kael ?"
    kael triste "Rien ne l'explique. Je n'ai jamais vu ce système commander moins que ce qui était nécessaire, du moins quand les stocks étaient disponibles."
    elias reflechit "Oh tu penses qu'on aurait pu recevoir moins à cause d'une pénurie ?"
    nyra reflechit "Ce n'est pas impossible, mais on devrait le voir quelque part si on a reçu une livraison qui n'était que partielle."
    noam sourire "En tout cas une chose est sûre, cette situation n'est pas de ta faute, Elen."
    noam reflechit "Kami savait qu'on mangeait pas tous la même quantité. Et c'était bien pris en compte pour les quantités à commander."
    elen surpris "Oui enfin... Tu sais, ils se sont peut-être trompés..."
    elen gene "Les premiers jours j'étais tellement contente de pouvoir manger plein de trucs différents que j'ai peut-être un peu abusée..."
    ryn reflexion "Donc vous êtes sûrs. Le rab, il est compté aussi ?"
    sael raison "Moi, j'ai déjà repris du pain. Si tu veux demander à tout le monde s'il s'est déjà resservi, t'auras pas fini."
    tomas reflechit "Peut-être qu'on peut demander à Goumi de nous dire à qui elle a distribué de la nourriture ?"
    julian determine "Ou alors, nous pouvons demander à la principale intéréssée !"
    julian reflechit "Kami, il serait temps que tu répondes à nos interrogations !"

    play sound sfx_announce
    pause 1.0
    $ kd_music_cue(audio.music_kami, fadein=.55, fadeout=.35)
    kami taquin "Il semblerait que vous ne puissiez plus vous passer de moi. Qu'y-a-t-il Julian ?"

    julian reflechit "Nous aimerions comprendre ce qu'il se passe ici. Les denrées se font rares, n'est-il pas possible d'avancer la prochaine livraison ?"
    ryn colere "Tu crois vraiment qu'elle fera quoi que ce soit pour nous aider ?!"

    kami professeur "Je crois que vous le savez déjà mais le protocole de livraison du conclave est absolument PAR-FAIT."
    kami professeur "Il s'est construit sur vos habitudes alimentaires et sur la quantité de nourriture que vous mangez habituellement."

    nyra reflexion "Donc tu peux nous garantir que tout ce qui a été commandé a été livré ?!"

    kami taquin "En effet, il ne manquait absolument rien à la dernière livraison."
    kami taquin "La baisse drastique de nourriture provient d'une quantité anormale de nourriture demandée à Goumi."

    noam colere "On peut savoir de qui proviennent ces commandes trop chargées ?!"

    kami gene "Je suis désolée Noam, mais je ne peux pas me méler des affaires internes du Conclave."
    kami amour "Je vous laisse découvrir lequel d'entre-vous vous ment !"

    stop music fadeout .35
    "La diffusion se coupe et un silence règne dans la pièce..."
    iris triste "..."
    noam triste "..."

    $ kd_music_cue(audio.music_suspicion, fadein=1.25)
    ryn raison "Bon. On va devoir regarder dans toutes les chambres."
    mara colere "Essaie d'ouvrir la mienne pour voir."
    ryn colere "Pourquoi ? T'as peur que je trouve quoi ?"
    sael desaccord "Tu peux avoir envie qu'on foute la paix à tes affaires sans cacher de la nourriture."
    elias raison "Si tu viens chez moi, tu vas trouver des emballages de la semaine dernière. Ça te dira quoi ? Que j'ai mangé la semaine dernière ?"
    lysa neutre "Et nous on sera tous là à te regarder compter ses poubelles."
    elen triste "On ne pourrait pas se faire confiance un peu ? On peut surmonter ça, non ?"
    mara taquin "Je ne suis même pas sûre que tu survivras à cinq jours sans nourriture, Elen."
    elen peur "Cinq jours ? Tout ça ?!"
    tomas reflexion "Je peux te dire ce qui est à moi. Ça veut pas dire que je vais te laisser entrer pour vérifier."
    mara raison "Désolée, mais j'ai mes standings ! Je choisis qui entre dans ma chambre ou pas."
    nyra raison "Personne n'a dit à Ryn qu'il pouvait entrer chez vous."
    nyra determine "On va faire autrement, s'il vous reste des choses à manger dans vos chambres, vous le descendez à la cafétéria. Elen, tu peux rester avec moi pour compter ?"
    mara colere "Attends, qui t'a dit que tu pouvais décider ça ? Si j'ai un peu de nourriture dans ma chambre, pourquoi je ne pourrais pas la garder ?"
    nyra raison "Tu en as ?"
    mara colere "J'ai dit {i}si{/i}. Putain, Ryn, pourquoi tu me regardes ?"
    "Ryn ne répond pas."
    mara agace "J'ai rien, d'accord ?"
    elen neutre "Moi je peux rester. J'ai toujours des feuilles sur moi, je peux écrire ce qu'on a trouvé."
    sael raison "Elen, on n'a pas dit qu'on était d'accord."
    elen surpris "Ah bon ? Mais Nyra, c'est bien pour que tout le monde puisse manger ?"
    nyra raison "Oui."
    elen sourire "Bah moi je suis d’accord. Je vais chercher mes feuilles !"
    kael reflexion "Donc il faut qu'on cherche tout ce qu'on a qui pourrait se manger, c'est ça ?"
    nyra raison "Je vous demande de descendre ce que vous avez ce soir. Je ne ferai pas le tour de vos chambres."
    nyra triste "Je veux vous faire confiance. Libre à vous de trahir cette confiance ou pas."
    julian determine "Soit, l'idée est intéressante mais nous ne sommes pas Kami. Je propose de régler cela par un vote à la majorité."
    julian sourire "Evidemment, je voterai pour la réquisition de la nourriture. Nous ne sommes pas des sauvages."
    "Elen a déjà une main levée. Elle la baisse quand elle voit que Julian regarde encore Ryn."
    elen inquiet "Ouiii, je vote pour aussi !"
    "Rapidement, de nombreuses mains se lèvent pour indiquer leur consentement."
    nyra sourire "La démocratie a parlé. D'ici ce soir, amenez tout ce que vous trouvez de comestible à Elen ou moi."
    nyra reflechit "Kael et Elias, vous pouvez vous occuper de fabriquer un gros cadenas et une clé pour verrouiller le stockage ?"
    kael reflechit "Il faut qu'on trouve les matériaux nécessaires mais c'est pas impossible."
    elias sourire "Okey cheffe, on s'en charge."
    think "Depuis quand ils sont si proches ces deux-là ?"
    "Le terminal de la salle émet un bip au moment où Elen ferme son carnet."
    elen reflexion "Attendez. Y a un message pour le dix-huit."
    "Je lis par-dessus son épaule : le scrutin de quatorze heures portera sur la publication des quantités en réserve et du prochain ravitaillement dans chaque district."
    mara agace "Dans chaque district. Pas ici, bien sûr."
    nyra raison "Non. Mais si t'attends une livraison chez toi, au moins tu sauras ce qui reste et quand ça repart. On en parlera le dix-huit."
    "Les chaises raclent. Mara reprend son verre et attend que Nyra soit occupée avec Elias pour se lever. Je recule pour la laisser passer ; elle passe sans me regarder."
    $ hideGroup()
    stop music fadeout .85
    $ current_period = "Soir"
    $ current_scene_active = "_DEV16_CHAMBRE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures16_exit_conclave
    call CORRIDOR_NAVIGATION("sas") from _call_devoures16_return_chambre
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_devoures16_enter_room

    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    play sound "audio/sfx_knock.mp3"
    "On frappe à la porte. Je reconnais la voix d'Iris avant même de déverrouiller."
    iris neutre "Noam ? C'est moi. Je peux te parler deux minutes ?"
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures16_iris_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("iris","neutre",.32),("noam","neutre",.69)], instant=True)
    iris neutre "T'as encore de la nourriture dans ta chambre ?"
    noam surpris "Ah euh oui. Il en reste un peu... Pourquoi ?"
    iris agace "Ryn a quand même l'air motivé à fouiller les chambres... Je voulais te prévenir."
    noam neutre "Il en parle encore ? Nyra lui a dit non devant tout le monde."
    noam reflexion "T'as pas été très bavarde d'ailleurs pendant la discussion."
    iris raison "Tout le monde était persuadé d'avoir raison..."
    iris triste "Et puis je ne voulais pas dire à tout le monde que tu avais un peu de nourriture dans ta chambre."
    noam reflexion "Nyra est au courant de toute façon, je lui en ai parlé ce matin."

    if devoures_reported_provisions:
        noam neutre "Elle m'a demandé combien il en restait, j'avais pas envie de lui mentir alors je lui ai dis."
    else:
        noam hesitation "Elle sait que j'en avais. Mais je ne lui ai pas dis s'il en restait."
        iris reflexion "Qu'est-ce que tu vas faire du coup ? Le ramener en bas."
        noam agace "Je devrais, non ? Je n'ai pas vraiment l'impression d'avoir le choix."

    iris surpris "O-Ouais, je vois... Tu as peut-être eu raison..."
    noam reflexion "Tu veux qu'on lui donne ?"
    iris neutre "Je ne me vois pas mentir aux autres pour pouvoir manger un peu plus."
    "Au même moment son estomac gargouille de plus en plus fort."
    iris sourire "Même si j'avoue que ce n'est pas la faim qui manque..."
    $ kd_music_cue(audio.music_friendship_02, fadein=2.0)
    "Elle s'assoit sur le lit sans quitter le tiroir des yeux. Je me pousse pour lui faire de la place et je cogne la chaise."
    iris sourire "Assieds-toi, Noam. Tu me donnes mal aux jambes à tourner comme ça."
    noam sourire "Je tourne pas. Je me suis cogné, c'est pas pareil."
    iris agace "T'es encore debout."
    noam neutre "Ah. Oui. Tu as raison."
    "Je m'assois. Iris écarte ma tablette du bord du lit ; l'écran se rallume sur le relevé du vote."
    iris neutre "Ce n'est pas la première fois qu'on est confronté à un manque de nourriture."
    iris triste "Enfin... Je veux dire, sur Terre, il y a aussi beaucoup de pénuries."
    iris triste "Les bons de rationnement ne font pas tout et j'ai déjà du partager de nombreuses fois des rations en plusieurs parts avec les enfants de l'orphelinat."
    noam sourire "Tu en parles rarement. De ton passé, je veux dire."
    iris sourire "Il n'y a pas grand chose d'intéressant à dire. J'imagine qu'on a tous connu ces galères là."
    iris taquin "Il faut juste s'occuper de ces petits monstres et faire en sorte qu'ils survivent au mieux."
    noam taquin "Y compris quand ils nous réveillent de beau matin à cause de la lumière..."
    iris joie "Ta sœur ne dort pas non plus quand y a de la lumière ?"
    noam neutre "Elle dit qu'elle dort. Après elle vient me réveiller pour me montrer le trait de lumière sur son mur."
    noam surpris "J'ai changé ses rideaux. Ça a rien fait. Je les ai changés deux fois, en plus !"
    iris neutre "Attends, t'as demandé les mêmes la deuxième fois ?"
    noam agace "Non, justement ! Je lui ai demandé ce qu'il fallait changer et elle m'a dit qu'ils étaient trop courts. J'ai emmené l'ancien bout de tissu avec moi pour qu'on l'échange avec un qui a pile la bonne taille."
    "Iris me regarde. Elle n'a rien dit que je me sens déjà obligé de continuer."
    noam neutre "Oui, je sais. La lumière passait entre les deux. Elle avait raison, ils étaient trop courts aussi, mais elle s'en foutait. Je lui ai encore demandé d'où ça venait la nuit d'après."
    iris reflexion "T'avais pas une pince à linge ?"
    "Je la regarde. Elle rapproche les deux coins de la couverture."
    noam sourire "Attends. Tu mets juste la pince en haut ?"
    iris agace "Bah oui, idiot. Là où ça s'écarte. Tu lui demandes où elle voit la lumière et tu la mets là."
    noam sourire "Ça va lui plaire. Elle va pouvoir l'enlever toute seule et venir me dire que ça marche pas."
    noam raison "Je vais lui en prendre deux, tiens. Elle planquera la première."
    iris neutre "Ou tu lui demandes de la mettre elle-même. Je dis ça comme ça."
    iris sourire "Si ça se trouve elle est en train de nous écouter en ce moment et elle essaye peut-être de le refaire toute seule."
    "Iris sourit. Elle lâche la couverture et bâille dans sa manche."
    noam reflexion "T'as bien dormi, hier ?"
    iris fatigue "Pas beaucoup. Et j'ai passé la moitié de la réunion à me demander si je pouvais bâiller sans ouvrir la bouche."
    iris triste "Je vais me coucher. Bonne nuit, Noam."
    stop music fadeout 1.1
    "Elle s'éloigne sans se retourner. Cette fois je pense à pousser la porte jusqu'au clic."
    # Durée estimée du soir : 2 à 3 minutes, avec les variantes sur le sac.
    $ hideGroup()
    $ current_period = "Nuit"
    "Je relis le message de Nyra : « Si vous avez encore à manger, descendez-le à la cafétéria ce soir. Elen note les quantités. Vous pourrez voir la liste demain. »"
    "Je sors le sac et regarde à l'intérieur. Raah, je déciderai quoi faire de tout ça demain."
    think "Quelle galère !"

    scene bg_chambre at adaptive_fullscreen with dissolve
    call devoures_day_end(16) from _call_devoures_day_end_j16
    # Durée estimée : environ 10 à 11 minutes de dialogue à 2,5 s par réplique ; déplacements et réfutations en plus.
    jump devoures_j17
