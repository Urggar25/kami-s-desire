# J15 — Le prix de la transparence.
# Branche gratuite : refus de l'ouverture d'ARCHIVE, puis Les Dévorés.
# Kael est absent du débat et n'est jamais rencontré après la bifurcation.
default j15_archives_open = None
default j15_vote_refuted = False
default j15_vote_choice = None
default j15_vote_shared_provisions = False
default j15_vote_completed = False

init python:
    refutation_register(
        "j15_archive_privacy", title=_("ARCHIVE — LE PRIX DE LA TRANSPARENCE"), bg="bg_conclave",
        statements=[
            ("julian", "sourire", _("Pour une fois, mes amis, nous pourrions enfin vérifier les décisions de Kami !")),
            ("tomas", "raison", _("On pourra comparer les rapports avec ce que les districts ont réellement vécu.")),
            ("julian", "determine", _("Kami possède déjà ces données. Ses sanctions restent les mêmes. [[Personne n'obtiendra de nouveau moyen de pression sur les autres]].")),
            ("ryn", "agace", _("Si on avait pu lire le dossier de Noam hier, on aurait peut-être compris ce qui lui arrive.")),
            ("nyra", "raison", _("Le texte porte sur toutes les informations détenues par ARCHIVE, pas uniquement sur les actes de Kami.")),
        ],
        fragments=[
            ("p5_transparence", _("Transparence publique")),
            ("p5_donnees_privees", _("Toutes les informations — données privées")),
            ("p5_validation", _("Commandement V")),
            ("p5_index_complet", _("Synchronisation des index")),
        ],
        solution={(2, 0): "p5_donnees_privees"},
        miss={
            "default": _("Il faut montrer ce que les citoyens pourraient apprendre les uns sur les autres, pas seulement sur Kami."),
        },
        lives=3, line_time=7.0,
    )

