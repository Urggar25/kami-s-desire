default devoures_j21_visited = []

label devoures_j21:
    $ current_day = 21
    $ day_id = 21
    $ roadmap_set_current("day_devoures_21")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "fatigue"), ("nyra", "raison"), ("ryn", "inquiet"), ("mara", "neutre"), ("tomas", "fatigue"), ("elen", "neutre")], instant=True)
    "J'arrive avec l'alarme encore allumée dans ma poche. Elen a apporté de quoi écrire sur les caisses. Nyra est déjà de l'autre côté de la pièce et le chariot n'est pas là."
    elen neutre "Il y a un endroit où ils mettent ce qui doit rester froid ? La dernière fois je suis venue après tout le monde, je sais pas comment ça arrive."
    nyra raison "Ici. C'est ici qu'il devrait y avoir quelque chose. Noam, viens. Lis-moi ce que tu vois, je retourne toujours à la mauvaise ligne."
    "Je vois d'abord l'heure, puis un petit trait entre le 2 et le 0 sur l'écran qui ne s'actualise pas correctement. Je me penche."
    noam reflexion "Ravitaillement prévu, jour vingt et un. Révision du créneau validée au jour dix-huit. {k}Réception confirmée, jour vingt, vingt-deux heures quatorze{/k}."
    elen inquiet "Vingt, c'était pas aujourd'hui. Attends, dis-moi quel jour on est, parce que j'ai pas changé le papier sur ma porte."
    mara raison "On est bien le vingt et un. Montre la ligne à Elen, Nyra. Bouge un peu, qu'elle puisse la lire."
    call reactions([("elen", "inquiet"), ("ryn", "colere"), ("tomas", "inquiet")]) from _call_devoures21_react_log
    "Elen tient son feutre par la pointe. Elle ne s'en rend compte qu'après avoir posé le doigt contre l'écran. Il reste une marque noire."
    tomas raison "Réception confirmée par qui ? Est-ce qu'il y a un nom, en descendant ? Une initiale, même celle de la personne chargée de l'amener jusqu'à nous."
    nyra raison "Il n'y a pas de champ pour ça. L'heure, le numéro du lot, et zéro colis en attente. Je vais demander le détail. Je peux pas te donner un nom que je ne vois pas."
    ryn colere "Le frigo. Noam, sors la clé. On sait jamais, un de nous a peut-être enfin fait quelque chose d'utile sans venir le raconter à tout le monde."
    $ hideGroup()
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elen", "fatigue")], instant=True)
    "Le cadenas est intact. Je prends la clé du passant de mon pantalon ; Ryn me la tire des doigts par réflexe mais la lâche avant même de la tenir."
    ryn inquiet "Vas-y. C'est toi qui l'as fermée."
    "J'ouvre. Des étagères vides, pas même une goutte sur la grille. Mara regarde derrière la porte comme si j'avais ouvert du mauvais côté."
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
    kami "Je ne procéderai pas à un second envoi. Je vous recommande de déterminer où se trouve le premier."
    hide screen kami_broadcast_ui
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 volume .42 if_changed
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elen", "fatigue")], instant=True)
    tomas fatigue "Au vingt-huit. Non, attendez. Il faut qu'on lui redemande quand elle a compris qu'on parlait pas que du frigo."
    ryn colere "Elle a compris. Ça fait trois fois qu'on lui dit où on est. Arrête de chercher ce qu'on a mal expliqué."
    nyra raison "Je vais demander à chacun d'ouvrir sa chambre. On ne retourne ni les matelas ni les tiroirs de quelqu'un hors de sa présence. On cherche des colis, tout ce qui en reste, et on note ce qu'on trouve. Quelqu'un veut contester, il le fait maintenant."
    noam raison "Ça va durer des heures. Et chez Iris, je veux pas que vous en profitiez pour monter à six. Je l'ai vue hier, elle ne devrait même pas avoir à se lever pour ouvrir."
    nyra raison "Alors je vais chez elle avec toi. Les autres, attendez qu'on revienne. Si vous croisez quelqu'un, prévenez-le de ce qu'on cherche. Ne lui dites pas que vous savez déjà qu'il a quelque chose à cacher."
    "Ryn se met à parler à Mara au lieu de répondre. À côté du frigo il y a le carton d'Elen avec une fraise dessinée dessus. Le feutre a traversé."
    $ hideGroup()

    $ current_period = "Après-midi"
    $ devoures_j21_visited = []
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    jump devoures_j21_search
    # Durée estimée : 3 à 4 minutes.

label devoures_j21_search:
    if len(devoures_j21_visited) == 4:
        jump devoures_j21_report

    "On retourne devant les chambres qui restent. Nyra coche les portes visitées au fur et à mesure ; elle me laisse décider par où on reprend."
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
    "Il repousse un étui de lunettes et tire une vieille boîte de derrière ses affaires. Dès qu'il la pose, ça sent le café. Je pense à lui demander de me laisser la boîte avant même d'avoir regardé dedans."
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
    $ hideGroup()
    return
    # Durée estimée : 1 à 2 minutes.

