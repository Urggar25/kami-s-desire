label devoures_j17:
    $ current_day = 17
    $ day_id = 17
    $ roadmap_set_current("day_devoures_17")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with fade
    "Quelqu'un passe devant ma porte en chaussons. Une seconde personne le rattrape. Je les entends se demander s'ils ont rêvé l'annonce d'hier. Je reste allongé jusqu'à ce qu'ils s'éloignent."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "agace", .14), ("ryn", "agace", .30), ("elen", "inquiet", .46), ("nyra", "raison", .64), ("noam", "fatigue", .82)], instant=True)
    "Elen a aligné des tasses sur le comptoir alors qu'il n'y a rien à servir dedans à part de l'eau. Mara prend celle qui a l'anse ébréchée."
    elen inquiet "Attends, pas celle-là. Je l'avais sortie pour la jeter."
    mara agace "Elle tient l'eau. J'en ai pas besoin pour décorer."
    elen reflexion "Oui mais si tu vas au lavabo, mets ton doigt de ce côté. C'est l'autre bord qui coupe. Je l'ai appris hier en essuyant."
    "Mara retourne la tasse. Elle passe le doigt sur le bord, juste à l'endroit qu'Elen lui a dit d'éviter."
    mara surpris "C'est pas l'anse, en fait ?"
    elen neutre "Si, aussi."
    "Mara repose la tasse. Ryn ne prend pas celle qu'Elen lui pousse."
    noam reflexion "T'as fait du thé ?"
    elen neutre "J'ai de l'eau chaude. Si tu veux, je peux te la servir dans la théière."
    mara agace "Ça ne va pas devenir du thé parce que tu changes de récipient."
    elen reflexion "Je sais bien ! Mais si on la laisse dedans, on pourra tous se resservir."
    noam neutre "Il reste des trucs qui sentent bon dans la cuisine. Les épices, par exemple."
    mara raison "Tu sais quoi ? Hier soir je suis rentrée chez moi et j'ai regardé une vidéo de quelqu'un qui mangeait des nouilles pendant vingt minutes. J'ai même regardé la pub à la fin."
    elen surpris "C'est possible de regarder quelqu'un manger des nouilles pendant vingt minutes ?"
    mara agace "Bah oui, je viens de te le dire."
    elen reflexion "Il mange lentement, ton monsieur."
    noam sourire "Et t'as regardé quoi comme pub ?"
    mara neutre "Des chaussures. Je les ai détestées. Ça m'a fait un bien fou de penser à autre chose pendant trente secondes."
    elen sourire "Tu me l'enverras ?"
    mara surpris "Les chaussures ?"
    elen neutre "Non, les nouilles."
    mara agace "Je vais te bloquer sur ma tablette."
    nyra raison "Ne passez pas la journée à regarder des gens manger. Vous allez vous rendre malades."
    noam reflexion "T'as regardé combien de vidéos de cafés, toi ?"
    nyra raison "Pardon ?"
    mara sourire "Ah, ah ! Elle a rien dit."
    nyra raison "J'ai regardé une vidéo. Elle portait sur une machine."
    noam sourire "Une machine à café."
    nyra neutre "Elle ne fonctionnait pas. Voilà, est-ce que c'est suffisamment divertissant pour vous ?"
    elen sourire "Elle a été réparée à la fin ?"
    nyra fatigue "Non."
    mara agace "Même la vidéo se fout de notre gueule."
    ryn colere "Le stockage est vide. J'ai vérifié les deux bacs au fond cette fois. Par contre quelqu'un a laissé un emballage dans la salle d'eau. On va continuer combien de temps à faire comme si les autres avaient rien planqué ?"
    call cutin("mara") from _call_devoures_j17_mara
    mara colere "Attends, Ryn. C'était le mien. Un emballage d'avant-hier. Je l'ai retrouvé dans ma poche et jeté en allant me laver. Tu veux aussi le nom de la poubelle ?"
    ryn agace "Je savais pas que c'était le tien."
    mara raison "Non, tu savais rien, tellement peu que t'as rameuté tout le monde pour le dire. Vas-y, fouille la poubelle. Tu trouveras peut-être mon dentifrice aussi."
    elen reflexion "Y a des gens qui commencent déjà à regarder qui prend un verre. J'ai vu Julian poser le sien quand Sael est entrée. Il pensait qu'on allait lui demander ce qu'il buvait."
    if devoures_public_stock > 0:
        nyra raison "Il y a [devoures_public_stock] petits paquets remis volontairement hier. Ce ne sont pas des repas pour douze personnes. Je veux qu'on les partage devant témoins, pas qu'on improvise un service. Ce que vous gardez dans vos chambres, je ne peux pas le compter à votre place."
    else:
        nyra raison "Il n'y a pas de nourriture publique à prendre ce matin, pas même un petit paquet. Je viens du stockage. Ce que vous gardez dans vos chambres, je ne peux pas le compter à votre place."
    ryn colere "Ça t'intéresse pas d'essayer ?"
    nyra raison "M'intéresser et ouvrir les portes, c'est deux choses différentes. On peut en parler, mais personne ne commence à passer de chambre en chambre."
    "Ryn ouvre la bouche. Il attend que Nyra le regarde de nouveau."
    ryn raison "Même si on frappe et qu'on nous dit d'entrer ?"
    nyra raison "Si ton voisin t'invite, tu entres pour le voir. Pas pour regarder sous son matelas. J'ai besoin que tu m'aides au frigo, pas que tu fasses la tournée des portes."
    $ wide_shot(t=.12)
    ryn agace "Et arrêtez de me dire que c'est normal. J'ai pas choisi de faire une semaine de jeûne avec des types qui me demandent si j'ai bien dormi."
    mara colere "On n'a pas choisi non plus de se faire insulter au réveil."
    ryn colere "Si t'as pas envie de m'écouter, tu sors."
    call cutin("mara") from _call_devoures17_mara_sortie
    mara colere "Essaie de me faire sortir."
    elen inquiet "Attendez... c'est pas la peine de..."
    nyra colere "Ryn. Mara. Ça suffit."
    ryn agace "Mais t'as compris ce que je demande, au moins ?"
    nyra raison "Oui. Tu veux des garanties que personne ne mange à ton insu. J'en ai pas. Et si tu passes ta journée à emmerder Mara, j'en aurai toujours pas."
    noam reflexion "Il faudrait savoir qui avait accès au stock. On était tous censés pouvoir se servir ?"
    nyra raison "Oui."
    mara raison "Voilà. Il y a douze suspects, dont deux qui aimeraient bien qu'on commence par les onze autres."
    ryn colere "Toi, par exemple."
    mara colere "Putain, mais t'es con !"
    call reactions([("elen","inquiet"),("noam","surpris"),("nyra","colere")]) from _call_devoures17_mara_depart
    "Elle part vers la sortie. Elen lui demande où elle va ; Mara ne lui répond pas."
    $ showGroup([("ryn","agace",.15),("elen","inquiet",.38),("nyra","raison",.63),("noam","fatigue",.83)], instant=True)
    elen inquiet "Vous allez lui parler après ?"
    ryn agace "Non."
    noam fatigue "On verra plus tard. Elle a besoin de souffler."
    nyra raison "Ce que j'aimerais, c'est qu'on organise le prochain ravitaillement avant de recommencer à s'accuser."
    ryn raison "Et moi j'aimerais que quelqu'un m'explique pourquoi on continue de compter des jours comme si on savait ce qui allait arriver."
    noam reflexion "Le prochain arrivage, on sait au moins comment le distribuer ? Parce que si j'arrive après les autres et qu'il manque déjà une caisse, on sera exactement là où on en est."
    $ showGroup([("ryn","agace"),("elen","inquiet"),("nyra","raison"),("noam","fatigue"),("mara","agace")], instant=True)
    "Mara revient récupérer sa tasse."
    mara agace "J'ai oublié mon truc. Continuez, je vous écoute pas."
    noam raison "T'as une idée pour le frigo ?"
    mara agace "Oui. Faites une liste. Je vais pas revenir tous les matins pour découvrir que les règles ont changé."
    mara raison "Note les retraits. Juste le nom, l'heure, la part. Pas de colonne pour 'raison de manger', sinon je jette votre tableau."
    elen neutre "J'ai des cartes de jeu dans ma chambre. On pourrait en donner une à tout le monde, puis la récupérer quand la personne prend sa part. Ah non, attendez, y a des dames en double, j'ai mélangé deux jeux."
    nyra raison "On prendra du papier. Garde tes cartes."
    ryn raison "Et qui empêche quelqu'un d'ouvrir le frigo entre deux services ?"
    "C'est la première fois depuis que je suis entré qu'il pose une question sans élever la voix. Elen ne range plus les tasses."
    nyra raison "Le verrou électronique mis hier est provisoire. Elias regarde si on peut ajouter un vrai cadenas sans abîmer la porte. On ne décide rien pour les chambres. Pour le frigo, on met quelqu'un devant à l'ouverture, et on note ce qui sort."
    mara reflexion "On verra surtout qui tiendra le papier quand tu seras pas là."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_maintenance at adaptive_fullscreen with dissolve
    play music audio.music_comedy_02 fadein .8 if_changed
    $ showGroup([("elias", "reflexion", .27), ("noam", "neutre", .69)], instant=True)
    "Elias a installé le verrou sur son établi."
    elias reflexion "J'ai un vieux verrou, là. J'ai testé le cylindre. Le truc qui m'embête, c'est de le faire tenir sur la poignée. Alors je lui fais un corps qui va autour, comme ça je perce rien."
    noam surpris "Tu veux fermer le frigo ou l'attacher au mur ?"
    elias surpris "Les deux plaques sont empruntées, je te les ai pas mises ensemble encore. C'est... Oui, ça va être gros. Si tu veux faire plus élégant, j'ai une boîte de trombones."
    "Je m'accoude à l'établi et déplace une pièce qu'Elias venait d'aligner."
    elias agace "Ton bras. Euh, je veux dire... tu peux le mettre où tu veux sauf ici. J'ai marqué l'endroit au feutre mais ça s'enlève avec le coude, apparemment."
    "Il me tend deux pièces et retient la petite du bout de l'index quand je m'apprête à toutes les prendre."
    elias raison "Celle-là on la laisse. Elle fait le bruit qu'il faut, mais elle rentre pas complètement. J'ai failli la prendre moi-même au début."
    noam reflexion "T'as appris ça où, au juste ?"
    elias neutre "J'ai commencé parce que je démontais les trucs que mon père jetait. Il avait un tiroir pour ce qu'il voulait réparer et un autre pour ce que j'avais réparé."
    noam sourire "Et il utilisait le deuxième ?"
    elias reflexion "Il fallait souvent qu'il rachète le truc. J'avais huit ans."
    noam surpris "Ah. Je m'imaginais que c'était il y a deux ou trois ans."
    elias agace "Merci, c'est gentil."
    noam neutre "C'était quoi ta pire réparation ?"
    elias reflexion "Une horloge. Elle allait à peu près deux fois plus vite que prévu. J'ai cru qu'en enlevant une aiguille ça ralentirait le mécanisme."
    noam surpris "Laquelle ?"
    elias agace "C'est ça qui t'intéresse ?"
    noam sourire "Oui."
    elias neutre "Celle des minutes."
    noam sourire "Mais t'avais une heure toutes les trente minutes et aucun moyen de le savoir !"
    elias sourire "J'étais très fier. Je l'ai mise dans le salon. Ma mère a cru qu'on allait être en retard et elle a commencé à nous engueuler alors qu'elle était en avance."
    noam sourire "T'as mis combien de temps à lui expliquer ?"
    elias neutre "J'ai attendu qu'elle sorte."
    noam agace "T'es pas croyable."
    elias sourire "Tu me demandes mes erreurs et après tu m'engueules quand je te les raconte."
    "Kael entre dans l'atelier."
    $ showGroup([("elias","reflexion",.18),("noam","neutre",.47),("kael","neutre",.8)], instant=True)
    kael neutre "Vous avez bientôt fini ?"
    elias agace "Si tu viens me demander de te réparer encore un truc, je te le fais payer en nature."
    kael sourire "Je venais chercher un tournevis. Mais si t'as besoin d'une pièce d'identité ou d'un rein, on peut s'arranger."
    noam neutre "Pour quoi faire, le tournevis ?"
    kael reflexion "Le bouton de la manette du salon reste coincé. Ça fait deux jours que j'appuie dessus comme un idiot."
    elias raison "Tu l'as ouverte ?"
    kael neutre "J'ai tenté."
    elias agace "Tu l'as cassée."
    kael sourire "J'ai tenté de l'ouvrir."
    elias agace "Tu l'as cassée, Kael."
    kael neutre "Oui."
    "Elias pose son matériel et désigne un bac."
    elias raison "Tu mets tout là-dedans. Même ce que tu crois être décoratif. Surtout ce que tu crois être décoratif."
    kael neutre "Je l'ai laissée au salon. Je reviens."
    noam sourire "Tu vas lui refaire sa manette ?"
    elias fatigue "Bien sûr. Je vais pas passer quatre jours à l'entendre appuyer sur un bouton qui marche pas. C'est moi qui vais finir par en manger les morceaux."
    kael sourire "Je t'aime, Elias."
    elias agace "Casse-toi."
    $ showGroup([("elias","reflexion",.27),("noam","neutre",.69)], instant=True)
    noam neutre "Je peux faire quelque chose, là ?"
    elias raison "Oui. Reste à côté, je vais te montrer."
    menu:
        "Aider Elias à essayer le montage.":
            noam reflexion "Dis-moi ce que je tiens. Je vais pas toucher à ce que tu viens d'aligner."
            elias raison "Tiens le corps, avec les deux mains. Voilà. Quand je tire, penche-le pas. Faut savoir si ça bloque à plat, sinon on va croire que ça marche et tu vas devoir te coucher par terre chaque fois que tu l'ouvres."
            "Elias me pousse sa petite feuille de contrôle. Il y a trois séries de repères qu'il a dessinées au feutre, sur le bord."
            elias raison "Tu me dis si c'est dans le bon ordre et je m'occupe de tester. C'est plus simple à deux, sinon j'arrête pas de regarder la même chose."
            call devoures_lock_calibration from _call_devoures_lock_calibration
            if _return:
                elias sourire "Les trois ? Attends, t'as été plus vite que moi. Bon. Ne sois pas fier, j'ai écrit les repères à l'envers au début."
                noam sourire "Je me disais bien qu'ils avaient l'air bizarres."
            else:
                elias neutre "Pas grave. Laisse la feuille près de moi, je vais refaire le contrôle."
                "Je la pose sous le bord de la serviette pour pas qu'elle tombe."
            "Il tire deux fois. La deuxième, une des pièces quitte la serviette et atterrit sous son pied. Il ne me demande pas d'essayer une troisième fois avant de l'avoir changée."
            elias sourire "Ça y est. Lâche maintenant. Mais pose-le, le lâche pas vraiment."
        "Préparer le comptage pendant qu'Elias termine.":
            noam raison "Finis de l'ajuster. Je vais mettre les noms au propre avant que quelqu'un nous ramène un classeur."
            "J'écris douze noms. Le mien est en premier parce que je l'ai tapé sans réfléchir. Je le redescends entre Nyra et Ryn. L'ordre n'a pas d'importance, sauf que quelqu'un va lui en donner."
            elias sourire "Relève la tête une seconde. Ça tient. Et j'avais raison : le gros a meilleur style. Regarde-le de loin, là."
    "Le cadenas est énorme. Elias a de la poussière sur la joue."
    noam sourire "Attends, bouge pas. Non, l'autre côté. Laisse tomber. On va dire que ça fait atelier."
    elias fatigue "Merci, hein. J'avais presque oublié qu'on avait un miroir en haut."
    "Il me fait signe d'arrêter de bouger la serviette. Il fait jouer la clé et se tait d'un coup, comme s'il avait entendu une chose qu'il attendait depuis une heure."
    stop music fadeout .5
    play sound "audio/sfx_metal_clank.mp3" volume .24
    pause .4
    $ close_up("elias", t=.11)
    elias sourire "Là, oui. T'as entendu ? Ça, c'est fermé."
    "Elle est petite, la clé. Il ouvre, ferme et me montre un point qui accroche un peu au passage."
    $ release_cam(t=.16)
    elias raison "Tu forces pas là. Si elle coince, tu remets le cadenas droit avec l'autre main. Attends que Nyra soit là pour la prendre."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    play sound "audio/sfx_metal_clank.mp3" volume .38
    $ hideGroup()
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    if devoures_public_stock > 0:
        "Le cadenas produit un bruit sourd quand Elias l'accroche au frigo. Tout le monde s'arrête pour l'écouter. Il y a quelques paquets à l'intérieur, pas de quoi improviser un repas."
    else:
        "Le cadenas produit un bruit sourd quand Elias l'accroche au frigo. Tout le monde s'arrête pour l'écouter, alors que le frigo est vide."
    nyra raison "Elias, combien de clés ?"
    elias raison "Une. J'ai récupéré le cylindre avec celle-là. Y a pas de double dans la boîte. S'il faut y toucher de nouveau, il faut que je le démonte."
    nyra raison "Il nous faudra une personne pour la conserver. Je ne veux pas d'une clé qui circule de poche en poche."
    mara reflexion "Elias l'a fabriquée, pourquoi il la garde pas ?"
    elias surpris "Ah non, hein. J'ai accepté de fabriquer le cadenas, pas de gérer les douze personnes qui vont venir me voir."
    mara raison "Tu crois que quelqu'un d'autre va être content de le faire ?"
    elias agace "Je l'ai passé à l'étau une heure, je veux pas passer les prochaines nuits à côté du frigo."
    noam reflexion "On peut la mettre dans un endroit que tout le monde connaît."
    nyra raison "On est en train d'installer un verrou pour éviter que quelqu'un ouvre le frigo sans témoin. Si on laisse la clé à côté, il ne sert à rien."
    noam agace "Pas à côté ! Dans un endroit qui..."
    mara neutre "Qui ferme à clé ?"
    noam fatigue "Oui, bon. D'accord."
    elias sourire "J'en fabrique un deuxième ?"
    nyra raison "Non. Je vous en prie, non."
    nyra raison "Alors Noam la prend. Il fera les ouvertures avec un témoin. Si on doit changer de personne, ça se décide devant tout le monde."
    call reactions([("noam", "surpris"), ("mara", "reflexion"), ("elias", "inquiet")]) from _call_devoures_j17_key_handoff
    noam surpris "Pourquoi moi ?"
    nyra raison "Tu as fait le relevé hier. Personne n'a contesté les quantités. Et je ne tiens pas à être à la fois celle qui dit quand on ouvre et celle qui tient la clé."
    mara reflexion "Je veux pouvoir dire non plus tard. Pas qu'on me ressorte que j'étais là et que j'ai rien dit."
    noam raison "Je veux pouvoir la rendre plus tard aussi. S'il y a un problème, tu me demandes pas de dormir devant le frigo."
    nyra raison "Non. Si tu veux la rendre, tu viens me voir et on fait le changement ici. Je te demande de ne pas la filer en douce à quelqu'un."
    mara raison "Et si j'ai besoin de l'ouvrir quand t'es en train de dormir ?"
    noam neutre "Tu me réveilles, j'imagine."
    mara agace "Je frappe fort."
    noam agace "Tu frappes normalement. Je dors pas dans une autre dimension."
    elias neutre "On devrait lui faire un badge. Avec écrit « chef des frigos »."
    nyra raison "Je ne veux pas de chef des frigos. Il n'a aucun pouvoir sur la quantité distribuée."
    noam reflexion "J'espère que les autres vont faire la différence."
    mara raison "Ryn, non. Tu vas lui montrer que tu l'as, et il va te demander pourquoi lui ne l'a pas."
    elias raison "Je veux qu'on lui explique que si on perd la clé, on est dans la merde. Ça évitera qu'il la prenne pour la cacher."
    nyra raison "Je vais lui parler moi-même. Noam, ne transforme pas ça en faveur personnelle. Personne n'a à te remercier pour pouvoir manger."
    noam raison "J'ai compris."
    mara neutre "Tu peux refuser, tu sais."
    noam reflexion "Ouais, je sais. Mais si c'est pas moi, ça sera qui ?"
    "J'accepte. Elias la pose sur le bord du comptoir au lieu de me la mettre dans la main. Elle glisse et j'ai juste le temps de l'arrêter du bout du pouce."
    if devoures_public_stock > 0:
        "Elen apporte le carnet de la veille. Sael et elle partagent les petits paquets réquisitionnés avec ceux qui en ont besoin, devant Nyra et moi. Chacun en reçoit une bouchée ou deux, parfois rien de plus. Le frigo se retrouve vide."
        $ devoures_public_stock = 0
    mara neutre "Bon. Je vais prévenir les autres. Ne perds pas cette saloperie."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ hideGroup()
    $ showGroup([("noam","neutre",.34),("kael","neutre",.68)], instant=True)
    "Kael me rattrape alors que je m'apprête à fermer ma porte."
    kael reflexion "T'as deux minutes ? J'ai laissé Elias travailler. Il m'a interdit de rentrer dans l'atelier jusqu'à nouvel ordre."
    noam sourire "Tu lui as rapporté la manette en pièces ?"
    kael neutre "En fait, il y en avait plus que ce que j'avais dit."
    noam agace "Kael..."
    kael sourire "J'avais oublié les vis. C'est pas grave, il a réussi à retrouver où elles allaient en me regardant comme s'il voulait que je meure."
    noam neutre "Un jour tu vas lui faire péter un câble."
    kael reflexion "C'est pour ça que je viens te voir. On pourrait faire une partie quand il aura fini. Un truc à quatre, si on trouve des gens."
    noam fatigue "Je suis pas sûr d'avoir envie de faire des jeux de course aujourd'hui."
    kael neutre "Moi non plus. Enfin, si. J'ai passé une heure à me demander ce que j'allais manger. Je voudrais bien passer une heure à me demander pourquoi Mara me rentre dedans dans un virage."
    noam reflexion "Et tu veux la faire jouer ?"
    kael sourire "Évidemment. Elle est persuadée qu'il y a un bouton pour klaxonner. Elle l'a cherché toute la partie."
    noam sourire "Et il y en a un ?"
    kael neutre "Non. Je lui ai dit qu'elle l'avait désactivé dans les options."
    noam agace "Mais t'es vraiment un salaud."
    kael sourire "Tu verras quand tu joueras contre elle. Bon, demain, ou après. Je te dirai quand j'aurai la manette."
    noam neutre "D'accord. Mais tu lui diras pour le klaxon."
    kael sourire "Pas avant de gagner."
    "Il me laisse enfin fermer."
    $ hideGroup()
    "Dans ma chambre, j'essaie la clé dans la poche de ma veste. Puis dans la petite poche de mon pantalon. Chaque fois que je m'assieds, je la sens quelque part."
    if devoures_provisions > 0:
        "J'ouvre le tiroir. Je peux manger un des paquets sans que personne le sache. Hier encore, j'aurais pas pensé à cette partie-là de la phrase."
        menu:
            "Manger un des petits paquets.":
                $ devoures_provisions -= 1
                "Je mange assis au bord du lit. Au début je prends mon temps. Les deux dernières bouchées, je les avale d'un coup, et je regrette de ne pas les avoir gardées."
            "Ranger le sac pour demain.":
                "Je repousse le sac au fond du tiroir. Un des sachets se coince. Je ferme quand même, puis je reviens pour le dégager sans le déchirer."
    else:
        "Mon tiroir est vide. J'ai remis tous les petits paquets hier. Ça ne les a pas transformés en repas, mais au moins je n'ai plus à surveiller le sac."
    $ current_period = "Nuit"
    "J'entends encore des pas avant de m'endormir. Cette fois, quand ils s'arrêtent, je mets la main sur ma poche."
    call devoures_day_end(17) from _call_devoures_day_end_j17
    jump devoures_j18
    # Durée minimale des répliques communes : environ 6m50 (2,5 s/réplique).