label j15_vote_archive_begin:
    $ current_day = 15
    $ day_id = 15
    $ current_period = "Après-midi"
    $ j15_archives_open = None
    $ j15_vote_refuted = False
    $ j15_vote_choice = None
    $ j15_vote_shared_provisions = False
    $ j15_vote_completed = False
    $ roadmap_complete("critical_choice_j15_vote")
    $ roadmap_set_current("j15_archive_debate")
    $ unlock_dossier_chapter(5)
    $ unlock_dossier_prop("p5_vote_archive")
    $ unlock_dossier_arg("p5_transparence")
    $ unlock_dossier_arg("p5_donnees_privees")
    $ unlock_dossier_arg("p5_validation")
    $ unlock_dossier_arg("p5_index_complet")
    scene couloir_cafeteria at adaptive_fullscreen
    $ showGroup([("noam", "fatigue", .22), ("iris", "inquiet", .48), ("nyra", "raison", .76)], instant=True)
    noam fatigue "Bon. Je viens avec vous. Mais laissez-moi prévenir Kael avant qu'il m'attende pour rien."
    nyra raison "Très bien. On se retrouve au Conclave."
    iris neutre "Je t'attends, moi."
    $ hideGroup()
    call messenger_play("kael", "kael", [
        ("noam", "Je vais finalement au vote. Désolé de te prévenir maintenant."),
        ("kael", "Ah. D'accord. Je vais essayer sans toi."),
        ("noam", "Tu pourras regarder pour le dessin si tu as le temps ?"),
        ("kael", "Si j'y arrive. Je te promets rien."),
        ("noam", "Merci."),
    ]) from _call_j15_archive_message
    "Je garde ma tablette en main un moment. Kael ne m'en veut pas ouvertement, mais j'aurais pu le prévenir plus tôt."
    $ showGroup([("iris", "neutre", .33), ("noam", "fatigue", .71)], instant=True)
    iris "Tu viens ?"
    noam "Ouais. Je sais même pas encore pour quoi je vais voter."
    iris raison "C'est pas grave. Moi non plus, j'ai pas envie de décider avant d'avoir entendu tout le monde."
    "Elle attend que je range ma tablette avant de repartir."
    $ hideGroup()
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("julian", "sourire"), ("nyra", "raison"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("iris", "neutre"), ("noam", "fatigue")], instant=True)
    with dissolve
    play music audio.music_politics fadein 1.0 fadeout .6
    "Julian est debout derrière son siège. Il parle déjà à Tomas, qui essaie de brancher sa tablette. Iris me fait une place entre elle et Lysa."
    elen joie "Noam ! T'es venu ! Attends, t'étais où ce midi ? J'ai gardé une place à table pendant dix minutes."
    noam fatigue "Dans ma chambre. Désolé, je savais pas que tu m'attendais."
    elen neutre "Oh, c'est pas grave. J'ai fini par mettre mon verre dessus, sinon Ryn me le prenait."
    ryn agace "Je t'ai demandé si la place était libre. J'ai pas essayé de te voler ton siège."
    elen taquin "C'est exactement ce que dirait quelqu'un qui veut voler un siège."
    "Je m'assieds. Kael n'est pas là. Elias pose son pied sur la barre du siège vide pour le remettre droit."
    julian sourire "Mes chers amis ! Je vois que nous avons presque réussi l'exploit de réunir douze personnes dans une seule pièce."
    mara agace "Assieds-toi, Julian. On t'entend aussi quand t'es assis."
    julian taquin "Mais Mara, comment veux-tu que je contemple convenablement ce magnifique spectacle de la démocratie depuis le fond de mon fauteuil ?"
    elias fatigue "En tournant la tête."
    "Elen pouffe. Julian s'incline vers Elias, la main sur le cœur, puis recule son siège."
    ryn colere "Kael, il compte venir ou pas ? Elias, t'étais avec lui tout à l'heure."
    elias agace "Oui, et ? On a fixé un cache, on a discuté cinq minutes. Il m'a pas demandé de tenir son agenda. Tu veux que je lui envoie un message ?"
    ryn agace "Non, laisse tomber. De toute façon, quand ça l'arrange, il sait très bien nous trouver."
    nyra raison "Il ne vient pas. Noam l'a prévenu. Son absence sera comptée comme une abstention."
    tomas raison "On pourrait commencer par ouvrir le texte. J'ai toujours la version d'hier sur ma tablette, mais j'aimerais qu'on lise tous la même."
    elen surpris "Il y en a une nouvelle ?"
    tomas reflexion "Non, enfin... je ne crois pas. Je veux juste vérifier que ce qu'on affiche correspond à ce qu'on va voter."
    "Tomas tapote deux fois sur son écran. Julian se penche au-dessus de son épaule."
    tomas agace "Julian, tu me fais de l'ombre."
    julian rire "Pardon, monsieur l'archiviste."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Bonjour à mes onze représentants présents ! Le douzième a apparemment trouvé une occupation plus intéressante."
    kami "Cinquième scrutin. Rendre consultables par tous les citoyens toutes les informations détenues par ARCHIVE."
    kami "Le Commandement V impose actuellement la validation d'ARCHIVE pour toute information diffusée. Vous connaissez le règlement : au moins un suffrage favorable et aucun suffrage défavorable."
    kami "Vous pouvez commencer. Ne vous pressez pas trop, j'adore quand vous vous disputez pour des choses dont vous ne connaissez pas encore le contenu."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("julian", "sourire"), ("nyra", "raison"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("iris", "neutre"), ("noam", "fatigue")], instant=True)
    with dissolve
    "Julian attend que l'écran s'éteigne. Il se lève de nouveau et pose les deux mains sur la table."
    julian determine "Il y a un an, à Nexus, nous avons laissé une machine décider de ce que nous avions le droit de savoir. Un an ! Et maintenant, devant nous, une proposition de quelques mots pourrait rendre aux habitants une partie de ce qu'on leur a pris. Je ne sais pas ce que vous faites, vous, quand vous regardez la Terre par le hublot, mais moi, j'aimerais pouvoir leur annoncer autre chose qu'un quatrième, un cinquième échec."
    lysa blase "Tu parles à nous ou à la caméra derrière toi ?"
    julian sourire "Aux deux, ma chère Lysa. Je n'ai pas la chance de pouvoir rentrer dans un studio après cette réunion."
    mara agace "Tu pourrais essayer de nous parler normalement, déjà."
    julian taquin "Très bien. Je recommence. On vote pour, et pour une fois, on ne passe pas trois heures à chercher qui nous en empêchera. C'est mieux ?"
    noam agace "C'est surtout plus court."
    "Il me pointe du doigt, amusé, comme si je venais de lui donner raison. Tomas lève la main sans attendre qu'il se rassoit."
    tomas raison "J'ai une demande qui est en attente depuis avant le Conclave. Un rapport sur les changements de distribution à Harmonie. J'ai la référence, je peux voir qu'il existe, mais on me renvoie vers un résumé de trois paragraphes. Il y a des tableaux cités dans ce résumé que je n'ai jamais vus."
    elias reflexion "Attends, t'as demandé le rapport entier ou juste les tableaux ?"
    tomas "Les deux. Pourquoi ?"
    elias raison "Parce que dans les fiches de maintenance, parfois tu retrouves un tableau sous une autre référence. Il faudrait que je te montre. Enfin, si c'est le même système de classement."
    tomas surpris "Ah... non, je n'y ai pas pensé. Tu pourras regarder avec moi ?"
    julian agace "Vous allez chercher vos tableaux après, non ? Ce qui importe, c'est qu'il n'aurait pas dû passer des semaines à les réclamer."
    elias fatigue "Je répondais à Tomas. C'est bon."
    elen inquiet "Moi, j'aimerais bien savoir ce qu'il s'est passé aux campements. Je sais qu'on en a déjà parlé, mais... on a reçu des chiffres, et après plus rien. Je suis presque sûre d'avoir vu une femme avec un petit garçon sur une des vidéos. Depuis, chaque fois que je vois un rapport sur Limen, je cherche s'il y a quelque chose."
    ryn fatigue "Tu retrouveras pas une personne juste avec ça, Elen. Il y en avait des milliers."
    elen triste "Je sais. C'est juste que j'aimerais bien essayer."
    "Ryn se gratte la nuque. Il baisse les yeux et laisse Tomas lui montrer quelque chose sur la tablette."
    sael raison "Il faudrait aussi pouvoir retrouver les décisions prises à la frontière. Les familles des Gardiens n'ont pas toutes reçu les mêmes explications. J'aimerais savoir à qui elles peuvent s'adresser quand elles veulent faire rectifier un rapport."
    ryn agace "Et les familles des gens qui essayaient de traverser, elles, elles attendent quoi depuis tout ce temps ?"
    sael colere "Je n'ai pas dit qu'elles devaient attendre ! Je parlais des Gardiens parce que ce sont les dossiers que je connais."
    ryn raison "Ouais, ben chaque fois que tu parles de la frontière, c'est quand même ceux-là que tu connais le mieux."
    mara colere "Ça va, vous deux. Je vous jure, si on repart sur le vote des frontières, je vais me coucher. On a déjà passé une journée entière à vous écouter."
    sael fatigue "Je n'ai pas l'intention de recommencer ce débat."
    "Ryn fait glisser son verre vers lui. Sael regarde le mouvement, mais ne dit plus rien."
    nyra raison "Tomas, fais défiler jusqu'à la formulation. Pas ton rapport."
    tomas reflexion "Attends. J'ai fermé le document par erreur... Voilà."
    lysa reflexion "C'est tout ? Il y a même pas de page suivante ?"
    tomas "Non."
    lysa blase "Ça a dû prendre cinq secondes à écrire."
    julian rire "Une excellente mesure n'a pas besoin de cinquante pages pour être comprise !"
    nyra raison "Ça dépend de ce qu'on oublie dans les cinquante pages. Je vous ai déjà montré le texte hier. Il n'y a pas de distinction entre les rapports dont parle Tomas et les dossiers individuels."
    mara "Individuels comment ? Les trucs d'identité ?"
    nyra raison "Entre autres. Ce qu'ARCHIVE conserve sur votre famille, votre travail, votre santé. Je ne sais pas jusqu'où ça va, justement."
    elen surpris "Même les notes qu'on envoie à Goumi ?"
    elias reflexion "Je crois pas que Goumi envoie toutes ses conversations à ARCHIVE."
    elen inquiet "Tu crois ou tu sais ? Parce que je lui ai posé des questions vraiment débiles."
    elias hesitation "Ben... je crois."
    mara rire "Qu'est-ce que tu lui as encore demandé ?"
    elen colere "Rien ! Je vais pas vous le raconter maintenant, c'est pas la question !"
    "Je souris malgré moi. Elen essaie de refermer son verre alors que le bouchon est à côté. Iris le lui tend."
    julian sourire "Je suis prêt à risquer que l'humanité découvre mes conversations avec un robot ménager si c'est le prix de la liberté."
    lysa blase "Je suis sûre qu'elle t'en sera reconnaissante."
    iris reflexion "Mais pour les renseignements vraiment personnels, Nyra, tu sais si on peut en retirer certains nous-mêmes ?"
    nyra raison "Je n'ai trouvé aucune disposition qui le permette. On pourra poser la question à Kami."
    julian determine "Attendez. On est en train de discuter de ce qu'un voisin pourrait hypothétiquement lire, alors que nous avons des gens qui sont réellement morts. Ryn vient de vous dire qu'il n'a même pas de réponses sur ses camarades. Je n'ai pas envie de lui expliquer en rentrant que nous avions peur qu'on lise nos dossiers."
    ryn raison "Ben là-dessus, je suis d'accord. Moi, si quelqu'un veut fouiller dans ma vie, qu'il fouille. Ça m'est égal."
    iris agace "Tant mieux pour toi. Tu peux pas répondre à la place des autres."
    ryn "J'ai pas dit que je répondais à votre place."
    tomas inquiet "Il faut peut-être distinguer les fichiers que les administrations ont réellement le droit de conserver et ceux qui..."
    julian agace "Tomas, tu veux vérifier leur droit de conserver les fichiers avant de nous autoriser à les lire ? On ne va jamais en sortir !"
    tomas colere "Non, laisse-moi finir ! Je voulais dire qu'on ne peut même pas savoir ce qu'elles conservent tant qu'on n'a pas accès à l'index."
    "Julian ouvre les bras, satisfait. Tomas a l'air de regretter de lui avoir donné un argument."
    julian determine "Eh bien voilà ! On tourne autour de la même chose depuis vingt minutes. Vous avez peur d'informations dont vous ignorez la nature, et pour connaître leur nature, il faudrait y avoir accès. À un moment, il va falloir prendre un risque."
    noam reflexion "On pourrait demander une liste des catégories. Pas les dossiers eux-mêmes."
    nyra raison "C'est ce que j'aurais préféré. Mais ce n'est pas la proposition devant nous."
    mara fatigue "On peut peut-être voter demain, après avoir regardé ça ? J'en sais rien, moi. On a le droit de demander."
    lysa blase "Tu veux vraiment que Kami nous fasse un sixième discours sur les horaires ?"
    elen "Moi je veux bien une pause, surtout."
    "Il n'y a pas de réponse. Elias regarde l'horloge et vide son verre. Julian se rassoit, puis remet son siège en place avec un bruit qui fait sursauter Elen."
    julian reflexion "Écoutez. Je ne vous demande pas de prétendre que le texte est parfait. Je dis que Kami possède déjà ces données, qu'elle ne va pas en acquérir une seule de plus et que ses sanctions resteront exactement les mêmes. Personne n'obtiendra de nouveau moyen de pression sur les autres. Le seul changement, c'est qu'on pourra enfin vérifier ce qu'elle fait."
    ryn raison "Et parfois ça peut même aider. Regarde hier, Noam. Si on avait pu lire ton dossier, on aurait peut-être compris ce que t'avais sans aller demander à la moitié du Conclave."
    noam surpris "Quoi ?"
    ryn agace "Bah quoi ? Je parle d'avoir des renseignements fiables. Tu nous aurais pas envoyés chier si on avait su exactement quoi te demander."
    sael reflexion "Il y a certaines choses que j'aurais pu vérifier autrement, effectivement. Je ne prétends pas que ça aurait tout résolu."
    iris colere "Sérieusement ? On est encore là-dessus ?"
    "Je regarde d'abord Ryn, puis Julian. Ce dernier hoche la tête, comme si la remarque de Ryn confirmait son discours. Je sens ma gorge se serrer."
    think "Pas de nouveau moyen de pression ? Ryn vient littéralement de dire ce qu'il ferait de mon dossier."
    $ hideGroup()
    jump j15_vote_archive_refutation


