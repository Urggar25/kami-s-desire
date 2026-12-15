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
    play music audio.music_politics fadein .7 volume .45
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_devoures_j27_intro
    $ showGroup([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","neutre"),("sael","neutre"),("lysa","blase")], instant=True)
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
    "Personne n'utilise la chaise à côté de la mienne. Elle est restée en biais. Je la remets face à la table avec le bout de ma chaussure. Ça fait un bruit qui me donne envie de m'excuser auprès de tout le monde."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "La proposition du jour : toute personne privée de liberté doit être informée du motif de sa détention et disposer d’un moyen de la contester."
    kami "Vous avez le droit de voter contre. Vous avez le droit de ne pas voter. Ce serait bien que vous choisissiez quelque chose avant l'arrivée des prochaines caisses."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue"),("nyra","raison"),("julian","agace"),("tomas","raison"),("kael","reflexion"),("sael","raison"),("lysa","blase")], instant=True)
    stop music fadeout .5
    call reactions([("kael","reflexion"), ("sael","inquiet"), ("nyra","raison")]) from _call_devoures_27_droit_react
    kael reflexion "Et là, quand quelqu'un veut pas laisser Elen sortir de sa chambre, on lui dit quoi ? C'est une question, hein. Je cherche où ça s'arrête parce que ça m'intéresse."
    nyra raison "Les Commandements ne s'appliquent pas ici. Mais les règles qu'on adopte pour la station restent les nôtres. Je voudrais bien qu'on commence par répondre quand quelqu'un demande pourquoi on lui interdit quelque chose."
    julian fatigue "A-t-on vraiment besoin de discuter de nos propres portes au moment où nous allons nous prononcer sur celles des prisons de Nexus ? Je vote pour. Non, ne note pas ça, Tomas. Je voterai pour sur mon pupitre."
    lysa blase "Il a même pas son stylet."
    tomas raison "Je le cherchais pour toi, Julian. Tu l'as encore laissé dans la salle de repos."
    julian agace "Oh. Très aimable. Merci."
    if devoures_policy == "autorite":
        sael inquiet "Noam, je veux juste savoir si tu entends ce qu'on est en train de lire. Quelqu'un doit pouvoir contester la décision, même si tu penses qu'il va recommencer."
        noam fatigue "J'entends. J'ai pas encore voté."
    else:
        noam reflexion "Si on veut que quelqu'un se défende, il faudrait déjà qu'il sache de quoi on l'accuse. Ça nous aurait évité des heures le vingt et un."
        nyra raison "Oui. Et ça ne nous dispense pas d'entendre ce qu'il a à dire."
    $ hideGroup()
    play music audio.music_politics fadein .7 volume .43
    $ vote_phase3_amendment_override = _("Toute personne privée de liberté doit être informée du motif de sa détention et disposer d’un moyen de la contester.")
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
    $ _devoures_j27_ballot = renpy.call_screen("vote_screen")
    $ _devoures_j27_ballot = _devoures_j27_ballot if _devoures_j27_ballot in ("pour","contre","abstention") else "abstention"
    # 7 opérateurs présents, 4 abstentions par absence ; aucune attribution des bulletins à une personne.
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
    "L'écran de mon pupitre s'éteint. Personne ne nous demande de rester. On a encore deux tours de garde à répartir avant d'aller se coucher."
    stop music fadeout 1.1
    $ current_period = "Soir"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("lysa","blase"),("noam","fatigue")], instant=True)
    lysa blase "T'es en avance. Pose ton gobelet ailleurs. Si tu le fais tomber sous la grille, je vais l'entendre rouler pendant deux heures."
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
    $ hideGroup()
    call devoures_day_end(27) from _call_devoures_end_27
    jump devoures_j28

# Durée cible : 5 à 10 minutes, selon lecture et choix.
