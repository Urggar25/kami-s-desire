default devoures_j21_visited = []

label devoures_j21:
    $ current_day = 21
    $ day_id = 21
    $ roadmap_set_current("day_devoures_21")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "fatigue"), ("nyra", "raison"), ("ryn", "inquiet"), ("mara", "neutre"), ("tomas", "fatigue"), ("elen", "neutre")], instant=True)
    play sound "audio/sfx_beep.mp3" volume .24
    "Mon alarme sonne dans ma poche. En la coupant, je rate la marche et j'attrape le bras de Mara. Elle me rattrape, sans rien dire."
    "Elen a apporté son feutre pour écrire sur les caisses. Elle tend la main derrière Nyra vers l'endroit où on laisse d'habitude le chariot, puis elle la remet dans sa poche."
    elen neutre "Les trucs froids, faut les attendre près de la porte ou ils sont avec le reste ? La dernière fois vous aviez déjà tout descendu quand je suis arrivée."
    nyra raison "Tout passe ici. Attendez avant de remonter, je vérifie le créneau."
    mara neutre "Si on reçoit les pizzas en kit, je vous préviens, je prends personne dans mon équipe."
    tomas fatigue "On avait dit qu'on vérifierait les quantités avant d'ouvrir quoi que ce soit."
    mara agace "Tomas, je parle de pizzas qui n'existent pas."
    ryn raison "T'as pris les cartons d'hier, Elen ?"
    elen sourire "Oui ! J'ai celui d'Iris aussi. Elle voulait une clémentine. J'ai cherché un feutre orange mais je crois que Julian les a tous pris."
    noam neutre "Tu lui feras une clémentine bleue."
    elen reflexion "Elle va croire que c'est une myrtille."
    mara sourire "Ah, quelle terrible nouvelle."
    ryn agace "Bon, on attend combien de temps devant cette porte ? J'ai entendu le sas faire du bruit cette nuit. Ça devrait pas tarder."
    noam reflexion "Toi aussi ?"
    tomas raison "C'est peut-être la ventilation. Le terminal va nous le dire."
    "Sur le terminal, la ligne en haut indique bien le jour vingt et un. En dessous il y en a une autre, plus petite, avec une flèche vers le bas."
    play devoures_ambience "audio/sfx_clim.mp3" loop volume .10 fadein .5
    call screen devoures_delivery_terminal
    play sound "audio/sfx_beep.mp3" volume .14
    if _return == "calendar":
        "La ligne du vingt et un se grise. Une correction validée au jour dix-huit la renvoie à la veille. Je remonte, pour voir si c'est bien le même lot. Même numéro."
        noam reflexion "Ils ont changé le créneau. C'était hier soir, Nyra. Il y a même l'heure."
    else:
        "J'ouvre les réceptions, persuadé de trouver un zéro. Le dernier lot s'affiche. En revenant sur le calendrier je vois que la modification avait été enregistrée le dix-huit."
        noam inquiet "Le dernier lot... il est là. Pas dans la liste des choses qui doivent venir. Dans les réceptions."
    $ close_up("noam", z=1.64)
    "Je relis l'heure, sans la dire. Je la relis encore. Il fait froid, là où j'ai appuyé mon doigt."
    noam reflexion "{k}Réception confirmée, jour vingt, vingt-deux heures quatorze.{/k}"
    "J’ai entendu un bruit hier soir. Je ne sais même pas à quelle heure. Je ne saurais pas dire si ça venait du sas."
    elen inquiet "Vingt, c'était pas aujourd'hui. Attends, dis-moi quel jour on est. J'ai pas changé le papier sur ma porte."
    mara raison "On est bien le vingt et un. Bouge un peu, laisse-la lire."
    call reactions([("elen", "inquiet"), ("ryn", "colere"), ("tomas", "inquiet")]) from _call_devoures21_react_log
    "Elen tient son feutre par la pointe. Elle ne s'en rend compte qu'après avoir posé le doigt contre l'écran. Il reste une marque noire."
    tomas raison "Réception confirmée par qui ? Est-ce qu'il y a un nom, en descendant ? Une initiale, même celle de la personne chargée de l'amener jusqu'à nous."
    nyra raison "Il n'y a pas de champ pour ça. L'heure, le numéro du lot, et zéro colis en attente. Je vais demander le détail. Je peux pas te donner un nom que je ne vois pas."
    ryn inquiet "Hier soir ? Mais on était tous debout à cette heure-là !"
    tomas raison "Pas tous. Et on n'était pas devant le sas."
    mara colere "Pourquoi on a changé l'heure sans nous prévenir ?"
    nyra raison "Je cherche une notification. Laissez-moi finir."
    elen inquiet "Mais il y avait un vingt et un hier sur l'écran. Je l'ai montré à Iris."
    noam inquiet "Je sais. On en a parlé ensemble."
    ryn colere "Putain, mais ça a dû passer devant nos chambres ! Douze personnes ! Comment on a pu le rater ?"
    tomas raison "Il n'y a pas de preuve que les caisses ont quitté le sas pour nos chambres."
    ryn colere "Bah alors ouvre-moi la porte, on va aller les chercher !"
    nyra raison "Il n'y a plus rien en attente."
    mara inquiet "Tu peux pas refaire le truc ? Actualiser, je sais pas..."
    nyra colere "Mara, je l'ai déjà fait."
    $ punch_in()
    noam inquiet "Il reste le stockage. On a fermé le frigo. Si quelqu'un s'est occupé de ranger la livraison, il a forcément dû nous le dire ou nous demander la clé."
    ryn agace "Tu l'as toujours ?"
    noam raison "Oui. Elle a pas quitté ma poche."
    elen inquiet "Alors il y a peut-être quelque chose à côté. Des caisses par terre. On va voir, non ?"
    ryn colere "Le frigo. Noam, sors la clé. On sait jamais, un de nous a peut-être enfin fait quelque chose d'utile sans venir le raconter à tout le monde."
    $ hideGroup()
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elen", "fatigue")], instant=True)
    "Le cadenas est intact. Je prends la clé du passant de mon pantalon ; Ryn me la tire des doigts par réflexe mais la lâche avant même de la tenir."
    ryn inquiet "Vas-y. C'est toi qui l'as fermée."
    play sound "audio/sfx_metal_clank.mp3" volume .29
    "Le cadenas cogne contre le bac quand je le sors de la poignée. La clé me reste enfoncée dans la paume."
    $ wide_shot(t=.12)
    play sound "audio/sfx_metal_open.mp3" volume .33
    $ hideGroup()
    $ unlock_gallery_image("bg_cg078")
    scene bg_cg078 at adaptive_fullscreen, kd_cg_frame(.50,.45,1.0,1.045,2.4)
    pause .65
    "La lumière s'allume avec un temps de retard. Je vois d'abord l'ombre de la grille, puis le fond du frigo. Les étagères sont vides."
    pause .65
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "fatigue"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elen", "fatigue")], instant=True)
    "Elen lève le feutre jusqu'à la deuxième étagère. Elle ne trouve rien à toucher. Mara retient la porte, même après avoir vu le fond."
    mara inquiet "Y a vraiment personne qui l'a ouvert avant nous ?"
    noam inquiet "J'avais la clé."
    ryn fatigue "Je sais. Laisse ouvert, Noam. Laisse-moi encore regarder."
    mara colere "NON ! On va pas nous refaire le même coup !"
    tomas inquiet "Attendez. On a juste vérifié le réfrigérateur. Il reste les rayonnages."
    nyra raison "Je les ai vérifiés en passant. Rien. Pas même une caisse vide."
    elen inquiet "Mais... on leur avait dit. On avait envoyé des messages tous les jours."
    noam colere "Elle est au courant. Elle sait très bien qu'on attend depuis une semaine."
    ryn colere "C'est qui ?!"
    mara agace "Qui quoi ?"
    ryn colere "Qui a pris la bouffe ?! On est douze, pas deux cents !"
    tomas raison "On ne sait même pas si la livraison est arrivée physiquement."
    ryn colere "Alors pourquoi c'est écrit qu'elle est arrivée ?!"
    $ close_up("tomas")
    tomas colere "PARCE QUE C'EST UN ÉCRAN, RYN ! Ce n'est pas moi qui l'ai réceptionnée !"
    $ release_cam(t=.16)
    elen inquiet "Je vais aller dire quoi à Iris ?"
    noam fatigue "Attends-moi. Je viens avec toi."
    mara colere "Non, avant ça, on va obtenir une réponse."
    stop devoures_ambience fadeout .4
    stop music fadeout .4
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Bonjour ! J'ai reçu votre demande. Le lot vous a été livré à vingt-deux heures quatorze, hier soir."
    $ bc_show("nyra", "raison")
    nyra raison "Il a été livré au sas. Ça ne veut pas dire qu'on l'a reçu. Je suis devant le frigo, il n'y a rien dedans. Si tu as laissé un colis ailleurs, c'est le moment de me le dire."
    $ bc_hide()
    kami "Les informations dont je dispose indiquent que le sas s'est vidé après réception. Le prochain approvisionnement reste fixé au jour vingt-huit."
    $ bc_show("mara", "colere")
    mara colere "On a quelqu'un qui ne tient pas debout. Je m'en fous de savoir comment ta fiche est remplie. Ce que je veux, c'est que tu fasses quelque chose avant le vingt-huit."
    $ bc_hide()
    $ bc_show("noam","colere")
    noam colere "On ne te demande pas un repas supplémentaire ! On te demande d'envoyer quelqu'un. Iris n'arrive même plus à boire normalement !"
    $ bc_hide()
    kami "Oh, Noam. Tu sembles confondre deux demandes. Une livraison est une livraison. Une demande d'assistance est une demande d'assistance."
    $ bc_show("nyra","colere")
    nyra colere "Alors réponds à la deuxième !"
    $ bc_hide()
    kami "Votre demande a bien été enregistrée. Je constate que vous avez aussi consacré beaucoup de temps à m'écrire à ce sujet."
    $ bc_show("ryn","colere")
    ryn colere "Tu te fous de nous ?! Regarde le frigo !"
    $ bc_hide()
    kami "J'adore votre réfrigérateur. Très joli cadenas, d'ailleurs !"
    $ bc_show("tomas","raison")
    tomas raison "Donne-nous les images de la réception. On pourra au moins vérifier ce qui est arrivé."
    $ bc_hide()
    kami "Je ne prévois pas de modifier vos droits d'accès pour cette occasion."
    kami "Je ne procéderai pas à un second envoi. Je vous recommande de déterminer où se trouve le premier."
    hide screen kami_broadcast_ui
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 volume .42 if_changed
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elen", "fatigue")], instant=True)
    tomas fatigue "Au vingt-huit. Non, attendez. Il faut qu'on lui redemande quand elle a compris qu'on parlait pas que du frigo."
    ryn colere "Elle a compris. Ça fait trois fois qu'on lui dit où on est. Arrête de chercher ce qu'on a mal expliqué."
    nyra raison "Je vais demander à chacun d'ouvrir sa chambre. On ne retourne ni les matelas ni les tiroirs de quelqu'un hors de sa présence. On cherche des colis, tout ce qui en reste, et on note ce qu'on trouve. Quelqu'un veut contester, il le fait maintenant."
    noam raison "Ça va durer des heures. Et chez Iris, je veux pas que vous en profitiez pour monter à six. Je l'ai vue hier, elle ne devrait même pas avoir à se lever pour ouvrir."
    nyra raison "Alors je vais chez elle avec toi. Les autres, attendez qu'on revienne. Si vous croisez quelqu'un, prévenez-le de ce qu'on cherche. Ne lui dites pas que vous savez déjà qu'il a quelque chose à cacher."
    "Ryn se met à parler à Mara au lieu de répondre. À côté du frigo il y a le carton d'Elen avec une fraise dessinée dessus. Le feutre a traversé."
    ryn colere "Et celui qui refuse d'ouvrir sa porte ?"
    nyra raison "Il refuse. Tu ne défonces aucune porte."
    ryn colere "Alors il suffit de dire non pour garder toutes les caisses ?"
    mara raison "Tu sais quoi ? J'ai envie de les trouver autant que toi. Mais si t'entres chez moi en me poussant, je te pousse aussi."
    tomas raison "Il faut noter les refus séparément des résultats. Un refus ne prouve rien, mais il ne faut pas écrire qu'on a vérifié une pièce si on ne l'a pas fait."
    noam agace "Je veux pas passer trois heures à compter les affaires des autres pendant qu'Iris est toute seule."
    nyra raison "Sael est avec elle. On ira la voir. Et on ne commence pas par ouvrir ses placards."
    elen fatigue "Je peux aider Sael. Je veux pas aller regarder sous les lits des gens."
    mara raison "Viens avec moi, Elen. On va prévenir les autres, puis on verra."
    ryn colere "Je veux être là quand vous ouvrez les chambres."
    nyra colere "Tu commences par ouvrir la tienne. Tu ne donnes pas les ordres."
    "Ryn s'éloigne en jurant."
    $ hideGroup()

    $ current_period = "Après-midi"
    $ devoures_j21_visited = []
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    jump devoures_j21_search
    # Durée estimée : 3 à 4 minutes.

