default devoures_j24_vote_for = False
default devoures_j24_record = False

label devoures_j24:
    $ current_day = 24
    $ day_id = 24
    $ roadmap_set_current("day_devoures_24")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_daily_01 fadein 1.0 volume 0.45
    $ showGroup([("noam","fatigue"),("kael","fatigue"),("mara","neutre"),("tomas","reflexion")], instant=True)
    "Quelqu'un a remis les balles du baby-foot dans le mauvais bac. Ça fait dix minutes que je les fais rouler dans la rainure, une par une, pour éviter de regarder l'heure du vote."
    mara fatigue "T'as une technique pour récupérer celle qui reste coincée à gauche ? Je me suis fait mal au doigt pour la sortir, l'autre jour. Et c'était Julian qui l'avait coincée, évidemment."
    kael raison "Tu tapes dessous. Pas fort. Sinon elle tombe de l'autre côté, et là t'as plus qu'à la laisser."
    tomas reflexion "Elle en fait partie ou c'est celle de la machine d'à côté ? C'est pas le même diamètre. Je veux pas que tout le monde se tourne vers moi quand ça va bloquer."
    noam neutre "Ça fait trois jours que personne y joue. Je crois qu'on peut casser un truc sans que personne remarque."
    "Mara pose sa paume à plat sous le bac. La balle tombe tout de suite. Elle me regarde comme si j'avais fait exprès de perdre du temps et, franchement, je crois qu'elle a raison."
    kael fatigue "Tu veux faire une partie, Mara ?"
    mara neutre "Non."
    kael reflexion "T'es pas obligée de jouer debout. On peut reprendre le jeu de course."
    mara fatigue "J'ai dit non. J'ai pas envie de jouer."
    noam fatigue "Elle a raison, Kael. On peut juste rester ici un peu."
    kael colere "Je voulais faire un truc. J'ai essayé de dormir, ça marche pas. J'ai essayé de lire, j'en suis à la même page depuis hier. Je vais finir par regarder la manette pendant cinq heures."
    tomas reflexion "Tu lis quoi ?"
    kael fatigue "Un roman. Il y a un mec qui rentre chez lui et qui trouve un chien dans sa cuisine. J'arrive pas à passer le moment où il lui donne à manger."
    mara fatigue "C'est quoi comme roman ?"
    kael neutre "J'en sais rien. J'ai téléchargé plein de trucs avant de venir."
    noam neutre "Moi j'aurais ouvert la porte et laissé le chien choisir."
    mara reflexion "Et si le chien veut rester ?"
    noam fatigue "Je le garde. Juliette serait ravie."
    kael neutre "Et s'il est déjà à quelqu'un ?"
    noam raison "Bah je cherche à qui il est."
    tomas reflexion "Il peut avoir une puce."
    mara agace "Il peut aussi avoir un collier avec son nom dessus ! Pourquoi tu veux déjà lui faire passer un examen ?"
    tomas neutre "C'est une possibilité."
    kael fatigue "Le chien a même pas encore de nom, dans mon livre."
    mara fatigue "Ben lis la suite."
    kael neutre "Ouais."
    "Il range sa tablette. Il n'a pas ouvert le livre."
    tomas raison "On vote bien sur le droit à un toit, à l'eau potable et à une alimentation suffisante. C'est confirmé. Ce n'est pas le texte de Nyra sur la distribution au sas. Celui-là n'a jamais été un amendement."
    mara agace "Je sais. J'ai lu. J'aimerais bien qu'au bout d'un moment, on vote sur des mots qui veulent dire la même chose pour celui qui mange et celui qui doit lui donner à manger."
    kael fatigue "C'est quoi, ton idée ? Tu laisses le toit et tu reviens demain pour l'eau ?"
    mara raison "Mon idée, c'est que j'ai pas envie de me lever de table ce soir et de me dire que le fait d'avoir signé le machin me dispense d'aller frapper à la porte de quelqu'un."
    tomas fatigue "Moi non plus. Mais je voudrais voter sur le texte. On va assez vite commencer à décider qui a le droit de venir ici. On peut au moins arrêter de faire passer ça pour un débat sur les gens dehors."
    if devoures_choice == "manger":
        kael reflexion "Je vais pas te demander de raconter hier, Noam. Mais si t'as besoin de sortir pendant le débat, dis-le-moi avant. J'ai pas envie de m'asseoir à côté de toi pour que tu voies que tout le monde te surveille."
        noam culpabilite "Tu me surveilles pas ?"
        kael fatigue "Si. Un peu. Je m'en rends compte. Je vais essayer d'arrêter."
    else:
        kael reflexion "On laisse une place à Elen ? J'ai croisé Julian. Il m'a dit que c'était à elle de choisir, et dans la même phrase que sa présence était inopportune."
        noam fatigue "Ouais. Qu'elle soit là ou pas, on évite de s'asseoir dessus juste pour montrer qu'elle n'a plus de chaise."
    "Mara remet la balle dans le bon bac. Une seconde après, elle la ressort et la garde dans sa paume."
    mara neutre "Elle faisait du bruit."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a not in ("iris", "elen")])
    play music audio.music_politics fadein 0.9 volume 0.65
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_24_intro
    "J'essaie de me rappeler la dernière fois où on est entrés ici sans se demander qui allait s'asseoir à côté de qui."
    $ trial_session_group([("mara","fatigue"),("elias","fatigue"),("tomas","raison"),("julian","neutre"),("nyra","raison"),("ryn","agace"),("sael","neutre"),("lysa","neutre"),("kael","fatigue"),("noam","fatigue")], instant=True)
    "Devant la place d'Iris, quelqu'un a repoussé le siège sous la table. Celui d'Elen est sorti. Je suis presque sûr qu'il l'était déjà quand on est arrivés."
    nyra raison "Je lis la proposition. « Toute personne doit pouvoir disposer d'un toit où dormir, d'eau potable et d'une alimentation suffisante. » Laissez-moi finir avant de me demander ce que signifie « suffisante ». Je n'ai pas la définition."
    julian determine "Permets-moi de relever que, dehors, des gens poursuivent leur journée en pensant encore que nous sommes douze à devoir parler en leur nom. Nous ne leur devons pas de leur raconter ce qui se passe ici à la première occasion. Nous leur devons en revanche de voter sur ce texte comme s'ils étaient à cette table."
    ryn colere "J'en ai déjà vu, des gens qui comptaient sur une phrase écrite dans un bureau. Au bout d'un moment, ils savent même plus qui appeler. C'est ce qu'on fait là ? On signe et après on rentre chacun dans sa chambre ?"
    sael raison "Le toit et l'eau comptent aussi, Ryn. Je te le dis parce qu'à Limen, tout le monde a pas la même idée de ce qui manque le plus. Je voterai pour. Même si j'aimerais bien un engagement un peu plus précis que ça."
    ryn fatigue "Je sais. J'avais pas besoin que tu me récites la partie sur Limen. On peut y avoir habité tous les deux sans être d'accord sur ce que ça change maintenant."
    tomas raison "Si l'application permet à Kami de déplacer quelqu'un pour lui fournir un toit, on a intérêt à poser la question. Ça ne veut pas dire que je refuse le principe. La dernière fois qu'on a laissé un mot ouvert, on a dû lui demander après ce qu'elle en faisait."
    mara raison "C'est intéressant, Tomas. On a onze personnes ici qui rêveraient qu'on les déplace dans un endroit avec de quoi manger. Et toi, t'es en train de chercher une raison de ne pas leur donner ce droit."
    tomas raison "Je ne cherche pas une raison de ne pas le donner ! Je veux savoir ce que Kami pourra en faire."
    ryn colere "Qu'elle me déplace où elle veut ! Qu'elle me mette à Limen, à Nexus, dans la putain de navette ! Mais qu'elle me donne à manger !"
    sael raison "Tu sais très bien que tu ne diras pas la même chose quand on te demandera de quitter ton quartier."
    ryn agace "Je te parle de maintenant !"
    sael colere "Et moi je te parle des gens de chez nous, Ryn ! Ils ne seront pas tous dans une station où on les a privés de nourriture !"
    julian determine "Permettez-moi d'attirer votre attention sur la formulation. Elle dit « toute personne ». Ce qui me semble, malgré la générosité de cette assemblée, inclure également ceux qui nous déplaisent."
    lysa blase "Tu regardes quelqu'un en particulier ?"
    julian agace "Je lis le texte."
    elias fatigue "Tu le lis à l'envers."
    julian agace "Je n'ai pas besoin de le lire, je le connais !"
    noam fatigue "On parle vraiment du droit de manger, ou on essaie de décider si Elen devrait manger demain ?"
    ryn colere "Elle a déjà trouvé un moyen de manger."
    $ punch_in()
    sael colere "Arrête."
    ryn colere "Quoi ? On a pas le droit de le dire ?"
    mara raison "On a le droit de le dire, on a aussi le droit de te trouver dégueulasse quand tu le dis comme ça."
    ryn colere "Moi ?! C'est moi que tu trouves dégueulasse ?"
    nyra colere "RYN."
    pause .45
    nyra raison "Tu peux t'exprimer sur le texte. Pas décider qui mérite d'être nourri."
    elias fatigue "J'ai une question. Si on vote pour et que ça passe, est-ce que Kami doit nous ravitailler aujourd'hui ?"
    tomas raison "Les Commandements sont suspendus dans le Conclave."
    elias agace "Je sais. Mais c'est quand même elle qui s'occupe de nous, non ?"
    noam raison "C'est pour ça que ça me rend fou. Elle peut nous annoncer un droit universel pendant qu'on crève de faim ici."
    julian determine "Je suis entièrement disposé à lui poser la question, à condition que vous ne me demandiez pas de le faire devant une caméra éteinte."
    lysa fatigue "Elle va te donner un numéro de dossier."
    julian fatigue "Probablement."
    kael reflexion "On pourrait demander de préciser la façon dont le droit s'applique. Pas aujourd'hui, je veux dire sur Terre. Est-ce qu'un type qui a trois repas par jour peut choisir de pas prendre celui du midi ?"
    mara agace "Évidemment !"
    tomas raison "Ce n'est pas forcément évident. Le texte dit « pouvoir disposer ». Il ne dit pas qu'on est obligé de les prendre."
    kael raison "Bah voilà. Alors pourquoi on fait comme si le texte obligeait quelqu'un à manger ?"
    tomas raison "Parce qu'il manque des précisions sur les moyens de l'appliquer. Je ne dis pas que l'intention est mauvaise. Si Kami choisit d'envoyer tout un district dans un autre, il faut qu'on sache si on lui a donné ce pouvoir."
    sael raison "Si tu refuses aujourd'hui, est-ce que tu vas pouvoir obtenir un texte plus précis demain ?"
    tomas fatigue "Je ne sais pas."
    mara agace "Alors dis-le comme ça, au lieu de nous expliquer que tu sais ce qu'elle pourrait faire."
    tomas colere "Je viens de le dire !"
    call reactions([("sael","inquiet"),("ryn","colere"),("noam","fatigue")]) from _call_devoures24_tomas_tension
    lysa fatigue "On a pas encore voté et j'ai déjà envie de partir."
    noam raison "Moi aussi. Mais je veux savoir ce que Kami va nous répondre."
    call cutin("nyra") from _call_devoures_24_cutin_nyra
    nyra raison "Ne mélangez pas les scrutins. Ici, s'il y a un vote contre, le texte est rejeté. Ce qu'on fera au sas reste une décision qu'on doit pouvoir arrêter et corriger, et qui n'a pas à disparaître dans un bulletin secret."
    julian agace "Je n'ai jamais proposé de faire disparaître quoi que ce soit. Tout le monde peut se présenter à la prochaine distribution. J'avais seulement supposé que le groupe me demanderait de tenir le registre."
    lysa blase "T'as déjà écrit ton nom dessus ?"
    julian blase "Non. J'ai laissé un blanc."
    elias fatigue "Sous « président », avec un trait ?"
    "Ça rit à côté de moi. Pas fort. Le rire s'arrête parce que personne n'a entendu la porte et que maintenant Elen est debout derrière sa chaise."
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("mara","fatigue"),("elias","fatigue"),("elen","triste"),("tomas","raison"),("julian","neutre"),("nyra","raison"),("ryn","agace"),("sael","neutre"),("lysa","neutre"),("kael","fatigue"),("noam","fatigue")], instant=True)
    elen triste "J'ai entendu le début dans le couloir. Je voulais pas que tu répètes, Nyra. Je vais rester pour voter. Après je rentre."
    "Elle n'avance pas sa chaise avant que Sael en repousse le pied avec le sien. Le bruit est plus fort que nos voix."
    elen triste "Est-ce que ça compte si quelqu'un ne veut plus manger avec les autres ?"
    sael raison "Oui. Le texte ne parle pas de l'endroit où tu manges."
    ryn agace "On peut parler du texte sans parler d'elle, cinq minutes ?"
    elen triste "J'essayais de parler du texte."
    julian fatigue "Je voudrais poser une question à Kami, s'il est possible de lui adresser autre chose qu'un bulletin."
    nyra raison "On lui transmettra la question. Je n'ai pas de réponse à te donner."
    julian agace "Mais nous sommes réunis pour débattre ! Il est tout de même absurde de devoir lui écrire alors qu'elle nous écoute !"
    noam fatigue "Elle nous a écoutés le dix-huit."
    julian fatigue "Oui. Je sais."
    mara raison "J'aimerais que quelqu'un me dise combien on est censés voter. Est-ce qu'elle compte encore Iris ?"
    tomas raison "Onze. Sa place ne doit pas produire un bulletin."
    elen triste "D'accord."
    "Je m'attends à ce que quelqu'un ajoute quelque chose. Personne ne le fait."
    nyra raison "On va passer au vote. Il reste du temps pour vous décider."
    ryn agace "Moi, c'est fait."
    kael fatigue "Ne nous le dis pas."
    ryn colere "J'ai rien dit !"
    lysa blase "Tu viens de réussir à gueuler sur quelqu'un en annonçant que t'avais rien dit."
    nyra raison "On vote. Maintenant."
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ vote_phase3_amendment_override = _("Toute personne doit pouvoir disposer d'un toit où dormir, d'eau potable et d'une alimentation suffisante.")
    $ renpy.block_rollback()
    $ trial_end()
    $ renpy.call_screen("vote_screen", allowed_choices=("pour", "abstention", "contre"))
    $ devoures_j24_vote_for = (vote_phase3_player_choice == "pour")
    $ vote_phase3_counts = {"pour": 0, "abstention": 0, "contre": 0}
    $ vote_phase3_current_name = ""
    $ vote_phase3_current_vote = None
    $ vote_phase3_pending_votes = [("Mara","pour"),("Elias","abstention"),("Elen","pour"),("Tomas","contre"),("Julian","pour"),("Nyra","pour"),("Ryn","pour"),("Sael","pour"),("Lysa","abstention"),("Kael","pour"),("Noam",vote_phase3_player_choice or "abstention")]
    $ _devoures_ballots = [value for name, value in vote_phase3_pending_votes]
    $ renpy.random.shuffle(_devoures_ballots)
    $ vote_phase3_results = [("Bulletin %02d" % (i + 1), value) for i, value in enumerate(_devoures_ballots)]
    $ vote_phase3_pending_votes = list(vote_phase3_results)
    $ vote_phase3_tally_index = 0
    $ vote_phase3_tally_done = False
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ vote_phase3_amendment_override = None
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Vous avez beaucoup parlé de nourriture, aujourd'hui. Je suis ravie de constater que ce sujet vous intéresse toujours autant."
    kami "La proposition n'est pas adoptée. Ce résultat ne modifie pas le calendrier de livraison qui vous a été communiqué."
    kami "Je vous rappelle que le Conclave possède un régime d'exception. Vos belles dispositions universelles ne changent rien à ce régime. Vous le saviez, n'est-ce pas ?"
    pause .45
    kami "Ah, j'allais oublier. Onze participants. Le décompte est correct."
    hide screen kami_broadcast_ui
    stop music fadeout 0.6
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("mara","fatigue"),("elias","fatigue"),("elen","triste"),("tomas","raison"),("julian","neutre"),("nyra","raison"),("ryn","agace"),("sael","neutre"),("lysa","neutre"),("kael","fatigue"),("noam","fatigue")], instant=True)
    call reactions([("ryn","colere"),("tomas","fatigue"),("elen","triste")]) from _call_devoures_24_reactions
    ryn colere "Putain. J'ai même pas envie de demander."
    "Ryn se lève brusquement."
    $ close_up("tomas")
    pause 0.55
    tomas fatigue "Je vais pas t'attendre dans le couloir pour te dire que c'était moi. C'était moi. Je suis d'accord avec la moitié de ce que vous avez dit, et je vais encore y penser en me couchant. Je voulais que vous l'appreniez de moi si vous deviez l'apprendre."
    ryn colere "C'est TOI ?!"
    tomas fatigue "Oui."
    ryn colere "Tu nous as entendus parler de tout ça et t'as voté contre ?"
    tomas raison "Je vous ai entendus. Je ne suis pas convaincu que ce texte soit applicable comme vous le pensez."
    mara colere "Mais on ne te demande pas d'être convaincu par Kami ! On te demande d'être convaincu qu'un être humain doit pouvoir manger !"
    tomas colere "Et je le suis !"
    call cutin("tomas") from _call_devoures24_tomas_vote
    tomas colere "Je ne suis pas en train de vous dire qu'Iris aurait dû mourir !"
    pause .8
    "Je relève la tête. Elen regarde Tomas."
    elen triste "Personne n'a dit ça."
    tomas fatigue "Non. Pardon."
    sael raison "Je suis en désaccord avec toi, Tomas. Profondément. Mais je ne vais pas te demander de changer ton bulletin maintenant."
    ryn colere "Moi, j'aimerais qu'il me regarde quand il dit ça."
    tomas raison "Je te regarde."
    ryn agace "...Putain."
    julian fatigue "Je crois que nous avons très largement épuisé ce que nous étions capables de nous dire."
    nyra raison "Le scrutin est clos. Personne ne va empêcher Tomas de partir."
    kael fatigue "Et personne va lui demander de signer un autre truc en sortant, j'espère."
    noam fatigue "Non."
    if devoures_j24_vote_for:
        noam fatigue "J'ai voté pour. Je pense encore que c'était la bonne chose à faire. Mais j'ai pas l'intention de te demander la permission d'être en désaccord avec toi."
        tomas raison "Ne me la demande pas. Je peux recevoir un verre de flotte de toi sans qu'on ait le même avis. En tout cas je l'espère."
    else:
        noam hesitation "Je voulais entendre autre chose de Kami aussi. On lui pose une question sur les gens, elle nous répond sur l'heure à laquelle on va recevoir des cartons."
        tomas fatigue "Ouais. On n'a pas tous voté pareil et elle a réussi à ne répondre à aucun de nous."
    ryn fatigue "Ton chargeur est à gauche du baby-foot. Je comptais te le ramener, mais tu iras le chercher tout seul."
    tomas inquiet "Ryn..."
    ryn agace "Non. J'ai plus envie de te parler."
    "Tomas ne répond pas."
    "Elen reste le temps de remettre sa chaise en place. Elle regarde celle d'Iris, puis ressort sans rien toucher."
    $ trial_end()
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 0.8 volume 0.48
    $ showGroup([("nyra","raison"),("julian","neutre"),("elias","fatigue"),("mara","fatigue"),("noam","reflexion")], instant=True)
    nyra raison "Il n'y a rien à distribuer ce soir. J'ai besoin de deux personnes pour préparer une liste de ce qu'on viendra chercher au sas le 28. Une personne lit les quantités. L'autre les écrit. Aucun changement de chiffre sans que les deux le voient."
    julian determine "Pour que ce soit utile, il faudra savoir qui se présente. Sinon tu annonces onze portions et il y a quelqu'un qui en prend deux. Je me propose pour vérifier les présences, mais je ne veux pas courir après des gens dans le dortoir."
    mara raison "Tu peux noter qu'une portion a été retirée. Ne note pas la raison pour laquelle la personne n'est pas venue. Tu vas demander quoi à Elen, si elle reste dans sa chambre ?"
    elias fatigue "Elle avait pas besoin qu'on la force à sortir pour venir au vote. Il a fallu qu'on arrête de parler comme si elle était pas en train de nous entendre."
    julian determine "Je propose un ordre alphabétique. Ça évite qu'on accuse quelqu'un d'avoir placé ses amis en tête."
    mara raison "Et si j'arrive après tout le monde ?"
    julian neutre "Nous avons onze personnes, il suffit de laisser la portion de la personne absente."
    elias fatigue "C'est ce qu'on avait fait le seize."
    mara fatigue "Ouais. Ça avait pas duré longtemps."
    nyra raison "Le vingt-huit on compte les caisses avant la distribution. Ce sera le rôle de deux personnes, pas d'une seule."
    julian reflexion "Il faut aussi savoir qui peut prendre un tour de garde. Si quelqu'un s'écroule devant le sas, nous ne lui rendrons pas service en prétendant que tout le monde est en état de participer."
    noam reflexion "Demande-leur. T'as pas besoin de savoir pourquoi quelqu'un dit non."
    julian agace "Et si chacun dit non ?"
    mara raison "Alors tu fais ton tour tout seul."
    elias neutre "Je peux compter les caisses. Je peux pas promettre que je tiendrai debout toute une nuit."
    nyra raison "Très bien. Note ça. Pas d'autre information."
    julian reflexion "Je pensais préparer une colonne pour les absences. Ce n'est pas une accusation, c'est simplement pour avoir un aperçu."
    mara agace "Il y a encore un type qui va me demander de me justifier parce que je suis absente, je lui arrache sa feuille."
    noam fatigue "On va commencer par compter les caisses. Après on verra combien de feuilles il nous faut."
    nyra raison "D'accord."
    menu:
        "Laisser une copie consultable à la cafétéria.":
            $ devoures_j24_record = True
            noam raison "On affiche le nombre de cartons et de portions. Pas de noms. Si ça change, je veux pas que quelqu'un soit obligé de venir frapper chez toi pour savoir pourquoi."
            nyra raison "D'accord. J'affiche aussi l'heure à laquelle on a écrit chaque chiffre."
        "Demander aux deux volontaires de garder le registre ensemble.":
            noam reflexion "Gardez le registre à deux. On le montrera à qui en fait la demande, mais je veux pas coller un autre papier sur un mur pour qu'à trois heures du matin quelqu'un le déchire."
            nyra raison "On le laisse dans un endroit où n'importe qui peut venir le lire. Demander à le lire, ça ne peut pas suffire à mettre quelqu'un sur une liste."
    julian fatigue "J'ai deux stylos chez moi. Vous voulez que j'aille les chercher, ou c'est une offre qui vous rend méfiants aussi ?"
    mara neutre "Un stylo suffit. Garde l'autre pour la prochaine fois que tu voudras écrire ton prénom sur quelque chose."
    "Il lui en tend un. C'est le beau, celui dont il se sert pendant les débats. Mara appuie un peu trop dessus au premier trait et le lui rend aussitôt."
    julian fatigue "Je ne souhaite pas me retrouver seul avec ce registre. Si quelque chose ne correspond pas, tout le monde viendra me voir."
    mara raison "Alors laisse-le à un endroit où on peut le lire."
    elias fatigue "Et ne mets pas mon nom en bas comme si je l'avais vérifié quand je suis pas là."
    julian agace "Je n'ai jamais..."
    nyra raison "Julian, il te le demande simplement."
    julian fatigue "D'accord. J'ai compris."
    noam reflexion "On a une liste. Maintenant, il faut qu'il y ait quelque chose à mettre dedans."
    mara fatigue "Ouais. Ça serait pas mal."
    $ hideGroup()
    stop music fadeout 0.6
    call devoures_day_end(24) from _call_devoures_end_24
    jump devoures_j25
    # Durée estimée : 7 à 9 minutes.
