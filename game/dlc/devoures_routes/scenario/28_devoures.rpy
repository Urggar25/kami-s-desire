# Les Dévorés — jour 28
label devoures_j28:
    $ current_day = 28
    $ day_id = 28
    $ roadmap_set_current("day_devoures_28")
    $ current_period = "Matin"
    scene bg_sas at adaptive_fullscreen
    play music audio.music_mystery_01 fadein .5 volume .24
    $ showGroup([("noam","fatigue"),("elias","fatigue"),("tomas","raison"),("nyra","raison"),("ryn","agace")], instant=True)
    "Elias a calé une feuille dans le cadre du terminal. Une ligne à la main : « Ne pas confondre l'heure annoncée avec l'ouverture de la porte. » En dessous il y a un dessin qui pourrait être un chien. Je ne lui demande pas."
    elias fatigue "Ça fait dix minutes que je fais des colonnes et il m'en manque encore une. Si y a des caisses de dimensions différentes, vous allez me dire que c'est ma faute."
    tomas reflexion "Fais un trait par caisse. Je t'aide pour le détail après. C'est pour ça que j'ai apporté un deuxième crayon."
    elias fatigue "Ça c'est le mien. Je te l'avais prêté. Bon, garde-le, après tu vas me dire qu'il s'est passé un truc compliqué avec."
    ryn reflexion "Si y a des conserves, on mange avant de faire des colonnes ? Je peux manger froid. J'ai déjà mangé de la soupe froide. C'est dégueulasse, mais on s'en remet."
    nyra raison "Pas avant qu'on sache qu'il y en a pour tout le monde. Donnez-moi un quart d'heure sans vous précipiter. Juste ça."
    ryn agace "Tu viens de dire dix minutes, Elias. On va être à quarante à la fin de la conversation."
    elias reflexion "Je parlais du temps que j'ai passé à écrire. Tu veux lire par-dessus mon épaule ? Non, pas avec ta main sur la feuille, bon sang."
    noam fatigue "Vous avez prévenu ceux qui étaient au dortoir ?"
    nyra raison "Pas encore. Je préfère qu'on les appelle quand on aura vu les caisses."
    ryn agace "Si on attend de les avoir vues, ils vont croire qu'on les a déjà ouvertes."
    tomas raison "Je leur envoie un message. « Nous attendons au sas. Rien reçu pour l'instant. »"
    elias fatigue "Tu peux ajouter que j'ai pas dessiné un chien sur la feuille ? C'est le plan du sas."
    noam reflexion "Ah, c'est donc ça."
    ryn neutre "Pourquoi le sas a quatre pattes ?"
    elias agace "C'est les traits pour les caisses !"
    tomas reflexion "Il y en a six de prévues."
    elias colere "Mais j'ai pas fini le dessin !"
    pause .35
    nyra fatigue "Elias, pose le crayon. Tu me stresses."
    elias fatigue "D'accord. Je vais le poser."
    ryn inquiet "J'ai entendu un bruit."
    noam inquiet "Moi aussi."
    tomas raison "Attendez. Le statut n'a pas changé."
    ryn agace "Putain, j'ai envie de vomir. J'ai même pas encore mangé."
    nyra raison "Assieds-toi si tu veux. Tu verras la porte d'ici."
    ryn fatigue "Non. Je veux la voir s'ouvrir."
    play sound "audio/sfx_metal_clank.mp3" volume .24
    "Le bruit me fait relever la tête. Personne ne dit rien. Le terminal passe à « Réception en cours », comme si c'était arrivé tous les matins."
    stop music fadeout .5
    pause .7
    nyra raison "Personne ne passe encore. Attendez l'ouverture complète."
    "Je cherche où je dois aller. Ça fait tellement de fois que j'attends devant un endroit vide que je ne suis même pas sûr d'avoir compris qu'il y a vraiment quelque chose de l'autre côté."
    play sound "audio/sfx_metal_open.mp3" volume .31
    $ punch_in()
    "La première caisse apparaît. Ryn avance un pied, puis le retire. Elias me tend son crayon et passe les mains sous la poignée, avec Tomas."
    call reactions([("ryn","surpris"), ("elias","inquiet"), ("nyra","inquiet")]) from _call_devoures_28_caisses
    play sound "audio/sfx_metal_clank.mp3" volume .16
    tomas reflexion "Pose-la. Par terre, ça va. Doucement. Non, de ce côté-là. L'étiquette est dessous."
    elias fatigue "Six caisses. Attends. Ouais, six. Je vois la dernière. Quatre besoins immédiats, ici. Deux avec une étiquette de stockage."
    ryn agace "C'est pas des besoins, c'est de la nourriture. Tu peux dire nourriture. T'as le droit maintenant."
    menu:
        "Compter les caisses à voix haute avec Elias.":
            noam fatigue "La sixième est là. On la laisse où elle est le temps que je lise. Trois… non, deux caisses qui vont au froid. Elias, écris les numéros de scellé maintenant."
            elias fatigue "Déjà fait. J'ai mis les deux derniers chiffres dans le mauvais ordre, je vais barrer, pas arracher la feuille. On la garde comme ça."
        "Faire reculer la file pour laisser passer Tomas.":
            noam fatigue "Ryn, laisse de la place à Tomas. Je sais, c'est chiant, mais il peut pas passer avec la caisse et quelqu'un de dos juste devant lui."
            ryn reflexion "Je suis pas en train de la lui prendre. Là. Ça suffit comme place ?"
            tomas reflexion "Oui. Merci. Tu peux prendre le coin du bas, si tu veux. C'est moins lourd à deux."
    elias surpris "Attendez, il y a bien des trucs dedans ! Regardez l'étiquette, c'est pas des caisses de matériel."
    ryn surpris "Ouvre, ouvre !"
    nyra raison "Elias, tu prends la première. Tomas, tu comptes avec lui."
    noam fatigue "Ryn, attends juste une seconde."
    ryn colere "Je SAIS ! J'attends !"
    pause .45
    "Le couvercle s'ouvre. Des portions. Des vraies."
    $ close_up("noam")
    noam surpris "Oh, putain."
    $ release_cam(t=.16)
    elias sourire "Ah ! AH ! C'est de la nourriture !"
    tomas surpris "Oui ! Oui, il y en a !"
    ryn fatigue "Donne-moi juste un paquet. Je veux le tenir."
    nyra raison "Attends que je finisse de compter."
    ryn colere "Mais je te demande pas de le manger ! Je veux le voir !"
    noam raison "Tiens. Celui-là. Rends-le à Nyra après."
    ryn fatigue "Ça va. Je vais pas partir avec."
    "Il serre le sachet contre lui, les yeux humides."
    elias fatigue "Il y a encore un carton derrière. Faut que quelqu'un me dise combien j'ai compté, j'ai oublié."
    tomas raison "On reprend. On a le temps."
    ryn inquiet "On a vraiment le temps, cette fois ?"
    nyra raison "Oui. Personne ne nous demande de fermer."
    noam fatigue "On y va doucement."
    nyra raison "Trente-trois portions scellées dans les quatre premières. Trois services de onze. Les deux autres caisses restent scellées jusqu'au prochain inventaire, je ne peux pas vous dire combien il y en a dedans."
    tomas inquiet "Quand on ouvre, faites attention. On est tous épuisés, et je ne sais pas comment on va supporter le premier repas. On peut redemander une assistance, même si..."
    nyra raison "Je vais le faire. On en a encore besoin."
    elias ecoute "Garde ton doigt dessus. Là, sur les trente-trois. J'ai peur de recommencer à compter juste parce qu'il y a rien qui m'empêche de le faire."
    tomas inquiet "Je le garde. Tu veux lire à côté ou tu préfères regarder autre chose ?"
    elias fatigue "Regarde ailleurs, toi, deux secondes. On verra si ça se remet à bouger quand on a le dos tourné."
    ryn inquiet "Je pensais que j'allais pouvoir tout manger dès que je le verrais. Là, j'arrive même pas à décider ce que je prends en premier."
    $ close_up("ryn")
    ryn triste "Iris aurait voulu du sucré."
    "Il ne s'adresse à personne. Je baisse les yeux."
    if devoures_policy == "rupture":
        "Nyra tourne la clé dans sa main. J'ai encore voulu chercher la mienne dans ma poche quand j'ai vu les caisses. Je lui ai rendue avant-hier et pourtant, je continue à la chercher."
    else:
        "J'ai la clé dans la main depuis si longtemps que je peux compter ses dents dans ma paume."
    "Mara, Kael, Sael, Lysa, Julian et Elen arrivent à leur tour. En quelques secondes, le passage est encombré."
    $ showGroup([("noam","fatigue"),("elias","fatigue"),("tomas","raison"),("nyra","raison"),("ryn","agace"),("mara","fatigue"),("kael","fatigue"),("sael","raison"),("lysa","neutre"),("julian","determine"),("elen","inquiet")], instant=True)
    julian determine "Mes amis, j'ai le plaisir de vous annoncer que le dîner est enfin servi !"
    mara agace "C'est le matin, Julian."
    julian sourire "Je n'ai plus aucune notion des repas, laisse-moi au moins leur donner un nom."
    kael surpris "C'est vraiment arrivé ?"
    elias sourire "Tu veux que je te prête une caisse pour que tu la regardes ?"
    kael fatigue "Non. Je vais pleurer, sinon."
    lysa blase "Tu peux pleurer. Julian a déjà prévu son discours."
    julian agace "Je n'ai préparé aucun discours."
    mara sourire "Ah. Ça aussi, c'est une bonne nouvelle."
    "Julian rit malgré lui."
    elen inquiet "Il y a des fraises ?"
    noam fatigue "Je sais pas. On a pas encore tout ouvert."
    elen sourire "D'accord. C'est pas grave."
    "Ryn s'avance vers le carton de stockage. Nyra l'arrête."
    nyra raison "Non, celui-là reste fermé pour le prochain inventaire."
    ryn agace "On n'a même pas regardé ce qu'il y avait dedans !"
    mara raison "Et tu veux en prendre combien, de portions ?"
    ryn colere "J'ai pas dit que je voulais en prendre ! Je veux voir !"
    if devoures_policy == "collectif":
        tomas raison "On peut vérifier les scellés sans ouvrir les caisses. Tout le monde peut regarder les numéros."
        ryn colere "Vous allez encore me montrer des chiffres !"
        noam raison "Tu peux venir avec moi. On regarde ensemble. Si t'en vois un qui correspond pas, on arrête."
        julian agace "Mais il y a onze personnes qui attendent derrière vous !"
        mara raison "Alors commence à distribuer les portions qu'on a déjà comptées."
        nyra raison "Attends. Il faut une deuxième personne pour vérifier."
        kael fatigue "Moi. Je peux le faire."
        elias raison "Non, attends, j'avais prévu de le faire avec Tomas."
        kael colere "Mais c'est pas un poste à vie, Elias !"
        elias fatigue "Non, mais j'ai déjà commencé à compter !"
        noam colere "Bon, on se calme ! On distribue les trente-trois portions par séries de onze, et on note ce qui sort. Le reste attend."
        ryn fatigue "D'accord. Mais tu viens me montrer les scellés après."
        noam raison "Promis."
        "Nous perdons plusieurs minutes à répartir les tâches. Personne ne mange en cachette. Personne ne peut empêcher les autres de vérifier."
    elif devoures_policy == "autorite":
        noam raison "Ryn, tu recules. Julian, fais passer les autres par la gauche. Elias reste avec les caisses."
        ryn colere "Tu vas me faire reculer ? Moi ?"
        call cutin("noam") from _call_devoures28_noam_order
        noam colere "OUI ! Tout le monde attend. Si tu fais comme si les règles ne te concernaient pas, on recommence exactement ce qu'on a fait le vingt et un."
        pause .45
        julian determine "Vous avez entendu. On ne passe pas devant la caisse sans y être invité."
        "Ryn recule. Personne ne discute plus. Les portions circulent."
        nyra raison "C'est plus rapide. Mais Noam, n'oublie pas que la part de Ryn lui appartient."
        noam raison "Je lui donnerai la sienne dès que la file sera passée."
        mara colere "Pourquoi il doit attendre plus longtemps que moi ?"
        noam raison "Parce qu'il a essayé de passer avant les autres."
        mara raison "Et tu comptes faire ça à chaque fois que quelqu'un t'énerve ?"
        noam fatigue "Je compte faire ça pour qu'on puisse tous manger."
        $ close_up("mara")
        mara agace "Je te pose la question parce que je viens de te voir réussir. Ça ne veut pas dire que tu as raison."
        $ release_cam(t=.16)
        ryn fatigue "Laisse. Je vais attendre."
        "La distribution continue sans nouvelle dispute. C'est précisément ce qui me trouble."
    else:
        noam raison "Nyra, on va prendre les parts de ceux qui restent au dortoir. On ne touche pas aux caisses scellées."
        julian agace "Et qui décide qui appartient à votre groupe ?"
        kael raison "Personne n'appartient à un groupe ! Sael veut manger au dortoir, moi aussi. Ça suffit."
        tomas reflexion "Il faut quand même compter ceux qui ont déjà reçu leur portion."
        mara raison "Je viens d'en recevoir une. Je vais pas en demander une deuxième sous prétexte que je change de pièce."
        ryn agace "Tu sais quoi ? J'aimerais bien venir avec vous."
        julian colere "Mais tu étais censé prendre le tour de garde !"
        ryn colere "J'ai changé d'avis !"
        nyra raison "On ne va pas t'empêcher de partir. Mais j'ai besoin de savoir qui me remplacera."
        elias fatigue "Je reste. Je vais pas faire des allers-retours avec mon bol."
        noam raison "D'accord. On laisse la réserve avec Nyra."
        "Deux distributions se forment. Il faut refaire le compte quand Ryn change de file. Il nous faut du temps, mais personne ne décide à sa place où il mangera."
    call reactions([("elen","inquiet"),("nyra","fatigue"),("ryn","fatigue")]) from _call_devoures28_distribution_react
    sael raison "Attendez. Elen n'a rien reçu."
    elen inquiet "C'est bon ! J'attends. Je suis pas pressée."
    mara fatigue "Il y a une portion pour toi. Arrête de t'excuser d'être là."
    julian fatigue "On va la mettre de côté si tu préfères."
    elen triste "Oui. Merci."
    noam fatigue "Sael, tu peux lui apporter quand on descend ?"
    sael raison "Oui."
    $ hideGroup()
    $ cafeteria_food_level = "low"
    $ current_period = "Après-midi"
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_friendship_02 fadein 1.0 volume .41
    $ showGroup([("noam","fatigue"),("elen","inquiet"),("lysa","blase"),("sael","raison")], instant=True)
    "Elen est devant la table, sans rien dedans. Lysa lui pousse un bol propre. Je ne sais pas qui l'a lavé. Il reste une goutte, juste sur le bord."
    elen reflexion "Est-ce que le bol bleu était à quelqu'un ? Ils étaient tous pareils avant. Celui-là, on dirait que quelqu'un l'a fait avec… enfin, regarde le dessous."
    lysa blase "C'est marqué lave-vaisselle."
    elen fatigue "Non, à côté. Il y a un S."
    sael raison "C'est à moi. Il n'y a pas besoin de me le rendre, j'en ai un autre. J'ai signé après que quelqu'un a apporté le mien dans sa chambre et oublié d'enlever sa cuillère."
    lysa blase "Histoire épouvantable. Tu me la raconteras quand on aura des desserts."
    "Elen le retourne de nouveau. Elle ne s'assoit pas. Sael lui apporte la portion de sa place et revient sans son bol."
    sael raison "La tienne n'est pas différente. Je l'ai prise avec les autres parce que tu n'étais pas dans la file. Ne l'ouvre pas si tu ne veux pas, mais elle est à toi."
    if devoures_policy == "autorite":
        lysa blase "J'ai vu la colonne à côté des portions. La ligne des gens qui ont un appel. Sael, ils vont te le faire payer, d'avoir pris la sienne."
        sael raison "Je lui ai apporté un bol. Si on me demande ce que j'ai fait, je dirai exactement ça."
    elif devoures_policy == "collectif":
        sael raison "J'ai signé devant Tomas et devant Elias. Si quelqu'un s'imagine que j'en ai pris deux pour moi, il peut aller regarder."
        lysa blase "Et il peut venir te parler aussi, hein. On n'est pas obligés de remplacer les gens par du papier."
    else:
        sael raison "On m'a demandé de choisir une file. J'ai pris la plus courte. Il n'y en aura peut-être plus demain."
        lysa blase "C'est fou. Onze personnes et l'occasion de faire deux queues."
    stop music fadeout .65
    $ close_up("elen")
    elen inquiet "Je vais manger quand elles seront parties. C'est pas à elles que je dois demander, hein ? C'est juste… Je suis pas très bien quand les gens me regardent ouvrir un truc."
    noam fatigue "Personne ne te demande de le faire ici."
    elen fatigue "D'accord. Je vais le faire ailleurs, alors. Je pense que je peux."
    pause .7
    lysa fatigue "Si la porte de ta chambre se ferme pas, tu la laisses comme ça. J'ai plus envie de savoir à qui appartient chaque porte."
    elen triste "Elle se ferme. Mais… merci."
    noam fatigue "Elen, attends. Tu as besoin de quelqu'un avec toi ?"
    elen fatigue "Non. Je veux essayer toute seule."
    sael raison "D'accord. Tu nous écris si tu veux nous voir."
    elen triste "Je crois que j'ai peur de l'ouvrir. Je voulais manger depuis des jours et maintenant je pense à... enfin."
    lysa fatigue "On va pas te demander de le faire devant nous."
    elen fatigue "Merci."
    if devoures_choice == "manger":
        "Je regarde mon propre paquet. Je ne parviens pas à l'ouvrir."
        lysa inquiet "Noam ?"
        noam culpabilite "Je sais ce que c'est. Je le sais, et j'arrive quand même pas."
        sael raison "Tu peux sortir si tu veux."
        noam fatigue "J'ai envie de manger. J'ai vraiment envie."
        lysa fatigue "Je sais. Tu n'as pas à nous prouver que tu peux le faire."
    elif devoures_choice == "proteger":
        elen triste "Si tu m'avais dit de partir le vingt-deux, tu crois que..."
        noam culpabilite "Je sais pas. Mais aujourd'hui, tu décides où tu manges. Je vais pas décider encore à ta place."
        elen fatigue "D'accord."
        sael raison "On peut en rester là pour aujourd'hui."
    else:
        elen triste "Tu vas leur dire que j'ai pris mon bol ?"
        noam fatigue "Non. Tout le monde a reçu une portion."
        elen inquiet "Je sais, mais..."
        lysa raison "Elen. Tu n'as pas à faire une annonce à chaque fois que tu manges."
        elen fatigue "D'accord."
    "Elle s'éloigne avec sa portion."
    "Sael la laisse partir avec le bol bleu."
    $ hideGroup()
    scene bg_repos at adaptive_fullscreen with dissolve
    play music audio.music_daily_02 fadein .8 volume .35
    $ showGroup([("kael","fatigue",.20),("mara","fatigue",.47),("noam","fatigue",.77)], instant=True)
    "Kael est allongé de travers sur le canapé. Il a mis un sachet fermé sur son ventre, puis l'a retiré quand Mara est venue s'asseoir."
    mara fatigue "T'inquiète pas, je vais pas te le prendre."
    kael fatigue "C'est pas pour ça."
    mara raison "Ben pourquoi tu l'as pris dans ta main comme ça ?"
    kael reflexion "Parce que je savais même plus qu'il était là. J'ai fini par croire que si je m'endormais, y aurait plus rien quand je me réveillerais."
    "Mara tire le coussin qui lui écrase le coude."
    mara fatigue "Merde. On devait faire la partie dont tu parlais avant le vote des archives."
    kael surpris "La partie de quoi ?"
    mara raison "Le jeu où tu m'as fait chercher le bouton du klaxon pendant trois jours."
    kael reflexion "Ah. Le jeu de course. Je t'avais dit qu'on ferait la revanche."
    mara sourire "T'es gonflé. Tu m'as fait recommencer trois fois."
    "Il rit en se redressant. Il s'arrête pour reprendre son souffle. Je lui tends mon verre et il boit avant de me regarder."
    kael fatigue "Bon. On va régler ça demain, alors. Là, j'arrive même pas à relever les jambes."
    noam fatigue "J'ai cru qu'une fois qu'on aurait de quoi manger, j'arriverais à dormir pendant une journée entière."
    kael fatigue "Moi je pensais que j'allais manger tout ce que je trouverais."
    mara raison "Je voulais mon panini. Le truc avec le fromage qui déborde. Je vous ai tellement emmerdés avec ça."
    noam sourire "Et t'en as eu ?"
    mara fatigue "Non. Il y avait une espèce de purée. Je l'ai trouvée excellente."
    kael sourire "On va devoir revoir tes critères."
    mara agace "Tu me prépares un panini en rentrant, tu verras si j'ai changé mes critères."
    kael neutre "Je sais même pas en faire."
    mara sourire "Bah tu apprendras."
    "Kael sourit. Puis il regarde son paquet."
    kael fatigue "Vous croyez qu'on pourra vraiment rentrer après-demain ?"
    noam reflexion "C'est ce qui est prévu."
    kael colere "Oui. Le vingt et un aussi, c'était prévu."
    mara fatigue "On sait. Mais là, j'ai envie de croire qu'on va pouvoir partir."
    noam triste "Moi aussi."
    kael raison "Si on rentre, je vous invite tous les deux. Je vais acheter un jeu qui a vraiment un bouton pour klaxonner."
    mara sourire "Ça va te coûter cher."
    noam neutre "Et Elias ?"
    kael sourire "Lui, il a interdiction de toucher à la manette. On va lui offrir une journée de repos."
    mara raison "Je veux bien venir."
    noam fatigue "Moi aussi."
    menu:
        "Lui proposer la revanche quand il sera remis.":
            noam sourire "Je veux être là quand tu perdras, Kael. Je connais pas les règles mais je veux bien regarder."
            mara sourire "Merci. Enfin quelqu'un qui a un peu de goût."
        "Rester un moment avec eux.":
            noam fatigue "On attend un peu ici ? J'ai pas grand-chose à faire dans ma chambre."
            kael neutre "Ouais. Si tu touches pas au coussin de gauche, il est à Mara."
            mara agace "Ah, t'avais compris."
    "Je m'assieds. Je sens encore mon cœur battre trop vite quand je me penche en avant. J'espérais que le premier repas ferait disparaître tout ça."
    "Il y a deux jours, j'aurais donné n'importe quoi pour pouvoir finir un bol. Maintenant qu'on en a un, Kael, Mara et moi n'avons même plus envie de nous lever pour aller chercher le nôtre."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout .9
    "Il me reste la moitié de ma portion. Je la garde pour plus tard, pas pour l'échanger, pas parce que quelqu'un doit m'en faire la remarque. Au bout de quelques bouchées j'ai dû m'allonger. Mon ventre se serre encore quand je pense à l'autre moitié."
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.32),("nyra","fatigue",.68)], instant=True)
    nyra fatigue "Trente-trois portions confirmées. Deux caisses encore scellées. Demain on les compte. On devrait pouvoir tenir jusqu'au départ."
    noam fatigue "Et le vingt et un ?"
    nyra raison "Je vais demander à Elias de reprendre le journal. Pas pour accuser quelqu'un. Je veux qu'on puisse expliquer pourquoi on ne sait toujours rien."
    noam reflexion "Tu crois qu'on trouvera quelque chose ?"
    nyra fatigue "Je ne sais pas. Mais demain, je veux qu'on cesse d'écrire « livraison reçue » dans notre rapport comme si on l'avait vue."
    noam raison "D'accord."
    nyra fatigue "Tu as réussi à manger ?"
    noam fatigue "Un peu. Et toi ?"
    nyra fatigue "Un peu aussi."
    "Nous restons face à la Terre. Pour la première fois depuis longtemps, j'ai la force de penser au lendemain autrement qu'à un repas."
    $ hideGroup()
    call devoures_day_end(28) from _call_devoures_end_28
    jump devoures_j29

# Durée cible : 5 à 10 minutes, selon lecture et choix.
