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
    call versus_run("devoures_j16_ryn") from _call_devoures16_versus_ryn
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
    kami taquin "Il semblerait que vous ne puissiez plus vous passer de moi. Qu'y-a-t-il Julian ?" id devoures_j16_f71124b3 (diffusion="moniteur")

    

    julian determine "Je peux lui demander une livraison ce soir. Ou demain matin, si elle me dit que ce soir c'est trop tard. Ça vous va ?"
    nyra raison "Demande ce soir. On verra ce qu'elle répond."
    noam surpris "Tu t'es déjà dit qu'elle pourrait juste... nous laisser comme ça ?"
    "Personne ne me répond tout de suite. Julian avait recommencé à taper. Je ne l'entends plus."
    noam inquiet "Sérieusement. Vous pensez qu'elle va bouger la date juste parce qu'on lui écrit ? Moi, j'arrive même pas à imaginer qu'on passe la journée de demain comme ça."
    elen inquiet "Ben demain, on peut au moins manger ce que... Ah."
    "Elle se rassoit. Le carnet reste ouvert sur le menu de demain."
    lysa blase "J'ai pas envie de lui écrire que j'ai faim. Ça me fout la honte de lui demander ça."
    julian fatigue "Je le ferai en mon nom, si tu préfères."
    nyra raison "Moi non plus, je sais pas si elle va répondre. Je veux qu'on sache quoi faire si elle répond pas. Julian, envoie ton message quand t'es prêt."
    "Sael se penche pour attraper la tablette de Nyra. Iris rattrape son verre juste avant que son coude le touche."
    iris neutre "Attends, mon verre."
    sael neutre "Pardon. Tu veux que je te le remplisse ?"
    iris neutre "Non, ça va. Garde le tien."
    mara raison "Vous me dites un truc, là. Au stockage, n'importe qui pouvait se servir ? Y avait pas une liste ou un truc que j'ai raté ?"
    nyra raison "Non, on pouvait tous y aller."
    mara agace "Alors pourquoi c'est Elen qui doit se souvenir de toutes ses assiettes ? Demande-lui à lui aussi. Demande-moi."
    nyra raison "C'est ce que j'essaie de faire depuis qu'on est assis."
    mara surpris "C'est pour ça que tu nous as fait venir ? Je croyais que t'allais juste nous dire ce qui manquait."
    noam agace "Moi aussi ce matin, je croyais que je venais l'aider à compter. Et quand tu m'as demandé ce que j'avais mangé, j'ai cru que c'était moi, le problème."
    "Nyra se tourne vers moi. Je me rends compte que je tiens encore mon verre alors que j'ai pas bu."
    nyra fatigue "J'aurais pu te dire d'abord que c'était vide. Mais si je commence ici en disant « qui a volé la bouffe ? », tout le monde va dire « pas moi ». Je sais pas quoi faire avec ça."
    ryn agace "Ben moi j'en sais rien non plus. Mais je veux pas me pointer ici demain en sachant qu'il y en a qui ont mangé dans leur chambre ce soir."
    tomas reflexion "Si quelqu'un garde un peu de nourriture, on peut lui demander ce qu'il reste avant de décider que c'est lui qui a tout pris."
    ryn raison "Et il va me le dire gentiment, peut-être."
    "Ryn recommence à tapoter sur la table. Mara pose la main à plat juste à côté de ses doigts."
    ryn raison "Bon. On regarde dans les chambres."
    mara colere "Essaie d'ouvrir la mienne."
    ryn colere "Pourquoi ? T'as peur que je trouve quoi ?"
    sael desaccord "Tu peux avoir envie qu'on foute la paix à tes affaires sans avoir rien pris."
    elias raison "Si tu viens chez moi, tu vas trouver des emballages de la semaine dernière. Ça te dira quoi ? Que j'ai mangé la semaine dernière ?"
    lysa neutre "Et nous on sera tous là à te regarder compter ses poubelles."
    tomas reflexion "Je peux te dire ce qui est à moi. Ça veut pas dire que je vais te laisser entrer pour vérifier."
    mara raison "Voilà. Et moi je t'ai même pas dit oui pour ça."
    nyra raison "Personne n'a dit à Ryn qu'il pouvait entrer chez vous."
    noam reflexion "Et si quelqu'un veut bien descendre avec quelque chose ? Il faut le dire devant tout le monde ou on peut juste le poser quelque part ?"
    nyra determine "Ce soir, s'il vous reste à manger, vous le descendez à la cafétéria. Elen, tu peux rester avec moi pour compter ?"
    mara colere "Attends, qui t'a dit que tu pouvais décider ça ? Si j'ai un paquet dans ma chambre, il reste dans ma chambre."
    nyra raison "T'as un paquet dans ta chambre ?"
    mara colere "J'ai dit {i}si{/i}. Putain, Ryn, pourquoi tu me regardes ?"
    "Ryn ne répond pas."
    mara agace "J'ai rien, d'accord ?"
    elen neutre "Moi je peux rester. J'ai encore les feuilles pour les menus, on peut écrire au dos."
    sael raison "Elen, on n'a pas dit qu'on était d'accord."
    elen surpris "Ah bon ? Mais Nyra, c'est bien pour que tout le monde puisse manger ?"
    nyra raison "Oui."
    elen sourire "Bah moi je suis d’accord. Je vais chercher mes feuilles ?"
    kael reflexion "Attends, Elen. Quand elle dit « vous le descendez », t'as compris que c'était décidé ou qu'elle te demandait ? Parce que j'ai pas entendu la même chose que toi."
    nyra raison "Je vous demande de descendre ce que vous avez ce soir. Je ferai pas le tour de vos chambres."
    julian determine "Si c'est le mot « demander » qui pose problème, on peut en faire une proposition. Il nous reste un scrutin dans trois jours, je peux..."
    ryn agace "Et d'ici trois jours je mange quoi ?"
    julian colere "Je parle d'un vote entre nous ! On peut lever la main maintenant si c'est le délai qui te gêne."
    "Elen a déjà une main levée. Elle la baisse quand elle voit que Julian regarde encore Ryn."
    elen inquiet "Je voulais juste savoir si je devais noter les noms. Si quelqu'un passe avant ce soir parce qu'il a faim, je lui dis quoi ?"
    nyra raison "S'il y a à manger, tu lui donnes. Tu l'écris avec le reste. Pour ce soir on met les paquets au frigo, je le ferme avec le code."
    mara agace "Le papier, tu le ranges où ? J'ai envie de pouvoir regarder ce que vous avez mis sans devoir te courir après."
    elen neutre "Je peux le laisser près des menus si tu veux."
    nyra raison "Oui, fais ça. Et demain il faudra un cadenas. J'ai pas envie qu'un code qui traîne suffise pour ouvrir le frigo."
    elias reflexion "Je regarderai à l'atelier. Demain, hein. Cet après-midi je suis déjà sur le lecteur."
    sael raison "Et les chambres, on est d'accord ? Personne y va ?"
    ryn agace "Pas ce soir."
    nyra colere "Pas sans qu'on vous dise oui. Ce soir ou demain, c'est pareil."
    "Une chaise recule. Elen a ses deux mains sur la table et regarde les verres comme si elle venait de se rappeler qu'ils étaient à elle."
    elen neutre "Je vous laisse vos verres ou je les emporte ?"
    mara fatigue "Laisse. J'ai pas fini le mien."
    elen surpris "Tu veux que je te remette de l'eau, Mara ?"
    mara agace "Non. Enfin... merci."
    "Les chaises raclent. Mara reprend son verre et attend que Nyra soit occupée avec Elias pour se lever. Je recule pour la laisser passer ; elle passe sans me regarder."
    $ hideGroup()
    $ current_period = "Soir"
    $ current_scene_active = "_DEV16_CHAMBRE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures16_exit_conclave
    call CORRIDOR_NAVIGATION("sas") from _call_devoures16_return_chambre
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_devoures16_enter_room

    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    "Je pose ma tablette sur le bureau. Quelqu'un a répondu « reçu » au message de Nyra. En dessous ils sont déjà en train de discuter de qui a le droit d'écrire sur le relevé."
    play sound "audio/sfx_knock.mp3"
    "On frappe. Je reconnais la voix d'Iris avant même de déverrouiller."
    iris neutre "Noam ? C'est moi. Je peux te parler deux minutes ?"
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures16_iris_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("iris","neutre",.32),("noam","neutre",.69)], instant=True)
    iris neutre "T'as encore le sac dans ta chambre ?"
    noam surpris "Ah. Oui. Tu veux que je le sorte ?"
    iris agace "Non, attends. Je viens de voir Ryn encore en train de parler des chambres sur la messagerie. Je voulais pas te demander pour le sac là-dessus."
    noam neutre "Il en parle encore ? Nyra lui a dit non devant tout le monde."
    iris sourire "Julian a demandé si Goumi devait déclarer ce qu'elle gardait chez elle. J'ai fermé. Je sais même pas s'il répondait à Ryn ou s'il attend vraiment une réponse."
    noam reflexion "T'allais dire un truc, à la fin ? Je t'ai vue te pencher au moment où Ryn reparlait des chambres."
    iris raison "Sael allait me foutre de l'eau dessus avec son coude. C'était ça, le truc."
    noam raison "Ah. J'ai cru que tu voulais... Non, laisse."
    iris neutre "J'y ai pensé. Mais je vais pas me lever au milieu de douze personnes pour dire que je t'ai vu avec un sac. Nyra est au courant ou pas ?"
    if devoures_reported_provisions:
        noam neutre "Ouais. Je lui ai dit qu'il était dans mon tiroir. Elle m'a demandé combien il en restait, j'avais pas envie de lui mentir."
        iris surpris "Ah bon ? Tu comptais me le dire quand ?"
        noam raison "Je savais pas si t'aurais préféré que je lui dise rien. Je t'ai vue à côté de moi au Conclave et j'ai pas osé t'en parler."
        iris neutre "J'ai pas dit que t'aurais dû mentir. J'aurais juste aimé l'apprendre par toi un peu plus tôt."
    else:
        noam hesitation "Elle sait qu'il existe. Je lui ai pas dit où je le gardais ni combien il en restait."
        iris reflexion "Donc si tu vas lui en donner un, elle va te demander combien t'en as gardé."
        noam agace "Je sais. Et j'arrive même pas à décider quoi faire avec un sac que quelqu'un a posé par terre et que j'ai ramassé comme un con. J'aimerais bien savoir qui c'était, déjà."
        iris raison "Ah ben ça, moi non plus je l'ai pas oublié. Ça m'a pas empêchée de regarder ton tiroir en entrant."
    noam reflexion "Tu veux qu'on lui donne ?"
    iris neutre "J'ai pas envie de mentir à Ryn pour garder [devoures_provisions] paquets. Mais c'est sûr que si tu l'ouvres là, tout de suite, je vais regarder dedans."
    noam agace "Je t'ai pas demandé de mentir."
    iris neutre "Non. Et j'aimerais bien qu'on en reste là, justement."
    "Elle s'assoit sur le lit sans quitter le tiroir des yeux. Je me pousse pour lui faire de la place et je cogne la chaise."
    iris sourire "Assieds-toi, Noam. Tu me donnes mal aux jambes à tourner comme ça."
    noam sourire "Je tourne pas. Je me suis cogné, c'est pas pareil."
    iris agace "T'es encore debout."
    noam neutre "Ah. Oui."
    "Je m'assois. Iris écarte ma tablette du bord du lit ; l'écran se rallume sur le relevé du vote."
    iris reflexion "Tu sais, l'exercice que je t'ai montré hier ? Je vais enlever celui sur les places près de la fenêtre. La dernière fois, à la fin ils voulaient tous s'asseoir au même endroit, même ceux qui s'en foutaient en arrivant."
    noam raison "T'as trouvé quoi à la place ?"
    iris neutre "Je sais pas encore. J'en avais un qui disait qu'il arrivait pas à dormir à cause de la lune. Il avait dessiné un rideau devant, avec la ficelle qui descendait jusque dans sa chambre. Il m'a demandé si ça tiendrait."
    noam sourire "Juliette aurait voulu tirer sur la ficelle."
    iris reflexion "Ta sœur dort pas non plus quand y a de la lumière ?"
    noam neutre "Elle dit qu'elle dort. Après elle vient me réveiller pour me montrer le trait de lumière sur son mur."
    noam surpris "J'ai changé ses rideaux. Ça a rien fait. Je les ai changés deux fois, en plus !"
    iris neutre "Attends, t'as acheté les mêmes la deuxième fois ?"
    noam agace "Non, justement ! Je lui ai demandé ce qu'il fallait changer et elle m'a dit qu'ils étaient trop courts. J'ai emmené l'ancien bout de tissu avec moi pour qu'on me vende pile la bonne taille."
    "Iris me regarde. Elle n'a rien dit que je me sens déjà obligé de continuer."
    noam neutre "Oui, je sais. La lumière passait entre les deux. Elle avait raison, ils étaient trop courts aussi, mais elle s'en foutait. Je lui ai encore demandé d'où ça venait la nuit d'après."
    iris reflexion "T'avais pas une pince à linge ?"
    "Je la regarde. Elle rapproche les deux coins de la couverture."
    noam sourire "Attends. Tu mets juste la pince en haut ?"
    iris agace "Bah oui, idiot. Là où ça s'écarte. Tu lui demandes où elle voit la lumière et tu la mets là."
    noam sourire "Ça va lui plaire. Elle va pouvoir l'enlever toute seule et venir me dire que ça marche pas."
    noam raison "Je vais lui en prendre deux, tiens. Elle planquera la première."
    iris neutre "Ou tu lui demandes de la mettre elle-même. Je dis ça comme ça."
    noam surpris "Ah. Ouais."
    "Iris sourit. Elle lâche la couverture et bâille dans sa manche."
    noam reflexion "T'as dormi, hier ?"
    iris fatigue "Pas beaucoup. Et j'ai passé la moitié de la réunion à me demander si je pouvais bâiller sans ouvrir la bouche."
    noam neutre "Tu veux un verre d'eau avant de rentrer ?"
    iris neutre "J'en ai chez moi. Ne te relève pas, je vais déjà trouver le courage de me lever moi."
    noam reflexion "Pour les paquets, je te dis ce que j'ai fait demain ?"
    iris raison "Ouais. Pas ce soir. J'ai presque réussi à oublier qu'il était là, ton sac."
    "Elle remet sa veste. Je recule avec la chaise pour lui dégager le passage."
    iris neutre "Et si tu gardes le sac, dis-le-moi aussi. Je veux pas le découvrir devant les autres."
    noam raison "Promis."
    iris sourire "Bonne nuit, Noam."
    noam sourire "Bonne nuit, Iris."
    "Elle s'éloigne sans se retourner. Cette fois je pense à pousser la porte jusqu'au clic."
    # Durée estimée du soir : 2 à 3 minutes, avec les variantes sur le sac.
    $ hideGroup()
    $ current_period = "Nuit"
    "Je relis le message de Nyra : « Si vous avez encore à manger, descendez-le à la cafétéria ce soir. Elen note les quantités. Vous pourrez voir la liste demain. »"
    "Je sors le sac. Tous les paquets tiennent dans ma main. Ils font un bruit pas possible quand je serre. Je les repose."
    menu:
        "Déposer tous les paquets pour le partage collectif.":
            $ devoures_requisition_choice = "total"
            $ devoures_public_stock = devoures_provisions
            $ devoures_provisions = 0
            $ devoures_reported_provisions = True
            scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
            "Elen a retourné une feuille de menus et tracé une colonne au stylo. Elle regarde le sac avant de regarder qui le pose."
            $ showGroup([("nyra","raison",.25),("elen","neutre",.52),("noam","fatigue",.80)], instant=True)
            elen sourire "Oh. C'est pour la liste ? Attends, je prends le bon côté de la feuille."
            nyra raison "Oui. Tu peux noter « Noam » ? Après on compte ensemble et je les mets au frigo."
            "Elen commence à écrire. Je tiens encore l'anse du sac."
            noam raison "Elle reste ici, la liste ? J'aimerais la voir demain."
            nyra neutre "Oui. Je la laisse à Elen."
            elen neutre "Tu veux qu'on en garde un pour toi si quelqu'un vient avant demain ?"
            noam fatigue "Non, laisse. Note juste que j'ai tout apporté, s'il te plaît."
            "Je lâche l'anse. Elen garde sa main sur le sac le temps que je retire la mienne."
            $ hideGroup()
        "Déposer un paquet, en garder le reste.":
            $ devoures_requisition_choice = "partiel"
            $ devoures_public_stock = 1
            $ devoures_provisions -= 1
            $ devoures_reported_provisions = True
            "Je prends celui du dessus. J'en attrape un deuxième et je le repose avant même de savoir pourquoi."
            scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
            "Elen prend le paquet à la cafétéria. Nyra regarde la feuille, puis le sac que je tiens toujours."
            $ showGroup([("nyra","raison",.25),("elen","neutre",.52),("noam","inquiet",.80)], instant=True)
            nyra raison "Je note un seul ?"
            noam hesitation "Ouais. Pour ce soir."
            nyra fatigue "D'accord. Un sur la feuille. Le sac repart avec toi, je le note aussi."
            $ hideGroup()
        "Conserver le sac sans rien déclarer de plus.":
            $ devoures_requisition_choice = "cacher"
            "Je remets le sac au fond du tiroir. Je le recouvre avec le premier vêtement qui me tombe sous la main."
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Deux personnes parlent dans le couloir. J'entends « demain », puis la porte d'à côté."
    if devoures_requisition_choice == "total":
        "Je me lève pour voir qui c'est. Je vais pousser le tiroir du genou et je me rappelle que le sac est en bas. Je laisse la porte fermée."
    else:
        "Je me lève pour voir qui c'est. En passant devant le tiroir, je le pousse du genou. Il était déjà fermé."
    call devoures_day_end(16) from _call_devoures_day_end_j16
    # Durée estimée : environ 10 à 11 minutes de dialogue à 2,5 s par réplique ; déplacements et réfutations en plus.
    jump devoures_j17
