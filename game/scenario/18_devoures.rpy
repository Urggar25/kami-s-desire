label devoures_j18:
    $ current_day = 18
    $ day_id = 18
    $ roadmap_set_current("day_devoures_18")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with fade
    if devoures_provisions > 0:
        "Je tourne le paquet que j'avais prévu pour ce matin encore fermé. Dans cette lumière, je vois très bien ce qu'il y a à travers le plastique. Ça ne change d'un côté à l'autre que parce que j'ai écrasé un coin."
        "Je le remets dans le tiroir."
    elif devoures_requisition_choice == "total":
        "J'ouvre le tiroir sans réfléchir. Il n'y a plus rien depuis que j'ai apporté le sac à la cafétéria."
    else:
        "J'ouvre le tiroir sans réfléchir. Il est vide. Comme si ça pouvait avoir changé pendant la nuit."
    "Je me lave les dents avant de partir, par habitude. J'ai l'impression que le dentifrice a le goût le plus fort de tout ce que j'ai mangé depuis le dernier vrai repas."
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein 1.0 if_changed
    $ showGroup([("julian", "reflexion", .14), ("elen", "neutre", .31), ("mara", "neutre", .47), ("nyra", "raison", .63), ("noam", "fatigue", .81)], instant=True)
    if devoures_public_stock > 0:
        nyra raison "Noam, la clé. Elen et moi on est là. On finit la réserve avant de faire quoi que ce soit d'autre."
        "J'ouvre devant elles. Elen note les [devoures_public_stock] portions qu'on sort. Elle partage le pain et les fruits et couvre ce qu'elle laisse aux absents."
        $ devoures_public_stock = 0
        "Je ferme le frigo sur le bac vide. Julian attend que je retire la clé pour pousser sa chaise."
    julian determine "Mes chers amis, j'ai enfin trouvé le problème."
    mara neutre "On a faim ?"
    julian agace "Le problème dont personne ne parle. Nous ne savons pas nous plaindre."
    noam reflexion "T'as raté la matinée d'hier ?"
    julian determine "Nous râlons. Ce n'est pas la même chose. Il nous faut une déclaration, un message fort, quelque chose qui..."
    elen reflexion "On avait une banderole à la salle de repos, je crois. Avec les règles du baby-foot."
    mara sourire "Ah oui. « Ne pas faire tourner les barres. » Tu vas faire peur à Kami, avec ça."
    julian agace "Puis-je terminer une phrase ?"
    nyra raison "Tu peux. Elle dure depuis que je suis arrivée."
    julian determine "J'aimerais lui rappeler qu'elle nous doit des comptes. Tous ensemble. Si vous êtes capables de rire pendant que je parle, vous êtes capables de hocher la tête quand je vous le demande."
    noam neutre "Je refuse de répéter ton spectacle."
    elen inquiet "Mais il faut qu'on dise un truc chacun ou qu'on reste derrière toi ?"
    julian reflexion "Je parle, vous restez là. Si l'envie vous prend d'intervenir, vous le faites à la fin."
    mara agace "Donc tu veux quatre figurants."
    julian agace "Mara, je ne t'ai jamais demandé d'être particulièrement convaincante dans ce rôle."
    mara colere "Tu veux que je te montre comment je peux être convaincante ?"
    nyra raison "Personne n'a besoin de toi pour se plaindre, Julian. Fais-le si tu veux. Ne transforme pas ça en représentation obligatoire."
    noam reflexion "Tu vas lui parler depuis ici ?"
    julian neutre "Oui. J'ai repéré la caméra."
    elen neutre "J'avais pensé lui montrer la cafetière vide, moi. Mais je sais pas si elle la voit."
    mara raison "Si elle nous surveille et qu'elle a pas remarqué qu'on mangeait plus, je vois pas ce que tu vas lui apprendre."
    julian fatigue "Je sais. C'est pour ça que ça m'énerve."
    "Julian tire une chaise au milieu du passage, l'examine, puis la repousse sans s'asseoir. Elen a le bout du pied exactement là où il veut remettre le dernier pied de la chaise."
    elen surpris "Aïe. Enfin, tu m'as pas touchée, mais je croyais."
    julian sourire "Pardonne-moi. C'est pour une prise de parole. Je ne vais pas te demander de changer de place, juste de ne pas faire grincer la chaise pendant trente secondes."
    mara blase "Pour qui ? Parce qu'on te voit très bien, et on était même assez tranquilles avant que tu décides de nous placer."
    julian reflexion "Pas pour vous. Pour la caméra. Celle-là, au-dessus du frigo. Elle voit la porte et elle doit voir le cadenas."
    noam reflexion "Tu lui as demandé de répondre, à Kami ? Tu peux lui envoyer le relevé plutôt que parler au plafond."
    julian agace "Je lui ai envoyé la demande hier. J'ai reçu une confirmation de réception. Ça fait moins mal de parler à l'endroit où elle me regarde que d'attendre devant le mot 'reçu'."
    nyra raison "Si tu donnes un chiffre, tu dis lequel. Plus aucune portion au stockage le seize. Un peu de nourriture apportée pour le partage, éventuellement, mais pas de quoi faire douze repas. Et maintenant, plus rien dans le frigo. Ne dis pas que personne n'a rien mangé depuis le quatorze."
    julian reflexion "Vingt fois que tu me corrigeras sur ça si je le dis. Très bien. Je ne le dirai pas."
    "Julian s'adresse enfin à la caméra."
    elen inquiet "Tu veux qu'on reste là tous les quatre ? Tu voulais que ça se voie qu'il y avait du monde."
    julian reflexion "Restez là si vous voulez entendre. Je ne vais pas vous demander de regarder la caméra."
    noam reflexion "Si elle répond pas, tu fais quoi ?"
    julian fatigue "Je vais remettre la chaise, Noam."
    stop music fadeout 1.5
    $ close_up("julian")
    julian neutre "Kami. C'est moi, Julian. Je m'adresse à toi comme à la responsable du Conclave, pas comme à la voix qui nous demande de faire taire nos tablettes quand elle a quelque chose à annoncer. Tu nous as fait venir ici. Il n'y a pas de magasin, pas de voisin, et je serais enchanté que tu me contredises, mais je ne vois aucun moyen de sortir nous approvisionner."
    julian colere "Le quatorze, tes systèmes ont déclaré la livraison conforme. Deux jours plus tard, le stockage était entièrement vide. Ce qu'on a pu gratter depuis, ça ne fait pas un repas. Notre prochaine livraison est prévue le vingt-et-un. Tu as fait des prévisions, je suppose. Alors montre-les-nous. Ou dis-nous où, dans ces prévisions, on était censés aller manger lorsque les étagères seraient vides."
    $ release_cam(t=.16)
    "Julian regarde le voyant. Je regarde le même, du coup. Il est fixe. Je me demande si ça change quand la caméra enregistre ou si on a tous pris l'habitude de fixer la mauvaise chose."
    pause .65
    call cutin("julian") from _call_devoures_j18_julian_camera
    julian agace "Ne nous réponds pas que tu as reçu le message. Tu es la seule personne ici qui puisse décider d'une livraison. Si tu ne dis rien, comment veux-tu qu'on le prenne ? Tu cherches à nous affamer, Kami ? Dis-le si c'est le cas. Je ne te demande même plus d'expliquer pourquoi."
    call reactions([("elen", "inquiet"), ("nyra", "reflexion"), ("mara", "neutre")]) from _call_devoures_j18_camera
    elen inquiet "Je crois qu'elle entend depuis les tables aussi. Enfin, c'est pas pour te dire de le refaire."
    mara raison "Il a fini, Elen. Laisse la chaise là."
    "Personne ne la reprend. Julian la tire vers lui et s'assied. Son dos est tourné à la caméra, maintenant."
    julian fatigue "Si vous voulez bien ne pas raconter que je me suis adressé à une ampoule, ça m'arrange. Je sais à quoi je viens de ressembler."
    nyra raison "Tu as posé une question. Laisse-lui le temps de ne pas répondre."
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
