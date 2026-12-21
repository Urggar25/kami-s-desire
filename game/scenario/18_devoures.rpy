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
        "J'ouvre le tiroir. Il reste [devoures_provisions] portion(s). Je passe un doigt sur le plastique, puis referme sans rien prendre. J'ai faim, mais je suis déjà en train de penser aux gens qui vont me demander ce que j'en ai fait."
    elif devoures_requisition_choice == "total":
        "J'ouvre le tiroir par habitude. J'ai tout donné hier, je le sais. Pourtant je laisse la main dedans comme si un sachet allait réapparaître."
    else:
        "Je tire le tiroir, regarde le fond et le referme. La deuxième fois, ça ne m'étonne même plus qu'il soit vide."
    "Je me lave les dents avant de partir. Le goût du dentifrice me donne l'impression d'avoir mangé quelque chose, ce qui est une raison assez triste de s'attarder au lavabo."
    "Hier soir, Kael est resté assis près de mon bureau après m'avoir annoncé que les vidéos de ma chambre avaient été supprimées."
    "J'ai encore sa question dans la tête : comment être sûr qu'un souvenir s'est vraiment passé comme on se le rappelle ? Je lui ai demandé ce qu'il voulait dire. Il a regardé mon chargeur, puis il a changé de sujet."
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
        elen raison "J'ai compris. Enfin, je crois. Les miettes, je les mets où ?"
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
    julian raison "On se plaint chacun de notre côté, on reçoit chacun la même réponse automatique et on recommence. Je propose qu'on se montre ensemble."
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
    julian raison "Tu peux la tenir, si tu veux. Mais ne la lève pas au-dessus de ta tête, on va croire que je t'ai demandé d'attaquer la caméra."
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
    julian raison "Le quatorze, tes systèmes ont confirmé une réception. Le seize, les étagères étaient vides. Aujourd'hui, on a terminé ce que les gens avaient apporté eux-mêmes. La prochaine livraison est annoncée pour le vingt et un. Je voudrais simplement savoir comment tu comptes faire tenir douze personnes jusque-là."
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
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    play music audio.music_politics fadein .8 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_devoures_j18_trial
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "La salle est presque pleine. La chaise d'Iris est vide. Le terminal devant sa place est allumé, comme tous les autres. J'avais prévu de m'asseoir à côté d'elle."
    tomas reflexion "On laisse les écrans ouverts. Si quelqu'un veut s'exprimer, il doit pouvoir le faire sans nous demander l'autorisation."
    mara neutre "Deux heures plus tôt, on disait qu'on laisserait les écrans éteints. Tu as changé d'avis ?"
    tomas fatigue "Je dis que c'est un scrutin secret. Si quelqu'un vote, je vais pas lui tenir le poignet. Si personne ne vote, je veux qu'on puisse dire que c'était une décision de chacun."
    ryn colere "Le vote d'aujourd'hui ne nous donne pas à manger. Si on est onze à attendre en regardant des écrans, au moins elle saura pourquoi."
    lysa blase "À condition qu'elle ait écouté Julian. Il est à la place qu'on lui a montrée, comme nous. Ça l'empêchera pas de prendre son bulletin s'il change d'avis."
    julian fatigue "J'ai entendu mon nom. Je ne change pas d'avis. J'étais venu vérifier qu'il y avait bien un vote, et pas encore une réunion décalée sans que personne soit prévenu."
    sael raison "Ça tombe bien. Moi aussi."
    kael reflexion "Attendez. On a vraiment décidé d'annuler le vote ? J'ai entendu parler d'un boycott, j'ai pas entendu qu'on avait décidé à ma place."
    ryn agace "Tu veux voter ? Va voter."
    kael raison "Arrête de me parler comme si j'étais en train de choisir son camp. Je te demande ce qu'on fait."
    mara raison "On ne lui donne pas les bulletins qu'elle attend. C'est tout."
    tomas raison "Et si le texte d'aujourd'hui avait une importance pour les gens sur Terre ?"
    ryn colere "Ah, voilà. On y est."
    sael raison "Non, attends. Je veux entendre la réponse, moi aussi. On s'est engagés à représenter des gens qui n'ont rien demandé."
    call cutin("ryn") from _call_devoures18_ryn_boycott
    ryn colere "Les gens que je représente, ils savent très bien ce que ça fait de rester sans bouffe. Tu crois qu'ils me diraient de rester assis et de voter pendant que cette connasse nous regarde crever ?"
    tomas raison "Je crois qu'ils aimeraient savoir de quoi il est question avant qu'on prenne une décision."
    ryn agace "Demande-leur, alors !"
    "Ryn indique la caméra."
    julian determine "À moins que notre distinguée hôtesse ne nous accorde soudain la possibilité de les appeler, l'expérience risque d'être difficile."
    call reactions([("sael","inquiet"),("tomas","reflexion"),("kael","neutre")]) from _call_devoures18_boycott_reactions
    nyra raison "On n'a jamais exigé que chacun vote dans le même sens. On ne va pas commencer aujourd'hui."
    mara agace "Nyra, on a passé la matinée à se mettre d'accord."
    nyra raison "Tu as passé la matinée à m'expliquer ce que tu comptais faire. Tu m'as pas demandé ce que j'en pensais."
    mara colere "Bah dis-le !"
    nyra raison "Je n'ai pas l'intention de voter. Mais j'ai encore moins envie de devoir surveiller les mains de mes voisins."
    lysa blase "Surtout celle de Julian. Il va la lever toutes les trente secondes."
    julian agace "J'ai parfaitement entendu, merci."
    elias fatigue "C'est quoi, au juste, la différence entre le boycott et une abstention ? Sur l'écran."
    tomas reflexion "L'abstention est un choix de vote. Si tu ne touches pas au terminal, tu ne participes pas au scrutin."
    elias raison "Donc on fait pas rien. On choisit de pas faire le truc qui dit qu'on fait rien."
    lysa blase "C'est beau, Elias."
    elias agace "J'essayais de comprendre, moi."
    elen inquiet "Et Iris, elle peut voter depuis sa chambre ?"
    nyra raison "Non. Elle n'est pas en état de venir."
    elen inquiet "Oui, mais si elle voulait voter ? On pourrait lui demander."
    noam inquiet "On lui fout la paix. Elle a déjà passé la matinée à essayer de dormir."
    sael raison "On peut lui envoyer le résultat. Ce sera suffisant."
    kael reflexion "Moi, je suis prêt à pas voter. Mais si quelqu'un change d'avis, je veux pas qu'il rentre dans sa chambre avec Ryn derrière."
    ryn colere "Pourquoi tu parles de moi ?"
    kael raison "Parce que tu viens de passer trois minutes à gueuler sur Tomas."
    ryn agace "Je gueule pas sur Tomas. Je gueule sur..."
    mara agace "Si. Tu gueules sur Tomas."
    tomas fatigue "Je suis là, vous savez."
    $ wide_shot(t=.14)
    julian determine "Il est temps de faire quelque chose d'inédit dans cette salle : nous taire volontairement."
    lysa blase "Toi, le premier ?"
    julian agace "J'ai encore quelques mots à dire."
    noam agace "Évidemment."
    julian neutre "J'ai dit quelques mots. Ce que nous allons faire n'est pas une grève des applaudissements, c'est le refus d'une prestation que nous sommes censés fournir à Kami. Elle veut notre participation, elle ne l'aura pas."
    sael reflexion "Et si elle s'en fout ?"
    julian reflexion "Alors..."
    mara raison "Alors on fait quoi ?"
    julian fatigue "Je ne sais pas. On lui aura au moins fait perdre une séance."
    noam reflexion "C'est une séance tous les trois jours. Je pense qu'elle peut se permettre d'en perdre une."
    ryn colere "T'as mieux, toi ? Je t'écoute."
    noam raison "Non. Je veux juste pas qu'on sorte d'ici en disant qu'on a gagné un truc."
    "Ryn détourne la tête sans répondre."
    tomas raison "Bon. Ce que je ferai de mon terminal ne regarde que moi. Et je ne vais pas vous demander ce que vous avez fait du vôtre."
    sael raison "D'accord."
    elias neutre "Il est quelle heure ?"
    lysa blase "Ça fait dix minutes que Julian nous dit qu'il a quelques mots à dire."
    julian agace "Un jour, je finirai une phrase sans que vous me coupiez."
    stop music fadeout .3
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    kami professeur "Il est quatorze heures. Le scrutin du dix-huitième jour est ouvert. J'attends vos bulletins." id devoures_j18_59e65d35 (diffusion="conclave")
    kami "Oh ? Vous avez l'air particulièrement studieux aujourd'hui. Vous avez préparé une surprise ?"
    kami "Eh bien, ne me la gâchez pas. Je meurs d'impatience."
    pause .35
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    "Je retourne ma tablette. Tomas laisse la sienne dans le bon sens et se frotte les yeux des deux mains."
    "Tout à l'heure, j'aurais juré qu'on allait faire du bruit. Taper sur la table, essayer encore de se faire entendre. On reste assis. Le ventilateur couvre le bruit des pouces sur les écrans."
    $ wide_shot(t=.14)
    pause .55
    elen inquiet "Je peux poser une question bête ? On a le droit de sortir chercher de l'eau ? Je sais qu'on vote pas, mais... si tout le monde me voit me lever."
    sael neutre "Tu peux sortir. Tu veux que je t'accompagne ?"
    elen fatigue "Non. Laisse, j'attends que ce soit fini. J'avais juste pensé à quelque chose pour Iris."
    "Tomas lève les yeux de sa tablette. Il la tourne face contre table comme la mienne."
    "Un peu plus tard, Kael croise mon regard. J'ai le temps de chercher un signe, et de comprendre qu'il en cherche un aussi. On finit par regarder chacun de son côté."
    pause .6
    play sound "audio/sfx_beep.mp3"
    $ hideGroup()
    if not kd_trial_live():
        show screen kami_broadcast_ui
    kami professeur "Ah, c'est donc ça ! Vous avez organisé quelque chose. C'est formidable, j'aurais aimé que vos débats soient toujours aussi courts." id devoures_j18_e80b2b19 (diffusion="conclave")
    kami "Le scrutin est clos. Aucun suffrage exprimé. L'amendement n'est donc pas adopté."
    kami "Si vous comptiez obtenir un changement du programme en ne votant pas, je suis ravie de vous apprendre que le programme n'a pas changé."
    kami "Vous pouvez reprendre vos occupations. À dans trois jours, mes représentants !"
    pause .45
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "iris"])
    $ trial_session_group([("julian", "fatigue"), ("nyra", "raison"), ("mara", "neutre"), ("tomas", "reflexion"), ("sael", "neutre"), ("ryn", "agace"), ("elen", "inquiet"), ("lysa", "blase"), ("elias", "fatigue"), ("kael", "neutre"), ("noam", "fatigue")], instant=True)
    stop music fadeout 1.0
    ryn colere "Quoi ?! C'est tout ?"
    julian agace "Kami ! Je n'ai pas fini !"
    "Il se lève et s'adresse à l'écran éteint."
    julian colere "Nous n'allons pas nous contenter de..."
    mara colere "Elle est partie, Julian !"
    julian colere "J'ai remarqué, merci !"
    elias fatigue "On avait pas dit qu'on se lèverait tous en même temps ?"
    lysa blase "J'ai raté le signal. On avait un signal ?"
    $ punch_in()
    noam colere "On avait rien. On a attendu, comme des cons."
    sael raison "Noam..."
    noam colere "Non, mais tu l'as entendue ? Elle a bien compris ce qu'on voulait. Elle a très bien compris."
    tomas fatigue "Elle a pas même parlé du texte. Elle pourrait au moins nous dire ce que notre décision implique."
    ryn colere "Toi, c'est toujours le texte ! On est en train de lui demander à manger !"
    call cutin("tomas") from _call_devoures18_tomas_rupture
    tomas agace "Oui ! Et j'étais assis à côté de toi pendant qu'on le faisait ! Putain, Ryn, j'ai pas voté !"
    "Un silence."
    ryn agace "...Bah tant mieux."
    tomas fatigue "Laisse tomber."
    $ close_up("julian")
    julian fatigue "J'avais sincèrement pensé qu'elle nous répondrait. Qu'elle serait un peu contrariée, au moins."
    $ release_cam(t=.16)
    mara agace "T'es pas le seul. Viens, on sort."
    nyra raison "Je reste. Je vais refaire une demande d'approvisionnement."
    kael fatigue "Tu veux que je t'aide ?"
    nyra raison "Non. Je veux être seule."
    "Kael n'insiste pas."
    "Elen se lève et appuie sur la tablette de la chaise vide pour l'éteindre."
    elen fatigue "C'est allumé depuis qu'on est arrivés. Elle va retrouver ça sans batterie. Je lui ramène en passant ?"
    nyra raison "Non, c'est le terminal de la salle. Tu peux prendre de ses nouvelles si tu veux. Laisse ça ici."
    $ trial_end()
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    play sound "audio/sfx_knock.mp3" volume .3
    "Iris me tient la porte entrouverte après la deuxième fois où je frappe. Elle a mis son pull à l'envers. Elle suit mon regard et remonte le col pour cacher l'étiquette."
    $ showGroup([("iris", "fatigue", .31), ("noam", "inquiet", .7)], instant=True)
    iris agace "J'allais pas le retourner juste pour ouvrir la porte. Qu'est-ce qu'elle a dit, Kami ?"
    noam inquiet "Que le vote était rejeté. Elle n'a rien dit d'autre. T'as encore mal ?"
    iris fatigue "Par moments. Ça revient surtout quand je bois trop vite. J'ai essayé de dormir, mais avec les gens qui passent, tu sais jamais s'ils frappent chez toi ou deux portes plus loin."
    noam inquiet "Tu veux qu'on demande que quelqu'un vienne voir ? Pas tout le monde, juste qu'on dise que ça dure. T'as arrêté de boire avant-hier quand je t'ai donné le verre."
    iris agace "J'ai arrêté sur le moment. J'ai toujours la bouteille. Regarde, je l'ai même remplie. Ce serait vraiment bien si tu me laissais faire deux trucs, boire et m'endormir, sans me demander entre les deux si j'en suis capable."
    $ close_up("iris", t=.15)
    iris reflexion "T'as vraiment entendu le ventilateur, dans la salle ? J'avais jamais remarqué qu'il s'entendait pendant un vote."
    "Elen lui a envoyé un message : « Il s’est rien passé. On est restés assis comme des cons et on entendait le ventilateur. »"
    iris sourire "C'est mieux que « une minute de silence a été observée ». Elle devrait écrire tous les comptes rendus."
    $ release_cam(t=.15)
    iris fatigue "Tu sais, la dernière fois qu'un gamin a fait la grève du silence devant moi, il a fini par demander la permission d'aller aux toilettes. Il l'a demandée par écrit. C'était très solennel."
    noam sourire "Et tu l'as laissé sortir ?"
    iris agace "Évidemment ! Qu'est-ce que tu crois ?"
    noam fatigue "J'aurais bien aimé qu'on ait affaire à toi à la place de Kami."
    iris neutre "Je vous aurais tous renvoyés dans vos chambres au bout de dix minutes."
    noam sourire "Tu me l'aurais dit comment ?"
    iris raison "« Noam, si tu continues à tourner la tête pour voir ce que fait Kael, je te change de place. »"
    noam surpris "Tu sais qu'on était pas assis à côté ?"
    iris sourire "T'as quand même regardé, j'imagine."
    noam neutre "Ouais."
    iris fatigue "Je suis un peu dégoûtée de l'avoir raté. Je me serais pas amusée, hein, mais j'aurais voulu être là."
    noam inquiet "T'as rien raté. On a regardé une caméra et elle s'est foutue de nous."
    iris raison "C'est pas toi qui décides ce que j'aurais trouvé intéressant."
    noam fatigue "D'accord. Désolé."
    iris agace "Tu peux arrêter de me parler comme si j'étais en verre ? Tu me racontes les trucs, tu me laisses m'énerver, et tout va bien."
    noam neutre "Très bien. Tomas a engueulé Ryn."
    iris surpris "Quoi ? Vraiment ?"
    noam sourire "Je te jure. T'aurais dû voir la tête de Ryn."
    iris sourire "Ah, merde ! C'est ça que je voulais entendre."
    "Elle porte la main à son ventre. Je m'interromps."
    noam inquiet "Ça t'arrive même sans boire ?"
    iris fatigue "Oui. Mais ça va par moments. J'ai demandé une assistance sur le terminal de l'infirmerie, j'ai eu une réponse automatique."
    noam inquiet "Quoi comme réponse ?"
    iris agace "Que ma demande avait été enregistrée. Je commence à avoir très envie de savoir où elle les range, toutes ces demandes."
    noam colere "Je vais lui écrire aussi."
    iris fatigue "Fais-le. Mais pas dans ma chambre, j'ai envie de dormir après."
    noam neutre "D'accord."
    if devoures_provisions > 0:
        menu:
            "Laisser un paquet à Iris, sans lui demander de le manger.":
                $ devoures_provisions -= 1
                "Je pose le sachet près de sa bouteille, sans le déplier. Elle regarde d'abord mon poignet, comme si elle s'attendait à voir que je me suis fait mal."
                iris inquiet "T'en as gardé pour toi ?"
                if devoures_provisions > 0:
                    "Je hoche la tête. Je suis déjà en train de reculer pour lui laisser fermer la porte."
                else:
                    noam neutre "Non, c'était le dernier."
                noam raison "C'est pas un ordre. Décide plus tard. Tu peux même me le rendre."
                iris fatigue "Je sais. Attends. Laisse-le là, c'est bon."
            "Rester un moment avec elle sans parler de nourriture.":
                "Je lui demande seulement si je peux m'asseoir. Elle me montre le coin de la chambre le plus loin de son lit, puis me fait signe de venir un peu plus près."
                iris fatigue "Si je m'endors, tu prends pas ça comme une invitation à remettre ma chambre en ordre. La pile à droite, elle est comme ça pour une raison."
                noam neutre "C'est quoi, la raison ?"
                iris fatigue "Je veux pas la ranger."
    else:
        "Il ne me reste rien à lui laisser. Je lui demande simplement si je peux rester un moment."
        iris fatigue "Si je m'endors, tu touches pas à mes affaires. La pile à droite, je la veux comme ça."
        noam neutre "D'accord, je ne touche à rien."
    $ hideGroup()
    $ current_period = "Nuit"
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    "Je passe devant la cafétéria avant de rentrer. Je n'allume pas la grande lumière. Je ne viens pas ouvrir le frigo. Je veux juste vérifier que personne ne l'a ouvert, et je vais vérifier de nouveau demain même si je sais très bien ce que ça montre."
    "Je touche le cadenas avec l'index. Il tape doucement contre la porte. Je lâche et j'écoute avant de repartir."
    call devoures_day_end(18) from _call_devoures_day_end_j18
    jump devoures_j19
    # Durée minimale des répliques communes : environ 6m50 (2,5 s/réplique).
