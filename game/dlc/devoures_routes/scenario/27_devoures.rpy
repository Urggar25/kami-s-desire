# Les Dévorés — jour 27
label devoures_j27:
    $ current_day = 27
    $ day_id = 27
    $ cafeteria_food_level = "empty"
    $ roadmap_set_current("day_devoures_27")
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen
    play music audio.music_mystery_01 fadein 1.0 volume .42
    play sound "audio/sfx_paper.mp3" volume .19
    "Il y a un mot sous la porte. Je le retourne, parce que je crois que le texte est de l'autre côté. Non. « L'eau de droite a meilleur goût. » Pas de signature."
    "Je vais au lavabo. L'eau a le même goût des deux côtés."
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("mara","neutre"),("ryn","agace"),("noam","fatigue")], instant=True)
    "Ryn s'est assis par terre. Mara tient deux gobelets emboîtés. Elle en dégage un et le lui passe sans interrompre ce qu'elle dit."
    mara raison "Tu te lèves pas tant que ça tourne. Je m'en fous que tu veuilles aller au vote, c'est pas dans la prochaine minute."
    ryn agace "Je vais pas au vote. C'est l'eau qui me barbouille à force. Même elle, j'en peux plus. Bois un coup, toi, pour voir. Non, pas le mien."
    noam reflexion "C'était toi, le mot ?"
    ryn reflexion "Quoi ?"
    noam reflexion "Rien. Désolé. On est sûrs de l'heure pour demain ?"
    mara raison "Non. On est sûrs du jour, si on croit ce qu'elle a dit. On a encore deux tours à répartir avant minuit. Nyra veut qu'on en parle avant que les gens se pointent devant le sas au hasard."
    ryn agace "Moi je peux rester assis devant. Pas toute la nuit. Et je veux pas quelqu'un qui m'explique comment je dois signaler que je vais pisser."
    mara reflexion "Tu veux que je te fasse un mot ? Ryn demande l'autorisation de pisser. Il a fait tous ses devoirs."
    "Ryn me regarde comme si j'allais la défendre. Il finit par prendre son gobelet et souffle dedans. Je ne sais pas de quoi on vient de rire. Ça fait du bien quand même."
    if devoures_policy == "collectif":
        ryn fatigue "J'ai entendu que tu voulais laisser les gens venir vérifier les comptes quand ça leur chantait."
        noam raison "Oui. Mais ça veut pas dire qu'ils pourront interrompre le service toutes les deux minutes."
        mara raison "Je leur montrerai moi-même, s'il faut. J'ai pas envie que tu deviennes le seul à savoir lire une addition."
        ryn agace "Tant qu'on me demande pas d'attendre deux heures parce que vous avez un problème de calcul."
        noam fatigue "On essaiera de faire vite."
    elif devoures_policy == "autorite":
        ryn raison "Julian m'a demandé de prendre le premier tour. Tu confirmes ?"
        noam raison "Oui, mais si tu te sens pas bien, tu te fais remplacer."
        mara agace "On vient vraiment de passer de « tu veux nous aider ? » à « tu confirmes ? » en une nuit ?"
        ryn agace "Au moins, je sais à qui demander."
        noam fatigue "C'est le but."
        mara raison "Je sais. C'est ça qui m'inquiète."
    else:
        ryn agace "Alors, t'as monté ton petit groupe ?"
        noam raison "J'ai pas monté de groupe. Je veux juste que les gens qui veulent rester au dortoir puissent le faire."
        mara raison "Je peux descendre avec eux et venir ici après. On a encore le droit de changer de pièce."
        ryn colere "Ouais. Jusqu'au moment où il faudra choisir qui on appelle quand ça s'ouvre."
        noam fatigue "Appelle Nyra. Elle a la clé."
        ryn raison "Au moins, ça, c'est clair."
    "Ryn tente de se relever. Mara lui tend le bras."
    ryn agace "Je peux me lever tout seul."
    mara raison "Oui, je t'ai vu. T'as eu besoin de t'asseoir au milieu du mouvement."
    ryn fatigue "J'ai pas envie de passer la journée par terre."
    noam fatigue "Assieds-toi sur une chaise, alors."
    ryn agace "Merci, Noam. Je savais pas que c'était autorisé."
    mara sourire "Lui, il a le droit de se plaindre de l'eau. Moi, j'ai le droit de me plaindre de ses plaintes. C'est très bien organisé."
    ryn fatigue "Tu vas encore me raconter ça demain ?"
    mara neutre "Si t'es là demain, oui."
    "Il ne répond pas tout de suite."
    ryn fatigue "Ouais. Je serai là."
    noam inquiet "Tu peux venir nous voir si ça va pas."
    ryn raison "J'ai compris. Je vais pas vous faire le coup de..."
    "Il s'interrompt."
    mara raison "Viens. Je te raccompagne."
    menu:
        "Proposer une relève courte.":
            noam fatigue "On peut déjà éviter que ce soit toujours la même personne. Une demi-heure. Si t'en peux plus, tu laisses ta place, tu t'arranges avec le suivant."
            ryn agace "D'accord. Mais on se met d'accord avant. L'autre jour j'ai attendu quarante minutes quelqu'un qui disait qu'il venait."
        "Demander que personne ne monte la garde seul.":
            noam fatigue "Deux personnes à chaque tour. Sinon à la fin, on va juste recommencer à demander au type qui était là pourquoi il s'est absenté."
            mara reflexion "Et si les deux mentent ?"
            noam fatigue "Au moins il faudra écrire deux noms avant de les accuser."
            mara raison "Ouais. Bon, t'as pas tort."
    "Mara veut plier son gobelet pour qu'il tienne dans sa poche. Il se fend. Ryn lui tend le sien sans lever les yeux."
    mara surpris "Mais non, je voulais juste… Bon. Je te le rends en descendant."
    ryn fatigue "T'oblige pas à le casser aussi pour qu'on soit quittes."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(["noam", "nyra", "julian", "tomas", "kael", "sael", "lysa"])
    play music audio.music_politics fadein .7 volume .45
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_j27_intro
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("lysa","blase")], instant=True)
    tomas reflexion "Il est quatorze heures. On peut déjà lire le texte, et après on décide si on reste pour le vote. Ça ne nous engage à rien."
    julian agace "Quel luxe. Je me demandais à quel moment cette journée allait nous offrir le droit de nous asseoir pour décider si nous avons le droit de nous asseoir."
    lysa reflexion "T'es resté debout parce que tu voulais raconter ça ?"
    julian agace "J'étais debout pour prendre l'air. Laissez-moi finir au moins une version de cette histoire."
    nyra raison "Le scrutin est celui de Kami. Notre discussion sur le ravitaillement n'en fait pas partie. Je ne veux pas voir un tour de garde apparaître dans un compte rendu comme si c'était un amendement."
    sael reflexion "Et qu'est-ce qu'on dira aux gens qui étaient pas là quand on rédigera ce compte rendu ? On ne leur a jamais demandé s'ils voulaient qu'on leur garde une chaise."
    kael reflexion "Vous pouvez mettre la mienne contre le mur, si elle dérange. J'ai pas envie que quelqu'un se serve de ma présence pour écrire que j'ai approuvé quoi que ce soit. Je suis venu pour écouter Nyra."
    $ close_up("nyra")
    nyra raison "Vous allez faire ce que vous voulez de votre bulletin. Je parle de ce soir. Si demain on recommence à refaire l'histoire du sas à chaque fois qu'une caisse change de main, on ne s'en sortira pas."
    if devoures_policy == "collectif":
        tomas reflexion "On note ce qui arrive, et on laisse le registre dehors. Ça ne veut pas dire que tu peux aller faire l'inventaire dans une chambre. On a déjà vu ce que ça donne."
        sael raison "Je veux le lire aussi. Pas dans trois jours, quand quelqu'un aura corrigé ce qu'il estime être des erreurs."
        nyra raison "Deux personnes signent tout écart. Quelqu'un demande à voir, il voit."
    elif devoures_policy == "autorite":
        nyra raison "Une personne décide des sorties, une personne contrôle ce qui est inscrit. On n'ouvre pas le stock à chaque fois qu'il y a une dispute."
        kael reflexion "Tu as déjà choisi laquelle des deux personnes va dormir, ou c'est aussi sur ton papier ?"
        nyra raison "Aucune des deux ne pourra intervenir seule. Et non, je ne prends pas les deux postes."
        tomas reflexion "On commence à parler de postes alors qu'on n'a même pas une caisse."
    else:
        kael reflexion "Je veux bien être là quand ça s'ouvre. Je ne signe pas votre règlement."
        sael raison "Tu peux compter sans promettre de rester. C'est aussi ce que je vais faire."
        nyra raison "Je ne vous demande pas de me prêter allégeance. Je vous demande d'être là quand la porte s'ouvre et de ne pas crier au vol si vous n'avez rien vu."
    "Il reste quatre places inoccupées."
    $ release_cam(t=.16)
    julian agace "On peut revenir au scrutin ? J'aimerais, pour une fois, savoir ce que nous sommes censés défendre."
    tomas raison "On ne va pas voter sur le fonctionnement du sas. Nyra vient de le dire."
    julian reflexion "Je sais. Je voudrais simplement qu'on évite de découvrir le texte au moment où le terminal s'allume."
    kael neutre "Tu peux lire les anciens, si tu veux. Tu verras, ils sont très amusants quand t'es du mauvais côté."
    sael raison "Kael..."
    kael fatigue "Quoi ? On a bien demandé à des gens de nous laisser entrer dans leur chambre. On leur a expliqué que c'était pour chercher les caisses."
    lysa blase "Et on a trouvé du café. Une très grande avancée pour l'humanité."
    noam fatigue "Le vingt et un, j'avais rien de mieux à proposer."
    tomas raison "Personne n'a dit que tu avais été le seul à le proposer."
    nyra raison "J'ai pris la décision de faire les visites. Ne changeons pas les rôles maintenant."
    julian fatigue "Je suis surtout curieux de savoir si les gens qui ont établi ce programme de scrutins nous écoutent. Il y a quelque chose d'extraordinaire à nous voir réclamer une règle qu'on a passée la semaine à contourner."
    kael reflexion "Tu crois que c'est fait exprès ?"
    julian reflexion "Je ne sais pas. J'aimerais pouvoir poser la question sans obtenir une réponse sur les prochaines caisses."
    lysa blase "Essaye. Tu peux perdre ta voix, au point où on en est."
    julian agace "Merci, Lysa."
    noam raison "Attendez. Si on vote pour un droit, on est pas obligés de prétendre qu'on l'a toujours respecté."
    sael raison "Non. Mais on devrait au moins essayer de le respecter après."
    nyra raison "On entendra le texte. Ensuite, chacun décide."
    tomas reflexion "Et personne ne demande à son voisin ce qu'il a choisi."
    $ hideGroup()
    play sound sfx_announce
    if not kd_trial_live():
        show screen kami_broadcast_ui
    if kd_trial_live():
        $ trial_kami("professeur")
    else:
        scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "La proposition du jour : toute personne privée de liberté doit être informée du motif de sa détention et disposer d’un moyen de la contester."
    kami "Vous avez le droit de voter contre. Vous avez le droit de ne pas voter. Ce serait bien que vous choisissiez quelque chose avant l'arrivée des prochaines caisses."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(["noam", "nyra", "julian", "tomas", "kael", "sael", "lysa"])
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","reflexion"),("sael","raison"),("lysa","blase")], instant=True)
    stop music fadeout .5
    call reactions([("kael","reflexion"), ("sael","inquiet"), ("nyra","raison")]) from _call_devoures_27_droit_react
    kael reflexion "Et là, quand quelqu'un veut pas laisser Elen sortir de sa chambre, on lui dit quoi ? C'est une question, hein. Je cherche où ça s'arrête parce que ça m'intéresse."
    nyra raison "Les Commandements ne s'appliquent pas ici. Mais les règles qu'on adopte pour la station restent les nôtres. Je voudrais bien qu'on commence par répondre quand quelqu'un demande pourquoi on lui interdit quelque chose."
    julian fatigue "A-t-on vraiment besoin de discuter de nos propres portes au moment où nous allons nous prononcer sur celles des prisons de Nexus ? Je vote pour. Non, ne note pas ça, Tomas. Je voterai pour sur mon pupitre."
    lysa blase "Il a même pas son stylet."
    tomas raison "Je le cherchais pour toi, Julian. Tu l'as encore laissé dans la salle de repos."
    julian agace "Oh. Très aimable. Merci."
    sael raison "Je voudrais comprendre ce qu'on appelle un moyen de contester. Est-ce qu'on adresse une demande à Kami ? Et si c'est elle qui nous a enfermés ?"
    tomas reflexion "Le texte ne précise pas qui examine le recours."
    julian agace "Ah ! Nous retrouvons donc notre très chère boîte à messages."
    lysa blase "Votre demande a bien été enregistrée."
    julian agace "Ne fais pas ça, je vais finir par croire qu'elle t'a recrutée."
    kael reflexion "Si le seul recours, c'est de demander à la personne qui a pris la décision de changer d'avis, ça sert à quoi ?"
    nyra raison "Ça oblige au moins à donner un motif. Aujourd'hui, on ne le fait pas forcément."
    noam raison "Et qu'est-ce qui arrive si le motif est faux ?"
    tomas raison "Il faudrait pouvoir présenter des éléments pour le contester. Le texte ne garantit pas qu'on les obtiendra."
    call cutin("sael") from _call_devoures27_sael_objection
    sael colere "Mais on va pas rejeter un autre texte parce qu'il ne règle pas tout !"
    tomas fatigue "Je n'ai pas dit que j'allais le rejeter, Sael."
    sael fatigue "D'accord. Pardon. J'en ai marre de ce qu'on a fait le vingt-quatre."
    julian determine "Je voudrais rappeler qu'il existe une différence fondamentale entre une erreur et une décision arbitraire."
    kael raison "Très bien. Laquelle ?"
    julian reflexion "L'erreur peut être corrigée."
    lysa blase "Et une décision arbitraire ?"
    julian fatigue "Ça dépend de celui qui l'a prise."
    $ close_up("noam")
    noam reflexion "Alors on en revient toujours à la même personne."
    $ release_cam(t=.16)
    nyra raison "Ce n'est pas parce qu'un recours est imparfait qu'il faut se résigner à ne pas en avoir du tout."
    tomas raison "Je suis d'accord."
    kael surpris "Ah."
    tomas fatigue "Quoi ?"
    kael neutre "Rien. Je m'attendais à ce que tu nous fasses une objection sur le mot « personne »."
    tomas neutre "Je peux, si ça te manque."
    lysa blase "Non. Merci, Tomas."
    "Je m'aperçois que je souris. J'aurais aimé que Ryn soit là pour entendre ça."
    if devoures_policy == "autorite":
        sael inquiet "Noam, je veux juste savoir si tu entends ce qu'on est en train de lire. Quelqu'un doit pouvoir contester la décision, même si tu penses qu'il va recommencer."
        noam fatigue "J'entends. J'ai pas encore voté."
    else:
        noam reflexion "Si on veut que quelqu'un se défende, il faudrait déjà qu'il sache de quoi on l'accuse. Ça nous aurait évité des heures le vingt et un."
        nyra raison "Oui. Et ça ne nous dispense pas d'entendre ce qu'il a à dire."
    julian reflexion "Et si on commençait par interroger Kami sur la différence entre une personne qui est détenue et une personne qui ne peut tout simplement pas partir ?"
    kael raison "Tu veux dire nous ?"
    julian determine "Exactement. Je n'ai pas souvenir qu'on nous ait proposé une navette de retour à la demande."
    nyra raison "Nous connaissons les conditions du séjour. Ça ne signifie pas que tout ce qui s'y produit est acceptable."
    sael fatigue "Iris voulait sortir. Elle voulait voir quelqu'un qui puisse l'aider."
    pause .65
    noam triste "Ouais."
    tomas inquiet "Je ne sais pas si ce texte aurait permis de la faire sortir."
    sael raison "Moi non plus. Mais je voudrais qu'on arrête de considérer que le problème disparaît dès qu'on dit que le règlement est connu."
    call reactions([("kael","fatigue"),("nyra","inquiet"),("julian","fatigue")]) from _call_devoures27_iris_droit
    kael fatigue "Je vais voter. J'ai pas besoin que vous soyez d'accord avec moi."
    julian fatigue "Pour une fois, je suis entièrement d'accord avec cette phrase."
    lysa blase "Alors n'en ajoute pas une deuxième."
    julian neutre "Très bien."
    nyra raison "On n'a pas besoin de conclure. On peut passer au vote."
    $ hideGroup()
    play music audio.music_politics fadein .7 volume .43
    $ vote_phase3_amendment_override = _("Toute personne privée de liberté doit être informée du motif de sa détention et disposer d’un moyen de la contester.")
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
    $ trial_end()
    $ _devoures_j27_ballot = renpy.call_screen("vote_screen")
    $ _devoures_j27_ballot = _devoures_j27_ballot if _devoures_j27_ballot in ("pour","contre","abstention") else "abstention"
    # 7 présents (dont Noam), 4 absents ; 4 votes pour et 2 abstentions parmi les six autres présents.
    $ _devoures_ballots = ["pour"] * 4 + ["abstention"] * 6 + [_devoures_j27_ballot]
    $ renpy.random.shuffle(_devoures_ballots)
    $ vote_phase3_results = [("Bulletin %02d" % (i+1), value) for i,value in enumerate(_devoures_ballots)]
    $ vote_phase3_pending_votes = list(vote_phase3_results)
    $ vote_phase3_counts = {"pour": 0, "abstention": 0, "contre": 0}
    $ vote_phase3_current_name = ""
    $ vote_phase3_current_vote = None
    $ vote_phase3_tally_index = 0
    $ vote_phase3_tally_done = False
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ vote_phase3_amendment_override = None
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    if _devoures_j27_ballot == "contre":
        kami "Le texte est rejeté. Vous poursuivrez avec les dispositions existantes."
    else:
        kami "Aucun vote défavorable. Le texte est adopté."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(["noam", "nyra", "julian", "tomas", "kael", "sael", "lysa"])
    $ trial_session_group([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","reflexion"),("sael","raison"),("lysa","blase")], instant=True)
    if _devoures_j27_ballot == "contre":
        sael triste "Il y a encore quelqu'un qui a voté contre."
        julian fatigue "Quelqu'un a choisi de ne pas donner ce droit. Je vais essayer de ne pas passer la soirée à me demander pourquoi."
        noam fatigue "Il y a peut-être une raison."
        kael raison "Oui. Et si la personne veut la donner, elle la donnera."
    else:
        sael fatigue "C'est adopté."
        julian fatigue "Enfin."
        noam reflexion "On pourrait commencer par appliquer le principe ici."
        nyra raison "On en reparlera ce soir."
    tomas fatigue "Je vais transmettre le résultat à ceux qui sont restés au dortoir."
    lysa raison "Envoie-leur aussi le texte, pas juste le nombre."
    tomas raison "Oui."
    kael fatigue "Je viens avec toi. Je veux pas qu'on dise que ceux qui sont pas venus ont voté contre."
    nyra raison "Personne n'a dit ça."
    kael fatigue "Je sais. J'aimerais que personne le dise après."
    "Nous quittons la salle."
    $ trial_end()
    $ hideGroup()
    "L'écran de mon pupitre s'éteint. Je quitte la salle."
    stop music fadeout 1.1
    $ current_period = "Soir"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("lysa","blase"),("noam","fatigue")], instant=True)
    if devoures_policy == "rupture":
        "Je suis venu prendre des nouvelles, pas assurer un tour de garde. Lysa attend sa relève."
    elif devoures_policy == "autorite":
        "Julian m'a transmis l'horaire. Je viens vérifier que la garde se déroule comme prévu."
    else:
        "J'ai proposé de tenir compagnie à Lysa jusqu'à sa relève."
    lysa blase "Ah, c'est toi. Pose ton gobelet ailleurs. Si tu le fais tomber sous la grille, je vais l'entendre rouler pendant deux heures."
    noam reflexion "T'en as un ?"
    lysa blase "J'en ai deux. Je sais même plus lequel est à moi. Tiens, prends celui avec un trait."
    lysa fatigue "Tu sais ce qui m'énerve ? Si la livraison arrive vraiment, tout le monde va dire que c'était pas la peine de s'en faire autant."
    noam fatigue "Toi, tu vas dire quoi ?"
    lysa blase "Rien, j'aurai la bouche pleine. Deux minutes, après je réponds."
    "Elle parle assez bas pour que je sois le seul à l'entendre. C'est la première fois depuis des jours que quelqu'un me parle de demain autrement qu'en me demandant de tenir jusqu'à demain."
    play sound "audio/sfx_paper.mp3" volume .17
    "Je lui montre mon mot. Elle le lit, tourne la tête vers l'autre bout du couloir, puis me le rend."
    lysa blase "C'est Elen. Elle en a fait plus d'un. Elle a dû conclure qu'on se parlait mieux par écrit."
    noam reflexion "Y a de quoi lui répondre ?"
    lysa blase "Le mot a deux côtés, Noam."
    "Je ne sais pas quoi mettre. Je pose le papier sur mon genou et j'écris juste : « J'ai essayé. »"
    noam fatigue "Tu crois qu'elle va finir par venir nous parler comme avant ?"
    lysa fatigue "Je sais pas. Elle a essayé de me demander où j'avais trouvé mon gobelet. J'ai répondu, puis j'ai passé deux minutes à me demander pourquoi elle voulait savoir."
    noam triste "Ça t'arrive tout le temps ?"
    lysa raison "Non. Mais ça m'arrive. Et je crois pas que je puisse lui dire que ça n'arrivera plus jamais."
    noam fatigue "Moi non plus."
    lysa blase "Tu peux au moins répondre au mot. Elle a pas demandé un rapport."
    noam sourire "Je viens de le faire."
    lysa neutre "Oui, j'ai vu. Une production littéraire remarquable."
    if devoures_choice == "manger":
        lysa fatigue "Et toi, tu crois que demain tu pourras manger devant nous ?"
        noam culpabilite "Je sais pas. J'ai pas essayé."
        lysa raison "Je vais pas te regarder faire. Mais si t'as besoin de partir, pars."
    elif devoures_choice == "proteger":
        lysa raison "Demain, si tu vois un truc qui va pas, tu nous le dis. Pas après avoir décidé tout seul si c'est une bonne idée."
        noam culpabilite "D'accord."
        lysa fatigue "J'espère."
    else:
        lysa raison "Et si demain quelqu'un recommence à raconter qu'Elen nous a menti sur le repas, tu le corriges. J'ai pas envie d'avoir cette conversation à ta place."
        noam fatigue "Je le ferai."
        lysa neutre "Bien."
    noam reflexion "Tu veux que je reste jusqu'à la relève ?"
    lysa fatigue "Oui. Mais on parle pas du vote."
    noam neutre "Tu veux parler de quoi ?"
    lysa blase "Des chaussures de Julian. J'ai encore un doute sur le nombre qu'il a emmené."
    noam sourire "Je vais pas aller vérifier dans sa chambre."
    lysa sourire "Ah, progrès considérable."
    "Pour la première fois de la soirée, je cesse de regarder le terminal."
    $ hideGroup()
    call devoures_day_end(27) from _call_devoures_end_27
    jump devoures_j28

# Durée cible : 5 à 10 minutes, selon lecture et choix.