label devoures_j21_search:
    if len(devoures_j21_visited) == 4:
        jump devoures_j21_report

    if not devoures_j21_visited:
        "Nyra me tend le stylet. Sur la liste, la case pour chaque porte est trop petite pour écrire autre chose qu'une croix. Elle n'a pas prévu d'endroit pour les refus."
    elif len(devoures_j21_visited) == 1:
        "J'ai envie de noter que la première piste n'a rien donné, mais quelqu'un a déjà traversé le couloir pour demander ce qu'on a trouvé."
    elif len(devoures_j21_visited) == 2:
        "Je m'arrête devant deux portes sans regarder le nom. Il y a bien des gens de l'autre côté. Je les entends se pousser pour qu'on n'ait pas à frapper."
    else:
        "Il ne reste qu'un groupe sur la liste. En bas de l'écran l'heure a changé. Je pensais qu'il était encore tôt."
    menu:
        "Voir Elias et Kael." if "atelier" not in devoures_j21_visited:
            call devoures_j21_elias from _call_devoures21_elias
            $ devoures_j21_visited = devoures_j21_visited + ["atelier"]
        "Voir Elen, Mara et Sael." if "elen" not in devoures_j21_visited:
            call devoures_j21_elen from _call_devoures21_elen
            $ devoures_j21_visited = devoures_j21_visited + ["elen"]
        "Voir Ryn, Julian, Tomas et Lysa." if "groupe" not in devoures_j21_visited:
            call devoures_j21_group from _call_devoures21_group
            $ devoures_j21_visited = devoures_j21_visited + ["groupe"]
        "Vérifier nos deux chambres, puis prendre des nouvelles d'Iris." if "iris" not in devoures_j21_visited:
            call devoures_j21_iris from _call_devoures21_iris
            $ devoures_j21_visited = devoures_j21_visited + ["iris"]
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    jump devoures_j21_search
    # Durée estimée de l’enquête entière : 5 à 7 minutes.

