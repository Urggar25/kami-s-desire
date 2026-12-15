label devoures_j26:
    $ current_day = 26
    $ day_id = 26
    $ roadmap_set_current("day_devoures_26")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je retrouve un petit morceau de papier coincé dans la doublure du sac. C'est une partie de l'emballage avec le mot « salé » écrit dessus. Je le retourne pour vérifier si c'est tout ce qu'il dit. C'est tout. J'avais gardé le sac sur le bureau parce que je pensais trouver une raison à sa présence."
    "Je voudrais le jeter. Je le replie et je le range avec mes affaires. Je sais que je vais le ressortir pour vérifier un détail qui a rien à voir."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 0.8 volume 0.58
    $ showGroup([("ryn","inquiet"),("elias","fatigue"),("lysa","blase"),("noam","fatigue"),("tomas","raison")], instant=True)
    "Il y a deux chaises contre le réfrigérateur. Ryn en a mis une de côté pour qu'Elias puisse s'asseoir sans prendre celle de la garde. Le cadenas, lui, n'a pas bougé."
    elias fatigue "Une chaise vide devant un frigo vide. Fallait faire un panneau."
    lysa blase "On peut te faire un deuxième panneau pour dire que c'est toi qui as dit ça. On a presque plus de papier, mais je suis sûre qu'on trouvera un coin."
    lysa blase "J'ai vu Julian hier. Il a fait un truc magnifique : il m'a demandé de signer une feuille sur laquelle il avait écrit mon nom de travers."
    elias fatigue "Tu l'as signée ?"
    lysa neutre "J'ai corrigé mon nom. Il m'a expliqué que c'était une modification non autorisée."
    noam fatigue "C'était la feuille des tours ?"
    lysa raison "Non, une autre. Il commence à en avoir plusieurs. Je sais même pas pourquoi il continue de les faire à la main."
    tomas reflexion "Parce qu'on ne peut pas laisser une tablette commune sans surveillance et qu'on n'a pas tous le même accès aux fichiers."
    lysa blase "Et voilà pourquoi on ne devrait jamais te poser de question."
    elias neutre "Moi, j'aimerais qu'on lui donne un bloc-notes avec des pages qui se déchirent mal. Ça l'occuperait."
    ryn agace "Vous avez fini ? Y a des gens qui attendent de savoir où ils doivent se mettre."
    noam raison "Qui t'a demandé ça ?"
    ryn fatigue "Deux personnes depuis ce matin. On m'a demandé si le sas serait accessible à tout le monde, puis si j'étais chargé de la sécurité. J'ai dit non. On m'a demandé qui l'était."
    tomas raison "Personne, officiellement."
    ryn colere "Bah dites-le aux autres ! Ils me demandent à moi de répondre parce que je suis devant le frigo."
    lysa raison "Tu pourrais aussi quitter le frigo."
    ryn agace "Et laisser quelqu'un s'y installer à ma place ?"
    elias fatigue "Il est VIDE, Ryn."
    ryn colere "Il était vide le vingt et un aussi ! Ça t'a rassuré ?"
    pause .4
    noam fatigue "Bon. Qu'est-ce que tu veux savoir ?"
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
    tomas raison "On peut demander à deux personnes d'être présentes sans leur donner le droit d'empêcher les autres d'entrer."
    ryn colere "Et quand ça va partir en vrille, tu leur dis quoi ? De demander poliment aux gens de pas prendre les caisses ?"
    tomas raison "Je leur dis de nous appeler. Ce n'est pas forcément un problème qu'on règle mieux tout seul."
    ryn agace "T'as toujours une solution qui nécessite que tout le monde soit d'accord."
    tomas colere "Non ! J'ai une solution qui nécessite que tu ne décides pas tout seul !"
    $ close_up("ryn")
    ryn colere "Je décide quoi, Tomas ? Que je vais boire un verre ? Que j'ai envie de dormir ? Donne-moi un exemple."
    $ release_cam(t=.16)
    noam raison "Arrête. On va pas refaire le vote du vingt-quatre."
    ryn fatigue "C'est lui qui..."
    lysa raison "Non. C'est toi qui as commencé."
    "Ryn se détourne."
    elias fatigue "J'ai envie de vous montrer un truc. Vous pouvez me promettre de ne pas vous disputer dessus ?"
    tomas reflexion "Ça dépend du truc."
    elias neutre "Bon, je garde le dessin."
    lysa blase "Mais montre !"
    "Il nous présente un plan de la cafétéria. Au milieu, un petit carré porte le nom de Ryn."
    ryn agace "C'est quoi, ça ?"
    elias sourire "Ta chaise."
    ryn agace "Pourquoi elle est plus grosse que la table ?"
    elias fatigue "Parce que j'ai pas fait le plan à l'échelle, putain."
    noam sourire "T'as encore fait le coup de la porte de trois millimètres."
    elias sourire "Toi, je t'ai raconté trop de trucs."
    tomas neutre "On peut utiliser le plan. Si on indique les zones où on pose les caisses, il y aura moins de gens dans le passage."
    ryn fatigue "Ouais. Fais ça."
    lysa neutre "Et garde la chaise de Ryn, j'y tiens."
    ryn agace "Vous êtes vraiment chiants."
    if devoures_j25_witness:
        elias fatigue "Et Julian a frappé à ma porte après. Je lui ai dit qu'il pouvait revenir sans son registre. Il est revenu sans son registre, c'est déjà mieux qu'hier."
    else:
        elias fatigue "Il y a plus la feuille sur la table. Je l'ai cherchée avant de me rappeler que si je la trouvais j'allais pas réussir à m'empêcher de la lire. Je suis content de pas l'avoir trouvée."
    "Ryn ne reparle plus du vote."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 0.7 volume 0.56
    $ showGroup([("mara","agace"),("nyra","raison"),("julian","determine"),("sael","fatigue"),("kael","raison"),("noam","reflexion"),("elen","triste")], instant=True)
    "Elen a apporté elle-même un verre. Avant de s'asseoir elle demande s'il doit rester à une place précise. Mara lui répond que non. Elle commence à enlever le sien de la table, se rend compte de ce qu'elle vient de faire et le repose."
    kael fatigue "Avant qu'on commence, j'aimerais savoir si c'est une réunion ou si on va m'annoncer un règlement qu'on a déjà écrit."
    nyra raison "Une réunion. J'ai demandé aux gens qui m'ont parlé de venir ici."
    mara raison "Et moi je suis venue parce que Julian m'a dit que si je venais pas, je pourrais pas me plaindre après."
    julian agace "J'ai dit que tu ne pourrais pas prétendre avoir participé au débat !"
    mara agace "C'est bien ce que je viens de dire."
    sael fatigue "Il faut arrêter de faire passer des messages par trois personnes différentes. On perd déjà la moitié des mots au deuxième."
    elen triste "Moi, j'avais pas reçu le message. Sael m'a dit de venir."
    kael raison "Voilà. On est sept. On va décider quoi pour les quatre autres ?"
    nyra raison "Rien qui les oblige à tenir un poste. Et s'ils veulent contester ce qui est proposé, ils viendront le faire."
    julian determine "Je voudrais vous présenter une expérience très simple. Imaginez que nous soyons demain matin, devant une livraison..."
    mara agace "J'y pense depuis une semaine, Julian."
    julian agace "Merci, Mara. Imaginez que l'un d'entre nous ouvre la caisse et parte avec une portion de plus."
    kael raison "On l'appelle. On lui demande de la rendre."
    julian reflexion "Et s'il refuse ?"
    kael fatigue "Alors je vais pas te dire que je sais ce qu'on fera. Ça dépendra de qui c'est, de ce qu'il a pris, de pourquoi."
    julian determine "Voilà précisément ce que je veux éviter ! Qu'une personne ait le droit de prendre davantage parce que vous la trouvez sympathique."
    sael raison "Tu confonds une règle identique pour tout le monde et la façon de traiter une personne qui ne la respecte pas."
    mara raison "Si Elen prend deux paquets et qu'elle en apporte un à quelqu'un qui arrive pas à descendre, tu vas lui en reprendre un ?"
    elen inquiet "Je peux demander avant. Je le ferai."
    mara fatigue "C'était pas contre toi, Elen."
    julian fatigue "Je veux qu'on sache à qui s'adresser. Rien de plus."
    nyra raison "Ce que tu proposes est plus large que ça. Quelqu'un qui tranche, c'est quelqu'un à qui les autres doivent obéir."
    kael raison "Et qui a le droit de lui dire non ?"
    julian agace "Je n'ai pas encore donné de nom !"
    noam reflexion "Mais t'as déjà décidé qu'il en faudrait un."
    nyra raison "Je vais dire qui m'a parlé, pas qui a raison. Une équipe veut être seule au sas jusqu'au transfert. Une autre veut que les gens entrent par deux, sans clé commune. Ce n'est pas ce qu'on avait décidé quand il restait de la nourriture."
    julian determine "Nous avions décidé de préparer une distribution. Nous n'avions pas décidé ce qui arriverait si deux personnes se disputaient un carton et qu'une troisième se blessait pour les séparer. Il faut une personne qui puisse dire « stop » et être entendue."
    mara agace "J'ai entendu deux personnes dire « stop » depuis que je suis là, Julian. Une fois c'était parce qu'il y avait un bruit pendant la nuit, l'autre parce que quelqu'un s'asseyait à l'endroit où il s'était assis hier."
    kael raison "T'as quelqu'un en tête, pour faire ça ? Toi, peut-être ?"
    julian fatigue "Pas moi. J'ai essayé. Hier j'ai demandé à un type épuisé de se justifier devant moi et je m'en suis rendu compte deux heures après. Ne me faites pas répéter ça encore une fois."
    noam inquiet "Alors qui ?"
    julian neutre "Toi. Vous avez donné la clé à Noam. Tout le monde s'en souvient, même ceux qui ont oublié à qui ils ont demandé de surveiller la porte."
    "Je n'ai jamais aimé les objets lourds dans mes poches. Je vérifie la clé sans la sortir, juste en appuyant dessus du bout du doigt."
    sael inquiet "Non, attendez. Noam n'a jamais demandé à être responsable de tout ça."
    mara raison "Il a demandé à garder la clé, non ?"
    noam agace "On me l'a donnée ! Et depuis, j'ai des gens qui viennent me demander de la montrer."
    kael fatigue "Tu peux la rendre. Tu sais ça ?"
    nyra raison "Oui. Personne n'a oublié ce que nous avons décidé le dix-sept."
    julian determine "Et personne n'a oublié non plus que nous n'avons pas perdu de nourriture dans ce réfrigérateur depuis qu'il est fermé."
    mara colere "PARCE QU'IL N'Y EN A PAS !"
    pause .45
    julian agace "C'est vrai. J'aurais aimé que tu me laisses terminer."
    mara raison "Non, c'était parfait comme ça."
    noam fatigue "Qu'est-ce que tu voudrais que je fasse, exactement ?"
    julian reflexion "Quand il y a un désaccord sur la distribution, tu tranches. Quand quelqu'un ne respecte pas le tour prévu, tu peux lui demander de sortir. Je veux qu'on sache à l'avance qu'on pourra compter sur une décision."
    sael raison "Et si la décision est mauvaise ?"
    julian fatigue "On la discute après."
    kael raison "Après avoir mangé, pour ceux qui ont eu le droit de manger."
    nyra inquiet "Julian, il y a une limite entre tenir un stock et faire régner l'ordre dans toute la station."
    julian reflexion "Je ne demande pas à Noam de faire régner l'ordre !"
    mara agace "Alors arrête de lui donner le boulot."
    noam reflexion "Et si on refuse tout ça ? Si personne veut être responsable ?"
    nyra raison "On peut continuer à compter ensemble. Ce sera plus lent. On devra accepter de ne pas être d'accord et de recommencer parfois."
    kael raison "Ou on se répartit les tâches entre ceux qui ont envie de les faire. Je n'ai pas besoin d'un chef pour aller chercher une bouteille d'eau."
    sael fatigue "Ce qui me fait peur, c'est qu'on prenne une décision aujourd'hui et qu'on oublie de la défaire quand on n'en aura plus besoin."
    $ wide_shot(t=.14)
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
    mara raison "Et le jour où on te demandera qui a le droit de manger, Noam, tu répondras quoi ?"
    noam inquiet "Tout le monde."
    julian reflexion "Tout le monde, oui. Mais il y a une différence entre ce droit et l'accès immédiat à la réserve."
    kael raison "Tu viens de trouver une façon très compliquée de dire que quelqu'un peut rester dehors."
    julian agace "Je parle du stock !"
    elen triste "Moi, je peux rester dehors."
    sael colere "Non."
    elen inquiet "Mais je vous demande pas de me laisser mourir. Je vous demande juste si je peux attendre que vous ayez fini."
    mara fatigue "Tu peux attendre si t'en as envie. Mais t'as pas besoin de nous demander."
    nyra raison "La question, c'est ce qu'on fera si quelqu'un veut t'imposer d'attendre."
    elen triste "Ah."
    noam fatigue "Je pensais qu'on avait déjà décidé que tu aurais ta part."
    elen triste "Oui, mais vous aviez décidé plein de trucs. Ça change tous les jours."
    pause .5
    kael fatigue "Elle a raison."
    julian fatigue "Je n'avais pas pensé qu'on en arriverait à devoir le lui garantir de nouveau."
    sael raison "Alors garantissons-le maintenant."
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
    if devoures_policy == "collectif":
        kael raison "D'accord. Mais si t'as besoin de quatre personnes pour chaque caisse, tu vas avoir un problème."
        noam raison "Deux pour ouvrir, les autres peuvent vérifier après. Je veux pas qu'on soit obligés de convoquer le Conclave pour chaque sachet."
        julian reflexion "Et une dispute ? On arrête toute la distribution ?"
        mara raison "On arrête celle de la caisse concernée. On n'empêche pas tout le monde de manger parce que deux idiots se disputent."
        nyra raison "Je suis d'accord. On essaie comme ça."
        elen inquiet "Je pourrai aider à préparer les bols ?"
        sael raison "Si tu veux. On peut le faire ensemble."
        elen fatigue "Je vais réfléchir."
    elif devoures_policy == "autorite":
        julian determine "Alors je peux organiser les horaires. Noam décide des accès, je note les décisions et Nyra vérifie les quantités."
        mara agace "Tu viens de te nommer tout seul."
        julian reflexion "Je me propose ! Il me semble que c'est précisément ce qu'on m'a demandé de faire."
        noam raison "Très bien. On ne va pas passer la journée à choisir quelqu'un pour écrire."
        kael inquiet "Noam, attends. Tu viens de lui donner une fonction en trente secondes."
        noam fatigue "Tu veux la prendre ?"
        kael colere "Non ! C'est pas ça que je te demande !"
        nyra raison "Je vérifierai les quantités. Pas les sanctions."
        noam raison "D'accord. Je m'en charge."
        "Kael quitte la salle sans me répondre."
    else:
        mara raison "Et moi, si je veux rester avec Nyra pour compter les caisses ?"
        noam raison "Tu restes. Je te demande pas de choisir un camp."
        kael raison "Je viens avec toi. J'en ai marre de demander si je peux quitter un endroit où je suis censé être volontaire."
        julian agace "Très bien. Nous avons donc deux organisations et toujours aucune nourriture."
        sael raison "On pourra se retrouver au moment de distribuer les portions."
        nyra raison "Je vous appellerai quand le sas s'ouvrira. Mais vous n'allez pas ouvrir un deuxième stock sans nous en parler."
        noam raison "On n'a même pas de stock à ouvrir."
        mara fatigue "Pour l'instant. C'est bien ça, le problème."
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