label j15_vote_archive_refutation:
    call refutation_run("j15_archive_privacy") from _call_j15_archive_refutation
    $ j15_vote_refuted = isinstance(_return, (tuple, list)) and _return[0] == "success"
    if not j15_vote_refuted:
        scene bg_conclave at adaptive_fullscreen
        $ showGroup([("noam", "reflexion", .30), ("nyra", "raison", .70)], instant=True)
        nyra raison "Noam. Ne confonds pas le droit de consulter les décisions de Kami avec l'accès au dossier de ton voisin. C'est cette distinction qu'il faut établir."
        $ hideGroup()
        menu:
            "Reprendre la réfutation":
                jump j15_vote_archive_refutation
            "Répondre sans chronomètre":
                jump j15_vote_archive_accessible
    jump j15_vote_archive_response

label j15_vote_archive_accessible:
    menu:
        "Quelle preuve contredit Julian ?"
        "Toutes les informations, y compris les données privées.":
            $ j15_vote_refuted = True
            jump j15_vote_archive_response
        "Le Commandement V, qui impose la validation des informations.":
            think "Ça explique le régime actuel, pas ce que chacun pourrait apprendre sur son voisin."
            jump j15_vote_archive_accessible
        "La synchronisation des index pendant le vote.":
            think "Ça concerne l'accès technique, pas les conséquences de l'amendement."
            jump j15_vote_archive_accessible