label devoures_j21_elias:
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("elias", "fatigue"), ("kael", "neutre")], instant=True)
    elias fatigue "Je pose ça ici. Mes affaires sont à moitié démontées parce que je tourne en rond et que j'ai besoin d'occuper mes doigts. Tu peux te mettre sur le seuil si tu veux, mais rentre pas pied nu."
    menu:
        "Regarder la pile de pièces.":
            "De près, les deux gros morceaux qui dépassent sont juste les coques d'un même appareil. Elias les écarte pour me faire de la place et je vois un étui en dessous."
            elias fatigue "Ne prends pas le petit ressort, c'est pas que j'en ai besoin, c'est que j'ai mis la matinée à le remettre dans le bon sens."
        "Demander à Elias d'ouvrir l'étui lui-même.":
            "Elias regarde l'étui, puis moi. Il pose ce qu'il tenait et nettoie ses doigts sur son pantalon avant d'y toucher."
            elias fatigue "Je vais le faire. Il ouvre plus du côté où il y a le logo."
    "Elias repousse l'étui et tire une vieille boîte de derrière ses affaires. Dès qu'il la pose, ça sent le café. J'ai envie de lui demander de me laisser la boîte avant même de savoir ce qu'il y a dedans."
    elias inquiet "C'est mon café. Y a que des grains et un peu de moulu dans le fond. Je l'avais mis de côté pour qu'il reste un truc qu'on n'ait pas passé toute la journée à diviser en douze. Je sais, c'est stupide, vu comme ça."
    nyra raison "Pourquoi tu l'as laissé dans un étui sans étiquette ?"
    elias fatigue "Parce que quand j'avais une vraie boîte à café tout le monde m'en demandait tout le temps. J'aurais aussi pu leur dire non. Je sais. J'ai posé la boîte ici, tu peux la prendre si c'est le but."
    menu:
        "Ouvrir la boîte devant Elias et lui laisser le café.":
            noam raison "Tiens-la ouverte, s'il te plaît. D'accord. Des grains. Tu peux la fermer. On cherche de quoi manger, pas quelque chose à te prendre."
        "Demander s'il le mettrait en commun.":
            noam raison "Je vois bien que ça vient pas du sas. Quand on aura de quoi manger, est-ce que tu veux bien qu'on le fasse ensemble, au lieu d'aller le boire chacun derrière nos portes ?"
            elias fatigue "Propose-le-moi quand on aura de quoi manger. Là, j'arrive même pas à te dire oui sans avoir mal au ventre."
    kael raison "Venez voir chez moi. Vous pouvez aussi regarder sous le bureau ; évitez d'appuyer sur ma tablette. Et toi, Elias, ferme la boîte. Tu crois m'aider en me laissant sentir ça ?"
    "On voit ses affaires depuis le seuil. Aucun colis. Il a dormi avec sa chaise contre la porte et doit la pousser du pied pour qu'on puisse voir le dessous du lit."
    kael agace "Ça vous suffit ? Je peux vous montrer mes affaires dans le sac aussi, mais je vous préviens, j'ai des sous-vêtements qui traînent."
    noam fatigue "On cherche des cartons, pas tes sous-vêtements."
    elias fatigue "C'est incroyable. Il y a quatre jours, tu venais me demander si j'avais réparé une manette. Aujourd'hui tu veux savoir ce que j'ai sous mon lit."
    nyra raison "Tu peux me dire non. Je ne veux pas mettre le café dans le registre comme si c'était la livraison."
    elias agace "Tu vas quand même le dire aux autres."
    nyra raison "Oui. Parce que s'ils apprennent demain qu'on l'a trouvé et que je n'en ai parlé à personne, ils vont croire qu'on leur cache des choses."
    kael raison "Et s'ils apprennent que j'ai gardé une bouteille de shampoing, ils vont vouloir la boire ?"
    elias fatigue "Ne leur donne pas des idées."
    noam reflexion "Elias, le journal indique bien que la livraison est sortie du sas. Tu peux confirmer ça ?"
    elias raison "Je peux confirmer que le système affiche « réception ». Je ne peux pas transformer cette phrase en vidéo. Si Kami ne nous donne pas les images, on est coincés."
    nyra raison "Très bien. Je vais le noter exactement comme ça."
    kael fatigue "Et vous pouvez noter qu'on a ouvert nos deux chambres ? Je veux pas qu'on revienne ce soir."
    noam raison "Oui."
    elias agace "Écris-le en gros."
    $ hideGroup()
    return
    # Durée estimée : 1 à 2 minutes.

