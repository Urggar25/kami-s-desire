label devoures_j26:
    $ current_day = 26
    $ day_id = 26
    $ roadmap_set_current("day_devoures_26")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je retrouve un petit morceau de papier coincé dans la doublure du sac. C'est une partie de l'emballage avec le mot « salé » écrit dessus. Je le retourne pour vérifier si c'est tout ce qu'il dit. C'est tout. J'avais gardé le sac sur le bureau parce que je pensais trouver une raison à sa présence."
    "Je voudrais le jeter. Je le replie et je le range sous les chaussettes d'Iris. Je sais que je vais le ressortir pour vérifier un détail qui a rien à voir."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 0.8 volume 0.58
    $ showGroup([("ryn","inquiet"),("elias","fatigue"),("lysa","blase"),("noam","fatigue"),("tomas","raison")], instant=True)
    "Il y a deux chaises contre le réfrigérateur. Ryn en a mis une de côté pour qu'Elias puisse s'asseoir sans prendre celle de la garde. Le cadenas, lui, n'a pas bougé."
    elias fatigue "Une chaise vide devant un frigo vide. Fallait faire un panneau."
    lysa blase "On peut te faire un deuxième panneau pour dire que c'est toi qui as dit ça. On a presque plus de papier, mais je suis sûre qu'on trouvera un coin."
    ryn agace "Noam, montre-moi la clé."
    noam reflexion "Pourquoi ?"
    ryn inquiet "Parce qu'on m'a demandé où elle était. J'ai dit que t'étais censé l'avoir, et le gars m'a répondu « censé ». Il avait raison, j'en sais rien. Moi, ce matin, j'ai envie de vérifier un truc et d'avoir une réponse."
    noam fatigue "Elle est dans ma poche. C'est bien moi qui l'ai. Regarde."
    stop music fadeout 0.4
    play sound "audio/sfx_metal_clank.mp3"
    "Je rate le bord de ma poche. La clé tombe et glisse sous la chaise. Ryn se baisse avant moi ; le pied de Tomas a déjà poussé la chaise vers l'arrière."
    pause 0.65
    $ close_up("ryn")
    ryn colere "Quoi ? Je la ramasse ! Qu'est-ce que tu crois que je vais en faire ?"
    tomas inquiet "J'ai bougé la chaise. C'est tout. Elle était sur ton pied."
    "Elle ne l'était pas. Je vois Tomas le comprendre en même temps que moi. Ryn se redresse et ouvre la main. Je reprends la clé."
    play music audio.music_suspicion fadein 1.0 volume 0.44
    "Je la remets dans ma poche. Deux autres personnes suivent le mouvement des yeux."
    tomas raison "On essaie de résoudre la mauvaise question. Il y a un cadenas parce qu'on voulait empêcher une perte. Il ne décide pas à la place du groupe. On peut en faire ce qu'on veut quand les cartons arrivent."
    ryn colere "C'est ça, le truc. J'ai entendu que deux personnes voulaient attendre au sas et pas nous laisser rentrer. Tu crois qu'il faut combien de temps pour décider qu'ils nous doivent rien quand ils sont derrière une porte avec toute la livraison ?"
    elias fatigue "J'allais proposer un tour dans le couloir juste à côté pour qu'on n'ait pas à faire le même trajet jusqu'au dortoir quand quelqu'un a besoin d'eau. On m'a demandé si c'était pour créer ma propre garde."
    lysa raison "Tu l'as appelé comment ?"
    elias agace "Je l'ai pas appelé. J'ai dit « je peux mettre une chaise là ». Je l'ai montré avec mon doigt."
    if devoures_j25_witness:
        elias fatigue "Et Julian a frappé à ma porte après. Je lui ai dit qu'il pouvait revenir sans son registre. Il est revenu sans son registre, c'est déjà mieux qu'hier."
    else:
        elias fatigue "Il y a plus la feuille sur la table. Je l'ai cherchée avant de me rappeler que si je la trouvais j'allais pas réussir à m'empêcher de la lire. Je suis content de pas l'avoir trouvée."
    "Tomas prend la deuxième chaise, la tourne et s'assied à cheval dessus. Ryn va lui dire quelque chose, puis s'assoit comme lui."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 0.7 volume 0.56
    $ showGroup([("mara","agace"),("nyra","raison"),("julian","determine"),("sael","fatigue"),("kael","raison"),("noam","reflexion"),("elen","triste")], instant=True)
    "Elen a apporté elle-même un verre. Avant de s'asseoir elle demande s'il doit rester à une place précise. Mara lui répond que non. Elle commence à enlever le sien de la table, se rend compte de ce qu'elle vient de faire et le repose."
    nyra raison "Je vais dire qui m'a parlé, pas qui a raison. Une équipe veut être seule au sas jusqu'au transfert. Une autre veut que les gens entrent par deux, sans clé commune. Ce n'est pas ce qu'on avait décidé quand il restait de la nourriture."
    julian determine "Nous avions décidé de préparer une distribution. Nous n'avions pas décidé ce qui arriverait si deux personnes se disputaient un carton et qu'une troisième se blessait pour les séparer. Il faut une personne qui puisse dire « stop » et être entendue."
    mara agace "J'ai entendu deux personnes dire « stop » depuis que je suis là, Julian. Une fois c'était parce qu'il y avait un bruit pendant la nuit, l'autre parce que quelqu'un s'asseyait à l'endroit où il s'était assis hier."
    kael raison "T'as quelqu'un en tête, pour faire ça ? Toi, peut-être ?"
    julian fatigue "Pas moi. J'ai essayé. Hier j'ai demandé à un type épuisé de se justifier devant moi et je m'en suis rendu compte deux heures après. Ne me faites pas répéter ça encore une fois."
    noam inquiet "Alors qui ?"
    julian neutre "Toi. Vous avez donné la clé à Noam. Tout le monde s'en souvient, même ceux qui ont oublié à qui ils ont demandé de surveiller la porte."
    "Je n'ai jamais aimé les objets lourds dans mes poches. Je vérifie la clé sans la sortir, juste en appuyant dessus du bout du doigt."
    if devoures_choice == "manger":
        noam culpabilite "T'es conscient que tu viens de me choisir, moi ? Je veux dire, tu n'as pas oublié ce que je vous ai dit ?"
        julian neutre "Non. Je crois qu'il vaut mieux que personne ici n'oublie ce qu'il peut accepter de faire s'il a faim. Ça veut pas dire que tu dois diriger. Ça veut dire que je n'ai pas envie de choisir quelqu'un parce qu'il a été absent au bon moment."
    elif devoures_choice == "proteger":
        noam hesitation "La dernière fois que j'ai décidé à quel moment je devais dire quelque chose, il m'a fallu attendre le lendemain."
        nyra raison "On peut te confier une clé sans te confier l'heure à laquelle les autres ont le droit de parler. À condition que tu fasses la différence."
    else:
        noam hesitation "J'ai parlé d'Elen devant tout le monde parce que je pensais que quelqu'un devait le dire. J'avais pas pensé à ce que vous alliez lui demander après."
        elen triste "Moi non plus. Enfin, moi, je réfléchissais surtout à comment rentrer dans ma chambre sans que tout le monde me voie."
    call reactions([("nyra","inquiet"),("mara","mefiant"),("kael","fatigue")]) from _call_devoures_26_reactions
    "Sael pose les mains sur ses genoux pour se lever. Elle reste finalement assise."
    sael raison "Le premier jour où j'ai dû demander qu'on donne quelque chose à manger à des gens de Limen, j'étais censée venir avec un nombre et aucun nom. J'ai fait ça. Quand je suis retournée vérifier, il y en avait un de moins à table et je ne savais pas lequel. Je veux bien qu'on réfléchisse avant de refaire ça."
    elen triste "Est-ce que je pourrai en prendre, quand ça arrivera ? Je peux attendre après les autres. Je vais pas vous demander de venir me chercher."
    stop music fadeout 0.55
    $ close_up("elen")
    pause 0.75
    "Personne ne se précipite pour répondre. Un instant, j'attends que Nyra donne son avis. Je réalise qu'Elen m'a posé la question à moi."
    jump devoures_j26_policy

