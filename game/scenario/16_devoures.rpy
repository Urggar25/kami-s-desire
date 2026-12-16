# Les Dévorés — J16 : première crise de confiance.
# Toutes les répliques de la journée sont volontairement jouables ; la réunion n'est pas un résumé.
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
    "Je n'ai pas encore retrouvé le bouton pour éteindre mon réveil qu'on frappe à la porte. Deux coups, puis un troisième, beaucoup plus fort."
    noam fatigue "Deux secondes !"
    "Je passe une main sur mon visage, traverse la chambre et déverrouille."
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures16_lysa_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("noam","fatigue",.32),("lysa","neutre",.68)], instant=True)
    lysa blase "Tu vas me détester, mais t'as gardé les résultats d'hier ?"
    noam fatigue "Bonjour à toi aussi."
    lysa neutre "Bonjour. Les résultats ? J'ai fermé la notification avant de lire les détails."
    noam reflexion "T'as pas dormi avec ta tablette sous l'oreiller, pour une fois ?"
    lysa agace "Je l'avais. Mais j'ai reçu huit messages de Julian. Huit. Il m'expliquait ce que j'aurais dû penser du vote."
    noam sourire "T'aurais pu lui répondre."
    lysa blase "Je l'ai fait. Je lui ai écrit « reçu ». Il a cru que je lui demandais de m'envoyer une copie."
    noam sourire "Ça lui ressemble."
    lysa raison "Bref. J'ai envie de savoir ce qui s'est passé, pas de lire sa version commentée."
    noam raison "Je t'enverrai le relevé. Mais ça change rien à ce qu'on a décidé hier."
    lysa neutre "Je sais. C'est pour ça que ça m'intéresse."
    "Elle remarque que je regarde par-dessus son épaule."
    lysa surpris "Quoi ? T'attends quelqu'un ?"
    noam reflexion "Non. Je pensais juste qu'on aurait peut-être une matinée tranquille."
    lysa sourire "On est douze enfermés avec Julian. Sois réaliste."
    play sound "audio/sfx_beep.mp3"
    "Ma tablette vibre sur le bureau. Lysa se penche pour essayer de lire l'écran à distance."
    noam agace "Tu peux éviter ?"
    lysa neutre "J'ai rien lu. Alors ?"
    noam surpris "Nyra. Elle veut me voir au stockage."
    lysa reflexion "Elle a besoin d'aide ?"
    noam neutre "Elle dit que c'est important."
    lysa blase "Ça aussi, ça lui ressemble. Bon, envoie-moi quand même le relevé. Et mets pas « urgence » dans le titre, je vais croire que Julian m'a répondu."
    noam sourire "Promis."
    "Lysa s'éloigne. Je referme la porte et récupère la tablette."
    $ hideGroup()
    call messenger_play("nyra", "nyra", [
        ("nyra", _("Viens directement au stockage dès que tu es prêt. Je t'y attends.")),
        ("nyra", _("Ne passe pas à la cafétéria. Il n'y a plus rien à servir.")),
        ("noam", _("Plus rien ? Elen n'a rien préparé ?")),
        ("nyra", _("J'ai déjà parlé à Elen. Viens seul, s'il te plaît.")),
        ("noam", _("D'accord. J'arrive.")),
    ], objective_text=_("Lire le message de Nyra")) from _call_devoures16_message
    "Je m'habille. Le sac laissé devant ma porte hier est toujours dans le tiroir."
    if j15_vote_shared_provisions:
        "Il contient quatre petits paquets. Iris et moi en avons déjà mangé un chacun."
    else:
        "Les six petits paquets sont encore là. Iris sait que je les ai gardés."
    "Je repousse le tiroir. Nyra veut me voir seul. Je n'aime pas la précision."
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
    "Nyra n'a pas répondu à mon salut. Toutes les caisses sont ouvertes. Certaines étiquettes ont été décollées et alignées sur une étagère."
    nyra raison "Ferme derrière toi."
    noam surpris "Pourquoi ?"
    nyra raison "Parce que je vais te poser des questions et que je préfère qu'on ne nous entende pas depuis le couloir."
    noam agace "Bonjour, Nyra."
    nyra fatigue "Bonjour. Qu'est-ce que tu as mangé hier soir ?"
    noam surpris "Quoi ?"
    nyra raison "Hier. Après le vote. Tu te souviens de ce que tu as pris ?"
    noam reflexion "J'ai mangé avec Iris. Attends, c'est quoi cette histoire ?"
    nyra raison "Je t'ai demandé ce que tu avais mangé."
    noam agace "J'ai compris. Mais tu peux me dire pourquoi tu me demandes ça comme si j'étais au commissariat ?"
    nyra raison "Tu as pris quelque chose au comptoir en rentrant ?"
    noam inquiet "Non. Enfin, pas que je sache. On avait un sac..."
    "Elle relève enfin les yeux de sa tablette."
    nyra reflexion "Un sac ?"
    noam raison "On en a parlé hier. Il était devant ma porte. Je sais toujours pas qui l'a déposé."
    nyra raison "D'accord. Et avant ça, tu es passé ici ?"
    noam agace "Non. Nyra, j'ai pas mis un pied dans cette pièce hier."
    nyra raison "Je te crois. Regarde autour de toi."
    "Je regarde les bacs éventrés, les palettes nues, puis l'étagère du fond. Je connais cet endroit. J'aurais juré qu'il restait des cartons entiers."
    noam surpris "T'as tout sorti ?"
    nyra raison "Oui. Et tout remis. Deux fois."
    noam reflexion "Les portions sont dans la cuisine ?"
    nyra fatigue "Elen a vérifié la cuisine avec moi. Pas une portion. Pas un paquet. Rien."
    stop music fadeout .4
    pause .35
    noam inquiet "Attends. Même pas les trucs qu'on gardait pour les jours où le repas plaisait pas ?"
    nyra raison "Rien, Noam."
    noam inquiet "Mais le ravitaillement, c'est le vingt-et-un."
    nyra raison "Je sais compter jusqu'au vingt-et-un."
    noam agace "C'est pas ce que je voulais dire."
    nyra fatigue "Je sais. Pardon. J'ai passé la nuit ici."
    "Elle fait glisser le relevé devant moi. À la ligne du dernier lot, daté du quatorze, la réception est indiquée comme complète."
    noam reflexion "Donc ça a été livré. Mais on n'a pas noté ce que les gens prenaient."
    nyra raison "Exactement. Ça ne prouve ni un vol ni une erreur de livraison. Et je refuse qu'on confonde ces deux choses."
    noam raison "On pourrait demander à Elias de vérifier le lecteur."
    nyra raison "Plus tard. Pour l'instant, j'ai une question plus simple : est-ce que quelqu'un nous cache quelque chose ?"
    noam inquiet "Tu penses que c'est un des nôtres ?"
    nyra raison "Je pense qu'il n'y a plus de nourriture. Je cherche ce que chacun sait avant qu'on ait douze versions différentes de la même nuit."
    noam reflexion "Et moi, je suis la première version ?"
    nyra raison "Tu es la personne que j'ai fait venir. Ne cherche pas à te donner un rôle particulier."
    "Elle s'adosse à une étagère. Son calme me gêne plus que si elle avait crié."
    nyra raison "Est-ce que quelqu'un t'a proposé de conserver de la nourriture ailleurs qu'ici ?"
    noam neutre "Non."
    nyra raison "Tu as vu des caisses passer dans le couloir ?"
    noam neutre "Non."
    nyra raison "Tu sais où se trouvent les petits paquets du sac ?"
    menu:
        "Dire à Nyra que les paquets sont encore dans ta chambre.":
            $ devoures_reported_provisions = True
            noam inquiet "Ils sont chez moi. Quatre, ou six... Ça dépend de ce qu'on a mangé hier. Ils sont dans mon tiroir."
            nyra raison "D'accord. Je note qu'ils existent, pas que tu les as volés."
            noam reflexion "Tu vas annoncer mon nom aux autres ?"
            nyra fatigue "Non. Je vais leur demander ce qu'ils savent avant de leur dire ce que je sais."
        "Ne pas préciser ce que tu as gardé.":
            noam hesitation "Je sais où est le sac. Mais ça n'explique pas des caisses entières."
            nyra raison "Je n'ai pas dit que ça les expliquait."
            noam inquiet "Tu vas vraiment demander ça à tout le monde ?"
            nyra raison "Oui. Même à moi. Il faut que quelqu'un le fasse."
    noam raison "On peut peut-être chercher ensemble avant de prévenir les autres ?"
    nyra raison "On vient de chercher. Toi, tu viens de regarder les caisses. Moi, j'ai passé la nuit à le faire."
    noam inquiet "Alors qu'est-ce que tu vas leur dire ?"
    nyra raison "Que je les convoque tous à la salle du Conclave. Maintenant."
    noam surpris "Tous ? On n'est même pas un jour de vote."
    nyra raison "Justement. Je ne veux pas une séance avec un texte et un chronomètre. Je veux qu'on parle."
    noam raison "Et s'ils ne viennent pas ?"
    nyra determine "Alors ils devront expliquer pourquoi ils ont préféré rester dans leur chambre."
    "Elle envoie le message devant moi, sans me demander mon avis."
    play sound "audio/sfx_beep.mp3"
    nyra raison "Tu peux y aller. Je ferme ici."
    noam reflexion "Tu me demandes même pas de t'aider à ranger ?"
    nyra fatigue "Les étagères seront encore vides dans dix minutes. Va prendre une place."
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
    "Ils sont tous là. Même Iris, assise presque au bout de la table. Elle me fait un signe discret. Mara parle déjà alors que Nyra n'a pas encore pris place."
    mara agace "Tu vas nous dire pourquoi on a dû venir en courant, ou on attend qu'un écran s'allume ?"
    nyra raison "Laisse-moi commencer."
    julian determine "Mes amis, ce n'est pas parce qu'il n'y a pas de vote que nous devons abandonner un minimum de..."
    lysa blase "Elle a dit commencer. Toi, t'as commencé avant qu'elle arrive."
    julian agace "J'allais dire « procédure »."
    ryn raison "On s'en fout de la procédure. Y a quoi, Nyra ?"
    nyra raison "Je veux d'abord savoir qui est passé au stockage depuis la livraison du quatorze."
    elen reflexion "Moi, plusieurs fois. Quand il fallait prendre les ingrédients."
    nyra raison "Tu en as retiré combien ?"
    elen surpris "Des ingrédients ? J'en sais rien, ça dépend des menus."
    mara agace "Tu nous fais vraiment venir tous ici pour demander combien de carottes Elen a sorties d'une caisse ?"
    nyra raison "Elias. Est-ce que le système note chaque retrait ?"
    elias reflexion "Non. Il note l'arrivée des lots. Si quelqu'un prend trois sachets, ça ne fait pas trois lignes."
    nyra raison "Et tu peux vérifier la réception du quatorze ?"
    elias raison "Je peux regarder le lecteur, oui. Mais il est censé avoir reconnu toutes les caisses."
    ryn agace "« Censé ». On démarre fort."
    elias agace "C'est ce que je peux te dire sans démonter la machine devant toi."
    tomas raison "On pourrait reprendre les menus depuis la dernière livraison et compter ce qui a été servi."
    sael raison "Ça nous donnera les repas officiels. Pas ce que les gens ont pris entre deux."
    nyra raison "C'est justement ce qui m'intéresse."
    noam agace "Nyra, dis-leur. Ils ont le droit de savoir pourquoi tu poses ces questions."
    nyra neutre "Le stockage est vide."
    pause .45
    elen surpris "Vide de quoi ?"
    nyra raison "De nourriture. Elen a fouillé la cuisine, j'ai vidé les caisses cette nuit, et j'ai montré le stockage à Noam ce matin."
    ryn colere "Comment ça, vide ? On nous a livré pour tenir jusqu'au vingt-et-un !"
    elen inquiet "Mais j'ai préparé des menus pour demain. J'avais même prévu..."
    mara agace "Bon, les menus, Elen, c'est pas vraiment le problème."
    elen inquiet "Je sais ! Je voulais juste dire que je pensais qu'il en restait."
    julian determine "Goumi ! Je demande des explications. Vous nous avez enfermés ici sans..."
    goumi vide "Veuillez formuler une demande précise."
    julian agace "Où sont nos provisions ?"
    goumi vide "Aucune provision alimentaire publique disponible dans le stockage du Conclave."
    julian surpris "Je te demande pourquoi, pas de lire l'étiquette !"
    kael raison "Attends. Elle dit ce que le système voit. Pas ce qu'il s'est passé."
    ryn colere "Alors quelqu'un a pris les caisses. C'est quand même pas compliqué !"
    menu:
        "RÉFUTATION — Contester la conclusion de Ryn.":
            call devoures_j16_refute("vol") from _call_devoures16_refutation_vol
            if _return:
                $ devoures_j16_refutations += 1
                call cutin("noam") from _call_devoures16_cutin_vol
                noam raison "Non, on ne sait pas ça. Le lecteur confirme les arrivées, mais on n'a pas le détail de chaque retrait. Un journal de réception, ça ne prouve pas qu'une caisse a été volée."
                ryn agace "Donc les caisses ont disparu toutes seules ?"
                noam raison "J'ai pas dit ça. J'ai dit qu'on n'a pas encore les moyens de reconstituer ce qui est arrivé entre les deux."
                nyra raison "Exactement. C'est pour ça que je veux entendre les témoignages avant qu'on désigne un coupable."
            else:
                noam hesitation "On ne sait même pas combien de retraits ont été faits depuis le quatorze..."
                nyra raison "Et tant qu'on ne le sait pas, on ne peut pas appeler ça un vol établi."
        "Laisser Elias répondre à Ryn.":
            noam neutre "Attends, laisse Elias finir."
            nyra raison "Oui. On n'a pas encore vérifié ce qui est parti entre la réception et aujourd'hui."
    elias agace "Tu sais pas si c'est des caisses. T'as une idée de ce qu'on recevait ?"
    ryn colere "De quoi manger, Elias. C'est un concept assez simple."
    nyra raison "Ryn, je vais te demander une chose. Tu as vu quelqu'un transporter une caisse ?"
    ryn agace "Non, mais..."
    nyra raison "Alors ne commence pas par désigner un voleur."
    ryn raison "Tu me demandes d'en trouver un, ou tu veux juste que je ferme ma gueule ?"
    mara neutre "Je crois qu'elle aimerait bien les deux."
    noam raison "On peut savoir ce qu'on a reçu le quatorze, au moins ?"
    nyra raison "Le journal dit qu'il y avait de quoi nourrir douze représentants jusqu'à la prochaine livraison."
    tomas reflexion "Ça devrait représenter plusieurs jours de repas. On peut difficilement tout absorber sans s'en rendre compte."
    lysa blase "À moins que ce soit Goumi qui mange la nuit."
    elias surpris "Goumi ?"
    lysa neutre "Elle est partout. Peut-être qu'elle a une bouche dans le mur."
    julian determine "Vous plaisantez, mais je ne vois aucune raison de considérer les machines comme totalement étrangères au problème."
    mara agace "Julian, Goumi est un programme. Elle ne s'est pas fait un sandwich."
    goumi vide "Je ne consomme pas de nourriture."
    lysa sourire "Ah, elle a répondu. Ça, c'est suspect."
    sael agace "Lysa, s'il te plaît. Deux secondes."
    "Nyra ne rit pas. Elle tourne sa tablette vers Elias."
    nyra raison "Je veux que tu vérifies la réception cet après-midi. Pas maintenant, devant tout le monde."
    elias agace "J'allais le proposer. Je veux juste pouvoir toucher au lecteur sans qu'on me demande toutes les trente secondes si j'ai trouvé un assassin."
    ryn raison "On parlera du lecteur quand Elen nous aura expliqué les repas."
    elen surpris "Pardon ?"
    ryn agace "Tu faisais les menus. Si les quantités étaient prévues pour nous, pourquoi ça manque ?"
    elen inquiet "Mais j'ai pas tout mangé !"
    mara agace "Il a pas dit ça."
    ryn raison "J'ai pas dit ça, non. Enfin, t'en prenais toujours un peu plus, non ?"
    elen inquiet "Je goûtais. C'est normal, je cuisine."
    tomas reflexion "Ce n'est pas parce qu'elle goûte qu'elle consomme plusieurs journées de réserves."
    ryn agace "Et les fraises ? Elle en parlait tout le temps. On en avait combien ?"
    sael colere "Ryn. Tu veux vraiment qu'on commence à compter les bouchées d'Elen ?"
    elen inquiet "J'en ai mangé, oui. Mais je croyais qu'on avait le droit. J'ai pas caché les fraises."
    mara raison "Et si elle en a mangé plus que nous, ça veut pas dire qu'elle a vidé un entrepôt."
    ryn colere "Vous êtes tous en train de la défendre sans même savoir !"
    "Elen baisse les yeux. Nyra laisse le silence s'installer assez longtemps pour que Ryn perde son élan."
    nyra raison "Noam. Tu as quelque chose à ajouter ?"
    menu:
        "RÉFUTATION — Défendre Elen à partir des faits.":
            call devoures_j16_refute("elen") from _call_devoures16_refutation_elen
            if _return:
                $ devoures_j16_refutations += 1
                call cutin("noam") from _call_devoures16_elen_refute
                noam determine "Attends. Ce n'est pas Elen qui décidait combien chacun devait manger. Kami calculait les portions pour les besoins de chaque représentant."
                noam raison "Les quantités prévues tenaient déjà compte de nos appétits. Qu'Elen mange davantage que moi n'explique pas pourquoi toutes les réserves ont disparu."
                elen surpris "Oui ! C'est ce que je voulais dire. Enfin... je savais pas comment le dire."
                ryn reflexion "D'accord. Mais il pouvait y avoir des gens qui reprenaient du rab."
                noam raison "Peut-être. C'est une autre question. Tu peux pas lui mettre tout ça sur le dos."
                sael raison "Voilà. Et on a tous déjà pris quelque chose en dehors des repas."
            else:
                noam hesitation "Ce qu'Elen mange ne suffit pas à expliquer tout ce qui manque. Enfin... je peux pas le prouver avec ce qu'on sait."
                elen inquiet "Merci d'essayer, mais j'ai pas envie que vous vous engueuliez encore pour moi."
                nyra raison "Nous vérifierons les quantités. Pour l'instant, personne n'a démontré qu'Elen avait fait disparaître des caisses."
        "Demander un relevé de cuisine plutôt que l'accuser.":
            noam hesitation "On pourrait vérifier ce qui est passé par la cuisine, quand même."
            elen inquiet "Je peux te montrer mes menus. Mais il faut pas me regarder comme si je savais où sont les caisses."
            nyra raison "Nous vérifierons les menus. Ça n'autorise personne à désigner Elen comme responsable."
            tomas raison "Et les menus ne prouvent pas non plus ce que chacun a mangé ensuite."
    elen reflexion "Je peux prendre mon carnet, si vous voulez. Je l'ai dans ma chambre."
    mara raison "Reste assise, Elen. Personne n'a besoin que tu reviennes avec tes recettes sous le bras."
    elen inquiet "Je veux juste aider..."
    julian determine "Pour ma part, je refuse qu'on écarte l'hypothèse d'une défaillance de Kami."
    kael raison "C'est une hypothèse. Mais elle peut pas nous servir de conclusion chaque fois qu'on comprend pas quelque chose."
    julian agace "Et que proposes-tu, Kael ? Nous accuser les uns les autres jusqu'à ce qu'une personne craque ?"
    nyra raison "Ce serait pratique, en effet, que quelqu'un finisse par avouer quelque chose. Ça ne veut pas dire qu'il ou elle serait coupable."
    noam surpris "C'est censé nous rassurer ?"
    nyra raison "Non. C'est censé vous faire réfléchir avant de parler."
    elias reflexion "Il y a une autre possibilité : les données de livraison sont exactes, mais le contenu des caisses ne correspondait pas au manifeste."
    tomas raison "Ça voudrait dire une erreur au chargement."
    elias raison "Ou à l'étiquetage. Ou un lot endommagé. J'en sais rien, j'ai pas encore vérifié."
    ryn raison "Si t'as pas vérifié, pourquoi tu nous le dis ?"
    elias agace "Parce que c'est littéralement ce que Nyra nous demande !"
    lysa blase "Si on doit tous attendre d'avoir tout vérifié avant de parler, le prochain repas arrivera avant la fin de la réunion."
    julian agace "Voilà qui serait une excellente manière d'obtenir un ravitaillement."
    mara raison "Je peux poser une question bête ? Qui avait le droit de prendre des provisions ?"
    nyra raison "Tout le monde."
    mara agace "Alors tu peux faire le tour des douze. Ça nous avancera beaucoup."
    nyra raison "C'est ce que je fais depuis tout à l'heure."
    mara surpris "Quoi ?"
    nyra raison "Je vous ai demandé où vous étiez, ce que vous aviez pris, si vous aviez vu des caisses. Certains répondent. D'autres passent leur temps à mettre la question sur leur voisin."
    ryn colere "Tu nous interroges depuis le début ?"
    nyra neutre "Oui."
    sael raison "T'aurais pu prévenir."
    nyra raison "Si je commence par dire « qui a volé la nourriture », tout le monde se défend. Je préfère savoir ce que vous savez."
    kael reflexion "Et si quelqu'un te dit quelque chose de travers parce qu'il panique, tu vas en faire quoi ?"
    nyra raison "Rien tant que je n'aurai pas vérifié."
    noam agace "Tu le promets ? Parce que ça ressemble de plus en plus à un piège."
    nyra raison "Je promets de ne pas confondre une contradiction et une preuve."
    "Iris a suivi l'échange sans intervenir. Elle repousse simplement son verre pour laisser passer le bras de Sael."
    iris neutre "On pourrait peut-être arrêter de faire passer la tablette comme un objet qu'on aurait volé."
    sael neutre "Pardon. Tu veux de l'eau ?"
    iris neutre "J'en ai. Merci."
    ryn agace "Il reste quand même le problème : tout le monde pouvait se servir. Quelqu'un a peut-être emporté de quoi tenir cinq jours dans sa chambre."
    tomas reflexion "Pas nécessairement quelqu'un seul. Plusieurs retraits ordinaires peuvent s'accumuler."
    mara raison "Ça, ça fait une belle phrase pour dire qu'on sait rien."
    nyra raison "On sait une chose : les réserves publiques sont vides et nous ne pouvons pas les reconstituer avant le prochain ravitaillement."
    julian agace "Sauf si Kami décide de nous répondre !"
    nyra raison "Ce n'est pas un plan, Julian."
    julian determine "C'est une exigence parfaitement légitime."
    nyra raison "Je t'ai pas dit le contraire. Mais on ne peut pas organiser les repas sur une réponse qui n'arrive pas."
    "Ryn tape deux doigts sur la table. Mara les fixe jusqu'à ce qu'il s'arrête."
    ryn raison "D'accord. Donc on fouille les chambres."
    mara colere "Non. Tu ne mets pas un pied chez moi."
    ryn colere "Si tout le monde est innocent, de quoi t'as peur ?"
    sael agace "C'est pas comme ça que ça marche."
    elias raison "Même en fouillant, tu vas trouver des emballages de ce qu'on a mangé avant. Ça ne dira pas qui a pris quoi."
    lysa neutre "Et des sous-vêtements. Ça va être passionnant."
    tomas reflexion "Une liste volontaire de ce qu'on possède serait peut-être moins intrusive."
    mara raison "Volontaire. J'insiste sur le mot."
    nyra raison "C'est ce que j'allais proposer. Mais on va arrêter de prétendre qu'on peut régler tout ça uniquement avec des listes."
    noam reflexion "Tu veux faire quoi, alors ?"
    nyra determine "À partir de ce soir, toute nourriture encore présente dans le Conclave doit être déposée à la cafétéria. Elen et moi ferons l'inventaire. On la mettra au réfrigérateur et on la partagera selon les besoins."
    elen sourire "D'accord ! Je peux faire des étiquettes avec les prénoms. Comme ça, personne prendra la part de quelqu'un d'autre."
    mara agace "Attends, toi, t'es déjà d'accord ?"
    elen surpris "Bah... Nyra a compté. Si elle dit qu'il faut rassembler ce qui reste, c'est sûrement mieux."
    mara colere "Et depuis quand on doit obéir à Nyra ? T'as aucun droit de décider ce qu'on garde dans nos chambres."
    "Nyra ne hausse pas la voix. Elle se tourne entièrement vers Mara."
    nyra raison "Tu as de la nourriture cachée dans ta chambre, Mara ?"
    mara surpris "Quoi ?"
    nyra raison "Je te demande si tu en as."
    mara colere "Mais c'est quoi, cette question ?"
    nyra neutre "Tu viens de défendre ton droit à en garder. Je veux savoir si tu parles d'un principe ou d'un fait."
    "Ryn se redresse. Deux autres personnes regardent Mara. Elle le remarque aussitôt."
    mara agace "Non. J'ai rien. Et je n'ai pas dit que j'avais quoi que ce soit."
    nyra raison "Alors tu comprends pourquoi je demande que tout le monde déclare ce qu'il possède."
    mara raison "Je comprends surtout que tu viens de me faire passer pour une voleuse en posant une question."
    nyra fatigue "Je pose la même question à tout le monde."
    mara agace "Ouais. Je vois ça."
    "Mara pourrait continuer. Elle s'enfonce dans son siège à la place, pendant que Ryn la regarde encore."
    elen neutre "Moi, je lui fais confiance. Nyra essaie de faire en sorte que tout le monde mange, non ?"
    sael raison "Elen, elle peut vouloir bien faire et se tromper quand même."
    elen surpris "Ah... Oui. Mais si on garde chacun un peu de nourriture, on saura jamais ce qu'il reste."
    kael reflexion "La réquisition, c'est une règle qu'on vote ou une demande qu'on accepte ?"
    nyra raison "C'est une mesure d'urgence. Je vous demande d'y participer, pas de me confier vos chambres."
    julian determine "Nous pourrions parfaitement la soumettre au prochain scrutin."
    ryn agace "Dans trois jours ? Tu veux manger le bulletin ?"
    julian colere "Je parle d'une décision entre nous !"
    noam raison "Et le frigo ? Si quelqu'un y met quelque chose, qui empêche le suivant de tout prendre ?"
    nyra raison "Pour ce soir, le verrou électronique du frigo empêchera de se servir librement. Elen et moi restons à la cafétéria. Demain, il faudra un vrai cadenas et une manière de noter les retraits."
    elias reflexion "Je peux regarder s'il reste de quoi fabriquer un cadenas à l'atelier. Mais pas avant demain."
    nyra raison "Ça me va. Le verrou électronique ne suffit pas : je ne veux pas qu'un simple code donne accès aux réserves. Et je ne confierai pas une clé à la première personne qui passe."
    tomas raison "Donc on dépose les éventuelles réserves, on les compte et on ne distribue rien avant d'avoir établi les quantités ?"
    nyra raison "Sauf besoin immédiat. Et on le notera."
    mara agace "Je veux qu'on puisse contester les chiffres. Pas découvrir après coup ce que t'as décidé."
    nyra raison "D'accord. Chacun pourra lire le relevé."
    sael raison "Et pas de fouille des chambres. On est clairs ?"
    ryn agace "Pour ce soir."
    nyra colere "Non. Pas « pour ce soir ». Personne n'entre chez un autre sans son accord."
    elen neutre "Je peux aller chercher des feuilles ? Ça m'aidera pour les étiquettes."
    mara fatigue "Oui, Elen. Va chercher des feuilles."
    elen surpris "Tu veux que je t'en prenne aussi ?"
    mara agace "Non. Enfin... merci."
    "La discussion se termine en petits groupes. Personne ne dit qu'il est rassuré. Nyra conserve les réponses sur sa tablette, et je remarque que Mara attend qu'elle tourne le dos pour se lever."
    $ hideGroup()
    $ current_period = "Soir"
    $ current_scene_active = "_DEV16_CHAMBRE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures16_exit_conclave
    call CORRIDOR_NAVIGATION("sas") from _call_devoures16_return_chambre
    $ current_scene_active = None
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_devoures16_enter_room

    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    "Je pose ma tablette sur le bureau. La convocation de Nyra est toujours en haut de mes notifications, suivie de vingt messages du groupe."
    play sound "audio/sfx_knock.mp3"
    "On frappe. Je reconnais la voix d'Iris avant même de déverrouiller."
    iris neutre "Noam ? C'est moi. Je peux te parler deux minutes ?"
    call PLAY_DOOR_OPEN(renpy.displayable("bg_chambre")) from _call_devoures16_iris_open
    scene bg_chambre at adaptive_fullscreen
    $ showGroup([("iris","neutre",.32),("noam","neutre",.69)], instant=True)
    iris neutre "Je viens pour le sac. C'est toi qui l'as toujours ?"
    noam surpris "Ah. Donc c'est pour ça."
    iris agace "Tu pensais que je venais te demander de me résumer les trois heures de procès de Nyra ?"
    noam neutre "Ça a pas duré trois heures."
    iris sourire "C'est l'impression que j'ai eue. Il paraît que Goumi est accusée de manger les réserves."
    noam sourire "Lysa a lancé ça pour rire."
    iris neutre "Julian avait pas l'air de rire, lui."
    noam reflexion "Toi, t'as presque rien dit."
    iris raison "Parce que j'avais rien de plus à dire. Je vais pas inventer une théorie pour remplir un silence."
    noam raison "Tu as raison."
    iris neutre "Et je veux savoir ce qu'on fait de nos paquets avant que Nyra commence à demander à chacun d'ouvrir ses tiroirs."
    if devoures_reported_provisions:
        noam neutre "Je lui ai dit qu'on avait le sac. Elle sait déjà."
        iris surpris "Ah. Tu m'avais pas dit que t'allais le faire."
        noam raison "Elle me posait la question au stockage. J'allais pas prétendre qu'il existait pas."
        iris neutre "Je te reproche pas de lui avoir dit. Je veux juste savoir ce que tu comptes faire maintenant."
    else:
        noam hesitation "Je lui ai pas dit combien il en restait."
        iris reflexion "D'accord. Donc si on dépose quelque chose, elle va découvrir que tu savais depuis le début."
        noam agace "On sait même pas d'où vient ce sac."
        iris raison "Justement. Ça rend la décision moins simple, pas plus facile."
    noam reflexion "Tu voudrais qu'on le donne ?"
    iris neutre "Je voudrais surtout pas me retrouver à mentir à tout le monde pour protéger quatre biscuits. Ou six. Enfin, ce sont même pas des repas."
    noam agace "Je t'ai pas demandé de mentir."
    iris neutre "Non. Mais si quelqu'un me pose la question, j'aimerais savoir ce que je réponds."
    "Elle s'assoit sur le bord du lit, pas tout à fait confortablement, et tire ma chaise vers elle du bout du pied."
    iris sourire "Assieds-toi. Tu vas pas rester debout à me regarder comme si j'étais venue te demander ta main."
    noam sourire "Ça aurait été une manière originale de commencer."
    iris agace "Noam..."
    noam neutre "Pardon."
    "Elle attrape ma tablette, ouverte sur le relevé du vote, et la fait défiler sans vraiment lire."
    iris reflexion "Tu sais, à l'école, je faisais débattre les enfants sur des choses ridicules. Des trucs qu'ils défendaient comme si leur vie en dépendait."
    noam raison "Genre quoi ?"
    iris neutre "Une fois, un gamin a soutenu qu'il fallait cacher la lune pour mieux dormir. Il avait un dessin avec des rideaux assez grands pour couvrir le ciel."
    noam sourire "Juliette aurait adoré."
    iris reflexion "Juliette ?"
    noam neutre "Elle aurait été capable de lui demander où on achète ces rideaux."
    iris neutre "C'est... ta copine, Juliette ?"
    noam surpris "Quoi ? Non !"
    iris neutre "Oh. D'accord."
    noam agace "Pourquoi tu demandes ça comme ça ?"
    iris sourire "Parce que tu viens de dire son prénom avec un sourire énorme. Ça laisse des possibilités."
    noam neutre "C'est pas ma copine."
    iris reflexion "J'ai compris. Je demandais, c'est tout."
    "Elle replie un coin de la couverture, puis le déplie aussitôt."
    noam sourire "Tu voulais savoir si j'étais pris ?"
    iris agace "Je voulais savoir de qui tu parlais, idiot. Tu vas m'expliquer ou me laisser deviner toute la soirée ?"
    noam sourire "C'est bon, c'est bon."
    noam raison "Elle disait tout le temps qu'il restait un espace entre les rideaux. J'ai changé ceux de sa chambre deux fois."
    iris neutre "Une pince à linge."
    noam surpris "Quoi ?"
    iris sourire "Tu pinces les deux pans ensemble. On peut reprendre une conversation normale, maintenant que j'ai sauvé tes rideaux ?"
    noam sourire "Je suis vexé de pas y avoir pensé."
    iris rire "Tu devrais."
    "Elle rit, puis étouffe un bâillement contre sa manche."
    noam reflexion "Tu as mal dormi ?"
    iris fatigue "Pas beaucoup. Ça va, je suis juste crevée. Et la réunion m'a achevée."
    noam neutre "Tu veux de l'eau ?"
    iris neutre "J'en ai dans ma chambre, merci. Je vais rentrer avant de m'endormir ici."
    noam reflexion "On en revient au sac, du coup."
    iris raison "Oui. Je suis venue pour ça. Et un peu pour parler d'autre chose. Apparemment, c'était pas une mauvaise idée."
    "Je me lève pour la raccompagner. Elle pose la main sur le chambranle."
    iris neutre "Peu importe ce que tu décides, fais-le parce que tu l'as choisi. Pas parce que Nyra t'a regardé pendant cinq secondes."
    noam raison "Je te dirai."
    iris sourire "Bonne nuit, Noam. Et promets-moi de ne pas acheter un troisième rideau."
    noam sourire "Je vais essayer."
    "Elle s'éloigne vers sa chambre. Je referme sans bruit."
    $ hideGroup()
    $ current_period = "Nuit"
    "Le message de Nyra reste affiché : « Déposez toutes les réserves alimentaires à la cafétéria avant la fin de la soirée. Inventaire public demain. »"
    "Je tire le sac de mon tiroir. Les paquets tiennent tous dans une seule main. C'est presque insultant de penser qu'on pourrait se disputer pour si peu."
    menu:
        "Déposer tous les paquets pour le partage collectif.":
            $ devoures_requisition_choice = "total"
            $ devoures_public_stock = devoures_provisions
            $ devoures_provisions = 0
            $ devoures_reported_provisions = True
            "Je remonte à la cafétéria. Elen est assise devant un carnet ; Nyra vérifie les placards. Elles me regardent déposer le sac sur le comptoir."
            $ showGroup([("nyra","raison",.25),("elen","neutre",.52),("noam","fatigue",.80)], instant=True)
            elen sourire "Oh ! T'en as trouvé ! Je vais les compter."
            nyra raison "On les met dans le frigo verrouillé. Elen, note la quantité et le nom de Noam. Rien ne sera distribué sans qu'on sache ce qui est entré."
            noam raison "Je veux pouvoir vérifier la liste demain."
            nyra neutre "Tu pourras."
            $ hideGroup()
        "Déposer un paquet, en garder le reste.":
            $ devoures_requisition_choice = "partiel"
            $ devoures_public_stock = 1
            $ devoures_provisions -= 1
            $ devoures_reported_provisions = True
            "Je choisis un paquet. Le plus petit, je crois. Ça n'a aucun sens : ils sont identiques."
            "À la cafétéria, Elen prend le paquet avec un sourire soulagé. Nyra l'inscrit sur sa liste, puis regarde le sac que je tiens encore."
            $ showGroup([("nyra","raison",.30),("noam","inquiet",.70)], instant=True)
            nyra raison "C'est tout ce que tu déposes ?"
            noam hesitation "Pour ce soir, oui."
            nyra fatigue "Je note un paquet. Je note aussi que tu en gardes. Ne me demande pas demain de dire autre chose."
            $ hideGroup()
        "Conserver le sac sans rien déclarer de plus.":
            $ devoures_requisition_choice = "cacher"
            "Je repose le sac derrière mes affaires. Si Nyra me demande demain combien j'en ai, je devrai choisir mes mots avec beaucoup plus de soin."
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je me retrouve seul, de nouveau. Dans le couloir, deux personnes discutent à voix basse. Je ne distingue pas leurs mots."
    "Hier, j'aurais ouvert ma porte pour savoir ce qui se passait. Ce soir, je vérifie d'abord que mon tiroir est fermé."
    call devoures_day_end(16) from _call_devoures_day_end_j16
    jump devoures_j17