label devoures_j21_elen:
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("elen", "fatigue"), ("mara", "inquiet"), ("sael", "neutre")], instant=True)
    elen fatigue "Vous pouvez attendre une seconde avant de rentrer ? Je vais enlever mon pull du sol. Il est propre. Enfin, propre de ce matin. Je pensais pas que quelqu'un viendrait voir ma chambre pour de vrai."
    menu:
        "Attendre qu'Elen range ses affaires.":
            "Mara se retourne. Je regarde le seuil avec elle jusqu'à ce qu'Elen nous dise de revenir. Son pull est sur le lit, plié juste en deux."
        "Lui demander ce qu'il y a dans le torchon noué.":
            "Elen garde son pull serré devant elle. Elle suit ma main jusqu'à la patère. Je baisse le doigt ; il était trop près de son visage."
    "Elle se met sur la pointe des pieds pour décrocher le torchon. Trois croûtes sèches tombent dans sa main quand elle défait le nœud."
    $ close_up("elen", z=1.62)
    elen inquiet "Il restait le bord du pain de la dernière fois. Le quatorze. J'en avais pris pour en mettre dans les œufs et les œufs sont jamais venus. Je voulais pas les remettre avec le pain frais, après ça colle, ou ça sèche partout. Je sais pas pourquoi j'ai dit ça."
    mara raison "T'as pas besoin de me montrer comment on garde du pain. Fais-m'en voir un bout, j'aimerais juste savoir si c'est mangeable."
    "Elen lui donne les trois. Mara en croque un et s'arrête pour boire. Elle en tend un à Sael, puis remet le dernier dans la main d'Elen."
    sael fatigue "Ne nous les donne pas tous. On a vu ce que c'était. Et si je veux retrouver celle que j'ai laissée dans mon assiette il y a cinq jours, je peux aller demander à la personne qui a sorti les poubelles."
    nyra raison "Je note que ça ne correspond pas au lot d'hier. On ne va pas remettre du pain sur la table avec le nom d'Elen écrit à côté."
    "Mara nous ouvre ensuite son placard, puis Sael laisse Nyra vérifier le sien. La robe de Sael est rangée soigneusement sur la chaise. En la soulevant, je ne trouve que le dessous de la chaise."
    elen fatigue "Vous pourriez refermer, en partant ? Je sais qu'elle est ouverte pour montrer que j'ai rien, mais il fait froid."
    elen inquiet "Vous allez dire quoi aux autres ?"
    noam raison "Qu'on a trouvé du vieux pain et rien d'autre."
    mara raison "Et que j'en ai mangé un morceau. Ryn pourra venir me poser toutes ses questions, ça me fera plaisir."
    sael fatigue "Elen, tu peux garder le dernier. T'as pas besoin de le donner aussi."
    elen fatigue "J'avais oublié que je l'avais. Si je l'avais retrouvé hier, je l'aurais donné à Iris."
    noam inquiet "Elle arrivait déjà plus à manger grand-chose hier."
    elen inquiet "Je sais. Mais j'aurais au moins pu lui proposer."
    mara agace "Arrête. Tu vas pas refaire tous tes repas depuis le premier jour pour savoir si t'as fait une connerie."
    elen colere "Mais j'ai pas demandé qu'on vienne regarder dans ma chambre !"
    pause .45
    sael inquiet "Elen..."
    elen fatigue "Pardon. J'en ai marre. Je veux que vous partiez, maintenant."
    nyra raison "On a terminé. On ferme derrière nous."
    mara fatigue "Je reste un peu avec toi ?"
    elen fatigue "Non. Je voudrais dormir."
    noam triste "D'accord."
    $ hideGroup()
    return
    # Durée estimée : 1 à 2 minutes.