label devoures_j26_policy:
    $ roadmap_set_current("devoures_policy_j26")
    $ kd_ending_checkpoint("devoures_j26")
    menu (screen="critical_choice", noam_expr="hesitation"):
        "Tenir une distribution commune, sans sanction ni listes personnelles.":
            $ devoures_policy = "collectif"
            noam determine "Oui. Même portion que tout le monde. On compte avant d'ouvrir, à plusieurs. Si quelqu'un prend trop, on lui dit pourquoi ça pose un problème. On lui retire pas le repas suivant."
            nyra raison "Je m'engage à compter avec toi. Je veux qu'une troisième personne puisse refaire le calcul, pas seulement dire qu'elle nous a vus le faire."
            mara raison "Et si je suis pas d'accord, tu recommences avec moi ? Pas besoin de me montrer où est la porte."
            noam fatigue "Ouais. Si tu fais pas semblant d'être en désaccord juste pour m'empêcher de finir."
            mara fatigue "J'ai pas la force de faire semblant."
            "Quand Elen demande s'il faut qu'elle signe quelque chose, j'ai du mal à lui expliquer qu'il ne faut rien signer."
            "Je pose la clé sur la table. Je ne la donne à personne ; je la laisse là le temps que Nyra me demande comment on s'y prendra pour faire entrer quelqu'un qu'on a oublié. Quand je la reprends, Elen n'a toujours pas bougé son verre."
        "Donner à la garde le pouvoir de contrôler les accès et d'exclure.":
            $ devoures_policy = "autorite"
            noam determine "Tu pourras en prendre. Mais une seule file, un contrôle, et ceux qui décident de passer outre attendent dehors. On note les noms. S'il faut refuser l'accès, je le ferai moi."
            sael inquiet "Attendre dehors jusqu'à quand ?"
            noam raison "Jusqu'à ce que le reste soit fait. Après je verrai. Je veux pas me retrouver à courir dans le couloir pendant que trois personnes essaient de reprendre un carton."
            nyra inquiet "Tu dis « je verrai ». Dis-le devant Elen, pas à côté d'elle."
            "Je répète exactement la phrase. Je la regarde quand je la dis, et je remarque que la seule chose qui a changé, c'est que j'ai parlé moins fort."
            "Julian pousse de la pointe du pied une chaise vers la porte. Elle accroche le tapis. Elen attend qu'il recommence et s'aperçoit qu'il a réussi : elle devra demander à quelqu'un de la déplacer pour sortir."
            elen fatigue "Enlève-la. Maintenant. Je t'en prie."
            "Julian baisse les yeux, puis la range contre le mur. Je n'aurais pas eu besoin qu'elle le demande si c'était arrivé hier."
        "Quitter leur garde et organiser l'entraide dans le dortoir.":
            $ devoures_policy = "rupture"
            noam fatigue "Je ne ferai pas la garde devant la porte. Je resterai dans le dortoir avec qui veut. Je peux t'apporter ta part si on en reçoit. Sinon, je viendrai te le dire et je resterai un moment, si tu préfères."
            julian agace "Tu quittes le groupe en emportant une clé que le groupe t'a donnée ?"
            noam raison "Non. Nyra, prends-la. Tu sais à quoi elle sert. Tu as pas à me laisser m'en servir pour vous obliger à m'écouter."
            nyra raison "Je la garde pour le réfrigérateur, pas pour décider qui passe la porte du sas. Reviens me le dire si tu m'entends prétendre autre chose."
            "Elle tend la main. J'ai beau l'avoir sortie moi-même de ma poche, il me faut un moment pour arriver à la lâcher."
    $ roadmap_complete("devoures_policy_j26")
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 0.7
    "Je recommence à écrire la date sur le bout de papier, mais l'encre prend mal sur l'emballage. J'appuie, la pointe perce, et je passe de l'autre côté avec le stylo. Il reste un jour entier avant qu'on puisse aller au sas."
    think "Je compte plus le 28. Je compte le 27."
    call devoures_day_end(26) from _call_devoures_end_26
    jump devoures_j27
    # Durée estimée : 7 à 9 minutes.