label j15_vote_archive_response:
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("julian", "sourire"), ("nyra", "raison"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("iris", "neutre"), ("noam", "fatigue")], instant=True)
    with dissolve
    call play_noam_interupt
    noam determine "Attends, Julian. Tu dis que personne ne va obtenir de nouveau moyen de pression. Mais Ryn vient de te dire qu'il aurait lu mon dossier hier. Il pouvait pas le faire hier ! Qu'est-ce qu'on lui donne, alors ?"
    julian reflexion "Je pense que Ryn voulait dire qu'il aurait pu t'aider plus efficacement."
    noam colere "Je sais très bien ce qu'il voulait faire. J'étais là."
    ryn colere "Oh, ça va. J'ai pas demandé qu'on mette ta photo sur les écrans de la station."
    noam colere "Non, t'as préféré me plaquer contre un mur. Sael, si t'avais trouvé quelque chose dans mon dossier, tu m'aurais lâché ? Ou tu te serais dit que t'avais raison de faire ce que tu faisais ?"
    sael inquiet "Noam, je ne peux pas te répondre sans savoir ce que j'aurais trouvé. Je n'avais pas envie de te faire de mal. Tu le sais."
    noam colere "Mais je t'ai demandé d'arrêter ! J'avais pas besoin que tu regardes un document pour décider si j'avais le droit de sortir !"
    sael colere "Je t'ai entendu !"
    "Sael a élevé la voix bien plus fort qu'elle ne le voulait. Elle ramène sa tablette contre elle. Ryn se redresse et Iris repousse son propre siège."
    iris colere "Alors pourquoi t'as pas arrêté ? Je vous avais dit de le laisser tranquille. Je vais pas vous le répéter tous les matins quand même."
    ryn colere "Mais on a compris ! Il a fallu que je me prenne un coup dans le ventre aussi, je te rappelle. T'aurais préféré qu'on le laisse seul alors qu'il faisait n'importe quoi ?"
    mara agace "Vous êtes obligés de régler vos comptes maintenant ? Il y a huit autres personnes dans cette salle."
    elen inquiet "Moi, j'avais même pas compris ce que vous lui aviez fait hier..."
    noam fatigue "Laisse, Elen. C'est pas grave."
    elen triste "Mais si tu cries comme ça, c'est que c'est grave, non ?"
    "Je m'en veux de lui avoir répondu sur ce ton. J'essaie de lui adresser un signe de la main, mais Julian intervient déjà."
    julian determine "Mes amis, nous sommes au cinquième scrutin, pas à l'audience disciplinaire de Ryn ! On est tous épuisés, on a tous fait des choses stupides ici. Essayons de ne pas transformer une décision qui concerne la Terre entière en règlement de comptes personnel."
    lysa reflexion "Sauf qu'il a pas complètement tort. C'est bien toi qui disais que rien ne changeait entre les gens."
    elias raison "Il a juste dit que Kami aurait pas plus de pouvoir. Non ?"
    nyra raison "Il a dit les deux. Noam a raison sur ce point précis."
    julian agace "D'accord ! Je retire la phrase si elle vous déplaît. Mais vous n'allez pas me faire croire que vous avez vécu jusqu'à aujourd'hui sans entendre de rumeurs sur quelqu'un. Avec ou sans ARCHIVE, les gens se parlent. Les informations circulent déjà."
    noam raison "Une rumeur, tu peux la contester. Un document avec ton nom dessus, les gens vont croire qu'il est vrai. Surtout s'il vient de Kami."
    tomas reflexion "Je ne suis pas certain que ce soit toujours le cas. Il existe des erreurs dans les registres, et les gens le savent. Mais, oui, beaucoup feront confiance à l'origine du document."
    julian reflexion "Et l'accès aux pièces permettra de démontrer que certaines informations sont fausses. C'est précisément pour ça que Tomas veut les rapports."
    tomas hesitation "Oui. Sur les décisions administratives, c'est ce que je souhaite."
    mara raison "Et celui qui n'a pas envie de passer deux semaines à expliquer à son voisin pourquoi son nom apparaît dans un dossier ? Il fait quoi ?"
    elias "Il peut... enfin, non, ça dépend du dossier."
    "Elias se renfrogne. Il fixe le verre vide devant lui. Nyra l'éloigne du bord de la table sans commentaire."
    iris reflexion "Et les gens qui n'ont rien demandé ? Je pense pas à moi ou à Ryn. Je pense à un gamin dont tout le monde pourrait savoir ce qui est arrivé à sa famille. On peut pas lui dire qu'il a qu'à démentir les gens."
    julian inquiet "Je ne suis pas favorable à ce qu'on aille raconter la vie d'un enfant, Iris."
    iris raison "Je sais, Julian. Mais est-ce que le texte l'empêche ?"
    "Julian regarde Nyra. Elle fait un petit mouvement de tête en direction de l'écran."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    $ bc_show("iris", "raison")
    iris raison "Kami, est-ce que les informations personnelles sur les enfants et leurs familles seraient consultables par n'importe qui ? Même si les gens concernés ne donnent pas leur accord ?"
    $ bc_hide()
    kami "L'amendement ne contient aucune exception pour les informations médicales ou celles des mineurs détenues par ARCHIVE."
    $ bc_show("iris", "inquiet")
    iris inquiet "Alors... est-ce qu'on peut ajouter une exception ? On ouvre les rapports sur tes décisions, mais pas les données personnelles. Ça nous éviterait de nous disputer sur un truc que personne ici ne veut."
    $ bc_hide()
    kami "Non. Vous ne pouvez pas réécrire aujourd'hui les propositions déposées le premier jour."
    $ bc_show("iris", "agace")
    iris agace "Même pas retirer une partie ? On est onze ici, on pourrait se mettre d'accord."
    $ bc_hide()
    kami "Vous votez sur le texte qui a été tiré au sort. Je vous rappelle que ce n'est pas moi qui l'ai rédigé."
    $ bc_show("iris", "colere")
    iris colere "Oui, bon, on a compris."
    $ bc_hide()
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("julian", "sourire"), ("nyra", "raison"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("iris", "neutre"), ("noam", "fatigue")], instant=True)
    with dissolve
    "Iris récupère sa tablette. Elle reste debout, le regard fixé sur le texte. Elen se penche vers elle."
    elen inquiet "Tu veux qu'on lui demande quand même pour un autre jour ? Il en reste quinze. On peut peut-être lui proposer de remplacer un vote qui sert à rien."
    nyra raison "On ne connaît pas les textes des prochains votes, Elen."
    elen hesitation "Ah. Oui. Mais on peut toujours lui demander, non ?"
    lysa fatigue "Elle vient de dire non trois fois. Si tu veux, on lui redemandera demain, mais là je crois qu'elle s'amuse."
    julian determine "Je ne veux pas que cette réunion se termine encore une fois sur une promesse pour demain. Iris, regarde-moi. On aura peut-être plus jamais la possibilité d'ouvrir ces fichiers. J'ai passé quinze jours à entendre que nous n'avions pas les informations nécessaires pour décider. Maintenant, on nous donne la possibilité de les avoir et on va nous-mêmes les refermer ?"
    iris fatigue "Arrête, Julian. J'ai pas dit que je voulais les refermer."
    julian inquiet "Alors qu'est-ce que tu veux faire ?"
    iris colere "J'en sais rien ! J'étais venue pour voter pour, moi ! Je m'étais dit que pour une fois on aurait pas besoin de se demander si un rapport était caché. Puis Ryn a parlé de Noam et... ça m'a gonflée. Je me suis imaginée à sa place. J'ai pas envie que vous vous passiez mon dossier quand je suis pas dans la pièce."
    ryn agace "Mais j'ai jamais demandé à voir ton dossier."
    iris agace "Je sais. C'est un exemple."
    "Ryn lève une main, puis renonce. Iris s'assied. Julian se penche un peu vers elle, mais il garde la voix plus basse."
    julian reflexion "Je comprends ce que tu dis. Vraiment. Mais il y a des familles qui attendent depuis des mois. On leur dit quoi, à elles ?"
    iris triste "Je sais pas. Tu veux que je te réponde quoi ?"
    "Elen ouvre la bouche. Elle regarde Sael, qui lui fait signe d'attendre, puis rabat son bouchon sur son verre."
    tomas fatigue "Si on pouvait consulter les rapports et protéger les dossiers personnels, je pense qu'on ne serait plus en train de discuter. Mais ce n'est pas le choix qu'on nous donne."
    mara fatigue "Merci, Tomas, on a bien compris."
    tomas agace "Je sais, Mara. J'essaie de faire avancer la réunion."
    mara raison "Ben fais-nous voter, alors. On changera plus d'avis en se répétant ça pendant une heure."
    elias fatigue "On peut avoir deux minutes ? J'ai envie de réfléchir sans que quelqu'un me dise quoi penser."
    julian neutre "Très bien. Deux minutes."
    "Il se rassoit enfin. Je regarde Iris. Elle ne me regarde pas. Au bout d'un moment, Lysa cherche quelque chose sous la table et Elias lui ramasse son stylet. Je n'ai aucune idée de ce que les autres vont faire."
    pause 0.6
    "La salle finit par se taire. Nyra consulte l'heure, puis fait signe à l'écran."
    $ hideGroup()
    jump j15_vote_archive_ballot