label devoures_j21_group:
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "fatigue"), ("julian", "neutre"), ("tomas", "fatigue"), ("lysa", "neutre")], instant=True)
    ryn fatigue "Chez moi d'abord. J'en ai envie exactement autant que vous, mais si vous voulez que je passe le seuil des autres, décrochez la couverture si ça vous amuse. Je dors pas avec des conserves dans mon oreiller."
    "On ne décroche pas sa couverture. Il la soulève tout seul et nous montre l'endroit du mur où elle a pris l'humidité. Puis vient le tour de Tomas, qui range discrètement un vêtement à chaque fois qu'on détourne les yeux."
    julian neutre "Bienvenue. Je vous demanderai seulement de ne pas marcher sur mon pantalon. Il est à l'endroit le plus sec de cette chambre. Et avant qu'on m'accuse, non, c'est pas un vêtement d'apparat. Tous les gens n'ont pas l'habitude de se servir de leur dossier de chaise."
    lysa neutre "Tu peux juste ramasser ton pantalon, Julian."
    julian fatigue "Ah. Oui. Si vous voulez savoir, j'ai posé tous les verres sur le rebord pour pas me relever dans la nuit. J'ai pas grand-chose d'autre à vous montrer."
    "Lysa attend qu'on ait fini de regarder les verres. Chez elle, la moitié de ses affaires sont déjà dans un sac."
    lysa fatigue "Je sais pas si je partirai avec ça un jour. Mais au moins, je retrouve ce que je cherche sans vider tous mes tiroirs."
    "Il n’y a pas de colis dans son sac. Elle me laisse le refermer moi-même et remonte la fermeture d’un doigt quand j’oublie le dernier centimètre."
    julian agace "Je propose qu'on se mette tous nus devant le frigo. Cela nous économisera peut-être la prochaine inspection."
    lysa blase "Non merci."
    ryn colere "Tu te crois drôle ?"
    julian colere "Je me crois humilié, Ryn ! J'ai passé la moitié de la matinée à attendre qu'une porte s'ouvre. Je ne vais pas passer l'autre à vous faire l'inventaire de mes caleçons !"
    tomas raison "Personne n'a demandé ça."
    julian agace "Il y a encore cinq jours, j'étais censé discuter de l'avenir de plusieurs millions de personnes. Aujourd'hui mon pantalon est devenu une pièce à conviction."
    noam fatigue "Tu peux t'en prendre à Kami quand tu veux. Nous, on cherche les mêmes caisses que toi."
    lysa raison "Sauf que vous les trouverez pas sous mon matelas. Vous venez de le voir."
    ryn fatigue "Si vous trouvez quelqu'un, prévenez-moi."
    nyra raison "Si on trouve quelque chose. Ce n'est pas une chasse à quelqu'un."
    ryn agace "Oui, oui."
    tomas reflexion "Il reste une possibilité : on a cherché dans les chambres, mais pas partout ailleurs. On peut encore vérifier les zones communes accessibles."
    lysa fatigue "Si vous voulez, moi je retourne m'asseoir. Je vois des points noirs dès que je me lève."
    noam inquiet "Tu veux que je t'accompagne ?"
    lysa raison "Non. Occupe-toi de ta liste."
    $ hideGroup()
    return
    # Durée estimée : 1 minute.

