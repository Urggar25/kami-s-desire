label devoures_j20:
    $ current_day = 20
    $ day_id = 20
    $ roadmap_set_current("day_devoures_20")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene couloir_dortoir at adaptive_fullscreen, kd_sensory_focus(6.0,1.3) with dissolve

    "J'ai mis mes chaussures aux mauvais pieds. Je m'en rends compte au milieu du couloir. J'ai la force de jurer, pas celle de retourner m'asseoir."
    "Je m'adosse au mur et je les échange. Une fois que j'ai fini, je reste là parce que la dalle est fraîche dans mon dos."
    "Demain matin. Je me le dis avant de me décoller du mur. Ça fait quelques heures que j'arrive à ne penser qu'à ça."

    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "fatigue"), ("elen", "neutre"), ("tomas", "fatigue"), ("mara", "neutre"), ("julian", "neutre"), ("sael", "fatigue")], instant=True)
    "Elen a trouvé un feutre assez gras pour écrire sur des bouts de carton. Il y en a déjà trois retournés sur la table."
    elen neutre "Tu peux écrire ce que t'aimerais manger demain. Même si c'est pas dans la livraison. Surtout si c'est pas dans la livraison, en fait, sinon on peut attendre demain et regarder ce qu'il y a."
    mara raison "Il y a une contrainte de taille ? J'ai envie d'une pizza et je sais pas si je dois dessiner la boîte."
    elen neutre "Mais c'est pas un bon de commande. Tu peux mettre trois pizzas, je vais pas aller te dénoncer."
    "Mara tire un bout de carton vers elle. Elle écrit de la main gauche : le feutre crisse. À la fin elle met le point du i avec le capuchon, qui n'écrit évidemment pas."
    tomas fatigue "Moi, ce serait juste des œufs. Il y a un endroit où je passais en rentrant tard. Ils me gardaient une assiette, alors que je les avais jamais payés à l'heure. J'avais toujours des pièces noires au fond de la poche, ça les faisait rire."
    sael raison "Noires ?"
    tomas fatigue "Pleines de graisse. Si j'oubliais d'enlever mon pantalon avant de le mettre au linge, ma mère les retrouvait. Elle les astiquait. J'étais jamais certain que c'étaient les mêmes après."
    julian neutre "Je veux une pomme. Une bien ferme, servie dans un plat assez grand pour que quelqu'un traverse toute la salle en la tenant des deux mains. Et j'aimerais qu'on arrête de parler le temps que je croque dedans."
    mara neutre "Tu vas faire venir trois personnes pour te regarder manger une pomme ?"
    julian neutre "Quatre. Il en faut une chargée d'empêcher Mara de dire qu'elle n'a jamais vu de pomme aussi ordinaire."
    $ wide_shot(t=.18)
    "Mara se penche pour retourner son carton et rajoute deux mots. Julian essaie de le lire à l'envers. Elle le fait pivoter juste assez pour qu'il voie qu'elle a écrit « pomme ordinaire »."
    play music audio.music_friendship_02 fadein 1.5 volume .36 if_changed
    "Il veut lui prendre le feutre mais c'est Sael qui l'a déjà. Ils rient tous les deux, sans beaucoup de bruit."
    elen neutre "Moi, ce serait des fraises, mais ça va être compliqué de me regarder croquer dedans sans me demander d'en donner. Je peux donner la première. Pas la deuxième."
    menu:
        "Écrire « du pain frais ».":
            "J'écris en gros pour avoir l'impression que ça va arriver si on le lit de loin."
            elen neutre "On commencera par sentir l'intérieur du sac. C'est ça le mieux quand il est encore un peu chaud. Tu dis rien, tu respires au-dessus et tout le monde sait ce que tu fais."
            noam neutre "Juliette, elle met le sien dans la manche jusqu'à ce qu'on sorte. Elle croit que je le vois pas parce qu'elle tient ma main de l'autre côté."
        "Écrire « un plat que je n'aurai pas à partager ».":
            "Je tourne mon carton avant qu'on le lise. Elen l'a déjà vu."
            elen neutre "Ce serait bien aussi. Je crois que personne n'a vraiment envie de faire la vaisselle demain, alors on pourrait manger chacun dans le carton. Tu jettes ton carton et personne va chercher une fourchette dans ton assiette."
            noam fatigue "Je pensais que ça sonnerait plus con une fois écrit."
        "Laisser mon carton pour Iris.":
            noam raison "Tu m'en donnes un qui soit pas gras ? Je lui monte celui-là. Elle est capable de se réveiller juste pour nous expliquer comment on fait mal les œufs."
            tomas neutre "Elle aura raison, probablement. Moi je les fais trop cuire. Il suffit que quelqu'un m'adresse la parole et j'oublie qu'ils sont dans la poêle."
            elen neutre "Je lui en laisse un deuxième. Si elle veut écrire que nos idées sont nulles, il faut lui laisser de la place."
    "Je récupère le dernier carton au bord du frigo. Mon poignet frôle le cadenas."
    play sound "audio/sfx_metal_clank.mp3" volume .17
    "Tout le monde regarde. Je sors la clé pour leur montrer que c'est moi. Tomas est le premier à se remettre à écrire."
    elen fatigue "Vous pourriez tous laisser vos cartons ici ? Même si vous voulez pas que je les lise. J'aimerais bien qu'ils soient encore là demain."
    $ hideGroup()
    stop music fadeout 1.0

    $ current_period = "Après-midi"
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "fatigue", .32), ("noam", "inquiet", .7)], instant=True)
    "Iris a rapproché la chaise elle-même. La carafe est à moitié pleine. Le gobelet est mouillé juste au bord."
    iris fatigue "T'as frappé ? J'ai pas entendu. J'étais en train de compter les trous dans le cache de la caméra. Chaque fois que j'arrive en bas, j'oublie celui du haut."
    noam inquiet "Ça t'intéresse encore, même quand t'arrives pas à te lever ?"
    iris fatigue "C'est pas la caméra qui m'intéresse. Si elle sait ce que je fais, j'aimerais savoir combien de temps elle attend avant de décider que ça compte. Au bout de combien de fois où j'essaie de boire... Non, laisse, j'arrive pas à expliquer."
    "Je lui montre les cartons d'Elen. Iris en prend un, le tourne et le remet dans ma main sans avoir écrit."
    iris fatigue "Une clémentine. Pas de jus. Le jus de clémentine, ça a le goût de toutes celles que personne a eu envie de manger. Une clémentine et le droit de jeter celle qui est sèche."
    noam raison "Je prends. Mais si t'as besoin de moi cette nuit, envoie un point, même pas un mot. Je regarderai."
    iris fatigue "Je vais pas te réveiller parce que j'ai renversé un verre."
    noam inquiet "J'ai pas dit d'attendre que ça soit important. Envoie juste le point."
    $ close_up("iris", z=1.62)
    iris fatigue "D'accord. Mais ouvre la porte sans cogner quand t'arrives. Hier tu l'as poussée tellement fort que j'ai essayé de me lever pour rien."
    "Elle ferme les yeux. Je mets le carton sur la chaise, à plat, sous le bord de la carafe."
    $ hideGroup()

    $ current_period = "Soir"
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "fatigue", .35), ("nyra", "raison", .69)], instant=True)
    nyra raison "J'ai laissé ma tablette dans la salle. Tu peux me rappeler l'heure où tu veux qu'on se retrouve demain ? Je vais le noter sur le dos de ma main avant de l'oublier."
    noam raison "Aux aurores. Je serai réveillé avant l'alarme. On peut aller au sas tous les deux et éviter que tout le monde s'entasse devant la porte."
    nyra fatigue "Il y en aura huit qui vont se lever avant nous. Et deux qui vont dire qu'ils ont pas fermé l'œil. Laisse venir les huit. Ça leur évitera de croire qu'on a choisi les caisses avant eux."
    noam inquiet "Et Iris ? Demain, je veux pas qu'elle fasse la queue."
    nyra raison "Elle ne fera pas la queue. Je te le promets. Tu me gardes une place pour son carton, si Elen les met vraiment sur les assiettes."
    "J'ouvre une nouvelle note sur ma tablette. Nyra se penche pour regarder par-dessus ma main."
    noam raison "Je peux faire une liste pour répartir les cartons demain. Je me rappelle les noms. Il faudra juste demander avant si quelqu'un veut rester couché, ça évitera de lui garder une place pour rien."
    nyra raison "Fais pas une liste des places. Demain on aura des boîtes, même si on ne sait pas lesquelles. Il y a des gens qui attendent leur tour depuis trois jours. Je veux pas que leur premier vrai repas commence par le moment où quelqu'un leur dit d'aller se mettre dans la mauvaise file."
    noam inquiet "On a déjà dit de noter qui prenait quoi. Je pensais juste qu'on pouvait le faire sans que tout le monde regarde par-dessus l'épaule."
    nyra fatigue "Oui. Désolée, j'ai entendu autre chose. Je passe mes journées à essayer de trouver la façon de faire qui ne va pas provoquer une dispute, je commence à en entendre avant qu'elles arrivent."
    "Je garde la note ouverte. Nyra se cale contre la cloison à côté de moi. On reste là suffisamment longtemps pour que le capteur du couloir coupe la lumière. Elle la rallume en levant la main."
    nyra fatigue "J'avais toujours quelqu'un pour me rappeler mon café quand j'avais pas pris de pause. Pas parce qu'il pensait à moi. Il le posait à côté de sa tasse et ça lui donnait une raison de s'en faire un autre."
    noam neutre "Il te le mettait de quel côté ?"
    nyra reflexion "À droite. Pourquoi ?"
    noam neutre "J'ai commencé à mettre les bols d'Iris à droite et je crois qu'elle peut mieux les prendre à gauche. Je sais même pas pourquoi je te raconte ça. J'avais jamais fait attention à la main qu'elle utilisait."
    nyra raison "Demande-lui. Elle aimera bien avoir une question où c'est elle qui sait mieux que toi."
    "Elle entrouvre sa porte, hésite, puis me demande si je veux encore lui montrer la note. Je lui tends la tablette. Elle écrit trois mots : « compter, puis servir ». Elle efface « puis » avant de me la rendre."
    "Nyra repart sans avoir rien écrit sur sa main. Je ne la rappelle pas."
    $ hideGroup()

    $ current_period = "Nuit"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Chez moi j'attache la clé au passant de mon pantalon, puis je pose le pantalon au bord du lit. Ça fait un tout petit bruit quand la clé touche le cadre."
    "J'écris « clémentine » sur ma tablette. Je mets une alarme vingt minutes plus tôt que prévu."
    play sound "audio/sfx_beep.mp3" volume .12
    "J'ai le doigt au-dessus de l'heure pour changer encore, et je décide de laisser comme ça."
    stop music fadeout .6
    scene black with dissolve
    pause .6
    play sound "audio/sfx_metal_creak.mp3" volume .09
    "Il y a un grincement quelque part. J’attends un peu, puis je laisse ma tablette allumée au cas où Iris m’écrirait."
    call devoures_day_end(20) from _call_devoures20_day_end
    jump devoures_j21

# Durée estimée : 6 à 8 minutes.
