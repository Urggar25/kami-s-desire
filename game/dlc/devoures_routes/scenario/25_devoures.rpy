default devoures_j25_witness = False

label devoures_j25:
    $ current_day = 25
    $ day_id = 25
    $ roadmap_set_current("day_devoures_25")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je me réveille avec un cheveu coincé entre les dents. Je reste sur le bord du lit le temps de l'enlever. Puis je reste assis parce que je me suis levé trop vite hier et que j'ai dû m'accrocher au mur devant Elias. C'est lui qui m'apprend qu'on peut avoir les jambes molles et se vexer en même temps."
    "Je bois. Il reste encore assez d'eau pour que je laisse couler le robinet le temps qu'elle refroidisse un peu. Puis je l'arrête et je remets le verre dessous, comme si on venait de m'apprendre qu'il fallait le compter."
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play music audio.music_mystery_01 fadein 1.0 volume 0.53
    $ showGroup([("lysa","neutre"),("ryn","agace"),("noam","fatigue"),("elias","inquiet")], instant=True)
    lysa fatigue "Ne descends pas tout de suite. Julian est en train d'expliquer qu'il faut tenir les lieux encore deux jours. Il s'est mis devant la porte et il ne voit pas la différence entre expliquer ça et empêcher les gens de passer."
    elias inquiet "Il est allé chercher le registre de Nyra. J'ai dit qu'il fallait l'attendre ; il m'a demandé si j'appliquais les règles seulement quand j'avais quelque chose à planquer."
    ryn colere "Le café, il a été montré à tout le monde. On va continuer combien de jours à parler de deux sachets de café ? Si tu veux, je remonte avec toi et tu lui fais ouvrir tes placards devant moi. Et après je lui fais ouvrir les siens."
    elias fatigue "Non. J'en ai marre de laisser des gens regarder dans mes placards. Ça me démange de les fermer à clé rien que pour dire non, même si j'ai plus rien à y mettre."
    noam reflexion "T'as pas à prouver tous les matins que t'as rien. Le problème, c'est qu'ils ont vu ce que ça donnait de demander une fois et d'obtenir quelque chose."
    lysa raison "Alors on peut commencer par pas l'obtenir une deuxième fois."
    "Elle va pour passer. Ryn la retient par le coude, puis se retire comme s'il s'était brûlé."
    ryn inquiet "Je voulais juste dire que t'as laissé ta tablette par terre. Regarde."
    lysa neutre "Merci. Tu peux dire ça autrement, la prochaine fois. Tu peux commencer par « ta tablette »."
    play sound "audio/sfx_knock.mp3"
    "Au bout du couloir, quelqu'un vient de frapper à une porte. Elias fait un pas pour se mettre devant la sienne. Ça n'a rien à voir avec lui. La porte plus loin s'ouvre, on entend quelqu'un dire bonjour, et Elias ne bouge toujours pas."
    $ close_up("elias")
    elias fatigue "Je sais que c'est pas chez moi. Je suis juste très bien où je suis."
    lysa neutre "Bon. Reste là. J'ai besoin de relacer ma chaussure de toute façon."
    "Elle n'a pas de lacets. Je me baisse quand même pour refaire les miens."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 0.7 volume 0.55
    $ showGroup([("julian","determine"),("mara","agace"),("kael","fatigue"),("nyra","raison"),("noam","fatigue")], instant=True)
    if devoures_j24_record:
        "La liste de Nyra est toujours sur le mur. Quelqu'un a ajouté une petite colonne tout en bas, au feutre, loin des lignes qu'elle avait tracées."
    else:
        "Le registre est ouvert au milieu de la table. Quelqu'un a coincé une feuille de brouillon sous la couverture. Je reconnais les lettres de Julian avant de réussir à lire ce qu'il a écrit."
    julian determine "Je ne fais pas circuler ces informations. J'essaie de savoir qui peut prendre un tour de garde sans s'effondrer. Je ne demande pas des secrets. Je demande si hier chacun a trouvé quelque chose à manger, et s'il s'attend à pouvoir tenir jusqu'au prochain jour."
    mara agace "Elias t'a dit non. J'étais là. Il t'a dit non trois fois, et la troisième tu lui as dit « je te protège de mes soupçons ». C'est quoi, ça ? Il faut te remercier, maintenant ?"
    julian agace "J'essayais d'éviter de l'interroger devant tout le monde. Tu étais là, c'est vrai. Tu n'arrêtais pas de répondre à sa place."
    kael raison "Tu lui as demandé dans la pièce où l'on est tous censés avoir le droit de venir. Si tu veux discuter en privé, tu peux commencer par aller ailleurs."
    if devoures_choice == "denoncer":
        julian fatigue "Quand Noam nous a dit ce qu'Elen avait fait, j'ai entendu des gens lui demander pourquoi il n'avait pas parlé plus tôt. Il n'avait même pas eu le temps de finir sa phrase. Alors j'ai cru qu'un registre empêcherait ça de devenir une affaire de qui a parlé le premier."
        noam fatigue "Je lui ai pas demandé ce qu'elle avait mangé chaque jour. Je vous ai dit ce que j'avais vu le vingt-deux. Faut pas rendre la deuxième chose obligatoire pour avoir le droit de faire la première."
    elif devoures_choice == "proteger":
        julian fatigue "Tu sais ce qui m'a fait croire que c'était utile ? L'autre soir, j'ai vu Noam nous demander d'attendre avant de nous dire une chose que personne d'autre n'avait pu vérifier à sa place."
        noam culpabilite "T'as raison sur ce que j'ai fait. C'est pas une raison pour mettre le nom d'Elias dans ton carnet un matin où il est même pas question de lui."
    else:
        julian fatigue "Je n'ai pas voulu écrire ton nom, Noam. Je me suis dit que c'était évident. Maintenant je réalise que si je le fais pour Elias et pas pour toi, je n'ai aucune raison de prétendre que j'applique une règle."
        noam culpabilite "Non. T'as aucune raison de garder son nom. Et si t'écris le mien pour te sentir plus juste, ça change pas ce que j'ai fait."
    call cutin("mara") from _call_devoures_25_cutin_mara
    mara colere "Tu veux vraiment que je passe mon prochain tour à demander à chacun si on peut lui faire confiance pour boire la bonne quantité d'eau ? Ça a commencé par un truc qui était censé nous aider à savoir qui était fatigué. Là, je te dis que je suis fatiguée, et tu viens de regarder ton papier."
    "Julian tourne le feuillet face contre table. Il ne me semble pas fâché ; il a surtout l'air surpris qu'on le regarde encore une fois le papier retourné."
    play sound "audio/sfx_paper.mp3"
    "Mara tire la feuille vers elle. Julian appuie le plat de la main dessus. Aucun des deux ne tire une seconde fois. On voit seulement le papier se déformer entre eux."
    pause 0.65
    nyra colere "Mara. Lâche. Julian, toi aussi. Je suis juste là, vous n'avez pas besoin de vous battre avec une feuille entre les mains."
    "Julian la relâche le premier. Mara en garde un petit bout sous l'ongle et le frotte jusqu'à ce qu'il tombe. Je repense à la façon dont je regardais les mains des autres au début des repas, pour savoir s'il restait quelque chose à emporter."
    nyra raison "La même liste ne sert pas à soigner les gens et à vérifier ce qu'ils déclarent. Tu peux demander à quelqu'un s'il a besoin d'aide. Tu ne peux pas le noter pour t'en servir contre lui ensuite."
    julian inquiet "J'aurais dû aller voir Elias sans ça. D'accord. Je sais à peu près le dire. Je ne sais pas comment aller le voir maintenant."
    kael fatigue "Attends qu'il ait envie de te parler. Essaie déjà de lui foutre la paix le temps qu'il se rende compte que t'es capable de le faire."
    nyra raison "Et ce soir on note les personnes volontaires pour les tours, c'est tout. Je veux des volontaires qui disent oui, pas des noms qu'on a cochés parce qu'on présume qu'ils ne diront pas non."
    menu:
        "Rester pour entendre Julian parler à Elias.":
            $ devoures_j25_witness = True
            noam raison "S'il te demande quelqu'un pour écouter, je peux rester ce soir. Si c'est toi qui me le demandes, je t'accompagne pas jusque devant sa porte."
            julian neutre "J'aimerais bien ne pas avoir besoin de la deuxième phrase. Merci de l'avoir dite quand même."
        "Demander à Nyra de retirer le feuillet avec moi.":
            noam raison "On le retire, on ne le met pas ailleurs. Je veux pas que quelqu'un fasse une copie pour se souvenir de ce qu'il y avait dedans."
            nyra raison "Prends un coin. Je vais retirer l'autre. Faut pas arracher le registre avec, on n'a pas assez de papier."
    $ hideGroup()
    $ current_period = "Nuit"
    scene bg_observation at adaptive_fullscreen with dissolve
    stop music fadeout 0.5
    $ showGroup([("sael","fatigue",.32),("noam","fatigue",.68)], instant=True)
    sael fatigue "Elen a trouvé un mot de mes mots croisés. Je te raconte pas ça pour te dire qu'elle va mieux. Elle l'a trouvé et elle m'a dit de pas le mettre parce qu'il rentrait pas dans la grille. Elle avait raison."
    noam hesitation "Elle te parle ?"
    sael triste "Parfois. Souvent elle finit pas. J'ai arrêté de lui demander si elle avait envie de sortir toutes les heures, parce qu'elle disait oui juste pour que j'arrête de m'en faire."
    noam inquiet "Et toi, ça fait combien de temps que t'as pas parlé à quelqu'un sans qu'on te demande comment elle va ?"
    sael neutre "Un moment. Tu peux me demander n'importe quoi d'autre, si tu veux. Pas le vote. Pas demain."
    "Je lui demande le mot. Elle me dit qu'elle ne se rappelle plus. On reste là à essayer de s'en souvenir et on finit par se disputer sur le nombre de lettres."
    $ hideGroup()
    call devoures_day_end(25) from _call_devoures_end_25
    jump devoures_j26
    # Durée estimée : 6 à 8 minutes.