label devoures_j21_iris:
    "Dans ma chambre, Nyra regarde rapidement sous le bureau. Le sac vide est là. Je le soulève par le fond avant qu'elle me le demande."
    if devoures_reported_provisions:
        "Elle reconnaît le sac dont je lui avais parlé au stockage. Elle vérifie qu'il est vide et ne me demande pas d'où il venait une deuxième fois."
    else:
        "Elle s'attarde sur le sac. Je lui explique qu'il était dans ma chambre avant l'inventaire. Elle me demande pourquoi je ne lui en ai pas parlé le jour où nous avons compté ensemble. Je n'ai pas de bonne réponse."
    "Je vérifie ensuite chez elle : deux gobelets ébréchés et un plan du sas, aucun carton."
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "inquiet"), ("iris", "fatigue")], instant=True)
    "Je pousse doucement la porte. Iris est réveillée ; elle essaie de ramener la couverture au-dessus de son épaule. Son bras retombe."
    noam inquiet "C'est moi. Nyra est là aussi. Est-ce que tu nous entends ?"
    iris fatigue "Oui. Je suis pas sourde. Je sais que je dois te laisser rentrer sans te lever, t'as pas besoin de le dire à chaque fois."
    nyra inquiet "Reste au lit. On vérifiait les chambres et on est venus prendre de tes nouvelles. Je peux regarder le coin du bureau d'ici. Je ne touche à rien."
    iris fatigue "Le papier sous le verre, c'est pour Elen. Si elle demande ce que je veux, c'est écrit. Je crois. J'ai mis du temps à tenir le stylo."
    "Je ne lui dis pas ce qu'il y a dans le sas. Elle voit que je ne le dis pas."
    noam inquiet "Iris... La livraison est indiquée comme reçue hier soir. On n'a retrouvé aucune caisse."
    iris fatigue "Ah."
    nyra raison "Je vais refaire une demande d'assistance. On ne va pas attendre le vingt-huit pour te faire aider."
    iris fatigue "Ça, tu me l'as déjà dit."
    nyra fatigue "Oui."
    iris agace "J'aimerais que vous arrêtiez de venir me raconter que vous allez essayer. Vous pouvez essayer sans venir me le dire, hein."
    noam triste "D'accord."
    iris fatigue "Et Noam ? La clémentine, tu peux la laisser à Elen. Je veux plus la voir dessinée."
    noam inquiet "Je lui dirai."
    iris fatigue "Merci."
    iris fatigue "Ah. D'accord."
    $ hideGroup()
    return
    # Durée estimée : 1 minute.