label devoures_j21_elen:
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("elen", "fatigue"), ("mara", "inquiet"), ("sael", "neutre")], instant=True)
    elen fatigue "Vous pouvez attendre une seconde avant de rentrer ? Je vais enlever mon pull du sol. Il est propre. Enfin, propre de ce matin. Je pensais pas que quelqu'un viendrait voir ma chambre pour de vrai."
    "Elle monte sur la pointe des pieds et décroche un torchon de la patère. Trois croûtes sèches tombent dans sa main. Elle avait fait un nœud et elles étaient coincées dedans."
    elen inquiet "Il restait le bord du pain de la dernière fois. Le quatorze. J'en avais pris pour en mettre dans les œufs et les œufs sont jamais venus. Je voulais pas les remettre avec le pain frais, après ça colle, ou ça sèche partout. Je sais pas pourquoi j'ai dit ça."
    mara raison "T'as pas besoin de me montrer comment on garde du pain. Fais-m'en voir un bout, j'aimerais juste savoir si c'est mangeable."
    "Elen lui donne les trois. Mara en croque un et s'arrête pour boire. Elle en tend un à Sael, puis remet le dernier dans la main d'Elen."
    sael fatigue "Ne nous les donne pas tous. On a vu ce que c'était. Et si je veux retrouver celle que j'ai laissée dans mon assiette il y a cinq jours, je peux aller demander à la personne qui a sorti les poubelles."
    nyra raison "Je note que ça ne correspond pas au lot d'hier. On ne va pas remettre du pain sur la table avec le nom d'Elen écrit à côté."
    "Mara nous ouvre ensuite son placard, puis Sael laisse Nyra vérifier le sien. La robe de Sael est rangée soigneusement sur la chaise. En la soulevant, je ne trouve que le dessous de la chaise."
    elen fatigue "Vous pourriez refermer, en partant ? Je sais qu'elle est ouverte pour montrer que j'ai rien, mais il fait froid."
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
    iris fatigue "Ah. D'accord."
    $ hideGroup()
    return
    # Durée estimée : 1 minute.

label devoures_j21_report:
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "inquiet"), ("nyra", "raison"), ("ryn", "colere"), ("mara", "inquiet"), ("tomas", "fatigue"), ("elias", "fatigue"), ("elen", "fatigue"), ("sael", "raison"), ("kael", "neutre"), ("lysa", "inquiet"), ("julian", "fatigue")], instant=True)
    nyra raison "On a fait les douze. Aucun carton, aucun lot. Du café chez Elias, trois bouts d'un pain qui date du quatorze chez Elen. Je veux que tout le monde sache exactement ce qu'on a vu. Pas une version plus intéressante demain."
    ryn colere "On est vraiment sûrs de la date, pour le pain ? Je veux dire, à part qu'Elen nous l'a dit. J'aurais dû vous suivre jusque dans sa chambre."
    call cutin("elen") from _call_devoures21_elen_accused
    elen colere "Bah viens ! Je suis là. Tu peux sentir le torchon, tu peux t'allonger sur mon lit et fouiller dessous. Tu veux que je rote pour que tu décides ce que j'ai mangé ?"
    "Je n'ai jamais entendu Elen parler aussi bas. Elle bouge sa chaise vers le fond de la pièce avant de se rasseoir."
    sael raison "Je l'ai vu, le pain. Si tu veux dire qu'elle a emporté des caisses et qu'on n'a retrouvé que trois croûtes, tu le dis en entier. Tu vas peut-être entendre ce que tu racontes."
    lysa inquiet "Ryn, on peut remettre ça à plus tard ? Iris vient de m'envoyer un message sans phrase et elle répond pas à mes questions."
    noam inquiet "Un point ?"
    lysa raison "Oui. Tu sais ce que ça veut dire ?"
    noam inquiet "Que j'y vais. Tu viens avec moi ?"
    $ hideGroup()

    $ current_period = "Nuit"
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("noam", "inquiet"), ("lysa", "inquiet"), ("iris", "fatigue")], instant=True)
    "Iris a les yeux ouverts. Quand je lui parle, elle met longtemps à tourner la tête. Lysa rapproche sa chaise et va chercher Nyra pour qu'elle demande encore de l'aide."
    $ showGroup([("noam", "inquiet", .7), ("iris", "fatigue", .32)], instant=True)
    iris fatigue "Pose ta tablette. La lumière me gêne quand tu la regardes."
    "Je retourne la tablette sur la chaise. Iris me demande de rester. Je reste."
    call devoures_day_end(21) from _call_devoures21_day_end
    jump devoures_j22

# Durée estimée de la journée : 9 à 11 minutes, selon lecture.
