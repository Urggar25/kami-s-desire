# J18 — Une journée sans bulletin. La pénurie devient un problème de confiance.
# Les deux choix de la journée modifient surtout les relations : le boycott demeure collectif.
default devoures_j18_position = "indecis"
default devoures_j18_provisions_choice = "aucun"
default devoures_j18_iris_help = False

label devoures_j18:
    $ current_day = 18
    $ day_id = 18
    $ roadmap_set_current("day_devoures_18")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_j18_position = "indecis"
    $ devoures_j18_provisions_choice = "aucun"
    $ devoures_j18_iris_help = False
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen with fade
    if devoures_provisions > 0:
        "J'ouvre le tiroir. Il reste [devoures_provisions] portion(s). Je passe un doigt sur le plastique, j'en glisse un ou deux dans ma poche et je referme. J'ai faim, mais je suis déjà en train de penser aux gens qui vont me demander ce que j'en ai fait."
    elif devoures_requisition_choice == "total":
        "J'ouvre le tiroir par habitude. J'ai tout donné hier, je le sais. Pourtant je laisse la main dedans comme si un sachet allait réapparaître."
    else:
        "Je tire le tiroir, regarde le fond et le referme. La deuxième fois, ça ne m'étonne même plus qu'il soit vide."
    "Je me lave les dents avant de partir. Le goût du dentifrice me donne l'impression d'avoir mangé quelque chose, ce qui est une raison assez triste de s'attarder au lavabo."
    "Hier soir, Kael est resté assis près de mon bureau après m'avoir annoncé que les vidéos de ma chambre avaient été supprimées."
    "J'ai encore sa question dans la tête : comment être sûr qu'un souvenir s'est vraiment passé comme on se le rappelle ? J'ai attendu qu'il m'en dise plus. On en est restés là, et je n'ai toujours pas compris ce qu'il voulait me demander."
    "J'ouvre la conversation avec lui. J'écris « Et pour hier ? » avant d'effacer. Il faudrait peut-être que je sache moi-même ce que j'attends comme réponse."
    noam fatigue "Bon. J'irai lui parler plus tard."
    "Je bois un verre d'eau. Mon estomac proteste et je laisse le deuxième verre de côté."
    $ current_scene_active = "_DEV18_CAFE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures_j18_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures_j18_walk_cafe
    $ current_scene_active = None
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 if_changed
    $ showGroup([("julian", "reflexion", .14), ("elen", "neutre", .31), ("mara", "neutre", .47), ("nyra", "raison", .63), ("noam", "fatigue", .81)], instant=True)
    if devoures_public_stock > 0:
        nyra raison "Noam, t'as la clé ? Elen et moi, on voudrait terminer ce qui reste avant que les autres arrivent."
        "J'ouvre le bac devant elles. Elen inscrit les [devoures_public_stock] dernières portions dans son carnet, puis coupe ce qu'elle peut pour ceux qui ne sont pas encore descendus."
        elen inquiet "Je pensais que les morceaux seraient plus gros. Ça va faire un peu ridicule dans les assiettes."
        mara neutre "Mets-les dans des soucoupes. Ça changera pas la quantité, mais au moins on pourra poser ça quelque part."
        nyra raison "Tu notes le nombre sorti, pas le nombre de morceaux. Sinon Ryn va vouloir qu'on les compte un par un."
        elen neutre "J'ai compris. Enfin, je crois. Les miettes, je les mets où ?"
        mara sourire "Sur l'assiette de Julian. Il aime quand on lui présente les choses."
        julian agace "Je suis à deux mètres. Je vous entends parfaitement."
        $ devoures_public_stock = 0
        "Je referme le bac. La clé accroche un peu, puis le cadenas claque. Il n'y a plus rien derrière la vitre."
    else:
        "Le cadenas est toujours en place. Elen a laissé le carnet ouvert à la dernière ligne. Il n'y a qu'un zéro, avec un trait qui a traversé le papier."
        elen neutre "Je l'ai réécrit parce que le premier avait l'air d'un six. Je veux pas qu'on croie qu'il y a encore six portions."
        nyra fatigue "Tu as bien fait. Mais maintenant, laisse-le. Tu vas finir par trouer la table."
    julian determine "Mes chers amis, j'ai enfin trouvé notre problème."
    mara neutre "On a faim ?"
    julian agace "Non. Enfin si, évidemment, mais ce n'est pas le problème dont je parle. Nous ne savons absolument pas protester."
    noam reflexion "T'as raté la matinée d'hier ?"
    julian reflexion "On se plaint chacun de notre côté, on reçoit chacun la même réponse automatique et on recommence. Je propose qu'on se montre ensemble."
    elen reflexion "On avait une banderole dans la salle de repos. Avec les règles du baby-foot."
    mara sourire "« Ne pas faire tourner les barres. » Ça va la bouleverser."
    elen inquiet "Non, on pourrait écrire derrière ! Elle est grande, je crois."
    julian reflexion "L'idée n'est pas mauvaise. Je n'aurais pas choisi cette banderole, mais l'idée n'est pas mauvaise."
    nyra fatigue "Vous pouvez récupérer ce que vous voulez dans la salle de repos. J'ai des messages à envoyer avant midi."
    julian determine "Nyra, justement, je voudrais que tu sois là. Si elle voit que nous sommes tous présents..."
    nyra raison "Elle voit parfaitement combien on est. Tu as besoin de moi pour le message ou pour remplir l'arrière-plan ?"
    julian agace "Il est possible que les deux soient utiles."
    mara blase "Ah. Donc tu veux des figurants."
    julian agace "Je ne demande à personne de jouer la comédie."
    mara raison "Tu viens de me dire où me mettre. C'est déjà de la mise en scène."
    elen neutre "Moi, je veux bien aider. J'ai jamais fait de manifestation, je sais pas ce qu'il faut faire."
    julian reflexion "Tu n'as pas à faire grand-chose. Tu restes derrière moi, tu regardes la caméra et..."
    elen inquiet "On regarde tous la même ? Celle du frigo ? Parce qu'il y en a une vers la porte aussi."
    noam neutre "Il va finir par organiser une répétition générale."
    julian determine "Si ça évite qu'un de vous se mette à plaisanter au moment où je demande une livraison, pourquoi pas ?"
    mara agace "T'as besoin d'une livraison, pas d'un premier rôle."
    julian reflexion "Je peux avoir besoin des deux. Mais l'une est nettement plus urgente que l'autre."
    "Il essaie de déplacer une chaise devant le frigo. Elle grince si fort qu'Elen relève la tête de son carnet."
    elen surpris "Attends, c'est celle qui a le pied qui bouge. Mets-la pas là, tu vas basculer."
    julian agace "J'aurais préféré qu'on me le dise avant que je m'assoie."
    mara neutre "Tu peux faire ton discours debout. C'est moins risqué pour tout le monde."
    julian colere "Je vais finir par en faire un uniquement sur vos mauvaises manières."
    noam sourire "On prendra des notes."
    "Julian regarde le voyant de la caméra, puis retire finalement la chaise du passage."
    elen reflexion "Tu voudrais qu'on dise un truc chacun ? Moi j'avais pensé montrer la cafetière vide."
    julian reflexion "Tu peux la tenir, si tu veux. Mais ne la lève pas au-dessus de ta tête, on va croire que je t'ai demandé d'attaquer la caméra."
    elen surpris "Ah non ! Je vais pas faire ça."
    mara rire "Ça aurait au moins eu le mérite d'être clair."
    nyra raison "Si vous annoncez des chiffres, utilisez ceux du carnet. Le stockage était vide le seize. Il restait quelques portions partagées ici, et aujourd'hui elles sont épuisées. Pas question de dire que personne n'a rien mangé depuis le quatorze."
    julian agace "C'est la troisième fois que tu me le répètes."
    nyra raison "Et ce sera la quatrième si tu oublies. Je suis fatiguée, Julian. Je voudrais au moins qu'elle ne puisse pas rejeter notre demande à cause d'un chiffre faux."
    julian fatigue "D'accord. Je vais reprendre le texte."
    "Il passe plusieurs lignes sur sa tablette. Elen se penche pour lire, puis recule immédiatement quand il change de page."
    elen inquiet "Je vais pas te déranger. Tu veux que je garde la cafetière, alors ?"
    julian neutre "Fais comme tu préfères."
    elen reflexion "C'est pas une réponse."
    noam neutre "Tu vois, Julian, tu sais maintenant ce que ça fait."
    "Elen laisse la cafetière sur la table. Mara prend une tasse vide et la retourne, surtout pour voir si quelque chose est resté collé au fond."
    mara fatigue "Franchement, si on pouvait avoir le temps de penser à autre chose qu'à nos prochaines assiettes..."
    nyra fatigue "C'est la seule chose que j'essaie de faire depuis deux jours."
    mara agace "Je te reproche rien. Je dis juste que je me surprends à regarder les mains de ceux qui entrent ici."
    noam reflexion "Moi aussi. Ce matin, j'ai ouvert mon tiroir deux fois."
    elen neutre "J'ai passé une heure à chercher un paquet de biscuits que j'avais déjà donné hier."
    mara raison "Alors au moins, on est plusieurs à faire n'importe quoi."
    if devoures_provisions > 0:
        elen inquiet "Au fait, Noam... Avec le sac que tu avais, tu sais s'il te reste quelque chose ? C'est pour le carnet. Je veux pas te demander de me le montrer."
        "Elle garde son crayon au-dessus de la page, sans insister. Mara attend qu'elle le repose."
        menu:
            "Dire à Elen qu'il reste des provisions dans ma chambre.":
                $ devoures_j18_provisions_choice = "avoue"
                noam hesitation "Oui. Il reste [devoures_provisions] portion(s). Je les ai pas apportées. J'avais pas envie de me retrouver avec tout le monde devant ma porte."
                elen neutre "Ah, d'accord. Je note pas ton nom alors. Je voulais surtout éviter de recompter ce qui est déjà parti."
                nyra raison "C'est personnel. Je l'avais dit hier : on va pas entrer dans les chambres pour vérifier."
                mara reflexion "Je comprends pourquoi tu les gardes. Ça veut pas dire que ça me fait plaisir de savoir qu'il en reste chez quelqu'un."
                noam fatigue "Je sais."
                elen inquiet "Pardon, j'aurais peut-être pas dû demander devant tout le monde."
                mara raison "Non, t'as posé une question. C'est ce qu'on fait de la réponse qui compte."
            "Éviter de répondre sur mes réserves.":
                $ devoures_j18_provisions_choice = "esquive"
                noam hesitation "J'ai pas recompté. Je regarderai en rentrant, d'accord ?"
                elen neutre "Oui, pas de souci. Je mets rien dans le carnet."
                mara reflexion "Tu sais, ça fait déjà plusieurs fois qu'on se demande qui a gardé quoi."
                noam agace "Et je vois pas comment ma réponse arrangerait ça."
                nyra raison "On ne va pas recommencer les inspections. Elen a demandé, Noam a répondu. On en reste là."
                "Elen referme le carnet et passe à autre chose. Je garde pourtant la main sur ma poche."
            "Donner une portion à répartir, si petite soit-elle.":
                $ devoures_j18_provisions_choice = "partage"
                $ devoures_provisions -= 1
                "Je sors le sachet que j'avais glissé dans ma poche. Il a pris la forme de mon téléphone."
                noam raison "Tiens, coupe ça avec ce qui reste. Pour les gens qui n'ont rien eu ce matin."
                elen surpris "Ah ! Je vais chercher une petite assiette. Ça sera pas très égal, mais je peux essayer."
                mara raison "Tu fais ce que tu peux. Personne s'attend à douze portions entières."
                nyra raison "Mets-le à part du stock fermé. Et note que c'est distribué maintenant, qu'on ne revienne pas le réclamer demain."
                julian reflexion "Tu pourrais presque nous éviter un discours avec ce geste."
                noam agace "Justement, fais quand même le tien. Je veux pas servir d'exemple dans une déclaration."
    else:
        elen neutre "Je pensais demander à chacun s'il reste quelque chose dans sa chambre. Mais on l'a déjà fait hier. Ça sert peut-être à rien de recommencer."
        noam fatigue "Pour moi, c'est sûr. Il me reste plus rien."
        elen inquiet "D'accord. Je vais pas te faire répéter ça encore demain."
    julian determine "Bon. Est-ce que, maintenant, quelqu'un m'autorise à prononcer mon discours ?"
    mara sourire "On te retient depuis une heure, c'est vrai."
    julian agace "J'ai fait un effort considérable pour ne pas te répondre."
    nyra raison "Vas-y. Mais ne me demande pas de me tenir derrière toi. Je veux pouvoir lire mes messages."
    "Julian se place devant la caméra. Elen reste debout derrière lui, sans cafetière. Mara finit par prendre place à la table ; elle ne quitte pourtant pas Julian des yeux."
    stop music fadeout 1.2
    $ close_up("julian", t=.18)
    julian neutre "Kami. C'est Julian. Je ne t'appelle pas pour déposer une réclamation de plus. Tu nous as fait venir ici, tu as fixé la date des livraisons et tu contrôles tous les moyens de quitter cette station."
    julian reflexion "Le quatorze, tes systèmes ont confirmé une réception. Le seize, les étagères étaient vides. Aujourd'hui, on a terminé ce que les gens avaient apporté eux-mêmes. La prochaine livraison est annoncée pour le vingt et un. Je voudrais simplement savoir comment tu comptes faire tenir douze personnes jusque-là."
    julian colere "Tu peux nous donner une explication, un calcul, même une mauvaise nouvelle. Mais il faut que tu nous répondes autrement qu'en nous disant que notre demande est enregistrée."
    $ release_cam(t=.16)
    "Il regarde le voyant. On attend avec lui. Elen a commencé à tordre le bord de son carnet entre deux doigts."
    pause .6
    julian reflexion "Kami ?"
    mara raison "Elle t'a entendu. Elle nous entend quand on parle d'autre chose."
    julian agace "Je sais. J'aurais aimé qu'elle me le confirme."
    elen inquiet "Peut-être qu'elle a pas encore fini de calculer ? Ça doit faire beaucoup de choses à vérifier."
    nyra fatigue "On n'a pas reçu de nouveau message. Et aucun horaire de livraison n'a changé."
    call cutin("julian") from _call_devoures_j18_julian_camera
    julian colere "Kami, si tu comptes attendre qu'on ne soit plus capables de demander, dis-le au moins maintenant. Ça nous évitera de te poser la question tous les matins."
    call reactions([("elen", "inquiet"), ("nyra", "reflexion"), ("mara", "neutre")]) from _call_devoures_j18_camera
    "Pas un mot. Julian repose lentement sa tablette. Cette fois, il ne cherche plus la caméra du regard."
    julian fatigue "Bon. Si vous voulez oublier les cinq dernières minutes, je ne vous en voudrai pas."
    mara neutre "On t'a écouté. C'est elle qui ne l'a pas fait."
    julian reflexion "Elle a écouté. C'est justement ce qui m'énerve."
    noam reflexion "Tu pensais vraiment qu'elle allait parler avec nous ?"
    julian fatigue "Je pensais qu'elle réagirait au moins à la dernière phrase. C'est vexant d'avoir peur de se ridiculiser pour découvrir qu'on a juste parlé à un mur."
    nyra raison "Tu lui as demandé quelque chose de précis. Laisse-moi terminer les demandes écrites. Pour le reste, on verra cet après-midi."
    "Julian regarde l'heure sur sa tablette. Il la tourne pour que nous la voyions aussi."
    julian neutre "À quatorze heures, elle nous demandera nos bulletins. Là, elle trouvera le moyen de nous parler."
    mara reflexion "Tu veux qu'on fasse quoi ? Qu'on reste tous à la cafétéria ?"
    julian determine "Non. Je veux qu'on y aille. Qu'on écoute. Et qu'on ne lui donne aucun bulletin."
    elen inquiet "Mais on connaît pas encore le texte, si ?"
    julian reflexion "Alors on en parlera avant. Je ne veux pas décider à votre place, Elen."
    mara agace "C'est bien la première fois que tu le précises."
    nyra raison "C'est une proposition, pas une consigne. Si quelqu'un veut voter, il vote. On en parlera au Conclave."
    noam fatigue "Je veux bien qu'on en parle. Mais cette fois, j'aimerais qu'on sache exactement ce qu'on espère obtenir."
    "Personne ne répond tout de suite. Julian remet enfin sa chaise sous la table."
    $ hideGroup()
    $ current_period = "Après-midi"
    $ current_scene_active = "_DEV18_CONCLAVE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_devoures_j18_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_devoures_j18_walk_conclave
    $ current_scene_active = None
    call PLAY_DOOR_OPEN(renpy.displayable("bg_conclave")) from _call_devoures_j18_open_conclave
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    play music audio.music_politics fadein .8 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_j18_trial
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Presque toutes les places sont occupées. Devant celle d'Iris, le terminal est allumé. Je me surprends à regarder sa chaise avant de chercher où m'asseoir."
    sael raison "Vous pouvez éviter de vous mettre déjà en colère ? On n'a même pas commencé."
    ryn agace "Je suis assis, Sael. J'ai pas ouvert la bouche."
    lysa blase "Tu viens de l'ouvrir."
    ryn fatigue "Très bien. Je recommence. Je vais me taire."
    julian reflexion "Ce serait une excellente répétition pour ce que j'ai proposé ce matin."
    tomas raison "Justement, il faudrait qu'on parle de cette proposition. Je voudrais voir le texte de l'amendement avant que tout le monde décide de ne pas voter."
    mara agace "On en a discuté ce matin. Tu étais pas là, mais on en a discuté."
    tomas fatigue "Et c'est ça, le problème. Vous avez commencé à discuter de la façon dont je devrais utiliser mon bulletin avant même que j'arrive."
    julian agace "Je n'ai jamais dit que les autres n'avaient pas le droit de voter."
    tomas raison "Tu as demandé que nous soyons tous là et que personne ne dépose de bulletin. Ça ressemble quand même à une consigne."
    julian reflexion "À une consigne ? Non, à une protestation collective. Les mots sont importants."
    mara agace "Vous allez pas vous disputer sur le mot « consigne ». C'est lui qui a proposé l'idée, pas un ordre militaire."
    kael raison "Sauf que quand on arrive ici et que tout le monde parle comme si c'était décidé, on a plus l'impression de choisir."
    ryn colere "Mais choisissez, alors ! Personne vous attache les mains !"
    elias reflexion "On est bien tous d'accord qu'il n'y a pas de risque si on ne vote pas ? J'ai regardé les règles et je trouve juste ce qui se passe quand un amendement n'est pas adopté."
    tomas raison "Justement. Une proposition qui concerne des gens sur Terre peut être rejetée parce qu'on a choisi de ne pas participer. Eux ne nous ont pas demandé de faire grève."
    ryn colere "Les gens que je représente, ils savent ce que c'est de manquer de nourriture. Je suis certain qu'ils préféreraient qu'on arrête de faire semblant que tout va bien."
    tomas agace "Et moi, je suis certain que tu ne peux pas parler pour chacun d'eux comme si tu les avais tous interrogés ce matin."
    ryn agace "Tu veux que je leur demande ? Donne-moi un moyen de les appeler. Parce que je te rappelle qu'on ne peut même pas sortir chercher du pain."
    sael raison "C'est pas la même question, Ryn. On ne dit pas que tu n'as pas le droit d'être en colère."
    ryn colere "Ça tombe bien, j'avais pas besoin de votre permission."
    sael colere "Je suis pas ta surveillante ! Je te demande juste de nous écouter une minute."
    "Ryn recule sa chaise de quelques centimètres. Il s'apprête à répondre, mais Tomas a déjà repris."
    tomas raison "Il y a quelque chose qui me gêne. Si on boycotte aujourd'hui, et si Kami nous ignore, qu'est-ce qu'on fait dans trois jours ? On boycotte encore ? Et le vote suivant ?"
    julian reflexion "Je ne sais pas. Ça dépendra de sa réaction."
    tomas fatigue "Donc on demande aux citoyens de se passer de notre voix, alors qu'on n'a même pas réfléchi à ce qui se passera après."
    mara raison "On peut essayer une fois. Ça n'oblige pas à recommencer."
    elen inquiet "Mais le texte, c'est peut-être quelque chose qu'on voulait tous voter, non ?"
    elias fatigue "Je connais même pas son sujet. J'espérais que l'un de vous l'aurait ouvert."
    nyra raison "Il sera présenté à quatorze heures. On ne connaît pas les détails maintenant. C'est pour ça que Tomas a raison de demander qu'on attende avant de faire des promesses."
    mara colere "Nyra, on a passé toute la matinée à attendre une réponse !"
    nyra raison "Oui. Et je n'en ai pas reçu. Je suis toujours favorable à ce qu'on ne vote pas aujourd'hui. Mais tu peux être d'accord avec moi sans me donner le droit de décider pour les autres."
    mara agace "Je te donne aucun droit, j'essaie juste qu'on fasse quelque chose ensemble."
    lysa raison "On peut être ensemble et ne pas appuyer sur les mêmes boutons. C'est ce qu'on fait depuis quinze jours."
    julian agace "Je voudrais quand même que ça se voie. Sinon, notre message sera noyé dans les abstentions ordinaires."
    tomas reflexion "Ne pas participer n'est pas une abstention. L'abstention est enregistrée comme un choix. Le boycott, c'est ne pas déposer de bulletin."
    elias reflexion "Ah. Donc si je veux faire grève, je n'appuie même pas sur « s'abstenir » ?"
    tomas raison "Voilà."
    elias fatigue "J'allais faire exactement l'inverse. Merci de l'avoir précisé."
    elen surpris "Moi aussi ! Je pensais qu'il fallait appuyer sur « s'abstenir tous ensemble »."
    lysa blase "Ce bouton, il n'existe pas, Elen."
    elen neutre "Je sais. Enfin, je le sais maintenant."
    kael raison "C'est aussi pour ça qu'il faudrait laisser les tablettes utilisables. Personne n'a à demander la permission de vérifier ce qu'il fait."
    ryn agace "Tu comptes voter, toi ?"
    kael colere "Je viens de dire que je veux qu'on puisse regarder le texte. Pourquoi tu me demandes tout de suite ce que je vais faire ?"
    ryn colere "Parce que je voudrais savoir si on va vraiment faire ce boycott ou juste en parler jusqu'à ce qu'on ait reçu une livraison."
    mara raison "Il va pas y avoir une livraison parce qu'on parle cinq minutes de plus."
    ryn agace "Merci, Mara. J'avais pas remarqué."
    sael fatigue "Vous êtes épuisants. Personne ne vous demande de vous aimer. Juste de laisser les gens finir leurs phrases."
    julian sourire "J'aurais pu faire cette remarque moi-même, avec beaucoup plus d'élégance."
    lysa blase "Et on aurait mis dix minutes de plus."
    noam reflexion "On est quand même onze à faire le même constat. Kami nous laisse sans réponse et on n'a aucun autre moyen de la joindre."
    nyra raison "J'ai déposé deux demandes supplémentaires depuis ce matin. Elles sont enregistrées, elles aussi."
    elias raison "J'ai regardé l'interface locale. Je n'ai trouvé aucun moyen de joindre directement le service de ravitaillement."
    elen inquiet "Et si elle croyait qu'on a suffisamment de quoi manger parce qu'elle a vu les sachets de Noam ?"
    if devoures_j18_provisions_choice == "avoue":
        noam fatigue "J'en ai encore, Elen, mais ça ne change rien au stockage. Ça ne fait pas douze repas."
        elen inquiet "Non, je sais. Je demandais pas ça contre toi."
        mara raison "On va pas recommencer à compter ses affaires ici."
    elif devoures_j18_provisions_choice == "partage":
        noam raison "J'ai donné ce qui pouvait servir ce matin. Ça n'a rien changé au problème."
        elen neutre "J'ai tout distribué. J'ai essayé d'en donner aux gens qui étaient là le plus tôt."
        nyra raison "Et tu as noté les quantités. On ne peut pas faire davantage avec ça."
    elif devoures_provisions > 0:
        "Je baisse les yeux vers le terminal. J'espère qu'Elen va changer de sujet avant que Ryn me regarde."
        nyra raison "Les provisions personnelles ne sont pas l'objet de notre réunion. On cherche pourquoi la station ne nous approvisionne plus."
    else:
        noam fatigue "Il ne reste rien à distribuer, en tout cas. Même les petits sachets."
        elen fatigue "C'est ce que j'ai écrit ce matin."
    tomas raison "Je suis prêt à protester. Mais j'ai envie de savoir de quelle manière. Si on renonce à examiner un texte, ce n'est pas seulement une contrariété pour Kami."
    ryn colere "Tu peux aussi voter contre. Comme ça tu l'auras examiné, ton texte, et tu l'auras quand même rejeté."
    tomas agace "Tu sais très bien que ce n'est pas la même chose !"
    ryn agace "Je sais que dans les deux cas, on sera encore là demain à attendre."
    mara raison "Pour une fois, il a pas complètement tort."
    sael raison "Il n'a pas complètement raison non plus. Le résultat du vote va s'appliquer en dehors de cette station. C'est pas rien."
    julian reflexion "J'entends l'objection. Mais Kami tient manifestement à ce que nous soyons présents et que nous votions. C'est la seule prestation que nous pouvons réellement refuser."
    noam reflexion "Pourquoi t'es sûr qu'elle y tient ?"
    julian fatigue "Je ne suis pas sûr. J'espérais simplement que, pour une fois, elle aurait besoin de quelque chose que nous pouvons lui retirer."
    "La salle se calme une seconde. Pas parce que quelqu'un a trouvé une réponse, plutôt parce que Julian vient de reconnaître qu'il n'en a pas."
    nyra raison "Je ne voterai pas aujourd'hui. C'est mon choix. Et je ne tolérerai pas qu'un d'entre vous fasse subir un interrogatoire aux autres après le scrutin."
    mara agace "Je te rappelle qu'on n'est pas des enfants."
    nyra colere "Alors comportons-nous comme des adultes. Surtout quand on est en désaccord."
    $ wide_shot(t=.14)
    "Tomas ne quitte pas sa tablette des yeux. Ryn regarde Tomas. Kael regarde Ryn, ce qui ne va probablement rien arranger."
    menu:
        "Soutenir publiquement le boycott.":
            $ devoures_j18_position = "boycott"
            noam determine "Je ne voterai pas non plus. Julian a peut-être l'air ridicule quand il parle à une caméra, mais il a raison sur une chose : si on continue comme si rien ne se passait, on ne saura jamais si on pouvait faire pression sur Kami."
            julian sourire "J'accepte le soutien. Je te remercie également de la comparaison avec un homme ridicule."
            ryn raison "Voilà. Je veux pas que les gens se prennent la tête toute la journée. Je veux qu'on fasse un truc, une fois."
            tomas fatigue "Tu peux le dire, Noam. Mais je voudrais qu'on cesse de sous-entendre que ceux qui hésitent sont indifférents à la pénurie."
            noam agace "C'est pas ce que j'ai dit."
            sael raison "Alors on peut au moins s'entendre sur ça."
            mara raison "Moi aussi je vais le faire. Mais je veux que ce soit clair : après, personne ne revient sur ce qu'on a décidé sans le dire."
            nyra colere "Mara. On ne va pas contrôler le contenu des bulletins. C'est la dernière fois que je le répète."
        "Soutenir le droit de chacun à voter.":
            $ devoures_j18_position = "liberte"
            noam raison "Je pense que je vais suivre le boycott. Mais il faut qu'on laisse les autres libres. Si on commence à vérifier les écrans et à compter ceux qui nous suivent, on n'est plus en train de protester contre Kami."
            tomas neutre "Merci. Je n'ai jamais demandé autre chose."
            ryn agace "On est capables de prendre une décision collective sans que tu nous parles de surveiller les gens."
            noam agace "Tu as demandé trois fois à Kael ce qu'il allait faire. Ça commence un peu à y ressembler."
            kael raison "C'est exactement ce qui m'énerve."
            mara fatigue "D'accord. Personne ne fait le tour des chaises. Mais j'espère quand même qu'on sera assez nombreux pour qu'elle le remarque."
            nyra raison "Voilà. C'est une décision qui appartient à chacun. Pas à celui qui crie le plus fort."
    elen inquiet "Je peux poser une dernière question ? Si j'ai besoin de sortir chercher de l'eau pendant le vote, je vais pas être obligée de justifier pourquoi je me lève ?"
    sael raison "Non, Elen. Tu peux te lever."
    elen fatigue "Merci. Je voulais pas qu'on croie que j'essayais de voter sans qu'on me voie."
    elias reflexion "Je crois que j'ai compris le principe. Mais du coup, personne ne va même appuyer sur « abstention » ?"
    julian fatigue "Personne n'est obligé de faire quoi que ce soit, Elias."
    elias neutre "Bon. C'est la première phrase de la journée que je comprends sans avoir besoin de la relire."
    kael raison "Je suis prêt à participer au boycott. Mais si quelqu'un change d'avis, je ne veux pas entendre Ryn dans le couloir lui demander de se justifier."
    ryn colere "Pourquoi tu prends encore mon nom ?"
    kael colere "Parce que tu viens de faire exactement ça devant tout le monde."
    ryn fatigue "Très bien. Je vous laisse tranquilles. Mais j'espère qu'on ne va pas faire tout ça pour rien."
    tomas fatigue "Moi aussi."
    $ wide_shot(t=.14)
    "Julian regarde le grand écran et range une dernière fois son discours. Il ne le relit pas."
    julian neutre "Je pensais préparer une formule pour lancer notre action, mais je crois que personne n'a envie de m'écouter."
    lysa blase "Tu peux la garder pour quand on aura à nouveau du pain."
    julian reflexion "Je te remercie de ton soutien, Lysa."
    mara raison "La prochaine fois que tu nous demandes un geste collectif, tu peux commencer par nous demander si on a envie de le faire."
    julian fatigue "C'est noté."
    "Il sourit à peine. Pour une fois, il n'ajoute pas de dernière phrase."
    stop music fadeout .5
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    kami professeur "Il est quatorze heures. Le scrutin du dix-huitième jour est ouvert. J'attends vos bulletins." id devoures_j18_59e65d35 (diffusion="conclave")
    kami taquin "Oh ? Vous avez l'air particulièrement sages aujourd'hui. Julian, dois-je m'attendre à un autre discours ?"
    kami professeur "Peu importe. Les terminaux sont à votre disposition. À vous de choisir."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Je retourne mon terminal. Tomas conserve le sien face à lui. Julian croise les mains et cherche un regard approbateur. Il n'en trouve aucun."
    julian reflexion "Je voyais ça autrement."
    mara agace "Chut. On doit se taire, tu te souviens ?"
    julian fatigue "J'ai compris."
    "Le ventilateur est plus bruyant que d'habitude. Ou peut-être qu'on n'a simplement jamais essayé de l'écouter aussi longtemps."
    $ wide_shot(t=.14)
    pause .4
    elen inquiet "Je peux aller chercher de l'eau maintenant, du coup ?"
    sael neutre "Tu peux. On a dit que tu pouvais."
    elen fatigue "Oui. Pardon. C'était pour Iris, je voulais lui en monter avant qu'elle se rendorme."
    "Elen se lève, puis se rassoit. Elle a laissé son verre devant elle. Elle le prend et ressort sans regarder les autres."
    "Tomas fait défiler le texte sur son terminal. Ryn le remarque tout de suite."
    ryn agace "Tomas. Tu fais quoi ?"
    tomas fatigue "Je lis."
    ryn agace "Je vois bien. Et après ?"
    tomas colere "Après, je déciderai si je veux participer ou non. C'est exactement ce qu'on vient de dire."
    if devoures_j18_position == "liberte":
        noam raison "Ryn, on a passé vingt minutes à dire qu'on allait pas surveiller les autres. Laisse-le."
    else:
        noam agace "Ryn, si tu voulais inspecter les écrans, fallait le dire avant qu'on commence."
    ryn colere "Je regarde parce qu'il est le seul à toucher le sien, c'est tout !"
    sael colere "Et tu peux regarder ailleurs. C'est possible aussi."
    "Tomas approche le doigt d'une icône, le laisse suspendu quelques instants, puis recule la main."
    tomas fatigue "Je vais pas voter. Pas aujourd'hui. Mais je vous promets pas la même chose pour le prochain scrutin."
    kael raison "Personne ne te demande de le promettre."
    ryn fatigue "C'est bon. J'ai compris."
    "Tomas retourne enfin la tablette. Il évite de regarder Ryn."
    "Lysa a replié ses bras sur la table. Elias essaie de déterminer si le petit voyant de son terminal s'éteint tout seul. Nyra ne bouge plus."
    pause .55
    "Je pense à la faim, à Julian debout devant le frigo, aux regards échangés sans qu'on ose demander quelque chose. Rien de tout ça ne ressemble à la grande manifestation dont il nous parlait."
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    kami professeur "Ah, c'était donc ça ! Vous avez organisé quelque chose. J'aurais aimé que vos débats soient toujours aussi courts." id devoures_j18_e80b2b19 (diffusion="conclave")
    kami taquin "Une séance entière à ne rien me dire... Vous auriez pu me prévenir, j'aurais préparé un petit carton de félicitations."
    kami "Le scrutin est clos. Aucun suffrage exprimé. L'amendement n'est donc pas adopté."
    kami professeur "Vous avez parfaitement le droit de ne pas participer. Je n'ai aucune raison de vous en empêcher."
    kami taquin "En revanche, votre refus ne constitue pas une demande de ravitaillement supplémentaire. Le programme continue. Avec vous, ou sans vos bulletins."
    kami "Vous pouvez reprendre vos occupations. À dans trois jours, mes représentants !"
    pause .4
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    stop music fadeout .9
    ryn colere "Quoi ?! C'est tout ?"
    julian agace "Kami ! Attends, je n'ai pas fini !"
    "Il se lève avant de s'apercevoir que l'écran est déjà noir."
    mara colere "Elle est partie, Julian."
    julian colere "J'avais remarqué, merci !"
    elias fatigue "On avait pas dit qu'on se lèverait en même temps ? J'ai attendu un signe."
    lysa blase "Moi aussi. J'ai raté le signal, je crois."
    noam colere "Il y avait pas de signal ! On s'est assis et on a attendu comme des cons."
    sael raison "Noam, ça va. Tout le monde est déçu."
    noam agace "Non, je sais pas si ça va. On est exactement au même point qu'en arrivant."
    tomas fatigue "Et elle ne nous a même pas dit quel amendement venait d'être rejeté. On n'a pas parlé du fond une seule fois."
    ryn colere "Toi, c'est toujours le texte ! On est en train de crever de faim et tu..."
    call cutin("tomas") from _call_devoures18_tomas_rupture
    tomas agace "Oui ! Et j'étais assis juste à côté de toi pendant qu'on essayait de faire quelque chose ! Je n'ai pas voté, Ryn. Tu veux quoi de plus ?!"
    "Ryn ouvre la bouche. Il ne trouve pas tout de suite sa réponse."
    ryn agace "J'ai pas dit que tu devais faire plus."
    tomas fatigue "Mais tu trouves quand même que je n'en ai pas assez fait. C'est ça qui me fatigue."
    if devoures_j18_position == "boycott":
        ryn fatigue "Au moins, on a tenu tous ensemble. On peut pas nous enlever ça."
        tomas agace "Et demain ? On fait la même chose devant la porte vide de la cafétéria ?"
        noam fatigue "Je voulais le boycott, moi aussi. Mais je vais pas lui demander d'être content de ce qui vient de se passer."
        julian reflexion "Je comprends. J'aurais aimé y croire jusqu'au bout, moi aussi."
    else:
        tomas fatigue "J'ai renoncé à un vote que je pensais devoir examiner. J'espère au moins que vous comprenez pourquoi j'hésitais."
        noam raison "Je comprends. Personne ne peut te reprocher d'avoir fait ton choix."
        ryn agace "Et moi, personne ne comprend pourquoi je suis en colère ?"
        mara raison "On comprend. On t'entend depuis le début de la semaine."
        ryn fatigue "C'est bien ce que je craignais."
    sael fatigue "Je vais aller prendre de l'eau et voir si Elen a pu passer chez Iris. Ça sera toujours plus utile que de recommencer notre dispute."
    elias reflexion "Je veux quand même retrouver le texte du vote. Pas pour donner raison à Tomas, juste pour savoir ce qu'on a laissé passer."
    lysa neutre "Je peux t'aider à chercher. Je préfère encore ça à regarder le plafond."
    julian fatigue "J'avais sincèrement cru qu'elle se mettrait en colère. Qu'au moins, elle prendrait le temps de discuter. Elle a même pas eu besoin de hausser le ton."
    mara raison "Tu as essayé. On n'est pas obligés de se raconter que ça a marché."
    julian agace "Je sais. Je te demande pas de me consoler."
    mara fatigue "Je sais aussi."
    nyra raison "Je reste ici. Je vais envoyer une nouvelle demande d'approvisionnement."
    kael fatigue "Tu veux qu'on t'aide ?"
    nyra raison "Non. Je voudrais être seule."
    "Kael commence à suivre Elias, puis s'arrête près de ma chaise."
    kael reflexion "Noam, je peux te parler ?"
    noam fatigue "C'est pour hier soir ? Les vidéos effacées et cette histoire de souvenirs ?"
    kael fatigue "J'aurais dû mieux expliquer. Je cherchais une façon de te dire qu'on n'avait plus rien pour vérifier ce que tu avais vu."
    noam agace "Tu m'as demandé comment je savais qu'un souvenir était vrai. C'est pas la même chose."
    kael reflexion "Je sais. C'était maladroit. Mais je n'ai rien de nouveau à te montrer, là."
    noam fatigue "D'accord. Seulement, j'arrive pas à arrêter d'y penser."
    kael neutre "Je comprends. On reparlera quand j'aurai quelque chose de concret."
    "Il s'éloigne sans ajouter un mot. Je n'ai pas l'impression qu'il m'ait menti. Je n'ai pas non plus l'impression qu'il m'ait répondu."
    "Elen revient chercher la tablette laissée devant la chaise d'Iris, puis s'arrête avant de la toucher."
    elen inquiet "J'allais l'apporter pour qu'elle voie le résultat. Mais c'est le terminal de la salle, non ?"
    nyra raison "Oui. Laisse-le là. Tu peux lui envoyer un message depuis le tien."
    elen neutre "D'accord. Je vais juste lui demander si elle veut encore de l'eau."
    $ trial_end()
    $ hideGroup()
    $ current_period = "Soir"
    $ current_scene_active = "_DEV18_IRIS"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_sas") from _call_devoures_j18_exit_conclave
    call CORRIDOR_NAVIGATION("sas") from _call_devoures_j18_walk_iris
    $ current_scene_active = None
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    play sound "audio/sfx_knock.mp3" volume .3
    "Je frappe deux fois. Iris ouvre juste assez pour passer la tête. Elle porte son pull à l'envers, l'étiquette au milieu du col."
    $ showGroup([("iris", "fatigue", .31), ("noam", "inquiet", .7)], instant=True)
    iris agace "Ne dis rien sur mon pull. Je sais. J'ai vu l'étiquette quand je me suis habillée."
    noam neutre "J'allais juste te demander si je peux entrer."
    iris fatigue "Oui. Mais tu touches pas à la pile près du lit. J'ai classé les trucs importants en bas."
    noam reflexion "T'as une méthode de rangement qui consiste à mettre les trucs importants sous tout le reste ?"
    iris agace "Ça marche tant que personne ne décide de m'aider à ranger."
    "Je ferme la porte derrière moi. La bouteille d'eau est sur une chaise, trop loin pour qu'elle puisse l'attraper sans se pencher."
    iris reflexion "Alors ? Elle a dit quoi, Kami ? Tu peux me faire un vrai compte rendu, pas juste « rien » comme Elen."
    noam fatigue "Elle a rejeté le vote. Zéro bulletin. Elle a dit qu'on avait parfaitement le droit de se taire et que ça changeait rien."
    iris fatigue "Ah. Donc, en résumé, vous avez organisé la première manifestation où personne n'a élevé la voix et elle vous a félicités."
    noam agace "C'était un peu plus compliqué."
    iris neutre "Je veux bien te croire. Elen m'a écrit qu'on entendait le ventilateur. J'ai eu l'impression que vous aviez tous passé une heure à regarder le plafond."
    noam reflexion "Il y a eu un moment où c'était pas loin. Tomas était le seul à regarder son terminal. Ryn a cru qu'il allait voter."
    iris surpris "Et il a fait quoi, Ryn ?"
    noam fatigue "Il lui a demandé ce qu'il fabriquait. Évidemment, Tomas l'a mal pris. Il lui a expliqué qu'il avait le droit de lire le texte."
    iris raison "Il avait raison."
    noam neutre "Oui. Et il a quand même fini par ne pas voter."
    iris sourire "Oh, attends. Tomas a vraiment dit non à quelque chose et Ryn lui a quand même crié dessus ?"
    noam sourire "Pas exactement pendant le vote. Mais après, Tomas lui a engueulé la tête."
    iris surpris "Vraiment ? Lui ?"
    noam sourire "Je te jure. Il a même juré. C'est la première fois que je l'entends faire ça."
    iris sourire "Ça, c'est ce que je voulais entendre. Tu aurais dû commencer par là."
    noam neutre "T'as quand même raté le discours de Julian."
    iris fatigue "J'ai entendu assez de Julian depuis ma chambre. Il m'a envoyé son texte ce matin."
    noam surpris "Il t'a envoyé ça ?"
    iris agace "Oui. Avec une demande de correction. J'ai mis « raccourcir » dans les commentaires."
    noam sourire "Il l'a fait ?"
    iris neutre "Non. Il m'a remerciée pour mon avis et m'a envoyé une version plus longue."
    "J'éclate de rire. Iris me regarde, satisfaite, avant de se frotter doucement le ventre."
    iris fatigue "J'aurais bien aimé être avec vous, quand même. Pas pour le discours. Pour voir comment chacun réagissait."
    noam inquiet "Ça t'aurait épuisée. Déjà ce matin, tu..."
    iris agace "Noam. Je viens de te dire ce que j'aurais aimé. Je t'ai pas demandé de décider si j'aurais pu le supporter."
    noam fatigue "D'accord. Pardon. J'arrive pas à arrêter de m'inquiéter."
    iris raison "Tu peux t'inquiéter et me raconter ce qui se passe. Les deux sont compatibles."
    "Elle tire le livre qui traîne sur la couverture, l'ouvre à une page marquée puis reste un moment à la regarder."
    iris reflexion "J'ai essayé de lire ça tout à l'heure. Je connaissais déjà l'histoire, pourtant j'ai dû relire le même passage trois fois."
    noam neutre "C'est quoi ?"
    iris neutre "Une histoire où le héros fait tout pour éviter de se faire disputer par sa mère. Ça finit toujours par lui retomber dessus. Je sais que c'est bête, mais les disputes sont excellentes."
    noam sourire "Tu relis des disputes pour te détendre ?"
    iris sourire "Elles sont écrites. Personne me demande de choisir un camp, au moins."
    noam neutre "Ça me rappelle ce qu'on a fait aujourd'hui."
    iris agace "Arrête. Je voulais parler du livre, pas encore du scrutin."
    noam fatigue "D'accord. Tu l'as relu combien de fois ?"
    iris reflexion "J'en sais rien. Suffisamment pour avoir envie de sauter le chapitre où ils préparent une tarte."
    noam colere "Mais me parle pas de tarte !"
    iris sourire "Pardon, j'avais oublié que c'était devenu un sujet sensible."
    noam agace "Tu fais exprès."
    iris neutre "Un peu."
    "Elle referme le livre et essaie d'attraper sa bouteille. Je la regarde se pencher sans intervenir. Lorsqu'elle se relève, elle doit s'appuyer au dossier de la chaise."
    stop music fadeout .6
    $ close_up("iris", t=.14)
    iris inquiet "Attends. Deux secondes..."
    noam inquiet "Iris ?"
    iris fatigue "J'ai la tête qui tourne. Ça va passer."
    noam raison "Assieds-toi. La chaise est juste là."
    iris agace "Je sais où elle est, Noam. Laisse-moi une seconde."
    "Elle se rassoit. Sa main reste serrée autour du dossier, même lorsque son dos retrouve le lit."
    noam inquiet "Tu viens de manquer de tomber."
    iris fatigue "J'ai dû me lever trop vite. Ou pas assez boire. J'en sais rien, en fait."
    noam raison "On va à l'infirmerie. Je t'accompagne, et personne d'autre n'a besoin de venir."
    iris agace "Pas maintenant. Là, je veux juste rester assise sans faire trois couloirs."
    noam inquiet "Mais tu disais déjà hier que ça finirait par passer. Et aujourd'hui, ça empire."
    iris colere "Je sais que je vais pas bien. Tu crois que ça m'amuse de devoir tenir une chaise pour me rasseoir ?"
    "Je n'ai rien à répondre. Elle lâche enfin le dossier et replie la manche de son pull."
    iris fatigue "J'ai demandé de l'aide sur le terminal de l'infirmerie. Tu sais ce qu'il m'a répondu ? Que ma demande était enregistrée. Je commence à avoir très envie de savoir où elle les range, toutes ces demandes."
    noam colere "On peut en envoyer une autre. Ou aller voir Sael. Au moins, elle viendra."
    iris raison "Sael est déjà passée et elle m'a apporté de l'eau. J'ai pas envie que tout le monde se retrouve dans cette chambre en même temps."
    noam fatigue "D'accord. Qu'est-ce que tu veux que je fasse, alors ?"
    iris agace "Ne me demande pas de te donner une mission. Reste juste un peu. Ou va dormir si t'en peux plus. Mais arrête de me regarder comme si je pouvais me casser en deux."
    $ release_cam(t=.16)
    "Je rapproche la bouteille de son lit. Elle la prend d'une main et ne tente pas de boire tout de suite."
    menu:
        "Proposer de transmettre sa demande à Sael, sans la déranger maintenant.":
            $ devoures_j18_iris_help = True
            noam raison "D'accord. Je reste. Et si demain matin tu te sens encore comme ça, je peux dire à Sael que tu voudrais qu'on trouve une solution ? Pas lui demander de venir sans prévenir."
            iris fatigue "Oui. Tu peux lui dire que j'ai eu un vertige. Mais pas que je suis en train de mourir, ni que je t'ai demandé de préparer mes adieux."
            noam neutre "Je comptais pas faire ça."
            iris raison "Je préfère préciser. Tu as parfois une manière assez spectaculaire de t'inquiéter."
            noam fatigue "Ça, j'avais remarqué."
        "Rester auprès d'elle sans insister sur l'infirmerie.":
            $ devoures_j18_iris_help = False
            noam neutre "Je reste, alors. Et je vais essayer de parler d'autre chose. Il y a quelque chose que tu voulais me raconter avant que je me mette à paniquer ?"
            iris fatigue "Oui. J'avais presque trouvé un mot dans un jeu que Lysa m'a envoyé. Mais maintenant je suis plus très sûre des lettres."
            noam reflexion "T'en as combien ?"
            iris neutre "Six. Enfin, ça c'est sûr. C'est les autres informations qui sont moins fiables."
            noam sourire "Je peux regarder ?"
            iris agace "Non. Je veux encore essayer toute seule."
    if devoures_provisions > 0:
        "Le petit sachet que j'ai gardé dans ma poche a fait un bruit lorsque je me suis assis. Iris l'a entendu."
        menu:
            "Laisser une portion à Iris sans la forcer à manger.":
                $ devoures_provisions -= 1
                "Je pose le sachet près de sa bouteille. Elle le regarde, puis relève les yeux vers moi."
                iris inquiet "T'en as gardé pour toi ?"
                if devoures_provisions > 0:
                    noam raison "Oui. Mais si t'en veux pas, garde-le fermé. Je te demande pas de le manger maintenant."
                else:
                    noam neutre "C'était le dernier. T'es pas obligée de l'ouvrir ce soir. Tu peux même me le rendre."
                iris fatigue "Laisse-le là, c'est bon. Mais ne reste pas à compter les bouchées si je décide de l'ouvrir."
                noam neutre "Promis."
            "Garder le sachet et continuer de lui tenir compagnie.":
                "Je remets le sachet dans ma poche. Ce n'est pas très agréable de savoir qu'elle l'a entendu."
                iris fatigue "Tu sais, t'as pas besoin de me montrer tout ce que t'as sur toi. Je veux juste pouvoir finir ma phrase."
                noam fatigue "Ouais. Vas-y."
                iris neutre "Je disais que le livre est nul au début, mais que je l'aime quand même. C'est pas plus compliqué que ça."
                noam sourire "Je peux te croire sans le lire."
                iris agace "Tu vois. Quand tu veux."
    else:
        "Je n'ai rien à lui offrir. J'attends qu'elle trouve une position dans laquelle elle soit assez à l'aise pour reprendre le livre."
        iris fatigue "Si je m'endors, tu prends pas ça comme une invitation à remettre ma chambre en ordre. La pile à droite est comme ça pour une raison."
        noam neutre "Laquelle ?"
        iris neutre "Je veux pas la ranger."
    play music audio.music_friendship_02 fadein 1.4 volume .35 if_changed
    "Je reste encore un moment à l'écouter raconter le passage qu'elle préfère. Elle perd deux fois le fil, reprend, puis finit par poser le livre sur ses genoux."
    iris fatigue "Bon. Là, pour le coup, j'ai envie de dormir."
    noam inquiet "Tu veux que je laisse la porte entrouverte ? Comme ça, si tu as besoin de quelqu'un..."
    iris agace "Je sais appeler quelqu'un, Noam. J'ai une tablette, une voix et des voisins qui n'attendent qu'une occasion de frapper."
    noam neutre "D'accord. Je ferme."
    iris inquiet "Et si demain j'ai toujours la tête qui tourne, tu viens avec moi pour qu'on trouve enfin quelqu'un à l'infirmerie ? Sans m'expliquer tout le trajet ce que j'aurais dû faire aujourd'hui."
    noam raison "Oui. Je peux essayer de ne pas faire de commentaires."
    iris fatigue "Ce serait une première. Allez. Bonne nuit."
    noam neutre "Bonne nuit, Iris."
    "Je referme doucement derrière moi. Il y a des voix dans le couloir, mais je ne cherche pas à savoir de qui elles viennent."
    $ hideGroup()
    $ current_period = "Nuit"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je pose ma tablette près du lit. Il n'y a pas de message de Kami. Il n'y en avait pas non plus ce matin."
    "Je repense à Iris, la main crispée sur le dossier de sa chaise. Je n'aurais pas dû lui parler comme si elle était incapable de décider pour elle-même. Je ne sais toujours pas ce que je ferai si elle se sent aussi mal demain."
    if devoures_j18_position == "boycott":
        "Le résultat du vote est encore affiché sur ma tablette : aucun bulletin. J'étais convaincu que cette fois, on lui ferait au moins perdre patience."
    else:
        "Je revois Tomas hésiter devant son écran. Je lui ai dit qu'il avait le droit de choisir, et je me demande s'il en a vraiment eu l'impression."
    "Je range enfin la tablette. Pour aujourd'hui, je n'ai rien d'autre à lui demander."
    call devoures_day_end(18) from _call_devoures_day_end_j18
    jump devoures_j19
    # Durée minimale des répliques communes : environ 6m50 (2,5 s/réplique).
