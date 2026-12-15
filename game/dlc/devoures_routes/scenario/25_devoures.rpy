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
    ryn agace "Tu veux qu'on fasse quoi, alors ? On attend qu'il ait fait sa liste de gens bien et sa liste de gens pas bien ?"
    lysa raison "On l'empêche de la faire. Pas besoin d'aller vérifier le fond de sa poubelle pour ça."
    elias fatigue "J'avais commencé à lui répondre. Je lui ai dit qu'hier j'avais mangé... enfin, non, que j'avais rien mangé. Et après il m'a demandé si j'avais vu quelqu'un manger."
    noam inquiet "Il a demandé ça à tout le monde ?"
    elias fatigue "J'en sais rien. C'est pour ça que ça m'énerve. Si je dis que j'ai rien vu, je sais pas ce qu'il écrit. Si je lui dis que je veux pas répondre, je sais très bien ce qu'il écrit."
    ryn colere "Bah on va le lui demander !"
    elias colere "Non ! PUTAIN !"
    pause .45
    $ close_up("elias")
    elias fatigue "Je te demande juste de pas aller faire un scandale avec mon nom. J'ai déjà donné assez de réponses pour aujourd'hui."
    $ release_cam(t=.16)
    ryn fatigue "D'accord."
    lysa blase "Tu vois, t'as réussi à dire un mot sans menacer de fouiller quelqu'un."
    ryn agace "Et toi, tu veux vraiment que je..."
    noam fatigue "Lysa, lâche-le."
    lysa fatigue "Ouais."
    elias raison "J'aimerais récupérer mes outils. J'ai prêté un tournevis à Kael, et là je me rappelle plus si je lui ai donné le mien ou celui que j'avais trouvé dans l'atelier."
    ryn fatigue "Tu veux qu'on aille le chercher ?"
    elias fatigue "Je veux qu'on me laisse aller le chercher."
    ryn raison "D'accord. Je reste là."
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
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.32),("elias","fatigue",.68)], instant=True)
    "Je retrouve Elias un peu plus tard. Il a finalement décidé de vérifier lui-même son matériel."
    noam reflexion "T'as trouvé ton tournevis ?"
    elias fatigue "J'en ai trouvé trois. Pas celui que je cherche."
    noam fatigue "Tu veux que je t'aide ?"
    elias neutre "Si tu veux. Il a un bout bleu. Et il est un peu tordu parce que je l'ai utilisé pour un truc pour lequel c'est pas fait."
    noam reflexion "Pour ouvrir une caisse ?"
    elias agace "Non, une porte de placard. Elle était coincée, j'étais pressé. Je sais, c'est stupide."
    noam neutre "Je te juge pas. J'ai déjà pété une cuillère en essayant d'ouvrir un pot."
    elias sourire "Comment t'as fait ?"
    noam fatigue "C'était un très gros pot. Et Juliette était derrière moi en train de me dire que c'était marqué de tourner dans l'autre sens."
    elias neutre "Et t'as tourné dans quel sens ?"
    noam fatigue "Celui que j'avais choisi."
    elias sourire "Ah."
    "Il sort une boîte. Je reconnais le manche bleu."
    noam raison "C'est celui-là ?"
    elias surpris "Oh, merde ! Oui. Je l'avais mis avec les clés."
    noam sourire "T'as passé combien de temps à chercher ?"
    elias fatigue "Trop. J'ai plus la tête à ça."
    noam fatigue "Moi non plus."
    elias raison "Noam... je sais pas si tu te rappelles, mais Iris m'avait demandé de lui faire un support pour sa tablette. Celui dont je vous ai parlé. Il est toujours là."
    noam triste "Tu veux le mettre avec ses affaires ?"
    elias fatigue "Je pensais. Mais je sais pas si elle l'aurait voulu. C'est moche, et puis elle avait prévu de le montrer à ses gamins."
    noam triste "Tu peux le garder. C'est toi qui l'as fait."
    elias fatigue "Ouais. Je vais y réfléchir."
    noam raison "Tu veux que je vienne te chercher pour la réunion ?"
    elias raison "Non. Je vais rester ici. Je sais pas ce qu'ils vont se raconter, et j'ai pas envie de le savoir."
    noam fatigue "D'accord."
    elias fatigue "Mais si quelqu'un te demande où je suis, tu lui dis pas que je me cache."
    noam raison "Promis."
    $ hideGroup()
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
    julian agace "Je n'ai interdit à personne d'entrer !"
    mara colere "Tu t'es mis devant la porte !"
    julian colere "J'étais DEBOUT ! Cela m'arrive encore, malgré vos efforts pour me convaincre du contraire !"
    kael raison "Tu lui as demandé de répondre avant de le laisser passer."
    julian raison "Je lui ai demandé de patienter. C'est différent."
    noam fatigue "De quoi tu veux nous protéger, exactement ?"
    julian determine "De ce qui s'est passé le vingt et un ! Nous sommes arrivés devant le sas et personne ne savait rien. Nous avons fouillé des chambres et chacun a raconté une histoire différente. Vous voulez recommencer ?"
    mara agace "Tu sais quoi ? La prochaine fois je vais écrire que je suis fatiguée, que j'ai mal au bide et que j'ai envie de dormir. Tu pourras mettre une croix dans les trois cases."
    julian agace "Très bien. Et si je te demande de prendre un tour de garde ?"
    mara raison "Je te dis non."
    julian reflexion "Alors il me faut bien savoir qui a dit oui !"
    kael raison "C'est une autre liste, Julian."
    nyra raison "La liste dont nous avons parlé concerne le matériel, les quantités et les personnes présentes pour le comptage. Pas les repas privés."
    julian agace "Mais comment voulez-vous savoir si les personnes qui font le comptage sont en état de le faire ?"
    noam raison "En leur demandant. Et si elles savent pas, on prévoit qu'elles puissent être remplacées."
    julian colere "Vous me demandez d'organiser un système dont personne ne veut être responsable !"
    mara colere "PERSONNE ne t'a demandé de faire ça !"
    $ punch_in()
    pause .35
    kael fatigue "Elle a raison. Tu t'es proposé pour tenir le registre. Pas pour surveiller les gens."
    julian fatigue "Et lorsque quelque chose disparaîtra, vous viendrez tous me voir. Je connais la chanson."
    nyra raison "On ne va pas supposer que quelque chose va disparaître. Ce n'est pas une raison pour commencer à accuser quelqu'un avant qu'on ait reçu quoi que ce soit."
    julian agace "Je n'ai accusé personne."
    mara colere "Tu l'as fait ce matin !"
    if devoures_choice == "denoncer":
        noam raison "Et tu as déjà vu comment une information circule ici. Ryn avait raconté qu'Elen avait essayé de me faire manger sans me prévenir. C'était faux."
        julian fatigue "Je ne voudrais pas qu'un mensonge devienne un fait simplement parce qu'il est répété."
        noam raison "Alors arrête de lui donner une colonne."
    elif devoures_choice == "proteger":
        noam culpabilite "Je sais ce que c'est de garder une information pour soi et de prétendre qu'on protège quelqu'un."
        julian raison "C'est différent. Je voulais empêcher les gens de faire exactement ce que tu as fait."
        noam colere "Eh bien tu te trompes de personne. Elias n'a rien à voir avec mon histoire."
    else:
        noam culpabilite "Tu pourrais demander à tout le monde ce qu'il a mangé et tu trouverais peut-être mon nom. Qu'est-ce que tu ferais après ?"
        julian fatigue "Je ne sais pas."
        noam raison "Tu vois. T'aurais un nom et toujours aucune réponse."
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
    mara colere "Je veux voir ce que tu as écrit à côté de mon nom."
    julian agace "Tu n'as pas de ligne !"
    mara raison "Montre."
    julian colere "Non, tu ne vas pas me l'arracher une deuxième fois !"
    nyra colere "Julian, lâche ce papier. Mara, recule."
    $ wide_shot(t=.14)
    kael fatigue "Vous avez conscience qu'on se bat pour une feuille et qu'on a tous faim ?"
    mara agace "J'en ai rien à foutre de la feuille. Je veux savoir ce qu'il a raconté sur moi."
    julian fatigue "Rien !"
    noam fatigue "Laisse-la regarder."
    julian raison "Et après ? On va vérifier chaque phrase que j'écris ? Vous allez venir dans ma chambre pour voir si j'ai gardé un brouillon ?"
    kael raison "Non. Mais là c'est une feuille sur laquelle t'as écrit des informations sur les autres."
    julian fatigue "D'accord."
    "Il pousse le feuillet vers Mara."
    mara raison "Elias... Ça, c'est quoi ? « À revoir » ?"
    julian reflexion "Il m'avait demandé de revenir plus tard."
    mara colere "Il t'a demandé de le laisser tranquille."
    pause .5
    julian fatigue "D'accord."
    nyra raison "Ce papier, on le retire. Et si je revois une liste comme celle-là, je la retire aussi."
    julian agace "Même si elle est écrite par Noam ?"
    nyra raison "Même si elle est écrite par moi."
    noam raison "On ne va pas lui retirer son tour de garde parce qu'il refuse de répondre ?"
    nyra raison "Non."
    mara fatigue "Bien."
    julian fatigue "Très bien. Je vais lui parler quand il sera prêt à m'écouter."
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
    scene bg_repos at adaptive_fullscreen with dissolve
    $ showGroup([("noam","fatigue",.18),("kael","fatigue",.5),("lysa","neutre",.8)], instant=True)
    kael fatigue "Je vous préviens, j'ai pas envie de parler de Julian."
    lysa blase "Ah, dommage. J'avais prévu une conférence."
    noam fatigue "Tu fais quoi ?"
    kael neutre "J'essaie de lire. J'ai repris mon bouquin. Le chien a un nom, ça y est."
    lysa reflexion "Et c'est quoi ?"
    kael fatigue "Je te le dirai quand j'aurai compris comment ça se prononce."
    lysa blase "Donne. Je vais te le prononcer n'importe comment et tu auras une réponse."
    kael sourire "Non."
    noam neutre "T'as avancé de combien de pages ?"
    kael fatigue "Trois. Et j'ai relu les deux premières parce que j'avais oublié ce qui s'était passé."
    lysa fatigue "Ça me fait pareil."
    kael reflexion "Toi, tu lis quoi ?"
    lysa neutre "Les noms de fichiers de Tomas. Il a atteint vingt et un."
    noam triste "Iris avait parié sur vingt-trois."
    "Le sourire de Lysa disparaît."
    lysa fatigue "Ah."
    kael fatigue "Il va y arriver. Il a encore cinq jours."
    noam triste "Ouais."
    lysa raison "Je vais lui dire d'arrêter de les renommer pour qu'on voie s'il m'écoute."
    kael neutre "Il va faire un fichier qui s'appelle « ne pas renommer »."
    lysa sourire "Putain, oui."
    "Nous rions brièvement."
    kael fatigue "Tu crois qu'on va pouvoir faire une partie demain ? Une vraie, je veux dire. Pas un truc où on s'arrête parce qu'on voit plus rien."
    noam fatigue "J'en sais rien. On verra."
    lysa neutre "Je peux jouer avec vous si Mara veut pas."
    kael surpris "Tu sais jouer ?"
    lysa blase "Non. Je vais vous faire perdre."
    kael sourire "Ça me convient."
    $ hideGroup()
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
    noam fatigue "Bon. Qu'est-ce que tu veux faire quand tu rentreras ?"
    sael reflexion "Dormir. Et après, dormir encore."
    noam fatigue "Ça me paraît raisonnable."
    sael neutre "J'avais promis à quelqu'un de chez moi de l'aider à repeindre une pièce. Je sais pas pourquoi j'avais dit oui. La dernière fois il m'avait fait choisir entre deux blancs qui étaient exactement les mêmes."
    noam neutre "T'as choisi lequel ?"
    sael fatigue "Celui qui coûtait moins cher. Il a dit que ça allait donner un aspect triste."
    noam sourire "Il a pris le plus cher ?"
    sael neutre "Évidemment. Et une fois fini il a dit qu'il aurait préféré l'autre."
    noam fatigue "T'y retourneras quand même ?"
    sael neutre "Oui. Je suis idiote."
    "Elle regarde la Terre."
    sael fatigue "J'ai pas envie de passer ma première journée à raconter ce qu'on a fait ici. J'ai envie de parler de sa peinture pendant trois heures et de lui dire qu'il fait n'importe quoi."
    noam triste "Moi aussi."
    sael raison "Toi, c'est quoi que tu veux faire ?"
    noam fatigue "Retrouver Juliette. Et j'aimerais bien savoir comment on fait pour lui raconter tout ça sans qu'elle ait peur."
    sael fatigue "Je crois que tu peux commencer par lui dire que tu veux la voir."
    if devoures_choice == "denoncer":
        sael triste "Je t'en veux pas d'avoir parlé. Je t'en veux un peu d'avoir choisi Ryn, quand même."
        noam fatigue "Je l'ai croisé en premier. J'aurais dû attendre Nyra."
        sael raison "Oui. Mais maintenant, fais attention à ce que tu racontes. Elen a pas besoin d'entendre dix versions de ce qu'elle a dit."
    elif devoures_choice == "proteger":
        sael triste "Je suis toujours en colère contre toi. Pour hier. Je voulais que tu le saches."
        noam culpabilite "Je sais."
        sael raison "Je te le dis pas pour que tu t'excuses encore. Je voudrais juste pas que tu fasses comme si on avait réglé ça."
    else:
        sael triste "Je suis venue te parler parce que je voulais pas que tu restes tout seul. Ça ne veut pas dire que j'ai oublié ce que t'as fait."
        noam culpabilite "Je te demanderais pas de l'oublier."
        sael fatigue "Tant mieux."
    noam fatigue "Je peux rester encore un peu ?"
    sael neutre "Oui. Mais parle pas de Julian."
    noam neutre "Promis."
    "Je lui demande le mot. Elle me dit qu'elle ne se rappelle plus. On reste là à essayer de s'en souvenir et on finit par se disputer sur le nombre de lettres."
    $ hideGroup()
    call devoures_day_end(25) from _call_devoures_end_25
    jump devoures_j26
    # Durée estimée : 6 à 8 minutes.