label j15_vote_archive_ballot:
    $ vote_phase3_amendment_override = DOSSIER_PROPOSITIONS["p5_vote_archive"]["formulation"]
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
    stop music fadeout .6
    scene black with dissolve
    $ _j15_ballot = renpy.call_screen("vote_screen")
    $ j15_vote_choice = _j15_ballot if _j15_ballot in ("pour", "contre", "abstention") else "abstention"
    # 9 autres présents pour ; Iris contre suite à la réfutation ; Kael absent.
    # Les noms ne sont jamais associés aux bulletins affichés.
    $ _j15_ballots = ["pour"] * 9 + ["contre", "abstention", j15_vote_choice]
    $ renpy.random.shuffle(_j15_ballots)
    $ vote_phase3_results = [("Bulletin %02d" % (i + 1), value) for i, value in enumerate(_j15_ballots)]
    $ vote_phase3_pending_votes = list(vote_phase3_results)
    $ vote_phase3_counts = {"pour": 0, "abstention": 0, "contre": 0}
    $ vote_phase3_current_name = ""
    $ vote_phase3_current_vote = None
    $ vote_phase3_tally_index = 0
    $ vote_phase3_tally_done = False
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=.6)
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ j15_archives_open = False
    $ amendement_passe = False
    $ vote_phase3_amendment_override = None
    $ roadmap_complete("j15_archive_debate")
    $ roadmap_set_current("j15_archive_rejected")
    stop music fadeout .5
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Et voilà ! Au moins un vote défavorable. L'amendement est rejeté. Les droits d'accès à ARCHIVE demeurent inchangés."
    kami "Merci pour votre participation. Vous pouvez disposer."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "agace", .18), ("ryn", "colere", .43), ("tomas", "raison", .66), ("nyra", "raison", .87)], instant=True)
    julian agace "On y était presque. Je sais même pas quand on aura une autre occasion pareille."
    ryn colere "Bon, qui a voté contre ? On a passé une heure à discuter, j'aimerais au moins savoir qui nous a bloqués."
    nyra raison "Non. Les bulletins sont secrets. Si quelqu'un veut expliquer son vote, il le fera de lui-même. Je ne veux pas d'interrogatoire."
    tomas fatigue "On peut être déçus sans recommencer ce qui s'est passé après le dernier scrutin. Rentrez, on en reparlera quand on sera moins énervés."
    "Ryn repousse son siège et sort le premier. Julian reste devant son écran éteint."
    $ hideGroup()
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    "Je préfère ne pas traîner dans la salle. Je consulte l'heure, puis range ma tablette sans ouvrir la conversation avec Kael."
    "Je ne sais pas ce qu'il a trouvé. Après le débat, je n'ai plus envie de lui courir après pour lui demander des comptes."
    "Iris me rejoint dans le couloir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "reflexion", .70)], instant=True)
    iris fatigue "Noam. T'as un moment ce soir ? J'aimerais qu'on parle, mais pas ici."
    noam "Ouais. Dans ma chambre ?"
    iris neutre "D'accord. Je vais d'abord passer dans ma chambre. Je te rejoins tout à l'heure."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with fade
    "Je rentre me reposer. J'ai encore des arguments qui tournent dans ma tête, mais pour une fois je n'ai pas perdu une partie de mon après-midi."
    jump j15_vote_archive_evening