label devoures_j21_report:
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elias", "fatigue"), ("elen", "fatigue"), ("sael", "raison"), ("kael", "neutre"), ("lysa", "inquiet"), ("julian", "fatigue")], instant=True)
    nyra raison "On a fait les douze. Aucun carton, aucun lot. Du café chez Elias, trois bouts d'un pain qui date du quatorze chez Elen. Je veux que tout le monde sache exactement ce qu'on a vu. Pas une version plus intéressante demain."
    ryn colere "On est vraiment sûrs de la date, pour le pain ? Je veux dire, à part qu'Elen nous l'a dit. J'aurais dû vous suivre jusque dans sa chambre."
    call cutin("elen") from _call_devoures21_elen_accused
    elen colere "Bah viens ! Je suis là. Tu peux sentir le torchon, tu peux t'allonger sur mon lit et fouiller dessous. Tu veux que je rote pour que tu décides ce que j'ai mangé ?"
    "Je n'avais jamais entendu Elen lui parler comme ça."
    sael raison "Je l'ai vu, le pain. Si tu veux dire qu'elle a emporté des caisses et qu'on n'a retrouvé que trois croûtes, tu le dis en entier. Tu vas peut-être entendre ce que tu racontes."
    julian agace "Vous avez vérifié tout le monde et vous n'avez rien trouvé. Il faut arrêter de recommencer la même discussion."
    ryn colere "Bah alors donne-moi une autre idée !"
    elias fatigue "J'ai plus envie de répondre à tes questions. Même si t'en trouves une nouvelle."
    kael raison "Il y a peut-être un problème entre le système et le sas. Ça fait des heures qu'on en parle et on n'a toujours pas les images."
    tomas raison "Les deux livraisons sont déclarées complètes. On ne peut pas exclure que le relevé soit faux."
    mara colere "Elle nous ment, quoi."
    nyra raison "On ne peut pas l'affirmer. On peut affirmer qu'elle refuse de nous laisser vérifier."
    ryn colere "C'est bien beau, ça nous fait une belle jambe !"
    elen fatigue "Je peux plus. J'ai mal à la tête depuis ce matin. Je vous entends même quand je ferme la porte."
    sael raison "Va t'allonger, Elen. Il n'y a rien d'autre à vérifier chez toi."
    julian fatigue "Et si quelqu'un trouve un carton demain, je veux qu'on m'appelle avant qu'on le fasse disparaître de nouveau."
    noam colere "Julian, personne n'a trouvé de carton ! Personne !"
    call reactions([("julian","inquiet"),("elen","triste"),("mara","fatigue")]) from _call_devoures21_repas_impossible
    noam fatigue "Excusez-moi. J'en peux plus de vous entendre dire ça."
    lysa inquiet "Ryn, on peut remettre ça à plus tard ? Iris vient de m'envoyer un message sans phrase et elle répond pas à mes questions."
    noam inquiet "Un point ?"
    lysa raison "Oui. Tu sais ce que ça veut dire ?"
    noam inquiet "Que j'y vais. Tu viens avec moi ?"
    $ hideGroup()

    $ current_period = "Nuit"
    stop music fadeout .55
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("lysa", "inquiet"), ("iris", "fatigue")], instant=True)
    "Iris a les yeux ouverts. Quand je lui parle, elle met longtemps à tourner la tête. Lysa rapproche sa chaise et va chercher Nyra pour qu'elle demande encore de l'aide."
    $ showGroup([("noam", "inquiet", .7), ("iris", "fatigue", .32)], instant=True)
    iris fatigue "Pose ta tablette. La lumière me gêne quand tu la regardes."
    noam inquiet "J'ai reçu ton message. Je suis désolé d'avoir mis autant de temps."
    iris fatigue "T'es là, maintenant."
    noam inquiet "Tu veux que je te raconte ce qu'on a fait ?"
    iris fatigue "Non. Pas les chambres."
    noam triste "D'accord."
    iris fatigue "Dis-moi juste si Lysa a retrouvé son mot."
    noam fatigue "Oui. Elle l'a trouvé. Elle avait mal rempli la grille."
    iris fatigue "Je le savais."
    noam triste "Je lui avais promis de pas te le dire."
    iris faible "T'es nul pour garder les secrets."
    "Elle ne rit pas. Je me rapproche du lit."
    noam inquiet "Iris ?"
    iris faible "Je t'entends."
    noam triste "Je reste."
    "Je retourne la tablette sur la chaise. Iris me demande de rester. Je reste."
    call devoures_day_end(21) from _call_devoures21_day_end
    jump devoures_j22

# Durée estimée de la journée : 9 à 11 minutes, selon lecture.