label j15_vote_archive_evening:
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_friendship_02 fadein 1.5 fadeout .6
    "Quelqu'un frappe à la porte. Je reconnais Iris avant même d'avoir fini de l'ouvrir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "neutre", .70)], instant=True)
    iris fatigue "Je peux entrer ? J'ai pas envie que Ryn me tombe dessus."
    noam "Bien sûr. Assieds-toi."
    "Elle regarde le cache devant la caméra."
    iris "Ça enregistre encore le son, hein ?"
    noam "Ouais. Si tu veux, on parle doucement."
    iris fatigue "Tant pis. C'est moi qui ai voté contre."
    if j15_vote_choice == "contre":
        noam surpris "Toi aussi ?"
    else:
        noam surpris "Ah... C'était toi."
    iris fatigue "J'avais vraiment l'intention de voter pour, tu sais. Quand Ryn a parlé de ton dossier, j'ai eu envie de lui dire d'aller se faire foutre. Et après je me suis dit que j'aurais peut-être été curieuse, moi aussi, de lire des trucs sur les autres. Même si j'avais pas le droit de leur demander."
    noam reflexion "Sur moi ?"
    iris hesitation "Peut-être. J'en sais rien. C'est ça qui me plaît pas. J'ai pas envie qu'on devienne comme ça. Et je voudrais pas que quelqu'un puisse lire des trucs sur moi juste parce qu'il s'ennuie."
    iris fatigue "En même temps, j'arrête pas de penser aux familles dont Tomas parlait. Ça me paraît injuste de leur demander d'attendre encore."
    menu:
        "La rassurer.":
            noam raison "Tu les as pas condamnées à ne jamais savoir. Tu as refusé un texte qui mélangeait deux problèmes. C'est pas la même chose."
            iris fatigue "J'aimerais bien réussir à me le dire sans me sentir comme une merde."
        "Lui dire que le rejet a aussi un prix.":
            noam fatigue "Je comprends ton vote. Mais je pense aussi aux gens de Limen. On peut pas faire comme si le résultat n'avait aucune conséquence."
            iris raison "Je sais. C'est précisément pour ça que je voulais t'en parler."
        "Partager ses doutes.":
            noam fatigue "J'arrive pas à décider lequel des deux me paraît le pire. Tout savoir ou rester comme ça."
            iris neutre "Ouais. Au moins, on est deux."
    "Elle se frotte les yeux puis regarde les provisions sur mon bureau."
    iris surpris "Eh ben. T'as dévalisé la cafétéria ?"
    noam "Non, quelqu'un a laissé ça devant ma porte ce matin. Je sais même pas qui."
    iris reflexion "Un sac entier ?"
    noam "Ouais. Avec un mot pour me dire de rester tranquille."
    iris fatigue "Au moins quelqu'un a eu une façon moins débile de s'inquiéter pour toi."
    menu:
        "Partager les provisions avec Iris.":
            $ j15_vote_shared_provisions = True
            "Je prends deux paquets et lui en tends un."
            noam "Tiens. On peut manger ici si t'as pas envie de retourner là-bas."
            iris "T'es sûr ?"
            noam "Il y en a encore. Prends."
            "Elle finit par accepter. On ouvre les paquets et mange en parlant de tout sauf du vote."
        "Garder les provisions pour plus tard.":
            "Je referme le sac. J'ai encore ce drôle de sentiment de ne pas savoir d'où vient tout ça."
            noam "Je vais garder le reste pour demain. Désolé."
            iris neutre "Pas de souci. Je passerai prendre quelque chose en repartant."
    iris fatigue "Tu sais ce qui me manque le plus ? Pouvoir rentrer chez moi sans avoir quelqu'un qui me demande ce que je compte faire le lendemain."
    noam "Moi, c'est Juliette qui me manque. Elle me demanderait la même chose, mais au moins ça me ferait plaisir."
    iris sourire "Tu vas avoir trente jours de retard dans ses histoires. Prépare-toi."
    noam sourire "Elle a déjà prévu de me raconter chaque journée, j'en suis sûr."
    "Je ris. Ça me fait bizarre de pouvoir finir une conversation sans avoir besoin de me défendre."
    iris neutre "Merci d'être venu au vote, au fait. Même si c'est pas la journée qu'on aurait voulue."
    noam "Merci d'être venue me voir."
    "Elle se lève et remet sa veste en place."
    iris "Allez. Dors un peu. On se voit demain."
    $ hideGroup()
    "Je referme la porte derrière elle et m'assieds sur mon lit. J'ai à peine commencé à retirer mes chaussures que ma tablette vibre."
    call messenger_play("nyra", "nyra", [
        ("nyra", "Tu es encore réveillé ?"),
        ("noam", "Oui. Quoi ?"),
        ("nyra", "Tu as mangé à la cafétéria ce soir ?"),
        ("noam", "Non, pourquoi ?"),
        ("nyra", "Goumi me donne des quantités qui ne correspondent pas à ce que j'avais prévu après la livraison d'hier."),
        ("noam", "Il manque des trucs ?"),
        ("nyra", "Je préfère vérifier avant de dire ça. Tu pourrais venir au stockage demain matin ? J'aimerais qu'on recompte à deux."),
        ("noam", "Oui, si tu veux. Tu me diras quand."),
        ("nyra", "Merci. Bonne nuit."),
        ("noam", "Bonne nuit."),
    ], objective_text="Lire les messages de Nyra") from _call_j15_archive_nyra_stock
    "Je repose ma tablette. Nyra avait déjà fait garder une portion pour moi hier. Je suppose qu'elle veut simplement s'assurer qu'on en a assez pour les prochains jours."
    stop music fadeout 2.0
    $ current_period = "Nuit"
    "Le sac est toujours sur mon bureau. Je le replie du mieux que je peux avant d'éteindre la lumière."
    "Demain, j'essaierai de savoir qui me l'a laissé."


    scene black with dissolve
    $ j15_vote_completed = True
    $ roadmap_complete("j15_archive_rejected")
    $ roadmap_complete("day_15_0_1_1_0")
    # Ne pas converger vers J16 de L'Origine : ce jour suppose l'ouverture d'ARCHIVE.
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_choice = "refuser"
    $ devoures_policy = "collectif"
    call end_day("16", sleeping=True) from _call_end_day_devoures_j15
    jump devoures_j16

screen j15_archive_end_preview():
    modal True
    zorder 250
    key "game_menu" action NullAction()
    add Solid("#030914")
    frame:
        align (.5, .5)
        xsize 1000
        padding (50, 42)
        background Solid("#102336")
        vbox:
            spacing 25
            text _("JOUR 15 — TERMINÉ") size 42 color "#91DDF3" xalign .5
            text _("Cette chronologie se poursuit désormais à partir du jour 16. Rechargez votre sauvegarde avant la fin de la journée pour continuer.") size 27 color "#E1EDF5" xmaximum 900
            textbutton _("RETOURNER AU MENU PRINCIPAL") style "kd_evolution_button" xalign .5 action MainMenu(confirm=False)
